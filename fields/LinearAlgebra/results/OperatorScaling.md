# Operator Scaling

Area `PaperLib.LinearAlgebra.OperatorScaling` of DeepMind's PaperLib: 16 modules, 352 public theorems, 130 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BlowupCapacity` | 17 | Blow-Up Capacity Bounds, Null-Cone Vanishing, and Rational Conditioning |
| `BlowupRank` | 7 | Kronecker Blow-Up Rank, Wong's Augmenting Sequence, and Integer Witnesses |
| `Capacity` | 23 | Operator Capacity, Variational Duality, Almost-Doubly-Stochastic Regularity, and Progress |
| `CapacityContinuity` | 5 | Quantitative Iteration Bounds and Continuity of Operator Capacity |
| `ClassicalCapacity` | 22 | Classical Matrix Capacity, Approximate Fixed Points, and Tensor Multiplicativity |
| `CommutativeRank` | 21 | Commutative Matrix Rank, Bounded-Grid Non-Vanishing, and Fortin--Reutenauer Factorization |
| `FreeSkewField` | 16 | Amitsur's Universal Free Skew Field and Hua's Identity |
| `GenericDivisionAlgebra` | 17 | Noncommutative Rational Expressions and the Generic Cyclic Division Algebra Bridge |
| `HigmanLinearization` | 25 | Computable Effective Higman's Trick and Valiant Formula Linearization |
| `KrausOperator` | 68 | Completely Positive Kraus Operators, Normalizations, and Quantum Rank Reduction |
| `NoncommRank` | 20 | Noncommutative Matrix Rank, Cohn's Inner Rank Equality, and Singularity Equivalences |
| `RationalLinearization` | 20 | Computable Affine Matrix-Pencil Linearization of Noncommutative Rational Expressions |
| `ScalingStability` | 20 | Scaling Matrix Recurrences, Evolution Identities, and Truncation Stability |
| `ShrunkSubspace` | 16 | Shrunk Subspaces, Integral Capacity Lower Bounds, Null-Cones, and Bit-Complexity Continuity |
| `SpectralNorm` | 30 | Extremal Eigenvalues, Spectral Operator Norm, and Kraus Conditioning Bounds |
| `SymbolDivisionAlgebra` | 25 | Shrunk Subspaces, Symbol Division Algebras, and Bounded Integer Blow-Up Witnesses |

### Blow-Up Capacity Bounds, Null-Cone Vanishing, and Rational Conditioning

`PaperLib.LinearAlgebra.OperatorScaling.BlowupCapacity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/OperatorScaling/BlowupCapacity.lean) · 17 public theorems · 6 definitions · 1,359 lines

Analytical, invariant-theoretic, and rational bit-complexity foundations for operator capacity:

- Loewner determinant monotonicity `PosDef.det_re_le_det_re_of_sub_posSemidef`.
- Complex matrix Kronecker Cauchy--Schwarz inequality `trace_sum_kronecker_mul_conjTranspose_le`.
- Universal capacity lower bound from a nonvanishing Kronecker blow-up determinant `operatorCapacity_ge_of_blowup_det_ne_zero`.
- Left-right $\mathrm{SL}_n(\mathbb{C}) \times \mathrm{SL}_n(\mathbb{C})$ orbit-closure null-cone `InLeftRightNullCone`, invariance of Kronecker blow-up determinants, 1-parameter subgroup degeneration `inLeftRightNullCone_of_isRankDecreasingKraus`, and capacity vanishing `operatorCapacity_eq_zero_of_inLeftRightNullCone` and `operatorCapacity_eq_zero_of_isRankDecreasingKraus`.
- Dimension-controlled rational bit-complexity determinant lower bound `ratKraus_det_re_ge` (independent of the number of Kraus operators $m$) and spectral conditioning envelope `hasKrausSpectralEnvelope_ratKraus`.

**Main declarations**

- `PosDef.det_re_le_det_re_of_sub_posSemidef`, `trace_sum_kronecker_mul_conjTranspose_le`, `operatorCapacity_ge_of_blowup_det_ne_zero`, `InLeftRightNullCone`, `IsLeftRightInvariantPoly`, `InAlgLeftRightNullCone`, `det_sum_kronecker_scaleKraus_eq`, `operatorCapacity_eq_zero_of_inLeftRightNullCone`, `det_sum_kronecker_eq_zero_of_inLeftRightNullCone`, `inLeftRightNullCone_of_isRankDecreasingKraus`.

**Literature-linked results**

- *theorem, close match* — Positive capacity lower bound from nonvanishing Kronecker blow-up determinants, null-cone vanishing of capacity and semi-invariants, and rational bit-bounded determinant lower bound. (6 declarations; Derksen & Makam 2017; Ivanyos, Qiao & Subrahmanyam 2016; Bhatia 2007)

**Sources**: [Bhatia 2007](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*; [Derksen & Makam 2017](https://doi.org/10.1016/j.aim.2017.01.018), *Polynomial degree bounds for matrix semi-invariants*; [Ivanyos, Qiao & Subrahmanyam 2016](https://doi.org/10.1007/s00037-016-0143-x), *Non-commutative Edmonds’ problem and matrix semi-invariants*


### Kronecker Blow-Up Rank, Wong's Augmenting Sequence, and Integer Witnesses

`PaperLib.LinearAlgebra.OperatorScaling.BlowupRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/OperatorScaling/BlowupRank.lean) · 7 public theorems · 7 definitions · 1,305 lines

