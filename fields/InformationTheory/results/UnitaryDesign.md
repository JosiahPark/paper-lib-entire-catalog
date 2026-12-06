# Unitary Design

Area `PaperLib.InformationTheory.UnitaryDesign` of DeepMind's PaperLib: 22 modules, 678 public theorems, 163 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ClassicalShadow` | 29 | Empirical Classical-Shadow Channels and Unitary 2- and 3-Design Moment Bounds |
| `CliffordGroup` | 55 | Multi-Qubit Clifford, Local Clifford, and CNOT-Dihedral Groups |
| `CliffordThreeDesign` | 14 | Multi-Qubit Clifford 3-Design Theorem (Webb--Zhu) |
| `CliffordTwirl` | 77 | Multi-Qubit Clifford, Local Clifford, and CNOT-Dihedral Channel Twirls |
| `DesignMonotonicity` | 7 | Unitary Design Monotonicity, Weyl Unitarian Trick, and High-Dimension Frame Potentials |
| `FramePotential` | 24 | Unitary Frame Potentials and Superoperator Design Characterization |
| `FubiniStudyMoment` | 52 | Fubini–Study Probability Measure, Projective Moment Operators, Welch Bound, and Matrix Reshuffling |
| `GateFidelity` | 8 | Average Gate Fidelity, Process Fidelity, and the Horodecki–Nielsen Formulas |
| `HaarSecondMoment` | 13 | Haar Second-Moment Orthogonality and Unitary 1-Design Expectations |
| `HaarSphereMoment` | 51 | Replica Permutations, Symmetric Subspace Projectors, and Complex Unit-Sphere Haar Moments |
| `HaarTwirl` | 47 | Haar Probability Twirling, Unitary Designs, and the Roy--Scott Cardinality Bound |
| `OverlapAnticoncentration` | 20 | Overlap Moments and Paley–Zygmund Anticoncentration for Unitary 2-Designs |
| `QubitFramePotential` | 5 | Qubit Haar Frame Potentials and Catalan Numbers via Schur--Weyl Duality |
| `QuditPauli` | 59 | Single-Qudit and Multi-Qudit Pauli Operators, Pauli Groups, and Minimal Unitary 1-Designs |
| `SecondMoment` | 40 | Unitary 2-Designs and Schur–Weyl Second-Moment Haar Twirling |
| `SecondMomentExt` | 13 | Second-Moment Haar Twirling, Weingarten Calculus, and Trace Moments |
| `ShadowSecondMoment` | 3 | Classical Shadow Second-Moment Formula and Sharp Bound |
| `SingleQubitClifford` | 26 | Projective Single-Qubit Clifford 3-Design and Pauli 1-Design Sharpness |
| `SubsystemHaarTwirl` | 39 | Subsystem Haar Twirling on Product Spaces and Finite Quantum Spin Configurations |
| `ThreeDesignTwirl` | 16 | Unitary Design-Order Monotonicity and Second- and Third-Order Haar Column Moments |
| `Weingarten` | 41 | Unitary Gram Matrix, Weingarten Calculus, and `k`-Fold Haar Twirling |
| `WeylHeisenberg` | 39 | Finite-Field Trace Duality and Prime-Dimension Weyl–Heisenberg Operators |

### Empirical Classical-Shadow Channels and Unitary 2- and 3-Design Moment Bounds

`PaperLib.InformationTheory.UnitaryDesign.ClassicalShadow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/UnitaryDesign/ClassicalShadow.lean) · 29 public theorems · 3 definitions · 823 lines

Empirical classical-shadow measurement channels over finite ensembles in `Matrix d d ℂ`, their exact depolarizing formula `(|d| + 1)⁻¹ • (O + O.trace • 1)` and linear inversion `twoDesignShadowInverse` over unitary `2`-designs, and the empirical shadow third-moment contraction and Hermitian bounds over unitary `3`-designs, proved under standard Lean axioms.

**Main declarations**

- `Matrix.empiricalShadowChannel`: empirical classical-shadow channel over `S`, with linearity, `⋆`-equivariance, trace symmetry, positivity, unitality, and trace preservation.
- `Matrix.empiricalShadowChannel_eq_of_isUnitaryDesign_two`, `Matrix.twoDesignShadowInverse`, `Matrix.empiricalShadowChannel_twoDesignShadowInverse`, `Matrix.twoDesignShadowInverse_empiricalShadowChannel`: `2`-design depolarizing identity and two-sided linear inversion.
- `Matrix.empiricalShadowThirdMoment`, `Matrix.empiricalShadowThirdMoment_eq_of_isUnitaryDesign_three`, `Matrix.empiricalShadowThirdMoment_twoDesignShadowInverse_eq`, `Matrix.empiricalShadowThirdMoment_twoDesignShadowInverse_le_three_trace_sq`, `Matrix.empiricalShadowThirdMoment_twoDesignShadowInverse_le_of_trace_eq_zero`: exact `3`-design third-moment trace contraction and universal / traceless Hermitian shadow bounds.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Huang, Kueng & Preskill 2020](https://doi.org/10.1038/s41567-020-0932-7), *Predicting many properties of a quantum system from very few measurements*


### Multi-Qubit Clifford, Local Clifford, and CNOT-Dihedral Groups

`PaperLib.InformationTheory.UnitaryDesign.CliffordGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/UnitaryDesign/CliffordGroup.lean) · 55 public theorems · 15 definitions · 1,149 lines

Canonical multi-qubit Clifford gate generators (Hadamard, phase, Pauli-$X$, and CNOT), the finite multi-qubit Clifford group `Matrix.cliffordGroup`, the local Clifford subgroup `Matrix.localCliffordGroup`, and the CNOT-dihedral subgroup `Matrix.cnotDihedralGroup` inside `Matrix.unitaryGroup (ι → ZMod 2) ℂ`, together with their Pauli conjugation laws, finiteness, and Hermitian Pauli-basis expansion.

**Main declarations**

- `Matrix.hadamardMat`, `Matrix.phaseMat`, `Matrix.hadamardGate`, `Matrix.phaseGate`, `Matrix.pauliXGate`, `Matrix.cnotGate`: elementary Clifford unitary generators.
- `Matrix.cliffordGroup`, `Matrix.localCliffordGroup`, `Matrix.cnotDihedralGroup`: finite subgroups of `Matrix.unitaryGroup (ι → ZMod 2) ℂ` and their finite matrix ensembles `Matrix.cliffordFinset`, `Matrix.localCliffordFinset`, `Matrix.cnotDihedralFinset`.
- `Matrix.cliffordGroup_conj_pauliHermOp`: Clifford conjugation of Hermitian Pauli strings.
- `Matrix.cliffordGroup_finite`, `Matrix.localCliffordGroup_finite`, `Matrix.cnotDihedralGroup_finite`: finiteness of all three unitary subgroups.
- `Matrix.matrix_eq_sum_pauliHermOp`: orthonormal expansion in the Hermitian Pauli basis.

