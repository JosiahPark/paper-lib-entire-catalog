# Quantum

Area `PaperLib.InformationTheory.Quantum` of DeepMind's PaperLib: 44 modules, 1,620 public theorems, 367 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArakiLiebBhattacharyya` | 9 | Araki–Lieb Triangle Inequality, Quantum Bhattacharyya Bound, and Kronecker Trace Formulas |
| `CSSCode` | 41 | Calderbank–Shor–Steane (CSS) Quantum Stabilizer Codes |
| `CSSProduct` | 34 | Hypergraph-Product and Generalized-Bicycle CSS Code Constructions |
| `Channel/SchrodingerWeyl` | 61 | Projective Unitary Symmetries, Quantum Channels, and Bosonic Weyl Representations |
| `ChannelInterop/DiamondTraceBridge` | 32 | Diamond Norm, Trace Distance, Helstrom Discrimination, and Fuchs–van de Graaf Bridges |
| `ChannelInterop/EntropyHolevoBridge` | 27 | Von Neumann Entropy, Umegaki Relative Entropy, Holevo's Bound, and Fannes–Audenaert Continuity |
| `ChannelMaps` | 67 | Quantum Channel Constructors, Trace-Distance Contraction, and Choi–Kraus–Stinespring Equivalence |
| `ClassicalShadow` | 10 | Classical Shadows of Quantum States via Random Stabilizer Measurements |
| `CliffordNormalizer` | 60 | Multi-Qudit Pauli Groups, Clifford Normalizers, and Magic State Injection |
| `Concurrence` | 40 | Two-Qubit Pure-State Concurrence, Spin-Flip Conjugation, and Linear Entropy |
| `Conditional` | 104 | Conditional Quantum Entropy, Tripartite Marginals, and Classical-Quantum Bounds |
| `ContextualityScenario` | 103 | Contextuality Scenarios, Extreme Probabilistic Models, Hypercycles, and KS Sets |
| `DataProcessing` | 22 | Quantum Data Processing, Quantum Pinsker, and Alicki–Fannes–Winter Continuity |
| `EnsembleVariational` | 39 | Isospectral Ensembles, Gross–Oliveira–Kohn Variational Principle, and Entropy Majorization |
| `Entropy/CorrelationSets` | 23 | Multipartite Classical, Quantum-Classical, and Quantum-Quantum Correlation Sets |
| `Entropy/GeneralizedFidelity` | 76 | Sub-Normalized Quantum States, Generalized Fidelity, and Purified Distance |
| `Entropy/Holevo` | 23 | Holevo Information, Orthogonal-Block Entropy, and Equicorrelated Gram Spectra |
| `Entropy/MultipartiteChannels` | 34 | Multipartite Quantum Channels, Tensor POVMs, Kraus Representations, and Compactness |
| `EntropyFidelity/KleinPinskerHolevo` | 66 | Klein's Trace Inequality, Quantum Pinsker, Projective Pinching, Holevo, and Fuchs–van de Graaf |
| `FannesAudenaert` | 12 | Quantum and Conditional Fannes–Audenaert Continuity Inequalities |
| `FidelityPurification` | 27 | Squared Quantum Fidelity, Bures Metric, and Computational-Basis Sparsity |
| `Fisher/OperatorMonotone` | 26 | Operator Monotone Functions, Concavity, and Hansen's Contraction Inequality |
| `Fisher/PetzMetric` | 59 | Petz Monotone Riemannian Metrics and Quantum Fisher Information |
| `GibbsTemperature` | 16 | Temperature Derivatives of Quantum Gibbs States and von Neumann Entropy |
| `LindbladDecay` | 62 | GKSL Lindblad Generators, Conditional Complete Positivity, and Variance Decay |
| `MaxInformation` | 37 | Quantum Max-Relative Entropy, Max-Information, Naimark Dilation, and Projector Rank |
| `Measurement/Basic` | 44 | Positive Operator-Valued Measures and Compatible Projective Measurements |
| `Measurement/Concentration` | 17 | Concentration Inequalities for Quantum Measurements |
| `Measurement/InfoComplete` | 29 | Informationally Complete POVMs and Kraus State Reduction |
| `Measurement/LearningTree` | 56 | Adaptive Quantum Learning Trees and Rank-One Measurements |
| `PauliGroup` | 25 | Multiqubit Pauli Group and Symplectic Phase Space |
| `PauliString` | 32 | Multi-Qubit Pauli Strings, Symplectic Inner Products, and Hilbert-Space Realizations |
| `Pinsker` | 15 | Quantum Pinsker's Inequality and 1-Strong Convexity of Negative von Neumann Entropy |
| `PositiveDataProcessing` | 21 | Sandwiched Rényi and Umegaki Data Processing Inequalities |
| `PositiveMaps` | 39 | Positive Matrix Maps, Russo–Dye Contractivity, and Complex Matrix Powers |
| `PrettyGoodMeasurement` | 13 | Pretty Good Measurement and Renes Optimality |
| `QuadraticExtension` | 27 | Quadratic Extension `E / F`, Trace-Alternating Form, and Hermitian Duality |
| `QuditErrorGroup` | 20 | Qudit Error Group and Symplectic Coordinate Projection |
| `RandomPurification` | 24 | Tensor Powers, CPTP Kraus Channels, Diamond Distance, and Random Purifications |
| `RelativeEntropy` | 41 | Relative Entropy for Positive Linear Functionals on C⋆-Algebras |
| `StabilizerDesign` | 16 | Lagrangian Subspaces, Stabilizer States, and the Stabilizer 3-Design |
| `StabilizerSubspace` | 13 | Quantum Stabilizer Subspaces, Dimension Formula, and Ashikhmin–Knill Theorem |
| `StabilizerSyndrome` | 18 | Stabilizer Syndrome Cosets, Knill-Laflamme Conditions, and MLD/MLE Decoding |
| `SymplecticPoset` | 60 | Trace-Symplectic Form, Commutators, Operator Support, and Symplectic Poset Weight |

### Araki–Lieb Triangle Inequality, Quantum Bhattacharyya Bound, and Kronecker Trace Formulas

`PaperLib.InformationTheory.Quantum.ArakiLiebBhattacharyya` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/ArakiLiebBhattacharyya.lean) · 9 public theorems · 2 definitions · 649 lines

For finite-dimensional real or complex matrix algebras (`[RCLike 𝕜]`), this module establishes:

1. **Kronecker scalar-identity formulas** for logarithmic trace pairings and Umegaki relative entropy against `A ⊗ₖ (c • 1)`.
2. **Araki–Lieb triangle inequality** (`|S(ρ_A) - S(ρ_B)| ≤ S(ρ)`) via purification `A = √ρ`, Schmidt duality, and subadditivity of von Neumann entropy.
3. **Quantum Bhattacharyya (Petz Rényi-`1/2`) lower bound** `-2 log Re Tr(√ρ √σ) ≤ D(ρ ‖ σ)` and its exponential fidelity corollary.
4. **Entanglement sharpness and positivity-necessity benchmarks** on the two-qubit Bell state and on a non-positive Hermitian unit-trace matrix.

**Main results**

- `Matrix.PosSemidef.re_trace_mul_cfc_log_kronecker_smul_one`, `Matrix.PosSemidef.relativeEntropy_kronecker_smul_one`: Kronecker scalar-identity logarithmic trace formula and relative entropy invariance under tensoring with normalized identity `c • 1`.
- `Matrix.IsDensityMatrix.vonNeumannEntropy_partialTraceRight_le_add`, `Matrix.IsDensityMatrix.vonNeumannEntropy_partialTraceLeft_le_add`, `Matrix.IsDensityMatrix.abs_vonNeumannEntropy_partialTrace_sub_le`: Araki–Lieb marginal bounds and triangle inequality `|S(Tr₂ ρ) - S(Tr₁ ρ)| ≤ S(ρ)`.
- `Matrix.IsDensityMatrix.neg_two_mul_log_re_trace_sqrt_le_relativeEntropy`, `Matrix.IsDensityMatrix.exp_neg_toReal_relativeEntropy_le_sq_re_trace_sqrt`: quantum Bhattacharyya (Petz Rényi-`1/2`) lower bound and exponential fidelity corollary.
- `Matrix.exists_bell_state_strict_data_processing_and_araki_lieb_eq`, `Matrix.exists_isHermitian_trace_one_not_partialTrace_mono_and_araki_lieb`: two-qubit Bell-state saturation/strict-contraction benchmark and indefinite Hermitian sharpness counterexample.

**Literature-linked results**

- *theorem, exact match* — Proves the Araki–Lieb triangle inequality |S(A) - S(B)| &lt;= S(AB), quantum Bhattacharyya / Rényi-1/2 relative entropy lower bound, and Bell/Hermitian sharpness witnesses. (9 declarations; Araki & Lieb 1970; Bhattacharyya 1943; Watrous 2018)

**Sources**: [Nielsen & Chuang 2000](https://zbmath.org/?q=an:1049.81015), *Quantum Computation and Quantum Information*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Araki & Lieb 1970](https://doi.org/10.1007/bf01646092), *Entropy inequalities*; [Bhattacharyya 1943](https://openalex.org/W3110683067), *On a measure of divergence between two statistical populations defined by their probability distributions*


### Calderbank–Shor–Steane (CSS) Quantum Stabilizer Codes

`PaperLib.InformationTheory.Quantum.CSSCode` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/CSSCode.lean) · 41 public theorems · 17 definitions · 592 lines

Flags: 2 formalization caveats

This module formalizes binary Calderbank–Shor–Steane (CSS) parity-check pairs `PaperLib.QuantumInformation.CSSParityPair`, the CSS orthogonality predicate `CSSParityPair.IsCSS` ($H_X H_Z^{\mathsf{T}} = 0$ over $\mathbb{F}_2$), stabilizer generators and codespaces on `QubitSpace n`, binary syndromes, stabilizer equivalence (`ZEquiv`, `XEquiv`), logical operators (`IsLogicalZ`, `IsLogicalX`), code distances (`zDist`, `xDist`), bounded-distance error correction (`zEquiv_of_zSyndrome_eq_of_add_lt`), Hilbert-space stabilizer invariance (`pauliStringZ_toOp_eq_of_zEquiv`), and the `[[7, 1, 3]]` Steane code witness.

**Main declarations**

- `PaperLib.QuantumInformation.CSSParityPair`, `PaperLib.QuantumInformation.CSSParityPair.IsCSS`: binary parity-check pair $(H_X, H_Z)$ and CSS orthogonality condition $H_X H_Z^{\mathsf{T}} = 0$.
- `PaperLib.QuantumInformation.CSSParityPair.xStab`, `PaperLib.QuantumInformation.CSSParityPair.zStab`, `PaperLib.QuantumInformation.CSSParityPair.StabilizedState`, `PaperLib.QuantumInformation.CSSParityPair.commutatorOp_xStab_zStab_eq_zero`: stabilizer generators as multi-qubit Pauli operators on `QubitSpace n` and their pairwise commutation.
- `PaperLib.QuantumInformation.inRowSpace`, `PaperLib.QuantumInformation.CSSParityPair.zSyndrome`, `PaperLib.QuantumInformation.CSSParityPair.xSyndrome`, `PaperLib.QuantumInformation.CSSParityPair.ZEquiv`, `PaperLib.QuantumInformation.CSSParityPair.XEquiv`, `PaperLib.QuantumInformation.CSSParityPair.pauliStringZ_toOp_eq_of_zEquiv`: binary row spaces, error syndromes, stabilizer equivalence, and codespace invariance under stabilizer-equivalent operators.
- `PaperLib.QuantumInformation.vecWeight`, `PaperLib.QuantumInformation.CSSParityPair.IsLogicalZ`, `PaperLib.QuantumInformation.CSSParityPair.IsLogicalX`, `PaperLib.QuantumInformation.CSSParityPair.zDist`, `PaperLib.QuantumInformation.CSSParityPair.xDist`, `PaperLib.QuantumInformation.CSSParityPair.zEquiv_of_zSyndrome_eq_of_add_lt`, `PaperLib.QuantumInformation.CSSParityPair.zEquiv_of_zSyndrome_eq_of_le_half_dist`: Hamming weight, nontrivial logical operators, minimum distances, and bounded-distance CSS decoding.
- `PaperLib.QuantumInformation.steane7Pair`, `PaperLib.QuantumInformation.steane7Pair_isCSS`, `PaperLib.QuantumInformation.steane7LogicalZ`, `PaperLib.QuantumInformation.steane7Pair_zDist`: `[[7, 1, 3]]` Steane CSS code witness.

**Literature-linked results**

- *theorem, exact match* — Commutativity of X and Z stabilizer generators from H_X H_Zᵀ = 0, codespace invariance under stabilizer-equivalent errors, and bounded-distance syndrome decoding up to ⌊(d - 1)/2⌋. (4 declarations; Calderbank & Shor 1996)
- *theorem, exact match* — CSS orthogonality, Z-distance 3, and single-qubit phase-error correction for Steane's [[7, 1, 3]] code. (4 declarations; Steane 1996)

**Sources**: [Calderbank & Shor 1996](https://doi.org/10.1103/physreva.54.1098), *Good quantum error-correcting codes exist*; [Steane 1996](https://doi.org/10.1098/rspa.1996.0136), *Multiple-particle interference and quantum error correction*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*


### Hypergraph-Product and Generalized-Bicycle CSS Code Constructions

`PaperLib.InformationTheory.Quantum.CSSProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/CSSProduct.lean) · 34 public theorems · 5 definitions · 709 lines

This module develops algebraic product constructions for Calderbank–Shor–Steane (CSS) codes and concrete small-block CSS code witnesses on top of `PaperLib.InformationTheory.QuantumCode.CSSCode`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Hypergraph-product matrices** (Tillich–Zémor): defines `PaperLib.InformationTheory.hypergraphProdLeft`, `PaperLib.InformationTheory.hypergraphProdRight`, and `PaperLib.InformationTheory.hypergraphProdRightSigned`, proves $H_X H_{Z,\mathrm{signed}}^\top = 0$ over arbitrary commutative rings, $H_X H_Z^\top = 0$ in characteristic `2`, and CSS pair validity over `ZMod 2`.
2. **Generalized bicycle matrices** (Kovalev–Pryadko; Panteleev–Kalachev): for commuting square matrices $A B = B A$ over an arbitrary ring, proves $H_X H_{Z,\mathrm{signed}}^\top = 0$ for $H_X = [A \mid B]$ and $H_{Z,\mathrm{signed}} = [-B^\top \mid A^\top]$, $H_X H_Z^\top = 0$ for $H_Z = [B^\top \mid A^\top]$ in characteristic `2`, CSS pair validity over `ZMod 2`, transpose-conjugation Hamming distance symmetry, the classical minimum-distance lower bound on `cssWeightMinDist`, specialization to abelian-group circulant matrices, and a concrete commuting circulant witness showing strictness over the rectangular $A B^\top = B A^\top$ block-swap condition.
3. **Rectangular transpose-commuting block-swap matrices**: for rectangular matrices satisfying $A B^\top = B A^\top$ over an arbitrary ring, proves orthogonality of $[A \mid B]$ against $[-B \mid A]$ (and $[B \mid A]$ in characteristic `2`), CSS pair validity over `ZMod 2`, block-swap Hamming distance symmetry, and the classical minimum-distance lower bound.
4. **Concrete CSS code witnesses**: certifies the $[[4, 2, 2]]$ CSS code and the $[[7, 1, 3]]$ Steane code (reusing `InformationTheory.fourTwoTwoParityCheck` and `InformationTheory.steaneParityCheck` from `PaperLib.InformationTheory.Coding.CSSCode`), establishing both `cssWeightMinDist` and pairwise logical-coset `cssMinDist`.

**Main definitions**

- `PaperLib.InformationTheory.hypergraphProdLeft`: left Tillich–Zémor hypergraph-product parity-check matrix `[H₁ ⊗ I_{n₂} | I_{m₁} ⊗ H₂ᵀ]`.
- `PaperLib.InformationTheory.hypergraphProdRight`: unsigned right hypergraph-product parity-check matrix `[I_{n₁} ⊗ H₂ | H₁ᵀ ⊗ I_{m₂}]`.
- `PaperLib.InformationTheory.hypergraphProdRightSigned`: signed right hypergraph-product parity-check matrix `[I_{n₁} ⊗ H₂ | -(H₁ᵀ ⊗ I_{m₂})]` over general rings.
- `PaperLib.InformationTheory.cssFourTwoTwoCode`: the `[4, 3, 2]` binary single-parity-check code underlying the self-orthogonal $[[4, 2, 2]]$ CSS code.
- `PaperLib.InformationTheory.steaneCode`: the `[7, 4, 3]` binary Hamming code underlying the $[[7, 1, 3]]$ Steane CSS code.

**Main results**

- `PaperLib.InformationTheory.hypergraphProdLeft_mul_transpose_hypergraphProdRightSigned`, `PaperLib.InformationTheory.hypergraphProdLeft_mul_transpose_hypergraphProdRight`, `PaperLib.InformationTheory.isCSSPair_checkedBy_hypergraphProd`: orthogonality and CSS-pair validity of hypergraph-product parity-check matrices.
- `PaperLib.InformationTheory.generalizedBicycleSigned_mul_transpose_eq_zero`, `PaperLib.InformationTheory.generalizedBicycle_mul_transpose_eq_zero`, `PaperLib.InformationTheory.isCSSPair_checkedBy_generalizedBicycle`, `PaperLib.InformationTheory.hammingMinDist_fromCols_transpose_swap`, `PaperLib.InformationTheory.hammingMinDist_le_cssWeightMinDist_generalizedBicycle`, `PaperLib.InformationTheory.isCSSPair_checkedBy_generalizedBicycle_circulant`, `PaperLib.InformationTheory.hammingMinDist_le_cssWeightMinDist_generalizedBicycle_circulant`, `PaperLib.InformationTheory.exists_commuting_circulant_mul_transpose_ne`: orthogonality, CSS-pair validity, transpose-conjugation distance symmetry, circulant specialization, and separation witness for generalized bicycle codes.
- `PaperLib.InformationTheory.blockSwapSigned_mul_transpose_eq_zero`, `PaperLib.InformationTheory.blockSwap_mul_transpose_eq_zero`, `PaperLib.InformationTheory.isCSSPair_checkedBy_blockSwap`, `PaperLib.InformationTheory.hammingMinDist_fromCols_swap`, `PaperLib.InformationTheory.hammingMinDist_le_cssWeightMinDist_blockSwap`: orthogonality, CSS-pair validity, block-swap distance symmetry, and classical minimum-distance lower bound for rectangular transpose-commuting pairs `A * Bᵀ = B * Aᵀ`.
- `PaperLib.InformationTheory.isCSSPair_cssFourTwoTwoCode`, `PaperLib.InformationTheory.cssLogicalDim_cssFourTwoTwoCode`, `PaperLib.InformationTheory.cssWeightMinDist_cssFourTwoTwoCode`, `PaperLib.InformationTheory.cssMinDist_cssFourTwoTwoCode`, `PaperLib.InformationTheory.isCSSPair_steaneCode`, `PaperLib.InformationTheory.cssLogicalDim_steaneCode`, `PaperLib.InformationTheory.cssWeightMinDist_steaneCode`, `PaperLib.InformationTheory.cssMinDist_steaneCode`: exact parameters and distances of the $[[4, 2, 2]]$ and Steane $[[7, 1, 3]]$ CSS codes.

**Sources**: [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [Tillich & Zémor 2014](https://doi.org/10.1109/tit.2013.2292061), *Quantum LDPC Codes With Positive Rate and Minimum Distance Proportional to the Square Root of the Blocklength*; [Kovalev & Pryadko 2013](https://doi.org/10.1103/physreva.88.012311), *Quantum Kronecker sum-product low-density parity-check codes with finite rate*; [Panteleev & Kalachev 2021](https://doi.org/10.22331/q-2021-11-22-585), *Degenerate Quantum LDPC Codes With Good Finite Length Performance*; [Steane 1996](https://doi.org/10.1098/rspa.1996.0136), *Multiple-particle interference and quantum error correction*


### Projective Unitary Symmetries, Quantum Channels, and Bosonic Weyl Representations

`PaperLib.InformationTheory.Quantum.Channel.SchrodingerWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/Channel/SchrodingerWeyl.lean) · 61 public theorems · 38 definitions · 1,485 lines

This module bridges infinite-dimensional Hilbert-space quantum mechanics with finite-mode symplectic phase-space Gaussian quantum information:

1. `PaperLib.QuantumInformation.ProjectiveUnitaryRep`: projective unitary group representations $U(g_2) U(g_1) = \omega(g_1, g_2) U(g_2 g_1)$ on complete complex Hilbert spaces, proving phase cancellation on Schrödinger trace-class conjugation $\mathcal{U}_g(\rho) = U(g)\rho U(g)^\dagger$ and Heisenberg observable conjugation $\mathcal{U}_g^\dagger(K) = U(g)^\dagger K U(g)$.
2. `PaperLib.QuantumInformation.TraceClassChannel`: heterogeneous completely positive, trace-preserving (CPTP) bounded linear maps between `PaperLib.OperatorIdeal.TraceClassEnd HA` and `PaperLib.OperatorIdeal.TraceClassEnd HB`, proving singular-value rank-one density/extensionality on `TraceClassEnd`, Riesz construction of the Heisenberg dual $\mathcal{E}^\dagger : \mathcal{B}(H_B) \to \mathcal{B}(H_A)$, full Schrödinger–Heisenberg trace duality, unitality, functoriality, and symmetry covariance equivalences.
3. `PaperLib.QuantumInformation.BosonicWeylRep`: canonical commutation relations in Weyl displacement form on an arbitrary complete complex Hilbert space $H$, coherent states, Hilbert-space Gaussian states, homogeneous and inhomogeneous Gaussian unitaries, symplectic phase-space homomorphism induced by projective Gaussian symmetry representations, and Hilbert-space bosonic Gaussian channels.
4. `PaperLib.QuantumInformation.schrodingerWeylRep`: concrete constructive realization of `BosonicWeylRep` on $L^2(\mathbb{R}^\mu)$ for every finite mode index set `μ`.

**Main declarations**

- `PaperLib.QuantumInformation.ProjectiveUnitaryRep`, `ProjectiveUnitaryRep.actTraceClass`, `ProjectiveUnitaryRep.actTraceClass_one`, `ProjectiveUnitaryRep.actTraceClass_mul`.
- `PaperLib.QuantumInformation.traceClassEnd_ext_of_rankOne`, `PaperLib.QuantumInformation.TraceClassChannel`, `TraceClassChannel.dualOp`, `TraceClassChannel.trace_mulLeft_apply`, `TraceClassChannel.IsCovariant`, `TraceClassChannel.isCovariant_iff_conj_eq`, `TraceClassChannel.isCovariant_iff_dualOp`.
- `PaperLib.QuantumInformation.BosonicWeylRep`, `BosonicWeylRep.disp_injective`, `BosonicWeylRep.IsGaussianState`, `BosonicWeylRep.IsSymplecticGaussianUnitary`, `BosonicWeylRep.symplecticPhaseRepOfProjective`, `PaperLib.QuantumInformation.IsBosonicGaussianChannel`.
- `PaperLib.QuantumInformation.SchrodingerSpace`, `PaperLib.QuantumInformation.schrodingerWeylRep`, `PaperLib.QuantumInformation.exists_bosonicWeylRep`.

**Literature-linked results**

- *theorem, close match* — Projective unitary symmetries, trace-class channels, abstract bosonic Weyl CCR reps, and concrete L²(ℝ^μ) Schrödinger realization. (38 declarations; Holevo 2012; Caruso, Eisert, Giovannetti & Holevo 2008; Serafini 2017)
- *theorem, close match* — Trace-class Heisenberg duality, Stone–von Neumann uniqueness of Gaussian state/unitary covariance data, and L² Schrödinger Weyl existence. (11 declarations; Holevo 2012; Caruso, Eisert, Giovannetti & Holevo 2008; Serafini 2017; Stinespring 1955)

