# Leonard Pair

Area `PaperLib.LinearAlgebra.LeonardPair` of DeepMind's PaperLib: 12 modules, 561 public theorems, 101 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AskeyWilsonRelations` | 12 | Askey–Wilson Operator Relations for Leonard Pairs |
| `Classification` | 39 | Terwilliger Parameter-Array Classification and Fundamental Invariants |
| `CommutatorSpan` | 12 | Commutator Span Identity, Spectral Tridiagonal Criterion, and Closed-Form Scalars |
| `Converse` | 3 | Converse Characterization of Leonard Pairs from the Askey–Wilson Relations |
| `Defs` | 39 | Irreducible Tridiagonal Matrices, Leonard Pairs, and Askey–Wilson Relations |
| `IntersectionNumbers` | 93 | Intersection Numbers, Bipartite Systems, and Off-Diagonal Product Formulas |
| `LeonardSystem` | 181 | Primitive Idempotent Orderings, Standard Orderings, and Leonard Systems |
| `ParamArray` | 46 | Split-Basis Transition Matrix and Admissible Parameter Arrays |
| `SimpleSpectrum` | 39 | Simple Spectrum, Lagrange Primitive Idempotents, and Scalar Recurrence Relations |
| `SpectralIdempotents` | 26 | Simple Spectrum and Primitive-Idempotent Word Identities for Leonard Pairs |
| `SplitBasis` | 67 | Split Bases, Split Sequences, and Parameter Arrays for Leonard Systems |
| `TridiagonalRelations` | 4 | Tridiagonal Commutator Relations for Leonard Pairs |

### Askey–Wilson Operator Relations for Leonard Pairs

`PaperLib.LinearAlgebra.LeonardPair.AskeyWilsonRelations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LeonardPair/AskeyWilsonRelations.lean) · 12 public theorems · 1 definitions · 783 lines

Flags: 1 formalization caveat

Spectral characterization, existence, uniqueness, and closed-form scalar identities for the Askey–Wilson operator relations of Leonard pairs $(A, A^*)$:

- Spectral equivalence characterizing `IsAskeyWilsonRelation` and `IsAskeyWilsonRelationPair` in terms of $P_{\beta, \gamma, \varrho}(\theta_{i-1}, \theta_i) = 0$ and the diagonal quadratic equations $a^*_i P_{\beta, \gamma, \varrho}(\theta_i, \theta_i) = \gamma^* \theta_i^2 + \omega \theta_i + \eta$.
- Existence of a scalar $8$-tuple $(\beta, \gamma, \gamma^*, \varrho, \varrho^*, \omega, \eta, \eta^*) \in K^8$ satisfying both Askey–Wilson relations for every Leonard pair, uniqueness for $d \ge 3$, and closed-form eigenvalue/diagonal formulas for $\omega, \eta, \eta^*$.

**Main declarations**

- `Module.End.isAskeyWilsonRelation_iff_spectral`, `Module.End.isAskeyWilsonRelationPair_iff_spectral`.
- `Module.End.FormsLeonardPair.exists_isAskeyWilsonRelationPair`, `Module.End.FormsLeonardPair.eq_of_isAskeyWilsonRelationPair`, `Module.End.FormsLeonardPair.existsUnique_isAskeyWilsonRelationPair`.
- `Module.End.IsAskeyWilsonRelationPair.eta_eq`, `Module.End.IsAskeyWilsonRelationPair.eta_star_eq`, `Module.End.IsAskeyWilsonRelationPair.omega_eq`, `Module.End.IsAskeyWilsonRelationPair.omega_dual_eq`.

**Sources**: [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Vidūnas 2006](https://doi.org/10.1016/j.laa.2005.12.033), *Normalized Leonard pairs and Askey–Wilson relations*; [Nomura 2004](https://doi.org/10.1016/j.laa.2004.10.004), *Tridiagonal pairs and the Askey–Wilson relations*


### Terwilliger Parameter-Array Classification and Fundamental Invariants

`PaperLib.LinearAlgebra.LeonardPair.Classification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LeonardPair/Classification.lean) · 39 public theorems · 11 definitions · 864 lines

Flags: 1 formalization caveat

Complete characterization of parameter arrays of Leonard systems over an arbitrary field $K$, isomorphism classification, and the fundamental invariants $\beta$ and $\kappa$ for diameter $d \ge 3$ under standard Lean axioms:

1. **Necessity, isomorphism classification, and bidiagonal realization** (`Module.End.LeonardSys.isAdmissible_paramArray`, `Module.End.LeonardSys.isIsomorphic_iff_paramArray_eq`, `Module.End.ParamArray.IsAdmissible.exists_leonardSys`, `Module.End.ParamArray.exists_leonardSys_fin_iff_isAdmissible`, `Module.End.ParamArray.exists_leonardSys_iff_isAdmissible`).
2. **Fundamental constant $\beta$, auxiliary scalars $(\gamma, \varrho)$, and invariant value $\kappa$ for $d \ge 3$** (`Module.End.ParamArray.fundConst`, `Module.End.ParamArray.gamma`, `Module.End.ParamArray.rho`, `Module.End.ParamArray.invVal`, `Module.End.ParamArray.IsAdmissible.existsUnique_gamma_rho`, `Module.End.ParamArray.IsAdmissible.invVal_eq`, `Module.End.LeonardSys.fundConst`, `Module.End.LeonardSys.invVal`, `Module.End.FormsLeonardPair.fundConst`, `Module.End.FormsLeonardPair.invVal`).

**Main declarations**

- `Module.End.LeonardSys.isAdmissible_paramArray`, `Module.End.LeonardSys.isIsomorphic_iff_paramArray_eq`, `Module.End.ParamArray.IsAdmissible.exists_leonardSys`, `Module.End.ParamArray.exists_leonardSys_fin_iff_isAdmissible`, `Module.End.ParamArray.exists_leonardSys_iff_isAdmissible`.
- `Module.End.ParamArray.fundConst`, `Module.End.ParamArray.gamma`, `Module.End.ParamArray.rho`, `Module.End.ParamArray.invVal`, `Module.End.ParamArray.IsAdmissible.existsUnique_gamma_rho`, `Module.End.ParamArray.IsAdmissible.invVal_eq`.
- `Module.End.LeonardSys.fundConst`, `Module.End.LeonardSys.invVal`, `Module.End.LeonardSys.fundConst_eq_of_associated`, `Module.End.LeonardSys.invVal_eq_of_associated`, `Module.End.FormsLeonardPair.fundConst`, `Module.End.FormsLeonardPair.invVal`.