**Sources**: [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Van den Nest, Dehaene & De Moor 2004](https://doi.org/10.1103/physreva.69.022316), *Graphical description of the action of local Clifford transformations on graph states*; [Webb 2016](https://doi.org/10.26421/qic16.15-16-8), *The Clifford group forms a unitary 3-design*; [Zhu 2017](https://doi.org/10.1103/physreva.96.062336), *Multiqubit Clifford groups are unitary 3-designs*


### Multi-Qubit Clifford 3-Design Theorem (Webb--Zhu)

`PaperLib.InformationTheory.UnitaryDesign.CliffordThreeDesign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/UnitaryDesign/CliffordThreeDesign.lean) · 14 public theorems · 9 definitions · 1,274 lines

Tensor-factor permutation operators `Matrix.tensorPermMatrix`, unitary Schur--Weyl commutant reduction on `k`-fold tensor powers, and the Webb--Zhu theorem that the multi-qubit Clifford group `Matrix.cliffordFinset` forms a unitary `3`-design.

**Main declarations**

- `Matrix.tensorPermMatrix`, `Matrix.tensorPermMatrix_def`, `Matrix.tensorPermMatrix_apply`, `Matrix.tensorPermMatrix_one`, `Matrix.tensorPermMatrix_mul`, `Matrix.tensorPermMatrix_conjTranspose`, `Matrix.piKronecker_mul_tensorPermMatrix`, `Matrix.unitary_piKronecker_conj_tensorPermMatrix`, `Matrix.haarTensorTwirl_tensorPermMatrix`, `Matrix.haarTensorTwirl_eq_self_of_mem_span_tensorPermMatrix`, `Matrix.haarTensorTwirl_empiricalTensorTwirl_of_unitary`, `Matrix.isUnitaryDesign_of_empiricalTensorTwirl_mem_span`, `Matrix.haarTensorTwirl_three_mem_span_tensorPermMatrix`: tensor permutation representation and unitary Schur--Weyl commutant reduction.
- `Matrix.commutant_clifford_three_le_span_tensorPermMatrix`, `Matrix.isUnitaryDesign_three_cliffordFinset`: the Webb--Zhu theorem proving that `Matrix.cliffordFinset ι` is a unitary `3`-design.

**Sources**: [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Webb 2016](https://doi.org/10.26421/qic16.15-16-8), *The Clifford group forms a unitary 3-design*; [Zhu 2017](https://doi.org/10.1103/physreva.96.062336), *Multiqubit Clifford groups are unitary 3-designs*


### Multi-Qubit Clifford, Local Clifford, and CNOT-Dihedral Channel Twirls

`PaperLib.InformationTheory.UnitaryDesign.CliffordTwirl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/UnitaryDesign/CliffordTwirl.lean) · 77 public theorems · 10 definitions · 1,476 lines

Superoperator trace `Matrix.superopTrace`, finite-ensemble channel twirling `Matrix.channelTwirl`, canonical superoperator projectors (`Matrix.trivProj`, `Matrix.adjProj`, `Matrix.computationalDephasing`, `Matrix.pauliZProj`, `Matrix.cnotDihedralOrtProj`, `Matrix.localCliffordProj`), and exact channel-twirl formulas for `Matrix.cliffordFinset`, `Matrix.cnotDihedralFinset`, and `Matrix.localCliffordFinset`.

**Main declarations**

- `Matrix.superopTrace`, `Matrix.channelTwirl`: superoperator trace, finite-ensemble channel twirling, quantum-channel preservation, and subgroup conjugation invariance.
- `Matrix.trivProj`, `Matrix.adjProj`, `Matrix.computationalDephasing`, `Matrix.pauliZProj`, `Matrix.cnotDihedralOrtProj`, `Matrix.localCliffordProj`: canonical superoperator projectors, projector algebra, Pauli-basis action, Hilbert–Schmidt self-adjointness, and exact traces.
- `Matrix.channelTwirl_cliffordFinset`, `Matrix.channelTwirl_cnotDihedralFinset`, `Matrix.channelTwirl_localCliffordFinset`, `Matrix.channelTwirl_cliffordFinset_computationalDephasing`: exact channel-twirl formulas.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Dankert, Cleve, Emerson & Livine 2009](https://doi.org/10.1103/physreva.80.012304), *Exact and approximate unitary 2-designs and their application to fidelity estimation*; [Van den Nest, Dehaene & De Moor 2004](https://doi.org/10.1103/physreva.69.022316), *Graphical description of the action of local Clifford transformations on graph states*; [Scott 2008](https://doi.org/10.1088/1751-8113/41/5/055308), *Optimizing quantum process tomography with unitary 2-designs*


### Unitary Design Monotonicity, Weyl Unitarian Trick, and High-Dimension Frame Potentials

`PaperLib.InformationTheory.UnitaryDesign.DesignMonotonicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/UnitaryDesign/DesignMonotonicity.lean) · 7 public theorems · 0 definitions · 453 lines

Downward monotonicity of unitary `k`-designs (`IsUnitaryDesign.of_le`), the Weyl unitarian trick on `k`-fold tensor powers (`commute_piKronecker_unitaryGroup_iff_commute_all`), the Schur--Weyl identification of the unitary tensor commutant dimension (`finrank_unitaryTensorCommutant_eq`), and the exact evaluation `haarFramePotential k d = k !` whenever `k ≤ Fintype.card d` (with explicit corollaries for `k = 1, 2, 3`).

**Main declarations**

- `Matrix.IsUnitaryDesign.of_le`: downward monotonicity in the design order `t ≤ k`.
- `Matrix.commute_piKronecker_unitaryGroup_iff_commute_all`: Weyl unitarian trick characterizing commutation with `U^{⊗ k}` for all unitary `U` by commutation with `A^{⊗ k}` for all `A`.
- `Matrix.finrank_unitaryTensorCommutant_eq`: equality of `ℂ`-dimensions between the unitary tensor commutant and the symmetric-group tensor action range.
- `Matrix.haarFramePotential_eq_factorial`, `Matrix.haarFramePotential_one`, `Matrix.haarFramePotential_two`, `Matrix.haarFramePotential_three`: exact evaluation of `haarFramePotential k d` as `k !` when `k ≤ Fintype.card d` and small-order specializations.

**Sources**: [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Gross, Audenaert & Eisert 2007](https://doi.org/10.1063/1.2716992), *Evenly distributed unitaries: on the structure of unitary designs*; [Roy & Scott 2009](https://doi.org/10.1007/s10623-009-9290-2), *Unitary designs and codes*


### Unitary Frame Potentials and Superoperator Design Characterization

`PaperLib.InformationTheory.UnitaryDesign.FramePotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/UnitaryDesign/FramePotential.lean) · 24 public theorems · 7 definitions · 624 lines