Flags: 1 formalization caveat

Over `ℂ`, a matrix tuple `A : ι → Matrix n n ℂ` avoids `c`-shrunk subspaces if and only if some Kronecker blow-up `∑ i, D i ⊗ₖ A i` of block size `1 ≤ d ≤ (card n + 1)!` achieves matrix rank at least `d * (card n - c + 1)`, with `d ∣ maxBlowupRank d A` via `SymbolDivAlg d` (`\label{thm:la-opscaling-blowup}`). In particular, when `A` has no shrunk subspace, there exists a nonnegative integer blow-up witness with bounded squared `ℓ₂` entry norm.

**Main declarations**

- `maxBlowupRank`, `maxBlowupRank_map_ringHom`, `dvd_maxBlowupRank`, `not_hasCShrunkSubspace_iff_exists_blowup_rank`, `not_hasCShrunkSubspace_iff_exists_blowup_rank_of_dvd`, `hasCShrunkSubspace_map_algebraMap_iff`, `exists_nat_blowup_det_ne_zero_of_not_hasShrunkSubspace`.

**Literature-linked results**

- *theorem, exact match* — Divisibility d | maxBlowupRank d A via symbol division algebras, equivalence between absence of c-shrunk subspaces and high-rank blow-ups, and bounded integer nonvanishing blow-up witness. (3 declarations; Ivanyos, Qiao & Subrahmanyam 2016; Derksen & Makam 2017)

**Sources**: [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Ivanyos, Qiao & Subrahmanyam 2016](https://doi.org/10.1007/s00037-016-0143-x), *Non-commutative Edmonds’ problem and matrix semi-invariants*; [Derksen & Makam 2017](https://doi.org/10.1016/j.aim.2017.01.018), *Polynomial degree bounds for matrix semi-invariants*


### Operator Capacity, Variational Duality, Almost-Doubly-Stochastic Regularity, and Progress

`PaperLib.LinearAlgebra.OperatorScaling.Capacity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/OperatorScaling/Capacity.lean) · 23 public theorems · 3 definitions · 1,110 lines

Flags: 1 formalization caveat

Gurvits's operator capacity $\mathrm{cap}(T_A) = \inf\{\det T_A(X) \mid X \succ 0,\, \det X = 1\}$ for completely positive Kraus maps on $M_n(\mathbb{C})$, establishing:

- Nonnegativity, homogeneous scaling $\det T_A(X) / \det X$, and $\mathrm{GL}_n(\mathbb{C})$ equivariance $\mathrm{cap}(T_{B, C}) = |\det B|^2 |\det C|^2 \mathrm{cap}(T_A)$.
- Spectral AM--GM upper bound $\mathrm{cap}(T_A) \le 1$ for trace-preserving or unital maps.
- Gurvits's almost-doubly-stochastic regularity theorem: if $T_A$ is unital or trace-preserving and $\mathrm{ds}(T_A) \le \frac{1}{n + 1}$, then $T_A$ is rank non-decreasing.
- Robust AM--GM product inequality $\prod_{i=1}^n \lambda_i \le \exp(-\min(\alpha, 1) / 6)$ for positive reals of mean $1$ and squared deviation $\alpha$, and quantitative Sinkhorn/Gurvits capacity progress per normalization step.
- Symmetric bilinear variational formula for $n\,\mathrm{cap}(T_A)^{1/n}$ over unit-determinant positive definite pairs and Hilbert--Schmidt capacity duality $\mathrm{cap}(T_A^*) = \mathrm{cap}(T_A)$.

**Main declarations**

- `operatorCapacitySet`, `operatorCapacity`, `operatorCapacitySet_nonempty`, `bddBelow_operatorCapacitySet`, `operatorCapacity_nonneg`, `operatorCapacity_le_det`, `PosSemidef.det_eq_ofReal_re`, `operatorCapacity_mul_det_le`.

**Literature-linked results**

- *theorem, close match* — Scaling law, unit upper bound for trace-preserving/unital maps, strict per-step multiplicative capacity progress under left/right normalization, and duality cap(T_A^*) = cap(T_A). (6 declarations; Bhatia 2007; Sinkhorn 1964)

**Sources**: [Bhatia 2007](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Sinkhorn 1964](https://doi.org/10.1214/aoms/1177703591), *A Relationship Between Arbitrary Positive Matrices and Doubly Stochastic Matrices*


### Quantitative Iteration Bounds and Continuity of Operator Capacity

`PaperLib.LinearAlgebra.OperatorScaling.CapacityContinuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/OperatorScaling/CapacityContinuity.lean) · 5 public theorems · 1 definitions · 877 lines

