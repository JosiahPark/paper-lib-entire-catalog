# Eigenspace

Area `PaperLib.LinearAlgebra.Eigenspace` of DeepMind's PaperLib: 15 modules, 653 public theorems, 74 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BaseChange` | 65 | Flat Scalar Extension and Faithfully Flat Descent of Generalized Eigenspaces |
| `BidiagonalPair/Defs` | 92 | Bidiagonal Pairs, Bidiagonal Triples, and Reduced Eigenvalue Orderings |
| `BidiagonalPair/Recurrence` | 19 | Eigenvalue Recurrence and Affine Reduction for Bidiagonal Pairs and Triples |
| `BidiagonalPair/Sl2Realization` | 11 | Equitable $\mathfrak{sl}_2$ Realization and Canonical Triple Extension of Bidiagonal Pairs |
| `BidiagonalPair/Structure` | 59 | Structure Theory of Bidiagonal Pairs and Bidiagonal Triples |
| `CommonEigenspace` | 19 | Common Eigenspaces of Families of Linear Endomorphisms |
| `Comp` | 54 | Generalized Eigenspaces of Reversed Composites, Affine Shifts, and Inverse Endomorphisms |
| `Defective` | 54 | Defective, Semisimple, and Simple Eigenvalues |
| `Dual` | 52 | Dual Generalized Eigenspaces, Biorthogonal Annihilators, and Multiplicity Duality |
| `Fitting` | 62 | Generalized Eigenranges, Shifted Fitting Splitting, and Bézout Spectral Idempotents |
| `KrylovConductor/Conductor` | 48 | Krylov Conductors, Local Minimal Polynomials, and Multi-Generator Krylov Submodules |
| `KrylovConductor/DiffQuot` | 26 | Polynomial Difference Quotients and Krylov Resolvent Calculus |
| `KrylovConductor/SpectralProjector` | 31 | Bézout Spectral Projectors, Local Root Detection, and Adjoint Stabilization |
| `RankOnePerturbation` | 4 | Eigenvalue Disjointness Under Rank-One Matrix Perturbations |
| `Transport` | 57 | Transport of Generalized Eigenspaces, Products, Direct Sums, Split Extensions, and Quotients |

### Flat Scalar Extension and Faithfully Flat Descent of Generalized Eigenspaces

`PaperLib.LinearAlgebra.Eigenspace.BaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Eigenspace/BaseChange.lean) · 65 public theorems · 5 definitions · 733 lines

Let `R` be a commutative ring, `A` a commutative `R`-algebra, `M` an `R`-module, and `f : Module.End R M` an `R`-linear endomorphism. Extending scalars along `R → A` sends submodules `p ≤ M` to `p.baseChange A ≤ A ⊗[R] M` and endomorphisms `f` to `f.baseChange A`. This module develops the behavior of generalized eigenspaces, generalized eigenranges, eigenvalues, stabilization indices, and ground-ring spanning under arbitrary, flat, and faithfully flat scalar extensions:

1. **Unconditional base change and flat-cokernel eigenspaces**: shifted powers, polynomial evaluation, unconditional generalized-eigenspace inclusions across `ℕ∞`, unconditional commutation of finite-order generalized eigenranges and eigenrange cokernels, and generalized-eigenspace commutation over *arbitrary* (possibly non-flat) algebras whenever `M ⧸ f.genEigenrange μ k` is flat over `R`.
2. **Flat scalar extension at arbitrary index `k : ℕ∞`**: commutation of `genEigenspace` across `ℕ∞` and `maxGenEigenspace` without Noetherian hypotheses, together with canonical `A`-linear equivalences `A ⊗[R] f.genEigenspace μ k ≃ₗ[A] genEigenspace (f.baseChange A) (algebraMap R A μ) k`.
3. **Faithfully flat descent**: descent of pure-tensor generalized-eigenspace membership, uniform/ordinary/generalized eigenvalues, generalized-eigenspace inclusions and equalities, Noetherian stabilization indices `maxUnifEigenspaceIndex`, and ground-ring generalized-eigenspace spanning.
4. **Sharpness and nontrivial witnesses**: failure of eigenspace commutation for `2 • 1` along `ℤ → ZMod 2`, contrasted with universal non-flat-algebra commutation and faithfully flat descent for the split projection `fstProjEndo` on `ℤ × ℤ`.

**Main declarations**

- `Submodule.baseChange_eq_bot_iff`, `Submodule.baseChange_eq_top_iff`, `Submodule.baseChange_ne_bot_iff`: faithfully flat descent of bottom and top submodules.
- `Module.End.baseChange_sub_smul_one_pow`, `Module.End.baseChange_aeval`: scalar extension of shifted powers and polynomial evaluations of endomorphisms.
- `Module.End.baseChange_genEigenspace_le`, `Module.End.genEigenrange_nat_baseChange`, `Module.End.quotientGenEigenrangeNatBaseChangeEquiv`: unconditional generalized-eigenspace inclusion, finite-index eigenrange commutation, and eigenrange-cokernel isomorphism.
- `Module.End.genEigenspace_nat_baseChange_of_flat_quotient_genEigenrange`, `Module.End.genEigenspace_nat_baseChange_of_isCompl_of_flat`: non-flat-algebra generalized eigenspace base change under flat eigenrange cokernels or flat Fitting complements.
- `Module.End.genEigenspace_baseChange_of_flat`, `Module.End.maxGenEigenspace_baseChange_of_flat`, `Module.End.genEigenspaceBaseChangeEquiv`, `Module.End.eigenspaceBaseChangeEquiv`, `Module.End.maxGenEigenspaceBaseChangeEquiv`: flat base change at arbitrary index `k : ℕ∞`.
- `Module.End.one_tmul_mem_genEigenspace_baseChange_iff`, `Module.End.hasUnifEigenvalue_baseChange_iff`, `Module.End.hasEigenvalue_baseChange_iff`, `Module.End.hasGenEigenvalue_baseChange_iff`, `Module.End.genEigenspace_baseChange_le_iff`, `Module.End.genEigenspace_baseChange_eq_iff`, `Module.End.maxUnifEigenspaceIndex_baseChange`, `Module.End.biSup_genEigenspace_baseChange_eq_top_iff`, `Module.End.iSup_genEigenspace_baseChange_eq_top_iff`, `Module.End.iSup_eigenspace_baseChange_eq_top_iff`, `Module.End.iSup_maxGenEigenspace_baseChange_eq_top_iff`: faithfully flat spectral descent.
- `Module.End.eigenspace_baseChange_zmod_two_ne_baseChange_eigenspace`, `Module.End.fstProjEndo`, `Module.End.eigenspace_fstProjEndo_baseChange_eq`: sharpness of flatness and nontrivial positive witnesses.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Bidiagonal Pairs, Bidiagonal Triples, and Reduced Eigenvalue Orderings

`PaperLib.LinearAlgebra.Eigenspace.BidiagonalPair.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Eigenspace/BidiagonalPair/Defs.lean) · 92 public theorems · 14 definitions · 1,396 lines

Core definitions and foundational properties for bidiagonal pairs and bidiagonal triples over an arbitrary field $K$, together with subspace boundary indexing (`subAt`), eigenspace orderings, commutator raising/lowering lemmas, and affine-equivalence / $1$-recurrence infrastructure.

**Main declarations**

- `PaperLib.Module.End.subAt`: boundary-safe $\mathbb{Z}$-indexed wrapper around `W : Fin (d + 1) → Submodule K V` returning `⊥` outside `0 ≤ k ≤ d`.
- `PaperLib.Module.End.IsDecomposition`: direct-sum decomposition of `V` into nonzero subspaces.
- `PaperLib.Module.End.IsEigenspaceOrdering`: injective eigenvalue ordering of the eigenspaces of an endomorphism spanning `V`.
- `PaperLib.Module.End.lie_mem_subAt_succ_of_mapsTo`, `PaperLib.Module.End.pow_lie_mem_subAt_add`, `PaperLib.Module.End.lie_mem_subAt_pred_of_mapsTo`, `PaperLib.Module.End.pow_lie_mem_subAt_sub`: commutator raising and lowering lemmas.
- `PaperLib.Module.End.IsBidiagonalPairOrdering`, `PaperLib.Module.End.FormsBidiagonalPair`: bidiagonal pair orderings and bidiagonal pairs.
- `PaperLib.Module.End.IsBidiagonalTripleOrdering`, `PaperLib.Module.End.FormsBidiagonalTriple`: bidiagonal triple orderings and bidiagonal triples, with cyclic shifts and induced BD pairs.
- `PaperLib.Module.End.IsAffineEquivSeq`, `PaperLib.Module.End.IsAffineEquiv`, `PaperLib.Module.End.IsOneRecurrentSeq`, `PaperLib.Module.End.reducedEigenval`, `PaperLib.Module.End.revReducedEigenval`, `PaperLib.Module.End.IsReducedBidiagonalPair`, `PaperLib.Module.End.IsReducedBidiagonalTriple`.

