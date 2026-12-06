# Sklyanin

Area `PaperLib.Algebra.Sklyanin` of DeepMind's PaperLib: 2 modules, 198 public theorems, 54 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 121 | Four-Dimensional Sklyanin Algebras, Casimir Elements, and Unitary Obstructions |
| `ThreeGen` | 77 | Three-Generator Sklyanin Algebras, Cyclic Symmetries, Superpotential, and Point-Module Locus |

### Four-Dimensional Sklyanin Algebras, Casimir Elements, and Unitary Obstructions

`PaperLib.Algebra.Sklyanin.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Sklyanin/Basic.lean) · 121 public theorems · 30 definitions · 1,064 lines

Defines the four-generator Sklyanin algebra `Sklyanin.Algebra R α β γ` over an arbitrary commutative ring `R` matching Sklyanin (1982), together with its parameter locus `Sklyanin.IsSklyaninTriple`, universal property, nontriviality and noncommutativity witnesses, integral quadratic Casimir elements, the associated commutative quadric intersection locus (Jacobi quartic in `ℙ³`), and the sharp characteristic-`2` obstruction to unitary specializations.

**Main declarations**

- `Sklyanin.IsSklyaninTriple`: cubic constraint `α + β + γ + α * β * γ = 0`, symmetries, line `(α, 1, -1)`, factorizations, and witnesses over `ℚ` and `ZMod 2`.
- `Sklyanin.Rel`, `Sklyanin.Algebra`, `Sklyanin.mkAlgHom`, `Sklyanin.gen`, `Sklyanin.x₁`..`x₄`: quotient of `FreeAlgebra R (Fin 4)` by the six quadratic Sklyanin relations (`comm_x₁_x₂`, `anticomm_x₁_x₂`, `comm_x₁_x₃`, `anticomm_x₁_x₃`, `comm_x₁_x₄`, `anticomm_x₁_x₄`).
- `Sklyanin.SatisfiesRelations`, `Sklyanin.liftAlgHom`, `Sklyanin.algHom_ext`, `Sklyanin.existsUnique_algHom`, `Sklyanin.liftEquiv`, `Sklyanin.adjoin_range_gen`, `Sklyanin.induction`, `Sklyanin.mem_center_iff_commute_gen`.
- `Sklyanin.aug`, `Sklyanin.instNontrivial`, `Sklyanin.coordEval`, `Sklyanin.cyclicEquiv`, `Sklyanin.parityAut`, `Sklyanin.quaternionRep`, `Sklyanin.not_commute_x₂_x₃`.
- `Sklyanin.casimir₀`, `Sklyanin.casimir₁`: integral quadratic Casimir elements, exact defect `x₁_mul_casimir₁_sub_casimir₁_mul_x₁`, and centrality over every `CommRing R`.
- `Sklyanin.quadricForm₀`, `Sklyanin.quadricForm₁`, `Sklyanin.quadricForm₀_def`, `Sklyanin.quadricForm₁_def`, `Sklyanin.IsQuadricIntersectionPoint`, `Sklyanin.pointModuleQuadric`, `Sklyanin.isQuadricIntersectionPoint_iff_div`, `Sklyanin.isQuadricIntersectionPoint_iff_pointModule`, `Sklyanin.eq_zero_of_quadricForm₀_eq_zero`.
- `Sklyanin.two_mul_eq_zero_of_anticomm_scaled`, `Sklyanin.smul_two_mul_eq_zero_of_comm_scaled`, `Sklyanin.no_algHom_scaled_of_two_mul_ne_zero`, `Sklyanin.no_algHom_unitary_of_two_ne_zero`, `Sklyanin.no_algHom_unitary_of_charZero`, `Sklyanin.no_algHom_unitary_of_complexAlgebra`, `Sklyanin.charTwoEval`, `Sklyanin.exists_algHom_unitary_of_two_eq_zero`.

**Sources**: [Brown & Goodearl 2002](https://doi.org/10.1007/978-3-0348-8205-7), *Lectures on Algebraic Quantum Groups*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Sklyanin 1982](https://doi.org/10.1007/bf01077848), *Some algebraic structures connected with the Yang–Baxter equation*; [Smith & Stafford 1992](https://openalex.org/W2147831113), *Regularity of the four dimensional Sklyanin algebra*


### Three-Generator Sklyanin Algebras, Cyclic Symmetries, Superpotential, and Point-Module Locus

`PaperLib.Algebra.Sklyanin.ThreeGen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Sklyanin/ThreeGen.lean) · 77 public theorems · 24 definitions · 990 lines

