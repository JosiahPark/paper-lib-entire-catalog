# Basis

Area `PaperLib.LinearAlgebra.Basis` of DeepMind's PaperLib: 11 modules, 538 public theorems, 75 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DiagonalTorus` | 22 | Weight Spaces of Weighted Bases, Laurent Character Bases, and Torus Annihilators |
| `DoubledOrientation` | 36 | Doubled Real Orientation and the Universal Shuffle Sign |
| `DysonDynamics/Dyadic` | 66 | Rank-One Dyadic State Projectors and Biorthonormal Spectral Decomposition |
| `DysonDynamics/Nonstationary` | 32 | Non-Stationary Dyson Preconditioning, Quantum Coriolis Force, and Heisenberg Evolution |
| `DysonDynamics/Stationary` | 64 | Stationary Dyson Preconditioning, Square-Root Factorization, and Quasi-Hermitian Observables |
| `MatrixLattice` | 30 | Matrix Column Lattices, Semilinear Basis Transport, and Coordinate-Sum Hyperplane Splittings |
| `PluckerGrassmannCauchyBinet/GrassmannPluckerBruhat` | 43 | Plücker Coordinates, Cauchy–Binet Expansion, Quadratic Relations, and Schubert RREF Cells |
| `PolarLattice` | 74 | Matrix Column Sublattices, Polar Values, Polar Boxes, and Lattice Index Counting |
| `RotaBasisConjecture` | 50 | Basis Families, Coordinate Matrix Constructions, and Rota's Basis Conjecture |
| `SubspaceComplement` | 44 | Subspace Complements, Basis Extensions, and Range Basis Lifts |
| `TorusDuality` | 77 | Laurent Split-Torus Characters, Dual Points, and Finite-Index Lattice Duality |

### Weight Spaces of Weighted Bases, Laurent Character Bases, and Torus Annihilators

`PaperLib.LinearAlgebra.Basis.DiagonalTorus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Basis/DiagonalTorus.lean) · 22 public theorems · 3 definitions · 567 lines

Let `R` be a commutative ring, let `κ` be a finite index set, and let `b : Basis ι R M` be an `R`-basis of an `R`-module `M` equipped with an integral weight map `wt : ι → κ → ℤ`. Each point `s : κ → Rˣ` of the split torus of rank `κ` acts on `M` via `TauCeti.basisWeightTorus b wt s`, scaling `b i` by the character value `TauCeti.torusCharacter s (wt i)`. Building on `TauCeti.LinearAlgebra.Basis.DiagonalTorus`, this module develops:

1. **Joint weight spaces and the Laurent character basis**:
- `PaperLib.LinearAlgebra.Basis.DiagonalTorus.torusWeightSpace`: the `R`-submodule of vectors on which every torus point `s : κ → Rˣ` acts by `TauCeti.torusCharacter s μ`, together with its membership characterization, coordinate-support sufficiency criterion, and containment of basis vectors of weight `μ`;
- `PaperLib.LinearAlgebra.Basis.DiagonalTorus.laurentCharBasis`: the `(κ → ℤ)`-indexed `K`-basis of the Laurent function subalgebra `TauCeti.laurentFunctions K κ` over an infinite field `K`, formed by `TauCeti.weightCharHom K μ`, together with its unit and multiplicative addition laws.
2. **Exact weight-space decomposition and torus-invariant subspaces over an infinite field**:
- coordinate vanishing outside the weight fiber (`repr_eq_zero_of_mem_torusWeightSpace`), exact coordinate-span identification (`torusWeightSpace_eq_span_image`), fiber-cardinality dimension formula (`finrank_torusWeightSpace_eq_card`), lattice independence (`iSupIndep_torusWeightSpace`), and internal direct-sum spanning (`iSup_torusWeightSpace_eq_top`);
- decomposition of torus-invariant subspaces `W ≤ V` into weight-space intersections (`eq_iSup_inf_torusWeightSpace_of_torus_invariant`), and basis-vector extraction when `wt` is injective (`self_mem_of_torus_invariant`, `eq_span_basis_of_torus_invariant`);
- private/example sharpness checks contrasting `ZMod 2` against `ℚ`.
3. **Lattice antitonicity and contravariant functoriality of torus annihilators**:
- behavior of `TauCeti.torusAnnihilator` on `⊥`, `⊤`, inclusions, binary joins, and arbitrary suprema (`torusAnnihilator_bot`, `torusAnnihilator_top`, `torusAnnihilator_antitone`, `torusAnnihilator_sup`, `torusAnnihilator_iSup`);
- preimage duality along `TauCeti.torusPointMap φ` (`comap_torusPointMap_torusAnnihilator`) and identification of `(torusPointMap φ).ker` with `torusAnnihilator (LinearMap.range φ)` (`ker_torusPointMap_eq_torusAnnihilator_range`).

**Main definitions**

- `PaperLib.LinearAlgebra.Basis.DiagonalTorus.torusWeightSpace`: joint weight submodule of a weighted basis over a commutative ring.
- `PaperLib.LinearAlgebra.Basis.DiagonalTorus.laurentCharBasis`: the character basis of `TauCeti.laurentFunctions K κ` over an infinite field `K`.

**Main results**

- `PaperLib.LinearAlgebra.Basis.DiagonalTorus.mem_torusWeightSpace_iff`, `PaperLib.LinearAlgebra.Basis.DiagonalTorus.mem_torusWeightSpace_of_repr_eq_zero`, `PaperLib.LinearAlgebra.Basis.DiagonalTorus.basis_mem_torusWeightSpace`, `PaperLib.LinearAlgebra.Basis.DiagonalTorus.span_basis_le_torusWeightSpace`, `PaperLib.LinearAlgebra.Basis.DiagonalTorus.iSup_torusWeightSpace_eq_top`: general weight-space characterizations and spanning over arbitrary commutative rings.
- `PaperLib.LinearAlgebra.Basis.DiagonalTorus.coe_laurentCharBasis_apply`, `PaperLib.LinearAlgebra.Basis.DiagonalTorus.laurentCharBasis_zero`, `PaperLib.LinearAlgebra.Basis.DiagonalTorus.laurentCharBasis_add`: evaluation and multiplicative structure of the Laurent character basis.
- `PaperLib.LinearAlgebra.Basis.DiagonalTorus.repr_eq_zero_of_mem_torusWeightSpace`, `PaperLib.LinearAlgebra.Basis.DiagonalTorus.torusWeightSpace_eq_span_image`, `PaperLib.LinearAlgebra.Basis.DiagonalTorus.finrank_torusWeightSpace_eq_card`, `PaperLib.LinearAlgebra.Basis.DiagonalTorus.iSupIndep_torusWeightSpace`, `PaperLib.LinearAlgebra.Basis.DiagonalTorus.eq_iSup_inf_torusWeightSpace_of_torus_invariant`, `PaperLib.LinearAlgebra.Basis.DiagonalTorus.self_mem_of_torus_invariant`, `PaperLib.LinearAlgebra.Basis.DiagonalTorus.eq_span_basis_of_torus_invariant`: coordinate decomposition, dimension formula, and invariant-subspace splitting over infinite fields.
- `PaperLib.LinearAlgebra.Basis.DiagonalTorus.torusAnnihilator_bot`, `PaperLib.LinearAlgebra.Basis.DiagonalTorus.torusAnnihilator_top`, `PaperLib.LinearAlgebra.Basis.DiagonalTorus.torusAnnihilator_antitone`, `PaperLib.LinearAlgebra.Basis.DiagonalTorus.torusAnnihilator_sup`, `PaperLib.LinearAlgebra.Basis.DiagonalTorus.torusAnnihilator_iSup`, `PaperLib.LinearAlgebra.Basis.DiagonalTorus.comap_torusPointMap_torusAnnihilator`, `PaperLib.LinearAlgebra.Basis.DiagonalTorus.ker_torusPointMap_eq_torusAnnihilator_range`: lattice duality and contravariant pullback laws for torus annihilators.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Doubled Real Orientation and the Universal Shuffle Sign

`PaperLib.LinearAlgebra.Basis.DoubledOrientation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Basis/DoubledOrientation.lean) · 36 public theorems · 4 definitions · 511 lines

