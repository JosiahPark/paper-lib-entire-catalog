# SU2

Area `PaperLib.RepresentationTheory.SU2` of DeepMind's PaperLib: 20 modules, 628 public theorems, 219 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ClebschGordan` | 45 | Chebyshev Character Star-Subalgebra, Quantum Triangle Selection, and Clebsch–Gordan Decomposition |
| `ClebschGordanCoeff` | 22 | SU(2) Clebsch–Gordan Coefficients: Racah Sum, Symmetries, and Hypergeometric Bridges |
| `EulerDecomposition` | 71 | Single-Qubit Pauli Rotations and Euler Angle Decompositions in `SU(2)` |
| `FiniteSubgroups` | 14 | Klein's Classification of Finite Subgroups of `unitary ℍ[ℝ]` and `SU(2)` |
| `FiniteSubgroups/Defs` | 46 | Canonical Finite Subgroups of $\mathrm{SU}(2)$ and $\mathrm{SO}(3)$ |
| `FiniteSubgroups/OrthogonalTwo` | 31 | Tautological Dihedral Representations and Finite Subgroups of $\mathrm{O}(2, \mathbb{R})$ |
| `FiniteSubgroups/PolyhedralCases` | 19 | Dihedral, Tetrahedral, and Octahedral Orbit Classification in $\mathrm{SO}(3, \mathbb{R})$ |
| `FiniteSubgroups/PolyhedralTower` | 16 | Normal Tower and Abelianizations of Polyhedral and Binary Polyhedral Subgroups |
| `FiniteSubgroups/RotationClassification` | 2 | Icosahedral Case and Complete Classification of Finite Subgroups of $\mathrm{SO}(3, \mathbb{R})$ |
| `FiniteSubgroups/SpherePoles` | 22 | Sphere Action, Pole Counting, and Orbit Geometry in $\mathrm{SO}(3, \mathbb{R})$ |
| `FiniteSubgroups/UnitaryClassification` | 4 | Classification of Finite Subgroups of $\mathrm{SU}(2)$ |
| `FrobeniusSchur` | 34 | Adams-Square Parity, Frobenius–Schur Dichotomy, and Peter–Weyl Skeleton of $\mathrm{SU}(2)$ |
| `McKayCorrespondence` | 48 | Classical McKay Correspondence for Finite Subgroups of $\mathrm{SU}(2)$ |
| `RotationDescent` | 51 | Central Spin Parity, Faithfulness Trichotomy, and Quotient Descent to `SO(3)` |
| `SatoTate` | 33 | Second-Kind Chebyshev Orthogonality, the Sato–Tate Law, and Catalan Moments on `SU(2)` |
| `SchwingerBoson` | 38 | Schwinger Two-Boson Realization of `su(2)` and Spin-`n/2` Coherent States |
| `Sl2StarRep` | 54 | Hermitian $\mathfrak{sl}_2$ $*$-Representations, Casimir Sectors, and Ladder Isometries |
| `TensorBranching` | 21 | Spin-$1/2$ Tensor-Power $\mathfrak{sl}_2$ System and $\mathrm{SU}(2)$ Ballot Branching |
| `UnitaryRigidity` | 31 | Weyl's Unitary Trick, Cyclic Rigidity, and the $\mathrm{Sp}(1) \to \mathrm{SO}(S^2)$ Double Cover |
| `WignerMatrix` | 26 | Wigner Small-$d$ and Big-$D$ Rotation Matrices |

### Chebyshev Character Star-Subalgebra, Quantum Triangle Selection, and Clebsch–Gordan Decomposition

`PaperLib.RepresentationTheory.SU2.ClebschGordan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SU2/ClebschGordan.lean) · 45 public theorems · 12 definitions · 876 lines

This module develops the multiplicative, involution, and tensor-product structure of the representation theory of $\mathrm{SU}(2)$ on top of the symmetric-power irreducibles `TauCeti.SU2.symPower`, the Chebyshev evaluation formula, Weyl integration, and exhaustion of finite-dimensional continuous irreducibles:

1. **Global reality, the Chebyshev character $*$-subalgebra, and polynomial isomorphism**: Every symmetric-power character $\chi_d$ is real-valued across all of $\mathrm{SU}(2)$ (`TauCeti.SU2.conj_character_symPower`), making `TauCeti.SU2.symPowerCharacter` self-adjoint in $C(\mathrm{SU}(2), \mathbb{C})$ and stabilizing `TauCeti.SU2.characterSpan` under pointwise conjugation. Evaluating complex polynomials at the trace character $\chi_1$ defines the injective unital $\mathbb{C}$-algebra homomorphism `TauCeti.SU2.traceEvalAlgHom`, whose range coincides with `TauCeti.SU2.characterSpan` and equips it with the structure of a commutative unital $*$-subalgebra `TauCeti.SU2.characterStarSubalgebra` isomorphic to $\mathbb{C}[X]$ via `TauCeti.SU2.polyEquivCharacterStarSubalgebra`, with $\mathbb{C}$-basis `TauCeti.SU2.characterSpanBasis` given by $(\chi_d)_{d \in \mathbb{N}}$.
2. **Clebsch–Gordan character formula**: Pointwise and in $C(\mathrm{SU}(2), \mathbb{C})$, products of irreducible characters decompose with multiplicity one as $\chi_m \cdot \chi_n = \sum_{k=0}^{\min(m, n)} \chi_{m + n - 2k}$ (`TauCeti.SU2.character_symPower_mul`, `TauCeti.SU2.symPowerCharacter_mul`).
3. **Quantum triangle admissibility and Haar trilinear selection rules**: `TauCeti.SU2.IsClebschGordanTriple` characterizes triples $(a, b, c) \in \mathbb{N}^3$ satisfying the triangle inequalities and even perimeter $2 \mid (a + b + c)$, enjoys full $\mathfrak{S}_3$ permutation invariance, matches the Clebsch–Gordan summation range `TauCeti.SU2.isClebschGordanTriple_iff_exists_sub`, and governs both the Hermitian and symmetric trilinear Haar integrals (`TauCeti.SU2.integral_character_symPower_mul_mul_conj` and `TauCeti.SU2.integral_character_symPower_mul_mul`).
4. **Character rigidity and representation-level Clebsch–Gordan isomorphism**: Finite-dimensional continuous representations of $\mathrm{SU}(2)$ on normed $\mathbb{C}$-vector spaces are isomorphic as $\mathbb{C}[\mathrm{SU}(2)]$-representations if and only if their characters agree (`TauCeti.SU2.nonempty_equiv_iff_character_eq`), yielding the tensor-product decomposition $\mathrm{Sym}^m(\mathbb{C}^2) \otimes_{\mathbb{C}} \mathrm{Sym}^n(\mathbb{C}^2) \cong \bigoplus_{k=0}^{\min(m, n)} \mathrm{Sym}^{m + n - 2k}(\mathbb{C}^2)$ (`TauCeti.SU2.nonempty_clebschGordanEquiv`).

**Main declarations**

- `TauCeti.SU2.conj_character_symPower`, `TauCeti.SU2.star_symPowerCharacter`, `TauCeti.SU2.isSelfAdjoint_symPowerCharacter`, `TauCeti.SU2.star_mem_characterSpan`: global reality and $*$-stability of irreducible characters and their span.
- `TauCeti.SU2.traceEvalAlgHom`, `TauCeti.SU2.traceEvalAlgHom_chebyshevU_comp_half_X`, `TauCeti.SU2.traceEvalAlgHom_injective`: polynomial trace evaluation homomorphism $\Phi_{\mathrm{tr}} : \mathbb{C}[X] \to C(\mathrm{SU}(2), \mathbb{C})$.
- `TauCeti.SU2.characterStarSubalgebra`, `TauCeti.SU2.linearIndependent_symPowerCharacter`, `TauCeti.SU2.characterSpanBasis`, `TauCeti.SU2.polyEquivCharacterStarSubalgebra`: the Chebyshev character $*$-subalgebra $\mathcal{R}_{\mathrm{cl}}(\mathrm{SU}(2))$, its irreducible-character basis, and its $\mathbb{C}$-algebra isomorphism with $\mathbb{C}[X]$.
- `TauCeti.SU2.character_symPower_mul`, `TauCeti.SU2.symPowerCharacter_mul`: Clebsch–Gordan character product formula.
- `TauCeti.SU2.IsClebschGordanTriple`, `TauCeti.SU2.isClebschGordanTriple_iff_exists_sub`, `TauCeti.SU2.integral_character_symPower_mul_mul_conj`, `TauCeti.SU2.integral_character_symPower_mul_mul`: admissible Clebsch–Gordan triples and trilinear Haar selection rules.
- `TauCeti.SU2.nonempty_equiv_iff_character_eq`, `TauCeti.SU2.nonempty_equiv_iff_character_eq'`, `TauCeti.SU2.nonempty_clebschGordanEquiv`: character determination of equivalence and representation-level Clebsch–Gordan decomposition.

