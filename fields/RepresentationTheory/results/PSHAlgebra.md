# PSH Algebra

Area `PaperLib.RepresentationTheory.PSHAlgebra` of DeepMind's PaperLib: 9 modules, 359 public theorems, 103 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 102 | Positive Self-Adjoint Hopf Algebras, Inner Product, and Support Decomposition |
| `GLClassification` | 30 | Zelevinsky Classification and Half-Identity Invariants for $\mathrm{GL}_n(\mathbb{F}_q)$ |
| `GLMackey` | 11 | Mackey Double-Coset Classification and the PSH-Algebra of Finite General Linear Groups |
| `GLMultiplicity` | 13 | Transpose Conjugacy, Parabolic Multiplicities, and Half-Identity Invariants for $\mathrm{GL}_n$ |
| `GLParabolic` | 52 | Parabolic Subgroups, Levi Decompositions, and Harish-Chandra Adjointness for $\mathrm{GL}_n$ |
| `JacobiTrudi` | 23 | Symmetric Polynomials, Jacobi–Trudi Duality, and Hall Orthonormality |
| `SchurElement` | 15 | Cauchy Matrix Pairing, Schur Elements, and Basis Positivity |
| `SinglePrimitive` | 74 | Single-Primitive Square Splitting and Divided-Power Generator Chains |
| `StructureTheorem` | 39 | Pieri's Rule, Global Tensor-Product Structure Theorem, and Adjoint Row-Length Criterion |

### Positive Self-Adjoint Hopf Algebras, Inner Product, and Support Decomposition

`PaperLib.RepresentationTheory.PSHAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PSHAlgebra/Basic.lean) · 102 public theorems · 16 definitions · 1,253 lines

Flags: 2 formalization caveats

Combinatorial foundation for Zelevinsky's theory of positive self-adjoint Hopf (PSH) algebras under standard Lean axioms: abstract PSH-algebra axioms (`RepresentationTheory.PSHAlgebra`), the graded $\mathbb{Z}$-ring `RepresentationTheory.PSHAlgebra.Carrier` with its positive cone, canonical orthonormal inner product, adjoint operator, and universal multiplicative ring homomorphism lift, together with primitive elements acting as derivations and the unique two-factor tensor product decomposition across any partition of primitives.

**Main declarations**

- `RepresentationTheory.PSHAlgebra`, `RepresentationTheory.PSHAlgebra.structConst`, `RepresentationTheory.PSHAlgebra.trivial`, `RepresentationTheory.PSHAlgebra.nontrivial_trivial_carrier`: combinatorial PSH-algebra axioms, graded structure constants, and a concrete witness.
- `RepresentationTheory.PSHAlgebra.Carrier`, `RepresentationTheory.PSHAlgebra.ofBasis`, `RepresentationTheory.PSHAlgebra.IsPos`, `RepresentationTheory.PSHAlgebra.inner`, `RepresentationTheory.PSHAlgebra.adj`, `RepresentationTheory.PSHAlgebra.inner_adj`, `RepresentationTheory.PSHAlgebra.adj_ofBasis_mul`: commutative ring structure, positive cone, orthonormal inner product, adjoint operator, and the master Hopf adjoint multiplication identity.
- `RepresentationTheory.PSHAlgebra.liftRingHom`, `RepresentationTheory.PSHAlgebra.liftRingHom_ofBasis`: universal ring homomorphism `P.Carrier →+* R` extending a multiplicative map on the graded basis.
- `RepresentationTheory.PSHAlgebra.IsPrimitive`, `RepresentationTheory.PSHAlgebra.Primitive`, `RepresentationTheory.PSHAlgebra.not_isPrimitive_unit`, `RepresentationTheory.PSHAlgebra.adj_ofBasis_mul_of_isPrimitive`, `RepresentationTheory.PSHAlgebra.exists_primitive_adj_ne_zero`: primitive (cuspidal) basis elements, their derivation action, and existence of annihilating primitives in positive degree.
- `RepresentationTheory.PSHAlgebra.IsSupportedOn`, `RepresentationTheory.PSHAlgebra.IsPurePrim`, `RepresentationTheory.PSHAlgebra.adj_ofBasis_mul_of_disjoint`, `RepresentationTheory.PSHAlgebra.inner_mul_of_disjoint`, `RepresentationTheory.PSHAlgebra.exists_unique_mul_of_partition`: primitive support sets, disjoint-support factorization, and unique two-factor tensor product decomposition.

**Literature-linked results**

- *theorem, close match* — Commutativity, associativity, orthonormal self-adjointness, derivation property of primitive elements, disjoint-support orthogonality, and unique tensor-product factorization across primitive partitions. (102 declarations; Zelevinsky 1981)

**Sources**: [Zelevinsky 1981](https://doi.org/10.1007/bfb0090287), *Representations of Finite Classical Groups*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*


### Zelevinsky Classification and Half-Identity Invariants for $\mathrm{GL}_n(\mathbb{F}_q)$

`PaperLib.RepresentationTheory.PSHAlgebra.GLClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PSHAlgebra/GLClassification.lean) · 30 public theorems · 8 definitions · 861 lines

