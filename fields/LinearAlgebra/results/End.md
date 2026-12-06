# End

Area `PaperLib.LinearAlgebra.End` of DeepMind's PaperLib: 11 modules, 442 public theorems, 47 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Cyclic` | 87 | Krylov Submodules, Cyclic Endomorphisms, and Polynomial Centralizers |
| `CyclicKernel` | 17 | Primary Kernel Decomposition and Cyclic Nullspace Dimension Formulas |
| `LocallyFinite` | 65 | Locally Finite and Weakly Locally Finite Sets of Endomorphisms |
| `LocallyFiniteCriteria` | 24 | Krylov, Algebraic Closure, and Polynomial Criteria for Locally Finite Endomorphisms |
| `LocallyNilpotent` | 59 | Locally Nilpotent Endomorphisms, Commuting Perturbations, and Pointwise Logarithms |
| `LocallyNilpotentSet` | 25 | Locally Nilpotent Sets of Endomorphisms and Separation Witnesses |
| `ProductAutSum` | 15 | Endomorphisms of Finite Direct Powers as Sums of Three Automorphisms |
| `Projective` | 41 | Projective Determinant, Reversed Characteristic Polynomial, and Split Extensions |
| `RankOne` | 37 | Rank-One Endomorphisms and Perturbations of the Identity |
| `RelativeMinpoly` | 25 | Relative Minimal Polynomial of a Linear Endomorphism at a Vector |
| `SimpleMap` | 47 | Simple Subspace Linear Maps and Prescribed-Characteristic-Polynomial Extensions |

### Krylov Submodules, Cyclic Endomorphisms, and Polynomial Centralizers

`PaperLib.LinearAlgebra.End.Cyclic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/End/Cyclic.lean) · 87 public theorems · 10 definitions · 980 lines

Given a linear endomorphism $f \in \mathrm{End}_R(M)$ of an $R$-module $M$ and a vector $v \in M$, the orbit $\{f^n(v) \mid n \in \mathbb{N}\}$ spans the Krylov orbit submodule $K_f(v) \le M$. Over a commutative semiring $R$, $K_f(v)$ coincides with the image of the polynomial evaluation map $\mathrm{ev}_{f, v} : R[X] \to M$, $p \mapsto p(f)(v)$, and over a commutative ring $R$ it is canonically isomorphic to $R[X] / \mathrm{Ann}_{R[X]}(v)$ while truncating to the first $\deg(q)$ iterates whenever $q(f)(v) = 0$ for a monic polynomial $q \in R[X]$.

**Main declarations**

- `Module.End.krylovSubmodule`, `Module.End.krylovEval`, `Module.End.IsCyclicVector`, `Module.End.IsCyclicEnd`: Krylov orbit submodules, polynomial evaluation maps, cyclic vectors, and cyclic endomorphisms.
- `Module.End.range_krylovEval`, `Module.End.krylovSubmodule_mem_invtSubmodule`, `Module.End.krylovSubmodule_le_iff_mem`: polynomial image characterization and universal property as the least $f$-invariant submodule containing $v$.
- `Module.End.map_krylovSubmodule_of_intertwine`, `Module.End.IsCyclicVector.map_of_surjective`, `Module.End.IsCyclicEnd.of_surjective_intertwine`, `Module.End.map_krylovSubmodule_conj`, `LinearEquiv.isCyclicVector_conj_iff`, `LinearEquiv.isCyclicEnd_conj_iff`: functoriality under intertwiners and linear equivalences.
- `Module.End.krylovAnnihilator`, `Module.End.krylovQuotientEquiv`, `Module.End.IsCyclicVector.krylovAnnihilator_eq_ker_aeval`, `Module.End.krylovSubmodule_eq_span_fin_of_aeval_eq_zero`: polynomial annihilator ideal, first isomorphism presentation $R[X] / \ker(\mathrm{ev}_{f, v}) \simeq_R K_f(v)$, and monic polynomial truncation.
- `Module.End.IsCyclicVector.adjoinRootEquiv`, `Module.End.IsCyclicVector.aevalQuotientEquiv`, `Module.End.IsCyclicVector.krylovBasis`, `Module.End.isCyclicEnd_tfae`, `Module.End.isCyclicEnd_iff_natDegree_minpoly_eq_finrank`, `Module.End.isCyclicEnd_iff_minpoly_eq_charpoly`, `Module.End.natDegree_minpoly_eq_finrank_iff_minpoly_eq_charpoly`: `AdjoinRoot` and `K[X]`-module presentations, Krylov basis, and 4-way cyclicity equivalence over fields.
- `Module.End.IsCyclicEnd.centralizer_eq_adjoin`, `Module.End.IsCyclicEnd.commute_iff_mem_adjoin`, `Module.End.finrank_adjoin_eq_natDegree_minpoly`, `Module.End.IsCyclicEnd.finrank_centralizer_eq_finrank`: polynomial centralizer theorem and dimension formulas.
- `Module.End.quarterTurn`, `Module.End.isCyclicVector_quarterTurn`, `Module.End.isCyclicEnd_quarterTurn`, `Module.End.charpoly_quarterTurn`, `Module.End.minpoly_quarterTurn`, `Module.End.finrank_centralizer_quarterTurn`, `Module.End.not_isCyclicEnd_one_prod`, `Module.End.not_isCyclicVector_one_prod`, `Module.End.minpoly_one_prod`, `Module.End.charpoly_one_prod`, `Module.End.finrank_centralizer_one_prod`: concrete separation witnesses on $K \times K$ contrasting the cyclic quarter-turn rotation with the identity map.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*; [Kaplansky 1949](https://doi.org/10.1090/s0002-9947-1949-0031470-3), *Elementary Divisors and Modules*


### Primary Kernel Decomposition and Cyclic Nullspace Dimension Formulas

`PaperLib.LinearAlgebra.End.CyclicKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/End/CyclicKernel.lean) · 17 public theorems · 2 definitions · 407 lines