Let `E` be a complex vector space equipped with a compatible real scalar structure (`IsScalarTower ℝ ℂ E`), and let `L ≤ E` be a maximal totally real subspace (`TauCeti.IsMaximalTotallyReal`). Every ordered real basis `b = (b₀, …, b_{n - 1})` of `L` is a complex basis `hL.complexBasis b` of `E`, and hence induces two natural ordered real bases of `E = L ⊕ i L`:

1. the **split** (concatenated) real basis `IsMaximalTotallyReal.splitRealBasis hL b = (b₀, …, b_{n - 1}, I • b₀, …, I • b_{n - 1})`, indexed via `Equiv.splitRealIndexEquiv n`;
2. the **interleaved** real basis `IsMaximalTotallyReal.interleavedRealBasis hL b = (b₀, I • b₀, …, b_{n - 1}, I • b_{n - 1})`, indexed via `TauCeti.complexRealIndexEquiv n`, which defines the canonical complex orientation `TauCeti.complexOrientation E`.

**Main declarations**

- `Equiv.splitRealIndexEquiv`: index equivalence `Fin n × Fin 2 ≃ Fin (2 * n)` sending `(i, 0) ↦ i` and `(i, 1) ↦ n + i`.
- `Equiv.Perm.doubledShufflePerm`: universal shuffle permutation on `Fin (2 * n)` sending `i ↦ 2 * i` and `n + i ↦ 2 * i + 1`.
- `Equiv.Perm.card_inversions_doubledShufflePerm`, `Equiv.Perm.sign_doubledShufflePerm`: exact inversion count `n * (n - 1) / 2` and permutation sign `(-1) ^ (n * (n - 1) / 2)` of `Equiv.Perm.doubledShufflePerm n`.
- `IsMaximalTotallyReal.splitRealBasis`, `IsMaximalTotallyReal.interleavedRealBasis`: the split and interleaved real bases of `E` induced by a real basis `b` of a maximal totally real subspace `L`.
- `IsMaximalTotallyReal.splitRealBasis_eq_interleavedRealBasis_reindex`, `IsMaximalTotallyReal.splitRealBasis_apply_eq_interleavedRealBasis`: comparison between the split and interleaved real bases via `Equiv.Perm.doubledShufflePerm n`.
- `IsMaximalTotallyReal.det_interleavedRealBasis_splitRealBasis`, `IsMaximalTotallyReal.det_splitRealBasis_interleavedRealBasis`: change-of-basis real determinant `(-1) ^ (n * (n - 1) / 2)`.
- `IsMaximalTotallyReal.orientation_interleavedRealBasis`, `IsMaximalTotallyReal.orientation_splitRealBasis`, `IsMaximalTotallyReal.orientation_splitRealBasis_eq_complexOrientation_iff`, `IsMaximalTotallyReal.orientation_splitRealBasis_eq_neg_complexOrientation_iff`, `IsMaximalTotallyReal.orientation_splitRealBasis_of_finrank_eq_zero`: exact orientation formulas and modulo-4 parity characterization.

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Rank-One Dyadic State Projectors and Biorthonormal Spectral Decomposition

`PaperLib.LinearAlgebra.Basis.DysonDynamics.Dyadic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Basis/DysonDynamics/Dyadic.lean) · 66 public theorems · 4 definitions · 1,446 lines

Operator-theoretic infrastructure for rank-one outer-product dyads, metric-adapted dyadic state projectors, Liouville–von Neumann commutator evolution, $\Theta$-biorthonormal bases, resolutions of the identity, and spectral decompositions of $\Theta$-quasi-Hermitian observables on complex Hilbert spaces:

1. **Algebraic calculus of outer-product dyads**: composition, left/right operator action, adjoints, cyclic trace identities, and faithfulness of $\mathrm{tr}(M^\dagger M) = 0 \iff M = 0$.
2. **Rank-one dyadic state projectors**: oblique rank-one projector $\pi_\psi = \frac{|\psi\rangle\langle\!\langle \psi|}{\langle\!\langle \psi | \psi \rangle}$, idempotence, $\Theta$-orthogonal kernel, unit trace, $\Theta$-quasi-Hermiticity, expectation trace identity, and Dyson conjugation to the physical orthogonal projector.
3. **Liouville–von Neumann commutator evolution and uniqueness**: differentiation of rank-one dyad curves, $\mathrm{i}\dot{\pi}_\psi(t) = [G(t), \pi_\psi(t)]$, uniqueness via the Hilbert–Schmidt norm, and invariance of stationary eigenstate projectors.
4. **Metric-biorthonormal bases and completeness**: biorthonormal bases, coordinate expansions, resolutions of the identity, dyadic decompositions of $\Theta$ and $\Theta^{-1}$, and pullback of orthonormal bases along Dyson maps.
5. **Biorthonormal spectral decomposition and comoving eigenbases**: existence of biorthonormal eigenbases, biorthonormal orthogonality of distinct eigenspaces, spectral projector expansions, Parseval and expectation identities, and Coriolis evolution of comoving eigenbases.

**Main definitions**

- `PaperLib.ContinuousLinearMap.dysonProjector`, `PaperLib.ContinuousLinearMap.IsBiorthonormal`, `PaperLib.ContinuousLinearMap.IsBiorthonormal.basis`, `PaperLib.ContinuousLinearMap.IsBiorthonormal.doubleKetBasis`.

**Main results**

- `PaperLib.ContinuousLinearMap.rankOne_comp_rankOne`, `PaperLib.ContinuousLinearMap.trace_comp_comm`, `PaperLib.ContinuousLinearMap.trace_adjoint_comp_self_eq_zero`.
- `PaperLib.ContinuousLinearMap.dysonProjector_idem`, `PaperLib.ContinuousLinearMap.mem_range_dysonProjector_iff`, `PaperLib.ContinuousLinearMap.mem_ker_dysonProjector_iff`, `PaperLib.ContinuousLinearMap.isQuasiHermitianWith_dysonProjector`, `PaperLib.ContinuousLinearMap.trace_dysonProjector`, `PaperLib.ContinuousLinearMap.trace_dysonProjector_comp`, `PaperLib.ContinuousLinearMap.conj_dysonProjector_dysonMetric`.
- `PaperLib.ContinuousLinearMap.deriv_rankOne`, `PaperLib.ContinuousLinearMap.dysonProjector_commutator_deriv`, `PaperLib.ContinuousLinearMap.dysonGenerator_commutator_unique`, `PaperLib.ContinuousLinearMap.dysonProjector_evolution_unique`, `PaperLib.ContinuousLinearMap.dysonProjector_stationary_eigenstate`.
- `PaperLib.ContinuousLinearMap.IsBiorthonormal.linearIndependent`, `PaperLib.ContinuousLinearMap.IsBiorthonormal.repr_eq`, `PaperLib.ContinuousLinearMap.IsBiorthonormal.sum_rankOne_eq_id`, `PaperLib.ContinuousLinearMap.IsBiorthonormal.sum_dysonProjector_eq_id`, `PaperLib.ContinuousLinearMap.IsBiorthonormal.dysonMetric_eq_sum_rankOne`, `PaperLib.ContinuousLinearMap.IsBiorthonormal.dysonMetric_inv_eq_sum_rankOne`, `PaperLib.ContinuousLinearMap.IsBiorthonormal.of_orthonormalBasis`.
- `PaperLib.ContinuousLinearMap.exists_biorthonormal_eigenbasis`, `PaperLib.ContinuousLinearMap.biorthonormal_eigenvectors_orthogonal`, `PaperLib.ContinuousLinearMap.spectral_decomposition_of_biorthonormal`, `PaperLib.ContinuousLinearMap.comoving_eigenbasis_evol`, `PaperLib.ContinuousLinearMap.comoving_spectral_expansion`.

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Scholtz, Geyer & Hahne 1992](https://doi.org/10.1016/0003-4916(92)90284-s), *Quasi-Hermitian operators in quantum mechanics and the variational principle*; [Mostafazadeh 2010](https://doi.org/10.1142/s0219887810004816), *Pseudo-Hermitian representation of quantum mechanics*; [Fring & Moussa 2016](https://doi.org/10.1103/physreva.93.042114), *Unitary quantum evolution for time-dependent quasi-Hermitian systems with nonobservable Hamiltonians*


### Non-Stationary Dyson Preconditioning, Quantum Coriolis Force, and Heisenberg Evolution

`PaperLib.LinearAlgebra.Basis.DysonDynamics.Nonstationary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Basis/DysonDynamics/Nonstationary.lean) · 32 public theorems · 6 definitions · 922 lines