**Sources**: [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*


### SU(2) Clebsch–Gordan Coefficients: Racah Sum, Symmetries, and Hypergeometric Bridges

`PaperLib.RepresentationTheory.SU2.ClebschGordanCoeff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SU2/ClebschGordanCoeff.lean) · 22 public theorems · 4 definitions · 1,481 lines

This module defines the real Racah finite-sum formula `RepresentationTheory.SU2.su2ClebschGordan` for the $\mathrm{SU}(2)$ Clebsch–Gordan coefficients in the Condon–Shortley / Varshalovich phase convention (using doubled half-integer spins $2a, 2b, 2c \in \mathbb{N}$ and magnetic weights $2\alpha, 2\beta, 2\gamma \in \mathbb{Z}$) together with the complex analytic continuation `RepresentationTheory.SU2.racahAnalyticCG` via $\Gamma$-functions and unit-argument ${}_3F_2(1)$ hypergeometric series:

1. **Admissible magnetic states and Racah finite sum**: `RepresentationTheory.SU2.IsClebschGordanState` and `RepresentationTheory.SU2.su2ClebschGordan`, with full unfolding and vanishing APIs.
2. **Analytic continuation**: `RepresentationTheory.SU2.racahDelta` and `RepresentationTheory.SU2.racahAnalyticCG`.
3. **Discrete symmetries**: Magnetic reflection `RepresentationTheory.SU2.su2ClebschGordan_neg` and angular-momentum transposition `RepresentationTheory.SU2.su2ClebschGordan_swap`.
4. **Hypergeometric bridges and concrete witnesses**: Agreement with `RepresentationTheory.SU2.racahAnalyticCG` (`RepresentationTheory.SU2.su2ClebschGordan_eq_racahAnalyticCG`), Sheppard's reversed terminating ${}_3F_2(1)$ representation (`RepresentationTheory.SU2.su2ClebschGordan_eq_terminating3F2_rev`), spin-$1/2$ and spin-$1$ concrete witnesses, parity and triangle vanishing witnesses, and a nonvanishing quarter-integer analytic evaluation.

**Public declarations** (extracted from source; the module docstring lists none)

`IsClebschGordanState`, `isClebschGordanState_def`, `isClebschGordanState_iff`, `IsClebschGordanState.neg`, `su2ClebschGordan`, `su2ClebschGordan_def`, `su2ClebschGordan_eq_zero_of_ne`, `su2ClebschGordan_eq_zero_of_not_triple`, `su2ClebschGordan_eq_zero_of_not_state`, `su2ClebschGordan_of_valid`, `racahDelta`, `racahDelta_def`, `racahAnalyticCG`, `racahAnalyticCG_def`, `racahAnalyticCG_eq_zero_of_ne`, `su2ClebschGordan_neg`, `su2ClebschGordan_swap`, `su2ClebschGordan_eq_racahAnalyticCG`, `su2ClebschGordan_eq_terminating3F2_rev`, `su2ClebschGordan_one_one_two_one_neg_one_zero`, `su2ClebschGordan_one_one_zero_one_neg_one_zero`, `su2ClebschGordan_one_one_zero_neg_one_one_zero`, `su2ClebschGordan_two_two_two_zero_zero_zero`, `su2ClebschGordan_one_one_one_one_zero_one`, `racahAnalyticCG_quarter_integer`, `racahAnalyticCG_quarter_integer_ne_zero`

**Sources**: [Biedenharn & Louck 1984](https://doi.org/10.1017/cbo9780511759888), *Angular Momentum in Quantum Physics: Theory and Application*; [Vilenkin 1968](https://doi.org/10.1090/mmono/022), *Special Functions and the Theory of Group Representations*


### Single-Qubit Pauli Rotations and Euler Angle Decompositions in `SU(2)`

`PaperLib.RepresentationTheory.SU2.EulerDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SU2/EulerDecomposition.lean) · 71 public theorems · 12 definitions · 1,072 lines

This module defines the one-parameter Pauli rotation subgroups `rotZ`, `rotX`, `rotY : ℝ → SU2`, establishes their algebraic, exponential, conjugation, Hadamard, and `SO(3)` properties, and proves `ZXZ`, `XZX`, `ZYZ`, `XYX`, `XZXZ`, and depth-`N ≥ 2` alternating `XZ` Euler factorizations in `SU(2)` and `SO(3)`. All results hold under standard Lean axioms.

**Main declarations**

- `SU2.rotZ`, `SU2.rotX`, `SU2.rotY`: Pauli rotation subgroups in `SU(2)`.
- `SU2.coe_rotZ_eq_exp`, `SU2.coe_rotX_eq_exp`, `SU2.coe_rotY_eq_exp`: matrix exponential realizations of the Pauli rotations.
- `SU2.coe_toSO3_rotZ`, `SU2.coe_toSO3_rotX`, `SU2.coe_toSO3_rotY`: induced `SO(3)` rotation matrices.
- `SU2.hadamardSU2`: `SU(2)` Hadamard representative intertwining `rotZ` and `rotX`.
- `SU2.ext_topRow`: uniqueness of an `SU(2)` matrix from its first row.
- `SU2.exists_euler_zxz`, `SU2.exists_euler_zxz_mem_Icc`, `SU2.exists_euler_xzx`, `SU2.exists_euler_zyz`, `SU2.exists_euler_xyx`, `SU2.exists_euler_xzxz`: Euler factorizations.
- `SU2.eulerXZProd`, `SU2.exists_eulerXZProd_eq`: alternating `XZ` product factorization for all depths `N ≥ 2`.
- `SU2.exists_toSO3_euler_zxz`, `SU2.exists_toSO3_euler_zyz`: `SO(3)` factorizations.

**Sources**: [Vilenkin 1968](https://doi.org/10.1090/mmono/022), *Special Functions and the Theory of Group Representations*; [Hall 2015](https://doi.org/10.1007/978-3-319-13467-3), *Lie Groups, Lie Algebras, and Representations*


### Klein's Classification of Finite Subgroups of `unitary ℍ[ℝ]` and `SU(2)`

`PaperLib.RepresentationTheory.SU2.FiniteSubgroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SU2/FiniteSubgroups.lean) · 14 public theorems · 21 definitions · 1,203 lines

Proves Klein's ADE classification of finite subgroups of `unitary ℍ[ℝ]` and `SU(2)` (`Quaternion.KleinSubgroupType`, `Quaternion.eq_bot_or_exists_conj_finiteSubgroup_unitary`, `Quaternion.exists_conj_eq_toUnitarySubgroup`, `Matrix.eq_bot_or_exists_conj_finiteSubgroup_specialUnitaryGroup`, `Matrix.exists_conj_eq_toSpecialUnitarySubgroup`), building on the unitary trick, cyclic rigidity, `N(Q₈) = O*`, and the double cover `unitSphereRotHom` in `PaperLib.RepresentationTheory.SU2.UnitaryRigidity`. All results are proved under standard Lean axioms. References: Klein (1884, Ch. I); Conway–Smith (2003, §§3.3, 4.1–4.3, 6.5).

**Public declarations** (extracted from source; the module docstring lists none)

`KleinSubgroupType`, `KleinSubgroupType.Valid`, `KleinSubgroupType.valid_cyclic`, `KleinSubgroupType.valid_binaryDihedral`, `KleinSubgroupType.valid_binaryTetrahedral`, `KleinSubgroupType.valid_binaryOctahedral`, `KleinSubgroupType.valid_binaryIcosahedral`, `KleinSubgroupType.toUnitarySubgroup`, `KleinSubgroupType.toUnitarySubgroup_cyclic`, `KleinSubgroupType.toUnitarySubgroup_binaryTetrahedral`, `KleinSubgroupType.toUnitarySubgroup_binaryOctahedral`, `KleinSubgroupType.toUnitarySubgroup_binaryIcosahedral`, `KleinSubgroupType.toSpecialUnitarySubgroup`, `KleinSubgroupType.toSpecialUnitarySubgroup_def`, `eq_bot_or_exists_conj_finiteSubgroup_unitary`, `exists_conj_eq_toUnitarySubgroup`, `eq_bot_or_exists_conj_finiteSubgroup_specialUnitaryGroup`, `exists_conj_eq_toSpecialUnitarySubgroup`

**Sources**: [Conway & Smith 2003](https://doi.org/10.1201/9781439864180), *On Quaternions and Octonions: Their Geometry, Arithmetic, and Symmetry*; [Simon 1995](https://doi.org/10.1090/gsm/010), *Representations of Finite and Compact Groups*


### Canonical Finite Subgroups of $\mathrm{SU}(2)$ and $\mathrm{SO}(3)$

`PaperLib.RepresentationTheory.SU2.FiniteSubgroups.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SU2/FiniteSubgroups/Defs.lean) · 46 public theorems · 18 definitions · 564 lines

This module defines the canonical finite subgroups of $\mathrm{SU}(2)$ and $\mathrm{SO}(3)$ and establishes their cardinalities, central-involution membership, `toSO3` preimages, and identifications with `Multiplicative (ZMod n)` and `DihedralGroup n`:

1. **Cyclic subgroups of $\mathrm{SU}(2)$**: `TauCeti.SU2.cyclicHom`, `TauCeti.SU2.cyclicSubgroup n` (order $n$), `TauCeti.SU2.cyclicSubgroupEquiv`, and the parity criterion `TauCeti.SU2.spinNegOne_mem_cyclicSubgroup_iff`.
2. **Binary polyhedral subgroups of $\mathrm{SU}(2)$**: `TauCeti.SU2.binaryTetrahedralSubgroup` (order $24$), `TauCeti.SU2.binaryOctahedralSubgroup` (order $48$), and `TauCeti.SU2.binaryIcosahedralSubgroup` (order $120$), transported from `PaperLib.Algebra.Quaternion.BinaryPolyhedral` along `Quaternion.unitaryEquivSpecialUnitaryGroup`.
3. **Polyhedral subgroups of $\mathrm{SO}(3)$**: `TauCeti.SU2.so3CyclicSubgroup n` (order $n$, `≃* Multiplicative (ZMod n)`), `TauCeti.SU2.so3DihedralSubgroup n` (order $2n$, `≃* DihedralGroup n`), `TauCeti.SU2.so3TetrahedralSubgroup` (order $12$), `TauCeti.SU2.so3OctahedralSubgroup` (order $24$), and `TauCeti.SU2.so3IcosahedralSubgroup` (order $60$), together with their `toSO3.comap` lifts.
4. **Quaternion-to-$\mathrm{SO}(3)$ vector action bridge**: `TauCeti.SU2.quatOfVec3` and `TauCeti.SU2.quatOfVec3_toSO3_mulVec`, identifying the Pauli adjoint rotation action of unit quaternions with pure quaternion conjugation.

**Main declarations**

- `TauCeti.SU2.cyclicHom`, `TauCeti.SU2.cyclicSubgroup`, `TauCeti.SU2.cyclicSubgroupEquiv`, `TauCeti.SU2.natCard_cyclicSubgroup`, `TauCeti.SU2.spinNegOne_mem_cyclicSubgroup_iff`.
- `TauCeti.SU2.binaryTetrahedralSubgroup`, `TauCeti.SU2.binaryOctahedralSubgroup`, `TauCeti.SU2.binaryIcosahedralSubgroup`, `TauCeti.SU2.natCard_binaryTetrahedralSubgroup`, `TauCeti.SU2.natCard_binaryOctahedralSubgroup`, `TauCeti.SU2.natCard_binaryIcosahedralSubgroup`.
- `TauCeti.SU2.so3CyclicSubgroup`, `TauCeti.SU2.so3DihedralSubgroup`, `TauCeti.SU2.so3TetrahedralSubgroup`, `TauCeti.SU2.so3OctahedralSubgroup`, `TauCeti.SU2.so3IcosahedralSubgroup`, `TauCeti.SU2.so3CyclicSubgroupEquiv`, `TauCeti.SU2.so3DihedralSubgroupEquiv`, `TauCeti.SU2.isKleinFour_so3DihedralSubgroup_two`.
- `TauCeti.SU2.quatOfVec3`, `TauCeti.SU2.quatOfVec3_toSO3_mulVec`.

**Sources**: [Conway & Smith 2003](https://doi.org/10.1201/9781439864180), *On Quaternions and Octonions: Their Geometry, Arithmetic, and Symmetry*


### Tautological Dihedral Representations and Finite Subgroups of $\mathrm{O}(2, \mathbb{R})$

`PaperLib.RepresentationTheory.SU2.FiniteSubgroups.OrthogonalTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SU2/FiniteSubgroups/OrthogonalTwo.lean) · 31 public theorems · 10 definitions · 529 lines

This module constructs the canonical circle identification `Circle ≃* SO(2, ℝ)`, the tautological real and complex two-dimensional representations `DihedralGroup.tautRealRep` and `DihedralGroup.tautComplexRep` of `DihedralGroup n` (faithful for $n \ge 1$), and classifies all finite subgroups of `Matrix.orthogonalGroup (Fin 2) ℝ` up to $\mathrm{SO}(2, \mathbb{R})$- and $\mathrm{O}(2, \mathbb{R})$-conjugacy:

1. **Circle and $\mathrm{SO}(2, \mathbb{R})$**: `Matrix.circleToSO2 : Circle ≃* Matrix.specialOrthogonalGroup (Fin 2) ℝ`, the subgroup inclusion `Matrix.so2Incl`, the standard reflection `Matrix.refl2`, cyclic subgroups `Matrix.so2CyclicSubgroup n`, and `Matrix.eq_range_toCircle_of_finite` classifying all finite subgroups of `Circle`.
2. **Tautological representation of `DihedralGroup n`**: `DihedralGroup.tautOrthogonalHom n : DihedralGroup n →* Matrix.orthogonalGroup (Fin 2) ℝ` (sending `r i ↦ R(2π i.val / n)` and `sr j ↦ !![1, 0; 0, -1] * R(2π j.val / n)`), `DihedralGroup.tautRealRep n : Representation ℝ (DihedralGroup n) (Fin 2 → ℝ)`, injectivity for $n \ge 1$, complexification `DihedralGroup.tautComplexRep n : FDRep ℂ (DihedralGroup n)`, real-form witness, dimension $2$, and character formulas.
3. **Classification of finite subgroups of $\mathrm{O}(2, \mathbb{R})$**: `Matrix.orthogonalGroupFinTwo_finite_subgroup_classification`: every finite subgroup $K \le \mathrm{O}(2, \mathbb{R})$ either lies in $\mathrm{SO}(2, \mathbb{R})$ and equals `Matrix.so2CyclicSubgroup (Nat.card K)`, or is $\mathrm{SO}(2, \mathbb{R})$-conjugate to the image of `DihedralGroup.tautOrthogonalHom n` with $n = |K| / 2 \ge 1$ and $K \simeq^* \mathrm{Dih}_n$ (where $\neg \mathrm{Comm}(K) \implies n \ge 3$).

**Main declarations**

- `Matrix.circleToSO2`, `Matrix.so2Incl`, `Matrix.refl2`, `Matrix.so2CyclicSubgroup`, `Matrix.eq_range_toCircle_of_finite`.
- `DihedralGroup.tautOrthogonalHom`, `DihedralGroup.tautRealRep`, `DihedralGroup.tautRealRep_mem_orthogonalGroup`, `DihedralGroup.tautRealRep_injective`, `DihedralGroup.tautComplexRep`, `DihedralGroup.finrank_tautComplexRep`, `DihedralGroup.isRealForm_tautComplexRep`, `DihedralGroup.character_tautComplexRep_r`, `DihedralGroup.character_tautComplexRep_sr`.
- `Matrix.orthogonalGroupFinTwo_finite_subgroup_classification`.

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Conway & Smith 2003](https://doi.org/10.1201/9781439864180), *On Quaternions and Octonions: Their Geometry, Arithmetic, and Symmetry*


### Dihedral, Tetrahedral, and Octahedral Orbit Classification in $\mathrm{SO}(3, \mathbb{R})$

`PaperLib.RepresentationTheory.SU2.FiniteSubgroups.PolyhedralCases` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SU2/FiniteSubgroups/PolyhedralCases.lean) · 19 public theorems · 5 definitions · 1,259 lines

This module proves the first three non-cyclic branches of the finite subgroup classification for `Matrix.specialOrthogonalGroup (Fin 3) ℝ` via sphere orbit geometry:

1. **Orbit conjugation and stabilizer helpers**: `TauCeti.SU2.so3_conj_smul_mem_orbit`, `TauCeti.SU2.so3_stabilizer_ne_one_not_fixes_of_ne_pm`, `TauCeti.SU2.so3_free_stabilizer_orbit_card_eq`, `TauCeti.SU2.so3_inner_orbit_sum_zero`.
2. **Dihedral case** (`TauCeti.SU2.so3_conj_dihedral_of_two_orbit`): an orbit of size $2$ with stabilizer of order $m \ge 2$ forces $|H| = 2m$ and $\mathrm{SO}(3)$-conjugacy to `TauCeti.SU2.so3DihedralSubgroup m`.
3. **Tetrahedral case** (`TauCeti.SU2.so3_conj_tetrahedral_of_four_orbit`): an orbit of size $4$ with stabilizer of order $3$ forces $|H| = 12$ and $\mathrm{SO}(3)$-conjugacy to `TauCeti.SU2.so3TetrahedralSubgroup`.
4. **Octahedral case** (`TauCeti.SU2.so3_conj_octahedral_of_six_orbit`): an orbit of size $6$ with stabilizer of order $4$ forces $|H| = 24$ and $\mathrm{SO}(3)$-conjugacy to `TauCeti.SU2.so3OctahedralSubgroup`.

**Main declarations**

- `TauCeti.SU2.octUnit`, `TauCeti.SU2.inner_octUnit`
- `TauCeti.SU2.so3_conj_dihedral_of_two_orbit`
- `TauCeti.SU2.so3_conj_tetrahedral_of_four_orbit`
- `TauCeti.SU2.so3_conj_octahedral_of_six_orbit`

**Sources**: [Conway & Smith 2003](https://doi.org/10.1201/9781439864180), *On Quaternions and Octonions: Their Geometry, Arithmetic, and Symmetry*


### Normal Tower and Abelianizations of Polyhedral and Binary Polyhedral Subgroups

`PaperLib.RepresentationTheory.SU2.FiniteSubgroups.PolyhedralTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SU2/FiniteSubgroups/PolyhedralTower.lean) · 16 public theorems · 14 definitions · 1,454 lines

This module establishes the classical normal subgroup towers in $\mathrm{SO}(3)$ and $\mathrm{SU}(2)$ and the exact abelianization cardinalities of the binary polyhedral groups:

1. **Octahedral and tetrahedral permutation isomorphisms**: `TauCeti.SU2.so3OctahedralEquivPermFinFour : so3OctahedralSubgroup ≃* Equiv.Perm (Fin 4)` via the action on the four cube diagonals, and `TauCeti.SU2.so3TetrahedralEquivAlternatingFinFour : so3TetrahedralSubgroup ≃* alternatingGroup (Fin 4)`.
2. **Polyhedral normal tower** (`lem:normal_tower`): $V_4 \triangleleft T \triangleleft O$ and $V_4 \triangleleft O$, with quotient isomorphisms $O / T \simeq^* C_2$, $T / V_4 \simeq^* C_3$, and $O / V_4 \simeq^* S_3$ (`TauCeti.SU2.so3OctahedralQuotTetrahedralEquiv`, `TauCeti.SU2.so3TetrahedralQuotDihedralEquiv`, `TauCeti.SU2.so3OctahedralQuotDihedralEquiv`).
3. **Binary polyhedral normal tower** (`cor:normal_tower_binary_poly`): $Q_8 \triangleleft T^* \triangleleft O^*$ and $Q_8 \triangleleft O^*$, with quotient isomorphisms $O^* / T^* \simeq^* C_2$, $T^* / Q_8 \simeq^* C_3$, and $O^* / Q_8 \simeq^* S_3$ (`TauCeti.SU2.binaryOctahedralQuotTetrahedralEquiv`, `TauCeti.SU2.binaryTetrahedralQuotDihedralEquiv`, `TauCeti.SU2.binaryOctahedralQuotDihedralEquiv`).
4. **Abelianization cardinalities**: `Nat.card (Abelianization (binaryDihedralSubgroup m)) = 4` ($m \ge 1$), `Nat.card (Abelianization binaryTetrahedralSubgroup) = 3`, `Nat.card (Abelianization binaryOctahedralSubgroup) = 2`, and `Nat.card (Abelianization binaryIcosahedralSubgroup) = 1`.

**Main declarations**

- `TauCeti.SU2.so3OctahedralEquivPermFinFour`, `TauCeti.SU2.so3TetrahedralEquivAlternatingFinFour`.
- `TauCeti.SU2.so3DihedralSubgroup_two_le_so3Tetrahedral`, `TauCeti.SU2.so3TetrahedralSubgroup_le_so3Octahedral`, `TauCeti.SU2.so3OctahedralQuotTetrahedralEquiv`, `TauCeti.SU2.so3TetrahedralQuotDihedralEquiv`, `TauCeti.SU2.so3OctahedralQuotDihedralEquiv`.
- `TauCeti.SU2.binaryOctahedralQuotTetrahedralEquiv`, `TauCeti.SU2.binaryTetrahedralQuotDihedralEquiv`, `TauCeti.SU2.binaryOctahedralQuotDihedralEquiv`.
- `TauCeti.SU2.natCard_abelianization_binaryDihedralSubgroup`, `TauCeti.SU2.natCard_abelianization_binaryTetrahedralSubgroup`, `TauCeti.SU2.natCard_abelianization_binaryOctahedralSubgroup`, `TauCeti.SU2.natCard_abelianization_binaryIcosahedralSubgroup`.

**Sources**: [Conway & Smith 2003](https://doi.org/10.1201/9781439864180), *On Quaternions and Octonions: Their Geometry, Arithmetic, and Symmetry*


### Icosahedral Case and Complete Classification of Finite Subgroups of $\mathrm{SO}(3, \mathbb{R})$

`PaperLib.RepresentationTheory.SU2.FiniteSubgroups.RotationClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SU2/FiniteSubgroups/RotationClassification.lean) · 2 public theorems · 6 definitions · 1,334 lines

This module completes the conjugacy classification of finite subgroups of `Matrix.specialOrthogonalGroup (Fin 3) ℝ`:

1. **Icosahedral case** (`TauCeti.SU2.so3_conj_icosahedral_of_twelve_orbit`): if $H \le \mathrm{SO}(3, \mathbb{R})$ has no fixed pole on $S^2$ and admits an orbit of size $12$ with stabilizer of order $5$ ($|H| = 60$), then $H$ is $\mathrm{SO}(3, \mathbb{R})$- conjugate to `TauCeti.SU2.so3IcosahedralSubgroup`.
2. **Complete classification** (`TauCeti.SU2.so3_finite_subgroup_classification`): every finite subgroup $H \le \mathrm{SO}(3, \mathbb{R})$ is $\mathrm{SO}(3, \mathbb{R})$- conjugate to `so3CyclicSubgroup n` ($n \ge 1$), `so3DihedralSubgroup m` ($m \ge 2$), `so3TetrahedralSubgroup`, `so3OctahedralSubgroup`, or `so3IcosahedralSubgroup`.

**Main declarations**

- `TauCeti.SU2.so3_conj_icosahedral_of_twelve_orbit`
- `TauCeti.SU2.so3_finite_subgroup_classification`

**Sources**: [Conway & Smith 2003](https://doi.org/10.1201/9781439864180), *On Quaternions and Octonions: Their Geometry, Arithmetic, and Symmetry*; [Simon 1995](https://doi.org/10.1090/gsm/010), *Representations of Finite and Compact Groups*


### Sphere Action, Pole Counting, and Orbit Geometry in $\mathrm{SO}(3, \mathbb{R})$

`PaperLib.RepresentationTheory.SU2.FiniteSubgroups.SpherePoles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SU2/FiniteSubgroups/SpherePoles.lean) · 22 public theorems · 6 definitions · 1,205 lines

This module develops the action of $\mathrm{SO}(3, \mathbb{R})$ on the unit sphere $S^2 \subset \mathbb{R}^3$, pole double counting, Diophantine orbit-stabilizer classification, orbit barycenter vanishing, and unique frame determination:

1. **Sphere action and axis-angle fixed poles**: `TauCeti.SU2.so3ToLinearIsometryEquiv` defines the group action of `Matrix.specialOrthogonalGroup (Fin 3) ℝ` on `Metric.sphere (0 : EuclideanSpace ℝ (Fin 3)) 1`. Every nontrivial $R \in \mathrm{SO}(3, \mathbb{R})$ fixes a unique antipodal pair $\{p, -p\}$ (`TauCeti.SU2.exists_antipodal_fixed_of_ne_one`). $\mathrm{SO}(3, \mathbb{R})$ acts transitively on $S^2$ (`TauCeti.SU2.exists_so3_smul_eq`), and any finite subgroup fixing a pole is $\mathrm{SO}(3, \mathbb{R})$-conjugate to `TauCeti.SU2.so3CyclicSubgroup n` (`TauCeti.SU2.exists_conj_so3CyclicSubgroup_of_fixes_pole`).
2. **Pole double counting and Diophantine classification**: for any finite subgroup $H \le \mathrm{SO}(3, \mathbb{R})$ with $|H| > 1$, `TauCeti.SU2.pole_double_counting` proves $$2 - \frac{2}{|H|} = \sum_{\omega \in P/H} \left(1 - \frac{1}{d_\omega}\right),$$ and `TauCeti.SU2.pole_orbit_diophantine` forces either a global fixed pole (cyclic case) or exactly three pole orbits with stabilizer orders $(2, 2, m)$ ($m \ge 2$, $|H| = 2m$), $(2, 3, 3)$ ($|H| = 12$), $(2, 3, 4)$ ($|H| = 24$), or $(2, 3, 5)$ ($|H| = 60$).
3. **Orbit barycenter and orthonormal frame determination**: `TauCeti.SU2.orbit_sum_eq_zero_of_no_fixed_pole`, `TauCeti.SU2.exists_so3_map_pair`, and `TauCeti.SU2.eq_of_smul_pair_eq`.

**Main declarations**

- `TauCeti.SU2.so3ToLinearIsometryEquiv`, `TauCeti.SU2.sphereE2`, `TauCeti.SU2.embedSO2`, `TauCeti.SU2.exists_antipodal_fixed_of_ne_one`, `TauCeti.SU2.exists_so3_smul_eq`, `TauCeti.SU2.exists_conj_so3CyclicSubgroup_of_fixes_pole`.
- `TauCeti.SU2.poleSet`, `TauCeti.SU2.pole_double_counting`, `TauCeti.SU2.pole_orbit_diophantine`.
- `TauCeti.SU2.orbit_sum_eq_zero_of_no_fixed_pole`, `TauCeti.SU2.exists_so3_map_pair`, `TauCeti.SU2.eq_of_smul_pair_eq`.