Zelevinsky's classification of irreducible representations of the finite general linear groups $\mathrm{GL}_n(\mathbb{F}_q)$ over a finite field $\mathbb{F}_q$ and an algebraically closed field $K$ of characteristic $0$, together with the parabolic-invariants row-length criterion and top-row deletion correspondence, all under standard Lean axioms:

- The trivial $1$-dimensional simple representation class `glTrivClass` in each degree $n$, its identification with `glUnit` in degree $0$, and its parabolic induction multiplicity formula via Harish-Chandra adjointness.
- The degree-$1$ trivial cuspidal primitive `glTrivPrim`, its canonical square splitting `glTrivPrimSplit` selected so that $\beta = \mathbf{1}_2$, and identification of the complete generators `compBasis (glTrivPrimSplit Fq K) k` with `glTrivClass Fq K k`.
- The canonical global primitive splitting family `glPrimSplit` and Zelevinsky's classification bijection `glParamEquiv` (with inverse `glParamOfSimple`) between finitely supported Young-diagram parameters of degree $n$ and `TauCeti.SimpleClasses` of $\mathrm{GL}_n(\mathbb{F}_q)$.
- Zelevinsky's half-identity parabolic invariants criterion `invariants_glLeftParabolic_eq_bot_iff_rowLen_lt`, its morphism-space and dimension corollaries, and the top-row deletion correspondence on `glTrivPrim` parameters.

**Main declarations**

- `RepresentationTheory.PSHAlgebra.glTrivClass`, `RepresentationTheory.PSHAlgebra.glTrivClass_zero`, `RepresentationTheory.PSHAlgebra.glParabolicResTensorUnitIso`, `RepresentationTheory.PSHAlgebra.glMult_glTrivClass`, `RepresentationTheory.PSHAlgebra.glMult_glTrivClass_eq_one_iff`, `RepresentationTheory.PSHAlgebra.glMult_glTrivClass_ne_zero_iff`: trivial simple classes and their parabolic induction multiplicities.
- `RepresentationTheory.PSHAlgebra.isPrimitive_glTrivClass_one`, `RepresentationTheory.PSHAlgebra.not_isPrimitive_glTrivClass_of_two_le`, `RepresentationTheory.PSHAlgebra.glTrivPrim`, `RepresentationTheory.PSHAlgebra.isPurePrim_glTrivClass`, `RepresentationTheory.PSHAlgebra.glTrivPrimSplit`, `RepresentationTheory.PSHAlgebra.glTrivPrimSplit_β`, `RepresentationTheory.PSHAlgebra.compBasis_glTrivPrimSplit`, `RepresentationTheory.PSHAlgebra.compGen_glTrivPrimSplit`: the degree-$1$ trivial cuspidal primitive, its canonical splitting, and complete generator identification.
- `RepresentationTheory.PSHAlgebra.glPrimSplit`, `RepresentationTheory.PSHAlgebra.glPrimSplit_glTrivPrim`, `RepresentationTheory.PSHAlgebra.glPrimSplit_of_ne`, `RepresentationTheory.PSHAlgebra.glParamEquiv`, `RepresentationTheory.PSHAlgebra.glParamOfSimple`, `RepresentationTheory.PSHAlgebra.ofBasis_glParamEquiv`, `RepresentationTheory.PSHAlgebra.ofBasis_glParamOfSimple`: global primitive splittings and Zelevinsky's classification bijection.
- `RepresentationTheory.PSHAlgebra.invariants_glLeftParabolic_eq_bot_iff_rowLen_lt`, `RepresentationTheory.PSHAlgebra.hom_one_glLeftParabolic_subsingleton_iff_rowLen_lt`, `RepresentationTheory.PSHAlgebra.finrank_invariants_glLeftParabolic_eq_zero_iff_rowLen_lt`, `RepresentationTheory.PSHAlgebra.rowLen_zero_glTrivPrim_le_deg`, `RepresentationTheory.PSHAlgebra.deg_update_deleteTopRow_glTrivPrim`, `RepresentationTheory.PSHAlgebra.rowLen_zero_update_deleteTopRow_glTrivPrim_lt`, `RepresentationTheory.PSHAlgebra.existsUnique_param_deleteTopRow_glTrivPrim`: Zelevinsky's half-identity parabolic invariants criterion and top-row deletion correspondence.

