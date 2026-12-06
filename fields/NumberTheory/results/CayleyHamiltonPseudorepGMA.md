# Cayley Hamilton Pseudorep GMA

Area `PaperLib.NumberTheory.CayleyHamiltonPseudorepGMA` of DeepMind's PaperLib: 14 modules, 385 public theorems, 140 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BellaicheChenevierGMA` | 7 | Bellaïche–Chenevier Theorem 1.4.4: Henselian GMA Realization and Faithful Matrix Adaptation |
| `CayleyHamiltonQuotient` | 38 | Kernel Ideals and Cayley–Hamilton Quotients for Determinant Laws |
| `GMADetCompatibility` | 3 | Characteristic-Free Diagonal Determinant Compatibility for GMAs |
| `GMADiagonalCompatibility` | 17 | Diagonal Compatibility and Partition Trace Ideals for Generalized Matrix Algebras |
| `GMAReducibilityIdeal` | 2 | Reducibility Ideals for Generalized Matrix Algebras |
| `GMAWitnesses` | 43 | Concrete GMA Witnesses over `ℤ_p[[T]]`, `ℤ_p[ε]/(ε^3)`, and a Non-Embeddable Counterexample |
| `GeneralizedMatrixAlgebra` | 87 | Generalized Matrix Algebras |
| `HenselianIdempotentGMA` | 15 | Henselian Idempotent Lifting and Characteristic-Free Rank-One Corners |
| `PolynomialDetLaw` | 81 | Multiplicative Homogeneous Polynomial Determinant Laws |
| `ProductDeterminantLaw` | 34 | Products and Powers of Determinant Laws and Noncommutative CRT |
| `SemisimpleDetReconstruction` | 7 | Semisimple Determinant-Law Reconstruction over Fields |
| `SubmoduleGMA` | 13 | Submodule GMAs and Characteristic-Free Degree-2 Determinant Laws |
| `SymmTrace` | 13 | Cycle Traces and Taylor–Rouquier Symmetric Multilinear Traces |
| `TaylorRouquierPseudotrace` | 25 | Taylor–Rouquier Pseudotraces and Equivalence with Determinant Laws |

### Bellaïche–Chenevier Theorem 1.4.4: Henselian GMA Realization and Faithful Matrix Adaptation

`PaperLib.NumberTheory.CayleyHamiltonPseudorepGMA.BellaicheChenevierGMA` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CayleyHamiltonPseudorepGMA/BellaicheChenevierGMA.lean) · 7 public theorems · 2 definitions · 1,228 lines

This file proves Bellaïche–Chenevier (2009, Chapter 1, Theorem 1.4.4(i)–(ii)) unconditionally from standard Lean axioms, building on characteristic-free diagonal determinant compatibility (`GMADetCompatibility`) and Henselian idempotent lifting (`HenselianIdempotentGMA`).

**Main Definitions**

- `GeneralizedMatrixAlgebra.sigmaFinEquiv`: canonical bijection `(Σ i : Fin r, Fin (d i)) ≃ Fin (∑ i : Fin r, d i)`.
- `GeneralizedMatrixAlgebra.extendMatrixRep`: canonical `K`-algebra extension `(K ⊗[A] R) →ₐ[K] Matrix (Fin n) (Fin n) K` of an `A`-algebra representation `R →ₐ[A] Matrix (Fin n) (Fin n) K`.

**Main Results**

- `GeneralizedMatrixAlgebra.exists_gmaStructure_of_henselian_multiplicityFree`: Bellaïche–Chenevier Theorem 1.4.4(i) — Henselian GMA realization for multiplicity-free residual determinants.
- `GeneralizedMatrixAlgebra.exists_gmaStructure_chQuotient_of_henselian_multiplicityFree`: universal Cayley–Hamilton quotient corollary dropping the Cayley–Hamilton assumption on `R`.
- `GeneralizedMatrixAlgebra.exists_adapted_matrix_rep_of_product_of_fields`, `exists_faithful_submoduleGMA_of_gma`, and `exists_faithful_matrix_realization_of_product_of_fields`: Bellaïche–Chenevier Theorem 1.4.4(ii) — adaptation into `M_d(∏ F_s)` and faithful realization as a `SubmoduleGMA` with identical trace ideals.
- `GeneralizedMatrixAlgebra.exists_henselian_bellaicheChenevier_gma_padic`: concrete non-vacuity witness on the non-split congruence GMA `[[ℤ_[2], ℤ_[2]], [2ℤ_[2], ℤ_[2]]]`.

**Literature-linked results**

