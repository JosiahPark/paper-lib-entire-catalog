# Automorphic — ShalikaFourier – SiegelDensityEuler

Area `PaperLib.NumberTheory.Automorphic` of DeepMind's PaperLib: 387 modules, 16,703 public theorems, 5,812 definitions. This file is part 4 of 7 (4 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ShalikaFourier` | 98 | Generic Unipotent Whittaker Characters and Mirabolic Fourier Unfolding |
| `ShintaniPieriRecurrence` | 70 | Shintani's Minuscule Hecke-Pieri Recurrence and Spherical Whittaker Uniqueness |
| `SiegelBruhatGenerator` | 85 | Siegel Parabolic Generators, Bruhat Identities, and Unitary Weil Operators |
| `SiegelDensityEuler` | 75 | Unramified Unitary Siegel Euler Factors, Critical Specialization, and Hermitian Congruence |

### Generic Unipotent Whittaker Characters and Mirabolic Fourier Unfolding

`PaperLib.NumberTheory.Automorphic.ShalikaFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Automorphic/ShalikaFourier.lean) · 98 public theorems · 20 definitions · 1,394 lines

Algebraic and finite-field analytic foundations of generic unipotent Shalika–Whittaker characters and mirabolic Piatetski-Shapiro–Shalika unfolding in `namespace Automorphic.ShalikaFourier`: superdiagonal additivity on unit upper-triangular `(n + 1) × (n + 1)` matrices, exact diagonal torus orbit classification of generic simple-root weights, complex unit-norm generic Whittaker homomorphisms, finite-field character orthogonality, Fourier inversion, and additive Plancherel identities, mirabolic Kirillov–Whittaker unfolding and weighted Rankin–Selberg identities on `GL_2(Fq)`, and concrete ground models and hypothesis-sharpness counterexamples over `ℤ`, `ZMod 3`, and `ZMod 5`.

**Main declarations**

- `Automorphic.ShalikaFourier.IsUnitUpperTriangular`, `Automorphic.ShalikaFourier.elemUnip`, `Automorphic.ShalikaFourier.superdiagSum`, `Automorphic.ShalikaFourier.weightedSuperdiag`, `Automorphic.ShalikaFourier.diagConj`, `Automorphic.ShalikaFourier.genericWhittakerChar`
- `Automorphic.ShalikaFourier.mul_castSucc_succ_of_isUnitUpperTriangular`, `Automorphic.ShalikaFourier.superdiagSum_mul_of_isUnitUpperTriangular`, `Automorphic.ShalikaFourier.exists_diagConj_superdiagSum_eq_weightedSuperdiag_iff`, `Automorphic.ShalikaFourier.genericWhittakerChar_mul`, `Automorphic.ShalikaFourier.norm_genericWhittakerChar_eq_one`
- `Automorphic.ShalikaFourier.sum_addChar_mul_eq_ite`, `Automorphic.ShalikaFourier.fourier_inversion_addChar`, `Automorphic.ShalikaFourier.plancherel_addChar`
- `Automorphic.ShalikaFourier.unipShear2`, `Automorphic.ShalikaFourier.diagLift2`, `Automorphic.ShalikaFourier.IsUnipotentCuspidal2`, `Automorphic.ShalikaFourier.IsMirabolicTorusInvariant2`, `Automorphic.ShalikaFourier.IsWhittakerFunction2`, `Automorphic.ShalikaFourier.whittakerCoeff2`, `Automorphic.ShalikaFourier.mirabolicLift2`, `Automorphic.ShalikaFourier.mirabolicPoincare2`
- `Automorphic.ShalikaFourier.whittakerCoeff2_unipShear2_mul`, `Automorphic.ShalikaFourier.kirillov_fourier_expansion2`, `Automorphic.ShalikaFourier.piatetskiShapiro_shalika_unfolding2`, `Automorphic.ShalikaFourier.mirabolic_parseval2`, `Automorphic.ShalikaFourier.mirabolic_rankinSelberg_whittaker2`, `Automorphic.ShalikaFourier.mirabolic_rankinSelberg_weighted_sum2`
- `Automorphic.ShalikaFourier.heisenbergMat3`, `Automorphic.ShalikaFourier.stdWhittakerAtom2`, `Automorphic.ShalikaFourier.stdMirabolicWave2`, `Automorphic.ShalikaFourier.weylMirabolicWave2`, `Automorphic.ShalikaFourier.not_isUnipotentCuspidal2_const_one`, `Automorphic.ShalikaFourier.exists_isUnipotentCuspidal2_ne_sum_whittakerCoeff2_zmod3`

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Generic Unipotent Whittaker Characters and Mirabolic Fourier Unfolding. (98 declarations; Yamana 2013; Shahidi 1981)

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Ginzburg, Rallis & Soudry 2011](https://doi.org/10.1142/7742), *The Descent Map from Automorphic Representations of GL(n) to Classical Groups*; [Yamana 2013](https://doi.org/10.1007/s00222-013-0476-x), *L-functions and theta correspondence for classical groups*; [Shahidi 1981](https://doi.org/10.2307/2374219), *On Certain L-Functions*


### Shintani's Minuscule Hecke-Pieri Recurrence and Spherical Whittaker Uniqueness

`PaperLib.NumberTheory.Automorphic.ShintaniPieriRecurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Automorphic/ShintaniPieriRecurrence.lean) · 70 public theorems · 14 definitions · 1,442 lines