**Literature-linked results**

- *theorem, close match* — Levi-unipotent decompositions, Harish-Chandra Frobenius adjointness, Mackey-Hopf compatibility, and Zelevinsky's PSH parametrization of irreducible GL_n(𝔽_q)-representations (GLClassification). (30 declarations; Zelevinsky 1981)

**Sources**: [Zelevinsky 1981](https://doi.org/10.1007/bfb0090287), *Representations of Finite Classical Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*


### Mackey Double-Coset Classification and the PSH-Algebra of Finite General Linear Groups

`PaperLib.RepresentationTheory.PSHAlgebra.GLMackey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PSHAlgebra/GLMackey.lean) · 11 public theorems · 14 definitions · 1,432 lines

Geometric Mackey double-coset classification for two-block parabolic subgroups of $\mathrm{GL}_N(\mathbb{F}_q)$, proof of Zelevinsky's Mackey–Hopf compatibility axiom `glMult_hopf` for Harish-Chandra parabolic induction multiplicities over an algebraically closed field $K$ of characteristic $0$, and assembly of the global positive self-adjoint Hopf algebra `glPSHAlgebra` of finite general linear groups under standard Lean axioms.

**Main declarations**

- `RepresentationTheory.PSHAlgebra.glStdSubspace`, `RepresentationTheory.PSHAlgebra.finrank_glStdSubspace`, `RepresentationTheory.PSHAlgebra.mem_glParabolic_iff_map_glStdSubspace`: standard coordinate subspaces $E_m \le \mathbb{F}_q^N$, their dimension, and identification of $P_{a,b}$ as the stabilizer of $E_a$.
- `RepresentationTheory.PSHAlgebra.glDoubleCosetPerm`, `RepresentationTheory.PSHAlgebra.glDoubleCosetRep`, `RepresentationTheory.PSHAlgebra.finrank_inf_map_glDoubleCosetRep`, `RepresentationTheory.PSHAlgebra.glDoubleCosetEquiv`: explicit four-block permutation representatives $w_k \in \mathrm{GL}_{c+d}(\mathbb{F}_q)$ and bijection between valid subspace intersection dimensions $k \in [\max(0, a - d), \min(a, c)]$ and $(P_{c,d}, P_{a,b})$-double cosets.
- `RepresentationTheory.PSHAlgebra.glMult_hopf`: Mackey–Hopf compatibility identity for `glMult`.
- `RepresentationTheory.PSHAlgebra.glPSHAlgebra`, `RepresentationTheory.PSHAlgebra.glPSHAlgebra_Ω`, `RepresentationTheory.PSHAlgebra.glPSHAlgebra_unit`, `RepresentationTheory.PSHAlgebra.glPSHAlgebra_mult`: the PSH-algebra of finite general linear groups $\bigoplus_{n \ge 0} \mathbb{Z}\,\mathrm{Irr}_K(\mathrm{GL}_n(\mathbb{F}_q))$.

**Literature-linked results**

- *theorem, close match* — Levi-unipotent decompositions, Harish-Chandra Frobenius adjointness, Mackey-Hopf compatibility, and Zelevinsky's PSH parametrization of irreducible GL_n(𝔽_q)-representations (GLMackey). (11 declarations; Zelevinsky 1981)

**Sources**: [Zelevinsky 1981](https://doi.org/10.1007/bfb0090287), *Representations of Finite Classical Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*


### Transpose Conjugacy, Parabolic Multiplicities, and Half-Identity Invariants for $\mathrm{GL}_n$

`PaperLib.RepresentationTheory.PSHAlgebra.GLMultiplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PSHAlgebra/GLMultiplicity.lean) · 13 public theorems · 7 definitions · 1,255 lines