Quantitative convergence of Sinkhorn--Gurvits operator scaling and polynomial-exponent continuity of operator capacity on $M_n(\mathbb{C})$:

- `exists_iterNormalizeKraus_dsDist_le`: whenever `operatorCapacity (rightNormalizeKraus A) ≥ exp(- L_cap)` and `6 * L_cap < t * η` (`η ≤ 1`), some iterate `1 ≤ j ≤ t` satisfies `dsDist (iterNormalizeKraus j A) ≤ η`.
- `HasKrausSpectralEnvelope.scalingMatrixExt_inv_bounds`: eigenvalue and spectral-norm bounds `[(α ^ t)⁻¹, α ^ t]` on `(scalingMatrixExt A j)⁻¹` for `1 ≤ j ≤ t`.
- `approxFixedPt_perturb_ratio_bounds`: quantitative perturbation transfer of approximate fixed points `IsApproxFixedPt` and capacity ratio `1 ± 8 n^2 √η`.
- `operatorCapacity_continuity_of_cap_ge`: parametric quantitative capacity continuity under a positive lower bound on `operatorCapacity (rightNormalizeKraus A)`, governed by `operatorContinuityParam`.

**Main declarations**

- `exists_iterNormalizeKraus_dsDist_le`, `HasKrausSpectralEnvelope.scalingMatrixExt_inv_bounds`, `approxFixedPt_perturb_ratio_bounds`, `operatorCapacity_continuity_of_cap_ge`.

**Literature-linked results**

- *theorem, close match* — Polynomial iteration bound reaching ε-doubly-stochastic distance under alternating normalization and quantitative continuity of positive operator capacity. (3 declarations; Sinkhorn 1964; Bhatia 2007)

**Sources**: [Bhatia 2007](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Sinkhorn 1964](https://doi.org/10.1214/aoms/1177703591), *A Relationship Between Arbitrary Positive Matrices and Doubly Stochastic Matrices*


### Classical Matrix Capacity, Approximate Fixed Points, and Tensor Multiplicativity

`PaperLib.LinearAlgebra.OperatorScaling.ClassicalCapacity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/OperatorScaling/ClassicalCapacity.lean) · 22 public theorems · 3 definitions · 1,372 lines

Flags: 1 formalization caveat

Quantitative theory of classical nonnegative matrix capacity and quantum operator capacity:

- Gurvits--Yianilos classical nonnegative matrix capacity $\mathrm{cap}_{\mathrm{cl}}(B)$, the doubly stochastic lower bound $\mathrm{cap}_{\mathrm{cl}}(D) \ge 1$, the Hall-marriage permanent deficit decomposition $B = \lambda D + Z$ with $\lambda \ge 1 - \sqrt{n \varepsilon}$, and almost-doubly-stochastic capacity lower bounds.
- Converse capacity-near-$1$ bound, $\varepsilon$-approximate fixed points $\mathrm{Fixed}(T_A, \varepsilon)$, and approximate capacity minimizer characterizations.
- Exact multiplicativity of operator capacity under Kronecker tensor products.

**Main declarations**

- `classicalCapacitySet`, `classicalCapacity`, `classicalCapacitySet_nonempty`, `bddBelow_classicalCapacitySet`, `classicalCapacity_nonneg`, `classicalCapacity_le_prod`, `one_le_classicalCapacity_of_mem_doublyStochastic`, `one_div_card_le_sum_col_sq_of_permanent_zero`.

**Literature-linked results**

- *theorem, close match* — Doubly stochastic lower bound cap_cl(D) ≥ 1, quantitative proximity to doubly stochasticity from near-unit capacity, and exact tensor-product multiplicativity of operator capacity. (5 declarations; Barvinok 2016; Sinkhorn & Knopp 1969; Bhatia 2007)

**Sources**: [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Bhatia 2007](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Barvinok 2016](https://doi.org/10.1007/978-3-319-51829-9), *Combinatorics and Complexity of Partition Functions*; [Sinkhorn & Knopp 1969](https://doi.org/10.1090/s0002-9947-1969-0233830-7), *Problems Involving Diagonal Products in Nonnegative Matrices*


### Commutative Matrix Rank, Bounded-Grid Non-Vanishing, and Fortin--Reutenauer Factorization

`PaperLib.LinearAlgebra.OperatorScaling.CommutativeRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/OperatorScaling/CommutativeRank.lean) · 21 public theorems · 6 definitions · 972 lines