Unitary `k`-th frame potentials for finite matrix ensembles and the normalized Haar probability measure on `Matrix.unitaryGroup d ℂ`, together with the Hilbert--Schmidt superoperator decomposition showing `haarFramePotential k d ≤ unitaryFramePotential k S` with equality if and only if `S` is a unitary `k`-design (Gross--Audenaert--Eisert, Roy--Scott, Zhu).

**Main declarations**

- `Matrix.unitaryFramePotential`, `Matrix.unitaryFramePotential_subgroup`, `Matrix.haarFramePotential`: `k`-th frame potentials for finite ensembles, finite unitary subgroups, and Haar measure.
- `Matrix.conjOp`, `Matrix.empiricalTensorTwirlLM`, `Matrix.haarTensorTwirlLM`, `Matrix.unitaryTensorCommutant`: `k`-fold superoperators and the unitary commutant subalgebra.
- `Matrix.haarFramePotential_eq_finrank_commutant`, `Matrix.unitaryFramePotential_sub_haarFramePotential`, `Matrix.haarFramePotential_le_unitaryFramePotential`, `Matrix.unitaryFramePotential_eq_haarFramePotential_iff_isUnitaryDesign`: frame-potential identity, sharp lower bound, and exact unitary `k`-design characterization.

**Sources**: [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*; [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Gross, Audenaert & Eisert 2007](https://doi.org/10.1063/1.2716992), *Evenly distributed unitaries: on the structure of unitary designs*; [Roy & Scott 2009](https://doi.org/10.1007/s10623-009-9290-2), *Unitary designs and codes*; [Scott 2008](https://doi.org/10.1088/1751-8113/41/5/055308), *Optimizing quantum process tomography with unitary 2-designs*


### Fubini–Study Probability Measure, Projective Moment Operators, Welch Bound, and Matrix Reshuffling

`PaperLib.InformationTheory.UnitaryDesign.FubiniStudyMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/UnitaryDesign/FubiniStudyMoment.lean) · 52 public theorems · 11 definitions · 1,325 lines

Canonical Fubini–Study measure and projective `t`-moment operators on `TauCeti.ComplexProjectiveSpace n`, Schur–Weyl formula for the Haar average over pure states `fubiniStudyMomentOperator`, finite-ensemble frame potentials and the Welch bound, operator-norm control via the Welch gap, and the bipartite matrix reshuffling involution `Matrix.reshuffle`, all proved under standard Lean axioms.

**Main declarations**

- `Matrix.pureDensityMatrix`, `Matrix.isDensityMatrix_pureDensityMatrix`, `Matrix.pureDensityMatrix_smul`, `Matrix.projOverlap`: rank-one pure-state density matrix `|ψ⟩⟨ψ|` and projective overlap modulus `|⟨φ|ψ⟩|`.
- `Matrix.fubiniStudyMeasure`, `Matrix.isProbabilityMeasure_fubiniStudyMeasure`: unitarily invariant Fubini–Study probability measure on `TauCeti.ComplexProjectiveSpace n`, realized as the pushforward of normalized Haar probability on `U(n + 1)`.
- `Matrix.momentOperator`, `Matrix.weightedMomentOperator`, `Matrix.discreteMomentOperator`: general, discrete weighted, and uniform `t`-copy projective moment operators.
- `Matrix.eq_smul_symProjector_of_commute_unitaryGroup`, `Matrix.haarTensorTwirl_of_symProjector_support`, `Matrix.fubiniStudyMomentOperator_eq`: Schur–Weyl identity identifying `momentOperator t (fubiniStudyMeasure n)` with `((n + t).choose t : ℂ)⁻¹ • symProjector ℂ (Fin (n + 1)) t`.
- `Matrix.framePotential`, `Matrix.uniformFramePotential`, `Matrix.welchBound_le_framePotential`, `Matrix.welchSqGap`, `Matrix.l2_opNorm_sq_le_of_symProjector_mul_trace_zero`, `Matrix.l2_opNorm_momentOperator_sub_le_welchSqGap`, `Matrix.schattenNorm_momentOperator_sub_le_welchBound`: frame potential representation of `‖T_{ν,t}‖₂²`, Hilbert–Schmidt decomposition against the uniform projective average, the Welch inequality, and `L²`/Schatten-`∞` Welch-gap bounds.
- `Matrix.reshuffle`, `Matrix.reshuffle_reshuffle`, `Matrix.reshuffle_kronecker`, `Matrix.schattenNorm_two_reshuffle`: bipartite matrix reshuffling involution preserving Hilbert–Schmidt norm.

**Sources**: [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Welch 1974](https://doi.org/10.1109/tit.1974.1055219), *Lower bounds on the maximum cross correlation of signals (Corresp.)*; [Scott 2008](https://doi.org/10.1088/1751-8113/41/5/055308), *Optimizing quantum process tomography with unitary 2-designs*


### Average Gate Fidelity, Process Fidelity, and the Horodecki–Nielsen Formulas

`PaperLib.InformationTheory.UnitaryDesign.GateFidelity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/UnitaryDesign/GateFidelity.lean) · 8 public theorems · 2 definitions · 653 lines

Haar-averaged pure-state gate fidelity (`Matrix.averageGateFidelity`), entanglement/process fidelity (`Matrix.processFidelity`), base-state independence and unitary conjugation invariance, the Horodecki identity (`Matrix.averageGateFidelity_eq_processFidelity`, `Matrix.IsTracePreservingMap.horodecki_averageGateFidelity`), and the Nielsen--Magesan--Johnston--Kribs Kraus formulas (`Matrix.processFidelity_krausChannel`, `Matrix.averageGateFidelity_krausChannel`).

**Main declarations**

- `Matrix.averageGateFidelity`, `Matrix.averageGateFidelity_def`: average gate fidelity of a `ℂ`-linear superoperator relative to a target unitary.
- `Matrix.processFidelity`, `Matrix.processFidelity_def`: process (entanglement) fidelity via the maximally entangled state.
- `Matrix.averageGateFidelity_eq_processFidelity`, `Matrix.IsTracePreservingMap.horodecki_averageGateFidelity`: exact Horodecki relation linking average gate fidelity and process fidelity.
- `Matrix.averageGateFidelity_eq_integral`, `Matrix.averageGateFidelity_unitary_conj`: pure-state independence and unitary conjugation invariance of average gate fidelity.
- `Matrix.processFidelity_krausChannel`, `Matrix.averageGateFidelity_krausChannel`: exact Kraus operator formulas for process fidelity and average gate fidelity.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Horodecki, Horodecki & Horodecki 1998](https://doi.org/10.48550/arxiv.quant-ph/9807091), *General teleportation channel, singlet fraction and quasi-distillation*; [Nielsen 2002](https://doi.org/10.1016/s0375-9601(02)01272-0), *A simple formula for the average gate fidelity of a quantum dynamical operation*


### Haar Second-Moment Orthogonality and Unitary 1-Design Expectations

`PaperLib.InformationTheory.UnitaryDesign.HaarSecondMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/UnitaryDesign/HaarSecondMoment.lean) · 13 public theorems · 3 definitions · 366 lines

Exact second-moment entry-orthogonality, transition-probability, and coordinate-free trace and inner-product expectation identities for normalized Haar probability measure `TauCeti.haarProb (Matrix.unitaryGroup d ℂ)`, together with finite unitary `1`-design discrete counterparts and two-level qubit witnesses.

**Main declarations**

- `Matrix.integral_haarProb_unitaryGroup_entry_mul_conj`: exact entrywise second-moment orthogonality `∫ U, U i j * star (U k l) ∂haarProb = δ_{i, k} δ_{j, l} |d|⁻¹`.
- `Matrix.integral_haarProb_unitaryGroup_normSq`: uniform Haar entry transition probability `∫ U, ‖U i j‖ ^ 2 ∂haarProb = |d|⁻¹`.
- `Matrix.integral_haarProb_unitaryGroup_trace_mul_conj`: coordinate-free trace second moment `∫ U, (A * U * B * Uᴴ).trace ∂haarProb = |d|⁻¹ * A.trace * B.trace`.
- `Matrix.integral_haarProb_unitaryGroup_inner_mul_inner`, `Matrix.integral_haarProb_unitaryGroup_normSq_inner`: coordinate-free inner-product second moment `∫ U, ⟪x, U y⟫_ℂ * ⟪U z, w⟫_ℂ ∂haarProb = |d|⁻¹ * ⟪x, w⟫_ℂ * ⟪z, y⟫_ℂ` and unit-vector overlap variance `|d|⁻¹`.
- `Matrix.IsUnitaryOneDesign.empirical_entry_mul_conj`, `Matrix.IsUnitaryOneDesign.empirical_normSq_eq`, `Matrix.IsUnitaryOneDesign.empirical_trace_mul_conj`, `Matrix.IsUnitaryOneDesign.empirical_inner_mul_inner`, `Matrix.IsUnitaryOneDesign.empirical_normSq_inner`: discrete second-moment identities for finite unitary `1`-designs.
- `Matrix.integral_haarProb_unitaryGroup_normSq_fin_two`, `Matrix.empirical_normSq_pauliFour`, `Matrix.singleton_one_fin_two_empirical_normSq_ne`: qubit (`Fin 2`) Haar and Pauli `1`-design transition probability `1 / 2` (reusing `Matrix.pauliFour` from `PaperLib.InformationTheory.UnitaryDesign.SingleQubitClifford`) versus failure on the trivial singleton `{1}`.

**Sources**: [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Collins & Śniady 2006](https://doi.org/10.1007/s00220-006-1554-3), *Integration with respect to the Haar measure on unitary, orthogonal and symplectic group*; [Gross, Audenaert & Eisert 2007](https://doi.org/10.1063/1.2716992), *Evenly distributed unitaries: on the structure of unitary designs*


### Replica Permutations, Symmetric Subspace Projectors, and Complex Unit-Sphere Haar Moments

`PaperLib.InformationTheory.UnitaryDesign.HaarSphereMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/UnitaryDesign/HaarSphereMoment.lean) · 51 public theorems · 4 definitions · 921 lines