Conjugacy of every matrix in $\mathrm{GL}_n(F)$ to its transpose over an arbitrary field $F$, parabolic induction multiplicities `glMult` on `TauCeti.SimpleClasses`, their unit, commutativity, and associativity laws, and the dimension formula and vanishing criterion for invariants under the left half-identity parabolic subgroup $P_{k, m-k}^{\mathrm{left}}$ over a finite field $\mathbb{F}_q$ and an algebraically closed field $K$ of characteristic $0$, all under standard Lean axioms.

**Main declarations**

- `RepresentationTheory.PSHAlgebra.isConj_glTranspose`, `RepresentationTheory.PSHAlgebra.character_glTranspose`: conjugacy of $g$ and $g^{\mathsf{T}}$ in $\mathrm{GL}_n(F)$ over any field $F$, and invariance of `FDRep` characters under transposition.
- `RepresentationTheory.PSHAlgebra.glMult`, `RepresentationTheory.PSHAlgebra.glUnit`, `RepresentationTheory.PSHAlgebra.unique_glZero`: parabolic induction structure constants on `TauCeti.SimpleClasses` and the unique degree-$0$ irreducible class.
- `RepresentationTheory.PSHAlgebra.character_glParabolicInd`, `RepresentationTheory.PSHAlgebra.character_glParabolicRes`, `RepresentationTheory.PSHAlgebra.character_eq_sum_simpleClasses`, `RepresentationTheory.PSHAlgebra.characterPairing_glParabolicInd`: explicit character formulas for Harish-Chandra induction and restriction, irreducible character decomposition, and Frobenius character pairing.
- `RepresentationTheory.PSHAlgebra.glMult_unit_left`, `RepresentationTheory.PSHAlgebra.glMult_comm`, `RepresentationTheory.PSHAlgebra.glMult_assoc`: left unit, commutativity, and associativity laws for `glMult`.
- `RepresentationTheory.PSHAlgebra.finrank_invariants_glLeftParabolic`, `RepresentationTheory.PSHAlgebra.invariants_glLeftParabolic_eq_bot_iff`: dimension formula and vanishing criterion for invariants under $P_{k, m-k}^{\mathrm{left}}$.

**Literature-linked results**

- *theorem, close match* — Levi-unipotent decompositions, Harish-Chandra Frobenius adjointness, Mackey-Hopf compatibility, and Zelevinsky's PSH parametrization of irreducible GL_n(𝔽_q)-representations (GLMultiplicity). (7 declarations; Zelevinsky 1981)
- *theorem, close match* — Transpose conjugacy in GL_n(F) and character formulas for Harish-Chandra parabolic induction and restriction. (6 declarations; Green 1955)

