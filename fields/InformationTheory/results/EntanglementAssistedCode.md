# Entanglement Assisted Code

Area `PaperLib.InformationTheory.EntanglementAssistedCode` of DeepMind's PaperLib: 8 modules, 215 public theorems, 37 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BrunDevetakHsieh` | 14 | The Brun–Devetak–Hsieh Theorem and MDS Entanglement-Assisted Quantum Codes |
| `CosetNodalProduct` | 33 | Barycentric Nodal Products on Additive Subspace Cosets and Multiplicative Subgroup Cosets |
| `EntanglementAssisted` | 35 | Entanglement-Assisted Quantum Error-Correcting Codes and Knill–Laflamme Criteria |
| `HermitianStabilizer` | 7 | Characteristic-Free Finite-Field Stabilizer Codes on Entanglement-Assisted Spaces |
| `HullDimensionGRS` | 21 | Euclidean and Hermitian Hull Dimensions of Twisted GRS and Extended GRS Codes |
| `LinearCodeHull` | 65 | Galois and Hermitian Hulls of Linear Codes and Symplectic Bridges |
| `QuantumSingletonBound` | 12 | The Quantum Singleton Bound for Entanglement-Assisted Quantum Codes |
| `UnitExtendedGRS` | 28 | Unit-Infinity Extended Generalized Reed–Solomon Codes and Dual Hull Criteria |

### The Brun–Devetak–Hsieh Theorem and MDS Entanglement-Assisted Quantum Codes

`PaperLib.InformationTheory.EntanglementAssistedCode.BrunDevetakHsieh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/EntanglementAssistedCode/BrunDevetakHsieh.lean) · 14 public theorems · 3 definitions · 919 lines

This module establishes the characteristic-free Hermitian Brun–Devetak–Hsieh (BDH) theorem constructing `[[n, 2 * k + c - n, d; c]]_q` Entanglement-Assisted Quantum Error-Correcting Codes over any `q`-ary alphabet `Q` from classical `[n, k, d]_{q^2}` linear codes with parity-check Hermitian Gram rank `c = rank(H * (H.map σ)ᵀ) = n - k - dim(Hull_σ(C))`, its MDS specialization and Hermitian-dual `[n, k, n - k + 1]_{q^2}`-to-`[[n, n - k - ℓ, k + 1; k - ℓ]]_q` MDS EAQECC reduction, extremal ebit-count characterizations (`c = 0` stabilizer regime and `c = k` Hermitian LCD regime), and the universal `[[2, 1, 2; 1]]_q` entangled Bell code for every `q ≥ 2`.

**Main declarations**

- `EntanglementAssisted.eaAlphabetEquiv`, `EntanglementAssisted.isEAQECC_map_eaAlphabetEquiv`, and `EntanglementAssisted.isMDSEAQECC_map_eaAlphabetEquiv`: unitary alphabet transport preserving EAQECC and MDS EAQECC parameters.
- `EntanglementAssisted.exists_ebit_isotropic_extension`: characteristic-free isotropic `c`-ebit extension of a classical code `C ≤ ι → E` (`c = |ι| - dim C - dim (PaperLib.LinearCode.galoisHull σ C)`).
- `EntanglementAssisted.brun_devetak_hsieh_eaqecc` and `EntanglementAssisted.brun_devetak_hsieh_mds_eaqecc`: general and MDS Hermitian BDH theorems.
- `EntanglementAssisted.exists_mds_eaqecc_of_hermitian_mds`: `[[n, n - k - ℓ, k + 1; k - ℓ]]_q` MDS EAQECC construction from `[n, k, n - k + 1]_{q^2}` MDS codes with `ℓ`-dimensional `σ`-hull.
- `EntanglementAssisted.ebit_count_eq_zero_iff_isGaloisSelfOrthogonal` and `EntanglementAssisted.ebit_count_eq_finrank_iff_isGaloisLCD`: extremal `c = 0` and `c = k` characterizations.
- `EntanglementAssisted.exists_mds_eaqecc_two_one_two_one`: universal `[[2, 1, 2; 1]]_q` MDS EAQECC for every finite alphabet `Q` with `|Q| ≥ 2`.

**Literature-linked results**

- *theorem, close match* — Proves the characteristic-free Hermitian Brun-Devetak-Hsieh theorem producing [[n, 2k + c - n, d; c]]_q entanglement-assisted quantum codes and its MDS specialization. (3 declarations; Brun, Devetak & Hsieh 2006; Guenda, Jitman & Gulliver 2017; Liu, Yu & Hu 2018)
- *theorem, close match* — Characterizes extremal zero-ebit and maximal-ebit entanglement-assisted quantum codes via Galois self-orthogonality and Galois linear complementary duality. (2 declarations; Guenda, Jitman & Gulliver 2017; Qian & Zhang 2017)

**Sources**: [Brun, Devetak & Hsieh 2006](https://doi.org/10.1126/science.1131563), *Correcting Quantum Errors with Entanglement*; [Guenda, Jitman & Gulliver 2017](https://doi.org/10.1007/s10623-017-0330-z), *Constructions of good entanglement-assisted quantum error correcting codes*; [Liu, Yu & Hu 2018](https://doi.org/10.1016/j.ffa.2018.09.001), *New entanglement-assisted quantum codes from k-Galois dual codes*; [Qian & Zhang 2017](https://doi.org/10.1007/s10623-017-0413-x), *On MDS linear complementary dual codes and entanglement-assisted quantum codes*


### Barycentric Nodal Products on Additive Subspace Cosets and Multiplicative Subgroup Cosets

`PaperLib.InformationTheory.EntanglementAssistedCode.CosetNodalProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/EntanglementAssistedCode/CosetNodalProduct.lean) · 33 public theorems · 5 definitions · 964 lines

