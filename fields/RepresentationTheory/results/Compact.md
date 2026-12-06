# Compact

Area `PaperLib.RepresentationTheory.Compact` of DeepMind's PaperLib: 32 modules, 1,376 public theorems, 307 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BochnerFourier/Defs` | 98 | Assiamoua Bochner–Fourier Transform and Assiamoua–Fourier Spaces |
| `BochnerGodement/Duality` | 11 | Noncommutative Bochner–Godement Duality and Uniform Reconstruction |
| `BochnerGodement/Pontryagin` | 26 | Central Bochner–Weyl Character Duality, Commutativity Rigidity, and Pontryagin Bridge |
| `BochnerGodement/Synthesis` | 18 | Operator-Valued Fourier Convolution, Involution, and Bochner Synthesis |
| `BurnsideBrauer/Embedding` | 14 | Compact Burnside–Brauer–Rieffel Embedding and Projective Unitary Dual Embedding |
| `BurnsideBrauer/Fusion` | 15 | Tensor/Conjugate Character Identities and Clebsch–Gordan Fusion Calculus |
| `BurnsideBrauer/TensorPower` | 24 | Inductive Hilbert Tensor Powers and the Mixed Tensor Power `⋆`-Subalgebra |
| `CharacterExpansion` | 27 | Uniform Character Expansion and Finite-Product Sum-Integral Exchange on Compact Groups |
| `ClassFunction` | 89 | Central Reynolds Averaging, Continuous Convolution, and Uniform Character Completeness |
| `CommutatorIntegral` | 17 | Commutator Character Integrals on Compact Groups |
| `ConcreteTannakaDuality` | 46 | Concrete Symmetric Tensor Star-Categories and Woronowicz--Malacarne Tannakian Duality |
| `GelfandKazhdan` | 65 | Gelfand–Kazhdan Involution Criterion, Cartan Double-Coset Symmetry, and Godement $n$-Commutativity |
| `GelfandPair` | 63 | Compact Gelfand Pairs, Bi-Invariant Algebras, and Multiplicity-Free Criterion |
| `HausdorffYoung/Inequality` | 5 | Kunze's Noncommutative Hausdorff–Young Inequality and Its Dual |
| `HausdorffYoung/Schatten` | 59 | Schatten Norms, Weighted Dual Enorms, and Noncommutative Riemann–Lebesgue |
| `HausdorffYoung/Witnesses` | 4 | Non-Abelian Attainment and Exponent-Sharpness Witnesses for Hausdorff–Young |
| `PeterWeylCharInterop/IsotypicProjectionSchurBridge` | 32 | Peter-Weyl Isotypic Projections and Schur Orthogonality Bridge |
| `TannakaAutomorphisms` | 33 | Unitary Monoidal Automorphisms of the Fiber Functor and the Tannaka--Krein $*$-Spectrum |
| `TannakaCombinatorics` | 47 | Structural Combinatorics of Concrete Symmetric Tensor Star-Categories |
| `TannakaGNS` | 2 | Matrix `⋆`-Subalgebra Trace Positivity and GNS--Gelfand Character Separation |
| `TannakaKrein` | 53 | Compact Tannaka--Krein Spectrum Reconstruction |
| `TannakaReconstruction` | 1 | Concrete Symmetric Tannaka--Krein--Woronowicz Category Reconstruction |
| `TorusUnitary/MarkovWalk` | 82 | Group Random Walks, Coset Markov Averages, and Torus Equidistribution |
| `TorusUnitary/MeanErgodic` | 46 | Multivariable Mean Ergodic Theorem, Bochner Spectral Measures, and Koopman Actions |
| `TorusUnitary/RationalSpectrum` | 80 | Rational Torus Characters and Rational Spectrum of Unitary Z^N-Representations |
| `TorusUnitary/TorusChar` | 74 | Characters of the N-Torus and Unitary Z^N-Representations |
| `Unitarization` | 58 | Hilbert-Space Unitarization of Compact Group Representations and Fuglede–Putnam Rigidity |
| `UnitaryCommutant/Basic` | 83 | Unitary Representations, Equivariant Commutants, and Generator Recovery |
| `UnitaryCommutant/IsotypicBlocks` | 78 | Isotypic Projectors, Compressed Block Ranks, and Irreducibility Criteria |
| `UnitaryMatrixCoefficients` | 46 | The Unitary Representative Hopf $*$-Algebra and Peter–Weyl Uniform Density |
| `UnitaryRepCategory` | 52 | Symmetric Monoidal Dagger Category of Finite-Dimensional Unitary Representations |
| `ZonalSpherical` | 28 | Zonal Spherical Functions and Gelfand Spherical Classification |

### Assiamoua Bochner–Fourier Transform and Assiamoua–Fourier Spaces

`PaperLib.RepresentationTheory.Compact.BochnerFourier.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/BochnerFourier/Defs.lean) · 98 public theorems · 12 definitions · 1,489 lines

Definitions and foundational algebraic, analytic, and Hilbert/Banach properties of the Assiamoua vector-valued Bochner–Fourier transform and Assiamoua–Fourier block/direct-sum spaces over compact topological groups.

**Main declarations**

- `PaperLib.BochnerFourier.irrepMatrixCoeff`: canonical continuous matrix coefficient `x ↦ ⟪m.basis j, m.rep x (m.basis i)⟫_ℂ` of an `IrrepModel ℂ G`, with uniform norm bound, multiplication/inversion laws, and Schur orthogonality (`PaperLib.BochnerFourier.integral_irrepMatrixCoeff_mul_conj`).
- `PaperLib.BochnerFourier.assiamouaFourierFun`: the Assiamoua Bochner–Fourier integral `ξ η ↦ ∫ x, ⟪η, (m.rep x).adjoint ξ⟫_ℂ • f x ∂haarProb G`, with entry formula, sesquilinearity, `L¹` bound, right/left translation covariance (`PaperLib.BochnerFourier.assiamouaFourierFun_rightRegularLp`), Schur vanishing of constant functions on nontrivial irreps (`PaperLib.BochnerFourier.assiamouaFourierFun_const_of_not_isTrivial`), and scalar bridge `PaperLib.BochnerFourier.assiamouaFourierFun_complex_eq_inner_fourierOp`.
- `PaperLib.BochnerFourier.AssiamouaBlock`: sesquilinear block space on `EuclideanSpace ℂ (Fin m.dim)` equipped with the operator norm for `p = ∞`, the weighted `L^p` matrix-entry norm for `1 ≤ p < ∞`, completeness when `[CompleteSpace H]`, and `InnerProductSpace ℂ` at `p = 2` when `[InnerProductSpace ℂ H]`, with `AssiamouaBlock.norm_rpow_eq`, `AssiamouaBlock.norm_top_eq`, `AssiamouaBlock.inner_eq`, `AssiamouaBlock.norm_apply_le`, and `AssiamouaBlock.norm_entry_le`.
- `PaperLib.BochnerFourier.AssiamouaSpace`, `PaperLib.BochnerFourier.assiamouaFourierBlock`, `PaperLib.BochnerFourier.assiamouaFourierLpBlock`: the `ℓᵖ` Assiamoua–Fourier space and block constructors for integrable and `Lp` functions.
- `PaperLib.BochnerFourier.AssiamouaSpace.restrictFinset`, `PaperLib.BochnerFourier.AssiamouaSpace.restrictComplFinset`, `PaperLib.BochnerFourier.AssiamouaSpace.norm_rpow_eq_tsum`, `PaperLib.BochnerFourier.AssiamouaSpace.norm_top_eq_iSup`, `PaperLib.BochnerFourier.AssiamouaSpace.tendsto_restrictFinset`, `PaperLib.BochnerFourier.AssiamouaSpace.toAssiamouaTwo`: finite-support truncations, norm formulas, directed convergence for `1 ≤ p < ∞`, and the contractive embedding into `AssiamouaSpace models H 2` for `1 ≤ p ≤ 2`.

**Literature-linked results**

- *theorem, exact match* — Defines irrep matrix coefficients, the vector-valued Bochner-Fourier transform on compact groups, and the l^p Assiamoua-Fourier block and direct-sum spaces. (7 declarations; Mensah 2024; Folland 2015)
- *theorem, exact match* — Proves Schur orthogonality of matrix coefficients, regular-action equivariance, norm formulas, Hilbert inner-product structure at p = 2, and finite-truncation convergence in Assiamoua spaces. (11 declarations; Mensah 2024; Serre 1977)

**Sources**: [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Hewitt & Ross 1979](https://doi.org/10.1007/978-1-4419-8638-2), *Abstract Harmonic Analysis*; [Mensah 2024](https://doi.org/10.31392/mfat-npu26_3-4.2024.07), *Vector Fourier analysis on compact groups and Assiamoua spaces*


### Noncommutative Bochner–Godement Duality and Uniform Reconstruction

`PaperLib.RepresentationTheory.Compact.BochnerGodement.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/BochnerGodement/Duality.lean) · 11 public theorems · 0 definitions · 490 lines

Forward GNS positivity, approximate-identity trace bounds, the noncommutative Bochner–Godement theorem (`List.TFAE` and `↔` forms), uniform Fourier reconstruction in `C(G, ℂ)`, and identity trace evaluation formulas on compact topological groups.

**Main declarations**

- `TauCeti.isPositive_integral_smul_adjoint_of_isPositiveType`: forward GNS positivity (`(a) ⇒ (b)` of Bochner–Godement).
- `TauCeti.isBochnerPositiveFamily_fourierOp_of_forall_isPositive`: approximate-identity trace bound (`(b) ⇒ (c)` of Bochner–Godement).
- `TauCeti.bochnerSynthesis_fourierOp_eq_of_isBochnerPositiveFamily`, `TauCeti.isPositiveType_tfae`, `TauCeti.isPositiveType_iff_isPositive_integral`, `TauCeti.isPositiveType_iff_isPositive_integral_euclidean`, `TauCeti.isPositiveType_iff_isBochnerPositiveFamily`: noncommutative Bochner–Godement duality.
- `TauCeti.hasSum_bochnerTerm_fourierOp`, `TauCeti.bochnerSynthesis_fourierOp_eq`, `TauCeti.apply_one_eq_tsum_trace_fourierOp`, `TauCeti.re_apply_one_eq_tsum_re_trace_fourierOp`: uniform Fourier reconstruction in `C(G, ℂ)` and identity-evaluation trace formulas.

**Sources**: [Godement 1948](https://doi.org/10.2307/1990636), *Les fonctions de type positif et la théorie des groupes*; [Hewitt & Ross 1979](https://doi.org/10.1007/978-1-4419-8638-2), *Abstract Harmonic Analysis*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### Central Bochner–Weyl Character Duality, Commutativity Rigidity, and Pontryagin Bridge

`PaperLib.RepresentationTheory.Compact.BochnerGodement.Pontryagin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/BochnerGodement/Pontryagin.lean) · 26 public theorems · 4 definitions · 617 lines

The central Bochner–Weyl character theorem with `AddCircle` positive and negative witnesses, commutativity dual rigidity on compact Hausdorff groups, and the canonical Pontryagin-dual bridge `PontryaginDual G ≃ IrrepClass ℂ G` on compact commutative topological groups.

**Main declarations**

- `TauCeti.characterFourierCoeff`, `TauCeti.characterFourierCoeff_def`, `TauCeti.characterFourierCoeff_zero`, `TauCeti.characterFourierCoeff_smul`, `TauCeti.fourierOp_eq_smul_id_of_isClassFunction`, `TauCeti.isPositiveType_iff_characterFourierCoeff_of_isClassFunction`, `TauCeti.summable_dim_mul_re_characterFourierCoeff`, `TauCeti.tsum_dim_mul_re_characterFourierCoeff`, `TauCeti.hasSum_characterFourierCoeff_smul_character`: central Bochner–Weyl character theorem and uniform character expansion.
- `TauCeti.isPositiveType_fourier_one_addCircle`, `TauCeti.not_isPositiveType_neg_fourier_zero_addCircle`, `TauCeti.not_isPositiveType_fourier_one_sub_two_fourier_zero_addCircle`: `[Nontrivial]` `AddCircle` positive and negative witnesses.
- `TauCeti.comm_tfae_of_compact_t2`, `TauCeti.mul_comm_iff_forall_irrepModel_dim_eq_one`, `TauCeti.mul_comm_iff_forall_isClassFunction`, `TauCeti.mul_comm_iff_classFunctionSubmodule_eq_top`, `TauCeti.mul_comm_iff_continuousConv_comm`: commutativity dual rigidity on compact Hausdorff groups.
- `TauCeti.irrepModelOfPontryaginDual`, `TauCeti.pontryaginDualOfIrrepModel`, `TauCeti.isIrrepSkeleton_irrepModelOfPontryaginDual`, `TauCeti.pontryaginDualEquivIrrepClass`: the compact abelian Pontryagin bridge `PontryaginDual G ≃ IrrepClass ℂ G`.

**Sources**: [Hewitt & Ross 1979](https://doi.org/10.1007/978-1-4419-8638-2), *Abstract Harmonic Analysis*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Hofmann & Morris 2006](https://doi.org/10.1515/9783110199772), *The Structure of Compact Groups*


### Operator-Valued Fourier Convolution, Involution, and Bochner Synthesis

`PaperLib.RepresentationTheory.Compact.BochnerGodement.Synthesis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/BochnerGodement/Synthesis.lean) · 18 public theorems · 4 definitions · 433 lines

Flags: 1 formalization caveat

Operator-valued Fourier anti-multiplicativity on `TauCeti.continuousConv`, adjoint compatibility with `TauCeti.convInvolution`, Bochner trace-summable positive operator families, single-block Fourier synthesis and inversion, and uniform noncommutative Bochner synthesis in `C(G, ℂ)`.

**Main declarations**

- `TauCeti.IrrepModel.fourierOp_continuousConv`, `TauCeti.IrrepModel.fourierOp_convInvolution`: operator-valued Fourier anti-multiplicativity on `TauCeti.continuousConv` and adjoint preservation on `TauCeti.convInvolution`.
- `TauCeti.IsBochnerPositiveFamily`, `TauCeti.isBochnerPositiveFamily_iff`, `TauCeti.isBochnerPositiveFamily_zero`, `TauCeti.IsBochnerPositiveFamily.add`, `TauCeti.isBochnerPositiveFamily_single_id_addCircle`, `TauCeti.not_isBochnerPositiveFamily_neg_id_addCircle`, `TauCeti.not_isBochnerPositiveFamily_const_id_addCircle`: Bochner trace-summable positive operator families over irreducible unitary models and `AddCircle` witnesses.
- `TauCeti.bochnerTerm`, `TauCeti.bochnerTerm_apply`, `TauCeti.fourierOp_bochnerTerm`, `TauCeti.fourierOp_bochnerTerm_self`, `TauCeti.fourierOp_bochnerTerm_of_ne`: single-block Fourier synthesis and Schur inversion.
- `TauCeti.bochnerSynthesis`, `TauCeti.bochnerSynthesis_def`, `TauCeti.summable_bochnerTerm`, `TauCeti.hasSum_bochnerTerm`, `TauCeti.bochnerSynthesis_apply`, `TauCeti.isPositiveType_bochnerSynthesis`, `TauCeti.fourierOp_bochnerSynthesis`: uniform noncommutative Bochner synthesis in `C(G, ℂ)`, positivity, and Fourier inversion.