Flags: 1 formalization caveat

Algebraic foundations linking commutative rational matrix rank, noncommutative inner rank, bounded integer polynomial non-vanishing, Amitsur--Levitzki polynomial non-vanishing, and Fortin--Reutenauer's factor-2 bound:

- `MvPolynomial.forall_rename_perm_eq_iff_isSymmetric`: permutation-invariant polynomials are precisely the symmetric polynomials.
- `MvPolynomial.exists_nat_eval_ne_zero_le_totalDegree`: over any characteristic-zero integral domain `R`, every nonzero `p : MvPolynomial σ R` is non-vanishing at a finitely supported tuple `a : σ → ℕ` satisfying `∑ i ∈ p.vars, a i ≤ p.totalDegree` and `∀ i, a i ≤ p.degreeOf i`.
- `Matrix.exists_matrix_eval_ne_zero_of_gt_half_degree`: over any field `F`, any nonzero noncommutative polynomial `f : FreeAlgebra F X` of total degree `≤ k` evaluates to a nonzero matrix on `Matrix (Fin d) (Fin d) F` whenever `k / 2 < d`.
- `Matrix.commPencil`, `Matrix.commRank`: commutative linear pencils and rational-function rank, determinantal submatrix characterizations, commutative nonsingularity equivalences, and maximal specialization rank `commRank M = sSup { (M.map (eval c)).rank | c : ι → F }`.
- `Matrix.noncommPencil`, `Matrix.innerRank`, `Matrix.IsFullMatrix`, and `Matrix.innerRank_noncommPencil_le_two_mul_commRank`: Cohn's inner rank over associative rings, universal division-ring rank bound `divRingRank (M.map φ) ≤ innerRank M`, and the Fortin--Reutenauer inequality `innerRank (noncommPencil A) ≤ 2 * commRank (commPencil A)`.

**Main declarations**

- `forall_rename_perm_eq_iff_isSymmetric`, `exists_nat_eval_ne_zero_le_totalDegree`, `exists_nat_eval_ne_zero_fintype`, `exists_matrix_eval_ne_zero_of_gt_half_degree`, `commPencil`, `map_eval_commPencil`, `commRank`, `le_commRank_iff_exists_submatrix_det_ne_zero`.

**Literature-linked results**

- *theorem, exact match* — Determinantal and evaluation characterizations of commutative pencil rank, division-ring rank bound by inner rank, and Fortin–Reutenauer's bound innerRank ≤ 2 · commRank. (4 declarations; Cohn 2006; Fortin & Reutenauer 2004)

**Sources**: [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Fortin & Reutenauer 2004](https://openalex.org/W2136276291), *Commutative/noncommutative rank of linear matrices and subspaces of matrices of low rank*


### Amitsur's Universal Free Skew Field and Hua's Identity

`PaperLib.LinearAlgebra.OperatorScaling.FreeSkewField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/OperatorScaling/FreeSkewField.lean) · 16 public theorems · 6 definitions · 542 lines

Constructs Amitsur's universal free skew field `FreeSkewField F X` (`F ⧏ X ⧐`) over any characteristic-zero field `F` and variable set `X` as the quotient of non-degenerate rational expressions modulo agreement on common matrix invertibility domains over `AlgebraicClosure F` (`\label{thm:la-opscaling-skewfield}(1)`). Establishes its `DivisionRing` and `Algebra F` structures, rational identity characterization, Hua's identity, and the injective `F`-algebra embedding `FreeAlgebra F X →ₐ[F] FreeSkewField F X`.

**Main declarations**

- `amitsurSetoid`, `FreeSkewField`, `toFreeSkewField`, `scalarRingHom`, `toFreeSkewField_eq_zero_iff_isRatIdentity`, `zero_ne_one_freeSkewField`, `var`, `hua_identity`.

**Literature-linked results**

- *theorem, exact match* — Rational-identity characterization of zero in the free skew field, Hua's division-ring identity, and injectivity of the free-algebra embedding. (3 declarations; Amitsur 1966; Cohn 2006)

**Sources**: [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Amitsur 1966](https://doi.org/10.1016/0021-8693(66)90004-4), *Rational identities and applications to algebra and geometry*


### Noncommutative Rational Expressions and the Generic Cyclic Division Algebra Bridge

`PaperLib.LinearAlgebra.OperatorScaling.GenericDivisionAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/OperatorScaling/GenericDivisionAlgebra.lean) · 17 public theorems · 25 definitions · 1,412 lines