This module computes explicit barycentric nodal weights `grsNodalUnit` on structured algebraic evaluation loci over finite fields:

1. Full finite-field evaluation loci `α : ι ≃ F` (`grsNodalUnit = -1`).
2. Unions of additive `F`-subspace cosets `W + β_b • η` in an extension `K / F`, together with even-degree squareness of the scale factor `subspaceCosetScale`.
3. Multiplicative subgroups `G ≤ Kˣ` and zero-adjoined multiplicative subgroups `Option G`.
4. Unions of multiplicative subgroup cosets `β_b G` and zero-adjoined coset unions `Option (κ × G)`, together with existence of coset configurations fixed by a quadratic involution `σ`.

**Main declarations**

- `TauCeti.LinearCode.subspaceCosetLocus`: evaluation locus `(b, w) ↦ (w : K) + β b • η` on `κ × W`.
- `TauCeti.LinearCode.subspaceCosetScale`: the uniform coset nodal scale factor `(∏ h ∈ univ.erase 0, (h : K)) * (∏ g : W, (η - (g : K))) ^ (t - 1)`.
- `TauCeti.LinearCode.mulSubgroupZeroLocus`: zero-adjoined multiplicative subgroup locus on `Option G`.
- `TauCeti.LinearCode.mulCosetLocus`: multiplicative coset locus `(b, g) ↦ (β b : E) * (g : E)` on `κ × G`.
- `TauCeti.LinearCode.mulCosetZeroLocus`: zero-adjoined multiplicative coset locus on `Option (κ × G)`.
- `TauCeti.LinearCode.grsNodalUnit_equiv_eq_neg_one`: on `α : ι ≃ F`, `grsNodalUnit _ i = -1`.
- `TauCeti.LinearCode.grsNodalUnit_subspaceCosetLocus` and `TauCeti.LinearCode.subspaceCosetScale_mul_grsNodalUnit`: explicit nodal weights on additive subspace cosets and `Fˣ`-rationality of `subspaceCosetScale * u_i`.
- `TauCeti.LinearCode.isSquare_subspaceCosetScale`: squareness of `subspaceCosetScale` in odd-length even-degree extensions.
- `TauCeti.LinearCode.grsNodalUnit_mulCosetLocus` and `TauCeti.LinearCode.grsNodalUnit_mulCosetZeroLocus_some` and `TauCeti.LinearCode.grsNodalUnit_mulCosetZeroLocus_none`: explicit nodal weights on multiplicative coset unions and zero-adjoined coset unions.

