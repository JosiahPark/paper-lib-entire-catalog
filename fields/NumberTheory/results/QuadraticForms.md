# Quadratic Forms

Area `PaperLib.NumberTheory.QuadraticForms` of DeepMind's PaperLib: 1 modules, 86 public theorems, 54 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `StrongApproximationGenus` | 86 | Unitary Matrix Groups, Transvection Lifting, and Abstract Double-Coset Genus Partitions |

### Unitary Matrix Groups, Transvection Lifting, and Abstract Double-Coset Genus Partitions

`PaperLib.NumberTheory.QuadraticForms.StrongApproximationGenus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/QuadraticForms/StrongApproximationGenus.lean) · 86 public theorems · 54 definitions · 1,496 lines

Algebraic theory of unitary and special unitary matrix groups of involution-Hermitian forms over commutative rings, ring-level transvection lifting, and abstract double-coset bijections modeled on Shimura's genus-to-ray-class partition:

1. Involution-Hermitian Gram matrices, `unitaryUnitSubgroup`, `specialUnitaryUnitSubgroup`, the determinant-norm law `normElem σ g.det = 1`, and diagonal semidirect decompositions.
2. Hyperbolic swap Gram matrices, unitary transvections, the split-ring isomorphism `GL_n(R) ≃ U_n(1, R × R)`, and ring-level lifting of transvections along surjective ring homomorphisms and coprime ideals.
3. Abstract group-theoretic double-coset spaces `Γ \ G_A / K` and bijections to ray-class quotients `A_norm1 ⧸ (detHom(Γ) ⊔ detHom(K))` under a conjugate-stabilizer factorization hypothesis, together with spinor-type quotients and uniform fiber divisibility.
4. Concrete realizations over `ℤ[i]`, `ℤ[√-3]`, `ℚ[√-3]`, `ℚ[i]`, and `ZMod 3`, including a definite `SU_2(I_2, ℤ[i])` mod-3 lifting obstruction.

**Public declarations** (extracted from source; the module docstring lists none)

`normElem`, `normElem_def`, `normElem_one`, `normElem_mul`, `normElem_sigma`, `finrank_quadraticAlgebra_of_numberField`, `normUnitHom`, `normOneSubgroup`, `mem_normOneSubgroup_iff`, `conjTransposeMap`, `conjTransposeMap_def`, `conjTransposeMap_apply`, `conjTransposeMap_zero`, `conjTransposeMap_one`, `conjTransposeMap_mul`, `conjTransposeMap_conjTransposeMap`, `det_conjTransposeMap`, `IsHermitianGram`, `isHermitianGram_def`, `isHermitianGram_congr`, `isHermitianGram_diagonal_iff`, `hermitianPairing`, `hermitianPairing_sesquilinear`, `hermitianPairing_conj_symm`, `IsUnitaryMatrix`, `isUnitaryMatrix_def`, `IsSpecialUnitaryMatrix`, `isSpecialUnitaryMatrix_def`, `hermitianPairing_mulVec`, `isUnitaryMatrix_iff_forall_hermitianPairing`, `isUnitaryMatrix_mul`, `isUnitaryMatrix_units_inv`, `unitaryUnitSubgroup`, `mem_unitaryUnitSubgroup_iff`, `specialUnitaryUnitSubgroup`, `mem_specialUnitaryUnitSubgroup_iff`, `conj_mem_specialUnitaryUnitSubgroup`, `normElem_det_eq_one_of_isUnitaryMatrix`, `normElem_det_eq_one_of_det_ne_zero`, `unitaryDetHom` …

**Literature-linked results**

- *theorem, exact match* — Determinant surjectivity onto norm-one tori, transvection generation, and Shimura's bijection between Hermitian genus classes and unitary ray classes. (86 declarations; Shimura 1964; Jacobowitz 1962)

**Sources**: [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Shimura 1964](https://doi.org/10.2307/1970551), *Arithmetic of Unitary Groups*; [Jacobowitz 1962](https://doi.org/10.2307/2372982), *Hermitian Forms Over Local Fields*