**Sources**: [Zelevinsky 1981](https://doi.org/10.1007/bfb0090287), *Representations of Finite Classical Groups*; [Green 1955](https://doi.org/10.1090/s0002-9947-1955-0072878-2), *The Characters of the Finite General Linear Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*


### Parabolic Subgroups, Levi Decompositions, and Harish-Chandra Adjointness for $\mathrm{GL}_n$

`PaperLib.RepresentationTheory.PSHAlgebra.GLParabolic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PSHAlgebra/GLParabolic.lean) · 52 public theorems · 20 definitions · 916 lines

Standard two-block parabolic subgroups $P_{a,b} \le \mathrm{GL}_{a+b}(R)$, unipotent radicals $U_{a,b}$, Levi embeddings and projections $\mathrm{GL}_a(R) \times \mathrm{GL}_b(R) \leftrightarrows P_{a,b}$, left half-identity parabolic subgroups $P_{a,b}^{\mathrm{left}}$, finite-ring cardinalities, outer tensor classification on `TauCeti.SimpleClasses`, and Harish-Chandra parabolic induction, restriction, and adjointness on `FDRep` under standard Lean axioms.

**Main declarations**

- `RepresentationTheory.PSHAlgebra.glCast`, `RepresentationTheory.PSHAlgebra.reindexGL`, `RepresentationTheory.PSHAlgebra.glPerm`, `RepresentationTheory.PSHAlgebra.glTranspose`, `RepresentationTheory.PSHAlgebra.upperBlockGL`: dimension casts, reindexing, permutation matrices, transposition, and block upper-triangular constructors on `Matrix.GeneralLinearGroup`.
- `RepresentationTheory.PSHAlgebra.glParabolic`, `RepresentationTheory.PSHAlgebra.glUnipotentRadical`, `RepresentationTheory.PSHAlgebra.glLeviInl`, `RepresentationTheory.PSHAlgebra.glLeviProj`, `RepresentationTheory.PSHAlgebra.glUnipotentEquiv`, `RepresentationTheory.PSHAlgebra.glLeviUnipotentEquiv`, `RepresentationTheory.PSHAlgebra.glLeftParabolic`, `RepresentationTheory.PSHAlgebra.glLeftLeviInl`, `RepresentationTheory.PSHAlgebra.glLeftLeviProj`, `RepresentationTheory.PSHAlgebra.glLeftParabolicEquiv`: standard two-block parabolic subgroups, unipotent radicals, Levi embeddings and projections, semidirect decompositions, and left half-identity parabolic subgroups.
- `RepresentationTheory.PSHAlgebra.card_glUnipotentRadical`, `RepresentationTheory.PSHAlgebra.card_glParabolic`: cardinalities of $U_{a,b}$ and $P_{a,b}$ over a finite commutative ring.
- `RepresentationTheory.PSHAlgebra.outerTensor`, `RepresentationTheory.PSHAlgebra.outerTensorSimpleEquiv`, `RepresentationTheory.PSHAlgebra.glParabolicInd`, `RepresentationTheory.PSHAlgebra.glParabolicRes`, `RepresentationTheory.PSHAlgebra.glParabolicHomEquiv`, `RepresentationTheory.PSHAlgebra.finrank_hom_glParabolicInd`: outer tensor products, irreducible product classification on `TauCeti.SimpleClasses`, Harish-Chandra parabolic induction and restriction, and Harish-Chandra adjointness.

**Literature-linked results**

- *theorem, close match* — Levi-unipotent decompositions, Harish-Chandra Frobenius adjointness, Mackey-Hopf compatibility, and Zelevinsky's PSH parametrization of irreducible GL_n(𝔽_q)-representations (GLParabolic). (52 declarations; Zelevinsky 1981)

**Sources**: [Zelevinsky 1981](https://doi.org/10.1007/bfb0090287), *Representations of Finite Classical Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*


### Symmetric Polynomials, Jacobi–Trudi Duality, and Hall Orthonormality

`PaperLib.RepresentationTheory.PSHAlgebra.JacobiTrudi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PSHAlgebra/JacobiTrudi.lean) · 23 public theorems · 8 definitions · 1,077 lines

Flags: 1 formalization caveat

Algebraic symmetric-function and determinant infrastructure for positive self-adjoint Hopf (PSH) algebras over $\mathbb{Z}$ and arbitrary commutative rings under standard Lean axioms: $0$-$1$ matrix counts with prescribed row and column sums, elementary and complete homogeneous symmetric polynomials in $N$ variables, alternating and Vandermonde determinants, polymorphic sequence Jacobi–Trudi determinants, the Cauchy–Vandermonde Jacobi–Trudi identity, transpose duality over any commutative ring, and Hall inner product orthonormality.

**Main declarations**

- `RepresentationTheory.PSHAlgebra.zeroOneMatrixCount`, `RepresentationTheory.PSHAlgebra.zeroOneMatrixCount_comm`, `RepresentationTheory.PSHAlgebra.zeroOneMatrixCount_zero_left`: count of $r \times s$ binary matrices with prescribed row and column sums, transpose symmetry, and empty row evaluation.
- `RepresentationTheory.PSHAlgebra.elemSymPoly`, `RepresentationTheory.PSHAlgebra.compSymPoly`, `RepresentationTheory.PSHAlgebra.elemSymPoly_one`, `RepresentationTheory.PSHAlgebra.elemSymPoly_of_lt`, `RepresentationTheory.PSHAlgebra.sum_alternating_elemSymPoly_mul_compSymPoly`: elementary and complete homogeneous symmetric polynomials in $N$ variables over $\mathbb{Z}$ and their alternating generating-function identity.
- `RepresentationTheory.PSHAlgebra.altPoly`, `RepresentationTheory.PSHAlgebra.vandermondePoly`, `RepresentationTheory.PSHAlgebra.jacobiTrudi`, `RepresentationTheory.PSHAlgebra.map_jacobiTrudi`, `RepresentationTheory.PSHAlgebra.jacobiTrudi_eq_det_of_le`, `RepresentationTheory.PSHAlgebra.jacobiTrudi_of_colLen_le_one`, `RepresentationTheory.PSHAlgebra.jacobiTrudi_mul_vandermondePoly`: alternating polynomials, polymorphic Jacobi–Trudi determinants over any commutative ring, functoriality, padding invariance, single-row evaluation, and the Cauchy–Vandermonde Jacobi–Trudi theorem.
- `RepresentationTheory.PSHAlgebra.jacobiTrudi_dual`, `RepresentationTheory.PSHAlgebra.coeff_prod_elemSymPoly`, `RepresentationTheory.PSHAlgebra.inner_jacobiTrudi_eq_delta`, `RepresentationTheory.PSHAlgebra.inner_jacobiTrudi_left_eq_delta`: transpose duality and Hall inner product orthonormality.