Given an endomorphism $A \in \mathrm{End}_R(M)$ of a module $M$ over a commutative ring $R$, pairwise coprime polynomials $f_i \in R[X]$ indexed by a finite set $s$ split the kernel of $\bigl(\prod_{i \in s} f_i\bigr)(A)$ as an internal direct sum $\bigoplus_{i \in s} \ker(f_i(A))$ without assuming cyclicity or finite dimensionality. In particular, every element of $\ker\bigl(\bigl(\prod_{i \in s} f_i\bigr)(A)\bigr)$ decomposes uniquely as a sum of vectors in $\ker(f_i(A))$, yielding an explicit $R$-linear equivalence `Module.End.kerAevalProdEquivPi`.

**Main declarations**

- `Module.End.ker_aeval_mul_eq_sup_of_isCoprime`, `Module.End.ker_aeval_prod_eq_biSup_of_pairwise_isCoprime`, `Module.End.supIndep_ker_aeval_of_pairwise_isCoprime`, `Module.End.iSupIndep_ker_aeval_of_pairwise_isCoprime`: primary kernel decomposition and supremum independence for pairwise coprime polynomial families over any commutative ring.
- `Module.End.exists_sum_mem_ker_aeval_of_mem_ker_aeval_prod`, `Module.End.eq_of_sum_mem_ker_aeval_eq`, `Module.End.kerAevalProdEquivPi`, `Module.End.kerAevalProdEquivPi_symm_apply`, `Module.End.sum_kerAevalProdEquivPi_apply`, `Module.End.kerAevalProdEquivPi_eq_iff`: existence, uniqueness, and canonical $R$-linear equivalence for coprime kernel decompositions.
- `Module.End.IsCyclicEnd.ker_aeval_eq_range_aeval_of_mul_eq_minpoly`, `Module.End.IsCyclicEnd.finrank_ker_aeval_eq_natDegree`, `Module.End.finrank_ker_aeval_eq_natDegree_of_minpoly_eq_charpoly`, `Module.End.IsCyclicEnd.finrank_range_aeval_eq_natDegree`, `Module.End.IsCyclicEnd.finrank_compl_ker_aeval_add`, `Module.End.IsCyclicEnd.finrank_compl_ker_aeval`: exact kernel-image duality and nullspace dimension formulas for divisors of the minimal polynomial of a cyclic endomorphism over a field.
- `Module.End.finrank_ker_aeval_prodShift_X`, `Module.End.finrank_ker_aeval_one_prod_X_sub_one`: non-vacuity and sharpness separation witnesses on $F \times F$.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*


### Locally Finite and Weakly Locally Finite Sets of Endomorphisms