**Sources**: [Hewitt & Ross 1979](https://doi.org/10.1007/978-1-4419-8638-2), *Abstract Harmonic Analysis*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Godement 1948](https://doi.org/10.2307/1990636), *Les fonctions de type positif et la théorie des groupes*


### Compact Burnside–Brauer–Rieffel Embedding and Projective Unitary Dual Embedding

`PaperLib.RepresentationTheory.Compact.BurnsideBrauer.Embedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/BurnsideBrauer/Embedding.lean) · 14 public theorems · 1 definitions · 416 lines

Uniform density of `ContRepresentation.mixedTensorPowStarSubalgebra` in `C(G, ℂ)` for faithful representations, the Compact Burnside–Brauer–Rieffel tensor generation theorem and its real-character refinement with `AddCircle` sharpness witnesses, and the canonical projective unitary dual embedding and countable-dual metrizability equivalence for compact Hausdorff groups.

**Main declarations**

- `ContRepresentation.separatesPoints_mixedTensorPowStarSubalgebra`, `ContRepresentation.mixedTensorPowStarSubalgebra_topologicalClosure_eq_top`, `ContRepresentation.dense_mixedTensorPowSubmodule`: point separation and uniform density of the Burnside–Brauer–Rieffel `⋆`-subalgebra.
- `ContRepresentation.exists_injective_contIntertwiningMap_mixedTensorPow`, `ContRepresentation.exists_injective_contIntertwiningMap_tensorPow_of_im_character_eq_zero`: compact Burnside–Brauer–Rieffel tensor generation and real-character refinement.
- `ContRepresentation.exists_injective_contIntertwiningMap_fourierRep_mixedTensorPow`, `ContRepresentation.contIntertwiningMap_fourierRep_neg_one_tensorPow_eq_zero`: `AddCircle` mixed- vs. pure-tensor sharpness witnesses.
- `TauCeti.irrepDualEval`, `TauCeti.irrepDualEval_def`, `TauCeti.irrepDualEval_apply`, `TauCeti.continuous_irrepDualEval`, `TauCeti.irrepDualEval_injective`, `TauCeti.isClosedEmbedding_irrepDualEval`, `TauCeti.secondCountableTopology_iff_countable_irrepClass`, `TauCeti.metrizableSpace_iff_countable_irrepClass`: canonical projective unitary dual embedding and countable-dual second-countability / metrizability equivalences.

**Sources**: [Hofmann & Morris 2006](https://doi.org/10.1515/9783110199772), *The Structure of Compact Groups*; [Hewitt & Ross 1979](https://doi.org/10.1007/978-1-4419-8638-2), *Abstract Harmonic Analysis*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Rieffel 1967](https://doi.org/10.1016/0021-8693(67)90018-x), *Burnside's theorem for representations of Hopf algebras*; [Simon 1995](https://doi.org/10.1090/gsm/010), *Representations of Finite and Compact Groups*


### Tensor/Conjugate Character Identities and Clebsch–Gordan Fusion Calculus

`PaperLib.RepresentationTheory.Compact.BurnsideBrauer.Fusion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/BurnsideBrauer/Fusion.lean) · 15 public theorems · 1 definitions · 384 lines

Character identities for tensor products, basis conjugates, and topological equivalences of continuous representations, together with the Clebsch–Gordan fusion multiplicity algebra `TauCeti.fusionMultiplicity` on a skeleton of the unitary dual of a compact topological group.

**Main declarations**

- `ContRepresentation.toRepresentation_tprod`, `ContRepresentation.character_tprod`, `ContRepresentation.character_conjugate`, `ContRepresentation.character_congr`: character identities under tensor products, basis conjugation, and continuous linear equivalence.
- `TauCeti.fusionMultiplicity`, `TauCeti.fusionMultiplicity_def`, `TauCeti.fusionMultiplicity_comm`, `TauCeti.fusionMultiplicity_eq_integral_character`, `TauCeti.fusionMultiplicity_eq_inner_characterLp`: Clebsch–Gordan fusion multiplicities, symmetry, and Haar character-integral / `L²(G)` inner-product formulas.
- `TauCeti.IsIrrepSkeleton.finite_support_fusionMultiplicity`, `TauCeti.IsIrrepSkeleton.summable_fusionMultiplicity_mul`, `TauCeti.IsIrrepSkeleton.summable_fusionMultiplicity_mul_dim`, `TauCeti.IsIrrepSkeleton.character_mul_eq_tsum_fusionMultiplicity`, `TauCeti.IsIrrepSkeleton.tsum_fusionMultiplicity_mul_dim`, `TauCeti.IsIrrepSkeleton.tsum_sq_fusionMultiplicity`, `TauCeti.IsIrrepSkeleton.tsum_fusionMultiplicity_assoc`: finite support, pointwise character product expansion, dimension identity, Parseval identity, and fusion associativity.

**Sources**: [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Simon 1995](https://doi.org/10.1090/gsm/010), *Representations of Finite and Compact Groups*; [Hewitt & Ross 1979](https://doi.org/10.1007/978-1-4419-8638-2), *Abstract Harmonic Analysis*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*


### Inductive Hilbert Tensor Powers and the Mixed Tensor Power `⋆`-Subalgebra

`PaperLib.RepresentationTheory.Compact.BurnsideBrauer.TensorPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/BurnsideBrauer/TensorPower.lean) · 24 public theorems · 10 definitions · 518 lines

Inductive Hilbert tensor powers `π^{\otimes n}` (`ContRepresentation.tensorPow`), mixed tensor powers `π^{\otimes (p, q)}` (`ContRepresentation.mixedTensorPow`), their continuity, unitarity, matrix coefficients, and characters, and the `⋆`-subalgebra `ContRepresentation.mixedTensorPowStarSubalgebra` of `C(G, 𝕜)` generated by their matrix coefficients.

**Main declarations**

- `ContRepresentation.TensorPowSpace`, `ContRepresentation.tensorPowSpace`, `ContRepresentation.TensorPow`, `ContRepresentation.instFiniteDimensionalTensorPow`, `ContRepresentation.finrank_tensorPow`: inductive Hilbert tensor power spaces and dimensions.
- `ContRepresentation.tensorPow`, `ContRepresentation.tensorPow_zero`, `ContRepresentation.tensorPow_succ`, `ContRepresentation.IsUnitary.tensorPow`, `ContRepresentation.continuous_tensorPow`, `ContRepresentation.matrixCoeff_tensorPow_zero`, `ContRepresentation.matrixCoeff_tensorPow_succ_tmul`, `ContRepresentation.character_tensorPow`: pure Hilbert tensor powers of continuous representations.
- `ContRepresentation.mixedTensorPow`, `ContRepresentation.mixedTensorPow_def`, `ContRepresentation.mixedTensorPow_apply`, `ContRepresentation.continuous_mixedTensorPow`, `ContRepresentation.isUnitary_mixedTensorPow`, `ContRepresentation.matrixCoeff_mixedTensorPow_tmul`, `ContRepresentation.character_mixedTensorPow`, `ContRepresentation.character_mixedTensorPow_apply`: mixed `(p, q)`-tensor powers.
- `ContRepresentation.mixedTensorPowCoeffs`, `ContRepresentation.mem_mixedTensorPowCoeffs_iff`, `ContRepresentation.mixedTensorPowSubmodule`, `ContRepresentation.mixedTensorPowSubmodule_def`, `ContRepresentation.matrixCoeff_mixedTensorPow_mem`, `ContRepresentation.one_mem_mixedTensorPowSubmodule`, `ContRepresentation.matrixCoeff_mem_mixedTensorPowSubmodule`, `ContRepresentation.matrixCoeff_conjugate_mem_mixedTensorPowSubmodule`, `ContRepresentation.mul_mem_mixedTensorPowSubmodule`, `ContRepresentation.star_mem_mixedTensorPowSubmodule`, `ContRepresentation.mixedTensorPowStarSubalgebra`, `ContRepresentation.mem_mixedTensorPowStarSubalgebra_iff`: the Burnside–Brauer–Rieffel matrix-coefficient `⋆`-subalgebra of `C(G, 𝕜)`.

**Sources**: [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Hewitt & Ross 1979](https://doi.org/10.1007/978-1-4419-8638-2), *Abstract Harmonic Analysis*; [Simon 1995](https://doi.org/10.1090/gsm/010), *Representations of Finite and Compact Groups*


### Uniform Character Expansion and Finite-Product Sum-Integral Exchange on Compact Groups

`PaperLib.RepresentationTheory.Compact.CharacterExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/CharacterExpansion.lean) · 27 public theorems · 3 definitions · 1,019 lines

Absolute-summability criteria for Fourier character expansions of continuous class functions on compact Hausdorff groups, uniform and pointwise Peter--Weyl character reconstruction, and finite-product character expansions with sum-integral exchange on product spaces `E → G`.

**Main definitions**

- `CompactGroupFourier.HasAbsSummableCharacterExpansion`: predicate on `f : C(G, ℂ)` asserting that `f` is a class function whose dimension-weighted character Fourier coefficients `d_i * ‖c_i(f)‖` are summable.

**Main results**

- `CompactGroupFourier.character_one_eq_dim`, `CompactGroupFourier.norm_character_le_dim`, `CompactGroupFourier.norm_character_continuousMap_le_dim`, `CompactGroupFourier.integral_character_mul_conj`, `CompactGroupFourier.characterFourierCoeff_character`: dimension bounds and Schur orthonormality for irreducible characters.
- `CompactGroupFourier.hasAbsSummableCharacterExpansion_of_isPositiveType`, `CompactGroupFourier.hasAbsSummableCharacterExpansion_character`, `CompactGroupFourier.hasAbsSummableCharacterExpansion_const`, `CompactGroupFourier.hasAbsSummableCharacterExpansion_zero`, `CompactGroupFourier.hasAbsSummableCharacterExpansion_add`, `CompactGroupFourier.hasAbsSummableCharacterExpansion_neg`, `CompactGroupFourier.hasAbsSummableCharacterExpansion_sub`, `CompactGroupFourier.hasAbsSummableCharacterExpansion_smul`, `CompactGroupFourier.HasAbsSummableCharacterExpansion.summable_coeff`: closure properties and unweighted coefficient summability.
- `CompactGroupFourier.HasAbsSummableCharacterExpansion.hasSum_continuousMap`, `CompactGroupFourier.HasAbsSummableCharacterExpansion.hasSum_apply`, `CompactGroupFourier.HasAbsSummableCharacterExpansion.tsum_apply`: uniform and pointwise Peter--Weyl character expansion.
- `CompactGroupFourier.summable_prod_characterFourierCoeff`, `CompactGroupFourier.tsum_prod_characterFourierCoeff`, `CompactGroupFourier.summable_prod_dim_mul_norm_characterFourierCoeff`, `CompactGroupFourier.hasSum_prod_apply`, `CompactGroupFourier.summable_prod_characterFourierCoeff_mul_integral`, `CompactGroupFourier.integral_mul_prod_eq_tsum_characterFourierCoeff`: finite-product character expansion and sum-integral interchange on `E → G`.
- `CompactGroupFourier.hasAbsSummableCharacterExpansion_fourier_one_addCircle`, `CompactGroupFourier.not_hasAbsSummableCharacterExpansion_permDirac_swap01`: non-vacuity and sharpness witnesses on `ℝ / ℤ` and `Equiv.Perm (Fin 3)`.

**Sources**: [Hewitt & Ross 1979](https://doi.org/10.1007/978-1-4419-8638-2), *Abstract Harmonic Analysis*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Peter & Weyl 1927](https://doi.org/10.1007/bf01447892), *Die Vollständigkeit der primitiven Darstellungen einer geschlossenen kontinuierlichen Gruppe*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*


### Central Reynolds Averaging, Continuous Convolution, and Uniform Character Completeness

`PaperLib.RepresentationTheory.Compact.ClassFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/ClassFunction.lean) · 89 public theorems · 11 definitions · 1,064 lines

Continuous class functions, central Reynolds averaging, the continuous convolution Banach $*$-algebra and its center, matrix-coefficient and character convolution orthogonality, uniform character completeness, conjugacy separation, and abelian/non-abelian witnesses on compact groups.

**Main declarations**

- `TauCeti.IsClassFunction`, `TauCeti.classFunctionSubmodule`, `TauCeti.classFunctionStarSubalgebra`, `TauCeti.conjAverage`, `TauCeti.conjAverage_eq_self_iff`, `TauCeti.toLp_conjAverage_eq_starProjection`.
- `TauCeti.continuousConv`, `TauCeti.continuousConv_assoc`, `TauCeti.convInvolution`, `TauCeti.convInvolution_continuousConv`, `TauCeti.forall_continuousConv_comm_iff_isClassFunction`.
- `ContRepresentation.continuousConv_matrixCoeff_of_isEmpty_equiv`, `ContRepresentation.continuousConv_matrixCoeff_self`, `ContRepresentation.conjAverage_matrixCoeff`, `ContRepresentation.continuousConv_character_self`.
- `TauCeti.characterSpan`, `TauCeti.IsIrrepSkeleton.exists_mem_span_character_norm_sub_lt`, `TauCeti.IsIrrepSkeleton.exists_conj_eq_iff_forall_character_eq`, `TauCeti.IsIrrepSkeleton.isConj_iff_forall_character_eq`.
- `TauCeti.permDirac`, `TauCeti.not_isClassFunction_permDirac_swap01`, `TauCeti.continuousConv_permDirac_swap01_swap12_ne`, `TauCeti.isClassFunction_fourier_one`, `TauCeti.fourier_one_ne_const`, `TauCeti.continuousConv_comm_addCircle_one`.

**Sources**: [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Hewitt & Ross 1979](https://doi.org/10.1007/978-1-4419-8638-2), *Abstract Harmonic Analysis*; [Peter & Weyl 1927](https://doi.org/10.1007/bf01447892), *Die Vollständigkeit der primitiven Darstellungen einer geschlossenen kontinuierlichen Gruppe*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*


### Commutator Character Integrals on Compact Groups

`PaperLib.RepresentationTheory.Compact.CommutatorIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/CommutatorIntegral.lean) · 17 public theorems · 1 definitions · 627 lines

