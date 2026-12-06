# Chiral De Rham

Area `PaperLib.NumberTheory.ChiralDeRham` of DeepMind's PaperLib: 10 modules, 547 public theorems, 110 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BetaGammaBc/Currents` | 21 | MSV Composite Currents, Derivation Brackets, and Square-Zero Chiral Differential |
| `BetaGammaBc/Fock` | 26 | Canonical Affine Chiral de Rham Fock Realization and Weight-Zero Slice |
| `BetaGammaBc/Pairing` | 22 | Canonical Bosonic–Fermionic Ghost Pairings and Sharp OPEs |
| `CharacterSeries` | 78 | Chiral de Rham Formal Character Power Series, Coefficient Stabilization, and Anomaly Cocycles |
| `EllipticGenus` | 79 | Chiral de Rham Elliptic Genus, Witten Bosonic Factor, and Modular Anomaly Cancellation |
| `SuperVertex` | 120 | Super-Locality, Super-Normal Ordering, and Formal Vertex Superalgebras |
| `TopologicalSuperconformal/Basic` | 60 | Endomorphism Cohomology, Topological `N = 2` Superconformal Algebras, and Loop Witt–de Rham |
| `TopologicalSuperconformal/Homotopy` | 37 | Conformal Homotopy Pairs and the MSV Weight-Zero Quasi-Isomorphism |
| `TopologicalSuperconformal/MirrorBV` | 79 | Mirror Involution and Formal Laurent Batalin–Vilkovisky Quasi-Isomorphism |
| `TopologicalSuperconformal/PolyDeRham` | 25 | Polynomial de Rham Witnesses for Conformal Homotopy Pairs |

### MSV Composite Currents, Derivation Brackets, and Square-Zero Chiral Differential

`PaperLib.NumberTheory.ChiralDeRham.BetaGammaBc.Currents` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ChiralDeRham/BetaGammaBc/Currents.lean) · 21 public theorems · 8 definitions · 471 lines

This module constructs the Malikov–Schechtman–Vaintrob (MSV) normal-ordered composite currents and proves characteristic-free nilpotency of the chiral de Rham differential for any finite-rank `βγ`–`bc` ghost pairing over an arbitrary commutative ring `R`:

1. **MSV composite currents and zero modes**: for `[Fintype ι]`, the fermion number current `chiralFermionCurrent`, odd chiral de Rham differential current `chiralDifferentialCurrent` and zero mode `chiralDifferential`, odd homotopy current `chiralHomotopyCurrent` and zero mode `chiralHomotopyZero`, and topological Virasoro current `chiralVirasoroCurrent` and conformal weight operator `chiralConformalWeight`.
2. **Generator derivation brackets**: uniform finite truncation cutoffs on any state vector yield `[d_ch, b^i[[n]]] = ψ^i[[n]]`, `{d_ch, ψ^i[[n]]}_+ = 0`, `{d_ch, φ_i[[n]]}_+ = a_i[[n]]`, and `[d_ch, a_i[[n]]] = 0`.
3. **Characteristic-free nilpotency (`d_ch ^ 2 = 0`)**: `chiralDifferential_sq` holds over any commutative ring `R`, including characteristic `2`.

**Main declarations**

- `VertexOperator.chiralFermionCurrent`, `VertexOperator.chiralDifferentialCurrent`, `VertexOperator.chiralDifferential`, `VertexOperator.chiralHomotopyCurrent`, `VertexOperator.chiralHomotopyZero`, `VertexOperator.chiralVirasoroCurrent`, `VertexOperator.chiralConformalWeight`: composite MSV normal-ordered currents and zero modes.
- `VertexOperator.comm_chiralDifferential_b`, `VertexOperator.anticomm_chiralDifferential_ψ`, `VertexOperator.anticomm_chiralDifferential_φ`, `VertexOperator.comm_chiralDifferential_a`, `VertexOperator.chiralDifferential_sq`: generator derivation brackets and `d_ch ^ 2 = 0`.