**Literature-linked results**

- *theorem, close match* — Establishes iterated commutator raising/lowering action on ordered eigenspaces, symmetry and affine-shift invariance of bidiagonal pairs, cyclic symmetry of bidiagonal triples, and 1-recurrence of reduced eigenvalues. (6 declarations; Funk-Neubauer 2013; Funk-Neubauer 2017; Terwilliger 2001)

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Funk-Neubauer 2013](https://doi.org/10.1142/s0219498812502076), *Bidiagonal pairs, the Lie algebra sl2, and the quantum group Uq(sl2)*; [Funk-Neubauer 2017](https://doi.org/10.1016/j.laa.2017.01.026), *Bidiagonal triples*; [Ito, Tanabe & Terwilliger 2004](https://doi.org/10.48550/arxiv.math/0406556), *Some algebra related to P- and Q-polynomial association schemes*; [Terwilliger 2001](https://doi.org/10.1016/s0024-3795(01)00242-7), *Two linear transformations each tridiagonal with respect to an eigenbasis of the other*


### Eigenvalue Recurrence and Affine Reduction for Bidiagonal Pairs and Triples

`PaperLib.LinearAlgebra.Eigenspace.BidiagonalPair.Recurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Eigenspace/BidiagonalPair/Recurrence.lean) · 19 public theorems · 1 definitions · 894 lines

Over an arbitrary field $K$ and an arbitrary $K$-vector space $V$ (without finite-dimensionality hypotheses), the eigenvalue sequences of a bidiagonal pair satisfy the two-step inverse-ratio recurrence \[ \frac{\theta_{i+2} - \theta_{i+1}}{\theta_{i+1} - \theta_i} = \frac{\theta'_{i+1} - \theta'_i}{\theta'_{i+2} - \theta'_{i+1}} \qquad (i + 2 \le d). \] Consequently, in any bidiagonal triple $(A, A', A'')$, the consecutive difference ratios satisfy $T_i(\theta) = T_{d-2-i}(\theta') = T_i(\theta'') = T_{d-2-i}(\theta)$, so $1$-recurrence of $\theta$ propagates automatically to $\theta'$ and $\theta''$. Combined with the affine classification of injective $1$-recurrent scalar sequences and the canonical diagonalizable endomorphism attached to a direct-sum decomposition, every $1$-recurrent bidiagonal pair or bidiagonal triple over a characteristic-zero field is affine equivalent to a reduced bidiagonal pair or reduced bidiagonal triple under standard Lean axioms.

**Main declarations**

- `PaperLib.Module.End.IsBidiagonalPairOrdering.recurrence_mul_eq`, `PaperLib.Module.End.IsBidiagonalPairOrdering.recurrence_ratio_eq`, `PaperLib.Module.End.IsBidiagonalPairOrdering.isOneRecurrentSeq_iff`: two-step product and ratio recurrence for bidiagonal pair eigenvalues, and equivalence of $1$-recurrence between $\theta$ and $\theta'$.
- `PaperLib.Module.End.IsBidiagonalTripleOrdering.recurrence_ratio_eq`, `PaperLib.Module.End.IsBidiagonalTripleOrdering.isOneRecurrentSeq_of_left`: bidiagonal triple eigenvalue ratio identities and propagation of $1$-recurrence from $\theta$ to $\theta'$ and $\theta''$.
- `PaperLib.Module.End.isOneRecurrentSeq_of_lt_two`, `PaperLib.Module.End.isOneRecurrentSeq_revReducedEigenval`, `PaperLib.Module.End.isAffineEquivSeq_of_isOneRecurrentSeq`, `PaperLib.Module.End.isAffineEquivSeq_of_lt_two`: affine equivalence of injective $1$-recurrent sequences and small-diameter sequences.
- `PaperLib.Module.End.endOfDecomposition`, `PaperLib.Module.End.endOfDecomposition_def`, `PaperLib.Module.End.endOfDecomposition_apply_mem`, `PaperLib.Module.End.endOfDecomposition_apply_coe`, `PaperLib.Module.End.eq_endOfDecomposition_of_apply_mem`, `PaperLib.Module.End.isEigenspaceOrdering_endOfDecomposition`, `PaperLib.Module.End.isAffineEquivSeq_iff_isAffineEquiv`: diagonalizable endomorphism constructed from a subspace decomposition and scalar sequence, and equivalence between sequence affine equivalence and operator affine equivalence.
- `PaperLib.Module.End.exists_isReducedBidiagonalPair_of_isOneRecurrentSeq`, `PaperLib.Module.End.exists_isReducedBidiagonalTriple_of_isOneRecurrentSeq`: affine reduction of $1$-recurrent bidiagonal pairs and triples over characteristic-zero fields.
- `PaperLib.Module.End.exists_bidiagonalPair_recurrence_fin_three`, `PaperLib.Module.End.not_isAffineEquivSeq_nonOneRecurrent_fin_three`: explicit $3 \times 3$ diameter-$2$ non-vacuity and sharpness witnesses over $\mathbb{Q}$.

**Literature-linked results**

- *theorem, exact match* — Proves the inverse-ratio two-step eigenvalue recurrence (theta_{i+2} - theta_{i+1}) / (theta_{i+1} - theta_i) = (theta'_{i+1} - theta'_i) / (theta'_{i+2} - theta'_{i+1}) for bidiagonal pairs and affine reduction of 1-recurrent pairs in characteristic 0. (4 declarations; Funk-Neubauer 2013; Terwilliger 2001)
- *theorem, exact match* — Proves propagation of 1-recurrence across all three eigenvalue sequences of a bidiagonal triple and affine reduction to a reduced bidiagonal triple in characteristic 0 (Funk-Neubauer 2017). (3 declarations; Funk-Neubauer 2017)

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Funk-Neubauer 2013](https://doi.org/10.1142/s0219498812502076), *Bidiagonal pairs, the Lie algebra sl2, and the quantum group Uq(sl2)*; [Terwilliger 2001](https://doi.org/10.1016/s0024-3795(01)00242-7), *Two linear transformations each tridiagonal with respect to an eigenbasis of the other*; [Funk-Neubauer 2017](https://doi.org/10.1016/j.laa.2017.01.026), *Bidiagonal triples*


### Equitable $\mathfrak{sl}_2$ Realization and Canonical Triple Extension of Bidiagonal Pairs

`PaperLib.LinearAlgebra.Eigenspace.BidiagonalPair.Sl2Realization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Eigenspace/BidiagonalPair/Sl2Realization.lean) · 11 public theorems · 0 definitions · 1,478 lines

Over a field $K$ of characteristic zero, this module establishes the bidirectional bridge between reduced bidiagonal pairs/triples and parity-segregated finite-dimensional modules over $\mathfrak{sl}_2(K)$ under standard Lean axioms:

1. **Equitable $\mathfrak{sl}_2$ realization**: on any parity-segregated finite-dimensional $\mathfrak{sl}_2(K)$-module $V$, the equitable generators $(X, Y, Z) = (2e - h, -2f - h, h)$ act as a reduced bidiagonal triple (and $(X, Y)$ acts as a reduced bidiagonal pair); conversely, any finite-dimensional $\mathfrak{sl}_2(K)$-module on which $(X, Y, Z)$ acts as a reduced bidiagonal triple is parity-segregated.
2. **Bracket identity and canonical triple extension**: every reduced bidiagonal pair $(A, A')$ over an arbitrary field satisfies $[A, A'] = 2A + 2A'$; when $\mathrm{char}(K) = 0$ and $\dim_K V < \infty$, defining $A''$ on the split decomposition $W_r = L_r(V) \cap L_{d-r}(V')$ with eigenvalue $d - 2r$ extends $(A, A')$ to a reduced bidiagonal triple $(A, A', A'')$ of the same shape forming an equitable triple for a segregated $\mathfrak{sl}_2(K)$-module structure on $V$.
3. **Explicit witnesses over $\mathbb{Q}$**: positive realization on the three-dimensional standard module $V(2)$ and negative sharpness witness on the mixed-parity product $V(1) \times V(2)$.

