# Weyl Algebra

Area `PaperLib.RingTheory.WeylAlgebra` of DeepMind's PaperLib: 27 modules, 1,466 public theorems, 365 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AzumayaSplit` | 54 | Polynomial Azumaya Splitting and Trace Formulas for the Weyl Algebra in Prime Characteristic |
| `CharP` | 51 | Characteristic-Free PBW Basis and Positive-Characteristic Center of the First Weyl Algebra |
| `DualSpectralComplex` | 23 | Graded-Dual Spectral Complex for Strict Free Resolutions over the Weyl Algebra |
| `DuhamelSymmetrization` | 18 | Noncommutative Duhamel--Bernoulli Identities and PBW Symmetrization |
| `Extended` | 111 | Extended Weyl Algebras, Excess Gradings, Formal Adjoints, and Deformed Weyl Algebras |
| `FockSpace` | 47 | Bargmann–Fock Space, Unitary Bogoliubov Equivalences, and Particle-Number Sectors |
| `GaleDual` | 46 | Toric Matrices, Gale Duality, and Block-Form GKZ Configurations |
| `GammaSeries` | 41 | Formal and Analytic GKZ $\Gamma$-Series and Shifted Series Weyl Modules |
| `GeneralizedWeylAlgebra/Basic` | 101 | Degree-One Generalized Weyl Algebras |
| `GeneralizedWeylAlgebra/Quantum` | 57 | Quantum Generalized Weyl Algebras and Kitchin's Derivation Theorem |
| `GlobalDimension` | 7 | Global Dimension of the Weyl Algebra, Holonomic Purity, and Bernstein Duality |
| `Hereditary` | 8 | Characteristic Dichotomy for Heredity of the First Weyl Algebra |
| `HomologicalDuality` | 34 | Weyl Algebra Transposition, Homological Duality, and Biduality on Finite Resolutions |
| `Hypergeometric` | 87 | Euler Operators, Partial Fourier–Laplace Symmetries, and $A$-Hypergeometric Modules |
| `LeftOre` | 28 | Left Ore Domain Property of the First Weyl Algebra and Finite Left-Ideal Intersections |
| `LieWeylRealization` | 53 | Explicit Polynomial Differential Operator Realization of Lie Algebras |
| `NormalOrdering` | 27 | Katriel Normal Ordering and Stirling Expansions of Euler Powers |
| `OrderedEval` | 34 | Canonical $*$-Involution, Generator Support, and PBW Algebraic Independence |
| `PolynomialBasis` | 73 | Polynomial Differential Operator Representation and PBW Basis of the Weyl Algebra |
| `PolynomialKernel` | 34 | Polynomial Solution Spaces of Linear Partial Differential Operators |
| `PositiveCharacteristic` | 64 | Positive-Characteristic Center, Restricted PBW Basis, and Tsuchimoto Bases |
| `Presentation` | 82 | Presentation and Symmetries of the Weyl Algebra |
| `QWeylAlgebra/Automorphism` | 29 | Automorphism Group and Domain Structure of the Quantized Weyl Algebra |
| `QWeylAlgebra/Basic` | 126 | Generalized $q$-Weyl Algebras, PBW Basis, and Word Normal Ordering |
| `Simplicity` | 63 | Faithfulness, Center, and Simplicity of the Weyl Algebra |
| `SkewField` | 46 | Skew Fields, Simple Polynomial Modules, and Rational Ore Localizations of Weyl Algebras |
| `UniversalPBW` | 122 | Universal PBW Basis, Base Change, Total Degree Filtration, and Jacobson Commutator Powers |

### Polynomial Azumaya Splitting and Trace Formulas for the Weyl Algebra in Prime Characteristic

`PaperLib.RingTheory.WeylAlgebra.AzumayaSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/AzumayaSplit.lean) · 54 public theorems · 13 definitions · 1,462 lines

In prime characteristic `p`, the universal Weyl algebra `WeylAlgebra R σ` splits after polynomial extension over its central `p`-th power variables into the endomorphism algebra of the rank-`p ^ |σ|` free module `(σ → Fin p) → MvPolynomial (σ ⊕ σ) R` modeling `S[T_i | i ∈ σ] / (T_i^p | i ∈ σ)` over `S = MvPolynomial (σ ⊕ σ) R`.

**Main declarations**

- `WeylAlgebra.truncNuX`, `WeylAlgebra.truncNuD`, `WeylAlgebra.truncNu`, `WeylAlgebra.truncNuHat`, `WeylAlgebra.isWeylPair_truncNu`, `WeylAlgebra.truncNu_pow_char_eq_zero`, `WeylAlgebra.truncNuHat_pow_char_eq_zero`, `WeylAlgebra.lie_truncNu_truncNu`, `WeylAlgebra.lie_truncNuHat_truncNu`, `WeylAlgebra.lie_truncNuHat_truncNuHat`: truncated Weyl and symplectic dual operators with `p`-th power nilpotency and commutation laws.
- `WeylAlgebra.truncNuMonomial`, `WeylAlgebra.linearIndependent_truncNuMonomial`, `WeylAlgebra.span_range_truncNuMonomial_eq_top`, `WeylAlgebra.truncNuBasis`: restricted truncated monomial basis of `Module.End S ((σ → Fin p) → S)`.
- `WeylAlgebra.truncCoordDeriv`, `WeylAlgebra.azumayaSplitAlgHom`, `WeylAlgebra.azumayaSplitAlgHom_gen_pow_char`, `WeylAlgebra.truncCentralizerOp`, `WeylAlgebra.commute_truncCentralizerOp_azumayaSplitAlgHom`: polynomial Azumaya splitting homomorphism and commuting symplectic centralizer operators.
- `WeylAlgebra.azumayaSplitMonomial`, `WeylAlgebra.azumayaSplitMonomial_sub_truncNuBasis_mem_span`, `WeylAlgebra.azumayaSplitBasis`, `WeylAlgebra.azumayaSplitAlgHom_injective`: unitriangularity, Azumaya splitting basis, and injectivity for finite `σ`.
- `WeylAlgebra.trace_truncNuMonomial`, `WeylAlgebra.trace_azumayaSplitMonomial`, `WeylAlgebra.trace_eq_neg_one_pow_mul_repr_top`, `WeylAlgebra.trace_azumayaSplitMonomial_top_zmod_two`, `WeylAlgebra.azumayaSplitAlgHom_X_ne_zero_zmod_two`: trace extraction formulas via Wilson's theorem and `ZMod 2` witnesses on `Fin 1`.

**Literature-linked results**

- *theorem, exact match* — Truncated polynomial Weyl operators, Azumaya splitting homomorphism over the central polynomial ring, centralizer operators, and split endomorphism basis. (6 declarations; Tsuchimoto 2005; McConnell & Robson 2001)
- *theorem, exact match* — Injectivity of the Azumaya splitting homomorphism, centralizer commutation, and trace identity extracting the top-degree (p - 1)-power monomial coefficient. (6 declarations; Tsuchimoto 2005; McConnell & Robson 2001)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Coutinho 1995](https://doi.org/10.1017/cbo9780511623653), *A Primer of Algebraic D-Modules*; [Tsuchimoto 2005](https://doi.org/10.18910/7472), *Endomorphisms of Weyl algebra and p-curvatures*


### Characteristic-Free PBW Basis and Positive-Characteristic Center of the First Weyl Algebra

`PaperLib.RingTheory.WeylAlgebra.CharP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/CharP.lean) · 51 public theorems · 13 definitions · 1,437 lines

This module develops the characteristic-free Ore-extension structure of the first Weyl algebra `WeylAlgebra R Unit` over an arbitrary commutative ring `R`, and establishes the positive-characteristic structure theorems over an integral domain `R` of prime characteristic `p`:

- **Ore-extension isomorphism** (`WeylAlgebra.oreExtensionAlgEquiv`): over any commutative ring `R`, `WeylAlgebra R Unit` is canonically isomorphic as an `R`-algebra to the differential-operator Ore extension `TauCeti.OreExtension (AlgHom.id R R[X]) (polyDerivSigma R)` over `R[X]`.
- **Characteristic-free PBW basis and domain property**: transferring the Ore monomial basis yields explicit PBW coefficient extraction `WeylAlgebra.pbwCoeff : WeylAlgebra R Unit → ℕ → ℕ → R` (satisfying `∑ p ∈ s, pbwCoeff w p.1 p.2 • (X R () ^ p.1 * D R () ^ p.2) = w`), extensionality `WeylAlgebra.pbwCoeff_ext`, the free `R`-basis `WeylAlgebra.pbwBasisUnit` indexed by `ℕ × ℕ`, and the characteristic-free domain theorem `WeylAlgebra.isDomain_unit` whenever `R` is an integral domain.
- **Exact commutation formulas for `pbwCoeff`**: multiplying on the left or right by `X` or `D` recovers the exact PBW coefficients, giving coefficient criteria for commuting with `X R ()` (`WeylAlgebra.commute_X_iff_pbwCoeff`) and `D R ()` (`WeylAlgebra.commute_D_iff_pbwCoeff`), and hence for membership in the center.
- **Positive-characteristic center, centralizer of `X`, and rank `p ^ 2`**: over an integral domain `R` of characteristic `p > 0`:
1. `WeylAlgebra.mem_center_iff_pbwCoeff_charP`: $w \in Z(A_1(R))$ iff every nonzero PBW coefficient `pbwCoeff w i j` has `p ∣ i` and `p ∣ j`, equivalently `Subalgebra.center R (WeylAlgebra R Unit) = Algebra.adjoin R {X R () ^ p, D R () ^ p}`.
2. `WeylAlgebra.centralizer_X_eq_adjoin_charP`: the centralizer of `X R ()` in `WeylAlgebra R Unit` equals `Algebra.adjoin R {X R (), D R () ^ p}` and is **not** finitely generated as a module over `Algebra.adjoin R {X R ()}` (`WeylAlgebra.not_finite_centralizer_X_over_adjoin_X`).
3. `WeylAlgebra.centerBasisUnitCharP`: `WeylAlgebra R Unit` is a free module over its center `Subring.center (WeylAlgebra R Unit)` with explicit basis `{X R () ^ a * D R () ^ b | (a, b) : Fin p × Fin p}`, hence finitely generated of rank `p ^ 2` (`WeylAlgebra.finite_over_center_unit_charP`, `WeylAlgebra.finrank_over_center_unit_charP`).
- **Two-variable tensor decomposition and centralizer of `X 0` in `A_2(R)`**: over any commutative ring `R`, `WeylAlgebra.tensorUnitAlgEquivFin2` identifies `WeylAlgebra R Unit ⊗[R] WeylAlgebra R Unit ≃ₐ[R] WeylAlgebra R (Fin 2)`. Over an integral domain `R` of characteristic `p`, `WeylAlgebra.centralizer_X_fin2_eq_adjoin_charP` proves that the centralizer of `X R 0` in `WeylAlgebra R (Fin 2)` equals `R[X 0, D 0 ^ p, X 1, D 1]`, and over any nontrivial commutative ring `R` it is **noncommutative** (`WeylAlgebra.not_commute_centralizer_X_fin2`).

**Main declarations**

- `WeylAlgebra.polyDerivSigma`, `WeylAlgebra.oreExtensionAlgEquiv`, `WeylAlgebra.isDomain_unit`: characteristic-free Ore-extension equivalence and domain theorem for `WeylAlgebra R Unit`.
- `WeylAlgebra.pbwCoeff`, `WeylAlgebra.pbwCoeff_ext`, `WeylAlgebra.pbwCoeff_X_pow_mul_D_pow`, `WeylAlgebra.pbwCoeff_X_mul`, `WeylAlgebra.pbwCoeff_mul_X`, `WeylAlgebra.pbwCoeff_D_mul`, `WeylAlgebra.pbwCoeff_mul_D`, `WeylAlgebra.pbwCoeffFinsupp`, `WeylAlgebra.pbwBasisUnit`: characteristic-free PBW coordinates and free `R`-basis of `WeylAlgebra R Unit`.
- `WeylAlgebra.commute_X_iff_pbwCoeff`, `WeylAlgebra.commute_D_iff_pbwCoeff`, `WeylAlgebra.mem_center_iff_pbwCoeff_charP`, `WeylAlgebra.center_eq_adjoin_charP`: exact characterization of the center $Z(A_1(R)) = R[X^p, D^p]$ in positive characteristic `p`.
- `WeylAlgebra.centralizer_X_eq_adjoin_charP`, `WeylAlgebra.not_finite_centralizer_X_over_adjoin_X`: characterization and non-finiteness of the centralizer $B_X = R[X, D^p]$ over $R[X]$.
- `WeylAlgebra.centerBasisUnitCharP`, `WeylAlgebra.finite_over_center_unit_charP`, `WeylAlgebra.finrank_over_center_unit_charP`: free basis of size `p ^ 2` for `WeylAlgebra R Unit` over `Subring.center (WeylAlgebra R Unit)`.
- `WeylAlgebra.tensorUnitAlgEquivFin2`, `WeylAlgebra.generators_mem_centralizer_X_fin2`, `WeylAlgebra.centralizer_X_fin2_eq_adjoin_charP`, `WeylAlgebra.not_commute_centralizer_X_fin2`: tensor-product decomposition $A_1(R) \otimes_R A_1(R) \simeq A_2(R)$, exact identification $C_{A_2(R)}(X_0) = R[X_0, D_0^p, X_1, D_1]$, and noncommutativity.

**Literature-linked results**