- *theorem, close match* — Bellaiche-Chenevier Henselian GMA realization theorem for Cayley-Hamilton algebras with multiplicity-free residual determinant laws and faithful submodule-GMA embedding. (5 declarations; Bellaïche & Chenevier 2018)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bellaïche & Chenevier 2018](https://doi.org/10.24033/ast.782), *Families of Galois representations and Selmer groups*


### Kernel Ideals and Cayley–Hamilton Quotients for Determinant Laws

`PaperLib.NumberTheory.CayleyHamiltonPseudorepGMA.CayleyHamiltonQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CayleyHamiltonPseudorepGMA/CayleyHamiltonQuotient.lean) · 38 public theorems · 12 definitions · 1,476 lines

Characteristic-free theory of kernel ideals `ker(D)` and Cayley–Hamilton quotients `R ⧸ CH(D)` for degree-`d` multiplicative polynomial determinant laws `D : R →ₚₗ[A] A`, following Chenevier (2014) and Bellaïche–Chenevier (2009).

**Main Definitions and Results**

- `PolynomialLaw.DeterminantLaw.quotientMkₐ`, `quotientMkₐ_eq_zero_iff`, `quotientLiftₐ`, `quotient_algHom_ext`: canonical two-sided quotient algebra map, kernel characterization, and extensionality for algebra homomorphisms out of `R ⧸ I`.
- `PolynomialLaw.DeterminantLaw.kerIdeal`, `mem_kerIdeal_iff`, `mem_kerIdeal_iff_charpolyRev_mul`: two-sided kernel ideal `ker(D)` and its reverse-characteristic-polynomial characterization.
- `PolynomialLaw.DeterminantLaw.descendQuotient`, `kerIdeal_descendQuotient_kerIdeal`: descent of `D` to `R ⧸ I` for `I ≤ D.kerIdeal`, with trivial kernel on `R ⧸ D.kerIdeal`.
- `PolynomialLaw.DeterminantLaw.charpolyEval`, `IsCayleyHamilton`, `chIdeal`, `chIdeal_le_kerIdeal`, `chQuotientDetLaw`, `isCayleyHamilton_chQuotientDetLaw`: the Cayley–Hamilton ideal `CH(D) ≤ ker(D)` and universal Cayley–Hamilton quotient determinant law.
- `PolynomialLaw.DeterminantLaw.chQuotientLift`, `chQuotientBaseChangeEquiv`, `compAlgHom_chQuotientBaseChangeEquiv`: universal property and base-change invariance.
- `PolynomialLaw.DeterminantLaw.isCayleyHamilton_ofAlgHom_id`, `exists_nontrivial_chIdeal_witness`: concrete witnesses for trivial and proper nontrivial Cayley–Hamilton ideals.

**Literature-linked results**

- *theorem, close match* — Universal property of the Cayley-Hamilton quotient, stability under arbitrary commutative base change, and non-trivial witness. (4 declarations; Chenevier 2014)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Chenevier 2014](https://doi.org/10.1017/cbo9781107446335.008), *The p-adic analytic space of pseudocharacters of a profinite group and pseudorepresentations over arbitrary rings*


### Characteristic-Free Diagonal Determinant Compatibility for GMAs

`PaperLib.NumberTheory.CayleyHamiltonPseudorepGMA.GMADetCompatibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CayleyHamiltonPseudorepGMA/GMADetCompatibility.lean) · 3 public theorems · 4 definitions · 685 lines

This file proves characteristic-free diagonal determinant compatibility for a generalized matrix algebra (GMA) structure `E` and a multiplicative polynomial determinant law `D`: over an arbitrary commutative ring `A`, if every diagonal matrix unit `e = E.matrixUnit i a a` satisfies `D(X e + (1 - e)) = X` in `A[X]`, then the pullback of `D` along the diagonal block embedding `E.diagEmbedding` coincides with the canonical block-diagonal determinant law `diagDetLaw A d`, and consequently the GMA trace form `E.traceLinearMap` equals `D.trace`.

**Main Results**

- `GeneralizedMatrixAlgebra.isCompatibleDetLaw_of_rankOne_idems`: characteristic-free diagonal determinant compatibility from the rank-one idempotent condition `D(X e + (1 - e)) = X`.
- `GeneralizedMatrixAlgebra.traceLinearMap_eq_trace_of_isCompatibleDetLaw`: identification `E.traceLinearMap = D.trace` from diagonal compatibility.
- `GeneralizedMatrixAlgebra.traceLinearMap_eq_trace_of_rankOne_idems`: identification `E.traceLinearMap = D.trace` directly from the rank-one idempotent condition.

**Literature-linked results**