Defines the three-generator Sklyanin algebra `Sklyanin.ThreeGenAlgebra R a b c` over an arbitrary commutative ring `R`, presented as the quotient of `FreeAlgebra R (Fin 3)` by the three homogeneous quadratic relations `a • (y * z) + b • (z * y) + c • x ^ 2 = 0` and its two cyclic permutations. Develops its universal property, natural `ℕ`-grading via `GradedAlgebra`, cyclic shift and diagonal `ℤ/3ℤ`-automorphisms (graded of degree `0`), cubic superpotential with left-truncation derivation operators recovering the defining relations, the multilinearized point-module relation matrix with its cubic Sklyanin elliptic-curve determinant, the unconditional width-`3` point-module weight pair `((1, -1, 0), (b, a, c))`, and concrete nontriviality, commutative-polynomial, and noncommutativity witnesses.

**Main declarations**

- `Sklyanin.ThreeGenRel`, `Sklyanin.ThreeGenAlgebra`, `Sklyanin.threeGenMkAlgHom`, `Sklyanin.threeGenGen`, `Sklyanin.threeGenX`, `Sklyanin.threeGenY`, `Sklyanin.threeGenZ`: quotient of `FreeAlgebra R (Fin 3)` by the three quadratic relations `threeGen_rel_x`, `threeGen_rel_y`, `threeGen_rel_z`.
- `Sklyanin.ThreeGenSatisfiesRelations`, `Sklyanin.threeGenLiftAlgHom`, `Sklyanin.threeGenAlgHom_ext`, `Sklyanin.threeGenLiftEquiv`, `Sklyanin.threeGen_adjoin_range`, `Sklyanin.threeGen_induction`, `Sklyanin.threeGenAug`, `Sklyanin.threeGenAlgebraMap_injective`, `Sklyanin.instNontrivialThreeGenAlgebra`.
- `Sklyanin.threeGenGrade`, `Sklyanin.instGradedAlgebraThreeGen`: canonical internal `ℕ`-grading descended from the word-length grading of `FreeAlgebra R (Fin 3)`, with `threeGenGen_mem_grade`, `threeGenGrade_zero`, `threeGenGrade_one`, and `threeGenAug_eq_zero_of_mem_threeGenGrade`.
- `Sklyanin.threeGenCyclicEquiv`, `Sklyanin.threeGenDiagAut`: cyclic permutation automorphism `(x, y, z) ↦ (y, z, x)` and diagonal order-`3` automorphism `(x, y, z) ↦ (x, ζ • y, ζ ^ 2 • z)` for `ζ ^ 3 = 1`, both preserving the `ℕ`-grading and satisfying cubic periodicity.
- `Sklyanin.freeLeftDeriv`, `Sklyanin.threeGenSuperpotential`, `Sklyanin.threeGenSuperpotentialScaled`: left-truncation derivation on `FreeAlgebra R (Fin 3)` and the cubic Sklyanin superpotential whose left derivatives recover the three defining relations.
- `Sklyanin.threeGenPointMatrix`, `Sklyanin.threeGenPointMatrix_mulVec_eq_zero_iff`, `Sklyanin.det_threeGenPointMatrix`, `Sklyanin.threeGenCubicForm`, `Sklyanin.threeGenPointWitness₀`, `Sklyanin.threeGenPointWitness₁`, `Sklyanin.threeGenPointMatrix_mulVec_witness`: the `3 × 3` multilinearized point-module relation matrix, its cubic determinant `(a ^ 3 + b ^ 3 + c ^ 3) * x * y * z - a * b * c * (x ^ 3 + y ^ 3 + z ^ 3)`, and the unconditional width-`3` point-module weight pair `((1, -1, 0), (b, a, c))`.
- `Sklyanin.threeGenCommPolyEquiv`, `Sklyanin.threeGenAnticommQuaternionRep`, `Sklyanin.not_commute_threeGenX_threeGenY_anticomm`, `Sklyanin.threeGen_rat_witness`: commutative polynomial specialization `S_{1, -1, 0}(R) ≃ₐ[R] MvPolynomial (Fin 3) R`, anticommuting noncommutativity witness at `(1, 1, 0)`, and rational nontriviality/cubic witnesses.

**Sources**: [Brown & Goodearl 2002](https://doi.org/10.1007/978-3-0348-8205-7), *Lectures on Algebraic Quantum Groups*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Artin & Schelter 1987](https://doi.org/10.1016/0001-8708(87)90034-x), *Graded algebras of global dimension 3*; [Artin, Tate & Van den Bergh 2007](https://doi.org/10.1007/978-0-8176-4574-8_3), *Some Algebras Associated to Automorphisms of Elliptic Curves*