- *theorem, exact match* — Ore-extension isomorphism for A₁(R), PBW coordinates and basis, positive-characteristic center basis, and tensor isomorphism A₁ ⊗ A₁ ≃ A₂. (6 declarations; McConnell & Robson 2001; Goodearl 1992)
- *theorem, exact match* — Domain property of A₁(R), exact center Z(A₁) = R[X^p, D^p] in characteristic p, rank p² freeness over the center, and noncommutativity of the centralizer of X₁ in A₂. (7 declarations; McConnell & Robson 2001; Tsuchimoto 2005; Goodearl 1992)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Coutinho 1995](https://doi.org/10.1017/cbo9780511623653), *A Primer of Algebraic D-Modules*; [Goodearl 1992](https://doi.org/10.1016/s0021-8693(05)80036-5), *Prime ideals in skew polynomial rings and quantized Weyl algebras*; [Tsuchimoto 2005](https://doi.org/10.18910/7472), *Endomorphisms of Weyl algebra and p-curvatures*


### Graded-Dual Spectral Complex for Strict Free Resolutions over the Weyl Algebra

`PaperLib.RingTheory.WeylAlgebra.DualSpectralComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/DualSpectralComplex.lean) · 23 public theorems · 30 definitions · 1,142 lines

Constructs the Bernstein-transposed graded involution `twistGradedAlgEquiv` on `MvPolynomial (σ ⊕ σ) K`, the shifted good dual filtration `dualFiltration` on the dual cochain complex of a `StrictBernsteinFreeResolution`, and the graded-dual spectral-page identification between the `E_1` graded cohomology `gradedCochainH` and the homogeneous pieces of `Ext^j(gr M, G)` over characteristic-zero fields under standard Lean axioms.

**Main definitions**

- `PaperLib.WeylAlgebra.twistGradedAlgEquiv`: graded `K`-algebra involution on `MvPolynomial (σ ⊕ σ) K` fixing `X (.inl i)` and negating `X (.inr i)`.
- `PaperLib.WeylAlgebra.toFiniteProjResolution`: conversion of a `StrictBernsteinFreeResolution` into a `FiniteProjResolution` of length `2 * Fintype.card σ`.
- `PaperLib.WeylAlgebra.dualMaxShift` and `PaperLib.WeylAlgebra.dShift`: uniform shift bound and complementary dual shifts for a `StrictBernsteinFreeResolution`.
- `PaperLib.WeylAlgebra.dualFreeEquiv` and `PaperLib.WeylAlgebra.dualFiltration`: left `WeylAlgebra K σ`-linear identification of the dual of a finite free module and its shifted good filtration.
- `PaperLib.WeylAlgebra.gradedResAug`, `PaperLib.WeylAlgebra.gradedResDiff`, `PaperLib.WeylAlgebra.gradedDualPiece`, `PaperLib.WeylAlgebra.gradedDualDiff`, `PaperLib.WeylAlgebra.gradedDualCoboundary`, `PaperLib.WeylAlgebra.gradedDualH`, and `PaperLib.WeylAlgebra.gradedDualHPiece`: associated graded free resolution, `ℤ`-graded dual complex, and `ℤ`-graded cohomology pieces.
- `PaperLib.WeylAlgebra.gradedDualHEquivExt` and `PaperLib.WeylAlgebra.gradedCochainHDualFiltrationEquiv`: identification of `gradedDualH` with `Ext^j(gr M, MvPolynomial (σ ⊕ σ) K)` and of the `(j, p)`-graded cohomology of `dualFiltration` with `gradedDualHPiece`.

**Main results**

- `PaperLib.WeylAlgebra.mem_gradedZPiece_twistGradedAlgEquiv_iff`: `twistGradedAlgEquiv` preserves every `ℤ`-graded piece `gradedZPiece`.
- `PaperLib.WeylAlgebra.associatedGradedBernsteinEquiv_twistGradedAlgEquiv_symm_symbol` and `PaperLib.WeylAlgebra.twistGradedAlgEquiv_symm_symbol_twist`: compatibility of `twistGradedAlgEquiv` with the principal symbol of `WeylAlgebra.twist`.
- `PaperLib.WeylAlgebra.isGoodModuleFiltration_dualFiltration` and `PaperLib.WeylAlgebra.isFilteredLinearMap_dualProjDiff`: `dualFiltration` is a good Bernstein module filtration and `dualProjDiff` is filtered.
- `PaperLib.WeylAlgebra.isInternal_gradedDualPiece` and `PaperLib.WeylAlgebra.isInternal_gradedDualHPiece`: internal `ℤ`-graded direct-sum decompositions on the graded dual complex and its cohomology.

**Literature-linked results**

- *theorem, exact match* — Graded Bernstein involution, dual shifted filtration on Hom_A(F•, A), graded dual cohomology, and E₁ identification with Ext^j(gr M, gr A). (9 declarations; Björk 1979; Roos 1972; Bernstein 1971)
- *theorem, exact match* — Compatibility of principal symbols with Bernstein transposition, goodness of the shifted dual filtration, and internal grading decompositions. (6 declarations; Björk 1979; Roos 1972)

**Sources**: [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Coutinho 1995](https://doi.org/10.1017/cbo9780511623653), *A Primer of Algebraic D-Modules*; [Hotta, Takeuchi & Tanisaki 2008](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Roos 1972](https://openalex.org/W399934569), *Détermination de la dimension homologique globale des algèbres de Weyl*; [Bernstein 1971](https://doi.org/10.1007/bf01076413), *Modules over a ring of differential operators. Study of the fundamental solutions of equations with constant coefficients*


### Noncommutative Duhamel--Bernoulli Identities and PBW Symmetrization

`PaperLib.RingTheory.WeylAlgebra.DuhamelSymmetrization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/DuhamelSymmetrization.lean) · 18 public theorems · 8 definitions · 1,228 lines

This module proves two foundational identities connecting noncommutative Duhamel differentiation, Bernoulli numbers, and Poincaré--Birkhoff--Witt (PBW) symmetrization over rational algebras:

1. **Noncommutative Duhamel--Bernoulli identities** (`LieAlgebra.duhamel_diff_pow`, `LieAlgebra.duhamel_bernoulli`, `LieAlgebra.duhamel_bernoulli'`): in any associative algebra `A` over `ℚ` equipped with the commutator Lie bracket, the normalized divided difference `((N + 1)!)⁻¹ • ∑ j + k = N, u^j * v * u^k` expands in iterated adjoint powers `ad u ^ p`, and its Bernoulli-weighted convolution with `ad u ^ m` collapses to `(N!)⁻¹ • (v * u^N)`.
2. **Universe-polymorphic PBW symmetrization equivalence** (`UniversalEnvelopingAlgebra.symmetrizationLinearMap`, `UniversalEnvelopingAlgebra.symmetrizationEquiv`): for any Lie algebra `L` with basis `b` over a commutative `ℚ`-algebra `R` (with arbitrary universes `R : Type u`, `L : Type v`, `ι : Type w`), symmetrization defines an `R`-linear isomorphism `MvPolynomial ι R ≃ₗ[R] U(L)`, sending linear powers `(∑ tᵢ Xᵢ)^n` to `(∑ tᵢ ι(bᵢ))^n` and products `Xₐ (∑ tᵢ Xᵢ)^n` to the normalized Duhamel sum `(n + 1)⁻¹ • ∑ j + k = n, u^j ι(bₐ) u^k`.

**Main declarations**

- `LieAlgebra.duhamel_diff_pow`: noncommutative Duhamel divided-difference expansion in `ad u`.
- `LieAlgebra.duhamel_bernoulli`: Bernoulli inversion identity for Duhamel sums.
- `LieAlgebra.duhamel_bernoulli'`: symmetric variant using `bernoulli'` and `-ad u`.
- `UniversalEnvelopingAlgebra.symmetrizationLinearMap`: permutation-averaged PBW symmetrization linear map `MvPolynomial ι R →ₗ[R] UniversalEnvelopingAlgebra R L`.
- `UniversalEnvelopingAlgebra.symmetrizationLinearMap_pow_linear`, `UniversalEnvelopingAlgebra.symmetrizationLinearMap_X_mul_pow_linear`: symmetrization of linear powers and degree-one shifted linear powers.
- `UniversalEnvelopingAlgebra.symmetrizationLinearMap_bijective`, `UniversalEnvelopingAlgebra.symmetrizationEquiv`: universe-polymorphic PBW symmetrization linear equivalence and its `_apply` / `_symm_apply` API.

**Literature-linked results**

- *theorem, exact match* — PBW symmetrization linear map and linear equivalence from MvPolynomial σ k to UniversalEnvelopingAlgebra k L. (2 declarations; Dixmier 1996; Duflo 1977)
- *theorem, exact match* — Noncommutative Duhamel-Bernoulli identities, symmetrization on powers of linear forms, and bijectivity of the PBW symmetrization map. (6 declarations; Dixmier 1996; Duflo 1977)

**Sources**: [Dixmier 1996](https://doi.org/10.1090/gsm/011), *Enveloping Algebras*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Duflo 1977](https://doi.org/10.24033/asens.1327), *Opérateurs différentiels bi-invariants sur un groupe de Lie*


### Extended Weyl Algebras, Excess Gradings, Formal Adjoints, and Deformed Weyl Algebras

`PaperLib.RingTheory.WeylAlgebra.Extended` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/Extended.lean) · 111 public theorems · 22 definitions · 1,351 lines

This module constructs the extended Weyl algebra $\mathcal{W}(R, E, \varphi, \sigma)$ over a commutative ring $R$ and an additive abelian group $E$ equipped with $\varphi : E \to_+ R$ and $\sigma \in E$, as the Ore extension of $R[E]$ by $\delta(e^\alpha) = \varphi(\alpha) e^{\alpha - \sigma}$. We develop its PBW coordinates, $E$-excess grading and balanced subalgebra, formal adjoint anti-automorphism, generalized Boole and Toscano--Maier identities, faithful embeddings of `WeylAlgebra R Unit` and `DeformedWeylAlgebra R s`, and rational witnesses.

**Main declarations**

- `WeylAlgebra.groupAlgDeriv`, `WeylAlgebra.ExtendedWeylAlgebra`: group-algebra derivation and extended Weyl algebra `TauCeti.OreExtension`.
- `WeylAlgebra.ExtendedWeylAlgebra.xPow`, `WeylAlgebra.ExtendedWeylAlgebra.D`, `WeylAlgebra.ExtendedWeylAlgebra.eulerOp`, `WeylAlgebra.ExtendedWeylAlgebra.isDomain`: generators $x^\alpha, D$, Euler operator $\theta = x^\sigma D$, and integral-domain criterion.
- `WeylAlgebra.ExtendedWeylAlgebra.pbwCoeff`, `WeylAlgebra.ExtendedWeylAlgebra.excessSubmodule`, `WeylAlgebra.ExtendedWeylAlgebra.balancedSubalgebra`: PBW coordinates, $E$-excess grading, and degree-$0$ balanced subalgebra.
- `WeylAlgebra.ExtendedWeylAlgebra.formalAdjointAlgEquiv`, `WeylAlgebra.ExtendedWeylAlgebra.formalAdjoint`: formal adjoint sending $x^\alpha \mapsto x^\alpha$, $D \mapsto -D$, preserving every excess submodule.
- `WeylAlgebra.ExtendedWeylAlgebra.degenerateDescFactorial_eulerOp_eq_left`, `WeylAlgebra.ExtendedWeylAlgebra.degenerateDescFactorial_eulerOp_eq_right`, `WeylAlgebra.ExtendedWeylAlgebra.xPow_mul_D_mul_xPow_pow_eq_symm`: generalized Boole and Toscano--Maier normal-ordering identities.
- `WeylAlgebra.ExtendedWeylAlgebra.toExtendedWeyl`, `WeylAlgebra.ExtendedWeylAlgebra.toExtendedWeyl_injective`: faithful embedding of `WeylAlgebra R Unit`.
- `WeylAlgebra.DeformedWeylAlgebra`, `WeylAlgebra.DeformedWeylAlgebra.zeroAlgEquiv`, `WeylAlgebra.DeformedWeylAlgebra.toWeylAlgebra`, `WeylAlgebra.DeformedWeylAlgebra.toWeylAlgebra_injective`, `WeylAlgebra.DeformedWeylAlgebra.toExtendedWeyl`: deformed Weyl algebra with $U V = V U + V^s$ and faithful embeddings into `WeylAlgebra R Unit` and `ExtendedWeylAlgebra`.
- `WeylAlgebra.ExtendedWeylAlgebra.ratExtendedWeyl_isDomain`, `WeylAlgebra.ExtendedWeylAlgebra.ratExtendedWeyl_half_notMem_balancedSubalgebra`, `WeylAlgebra.ExtendedWeylAlgebra.ratExtendedWeyl_half_notMem_range_toExtendedWeyl`, `WeylAlgebra.ExtendedWeylAlgebra.ratDeformedWeyl_noncommute`: $\mathbb{Q}$-witnesses.

**Literature-linked results**

- *theorem, exact match* — Extended Weyl algebra over R[E], Euler operator, excess grading, balanced subalgebra, formal adjoint involution, and deformed Weyl algebra. (11 declarations; Bavula & Jordan 2001; McConnell & Pettit 1988; Goodearl 1992)
- *theorem, exact match* — Commutation relations, domain criteria for extended and deformed Weyl algebras, and injective embeddings into WeylAlgebra and ExtendedWeylAlgebra. (6 declarations; Bavula & Jordan 2001; McConnell & Pettit 1988; Goodearl 1992)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Coutinho 1995](https://doi.org/10.1017/cbo9780511623653), *A Primer of Algebraic D-Modules*; [Bavula & Jordan 2001](https://doi.org/10.1090/s0002-9947-00-02678-7), *Isomorphism problems and groups of automorphisms for generalized Weyl algebras*; [McConnell & Pettit 1988](https://doi.org/10.1112/jlms/s2-38.1.47), *Crossed Products and Multiplicative Analogues of Weyl Algebras*; [Goodearl 1992](https://doi.org/10.1016/s0021-8693(05)80036-5), *Prime ideals in skew polynomial rings and quantized Weyl algebras*


### Bargmann–Fock Space, Unitary Bogoliubov Equivalences, and Particle-Number Sectors

`PaperLib.RingTheory.WeylAlgebra.FockSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/FockSpace.lean) · 47 public theorems · 18 definitions · 1,104 lines

This module develops the polynomial Bargmann–Fock representation of the universal Weyl algebra `WeylAlgebra ℂ σ`, unitary Bogoliubov mode-mixing equivalences, and the spectral decomposition of total-number-conserving elements into finite-dimensional $n$-particle sectors. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `WeylAlgebra.BargmannFockSpace`, `WeylAlgebra.toMvPoly`, `WeylAlgebra.ofMvPoly`, `WeylAlgebra.BargmannFockSpace.linearEquivMvPoly`: the complex vector space `MvPolynomial σ ℂ` equipped with the weighted Bargmann–Fock inner product `⟪P, Q⟫_ℂ` when `[Fintype σ]`.
- `WeylAlgebra.fockRep`: the faithful unital `ℂ`-algebra representation of `WeylAlgebra ℂ σ` as endomorphisms of `BargmannFockSpace σ`.
- `WeylAlgebra.weylUnitaryAlgEquiv`, `WeylAlgebra.fockUnitaryEquiv`: unitary Bogoliubov mode-mixing $*$-isomorphisms on `WeylAlgebra ℂ` and linear isometries on `BargmannFockSpace`.
- `WeylAlgebra.totalNumberOp`, `WeylAlgebra.particleSector`, `WeylAlgebra.particleSectorEquivHomogeneous`, `WeylAlgebra.particleSectorDecomposition`, `WeylAlgebra.fockRepSector`, `WeylAlgebra.fockRepComplement`: total particle number operator $N = \sum_i X_i D_i$, finite-dimensional $n$-particle sectors, orthogonal decomposition, and invariant restrictions.

**Main results**

- `WeylAlgebra.BargmannFockSpace.inner_ofMvPoly_monomial`: orthogonality and factorial norm-squared of monomials $\langle z^\alpha, z^\beta \rangle = \delta_{\alpha,\beta} \prod_i \alpha(i)!$.
- `WeylAlgebra.fockRep_injective`, `WeylAlgebra.inner_fockRep_left`, `WeylAlgebra.inner_fockRep_right`, `WeylAlgebra.isSelfAdjoint_iff_isSymmetric_fockRep`: faithfulness and exact $*$-adjointness of `fockRep`, and correspondence between algebraic self-adjointness and operator symmetry.
- `WeylAlgebra.weylUnitaryAlgEquiv_star`, `WeylAlgebra.fockUnitaryEquiv_intertwine_fockRep`: compatibility of unitary Bogoliubov equivalences with the $*$-involution and with `fockRep`.
- `WeylAlgebra.isSelfAdjoint_totalNumberOp`, `WeylAlgebra.finrank_particleSector`, `WeylAlgebra.finrank_particleSector_factorial`, `WeylAlgebra.fockRep_totalNumberOp_of_mem_particleSector`: self-adjointness of `totalNumberOp`, dimension formulas $\binom{n + |\sigma| - 1}{n}$, and scalar eigenvalue action on `particleSector σ n`.
- `WeylAlgebra.mem_particleSector_fockRep_of_commute_totalNumberOp`, `WeylAlgebra.mem_orthogonal_particleSector_fockRep_of_isSelfAdjoint`, `WeylAlgebra.mem_orthogonal_particleSector_fockRep_of_commute_totalNumberOp`, `WeylAlgebra.isSymmetric_fockRepSector`, `WeylAlgebra.isSymmetric_fockRepComplement`: invariance of `particleSector σ n` and its orthogonal complement under elements commuting with `totalNumberOp`, and symmetry of the restricted operators.

**Literature-linked results**

- *theorem, exact match* — Bargmann-Fock space, canonical creation/annihilation representation, unitary Bogoliubov automorphisms, total number operator, and finite-dimensional particle-number sectors. (8 declarations; Bargmann 1961)
- *theorem, exact match* — Factorial monomial orthogonality, adjointness of X and D, Bogoliubov intertwining, particle-sector dimensions, and sector symmetry. (7 declarations; Bargmann 1961)

**Sources**: [Coutinho 1995](https://doi.org/10.1017/cbo9780511623653), *A Primer of Algebraic D-Modules*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Bargmann 1961](https://doi.org/10.1002/cpa.3160140303), *On a Hilbert space of analytic functions and an associated integral transform. Part I*


### Toric Matrices, Gale Duality, and Block-Form GKZ Configurations

`PaperLib.RingTheory.WeylAlgebra.GaleDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/GaleDual.lean) · 46 public theorems · 8 definitions · 545 lines