Combinatorial and analytic theory of the `k`-fold tensor-power symmetric subspace on `Fin k → d` and exact `k`-th moments of `TauCeti.Probability.uniformSphereMeasure (EuclideanSpace ℂ d)`.

**Main declarations**

- `Matrix.replicaPerm`, `Matrix.symSubspaceDim`, `Matrix.symSubspaceProj`, `Matrix.haarStateMoment`: replica permutation unitaries, symmetric-subspace dimension `Nat.choose (D + k - 1) k`, orthogonal symmetric projector, and normalized Haar pure-state `k`-th moment operator, with Kronecker intertwining and `ℓ²` operator-norm identities.
- `Matrix.trace_replicaPerm_mul_piKronecker_const`, `Matrix.trace_replicaPerm_mul_piKronecker_const_nonneg_of_posSemidef`, `Matrix.trace_replicaPerm_eq_card_pow_orbitCount`, `Matrix.card_perm_orbitCount_eq_stirlingFirst`, `Matrix.sum_perm_pow_orbitCount`, `Matrix.sum_perm_real_pow_orbitCount`, `Matrix.trace_symSubspaceProj`, `Matrix.trace_haarStateMoment`, `Matrix.card_perm_cayleyDist_le`: cycle-contraction traces, Stirling rising-factorial identities, and Cayley-distance bounds.
- `Matrix.integral_uniformSphereMeasure_tensorPower_pureState`, `Matrix.map_unitaryGroup_apply_eq_uniformSphereMeasure`, `Matrix.integral_unitaryGroup_apply_eq_uniformSphereMeasure`, `Matrix.haarStateMoment_fin_two_witness`: exact complex unit-sphere Haar `k`-th moment theorem, unitary-group orbit pushforward, and concrete `Fin 2` witness.