**Literature-linked results**

- *theorem, close match* — Computes closed-form barycentric GRS nodal products over full finite fields, unions of additive subspace cosets, and zero-adjoined multiplicative subgroup cosets. (4 declarations; Fang & Fu 2019; Fang, Jin, Luo & Ma 2021)

**Sources**: [Fang & Fu 2019](https://doi.org/10.1109/tit.2019.2916367), *New Constructions of MDS Euclidean Self-Dual Codes From GRS Codes and Extended GRS Codes*; [Fang, Jin, Luo & Ma 2021](https://doi.org/10.1007/s12095-021-00525-8), *New Galois Hulls of GRS Codes and Application to EAQECCs*


### Entanglement-Assisted Quantum Error-Correcting Codes and Knill–Laflamme Criteria

`PaperLib.InformationTheory.EntanglementAssistedCode.EntanglementAssisted` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/EntanglementAssistedCode/EntanglementAssisted.lean) · 35 public theorems · 12 definitions · 835 lines

This module develops the Hilbert-space foundations of `q`-ary Entanglement-Assisted Quantum Error-Correcting Codes (EAQECCs) on joint Alice–Bob register spaces `EAQuditSpace Q ι c = EuclideanSpace ℂ ((ι ⊕ Fin c) → Q)`, where Alice holds `n = |ι|` noisy channel qudits and Bob holds `c` noiseless pre-shared entangled qudits (ebits):

1. Computational basis kets `eaKet` and the operator–matrix correspondence `eaMatOp` / `eaOpMat`.
2. Register-local and channel-only operator support predicates `IsRegisterSupportedOn` and `IsChannelSupportedOn`, closed under support enlargement, adjoints, and operator composition.
3. Knill–Laflamme channel error detection (`DetectsChannelErrors`), orthogonal-state channel error detection (`DetectsChannelErrorsOrthogonal`) and their equivalence, active channel error correction (`CorrectsChannelErrors`) and its equivalence with `(2 * e)`-detection, and `[[n, k, d; c]]_q` EAQECC / MDS EAQECC predicates (`IsEAQECC`, `IsMDSEAQECC`).

**Main declarations**

- `EntanglementAssisted.EAQuditSpace`: joint `(n + c)`-qudit complex Hilbert space.
- `EntanglementAssisted.eaMatOp` and `EntanglementAssisted.eaOpMat`: matrix–operator equivalence.
- `EntanglementAssisted.IsRegisterSupportedOn` and `EntanglementAssisted.IsChannelSupportedOn`: register-subset and Alice-channel operator support predicates.
- `EntanglementAssisted.DetectsChannelErrors` and `EntanglementAssisted.CorrectsChannelErrors`: Knill–Laflamme channel error detection and active error correction predicates.
- `EntanglementAssisted.detectsChannelErrors_two_mul_iff_correctsChannelErrors`: equivalence of `(2 * e)`-error detection and `e`-error correction on Alice's channel register.
- `EntanglementAssisted.IsEAQECC` and `EntanglementAssisted.IsMDSEAQECC`: `[[n, k, d; c]]_q` EAQECC and Quantum Singleton-optimal MDS EAQECC predicates.

**Literature-linked results**

- *theorem, close match* — Establishes the bipartite Knill-Laflamme equivalence between correcting weight-t channel errors and detecting weight-2t channel errors on Alice's noisy register. (2 declarations; Brun, Devetak & Hsieh 2006; Rains 1999)