`PaperLib.LinearAlgebra.End.LocallyFinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/End/LocallyFinite.lean) · 65 public theorems · 4 definitions · 958 lines

Given a module $V$ over a semiring or commutative ring $R$, a subset $\Delta \subseteq \mathrm{End}_R(V)$ is *locally finite* (`Module.End.IsLocallyFiniteSet`) if every $x \in V$ belongs to a finitely generated $R$-submodule $U \le V$ invariant under all $F \in \Delta$, and *weakly locally finite* (`Module.End.IsWeaklyLocallyFiniteSet`) if every finite subset of $\Delta$ is locally finite. The elements lying in some finitely generated $\Delta$-invariant submodule form the submodule `Module.End.locfinSubmodule`. Over a Noetherian commutative ring, these notions bridge to `PaperLib.Module.IsLocallyFiniteAction` and `TauCeti.IsLocallyFiniteModule`, are preserved under spans, associative subalgebras, Lie subalgebras, and directed unions, and satisfy the bracket insertion criterion (`Module.End.IsLocallyFiniteSet.insert_of_lie_mem`).

**Main declarations**

- `Module.End.IsLocallyFiniteSet`, `Module.End.IsLocallyFinite`, `Module.End.locfinSubmodule`, `Module.End.IsWeaklyLocallyFiniteSet`: locally finite sets, locally finite elements, the locally finite submodule, and weakly locally finite sets, with Noetherian bridges to `PaperLib.Module.IsMonoidFinite`, `PaperLib.LinearMap.IsEndoFinite`, and `TauCeti.IsLocallyFiniteModule`.
- `LinearEquiv.isLocallyFiniteSet_conjRingEquiv_iff`, `LinearEquiv.isWeaklyLocallyFiniteSet_conjRingEquiv_iff`, `LinearEquiv.isLocallyFiniteSet_conj_iff`, `LinearEquiv.isWeaklyLocallyFiniteSet_conj_iff`: invariance of local finiteness and weak local finiteness under conjugation.
- `Module.End.IsLocallyFiniteSet.span`, `Module.End.IsLocallyFiniteSet.nonUnitalAdjoin`, `Module.End.IsLocallyFiniteSet.adjoin`, `Module.End.IsLocallyFiniteSet.lieSpan`, `Module.End.IsWeaklyLocallyFiniteSet.span`, `Module.End.IsWeaklyLocallyFiniteSet.nonUnitalAdjoin`, `Module.End.IsWeaklyLocallyFiniteSet.adjoin`, `Module.End.IsWeaklyLocallyFiniteSet.lieSpan`: invariance of local finiteness and weak local finiteness under linear spans, non-unital and unital associative subalgebras, and Lie subalgebras.
- `Module.End.isWeaklyLocallyFiniteSet_sUnion_of_directedOn`, `Module.End.isWeaklyLocallyFiniteSet_sUnion_of_isChain`: directed and chain unions of weakly locally finite sets.
- `Module.End.IsLocallyFiniteSet.insert_of_sub_comm_mem`, `Module.End.IsLocallyFiniteSet.insert_of_lie_mem`: adjoining a locally finite endomorphism $T$ satisfying $[T, \Delta] \subseteq \Delta$ to a locally finite set $\Delta$.
- `Module.End.isLocallyFinite_derivative_ratPoly`, `Module.End.not_isLocallyFinite_mulLeft_X_ratPoly`: concrete positive and negative local-finiteness witnesses on $\mathbb{Q}[X]$.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Krylov, Algebraic Closure, and Polynomial Criteria for Locally Finite Endomorphisms

`PaperLib.LinearAlgebra.End.LocallyFiniteCriteria` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/End/LocallyFiniteCriteria.lean) · 24 public theorems · 0 definitions · 492 lines

This module develops Krylov-orbit, algebraic-closure, annihilating-polynomial, scalar-extension, and polynomial-operator criteria for locally finite endomorphisms `Module.End.IsLocallyFinite`:

- **Krylov-orbit and nilpotency criteria**: `Module.End.isLocallyFinite_of_forall_finite_krylovSubmodule`, `Module.End.isLocallyFinite_iff_forall_finite_krylovSubmodule`, and `Module.End.IsLocallyNilpotent.isLocallyFinite`.
- **Intertwiner, quotient, restriction, and commuting-pair closure**: `Module.End.IsLocallyFinite.of_surjective_intertwine`, `Module.End.IsLocallyFinite.mapQ`, `Module.End.exists_finite_invtSubmodule_mem_pair`, `Module.End.isLocallyFinite_of_finite`, `Module.End.isLocallyFinite_iff_exists_invtSubmodule_finite`, `Module.End.IsLocallyFinite.restrict`, `Module.End.IsLocallyFinite.pow`, `Module.End.IsLocallyFinite.smul`, `Module.End.IsLocallyFinite.neg`, `Module.End.isLocallyFinite_neg_iff`, `Module.End.IsLocallyFinite.add`, `Module.End.IsLocallyFinite.sub`, `Module.End.IsLocallyFinite.mul_left`, `Module.End.IsLocallyFinite.mul_right`, and `Module.End.IsLocallyFinite.prodMap`.
- **Field annihilator criteria, scalar extension, and polynomial witnesses**: `Module.End.isLocallyFinite_iff_exists_monic_aeval_apply_eq_zero`, `Module.End.isLocallyFinite_iff_exists_ne_zero_aeval_apply_eq_zero`, `Module.End.IsLocallyFinite.baseChange`, `Polynomial.isLocallyFinite_derivative'`, `Polynomial.isLocallyFinite_euler`, and `Polynomial.not_isLocallyFinite_mul_X`.

**Public declarations** (extracted from source; the module docstring lists none)