**Sources**: Holevo 2012, *Quantum Systems, Channels, Information: A Mathematical Introduction*; Serafini 2017, *Quantum Continuous Variables: A Primer of Theoretical Methods*; Heinosaari & Ziman 2012, *The Mathematical Language of Quantum Theory: From Uncertainty to Entanglement*; [Caruso, Eisert, Giovannetti & Holevo 2008](https://doi.org/10.1088/1367-2630/10/8/083030), *Multi-mode bosonic Gaussian channels*; [Stinespring 1955](https://doi.org/10.1090/s0002-9939-1955-0069403-4), *Positive functions on C*-algebras*; [Braunstein & van Loock 2005](https://doi.org/10.1103/revmodphys.77.513), *Quantum information with continuous variables*


### Diamond Norm, Trace Distance, Helstrom Discrimination, and Fuchs–van de Graaf Bridges

`PaperLib.InformationTheory.Quantum.ChannelInterop.DiamondTraceBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/ChannelInterop/DiamondTraceBridge.lean) · 32 public theorems · 4 definitions · 1,155 lines

This module establishes finite-dimensional cross-stack interoperability bridges between `PaperLib.QuantumChannel.diamondNorm`, `Matrix.traceNorm`, `Matrix.schattenNorm`, `Matrix.traceDist`, `QuantumInformation.traceDistance`, `Matrix.helstromProjector`, `Matrix.rootFidelity`, and `Matrix.quantumFidelity` under standard Lean axioms:

1. **Cross-stack Schatten-1, Kronecker, and Hilbert-space trace-distance bridges**: `schattenNorm_one_eq_traceNorm`, `traceDist_eq_half_traceNorm_sub`, `schattenNorm_one_kronecker`, `traceNorm_kronecker`, `traceNorm_mul_le_opNorm_mul`, `traceNorm_mul_le_mul_opNorm`, and `traceDistance_eq_traceDist_toMatrix`.
2. **Helstrom optimal two-state POVM discrimination**: `helstromSuccessProb`, `bddAbove_helstromSuccessProb_set`, `helstromSuccessProb_le_half_add_half_traceDist`, `helstromSuccessProb_helstromProjector`, and `traceDistance_helstrom_variational_eq`.
3. **CPTP trace-distance contractivity and Heisenberg Russo–Dye operator-norm contraction**: `traceNorm_map_le_of_isCPTP`, `cptp_contracts_traceDistance`, `isQuantumChannel_contracts_traceDist`, `krausApply_contracts_traceDistance`, and `opNorm_adjointMap_le_of_isCPTP`.
4. **General ancilla stabilization, composition submultiplicativity, and tensor multiplicativity**: `traceNorm_tensorId_le_diamondNorm_mul_general`, `traceDist_tensorId_le_diamondNorm_mul`, `diamondNorm_comp_le_mul`, `channelTensor`, `isCompletelyPositive_channelTensor`, `isTracePreserving_channelTensor`, `isCPTP_channelTensor`, `diamondNorm_submultiplicative_tensor`, and `diamondNorm_channelTensor_eq_mul`.
5. **Fuchs–van de Graaf fidelity–trace-distance sandwich and qubit sharpness witnesses**: `fuchsVanDeGraaf_fidelity_traceDist_sandwich`, `fuchsVanDeGraaf_rootFidelity_bounds`, and `traceDist_tensorId_cptp_le`.

**Main declarations**

- `PaperLib.InformationTheory.Quantum.ChannelInterop.schattenNorm_one_eq_traceNorm`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.traceNorm_kronecker`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.traceDistance_eq_traceDist_toMatrix`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.helstromSuccessProb`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.bddAbove_helstromSuccessProb_set`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.traceDistance_helstrom_variational_eq`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.cptp_contracts_traceDistance`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.krausApply_contracts_traceDistance`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.opNorm_adjointMap_le_of_isCPTP`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.traceNorm_tensorId_le_diamondNorm_mul_general`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.diamondNorm_comp_le_mul`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.channelTensor`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.diamondNorm_submultiplicative_tensor`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.diamondNorm_channelTensor_eq_mul`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.fuchsVanDeGraaf_fidelity_traceDist_sandwich`

**Literature-linked results**

- *theorem, exact match* — Defines two-state Helstrom POVM success probability and Kronecker tensor products of quantum superoperators. (2 declarations; Helstrom 1969; Kitaev 1997; Watrous 2018)
- *theorem, exact match* — Proves Helstrom's two-state discrimination theorem, CPTP trace-distance contractivity, diamond norm composition submultiplicativity and tensor stability, and Fuchs–van de Graaf bounds. (32 declarations; Helstrom 1969; Kitaev 1997; Fuchs & van de Graaf 1999; Russo & Dye 1966)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Nielsen & Chuang 2000](https://zbmath.org/?q=an:1049.81015), *Quantum Computation and Quantum Information*; [Helstrom 1969](https://doi.org/10.1007/bf01007479), *Quantum detection and estimation theory*; [Kitaev 1997](https://doi.org/10.1070/rm1997v052n06abeh002155), *Quantum computations: algorithms and error correction*; [Fuchs & van de Graaf 1999](https://doi.org/10.1109/18.761271), *Cryptographic distinguishability measures for quantum-mechanical states*; [Russo & Dye 1966](https://doi.org/10.1215/s0012-7094-66-03346-1), *A note on unitary operators in C*-algebras*; [Stinespring 1955](https://doi.org/10.1090/s0002-9939-1955-0069403-4), *Positive functions on C*-algebras*


### Von Neumann Entropy, Umegaki Relative Entropy, Holevo's Bound, and Fannes–Audenaert Continuity

`PaperLib.InformationTheory.Quantum.ChannelInterop.EntropyHolevoBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/ChannelInterop/EntropyHolevoBridge.lean) · 27 public theorems · 6 definitions · 1,376 lines

This module establishes finite-dimensional cross-stack interoperability bridges between Hilbert-space density operators (`QuantumInformation.IsDensityOperator`), matrix von Neumann and Umegaki entropies (`Matrix.vonNeumannEntropy`, `Matrix.relativeEntropy`), CPTP quantum channels (`PaperLib.QuantumChannel.IsCPTP`, `Matrix.krausChannel`, `stinespringChannel`), accessible information (`Matrix.accessibleInfo`), and discrete classical Shannon/KL theory (`PMF`, `pmfShannonEntropyReal`, `InformationTheory.klDiv`, `InformationTheory.pmfTVDist`) under standard Lean axioms:

1. **Hilbert-space von Neumann entropy and classical PMF diagonal reduction**: `hilbertVonNeumannEntropy`, `hilbertVonNeumannEntropy_eq_toMatrix`, `hilbertVonNeumannEntropy_linearIsometryEquiv_conj`, `isDensityMatrix_toMatrix_of_isDensityOperator`, `hilbertVonNeumannEntropy_nonneg`, `hilbertVonNeumannEntropy_le_log_finrank`, `hilbertVonNeumannEntropy_concave_sum`, `diagonalOfPMF`, `isDensityMatrix_diagonalOfPMF`, `vonNeumannEntropy_diagonalOfPMF_eq_shannon`, and `relativeEntropy_diagonalOfPMF`.
2. **Klein's inequality, Umegaki faithfulness, and Lindblad–Uhlmann CPTP monotonicity**: `vonNeumannEntropy_klein_umegaki_nonneg`, `partialTraceRight_monotonicity_relativeEntropy`, and `cptp_monotonicity_relativeEntropy`.
3. **POVM measurement channels, quantum Pinsker inequality, and Holevo's accessible-information bound**: `povmMeasureChannel`, `isCPTP_povmMeasureChannel`, `povmBornPMF`, `povmMeasureChannel_eq_diagonalOfPMF_povmBornPMF`, `quantum_pinsker_traceDist_sq_le`, `holevoChi`, `holevoChi_nonneg`, and `accessibleInfo_le_holevoChi`.
4. **Bipartite subadditivity and the Araki–Lieb triangle inequality**: `vonNeumannEntropy_subadditivity_arakiLieb`.
5. **Mirsky spectral reduction, quantum Fannes–Audenaert continuity, and qubit witnesses**: `eigenvaluePMF`, `vonNeumannEntropy_eq_shannon_eigenvaluePMF`, `pmfTVDist_eigenvaluePMF_le_traceDist`, `abs_vonNeumannEntropy_sub_le_spectral_fannesAudenaert`, and `abs_vonNeumannEntropy_sub_le_fannesAudenaert`.

**Main declarations**

- `PaperLib.InformationTheory.Quantum.ChannelInterop.hilbertVonNeumannEntropy`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.hilbertVonNeumannEntropy_eq_toMatrix`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.diagonalOfPMF`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.vonNeumannEntropy_diagonalOfPMF_eq_shannon`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.relativeEntropy_diagonalOfPMF`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.vonNeumannEntropy_klein_umegaki_nonneg`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.cptp_monotonicity_relativeEntropy`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.povmMeasureChannel`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.quantum_pinsker_traceDist_sq_le`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.holevoChi`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.accessibleInfo_le_holevoChi`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.vonNeumannEntropy_subadditivity_arakiLieb`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.eigenvaluePMF`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.pmfTVDist_eigenvaluePMF_le_traceDist`
- `PaperLib.InformationTheory.Quantum.ChannelInterop.abs_vonNeumannEntropy_sub_le_fannesAudenaert`

**Literature-linked results**

- *theorem, exact match* — Defines basis-independent Hilbert-space von Neumann entropy, canonical diagonal density embedding of PMFs, POVM measurement channels, and the Holevo chi-quantity. (6 declarations; Holevo 1973; Umegaki 1962; Watrous 2018)
- *theorem, exact match* — Proves diagonal reductions, Klein/Umegaki positivity, Lindblad–Uhlmann relative entropy monotonicity, quantum Pinsker, Holevo's accessible-information theorem, Araki–Lieb, and Fannes–Audenaert continuity. (27 declarations; Holevo 1973; Lindblad 1975; Uhlmann 1976; Araki & Lieb 1970)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Nielsen & Chuang 2000](https://zbmath.org/?q=an:1049.81015), *Quantum Computation and Quantum Information*; [Holevo 1973](https://zbmath.org/?q=an%3A0317.94003), *Some estimates for the amount of information transmittable by a quantum communication channel*; [Umegaki 1962](https://doi.org/10.2996/kmj/1138844604), *Conditional expectation in an operator algebra. IV. Entropy and information*; [Lindblad 1975](https://doi.org/10.1007/bf01609396), *Completely positive maps and entropy inequalities*; [Uhlmann 1976](https://doi.org/10.1016/0034-4877(76)90060-4), *The “transition probability” in the state space of a *-algebra*; [Araki & Lieb 1970](https://doi.org/10.1007/bf01646092), *Entropy inequalities*; [Audenaert 2007](https://doi.org/10.1088/1751-8113/40/28/s18), *A sharp continuity estimate for the von Neumann entropy*; [Fannes 1973](https://doi.org/10.1007/bf01646490), *A continuity property of the entropy density for spin lattice systems*; [Shirokov 2017](https://doi.org/10.1063/1.4987135), *Tight uniform continuity bounds for the quantum conditional mutual information, for the Holevo quantity, and for capacities of quantum channels*


### Quantum Channel Constructors, Trace-Distance Contraction, and Choi–Kraus–Stinespring Equivalence

`PaperLib.InformationTheory.Quantum.ChannelMaps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/ChannelMaps.lean) · 67 public theorems · 9 definitions · 1,189 lines

This module extends the finite-dimensional quantum channel theory of `PaperLib.InformationTheory.QuantumEntropy.QuantumChannels` and the quantum trace distance of `PaperLib.InformationTheory.QuantumEntropy.Fidelity` with:

1. **Trace-distance invariance, block-diagonal, Kronecker, and contraction laws**: reindexing invariance (`Matrix.traceDist_submatrix_equiv`), diagonal and block-diagonal $\ell^1$ identities (`Matrix.schattenNorm_one_diagonal`, `Matrix.traceDist_diagonal`, `Matrix.schattenNorm_one_sum_single_kronecker`, `Matrix.traceDist_sum_single_kronecker`, `Matrix.traceDist_sum_smul_single_kronecker`), Kronecker multiplicativity and tensor stability (`Matrix.schattenNorm_one_kronecker`, `Matrix.IsDensityMatrix.traceDist_kronecker_left`, `Matrix.IsDensityMatrix.traceDist_kronecker_right`), equality with the $\gamma = 1$ hockey-stick divergence (`Matrix.IsHermitian.traceDist_eq_hockeyStickDiv_one`), and contractivity under quantum channels (`Matrix.IsQuantumChannel.traceDist_le`, `Matrix.IsQuantumChannel.traceDist_le_of_isDensityMatrix`).
2. **Canonical quantum maps and CPTP closure**: computational-basis dephasing (`Matrix.dephaseLinearMap`), right tensor amplification `ℰ ⊗ id_p` (`Matrix.amplifyRight`), Kronecker and partial-trace compatibility of `Matrix.idTensorMap` (`id_p ⊗ Φ`), partial-trace linear maps (`Matrix.partialTraceRightMap`, `Matrix.partialTraceLeftMap`), coherent classical copying (`Matrix.classicalCopyIsometry`, `Matrix.classicalCopyLinearMap`), quantum instruments (`Matrix.quantumInstrument`), and constant-state replacement channels (`Matrix.replaceChannel`).
3. **Choi–Kraus–Stinespring characterizations for `Matrix.IsQuantumChannel`**: lifting via `Matrix.cstarConj` to `CStarMatrix`, C⋆-algebraic complete positivity (`Matrix.isCompletelyPositiveMap_iff_cstar`), Choi-matrix positivity (`Matrix.isCompletelyPositiveMap_iff_choiMatrix_nonneg`), Kraus decompositions (`Matrix.isCompletelyPositiveMap_iff_exists_kraus_prod`, `Matrix.isQuantumChannel_iff_exists_kraus_prod`, `Matrix.isQuantumChannel_iff_exists_fin_kraus`), Stinespring isometric dilations (`Matrix.isQuantumChannel_iff_exists_stinespring`), and the four-way equivalence `Matrix.isQuantumChannel_tfae`.

**Public declarations** (extracted from source; the module docstring lists none)

`traceDist_submatrix_equiv`, `schattenNorm_one_diagonal`, `traceDist_diagonal`, `traceDist_diagonal_ofReal`, `schattenNorm_one_sum_single_kronecker`, `traceDist_sum_single_kronecker`, `traceDist_sum_smul_single_kronecker`, `schattenNorm_one_kronecker`, `IsDensityMatrix.traceDist_kronecker_left`, `IsDensityMatrix.traceDist_kronecker_right`, `IsHermitian.traceDist_eq_hockeyStickDiv_one`, `IsQuantumChannel.traceDist_le`, `IsQuantumChannel.traceDist_le_of_isDensityMatrix`, `dephaseLinearMap`, `dephaseLinearMap_def`, `dephaseLinearMap_apply`, `dephaseLinearMap_apply_entry`, `dephaseLinearMap_diagonal`, `isTracePreservingMap_dephaseLinearMap`, `isQuantumChannel_dephaseLinearMap`, `amplifyRight`, `amplifyRight_def`, `amplifyRight_apply`, `amplifyRight_id`, `amplifyRight_comp`, `partialTraceRight_amplifyRight`, `amplifyRight_kronecker`, `partialTraceLeft_amplifyRight`, `IsTracePreservingMap.amplifyRight`, `IsCompletelyPositiveMap.amplifyRight`, `IsQuantumChannel.amplifyRight`, `idTensorMap_kronecker`, `partialTraceRight_idTensorMap`, `partialTraceLeft_idTensorMap`, `IsCompletelyPositiveMap.idTensorMap`, `IsQuantumChannel.idTensorMap`, `partialTraceRightMap`, `partialTraceRightMap_def`, `partialTraceRightMap_apply`, `partialTraceLeftMap` …

**Literature-linked results**

- *theorem, exact match* — Proves trace-distance contraction and block-diagonal identities, dephasing and tensor amplification channels, and the full Choi–Kraus–Stinespring characterization of quantum channels. (12 declarations; Choi 1975; Stinespring 1955; Watrous 2018; Nielsen & Chuang 2000)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Nielsen & Chuang 2000](https://zbmath.org/?q=an:1049.81015), *Quantum Computation and Quantum Information*; [Choi 1975](https://doi.org/10.1016/0024-3795(75)90075-0), *Completely positive linear maps on complex matrices*; [Stinespring 1955](https://doi.org/10.1090/s0002-9939-1955-0069403-4), *Positive functions on C*-algebras*


### Classical Shadows of Quantum States via Random Stabilizer Measurements

`PaperLib.InformationTheory.Quantum.ClassicalShadow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/ClassicalShadow.lean) · 10 public theorems · 6 definitions · 777 lines

This module formalizes the classical shadow trace-estimation theorem of Huang, Kueng, and Preskill (2020) for `n`-qubit quantum states from first principles:

- **Random stabilizer measurement** (`PaperLib.Quantum.randomStabMeasurement`): choosing a uniformly random Lagrangian subspace `L` and measuring in its orthonormal stabilizer basis `stabPOVM L`, yielding a classical distribution over `StabState n`.
- **Single-shot estimator** (`PaperLib.Quantum.shadowSingleShot`): `d'(A, s) = Re Tr(A ((2^n + 1) P_s - 1))`, proved unbiased (`E[d'(A, S)] = Re Tr(A ρ)`) with variance bounded by `3 ‖A‖_F²` via the stabilizer 2- and 3-design trace identities.
- **Median-of-means classical shadow estimator** (`PaperLib.Quantum.shadowEstimator`): given `T = K * M` independent copies of `randomStabMeasurement ρ`, the deterministic median-of- means estimator achieves `|d(A, s) - Re Tr(A ρ)| ≤ ε` with probability at least `1 - δ` for every Hermitian observable `A` with `‖A‖_F² ≤ a`, where `T = O(a log(1/δ) / ε²)` and `log₂ |supp(S)| ≤ T * (n + n * (n + 3) / 2) = O(T n²)`.

**Main definitions**

- `PaperLib.Quantum.randomStabMeasurement`: the random stabilizer measurement PMF on `StabState n`.
- `PaperLib.Quantum.shadowSingleShot`: single-copy unbiased trace estimator `d'(A, s)`.
- `PaperLib.Quantum.shadowBlocks`, `PaperLib.Quantum.shadowBlockSize`, `PaperLib.Quantum.shadowCopies`: explicit sample-complexity parameters `K, M, T = K * M`.
- `PaperLib.Quantum.shadowEstimator`: deterministic median-of-means estimator `d(A, s)`.

**Main results**

- `PaperLib.Quantum.shadowSingleShot_expectation`: `E[d'(A, S)] = Re Tr(A ρ)`.
- `PaperLib.Quantum.shadowSingleShot_variance_le`: `Var(d'(A, S)) ≤ 3 ‖A‖_F²`.
- `PaperLib.Quantum.classical_shadow_trace_estimation`: Huang–Kueng–Preskill classical shadow trace estimation theorem with explicit constants and `O(T n²)` bit-representation bound.

**Sources**: [Huang, Kueng & Preskill 2020](https://doi.org/10.1038/s41567-020-0932-7), *Predicting many properties of a quantum system from very few measurements*


### Multi-Qudit Pauli Groups, Clifford Normalizers, and Magic State Injection

`PaperLib.InformationTheory.Quantum.CliffordNormalizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/CliffordNormalizer.lean) · 60 public theorems · 16 definitions · 1,126 lines

Develops multi-qudit Weyl-Heisenberg operators, the `n`-qudit Pauli and Clifford normalizer groups `quditPauliGroupZMod`, `quditCliffordGroup`, and `qubitCliffordGroup`, concrete single- and two-qubit gates (`H`, `S`, `T`, `CNOT`, magic state `|T⟩`), explicit Clifford conjugation laws, non-Cliffordness `T ∉ qubitCliffordGroup (Fin 1)`, and magic-state `T`-gate injection.

**Main declarations**

- `QuantumCode.quditWeylOp`, `QuantumCode.quditWeylUnitary`, `QuantumCode.quditPauliGroupZMod`, `QuantumCode.quditCliffordGroup`, `QuantumCode.qubitCliffordGroup`: multi-qudit Weyl operators, generalized Pauli groups, and Clifford normalizer groups inside the unitary group.
- `QuantumCode.hadamardGate2`, `QuantumCode.phaseSGate2`, `QuantumCode.tGate2`, `QuantumCode.plusState2`, `QuantumCode.magicTState2`, `QuantumCode.cnotGate2`, `QuantumCode.kron2`, `QuantumCode.reindexFin1Equiv`, `QuantumCode.liftFin1Unitary`, `QuantumCode.reindexFin2Equiv`, `QuantumCode.liftFin2Unitary`: standard single- and two-qubit quantum gates, magic resource state `|T⟩`, and unitary embedding lifts.
- `QuantumCode.quditPhase_mulVec_single`, `QuantumCode.quditShift_mulVec_single`, `QuantumCode.quditPhase_mul_quditShift`, `QuantumCode.quditShift_and_quditPhase_pow`, `QuantumCode.pauliX_eq_quditShift`, `QuantumCode.pauliZ_eq_quditPhase`, `QuantumCode.pauliZ_mul_pauliX`, `QuantumCode.quditWeylUnitary_mem_quditPauliGroupZMod`, `QuantumCode.quditWeylOp_mul_comm`: qudit Weyl-Heisenberg actions and commutation relations.
- `QuantumCode.hadamardGate2_mem_qubitCliffordGroup`, `QuantumCode.phaseSGate2_mem_qubitCliffordGroup`, `QuantumCode.cnotGate2_mem_qubitCliffordGroup`, `QuantumCode.tGate2_not_mem_qubitCliffordGroup`, `QuantumCode.magicTState2_norm_sq`, `QuantumCode.cnotGate2_magicTState2_outcome_zero`, `QuantumCode.cnotGate2_magicTState2_outcome_one`: Clifford membership of `H, S, CNOT`, non-Cliffordness of `T`, and deterministic post-measurement correctness of magic-state injection.

**Literature-linked results**

- *theorem, exact match* — Defines multi-qudit generalized Pauli groups over ZMod d and finite-dimensional Clifford normalizer groups. (3 declarations; Gottesman 1997; Nielsen & Chuang 2000)
- *theorem, exact match* — Proves Weyl–Heisenberg commutation, {H, S, CNOT} membership and T non-membership in the Clifford normalizer group, and magic-state T-gate injection via postselection. (12 declarations; Gottesman 1997; Nielsen & Chuang 2000)

**Sources**: [Nielsen & Chuang 2000](https://zbmath.org/?q=an:1049.81015), *Quantum Computation and Quantum Information*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Gottesman 1997](https://doi.org/10.48550/arxiv.quant-ph/9705052), *Stabilizer Codes and Quantum Error Correction*


### Two-Qubit Pure-State Concurrence, Spin-Flip Conjugation, and Linear Entropy

`PaperLib.InformationTheory.Quantum.Concurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/Concurrence.lean) · 40 public theorems · 7 definitions · 574 lines

This module formalizes Wootters' (1998) pure-state concurrence for two-qubit quantum states, connecting the anti-unitary spin-flip expectation amplitude with the determinant, purity, and linear entropy of the single-qubit reduced density matrices, as well as product-state and maximally entangled characterizations and local unitary invariance.

**Main declarations**