Operator-theoretic infrastructure for time-dependent Dyson preconditioning on complex Hilbert spaces, quantum Coriolis operators, non-stationary conjugate Schrödinger equations, conservation of the time-dependent physical inner product, and Heisenberg evolution and unique reconstruction of pulled-down observables:

1. **Time-dependent Dyson objects and quantum Coriolis operator** (`PaperLib.ContinuousLinearMap.equivOfBijective`, `PaperLib.ContinuousLinearMap.dysonCoriolis`, `PaperLib.ContinuousLinearMap.dysonGenerator`, `PaperLib.ContinuousLinearMap.dysonPullDown_eq_dysonGenerator_add_dysonCoriolis`): open-mapping upgrade of bijective bounded operators to continuous linear equivalences, the quantum Coriolis operator $\Sigma(t) = \mathrm{i}\Omega^{-1}(t)\dot{\Omega}(t)$, and the non-Hermitian interaction-picture evolution generator $G(t) = H(t) - \Sigma(t)$.
2. **Differentiation of inverse and adjoint families and metric intertwining** (`PaperLib.ContinuousLinearMap.differentiableOn_dysonInv`, `PaperLib.ContinuousLinearMap.deriv_dysonInv_eq`, `PaperLib.ContinuousLinearMap.deriv_dysonInv_eq_coriolis`, `PaperLib.ContinuousLinearMap.differentiableOn_dysonAdjoint`, `PaperLib.ContinuousLinearMap.deriv_dysonAdjoint_eq`, `PaperLib.ContinuousLinearMap.differentiableOn_dysonMetric`, `PaperLib.ContinuousLinearMap.deriv_dysonMetric_eq`, `PaperLib.ContinuousLinearMap.dysonMetric_comp_dysonCoriolis`, `PaperLib.ContinuousLinearMap.adjoint_dysonCoriolis_comp_dysonMetric`, `PaperLib.ContinuousLinearMap.dysonMetric_comp_dysonCoriolis_sub`, `PaperLib.ContinuousLinearMap.adjoint_comp_sub_comp_eq_iff`, `PaperLib.ContinuousLinearMap.dysonGenerator_metric_intertwining`): exact derivative formulas $\frac{d}{dt}(\Omega^{-1}(t)) = -\Omega^{-1}(t)\dot{\Omega}(t) \Omega^{-1}(t) = \mathrm{i}\Sigma(t)\Omega^{-1}(t)$ and $\frac{d}{dt}(\Omega^\dagger(t)) = (\dot{\Omega}(t))^\dagger$ on open subsets of $\mathbb{R}$, the Coriolis intertwining law $\Theta(t)\Sigma(t) - \Sigma^\dagger(t)\Theta(t) = \mathrm{i}\dot{\Theta}(t)$, and the generator metric intertwining identity $G^\dagger(t)\Theta(t) - \Theta(t)G(t) = \mathrm{i}\dot{\Theta}(t)$.
3. **Non-stationary conjugate evolution and physical inner-product conservation** (`PaperLib.ContinuousLinearMap.nonstationary_schrodinger_ket_iff`, `PaperLib.ContinuousLinearMap.nonstationary_schrodinger_doubleKet_iff`, `PaperLib.ContinuousLinearMap.dysonDoubleBra_nonstationary_deriv_eq_zero`, `PaperLib.ContinuousLinearMap.dysonDoubleBra_nonstationary_const`, `PaperLib.ContinuousLinearMap.dysonDoubleBra_dysonGenerator_const`): equivalence of the reference Schrödinger equation, the Coriolis-shifted ket equation, and the conjugate double-ket equation, together with conservation of $\langle\!\langle \phi(t) | \psi(t) \rangle$ on connected open intervals.
4. **Heisenberg evolution and unique reconstruction of pulled-down observables** (`PaperLib.ContinuousLinearMap.differentiableOn_dysonPullDown`, `PaperLib.ContinuousLinearMap.dysonPullDown_heisenberg_deriv`, `PaperLib.ContinuousLinearMap.dysonPullDown_heisenberg_unique`, `PaperLib.ContinuousLinearMap.existsUnique_dysonPullDown_heisenberg`, `PaperLib.ContinuousLinearMap.isQuasiHermitianWith_dysonPullDown_family_iff`, `PaperLib.ContinuousLinearMap.isQuasiHermitianWith_dysonPullDown_initial_iff`, `PaperLib.ContinuousLinearMap.dysonDoubleBra_dysonPullDown_nonstationary`, `PaperLib.ContinuousLinearMap.dysonDoubleBra_dysonPullDown_nonstationary_im_eq_zero`): the Heisenberg commutator equation $\mathrm{i}\dot{A}(t) = A(t)\Sigma(t) - \Sigma(t)A(t)$, unique reconstruction of $A(t) = \Omega^{-1}(t)\Omega(t_0)A_0\Omega^{-1}(t_0)\Omega(t)$ from $A(t_0) = A_0$, persistence of $\Theta(t)$-quasi-Hermiticity, and expectation-value equivalence.

**Main definitions**

- `PaperLib.ContinuousLinearMap.equivOfBijective`, `PaperLib.ContinuousLinearMap.dysonCoriolis`, `PaperLib.ContinuousLinearMap.dysonGenerator`.

**Main results**

