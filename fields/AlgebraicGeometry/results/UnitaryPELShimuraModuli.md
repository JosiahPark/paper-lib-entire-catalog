# Unitary PEL Shimura Moduli

Area `PaperLib.AlgebraicGeometry.UnitaryPELShimuraModuli` of DeepMind's PaperLib: 9 modules, 448 public theorems, 187 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BallTransitivityAnisotropy` | 45 | Archimedean Splitting, Ball Transitivity, Deligne Axioms, and Division Anisotropy |
| `CyclotomicDivisionAlgebra` | 38 | Degree-Three Cyclotomic Division Algebra and Cyclic Crossed-Product Realization |
| `CyclotomicDivisionPEL` | 71 | Cyclotomic Field CM Decomposition and Cyclic Cubic CM Extension |
| `CyclotomicDivisionStructure` | 24 | PEL Complex Structure, Real Splitting, and KHT Signature on `CyclotomicEightDivAlg` |
| `CyclotomicPlaceFive` | 12 | Local `5`-Adic Splitting of `CyclotomicEightDivAlg` over `ℚ₅(√2)` |
| `KhtPELDatum` | 55 | Kottwitz–Harris–Taylor Unitary PEL Shimura Data, Reflex Dichotomy, and Good Reduction |
| `NeatGoodReduction` | 46 | Neat Level Structures, Split-Prime Decompositions, and Morita–Dieudonné Reduction |
| `SignatureReflexField` | 91 | Hodge Structures, Symmetric Domains, and Reflex Fields of Unitary PEL Shimura Data |
| `SimplePELDatum` | 66 | Simple Unitary PEL Shimura Data and Archimedean Similitude Groups |

### Archimedean Splitting, Ball Transitivity, Deligne Axioms, and Division Anisotropy

`PaperLib.AlgebraicGeometry.UnitaryPELShimuraModuli.BallTransitivityAnisotropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/UnitaryPELShimuraModuli/BallTransitivityAnisotropy.lean) · 45 public theorems · 15 definitions · 837 lines

Trace-form specialization, Kottwitz–Harris–Taylor unitary PEL structure class `IsKhtPelStructure`, archimedean unitary splitting, hyperbolic ball transvections on `ComplexUnitBall m`, verification of Deligne's `(SV1)`–`(SV3)` axioms, and division-algebra anisotropy, proved under standard Lean axioms.

**Main declarations**

- `UnitaryPELShimura.skewHermitianMulForm`, `UnitaryPELShimura.algTraceForm_nondegenerate_of_csa`, `UnitaryPELShimura.algTrace_star_eq_complexConj`, `UnitaryPELShimura.isPelSymplecticForm_skewHermitianMulForm`.
- `UnitaryPELShimura.pelTauSpace`, `UnitaryPELShimura.pelTauPlusSpace`, `UnitaryPELShimura.pelTauMinusSpace`, `UnitaryPELShimura.IsKhtPelStructure`.
- `UnitaryPELShimura.khtArchSigMatrix`, `UnitaryPELShimura.khtArchSimilitudeGroup`, `UnitaryPELShimura.khtArchSimilitudeEquiv`, `UnitaryPELShimura.khtArchUnitKerEquiv`, `UnitaryPELShimura.ballTransvection`, `UnitaryPELShimura.unitaryBallOrbitEquiv`.
- `UnitaryPELShimura.IsKhtPelStructure.deligneAxioms`, `UnitaryPELShimura.IsKhtPelStructure.division_anisotropy`.

**Literature-linked results**

- *theorem, exact match* — Transitivity on the complex ball, compactness of maximal unitary stabilizers, Deligne's axioms (SV1)-(SV3), and anisotropy of division-algebra unitary groups. (4 declarations; Harris & Taylor 2002; Deligne 1979; Kottwitz 1992)

**Sources**: [Harris & Taylor 2002](https://doi.org/10.1515/9781400837205), *The Geometry and Cohomology of Some Simple Shimura Varieties*; [Kottwitz 1992](https://doi.org/10.1090/s0894-0347-1992-1124982-1), *Points on Some Shimura Varieties Over Finite Fields*; [Deligne 1979](https://doi.org/10.1090/pspum/033.2/546620), *Variétés de Shimura: interprétation modulaire, et techniques de construction de modèles canoniques*; [Milne 2004](https://openalex.org/W190387743), *Introduction to Shimura Varieties*


### Degree-Three Cyclotomic Division Algebra and Cyclic Crossed-Product Realization

`PaperLib.AlgebraicGeometry.UnitaryPELShimuraModuli.CyclotomicDivisionAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/UnitaryPELShimuraModuli/CyclotomicDivisionAlgebra.lean) · 38 public theorems · 16 definitions · 1,106 lines