- `QuantumInformation.twoQubitConj`, `QuantumInformation.twoQubitConj_def`, `QuantumInformation.twoQubitConj_apply`, `QuantumInformation.twoQubitConj_symm`, `QuantumInformation.twoQubitConj_twoQubitConj`, `QuantumInformation.inner_twoQubitConj`.
- `QuantumInformation.twoQubitSpinFlip`, `QuantumInformation.twoQubitSpinFlip_def`, `QuantumInformation.twoQubitSpinFlip_apply`, `QuantumInformation.twoQubitSpinFlip_symm`, `QuantumInformation.twoQubitSpinFlip_twoQubitSpinFlip`.
- `QuantumInformation.twoQubitSpinFlipAmplitude`, `QuantumInformation.twoQubitSpinFlipAmplitude_def`, `QuantumInformation.twoQubitSpinFlipAmplitude_apply`, `QuantumInformation.twoQubitSpinFlipAmplitude_eq`, `QuantumInformation.inner_twoQubitSpinFlip_left`.
- `QuantumInformation.twoQubitConcurrence`, `QuantumInformation.twoQubitConcurrence_def`, `QuantumInformation.twoQubitConcurrence_apply`, `QuantumInformation.twoQubitConcurrence_nonneg`, `QuantumInformation.twoQubitConcurrence_eq`.
- `QuantumInformation.twoQubitProdEquiv`, `QuantumInformation.twoQubitProdEquiv_def`, `QuantumInformation.twoQubitProdEquiv_apply`, `QuantumInformation.twoQubitProdEquiv_symm_apply`, `QuantumInformation.twoQubitSpaceEquiv`, `QuantumInformation.twoQubitSpaceEquiv_def`, `QuantumInformation.twoQubitSpaceEquiv_apply`, `QuantumInformation.twoQubitSpaceEquiv_symm_apply`, `QuantumInformation.qubitSpaceConcurrence`, `QuantumInformation.qubitSpaceConcurrence_def`, `QuantumInformation.qubitSpaceConcurrence_apply`, `QuantumInformation.qubitSpaceConcurrence_twoQubitSpaceEquiv`, `QuantumInformation.qubitSpaceConcurrence_nonneg`, `QuantumInformation.qubitSpaceConcurrence_le_one`.
- `QuantumInformation.twoQubitConcurrence_sq_eq_four_mul_det_partialTraceRight`, `QuantumInformation.twoQubitConcurrence_sq_add_two_mul_purity`, `QuantumInformation.twoQubitConcurrence_sq_eq_two_mul_linearEntropy`, `QuantumInformation.twoQubitConcurrence_sq_eq_two_mul_linearEntropy_left`, `QuantumInformation.twoQubitConcurrence_le_one`.
- `QuantumInformation.twoQubitConcurrence_tensor_eq_zero`, `QuantumInformation.twoQubitConcurrence_eq_zero_iff_exists_tensor`, `QuantumInformation.twoQubitConcurrence_eq_one_iff_partialTraceRight`, `QuantumInformation.twoQubitConcurrence_bellState`, `QuantumInformation.qubitSpaceConcurrence_twoQubitSingletState`, `QuantumInformation.qubitSpaceConcurrence_twoQubitTripletState`, `QuantumInformation.twoQubitConcurrence_kronecker_unitary`.

**Literature-linked results**

- *theorem, exact match* — Defines Wootters' two-qubit pure-state concurrence via spin-flip conjugation. (2 declarations; Wootters 1998)
- *theorem, exact match* — Proves the explicit determinant formula for two-qubit concurrence, exact conservation law C^2 + 2*purity = 2, product/maximal entanglement characterizations, and local unitary invariance. (10 declarations; Wootters 1998; Nielsen & Chuang 2000)

**Sources**: [Nielsen & Chuang 2000](https://zbmath.org/?q=an:1049.81015), *Quantum Computation and Quantum Information*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Wootters 1998](https://doi.org/10.1103/physrevlett.80.2245), *Entanglement of Formation of an Arbitrary State of Two Qubits*


### Conditional Quantum Entropy, Tripartite Marginals, and Classical-Quantum Bounds

`PaperLib.InformationTheory.Quantum.Conditional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/Conditional.lean) · 104 public theorems · 13 definitions · 1,475 lines

For finite-dimensional matrix algebras `Matrix m m 𝕜` over `[RCLike 𝕜]` (`ℝ` or `ℂ`), this module develops diagonal and Kronecker-product von Neumann entropy identities, conditional von Neumann entropy `S(A | B)_ρ`, tripartite reduced states and conditional quantum mutual information `I(A : B | C)_ρ`, the Umegaki relative-entropy representation `D(ρ ‖ ρ_A ⊗ₖ ρ_B) = I(A : B)_ρ`, classical-quantum ensembles (Holevo's χ identity, conditional mutual information decomposition, and the register dimension bound), and the classical diagonal bridge to Fano's inequality.

**Main declarations**

- **Diagonal & Kronecker**: `isDensityMatrix_diagonal_ofReal_iff`, `vonNeumannEntropy_diagonal_ofReal`, `IsHermitian.vonNeumannEntropy_kronecker`, `IsDensityMatrix.vonNeumannEntropy_kronecker`, `IsDensityMatrix.quantumMutualInfo_kronecker`.
- **Conditional entropy**: `condVonNeumannEntropy`, `condVonNeumannEntropyTwo`, `condVonNeumannEntropy_kronecker`, `quantumMutualInfo_eq_sub_condVonNeumannEntropy`, `IsDensityMatrix.condVonNeumannEntropy_le_left`, `IsDensityMatrix.condVonNeumannEntropyTwo_le_logb_card`.
- **Tripartite marginals & CMI**: `marginalAB`, `marginalAC`, `marginalBC`, `marginalA`, `marginalB`, `marginalC`, `condQuantumMutualInfo`, `condQuantumMutualInfoTwo`, `PosSemidef.condQuantumMutualInfo_nonneg`, `quantumMutualInfo_eq_add_condQuantumMutualInfo`, `quantumMutualInfo_prod_left_eq_add_condQuantumMutualInfo`, `condQuantumMutualInfo_comm`, `condQuantumMutualInfo_eq_condVonNeumannEntropy_sub`.
- **Relative entropy**: `PosSemidef.ker_kronecker_partialTrace_le`, `PosSemidef.relativeEntropy_eq_quantumMutualInfo`, `IsDensityMatrix.quantumMutualInfo_eq_toReal_relativeEntropy`.
- **Classical-quantum & Fano**: `classicalQuantumState`, `classicalTripartiteState`, `vonNeumannEntropy_classicalQuantumState`, `quantumMutualInfo_classicalQuantumState`, `condVonNeumannEntropy_classicalQuantumState`, `condQuantumMutualInfo_classicalQuantumState`, `IsDensityMatrix.condQuantumMutualInfoTwo_le_logb_card_of_classical`, `condVonNeumannEntropy_diagonal`, `condVonNeumannEntropyTwo_diagonal_le_fano`.

**Literature-linked results**

- *theorem, exact match* — Proves Kronecker additivity of von Neumann entropy, bipartite subadditivity S(A|B) &lt;= S(A), classical–quantum conditional mutual information identities, and quantum Fano bounds. (10 declarations; Lieb & Ruskai 1973; Araki & Lieb 1970; Cerf & Cleve 1997; Wilde 2011)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Nielsen & Chuang 2000](https://zbmath.org/?q=an:1049.81015), *Quantum Computation and Quantum Information*; [Lieb & Ruskai 1973](https://doi.org/10.1063/1.1666274), *Proof of the strong subadditivity of quantum-mechanical entropy*; [Araki & Lieb 1970](https://doi.org/10.1007/bf01646092), *Entropy inequalities*; [Cerf & Cleve 1997](https://doi.org/10.1103/physreva.56.1721), *Information-theoretic interpretation of quantum error-correcting codes*; [Wilde 2011](https://doi.org/10.48550/arxiv.1106.1445), *From Classical to Quantum Shannon Theory*


### Contextuality Scenarios, Extreme Probabilistic Models, Hypercycles, and KS Sets

`PaperLib.InformationTheory.Quantum.ContextualityScenario` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/ContextualityScenario.lean) · 103 public theorems · 12 definitions · 1,388 lines

This module develops the hypergraph framework for quantum contextuality scenarios on `Hypergraph V`:

1. **Contextuality scenarios and probabilistic models**: finite isolated-free hypergraphs with nonempty hyperedges (`Hypergraph.IsContextualityScenario`), normalized nonnegative assignments (`Hypergraph.IsProbabilisticModel`, `Hypergraph.probabilisticModels`), deterministic models (`Hypergraph.IsDeterministic`), Kochen–Specker colourability and uncolourability (`Hypergraph.IsKSColourable`, `Hypergraph.IsKSUncolourable`), and isomorphism invariance (`Hypergraph.Iso.isProbabilisticModel_comp`, `Hypergraph.Iso.isKSColourable_iff`, `Hypergraph.Iso.isKSUncolourable_iff`).
2. **Induced subscenarios and model extension**: restriction `Hypergraph.subscenario`, vertex-cover characterization of nonempty edges, scenario heredity, and `Hypergraph.extendModel`.
3. **Polytope geometry and AFLS extreme-point characterization**: convexity, compactness, Minkowski–Carathéodory representation (`Hypergraph.convexHull_extremePoints_probabilisticModels_eq`), the AFLS unique-subscenario-model characterization (`Hypergraph.mem_extremePoints_probabilisticModels_iff`, `Hypergraph.mem_extremePoints_probabilisticModels_iff_subsingleton_support`), extremality of deterministic models (`Hypergraph.IsDeterministic.mem_extremePoints`), and `Hypergraph.IsKSColourable.iff_exists_extremePoint_isDeterministic`.
4. **Hypercycles**: canonical `n`-cycle hypergraphs `Hypergraph.cycleHypergraph`, hypercycle graphs and subscenarios (`Hypergraph.IsHypercycleGraph`, `Hypergraph.IsHypercycleSub`), and the odd/even KS colourability dichotomy.
5. **Kochen–Specker sets and quantum realizations**: `Hypergraph.IsKSSet` and Born-rule models (`Hypergraph.probabilisticModelOfKSSet`).
6. **Non-vacuity and sharpness witnesses**: separation witnesses on `cycleHypergraph 3` and `cycleHypergraph 4`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsContextualityScenario`, `isContextualityScenario_def`, `isContextualityScenario_iff`, `IsContextualityScenario.finite_vertexSet`, `IsContextualityScenario.finite_edgeSet`, `IsContextualityScenario.hasNonemptyEdges`, `IsContextualityScenario.hasNoIsolated`, `isContextualityScenario_bot`, `IsProbabilisticModel`, `isProbabilisticModel_def`, `isProbabilisticModel_iff`, `IsProbabilisticModel.nonneg`, `IsProbabilisticModel.eq_zero_of_notMem`, `IsProbabilisticModel.finsum_eq_one`, `IsProbabilisticModel.sum_eq_one`, `IsProbabilisticModel.le_one_of_hasNoIsolated`, `IsProbabilisticModel.mem_Icc_of_hasNoIsolated`, `probabilisticModels`, `probabilisticModels_def`, `mem_probabilisticModels_iff`, `IsDeterministic`, `isDeterministic_def`, `isDeterministic_iff`, `IsDeterministic.isProbabilisticModel`, `IsDeterministic.mem_probabilisticModels`, `IsDeterministic.zero_or_one`, `IsKSColourable`, `isKSColourable_def`, `isKSColourable_iff`, `IsKSUncolourable`, `isKSUncolourable_def`, `isKSUncolourable_iff`, `isKSUncolourable_iff_forall_not_isDeterministic`, `hasNoIsolated`, `hasNoIsolated_iff`, `isContextualityScenario`, `isContextualityScenario_iff`, `isProbabilisticModel_comp_iff`, `isProbabilisticModel_comp`, `isDeterministic_comp` …

**Literature-linked results**

- *theorem, exact match* — Defines hypercycle scenarios and induced hypercycle sub-scenarios within Acín–Fritz–Leverrier–Sainz contextuality hypergraphs. (2 declarations; Acín, Fritz, Leverrier & Sainz 2015; Cabello, Severini & Winter 2014)
- *theorem, exact match* — Proves parity KS-(un)colourability of hypercycles, noncontextual/deterministic hypercycle Bell inequalities, and Kochen–Specker separation witnesses. (10 declarations; Acín, Fritz, Leverrier & Sainz 2015; Cabello, Severini & Winter 2014; Kochen & Specker 1967)

**Sources**: [Nielsen & Chuang 2000](https://zbmath.org/?q=an:1049.81015), *Quantum Computation and Quantum Information*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Acín, Fritz, Leverrier & Sainz 2015](https://doi.org/10.1007/s00220-014-2260-1), *A Combinatorial Approach to Nonlocality and Contextuality*; [Cabello, Severini & Winter 2014](https://doi.org/10.1103/physrevlett.112.040401), *Graph-Theoretic Approach to Quantum Correlations*; [Kochen & Specker 1967](https://doi.org/10.1512/iumj.1968.17.17004), *The Problem of Hidden Variables in Quantum Mechanics*


### Quantum Data Processing, Quantum Pinsker, and Alicki–Fannes–Winter Continuity

`PaperLib.InformationTheory.Quantum.DataProcessing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/DataProcessing.lean) · 22 public theorems · 1 definitions · 1,456 lines

For finite-dimensional matrix algebras `Matrix m m 𝕜` over `[RCLike 𝕜]` (`ℝ` or `ℂ`), this module establishes:

1. **Lindblad–Uhlmann Data Processing Inequality**:
- Kernel-inclusion preservation and monotonicity of Umegaki relative entropy under partial traces (`Matrix.PosSemidef.ker_partialTraceRight_le`, `Matrix.PosSemidef.partialTraceRight_relativeEntropy_le`, `Matrix.PosSemidef.partialTraceLeft_relativeEntropy_le`) for arbitrary positive semidefinite matrices via spectral regularization.
- Kernel-inclusion preservation and full Lindblad–Uhlmann monotonicity of Umegaki relative entropy under arbitrary quantum channels (`Matrix.IsQuantumChannel.ker_mulVecLin_le`, `Matrix.IsQuantumChannel.relativeEntropy_le_of_posSemidef`, `Matrix.IsQuantumChannel.re_trace_mul_cfc_log_sub_le`), via Stinespring isometric dilation.
- Quantum data processing inequality for bipartite mutual information under local channels on either register (`Matrix.IsQuantumChannel.quantumMutualInfo_idTensorMap_le`, `Matrix.IsQuantumChannel.quantumMutualInfoTwo_idTensorMap_le`, `Matrix.IsQuantumChannel.quantumMutualInfo_amplifyRight_le`, `Matrix.IsQuantumChannel.quantumMutualInfoTwo_amplifyRight_le`).
2. **Quantum Pinsker's Inequality**:
- For density matrices `ρ, σ : Matrix m m 𝕜` over `[RCLike 𝕜]`, `traceDist ρ σ ^ 2 ≤ (1 / 2) * D(ρ ‖ σ)` (both `EReal`-valued unconditionally and `ℝ`-valued / base-2 under finite relative entropy), proved by diagonalizing `ρ - σ`, pinching via coherent classical copying + partial trace monotonicity, and applying classical Pinsker's inequality.
3. **Alicki–Fannes–Winter Continuity**:
- Base-2 conditional entropy continuity for classical-quantum states with equal classical marginal (`Matrix.IsDensityMatrix.abs_condVonNeumannEntropyTwo_sub_le_of_classicalQuantum`).
- Classical-classical mutual information continuity under matching marginals (`Matrix.IsDensityMatrix.abs_quantumMutualInfoTwo_sub_le_of_classical_fst_eq`, `Matrix.IsDensityMatrix.abs_quantumMutualInfoTwo_sub_le_of_classical_snd_eq`).
- Winter's tight conditional-entropy continuity bound for block-diagonal and classical-quantum mutual information (`Matrix.IsDensityMatrix.abs_quantumMutualInfoTwo_sub_le_winter_of_blockDiagonal`, `Matrix.IsDensityMatrix.abs_quantumMutualInfoTwo_sub_le_winter_of_classicalQuantum`), together with the `+ 1`-bit small-distance regimes under `(1 + ε) h₂(ε / (1 + ε)) ≤ log 2` and `4 * traceDist ρ_AB σ_AB ≤ 1`.

**Public declarations** (extracted from source; the module docstring lists none)

`PosSemidef.ker_partialTraceRight_le`, `PosSemidef.ker_partialTraceLeft_le`, `relativeEntropy_submatrix_equiv_self`, `PosSemidef.partialTraceRight_relativeEntropy_le`, `PosSemidef.partialTraceLeft_relativeEntropy_le`, `IsQuantumChannel.ker_mulVecLin_le`, `IsQuantumChannel.relativeEntropy_le_of_posSemidef`, `IsQuantumChannel.re_trace_mul_cfc_log_sub_le`, `IsQuantumChannel.quantumMutualInfo_idTensorMap_le`, `IsQuantumChannel.quantumMutualInfoTwo_idTensorMap_le`, `IsQuantumChannel.quantumMutualInfo_amplifyRight_le`, `IsQuantumChannel.quantumMutualInfoTwo_amplifyRight_le`, `IsDensityMatrix.traceDist_sq_le_half_relativeEntropy_ereal`, `IsDensityMatrix.traceDist_sq_le_half_relativeEntropy`, `IsDensityMatrix.traceDist_sq_le_half_relativeEntropyTwo`, `IsDensityMatrix.abs_condVonNeumannEntropyTwo_sub_le_of_classicalQuantum`, `IsDensityMatrix.abs_quantumMutualInfoTwo_sub_le_of_classical_fst_eq`, `IsDensityMatrix.abs_quantumMutualInfoTwo_sub_le_of_classical_snd_eq`, `IsDensityMatrix.abs_quantumMutualInfoTwo_sub_le_winter_of_blockDiagonal`, `IsDensityMatrix.abs_quantumMutualInfoTwo_sub_le_winter_of_classicalQuantum`, `IsDensityMatrix.abs_quantumMutualInfoTwo_sub_le_of_classicalQuantum_small`, `IsDensityMatrix.abs_quantumMutualInfoTwo_sub_le_of_classicalQuantum_of_four_mul_le_one`

**Literature-linked results**

- *theorem, exact match* — Proves the Lindblad–Uhlmann data processing inequality for quantum relative entropy and mutual information, quantum Pinsker's inequality, and Winter's (2016) sharp Alicki–Fannes–Winter continuity bounds. (10 declarations; Lindblad 1975; Uhlmann 1976; Winter 2016; Alicki & Fannes 2004)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Nielsen & Chuang 2000](https://zbmath.org/?q=an:1049.81015), *Quantum Computation and Quantum Information*; [Lindblad 1975](https://doi.org/10.1007/bf01609396), *Completely positive maps and entropy inequalities*; [Uhlmann 1976](https://doi.org/10.1016/0034-4877(76)90060-4), *The “transition probability” in the state space of a *-algebra*; [Winter 2016](https://doi.org/10.1007/s00220-016-2609-8), *Tight Uniform Continuity Bounds for Quantum Entropies: Conditional Entropy, Relative Entropy Distance and Energy Constraints*; [Alicki & Fannes 2004](https://doi.org/10.1088/0305-4470/37/5/l01), *Continuity of quantum conditional information*; [Hiai & Petz 1991](https://doi.org/10.1007/bf02100287), *The proper formula for relative entropy and its asymptotics in quantum probability*


### Isospectral Ensembles, Gross–Oliveira–Kohn Variational Principle, and Entropy Majorization

`PaperLib.InformationTheory.Quantum.EnsembleVariational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/EnsembleVariational.lean) · 39 public theorems · 2 definitions · 785 lines

For finite-dimensional matrix algebras `Matrix m m 𝕜` over `[RCLike 𝕜]` (`ℝ` or `ℂ`), this module develops the convex geometry of isospectral and spectrally majorized Hermitian ensembles, the Gross–Oliveira–Kohn (GOK) ensemble variational principle for trace pairings, and the Schur-concavity of von Neumann entropy under spectral majorization.

**Public declarations** (extracted from source; the module docstring lists none)

`isoSpectralHermitianSet`, `majorizedHermitianSet`, `isoSpectralHermitianSet_def`, `mem_isoSpectralHermitianSet_iff`, `IsHermitian.mem_isoSpectralHermitianSet_iff`, `mem_isoSpectralHermitianSet_iff_of_antitone`, `isoSpectralHermitianSet_comp_perm`, `majorizedHermitianSet_def`, `mem_majorizedHermitianSet_iff`, `IsHermitian.mem_majorizedHermitianSet_iff`, `majorizedHermitianSet_comp_perm`, `isoSpectralHermitianSet_subset_majorizedHermitianSet`, `mem_isoSpectralHermitianSet_iff_exists_unitaryGroup`, `isoSpectralHermitianSet_nonempty`, `majorizedHermitianSet_nonempty`, `re_trace_eq_of_mem_majorizedHermitianSet`, `posSemidef_of_mem_majorizedHermitianSet`, `isDensityMatrix_of_mem_majorizedHermitianSet`, `IsHermitian.prefixSum_eigenvalues₀_smul_add_le`, `IsHermitian.prefixSum_eigenvalues₀_add_le`, `convex_majorizedHermitianSet`, `convexHull_isoSpectralHermitianSet_eq`, `IsHermitian.sum_eigenvaluesInc_mul_eigenvalues₀_le_re_trace_mul`, `IsHermitian.re_trace_mul_le_sum_eigenvalues₀_mul_eigenvalues₀`, `IsHermitian.sum_eigenvaluesInc_mul_decSort_le_re_trace_mul`, `IsHermitian.re_trace_mul_le_sum_eigenvalues₀_mul_decSort`, `IsHermitian.exists_mem_isoSpectralHermitianSet_re_trace_mul_eq_min`, `IsHermitian.exists_mem_isoSpectralHermitianSet_re_trace_mul_eq_max`, `IsHermitian.sInf_re_trace_mul_isoSpectralHermitianSet`, `IsHermitian.sInf_re_trace_mul_majorizedHermitianSet`, `IsHermitian.sInf_re_trace_mul_isoSpectral`, `IsHermitian.sInf_re_trace_mul_majorized`, `IsHermitian.sSup_re_trace_mul_isoSpectral`, `IsHermitian.sSup_re_trace_mul_majorized`, `IsHermitian.vonNeumannEntropy_eq_sum_negMulLog_eigenvalues₀`, `IsHermitian.vonNeumannEntropy_le_of_majorizedBy`, `PosSemidef.vonNeumannEntropy_le_of_majorizedBy`, `vonNeumannEntropy_eq_of_mem_isoSpectralHermitianSet`, `le_vonNeumannEntropy_of_mem_majorizedHermitianSet`, `sInf_vonNeumannEntropy_majorizedHermitianSet` …

**Literature-linked results**

- *theorem, exact match* — Proves Ky Fan prefix-sum convexity, the convex hull theorem for isospectral orbits, the Gross–Oliveira–Kohn ensemble Rayleigh–Ritz variational principle, and Schur-concavity of von Neumann entropy. (10 declarations; Gross, Oliveira & Kohn 1988; Bhatia 1997; Horn & Johnson 2013)

**Sources**: [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Gross, Oliveira & Kohn 1988](https://doi.org/10.1103/physreva.37.2805), *Rayleigh-Ritz variational principle for ensembles of fractionally occupied states*


### Multipartite Classical, Quantum-Classical, and Quantum-Quantum Correlation Sets

`PaperLib.InformationTheory.Quantum.Entropy.CorrelationSets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/Entropy/CorrelationSets.lean) · 23 public theorems · 3 definitions · 533 lines

Under standard Lean axioms, this module defines classical, quantum-classical, and quantum-quantum multipartite correlation sets parametrized by a weighted simplicial complex `Ω` on a finite vertex set `V`, a compatible group action `A : WSCAction G Ω`, and an equivariant rank parameter `r : ℕ`, and establishes their foundational structural properties:

1. **Correlation set predicates**:
- `Matrix.IsClassicalCorr r P`: classical latent-variable factorization of a joint probability table `P : (∀ i, α i) → ℝ` with `r` hidden states.
- `Matrix.IsQuantumClassicalCorr A r P`: probability distributions `P : (V → β) → ℝ` realized by `G`-invariant local POVMs `M : V → β → Matrix (Fin k) (Fin k) ℂ` measuring a normalized multipartite pure state `ψ` admitting an equivariant `(Ω, G)` tensor decomposition of rank `r`.
- `Matrix.IsQuantumQuantumCorr A r ρ`: multipartite density matrices `ρ : Matrix (V → β) (V → β) ℂ` obtained by applying `G`-invariant local quantum channels `Φ i` to a normalized pure state `ψ` with `HasOmegaGDecomp A ψ r`.
2. **Normalization, rank monotonicity, and rank-zero emptiness**:
- `Matrix.IsClassicalCorr.isProbDist`, `Matrix.IsQuantumClassicalCorr.isProbDist`, and `Matrix.IsQuantumQuantumCorr.isDensityMatrix`.
- Upward monotonicity in `r` (`Matrix.IsClassicalCorr.mono`, `Matrix.IsQuantumClassicalCorr.mono`, `Matrix.IsQuantumQuantumCorr.mono`) and emptiness at rank `r = 0` (`Matrix.isClassicalCorr_zero`, `Matrix.isQuantumClassicalCorr_zero`, `Matrix.isQuantumQuantumCorr_zero`).
3. **Product embeddings, diagonal channel realization, and concrete witnesses**:
- Compatibility of `Matrix.piQuantumMap` with `Matrix.povmChannel` (`Matrix.piQuantumMap_povmChannel`) and embedding of quantum-classical correlations as diagonal quantum-quantum states (`Matrix.IsQuantumClassicalCorr.isQuantumQuantumCorr_diagonal`).
- Rank-`1` product realizations (`Matrix.isClassicalCorr_one_prod`, `Matrix.isQuantumClassicalCorr_one_prod`, `Matrix.isQuantumQuantumCorr_one_prod_pure`) and a concrete non-degenerate `Fin 2` witness (`Matrix.exists_corr_fin_two_witness`).

**Main definitions**

- `Matrix.IsClassicalCorr`: classical latent-variable factorization of a joint distribution.
- `Matrix.IsQuantumClassicalCorr`: Born-rule probability table from `G`-invariant local POVMs on a unit pure state with `HasOmegaGDecomp A ψ r`.
- `Matrix.IsQuantumQuantumCorr`: multipartite density matrix obtained from `G`-invariant local quantum channels on a unit pure state with `HasOmegaGDecomp A ψ r`.

**Main results**

- `Matrix.isClassicalCorr_def`, `Matrix.isClassicalCorr_iff`, `Matrix.isQuantumClassicalCorr_def`, `Matrix.isQuantumClassicalCorr_iff`, `Matrix.isQuantumQuantumCorr_def`, `Matrix.isQuantumQuantumCorr_iff`.
- `Matrix.IsPOVM.isProbDist_povmBornProb`, `Matrix.isDensityMatrix_pureVecDensity_of_dotProduct`, `Matrix.IsClassicalCorr.isProbDist`, `Matrix.IsQuantumClassicalCorr.isProbDist`, `Matrix.IsQuantumQuantumCorr.isDensityMatrix`.
- `Matrix.IsClassicalCorr.mono`, `Matrix.IsQuantumClassicalCorr.mono`, `Matrix.IsQuantumQuantumCorr.mono`, `Matrix.isClassicalCorr_zero`, `Matrix.isQuantumClassicalCorr_zero`, `Matrix.isQuantumQuantumCorr_zero`.
- `Matrix.piQuantumMap_povmChannel`, `Matrix.IsQuantumClassicalCorr.isQuantumQuantumCorr_diagonal`, `Matrix.isClassicalCorr_one_prod`, `Matrix.isQuantumClassicalCorr_one_prod`, `Matrix.isQuantumQuantumCorr_one_prod_pure`, `Matrix.exists_corr_fin_two_witness`.

**Literature-linked results**

- *theorem, broader than source* — Defines finite-rank multipartite classical, quantum-classical, and quantum-quantum correlation sets. (3 declarations; Acín, Fritz, Leverrier & Sainz 2015; Watrous 2018)
- *theorem, close match* — Proves rank monotonicity, POVM tensor-channel compatibility, diagonal embedding of quantum-classical correlations, and concrete rank-1 product witnesses. (9 declarations; Acín, Fritz, Leverrier & Sainz 2015; Watrous 2018)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Nielsen & Chuang 2000](https://zbmath.org/?q=an:1049.81015), *Quantum Computation and Quantum Information*; [Acín, Fritz, Leverrier & Sainz 2015](https://doi.org/10.1007/s00220-014-2260-1), *A Combinatorial Approach to Nonlocality and Contextuality*


### Sub-Normalized Quantum States, Generalized Fidelity, and Purified Distance

`PaperLib.InformationTheory.Quantum.Entropy.GeneralizedFidelity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/Entropy/GeneralizedFidelity.lean) · 76 public theorems · 9 definitions · 1,474 lines

For finite-dimensional matrix algebras `Matrix m m 𝕜` over `[RCLike 𝕜]` (`ℝ` or `ℂ`) under standard Lean axioms, this module develops sub-normalized quantum states (`Matrix.IsSubnormalizedState`), trace non-increasing and completely positive trace non-increasing maps (`Matrix.IsTraceNonIncreasingMap`, `Matrix.IsCPTNIMap`), Uhlmann root fidelity (`Matrix.uhlmannRootFidelity`) with Watrous's block-positive-semidefinite characterization, joint concavity, quantum-channel monotonicity, and Kronecker multiplicativity, generalized fidelity (`Matrix.generalizedFidelity`) with its purified sink-register embedding (`Matrix.purifiedBlock`), data processing under CPTNI maps, and Kronecker super-multiplicativity, and the purified distance (`Matrix.purifiedDist`) metric laws including the triangle inequality.

**Main declarations**

- `Matrix.IsSubnormalizedState`, `Matrix.IsDensityMatrix.isSubnormalizedState`, `Matrix.IsSubnormalizedState.isDensityMatrix_iff`, `Matrix.convex_setOf_isSubnormalizedState`, `Matrix.setOf_isSubnormalizedState_eq_convexHull`, `Matrix.IsSubnormalizedState.conj_of_conjTranspose_mul_self`, `Matrix.isSubnormalizedState_conj_iff_of_conjTranspose_mul_self`, `Matrix.IsSubnormalizedState.kronecker`.
- `Matrix.IsTraceNonIncreasingMap`, `Matrix.IsTracePreservingMap.isTraceNonIncreasingMap`, `Matrix.IsCPTNIMap`, `Matrix.IsQuantumChannel.isCPTNIMap`, `Matrix.IsCPTNIMap.id`, `Matrix.IsCPTNIMap.comp`, `Matrix.IsCPTNIMap.isSubnormalizedState`, `Matrix.isCPTNIMap_krausChannel`, `Matrix.isCPTNIMap_unitaryChannel_of_proj`.
- `Matrix.traceNorm_eq_re_trace_sqrt_conjTranspose_mul_self`, `Matrix.traceNorm_eq_re_trace_sqrt_mul_conjTranspose`, `Matrix.uhlmannRootFidelity`, `Matrix.PosSemidef.uhlmannRootFidelity_eq_re_trace_sqrt`, `Matrix.PosSemidef.uhlmannRootFidelity_self`, `Matrix.IsDensityMatrix.uhlmannRootFidelity_self`, `Matrix.IsDensityMatrix.uhlmannRootFidelity_le_one`, `Matrix.IsDensityMatrix.uhlmannRootFidelity_eq_one_iff`, `Matrix.uhlmannRootFidelity_conj_of_conjTranspose_mul_self`, `Matrix.PosSemidef.exists_fromBlocks_posSemidef_re_trace_eq_uhlmannRootFidelity`, `Matrix.PosSemidef.re_trace_le_uhlmannRootFidelity_of_fromBlocks_posSemidef`, `Matrix.uhlmannRootFidelity_concave`, `Matrix.IsQuantumChannel.uhlmannRootFidelity_le`, `Matrix.uhlmannRootFidelity_kronecker`.
- `Matrix.generalizedFidelity`, `Matrix.purifiedBlock`, `Matrix.IsSubnormalizedState.isDensityMatrix_purifiedBlock`, `Matrix.purifiedBlock_inj`, `Matrix.IsSubnormalizedState.uhlmannRootFidelity_purifiedBlock`, `Matrix.IsSubnormalizedState.generalizedFidelity_self`, `Matrix.IsSubnormalizedState.generalizedFidelity_le_one`, `Matrix.IsSubnormalizedState.generalizedFidelity_eq_one_iff`, `Matrix.generalizedFidelity_conj_of_conjTranspose_mul_self`, `Matrix.generalizedFidelity_conj_unitary`, `Matrix.IsSubnormalizedState.generalizedFidelity_concave`, `Matrix.IsCPTNIMap.generalizedFidelity_le`, `Matrix.uhlmannRootFidelity_le_generalizedFidelity_proj_conj`, `Matrix.IsSubnormalizedState.generalizedFidelity_mul_le_kronecker`.
- `Matrix.purifiedDist`, `Matrix.IsSubnormalizedState.purifiedDist_self`, `Matrix.IsSubnormalizedState.purifiedDist_sq`, `Matrix.IsSubnormalizedState.purifiedDist_eq_zero_iff`, `Matrix.IsSubnormalizedState.purifiedDist_triangle`, `Matrix.exists_strict_subnormalized_generalizedFidelity_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Defines Uhlmann root fidelity sqrt(F)(rho, sigma) = ||sqrt(rho) sqrt(sigma)||_1. (1 declaration; Tomamichel 2016; Uhlmann 1976; Watrous 2018)
- *theorem, exact match* — Proves block-matrix SDP characterization and concavity of Uhlmann root fidelity together with triangle inequality and metric axioms for Tomamichel's purified distance on sub-normalized states. (10 declarations; Tomamichel 2016; Uhlmann 1976; Watrous 2018)

**Sources**: [Tomamichel 2016](https://doi.org/10.1007/978-3-319-21891-5), *Quantum Information Processing with Finite Resources*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Uhlmann 1976](https://doi.org/10.1016/0034-4877(76)90060-4), *The “transition probability” in the state space of a *-algebra*


### Holevo Information, Orthogonal-Block Entropy, and Equicorrelated Gram Spectra

`PaperLib.InformationTheory.Quantum.Entropy.Holevo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/Entropy/Holevo.lean) · 23 public theorems · 3 definitions · 584 lines