**Literature-linked results**

- *theorem, close match* — Alternating generating-function identity, Cauchy-Vandermonde Jacobi-Trudi identity, conjugate transpose duality, Gale-Ryser/Kostka expansion coefficients, and Hall orthonormality. (23 declarations; Macdonald 1995)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Zelevinsky 1981](https://doi.org/10.1007/bfb0090287), *Representations of Finite Classical Groups*; [Fulton 1997](https://openalex.org/W1553824818), *Young Tableaux: With Applications to Representation Theory and Geometry*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*


### Cauchy Matrix Pairing, Schur Elements, and Basis Positivity

`PaperLib.RepresentationTheory.PSHAlgebra.SchurElement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PSHAlgebra/SchurElement.lean) · 15 public theorems · 2 definitions · 659 lines

Cauchy $0$-$1$ matrix inner product, Jacobi–Trudi Schur elements, Hall orthonormality, and basis positivity for a single primitive $\rho$ of a positive self-adjoint Hopf (PSH) algebra under standard Lean axioms:

- The Cauchy $0$-$1$ matrix inner product formula $\langle \prod_i e_{\alpha_i}(\rho), \prod_j h_{\beta_j}(\rho) \rangle = M(\alpha, \beta)$ (`inner_prod_elemGen_compGen`).
- Single-primitive Schur elements $w_{\rho, d} \coloneqq J_d(h(\rho))$ (`schurElem`), their transpose duality $w_{\rho, d} = J_{d^{\mathsf{T}}}(e(\rho))$, orientation swap, Hall orthonormality (`inner_schurElem`), and single-row and single-column evaluations (`schurElem_of_colLen_le_one`, `schurElem_of_rowLen_le_one`).
- Positivity realizing every $w_{\rho, d}$ as a genuine pure-$\rho$ basis element (`schurBasis`, `ofBasis_schurBasis`, `isPos_schurElem`).

**Main declarations**

- `RepresentationTheory.PSHAlgebra.inner_prod_elemGen_compGen`: Cauchy $0$-$1$ matrix inner product formula for products of elementary and complete generators.
- `RepresentationTheory.PSHAlgebra.schurElem`, `RepresentationTheory.PSHAlgebra.schurElem_eq_jacobiTrudi_elemGen_transpose`, `RepresentationTheory.PSHAlgebra.schurElem_swap`, `RepresentationTheory.PSHAlgebra.inner_schurElem`, `RepresentationTheory.PSHAlgebra.schurElem_bot`, `RepresentationTheory.PSHAlgebra.schurElem_of_colLen_le_one`, `RepresentationTheory.PSHAlgebra.schurElem_of_rowLen_le_one`: Schur elements, transpose duality, orientation swap, Hall orthonormality, and single-row/column evaluations.
- `RepresentationTheory.PSHAlgebra.exists_isPurePrim_ofBasis_eq_schurElem`, `RepresentationTheory.PSHAlgebra.schurBasis`, `RepresentationTheory.PSHAlgebra.isPurePrim_schurBasis`, `RepresentationTheory.PSHAlgebra.ofBasis_schurBasis`, `RepresentationTheory.PSHAlgebra.eq_schurBasis_of_ofBasis_eq`, `RepresentationTheory.PSHAlgebra.isPos_schurElem`: positivity of Schur elements in the graded pure-$\rho$ basis.

**Literature-linked results**

- *theorem, close match* — Existence/uniqueness of divided-power chains, Cauchy 0-1 pairing, positivity of Schur elements, Pieri branching, Zelevinsky's global tensor-product structure theorem, and adjoint row-length criterion (SchurElement). (15 declarations; Zelevinsky 1981)

**Sources**: [Zelevinsky 1981](https://doi.org/10.1007/bfb0090287), *Representations of Finite Classical Groups*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*


### Single-Primitive Square Splitting and Divided-Power Generator Chains

`PaperLib.RepresentationTheory.PSHAlgebra.SinglePrimitive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PSHAlgebra/SinglePrimitive.lean) · 74 public theorems · 10 definitions · 1,081 lines

