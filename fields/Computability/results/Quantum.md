# Quantum

Area `PaperLib.Computability.Quantum` of DeepMind's PaperLib: 27 modules, 869 public theorems, 354 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CatalystGate` | 8 | Hadamard-Eigenstate Catalyst and Controlled Gate Enumeration |
| `CircuitEncoding` | 21 | Quantum Circuit Bitstring Encodings, EPR Mixed-State Preparation, and Classical Prefix Checks |
| `CircuitLowerBound` | 5 | Unconditional `P^PP` Quantum-Advice Circuit Lower Bounds |
| `DFAOneWayApproxRankInterop/HankelRankBridge` | 102 | Finite-Automaton Hankel Matrices, Submultiplicative Approximate Rank, and Quantum Bounds |
| `DensityQuadForm` | 15 | Density-Matrix Quadratic Forms and Uniform Quantum Advice (`BQP/qpoly`) |
| `GateSynthesis` | 4 | Polynomial-Length Two-Qubit and Two-Local Gate Synthesis |
| `HermitianPauli` | 21 | Hermitian Pauli strings, involutory exponentials, and bounded-order Hamiltonians |
| `HistoryState` | 2 | Two-Local Unitary Preparation of Kitaev's Unary-Clock History State |
| `ImaginaryTimeEvolution` | 53 | Quantum imaginary time evolution for finite-dimensional Hermitian Hamiltonians |
| `KitaevClock` | 81 | Kitaev's Unary-Clock Circuit-to-Hamiltonian Construction |
| `KitaevSoundness` | 8 | Completeness and Cauchy–Schwarz Soundness for Kitaev's Unary-Clock Hamiltonian |
| `LocalHamiltonian` | 67 | Local Hamiltonians, Ground Spaces, Layering, and `k`-Orthogonality |
| `MarriottWatrous` | 17 | Marriott–Watrous Strong In-Place Amplification and Witness-Preserving Post-Selection |
| `MarriottWatrous/Rounds` | 43 | Marriott–Watrous Jordan-Walk Rounds, Parity Distribution, and Majority Postprocessing |
| `MinimumSearch` | 29 | Multi-Target Quantum Search, Binary-Prefix Minimum Finding, and QRAM Query Bounds |
| `NoTelegraphing` | 27 | Quantum No-Cloning, No-Telegraphing, and Approximate Projective Measurements |
| `NonuniformCircuit` | 2 | Universal Simulation of Polynomial-Size Quantum Advice Circuits in `BQP/qpoly` |
| `ObliviousQMA` | 41 | Oblivious Two-Stage Quantum Proof Classes (`YQP`, `YQP*`, and `YQP*/poly`) |
| `OracleCircuit` | 34 | Quantum Circuits with Classical Boolean Oracles and Relativized EQP and BQP |
| `ReversibleFunction` | 42 | Reversible Polynomial-Time Subroutines, Product-State Amplification, and Gentle Telescoping |
| `SU2Synthesis` | 20 | Polynomial-Length Solovay–Kitaev Synthesis on `SU(2)` |
| `TensorLocality` | 66 | Two-Register Tensor Products and Multi-Qubit Operator Locality |
| `Traversal` | 26 | Family-Orthogonality, Operator Trajectories, Small Projection, and Traversal Lemmas |
| `TwoQubitGates` | 58 | Sleator–Weinfurter Toffoli Decomposition and Two-Qubit Elementary Gates |
| `UnitQuaternion` | 48 | Unit Quaternions, `SU(2)` Matrix Isomorphism, `SO(3)` Action, and Balanced Commutator |
| `WireCompression` | 9 | Nonuniform Quantum Circuit Size Classes and Advice Wire Compression |
| `WitnessPurification` | 20 | Quantum Witness Purification, Acceptance Operators, and Bell-Pair Preparation |

### Hadamard-Eigenstate Catalyst and Controlled Gate Enumeration

`PaperLib.Computability.Quantum.CatalystGate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/CatalystGate.lean) · 8 public theorems · 5 definitions · 926 lines

This module constructs the normalized single-qubit `+1`-eigenstate `catalystQubit` of the Hadamard gate, implements exact classically-controlled Hadamard, NOT, CNOT, and Toffoli gates over `{Hadamard, NOT, CNOT, Toffoli}` via Fredkin (`CNOT`–`Toffoli`–`CNOT`) controlled-swap conjugation (`controlledGateCodes`), and proves polynomial-time enumeration of all well-formed gates on `W` qubits (`allValidGates`). All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Computability.Quantum.catalystQubit`: unit 1-qubit state fixed by the Hadamard gate.
- `PaperLib.Computability.Quantum.fredkinCodes`, `PaperLib.Computability.Quantum.controlledGateCodes`: Fredkin controlled-swap and controlled gate simulation over `{Hadamard, NOT, CNOT, Toffoli}`.
- `PaperLib.Computability.Quantum.allValidGates`: complete polynomial-size list of well-formed gates on `W` qubits.

**Main results**

- `PaperLib.Computability.Quantum.norm_catalystQubit`, `PaperLib.Computability.Quantum.eval_hadamard_catalystQubit`: `catalystQubit` has unit norm and satisfies `H |cat⟩ = |cat⟩`.
- `PaperLib.Computability.Quantum.eval_controlledGateCodes`: exact conditional gate evaluation leaving `catalystQubit` unentangled.
- `PaperLib.Computability.Quantum.wellFormed_mem_allValidGates`, `PaperLib.Computability.Quantum.computableInPolyTime_allValidGates`: completeness and polynomial-time computability of `allValidGates`.

**Sources**: [Kitaev, Shen' & Vyalyi 2002](https://doi.org/10.1090/gsm/047), *Classical and Quantum Computation*


### Quantum Circuit Bitstring Encodings, EPR Mixed-State Preparation, and Classical Prefix Checks

`PaperLib.Computability.Quantum.CircuitEncoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/CircuitEncoding.lean) · 21 public theorems · 4 definitions · 973 lines

This module provides reusable polynomial-time quantum-circuit gadgets and linear-algebraic lemmas proved strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Linear-algebraic & EPR primitives** (`norm_apply_sq_le_sum_ket`, `eprPairCodes`, `eval_eprPairCodes_zero`, `projOutcomes_eval_ofCodes_comm`, `acceptProb_append_hadamard_nonzero`, `norm_sum_embedState_sq`): preparing maximally mixed advice registers via EPR pairs, commuting projective measurements past disjoint-wire circuits, padding Hadamard counts on isolated nonzero wires, and Cauchy–Schwarz trace bounds.
2. **Bitstring circuit encoding** (`decodeCircuit`, `exists_code_decodeCircuit`, `computableInPolyTime_decodeCircuit`): fixed-width bitstring encoding of arbitrary size-`≤ S` well-formed Hadamard–Toffoli circuits on `W` qubits.
3. **Input-XOR and prefix-match classical layers** (`xorInputCodes`, `matchPrefsCodes`, `classicalRun_xorInputCodes_embedState`, `classicalRun_matchPrefsCodes_mem_accepting`): reversible input loading and classical multi-wire pattern matching with swap into qubit `0`.

**Main definitions**

- `PaperLib.Computability.Quantum.eprPairCodes`: EPR pair preparation circuit on two disjoint `len`-qubit registers.
- `PaperLib.Computability.Quantum.decodeCircuit`: fixed-width bitstring decoder to well-formed Hadamard–Toffoli gate lists.
- `PaperLib.Computability.Quantum.xorInputCodes`: classical NOT-gate layer loading a bitstring onto wires `0 .. x.length - 1`.
- `PaperLib.Computability.Quantum.matchPrefsCodes`: classical multi-wire pattern checker writing its conjunction into `accW` and swapping with qubit `0`.

**Main results**

- `PaperLib.Computability.Quantum.norm_apply_sq_le_sum_ket`: Cauchy–Schwarz trace lower bound `‖A ψ‖ ^ 2 ≤ ∑ z, ‖A (ket z)‖ ^ 2` for unit `ψ`.
- `PaperLib.Computability.Quantum.eval_eprPairCodes_zero`: exact EPR superposition semantics.
- `PaperLib.Computability.Quantum.projOutcomes_eval_ofCodes_comm`, `PaperLib.Computability.Quantum.acceptProb_append_hadamard_nonzero`: commutation of projections with disjoint-wire circuits and Hadamard-padding invariance.
- `PaperLib.Computability.Quantum.exists_code_decodeCircuit`, `PaperLib.Computability.Quantum.computableInPolyTime_decodeCircuit`: surjectivity and polynomial-time computability of `decodeCircuit`.
- `PaperLib.Computability.Quantum.classicalRun_matchPrefsCodes_mem_accepting`: exact acceptance predicate of `matchPrefsCodes`.

**Sources**: [Aaronson 2006](https://doi.org/10.1109/ccc.2006.32), *Oracles Are Subtle But Not Malicious*; [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information. 10th Anniversary Edition*


### Unconditional `P^PP` Quantum-Advice Circuit Lower Bounds

`PaperLib.Computability.Quantum.CircuitLowerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/CircuitLowerBound.lean) · 5 public theorems · 28 definitions · 1,493 lines

This module proves Aaronson's unconditional fixed-polynomial circuit lower bound for `P^PP` against nonuniform quantum circuits with arbitrary length-dependent quantum advice (Aaronson 2006, Theorem 4): for every fixed exponent `k : ℕ`, `P^PP` is not contained in `QuantumAdviceSIZEEventually (fun n ↦ n ^ k)` (and hence not in `QuantumAdviceSIZE (fun n ↦ n ^ k)`).

**Main results**

