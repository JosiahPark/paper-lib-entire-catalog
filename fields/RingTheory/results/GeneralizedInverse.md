# Generalized Inverse

Area `PaperLib.RingTheory.GeneralizedInverse` of DeepMind's PaperLib: 14 modules, 1,127 public theorems, 97 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdditiveDrazin/BlockGroup` | 58 | Block Matrix Group Inverses |
| `AdditiveDrazin/Cline` | 69 | Symmetries, Orthogonal Sums, and Cline's Formula for Drazin and Group Inverses |
| `AdditiveDrazin/ScaledCommute` | 83 | Scaled Commutativity, Peirce Splitting, and Additive Group-Inverse Formulas |
| `BlockSchur` | 63 | Block-Diagonal and Ordered-Schur Drazin Inverses and Pencil Commutativity |
| `Cline` | 23 | Non-Commuting Power Absorption, Cline's Formula, Split Factors, and Index-Power Equivalence |
| `Drazin` | 121 | Algebraic Drazin and Group Inverses |
| `HybridInverse` | 116 | Annihilator and Hybrid Weighted $(b, c)$-Inverses, Drazin Specialization, and Separation |
| `InnerInverse` | 129 | Inner Inverses, Element Annihilators, and Regular Principal-Ideal Duality |
| `OneSidedDrazin` | 104 | One-Sided Drazin Inverses, One-Sided $\pi$-Regularity, and Azumaya's Equivalence |
| `PolynomialIndex` | 36 | Similarity Conjugation, Annihilating Polynomials, and Minimal-Polynomial Drazin Index |
| `PseudoDrazin` | 46 | Pseudo Drazin Inverses and Pseudo-Polar Rings |
| `SpectralIdempotent` | 110 | Spectral Idempotents, Hartwig–Jiang Bridges, and Peirce Corner Decomposition |
| `StarMatrixInterop/RingMatrixTransfer` | 130 | Functorial Transfer, Duality, and Matrix Interoperability for Generalized Inverses |
| `WeightedInverse` | 39 | Weighted $(b, c)$-Inverses in Semigroups and Rings |

### Block Matrix Group Inverses