- *theorem, close match* — Characteristic-free diagonal determinant-law compatibility from rank-one diagonal idempotents and equality of the GMA trace with the determinant-law trace. (3 declarations; Chenevier 2014)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Chenevier 2014](https://doi.org/10.1017/cbo9781107446335.008), *The p-adic analytic space of pseudocharacters of a profinite group and pseudorepresentations over arbitrary rings*


### Diagonal Compatibility and Partition Trace Ideals for Generalized Matrix Algebras

`PaperLib.NumberTheory.CayleyHamiltonPseudorepGMA.GMADiagonalCompatibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CayleyHamiltonPseudorepGMA/GMADiagonalCompatibility.lean) · 17 public theorems · 14 definitions · 1,003 lines

This file develops compatibility of determinant laws with generalized matrix algebra (GMA) structures, defines partition trace ideals and reducibility along binary block partitions modulo an ideal, and establishes the diagonal evaluation and cross-block vanishing identities used in the characteristic-free reducibility ideal theorem (Bellaïche–Chenevier 2009, Chapter 1, §1.5).

**Main Definitions**

- `GeneralizedMatrixAlgebra.GMAStructure.diagEmbedding`: the diagonal block algebra embedding `∏ i, M_{d i}(A) →ₐ[A] R`.
- `GeneralizedMatrixAlgebra.GMAStructure.diagEmbeddingBaseChange`: base-changed diagonal block embedding `(∀ i, M_{d i}(B)) →ₐ[B] (B ⊗[A] R)`.
- `GeneralizedMatrixAlgebra.diagDetLaw`: the canonical degree-`∑ d_i` determinant law on `∏ i, M_{d i}(B)`.
- `GeneralizedMatrixAlgebra.partitionDeg`: total block degree `∑_{P i = b} d_i` of a binary partition part.
- `GeneralizedMatrixAlgebra.diagDetLawPart`: partial block-diagonal determinant law `M ↦ ∏_{P i = b} det(M i)`.
- `GeneralizedMatrixAlgebra.IsCompatibleDetLaw`: compatibility of a determinant law with an intrinsic GMA structure on the diagonal block subalgebra.
- `GeneralizedMatrixAlgebra.GMAStructure.partitionTraceIdeal`: the supremum `⨆_{P i ≠ P j} I_{i,j}` of cross-partition trace ideals.
- `GeneralizedMatrixAlgebra.IsReducibleAlong`: reducibility of a GMA determinant law along a binary partition modulo an ideal `I : Ideal A`.

**Main Results**

- `GeneralizedMatrixAlgebra.partitionDeg_add`: the two partition degrees sum to `∑ i, d i`.
- `GeneralizedMatrixAlgebra.eval_diagDetLawPart_one_add_single`: evaluation of `diagDetLawPart` on elementary rank-one perturbations.
- `GeneralizedMatrixAlgebra.eval_diagDetLaw_scale_part`: evaluation of a compatible determinant law on partition-scaled idempotent combinations.
- `GeneralizedMatrixAlgebra.eval_baseChange_cut_diagEmbeddingBaseChange`: diagonal compatibility of the partition-cut determinant law `z ↦ D_B(e_b z e_b + e_{!b})`.
- `GeneralizedMatrixAlgebra.cross_block_mul_eq_zero` and `GeneralizedMatrixAlgebra.eval_one_add_cross_eq_one`: vanishing of cross-partition products and unipotence invariance modulo ideals containing the partition trace ideal.

**Literature-linked results**

- *theorem, close match* — Diagonal evaluation formula and cross-block vanishing identities for compatible determinant laws on generalized matrix algebras. (4 declarations; Bellaïche & Chenevier 2018)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bellaïche & Chenevier 2018](https://doi.org/10.24033/ast.782), *Families of Galois representations and Selmer groups*


### Reducibility Ideals for Generalized Matrix Algebras

`PaperLib.NumberTheory.CayleyHamiltonPseudorepGMA.GMAReducibilityIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CayleyHamiltonPseudorepGMA/GMAReducibilityIdeal.lean) · 2 public theorems · 11 definitions · 1,493 lines

This file proves the characteristic-free reducibility ideal theorem for determinant laws compatible with a generalized matrix algebra (GMA) structure (Bellaïche–Chenevier 2009, Chapter 1, Proposition 1.5.1), together with a concrete non-vacuity witness on the congruence GMA `[[ℤ, ℤ], [2ℤ, ℤ]]`.

**Main Results**

- `GeneralizedMatrixAlgebra.isReducibleAlong_iff_partitionTraceIdeal_le`: Bellaïche–Chenevier Proposition 1.5.1 (characteristic-free reducibility ideal theorem): a compatible determinant law `(D, E)` is reducible along a binary block partition `P` modulo an ideal `I` if and only if `E.partitionTraceIdeal hd P ≤ I`.
- `GeneralizedMatrixAlgebra.exists_nontrivial_reducibility_ideal_int`: concrete non-vacuity witness on the congruence GMA `[[ℤ, ℤ], [2ℤ, ℤ]]` over `ℤ`, showing that the partition trace ideal equals `2ℤ`, the law is reducible modulo `2ℤ`, and it is not reducible modulo `0`.

**Literature-linked results**