This module establishes conjugate character integrals, integral character convolution orthogonality, single-commutator Haar integrals, and iterated genus-$g$ commutator character integrals on compact topological groups over algebraically closed `RCLike` scalar fields, together with positive circle-character evaluations and reducible counterexamples demonstrating that irreducibility is essential, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `ContRepresentation.diagFourierRep`: the reducible 2D continuous unitary representation `1 ⊕ fourier 1` of `Multiplicative (AddCircle (1 : ℝ))` on `EuclideanSpace ℂ (Fin 2)`.

**Main results**

- `ContRepresentation.integral_character_mul_conj`: for irreducible unitary `π`, `∫ g, χ_π(x * g * y * g⁻¹) ∂haarProb G = (finrank 𝕜 V)⁻¹ * χ_π(x) * χ_π(y)`.
- `ContRepresentation.integral_character_mul_inv_mul_self`, `ContRepresentation.integral_character_mul_inv_mul_of_isEmpty_equiv`, `ContRepresentation.integral_character_mul_inv_mul`: integral character convolution formulas.
- `ContRepresentation.integral_character_mul_commutator`, `ContRepresentation.integral_character_mul_commutator_prod`: iterated and product-measure single-commutator character integrals equaling `((finrank 𝕜 V) ^ 2)⁻¹ * χ_π(x)`.
- `ContRepresentation.integral_character_mul_finProd_commutator`: iterated genus-`g` commutator character integral against `Measure.pi (fun _ : Fin g ↦ (haarProb G).prod (haarProb G))` equaling `((finrank 𝕜 V) ^ (2 * g))⁻¹ * χ_π(x)`.
- `ContRepresentation.integral_character_mul_commutator_fourier_one`, `ContRepresentation.integral_character_mul_finProd_commutator_fourier_one`: positive `[Nontrivial]` circle-character evaluations.
- `ContRepresentation.not_isIrreducible_trivial_two_addCircle`, `ContRepresentation.integral_character_mul_commutator_trivial_two_ne`, `ContRepresentation.continuous_diagFourierRep`, `ContRepresentation.isUnitary_diagFourierRep`, `ContRepresentation.character_diagFourierRep`, `ContRepresentation.not_isIrreducible_diagFourierRep`, `ContRepresentation.integral_character_mul_conj_diagFourierRep_ne`: reducible `[Nontrivial]` counterexamples showing irreducibility is essential.

**Sources**: [Witten 1991](https://doi.org/10.1007/bf02100009), *On quantum gauge theories in two dimensions*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Simon 1995](https://doi.org/10.1090/gsm/010), *Representations of Finite and Compact Groups*


### Concrete Symmetric Tensor Star-Categories and Woronowicz--Malacarne Tannakian Duality

`PaperLib.RepresentationTheory.Compact.ConcreteTannakaDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/ConcreteTannakaDuality.lean) · 46 public theorems · 17 definitions · 1,395 lines

Concrete matrix-level foundations of Tannaka--Krein--Woronowicz duality for closed subgroups of the unitary group `Matrix.unitaryGroup (Fin N) ℂ`:

1. **Signed matrix tensor powers and rectangular tensor products**:
- `Matrix.polarityApply` acts on `ℂ` as the identity on `false` (fundamental factor) and `star` on `true` (conjugate factor).
- `Matrix.signedTensorPower` builds the mixed tensor power `U^{⊗ w}` indexed by `w : List Bool` on multi-indices `Fin w.length → Fin N`, preserving `1`, matrix multiplication, conjugate transpose, and membership in `Matrix.unitaryGroup`.
- `Matrix.signedTensorHom` forms the horizontal Kronecker product of rectangular matrices along list concatenation `w₁ ++ w₂`, compatible with matrix multiplication, conjugate transpose, `signedTensorPower`, and two-row partition matrices `PaperLib.Finpartition.TwoRow.partitionMatrix`.
2. **Concrete symmetric tensor `⋆`-categories and the Tannakian Galois connection**:
- `Matrix.dualityCapMatrix` (`R : 1 → ∑_a e_a ⊗ e_a`) and `Matrix.braidFlipMatrix` (`Σ : a ⊗ b ↦ b ⊗ a`), together with `Matrix.IsConcreteSymmetricTensorStarCategory`.
- `Matrix.tannakaCategory` (`G ↦ C_G`) and `Matrix.tannakaGroup` (`C ↦ G_C`), their antitonicity, closedness of `tannakaGroup C` in `U_N`, concrete tensor-category axioms for `tannakaCategory G`, and topological join formula `tannakaCategory ((G ⊔ H).topologicalClosure) = tannakaCategory G ⊓ tannakaCategory H`.
3. **Compact group reconstruction under standard Lean axioms (`G_{C_G} = G`)**:
- `Matrix.tannakaGroup_tannakaCategory_eq_of_isClosed`: proved unconditionally from Urysohn's lemma, the complex Stone--Weierstrass theorem on `U_N`, and normalized Haar averaging `TauCeti.haarAverage` on compact subgroups `G ≤ U_N`.
- `Matrix.tannakaCategory_tannakaGroup_top`: unconditional category reconstruction for the maximal category `⊤`.
4. **Woronowicz--Malacarne category reconstruction theorem (`C_{G_C} = C`)**:
- `Matrix.woronowicz_malacarne_concrete_tannaka_duality`: for any concrete symmetric tensor `⋆`-category `C` over `ℂ^N`, `tannakaCategory (tannakaGroup C) k l = C k l` (Woronowicz 1988, *Invent. Math.* 93, Thm. 1.3; Malacarne 2018, *Math. Scand.* 122, Thm. 4.2), proved unconditionally under standard Lean axioms via `PaperLib.RepresentationTheory.Compact.concreteTannakaReconstruction`, together with consequences for concrete tensor-category generation and subgroup intersections.

**Main declarations**

- `Matrix.polarityApply`, `Matrix.signedTensorPower`, `Matrix.signedTensorHom`, `Matrix.dualityCapMatrix`, `Matrix.braidFlipMatrix`: mixed tensor powers, horizontal tensor products of intertwiners, and duality/symmetry generators.
- `Matrix.ConcreteTensorCategory`, `Matrix.IsConcreteSymmetricTensorStarCategory`, `Matrix.concreteTensorCategoryClosure`, `Matrix.tannakaCategory`, `Matrix.tannakaGroup`: concrete symmetric tensor `⋆`-categories and Tannakian correspondences.
- `Matrix.isConcreteSymmetricTensorStarCategory_tannakaCategory`, `Matrix.isClosed_tannakaGroup`, `Matrix.tannakaCategory_topologicalClosure_sup`, `Matrix.tannakaGroup_tannakaCategory_eq_of_isClosed`, `Matrix.tannakaCategory_tannakaGroup_top`: Tannakian adjunction and compact group reconstruction under standard Lean axioms.
- `Matrix.woronowicz_malacarne_concrete_tannaka_duality`, `Matrix.tannakaCategory_tannakaGroup_eq`, `Matrix.tannakaCategory_inf_eq_closure`: Woronowicz--Malacarne category reconstruction and intersection duality.

**Sources**: [Woronowicz 1988](https://doi.org/10.1007/bf01393687), *Tannaka-Krein duality for compact matrix pseudogroups. Twisted SU(N) groups*; [Malacarne 2018](https://doi.org/10.7146/math.scand.a-97320), *Woronowicz Tannaka-Krein duality and free orthogonal quantum groups*; [Woronowicz 1987](https://doi.org/10.1007/bf01219077), *Compact matrix pseudogroups*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*


### Gelfand–Kazhdan Involution Criterion, Cartan Double-Coset Symmetry, and Godement $n$-Commutativity

`PaperLib.RepresentationTheory.Compact.GelfandKazhdan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/GelfandKazhdan.lean) · 65 public theorems · 5 definitions · 1,036 lines

This module establishes the Gelfand–Kazhdan involution commutativity criterion for group convolution algebras on unimodular locally compact and compact topological groups, proves Cartan's real singular-value and transpose double-coset symmetry for $(\mathrm{GL}_n(\mathbb{R}), \mathrm{O}(n))$, and develops $n$-commutativity (`TauCeti.IsNCommutative`) together with the Amitsur–Levitzki $2 \times 2$ theorem, staircase matrix lower bounds, and the finite-dimensional Godement multiplicity bound via Burnside's density theorem.

**Main declarations**

- **Abstract Gelfand–Kazhdan trick**: `TauCeti.mul_comm_of_antiInv`, `TauCeti.mul_comm_of_hom_eq_antiHom`, `TauCeti.IsConjInvariant`, `TauCeti.involutiveHomeomorph`.
- **Unimodular Haar invariance & Haar convolution criteria**: `MeasureTheory.IsUnimodularGroup.isMulRightInvariant_of_regular`, `MeasureTheory.IsUnimodularGroup.isInvInvariant_of_regular`, `MeasureTheory.Measure.measurePreserving_of_aut_finiteOrder`, `MeasureTheory.IsUnimodularGroup.measurePreserving_of_antiAut_finiteOrder`, `MeasureTheory.IsUnimodularGroup.measurePreserving_of_antiInv`, `TauCeti.IsBiInvariant.haarConv`, `TauCeti.IsConjInvariant.haarConv`, `TauCeti.haarConv_comp_aut`, `TauCeti.haarConv_comp_antiAut`, `TauCeti.haarConv_comp_antiInv`, `TauCeti.haarConv_comm_of_biInvariant_antiInv`, `TauCeti.haarConv_comm_of_biInvariant_antiInv_of_isUnimodularGroup`, `TauCeti.haarConv_comm_of_conjInvariant_aut_antiAut`.
- **Compact-group Gelfand–Kazhdan criterion**: `TauCeti.measurePreserving_haarProb_of_antiInv`, `TauCeti.continuousConv_comp_antiInv`, `TauCeti.continuousConv_comm_of_antiInv`, `TauCeti.isCompactGelfandPair_of_antiInv`, `TauCeti.finrank_invariants_le_one_of_antiInv`.
- **Matrix transpose anti-involution & Cartan $K A K$ symmetry**: `TauCeti.glTranspose`, `TauCeti.orthogonalGLSubgroup`, `TauCeti.glTranspose_mem_orthogonalGLSubgroup_iff`, `TauCeti.exists_orthogonal_svd_real`, `TauCeti.exists_orthogonal_transpose_eq_mul_mul`, `TauCeti.exists_orthogonalGLSubgroup_glTranspose_eq_mul_mul`, `TauCeti.exists_orthogonal_transpose_eq_mul_mul_fin_two`.
- **$n$-commutativity & finite-dimensional Godement bound**: `TauCeti.IsNCommutative`, `TauCeti.isNCommutative_zero_iff`, `TauCeti.isNCommutative_one_iff`, `TauCeti.IsNCommutative.mono`, `TauCeti.IsNCommutative.of_ringHom_surjective`, `TauCeti.IsNCommutative.of_algHom_surjective`, `TauCeti.IsNCommutative.subalgebra`, `TauCeti.IsNCommutative.prod`, `TauCeti.isNCommutative_mulOpposite_iff`, `TauCeti.isNCommutative_two_matrix_fin_two`, `TauCeti.not_isNCommutative_matrix_of_lt`, `TauCeti.not_isNCommutative_end_of_lt_finrank`, `TauCeti.finrank_le_of_isNCommutative_of_isSimple`, `TauCeti.finrank_le_of_compressed_standardIdentity_eq_zero`.
- **Nontrivial witnesses**: `TauCeti.isCompactGelfandPair_diagonal_of_antiInv`, `TauCeti.isCompactGelfandPair_permFinThree_swap01`, `TauCeti.isNCommutative_two_matrix_fin_two_rat`, `TauCeti.not_isNCommutative_two_matrix_fin_three_rat`, `TauCeti.not_isNCommutative_one_matrix_fin_two_rat`, `TauCeti.exists_nontrivial_isNCommutative_and_not`, `TauCeti.godement_finrank_witness_matrix_fin_two_complex`.

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Godement 1952](https://doi.org/10.1090/s0002-9947-1952-0052444-2), *A Theory of Spherical Functions. I*; [Amitsur & Levitzki 1950](https://doi.org/10.1090/s0002-9939-1950-0036751-9), *Minimal Identities for Algebras*; [Helgason 2000](https://doi.org/10.1090/surv/083), *Groups and Geometric Analysis*; [Ceccherini-Silberstein, Scarabotti & Tolli 2008](https://doi.org/10.1017/cbo9780511619823), *Harmonic Analysis on Finite Groups*


### Compact Gelfand Pairs, Bi-Invariant Algebras, and Multiplicity-Free Criterion

`PaperLib.RepresentationTheory.Compact.GelfandPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/GelfandPair.lean) · 63 public theorems · 13 definitions · 916 lines

Bi-invariant continuous functions, bi-invariant subgroup projection, restricted subgroup invariant projectors, bi-invariant Fourier compression and `bochnerTerm` bi-invariance, Gelfand's multiplicity-free criterion, and diagonal/non-abelian compact Gelfand pair witnesses.

**Main declarations**

- `TauCeti.IsBiInvariant`, `TauCeti.biInvariantSubmodule`, `TauCeti.biInvariantStarSubalgebra`, `TauCeti.biInvariantAverage`, `TauCeti.biInvariantAverage_eq_self_iff`.
- `ContRepresentation.subgroupProjector`, `ContRepresentation.isSelfAdjoint_subgroupProjector`, `ContRepresentation.subgroupProjector_eq_starProjection`, `TauCeti.IrrepModel.fourierOp_eq_subgroupProjector_comp_of_isBiInvariant`, `TauCeti.isBiInvariant_bochnerTerm`, `TauCeti.eq_smul_of_compressed_finrank_le_one`.
- `TauCeti.IsCompactGelfandPair`, `TauCeti.IsIrrepSkeleton.isCompactGelfandPair_iff`, `TauCeti.isCompactGelfandPair_iff_forall_finrank_invariants_le_one`.
- `Subgroup.isClosed_diagonal`, `TauCeti.isCompactGelfandPair_diagonal`, `TauCeti.not_isCompactGelfandPair_bot_of_not_comm`, `TauCeti.isCompactGelfandPair_permFinThree_diagonal`, `TauCeti.not_isCompactGelfandPair_permFinThree_bot`.

**Sources**: [Helgason 2000](https://doi.org/10.1090/surv/083), *Groups and Geometric Analysis*; [Ceccherini-Silberstein, Scarabotti & Tolli 2008](https://doi.org/10.1017/cbo9780511619823), *Harmonic Analysis on Finite Groups*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Godement 1952](https://doi.org/10.1090/s0002-9947-1952-0052444-2), *A Theory of Spherical Functions. I*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### Kunze's Noncommutative Hausdorff–Young Inequality and Its Dual

`PaperLib.RepresentationTheory.Compact.HausdorffYoung.Inequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/HausdorffYoung/Inequality.lean) · 5 public theorems · 0 definitions · 990 lines

