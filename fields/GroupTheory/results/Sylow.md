# Sylow

Area `PaperLib.GroupTheory.Sylow` of DeepMind's PaperLib: 4 modules, 154 public theorems, 29 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BurnsideIdempotentSylow/BurnsidePrimeIdempotent` | 33 | Burnside Ring Prime Spectrum, Gluck–Yoshida Idempotents, Sylow Support, and Dress Solvability |
| `BurnsideIdempotentSylow/BurnsideSylowLift` | 23 | `p`-Perfect Residuals, Fixed-Point Congruences, and Sylow `p`-Lifts in Burnside Rings |
| `FrattiniBurnsideHall/FrattiniHallSolvable` | 36 | Frattini Argument, Nilpotency, Sylow Non-Simplicity, Burnside Transfer, and Hall Theory |
| `QuaternionSylowTowerInterop/QuaternionSylowCharacter` | 62 | Quaternion Sylow Towers and Induced Rotation Character Irreducibility |

### Burnside Ring Prime Spectrum, Gluck–Yoshida Idempotents, Sylow Support, and Dress Solvability

`PaperLib.GroupTheory.Sylow.BurnsideIdempotentSylow.BurnsidePrimeIdempotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sylow/BurnsideIdempotentSylow/BurnsidePrimeIdempotent.lean) · 33 public theorems · 19 definitions · 1,064 lines

This module builds on `PaperLib.GroupTheory.Sylow.BurnsideIdempotentSylow.BurnsideSylowLift` to develop Dress prime ideals of `BurnsideRing G`, Gluck–Yoshida Möbius-inversion idempotents, `p`-local Sylow transfer surjectivity, and Dress's connectedness criterion for finite solvable groups.

**Main definitions**

- `PaperLib.AlgebraicTopology.GenuineBurnsideTomDieck.gluckRatIdempotent`: Gluck–Yoshida rational idempotents in `ℚ ⊗[ℤ] BurnsideRing G` via `IncidenceAlgebra.mu`.
- `PaperLib.AlgebraicTopology.GenuineBurnsideTomDieck.pLocalBurnsideIdempotent`: `p`-local primitive Burnside idempotents in `ℤ_{(p)} ⊗[ℤ] BurnsideRing G` indexed by `p`-perfect classes.
- `PaperLib.AlgebraicTopology.GenuineBurnsideTomDieck.burnsideCharZeroPrime`, `burnsideCharPrime`: characteristic-zero and characteristic-`p` prime ideals of `BurnsideRing G`.

**Main results**

- `PaperLib.AlgebraicTopology.GenuineBurnsideTomDieck.gluckIdempotent_perfectSubgroup_formula`: rational and `p`-local Burnside idempotent orthogonality, completeness, and block connectedness.
- `PaperLib.AlgebraicTopology.GenuineBurnsideTomDieck.burnside_primeSpectrum_classification`, `burnsideCharZeroPrime_le_burnsideCharPrime_iff`: Dress prime spectrum classification and specialization criterion.
- `PaperLib.AlgebraicTopology.GenuineBurnsideTomDieck.sylowTransfer_surjective_pLocal`: surjectivity of `p`-localized Sylow transfer.
- `PaperLib.AlgebraicTopology.GenuineBurnsideTomDieck.dressSolvability_burnsideConnected_iff`: Dress theorem `Group.IsSolvable G ↔ ConnectedSpace (PrimeSpectrum (BurnsideRing G))`.

**Sources**: [Gluck 1981](https://doi.org/10.1215/ijm/1256047365), *Idempotent formula for the Burnside algebra with applications to the p-subgroup simplicial complex*; [Yoshida 1983](https://doi.org/10.1016/0021-8693(83)90019-4), *Idempotents of Burnside rings and dress induction theorem*; [Dress 1969](https://doi.org/10.1007/bf01110213), *A characterisation of solvable groups*; [tom Dieck 1979](https://doi.org/10.1007/bfb0085965), *Transformation Groups and Representation Theory*


### `p`-Perfect Residuals, Fixed-Point Congruences, and Sylow `p`-Lifts in Burnside Rings

`PaperLib.GroupTheory.Sylow.BurnsideIdempotentSylow.BurnsideSylowLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sylow/BurnsideIdempotentSylow/BurnsideSylowLift.lean) · 23 public theorems · 3 definitions · 481 lines