**Sources**: [Conway & Smith 2003](https://doi.org/10.1201/9781439864180), *On Quaternions and Octonions: Their Geometry, Arithmetic, and Symmetry*; [Simon 1995](https://doi.org/10.1090/gsm/010), *Representations of Finite and Compact Groups*


### Classification of Finite Subgroups of $\mathrm{SU}(2)$

`PaperLib.RepresentationTheory.SU2.FiniteSubgroups.UnitaryClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SU2/FiniteSubgroups/UnitaryClassification.lean) · 4 public theorems · 0 definitions · 341 lines

This module lifts the $\mathrm{SO}(3, \mathbb{R})$ conjugacy classification (`TauCeti.SU2.so3_finite_subgroup_classification`) across the universal double cover `TauCeti.SU2.toSO3 : SU2 →* specialOrthogonalGroup (Fin 3) ℝ` to classify every finite subgroup of $\mathrm{SU}(2)$ up to $\mathrm{SU}(2)$-conjugacy (`ADE` classification):

1. **Uniqueness of the involution $-I \in \mathrm{SU}(2)$** (`TauCeti.SU2.sq_eq_one_iff_eq_one_or_spinNegOne`): `spinNegOne` is the unique element of order $2$ in $\mathrm{SU}(2)$, so every finite subgroup $G \le \mathrm{SU}(2)$ of even order contains `spinNegOne` (`TauCeti.SU2.spinNegOne_mem_of_even_card`).
2. **Complete $\mathrm{SU}(2)$ conjugacy classification** (`TauCeti.SU2.su2_finite_subgroup_classification`): every finite subgroup $G \le \mathrm{SU}(2)$ is $\mathrm{SU}(2)$-conjugate to one of `cyclicSubgroup n` ($n \ge 1$), `binaryDihedralSubgroup m` ($m \ge 2$), `binaryTetrahedralSubgroup`, `binaryOctahedralSubgroup`, or `binaryIcosahedralSubgroup`.
3. **ADE correspondence** (`TauCeti.SU2.ade_classification_su2_finite_subgroups`): upgrades the classification with the exact group cardinalities and abelianization cardinalities distinguishing the $A$, $D$, $E_6$, $E_7$, and $E_8$ families.

**Main declarations**

- `TauCeti.SU2.sq_eq_one_iff_eq_one_or_spinNegOne`
- `TauCeti.SU2.spinNegOne_mem_of_even_card`
- `TauCeti.SU2.su2_finite_subgroup_classification`
- `TauCeti.SU2.ade_classification_su2_finite_subgroups`

**Sources**: [Conway & Smith 2003](https://doi.org/10.1201/9781439864180), *On Quaternions and Octonions: Their Geometry, Arithmetic, and Symmetry*; [McKay 1981](https://doi.org/10.1090/pspum/037/604577), *Graphs, singularities, and finite groups*; [Steinberg 1985](https://doi.org/10.2140/pjm.1985.118.587), *Finite subgroups of SU2, Dynkin diagrams and affine Coxeter elements*; [Simon 1995](https://doi.org/10.1090/gsm/010), *Representations of Finite and Compact Groups*


### Adams-Square Parity, Frobenius–Schur Dichotomy, and Peter–Weyl Skeleton of $\mathrm{SU}(2)$

`PaperLib.RepresentationTheory.SU2.FrobeniusSchur` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SU2/FrobeniusSchur.lean) · 34 public theorems · 3 definitions · 784 lines

This module establishes the reality, quadratic-plethysm, invariant-bilinear-form, and unitary Peter–Weyl skeleton structure of the compact Lie group `TauCeti.SU2`:

1. **Adams-square character recurrence and alternating expansion**: on `SU(2)`, the irreducible symmetric-power characters satisfy `χ_{2d+2}(g) = χ_{d+1}(g²) + χ_d(g²)`, whence the Adams-square class function expands in the irreducible character basis as `χ_d(g²) = ∑_{k=0}^d (-1)^{d - k} χ_{2k}(g)`.
2. **Frobenius–Schur parity and universal dimension-parity law**: the symmetric-power model `symPowerModel d` has Frobenius–Schur indicator `ν₂(π_d) = (-1)^d`. Consequently, every finite-dimensional continuous irreducible representation `(π, V)` of `SU(2)` on a normed `ℂ`-space satisfies `0 < Module.finrank ℂ V` and `ν₂(π) = (-1)^{dim V - 1} ∈ {1, -1}`: no irreducible representation of `SU(2)` is of complex type (`ν₂(π) ≠ 0`), odd-dimensional irreducibles are orthogonal (`ν₂ = 1`), and even-dimensional irreducibles are symplectic (`ν₂ = -1`).
3. **Hermite–Cayley–Sylvester quadratic plethysm and invariant bilinear forms**: the symmetric and exterior squares of `symPower d` expand in characters as the even-codimension and odd-codimension sums `∑_{2 ∣ (d - k)} χ_{2k}` and `∑_{2 ∤ (d - k)} χ_{2k}` with Haar integrals isolating the trivial summand (`1` or `0` according to the parity of `d`). On `Sym[ℂ]^d (Fin 2 → ℂ)`, a nondegenerate `SU(2)`-invariant symmetric bilinear form exists if and only if `Even d`, a nondegenerate `SU(2)`-invariant alternating bilinear form exists if and only if `Odd d`, and the space `Representation.invariantForms (symPower d)` is one-dimensional for every `d : ℕ`.
4. **Canonical `ℕ`-indexed unitary Peter–Weyl skeleton**: unitarizing `symPowerModel d` on `EuclideanSpace ℂ (Fin (d + 1))` defines `su2IrrepModel : ℕ → IrrepModel ℂ SU2`, an exhaustive skeleton `isIrrepSkeleton_su2IrrepModel : IsIrrepSkeleton su2IrrepModel` inducing the explicit matrix-coefficient Hilbert basis `su2PeterWeylBasis` of `L²(SU(2), μ)` and the character Hilbert basis `su2CharacterHilbertBasis` of `classFunctionLp ℂ ℂ 2 (haarProb SU2)`.

**Main declarations**

- `TauCeti.SU2.character_symPower_two_mul_add_two`, `TauCeti.SU2.character_symPower_mul_self`: Adams-square character recurrence and alternating expansion in even-degree characters.
- `TauCeti.SU2.frobeniusSchurIndicator_symPowerModel`, `TauCeti.SU2.finrank_pos_of_isIrreducible`, `TauCeti.SU2.frobeniusSchurIndicator_eq_neg_one_pow_finrank_sub_one`, `TauCeti.SU2.frobeniusSchurIndicator_eq_one_or_eq_neg_one`, `TauCeti.SU2.frobeniusSchurIndicator_ne_zero`, `TauCeti.SU2.frobeniusSchurIndicator_eq_one_iff_odd_finrank`, `TauCeti.SU2.frobeniusSchurIndicator_eq_neg_one_iff_even_finrank`, `TauCeti.SU2.exists_isIrreducible_frobeniusSchurIndicator_eq_one`, `TauCeti.SU2.exists_isIrreducible_frobeniusSchurIndicator_eq_neg_one`: Frobenius–Schur parity and orthogonal/symplectic dimension dichotomy across arbitrary finite-dimensional continuous irreducible representations of `SU(2)`.
- `TauCeti.SU2.character_symmetricPower_two_symPower`, `TauCeti.SU2.character_exteriorPower_two_symPower`, `TauCeti.SU2.integral_character_symmetricPower_two_symPower`, `TauCeti.SU2.integral_character_exteriorPower_two_symPower`, `TauCeti.SU2.exists_isInvariantForm_isSymm_nondegenerate_symPower_iff`, `TauCeti.SU2.exists_isInvariantForm_isAlt_nondegenerate_symPower_iff`, `TauCeti.SU2.finrank_invariantForms_symPower`, `TauCeti.SU2.finrank_symmetricInvariantForms_symPower`, `TauCeti.SU2.finrank_alternatingInvariantForms_symPower`: Hermite–Cayley–Sylvester quadratic plethysm character formulas, Haar invariant-multiplicity integrals, and invariant bilinear form classification on `Sym[ℂ]^d (Fin 2 → ℂ)`.
- `TauCeti.SU2.su2IrrepModel`, `TauCeti.SU2.su2IrrepModel_dim`, `TauCeti.SU2.nonempty_equiv_su2IrrepModel`, `TauCeti.SU2.character_su2IrrepModel`, `TauCeti.SU2.isIrrepSkeleton_su2IrrepModel`, `TauCeti.SU2.su2PeterWeylBasis`, `TauCeti.SU2.su2CharacterHilbertBasis`: canonical `ℕ`-indexed unitary irreducible skeleton, Peter–Weyl Hilbert basis of `L²(SU(2))`, and character Hilbert basis of square-integrable class functions.

**Sources**: [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*


### Classical McKay Correspondence for Finite Subgroups of $\mathrm{SU}(2)$

`PaperLib.RepresentationTheory.SU2.McKayCorrespondence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SU2/McKayCorrespondence.lean) · 48 public theorems · 38 definitions · 1,482 lines