**Main declarations**

- `PaperLib.Module.End.exists_isBidiagonalTripleOrdering_equitableSl2`, `PaperLib.Module.End.isReducedBidiagonalTriple_equitableSl2`, `PaperLib.Module.End.isReducedBidiagonalTriple_equitableSl2_iff`, `PaperLib.Module.End.isReducedBidiagonalPair_equitableSl2`: equitable $\mathfrak{sl}_2$ realization of reduced bidiagonal triples and pairs, and equivalence with parity segregation.
- `PaperLib.Module.End.IsReducedBidiagonalPair.lie_eq_two_smul_add`, `PaperLib.Module.End.IsBidiagonalPairOrdering.reduced_lie_apply_mem_left`, `PaperLib.Module.End.IsBidiagonalPairOrdering.reduced_lie_apply_mem_right`: equitable commutator identity $[A, A'] = 2A + 2A'$ and one-step evaluations over arbitrary fields and vector spaces.
- `PaperLib.Module.End.IsReducedBidiagonalPair.exists_isReducedBidiagonalTriple_extension`, `PaperLib.Module.End.IsReducedBidiagonalTriple.isSegregatedSl2_of_isEquitableTriple`: canonical extension of a finite-dimensional reduced bidiagonal pair $(A, A')$ to an equitable reduced bidiagonal triple $(A, A', A'')$ via the split decomposition.
- `PaperLib.Module.End.isReducedBidiagonalTriple_equitableSl2_sl2Std_two`, `PaperLib.Module.End.not_isReducedBidiagonalTriple_equitableSl2_sl2Std_one_prod_two`: positive and negative sharpness witnesses over $\mathbb{Q}$.

**Literature-linked results**

- *theorem, exact match* — Proves the Funk-Neubauer correspondence (2013 Thm. 5.10 & Lem. 6.7; 2017 Thms. 4.1, 4.8 & Cor. 8.2) between parity-segregated finite-dimensional sl_2(K)-modules in the equitable presentation (2e - h, -2f - h, h) and reduced bidiagonal pairs/triples, plus canonical triple extension. (7 declarations; Funk-Neubauer 2013; Funk-Neubauer 2017; Ito, Tanabe & Terwilliger 2004)

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Funk-Neubauer 2013](https://doi.org/10.1142/s0219498812502076), *Bidiagonal pairs, the Lie algebra sl2, and the quantum group Uq(sl2)*; [Funk-Neubauer 2017](https://doi.org/10.1016/j.laa.2017.01.026), *Bidiagonal triples*; [Ito, Tanabe & Terwilliger 2004](https://doi.org/10.48550/arxiv.math/0406556), *Some algebra related to P- and Q-polynomial association schemes*


### Structure Theory of Bidiagonal Pairs and Bidiagonal Triples

`PaperLib.LinearAlgebra.Eigenspace.BidiagonalPair.Structure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Eigenspace/BidiagonalPair/Structure.lean) · 59 public theorems · 9 definitions · 1,486 lines

Foundational structure theory for bidiagonal pairs and bidiagonal triples over an arbitrary field $K$, establishing diameter equality, uniqueness of standard eigenspace orderings, equality of upper filtrations and symmetry of eigenspace dimensions, the one-step commutator formula and half-range injectivity/surjectivity, and the lower-filtration splitting decomposition.

**Main declarations**

- `PaperLib.Module.End.IsBidiagonalPairOrdering.diam_eq`, `PaperLib.Module.End.IsBidiagonalTripleOrdering.diam_eq`: equality of diameters $d = D$ and $d = D = \delta$ without finite-dimensionality assumptions.
- `PaperLib.Module.End.IsBidiagonalPairOrdering.diam_eq_of_ordering`, `PaperLib.Module.End.IsBidiagonalPairOrdering.left_sub_eq_of_ordering`, `PaperLib.Module.End.IsBidiagonalPairOrdering.left_eigenval_eq_of_ordering`, `PaperLib.Module.End.IsBidiagonalPairOrdering.ordering_unique`, `PaperLib.Module.End.IsBidiagonalTripleOrdering.ordering_unique`: uniqueness of standard eigenspace orderings sharing the same operator pair or triple.
- `PaperLib.Module.End.upperFiltration`, `PaperLib.Module.End.lowerFiltration`: $\mathbb{Z}$-indexed upper and lower flag filtrations associated to an ordered family of submodules.
- `PaperLib.Module.End.IsBidiagonalPairOrdering.upperFiltration_eq`, `PaperLib.Module.End.IsBidiagonalPairOrdering.nonempty_linearEquiv_rev`, `PaperLib.Module.End.IsBidiagonalPairOrdering.nonempty_linearEquiv_right`, `PaperLib.Module.End.IsBidiagonalPairOrdering.finrank_eq_finrank_rev`, `PaperLib.Module.End.IsBidiagonalPairOrdering.finrank_eq_finrank_right`, `PaperLib.Module.End.IsBidiagonalPairOrdering.finrank_eq_finrank_right_rev`: equality of upper filtrations and eigenspace dimension symmetry.
- `PaperLib.Module.End.IsBidiagonalPairOrdering.sub_smul_mem_succ`, `PaperLib.Module.End.IsBidiagonalPairOrdering.mem_succ_of_sub_smul_eq`, `PaperLib.Module.End.IsBidiagonalPairOrdering.injOn_lie_of_two_mul_lt`, `PaperLib.Module.End.IsBidiagonalPairOrdering.surjOn_lie_of_le_two_mul`: one-step commutator formula and half-range injectivity/surjectivity of $[A', A]$.
- `PaperLib.Module.End.splitSubmodule`, `PaperLib.Module.End.IsBidiagonalPairOrdering.disjoint_lowerFiltration`, `PaperLib.Module.End.IsBidiagonalPairOrdering.isCompl_lowerFiltration`, `PaperLib.Module.End.IsBidiagonalPairOrdering.isDecomposition_splitSubmodule`, `PaperLib.Module.End.IsBidiagonalPairOrdering.finrank_splitSubmodule`, `PaperLib.Module.End.IsBidiagonalPairOrdering.lowerFiltration_eq_iSup_splitSubmodule`, `PaperLib.Module.End.IsBidiagonalPairOrdering.rev_lowerFiltration_eq_iSup_splitSubmodule`: opposite lower-filtration complementarity and the split subspace decomposition $W_i = L_i \cap L'_{d-i}$.
- `PaperLib.Module.End.exists_splitSubmodule_fin_two`: explicit $2 \times 2$ witness over $\mathbb{Q}$ instantiating filtration equality, split dimensions, and strict difference $W_1 \neq V_1$.

**Literature-linked results**

- *theorem, exact match* — Proves Funk-Neubauer (2013, Sec. 2) and Ito-Tanabe-Terwilliger structure theorems: nilpotency index d + 1 of [A', A], diameter equality and ordering uniqueness, equality of upper filtrations, palidromic eigenspace dimensions, half-range commutator injectivity/surjectivity, and split decomposition. (11 declarations; Funk-Neubauer 2013; Terwilliger 2001; Ito, Tanabe & Terwilliger 2004)

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Funk-Neubauer 2013](https://doi.org/10.1142/s0219498812502076), *Bidiagonal pairs, the Lie algebra sl2, and the quantum group Uq(sl2)*; [Terwilliger 2001](https://doi.org/10.1016/s0024-3795(01)00242-7), *Two linear transformations each tridiagonal with respect to an eigenbasis of the other*; [Ito, Tanabe & Terwilliger 2004](https://doi.org/10.48550/arxiv.math/0406556), *Some algebra related to P- and Q-polynomial association schemes*


### Common Eigenspaces of Families of Linear Endomorphisms

`PaperLib.LinearAlgebra.Eigenspace.CommonEigenspace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Eigenspace/CommonEigenspace.lean) · 19 public theorems · 4 definitions · 381 lines