- *theorem, close match* — Characteristic-free Bellaiche-Chenevier reducibility ideal theorem characterizing block-partition reducibility modulo I via containment of the partition trace ideal. (2 declarations; Bellaïche & Chenevier 2018)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bellaïche & Chenevier 2018](https://doi.org/10.24033/ast.782), *Families of Galois representations and Selmer groups*


### Concrete GMA Witnesses over `ℤ_p[[T]]`, `ℤ_p[ε]/(ε^3)`, and a Non-Embeddable Counterexample

`PaperLib.NumberTheory.CayleyHamiltonPseudorepGMA.GMAWitnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CayleyHamiltonPseudorepGMA/GMAWitnesses.lean) · 43 public theorems · 14 definitions · 1,431 lines

This file constructs concrete, unconditional witnesses for the theory of generalized matrix algebras (GMAs), determinant laws, and reducibility ideals using standard Lean axioms:

1. **General bridges**: trace-ideal identification between `StandardGMA` and `GMAStructure`, trace-rigidity of determinant laws over rings embedding into rings where `d!` is a unit, diagonal compatibility of `SubmoduleGMA.detLaw`, and universal Cayley–Hamiltonness of `StandardGMA.detLawTwo`.
2. **Ideal-weighted submodule GMAs**: a reusable constructor `idealWeightedSubmoduleGMA` yielding types `(1, 1)`, `(1, 1, 1)`, and `(2, 1)` over any commutative ring `A` with parameter `t : A`, instantiated over both `PowerSeries ℤ_[p]` (with `t = T`) and `Polynomial ℤ_[p] ⧸ Ideal.span {X ^ 3}` (with `t = ε`) for every prime `p`.
3. **Non-embeddable rank-2 off-diagonal counterexample**: an explicit type-`(1, 1)` standard GMA `rankTwoOffDiagGMA p` over `ℤ_[p]` with `A_{0, 1} = ℤ_[p] × ℤ_[p]` and `A_{1, 0} = p ℤ_[p]` which is faithfully Cayley–Hamilton of dimension `2` (`chIdeal = ⊥`) yet admits no injective `ℤ_[p]`-algebra homomorphism into `M_2(ℤ_[p])` (and hence is not isomorphic to any subalgebra of `M_2(ℤ_[p])`).

**Public declarations** (extracted from source; the module docstring lists none)

`StandardGMA.toGMAStructure_traceIdeal`, `StandardGMA.toGMAStructure_partitionTraceIdeal`, `determinantLaw_eq_of_trace_eq_of_injective_ringHom`, `SubmoduleGMA.isCompatibleDetLaw_of_injective_ringHom`, `StandardGMA.detLawTwo_isCayleyHamilton`, `StandardGMA.detLawTwo_chIdeal_eq_bot`, `idealWeightedSubmoduleGMA`, `idealWeightedSubmoduleGMA_submod`, `idealWeightedSubmoduleGMA_diagLinearEquiv`, `idealWeightedSubmoduleGMA_traceIdeal`, `idealWeightedSubmoduleGMA_trace`, `typeOneOneGMA`, `typeOneOneGMA_submod`, `typeOneOneGMA_trace`, `typeOneOneGMA_ground`, `typeOneOneGMA_traceIdeal`, `typeOneOneGMA_isReducibleAlong_iff`, `typeOneOneOneGMA`, `typeOneOneOneGMA_submod`, `typeOneOneOneGMA_trace`, `typeOneOneOneGMA_traceIdeal_01`, `typeOneOneOneGMA_traceIdeal_02`, `typeOneOneOneGMA_isReducibleAlong_iff`, `typeOneOneOneGMA_mul_submod_lt`, `typeOneOneOneGMA_noncomm`, `typeTwoOneGMA`, `typeTwoOneGMA_submod`, `typeTwoOneGMA_trace`, `typeTwoOneGMA_traceIdeal`, `typeTwoOneGMA_isReducibleAlong_iff`, `TruncPolyCube`, `truncEps`, `truncEps_def`, `truncEps_pow_three`, `powerSeriesX_padicInt_properties`, `truncEps_padicInt_properties`, `typeOneOneGMA_powerSeries_padicInt`, `typeOneOneOneGMA_powerSeries_padicInt`, `typeTwoOneGMA_powerSeries_padicInt`, `typeOneOneGMA_truncPolyCube_padicInt` …

**Literature-linked results**

- *theorem, close match* — Trace-ideal agreement, Cayley-Hamilton property of degree-2 standard GMA determinant laws, and counterexample showing non-embeddability into a matrix algebra over a commutative ring. (4 declarations; Bellaïche & Chenevier 2018)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bellaïche & Chenevier 2018](https://doi.org/10.24033/ast.782), *Families of Galois representations and Selmer groups*


### Generalized Matrix Algebras

`PaperLib.NumberTheory.CayleyHamiltonPseudorepGMA.GeneralizedMatrixAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CayleyHamiltonPseudorepGMA/GeneralizedMatrixAlgebra.lean) · 87 public theorems · 19 definitions · 1,283 lines

This file develops the theory of generalized matrix algebras (GMAs) over an arbitrary commutative ring `A`, following Bellaïche–Chenevier (2009, Chapter 1, §1.3).

**Main Definitions**

- `GeneralizedMatrixAlgebra.GMAStructure A R d`: an intrinsic GMA structure of type `d : Fin r → ℕ` on an `A`-algebra `R`, consisting of a complete orthogonal family of idempotents `e_i`, `A`-algebra isomorphisms `e_i R e_i ≃ₐ[A] M_{d_i}(A)`, and trace commutativity `Tr(xy) = Tr(yx)`.
- `GeneralizedMatrixAlgebra.GMAStructure.traceLinearMap`, `matrixUnit`, `rankOneIdem`, `blockModule`, `diagBlockEquiv`, `structMap`, and `traceIdeal`: the trace form, block matrix units, rank-one Peirce modules `A_{i,j}`, structural multiplication maps, and trace ideals `I_{i,j}`.
- `GeneralizedMatrixAlgebra.StandardGMA A d` and `StandardGMA.BlockMatrix`: abstract block-matrix GMA data `(A_{i,j}, φ_i, m_{i,j,k})` satisfying `(UNIT)`, `(ASSOC)`, and `(COMM)`, together with the associated block-matrix `A`-algebra.
- `GeneralizedMatrixAlgebra.GMAStructure.blockMatrixAlgEquiv`: the canonical `A`-algebra isomorphism `R ≃ₐ[A] (E.toStandardGMA hd).BlockMatrix` intertwining traces and idempotents.

**Main Results**