**Sources**: [Brun, Devetak & Hsieh 2006](https://doi.org/10.1126/science.1131563), *Correcting Quantum Errors with Entanglement*; [Rains 1999](https://doi.org/10.1109/18.782103), *Nonbinary quantum codes*


### Characteristic-Free Finite-Field Stabilizer Codes on Entanglement-Assisted Spaces

`PaperLib.InformationTheory.EntanglementAssistedCode.HermitianStabilizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/EntanglementAssistedCode/HermitianStabilizer.lean) · 7 public theorems · 1 definitions · 897 lines

This module constructs characteristic-free finite-field Heisenberg–Weyl operators `fieldWeylMat`, commuting stabilizer group representations over any finite quadratic field extension `(E, σ)` with fixed subfield `K₀` (`|E| = q^2`, `|K₀| = q`, valid in every characteristic including `char E = 2`), and the orthogonal stabilizer code projector realizing `[[n, n + c - 2 * dim_E M, d; c]]_q` Entanglement-Assisted Quantum Error-Correcting Codes from `σ`-Hermitian self-orthogonal codes `M`.

**Main declarations**

- `EntanglementAssisted.fieldWeylMat`: finite-field shift-and-phase Heisenberg–Weyl unitary matrices on `(Ω → K₀)`.
- `EntanglementAssisted.channelMatrixUnitOp_eq_sum_fieldWeylMat`: Fourier expansion of local channel matrix units in the `fieldWeylMat` operator basis.
- `EntanglementAssisted.finrank_range_eaMatOp_of_idempotent_hermitian`: trace-equals-rank formula for Hermitian idempotent operators on `EAQuditSpace`.
- `EntanglementAssisted.exists_eaqecc_of_isGaloisSelfOrthogonal`: construction of an `[[|ι|, |ι| + c - 2 * dim_E M, d; c]]_q` EAQECC over `K₀` from any `σ`-Hermitian self-orthogonal code `M ≤ (ι ⊕ Fin c) → E` whose `σ`-Galois dual meets the pure channel slice `(x, 0)` only in words of Hamming weight `≥ d`.

**Literature-linked results**

- *theorem, close match* — Constructs an [[n, n + c - 2 dim M, d; c]]_q entanglement-assisted stabilizer code from a Galois-Hermitian self-orthogonal code over a quadratic finite field extension. (1 declaration; Brun, Devetak & Hsieh 2006; Liu, Yu & Hu 2018; Rains 1999)

**Sources**: [Rains 1999](https://doi.org/10.1109/18.782103), *Nonbinary quantum codes*; [Brun, Devetak & Hsieh 2006](https://doi.org/10.1126/science.1131563), *Correcting Quantum Errors with Entanglement*; [Liu, Yu & Hu 2018](https://doi.org/10.1016/j.ffa.2018.09.001), *New entanglement-assisted quantum codes from k-Galois dual codes*


### Euclidean and Hermitian Hull Dimensions of Twisted GRS and Extended GRS Codes

`PaperLib.InformationTheory.EntanglementAssistedCode.HullDimensionGRS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/EntanglementAssistedCode/HullDimensionGRS.lean) · 21 public theorems · 3 definitions · 934 lines

This module establishes polynomial root-vanishing dimension formulas and the eight master hull dimension theorems for twisted Generalized Reed–Solomon (`grsCode`) and unit-infinity extended Generalized Reed–Solomon (`unitExtGrsCode`) codes under both Euclidean and Galois/Hermitian inner products.

**Main declarations**