- `PaperLib.ContinuousLinearMap.equivOfBijective_apply`, `PaperLib.ContinuousLinearMap.coe_equivOfBijective`, `PaperLib.ContinuousLinearMap.dysonPullDown_eq_dysonGenerator_add_dysonCoriolis`.
- `PaperLib.ContinuousLinearMap.differentiableOn_dysonInv`, `PaperLib.ContinuousLinearMap.deriv_dysonInv_eq`, `PaperLib.ContinuousLinearMap.deriv_dysonInv_eq_coriolis`, `PaperLib.ContinuousLinearMap.differentiableOn_dysonAdjoint`, `PaperLib.ContinuousLinearMap.deriv_dysonAdjoint_eq`, `PaperLib.ContinuousLinearMap.differentiableOn_dysonMetric`, `PaperLib.ContinuousLinearMap.deriv_dysonMetric_eq`, `PaperLib.ContinuousLinearMap.dysonMetric_comp_dysonCoriolis`, `PaperLib.ContinuousLinearMap.adjoint_dysonCoriolis_comp_dysonMetric`, `PaperLib.ContinuousLinearMap.dysonMetric_comp_dysonCoriolis_sub`, `PaperLib.ContinuousLinearMap.adjoint_comp_sub_comp_eq_iff`, `PaperLib.ContinuousLinearMap.dysonGenerator_metric_intertwining`.
- `PaperLib.ContinuousLinearMap.nonstationary_schrodinger_ket_iff`, `PaperLib.ContinuousLinearMap.nonstationary_schrodinger_doubleKet_iff`, `PaperLib.ContinuousLinearMap.dysonDoubleBra_nonstationary_deriv_eq_zero`, `PaperLib.ContinuousLinearMap.dysonDoubleBra_nonstationary_const`, `PaperLib.ContinuousLinearMap.dysonDoubleBra_dysonGenerator_const`.
- `PaperLib.ContinuousLinearMap.differentiableOn_dysonPullDown`, `PaperLib.ContinuousLinearMap.dysonPullDown_heisenberg_deriv`, `PaperLib.ContinuousLinearMap.dysonPullDown_heisenberg_unique`, `PaperLib.ContinuousLinearMap.existsUnique_dysonPullDown_heisenberg`, `PaperLib.ContinuousLinearMap.isQuasiHermitianWith_dysonPullDown_family_iff`, `PaperLib.ContinuousLinearMap.isQuasiHermitianWith_dysonPullDown_initial_iff`, `PaperLib.ContinuousLinearMap.dysonDoubleBra_dysonPullDown_nonstationary`, `PaperLib.ContinuousLinearMap.dysonDoubleBra_dysonPullDown_nonstationary_im_eq_zero`.

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Fring & Moussa 2016](https://doi.org/10.1103/physreva.93.042114), *Unitary quantum evolution for time-dependent quasi-Hermitian systems with nonobservable Hamiltonians*; [Mostafazadeh 2010](https://doi.org/10.1142/s0219887810004816), *Pseudo-Hermitian representation of quantum mechanics*


### Stationary Dyson Preconditioning, Square-Root Factorization, and Quasi-Hermitian Observables

`PaperLib.LinearAlgebra.Basis.DysonDynamics.Stationary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Basis/DysonDynamics/Stationary.lean) · 64 public theorems · 15 definitions · 1,190 lines

Operator-theoretic infrastructure for stationary Dyson preconditioning on complex Hilbert spaces, positive-definite metric square-root factorizations, unitary gauge classification, and Hermitian parameterizations of quasi-Hermitian observables:

1. **Positive-definite metric operators and quasi-Hermiticity** (`PaperLib.ContinuousLinearMap.IsPosDefMetric`, `PaperLib.ContinuousLinearMap.IsQuasiHermitianWith`, `PaperLib.ContinuousLinearMap.IsQuasiHermitian`): self-adjointness, strict positivity $\mathrm{Re}\,\langle v, \Theta v \rangle > 0$ for $v \neq 0$, real quadratic forms, injectivity, finite-dimensional invertibility as a continuous linear equivalence, and metric intertwining $A^\dagger \Theta = \Theta A$.
2. **Stationary Dyson correspondence and conjugate Schrödinger equations** (`PaperLib.ContinuousLinearMap.dysonMetric`, `PaperLib.ContinuousLinearMap.dysonPullDown`, `PaperLib.ContinuousLinearMap.dysonDoubleKet`, `PaperLib.ContinuousLinearMap.dysonDoubleBra`): metric positivity and invertibility $\Theta^{-1} = \Omega^{-1} (\Omega^{-1})^\dagger$, quasi-Hermiticity equivalence $A^\dagger \Theta = \Theta A \iff \mathfrak{a}^\dagger = \mathfrak{a}$, equivalence of the reference, preconditioned ket, and conjugate double-ket Schrödinger equations on open intervals, expectation-value equivalence, and conservation of the physical inner product.
3. **Positive-definite square-root factorization and unitary gauge classification** (`PaperLib.ContinuousLinearMap.posDefSqrt`): existence, uniqueness, invertibility, and commutant preservation of the positive-definite square root $\Theta^{1/2}$ on finite-dimensional complex Hilbert spaces, canonical Dyson factorization $\Theta = (\Theta^{1/2})^\dagger \Theta^{1/2}$, and classification $\Theta = \Omega^\dagger \Omega \iff \Omega = U \circ \Theta^{1/2}$ for a unique unitary isomorphism $U : H \simeqₗᵢ[\mathbb{C}] L$.
4. **Hermitian parameterization and Euclidean matrix bridge** (`PaperLib.ContinuousLinearMap.hermitianToQuasiHermitian`, `PaperLib.Matrix.isPosDef_iff_isPosDefMetric_toEuclideanLin`, `PaperLib.Matrix.isQuasiHermitianWith_iff_toEuclideanLin`): $\mathbb{R}$-linear isomorphism between self-adjoint and $\Theta$-quasi-Hermitian operators and bridge to `PaperLib.Matrix.IsQuasiHermitianWith` (from `PaperLib.LinearAlgebra.Matrix.PseudoHermitian`).

**Main definitions**

- `PaperLib.ContinuousLinearMap.IsPosDefMetric`, `PaperLib.ContinuousLinearMap.IsPosDefMetric.toEquiv`, `PaperLib.ContinuousLinearMap.IsQuasiHermitianWith`, `PaperLib.ContinuousLinearMap.IsQuasiHermitian`.
- `PaperLib.ContinuousLinearMap.dysonDoubleKet`, `PaperLib.ContinuousLinearMap.dysonDoubleBra`, `PaperLib.ContinuousLinearMap.dysonMetric`, `PaperLib.ContinuousLinearMap.dysonPullDown`, `PaperLib.ContinuousLinearMap.adjointEquiv`, `PaperLib.ContinuousLinearMap.dysonMetricEquiv`.
- `PaperLib.ContinuousLinearMap.posDefSqrt`.
- `PaperLib.ContinuousLinearMap.selfAdjointSubmodule`, `PaperLib.ContinuousLinearMap.quasiHermitianSubmodule`, `PaperLib.ContinuousLinearMap.hermitianToQuasiHermitian`.

**Main results**

- `PaperLib.ContinuousLinearMap.IsPosDefMetric.inv_isPosDefMetric`, `PaperLib.ContinuousLinearMap.isQuasiHermitianWith_dysonPullDown_iff`, `PaperLib.ContinuousLinearMap.stationary_schrodinger_ket_iff`, `PaperLib.ContinuousLinearMap.stationary_schrodinger_doubleKet_iff`, `PaperLib.ContinuousLinearMap.dysonDoubleBra_dysonPullDown`, `PaperLib.ContinuousLinearMap.dysonDoubleBra_stationary_const`.
- `PaperLib.ContinuousLinearMap.posDefSqrt_sq`, `PaperLib.ContinuousLinearMap.posDefSqrt_unique`, `PaperLib.ContinuousLinearMap.posDefSqrt_comm`, `PaperLib.ContinuousLinearMap.dysonMetric_eq_iff_unitary_comp`.
- `PaperLib.Matrix.isPosDef_iff_isPosDefMetric_toEuclideanLin`, `PaperLib.Matrix.isQuasiHermitianWith_iff_toEuclideanLin`.

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Weidmann 1980](https://doi.org/10.1007/978-1-4612-6027-1), *Linear Operators in Hilbert Spaces*; [Scholtz, Geyer & Hahne 1992](https://doi.org/10.1016/0003-4916(92)90284-s), *Quasi-Hermitian operators in quantum mechanics and the variational principle*; [Mostafazadeh 2010](https://doi.org/10.1142/s0219887810004816), *Pseudo-Hermitian representation of quantum mechanics*


### Matrix Column Lattices, Semilinear Basis Transport, and Coordinate-Sum Hyperplane Splittings

`PaperLib.LinearAlgebra.Basis.MatrixLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Basis/MatrixLattice.lean) · 30 public theorems · 2 definitions · 488 lines

This module develops the algebraic and determinantal calculus of column submodules cut out by matrices in a finite basis (`Module.Basis.latticeOfMatrix`), functorial and invertible coordinate-wise semilinear transport across ring homomorphisms (`Module.Basis.semilinearMap` and `Module.Basis.semilinearEquiv`), and the explicit difference basis and direct-sum complement of the coordinate-sum hyperplane `LinearMap.ker b.sumCoords` of a basis.

**Main declarations**

- `Module.Basis.semilinearEquiv`: the coordinate-wise `σ`-semilinear isomorphism `M ≃ₛₗ[σ] M'` carrying a basis `b : Basis ι R M` onto `b' : Basis ι S M'` along mutually inverse ring homomorphisms `σ : R →+* S` and `σ' : S →+* R`.
- `Module.Basis.semilinearEquiv_def`, `Module.Basis.coe_semilinearEquiv`, `Module.Basis.semilinearEquiv_apply`, `Module.Basis.semilinearEquiv_symm`, `Module.Basis.semilinearEquiv_apply_self`, `Module.Basis.repr_semilinearEquiv_apply`, `Module.Basis.mapₛₗ_semilinearEquiv`: definitional, evaluation, symmetry, coordinate, and basis-image properties of `Module.Basis.semilinearEquiv`.
- `Module.Basis.kerSumCoordsBasis`: the `{i : ι // i ≠ i₀}`-indexed `R`-basis `j ↦ b j.1 - b i₀` of `LinearMap.ker b.sumCoords` over any ring `R`.
- `Module.Basis.kerSumCoordsBasis_def`, `Module.Basis.coe_kerSumCoordsBasis_apply`, `Module.Basis.kerSumCoordsBasis_repr_apply`, `Module.Basis.isCompl_ker_sumCoords_span_singleton`: explicit basis vectors, coordinate formula, and complementary direct-sum splitting `LinearMap.ker b.sumCoords ⊕ (R ∙ b i₀) = ⊤`.
- `Module.Basis.latticeOfMatrix_zero`, `Module.Basis.latticeOfMatrix_mul_le`, `Module.Basis.latticeOfMatrix_eq_top_iff`: zero-matrix vanishing, right-multiplication containment, and surjectivity characterization of full column lattices.
- `Module.Basis.latticeOfMatrix_fromCols`, `Module.Basis.latticeOfMatrix_diagonal`, `Module.Basis.latticeOfMatrix_scalar`, `Module.Basis.latticeOfMatrix_toMatrix`, `Module.Basis.latticeOfMatrix_toMatrix_mul`: horizontal block-column joins, diagonal and scalar column lattices, family coordinate spans, and change-of-basis invariance.
- `Module.Basis.latticeOfMatrix_mul_of_isUnit_det`, `Module.Basis.latticeOfMatrix_mul_coe_units`, `Module.Basis.latticeOfMatrix_eq_top_iff_isUnit_det`, `Module.Basis.latticeOfMatrix_unimodular_fin_two_int_eq_top`, `Module.Basis.latticeOfMatrix_diag_two_one_fin_two_int_ne_top`: unimodular right-multiplication invariance, determinantal criterion for full column lattices over commutative rings, and concrete `2 × 2` integer examples on `ℤ²`.
- `Module.Basis.semilinearMap_id`, `Module.Basis.semilinearMap_comp`, `Module.Basis.semilinearMap_apply_semilinearMap`, `Module.Basis.span_semilinearMap_image_latticeOfMatrix`, `Module.Basis.map_semilinearMap_latticeOfMatrix`, `Module.Basis.map_semilinearMap_latticeOfMatrix_of_surjective`: identity and composition laws for `Module.Basis.semilinearMap` and semilinear transport of matrix column lattices.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*