This module develops a paper-independent API for integer toric matrices, Gale duality for GKZ relation lattices `WeylAlgebra.relationLattice`, $\mathrm{GL}$-invariance, and canonical block-form toric and Gale-dual matrices $(I_n \mid B)$ and $(-B / I_q)$.

**Main declarations**

- `WeylAlgebra.IsToricMatrix`, `WeylAlgebra.isToricMatrix_def`, `WeylAlgebra.isToricMatrix_iff`, `WeylAlgebra.IsToricMatrix.surjective_mulVec`, `WeylAlgebra.IsToricMatrix.exists_homogeneity_form`, `WeylAlgebra.sum_eq_zero_of_mem_relationLattice_of_isToricMatrix`, `WeylAlgebra.IsToricMatrix.units_mul_left`: toric integer matrices (maximal $\mathbb{Z}$-span and existence of a homogeneity linear form) and coordinate-sum vanishing on `relationLattice`.
- `WeylAlgebra.IsGaleDual`, `WeylAlgebra.isGaleDual_def`, `WeylAlgebra.isGaleDual_iff`, `WeylAlgebra.IsGaleDual.relationEquiv`, `WeylAlgebra.relationLattice_units_mul`, `WeylAlgebra.IsGaleDual.units_mul_left`, `WeylAlgebra.IsGaleDual.mul_units_right`, `WeylAlgebra.IsGaleDual.exists_units_mul_eq`: Gale duality between $A \in M_{n \times N}(\mathbb{Z})$ and $G \in M_{N \times q}(\mathbb{Z})$, canonical additive isomorphism $\mathbb{Z}^q \simeq_+ \mathrm{relationLattice}\,A$, $\mathrm{GL}$-invariance, and uniqueness up to right multiplication by $\mathrm{GL}_q(\mathbb{Z})$.
- `WeylAlgebra.blockToricMatrix`, `WeylAlgebra.blockGaleDual`, `WeylAlgebra.blockGammaParam`, `WeylAlgebra.blockToricMatrix_mul_blockGaleDual`, `WeylAlgebra.isGaleDual_blockToricMatrix_blockGaleDual`, `WeylAlgebra.mem_relationLattice_blockToricMatrix_iff`, `WeylAlgebra.surjective_mulVec_blockToricMatrix`, `WeylAlgebra.isToricMatrix_blockToricMatrix_of_colSum_eq_one`, `WeylAlgebra.isToricMatrix_blockToricMatrix_iff`, `WeylAlgebra.blockToricMatrix_mulVec_blockGammaParam`: canonical block-form toric matrices, block Gale duals, parameter lifting, and exact toricity criterion.
- `WeylAlgebra.appellBlockMatrix`, `WeylAlgebra.isToricMatrix_blockToricMatrix_appellBlockMatrix`, `WeylAlgebra.isGaleDual_blockToricMatrix_appellBlockMatrix`, `WeylAlgebra.not_isToricMatrix_blockToricMatrix_zero`: non-degenerate $4 \times 6$ Appell-type witness and sharpness counterexample.

**Literature-linked results**