`isLocallyFinite_of_forall_finite_krylovSubmodule`, `IsLocallyNilpotent.isLocallyFinite`, `IsLocallyFinite.of_surjective_intertwine`, `IsLocallyFinite.mapQ`, `isLocallyFinite_iff_forall_finite_krylovSubmodule`, `isLocallyFinite_of_finite`, `isLocallyFinite_iff_exists_invtSubmodule_finite`, `IsLocallyFinite.restrict`, `exists_finite_invtSubmodule_mem_pair`, `IsLocallyFinite.pow`, `IsLocallyFinite.smul`, `IsLocallyFinite.neg`, `isLocallyFinite_neg_iff`, `IsLocallyFinite.add`, `IsLocallyFinite.sub`, `IsLocallyFinite.mul_left`, `IsLocallyFinite.mul_right`, `IsLocallyFinite.prodMap`, `isLocallyFinite_iff_exists_monic_aeval_apply_eq_zero`, `isLocallyFinite_iff_exists_ne_zero_aeval_apply_eq_zero`, `IsLocallyFinite.baseChange`, `isLocallyFinite_derivative'`, `isLocallyFinite_euler`, `not_isLocallyFinite_mul_X`

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Locally Nilpotent Endomorphisms, Commuting Perturbations, and Pointwise Logarithms

`PaperLib.LinearAlgebra.End.LocallyNilpotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/End/LocallyNilpotent.lean) · 59 public theorems · 8 definitions · 1,206 lines

An endomorphism $f \in \mathrm{End}_R(M)$ of a module $M$ over a semiring $R$ is *locally nilpotent* if every vector $x \in M$ is annihilated by some finite power $f^n(x) = 0$, equivalently $\bigsqcup_{n \in \mathbb{N}} \ker(f^n) = \top$. When $M$ is an additive group, an endomorphism $u \in \mathrm{End}_R(M)$ is *locally unipotent* if $u - 1$ is locally nilpotent. Building on TauCeti's `Module.End.locallyNilpotentExp`, `Module.End.isUnit_one_add_of_forall_exists_pow_apply_eq_zero`, and `IsNilpotent.log`, this module develops closure and functoriality properties, commuting invertible perturbations with pointwise Neumann series, the pointwise logarithm and exponential–logarithm bijection, filtration kernel and range preservation, and the infinite-dimensional derivative witness on $\mathbb{Q}[X]$.

**Main declarations**

- `Module.End.IsLocallyNilpotent`, `Module.End.isLocallyNilpotent_iff_iSup_ker_eq_top`, `Module.End.IsLocallyUnipotent`, `Module.End.isLocallyNilpotent_iff_isNilpotent`, `Module.End.IsLocallyNilpotent.add`, `Module.End.IsLocallyNilpotent.mul_left`, `Module.End.IsLocallyNilpotent.restrict`, `Module.End.IsLocallyNilpotent.mapQ`, `LinearEquiv.isLocallyNilpotent_conj_iff`, `Module.End.IsLocallyNilpotent.prodMap`, `DirectSum.isLocallyNilpotent_lmap_iff`, `Module.End.jointNilpotentSubmodule`: predicates, closure, functoriality, and finitely generated jointly invariant reduction.
- `LinearEquiv.subOfCommuteIsLocallyNilpotent`, `LinearEquiv.subOfCommuteIsLocallyNilpotent_symm_apply_eq_sum`, `LinearEquiv.addOfCommuteIsLocallyNilpotent`, `LinearEquiv.addOfCommuteIsLocallyNilpotent_symm_apply_eq_sum`: commuting invertible-minus- and invertible-plus-locally-nilpotent perturbations with finite Neumann series inverses.
- `Module.End.locallyNilpotentLog`, `Module.End.locallyNilpotentLog_apply_eq_sum`, `Module.End.locallyNilpotentLog_one_sub_apply_eq_sum`, `Module.End.locallyNilpotentExpEquiv`, `Module.End.locallyNilpotentExp_add`, `Module.End.locallyNilpotentLog_mul`, `Module.End.ker_pow_locallyNilpotentExp_sub_one`, `Module.End.ker_pow_locallyNilpotentLog`, `Module.End.range_locallyNilpotentExp_sub_one`, `Module.End.range_one_sub_locallyNilpotentExp`, `Module.End.range_locallyNilpotentLog`, `Polynomial.isLocallyNilpotent_derivative'`, `Polynomial.not_isNilpotent_derivative'`, `Polynomial.locallyNilpotentExp_derivative'_apply`: pointwise logarithm, bijection, commuting laws, kernel/range preservation, and $\mathbb{Q}[X]$ derivative witness.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Locally Nilpotent Sets of Endomorphisms and Separation Witnesses