### Plücker Coordinates, Cauchy–Binet Expansion, Quadratic Relations, and Schubert RREF Cells

`PaperLib.LinearAlgebra.Basis.PluckerGrassmannCauchyBinet.GrassmannPluckerBruhat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Basis/PluckerGrassmannCauchyBinet/GrassmannPluckerBruhat.lean) · 43 public theorems · 10 definitions · 1,363 lines

This module develops four interconnected pillars of finite-dimensional multilinear and projective linear algebra over commutative rings and fields under standard Lean axioms:

1. **Plücker coordinate functionals, exterior equivalence, and Plücker injectivity**: for every index tuple $I : \mathrm{Fin}\,k \to \mathrm{Fin}\,n$, the $R$-linear functional `LinearAlgebra.RadonPluckerIngleton.pluckerEval I` on $\bigwedge^k_R R^n$ evaluates pure $k$-vectors $v_0 \wedge \dots \wedge v_{k-1}$ to the $k \times k$ minor $\det(v_r(I_c))_{r,c}$. Restricting to strictly increasing $k$-subsets yields the canonical linear isomorphism `exteriorPowerEquivPowersetCard : ⋀[R]^k (Fin n → R) ≃ₗ[R] (powersetCard → R)` identifying pure wedges with `TauCeti.plucker`, lifting the canonical Plücker embedding `TauCeti.finiteGrassmannian.pluckerMap ∘ Grassmannian.equivFiniteGrassmannian` into $\mathbb{P}(\bigwedge^k_K K^n)$ with injectivity (`exteriorPluckerMap_injective`), recovering matrix row spans via `rowSpan_eq_annihilatorSubspace_ιMulti`, and characterizing row-span equality by projective Plücker proportionality (`rowSpan_eq_iff_exists_nonzero_smul_plucker`).
2. **Cauchy–Binet exterior minor expansion and Gram-determinant Pythagorean volume**: for $A \in M_{k \times n}(R)$ and $B \in M_{n \times k}(R)$, `LinearAlgebra.RadonPluckerIngleton.cauchyBinet_exteriorMinors_expansion` expands $\det(AB)$ over all $k$-element subsets of $\mathrm{Fin}\,n$, both as maximal minors and via `pluckerEval`. Specializing to $B = A^{\mathsf{T}}$ yields the Pythagorean volume identity $\det(AA^{\mathsf{T}}) = \sum_s (\det A_{\cdot, s})^2$ (`gramDet_eq_sum_sq_pluckerMinors`) and strict positivity / row-independence characterization via nonzero maximal minors (`gramDet_pos_iff_exists_nonzero_maximalMinor`, `linearIndependent_rows_iff_exists_nonzero_maximalMinor`).
3. **Quadratic Grassmann–Plücker exchange relations and decomposability converse**: `LinearAlgebra.RadonPluckerIngleton.SatisfiesPluckerQuadraticRels` formalizes the Sylvester– Grassmann–Plücker quadratic exchange identities on $\bigwedge^{m+1}_R R^n$. Every matrix (hence every decomposable $(m+1)$-vector) satisfies these relations over an arbitrary commutative ring (`LinearAlgebra.RadonPluckerIngleton.sylvesterGrassmannPlucker_quadraticRel`). Conversely, over any field $K$ (including characteristic $2$), every nonzero $(m+1)$-vector satisfying all quadratic Plücker relations is decomposable (`LinearAlgebra.RadonPluckerIngleton.isDecomposable_iff_satisfiesPluckerQuadraticRels`). We specialize to the four-dimensional Plücker quadric $p_{01} p_{23} - p_{02} p_{13} + p_{03} p_{12} = 0$ with positive and negative witnesses.
4. **Reduced-row-echelon Schubert cell decomposition and Gaussian $q$-binomial cardinality**: `LinearAlgebra.RadonPluckerIngleton.rrefGrassmannianEquiv` identifies $\mathrm{Gr}_K(k, K^n)$ with full-rank reduced row-echelon matrices. Using the canonical reversed-flag pivot cells `flagPivots` and `Module.Basis.grassmannianSchubertCell`, we prove the RREF leading-pivot characterization (`mem_flagPivots_revStdBasis_iff_rref_isLeadingEntry`, `mem_grassmannianSchubertCell_revStdBasis_iff_rref`), affine cell decomposition and Bruhat sum formula matching `qBinom` (`schubertRREF_cellDecomposition_cardFq`), and the explicit 6-cell witness for $\mathrm{Gr}_{\mathbb{F}_2}(2, \mathbb{F}_2^4)$ with cell sizes $1 + 2 + 4 + 4 + 8 + 16 = 35$ (`schubertRREF_bruhatCellSizes_zmod2_two_four`).

**Public declarations** (extracted from source; the module docstring lists none)

`pluckerEval`, `pluckerEval_def`, `pluckerEval_ιMulti`, `pluckerEval_ofFinEmbEquiv_symm_ιMulti`, `pluckerEval_ofFinEmbEquiv_symm_eq_basis_repr`, `pluckerEval_eq_zero_of_not_injective`, `pluckerEval_comp_perm`, `pluckerEval_ext_powersetCard`, `pluckerEval_ext`, `pluckerEval_ιMulti_mul`, `exteriorPowerEquivPowersetCard`, `exteriorPowerEquivPowersetCard_def`, `exteriorPowerEquivPowersetCard_apply`, `exteriorPowerEquivPowersetCard_ιMulti`, `exteriorPowerEquivPowersetCard_symm_plucker`, `rowSpan_eq_annihilatorSubspace_ιMulti`, `pluckerMap_grassmannian_injective`, `exteriorPluckerMap_eq_mk_of_basis`, `exteriorPluckerMap_injective`, `rowSpan_eq_iff_exists_nonzero_smul_plucker`, `cauchyBinet_exteriorMinors_expansion`, `cauchyBinet_pluckerEval_expansion`, `gramDet_eq_sum_sq_pluckerMinors`, `gramDet_eq_sum_sq_pluckerEval`, `gramDet_pos_iff_exists_nonzero_maximalMinor`, `linearIndependent_rows_iff_exists_nonzero_maximalMinor`, `SatisfiesPluckerQuadraticRels`, `satisfiesPluckerQuadraticRels_def`, `satisfiesPluckerQuadraticRels_iff`, `SatisfiesPluckerQuadraticRels.smul`, `satisfiesPluckerQuadraticRels_smul_iff`, `sylvesterGrassmannPlucker_quadraticRel`, `satisfiesPluckerQuadraticRels_ιMulti`, `satisfiesPluckerQuadraticRels_of_isDecomposable`, `isDecomposable_iff_satisfiesPluckerQuadraticRels`, `pluckerQuadric_fin_four`, `stdDecomposable24_isDecomposable_and_plucker`, `stdIndecomposable24_not_plucker_and_not_isDecomposable`, `rrefGrassmannianEquiv`, `submodule_rrefGrassmannianEquiv_apply` …

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Fulton 1997](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Matrix Column Sublattices, Polar Values, Polar Boxes, and Lattice Index Counting

`PaperLib.LinearAlgebra.Basis.PolarLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Basis/PolarLattice.lean) · 74 public theorems · 8 definitions · 1,050 lines