Analytic Riesz–Thorin / Hadamard three-lines interpolation over finite-dimensional Schatten ideals and `TauCeti.fourierSynthesis`, establishing Kunze's noncommutative Hausdorff–Young inequality (`1 ≤ p ≤ 2`, `p.HolderConjugate q`) and its dual $L^q(G, \mu_G)$-bound on compact topological groups.

**Main declarations**

- `CompactHarmonic.schattenFamilyENorm_fourierOp_le_eLpNorm`: Kunze's noncommutative Hausdorff–Young inequality `schattenFamilyENorm models q (fun i ↦ (models i).fourierOp f) ≤ eLpNorm f p (haarProb G)` for `1 ≤ p ≤ 2`, `p.HolderConjugate q`, and `f ∈ L¹(haarProb G)`.
- `CompactHarmonic.schattenFamilyENorm_fourierOp_le_of_lp`, `CompactHarmonic.schattenFamilyENorm_irrepClass_fourierOp_le_eLpNorm`: `Lp` and canonical `IrrepClass` specializations of Kunze's Hausdorff–Young inequality.
- `CompactHarmonic.eLpNorm_le_schattenFamilyENorm_fourierOp`, `CompactHarmonic.eLpNorm_le_schattenFamilyENorm_irrepClass_fourierOp`: dual noncommutative Hausdorff–Young inequality `eLpNorm f q (haarProb G) ≤ schattenFamilyENorm models p (fun i ↦ (models i).fourierOp f)` for `1 ≤ p ≤ 2`, `p.HolderConjugate q`, and `f : Lp ℂ q (haarProb G)`.

**Sources**: [Kunze 1958](https://doi.org/10.1090/s0002-9947-1958-0100235-1), *L_p Fourier transforms on locally compact unimodular groups*; [Hewitt & Ross 1979](https://doi.org/10.1007/978-1-4419-8638-2), *Abstract Harmonic Analysis*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### Schatten Norms, Weighted Dual Enorms, and Noncommutative Riemann–Lebesgue

`PaperLib.RepresentationTheory.Compact.HausdorffYoung.Schatten` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/HausdorffYoung/Schatten.lean) · 59 public theorems · 5 definitions · 1,041 lines

Operator-norm bounds, left and right translation covariance, and $L^1$-convolution laws for `TauCeti.IrrepModel.fourierOp`; the noncommutative Riemann–Lebesgue lemma along `Filter.cofinite`; finite-dimensional Schatten $p$-norms `CompactHarmonic.schattenOpNorm` (`1 ≤ p ≤ ∞`) with singular-value rank-one expansions, operator-norm domination, and the von Neumann / Schatten Hölder trace inequality; and Peter–Weyl dimension-weighted $\ell^p(\widehat{G})$-enorms `CompactHarmonic.schattenFamilyENorm` and tail enorms `CompactHarmonic.schattenTailENorm` with Plancherel at $p = 2$.

**Main declarations**

- `TauCeti.IrrepModel.norm_fourierOp_le`, `TauCeti.IrrepModel.enorm_fourierOp_le`, `TauCeti.IrrepModel.norm_fourierOp_lp_le`, `TauCeti.IrrepModel.fourierOpLp`, `TauCeti.IrrepModel.fourierOp_mul_left`, `TauCeti.IrrepModel.fourierOp_inv_mul_left`, `TauCeti.IrrepModel.fourierOp_leftTranslation`, `TauCeti.IrrepModel.fourierOp_mul_right`, `TauCeti.IrrepModel.fourierOp_compMeasurePreserving_mul_right`, `TauCeti.IrrepModel.fourierOp_convolutionL`, `TauCeti.IrrepModel.fourierOp_convolutionL_toL1`, `TauCeti.IrrepModel.fourierOp_convolutionCLM`: operator-norm bounds, translation covariance, and $L^1$-convolution anti-homomorphism identities.
- `CompactHarmonic.exists_finset_norm_fourierOp_lt`, `CompactHarmonic.tendsto_fourierOp_cofinite_zero`, `CompactHarmonic.tendsto_fourierOp_lp_cofinite_zero`, `CompactHarmonic.tendsto_fourierOp_irrepClass_cofinite_zero`: noncommutative Riemann–Lebesgue lemma.
- `CompactHarmonic.schattenOpNorm`, `CompactHarmonic.schattenOpNorm_le_finrank_rpow_mul_norm`, `CompactHarmonic.exists_orthonormal_eq_sum_singularValues_smul_rankOne_clm`, `CompactHarmonic.schattenOpNorm_sum_rankOne_orthonormal`, `CompactHarmonic.norm_trace_adjoint_comp_le_schattenOpNorm_mul`: finite-dimensional Schatten $p$-norms, singular-value rank-one expansion, and von Neumann / Schatten Hölder trace bound.
- `CompactHarmonic.schattenFamilyENorm`, `CompactHarmonic.schattenTailENorm`, `CompactHarmonic.schattenFamilyENorm_add_le`, `CompactHarmonic.schattenFamilyENorm_le_finset_add_tail`, `CompactHarmonic.schattenFamilyENorm_comp_left_le`, `CompactHarmonic.schattenFamilyENorm_comp_right_le`, `CompactHarmonic.schattenTailENorm_comp_left_le`, `CompactHarmonic.schattenFamilyENorm_finset_le_of_norm_le`, `CompactHarmonic.schattenFamilyENorm_lt_top_iff`, `CompactHarmonic.schattenFamilyENorm_lt_ofReal_iff`, `CompactHarmonic.schattenFamilyENorm_two_fourierOp`: dimension-weighted $\ell^p$-enorms, tail enorms, finite-block operator-norm bounds, and Plancherel at $p = 2$.

**Sources**: [Hewitt & Ross 1979](https://doi.org/10.1007/978-1-4419-8638-2), *Abstract Harmonic Analysis*; [Simon 2010](https://doi.org/10.1090/surv/120), *Trace Ideals and Their Applications*; [Kunze 1958](https://doi.org/10.1090/s0002-9947-1958-0100235-1), *L_p Fourier transforms on locally compact unimodular groups*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### Non-Abelian Attainment and Exponent-Sharpness Witnesses for Hausdorff–Young

`PaperLib.RepresentationTheory.Compact.HausdorffYoung.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/HausdorffYoung/Witnesses.lean) · 4 public theorems · 0 definitions · 436 lines

Concrete witnesses demonstrating non-vacuity on genuinely non-abelian compact groups and sharpness of the exponent bound `p ≤ 2` in Kunze's noncommutative Hausdorff–Young inequality:

1. Exact Hausdorff–Young equality for the identity indicator `Set.indicator {1} 1` across the entire conjugate range `1 ≤ p ≤ 2 ≤ q ≤ ∞` on every finite discrete group, specialized to interior exponents `(p, q) = (3/2, 3)` on the non-abelian symmetric group `S_3 = Equiv.Perm (Fin 3)` (which possesses an irreducible representation of dimension `≥ 2`).
2. Strict failure of the Hausdorff–Young inequality at `(p, q) = (4, 4/3)` (`p > 2`) on the circle group `Multiplicative (AddCircle (1 : ℝ))` for `f(x) = 1 + fourier 1 x`, where `‖f‖_{L^4} = 6^{1/4} < 2^{3/4} = ‖f̂‖_{ℓ^{4/3}}`.

**Main declarations**

- `CompactHarmonic.schattenFamilyENorm_fourierOp_indicator_one_eq_eLpNorm`: exact Hausdorff–Young equality for `Set.indicator {1} 1` on any finite discrete group.
- `CompactHarmonic.exists_noncomm_perm_three_hausdorffYoung_eq`: non-abelian interior equality witness on `Equiv.Perm (Fin 3)` at `(p, q) = (3/2, 3)`.
- `CompactHarmonic.eLpNorm_four_lt_schattenFamilyENorm_fourierOp_addCircle`, `CompactHarmonic.exists_gt_two_schattenFamilyENorm_fourierOp_gt_eLpNorm_addCircle`: circle-group sharpness witnesses refuting Hausdorff–Young for `p = 4 > 2`.

**Sources**: [Hewitt & Ross 1979](https://doi.org/10.1007/978-1-4419-8638-2), *Abstract Harmonic Analysis*; [Kunze 1958](https://doi.org/10.1090/s0002-9947-1958-0100235-1), *L_p Fourier transforms on locally compact unimodular groups*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### Peter-Weyl Isotypic Projections and Schur Orthogonality Bridge

`PaperLib.RepresentationTheory.Compact.PeterWeylCharInterop.IsotypicProjectionSchurBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/PeterWeylCharInterop/IsotypicProjectionSchurBridge.lean) · 32 public theorems · 0 definitions · 623 lines

This module bridges the finite-dimensional Schur orthogonality relations, matrix-coefficient orthonormal bases, endomorphism algebra identifications `End(V_π) ≃ₗ[𝕜] M_π`, normalized character convolution operators, orthogonal projections onto isotypic blocks, and Parseval energy decompositions for compact topological groups.

**Main declarations**

- `RepresentationTheory.PeterWeylCharInterop.schurOrthogonality_matrixCoeffs` and `RepresentationTheory.PeterWeylCharInterop.schurOrthogonality_matrixCoeffs_integral`: first Schur orthogonality relations for orthonormal-basis matrix coefficients in `L²(G)` and Haar integral form.
- `RepresentationTheory.PeterWeylCharInterop.schurOrthogonality_matrixCoeffs_distinct`: second Schur orthogonality relation for matrix coefficients of inequivalent irreducible models.
- `RepresentationTheory.PeterWeylCharInterop.norm_sq_matrixCoeffLp_basis`, `RepresentationTheory.PeterWeylCharInterop.inner_peterWeylFamily_eq`, and `RepresentationTheory.PeterWeylCharInterop.integral_star_character_mul_character_eq_ite`: `L²` norm-square and orthogonality identities for matrix coefficients and irreducible characters.
- `RepresentationTheory.PeterWeylCharInterop.isotypicBlock_dim_eq_sq`, `RepresentationTheory.PeterWeylCharInterop.coe_endEquivPeterWeylBlock_basis_end_eq`, `RepresentationTheory.PeterWeylCharInterop.inner_endEquivPeterWeylBlock_basis_end`, and `RepresentationTheory.PeterWeylCharInterop.endEquivPeterWeylBlock_finrank_eq`: dimension formula `dim M_π = (dim π)²` and Hilbert-Schmidt matrix-unit bridge for `End(V_π)`.
- `RepresentationTheory.PeterWeylCharInterop.convolutionCLM_character_self`, `RepresentationTheory.PeterWeylCharInterop.characterConvolution_idempotent`, `RepresentationTheory.PeterWeylCharInterop.characterConvolution_orthogonal`, and `RepresentationTheory.PeterWeylCharInterop.characterConvolution_eq_ite`: convolution idempotency and mutual orthogonality for normalized irreducible characters.
- `RepresentationTheory.PeterWeylCharInterop.isotypicKernel_continuousConv_self`, `RepresentationTheory.PeterWeylCharInterop.isotypicKernel_continuousConv_orthogonal`, `RepresentationTheory.PeterWeylCharInterop.isotypicKernel_continuousConv_eq_ite`, `convolutionOperator_isotypicKernel_eq_peterWeylBlockAveraging`, `RepresentationTheory.PeterWeylCharInterop.peterWeylBlockAveraging_comp_self`, `RepresentationTheory.PeterWeylCharInterop.peterWeylBlockAveraging_comp_orthogonal`, `RepresentationTheory.PeterWeylCharInterop.peterWeylBlockAveraging_comp_eq_ite`, and `RepresentationTheory.PeterWeylCharInterop.convolutionCLM_isotypicKernel_eq_starProjection`: idempotency, orthogonality, and orthogonal-projection identification for isotypic kernels and block averaging operators.
- `RepresentationTheory.PeterWeylCharInterop.hasSum_isotypicProjection`, `RepresentationTheory.PeterWeylCharInterop.hasSum_norm_sq_isotypicProjection`, `RepresentationTheory.PeterWeylCharInterop.summable_norm_sq_isotypicProjection`, `RepresentationTheory.PeterWeylCharInterop.fourierParseval_isotypicBlocks`, `RepresentationTheory.PeterWeylCharInterop.fourierParseval_peterWeylBlockAveraging`, `RepresentationTheory.PeterWeylCharInterop.polarizedParseval_isotypicBlocks`, `RepresentationTheory.PeterWeylCharInterop.norm_sq_isotypicProjection_eq_sum_peterWeylCoeff`, and `RepresentationTheory.PeterWeylCharInterop.tsum_norm_sq_peterWeylCoeff_eq_norm_sq`: Parseval energy, vector, and polarized decompositions across isotypic blocks.
- `RepresentationTheory.PeterWeylCharInterop.exists_irrepModel_fourier_witness` and `RepresentationTheory.PeterWeylCharInterop.exists_peterWeylBlockAveraging_nontrivial`: non-vacuity witnesses on the circle group.