**Sources**: [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*; [Harrow 2013](https://doi.org/10.48550/arxiv.1308.6595), *The church of the symmetric subspace*


### Haar Probability Twirling, Unitary Designs, and the Roy--Scott Cardinality Bound

`PaperLib.InformationTheory.UnitaryDesign.HaarTwirl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/UnitaryDesign/HaarTwirl.lean) · 47 public theorems · 10 definitions · 809 lines

Normalized Haar probability twirling on finite-dimensional complex unitary groups `Matrix.unitaryGroup d ℂ`, finite empirical twirling channels, unitary `k`-designs and `1`-designs, Schur's unitary commutant characterization, first-moment Haar depolarization, and the Roy--Scott operator-frame expansion and sharp cardinality bound `|d| ^ 2 ≤ |S|`.

**Main declarations**

- `Matrix.haarTwirl`, `Matrix.haarTensorTwirl`: first-order and `k`-fold Bochner twirling against `TauCeti.haarProb (Matrix.unitaryGroup d ℂ)`.
- `Matrix.empiricalTwirl`, `Matrix.empiricalTensorTwirl`: uniform empirical first-order and `k`-fold twirling over a finite matrix ensemble `S : Finset (Matrix d d ℂ)`.
- `Matrix.IsUnitaryDesign`, `Matrix.IsUnitaryOneDesign`, `Matrix.isUnitaryDesign_one_iff`: finite unitary `k`-designs and direct `1`-designs, together with their `k = 1` equivalence.
- `Matrix.commute_forall_unitaryGroup_iff`, `Matrix.haarTwirl_eq_trace_smul_one`, `Matrix.isUnitaryOneDesign_iff_depolarizing`: Schur's unitary commutant lemma, exact first-moment depolarization `(O.trace / |d|) • 1`, and algebraic `1`-design characterization.
- `Matrix.empiricalTwirl_entry_of_depolarizing`, `Matrix.eq_sum_trace_conjTranspose_mul_smul_of_depolarizing`, `Matrix.span_eq_top_of_depolarizing`, `Matrix.eq_sum_trace_conjTranspose_mul_smul_of_isUnitaryOneDesign`, `Matrix.span_eq_top_of_isUnitaryOneDesign`, `Matrix.card_sq_le_card_of_isUnitaryOneDesign`, `Matrix.card_eq_card_sq_iff_linearIndependent_of_isUnitaryOneDesign`, `Matrix.not_isUnitaryOneDesign_singleton_one_fin_two`: Roy--Scott operator-frame reconstruction, spanning, sharp minimum design cardinality `|d| ^ 2 ≤ |S|`, equality iff `ℂ`-linear independence, and two-level singleton non-example.

**Sources**: [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*; [Gross, Audenaert & Eisert 2007](https://doi.org/10.1063/1.2716992), *Evenly distributed unitaries: on the structure of unitary designs*; [Roy & Scott 2009](https://doi.org/10.1007/s10623-009-9290-2), *Unitary designs and codes*


### Overlap Moments and Paley–Zygmund Anticoncentration for Unitary 2-Designs

`PaperLib.InformationTheory.UnitaryDesign.OverlapAnticoncentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/UnitaryDesign/OverlapAnticoncentration.lean) · 20 public theorems · 1 definitions · 634 lines

Trace-Hölder spectral-norm bounds against positive semidefinite matrices, first- and second-moment identities and `ε`-perturbation bounds for Hermitian projector overlaps and computational-basis transition probabilities, Paley–Zygmund anticoncentration for exact and `ε`-approximate unitary `2`-designs, and two-level sharpness witnesses under standard Lean axioms (Dankert, Cleve, Emerson & Livine 2009; Brandão, Harrow & Horodecki 2016; Dalzell, Hunter-Jones & Brandão 2022).

**Main declarations**

- `Matrix.PosSemidef.norm_trace_mul_le`: trace-Hölder inequality `‖(Q * Δ).trace‖ ≤ (Q.trace).re * ‖Δ‖` for positive semidefinite `Q`.
- `Matrix.integral_re_trace_proj_conj_vecMulVec_of_oneDesign`, `Matrix.integral_sq_re_trace_proj_conj_vecMulVec_of_twoDesign`, `Matrix.abs_integral_re_trace_proj_conj_vecMulVec_sub_le`, `Matrix.abs_integral_sq_re_trace_proj_conj_vecMulVec_sub_le`: first- and second-moment projector overlap formulas and `ε`-approximate design perturbation bounds.
- `Matrix.integral_norm_mulVec_sq_of_oneDesign`, `Matrix.integral_norm_mulVec_pow_four_of_twoDesign`, `Matrix.abs_integral_norm_mulVec_sq_sub_le`, `Matrix.abs_integral_norm_mulVec_pow_four_sub_le`: computational-basis transition probability moments and `ε`-approximate `2`-design perturbation bounds.
- `Matrix.measureReal_le_norm_mulVec_sq_of_twoDesign`, `Matrix.measureReal_le_norm_mulVec_sq_haar`, `Matrix.measureReal_half_inv_card_le_norm_mulVec_sq_of_approxTwoDesign`, `Matrix.haarProb_quarter_le_norm_mulVec_sq_fin_two`, `Matrix.not_isApproxUnitaryDesign_two_dirac_one_fin_two`, `Matrix.not_isUnitaryDesign_two_singleton_one_fin_two`: Paley–Zygmund anticoncentration lower bounds and two-level positive and negative witnesses.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Dankert, Cleve, Emerson & Livine 2009](https://doi.org/10.1103/physreva.80.012304), *Exact and approximate unitary 2-designs and their application to fidelity estimation*; [Harrow 2013](https://doi.org/10.48550/arxiv.1308.6595), *The church of the symmetric subspace*


### Qubit Haar Frame Potentials and Catalan Numbers via Schur--Weyl Duality

`PaperLib.InformationTheory.UnitaryDesign.QubitFramePotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/UnitaryDesign/QubitFramePotential.lean) · 5 public theorems · 3 definitions · 679 lines

Exact evaluation of the `k`-th Haar frame potential `Matrix.haarFramePotential k d` on two-level (qubit) systems (`Fintype.card d = 2`) as the `k`-th Catalan number `catalan k = (2 * k) ! / ((k !) * ((k + 1) !))` via Schur--Weyl decomposition of the commutant `(TauCeti.permTensorActionAlgHom ℂ 2 k).range`, the hook-length / beta-number formula on two-row Young diagrams, and ballot-number squared summation, together with explicit values `1, 2, 5` for `k = 1, 2, 3`.

**Main declarations**

- `Matrix.catalan_eq_factorial_div`: closed factorial quotient formula for `catalan k`.
- `Matrix.haarFramePotential_eq_catalan`: `haarFramePotential k d = (catalan k : ℝ)` whenever `Fintype.card d = 2`.
- `Matrix.haarFramePotential_one_of_card_eq_two`, `Matrix.haarFramePotential_two_of_card_eq_two`, `Matrix.haarFramePotential_three_of_card_eq_two`: explicit qubit frame potentials `1`, `2`, and `5` for `k = 1, 2, 3`.

**Sources**: [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Roy & Scott 2009](https://doi.org/10.1007/s10623-009-9290-2), *Unitary designs and codes*


### Single-Qudit and Multi-Qudit Pauli Operators, Pauli Groups, and Minimal Unitary 1-Designs

`PaperLib.InformationTheory.UnitaryDesign.QuditPauli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/UnitaryDesign/QuditPauli.lean) · 59 public theorems · 8 definitions · 936 lines

