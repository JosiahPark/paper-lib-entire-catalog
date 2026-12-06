# Constacyclic QMDS

Area `PaperLib.InformationTheory.ConstacyclicQMDS` of DeepMind's PaperLib: 7 modules, 235 public theorems, 48 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AshikhminKnill` | 27 | Stabilizer Projectors and the Ashikhmin–Knill Hermitian Stabilizer Theorem |
| `ExtendedGRS` | 65 | Projectively Extended Generalized Reed–Solomon Codes and Vandermonde Check Duality |
| `GaloisDescent` | 43 | Galois Conjugation of Linear Codes and Descent of Homogeneous Linear Systems |
| `HermitianGRS` | 21 | Hermitian Self-Orthogonality Criteria and Obstructions for GRS and Extended GRS Codes |
| `QuantumCode` | 33 | Multi-Qudit Hilbert Spaces and Knill–Laflamme Error Detection/Correction |
| `QuantumSingletonBound` | 24 | Hilbert-Space Quantum Singleton Bound |
| `WeylOperator` | 22 | Finite-Field Heisenberg–Weyl Operator Algebra on Qudit Spaces |

### Stabilizer Projectors and the Ashikhmin–Knill Hermitian Stabilizer Theorem

`PaperLib.InformationTheory.ConstacyclicQMDS.AshikhminKnill` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ConstacyclicQMDS/AshikhminKnill.lean) · 27 public theorems · 8 definitions · 1,041 lines

This module constructs `q`-ary Hilbert-space quantum stabilizer codes on `QuditSpace F ι` from symplectic-isotropic `F`-subspaces and `σ`-Hermitian self-orthogonal `E`-linear codes over a quadratic finite-field extension `(E, σ)`:

1. **Commuting `p`-torsion stabilizer projectors and isotropic stabilizer codes** (`QuantumInformation.projOne`, `QuantumInformation.stabilizerProj`, `QuantumInformation.stabilizerCode`, `QuantumInformation.card_mul_finrank_stabilizerCode`, `QuantumInformation.detectsQuantumErrors_stabilizerCode`).
2. **Ashikhmin–Knill Hermitian stabilizer theorem and alphabet transport** (`QuantumInformation.hermitianStabilizerCode`, `QuantumInformation.ashikhmin_knill_hermitian_stabilizer`, `QuantumInformation.ashikhmin_knill_quantumMDS`, `QuantumInformation.quditAlphabetEquiv`, `QuantumInformation.exists_quantumMDS_of_hermitian_self_orthogonal`, `QuantumInformation.exists_quantumCodeQary_of_hermitian_self_orthogonal`).

**Main declarations**