**Sources**: [Peter & Weyl 1927](https://doi.org/10.1007/bf01447892), *Die Vollständigkeit der primitiven Darstellungen einer geschlossenen kontinuierlichen Gruppe*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Hewitt & Ross 1979](https://doi.org/10.1007/978-1-4419-8638-2), *Abstract Harmonic Analysis*


### Unitary Monoidal Automorphisms of the Fiber Functor and the Tannaka--Krein $*$-Spectrum

`PaperLib.RepresentationTheory.Compact.TannakaAutomorphisms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/TannakaAutomorphisms.lean) · 33 public theorems · 23 definitions · 1,497 lines

For a monoidal category `C`, a monoidal dagger category `D`, and `ω : LaxMonoidalFunctor C D`, this module constructs the group `MonoidalUnitaryAut ω` (and `unitaryMonoidalAutSubgroup ω ≤ Aut ω`) of unitary monoidal natural automorphisms of `ω`.

**Main definitions**

- `PaperLib.RepresentationTheory.Compact.unitaryMonoidalAutSubgroup`, `PaperLib.RepresentationTheory.Compact.MonoidalUnitaryAut`: subgroup and bundled group of unitary monoidal natural automorphisms of a lax monoidal functor into a monoidal dagger category, with `instGroup`, `toAutHom`, `equivSubgroup`, and pointwise operator-norm topology `instTopologicalSpace`.
- `PaperLib.RepresentationTheory.Compact.tannakaEvalAut`: canonical continuous evaluation homomorphism `G →* MonoidalUnitaryAut (UnitaryFDRep.forgetLaxMonoidalFunctor 𝕜 G)`.
- `PaperLib.RepresentationTheory.Compact.ofTannakaSpectrum`, `PaperLib.RepresentationTheory.Compact.toTannakaSpectrum`, `PaperLib.RepresentationTheory.Compact.monoidalUnitaryAutEquivTannakaSpectrum`: mutually inverse continuous group homomorphisms and topological group isomorphism `MonoidalUnitaryAut (UnitaryFDRep.forgetLaxMonoidalFunctor ℂ G) ≃ₜ* TannakaSpectrum G`.
- `PaperLib.RepresentationTheory.Compact.tannakaEvalAutEquiv`: categorical compact Tannaka--Krein topological group isomorphism `G ≃ₜ* MonoidalUnitaryAut (UnitaryFDRep.forgetLaxMonoidalFunctor ℂ G)`.
- `PaperLib.RepresentationTheory.Compact.circleRadiusTwoMonoidalAut`: explicit non-unitary monoidal natural automorphism of the circle fiber functor.

**Main results**

- `PaperLib.RepresentationTheory.Compact.MonoidalUnitaryAut.instT2Space`, `PaperLib.RepresentationTheory.Compact.MonoidalUnitaryAut.instIsTopologicalGroup`, `PaperLib.RepresentationTheory.Compact.instCompactSpaceMonoidalUnitaryAut`, `PaperLib.RepresentationTheory.Compact.continuous_tannakaEvalAut`: compact Hausdorff topological group structure on `MonoidalUnitaryAut` and continuity of `tannakaEvalAut`.
- `PaperLib.RepresentationTheory.Compact.inner_ofTannakaSpectrum_app`, `PaperLib.RepresentationTheory.Compact.continuous_ofTannakaSpectrum`, `PaperLib.RepresentationTheory.Compact.toTannakaSpectrum_matrixCoeff`, `PaperLib.RepresentationTheory.Compact.continuous_toTannakaSpectrum`, `PaperLib.RepresentationTheory.Compact.monoidalUnitaryAutEquivTannakaSpectrum_tannakaEvalAut`: characterization of the canonical isomorphism with `TannakaSpectrum G`.
- `PaperLib.RepresentationTheory.Compact.nontrivial_monoidalUnitaryAut_circle`, `PaperLib.RepresentationTheory.Compact.not_mem_unitaryMonoidalAutSubgroup_circleRadiusTwo`: nontriviality on `S¹ = ℝ / ℤ` and sharpness of unitarity.

**Literature-linked results**

- *theorem, exact match* — Compact Hausdorff topological group structure on unitary monoidal natural automorphisms of the forgetful fiber functor, topological group isomorphism Aut^⊗_u(ω) ≃ₜ* Spec_⋆(R_ℂ(G)), categorical compact Tannaka-Krein reconstruction G ≃ₜ* Aut^⊗_u(ω), and circle nontriviality and sharpness-of-unitarity witnesses. (15 declarations; Hewitt & Ross 1979; Bröcker & tom Dieck 1985; Hofmann & Morris 2006; Joyal & Street 1993)

**Sources**: [Hewitt & Ross 1979](https://doi.org/10.1007/978-1-4419-8638-2), *Abstract Harmonic Analysis*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Hofmann & Morris 2006](https://doi.org/10.1515/9783110199772), *The Structure of Compact Groups*; [Joyal & Street 1993](https://doi.org/10.1006/aima.1993.1055), *Braided Tensor Categories*


### Structural Combinatorics of Concrete Symmetric Tensor Star-Categories

`PaperLib.RepresentationTheory.Compact.TannakaCombinatorics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/TannakaCombinatorics.lean) · 47 public theorems · 26 definitions · 1,484 lines

Elementary matrix combinatorics for concrete symmetric tensor `⋆`-categories over `ℂ^N` used in the proof of the Woronowicz--Malacarne Tannaka--Krein category reconstruction theorem:

1. **Signed multi-index operations and horizontal tensor products**: Prefix/suffix splitting (`tannakaSplitL`, `tannakaSplitR`), concatenation (`tannakaJoinIdx`), horizontal Kronecker product (`tannakaTensorHom`), and mixed tensor powers (`tannakaTensorPower`).
2. **Permutation matrices and structural morphisms**: Uniform permutation matrices (`permMat`) yield block swaps (`tannakaBlockSwap`), word duality caps (`capWord`), entrywise conjugation (`tannakaConjMat`), and Frobenius reciprocity (`tannakaVecMat` / `tannakaUnvecMat` and `tannakaVecMatL` / `tannakaUnvecMatL`) inside every concrete symmetric tensor `⋆`-category `C`.

**Main results**

- `PaperLib.RepresentationTheory.Compact.tannakaBlockSwap_mem`: block-swap matrices lie in every concrete symmetric tensor `⋆`-category.
- `PaperLib.RepresentationTheory.Compact.tannakaConjMat_mem`: concrete symmetric tensor `⋆`-categories are closed under entrywise conjugation.
- `PaperLib.RepresentationTheory.Compact.tannakaUnvecMat_mem`, `PaperLib.RepresentationTheory.Compact.tannakaVecMatL_mem`, `PaperLib.RepresentationTheory.Compact.tannakaUnvecMatL_mem`: Frobenius reciprocity preserves membership in concrete symmetric tensor `⋆`-categories.

**Sources**: [Woronowicz 1988](https://doi.org/10.1007/bf01393687), *Tannaka-Krein duality for compact matrix pseudogroups. Twisted SU(N) groups*; [Malacarne 2018](https://doi.org/10.7146/math.scand.a-97320), *Woronowicz Tannaka-Krein duality and free orthogonal quantum groups*


### Matrix `⋆`-Subalgebra Trace Positivity and GNS--Gelfand Character Separation

`PaperLib.RepresentationTheory.Compact.TannakaGNS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/TannakaGNS.lean) · 2 public theorems · 1 definitions · 1,306 lines

This file establishes two core analytic ingredients for concrete Tannaka--Krein--Woronowicz duality:

1. **Finite-dimensional matrix `⋆`-subalgebra trace positivity and faithfulness**: For any unital `⋆`-subalgebra `M ⊆ M_d(ℂ)` and any Hilbert--Schmidt orthonormal basis `{b_k}` of `M`, the quadratic expression `∑ k, Tr(b_kᴴ X b_k Xᴴ)` is real and nonnegative, and vanishes only if `X` lies in the commutator span `{Y T - T Y | T ∈ M, Y ∈ M_d(ℂ)}`.
2. **GNS--Gelfand character separation**: Any commutative unital `ℂ`-`⋆`-algebra admitting a faithful positive linear functional with bounded left-multiplication operators has points separated by unital `⋆`-characters `A →⋆ₐ[ℂ] ℂ`.

**Main results**

- `PaperLib.RepresentationTheory.Compact.matrixStarSubalgebra_trace_sum_nonneg_and_commutator`: positivity and commutator-span criterion for vanishing of `∑ k, Tr(b_kᴴ X b_k Xᴴ)` for any Hilbert--Schmidt orthonormal basis of a finite-dimensional unital matrix `⋆`-subalgebra.
- `PaperLib.RepresentationTheory.Compact.eq_zero_of_forall_starAlgHom_eq_zero_of_faithful_state`: character separation for commutative unital `ℂ`-`⋆`-algebras with a faithful bounded-action state.

**Sources**: [Woronowicz 1988](https://doi.org/10.1007/bf01393687), *Tannaka-Krein duality for compact matrix pseudogroups. Twisted SU(N) groups*; [Malacarne 2018](https://doi.org/10.7146/math.scand.a-97320), *Woronowicz Tannaka-Krein duality and free orthogonal quantum groups*


### Compact Tannaka--Krein Spectrum Reconstruction

`PaperLib.RepresentationTheory.Compact.TannakaKrein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/TannakaKrein.lean) · 53 public theorems · 17 definitions · 1,239 lines

For any topological group $G$, the complex representative coordinate $*$-algebra $\mathcal{R}_{\mathbb{C}}(G) \subseteq C(G, \mathbb{C})$ (`TauCeti.representativeStarSubalgebra`) is a commutative Hopf $*$-algebra (`TauCeti.instHopfAlgebraRepresentativeStarSubalgebra`). This module develops Krein's $*$-spectrum $\mathrm{Spec}_\star(\mathcal{R}_{\mathbb{C}}(G))$ and proves the compact Tannaka--Krein reconstruction theorem. Every result in this module is proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.RepresentationTheory.Compact.TannakaSpectrum`: the Tannaka--Krein `⋆`-spectrum `Spec_⋆(𝓡_ℂ(G))` of unital `ℂ`-linear `⋆`-algebra homomorphisms `representativeStarSubalgebra ℂ G →⋆ₐ[ℂ] ℂ`, equipped with convolution group and pointwise convergence topology instances.
- `PaperLib.RepresentationTheory.Compact.TannakaSpectrum.equivStarAlgHom`: canonical equivalence between `TannakaSpectrum G` and `representativeStarSubalgebra ℂ G →⋆ₐ[ℂ] ℂ`.
- `PaperLib.RepresentationTheory.Compact.tannakaEval`: canonical continuous evaluation homomorphism `G →* TannakaSpectrum G`.
- `PaperLib.RepresentationTheory.Compact.modelMatrixCoeff`, `PaperLib.RepresentationTheory.Compact.tannakaModelMatrix`: bundled matrix coefficients of irreducible unitary models and their unitary evaluation matrices `U_m(ω)`.
- `PaperLib.RepresentationTheory.Compact.tannakaRightTrans`: right-translation `⋆`-algebra endomorphism `R_ω = (id ⊗ ω) ∘ Δ_G` on `representativeStarSubalgebra ℂ G`.
- `PaperLib.RepresentationTheory.Compact.tannakaToCLM`, `PaperLib.RepresentationTheory.Compact.tannakaExtend`: continuous linear functional realization and unique continuous `⋆`-algebra extension of `ω` to `C(G, ℂ)`.
- `PaperLib.RepresentationTheory.Compact.tannakaEquiv`: canonical topological group isomorphism `G ≃ₜ* TannakaSpectrum G` for compact Hausdorff `G`.
- `PaperLib.RepresentationTheory.Compact.circleFourierRep`, `PaperLib.RepresentationTheory.Compact.circleFourierBasis`, `PaperLib.RepresentationTheory.Compact.circleRadiusTwoAlgHom`: Fourier basis of `𝓡_ℂ(S¹)` and explicit non-`⋆`-preserving algebra homomorphism at radius `2`.

**Main results**

- `PaperLib.RepresentationTheory.Compact.TannakaSpectrum.instGroup`, `PaperLib.RepresentationTheory.Compact.TannakaSpectrum.instT2Space`, `PaperLib.RepresentationTheory.Compact.TannakaSpectrum.instIsTopologicalGroup`, `PaperLib.RepresentationTheory.Compact.continuous_tannakaEval`: Hausdorff topological group structure on `TannakaSpectrum G` and continuity of `tannakaEval`.
- `PaperLib.RepresentationTheory.Compact.tannakaModelMatrix_mem_unitaryGroup`: unitarity of `tannakaModelMatrix ω m` for every irreducible unitary model `m`.
- `PaperLib.RepresentationTheory.Compact.tannakaRightTrans_one_eq`, `PaperLib.RepresentationTheory.Compact.tannakaRightTrans_mul_eq`, `PaperLib.RepresentationTheory.Compact.coe_tannakaRightTrans_apply_one`, `PaperLib.RepresentationTheory.Compact.norm_toLp_tannakaRightTrans`: group-action laws, evaluation at `1`, and `L²(G, haarProb G)` isometry of `tannakaRightTrans`.
- `PaperLib.RepresentationTheory.Compact.norm_apply_le_norm`, `PaperLib.RepresentationTheory.Compact.norm_tannakaExtend_le`, `PaperLib.RepresentationTheory.Compact.tannakaExtend_unique`: automatic uniform boundedness of every `ω : TannakaSpectrum G` on compact `G` and uniqueness of its extension to `C(G, ℂ)`.
- `PaperLib.RepresentationTheory.Compact.tannakaEval_bijective`, `PaperLib.RepresentationTheory.Compact.instCompactSpaceTannakaSpectrum`: compact Tannaka--Krein reconstruction and compactness of `TannakaSpectrum G`.
- `PaperLib.RepresentationTheory.Compact.not_map_star_circleRadiusTwoAlgHom`, `PaperLib.RepresentationTheory.Compact.circleRadiusTwoAlgHom_ne_eval`, `PaperLib.RepresentationTheory.Compact.nontrivial_tannakaSpectrum_circle`: sharpness of `⋆`-preservation and nontriviality on `Multiplicative (AddCircle (1 : ℝ))`.

**Sources**: [Hewitt & Ross 1979](https://doi.org/10.1007/978-1-4419-8638-2), *Abstract Harmonic Analysis*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Hofmann & Morris 2006](https://doi.org/10.1515/9783110199772), *The Structure of Compact Groups*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*


### Concrete Symmetric Tannaka--Krein--Woronowicz Category Reconstruction

`PaperLib.RepresentationTheory.Compact.TannakaReconstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/TannakaReconstruction.lean) · 1 public theorems · 34 definitions · 1,485 lines

Self-contained proof under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) of the concrete symmetric Tannaka--Krein--Woronowicz category reconstruction theorem for closed subgroups of the unitary group `U_N`:

1. **Universal commutative `⋆`-algebra `A_C`**: Using the structural combinatorics of concrete symmetric tensor `⋆`-categories from `PaperLib.RepresentationTheory.Compact.TannakaCombinatorics`, the direct sum `⨁_w M_{N^|w|}(ℂ)` equipped with horizontal tensor multiplication and quotiented by the intertwiner commutator relations `Y * T ~ T * Y` (`T ∈ C k l`) forms a commutative unital `ℂ`-`⋆`-algebra generated by the entries of a unitary matrix `u ∈ M_N(A_C)`.
2. **Faithful Haar state and character reconstruction**: The invariant-subspace orthogonal projections `P_w ∈ C w w` define a linear functional `h([X]_w) = Tr(X P_w)` on `A_C`. Via `matrixStarSubalgebra_trace_sum_nonneg_and_commutator` and `eq_zero_of_forall_starAlgHom_eq_zero_of_faithful_state` from `PaperLib.RepresentationTheory.Compact.TannakaGNS`, `h` is positive, faithful, and left-multiplication-bounded, so unital `⋆`-characters separate points of `A_C`. Every intertwiner `T` of the unitary Tannakian subgroup `G_C ≤ U_N` therefore fixes its Frobenius vector under `P_{l ++ flipWord k}`, forcing `T ∈ C k l`.

**Main results**

- `PaperLib.RepresentationTheory.Compact.concreteTannakaReconstruction`: every matrix `T` intertwining all unitary matrices in the Tannakian subgroup of a concrete symmetric tensor `⋆`-category `C` over `ℂ^N` belongs to `C k l`.

**Sources**: [Woronowicz 1988](https://doi.org/10.1007/bf01393687), *Tannaka-Krein duality for compact matrix pseudogroups. Twisted SU(N) groups*; [Malacarne 2018](https://doi.org/10.7146/math.scand.a-97320), *Woronowicz Tannaka-Krein duality and free orthogonal quantum groups*


### Group Random Walks, Coset Markov Averages, and Torus Equidistribution

`PaperLib.RepresentationTheory.Compact.TorusUnitary.MarkovWalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/TorusUnitary/MarkovWalk.lean) · 82 public theorems · 18 definitions · 1,237 lines