- `GeneralizedMatrixAlgebra.GMAStructure.traceIdeal_symm`, `traceIdeal_self`, `traceIdeal_mul_le`: symmetry, diagonal unitality, and the triangle inequality `I_{i,j} I_{j,k} ≤ I_{i,k}`.
- `GeneralizedMatrixAlgebra.GMAStructure.blockMatrixAlgEquiv_traceLinearMap` and `blockMatrixAlgEquiv_idem`: structural equivalence between intrinsic and standard GMAs.
- `GeneralizedMatrixAlgebra.eval_one_add_mul_comm`, `eval_one_add_offDiag_eq_one`, and `eval_one_add_offDiag_eq_one_symm`: commutativity `D(1 + u v) = D(1 + v u)` and unipotence invariance `D(1 + z) = 1` for off-diagonal elements relative to an idempotent `e`.
- `GeneralizedMatrixAlgebra.exists_nontrivial_congruence_gma_int`: concrete non-vacuity witness for the `2 × 2` congruence GMA `[[ℤ, ℤ], [2ℤ, ℤ]]`.

**Literature-linked results**

- *theorem, close match* — Centrality of the GMA trace, algebra equivalence with standard block matrices, and explicit congruence GMA witness over Z. (3 declarations; Bellaïche & Chenevier 2018)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Bellaïche & Chenevier 2018](https://doi.org/10.24033/ast.782), *Families of Galois representations and Selmer groups*


### Henselian Idempotent Lifting and Characteristic-Free Rank-One Corners

`PaperLib.NumberTheory.CayleyHamiltonPseudorepGMA.HenselianIdempotentGMA` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CayleyHamiltonPseudorepGMA/HenselianIdempotentGMA.lean) · 15 public theorems · 3 definitions · 1,137 lines

This file develops the characteristic-free lifting and corner-algebra foundations underlying Bellaïche–Chenevier Theorem 1.4.4 (2009, Chapter 1, §1.4) using standard Lean axioms:

1. **Unit, Orthogonal Idempotent, and Matrix-Unit Lifting** (`isUnit_of_isUnit_ground`, `isUnit_of_isUnit_residue_ground`, `isUnit_of_map_eq_one_local`, `lift_orthogonalIdempotents`, `lift_completeOrthogonalIdempotents_of_pos`, `lift_completeOrthogonalIdempotents`, `lift_completeOrthogonalIdempotents_fintype`, `lift_matrixUnits_block`): lifting units, complete orthogonal idempotent families, and full block matrix units over Henselian local rings for integral and Cayley–Hamilton algebras.
2. **Characteristic-Free Rank-One Corner Theorem** (`eval_idem_X_add_one_sub_eq_pow`, `trace_eq_one_of_eval_idem_eq_X`, `rankOne_corner_eq_smul`, `rankOneCornerAlgEquiv`, `rankOneCornerAlgEquiv_apply`, `rankOneCornerAlgEquiv_symm_val`): over any commutative ring `A`, if `(R, D)` is Cayley–Hamilton and `e ∈ R` is an idempotent with `D(X e + (1 - e)) = X`, then `e R e = A • e ≃ₐ[A] A` via `D.trace`.
3. **Matrix Cayley–Hamilton & Non-Vacuity Witness** (`isCayleyHamilton_ofMatrixDet`, `exists_henselian_rankOne_corner_and_lift_witness`): verifies that `ofMatrixDet A I` is Cayley–Hamilton and instantiates both Henselian lifting and the rank-one corner theorem on `Matrix (Fin 2) (Fin 2) ℤ_[2]`.

**Public declarations** (extracted from source; the module docstring lists none)

`isUnit_of_isUnit_ground`, `isUnit_of_isUnit_residue_ground`, `isUnit_of_map_eq_one_local`, `lift_orthogonalIdempotents`, `lift_completeOrthogonalIdempotents_of_pos`, `lift_completeOrthogonalIdempotents`, `lift_completeOrthogonalIdempotents_fintype`, `lift_matrixUnits_block`, `eval_idem_X_add_one_sub_eq_pow`, `trace_eq_one_of_eval_idem_eq_X`, `rankOne_corner_eq_smul`, `rankOneCornerAlgEquiv`, `rankOneCornerAlgEquiv_apply`, `rankOneCornerAlgEquiv_symm_val`, `isCayleyHamilton_ofMatrixDet`, `exists_henselian_rankOne_corner_and_lift_witness`

**Literature-linked results**