- `TauCeti.LinearCode.restrictEvalLinearMap`: evaluation restriction map `Polynomial.degreeLT F m →ₗ[F] (S → F)` on a coordinate subset `S : Finset ι`.
- `TauCeti.LinearCode.vanishingDegreeLT`: submodule of polynomials in `Polynomial.degreeLT F m` vanishing at `α i` for all `i ∈ S`.
- `TauCeti.LinearCode.twistMultiplier`: subset-rescaled multiplier family `i ↦ if i ∈ S then γ * v i else v i`.
- `TauCeti.LinearCode.exists_monic_natDegree_eval_ne_zero`: for any proper subset `A ≠ univ` of a field `F` and any `ℓ : ℕ`, there exists a monic polynomial of degree `ℓ` rootless on `A`.
- `TauCeti.LinearCode.finrank_vanishingDegreeLT`: exact dimension `m - S.card` when `S.card ≤ m`.
- `TauCeti.LinearCode.finrank_euclideanHull_grsCode_twist`, `TauCeti.LinearCode.finrank_euclideanHull_unitExtGrsCode_even`, and `TauCeti.LinearCode.finrank_euclideanHull_unitExtGrsCode_odd`: Euclidean hull dimension formulas.
- `TauCeti.LinearCode.finrank_galoisHull_grsCode_fixedLocus`, `TauCeti.LinearCode.finrank_galoisHull_grsCode_pow_twist`, `TauCeti.LinearCode.finrank_galoisHull_unitExtGrsCode_pow_twist`, `TauCeti.LinearCode.finrank_galoisHull_grsCode_coordInv_twist`, and `TauCeti.LinearCode.finrank_galoisHull_unitExtGrsCode_neg_one`: Galois and Hermitian hull dimension formulas.

**Literature-linked results**

- *theorem, close match* — Establishes explicit Euclidean and Galois/Hermitian hull dimension formulas for twisted GRS and unit-infinity extended GRS codes. (6 declarations; Fang, Jin, Luo & Ma 2021; Liu & Pan 2019)