Constructs the degree-3 cyclic division algebra `CyclotomicEightDivAlg = (L/F, σ, a₈)` over `F = CyclotomicField 8 ℚ` with `L = CyclotomicEightCubicExt` and `a₈ = (4 + i)/(4 - i)`, equips it with a positive involution of the second kind, realizes `L/F` as a cyclic Galois extension, exhibits an `F`-algebra isomorphism `CyclotomicEightDivAlg ≃ₐ[F]` `PaperLib.BrauerGroup.CyclicAlgebra`, and deduces non-splitting in `TauCeti.BrauerGroup F` from `a₈ ∉ TauCeti.normGroup F L`, proved under standard Lean axioms.

**Main declarations**

- `UnitaryPELShimura.cyclotomicEightCyclicUnit`, `UnitaryPELShimura.cyclotomicEightCyclicUnitUnit`, `UnitaryPELShimura.CyclotomicEightDivAlg`, `UnitaryPELShimura.cyclotomicEightDivMul`, `UnitaryPELShimura.instDivisionRingCyclotomicEightDivAlg`.
- `UnitaryPELShimura.instIsCentralFCyclotomicEightDivAlg`, `UnitaryPELShimura.deg_cyclotomicEightDivAlg`, `UnitaryPELShimura.instIsSecondKindCyclotomicEightDivAlg`, `UnitaryPELShimura.instIsPositiveInvolutionCyclotomicEightDivAlg`.
- `UnitaryPELShimura.cyclotomicEightCubic_mem_zpowers`, `UnitaryPELShimura.instIsGaloisCyclotomicEightCubicExt`, `UnitaryPELShimura.cyclotomicEightDivAlgEquivCyclicAlgebra`, `UnitaryPELShimura.cyclotomicEightCyclicUnit_not_mem_normGroup`, `UnitaryPELShimura.crossedProductClass_cyclotomicEight_ne_one`.

**Literature-linked results**

- *theorem, exact match* — Degree-3 computation, non-norm criterion for (4+i)/(4-i), and nontriviality of the cyclic Brauer class. (3 declarations; Pierce 1982; Gille & Szamuely 2006)

**Sources**: [Pierce 1982](https://doi.org/10.1007/978-1-4757-0163-0), *Associative Algebras*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Harris & Taylor 2002](https://doi.org/10.1515/9781400837205), *The Geometry and Cohomology of Some Simple Shimura Varieties*


### Cyclotomic Field CM Decomposition and Cyclic Cubic CM Extension

`PaperLib.AlgebraicGeometry.UnitaryPELShimuraModuli.CyclotomicDivisionPEL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/UnitaryPELShimuraModuli/CyclotomicDivisionPEL.lean) · 71 public theorems · 37 definitions · 1,497 lines

This module builds the arithmetic foundation for the degree-3 cyclotomic division algebra PEL datum over `F = CyclotomicField 8 ℚ`, verified strictly from standard Lean axioms:

1. The CM decomposition `cyclotomicEightQuadDecomp` and lifted CM type `cyclotomicEightCMType`.
2. The cyclic cubic CM extension `CyclotomicEightCubicExt = F[X] / (X^3 + X^2 - 4X + 1)` with Galois generator `cubicSigma`, complex conjugation `cubicConj`, and `(4 + i)`-adic norm-descent obstruction `norm_cubicSigma_ne_cyclicUnit_core`.
3. Ordered real roots `cubicRoot`, complex embeddings `cubicEmb`, and trace positivity `algTrace_cubicExt_mul_cubicConj_pos`.

**Main declarations**

- `UnitaryPELShimura.isCMField_cyclotomicEight`, `UnitaryPELShimura.cyclotomicEightQuadDecomp`, `UnitaryPELShimura.cyclotomicEightCMType`.
- `UnitaryPELShimura.CyclotomicEightCubicExt`, `UnitaryPELShimura.cubicSigma`, `UnitaryPELShimura.cubicConj`, `UnitaryPELShimura.norm_cubicSigma_ne_cyclicUnit_core`.
- `UnitaryPELShimura.cubicRoot`, `UnitaryPELShimura.cubicEmb`, `UnitaryPELShimura.algTrace_cubicExt_mul_cubicConj_pos`.

**Literature-linked results**

- *theorem, close match* — Complex-conjugation compatibility and positivity of the Hermitian trace form on the cyclic cubic CM extension. (2 declarations; Harris & Taylor 2002)

**Sources**: [Harris & Taylor 2002](https://doi.org/10.1515/9781400837205), *The Geometry and Cohomology of Some Simple Shimura Varieties*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*


### PEL Complex Structure, Real Splitting, and KHT Signature on `CyclotomicEightDivAlg`

`PaperLib.AlgebraicGeometry.UnitaryPELShimuraModuli.CyclotomicDivisionStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/UnitaryPELShimuraModuli/CyclotomicDivisionStructure.lean) · 24 public theorems · 20 definitions · 1,038 lines