- *theorem, exact match* — Toric matrix and Gale-dual predicates, relation-lattice isomorphism, canonical block toric/Gale-dual matrices, and Appell configuration. (7 declarations; Saito, Sturmfels & Takayama 2000; Sturmfels 1995; Gel'fand, Kapranov & Zelevinsky 1990)
- *theorem, exact match* — Homogeneity form, column-sum vanishing on the relation lattice, GL-invariance of toric/Gale-dual matrices, and block-form Gale duality. (6 declarations; Saito, Sturmfels & Takayama 2000; Sturmfels 1995; Gel'fand, Kapranov & Zelevinsky 1990)

**Sources**: [Saito, Sturmfels & Takayama 2000](https://doi.org/10.1007/978-3-662-04112-3), *Gröbner Deformations of Hypergeometric Differential Equations*; [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Gel'fand, Kapranov & Zelevinsky 1990](https://doi.org/10.1016/0001-8708(90)90048-r), *Generalized Euler integrals and A-hypergeometric functions*


### Formal and Analytic GKZ $\Gamma$-Series and Shifted Series Weyl Modules

`PaperLib.RingTheory.WeylAlgebra.GammaSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/GammaSeries.lean) · 41 public theorems · 14 definitions · 782 lines

Flags: 3 formalization caveats

This module constructs the formal shifted Laurent/Puiseux series module `PaperLib.WeylAlgebra.ShiftedFormalSeries` over `WeylAlgebra R σ`, proves that the formal Gel'fand–Kapranov–Zelevinsky (GKZ) $\Gamma$-series is a formal solution to the GKZ $A$-hypergeometric system (`WeylAlgebra.gkzBoxOp`, `WeylAlgebra.gkzEulerOp`, `WeylAlgebra.GKZModule`), and establishes the Gale-dual and block-form reductions for analytic $\Gamma$-series. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.WeylAlgebra.ShiftedFormalSeries`, `PaperLib.WeylAlgebra.ShiftedFormalSeries.shiftX`, `PaperLib.WeylAlgebra.ShiftedFormalSeries.derivD`, `PaperLib.WeylAlgebra.ShiftedFormalSeries.toEndAlgHom`: formal shifted Laurent series $\sum_{u \in \mathbb{Z}^{(\sigma)}} c_u x^{u + \gamma}$ as a left `WeylAlgebra R σ`-module.
- `PaperLib.WeylAlgebra.formalGammaSeries`, `PaperLib.WeylAlgebra.galeFormalGammaSeries`, `PaperLib.WeylAlgebra.formalGammaSeriesGKZHom`: formal GKZ $\Gamma$-series and induced `WeylAlgebra`-linear map from `GKZModule ℂ A (-α)`.
- `PaperLib.WeylAlgebra.gkzLegFactor`, `PaperLib.WeylAlgebra.gammaSeriesTerm`, `PaperLib.WeylAlgebra.analyticGammaSeries`, `PaperLib.WeylAlgebra.galeGammaSeries`, `PaperLib.WeylAlgebra.blockGammaSeriesTerm`, `PaperLib.WeylAlgebra.blockGammaSeries`: analytic $\Gamma$-series, Gale-dual reindexing, and block-form $\Gamma$-series over $\mathbb{N}^q$.

**Main results**

- `PaperLib.WeylAlgebra.ShiftedFormalSeries.isWeylPair_shiftX_derivD`, `PaperLib.WeylAlgebra.ShiftedFormalSeries.coeff_X_smul`, `PaperLib.WeylAlgebra.ShiftedFormalSeries.coeff_D_smul`, `PaperLib.WeylAlgebra.ShiftedFormalSeries.coeff_eulerOp_smul`, `PaperLib.WeylAlgebra.ShiftedFormalSeries.coeff_D_pow_smul`, `PaperLib.WeylAlgebra.ShiftedFormalSeries.coeff_noncommProd_D_pow_smul`: Weyl commutation relations and explicit coefficient action formulas on `ShiftedFormalSeries`.
- `PaperLib.WeylAlgebra.galeFormalGammaSeries_eq_formalGammaSeries`, `PaperLib.WeylAlgebra.prod_shift_mul_inv_Gamma`, `PaperLib.WeylAlgebra.gkzBoxOp_smul_formalGammaSeries`, `PaperLib.WeylAlgebra.gkzEulerOp_smul_formalGammaSeries`, `PaperLib.WeylAlgebra.formalGammaSeriesGKZHom_mkQ_one`: Gamma-shift identity and annihilation of the formal GKZ $\Gamma$-series by all GKZ box and Euler operators.
- `PaperLib.WeylAlgebra.analyticGammaSeries_eq_galeGammaSeries`, `PaperLib.WeylAlgebra.gammaSeriesTerm_blockGaleDual_eq_zero_of_neg`, `PaperLib.WeylAlgebra.gammaSeriesTerm_blockGaleDual_nat`, `PaperLib.WeylAlgebra.galeGammaSeries_blockGaleDual_eq_blockGammaSeries`, `PaperLib.WeylAlgebra.analyticGammaSeries_blockToricMatrix_eq_blockGammaSeries`: Gale-dual reindexing and reduction of block-form analytic $\Gamma$-series from $\mathbb{Z}^q$ to $\mathbb{N}^q$.
- `PaperLib.WeylAlgebra.formalGammaSeriesGKZHom_appell_ne_zero`: non-degenerate Appell-type non-triviality witness for `formalGammaSeriesGKZHom`.

**Literature-linked results**

- *theorem, exact match* — Shifted formal series Weyl module, formal/analytic GKZ Γ-series, GKZ module homomorphism, and Gale-dual / block Γ-series. (10 declarations; Saito, Sturmfels & Takayama 2000; Gel'fand, Zelevinsky & Kapranov 1989; Gel'fand, Kapranov & Zelevinsky 1990)
- *theorem, exact match* — Annihilation of formal GKZ Γ-series by toric box and Euler operators, and agreement between lattice, Gale-dual, and block-form Γ-series. (6 declarations; Saito, Sturmfels & Takayama 2000; Gel'fand, Zelevinsky & Kapranov 1989; Gel'fand, Kapranov & Zelevinsky 1990)

**Sources**: [Saito, Sturmfels & Takayama 2000](https://doi.org/10.1007/978-3-662-04112-3), *Gröbner Deformations of Hypergeometric Differential Equations*; [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Gel'fand, Zelevinsky & Kapranov 1989](https://doi.org/10.1007/bf01078777), *Hypergeometric functions and toral manifolds*; [Gel'fand, Kapranov & Zelevinsky 1990](https://doi.org/10.1016/0001-8708(90)90048-r), *Generalized Euler integrals and A-hypergeometric functions*


### Degree-One Generalized Weyl Algebras

`PaperLib.RingTheory.WeylAlgebra.GeneralizedWeylAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/GeneralizedWeylAlgebra/Basic.lean) · 101 public theorems · 25 definitions · 1,208 lines

Bavula's degree-one generalized Weyl algebra $D(\sigma, a)$ over any commutative $R$-algebra $D$ with $\sigma : D \simeq_R D$ and $a \in D$: universal presentation, faithful $\mathbb{Z}$-graded representation, normal-form $D$-bases, homogeneous multiplication, domain theorem, $a = 0$ sharpness, and first Weyl algebra realization over $R[X]$.

**Main declarations**

- `PaperLib.RingTheory.IsGWATriple`, `PaperLib.RingTheory.GeneralizedWeylAlgebra`, `PaperLib.RingTheory.GeneralizedWeylAlgebra.ι`, `PaperLib.RingTheory.GeneralizedWeylAlgebra.x`, `PaperLib.RingTheory.GeneralizedWeylAlgebra.y`, `PaperLib.RingTheory.GeneralizedWeylAlgebra.lift`, `PaperLib.RingTheory.GeneralizedWeylAlgebra.liftEquiv`, `PaperLib.RingTheory.GeneralizedWeylAlgebra.adjoin_ι_x_y_eq_top`, `PaperLib.RingTheory.GeneralizedWeylAlgebra.mapAlgEquiv`.
- `PaperLib.RingTheory.GeneralizedWeylAlgebra.genPow`, `PaperLib.RingTheory.GeneralizedWeylAlgebra.faithfulRep`, `PaperLib.RingTheory.GeneralizedWeylAlgebra.faithfulRep_injective`, `PaperLib.RingTheory.GeneralizedWeylAlgebra.ι_injective`, `PaperLib.RingTheory.GeneralizedWeylAlgebra.leftBasis`, `PaperLib.RingTheory.GeneralizedWeylAlgebra.rightRepr`, `PaperLib.RingTheory.GeneralizedWeylAlgebra.gradedPiece`, `PaperLib.RingTheory.GeneralizedWeylAlgebra.isInternal_gradedPiece`, `PaperLib.RingTheory.GeneralizedWeylAlgebra.mulFactor`, `PaperLib.RingTheory.GeneralizedWeylAlgebra.genPow_mul_genPow`, `PaperLib.RingTheory.GeneralizedWeylAlgebra.instGradedAlgebra`.
- `PaperLib.RingTheory.GeneralizedWeylAlgebra.isDomain`, `PaperLib.RingTheory.GeneralizedWeylAlgebra.not_isDomain_zero`, `PaperLib.RingTheory.GeneralizedWeylAlgebra.polynomialShiftSubOne`, `PaperLib.RingTheory.GeneralizedWeylAlgebra.y_mul_x_sub_x_mul_y_polynomialShiftSubOne`.

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Bavula 1996](https://doi.org/10.1080/00927879608825683), *Filter dimension of algebras and modules, a simplicity criterion of generalized weyl algebras*; [Bavula & Jordan 2001](https://doi.org/10.1090/s0002-9947-00-02678-7), *Isomorphism problems and groups of automorphisms for generalized Weyl algebras*; [Drozd, Guzner & Ovsienko 1996](https://doi.org/10.1006/jabr.1996.0270), *Weight Modules over Generalized Weyl Algebras*


### Quantum Generalized Weyl Algebras and Kitchin's Derivation Theorem

`PaperLib.RingTheory.WeylAlgebra.GeneralizedWeylAlgebra.Quantum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/GeneralizedWeylAlgebra/Quantum.lean) · 57 public theorems · 17 definitions · 1,226 lines

Specialization of degree-one generalized Weyl algebras $D(\sigma, a)$ to the Laurent polynomial ring $K[t^{\pm 1}]$ with multiplicative scaling $\sigma_\gamma(t) = \gamma t$ ($\gamma \in K^\times$):

1. **Scaling automorphism, quantum GWAs, and scalar derivations**: `PaperLib.LaurentPolynomial.rescaleAlgEquiv`, `PaperLib.RingTheory.QuantumGWA K γ a`, canonical generators (`t`, `tInv`, `tUnit`, `x`, `y`), generation by $\{t, t^{-1}, x, y\}$ (`adjoin_t_tInv_x_y_eq_top`), derivation extensionality (`ext_derivation`), and $\mathbb{Z}$-grading scalar derivations `scalarDerivation` ($\delta_\lambda$).
2. **Center**: over an integral domain $K$ with $\gamma \in K^\times$ of infinite order, $Z(K[t^{\pm 1}](\sigma_\gamma, a)) = K \cdot 1$ (`center_eq_bot`, `center_eq_bot_of_ne_zero`).
3. **Laurent derivations**: $D(t) = \mu t$ implies $D(t^m) = m \mu\, t^m$ (`derivation_ι_T`) and $D(p(t)) = \mu t p'(t)$ (`derivation_ι_eq_derivative`).
4. **Kitchin's derivation theorem**: over `[Field K] [CharZero K]` with $\gamma \in K^\times$ of infinite order and $|\mathrm{supp}(a)| \ge 2$, every $K$-derivation decomposes uniquely modulo inner derivations as $\mathrm{ad}_u + \delta_\lambda$ (`exists_inner_add_scalarDerivation`, `scalarDerivation_eq_innerDerivation_iff`), giving $K \simeq_K \mathrm{HH}^1(A)$ (`firstHochschildCohomologyLinearEquiv`) and $\dim_K \mathrm{HH}^1(A) = 1$ (`finrank_firstHochschildCohomology`), plus a rational benchmark at $\gamma = 2, a = 1 + t$.
5. **Quantum torus sharpness at $a = 1$**: over `[CommRing K] [Nontrivial K]`, the derivation `torusLogTDerivation` ($t \mapsto t$, $x, y \mapsto 0$) lies outside $\mathrm{InnDer}_K + K \delta_1$ (`not_exists_inner_add_scalarDerivation_torusLogTDerivation`).

**Main declarations**

- `PaperLib.LaurentPolynomial.rescaleAlgEquiv`, `PaperLib.LaurentPolynomial.rescaleAlgEquiv_zpow_T`, `PaperLib.LaurentPolynomial.coeff_rescaleAlgEquiv`
- `PaperLib.RingTheory.QuantumGWA`, `PaperLib.RingTheory.QuantumGWA.ι`, `PaperLib.RingTheory.QuantumGWA.x`, `PaperLib.RingTheory.QuantumGWA.y`, `PaperLib.RingTheory.QuantumGWA.t`, `PaperLib.RingTheory.QuantumGWA.tInv`, `PaperLib.RingTheory.QuantumGWA.tUnit`, `PaperLib.RingTheory.QuantumGWA.genPow`, `PaperLib.RingTheory.QuantumGWA.leftBasis`, `PaperLib.RingTheory.QuantumGWA.lift`, `PaperLib.RingTheory.QuantumGWA.adjoin_t_tInv_x_y_eq_top`, `PaperLib.RingTheory.QuantumGWA.ext_derivation`
- `PaperLib.RingTheory.QuantumGWA.scalarDerivation`, `PaperLib.RingTheory.QuantumGWA.eq_scalarDerivation_iff`
- `PaperLib.RingTheory.QuantumGWA.isDomain`, `PaperLib.RingTheory.QuantumGWA.center_eq_bot`, `PaperLib.RingTheory.QuantumGWA.center_eq_bot_of_ne_zero`
- `PaperLib.RingTheory.QuantumGWA.derivation_ι_T`, `PaperLib.RingTheory.QuantumGWA.derivation_ι_eq_derivative`
- `PaperLib.RingTheory.QuantumGWA.scalarDerivation_eq_innerDerivation_iff`, `PaperLib.RingTheory.QuantumGWA.exists_inner_add_scalarDerivation`, `PaperLib.RingTheory.QuantumGWA.isCompl_innerDerivationIdeal_range_scalarDerivation`, `PaperLib.RingTheory.QuantumGWA.firstHochschildCohomologyLinearEquiv`, `PaperLib.RingTheory.QuantumGWA.finite_firstHochschildCohomology`, `PaperLib.RingTheory.QuantumGWA.finrank_firstHochschildCohomology`
- `PaperLib.RingTheory.QuantumGWA.torusLogTDerivation`, `PaperLib.RingTheory.QuantumGWA.eq_torusLogTDerivation_iff`, `PaperLib.RingTheory.QuantumGWA.not_exists_inner_add_scalarDerivation_torusLogTDerivation`

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Richard & Solotar 2006](https://doi.org/10.1142/s0219498806001685), *Isomorphisms between quantum generalized Weyl algebras*; [Kitchin 2022](https://doi.org/10.1142/s0219498824500762), *Derivations of quantum and involution generalized Weyl algebras*; [Solotar, Suárez-Alvarez & Vivas 2013](https://doi.org/10.5802/aif.2780), *Hochschild homology and cohomology of Generalized Weyl algebras: the quantum case*


### Global Dimension of the Weyl Algebra, Holonomic Purity, and Bernstein Duality

`PaperLib.RingTheory.WeylAlgebra.GlobalDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/GlobalDimension.lean) · 7 public theorems · 2 definitions · 448 lines

Establishes Roos's theorem on the left global dimension of the Weyl algebra `WeylAlgebra K σ` over a characteristic-zero field `K` and finite index set `σ`, Roos–Bernstein holonomic purity (`Ext^j(M, A) = 0` for `j ≠ Fintype.card σ`), dual holonomicity, and Bernstein homological biduality `M ≃ₗ[A] Ext^n(Ext^n(M, A), A)` under standard Lean axioms.

**Main results**

- `PaperLib.WeylAlgebra.exists_goodFiltration_ext_bound_of_finite`: existence of an `A`-equivariant good exhaustive Bernstein filtration on `Ext^j(N, A)` with step dimension bounded by `B * (k + 1) ^ (2 * Fintype.card σ - j)`.
- `PaperLib.WeylAlgebra.subsingleton_ext_of_moduleFinite_of_gt`: `Ext^j(N, A) = 0` for finitely generated `N` and `j > Fintype.card σ`.
- `PaperLib.WeylAlgebra.hasProjectiveDimensionLE_of_moduleFinite`: every finitely generated left `WeylAlgebra K σ`-module has projective dimension at most `Fintype.card σ`.
- `PaperLib.WeylAlgebra.globalDimension_weylAlgebra_le`: `gl.dim (WeylAlgebra K σ) ≤ card σ`.
- `PaperLib.WeylAlgebra.subsingleton_ext_of_isHolonomic_of_ne`: Roos–Bernstein holonomic purity `Ext^j(M, A) = 0` for all `j ≠ Fintype.card σ`.
- `PaperLib.WeylAlgebra.isHolonomic_of_extEquiv`: holonomicity of the dual module `Ext^n(M, A)`.
- `PaperLib.WeylAlgebra.bernstein_duality_of_extEquiv`: Bernstein biduality `M ≃ₗ[A] DD` together with purity and dual holonomicity.

**Literature-linked results**

- *theorem, exact match* — Good Bernstein filtration bound on Ext^j(N, A), vanishing for j > n, Roos's global dimension bound, holonomic purity, dual holonomicity, and Bernstein biduality. (7 declarations; Roos 1972; Bernstein 1971; Bernstein 1972; Björk 1979)

**Sources**: [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Coutinho 1995](https://doi.org/10.1017/cbo9780511623653), *A Primer of Algebraic D-Modules*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Hotta, Takeuchi & Tanisaki 2008](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Roos 1972](https://openalex.org/W399934569), *Détermination de la dimension homologique globale des algèbres de Weyl*; [Bernstein 1971](https://doi.org/10.1007/bf01076413), *Modules over a ring of differential operators. Study of the fundamental solutions of equations with constant coefficients*; [Bernstein 1972](https://doi.org/10.1007/bf01077645), *The analytic continuation of generalized functions with respect to a parameter*; [Auslander 1955](https://doi.org/10.1017/s0027763000023291), *On the Dimension of Modules and Algebras (III): Global Dimension*


### Characteristic Dichotomy for Heredity of the First Weyl Algebra

`PaperLib.RingTheory.WeylAlgebra.Hereditary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/Hereditary.lean) · 8 public theorems · 5 definitions · 1,038 lines

This module establishes positive-characteristic non-heredity and characteristic-zero heredity of the first Weyl algebra $A_1(k)$.

**Main declarations**

- `WeylAlgebra.not_isRightHereditaryRing_unit_of_charP`, `WeylAlgebra.not_isRightHereditaryRing_unit_charP`, `WeylAlgebra.not_isHereditary_unit_of_charP`, `WeylAlgebra.not_isHereditary_unit_charP`, `WeylAlgebra.not_isHNPRing_unit_charP`: failure of heredity for $A_1(k)$ in positive characteristic.
- `WeylAlgebra.isHereditary_unit`, `WeylAlgebra.isRightHereditaryRing_unit`, `WeylAlgebra.isHNPRing_unit`: left and right heredity and HNP property of $A_1(k)$ in characteristic zero via the Spencer resolution and torsion duality.

**Literature-linked results**

- *theorem, exact match* — Failure of left/right heredity and HNP for A₁(k) in characteristic p > 0, and left/right heredity and HNP of A₁(k) in characteristic zero. (7 declarations; McConnell & Robson 2001; Rinehart 1963; Roos 1972)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Coutinho 1995](https://doi.org/10.1017/cbo9780511623653), *A Primer of Algebraic D-Modules*; [Rinehart 1963](https://doi.org/10.1090/s0002-9947-1963-0154906-3), *Differential Forms on General Commutative Algebras*; [Roos 1972](https://openalex.org/W399934569), *Détermination de la dimension homologique globale des algèbres de Weyl*


### Weyl Algebra Transposition, Homological Duality, and Biduality on Finite Resolutions

`PaperLib.RingTheory.WeylAlgebra.HomologicalDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/HomologicalDuality.lean) · 34 public theorems · 32 definitions · 915 lines

Homological duality for left `WeylAlgebra R σ`-modules via Bernstein transposition under standard Lean axioms.

**Main definitions**

- `PaperLib.WeylAlgebra.twist`: Bernstein transposition anti-involution on `WeylAlgebra R σ`.
- `PaperLib.WeylAlgebra.WeylDualHom`: left `WeylAlgebra R σ`-module structure on `P →ₗ[WeylAlgebra R σ] WeylAlgebra R σ` twisted by `twist`, with contravariant pullback `precomp` and bidual evaluation `bidualEval` / `bidualEvalEquiv`.
- `PaperLib.WeylAlgebra.rightTransposeEndHom`: right multiplication by `twist w` as a morphism in `ModuleCat (WeylAlgebra R σ)`.
- `PaperLib.WeylAlgebra.FiniteProjResolution`: bounded finite projective resolution of length at most `n`, together with its categorical conversion `toProjectiveResolution`.
- `PaperLib.WeylAlgebra.dualProjCochainH`, `PaperLib.WeylAlgebra.dualFiniteProjResolution`: cohomology of the dual cochain complex and dual resolution under lower cohomology vanishing.

**Main results**

- `PaperLib.WeylAlgebra.twist_mem_bernsteinFiltration_iff`: invariance of the Bernstein filtration under `twist`.
- `PaperLib.WeylAlgebra.WeylDualHom.bidualEval_bijective_of_finite_projective`: preservation of finite projectivity and biduality for finitely generated projective `WeylAlgebra R σ`-modules.
- `PaperLib.WeylAlgebra.FiniteProjResolution.exists_of_hasProjectiveDimensionLE`: existence of bounded finite projective resolutions for finitely generated modules of bounded projective dimension over a left Noetherian ring.
- `PaperLib.WeylAlgebra.dualProjCochainHEquivExt`, `PaperLib.WeylAlgebra.dualProjCochainHEquivExt_smul`: equivariant additive identification of `dualProjCochainH` with `Ext^j(M, WeylAlgebra R σ)`.
- `PaperLib.WeylAlgebra.bidualEquivOfFiniteProjResolution`, `PaperLib.WeylAlgebra.nonempty_bidual_linearEquiv_of_extEquiv`: homological biduality on finite projective resolutions and via equivariant `Ext` identifications.
- `PaperLib.WeylAlgebra.exists_lengthOne_quotient_D_bidual_rat_fin_one`: length-`1` quotient biduality example `WeylAlgebra ℚ (Fin 1) ⧸ (WeylAlgebra ℚ (Fin 1) · D ℚ 0)`.

**Literature-linked results**

- *theorem, exact match* — Bernstein transposition, twisted dual left module WeylDualHom, finite projective resolution wrapper, dual cochain cohomology, and biduality equivalence. (8 declarations; Björk 1979; Bernstein 1971; Coutinho 1995)
- *theorem, exact match* — Involutivity and filtration invariance of Bernstein transposition, reflexivity of finitely generated projective modules, and biduality under Ext concentration. (5 declarations; Björk 1979; Bernstein 1971; Coutinho 1995)

**Sources**: [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Coutinho 1995](https://doi.org/10.1017/cbo9780511623653), *A Primer of Algebraic D-Modules*; [Hotta, Takeuchi & Tanisaki 2008](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Bernstein 1971](https://doi.org/10.1007/bf01076413), *Modules over a ring of differential operators. Study of the fundamental solutions of equations with constant coefficients*


### Euler Operators, Partial Fourier–Laplace Symmetries, and $A$-Hypergeometric Modules

`PaperLib.RingTheory.WeylAlgebra.Hypergeometric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/Hypergeometric.lean) · 87 public theorems · 15 definitions · 1,131 lines

This module develops Euler operators, falling-factorial normal-ordering identities, sign and partial Fourier–Laplace automorphisms of `WeylAlgebra`, and Gel'fand–Kapranov–Zelevinsky (GKZ) $A$-hypergeometric left `WeylAlgebra`-modules.

**Main declarations**

- `IsWeylPair.commute_euler`, `IsWeylPair.euler_mul_x_pow`, `IsWeylPair.d_pow_mul_euler`, `IsWeylPair.euler_mul_d_pow`, `IsWeylPair.x_pow_mul_d_pow_eq_prod_euler`: Euler commutation, power-shift, and falling-factorial identities for general Weyl pairs.
- `WeylAlgebra.eulerOp`, `WeylAlgebra.commute_eulerOp`, `WeylAlgebra.eulerOp_mul_X_pow`, `WeylAlgebra.eulerOp_mul_D_pow`, `WeylAlgebra.X_pow_mul_D_pow_eq_prod_eulerOp`: Euler operators in `WeylAlgebra`.
- `WeylAlgebra.signInvolutionAlgEquiv`, `WeylAlgebra.partialFourierAlgEquiv`: sign involution and partial Fourier–Laplace $R$-algebra automorphisms of `WeylAlgebra`.
- `WeylAlgebra.relationLattice`, `WeylAlgebra.gkzBoxOp`, `WeylAlgebra.gkzBoxWeight`, `WeylAlgebra.gkzEulerOp`, `WeylAlgebra.gkzIdeal`, `WeylAlgebra.GKZModule`, `WeylAlgebra.GKZModule.lift`, `WeylAlgebra.GKZModule.liftEquiv`: GKZ $A$-hypergeometric ideals, quotient modules, universal property, and homogeneity shift commutation.
- `WeylAlgebra.extMatrix`, `WeylAlgebra.extRelationEquiv`: homogenized extended matrix and its canonical relation-lattice isomorphism.
- `WeylAlgebra.instModuleMvPolynomialOfEnd`, `WeylAlgebra.nontrivial_gkzModule_unit_zero`, `WeylAlgebra.eq_zero_of_gkzModule_unit_one_hom`: canonical polynomial Weyl module and sharp nontriviality/vanishing witnesses.

**Literature-linked results**

- *theorem, exact match* — Euler operators, sign involution, partial Fourier-Laplace transform, integer relation lattice, toric box and Euler operators, GKZ left ideal, and GKZModule. (9 declarations; Saito, Sturmfels & Takayama 2000; Gel'fand, Zelevinsky & Kapranov 1989; Gel'fand, Kapranov & Zelevinsky 1990)
- *theorem, exact match* — Falling-factorial identity X^m D^m = ∏ (θ - j), Fourier transform of Euler operators, order-4 partial Fourier-Laplace identity, and GKZ witnesses. (6 declarations; Saito, Sturmfels & Takayama 2000; Gel'fand, Zelevinsky & Kapranov 1989; Gel'fand, Kapranov & Zelevinsky 1990)

**Sources**: [Saito, Sturmfels & Takayama 2000](https://doi.org/10.1007/978-3-662-04112-3), *Gröbner Deformations of Hypergeometric Differential Equations*; [Sturmfels 1995](https://doi.org/10.1090/ulect/008), *Gröbner Bases and Convex Polytopes*; [Coutinho 1995](https://doi.org/10.1017/cbo9780511623653), *A Primer of Algebraic D-Modules*; [Gel'fand, Zelevinsky & Kapranov 1989](https://doi.org/10.1007/bf01078777), *Hypergeometric functions and toral manifolds*; [Gel'fand, Kapranov & Zelevinsky 1990](https://doi.org/10.1016/0001-8708(90)90048-r), *Generalized Euler integrals and A-hypergeometric functions*


### Left Ore Domain Property of the First Weyl Algebra and Finite Left-Ideal Intersections

`PaperLib.RingTheory.WeylAlgebra.LeftOre` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/LeftOre.lean) · 28 public theorems · 4 definitions · 691 lines

This module establishes that the first Weyl algebra `WeylAlgebra R Unit` over any field or integral domain `R` (of arbitrary characteristic) is a noncommutative left Ore domain (`IsLeftOreDomain`), and proves the finite intersection theorem for nonzero left ideals in an arbitrary left Ore domain:

- **PBW total-degree filtration (`WeylAlgebra.pbwTotalDegreeLE`)**: over any commutative ring `R`, `WeylAlgebra.pbwTotalDegreeLE R N` is defined as the `R`-span of the PBW monomials `X R () ^ i * D R () ^ j` with `i + j ≤ N`, characterized exactly by vanishing of `pbwCoeff w i j` for `N < i + j` (`WeylAlgebra.mem_pbwTotalDegreeLE_iff`), shown to be monotone, exhaustive, shifted by `+ 1` under left multiplication by `X R ()` or `D R ()`, and multiplicative (`WeylAlgebra.mul_mem_pbwTotalDegreeLE`).
- **Dimension counting (`WeylAlgebra.finrank_pbwTotalDegreeLE`)**: restricting `pbwBasisUnit` yields a finite `R`-basis `WeylAlgebra.pbwTotalDegreeLEBasis` indexed by `{p : ℕ × ℕ // p.1 + p.2 ≤ N}` of cardinality `(N + 1) * (N + 2) / 2`, giving `Module.finrank K (pbwTotalDegreeLE K N) = (N + 1) * (N + 2) / 2` over any field `K`.
- **Left Ore domain property (`WeylAlgebra.instIsLeftOreDomainUnit`, `WeylAlgebra.isLeftOreDomain_unit_of_isDomain`)**: for nonzero `a, b ∈ pbwTotalDegreeLE K d`, setting `N = 3 * d` makes the `K`-linear map `(u, v) ↦ u * a - v * b` from `pbwTotalDegreeLE K N × pbwTotalDegreeLE K N` to `pbwTotalDegreeLE K (N + d)` strictly dimension-decreasing (`2 * ((N + 1) * (N + 2) / 2) > (N + d + 1) * (N + d + 2) / 2`), yielding nonzero `u, v` with `u * a = v * b` via `WeylAlgebra.isDomain_unit`. Clearing denominators over `FractionRing R` extends `IsLeftOreDomain (WeylAlgebra R Unit)` to every integral domain `R`.
- **Finite left-ideal intersections (`IsLeftOreDomain.exists_ne_zero_mem_iInf_finset`)**: in any left Ore domain `R` (`[Semiring R] [IsLeftOreDomain R]`), every finite family of nonzero left ideals has nonzero intersection.
- **Concrete witnesses**: noncommutativity `D ℚ () * X ℚ () ≠ X ℚ () * D ℚ ()`, the explicit left Ore identity `D ℚ () ^ 2 * X ℚ () = (X ℚ () * D ℚ () + 2) * D ℚ ()`, and instantiations for `WeylAlgebra ℤ Unit` and `WeylAlgebra (ZMod 2) Unit`.

**Main declarations**

- `WeylAlgebra.pbwTotalDegreeLE`, `WeylAlgebra.pbwTotalDegreeLE_def`, `WeylAlgebra.mem_pbwTotalDegreeLE_iff`, `WeylAlgebra.pbwTotalDegreeLE_mono`, `WeylAlgebra.exists_mem_pbwTotalDegreeLE`, `WeylAlgebra.X_mul_mem_pbwTotalDegreeLE`, `WeylAlgebra.D_mul_mem_pbwTotalDegreeLE`, `WeylAlgebra.mul_mem_pbwTotalDegreeLE`: characteristic-free PBW total-degree filtration and multiplicativity over any `[CommRing R]`.
- `WeylAlgebra.pbwTotalDegreeIndexEquiv`, `WeylAlgebra.instFintypePbwTotalDegreeIndex`, `WeylAlgebra.card_pbwTotalDegreeIndex`, `WeylAlgebra.pbwTotalDegreeLEBasis`, `WeylAlgebra.instModuleFinitePbwTotalDegreeLE`, `WeylAlgebra.finrank_pbwTotalDegreeLE`: triangular index cardinality `(N + 1) * (N + 2) / 2`, restricted PBW basis, and vector-space dimension formula.
- `WeylAlgebra.exists_mul_eq_unit`, `WeylAlgebra.instIsLeftOreDomainUnit`, `WeylAlgebra.isLeftOreDomain_unit_of_isDomain`: left Ore property for `WeylAlgebra K Unit` over any field `K` and `WeylAlgebra R Unit` over any integral domain `R`.
- `IsLeftOreDomain.exists_ne_zero_mem_inf`, `IsLeftOreDomain.exists_ne_zero_mem_iInf_finset`, `IsLeftOreDomain.exists_ne_zero_mem_iInf`, `IsLeftOreDomain.iInf_finset_ne_bot`, `IsLeftOreDomain.iInf_ne_bot`: finite intersection theorems for nonzero left ideals.
- `WeylAlgebra.D_mul_X_ne_X_mul_D_rat`, `WeylAlgebra.left_ore_relation_X_D_rat`, `WeylAlgebra.exists_ne_zero_mem_inf_X_D_rat`, `WeylAlgebra.isLeftOreDomain_int_unit`, `WeylAlgebra.isLeftOreDomain_zmod_two_unit`, `WeylAlgebra.exists_noncomm_isLeftOreDomain`: noncommutativity, explicit left Ore, and finite-intersection witnesses.

**Literature-linked results**

- *theorem, exact match* — PBW total-degree filtration submodule, finite basis, and IsLeftOreDomain instance for WeylAlgebra R Unit. (3 declarations; Ore 1931; McConnell & Robson 2001; Cohn 1995)
- *theorem, exact match* — Quadratic PBW dimension formula, common left multiple existence in A₁(R), left Ore domain theorem, and non-vanishing of finite intersections of nonzero left ideals. (5 declarations; Ore 1931; McConnell & Robson 2001; Cohn 1995)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields*; [Coutinho 1995](https://doi.org/10.1017/cbo9780511623653), *A Primer of Algebraic D-Modules*; [Ore 1931](https://doi.org/10.2307/1968245), *Linear Equations in Non-Commutative Fields*


### Explicit Polynomial Differential Operator Realization of Lie Algebras

`PaperLib.RingTheory.WeylAlgebra.LieWeylRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/LieWeylRealization.lean) · 53 public theorems · 11 definitions · 1,397 lines

Given a Lie algebra `L` over a commutative `ℚ`-algebra `k` with finite basis `b : Module.Basis σ k L`, we construct the explicit formal differential operator realization `LieAlgebra.weylRealizationOp b : σ → Module.End k (MvPolynomial σ k)` acting on the polynomial ring `MvPolynomial σ k` via the Duhamel–Bernoulli series \[ \rho(b_a) = \sum_{m=0}^{\infty} \frac{B'_m}{m!} \sum_{s \in \sigma} X_s \bigl((\mathrm{ad}\, \partial)^m\bigr)_{a s}, \] where `B'_m = (-1)^m B_m` are the positive Bernoulli numbers (`bernoulli' m`, with `B'_1 = 1/2`), `(\mathrm{ad}\, \partial)_{r s} = \sum_i c_{r i}^s \partial_i` (`LieAlgebra.weylAdMat b`), and the series truncates at `m ≤ q.totalDegree` on every polynomial `q : MvPolynomial σ k`.

**Main declarations**

- `LieAlgebra.structConst`, `LieAlgebra.bracket_basis_eq_sum`, `LieAlgebra.ι_bracket_basis_eq_sum`: structure constants of `L` with respect to `b`.
- `LieAlgebra.weylAdMat`, `LieAlgebra.totalDegree_weylAdMat_pow_apply_le`, `LieAlgebra.weylAdMat_pow_eq_zero_of_totalDegree_lt`, `LieAlgebra.weylAdMat_pow_mem_weylAlgebra`: matrix of first-order adjoint differential operators and its total-degree drop.
- `LieAlgebra.adCoeffMat`, `LieAlgebra.weylAdMat_pow_smul_linear_pow`, `LieAlgebra.rightMinusLeftMul_pow_ι_basis`: scalar adjoint matrix on linear powers and in `U(L)`.
- `LieAlgebra.weylRealizationTrunc`, `LieAlgebra.weylRealizationTrunc_mem_weylAlgebra`, `LieAlgebra.weylRealizationTrunc_zero`, `LieAlgebra.weylRealizationTrunc_one`, `LieAlgebra.weylRealizationTrunc_two`, `LieAlgebra.weylRealizationTrunc_two_expanded`: finite-order polynomial differential operator truncations and low-order expansions.
- `LieAlgebra.weylRealizationOp`, `LieAlgebra.weylRealizationTrunc_apply_of_totalDegree_le`: locally finite formal differential operator realization on `MvPolynomial σ k`.
- `MvPolynomial.span_sum_smul_X_pow_eq_top`: linear powers `(∑ tᵢ Xᵢ)^N` span `MvPolynomial σ ℚ`.
- `LieAlgebra.symmetrizationEquiv_weylRealizationOp`, `LieAlgebra.weylRealizationOp_lie`, `LieAlgebra.weylRealizationMap`, `LieAlgebra.weylRealizationMap_lie`, `LieAlgebra.weylRealizationOp_one`, `LieAlgebra.linear_pow_weylRealizationOp_one`, `LieAlgebra.weylRealizationOp_X`, `LieAlgebra.lie_weylRealizationTrunc_one_weylMulX`: PBW intertwiner theorem, Lie bracket homomorphism, and explicit polynomial actions.
- `LieAlgebra.weylAlgebraAdMat`, `LieAlgebra.weylAlgebraRealizationTrunc`, `LieAlgebra.toPolynomialEndAlgHom_weylAlgebraRealizationTrunc`, `LieAlgebra.totalDegree_weylAlgebraRealizationTrunc_le`: universal `WeylAlgebra k σ` lifts.
- `LieAlgebra.exists_nonabelian_weylRealization`: concrete non-abelian witness over `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Structure constants, adjoint differential-operator matrix, truncated and full Duhamel-Bernoulli Weyl realizations on MvPolynomial σ k, and universal WeylAlgebra truncation. (6 declarations; Dixmier 1996; Duflo 1977)
- *theorem, exact match* — Intertwining of the Bernoulli differential-operator realization with left multiplication in U(L) via PBW symmetrization, Lie-bracket homomorphism identity, and nonabelian witness. (6 declarations; Dixmier 1996; Duflo 1977)

**Sources**: [Dixmier 1996](https://doi.org/10.1090/gsm/011), *Enveloping Algebras*; [Coutinho 1995](https://doi.org/10.1017/cbo9780511623653), *A Primer of Algebraic D-Modules*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Duflo 1977](https://doi.org/10.24033/asens.1327), *Opérateurs différentiels bi-invariants sur un groupe de Lie*


### Katriel Normal Ordering and Stirling Expansions of Euler Powers

`PaperLib.RingTheory.WeylAlgebra.NormalOrdering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/NormalOrdering.lean) · 27 public theorems · 0 definitions · 607 lines

This module establishes Katriel's normal-ordering formulas, unsigned Stirling expansions of balanced anti-normal powers, the general Leibniz--rook normal-ordering expansion of $d_i^n x_i^m$, and the inverse signed-Stirling expansion of balanced normal-ordered monomials $x_i^n d_i^n$ in powers of the Euler element $x_i d_i$:

- Over any associative unital semiring $A$, the left and right Euler step identities on balanced normal-ordered monomials (`PaperLib.IsWeylPair.euler_mul_x_pow_mul_d_pow`, `PaperLib.IsWeylPair.x_pow_mul_d_pow_mul_euler`, `PaperLib.IsWeylPair.commute_euler_x_pow_mul_d_pow`), Katriel's Stirling-second expansions of $(x_i d_i)^n$ and $(d_i x_i)^n$ (`PaperLib.IsWeylPair.euler_pow_eq_sum_stirlingSecond_nsmul`, `PaperLib.IsWeylPair.euler_pow_eq_sum_stirlingSecond`, `PaperLib.IsWeylPair.d_mul_x_pow_eq_sum_stirlingSecond`), unsigned Stirling-first expansions of $d_i^n x_i^n$ in powers of $d_i x_i$ and $x_i d_i$ (`PaperLib.IsWeylPair.d_pow_mul_x_pow_eq_sum_stirlingFirst`, `PaperLib.IsWeylPair.d_pow_mul_x_pow_eq_sum_stirlingFirst_euler`), and the binomial-factorial normal ordering of $d_i^n x_i^m$ (`PaperLib.IsWeylPair.d_pow_mul_x_pow_eq_sum_min_choose`, `PaperLib.IsWeylPair.d_pow_mul_x_pow_eq_sum_choose`).
- Over any associative unital ring $A$, the inverse expansion of $x_i^n d_i^n$ in Euler powers $(x_i d_i)^k$ via signed Stirling numbers of the first kind (`PaperLib.IsWeylPair.x_pow_mul_d_pow_eq_sum_signedStirlingFirst_zsmul`, `PaperLib.IsWeylPair.x_pow_mul_d_pow_eq_sum_signedStirlingFirst`).
- Canonical specializations to `WeylAlgebra k σ` and `WeylAlgebra R σ` together with private non-commutative verifications over `WeylAlgebra ℕ Unit` and `WeylAlgebra ℤ Unit`.

**Main results**

- `PaperLib.IsWeylPair.euler_mul_x_pow_mul_d_pow`, `PaperLib.IsWeylPair.x_pow_mul_d_pow_mul_euler`, `PaperLib.IsWeylPair.commute_euler_x_pow_mul_d_pow`: Euler step and commutativity identities on balanced normal-ordered monomials $x_i^k d_i^k$ over `[Semiring A]`.
- `PaperLib.IsWeylPair.euler_pow_eq_sum_stirlingSecond_nsmul`, `PaperLib.IsWeylPair.euler_pow_eq_sum_stirlingSecond`, `PaperLib.IsWeylPair.d_mul_x_pow_eq_sum_stirlingSecond_nsmul`, `PaperLib.IsWeylPair.d_mul_x_pow_eq_sum_stirlingSecond`: Katriel normal-ordering expansions of $(x_i d_i)^n$ and $(d_i x_i)^n$ over `[Semiring A]`.
- `PaperLib.IsWeylPair.d_pow_mul_x_pow_eq_sum_stirlingFirst_nsmul`, `PaperLib.IsWeylPair.d_pow_mul_x_pow_eq_sum_stirlingFirst`, `PaperLib.IsWeylPair.d_pow_mul_x_pow_eq_sum_stirlingFirst_euler_nsmul`, `PaperLib.IsWeylPair.d_pow_mul_x_pow_eq_sum_stirlingFirst_euler`, `PaperLib.IsWeylPair.d_pow_mul_x_pow_eq_sum_min_choose`, `PaperLib.IsWeylPair.d_pow_mul_x_pow_eq_sum_choose`: unsigned Stirling-first and general binomial-factorial normal-ordering formulas for $d_i^n x_i^n$ and $d_i^n x_i^m$ over `[Semiring A]`.
- `PaperLib.IsWeylPair.x_pow_mul_d_pow_eq_sum_signedStirlingFirst_zsmul`, `PaperLib.IsWeylPair.x_pow_mul_d_pow_eq_sum_signedStirlingFirst`: inverse signed-Stirling expansion of $x_i^n d_i^n$ in Euler powers $(x_i d_i)^k$ over `[Ring A]`.
- `PaperLib.WeylAlgebra.eulerOp_mul_X_pow_mul_D_pow`, `PaperLib.WeylAlgebra.X_pow_mul_D_pow_mul_eulerOp`, `PaperLib.WeylAlgebra.commute_eulerOp_X_pow_mul_D_pow`, `PaperLib.WeylAlgebra.eulerOp_pow_eq_sum_stirlingSecond_nsmul`, `PaperLib.WeylAlgebra.eulerOp_pow_eq_sum_stirlingSecond`, `PaperLib.WeylAlgebra.D_mul_X_pow_eq_sum_stirlingSecond`, `PaperLib.WeylAlgebra.D_pow_mul_X_pow_eq_sum_stirlingFirst`, `PaperLib.WeylAlgebra.D_pow_mul_X_pow_eq_sum_stirlingFirst_eulerOp`, `PaperLib.WeylAlgebra.D_pow_mul_X_pow_eq_sum_min_choose`, `PaperLib.WeylAlgebra.D_pow_mul_X_pow_eq_sum_choose`, `PaperLib.WeylAlgebra.X_pow_mul_D_pow_eq_sum_signedStirlingFirst_zsmul`, `PaperLib.WeylAlgebra.X_pow_mul_D_pow_eq_sum_signedStirlingFirst`: universal `WeylAlgebra` specializations.

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; Knuth 1997, *The Art of Computer Programming, Vol. 1: Fundamental Algorithms*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Canonical $*$-Involution, Generator Support, and PBW Algebraic Independence

`PaperLib.RingTheory.WeylAlgebra.OrderedEval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/OrderedEval.lean) · 34 public theorems · 10 definitions · 655 lines

Extends `PaperLib.RingTheory.WeylAlgebra.UniversalPBW` with:

1. Canonical $*$-involution (`StarRing (WeylAlgebra R σ)`) exchanging `X R i` and `D R i`.
2. PBW generator-subset support characterization (`WeylAlgebra.supportedIn`).
3. Ordered polynomial evaluation (`WeylAlgebra.mvEvalOrdered`) and filtered PBW algebraic independence (`WeylAlgebra.mvEvalCommAlgHom_injective_of_algebraicIndependent_homogeneousSlice`).

**Main declarations**

- `WeylAlgebra.instStarRing`, `WeylAlgebra.star_X`, `WeylAlgebra.star_D`, `WeylAlgebra.star_algebraMap`, `WeylAlgebra.star_smul`, `WeylAlgebra.isSelfAdjoint_X_mul_D`.
- `WeylAlgebra.supportedIn`, `WeylAlgebra.mem_supportedIn_iff_pbw`, `WeylAlgebra.not_mem_supportedIn_of_pbw_coeff_ne_zero`.
- `WeylAlgebra.mvEvalOrdered`, `WeylAlgebra.mvEvalCommAlgHom`, `WeylAlgebra.sliceMvPolyEquiv`, `WeylAlgebra.mvEvalOrdered_ne_zero_of_algebraicIndependent_homogeneousSlice`.

**Literature-linked results**

- *theorem, exact match* — Canonical StarRing involution, PBW support subalgebra, ordered evaluation map, commutative evaluation homomorphism, and homogeneous-slice polynomial equivalence. (5 declarations; Coutinho 1995; McConnell & Robson 2001)
- *theorem, exact match* — Self-adjointness of X_i D_i, support criterion via PBW coordinates, and injectivity/non-vanishing of ordered evaluation from algebraic independence of top homogeneous slices. (5 declarations; Coutinho 1995; McConnell & Robson 2001)

**Sources**: [Coutinho 1995](https://doi.org/10.1017/cbo9780511623653), *A Primer of Algebraic D-Modules*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*


### Polynomial Differential Operator Representation and PBW Basis of the Weyl Algebra

`PaperLib.RingTheory.WeylAlgebra.PolynomialBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/PolynomialBasis.lean) · 73 public theorems · 10 definitions · 1,064 lines