`PaperLib.LinearAlgebra.End.LocallyNilpotentSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/End/LocallyNilpotentSet.lean) · 25 public theorems · 8 definitions · 872 lines

Given a module $V$ over a semiring or commutative ring $R$, a subset $\Delta \subseteq \mathrm{End}_R(V)$ is *locally nilpotent* (`Module.End.IsLocallyNilpotentSet`) if for every $x \in V$ and every infinite sequence $(D_i)_{i \in \mathbb{N}}$ in $\Delta$, some $(D_{n-1} \circ \cdots \circ D_0)(x)$ vanishes, and *uniformly locally nilpotent* (`Module.End.IsUniformlyLocallyNilpotentSet`) if every $x \in V$ is annihilated by all words in $\Delta$ of some uniform positive length. By König's lemma, these two properties coincide on finite sets (`Module.End.IsLocallyNilpotentSet.isUniformlyLocallyNilpotentSet_of_finite`), implying that every locally nilpotent set is weakly locally finite and every finitely generated locally nilpotent Lie subalgebra is locally finite.

**Main declarations**

- `Module.End.prefixWord`, `Module.End.IsLocallyNilpotentSet`, `Module.End.IsUniformlyLocallyNilpotentSet`, `Module.End.isUniformlyLocallyNilpotentSet_iff_iSup_wordKer_eq_top`: prefix word products, locally nilpotent and uniformly locally nilpotent endomorphism sets, and exhaustion by `Module.End.wordKer`.
- `Module.End.IsLocallyNilpotentSet.isUniformlyLocallyNilpotentSet_of_finite`, `Module.End.IsUniformlyLocallyNilpotentSet.isLocallyFiniteSet_of_finite`, `Module.End.IsLocallyNilpotentSet.isLocallyFiniteSet_of_finite`, `Module.End.IsLocallyNilpotentSet.isWeaklyLocallyFiniteSet`, `Module.End.IsLocallyNilpotentSet.isLocallyFiniteSet_lieSpan_of_finite`: König/Daigle uniformity theorem and local finiteness of finitely generated locally nilpotent Lie subalgebras.
- `Module.End.not_isLocallyFiniteSet_involutionsPair`, `Module.End.nilBlockOp`, `Module.End.isLocallyNilpotentSet_nilBlockOp`, `Module.End.isWeaklyLocallyFiniteSet_nilBlockOp`, `Module.End.not_isUniformlyLocallyNilpotentSet_nilBlockOp`, `Module.End.not_isLocallyFiniteSet_nilBlockOp`: explicit separation witnesses distinguishing local finiteness, weak local finiteness, local nilpotency, and uniform local nilpotency.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Endomorphisms of Finite Direct Powers as Sums of Three Automorphisms

`PaperLib.LinearAlgebra.End.ProductAutSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/End/ProductAutSum.lean) · 15 public theorems · 3 definitions · 297 lines

For any additive abelian group `G`, the endomorphism ring `AddMonoid.End (G × G)` is canonically isomorphic as a ring to `Matrix (Fin 2) (Fin 2) (AddMonoid.End G)`, and more generally `AddMonoid.End (Fin n → G)` is canonically isomorphic to `Matrix (Fin n) (Fin n) (AddMonoid.End G)`. Combining these ring equivalences with Henriksen's three-unit matrix decomposition (`PaperLib.LinearAlgebra.Matrix.ThreeUnitSum`) shows that every endomorphism of `G × G` (and every endomorphism of `Fin n → G` for `2 ≤ n`) is a sum of three automorphisms.

**Main declarations**