- `PaperLib.Computability.Quantum.not_PWithClassOracle_PP_subset_QuantumAdviceSIZEEventually`: for every `k : ℕ`, `¬ (PWithClassOracle (PP encBits) encBits ⊆ QuantumAdviceSIZEEventually (fun n ↦ n ^ k))`.
- `PaperLib.Computability.Quantum.not_PWithClassOracle_PP_subset_QuantumAdviceSIZE`: for every `k : ℕ`, `¬ (PWithClassOracle (PP encBits) encBits ⊆ QuantumAdviceSIZE (fun n ↦ n ^ k))`.
- `PaperLib.Computability.Quantum.not_P_subset_QuantumAdviceSIZEEventually_zero`, `PaperLib.Computability.Quantum.not_PWithClassOracle_PP_subset_QuantumAdviceSIZEEventually_zero`: unconditional `0`-gate lower bounds.
- `PaperLib.Computability.Quantum.unaryLanguage_mem_QuantumAdviceSIZEEventually_pow_one`: sharpness showing every unary language lies in `QuantumAdviceSIZEEventually (fun n ↦ n ^ 1)`.

**Sources**: [Aaronson 2006](https://doi.org/10.1109/ccc.2006.32), *Oracles Are Subtle But Not Malicious*


### Finite-Automaton Hankel Matrices, Submultiplicative Approximate Rank, and Quantum Bounds

`PaperLib.Computability.Quantum.DFAOneWayApproxRankInterop.HankelRankBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/DFAOneWayApproxRankInterop/HankelRankBridge.lean) · 102 public theorems · 34 definitions · 1,355 lines

Flags: 1 formalization caveat

This module bridges deterministic finite automata (`FinDFA`), entrywise $\ell_\infty$ approximate matrix rank (`Matrix.approxRank`), and one-way / two-way quantum communication protocols (`OneWayQuantumProtocol`, `TwoWayQuantumProtocol`) under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`langHankelMatrix`, `langHankelMatrix_def`, `langHankelMatrix_apply`, `finDFAHankelMatrix`, `finDFAHankelMatrix_def`, `finDFAHankelMatrix_apply`, `finDFAHankelMatrix_eq_langHankelMatrix`, `finDFAHankelFun`, `finDFAHankelFun_def`, `finDFAHankelFun_apply`, `isEpsApproxMatrix_finDFAHankel_iff_linfNorm_le`, `finDFAHankelMatrix_comap`, `finDFAHankelMatrix_liftOption`, `finDFAHankelMatrix_ofEquiv`, `finDFAHankelMatrix_prodInter_eq_hadamard`, `finDFAHankelMatrix_compl`, `linfNorm_submatrix_boolFunEquivFin`, `approxRank_submatrix_boolFunEquivFin`, `finDFALeftFactor`, `finDFALeftFactor_def`, `finDFALeftFactor_apply`, `finDFARightFactor`, `finDFARightFactor_def`, `finDFARightFactor_apply`, `finDFALeftFactor_mul_finDFARightFactor`, `finDFA_communicationMatrix_rankBound`, `finDFA_communicationMatrix_approxRank_le_rank`, `finDFA_comap_communicationMatrix_rankBound`, `finDFA_liftOption_communicationMatrix_rankBound`, `finDFA_ofEquiv_communicationMatrix_rankBound`, `approxRank_le_of_isEpsApproxMatrix`, `approxRank_zero_eq_exactRank_simp`, `approxRank_antitone`, `approxRank_add_le`, `approxRank_smul_eq`, `linfNorm_kronecker_le`, `linfNorm_hadamard_le`, `linfNorm_kronecker_sub_le`, `linfNorm_hadamard_sub_le`, `approxRank_kronecker_le` …

**Literature-linked results**

- *theorem, close match* — Factorization of finite-automaton Hankel matrices through state counts, rank upper bounds, Hadamard product under DFA intersection, and parity Hankel rank two. (33 declarations; Fliess 1974)
- *theorem, close match* — Submultiplicativity of entrywise l_∞ approximate rank and logarithmic approximate-rank qubit lower bounds for one-way and two-way quantum communication protocols, with tight 1-qubit parity witnesses. (69 declarations; Razborov 2003)

**Sources**: [Fliess 1974](https://zbmath.org/?q=an:0315.94051), *Matrices de Hankel*; [Razborov 2003](https://doi.org/10.1070/im2003v067n01abeh000422), *Quantum communication complexity of symmetric predicates*; [Buhrman, Cleve & Wigderson 1998](https://doi.org/10.1145/276698.276713), *Quantum vs. classical communication and computation*; Kushilevitz & Nisan 1997, *Communication Complexity*


### Density-Matrix Quadratic Forms and Uniform Quantum Advice (`BQP/qpoly`)

`PaperLib.Computability.Quantum.DensityQuadForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/DensityQuadForm.lean) · 15 public theorems · 3 definitions · 737 lines

This module develops density-matrix expectation quadratic forms `densityQuadForm`, proves the Hermitian spectral convex decomposition of arbitrary density matrices into orthonormal pure states (`exists_convex_pureState_of_isDensityMatrix`), defines uniform polynomial-time quantum computation with polynomial-size quantum advice (`BQPQPoly`), and proves the equivalence of pure-state and mixed-state quantum advice (`mem_BQPQPoly_iff_densityMatrix`) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Computability.Quantum.densityQuadForm`: outcome expectation `Re ∑_{u, v} ρ_{u, v} ⟪L |v⟩, L |u⟩⟫` of a linear map `L` on a matrix `ρ`.
- `PaperLib.Computability.Quantum.verifierAcceptLinearMap`: acceptance linear map of a `UniformVerifierFamily`.
- `PaperLib.Computability.Quantum.BQPQPoly`: languages decided with bounded error `(1/3, 2/3)` by a polynomial-time uniform quantum verifier family given one unit advice state per input length.

**Main results**

- `PaperLib.Computability.Quantum.exists_convex_pureState_of_isDensityMatrix`: spectral convex decomposition `ρ = ∑ i, w_i • pureState (b_i)` into orthonormal unit vectors.
- `PaperLib.Computability.Quantum.exists_densityMatrix_ge_iff_exists_unit_pure`: equivalence of pure and mixed completeness thresholds.
- `PaperLib.Computability.Quantum.BQP_subset_BQPQPoly`: `BQP ⊆ BQP/qpoly`.
- `PaperLib.Computability.Quantum.mem_BQPQPoly_iff_densityMatrix`: equivalence of pure and mixed quantum advice in `BQPQPoly`.

**Sources**: [Aaronson 2006](https://doi.org/10.1109/ccc.2006.32), *Oracles Are Subtle But Not Malicious*; [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information. 10th Anniversary Edition*


### Polynomial-Length Two-Qubit and Two-Local Gate Synthesis

`PaperLib.Computability.Quantum.GateSynthesis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/GateSynthesis.lean) · 4 public theorems · 9 definitions · 1,105 lines

This module proves polynomial-length gate synthesis (`O((k + 1) ^ 3)`) on two-qubit Hilbert space `Cslib.Quantum.Qubits 2` and on `2`-local unitaries `PaperLib.Quantum.IsLocalUnitary 2 U` acting on `Cslib.Quantum.Qubits n` (`2 ≤ n`) over controlled-phase and Hadamard circuits up to global phase, under standard Lean axioms.

**Main results**

- `PaperLib.Quantum.exists_twoQubitElemGates_approx`: polynomial-length (`≤ C₁ * (k + 1) ^ 3`) synthesis of any two-qubit unitary over `TwoQubitElemGate` up to global phase.
- `PaperLib.Quantum.exists_twoQubitElemGates_approx_exact`: fixed-polynomial-length (`= C₁ * (k + 1) ^ 3`, padded with `TwoQubitElemGate.id`) synthesis of any two-qubit unitary over `TwoQubitElemGate` up to global phase.
- `PaperLib.Quantum.exists_phaseGateCodes_approx_unitary_two`: polynomial-length `PhaseGateCode` synthesis of any two-qubit unitary on `Qubits 2` up to global phase.
- `PaperLib.Quantum.exists_phaseGateCodes_approx_localUnitary_two`: polynomial-length `PhaseGateCode` synthesis of any `2`-local unitary on `Qubits n` (`2 ≤ n`) up to global phase.

