# Real Matrix

Area `PaperLib.AlgebraicGeometry.RealMatrix` of DeepMind's PaperLib: 9 modules, 378 public theorems, 120 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BargeGhys` | 51 | Barge–Ghys Automorphy Cocycle Quasimorphism on `SÕ^∘(2, ρ)` |
| `LinearAction` | 40 | Real Matrix Compact Factors, Strong Irreducibility, and Direct-Sum Irreducibility |
| `Orthogonal` | 37 | Indefinite Orthogonal Groups, Irreducibility, and Arithmetic Orthogonal Lattices |
| `OrthogonalLattice` | 5 | Unconditional General Signature Arithmetic Orthogonal Lattices |
| `SpecialLinear` | 46 | Real and Integer Special Linear Subgroups in `GL (Fin d) ℝ` |
| `SpecialOrthogonalStructure` | 5 | Zariski Connectedness and Absence of Compact Factors for `SO(p, q)` and `SO(Q_{μ,ν})` |
| `TubeCover` | 38 | Simply-Connected Phase Lifts, Quadratic Winding Bound, and Central `ℤ`-Cover of `SO^∘(2, ρ)` |
| `TubeDomain` | 63 | Signature-`(2, ρ)` Identity Component and Hermitian Tube Domain |
| `Zariski` | 93 | Real Matrix Zariski Topology, Closure, Polynomial Maps, and Connectedness |

### Barge–Ghys Automorphy Cocycle Quasimorphism on `SÕ^∘(2, ρ)`

`PaperLib.AlgebraicGeometry.RealMatrix.BargeGhys` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RealMatrix/BargeGhys.lean) · 51 public theorems · 9 definitions · 581 lines

This module defines the Barge–Ghys automorphy cocycle quasimorphism `Φ_z : SÕ^∘(2, ρ) → ℝ` associated to each basepoint `z ∈ T_ρ` (`ρ ≥ 1`), proves its exact cocycle law, uniform defect bound `≤ 1` (hence also `≤ ρ + 3`), and basepoint-independent homogenization `bargeGhysHomog : SÕ^∘(2, ρ) → ℝ` using `PaperLib.GroupTheory.BoundedCohomology.Quasimorphism`. It also constructs the lifted `SO(2)` rotation one-parameter subgroup `rotCover : ℝ → SÕ^∘(2, ρ)` and an explicit index-2 separation witness `negPosFlip ∈ SO(2, ρ)(ℝ) \ SO^∘(2, ρ)`.

**Main declarations**

- `RealMatrix.bargeGhysPhi`: the Barge–Ghys automorphy phase function `Φ_z : SÕ^∘(2, ρ) → ℝ`, satisfying the exact cocycle identity `RealMatrix.bargeGhysPhi_mul`, uniform basepoint variation `RealMatrix.abs_bargeGhysPhi_sub_le_one`, and `Group.IsQuasimorphismWith 1 (bargeGhysPhi z)`.
- `RealMatrix.bargeGhysHomog`: the canonical basepoint-independent homogeneous quasimorphism on `SÕ^∘(2, ρ)`, with defect at most `2` and shift `Φ̄(g · z^k) = Φ̄(g) + k` under the central `ℤ`-action.
- `RealMatrix.rotSO2Rho`, `RealMatrix.rotCover`: the `SO(2)` rotation one-parameter subgroup stabilizing `baseTubeDomain ρ` and its lift to `SÕ^∘(2, ρ)`, satisfying `bargeGhysHomog ρ (rotCover ρ (Multiplicative.ofAdd t)) = t` and proving `bargeGhysHomog ρ ≠ 0`.
- `RealMatrix.negPosFlip`, `RealMatrix.so2RhoPos_lt_specialOrthogonalPQ`, `RealMatrix.mem_so2RhoPos_or_mul_negPosFlip_mem_so2RhoPos`: explicit separation witness and index-2 coset dichotomy for `SO^∘(2, ρ) < SO(2, ρ)(ℝ)`.