Let `R` be a commutative semiring, `S` an index type, `M` an `R`-module, and `ρ : S → (M →ₗ[R] M)` a family of `R`-linear endomorphisms of `M` paired with a scalar function `ε : S → R`. This module defines the common eigenspace `PaperLib.Module.End.commonEigenspace ρ ε` consisting of all `m : M` satisfying `ρ s m = ε s • m` for every `s : S`, and develops its semiring theory, commutative-ring intersection and disjointness properties, product decomposition, functoriality under intertwining linear maps and equivalences, and intertwining obstructions.

**Main definitions**

- `PaperLib.Module.End.commonEigenspace`: the `R`-submodule `{m : M | ∀ s : S, ρ s m = ε s • m}` for a family `ρ : S → (M →ₗ[R] M)` over a commutative semiring `R`.
- `PaperLib.Module.End.commonEigenspaceProdEquiv`: canonical `R`-linear equivalence between the common eigenspace of a componentwise product family and the product of the common eigenspaces.
- `PaperLib.Module.End.commonEigenspaceMap`: restriction of an intertwining `R`-linear map to a map between common eigenspaces.
- `PaperLib.Module.End.commonEigenspaceEquivOfIntertwine`: restriction of an intertwining `R`-linear equivalence to an equivalence between common eigenspaces.

**Main results**

- `PaperLib.Module.End.mem_commonEigenspace_iff`, `PaperLib.Module.End.commonEigenspace_of_isEmpty`, `PaperLib.Module.End.commonEigenspace_le_of_comp`, `PaperLib.Module.End.commonEigenspace_eq_of_surjective`: membership, empty-index, and reindexing laws over any commutative semiring.
- `PaperLib.Module.End.commonEigenspace_eq_iInf_eigenspace`, `PaperLib.Module.End.disjoint_commonEigenspace_of_ne`: characterization as an infimum of individual eigenspaces over a commutative ring and disjointness for distinct eigenvalue families over a domain with torsion-free module.
- `PaperLib.Module.End.commonEigenspace_prod`: submodule equality for product families.
- `PaperLib.Module.End.mapsTo_commonEigenspace`, `PaperLib.Module.End.map_commonEigenspace_le`, `PaperLib.Module.End.commonEigenspaceEquivOfIntertwine_refl`, `PaperLib.Module.End.commonEigenspaceEquivOfIntertwine_trans`: functorial mapping and identity/composition laws along intertwining maps and equivalences.
- `PaperLib.Module.End.not_exists_intertwining_linearEquiv_of_ne_bot_of_eq_bot`, `PaperLib.Module.End.not_exists_intertwining_linearEquiv_prod_of_commonEigenspace`: obstructions to the existence of intertwining `R`-linear equivalences.

**Literature-linked results**

- *theorem, close match* — Membership, reindexing, intersection, disjointness, product, intertwining functoriality, and obstruction theorems for common eigenspaces. (19 declarations; Lang 2002; Axler 2024; Horn & Johnson 2013)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Generalized Eigenspaces of Reversed Composites, Affine Shifts, and Inverse Endomorphisms

`PaperLib.LinearAlgebra.Eigenspace.Comp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Eigenspace/Comp.lean) · 54 public theorems · 4 definitions · 804 lines

This module develops Flanders's generalized-eigenspace isomorphism for reversed rectangular composites `g ∘ₗ f` and `f ∘ₗ g` at every unit scalar `μ`, the zero-eigenvalue index-shift relations and necessity witnesses for `IsUnit μ`, and generalized-eigenspace and generalized-eigenrange invariance under affine scalar rescalings `a • f + b • 1` (`IsUnit a`) and inversion in `(Module.End R M)ˣ`:

1. **Truncated resolvent intertwiner**: for `R`-linear maps `f : M →ₗ[R] N` and `g : N →ₗ[R] M`, a unit `μ : R`, and `k : ℕ`, `PaperLib.Module.End.compResolventMap f g hμ k` is the finite Neumann series `∑ j ∈ Finset.range k, ((↑hμ.unit⁻¹ : R) ^ (j + 1)) • (g ∘ₗ ((μ • 1 - f ∘ₗ g) ^ j))`, satisfying exact telescoping identities against `f` on both sides.
2. **Flanders's generalized-eigenspace isomorphism**: at any unit `μ`, `f` and `compResolventMap f g hμ k` restrict to mutually inverse `R`-linear equivalences `PaperLib.Module.End.genEigenspaceCompNatEquiv` for finite exponents `k : ℕ` (recovering `Module.End.eigenspaceCompEquiv` at `k = 1`), extending to `PaperLib.Module.End.genEigenspaceCompEquiv` for all `k : ℕ∞` and `PaperLib.Module.End.maxGenEigenspaceCompEquiv` at `k = ⊤`. Consequently, uniform generalized eigenvalues, cardinal module ranks, `finrank`, chain equalities, and Noetherian stabilization indices `maxUnifEigenspaceIndex` coincide for `g ∘ₗ f` and `f ∘ₗ g`.
3. **Zero-eigenvalue shift relations and `[Nontrivial R]` witnesses**: at `μ = 0`, `g` maps `genEigenspace (f ∘ₗ g) 0 k` into `genEigenspace (g ∘ₗ f) 0 (k + 1)` and the preimage under `f` of `genEigenspace (f ∘ₗ g) 0 k` lies in `genEigenspace (g ∘ₗ f) 0 (k + 1)`. Over any nontrivial commutative ring `R`, `f = LinearMap.inl R R R` and `g = LinearMap.fst R R R` witness non-isomorphic `0`-eigenspaces alongside nontrivial `1`-eigenspaces.
4. **Affine rescalings and inverse endomorphisms**: over an arbitrary commutative ring `R`, `genEigenspace`, `eigenspace`, `maxGenEigenspace`, `genEigenrange`, and `HasUnifEigenvalue` are invariant under `f ↦ a • f + b • 1`, `μ ↦ a * μ + b` for `IsUnit a`, and under `u ↦ u⁻¹`, `μ ↦ μ⁻¹` for `u : (Module.End R M)ˣ` and `μ : Rˣ` (as well as `e : M ≃ₗ[R] M`).

**Main definitions**

- `PaperLib.Module.End.compResolventMap`: truncated Neumann-series intertwiner for reversed composites at a unit scalar `μ`.
- `PaperLib.Module.End.genEigenspaceCompNatEquiv`, `PaperLib.Module.End.genEigenspaceCompEquiv`, `PaperLib.Module.End.maxGenEigenspaceCompEquiv`: `R`-linear equivalences between generalized eigenspaces of `g ∘ₗ f` and `f ∘ₗ g` at `IsUnit μ` for `k : ℕ`, `k : ℕ∞`, and `k = ⊤`.

**Main results**

- `PaperLib.Module.End.compResolventMap_comp_self_apply`, `PaperLib.Module.End.comp_compResolventMap_apply`, `PaperLib.Module.End.mapsTo_compResolventMap_genEigenspace`: telescoping identities and invariant-subspace mapping for `compResolventMap`.
- `PaperLib.Module.End.hasUnifEigenvalue_comp_comm_iff`, `PaperLib.Module.End.lift_rank_genEigenspace_comp_comm`, `PaperLib.Module.End.rank_genEigenspace_comp_comm`, `PaperLib.Module.End.finrank_genEigenspace_comp_comm`, `PaperLib.Module.End.genEigenspace_comp_eq_iff`, `PaperLib.Module.End.maxUnifEigenspaceIndex_comp_comm`: spectral, rank, chain-equality, and Noetherian stabilization-index invariance between `g ∘ₗ f` and `f ∘ₗ g`.
- `PaperLib.Module.End.mapsTo_genEigenspace_zero_succ_of_comp`, `PaperLib.Module.End.comap_genEigenspace_zero_le_succ`, `PaperLib.Module.End.not_nonempty_eigenspace_comp_inl_fst_zero_equiv`, `PaperLib.Module.End.nontrivial_eigenspace_comp_inl_fst_one`: zero-eigenvalue index shift and `[Nontrivial R]` negative and positive witnesses.
- `PaperLib.Module.End.genEigenspace_smul_add_smul_one`, `PaperLib.Module.End.genEigenrange_smul_add_smul_one`, `PaperLib.Module.End.genEigenspace_units_inv`, `PaperLib.Module.End.genEigenrange_units_inv`, `PaperLib.Module.End.genEigenspace_symm`: affine rescaling and inversion invariance for generalized eigenspaces and generalized eigenranges.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Flanders 1951](https://doi.org/10.1090/s0002-9939-1951-0044493-x), *Elementary divisors of AB and BA*


### Defective, Semisimple, and Simple Eigenvalues

`PaperLib.LinearAlgebra.Eigenspace.Defective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Eigenspace/Defective.lean) · 54 public theorems · 8 definitions · 724 lines

