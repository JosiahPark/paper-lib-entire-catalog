# Difference Set

Area `PaperLib.Combinatorics.DifferenceSet` of DeepMind's PaperLib: 25 modules, 939 public theorems, 157 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CayleyTransfer` | 130 | Cayley Digraph Characterization and Combinatorial Transfer for Difference Sets |
| `CharacterDuality` | 51 | Character-Sum Characterization and Delsarte Duality for Partial Difference Sets |
| `CharacterMultiplicity` | 19 | Character Multiplicities, Subgroup Projections, and Parameter Classification for PDSs |
| `CyclicPDS` | 17 | Type II Cyclic Partial Difference Set Triviality Theorem |
| `Defs` | 111 | Difference Multiplicities, Multiplicative Difference Sets, PDSs, RDSs, and EDFs |
| `DennistonEven` | 18 | Characteristic-Two Elementary Abelian Denniston Partial Difference Sets |
| `DennistonGaloisPDS` | 16 | Davis–Xiang Galois-Ring Denniston Partial Difference Sets |
| `DennistonGaloisRing` | 33 | Galois Ring `GR(4, t)` Presentation via `TruncatedWittVector 2 2 F` |
| `DennistonOdd` | 7 | Odd-Characteristic Denniston Partial Difference Sets and Frobenius Stabilizers |
| `DennistonOddFibers` | 33 | Quadratic Norm Fibers and Cyclotomic Presentation for Odd-Characteristic Denniston Sets |
| `DillonDihedral` | 76 | Dillon's Dihedral Trick and Its Partial Converse |
| `Divisible` | 25 | Divisible Difference Sets |
| `HyperplaneConstruction` | 24 | Hyperplane Families and Canonical Dual Projective Realization |
| `HyperplaneDifferenceSet` | 10 | Singer Multiplicative Hyperplane Difference Sets |
| `KoukouvinosSeries` | 29 | Planar Conic-Sum Construction and the Koukouvinos D-Optimal Difference-Family Series |
| `MaPrimeDivisors` | 17 | Ma's Prime-Divisor Lemma for Regular Partial Difference Sets |
| `Multiplier` | 32 | Ma's Multiplier Theorem for Partial Difference Sets |
| `MultisetExternal` | 59 | Multiset External Difference Families and Abelian Pairwise Collapse |
| `QuadricPDS` | 20 | Type II Partial Difference Sets from Nondegenerate Quadrics in All Characteristics |
| `Singer` | 13 | Singer Perfect Difference Sets |
| `SingerHyperplane` | 8 | Higher-Dimensional Singer Difference Sets and Projective Hyperplane Families |
| `SingerHyperplaneExt` | 7 | Singer Hyperplane Difference Sets |
| `StrongExternal` | 64 | Strong, Generalized, Pairwise, Non-Disjoint, and Circular External Difference Families |
| `StronglyRegular` | 36 | Strongly Regular Cayley Graphs and Group-Ring Characterizations of PDSs |
| `Supplementary` | 84 | Two-Block Supplementary Difference Families, D-Optimal Parameters, and Circulant Gram Matrices |

### Cayley Digraph Characterization and Combinatorial Transfer for Difference Sets

`PaperLib.Combinatorics.DifferenceSet.CayleyTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceSet/CayleyTransfer.lean) · 130 public theorems · 28 definitions · 1,436 lines

This module develops the right-translation Cayley digraph and right-action semidirect product framework for combinatorial transfer of difference sets, partial difference sets (including regular and Type II PDSs), relative difference sets, and external (partial) difference families:

1. **Right-translation Cayley digraphs (`Digraph.rightCayley`)**: the digraph with arc `x → y` iff `y * x⁻¹ ∈ S`, bridged explicitly to `Digraph.cayley` via `rightCayleyIsoCayleyOp` and `rightCayleyIsoCayleyInv`, Frattini factorization of `Aut(rightCayley G S)`, common in-neighbor count `|N⁻(y) ∩ N⁻(x)| = mulDiffCount D D (y * x⁻¹)`, and walk characterizations of DSs, PDSs, and RDSs.
2. **Right-action semidirect product (`RightAutSemidirect`) and `Holomorph` bridge**: `Aut(G) ⋉ G` with `(φ₁, g₁) * (φ₂, g₂) = (φ₂ * φ₁, φ₂ g₁ * g₂)`, explicit isomorphism `mulEquivHolomorphOp : RightAutSemidirect G ≃* (Holomorph G)ᵐᵒᵖ`, faithful right action `act` / `toPerm`, and stabilizer characterization `toPerm z ∈ autSubgroup (rightCayley G D) ↔ z ∈ stabilizerSubgroup D`.
3. **Translation core, coset action, and regular base-orbit criterion**: `translationCore`, `actCoset` on `G ⧸ translationCore calG`, `IsTransitiveRightCosetAction`, and equivalence with `IsRegularBaseOrbit`.
4. **Bidirectional combinatorial transfer theorems**: `transferFinset`, `transferSubgroup`, the intrinsic forbidden locus `Finset.rdsNonTwoStepSet`, and `↔` transfer theorems for DSs, PDSs, regular/Type II PDSs, RDSs (including unconditional forward transfer when `l ≠ 0`), EDFs, and EPDFs.
5. **Equivariant cyclic and index-2 subgroup constructors & witnesses**: `cyclicExtensionSubgroup`, `indexTwoSubgroup`, regularity/non-commutativity criteria, and `[Nontrivial]` witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`rightCayley`, `rightCayleyIsoCayleyOp`, `rightCayleyIsoCayleyInv`, `rightCayleyMulRightIso`, `isVertexTransitive_rightCayley`, `autSubgroup`, `mem_autSubgroup_iff`, `rightCayleyBaseStabilizer`, `rightCayley_adj`, `rightCayleyIsoCayleyOp_apply`, `rightCayleyIsoCayleyOp_symm_apply`, `rightCayleyIsoCayleyInv_apply`, `rightCayleyIsoCayleyInv_symm_apply`, `rightCayleyMulRightIso_apply`, `rightCayleyMulRightIso_symm_apply`, `mem_rightCayleyBaseStabilizer_iff`, `mulRight_mem_autSubgroup_rightCayley`, `frattini_factorization_rightCayley`, `rightCayleyOutNeighbors`, `mem_rightCayleyOutNeighbors_iff`, `card_rightCayleyOutNeighbors`, `rightCayleyOutNeighbors_one`, `rightCayleyInNeighbors`, `mem_rightCayleyInNeighbors_iff`, `card_inter_rightCayleyInNeighbors`, `isMulDifferenceSet_iff_rightCayleyInNeighbors`, `isMulPartialDifferenceSet_iff_rightCayleyInNeighbors`, `isMulRelativeDifferenceSet_iff_rightCayleyInNeighbors`, `mulAutStabilizer`, `mem_mulAutStabilizer_iff`, `mem_mulAutStabilizer_iff_map_eq`, `toEquiv_mem_rightCayleyBaseStabilizer_iff`, `rdsNonTwoStepSet`, `mem_rdsNonTwoStepSet_iff`, `IsMulRelativeDifferenceSet.mem_subgroup_iff_rdsNonTwoStepSet`, `IsMulRelativeDifferenceSet.unique_forbidden_subgroup`, `IsMulRelativeDifferenceSet.aut_mem_subgroup_iff_of_ne_zero`, `IsMulRelativeDifferenceSet.aut_mem_subgroup_of_ne_zero`, `RightAutSemidirect`, `mulEquivHolomorphOp` …

**Literature-linked results**

- *theorem, close match* — Frattini factorization of right-Cayley automorphism groups, common in-neighbor walk characterizations, and bidirectional transfer theorems for difference sets, partial difference sets, relative difference sets, and external difference families. (130 declarations; Sabidussi 1958; Bruck 1955; Ma 1994)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Pott 1995](https://doi.org/10.1007/bfb0094449), *Finite Geometry and Character Theory*; [Sabidussi 1958](https://doi.org/10.1090/s0002-9939-1958-0097068-7), *On a class of fixed-point-free graphs*; [Bruck 1955](https://doi.org/10.1090/s0002-9947-1955-0069791-3), *Difference sets in a finite group*; [Ma 1994](https://doi.org/10.1007/bf01388454), *A survey of partial difference sets*


### Character-Sum Characterization and Delsarte Duality for Partial Difference Sets

`PaperLib.Combinatorics.DifferenceSet.CharacterDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceSet/CharacterDuality.lean) · 51 public theorems · 3 definitions · 1,401 lines

Flags: 2 formalization caveats

This module develops discrete Fourier analysis for regular partial difference sets (PDSs) in finite abelian groups over `ℂ`, following Ma (1994) and Delsarte (1973):

1. **Discriminant positivity and nonnegativity**: `Finset.IsRegularPDS.four_le_pdsDiscriminant`, `pdsDiscriminant_pos`, `pdsDiscriminant_eq_sq_of_card_eq`, `pdsDiscriminant_nonneg`, and `pdsDiscriminant_nonneg_of_one_lt`.
2. **Ma's character-sum characterization (`Finset.isRegularPDS_iff_charSum_mem`)**: Fourier square formula `charSum_sq_eq_sum_addDiffCount`, quadratic equation `IsRegularPDS.charSum_sq_eq`, `Complex.sqrt` and `Real.sqrt` eigenvalue formulas, and the `↔` characterization via Fourier inversion.
3. **Delsarte dual partial difference sets (`Finset.dualPDSPos`, `Finset.dualPDSNeg`)**: partition of `AddChar G ℂ \ {0}`, negation closure, exact cardinalities and `0 < #S < v - 1`, character evaluations on `G \ {0}`, Delsarte's Dual PDS Theorems, algebraic and unconditional Type II duality, and biduality via `AddChar.doubleDualEquiv`.
4. **Concrete witnesses**: `ZMod 4` (`{1, 3}`), `ZMod 5` (`{1, 4}` Paley non-Type-II), `ZMod 6` (`{2, 4}` with `m = 0`), and `ZMod 3` (`{1, 2}` boundary `k = v - 1`).

**Main declarations**

- `Finset.IsRegularPDS.four_le_pdsDiscriminant`, `Finset.IsRegularPDS.pdsDiscriminant_pos`, `Finset.IsRegularPDS.pdsDiscriminant_nonneg`, `Finset.IsRegularPDS.pdsDiscriminant_nonneg_of_one_lt`
- `Finset.charSum_sq_eq_sum_addDiffCount`, `Finset.IsRegularPDS.charSum_sq_eq`, `Finset.IsRegularPDS.two_mul_charSum_sub_sq_eq`, `Finset.IsRegularPDS.charSum_eq_complex_sqrt`, `Finset.IsRegularPDS.charSum_eq_real_sqrt`, `Finset.isRegularPDS_iff_charSum_mem`
- `Finset.dualPDSPos`, `Finset.dualPDSNeg`, `Finset.IsRegularPDS.card_dualPDSPos_eq`, `Finset.IsRegularPDS.card_dualPDSNeg_eq`, `Finset.IsRegularPDS.sum_dualPDSPos_apply`, `Finset.IsRegularPDS.sum_dualPDSNeg_apply`, `Finset.IsRegularPDS.exists_isRegularPDS_dualPDSPos`, `Finset.IsRegularPDS.exists_isRegularPDS_dualPDSNeg`, `Finset.isTypeIIPDS_dualPDSPos_of_eq`, `Finset.isTypeIIPDS_dualPDSNeg_of_eq`, `Finset.IsTypeIIPDS.exists_isTypeIIPDS_dualPDSPos`, `Finset.IsTypeIIPDS.exists_isTypeIIPDS_dualPDSNeg`, `Finset.IsRegularPDS.dualPDSPos_dualPDSPos_map_doubleDualEquiv_symm`, `Finset.IsRegularPDS.dualPDSNeg_dualPDSNeg_map_doubleDualEquiv_symm`

**Literature-linked results**

- *theorem, close match* — Discriminant positivity, Ma's two-eigenvalue character-sum characterization of regular partial difference sets, Delsarte dual partial difference set theorems, Type II duality, and Pontryagin biduality. (51 declarations; Delsarte 1973; Ma 1984; Ma 1994)