- `AddMonoid.End.prodRingEquivMatrixFinTwo` and `AddMonoid.End.piRingEquivMatrix`: canonical ring isomorphisms from `AddMonoid.End (G × G)` and `AddMonoid.End (Fin n → G)` to matrix rings over `AddMonoid.End G`.
- `AddMonoid.End.addAutOfUnit`: bundled conversion from `(AddMonoid.End G)ˣ` to `AddAut G`.
- `AddMonoid.End.exists_addAut_add_addAut_add_addAut_prod` and `AddMonoid.End.exists_addAut_add_addAut_add_addAut_pi`: every endomorphism of `G × G` (and `Fin n → G` for `2 ≤ n`) is a sum of three additive automorphisms.
- `AddMonoid.End.fst_eq_addAut_sum_int_prod`: positive witness on `ℤ × ℤ`.

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Henriksen 1974](https://doi.org/10.1016/0021-8693(74)90013-1), *Two classes of rings generated by their units*


### Projective Determinant, Reversed Characteristic Polynomial, and Split Extensions

`PaperLib.LinearAlgebra.End.Projective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/End/Projective.lean) · 41 public theorems · 1 definitions · 688 lines

Over a commutative ring $R$, a finitely generated projective $R$-module $M$ need not admit a global basis, yet carries three canonical splitting-independent endomorphism invariants from Layer 2: `LinearMap.projectiveDet` ($\det^{\mathrm{proj}}$), `LinearMap.projectiveCharpolyRev` ($P_f(X) = \det^{\mathrm{proj}}(\mathrm{id} - X f)$), and `LinearMap.projectiveTrace` ($\mathrm{tr}^{\mathrm{proj}}_M$). Building on `TauCeti` and `RankOne`, this module establishes:

1. **Projective Weinstein–Aronszajn, rectangular cyclicity, direct sums, and degree-one trace**: `LinearMap.projectiveDet_one_add_comp_comm`, `LinearMap.projectiveDet_one_sub_comp_comm`, `LinearMap.projectiveCharpolyRev_comp_comm`, `LinearMap.projectiveDet_prodMap`, and `LinearMap.projectiveCharpolyRev_prodMap`.
2. **Idempotent biproduct splittings and split-extension invariants**: for any retraction $\pi : F \to M$ and section $\sigma : M \to F$ with $\pi \circ \sigma = \mathrm{id}_M$, the idempotent decomposition of $F$ via `LinearMap.splitProdKerEquiv : (M × LinearMap.ker π) ≃ₗ[R] F`, finiteness and projectivity inheritance on $\ker(\pi)$, projective trace/determinant/characteristic-polynomial formulas for `LinearMap.splitEnd` and $\sigma \circ f \circ \pi$, and free-module characteristic-polynomial factorizations.
3. **Rank-one determinants and characteristic polynomials**: exact formulas for $\det^{\mathrm{proj}}(1 \mp \varphi \otimes v)$, $P_{\varphi \otimes v}(X) = 1 - \varphi(v) X$, free-module $\det(1 \mp \varphi \otimes v)$, $\chi_{\varphi \otimes v}(X) = X^{\mathrm{rank}_R M - 1}(X - \varphi(v))$ ($\mathrm{rank}_R M \ge 1$), and $\det(\varphi \otimes v) = 0$ ($\mathrm{rank}_R M \ge 2$).
4. **Non-free projective separation on $\mathbb{Q} \times \mathbb{Q}$**: on the non-free finite projective ideal $M = (\mathbb{Q} \times \mathbb{Q}) \cdot (1, 0)$, the identity endomorphism has projective trace $(1, 0)$, projective determinant $1$, and non-monic reversed characteristic polynomial $1 - (1, 0) X$.

**Main declarations**

- `LinearMap.projectiveDet_one_add_comp_comm`, `LinearMap.projectiveDet_one_sub_comp_comm`, `LinearMap.projectiveCharpolyRev_comp_comm`, `LinearMap.projectiveDet_prodMap`, `LinearMap.projectiveCharpolyRev_prodMap`, `LinearMap.projectiveCharpolyRev_zero`.
- `LinearMap.isIdempotentElem_comp_of_comp_eq_id`, `LinearMap.range_comp_of_comp_eq_id`, `LinearMap.ker_comp_of_comp_eq_id`, `LinearMap.isCompl_range_ker_of_comp_eq_id`, `LinearMap.splitProdKerEquiv`, `LinearMap.finite_ker_of_comp_eq_id`, `LinearMap.projective_ker_of_comp_eq_id`, `LinearMap.projectiveTrace_comp_of_comp_eq_id`, `LinearMap.projectiveTrace_splitEnd`, `LinearMap.projectiveDet_splitEnd`, `LinearMap.projectiveCharpolyRev_comp_of_comp_eq_id`, `LinearMap.projectiveCharpolyRev_splitEnd`, `LinearMap.charpoly_splitEnd`, `LinearMap.charpoly_comp_of_comp_eq_id`.
- `LinearMap.projectiveDet_one_sub_smulRight`, `LinearMap.projectiveDet_one_add_smulRight`, `LinearMap.projectiveCharpolyRev_smulRight`, `LinearMap.det_one_sub_smulRight`, `LinearMap.det_one_add_smulRight`, `LinearMap.charpoly_smulRight`, `LinearMap.det_smulRight_eq_zero`.
- `LinearMap.not_free_span_one_zero_ratProd`, `LinearMap.projectiveTrace_id_span_one_zero_ratProd`, `LinearMap.projectiveDet_id_span_one_zero_ratProd`, `LinearMap.projectiveCharpolyRev_id_span_one_zero_ratProd`, `LinearMap.not_monic_projectiveCharpolyRev_id_span_one_zero_ratProd`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Flanders 1951](https://doi.org/10.1090/s0002-9939-1951-0044493-x), *Elementary divisors of AB and BA*


### Rank-One Endomorphisms and Perturbations of the Identity

`PaperLib.LinearAlgebra.End.RankOne` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/End/RankOne.lean) · 37 public theorems · 1 definitions · 491 lines

For a left module $M$ over a semiring or associative ring $R$, a linear functional $\varphi : M \to_R R$, and a vector $v \in M$, Mathlib's `LinearMap.smulRight φ v` represents the coordinate-free rank-one operator $\varphi \otimes v : x \mapsto \varphi(x) \cdot v$ with scalar self-pairing $\varphi(v) \in R$. This module develops the two-sided composition, positive power, submodule, nilpotency, idempotency, and Sherman–Morrison–Woodbury perturbation calculus of `LinearMap.smulRight` without finiteness or basis assumptions.

**Main declarations**

- `LinearMap.comp_smulRight`, `LinearMap.smulRight_comp`, `Module.End.smulRight_mul_smulRight`, `Module.End.smulRight_mul_smulRight_eq_smul`: two-sided composition absorption and rank-one product identities over semirings and commutative semirings.
- `Module.End.smulRight_pow_succ`, `Module.End.smulRight_pow_succ_apply`, `Module.End.smulRight_pow_succ_eq_smul`, `Module.End.smulRight_sq`: positive power law and universal quadratic identity $(\varphi \otimes v)^2 = \varphi(v) \cdot (\varphi \otimes v)$.
- `LinearMap.range_smulRight_le`, `LinearMap.range_smulRight_of_surjective`, `LinearMap.range_smulRight_of_apply_eq_one`, `LinearMap.ker_le_ker_smulRight`, `LinearMap.ker_smulRight_of_smul_eq_zero`: image and kernel bounds and sharp equalities.
- `Module.End.smulRight_pow_succ_eq_zero_of_pow_eq_zero`, `Module.End.isNilpotent_smulRight_of_isNilpotent`, `Module.End.isNilpotent_smulRight_iff`, `Module.End.isIdempotentElem_smulRight_of_apply_eq_one`, `Module.End.isIdempotentElem_smulRight_iff`: nilpotency and idempotency characterizations reduced to the scalar self-pairing $\varphi(v)$.
- `Module.End.one_sub_smulRight_mul_one_sub_smulRight`, `Module.End.commute_one_sub_smulRight`, `Module.End.one_sub_smulRight_sq`, `Module.End.one_sub_smulRight_mul_one_add`, `Module.End.one_add_mul_one_sub_smulRight`, `LinearMap.GeneralLinearGroup.oneSubSmulRight`, `Module.End.one_sub_smulRight_sq_eq_one`, `Module.End.isUnit_one_sub_smulRight_iff`, `Module.End.isUnit_one_add_smulRight_iff`: Sherman–Morrison–Woodbury product, commutation, quadratic, explicit inverse, general-linear unit, involution, and sharp invertibility equivalence for rank-one perturbations of the identity, together with concrete witnesses on $\mathbb{Z}^2$.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Relative Minimal Polynomial of a Linear Endomorphism at a Vector

`PaperLib.LinearAlgebra.End.RelativeMinpoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/End/RelativeMinpoly.lean) · 25 public theorems · 3 definitions · 464 lines