Single-qudit and `J`-qudit Pauli operators built from prime-dimension Weyl–Heisenberg operators in trace-dual `ZMod p`-bases of a finite field `F`, symplectic field-trace commutation laws, the `J`-qudit Pauli group and its scalar center, Hilbert–Schmidt operator bases, exact first-moment depolarizing twirl sums, and the Roy–Scott minimum-cardinality unitary `1`-design theorem for the phase-free `J`-qudit Pauli ensemble.

**Main declarations**

- `Matrix.singleQuditPauli`, `Matrix.quditPauli`, `Matrix.quditSymplecticTrace`, `Matrix.quditHalfPhase`, `Matrix.quditPauliSet`, `Matrix.quditPauliGroup`.
- `Matrix.singleQuditPauli_repr_apply`, `Matrix.quditPauli_repr_apply`, `Matrix.quditPauli_mul`, `Matrix.quditPauli_mul_comm`, `Matrix.quditPauli_conjTranspose`, `Matrix.trace_conjTranspose_quditPauli_mul`, `Matrix.quditPauliBasis`.
- `Matrix.mem_quditPauliGroup_iff`, `Matrix.natCard_quditPauliGroup`, `Matrix.mem_center_quditPauliGroup_iff`.
- `Matrix.sum_quditPauliSet_conj`, `Matrix.inv_card_smul_sum_quditPauliSet_conj`, `Matrix.empiricalTwirl_quditPauliSet`, `Matrix.isUnitaryOneDesign_quditPauliSet`, `Matrix.isUnitaryDesign_one_quditPauliSet`, `Matrix.card_quditPauliSet_eq_card_sq`.

**Sources**: [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Gross, Audenaert & Eisert 2007](https://doi.org/10.1063/1.2716992), *Evenly distributed unitaries: on the structure of unitary designs*; [Roy & Scott 2009](https://doi.org/10.1007/s10623-009-9290-2), *Unitary designs and codes*


### Unitary 2-Designs and Schur–Weyl Second-Moment Haar Twirling

`PaperLib.InformationTheory.UnitaryDesign.SecondMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/UnitaryDesign/SecondMoment.lean) · 40 public theorems · 9 definitions · 854 lines

Two-copy swap operator calculus on `Fin 2 → d`, measure-based and `ε`-approximate unitary `k`-designs on `Matrix.unitaryGroup d ℂ`, `2 → 1` design-order lowering, the Schur–Weyl two-copy unitary commutant theorem, and Weingarten and symmetric second-moment Haar twirl formulas under standard Lean axioms (Weingarten 1978; Dankert, Cleve, Emerson & Livine 2009; Brandão, Harrow & Horodecki 2016).

**Main declarations**

- `Matrix.swapTensor`, `Matrix.trace_swapTensor`, `Matrix.commute_piKronecker_swapTensor`, `Matrix.trace_piKronecker_two`, `Matrix.trace_piKronecker_two_mul_swapTensor`: two-copy swap operator on `Fin 2 → d` and Kronecker swap-trace identities.
- `Matrix.measureTwirl`, `Matrix.measureTensorTwirl`, `Matrix.IsMeasureUnitaryDesign`, `Matrix.IsApproxUnitaryDesign`, `Matrix.IsApproxUnitaryDesign.one_of_two`, `Matrix.IsMeasureUnitaryDesign.one_of_two`: Bochner twirling against Borel measures on `Matrix.unitaryGroup d ℂ`, exact and `ε`-approximate unitary `k`-designs, and `2 → 1` lowering.
- `Matrix.commute_forall_unitaryGroup_two_iff`, `Matrix.haarTensorTwirl_two_eq`, `Matrix.haarTensorTwirl_two_of_card_le_one`, `Matrix.haarTensorTwirl_two_of_mul_swapTensor`, `Matrix.haarTensorTwirl_two_piKronecker_vecMulVec`: Schur–Weyl two-copy commutant, Weingarten second-moment formula, and symmetric/pure-state twirl `((|d|(|d| + 1))⁻¹) • (1 + swapTensor d)`.

**Sources**: [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Dankert, Cleve, Emerson & Livine 2009](https://doi.org/10.1103/physreva.80.012304), *Exact and approximate unitary 2-designs and their application to fidelity estimation*; [Scott 2008](https://doi.org/10.1088/1751-8113/41/5/055308), *Optimizing quantum process tomography with unitary 2-designs*; [Gross, Audenaert & Eisert 2007](https://doi.org/10.1063/1.2716992), *Evenly distributed unitaries: on the structure of unitary designs*; [Collins & Śniady 2006](https://doi.org/10.1007/s00220-006-1554-3), *Integration with respect to the Haar measure on unitary, orthogonal and symplectic group*


### Second-Moment Haar Twirling, Weingarten Calculus, and Trace Moments

`PaperLib.InformationTheory.UnitaryDesign.SecondMomentExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/UnitaryDesign/SecondMomentExt.lean) · 13 public theorems · 8 definitions · 1,019 lines

Second-order Haar twirling on `Matrix.unitaryGroup d ℂ`, the explicit two-copy unitary commutant characterization via the identity and swap matrices, the exact second-moment depolarization / Weingarten formula (Collins--Matsumoto--Novak 2021), and first- and second-moment Haar trace contraction identities for matrix conjugation `U * ρ * Uᴴ`.

**Main declarations**

- `Matrix.swapMatrix`: the canonical swap involution on `Fin 2 → d` exchanging the two tensor factors, together with `swapMatrix_mul_self`, `swapMatrix_conjTranspose`, `trace_swapMatrix`, and `commute_piKronecker_two_swapMatrix`.
- `Matrix.commute_forall_unitaryGroup_piKronecker_two_iff`: every matrix on `Fin 2 → d` commuting with `V ⊗ V` for all `V ∈ unitaryGroup d ℂ` is a linear combination `α • 1 + β • swapMatrix d`.
- `Matrix.haarTensorTwirl_two_eq`, `Matrix.haarTensorTwirl_two_eq_of_card_eq_one`: exact formulas for `haarTensorTwirl 2 O` on `Matrix (Fin 2 → d) (Fin 2 → d) ℂ`.
- `Matrix.integral_unitaryGroup_entry_mul_conj`: four-index second-moment Weingarten integral `∫ U, U i j * U k l * star (U m n) * star (U p q) ∂haarProb`.
- `Matrix.integral_unitaryGroup_trace_conj_mul`, `Matrix.integral_unitaryGroup_trace_conj_mul_sq`, `Matrix.integral_unitaryGroup_normSq_trace_conj_mul`: first- and second-moment Haar trace contraction formulas for matrix conjugation `U * ρ * Uᴴ`.