**Sources**: [Malikov, Schechtman & Vaintrob 1999](https://doi.org/10.1007/s002200050653), *Chiral de Rham Complex*; [Gorbounov, Malikov & Schechtman 2000](https://doi.org/10.4310/mrl.2000.v7.n1.a5), *Gerbes of chiral differential operators*; [Ben-Zvi, Heluani & Szczesny 2008](https://doi.org/10.1112/s0010437x07003223), *Supersymmetry of the chiral de Rham complex*; [Kac 1998](https://doi.org/10.1090/ulect/010), *Vertex Algebras for Beginners*; [Frenkel & Ben-Zvi 2004](https://doi.org/10.1090/surv/088), *Vertex Algebras and Algebraic Curves*


### Canonical Affine Chiral de Rham Fock Realization and Weight-Zero Slice

`PaperLib.NumberTheory.ChiralDeRham.BetaGammaBc.Fock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ChiralDeRham/BetaGammaBc/Fock.lean) · 26 public theorems · 22 definitions · 839 lines

This module constructs the canonical bosonic–fermionic Fock space realization of a `βγ`–`bc` ghost pairing over an arbitrary commutative ring `R` and identifies its conformal-weight-`0` slice with the classical polynomial-exterior algebraic de Rham basis:

1. **Fock space and vacuum**: `ChiralFockBasis ι`, `ChiralFockSpace ι R`, `chiralFockVacuum ι R`, nontriviality `instNontrivialChiralFockSpace`, and negative zero-tuple witness `not_isBetaGammaBcPairing_zero_fock`.
2. **Canonical bosonic and fermionic ghost fields**: Weyl bosonic fields `fockFieldA`, `fockFieldB` and Koszul-signed Grassmann fermionic fields `fockFieldPhi`, `fockFieldPsi` built via `Finset.koszulSign`, satisfying `instIsBetaGammaBcPairingFock` for `[LinearOrder ι]`.
3. **Conformal weight-zero subspace and algebraic de Rham isomorphism**: `fockOscWeight`, `fockBasisWeight`, `fockZeroModeEmb`, `fockBasisWeightZeroEquiv`, `chiralFockWeightZero`, and the canonical `R`-linear equivalence `chiralFockWeightZeroEquiv`.

**Main declarations**

- `VertexOperator.ChiralFockBasis`, `VertexOperator.ChiralFockSpace`, `VertexOperator.chiralFockVacuum`, `VertexOperator.instNontrivialChiralFockSpace`, `VertexOperator.not_isBetaGammaBcPairing_zero_fock`: affine chiral de Rham Fock space and vacuum.
- `VertexOperator.fockFieldA`, `VertexOperator.fockFieldB`, `VertexOperator.fockFieldPhi`, `VertexOperator.fockFieldPsi`, `VertexOperator.instIsBetaGammaBcPairingFock`: canonical Fock realization of `IsBetaGammaBcPairing`.
- `VertexOperator.fockOscWeight`, `VertexOperator.fockBasisWeight`, `VertexOperator.chiralFockWeightZero`, `VertexOperator.fockZeroModeEmb`, `VertexOperator.fockBasisWeightZeroEquiv`, `VertexOperator.chiralFockWeightZeroEquiv`: conformal weight-zero algebraic de Rham isomorphism.

**Sources**: [Malikov, Schechtman & Vaintrob 1999](https://doi.org/10.1007/s002200050653), *Chiral de Rham Complex*; [Gorbounov, Malikov & Schechtman 2004](https://doi.org/10.1007/s00222-003-0333-4), *Gerbes of chiral differential operators. II. Vertex algebroids*; [Frenkel & Szczesny 2007](https://doi.org/10.1090/s1056-3911-07-00466-3), *Chiral de Rham complex and orbifolds*; [Kac 1998](https://doi.org/10.1090/ulect/010), *Vertex Algebras for Beginners*; [Lepowsky & Li 2004](https://doi.org/10.1007/978-0-8176-8186-9), *Introduction to Vertex Operator Algebras and Their Representations*; [Frenkel & Ben-Zvi 2004](https://doi.org/10.1090/surv/088), *Vertex Algebras and Algebraic Curves*


### Canonical Bosonic–Fermionic Ghost Pairings and Sharp OPEs

`PaperLib.NumberTheory.ChiralDeRham.BetaGammaBc.Pairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ChiralDeRham/BetaGammaBc/Pairing.lean) · 22 public theorems · 1 definitions · 308 lines

This module develops the mode-algebraic axioms and sharp operator product expansion (OPE) pole bounds for the Malikov–Schechtman–Vaintrob (MSV) bosonic `βγ` and fermionic `bc` ghost systems over an arbitrary commutative ring `R`:

1. **`VertexOperator.IsBetaGammaBcPairing`**: canonical Heisenberg/Weyl bosonic commutation relations `[a_i[[m]], b^j[[n]]] = δ_{i, j} δ_{m + n, -1}`, square-zero Clifford/Grassmann fermionic anticommutation relations `{φ_i[[m]], ψ^j[[n]]}_+ = δ_{i, j} δ_{m + n, -1}`, and mutual commutation of bosonic and fermionic modes without requiring `[DecidableEq ι]`.
2. **Sharp locality and `(1, 1)`-super-locality pole bounds**: order-`0` mutual locality or `(1, 1)`-super-locality for all non-conjugate and off-diagonal pairs, order-`1` locality for `(a i, b j)` and `(1, 1)`-super-locality for `(φ i, ψ j)`, and non-order-`0` sharpness on any nontrivial module `V`.
3. **Singular OPE residues and negative witness**: exact diagonal `0`-th (super-)residue products equal to `constField 1`, vanishing of off-diagonal and higher (`k ≥ 1`) residue products, and `not_isBetaGammaBcPairing_zero` on nontrivial modules and nonempty index types.

**Main declarations**

- `VertexOperator.IsBetaGammaBcPairing`, `VertexOperator.isBetaGammaBcPairing_iff`: bosonic– fermionic `βγ`–`bc` ghost pairing axioms and explicit characterization.
- `VertexOperator.isLocalOfOrder_a_b_one`, `VertexOperator.not_isLocalOfOrder_a_b_zero`, `VertexOperator.isSuperLocalOfOrder_φ_ψ_one`, `VertexOperator.not_isSuperLocalOfOrder_φ_ψ_zero`: sharp order-`1` locality and `(1, 1)`-super-locality pole bounds.
- `VertexOperator.nonnegResidueProduct_zero_a_b_same`, `VertexOperator.superResidueProduct_zero_φ_ψ_same`, `VertexOperator.nonnegResidueProduct_a_b_eq_zero_of_one_le`, `VertexOperator.superResidueProduct_φ_ψ_eq_zero_of_one_le`: singular OPE residues and higher residue vanishing.
- `VertexOperator.not_isBetaGammaBcPairing_zero`: negative witness for the zero field quadruple.