Flags: 1 formalization caveat

Given a field $K$, a $K$-vector space $V$, a linear endomorphism $f \in \mathrm{End}_K(V)$, and a vector $v \in V$, the **minimal polynomial of $f$ relative to $v$** (also called the minimal annihilating polynomial of $v$ under $f$), `Module.End.relativeMinpoly f v : K[X]`, is defined as the global minimal polynomial `minpoly K (f.restrict (f.krylovSubmodule_mem_invtSubmodule v))` of the restriction of $f$ to the Krylov orbit submodule $K_f(v) \le V$.

**Main declarations**

- `Module.End.relativeMinpoly`, `Module.End.relativeMinpoly_def`: minimal polynomial of `f` relative to `v`, defined via the restriction of `f` to `f.krylovSubmodule v`.
- `Module.End.isIntegral_restrict_krylovSubmodule_iff`, `Module.End.isIntegral_restrict_krylovSubmodule`: integrality criteria on the Krylov restriction.
- `Module.End.monic_relativeMinpoly`, `Module.End.ne_zero_relativeMinpoly`, `Module.End.aeval_relativeMinpoly_apply_eq_zero`, `Module.End.relativeMinpoly_dvd_of_aeval_apply_eq_zero`, `Module.End.relativeMinpoly_dvd_iff_aeval_apply_eq_zero`, `Module.End.mem_krylovAnnihilator_iff_relativeMinpoly_dvd`, `Module.End.krylovAnnihilator_eq_span_relativeMinpoly`, `Module.End.eq_relativeMinpoly_of_monic_of_aeval_eq_zero`, `Module.End.eq_relativeMinpoly_of_monic_of_degree_le`, `Module.End.eq_relativeMinpoly_of_linearIndependent`: ideal-generator, divisibility, and minimal-degree characterizations.
- `Module.End.natDegree_relativeMinpoly_eq_finrank`, `Module.End.relativeMinpoly_eq_one_iff`, `Module.End.relativeMinpoly_zero_vec`, `Module.End.relativeMinpoly_smul_of_ne_zero`, `Module.End.relativeMinpoly_smul_one`, `Module.End.relativeMinpoly_add_dvd_mul`, `Module.End.relativeMinpoly_dvd_minpoly`, `Module.End.IsCyclicVector.relativeMinpoly_eq_minpoly`, `Module.End.relativeMinpoly_conj`: dimension formula, invariance, and divisibility.
- `Module.End.relativeMinpoly_eq_prod_sub_C_of_eigenvectors`, `Module.End.natDegree_relativeMinpoly_eq_card_of_eigenvectors`, `Module.End.finrank_krylovSubmodule_eq_card_of_eigenvectors`: exact factorization and Krylov dimension formula for finite eigenvector expansions with distinct eigenvalues.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Simple Subspace Linear Maps and Prescribed-Characteristic-Polynomial Extensions