**Sources**: [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*; [Terwilliger 2001](https://doi.org/10.1016/s0024-3795(01)00242-7), *Two linear transformations each tridiagonal with respect to an eigenbasis of the other*; [Terwilliger 2005](https://doi.org/10.1007/s10623-004-4862-7), *Two Linear Transformations each Tridiagonal with Respect to an Eigenbasis of the other; Comments on the Parameter Array*; [Nomura & Terwilliger 2007](https://doi.org/10.13001/1081-3810.1210), *Affine transformations of a Leonard pair*; [Leonard 1982](https://doi.org/10.1137/0513044), *Orthogonal Polynomials, Duality and Association Schemes*


### Commutator Span Identity, Spectral Tridiagonal Criterion, and Closed-Form Scalars

`PaperLib.LinearAlgebra.LeonardPair.CommutatorSpan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LeonardPair/CommutatorSpan.lean) · 12 public theorems · 0 definitions · 635 lines

Commutator span identity for $\mathcal{D} = K[A]$, primitive-idempotent spectral characterization of the tridiagonal relations, and closed-form eigenvalue formulas for Leonard pairs $(A, A^*)$.

**Main declarations**

- `Module.End.sandwich_tridiagonalExpr`, `Module.End.eq_sum_sandwich_basisIdempotent`, `Module.End.span_skewMul_eq_commutator_adjoin`, `Module.End.exists_mem_adjoin_commutator_of_mem_adjoin`.
- `Module.End.isTridiagonalRelation_iff_askeyWilsonPoly_eq_zero`, `Module.End.isTridiagonalRelationPair_iff_askeyWilsonPoly_eq_zero`.
- `Module.End.IsTridiagonalRelationPair.rho_eq`, `Module.End.IsTridiagonalRelationPair.rho_star_eq`, `Module.End.IsTridiagonalRelationPair.gamma_eq`, `Module.End.IsTridiagonalRelationPair.gamma_star_eq`, `Module.End.IsTridiagonalRelationPair.ratio_basisDiag_eq`, `Module.End.IsTridiagonalRelationPair.ratio_dual_basisDiag_eq`.

**Sources**: [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Nomura & Terwilliger 2006](https://doi.org/10.1016/j.laa.2006.07.004), *Linear transformations that are tridiagonal with respect to both eigenbases of a Leonard pair*; [Nomura 2004](https://doi.org/10.1016/j.laa.2004.10.004), *Tridiagonal pairs and the Askey–Wilson relations*


### Converse Characterization of Leonard Pairs from the Askey–Wilson Relations

`PaperLib.LinearAlgebra.LeonardPair.Converse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LeonardPair/Converse.lean) · 3 public theorems · 0 definitions · 766 lines

Converse equivalence theorem establishing that every irreducible pair $(A, A^*)$ of multiplicity-free endomorphisms on a finite-positive-dimensional $K$-vector space $V$ satisfying an Askey–Wilson relation pair with non-root-of-unity parameter $\beta = q + q^{-1}$ ($q \neq 0$, $q^n \neq 1$ for $n \ge 1$) is a Leonard pair, together with a nontrivial reducibility sharpness witness on $\mathbb{Q}^2$.

**Main declarations**

- `Module.End.formsLeonardPair_of_isAskeyWilsonRelationPair_ext`, `Module.End.formsLeonardPair_of_isAskeyWilsonRelationPair`.
- `Module.End.exists_not_formsLeonardPair_of_reducible_askeyWilson`.

**Sources**: [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*; [Vidūnas 2006](https://doi.org/10.1016/j.laa.2005.12.033), *Normalized Leonard pairs and Askey–Wilson relations*


### Irreducible Tridiagonal Matrices, Leonard Pairs, and Askey–Wilson Relations

`PaperLib.LinearAlgebra.LeonardPair.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LeonardPair/Defs.lean) · 39 public theorems · 9 definitions · 537 lines

Core definitions and algebraic API for irreducible tridiagonal matrices, Leonard bases, Leonard pairs, tridiagonal commutator relations, and Askey–Wilson operator relations over an arbitrary field $K$:

- `Matrix.IsIrredTridiagonal`: tridiagonal square matrices over a type with zero whose subdiagonal and superdiagonal entries are all nonzero.
- `Module.End.IsLeonardBasis`, `Module.End.FormsLeonardPair`: ordered bases and Leonard pairs $(A, A^*)$ on finite-positive-dimensional vector spaces over an arbitrary field $K$.
- `Module.End.askeyWilsonPoly`, `Module.End.tridiagonalExpr`, `Module.End.IsTridiagonalRelation`, `Module.End.IsTridiagonalRelationPair`, `Module.End.IsAskeyWilsonRelation`, `Module.End.IsAskeyWilsonRelationPair`: the symmetric bivariate quadratic $P(x, y)$, the cubic tridiagonal commutator relations, and the Askey–Wilson operator relations.

**Main declarations**

- `Matrix.IsIrredTridiagonal`, `Matrix.isIrredTridiagonal_transpose_iff`, `Matrix.isIrredTridiagonal_tridiagonalMatrix_iff`.
- `Module.End.IsLeonardBasis`, `Module.End.FormsLeonardPair`, `Module.End.formsLeonardPair_comm`, `Module.End.exists_formsLeonardPair_and_not_conjTranspose`.
- `Module.End.askeyWilsonPoly`, `Module.End.tridiagonalExpr`, `Module.End.IsTridiagonalRelation`, `Module.End.IsTridiagonalRelationPair`, `Module.End.IsAskeyWilsonRelation`, `Module.End.IsAskeyWilsonRelationPair`.

**Sources**: [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Terwilliger 2001](https://doi.org/10.1016/s0024-3795(01)00242-7), *Two linear transformations each tridiagonal with respect to an eigenbasis of the other*; [Terwilliger 2003](https://doi.org/10.1016/s0377-0427(02)00600-3), *Introduction to Leonard pairs*


### Intersection Numbers, Bipartite Systems, and Off-Diagonal Product Formulas

`PaperLib.LinearAlgebra.LeonardPair.IntersectionNumbers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LeonardPair/IntersectionNumbers.lean) · 93 public theorems · 9 definitions · 1,440 lines

Diagonal trace sequences, bipartite Leonard systems and pairs, dual-projection and Krylov adapted bases, intersection numbers, and Terwilliger's closed-form product formulas for bundled Leonard systems $\Phi = (A; \{E_i\}_{i=0}^d; A^*; \{E^*_i\}_{i=0}^d)$ over an arbitrary field $K$, proved under standard Lean axioms:

1. **Diagonal traces and bipartite systems** (`Module.End.LeonardSys.interA`, `Module.End.LeonardSys.IsBipartite`, `Module.End.FormsLeonardPair.IsBipartite`): trace formula $a_i = \mathrm{tr}(A E^*_i)$, trace sum $\sum_i a_i = \sum_i \theta_i$, symmetry/affine transport, and invariance across associated Leonard systems.
2. **Parameter-array formulas and split-sequence differences**: expressions for $a_i$ via $(\theta_i, \theta^*_i, \varphi_i)$ and $(\theta_i, \theta^*_i, \phi_i)$, telescoping identities for $\varphi_i - \phi_i$ and $\varphi_i - \phi_{d-i+1}$, and $a_0$-parameterizations.
3. **Dual-projection basis, intersection numbers, Krylov basis, and product formulas** (`Module.End.LeonardSys.dualProjBasis`, `Module.End.LeonardSys.interB`, `Module.End.LeonardSys.interC`, `Module.End.LeonardSys.interX`, `Module.End.LeonardSys.krylovProjBasis`): nonvanishing $\mathrm{tr}(E^*_i E_0) \neq 0$, row sums $c_i + a_i + b_i = \theta_0$, off-diagonal products $x_i = b_{i-1} c_i \neq 0$, Krylov normalization, and closed-form product formulas for $b_{i-1}$, $c_i$, and $x_i$.

**Main declarations**

- `Module.End.LeonardSys.interA`, `Module.End.LeonardSys.IsBipartite`, `Module.End.FormsLeonardPair.IsBipartite`, `Module.End.LeonardSys.sum_interA_eq_sum_theta`, `Module.End.FormsLeonardPair.isBipartite_iff_forall`.
- `Module.End.LeonardSys.interA_zero_eq_theta_add`, `Module.End.LeonardSys.interA_eq_theta_add`, `Module.End.LeonardSys.interA_last_eq_theta_add`, `Module.End.LeonardSys.firstSplitSeq_sub_secondSplitSeq`, `Module.End.LeonardSys.firstSplitSeq_sub_secondSplitSeq_rev`, `Module.End.LeonardSys.interA_last_eq_of_interA_zero`.
- `Module.End.LeonardSys.trace_Estar_mul_E_zero_ne_zero`, `Module.End.LeonardSys.dualProjBasis`, `Module.End.LeonardSys.interB`, `Module.End.LeonardSys.interC`, `Module.End.LeonardSys.interX`, `Module.End.LeonardSys.interC_add_interA_add_interB`, `Module.End.LeonardSys.interX_eq_interB_mul_interC`, `Module.End.LeonardSys.krylovProjBasis`, `Module.End.LeonardSys.interB_eq_firstSplitSeq_mul`, `Module.End.LeonardSys.interC_eq_secondSplitSeq_mul`, `Module.End.LeonardSys.interX_eq_splitSeq_mul`.

**Sources**: [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*; [Terwilliger 2004](https://doi.org/10.1016/j.laa.2004.02.014), *Leonard pairs and the q-Racah polynomials*; [Terwilliger 2003](https://doi.org/10.1016/s0377-0427(02)00600-3), *Introduction to Leonard pairs*; [Terwilliger 2005](https://doi.org/10.1016/j.jalgebra.2005.05.033), *Two linear transformations each tridiagonal with respect to an eigenbasis of the other; the TD–D canonical form and the LB–UB canonical form*


### Primitive Idempotent Orderings, Standard Orderings, and Leonard Systems

`PaperLib.LinearAlgebra.LeonardPair.LeonardSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LeonardPair/LeonardSystem.lean) · 181 public theorems · 22 definitions · 1,479 lines

Coordinate-free theory of primitive idempotent orderings, standard orderings, and bundled Leonard systems $\Phi = (A; \{E_i\}_{i=0}^d; A^*; \{E^*_i\}_{i=0}^d)$ over an arbitrary field $K$:

1. **Primitive idempotent orderings** (`Module.End.IsPrimIdempotentOrdering`):
- Characterization via complete orthogonal rank-one idempotents and via diagonalizing bases with injective diagonal, uniqueness of the eigenvalue sequence, trace-one and range-eigenspace identities, adapted basis construction, and uniqueness up to a unique permutation.
2. **Standard orderings** (`Module.End.IsStandardOrdering`):
- Triple-product characterization, equivalence with `Module.End.IsLeonardBasis` in adapted bases, index reversal, existence from `Module.End.FormsLeonardPair`, and uniqueness up to index reversal (`Module.End.IsStandardOrdering.eq_or_eq_rev`).
3. **Leonard systems, $D_4$ symmetries, Skolem–Noether, and canonical antiautomorphism** (`Module.End.IsLeonardSys`, `Module.End.LeonardSys`):
- Five-clause characterization, eigenvalue sequences `theta` and `thetaStar`, bridge to `Module.End.FormsLeonardPair`, $D_4$ symmetries (`dual`, `down`, `ddown`) and classification of the four systems associated with a fixed Leonard pair (`eq_of_associated`), affine transformations, algebra-isomorphism transport and Skolem–Noether unit-conjugation characterizations (`Module.End.IsLeonardPairIso`, `Module.End.LeonardSys.IsIsomorphic`), and the canonical involutive antiautomorphism `Module.End.LeonardSys.dagger`.

**Main declarations**

- `Module.End.IsPrimIdempotentOrdering`, `Module.End.isPrimIdempotentOrdering_iff_exists_basis`, `Module.End.IsPrimIdempotentOrdering.eigenvalueSeq`, `Module.End.IsPrimIdempotentOrdering.basisOfMemRange`, `Module.End.IsPrimIdempotentOrdering.exists_equiv`.
- `Module.End.IsStandardOrdering`, `Module.End.isStandardOrdering_iff_exists_isLeonardBasis`, `Module.End.IsStandardOrdering.rev`, `Module.End.IsStandardOrdering.eq_or_eq_rev`.
- `Module.End.IsLeonardSys`, `Module.End.isLeonardSys_iff_five_clauses`, `Module.End.LeonardSys`, `Module.End.FormsLeonardPair.exists_leonardSys`, `Module.End.LeonardSys.eq_of_associated`.
- `Module.End.IsLeonardPairIso`, `Module.End.formsLeonardPair_and_isLeonardPairIso_iff_exists_unit_conj`, `Module.End.LeonardSys.IsIsomorphic`, `Module.End.LeonardSys.isIsomorphic_self_iff_exists_unit_conj`, `Module.End.LeonardSys.dagger`.

**Sources**: [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*; [Terwilliger 2001](https://doi.org/10.1016/s0024-3795(01)00242-7), *Two linear transformations each tridiagonal with respect to an eigenbasis of the other*; [Terwilliger 2002](https://doi.org/10.1216/rmjm/1030539699), *Leonard Pairs from 24 Points of View*; [Terwilliger 2003](https://doi.org/10.1016/s0377-0427(02)00600-3), *Introduction to Leonard pairs*; [Nomura & Terwilliger 2007](https://doi.org/10.13001/1081-3810.1210), *Affine transformations of a Leonard pair*


### Split-Basis Transition Matrix and Admissible Parameter Arrays

`PaperLib.LinearAlgebra.LeonardPair.ParamArray` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LeonardPair/ParamArray.lean) · 46 public theorems · 27 definitions · 1,105 lines

Flags: 1 formalization caveat

Split-basis polynomial transition matrices, universal $(\beta, \gamma)$-recurrence identities, Terwilliger's five-condition admissibility predicate for parameter arrays over an arbitrary field $K$, boundary identities, and $D_4$ and affine symmetries under standard Lean axioms:

1. **Upper-bidiagonal products and split-basis transition matrix** (`Matrix.splitUpperBidiag_mul_apply`, `Matrix.mul_splitUpperBidiag_apply`, `Module.End.splitTransCoeff`, `Module.End.splitTransMat`, `Module.End.etaPoly_eq_sum_splitTransCoeff_tauPoly`).
2. **Transformations and symmetric sums** (`Module.End.ParamArray.dual`, `Module.End.ParamArray.down`, `Module.End.ParamArray.ddown`, `Module.End.ParamArray.affine`, `Module.End.ParamArray.symSum`, `Module.End.symSum_mul_splitTransMat_eq`, `Module.End.splitTransMat_one_div_zero_eq_symSum`).
3. **Admissible parameter arrays, intertwining, and symmetries** (`Module.End.ParamArray.IsAdmissible`, `Module.End.ParamArray.isAdmissible_iff_ratio_indep`, `Module.End.ParamArray.IsAdmissible.splitUpperBidiag_mul_splitTransMat`, `Module.End.ParamArray.IsAdmissible.dual`, `Module.End.ParamArray.IsAdmissible.down`, `Module.End.ParamArray.IsAdmissible.ddown`, `Module.End.ParamArray.IsAdmissible.affine`).

**Main declarations**

- `Matrix.splitUpperBidiag_mul_apply`, `Matrix.mul_splitUpperBidiag_apply`, `Module.End.splitTransCoeff`, `Module.End.splitTransMat`, `Module.End.etaPoly_eq_sum_splitTransCoeff_tauPoly`.
- `Module.End.ParamArray.dual`, `Module.End.ParamArray.down`, `Module.End.ParamArray.ddown`, `Module.End.ParamArray.affine`, `Module.End.ParamArray.symSum`, `Module.End.symSum_mul_splitTransMat_eq`, `Module.End.splitTransMat_one_div_zero_eq_symSum`.
- `Module.End.ParamArray.IsAdmissible`, `Module.End.ParamArray.isAdmissible_iff_ratio_indep`, `Module.End.ParamArray.IsAdmissible.eq_of_varphi_zero_eq`, `Module.End.ParamArray.IsAdmissible.splitUpperBidiag_mul_splitTransMat`, `Module.End.ParamArray.IsAdmissible.dual`, `Module.End.ParamArray.IsAdmissible.down`, `Module.End.ParamArray.IsAdmissible.ddown`, `Module.End.ParamArray.IsAdmissible.affine`.

**Sources**: [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*; [Terwilliger 2001](https://doi.org/10.1016/s0024-3795(01)00242-7), *Two linear transformations each tridiagonal with respect to an eigenbasis of the other*; [Terwilliger 2005](https://doi.org/10.1007/s10623-004-4862-7), *Two Linear Transformations each Tridiagonal with Respect to an Eigenbasis of the other; Comments on the Parameter Array*; [Nomura & Terwilliger 2006](https://doi.org/10.1016/j.laa.2006.03.009), *Matrix units associated with the split basis of a Leonard pair*; [Terwilliger 2004](https://doi.org/10.1016/j.cam.2004.04.017), *Two linear transformations each tridiagonal with respect to an eigenbasis of the other: comments on the split decomposition*


### Simple Spectrum, Lagrange Primitive Idempotents, and Scalar Recurrence Relations

`PaperLib.LinearAlgebra.LeonardPair.SimpleSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LeonardPair/SimpleSpectrum.lean) · 39 public theorems · 7 definitions · 809 lines

Spectral preliminaries and scalar recurrence equivalences for multiplicity-free linear endomorphisms over an arbitrary field $K$:

1. **Multiplicity-free endomorphisms and primitive idempotents**:
- `Module.End.HasSimpleSpectrum`: characteristic polynomial splits over $K$ with pairwise distinct roots (`Splits ∧ Separable`), equivalent to possessing $\dim_K V$ distinct eigenvalues in $K$ and to admitting a diagonalizing basis with injective diagonal.
- `Module.End.lagrangePoly`, `Module.End.primitiveIdempotent`: Lagrange interpolation idempotents $E_i = \prod_{j \neq i} \frac{A - \theta_j I}{\theta_i - \theta_j}$, their orthogonality and spectral sum identities, bases of the subalgebra $\mathcal{D} = K[A]$, eigenspace direct-sum decomposition, and the commutant characterization $\mathrm{Commute}\; A\; U \iff U \in K[A]$.
2. **$\beta$-recurrent and $(\beta, \gamma)$-recurrent scalar sequences**:
- `Module.End.IsBetaRecurrent`, `Module.End.IsBetaGammaRecurrent`, their equivalence, and the symmetric quadratic characterization via `Module.End.askeyWilsonPoly`.

**Main declarations**

- `Module.End.HasSimpleSpectrum`, `Module.End.lagrangePoly`, `Module.End.primitiveIdempotent`, `Module.End.commute_iff_mem_adjoin`.
- `Module.End.IsBetaRecurrent`, `Module.End.IsBetaGammaRecurrent`, `Module.End.isBetaRecurrent_iff_exists_isBetaGammaRecurrent`, `Module.End.exists_askeyWilsonPoly_eq_zero_of_isBetaGammaRecurrent`, `Module.End.isBetaGammaRecurrent_of_askeyWilsonPoly_eq_zero`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Roman 2007](https://doi.org/10.1007/978-0-387-72831-5), *Advanced Linear Algebra*; [Terwilliger 2001](https://doi.org/10.1016/s0024-3795(01)00242-7), *Two linear transformations each tridiagonal with respect to an eigenbasis of the other*


### Simple Spectrum and Primitive-Idempotent Word Identities for Leonard Pairs

`PaperLib.LinearAlgebra.LeonardPair.SpectralIdempotents` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LeonardPair/SpectralIdempotents.lean) · 26 public theorems · 2 definitions · 645 lines

Spectral properties and primitive-idempotent operator calculus for Leonard pairs $(A, A^*)$ on a finite-positive-dimensional $K$-vector space $V$:

- Multiplicity-freeness of both components of any Leonard pair.
- Basis primitive idempotents $E_i, E^*_i$ and trace characterizations $a_i = \mathrm{tr}(E^*_i A)$ and $a^*_i = \mathrm{tr}(E_i A^*)$.
- Off-diagonal vanishing ($|i - j| > 1$) and nonvanishing ($|i - j| = 1$), diagonal sandwich identities $E_i A^* E_i = a^*_i E_i$, and power sandwich identities for $E_i (A^*)^r E_j$.

**Main declarations**

- `Module.End.FormsLeonardPair.hasSimpleSpectrum_left`, `Module.End.FormsLeonardPair.hasSimpleSpectrum_right`.
- `Module.End.basisDiag`, `Module.End.basisIdempotent`, `Module.End.basisDiag_eq_trace_basisIdempotent_mul`.
- `Module.End.basisIdempotent_mul_eq_zero_of_dist_gt_one`, `Module.End.basisIdempotent_mul_ne_zero_of_dist_eq_one`, `Module.End.basisIdempotent_mul_self_eq_smul`, `Module.End.basisIdempotent_pow_eq_zero_of_lt`, `Module.End.basisIdempotent_pow_ne_zero_of_eq`.

**Sources**: [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Terwilliger 2001](https://doi.org/10.1016/s0024-3795(01)00242-7), *Two linear transformations each tridiagonal with respect to an eigenbasis of the other*; [Terwilliger 2003](https://doi.org/10.1016/s0377-0427(02)00600-3), *Introduction to Leonard pairs*


### Split Bases, Split Sequences, and Parameter Arrays for Leonard Systems

`PaperLib.LinearAlgebra.LeonardPair.SplitBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LeonardPair/SplitBasis.lean) · 67 public theorems · 13 definitions · 1,229 lines

Theory of bidiagonal matrices, split polynomials, split bases, first and second split sequences, and parameter arrays for bundled Leonard systems $\Phi = (A; \{E_i\}_{i=0}^d; A^*; \{E^*_i\}_{i=0}^d)$ over an arbitrary field $K$:

1. **Bidiagonal matrices and scaled-transpose duality** (`Matrix.splitLowerBidiag`, `Matrix.splitUpperBidiag`, `Matrix.bidiagSymmScale`):
- Unit-subdiagonal lower bidiagonal matrices and $\varphi$-superdiagonal upper bidiagonal matrices, together with their mutual conjugation under `Matrix.scaledTranspose`.
2. **Split polynomials** (`Module.End.tauPoly`, `Module.End.etaPoly`):
- Monic rising-index and falling-index spectral polynomials $\tau_k$ and $\eta_k$, degrees, divisibility, and full-length spectral annihilation.
3. **Split bases and split sequences** (`Module.End.LeonardSys.IsSplitBasis`, `Module.End.LeonardSys.firstSplitSeq`, `Module.End.LeonardSys.secondSplitSeq`):
- Existence and uniqueness of split bases and split sequences, nonvanishing of all split scalars $\varphi_k, \phi_k \neq 0$, and adapted construction `splitBasisOfMemRange`.
4. **Parameter arrays, $D_4$ symmetries, affine transformations, and isomorphism invariance** (`Module.End.ParamArray`, `Module.End.LeonardSys.paramArray`):
- Transformation formulas for `firstSplitSeq`, `secondSplitSeq`, and `paramArray` under `dual`, `down`, `ddown`, `affine`, `mapAlgEquiv`, and `IsIsomorphic`.

**Main declarations**

- `Matrix.splitLowerBidiag`, `Matrix.splitUpperBidiag`, `Matrix.bidiagSymmScale`, `Matrix.unop_scaledTranspose_splitLowerBidiag`, `Matrix.unop_scaledTranspose_splitUpperBidiag`.
- `Module.End.tauPoly`, `Module.End.etaPoly`, `Module.End.aeval_tauPoly_length`.
- `Module.End.LeonardSys.IsSplitBasis`, `Module.End.LeonardSys.splitBasisOfMemRange`, `Module.End.LeonardSys.exists_isSplitBasis`, `Module.End.LeonardSys.existsUnique_splitSeq`, `Module.End.LeonardSys.firstSplitSeq`, `Module.End.LeonardSys.secondSplitSeq`.
- `Module.End.ParamArray`, `Module.End.LeonardSys.paramArray`, `Module.End.LeonardSys.dual_paramArray`, `Module.End.LeonardSys.down_paramArray`, `Module.End.LeonardSys.ddown_paramArray`, `Module.End.LeonardSys.affine_paramArray`, `Module.End.LeonardSys.IsIsomorphic.paramArray_eq`.

**Sources**: [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*; [Terwilliger 2001](https://doi.org/10.1016/s0024-3795(01)00242-7), *Two linear transformations each tridiagonal with respect to an eigenbasis of the other*; [Terwilliger 2004](https://doi.org/10.1016/j.cam.2004.04.017), *Two linear transformations each tridiagonal with respect to an eigenbasis of the other: comments on the split decomposition*; [Terwilliger 2005](https://doi.org/10.1016/j.jalgebra.2005.05.033), *Two linear transformations each tridiagonal with respect to an eigenbasis of the other; the TD–D canonical form and the LB–UB canonical form*; [Nomura & Terwilliger 2006](https://doi.org/10.1016/j.laa.2006.03.009), *Matrix units associated with the split basis of a Leonard pair*


### Tridiagonal Commutator Relations for Leonard Pairs

`PaperLib.LinearAlgebra.LeonardPair.TridiagonalRelations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LeonardPair/TridiagonalRelations.lean) · 4 public theorems · 0 definitions · 488 lines

Spectral characterization, existence, and uniqueness of the cubic tridiagonal commutator relations for Leonard pairs $(A, A^*)$:

- Equivalence between `IsTridiagonalRelation` / `IsTridiagonalRelationPair` and vanishing of $P_{\beta, \gamma, \varrho}(\theta_{i-1}, \theta_i)$ and $P_{\beta, \gamma^*, \varrho^*}(\theta^*_{i-1}, \theta^*_i)$ for $1 \le i \le d$.
- Existence of a scalar $5$-tuple $(\beta, \gamma, \gamma^*, \varrho, \varrho^*) \in K^5$ satisfying both tridiagonal commutator relations for every Leonard pair, and uniqueness when $d \ge 3$.

**Main declarations**

- `Module.End.FormsLeonardPair.exists_isTridiagonalRelationPair`, `Module.End.FormsLeonardPair.eq_of_isTridiagonalRelationPair`, `Module.End.FormsLeonardPair.existsUnique_isTridiagonalRelationPair`.
- `Module.End.exists_formsLeonardPair_fin_two_not_unique_tridiagonal`.

**Sources**: [Bannai & Ito 1984](https://openalex.org/W3021878526), *Algebraic Combinatorics I: Association Schemes*; [Terwilliger 2001](https://doi.org/10.1016/s0024-3795(01)00242-7), *Two linear transformations each tridiagonal with respect to an eigenbasis of the other*; [Nomura 2004](https://doi.org/10.1016/j.laa.2004.10.004), *Tridiagonal pairs and the Askey–Wilson relations*