Syntactic noncommutative rational expressions, partial matrix evaluation across algebraically closed extensions, closure properties of non-degenerate expressions, and the generic cyclic division subring specialization bridge:

- `NoncommRatExpr`: syntactic rational expressions (`const`, `var`, `neg`, `add`, `mul`, `inv`) with gate count `formulaSize`, constant predicate `AllConsts`, partial matrix evaluation `evalMatrix`, invertibility domain `InDomain`, generic non-degeneracy `IsNonDegenerate`, and universal matrix vanishing `IsRatIdentity`.
- Closure and equivalence properties of non-degenerate rational expressions: `isNonDegenerate_const`, `isNonDegenerate_var`, `IsNonDegenerate.neg`, `IsNonDegenerate.add`, `IsNonDegenerate.mul`, `isNonDegenerate_inv_of_not_isRatIdentity`, and transitivity of agreement on common matrix domains (`amitsur_rel_trans`).
- `exists_generic_divRing_eval`: generic cyclic division algebra specialization bridge constructing a division subring inside matrices over a rational function field that contains all generic rational evaluations, reflects nonzero elements to non-identities, and dominates all matrix block ranks.

**Main declarations**

- `NoncommRatExpr`, `formulaSize`, `one_le_formulaSize`, `AllConsts`, `evalMatrix`, `evalMatrix_inv_eq_some_iff`, `evalMatrix_inv_of_isUnit`, `InDomain`, `IsNonDegenerate`, `IsRatIdentity`.
- `IsNonDegenerate.add`, `IsNonDegenerate.mul`, `isNonDegenerate_inv_of_not_isRatIdentity`, `amitsur_rel_trans`, `exists_generic_divRing_eval`.

**Literature-linked results**

- *theorem, exact match* — Closure of non-degenerate rational expressions under inversion modulo rational identities, transitivity of Amitsur's relation, and generic division-ring evaluation. (3 declarations; Amitsur 1966; Cohn 2006)

**Sources**: [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Amitsur 1966](https://doi.org/10.1016/0021-8693(66)90004-4), *Rational identities and applications to algebra and geometry*


### Computable Effective Higman's Trick and Valiant Formula Linearization

`PaperLib.LinearAlgebra.OperatorScaling.HigmanLinearization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/OperatorScaling/HigmanLinearization.lean) · 25 public theorems · 17 definitions · 1,214 lines

Computable linearization of matrices of division-free noncommutative arithmetic formulas over a commutative ring `R`:

- `NoncommPolyFormula`: syntactic division-free formulas (`const`, `var`, `neg`, `add`, `mul`) with gate count `size`, multiplication-gate count `mulGates`, evaluations `eval` in `FreeAlgebra R X` and `evalMvPolynomial` in `MvPolynomial X R`, and constant predicate `AllConsts`.
- `NoncommPolyFormula.higmanLinearize`, `NoncommPolyFormula.higmanLinearize_spec`, and `NoncommPolyFormula.det_map_higmanLinearize`: computable Effective Higman's Trick transforming `M : Matrix (Fin m) (Fin n) (NoncommPolyFormula R X)` with `k = matrixMulGates M` multiplication gates into `(P, P⁻¹, Q, Q⁻¹, N)` over `FreeAlgebra R X` such that `P * padIdentity k (M.map eval) * Q = N.map eval`, every entry of `N` has `0` multiplication gates (`totalDegree ≤ 1`), constant bounds are preserved, and `det(P) = det(Q) = 1` under every commutative specialization.
- `NoncommPolyFormula.divRingRank_higmanLinearize` and `NoncommPolyFormula.commRank_higmanLinearize`: exact preservation of division-ring rank corank (`divRingRank = divRingRank + k`) and commutative rational rank corank (`commRank = commRank + k`).
- `NoncommPolyFormula.valiantLinearize` and `NoncommPolyFormula.det_valiantLinearize`: Valiant's universal determinantal completeness for division-free formulas (`det(valiantLinearize φ) = φ.evalMvPolynomial` of size `1 + φ.mulGates ≤ φ.size`).

**Main declarations**

- `NoncommPolyFormula`, `size`, `mulGates`, `mulGates_lt_size`, `eval`, `evalMvPolynomial`, `AllConsts`, `allConsts_true`.

**Literature-linked results**

- *theorem, exact match* — Correctness of Higman and Valiant linearizations preserving determinant, commutative rank, and division-ring rank. (5 declarations; Higman 1940; Cohn 2006)

**Sources**: [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Higman 1940](https://doi.org/10.1112/plms/s2-46.1.231), *The Units of Group-Rings*


### Completely Positive Kraus Operators, Normalizations, and Quantum Rank Reduction

`PaperLib.LinearAlgebra.OperatorScaling.KrausOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/OperatorScaling/KrausOperator.lean) · 68 public theorems · 17 definitions · 1,253 lines