**Sources**: [Frigerio 2017](https://doi.org/10.1090/surv/227), *Bounded Cohomology of Discrete Groups*; [Satake 1981](https://doi.org/10.1515/9781400856800), *Algebraic Structures of Symmetric Domains*; [Barge & Ghys 1992](https://doi.org/10.1007/bf01934324), *Cocycles d'Euler et de Maslov*; [Burger, Iozzi & Wienhard 2010](https://doi.org/10.4007/annals.2010.172.517), *Surface group representations with maximal Toledo invariant*; [Clerc & Ørsted 2003](https://doi.org/10.4310/ajm.2003.v7.n2.a7), *The Gromov norm of the Kaehler class and the Maslov index*


### Real Matrix Compact Factors, Strong Irreducibility, and Direct-Sum Irreducibility

`PaperLib.AlgebraicGeometry.RealMatrix.LinearAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RealMatrix/LinearAction.lean) · 40 public theorems · 16 definitions · 980 lines

This module develops boundedness criteria for real matrices (entrywise, Frobenius, and `L∞` operator norms), absence of compact algebraic factors for subgroups of `GL (Fin N) ℝ`, subspace stabilizers, irreducible and strongly irreducible linear actions, direct-sum irreducibility, the algebraic Borel-density transfer interface, and explicit `[Nontrivial]` separation witnesses.

**Main declarations**

- `RealMatrix.isBounded_matrix_iff`, `RealMatrix.isBounded_matrix_iff_frobenius`, `RealMatrix.isBounded_matrix_iff_linftyOp`: equivalence of `Bornology.IsBounded` in `Matrix (Fin N) (Fin N) ℝ` with uniform entrywise, Frobenius, and `L∞` operator norm bounds.
- `RealMatrix.HasNoCompactFactors`, `RealMatrix.hasNoCompactFactors_zariskiClosure_image_of_isPolyGroupHom`: absence of nontrivial bounded polynomial homomorphisms and its stability under polynomial group homomorphisms.
- `RealMatrix.stabilizerSubmodule`, `RealMatrix.isMatrixZariskiClosed_stabilizerSubmodule`, `RealMatrix.IsIrreducibleLinearAction`, `RealMatrix.IsStronglyIrreducible`, `RealMatrix.isStronglyIrreducible_of_isZariskiConnected_of_isIrreducibleLinearAction`: Zariski closedness of subspace stabilizers and strong irreducibility from Zariski connectedness and irreducibility of the Zariski closure.
- `RealMatrix.isIrreducibleLinearAction_directSum`: general direct-sum irreducibility criterion for a subgroup `G ≤ GL(V × W)` containing a product `H × K` of irreducible actions with `1 < finrank ℝ W` and neither summand `G`-invariant.
- `RealMatrix.BorelDensityProp`: algebraic Zariski-density interface and transfer theorems for connectedness, strong irreducibility, infiniteness, finite-index subgroups, and polynomial images.
- Separation witnesses: `RealMatrix.upperUnitriangularTwo`, `RealMatrix.soTwoSubgroup`, `RealMatrix.slTwoSubgroup`, `RealMatrix.monomialTwoSubgroup`.

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Zimmer 1984](https://doi.org/10.1007/978-1-4684-9488-4), *Ergodic Theory and Semisimple Groups*; [Borel 1960](https://doi.org/10.2307/1970150), *Density Properties for Certain Subgroups of Semi-Simple Groups Without Compact Components*; [Platonov & Rapinchuk 1994](https://doi.org/10.1016/s0079-8169(08)x6121-5), *Algebraic Groups and Number Theory*


### Indefinite Orthogonal Groups, Irreducibility, and Arithmetic Orthogonal Lattices

`PaperLib.AlgebraicGeometry.RealMatrix.Orthogonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RealMatrix/Orthogonal.lean) · 37 public theorems · 22 definitions · 1,419 lines