This module develops the polynomial differential operator representation of the Weyl algebra over an arbitrary variable index type `σ` as the subalgebra `MvPolynomial.weylAlgebra k σ` of `Module.End k (MvPolynomial σ k)` generated by coordinate multiplications and formal partial derivatives. We establish the Heisenberg commutation relations, construct the normally ordered Poincaré–Birkhoff–Witt (PBW) differential operator map `MvPolynomial.weylDiffOp k σ`, prove the PBW linear equivalence in characteristic zero alongside the sharp positive-characteristic kernel obstruction, compute the adjoint symbol commutators, and bridge the PBW symbol degree to the Grothendieck order filtration `TauCeti.differentialOperators`.

**Main declarations**

- `MvPolynomial.weylMulX`, `MvPolynomial.weylPderiv`, `MvPolynomial.weylGenerators`, `MvPolynomial.weylAlgebra`: coordinate multiplication operators, formal partial derivative operators, generator set, and the Weyl subalgebra of `Module.End k (MvPolynomial σ k)`.
- `MvPolynomial.weylPderiv_mul_weylMulX_self`, `MvPolynomial.weylPderiv_mul_weylMulX_of_ne`, `MvPolynomial.weylMulX_comm`, `MvPolynomial.weylPderiv_comm`: Heisenberg commutation relations.
- `MvPolynomial.weylPderivMonomial`, `MvPolynomial.weylDiffOp`, `MvPolynomial.weylSymbolMapPDeriv`: multi-index formal partial derivatives over `α.support` and the normally ordered PBW operator map.
- `MvPolynomial.weylDiffOp_range_eq_weylAlgebra`, `MvPolynomial.weylDiffOp_injective`, `MvPolynomial.weylDiffOpLinearEquiv`, `MvPolynomial.weylPderiv_pow_char_eq_zero`, `MvPolynomial.not_injective_weylDiffOp_of_charP`: PBW spanning, characteristic-zero injectivity and linear equivalence, and positive-characteristic non-injectivity.
- `MvPolynomial.weylDiffOp_mul_weylMulX_sub_weylMulX_mul`, `MvPolynomial.smulCommutator_X_weylDiffOp`, `MvPolynomial.weylPderiv_mul_weylDiffOp_sub_weylDiffOp_mul`, `MvPolynomial.weylDiffOp_mem_differentialOperators_of_totalDegree_le`, `MvPolynomial.weylAlgebra_le_iSup_differentialOperators`: adjoint symbol commutators and compatibility with `TauCeti.differentialOperators`.
- `MvPolynomial.evalOneEnd`, `MvPolynomial.evalOneEnd_notMem_weylAlgebra`, `MvPolynomial.weylAlgebra_ne_top`, `MvPolynomial.weylAlgebra_eq_top_of_isEmpty`, `MvPolynomial.weylAlgebraIsEmptyAlgEquiv`: properness of the Weyl subalgebra when `σ` is nonempty and `k` is nontrivial, and collapse to `⊤` (isomorphic to `k`) when `σ` is empty.