- `QuantumInformation.projOne`, `QuantumInformation.stabilizerProj`, `QuantumInformation.stabilizerCode`
- `QuantumInformation.card_mul_finrank_stabilizerCode`, `QuantumInformation.detectsQuantumErrors_stabilizerCode`
- `QuantumInformation.hermitianStabilizerCode`, `QuantumInformation.ashikhmin_knill_hermitian_stabilizer`, `QuantumInformation.ashikhmin_knill_quantumMDS`
- `QuantumInformation.quditAlphabetEquiv`, `QuantumInformation.exists_quantumMDS_of_hermitian_self_orthogonal`, `QuantumInformation.exists_quantumCodeQary_of_hermitian_self_orthogonal`

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information. 10th Anniversary Edition*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [Ashikhmin & Knill 2001](https://doi.org/10.1109/18.959288), *Nonbinary quantum stabilizer codes*; [Ketkar, Klappenecker, Kumar & Sarvepalli 2006](https://doi.org/10.1109/tit.2006.883612), *Nonbinary Stabilizer Codes Over Finite Fields*


### Projectively Extended Generalized Reed–Solomon Codes and Vandermonde Check Duality

`PaperLib.InformationTheory.ConstacyclicQMDS.ExtendedGRS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ConstacyclicQMDS/ExtendedGRS.lean) · 65 public theorems · 7 definitions · 1,225 lines

This module formalizes projectively extended Generalized Reed–Solomon (`PaperLib.InformationTheory.extGrsCode`) and extended Reed–Solomon (`PaperLib.InformationTheory.extReedSolomonCode`) evaluation codes on `Option ι` obtained by adjoining an extra coordinate `none : Option ι` (the point at infinity of the projective line) storing the weighted `(k - 1)`-th polynomial coefficient `(v none : K) * f.coeff (k - 1)`, together with truncated and extended Vandermonde parity-check matrices and explicit Lagrange Euclidean duality. All results in this module are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.InformationTheory.extGrsEvalLinearMap`: extended weighted polynomial evaluation map `Polynomial.degreeLT K k →ₗ[K] (Option ι → K)` sending `f` to `(v none : K) * f.1.coeff (k - 1)` at `none` and `(v (some i) : K) * f.1.eval (α i)` at `some i`.
- `PaperLib.InformationTheory.extGrsCode`, `PaperLib.InformationTheory.extReedSolomonCode`: extended Generalized Reed–Solomon and extended Reed–Solomon linear codes on `Option ι`.
- `PaperLib.InformationTheory.extGrsEncodingEquiv`: bundled `K`-linear encoding isomorphism `Polynomial.degreeLT K k ≃ₗ[K] PaperLib.InformationTheory.extGrsCode α v k` when `α` is injective and `k ≤ Fintype.card ι + 1`.
- `PaperLib.InformationTheory.vandermondeCheck`, `PaperLib.InformationTheory.extVandermondeCheck`, `PaperLib.InformationTheory.extNodalUnit`: truncated `(n - 1) × n` and extended `n × (n + 1)` Vandermonde parity-check matrices and the extended barycentric nodal weight unit.

**Main results**

- `PaperLib.InformationTheory.isMonomialEquivalent_extGrsCode_extReedSolomonCode`, `PaperLib.InformationTheory.grsCode_mul_const`, `PaperLib.InformationTheory.extGrsCode_mul_const`, `PaperLib.InformationTheory.not_extReedSolomonCode_mono_one_two`: monomial equivalence between extended GRS and extended RS codes, invariance under global nonzero multiplier scaling, and non-monotonicity in the degree bound `k`.
- `PaperLib.InformationTheory.extGrsCode_zero`, `PaperLib.InformationTheory.extReedSolomonCode_zero`, `PaperLib.InformationTheory.extGrsCode_eq_top_of_card_add_one_le`, `PaperLib.InformationTheory.extGrsCode_eq_top_of_card_add_one`, `PaperLib.InformationTheory.extReedSolomonCode_eq_top_of_card_add_one_le`, `PaperLib.InformationTheory.injective_extGrsEvalLinearMap`, `PaperLib.InformationTheory.finrank_extGrsCode`, `PaperLib.InformationTheory.finrank_extReedSolomonCode`, `PaperLib.InformationTheory.extGrsCode_ne_bot`, `PaperLib.InformationTheory.card_add_two_sub_le_hammingNorm_extGrsEvalLinearMap`, `PaperLib.InformationTheory.hammingMinDist_extGrsCode`, `PaperLib.InformationTheory.hammingMinDist_extReedSolomonCode`, `PaperLib.InformationTheory.isMDS_extGrsCode`, `PaperLib.InformationTheory.isMDS_extReedSolomonCode`: boundary regimes, injective encoding, exact dimension `k`, nonzero evaluation weight bound, minimum distance `Fintype.card ι + 2 - k`, and MDS optimality across `1 ≤ k ≤ Fintype.card ι + 1`.
- `PaperLib.InformationTheory.reindex_puncture_extGrsCode`, `PaperLib.InformationTheory.reindex_shorten_extGrsCode`, `PaperLib.InformationTheory.reindex_puncture_extReedSolomonCode`, `PaperLib.InformationTheory.reindex_shorten_extReedSolomonCode`: exact puncturing and shortening bridges back to `grsCode` and `reedSolomonCode`.
- `PaperLib.InformationTheory.ker_vandermondeCheck_eq_span`, `PaperLib.InformationTheory.finrank_ker_vandermondeCheck`, `PaperLib.InformationTheory.eq_smul_grsNodalUnit_of_vandermondeCheck_mulVec_eq_zero`, `PaperLib.InformationTheory.coord_ne_zero_of_vandermondeCheck_mulVec_eq_zero`, `PaperLib.InformationTheory.euclideanDual_grsCode_of_vandermondeCheck_ker`, `PaperLib.InformationTheory.sum_grsNodalUnit_mul_pow_card_sub_one`, `PaperLib.InformationTheory.extVandermondeCheck_mulVec_extNodalUnit`, `PaperLib.InformationTheory.ker_extVandermondeCheck_eq_span`, `PaperLib.InformationTheory.finrank_ker_extVandermondeCheck`, `PaperLib.InformationTheory.eq_smul_extNodalUnit_of_extVandermondeCheck_mulVec_eq_zero`, `PaperLib.InformationTheory.coord_ne_zero_of_extVandermondeCheck_mulVec_eq_zero`, `PaperLib.InformationTheory.euclideanDual_extGrsCode_of_extVandermondeCheck_ker`: `1`-dimensional Vandermonde check kernels with nowhere-vanishing coordinates and explicit Euclidean duality.
- `PaperLib.InformationTheory.exists_linearCode_isMDS_of_card_eq`, `PaperLib.InformationTheory.exists_linearCode_isMDS_of_isPrimePow`: existence of MDS linear codes of length `d ≤ q + 1` and minimum distance `1 ≤ ρ ≤ d` over every finite field of order `q` and every prime power `q`.
- `PaperLib.InformationTheory.isMDS_extReedSolomonCode_zmod_id`, `PaperLib.InformationTheory.isMDS_extReedSolomonCode_zmod_three`, `PaperLib.InformationTheory.finrank_extReedSolomonCode_zmod_three`, `PaperLib.InformationTheory.hammingMinDist_extReedSolomonCode_zmod_three`, `PaperLib.InformationTheory.injective_extGrsEvalLinearMap_zero_zero_two`, `PaperLib.InformationTheory.hammingMinDist_extReedSolomonCode_zero_zero_two`, `PaperLib.InformationTheory.not_isMDS_extReedSolomonCode_zero_zero_two`, `PaperLib.InformationTheory.not_injective_extGrsEvalLinearMap_zero_zero_three`, `PaperLib.InformationTheory.finrank_extReedSolomonCode_zero_zero_three_lt`: prime-field `[p + 1, k, p + 2 - k]_p` family, `[4, 2, 3]_3` extended RS evaluation over `ZMod 3`, and non-injective evaluation locus sharpness evaluations.

**Literature-linked results**

- *theorem, exact match* — Exact dimension, minimum distance, MDS optimality, puncturing and shortening identities back to GRS codes, 1-dimensional Vandermonde parity-check kernels and Euclidean duals of standard and extended GRS codes, and existence of MDS linear codes for every length ≤ q + 1 over every prime-power field. (18 declarations; MacWilliams & Sloane 1977; Huffman & Pless 2003; Roth 2006; Reed & Solomon 1960)

**Sources**: [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [Roth 2006](https://doi.org/10.1017/cbo9780511808968), *Introduction to Coding Theory*; [Reed & Solomon 1960](https://doi.org/10.1137/0108018), *Polynomial Codes Over Certain Finite Fields*; [Fang & Fu 2019](https://doi.org/10.1109/tit.2019.2916367), *New Constructions of MDS Euclidean Self-Dual Codes From GRS Codes and Extended GRS Codes*


### Galois Conjugation of Linear Codes and Descent of Homogeneous Linear Systems

`PaperLib.InformationTheory.ConstacyclicQMDS.GaloisDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ConstacyclicQMDS/GaloisDescent.lean) · 43 public theorems · 3 definitions · 573 lines

This module develops coordinatewise Galois conjugation of linear codes, the Hermitian–Euclidean dual correspondence for involutive field automorphisms, and Galois descent of homogeneous linear systems `A *ᵥ x = 0` over quadratic Galois extensions `(E, σ)`:

1. **Coordinatewise `σ`-conjugation (`TauCeti.wordMap`, `TauCeti.codeMap`)**: maps `C : LinearCode E ι` along `σ : E ≃+* E`, preserving `Module.finrank`, `hammingNorm`, `Set.hammingMinDist`, and `TauCeti.IsMDS`.
2. **Hermitian–Euclidean bridge (`TauCeti.galoisDual_eq_euclideanDual_codeMap`, `TauCeti.le_galoisDual_iff_codeMap_le_euclideanDual`)**: for involutive `σ : E ≃+* E`, identifies `σ.galoisDual C` with `Submodule.euclideanDual (codeMap σ C)` and `codeMap σ (Submodule.euclideanDual C)`, proves MDS preservation for proper nonzero codes, and derives `2 * Module.finrank E C ≤ Fintype.card ι` for `σ`-Hermitian self-orthogonal codes.
3. **Row equivalence and Galois descent of homogeneous kernels (`Matrix.IsRowEquivalent`, `Matrix.exists_ne_zero_mulVec_eq_zero_fixedField_of_ker_ne_bot`, `Matrix.exists_ne_zero_mulVec_eq_zero_fixedField_iff`, `Matrix.exists_ne_zero_mulVec_eq_zero_fixedField_iff_isRowEquivalent`)**: proves `A.IsRowEquivalent B ↔ LinearMap.ker A.mulVecLin = LinearMap.ker B.mulVecLin`, descends any nontrivial `σ`-stable right kernel to a nonzero vector over the fixed subfield `(σ : E →+* E).eqLocusField (RingHom.id E)`, and proves the three-way equivalence between fixed- field solvability, `σ`-stability of `ker A.mulVecLin`, and row equivalence `(A.map σ) ~_row A` whenever `Module.finrank E (LinearMap.ker A.mulVecLin) = 1`.

**Main declarations**

- `TauCeti.wordMap`, `TauCeti.codeMap`: coordinatewise `σ`-action on words and linear codes.
- `TauCeti.finrank_codeMap`, `TauCeti.hammingMinDist_codeMap`, `TauCeti.isMDS_codeMap_iff`: dimension, minimum Hamming distance, and MDS invariance under `codeMap`.
- `TauCeti.galoisDual_eq_euclideanDual_codeMap`, `TauCeti.galoisDual_eq_codeMap_euclideanDual`, `TauCeti.le_galoisDual_iff_codeMap_le_euclideanDual`, `TauCeti.isMDS_galoisDual_iff`, `TauCeti.two_mul_finrank_le_card_of_le_galoisDual`: Hermitian–Euclidean duality bridge, MDS duality, and the `2 k ≤ n` dimension bound.
- `Matrix.IsRowEquivalent`, `Matrix.isRowEquivalent_iff_ker_mulVecLin_eq`, `Matrix.exists_ne_zero_mulVec_eq_zero_fixedField_of_ker_ne_bot`, `Matrix.exists_ne_zero_mulVec_eq_zero_fixedField_iff`, `Matrix.exists_ne_zero_mulVec_eq_zero_fixedField_iff_isRowEquivalent`: row equivalence and Galois descent of homogeneous linear systems.

**Sources**: [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Ketkar, Klappenecker, Kumar & Sarvepalli 2006](https://doi.org/10.1109/tit.2006.883612), *Nonbinary Stabilizer Codes Over Finite Fields*


### Hermitian Self-Orthogonality Criteria and Obstructions for GRS and Extended GRS Codes

`PaperLib.InformationTheory.ConstacyclicQMDS.HermitianGRS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ConstacyclicQMDS/HermitianGRS.lean) · 21 public theorems · 3 definitions · 739 lines

This module establishes general criteria, constructions, and obstructions for Hermitian self-orthogonality of standard and projectively extended Generalized Reed–Solomon codes over a quadratic finite-field extension `(E, σ)` (`FiniteField.IsQuadraticInvolution`), proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Norm-lift criteria and Frobenius degree bounds** (`PaperLib.InformationTheory.grsCode_le_galoisDual_of_deg_le`, `PaperLib.InformationTheory.extGrsCode_le_galoisDual_of_deg_eq`): sufficient conditions reducing Hermitian self-orthogonality of `grsCode α v k` and `extGrsCode α v k` to fixed-subfield kernel vectors of `vandermondeCheck α` and `extVandermondeCheck α`.
2. **Root-of-`X^n - X` exponent-set criterion and affine-coset row equivalence** (`PaperLib.InformationTheory.codeMap_grsCode_le_of_pow_eq_self`, `PaperLib.InformationTheory.isRowEquivalent_vandermondeCheck_add_const`).
3. **Rootless polynomial-multiplier construction at length `q^2 + 1` and base-`q` Vandermonde obstruction at length `q^2`** (`PaperLib.InformationTheory.extGrsCode_polyMultiplier_le_galoisDual`, `PaperLib.InformationTheory.exists_extGrsCode_le_galoisDual_card_add_one`, `PaperLib.InformationTheory.not_grsCode_le_galoisDual_of_card_eq_sq`).

**Main definitions**

- `PaperLib.InformationTheory.unitsMap`: coordinatewise conjugation of `v : ι → Rˣ` under `σ`.
- `PaperLib.InformationTheory.frobeniusLiftPoly`: twisted Frobenius polynomial lift `∑ s ∈ range m, C (σ (R.coeff s)) * X ^ (q * s)`.
- `PaperLib.InformationTheory.polyExtMultiplier`: extended column multiplier family evaluating a rootless polynomial `P : E[X]` at `Option.some a` and `1` at `Option.none`.

**Main results**

- `PaperLib.InformationTheory.exists_units_mul_map_eq_of_fixedField`
- `PaperLib.InformationTheory.grsCode_le_galoisDual_of_vandermondeCheck`, `PaperLib.InformationTheory.grsCode_le_galoisDual_of_deg_le`
- `PaperLib.InformationTheory.extGrsCode_le_galoisDual_of_extVandermondeCheck`, `PaperLib.InformationTheory.extGrsCode_le_galoisDual_of_deg_eq`
- `PaperLib.InformationTheory.codeMap_grsCode_le_of_pow_eq_self`
- `PaperLib.InformationTheory.isRowEquivalent_vandermondeCheck_add_const`
- `PaperLib.InformationTheory.extGrsCode_polyMultiplier_le_galoisDual`, `PaperLib.InformationTheory.exists_extGrsCode_le_galoisDual_card_add_one`
- `PaperLib.InformationTheory.not_grsCode_le_galoisDual_of_card_eq_sq`

**Literature-linked results**

- *theorem, close match* — Proves Vandermonde-kernel criteria for Hermitian self-orthogonality of GRS and extended GRS codes, constructs Hermitian self-orthogonal extended GRS codes of length q^2 + 1, and proves the length-q^2 obstruction for unextended GRS codes. (6 declarations; Ketkar, Klappenecker, Kumar & Sarvepalli 2006; Rains 1999; Fang & Fu 2019)

**Sources**: [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Ketkar, Klappenecker, Kumar & Sarvepalli 2006](https://doi.org/10.1109/tit.2006.883612), *Nonbinary Stabilizer Codes Over Finite Fields*; [Fang & Fu 2019](https://doi.org/10.1109/tit.2019.2916367), *New Constructions of MDS Euclidean Self-Dual Codes From GRS Codes and Extended GRS Codes*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Rains 1999](https://doi.org/10.1109/18.782103), *Nonbinary quantum codes*


### Multi-Qudit Hilbert Spaces and Knill–Laflamme Error Detection/Correction

`PaperLib.InformationTheory.ConstacyclicQMDS.QuantumCode` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ConstacyclicQMDS/QuantumCode.lean) · 33 public theorems · 13 definitions · 661 lines

This module develops the Hilbert-space foundations of `q`-ary quantum error-correcting codes on finite coordinate sets:

1. **Multi-qudit Hilbert spaces and local operators** (`QuantumInformation.QuditSpace`, `QuantumInformation.quditKet`, `QuantumInformation.opMat`, `QuantumInformation.matOp`, `QuantumInformation.IsSupportedOn`): the finite-dimensional complex Hilbert space `EuclideanSpace ℂ (ι → Q)` with computational basis `|x⟩` and local operator support predicates.
2. **Knill–Laflamme error detection and error correction** (`QuantumInformation.DetectsQuantumErrors`, `QuantumInformation.CorrectsQuantumErrors`, `QuantumInformation.IsQuantumCode`, `QuantumInformation.IsQuantumCodeQary`, `QuantumInformation.IsQuantumMDS`, `QuantumInformation.detectsQuantumErrors_two_mul_iff_correctsQuantumErrors`): equivalence of detecting `2 e` quantum errors and correcting `e` quantum errors.

**Main declarations**

- `QuantumInformation.QuditSpace`, `QuantumInformation.quditKet`
- `QuantumInformation.IsSupportedOn`
- `QuantumInformation.DetectsQuantumErrors`, `QuantumInformation.CorrectsQuantumErrors`
- `QuantumInformation.IsQuantumCode`, `QuantumInformation.IsQuantumCodeQary`, `QuantumInformation.IsQuantumMDS`
- `QuantumInformation.detectsQuantumErrors_two_mul_iff_correctsQuantumErrors`

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information. 10th Anniversary Edition*; [Rains 1999](https://doi.org/10.1109/18.782103), *Nonbinary quantum codes*; [Ketkar, Klappenecker, Kumar & Sarvepalli 2006](https://doi.org/10.1109/tit.2006.883612), *Nonbinary Stabilizer Codes Over Finite Fields*; [Ashikhmin & Knill 2001](https://doi.org/10.1109/18.959288), *Nonbinary quantum stabilizer codes*


### Hilbert-Space Quantum Singleton Bound

`PaperLib.InformationTheory.ConstacyclicQMDS.QuantumSingletonBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ConstacyclicQMDS/QuantumSingletonBound.lean) · 24 public theorems · 10 definitions · 981 lines

This module proves the standard Lean axioms Hilbert-space Quantum Singleton Bound on `QuditSpace Q ι` via discrete Weyl operator Parseval identities and Shor–Laflamme / Rains weight enumerators:

1. **Discrete Weyl Parseval identities** (`QuantumInformation.singleWeyl`, `QuantumInformation.tensorWeyl_parseval`, `QuantumInformation.first_subset_parseval`, `QuantumInformation.second_subset_parseval`): exact Fourier–Weyl orthogonality relating partial trace purities to support-filtered operator traces.
2. **Quantum Singleton Bound** (`QuantumInformation.quantum_singleton_bound_le`, `QuantumInformation.quantum_singleton_bound_eq_one_of_lt`, `QuantumInformation.quantum_singleton_bound_qary`): `K ≤ q ^ (n - 2(d - 1))` when `2(d - 1) ≤ n`, `K = 1` when `n < 2(d - 1)`, and `k + 2 d ≤ n + 2` for every `[[n, k, d]]_q` quantum code (`q ≥ 2`).

**Main declarations**

- `QuantumInformation.singleWeyl`, `QuantumInformation.tensorWeyl_parseval`
- `QuantumInformation.rawWeightA`, `QuantumInformation.rawWeightB`
- `QuantumInformation.quantum_singleton_bound_le`, `QuantumInformation.quantum_singleton_bound_eq_one_of_lt`, `QuantumInformation.quantum_singleton_bound_qary`

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information. 10th Anniversary Edition*; [Rains 1999](https://doi.org/10.1109/18.782103), *Nonbinary quantum codes*; [Grassl, Beth & Pellizzari 1997](https://doi.org/10.1103/physreva.56.33), *Codes for the quantum erasure channel*


### Finite-Field Heisenberg–Weyl Operator Algebra on Qudit Spaces

`PaperLib.InformationTheory.ConstacyclicQMDS.WeylOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ConstacyclicQMDS/WeylOperator.lean) · 22 public theorems · 4 definitions · 484 lines

This module develops the unitary `n`-qudit Heisenberg–Weyl operator algebra over a finite field `F` on `QuditSpace F ι = EuclideanSpace ℂ (ι → F)`:

1. **Unitary Weyl operators and symplectic commutation** (`QuantumInformation.weylOp`, `QuantumInformation.weylOp_mul`, `QuantumInformation.adjoint_weylOp`, `QuantumInformation.weylOp_conj`, `QuantumInformation.commute_weylOp_of_symplecticForm_eq_zero`).
2. **Trace orthogonality and local operator synthesis** (`QuantumInformation.sum_diag_opMat_weylOp`, `QuantumInformation.isSupportedOn_weylOp`, `QuantumInformation.localKetBra_eq_sum_weylOp`): `Tr(W(w)) = 0` for `w ≠ 0`, support of `W(w)` on `symplecticSupp w`, and explicit expansion of every local basis operator `localKetBra T u v` in terms of `weylOp` supported on `T`.

**Main declarations**

- `QuantumInformation.weylOp`, `QuantumInformation.weylOp_apply_ofLp`
- `QuantumInformation.weylOp_mul`, `QuantumInformation.adjoint_weylOp`
- `QuantumInformation.weylOp_conj`, `QuantumInformation.commute_weylOp_of_symplecticForm_eq_zero`
- `QuantumInformation.sum_diag_opMat_weylOp`, `QuantumInformation.isSupportedOn_weylOp`
- `QuantumInformation.extZeroOn`, `QuantumInformation.localKetBra_eq_sum_weylOp`

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information. 10th Anniversary Edition*; [Ashikhmin & Knill 2001](https://doi.org/10.1109/18.959288), *Nonbinary quantum stabilizer codes*; [Ketkar, Klappenecker, Kumar & Sarvepalli 2006](https://doi.org/10.1109/tit.2006.883612), *Nonbinary Stabilizer Codes Over Finite Fields*; [Gottesman 1997](https://openalex.org/W1839785972), *Stabilizer Codes and Quantum Error Correction*