- *theorem, close match* — Lifting of finite complete systems of orthogonal idempotents over Henselian rings and rank-one corner algebra triviality. (4 declarations; Bellaïche & Chenevier 2018)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bellaïche & Chenevier 2018](https://doi.org/10.24033/ast.782), *Families of Galois representations and Selmer groups*


### Multiplicative Homogeneous Polynomial Determinant Laws

`PaperLib.NumberTheory.CayleyHamiltonPseudorepGMA.PolynomialDetLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CayleyHamiltonPseudorepGMA/PolynomialDetLaw.lean) · 81 public theorems · 17 definitions · 1,497 lines

This file develops the characteristic-free theory of degree-`d` multiplicative polynomial laws (determinant laws / pseudorepresentations) `D : R →ₚₗ[A] A` on an associative `A`-algebra `R`, following Roby (1963), Chenevier (2014), and Bellaïche–Chenevier (2009, Chapter 1).

**Main Definitions**

- `PolynomialLaw.DeterminantLaw A R d`: a degree-`d` homogeneous multiplicative `A`-polynomial law `R →ₚₗ[A] A`, equivalently an `A`-algebra homomorphism from Roby's divided-power algebra `RobyAlgebra A R d →ₐ[A] A`.
- `PolynomialLaw.DeterminantLaw.eval`: the scalar evaluation `S ⊗[A] R → S` for any commutative `A`-algebra `S`.
- `PolynomialLaw.DeterminantLaw.charpoly` and `charpolyRev`: the characteristic polynomial `P_D(r, X) = D(X - r)` and reverse characteristic polynomial `D(1 - X r)`.
- `PolynomialLaw.DeterminantLaw.extTraceLaw`, `extTrace`, and `trace`: the degree-`k` exterior trace laws `Λ_k` and the trace linear form `Λ_1 : R →ₗ[A] A`.

**Main Results**

- `PolynomialLaw.DeterminantLaw.charpoly_monic` and `charpoly_mul_comm`: `P_D(r, X)` is monic of degree `d` and satisfies `P_D(r s, X) = P_D(s r, X)` over every commutative ring `A`.
- `PolynomialLaw.DeterminantLaw.newton_identity`: the characteristic-free Newton/Amitsur identity `k • Λ_k(r) = ∑_{j=1}^k (-1)^{j-1} Λ_{k-j}(r) T(r^j)`.
- `PolynomialLaw.DeterminantLaw.eq_of_trace_eq_of_isUnit_factorial`: when `d!` is invertible in `A`, a degree-`d` determinant law is uniquely determined by its trace linear form.

**Literature-linked results**

- *theorem, close match* — Newton identities relating characteristic polynomial coefficients to power traces and uniqueness of determinant laws from traces when d! is invertible. (3 declarations; Chenevier 2014)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynomes et lois formelles en théorie des modules*; [Chenevier 2014](https://doi.org/10.1017/cbo9781107446335.008), *The p-adic analytic space of pseudocharacters of a profinite group and pseudorepresentations over arbitrary rings*


### Products and Powers of Determinant Laws and Noncommutative CRT

`PaperLib.NumberTheory.CayleyHamiltonPseudorepGMA.ProductDeterminantLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CayleyHamiltonPseudorepGMA/ProductDeterminantLaw.lean) · 34 public theorems · 8 definitions · 884 lines

This module develops finite products and powers of determinant laws, matrix representation laws, noncommutative Chinese remainder reconstruction for weighted and multiplicity-free families of surjective matrix representations over an arbitrary field `k`, kernel identification `D.kerIdeal = ⨅ i, ker (ρ i)`, and Brauer–Nesbitt / Chenevier uniqueness of blocks, dimensions, multiplicities, kernels, and intertwining `k`-linear isomorphisms (Chenevier 2014, §2; Bellaïche–Chenevier 2009, Proposition 1.3.1), proved under standard Lean axioms.

**Main Definitions**

- `PolynomialLaw.DeterminantLaw.castDegree`, `pow`, and `finProd`: degree casts, pointwise powers, and finite products of determinant laws.
- `PolynomialLaw.DeterminantLaw.quotientKerIdealEquivPiMatrixPow` and `quotientKerIdealEquivPiMatrix`: canonical `k`-algebra isomorphism `(R ⧸ D.kerIdeal) ≃ₐ[k] ∀ i : Fin r, Matrix (Fin (d i)) (Fin (d i)) k`.

**Main Results**

- `PolynomialLaw.DeterminantLaw.ext_ground_of_infinite`: over an infinite integral domain, a determinant law is uniquely determined by its ground map.
- `PolynomialLaw.DeterminantLaw.isCoatom_ker_of_surjective_isSimpleRing`, `surjective_piAlgHom_of_pairwise_comaximal`, and `surjective_piAlgHom_matrixRep`: noncommutative Chinese remainder surjectivity.
- `PolynomialLaw.DeterminantLaw.kerIdeal_finProd_pow_ofMatrixRep` and `kerIdeal_finProd_ofMatrixRep`: kernel identification `D.kerIdeal = ⨅ i, ker (ρ i)` over any field `k`.
- `PolynomialLaw.DeterminantLaw.exists_linearEquiv_intertwining_matrixRep_of_ker_eq`, `uniqueness_finProd_pow_ofMatrixRep`, and `uniqueness_finProd_ofMatrixRep`: Brauer–Nesbitt / Chenevier uniqueness of blocks, dimensions, multiplicities, kernels, and simple modules up to permutation over any field `k`.

**Literature-linked results**