**Sources**: [Pott 1995](https://doi.org/10.1007/bfb0094449), *Finite Geometry and Character Theory*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Delsarte 1973](https://doi.org/10.1016/s0019-9958(73)80007-5), *Four fundamental parameters of a code and their combinatorial significance*; [Ma 1994](https://doi.org/10.1007/bf01388454), *A survey of partial difference sets*; [Ma 1984](https://doi.org/10.1016/0012-365x(84)90105-5), *Partial difference sets*


### Character Multiplicities, Subgroup Projections, and Parameter Classification for PDSs

`PaperLib.Combinatorics.DifferenceSet.CharacterMultiplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceSet/CharacterMultiplicity.lean) · 19 public theorems · 1 definitions · 648 lines

This module develops cyclotomic character-sum eigenvalue multiplicities, Ma's quotient-group character projection identity along arbitrary subgroups, coprime-factor Hall subgroup existence for finite abelian groups, and the complete parameter classification of regular `(2n^2 + 1, 2n, 1, 2)`-partial difference sets (Berlekamp--van Lint--Seidel; Ma), together with both multiplicative and additive interfaces and concrete witnesses.

**Main declarations**

- `CommGroup.card_ker_powMonoidHom_of_card_eq_mul_coprime`, `CommGroup.exists_subgroup_card_eq_of_card_eq_mul_coprime`, `AddCommGroup.card_ker_nsmulAddMonoidHom_of_card_eq_mul_coprime`, `AddCommGroup.exists_addSubgroup_card_eq_of_card_eq_mul_coprime`: coprime-factor subgroup and quotient order decomposition in finite abelian groups.
- `Finset.IsRegularMulPDS.mulCharSum_eq_or_eq_of_sq_eq`, `Finset.IsRegularMulPDS.exists_charSum_multiplicities`, `Finset.IsRegularPDS.exists_charSum_multiplicities`: Type II integer eigenvalues and character multiplicity equations.
- `Finset.IsRegularMulPDS.exists_quotient_charSum_count`, `Finset.IsRegularPDS.exists_quotient_charSum_count`: Ma's subgroup projection identity counting `#(D.filter (· ∈ P))` via quotient characters.
- `Finset.IsRegularMulPDS.eq_eleven_of_three_le_one_two`, `Finset.IsRegularMulPDS.eq_one_or_two_or_eleven_of_one_two`, `Finset.IsRegularPDS.eq_eleven_of_three_le_one_two`, `Finset.IsRegularPDS.eq_one_or_two_or_eleven_of_one_two`: classification of regular `(2n^2 + 1, 2n, 1, 2)`-partial difference sets in finite abelian groups.
- `Finset.isRegularPDS_one_two_zmod_three`, `Finset.isRegularMulPDS_one_two_zmod_three`, `Finset.isRegularPDS_hamming_zmod_three_prod`, `Finset.isRegularMulPDS_hamming_zmod_three_prod`, `Finset.not_exists_isRegularPDS_nineteen_six_one_two`, `Finset.not_exists_isRegularMulPDS_nineteen_six_one_two`: positive witnesses for `n = 1, 2` and nonexistence witness for `n = 3`.

**Literature-linked results**

- *theorem, close match* — Coprime torsion-subgroup decomposition, Type II character-sum eigenvalue multiplicities, quotient-group character projections, and the parameter classification `n ∈ {1, 2, 11}` for abelian `(2n^2 + 1, 2n, 1, 2)`-partial difference sets. (18 declarations; Ma 1984; Ma 1994; Berlekamp, van Lint & Seidel 1991)

**Sources**: [Pott 1995](https://doi.org/10.1007/bfb0094449), *Finite Geometry and Character Theory*; [Lander 1983](https://doi.org/10.1017/cbo9780511662164), *Symmetric Designs*; [Ma 1984](https://doi.org/10.1016/0012-365x(84)90105-5), *Partial difference sets*; [Ma 1994](https://doi.org/10.1007/bf01388454), *A survey of partial difference sets*; [Berlekamp, van Lint & Seidel 1991](https://doi.org/10.1016/b978-0-12-189420-7.50012-8), *A Strongly Regular Graph Derived from the Perfect Ternary Golay Code*


### Type II Cyclic Partial Difference Set Triviality Theorem

`PaperLib.Combinatorics.DifferenceSet.CyclicPDS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceSet/CyclicPDS.lean) · 17 public theorems · 2 definitions · 1,463 lines

This module proves the triviality theorem for Type II regular partial difference sets in finite cyclic groups (Ma 1984 / Leung–Ma 1990): if `D` is a Type II regular `(v, k, l, m)`-partial difference set in `ZMod v` (or any finite cyclic group of order `v`) with `k < v - 1`, then necessarily `m = 0` or `m = k`.

**Main declarations**

- `Finset.mulDiffCount_le_card_left`, `Finset.addDiffCount_le_card_left`: upper bound `mulDiffCount A B g ≤ #A` (and additive counterpart) for difference multiplicities.
- `Finset.IsTypeIIPDS.eq_zero_or_eq_card_of_zmod`, `Finset.IsTypeIIMulPDS.eq_zero_or_eq_card_of_zmod`, `Finset.IsTypeIIPDS.eq_zero_or_eq_card_of_isAddCyclic`, `Finset.IsTypeIIMulPDS.eq_zero_or_eq_card_of_isCyclic`: Type II cyclic PDS triviality theorem.
- `Finset.IsRegularPDS.not_isSquare_pdsDiscriminant_of_zmod`, `Finset.IsRegularPDS.not_isTypeIIPDS_of_zmod`, `Finset.IsRegularPDS.pdsDiscriminant_eq_of_zmod`: non-Type-II and discriminant consequences for proper regular cyclic PDSs with `0 < m < k < v - 1` (plus general cyclic counterparts).
- `Finset.isTypeIIPDS_zmod_six`, `Finset.not_isTypeIIPDS_paleyFive_of_cyclic`, `Finset.pdsDiscriminant_paleyFive_eq`, `Finset.isTypeIIPDS_zmod_five_erase_zero`: active `[Nontrivial]` Type II witness in `ZMod 6`, Paley `ZMod 5` non-Type-II witness, and sharpness witness for `k < v - 1`.

**Literature-linked results**

- *theorem, close match* — Triviality of proper Type II regular partial difference sets in finite cyclic groups (`m = 0` or `m = k` when `k < v - 1`) and discriminant rigidity `Δ = v`. (17 declarations; Ma 1984; Leung & Ma 1995; Ma 1994)

**Sources**: [Baumert 1971](https://doi.org/10.1007/bfb0061260), *Cyclic Difference Sets*; [Pott 1995](https://doi.org/10.1007/bfb0094449), *Finite Geometry and Character Theory*; [Ma 1984](https://doi.org/10.1016/0012-365x(84)90105-5), *Partial difference sets*; [Leung & Ma 1995](https://doi.org/10.1112/blms/27.6.553), *Partial Difference Sets with Paley Parameters*; [Ma 1994](https://doi.org/10.1007/bf01388454), *A survey of partial difference sets*


### Difference Multiplicities, Multiplicative Difference Sets, PDSs, RDSs, and EDFs

`PaperLib.Combinatorics.DifferenceSet.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceSet/Defs.lean) · 111 public theorems · 10 definitions · 1,474 lines

This module establishes the foundational definitions, `@[to_additive]` multiplicative–additive bridges, isomorphism transport lemmas, counting identities, and `[Nontrivial]` witnesses for:

1. **Difference multiplicities and inverse closure** (`Finset.mulDiffCount`, `Finset.addDiffCount`, `Finset.IsInvClosed`, `Finset.IsNegClosed`).
2. **Multiplicative and additive difference sets** (`Finset.IsMulDifferenceSet`, bridged via `@[to_additive existing Finset.IsDifferenceSet]`).
3. **Partial difference sets, regularity, and Type II discriminants** (`Finset.IsMulPartialDifferenceSet`, `Finset.IsPartialDifferenceSet`, `Finset.IsRegularMulPDS`, `Finset.IsRegularPDS`, `Finset.pdsDiscriminant`, `Finset.IsTypeIIMulPDS`, `Finset.IsTypeIIPDS`).
4. **Relative difference sets** (`Finset.IsMulRelativeDifferenceSet`, `Finset.IsRelativeDifferenceSet`).
5. **External difference families and external partial difference families** (`Finset.IsMulExternalDifferenceFamily`, `Finset.IsExternalDifferenceFamily`, `Finset.IsMulExternalPartialDifferenceFamily`, `Finset.IsExternalPartialDifferenceFamily`).

**Main declarations**

- `Finset.mulDiffCount`, `Finset.addDiffCount`, `Finset.mulDiffCount_one_eq_card_inter`, `Finset.mulDiffCount_self_one`, `Finset.sum_mulDiffCount`, `Finset.mulDiffCount_inv`, `Finset.mulDiffCount_map_mulEquiv`, `Finset.mulDiffCount_map_ofAdd`.
- `Finset.IsInvClosed`, `Finset.IsNegClosed`, `Finset.IsInvClosed.inv_mem_of_mem`, `Finset.isInvClosed_iff_inv_eq`.
- `Finset.IsMulDifferenceSet`, `Finset.IsMulDifferenceSet.mul_sub_one_eq`, `MulEquiv.isMulDifferenceSet_map_iff`, `Finset.isMulDifferenceSet_map_ofAdd_iff`, `Finset.isDifferenceSet_map_ofMul_iff`.
- `Finset.IsMulPartialDifferenceSet`, `Finset.IsPartialDifferenceSet`, `Finset.IsRegularMulPDS`, `Finset.IsRegularPDS`, `Finset.pdsDiscriminant`, `Finset.IsTypeIIMulPDS`, `Finset.IsTypeIIPDS`, `Finset.IsMulPartialDifferenceSet.isInvClosed_of_ne_of_notMem`, `Finset.IsRegularMulPDS.counting_eq`.
- `Finset.IsMulRelativeDifferenceSet`, `Finset.IsRelativeDifferenceSet`, `Finset.IsMulRelativeDifferenceSet.eq_of_mul_inv_mem`, `Finset.IsMulRelativeDifferenceSet.card_le`, `Finset.IsMulRelativeDifferenceSet.mul_sub_one_eq`.
- `Finset.IsMulExternalDifferenceFamily`, `Finset.IsExternalDifferenceFamily`, `Finset.IsMulExternalPartialDifferenceFamily`, `Finset.IsExternalPartialDifferenceFamily`, `Finset.IsMulExternalDifferenceFamily.counting_eq`, `Finset.IsMulExternalPartialDifferenceFamily.counting_eq`.

**Literature-linked results**

- *theorem, close match* — Counting identities, complementation and group-isomorphism invariance, multiplicative-to-additive bridges, and finite cyclic witnesses. (111 declarations; Bruck 1955; Elliott & Butson 1966; Ma 1994; Chang & Ding 2006)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Baumert 1971](https://doi.org/10.1007/bfb0061260), *Cyclic Difference Sets*; [Bruck 1955](https://doi.org/10.1090/s0002-9947-1955-0069791-3), *Difference sets in a finite group*; [Elliott & Butson 1966](https://doi.org/10.1215/ijm/1256055004), *Relative difference sets*; [Ma 1994](https://doi.org/10.1007/bf01388454), *A survey of partial difference sets*; [Chang & Ding 2006](https://doi.org/10.1007/s10623-006-0005-7), *Constructions of External Difference Families and Disjoint Difference Families*


### Characteristic-Two Elementary Abelian Denniston Partial Difference Sets

`PaperLib.Combinatorics.DifferenceSet.DennistonEven` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceSet/DennistonEven.lean) · 18 public theorems · 4 definitions · 721 lines

This module formalizes Denniston's (1969) elementary abelian projective-cone partial difference sets over a finite field `F` of characteristic `2`, together with the universal Denniston discriminant identity reused across all three Denniston families:

1. **General Denniston discriminant identity**: `pdsDiscriminant_denniston` proves `Δ = (q * m) ^ 2` for any Denniston parameter tuple with `2 ≤ m ≤ q`.
2. **Elementary abelian Denniston projective-cone PDSs** (Denniston 1969): over a finite field `F` of characteristic `2`, given an anisotropic binary quadratic form `Q_θ(x, y) = x ^ 2 + x * y + θ * y ^ 2` (`Algebra.trace (ZMod 2) F θ = 1`, reused directly from `PaperLib.Combinatorics.FiniteFieldIncidence.DennistonArc`) and a `ZMod 2`-subspace `H : Submodule (ZMod 2) F` of cardinality `m ≥ 2`, the projective cone `dennistonConeFinset θ H = {(c, c * a, c * b) | c ≠ 0, Q_θ(a, b) ∈ H}` (and its symmetric-form counterpart `dennistonSymConeFinset b H` using `x ^ 2 + b * x * y + y ^ 2`) is a Type II regular partial difference set in `F × (F × F)` with Denniston parameters `(q ^ 3, ((q + 1) * (m - 1) + 1) * (q - 1), q - m + ((q + 1) * (m - 1) + 1) * (m - 2), ((q + 1) * (m - 1) + 1) * (m - 1))` and discriminant `(q * m) ^ 2`. We also construct the involutive coordinate-swap automorphism `dennistonSwapAddAut` stabilizing the symmetric cone.

**Main declarations**

- `Finset.pdsDiscriminant_denniston`, `Finset.isSquare_pdsDiscriminant_denniston`: discriminant identity `Δ = (q * m) ^ 2` for general Denniston parameters.
- `Finset.dennistonConeFinset`, `Finset.card_dennistonConeFinset`, `Finset.isPartialDifferenceSet_dennistonConeFinset`, `Finset.isRegularPDS_dennistonConeFinset`, `Finset.isTypeIIPDS_dennistonConeFinset`, `Finset.isTypeIIPDS_dennistonConeFinset_pow_two`: elementary abelian Denniston projective-cone PDSs and their `2 ^ m`, `2 ^ r` specialization.
- `Finset.dennistonSymQuadForm`, `Finset.dennistonSymConeFinset`, `Finset.isTypeIIPDS_dennistonSymConeFinset`, `Finset.dennistonSwapAddAut`, `Finset.map_dennistonSwapAddAut_dennistonSymConeFinset`: symmetric-form Denniston cone and its coordinate-swap stabilizer automorphism.

**Literature-linked results**

- *theorem, close match* — Universal Denniston square-discriminant identity `Δ = (q * m)^2` and Type II regular partial difference set proofs for characteristic-two projective cones. (18 declarations; Denniston 1969; Abatangelo & Larato 1989; Calderbank & Kantor 1986; Ma 1994)

**Sources**: [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Denniston 1969](https://doi.org/10.1016/s0021-9800(69)80095-5), *Some maximal arcs in finite projective planes*; [Calderbank & Kantor 1986](https://doi.org/10.1112/blms/18.2.97), *The Geometry of Two-Weight Codes*; [Ma 1994](https://doi.org/10.1007/bf01388454), *A survey of partial difference sets*; [Abatangelo & Larato 1989](https://doi.org/10.1007/bf00181551), *A characterization of Denniston's maximal arcs*


### Davis–Xiang Galois-Ring Denniston Partial Difference Sets

`PaperLib.Combinatorics.DifferenceSet.DennistonGaloisPDS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceSet/DennistonGaloisPDS.lean) · 16 public theorems · 5 definitions · 1,100 lines

This module formalizes Davis and Xiang's (2000) Denniston partial difference sets in the additive group of `(TruncatedWittVector 2 2 F) × F ≅ C_4^t × C_2^t`:

1. **Davis–Xiang coset construction and shear stabilizer**: constructs `galoisRingDennistonFinset φ w` as a union of cosets of trace hyperplanes `K_u = {galoisRingTwoMul (u ^ 2 * z) | φ z = 0}`, proves `#D = (q - 1) ^ 2 * (q / 2)`, and constructs the elementary abelian family of order-`2` shear automorphisms `galoisRingShearAddAut F v` fixing every coset and stabilizing `D` setwise for all `v : F`.
2. **Type II regular PDS theorems**: proves `isPartialDifferenceSet_galoisRingDennistonFinset`, `isRegularPDS_galoisRingDennistonFinset`, `isTypeIIPDS_galoisRingDennistonFinset`, and the expanded power-of-two specialization `isTypeIIPDS_galoisRingDennistonFinset_pow_two`.

**Main declarations**

- `Finset.galoisRingCosetCenter`, `Finset.galoisRingCosetFinset`, `Finset.galoisRingFiberFinset`, `Finset.galoisRingDennistonFinset`: Davis–Xiang construction in `(TruncatedWittVector 2 2 F) × F`.
- `Finset.galoisRingShearAddAut`, `Finset.galoisRingShearAddAut_mem_coset`, `Finset.map_galoisRingShearAddAut_galoisRingDennistonFinset`: order-`2` shear automorphisms.
- `Finset.isPartialDifferenceSet_galoisRingDennistonFinset`, `Finset.isRegularPDS_galoisRingDennistonFinset`, `Finset.isTypeIIPDS_galoisRingDennistonFinset`, `Finset.isTypeIIPDS_galoisRingDennistonFinset_pow_two`: Davis–Xiang Type II regular PDS theorems.

**Literature-linked results**

- *theorem, close match* — Shear-automorphism coset invariance, cardinality formula, and Type II regular partial difference set theorems with Denniston parameters in `GR(4, t)` extensions. (16 declarations; Chen, Ray-Chaudhuri & Xiang 1996; Ray-Chaudhuri & Xiang 1996; Davis & Jedwab 1997)

**Sources**: [Wan 2003](https://doi.org/10.1142/5350), *Lectures on Finite Fields and Galois Rings*; [Pott 1995](https://doi.org/10.1007/bfb0094449), *Finite Geometry and Character Theory*; [Chen, Ray-Chaudhuri & Xiang 1996](https://doi.org/10.1006/jcta.1996.0100), *Constructions of Partial Difference Sets and Relative Difference Sets Using Galois Rings II*; [Ray-Chaudhuri & Xiang 1996](https://doi.org/10.1007/bf00130580), *Constructions of partial difference sets and relative difference sets using Galois rings*; [Davis & Jedwab 1997](https://doi.org/10.1006/jcta.1997.2796), *A Unifying Construction for Difference Sets*


### Galois Ring `GR(4, t)` Presentation via `TruncatedWittVector 2 2 F`

`PaperLib.Combinatorics.DifferenceSet.DennistonGaloisRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceSet/DennistonGaloisRing.lean) · 33 public theorems · 6 definitions · 595 lines

This module formalizes the Galois ring `GR(4, t) ≅ W₂(F)` via Mathlib's canonical length-`2` truncated Witt ring `TruncatedWittVector 2 2 F`, establishing:

1. **Explicit Witt coordinate arithmetic**: formulas for `+`, `-`, `*`, `1`, and `2 * ·` on `TruncatedWittVector 2 2 F`, the `2`-adic multiplication map `galoisRingTwoMul`, and the coordinate equivalence `lengthTwoEquivProd : TruncatedWittVector 2 2 F ≃ F × F`.
2. **Canonical quotient presentation `(ZMod 4)[X] / (Φ) ≃+* W₂(F)`**: `galoisRingQuotientEquiv` constructs the canonical ring isomorphism `(Polynomial (ZMod 4) ⧸ Ideal.span {Φ}) ≃+* TruncatedWittVector 2 2 F` for any monic `Φ : (ZMod 4)[X]` whose mod-`2` reduction is irreducible with a root generating `F`.

**Main declarations**

- `TruncatedWittVector.coeff_zero_add_two`, `TruncatedWittVector.coeff_one_add_two`, `TruncatedWittVector.coeff_zero_mul_two`, `TruncatedWittVector.coeff_one_mul_two`, `TruncatedWittVector.four_eq_zero_two`: explicit length-`2` characteristic-`2` Witt arithmetic.
- `TruncatedWittVector.teichmullerTwo`, `TruncatedWittVector.teichmullerSet`, `TruncatedWittVector.galoisRingTwoMul`, `TruncatedWittVector.two_mul_teichmullerTwo`, `TruncatedWittVector.existsUnique_eq_teichmullerTwo_add_two_mul`, `TruncatedWittVector.lengthTwoEquivProd`, `TruncatedWittVector.card_lengthTwo`: Teichmüller set, canonical `2`-adic decomposition, and cardinality `|W₂(F)| = |F| ^ 2`.
- `TruncatedWittVector.zmodFourRingHom`, `TruncatedWittVector.galoisRingQuotientEquiv`: canonical ring isomorphism `(Polynomial (ZMod 4) ⧸ Ideal.span {Φ}) ≃+* TruncatedWittVector 2 2 F`.

**Literature-linked results**

- *theorem, close match* — Explicit length-two characteristic-two Witt coordinate arithmetic, unique Teichmüller-plus-two-adic decomposition, and Galois ring cardinality `|GR(4, t)| = |F|^2`. (33 declarations; Hammons, Kumar, Calderbank et al. 1994; Chen, Ray-Chaudhuri & Xiang 1996)

**Sources**: [Wan 2003](https://doi.org/10.1142/5350), *Lectures on Finite Fields and Galois Rings*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Hammons, Kumar, Calderbank et al. 1994](https://doi.org/10.1109/18.312154), *The Z4-linearity of Kerdock, Preparata, Goethals, and related codes*; [Ray-Chaudhuri & Xiang 1996](https://doi.org/10.1007/bf00130580), *Constructions of partial difference sets and relative difference sets using Galois rings*; [Chen, Ray-Chaudhuri & Xiang 1996](https://doi.org/10.1006/jcta.1996.0100), *Constructions of Partial Difference Sets and Relative Difference Sets Using Galois Rings II*


### Odd-Characteristic Denniston Partial Difference Sets and Frobenius Stabilizers

`PaperLib.Combinatorics.DifferenceSet.DennistonOdd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceSet/DennistonOdd.lean) · 7 public theorems · 1 definitions · 960 lines

This module completes the formalization of the odd-characteristic (and arbitrary-prime) Denniston partial difference set construction of Davis, Huczynska, Johnson, and Polhill (2023) on `(F × E, +) ≅ C_p^{3m}`, where `E / F` is a quadratic extension of finite fields (`|F| = p ^ m`, `|E| = p ^ (2 * m)`), building on `PaperLib.Combinatorics.DifferenceSet.DennistonOddFibers`:

1. **Horizontal and general difference counts (`a ≠ 0`)**: using the quadratic norm-fiber identities from `DennistonOddFibers`, we compute `addDiffCount` on `oddDennistonFinset p F E` for shifts `(a, 0)` (`a ≠ 0`) and `(a, b)` (`a ≠ 0`, `b ≠ 0`).
2. **Type II regular partial difference set theorems**: `oddDennistonFinset p F E` is proved to be a Type II regular partial difference set in `(F × E, +)` with parameters `(|F| ^ 3, (|F| - 1) * ((p - 1) * (|F| + 1) + 1), |F| - p + (p * |F| - |F| + p) * (p - 2), (p * |F| - |F| + p) * (p - 1))`, together with the expanded prime-power parameter form when `|F| = p ^ m`, `|E| = p ^ (2 * m)`.
3. **Simultaneous Frobenius stabilizer automorphisms**: for every `k : ℕ`, the simultaneous `p ^ k`-power Frobenius automorphism `oddDennistonFrobeniusAddAut p F E k : (x, y) ↦ (x ^ p ^ k, y ^ p ^ k)` fixes `oddDennistonFinset p F E` setwise (`map_oddDennistonFrobeniusAddAut_oddDennistonFinset`). When `|F| = p ^ (p * t)` and `|E| = p ^ (2 * (p * t))`, the specialization `k = 2 * t` has order dividing `p` (`oddDennistonFrobeniusAddAut_nsmul_prime_eq_zero`).

**Main declarations**

- `Finset.isPartialDifferenceSet_oddDennistonFinset`, `Finset.isRegularPDS_oddDennistonFinset`, `Finset.isTypeIIPDS_oddDennistonFinset`, `Finset.isTypeIIPDS_oddDennistonFinset_pow`: Type II regular PDS theorems for `oddDennistonFinset p F E`.
- `Finset.oddDennistonFrobeniusAddAut`, `Finset.map_oddDennistonFrobeniusAddAut_oddDennistonFinset`, `Finset.oddDennistonFrobeniusAddAut_nsmul_prime_eq_zero`: simultaneous Frobenius stabilizer automorphisms and order-`p` specialization for `m = p * t`.

**Literature-linked results**

- *theorem, close match* — Horizontal and general difference multiplicities, Type II regular partial difference set parameters on `(F × E, +)`, and Frobenius stabilizer order properties. (7 declarations; Denniston 1969; Calderbank & Kantor 1986; Brouwer, Wilson & Xiang 1999; Ma 1994)

**Sources**: [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Calderbank & Kantor 1986](https://doi.org/10.1112/blms/18.2.97), *The Geometry of Two-Weight Codes*; [Brouwer, Wilson & Xiang 1999](https://doi.org/10.1023/a:1018620002339), *Cyclotomy and Strongly Regular Graphs*; [Ma 1994](https://doi.org/10.1007/bf01388454), *A survey of partial difference sets*; [Denniston 1969](https://doi.org/10.1016/s0021-9800(69)80095-5), *Some maximal arcs in finite projective planes*


### Quadratic Norm Fibers and Cyclotomic Presentation for Odd-Characteristic Denniston Sets

`PaperLib.Combinatorics.DifferenceSet.DennistonOddFibers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceSet/DennistonOddFibers.lean) · 33 public theorems · 3 definitions · 912 lines

This module establishes the quadratic norm-fiber identities, prime-subfield cyclotomic-coset characterization, cardinality, and vertical `(0, b)` difference counts for the odd-characteristic (and arbitrary-prime-characteristic) Denniston partial difference set construction of Davis, Huczynska, Johnson, and Polhill (2023) on `(F × E, +) ≅ C_p^{3m}`, where `E / F` is a quadratic extension of finite fields (`|F| = p ^ m`, `|E| = p ^ (2 * m)`):

1. **Quadratic norm and norm-difference fiber counts**: for a degree-`2` extension `E / F` of finite fields (`Fintype.card E = Fintype.card F ^ 2`), the canonical field norm `Algebra.norm F : E →* F` satisfies `algebraMap F E (Algebra.norm F y) = y ^ (Fintype.card F + 1)`, has uniform nonzero fiber cardinality `Fintype.card F + 1` (reusing `FiniteField.natCard_norm_fiber_of_ne_zero` from `PaperLib.FieldTheory.Finite.SubfieldLattice`), and satisfies the completing-the-norm identity `u * Algebra.norm F (y + b) - v * Algebra.norm F y = (u - v) * Algebra.norm F (y + (u / (u - v)) • b) - (u * v / (u - v)) * Algebra.norm F b`.
2. **Odd-characteristic Denniston finset and cyclotomic-coset equivalence**: the norm-fiber cone `oddDennistonFinset p F E = {(x, y) : F × E | x ≠ 0 ∧ x⁻¹ * Algebra.norm F y ∈ 𝔽_p}` is identified with the cyclotomic coset union `⋃_{i = 0}^{e - 1} (ω^i ⟨ω^e⟩) × (α^i ⟨α^e⟩ ∪ {0})` whenever `α` generates `Eˣ` and `ω = Algebra.norm F α` (`mem_oddDennistonFinset_iff_cyclotomic`), with `e = (|F| - 1) / (p - 1)`.
3. **Cardinality and vertical difference counts**: `card_oddDennistonFinset` proves `#(oddDennistonFinset p F E) = (|F| - 1) * ((p - 1) * (|F| + 1) + 1)`, and `card_oddDennistonFinset_diff_a0` computes `addDiffCount` at `(0, b)` for `b ≠ 0`.

**Main declarations**

- `Finset.memPrimeSubfield`, `Finset.memPrimeSubfield_iff`, `Finset.memPrimeSubfield_iff_pow_eq`: prime-subfield membership predicate `x ∈ 𝔽_p ⊆ F`.
- `Finset.oddDennistonFinset`, `Finset.mem_oddDennistonFinset_iff`, `Finset.zero_notMem_oddDennistonFinset`, `Finset.isNegClosed_oddDennistonFinset`: norm-fiber cone in `F × E` and symmetry properties.
- `Finset.mem_oddDennistonFinset_iff_cyclotomic`, `Finset.card_oddDennistonFinset`: cyclotomic-coset product characterization and exact cardinality.

**Literature-linked results**

- *theorem, close match* — Quadratic extension norm-fiber counts, completing-the-norm identity, cyclotomic coset presentation, and vertical shift difference multiplicities. (33 declarations; Calderbank & Kantor 1986; Brouwer, Wilson & Xiang 1999; Ma 1994)

**Sources**: [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Calderbank & Kantor 1986](https://doi.org/10.1112/blms/18.2.97), *The Geometry of Two-Weight Codes*; [Brouwer, Wilson & Xiang 1999](https://doi.org/10.1023/a:1018620002339), *Cyclotomy and Strongly Regular Graphs*; [Ma 1994](https://doi.org/10.1007/bf01388454), *A survey of partial difference sets*


### Dillon's Dihedral Trick and Its Partial Converse

`PaperLib.Combinatorics.DifferenceSet.DillonDihedral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceSet/DillonDihedral.lean) · 76 public theorems · 23 definitions · 1,392 lines

This module develops coset-decomposition formulas for difference multiplicities in index-$2$ group extensions, the abelian fourth-energy identity equating difference-count and product-count $L^2$-norms, **Dillon's Dihedral Trick** transferring arbitrary difference sets from a generalized dihedral group $\mathrm{Dih}(H)$ to any abelian group containing $H$ with index $2$, the **partial converse to Dillon's Dihedral Trick** for inverse-closed difference sets and regular partial difference sets, and concrete order-$16$ Menon $(16, 6, 2)$-difference set witnesses showing sharpness of the hypotheses.

**Main declarations**

- `PaperLib.Finset.mulProdCount`, `PaperLib.Finset.addSumCount`, `PaperLib.Finset.sum_sq_mulProdCount_eq_mulEnergy`, `PaperLib.Finset.sum_sq_mulDiffCount_eq_mulEnergy`, `PaperLib.Finset.sum_sq_mulDiffCount_eq_sum_sq_mulProdCount`, `PaperLib.Finset.forall_mulDiffCount_eq_iff_forall_mulProdCount_eq`: product multiplicities and the abelian fourth-energy identity.
- `PaperLib.Combinatorics.DifferenceSet.extCosetUnion`, `PaperLib.Combinatorics.DifferenceSet.mulDiffCount_extCosetUnion_apply`, `PaperLib.Combinatorics.DifferenceSet.mulDiffCount_extCosetUnion_apply_mul_of_conj`, `PaperLib.Combinatorics.DifferenceSet.mulDiffCount_extCosetUnion_apply_mul`, `PaperLib.GeneralizedDihedral.cosetUnion`, `PaperLib.GeneralizedDihedral.rotPart`, `PaperLib.GeneralizedDihedral.reflPart`, `PaperLib.GeneralizedDihedral.mulDiffCount_cosetUnion_rot`, `PaperLib.GeneralizedDihedral.mulDiffCount_cosetUnion_refl`: coset decompositions.
- `PaperLib.GeneralizedDihedral.dillonTransferredSet`, `PaperLib.GeneralizedDihedral.dillon_dihedral_trick`, `PaperLib.GeneralizedDihedral.isMulDifferenceSet_dillonTransferredSet`, `PaperLib.GeneralizedDihedral.exists_isMulDifferenceSet_of_range_index_eq_two`, `PaperLib.GeneralizedDihedral.exists_isMulDifferenceSet_of_index_two`: Dillon's Dihedral Trick.
- `PaperLib.GeneralizedDihedral.dillonConverseSet`, `PaperLib.GeneralizedDihedral.isMulDifferenceSet_dillonConverseSet_iff`, `PaperLib.GeneralizedDihedral.isMulPartialDifferenceSet_dillonConverseSet_iff`, `PaperLib.GeneralizedDihedral.isRegularMulPDS_dillonConverseSet_iff`, `PaperLib.GeneralizedDihedral.isTypeIIMulPDS_dillonConverseSet_iff`, `PaperLib.GeneralizedDihedral.exists_isRegularMulPDS_generalizedDihedral_of_index_two`, `exists_isInvClosed_isMulDifferenceSet_generalizedDihedral_of_index_two` (in `PaperLib.GeneralizedDihedral`), `PaperLib.GeneralizedDihedral.exists_isMulDifferenceSet_of_isInvClosed_of_index_two`, `PaperLib.GeneralizedDihedral.exists_isMulDifferenceSet_generalizedDihedral_iff_of_sq_eq_one`: partial converse, abelian index-$2$ transfer, and exponent-$2$ equivalence.
- `PaperLib.GeneralizedDihedral.DillonExample16.menonBaseDS`, `PaperLib.GeneralizedDihedral.DillonExample16.menonDihedralDS`, `PaperLib.GeneralizedDihedral.DillonExample16.menonTargetDS`, `PaperLib.GeneralizedDihedral.not_exists_isMulDifferenceSet_generalizedDihedral_zmod_eight`, `PaperLib.GeneralizedDihedral.not_exists_isMulDifferenceSet_dihedralGroup_eight`: order-$16$ Menon witnesses and dihedral non-existence obstruction.

**Literature-linked results**

- *theorem, close match* — Abelian fourth-energy identity between difference and product multiplicities, Dillon's dihedral trick for index-two extensions, partial converse for inverse-closed difference sets and regular PDSs, and order-16 sharpness witnesses. (76 declarations; Turyn 1965; Smith 1995; Arasu, Davis, Jedwab & Sehgal 1993; Davis & Jedwab 1997)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Lander 1983](https://doi.org/10.1017/cbo9780511662164), *Symmetric Designs*; [Turyn 1965](https://doi.org/10.2140/pjm.1965.15.319), *Character sums and difference sets*; [Smith 1995](https://doi.org/10.1016/0097-3165(95)90084-5), *Non-abelian Hadamard difference sets*; [Arasu, Davis, Jedwab & Sehgal 1993](https://doi.org/10.1016/0097-3165(93)90101-d), *New constructions of Menon difference sets*; [Davis & Jedwab 1997](https://doi.org/10.1006/jcta.1997.2796), *A Unifying Construction for Difference Sets*


### Divisible Difference Sets

`PaperLib.Combinatorics.DifferenceSet.Divisible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceSet/Divisible.lean) · 25 public theorems · 1 definitions · 481 lines

This module establishes the foundational definitions, `@[to_additive]` multiplicative–additive bridges, counting identity, relations to relative and ordinary difference sets, translate and isomorphism invariance, and non-vacuity benchmarks for **divisible difference sets** (DDSs) in finite groups.

**Main declarations**

- `Finset.IsMulDivisibleDifferenceSet`, `Finset.IsDivisibleDifferenceSet`, `Finset.isMulDivisibleDifferenceSet_def`, `Finset.isDivisibleDifferenceSet_def`, `Finset.isMulDivisibleDifferenceSet_iff`, `Finset.isDivisibleDifferenceSet_iff`.
- Projections: `.normal`, `.card_group`, `.card_subgroup`, `.card`, `.pos_left`, `.pos_right`, `.mulDiffCount_eq_of_mem` / `.addDiffCount_eq_of_mem`, `.mulDiffCount_eq_of_notMem` / `.addDiffCount_eq_of_notMem`.
- Counting identity: `Finset.IsMulDivisibleDifferenceSet.counting_eq`, `Finset.IsDivisibleDifferenceSet.counting_eq`.
- Special cases and equivalences: `Finset.isMulDivisibleDifferenceSet_zero_iff_isMulRelativeDifferenceSet`, `Finset.isDivisibleDifferenceSet_zero_iff_isRelativeDifferenceSet`, `Finset.isMulDivisibleDifferenceSet_same_iff_isMulDifferenceSet`, `Finset.isDivisibleDifferenceSet_same_iff_isDifferenceSet`, `Finset.isMulDivisibleDifferenceSet_bot_iff_isMulDifferenceSet`, `Finset.isDivisibleDifferenceSet_bot_iff_isDifferenceSet`.
- Translate invariance and group-isomorphism bridges: `Finset.IsMulDivisibleDifferenceSet.image_mul_right`, `Finset.IsDivisibleDifferenceSet.image_add_right`, `MulEquiv.isMulDivisibleDifferenceSet_map_iff`, `AddEquiv.isDivisibleDifferenceSet_map_iff`, `Finset.isMulDivisibleDifferenceSet_map_ofAdd_iff`, `Finset.isDivisibleDifferenceSet_map_ofMul_iff`.
- Non-vacuity benchmarks: `Finset.isDivisibleDifferenceSet_zmod_four`, `Finset.isMulDivisibleDifferenceSet_zmod_four`, `Finset.isDivisibleDifferenceSet_singular_zmod_four`, `Finset.isMulDivisibleDifferenceSet_singular_zmod_four`, `Finset.not_isDivisibleDifferenceSet_zmod_four`.

**Literature-linked results**

- *theorem, close match* — Counting identities, specializations to classical and relative difference sets, subgroup quotient collapse, complementation, and group-isomorphism invariance. (25 declarations; Jungnickel 1982; Bose & Connor 1952; Leung & Ma 1990)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Ionin & Shrikhande 2006](https://doi.org/10.1017/cbo9780511542992), *Combinatorics of Symmetric Designs*; [Jungnickel 1982](https://doi.org/10.4153/cjm-1982-018-x), *On Automorphism Groups of Divisible Designs*; [Bose & Connor 1952](https://doi.org/10.1214/aoms/1177729382), *Combinatorial Properties of Group Divisible Incomplete Block Designs*; [Leung & Ma 1990](https://doi.org/10.1112/blms/22.6.533), *Constructions of Partial Difference Sets and Relative Difference Sets on p-Groups*


### Hyperplane Families and Canonical Dual Projective Realization

`PaperLib.Combinatorics.DifferenceSet.HyperplaneConstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceSet/HyperplaneConstruction.lean) · 24 public theorems · 3 definitions · 629 lines

This module develops finite projective hyperplane families `IsHyperplaneFamily` over finite fields together with their canonical realization via dual projective rays:

1. **Dual projective realization (`hyperplaneOfDualRay`)**:
- `hyperplaneOfDualRay : Projectivization F (Module.Dual F V) → Submodule F V`, sending each dual projective point `[f]` to `LinearMap.ker f`.
- Injectivity (`hyperplaneOfDualRay_injective`), surjectivity onto `s`-dimensional subspaces (`exists_hyperplaneOfDualRay_eq`), and `isHyperplaneFamily_hyperplaneOfDualRay`.
2. **Hyperplane family predicate and counting API (`IsHyperplaneFamily`)**:
- `IsHyperplaneFamily q s H` for an indexed family `H : ι → Submodule F V` of `s`-dimensional subspaces of an `(s + 1)`-dimensional `F`-vector space over a finite field `F` of order `q`, together with `_def`/`_iff` lemmas and field/dimension/cardinality extractors (`card_space`, `card_hyperplane`, `card_index`, `sup_eq_top_of_ne`, `finrank_inf_eq`, `card_inf_eq`).
- Canonical bijection `equivDualProjectivization : ι ≃ Projectivization F (Module.Dual F V)`, completeness (`exists_eq_hyperplane`), and exact incidence counts through nonzero vectors (`card_filter_mem`).

**Main declarations**

- `IsHyperplaneFamily`, `isHyperplaneFamily_def`, `isHyperplaneFamily_iff`.
- `hyperplaneOfDualRay`, `hyperplaneOfDualRay_def`, `hyperplaneOfDualRay_mk`, `mem_hyperplaneOfDualRay_mk_iff`, `hyperplaneOfDualRay_injective`, `exists_hyperplaneOfDualRay_eq`, `isHyperplaneFamily_hyperplaneOfDualRay`.
- `IsHyperplaneFamily.card_space`, `IsHyperplaneFamily.card_hyperplane`, `IsHyperplaneFamily.card_index`, `IsHyperplaneFamily.sup_eq_top_of_ne`, `IsHyperplaneFamily.finrank_inf_eq`, `IsHyperplaneFamily.card_inf_eq`, `IsHyperplaneFamily.bijective_dualRayOfHyperplane`, `IsHyperplaneFamily.equivDualProjectivization`, `IsHyperplaneFamily.hyperplaneOfDualRay_equivDualProjectivization`, `IsHyperplaneFamily.exists_eq_hyperplane`, `IsHyperplaneFamily.card_filter_mem`.

**Literature-linked results**

- *theorem, close match* — Injectivity and surjectivity of dual-ray hyperplane realization, pairwise codimension-two intersection counts, and point-hyperplane incidence multiplicities. (24 declarations; Singer 1938; Gordon, Mills & Welch 1962; Calderbank & Kantor 1986)

**Sources**: [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Singer 1938](https://doi.org/10.1090/s0002-9947-1938-1501951-4), *A theorem in finite projective geometry and some applications to number theory*; [Gordon, Mills & Welch 1962](https://doi.org/10.4153/cjm-1962-052-2), *Some New Difference Sets*; [Calderbank & Kantor 1986](https://doi.org/10.1112/blms/18.2.97), *The Geometry of Two-Weight Codes*


### Singer Multiplicative Hyperplane Difference Sets

`PaperLib.Combinatorics.DifferenceSet.HyperplaneDifferenceSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceSet/HyperplaneDifferenceSet.lean) · 10 public theorems · 1 definitions · 391 lines

This module constructs Singer's classical multiplicative hyperplane difference sets in the unit group `Eˣ` of a finite field extension `E / F` via the kernel of a nonzero `F`-linear functional `T : E →ₗ[F] F`:

1. **Hyperplane unit subset (`Finset.hyperplaneMulDiffSet`)**:
- `Finset.hyperplaneMulDiffSet F E T`, the finset of units `x : Eˣ` satisfying `T (x : E) = 0`, together with its definitional unfolding `Finset.hyperplaneMulDiffSet_def` and membership lemma `Finset.mem_hyperplaneMulDiffSet_iff`.
2. **Cardinality and off-identity difference multiplicities**:
- `Finset.card_hyperplaneMulDiffSet`: for `[E : F] = n` with `1 ≤ n` and `T ≠ 0`, `#(hyperplaneMulDiffSet F E T) = Fintype.card F ^ (n - 1) - 1`.
- `Finset.mulDiffCount_hyperplaneMulDiffSet`: for `[E : F] = n` with `2 ≤ n`, `T ≠ 0`, and any unit `y : Eˣ` outside the image of `F`, `mulDiffCount (hyperplaneMulDiffSet F E T) (hyperplaneMulDiffSet F E T) y =` `Fintype.card F ^ (n - 2) - 1`.
- `Finset.mulDiffCount_hyperplaneMulDiffSet_of_card_eq_two`: specialization over a field `F` of cardinality `2` for every `y ≠ 1`.
3. **Multiplicative `(2 ^ n - 1, 2 ^ (n - 1) - 1, 2 ^ (n - 2) - 1)`-difference sets**:
- `Finset.isMulDifferenceSet_hyperplaneMulDiffSet`: when `Fintype.card F = 2`, `[E : F] = n` with `3 ≤ n`, and `T ≠ 0`, `hyperplaneMulDiffSet F E T` is a multiplicative `(2 ^ n - 1, 2 ^ (n - 1) - 1, 2 ^ (n - 2) - 1)`-difference set in `Eˣ`.
- `Finset.exists_singerMulDifferenceSet_two_pow` and `Finset.exists_singerMulDifferenceSet_galoisField_two`: existence of a multiplicative `(2 ^ n - 1, 2 ^ (n - 1) - 1, 2 ^ (n - 2) - 1)`-difference set in `Eˣ` for every finite field `E` of order `2 ^ n` with `3 ≤ n` (in particular `GaloisField 2 n`).
- `Finset.exists_singerMulDifferenceSet_of_card_eight` and `Finset.natCard_galoisField_two_three`: concrete `(7, 3, 1)`-difference set witness for fields of cardinality `8` such as `GaloisField 2 3`.

**Main declarations**

- `Finset.hyperplaneMulDiffSet`, `Finset.hyperplaneMulDiffSet_def`, `Finset.mem_hyperplaneMulDiffSet_iff`.
- `Finset.card_hyperplaneMulDiffSet`, `Finset.mulDiffCount_hyperplaneMulDiffSet`, `Finset.mulDiffCount_hyperplaneMulDiffSet_of_card_eq_two`.
- `Finset.isMulDifferenceSet_hyperplaneMulDiffSet`, `Finset.exists_singerMulDifferenceSet_two_pow`, `Finset.exists_singerMulDifferenceSet_galoisField_two`.
- `Finset.exists_singerMulDifferenceSet_of_card_eight`, `Finset.natCard_galoisField_two_three`.

**Literature-linked results**

- *theorem, close match* — Hyperplane unit cardinality, off-subfield difference multiplicities, and Singer `(2^n - 1, 2^(n - 1) - 1, 2^(n - 2) - 1)` multiplicative difference sets. (10 declarations; Singer 1938; Gordon, Mills & Welch 1962; Xia, Zhou & Giannakis 2005)

**Sources**: [Baumert 1971](https://doi.org/10.1007/bfb0061260), *Cyclic Difference Sets*; [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Singer 1938](https://doi.org/10.1090/s0002-9947-1938-1501951-4), *A theorem in finite projective geometry and some applications to number theory*; [Gordon, Mills & Welch 1962](https://doi.org/10.4153/cjm-1962-052-2), *Some New Difference Sets*; [Xia, Zhou & Giannakis 2005](https://doi.org/10.1109/tit.2005.846411), *Achieving the Welch Bound With Difference Sets*


### Planar Conic-Sum Construction and the Koukouvinos D-Optimal Difference-Family Series

`PaperLib.Combinatorics.DifferenceSet.KoukouvinosSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceSet/KoukouvinosSeries.lean) · 29 public theorems · 5 definitions · 742 lines

This module develops the general planar-difference-set / conic-sum construction of D-optimal two-block supplementary difference families with parameters `(1 + q + q ^ 2; q * (q + 1) / 2, q * (q - 1) / 2; q * (q - 1) / 2)` (Spence 1975; Xia and Liu 1991; Koukouvinos, Kounias, and Seberry 1991) over an arbitrary finite additive commutative group `G`, specializes to cyclic groups `ZMod (1 + q + q ^ 2)` via Singer planar difference sets for prime powers `q` (as well as the degenerate orders `q ≤ 1`), connects the resulting families to normalized D-optimal parameter sets and `{±1}` Cayley Gram matrices, and establishes concrete witnesses together with unconditional non-existence of abelian `(43, 7, 1)`-difference sets at the first non-prime-power order `q = 6`.

**Main declarations**

- `Finset.planarDistinctSums`, `Finset.planarDoubles`, `Finset.planarNonSums`: distinct pairwise sums, doubled elements, and non-sums of a subset `D ⊆ G`, with membership, union, disjointness, and `AddEquiv` transport lemmas.
- `Finset.IsDifferenceSet.eq_or_swap_of_add_eq`, `Finset.IsDifferenceSet.disjoint_planarDistinctSums_planarDoubles`, `Finset.IsDifferenceSet.isDifferenceSet_planarDoubles`, `Finset.IsDifferenceSet.card_planarDoubles`, `Finset.IsDifferenceSet.card_planarDistinctSums`, `Finset.IsDifferenceSet.card_planarNonSums`.
- `Finset.IsDifferenceSet.isTwoBlockDifferenceFamily_planarDistinctSums`, `Finset.isNormalizedDOptimalDFParamSet_koukouvinos`, `Finset.IsDifferenceSet.cayleyPmOneMatrix_gram_planarDistinctSums`.
- `Finset.exists_isDifferenceSet_zmod_one_add_sq`, `Finset.exists_isTwoBlockDifferenceFamily_koukouvinos_of_or_le_one`, `Finset.exists_isTwoBlockDifferenceFamily_koukouvinos`, `Finset.dOptimalDifferenceFamilyConjectureAt_koukouvinos`.
- `Finset.isTwoBlockDifferenceFamily_zmod_seven_koukouvinos`, `Finset.isTwoBlockDifferenceFamily_zmod_thirteen_koukouvinos`, `Finset.not_isDifferenceSet_fortyThree_seven_one`.

**Literature-linked results**

- *theorem, close match* — Planar difference set sum partition, D-optimal two-block supplementary difference family construction, cyclic prime-power series via Singer sets, and nonexistence at `q = 6` (`v = 43`). (29 declarations; Spence 1975; Xia & Liu 1991; Wallis 1972; Singer 1938)

**Sources**: [de Launey & Flannery 2011](https://doi.org/10.1090/surv/175), *Algebraic Design Theory*; [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Spence 1975](https://doi.org/10.4153/cjm-1975-066-9), *Skew-Hadamard Matrices of the Goethals-Seidel Type*; [Xia & Liu 1991](https://doi.org/10.1016/0097-3165(91)90065-o), *An infinite class of supplementary difference sets and Williamson matrices*; [Wallis 1972](https://doi.org/10.1007/bf01844498), *On supplementary difference sets*; [Singer 1938](https://doi.org/10.1090/s0002-9947-1938-1501951-4), *A theorem in finite projective geometry and some applications to number theory*


### Ma's Prime-Divisor Lemma for Regular Partial Difference Sets

`PaperLib.Combinatorics.DifferenceSet.MaPrimeDivisors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceSet/MaPrimeDivisors.lean) · 17 public theorems · 1 definitions · 1,472 lines

This module proves Ma's (1984) Prime-Divisor Lemma for regular partial difference sets (PDSs) in finite abelian groups, together with its divisibility and positivity companions, additive counterparts, and `ZMod 6` sharpness witnesses showing necessity of all three non-degeneracy hypotheses `0 < m`, `m < k`, and `k < v - 1`.

**Main declarations**

- `Finset.pdsDiscriminant_pos`: strict positivity `0 < pdsDiscriminant k l m` whenever `m < k`.
- `Finset.IsTypeIIMulPDS.sqrt_discriminant_dvd_card`, `Finset.IsTypeIIPDS.sqrt_discriminant_dvd_card`, `Finset.IsRegularMulPDS.pdsDiscriminant_dvd_sq_card`, `Finset.IsRegularPDS.pdsDiscriminant_dvd_sq_card`: integer divisibility `d ∣ v` and `(pdsDiscriminant k l m : ℤ) ∣ (v : ℤ) ^ 2` for `m < k < v - 1`.
- `Finset.IsRegularMulPDS.prime_dvd_tfae`, `Finset.IsRegularMulPDS.prime_dvd_pdsDiscriminant_iff`, `Finset.IsRegularMulPDS.prime_dvd_sq_card_div_pdsDiscriminant_iff`, `Finset.IsRegularPDS.prime_dvd_tfae`, `Finset.IsRegularPDS.prime_dvd_pdsDiscriminant_iff`, `Finset.IsRegularPDS.prime_dvd_sq_card_div_pdsDiscriminant_iff`: Ma's Prime-Divisor Lemma in multiplicative and additive finite abelian groups.
- `Finset.isRegularPDS_two_four_zmod_six`, `Finset.isRegularPDS_one_three_five_zmod_six`, `Finset.isRegularPDS_erase_zero_zmod_six`, `Finset.not_forall_prime_dvd_pdsDiscriminant_of_m_eq_zero`, `Finset.not_forall_prime_dvd_pdsDiscriminant_of_m_eq_k`, `Finset.not_forall_prime_dvd_pdsDiscriminant_of_k_eq_sub_one`: `ZMod 6` sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Ma's discriminant divisibility `Δ ∣ v^2` and prime-divisor equivalence `p ∣ v ↔ p ∣ Δ ↔ p ∣ v^2 / Δ` for nondegenerate abelian regular partial difference sets, with `ZMod 6` sharpness witnesses. (17 declarations; Ma 1984; Ma 1994)

**Sources**: [Pott 1995](https://doi.org/10.1007/bfb0094449), *Finite Geometry and Character Theory*; [Lander 1983](https://doi.org/10.1017/cbo9780511662164), *Symmetric Designs*; [Ma 1984](https://doi.org/10.1016/0012-365x(84)90105-5), *Partial difference sets*; [Ma 1994](https://doi.org/10.1007/bf01388454), *A survey of partial difference sets*


### Ma's Multiplier Theorem for Partial Difference Sets

`PaperLib.Combinatorics.DifferenceSet.Multiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceSet/Multiplier.lean) · 32 public theorems · 4 definitions · 904 lines

This module develops cyclotomic character sums for finite abelian groups and proves Ma's Multiplier Theorem for regular partial difference sets (PDSs), together with its unconditional discriminant dichotomy, square-order specialization, power-automorphism invariance, additive counterparts, and the Paley `(5, 2, 0, 1)`-PDS sharpness counterexample. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.MulEquiv.powMulEquiv`, `PaperLib.MulEquiv.zpowMulEquiv`: coprime power automorphisms of `G`.
- `PaperLib.Finset.mulCharSum`, `PaperLib.Finset.IsRegularMulPDS.charSum_sq_eq`, `PaperLib.Finset.IsRegularMulPDS.two_mul_charSum_sub_sq_eq`: character sums and quadratic equation.
- `PaperLib.Finset.IsTypeIIMulPDS.exists_int_charSum_eq`, `PaperLib.Finset.IsTypeIIMulPDS.charSum_mem_rat`: integrality and rationality of Type II character sums.
- `PaperLib.Finset.IsRegularMulPDS.charSum_mem_rat_or_pdsDiscriminant_eq`, `PaperLib.Finset.IsRegularMulPDS.isTypeIIMulPDS_of_pdsDiscriminant_ne`, `PaperLib.Finset.IsRegularMulPDS.isTypeIIMulPDS_of_isSquare_card`: Ma's discriminant dichotomy.
- `PaperLib.Finset.IsTypeIIMulPDS.image_pow_eq_self`, `PaperLib.Finset.IsTypeIIMulPDS.image_zpow_eq_self`, `PaperLib.Finset.IsRegularMulPDS.image_pow_eq_self_of_pdsDiscriminant_ne`, `PaperLib.Finset.IsRegularMulPDS.image_zpow_eq_self_of_pdsDiscriminant_ne`, `PaperLib.Finset.IsRegularMulPDS.image_pow_eq_self_of_isSquare_card`, `PaperLib.Finset.IsRegularMulPDS.image_zpow_eq_self_of_isSquare_card`, `PaperLib.Finset.IsTypeIIMulPDS.map_powMulEquiv_eq_self`, `PaperLib.Finset.IsRegularMulPDS.map_powMulEquiv_eq_self_of_pdsDiscriminant_ne`, `PaperLib.Finset.IsRegularMulPDS.map_powMulEquiv_eq_self_of_isSquare_card`: Ma's Multiplier Theorem and square-order / power-automorphism variants (plus additive counterparts).
- `PaperLib.Finset.image_nsmul_three_zmod_four_eq_self`, `PaperLib.Finset.image_nsmul_two_paleyFive_ne`, `PaperLib.Finset.not_forall_image_zpow_eq_self_of_isRegularMulPDS`: Type II & Paley `C_5` witnesses.

**Literature-linked results**

- *theorem, exact match* — Ma's discriminant dichotomy (`Δ = v` or Type II square discriminant) and power-multiplier invariance theorem for regular partial difference sets, with Paley-5 sharpness. (32 declarations; Ma 1984; Ma 1994; Hall 1947)

**Sources**: [Pott 1995](https://doi.org/10.1007/bfb0094449), *Finite Geometry and Character Theory*; [Baumert 1971](https://doi.org/10.1007/bfb0061260), *Cyclic Difference Sets*; [Ma 1984](https://doi.org/10.1016/0012-365x(84)90105-5), *Partial difference sets*; [Hall 1947](https://doi.org/10.1215/s0012-7094-47-01482-8), *Cyclic projective planes*; [Turyn 1965](https://doi.org/10.2140/pjm.1965.15.319), *Character sums and difference sets*; [Ma 1994](https://doi.org/10.1007/bf01388454), *A survey of partial difference sets*


### Multiset External Difference Families and Abelian Pairwise Collapse

`PaperLib.Combinatorics.DifferenceSet.MultisetExternal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceSet/MultisetExternal.lean) · 59 public theorems · 6 definitions · 1,225 lines

Flags: 1 formalization caveat

This module extends the canonical external difference hierarchy from `Finset` to `Multiset`, formalizing multiset generalized strong and pairwise strong external difference families in both non-disjoint and classical regimes (`Multiset.IsMulNonDisjointMGSEDF`, `Multiset.IsMulNonDisjointMGPSEDF`, `Multiset.IsMulClassicalMGSEDF`, `Multiset.IsMulClassicalMGPSEDF`, together with their `@[to_additive]` additive counterparts).

**Main declarations**

- **Multiset difference multiplicities**: `Multiset.mulDiffCount`, `Multiset.addDiffCount`, linearity in sums and scalar multiples (`mulDiffCount_add_left`, `mulDiffCount_nsmul_left`, `mulDiffCount_sum_left`), translation invariance, group isomorphism transport, total count `Multiset.sum_mulDiffCount`, and `Finset.mulDiffCount_eq_multiset_mulDiffCount`.
- **Multiset EDF predicates and $\lambda$-matrix**: `Multiset.IsMulNonDisjointMGSEDF`, `Multiset.IsNonDisjointMGSEDF`, `Multiset.IsMulNonDisjointMGPSEDF`, `Multiset.IsNonDisjointMGPSEDF`, `Multiset.IsMulClassicalMGSEDF`, `Multiset.IsClassicalMGSEDF`, `Multiset.IsMulClassicalMGPSEDF`, `Multiset.IsClassicalMGPSEDF`, `Multiset.mgpsedfLambdaMatrix`.
- **Hierarchy, lifting, and block-union characterizations**:
- `Finset.IsMulNonDisjointGSEDF.isMulNonDisjointMGSEDF`, `Finset.IsMulNonDisjointGPSEDF.isMulNonDisjointMGPSEDF`, `Finset.IsMulGeneralizedStrongEDF.isMulClassicalMGSEDF`, `Finset.IsMulGeneralizedPairwiseStrongEDF.isMulClassicalMGPSEDF`.
- `Finset.isMulNonDisjointGSEDF_iff_biUnion_mgpsedf` and `Finset.isMulGeneralizedStrongEDF_iff_biUnion_gsedf`: reduction of GSEDFs to 2-block MGPSEDFs and 2-block classical GSEDFs against the complement union.
- **Abelian pairwise collapse via characters**:
- `Multiset.IsNonDisjointMGSEDF.isNonDisjointMGPSEDF_of_addCommGroup`, `Multiset.IsMulNonDisjointMGSEDF.isMulNonDisjointMGPSEDF_of_commGroup`, `Finset.IsNonDisjointGSEDF.isNonDisjointGPSEDF_of_addCommGroup`, `Finset.IsMulNonDisjointGSEDF.isMulNonDisjointGPSEDF_of_commGroup`: in any finite abelian group, every non-disjoint MGSEDF (resp. GSEDF) is automatically a non-disjoint MGPSEDF (resp. GPSEDF).
- **Concrete `[Nontrivial]` witnesses**: positive and negative witnesses on `ZMod 4` and `ZMod 5`.

**Literature-linked results**

- *theorem, close match* — Finset-to-multiset lifting hierarchy, complement-union characterizations, and character-theoretic collapse of abelian non-disjoint MGSEDFs to pairwise MGPSEDFs. (59 declarations; Paterson & Stinson 2016; Jedwab & Li 2018; Wen, Yang, Fu & Feng 2017)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Paterson & Stinson 2016](https://doi.org/10.1016/j.disc.2016.06.004), *Combinatorial characterizations of algebraic manipulation detection codes involving generalized difference families*; [Jedwab & Li 2018](https://doi.org/10.1007/s10801-018-0812-8), *Construction and nonexistence of strong external difference families*; [Chang & Ding 2006](https://doi.org/10.1007/s10623-006-0005-7), *Constructions of External Difference Families and Disjoint Difference Families*; [Wen, Yang, Fu & Feng 2017](https://doi.org/10.1007/s10623-017-0384-y), *Cyclotomic construction of strong external difference families in finite fields*


### Type II Partial Difference Sets from Nondegenerate Quadrics in All Characteristics

`PaperLib.Combinatorics.DifferenceSet.QuadricPDS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceSet/QuadricPDS.lean) · 20 public theorems · 3 definitions · 1,442 lines

This module formalizes Ma's theorem (Ma 1994, Theorem 2.6) constructing Type II regular partial difference sets from the nonzero isotropic vectors of a nondegenerate quadratic form `Q : V → K` on an even-dimensional vector space (`Module.finrank K V = 2 * m`, `1 ≤ m`) over an arbitrary finite field `K` of order `q := Fintype.card K` (in all characteristics, including characteristic `2`), proved entirely under standard Lean axioms.

**Main declarations**

- `Finset.quadricZeroFinset`, `Finset.quadricZeroFinset_def`, `Finset.mem_quadricZeroFinset_iff`, `Finset.zero_notMem_quadricZeroFinset`, `Finset.isNegClosed_quadricZeroFinset`, `Finset.quadricZeroFinset_eq_empty_of_anisotropic`.
- `Finset.card_quadricZeroFinset_int`, `Finset.addDiffCount_quadricZeroFinset_of_eq_zero`, `Finset.addDiffCount_quadricZeroFinset_of_ne_zero`.
- `Finset.quadricZeroFinset_params_nonneg`, `Finset.pdsDiscriminant_quadricZeroFinset`, `Finset.isPartialDifferenceSet_quadricZeroFinset`, `Finset.isRegularPDS_quadricZeroFinset`, `Finset.isTypeIIPDS_quadricZeroFinset`.
- `Finset.isTypeIIPDS_quadricZeroFinset_of_finiteQuadricSign_eq_one`, `Finset.isTypeIIPDS_quadricZeroFinset_of_finiteQuadricSign_eq_neg_one`, `Finset.isTypeIIPDS_quadricZeroFinset_of_finrank_two_neg_one`.

**Literature-linked results**

- *theorem, exact match* — Unified all-characteristic isotropic point counts, difference multiplicities, and Type II regular partial difference set theorem for nondegenerate even-dimensional quadrics over finite fields. (20 declarations; Ma 1994; Calderbank & Kantor 1986; Bose 1963)

**Sources**: [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Ma 1994](https://doi.org/10.1007/bf01388454), *A survey of partial difference sets*; [Calderbank & Kantor 1986](https://doi.org/10.1112/blms/18.2.97), *The Geometry of Two-Weight Codes*; [Bose 1963](https://doi.org/10.2140/pjm.1963.13.389), *Strongly regular graphs, partial geometries and partially balanced designs*


### Singer Perfect Difference Sets

`PaperLib.Combinatorics.DifferenceSet.Singer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceSet/Singer.lean) · 13 public theorems · 5 definitions · 660 lines

Flags: 1 formalization caveat

This module constructs Singer's `(q^2 + q + 1, q + 1, 1)`-difference sets in `ZMod (q ^ 2 + q + 1)` for every prime power `q = p ^ k` via the multiplicative group of `GaloisField p (3 * k)` acting on the `2`-dimensional `GF(q)`-subspace `H = K + K * g ⊆ GF(q ^ 3)`, together with coprime numerical-multiplier invariance, pairwise distinctness of off-diagonal differences for `λ = 1` difference sets, and non-vacuity and sharpness witnesses in `ZMod 7`, `ZMod 13`, and `ZMod 21`.

**Main declarations**

- `Finset.exists_isDifferenceSet_singer_prime_pow`, `Finset.exists_isDifferenceSet_singer`: existence of Singer `(q ^ 2 + q + 1, q + 1, 1)`-difference sets in `ZMod (q ^ 2 + q + 1)` for every prime power `q`.
- `Finset.singerDifferenceSet`, `Finset.singerDifferenceSet_def`, `Finset.isDifferenceSet_singerDifferenceSet`, `Finset.card_singerDifferenceSet`: chosen Singer difference set `singerDifferenceSet q` and its `(q ^ 2 + q + 1, q + 1, 1)` parameter proofs.
- `Finset.IsDifferenceSet.image_nsmul`, `Finset.isDifferenceSet_singerDifferenceSet_nsmul`, `Finset.card_singerDifferenceSet_nsmul`: invariance of difference sets under coprime scalar multiplication `t • ·`.
- `Finset.IsDifferenceSet.injOn_sub_of_one`: injectivity of `(a, b) ↦ a - b` on `D.offDiag` for any `(v, k, 1)`-difference set.
- `Finset.isDifferenceSet_zero_one_three_zmod_seven`, `Finset.isDifferenceSet_zero_one_four_six_zmod_thirteen`, `Finset.isDifferenceSet_zmod_twentyone`, `Finset.not_isDifferenceSet_image_three_zmod_twentyone`: non-vacuity witnesses for `q = 2, 3, 4` and sharpness of the coprimality hypothesis in `ZMod 21`.

**Literature-linked results**

- *theorem, exact match* — Singer's planar perfect difference set theorem over prime powers, coprime scalar multiplier invariance, off-diagonal difference injectivity, and witnesses in `ZMod 7`, `ZMod 13`, and `ZMod 21`. (13 declarations; Singer 1938; Hall 1947; Xia, Zhou & Giannakis 2005)

**Sources**: [Baumert 1971](https://doi.org/10.1007/bfb0061260), *Cyclic Difference Sets*; [Hughes & Piper 1985](https://doi.org/10.1017/cbo9780511566066), *Design Theory*; [Singer 1938](https://doi.org/10.1090/s0002-9947-1938-1501951-4), *A theorem in finite projective geometry and some applications to number theory*; [Hall 1947](https://doi.org/10.1215/s0012-7094-47-01482-8), *Cyclic projective planes*; [Xia, Zhou & Giannakis 2005](https://doi.org/10.1109/tit.2005.846411), *Achieving the Welch Bound With Difference Sets*


### Higher-Dimensional Singer Difference Sets and Projective Hyperplane Families

`PaperLib.Combinatorics.DifferenceSet.SingerHyperplane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceSet/SingerHyperplane.lean) · 8 public theorems · 2 definitions · 659 lines

Flags: 1 formalization caveat

This module extends the hyperplane-family framework of `PaperLib.Combinatorics.DifferenceSet.HyperplaneConstruction` with triple-hyperplane intersection cardinalities and Singer's higher-dimensional projective construction over finite fields:

1. **Triple hyperplane intersections (`IsHyperplaneFamily.card_inf_inf_eq_or`)**: for any `(q, s)`-hyperplane family `H : ι → Submodule F V` with `2 ≤ s` and distinct indices `i ≠ j`, the intersection `H i ⊓ H j ⊓ H r` with any third hyperplane `H r` has cardinality either `q ^ (s - 1)` (when `H i ⊓ H j ≤ H r`) or `q ^ (s - 2)` (when `¬ (H i ⊓ H j ≤ H r)`).
2. **Higher-dimensional Singer difference sets (`exists_isDifferenceSet_singer_dim_prime_pow`)**: for every prime power `q = p ^ k` (`p` prime, `1 ≤ k`) and every projective dimension `1 ≤ n`, setting `v = (q ^ (n + 1) - 1) / (q - 1)`, `k₀ = (q ^ n - 1) / (q - 1)`, and `l = (q ^ (n - 1) - 1) / (q - 1)`, the multiplicative action of `GF(q ^ (n + 1))ˣ` on a hyperplane `H₀ = ker f` yields a `(v, k₀, l)`-difference set `D : Finset (ZMod v)` together with a cyclic `(q, n)`-hyperplane family `H : ZMod v → Submodule F V` and injective point map `π : ZMod v → V` (`π j ≠ 0`) satisfying `π j ∈ H i ↔ j - i ∈ D`.
3. **Projective `3`-space witness (`isDifferenceSet_pg_three_two`)**: `{0, 1, 2, 7, 9, 12, 13} : Finset (ZMod 15)` is a `(15, 7, 3)`-difference set realizing `PG(3, 2)`.

**Main declarations**

- `Finset.IsHyperplaneFamily.card_inf_inf_eq_or`: cardinality dichotomy `q ^ (s - 1)` vs `q ^ (s - 2)` for triple hyperplane intersections.
- `Finset.exists_isDifferenceSet_singer_dim_prime_pow`, `Finset.exists_isDifferenceSet_singer_dim`: existence of cyclic `(q, n)`-hyperplane families and `(v, k₀, l)`-difference sets for every prime power `q` and `1 ≤ n`.
- `Finset.singerDimDifferenceSet`, `Finset.singerDimDifferenceSet_def`, `Finset.isDifferenceSet_singerDimDifferenceSet`, `Finset.card_singerDimDifferenceSet`: chosen higher-dimensional Singer difference set and its parameter theorems.
- `Finset.isDifferenceSet_pg_three_two`: `(15, 7, 3)`-difference set witness in `ZMod 15`.

**Literature-linked results**

- *theorem, exact match* — Triple-hyperplane intersection dichotomy and Singer's higher-dimensional projective difference set theorem for `PG(n, q)` with `PG(3, 2)` witness. (8 declarations; Singer 1938; Gordon, Mills & Welch 1962)

**Sources**: [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Baumert 1971](https://doi.org/10.1007/bfb0061260), *Cyclic Difference Sets*; [Singer 1938](https://doi.org/10.1090/s0002-9947-1938-1501951-4), *A theorem in finite projective geometry and some applications to number theory*; [Gordon, Mills & Welch 1962](https://doi.org/10.4153/cjm-1962-052-2), *Some New Difference Sets*


### Singer Hyperplane Difference Sets

`PaperLib.Combinatorics.DifferenceSet.SingerHyperplaneExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceSet/SingerHyperplaneExt.lean) · 7 public theorems · 2 definitions · 543 lines

Flags: 1 formalization caveat

This module constructs the classical Singer hyperplane difference sets in `ZMod ((q ^ d - 1) / (q - 1))` for every prime power `q` and integer `d ≥ 2`, with parameters `v = (q ^ d - 1) / (q - 1)`, `k = (q ^ (d - 1) - 1) / (q - 1)`, and `l = (q ^ (d - 2) - 1) / (q - 1)`. All results are proved using standard Lean axioms.

**Main declarations**

- `Finset.neZero_singerHyperplaneOrder_of_one_lt`, `Finset.neZero_singerHyperplaneOrder`: positivity of the projective point count `(q ^ d - 1) / (q - 1)` for `1 < q` (or `IsPrimePow q`) and `2 ≤ d`.
- `Finset.exists_isDifferenceSet_singerHyperplane_prime_pow`: explicit prime-power existence of a Singer hyperplane difference set in `ZMod ((q ^ d - 1) / (q - 1))`.
- `Finset.exists_isDifferenceSet_singerHyperplane`: existence of a Singer hyperplane difference set for any `IsPrimePow q` and `2 ≤ d`.
- `Finset.singerHyperplaneDiffSet`, `Finset.singerHyperplaneDiffSet_def`: chosen Singer hyperplane difference set and its definitional unfolding.
- `Finset.isDifferenceSet_singerHyperplaneDiffSet`, `Finset.card_singerHyperplaneDiffSet`: difference-set property and cardinality of `Finset.singerHyperplaneDiffSet`.

**Literature-linked results**

- *theorem, exact match* — Positivity of projective point counts and existence of cyclic Singer hyperplane difference sets via Frobenius trace hyperplanes in finite field extensions. (10 declarations; Singer 1938; Gordon, Mills & Welch 1962)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Singer 1938](https://doi.org/10.1090/s0002-9947-1938-1501951-4), *A theorem in finite projective geometry and some applications to number theory*; [Gordon, Mills & Welch 1962](https://doi.org/10.4153/cjm-1962-052-2), *Some New Difference Sets*


### Strong, Generalized, Pairwise, Non-Disjoint, and Circular External Difference Families

`PaperLib.Combinatorics.DifferenceSet.StrongExternal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceSet/StrongExternal.lean) · 64 public theorems · 13 definitions · 1,188 lines

Flags: 1 formalization caveat

This module develops the canonical multiplicative and additive (`@[to_additive]`) hierarchy of external difference structures on finite subsets of finite groups:

1. **Classical strong, generalized, pairwise, and circular structures**:
- `Finset.IsMulStrongEDF` / `Finset.IsStrongEDF`: classical $(v, m, k, \lambda)$-SEDF.
- `Finset.IsMulPairwiseStrongEDF` / `Finset.IsPairwiseStrongEDF`: classical $(v, m, k, \lambda)$-PSEDF.
- `Finset.IsMulGeneralizedEDF` / `Finset.IsGeneralizedEDF`: classical $(v, m; k; \lambda)$-GEDF.
- `Finset.IsMulGeneralizedStrongEDF` / `Finset.IsGeneralizedStrongEDF`: classical $(v, m; k; \lambda)$-GSEDF.
- `Finset.IsMulGeneralizedPairwiseStrongEDF` / `Finset.IsGeneralizedPairwiseStrongEDF`: classical $(v, m; k)$-GPSEDF.
- `Finset.IsMulStrongCircularEDF` / `Finset.IsStrongCircularEDF`: classical $(v, m, k; \lambda)$-SCEDF, with additive/multiplicative `+ 1` index characterizations `Finset.isMulStrongCircularEDF_iff_add_one` and `Finset.isStrongCircularEDF_iff_add_one`.
2. **Non-disjoint external difference structures**:
- `Finset.IsMulNonDisjointSEDF` / `Finset.IsNonDisjointSEDF`,
- `Finset.IsMulNonDisjointPSEDF` / `Finset.IsNonDisjointPSEDF`,
- `Finset.IsMulNonDisjointGSEDF` / `Finset.IsNonDisjointGSEDF`,
- `Finset.IsMulNonDisjointGPSEDF` / `Finset.IsNonDisjointGPSEDF`,
- `Finset.IsMulNonDisjointSCEDF` / `Finset.IsNonDisjointSCEDF`,
- `Finset.gpsedfLambdaMatrix`: the $\lambda$-matrix of a non-disjoint GPSEDF.
3. **Inclusion hierarchy, isomorphism transport, structural equivalences, and nonexistence**:
- Lattice inclusions among classical and non-disjoint structures.
- Pairwise and $2$-block characterizations of PSEDFs, GPSEDFs, and SCEDFs.
- Character-theoretic nonexistence of abelian classical SCEDFs and PSEDFs for $m \ge 3$, $k \ge 1$.
- Concrete `[Nontrivial]` positive and negative witnesses on cyclic groups.

**Main declarations**

- `Finset.IsMulStrongEDF`, `Finset.IsStrongEDF`, `Finset.IsMulPairwiseStrongEDF`, `Finset.IsPairwiseStrongEDF`, `Finset.IsMulGeneralizedEDF`, `Finset.IsGeneralizedEDF`, `Finset.IsMulGeneralizedStrongEDF`, `Finset.IsGeneralizedStrongEDF`, `Finset.IsMulGeneralizedPairwiseStrongEDF`, `Finset.IsGeneralizedPairwiseStrongEDF`, `Finset.IsMulStrongCircularEDF`, `Finset.IsStrongCircularEDF`, `Finset.isMulStrongCircularEDF_iff_add_one`, `Finset.isStrongCircularEDF_iff_add_one`.
- `Finset.IsMulNonDisjointSEDF`, `Finset.IsNonDisjointSEDF`, `Finset.IsMulNonDisjointPSEDF`, `Finset.IsNonDisjointPSEDF`, `Finset.IsMulNonDisjointGSEDF`, `Finset.IsNonDisjointGSEDF`, `Finset.IsMulNonDisjointGPSEDF`, `Finset.IsNonDisjointGPSEDF`, `Finset.IsMulNonDisjointSCEDF`, `Finset.IsNonDisjointSCEDF`, `Finset.gpsedfLambdaMatrix`.
- `Finset.isMulStrongCircularEDF_iff_two_set_sedf`, `Finset.isStrongCircularEDF_iff_two_set_sedf`, `Finset.IsStrongCircularEDF.not_exists_of_addCommGroup`, `Finset.IsPairwiseStrongEDF.not_exists_of_addCommGroup`, `Finset.IsMulStrongCircularEDF.not_exists_of_commGroup`, `Finset.IsMulPairwiseStrongEDF.not_exists_of_commGroup`.

**Literature-linked results**

- *theorem, close match* — Inclusion lattice, isomorphism invariance, two-block consecutive characterization of circular SEDFs, and character-theoretic nonexistence for classical abelian SCEDFs and PSEDFs with three or more blocks. (64 declarations; Paterson & Stinson 2016; Jedwab & Li 2018; Wen, Yang, Fu & Feng 2017; Chang & Ding 2006)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Pott 1995](https://doi.org/10.1007/bfb0094449), *Finite Geometry and Character Theory*; [Paterson & Stinson 2016](https://doi.org/10.1016/j.disc.2016.06.004), *Combinatorial characterizations of algebraic manipulation detection codes involving generalized difference families*; [Jedwab & Li 2018](https://doi.org/10.1007/s10801-018-0812-8), *Construction and nonexistence of strong external difference families*; [Wen, Yang, Fu & Feng 2017](https://doi.org/10.1007/s10623-017-0384-y), *Cyclotomic construction of strong external difference families in finite fields*; [Chang & Ding 2006](https://doi.org/10.1007/s10623-006-0005-7), *Constructions of External Difference Families and Disjoint Difference Families*


### Strongly Regular Cayley Graphs and Group-Ring Characterizations of PDSs

`PaperLib.Combinatorics.DifferenceSet.StronglyRegular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceSet/StronglyRegular.lean) · 36 public theorems · 3 definitions · 740 lines

This module connects regular partial difference sets in arbitrary (not necessarily abelian) finite groups to undirected strongly regular Cayley graphs (`SimpleGraph.mulCayley` and `SimpleGraph.addCayley`), establishes the characterization of regular partial difference sets in the integral group ring `MonoidAlgebra ℤ G` (including the exact singleton-identity boundary case when `1 ∈ D` is allowed), and proves the homomorphism fiber second-moment identity:

1. **Regular left-translation automorphisms of Cayley graphs** (`SimpleGraph.addCayleyLeftIso`, `SimpleGraph.addCayleyLeftAutHom`, `SimpleGraph.existsUnique_mulCayleyLeftIso_apply`, `SimpleGraph.existsUnique_addCayleyLeftIso_apply`, extending `SimpleGraph.mulCayleyLeftIso` from `PaperLib.Geometry.Group.WordMetric`).
2. **Undirected Cayley graph degree, common neighbors, and SRG equivalence** (`Finset.mulCayley_adj_of_isInvClosed`, `Finset.neighborFinset_mulCayley_of_isInvClosed`, `Finset.isRegularOfDegree_mulCayley_of_isInvClosed`, `Finset.card_commonNeighbors_mulCayley_eq_mulDiffCount`, `Finset.IsRegularMulPDS.isSRGWith_mulCayley`, `Finset.isRegularMulPDS_iff_isSRGWith_mulCayley`, plus additive counterparts).
3. **Group-ring indicator sums and PDS characterization in `MonoidAlgebra ℤ G`** (`Finset.groupRingSum`, `Finset.coeff_groupRingSum`, `Finset.mapRingHom_groupRingSum`, `Finset.coeff_groupRingSum_mul`, `Finset.groupRingSum_sq_one_eq_card_filter_inv`, `Finset.isInvClosed_of_groupRingSum_sq_one_eq_card`, `Finset.coeff_groupRingSum_sq_of_isInvClosed`, `Finset.IsRegularMulPDS.groupRingSum_sq_eq`, `Finset.groupRingSum_sq_eq_iff`, `Finset.isRegularMulPDS_iff_groupRingSum_sq_eq`, `Finset.isRegularMulPDS_iff_groupRingSum_sq_eq_of_two_le_card`).
4. **Homomorphism fiber second-moment identity** (`Finset.IsRegularMulPDS.sum_sq_card_fiber_eq`, `Finset.IsRegularPDS.sum_sq_card_fiber_eq`).
5. **Nontrivial benchmark and boundary-sharpness witnesses** (`Finset.isSRGWith_addCayley_paleyFive`, `Finset.groupRingSum_sq_eq_and_not_isRegularMulPDS_singleton_one`).

**Main declarations**

- `SimpleGraph.addCayleyLeftIso`, `SimpleGraph.addCayleyLeftIso_def`, `SimpleGraph.addCayleyLeftIso_apply`, `SimpleGraph.addCayleyLeftIso_symm_apply`, `SimpleGraph.addCayleyLeftIso_zero`, `SimpleGraph.addCayleyLeftIso_add`, `SimpleGraph.addCayleyLeftAutHom`, `SimpleGraph.existsUnique_mulCayleyLeftIso_apply`, `SimpleGraph.existsUnique_addCayleyLeftIso_apply`.
- `Finset.mulCayley_adj_of_isInvClosed`, `Finset.neighborFinset_mulCayley_of_isInvClosed`, `Finset.isRegularOfDegree_mulCayley_of_isInvClosed`, `Finset.card_commonNeighbors_mulCayley_eq_mulDiffCount`, `Finset.IsRegularMulPDS.isSRGWith_mulCayley`, `Finset.IsRegularPDS.isSRGWith_addCayley`, `Finset.isRegularMulPDS_iff_isSRGWith_mulCayley`, `Finset.isRegularPDS_iff_isSRGWith_addCayley`.
- `Finset.groupRingSum`, `Finset.coeff_groupRingSum`, `Finset.mapRingHom_groupRingSum`, `Finset.coeff_groupRingSum_mul`, `Finset.groupRingSum_sq_one_eq_card_filter_inv`, `Finset.isInvClosed_of_groupRingSum_sq_one_eq_card`, `Finset.coeff_groupRingSum_sq_of_isInvClosed`, `Finset.IsRegularMulPDS.groupRingSum_sq_eq`, `Finset.groupRingSum_sq_eq_iff`, `Finset.isRegularMulPDS_iff_groupRingSum_sq_eq`, `Finset.isRegularMulPDS_iff_groupRingSum_sq_eq_of_two_le_card`.
- `Finset.IsRegularMulPDS.sum_sq_card_fiber_eq`, `Finset.IsRegularPDS.sum_sq_card_fiber_eq`.
- `Finset.isSRGWith_addCayley_paleyFive`, `Finset.groupRingSum_sq_eq_and_not_isRegularMulPDS_singleton_one`.

**Literature-linked results**

- *theorem, exact match* — Equivalence between regular partial difference sets and strongly regular Cayley graphs, integral group-ring characterization in `ℤ[G]`, and homomorphism fiber second-moment identity. (36 declarations; Ma 1984; Ma 1994; Bose 1963)

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Ma 1994](https://doi.org/10.1007/bf01388454), *A survey of partial difference sets*; [Bose 1963](https://doi.org/10.2140/pjm.1963.13.389), *Strongly regular graphs, partial geometries and partially balanced designs*; [Ma 1984](https://doi.org/10.1016/0012-365x(84)90105-5), *Partial difference sets*


### Two-Block Supplementary Difference Families, D-Optimal Parameters, and Circulant Gram Matrices

`PaperLib.Combinatorics.DifferenceSet.Supplementary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceSet/Supplementary.lean) · 84 public theorems · 22 definitions · 963 lines

Flags: 1 formalization caveat · states conjecture(s)

This module develops two-block supplementary difference families (`Finset.IsTwoBlockDifferenceFamily`) in finite additive groups, counting and complementation laws, standard and simultaneous-affine equivalences with the cross-difference cube-sum invariant (`Finset.crossDiffCubeSum`), unit-orbit unions and fast transversal verification in `ZMod v` (`Finset.isTwoBlockDifferenceFamily_zmod_of_reps`), two-block multipliers (`Finset.IsTwoBlockDFMultiplier`), normalized D-optimal parameter sets and their quadratic bijection (`Finset.dOptimalParamEquiv`), `{±1}` Cayley and row-circulant Gram identities (`Matrix.cayleyPmOneMatrix`, `Matrix.circulantPmOneMatrix`), and canonical open conjectures.

**Main declarations**

- `Finset.IsTwoBlockDifferenceFamily`, `Finset.addDiffCount_eq_card_filter_sub_mem`, `Finset.IsTwoBlockDifferenceFamily.counting_eq`, `Finset.IsTwoBlockDifferenceFamily.compl_left`, `AddEquiv.isTwoBlockDifferenceFamily_map_iff`.
- `Finset.AreEquivalentTwoBlockDF`, `Finset.AreSimultaneousAffineEquivDF`, `Finset.crossDiffCubeSum`, `Finset.AreEquivalentTwoBlockDF.crossDiffCubeSum_eq`.
- `Finset.zmodOrbitUnion`, `Finset.isTwoBlockDifferenceFamily_zmod_of_reps`, `Finset.IsTwoBlockDFMultiplier`.
- `Finset.IsDOptimalDFParamSet`, `Finset.IsNormalizedDOptimalDFParamSet`, `Finset.dOptimalParamOfPair`, `Finset.pairOfDOptimalParam`, `Finset.dOptimalParamEquiv`, `Finset.exists_pair_dOptimalParamOfPair_fst_eq`.
- `Matrix.cayleyPmOneMatrix`, `Matrix.circulantPmOneMatrix`, `Matrix.cayleyPmOneMatrix_mul_transpose_add`, `Matrix.circulantPmOneMatrix_mul_transpose_add`.
- `Finset.DOptimalDifferenceFamilyConjectureAt`, `Finset.DOptimalDifferenceFamilyConjecture`, `Finset.KswxMultiplierConjectureAt`, `Finset.KswxMultiplierConjecture`, `Finset.BorderlineEqualBlockDifferenceSetQuestion`.

**Literature-linked results**

- *conjecture, close match* — Open fixed-parameter D-optimal two-block supplementary difference-family existence conjecture at `(v, r, s, l)`. (1 declaration; Wallis 1972; Spence 1975; Xia & Liu 1991)
- *conjecture, close match* — Global open D-optimal two-block supplementary difference-family existence conjecture across all admissible parameter sets. (1 declaration; Wallis 1972; Spence 1975; Xia & Liu 1991)
- *conjecture, close match* — Fixed-prime-power instance at `x` of the Koukouvinos-Seberry-Whiteman-Xia cyclic two-block difference-family multiplier conjecture with multiplier `2x + 1`. (1 declaration; Xia & Liu 1991; Xia 1992; Turyn 1984)
- *conjecture, close match* — Global Koukouvinos-Seberry-Whiteman-Xia multiplier conjecture over all prime powers `x`. (1 declaration; Xia & Liu 1991; Xia 1992; Turyn 1984)
- *conjecture, close match* — Open existence problem for abelian `(1 + 2x + 2x^2, x^2, x(x - 1) / 2)`-difference sets with `x > 2`. (1 declaration; Turyn 1984; Xia 1992; Davis & Jedwab 1997)
- *theorem, close match* — Counting and complementation laws, cube-sum equivalence invariance, transversal orbit verification in `ZMod v`, quadratic D-optimal parameter bijection, `{±1}` Gram matrix identities, and normalized conjecture reduction. (84 declarations; Wallis 1972; Spence 1975; Xia & Liu 1991; Xia 1992)

**Sources**: [de Launey & Flannery 2011](https://doi.org/10.1090/surv/175), *Algebraic Design Theory*; [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Wallis 1972](https://doi.org/10.1007/bf01844498), *On supplementary difference sets*; [Spence 1975](https://doi.org/10.4153/cjm-1975-066-9), *Skew-Hadamard Matrices of the Goethals-Seidel Type*; [Xia & Liu 1991](https://doi.org/10.1016/0097-3165(91)90065-o), *An infinite class of supplementary difference sets and Williamson matrices*; [Xia 1992](https://doi.org/10.1016/0097-3165(92)90020-u), *Some infinite classes of special Williamson matrices and difference sets*; [Turyn 1984](https://doi.org/10.1016/0097-3165(84)90083-9), *A special class of Williamson matrices and difference sets*; [Davis & Jedwab 1997](https://doi.org/10.1006/jcta.1997.2796), *A Unifying Construction for Difference Sets*