**Sources**: [Malikov, Schechtman & Vaintrob 1999](https://doi.org/10.1007/s002200050653), *Chiral de Rham Complex*; [Gorbounov, Malikov & Schechtman 2000](https://doi.org/10.4310/mrl.2000.v7.n1.a5), *Gerbes of chiral differential operators*; [Ben-Zvi, Heluani & Szczesny 2008](https://doi.org/10.1112/s0010437x07003223), *Supersymmetry of the chiral de Rham complex*; [Kac 1998](https://doi.org/10.1090/ulect/010), *Vertex Algebras for Beginners*; [Beilinson & Drinfeld 2004](https://doi.org/10.1090/coll/051), *Chiral Algebras*


### Chiral de Rham Formal Character Power Series, Coefficient Stabilization, and Anomaly Cocycles

`PaperLib.NumberTheory.ChiralDeRham.CharacterSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ChiralDeRham/CharacterSeries.lean) · 78 public theorems · 15 definitions · 769 lines

This module develops the formal power series character algebra of the chiral de Rham complex over an arbitrary commutative ring $S$, together with supersymmetric massive-mode cancellation, weight-$0$ Hirzebruch $\chi_y$ specialization, $q$-adic coefficient stabilization, the exact weight-$1$ excited conformal character formula, charge-conjugation / dual-bundle symmetry under the multiplicative Calabi--Yau determinant condition, Virasoro ghost central-charge cancellation, the multiplicative and logarithmic-derivative Jacobian transition cocycles, and explicit `[Nontrivial]` rational witnesses, following:

- `PowerSeries.isUnit_one_sub_C_mul_X_pow_succ`, `PowerSeries.bosonicModeSeries`, and `PowerSeries.fermionicModeSeries`: formal curved-$\beta\gamma$ bosonic $(1 - r X^{n+1})^{-1}$ and $bc$ fermionic $(1 - r X^{n+1})$ oscillator factors at level $n + 1 \ge 1$ in `PowerSeries S` without division-by-zero or convergence restrictions, together with inversion, low-degree vanishing, and ring-homomorphism functoriality under `PowerSeries.map`.
- `PowerSeries.chiralOscillatorFactor`, `PowerSeries.chiralOscillatorTrunc`, and `PowerSeries.chiralCharacterTrunc`: rank-$1$ level-$(n+1)$ chiral oscillator factor and $N$-step truncated multi-root chiral oscillator and full character series attached to a charge unit $y \in S^\times$ and formal multiplicative Chern roots $u : \iota \to S^\times$.
- Supersymmetric cancellation at $y = 1$ (`PowerSeries.chiralCharacterTrunc_one_left`), weight-$0$ Hirzebruch $\chi_y$ constant term (`PowerSeries.constantCoeff_chiralCharacterTrunc`), $q$-adic stabilization for $k \le N \le M$ (`PowerSeries.coeff_chiralCharacterTrunc_eq_of_le`), and the Malikov--Schechtman--Vaintrob weight-$1$ excited bundle character formula (`PowerSeries.coeff_one_chiralCharacterTrunc`).
- `PowerSeries.HasUnitChernDet` ($\prod_j u_j = 1$) and charge-conjugation / dual-bundle duality (`PowerSeries.chiralCharacterTrunc_inv_inv` and `PowerSeries.HasUnitChernDet.chiralCharacterTrunc_inv_inv`).
- Virasoro ghost central-charge balance (`PowerSeries.bosonicGhostCentralCharge`, `PowerSeries.fermionicGhostCentralCharge`, `PowerSeries.chiralDeRhamCentralCharge_eq_zero`) and the exact matrix trace $1$-cocycle law `PowerSeries.trace_mul_inv_deriv_cocycle` for the chiral $U(1)$ current anomaly $\mathrm{tr}(J^{-1} dJ)$ under chain-rule composition of transition Jacobians.

**Main declarations**

- `PowerSeries.isUnit_one_sub_C_mul_X_pow_succ`: unconditional invertibility of `1 - C r * X ^ (n + 1)` in `PowerSeries S`.
- `PowerSeries.bosonicModeSeries`, `PowerSeries.fermionicModeSeries`: formal bosonic and fermionic oscillator mode series at level `n + 1`, with `map_bosonicModeSeries` and `map_fermionicModeSeries`.
- `PowerSeries.chiralOscillatorFactor`, `PowerSeries.chiralOscillatorTrunc`, `PowerSeries.chiralCharacterTrunc`: rank-1 oscillator factor and multi-root level-`N` truncated chiral oscillator and character series.
- `PowerSeries.chiralOscillatorFactor_one_left`, `PowerSeries.chiralOscillatorTrunc_one_left`, `PowerSeries.chiralCharacterTrunc_one_left`: supersymmetric massive-mode cancellation at `y = 1`.
- `PowerSeries.coeff_chiralOscillatorTrunc_eq_of_le`, `PowerSeries.coeff_chiralCharacterTrunc_eq_of_le`: `q`-adic coefficient stabilization for `k ≤ N` and `N ≤ M`.
- `PowerSeries.coeff_one_chiralOscillatorFactor_zero`, `PowerSeries.coeff_one_chiralOscillatorTrunc`, `PowerSeries.coeff_one_chiralCharacterTrunc`: explicit `q¹` conformal weight-1 character formulas.
- `PowerSeries.HasUnitChernDet`, `PowerSeries.chiralCharacterTrunc_inv_inv`, `PowerSeries.HasUnitChernDet.chiralCharacterTrunc_inv_inv`: multiplicative Calabi--Yau determinant predicate and charge-conjugation / dual-bundle character transformation.
- `PowerSeries.bosonicGhostCentralCharge`, `PowerSeries.fermionicGhostCentralCharge`, `PowerSeries.chiralDeRhamCentralCharge`, `PowerSeries.det_mul_jacobian_cocycle`, `PowerSeries.trace_mul_inv_deriv_cocycle`: Virasoro central-charge balance and Jacobian transition anomaly cocycles.
- `PowerSeries.ratUnitTwo`, `PowerSeries.ratUnitThree`, `PowerSeries.unitDetRatRoots`, `PowerSeries.nonUnitDetRatRoots`, `PowerSeries.diagRatJacobian`, `PowerSeries.upperTriRatJacobian`: explicit `[Nontrivial]` witnesses over `ℚ`.

**Sources**: [Malikov, Schechtman & Vaintrob 1999](https://doi.org/10.1007/s002200050653), *Chiral de Rham Complex*; [Borisov & Libgober 2000](https://doi.org/10.1007/s002220000058), *Elliptic genera of toric varieties and applications to mirror symmetry*; [Borisov 2001](https://doi.org/10.1007/s002200000312), *Vertex Algebras and Mirror Symmetry*; [Hirzebruch, Berger & Jung 1992](https://doi.org/10.1007/978-3-663-14045-0), *Manifolds and Modular Forms*; [Kac 1990](https://doi.org/10.1017/cbo9780511626234), *Infinite-Dimensional Lie Algebras*


### Chiral de Rham Elliptic Genus, Witten Bosonic Factor, and Modular Anomaly Cancellation

`PaperLib.NumberTheory.ChiralDeRham.EllipticGenus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ChiralDeRham/EllipticGenus.lean) · 79 public theorems · 11 definitions · 955 lines