**Sources**: [Fang, Jin, Luo & Ma 2021](https://doi.org/10.1007/s12095-021-00525-8), *New Galois Hulls of GRS Codes and Application to EAQECCs*; [Liu & Pan 2019](https://doi.org/10.1007/s10623-019-00681-2), *Galois hulls of linear codes over finite fields*


### Galois and Hermitian Hulls of Linear Codes and Symplectic Bridges

`PaperLib.InformationTheory.EntanglementAssistedCode.LinearCodeHull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/EntanglementAssistedCode/LinearCodeHull.lean) · 65 public theorems · 6 definitions · 1,265 lines

This module develops the theory of Galois and Hermitian hulls of linear codes over commutative semirings and fields, building on the Euclidean hull (`Submodule.euclideanHull`, `Submodule.IsLCD`) from `PaperLib.InformationTheory.Coding.Hull` and Galois LCD codes (`Submodule.IsGaloisLCD`) from `PaperLib.InformationTheory.Coding.GaloisCyclic`:

1. **Galois and Hermitian hulls and LCD bridges** (`PaperLib.LinearCode.galoisHull`, `PaperLib.LinearCode.galoisHullDim`, `PaperLib.LinearCode.IsGaloisSelfOrthogonal`): lattice properties, Euclidean and `Submodule.IsGaloisLCD` bridges, duality symmetry, dimension bounds, unit diagonal scaling (`Submodule.unitDiagScale`), and coordinate relabelling invariance.
2. **Semilinear equivalence and MDS invariance** (`PaperLib.LinearCode.isMDS_iff_isMDS_galoisDual`): identification of `σ.galoisDual C` with a semilinear image of `Submodule.euclideanDual C` and invariance of the MDS property under semilinear equivalence and Galois duality.
3. **Gram-matrix rank formulas** (`PaperLib.LinearCode.rank_mul_map_transpose_of_isParityCheckMatrix`, `PaperLib.Matrix.rank_mul_map_transpose_add_galoisHullDim_generatedBy`): the Guenda–Jitman–Gulliver and Liu–Pan generator and parity-check Gram-rank identities.
4. **Hermitian hull-dimension reduction and symplectic bridge** (`PaperLib.Submodule.exists_unitDiagScale_galoisHullDim_eq`, `PaperLib.QuantumCoding.quadPiEquiv`): Carlet–Mesnager–Tang–Qi–Pellikaan hull-dimension reduction via unit diagonal scaling and the quadratic-extension symplectic bridge `K^n ≃ₗ[F₀] F₀^n × F₀^n`.

**Main definitions**

- `PaperLib.LinearCode.galoisHull`, `PaperLib.LinearCode.galoisHullDim`, `PaperLib.LinearCode.IsGaloisSelfOrthogonal`: `σ`-Galois (and Hermitian) hull, hull dimension, and self-orthogonality predicate (with Euclidean hulls `Submodule.euclideanHull`, Euclidean LCD `Submodule.IsLCD`, and Galois LCD `Submodule.IsGaloisLCD` imported from `PaperLib.InformationTheory.Coding.Hull` and `PaperLib.InformationTheory.Coding.GaloisCyclic`).
- `PaperLib.Matrix.kerVecMulLinearMulMapTransposeEquivGaloisHull`: linear equivalence between `LinearMap.ker (G * (G.map σ)ᵀ).vecMulLinear` and `galoisHull σ G.generatedBy`.
- `PaperLib.QuantumCoding.quadSplitEquiv`, `PaperLib.QuantumCoding.quadPiEquiv`: `F₀`-linear quadratic-extension splitting `K ≃ₗ[F₀] F₀ × F₀` and `(ι → K) ≃ₗ[F₀] (ι → F₀) × (ι → F₀)`.

**Main results**

- `PaperLib.LinearCode.galoisHull_refl`, `PaperLib.LinearCode.isGaloisLCD_iff_galoisHull_eq_bot`, `PaperLib.LinearCode.galoisHull_galoisDual`, `PaperLib.LinearCode.galoisHullDim_galoisDual`: Euclidean and Galois LCD bridges and dual invariance of hulls and hull dimensions.
- `PaperLib.LinearCode.galoisHull_unitDiagScale_of_mul_apply_eq_one`, `PaperLib.LinearCode.galoisHullDim_unitDiagScale_of_mul_apply_eq_one`, `PaperLib.LinearCode.galoisHull_map_funCongrLeft`, `PaperLib.LinearCode.galoisHullDim_map_funCongrLeft`: scaling and relabelling invariance.
- `PaperLib.LinearCode.isMDS_iff_of_isSemilinearEquivalent`, `PaperLib.LinearCode.isMDS_iff_isMDS_galoisDual`: MDS preservation under semilinear equivalence and Galois duality.
- `PaperLib.LinearCode.rank_mul_map_transpose_of_isParityCheckMatrix`, `PaperLib.LinearCode.rank_mul_map_transpose_eq_sub_finrank_galoisHull_dual`, `PaperLib.LinearCode.rank_mul_transpose_of_isParityCheckMatrix`, `PaperLib.Matrix.rank_mul_map_transpose_add_galoisHullDim_generatedBy`, `PaperLib.Matrix.rank_mul_map_transpose_eq_sub_galoisHullDim_generatedBy`: parity-check and generator Gram-matrix rank formulas.
- `PaperLib.FiniteField.exists_unit_mul_pow_ne_one`, `PaperLib.FiniteField.exists_unit_pow_card_add_one_eq_of_pow_eq`, `PaperLib.FiniteField.exists_quad_gen_of_card_eq_sq`: finite-field norm and quadratic-basis lemmas.
- `PaperLib.Submodule.exists_unitDiagScale_galoisHullDim_eq`, `PaperLib.Submodule.exists_unitDiagScale_galoisHullDim_eq_of_card_eq_sq`: realization of every hull dimension `ℓ ≤ galoisHullDim σ C` by unit diagonal scaling.
- `PaperLib.QuantumCoding.symplecticWeight_quadPiEquiv`, `PaperLib.QuantumCoding.algebraMap_symplecticForm_quadPiEquiv`, `PaperLib.QuantumCoding.map_quadPiEquiv_galoisDual`, `PaperLib.QuantumCoding.map_quadPiEquiv_galoisHull`, `PaperLib.QuantumCoding.finrank_symplecticHull_map_quadPiEquiv`, `PaperLib.QuantumCoding.hammingMinDist_symplecticDual_map_quadPiEquiv`: preservation of weights, duals, hulls, dimensions, and minimum distances under `quadPiEquiv`.

**Literature-linked results**

- *theorem, exact match* — Proves the Guenda-Jitman-Gulliver parity-check Gram-rank identity rank(H * H^σ^T) = n - k - dim(Hull_σ(C)) for Euclidean and Galois hulls. (4 declarations; Guenda, Jitman & Gulliver 2017; Liu, Yu & Hu 2018)
- *theorem, exact match* — Generator Gram-matrix rank identity rank(G σ(G)^T) = k − dim(Hull_σ(C)), hull-dimension reduction via diagonal unit scaling, and symplectic-weight / symplectic-hull preservation under F_{q^2}^n → F_q^{2n}. (11 declarations; Liu & Pan 2019; Guenda, Jitman & Gulliver 2017; Carlet, Mesnager, Tang et al. 2018)

**Sources**: [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [Massey 1992](https://doi.org/10.1016/0012-365x(92)90563-u), *Linear codes with complementary duals*; [Liu & Pan 2019](https://doi.org/10.1007/s10623-019-00681-2), *Galois hulls of linear codes over finite fields*; [Guenda, Jitman & Gulliver 2017](https://doi.org/10.1007/s10623-017-0330-z), *Constructions of good entanglement-assisted quantum error correcting codes*; [Carlet, Mesnager, Tang et al. 2018](https://doi.org/10.1109/tit.2018.2789347), *Linear Codes Over F_q Are Equivalent to LCD Codes for q > 3*; [Liu, Yu & Hu 2018](https://doi.org/10.1016/j.ffa.2018.09.001), *New entanglement-assisted quantum codes from k-Galois dual codes*


### The Quantum Singleton Bound for Entanglement-Assisted Quantum Codes

`PaperLib.InformationTheory.EntanglementAssistedCode.QuantumSingletonBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/EntanglementAssistedCode/QuantumSingletonBound.lean) · 12 public theorems · 4 definitions · 732 lines