Establishes the classical McKay correspondence relating finite subgroups of $\mathrm{SU}(2)$ and their unit-quaternion models in `unitary ℍ[ℝ]` to the extended simply-laced Dynkin diagrams $\widetilde{A}_{q-1}$, $\widetilde{D}_{q+2}$, $\widetilde{E}_6$, $\widetilde{E}_7$, and $\widetilde{E}_8$ via the McKay matrix and McKay quiver of the natural two-dimensional representation. All results are proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`su2NegOne`, `coe_su2NegOne`, `su2NegOne_ne_one`, `eq_one_or_eq_su2NegOne_of_sq_eq_one`, `su2SubgroupNatRep`, `su2SubgroupNatRep_def`, `su2SubgroupNatRep_apply`, `character_su2SubgroupNatRep`, `su2SubgroupNatRep_injective`, `conj_character_su2SubgroupNatRep`, `connected_underlyingGraph_mcKayQuiver_su2SubgroupNatRep`, `isSStronglyConnected_mcKayQuiver_su2SubgroupNatRep`, `isSymm_mckayMatrix_su2SubgroupNatRep`, `mckayMultiplicity_su2SubgroupNatRep_self_of_neg_one_mem`, `su2NegOne_mem_of_even_card`, `mckayMultiplicity_su2SubgroupNatRep_self_of_even_card`, `cyclicMcKayCharEquiv`, `cyclicMcKayCharEquiv_affineNode`, `cyclicMcKayCharEquiv_one`, `characterDegree_cyclicMcKayCharEquiv`, `mckayMatrix_su2SubgroupNatRep_cyclic`, `mckayMultiplicity_su2SubgroupNatRep_self_of_isCyclic`, `su2OrderTwoSubgroup`, `natCard_su2OrderTwoSubgroup`, `mckayMultiplicity_su2SubgroupNatRep_eq_two_of_card_eq_two`, `mckayMultiplicity_su2OrderTwoSubgroup_notMem_zero_one`, `mckayMultiplicity_su2SubgroupNatRep_mem_zero_one_of_three_le`, `cyclicMcKayQuiverEquiv`, `unitaryQuatNatRep`, `unitaryQuatNatRep_def`, `unitaryQuatNatRep_apply`, `character_unitaryQuatNatRep`, `unitaryQuatNatRep_injective`, `conj_character_unitaryQuatNatRep`, `connected_underlyingGraph_mcKayQuiver_unitaryQuatNatRep`, `isSStronglyConnected_mcKayQuiver_unitaryQuatNatRep`, `isSymm_mckayMatrix_unitaryQuatNatRep`, `mckayMultiplicity_unitaryQuatNatRep_self_of_neg_one_mem`, `unitarySubgroupMapSU2Equiv`, `unitaryQuatNatRepMcKayQuiverEquivSU2` …

**Sources**: [McKay 1981](https://doi.org/10.1090/pspum/037/604577), *Graphs, singularities, and finite groups*; [Steinberg 1985](https://doi.org/10.2140/pjm.1985.118.587), *Finite subgroups of SU2, Dynkin diagrams and affine Coxeter elements*; [Conway & Smith 2003](https://doi.org/10.1201/9781439864180), *On Quaternions and Octonions: Their Geometry, Arithmetic, and Symmetry*; [Simon 1995](https://doi.org/10.1090/gsm/010), *Representations of Finite and Compact Groups*


### Central Spin Parity, Faithfulness Trichotomy, and Quotient Descent to `SO(3)`

`PaperLib.RepresentationTheory.SU2.RotationDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SU2/RotationDescent.lean) · 51 public theorems · 2 definitions · 825 lines

Conjugation of traceless Hermitian `2 × 2` complex matrices by `SU(2)` defines the surjective two-sheeted covering homomorphism `TauCeti.SU2.toSO3 : SU(2) →* SO(3)` with kernel equal to the center `Z(SU(2)) = {1, -1}` (`TauCeti.SU2.ker_toSO3`, `TauCeti.SU2.toSO3_eq_one_iff`), inducing the topological group isomorphism `TauCeti.SU2.quotientKerToSO3 : SU(2) ⧸ toSO3.ker ≃ₜ* SO(3)`.

**Main declarations**

- `TauCeti.SU2.spinNegOne`: the central spin involution `-I₂ = diag(-1, -1) ∈ SU(2)`.
- `TauCeti.SU2.mem_ker_toSO3_iff`, `TauCeti.SU2.toSO3_eq_iff`: explicit two-element descriptions of `toSO3.ker` and fibers of `toSO3`.
- `TauCeti.SU2.symPower_spinNegOne`, `TauCeti.SU2.symPowerModel_spinNegOne_apply`, `TauCeti.SU2.character_symPower_spinNegOne`: scalar action `(-1) ^ d` of `spinNegOne`.
- `TauCeti.SU2.ker_symPower_eq_top_iff`, `TauCeti.SU2.ker_symPower_le_center_of_pos`, `TauCeti.SU2.ker_symPower_eq_bot_iff`, `TauCeti.SU2.injective_symPower_iff`, `TauCeti.SU2.ker_symPower_eq_ker_toSO3_iff`, `TauCeti.SU2.ker_toSO3_le_ker_symPower_iff`: complete kernel and faithfulness trichotomy for `symPower d`.
- `TauCeti.SU2.so3SymPowerModel`: the `(2ℓ + 1)`-dimensional continuous spherical representation `σ_ℓ` of `SO(3)` descended from `symPowerModel (2 * ℓ)`.
- `TauCeti.SU2.continuous_so3SymPowerModel`, `TauCeti.SU2.isIrreducible_so3SymPowerModel`, `TauCeti.SU2.nonempty_equiv_so3SymPowerModel_iff`, `TauCeti.SU2.ker_so3SymPowerModel_of_pos`: continuity, irreducibility, pairwise inequivalence, and faithfulness of `so3SymPowerModel ℓ`.
- `TauCeti.SU2.measurePreserving_toSO3`, `TauCeti.SU2.frobeniusSchurIndicator_so3SymPowerModel`: Haar probability measure preservation of `toSO3` and orthogonal reality `ν₂(σ_ℓ) = 1`.
- `TauCeti.SU2.exists_nonempty_equiv_so3SymPowerModel`, `TauCeti.SU2.existsUnique_nonempty_equiv_so3SymPowerModel`, `TauCeti.SU2.odd_finrank_of_isIrreducible_so3`: complete classification and odd-dimension law for finite-dimensional continuous irreducible complex representations of `SO(3)`.

**Sources**: [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*


### Second-Kind Chebyshev Orthogonality, the Sato–Tate Law, and Catalan Moments on `SU(2)`

`PaperLib.RepresentationTheory.SU2.SatoTate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SU2/SatoTate.lean) · 33 public theorems · 1 definitions · 743 lines

Under the trace map `g ↦ tr(g) ∈ [-2, 2]` (and half-trace `g ↦ tr(g) / 2 ∈ [-1, 1]`), the Weyl integration density `(2π)⁻¹ · 4 sin² θ dθ` on the closed Weyl chamber `[0, π]` of `SU(2)` transforms via `t = 2 cos θ` (`x = cos θ`) into the Wigner–Sato–Tate semicircular density `(2π)⁻¹ √(4 - t²) dt` on `[-2, 2]` (`(2 / π) √(1 - x²) dx` on `[-1, 1]`).

**Main declarations**

- `Polynomial.Chebyshev.integral_sqrt_one_sub_sq_smul_eq_integral_cos`: Banach-space semicircular change of variables on `[-1, 1]`.
- `Polynomial.Chebyshev.integral_mul_sqrt_one_sub_sq_eq_integral_cos_mul_sin_sq`, `Polynomial.Chebyshev.integral_mul_sqrt_one_sub_sq_eq_integral_cos_mul_sin_sq_complex`: real and complex semicircular changes of variables on `[-1, 1]`.
- `Polynomial.Chebyshev.integral_sqrt_four_sub_sq_smul_eq_integral_two_mul_cos`, `Polynomial.Chebyshev.integral_mul_sqrt_four_sub_sq_eq_integral_two_mul_cos_real`, `Polynomial.Chebyshev.integral_mul_sqrt_four_sub_sq_eq_integral_two_mul_cos`: Banach-space, real, and complex scaled semicircular changes of variables on `[-2, 2]`.
- `Polynomial.Chebyshev.two_div_pi_mul_integral_eval_U_real_mul_sqrt_one_sub_sq`, `Polynomial.Chebyshev.integral_eval_U_real_mul_sqrt_one_sub_sq`, `Polynomial.Chebyshev.integral_eval_U_real_sqrt_one_sub_sq`, `Polynomial.Chebyshev.one_div_two_pi_mul_integral_eval_S_real_mul_sqrt_four_sub_sq`: orthonormality and mean zero of second-kind Chebyshev polynomials `U_n` on `[-1, 1]` and Vieta–Fibonacci polynomials `S_n` on `[-2, 2]`.
- `TauCeti.SU2.sato_tate_integration_formula_two`, `TauCeti.SU2.sato_tate_integration_formula_one`, `TauCeti.SU2.sato_tate_integration_formula_two_real`, `TauCeti.SU2.sato_tate_integration_formula_one_real`: Sato–Tate semicircular integration formulas on `SU(2)` over `[-2, 2]` and `[-1, 1]`.
- `TauCeti.SU2.one_div_two_pi_mul_integral_sqrt_four_sub_sq`, `TauCeti.SU2.two_div_pi_mul_integral_sqrt_one_sub_sq`, `TauCeti.SU2.integral_sqrt_four_sub_sq`: unit total mass and unnormalized area of the semicircular densities.
- `TauCeti.SU2.ballotMultiplicity`, `TauCeti.SU2.choose_pred_lt_choose`, `TauCeti.SU2.ballotMultiplicity_pos`, `TauCeti.SU2.intCast_ballotMultiplicity`, `TauCeti.SU2.ballotMultiplicity_two_mul_self`: ballot multiplicities, strict binomial growth for `2k ≤ n`, positivity, exact integer form, and Catalan central diagonal.
- `TauCeti.SU2.trace_pow_eq_sum_ballotMultiplicity`: expansion of `(tr g)^n` in the symmetric-power characters `χ_{n - 2k}` on `SU(2)`.
- `TauCeti.SU2.integral_trace_pow`, `TauCeti.SU2.integral_trace_pow_two_mul`, `TauCeti.SU2.integral_trace_pow_two_mul_add_one`, `TauCeti.SU2.one_div_two_pi_mul_integral_pow_two_mul_sqrt_four_sub_sq`, `TauCeti.SU2.two_div_pi_mul_integral_pow_two_mul_sqrt_one_sub_sq`: Catalan Haar trace moments of `SU(2)` and semicircular moments on `[-2, 2]` and `[-1, 1]`.