Under standard Lean axioms, this module develops the `p`-perfect residual subgroup `O^p(H)` of a subgroup `H ≤ G`, the mod-`p` Burnside mark congruence `φ_H(a) ≡ φ_{O^p(H)}(a) (mod p)`, and Sylow `p`-lifts `K_p ≤ N_G(K)` for `p`-perfect subgroups `K ≤ G`.

**Main definitions**

- `PaperLib.AlgebraicTopology.GenuineBurnsideTomDieck.pPerfectCore`, `IsPPerfect`: the `p`-residual subgroup `O^p(H)` and predicate `O^p(H) = H`.
- `PaperLib.AlgebraicTopology.GenuineBurnsideTomDieck.sylowLiftSubgroup`: Sylow `p`-lift `K_p ≤ N_G(K)` for a Sylow `p`-subgroup of `W_G(K)`.

**Main results**

- `PaperLib.AlgebraicTopology.GenuineBurnsideTomDieck.pPerfectCore_conj_smul`, `pPerfectCore_mono`, `pPerfectCore_idem`: conjugation equivariance, monotonicity, and idempotence of `O^p`.
- `PaperLib.AlgebraicTopology.GenuineBurnsideTomDieck.mark_pPerfectCore_modEq`: mod-`p` Burnside mark congruence between `H` and `O^p(H)`.
- `PaperLib.AlgebraicTopology.GenuineBurnsideTomDieck.pPerfectCore_sylowLiftSubgroup`, `not_dvd_weylCard_sylowLiftSubgroup`, `mark_basis_sylowLiftSubgroup_mod_p_ne_zero`, `mark_basis_sylowLiftSubgroup_eq_zero_of_not_le`: Dress prime-specialization properties of Sylow `p`-lifts.