Zelevinsky's generator-chain theory for the subalgebra attached to a single primitive element $\rho$ of a positive self-adjoint Hopf (PSH) algebra under standard Lean axioms:

- Pure-primitive degree divisibility (`dvd_deg_of_isPurePrim`) and canonical square splitting $e_\rho^2 = e_\alpha + e_\beta$ into two distinct pure-$\rho$ basis elements of degree $2 \deg(\rho)$, bundled as an ordered orientation `PrimSplit`.
- Existence and uniqueness of the elementary and complete divided-power generator chains $e_k(\rho)$ (`elemGen`) and $h_k(\rho)$ (`compGen`) associated to any ordered splitting $(\alpha, \beta)$, together with their adjoint shift formulas, cross-vanishing in degree $a \ge 2$, and divided-power Hopf comultiplication laws.
- The alternating generating-function identity $\sum_{i=0}^{n} (-1)^i e_i(\rho) h_{n-i}(\rho) = \delta_{n, 0} \cdot 1$.

**Main declarations**

- `RepresentationTheory.PSHAlgebra.dvd_deg_of_isPurePrim`, `RepresentationTheory.PSHAlgebra.adj_ne_zero_of_isPurePrim`: every pure-$\rho$ basis element has degree divisible by $\deg(\rho)$ and nonzero $\mathrm{adj}(e_\rho)$-image in positive degree.
- `RepresentationTheory.PSHAlgebra.IsPrimSplit`, `RepresentationTheory.PSHAlgebra.isPrimSplit_of_sq_eq`, `RepresentationTheory.PSHAlgebra.exists_isPrimSplit`, `RepresentationTheory.PSHAlgebra.PrimSplit`, `RepresentationTheory.PSHAlgebra.PrimSplit.swap`, `RepresentationTheory.PSHAlgebra.PrimSplit.ofSqEq`, `RepresentationTheory.PSHAlgebra.defaultPrimSplit`: canonical square splitting $e_\rho^2 = e_\alpha + e_\beta$ and bundled ordered splittings.
- `RepresentationTheory.PSHAlgebra.elemBasis`, `RepresentationTheory.PSHAlgebra.compBasis`, `RepresentationTheory.PSHAlgebra.elemGen`, `RepresentationTheory.PSHAlgebra.compGen`, `RepresentationTheory.PSHAlgebra.eq_elemBasis_of_isPurePrim`, `RepresentationTheory.PSHAlgebra.eq_compBasis_of_isPurePrim`, `RepresentationTheory.PSHAlgebra.eq_elemGen_of_isPurePrim`, `RepresentationTheory.PSHAlgebra.eq_compGen_of_isPurePrim`, `RepresentationTheory.PSHAlgebra.existsUnique_elemBasis_chain`, `RepresentationTheory.PSHAlgebra.existsUnique_compBasis_chain`: elementary and complete generator chains and their uniqueness characterizations.
- `RepresentationTheory.PSHAlgebra.adj_elemGen_elemGen`, `RepresentationTheory.PSHAlgebra.adj_compGen_compGen`, `RepresentationTheory.PSHAlgebra.adj_elemGen_compGen_of_two_le`, `RepresentationTheory.PSHAlgebra.adj_compGen_elemGen_of_two_le`, `RepresentationTheory.PSHAlgebra.adj_elemGen_mul`, `RepresentationTheory.PSHAlgebra.adj_compGen_mul`, `RepresentationTheory.PSHAlgebra.sum_alternating_elemGen_mul_compGen`: divided-power adjoint action, Hopf comultiplication, and alternating generating-function identity.

**Literature-linked results**