This module develops diagonal indefinite quadratic forms $Q_{\mu,\nu}$ on $\mathbb{R}^{p+q}$, their real and integer special orthogonal groups $\mathrm{SO}(p, q)(\mathbb{R})$ and $\mathrm{SO}(Q_{\mu,\nu})(\mathbb{R})$, diagonal scaling conjugacy and conjugacy invariance of Zariski-geometric linear-action properties, real irreducibility of $\mathrm{SO}(p, q)(\mathbb{R})$ and $\mathrm{SO}(Q_{\mu,\nu})(\mathbb{R})$ for $p, q \ge 1$ and $p + q \ge 3$, the (Lean with standard axioms) arithmetic orthogonal lattice interface `HasArithmeticOrthogonalLattice`, and an unconditional signature $(2, 1)$ arithmetic lattice witness via the spin homomorphism $\mathrm{SL}_2(\mathbb{R}) \to \mathrm{SO}(2, 1)(\mathbb{R})$.

**Main declarations**

- `RealMatrix.indefiniteDiagWeights`, `RealMatrix.signatureDiagWeights`, `RealMatrix.indefiniteQuadForm`: diagonal indefinite quadratic forms and their splitting, scaling, and dot-product identities.
- `RealMatrix.specialOrthogonalDiag`, `RealMatrix.specialOrthogonalPQ`, `RealMatrix.specialOrthogonalIndefinite`, `RealMatrix.indefiniteScaleGL`: diagonal special orthogonal groups, Zariski closedness, quadratic-form invariance, and scaling conjugacy.
- `RealMatrix.isIrreducibleLinearAction_conj`, `RealMatrix.isStronglyIrreducible_conj`, `RealMatrix.isZariskiConnected_conj`, `RealMatrix.hasNoCompactFactors_conj`: conjugacy invariance in `GL (Fin N) ℝ`.
- `RealMatrix.isIrreducibleLinearAction_specialOrthogonal`, `RealMatrix.isIrreducibleLinearAction_specialOrthogonalPQ`, `RealMatrix.isIrreducibleLinearAction_specialOrthogonalIndefinite`: real irreducibility of compact $\mathrm{SO}(n)$ ($n \ge 1$) and indefinite $\mathrm{SO}(p, q)$ / $\mathrm{SO}(Q_{\mu,\nu})$ ($p, q \ge 1$, $p + q \ge 3$).
- `RealMatrix.HasArithmeticOrthogonalLattice`, `RealMatrix.exists_fg_stronglyIrreducible_of_hasArithmeticOrthogonalLattice`: proved in Lean with standard axioms, arithmetic orthogonal lattice predicate and extraction of strongly irreducible finitely generated subgroups.
- `RealMatrix.unipotentOrthogonalIntSubgroup`, `RealMatrix.unipotentOrthogonalIntSubgroup_map_le_specialOrthogonalPQ`, `RealMatrix.isZariskiConnected_zariskiClosureGL_unipotentOrthogonalIntSubgroup`, `RealMatrix.hasNoCompactFactors_zariskiClosureGL_unipotentOrthogonalIntSubgroup`, `RealMatrix.hasArithmeticOrthogonalLattice_two_one`, `RealMatrix.isStronglyIrreducible_unipotentOrthogonalIntSubgroup_two_one`: unconditional signature $(2, 1)$ arithmetic lattice witness.
- `RealMatrix.not_isIrreducibleLinearAction_specialOrthogonalPQ_one_one`: sharpness witness showing $p + q \ge 3$ is necessary for irreducibility of $\mathrm{SO}(p, q)$.

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Platonov & Rapinchuk 1994](https://doi.org/10.1016/s0079-8169(08)x6121-5), *Algebraic Groups and Number Theory*; [Borel & Harish-Chandra 1962](https://doi.org/10.2307/1970210), *Arithmetic Subgroups of Algebraic Groups*; [Borel 1960](https://doi.org/10.2307/1970150), *Density Properties for Certain Subgroups of Semi-Simple Groups Without Compact Components*


### Unconditional General Signature Arithmetic Orthogonal Lattices

`PaperLib.AlgebraicGeometry.RealMatrix.OrthogonalLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RealMatrix/OrthogonalLattice.lean) · 5 public theorems · 16 definitions · 1,474 lines

This module establishes the unconditional existence of finitely generated arithmetic orthogonal lattices for every positive-weighted diagonal indefinite quadratic form `Q_{μ,ν}(z) = ∑ i, μ i * z_i^2 - ∑ j, ν j * z_{p + j}^2` with `1 ≤ p`, `1 ≤ q`, and `3 ≤ p + q`.

**Main declarations**

- `RealMatrix.isClosed_of_isMatrixZariskiClosed`: Zariski-closed matrix sets are Euclidean closed.
- `RealMatrix.isZariskiConnected_zariskiClosureGL_iSup`: Zariski connectedness is preserved under Zariski closures of nonempty subgroup joins.
- `RealMatrix.hasNoCompactFactors_zariskiClosureGL_iSup`: absence of compact factors is preserved under Zariski closures of subgroup joins.
- `RealMatrix.hasArithmeticOrthogonalLattice`: unconditional arithmetic orthogonal lattice for all `1 ≤ p`, `1 ≤ q`, `3 ≤ p + q` and positive integer weights `μ`, `ν`.
- `RealMatrix.exists_fg_stronglyIrreducible_indefiniteQuadForm`: unconditional finitely generated strongly irreducible integral subgroup preserving `Q_{μ,ν}`.

**Sources**: [Platonov & Rapinchuk 1994](https://doi.org/10.1016/s0079-8169(08)x6121-5), *Algebraic Groups and Number Theory*; [Zimmer 1984](https://doi.org/10.1007/978-1-4684-9488-4), *Ergodic Theory and Semisimple Groups*; [Borel & Harish-Chandra 1962](https://doi.org/10.2307/1970210), *Arithmetic Subgroups of Algebraic Groups*; [Borel 1960](https://doi.org/10.2307/1970150), *Density Properties for Certain Subgroups of Semi-Simple Groups Without Compact Components*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*


### Real and Integer Special Linear Subgroups in `GL (Fin d) ℝ`

`PaperLib.AlgebraicGeometry.RealMatrix.SpecialLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RealMatrix/SpecialLinear.lean) · 46 public theorems · 7 definitions · 932 lines