**Sources**: [Kitaev 1997](https://doi.org/10.1070/rm1997v052n06abeh002155), *Quantum computations: algorithms and error correction*; [Dawson & Nielsen 2006](https://doi.org/10.26421/qic6.1-6), *The Solovay-Kitaev algorithm*


### Hermitian Pauli strings, involutory exponentials, and bounded-order Hamiltonians

`PaperLib.Computability.Quantum.HermitianPauli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/HermitianPauli.lean) · 21 public theorems · 9 definitions · 600 lines

This module defines Hermitian Pauli strings on a finite qubit register `ι` on top of `Cslib.Quantum.pauliString`, establishes their involutory, unitary, and exponential identities, counts Pauli strings of bounded interaction order `B`, and introduces bounded-order Pauli Hamiltonians and Pauli-`Z` (diagonal) Hamiltonians.

**Main definitions**

- `PaperLib.Quantum.pauliYCount`: number of qubits carrying a Pauli-`Y` factor in `(a, b)`.
- `PaperLib.Quantum.pauliWeight`: interaction order (number of non-identity sites) of `(a, b)`.
- `PaperLib.Quantum.hermitianPauliString`: the Hermitian Pauli string `i^{y(a,b)} X^a Z^b`.
- `PaperLib.Quantum.BoundedOrderHamiltonian`: a real linear combination of Hermitian Pauli strings of weight at most `B`.
- `PaperLib.Quantum.PauliZHamiltonian`: a real linear combination of Pauli-`Z` strings of weight at most `B`.

**Main results**

- `PaperLib.Quantum.isHermitian_hermitianPauliString`, `PaperLib.Quantum.hermitianPauliString_mul_self`, `PaperLib.Quantum.hermitianPauliString_mem_unitaryGroup`: Hermitian Pauli strings are Hermitian, involutory, and unitary.
- `PaperLib.Quantum.exp_smul_of_mul_self_eq_one`, `PaperLib.Quantum.exp_neg_smul_of_mul_self_eq_one`: exact hyperbolic exponential formula `exp (α • S) = cosh α • 1 + sinh α • S` for any involutory complex matrix `S`.
- `PaperLib.Quantum.card_pauliWeight_le`: exact cardinality `∑ k ∈ range (B + 1), 3 ^ k * (card ι).choose k` of Pauli strings of weight at most `B`.
- `PaperLib.Quantum.card_pauliWeight_le_four_pow_mul_choose`, `PaperLib.Quantum.card_pauliWeight_le_pow`: upper bounds `4 ^ B * (card ι).choose B` (for `B ≤ card ι`) and `(3 * card ι + 1) ^ B` (unconditional).
- `PaperLib.Quantum.singleShotVariance_le_one`: variance of any involutory Hermitian observable on a unit state is at most `1`.

**Sources**: Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*


### Two-Local Unitary Preparation of Kitaev's Unary-Clock History State

`PaperLib.Computability.Quantum.HistoryState` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/HistoryState.lean) · 2 public theorems · 9 definitions · 590 lines

This module proves that Kitaev's unary-clock history state (`PaperLib.Quantum.historyState`) is preparable from the all-zero state `|0^{n+m}⟩` by `p + m + K * m` two-local unitaries whenever the initial `n`-qubit state is `p`-preparable and each clock-controlled circuit step decomposes into `K` two-local unitaries under standard Lean axioms.

**Main definitions**

- `PaperLib.Quantum.ctrlStepOp`: clock-controlled circuit gate step on `Qubits (C.numQubits + C.gates.length)`.

**Main results**

- `PaperLib.Quantum.ctrlStepOp_tensorState_ket`: action of `ctrlStepOp C t` on `ψ ⊗ |b⟩`.
- `PaperLib.Quantum.exists_applySeq_historyState`: `historyState C ψ₀` is preparable from `|0⟩` by `p + m + K * m` two-local unitaries.

**Sources**: [Kitaev, Shen' & Vyalyi 2002](https://doi.org/10.1090/gsm/047), *Classical and Quantum Computation*; [Gharibian & Sikora 2018](https://doi.org/10.1145/3186587), *Ground State Connectivity of Local Hamiltonians*


### Quantum imaginary time evolution for finite-dimensional Hermitian Hamiltonians

`PaperLib.Computability.Quantum.ImaginaryTimeEvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/ImaginaryTimeEvolution.lean) · 53 public theorems · 13 definitions · 1,492 lines

This module formalizes continuous-time imaginary time evolution (ITE) `ψ(t) = ‖exp(-t H) ψ₀‖⁻¹ exp(-t H) ψ₀` for a finite-dimensional Hermitian matrix `H` on `EuclideanSpace ℂ ι`.

**Main definitions**

- `PaperLib.Quantum.iteUnnorm`: unnormalized imaginary time evolution `exp (-t H) ψ₀`.
- `PaperLib.Quantum.iteState`: normalized imaginary time evolution `‖exp (-t H) ψ₀‖⁻¹ exp (-t H) ψ₀`.
- `PaperLib.Quantum.sortedEigenvalues`, `PaperLib.Quantum.sortedEigenbasis`: eigenvalues of `H` ordered increasingly (`λ₀ ≤ λ₁ ≤ ... ≤ λ_N`) and the corresponding orthonormal eigenbasis.
- `PaperLib.Quantum.groundEnergy`, `PaperLib.Quantum.groundMultiplicity`, `PaperLib.Quantum.spectralGap`, `PaperLib.Quantum.groundProjection`: ground-state energy `λ₀`, multiplicity `μ`, energy gap `Δ = λ_μ - λ₀`, and orthogonal projection onto the ground eigenspace.
- `PaperLib.Quantum.iteCoeff`, `PaperLib.Quantum.iteEnergy`, `PaperLib.Quantum.iteFidelity`: eigenbasis amplitudes `α_j(t)`, expectation energy `E(t) = Re ⟨ψ(t), H ψ(t)⟩`, and ground-state fidelity `f(t) = ∑_{j < μ} |α_j(t)|²`.
- `PaperLib.Quantum.sphereTangentProj`: orthogonal projection onto the tangent space of the unit sphere at `ψ`.

**Main results**

- `PaperLib.Quantum.iteCoeff_eq`, `PaperLib.Quantum.iteCoeff_ne_zero_iff`: closed-form eigenbasis expansion and preservation of nonzero amplitudes.
- `PaperLib.Quantum.tendsto_iteCoeff_ground`, `PaperLib.Quantum.tendsto_iteCoeff_excited`, `PaperLib.Quantum.tendsto_iteState_ground`, `PaperLib.Quantum.tendsto_iteState_active`: exact convergence of ITE to the normalized orthogonal projection onto the lowest-energy active eigenspace.
- `PaperLib.Quantum.hasDerivAt_iteState`, `PaperLib.Quantum.hasDerivAt_iteEnergy`, `PaperLib.Quantum.iteEnergy_antitone`, `PaperLib.Quantum.deriv_iteEnergy_eq_zero_iff`: spherical gradient-flow ODE `ψ'(t) = -pr_{T_{ψ(t)} S}(H ψ(t))`, energy dissipation `E'(t) = -2 ‖pr_{T_{ψ(t)} S}(H ψ(t))‖² ≤ 0`, and eigenstate characterization of critical points.
- `PaperLib.Quantum.hasDerivAt_norm_sq_iteCoeff`: exact amplitude ODE `d/dt |α_j(t)|² = 2 (E(t) - λ_j) |α_j(t)|²`.
- `PaperLib.Quantum.iteCoeff_norm_sq_le_of_excited`, `PaperLib.Quantum.iteFidelity_ge`, `PaperLib.Quantum.iteFidelity_ge_of_time_ge`, `PaperLib.Quantum.iteState_dist_sq_le_sharp`, `PaperLib.Quantum.iteState_dist_sq_le_cube`: exponential suppression, fidelity lower bound, linear-in-`1/Δ` threshold time, and state-distance convergence rate.
- `PaperLib.Quantum.toSphere_orth_groundSpace_eq_zero`: unit states orthogonal to the ground eigenspace form a null set for spherical surface measure.

**Sources**: [Gattringer & Lang 2009](https://doi.org/10.1007/978-3-642-01850-3), *Quantum Chromodynamics on the Lattice*


### Kitaev's Unary-Clock Circuit-to-Hamiltonian Construction

`PaperLib.Computability.Quantum.KitaevClock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/KitaevClock.lean) · 81 public theorems · 36 definitions · 1,492 lines

This module formalizes Kitaev's unary-clock circuit-to-Hamiltonian reduction for two-local quantum circuits (`PaperLib.Quantum.TwoLocalCircuit`) into `(5, 4)`-local Hamiltonians (`PaperLib.Quantum.LocalHamiltonian.IsKLInteraction 5 4`), together with the normalized history state (`PaperLib.Quantum.historyState`) under standard Lean axioms.

**Main definitions**

- `PaperLib.Quantum.unaryClock`, `PaperLib.Quantum.IsUnaryClock`: unary clock bitstrings `1^t 0^{m-t}` and their `01`-free characterization.
- `PaperLib.Quantum.TwoLocalGate`, `PaperLib.Quantum.TwoLocalCircuit`: 2-local unitary gates (with optional initial `|0⟩`-ancilla check on an identity step) and bounded-degree quantum circuits.
- `PaperLib.Quantum.kitaevHamiltonian`: Kitaev's `(5, 4)`-local unary-clock Hamiltonian with adjacent `01` clock penalties and optional `|1⟩` input penalties folded into step terms.
- `PaperLib.Quantum.historyState`: normalized history state `(m + 1)^{-1/2} ∑_{t=0}^m (U_t ⋯ U_1 |ψ⟩) ⊗ |1^t 0^{m-t}⟩`.

**Main results**

- `PaperLib.Quantum.isUnaryClock_iff_exists_unaryClock`: `IsUnaryClock b ↔ ∃ t, b = unaryClock m t`.
- `PaperLib.Quantum.kitaevHamiltonian_isKLocal`: every term of `kitaevHamiltonian` is `5`-local.
- `PaperLib.Quantum.kitaevHamiltonian_isKLInteraction`: bounded per-qubit circuit degree (`≤ 3` on wire `0` and `≤ 4` on wires `q ≠ 0`) implies `IsKLInteraction 5 4`.
- `PaperLib.Quantum.norm_historyState`: `historyState C ψ` has unit norm for every unit vector `ψ`.

**Sources**: [Kempe, Kitaev & Regev 2006](https://doi.org/10.1137/s0097539704445226), *The Complexity of the Local Hamiltonian Problem*


### Completeness and Cauchy–Schwarz Soundness for Kitaev's Unary-Clock Hamiltonian

`PaperLib.Computability.Quantum.KitaevSoundness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/KitaevSoundness.lean) · 8 public theorems · 7 definitions · 1,120 lines

This module proves exact completeness on the history state (`PaperLib.Quantum.historyState`) and Cauchy–Schwarz soundness with `|0⟩` input-check projections for Kitaev's `(5, 4)`-local unary-clock Hamiltonian (`PaperLib.Quantum.kitaevHamiltonian`) under standard Lean axioms.

**Main definitions**

- `PaperLib.Quantum.validInputProj`: orthogonal projection onto the computational subspace where all qubits in `S_in` are `|0⟩`.

**Main results**