**Sources**: [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Collins, Matsumoto & Novak 2022](https://doi.org/10.1090/noti2474), *The Weingarten calculus*; [Collins & Śniady 2006](https://doi.org/10.1007/s00220-006-1554-3), *Integration with respect to the Haar measure on unitary, orthogonal and symplectic group*


### Classical Shadow Second-Moment Formula and Sharp Bound

`PaperLib.InformationTheory.UnitaryDesign.ShadowSecondMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/UnitaryDesign/ShadowSecondMoment.lean) · 3 public theorems · 0 definitions · 629 lines

Exact `3`-copy Haar twirl trace identity for traceless observables, summed classical shadow second-moment formula for arbitrary unitary `3`-designs, and the sharp `≤ 3 Re Tr(O²)` second-moment upper bound against any density matrix and POVM.

**Main declarations**

- `Matrix.trace_haarTensorTwirl_three_shadow`: exact rational formula for `Tr((E_{x,x} ⊗ E_{x,x} ⊗ A_x) Φ_{H,3}(O ⊗ O ⊗ ρ))` when `Tr(O) = 0` and `Tr(ρ) = 1`.
- `Matrix.shadow_second_moment_eq_of_isUnitaryDesign_three`: exact second-moment formula over any unitary `3`-design `S` and resolution of the identity `∑ x, A_x = 1`.
- `Matrix.shadow_second_moment_le_three_trace_sq`: sharp upper bound `≤ 3 Re Tr(O²)` for any unitary `3`-design `S`, traceless Hermitian `O`, density matrix `ρ`, and POVM `{A_x}`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Huang, Kueng & Preskill 2020](https://doi.org/10.1038/s41567-020-0932-7), *Predicting many properties of a quantum system from very few measurements*


### Projective Single-Qubit Clifford 3-Design and Pauli 1-Design Sharpness

`PaperLib.InformationTheory.UnitaryDesign.SingleQubitClifford` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/UnitaryDesign/SingleQubitClifford.lean) · 26 public theorems · 30 definitions · 945 lines

Explicit finite unitary designs on a single-qubit register `Fin 2`: the Pauli gates `X` and `Z`, phase gate `S`, and Hadamard gate `H`; the 4-element projective Pauli ensemble `Matrix.pauliFour` (a minimum-cardinality unitary `1`-design that is not a `2`-design); and the 24-element projective single-qubit Clifford ensemble `Matrix.singleQubitClifford` (`Matrix.cliffordSix` times `Matrix.pauliFour`), proved to be an exact unitary `3`-design (and hence a `2`-design and `1`-design) under standard Lean axioms.

**Main declarations**

- `Matrix.qubitPauliX`, `Matrix.qubitPauliZ`, `Matrix.qubitPhaseS`, `Matrix.qubitHadamard`: single-qubit Pauli, phase, and Hadamard matrices in `Matrix.unitaryGroup (Fin 2) ℂ`.
- `Matrix.pauliFour`, `Matrix.cliffordSix`, `Matrix.singleQubitClifford`: finite ensembles of exact cardinalities `4`, `6`, and `24` in `Matrix.unitaryGroup (Fin 2) ℂ`.
- `Matrix.isUnitaryOneDesign_pauliFour`, `Matrix.isUnitaryDesign_one_pauliFour`, `Matrix.not_isUnitaryDesign_two_pauliFour`: Pauli `1`-design theorem and non-`2`-design witness.
- `Matrix.isUnitaryDesign_three_singleQubitClifford`, `Matrix.isUnitaryDesign_two_singleQubitClifford`, `Matrix.isUnitaryDesign_one_singleQubitClifford`: single-qubit Clifford `3`-, `2`-, `1`-designs.

**Sources**: [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Webb 2016](https://doi.org/10.26421/qic16.15-16-8), *The Clifford group forms a unitary 3-design*; [Zhu 2017](https://doi.org/10.1103/physreva.96.062336), *Multiqubit Clifford groups are unitary 3-designs*; [Dankert, Cleve, Emerson & Livine 2009](https://doi.org/10.1103/physreva.80.012304), *Exact and approximate unitary 2-designs and their application to fidelity estimation*


### Subsystem Haar Twirling on Product Spaces and Finite Quantum Spin Configurations

`PaperLib.InformationTheory.UnitaryDesign.SubsystemHaarTwirl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/UnitaryDesign/SubsystemHaarTwirl.lean) · 39 public theorems · 7 definitions · 762 lines

Normalized Haar probability twirling on a factor of a matrix Kronecker product and on a subsystem `X ⊆ Λ` of a finite quantum spin configuration algebra `Matrix (Λ → S) (Λ → S) ℂ`, with exact partial-trace and conditional-expectation formulas, commutativity, disjoint-region composition, and `ℓ²` operator-norm commutator estimates.

**Main declarations**