This module develops the canonical real and integer special linear subgroups inside `GL (Fin d) ℝ`, finite generation of `SL(ι, ℤ)`, Zariski density of `SL(d, ℤ)` in `SL(d, ℝ)`, Zariski connectedness and absence of compact factors for `SL(d, ℝ)`, and irreducibility of the standard, adjoint conjugation, and symmetric congruence representations of `SL(d, ℝ)`.

**Main declarations**

- `RealMatrix.intToRealGL`: canonical injective embedding `GL (Fin N) ℤ →* GL (Fin N) ℝ`.
- `RealMatrix.specialLinearSubgroup`, `RealMatrix.specialLinearIntSubgroup`, `RealMatrix.specialLinearIntSubgroupReal`: the subgroups `SL(d, ℝ) ≤ GL (Fin d) ℝ`, `SL(d, ℤ) ≤ GL (Fin d) ℤ`, and `SL(d, ℤ) ≤ GL (Fin d) ℝ`, with Zariski closedness of `SL(d, ℝ)` (`isMatrixZariskiClosed_specialLinearSubgroup`, `zariskiClosureGL_specialLinearSubgroup`).
- `RealMatrix.fg_specialLinearGroup_int`, `RealMatrix.fg_specialLinearIntSubgroup`, `RealMatrix.fg_specialLinearIntSubgroupReal`: finite generation of `SL(ι, ℤ)` and its embedded images in `GL (Fin d) ℤ` and `GL (Fin d) ℝ` via unit transvections.
- `RealMatrix.zariskiClosureGL_specialLinearIntSubgroupReal`, `RealMatrix.borelDensityProp_specialLinearSubgroup`: Zariski density of `SL(d, ℤ)` in `SL(d, ℝ)`.
- `RealMatrix.isZariskiConnected_specialLinearSubgroup`, `RealMatrix.hasNoCompactFactors_specialLinearSubgroup`: Zariski connectedness and absence of compact algebraic factors for `SL(d, ℝ)`.
- `RealMatrix.isIrreducibleLinearAction_specialLinearSubgroup`, `RealMatrix.isStronglyIrreducible_specialLinearSubgroup`, `RealMatrix.isStronglyIrreducible_specialLinearIntSubgroupReal`: irreducibility and strong irreducibility of the standard action on `ℝ^d` (`1 ≤ d`).
- `RealMatrix.tracelessSubmodule`, `RealMatrix.eq_bot_or_eq_top_of_sl_conj_invariant`: irreducibility of the conjugation action of `SL(d, ℝ)` on traceless matrices (`2 ≤ d`).
- `RealMatrix.symmetricSubmodule`, `RealMatrix.eq_bot_or_eq_top_of_sl_cong_invariant`: irreducibility of the congruence action of `SL(d, ℝ)` on symmetric matrices (`2 ≤ d`).
- Nontriviality, infiniteness, and separation witnesses for `d ≥ 2`.

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Zimmer 1984](https://doi.org/10.1007/978-1-4684-9488-4), *Ergodic Theory and Semisimple Groups*; [Borel 1960](https://doi.org/10.2307/1970150), *Density Properties for Certain Subgroups of Semi-Simple Groups Without Compact Components*; [Borel & Harish-Chandra 1962](https://doi.org/10.2307/1970210), *Arithmetic Subgroups of Algebraic Groups*; [Platonov & Rapinchuk 1994](https://doi.org/10.1016/s0079-8169(08)x6121-5), *Algebraic Groups and Number Theory*


### Zariski Connectedness and Absence of Compact Factors for `SO(p, q)` and `SO(Q_{μ,ν})`

`PaperLib.AlgebraicGeometry.RealMatrix.SpecialOrthogonalStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RealMatrix/SpecialOrthogonalStructure.lean) · 5 public theorems · 14 definitions · 1,476 lines

This module proves that the standard indefinite special orthogonal group `SO(p, q)(ℝ)` and every positive-weighted diagonal indefinite special orthogonal group `SO(Q_{μ,ν})(ℝ)` are Zariski connected for all `p, q : ℕ`, and have no compact algebraic factors whenever `1 ≤ p`, `1 ≤ q`, and `3 ≤ p + q`.

**Main declarations**

- `RealMatrix.isZariskiConnected_specialOrthogonalPQ`: Zariski connectedness of `glMatrixSet (specialOrthogonalPQ p q)` for all `p, q : ℕ`.
- `RealMatrix.hasNoCompactFactors_specialOrthogonalPQ`: absence of compact factors for `specialOrthogonalPQ p q` whenever `1 ≤ p`, `1 ≤ q`, and `3 ≤ p + q`.
- `RealMatrix.isZariskiConnected_specialOrthogonalIndefinite`: Zariski connectedness of `glMatrixSet (specialOrthogonalIndefinite μ ν)` for all strictly positive weights `μ`, `ν`.
- `RealMatrix.hasNoCompactFactors_specialOrthogonalIndefinite`: absence of compact factors for `specialOrthogonalIndefinite μ ν` whenever `1 ≤ p`, `1 ≤ q`, `3 ≤ p + q`, and `μ`, `ν` are strictly positive.
- `RealMatrix.not_hasNoCompactFactors_specialOrthogonalPQ_two_zero`: sharpness witness showing that compact `SO(2, 0)(ℝ)` fails `HasNoCompactFactors`.

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Platonov & Rapinchuk 1994](https://doi.org/10.1016/s0079-8169(08)x6121-5), *Algebraic Groups and Number Theory*; [Borel 1960](https://doi.org/10.2307/1970150), *Density Properties for Certain Subgroups of Semi-Simple Groups Without Compact Components*; [Borel & Harish-Chandra 1962](https://doi.org/10.2307/1970210), *Arithmetic Subgroups of Algebraic Groups*; [Zimmer 1984](https://doi.org/10.1007/978-1-4684-9488-4), *Ergodic Theory and Semisimple Groups*


### Simply-Connected Phase Lifts, Quadratic Winding Bound, and Central `ℤ`-Cover of `SO^∘(2, ρ)`

`PaperLib.AlgebraicGeometry.RealMatrix.TubeCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RealMatrix/TubeCover.lean) · 38 public theorems · 8 definitions · 572 lines

