# Col Finite Matrix

Area `PaperLib.LinearAlgebra.ColFiniteMatrix` of DeepMind's PaperLib: 3 modules, 210 public theorems, 30 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `LowerToeplitz` | 102 | Row-Finite Infinite Matrices and Lower-Triangular Toeplitz Algebras |
| `Ring` | 70 | Rings of Column-Finite Infinite Matrices and Endomorphism Isomorphism |
| `Subrings` | 38 | Row-and-Column-Finite Subrings, Finitely Supported Ideals, and Matrix Units |

### Row-Finite Infinite Matrices and Lower-Triangular Toeplitz Algebras

`PaperLib.LinearAlgebra.ColFiniteMatrix.LowerToeplitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ColFiniteMatrix/LowerToeplitz.lean) · 102 public theorems · 12 definitions · 986 lines

Flags: 1 formalization caveat

Associative unital ring and algebra structure on row-finite $(I \times I)$-matrices `Matrix.RowFinite I R`, left sequence action on unrestricted families $I \to R$, the unital subring of lower-triangular $(\mathbb{N} \times \mathbb{N})$-matrices with its leading $T \times T$ principal truncation homomorphism to `Matrix (Fin T) (Fin T) R`, infinite lower-triangular Toeplitz matrices, the Ford–Savostyanov–Zamarashkin recursive inversion theorem over division rings, and explicit difference and shift benchmarks.

**Main declarations**

- `Matrix.RowFinite`, `Matrix.RowFinite.diagonal`, `Matrix.RowFinite.mul_val_apply_eq_sum`, `Matrix.RowFinite.mulVec`, `Matrix.RowFinite.mulVec_mul`.
- `Matrix.IsLowerTriangularNat`, `Matrix.RowFinite.lowerTriangularSubring`, `Matrix.truncFin`, `Matrix.RowFinite.lowerTriangularTruncRingHom`, `Matrix.RowFinite.truncFin_mul_eq_one_of_isLowerTriangularNat`.
- `Matrix.lowerToeplitzInf`, `Matrix.RowFinite.lowerToeplitz`, `Matrix.RowFinite.lowerToeplitz_mul`, `Matrix.RowFinite.commute_lowerToeplitz`.
- `Matrix.lowerToeplitzInvSeq`, `Matrix.RowFinite.lowerToeplitz_mul_invSeq`, `Matrix.RowFinite.invSeq_mul_lowerToeplitz`, `Matrix.RowFinite.isUnit_lowerToeplitz_iff`, `Matrix.RowFinite.eq_lowerToeplitz_invSeq_of_mul_eq_one`, `Matrix.RowFinite.eq_lowerToeplitz_invSeq_of_mul_eq_one_left`.
- `Matrix.geomDiffSeq`, `Matrix.RowFinite.lowerToeplitz_geomDiffSeq_mul`, `Matrix.RowFinite.mul_lowerToeplitz_geomDiffSeq`, `Matrix.lowerToeplitzInvSeq_geomDiffSeq`, `Matrix.RowFinite.lowerToeplitz_geomDiffSeq_one_sq_mul`, `Matrix.RowFinite.mul_lowerToeplitz_geomDiffSeq_one_sq`, `Matrix.RowFinite.not_isUnit_lowerToeplitz_single_one_rat`, `Matrix.not_isColFinite_lowerToeplitzInf_const_one`.

**Literature-linked results**

- *theorem, close match* — Row-finite infinite matrix ring, lower-triangular ℕ×ℕ subring with Fin T truncation homomorphism, infinite lower-triangular Toeplitz matrices, and recursive convolution inverse sequence. (12 declarations; Lam 1999; Bourbaki 1998; Horn & Johnson 2013)
- *theorem, close match* — Closure of row-finite matrices under multiplication, Cauchy-product multiplication and commutativity of infinite lower-triangular Toeplitz matrices, and invertibility criterion a₀ ≠ 0 with recursive Toeplitz inverse formula. (9 declarations; Lam 1999; Bourbaki 1998; Horn & Johnson 2013)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Rings of Column-Finite Infinite Matrices and Endomorphism Isomorphism

`PaperLib.LinearAlgebra.ColFiniteMatrix.Ring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ColFiniteMatrix/Ring.lean) · 70 public theorems · 13 definitions · 496 lines