This module develops the arithmetic, lattice-index, and box-counting theory of finite-index additive subgroups of `ι → ℤ` (for finite `ι`), bridging `Module.Basis.latticeOfMatrix` from `TauCeti.LinearAlgebra.Basis.LatticeOfMatrix` and `PaperLib.LinearAlgebra.Basis.MatrixLattice` with subgroup index divisibility and rectangular polar boxes:

1. **Matrix column sublattices and basis matrices**:
- `Matrix.colAddSubgroup N`: the additive subgroup of `ι → ℤ` underlying `(Pi.basisFun ℤ ι).latticeOfMatrix N`, together with `Matrix.colAddSubgroup_def`, `Matrix.mem_colAddSubgroup_iff`, `Matrix.toIntSubmodule_colAddSubgroup`, `Matrix.colAddSubgroup_eq_range_mulVecLin`, `Matrix.index_colAddSubgroup_eq_natAbs_det`, and `Matrix.finiteIndex_colAddSubgroup`;
- `AddSubgroup.exists_matrix_colAddSubgroup` and `AddSubgroup.basisMatrix`: every finite-index subgroup `L : AddSubgroup (ι → ℤ)` is realized as `Matrix.colAddSubgroup L.basisMatrix` for a square integer matrix of nonzero determinant satisfying `L.index = L.basisMatrix.det.natAbs`.
2. **General finite-index subgroup criteria**:
- `AddSubgroup.sublattice_eq_iff_index_eq`, `AddSubgroup.sup_zmultiples_eq_top_of_index_prime`, `AddSubgroup.index_biSup_dvd_gcd_index`, `AddSubgroup.biSup_eq_top_of_gcd_index_eq_one`, `AddSubgroup.sup_eq_top_of_coprime_index`, and `AddSubgroup.exists_sub_mem_and_sub_mem_of_coprime_index`.
3. **Polar values, polar sublattices, boxes, and reduction**:
- `AddSubgroup.polarValue L j`: the least positive integer `t` with `Pi.single j (t : ℤ) ∈ L`, characterizing `Pi.single j k ∈ L ↔ (L.polarValue j : ℤ) ∣ k`, identifying the quotient additive order `addOrderOf (QuotientAddGroup.mk (Pi.single j 1))`, and proving `L.polarValue j ∣ L.index`;
- `AddSubgroup.polarSublattice t`, `AddSubgroup.polarBox t`, and `AddSubgroup.polarMod t`: rectangular coordinate sublattices of index `∏ j, t j`, half-open boxes of cardinality `∏ j, t j`, modular reduction, and `AddSubgroup.polarSublattice_polarValue_le`.
4. **Canonical coset bijection and box counting**:
- `AddSubgroup.polarBoxFilterEquivQuotient` and `AddSubgroup.polarBoxFilterPolarValueEquivQuotient`, yielding exact product and division counting formulas (`card_polarBox_filter_mul_index`, `card_polarBox_filter_eq_div`, and their `v = 0` and `L.polarValue` specializations).
5. **Two-dimensional Cramer formulas and concrete examples**:
- `AddSubgroup.exists_cramer_fin_two_iff` and exact formulas for `polarValue` of `!![a, c; b, d]` and its transpose `!![a, b; c, d]` whenever `a * d - b * c ≠ 0`, together with concrete strict-inclusion and box-counting examples on `Fin 2 → ℤ`.

**Main declarations**

- `Matrix.colAddSubgroup`, `Matrix.colAddSubgroup_def`, `Matrix.mem_colAddSubgroup_iff`, `Matrix.index_colAddSubgroup_eq_natAbs_det`, `Matrix.finiteIndex_colAddSubgroup`.
- `AddSubgroup.exists_matrix_colAddSubgroup`, `AddSubgroup.basisMatrix`, `AddSubgroup.basisMatrix_def`, `AddSubgroup.det_basisMatrix_ne_zero`, `AddSubgroup.eq_colAddSubgroup_basisMatrix`, `AddSubgroup.index_eq_natAbs_det_basisMatrix`.
- `AddSubgroup.sublattice_eq_iff_index_eq`, `AddSubgroup.sup_zmultiples_eq_top_of_index_prime`, `AddSubgroup.index_biSup_dvd_gcd_index`, `AddSubgroup.biSup_eq_top_of_gcd_index_eq_one`, `AddSubgroup.sup_eq_top_of_coprime_index`, `AddSubgroup.exists_sub_mem_and_sub_mem_of_coprime_index`.
- `AddSubgroup.polarValue`, `AddSubgroup.polarValue_def`, `AddSubgroup.piSingle_mem_iff_polarValue_dvd`, `AddSubgroup.addOrderOf_mk_piSingle_eq_polarValue`, `AddSubgroup.polarValue_dvd_index`.
- `AddSubgroup.polarSublattice`, `AddSubgroup.polarSublattice_def`, `AddSubgroup.mem_polarSublattice_iff`, `AddSubgroup.index_polarSublattice`, `AddSubgroup.polarSublattice_polarValue_le`, `AddSubgroup.polarBox`, `AddSubgroup.polarBox_def`, `AddSubgroup.mem_polarBox_iff`, `AddSubgroup.card_polarBox`, `AddSubgroup.polarMod`, `AddSubgroup.polarMod_def`, `AddSubgroup.polarMod_apply`.
- `AddSubgroup.polarBoxFilterEquivQuotient`, `AddSubgroup.polarBoxFilterPolarValueEquivQuotient`, `AddSubgroup.card_polarBox_filter_mul_index`, `AddSubgroup.card_polarBox_filter_eq_div`, `AddSubgroup.card_polarBox_filter_zero_mul_index`, `AddSubgroup.card_polarBox_filter_zero_eq_div`, `AddSubgroup.card_polarBox_polarValue_filter_mul_index`, `AddSubgroup.card_polarBox_polarValue_filter_eq_div`.
- `AddSubgroup.exists_cramer_fin_two_iff`, `AddSubgroup.polarValue_colAddSubgroup_fin_two_zero`, `AddSubgroup.polarValue_colAddSubgroup_fin_two_one`, `AddSubgroup.polarValue_colAddSubgroup_transpose_fin_two_zero`, `AddSubgroup.polarValue_colAddSubgroup_transpose_fin_two_one`, `AddSubgroup.polarSublattice_fourOneTwoThree_lt`.

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; Bourbaki 1990, *Algebra. II. Chapters 4--7*


### Basis Families, Coordinate Matrix Constructions, and Rota's Basis Conjecture