This module establishes the Lai–Ashikhmin Quantum Singleton Bound `k + 2 * (d - 1) ≤ n + c` for `[[n, k, d; c]]_q` Entanglement-Assisted Quantum Error-Correcting Codes in the pure-channel bipartite regime `2 * (d - 1) ≤ n`, via finite-qudit clock-and-shift Weyl operator Parseval duality on `EAQuditSpace Q ι c`.

**Main declarations**

- `EntanglementAssisted.localWeylMat`: register-local clock-and-shift Weyl unitary matrices on a subset `T : Finset (ι ⊕ Fin c)`.
- `EntanglementAssisted.weylTraceSum`: Rains–Grassl Weyl weight enumerator `∑ α, ‖∑ m, ⟨b_m, W_α b_m⟩‖ ^ 2` of a code subspace `C`.
- `EntanglementAssisted.weylTraceSum_complement_of_detectsChannelErrors`: bipartite complement duality `(q ^ |Tᶜ|) * weylTraceSum hq C T = K * (q ^ |T|) * weylTraceSum hq C Tᶜ` for any register subset `T` on Alice's channel of size `≤ t` when `C` detects `t` channel errors.
- `EntanglementAssisted.eaqecc_singleton_bound_finrank` and `EntanglementAssisted.eaqecc_singleton_bound`: the Quantum Singleton Bound `Module.finrank ℂ C ≤ |Q| ^ (|ι| + c - 2 * (d - 1))` and `k + 2 * (d - 1) ≤ n + c`.

**Literature-linked results**

- *theorem, exact match* — Proves the entanglement-assisted quantum Singleton bound k + 2(d - 1) &lt;= n + c in the pure-channel regime 2(d - 1) &lt;= n. (2 declarations; Brun, Devetak & Hsieh 2006; Lai & Ashikhmin 2017; Grassl 2021)