- `PaperLib.Quantum.expectationValue_kitaevHamiltonian_historyState`: exact energy `(1 - C.acceptProbState hn ψ) / (C.gates.length + 1)` of `historyState C ψ`.
- `PaperLib.Quantum.kitaevHamiltonian_completeness`: if `1 - ε ≤ C.acceptProbState hn ψ`, then `historyState C ψ` has energy at most `ε / (C.gates.length + 1)`.
- `PaperLib.Quantum.kitaevHamiltonian_soundness_with_inputCheck`: if every unit state initialized to `|0⟩` on `S_in` is accepted with probability at most `ε` and each wire in `S_in` is checked before first use, every unit state `ξ` has energy at least `(1 - ε) / (32 * (C.numQubits + 1) * (C.gates.length + 1) ^ 2)`.

**Sources**: [Kempe, Kitaev & Regev 2006](https://doi.org/10.1137/s0097539704445226), *The Complexity of the Local Hamiltonian Problem*


### Local Hamiltonians, Ground Spaces, Layering, and `k`-Orthogonality

`PaperLib.Computability.Quantum.LocalHamiltonian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/LocalHamiltonian.lean) · 67 public theorems · 18 definitions · 892 lines

This module develops normalized positive semidefinite local interaction terms, multi-qubit local Hamiltonians, `(k, l)`-interaction bounds, commuting and `a`-layered Hamiltonians, ground energies, ground spaces, and `k`-orthogonality of multi-qubit states and subspaces under standard Lean axioms.

**Main definitions**

- `PaperLib.Quantum.LocalTerm`: normalized positive semidefinite local interaction term on `Qubits n` with explicit `support : Finset (Fin n)`, `ActsOn support op`, and `opNorm op ≤ 1`.
- `PaperLib.Quantum.LocalHamiltonian`: list of `LocalTerm n`s summing to `LocalHamiltonian.op`, with `IsKLocal`, `IsKLInteraction`, `IsCommuting`, `IsLayered`, `groundEnergy`, `IsGroundState`, and `groundSpace`.
- `PaperLib.Quantum.IsKOrthogonal`, `PaperLib.Quantum.IsSubspaceKOrthogonal`: `k`-orthogonality of vectors and subspaces relative to `{U | IsLocalUnitary k U}`.

**Main results**

- `PaperLib.Quantum.apply_eq_zero_iff_inner_eq_zero_of_isPositive`: for a positive semidefinite operator `P`, `P ψ = 0 ↔ ⟪ψ, P ψ⟫_ℂ = 0`.
- `PaperLib.Quantum.LocalHamiltonian.isLayered_two_of_append`: concatenating two commuting local Hamiltonians yields a `2`-layered local Hamiltonian.
- `PaperLib.Quantum.LocalHamiltonian.exists_isGroundState`: every `LocalHamiltonian` admits a unit-norm ground state.
- `PaperLib.Quantum.isSubspaceKOrthogonal_of_span_ket_hamming_gt`: subspaces spanned by computational basis kets at pairwise Hamming distance `> k` are `k`-orthogonal.
- `PaperLib.Quantum.small_projection_lemma_local`, `PaperLib.Quantum.modified_traversal_lemma_local`: `k`-local Small Projection and Modified Traversal Lemmas.

**Sources**: [Gharibian & Sikora 2015](https://doi.org/10.1007/978-3-662-47672-7_50), *Ground State Connectivity of Local Hamiltonians*


### Marriott–Watrous Strong In-Place Amplification and Witness-Preserving Post-Selection

`PaperLib.Computability.Quantum.MarriottWatrous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/MarriottWatrous.lean) · 17 public theorems · 4 definitions · 1,387 lines

This module formalizes in-place strong error reduction for quantum verification circuits (Marriott and Watrous 2005, Section 3.2, Theorem 3.3) in two distinct forms under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), building on the shared Jordan-walk rounds and exponential-moment bounds in `PaperLib.Computability.Quantum.MarriottWatrous.Rounds`:

1. **Canonical Marriott–Watrous strong error reduction (`mwStrongCodes`, output wire `mwMajWire`, width `mwPostBase`)**: executes `R` forward-backward rounds (`2 * R` passes) and outputs the strict majority `maj(z)` of the `2 * R` agreement indicators. For arbitrary `R : ℕ`:
- On any unit eigenvector `ψ` of `acceptOpOfCodes` with eigenvalue `p`, acceptance equals `∑_{maj(z)} ∏ i, bernProb p (z i)` (`mwStrong_eigenbasis_measureProb`).
- On **arbitrary** unit witnesses `ψ : Qubits m` (preserving witness length `m`), completeness `≥ a` (`1 / 2 ≤ a ≤ 1`) amplifies to `≥ 1 - (4 * a * (1 - a)) ^ R` (in particular `≥ 1 - (8 / 9) ^ R` for `a = 2 / 3`), and soundness `≤ b` (`0 ≤ b ≤ 1 / 2`) amplifies to `≤ (4 * b * (1 - b)) ^ R` (in particular `≤ (8 / 9) ^ R` for `b = 1 / 3`) (`mwStrong_amplification`).
2. **Witness-preserving post-selected amplification (`mwCodes`, output wire `mwAmpWire`, width `mwWidth`)**: appends one final forward pass of `gsA` (recording `y_{2R+1}`) and outputs the conjunction `maj(z) && y_{2R} && y_{2R+1}`. Post-selecting on `y_{2R} && y_{2R+1}` leaves the workspace in the coherent post-acceptance state `Π_adv U_A |ψ, 0^k⟩` of one forward pass, so any downstream circuit `gsB` on the `(n + m + k)`-qubit outer workspace satisfies the exact eigenbasis joint factorization `p * jointProb = mwAcceptProb * origJointProb` for arbitrary `R : ℕ` and `p ∈ [0, 1]` (`mw_eigenbasis_joint_factorization`). Because post-selection on `y_{2R} && y_{2R+1}` multiplies completeness by roughly `p / 2` (dropping completeness below `1 / 2`), `mwCodes` is a witness-preserving post-selected variant rather than standard Theorem 3.3 strong error reduction; `mw_eigenbasis_joint_measureProb_of_gap` and `mw_eigenbasis_joint_measureProb` give general `(a, b)` and `(9 / 10, 1 / 10)` specializations.

**Main definitions**

- `PaperLib.Computability.Quantum.mwAmpWire`, `PaperLib.Computability.Quantum.mwWidth`, `PaperLib.Computability.Quantum.mwPostCodes`, `PaperLib.Computability.Quantum.mwCodes`: post-selected output wire, register width, classical postprocessing, and gate codes of the `(2 * R + 1)`-pass witness-preserving post-selected Marriott–Watrous circuit.

**Main results**

- `PaperLib.Computability.Quantum.mwStrong_eigenbasis_measureProb`, `PaperLib.Computability.Quantum.mwStrong_amplification`: canonical Marriott–Watrous Theorem 3.3 strong in-place amplification on eigenbases and arbitrary unit witnesses.
- `PaperLib.Computability.Quantum.wellFormed_mwCodes`, `PaperLib.Computability.Quantum.computableInPolyTime_mwCodes`, `PaperLib.Computability.Quantum.mwHadCount_eq`: gate well-formedness, uniform polynomial-time generation, and Hadamard gate count of `mwCodes`.
- `PaperLib.Computability.Quantum.mw_eigenbasis_joint_factorization`: arbitrary-`R`, arbitrary-`p` exact spectral-eigenbasis formula and joint factorization `p * jointProb = mwAcceptProb * origJointProb`.
- `PaperLib.Computability.Quantum.mw_eigenbasis_joint_measureProb_of_gap`, `PaperLib.Computability.Quantum.mw_eigenbasis_joint_measureProb`: arbitrary-`R` general gap `(a, b)` bounds and downstream `(9 / 10, 1 / 10)` specialization at `R = 6 * (q + 1)`.

**Sources**: [Marriott & Watrous 2005](https://doi.org/10.1007/s00037-005-0194-x), *Quantum Arthur–Merlin games*


### Marriott–Watrous Jordan-Walk Rounds, Parity Distribution, and Majority Postprocessing

`PaperLib.Computability.Quantum.MarriottWatrous.Rounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/MarriottWatrous/Rounds.lean) · 43 public theorems · 15 definitions · 1,302 lines

This module provides the shared circuit and analytical foundation for Marriott–Watrous in-place quantum amplification (Marriott and Watrous 2005, Section 3.2, Theorem 3.3) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Circuit building blocks**: wire layout (`mwScratchBase`, `mwRecBase`, `mwRecWire`, `mwAgreeBase`, `mwAgreeWire`, `mwCounterBase`, `mwMajWire`, `mwPostBase`), single-round forward-backward codes (`mwRoundCodes`), reversible agreement+majority postprocessing (`mwMajPostCodes`), and the canonical `R`-round strong amplification circuit (`mwStrongCodes`), with well-formedness, Hadamard counts, and polynomial-time uniformity.
2. **Parity Markov walk and sharp arbitrary-`R` probability bounds**: `bernProb`, `walkEnd`, `recBitsOfAgree`, exact signed-parity identity `sum_walkEnd_true_bernProb`, sharp exponential-moment majority tail bound `mw_majority_tail_le` (`(4 * p * (1 - p)) ^ R`, specializing to `(8 / 9) ^ R` at `p = 1 / 3` and `p = 2 / 3`), general majority bounds `mw_majority_probability_bounds`, and post-selected parity-walk bounds `mw_probability_bounds`.
3. **Coherent round evolution and classical postprocessing semantics**: `mwRecConfig`, `mw_rounds_state` (for arbitrary `j ≤ R` and width `W ≥ mwPostBase m k R`), and `readBit_classicalRun_mwMajPostCodes`.

**Main definitions**

- `PaperLib.Computability.Quantum.mwPostBase`, `PaperLib.Computability.Quantum.mwMajWire`, `PaperLib.Computability.Quantum.mwRoundCodes`, `PaperLib.Computability.Quantum.mwMajPostCodes`, `PaperLib.Computability.Quantum.mwStrongCodes`: register layout and gate codes of the canonical `R`-round Marriott–Watrous circuit.
- `PaperLib.Computability.Quantum.bernProb`, `PaperLib.Computability.Quantum.walkEnd`, `PaperLib.Computability.Quantum.recBitsOfAgree`, `PaperLib.Computability.Quantum.mwRecConfig`: Bernoulli weights, parity Markov walk, recorded-bit reconstruction, and record configurations.

**Main results**

- `PaperLib.Computability.Quantum.wellFormed_mwStrongCodes`, `PaperLib.Computability.Quantum.computableInPolyTime_mwStrongCodes`, `PaperLib.Computability.Quantum.mwStrongHadCount_eq`: gate well-formedness, polynomial-time uniformity, and Hadamard count `2 * R * hadamardCount gsA`.
- `PaperLib.Computability.Quantum.mw_majority_tail_le`, `PaperLib.Computability.Quantum.mw_majority_probability_bounds`, `PaperLib.Computability.Quantum.mw_probability_bounds`: arbitrary-`R` exponential-moment tail bounds for general completeness and soundness parameters.
- `PaperLib.Computability.Quantum.mw_rounds_state`, `PaperLib.Computability.Quantum.readBit_classicalRun_mwMajPostCodes`: coherent `j`-round Jordan-walk state decomposition and reversible majority postprocessing semantics.

**Sources**: [Marriott & Watrous 2005](https://doi.org/10.1007/s00037-005-0194-x), *Quantum Arthur–Merlin games*


### Multi-Target Quantum Search, Binary-Prefix Minimum Finding, and QRAM Query Bounds

`PaperLib.Computability.Quantum.MinimumSearch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/MinimumSearch.lean) · 29 public theorems · 10 definitions · 794 lines