- *theorem, close match* — Kernel ideal identification and Brauer-Nesbitt / Chenevier uniqueness of constituent matrix representations up to isomorphism. (3 declarations; Chenevier 2014)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Chenevier 2014](https://doi.org/10.1017/cbo9781107446335.008), *The p-adic analytic space of pseudocharacters of a profinite group and pseudorepresentations over arbitrary rings*


### Semisimple Determinant-Law Reconstruction over Fields

`PaperLib.NumberTheory.CayleyHamiltonPseudorepGMA.SemisimpleDetReconstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CayleyHamiltonPseudorepGMA/SemisimpleDetReconstruction.lean) · 7 public theorems · 2 definitions · 904 lines

Building on `ProductDeterminantLaw`, this module proves Jacobson-radical vanishing and semisimplicity of finite-dimensional quotients `R ⧸ D.kerIdeal`, classifies determinant laws on matrix algebras `M_n(k)` and finite products `∏ i, M_{d_i}(k)` over an arbitrary field `k` via transvections, and establishes absolute semisimple reconstruction over algebraically closed fields (Chenevier 2014, §2; Bellaïche–Chenevier 2009, Proposition 1.3.1), under standard Lean axioms.

**Main Results**

- `PolynomialLaw.DeterminantLaw.jacobson_quotientKerIdeal_eq_bot` and `isSemisimpleRing_quotientKerIdeal`: Jacobson-radical vanishing and semisimplicity of finite-dimensional `R ⧸ D.kerIdeal`.
- `PolynomialLaw.DeterminantLaw.exists_finProd_pow_piMatrix` and `exists_pow_ofMatrixDet`: classification of determinant laws on `∏ i, M_{d_i}(k)` and `M_n(k)` over any field `k`.
- `PolynomialLaw.DeterminantLaw.semisimple_detLaw_reconstruction_algClosed`: absolute semisimple reconstruction over an algebraically closed field `k`.
- `PolynomialLaw.DeterminantLaw.exists_nontrivial_semisimple_reconstruction_of_field` and `exists_nontrivial_semisimple_reconstruction_algClosed`: concrete non-vacuity witnesses.

**Literature-linked results**

- *theorem, close match* — Semisimplicity of R / ker(D), classification of determinant laws on matrix algebras, and Chenevier's semisimple representation reconstruction over algebraically closed fields. (4 declarations; Chenevier 2014)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Chenevier 2014](https://doi.org/10.1017/cbo9781107446335.008), *The p-adic analytic space of pseudocharacters of a profinite group and pseudorepresentations over arbitrary rings*


### Submodule GMAs and Characteristic-Free Degree-2 Determinant Laws

`PaperLib.NumberTheory.CayleyHamiltonPseudorepGMA.SubmoduleGMA` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CayleyHamiltonPseudorepGMA/SubmoduleGMA.lean) · 13 public theorems · 18 definitions · 1,205 lines

This file develops faithful submodule generalized matrix algebras (`SubmoduleGMA`) and the characteristic-free canonical degree-2 determinant law (`StandardGMA.detLawTwo`) on any type-`(1, 1)` standard GMA (Bellaïche–Chenevier 2009, Chapter 1, §1.3).

**Main Definitions**

- `GeneralizedMatrixAlgebra.SubmoduleGMA A K d`: a faithful GMA realized by `A`-submodules `A_{i,j} ⊆ K` of a commutative `A`-algebra `K` with injective structure map `algebraMap A K`.
- `GeneralizedMatrixAlgebra.SubmoduleGMA.toStandardGMA`, `toMatrixAlgHom`, and `detLaw`: the standard block-matrix GMA, faithful matrix embedding into `M_{∑ d_i}(K)`, and canonical degree-`∑ d_i` polynomial determinant law over `A`.
- `GeneralizedMatrixAlgebra.StandardGMA.detLawTwo`: the characteristic-free canonical degree-2 determinant law `a₁₁ a₂₂ - φ₀(a₁₂ a₂₁)` on any `StandardGMA A ![1, 1]` over any commutative ring `A`.

**Main Results**

- `GeneralizedMatrixAlgebra.SubmoduleGMA.toMatrixAlgHom_injective`, `algebraMap_ground_detLaw`, `trace_detLaw`, and `detLaw_charpolyEval_eq_zero`: faithfulness, ground determinant, trace compatibility, and the Cayley–Hamilton identity for `SubmoduleGMA.detLaw`.
- `GeneralizedMatrixAlgebra.StandardGMA.ground_detLawTwo`, `trace_detLawTwo`, `detLawTwo_charpolyEval_eq_zero`, and `detLawTwo_baseChange_charpolyEval_eq_zero`: ground formula, trace compatibility, and universal Cayley–Hamilton identity for `detLawTwo`.
- `GeneralizedMatrixAlgebra.exists_nontrivial_submoduleGMA_int`: concrete non-vacuity witness on the congruence GMA `[[ℤ, ℤ], [2ℤ, ℤ]]`.

**Literature-linked results**

- *theorem, close match* — Injectivity of the matrix embedding and Cayley-Hamilton annihilation for submodule GMAs and type-(1, 1) standard GMAs. (3 declarations; Bellaïche & Chenevier 2018)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Bellaïche & Chenevier 2018](https://doi.org/10.24033/ast.782), *Families of Galois representations and Selmer groups*


### Cycle Traces and Taylor–Rouquier Symmetric Multilinear Traces

`PaperLib.NumberTheory.CayleyHamiltonPseudorepGMA.SymmTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CayleyHamiltonPseudorepGMA/SymmTrace.lean) · 13 public theorems · 7 definitions · 921 lines

This file develops the characteristic-free combinatorial theory of Taylor–Rouquier symmetric multilinear traces `S_m(T)` attached to an `A`-linear map `T : R →ₗ[A] A` on an associative unital `A`-algebra `R`.

**Main Definitions**