**Literature-linked results**

- *theorem, exact match* — Coordinate multiplication and partial derivative operators, concrete polynomial Weyl subalgebra, normally ordered differential-operator map, and characteristic-zero PBW equivalence. (6 declarations; Coutinho 1995; McConnell & Robson 2001; Björk 1979)
- *theorem, exact match* — Canonical commutation relations, spanning by normally ordered operators, failure of injectivity in characteristic p, properness in End_k(k[σ]), and Grothendieck differential-operator inclusion. (6 declarations; Coutinho 1995; McConnell & Robson 2001; Björk 1979)

**Sources**: [Coutinho 1995](https://doi.org/10.1017/cbo9780511623653), *A Primer of Algebraic D-Modules*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*


### Polynomial Solution Spaces of Linear Partial Differential Operators

`PaperLib.RingTheory.WeylAlgebra.PolynomialKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/PolynomialKernel.lean) · 34 public theorems · 6 definitions · 1,092 lines

This module develops exact dimension bounds, Bernstein-type polynomial growth estimates, zero-density limits, and sharpness witnesses for polynomial solution spaces of nonzero linear partial differential operators in the Weyl algebra `MvPolynomial.weylAlgebra K σ`.

**Main definitions**

- `MvPolynomial.weylKernelDegree`: bounded-degree polynomial solution space `(LinearMap.ker D).comap (restrictTotalDegree σ k m).subtype`.
- `MvPolynomial.weylConstDiffOp`: constant-coefficient differential operator map sending `u : MvPolynomial σ k` to `weylDiffOp k σ (map C u)`.
- `MvPolynomial.weylKernelDegreeTaylorEquiv`: Taylor-shift linear equivalence between bounded-degree solution spaces of `weylDiffOp R σ P` and `weylDiffOp R σ (map (taylor a) P)`.
- `MvPolynomial.weylKernelDegreePderivZeroEquiv`: linear equivalence identifying `restrictTotalDegree (Fin d) K m` with `weylKernelDegree (weylPderiv K (0 : Fin (d + 1))) m`.

**Main results**

- `MvPolynomial.finrank_restrictTotalDegree_fin`: exact rank `(m + k).choose k` of `MvPolynomial.restrictTotalDegree (Fin k) R m` over any commutative semiring with the strong rank condition, reusing `TauCeti.finrank_restrictTotalDegree`.
- `Nat.choose_add_self_asymptotic`, `Nat.choose_add_sub_choose_add_le`, `Nat.choose_add_sub_choose_add_le_mul_pow`, `Nat.tendsto_choose_add_sub_div_choose_add_zero`: binomial growth `((m + k).choose k) ~ m^k / k!`, telescoping `O(m^{k-1})` difference bounds, and asymptotic vanishing of relative binomial differences.
- `MvPolynomial.mem_weylKernelDegree_iff`, `MvPolynomial.weylKernelDegree_zero`, `MvPolynomial.weylKernelDegree_one`, `MvPolynomial.weylConstDiffOp_monomial`, `MvPolynomial.weylConstDiffOp_eq_sum`, `MvPolynomial.weylPderiv_ne_zero`: basic API for bounded-degree solution spaces and constant-coefficient operators.
- `MvPolynomial.taylor_weylPderiv_pow`, `MvPolynomial.taylor_weylPderivMonomial`, `MvPolynomial.taylor_weylDiffOp`: Taylor-shift conjugation of differential operators.
- `MvPolynomial.finrank_weylKernelDegree_le`, `MvPolynomial.finrank_weylKernelDegree_fin_le`: exact sharp dimension upper bound for bounded-degree polynomial solutions of any nonzero polynomial differential operator in characteristic zero.
- `MvPolynomial.exists_finrank_weylKernelDegree_le_mul_pow`, `MvPolynomial.exists_finrank_weylKernelDegree_fin_le_mul_pow`, `MvPolynomial.tendsto_finrank_weylKernelDegree_div_zero`: Bernstein's `O(m^{d-1})` polynomial kernel dimension estimate and zero-density theorem for nonzero elements of `weylAlgebra`.
- `MvPolynomial.finite_ker_weylDiffOp_fin_one`, `MvPolynomial.finrank_ker_weylDiffOp_fin_one_le`, `MvPolynomial.finite_ker_of_mem_weylAlgebra_fin_one`: finite-dimensionality and order bound for polynomial kernels of nonzero one-variable ordinary differential operators.
- `MvPolynomial.finrank_weylKernelDegree_weylPderiv_zero`, `MvPolynomial.weylPderiv_X_pow_char_mul_eq_zero`, `MvPolynomial.finrank_weylKernelDegree_weylPderiv_zmod_ge`, `MvPolynomial.not_finite_ker_weylPderiv_zmod`: sharpness of the exact bound and `O(m^{k-1})` exponent via $\partial_0$, and positive-characteristic counterexample over $\mathbb{Z}/p\mathbb{Z}$ showing that characteristic zero is essential.

**Literature-linked results**

- *theorem, exact match* — Degree-bounded polynomial solution space ker(D) ∩ k[σ]_{≤ N}, constant-coefficient differential operators, and Taylor-translation equivalence. (3 declarations; Coutinho 1995; Björk 1979; Mironov & Zheglov 2015)
- *theorem, exact match* — Exact binomial dimension bound, asymptotic zero density of polynomial PDE solutions, ODE order bound on finrank ker(D), and infinite-dimensional kernel in prime characteristic. (5 declarations; Coutinho 1995; Björk 1979; Bernstein 1971)

**Sources**: [Coutinho 1995](https://doi.org/10.1017/cbo9780511623653), *A Primer of Algebraic D-Modules*; [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Mironov & Zheglov 2015](https://doi.org/10.1093/imrn/rnv218), *Commuting Ordinary Differential Operators with Polynomial Coefficients and Automorphisms of the First Weyl Algebra*; [Bernstein 1971](https://doi.org/10.1007/bf01076413), *Modules over a ring of differential operators. Study of the fundamental solutions of equations with constant coefficients*


### Positive-Characteristic Center, Restricted PBW Basis, and Tsuchimoto Bases

`PaperLib.RingTheory.WeylAlgebra.PositiveCharacteristic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/PositiveCharacteristic.lean) · 64 public theorems · 16 definitions · 1,465 lines