This module develops the theory of defective, semisimple, and simple eigenvalues for linear endomorphisms (`Module.End`) over commutative rings and finite-dimensional vector spaces, together with the corresponding matrix API (`Matrix`):

1. **General commutative-ring / module API**: defines `Module.End.IsDefectiveEigenvalue` ($E_\mu^1(f) \subsetneq E_\mu^\infty(f)$) and `Module.End.IsSemisimpleEigenvalue` ($\mu$ is an eigenvalue of $f$ and $E_\mu^1(f) = E_\mu^\infty(f)$) over an arbitrary commutative ring $R$ and $R$-module $M$. Proves unconditionally—without field or finiteness hypotheses—the equivalence with $E_\mu^1(f) \subsetneq E_\mu^2(f)$, existence of a length-$2$ Jordan chain $((f - \mu \cdot \mathrm{id}_M) h \ne 0,\, (f - \mu \cdot \mathrm{id}_M)^2 h = 0)$, failure of disjointness between $E_\mu^1(f)$ and $\mathrm{im}(f - \mu \cdot \mathrm{id}_M)$, the eigenvalue dichotomy (every eigenvalue is either defective or semisimple, and never both), absence of defective eigenvalues for finitely-semisimple endomorphisms, and conjugation invariance under `LinearEquiv.conj`.
2. **Finite-dimensional vector-space API**: defines `Module.End.IsSimpleEigenvalue` ($\mathrm{mult}_\mu(\chi_f) = 1$), establishes geometric-versus-algebraic multiplicity bounds and characterizations ($\dim_K E_\mu^1(f) \le \mathrm{mult}_\mu(\chi_f)$, with strict inequality iff defective and equality iff semisimple for eigenvalues), packages the 7-way equivalence `Module.End.isDefectiveEigenvalue_tfae` linking generalized eigenspaces, length-$2$ Jordan chains, eigenspace-range intersection, geometric vs. algebraic multiplicity, minimal polynomial root multiplicity $\ge 2$, and stabilization index $\ge 2$, characterizes defectiveness via non-complementarity of $E_\mu^1(f)$ and $\mathrm{im}(f - \mu \cdot \mathrm{id}_M)$, proves duality invariance under `LinearMap.dualMap`, and shows over an algebraically closed field that an endomorphism is semisimple iff it has no defective eigenvalues.
3. **Matrix API and concrete examples**: lifts the three predicates to square matrices via `Matrix.toLin'`, proves the length-$2$ matrix Jordan-chain characterization, the geometric vs. algebraic multiplicity characterization with `Matrix.charpoly`, similarity invariance under unit conjugation, transpose invariance over arbitrary fields, absence of defective eigenvalues for Hermitian matrices over `[RCLike 𝕜]`, and concrete examples for the $2 \times 2$ Jordan block (defective over any nontrivial commutative ring) and the $2 \times 2$ diagonal matrix $\mathrm{diag}(0, 1)$ over $\mathbb{Q}$ (simple, semisimple, and non-defective at $0$ and $1$).

**Main declarations**

- `Module.End.IsDefectiveEigenvalue`, `Module.End.IsSemisimpleEigenvalue`, `Module.End.isDefectiveEigenvalue_iff_eigenspace_lt_genEigenspace_two`, `Module.End.isDefectiveEigenvalue_iff_exists_jordanChain_two`, `Module.End.isDefectiveEigenvalue_iff_not_disjoint_eigenspace_range`, `Module.End.IsDefectiveEigenvalue.hasEigenvalue`, `Module.End.HasEigenvalue.isDefectiveEigenvalue_iff_not_isSemisimpleEigenvalue`, `Module.End.IsFinitelySemisimple.not_isDefectiveEigenvalue`, `Module.End.isDefectiveEigenvalue_conj`, `Module.End.isSemisimpleEigenvalue_conj`: general commutative-ring theory of defective and semisimple eigenvalues.
- `Module.End.IsSimpleEigenvalue`, `Module.End.finrank_eigenspace_le_rootMultiplicity_charpoly`, `Module.End.isDefectiveEigenvalue_iff_finrank_eigenspace_lt_rootMultiplicity_charpoly`, `Module.End.isSemisimpleEigenvalue_iff_finrank_eigenspace_eq_rootMultiplicity_charpoly`, `Module.End.isDefectiveEigenvalue_tfae`, `Module.End.isDefectiveEigenvalue_iff_not_isCompl_eigenspace_range`, `Module.End.isDefectiveEigenvalue_dualMap_iff`, `Module.End.isSemisimple_iff_forall_not_isDefectiveEigenvalue`: finite-dimensional multiplicity, 7-way TFAE, complementarity, duality, and algebraically closed semisimplicity characterizations.
- `Matrix.IsDefectiveEigenvalue`, `Matrix.IsSemisimpleEigenvalue`, `Matrix.HasSimpleEigenvalue`, `Matrix.isDefectiveEigenvalue_iff_exists_mulVec_sq_eq_zero`, `Matrix.isDefectiveEigenvalue_iff_finrank_eigenspace_lt_rootMultiplicity_charpoly`, `Matrix.isDefectiveEigenvalue_conj_units`, `Matrix.isDefectiveEigenvalue_transpose_iff`, `Matrix.IsHermitian.not_isDefectiveEigenvalue`, `Matrix.upperJordanBlockTwo`, `Matrix.isDefectiveEigenvalue_upperJordanBlockTwo`, `Matrix.hasSimpleEigenvalue_diagonal_zero_one_zero`, `Matrix.hasSimpleEigenvalue_diagonal_zero_one_one`: matrix spectral defectiveness API, invariance laws, Hermitian non-defectiveness, and concrete examples.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*


### Dual Generalized Eigenspaces, Biorthogonal Annihilators, and Multiplicity Duality