This module develops the analytic Jacobi-theta and Dedekind-eta building blocks of the chiral de Rham elliptic genus and Witten genus on the complex upper half-plane, together with their infinite $q$-Pochhammer oscillator expansions, Euler and Hirzebruch $\chi_y$ limits, elliptic quasi-periodicity, modular $T$- and $S$-transformation laws, Calabi--Yau and String anomaly cancellation theorems, and explicit geometric separation witnesses, following (`q = e^{2π i τ}`, `0 < τ.im`):

- `TauCeti.qTheta_inv`: multiplicative inversion identity $\theta_q(u^{-1}) = -u^{-1} \theta_q(u)$ for any normed field and $u \ne 0$.
- `ModularForm.thetaExpProd`: exponential Jacobi theta product $\theta_\tau(w) = \theta_q(e^{2\pi i w})$ with periodicity, lattice shift, sign-inversion, nonvanishing off $\mathbb{Z}\tau + \mathbb{Z}$, and modular $S$-transformation.
- `ModularForm.chiralEllipticFactor`, `ModularForm.chiralEllipticGenus`, `ModularForm.wittenBosonicFactor`, `ModularForm.wittenGenusProd`, and `ModularForm.chiralFermionicFactor`: rank-$1$ and multi-root chiral de Rham elliptic kernel, normalized Witten curved-$\beta\gamma$ bosonic factor, and chiral fermionic $bc$ factor, with exact factorization into `wittenBosonicFactor` times `chiralFermionicFactor`.
- `ModularForm.IsCalabiYauChernRoots` ($\sum_j x_j = 0$) and `ModularForm.IsStringChernRoots` ($\sum_j x_j^2 = 0$): formal first-Chern and first-Pontryagin anomaly cancellation predicates.
- Oscillator product formula, Euler specialization ($z = 0$), Hirzebruch $\chi_y$ cusp limit ($\mathrm{Im}\,\tau \to +\infty$), Witten $x \to 0$ normalization limit, elliptic and modular transformation laws, and `[Nontrivial]` separation witnesses at $\tau = i$.

**Main declarations**

- `TauCeti.qTheta_inv`: inversion identity $\theta_q(u^{-1}) = -u^{-1}\theta_q(u)$ for $u \ne 0$.
- `ModularForm.thetaExpProd`: exponential theta product $\theta_\tau(w) = \theta_q(e^{2\pi i w})$.
- `ModularForm.chiralEllipticFactor`, `ModularForm.chiralEllipticGenus`: rank-$1$ chiral de Rham elliptic kernel and multi-root product over formal Chern roots.
- `ModularForm.wittenBosonicFactor`, `ModularForm.wittenGenusProd`: rank-$1$ normalized Witten bosonic factor and multi-root product.
- `ModularForm.chiralFermionicFactor`, `ModularForm.wittenBosonicFactor_mul_chiralFermionicFactor`: rank-$1$ chiral fermionic $bc$ factor and its exact product with `wittenBosonicFactor` giving `chiralEllipticFactor`.
- `ModularForm.IsCalabiYauChernRoots`, `ModularForm.IsStringChernRoots`: formal first-Chern and Pontryagin vanishing predicates.
- `ModularForm.chiralEllipticFactor_oscillator_prod`, `ModularForm.tendsto_chiralEllipticFactor_atImInfty`, `ModularForm.tendsto_wittenBosonicFactor_zero`: oscillator product expansion, Hirzebruch $\chi_y$ cusp limit, and $x \to 0$ Witten normalization limit.
- `ModularForm.chiralEllipticFactor_neg_one_div`, `ModularForm.chiralEllipticGenus_neg_one_div`, `ModularForm.IsCalabiYauChernRoots.chiralEllipticGenus_neg_one_div`, `ModularForm.wittenBosonicFactor_neg_one_div`, `ModularForm.wittenGenusProd_neg_one_div`, `ModularForm.IsStringChernRoots.wittenGenusProd_neg_one_div`: modular $S$-transformation laws and Calabi--Yau / String anomaly cancellation.
- `ModularForm.calabiYauNonStringRoots`, `ModularForm.calabiYauStringRoots`, `ModularForm.nonCalabiYauRoots`, `ModularForm.wittenGenusProd_neg_one_div_calabiYauNonStringRoots_ne`: explicit geometric separation witnesses at $\tau = i$.