This module develops continuous phase lifts `turnShift` of circle-valued maps on the contractible tube domain `T_ρ` (`ρ ≥ 1`), proves the sharp uniform quadratic winding bound `|turnShift (automorphyCircle g) z₁ z₂| ≤ 1` for the automorphy cocycle of `SO^∘(2, ρ)`, and constructs the canonical central `ℤ`-extension `SÕ^∘(2, ρ)` together with its exact sequence `1 → ℤ → SÕ^∘(2, ρ) → SO^∘(2, ρ) → 1`.

**Main declarations**

- `RealMatrix.circleUnit`, `RealMatrix.automorphyCircle`: unit-circle normalization of `ℂˣ` and the continuous map `z ↦ j_z(g) / ‖j_z(g)‖` on `TubeDomain2Rho ρ`.
- `RealMatrix.angleLift`, `RealMatrix.turnShift`: unique continuous real lift along `Circle.exp` on the simply connected domain `T_ρ`, satisfying triangle additivity, multiplicativity, and naturality under continuous self-maps.
- `RealMatrix.abs_turnShift_automorphyCircle_le_one`: uniform quadratic winding bound `≤ 1` for the automorphy cocycle along straight segments in `T_ρ`.
- `RealMatrix.automorphyTwoCocycle`, `RealMatrix.SO2RhoCover`, `RealMatrix.centerEmbed`, `RealMatrix.proj`, `RealMatrix.ker_proj_eq_range_centerEmbed`: bounded real 2-cocycle on `SO^∘(2, ρ)` and the canonical central `ℤ`-extension `SÕ^∘(2, ρ)`.