- `Matrix.kroneckerHaarTwirlRight`, `Matrix.kroneckerHaarTwirlLeft`, `Matrix.kroneckerHaarTwirlRight_eq_partialTraceRight_kronecker`, `Matrix.kroneckerHaarTwirlLeft_eq_kronecker_partialTraceLeft`, `Matrix.subsystemHaarTwirl`, `Matrix.subsystemHaarTwirl_eq_inclusion_expectation`, `Matrix.commute_subsystemHaarTwirl_inclusion`, `Matrix.subsystemHaarTwirl_union_eq`, `Matrix.l2_opNorm_inclusion_le`, `Matrix.l2_opNorm_inclusion`, `Matrix.l2_opNorm_subsystemHaarTwirl_le`, `Matrix.l2_opNorm_sub_subsystemHaarTwirl_le`, `Matrix.commutator_inclusion_l2_opNorm_le_of_subsystemHaarTwirl`, `Matrix.commutator_l2_opNorm_le_of_subsystemHaarTwirl`, `Matrix.l2_opNorm_sub_subsystemHaarTwirl_le_sum_singleton`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Collins & Śniady 2006](https://doi.org/10.1007/s00220-006-1554-3), *Integration with respect to the Haar measure on unitary, orthogonal and symplectic group*


### Unitary Design-Order Monotonicity and Second- and Third-Order Haar Column Moments

`PaperLib.InformationTheory.UnitaryDesign.ThreeDesignTwirl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/UnitaryDesign/ThreeDesignTwirl.lean) · 16 public theorems · 11 definitions · 1,312 lines

Linearity and right-translation invariance of `k`-fold Haar and empirical tensor twirling on finite-dimensional complex unitary groups `Matrix.unitaryGroup d ℂ`, monotonicity of finite unitary `k`-designs in the design order `k`, and exact second- and third-order Haar and empirical column-moment formulas under standard Lean axioms.

**Main declarations**

- `Matrix.IsUnitaryDesign.mono`, `Matrix.IsUnitaryDesign.two_of_three`, `Matrix.IsUnitaryDesign.one_of_two`, `Matrix.IsUnitaryDesign.isUnitaryOneDesign`: design-order monotonicity `t ≤ k → IsUnitaryDesign k S → IsUnitaryDesign t S` over nonempty finite index sets.
- `Matrix.haarTensorTwirl_two_single_const`, `Matrix.haarTensorTwirl_three_single_const`, `Matrix.empiricalTensorTwirl_two_single_const_of_isUnitaryDesign`, `Matrix.empiricalTensorTwirl_three_single_const_of_isUnitaryDesign`: exact second- and third-order Haar and unitary-design column moments on `Matrix.unitaryGroup d ℂ`.

**Sources**: [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Gross, Audenaert & Eisert 2007](https://doi.org/10.1063/1.2716992), *Evenly distributed unitaries: on the structure of unitary designs*; [Huang, Kueng & Preskill 2020](https://doi.org/10.1038/s41567-020-0932-7), *Predicting many properties of a quantum system from very few measurements*


### Unitary Gram Matrix, Weingarten Calculus, and `k`-Fold Haar Twirling

`PaperLib.InformationTheory.UnitaryDesign.Weingarten` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/UnitaryDesign/Weingarten.lean) · 41 public theorems · 6 definitions · 823 lines

Unitary Weingarten calculus on `Equiv.Perm (Fin k)` for arbitrary finite-dimensional complex Hilbert spaces `d → ℂ`: the permutation Gram matrix `G(σ, π) = |d|^{c(σ⁻¹ π)}`, its inverse `Wg = G⁻¹` and Weingarten function `Wg(π) = Wg(1, π)`, Neumann-series invertibility and explicit `ℓ¹` bounds controlled by the defect `η = k! · symSubspaceDim |d| k / |d|^k - 1`, and the exact `k`-fold Haar unitary Weingarten twirling identity via Weyl's unitarian trick and Schur--Weyl duality.

**Main declarations**

- `Matrix.unitaryGramMatrix`, `Matrix.weingartenMatrix`, `Matrix.weingartenFn`: unitary Gram matrix, Weingarten matrix, and Weingarten function, with trace identification against `Matrix.replicaPerm`, symmetry, Hermiticity, translation invariance, and class-function invariance.
- `Matrix.weingartenDefect`, `Matrix.isUnit_det_unitaryGramMatrix_of_lt_two`, `Matrix.norm_weingartenFn_one_sub_inv_pow_le`, `Matrix.sum_norm_weingartenFn_ne_one_le`, `Matrix.weingartenDefect_le_exp_sub_one`, `Matrix.weingartenDefect_le`, `Matrix.weingartenDefect_le_half`, `Matrix.norm_weingartenFn_one_sub_inv_pow_le_of_four_mul_choose_le`, `Matrix.sum_norm_weingartenFn_ne_one_le_of_four_mul_choose_le`, `Matrix.sum_norm_weingartenFn_ne_one_le_two_mul_sq`: Neumann-series invertibility when `η < 1`, sharp diagonal and off-diagonal `ℓ¹` bounds, and explicit bounds in `Nat.choose k 2 / |d|`.
- `Matrix.commute_forall_unitaryGroup_piKronecker_iff`, `Matrix.commute_haarTensorTwirl_unitary_piKronecker`, `Matrix.trace_haarTensorTwirl_mul_replicaPerm_conjTranspose`, `Matrix.haarTensorTwirl_eq_sum_weingarten`, `Matrix.haarTensorTwirl_eq_sum_weingarten_of_lt_two`, `Matrix.trace_mul_haarTensorTwirl_eq_sum_weingarten`: unitary Schur--Weyl commutant and exact `k`-fold Haar unitary Weingarten twirling and trace formulas.
- `Matrix.weingarten_fin_three_two_witness`: concrete `d = Fin 3, k = 2` witness (`Wg(1) = 1 / 8`, `Wg(swap 0 1) = -1 / 24`, `IsUnit det`).

**Sources**: [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Collins 2002](https://doi.org/10.48550/arxiv.math-ph/0205010), *Moments and cumulants of polynomial random variables on unitary groups, the Itzykson-Zuber integral and free probability*; [Collins & Śniady 2006](https://doi.org/10.1007/s00220-006-1554-3), *Integration with respect to the Haar measure on unitary, orthogonal and symplectic group*; [Collins, Matsumoto & Novak 2022](https://doi.org/10.1090/noti2474), *The Weingarten calculus*


### Finite-Field Trace Duality and Prime-Dimension Weyl–Heisenberg Operators

`PaperLib.InformationTheory.UnitaryDesign.WeylHeisenberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/UnitaryDesign/WeylHeisenberg.lean) · 39 public theorems · 6 definitions · 433 lines

Frobenius power-sum representations and trace-dual basis duality over finite extensions `F / ZMod p`, together with cyclic shift, clock phase, and discrete Weyl–Heisenberg operator bases on `Matrix (ZMod p) (ZMod p) ℂ`.

**Main declarations**

- `FiniteField.algebraMap_trace_zmod_eq_sum_range_pow`, `FiniteField.algebraMap_trace_zmod_eq_sum_Icc_pow`, `FiniteField.IsTraceDualBasis`, `FiniteField.traceDualBasis`, `FiniteField.IsTraceDualBasis.sum_repr_mul_eq_trace`.
- `WeylHeisenberg.rootOfUnity_pow`.
- `Matrix.quditShift`, `Matrix.quditPhase`, `Matrix.weylHeisenberg`, `Matrix.weylHeisenbergBasis`, `Matrix.weylHeisenberg_conjTranspose`, `Matrix.weylHeisenberg_conjTranspose_ne_neg_phase_three`, `Matrix.weylHeisenberg_mul`, `Matrix.weylHeisenberg_mul_comm`, `Matrix.trace_conjTranspose_weylHeisenberg_mul`.

**Sources**: [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Waldron 2018](https://doi.org/10.1007/978-0-8176-4815-2), *An Introduction to Finite Tight Frames*