Flags: 3 formalization caveats

This module develops finitely supported probability distributions and iterated convolution powers on groups, the Cesàro mean ergodic theorem for generating random walks on finite-index right-coset quotients, and the contragredient `GL_N(ℤ)`-action and character Cesàro averages on `PaperLib.TorusChar N`.

**Main definitions**

- `PaperLib.Group.IsProbFinsupp`, `PaperLib.Group.IsSymmetricFinsupp`, `PaperLib.Group.IsGeneratingProbFinsupp`, and `PaperLib.Group.IsSymmetricGeneratingProbFinsupp`: finitely supported (symmetric, generating) probability distributions on groups.
- `PaperLib.Group.finsuppConv`, `PaperLib.Group.iteratedConv`, and `PaperLib.Group.cesaroProbFinsupp`: finitely supported convolution, iterated convolution powers, and Cesàro-averaged probability distributions.
- `PaperLib.Group.rightCosetAverage`: uniform average of a left-invariant function over finite-index right cosets.
- `PaperLib.TorusChar.glIntAct`, `PaperLib.TorusChar.glStarAct`, `PaperLib.TorusChar.charStabilizer`, `PaperLib.TorusChar.charCosetAverage`, and `PaperLib.TorusChar.charCesaroAvg`: the `GL_N(ℤ)`-action on `ℤ^N`, the contragredient action on `PaperLib.TorusChar N`, character stabilizers, and Cesàro averages.
- `PaperLib.TorusChar.BenoistQuintTorusEquidistribution`: predicate asserting the infinite-index Benoist–Quint torus character equidistribution property.

**Main results**

- `PaperLib.Group.exists_isSymmetricGeneratingProbFinsupp_of_fg`: existence of a finitely supported symmetric generating probability distribution on every finitely generated group.
- `PaperLib.Group.tendsto_cesaro_complex` and `PaperLib.Group.tendsto_cesaro_rightCoset_avg`: complex Cesàro convergence and the unconditional Cesàro ergodic theorem on finite-index right-coset spaces.
- `PaperLib.TorusChar.tendsto_charCesaroAvg_of_index_ne_zero`, `PaperLib.TorusChar.tendsto_charCesaroAvg_of_benoistQuintTorusEquidistribution`, and `PaperLib.TorusChar.benoistQuintTorusEquidistribution_of_measure_equidistribution`: unconditional finite-index character equidistribution, unified equidistribution, and deduction from continuous-observable Haar equidistribution.

**Literature-linked results**

- *theorem, close match* — Finitely supported group probability laws IsProbFinsupp, convolution powers iteratedConv, Cesaro walk averages cesaroProbFinsupp, finite-index rightCosetAverage, contragredient GL_N(Z)-action glStarAct, and charCesaroAvg. (14 declarations; Diaconis 1988; Bekka, de la Harpe & Valette 2008; Kawada & Itô 1940)
- *theorem, close match* — Cesaro mean ergodic convergence of symmetric generating random walks on finite-index group quotients and orbit-average limits of GL_N(Z) character Cesaro sums on the N-torus. (82 declarations; Diaconis 1988; Bekka, de la Harpe & Valette 2008; Kawada & Itô 1940; Krengel 1985)

**Sources**: [Diaconis 1988](https://doi.org/10.1214/lnms/1215467407), *Group representations in probability and statistics*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Kawada & Itô 1940](https://doi.org/10.11429/ppmsj1919.22.12_977), *On the Probability Distribution on a Compact Group. I*


### Multivariable Mean Ergodic Theorem, Bochner Spectral Measures, and Koopman Actions

`PaperLib.RepresentationTheory.Compact.TorusUnitary.MeanErgodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/TorusUnitary/MeanErgodic.lean) · 46 public theorems · 6 definitions · 1,460 lines

Flags: 1 formalization caveat

This module establishes three core analytic pillars for unitary `ℤ^N`-representations:

1. **Multivariable von Neumann mean ergodic theorem on `ℤ^N`**: box averages `PaperLib.UnitaryZNRep.boxAvg` over `[0, n)^N` converge strongly to `invariantProj`, twisted box averages converge to `charEigenspaceProj χ`, and sublattice-scaled box averages converge to `latticeFixedProj m`.
2. **Bochner spectral measures on `PaperLib.TorusChar N`**: positive definiteness of matrix coefficients `a ↦ ⟪v, π a v⟫_ℂ`, existence and uniqueness of the finite Borel spectral measure `PaperLib.UnitaryZNRep.bochnerMeasure` via `TauCeti`'s discrete Bochner theorem, the spectral $L^2$ isometry for finite linear combinations, and the atom-mass identity `(π.bochnerMeasure v).real {χ} = ‖π.charEigenspaceProj χ v‖ ^ 2`.
3. **Koopman unitary `ℤ^N`-representations on `L^2(X, ν)`**: the canonical Koopman action `PaperLib.MeasureTheory.koopmanZNRep`, constancy of invariant functions under `ErgodicVAdd`, preservation of integrals and closed convex ranges under `latticeFixedProj` and `rationalProj`, power closure of bounded rational-spectrum functions, and moment inequalities for `rationalProj`.

**Main definitions**

- `PaperLib.UnitaryZNRep.nonnegBox` and `PaperLib.UnitaryZNRep.boxAvg`: nonnegative integer cubes `[0, n)^N` and box averages over them.
- `PaperLib.UnitaryZNRep.bochnerMeasure`: the unique finite Borel Bochner spectral measure of a vector `v` under a unitary `ℤ^N`-representation.
- `PaperLib.MeasureTheory.koopmanZNRep`: canonical unitary Koopman `ℤ^N`-representation on `L^2(X, ν)`.

**Main results**

- `PaperLib.UnitaryZNRep.tendsto_boxAvg_invariantProj`, `PaperLib.UnitaryZNRep.tendsto_boxAvg_twist_charEigenspaceProj`, and `PaperLib.UnitaryZNRep.tendsto_boxAvg_latticeFixedProj`: multivariable von Neumann mean ergodic theorems.
- `PaperLib.UnitaryZNRep.isPositiveDefiniteSub_matrixCoeff`, `PaperLib.UnitaryZNRep.exists_bochnerMeasure`, `PaperLib.UnitaryZNRep.bochnerMeasure_unique`, `PaperLib.UnitaryZNRep.inner_eq_integral_bochnerMeasure`, and `PaperLib.UnitaryZNRep.norm_sum_smul_sq_eq_integral_bochnerMeasure`: Bochner spectral measures and spectral $L^2$ isometry.
- `PaperLib.UnitaryZNRep.bochnerMeasure_singleton_real`, `PaperLib.UnitaryZNRep.bochnerMeasure_singleton`, `PaperLib.UnitaryZNRep.bochnerMeasure_setOf_isRational_eq_zero_of_mem_orthogonal`, and `PaperLib.UnitaryZNRep.ae_not_isRational_bochnerMeasure_of_mem_orthogonal`: atom-mass formula and vanishing of rational spectrum on `(π.rationalSubspace)ᗮ`.
- `PaperLib.MeasureTheory.invariantProj_koopmanZNRep_eq_const`, `PaperLib.MeasureTheory.integral_rationalProj_koopmanZNRep`, `PaperLib.MeasureTheory.ae_mem_rationalProj_koopmanZNRep_of_convex_isClosed`, `PaperLib.MeasureTheory.rationalProj_koopmanZNRep_unitInterval`, `PaperLib.MeasureTheory.pow_rationalProj_mem_rationalSubspace`, `PaperLib.MeasureTheory.integral_pow_rationalProj_mul_eq`, and `PaperLib.MeasureTheory.pow_integral_re_le_integral_pow_re_rationalProj`: Koopman representation and Markov/moment properties of `P_rat`.

**Literature-linked results**

- *theorem, exact match* — Nonnegative lattice boxes nonnegBox, multivariable Cesaro box averages boxAvg, Bochner spectral measure bochnerMeasure on TorusChar N, and Koopman representation koopmanZNRep. (4 declarations; Krengel 1985; Folland 2015; Rudin 1990; Walters 1982)
- *theorem, exact match* — Strong operator convergence of Z^N box averages and twisted box averages to invariant and character-eigenspace projections, Bochner spectral measure uniqueness, and spectral atom identification. (47 declarations; von Neumann 1932; Krengel 1985; Folland 2015; Rudin 1990)

**Sources**: [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Reed & Simon 1972](https://doi.org/10.1016/b978-0-12-585001-8.x5001-6), *Methods of Modern Mathematical Physics*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [von Neumann 1932](https://doi.org/10.1073/pnas.18.1.70), *Proof of the Quasi-Ergodic Hypothesis*


### Rational Torus Characters and Rational Spectrum of Unitary Z^N-Representations

`PaperLib.RepresentationTheory.Compact.TorusUnitary.RationalSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/TorusUnitary/RationalSpectrum.lean) · 80 public theorems · 10 definitions · 1,090 lines

This module develops rational torus characters, the rational spectrum and rational subspace of a unitary `ℤ^N`-representation `PaperLib.UnitaryZNRep N H`, the orthogonal projection `PaperLib.UnitaryZNRep.rationalProj`, the unconditional Hilbert-sum decomposition over rational characters (without any separability assumption on `H`), the finite-index sublattice fixed subspaces `PaperLib.UnitaryZNRep.latticeFixedSubspace` and their strong projection convergence to `PaperLib.UnitaryZNRep.rationalProj`, trivial rational spectrum, and `[Nontrivial]` separation witnesses.

**Main definitions**

- `PaperLib.TorusChar.IsRational`: predicate asserting that a torus character vanishes on `m • ℤ^N` for some positive integer `m` (equivalently `χ ^ m = 1`, equivalently `Set.range χ.eval` is finite, equivalently `χ.toMonoidHom.ker` has finite index).
- `PaperLib.UnitaryZNRep.invariantSubspace` and `PaperLib.UnitaryZNRep.invariantProj`: the `ℤ^N`-invariant subspace `π.charEigenspace 1` and its orthogonal projection.
- `PaperLib.UnitaryZNRep.rationalSubspace`, `PaperLib.UnitaryZNRep.rationalSpectrum`, `PaperLib.UnitaryZNRep.HasTrivialRationalSpectrum`, and `PaperLib.UnitaryZNRep.rationalProj`: the closed rational subspace `ℋ_rat`, the countable rational spectrum, trivial rational spectrum, and the orthogonal projection `P_rat`.
- `PaperLib.UnitaryZNRep.latticeFixedSubspace` and `PaperLib.UnitaryZNRep.latticeFixedProj`: finite-index sublattice fixed subspaces `ℋ^{m ℤ^N}` and their orthogonal projections.

**Main results**

- `PaperLib.TorusChar.countable_setOf_isRational`: the set of rational torus characters is countable.
- `PaperLib.TorusChar.isRational_iff_finite_range`, `PaperLib.TorusChar.isRational_iff_finite_quotient_ker`, and `PaperLib.TorusChar.isRational_iff_finiteIndex_ker`: finiteness characterizations of rational characters.
- `PaperLib.TorusChar.IsRational.exists_finset_forall_eval_zsmul_eq_one`: common positive period for a finite set of rational characters.
- `PaperLib.UnitaryZNRep.hasSum_charEigenspaceProj_rationalProj` and `PaperLib.UnitaryZNRep.hasSum_norm_sq_charEigenspaceProj`: unconditional orthogonal Hilbert-sum decomposition `P_rat v = ∑'_{χ rational} P_χ v` and norm-squared Parseval identity without assuming `SeparableSpace H`.
- `PaperLib.UnitaryZNRep.rationalSubspace_eq_topologicalClosure_iSup_latticeFixedSubspace` and `PaperLib.UnitaryZNRep.tendsto_latticeFixedProj_factorial_rationalProj`: discrete Fourier inversion decomposition and strong convergence of `P_{m!}` to `P_rat`.

**Literature-linked results**

- *theorem, close match* — Rational character predicate TorusChar.IsRational, invariant and rational subspaces, rationalSpectrum, HasTrivialRationalSpectrum, latticeFixedSubspace, invariantProj, and rationalProj. (9 declarations; Walters 1982; Krengel 1985; Folland 2015)
- *theorem, close match* — Torsion characterization of rational characters, orthogonal Hilbert-sum decomposition of rationalSubspace without separability assumptions, and invariance of trivial rational spectrum under finite-index Z^N-sublattices. (83 declarations; von Neumann 1932; Walters 1982; Krengel 1985; Folland 2015)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Krengel 1985](https://doi.org/10.1515/9783110844641), *Ergodic Theorems*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [von Neumann 1932](https://doi.org/10.1073/pnas.18.1.70), *Proof of the Quasi-Ergodic Hypothesis*


### Characters of the N-Torus and Unitary Z^N-Representations

`PaperLib.RepresentationTheory.Compact.TorusUnitary.TorusChar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/TorusUnitary/TorusChar.lean) · 74 public theorems · 16 definitions · 845 lines

This module develops characters of `ℤ^N`, normalized Haar orthogonality on the `N`-torus `PaperLib.TorusChar N`, unitary `ℤ^N`-representations `PaperLib.UnitaryZNRep N H`, character eigenspaces, and orthogonal projections onto character eigenspaces.

**Main definitions**

- `PaperLib.TorusChar`: the character group of `ℤ^N`, realized as `Fin N → Circle`.
- `PaperLib.TorusChar.eval`: character evaluation `χ.eval a = ∏ i, χ i ^ a i`.
- `PaperLib.TorusChar.equivMonoidHom` and `PaperLib.TorusChar.equivPontryaginDual`: group and topological group isomorphisms identifying `PaperLib.TorusChar N` with `Multiplicative (Fin N → ℤ) →* Circle` and `PontryaginDual (Multiplicative (Fin N → ℤ))`.
- `PaperLib.TorusChar.haar`: normalized Haar probability measure on `PaperLib.TorusChar N`.
- `PaperLib.UnitaryZNRep` and `PaperLib.IsUnitaryZNRep`: bundled and unbundled unitary `ℤ^N`-representations on a complex normed space, with `PaperLib.UnitaryZNRep.trivial`, `PaperLib.UnitaryZNRep.comap`, `PaperLib.UnitaryZNRep.twist`, and `PaperLib.UnitaryZNRep.ofIsUnitaryZNRep`.
- `PaperLib.UnitaryZNRep.charEigenspace` and `PaperLib.UnitaryZNRep.charEigenspaceProj`: character eigenspaces and their orthogonal projections via `Submodule.starProjection`.

**Main results**

- `PaperLib.TorusChar.exists_eval_eq_neg_one_of_ne_zero` and `PaperLib.TorusChar.integral_eval_haar`: character separation and normalized Haar orthogonality.
- `PaperLib.isUnitaryZNRep_iff` and `PaperLib.isUnitaryZNRep_iff_inner`: operator-family and inner-product characterizations of unitary `ℤ^N`-representations.
- `PaperLib.UnitaryZNRep.isClosed_charEigenspace`, `PaperLib.UnitaryZNRep.charEigenspace_twist_one`, and `PaperLib.UnitaryZNRep.inner_eq_zero_of_mem_charEigenspace_of_ne`: closedness, twist shifts, and mutual orthogonality of character eigenspaces.

**Literature-linked results**

- *theorem, exact match* — Character group TorusChar N, Z^N evaluation, Pontryagin-dual equivalence equivPontryaginDual, normalized Haar measure TorusChar.haar, UnitaryZNRep, character twists, and eigenspace projections. (16 declarations; Folland 2015; Rudin 1990)
- *theorem, exact match* — Pontryagin character homomorphisms, normalized Haar orthonormality on TorusChar N, pairwise orthogonality of distinct character eigenspaces, and self-adjoint projection properties. (80 declarations; Folland 2015; Rudin 1990; Reed & Simon 1972)

**Sources**: [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Reed & Simon 1972](https://doi.org/10.1016/b978-0-12-585001-8.x5001-6), *Methods of Modern Mathematical Physics*


### Hilbert-Space Unitarization of Compact Group Representations and Fuglede–Putnam Rigidity

`PaperLib.RepresentationTheory.Compact.Unitarization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/Unitarization.lean) · 58 public theorems · 11 definitions · 972 lines