Equips the degree-3 cyclotomic division algebra `CyclotomicEightDivAlg` over `CyclotomicField 8 ℚ` with its skew-Hermitian alternating form `cyclotomicEightPelForm`, real splitting `cyclotomicEightRealEquiv : ℝ ⊗[ℚ] B ≃ₐ[ℝ] M₃(ℂ) × M₃(ℂ)`, positive PEL complex structure `cyclotomicEightComplexJ` (`IsPelComplexStruct`), Hodge eigenspace dimensions `(3, 6)` at `τ₁` and `(0, 9)` at `τ₂`, KHT signature `(1, 2) × (0, 3)`, and exact reflex field `τ₁(F)`, proved under standard Lean axioms.

**Main declarations**

- `UnitaryPELShimura.cyclotomicEightPsi0`, `UnitaryPELShimura.cyclotomicEightSkewForm`, `UnitaryPELShimura.cyclotomicEightPelForm`, `UnitaryPELShimura.isPelSymplecticForm_cyclotomicEightPelForm`.
- `UnitaryPELShimura.cyclotomicEightRealEquiv`, `UnitaryPELShimura.cyclotomicEightComplexJ`, `UnitaryPELShimura.instIsPelComplexStructCyclotomicEight`.
- `UnitaryPELShimura.cyclotomicEightTauSpace`, `UnitaryPELShimura.cyclotomicEightTauPlusSpace`, `UnitaryPELShimura.cyclotomicEightTauMinusSpace`, `UnitaryPELShimura.cyclotomicEight_kht_pel_signature`.

**Literature-linked results**

- *theorem, close match* — Verification of the Kottwitz-Harris-Taylor archimedean signature (1, 2) at the distinguished place and (0, 3) at the second place. (3 declarations; Harris & Taylor 2002; Kottwitz 1992)

**Sources**: [Harris & Taylor 2002](https://doi.org/10.1515/9781400837205), *The Geometry and Cohomology of Some Simple Shimura Varieties*; [Kottwitz 1992](https://doi.org/10.1090/s0894-0347-1992-1124982-1), *Points on Some Shimura Varieties Over Finite Fields*


### Local `5`-Adic Splitting of `CyclotomicEightDivAlg` over `ℚ₅(√2)`

`PaperLib.AlgebraicGeometry.UnitaryPELShimuraModuli.CyclotomicPlaceFive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/UnitaryPELShimuraModuli/CyclotomicPlaceFive.lean) · 12 public theorems · 10 definitions · 359 lines

Constructs the unramified quadratic extension `CyclotomicEightPlace5 = ℚ₅(√2)` over `ℚ₅`, lifts `F = CyclotomicField 8 ℚ` and `L = CyclotomicEightCubicExt` into `ℚ₅(√2)` via Hensel's lemma, and proves that `CyclotomicEightPlace5 ⊗[F] CyclotomicEightDivAlg ≃ₐ[ℚ₅(√2)] M₃(ℚ₅(√2))` under standard Lean axioms.

**Main declarations**

- `UnitaryPELShimura.exists_sqrtNegOne_padicInt5`, `UnitaryPELShimura.exists_cubicRoot_padicInt5`, `UnitaryPELShimura.irreducible_X_sq_sub_two_padic5`.
- `UnitaryPELShimura.CyclotomicEightPlace5`, `UnitaryPELShimura.place5ValEquiv`, `UnitaryPELShimura.place5Sqrt2`.
- `UnitaryPELShimura.cyclotomicEightToPlace5`, `UnitaryPELShimura.cyclotomicEightCubicExtToPlace5`, `UnitaryPELShimura.nonempty_algEquiv_matrix_cyclotomicEightPlace5`.

**Literature-linked results**

- *theorem, exact match* — Splitting isomorphism of CyclotomicEightDivAlg tensor Q_5(sqrt(2)) with M_3(Q_5(sqrt(2))). (2 declarations; Reiner 2003; Harris & Taylor 2002)

**Sources**: [Harris & Taylor 2002](https://doi.org/10.1515/9781400837205), *The Geometry and Cohomology of Some Simple Shimura Varieties*; [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*


### Kottwitz–Harris–Taylor Unitary PEL Shimura Data, Reflex Dichotomy, and Good Reduction

`PaperLib.AlgebraicGeometry.UnitaryPELShimuraModuli.KhtPELDatum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/UnitaryPELShimuraModuli/KhtPELDatum.lean) · 55 public theorems · 19 definitions · 1,341 lines