`PaperLib.RingTheory.GeneralizedInverse.AdditiveDrazin.BlockGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/GeneralizedInverse/AdditiveDrazin/BlockGroup.lean) · 58 public theorems · 5 definitions · 1,362 lines

This module develops explicit group-inverse (`IsGroupInvertible` / `drazinInverse`) formulas for `2 × 2` block matrices over rings and rectangular block matrices `Matrix.fromBlocks A B C D`:

1. **Two-by-two block builder `PaperLib.Matrix.block2`**: constructs `Matrix (Fin 2) (Fin 2) R` from four entries without nested `!![...]` literals, with a complete algebraic, extensionality, and `@[simp, grind =]` entry-evaluation API.
2. **Block-diagonal and lower-triangular block group inverses**: Drazin and group invertibility of diagonal blocks `block2 A 0 0 D` and `fromBlocks A 0 0 D`, together with the lower-triangular group-inverse theorems `PaperLib.Matrix.isGroupInvertible_block2_lower`, `PaperLib.Matrix.drazinInverse_block2_lower`, `PaperLib.Matrix.isGroupInvertible_fromBlocks_lower`, and `PaperLib.Matrix.drazinInverse_fromBlocks_lower` under $D^\pi C = 0$.
3. **Anti-diagonal block Drazin and group inverses**: unconditional Drazin-inverse formulas and exact spectral-idempotent characterizations of group invertibility for `block2 0 B C 0` and `fromBlocks 0 B C 0`.
4. **Four dual full `2 × 2` block group-inverse theorems**: all four dual cases for `block2 A B C D` over an algebra `Algebra R S` (with `c : R`, `IsUnit c`, and `IsGroupInvertible (B * C)`) and for rectangular `fromBlocks A B C D` over a field `K` (without assuming `IsGroupInvertible (B * C)`).
5. **Concrete `4 × 4` non-degenerate witnesses**: explicit complex `4 × 4` matrices (both as `Matrix (Fin 2) (Fin 2) (Matrix (Fin 2) (Fin 2) ℂ)` and `Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℂ`) whose four blocks are all nonzero and singular, witnessing joint consistency and evaluating `drazinInverse` for both the full-block and lower-triangular cases.

**Main declarations**

- `PaperLib.Matrix.block2`, `PaperLib.Matrix.block2_def`, `PaperLib.Matrix.block2_apply_zero_zero`, `PaperLib.Matrix.block2_apply_zero_one`, `PaperLib.Matrix.block2_apply_one_zero`, `PaperLib.Matrix.block2_apply_one_one`, `PaperLib.Matrix.block2_zero`, `PaperLib.Matrix.block2_one`, `PaperLib.Matrix.block2_add`, `PaperLib.Matrix.block2_neg`, `PaperLib.Matrix.block2_sub`, `PaperLib.Matrix.block2_smul`, `PaperLib.Matrix.block2_mul`, `PaperLib.Matrix.block2_eq_iff`, `PaperLib.Matrix.block2_entries`.
- `PaperLib.Matrix.isDrazinInvertible_block2_diag_iff`, `PaperLib.Matrix.drazinInverse_block2_diag`, `PaperLib.Matrix.isDrazinInvertible_fromBlocks_diag_iff`, `PaperLib.Matrix.drazinInverse_fromBlocks_diag`, `PaperLib.Matrix.isGroupInvertible_block2_lower`, `PaperLib.Matrix.drazinInverse_block2_lower`, `PaperLib.Matrix.isGroupInvertible_fromBlocks_lower`, `PaperLib.Matrix.drazinInverse_fromBlocks_lower`.
- `PaperLib.Matrix.isDrazinInvertible_block2_antiDiag_iff`, `PaperLib.Matrix.drazinInverse_block2_antiDiag`, `PaperLib.Matrix.isGroupInvertible_block2_antiDiag_iff`, `PaperLib.Matrix.isGroupInvertible_block2_antiDiag`, `PaperLib.Matrix.isDrazinInvertible_fromBlocks_antiDiag_iff`, `PaperLib.Matrix.drazinInverse_fromBlocks_antiDiag`, `PaperLib.Matrix.isGroupInvertible_fromBlocks_antiDiag_iff`, `PaperLib.Matrix.isGroupInvertible_fromBlocks_antiDiag`.
- `PaperLib.Matrix.isGroupInvertible_block2_of_topRight_zero_mul_spectralIdempotent`, `PaperLib.Matrix.drazinInverse_block2_of_topRight_zero_mul_spectralIdempotent`, `PaperLib.Matrix.isGroupInvertible_block2_of_botLeft_zero_mul_spectralIdempotent`, `PaperLib.Matrix.drazinInverse_block2_of_botLeft_zero_mul_spectralIdempotent`, `PaperLib.Matrix.isGroupInvertible_block2_of_botLeft_zero_spectralIdempotent_mul`, `PaperLib.Matrix.drazinInverse_block2_of_botLeft_zero_spectralIdempotent_mul`, `PaperLib.Matrix.isGroupInvertible_block2_of_topRight_zero_spectralIdempotent_mul`, `PaperLib.Matrix.drazinInverse_block2_of_topRight_zero_spectralIdempotent_mul`.
- `PaperLib.Matrix.isGroupInvertible_fromBlocks_of_topRight_zero_mul_spectralIdempotent`, `PaperLib.Matrix.drazinInverse_fromBlocks_of_topRight_zero_mul_spectralIdempotent`, `PaperLib.Matrix.isGroupInvertible_fromBlocks_of_botLeft_zero_mul_spectralIdempotent`, `PaperLib.Matrix.drazinInverse_fromBlocks_of_botLeft_zero_mul_spectralIdempotent`, `PaperLib.Matrix.isGroupInvertible_fromBlocks_of_botLeft_zero_spectralIdempotent_mul`, `PaperLib.Matrix.drazinInverse_fromBlocks_of_botLeft_zero_spectralIdempotent_mul`, `PaperLib.Matrix.isGroupInvertible_fromBlocks_of_topRight_zero_spectralIdempotent_mul`, `PaperLib.Matrix.drazinInverse_fromBlocks_of_topRight_zero_spectralIdempotent_mul`.
- `PaperLib.Matrix.witnessBlockA`, `PaperLib.Matrix.witnessBlockB`, `PaperLib.Matrix.witnessBlockC`, `PaperLib.Matrix.witnessBlockD`, `PaperLib.Matrix.witnessBlocks_nonzero_and_singular`, `PaperLib.Matrix.witnessBlocks_joint_consistency`.

**Sources**: [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses*; [Campbell & Meyer 2009](https://doi.org/10.1137/1.9780898719048), *Generalized Inverses of Linear Transformations*; [Drazin 1958](https://doi.org/10.1080/00029890.1958.11991949), *Pseudo-Inverses in Associative Rings and Semigroups*; [Robert 1968](https://doi.org/10.1016/0022-247x(68)90204-7), *On the group-inverse of a linear transformation*


### Symmetries, Orthogonal Sums, and Cline's Formula for Drazin and Group Inverses

`PaperLib.RingTheory.GeneralizedInverse.AdditiveDrazin.Cline` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/GeneralizedInverse/AdditiveDrazin/Cline.lean) · 69 public theorems · 4 definitions · 989 lines

This module develops foundational algebraic symmetries, orthogonal additivity, and Cline's formula for algebraic Drazin inverses, group inverses, and Drazin spectral idempotents across monoids, unital rings, algebras, and rectangular matrices:

1. **Opposite-ring and scaling symmetries**: invariance of `IsDrazinInverseOf`, `IsDrazinInvertible`, `IsGroupInvertible`, `drazinInverse`, `drazinIndex`, and `drazinSpectralIdempotent` under `MulOpposite.op`, negation `a ↦ -a`, unit-scalar multiplication `c • a` over commutative semirings, and nonzero scalar multiplication over fields.
2. **Orthogonal sums**: additivity of index-$1$ Drazin inverses, group invertibility, `drazinInverse`, and `drazinSpectralIdempotent` for orthogonally annihilating summands ($a b = 0$ and $b a = 0$).
3. **Cline's formula and group-inverse refinements in monoids and rings**: `IsDrazinInverseOf.cline` sending an index-$k$ Drazin inverse $x$ of $a b$ to the index-$(k+1)$ Drazin inverse $b x^2 a$ of $b a$, the swap equivalence `isDrazinInvertible_mul_comm`, unconditional swap formulas for `drazinInverse` and `drazinSpectralIdempotent`, and index-$1$ group-inverse refinements under $b p_D(a b) = 0$ or $p_D(a b) a = 0$.
4. **Heterogeneous rectangular matrix Cline's formula**: extensions of Cline's formula, swap identities, and group-inverse refinements to products $B C \in M_m(R)$ and $C B \in M_n(R)$ for rectangular matrices $B \in M_{m \times n}(R)$ and $C \in M_{n \times m}(R)$ over an arbitrary ring $R$, together with concrete witnesses.

**Main declarations**

- All declarations live in `namespace PaperLib`:
- `PaperLib.isDrazinInverseOf_op_iff`, `PaperLib.isDrazinInvertible_op_iff`, `PaperLib.isGroupInvertible_op_iff`, `PaperLib.drazinInverse_op`, `PaperLib.drazinIndex_op`, `PaperLib.drazinSpectralIdempotent_op`.
- `PaperLib.isDrazinInverseOf_neg_iff`, `PaperLib.isDrazinInvertible_neg_iff`, `PaperLib.isGroupInvertible_neg_iff`, `PaperLib.drazinInverse_neg`, `PaperLib.drazinSpectralIdempotent_neg`, `PaperLib.IsDrazinInverseOf.smul_of_isUnit`, `PaperLib.isGroupInvertible_smul_iff_of_isUnit`, `PaperLib.drazinInverse_smul_of_isUnit`, `PaperLib.drazinSpectralIdempotent_smul_of_isUnit`, `PaperLib.isGroupInvertible_smul_iff`, `PaperLib.drazinInverse_smul`, `PaperLib.drazinSpectralIdempotent_smul`.
- `PaperLib.IsDrazinInverseOf.add_of_mul_eq_zero_of_one`, `PaperLib.IsGroupInvertible.add_of_mul_eq_zero`, `PaperLib.IsGroupInvertible.drazinInverse_add_of_mul_eq_zero`, `PaperLib.IsGroupInvertible.drazinSpectralIdempotent_add_of_mul_eq_zero`.
- `PaperLib.IsDrazinInverseOf.cline`, `PaperLib.isDrazinInvertible_mul_comm`, `PaperLib.drazinInverse_mul_swap`, `PaperLib.mul_drazinInverse_mul_swap`, `PaperLib.drazinInverse_mul_swap_mul`, `PaperLib.mul_drazinSpectralIdempotent_mul_swap`, `PaperLib.drazinSpectralIdempotent_mul_swap_mul`, `PaperLib.IsDrazinInvertible.isGroupInvertible_of_mul_drazinSpectralIdempotent_eq_zero`, `PaperLib.IsDrazinInvertible.isGroupInvertible_of_drazinSpectralIdempotent_mul_eq_zero`, `PaperLib.IsGroupInvertible.cline_of_mul_drazinSpectralIdempotent_eq_zero`, `PaperLib.IsGroupInvertible.cline_of_drazinSpectralIdempotent_mul_eq_zero`.
- `PaperLib.Matrix.IsDrazinInverseOf.cline`, `PaperLib.Matrix.isDrazinInvertible_mul_comm`, `PaperLib.Matrix.drazinInverse_mul_swap`, `PaperLib.Matrix.mul_drazinInverse_mul_swap`, `PaperLib.Matrix.drazinInverse_mul_swap_mul`, `PaperLib.Matrix.mul_drazinSpectralIdempotent_mul_swap`, `PaperLib.Matrix.drazinSpectralIdempotent_mul_swap_mul`, `PaperLib.Matrix.IsDrazinInvertible.isGroupInvertible_of_mul_drazinSpectralIdempotent_eq_zero`, `PaperLib.Matrix.IsDrazinInvertible.isGroupInvertible_of_drazinSpectralIdempotent_mul_eq_zero`, `PaperLib.Matrix.IsGroupInvertible.cline_of_mul_drazinSpectralIdempotent_eq_zero`, `PaperLib.Matrix.IsGroupInvertible.cline_of_drazinSpectralIdempotent_mul_eq_zero`.
- `PaperLib.Matrix.rectLeftWitness`, `PaperLib.Matrix.rectRightWitness`, `PaperLib.Matrix.rectSharpLeftWitness`, `PaperLib.Matrix.rectSharpRightWitness`.

**Sources**: [Drazin 1958](https://doi.org/10.1080/00029890.1958.11991949), *Pseudo-Inverses in Associative Rings and Semigroups*; [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses*; [Campbell & Meyer 2009](https://doi.org/10.1137/1.9780898719048), *Generalized Inverses of Linear Transformations*; [Hartwig, Wang & Wei 2001](https://doi.org/10.1016/s0024-3795(00)00257-3), *Some additive results on Drazin inverse*


### Scaled Commutativity, Peirce Splitting, and Additive Group-Inverse Formulas

`PaperLib.RingTheory.GeneralizedInverse.AdditiveDrazin.ScaledCommute` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/GeneralizedInverse/AdditiveDrazin/ScaledCommute.lean) · 83 public theorems · 5 definitions · 1,264 lines

This module develops scaled commutativity (`a * b = c • (b * a)` with unit `c`), Peirce corner splittings along commuting idempotents, additive and subtractive group-inverse criteria and formulas under scaled commutativity, commuting linear-combination formulas, field specializations, and concrete `Matrix (Fin 2) (Fin 2) ℂ` witnesses.

**Main declarations**

- All declarations live in `namespace PaperLib`:
- `PaperLib.IsDrazinInverseOf.mul_eq_inv_smul_of_smul_comm`, `PaperLib.IsDrazinInvertible.mul_drazinInverse_eq_inv_smul_of_smul_comm`, `PaperLib.mul_drazinInverse_eq_inv_smul_of_smul_comm`, `PaperLib.commute_mul_drazinInverse_of_smul_comm`, `PaperLib.mul_drazinInverse_left_eq_smul_of_smul_comm`, `PaperLib.mul_drazinInverse_commute_of_smul_comm`, `PaperLib.drazinInverse_mul_drazinInverse_eq_smul_of_smul_comm`, `PaperLib.commute_drazinSpectralIdempotent_of_smul_comm`, `PaperLib.drazinSpectralIdempotent_commute_of_smul_comm`, `PaperLib.drazinSpectralIdempotent_commute_drazinInverse_of_smul_comm`, `PaperLib.drazinSpectralIdempotent_commute_drazinSpectralIdempotent_of_smul_comm`, `PaperLib.drazinInverse_commute_drazinSpectralIdempotent_of_smul_comm`: scaled commutativity laws for Drazin inverses and spectral idempotents.
- `PaperLib.IsGroupInvertible.mul_idempotent_of_commute`, `PaperLib.IsGroupInvertible.drazinInverse_mul_idempotent_of_commute`, `PaperLib.isGroupInvertible_iff_peirce_mul`, `PaperLib.drazinInverse_eq_peirce_add`, `PaperLib.drazinSpectralIdempotent_mul_drazinSpectralIdempotent_of_smul_comm`, `PaperLib.IsGroupInvertible.drazinSpectralIdempotent_mul_of_smul_comm`, `PaperLib.IsGroupInvertible.drazinInverse_drazinSpectralIdempotent_mul_of_smul_comm`: Peirce splitting of group invertibility and `drazinInverse` along a commuting idempotent.
- `PaperLib.isGroupInvertible_add_tfae_of_smul_comm`, `PaperLib.drazinInverse_add_eq_spectral_add_mul_one_add`, `PaperLib.drazinInverse_add_eq_of_smul_comm`, `PaperLib.isGroupInvertible_sub_tfae_of_smul_comm`, `PaperLib.isGroupInvertible_sub_iff_of_smul_comm`, `PaperLib.drazinInverse_sub_eq_spectral_add_mul_one_sub`, `PaperLib.drazinInverse_sub_eq_of_smul_comm`, `PaperLib.isGroupInvertible_add_iff_one_add_mul_of_commute`, `PaperLib.drazinInverse_add_eq_of_commute`, `PaperLib.isGroupInvertible_smul_add_smul_iff_of_commute`, `PaperLib.drazinInverse_smul_add_smul_of_commute`, and field `*_of_ne_zero` specializations: additive, subtractive, and commuting linear-combination theorems for group inverses.
- `PaperLib.Matrix.scaledCommLeftWitness`, `PaperLib.Matrix.scaledCommRightWitness`, `PaperLib.Matrix.isGroupInvertible_scaledCommWitness_add`, `PaperLib.Matrix.drazinInverse_scaledCommWitness_add`, `PaperLib.Matrix.scaledCommSharpRightWitness`, `PaperLib.Matrix.not_isGroupInvertible_scaledCommWitness_add_sharp`, `PaperLib.Matrix.peirceWitnessIdem`, `PaperLib.Matrix.peirceWitnessElem`, `PaperLib.Matrix.isGroupInvertible_peirceWitnessElem`, `PaperLib.Matrix.drazinInverse_peirceWitnessElem`: concrete `Matrix (Fin 2) (Fin 2) ℂ` witnesses.

**Sources**: [Hartwig, Wang & Wei 2001](https://doi.org/10.1016/s0024-3795(00)00257-3), *Some additive results on Drazin inverse*; [Patrício & Hartwig 2009](https://doi.org/10.1016/j.amc.2009.05.021), *Some additive results on Drazin inverses*; [Drazin 1958](https://doi.org/10.1080/00029890.1958.11991949), *Pseudo-Inverses in Associative Rings and Semigroups*; [Robert 1968](https://doi.org/10.1016/0022-247x(68)90204-7), *On the group-inverse of a linear transformation*


### Block-Diagonal and Ordered-Schur Drazin Inverses and Pencil Commutativity

`PaperLib.RingTheory.GeneralizedInverse.BlockSchur` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/GeneralizedInverse/BlockSchur.lean) · 63 public theorems · 12 definitions · 1,066 lines

Under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), this module extends `PaperLib.RingTheory.GeneralizedInverse.Drazin` and `PaperLib.RingTheory.GeneralizedInverse.SpectralIdempotent` with algebraic pencil preconditioning commutativity, block-diagonal and block upper-triangular core–nilpotent Drazin inverse formulas, the complex ordered-Schur core–nilpotent decomposition, and concrete $3 \times 3$ verification and sharpness witnesses:

1. **Pencil left-preconditioning commutativity**: for any associative $R$-algebra $A$ over a commutative ring $R$ and any unit $u \in A^\times$ satisfying $u = a \cdot A_0 - H_0$, left multiplication by $u^{-1}$ produces commuting elements $\bar{A} = u^{-1} A_0$ and $\bar{H} = u^{-1} H_0$ obeying $a \cdot \bar{A} - \bar{H} = 1$, whence $\bar{A}^d$ also commutes with $\bar{H}$.
2. **Block-diagonal core–nilpotent Drazin formula**: over any semiring $S$, a block-diagonal matrix `fromBlocks R 0 0 N` with `IsUnit R` and `IsNilpotent N` is Drazin invertible with `drazinInverse` equal to `fromBlocks (↑hR.unit⁻¹) 0 0 0`, spectral idempotent `fromBlocks 0 0 0 1` (over a ring), and index equal to `drazinIndex N`, together with similarity and permutation reindexing invariants.
3. **Sylvester decoupling and complex ordered-Schur core–nilpotent form**: for any unit $u \in M_m(R)^\times$ and nilpotent $N \in M_n(R)$ ($N^k = 0$), the finite Sylvester sum `Matrix.nilpotentSylvesterElim u B N k` solves $u Y - Y N = -B$, conjugating `fromBlocks u B 0 N` to `fromBlocks u 0 0 N` via the unitriangular matrix `fromBlocks 1 Y 0 1` and yielding the closed-form formula `Matrix.drazinInverse_fromBlocks_zero₂₁`. Combining this decoupling with predicate-partitioned ordered Schur triangularization proves `Matrix.exists_coreNilpotent_schur_complex` for every complex square matrix.
4. **Concrete `Fin 3` witnesses**: a non-normal upper-triangular $3 \times 3$ complex matrix with nonzero off-diagonal coupling and index-$2$ nilpotent block (`Matrix.blockSchurWitness`), and a singular-core sharpness witness (`Matrix.singularCoreDiagThree`, `Matrix.singularCoreUpperThree`) demonstrating failure of the block formulas and index bound when the core block is singular.

**Main definitions**

- `Matrix.nilpotentSylvesterElim`: finite Sylvester decoupling matrix solving $u Y - Y N = -B$ when $N^k = 0$.
- `Matrix.blockSchurWitnessB`, `Matrix.blockSchurWitnessN`, `Matrix.blockSchurWitnessBlock`, `Matrix.blockSchurWitness`: non-normal $3 \times 3$ complex block upper-triangular witness of Drazin index $2$.
- `Matrix.singularCoreWitnessR`, `Matrix.singularCoreWitnessB`, `Matrix.singularCoreBlockDiag`, `Matrix.singularCoreUpperTri`, `Matrix.singularCoreDiagThree`, `Matrix.singularCoreUpperThree`: $3 \times 3$ singular-core sharpness witnesses.

**Main results**

- `Commute.drazinInverse_left`, `Commute.drazinInverse_right`, `GeneralizedInverse.smul_inv_mul_sub_inv_mul_eq_one`, `GeneralizedInverse.commute_inv_mul_of_unit_eq_smul_sub`, `GeneralizedInverse.commute_drazinInverse_inv_mul_of_unit_eq_smul_sub`, `GeneralizedInverse.pencil_left_precondition`, `Matrix.pencil_left_precondition`
- `Matrix.isDrazinInverseOf_fromBlocks_zero_offDiag`, `Matrix.isDrazinInvertible_fromBlocks_zero_offDiag`, `Matrix.drazinInverse_fromBlocks_zero_offDiag`, `Matrix.drazinSpectralIdempotent_fromBlocks_zero_offDiag`, `Matrix.drazinIndex_fromBlocks_zero_offDiag_le`, `Matrix.drazinIndex_fromBlocks_zero_offDiag`, `Matrix.isDrazinInvertible_conj_fromBlocks_zero_offDiag`, `Matrix.drazinInverse_conj_fromBlocks_zero_offDiag`, `Matrix.drazinInverse_eq_conj_fromBlocks_zero_offDiag`, `Matrix.drazinInverse_conj_reindex_fromBlocks_zero_offDiag`, `Matrix.drazinInverse_eq_conj_reindex_fromBlocks_zero_offDiag`
- `Matrix.mul_nilpotentSylvesterElim_sub_mul`, `Matrix.fromBlocks_one_sylvester_conj`, `Matrix.isUnit_det_fromBlocks_one`, `Matrix.isDrazinInverseOf_fromBlocks_zero₂₁`, `Matrix.isDrazinInvertible_fromBlocks_zero₂₁`, `Matrix.drazinIndex_fromBlocks_zero₂₁_le`, `Matrix.drazinIndex_fromBlocks_zero₂₁`, `Matrix.drazinInverse_fromBlocks_zero₂₁`, `Matrix.drazinInverse_fromBlocks_zero₂₁_eq_sylvesterElim`, `Matrix.drazinSpectralIdempotent_fromBlocks_zero₂₁`, `Matrix.exists_coreNilpotent_schur_complex`
- `Matrix.not_isStarNormal_blockSchurWitness`, `Matrix.drazinInverse_blockSchurWitness`, `Matrix.drazinIndex_blockSchurWitness`, `Matrix.not_isUnit_singularCoreWitnessR`, `Matrix.drazinInverse_singularCoreDiagThree_ne_inv`, `Matrix.drazinInverse_singularCoreUpperThree_ne_inv`, `Matrix.drazinIndex_singularCoreUpperThree`

**Sources**: [Campbell & Meyer 2009](https://doi.org/10.1137/1.9780898719048), *Generalized Inverses of Linear Transformations*; [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses*; [Drazin 1958](https://doi.org/10.1080/00029890.1958.11991949), *Pseudo-Inverses in Associative Rings and Semigroups*


### Non-Commuting Power Absorption, Cline's Formula, Split Factors, and Index-Power Equivalence

`PaperLib.RingTheory.GeneralizedInverse.Cline` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/GeneralizedInverse/Cline.lean) · 23 public theorems · 0 definitions · 397 lines

This module develops four algebraic extensions of `PaperLib.RingTheory.GeneralizedInverse.Drazin` in monoids and monoids with zero:

1. **Non-commuting power absorption**: if $y$ is an index-$k$ Drazin inverse of $a$ and $x$ satisfies $a^{k + 1} x = a^k$ (respectively $x a^{k + 1} = a^k$) without assuming $a x = x a$, then $y = a^k x^{k + 1}$ (respectively $y = x^{k + 1} a^k$).
2. **Cline's formula and the index gap**: if $y$ is an index-$k$ Drazin inverse of $b a$, then $a y^2 b$ is an index-$(k + 1)$ Drazin inverse of $a b$, yielding `isDrazinInvertible_mul_comm`, the unconditional monoid-with-zero formula $(a b)^d = a ((b a)^d)^2 b$ (`drazinInverse_mul_eq_mul_sq_mul`), and the index gap bound $|\mathrm{ind}(a b) - \mathrm{ind}(b a)| \le 1$ (`intAbs_drazinIndex_mul_sub_le_one`).
3. **Split-factor group-invertibility criterion (Cline's theorem)**: when $l f = 1$ and $g r = 1$ in a monoid, $f g$ is group invertible if and only if $g f$ is a unit, with explicit group inverse $f (g f)^{-2} g$ whenever $g f$ is a unit (`drazinInverse_mul_eq_of_isUnit`).
4. **Index-power equivalence and sharp witnesses**: for Drazin-invertible $a$ and $m \ge 1$, $a^m$ is group invertible if and only if $\mathrm{ind}(a) \le m$; when moreover $a$ is not a unit, $\mathrm{ind}(a) = k$ is characterized as the least $k > 0$ for which $a^k$ is group invertible, with unit sharpness on $1 \in \mathbb{Z}$ and non-unit index-$2$ witness `intProdNilpotentEnd`.

**Main declarations**

- `IsDrazinInverseOf.eq_pow_mul_pow_succ`, `IsDrazinInverseOf.eq_pow_succ_mul_pow`, `IsDrazinInvertible.drazinInverse_eq_pow_mul_pow_succ`, `IsDrazinInvertible.drazinInverse_eq_pow_succ_mul_pow`.
- `IsDrazinInverseOf.mul_swap`, `Monoid.isDrazinInvertible_mul_comm`, `IsDrazinInvertible.drazinInverse_mul`, `Monoid.drazinInverse_mul_eq_mul_sq_mul`, `Monoid.drazinIndex_mul_le_succ`, `Monoid.drazinIndex_mul_sub_le_one`, `Monoid.neg_one_le_drazinIndex_mul_sub`, `Monoid.intAbs_drazinIndex_mul_sub_le_one`.
- `Monoid.isUnit_mul_of_isGroupInvertible_mul_of_left_inv_of_right_inv`, `Monoid.isGroupInvertible_mul_iff_isUnit_of_left_inv_of_right_inv`, `Monoid.drazinInverse_mul_eq_of_isUnit`.
- `IsDrazinInvertible.isGroupInvertible_pow_iff`, `Monoid.isGroupInvertible_pow_iff_isDrazinInvertible_and_le`, `IsDrazinInvertible.drazinIndex_eq_iff_isGroupInvertible_pow`, `Monoid.one_isGroupInvertible_pow_one_and_drazinIndex_eq_zero`, `Module.End.intProdNilpotentEnd_drazinIndex_pow_witness`.

**Sources**: [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses*; [Campbell & Meyer 2009](https://doi.org/10.1137/1.9780898719048), *Generalized Inverses of Linear Transformations*; [Cline 1964](https://doi.org/10.1137/1006007), *Note on the Generalized Inverse of the Product of Matrices*; [Mosić 2014](https://doi.org/10.1080/03081087.2014.922965), *A note on Cline’s formula for the generalized Drazin inverse*; [Drazin 1958](https://doi.org/10.1080/00029890.1958.11991949), *Pseudo-Inverses in Associative Rings and Semigroups*


### Algebraic Drazin and Group Inverses

`PaperLib.RingTheory.GeneralizedInverse.Drazin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/GeneralizedInverse/Drazin.lean) · 121 public theorems · 9 definitions · 885 lines