`PaperLib.LinearAlgebra.Basis.RotaBasisConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Basis/RotaBasisConjecture.lean) · 50 public theorems · 7 definitions · 580 lines

This module develops unbundled basis families `Module.IsBasisFamily`, coordinate matrix vector and basis reconstructions `Module.Basis.vecOfMatrix` and `Module.Basis.basisOfIsUnitDet`, and the module formulations of Rota's Basis Conjecture (`Module.RotaBasisConjectureOn`, `Module.RotaBasisConjectureFor`, `Module.RotaBasisConjecture`), together with transport invariance, column-lattice identifications, determinantal criteria, low-order unconditional cases ($|\alpha| \le 1$ over semirings and $n = 2$ over fields), and the integral counterexample on $\mathbb{Z}^2$:

1. **Basis families and transport** (`\label{def:la-basis-family-rota}`, `\label{lem:la-basis-family-det-iff}`): over any semiring $R$ and left $R$-module $V$, `Module.IsBasisFamily R v` characterizes linearly independent spanning families $v : \alpha \to V$, reconstructs bundled bases via `Module.IsBasisFamily.toBasis`, identifies basis families with underlying families of bundled bases (`Module.isBasisFamily_iff_exists_basis`), and proves two-way invariance under linear equivalences (`Module.isBasisFamily_map_iff`) and index bijections (`Module.isBasisFamily_comp_equiv_iff`), together with nontrivial positive and negative witnesses (`Module.isBasisFamily_piBasisFun`, `Module.isBasisFamily_piBasisFun_fin_two_rat`, `Module.not_isBasisFamily_zero`).
2. **Coordinate column families and determinantal criteria** (`\label{def:la-basis-family-rota}`, `\label{lem:la-basis-family-det-iff}`): relative to a finite reference basis $e$, `Module.Basis.vecOfMatrix e M` reconstructs the column vector family of $M$ with coordinate and expansion formulas `Module.Basis.repr_vecOfMatrix` and `Module.Basis.vecOfMatrix_eq_sum`; over a commutative semiring, its coordinate matrix is $M$ (`Module.Basis.toMatrix_vecOfMatrix`) and its span coincides with `e.latticeOfMatrix M` (`Module.Basis.span_range_vecOfMatrix_eq_latticeOfMatrix`); over a commutative ring, basis families are characterized by unit determinants (`Module.Basis.isBasisFamily_iff_isUnit_det`, `Module.Basis.isBasisFamily_vecOfMatrix_iff`), reconstructing bundled bases via `Module.Basis.basisOfIsUnitDet` with coordinate matrix and determinant formulas `Module.Basis.toMatrix_basisOfIsUnitDet`, `Module.Basis.det_vecOfMatrix`, and `Module.Basis.det_basisOfIsUnitDet`.
3. **Rota's Basis Conjecture: invariance, low orders, and integral failure** (`\label{def:la-basis-family-rota}`, `\label{thm:la-basis-rota-low-order}`): formulates Rota's Basis Conjecture on an index type (`Module.RotaBasisConjectureOn`), at finite order $n$ (`Module.RotaBasisConjectureFor`), and across all finite orders over a field (`Module.RotaBasisConjecture`); proves equivalence invariance (`Module.rotaBasisConjectureOn_congr`), unconditional validity on subsingleton index types and orders $n = 0, 1$ over any semiring (`Module.rotaBasisConjectureOn_of_subsingleton`, `Module.rotaBasisConjectureFor_zero`, `Module.rotaBasisConjectureFor_one`), unconditional validity at order $n = 2$ over any field (`Module.rotaBasisConjectureFor_two`, `Module.rotaBasisConjectureFor_fin_two_rat`), and failure at order $n = 2$ on $\mathbb{Z}^2$ (`Module.not_rotaBasisConjectureFor_int_two`).

**Main declarations**

- `Module.IsBasisFamily`, `Module.IsBasisFamily.toBasis`, `Module.isBasisFamily_iff_exists_basis`, `Module.isBasisFamily_map_iff`, `Module.isBasisFamily_comp_equiv_iff`: unbundled basis families, bundled basis reconstruction, and equivalence invariance over semirings.
- `Module.Basis.vecOfMatrix`, `Module.Basis.repr_vecOfMatrix`, `Module.Basis.vecOfMatrix_eq_sum`, `Module.Basis.toMatrix_vecOfMatrix`, `Module.Basis.span_range_vecOfMatrix_eq_latticeOfMatrix`: column vector family of a matrix relative to a finite basis and identification of its span with `Module.Basis.latticeOfMatrix`.
- `Module.Basis.isBasisFamily_iff_isUnit_det`, `Module.Basis.isBasisFamily_vecOfMatrix_iff`, `Module.Basis.det_vecOfMatrix`, `Module.Basis.basisOfIsUnitDet`, `Module.Basis.toMatrix_basisOfIsUnitDet`, `Module.Basis.det_basisOfIsUnitDet`: determinantal characterizations and bundled basis reconstruction over commutative rings.
- `Module.RotaBasisConjectureOn`, `Module.RotaBasisConjectureFor`, `Module.RotaBasisConjecture`, `Module.rotaBasisConjectureOn_congr`, `Module.rotaBasisConjectureOn_of_subsingleton`, `Module.rotaBasisConjectureFor_zero`, `Module.rotaBasisConjectureFor_one`, `Module.rotaBasisConjectureFor_two`, `Module.rotaBasisConjectureFor_fin_two_rat`, `Module.not_rotaBasisConjectureFor_int_two`: Rota's Basis Conjecture, transport invariance, low-order theorems, and integral counterexample.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Huang & Rota 1994](https://doi.org/10.1016/0012-365x(94)90114-7), *On the relations of various conjectures on Latin squares and straightening coefficients*


### Subspace Complements, Basis Extensions, and Range Basis Lifts

`PaperLib.LinearAlgebra.Basis.SubspaceComplement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Basis/SubspaceComplement.lean) · 44 public theorems · 7 definitions · 701 lines

This module develops lifted range bases, complementary submodule bases, singleton line bases, chosen subspace complements, adapted finite-dimensional basis extensions, quotient preimage planes, and finite-dimensional range splittings across semirings, rings, domains, and division rings:

1. **Preimage lifts and lifted range bases over a semiring** (`\label{def:la-basis-complement-lift}`, `\label{prop:la-basis-complement-lift-props}`): preimage range lifts `LinearMap.liftRange` (`LinearMap.liftRange_def`, `LinearMap.apply_liftRange`), linear independence and kernel disjointness (`LinearIndependent.comp_liftRange`, `LinearIndependent.liftRange`, `LinearIndependent.disjoint_span_range_liftRange_ker`), and induced lifted range bases `LinearIndependent.liftRangeBasis` (`LinearIndependent.liftRangeBasis_def`, `LinearIndependent.liftRangeBasis_apply`, `LinearIndependent.subtype_apply_liftRangeBasis`, `LinearIndependent.repr_liftRangeBasis_apply`).
2. **Disjoint sums, complementary basis coordinates, and kernel criteria over a ring** (`\label{def:la-basis-complement-lift}`, `\label{prop:la-basis-complement-lift-props}`): disjoint linear-independence sums (`Disjoint.linearIndependent_sum`), complementary submodule basis extensions `Module.Basis.extendBasis` (`Module.Basis.extendBasis_def`, `Module.Basis.map_prodEquivOfIsCompl_symm_extendBasis`, `Module.Basis.repr_extendBasis`, `Module.Basis.extendBasis_apply_inl`, `Module.Basis.extendBasis_apply_inr`, `Module.Basis.repr_extendBasis_inl`, `Module.Basis.repr_extendBasis_inr`), and kernel and quotient linear-independence equivalences (`LinearMap.linearIndependent_comp_iff`, `Submodule.linearIndependent_mkQ_comp_of_disjoint`, `Submodule.linearIndependent_mkQ_comp_iff`).
3. **Singleton line bases over a domain** (`\label{def:la-basis-complement-lift}`, `\label{prop:la-basis-complement-lift-props}`): canonical `Fin 1`-indexed line bases `Module.Basis.spanSingletonFinOne` (`Module.Basis.spanSingletonFinOne_def`, `Module.Basis.coe_spanSingletonFinOne_zero`, `Module.Basis.repr_spanSingletonFinOne_self`).
4. **Division-ring complements, adapted finite-dimensional extensions, quotient preimage planes, and finite range lifts** (`\label{def:la-basis-complement-lift}`, `\label{prop:la-basis-complement-lift-props}`): chosen subspace complements `Submodule.complement` (`Submodule.isCompl_complement`, `Submodule.finrank_add_finrank_complement`, `Submodule.add_finrank_complement_of_basis`), adapted basis extensions `Submodule.extendBasis` (`Submodule.extendBasis_def`, `Submodule.extendBasis_castLE`, `Submodule.extendBasis_natAdd`, `Submodule.span_image_extendBasis_castLE`), $2$-dimensional quotient preimage planes (`Submodule.finrank_comap_mkQ_span_singleton`, `Submodule.exists_subspace_finrank_two_of_span_singleton`), finite range basis lifts `LinearMap.liftRangeBasis` (`LinearMap.liftRangeBasis_def`, `LinearMap.apply_liftRangeBasis`, `LinearMap.linearIndependent_comp_liftRangeBasis`, `LinearMap.linearIndependent_liftRangeBasis`, `LinearMap.disjoint_span_range_liftRangeBasis_ker`, `LinearMap.map_span_range_liftRangeBasis`, `LinearMap.isCompl_ker_span_range_liftRangeBasis`, `LinearMap.finrank_span_range_liftRangeBasis`), and concrete positive and negative witnesses on `Fin 2 → ℚ` and `Fin 3 → ℚ`.