This module proves infinite-dimensional Hilbert-space unitarization for strongly continuous (and orbit-continuous) representations of compact topological groups, together with the two-space Fuglede–Putnam–Rosenblum theorem and polar unitary equivalence for boundedly similar tuples of normal operators.

**Main declarations**

- `PaperLib.ContRepresentation.exists_opNorm_le_of_forall_continuous_apply`, `PaperLib.ContRepresentation.exists_pos_mul_norm_le_norm_map_of_forall_continuous_apply`, `PaperLib.ContRepresentation.IsJointlyContinuous.exists_opNorm_le`, `PaperLib.ContRepresentation.IsJointlyContinuous.exists_pos_mul_norm_le_norm_map`: Banach–Steinhaus uniform upper and lower bounds for orbit-continuous compact-group representations.
- `PaperLib.ContRepresentation.haarAvgForm`, `PaperLib.ContRepresentation.strongGramOperator`, `PaperLib.ContRepresentation.inner_strongGramOperator_left`, `PaperLib.ContRepresentation.exists_pos_smul_one_le_strongGramOperator`, `PaperLib.ContRepresentation.isStrictlyPositive_strongGramOperator`, `PaperLib.ContRepresentation.adjoint_comp_strongGramOperator_comp`, `PaperLib.ContRepresentation.strongGramOperator_eq_one`: scalar Haar sesquilinear averaging and its strictly positive Riesz Gram operator on arbitrary complex Hilbert spaces.
- `PaperLib.ContRepresentation.unitarizeEquiv`, `PaperLib.ContRepresentation.isUnitary_congr_unitarizeEquiv`, `PaperLib.ContRepresentation.unitarizeEquiv_eq_refl`, `PaperLib.ContRepresentation.exists_isUnitary_congr_of_forall_continuous_apply`, `PaperLib.ContRepresentation.exists_isUnitary_congr_of_forall_continuous_apply'`, `PaperLib.ContRepresentation.IsJointlyContinuous.exists_isUnitary_congr`: canonical CFC square-root unitarization `R_π = S_π^{1/2}` on `H`.
- `PaperLib.ContinuousLinearMap.isStarNormal_finset_sum_smul`, `PaperLib.ContinuousLinearMap.isStarNormal_sum_smul`, `PaperLib.ContinuousLinearMap.semiconj_adjoint_of_isStarNormal`, `PaperLib.ContinuousLinearMap.exists_unitaryEquiv_of_similar_isStarNormal_tuple`, `PaperLib.ContRepresentation.IsUnitary.exists_linearIsometryEquiv_of_equiv`: normality of commuting combinations, Berberian two-space Fuglede–Putnam–Rosenblum, and polar unitary equivalence.
- `PaperLib.ContRepresentation.circleShearRep`, `PaperLib.ContRepresentation.not_isUnitary_circleShearRep`, `PaperLib.ContRepresentation.unitarizedCircleShearRep`, `PaperLib.ContRepresentation.isUnitary_unitarizedCircleShearRep`, `PaperLib.ContRepresentation.unitarizedCircleShearRep_neg_one_ne_one`, `PaperLib.ContinuousLinearMap.upperNilpotentFinTwo`, `PaperLib.ContinuousLinearMap.similar_and_not_unitaryEquiv_upperNilpotentFinTwo`: concrete shear `Circle` unitarization witness and non-normal nilpotent similarity counterexample.

**Literature-linked results**

- *theorem, exact match* — Haar-averaged invariant sesquilinear form, strictly positive Gram operator, and unitarizing Hilbert-space equivalence for a compact-group representation. (3 declarations; Folland 2015; Bröcker & tom Dieck 1985)
- *theorem, exact match* — Every strongly continuous (or jointly continuous) representation of a compact topological group on a Hilbert space is boundedly equivalent to a unitary representation. (3 declarations; Folland 2015; Bröcker & tom Dieck 1985)
- *theorem, exact match* — Two-space Fuglede-Putnam-Rosenblum theorem for normal operators, polar unitary equivalence of boundedly similar normal tuples, and unitary rigidity of equivalent unitary representations. (3 declarations; Fuglede 1950; Putnam 1951; Rosenblum 1958; Berberian 1959)

**Sources**: [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; Rudin 1991, *Functional analysis*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Fuglede 1950](https://doi.org/10.1073/pnas.36.1.35), *A Commutativity Theorem for Normal Operators*; [Putnam 1951](https://doi.org/10.2307/2372180), *On normal operators in Hilbert space*; [Rosenblum 1958](https://doi.org/10.1112/jlms/s1-33.3.376), *On a theorem of Fuglede and Putnam*; [Berberian 1959](https://doi.org/10.1090/s0002-9939-1959-0107826-9), *Note on a Theorem of Fuglede and Putnam*


### Unitary Representations, Equivariant Commutants, and Generator Recovery

`PaperLib.RepresentationTheory.Compact.UnitaryCommutant.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/UnitaryCommutant/Basic.lean) · 83 public theorems · 13 definitions · 1,059 lines

Bridges unitary linear representations to `ContRepresentation` and `ContRepresentation.IsUnitary`, builds the group `$*$`-algebra image `groupAlgebraImageStarSubalgebra` and equivariant commutant `commutantStarSubalgebra` in `StarSubalgebra ℂ (H →L[ℂ] H)`, proves finite-dimensional unitary double commutant, generator recovery, self-adjoint slice, center preservation, and detectability converse theorems, and constructs `[Nontrivial]` `S₃` witnesses on `EuclideanSpace ℂ (Fin 3)`.

**Main declarations**

- `PaperLib.Representation.IsUnitary`, `PaperLib.Representation.IsUnitary.toContRepresentation`, `PaperLib.Representation.toContRepresentationOfFiniteDimensional`
- `PaperLib.StarSubalgebra.instFiniteDimensional`, `PaperLib.StarSubalgebra.centralizer_starAlgebraAdjoin`, `PaperLib.StarSubalgebra.centralizer_eq_of_isSelfAdjoint`, `PaperLib.StarSubalgebra.map_center_eq_inf_centralizer`
- `PaperLib.ContRepresentation.IsUnitary.groupAlgebraStarAlgHom`, `PaperLib.ContRepresentation.IsUnitary.groupAlgebraImageStarSubalgebra`, `PaperLib.ContRepresentation.commutantStarSubalgebra`, `PaperLib.ContRepresentation.centralizer_commutantStarSubalgebra`, `PaperLib.ContRepresentation.bicommutant_eq_groupAlgebraImageStarSubalgebra`
- `PaperLib.Representation.groupAlgebraStarAlgHom`, `PaperLib.Representation.groupAlgebraImageStarSubalgebra`, `PaperLib.Representation.commutantStarSubalgebra`, `PaperLib.Representation.endSubalgebraAlgEquivCommutantStarSubalgebra`, `PaperLib.Representation.centralizer_commutantStarSubalgebra`, `PaperLib.Representation.centralizer_endSubalgebra_eq_range_asAlgebraHom`, `PaperLib.Representation.centralizer_eq_groupAlgebraImageStarSubalgebra_of_adjoin`, `PaperLib.Representation.centralizer_eq_groupAlgebraImageStarSubalgebra_of_isSelfAdjoint`, `PaperLib.Representation.selfAdjoint_centralizer_eq_of_adjoin`, `PaperLib.Representation.map_center_centralizer_eq_commutantStarSubalgebra_of_adjoin`, `PaperLib.Representation.vnaCenter_centralizer_eq_commutantStarSubalgebra_of_adjoin`, `PaperLib.Representation.finrank_centralizer_eq_iff_centralizer_eq`, `PaperLib.Representation.finrank_lt_centralizer_iff_adjoin_lt`
- `PaperLib.Representation.permEuclideanThree`, `PaperLib.Representation.allOnesEuclideanThree`

**Literature-linked results**

- *theorem, exact match* — Orthogonal-complement stability of unitary subrepresentations, Schur commutant scalarity for irreducibles, and finite-dimensional von Neumann double commutant equality A'' = A. (84 declarations; von Neumann 1930; Takesaki 1979; Davidson 1996; Serre 1977)

**Sources**: [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*; [Davidson 1996](https://doi.org/10.1090/fim/006), *C*-Algebras by Example*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [von Neumann 1930](https://doi.org/10.1007/bf01782352), *Zur Algebra der Funktionaloperationen und Theorie der normalen Operatoren*


### Isotypic Projectors, Compressed Block Ranks, and Irreducibility Criteria

`PaperLib.RepresentationTheory.Compact.UnitaryCommutant.IsotypicBlocks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/UnitaryCommutant/IsotypicBlocks.lean) · 78 public theorems · 14 definitions · 1,476 lines

Orthogonal isotypic projectors `PaperLib.Representation.unitaryIsotypicProj`, isotypic subspaces `PaperLib.Representation.unitaryIsotypicSubspace`, minimal central projections and unique center decompositions in `Z(A_σ) = Z(End_G(H))`, generic real central eigenspace separation, compressed block rank formulas (`d_ρ^2`, `m_ρ^2`), divisibility `d_ρ ∣ dim H_ρ`, sum-of-squares identities, the Schur irreducibility vs compressed commutant rank-one criterion with forced multiplets, and `[Nontrivial]` witnesses on `ℂ²` and `ℂ³`.

**Main declarations**

- `PaperLib.StarSubalgebra.compressedSubmodule`, `PaperLib.StarSubalgebra.linearEquivPiCompressedSubmodule`, `PaperLib.StarSubalgebra.finrank_eq_sum_finrank_compressedSubmodule`
- `PaperLib.Representation.unitaryIsotypicSubspace`, `PaperLib.Representation.unitaryIsotypicSubrep`, `PaperLib.Representation.unitaryIsotypicProj`, `PaperLib.Representation.presentIsotypicIndices`
- `PaperLib.Representation.isMinimalProj_vnaCenter_groupAlgebraImage_unitaryIsotypicProj`, `PaperLib.Representation.basisVnaCenterOfCompleteFamily`, `PaperLib.Representation.existsUnique_vnaCenter_eq_sum_unitaryIsotypicProj`, `PaperLib.Representation.eigenspace_sum_real_smul_unitaryIsotypicProj`
- `PaperLib.Representation.finrank_unitaryIsotypicSubspace_eq_mul`, `PaperLib.Representation.finrank_dvd_finrank_unitaryIsotypicSubspace`, `PaperLib.Representation.finrank_compressedSubmodule_groupAlgebraImage_of_ne_zero`, `PaperLib.Representation.finrank_compressedSubmodule_commutant_unitaryIsotypicProj`, `PaperLib.Representation.finrank_groupAlgebraImageStarSubalgebra_eq_sum`, `PaperLib.Representation.finrank_commutantStarSubalgebra_eq_sum`, `PaperLib.Representation.finrank_vnaCenter_eq_card_presentIsotypicIndices`
- `PaperLib.Representation.commutantRangeSubrep`, `PaperLib.Representation.compressedCommutantLinearEquivEndSubalgebra`, `PaperLib.Representation.isIrreducible_commutantRangeSubrep_iff_finrank_compressed_eq_one`, `PaperLib.Representation.exists_smul_compressed_of_isIrreducible`, `PaperLib.Representation.forcedMultiplet_of_isIrreducible_of_two_le_finrank`
- `PaperLib.Representation.zmodTwoSignDiag`, `PaperLib.Representation.zmodTwoSplitOp`, `PaperLib.Representation.zmodTwoSignDiag_nonscalar_yet_reducible`, `PaperLib.Representation.trivProjEuclideanThree`, `PaperLib.Representation.stdProjEuclideanThree`

**Literature-linked results**

- *theorem, exact match* — Unique minimal central projection decomposition of Z(End_G(H)), compressed block dimension formulas d_rho^2 and m_rho^2, sum-of-squares commutant dimension, and multiplicity-free commutativity criterion. (78 declarations; von Neumann 1930; Takesaki 1979; Davidson 1996; Serre 1977)