Flags: 2 formalization caveats

Algebraic theory of Drazin and group inverses in monoids, monoids with zero, rings, and algebras: power-absorption identities (`isIdempotentElem_mul_of_mul_self`, `pow_mul_pow_eq_mul_of_commute_of_mul_self`, `eq_pow_mul_pow_succ_of_commute_of_mul_self`, `eq_pow_succ_mul_pow_of_commute_of_mul_self`), uniqueness, Drazin's double-commutant theorem, nilpotent-defect characterizations (`sub_sq_mul_pow_eq_of_commute_of_mul_self`, `sub_mul_self_pow_eq_of_commute_of_mul_self`), bidual/power/commuting-product laws, functoriality, the Hartwig--Jiang monoid group-inverse formula, and concrete separation witnesses on $\mathbb{Z}$ and $\mathrm{End}_{\mathbb{Z}}(\mathbb{Z} \times \mathbb{Z})$.

**Main declarations**

- `IsDrazinInverseOf`, `isDrazinInverseOf_iff_pow_succ_mul`, `IsDrazinInvertible`, `IsGroupInvertible`, `drazinInverse`, `drazinIndex`, `drazinSpectrum`, `drazinResolventSet`.
- `IsDrazinInverseOf.unique`, `IsDrazinInverseOf.commute_of_commute`, `isDrazinInverseOf_iff_pow_sub_sq_mul_eq_zero`, `isDrazinInvertible_iff_exists_isNilpotent`, `drazinSpectrum_subset_spectrum`.
- `drazinInverse_drazinInverse`, `isDrazinInvertible_pow_iff`, `drazinInverse_pow`, `IsDrazinInvertible.mul_of_commute`, `map_drazinInverse_of_bijective`, `isDrazinInverseOf_one_of_eq_sq_mul_of_eq_mul_sq`, `isGroupInvertible_iff_exists_sq_mul_and_mul_sq`.
- `Int.not_isDrazinInvertible_two`, `intProdNilpotentEnd`, `intProdTransposeEnd`, `isDrazinInvertible_intProdNilpotentEnd`, `not_isGroupInvertible_intProdNilpotentEnd`, `drazinIndex_intProdNilpotentEnd`.