**Sources**: [Katz & Sarnak 1999](https://doi.org/10.1090/coll/045), *Random Matrices, Frobenius Eigenvalues, and Monodromy*; [Barnet-Lamb, Geraghty, Harris & Taylor 2011](https://doi.org/10.2977/prims/31), *A Family of Calabi–Yau Varieties and Potential Automorphy II*


### Schwinger Two-Boson Realization of `su(2)` and Spin-`n/2` Coherent States

`PaperLib.RepresentationTheory.SU2.SchwingerBoson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SU2/SchwingerBoson.lean) · 38 public theorems · 13 definitions · 953 lines

This module develops the Schwinger two-boson oscillator realization of the Lie algebra `su(2)` (and `sl(2, ℂ)`) on fixed-total-number Fock sectors `FockSector n := EuclideanSpace ℂ (Fin (n + 1))`.

**Main declarations**

- `RepresentationTheory.SU2.SchwingerBoson.FockSector`, `RepresentationTheory.SU2.SchwingerBoson.fockKet`, `RepresentationTheory.SU2.SchwingerBoson.annihilateA`, `RepresentationTheory.SU2.SchwingerBoson.createA`, `RepresentationTheory.SU2.SchwingerBoson.annihilateB`, `RepresentationTheory.SU2.SchwingerBoson.createB`, `RepresentationTheory.SU2.SchwingerBoson.numberA`, `RepresentationTheory.SU2.SchwingerBoson.numberB`.
- `RepresentationTheory.SU2.SchwingerBoson.annihilateA_comp_createA_sub_createA_comp_annihilateA`, `RepresentationTheory.SU2.SchwingerBoson.annihilateB_comp_createB_sub_createB_comp_annihilateB`, `RepresentationTheory.SU2.SchwingerBoson.numberA_add_numberB`.
- `RepresentationTheory.SU2.SchwingerBoson.schwingerPlus`, `RepresentationTheory.SU2.SchwingerBoson.schwingerMinus`, `RepresentationTheory.SU2.SchwingerBoson.schwingerThird`, `RepresentationTheory.SU2.SchwingerBoson.comm_schwingerPlus_schwingerMinus`, `RepresentationTheory.SU2.SchwingerBoson.comm_schwingerThird_schwingerPlus`, `RepresentationTheory.SU2.SchwingerBoson.comm_schwingerThird_schwingerMinus`, `RepresentationTheory.SU2.SchwingerBoson.isSl2Triple_schwinger`, `RepresentationTheory.SU2.SchwingerBoson.schwingerCasimir_eq`, `RepresentationTheory.SU2.SchwingerBoson.schwingerPlus_pow_fockKet_zero`.
- `RepresentationTheory.SU2.SchwingerBoson.su2CoherentState`, `RepresentationTheory.SU2.SchwingerBoson.norm_su2CoherentState`, `RepresentationTheory.SU2.SchwingerBoson.inner_su2CoherentState`.

**Sources**: [Biedenharn & Louck 1984](https://doi.org/10.1017/cbo9780511759888), *Angular Momentum in Quantum Physics: Theory and Application*


### Hermitian $\mathfrak{sl}_2$ $*$-Representations, Casimir Sectors, and Ladder Isometries

`PaperLib.RepresentationTheory.SU2.Sl2StarRep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SU2/Sl2StarRep.lean) · 54 public theorems · 15 definitions · 1,236 lines

This module develops the general theory of Hermitian $\mathfrak{sl}_2$ $*$-representations on complex inner product spaces, their quadratic Casimir operator, simultaneous orthogonal sector decompositions, normalized ladder isometries, and finite-dimensional spectral branching:

1. **Hermitian $\mathfrak{sl}_2$ $*$-representations (`Sl2StarRep.IsSl2StarRep`)**: equivalence with `IsSl2Triple ((2 : ℂ) • Sz) Sp Sm` under Hermiticity of `Sz` and adjointness of `Sp` and `Sm`, normal- and anti-normal-ordered identities for `Sl2StarRep.casimirOp`, symmetry, commutation with all generators, and positive semidefiniteness.
2. **Joint Casimir and magnetic sectors (`Sl2StarRep.sector`, `Sl2StarRep.casimirSector`)**: normalized raising/lowering ladder maps `Sl2StarRep.stepRaiseIsometry`, `Sl2StarRep.raiseToTopIsometry`, and `Sl2StarRep.ladderIsometry`, together with $M$-independence of matrix elements and restricted traces for operators commuting with `Sz, Sp, Sm`.
3. **Finite-dimensional spectral decomposition and rank-nullity branching**: vanishing of invalid `(twoS, twoM)` sectors, pairwise orthogonality of sectors, exhaustion of `V` and `casimirSector twoS` by valid sectors, multiplicity formula `dim (casimirSector twoS) = (twoS + 1) * dim (sector twoS twoS)`, and the highest-weight rank-nullity identity `Sl2StarRep.IsSl2StarRep.finrank_sector_top_add_finrank_eigenspace`.
4. **Spin-$1/2$ Pauli witness (`Sl2StarRep.isSl2StarRep_spinHalf`)**: concrete realization on `EuclideanSpace ℂ (Fin 2)` verifying `finrank (sector ... 1 1) = 1`, `finrank (sector ... 1 (-1)) = 1`, and `sector ... 0 0 = ⊥`.

**Main declarations**

- `Sl2StarRep.IsSl2StarRep`, `Sl2StarRep.casimirOp`: Hermitian $\mathfrak{sl}_2$ $*$-representation predicate and quadratic Casimir operator `Sz² + (1 / 2) • (Sp ∘ₗ Sm + Sm ∘ₗ Sp)`.
- `Sl2StarRep.IsSl2StarRep.toIsSl2Triple`, `Sl2StarRep.IsSl2StarRep.ofIsSl2Triple`: bridge to Mathlib's `IsSl2Triple ((2 : ℂ) • Sz) Sp Sm`.
- `Sl2StarRep.IsSl2StarRep.casimirOp_isSymmetric`, `Sl2StarRep.IsSl2StarRep.comm_casimirOp_sz`, `Sl2StarRep.IsSl2StarRep.comm_casimirOp_sp`, `Sl2StarRep.IsSl2StarRep.comm_casimirOp_sm`, `Sl2StarRep.IsSl2StarRep.inner_casimirOp_nonneg`: symmetry, centrality, and positivity of `casimirOp`.
- `Sl2StarRep.casimirEigenvalue`, `Sl2StarRep.szEigenvalue`, `Sl2StarRep.sector`, `Sl2StarRep.casimirSector`, `Sl2StarRep.raiseCoeff`: eigenvalues, joint sectors, and ladder normalization constants.
- `Sl2StarRep.IsSl2StarRep.stepRaiseIsometry`, `Sl2StarRep.IsSl2StarRep.raiseToTopIsometry`, `Sl2StarRep.IsSl2StarRep.ladderIsometry`: unitary ladder equivalences between `(twoS, twoM)` sectors.
- `Sl2StarRep.IsSl2StarRep.ladderIsometry_comm_of_comm`, `Sl2StarRep.IsSl2StarRep.inner_ladderIsometry_of_comm`, `Sl2StarRep.IsSl2StarRep.trace_restrict_sector_eq_of_comm`: spin-$0$ Wigner–Eckart commutation and $M$-independence of inner products and sector traces.
- `Sl2StarRep.IsSl2StarRep.orthogonalFamily_sector`, `Sl2StarRep.IsSl2StarRep.sector_eq_bot_of_not_valid`, `Sl2StarRep.IsSl2StarRep.iSup_sector_eq_top`, `Sl2StarRep.IsSl2StarRep.casimirSector_eq_iSup_sector`, `Sl2StarRep.IsSl2StarRep.finrank_casimirSector_eq`, `Sl2StarRep.IsSl2StarRep.finrank_sector_top_add_finrank_eigenspace`: finite-dimensional spectral decomposition and rank-nullity branching.
- `Sl2StarRep.spinHalfSz`, `Sl2StarRep.spinHalfSp`, `Sl2StarRep.spinHalfSm`, `Sl2StarRep.isSl2StarRep_spinHalf`: explicit spin-$1/2$ Pauli realization on `EuclideanSpace ℂ (Fin 2)`.