**Sources**: [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*; [Davidson 1996](https://doi.org/10.1090/fim/006), *C*-Algebras by Example*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [von Neumann 1930](https://doi.org/10.1007/bf01782352), *Zur Algebra der Funktionaloperationen und Theorie der normalen Operatoren*


### The Unitary Representative Hopf $*$-Algebra and Peter–Weyl Uniform Density

`PaperLib.RepresentationTheory.Compact.UnitaryMatrixCoefficients` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/UnitaryMatrixCoefficients.lean) · 46 public theorems · 5 definitions · 1,138 lines

For a topological group $G$ and scalar field $\mathbb{k} \in \{\mathbb{R}, \mathbb{C}\}$, this module characterizes the representative coordinate Hopf $*$-algebra $\mathcal{R}_{\mathbb{k}}(G) \subseteq C(G, \mathbb{k})$ (`TauCeti.representativeStarSubalgebra`) on compact topological groups via finite-dimensional unitary matrix coefficients, establishes its $*$-coalgebra structure, Kac-type antipode, and faithful Woronowicz Haar state, and packages the Peter–Weyl uniform approximation theorem in $C(G, \mathbb{k})$ together with explicit examples on $U(2)$, $S^1$, and $(\mathbb{R}, +)$.

**Main definitions**

- `PaperLib.RepresentationTheory.Compact.unitaryMatrixCoeffSubmodule`: the $\mathbb{k}$-submodule of $C(G, \mathbb{k})$ spanned by matrix coefficients of finite-dimensional continuous unitary representations.
- `PaperLib.RepresentationTheory.Compact.unitaryMatrixCoeff`: bundled representative-algebra lift $c^{\pi}_{v,w} \in \mathcal{R}_{\mathbb{k}}(G)$ of a finite-dimensional continuous matrix coefficient.
- `PaperLib.RepresentationTheory.Compact.representativeHaarFunctional`: normalized positive Haar state $h_G(f) = \int_G f \, d\mu_G$ on $\mathcal{R}_{\mathbb{C}}(G)$ for compact $G$.
- `PaperLib.RepresentationTheory.Compact.u2Entry`: matrix coordinate functions $U \mapsto U_{i,j}$ in $\mathcal{R}_{\mathbb{C}}(U(2))$.

**Main results**

- `PaperLib.RepresentationTheory.Compact.matrixCoeff_mem_unitaryMatrixCoeffSubmodule`, `PaperLib.RepresentationTheory.Compact.unitaryMatrixCoeffSubmodule_eq_representativeSubmodule`, `PaperLib.RepresentationTheory.Compact.span_unitaryMatrixCoeff_eq_top`: compact unitarization and unitary matrix-coefficient generation of $\mathcal{R}_{\mathbb{k}}(G)$.
- `PaperLib.RepresentationTheory.Compact.counit_star_representative`, `PaperLib.RepresentationTheory.Compact.instStarCoalgebraRepresentativeStarSubalgebra`, `PaperLib.RepresentationTheory.Compact.comul_unitaryMatrixCoeff`, `PaperLib.RepresentationTheory.Compact.counit_unitaryMatrixCoeff`, `PaperLib.RepresentationTheory.Compact.antipode_unitaryMatrixCoeff_of_isUnitary`, `PaperLib.RepresentationTheory.Compact.antipode_star_representative`, `PaperLib.RepresentationTheory.Compact.isKacAntipode_representativeStarSubalgebra`: Hopf $*$-algebra, comultiplication, counit, and unitary antipode calculus on $\mathcal{R}_{\mathbb{k}}(G)$.
- `PaperLib.RepresentationTheory.Compact.isTwoSidedInvariantIntegral_representativeHaarFunctional`, `PaperLib.RepresentationTheory.Compact.isHaarState_representativeHaarFunctional`, `PaperLib.RepresentationTheory.Compact.hasHaarState_representativeStarSubalgebra`, `PaperLib.RepresentationTheory.Compact.representativeHaarFunctional_star_mul_self_eq_zero_iff`: two-sided invariance, Woronowicz Haar state property, and faithfulness on $\mathcal{R}_{\mathbb{C}}(G)$.
- `PaperLib.RepresentationTheory.Compact.dense_unitaryMatrixCoeffSubmodule`, `PaperLib.RepresentationTheory.Compact.peterWeyl_uniform_approx`, `PaperLib.RepresentationTheory.Compact.peterWeyl_uniform_approx_unitary`, `PaperLib.RepresentationTheory.Compact.peterWeyl_tendsto_seq`, `PaperLib.RepresentationTheory.Compact.peterWeyl_uniform_approx_irrepSkeleton`: Peter–Weyl uniform density of $\mathcal{R}_{\mathbb{k}}(G)$ in $C(G, \mathbb{k})$.
- `PaperLib.RepresentationTheory.Compact.comul_u2Entry`, `PaperLib.RepresentationTheory.Compact.antipode_u2Entry`, `PaperLib.RepresentationTheory.Compact.representativeStarSubalgebra_ne_top_circle`, and `unitaryMatrixCoeffSubmodule_ne_representativeSubmodule_multiplicativeReal`: concrete $U(2)$ coordinate Hopf $*$-algebra laws, non-compact failure of unitarizability on $(\mathbb{R}, +)$, and strictness of Peter–Weyl density on $S^1$.

**Literature-linked results**

- *theorem, exact match* — Unitarization equivalence R(G) = span of unitary matrix coefficients on compact groups, Hopf *-algebra comultiplication/antipode/Haar-state formulas, and Peter-Weyl uniform density in C(G). (5 declarations; Peter & Weyl 1927; Folland 2015; Bröcker & tom Dieck 1985)

**Sources**: [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Hewitt & Ross 1979](https://doi.org/10.1007/978-1-4419-8638-2), *Abstract Harmonic Analysis*; [Peter & Weyl 1927](https://doi.org/10.1007/bf01447892), *Die Vollständigkeit der primitiven Darstellungen einer geschlossenen kontinuierlichen Gruppe*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### Symmetric Monoidal Dagger Category of Finite-Dimensional Unitary Representations

`PaperLib.RepresentationTheory.Compact.UnitaryRepCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/UnitaryRepCategory.lean) · 52 public theorems · 22 definitions · 1,278 lines

For any topological group `G` and `𝕜 ∈ {ℝ, ℂ}` (`[RCLike 𝕜]`), this module constructs the category `PaperLib.RepresentationTheory.Compact.UnitaryFDRep 𝕜 G` of finite-dimensional norm-continuous unitary representations of `G` and continuous `𝕜`-linear intertwiners, equipped with:

- `Category`, `Preadditive`, `Linear 𝕜`, and Hilbert-space adjoint `DaggerCategory` instances;
- the Hilbert tensor product symmetric monoidal dagger structure (`MonoidalCategory`, `SymmetricCategory`, `DaggerMonoidalCategory`, `DaggerBraidedCategory`);
- the strict symmetric monoidal dagger forgetful fiber functor `UnitaryFDRep.forgetFunctor : UnitaryFDRep 𝕜 G ⥤ FDHilbCat 𝕜` and its bundled `LaxMonoidalFunctor`;
- invariant and cyclic subrepresentations (`subrep`, `subrepIncl`, `cyclicSubmodule`), orthogonal direct sums (`directSum`, `directSumInl`, `directSumInr`, `directSumFst`, `directSumSnd`, `matrixCoeff_directSum`), universe-lifted Euclidean realizations (`ofEuclideanSpace`, `matrixCoeff_ofEuclideanSpace`), and orthonormal conjugate representations with equivariant coevaluation (`conjugate`, `conjugateCoeval`, `conjugateCoeval_equivariant`, `matrixCoeff_conjugate_basis`);
- a concrete non-isomorphism witness on the circle group `Multiplicative (AddCircle (1 : ℝ))` separating the trivial and weight-`1` Fourier characters (`circleFourierObj`, `not_iso_circleFourierObj_zero_one`).

**Main definitions**

- `PaperLib.RepresentationTheory.Compact.UnitaryFDRep`: finite-dimensional norm-continuous unitary representations of a topological group `G` over `𝕜`.
- `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.Hom`: continuous `𝕜`-linear intertwiners.
- `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.instCategory`, `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.instPreadditive`, `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.instLinear`, `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.instDaggerCategory`: linear dagger category structure.
- `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.instMonoidalCategory`, `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.instSymmetricCategory`, `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.instDaggerMonoidalCategory`, `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.instDaggerBraidedCategory`: symmetric monoidal dagger structure.
- `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.forgetFunctor`, `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.forgetLaxMonoidalFunctor`: strict symmetric monoidal dagger forgetful fiber functor into `FDHilbCat 𝕜`.
- `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.subrep`, `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.subrepIncl`, `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.cyclicSubmodule`: invariant and cyclic subrepresentations.
- `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.directSum`, `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.directSumInl`, `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.directSumInr`, `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.directSumFst`, `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.directSumSnd`: orthogonal direct sums on `WithLp 2 (X × Y)`.
- `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.ofEuclideanSpace`: universe-polymorphic lift of unitary representations on `EuclideanSpace ℂ (Fin n)`.
- `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.conjugate`, `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.conjugateCoeval`: orthonormal conjugate representations and equivariant coevaluation.
- `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.circleFourierObj`: Fourier character representations on `Multiplicative (AddCircle (1 : ℝ))`.

**Main results**

- `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.instDaggerCategory`, `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.instDaggerMonoidalCategory`, `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.instDaggerBraidedCategory`: adjoint equivariance and symmetric monoidal dagger coherence.
- `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.instIsDaggerForgetFunctor`, `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.instMonoidalForgetFunctor`, `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.instBraidedForgetFunctor`: strict symmetric monoidal dagger structure on `forgetFunctor`.
- `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.isIsometry_subrepIncl`, `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.mem_cyclicSubmodule_self`, `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.rep_mem_cyclicSubmodule`, `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.inner_eq_zero_of_matrixCoeff_eq_zero`: isometry of subrepresentation inclusions, invariance of cyclic subspaces, and orthogonality from vanishing matrix coefficients.
- `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.matrixCoeff_directSum`: additivity of matrix coefficients under orthogonal direct sums.
- `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.matrixCoeff_ofEuclideanSpace`: preservation of matrix coefficients under `ofEuclideanSpace`.
- `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.conjugateCoeval_equivariant`, `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.matrixCoeff_conjugate_basis`: invariance of the coevaluation vector and conjugation of basis matrix coefficients.
- `PaperLib.RepresentationTheory.Compact.UnitaryFDRep.not_iso_circleFourierObj_zero_one`: non-isomorphism of the trivial and weight-`1` circle Fourier representations.

**Literature-linked results**

- *theorem, exact match* — Symmetric monoidal dagger coherence and strict fiber functor for UnitaryFDRep, cyclic-subspace orthogonality, direct-sum and Euclidean-lift matrix coefficient formulas, conjugate basis matrix coefficients and equivariant coevaluation, and circle Fourier character separation. (12 declarations; Hewitt & Ross 1979; Bröcker & tom Dieck 1985; Joyal & Street 1993)

**Sources**: [Hewitt & Ross 1979](https://doi.org/10.1007/978-1-4419-8638-2), *Abstract Harmonic Analysis*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Heunen & Vicary 2019](https://openalex.org/W3000788336), *Categories for Quantum Theory: An Introduction*; [Joyal & Street 1993](https://doi.org/10.1006/aima.1993.1055), *Braided Tensor Categories*


### Zonal Spherical Functions and Gelfand Spherical Classification

`PaperLib.RepresentationTheory.Compact.ZonalSpherical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Compact/ZonalSpherical.lean) · 28 public theorems · 4 definitions · 978 lines

Zonal spherical functions on compact pairs `(G, K)`, model zonal spherical functions attached to irreducible unitary models, unit-vector matrix-coefficient and character-average formulas, positive definiteness, $L^2$-norm and convolution orthogonality identities, multiplicative functional characterization, and complete classification on compact Gelfand pairs.

**Main definitions**

- `PaperLib.RepresentationTheory.Compact.IsZonalSpherical`: predicate on `ω : C(G, ℂ)` asserting `K`-bi-invariance, `ω 1 = 1`, and the spherical product formula `∫ k : K, ω (x * k * y) ∂haarProb K = ω x * ω y`.
- `PaperLib.RepresentationTheory.Compact.modelZonalSpherical`: the model zonal spherical candidate `x ↦ tr(m.rep x ∘L subgroupProjector K m.rep m.continuous_rep)` attached to `m : IrrepModel ℂ G`.
- `PaperLib.RepresentationTheory.Compact.permSignSpherical`: the non-constant alternating spherical function `(g, h) ↦ sign(g * h⁻¹)` on `(S_3 × S_3, Δ(S_3))`.

**Main results**

- `PaperLib.RepresentationTheory.Compact.isZonalSpherical_iff`, `PaperLib.RepresentationTheory.Compact.IsZonalSpherical.isBiInvariant`, `PaperLib.RepresentationTheory.Compact.IsZonalSpherical.mem_biInvariantStarSubalgebra`, `PaperLib.RepresentationTheory.Compact.IsZonalSpherical.map_one`, `PaperLib.RepresentationTheory.Compact.IsZonalSpherical.integral_mul_eq`, `PaperLib.RepresentationTheory.Compact.IsZonalSpherical.ne_zero`: structural API for zonal spherical functions.
- `PaperLib.RepresentationTheory.Compact.smul_modelZonalSpherical_eq_bochnerTerm`, `PaperLib.RepresentationTheory.Compact.isBiInvariant_modelZonalSpherical`, `PaperLib.RepresentationTheory.Compact.modelZonalSpherical_mem_biInvariantStarSubalgebra`, `PaperLib.RepresentationTheory.Compact.modelZonalSpherical_apply_eq_integral_character`, `PaperLib.RepresentationTheory.Compact.modelZonalSpherical_apply_eq_inner`, `PaperLib.RepresentationTheory.Compact.modelZonalSpherical_eq_star_matrixCoeff`, `PaperLib.RepresentationTheory.Compact.isPositiveType_modelZonalSpherical`, `PaperLib.RepresentationTheory.Compact.isZonalSpherical_modelZonalSpherical`: formulas, positive definiteness, and sphericality for `modelZonalSpherical`.
- `PaperLib.RepresentationTheory.Compact.norm_toLp_modelZonalSpherical_sq`, `PaperLib.RepresentationTheory.Compact.fourierOp_modelZonalSpherical_self`, `PaperLib.RepresentationTheory.Compact.fourierOp_modelZonalSpherical_of_ne`, `PaperLib.RepresentationTheory.Compact.continuousConv_modelZonalSpherical`: $L^2$-norm, Fourier operators, and convolution orthogonality/idempotence on compact groups.
- `PaperLib.RepresentationTheory.Compact.exists_biInvariant_integral_mul_inv_ne_zero`, `PaperLib.RepresentationTheory.Compact.isZonalSpherical_iff_continuousConv_integral_mul`, `PaperLib.RepresentationTheory.Compact.existsUnique_eq_modelZonalSpherical`: multiplicative functional characterization and complete Gelfand spherical classification.
- `PaperLib.RepresentationTheory.Compact.isZonalSpherical_permSignSpherical`, `PaperLib.RepresentationTheory.Compact.permSignSpherical_ne_const`, `PaperLib.RepresentationTheory.Compact.isBiInvariant_half_one_add_permSignSpherical`, `PaperLib.RepresentationTheory.Compact.half_one_add_permSignSpherical_one`, `PaperLib.RepresentationTheory.Compact.not_isZonalSpherical_half_one_add_permSignSpherical`: alternating spherical function and non-spherical average examples on `(S_3 × S_3, Δ(S_3))`.

**Sources**: [Godement 1952](https://doi.org/10.1090/s0002-9947-1952-0052444-2), *A Theory of Spherical Functions. I*; [Helgason 2000](https://doi.org/10.1090/surv/083), *Groups and Geometric Analysis*; [Ceccherini-Silberstein, Scarabotti & Tolli 2008](https://doi.org/10.1017/cbo9780511619823), *Harmonic Analysis on Finite Groups*