`PaperLib.LinearAlgebra.Eigenspace.Dual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Eigenspace/Dual.lean) · 52 public theorems · 6 definitions · 634 lines

Let `R` be a commutative ring, `M` an `R`-module, and `f : Module.End R M` an `R`-linear endomorphism with transpose `f.dualMap` on `Module.Dual R M`. Extending `TauCeti.LinearAlgebra.Eigenspace.Dual` and `TauCeti.LinearAlgebra.Dual.Annihilator` via the shifted Fitting theory of `PaperLib.LinearAlgebra.Eigenspace.Fitting`, this module establishes:

1. **Eigenrange-annihilator identities and biorthogonality**: transpose laws for shifted powers and polynomial evaluations, exact equality `genEigenspace f.dualMap μ k = (f.genEigenrange μ k).dualAnnihilator` at every finite `k : ℕ`, the maximal identity `maxGenEigenspace f.dualMap μ = (f.genEigenrange μ ⊤).dualAnnihilator` under eigenrange stabilization or `[IsArtinian R M]`, and universal biorthogonality `genEigenspace f.dualMap μ k ≤ (f.genEigenspace ν l).dualAnnihilator` across unit-separated scalars `IsUnit (μ - ν)` for all `k, l : ℕ∞`.
2. **Canonical dual pairing under Fitting complements**: the restriction map `genEigenspaceDualRestrict f μ k`, the canonical `R`-linear isomorphism `genEigenspaceDualMapEquiv hc : genEigenspace f.dualMap μ k ≃ₗ[R]` `Module.Dual R (f.genEigenspace μ k)` whose inverse precomposes with `Submodule.projectionOnto`, and the finite-length maximal equivalence `maxGenEigenspaceDualMapEquiv` under `[IsNoetherian R M] [IsArtinian R M]`.
3. **Finite-dimensional multiplicity and spectral duality**: unconditional equality `finrank K (genEigenspace f.dualMap μ k) = finrank K (f.genEigenspace μ k)` for all `k : ℕ∞` over any finite-dimensional vector space `V` over a field `K`, equivalence of uniform/ordinary/generalized eigenvalues, chain inclusions and equalities, equality of stabilization indices `maxUnifEigenspaceIndex`, and bijectivity of `genEigenspaceDualRestrict f μ ⊤`.
4. **Sharpness and nontrivial witnesses**: on `ℚ × ℚ`, the nilpotent shift `J (x₁, x₂) = (x₂, 0)` has `1`-dimensional primal and dual `0`-eigenspaces yet `genEigenspaceDualRestrict J 0 1 = 0`; on `ℤ × ℤ`, the split coordinate projection `fstProjEndo` yields a nontrivial isomorphism over `ℤ`.

**Main declarations**

- `Module.End.dualMap_sub_smul_one_pow`, `Module.End.dualMap_aeval`: transpose laws for shifted powers and polynomial evaluations.
- `Module.End.genEigenspace_nat_dualMap_eq_dualAnnihilator`, `Module.End.eigenspace_dualMap_eq_dualAnnihilator_range`, `Module.End.maxGenEigenspace_dualMap_eq_dualAnnihilator_genEigenrange_top`: dual generalized eigenspaces as dual annihilators of primal generalized eigenranges.
- `Module.End.apply_eq_zero_of_mem_genEigenspace_dualMap_of_isUnit_sub`, `Module.End.genEigenspace_dualMap_le_dualAnnihilator_of_isUnit_sub`: biorthogonality across unit-separated scalars at arbitrary indices `k, l : ℕ∞`.
- `Module.End.genEigenspaceDualRestrict`, `Module.End.genEigenspaceDualMapEquiv`, `Module.End.maxGenEigenspaceDualMapEquiv`: canonical dual restriction map and `R`-linear isomorphisms under Fitting complementarity and finite length.
- `Module.End.finrank_genEigenspace_dualMap`, `Module.End.hasUnifEigenvalue_dualMap_iff`, `Module.End.genEigenspace_dualMap_eq_iff`, `Module.End.maxUnifEigenspaceIndex_dualMap`, `Module.End.maxGenEigenspaceDualMapEquivOfFiniteDimensional`: finite-dimensional dimension, eigenvalue, filtration, and stabilization duality.
- `Module.End.nilpotentShiftRatPlane`, `Module.End.genEigenspaceDualRestrict_nilpotentShiftRatPlane_zero_one`, `Module.End.fstProjEndoDualEquiv`: sharpness counterexample over `ℚ` and nontrivial positive witness over `ℤ`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*


### Generalized Eigenranges, Shifted Fitting Splitting, and Bézout Spectral Idempotents

`PaperLib.LinearAlgebra.Eigenspace.Fitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Eigenspace/Fitting.lean) · 62 public theorems · 4 definitions · 923 lines

This module develops the structural theory of generalized eigenranges, stabilization-based and finite-length shifted Fitting decompositions, and Bézout coprime polynomial kernel decompositions and primary spectral idempotents over arbitrary commutative rings:

1. **Generalized eigenranges and unit-separated containment**: membership characterizations, boundary evaluations, antitonicity, centralizer and self-invariance, coprimality of powers of unit-separated linear polynomials in $R[X]$, and containment $E_\nu^l(f) \subseteq R_\mu^k(f)$ whenever $\nu - \mu \in R^\times$.
2. **Stabilized and finite-length shifted Fitting splitting**: extending `TauCeti.LinearAlgebra.End.RangePow` with one-step kernel stabilization, kernel-range disjointness, and complementary direct-sum decomposition $\ker(g^n) \oplus \mathrm{im}(g^n) = M$ over general rings; specializing to $g = f - \mu \cdot \mathrm{id}_M$ over commutative rings to obtain $M = E_\mu^n(f) \oplus R_\mu^n(f)$ and the restricted linear automorphism on $R_\mu^n(f)$ without finiteness assumptions; and deducing simultaneous stabilization $M = E_\mu^\infty(f) \oplus R_\mu^\infty(f)$ together with the restricted linear automorphism on $R_\mu^\infty(f)$ for Noetherian and Artinian modules (including all finite-dimensional vector spaces over fields, complementing `Module.End.isNilpotent_restrict_genEigenspace_top`).
3. **Bézout coprime kernel decompositions and primary spectral idempotents**: binary coprime polynomial kernel splitting $\ker((pq)(f)) = \ker(p(f)) \oplus \ker(q(f))$ and explicit Bézout idempotents $\pi = (vq)(f)$, finite unit-separated generalized-eigenspace independence and product-kernel decomposition, polynomial primary spectral projections `primarySpectralProjPoly` and `primarySpectralProj` satisfying idempotency, image/kernel identification, pairwise orthogonality, resolution of the identity, and centralizer commutation, paired with a nontrivial non-domain witness over $\mathbb{Z}/9\mathbb{Z}$ and a sharpness counterexample on $\mathbb{Z}/4\mathbb{Z}$ when unit separation is omitted.

**Main declarations**

- `LinearMap.ker_pow_add_eq_of_ker_pow_succ_eq`, `LinearMap.disjoint_ker_pow_range_pow_of_ker_pow_succ_eq`, `LinearMap.isCompl_ker_pow_range_pow_of_stable`: one-step kernel stabilization and stabilized Fitting complementation over general rings.
- `Module.End.genEigenrange_zero`, `Module.End.genEigenrange_one`, `Module.End.genEigenrange_top`, `Module.End.genEigenrange_anti`, `Module.End.mapsTo_genEigenrange_of_comm`, `Module.End.genEigenrange_mem_invtSubmodule`, `Module.End.genEigenspace_le_genEigenrange_of_isUnit_sub`: generalized-eigenrange filtration, invariance, and unit-separated generalized-eigenspace containment.
- `Module.End.isCompl_genEigenspace_genEigenrange_of_stable`, `Module.End.restrictSubSMulGenEigenrangeEquiv`, `Module.End.exists_stable_genEigenspace_genEigenrange`, `Module.End.isCompl_maxGenEigenspace_genEigenrange_top`, `Module.End.restrictSubSMulGenEigenrangeTopEquiv`: stabilized and Noetherian-Artinian shifted Fitting splittings and restricted shifted automorphisms.
- `Module.End.disjoint_ker_aeval_of_isCoprime`, `Module.End.ker_aeval_mul_of_isCoprime`, `Module.End.ker_aeval_prod_X_sub_C_pow_eq_biSup`, `Module.End.supIndep_genEigenspace_of_isUnit_sub`, `Module.End.primarySpectralProjPoly`, `Module.End.primarySpectralProj`: Bézout coprime kernel decompositions, unit-separated generalized-eigenspace independence, and polynomial primary spectral idempotents.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Krylov Conductors, Local Minimal Polynomials, and Multi-Generator Krylov Submodules