This module develops reusable quantum query-complexity results for multi-solution Grover search, most-significant-bit (MSB) binary-prefix minimum finding over unsigned `m`-bit registers, and quantum random access memory (QRAM) oracle lower bounds, proved unconditionally under standard Lean axioms:

1. **Zero-solution invariance and arbitrary-multiplicity Grover bounds**: on the all-false predicate `fun _ ↦ false`, Grover's iteration leaves the uniform superposition `Cslib.Quantum.uniform N` invariant at every step `k`; for any predicate `x : Fin N → Bool` with `t = weight x ≥ 1`, choosing `groverOptIter N t = ⌊π / (4 * searchAngle N t)⌋₊ ≤ (π / 4) * √(N / t)` queries yields measurement probability at least `max (1 - t / N) (1 / 2)` on the marked set across the entire range `1 ≤ t ≤ N`.
2. **Unsigned MSB-prefix interval calculus**: extracting the `k` most significant bits `msbPrefix k hk w` of an `m`-bit word `w : BitString m` corresponds under `BitString.equivFin` to integer division by `2 ^ (m - k)`, partitioning `{0, …, 2 ^ m - 1}` into dyadic intervals `[p * 2 ^ (m - k), (p + 1) * 2 ^ (m - k))` refined by `Fin.cons false p` and `Fin.cons true p`.
3. **Amplified one-sided quantum `OR` and adaptive binary-prefix minimum search**: repeating the one-sided check stage `Cslib.Quantum.orStage N` `R` times yields zero false positives when no item matches a candidate prefix and false-negative probability at most `(9 / 16) ^ R` when at least one item matches. Chaining `b ≤ m` adaptive MSB-prefix stages from an upper bound `< 2 ^ b` finds the exact minimum value `minWord y` with probability at least `(1 - (9 / 16) ^ R) ^ b` using `4 * b * R * (⌊√N⌋ + 1)` phase queries.
4. **QRAM phase kickback and `Ω(√N)` query lower bound**: conjugating an ancilla-flipping predicate gate initialized in `|-⟩` by the involutive XOR QRAM oracle `valueOracle addStep y` implements `phaseOracle` on the address register in two QRAM calls, while Nayak–Wu order-statistics reductions imply `√|ι| + √(|ι| - 1) ≤ 288 * T` for any bounded-error `T`-query QRAM minimum finder on `|ι| ≥ 4` addresses and `m ≥ 1` data bits.

**Main definitions**

- `PaperLib.Quantum.groverOptIter`: optimal Grover iteration count `⌊π / (4 * searchAngle N t)⌋₊`.
- `PaperLib.Quantum.msbPrefix`: the `k` most significant bits of an `m`-bit `Cslib.BitString`.
- `PaperLib.Quantum.minWord`: exact minimum `BitString m` of a nonempty table `y : ι → BitString m`.
- `PaperLib.Quantum.quantumOrOncePMF`, `PaperLib.Quantum.quantumOrAmpPMF`: single-stage and `R`-fold amplified one-sided quantum `OR` distributions.
- `PaperLib.Quantum.quantumPrefixRefinePMF`, `PaperLib.Quantum.quantumMinWordPMF`: adaptive binary-prefix quantum minimum-finding outcome distributions.
- `PaperLib.Quantum.ketMinus`: phase-kickback ancilla state `(|false⟩ - |true⟩) / √2`.
- `PaperLib.Quantum.IsMinUnsignedValue`: decidable predicate characterizing the unsigned minimum of a `BitString m` table.

**Main results**

- `PaperLib.Quantum.run_grover_false`: zero-target stationarity of Grover's iteration.
- `PaperLib.Quantum.grover_of_weight_success`: `O(√(N / t))` query bound and universal `≥ 1 / 2` (plus `≥ 1 - t / N`) success guarantee for arbitrary marked count `1 ≤ t ≤ N`.
- `PaperLib.Quantum.val_equivFin_msbPrefix`, `PaperLib.Quantum.msbPrefix_eq_iff_interval`: dyadic division and interval characterizations of `msbPrefix`.
- `PaperLib.Quantum.quantumOrAmpPMF_false_of_forall_false`, `PaperLib.Quantum.quantumOrAmpPMF_true_ge`: exact one-sided error bounds `(9 / 16) ^ R`.
- `PaperLib.Quantum.quantumMinWordPMF_minWord_ge`: end-to-end `(1 - (9 / 16) ^ R) ^ b` success probability of `b`-stage adaptive quantum binary-prefix minimum search.
- `PaperLib.Quantum.qram_minimum_query_lower_bound`: `Ω(√N)` QRAM query lower bound for minimum finding via `Cslib.Quantum.kthSmallest_involution_lower_bound`.