**Sources**: [Witten 1987](https://doi.org/10.1007/bf01208956), *Elliptic genera and quantum field theory*; [Witten 1988](https://doi.org/10.1007/bfb0078045), *The index of the Dirac operator in loop space*; [Borisov & Libgober 2000](https://doi.org/10.1007/s002220000058), *Elliptic genera of toric varieties and applications to mirror symmetry*; [Borisov & Libgober 2003](https://doi.org/10.1215/s0012-7094-03-11625-7), *Elliptic genera of singular varieties*; [Ando, Hopkins & Strickland 2001](https://doi.org/10.1007/s002220100175), *Elliptic spectra, the Witten genus and the theorem of the cube*; [Eichler & Zagier 1985](https://doi.org/10.1007/978-1-4684-9162-3), *The Theory of Jacobi Forms*; [Hirzebruch, Berger & Jung 1992](https://doi.org/10.1007/978-3-663-14045-0), *Manifolds and Modular Forms*


### Super-Locality, Super-Normal Ordering, and Formal Vertex Superalgebras

`PaperLib.NumberTheory.ChiralDeRham.SuperVertex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ChiralDeRham/SuperVertex.lean) · 120 public theorems · 17 definitions · 1,273 lines

This module develops the parity-graded formal distribution calculus of vertex operators and the axiomatic foundations of formal vertex superalgebras over arbitrary commutative rings, bridging `TauCeti.Algebra.Vertex` with `PaperLib.Algebra.Superalgebra`:

1. **Koszul-signed field supercommutator and super-locality**: `superCommutatorDistribution` and `IsSuperLocalOfOrder`, purely-even bridges to `commutatorDistribution` and `IsLocalOfOrder`, `(1, 1)` anticommutator forms, formal delta expansion, and closure under monotonicity, graded symmetry, linear combinations, and iterated formal derivatives.
2. **Super-residue products and super-normal ordering**: bilinear nonnegative super-residue products `superResidueProduct` (`Res_z (z - w) ^ n [A(z), B(w)]_s`) and Koszul-signed normal ordering `superNormalOrder` (`superNormalOrderₗ`), bridging at `p = 0` or `q = 0` to `nonnegResidueProduct` and `normalOrder`.
3. **Formal vertex superalgebras and Goddard's super-uniqueness**: `Superalgebra.VertexSuperalgebra` on an internally `ZMod 2`-decomposed `R`-superspace `V`, Taylor creation identities, purely-even equivalence with `TauCeti.FormalVertexAxioms`, Goddard's super-uniqueness theorem, and zero- translation supercommutative vertex superalgebras `VertexSuperalgebra.ofSuperCommutative`.
4. **Non-vacuity and separation witnesses**: constant-mode fields `VertexOperator.constField`, explicit odd fields on `ℚ × ℚ` separating `IsSuperLocalOfOrder 1 1` from `IsLocalOfOrder` at all orders `N : ℕ`, a negative witness for `IsSuperLocalOfOrder 1 1`, and the concrete Grassmann vertex superalgebra `Superalgebra.exteriorVertexSuperalgebra ℚ ℚ` with `ℳ 1 ≠ ⊥`.

**Main declarations**

- `VertexOperator.superCommutatorDistribution`, `VertexOperator.IsSuperLocalOfOrder`, `VertexOperator.IsSuperLocalOfOrder.superCommutatorDistribution_eq_sum_deltaTerm`
- `VertexOperator.superResidueProduct`, `VertexOperator.superNormalOrderCoeff`, `VertexOperator.superNormalOrder`, `VertexOperator.superNormalOrderₗ`, `VertexOperator.constField`
- `Superalgebra.VertexSuperalgebra`, `Superalgebra.VertexSuperalgebra.ofFormalVertexAxioms`, `Superalgebra.VertexSuperalgebra.toFormalVertexAxiomsOfOddEqBot`, `Superalgebra.VertexSuperalgebra.equivFormalVertexAxioms`
- `Superalgebra.VertexSuperalgebra.eq_of_ncoeff_apply_vacuum_eq`, `Superalgebra.VertexSuperalgebra.eq_field_of_ncoeff_apply_vacuum_eq`
- `Superalgebra.VertexSuperalgebra.ofSuperCommutative`, `Superalgebra.exteriorVertexSuperalgebra`

**Sources**: [Malikov, Schechtman & Vaintrob 1999](https://doi.org/10.1007/s002200050653), *Chiral de Rham Complex*; [Gorbounov, Malikov & Schechtman 2004](https://doi.org/10.1007/s00222-003-0333-4), *Gerbes of chiral differential operators. II. Vertex algebroids*; [Ben-Zvi, Heluani & Szczesny 2008](https://doi.org/10.1112/s0010437x07003223), *Supersymmetry of the chiral de Rham complex*; [Kac 1998](https://doi.org/10.1090/ulect/010), *Vertex Algebras for Beginners*; [Frenkel, Lepowsky & Meurman 1988](https://doi.org/10.1016/s0079-8169(08)x6136-7), *Vertex Operator Algebras and the Monster*; [Lepowsky & Li 2004](https://doi.org/10.1007/978-0-8176-8186-9), *Introduction to Vertex Operator Algebras and Their Representations*


### Endomorphism Cohomology, Topological `N = 2` Superconformal Algebras, and Loop Witt–de Rham

`PaperLib.NumberTheory.ChiralDeRham.TopologicalSuperconformal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ChiralDeRham/TopologicalSuperconformal/Basic.lean) · 60 public theorems · 10 definitions · 683 lines