**Sources**: [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses*; [Campbell & Meyer 2009](https://doi.org/10.1137/1.9780898719048), *Generalized Inverses of Linear Transformations*; [Drazin 1958](https://doi.org/10.1080/00029890.1958.11991949), *Pseudo-Inverses in Associative Rings and Semigroups*; [Koliha 1996](https://doi.org/10.1017/s0017089500031803), *A generalized Drazin inverse*


### Annihilator and Hybrid Weighted $(b, c)$-Inverses, Drazin Specialization, and Separation

`PaperLib.RingTheory.GeneralizedInverse.HybridInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/GeneralizedInverse/HybridInverse.lean) · 116 public theorems · 9 definitions · 922 lines

Flags: 3 formalization caveats

This module develops Drazin's annihilator, right hybrid, and left hybrid $(v, w)$-weighted $(b, c)$-inverses, their subsumption and uniqueness theory, Drazin's monoid specialization theorem identifying $(1, 1)$-weighted $(a^k, a^k)$-inverses with algebraic Drazin inverses of index $k$, existence criteria and explicit formulas ($y = b t$ and $y = s c$) for hybrid $(v, w)$-weighted $(b, c)$-inverses, and concrete witnesses separating all four tiers on $\mathbb{Z} \times \mathbb{Z}$ and $\mathbb{Z}$.

**Main declarations**

- `IsAnnihilatorBCInverse`, `HasAnnihilatorBCInverse`, `annihilatorBCInverse`, `IsRightHybridBCInverse`, `HasRightHybridBCInverse`, `rightHybridBCInverse`, `IsLeftHybridBCInverse`, `HasLeftHybridBCInverse`, `leftHybridBCInverse`: annihilator and hybrid $(v, w)$-weighted $(b, c)$-inverses and chosen witnesses.
- `IsWeightedBCInverse.isRightHybridBCInverse`, `IsWeightedBCInverse.isLeftHybridBCInverse`, `IsAnnihilatorBCInverse.unique`, `RingEquiv.map_annihilatorBCInverse`, `RingEquiv.map_rightHybridBCInverse`, `RingEquiv.map_leftHybridBCInverse`: diamond subsumption, uniqueness, witness coincidence, and ring-isomorphism commutation.
- `isWeightedBCInverse_one_one_pow_iff_isDrazinInverseOf`, `hasWeightedBCInverse_one_one_pow_iff`, `hasWeightedBCInverse_one_one_self_iff_isGroupInvertible`: Drazin and group-inverse monoid specializations.
- `isRightHybridBCInverse_mul_of_rightAnnihilator_le_of_eq_mul`, `hasRightHybridBCInverse_iff_rightAnnihilator_le_and_mem_span`, `isLeftHybridBCInverse_mul_of_leftAnnihilator_le_of_eq_mul`, `hasLeftHybridBCInverse_iff_leftAnnihilator_le_and_mem_span`: hybrid existence and formulas.
- `exists_nontrivial_isWeightedBCInverse_nonunit`, `isRightHybridBCInverse_int_one_two`, `isLeftHybridBCInverse_int_two_one`, `isAnnihilatorBCInverse_int_two_two`, `not_hasAnnihilatorBCInverse_int_zero_two_two`: non-degeneracy and four-tier separation witnesses.

**Sources**: [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses*; [Campbell & Meyer 2009](https://doi.org/10.1137/1.9780898719048), *Generalized Inverses of Linear Transformations*; [Drazin 2011](https://doi.org/10.1016/j.laa.2011.09.004), *A class of outer generalized inverses*; [Drazin 2016](https://doi.org/10.1016/j.laa.2016.08.010), *Left and right generalized inverses*; [Drazin 1958](https://doi.org/10.1080/00029890.1958.11991949), *Pseudo-Inverses in Associative Rings and Semigroups*


### Inner Inverses, Element Annihilators, and Regular Principal-Ideal Duality

`PaperLib.RingTheory.GeneralizedInverse.InnerInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/GeneralizedInverse/InnerInverse.lean) · 129 public theorems · 5 definitions · 893 lines

Flags: 1 formalization caveat

This module develops generalized $\{1\}$-inverses (`IsInnerInverse`), von Neumann regular elements (`IsVonNeumannRegularElem`), chosen inner inverses (`innerInverse`), and reflexive `IsSemigroupInverse` refinements $y a y$; defines element annihilators (`Ring.elemLeftAnnihilator`, `Ring.elemRightAnnihilator`) and principal one-sided ideal bridges over semirings; proves Koliha's idempotent annihilator formulas, Peirce complementation, span–annihilator duality, and the five-way `List.TFAE` regularity theorem via `IsComplemented`; and gives separation witnesses on $\mathbb{Z} \times \mathbb{Z}$ and $\mathbb{Z}$.

**Main declarations**

- `IsInnerInverse`, `IsVonNeumannRegularElem`, `innerInverse`, `IsInnerInverse.isSemigroupInverse_mul_self`, `isVonNeumannRegularElem_iff_exists_isSemigroupInverse`: inner inverses $a y a = a$, regular elements, chosen inner inverse $a^-$, reflexive refinement $y a y$, and functoriality.
- `Ring.elemLeftAnnihilator`, `Ring.elemRightAnnihilator`, `RingEquiv.mem_leftAnnihilator_iff`, `RingEquiv.mem_rightAnnihilator_iff`, `RingEquiv.leftAnnihilator_eq_iff`, `RingEquiv.rightAnnihilator_eq_iff`, `mem_span_singleton_left_iff`, `mem_span_singleton_right_iff`, `span_singleton_left_le_iff`, `span_singleton_right_le_iff`: semiring annihilator ideals, isomorphism invariance, and principal one-sided ideals.
- `IsIdempotentElem.rightAnnihilator_eq_span_one_sub`, `IsIdempotentElem.leftAnnihilator_eq_span_one_sub`, `IsIdempotentElem.isCompl_span_right_rightAnnihilator`, `IsIdempotentElem.isCompl_span_left_leftAnnihilator`: Koliha's idempotent annihilator formulas and Peirce ideal complementation.
- `rightAnnihilator_anti_of_span_left_le`, `leftAnnihilator_anti_of_span_right_le`, `IsVonNeumannRegularElem.span_left_le_iff_rightAnnihilator_le`, `IsVonNeumannRegularElem.span_right_le_iff_leftAnnihilator_le`, `IsVonNeumannRegularElem.isComplemented_span_right`, `IsVonNeumannRegularElem.isComplemented_span_left`, `isVonNeumannRegularElem_tfae`: span–annihilator duality and five-way `List.TFAE` regularity equivalence.
- `isInnerInverse_prod_one_zero_one_two`, `not_isSemigroupInverse_prod_one_zero_one_two`, `exists_nontrivial_isInnerInverse_not_isSemigroupInverse`, `Int.not_isVonNeumannRegularElem_two`, `Int.not_isInnerInverse_two`, `Int.innerInverse_two`, `exists_nontrivial_not_isInnerInverse_ne`: separation witnesses on $\mathbb{Z} \times \mathbb{Z}$ and $\mathbb{Z}$.

**Sources**: [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Campbell & Meyer 2009](https://doi.org/10.1137/1.9780898719048), *Generalized Inverses of Linear Transformations*; [Penrose 1955](https://doi.org/10.1017/s0305004100030401), *A generalized inverse for matrices*; [Koliha 1996](https://doi.org/10.1017/s0017089500031803), *A generalized Drazin inverse*


### One-Sided Drazin Inverses, One-Sided $\pi$-Regularity, and Azumaya's Equivalence

`PaperLib.RingTheory.GeneralizedInverse.OneSidedDrazin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/GeneralizedInverse/OneSidedDrazin.lean) · 104 public theorems · 22 definitions · 1,323 lines

Flags: 2 formalization caveats

Algebraic theory of left and right Drazin inverses, left and right group inverses, one-sided Drazin indices and spectra, elementwise one-sided $\pi$-regularity and strong $\pi$-regularity in semirings and rings (Drazin 1958, Azumaya 1954, Kaplansky 1950, Berkani 2022, Ren--Jiang 2024), together with Azumaya's six-way equivalence for rings of bounded nilpotency index and unilateral shift separation witnesses on $\mathrm{End}_{\mathbb{Z}}(\mathbb{N} \to \mathbb{Z})$.

**Main declarations**

- `GeneralizedInverse.IsLeftRegularElem`, `GeneralizedInverse.IsRightRegularElem`, `GeneralizedInverse.IsLeftPiRegularElem`, `GeneralizedInverse.IsRightPiRegularElem`, `GeneralizedInverse.IsPiRegularElem`, `GeneralizedInverse.IsLeftStronglyPiRegularElem`, `GeneralizedInverse.IsRightStronglyPiRegularElem`, `GeneralizedInverse.IsStronglyPiRegularElem`, and bridges to `IsLeftStronglyPiRegular`, `IsRightStronglyPiRegular`, and `IsStronglyPiRegular`.
- `GeneralizedInverse.IsLeftDrazinInverseOf`, `GeneralizedInverse.IsRightDrazinInverseOf`, `GeneralizedInverse.IsLeftDrazinInvertible`, `GeneralizedInverse.IsRightDrazinInvertible`, `GeneralizedInverse.leftDrazinIndex`, `GeneralizedInverse.rightDrazinIndex`, `GeneralizedInverse.IsLeftGroupInvertible`, `GeneralizedInverse.IsRightGroupInvertible`, `GeneralizedInverse.leftDrazinSpectrum`, `GeneralizedInverse.rightDrazinSpectrum`, `GeneralizedInverse.HasBoundedNilpotency`.
- `GeneralizedInverse.isLeftDrazinInverseOf_pow_succ_mul`, `GeneralizedInverse.isRightDrazinInverseOf_pow_succ_mul`, `GeneralizedInverse.isLeftDrazinInvertible_iff_isLeftStronglyPiRegularElem`, `GeneralizedInverse.isRightDrazinInvertible_iff_isRightStronglyPiRegularElem`, `GeneralizedInverse.isStronglyPiRegularElem_iff_isDrazinInvertible`.
- `GeneralizedInverse.IsLeftDrazinInverseOf.eq_of_isRightDrazinInverseOf`, `GeneralizedInverse.isLeftDrazinInvertible_and_isRightDrazinInvertible_iff`, `IsDrazinInvertible.leftDrazinIndex_eq_rightDrazinIndex`.
- `GeneralizedInverse.HasBoundedNilpotency.piRegular_tfae` (Azumaya's theorem for rings of bounded nilpotency index) and unilateral shift witnesses `GeneralizedInverse.natSeqLeftShift`, `GeneralizedInverse.natSeqRightShift`.

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses*; [Drazin 1958](https://doi.org/10.1080/00029890.1958.11991949), *Pseudo-Inverses in Associative Rings and Semigroups*; [Azumaya 1954](https://doi.org/10.14492/hokmj/1530842562), *Strongly pi-regular rings*; [Drazin 2016](https://doi.org/10.1016/j.laa.2016.08.010), *Left and right generalized inverses*; [Kaplansky 1950](https://doi.org/10.1090/s0002-9947-1950-0032612-4), *Topological Representation of Algebras. II*


### Similarity Conjugation, Annihilating Polynomials, and Minimal-Polynomial Drazin Index

`PaperLib.RingTheory.GeneralizedInverse.PolynomialIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/GeneralizedInverse/PolynomialIndex.lean) · 36 public theorems · 5 definitions · 571 lines

This module extends `PaperLib.RingTheory.GeneralizedInverse` with unit-conjugation similarity invariance, annihilating-polynomial Drazin invertibility criteria, and the exact identification of the algebraic Drazin index with the multiplicity of $0$ as a root of the minimal polynomial over a field:

1. **Unit conjugation and matrix reindex similarity**: bundled ring and algebra equivalences `Units.conjRingEquiv` and `Units.conjAlgEquiv` ($a \mapsto u a u^{-1}$), preserving Drazin invertibility, Drazin index, and minimal polynomial while transforming $a^d$ to $u a^d u^{-1}$, together with matrix unit-similarity (`Matrix.drazinInverse_conj`) and permutation reindexing (`Matrix.minpoly_reindex`, `Matrix.drazinInverse_reindex`).
2. **One-sided power stabilization and annihilating polynomials**: the monoid stabilization formula `IsDrazinInverseOf.pow_mul_pow_succ_eq` ($a^k = a^{k+1} x \implies a^k x^{k+1} = a^d$ without assuming commutativity between $a$ and $x$), and the annihilating-polynomial criterion for $\lambda^k g(\lambda)$ with $g(0) \in R^\times$ in any associative $R$-algebra (`IsDrazinInvertible.of_aeval_X_pow_mul_eq_zero`, `drazinInverse_eq_of_aeval_X_pow_mul_eq_zero`).
3. **Minimal-polynomial multiplicity equals Drazin index**: for every integral element $a$ of a unital algebra over a field $K$ (in particular, every square matrix over a field $K$), $a$ is Drazin invertible and $\mathrm{ind}(a)$ coincides with `(minpoly K a).rootMultiplicity 0` (`IsIntegral.drazinIndex_eq_rootMultiplicity_minpoly`, `Matrix.drazinIndex_eq_rootMultiplicity_minpoly`), yielding an exact index criterion from a pair of annihilating and non-annihilating polynomials (`IsIntegral.drazinIndex_eq_of_aeval_X_pow_mul`).
4. **Matrix witnesses on `Fin 3`**: a nilpotent upper shift of index `3` and a cyclic permutation matrix of index `0`, illustrating minimal-polynomial root multiplicity vs group invertibility.

**Main declarations**

- `Units.conjRingEquiv`, `Units.conjAlgEquiv`, `isDrazinInvertible_conj`, `drazinIndex_conj`, `drazinInverse_conj`, `minpoly_conj`
- `Matrix.isDrazinInvertible_reindex`, `Matrix.drazinIndex_reindex`, `Matrix.drazinInverse_reindex`, `Matrix.minpoly_reindex`, `Matrix.isDrazinInvertible_conj`, `Matrix.drazinIndex_conj`, `Matrix.drazinInverse_conj`, `Matrix.minpoly_conj`
- `IsDrazinInverseOf.pow_mul_pow_succ_eq`, `drazinInverse_eq_pow_mul_pow_succ_of_drazinIndex_le`, `pow_eq_pow_succ_mul_of_aeval_X_pow_mul_eq_zero`, `IsDrazinInvertible.of_aeval_X_pow_mul_eq_zero`, `drazinIndex_le_of_aeval_X_pow_mul_eq_zero`, `drazinInverse_eq_of_aeval_X_pow_mul_eq_zero`
- `IsDrazinInvertible.isGroupInvertible_iff_drazinIndex_le_one`, `IsIntegral.isDrazinInvertible`, `IsIntegral.rootMultiplicity_minpoly_le_of_isDrazinInverseOf`, `IsIntegral.drazinIndex_eq_rootMultiplicity_minpoly`, `IsIntegral.rootMultiplicity_minpoly_eq_of_aeval_X_pow_mul`, `IsIntegral.drazinIndex_eq_of_aeval_X_pow_mul`, `IsIntegral.isGroupInvertible_iff_rootMultiplicity_minpoly_le_one`
- `Matrix.isDrazinInvertible`, `Matrix.drazinIndex_eq_rootMultiplicity_minpoly`, `Matrix.drazinIndex_eq_of_aeval_X_pow_mul`, `Matrix.drazinIndex_jordanShiftThree`, `Matrix.drazinIndex_cyclePermThree`

**Sources**: [Campbell & Meyer 2009](https://doi.org/10.1137/1.9780898719048), *Generalized Inverses of Linear Transformations*; [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses*; [Drazin 1958](https://doi.org/10.1080/00029890.1958.11991949), *Pseudo-Inverses in Associative Rings and Semigroups*


### Pseudo Drazin Inverses and Pseudo-Polar Rings

`PaperLib.RingTheory.GeneralizedInverse.PseudoDrazin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/GeneralizedInverse/PseudoDrazin.lean) · 46 public theorems · 7 definitions · 810 lines

Flags: 1 formalization caveat

This module develops Wang and Chen's ring-theoretic theory of pseudo Drazin inverses (`Ring.IsPseudoDrazinInverseOf`, `Ring.IsPseudoDrazinInvertible`, `Ring.pseudoDrazinInverse`) and pseudo-polar elements and rings (`Ring.IsPseudoPolarElem`, `Ring.IsPseudoPolarRing`) over arbitrary associative unital rings, proved under standard Lean axioms.

**Main declarations**

- `Ring.commute_of_mem_bicommutant`, `Ring.mem_bicommutant_ringInverse`, `Ring.aeval_mem_bicommutant`: double-commutant closure helpers for `Set.centralizer`.
- `Ring.IsPseudoDrazinInverseOf`, `Ring.isPseudoDrazinInverseOf_def`, `Ring.isPseudoDrazinInverseOf_iff`, `Ring.IsPseudoDrazinInvertible`, `Ring.isPseudoDrazinInvertible_def`, `Ring.isPseudoDrazinInvertible_iff`, `Ring.pseudoDrazinInverse`, `Ring.pseudoDrazinInverse_def`, `Ring.IsPseudoPolarElem`, `Ring.isPseudoPolarElem_def`, `Ring.isPseudoPolarElem_iff`, `Ring.IsPseudoPolarRing`, `Ring.isPseudoPolarRing_iff`: core predicates, canonical totalized inverse, and ring class.
- `Ring.isPseudoDrazinInverseOf_iff_exists_pow_sub_pow_succ_mul_mem_jacobson`, `Ring.IsPseudoDrazinInverseOf.unique`, `Ring.IsPseudoDrazinInvertible.isPseudoDrazinInverseOf_pseudoDrazinInverse`, `Ring.IsPseudoDrazinInverseOf.eq_pseudoDrazinInverse`, `Ring.pseudoDrazinInverse_eq_zero_of_not_isPseudoDrazinInvertible`, `Ring.IsPseudoDrazinInverseOf.neg`, `Ring.isPseudoDrazinInverseOf_zero_of_mem_sqrtJacobson`, `Ring.pseudoDrazinInverse_of_mem_sqrtJacobson`, `Ring.IsPseudoDrazinInverseOf.isPseudoPolarElem_one_sub`, `Ring.isPseudoDrazinInverseOf_of_isPseudoPolar_witness`, `Ring.eq_one_sub_mul_pseudoDrazinInverse_of_isPseudoPolar_witness`, `Ring.isPseudoDrazinInvertible_iff_isPseudoPolarElem`, `Ring.isPseudoPolarRing_iff_forall_isPseudoDrazinInvertible`: power-defect criterion, uniqueness, and Wang--Chen equivalence with pseudo-polarity.
- `IsDrazinInvertible.isPseudoDrazinInvertible`, `IsDrazinInvertible.pseudoDrazinInverse_eq_drazinInverse`, `IsStronglyPiRegular.toIsPseudoPolarRing`, `Ring.IsPseudoPolarElem.isStronglyCleanElem`, `Ring.IsPseudoPolarRing.toIsStronglyCleanRing`, `IsLocalRing.instIsPseudoPolarRing`, `IsIdempotentElem.isPseudoDrazinInvertible_corner`, `IsIdempotentElem.isPseudoDrazinInvertible_corner_iff`, `IsIdempotentElem.isPseudoPolarRing_corner`, `RingEquiv.isPseudoDrazinInverseOf_iff`, `RingEquiv.isPseudoDrazinInvertible_iff`, `RingEquiv.map_pseudoDrazinInverse`, `RingEquiv.isPseudoPolarRing_iff`, `Ring.isPseudoDrazinInverseOf_op_iff`, `Ring.isPseudoDrazinInvertible_op_iff`, `Ring.isPseudoPolarRing_op_iff`: subsumption, strong cleanness, local rings, corner hereditariness, isomorphism invariance, and opposite symmetry.
- `Matrix.isPseudoPolarRing_upperTriangularSubring_of_commLocalRing`: pseudo-polarity of upper-triangular matrix rings over commutative local rings.
- `Int.not_isPseudoDrazinInvertible_two`, `Int.not_isPseudoPolarRing`, `Rat.isPseudoPolarRing`, `ZMod.isPseudoPolarRing_four`: concrete positive and negative witnesses.

**Sources**: [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Wang & Chen 2012](https://doi.org/10.1016/j.laa.2012.04.039), *Pseudo Drazin inverses in associative rings and Banach algebras*; [Koliha 1996](https://doi.org/10.1017/s0017089500031803), *A generalized Drazin inverse*; [Drazin 1958](https://doi.org/10.1080/00029890.1958.11991949), *Pseudo-Inverses in Associative Rings and Semigroups*


### Spectral Idempotents, Hartwig–Jiang Bridges, and Peirce Corner Decomposition

`PaperLib.RingTheory.GeneralizedInverse.SpectralIdempotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/GeneralizedInverse/SpectralIdempotent.lean) · 110 public theorems · 6 definitions · 889 lines

This module bridges algebraic Drazin and group inverses (`Drazin.lean`), inner inverses and annihilator ideals (`InnerInverse.lean`), `TauCeti`'s commuting partial-inverse spectral splitting (`TauCeti.Algebra.Ring.SpectralIdempotent`), and `TauCeti`'s idempotent corner rings (`TauCeti.RingTheory.Idempotents.Corner.Basic`). It establishes Hartwig–Jiang regularity, principal-ideal, and annihilator-complement characterizations of group invertibility; proves that `TauCeti`'s witness $b (C b)^h$ is the index-$h$ Drazin inverse; introduces the associated Drazin spectral idempotent $p_D(a) = 1 - a a^d$ with its unconditional laws and functoriality; develops the core–nilpotent Peirce corner decomposition, perturbed unit $a + p_D(a)$, four-way `List.TFAE` equivalence, and spectral-idempotent uniqueness; and exhibits complex algebra and shift witnesses.

**Main declarations**

- `IsDrazinInverseOf.isSemigroupInverse_of_one`, `IsGroupInvertible.isVonNeumannRegularElem`, `isGroupInvertible_iff_mem_span_sq`, `isGroupInvertible_iff_isCompl_span_annihilator`, `exists_nontrivial_isVonNeumannRegularElem_not_isGroupInvertible`.
- `Commute.isDrazinInverseOf_mul_mul_pow_of_pow_succ_mul_eq`, `Commute.drazinInverse_eq_mul_mul_pow_of_pow_succ_mul_eq`, `Commute.drazinSpectralIdempotent_eq_one_sub_mul_pow_of_pow_succ_mul_eq`.
- `drazinSpectralIdempotent`, `isIdempotentElem_drazinSpectralIdempotent`, `commute_drazinSpectralIdempotent`, `drazinSpectralIdempotent_mul_drazinInverse`, `map_drazinSpectralIdempotent_of_bijective`, `drazinSpectralIdempotent_eq_zero_iff_isUnit`.
- `IsDrazinInverseOf.cornerUnit`, `IsDrazinInvertible.isUnit_compress_one_sub_drazinSpectralIdempotent`, `IsDrazinInvertible.mul_drazinSpectralIdempotent_pow_eq_zero_iff`, `IsDrazinInverseOf.addSpectralUnit`, `IsDrazinInvertible.isUnit_add_drazinSpectralIdempotent`, `isDrazinInvertible_peirce_tfae`, `eq_drazinSpectralIdempotent_of_isUnit_add`.
- `drazinSpectralIdempotent_complex_prod_one_zero`, `complexProdNilpotentEnd`, `complexRightShiftEnd`, `not_isDrazinInvertible_complexRightShiftEnd`.

**Sources**: [Campbell & Meyer 2009](https://doi.org/10.1137/1.9780898719048), *Generalized Inverses of Linear Transformations*; [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Koliha 1996](https://doi.org/10.1017/s0017089500031803), *A generalized Drazin inverse*; [Drazin 1958](https://doi.org/10.1080/00029890.1958.11991949), *Pseudo-Inverses in Associative Rings and Semigroups*


### Functorial Transfer, Duality, and Matrix Interoperability for Generalized Inverses

`PaperLib.RingTheory.GeneralizedInverse.StarMatrixInterop.RingMatrixTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/GeneralizedInverse/StarMatrixInterop/RingMatrixTransfer.lean) · 130 public theorems · 5 definitions · 1,370 lines

This module establishes algebraic interoperability and transfer theorems for inner, reflexive, Drazin, group, `{1,3}`, `{1,4}`, Moore–Penrose, core, and dual core inverses across star-ring homomorphisms, star-ring and star-algebra equivalences, opposite rings (`MulOpposite`), finite and indexed products, and matrix reindexing equivalences (`Matrix.reindex`). All proofs rely solely on standard Lean axioms.

**Main declarations**

- **Projections and core–Drazin–Moore–Penrose bridge**: `RingTheory.StarMatrixInterop.starPenrose_mul_self_isSelfAdjointIdempotent`, `RingTheory.StarMatrixInterop.starPenrose_mul_self_isStarProjection`, `RingTheory.StarMatrixInterop.coreInverse_unique_bridge`, `RingTheory.StarMatrixInterop.dualCoreInverse_unique_bridge`, `RingTheory.StarMatrixInterop.coreInverse_eq_drazinInverse_mul_moorePenroseInverse`, `RingTheory.StarMatrixInterop.dualCoreInverse_eq_moorePenroseInverse_mul_drazinInverse`.
- **Star-preserving homomorphisms and equivalences**: preservation and injective reflection of `{1,3}`, `{1,4}`, Moore–Penrose, core, dual core, and Drazin inverses along star-preserving multiplicative/monoid homomorphisms; full bidirectional `_iff` and `map_*` formulas along `StarRingEquiv` (`≃⋆+*`) and `StarAlgEquiv` (`≃⋆ₐ[K]`).
- **Opposite rings (`MulOpposite`)**: exact duality between `{1,3}` and `{1,4}` inverses, between core and dual core inverses, and self-duality of Drazin, group, and Moore–Penrose inverses in `Rᵐᵒᵖ`.
- **Products and indexed products**: componentwise characterizations and canonical inverse/index formulas on `R × S` and `∀ i, P i`.
- **Matrix reindexing (`Matrix.reindex`)**: `RingTheory.StarMatrixInterop.reindexStarRingEquiv` and `RingTheory.StarMatrixInterop.matrixEquiv_preserves_starMoorePenrose`, together with transfer for inner, reflexive, Drazin, core, and dual core inverses of square matrices.
- **Cline's shift formula compatibility**: transfer of `drazinInverse (a * b) = a * drazinInverse (b * a) ^ 2 * b` under star-ring equivalences, homomorphisms, opposite rings, products, and matrix reindexing.
- **Concrete 4-way separation on `Matrix (Fin 2) (Fin 2) ℚ`**: explicit singular idempotent matrix whose group/Drazin, Moore–Penrose, core, and dual core inverses all exist and are pairwise distinct, together with reindexing and opposite-ring witnesses.

**Sources**: [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses*; [Campbell & Meyer 2009](https://doi.org/10.1137/1.9780898719048), *Generalized Inverses of Linear Transformations*; [Rakić, Dinčić & Djordjević 2014](https://doi.org/10.1016/j.laa.2014.09.003), *Group, Moore–Penrose, core and dual core inverse in rings with involution*; [Baksalary & Trenkler 2009](https://doi.org/10.1080/03081080902778222), *Core inverse of matrices*; [Penrose 1955](https://doi.org/10.1017/s0305004100030401), *A generalized inverse for matrices*; [Drazin 1958](https://doi.org/10.1080/00029890.1958.11991949), *Pseudo-Inverses in Associative Rings and Semigroups*


### Weighted $(b, c)$-Inverses in Semigroups and Rings

`PaperLib.RingTheory.GeneralizedInverse.WeightedInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/GeneralizedInverse/WeightedInverse.lean) · 39 public theorems · 3 definitions · 499 lines

Flags: 1 formalization caveat

This module develops Drazin's $(v, w)$-weighted $(b, c)$-inverses in magmas, semigroups, monoids, and unital semirings:

1. **Magma definitions and chosen witness**: the predicate `IsWeightedBCInverse` characterizing an element $y \in R$ satisfying $y = b s w y$, $y = y v t c$, $y v a w b = b$, and $c v a w y = c$, the existence predicate `HasWeightedBCInverse`, and the classically chosen witness `weightedBCInverse` ($a_{b, c}^{v, w}$, defaulting to $0$).
2. **Semigroup and monoid theory**: outer-inverse absorption ($y v a w y = y$), unconditional uniqueness (`IsWeightedBCInverse.unique`), mutual-divisibility characterization (`isWeightedBCInverse_iff_exists_mul_eq`), explicit formula $y = b q = p c$ and existence criterion (`isWeightedBCInverse_mul_of_eq_mul`, `hasWeightedBCInverse_iff_exists_eq_mul`), monoid unit-weight specialization (`isWeightedBCInverse_one_one_iff`), and functoriality along multiplicative homomorphisms and equivalences.
3. **Semiring principal-ideal theory and concrete witnesses**: elementwise principal right- and left-ideal characterization (`isWeightedBCInverse_iff_mul_eq_and_span_eq`), ideal-membership existence criterion (`hasWeightedBCInverse_iff_mem_span`), three-way `List.TFAE` equivalence (`hasWeightedBCInverse_tfae`), unconditional ring-isomorphism commutation (`RingEquiv.map_weightedBCInverse`), and concrete non-degeneracy and non-existence witnesses on $\mathbb{Z} \times \mathbb{Z}$ and $\mathbb{Z}$.

**Main declarations**

- `IsWeightedBCInverse`, `isWeightedBCInverse_iff`: predicate for a $(v, w)$-weighted $(b, c)$-inverse of $a$ in a multiplicative magma.
- `HasWeightedBCInverse`, `hasWeightedBCInverse_iff`, `weightedBCInverse`, `weightedBCInverse_def`, `HasWeightedBCInverse.isWeightedBCInverse_weightedBCInverse`, `weightedBCInverse_eq_zero_of_not_hasWeightedBCInverse`: existence predicate and chosen witness $a_{b, c}^{v, w}$ defaulting to $0$.
- `IsWeightedBCInverse.mul_self`, `IsWeightedBCInverse.unique`, `IsWeightedBCInverse.eq_weightedBCInverse`, `HasWeightedBCInverse.existsUnique`: outer-inverse absorption and uniqueness in semigroups.
- `isWeightedBCInverse_iff_exists_mul_eq`, `mul_eq_mul_of_eq_mul_weighted`, `isWeightedBCInverse_mul_of_eq_mul`, `isWeightedBCInverse_mul_left_of_eq_mul`, `hasWeightedBCInverse_iff_exists_eq_mul`, `isWeightedBCInverse_one_one_iff`: mutual-divisibility characterization, explicit constructions $p c = b q$, semigroup existence criterion, and unit-weight specialization.
- `IsWeightedBCInverse.map`, `HasWeightedBCInverse.map`, `HasWeightedBCInverse.map_weightedBCInverse`, `MulEquiv.isWeightedBCInverse_iff`, `MulEquiv.hasWeightedBCInverse_iff`: homomorphism and multiplicative-equivalence invariance.
- `isWeightedBCInverse_iff_mul_eq_and_span_eq`, `hasWeightedBCInverse_iff_mem_span`, `hasWeightedBCInverse_tfae`, `isWeightedBCInverse_zero_zero`, `weightedBCInverse_zero_zero`, `RingEquiv.isWeightedBCInverse_iff`, `RingEquiv.hasWeightedBCInverse_iff`, `RingEquiv.map_weightedBCInverse`: principal one-sided ideal characterizations, three-way `List.TFAE` theorem, and ring-isomorphism invariance over semirings.
- `isWeightedBCInverse_int_prod`, `hasWeightedBCInverse_int_prod`, `weightedBCInverse_int_prod`, `not_hasWeightedBCInverse_int_one_two`, `not_hasWeightedBCInverse_int_two_two`, `not_isWeightedBCInverse_int_two_two`: positive and negative witnesses on $\mathbb{Z} \times \mathbb{Z}$ and $\mathbb{Z}$.

**Sources**: [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses*; [Campbell & Meyer 2009](https://doi.org/10.1137/1.9780898719048), *Generalized Inverses of Linear Transformations*; [Drazin 2011](https://doi.org/10.1016/j.laa.2011.09.004), *A class of outer generalized inverses*; [Drazin 2016](https://doi.org/10.1016/j.laa.2016.08.010), *Left and right generalized inverses*; [Drazin 1958](https://doi.org/10.1080/00029890.1958.11991949), *Pseudo-Inverses in Associative Rings and Semigroups*