**Sources**: [Giovannetti, Lloyd & Maccone 2008](https://doi.org/10.1103/physrevlett.100.160501), *Quantum Random Access Memory*; [Grover 1996](https://doi.org/10.1145/237814.237866), *A fast quantum mechanical algorithm for database search*; [Nayak & Wu 1999](https://doi.org/10.1145/301250.301349), *The quantum query complexity of approximating the median and related statistics*; [Boyer, Brassard, Høyer & Tapp 1998](https://doi.org/10.1002/(sici)1521-3978(199806)46:4/5<493::aid-prop493>3.0.co;2-p), *Tight Bounds on Quantum Searching*


### Quantum No-Cloning, No-Telegraphing, and Approximate Projective Measurements

`PaperLib.Computability.Quantum.NoTelegraphing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/NoTelegraphing.lean) · 27 public theorems · 10 definitions · 1,059 lines

This module develops finite-dimensional completely positive trace-preserving (CPTP) Kraus channels, entanglement-free measure-and-prepare (telegraphing) protocols, pure-state overlap fidelity, the approximate projective measurement transfer inequality, quantitative reductions from telegraphing to cloning and classical-advice state preparation, and the exact equivalence between perfect cloning, perfect telegraphing, and ray-orthogonality of pure-state families in `namespace PaperLib.Computability.Quantum`. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Computability.Quantum.KrausChannel`: finite Kraus CPTP quantum channel from `ℂ^ι` to `ℂ^κ`, with evaluation `KrausChannel.eval` and identity channel `KrausChannel.id`.
- `PaperLib.Computability.Quantum.pureFidelity`: pure-state overlap `Re Tr(|ψ⟩⟨ψ| ρ)`.
- `PaperLib.Computability.Quantum.TelegraphProtocol`: entanglement-free measure-and-prepare protocol consisting of a finite-outcome POVM and prepared density matrices, with output map `TelegraphProtocol.outputState` and induced two-copy CPTP Kraus channel `TelegraphProtocol.toCloneChannel`.
- `PaperLib.Computability.Quantum.cloneFidelity`, `PaperLib.Computability.Quantum.telegraphFidelity`: pure-state two-copy cloning fidelity and telegraphing fidelity.
- `PaperLib.Computability.Quantum.IsRayOrthogonalFamily`: pure-state family whose pairwise squared inner products all lie in `{0, 1}`.

**Main results**

- `PaperLib.Computability.Quantum.KrausChannel.posSemidef_eval`, `PaperLib.Computability.Quantum.KrausChannel.trace_eval`, `PaperLib.Computability.Quantum.KrausChannel.isDensityMatrix_eval`: CPTP channels preserve positive semidefiniteness, trace, and density matrices.
- `PaperLib.Computability.Quantum.pureFidelity_nonneg`, `PaperLib.Computability.Quantum.pureFidelity_le_one`, `PaperLib.Computability.Quantum.pureFidelity_pureState`, `PaperLib.Computability.Quantum.pureFidelity_eq_one_iff`, `PaperLib.Computability.Quantum.pureFidelity_kronecker`: positivity, normalization, definiteness, and Kronecker multiplicativity of pure-state overlap fidelity.
- `PaperLib.Computability.Quantum.trace_proj_mul_ge_of_pureFidelity`: projective measurement transfer inequality `Re Tr(Π ρ) ≥ p₁ p₂ - 2 √((1 - p₁)(1 - p₂))` for a mixed approximation `ρ` to a pure state `|ψ⟩`.
- `PaperLib.Computability.Quantum.telegraph_sq_le_cloneFidelity`, `PaperLib.Computability.Quantum.four_div_twenty_seven_mul_pow_three_le_cloneFidelity`, `PaperLib.Computability.Quantum.exists_message_pureFidelity_ge_of_telegraphFidelity`: quantitative reductions from telegraphing fidelity to two-copy cloning fidelity and classical advice preparation.
- `PaperLib.Computability.Quantum.isRayOrthogonalFamily_of_perfect_clone`, `PaperLib.Computability.Quantum.isRayOrthogonalFamily_of_perfect_telegraph`, `PaperLib.Computability.Quantum.perfect_clone_iff_isRayOrthogonalFamily`, `PaperLib.Computability.Quantum.perfect_telegraph_iff_isRayOrthogonalFamily`, `PaperLib.Computability.Quantum.perfect_telegraph_iff_perfect_clone`: equivalence of perfect cloning, perfect telegraphing, and ray-orthogonality for pure-state families.

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; [Werner 1998](https://doi.org/10.1103/physreva.58.1827), *Optimal cloning of pure states*; [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information. 10th Anniversary Edition*


### Universal Simulation of Polynomial-Size Quantum Advice Circuits in `BQP/qpoly`

`PaperLib.Computability.Quantum.NonuniformCircuit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/NonuniformCircuit.lean) · 2 public theorems · 0 definitions · 1,151 lines

This module combines active-wire and Schmidt purification compression (`WireCompression`) with single-qubit Hadamard-catalyst controlled gate simulation (`CatalystGate`) to prove that every language decided by fixed-degree polynomial-size nonuniform Hadamard–Toffoli circuits with length-dependent quantum advice belongs to uniform `BQPQPoly` (`QuantumAdviceSIZEEventually_pow_subset_BQPQPoly`). All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.Computability.Quantum.QuantumAdviceSIZEEventually_pow_subset_BQPQPoly`: for every fixed `k : ℕ`, `QuantumAdviceSIZEEventually (fun n ↦ n ^ k) ⊆ BQPQPoly`.
- `PaperLib.Computability.Quantum.QuantumAdviceSIZE_pow_subset_BQPQPoly`: for every fixed `k : ℕ`, `QuantumAdviceSIZE (fun n ↦ n ^ k) ⊆ BQPQPoly`.

**Sources**: [Aaronson 2006](https://doi.org/10.1109/ccc.2006.32), *Oracles Are Subtle But Not Malicious*


### Oblivious Two-Stage Quantum Proof Classes (`YQP`, `YQP*`, and `YQP*/poly`)

`PaperLib.Computability.Quantum.ObliviousQMA` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/ObliviousQMA.lean) · 41 public theorems · 24 definitions · 1,440 lines

This module formalizes uniform two-stage quantum verification protocols with an intermediate single-qubit advice-testing measurement (`TwoStageQuantumFamily`), defining the untrusted-advice / oblivious-proof classes `YQP` and `YQPStar` (`YQP*`) introduced by Aaronson (2007) and refined by Aaronson and Drucker (2014), together with the classical-advice extension `YQPStarPoly` (`YQP*/poly`).

**Main definitions**

- `PaperLib.Computability.Quantum.TwoStageQuantumFamily`: polynomial-time uniform two-stage Hadamard–Toffoli circuit family with designated `advWire` and `outWire`.
- `PaperLib.Computability.Quantum.TwoStageQuantumFamily.IsInputObliviousStage1`: Stage-1 gates and `advWire` act only on wires `≥ n`.
- `PaperLib.Computability.Quantum.TwoStageQuantumFamily.IsYQPVerifier`: mixed-state completeness (`≥ 9/10`) and conditional soundness (`advProb ≥ 1/10 → condOutProb ≥ 9/10`).
- `PaperLib.Computability.Quantum.YQP`, `PaperLib.Computability.Quantum.YQPStar`: untrusted quantum advice classes `YQP` and `YQP*`.
- `PaperLib.Computability.Quantum.ClassicalAdviceTwoStageFamily`, `PaperLib.Computability.Quantum.YQPStarPoly`: two-stage protocols with polynomial-length classical advice (`YQP*/poly`).

**Main results**

- `PaperLib.Computability.Quantum.TwoStageQuantumFamily.advProbAt_eq_of_isInputObliviousStage1`: when Stage 1 is input-oblivious, `E[b_adv]` is independent of the `n`-bit input `x`.
- `PaperLib.Computability.Quantum.BQP_subset_YQPStar`: `BQP ⊆ YQP*`.
- `PaperLib.Computability.Quantum.YQPStar_subset_YQP`: `YQP* ⊆ YQP`.
- `PaperLib.Computability.Quantum.YQP_subset_QMA`: `YQP ⊆ QMA`.
- `PaperLib.Computability.Quantum.YQP_subset_BQPQPoly`: `YQP ⊆ BQP/qpoly`.
- `PaperLib.Computability.Quantum.YQPStar_subset_YQPStarPoly`, `PaperLib.Computability.Quantum.YQPStarPoly_subset_BQPQPoly`: `YQP* ⊆ YQP*/poly ⊆ BQP/qpoly`.

**Sources**: [Aaronson 2007](https://doi.org/10.1098/rspa.2007.0113), *The learnability of quantum states*; [Aaronson & Drucker 2014](https://doi.org/10.1137/110856939), *A Full Characterization of Quantum Advice*


### Quantum Circuits with Classical Boolean Oracles and Relativized EQP and BQP

`PaperLib.Computability.Quantum.OracleCircuit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/OracleCircuit.lean) · 34 public theorems · 17 definitions · 642 lines

This module defines polynomial-time uniform families of quantum circuits with coherent XOR queries to a classical Boolean oracle `O : List Bool → Bool`, over the finite exact-inverse gate set consisting of the Hadamard, NOT, CNOT, and Toffoli gates (`Cslib.Quantum.GateCode`), together with the relativized complexity classes `EQPWithOracle` and `BQPWithOracle`.

**Main definitions**

- `PaperLib.Quantum.BooleanOracleGateCode`: elementary `GateCode` gates and variable-length coherent XOR oracle query instructions.
- `PaperLib.Quantum.BooleanOracleCircuit`: lists of `BooleanOracleGateCode` instructions, with `toCircuit`, `queryCount`, and `gateCount`.
- `PaperLib.Quantum.UniformBooleanOracleCircuitFamily`: polynomial-time uniform families of well-formed quantum oracle circuits.
- `PaperLib.Complexity.EQPWithOracle`, `PaperLib.Complexity.BQPWithOracle`: exact and bounded-error quantum polynomial time relative to a classical Boolean oracle.

**Main results**

- `PaperLib.Quantum.BooleanOracleGateCode.eval_toPlacedGate?_query_ket`: semantics of a coherent XOR query on computational basis states.
- `PaperLib.Quantum.BooleanOracleGateCode.eval_phaseQuery_ket`: phase-kickback implementation of a phase query using one XOR query and a `|−⟩` ancilla.
- `PaperLib.Quantum.BooleanOracleCircuit.eval_reverse_eval`: reversing a well-formed circuit computes its exact inverse.
- `PaperLib.Complexity.EQPWithOracle_subset_BQPWithOracle`: `EQP^O ⊆ BQP^O`.
- `PaperLib.Complexity.compl_mem_EQPWithOracle`, `PaperLib.Complexity.compl_mem_BQPWithOracle`: closure of `EQP^O` and `BQP^O` under complement.

**Sources**: [Bernstein & Vazirani 1997](https://doi.org/10.1137/s0097539796300921), *Quantum complexity theory*; [Bennett 1973](https://doi.org/10.1147/rd.176.0525), *Logical Reversibility of Computation*; [Arora & Barak 2009](https://doi.org/10.1017/cbo9780511804090), *Computational Complexity: A Modern Approach*


### Reversible Polynomial-Time Subroutines, Product-State Amplification, and Gentle Telescoping

`PaperLib.Computability.Quantum.ReversibleFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/ReversibleFunction.lean) · 42 public theorems · 9 definitions · 1,335 lines

This module collects four reusable quantum-circuit primitives proved strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Product-state two-sided amplification** (`tensorPowerQubits`, `measureProb_qmaAmplify_tensorPower_ge`, `measureProb_qmaAmplify_tensorPower_le`): running Kitaev's `2 * R`-copy parallel majority circuit (`QMAAmplify.codes`) on the product witness `ψ^{⊗ (2 * R)}` amplifies both `≥ 2 / 3` completeness to `≥ 1 - (8 / 9) ^ R` and `≤ 1 / 3` soundness to `≤ (8 / 9) ^ R`.
2. **Gentle measurement and sequential telescoping** (`applySeq`, `norm_applySeq_sub_le`, `one_sub_two_mul_le_norm_sq_applySeq`, `norm_uncomputeProj_sub_sq`, `recordAndUncomputeCodes`, `eval_recordAndUncomputeCodes`, `recordBitsAndUncomputeCodes`, `eval_recordBitsAndUncomputeCodes`): bounding cumulative Hilbert-space disturbance of sequential projected-and-uncomputed quantum queries by the sum of square roots of their single-query error probabilities.
3. **Clean uncomputed reversible compilation of polynomial-time functions** (`cleanRevCodes`, `exists_cleanReversibleFamily`, `relabelGate`): compiling any polynomial-time multi-output function `F : α × List Bool → List Bool` into a uniform classical `NOT`/`CNOT`/`Toffoli` circuit that XORs `F(a, x)` into a designated output block while leaving inputs unchanged and restoring all ancilla wires to `false`.
4. **Controlled Fredkin block swaps** (`fredkinSwapCodes`, `fredkinBlockCodes`, `readBit_classicalRun_fredkinBlockCodes`): swapping two `L`-qubit blocks controlled on a classical wire using `3 * L` classical gates.

**Main definitions**

- `PaperLib.Computability.Quantum.tensorPowerQubits`: `k`-fold tensor power of a pure `m`-qubit state aligned with `BitString.blocksEquiv`.
- `PaperLib.Computability.Quantum.applySeq`: left-to-right sequential application of a list of linear operators.
- `PaperLib.Computability.Quantum.uncomputeProj`: uncomputed projective operator `U† ∘ Π_P ∘ U`.
- `PaperLib.Computability.Quantum.recordAndUncomputeCodes`, `PaperLib.Computability.Quantum.recordBitsAndUncomputeCodes`: CNOT-copy-and-uncompute wrappers around a unitary circuit block.
- `PaperLib.Computability.Quantum.cleanRevCodes`: uncomputed reversible realization of a De Morgan Boolean circuit code.
- `PaperLib.Computability.Quantum.relabelGate`: wire relabeling on `GateCode`.
- `PaperLib.Computability.Quantum.fredkinSwapCodes`, `PaperLib.Computability.Quantum.fredkinBlockCodes`: classically controlled swap of single qubits and contiguous `L`-qubit registers.

**Main results**

- `PaperLib.Computability.Quantum.measureProb_qmaAmplify_tensorPower_ge`, `PaperLib.Computability.Quantum.measureProb_qmaAmplify_tensorPower_le`: two-sided exponential amplification for product advice states.
- `PaperLib.Computability.Quantum.norm_applySeq_sub_le`, `PaperLib.Computability.Quantum.one_sub_two_mul_le_norm_sq_applySeq`, `PaperLib.Computability.Quantum.eval_recordAndUncomputeCodes`, `PaperLib.Computability.Quantum.eval_recordBitsAndUncomputeCodes`: sequential gentle measurement and uncomputation telescoping bounds.
- `PaperLib.Computability.Quantum.exists_cleanReversibleFamily`: uniform polynomial-time clean reversible compilation of any polynomial-time bitstring function family.
- `PaperLib.Computability.Quantum.readBit_classicalRun_fredkinBlockCodes`: exact action of controlled block swaps on computational basis states.

**Sources**: [Winter 1999](https://doi.org/10.1109/18.796385), *Coding theorem and strong converse for quantum channels*; [Bennett 1973](https://doi.org/10.1147/rd.176.0525), *Logical Reversibility of Computation*


### Polynomial-Length Solovay–Kitaev Synthesis on `SU(2)`

`PaperLib.Computability.Quantum.SU2Synthesis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/SU2Synthesis.lean) · 20 public theorems · 20 definitions · 1,185 lines

This module establishes the general Solovay–Kitaev commutator perturbation inequality and polynomial-length synthesis (`O((max 1 (1 / ε)) ^ 3)`) on `PaperLib.Quantum.UnitQuat` for any dense symmetric generating family, together with a concrete two-generator instantiation (`su2GenC`, `su2GenD`) with `cos(θ / 2) = 1 / 4`, under standard Lean axioms.

**Main definitions**

- `PaperLib.Quantum.evalWord`, `PaperLib.Quantum.invWord`: word evaluation and formal word inversion over an arbitrary generating family `gen : ι → UnitQuat`.
- `PaperLib.Quantum.su2GenC`, `PaperLib.Quantum.su2GenD`: concrete `UnitQuat` generators with `x0 = 1 / 4` and axes `(-√3 / 4, ±√3 / 4, 3 / 4)`.
- `PaperLib.Quantum.su2GenStep`, `PaperLib.Quantum.evalSU2Word`, `PaperLib.Quantum.invSU2Word`: word evaluation and inversion over `{su2GenC, su2GenC⁻¹, su2GenD, su2GenD⁻¹}`.

**Main results**

- `PaperLib.Quantum.qdist_commutator_le`, `PaperLib.Quantum.qdist_commutator_le_half`: quantitative commutator perturbation and error-halving bounds on `UnitQuat`.
- `PaperLib.Quantum.exists_word_net`, `PaperLib.Quantum.exists_word_level`, `PaperLib.Quantum.exists_word_approx`, `PaperLib.Quantum.exists_symm_word_approx`: uniform finite-length nets, level-`r` commutator boosting, and `O((max 1 (1 / ε)) ^ 3)` Solovay–Kitaev synthesis for any dense symmetric generating family or set.
- `PaperLib.Quantum.evalSU2Word_append`, `PaperLib.Quantum.evalSU2Word_invSU2Word`, `PaperLib.Quantum.exists_su2Word_approx`: instantiation to `{su2GenC, su2GenD}` at precision `1 / (k + 1)` with word length `≤ C₀ * (k + 1) ^ 3`.

**Sources**: [Kitaev 1997](https://doi.org/10.1070/rm1997v052n06abeh002155), *Quantum computations: algorithms and error correction*; [Dawson & Nielsen 2006](https://doi.org/10.26421/qic6.1-6), *The Solovay-Kitaev algorithm*


### Two-Register Tensor Products and Multi-Qubit Operator Locality

`PaperLib.Computability.Quantum.TensorLocality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/TensorLocality.lean) · 66 public theorems · 11 definitions · 861 lines

This module develops two-register tensor product states and operators (`PaperLib.Quantum.tensorState`, `PaperLib.Quantum.tensorOp`), subset supports (`PaperLib.Quantum.ActsOn`), `k`-locality (`PaperLib.Quantum.IsLocalOp`, `PaperLib.Quantum.IsLocalUnitary`), and Hamming-distance matrix-element orthogonality on `Cslib.Quantum.Qubits n` under standard Lean axioms.

**Main definitions**

- `PaperLib.Quantum.splitLeft`, `PaperLib.Quantum.splitRight`, `PaperLib.Quantum.appendBits`: two-register bitstring splitting and concatenation.
- `PaperLib.Quantum.tensorState`, `PaperLib.Quantum.tensorOp`: two-register tensor product states and operators on `Qubits (n + m)`.
- `PaperLib.Quantum.ActsOn`, `PaperLib.Quantum.IsLocalOp`, `PaperLib.Quantum.IsLocalUnitary`: subset support, `k`-locality, and `k`-local unitaries.

**Main results**

- `PaperLib.Quantum.tensorOp_isPositive`, `PaperLib.Quantum.tensorOp_ge_smul_of_isPositive`: Loewner positivity and lower bounds for two-register tensor products.
- `PaperLib.Quantum.actsOn_commute_of_disjoint`: operators on disjoint qubit subsets commute.
- `PaperLib.Quantum.inner_ket_eq_zero_of_isLocalOp_of_hamming_gt`: Hamming-distance matrix-element orthogonality for `k`-local operators.

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information. 10th Anniversary Edition*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*


### Family-Orthogonality, Operator Trajectories, Small Projection, and Traversal Lemmas

`PaperLib.Computability.Quantum.Traversal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/Traversal.lean) · 26 public theorems · 8 definitions · 741 lines

This module develops Hilbert-space traversal bounds against sequences of linear isometries (such as local quantum gates) under standard Lean axioms:

1. Family-orthogonality of vectors and subspaces relative to a set `𝒢` of linear endomorphisms (`PaperLib.Quantum.IsOrthogonalRel`, `PaperLib.Quantum.IsSubspaceOrthogonalRel`), including adjoint symmetry and orthogonal-projection annihilation.
2. Iterated operator trajectories (`PaperLib.Quantum.applySeq`) and composed operator products (`PaperLib.Quantum.compSeq`), with norm preservation along isometric steps.
3. Orthogonal-projection identities for orthogonal subspaces `S ⊥ T` and nested subspaces `S, T ≤ U` using `Submodule.starProjection`.
4. The Small Projection Lemma (`PaperLib.Quantum.small_projection_lemma`, `PaperLib.Quantum.small_projection_lemma_of_id_mem`) and Modified Traversal Lemma (`PaperLib.Quantum.modified_traversal_linear_bound`, `PaperLib.Quantum.modified_traversal_lemma`).

**Main definitions**

- `PaperLib.Quantum.IsOrthogonalRel`: vector orthogonality relative to an operator family `𝒢`.
- `PaperLib.Quantum.IsSubspaceOrthogonalRel`: subspace orthogonality relative to `𝒢`.
- `PaperLib.Quantum.applySeq`: iterated trajectory `ψ₀, U₀ ψ₀, …, U_{m-1} ⋯ U₀ ψ₀`.
- `PaperLib.Quantum.compSeq`: composed linear operator `U_{m-1} ∘ₗ ⋯ ∘ₗ U₀`.

**Main results**

- `PaperLib.Quantum.IsSubspaceOrthogonalRel.starProjection_comp_starProjection`: `Π_T (U (Π_S v))` vanishes whenever `T` is `𝒢`-orthogonal to `S` and `U ∈ 𝒢`.
- `PaperLib.Quantum.small_projection_lemma`: bounds `‖Π_T ψ_i‖ ≤ i * ζ` and `1 - (i + 1) * ζ ≤ ‖Π_S ψ_i‖` when intermediate leakage outside `S ⊕ T` is at most `ζ`.
- `PaperLib.Quantum.modified_traversal_linear_bound`: linear traversal lower bound `1 - ε ≤ m * √(2 * (m + 1) * δ + ζ)`.
- `PaperLib.Quantum.modified_traversal_lemma`: squared traversal lower bound for `ε ≤ 1`.

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information. 10th Anniversary Edition*


### Sleator–Weinfurter Toffoli Decomposition and Two-Qubit Elementary Gates

`PaperLib.Computability.Quantum.TwoQubitGates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/TwoQubitGates.lean) · 58 public theorems · 21 definitions · 1,489 lines

This module establishes two foundational two-qubit building blocks on `Cslib.Quantum.Qubits n` under standard Lean axioms:

1. **Sleator–Weinfurter Five-Gate Two-Local Toffoli Decomposition**: the three-qubit Toffoli gate `toffoliThreeOp` factors into five lifted two-qubit unitaries (`Λ(V)`, `CNOT`, `Λ(V†)`, `CNOT`, `Λ(V)` with `V = ((1 + i) / 2) I + ((1 - i) / 2) X`).
2. **Seven-Element Two-Qubit Elementary Gate Alphabet**: `TwoQubitElemGate` realizes `{I, CS, CS⁻¹, (H ⊗ H) CS (H ⊗ H), (H ⊗ H) CS⁻¹ (H ⊗ H), Z ⊗ I, I ⊗ Z}` on `Qubits 2` via well-formed `PhaseGateCode`s and embeds `PaperLib.Quantum.evalSU2Word` isometrically on the two-dimensional subspace `span{twoQubitBasisE 0, twoQubitBasisE 1}` while fixing its orthogonal complement `span{twoQubitBasisE 2, twoQubitBasisE 3}`.

**Main definitions**

- `PaperLib.Quantum.ctrlSqrtNotOp`, `PaperLib.Quantum.ctrlSqrtNotAdjOp`, `PaperLib.Quantum.cnotTwoOp`, `PaperLib.Quantum.toffoliThreeOp`, `PaperLib.Quantum.wirePair3`: controlled-`√X`, controlled-`√X†`, `CNOT`, three-qubit Toffoli, and two-wire embeddings.
- `PaperLib.Quantum.TwoQubitElemGate`, `PaperLib.Quantum.elemGatesToPhaseCodes`, `PaperLib.Quantum.evalTwoQubitElemGates`: seven-element two-qubit gate alphabet and evaluation.
- `PaperLib.Quantum.twoQubitBasisE`, `PaperLib.Quantum.matTwoQubitE`, `PaperLib.Quantum.embedTwoQubitV2`, `PaperLib.Quantum.su2WordToElemGates`: orthonormal basis `{e'₀, e'₁, e'₂, e'₃}`, matrix representation, `SU(2)` subspace embedding, and word compiler.

**Main results**

- `PaperLib.Quantum.toffoliThreeOp_eq_five_twoLocal`: exact five-gate two-local factorization of `toffoliThreeOp` on `Qubits 3`.
- `PaperLib.Quantum.opNorm_embedTwoQubitV2_sub_le`: operator-norm distance bound `opNorm (embedTwoQubitV2 u - embedTwoQubitV2 v) ≤ u.qdist v`.
- `PaperLib.Quantum.evalTwoQubitElemGates_su2Word`: `su2WordToElemGates w` evaluates to `embedTwoQubitV2 (evalSU2Word w)`.

**Sources**: [Kitaev 1997](https://doi.org/10.1070/rm1997v052n06abeh002155), *Quantum computations: algorithms and error correction*; [Barenco, Bennett, Cleve et al. 1995](https://doi.org/10.1103/physreva.52.3457), *Elementary gates for quantum computation*


### Unit Quaternions, `SU(2)` Matrix Isomorphism, `SO(3)` Action, and Balanced Commutator

`PaperLib.Computability.Quantum.UnitQuaternion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/UnitQuaternion.lean) · 48 public theorems · 12 definitions · 1,011 lines

This module formalizes the unit-quaternion group `PaperLib.Quantum.UnitQuat` (`S³ ⊂ ℝ⁴`), its bi-invariant Euclidean metric `qdist`, its isometric isomorphism `toMat` onto `2 × 2` complex unitary matrices of determinant `1` (`SU(2)`), its double-cover `SO(3)` action `conjVec` on `ℝ³`, exact `Z-X-Z` Euler factorization, and the exact balanced group-commutator factorization `u = v * w * v⁻¹ * w⁻¹` for `u` near `1`, under standard Lean axioms.

**Main definitions**

- `PaperLib.Quantum.UnitQuat`: unit quaternions `(x0, x1, x2, x3)` with `x0 ^ 2 + x1 ^ 2 + x2 ^ 2 + x3 ^ 2 = 1`.
- `PaperLib.Quantum.UnitQuat.qdist`, `PaperLib.Quantum.UnitQuat.qdistSq`: bi-invariant Euclidean distance and squared distance on `UnitQuat`.
- `PaperLib.Quantum.UnitQuat.toMat`: `2 × 2` complex matrix representation `[[x0 + i x3, x2 + i x1], [-x2 + i x1, x0 - i x3]]`.
- `PaperLib.Quantum.UnitQuat.rotAxis`, `PaperLib.Quantum.UnitQuat.conjVec`: axis-angle `SU(2)` rotations and adjoint `SO(3)` action on `ℝ × ℝ × ℝ`.

**Main results**

- `PaperLib.Quantum.UnitQuat.exists_of_unitary_det_one`: every `2 × 2` unitary matrix of determinant `1` arises from a `UnitQuat`.
- `PaperLib.Quantum.UnitQuat.norm_sq_sub_toMat_mulVec`: `toMat` is an exact operator-norm isometry with respect to `qdist`.
- `PaperLib.Quantum.UnitQuat.exists_conjVec_ortho_pair`: `SO(3)` frame transitivity on pairs of orthogonal unit vectors in `ℝ³`.
- `PaperLib.Quantum.UnitQuat.exists_euler_zxz`: exact `Z-X-Z` Euler factorization in `UnitQuat`.
- `PaperLib.Quantum.UnitQuat.exists_commutator`: exact balanced group-commutator factorization `u = v * w * v⁻¹ * w⁻¹` for `qdist u 1 ≤ 1` with `qdist v 1, qdist w 1 ≤ √(qdist u 1)`.

**Sources**: [Dawson & Nielsen 2006](https://doi.org/10.26421/qic6.1-6), *The Solovay-Kitaev algorithm*; [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information. 10th Anniversary Edition*


### Nonuniform Quantum Circuit Size Classes and Advice Wire Compression

`PaperLib.Computability.Quantum.WireCompression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/WireCompression.lean) · 9 public theorems · 9 definitions · 1,069 lines

This module defines nonuniform Hadamard–Toffoli circuit size classes with and without quantum advice (`QuantumSIZE`, `QuantumSIZEEventually`, `QuantumAdviceSIZE`, `QuantumAdviceSIZEEventually`) and proves active-wire and Schmidt purification compression (`exists_compressed_advice_circuit`), replacing any `S`-gate circuit on an arbitrarily wide register `W ≥ n + m` by an `S`-gate circuit on `n + 9 * S` qubits and a `6 * S`-qubit unit advice state with identical acceptance probability across all `n`-bit inputs. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Computability.Quantum.QuantumSIZE`, `PaperLib.Computability.Quantum.QuantumSIZEEventually`: nonuniform Hadamard–Toffoli circuit size classes.
- `PaperLib.Computability.Quantum.QuantumAdviceSIZE`, `PaperLib.Computability.Quantum.QuantumAdviceSIZEEventually`: nonuniform Hadamard–Toffoli circuit size classes with length-dependent quantum advice.

**Main results**

- `PaperLib.Computability.Quantum.QuantumSIZE_subset_QuantumAdviceSIZE`, `PaperLib.Computability.Quantum.QuantumSIZEEventually_subset_QuantumAdviceSIZEEventually`: inclusion of unassisted circuit classes into quantum-advice circuit classes.
- `PaperLib.Computability.Quantum.exists_compressed_advice_circuit`: active-wire and reduced density-matrix purification compression onto `n + 6 * S + 3 * S` qubits.

**Sources**: [Nielsen & Chuang 2010](https://doi.org/10.1017/cbo9780511976667), *Quantum Computation and Quantum Information. 10th Anniversary Edition*


### Quantum Witness Purification, Acceptance Operators, and Bell-Pair Preparation

`PaperLib.Computability.Quantum.WitnessPurification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Quantum/WitnessPurification.lean) · 20 public theorems · 9 definitions · 1,091 lines