`PaperLib.LinearAlgebra.End.SimpleMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/End/SimpleMap.lean) · 47 public theorems · 7 definitions · 1,416 lines

Given a submodule $K \le U$ of an $R$-module $U$, a linear map $T : K \to_R U$ is *simple* (`Submodule.IsSimpleMap`) if no nonzero submodule $S \le K$ is $T$-invariant ($T(S) \le S$). Simple subspace maps govern the recursive extension of partial linear operators to endomorphisms with prescribed (especially irreducible) characteristic polynomials, following Ram, Arora–Ram– Venkateswarlu, and Kishore–Mallick.

**Main declarations**

- `Submodule.IsSimpleMap`, `Submodule.isSimpleMap_def`, `Submodule.isSimpleMap_iff_forall_mem`, `Submodule.isSimpleMap_iff_submodule`, `Submodule.isSimpleMap_iff_comap`: core definition and equivalent characterizations of simplicity for a linear map $T : K \to_R U$.
- `Submodule.isSimpleMap_bot`, `Submodule.IsSimpleMap.comp_inclusion`, `Submodule.isSimpleMap_map_linearEquiv_iff`, `Submodule.isSimpleMap_span_singleton_iff`: functoriality under restriction and linear equivalences, plus the one-dimensional criterion over division rings.
- `Submodule.simpleKer`, `Submodule.simpleKerMap`, `Submodule.isSimpleMap_iff_simpleKerMap`: the quotient-kernel reduction $K \xrightarrow{T} U \to U / K$ showing that $T$ is simple if and only if its restriction to $\ker(\pi_K \circ T) \to K$ is simple over any associative ring.
- `Submodule.isSimpleMap_comp_subtype_of_irreducible_charpoly`: every restriction of an endomorphism with irreducible characteristic polynomial to a proper subspace is simple.
- `Submodule.IsSimpleMap.exists_krylov_flag_basis`, `Submodule.IsSimpleMap.existsUnique_end_charpoly_eq`: inductive Krylov flag basis for a simple map on a hyperplane $H \le U$ and unconditional existence and uniqueness of an extension $B \in \mathrm{End}_F(U)$ with any prescribed monic characteristic polynomial of degree $\dim_F U$.
- `Submodule.addSpanSingletonEquiv`, `Submodule.extendAlong`, `Submodule.extendAlongEquiv`: canonical direct-sum parameterization of one-step linear extensions from $R_0$ to $R_0 \oplus F v$.
- `Submodule.IsSimpleMap.card_not_isSimpleMap_extendAlong`, `Submodule.IsSimpleMap.card_isSimpleMap_extendAlong`, `Submodule.IsSimpleMap.card_isSimpleMap_extensions`: Arora–Ram–Venkateswarlu exact count $q^m - q^{r+1}$ of simple one-step extensions over a finite field $\mathbb{F}_q$.
- `Submodule.IsSimpleMap.exists_isSimpleMap_extendAlong_sub_notMem`, `Submodule.IsSimpleMap.exists_isSimpleMap_extension_sub_notMem`: binary hyperplane affine-avoidance extension lemma over $\mathbb{F}_2$.
- `Submodule.IsSimpleMap.card_end_charpoly_eq_and_comp_subtype_eq`, `Module.End.card_charpoly_eq_of_irreducible`, `Submodule.card_isSimpleMap`: Ram's exact count of irreducible-characteristic-polynomial extensions, conjugacy-class cardinality, and exact enumeration of all simple maps $K \to_F U$.
- `Submodule.zmodTwoProdLine`, `Submodule.isSimpleMap_zmodTwoProd_shift`, `Submodule.not_isSimpleMap_zmodTwoProd_subtype`, `Submodule.card_isSimpleMap_zmodTwoProdLine`: concrete positive, negative, and counting witnesses on $\mathbb{F}_2 \times \mathbb{F}_2$.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Zaballa 1987](https://doi.org/10.1016/0024-3795(87)90162-5), *Matrices with prescribed rows and invariant factors*; [Thompson 1979](https://doi.org/10.1016/0024-3795(79)90144-7), *Interlacing inequalities for invariant factors*