This module develops the endomorphism-cohomology and mode-algebraic foundations of the chiral de Rham complex following Malikov, Schechtman, and Vaintrob:

1. **Endomorphism cohomology (`LinearMap.endCohomology`)**: concrete cohomology modules `ker f ⧸ (range f ⊓ ker f)` of `R`-linear endomorphisms (in particular square-zero differentials), functorial chain maps, and explicit `R`-linear cohomology equivalences induced by chain deformation retracts.
2. **Topological `N = 2` superconformal mode algebras (`Superalgebra.TopologicalSuperconformalAlgebra`)**: integer-indexed endomorphism families `(L, J, Q, G)` with topological rank parameter `rankParam : R`, division-free derivations of all remaining brackets over any commutative ring `R` — including `{Q₀, Gₙ} = Lₙ`, `[Q₀, Lₙ] = 0`, `[G₀, L₀] = 0`, `[Jₖ, Lₙ]`, conformal weight `1` of `Qₙ`, and the centerless Virasoro relation `[Lₘ, Lₙ] = (m - n) • L_{m+n}` — and functorial `LinearEquiv` transport (`congr`).
3. **Loop-space Witt–de Rham realization**: `laurentDeriv`, `laurentShift`, and `loopWittDeRham` on `(ℤ →₀ R) × (ℤ →₀ R)`, together with non-vanishing witnesses for every mode family over any nontrivial commutative ring `R`.

**Main declarations**

- `LinearMap.endCohomology`, `LinearMap.endCohomologyMap`, `LinearMap.endCohomologyEquivOfRetract`, `LinearMap.endCohomologyEquivOfEqZero`, `LinearMap.endCohomologyZeroEquiv`: cohomology of linear endomorphisms and deformation-retract linear equivalences.
- `Superalgebra.TopologicalSuperconformalAlgebra`: topologically twisted `N = 2` superconformal mode algebra of topological rank `rankParam : R`.
- `Superalgebra.TopologicalSuperconformalAlgebra.anticomm_Q_zero_G`, `Superalgebra.TopologicalSuperconformalAlgebra.comm_Q_zero_L`, `Superalgebra.TopologicalSuperconformalAlgebra.comm_G_zero_L_zero`, `Superalgebra.TopologicalSuperconformalAlgebra.comm_J_L`, `Superalgebra.TopologicalSuperconformalAlgebra.comm_L_J`, `Superalgebra.TopologicalSuperconformalAlgebra.comm_L_Q`, `Superalgebra.TopologicalSuperconformalAlgebra.comm_Q_L`, `Superalgebra.TopologicalSuperconformalAlgebra.comm_L_L`, `Superalgebra.TopologicalSuperconformalAlgebra.congr`: derived brackets, centerless Virasoro theorem, and functorial transfer along `V ≃ₗ[R] W`.
- `Superalgebra.laurentDeriv`, `Superalgebra.laurentShift`, `Superalgebra.loopWittDeRham`: loop-space Witt–de Rham realization on `(ℤ →₀ R) × (ℤ →₀ R)` and non-vanishing theorems.