This module formalizes positive acceptance operators `acceptOpOfCodes` for quantum verification circuits on an `m`-qubit witness register and `k`-qubit ancilla register, reversible ancilla-all-zero testing (`ancillaZeroCheckCodes`), two-dimensional Jordan invariant subspace transition identities (`jordan_round_identities`), and Bell-pair preparation of the maximally mixed witness state (`eprMixCodes`). All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Computability.Quantum.witEmb`, `PaperLib.Computability.Quantum.initEmb`, `PaperLib.Computability.Quantum.unembedInit`: initial witness embedding `|ψ⟩ ↦ |ψ⟩ ⊗ |0^k⟩` and its left-inverse projection.
- `PaperLib.Computability.Quantum.acceptMapOfCodes`, `PaperLib.Computability.Quantum.acceptOpOfCodes`: acceptance linear map `Π_adv ∘ U_A ∘ ι_0` and positive acceptance operator `Q = B† ∘ B`.
- `PaperLib.Computability.Quantum.ancillaZeroCheckCodes`: reversible NOT / prefix-Toffoli / uncompute ancilla-zero check.
- `PaperLib.Computability.Quantum.eprMixCodes`: Hadamard + CNOT Bell-pair preparation of `I / 2^m`.

**Main results**

- `PaperLib.Computability.Quantum.isPositive_acceptOpOfCodes`, `PaperLib.Computability.Quantum.re_inner_acceptOpOfCodes`: positivity and quadratic form of `acceptOpOfCodes`.
- `PaperLib.Computability.Quantum.classicalRun_ancillaZeroCheckCodes`: exact reversible semantics of `ancillaZeroCheckCodes`.
- `PaperLib.Computability.Quantum.jordan_round_identities`: two-dimensional Jordan subspace identities for unit eigenvectors of `acceptOpOfCodes`.
- `PaperLib.Computability.Quantum.measureProb_eprMixCodes_eq_avg_orthonormal`: uniform orthonormal basis averaging via `eprMixCodes`.

**Sources**: [Marriott & Watrous 2005](https://doi.org/10.1007/s00037-005-0194-x), *Quantum Arthur–Merlin games*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*


