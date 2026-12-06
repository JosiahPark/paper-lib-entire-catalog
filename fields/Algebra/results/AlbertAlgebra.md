# Albert Algebra

Area `PaperLib.Algebra.AlbertAlgebra` of DeepMind's PaperLib: 9 modules, 535 public theorems, 97 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CompactHermitian` | 67 | Cayley--Dickson Compact Octonionic Hermitian Model of the Albert Algebra |
| `CubicJordan` | 62 | Compatible Cubic Jordan Algebras and Three-by-Three Matrix Cubic Norms |
| `CubicNorm` | 94 | Springer--McCrimmon Cubic Norm Structures and Freudenthal White Points |
| `Exceptionality` | 13 | Special Jordan Algebras and Albert's Exceptionality Theorem |
| `HyperbolicRealForm` | 61 | Peirce Involution and the Symmetric Pair $\mathfrak{f}_4 = \mathfrak{so}(9) \oplus \Delta_{16}$ |
| `JordanIdeal` | 63 | Jordan Ideals, Simplicity, Centrality, and Real-Form Separation of Albert Algebras |
| `SplitHermitian` | 48 | Split Octonionic Hermitian Model of the Albert Algebra |
| `TitsConstruction` | 63 | Tits' First Construction of Cubic Jordan Algebras |
| `TitsSymmetry` | 64 | Parameter Symmetries, Determinant Twisting, and Splitting of Tits Matrix Algebras |

### Cayley--Dickson Compact Octonionic Hermitian Model of the Albert Algebra

`PaperLib.Algebra.AlbertAlgebra.CompactHermitian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AlbertAlgebra/CompactHermitian.lean) · 67 public theorems · 15 definitions · 823 lines

Characteristic-free Springer--McCrimmon cubic norm structure, functorial base change, compatible cubic Jordan algebra, Jordan identity, cubic Hamilton--Cayley equation, universal norm multiplicativity of quadratic operators, and rank-one diagonal frame idempotents on the Cayley--Dickson `27`-dimensional octonionic Hermitian space `TauCeti.CompactAlbertAlgebra R` over any commutative ring `R`:

1. **Invariants and functorial base change (`\label{def:albert-hermitian-octonion-invariants}`)**:
- Coordinatewise functoriality `Quaternion.map` (`ℍ[R] →+* ℍ[S]`) and `TauCeti.CayleyDickson.map` (`CayleyDickson A →+* CayleyDickson B`) commuting with `star`, scalar multiplication, `normSq`, and `trace`.
- The cubic determinant `det`, quadratic `spur`, Freudenthal `adjoint`, symmetric `R`-bilinear trace pairing `traceBilin`, and functorial base change `TauCeti.CompactAlbertAlgebra.map` (`CompactAlbertAlgebra R →+ CompactAlbertAlgebra S`) commuting with `1`, scalar multiplication, `det`, `spur`, `trace`, `adjoint`, `traceBilin`, `CubicJordan.freudenthalProd`, and `CubicJordan.springerQuadOp`.
2. **Cubic norm structure instance (`\label{thm:albert-hermitian-cubic-norm-instances}`)**:
- Over every commutative ring `R` (including characteristic `2` and `3`), we prove `A.adjoint.adjoint = A.det • A` via the middle Moufang and conjugation-cancellation identities of `TauCeti.CayleyDickson ℍ[R]`, and transfer all remaining `CubicJordan.CubicNorm` axioms from `MvPolynomial (Fin 54) ℤ ↪ MvPolynomial (Fin 54) ℚ`.
3. **Compatible cubic Jordan algebra, Jordan identity, and universal `det (U_A B)` (`\label{cor:albert-compact-jordan-invertibility}`)**:
- Over every commutative ring `R`, `(CubicJordan.springerQuadOp R A B).det = A.det ^ 2 * B.det`.
- When `Invertible (2 : R)`, `CompactAlbertAlgebra R` satisfies `CubicJordan.IsCubicJordan` and hence `IsCommJordan` (`instIsCommJordan`) and the cubic Hamilton--Cayley equation `mul_mul_self`, with `CommJordan.quadOp R A B = trace (A * B) • A - CubicJordan.freudenthalProd R A.adjoint B`, `(CommJordan.quadOp R A B).det = A.det ^ 2 * B.det`, and Jordan invertibility iff `IsUnit A.det` with unique inverse `(↑h.unit⁻¹ : R) • A.adjoint`.
4. **Rank-one diagonal frame idempotents and separation witnesses (`\label{prop:albert-rank-one-idempotents}`)**:
- Each `diagIdempotent R i` (`i : Fin 3`) is a rank-one idempotent and Freudenthal white point over any commutative ring `R`, accompanied by `[Nontrivial R]` separation witnesses.

**Main declarations**

- `Quaternion.map`, `TauCeti.CayleyDickson.map`, `TauCeti.CayleyDickson.normSq_map_quaternion`, `TauCeti.CayleyDickson.trace_map_quaternion`
- `TauCeti.CompactAlbertAlgebra.det`, `TauCeti.CompactAlbertAlgebra.spur`, `TauCeti.CompactAlbertAlgebra.adjoint`, `TauCeti.CompactAlbertAlgebra.traceBilin`, `TauCeti.CompactAlbertAlgebra.map`, `TauCeti.CompactAlbertAlgebra.adjoint_adjoint`, `TauCeti.CompactAlbertAlgebra.instCubicNorm`, `TauCeti.CompactAlbertAlgebra.det_springerQuadOp`
- `TauCeti.CompactAlbertAlgebra.instIsCubicJordan`, `TauCeti.CompactAlbertAlgebra.instIsCommJordan`, `TauCeti.CompactAlbertAlgebra.mul_mul_self`, `TauCeti.CompactAlbertAlgebra.quadOp_apply_eq`, `TauCeti.CompactAlbertAlgebra.det_quadOp`, `TauCeti.CompactAlbertAlgebra.isJordanInverse_iff_eq_inv_smul_adjoint`, `TauCeti.CompactAlbertAlgebra.isJordanInvertible_iff_isUnit_det`
- `TauCeti.CompactAlbertAlgebra.isRankOneIdempotent_diagIdempotent`, `TauCeti.CompactAlbertAlgebra.isFreudenthalPoint_diagIdempotent`, `TauCeti.CompactAlbertAlgebra.exists_det_eq_zero_and_adjoint_ne_zero`, `TauCeti.CompactAlbertAlgebra.exists_isRankOneIdempotent_and_not_isJordanInvertible`

**Literature-linked results**

- *theorem, exact match* — Functorial Cayley-Dickson base change and cubic determinant, spur, adjoint, and trace bilinear form on the compact 27-dimensional Albert algebra. (7 declarations; Springer & Veldkamp 2000; McCrimmon 1969; Baez 2001)
- *theorem, exact match* — Jordan identity, norm multiplicativity det(U_x y) = det(x)² det(y), adjoint inversion criterion, and rank-one diagonal idempotents in the compact Albert algebra. (6 declarations; Springer & Veldkamp 2000; McCrimmon 1969)

**Sources**: [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Jacobson 1968](https://doi.org/10.1090/coll/039), *Structure and Representations of Jordan Algebras*; [McCrimmon 1969](https://doi.org/10.1090/s0002-9947-1969-0238916-9), *The Freudenthal-Springer-Tits constructions of exceptional Jordan algebras*; [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*


### Compatible Cubic Jordan Algebras and Three-by-Three Matrix Cubic Norms

`PaperLib.Algebra.AlbertAlgebra.CubicJordan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AlbertAlgebra/CubicJordan.lean) · 62 public theorems · 5 definitions · 976 lines