Hodge cocharacters, Galois signature stabilizers and the reflex-field dichotomy, split-prime general unitary group decompositions, good-reduction neat level subgroups, Morita Barsotti–Tate reduction, and concrete cyclotomic division-algebra (`n = 3, d = 2`) and quartic (`n = 2, d = 1` vs `n = 3, d = 1`) witnesses, proved under standard Lean axioms.

**Main declarations**

- `UnitaryPELShimura.pelHodgeCochar`, `UnitaryPELShimura.signatureAutStabilizer`, `UnitaryPELShimura.fullSignature`, `UnitaryPELShimura.IsKhtPelStructure.reflexField_dichotomy`.
- `UnitaryPELShimura.AlgSwapProd`, `UnitaryPELShimura.pelSplitGeneralGroup`, `UnitaryPELShimura.pelSplitGeneralGroupEquiv`, `UnitaryPELShimura.pelSplitGeneralWithDistinguishedMatrixEquiv`.
- `UnitaryPELShimura.IsSplitPrimeGoodReduction`, `UnitaryPELShimura.IsBarsottiTateSignature`, `UnitaryPELShimura.moritaRowFactor_barsottiTate_reduction`.
- `UnitaryPELShimura.splitPrimeGoodReductionWitness`, `UnitaryPELShimura.cyclotomicEightKhtDatumWitness`, `UnitaryPELShimura.cyclotomicFourReflexAndStabilizerWitness`.

**Literature-linked results**

- *theorem, exact match* — Neatness (torsion-freeness) of good-reduction principal level subgroups, Morita reduction to 1-dimensional Barsotti-Tate groups, and degree-3 Q(zeta_8) KHT datum witness. (3 declarations; Harris & Taylor 2002; Kottwitz 1992)