For finite quantum systems represented by density matrices `Matrix m m 𝕜` over `[RCLike 𝕜]` (`ℝ` or `ℂ`), all results in this module are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`). The module develops:

- `Real.negMulLogTwo`: the base-2 binary entropy summand `-x log₂ x` (with `0 log₂ 0 = 0`), its multiplicative law, continuity, and strict concavity on `[0, ∞)`;
- `Matrix.holevoInfoTwo`: the base-2 Holevo χ-quantity of a finite ensemble `(p, ρ)` in bits, its nonnegativity (concavity of von Neumann entropy), Shannon upper bound (Holevo mixture bound), and invariance under isometric conjugation;
- Orthogonal-block additivity of von Neumann entropy (`S` and `S₂`) across pairwise orthogonal Hermitian matrices (`A * B = 0`) and block-diagonal matrices `Matrix.fromBlocks T₁ 0 0 T₂`;
- Gram-matrix duality equating the von Neumann entropy of a weighted pure-state ensemble `∑ᵢ wᵢ |uᵢ⟩⟨uᵢ|` to that of its weighted Gram matrix `(√(wᵢ wⱼ) ⟨uᵢ, uⱼ⟩)ᵢⱼ`;
- Exact characteristic polynomial and closed-form von Neumann entropy of equicorrelated matrices `a • 1 + b • allOnes ι ι 𝕜`.

**Main definitions**

- `Real.negMulLogTwo`: base-2 binary entropy summand `x ↦ -x log x / log 2`.
- `Matrix.holevoInfoTwo`: base-2 Holevo χ-information `S₂(∑ᵢ pᵢ ρᵢ) - ∑ᵢ pᵢ S₂(ρᵢ)`.

**Main results**

- `Real.negMulLogTwo_def`, `Real.negMulLogTwo_zero`, `Real.negMulLogTwo_one`, `Real.negMulLogTwo_nonneg`, `Real.negMulLogTwo_mul`, `Real.continuous_negMulLogTwo`, `Real.strictConcaveOn_negMulLogTwo`.
- `Matrix.holevoInfoTwo_def`, `Matrix.holevoInfoTwo_nonneg`, `Matrix.holevoInfoTwo_le`, `Matrix.holevoInfoTwo_conj_of_conjTranspose_mul_self`.
- `Matrix.IsHermitian.vonNeumannEntropy_add_of_mul_eq_zero`, `Matrix.IsHermitian.vonNeumannEntropyTwo_add_of_mul_eq_zero`, `Matrix.vonNeumannEntropy_sum_of_pairwise_mul_eq_zero`, `Matrix.vonNeumannEntropyTwo_sum_of_pairwise_mul_eq_zero`, `Matrix.vonNeumannEntropyTwo_fromBlocks_zero`.
- `Matrix.vonNeumannEntropy_sum_smul_pureVecDensity_eq_gram`, `Matrix.vonNeumannEntropyTwo_sum_smul_pureVecDensity_eq_gram`, `Matrix.vonNeumannEntropy_sum_smul_pureStateDensity_eq_gram`, `Matrix.vonNeumannEntropyTwo_sum_smul_pureStateDensity_eq_gram`.
- `Matrix.charpoly_smul_one_add_smul_allOnes`, `Matrix.vonNeumannEntropy_smul_one_add_smul_allOnes`, `Matrix.vonNeumannEntropyTwo_smul_one_add_smul_allOnes`.

**Literature-linked results**

- *theorem, exact match* — Defines base-2 negative-x-log-x and the Holevo chi_2 information of a finite quantum state ensemble. (2 declarations; Holevo 1973; Leditzky, Kaur, Datta & Wilde 2018; Watrous 2018)
- *theorem, exact match* — Proves nonnegativity, isometric invariance, and Shannon upper bound for Holevo information, orthogonal-support entropy additivity, Gram-matrix duality, and equicorrelated ensemble entropy. (8 declarations; Holevo 1973; Leditzky, Kaur, Datta & Wilde 2018; Watrous 2018)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Nielsen & Chuang 2000](https://zbmath.org/?q=an:1049.81015), *Quantum Computation and Quantum Information*; [Holevo 1973](https://zbmath.org/?q=an%3A0317.94003), *Some estimates for the amount of information transmittable by a quantum communication channel*; [Leditzky, Kaur, Datta & Wilde 2018](https://doi.org/10.1103/physreva.97.012332), *Approaches for approximate additivity of the Holevo information of quantum channels*


### Multipartite Quantum Channels, Tensor POVMs, Kraus Representations, and Compactness

`PaperLib.InformationTheory.Quantum.Entropy.MultipartiteChannels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/Entropy/MultipartiteChannels.lean) · 34 public theorems · 8 definitions · 1,024 lines

For finite-dimensional matrix algebras `Matrix m m 𝕜` over `[RCLike 𝕜]` (`ℝ` or `ℂ`), this module develops:

1. **Tensor-product POVMs and measure-and-prepare channels**: product POVMs `Matrix.piPOVM`, Born-rule outcome probabilities `Matrix.povmBornProb`, classical-quantum measure-and-prepare channels `Matrix.povmChannel`, and their characterization of channels with diagonal range.
2. **Kraus complete-positivity sufficiency on `Matrix`**: explicit `Matrix.isCompletelyPositiveMap_krausChannel` for arbitrary finite Kraus families over `ℂ` (complementing `KrausRepresentation`).
3. **Multipartite tensor products of quantum maps**: linearity-based tensor product `Matrix.piQuantumMap`, compatibility with `Matrix.piKronecker` and `Matrix.krausChannel`, closure under complete positivity, trace preservation, and quantum channels, and functoriality under identity and composition.
4. **Compactness of states, effects, POVMs, and quantum channels**: entrywise matrix bounds from positive semidefiniteness, compactness of density matrices, POVM effects, and finite POVMs, identification `Matrix.toCLM` between linear and continuous linear matrix maps, and compactness and sequential compactness of the set of quantum channels.

**Main declarations**

- `Matrix.piKronecker_sum`, `Matrix.piPOVM`, `Matrix.piPOVM_def`, `Matrix.piPOVM_apply`, `Matrix.isPOVM_piPOVM`, `Matrix.povmBornProb`, `Matrix.povmBornProb_def`, `Matrix.povmBornProb_apply`, `Matrix.povmBornProb_eq_re_dotProduct_mulVec`, `Matrix.IsPOVM.povmBornProb_nonneg`, `Matrix.IsPOVM.sum_povmBornProb_eq_one`, `Matrix.povmChannel`, `Matrix.povmChannel_def`, `Matrix.povmChannel_apply`, `Matrix.isQuantumChannel_povmChannel`, `Matrix.exists_isPOVM_of_diagonal_range`.
- `Matrix.isCompletelyPositiveMap_krausChannel`.
- `Matrix.piQuantumMap`, `Matrix.piQuantumMap_def`, `Matrix.piQuantumMap_apply`, `Matrix.piQuantumMap_single`, `Matrix.piQuantumMap_piKronecker`, `Matrix.piQuantumMap_krausChannel`, `Matrix.IsCompletelyPositiveMap.piQuantumMap`, `Matrix.IsTracePreservingMap.piQuantumMap`, `Matrix.IsQuantumChannel.piQuantumMap`, `Matrix.piQuantumMap_id`, `Matrix.piQuantumMap_comp`.
- `Matrix.toCLM`, `Matrix.toCLM_def`, `Matrix.toCLM_apply`, `Matrix.toCLM_symm_apply`, `Matrix.PosSemidef.norm_apply_le_re_trace`, `Matrix.isClosed_posSemidef`, `Matrix.isCompact_isDensityMatrix`, `Matrix.isCompact_isEffect`, `Matrix.isCompact_isPOVM`, `Matrix.exists_subseq_tendsto_isPOVM`, `Matrix.isCompact_isQuantumChannel`, `Matrix.exists_subseq_tendsto_isQuantumChannel`.

**Literature-linked results**

- *theorem, exact match* — Defines finite POVM measurement channels, tensor-product superoperators on composite algebras, and continuous-linear-map embeddings. (3 declarations; Choi 1975; Watrous 2018; Nielsen & Chuang 2000)
- *theorem, exact match* — Proves tensor closure of POVMs and quantum channels, exact diagonal measurement-channel characterization, and compactness of density matrices, effects, POVMs, and quantum channels. (10 declarations; Choi 1975; Watrous 2018; Nielsen & Chuang 2000)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Nielsen & Chuang 2000](https://zbmath.org/?q=an:1049.81015), *Quantum Computation and Quantum Information*; [Choi 1975](https://doi.org/10.1016/0024-3795(75)90075-0), *Completely positive linear maps on complex matrices*


### Klein's Trace Inequality, Quantum Pinsker, Projective Pinching, Holevo, and Fuchs–van de Graaf

`PaperLib.InformationTheory.Quantum.EntropyFidelity.KleinPinskerHolevo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/EntropyFidelity/KleinPinskerHolevo.lean) · 66 public theorems · 8 definitions · 1,497 lines

Finite-dimensional quantum entropy, divergence, pinching, and fidelity inequalities on `Matrix m m 𝕜` (`[RCLike 𝕜]`) for `Matrix.IsDensityMatrix`, under standard Lean axioms. Main declarations: `quantumTraceDist`, `uhlmannRootFidelity`, `uhlmannFidelity`, `klein_trace_inequality`, `klein_trace_inequality_eq_zero_iff`, `gibbs_inequality`, `IsProjectiveMeasurement`, `pinchingMap`, `relativeEntropy_pinchingMap_le`, `relativeEntropy_pinchingMap_eq_sub`, `vonNeumannEntropy_le_pinchingMap`, `quantumRelEntropy_kleinPinsker`, `vonNeumannEntropy_kronecker`, `vonNeumannEntropy_subadditivity`, `arakiLieb_triangle`, `holevoQuantity`, `uhlmannFidelity_fuchsVanDeGraaf`, and five qubit witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`quantumTraceDist`, `quantumTraceDist_def`, `quantumTraceDist_apply`, `quantumTraceDist_nonneg`, `uhlmannRootFidelity`, `uhlmannRootFidelity_def`, `uhlmannRootFidelity_apply`, `uhlmannRootFidelity_nonneg`, `uhlmannFidelity`, `uhlmannFidelity_def`, `uhlmannFidelity_apply`, `uhlmannFidelity_nonneg`, `sqrt_uhlmannFidelity`, `quantumTraceDist_le_one`, `uhlmannRootFidelity_le_one`, `uhlmannFidelity_le_one`, `klein_trace_eq_sum`, `klein_trace_inequality`, `klein_trace_inequality_eq_zero_iff`, `gibbs_inequality_of_posDef`, `gibbs_inequality_eq_zero_iff_of_posDef`, `gibbs_inequality`, `gibbs_inequality_eq_zero_iff`, `IsProjectiveMeasurement`, `isProjectiveMeasurement_def`, `isProjectiveMeasurement_iff`, `isProjectiveMeasurement_iff_matrix`, `pinchingMap`, `pinchingMap_def`, `pinchingMap_eq_pinching`, `pinchingMap_apply`, `pinchingMap_add`, `pinchingMap_smul`, `pinchingMap_sum`, `pinchingMap_isHermitian`, `pinchingMap_posSemidef`, `pinchingMap_trace`, `pinchingMap_isDensityMatrix`, `pinchingMap_idempotent`, `relativeEntropy_pinchingMap_le` …

**Literature-linked results**

- *theorem, exact match* — Defines Uhlmann root fidelity, squared fidelity, and Holevo's chi quantity in matrix algebras. (3 declarations; Uhlmann 1976; Holevo 1973; Watrous 2018)
- *theorem, exact match* — Proves Klein's trace inequality and equality criterion, Gibbs' inequality for Umegaki relative entropy, quantum Pinsker via projective pinching, Araki–Lieb, and Holevo contraction. (9 declarations; Carlen 2010; Hiai & Petz 1991; Umegaki 1962; Fuchs & van de Graaf 1999)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Nielsen & Chuang 2000](https://zbmath.org/?q=an:1049.81015), *Quantum Computation and Quantum Information*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Uhlmann 1976](https://doi.org/10.1016/0034-4877(76)90060-4), *The “transition probability” in the state space of a *-algebra*; [Holevo 1973](https://zbmath.org/?q=an%3A0317.94003), *Some estimates for the amount of information transmittable by a quantum communication channel*; Carlen 2010, *Trace inequalities and quantum entropy: An introductory course*; [Hiai & Petz 1991](https://doi.org/10.1007/bf02100287), *The proper formula for relative entropy and its asymptotics in quantum probability*; [Umegaki 1962](https://doi.org/10.2996/kmj/1138844604), *Conditional expectation in an operator algebra. IV. Entropy and information*; [Fuchs & van de Graaf 1999](https://doi.org/10.1109/18.761271), *Cryptographic distinguishability measures for quantum-mechanical states*; [Araki & Lieb 1970](https://doi.org/10.1007/bf01646092), *Entropy inequalities*


### Quantum and Conditional Fannes–Audenaert Continuity Inequalities

`PaperLib.InformationTheory.Quantum.FannesAudenaert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/FannesAudenaert.lean) · 12 public theorems · 0 definitions · 867 lines

This module develops trace-distance continuity inequalities for von Neumann entropy (natural-log and base-2) and classical maximal-coupling continuity inequalities for conditional Shannon entropy and mutual information:

1. **Mirsky's $\ell^1$ eigenvalue contraction (`Matrix`)**: For Hermitian matrices $A, B \in \mathrm{Mat}_{m \times m}(\mathbb{K})$ with $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$, $\sum_{k} |\lambda_k^\downarrow(A) - \lambda_k^\downarrow(B)| \le \|A - B\|_1$.
2. **Quantum Fannes–Audenaert continuity (`Matrix`)**: For density matrices $\rho, \sigma \in \mathrm{Mat}_{m \times m}(\mathbb{K})$ with trace distance $T(\rho, \sigma) = \frac{1}{2}\|\rho - \sigma\|_1$:
- Sharp regime ($T(\rho, \sigma) \le 1/2$, $|m| \ge 2$): $|S(\rho) - S(\sigma)| \le T(\rho, \sigma)\log(|m| - 1) + h_2(T(\rho, \sigma))$ and its base-2 analogue $|S_2(\rho) - S_2(\sigma)| \le T(\rho, \sigma)\log_2(|m| - 1) + h_2(T(\rho, \sigma))/\log 2$.
- Weak regime ($T(\rho, \sigma) \le 1/2$, arbitrary $m$): $|S(\rho) - S(\sigma)| \le T(\rho, \sigma)\log|m| + h_2(T(\rho, \sigma))$.
- Uniform regime (all density matrices): $|S(\rho) - S(\sigma)| \le T(\rho, \sigma)\log|m| + \log 2$ and $|S_2(\rho) - S_2(\sigma)| \le T(\rho, \sigma)\log_2|m| + 1$.
3. **Classical maximal-coupling conditional-entropy & mutual-information continuity (`InformationTheory`)**: For probability mass functions $p, q$ on a finite product $X \times Y$ with total variation distance $s = d_{\mathrm{TV}}(p, q)$, $|H_{\mathrm{cond}}(p) - H_{\mathrm{cond}}(q)| \le s \log|X| + h_2(s) \le s \log|X| + \log 2$, together with mutual-information continuity bounds when the $X$-marginal or $Y$-marginal agrees (both in nats with $h_2(s)$ and in bits with $+ 1$).

**Main declarations**

- `Matrix.IsHermitian.sum_abs_eigenvalues₀_sub_le_schattenNorm_one`
- `Matrix.IsDensityMatrix.abs_vonNeumannEntropy_sub_le_binEntropy`
- `Matrix.IsDensityMatrix.abs_vonNeumannEntropy_sub_le_mul_log_card_add_binEntropy`
- `Matrix.IsDensityMatrix.abs_vonNeumannEntropy_sub_le`
- `Matrix.IsDensityMatrix.abs_vonNeumannEntropyTwo_sub_le_binEntropy`
- `Matrix.IsDensityMatrix.abs_vonNeumannEntropyTwo_sub_le`
- `InformationTheory.abs_condEntropyReal_sub_le_of_pmf`
- `InformationTheory.abs_condEntropyReal_sub_le_add_log_two_of_pmf`
- `InformationTheory.abs_toReal_mutualInfo_sub_le_of_fst_eq`
- `InformationTheory.abs_toReal_mutualInfo_sub_le_of_snd_eq`
- `InformationTheory.abs_toReal_mutualInfo_div_log_two_sub_le_of_fst_eq`
- `InformationTheory.abs_toReal_mutualInfo_div_log_two_sub_le_of_snd_eq`

**Literature-linked results**

- *theorem, exact match* — Proves Mirsky's Schatten-1 eigenvalue contraction, Audenaert's sharp quantum Fannes–Audenaert inequality in nats and bits, and conditional/mutual information continuity bounds. (9 declarations; Audenaert 2007; Fannes 1973; Winter 2016; Alicki & Fannes 2004)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Nielsen & Chuang 2000](https://zbmath.org/?q=an:1049.81015), *Quantum Computation and Quantum Information*; [Audenaert 2007](https://doi.org/10.1088/1751-8113/40/28/s18), *A sharp continuity estimate for the von Neumann entropy*; [Fannes 1973](https://doi.org/10.1007/bf01646490), *A continuity property of the entropy density for spin lattice systems*; [Winter 2016](https://doi.org/10.1007/s00220-016-2609-8), *Tight Uniform Continuity Bounds for Quantum Entropies: Conditional Entropy, Relative Entropy Distance and Energy Constraints*; [Alicki & Fannes 2004](https://doi.org/10.1088/0305-4470/37/5/l01), *Continuity of quantum conditional information*


### Squared Quantum Fidelity, Bures Metric, and Computational-Basis Sparsity

`PaperLib.InformationTheory.Quantum.FidelityPurification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/FidelityPurification.lean) · 27 public theorems · 6 definitions · 625 lines

This module develops reusable properties of squared Jozsa–Uhlmann mixed-state fidelity, Bures distance, isometric fidelity scaling, and computational-basis sparsity of pure and mixed quantum states, proved under standard Lean axioms on top of `Cslib.Quantum`.

**Main definitions**

- `PaperLib.Quantum.fidelity`: squared mixed-state fidelity `F(ρ, σ) = rootFidelity(ρ, σ)²`.
- `PaperLib.Quantum.buresDist`: Bures purification distance `√(2 * (1 - rootFidelity(ρ, σ)))`.
- `PaperLib.Quantum.basisProjector`: diagonal projector `Π_S` onto a subset `S : Finset ι` of the computational basis.
- `PaperLib.Quantum.IsSparsePureState`: pure state supported on at most `k` computational-basis coordinates.
- `PaperLib.Quantum.IsSparseDensityMatrix`: density matrix invariant under conjugation by a computational-basis projector of cardinality at most `k`.

**Main results**

- `PaperLib.Quantum.fidelity_eq_sq_trace_sqrt`: equivalence with `(tr √(√ρ σ √ρ))²` for positive semidefinite `σ`.
- `PaperLib.Quantum.norm_inner_sq_le_fidelity_partialTraceRight`: Uhlmann's squared-overlap bound `‖⟪ψ, φ⟫_ℂ‖² ≤ F(tr_B(|ψ⟩⟨ψ|), tr_B(|φ⟩⟨φ|))` for arbitrary purifications.
- `PaperLib.Quantum.fidelity_pureState`: pure-state fidelity `F(|ψ⟩⟨ψ|, |φ⟩⟨φ|) = ‖⟪ψ, φ⟫_ℂ‖²`.
- `PaperLib.Quantum.buresDist_triangle`: triangle inequality for `buresDist` on density matrices.
- `PaperLib.Quantum.fidelity_conj_isometry_scaling`: isometric fidelity scaling `F(V ρ Vᴴ, σ̂) = tr((V Vᴴ) σ̂).re * F(ρ, q⁻¹ • (Vᴴ σ̂ V))` for `Vᴴ V = 1`.
- `PaperLib.Quantum.isSparseDensityMatrix_iff_diag_card_le`: equivalence between projector support `Π_S ρ Π_S = ρ` (`|S| ≤ k`) and basis measurement support `#{i | ρ i i ≠ 0} ≤ k`.
- `PaperLib.Quantum.isSparsePureState_of_partialTraceRight_eq`: every purification in `ℂ^{ι × κ}` of a `k`-sparse density matrix is `(k * |κ|)`-sparse in the computational basis.

**Sources**: Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*


### Operator Monotone Functions, Concavity, and Hansen's Contraction Inequality

`PaperLib.InformationTheory.Quantum.Fisher.OperatorMonotone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/Fisher/OperatorMonotone.lean) · 26 public theorems · 4 definitions · 1,472 lines

Flags: 1 formalization caveat

This module develops the finite-dimensional matrix theory of operator monotone functions on `(0, ∞)` over `ℂ`, laying the spectral foundation for Petz monotone Riemannian metrics and quantum Fisher information.

**Main declarations**

- `PaperLib.QuantumInformation.MatrixMonotone`, `PaperLib.QuantumInformation.matrixMonotone_def`, `PaperLib.QuantumInformation.matrixMonotone_iff`, `PaperLib.QuantumInformation.OperatorMonotone`, `PaperLib.QuantumInformation.operatorMonotone_def`, `PaperLib.QuantumInformation.operatorMonotone_iff`, `PaperLib.QuantumInformation.OperatorMonotone.matrixMonotone`, `PaperLib.QuantumInformation.OperatorMonotone.posSemidef_cfc_sub`: Loewner monotonicity of the Hermitian continuous functional calculus on positive definite matrices.
- `PaperLib.QuantumInformation.MatrixMonotone.monotoneOn`, `PaperLib.QuantumInformation.MatrixMonotone.concaveOn`, `PaperLib.QuantumInformation.MatrixMonotone.continuousOn`: scalar monotonicity, concavity, and continuity on `(0, ∞)` deduced from `2 × 2` matrix monotonicity.
- `PaperLib.QuantumInformation.OperatorMonotone.hansen_inequality`, `PaperLib.QuantumInformation.OperatorMonotone.cfc_inv_conj_le`, `PaperLib.QuantumInformation.OperatorMonotone.div_self`: Hansen's operator inequality `Kᴴ f(B) K ≤ f(A)` for contractions `K` with `Kᴴ B K ≤ A`, reciprocal conjugation `K f(A)⁻¹ Kᴴ ≤ f(B)⁻¹`, and operator monotonicity of `t ↦ t / f t`.
- `PaperLib.QuantumInformation.fRLD`, `PaperLib.QuantumInformation.fRLD_def`, `PaperLib.QuantumInformation.fRLD_apply`, `PaperLib.QuantumInformation.fSLD`, `PaperLib.QuantumInformation.fSLD_def`, `PaperLib.QuantumInformation.fSLD_apply`, `PaperLib.QuantumInformation.operatorMonotone_fSLD`, `PaperLib.QuantumInformation.operatorMonotone_fRLD`, `PaperLib.QuantumInformation.operatorMonotone_sqrt`, `PaperLib.QuantumInformation.operatorMonotone_sandwich`, `PaperLib.QuantumInformation.exists_not_operatorMonotone_sq`: the symmetric normalized RLD–SLD sandwich `2t / (1 + t) ≤ f(t) ≤ (1 + t) / 2` and concrete `2 × 2` witnesses.

**Literature-linked results**

- *theorem, exact match* — Concavity on (0, ∞) and Hansen's contraction inequality Kᴴ f(A) K ≤ f(Kᴴ A K) (‖K‖ ≤ 1) for nonnegative operator monotone functions. (3 declarations; Hansen 1980)
- *theorem, close match* — Operator monotonicity of f_SLD, f_RLD, and √t, duality of t ↦ t / f(t), and failure of operator monotonicity for t ↦ t². (5 declarations; Hansen & Pedersen 2003)

**Sources**: [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Petz 1996](https://doi.org/10.1016/0024-3795(94)00211-8), *Monotone metrics on matrix spaces*; [Hansen 1980](https://doi.org/10.1007/bf01371046), *An operator inequality*; [Hansen & Pedersen 2003](https://doi.org/10.1112/s0024609303002200), *Jensen's operator inequality*


### Petz Monotone Riemannian Metrics and Quantum Fisher Information

`PaperLib.InformationTheory.Quantum.Fisher.PetzMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/Fisher/PetzMetric.lean) · 59 public theorems · 12 definitions · 1,455 lines

Flags: 1 formalization caveat

Building on `PaperLib.InformationTheory.Quantum.Fisher.OperatorMonotone`, this module develops the Morozova--Chentsov superoperators and Petz monotone Riemannian metrics on the cone of finite-dimensional positive definite matrices over `ℂ` under standard Lean axioms.

**Main declarations**

- `PaperLib.QuantumInformation.morozovaChentsovFun`, `PaperLib.QuantumInformation.morozovaChentsovFun_comm`, `PaperLib.QuantumInformation.morozovaChentsovFun_self`, `PaperLib.QuantumInformation.morozovaChentsovFun_le_of_le`: the Morozova--Chentsov kernel `c_f(x, y) = 1 / (y * f (x / y))`, symmetry, normalization, and antitonicity in `f`.
- `PaperLib.QuantumInformation.leftMulSuperop`, `PaperLib.QuantumInformation.rightMulSuperop`, `PaperLib.QuantumInformation.rightMulInvSuperop`, `PaperLib.QuantumInformation.relModularOp`, `PaperLib.QuantumInformation.superopMatrix`, `PaperLib.QuantumInformation.superopMatrixEquiv`, `PaperLib.QuantumInformation.morozovaChentsovOp`, `PaperLib.QuantumInformation.petzForm`: multiplication and relative modular superoperators `L_ρ`, `R_ρ`, `Δ_ρ = L_ρ R_ρ⁻¹`, the Morozova--Chentsov superoperator `c_f(ρ) = R_ρ⁻¹ f(Δ_ρ)⁻¹`, and the Petz form `K_ρ^f(X, Y) = Re Tr(X^* c_f(ρ)(Y))`.
- `PaperLib.QuantumInformation.morozovaChentsovOp_eigenbasis_apply`, `PaperLib.QuantumInformation.petzForm_eigenbasis_eq_sum`, `PaperLib.QuantumInformation.petzForm_nonneg`, `PaperLib.QuantumInformation.petzForm_pos`, `PaperLib.QuantumInformation.petzForm_smul_self`: spectral eigenbasis expansion, strict positivity, and quadratic homogeneity.
- `PaperLib.QuantumInformation.petzForm_map_le_of_kraus`, `PaperLib.QuantumInformation.petzForm_map_le_of_completelyPositiveMap`, `PaperLib.QuantumInformation.petzForm_map_le_of_linearMap`, `PaperLib.QuantumInformation.petzForm_map_le_of_isCPTP`: data-processing monotonicity of Petz metrics under completely positive trace-preserving channels and positive scalar multiples.
- `PaperLib.QuantumInformation.petzForm_fSLD_le`, `PaperLib.QuantumInformation.le_petzForm_fRLD`, `PaperLib.QuantumInformation.morozovaChentsovOp_fSLD_equation`, `PaperLib.QuantumInformation.morozovaChentsovOp_fSLD_unique`, `PaperLib.QuantumInformation.petzForm_fSLD_eq_re_trace`, `PaperLib.QuantumInformation.petzForm_fSLD_eq_re_trace_mul_sq`, `PaperLib.QuantumInformation.morozovaChentsovOp_fRLD_apply`, `PaperLib.QuantumInformation.petzForm_fRLD_apply`: two-sided SLD/RLD extremality and explicit trace/equation formulas.

**Literature-linked results**

- *theorem, exact match* — Petz's classification theorem for CPTP-monotone Riemannian metrics on positive definite density matrices, extremal ordering K^{f_SLD} ≤ K^f ≤ K^{f_RLD} over symmetric normalized operator monotone functions, and explicit SLD and RLD metric formulas. (8 declarations; Petz 1996)

**Sources**: [Petz 1996](https://doi.org/10.1016/0024-3795(94)00211-8), *Monotone metrics on matrix spaces*; [Hayashi 2007](https://doi.org/10.1007/978-3-540-74636-2), *Quantum Information Theory and Quantum Statistics*


### Temperature Derivatives of Quantum Gibbs States and von Neumann Entropy

`PaperLib.InformationTheory.Quantum.GibbsTemperature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/GibbsTemperature.lean) · 16 public theorems · 2 definitions · 438 lines

Flags: 1 formalization caveat

For finite-dimensional matrix algebras `Matrix m m 𝕜` over `[RCLike 𝕜]` (`ℝ` or `ℂ`) and any Hermitian Hamiltonian `H : Matrix m m 𝕜`, this module establishes the exact inverse-temperature (`β : ℝ`) thermodynamic differentiation formulas for the Gibbs state `Matrix.gibbsDensity H β⁻¹`, energy expectation, energy variance, and von Neumann entropy, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Quantum observable variance inequality**: for every density matrix `ρ` and Hermitian observable `A`, `(re Tr (ρ * A))^2 ≤ re Tr (ρ * A^2)` holds for arbitrary (possibly non-commuting) `ρ` and `A`, via `((A - μ • 1) * ρ * (A - μ • 1)ᴴ) ≥ 0`.
2. **Gibbs expectation, variance, and spectral formulas**: for `H` Hermitian and `β : ℝ`, defines `Matrix.gibbsExpectation H β A` and `Matrix.gibbsVariance H β A`, proves nonnegativity and spectral representations via `hH.eigenvalues` and `Real.exp (-β * hH.eigenvalues i)`, and characterizes strict positivity of `gibbsVariance H β H` by non-constancy of the spectrum.
3. **Thermodynamic entropy derivative**: proves the unconditional identity `S(gibbsDensity H β⁻¹) = β * gibbsExpectation H β H + log (re Tr (exp (-β • H)))` for all `β : ℝ`, differentiates the log-partition function and Gibbs energy expectation with respect to `β`, and proves `HasDerivAt (fun b ↦ (gibbsDensity H b⁻¹).vonNeumannEntropy) (-β * Var_β(H)) β` for every `β : ℝ` (strictly negative for `β > 0`, zero at `β = 0`, and strictly positive for `β < 0` whenever `H` has at least two distinct eigenvalues).

**Main definitions**

- `Matrix.gibbsExpectation`: quantum expectation value `re Tr (gibbsDensity H β⁻¹ * A)` of an observable `A` in the Gibbs state of `H` at inverse temperature `β`.
- `Matrix.gibbsVariance`: quantum variance `⟨A ^ 2⟩_β - ⟨A⟩_β ^ 2` of an observable `A` in the Gibbs state of `H` at inverse temperature `β`.

**Main results**

- `Matrix.IsDensityMatrix.re_trace_mul_sq_sub_sq_nonneg`, `Matrix.IsDensityMatrix.gibbsVariance_nonneg_general`, `Matrix.IsHermitian.gibbsVariance_nonneg`: quantum variance inequalities without commutativity.
- `Matrix.gibbsExpectation_def`, `Matrix.gibbsVariance_def`: definitional unfolding identities.
- `Matrix.IsHermitian.re_trace_gibbsDensity_mul_cfc`, `Matrix.IsHermitian.gibbsExpectation_self_eq_div`, `Matrix.IsHermitian.gibbsExpectation_sq_self_eq_div`, `Matrix.IsHermitian.gibbsVariance_self_eq_sum_pairs`, `Matrix.IsHermitian.gibbsVariance_self_pos_of_ne_eigenvalues`, `Matrix.IsHermitian.vonNeumannEntropy_gibbsDensity_inv`: spectral formulas and strict positivity for non-scalar Hamiltonians.
- `Matrix.IsHermitian.hasDerivAt_re_trace_exp_neg_smul`, `Matrix.IsHermitian.hasDerivAt_log_re_trace_exp_neg_smul`, `Matrix.IsHermitian.hasDerivAt_gibbsExpectation_self`, `Matrix.IsHermitian.hasDerivAt_vonNeumannEntropy_gibbsDensity`: exact inverse-temperature thermodynamic derivatives.
- `Matrix.exists_pauliZ_gibbsEntropy_deriv_sign_flip`: two-level Pauli-Z sign-flip witness.

**Literature-linked results**

- *theorem, exact match* — Defines expectation values and quantum variance of Hermitian observables in finite-dimensional Gibbs states exp(-beta H) / Z(beta). (2 declarations; Watrous 2018; Bhatia 1997; Lieb 1973)
- *theorem, exact match* — Proves exact partition-function and internal-energy derivatives and the inverse-temperature entropy derivative dS/dbeta = -beta * Var_beta(H). (9 declarations; Watrous 2018; Lieb 1973; Bhatia 1997)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Lieb 1973](https://doi.org/10.1016/0001-8708(73)90011-x), *Convex trace functions and the Wigner-Yanase-Dyson conjecture*


### GKSL Lindblad Generators, Conditional Complete Positivity, and Variance Decay

`PaperLib.InformationTheory.Quantum.LindbladDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/LindbladDecay.lean) · 62 public theorems · 18 definitions · 1,392 lines

Flags: 2 formalization caveats

This module develops finite-dimensional Gorini–Kossakowski–Sudarshan–Lindblad (GKSL) quantum Markov semigroups on `Matrix n n ℂ`, the Hilbert–Schmidt Heisenberg dual superoperator, conditional complete positivity and the full GKSL generator characterization theorem, existence of stationary density matrices via Cesàro averaging, the exact carré-du-champ identity, finite-time Kadison–Schwarz positivity, $L^2(\sigma)$ variance exponential decay under a Poincaré spectral-gap inequality, GNS detailed balance (`IsGNSReversible`), and concrete depolarizing and qubit thermal-damping examples with positive and negative separation witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`expSuperop`, `expSuperop_zero`, `expSuperop_add`, `expSuperop_comm_gen`, `hasDerivAt_expSuperop_apply`, `heisenbergDual`, `trace_conjTranspose_mul_heisenbergDual`, `heisenbergDual_eq_iff`, `heisenbergDual_id`, `heisenbergDual_comp`, `heisenbergDual_heisenbergDual`, `heisenbergDual_expSuperop`, `heisenbergDual_one_eq_zero_iff`, `heisenbergDual_one_eq_one_iff`, `trace_mul_heisenbergDual_of_conjTranspose`, `heisenbergDual_conjTranspose`, `isCPMap_heisenbergDual_of_isCPMap`, `GKSLLindbladGenerator`, `toLinearMap`, `toLinearMap_def`, `toLinearMap_apply`, `toLinearMap_conjTranspose`, `trace_toLinearMap_apply`, `heisenbergDual`, `heisenbergDual_def`, `heisenbergDual_apply`, `heisenbergDual_conjTranspose`, `heisenbergDual_one`, `semigroup`, `semigroup_def`, `semigroup_apply`, `semigroup_zero`, `semigroup_add`, `heisenbergSemigroup`, `heisenbergSemigroup_def`, `heisenbergSemigroup_apply`, `heisenbergSemigroup_eq_expSuperop`, `heisenbergSemigroup_zero`, `heisenbergSemigroup_add`, `semigroup_isQuantumChannel` …

**Literature-linked results**