`PaperLib.LinearAlgebra.Eigenspace.KrylovConductor.Conductor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Eigenspace/KrylovConductor/Conductor.lean) · 48 public theorems · 4 definitions · 571 lines

Given an $R$-linear endomorphism $f \in \mathrm{End}_R(M)$, an $f$-invariant submodule $W \in \mathrm{Invt}(f)$, and a vector $v \in M$, the Krylov conductor ideal of $v$ into $W$ is the ideal of polynomials steering $v$ into $W$: \[ I_f(W, v) \coloneqq \{p \in R[X] \mid p(f)(v) \in W\} \trianglelefteq R[X]. \] When $K$ is a field and $V$ is finite-dimensional over $K$, $I_f(W, v)$ is a nonzero principal ideal containing $\mu_{K, f}$, so it is generated by a unique monic polynomial $c_f(W, v) \in K[X]$, the *Krylov conductor* of $v$ into $W$. At $W = \{0\}$, $c_f(\{0\}, v)$ is the *Krylov minimal polynomial* (local minimal polynomial) $\mu_{f, v} \in K[X]$ of $v$, whose degree equals $\dim_K K_f(v)$ and which divides $\mu_{K, f}$ while being divisible by every conductor $c_f(W, v)$.

**Main definitions**

- `PaperLib.Module.End.multiKrylovSubmodule`, `PaperLib.Module.End.krylovConductorIdeal`, `PaperLib.Module.End.krylovConductor`, `PaperLib.Module.End.krylovMinpoly`: multi-generator Krylov submodules, conductor ideals $\{p \in R[X] \mid p(f)(v) \in W\}$, unique monic Krylov conductors, and local minimal polynomials over finite-dimensional vector spaces.

**Main results**

- `PaperLib.Module.End.multiKrylovSubmodule_mem_invtSubmodule`, `PaperLib.Module.End.multiKrylovSubmodule_le_iff`, `PaperLib.Module.End.multiKrylovSubmodule_eq_span`, `PaperLib.Module.End.krylovSubmodule_le_multiKrylovSubmodule`: invariance, universal property, and span presentation for multi-generator Krylov submodules.
- `PaperLib.Module.End.mem_krylovConductorIdeal_iff`, `PaperLib.Module.End.krylovConductorIdeal_bot`, `PaperLib.Module.End.krylovConductorIdeal_top`, `PaperLib.Module.End.krylovConductorIdeal_eq_top_iff`: membership, extremal cases, and unit-ideal criterion for Krylov conductor ideals.
- `PaperLib.Module.End.span_krylovConductor`, `PaperLib.Module.End.krylovConductor_monic`, `PaperLib.Module.End.krylovConductor_ne_zero`, `PaperLib.Module.End.aeval_krylovConductor_mem`, `PaperLib.Module.End.krylovConductor_dvd_iff`, `PaperLib.Module.End.existsUnique_krylovConductor`, `PaperLib.Module.End.krylovConductor_dvd_minpoly`, `PaperLib.Module.End.krylovConductor_dvd_krylovMinpoly`, `PaperLib.Module.End.krylovConductor_eq_one_iff`, `PaperLib.Module.End.natDegree_krylovConductor_pos_iff`, `PaperLib.Module.End.not_aeval_mem_of_natDegree_lt`: monicity, minimal-degree uniqueness, divisibility into $\mu_{K, f}$ and $\mu_{f, v}$, and degree thresholds for Krylov conductors.
- `PaperLib.Module.End.krylovMinpoly_monic`, `PaperLib.Module.End.krylovMinpoly_ne_zero`, `PaperLib.Module.End.aeval_krylovMinpoly_apply`, `PaperLib.Module.End.krylovMinpoly_dvd_iff`, `PaperLib.Module.End.krylovMinpoly_dvd_minpoly`, `PaperLib.Module.End.natDegree_krylovMinpoly_eq_finrank`, `PaperLib.Module.End.krylovMinpoly_eq_one_iff`, `PaperLib.Module.End.krylovMinpoly_eq_X_sub_C_iff`, `PaperLib.Module.End.isCyclicVector_iff_natDegree_krylovMinpoly_eq_finrank`, `PaperLib.Module.End.exists_krylovMinpoly_eq_minpoly`, `PaperLib.Module.End.aeval_diffQuot_krylovMinpoly_ne_zero`, `PaperLib.Module.End.apply_aeval_diffQuot_krylovMinpoly_mem_eigenspace`, `PaperLib.Module.End.inv_sub_smul_apply_eq_diffQuot_krylovMinpoly`: properties of $\mu_{f, v}$, Krylov-dimension equality, cyclic-vector characterization, eigenvector synthesis, and resolvent action inside the Krylov subspace.

**Sources**: [Roman 2007](https://doi.org/10.1007/978-0-387-72831-5), *Advanced Linear Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Liesen & Strakoš 2012](https://doi.org/10.1093/acprof:oso/9780199655410.001.0001), *Krylov Subspace Methods: Principles and Analysis*; [Saad 1981](https://doi.org/10.1090/s0025-5718-1981-0616364-6), *Krylov subspace methods for solving large unsymmetric linear systems*


### Polynomial Difference Quotients and Krylov Resolvent Calculus

`PaperLib.LinearAlgebra.Eigenspace.KrylovConductor.DiffQuot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Eigenspace/KrylovConductor/DiffQuot.lean) · 26 public theorems · 1 definitions · 350 lines

Given a commutative ring $R$, a polynomial $p \in R[X]$, and a scalar $a \in R$, the polynomial difference quotient is defined by monic Euclidean division of $p(X) - p(a)$ by $X - a$: \[ p^{[a]}(X) \coloneqq (p(X) - C(p(a))) /_m (X - C(a)) \in R[X]. \] Because $a$ is a root of $p(X) - C(p(a))$, the factor identity $(X - C(a)) \cdot p^{[a]}(X) = p(X) - C(p(a))$ holds unconditionally over any commutative ring $R$ without integral-domain or field assumptions.

**Main definitions**

- `PaperLib.Polynomial.diffQuot`, `PaperLib.Polynomial.diffQuot_def`: polynomial difference quotient $(p - C(p(a))) /_m (X - C(a))$ over a commutative ring.

**Main results**

- `PaperLib.Polynomial.X_sub_C_mul_diffQuot`, `PaperLib.Polynomial.diffQuot_mul_X_sub_C`, `PaperLib.Polynomial.eq_diffQuot_of_mul_eq`: exact factorization and uniqueness identities.
- `PaperLib.Polynomial.diffQuot_add`, `PaperLib.Polynomial.diffQuot_sub`, `PaperLib.Polynomial.diffQuot_neg`, `PaperLib.Polynomial.diffQuot_smul`, `PaperLib.Polynomial.diffQuot_zero`, `PaperLib.Polynomial.diffQuot_one`, `PaperLib.Polynomial.diffQuot_C`, `PaperLib.Polynomial.diffQuot_X`, `PaperLib.Polynomial.diffQuot_X_sub_C`, `PaperLib.Polynomial.diffQuot_mul`, `PaperLib.Polynomial.diffQuot_X_pow`: linearity, Leibniz product rule, and monomial power expansion.
- `PaperLib.Polynomial.natDegree_diffQuot_lt`, `PaperLib.Polynomial.degree_diffQuot_lt`, `PaperLib.Polynomial.diffQuot_eq_zero_of_natDegree_eq_zero`, `PaperLib.Polynomial.Monic.diffQuot`: degree drop and monicity preservation.
- `PaperLib.Module.End.aeval_diffQuot_mul_sub_smul`, `PaperLib.Module.End.sub_smul_mul_aeval_diffQuot`, `PaperLib.Module.End.apply_sub_smul_aeval_diffQuot_of_aeval_eq_zero`, `PaperLib.Module.End.apply_aeval_diffQuot_mem_eigenspace_of_isRoot`, `PaperLib.Module.End.inv_sub_smul_apply_eq_diffQuot`, `PaperLib.Module.End.inv_sub_smul_apply_mem_krylovSubmodule`, `PaperLib.Module.End.inv_sub_smul_apply_mem_krylovSubmodule_of_finiteDimensional`: endomorphism resolvent identities, Krylov invariance of resolvents, and eigenvector synthesis.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Liesen & Strakoš 2012](https://doi.org/10.1093/acprof:oso/9780199655410.001.0001), *Krylov Subspace Methods: Principles and Analysis*


### Bézout Spectral Projectors, Local Root Detection, and Adjoint Stabilization

`PaperLib.LinearAlgebra.Eigenspace.KrylovConductor.SpectralProjector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Eigenspace/KrylovConductor/SpectralProjector.lean) · 31 public theorems · 5 definitions · 869 lines

For an endomorphism $f \in \mathrm{End}_K(V)$ on a finite-dimensional vector space $V$ over an arbitrary field $K$ and any scalar $\mu \in K$, writing the minimal polynomial in the factored form $\mu_{K, f} = (X - C(\mu))^n q$ with $n = \mathrm{mult}_\mu(\mu_{K, f})$ and $q(\mu) \neq 0$ yields coprime polynomials $(X - C(\mu))^n$ and $q$ in $K[X]$. Choosing Bézout cofactors $u (X - C(\mu))^n + v q = 1$, the spectral projection polynomial $P_{f, \mu} \coloneqq v q \in K[X]$ defines the canonical generalized-eigenspace projector \[ \pi_{f, \mu} \coloneqq P_{f, \mu}(f) \in K[f] \le \mathrm{End}_K(V) \] onto $E_\mu^\infty(f)$ along the stable generalized eigenrange $R_\mu^\infty(f)$, with complementary factorization $1 - \pi_{f, \mu} = u(f)(f - \mu \cdot \mathrm{id}_V)^n$.

**Main definitions**

- `PaperLib.Module.End.genEigenspaceProjPoly`, `PaperLib.Module.End.complGenEigenspaceProjFactorPoly`, `PaperLib.Module.End.genEigenspaceProj`: Bézout spectral projection polynomial, complementary cofactor polynomial, and spectral projection endomorphism $\pi_{f, \mu}$.

**Main results**

- `PaperLib.Module.End.genEigenspaceProj_mem_adjoin`, `PaperLib.Module.End.commute_self_genEigenspaceProj`, `PaperLib.Module.End.isIdempotentElem_genEigenspaceProj`, `PaperLib.Module.End.range_genEigenspaceProj`, `PaperLib.Module.End.ker_genEigenspaceProj`, `PaperLib.Module.End.one_sub_genEigenspaceProj_eq`, `PaperLib.Module.End.genEigenspaceProj_eq_zero_iff`: polynomial algebra membership, self-commutation, idempotency, image $E_\mu^\infty(f)$, kernel $R_\mu^\infty(f)$, complementary factorization, and vanishing equivalence.
- `PaperLib.Module.End.genEigenspaceProj_apply_ne_zero_iff`, `PaperLib.Module.End.hasEigenvector_iff_exists_aeval_diffQuot_krylovMinpoly`, `PaperLib.Module.End.mem_eigenspace_iff_exists_aeval_diffQuot_krylovMinpoly`, `PaperLib.Module.End.eigenspace_eq_span_aeval_diffQuot_krylovMinpoly`: local Krylov root detection and difference-quotient characterization of $\mu$-eigenvectors and eigenspaces.
- `PaperLib.Module.End.range_one_sub_genEigenspaceProj`, `PaperLib.Module.End.ker_one_sub_dualMap_genEigenspaceProj`, `PaperLib.Module.End.orthogonal_range_sub_smul_pow`, `PaperLib.Module.End.ker_one_sub_adjoint_genEigenspaceProj`, `PaperLib.Module.End.ker_one_sub_adjoint_genEigenspaceProj_eq_maxGenEigenspace`: complementary range, dual-map, and Hilbert-adjoint kernel identifications.

**Sources**: [Roman 2007](https://doi.org/10.1007/978-0-387-72831-5), *Advanced Linear Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*


### Eigenvalue Disjointness Under Rank-One Matrix Perturbations

`PaperLib.LinearAlgebra.Eigenspace.RankOnePerturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Eigenspace/RankOnePerturbation.lean) · 4 public theorems · 0 definitions · 173 lines