Compatible cubic Jordan algebras over commutative rings, Springer's multiplication construction, the degree-three Cayley--Hamilton equation, Jordan invertibility, rank-one Peirce projections, and the canonical degree-three matrix cubic norm structure:

1. **Compatible cubic Jordan algebras (`CubicJordan.IsCubicJordan`)**: when `2` is invertible in `R`, any `CubicNorm` structure induces a unital commutative Jordan `R`-algebra (`springerMul`, `mkNonAssocCommRing`, `mkSMulCommClass`, `mkIsScalarTower`, `mkIsCubicJordan`, `IsCubicJordan.toIsCommJordan`) whose McCrimmon quadratic operator agrees with `springerQuadOp` (`quadOp_eq_springerQuadOp`).
2. **Degree-$3$ Cayley--Hamilton identity and sharp Jordan invertibility**: every element in a compatible cubic Jordan algebra with `Invertible (2 : R)` obeys $x \circ (x \circ x) = T(x) (x \circ x) - S(x) x + N(x) 1$ (`mul_mul_self`), and Jordan invertibility is equivalent to `IsUnit (norm R x)` with unique Jordan inverse $N(x)^{-1} x^\#$ (`isJordanInverse_iff_eq_inv_smul_adjoint`, `isJordanInvertible_iff_isUnit_norm`), valid across all characteristics $\ne 2$ (including characteristic `3`).
3. **Compatible-Jordan rank-one idempotents**: when `2` is invertible in `R`, rank-one idempotents satisfy $e \circ e = e \land T(e) = 1 \land S(e) = 0$ (`isRankOneIdempotent_iff_mul_self_eq`, `IsRankOneIdempotent.isIdempotentElem`) and act via $U_e(x) = T(e \circ x) e$ (`quadOp_eq_trace_mul_smul_of_isRankOneIdempotent`).
4. **Degree-$3$ matrix cubic norm (`Matrix (Fin 3) (Fin 3) R`)**: characteristic-free `CubicNorm` instances on `Matrix (Fin 3) (Fin 3) R` and `(Matrix (Fin 3) (Fin 3) R)ˢʸᵐ`, associative envelope identities (`adjugate_fin_three_eq_mul_self_sub`, `freudenthalProd_matrix_apply`, `springerQuadOp_matrix_apply`, `mul_freudenthalProd_matrix_add`, `freudenthalProd_matrix_mul_add`), compatible `IsCubicJordan` structure when `2` is invertible, and `[Nontrivial R]` positive and negative separation witnesses.

**Main declarations**

- `CubicJordan.IsCubicJordan`, `CubicJordan.isCubicJordan_iff`, `CubicJordan.springerMul`, `CubicJordan.mkNonAssocCommRing`, `CubicJordan.mkSMulCommClass`, `CubicJordan.mkIsScalarTower`, `CubicJordan.mkIsCubicJordan`, `CubicJordan.two_smul_mul`, `CubicJordan.mul_eq_springerMul`
- `CubicJordan.mul_self_eq`, `CubicJordan.adjoint_eq_mul_self_sub`, `CubicJordan.trace_mul_eq_traceForm`, `CubicJordan.trace_mul_assoc`, `CubicJordan.mul_adjoint`, `CubicJordan.mul_mul_self`, `CubicJordan.IsCubicJordan.toIsCommJordan`, `CubicJordan.quadOp_eq_springerQuadOp`, `CubicJordan.quadOp_apply_eq`, `CubicJordan.adjoint_quadOp`, `CubicJordan.quadOp_quadOp_adjoint`, `CubicJordan.isJordanInverse_iff_eq_inv_smul_adjoint`, `CubicJordan.isJordanInvertible_iff_isUnit_norm`
- `CubicJordan.isRankOneIdempotent_iff_mul_self_eq`, `CubicJordan.IsRankOneIdempotent.isIdempotentElem`, `CubicJordan.quadOp_eq_trace_mul_smul_of_isRankOneIdempotent`
- `CubicJordan.adjugate_fin_three_eq_mul_self_sub`, `CubicJordan.matrixTraceForm`, `CubicJordan.instCubicNormMatrixFinThree`, `CubicJordan.freudenthalProd_matrix_apply`, `CubicJordan.springerQuadOp_matrix_apply`, `CubicJordan.mul_freudenthalProd_matrix_add`, `CubicJordan.freudenthalProd_matrix_mul_add`, `CubicJordan.symAlgMatrixTraceForm`, `CubicJordan.instCubicNormSymAlgMatrixFinThree`, `CubicJordan.instInvertibleTwoMatrix`, `CubicJordan.instIsCubicJordanSymAlgMatrixFinThree`