Support-finiteness predicates on $(I \times I)$-matrices over an associative unital ring $R$, the associative unital ring `Matrix.ColFinite I R` of column-finite $(I \times I)$-matrices, and its canonical ring isomorphism with $\mathrm{End}_{R^{\mathrm{op}}}(I \to_0 R^{\mathrm{op}})$:

- `Matrix.IsColFinite`, `Matrix.IsRowFinite`, `Matrix.IsRowColFinite`, `Matrix.IsFinSupport`.
- `Matrix.ColFinite` ring structure with product $(A B)_{i, j} = \sum_k A_{i, k} B_{k, j}$.
- `Matrix.ColFinite.ringEquivEnd` and `Matrix.ColFinite.rank_freeModule_eq_card`.

**Main declarations**

- `Matrix.IsColFinite`, `Matrix.IsRowFinite`, `Matrix.IsRowColFinite`, `Matrix.IsFinSupport`.
- `Matrix.ColFinite`, `Matrix.ColFinite.diagonal`, `Matrix.ColFinite.ringEquivEnd`, `Matrix.ColFinite.freeModuleBasis`, `Matrix.ColFinite.rank_freeModule_eq_card`.

**Literature-linked results**

- *theorem, exact match* — Column-finite and row-finite infinite matrix predicates, the unital ring Matrix.ColFinite I R, and the ring isomorphism with End_{R^{op}}(⨁_{i ∈ I} R^{op}). (10 declarations; Lam 1999; Bourbaki 1998)
- *theorem, exact match* — Support-hierarchy inclusions, additive closure of column/row-finite matrices, and cardinal rank identity for free modules underlying the column-finite endomorphism ring isomorphism. (6 declarations; Lam 1999; Bourbaki 1998)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Row-and-Column-Finite Subrings, Finitely Supported Ideals, and Matrix Units

`PaperLib.LinearAlgebra.ColFiniteMatrix.Subrings` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ColFiniteMatrix/Subrings.lean) · 38 public theorems · 5 definitions · 512 lines

Row-and-column-finite subring $M_{\mathrm{rcf}}(I, R)$, finitely supported non-unital subring and two-sided ideal $M_\infty(I, R)$, elementary matrix units $e_{i, j}(a)$, Peirce decomposition characterizations, and commutator normalizer identities in `Matrix.ColFinite I R`:

- `Matrix.rowColFiniteSubring`, `Matrix.finSupportNonUnitalSubring`, `Matrix.finSupportTwoSidedIdeal`, `Matrix.finSupport_lt_rowColFinite_lt_top_nat_int`.
- `Matrix.ColFinite.single`, `Matrix.ColFinite.eq_sum_single_of_mem_finSupport`, `Matrix.ColFinite.eq_single_one_mul_add_mul_single_one_iff`.
- `Matrix.ColFinite.commutator_mem_finSupport_of_mem_rowColFinite`, `Matrix.ColFinite.commutator_finSupport_subset_rowColFinite_iff`.

**Main declarations**

- `Matrix.rowColFiniteSubring`, `Matrix.finSupportNonUnitalSubring`, `Matrix.finSupportTwoSidedIdeal`, `Matrix.finSupport_lt_rowColFinite_lt_top_nat_int`.
- `Matrix.ColFinite.single`, `Matrix.ColFinite.singleAddMonoidHom`, `Matrix.ColFinite.eq_sum_single_of_mem_finSupport`, `Matrix.ColFinite.eq_single_one_mul_add_mul_single_one_iff`.
- `Matrix.ColFinite.commutator_mem_finSupport_of_mem_rowColFinite`, `Matrix.ColFinite.image_commutator_finSupport_subset_finSupport`, `Matrix.ColFinite.commutator_finSupport_subset_rowColFinite_iff`.

**Literature-linked results**

- *theorem, exact match* — Row-and-column-finite unital subring, finitely supported non-unital subring and two-sided ideal of Matrix.ColFinite I R, and elementary matrix units e_{i,j}(a). (5 declarations; Lam 1999; Bourbaki 1998)
- *theorem, close match* — Strict inclusion chain M_∞(ℕ, ℤ) ⊂ M_{rcf}(ℕ, ℤ) ⊂ ColFinite(ℕ, ℤ), basis expansion of finitely supported matrices in matrix units, and identification of M_{rcf}(I, R) as the Lie normalizer of M_∞(I, R) in ColFinite(I, R). (8 declarations; Lam 1999; Bourbaki 1998)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