- *theorem, close match* — Existence/uniqueness of divided-power chains, Cauchy 0-1 pairing, positivity of Schur elements, Pieri branching, Zelevinsky's global tensor-product structure theorem, and adjoint row-length criterion (SinglePrimitive). (74 declarations; Zelevinsky 1981)

**Sources**: [Zelevinsky 1981](https://doi.org/10.1007/bfb0090287), *Representations of Finite Classical Groups*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*


### Pieri's Rule, Global Tensor-Product Structure Theorem, and Adjoint Row-Length Criterion

`PaperLib.RepresentationTheory.PSHAlgebra.StructureTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/PSHAlgebra/StructureTheorem.lean) · 39 public theorems · 18 definitions · 1,471 lines

Zelevinsky's classification of positive self-adjoint Hopf (PSH) algebras and adjoint row-length vanishing criterion under standard Lean axioms:

- Pieri's rule (`mul_ofBasis_schurElem`) and its adjoint (`adj_ofBasis_schurElem`) on Schur elements, together with the single-primitive bijection `schurBasisEquiv` identifying Young diagrams with all pure-$\rho$ basis elements of $P$.
- Finitely supported Young-diagram parameters `Param`, weighted degree `Param.deg`, factorwise erasure `Param.erase`, carrier evaluation `Param.evalCarrier`, and the global tensor-product bijection `paramEquiv` identifying `{lam : P.Param // lam.deg = n}` with `P.Ω n`.
- Top-row deletion `deleteTopRow` on Young diagrams and Zelevinsky's adjoint row-length theorem: $\mathrm{adj}(h_{d_0}(\rho))(w_{\rho, d}) = w_{\rho, \overline{d}}$ (`adj_compGen_rowLen_zero_schurElem`), $\mathrm{adj}(h_k(\rho))(w_{\rho, d}) = 0 \iff d_0 < k$ (`adj_compGen_schurElem_eq_zero_iff`), and the global factorwise adjoint formula and vanishing criterion (`adj_compGen_evalCarrier`, `adj_compGen_evalCarrier_eq_zero_iff`).

**Main declarations**

- `RepresentationTheory.PSHAlgebra.outerCorners`, `RepresentationTheory.PSHAlgebra.innerCorners`, `RepresentationTheory.PSHAlgebra.mul_ofBasis_schurElem`, `RepresentationTheory.PSHAlgebra.adj_ofBasis_schurElem`, `RepresentationTheory.PSHAlgebra.schurBasisEquiv`: outer and inner corner extensions/erasures, Pieri's rule, and the single-primitive bijection between Young diagrams and pure-$\rho$ basis elements.
- `RepresentationTheory.PSHAlgebra.Param`, `RepresentationTheory.PSHAlgebra.Param.support`, `RepresentationTheory.PSHAlgebra.Param.deg`, `RepresentationTheory.PSHAlgebra.Param.erase`, `RepresentationTheory.PSHAlgebra.Param.evalCarrier`, `RepresentationTheory.PSHAlgebra.paramEquiv`, `RepresentationTheory.PSHAlgebra.ofBasis_paramEquiv`: finitely supported Young-diagram parameters and the global tensor-product structure theorem.
- `RepresentationTheory.PSHAlgebra.deleteTopRow`, `RepresentationTheory.PSHAlgebra.rowLen_deleteTopRow`, `RepresentationTheory.PSHAlgebra.card_deleteTopRow`, `RepresentationTheory.PSHAlgebra.adj_compGen_rowLen_zero_schurElem`, `RepresentationTheory.PSHAlgebra.adj_compGen_schurElem_eq_zero_iff`, `RepresentationTheory.PSHAlgebra.adj_compGen_evalCarrier`, `RepresentationTheory.PSHAlgebra.adj_compGen_evalCarrier_eq_zero_iff`: top-row deletion and Zelevinsky's single-primitive and global adjoint row-length criteria.

**Literature-linked results**

- *theorem, close match* — Existence/uniqueness of divided-power chains, Cauchy 0-1 pairing, positivity of Schur elements, Pieri branching, Zelevinsky's global tensor-product structure theorem, and adjoint row-length criterion (StructureTheorem). (39 declarations; Zelevinsky 1981)

**Sources**: [Zelevinsky 1981](https://doi.org/10.1007/bfb0090287), *Representations of Finite Classical Groups*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*