**Sources**: [Eguchi & Yang 1990](https://doi.org/10.1142/s0217732390001943), *N = 2 Superconformal Models as Topological Field Theories*; [Malikov, Schechtman & Vaintrob 1999](https://doi.org/10.1007/s002200050653), *Chiral de Rham Complex*; [Ben-Zvi, Heluani & Szczesny 2008](https://doi.org/10.1112/s0010437x07003223), *Supersymmetry of the chiral de Rham complex*; [Lian & Zuckerman 1993](https://doi.org/10.1007/bf02102111), *New perspectives on the BRST-algebraic structure of string theory*; [Schottenloher 2008](https://doi.org/10.1007/978-3-540-68628-6), *A Mathematical Introduction to Conformal Field Theory*; [Kac 1998](https://doi.org/10.1090/ulect/010), *Vertex Algebras for Beginners*; [Huang 1995](https://doi.org/10.1007/978-1-4612-4276-5), *Two-Dimensional Conformal Geometry and Vertex Operator Algebras*


### Conformal Homotopy Pairs and the MSV Weight-Zero Quasi-Isomorphism

`PaperLib.NumberTheory.ChiralDeRham.TopologicalSuperconformal.Homotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ChiralDeRham/TopologicalSuperconformal/Homotopy.lean) · 37 public theorems · 6 definitions · 393 lines

This module develops conformal-weight graded homotopy complexes and the global Malikov–Schechtman– Vaintrob (MSV) contracting homotopy and weight-zero cohomology isomorphism:

1. **Conformal homotopy pairs (`Superalgebra.IsConformalHomotopyPair`)**: internally `ℕ`-graded homotopy pairs `(dCh, G₀)` preserving every conformal-weight piece `𝒲 n` with `dCh² = 0` and `dCh ∘ G₀ + G₀ ∘ dCh = n • id` on `𝒲 n`, together with the canonical bridge from `TopologicalSuperconformalAlgebra`.
2. **Weight restrictions and unit-weight exactness**: `weightZeroProj`, `dChWeight`, `G₀Weight`, intertwining with `(𝒲 n).subtype` and `weightZeroProj`, and `exact_on_weight_of_isUnit` showing that every weight `n` whose scalar image `(n : R)` is a unit in `R` is acyclic.
3. **Global MSV contracting homotopy and quasi-isomorphism**: over any commutative `ℚ`-algebra `R`, the global contracting homotopy `msvHomotopy 𝒲 G₀` satisfies `dCh ∘ₗ msvHomotopy 𝒲 G₀ + msvHomotopy 𝒲 G₀ ∘ₗ dCh = id - (𝒲 0).subtype ∘ₗ weightZeroProj 𝒲`, inducing the canonical `R`-linear cohomology equivalence `msvCohomologyLinearEquiv : endCohomology (dChWeight 𝒲 dCh 0) ≃ₗ[R] endCohomology dCh`.

**Main declarations**

- `Superalgebra.IsConformalHomotopyPair`, `Superalgebra.isConformalHomotopyPair_iff`, `Superalgebra.TopologicalSuperconformalAlgebra.isConformalHomotopyPair`: conformal homotopy pairs and bridge from topological `N = 2` superconformal mode algebras.
- `Superalgebra.weightZeroProj`, `Superalgebra.dChWeight`, `Superalgebra.G₀Weight`, `Superalgebra.G₀Weight_def`, `Superalgebra.coe_G₀Weight_of_mem`, `Superalgebra.exact_on_weight_of_isUnit`, `Superalgebra.subsingleton_endCohomology_dChWeight_of_isUnit`, `Superalgebra.dChWeight_comp_G₀Weight_add`: weight projections, restricted operators, and unit-weight exactness.
- `Superalgebra.msvHomotopy`, `Superalgebra.exact_on_succ_weight`, `Superalgebra.subsingleton_endCohomology_dChWeight_succ`, `Superalgebra.dCh_comp_msvHomotopy_add`, `Superalgebra.msvCohomologyLinearEquiv`: global MSV contracting homotopy and weight-zero cohomology isomorphism over `[Algebra ℚ R]`.

**Sources**: [Malikov, Schechtman & Vaintrob 1999](https://doi.org/10.1007/s002200050653), *Chiral de Rham Complex*; [Ben-Zvi, Heluani & Szczesny 2008](https://doi.org/10.1112/s0010437x07003223), *Supersymmetry of the chiral de Rham complex*; [Heluani 2009](https://doi.org/10.1093/imrn/rnn145), *Supersymmetry of the Chiral de Rham Complex 2: Commuting Sectors*; [Frenkel & Ben-Zvi 2004](https://doi.org/10.1090/surv/088), *Vertex Algebras and Algebraic Curves*; [Beilinson & Drinfeld 2004](https://doi.org/10.1090/coll/051), *Chiral Algebras*


### Mirror Involution and Formal Laurent Batalin–Vilkovisky Quasi-Isomorphism

`PaperLib.NumberTheory.ChiralDeRham.TopologicalSuperconformal.MirrorBV` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ChiralDeRham/TopologicalSuperconformal/MirrorBV.lean) · 79 public theorems · 14 definitions · 866 lines

This module develops two structural constructions on topologically twisted `N = 2` superconformal mode algebras and conformal-weight homotopy complexes:

1. **Mode-level mirror involution (`Superalgebra.TopologicalSuperconformalAlgebra.mirrorTwist`)**: over any commutative ring `R`, twisting a `TopologicalSuperconformalAlgebra R V` by `L'_m = L_m + (m + 1) • J_m`, `J'_m = -J_m`, `Q'_m = G_{m-1}`, and `G'_m = Q_{m+1}` preserves all defining topological `N = 2` mode brackets at the same topological rank `rankParam`, fixes the translation generator `L_{-1}`, defines a strict involution (`mirrorTwist_mirrorTwist`), and shifts the conformal grading nontrivially on `loopWittDeRham`.
2. **Formal Laurent `((ħ))` Batalin–Vilkovisky complexes and `ħ⁻¹`-homotopy quasi-isomorphism**: on Mathlib's formal Laurent series module `HahnSeries ℤ V` (with `LaurentSeries R`-linear compatibility on `HahnModule ℤ R V`), we construct coefficientwise functoriality `hahnMap`, formal `ħ^m`-shifts `hahnShift`, and the deformed BV differential `laurentBVDiff d Δ = d + ħ Δ`. Over any commutative `ℚ`-algebra `R`, when `(Δ, Q₀)` is a conformal homotopy pair on `(V, 𝒲)` and `d` preserves `𝒲` while anticommuting with `Q₀`, `laurentBVHomotopy 𝒲 Q₀ = ħ⁻¹ msvHomotopy 𝒲 Q₀` furnishes an exact chain deformation retract onto weight `0`, inducing `laurentBVCohomologyLinearEquiv` (and its `LaurentSeries R`-linear upgrade `laurentModuleBVCohomologyLinearEquiv`).

**Main declarations**

- `Superalgebra.TopologicalSuperconformalAlgebra.mirrorTwist`, `Superalgebra.TopologicalSuperconformalAlgebra.mirrorTwist_mirrorTwist`, `Superalgebra.TopologicalSuperconformalAlgebra.mirrorTwistEquiv`, `Superalgebra.TopologicalSuperconformalAlgebra.mirrorTwist_L_neg_one`, `Superalgebra.TopologicalSuperconformalAlgebra.mirrorTwist_loopWittDeRham_ne`: mode-level mirror involution on topological `N = 2` superconformal algebras and non-invariance on `loopWittDeRham`.
- `Superalgebra.hahnMap`, `Superalgebra.hahnEquiv`, `Superalgebra.hahnShift`, `Superalgebra.hahnModuleMap`, `Superalgebra.hahnModuleShift`, `Superalgebra.of_symm_single_one_smul_eq_hahnShift`: coefficientwise functoriality, formal `ħ^m`-shifts on `HahnSeries ℤ V`, and `LaurentSeries R`- linear compatibility on `HahnModule ℤ R V`.
- `Superalgebra.laurentBVDiff`, `Superalgebra.laurentBVDiff_sq`, `Superalgebra.hahnMap_intertwine_laurentBVDiff`, `Superalgebra.laurentBVHomotopy`, `Superalgebra.d_comp_msvHomotopy_add`, `Superalgebra.laurentBVDiff_comp_laurentBVHomotopy_add`, `Superalgebra.laurentBVCohomologyLinearEquiv`, `Superalgebra.laurentModuleBVCohomologyLinearEquiv`: formal Laurent BV differentials, exact `ħ⁻¹`-contracting homotopy, and weight-zero cohomology isomorphisms.
- `Superalgebra.polyDeRhamLaurentBVCohomologyEquiv`, `Superalgebra.instNontrivialPolyDeRhamLaurentBVCohomology`, `Superalgebra.laurentBVDiff_polyDeRham_sq_ne_zero`: rational polynomial de Rham witness identifying `endCohomology (laurentBVDiff 0 (polyDeRhamD ℚ))` with `LaurentSeries ℚ` and sharpness witness for `laurentBVDiff_sq`.

**Sources**: [Eguchi & Yang 1990](https://doi.org/10.1142/s0217732390001943), *N = 2 Superconformal Models as Topological Field Theories*; [Getzler 1994](https://doi.org/10.1007/bf02102639), *Batalin-Vilkovisky algebras and two-dimensional topological field theories*; [Lian & Zuckerman 1993](https://doi.org/10.1007/bf02102111), *New perspectives on the BRST-algebraic structure of string theory*; [Borisov 2001](https://doi.org/10.1007/s002200000312), *Vertex Algebras and Mirror Symmetry*; [Schottenloher 2008](https://doi.org/10.1007/978-3-540-68628-6), *A Mathematical Introduction to Conformal Field Theory*; [Frenkel & Ben-Zvi 2004](https://doi.org/10.1090/surv/088), *Vertex Algebras and Algebraic Curves*


### Polynomial de Rham Witnesses for Conformal Homotopy Pairs

`PaperLib.NumberTheory.ChiralDeRham.TopologicalSuperconformal.PolyDeRham` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ChiralDeRham/TopologicalSuperconformal/PolyDeRham.lean) · 25 public theorems · 6 definitions · 335 lines

This module constructs explicit positive and negative witnesses for `Superalgebra.IsConformalHomotopyPair` and the MSV weight-zero cohomology isomorphism on the polynomial de Rham complex `R[t] ⊕ R[t] dt`, modeled concretely as `(ℕ →₀ R) × (ℕ →₀ R)`:

1. **Polynomial de Rham conformal homotopy complex (`PolyDeRhamWitnesses`)**: conformal-weight grading `polyDeRhamGrading R` with internal `DirectSum.Decomposition`, polynomial exterior derivative `polyDeRhamD R`, Euler interior contraction `polyDeRhamG₀ R`, positive instance `instIsConformalHomotopyPairPolyDeRham`, vanishing of the weight-`0` differential, and canonical identification `polyDeRhamWeightZeroEquiv : polyDeRhamGrading R 0 ≃ₗ[R] R`.
2. **Rational cohomology and negative witnesses (`RatPolyDeRhamWitnesses`)**: explicit `ℚ`-linear cohomology equivalences `polyDeRhamWeightZeroCohomologyEquiv` and `polyDeRhamCohomologyEquiv` identifying both weight-`0` and global cohomology with `ℚ`, `[Nontrivial]` cohomology instances, positive-weight acyclicity `polyDeRham_exact_succ`, and the negative witness `not_isConformalHomotopyPair_zero_polyDeRhamGrading`.

**Main declarations**

- `Superalgebra.polyDeRhamGrading`, `Superalgebra.instDecompositionPolyDeRhamGrading`, `Superalgebra.polyDeRhamD`, `Superalgebra.polyDeRhamG₀`, `Superalgebra.polyDeRhamG₀_def`, `Superalgebra.instIsConformalHomotopyPairPolyDeRham`, `Superalgebra.dChWeight_polyDeRham_zero`, `Superalgebra.polyDeRhamWeightZeroEquiv`: polynomial de Rham conformal homotopy complex over an arbitrary commutative ring `R`.
- `Superalgebra.polyDeRhamWeightZeroCohomologyEquiv`, `Superalgebra.polyDeRhamCohomologyEquiv`, `Superalgebra.instNontrivialPolyDeRhamWeightZeroCohomology`, `Superalgebra.instNontrivialPolyDeRhamCohomology`, `Superalgebra.polyDeRham_exact_succ`, `Superalgebra.not_isConformalHomotopyPair_zero_polyDeRhamGrading`: rational cohomology identifications and negative witness.

**Sources**: [Malikov, Schechtman & Vaintrob 1999](https://doi.org/10.1007/s002200050653), *Chiral de Rham Complex*; [Ben-Zvi, Heluani & Szczesny 2008](https://doi.org/10.1112/s0010437x07003223), *Supersymmetry of the chiral de Rham complex*; [Kac 1998](https://doi.org/10.1090/ulect/010), *Vertex Algebras for Beginners*; [Frenkel & Ben-Zvi 2004](https://doi.org/10.1090/surv/088), *Vertex Algebras and Algebraic Curves*