This module develops the positive-characteristic center and module-basis theory of the universal Weyl algebra `WeylAlgebra R σ` in prime characteristic `p`:

1. Exact center isomorphism `centerMvPolyAlgEquiv : MvPolynomial (σ ⊕ σ) R ≃ₐ[R] Subalgebra.center R (WeylAlgebra R σ)` (`X (inl i) ↦ X_i ^ p`, `X (inr i) ↦ D_i ^ p`) and `center_eq_adjoin_gen_pow_char`.
2. Ordered Heisenberg–Weyl monomials `weylPairMonomial`, general center linear independence (`weylPairMonomial_linearIndependent_center`, `weylPairMonomial_linearIndependent`), and the restricted PBW basis `restrictedCenterBasis` of rank `p ^ (2 * Fintype.card σ)` (`finrank_center_weylAlgebra`).
3. Symplectic duals (`symplecticDualOf`, `lie_self_symplecticDualOf`), general Heisenberg–Weyl `Z`-basis (`span_weylPairMonomial`, `weylPairCenterBasis`), Tsuchimoto bases (`tsuchimotoBasis`, `tsuchimotoHatBasis`, `lie_gen_tsuchimotoHatBasis`, `tsuchimotoHatBasis_pair_pow_pred`), the formal-derivation isomorphism `tsuchimotoPsiLinearEquiv` intertwining `⁅φ (gen R s), ·⁆` with `MvPolynomial.pderiv s`, center stability (`map_center_le_center`), induced center endomorphism (`centerEnd`), and `injective_iff_centerEnd_injective`.
4. Explicit positive and negative `[Nontrivial]` witnesses over `ZMod 2` on `Fin 1` (`X_notMem_center_zmod_two`, `center_ne_top_zmod_two`, `shearAutZModTwo`, `centerEnd_shearAutZModTwo_ne_id`).

**Main declarations**

- `WeylAlgebra.gen_pow_char_mem_center`, `WeylAlgebra.centerMvPolyAlgHom`, `WeylAlgebra.centerMvPolyAlgEquiv`, `WeylAlgebra.center_eq_adjoin_gen_pow_char`
- `WeylAlgebra.weylPairMonomial`, `WeylAlgebra.weylPairMonomial_linearIndependent`, `WeylAlgebra.restrictedCenterBasis`, `WeylAlgebra.finrank_center_weylAlgebra`
- `WeylAlgebra.symplecticDualOf`, `WeylAlgebra.lie_self_symplecticDualOf`, `WeylAlgebra.span_weylPairMonomial`, `WeylAlgebra.weylPairCenterBasis`, `WeylAlgebra.tsuchimotoBasis`, `WeylAlgebra.tsuchimotoHatBasis`, `WeylAlgebra.lie_gen_tsuchimotoHatBasis`, `WeylAlgebra.tsuchimotoHatBasis_pair_pow_pred`, `WeylAlgebra.tsuchimotoPsiLinearEquiv`, `WeylAlgebra.pderiv_tsuchimotoPsiLinearEquiv`, `WeylAlgebra.tsuchimotoPsiLinearEquiv_symm_X_pow_pred_mul`, `WeylAlgebra.map_center_le_center`, `WeylAlgebra.centerEnd`, `WeylAlgebra.injective_iff_centerEnd_injective`
- `WeylAlgebra.X_notMem_center_zmod_two`, `WeylAlgebra.center_ne_top_zmod_two`, `WeylAlgebra.shearAutZModTwo`, `WeylAlgebra.centerEnd_shearAutZModTwo_ne_id`

**Literature-linked results**

- *theorem, exact match* — Center polynomial isomorphism, restricted PBW basis, Tsuchimoto dual/hat bases, Tsuchimoto Ψ-equivalence, and induced endomorphism of the center. (8 declarations; Tsuchimoto 2005; McConnell & Robson 2001)
- *theorem, exact match* — Center generation by p-th powers, rank p^{2|σ|} over the center, Tsuchimoto derivation intertwining, invariance of the center under algebra endomorphisms, and injectivity reduction to centerEnd. (6 declarations; Tsuchimoto 2005; McConnell & Robson 2001)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Coutinho 1995](https://doi.org/10.1017/cbo9780511623653), *A Primer of Algebraic D-Modules*; [Tsuchimoto 2005](https://doi.org/10.18910/7472), *Endomorphisms of Weyl algebra and p-curvatures*


### Presentation and Symmetries of the Weyl Algebra

`PaperLib.RingTheory.WeylAlgebra.Presentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/Presentation.lean) · 82 public theorems · 15 definitions · 1,000 lines

This module constructs the universal Weyl algebra $W_\sigma(k)$ over a commutative semiring $k$ on an arbitrary index type $\sigma$ and develops its universal property, canonical symmetries, empty-index boundary isomorphism, and the Wintner–Wielandt trace obstruction:

- Weyl pairs (`IsWeylPair`) in any associative unital semiring $A$, homomorphism pushforward and injective/equivalence transfer (`IsWeylPair.map`, `IsWeylPair.map_iff`, `RingEquiv.isWeylPair_comp_iff`), and exact power commutation identities (`IsWeylPair.d_mul_x_pow_self`, `IsWeylPair.d_pow_mul_x_self`).
- The universal Weyl algebra (`WeylAlgebra k σ`) presented as the `RingQuot` of `FreeAlgebra k (σ ⊕ σ)` by the Heisenberg commutation relations (`WeylAlgebra.Rel`), together with canonical generators (`WeylAlgebra.X`, `WeylAlgebra.D`), universal property equivalence (`WeylAlgebra.lift`), algebra-homomorphism and algebra-equivalence extensionality (`WeylAlgebra.algHom_ext`, `WeylAlgebra.algHom_ext_iff`, `WeylAlgebra.algEquiv_ext`, `WeylAlgebra.algEquiv_ext_iff`), generation (`WeylAlgebra.adjoin_generators_eq_top`), structural induction (`WeylAlgebra.induction_on`), and the empty-index scalar isomorphism (`WeylAlgebra.isEmptyAlgEquiv`).
- Over a commutative ring $R$, the order-$4$ symplectic Fourier automorphism (`WeylAlgebra.fourierAlgEquiv`, `WeylAlgebra.eq_fourierAlgEquiv`) and formal transpose anti-isomorphism (`WeylAlgebra.transposeAlgEquiv`, `WeylAlgebra.eq_transposeAlgEquiv`).
- The Wintner–Wielandt trace obstruction (`IsWeylPair.not_of_module_end_charZero`, `WeylAlgebra.isEmpty_algHom_end_of_charZero`) ruling out Weyl pairs in endomorphism algebras of nontrivial finite free modules in characteristic zero, contrasted with an explicit $2 \times 2$ matrix realization over $\mathbb{Z}/2\mathbb{Z}$ (`isWeylPair_charTwoMatrix`) and the non-Weyl zero pair (`IsWeylPair.not_zero`, `not_isWeylPair_zero_int`).

**Main declarations**

- `IsWeylPair`, `IsWeylPair.map`, `IsWeylPair.map_iff`, `RingEquiv.isWeylPair_comp_iff`: predicate characterizing $\sigma$-indexed Heisenberg–Weyl generator pairs in a semiring and its transfer along ring homomorphisms and equivalences.
- `WeylAlgebra`, `WeylAlgebra.X`, `WeylAlgebra.D`, `WeylAlgebra.lift`, `WeylAlgebra.algHom_ext_iff`, `WeylAlgebra.algEquiv_ext`, `WeylAlgebra.algEquiv_ext_iff`, `WeylAlgebra.isEmptyAlgEquiv`: universal Weyl algebra, canonical coordinate and differential generators, universal property equivalence, extensionality, and empty-index scalar isomorphism.
- `WeylAlgebra.fourierAlgEquiv`, `WeylAlgebra.eq_fourierAlgEquiv`, `WeylAlgebra.transposeAlgEquiv`, `WeylAlgebra.eq_transposeAlgEquiv`: symplectic Fourier automorphism, formal transpose isomorphism onto the opposite algebra, and their uniqueness.
- `IsWeylPair.not_of_module_end_charZero`, `WeylAlgebra.isEmpty_algHom_end_of_charZero`: characteristic-zero finite-rank trace obstruction.
- `charTwoMatrixX`, `charTwoMatrixD`, `isWeylPair_charTwoMatrix`, `charTwoMatrixFin2X`, `charTwoMatrixFin2D`, `isWeylPair_charTwoMatrixFin2`, `IsWeylPair.not_zero`, `not_isWeylPair_zero_int`: explicit nontrivial $2 \times 2$ and multi-index $4 \times 4$ matrix Weyl pairs in characteristic $2$ and zero-pair non-Weyl witnesses.

**Literature-linked results**

- *theorem, exact match* — Weyl pair predicate, defining relations, universal WeylAlgebra, generators X and D, universal lift, Fourier automorphism, and transpose anti-equivalence. (8 declarations; McConnell & Robson 2001; Coutinho 1995; Dixmier 1968)
- *theorem, exact match* — Canonical commutation relations [D_i, X_j] = δ_{ij}, power commutation formula [D, X^n] = n X^{n-1}, universal uniqueness, and finite-matrix Weyl pair in characteristic 2. (5 declarations; McConnell & Robson 2001; Coutinho 1995; Dixmier 1968)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Coutinho 1995](https://doi.org/10.1017/cbo9780511623653), *A Primer of Algebraic D-Modules*; [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Dixmier 1968](https://doi.org/10.24033/bsmf.1667), *Sur les algèbres de Weyl*


### Automorphism Group and Domain Structure of the Quantized Weyl Algebra

`PaperLib.RingTheory.WeylAlgebra.QWeylAlgebra.Automorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/QWeylAlgebra/Automorphism.lean) · 29 public theorems · 8 definitions · 1,204 lines

Flags: 1 formalization caveat

This module develops diagonal torus automorphisms, total degree, domain and unit classification, and the Alev–Dumas / Suárez-Alvarez–Vivas Theorem B automorphism classification for the rank-$1$ quantized Weyl algebra `PaperLib.QWeylAlgebra k q 1 0` ($D X = q X D + 1$):

1. **Diagonal torus automorphisms**: `PaperLib.QWeylAlgebra.diagAlgEquiv` ($X \mapsto \mu X$, $D \mapsto \mu^{-1} D$), `PaperLib.QWeylAlgebra.diagAutHom`, injectivity over any commutative semiring, and the scaling equivalence `PaperLib.QWeylAlgebra.exists_diag_algEquiv_iff`.
2. **PBW total degree, domain property, and units**: `PaperLib.QWeylAlgebra.totDeg` on `PaperLib.QWeylAlgebra k q h s`, degree additivity `totDeg_mul_of_le_one`, `noZeroDivisors_of_le_one`, `isDomain_of_le_one`, and scalar unit classification `isUnit_iff_of_le_one` for $s \le 1$, $q \neq 0$ over any integral domain.
3. **Automorphism classification away from $q^2 = 1$**: using the commutator element `normalCommutator` ($D X - X D = (q - 1) X D + 1$) and the abelianization homomorphism to Laurent polynomials, `PaperLib.QWeylAlgebra.aut_eq_diag_of_sq_ne_one` and `PaperLib.QWeylAlgebra.autMulEquivOfSqNeOne` establish `kˣ ≃* (QWeylAlgebra k q 1 0 ≃ₐ[k] ...)` over any field `K` with $q \neq 0$ and $q^2 \neq 1$, together with `ℚ`-witnesses at $q = 2$, $q = 1$, $q = -1$, and $q = 0$.

**Main definitions**

- `PaperLib.QWeylAlgebra.diagAlgEquiv`, `PaperLib.QWeylAlgebra.diagAutHom`
- `PaperLib.QWeylAlgebra.totDeg`, `PaperLib.QWeylAlgebra.normalCommutator`, `PaperLib.QWeylAlgebra.autMulEquivOfSqNeOne`

**Main results**

- `PaperLib.QWeylAlgebra.diagAutHom_injective`, `PaperLib.QWeylAlgebra.exists_diag_algEquiv_iff`
- `PaperLib.QWeylAlgebra.totDeg_eq_zero_iff`, `PaperLib.QWeylAlgebra.totDeg_mul_le_of_le_one`, `PaperLib.QWeylAlgebra.noZeroDivisors_of_le_one`, `PaperLib.QWeylAlgebra.isDomain_of_le_one`, `PaperLib.QWeylAlgebra.totDeg_mul_of_le_one`, `PaperLib.QWeylAlgebra.isUnit_iff_of_le_one`
- `PaperLib.QWeylAlgebra.aut_eq_diag_of_sq_ne_one`
- `PaperLib.QWeylAlgebra.ratTwo_aut_eq_diag`, `PaperLib.QWeylAlgebra.ratOne_shift_not_diag`, `PaperLib.QWeylAlgebra.ratNegOne_swap_not_diag`, `PaperLib.QWeylAlgebra.ratZero_conj_not_diag`

**Literature-linked results**

- *theorem, exact match* — Rigidity of automorphisms of the quantum Weyl algebra A₁^q(K) for q ≠ 0 and q² ≠ 1, triviality of nonscalar units, and non-diagonal automorphisms at q = ±1, 0 (7 declarations; Suárez-Alvarez & Vivas 2014)