**Sources**: [Harris & Taylor 2002](https://doi.org/10.1515/9781400837205), *The Geometry and Cohomology of Some Simple Shimura Varieties*; [Kottwitz 1992](https://doi.org/10.1090/s0894-0347-1992-1124982-1), *Points on Some Shimura Varieties Over Finite Fields*; [Deligne 1971](https://doi.org/10.1007/bfb0058700), *Travaux de Shimura*


### Neat Level Structures, Split-Prime Decompositions, and Morita–Dieudonné Reduction

`PaperLib.AlgebraicGeometry.UnitaryPELShimuraModuli.NeatGoodReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/UnitaryPELShimuraModuli/NeatGoodReduction.lean) · 46 public theorems · 14 definitions · 1,048 lines

Foundational neatness, split-prime local group decompositions, integral self-dual hyperspecial lattices, Morita idempotent reductions, and modulo-`p` Dieudonné splittings for unitary PEL Shimura varieties under standard Lean axioms (two-prime Serre–Minkowski neatness and single-prime lift `eq_one_of_isOfFinOrder_of_prime_pow_dvd_sub_one`, `pelSplitProdGroupEquiv` and `pelSplitIntegralGroupEquiv`, `IsSelfDualOrderLattice`, `moritaRowFactorEquiv`, `moritaPDivisibleTowerFactor`, and `splitPrimeDieudonneDecomp`).

**Main declarations**

- `UnitaryPELShimura.eq_one_of_isOfFinOrder_of_sub_one_mem_two_primes`, `UnitaryPELShimura.eq_one_of_isOfFinOrder_of_prime_pow_dvd_sub_one`, `UnitaryPELShimura.isBorelNeat_twoPrimeCongruence`, `UnitaryPELShimura.isMulTorsionFree_adelicCongruence_via`, `UnitaryPELShimura.stabilizer_eq_bot_adelicCongruence_via`.
- `UnitaryPELShimura.pelSplitProdGroup`, `UnitaryPELShimura.pelSplitProdMultiplier`, `UnitaryPELShimura.pelSplitProdGroupEquiv`, `UnitaryPELShimura.pelSplitIntegralGroupEquiv`, `UnitaryPELShimura.swapProdMapRingHom`.
- `UnitaryPELShimura.symplecticDualLattice`, `UnitaryPELShimura.IsSelfDualOrderLattice`, `UnitaryPELShimura.isSelfDualOrderLattice_of_isSelfDual_altQForm`.
- `UnitaryPELShimura.moritaRowFactorEquiv`, `UnitaryPELShimura.moritaPDivisibleTowerFactor`, `UnitaryPELShimura.splitPrimeDieudonneDecomp`, `UnitaryPELShimura.oortUpperSubmodule`.

**Literature-linked results**

- *theorem, exact match* — Morita equivalence for p-divisible group towers and split-prime mod-p Dieudonne decomposition. (3 declarations; Kottwitz 1992; Harris & Taylor 2002)

**Sources**: [Kottwitz 1992](https://doi.org/10.1090/s0894-0347-1992-1124982-1), *Points on Some Shimura Varieties Over Finite Fields*; [Harris & Taylor 2002](https://doi.org/10.1515/9781400837205), *The Geometry and Cohomology of Some Simple Shimura Varieties*; [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*


### Hodge Structures, Symmetric Domains, and Reflex Fields of Unitary PEL Shimura Data

`PaperLib.AlgebraicGeometry.UnitaryPELShimuraModuli.SignatureReflexField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/UnitaryPELShimuraModuli/SignatureReflexField.lean) · 91 public theorems · 28 definitions · 1,484 lines

Hodge-theoretic, archimedean, anisotropic, and arithmetic reflex-field foundations for simple unitary PEL Shimura data of Kottwitz–Harris–Taylor (KHT) type over a CM field `F` in `namespace UnitaryPELShimura`, proven from standard Lean axioms.

**Main declarations**

- `UnitaryPELShimura.pelComplexJ`, `UnitaryPELShimura.pelComplexConjugation`, `UnitaryPELShimura.pelLatticeRatMap`, `UnitaryPELShimura.pelLatticeComplexMap`, `UnitaryPELShimura.pelLeftMulComplex`, `UnitaryPELShimura.pelComplexDeligneRep`.
- `UnitaryPELShimura.pelHodgeStructureOn`, `UnitaryPELShimura.pelLatticeHodgeStructure`, `UnitaryPELShimura.pelIntegralForm`, `UnitaryPELShimura.pelPolarization`, `UnitaryPELShimura.pelBLinearLieSubalgebra`, `UnitaryPELShimura.pel_bLinear_isDeligneLieSubalgebra`.
- `UnitaryPELShimura.IsKhtSignature`, `UnitaryPELShimura.posSimilitudeUnitary`, `UnitaryPELShimura.posSimilitudeActBall`, `UnitaryPELShimura.stabilizerUOneBaseUnitBallPtEquiv`, `UnitaryPELShimura.no_nonzero_nilpotent_end_of_division`.
- `UnitaryPELShimura.pelReflexChar`, `UnitaryPELShimura.pelReflexField`, `UnitaryPELShimura.pelReflexField_eq_fieldRange_of_kht_quad`, `UnitaryPELShimura.pelReflexField_eq_bot_of_n_eq_two_d_eq_one`.

**Literature-linked results**

- *theorem, exact match* — Exact determination of the reflex field of Kottwitz-Harris-Taylor simple unitary PEL Shimura data. (3 declarations; Harris & Taylor 2002; Kottwitz 1992; Deligne 1971)