This module establishes spectral disjointness criteria for finite square matrices under rank-one outer-product perturbations $B + c \, u v^{\mathsf{T}}$ and $B + c \, u v^*$.

**Main Results**

- `Matrix.finrank_eigenspace_conjTranspose_star`: The geometric multiplicity of $\overline{\mu}$ as an eigenvalue of the conjugate transpose $A^*$ equals the geometric multiplicity of $\mu$ as an eigenvalue of $A$ over $\mathbb{C}$.
- `Matrix.ne_eigenvalue_of_add_smul_vecMulVec`: If $y$ satisfies $B^* y = \overline{\mu} y$, $x$ is a right eigenvector of $B + c \, u v^{\mathsf{T}}$ for $\nu$ with $c \neq 0$, and both $y^* u \neq 0$ and $v^{\mathsf{T}} x \neq 0$, then $\mu \neq \nu$.
- `Matrix.ne_eigenvalue_of_rankOne_perturbation`: Specialization of `Matrix.ne_eigenvalue_of_add_smul_vecMulVec` to signed rank-one updates $B + c \, u v^*$ with $c \in \{1, -1\}$.
- `Matrix.ne_eigenvalue_of_rankOne_perturbation_of_finrank_eq_one`: Over $\mathbb{C}$, if $\mu$ is an eigenvalue of $B$ of geometric multiplicity $1$ and $\nu$ is an eigenvalue of $B + c \, u v^*$ ($c \in \{1, -1\}$) of geometric multiplicity $1$ such that $u$ is non-orthogonal to every nonzero eigenvector of $B^*$ for $\overline{\mu}$ and $v$ is non-orthogonal to every nonzero eigenvector of $B + c \, u v^*$ for $\nu$, then $\mu \neq \nu$.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [So 1999](https://doi.org/10.1080/03081089908818613), *Rank one perturbation and its application to the Laplacian spectrum of a graph*


### Transport of Generalized Eigenspaces, Products, Direct Sums, Split Extensions, and Quotients

`PaperLib.LinearAlgebra.Eigenspace.Transport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Eigenspace/Transport.lean) · 57 public theorems · 9 definitions · 971 lines

This module develops functorial transport of generalized eigenspaces and generalized eigenranges across intertwining linear isomorphisms, binary products, direct sums, direct products, split surjection extensions, and invariant submodules and quotients:

1. **Intertwining isomorphisms and conjugation**: extending `TauCeti.LinearAlgebra.Eigenspace.Transport` to arbitrary index `k : ℕ∞` for both `genEigenspace` and `genEigenrange`, packaging `genEigenspaceEquivOfIntertwine` and conjugation (`e.conj f`), and proving invariance of `HasUnifEigenvalue`, chain equalities, and Noetherian `maxUnifEigenspaceIndex`.
2. **Products, direct sums, infinite products, and split extensions**: complementing `TauCeti.LinearAlgebra.End.Prod` and `TauCeti.LinearAlgebra.End.Split` with binary-product identities, arbitrary-index direct-sum equivalences `genEigenspaceDirectSumEquiv` without decidable index equality, finite-index infinite-product commutation `genEigenspace_pi_nat` contrasted with a sharpness counterexample at `k = ⊤` on `ℕ → ℚ[X]`, and explicit equivalences for `LinearMap.splitEnd π σ h f` both for `IsUnit (1 - μ)` and at `μ = 1` (`1 ≤ k`).
3. **Exactness on invariant submodules and quotients**: quotient pushforward inclusions at arbitrary `k : ℕ∞`, surjectivity `map_mkQ_maxGenEigenspace_eq` and canonical quotient isomorphism `quotientMaxGenEigenspaceEquiv` on Noetherian and Artinian modules (including all finite-dimensional vector spaces without splitness assumptions), dimension additivity `finrank_maxGenEigenspace_eq_add`, eigenvalue dichotomy `hasEigenvalue_iff_restrict_or_mapQ`, and a Jordan-block witness on `ℚ × ℚ` contrasting `k = ⊤` surjectivity with `k = 1` failure.

**Main declarations**

- `Module.End.genEigenspace_eq_comap_of_intertwine`, `Module.End.genEigenspaceEquivOfIntertwine`, `Module.End.genEigenspace_conj`, `Module.End.genEigenrange_conj`, `Module.End.genEigenspaceConjEquiv`, `Module.End.maxUnifEigenspaceIndex_conj`: intertwining equivalences and conjugation invariance.
- `Module.End.genEigenspace_prodMap`, `Module.End.genEigenrange_prodMap`, `Module.End.genEigenspaceProdEquiv`, `Module.End.genEigenspace_directSum_lmap`, `Module.End.genEigenspaceDirectSumEquiv`, `Module.End.genEigenspace_pi_nat`, `Module.End.notMem_maxGenEigenspace_pi_derivative`: products, direct sums, and infinite products.
- `Module.End.genEigenspaceSplitEndEquiv`, `Module.End.genEigenspaceSplitEndOneEquiv`: split surjection extensions `LinearMap.splitEnd π σ h f`.
- `Module.End.map_mkQ_maxGenEigenspace_eq`, `Module.End.quotientMaxGenEigenspaceEquiv`, `Module.End.finrank_maxGenEigenspace_eq_add`, `Module.End.hasEigenvalue_iff_restrict_or_mapQ`, `Module.End.map_mkQ_eigenspace_inl_comp_snd_ne`: invariant quotients and sharpness at `k = 1`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