- *theorem, close match* — Defines finite-dimensional GKSL generators, conditional complete positivity, Heisenberg dual semigroups, and noncommutative L^2 variance. (8 declarations; Lindblad 1976; Gorini, Kossakowski & Sudarshan 1976; Spohn 1976)
- *theorem, exact match* — Proves the finite-dimensional GKSL characterization theorem, stationary-state existence, finite-time Kadison–Schwarz inequality, and exponential variance decay. (8 declarations; Lindblad 1976; Gorini, Kossakowski & Sudarshan 1976; Spohn 1976; Watrous 2018)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Bakry, Gentil & Ledoux 2014](https://doi.org/10.1007/978-3-319-00227-9), *Analysis and Geometry of Markov Diffusion Operators*; [Nielsen & Chuang 2000](https://zbmath.org/?q=an:1049.81015), *Quantum Computation and Quantum Information*; [Lindblad 1976](https://doi.org/10.1007/bf01608499), *On the generators of quantum dynamical semigroups*; [Gorini, Kossakowski & Sudarshan 1976](https://doi.org/10.1063/1.522979), *Completely positive dynamical semigroups of N-level systems*; [Spohn 1976](https://doi.org/10.1016/0034-4877(76)90040-9), *Approach to equilibrium for completely positive dynamical semigroups of N-level systems*


### Quantum Max-Relative Entropy, Max-Information, Naimark Dilation, and Projector Rank

`PaperLib.InformationTheory.Quantum.MaxInformation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/MaxInformation.lean) · 37 public theorems · 6 definitions · 1,498 lines

This module develops foundational finite-dimensional quantum information theory over `ℂ`:

- **Max-relative entropy and max-information**: `PaperLib.Quantum.maxRelativeEntropy` and `PaperLib.Quantum.maxInformation` (Datta 2009; Jain–Radhakrishnan–Sen 2003), together with their operational characterizations on classical–quantum states (`PaperLib.Quantum.cqState`).
- **Dimension and monotonicity bounds**: the cq-state domination inequalities `ρ_XA ≤ 1 ⊗ ρ_A` and `ρ_XA ≤ ρ_X ⊗ 1`, monotonicity of `I_max` under Kraus/CPTP channels, the Berta–Christandl–Renner dimension bound `I_max(A : B)_ρ ≤ 2 log₂ min(|A|, |B|)`, and the product-marginal bound `I_max(X : B D)_ρ ≤ 2 log₂ |D|` when `ρ_XB = ρ_X ⊗ ρ_B`.
- **Naimark dilation**: both the general `t`-outcome unitary dilation and the explicit two-outcome block-unitary dilation into projective measurements.
- **Frobenius norm of projectors**: `‖Π‖_F² = rank(Π)` for any orthogonal projector `Π`.

**Main definitions**

- `PaperLib.Quantum.cqState`: classical–quantum state `∑ x, p(x) |x⟩⟨x| ⊗ ρ(x)`.
- `PaperLib.Quantum.maxRelativeEntropy`: `D_max(ρ ‖ σ) = inf {λ ∈ ℝ | ρ ≤ 2^λ σ}`.
- `PaperLib.Quantum.maxInformation`: `I_max(A : B)_ρ = inf_{σ_B} D_max(ρ_AB ‖ ρ_A ⊗ σ_B)`.
- `PaperLib.Quantum.frobeniusNormSq`: squared Frobenius (Hilbert–Schmidt) norm `Re Tr(Aᴴ A)`.
- `PaperLib.Quantum.IsKrausChannel`: finite Kraus family `{K_j}` satisfying `∑_j K_jᴴ K_j = 1`.
- `PaperLib.Quantum.krausApply`: CPTP action `ρ ↦ ∑_j K_j ρ K_jᴴ`.

**Main results**

- `PaperLib.Quantum.isDensityMatrix_le_one`: every density matrix satisfies `ρ ≤ 1`.
- `PaperLib.Quantum.cqState_le_one_kronecker`, `PaperLib.Quantum.cqState_le_kronecker_one`: domination bounds for classical–quantum states.
- `PaperLib.Quantum.maxInformation_kraus_le`: data-processing monotonicity of `I_max`.
- `PaperLib.Quantum.maxInformation_cqState_le_logb_card`: `I_max(X : A)_ρ ≤ log₂ |A|`.
- `PaperLib.Quantum.maxInformation_le_two_mul_logb_min`: `I_max(A : B)_ρ ≤ 2 log₂ min(|A|, |B|)` (Berta–Christandl–Renner, Lemma B.7).
- `PaperLib.Quantum.maxInformation_le_two_mul_logb_of_product_marginal`: `I_max(X : B D)_ρ ≤ 2 log₂ |D|` when `ρ_XB = ρ_X ⊗ ρ_B`.
- `PaperLib.Quantum.naimark_dilation`, `PaperLib.Quantum.naimark_two_outcome_projective`: Naimark's dilation theorem (general and two-outcome explicit form).
- `PaperLib.Quantum.frobeniusNormSq_eq_rank_of_isProjection`: `‖Π‖_F² = rank(Π)`.

**Sources**: [Berta, Christandl & Renner 2011](https://doi.org/10.1007/s00220-011-1309-7), *The Quantum Reverse Shannon Theorem Based on One-Shot Information Theory*; [Datta 2009](https://doi.org/10.1109/tit.2009.2018325), *Min- and Max-Relative Entropies and a New Entanglement Monotone*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*


### Positive Operator-Valued Measures and Compatible Projective Measurements

`PaperLib.InformationTheory.Quantum.Measurement.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/Measurement/Basic.lean) · 44 public theorems · 13 definitions · 821 lines

Finite-dimensional quantum measurement theory over `[RCLike 𝕜]` (`ℝ` or `ℂ`) on matrix algebras `Matrix d d 𝕜`:

- Computational basis rank-one projectors `PaperLib.Matrix.ketbra` (`|y⟩⟨y|`) and trace-duality / positivity helpers for `Matrix.PosSemidef` and `Matrix.IsDensityMatrix` under Kronecker products (`Matrix.kronecker`, `Matrix.piKronecker`).
- Positive Operator-Valued Measures (`PaperLib.Matrix.POVM d V 𝕜`) with outcome probabilities `PaperLib.Matrix.POVM.prob`, induced probability mass functions `PaperLib.Matrix.POVM.pmf`, expectation values `PaperLib.Matrix.POVM.expectation`, tensor products (`PaperLib.Matrix.POVM.kronecker`, `PaperLib.Matrix.POVM.piKronecker`), and classical post-processing (`PaperLib.Matrix.POVM.coarseGrain`).
- Sharp (projective) measurements (`PaperLib.Matrix.POVM.IsSharp`) and mutual orthogonality of distinct outcome projectors (`PaperLib.Matrix.POVM.IsSharp.mul_of_ne`).
- Mutual compatibility (`PaperLib.Matrix.POVM.AreCompatible`) and joint commuting product measurements (`PaperLib.Matrix.POVM.commProd`) with exact marginal recovery (`PaperLib.Matrix.POVM.sum_prob_commProd_eq`).

**Main definitions**

- `PaperLib.Matrix.ketbra`, `PaperLib.Matrix.POVM`, `PaperLib.Matrix.POVM.prob`, `PaperLib.Matrix.POVM.pmf`, `PaperLib.Matrix.POVM.expectation`, `PaperLib.Matrix.POVM.computationalBasis`, `PaperLib.Matrix.POVM.kronecker`, `PaperLib.Matrix.POVM.piKronecker`, `PaperLib.Matrix.POVM.coarseGrain`, `PaperLib.Matrix.POVM.IsSharp`, `PaperLib.Matrix.POVM.AreCompatible`, `PaperLib.Matrix.POVM.noncommProdFinset`, `PaperLib.Matrix.POVM.commProd`.

**Main results**

- `PaperLib.Matrix.IsDensityMatrix.kronecker`, `PaperLib.Matrix.IsDensityMatrix.piKronecker`, `PaperLib.Matrix.POVM.pmf_coarseGrain`, `PaperLib.Matrix.POVM.IsSharp.mul_of_ne`, `PaperLib.Matrix.POVM.IsSharp.commute`, `PaperLib.Matrix.POVM.IsSharp.kronecker`, `PaperLib.Matrix.POVM.IsSharp.coarseGrain`, `PaperLib.Matrix.POVM.sum_prob_commProd_eq`, `PaperLib.Matrix.POVM.map_eval_pmf_commProd`.

**Literature-linked results**

- *theorem, close match* — Mutual orthogonality and commutativity of sharp POVM projectors, coarse-graining closure, and marginal recovery for joint commuting measurements. (6 declarations; Oszmaniec, Guerini, Wittek & Acín 2017)

**Sources**: [Busch, Lahti, Pellonpää & Ylinen 2016](https://doi.org/10.1007/978-3-319-43389-9), *Quantum Measurement*; [Oszmaniec, Guerini, Wittek & Acín 2017](https://doi.org/10.1103/physrevlett.119.190501), *Simulating Positive-Operator-Valued Measures with Projective Measurements*


### Concentration Inequalities for Quantum Measurements

`PaperLib.InformationTheory.Quantum.Measurement.Concentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/Measurement/Concentration.lean) · 17 public theorems · 3 definitions · 455 lines

Probability measures, ensemble-average density matrices, and Hoeffding-type concentration bounds for independent and identically distributed quantum measurements under standard Lean axioms:

- Ensemble-average density matrices `PaperLib.Matrix.ensembleAvg`, convexity closure `PaperLib.Matrix.IsDensityMatrix.ensembleAvg`, and Born-rule / expectation linearity (`PaperLib.Matrix.POVM.prob_ensembleAvg`, `PaperLib.Matrix.POVM.expectation_ensembleAvg`).
- Identification of the outcome law of `n`-fold tensor-product POVM measurements `PaperLib.Matrix.POVM.piKronecker` on `ρ^{\otimes n}` (and of measuring `n` i.i.d. random density matrices drawn from an ensemble `p`) with the product measure `PaperLib.Matrix.POVM.iidMeasure`.
- One-sided and two-sided quantum Hoeffding bounds (`PaperLib.Matrix.POVM.measure_empiricalMean_sub_expectation_ge_le`, `PaperLib.Matrix.POVM.measure_expectation_sub_empiricalMean_ge_le`, `PaperLib.Matrix.POVM.measure_abs_empiricalMean_sub_expectation_ge_le`, `PaperLib.Matrix.POVM.measure_abs_empiricalMean_sub_expectation_ge_le_half`, `PaperLib.Matrix.POVM.iidEnsemble_abs_empiricalMean_sub_expectation_ge_le_half`).

**Main definitions**

- `PaperLib.Matrix.ensembleAvg`
- `PaperLib.Matrix.POVM.iidEnsembleJointPMF`
- `PaperLib.Matrix.POVM.iidMeasure`

**Main results**

- `PaperLib.Matrix.posSemidef_ensembleAvg`, `PaperLib.Matrix.trace_ensembleAvg`, `PaperLib.Matrix.IsDensityMatrix.ensembleAvg`
- `PaperLib.Matrix.POVM.prob_ensembleAvg`, `PaperLib.Matrix.POVM.expectation_ensembleAvg`
- `PaperLib.Matrix.POVM.map_snd_iidEnsembleJointPMF`, `PaperLib.Matrix.POVM.piKronecker_pmf_toMeasure_eq_pi`, `PaperLib.Matrix.POVM.piKronecker_pmf_toMeasure_eq_iidMeasure`, `PaperLib.Matrix.POVM.toMeasure_map_snd_iidEnsembleJointPMF`
- `PaperLib.Matrix.POVM.measure_empiricalMean_sub_expectation_ge_le`, `PaperLib.Matrix.POVM.measure_expectation_sub_empiricalMean_ge_le`, `PaperLib.Matrix.POVM.measure_abs_empiricalMean_sub_expectation_ge_le`, `PaperLib.Matrix.POVM.measure_abs_empiricalMean_sub_expectation_ge_le_half`, `PaperLib.Matrix.POVM.iidEnsemble_abs_empiricalMean_sub_expectation_ge_le_half`

**Literature-linked results**

- *theorem, close match* — One-sided and two-sided Hoeffding exponential tail bounds for empirical means of repeated i.i.d. bounded quantum POVM measurements. (5 declarations; Hoeffding 1963)

**Sources**: [Holevo 2011](https://doi.org/10.1007/978-88-7642-378-9), *Probabilistic and Statistical Aspects of Quantum Theory*; [Hoeffding 1963](https://doi.org/10.1080/01621459.1963.10500830), *Probability Inequalities for Sums of Bounded Random Variables*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*


### Informationally Complete POVMs and Kraus State Reduction

`PaperLib.InformationTheory.Quantum.Measurement.InfoComplete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/Measurement/InfoComplete.lean) · 29 public theorems · 7 definitions · 933 lines

Finite-dimensional theory of informationally complete Positive Operator-Valued Measures (POVMs) on complex matrix algebras `Matrix d d ℂ` under standard Lean axioms:

- **Informational completeness** (`PaperLib.Matrix.POVM.IsInfoComplete`): every Hermitian matrix lies in the real linear span of the measurement operators `{M v | v : V}`, equivalently `{M v | v : V}` spans `Matrix d d ℂ` over `ℂ` (`PaperLib.Matrix.POVM.isInfoComplete_iff_span_complex_eq_top`), equivalently the real (or complex) span has dimension `(Fintype.card d) ^ 2` (`PaperLib.Matrix.POVM.isInfoComplete_iff_finrank_span`, `PaperLib.Matrix.POVM.isInfoComplete_iff_finrank_span_complex`), yielding `(Fintype.card d) ^ 2` linearly independent Hermitian operators (`PaperLib.Matrix.POVM.exists_linearIndependent_of_isInfoComplete`).
- **Tomographic state discrimination**: injectivity of Born-rule outcome probabilities on Hermitian operators (`PaperLib.Matrix.POVM.IsInfoComplete.prob_injective`) and full equivalence with injectivity on density matrices (`PaperLib.Matrix.POVM.isInfoComplete_iff_prob_injective_on_isDensityMatrix`).
- **Minimal completeness and overcompleteness** (`PaperLib.Matrix.POVM.IsMinimallyComplete`, `PaperLib.Matrix.POVM.IsOvercomplete`): the outcome lower bound `Fintype.card d ^ 2 ≤ Fintype.card V` (`PaperLib.Matrix.POVM.card_outcomes_ge_sq_of_isInfoComplete`), failure of informational completeness for sharp projective measurements in dimension `≥ 2` (`PaperLib.Matrix.POVM.IsSharp.not_isInfoComplete`), and unique real operator expansion `ρ = ∑ v, (ξ v : ℂ) • M v` for minimally complete POVMs (`PaperLib.Matrix.POVM.IsMinimallyComplete.existsUnique_expand`).
- **Kraus realizations and post-measurement states** (`PaperLib.Matrix.POVM.ofKraus`, `PaperLib.Matrix.POVM.postMeasurementState`): density-matrix preservation under conditioning on nonzero measurement outcomes (`PaperLib.Matrix.POVM.postMeasurementState_isDensityMatrix`, `PaperLib.Matrix.POVM.postMeasurementState_isDensityMatrix_of_prob_pos`).

**Main definitions**

- `PaperLib.Matrix.POVM.IsInfoComplete`
- `PaperLib.Matrix.POVM.IsMinimallyComplete`
- `PaperLib.Matrix.POVM.IsOvercomplete`
- `PaperLib.Matrix.POVM.ofKraus`
- `PaperLib.Matrix.POVM.postMeasurementState`

**Main results**

- `PaperLib.Matrix.POVM.isInfoComplete_iff_span_complex_eq_top`, `PaperLib.Matrix.POVM.finrank_span_real_eq_finrank_span_complex`, `PaperLib.Matrix.POVM.isInfoComplete_iff_finrank_span`, `PaperLib.Matrix.POVM.isInfoComplete_iff_finrank_span_complex`, `PaperLib.Matrix.POVM.exists_linearIndependent_of_isInfoComplete`
- `PaperLib.Matrix.POVM.IsInfoComplete.prob_injective`, `PaperLib.Matrix.POVM.isInfoComplete_iff_prob_injective_on_isDensityMatrix`
- `PaperLib.Matrix.POVM.card_outcomes_ge_sq_of_isInfoComplete`, `PaperLib.Matrix.POVM.IsSharp.not_isInfoComplete`, `PaperLib.Matrix.POVM.IsMinimallyComplete.linearIndependent`, `PaperLib.Matrix.POVM.IsMinimallyComplete.existsUnique_expand`
- `PaperLib.Matrix.POVM.prob_ofKraus`, `PaperLib.Matrix.POVM.postMeasurementState_isDensityMatrix`, `PaperLib.Matrix.POVM.postMeasurementState_isDensityMatrix_of_prob_pos`

**Literature-linked results**

- *theorem, exact match* — Equivalence of informational completeness with tomographic injectivity on density matrices and spanning dimension d², the |V| ≥ d² outcome lower bound, and unique dual-frame state expansion for minimally complete POVMs. (6 declarations; Renes, Blume-Kohout, Scott & Caves 2004)
- *theorem, close match* — Impossibility of informational completeness for sharp projective measurements in dimension d ≥ 2 and Kraus post-measurement density-matrix reduction. (2 declarations; Appleby 2005)

**Sources**: [Renes, Blume-Kohout, Scott & Caves 2004](https://doi.org/10.1063/1.1737053), *Symmetric informationally complete quantum measurements*; [Appleby 2005](https://doi.org/10.1063/1.1896384), *Symmetric informationally complete-positive operator valued measures and the extended Clifford group*; [Busch, Lahti, Pellonpää & Ylinen 2016](https://doi.org/10.1007/978-3-319-43389-9), *Quantum Measurement*


### Adaptive Quantum Learning Trees and Rank-One Measurements

`PaperLib.InformationTheory.Quantum.Measurement.LearningTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/Measurement/LearningTree.lean) · 56 public theorems · 18 definitions · 953 lines

Finite-dimensional mathematical framework for adaptive quantum learning protocols over $\mathbb{C}$:

- **Pure-state density operators and quadratic forms**: `PaperLib.Matrix.pureDensity` ($|\phi\rangle\langle\phi|$) and `PaperLib.Matrix.quadFormRe` ($\mathrm{Re}\,\langle\phi, A\phi\rangle$), together with Hermiticity, positive semidefiniteness, trace normalization, and trace-pairing identities.
- **Rank-one POVMs**: `PaperLib.Matrix.RankOnePOVM d V`, representing positive operator-valued measures $M_s = w_s |\phi_s\rangle\langle\phi_s|$ with $w_s \ge 0$, $\|\phi_s\|_2 = 1$, and $\sum_{s \in V} w_s |\phi_s\rangle\langle\phi_s| = I_d$, with conversion `PaperLib.Matrix.RankOnePOVM.toPOVM` and Born-rule evaluation on arbitrary states and on the maximally mixed state $I_d / |d|$.
- **Adaptive state-learning trees**: `PaperLib.Matrix.POVM.StateLearningTree d V T` and `PaperLib.Matrix.POVM.RankOneStateLearningTree d V T` for $T$-round adaptive measurement trees, with transcript probability distributions `leafProb`, normalization `sum_leafProb_eq_one`, exact likelihood-ratio factorization relative to $I_d / |d|$ (`leafProb_eq_inv_card_smul_one_mul`), and perturbation product expansion (`leafProb_perturbation_eq`).
- **Adaptive channel-learning trees**: `PaperLib.Matrix.POVM.ChannelLearningTree d anc V T` for $T$-round ancilla-assisted adaptive channel queries via `PaperLib.QuantumChannel.tensorId`, with transcript normalization `sum_leafProb_eq_one` for every completely positive trace-preserving (CPTP) map.
- **Bounded-quantum-memory learning trees**: `PaperLib.Matrix.POVM.BoundedMemoryTree d dM V T` modeling $T$-round protocols with a $d_M$-dimensional quantum memory register updated via joint Kraus operators and partial trace (`Matrix.partialTraceLeft`), with positivity and trace normalization.
- **Concrete witnesses**: positive `Fin 2` witnesses for all four tree/POVM structures and a negative witness showing `PaperLib.Matrix.pureDensity (0 : Fin 2 → ℂ)` is not a density matrix.

**Main definitions**

- `PaperLib.Matrix.pureDensity`, `PaperLib.Matrix.quadFormRe`, `PaperLib.Matrix.RankOnePOVM`, `PaperLib.Matrix.RankOnePOVM.toPOVM`, `PaperLib.Matrix.computationalBasisRankOnePOVM`.
- `PaperLib.Matrix.POVM.prefixTranscript`, `PaperLib.Matrix.POVM.StateLearningTree`, `PaperLib.Matrix.POVM.StateLearningTree.leafProb`, `PaperLib.Matrix.POVM.RankOneStateLearningTree`, `PaperLib.Matrix.POVM.RankOneStateLearningTree.toStateLearningTree`, `PaperLib.Matrix.POVM.RankOneStateLearningTree.leafProb`.
- `PaperLib.Matrix.POVM.ChannelLearningTree`, `PaperLib.Matrix.POVM.ChannelLearningTree.leafProb`, `PaperLib.Matrix.POVM.BoundedMemoryTree`, `PaperLib.Matrix.POVM.BoundedMemoryTree.memStep`, `PaperLib.Matrix.POVM.BoundedMemoryTree.nodeState`, `PaperLib.Matrix.POVM.BoundedMemoryTree.leafState`, `PaperLib.Matrix.POVM.BoundedMemoryTree.leafProb`.

**Main results**

- `PaperLib.Matrix.isDensityMatrix_pureDensity`, `PaperLib.Matrix.trace_pureDensity_mul`, `PaperLib.Matrix.re_trace_pureDensity_mul`.
- `PaperLib.Matrix.RankOnePOVM.toPOVM_prob_eq`, `PaperLib.Matrix.RankOnePOVM.sum_weight_eq_card`, `PaperLib.Matrix.RankOnePOVM.toPOVM_prob_inv_card_smul_one`.
- `PaperLib.Matrix.POVM.StateLearningTree.sum_leafProb_eq_one`, `PaperLib.Matrix.POVM.RankOneStateLearningTree.leafProb_eq_inv_card_smul_one_mul`, `PaperLib.Matrix.POVM.RankOneStateLearningTree.leafProb_perturbation_eq`, `PaperLib.Matrix.POVM.ChannelLearningTree.sum_leafProb_eq_one`, `PaperLib.Matrix.POVM.BoundedMemoryTree.sum_leafProb_eq_one`.
- `PaperLib.Matrix.exists_rankOnePOVM_fin_two`, `PaperLib.Matrix.POVM.exists_rankOneStateLearningTree_fin_two`, `PaperLib.Matrix.POVM.exists_channelLearningTree_fin_two`, `PaperLib.Matrix.POVM.exists_boundedMemoryTree_fin_two`, `PaperLib.Matrix.not_isDensityMatrix_pureDensity_zero`.

**Literature-linked results**

- *theorem, exact match* — Simplex normalization of leaf transcript probabilities across state, channel, and bounded-memory learning trees, and likelihood-ratio factorization relative to the maximally mixed state for adaptive rank-one POVM trees. (6 declarations; Huang, Kueng & Preskill 2021)

**Sources**: [Huang, Kueng & Preskill 2021](https://doi.org/10.1103/physrevlett.126.190505), *Information-Theoretic Bounds on Quantum Advantage in Machine Learning*; [Busch, Lahti, Pellonpää & Ylinen 2016](https://doi.org/10.1007/978-3-319-43389-9), *Quantum Measurement*


### Multiqubit Pauli Group and Symplectic Phase Space

`PaperLib.InformationTheory.Quantum.PauliGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/PauliGroup.lean) · 25 public theorems · 6 definitions · 521 lines

This module defines the `n`-qubit Hermitian Pauli operators `PaperLib.Quantum.pauli` indexed by the `2n`-dimensional `ZMod 2` symplectic phase space `PaperLib.Quantum.SympVec n`, and proves their fundamental algebraic and trace-completeness identities:

- Hermiticity, involution (`P_u² = 1`), multiplication phase, and symplectic commutation `P_u P_v = (-1)^{[u, v]} P_v P_u`.
- Trace orthogonality and the SWAP completeness identity `∑_u (P_u a₁ b₁)(P_u a₂ b₂) = 2^n δ_{a₁, b₂} δ_{a₂, b₁}`.
- Pairwise, triple, and commuting-pair triple Pauli trace identities used in stabilizer design and classical shadow analysis.

**Main definitions**

- `PaperLib.Quantum.pauli1`, `PaperLib.Quantum.pauliPhase1`: single-qubit Hermitian Pauli matrices and their multiplication phases.
- `PaperLib.Quantum.SympVec`, `PaperLib.Quantum.sympForm`: `2n`-dimensional `ZMod 2` phase space and its canonical symplectic inner product.
- `PaperLib.Quantum.pauli`, `PaperLib.Quantum.pauliPhase`: `n`-qubit Hermitian Pauli matrices and their multiplication phases.

**Main results**

- `PaperLib.Quantum.pauli_comm`: `P_u P_v = (-1)^{[u, v]} P_v P_u`.
- `PaperLib.Quantum.pauli_swap_completeness`: `∑_u (P_u a₁ b₁)(P_u a₂ b₂) = 2^n δ_{a₁, b₂} δ_{a₂, b₁}`.
- `PaperLib.Quantum.sum_trace_pauli_mul_trace_pauli`: `∑_u Tr(A P_u) Tr(B P_u) = 2^n Tr(A B)`.
- `PaperLib.Quantum.sum_trace_pauli_triple`: `∑_{u,v} Tr(A P_u) Tr(B P_v) Tr(C P_u P_v) = 4^n Tr(A B C)`.
- `PaperLib.Quantum.sum_commuting_trace_pauli_triple`: `∑_{[u,v]=0} Tr(A P_u) Tr(B P_v) Tr(C P_u P_v) = (4^n / 2) (Tr(A B C) + Tr(A C B))`.

**Sources**: [Webb 2016](https://doi.org/10.26421/qic16.15-16-8), *The Clifford group forms a unitary 3-design*; [Gottesman 1997](https://doi.org/10.7907/rzr7-dt72.), *Stabilizer Codes and Quantum Error Correction*


### Multi-Qubit Pauli Strings, Symplectic Inner Products, and Hilbert-Space Realizations

`PaperLib.InformationTheory.Quantum.PauliString` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/PauliString.lean) · 32 public theorems · 18 definitions · 620 lines