**Sources**: [Dress 1969](https://doi.org/10.1007/bf01110213), *A characterisation of solvable groups*; [Yoshida 1983](https://doi.org/10.1016/0021-8693(83)90019-4), *Idempotents of Burnside rings and dress induction theorem*; [tom Dieck 1979](https://doi.org/10.1007/bfb0085965), *Transformation Groups and Representation Theory*


### Frattini Argument, Nilpotency, Sylow Non-Simplicity, Burnside Transfer, and Hall Theory

`PaperLib.GroupTheory.Sylow.FrattiniBurnsideHall.FrattiniHallSolvable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sylow/FrattiniBurnsideHall/FrattiniHallSolvable.lean) · 36 public theorems · 0 definitions · 1,263 lines

A unified development of five classical pillars of finite group theory built on Mathlib and `PaperLib.GroupTheory.Finite.Hall` under standard Lean axioms:

1. **The Frattini Argument**: for a finite group $G$, normal subgroup $N \trianglelefteq G$, prime $p$, and $P \in \mathrm{Syl}_p(N)$ (or $P \in \mathrm{Syl}_p(G)$ with $P \le N$), both the join characterization $N \vee N_G(P) = G$ and the elementwise factorization $G = N \cdot N_G(P)$.
2. **Self-Normalizing Sylow Overgroups**: if $N_G(P) \le H \le G$ for $P \in \mathrm{Syl}_p(G)$, then $N_G(H) = H$ via the Frattini argument applied to $H \trianglelefteq N_G(H)$; in particular, $N_G(N_G(P)) = N_G(P)$.
3. **Five-Fold Equivalence for Finite Nilpotent Groups**: `List.TFAE` linking nilpotency of $G$, normality of all Sylow subgroups, internal direct-product decomposition into Sylow subgroups, containment $[G, G] \le \Phi(G)$ of the commutator subgroup in the Frattini subgroup, and subnormality of every subgroup of $G$, together with standalone biconditionals.
4. **Sylow Non-Simplicity Criteria**: no finite group of order $p q$, $p^2 q$, or $p q r$ (for any primes $p, q, r$) is simple.
5. **Burnside's Abelian-Sylow Transfer Theorem**: if $N_G(P) \le C_G(P)$ (equivalently $P \le Z(N_G(P))$), the Sylow transfer homomorphism $G \to P$ is surjective and its kernel is a normal $p$-complement, yielding the smallest-prime cyclic Sylow normal $p$-complement corollary.
6. **Philip Hall's Solvable Theorems**: existence, conjugacy, dominance, and complementation of Hall $\pi$-subgroups in finite solvable groups for arbitrary prime sets $\pi \subseteq \mathbb{N}$.
7. **Concrete Non-Vacuity Witnesses**: explicit witnesses on $\mathrm{Sym}(3)$, $\mathbb{Z}/6\mathbb{Z}$, $A_4$, $\mathrm{Sym}(4)$, and $\mathrm{Sym}(3) \times \mathbb{Z}/5\mathbb{Z}$.

**Main results**

- `PaperLib.GroupTheory.SylowSmithArtin.frattiniArgument_sup_eq_top`
- `PaperLib.GroupTheory.SylowSmithArtin.frattiniArgument_normalizer_mul`
- `PaperLib.GroupTheory.SylowSmithArtin.frattiniArgument_sup_eq_top_of_le`
- `PaperLib.GroupTheory.SylowSmithArtin.frattiniArgument_normalizer_mul_of_le`
- `PaperLib.GroupTheory.SylowSmithArtin.normalizer_eq_self_of_sylow_normalizer_le`
- `PaperLib.GroupTheory.SylowSmithArtin.sylow_normalizer_self_normalizing`
- `PaperLib.GroupTheory.SylowSmithArtin.nilpotent_tfae_normalSylow_frattini`
- `PaperLib.GroupTheory.SylowSmithArtin.isNilpotent_iff_commutator_le_frattini`
- `PaperLib.GroupTheory.SylowSmithArtin.isNilpotent_iff_forall_isSubnormal`
- `PaperLib.GroupTheory.SylowSmithArtin.isSimple_card_pq_p2q_false`
- `PaperLib.GroupTheory.SylowSmithArtin.isSimple_card_pq_false`
- `PaperLib.GroupTheory.SylowSmithArtin.isSimple_card_p2q_false`
- `PaperLib.GroupTheory.SylowSmithArtin.isSimple_card_pqr_of_lt`
- `PaperLib.GroupTheory.SylowSmithArtin.isSimple_card_pqr_false`
- `PaperLib.GroupTheory.SylowSmithArtin.burnside_normal_pComplement_of_normalizer_le_centralizer`
- `PaperLib.GroupTheory.SylowSmithArtin.burnside_normal_pComplement_of_min_prime_cyclic`
- `PaperLib.GroupTheory.SylowSmithArtin.hall_exists_conjugate_piSubgroup_of_solvable`

**Sources**: Gorenstein 2007, *Finite Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Doerk & Hawkes 1992](https://doi.org/10.1515/9783110870138), *Finite Soluble Groups*


### Quaternion Sylow Towers and Induced Rotation Character Irreducibility

`PaperLib.GroupTheory.Sylow.QuaternionSylowTowerInterop.QuaternionSylowCharacter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sylow/QuaternionSylowTowerInterop/QuaternionSylowCharacter.lean) · 62 public theorems · 7 definitions · 1,180 lines