**Sources**: [Frigerio 2017](https://doi.org/10.1090/surv/227), *Bounded Cohomology of Discrete Groups*; [Satake 1981](https://doi.org/10.1515/9781400856800), *Algebraic Structures of Symmetric Domains*; [Barge & Ghys 1992](https://doi.org/10.1007/bf01934324), *Cocycles d'Euler et de Maslov*; [Clerc & Ørsted 2003](https://doi.org/10.4310/ajm.2003.v7.n2.a7), *The Gromov norm of the Kaehler class and the Maslov index*; [Domic & Toledo 1987](https://doi.org/10.1007/bf01450839), *The Gromov norm of the Kaehler class of symmetric domains*; [Burger, Iozzi & Wienhard 2010](https://doi.org/10.4007/annals.2010.172.517), *Surface group representations with maximal Toledo invariant*


### Signature-`(2, ρ)` Identity Component and Hermitian Tube Domain

`PaperLib.AlgebraicGeometry.RealMatrix.TubeDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RealMatrix/TubeDomain.lean) · 63 public theorems · 18 definitions · 1,233 lines

This module develops the real and complexified standard indefinite bilinear pairings of signature `(p, q)`, the algebraic characterization of the identity component `SO^∘(2, ρ) ≤ SO(2, ρ)(ℝ)`, the convex open Hermitian symmetric tube domain `T_ρ` (`ρ ≥ 1`), its quadratic period embedding into the signature-`(2, ρ)` quadric, and the continuous action of `SO^∘(2, ρ)` on `T_ρ` together with its nonvanishing `ℂˣ`-valued automorphy cocycle `j_z(g)`.

**Main declarations**

- `RealMatrix.indefiniteBilin`, `RealMatrix.indefiniteBilinC`: standard signature-`(p, q)` real and complexified bilinear pairings specializing on the diagonal to `RealMatrix.indefiniteQuadForm` and preserved by `RealMatrix.specialOrthogonalPQ p q`.
- `RealMatrix.posBlock`, `RealMatrix.so2RhoPos`: the upper-left `2 × 2` positive-definite block and the identity component `SO^∘(2, ρ) ≤ SO(2, ρ)(ℝ)` defined by `0 < (posBlock ρ g).det`.
- `RealMatrix.posDet`, `RealMatrix.isotropicW0`, `RealMatrix.lorentzWeight`, `RealMatrix.lorentzQuad`, `RealMatrix.lorentzBilinC`, `RealMatrix.tubeDomainSet`, `RealMatrix.TubeDomain2Rho`, `RealMatrix.baseTubeDomain`, `RealMatrix.tubeToPeriod`: the convex open tube domain `T_ρ` and its quadratic period embedding.
- `RealMatrix.periodAction`, `RealMatrix.automorphyCocycle`, `RealMatrix.tubeAction`, `RealMatrix.automorphyCocycle_mul`: the `SO^∘(2, ρ)` action on `T_ρ` and its automorphy cocycle.

**Sources**: [Satake 1981](https://doi.org/10.1515/9781400856800), *Algebraic Structures of Symmetric Domains*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Domic & Toledo 1987](https://doi.org/10.1007/bf01450839), *The Gromov norm of the Kaehler class of symmetric domains*; [Clerc & Ørsted 2003](https://doi.org/10.4310/ajm.2003.v7.n2.a7), *The Gromov norm of the Kaehler class and the Maslov index*; [Burger, Iozzi & Wienhard 2010](https://doi.org/10.4007/annals.2010.172.517), *Surface group representations with maximal Toledo invariant*


### Real Matrix Zariski Topology, Closure, Polynomial Maps, and Connectedness

`PaperLib.AlgebraicGeometry.RealMatrix.Zariski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/RealMatrix/Zariski.lean) · 93 public theorems · 10 definitions · 876 lines