This module formalizes phase-free $n$-qubit and finite-indexed Pauli strings (`SinglePauli`, `PauliString`), their binary symplectic decomposition into $X$- and $Z$-support vectors over $\mathbb{F}_2$ (`pauliXPart`, `pauliZPart`, `pauliEquivXZ`), the symplectic inner product (`symplecticInner`) and commutation predicate (`PauliCommutes`), and the faithful representation of Pauli strings as unitary linear operators on `QubitSpace n` (`PauliString.toOp`), proving the exact equivalence between operator commutation/anticommutation on `QubitSpace n` and vanishing/unit symplectic inner product.

**Main declarations**

- `PaperLib.QuantumInformation.SinglePauli`, `PaperLib.QuantumInformation.SinglePauli.xBit`, `PaperLib.QuantumInformation.SinglePauli.zBit`, `PaperLib.QuantumInformation.SinglePauli.ofXZ`, `PaperLib.QuantumInformation.SinglePauli.equivXZ`, `PaperLib.QuantumInformation.SinglePauli.toOp`: single-qubit Pauli letters $\{I, X, Z, Y\}$, symplectic coordinates, and single-site operators.
- `PaperLib.QuantumInformation.PauliString`, `PaperLib.QuantumInformation.pauliWeight`, `PaperLib.QuantumInformation.pauliXPart`, `PaperLib.QuantumInformation.pauliZPart`, `PaperLib.QuantumInformation.pauliOfXZ`, `PaperLib.QuantumInformation.pauliEquivXZ`, `PaperLib.QuantumInformation.pauliStringZ`, `PaperLib.QuantumInformation.pauliStringX`: finite-indexed Pauli strings, Hamming/Pauli weight, and binary symplectic isomorphism.
- `PaperLib.QuantumInformation.symplecticInner`, `PaperLib.QuantumInformation.PauliCommutes`: symplectic inner product over $\mathbb{F}_2$ and commutation predicate.
- `PaperLib.QuantumInformation.PauliString.toOp`, `PaperLib.QuantumInformation.commutatorOp_pauliString_toOp_eq_zero_iff`, `PaperLib.QuantumInformation.anticommutatorOp_pauliString_toOp_eq_zero_iff`: Hilbert-space operator realization on `QubitSpace n` and operator-symplectic equivalence.

**Literature-linked results**

- *theorem, exact match* — Bijection between phase-free n-qubit Pauli strings and F₂ⁿ × F₂ⁿ and exact correspondence between operator commutation/anticommutation and binary symplectic orthogonality. (6 declarations; Steane 1999)

**Sources**: [Calderbank & Shor 1996](https://doi.org/10.1103/physreva.54.1098), *Good quantum error-correcting codes exist*; [Steane 1999](https://doi.org/10.1109/18.796388), *Enlargement of Calderbank-Shor-Steane quantum codes*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*


### Quantum Pinsker's Inequality and 1-Strong Convexity of Negative von Neumann Entropy

`PaperLib.InformationTheory.Quantum.Pinsker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/Pinsker.lean) · 15 public theorems · 3 definitions · 793 lines

For finite-dimensional matrix algebras `Matrix n n 𝕜` over `[RCLike 𝕜]` (`ℝ` or `ℂ`), this module proves **quantum Pinsker's inequality** relating the Schatten-1 distance `‖ρ - σ‖₁` (and trace distance `T(ρ, σ) = ‖ρ - σ‖₁ / 2`) to the Umegaki quantum relative entropy `D(ρ ‖ σ)`: $$\frac{1}{2} \lVert \rho - \sigma \rVert_1^2 = 2 T(\rho, \sigma)^2 \le D(\rho \parallel \sigma).$$

**Main declarations**

- `Matrix.relativeEntropy_conj_unitary`, `Matrix.re_relativeEntropy_conj_unitary`
- `Matrix.PosDef.re_relativeEntropy_diagonal_le`
- `Matrix.IsHermitian.schattenNorm_one_eq_sum_abs_eigenvalues`
- `Matrix.IsDensityMatrix.half_sq_schattenNorm_one_le_re_relativeEntropy_of_posDef`, `Matrix.IsDensityMatrix.two_mul_sq_traceDist_le_re_relativeEntropy_of_posDef`
- `Matrix.IsDensityMatrix.half_sq_schattenNorm_one_le_re_relativeEntropy`, `Matrix.IsDensityMatrix.half_sq_schattenNorm_one_le_neg_vonNeumannEntropy_sub`, `Matrix.IsDensityMatrix.two_mul_sq_traceDist_le_re_relativeEntropy`
- `Matrix.IsDensityMatrix.half_sq_schattenNorm_one_le_relativeEntropy`, `Matrix.IsDensityMatrix.two_mul_sq_traceDist_le_relativeEntropy`
- `Matrix.IsDensityMatrix.neg_vonNeumannEntropy_bregman_ge_half_sq_schattenNorm_one`
- `Matrix.exists_strict_quantumPinsker_diagonal_fin_two`, `Matrix.exists_strict_quantumPinsker_noncomm_fin_two`, `Matrix.exists_eq_quantumPinsker_fin_two`

**Literature-linked results**

- *theorem, exact match* — Proves unitary invariance and diagonal pinching monotonicity of Umegaki relative entropy, quantum Pinsker's inequality, and 1-strong convexity of negative von Neumann entropy in Schatten-1 norm. (9 declarations; Hiai & Petz 1991; Carlen 2010; Lieb & Ruskai 1973; Winter 2016)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Nielsen & Chuang 2000](https://zbmath.org/?q=an:1049.81015), *Quantum Computation and Quantum Information*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Hiai & Petz 1991](https://doi.org/10.1007/bf02100287), *The proper formula for relative entropy and its asymptotics in quantum probability*; Carlen 2010, *Trace inequalities and quantum entropy: An introductory course*; [Lieb & Ruskai 1973](https://doi.org/10.1063/1.1666274), *Proof of the strong subadditivity of quantum-mechanical entropy*; [Winter 2016](https://doi.org/10.1007/s00220-016-2609-8), *Tight Uniform Continuity Bounds for Quantum Entropies: Conditional Entropy, Relative Entropy Distance and Energy Constraints*


### Sandwiched Rényi and Umegaki Data Processing Inequalities

`PaperLib.InformationTheory.Quantum.PositiveDataProcessing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/PositiveDataProcessing.lean) · 21 public theorems · 5 definitions · 1,483 lines

For finite-dimensional complex matrix algebras `Matrix m m ℂ`, this module establishes the Müller–Hermes–Reeb Hadamard three-lines proof of sandwiched Rényi monotonicity (`p > 1`), the Umegaki relative entropy data processing inequality for positive trace-preserving linear maps on positive definite matrices, arbitrary positive semidefinite matrices, and density matrices, partial trace and multipartite marginal monotonicity, the Gibbs-preserving free-energy and Landauer entropy-production inequalities, and concrete `Fin 2` non-vacuity and sharpness witnesses.

**Main declarations**

- `Matrix.PosDef.re_trace_sandwichedRenyi_map_le`: Müller–Hermes–Reeb sandwiched Rényi monotonicity for `p > 1` under positive trace-preserving maps.
- `Matrix.PosDef.relativeEntropy_map_le`, `Matrix.PosSemidef.relativeEntropy_map_le`, and `Matrix.IsDensityMatrix.relativeEntropy_map_le`: Umegaki relative entropy data processing inequality `relativeEntropy (Φ A) (Φ B) ≤ relativeEntropy A B` for positive trace-preserving maps `Φ`.
- `Matrix.PosSemidef.relativeEntropy_partialTraceRight_le`, `Matrix.IsDensityMatrix.relativeEntropy_partialTraceRight_le`, `Matrix.PosSemidef.relativeEntropy_partialTraceLeft_le`, `Matrix.IsDensityMatrix.relativeEntropy_partialTraceLeft_le`, `Matrix.PosSemidef.relativeEntropy_marginal_le`, and `Matrix.IsDensityMatrix.relativeEntropy_marginal_le`: partial-trace and multipartite marginal monotonicity of Umegaki relative entropy.
- `Matrix.IsHermitian.relativeEntropy_gibbsDensity_inv`, `Matrix.IsHermitian.re_trace_mul_sub_vonNeumannEntropy_map_le`, `Matrix.IsHermitian.mul_re_trace_sub_le_vonNeumannEntropy_sub`, `Matrix.IsHermitian.re_trace_mul_sub_mul_vonNeumannEntropy_map_le`, and `Matrix.IsUnitalMap.vonNeumannEntropy_le_map`: Gibbs-preserving free-energy monotonicity, Landauer's entropy-production inequality, and entropy increase under unital channels.
- `Matrix.exists_qubit_dephasing_strict_dataProcessing`, `Matrix.exists_bipartite_partialTraceRight_strict_dataProcessing`, `Matrix.exists_gibbs_thermalizing_strict_landauer`, `Matrix.exists_tracePreservingMap_not_isPositiveMap_strict_relativeEntropy`, and `Matrix.exists_isPositiveMap_not_tracePreservingMap_strict_relativeEntropy`: concrete `Fin 2` non-vacuity and hypothesis-sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Müller–Hermes–Reeb interpolation monotonicity of sandwiched Rényi divergences (p > 1), Umegaki relative entropy DPI under positive trace-preserving maps, Landauer free-energy monotonicity, and unital entropy increase. (11 declarations; Müller-Hermes & Reeb 2017; Müller-Lennert, Dupuis, Szehr et al. 2013; Wilde, Winter & Yang 2014; Beigi 2013)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Tomamichel 2016](https://doi.org/10.1007/978-3-319-21891-5), *Quantum Information Processing with Finite Resources*; [Müller-Hermes & Reeb 2017](https://doi.org/10.1007/s00023-017-0550-9), *Monotonicity of the Quantum Relative Entropy Under Positive Maps*; [Müller-Lennert, Dupuis, Szehr et al. 2013](https://doi.org/10.1063/1.4838856), *On quantum Rényi entropies: A new generalization and some properties*; [Wilde, Winter & Yang 2014](https://doi.org/10.1007/s00220-014-2122-x), *Strong Converse for the Classical Capacity of Entanglement-Breaking and Hadamard Channels via a Sandwiched Rényi Relative Entropy*; [Beigi 2013](https://doi.org/10.1063/1.4838855), *Sandwiched Rényi divergence satisfies data processing inequality*; [Lindblad 1975](https://doi.org/10.1007/bf01609396), *Completely positive maps and entropy inequalities*; [Uhlmann 1976](https://doi.org/10.1016/0034-4877(76)90060-4), *The “transition probability” in the state space of a *-algebra*


### Positive Matrix Maps, Russo–Dye Contractivity, and Complex Matrix Powers

`PaperLib.InformationTheory.Quantum.PositiveMaps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/PositiveMaps.lean) · 39 public theorems · 5 definitions · 890 lines

For finite-dimensional matrix algebras `Matrix m m 𝕜` over `[RCLike 𝕜]` (and over `ℂ`), this module extends `PaperLib.InformationTheory.QuantumEntropy.QuantumChannels` and `PaperLib.InformationTheory.QuantumChannel.Defs` with composition and identity closure for `Matrix.IsPositiveMap`, unital linear maps (`Matrix.IsUnitalMap`), positivity, trace-preservation, and unitality of standard channels (`Matrix.unitaryChannel`, `Matrix.kroneckerRightLM`, `Matrix.partialTraceRightCLM`, `Matrix.partialTraceLeftCLM`), duality equivalences for `Matrix.adjointMap`, Russo–Dye `ℓ²` operator-norm contractivity for 1-positive unital maps (`Matrix.l2_opNorm_map_le_of_isPositiveMap_isUnitalMap`), positive-semidefinite trace duality (`Matrix.norm_trace_mul_map_posSemidef_le`), and complex powers of positive definite matrices (`Matrix.PosDef.cpow`).

**Main declarations**

- `Matrix.IsPositiveMap.id`, `Matrix.IsPositiveMap.comp`, `Matrix.IsDensityMatrix.map_of_isPositiveMap`, and `Matrix.IsUnitalMap` (with `isUnitalMap_def`, `isUnitalMap_iff`, `IsUnitalMap.map_one`, `IsUnitalMap.id`, `IsUnitalMap.comp`).
- `Matrix.isPositiveMap_unitaryChannel`, `Matrix.isTracePreservingMap_unitaryChannel`, `Matrix.isUnitalMap_unitaryChannel`, `Matrix.isUnitalMap_unitaryChannel_of_mem_unitaryGroup`, `Matrix.kroneckerRightLM`, `Matrix.partialTraceRightCLM`, and `Matrix.partialTraceLeftCLM`.
- `Matrix.isPositiveMap_adjointMap_iff` and `Matrix.isUnitalMap_adjointMap_iff`.
- `Matrix.l2_opNorm_map_le_of_isPositiveMap_isUnitalMap` and `Matrix.norm_trace_mul_map_posSemidef_le`.
- `Matrix.PosDef.cpow` with `cpow_def`, `cpow_zero`, `cpow_one`, `cpow_add`, `cpow_ofReal_eq_rpow`, `posDef_cpow_ofReal`, `conjTranspose_cpow`, `conj_cpow_ofReal`, `mem_unitaryGroup_cpow_pure_imag`, `differentiable_cpow`, and `norm_cpow_le_on_strip`.

**Literature-linked results**

- *theorem, exact match* — Proves positivity/unitality adjoint duality, the Russo–Dye L^2 operator-norm contractivity theorem for positive unital maps, and complex matrix power differentiability and strip bounds. (13 declarations; Russo & Dye 1966; Choi 1975; Müller-Hermes & Reeb 2017; Bhatia 1997)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Russo & Dye 1966](https://doi.org/10.1215/s0012-7094-66-03346-1), *A note on unitary operators in C*-algebras*; [Choi 1975](https://doi.org/10.1016/0024-3795(75)90075-0), *Completely positive linear maps on complex matrices*; [Müller-Hermes & Reeb 2017](https://doi.org/10.1007/s00023-017-0550-9), *Monotonicity of the Quantum Relative Entropy Under Positive Maps*


### Pretty Good Measurement and Renes Optimality

`PaperLib.InformationTheory.Quantum.PrettyGoodMeasurement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/PrettyGoodMeasurement.lean) · 13 public theorems · 7 definitions · 734 lines

This module defines the guessing probability, optimal guessing probability, and Pretty Good Measurement (PGM, also called the square-root measurement) for finite classical–quantum ensembles, and proves the sharpened PGM optimality bound of Renes (2017):

**Main definitions**

- `PaperLib.Quantum.guessingProb`: guessing probability `∑ x, p(x) Re Tr(E_x ρ_x)` of a POVM.
- `PaperLib.Quantum.optGuessingProb`: optimal guessing probability `sup_M guessingProb p ρ M`.
- `PaperLib.Quantum.pgmPOVM`: the Pretty Good Measurement POVM `E_x = A^{-1/2} A_x A^{-1/2} + p(x)(1 - P_A)`.
- `PaperLib.Quantum.pgmGuessingProb`: guessing probability achieved by the PGM.
- `PaperLib.Quantum.renesPgmBound`: `g(x) = x^2 + (1 - x)^2 / (d - 1)`.

**Main results**

- `PaperLib.Quantum.pgm_guessingProb_ge_renesPgmBound`: for every POVM `M` and `d = |X| ≥ 2`, `pgmGuessingProb p ρ ≥ renesPgmBound d (guessingProb p ρ M)`.
- `PaperLib.Quantum.pgm_optimality`: Renes (2017) optimality bound `pgmGuessingProb p ρ ≥ renesPgmBound d (optGuessingProb p ρ)`.
- `PaperLib.Quantum.renesPgmBound_convexOn`: convexity of `g` on `ℝ`.
- `PaperLib.Quantum.renesPgmBound_mono`: monotonicity of `g` on `[1/d, 1]`.
- `PaperLib.Quantum.pgmPOVM_effect_sum_fiber`: PGM splitting identity `∑_{x ∈ f⁻¹(z)} E^{pgm}_x = E^{pgm, f}_z`.

**Sources**: [Barnum & Knill 2002](https://doi.org/10.1063/1.1459754), *Reversing quantum dynamics with near-optimal quantum and classical fidelity*


### Quadratic Extension `E / F`, Trace-Alternating Form, and Hermitian Duality

`PaperLib.InformationTheory.Quantum.QuadraticExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/QuadraticExtension.lean) · 27 public theorems · 5 definitions · 659 lines

Relative `q`-power Frobenius involution `PaperLib.FiniteField.quadraticFrobenius`, coordinate equivalence `PaperLib.FiniteField.quadraticCoordEquiv`, poset-isometric `F`-linear equivalence `PaperLib.QuantumInformation.symplecticToQuadraticEquiv` from `(J → F) × (J → F)` to `J → E`, trace-alternating form `PaperLib.FiniteField.traceAlternatingForm` and its orthogonal dual `PaperLib.AddSubgroup.traceAlternatingDual`, identification of the Hermitian dual `RingEquiv.galoisDual` with `PaperLib.AddSubgroup.traceAlternatingDual` (`PaperLib.FiniteField.coe_galoisDual_eq_traceAlternatingDual`), and unconditional existence of quadratic extensions over arbitrary finite fields (`PaperLib.FiniteField.exists_quadraticExtension`).

**Main declarations**

- `PaperLib.FiniteField.quadraticFrobenius`, `PaperLib.FiniteField.quadraticFrobenius_apply`, `PaperLib.FiniteField.quadraticFrobenius_involutive`, `PaperLib.FiniteField.quadraticFrobenius_eq_self_iff`, `PaperLib.FiniteField.quadraticFrobenius_sub_ne_zero`.
- `PaperLib.FiniteField.quadraticCoordMap_bijective`, `PaperLib.FiniteField.quadraticCoordEquiv`, `PaperLib.FiniteField.quadraticCoordEquiv_symm_apply`, `PaperLib.FiniteField.quadraticCoordEquiv_apply_add_smul`, `PaperLib.FiniteField.algebraMap_add_smul_eq_zero_iff`.
- `PaperLib.QuantumInformation.symplecticToQuadraticEquiv`, `PaperLib.QuantumInformation.symplecticToQuadraticEquiv_apply`, `PaperLib.QuantumInformation.symplecticToQuadraticEquiv_symm_apply`, `PaperLib.QuantumInformation.support_symplecticToQuadraticEquiv`, `PaperLib.QuantumInformation.posetWeight_symplecticToQuadraticEquiv`, `PaperLib.QuantumInformation.posetDist_symplecticToQuadraticEquiv`, `PaperLib.QuantumInformation.posetMinDist_image_symplecticToQuadraticEquiv`.
- `PaperLib.FiniteField.traceAlternatingForm`, `PaperLib.FiniteField.traceAlternatingForm_def`, `PaperLib.FiniteField.traceAlternatingForm_eq_neg_traceSymplecticForm`, `PaperLib.FiniteField.traceAlternatingForm_self`, `PaperLib.FiniteField.traceAlternatingForm_skew`, `PaperLib.FiniteField.traceAlternatingForm_add_right`, `PaperLib.FiniteField.traceAlternatingForm_neg_right`.
- `PaperLib.AddSubgroup.traceAlternatingDual`, `PaperLib.AddSubgroup.mem_traceAlternatingDual_iff`, `PaperLib.AddSubgroup.symplecticDual_eq_comap_traceAlternatingDual`, `PaperLib.AddSubgroup.symplecticDual_comap_eq_comap_traceAlternatingDual`.
- `PaperLib.FiniteField.coe_galoisDual_eq_traceAlternatingDual`, `PaperLib.FiniteField.toAddSubgroup_galoisDual_eq_traceAlternatingDual`, `PaperLib.FiniteField.galoisDual_le_iff_symplecticCode_le_symplecticDual`, `PaperLib.FiniteField.exists_quadraticExtension`.

**Literature-linked results**

- *theorem, exact match* — Weight-preserving equivalence between symplectic codes over F and additive codes over quadratic extensions E / F, identifying symplectic duality with trace-Hermitian duality. (7 declarations; Ketkar, Klappenecker, Kumar & Sarvepalli 2006)

**Sources**: [Ketkar, Klappenecker, Kumar & Sarvepalli 2006](https://doi.org/10.1109/tit.2006.883612), *Nonbinary Stabilizer Codes Over Finite Fields*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*


### Qudit Error Group and Symplectic Coordinate Projection

`PaperLib.InformationTheory.Quantum.QuditErrorGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/QuditErrorGroup.lean) · 20 public theorems · 3 definitions · 496 lines

Definition and structural theory of the `J`-qudit error group `PaperLib.Matrix.quditErrorGroup α β J ≤ Matrix.unitaryGroup (J → I → ZMod p) ℂ` generated by the phase-free Pauli ensemble `Matrix.quditPauliSet α β J` together with the primitive `p`-th root of unity scalar `WeylHeisenberg.rootOfUnity (1 : ZMod p) • 1`.

**Main declarations**

- `PaperLib.Matrix.rootOfUnity_smul_one_mem_unitaryGroup`, `PaperLib.Matrix.quditPauli_mul_coords`, `PaperLib.Matrix.quditPauli_mul_comm_coords`, `PaperLib.Matrix.quditPauli_conjTranspose_coords`, `PaperLib.Matrix.card_quditIndex_eq`, `PaperLib.Matrix.eq_of_rootOfUnity_smul_quditPauli_eq`.
- `PaperLib.Matrix.quditErrorGroup`, `PaperLib.Matrix.quditErrorGroup_def`, `PaperLib.Matrix.quditPauli_unitary_mem_quditErrorGroup`, `PaperLib.Matrix.rootOfUnity_one_mem_quditErrorGroup`, `PaperLib.Matrix.mem_quditErrorGroup_iff_exists`, `PaperLib.Matrix.mem_quditErrorGroup_iff`, `PaperLib.Matrix.quditErrorGroup_le_quditPauliGroup`.
- `PaperLib.Matrix.quditErrorGroup.toSymplecticFun`, `PaperLib.Matrix.quditErrorGroup.exists_rootOfUnity_smul`, `PaperLib.Matrix.quditErrorGroup.toSymplecticFun_eq_iff`, `PaperLib.Matrix.quditErrorGroup.toSymplecticFun_one`, `PaperLib.Matrix.quditErrorGroup.toSymplecticFun_mul`, `PaperLib.Matrix.quditErrorGroup.toSymplecticFun_inv`, `PaperLib.Matrix.quditErrorGroup.toSymplecticFun_surjective`.
- `PaperLib.Matrix.symplecticCode`, `PaperLib.Matrix.mem_symplecticCode_iff`, `PaperLib.Matrix.instFiniteQuditErrorGroup`, `PaperLib.Matrix.natCard_quditErrorGroup`.

**Literature-linked results**

- *theorem, exact match* — Weyl-Heisenberg commutation phase law over finite fields, group-homomorphic surjection modulo p-th roots of unity onto symplectic space, and exact group order p |F|^{2|J|}. (5 declarations; Ashikhmin & Knill 2001)