**Literature-linked results**

- *theorem, exact match* — Compatible cubic Jordan algebra predicate, Springer multiplication from a cubic norm structure, and 3×3 matrix trace forms. (5 declarations; McCrimmon 1969; McCrimmon 2004)
- *theorem, exact match* — Agreement of Jordan quadratic operators with Springer's quadratic operator, unit-norm invertibility criterion, and rank-one Peirce projection formula. (5 declarations; McCrimmon 1969; McCrimmon 2004)

**Sources**: [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [Jacobson 1968](https://doi.org/10.1090/coll/039), *Structure and Representations of Jordan Algebras*; [McCrimmon 1969](https://doi.org/10.1090/s0002-9947-1969-0238916-9), *The Freudenthal-Springer-Tits constructions of exceptional Jordan algebras*


### Springer--McCrimmon Cubic Norm Structures and Freudenthal White Points

`PaperLib.Algebra.AlbertAlgebra.CubicNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AlbertAlgebra/CubicNorm.lean) · 94 public theorems · 11 definitions · 1,079 lines

Characteristic-free axiomatic theory of Springer--McCrimmon cubic norm structures, Freudenthal cross products, Springer quadratic operators, Zariski-generic polarization over $\mathbb{Q}$-algebras, Freudenthal white points, and characteristic-free rank-one idempotents:

1. **Cubic norm structures (`CubicJordan.CubicNorm`)**: over any commutative ring `R`, a cubic norm structure on a pointed `R`-module `(J, 1)` packages a degree-$3$ norm `norm : J → R`, a quadratic adjoint map `adjoint : J → J`, and a symmetric bilinear trace pairing `traceForm : LinearMap.BilinForm R J` obeying the Freudenthal--McCrimmon basepoint, directional derivative, and iterated adjoint identities without invertibility hypotheses on `2` or `3`.
2. **Polarization, quadratic spur, and Springer quadratic operator**: we construct the symmetric `R`-bilinear Freudenthal cross product `freudenthalProd` (`freudenthalBilin`), the linear `trace`, the quadratic `spur`, associativity `traceForm_freudenthalProd_assoc`, the spur laws `two_mul_spur`, `spur_add`, and `spur_adjoint`, and Springer's quadratic representation `springerQuadOp` satisfying $(U_x(y))^\# = U_{x^\#}(y^\#)$, $U_x(U_{x^\#}(z)) = N(x)^2 z$, and $3 N(U_x(y)) = 3 N(x)^2 N(y)$.
3. **Zariski-generic polarization over $\mathbb{Q}$-algebra domains**: over a torsion-free module over an integral domain `D` carrying `[Algebra ℚ D]`, Euler's identity and $(u^\#)^\# = N(u) u$ imply $N(x^\#) = N(x)^2$ (`domain_norm_adjoint`) and all three polarized cross-product laws (`domain_adjoint_freudenthal_self`, `domain_adjoint_freudenthal_add`, `domain_freudenthal_adjoint_self`), together with universal polynomial-transfer principles (`universal_cubicNorm_identities`, `universal_norm_springerQuadOp`) descending these identities and $N(U_A(B)) = N(A)^2 N(B)$ to arbitrary commutative rings.
4. **Freudenthal white points and rank-one idempotents**: we define `IsFreudenthalPoint` ($x^\# = 0 \land N(x) = 0$) and `IsRankOneIdempotent` ($e^\# = 0 \land T(e) = 1$), proving scalar closure, cross-product stability (`isFreudenthalPoint_freudenthalProd`, `IsFreudenthalPoint.freudenthalProd`), incidence orthogonality (`traceForm_freudenthalProd_self_left`, `traceForm_freudenthalProd_self_right`), and `IsRankOneIdempotent.isFreudenthalPoint` across all characteristics (including `2` and `3`).

**Main declarations**

- `CubicJordan.CubicNorm`, `CubicJordan.norm`, `CubicJordan.adjoint`, `CubicJordan.traceForm`, `CubicJordan.freudenthalProd`, `CubicJordan.freudenthalBilin`, `CubicJordan.trace`, `CubicJordan.spur`, `CubicJordan.springerQuadOp`
- `CubicJordan.traceForm_freudenthalProd_assoc`, `CubicJordan.trace_freudenthalProd`, `CubicJordan.two_mul_spur`, `CubicJordan.spur_add`, `CubicJordan.spur_adjoint`, `CubicJordan.freudenthalProd_adjoint_self`
- `CubicJordan.springerQuadOp_apply_one`, `CubicJordan.springerQuadOp_adjoint_left`, `CubicJordan.adjoint_springerQuadOp`, `CubicJordan.traceForm_springerQuadOp_comm`, `CubicJordan.springerQuadOp_springerQuadOp_adjoint`, `CubicJordan.springerQuadOp_adjoint_springerQuadOp`, `CubicJordan.three_mul_norm_springerQuadOp`
- `CubicJordan.domain_norm_adjoint`, `CubicJordan.domain_adjoint_freudenthal_self`, `CubicJordan.domain_adjoint_freudenthal_add`, `CubicJordan.domain_freudenthal_adjoint_self`, `CubicJordan.universal_cubicNorm_identities`, `CubicJordan.universal_norm_springerQuadOp`
- `CubicJordan.IsFreudenthalPoint`, `CubicJordan.isFreudenthalPoint_freudenthalProd`, `CubicJordan.IsFreudenthalPoint.freudenthalProd`, `CubicJordan.traceForm_freudenthalProd_self_left`, `CubicJordan.traceForm_freudenthalProd_self_right`
- `CubicJordan.IsRankOneIdempotent`, `CubicJordan.IsRankOneIdempotent.isFreudenthalPoint`

**Literature-linked results**

- *theorem, exact match* — Characteristic-free Springer-McCrimmon cubic norm structure, Freudenthal cross product, Springer quadratic operator, Freudenthal white points, and rank-one idempotents. (10 declarations; McCrimmon 1969; McCrimmon 2004)
- *theorem, exact match* — Fundamental adjoint, cross-product, and quadratic-operator identities of cubic norm structures and white-point closure properties. (5 declarations; McCrimmon 1969; McCrimmon 2004)

**Sources**: [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [McCrimmon 1969](https://doi.org/10.1090/s0002-9947-1969-0238916-9), *The Freudenthal-Springer-Tits constructions of exceptional Jordan algebras*


### Special Jordan Algebras and Albert's Exceptionality Theorem

`PaperLib.Algebra.AlbertAlgebra.Exceptionality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AlbertAlgebra/Exceptionality.lean) · 13 public theorems · 5 definitions · 632 lines

Speciality versus exceptionality for commutative Jordan algebras and Albert's 1934 exceptionality theorem for `27`-dimensional `3 × 3` Hermitian octonion Jordan algebras:

1. **Special Jordan algebras (`CommJordan.IsSpecialJordan`)**: over a commutative nonassociative ring `J`, `CommJordan.IsSpecialJordan J` expresses the existence of an associative unital ring `A` with `Invertible (2 : A)` and an injective non-unital ring homomorphism `f : J →ₙ+* Aˢʸᵐ` into its symmetrized Jordan algebra. Speciality pulls back along injective non-unital ring homomorphisms (`IsSpecialJordan.of_injective`) and transfers across ring equivalences (`isSpecialJordan_congr`), and is witnessed positively on `Aˢʸᵐ` (`isSpecialJordan_symAlg`) and on `(Matrix (Fin 3) (Fin 3) R)ˢʸᵐ` (`isSpecialJordan_matrix_symAlg`).
2. **Abstract `3 × 3` Hermitian Peirce-frame obstruction**: `CommJordan.not_injective_nonUnitalRingHom_symAlg_of_peirceFrame` and `CommJordan.not_isSpecialJordan_of_peirceFrame` establish Albert's matrix-unit exceptionality criterion: if a commutative nonassociative ring `J` carries three pairwise orthogonal idempotents `E : Fin 3 → J` and three additive Peirce slots `F : Fin 3 → C →+ J` over a unital nonassociative ring `C` with anti-automorphism involution satisfying the `3 × 3` Hermitian Peirce relations and `∃ x y z : C, F 2 ((x * y) * z - x * (y * z)) ≠ 0`, then no non-unital ring homomorphism `J →ₙ+* Aˢʸᵐ` into any associative ring `A` with `Invertible (2 : A)` can be injective, so `¬ CommJordan.IsSpecialJordan J`.
3. **Exceptionality of split and compact Albert algebras**: instantiating the `3 × 3` Hermitian Peirce frame for both `TauCeti.AlbertAlgebra R` (over Zorn's split octonion algebra `TauCeti.Octonion R`) and `TauCeti.CompactAlbertAlgebra R` (over the Cayley--Dickson octonion algebra `TauCeti.CayleyDickson ℍ[R]`) over every nontrivial commutative ring `R` with `Invertible (2 : R)` establishes that neither Albert algebra embeds into `Aˢʸᵐ`, neither is a special Jordan algebra (`¬ CommJordan.IsSpecialJordan`), and neither admits a ring isomorphism with `Aˢʸᵐ`.

**Main declarations**

- `CommJordan.IsSpecialJordan`, `CommJordan.isSpecialJordan_def`, `CommJordan.isSpecialJordan_iff`, `CommJordan.isSpecialJordan_of_injective_nonUnitalRingHom`, `CommJordan.IsSpecialJordan.of_injective`, `CommJordan.isSpecialJordan_congr`, `CommJordan.isSpecialJordan_symAlg`, `CommJordan.isSpecialJordan_matrix_symAlg`
- `CommJordan.not_injective_nonUnitalRingHom_symAlg_of_peirceFrame`, `CommJordan.not_isSpecialJordan_of_peirceFrame`
- `AlbertAlgebra.not_injective_nonUnitalRingHom_symAlg`, `AlbertAlgebra.not_isSpecialJordan`, `AlbertAlgebra.instIsEmptyRingEquivSymAlg`
- `CompactAlbertAlgebra.not_injective_nonUnitalRingHom_symAlg`, `CompactAlbertAlgebra.not_isSpecialJordan`, `CompactAlbertAlgebra.instIsEmptyRingEquivSymAlg`

**Literature-linked results**

- *theorem, exact match* — Speciality predicate asserting an injective Jordan homomorphism into the symmetrized algebra A⁺ of an associative algebra. (1 declaration; Albert 1934; Jacobson 1968)
- *theorem, exact match* — Speciality of symmetrized associative algebras and Albert's 1934 exceptionality theorem for both split and compact 27-dimensional Albert algebras. (4 declarations; Albert 1934; Jacobson 1968; McCrimmon 2004)

**Sources**: [Jacobson 1968](https://doi.org/10.1090/coll/039), *Structure and Representations of Jordan Algebras*; [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [Albert 1934](https://doi.org/10.2307/1968118), *On a Certain Algebra of Quantum Mechanics*


### Peirce Involution and the Symmetric Pair $\mathfrak{f}_4 = \mathfrak{so}(9) \oplus \Delta_{16}$

`PaperLib.Algebra.AlbertAlgebra.HyperbolicRealForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AlbertAlgebra/HyperbolicRealForm.lean) · 61 public theorems · 17 definitions · 1,314 lines

This module develops the Peirce decomposition, Peirce involution, and symmetric-pair splitting of the derivation Lie algebra of the compact Albert algebra `TauCeti.CompactAlbertAlgebra R` over any commutative ring `R` with `Invertible (2 : R)` (`52 = 36 + 16`):

1. **Peirce decomposition and Peirce involution on `CompactAlbertAlgebra R`**: for the primitive idempotent `E₀ = diagIdempotent R 0`, explicit coordinate characterizations and ranks of `peirceOne` (`dim 1`), `peirceHalf` (`dim 16`), and `peirceZero` (`dim 10`), the `9`-dimensional trace-zero Peirce-`0` subspace `peirceZeroTraceZero` equipped with twice the dot product, and the Jordan ring involution `peirceInvolution` acting as `+1` on `J₁ ⊕ J₀` and `-1` on `J_{1/2}`.
2. **Symmetric pair $\mathfrak{f}_4 = \mathfrak{so}(9) \oplus \Delta_{16}$**: conjugation `conjPeirceInvolution` splits `derivationLieAlgebra R (CompactAlbertAlgebra R)` into the `+1`-subalgebra `fixedSubalgebraPeirce ≃ₗ⁅R⁆ so (Fin 9) R` (`dim 36`) and the `-1`-eigenspace `antiFixedSubmodulePeirce ≃ₗ[R] peirceHalf R E₀` (`dim 16`), establishing finite-freeness and total rank `52`, together with non-degenerate witnesses over `ℝ`.

**Main declarations**

- Peirce decomposition & coordinates: `AlbertAlgebra.isIdempotentElem_diagIdempotent`, `AlbertAlgebra.mem_peirceOne_diagIdempotent_zero_iff`, `AlbertAlgebra.peirceOne_diagIdempotent_zero_eq_span`, `AlbertAlgebra.mem_peirceHalf_diagIdempotent_zero_iff`, `AlbertAlgebra.mem_peirceZero_diagIdempotent_zero_iff`, `AlbertAlgebra.peirceOneEquiv`, `AlbertAlgebra.peirceHalfEquiv`, `AlbertAlgebra.peirceZeroEquiv`, `AlbertAlgebra.finrank_peirceOne_diagIdempotent_zero`, `AlbertAlgebra.finrank_peirceHalf_diagIdempotent_zero`, `AlbertAlgebra.finrank_peirceZero_diagIdempotent_zero`, `AlbertAlgebra.peirceZeroTraceZero`, `AlbertAlgebra.fin9EquivPeirceZeroTraceZero`, `AlbertAlgebra.finrank_peirceZeroTraceZero`, `AlbertAlgebra.traceBilin_fin9EquivPeirceZeroTraceZero`, `AlbertAlgebra.fin9EquivPeirceZeroTraceZero_mul`
- Peirce involution & derivations: `AlbertAlgebra.peirceInvolution`, `AlbertAlgebra.peirceInvolutionLinearEquiv`, `AlbertAlgebra.trace_peirceInvolution`, `AlbertAlgebra.traceBilin_peirceInvolution`, `AlbertAlgebra.det_peirceInvolution`, `AlbertAlgebra.peirceInvolution_eq_self_iff`, `AlbertAlgebra.peirceInvolution_eq_neg_iff`, `AlbertAlgebra.derivation_apply_diagIdempotent_diag_eq_zero`, `AlbertAlgebra.derivation_apply_diagIdempotent_mem_peirceHalf`, `AlbertAlgebra.trace_derivation_apply_eq_zero`, `AlbertAlgebra.traceBilin_derivation_add_eq_zero`
- Symmetric pair `𝔣₄ = 𝔰𝔬(9) ⊕ Δ₁₆`: `AlbertAlgebra.conjPeirceInvolution`, `AlbertAlgebra.fixedSubalgebraPeirce`, `AlbertAlgebra.antiFixedSubmodulePeirce`, `AlbertAlgebra.isSymmetricDecomposition_peirceInvolution`, `AlbertAlgebra.fixedToSoNine`, `AlbertAlgebra.fixedPeirceEquivSoNine`, `AlbertAlgebra.finrank_fixedSubalgebraPeirce`, `AlbertAlgebra.antiFixedEvalIdempotent`, `AlbertAlgebra.antiFixedPeirceEquivPeirceHalf`, `AlbertAlgebra.antiFixedEvalIdempotent_bracket`, `AlbertAlgebra.finrank_antiFixedSubmodulePeirce`, `AlbertAlgebra.finrank_derivationLieAlgebra_compact`, `AlbertAlgebra.finrank_derivationLieAlgebra_compact_real`, `AlbertAlgebra.exists_nondegenerate_symmetricPair_real`

**Literature-linked results**

- *theorem, exact match* — Peirce decomposition and involution on the compact Albert algebra together with the symmetric-pair isomorphisms with so(9) and the 16-dimensional spin module. (8 declarations; Springer & Veldkamp 2000; Baez 2001)
- *theorem, exact match* — Symmetric-pair decomposition of Der(J) and dimension formula 52 = 36 + 16 for the exceptional Lie algebra f₄. (5 declarations; Springer & Veldkamp 2000; Baez 2001)

**Sources**: [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [Jacobson 1968](https://doi.org/10.1090/coll/039), *Structure and Representations of Jordan Algebras*; [Baez 2001](https://doi.org/10.1090/s0273-0979-01-00934-x), *The octonions*


### Jordan Ideals, Simplicity, Centrality, and Real-Form Separation of Albert Algebras

`PaperLib.Algebra.AlbertAlgebra.JordanIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AlbertAlgebra/JordanIdeal.lean) · 63 public theorems · 7 definitions · 963 lines

Ideal classification, simplicity over fields, centrality, and real-form separation for `27`-dimensional `3 × 3` Hermitian octonion Jordan algebras:

1. **Jordan ideals (`CommJordan`)**: over any semiring `R` and non-unital nonassociative `R`-algebra `J`, `CommJordan.IsJordanIdeal` characterizes `R`-submodules absorbing left multiplication by `J`, closed under `⊥`, `⊤`, joins/meets, arbitrary suprema/infima, and `CommJordan.quadOp`, bundled into the complete lattice `CommJordan.JordanIdeal R J`.
2. **Peirce extraction, ideal lattice, simplicity, and centrality**: over commutative rings with `Invertible (2 : R)`, Peirce operators extract diagonal and off-diagonal coordinates in `TauCeti.AlbertAlgebra R` and `TauCeti.CompactAlbertAlgebra R`, yielding `TauCeti.AlbertAlgebra.idealOrderIso : Ideal R ≃o CommJordan.JordanIdeal R (AlbertAlgebra R)`, simplicity of `AlbertAlgebra K` over fields and `CompactAlbertAlgebra K` over linearly ordered fields, proper ideals over `R × R`, and scalar characterizations of `nucleus` and `assocCenter`.
3. **Nilpotents and real-form separation**: `TauCeti.AlbertAlgebra.nilpotentWitness R` is nonzero of square zero over nontrivial rings, refuting `IsFormallyReal (AlbertAlgebra R)` and obstructing injective `AlbertAlgebra R →ₙ+* CompactAlbertAlgebra R` over ordered rings.

**Main declarations**

- `CommJordan`: `IsJordanIdeal`, `isJordanIdeal_iff`, `JordanIdeal`
- `TauCeti.AlbertAlgebra`: `idealMap`, `idealComap`, `idealOrderIso`, `quadOp_diagIdempotent_apply`, `four_smul_diagIdempotent_mul_mul_eq_offDiagSingle`, `eq_bot_or_eq_top_of_isJordanIdeal`, `instIsSimpleOrderJordanIdeal`, `mem_nucleus_iff_exists_eq_smul_one`, `mem_assocCenter_iff_exists_eq_smul_one`, `nilpotentWitness`, `not_isFormallyReal`, `not_injective_nonUnitalRingHom_compactAlbertAlgebra`, `isEmpty_ringEquiv_compactAlbertAlgebra`
- `TauCeti.CompactAlbertAlgebra`: `quadOp_diagIdempotent_apply`, `four_smul_diagIdempotent_mul_mul_eq_offDiagSingle`, `eq_bot_or_eq_top_of_isJordanIdeal`, `instIsSimpleOrderJordanIdeal`, `mem_nucleus_iff_exists_eq_smul_one`, `mem_assocCenter_iff_exists_eq_smul_one`

**Literature-linked results**

- *theorem, exact match* — Jordan ideals of nonassociative algebras, ideal correspondence with base-ring ideals for split Albert algebras, and square-zero nilpotent witness. (6 declarations; Jacobson 1968; Springer & Veldkamp 2000)
- *theorem, exact match* — Centrality and simplicity of compact Albert algebras over fields and separation of split and compact real forms via formal reality. (5 declarations; Jacobson 1968; Springer & Veldkamp 2000)

**Sources**: [Jacobson 1968](https://doi.org/10.1090/coll/039), *Structure and Representations of Jordan Algebras*; [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*


### Split Octonionic Hermitian Model of the Albert Algebra

`PaperLib.Algebra.AlbertAlgebra.SplitHermitian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AlbertAlgebra/SplitHermitian.lean) · 48 public theorems · 12 definitions · 679 lines

Characteristic-free Springer--McCrimmon cubic norm structure, functorial base change, compatible cubic Jordan algebra, universal norm multiplicativity of quadratic operators, and rank-one diagonal frame idempotents on Zorn's split `27`-dimensional octonionic Hermitian space `TauCeti.AlbertAlgebra R` over any commutative ring `R`:

1. **Invariants and functorial base change (`\label{def:albert-split-hermitian-invariants}`)**:
- Coordinatewise functoriality `Octonion.map` (`TauCeti.Octonion R →+* TauCeti.Octonion S`) along any ring homomorphism `φ : R →+* S`, commuting with conjugation, norm, trace, and polar pairing.
- The Freudenthal `AlbertAlgebra.adjoint`, symmetric `R`-bilinear trace pairing `AlbertAlgebra.traceBilin`, and functorial base change `AlbertAlgebra.map` (`TauCeti.AlbertAlgebra R →+ TauCeti.AlbertAlgebra S`) commuting with `1`, scalar multiplication, `det`, `spur`, `trace`, `adjoint`, `traceBilin`, `CubicJordan.freudenthalProd`, and `CubicJordan.springerQuadOp`.
2. **Cubic norm structure instance (`\label{thm:albert-split-hermitian-cubic-norm}`)**:
- Over every commutative ring `R` (including characteristic `2` and `3`), we prove `adjoint (adjoint A) = A.det • A` via the middle Moufang and conjugation-cancellation identities of `TauCeti.Octonion R`, and transfer all remaining `CubicJordan.CubicNorm` axioms from the universal polynomial domain `MvPolynomial (Fin 54) ℤ ↪ MvPolynomial (Fin 54) ℚ`.
3. **Compatible cubic Jordan algebra, invertibility, and universal `det (U_A B)` (`\label{cor:albert-split-hermitian-cubic-jordan}`)**:
- Over every commutative ring `R`, `(CubicJordan.springerQuadOp R A B).det = A.det ^ 2 * B.det`.
- When `Invertible (2 : R)`, `TauCeti.AlbertAlgebra R` satisfies `CubicJordan.IsCubicJordan`, yielding `CommJordan.quadOp R A B = trace (A * B) • A - CubicJordan.freudenthalProd R (adjoint A) B`, `(CommJordan.quadOp R A B).det = A.det ^ 2 * B.det`, and Jordan invertibility iff `IsUnit A.det` with unique inverse `(↑h.unit⁻¹ : R) • adjoint A`.
4. **Rank-one diagonal frame idempotents and separation witnesses (`\label{prop:albert-split-hermitian-rank-one-idempotents}`)**:
- Each `diagIdempotent R i` (`i : Fin 3`) is a rank-one idempotent and Freudenthal white point over any commutative ring `R`, accompanied by `[Nontrivial R]` separation witnesses.

**Main declarations**

- `Octonion.map`, `Octonion.map_conj`, `Octonion.norm_map`, `Octonion.trace_map`, `Octonion.polar_map`
- `AlbertAlgebra.adjoint`, `AlbertAlgebra.traceBilin`, `AlbertAlgebra.map`, `AlbertAlgebra.adjoint_adjoint`, `AlbertAlgebra.instCubicNorm`, `AlbertAlgebra.det_springerQuadOp`
- `AlbertAlgebra.instIsCubicJordan`, `AlbertAlgebra.quadOp_apply_eq`, `AlbertAlgebra.det_quadOp`, `AlbertAlgebra.isJordanInverse_iff_eq_inv_smul_adjoint`, `AlbertAlgebra.isJordanInvertible_iff_isUnit_det`
- `AlbertAlgebra.isRankOneIdempotent_diagIdempotent`, `AlbertAlgebra.isFreudenthalPoint_diagIdempotent`, `AlbertAlgebra.exists_det_eq_zero_and_adjoint_ne_zero`, `AlbertAlgebra.exists_isRankOneIdempotent_and_not_isJordanInvertible`

**Literature-linked results**

- *theorem, exact match* — Functorial split-octonion base change and cubic adjoint, trace bilinear form, and base-change maps on the split Albert algebra. (4 declarations; Springer & Veldkamp 2000; McCrimmon 1969)
- *theorem, exact match* — Cubic norm multiplicativity of quadratic operators, adjoint invertibility criterion, and rank-one diagonal idempotents on the split Albert algebra. (6 declarations; Springer & Veldkamp 2000; McCrimmon 1969)

**Sources**: [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Jacobson 1968](https://doi.org/10.1090/coll/039), *Structure and Representations of Jordan Algebras*; [McCrimmon 1969](https://doi.org/10.1090/s0002-9947-1969-0238916-9), *The Freudenthal-Springer-Tits constructions of exceptional Jordan algebras*


### Tits' First Construction of Cubic Jordan Algebras

`PaperLib.Algebra.AlbertAlgebra.TitsConstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AlbertAlgebra/TitsConstruction.lean) · 63 public theorems · 14 definitions · 987 lines

Characteristic-free formalization of Tits' first construction $J(M_3(R), \mu)$ over $3 \times 3$ matrix algebras, its Springer--McCrimmon cubic norm structure, and its compatible $27$-dimensional unital commutative Jordan algebra structure when $2 \in R^\times$:

1. **Tits' first construction (`CubicJordan.TitsFirstConstruction`)**: over any commutative ring `R` and unit `μ : Rˣ`, `TitsFirstConstruction R μ` models the graded triple module $M_3(R) \oplus M_3(R) \oplus M_3(R)$ with basepoint `1 = ⟨1, 0, 0⟩`, free finite `R`-module structure of rank `27` (`finrank_eq_twentySeven`), cubic norm `titsNorm`, quadratic adjoint `titsAdjoint`, symmetric bilinear trace pairing `titsTraceForm`, and functorial base-change `map`.
2. **Springer--McCrimmon cubic norm (`instCubicNorm`)**: we establish the iterated adjoint identity `(titsAdjoint u).titsAdjoint = titsNorm u • u` directly over every commutative ring `R`, deduce the remaining polarized cubic norm laws universally over the characteristic-zero polynomial domain `MvPolynomial (Bool × Fin 3 × Fin 3 × Fin 3) ℚ` via `CubicJordan.domain_norm_adjoint` / `domain_adjoint_freudenthal_*`, and equip `TitsFirstConstruction R μ` with `CubicNorm R` across all characteristics (including `2` and `3`).
3. **Compatible $27$-dimensional Jordan algebra (`instIsCubicJordan`, `instIsCommJordan`)**: when `Invertible (2 : R)`, Springer's product endows `TitsFirstConstruction R μ` with `NonAssocCommRing`, `IsCubicJordan R`, and `IsCommJordan`, together with the injective zero-grade subalgebra embedding `inlZeroLinearMap` / `inlZeroRingHom` from `(Matrix (Fin 3) (Fin 3) R)ˢʸᵐ`.

**Main declarations**

- `CubicJordan.TitsFirstConstruction`
- `CubicJordan.TitsFirstConstruction`: `addEquivProd`, `linearEquivProd`, `finrank_eq_twentySeven`, `titsNorm`, `titsAdjoint`, `titsTraceForm`, `map`, `titsAdjoint_titsAdjoint`, `instCubicNorm`, `norm_eq_titsNorm`, `adjoint_eq_titsAdjoint`, `traceForm_eq_titsTraceForm`, `trace_apply_eq`, `spur_apply_eq`, `freudenthalProd_apply`, `inlZeroLinearMap`, `instNonAssocCommRing`, `instIsCubicJordan`, `instIsCommJordan`, `inlZeroRingHom`

**Literature-linked results**

- *theorem, exact match* — Characteristic-free Tits first construction J(M₃(R), μ) with its cubic norm, adjoint, trace bilinear form, functorial base change, and degree-0 embedding. (6 declarations; McCrimmon 1969; McCrimmon 2004)
- *theorem, exact match* — Rank 27, functoriality of Tits cubic norm/adjoint, and norm-preserving injective embedding of M₃(R)⁺ into J(M₃(R), μ). (5 declarations; McCrimmon 1969; McCrimmon 2004)

**Sources**: [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [Jacobson 1968](https://doi.org/10.1090/coll/039), *Structure and Representations of Jordan Algebras*; [McCrimmon 1969](https://doi.org/10.1090/s0002-9947-1969-0238916-9), *The Freudenthal-Springer-Tits constructions of exceptional Jordan algebras*


### Parameter Symmetries, Determinant Twisting, and Splitting of Tits Matrix Algebras

`PaperLib.Algebra.AlbertAlgebra.TitsSymmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AlbertAlgebra/TitsSymmetry.lean) · 64 public theorems · 11 definitions · 698 lines

Grading symmetries, pure-grade Jordan invertibility, $\mathrm{GL}_3(R)$ determinant twisting, universal splitting, and isotropic separation witnesses for Tits' first construction `CubicJordan.TitsFirstConstruction R μ`:

1. **$\mathrm{GL}_3(R)$ determinant twisting and universal splitting**: for every invertible matrix `g : Matrix.GeneralLinearGroup (Fin 3) R`, `detTwistEquiv` / `detTwistRingEquiv` establishes $J(M_3(R), \det(g) \mu) \simeq J(M_3(R), \mu)$ via $(a_0, a_1, a_2) \mapsto (a_0, a_1 g, g^{-1} a_2)$, preserving `1`, `norm`, `adjoint`, `traceForm`, `freudenthalProd`, and `springerQuadOp`. Specializing to `splitDiagUnit μ = diag(μ, 1, 1)` yields `splitEquiv` / `splitRingEquiv` ($J(M_3(R), \mu) \simeq J(M_3(R), 1)$ for every unit `μ : Rˣ`).
2. **Cube-scaling and transpose-inversion symmetries**: `cubeScaleEquiv` / `cubeScaleRingEquiv` identifies $J(M_3(R), c^3 \mu) \simeq J(M_3(R), \mu)$ via $(a_0, a_1, a_2) \mapsto (a_0, c a_1, c^{-1} a_2)$, and `invParamEquiv` / `invParamRingEquiv` identifies $J(M_3(R), \mu^{-1}) \simeq J(M_3(R), \mu)$ via $(a_0, a_1, a_2) \mapsto (a_0^{\mathsf{T}}, a_2^{\mathsf{T}}, a_1^{\mathsf{T}})$.
3. **Pure-grade Jordan invertibility and isotropic splitting witnesses**: we prove sharp Jordan invertibility and explicit inverses for pure first-grade `⟨0, a₁, 0⟩` (`⟨0, 0, a₁⁻¹⟩`) and pure second-grade `⟨0, 0, a₂⟩` (`⟨0, a₂⁻¹, 0⟩`) triples, establish the rank-one idempotent `isRankOneIdempotent_single_zero`, and construct the nonzero isotropic vectors `splitIsotropicWitness` and `cubeSplitWitness`.

**Main declarations**

- `CubicJordan.TitsFirstConstruction`: `detTwistEquiv`, `detTwistRingEquiv`, `cubeScaleEquiv`, `cubeScaleRingEquiv`, `invParamEquiv`, `invParamRingEquiv`, `splitDiagUnit`, `splitEquiv`, `splitRingEquiv`, `norm_pureFirst`, `adjoint_pureFirst`, `isJordanInvertible_pureFirst_iff`, `isJordanInverse_pureFirst`, `norm_pureSecond`, `adjoint_pureSecond`, `isJordanInvertible_pureSecond_iff`, `isJordanInverse_pureSecond`, `isRankOneIdempotent_single_zero`, `splitIsotropicWitness`, `cubeSplitWitness`

**Literature-linked results**

- *theorem, exact match* — GL₃(R) determinant-twist, cube-scaling, inverse-parameter, and universal splitting isomorphisms of Tits matrix Jordan algebras. (5 declarations; McCrimmon 1969; McCrimmon 2004)
- *theorem, exact match* — Cubic-norm/adjoint equivariance under parameter twists, universal splitting of J(M₃(R), μ) ≃ J(M₃(R), 1), and isotropic zero-norm witness. (6 declarations; McCrimmon 1969; McCrimmon 2004)

**Sources**: [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [McCrimmon 1969](https://doi.org/10.1090/s0002-9947-1969-0238916-9), *The Freudenthal-Springer-Tits constructions of exceptional Jordan algebras*