**Sources**: [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Suárez-Alvarez & Vivas 2014](https://doi.org/10.1016/j.jalgebra.2014.08.045), *Automorphisms and isomorphisms of quantum generalized Weyl algebras*


### Generalized $q$-Weyl Algebras, PBW Basis, and Word Normal Ordering

`PaperLib.RingTheory.WeylAlgebra.QWeylAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/QWeylAlgebra/Basic.lean) · 126 public theorems · 18 definitions · 1,492 lines

Flags: 1 formalization caveat

This module develops the characteristic-free rank-$1$ generalized $q$-Weyl (Mansour–Schork–Shattuck) Ore algebra $W_{q, h, s}(k)$ over an arbitrary commutative semiring $k$, generated by $X$ and $D$ subject to $D X = q X D + h X^s$ for parameters $q, h \in k$ and $s \in \mathbb{N}$:

- Generalized $q$-Weyl pairs (`PaperLib.IsQWeylPair`), homomorphism/equivalence transfer, rank-$1$ Weyl comparison (`PaperLib.isQWeylPair_one_one_zero_iff`), and generalized power commutation (`PaperLib.IsQWeylPair.d_mul_x_pow`).
- The universal algebra `PaperLib.QWeylAlgebra k q h s`, generators `PaperLib.QWeylAlgebra.X` and `PaperLib.QWeylAlgebra.D`, universal property `PaperLib.QWeylAlgebra.lift`, extensionality, induction, and the classical isomorphism `PaperLib.QWeylAlgebra.weylAlgebraUnitAlgEquiv`.
- Characteristic-free PBW linear isomorphism `PaperLib.QWeylAlgebra.pbwLinearEquiv : Polynomial (Polynomial k) ≃ₗ[k] QWeylAlgebra k q h s` via the faithful representation `PaperLib.QWeylAlgebra.symbolEndAlgHom`, PBW coordinates `PaperLib.QWeylAlgebra.pbwCoeff`, nontriviality `PaperLib.QWeylAlgebra.instNontrivial`, and generator multiplication recurrences.
- Word evaluation (`PaperLib.QWeylAlgebra.evalWord`) on `List DyckStep` and normal-ordering theorems for the $q$-shift algebra (`PaperLib.QWeylAlgebra.qShiftNormalCoeff`) and the $q$-Weyl algebra (`PaperLib.QWeylAlgebra.qWeylNormalCoeff`), with concrete witnesses over $\mathbb{Z}[X]$.

**Main definitions**

- `PaperLib.IsQWeylPair`, `PaperLib.QWeylAlgebra`, `PaperLib.QWeylAlgebra.X`, `PaperLib.QWeylAlgebra.D`, `PaperLib.QWeylAlgebra.lift`, `PaperLib.QWeylAlgebra.weylAlgebraUnitAlgEquiv`
- `PaperLib.QWeylAlgebra.pbwLinearMap`, `PaperLib.QWeylAlgebra.symbolEndAlgHom`, `PaperLib.QWeylAlgebra.pbwLinearEquiv`, `PaperLib.QWeylAlgebra.pbwCoeff`
- `PaperLib.QWeylAlgebra.evalWord`, `PaperLib.QWeylAlgebra.qShiftNormalCoeff`, `PaperLib.QWeylAlgebra.qWeylNormalCoeff`

**Main results**

- `PaperLib.IsQWeylPair.map`, `PaperLib.IsQWeylPair.d_mul_x_pow`, `PaperLib.isQWeylPair_one_one_zero_iff`
- `PaperLib.QWeylAlgebra.pbwLinearMap_bijective`, `PaperLib.QWeylAlgebra.algebraMap_injective`, `PaperLib.QWeylAlgebra.eq_sum_pbwCoeff`
- `PaperLib.QWeylAlgebra.evalWord_qShift_eq_sum`, `PaperLib.QWeylAlgebra.evalWord_qWeyl_eq_sum`

**Literature-linked results**

- *theorem, exact match* — Higher commutation identities DX^n = q^n X^n D + h[n]_q X^{n+s-1} and linear bijectivity of the PBW monomial map (6 declarations; Benkart, Lopes & Ondrus 2014)
- *theorem, close match* — Normal-ordered PBW expansions and q-Stirling/rook recurrence relations for words in X and D (4 declarations; Mansour & Schork 2015)

**Sources**: [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Benkart, Lopes & Ondrus 2014](https://doi.org/10.1090/s0002-9947-2014-06144-8), *A parametric family of subalgebras of the Weyl algebra I. Structure and automorphisms*; [Mansour & Schork 2015](https://doi.org/10.1201/b18869), *Commutation Relations, Normal Ordering, and Stirling Numbers*


### Faithfulness, Center, and Simplicity of the Weyl Algebra

`PaperLib.RingTheory.WeylAlgebra.Simplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/Simplicity.lean) · 63 public theorems · 8 definitions · 1,191 lines

This module connects the universal Weyl algebra `WeylAlgebra k σ` with the concrete polynomial differential operator algebra `MvPolynomial.weylAlgebra k σ`, establishing faithfulness of the polynomial representation, the abstract Poincaré–Birkhoff–Witt (PBW) linear equivalence, center triviality in characteristic zero vs. positive characteristic, and simplicity over characteristic-zero fields together with sharp ring and characteristic counterexamples:

- The polynomial operators `MvPolynomial.weylMulX` and `MvPolynomial.weylPderiv` form a Weyl pair (`MvPolynomial.isWeylPair_weylMulX_weylPderiv`), inducing the canonical representation `WeylAlgebra.toPolynomialEndAlgHom` onto `MvPolynomial.weylAlgebra k σ` and the surjective normally ordered PBW map `WeylAlgebra.pbwLinearMap` factoring `MvPolynomial.weylDiffOp`.
- Over any characteristic-zero commutative semiring `K` with cancellative addition and cancellative nonzero multiplication, `WeylAlgebra.pbwLinearMap` and `WeylAlgebra.toPolynomialEndAlgHom` are injective, yielding the PBW linear isomorphism `WeylAlgebra.pbwLinearEquiv` and the canonical algebra isomorphism `WeylAlgebra.toPolynomialWeylAlgEquiv`. Moreover, `WeylAlgebra k σ` is nontrivial over every nontrivial commutative semiring `k` (`WeylAlgebra.instNontrivial`).
- Constant-derivation characterization (`MvPolynomial.forall_pderiv_eq_zero_iff`) and scalar center theorems (`MvPolynomial.center_weylAlgebra_eq_bot`, `WeylAlgebra.center_eq_bot`) over characteristic-zero integral domains, contrasted with central $p$-th powers (`WeylAlgebra.X_pow_char_mem_center`, `WeylAlgebra.D_pow_char_mem_center`) and non-scalar center over $\mathbb{Z}/2\mathbb{Z}$ (`WeylAlgebra.center_zmod_two_ne_bot`).
- Strict total-degree drop under nonzero partial differentiation (`MvPolynomial.totalDegree_pderiv_lt`), simplicity of `MvPolynomial.weylAlgebra F σ` and `WeylAlgebra F σ` over characteristic-zero fields (`MvPolynomial.instIsSimpleRingWeylAlgebra`, `WeylAlgebra.instIsSimpleRing`), automatic injectivity of ring homomorphisms into nontrivial semirings (`WeylAlgebra.ringHom_injective_of_charZero`), and sharp non-simplicity of `WeylAlgebra ℤ σ` (`WeylAlgebra.not_isSimpleRing_int`) and `WeylAlgebra (ZMod 2) Unit` (`WeylAlgebra.not_isSimpleRing_zmod_two`).

**Main declarations**

- `MvPolynomial.isWeylPair_weylMulX_weylPderiv`: polynomial coordinate multiplications and partial derivatives form a Weyl pair.
- `WeylAlgebra.toPolynomialEndAlgHom`, `WeylAlgebra.toPolynomialWeylAlgHom`: canonical polynomial operator representation of `WeylAlgebra k σ` and its codomain restriction onto `MvPolynomial.weylAlgebra k σ`.
- `WeylAlgebra.XMonomial`, `WeylAlgebra.ofMvPolynomialX`, `WeylAlgebra.DMonomial`, `WeylAlgebra.pbwLinearMap`: coordinate and differential multi-index monomials, coordinate polynomial embedding, and universal normally ordered PBW map.
- `WeylAlgebra.pbwLinearEquiv`, `WeylAlgebra.toPolynomialWeylAlgEquiv`: characteristic-zero PBW linear equivalence and algebra isomorphism `WeylAlgebra K σ ≃ₐ[K] MvPolynomial.weylAlgebra K σ`.
- `MvPolynomial.forall_pderiv_eq_zero_iff`, `MvPolynomial.center_weylAlgebra_eq_bot`, `WeylAlgebra.center_eq_bot`: constant-derivation criterion and characteristic-zero center theorems.
- `WeylAlgebra.X_pow_char_mem_center`, `WeylAlgebra.D_pow_char_mem_center`, `WeylAlgebra.X_sq_notMem_bot_zmod_two`, `WeylAlgebra.center_zmod_two_ne_bot`: positive-characteristic central powers and non-scalar center witness.
- `MvPolynomial.totalDegree_pderiv_lt`, `MvPolynomial.instIsSimpleRingWeylAlgebra`, `WeylAlgebra.instIsSimpleRing`, `WeylAlgebra.ringHom_injective_of_charZero`, `WeylAlgebra.not_isSimpleRing_int`, `WeylAlgebra.not_isSimpleRing_zmod_two`: simplicity over characteristic-zero fields and sharp ring/characteristic counterexamples.

**Literature-linked results**

- *theorem, exact match* — Canonical polynomial representation, PBW linear equivalence, isomorphism with MvPolynomial.weylAlgebra, and simplicity instances over characteristic-zero fields. (6 declarations; McConnell & Robson 2001; Coutinho 1995; Dixmier 1968)
- *theorem, exact match* — Center triviality in characteristic zero, centrality of X^p and D^p in prime characteristic, injectivity of nonzero ring homomorphisms from A_n(k), and non-simplicity over ℤ and 𝔽₂. (7 declarations; McConnell & Robson 2001; Coutinho 1995; Dixmier 1968)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Coutinho 1995](https://doi.org/10.1017/cbo9780511623653), *A Primer of Algebraic D-Modules*; [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Dixmier 1968](https://doi.org/10.24033/bsmf.1667), *Sur les algèbres de Weyl*


### Skew Fields, Simple Polynomial Modules, and Rational Ore Localizations of Weyl Algebras

`PaperLib.RingTheory.WeylAlgebra.SkewField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/SkewField.lean) · 46 public theorems · 23 definitions · 1,249 lines

This module establishes two-sided Noetherianity and the $(2n)$-step surjective iterated Ore extension presentation of $A_n(k)$, the infinite family of simple twisted polynomial modules $N_f$ over $A_1(k)$ in characteristic zero, and the center, module-finiteness, and positive-characteristic skew rational PID localization of the Weyl skew fields $D_n(k) = Q(A_n(k))$ under standard Lean axioms.

**Main declarations**

- `WeylAlgebra.isIteratedSurjOreExtension_fin`, `WeylAlgebra.isNoetherianRing_fin`, `WeylAlgebra.isNoetherianRing_mulOpposite_fin`: iterated surjective Ore presentation and two-sided Noetherianity of $A_n(k)$ (and `isNoetherianRing_unit` for $A_1(k)$).
- `WeylAlgebra.PolyTwistModule`, `WeylAlgebra.hasInfinitelyManySimpleRightModules_unit`: twisted polynomial simple modules $N_f$ and infinitely many simple right $A_1(k)$-modules in char $0$.
- `WeylAlgebra.charZero_center_goldieQuotient`, `WeylAlgebra.charP_finite_over_center_goldieQuotient`, `WeylAlgebra.ratFuncOre`, `WeylAlgebra.charP_hasInfinitelyManySimpleRightModules_ratFuncOre`: center and skew rational Ore PID localization of $D_n(k)$.

**Literature-linked results**

- *theorem, exact match* — Tensor splitting, inductive Ore isomorphism, simple twisted polynomial modules N_f, skew rational function division ring, and rational Ore PID localization. (6 declarations; Gelfand & Kirillov 1966; McConnell & Robson 2001; Cohn 1995)
- *theorem, exact match* — Two-sided Noetherianity of A_n(k), simplicity and infinitude of twisted polynomial modules, center of Weyl skew fields in char 0 vs. char p, and HNP/simple-module properties of ratFuncOre. (9 declarations; Gelfand & Kirillov 1966; McConnell & Robson 2001; Dixmier 1968)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields*; [Draxl 1983](https://doi.org/10.1017/cbo9780511661907), *Skew Fields*; [Coutinho 1995](https://doi.org/10.1017/cbo9780511623653), *A Primer of Algebraic D-Modules*; [Gelfand & Kirillov 1966](https://doi.org/10.1007/bf02684800), *Sur les corps liés aux algèbres enveloppantes des algèbres de Lie*; [Dixmier 1968](https://doi.org/10.24033/bsmf.1667), *Sur les algèbres de Weyl*


### Universal PBW Basis, Base Change, Total Degree Filtration, and Jacobson Commutator Powers

`PaperLib.RingTheory.WeylAlgebra.UniversalPBW` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WeylAlgebra/UniversalPBW.lean) · 122 public theorems · 14 definitions · 1,470 lines

This module upgrades the Poincaré–Birkhoff–Witt (PBW) theory of `WeylAlgebra k σ` to arbitrary commutative semirings and commutative rings (including positive characteristic and mixed/nilpotent base rings such as truncated Witt vectors), develops functorial ring-homomorphism base change, introduces the PBW total degree filtration together with its commutator degree drop and integral domain consequences, and establishes the iterated adjoint binomial expansion and Jacobson's $p$-th power commutator formula in prime characteristic.

**Main declarations**

- `WeylAlgebra.symbolMulX`, `WeylAlgebra.symbolDeriv`, `WeylAlgebra.isWeylPair_symbol`, `WeylAlgebra.symbolEndAlgHom`: characteristic-free Weyl pair and $k$-algebra representation on the PBW symbol space `MvPolynomial σ (MvPolynomial σ k)`.
- `WeylAlgebra.pbwLinearMap_injective_of_commSemiring`, `WeylAlgebra.pbwLinearMap_bijective`, `WeylAlgebra.universalPbwLinearEquiv`, `WeylAlgebra.pbwCoordsLinearEquiv`, `WeylAlgebra.universalPbwBasis`, `WeylAlgebra.instModuleFree`, `WeylAlgebra.ofMvPolynomialX_injective`, `WeylAlgebra.algebraMap_injective`, `WeylAlgebra.instCharP`: characteristic-free PBW isomorphism, monomial basis, freeness, and characteristic preservation over any commutative semiring `k`.
- `WeylAlgebra.gen`, `WeylAlgebra.symplecticScalar`, `WeylAlgebra.lie_gen_gen`, `WeylAlgebra.algHomOfGen`, `WeylAlgebra.ringHom_ext`: unified symplectic generators and universal lift / extensionality principles.
- `WeylAlgebra.mapRingHom`, `WeylAlgebra.mapRingEquiv`, `WeylAlgebra.repr_universalPbwBasis_mapRingHom`, `WeylAlgebra.mapRingHom_surjective`, `WeylAlgebra.mapRingHom_injective_iff`, `WeylAlgebra.mem_ker_mapRingHom_iff`: functorial scalar base change along ring homomorphisms and PBW coordinate compatibility.
- `WeylAlgebra.totalDegree`, `WeylAlgebra.pbwDegreeLE`, `WeylAlgebra.mul_mem_pbwDegreeLE`, `WeylAlgebra.universalPbwBasis_mul_sub_mem_pbwDegreeLE`, `WeylAlgebra.lie_mem_pbwDegreeLE`, `WeylAlgebra.totalDegree_lie_le`, `WeylAlgebra.homogeneousSlice`, `WeylAlgebra.totalDegree_mul`, `WeylAlgebra.totalDegree_pow`, `WeylAlgebra.instNoZeroDivisors`, `WeylAlgebra.instIsDomainUniversal`: PBW total degree filtration, normal-ordering congruence, commutator degree drop by `2`, exact degree additivity, and integral domain structure.
- `Ring.lie_iterate_expChar_pow_sub_one`, `Ring.lie_iterate_char_sub_one`, `LieAlgebra.ad_pow_char_pred_apply`, `Ring.add_pow_char_of_commute_lie_iterate`, `Ring.add_pow_char_of_commute_ad`: iterated adjoint geometric expansion and Jacobson's $p$-th power commutator formula, together with positive-characteristic witnesses on `WeylAlgebra (ZMod 2) Unit`.

**Literature-linked results**

- *theorem, exact match* — Symbol representation, universal PBW basis over arbitrary commutative semirings, symplectic scalar pairing, base-change map, total degree filtration, and top homogeneous slice. (8 declarations; McConnell & Robson 2001; Coutinho 1995; Dixmier 1996)
- *theorem, exact match* — Characteristic-free PBW bijectivity, symplectic bracket identity, multiplicativity of total degree and leading homogeneous slices, and Jacobson's (a + b)^p commutator-power identity. (7 declarations; McConnell & Robson 2001; Coutinho 1995; Dixmier 1996)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Coutinho 1995](https://doi.org/10.1017/cbo9780511623653), *A Primer of Algebraic D-Modules*; [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Dixmier 1996](https://doi.org/10.1090/gsm/011), *Enveloping Algebras*