Formalization of Shintani's (1976) minuscule Hecke-Pieri recurrence, the Iwahori-Matsumoto unipotent coset-dimension modular cancellation identity, the coweight and Laurent dual Pieri formulas, and the existence and uniqueness of normalized spherical Whittaker functions on $\mathrm{GL}_n$:

- **Minuscule binary coweights, vertical strips, and coweight dual Pieri rule**: `indicatorCoweight`, `minusculeVectors`, `fundamentalCoweight`, `card_minusculeVectors`, `antitone_add_iff_exists_isVerticalStrip`, `isVerticalStrip_iff_exists_mem_minusculeVectors`, `esymm_mul_diagramSchurPoly_ofRowLensFin`, and `eval_esymm_mul_diagramSchurPoly_ofRowLensFin`.
- **Laurent coweight twist on $\mathbb{Z}^n$**: `schurWhittaker`, `shintaniLaurentEval`, `shintaniLaurentEval_natCast`, `shintaniLaurentEval_add_const`, and `eval_esymm_mul_shintaniLaurentEval`.
- **Minuscule Hecke coset dimension and modular half-density cancellation**: `weylTwoRho`, `oneZeroPairs`, `zeroOnePairs`, `cosetDim`, `modularHalfDensity`, `two_mul_cosetDim_eq_add_sum_weylTwoRho`, `cosetCard_mul_modularHalfDensity_eq`, `whittaker_eq_zero_of_not_antitone`, and `heckeCosetSum_modularHalfDensity_eq`.
- **Shintani's uniqueness theorem and explicit Schur-Whittaker formula**: `coweightPotential`, `coweightPotential_lt_fundamentalCoweight`, `exists_antitone_add_fundamentalCoweight_eq`, `IsShintaniPieriSol`, `IsLaurentPieriSol`, `existsUnique_isShintaniPieriSol`, `existsUnique_isLaurentPieriSol`, `not_unique_without_first_pieri`, `not_unique_without_second_pieri`, and explicit $\mathrm{GL}_2, \mathrm{GL}_3$ evaluations.

**Public declarations** (extracted from source; the module docstring lists none)

`indicatorCoweight`, `indicatorCoweight_apply`, `indicatorCoweight_empty`, `indicatorCoweight_univ`, `indicatorCoweight_le_one`, `sum_indicatorCoweight`, `indicatorCoweight_injective`, `minusculeVectors`, `fundamentalCoweight`, `fundamentalCoweight_apply`, `fundamentalCoweight_zero`, `mem_minusculeVectors_iff`, `card_minusculeVectors`, `minusculeVectors_zero`, `minusculeVectors_self`, `minusculeVectors_eq_empty_of_lt`, `antitone_fundamentalCoweight`, `sum_fundamentalCoweight`, `fundamentalCoweight_mem_minusculeVectors`, `diagramSchurPoly_fundamentalCoweight`, `not_antitone_add_iff_exists_eq_and_zero_one`, `antitone_add_iff_exists_isVerticalStrip`, `isVerticalStrip_iff_exists_mem_minusculeVectors`, `esymm_mul_diagramSchurPoly_ofRowLensFin`, `eval_esymm_mul_diagramSchurPoly_ofRowLensFin`, `schurWhittaker`, `schurWhittaker_of_antitone`, `schurWhittaker_of_not_antitone`, `schurWhittaker_zero`, `schurWhittaker_fundamentalCoweight`, `shintaniLaurentEval`, `shintaniLaurentEval_of_not_antitone`, `shintaniLaurentEval_natCast`, `shintaniLaurentEval_zero`, `shintaniLaurentEval_add_const`, `eval_esymm_mul_shintaniLaurentEval`, `weylTwoRho`, `weylTwoRho_apply`, `sum_weylTwoRho`, `oneZeroPairs` …