This module bridges generalized quaternion group infrastructure (`TauCeti.quaternionElements`, `TauCeti.quaternionCosetParity`, `TauCeti.quaternionRotations`, `TauCeti.quaternionRotationsMulEquiv`, `TauCeti.quaternionRotationChar`, and `TauCeti.quaternionGroupTwoRotationChar`) with finite supersolvable Sylow-tower theory (`Group.IsSupersolvable`, `Group.IsPClosed`, `Subgroup.pCore`, `Subgroup.piCore`) and induced character theory (`TauCeti.ClassFunction`, `Subgroup.indClassFunction`, `TauCeti.indFDRep`, `TauCeti.ClassFunction.characterPairing`, `TauCeti.irreducibleCharacters`) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.GroupTheory.Sylow.quaternionRotationClassFunction`: rotation linear character viewed as a complex class function on `TauCeti.quaternionRotations n`.
- `PaperLib.GroupTheory.Sylow.quaternionInducedRotationChar`: $2$-dimensional complex class function on `QuaternionGroup n` induced from `quaternionRotationClassFunction`.
- `PaperLib.GroupTheory.Sylow.quaternionRotationFDRep`: $1$-dimensional complex `FDRep` on `TauCeti.quaternionRotations n` attached to a $(2n)$-th root of unity.
- `PaperLib.GroupTheory.Sylow.quaternionInducedRotationFDRep`: induced $2$-dimensional complex `FDRep` of `QuaternionGroup n`.
- `PaperLib.GroupTheory.Sylow.quaternionTwoInducedFDRep`: specialization to $Q_8$ (`QuaternionGroup 2`) induced from `TauCeti.quaternionGroupTwoRotationChar`.

**Main results**

- `PaperLib.GroupTheory.Sylow.quaternionGroup_isSupersolvable`, `PaperLib.GroupTheory.Sylow.quaternionGroup_twoPower_isSupersolvable`, `PaperLib.GroupTheory.Sylow.quaternionGroup_twoPower_isPGroup_two`, `PaperLib.GroupTheory.Sylow.quaternionGroup_twoPower_isNilpotent`, `PaperLib.GroupTheory.Sylow.quaternionGroup_normal_of_le_rotations`: supersolvability of every `QuaternionGroup n`, $2$-group nilpotency at $n = 2^k$, and normality inside the rotation subgroup.
- `PaperLib.GroupTheory.Sylow.quaternionGroup_sylow_le_rotations_of_odd_prime`, `PaperLib.GroupTheory.Sylow.quaternionGroup_oddSylow_normal`, `PaperLib.GroupTheory.Sylow.quaternionGroup_oddSylow_isPClosed`, `PaperLib.GroupTheory.Sylow.quaternionGroup_oddSylow_eq_pCore`, `PaperLib.GroupTheory.Sylow.quaternionGroup_oddSylow_normalHall`: odd-prime Sylow containment in `TauCeti.quaternionRotations n`, normality, $p$-closure, and normal Hall $\{p\}$-subgroup structure.
- `PaperLib.GroupTheory.Sylow.quaternionGroup_maxPrime_isPClosed`, `PaperLib.GroupTheory.Sylow.quaternionGroup_maxPrime_pCore_isHall`, `PaperLib.GroupTheory.Sylow.quaternionGroup_maxPrime_sylow_normal`, `PaperLib.GroupTheory.Sylow.quaternionGroup_oddPiCore_normal_cyclic_hall`, `PaperLib.GroupTheory.Sylow.quaternionGroup_three_sylowTower_separation`: largest-prime Sylow towers, cyclic normal Hall $2'$-core `Subgroup.piCore ({2}ᶜ) (QuaternionGroup n)`, and the $Q_{12}$ ($3$-closed, not $2$-closed) separation theorem.
- `PaperLib.GroupTheory.Sylow.quaternionInducedRotationChar_a`, `PaperLib.GroupTheory.Sylow.quaternionInducedRotationChar_xa`, `PaperLib.GroupTheory.Sylow.quaternionRotationChar_classFunction_orthog`, `PaperLib.GroupTheory.Sylow.quaternionInducedRotationChar_sum_quaternionElements`, `PaperLib.GroupTheory.Sylow.quaternionInducedRotationChar_self_pairing_eq_one`, `PaperLib.GroupTheory.Sylow.quaternionInducedRotationFDRep_isIrreducible`, `PaperLib.GroupTheory.Sylow.quaternionInducedRotationFDRep_faithful_of_isPrimitiveRoot`: character values, exact Schur inner-product formula `⟨Ind(χ₁), Ind(χ₂)⟩ = δ_{ζ₁, ζ₂} + δ_{ζ₁, ζ₂⁻¹}`, irreducibility for `ζ ^ 2 ≠ 1`, and faithfulness for primitive $(2n)$-th roots of unity.
- `PaperLib.GroupTheory.Sylow.quaternionTwoRotationChar_irreducible_normOne`: $Q_8$ specialization with dimension $2$, character values `2, 0, -2, 0` on rotations and `0` on `xa i`, faithfulness, norm-one pairing, irreducibility, and membership in `TauCeti.irreducibleCharacters ℂ (QuaternionGroup 2)`.

**Sources**: [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; Gorenstein 2007, *Finite Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*