**Sources**: [Ashikhmin & Knill 2001](https://doi.org/10.1109/18.959288), *Nonbinary quantum stabilizer codes*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*


### Tensor Powers, CPTP Kraus Channels, Diamond Distance, and Random Purifications

`PaperLib.InformationTheory.Quantum.RandomPurification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/RandomPurification.lean) · 24 public theorems · 18 definitions · 1,493 lines

Flags: **1 megatheorem** (stated, not proved)

This module formalizes finite-dimensional `m`-copy tensor powers of vectors and density matrices, CPTP quantum channels in Kraus form (`PaperLib.Quantum.KrausChannel`), Stinespring CPTP channels implemented by `Cslib.Quantum.Circuit` (`PaperLib.Quantum.KrausChannel.ofCircuit`), diamond distance (`PaperLib.Quantum.diamondDist`), rank-`r` purifications and Haar-random purification states (`PaperLib.Quantum.haarPurificationState`), the random purification channel theorem (`PaperLib.Quantum.randomPurificationChannel`, Pelecanos–Spilecki–Tang–Wright, FOCS 2025; Tang–Wright–Zhandry 2025; Girardi–Mele–Lami 2025), unconditional proofs of the exact `r = 1` (arbitrary `m`) and `m = 1` (arbitrary `r ≥ 1`) boundary regimes, and sharpness/non-vacuity theorems under standard Lean axioms.

**Megatheorems (literature results taken as axioms)**

- `randomPurificationChannel` — Random Purification Channel Theorem [Pelecanos, Spilecki, Tang & Wright 2025; Tang, Wright & Zhandry 2025; Girardi, Mele & Lami 2025]

**Main definitions**

- `PaperLib.Quantum.tensorPowerVec`, `PaperLib.Quantum.tensorPowerMat`: `m`-fold tensor powers `ψ^{⊗ m}` and `ρ^{⊗ m}` on finite bases.
- `PaperLib.Quantum.KrausChannel`: completely positive trace-preserving (CPTP) maps in Kraus form, with `apply`, `kroneckerId`, `comp`, `ofEmbedding`, `decodeEmbedding`, `ofCircuit`, and `ofCircuitEncoded`.
- `PaperLib.Quantum.binaryEmbedding`: canonical binary encoding `Fin r ↪ (Fin (Nat.clog 2 r) → Bool)`.
- `PaperLib.Quantum.diamondDist`: diamond norm distance `d_⋄(Φ, Ψ)` between CPTP channels.
- `PaperLib.Quantum.localUnitaryAct`, `PaperLib.Quantum.haarPurificationState`, `PaperLib.Quantum.HasRankRPurification`: local purifying unitary action `(I ⊗ U) ψ`, Haar-random purification state `𝔼_{U ~ Haar}[|(I ⊗ U) ψ₀⟩⟨(I ⊗ U) ψ₀|^{⊗ m}]`, and rank-`r` purifications.

**Main results**

- `PaperLib.Quantum.isDensityMatrix_tensorPowerMat`: `ρ^{⊗ m}` is a density matrix whenever `ρ` is.
- `PaperLib.Quantum.KrausChannel.apply_isDensityMatrix`, `PaperLib.Quantum.KrausChannel.traceDistance_apply_le`, and `PaperLib.Quantum.KrausChannel.ofCircuit_nil_apply`: density-matrix preservation, data processing, and empty-circuit identity law for CPTP Kraus channels.
- `PaperLib.Quantum.traceDistance_apply_le_diamondDist`: operational bound `D_tr(Φ(σ), Ψ(σ)) ≤ d_⋄(Φ, Ψ)`.
- `PaperLib.Quantum.exists_hasRankRPurification`: every density matrix `ρ` with `ρ.rank ≤ r` admits a unit purification in `ℂ^{ι × Fin r}`.
- `PaperLib.Quantum.randomPurificationChannel`: existence and `poly(m, log d, log r, log(1 / ε))` 2-local quantum-circuit realizability of the `m`-copy random purification channel in diamond distance (`megatheorem`; Pelecanos–Spilecki–Tang–Wright, FOCS 2025).
- `PaperLib.Quantum.randomPurificationChannel_rank_one_unconditional` and `PaperLib.Quantum.randomPurificationChannel_one_copy_unconditional`: unconditional proofs under standard Lean axioms of exact random purification channels for `r = 1` (all `m`) and `m = 1` (all `r ≥ 1`).
- `PaperLib.Quantum.not_exists_hasRankRPurification_maximallyMixed` and `PaperLib.Quantum.half_le_diamondDist_ofCircuitEncoded_nil`: sharpness of the rank bound and non-vacuity of the circuit-realization diamond-distance lower bound under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Tensor powers of states, CPTP Kraus channels, data processing, diamond distance, Stinespring qubit circuit realizations, and existence and rank sharpness of purifications. (34 declarations; Watrous 2018; Nielsen & Chuang 2010)
- *theorem, exact match* — Random purification channel theorem (FOCS 2025) with polynomial-size 2-local circuit realization in diamond distance, unconditional r = 1 and m = 1 boundary cases, and empty-circuit non-vacuity lower bound. (6 declarations; Pelecanos, Spilecki, Tang & Wright 2025; Tang, Wright & Zhandry 2025; Girardi, Mele & Lami 2025)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*; [Pelecanos, Spilecki, Tang & Wright 2025](https://arxiv.org/abs/2511.15806), *Mixed state tomography reduces to pure state tomography*; [Tang, Wright & Zhandry 2025](https://arxiv.org/abs/2510.07622), *Conjugate queries can help*; [Girardi, Mele & Lami 2025](https://arxiv.org/abs/2511.23451), *Random purification channel made simple*


### Relative Entropy for Positive Linear Functionals on C⋆-Algebras

`PaperLib.InformationTheory.Quantum.RelativeEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/RelativeEntropy.lean) · 41 public theorems · 8 definitions · 1,193 lines

Flags: 1 formalization caveat

Kosaki's finite-step variational definition of quantum relative entropy `S(φ, ψ)` for positive linear functionals on a unital complex C⋆-algebra under standard Lean axioms: core properties (nonnegativity, self-vanishing, data processing, `⋆`-isomorphism invariance, monotone dense-net limits), agreement with `Matrix.relativeEntropy` and `Matrix.quantumMutualInfo`, and witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`compStarAlgHom`, `compStarAlgHom_def`, `compStarAlgHom_apply`, `compStarAlgHom_id`, `compStarAlgHom_comp`, `compSubalgebra`, `compSubalgebra_def`, `compSubalgebra_apply`, `IsKosakiGrid`, `isKosakiGrid_iff`, `isKosakiGrid_def`, `IsKosakiGrid.pos`, `IsKosakiGrid.lt_succ`, `IsKosakiGrid.zero_lt_last`, `kosakiStepSum`, `kosakiStepSum_def`, `kosakiStepSum_apply`, `cstarRelativeEntropy`, `cstarRelativeEntropy_def`, `cstarRelativeEntropy_apply`, `le_cstarRelativeEntropy`, `cstarRelativeEntropy_le`, `cstarRelativeEntropy_le_iff`, `bot_lt_cstarRelativeEntropy`, `cstarMutualInfo`, `cstarMutualInfo_def`, `cstarMutualInfo_apply`, `cstarRelativeEntropy_nonneg_of_re_eq`, `cstarRelativeEntropy_nonneg_of_eq_one`, `cstarRelativeEntropy_self`, `cstarRelativeEntropy_comp_le`, `cstarRelativeEntropy_starAlgEquiv`, `cstarRelativeEntropy_compSubalgebra_le`, `cstarRelativeEntropy_compSubalgebra_mono`, `cstarMutualInfo_nonneg_of_re_eq`, `cstarMutualInfo_comp_le`, `cstarRelativeEntropy_eq_iSup_compSubalgebra`, `tendsto_cstarRelativeEntropy_compSubalgebra`, `matrixPositiveLinearMap`, `matrixPositiveLinearMap_def` …

**Literature-linked results**

- *theorem, exact match* — Defines Kosaki partition grids, variational step sums, C*-algebra relative entropy, and C*-mutual information for positive linear functionals. (4 declarations; Araki 1975; Donald 1986; Petz 1986; Petz 1988)
- *theorem, exact match* — Proves nonnegativity, self-vanishing, monotonicity under unital *-homomorphisms and subalgebra inclusions, Uhlmann subalgebra supremum approximation, and matrix density consistency. (9 declarations; Araki 1975; Donald 1986; Petz 1986; Petz 1988)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Nielsen & Chuang 2000](https://zbmath.org/?q=an:1049.81015), *Quantum Computation and Quantum Information*; [Araki 1975](https://doi.org/10.2977/prims/1195191148), *Relative Entropy of States of von Neumann Algebras*; [Donald 1986](https://doi.org/10.1007/bf01212339), *On the relative entropy*; [Petz 1986](https://doi.org/10.1007/bf01212345), *Sufficient subalgebras and the relative entropy of states of a von Neumann algebra*; [Petz 1988](https://doi.org/10.1007/bf01225040), *A variational expression for the relative entropy*; [Umegaki 1962](https://doi.org/10.2996/kmj/1138844604), *Conditional expectation in an operator algebra. IV. Entropy and information*


### Lagrangian Subspaces, Stabilizer States, and the Stabilizer 3-Design

`PaperLib.InformationTheory.Quantum.StabilizerDesign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/StabilizerDesign.lean) · 16 public theorems · 13 definitions · 1,465 lines

This module establishes the unitary 3-design property of `n`-qubit stabilizer states from first principles over `ZMod 2` and `ℂ`, building on `PaperLib.InformationTheory.Quantum.PauliGroup`:

- **Lagrangian subspaces and exact counting**: `PaperLib.Quantum.IsLagrangian` and the exact counting theorem: every `k`-dimensional isotropic subspace `W ⊆ SympVec n` (`k ≤ n`) is contained in exactly `lagrangianCount (n - k)` Lagrangian subspaces, where `lagrangianCount m = ∏_{j=1}^m (2^j + 1)`.
- **Stabilizer states and projective measurements**: for every Lagrangian subspace `L`, the `2^n` stabilizer sign functions `χ` define mutually orthogonal rank-1 projectors `stabProjector L χ = 2^{-n} ∑_{u ∈ L} (-1)^{χ(u)} P_u` forming an orthonormal stabilizer basis (and hence a projective POVM `stabPOVM L`).
- **Stabilizer 3-design trace identity**: averaging `Tr(A P) Tr(B P) Tr(C P)` over all `n`-qubit stabilizer projectors `P` equals `[Tr(A)Tr(B)Tr(C) + Tr(A)Tr(BC) + Tr(B)Tr(AC) + Tr(C)Tr(AB) + Tr(ABC) + Tr(ACB)] / (d(d+1)(d+2))` for `d = 2^n` (Webb 2016; Zhu 2017).

**Main definitions**

- `PaperLib.Quantum.IsLagrangian`, `PaperLib.Quantum.lagrangianCount`: Lagrangian subspaces and their counting function `∏_{j=1}^n (2^j + 1)`.
- `PaperLib.Quantum.StabState`, `PaperLib.Quantum.stabProjector`, `PaperLib.Quantum.stabPOVM`: `n`-qubit stabilizer states, rank-1 projectors, and projective stabilizer-basis POVMs.

**Main results**

- `PaperLib.Quantum.card_lagrangian_containing`: exact count of Lagrangian subspaces containing a `k`-dimensional isotropic subspace.
- `PaperLib.Quantum.stabilizer_two_design_trace`: 2-design trace identity over stabilizer states.
- `PaperLib.Quantum.stabilizer_three_design_trace`: 3-design trace identity over stabilizer states.
- `PaperLib.Quantum.card_stabState_le`: `|StabState n| ≤ 2^(n + n * (n + 3) / 2)`.

**Sources**: [Zhu 2017](https://doi.org/10.1103/physreva.96.062336), *Multiqubit Clifford groups are unitary 3-designs*; [Webb 2016](https://doi.org/10.26421/qic16.15-16-8), *The Clifford group forms a unitary 3-design*


### Quantum Stabilizer Subspaces, Dimension Formula, and Ashikhmin–Knill Theorem

`PaperLib.InformationTheory.Quantum.StabilizerSubspace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/StabilizerSubspace.lean) · 13 public theorems · 4 definitions · 722 lines

Error-detection predicate `PaperLib.QuantumInformation.Detects`, stabilizer code subspace `PaperLib.QuantumInformation.stabilizerSubmodule α β S` (the joint `+1`-eigenspace in `EuclideanSpace ℂ (J → I → ZMod p)` of `S ≤ PaperLib.Matrix.quditErrorGroup α β J`), structural theorems for nontrivial stabilizer codes (commutativity, trivial center intersection, symplectic self-orthogonality, and the dimension law `finrank ℂ Q * Nat.card S = |F|^{|J|}`), and the Ashikhmin–Knill error-detectability characterization `PaperLib.QuantumInformation.detects_stabilizerSubmodule_iff`.

**Main declarations**

- `PaperLib.QuantumInformation.Detects`, `PaperLib.QuantumInformation.detects_def`.
- `PaperLib.QuantumInformation.stabilizerSubmodule`, `PaperLib.QuantumInformation.stabilizerSubmodule_def`, `PaperLib.QuantumInformation.mem_stabilizerSubmodule_iff`.
- `PaperLib.QuantumInformation.commute_of_mem_stabilizerSubmodule_ne_bot`, `PaperLib.QuantumInformation.isAbelian_of_stabilizerSubmodule_ne_bot`, `PaperLib.QuantumInformation.disjoint_center_of_stabilizerSubmodule_ne_bot`, `PaperLib.QuantumInformation.symplecticCode_le_symplecticDual_of_stabilizerSubmodule_ne_bot`.
- `PaperLib.QuantumInformation.finrank_stabilizerSubmodule_mul_natCard_eq`, `PaperLib.QuantumInformation.natCard_symplecticCode_eq`, `PaperLib.QuantumInformation.natCard_symplecticDual_eq`.
- `PaperLib.QuantumInformation.detects_stabilizerSubmodule_iff`, `PaperLib.QuantumInformation.not_detects_stabilizerSubmodule_iff`, `PaperLib.QuantumInformation.detects_of_symplecticPosetWeight_lt`.

**Literature-linked results**

- *theorem, exact match* — Symplectic self-orthogonality, stabilizer dimension formula dim Q · |S| = |F|^{|J|}, and the Ashikhmin-Knill symplectic centralizer characterization of detectable qudit errors. (4 declarations; Ashikhmin & Knill 2001)
- *theorem, close match* — Symplectic dual cardinality and bounded-weight error detectability for nonbinary stabilizer codes. (2 declarations; Ketkar, Klappenecker, Kumar & Sarvepalli 2006)

**Sources**: [Ashikhmin & Knill 2001](https://doi.org/10.1109/18.959288), *Nonbinary quantum stabilizer codes*; [Ketkar, Klappenecker, Kumar & Sarvepalli 2006](https://doi.org/10.1109/tit.2006.883612), *Nonbinary Stabilizer Codes Over Finite Fields*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*


### Stabilizer Syndrome Cosets, Knill-Laflamme Conditions, and MLD/MLE Decoding

`PaperLib.InformationTheory.Quantum.StabilizerSyndrome` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/StabilizerSyndrome.lean) · 18 public theorems · 6 definitions · 550 lines

Develops the multi-qubit Pauli operator basis expansion, stabilizer centralizer characterization, Knill-Laflamme quantum error correction criteria from stabilizer code distance, syndrome coset algebra, and maximum-likelihood (MLD) / minimum-error (MLE) decoding invariance.

**Main declarations**

- `QuantumCode.SatisfiesKnillLaflamme`: Knill-Laflamme error-correction condition `Π E_k† E_{k'} Π = c_{k k'} Π` with Hermitian `c`.
- `QuantumCode.pauliSyndrome`, `QuantumCode.syndromeCoset`, `QuantumCode.mldCosetProb`, `QuantumCode.IsMLDOptimal`, `QuantumCode.IsMLEOptimal`: syndrome maps, cosets, and decoding optimality predicates for multi-qubit stabilizer codes.
- `QuantumCode.pauli_operator_decomposition`: completeness of the `n`-qubit Pauli basis.
- `QuantumCode.isStabilizerSubgroup_iff_subset_centralizer`, `QuantumCode.stabilizerProjector_isHermitian`, `QuantumCode.stabilizer_knillLaflamme_of_distance`: stabilizer centralizer equivalence, projector Hermiticity, and distance sufficiency for Knill-Laflamme error correction.
- `QuantumCode.pauliSyndrome_mul`, `QuantumCode.syndromeCoset_conj_action`, `QuantumCode.syndromeCoset_diff_zero_syndrome`, `QuantumCode.mldCosetProb_mul_stabilizer`, `QuantumCode.isMLDOptimal_mul_stabilizer`, `QuantumCode.prob_le_mldCosetProb`: syndrome additivity, coset conjugation, and stabilizer invariance of MLD.

**Literature-linked results**

- *theorem, exact match* — Defines Knill–Laflamme error-correction conditions, stabilizer commutation syndromes, syndrome cosets, and maximum-likelihood / minimum-error decoding optimality. (6 declarations; Knill, Laflamme & Viola 2000; Knill & Laflamme 1996; Gottesman 1997; Nielsen & Chuang 2000)
- *theorem, exact match* — Proves Pauli operator completeness, abelian stabilizer self-centralization equivalence, Knill–Laflamme error-correction sufficiency from code distance, syndrome coset actions, and MLD optimality properties. (9 declarations; Knill, Laflamme & Viola 2000; Knill & Laflamme 1996; Gottesman 1997; Nielsen & Chuang 2000)

**Sources**: [Nielsen & Chuang 2000](https://zbmath.org/?q=an:1049.81015), *Quantum Computation and Quantum Information*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Knill, Laflamme & Viola 2000](https://doi.org/10.1103/physrevlett.84.2525), *Theory of Quantum Error Correction for General Noise*; [Knill & Laflamme 1996](https://doi.org/10.48550/arxiv.quant-ph/9604034), *A Theory of Quantum Error-Correcting Codes*; [Gottesman 1997](https://doi.org/10.48550/arxiv.quant-ph/9705052), *Stabilizer Codes and Quantum Error Correction*


### Trace-Symplectic Form, Commutators, Operator Support, and Symplectic Poset Weight

`PaperLib.InformationTheory.Quantum.SymplecticPoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Quantum/SymplecticPoset.lean) · 60 public theorems · 8 definitions · 930 lines

Flags: 1 formalization caveat

Alternating nondegenerate trace-symplectic form `PaperLib.Matrix.traceSymplecticForm` on `(J → F) × (J → F)`, orthogonal dual `PaperLib.AddSubgroup.symplecticDual` with its cardinality product law and double-duality involution, commutator/centralizer/coset bridges for `PaperLib.Matrix.quditErrorGroup α β J`, operator support `PaperLib.Matrix.quditErrorOpSupport`, and symplectic poset-metric weight, distance, and minimum-distance APIs (`PaperLib.QuantumInformation.symplecticPosetWeight`, `PaperLib.QuantumInformation.symplecticPosetDist`, `PaperLib.QuantumInformation.symplecticPosetMinDist`).

**Main declarations**

- `PaperLib.Matrix.traceSymplecticForm`, `PaperLib.Matrix.traceSymplecticForm_def`, `PaperLib.Matrix.traceSymplecticForm_zero_left`, `PaperLib.Matrix.traceSymplecticForm_zero_right`, `PaperLib.Matrix.traceSymplecticForm_add_left`, `PaperLib.Matrix.traceSymplecticForm_add_right`, `PaperLib.Matrix.traceSymplecticForm_neg_left`, `PaperLib.Matrix.traceSymplecticForm_neg_right`, `PaperLib.Matrix.traceSymplecticForm_sub_left`, `PaperLib.Matrix.traceSymplecticForm_sub_right`, `PaperLib.Matrix.traceSymplecticForm_smul_left`, `PaperLib.Matrix.traceSymplecticForm_smul_right`, `PaperLib.Matrix.traceSymplecticForm_self`, `PaperLib.Matrix.traceSymplecticForm_skew`, `PaperLib.Matrix.eq_zero_of_forall_traceSymplecticForm_eq_zero_right`, `PaperLib.Matrix.eq_zero_of_forall_traceSymplecticForm_eq_zero_left`.
- `PaperLib.AddSubgroup.symplecticDual`, `PaperLib.AddSubgroup.mem_symplecticDual_iff`, `PaperLib.AddSubgroup.symplecticDual_antitone`, `PaperLib.AddSubgroup.le_symplecticDual_symplecticDual`, `PaperLib.AddSubgroup.natCard_mul_natCard_symplecticDual`, `PaperLib.AddSubgroup.symplecticDual_symplecticDual`.
- `PaperLib.Matrix.quditErrorGroup.mul_comm_iff`, `PaperLib.Matrix.mem_center_quditErrorGroup_iff`, `PaperLib.Matrix.mem_center_quditErrorGroup_iff_exists`, `PaperLib.Matrix.quditErrorGroup.mem_centralizer_iff`, `PaperLib.Matrix.quditErrorGroup.mem_center_sup_iff`.
- `PaperLib.Matrix.singleQuditPauli_eq_one_iff`, `PaperLib.Matrix.quditErrorOpSupport`, `PaperLib.Matrix.quditErrorOpSupport_def`, `PaperLib.Matrix.mem_quditErrorOpSupport_iff`, `PaperLib.Matrix.quditErrorOpSupport_eq_union_support`.
- `PaperLib.QuantumInformation.symplecticPosetWeight`, `PaperLib.QuantumInformation.symplecticPosetWeight_def`, `PaperLib.QuantumInformation.symplecticPosetWeight_zero`, `PaperLib.QuantumInformation.symplecticPosetWeight_neg`, `PaperLib.QuantumInformation.symplecticPosetWeight_add_le`, `PaperLib.QuantumInformation.symplecticPosetWeight_eq_zero_iff`, `PaperLib.QuantumInformation.symplecticPosetWeight_pos_iff`, `PaperLib.QuantumInformation.symplecticPosetWeight_le_card`, `PaperLib.QuantumInformation.symplecticPosetWeight_eq_opPosetWeight`, `PaperLib.QuantumInformation.symplecticPosetDist`, `PaperLib.QuantumInformation.symplecticPosetDist_def`, `PaperLib.QuantumInformation.symplecticPosetDist_self`, `PaperLib.QuantumInformation.symplecticPosetDist_comm`, `PaperLib.QuantumInformation.symplecticPosetDist_zero_left`, `PaperLib.QuantumInformation.symplecticPosetDist_zero_right`, `PaperLib.QuantumInformation.symplecticPosetDist_eq_zero_iff`, `PaperLib.QuantumInformation.symplecticPosetDist_triangle`, `PaperLib.QuantumInformation.symplecticPosetDist_le_card`, `PaperLib.QuantumInformation.symplecticPosetMinDist`, `PaperLib.QuantumInformation.symplecticPosetMinDist_def`, `PaperLib.QuantumInformation.symplecticPosetMinDist_eq_sInf_of_nontrivial`, `PaperLib.QuantumInformation.symplecticPosetMinDist_empty`, `PaperLib.QuantumInformation.symplecticPosetMinDist_singleton`, `PaperLib.QuantumInformation.symplecticPosetMinDist_le`, `PaperLib.QuantumInformation.exists_symplecticPosetDist_eq`, `PaperLib.QuantumInformation.le_symplecticPosetMinDist_iff`, `PaperLib.QuantumInformation.symplecticPosetMinDist_pos_of_nonempty`, `PaperLib.QuantumInformation.symplecticPosetMinDist_le_card_add_one`, `PaperLib.QuantumInformation.symplecticPosetMinDist_le_card_of_nontrivial`, `PaperLib.QuantumInformation.symplecticPosetMinDist_le_of_subset`, `PaperLib.QuantumInformation.symplecticPosetMinDist_addSubgroup_eq_sInf`, `PaperLib.QuantumInformation.exists_symplecticPosetWeight_eq_of_ne_bot`, `PaperLib.QuantumInformation.le_symplecticPosetMinDist_addSubgroup_iff`, `PaperLib.QuantumInformation.symplecticPosetMinDist_sdiff_eq_of_two_lt_natCard_quotient`.

**Literature-linked results**

- *theorem, exact match* — Nondegeneracy and double-duality involution of the trace-symplectic form over finite fields and correspondence between qudit centralizers and symplectic duals. (5 declarations; Ketkar, Klappenecker, Kumar & Sarvepalli 2006)
- *theorem, close match* — Subadditivity, metric triangle inequality, and nonzero subgroup weight characterization for poset-metric distances. (3 declarations; Brualdi, Graves & Lawrence 1995)

**Sources**: [Ketkar, Klappenecker, Kumar & Sarvepalli 2006](https://doi.org/10.1109/tit.2006.883612), *Nonbinary Stabilizer Codes Over Finite Fields*; [Brualdi, Graves & Lawrence 1995](https://doi.org/10.1016/0012-365x(94)00228-b), *Codes with a poset metric*; [Firer, Alves, Pinheiro & Panek 2018](https://doi.org/10.1007/978-3-319-93821-9), *Poset Codes: Partial Orders, Metrics and Coding Theory*