- `PolynomialLaw.cycleTrace`: for a linear map `T : R →ₗ[A] A` and permutation `σ : Equiv.Perm (Fin m)`, the product over orbit-minimal indices of `T` applied to the ordered cyclic product along each orbit of `σ`.
- `PolynomialLaw.symmTrace`: the signed sum `S_m(T)(x) = ∑ σ, sgn(σ) * cycleTrace T σ x`.
- `PolynomialLaw.symmTraceMultilinearMap`: `symmTrace T m` packaged as an `A`-multilinear map.
- `PolynomialLaw.baseChangeTrace`: scalar extension `S ⊗[A] R →ₗ[S] S` of `T : R →ₗ[A] A`.

**Main Results**

- `PolynomialLaw.symmTrace_zero`, `PolynomialLaw.symmTrace_one`, `PolynomialLaw.symmTrace_two`: low-degree evaluations of `S_m(T)`.
- `PolynomialLaw.symmTrace_succ`: the Taylor–Rouquier recursion expressing `S_{m+1}(T)` in terms of `S_m(T)`.
- `PolynomialLaw.symmTrace_comp_equiv`: full `S_m`-symmetry of `symmTrace T m` when `T` is central (`T (a * b) = T (b * a)`).
- `PolynomialLaw.symmTrace_map` and `PolynomialLaw.symmTrace_baseChange`: functoriality along intertwining ring homomorphisms and compatibility with arbitrary scalar extension `A → S`.
- `PolynomialLaw.exists_nontrivial_symmTrace_fin_two_int`: concrete non-vacuity witness on `M_2(ℤ)` verifying `S_2(tr)(M, M) = -2` and `S_3(tr)(M, M, M) = 0`.

**Literature-linked results**

- *theorem, close match* — Low-degree evaluations and base-change functoriality of Taylor-Rouquier symmetric multilinear traces. (4 declarations; Rouquier 1996)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Rouquier 1996](https://doi.org/10.1006/jabr.1996.0083), *Caractérisation des caractères et Pseudo-caractères*


### Taylor–Rouquier Pseudotraces and Equivalence with Determinant Laws

`PaperLib.NumberTheory.CayleyHamiltonPseudorepGMA.TaylorRouquierPseudotrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/CayleyHamiltonPseudorepGMA/TaylorRouquierPseudotrace.lean) · 25 public theorems · 9 definitions · 1,254 lines

This file develops degree-`d` Taylor–Rouquier pseudotraces `TaylorRouquierPseudotrace A R d`, establishes the characteristic-free forward map from degree-`d` determinant laws to degree-`d` Taylor–Rouquier pseudotraces via polarized exterior traces, and proves the equivalence between `DeterminantLaw A R d` and `TaylorRouquierPseudotrace A R d` whenever `d!` is a unit in `A`.

**Main Definitions**

- `PolynomialLaw.TaylorRouquierPseudotrace A R d`: a central `A`-linear map `T : R →ₗ[A] A` with `T(1) = d` and `S_{d+1}(T) = 0`.
- `PolynomialLaw.TaylorRouquierPseudotrace.baseChange`: base change of a Taylor–Rouquier pseudotrace along any commutative `A`-algebra `S`.
- `PolynomialLaw.DeterminantLaw.polarizedExtTrace`: the multilinear coefficient of `∏ i, X_i` in `D(1 + ∑ i, X_i ⊗ x_i)`.
- `PolynomialLaw.DeterminantLaw.toPseudotrace`: the characteristic-free forward map `DeterminantLaw A R d → TaylorRouquierPseudotrace A R d`.
- `PolynomialLaw.TaylorRouquierPseudotrace.toDeterminantLaw` and `PolynomialLaw.DeterminantLaw.pseudotraceEquiv`: the inverse construction and equivalence `DeterminantLaw A R d ≃ TaylorRouquierPseudotrace A R d` when `IsUnit (d.factorial : A)`.

**Main Results**

- `PolynomialLaw.DeterminantLaw.polarizedExtTrace_succ`: the characteristic-free recursion for polarized exterior traces.
- `PolynomialLaw.DeterminantLaw.symmTrace_trace_eq_polarizedExtTrace`: characteristic-free identification `S_m(D.trace)(x) = polarizedExtTrace D m x` for all `m : ℕ`.
- `PolynomialLaw.TaylorRouquierPseudotrace.descFactorial_mul_symmTrace_eq`: the characteristic-free Rouquier–Chenevier identity implying multiplicativity of `D_T`.
- `PolynomialLaw.DeterminantLaw.pseudotraceEquiv`: canonical equivalence between degree-`d` determinant laws and Taylor–Rouquier pseudotraces when `d!` is invertible in `A`.
- `PolynomialLaw.exists_nontrivial_taylorRouquierPseudotrace_fin_two_rat`: concrete non-vacuity witness on `M_2(ℚ)`.

**Literature-linked results**

- *theorem, close match* — Multiplicativity relation for S_d(T) and bijection between degree-d determinant laws and Taylor-Rouquier pseudotraces when d! is a unit. (4 declarations; Rouquier 1996)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Taylor 1991](https://doi.org/10.1215/s0012-7094-91-06312-x), *Galois representations associated to Siegel modular forms of low weight*; [Rouquier 1996](https://doi.org/10.1006/jabr.1996.0083), *Caractérisation des caractères et Pseudo-caractères*