Foundational matrix-level theory of completely positive Kraus operators $T_A(X) = \sum_{i \in \iota} A_i X A_i^\dagger$ on $M_n(\mathbb{C})$, developing Hilbert--Schmidt duality, bridge theorems to `CStarMatrix.krausMap`, left-right operator scaling and trace/unital normalizations via spectral positive-definite inverse square roots, Kronecker tensor products of Kraus families, distance to double stochasticity, $c$-rank-decreasing operators and their subspace image characterization, dual rank-decreasing symmetry, and the quantum block-lifting reduction from $c$-rank-decreasing to $1$-rank-decreasing completely positive maps.

**Main declarations**

- `krausApply`, `krausApply_zero`, `krausApply_add`, `krausApply_smul`, `krausMapLin`, `krausMapLin_apply`, `dualKraus`, `dualKraus_apply`.

**Literature-linked results**

- *theorem, close match* — Trace-preserving/unital normalization invariants, duality and scaling invariance of rank-decreasingness, and reduction of c-rank-decreasingness to rank-decreasingness via quantum rank lift. (5 declarations; Paulsen 2003; Bhatia 2007; Ivanyos, Qiao & Subrahmanyam 2016)

**Sources**: [Paulsen 2003](https://doi.org/10.1017/cbo9780511546631), *Completely Bounded Maps and Operator Algebras*; [Bhatia 2007](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Størmer 2012](https://doi.org/10.1007/978-3-642-34369-8), *Positive Linear Maps of Operator Algebras*; [Choi 1975](https://doi.org/10.1016/0024-3795(75)90075-0), *Completely positive linear maps on complex matrices*; [Ivanyos, Qiao & Subrahmanyam 2016](https://doi.org/10.1007/s00037-016-0143-x), *Non-commutative Edmonds’ problem and matrix semi-invariants*


### Noncommutative Matrix Rank, Cohn's Inner Rank Equality, and Singularity Equivalences

`PaperLib.LinearAlgebra.OperatorScaling.NoncommRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/OperatorScaling/NoncommRank.lean) · 20 public theorems · 5 definitions · 1,485 lines

Develops noncommutative matrix rank $\mathrm{ncrk}(M)$ over `FreeSkewField F X` for characteristic-zero fields $F$: Cohn's inner-rank equality on degree-$\le 1$ matrices, shrunk-subspace and Hall zero-block characterizations, Fortin--Reutenauer's factor-$2$ bound, Higman co-rank preservation, and generic sandwich fullness reduction.

**Main declarations**

- `ncRank`, `ncRank_le_innerRank`, `ncRank_le_card_cols`, `ncRank_le_card_rows`, `isUnit_map_toFreeSkewField_iff_ncRank_eq`, `rank_evalMatrixBlock_le_mul_ncRank`, `dvd_maxBlowupRank_of_charZero`, `not_hasCShrunkSubspace_iff_exists_blowup_rank_of_charZero`.

**Literature-linked results**

- *theorem, exact match* — Cohn's equality ncrk = innerRank on affine linear pencils, Hall zero-block / shrunk-subspace singularity equivalences, Fortin–Reutenauer factor-2 bound, and Higman linearization rank preservation. (8 declarations; Cohn 2006; Fortin & Reutenauer 2004; Ivanyos, Qiao & Subrahmanyam 2016)

**Sources**: [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*; [Fortin & Reutenauer 2004](https://openalex.org/W2136276291), *Commutative/noncommutative rank of linear matrices and subspaces of matrices of low rank*; [Ivanyos, Qiao & Subrahmanyam 2016](https://doi.org/10.1007/s00037-016-0143-x), *Non-commutative Edmonds’ problem and matrix semi-invariants*


### Computable Affine Matrix-Pencil Linearization of Noncommutative Rational Expressions

`PaperLib.LinearAlgebra.OperatorScaling.RationalLinearization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/OperatorScaling/RationalLinearization.lean) · 20 public theorems · 8 definitions · 1,320 lines

Constructs a computable affine matrix-pencil linearization `NoncommRatExpr.linearize` of size `s ≤ 2 * r.formulaSize` over `FreeAlgebra R X` (`\label{thm:la-opscaling-skewfield}(2)`), whose inverse top-right entry recovers the rational expression across all matrix invertibility domains and in `FreeSkewField F X`. Consequently, rational identity testing and domain non-degeneracy reduce to matrix-pencil invertibility over `FreeSkewField F X`.