**Sources**: [Lai & Ashikhmin 2017](https://doi.org/10.1109/tit.2017.2711601), *Linear Programming Bounds for Entanglement-Assisted Quantum Error-Correcting Codes by Split Weight Enumerators*; [Grassl 2021](https://doi.org/10.1103/physreva.103.l020601), *Entanglement-assisted quantum communication beating the quantum Singleton bound*; [Rains 1999](https://doi.org/10.1109/18.782103), *Nonbinary quantum codes*; [Brun, Devetak & Hsieh 2006](https://doi.org/10.1126/science.1131563), *Correcting Quantum Errors with Entanglement*


### Unit-Infinity Extended Generalized Reed–Solomon Codes and Dual Hull Criteria

`PaperLib.InformationTheory.EntanglementAssistedCode.UnitExtendedGRS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/EntanglementAssistedCode/UnitExtendedGRS.lean) · 28 public theorems · 3 definitions · 660 lines

This module formalizes the unit-infinity extended Generalized Reed–Solomon code `unitExtGrsCode α v k` on coordinate set `Option ι`, mapping each polynomial `f` of degree `< k` to `(some i ↦ v_i f(α_i), none ↦ [X^{k-1}] f)`, proves its `[|ι| + 1, k, |ι| + 2 - k]` MDS bounds and explicit Euclidean dual, and establishes polynomial characterizations of when a codeword of `grsCode α v k` or `unitExtGrsCode α v k` belongs to its Euclidean or `σ`-Galois (Hermitian) dual.

**Main declarations**

- `TauCeti.LinearCode.unitExtGrsEval`: the evaluation-and-top-coefficient linear map on `Polynomial.degreeLT F k` into `Option ι → F`.
- `TauCeti.LinearCode.unitExtGrsCode`: the unit-infinity extended GRS code of length `|ι| + 1`.
- `TauCeti.LinearCode.dualUnitExtGrsEval`: the dual evaluation linear map into `Option ι → F` with coordinate `none` equal to `- [X^{|ι| - k}] g`.
- `TauCeti.LinearCode.finrank_unitExtGrsCode`, `TauCeti.LinearCode.hammingMinDist_unitExtGrsCode`, `TauCeti.LinearCode.isMDS_unitExtGrsCode`: exact MDS parameters `[|ι| + 1, k, |ι| + 2 - k]`.
- `TauCeti.LinearCode.sum_grsNodalUnit_mul_eval_eq_coeff`: barycentric top-coefficient identity `∑ i, grsNodalUnit hα i * p.eval (α i) = p.coeff (|ι| - 1)` for `deg p < |ι|`.
- `TauCeti.LinearCode.euclideanDual_unitExtGrsCode`: explicit Euclidean dual of `unitExtGrsCode`.
- `TauCeti.LinearCode.mem_euclideanDual_grsCode_eval_iff`, `TauCeti.LinearCode.mem_euclideanDual_unitExtGrsCode_eval_iff`, `TauCeti.LinearCode.mem_galoisDual_grsCode_eval_iff`, and `TauCeti.LinearCode.mem_galoisDual_unitExtGrsCode_eval_iff`: polynomial characterizations of membership in the Euclidean and Galois/Hermitian duals (and thus in the Euclidean and Hermitian hulls) of GRS and unit-extended GRS codes.

**Literature-linked results**

- *theorem, close match* — Identifies the Euclidean dual of unit-extended GRS codes and characterizes polynomial codewords lying in the Euclidean or Galois dual of GRS and extended GRS codes. (4 declarations; MacWilliams & Sloane 1977; Fang & Fu 2019; Fang, Jin, Luo & Ma 2021)

**Sources**: [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Fang & Fu 2019](https://doi.org/10.1109/tit.2019.2916367), *New Constructions of MDS Euclidean Self-Dual Codes From GRS Codes and Extended GRS Codes*; [Fang, Jin, Luo & Ma 2021](https://doi.org/10.1007/s12095-021-00525-8), *New Galois Hulls of GRS Codes and Application to EAQECCs*