**Sources**: [Hall 2015](https://doi.org/10.1007/978-3-319-13467-3), *Lie Groups, Lie Algebras, and Representations*; [Biedenharn & Louck 1984](https://doi.org/10.1017/cbo9780511759888), *Angular Momentum in Quantum Physics: Theory and Application*


### Spin-$1/2$ Tensor-Power $\mathfrak{sl}_2$ System and $\mathrm{SU}(2)$ Ballot Branching

`PaperLib.RepresentationTheory.SU2.TensorBranching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SU2/TensorBranching.lean) · 21 public theorems · 11 definitions · 784 lines

This module instantiates `Sl2StarRep.IsSl2StarRep` on the $n$-site spin-$1/2$ Hilbert space `EuclideanSpace ℂ (Fin n → Fin 2)` and establishes the Haar character multiplicity and representation-level ballot branching law for $(\mathbb{C}^2)^{\otimes n}$:

1. **Collective spin-$1/2$ tensor operators (`Sl2StarRep`)**: the weight helper `Sl2StarRep.spinHalfSzWeight` and collective generators `Sl2StarRep.spinHalfTensorSz`, `Sl2StarRep.spinHalfTensorSp`, `Sl2StarRep.spinHalfTensorSm`, together with `Sl2StarRep.spinHalfTensorStarRep` (`IsSl2StarRep`), the exact binomial weight-space dimension `Sl2StarRep.finrank_eigenspace_spinHalfTensorSz`, the ballot highest-weight multiplicity `Sl2StarRep.finrank_sector_top_spinHalfTensor`, and explicit non-vacuity witnesses for $n = 2, 3, 4$.
2. **$\mathrm{SU}(2)$ Haar character multiplicities and ballot branching (`Sl2StarRep`)**: exact inner products of $(\mathrm{tr}\, g)^n$, `((symPower 1).tensorPower n).character`, and `(Representation.tensorPower ((TauCeti.stdRep ℂ 2).comp toGL) n).character` against `(symPower twoS).character`, together with the representation-level direct-sum isomorphisms `Sl2StarRep.nonempty_tensorPower_stdRep_equiv` and `Sl2StarRep.nonempty_tensorPower_symPower_one_equiv`.

**Main declarations**

- `Sl2StarRep.spinHalfSzWeight`, `Sl2StarRep.spinHalfSzWeight_def`, `Sl2StarRep.spinHalfSzWeight_apply`: magnetic weight sum of a binary spin configuration.
- `Sl2StarRep.spinHalfTensorSz`, `Sl2StarRep.spinHalfTensorSp`, `Sl2StarRep.spinHalfTensorSm`, `Sl2StarRep.spinHalfTensorStarRep`: collective $\mathfrak{sl}_2$ $*$-representation on `EuclideanSpace ℂ (Fin n → Fin 2)`.
- `Sl2StarRep.finrank_eigenspace_spinHalfTensorSz`, `Sl2StarRep.finrank_sector_top_spinHalfTensor`: weight-space binomial formula and highest-weight ballot multiplicity on `EuclideanSpace ℂ (Fin n → Fin 2)`.
- `Sl2StarRep.finrank_sector_top_spinHalfTensor_two_zero`, `Sl2StarRep.spinHalfTensor_fin2_singlet_mem_sector`, `Sl2StarRep.finrank_sector_top_spinHalfTensor_three_one`, `Sl2StarRep.finrank_sector_top_spinHalfTensor_four_zero`: nontrivial $n = 2, 3, 4$ witnesses.
- `Sl2StarRep.integral_trace_pow_mul_conj_character_symPower`, `Sl2StarRep.integral_character_tensorPower_symPower_one_mul_conj`, `Sl2StarRep.integral_character_tensorPower_stdRep_mul_conj`, `Sl2StarRep.ballotMultiplicity_tensor_spin`: Haar character multiplicity formulas for $(\mathbb{C}^2)^{\otimes n}$.
- `Sl2StarRep.nonempty_tensorPower_stdRep_equiv`, `Sl2StarRep.nonempty_tensorPower_symPower_one_equiv`: representation-level ballot branching isomorphisms in `Sl2StarRep`.

**Sources**: [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Biedenharn & Louck 1984](https://doi.org/10.1017/cbo9780511759888), *Angular Momentum in Quantum Physics: Theory and Application*


### Weyl's Unitary Trick, Cyclic Rigidity, and the $\mathrm{Sp}(1) \to \mathrm{SO}(S^2)$ Double Cover

`PaperLib.RepresentationTheory.SU2.UnitaryRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SU2/UnitaryRigidity.lean) · 31 public theorems · 23 definitions · 991 lines

Establishes:

1. Weyl's unitary trick for finite subgroups of `Matrix.GeneralLinearGroup (Fin 2) ℂ` (`Matrix.exists_conj_mem_unitaryGroup_of_finite`, `Matrix.exists_conj_mem_specialUnitaryGroup_of_finite`).
2. Canonical cyclic subgroups `Quaternion.cyclicUnitarySubgroup n ≤ unitary ℍ[ℝ]` and rigidity on the `i`-circle (`Quaternion.eq_cyclicUnitarySubgroup_of_imJ_eq_zero_of_imK_eq_zero`).
3. Exact normalizer `N(Q₈) = O*` in `unitary ℍ[ℝ]` (`Quaternion.normalizer_binaryDihedralUnitarySubgroup_two`).
4. The `unitSphereRotHom : unitary ℍ[ℝ] →* Equiv.Perm {v : EuclideanSpace ℝ (Fin 3) // ‖v‖ = 1}` double cover with kernel `{±1}`, fixed-pole pairs, and cyclic/dihedral/tetrahedral/normal-`V₄` conjugacy rigidity lemmas.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_conj_mem_unitaryGroup_of_finite`, `exists_conj_mem_specialUnitaryGroup_of_finite`, `cyclicUnitaryGenerator`, `coe_cyclicUnitaryGenerator`, `cyclicUnitarySubgroup`, `cyclicUnitarySubgroup_def`, `cyclicUnitarySubgroup_eq_closure`, `cyclicUnitaryGenerator_mem`, `unitaryEquivSpecialUnitaryGroup_cyclicUnitaryGenerator`, `coe_unitaryEquivSpecialUnitaryGroup_cyclicUnitaryGenerator`, `re_cyclicUnitaryGenerator_pow`, `orderOf_cyclicUnitaryGenerator`, `natCard_cyclicUnitarySubgroup`, `cyclicUnitarySubgroup_zero`, `cyclicUnitarySubgroup_one`, `map_unitaryEquivSpecialUnitaryGroup_cyclicUnitarySubgroup`, `map_unitaryEquivSpecialUnitaryGroup_binaryDihedralUnitarySubgroup`, `eq_cyclicUnitarySubgroup_of_imJ_eq_zero_of_imK_eq_zero`, `normalizer_binaryDihedralUnitarySubgroup_two`, `unitSphereAntipode`, `unitSphereAntipode_involutive`, `unitSphereAntipode_ne`, `unitSphereBasePole`, `unitSphereRotHom`, `unitSphereRotHom_antipode`, `mem_ker_unitSphereRotHom`, `neg_one_mem_iff_even_natCard`, `natCard_eq_two_mul_natCard_map_unitSphereRotHom`, `neg_one_mem_of_even_natCard_map_unitSphereRotHom`, `exists_fixed_poles_unitSphereRotHom`, `exists_conj_cyclicUnitarySubgroup_of_fixed_pole`, `exists_conj_binaryDihedralUnitarySubgroup_of_antipodal_orbit`, `exists_conj_Q8_of_card_eight`, `eq_binaryTetrahedralSubgroup_of_card_twentyFour`, `lift_unitSphereRotHom_props`, `exists_conj_le_binaryOctahedral_of_normal_kleinFour`

**Sources**: [Conway & Smith 2003](https://doi.org/10.1201/9781439864180), *On Quaternions and Octonions: Their Geometry, Arithmetic, and Symmetry*; [Simon 1995](https://doi.org/10.1090/gsm/010), *Representations of Finite and Compact Groups*


### Wigner Small-$d$ and Big-$D$ Rotation Matrices

`PaperLib.RepresentationTheory.SU2.WignerMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/SU2/WignerMatrix.lean) · 26 public theorems · 5 definitions · 1,213 lines

This module defines the Wigner small-$d$ matrix elements $d^J_{M, M'}(\beta)$ and big-$D$ matrix elements $D^J_{M, M'}(\alpha, \beta, \gamma)$ for $\mathrm{SU}(2)$ using half-integer spins encoded by `twoJ : ℕ` ($J = \mathrm{twoJ}/2$) and `twoM twoM' : ℤ` ($M = \mathrm{twoM}/2$, $M' = \mathrm{twoM}'/2$), following the Varshalovich/Wigner phase convention.

**Main Definitions**

- `RepresentationTheory.SU2.IsWignerIndex`: validity predicate for spin-projection triples `(twoJ, twoM, twoM')`.
- `RepresentationTheory.SU2.wignerSign`: phase factor $(-1)^{M - M'}$ when $M' < M$ and $1$ otherwise.
- `RepresentationTheory.SU2.wignerSmallD`: real Wigner $d$-matrix element defined via Jacobi polynomials $P_s^{(\mu, \nu)}(\cos \beta)$.
- `RepresentationTheory.SU2.wignerD` and `RepresentationTheory.SU2.wignerDConj`: complex Wigner $D$-matrix element and its complex conjugate.

**Main Results**

- `wignerSmallD_eq_sum`: equivalence with the Wigner binomial sum formula.
- `wignerSmallD_pi_div_two_eq_sum`: simplified binomial sum at $\beta = \pi / 2$.
- `wignerSmallD_zero`, `wignerSmallD_swap`, `wignerSmallD_neg`, `wignerSmallD_neg_angle`, `wignerSmallD_pi_div_two_neg_left`: fundamental evaluation and symmetry identities.
- `wignerSmallD_mul_add`, `wignerSmallD_orthogonal_rows`: matrix multiplication (addition) theorem and row orthogonality.
- All results are proved under standard Lean axioms.

**Sources**: [Vilenkin 1968](https://doi.org/10.1090/mmono/022), *Special Functions and the Theory of Group Representations*; [Biedenharn & Louck 1984](https://doi.org/10.1017/cbo9780511759888), *Angular Momentum in Quantum Physics: Theory and Application*