**Main declarations**

- `subexprs`, `self_mem_subexprs`, `linearizeSize`, `two_le_linearizeSize`, `linearizeFormulaMat`, `linearizeFormula`, `linearize`, `linearize_fst_le_two_mul_formulaSize`.

**Literature-linked results**

- *theorem, exact match* — Size bound s ≤ 2 · formulaSize, degree-≤ 1 property, recovery of matrix and free-skew-field evaluation via inverse top-right entry, and reduction of rational identity testing to invertibility. (5 declarations; Cohn 2006; Amitsur 1966)

**Sources**: [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*; [Amitsur 1966](https://doi.org/10.1016/0021-8693(66)90004-4), *Rational identities and applications to algebra and geometry*


### Scaling Matrix Recurrences, Evolution Identities, and Truncation Stability

`PaperLib.LinearAlgebra.OperatorScaling.ScalingStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/OperatorScaling/ScalingStability.lean) · 20 public theorems · 5 definitions · 925 lines

Quantitative stability and algebraic evolution of the unnormalized scaling recurrence $S_0 = T_A^*(I)$, $S_j = T_A(S_{j-1}^{-1})$ ($j$ odd), $S_j = T_A^*(S_{j-1}^{-1})$ ($j$ even), and its perturbed counterpart $U_j$:

- Positivity and exponential spectral/entrywise bounds `(α ^ (j + 1))⁻¹ ≤ l(S_j)`, `u(S_j) ≤ α ^ (j + 1)`, and `‖S_j k l‖ ≤ α ^ (j + 1)`.
- Perturbed scaling stability (`perturbedScalingSeq_bounds`) and geometric spectral difference bounds `‖S_j - U_j‖ ≤ (2 * α) ^ ((2 * t + 1) * (t + 1)) * δ`.
- Exact evolution identities expressing `dsDist (iterNormalizeKraus j A)` and `operatorCapacity (iterNormalizeKraus r A)` in terms of `scalingMatrixExt`, approximate fixed point extraction `isApproxFixedPt_of_dsDist_iterNormalizeKraus_le`, and quantitative truncation stability of double-stochasticity distance (`abs_dsDist_sub_perturbedDsDist_le`).

**Main declarations**

- `scalingMatrixSeq`, `scalingMatrixExt`, `posDef_scalingMatrixSeq`, `posDef_scalingMatrixExt`, `HasKrausSpectralEnvelope.scalingMatrixSeq_bounds`, `perturbedScalingSeq`, `perturbedScalingExt`, `perturbedDsDist`.

**Literature-linked results**

- *theorem, close match* — Two-sided Loewner bounds, perturbation stability of scaling iterates, and exact correspondence with normalized operator scaling distance and capacity. (5 declarations; Bhatia 2007; Horn & Johnson 2013)

**Sources**: [Bhatia 2007](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Shrunk Subspaces, Integral Capacity Lower Bounds, Null-Cones, and Bit-Complexity Continuity

`PaperLib.LinearAlgebra.OperatorScaling.ShrunkSubspace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/OperatorScaling/ShrunkSubspace.lean) · 16 public theorems · 1 definitions · 862 lines

Unifies the algebraic theory of shrunk subspaces and bounded integer Kronecker blow-ups with the analytic theory of operator capacity, left-right $\mathrm{SL}_n(\mathbb{C})$ null-cones, and spectral perturbation stability:

- Equivalence between $c$-rank-decreasing completely positive maps and $c$-shrunk subspaces of both $A$ and $A^\dagger$ (`\label{thm:la-opscaling-rank-lift}(1)`).
- Exponential capacity lower bounds $\mathrm{cap}(T_A) \ge n^{-2 n}$ and $\mathrm{cap}(T_R) \ge \exp(-4 n \ln(M m n))$ for rank-non-decreasing integer Kraus operators (`\label{thm:la-opscaling-cap-lb}(2)`), together with dimension-controlled rational capacity lower bounds independent of the number of Kraus operators.
- Complete equivalence over $\mathbb{C}$ between rank-decreasing Kraus maps, shrunk subspaces, vanishing capacity $\mathrm{cap}(T_A) = 0$, membership in the left-right $\mathrm{SL}_n(\mathbb{C}) \times \mathrm{SL}_n(\mathbb{C})$ null-cone, and vanishing of all Kronecker blow-up determinants (`\label{thm:la-opscaling-cap-lb}(3)`).
- Explicit polynomial continuity of operator capacity for bit-bounded rational Kraus tuples under arbitrary complex perturbations (`\label{thm:la-opscaling-stability}(3)`).

**Main declarations**

- `isCRankDecreasingKraus_iff_hasCShrunkSubspace`, `hasCShrunkSubspace_dualKraus_iff`, `isCRankDecreasingKraus_iff_hasCShrunkSubspace_dualKraus`, `isRankDecreasingKraus_iff_hasShrunkSubspace`, `operatorCapacity_ge_of_intKraus`, `operatorCapacity_rightNormalize_ge_exp`, `operatorCapacity_eq_zero_iff_isRankDecreasingKraus`, `inLeftRightNullCone_iff_isRankDecreasingKraus`, `inLeftRightNullCone_iff_inAlgLeftRightNullCone`, `inAlgLeftRightNullCone_iff_hasShrunkSubspace`.

**Literature-linked results**

- *theorem, exact match* — Hilbert–Mumford / Gurvits equivalences between zero operator capacity, rank-decreasing Kraus maps, shrunk subspaces, vanishing of all blow-up determinants, and analytic/algebraic SL_n null cones, plus integer lower bound and global continuity. (8 declarations; Derksen & Makam 2017; Ivanyos, Qiao & Subrahmanyam 2016; Bhatia 2007)

**Sources**: [Bhatia 2007](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*; [Derksen & Makam 2017](https://doi.org/10.1016/j.aim.2017.01.018), *Polynomial degree bounds for matrix semi-invariants*; [Ivanyos, Qiao & Subrahmanyam 2016](https://doi.org/10.1007/s00037-016-0143-x), *Non-commutative Edmonds’ problem and matrix semi-invariants*


### Extremal Eigenvalues, Spectral Operator Norm, and Kraus Conditioning Bounds

`PaperLib.LinearAlgebra.OperatorScaling.SpectralNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/OperatorScaling/SpectralNorm.lean) · 30 public theorems · 3 definitions · 971 lines

Spectral-norm and Loewner-order foundations for matrix and operator scaling on $M_n(\mathbb{C})$:

- Extremal eigenvalues `IsHermitian.minEigenvalue` ($l(X)$) and `IsHermitian.maxEigenvalue` ($u(X)$) of Hermitian matrices, their Loewner-order characterizations, exact spectral-norm identities in `Matrix.Norms.L2Operator` (`‖X‖ = u(X)` and `‖X⁻¹‖ = l(X)⁻¹` for positive definite $X$), entrywise vs spectral norm comparisons, trace-square perturbation bounds, and positive-definite determinant ratio bounds.
- Integer positive-definite eigenvalue conditioning bounds, operator spectral envelopes `HasKrausSpectralEnvelope`, integer Kraus conditioning theorems, and completely positive spectral Lipschitz and perturbation bounds.

**Main declarations**

- `IsHermitian.minEigenvalue_eq_inf'`, `IsHermitian.maxEigenvalue_eq_sup'`, `posSemidef_sub_smul_one_iff_le_minEigenvalue`, `posSemidef_smul_one_sub_iff_maxEigenvalue_le`, `HasKrausSpectralEnvelope`, `krausConditioningAlphaGen`.

**Literature-linked results**

- *theorem, close match* — Trace–spectral-norm bound, determinant perturbation inequality on positive-definite matrices, integer PD eigenvalue bounds, and Kraus conditioning estimates. (5 declarations; Horn & Johnson 2013; Bhatia 2007)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Bhatia 2007](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*


### Shrunk Subspaces, Symbol Division Algebras, and Bounded Integer Blow-Up Witnesses

`PaperLib.LinearAlgebra.OperatorScaling.SymbolDivisionAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/OperatorScaling/SymbolDivisionAlgebra.lean) · 25 public theorems · 17 definitions · 961 lines

Algebraic and division-ring foundations for operator scaling, blow-up rank divisibility, bidiagonal Wong augmentation, characteristic-zero field descent, and bounded integer blow-up witnesses.

**Main declarations**

- `IsCShrunkSubspace`, `HasCShrunkSubspace`, `HasShrunkSubspace`, `hasCShrunkSubspace_zero`, `hasCShrunkSubspace_mono`, `hasCShrunkSubspace_scale_iff`, `hasCShrunkSubspace_smul_iff`, `hasCShrunkSubspace_transpose_iff`.

**Literature-linked results**

- *theorem, exact match* — Weyl commutation relations and division-algebra / central-simple spanning property of the cyclic symbol algebra. (5 declarations; Lam 1999; Ivanyos, Qiao & Subrahmanyam 2016)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*; [Ivanyos, Qiao & Subrahmanyam 2016](https://doi.org/10.1007/s00037-016-0143-x), *Non-commutative Edmonds’ problem and matrix semi-invariants*