**Main declarations**

- `LinearMap.liftRange`, `LinearIndependent.liftRangeBasis`: preimage lift in $U$ of an indexed family in $\mathrm{im}\,f$ and the induced $R$-basis of its span over a semiring $R$.
- `Disjoint.linearIndependent_sum`, `Module.Basis.extendBasis`, `LinearMap.linearIndependent_comp_iff`, `Submodule.linearIndependent_mkQ_comp_iff`: disjoint direct-sum linear independence, $(\iota_1 \oplus \iota_2)$-indexed complementary submodule basis extensions, and two-way kernel/quotient linear-independence criteria over a ring $R$.
- `Module.Basis.spanSingletonFinOne`: canonical `Fin 1`-indexed singleton basis of $R \cdot w$ for $w \ne 0$ in a torsion-free module over a domain $R$.
- `Submodule.complement`, `Submodule.extendBasis`, `Submodule.span_image_extendBasis_castLE`: chosen complementary subspace of $p \le V$ over a division ring $k$, adapted finite-dimensional basis extension, and initial-segment span recovery of $p$.
- `Submodule.finrank_comap_mkQ_span_singleton`, `Submodule.exists_subspace_finrank_two_of_span_singleton`: $2$-dimensional quotient preimage planes over cyclic lines in $W / (k \cdot w)$.
- `LinearMap.liftRangeBasis`, `LinearMap.isCompl_ker_span_range_liftRangeBasis`, `LinearMap.finrank_span_range_liftRangeBasis`: preimages in $U$ of `Module.finBasis` on `LinearMap.range` over a division ring $k$ and the resulting complementary splitting of $\ker f$.
- `LinearMap.isCompl_ker_span_range_liftRangeBasis_fst_rat`, `Submodule.linearIndependent_mkQ_comp_rat_fin_three`, `Submodule.not_linearIndependent_mkQ_comp_rat_fin_three`, `Submodule.exists_subspace_finrank_two_rat_fin_three`: concrete positive and negative witnesses on `Fin 2 → ℚ` and `Fin 3 → ℚ`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*


### Laurent Split-Torus Characters, Dual Points, and Finite-Index Lattice Duality

`PaperLib.LinearAlgebra.Basis.TorusDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Basis/TorusDuality.lean) · 77 public theorems · 9 definitions · 908 lines

This module develops the dual character theory of finite-index additive sublattices `L ≤ (ι → ℤ)` (for finite `ι`) over the complex numbers, bridging the Laurent pairing `latticeChar z v = ∏ i, z i ^ v i` with `TauCeti.torusAnnihilator` (`TauCeti.LinearAlgebra.Basis.DiagonalTorus.Quotient`) and finite abelian Pontryagin duality:

1. **Laurent characters and the complex unit torus**:
- `latticeChar z v`: product evaluation `∏ i, z i ^ v i` for `z : ι → K` in a `CommGroupWithZero` and `v : ι → ℤ`, with `_def`, algebraic laws in `z` and `v`, and identification with `TauCeti.torusCharacter` on unit-valued points;
- `complexTorus ι`: the unit torus `{z : ι → ℂ | ∀ i, ‖z i‖ = 1}`, with membership, closure, nonvanishing, and unit-modulus character identities.
2. **Dual points, root-of-unity containment, and torus-annihilator equivalence**:
- `AddSubgroup.IsDualPoint L z` and `AddSubgroup.dualPointSet L`: points `z : ι → ℂ` satisfying `latticeChar z v = 1` for all `v ∈ L`;
- under `[L.FiniteIndex]`, every `z ∈ L.dualPointSet` has `z i ^ L.index = 1` and `‖z i‖ = 1` (`L.dualPointSet ⊆ complexTorus ι`), making `L.dualPointSet` a `CommGroup`;
- `AddSubgroup.dualPointMulEquivTorusAnnihilator`, `AddSubgroup.quotientEquivIntSubmodule`, `AddChar.unitsMulEquiv`, and `AddSubgroup.dualPointMulEquivAddChar`: canonical multiplicative isomorphisms `L.dualPointSet ≃* TauCeti.torusAnnihilator (R := ℂ) L.toIntSubmodule` and `L.dualPointSet ≃* AddChar ((ι → ℤ) ⧸ L) ℂ`.
3. **Finiteness, cardinality, and finite abelian duality**:
- `AddSubgroup.finite_dualPointSet`, `AddSubgroup.natCard_dualPointSet`, `AddSubgroup.ncard_dualPointSet`, and `AddSubgroup.card_dualPointSet`: `L.dualPointSet` is finite of cardinality `L.index`;
- `AddCommGroup.nonempty_mulEquiv_addChar`, `AddCommGroup.nonempty_addEquiv_addChar`, and `AddSubgroup.nonempty_mulEquiv_quotient_dualPointSet`: general finite abelian character duality specialized to `(ι → ℤ) ⧸ L` and `L.dualPointSet`.
4. **Character orthogonality, point separation, and Galois inclusion reversal**:
- Coset-transversal orthogonality (`sum_latticeChar_transversal_eq_ite`, `sum_latticeChar_bijOn_eq_ite`, `sum_latticeChar_transversal_eq_zero_of_ne_one`) and dual-point orthogonality (`sum_dualPointSet_latticeChar_eq_ite`, `sum_dualPointSet_latticeChar_eq_zero_of_notMem`, `sum_finset_latticeChar_eq_ite`);
- separation (`exists_mem_dualPointSet_latticeChar_ne_one_of_notMem`, `mem_iff_forall_mem_dualPointSet_latticeChar_eq_one`), Galois reversal (`dualPointSet_antitone`, `dualPointSet_subset_dualPointSet_iff`, `dualPointSet_eq_dualPointSet_iff`), and concrete index-`2` parity-sublattice witnesses on `Fin 2 → ℤ`.

**Main declarations**

- `latticeChar`, `latticeChar_def`, `latticeChar_add`, `latticeChar_torusCharacter`.
- `complexTorus`, `complexTorus_def`, `mem_complexTorus_iff`, `norm_latticeChar_eq_one_of_mem_complexTorus`.
- `AddSubgroup.IsDualPoint`, `AddSubgroup.isDualPoint_def`, `AddSubgroup.isDualPoint_iff`, `AddSubgroup.dualPointSet`, `AddSubgroup.dualPointSet_def`, `AddSubgroup.mem_dualPointSet_iff`, `AddSubgroup.dualPointSet_subset_complexTorus`, `AddSubgroup.instCommGroupDualPointSet`.
- `AddSubgroup.dualPointMulEquivTorusAnnihilator`, `AddSubgroup.quotientEquivIntSubmodule`, `AddChar.unitsMulEquiv`, `AddSubgroup.dualPointMulEquivAddChar`.
- `AddSubgroup.finite_dualPointSet`, `AddSubgroup.natCard_dualPointSet`, `AddSubgroup.ncard_dualPointSet`, `AddSubgroup.card_dualPointSet`, `AddCommGroup.nonempty_mulEquiv_addChar`, `AddCommGroup.nonempty_addEquiv_addChar`, `AddSubgroup.nonempty_mulEquiv_quotient_dualPointSet`.
- `AddSubgroup.sum_latticeChar_transversal_eq_ite`, `AddSubgroup.sum_latticeChar_bijOn_eq_ite`, `AddSubgroup.sum_dualPointSet_latticeChar_eq_ite`, `AddSubgroup.exists_mem_dualPointSet_latticeChar_ne_one_of_notMem`, `AddSubgroup.mem_iff_forall_mem_dualPointSet_latticeChar_eq_one`, `AddSubgroup.dualPointSet_subset_dualPointSet_iff`, `AddSubgroup.dualPointSet_eq_dualPointSet_iff`, `AddSubgroup.isDualPoint_sup_iff`, `AddSubgroup.dualPointSet_sup`, `AddSubgroup.evenSumSublattice`, `AddSubgroup.index_evenSumSublattice`.

**Sources**: [Morris 1977](https://doi.org/10.1017/cbo9780511600722), *Pontryagin Duality and the Structure of Locally Compact Abelian Groups*; [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; Bourbaki 1990, *Algebra. II. Chapters 4--7*