**Sources**: [Kottwitz 1992](https://doi.org/10.1090/s0894-0347-1992-1124982-1), *Points on Some Shimura Varieties Over Finite Fields*; [Harris & Taylor 2002](https://doi.org/10.1515/9781400837205), *The Geometry and Cohomology of Some Simple Shimura Varieties*; [Deligne 1971](https://doi.org/10.1007/bfb0058700), *Travaux de Shimura*; [Milne 2004](https://openalex.org/W190387743), *Introduction to Shimura Varieties*


### Simple Unitary PEL Shimura Data and Archimedean Similitude Groups

`PaperLib.AlgebraicGeometry.UnitaryPELShimuraModuli.SimplePELDatum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/UnitaryPELShimuraModuli/SimplePELDatum.lean) · 66 public theorems · 28 definitions · 1,463 lines

This module formalizes the foundational algebraic and archimedean structures of Kottwitz–Harris–Taylor unitary PEL Shimura varieties directly on canonical `Mathlib` and `TauCeti` carriers:

1. **CM fields with imaginary quadratic decompositions and second-kind involutions**: `UnitaryPELShimura.IsSecondKindInvolution`, `UnitaryPELShimura.algTrace`, `UnitaryPELShimura.IsPositiveInvolution`, `UnitaryPELShimura.rosatiTraceForm`, `UnitaryPELShimura.CMFieldQuadDecomposition`, `UnitaryPELShimura.finrank_cmField_eq_two_mul_finrank_maximalRealSubfield`, positive definiteness of the Rosati trace form, and absence of nonzero self-adjoint nilpotents.
2. **Skew-Hermitian `B`-modules and alternating trace pairings**: `UnitaryPELShimura.IsPelSymplecticForm`, `UnitaryPELShimura.SkewHermitianBForm`, `UnitaryPELShimura.SkewHermitianBForm.isPelSymplecticForm_traceAltForm`.
3. **The `ℚ`-algebraic unitary similitude group `G(R)`**: `UnitaryPELShimura.pelSimilitudeGroup` as the `B`-centralizer subgroup of `PaperLib.LinearMap.BilinForm.similitudeGroup`, with rational multiplier character `UnitaryPELShimura.pelMultiplier`, unitary subgroup `UnitaryPELShimura.pelUnitGroup`, and functorial base-change homomorphism `UnitaryPELShimura.pelSimilitudeBaseChange`.
4. **PEL complex structures, Deligne torus homomorphism, and archimedean unitary decomposition**: `UnitaryPELShimura.IsPelComplexStruct`, `UnitaryPELShimura.deligneAlgHom`, `UnitaryPELShimura.deligneHom`, `UnitaryPELShimura.hermitianSigMatrix`, `UnitaryPELShimura.skewSigMatrix`, `UnitaryPELShimura.prodSimilitudeUnitary`, `UnitaryPELShimura.pelMatrixSimilitudeEquiv`, and `UnitaryPELShimura.exists_algEquiv_matrix_complex_of_isCMField`.

**Main declarations**

- `UnitaryPELShimura.IsSecondKindInvolution`, `UnitaryPELShimura.algTrace`, `UnitaryPELShimura.IsPositiveInvolution`, `UnitaryPELShimura.rosatiTraceForm`, `UnitaryPELShimura.CMFieldQuadDecomposition`.
- `UnitaryPELShimura.IsPelSymplecticForm`, `UnitaryPELShimura.SkewHermitianBForm`, `UnitaryPELShimura.pelSimilitudeGroup`, `UnitaryPELShimura.pelMultiplier`, `UnitaryPELShimura.pelUnitGroup`, `UnitaryPELShimura.pelSimilitudeBaseChange`.
- `UnitaryPELShimura.IsPelComplexStruct`, `UnitaryPELShimura.deligneAlgHom`, `UnitaryPELShimura.deligneHom`, `UnitaryPELShimura.hermitianSigMatrix`, `UnitaryPELShimura.skewSigMatrix`, `UnitaryPELShimura.prodSimilitudeUnitary`, `UnitaryPELShimura.pelMatrixSimilitudeEquiv`, `UnitaryPELShimura.exists_algEquiv_matrix_complex_of_isCMField`.

**Literature-linked results**

- *theorem, exact match* — Degree-2 relation [F : F^+] = 2, real-place count of F^+, and trivial action of second-kind involutions on the totally real subfield. (3 declarations; Kottwitz 1992; Harris & Taylor 2002)

**Sources**: [Kottwitz 1992](https://doi.org/10.1090/s0894-0347-1992-1124982-1), *Points on Some Shimura Varieties Over Finite Fields*; [Harris & Taylor 2002](https://doi.org/10.1515/9781400837205), *The Geometry and Cohomology of Some Simple Shimura Varieties*; [Milne 2004](https://openalex.org/W190387743), *Introduction to Shimura Varieties*