**Sources**: [Shintani 1976](https://doi.org/10.3792/pja/1195518347), *On an explicit formula for class-1 Whittaker functions on GL_n over p-adic fields*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Iwahori & Matsumoto 1965](https://doi.org/10.1007/bf02684396), *On some Bruhat decomposition and the structure of the Hecke rings of p-adic Chevalley groups*


### Siegel Parabolic Generators, Bruhat Identities, and Unitary Weil Operators

`PaperLib.NumberTheory.Automorphic.SiegelBruhatGenerator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Automorphic/SiegelBruhatGenerator.lean) · 85 public theorems · 50 definitions · 1,408 lines

Flags: 4 formalization caveats

Block-matrix algebra of $U(r, r)$ over a commutative star-ring $E$, paired with André Weil's and Atsushi Ichino's operator formulas for the unitary oscillator representation $\omega_{V, \chi}$ on $r$-tuples in a Hermitian module $(V, H)$: Siegel parabolic and Weyl generators, single-cell Bruhat factorization, Gram equivariance, Plancherel inversion, unit-norm Gauss sums, and counterexamples.

**Public declarations** (extracted from source; the module docstring lists none)

`IsHermitianMat`, `isHermitianMat_iff`, `isHermitianMat_one`, `isHermitianMat_neg`, `isHermitianMat_inv`, `splitForm`, `splitForm_sq`, `splitForm_conjTranspose`, `splitForm_inv`, `IsSplitUnitary`, `isSplitUnitary_iff`, `isSplitUnitary_one`, `toFinTwo`, `toFinTwo_one`, `toFinTwo_mul`, `splitForm2r`, `splitForm2r_props`, `IsSplitUnitary2r`, `isSplitUnitary2r_toFinTwo`, `splitUnitarySubgroup`, `mem_splitUnitarySubgroup`, `siegelLeviMat`, `leviMat`, `siegelLeviMat_one`, `leviMat_one`, `siegelLeviMat_mul`, `leviMat_mul`, `isUnit_det_siegelLeviMat`, `isSplitUnitary_siegelLevi`, `isSplitUnitary_leviMat`, `leviMat_inv`, `siegelUnipMat`, `siegelUnipMat_zero`, `siegelUnipMat_add`, `siegelUnipMat_inv`, `isSplitUnitary_siegelUnip`, `isSplitUnitary_siegelUnip_iff`, `leviMat_conj_siegelUnip`, `siegelWeylMat`, `isSplitUnitary_siegelWeyl` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Siegel Parabolic Generators, Bruhat Identities, and Unitary Weil Operators. (85 declarations; Kudla & Rallis 1994; Ichino 2004)

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Ginzburg, Rallis & Soudry 2011](https://doi.org/10.1142/7742), *The Descent Map from Automorphic Representations of GL(n) to Classical Groups*; [Kudla & Rallis 1994](https://doi.org/10.2307/2118540), *A Regularized Siegel-Weil Formula: The First Term Identity*; [Ichino 2004](https://doi.org/10.1007/s00209-003-0580-5), *A regularized Siegel-Weil formula for unitary groups*


### Unramified Unitary Siegel Euler Factors, Critical Specialization, and Hermitian Congruence

`PaperLib.NumberTheory.Automorphic.SiegelDensityEuler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Automorphic/SiegelDensityEuler.lean) · 75 public theorems · 29 definitions · 1,197 lines

This module formalizes the algebraic Hermitian-congruence invariance, Weil--Siegel critical parameter algebra, unramified unitary Euler factors, and reciprocal partial normalizing products associated with unramified unitary Siegel Eisenstein series:

1. **Involutive Hermitian matrices and unimodular congruence**: Over any commutative ring `R` equipped with a ring endomorphism `σ : R →+* R`, we define the `σ`-transpose `involutiveTranspose σ A`, the Hermitian matrix predicate `IsHermitianMat`, and the Hermitian congruence action `hermitianCongruence σ U β = U^{σᵀ} β U`. Over `ℂ` with complex conjugation, `IsHermitianMat` coincides with `βᴴ = β`, and unimodular congruence (`IsUnit U.det`) preserves Hermitian symmetry, determinant invertibility, `FiniteMultiplicity`, and the `π_v`-adic determinant valuation multiplicity `detMultiplicity`.
2. **Weil--Siegel critical point in characteristic zero**: Over any field `K` of characteristic zero, the critical parameter `weilSiegelCriticalPoint K m_V m = ((m_V : K) - (m : K)) / 2` satisfies `2 * s₀ + m = m_V` and the step-exponent relation `2 * s₀ + m - j = m_V - j` for `0 ≤ j < m ≤ m_V`.
3. **Unramified spherical Euler factors, critical specialization, and rank-one singular sums**: For an unramified unitary place `P = (q_v, ω_v)` with residue cardinality `q_v` and quadratic character sign `ω_v`, we define the analytic spherical Euler product `sphericalEulerProduct` and the closed-form unimodular Euler factor `unimodularEulerFactor`, prove critical-point specialization `sphericalEulerProduct P m_V m s₀ = unimodularEulerFactor P m_V m` for `m ≤ m_V`, and show `unimodularEulerFactor ∉ {0, 1}` when `1 ≤ m ≤ m_V`, `2 ≤ q_v`, and `ω_v ^ 2 = 1`. For rank one (`m = 1`), we define the guarded nonsingular geometric singular polynomial `rankOneSingularFactor` and `rankOneArithSingularFactor` (requiring `FiniteMultiplicity π_v β.det`, noting that higher-rank non-unimodular singular polynomials depend on all elementary divisors rather than `det β` alone).
4. **Local and partial reciprocal Siegel normalizers**: We define the critical local normalizer `criticalLocalNormalizer` and finite-place products `partialUnimodularEulerProduct` and `partialSiegelNormalizer`, proving disjoint-union multiplicativity, reciprocal cancellation `d_m^T(s₀) * α^T = 1`, split vs. inert formulas, and the odd-`m_V` rank-one quadratic norm identity.
5. **Concrete rank-one to rank-three realizations and sharpness counterexamples**: Ground verifications over `ℂ`, `ℤ`, and `ℤ[i]` at `q_v ∈ {2, 3, 5}`, paired with sharpness counterexamples for boundary vanishing at `s = -1/2`, singular Hermitian matrices failing both `IsUnit det` and `FiniteMultiplicity`, complex symmetric non-Hermitian matrices, off-critical shifts, supercritical rank truncation (`m > m_V`), and non-unimodular congruence.

**Main definitions**

- `PaperLib.NumberTheory.Automorphic.SiegelDensityEuler.involutiveTranspose`, `IsHermitianMat`, `hermitianCongruence`
- `PaperLib.NumberTheory.Automorphic.SiegelDensityEuler.weilSiegelCriticalPoint`
- `PaperLib.NumberTheory.Automorphic.SiegelDensityEuler.UnramifiedUnitaryPlace`, `detMultiplicity`, `sphericalEulerProduct`, `unimodularEulerFactor`, `rankOneSingularFactor`, `rankOneArithSingularFactor`
- `PaperLib.NumberTheory.Automorphic.SiegelDensityEuler.criticalLocalNormalizer`, `partialUnimodularEulerProduct`, `partialSiegelNormalizer`

**Main results**

- `isHermitianMat_hermitianCongruence`, `isUnit_det_hermitianCongruence_iff`, `detMultiplicity_hermitianCongruence`
- `sphericalEulerProduct_at_critical`, `unimodularEulerFactor_ne_zero`, `unimodularEulerFactor_ne_one`, `rankOneSingularFactor_at_critical`
- `criticalLocalNormalizer_mul_euler`, `partialSiegelNormalizer_mul_euler`, `unimodularEulerFactor_split_ne_inert_rankOne`, `unimodularEulerFactor_split_mul_inert_rankOne`

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Unramified Unitary Siegel Euler Factors, Critical Specialization, and Hermitian Congruence. (75 declarations; Kudla & Rallis 1994; Ichino 2004)

**Sources**: [Shimura 1997](https://doi.org/10.1090/cbms/093), *Euler Products and Eisenstein Series*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Ginzburg, Rallis & Soudry 2011](https://doi.org/10.1142/7742), *The Descent Map from Automorphic Representations of GL(n) to Classical Groups*; [Kudla & Rallis 1994](https://doi.org/10.2307/2118540), *A Regularized Siegel-Weil Formula: The First Term Identity*; [Ichino 2004](https://doi.org/10.1007/s00209-003-0580-5), *A regularized Siegel-Weil formula for unitary groups*