This module develops the Zariski topology on `Matrix (Fin N) (Fin N) ℝ`, polynomial matrix maps, Zariski closures of subgroups of `GL (Fin N) ℝ`, polynomial group homomorphisms, and Zariski connectedness, built on `MvPolynomial.zariskiClosure ℝ` via `matrixCoordLinearEquiv`.

**Main declarations**

- `RealMatrix.matrixCoordLinearEquiv`, `RealMatrix.matrixEval`: coordinate equivalence and ring-homomorphic polynomial evaluation on `Matrix (Fin N) (Fin N) ℝ`.
- `RealMatrix.matrixVanishingIdeal`, `RealMatrix.matrixZariskiClosure`, `RealMatrix.IsMatrixZariskiClosed`: vanishing ideals, Zariski closure, closure laws, and Noetherian descending-chain stabilization (`antitone_isMatrixZariskiClosed_stabilizes`).
- `RealMatrix.IsPolyMatrixMap`, `RealMatrix.IsPolyGroupHom`: polynomial matrix maps and polynomial group homomorphisms with identity, composition, multiplication, preimage closedness, and Zariski-closure image inclusion.
- `RealMatrix.glMatrixSet`, `RealMatrix.zariskiClosureGL`: Zariski closure of a subgroup of `GL (Fin N) ℝ`, proving inverse closure unconditionally via `IsNoetherianRing`.
- `RealMatrix.IsZariskiConnected`: Zariski connectedness, polynomial-image and dense-superset stability, finite-index rigidity (`eq_of_isZariskiConnected_of_relIndex_ne_zero`, `zariskiClosureGL_eq_of_isZariskiConnected_of_relIndex_ne_zero`), and infiniteness of nontrivial subgroups with Zariski connected closure (`infinite_of_nontrivial_of_isZariskiConnected_zariskiClosure`).

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Borel 1960](https://doi.org/10.2307/1970150), *Density Properties for Certain Subgroups of Semi-Simple Groups Without Compact Components*; [Platonov & Rapinchuk 1994](https://doi.org/10.1016/s0079-8169(08)x6121-5), *Algebraic Groups and Number Theory*


