# Nonnegative Tensor

Area `PaperLib.LinearAlgebra.NonnegativeTensor` of DeepMind's PaperLib: 24 modules, 1,047 public theorems, 176 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AllOnesSpectrum` | 9 | Spectrum and Characteristic Polynomial of the All-Ones Hypermatrix |
| `Basic` | 156 | Order-`r` Hypermatrices, Shao General Products, Kronecker Products, and Spectral Radius |
| `CharacteristicPoly` | 39 | Hypermatrix Determinants, Characteristic Polynomials, and E-Characteristic Polynomials |
| `CollatzWielandt` | 38 | Collatz–Wielandt Min-Max Characterization for Nonnegative Order-`r` Hypermatrices |
| `DegreeBound` | 23 | Digraph Conditions, Yuan–He–You Degree Bound, and Matrix Primitive Indices |
| `Determinant` | 37 | Hypermatrix Determinants, Resultant Uniqueness, and Eigenvalue Characteristic Polynomials |
| `DifferentialTrace` | 29 | Formal Log-Determinants and Morozov–Shakirov Differential Traces |
| `Digraph` | 49 | Associated Digraph, Slice Sums, and Diagonal Similarity for Hypermatrices |
| `Inverse` | 103 | Tensor Reindexing, Zero-Based Reducibility, Left/Right Inverses, and M-Tensors |
| `MTensorEquation` | 24 | Z-Tensor and Nonsingular M-Tensor Equations over the Nonnegative Orthant |
| `MorozovShakirov` | 3 | Morozov–Shakirov Resultant Trace Formula and Shao–Qi–Hu Spectral Moment Identity |
| `OrderLifting` | 26 | Order Lifting, Majorization Equivalence, and Irreducibility Bridges for Nonnegative Tensors |
| `PerronFrobenius` | 59 | Perron–Frobenius Theory, Qi's Variational Characterization, and Kronecker Spectral Radius |
| `Primitivity` | 101 | Shao Tensor Powers, Majorization Matrices, Essential Positivity, and Primitivity |
| `Reachability` | 33 | Reachability Sets and $j$-Primitivity for Nonnegative Hypermatrices |
| `SemiSymmetric` | 44 | Semi-Symmetric Hypermatrices, Semi-Symmetrization, and Vector Contraction Calculus |
| `ShaoConjugation` | 41 | Contraction Polynomials, Vertex Pushforward, and Shao's Bilateral Conjugation |
| `StrongPrimitivity` | 19 | Strong Primitivity and Strongly Primitive Degree of Nonnegative Hypermatrices |
| `TraceFormula` | 22 | The Shao–Qi–Hu Combinatorial Trace Formula and `r`-Symmetric Characteristic Polynomials |
| `TraceSum` | 45 | Hypermatrix Spectral Moments, Shao–Qi–Hu Trace Sums, and Standard-Axiom Base Cases |
| `WeakPerron` | 55 | Mode-Permutation Transposition, Digraph Connectivity, and Weak Perron–Frobenius Theory |
| `WeaklyIrreducible` | 17 | Perron–Frobenius Theory for Weakly Irreducible Nonnegative Hypermatrices |
| `WielandtMatrix` | 20 | Matrix Zero-Nonzero Patterns, Primitive Indices, and Wielandt's Extremal Matrix |
| `ZEigenvalue` | 55 | Irreducibility, Matrix-Contraction Weak Irreducibility, and Z-Eigenpairs of Hypermatrices |

### Spectrum and Characteristic Polynomial of the All-Ones Hypermatrix

`PaperLib.LinearAlgebra.NonnegativeTensor.AllOnesSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NonnegativeTensor/AllOnesSpectrum.lean) · 9 public theorems · 8 definitions · 1,481 lines

Develops the hyperdeterminant–resultant determinant bridge, base-case characteristic polynomials, sharpness witnesses, Cooper–Dutle all-ones characteristic polynomial formula, and multinomial root-multiplicity identity for the order-`k` all-ones hypermatrix `allOnesTensor k V` over `ℂ` under standard Lean axioms:

1. **Unconditional determinant bridge and base cases (under standard Lean axioms)**:
- `Hypermatrix.resultantDet_fin_eq_hyperdet` and `Hypermatrix.resultantDet_eq_hyperdet`: coordinate identification between `Hypermatrix.resultantDet` and `Hypermatrix.hyperdet`.
- `Hypermatrix.charPoly_allOnesTensor_two`: at order `k = 2` over any commutative ring `R` and nonempty finite vertex type `V`, `(allOnesTensor 2 V).charPoly = X ^ (|V| - 1) * (X - C |V|)`.
- `Hypermatrix.charPoly_allOnesTensor_fin_two`: at dimension `n = 2` for every order `k ≥ 2`, `(allOnesTensor k (Fin 2)).charPoly =` `X ^ (k - 1) * ∏ j : Fin (k - 1), (X - C ((1 + ζ^j)^(k-1)))` where `ζ = exp (2 π i / (k - 1))`, proved directly via Sylvester resultant identities.
- Sharpness witnesses `Hypermatrix.charPoly_allOnesTensor_fin_one`, `Hypermatrix.not_isRoot_zero_charPoly_allOnesTensor_fin_one`, and `Hypermatrix.charPoly_unitTensor_fin_two_ne_charPoly_allOnesTensor`.
2. **Cooper–Dutle all-ones characteristic polynomial theorem (under standard Lean axioms)**:
- `Hypermatrix.charPoly_allOnesTensor` (Cooper & Dutle 2015, *Linear Multilinear Algebra* 63(5):956–970, Theorem 3.3): complete factorization of `(allOnesTensor k V).charPoly` for `2 ≤ Fintype.card V` and `2 ≤ k` over `ℂ`, proved unconditionally via multivariate Macaulay resultant elimination with auxiliary diagonal parameters `s_0, ..., s_{n-1}`.
3. **Multinomial factorization**:
- `Hypermatrix.pow_charPoly_allOnesTensor_eq_prod_multinomial`: grouping the `(k - 1)`-th power of `(allOnesTensor k V).charPoly` by root-of-unity frequency vectors in `Finset.piAntidiag Finset.univ (Fintype.card V)` with exact multinomial exponents.

**Main declarations**

- `Hypermatrix.resultantDet_fin_eq_hyperdet`, `Hypermatrix.resultantDet_eq_hyperdet`.
- `Hypermatrix.charPoly_allOnesTensor_two`, `Hypermatrix.charPoly_allOnesTensor_fin_two`.
- `Hypermatrix.charPoly_allOnesTensor_fin_one`, `Hypermatrix.not_isRoot_zero_charPoly_allOnesTensor_fin_one`, `Hypermatrix.charPoly_unitTensor_fin_two_ne_charPoly_allOnesTensor`.
- `Hypermatrix.charPoly_allOnesTensor`.
- `Hypermatrix.pow_charPoly_allOnesTensor_eq_prod_multinomial`.

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Cooper & Dutle 2012](https://doi.org/10.1016/j.laa.2011.11.018), *Spectra of uniform hypergraphs*; [Qi 2005](https://doi.org/10.1016/j.jsc.2005.05.007), *Eigenvalues of a real supersymmetric tensor*; [Hu, Huang, Ling & Qi 2013](https://doi.org/10.1016/j.jsc.2012.10.001), *On determinants and eigenvalue theory of tensors*


### Order-`r` Hypermatrices, Shao General Products, Kronecker Products, and Spectral Radius

`PaperLib.LinearAlgebra.NonnegativeTensor.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NonnegativeTensor/Basic.lean) · 156 public theorems · 27 definitions · 1,068 lines

Flags: 3 formalization caveats

Foundational Layer 3 theory for order-`r` hypermatrices (tensors) on an arbitrary index type `V` over a scalar type `R`, modeled canonically as `Hypermatrix r V R := (Fin r → V) → R`.

**Main declarations**

- `Hypermatrix`, `Hypermatrix.consIdx`, `Hypermatrix.equivCons`, `Hypermatrix.powVec`: order-`r` hypermatrix carrier, head-tail multi-index equivalence, and entrywise vector power.
- `Hypermatrix.IsSymmetric`, `Hypermatrix.IsNonneg`, `Hypermatrix.diagonalTensor`, `Hypermatrix.unitTensor`, `Hypermatrix.allOnesTensor`, `Hypermatrix.allDistinctTensor`: mode-permutation symmetry, entrywise nonnegativity, and canonical hypermatrices.
- `Hypermatrix.contract`, `Hypermatrix.eval`, `Hypermatrix.vecToTensor`, `Hypermatrix.generalMul`, `Hypermatrix.generalMulTensor`: `(r - 1)`-fold vector contraction, degree-`r` homogeneous form, and Shao's general tensor product.
- `Hypermatrix.kronecker`, `Hypermatrix.kroneckerVec`, `Hypermatrix.generalMulTensor_kronecker`: Kronecker (direct) product of hypermatrices and vectors, mixed-product law, and contractions.
- `Hypermatrix.IsEigenvector`, `Hypermatrix.IsEigenvalue`, `Hypermatrix.IsEigenvector.kronecker`, `Hypermatrix.IsEigenvalue.kronecker`, `Hypermatrix.toComplex`, `Hypermatrix.spectralRadius`: Qi–Lim eigenpairs, Kronecker eigenpair multiplicativity, complexification, and spectral radius.
- `Hypermatrix.nonnegOrthant`, `Hypermatrix.posOrthant`, `Hypermatrix.unitSphereNonneg`, `Hypermatrix.uniformVec`, `Hypermatrix.isCompact_unitSphereNonneg`, `Hypermatrix.continuous_eval`, `Hypermatrix.hasDerivAt_eval_add_smul_single`: orthants, compact nonnegative `ℓ_r` unit sphere, uniform sphere vector, continuity of `eval`, and exact coordinate directional derivative.

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Qi 2005](https://doi.org/10.1016/j.jsc.2005.05.007), *Eigenvalues of a real supersymmetric tensor*; [Chang, Pearson & Zhang 2008](https://doi.org/10.4310/cms.2008.v6.n2.a12), *Perron-Frobenius theorem for nonnegative tensors*; [Shao 2013](https://doi.org/10.1016/j.laa.2013.07.010), *A general product of tensors with applications*


### Hypermatrix Determinants, Characteristic Polynomials, and E-Characteristic Polynomials

`PaperLib.LinearAlgebra.NonnegativeTensor.CharacteristicPoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NonnegativeTensor/CharacteristicPoly.lean) · 39 public theorems · 7 definitions · 1,296 lines

Develops Macaulay-resultant-based hypermatrix determinants (`Hypermatrix.resultantDet`), Qi–Cooper–Dutle characteristic polynomials (`Hypermatrix.charPoly`), algebraic E-eigenpairs and E-eigenvalues (`Hypermatrix.IsEEigenpair`, `Hypermatrix.IsEEigenvalue`), and Qi's E-characteristic polynomials (`Hypermatrix.eCharPoly`) over arbitrary commutative rings and finite index types under standard Lean axioms.

**Main declarations**

- `Hypermatrix.resultantDet`, `Hypermatrix.resultantDet_eq_multivariateResultant`, `Hypermatrix.map_resultantDet`, `Hypermatrix.resultantDet_pushforward`, `Hypermatrix.resultantDet_unitTensor`, `Hypermatrix.resultantDet_smul`, `Hypermatrix.resultantDet_ofMatrix`, `Hypermatrix.resultantDet_shaoConj`, `Hypermatrix.resultantDet_eq_zero_iff_exists_nonzero_contract_eq_zero`: order-`r` (`2 ≤ r`, `[Nonempty V]`) hypermatrix determinant via `PaperLib.MvPolynomial.multivariateResultant`, coinciding with `Matrix.det` at `r = 2`, vanishing iff `contract A x = 0` has a nonzero solution over `[IsAlgClosed K]`, and transforming under `shaoConj Q` by `Q.det ^ (r * (r - 1) ^ (Fintype.card V - 1))`.
- `Hypermatrix.charPoly`, `Hypermatrix.map_charPoly`, `Hypermatrix.charPoly_pushforward`, `Hypermatrix.charPoly_ofMatrix`, `Hypermatrix.eval_charPoly`, `Hypermatrix.isEigenvalue_iff_isRoot_charPoly`, `Hypermatrix.IsEigenvalue.isRoot_charPoly`, `Hypermatrix.charPoly_shaoConj`: tensor characteristic polynomial `resultantDet (X • unitTensor - C A)` whose roots over `[IsAlgClosed K]` are the H-eigenvalues of `A`, invariant under `pushforward` and orthogonal conjugations fixing `unitTensor r V`.
- `Hypermatrix.IsEEigenpair`, `Hypermatrix.IsEEigenvalue`, `Hypermatrix.isEEigenpair_real_iff_isZ2Eigenpair`, `Hypermatrix.IsEEigenpair.shaoConj`, `Hypermatrix.IsEEigenpair.of_shaoConj`, `Hypermatrix.isEEigenvalue_shaoConj_iff`: Qi's algebraic E-eigenpairs (`x ⬝ᵥ x = 1 ∧ contract A x = μ • x`) and E-eigenvalues over commutative semirings, identifying over `ℝ` with `IsZ2Eigenpair` and invariant under orthogonal Shao conjugation `Q * Qᵀ = 1` over commutative rings.
- `Hypermatrix.eCharPoly`, `Hypermatrix.eCharPoly_eq_even`, `Hypermatrix.eCharPoly_eq_odd`, `Hypermatrix.map_eCharPoly`, `Hypermatrix.eCharPoly_pushforward`, `Hypermatrix.eCharPoly_shaoConj`, `Hypermatrix.isRoot_eCharPoly_of_dotProduct_eq_one`, `Hypermatrix.IsEEigenvalue.isRoot_eCharPoly`, `Hypermatrix.eCharPoly_ofMatrix`, `Hypermatrix.eCharPoly_two_eq_neg_one_pow_mul_charPoly`, `Hypermatrix.exists_eCharPoly_ne_charPoly_matrix_odd`, `Hypermatrix.eCharPoly_givens_unitTensor_three_eq`: Qi's even-order and odd-order E-characteristic polynomial, invariant under arbitrary orthogonal conjugations `Q * Qᵀ = 1`, vanishing at E-eigenvalues over fields, and satisfying `eCharPoly = C ((-1) ^ Fintype.card V) * charPoly` at order `r = 2`.

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Qi 2005](https://doi.org/10.1016/j.jsc.2005.05.007), *Eigenvalues of a real supersymmetric tensor*; [Cooper & Dutle 2012](https://doi.org/10.1016/j.laa.2011.11.018), *Spectra of uniform hypergraphs*; [Hu, Huang, Ling & Qi 2013](https://doi.org/10.1016/j.jsc.2012.10.001), *On determinants and eigenvalue theory of tensors*; [Shao 2013](https://doi.org/10.1016/j.laa.2013.07.010), *A general product of tensors with applications*


### Collatz–Wielandt Min-Max Characterization for Nonnegative Order-`r` Hypermatrices

`PaperLib.LinearAlgebra.NonnegativeTensor.CollatzWielandt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NonnegativeTensor/CollatzWielandt.lean) · 38 public theorems · 2 definitions · 889 lines

Flags: 2 formalization caveats

General Collatz–Wielandt variational characterizations of the spectral radius `A.spectralRadius` for arbitrary (possibly non-symmetric and reducible) entrywise nonnegative order-`r` hypermatrices `Hypermatrix r V ℝ` (`2 ≤ r`) on finite index sets `V`, following Yang and Yang (2010, Theorem 5.3) and building on `PaperLib.LinearAlgebra.NonnegativeTensor.WeakPerron` under standard Lean axioms.

**Main declarations**

- `Hypermatrix.collatzMinRatio`, `Hypermatrix.collatzMinRatio_def`, `Hypermatrix.collatzMinRatio_le_div_of_pos`, `Hypermatrix.le_collatzMinRatio_iff_of_pos`, `Hypermatrix.exists_mem_eq_collatzMinRatio_of_pos`, `Hypermatrix.collatzMinRatio_smul`, `Hypermatrix.collatzMinRatio_mono`, `Hypermatrix.collatzMinRatio_eq_of_isEigenvector`.
- `Hypermatrix.collatzMaxRatio`, `Hypermatrix.collatzMaxRatio_def`, `Hypermatrix.div_le_collatzMaxRatio_of_mem_posOrthant`, `Hypermatrix.collatzMaxRatio_le_iff_of_mem_posOrthant`, `Hypermatrix.exists_mem_eq_collatzMaxRatio_of_mem_posOrthant`, `Hypermatrix.collatzMaxRatio_smul`, `Hypermatrix.collatzMaxRatio_mono`, `Hypermatrix.collatzMaxRatio_eq_of_isEigenvector`, `Hypermatrix.collatzMinRatio_le_collatzMaxRatio`.
- `Hypermatrix.collatzMinRatio_le_spectralRadius`, `Hypermatrix.exists_contract_le_spectralRadius_mul_pow`, `Hypermatrix.exists_collatzMinRatio_eq_spectralRadius`, `Hypermatrix.isGreatest_collatzMinRatio_nonnegOrthant`, `Hypermatrix.spectralRadius_eq_sSup_collatzMinRatio`.
- `Hypermatrix.spectralRadius_le_collatzMaxRatio`, `Hypermatrix.exists_spectralRadius_mul_pow_le_contract`, `Hypermatrix.isGLB_collatzMaxRatio_posOrthant`, `Hypermatrix.spectralRadius_eq_sInf_collatzMaxRatio`, `Hypermatrix.spectralRadius_mono_of_isNonneg`.
- `Hypermatrix.spectralRadius_diagonalTensor`, `Hypermatrix.spectralRadius_diagonalTensor_fin_two`, `Hypermatrix.collatzMinRatio_diagonalTensor_fin_two_gap`, `Hypermatrix.finTwoUpperWitness_collatzMaxRatio_pos`.

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Lemmens & Nussbaum 2012](https://doi.org/10.1017/cbo9781139026079), *Nonlinear Perron–Frobenius Theory*; [Yang & Yang 2010](https://doi.org/10.1137/090778766), *Further Results for Perron–Frobenius Theorem for Nonnegative Tensors*; [Chang, Pearson & Zhang 2008](https://doi.org/10.4310/cms.2008.v6.n2.a12), *Perron-Frobenius theorem for nonnegative tensors*; [Ng, Qi & Zhou 2009](https://doi.org/10.1137/09074838x), *Finding the Largest Eigenvalue of a Nonnegative Tensor*


### Digraph Conditions, Yuan–He–You Degree Bound, and Matrix Primitive Indices

`PaperLib.LinearAlgebra.NonnegativeTensor.DegreeBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NonnegativeTensor/DegreeBound.lean) · 23 public theorems · 3 definitions · 895 lines

Layer 3 theory completing `PaperLib.LinearAlgebra.NonnegativeTensor.Reachability` and `PaperLib.LinearAlgebra.NonnegativeTensor.WielandtMatrix`:

1. **Reversed support digraph properties** (`Hypermatrix.IsPrimitive.one_le_outDegree`, `Hypermatrix.IsPrimitive.outNeighborSet_ne_singleton`, `Hypermatrix.IsPrimitive.exists_two_le_outDegree`): for every primitive hypermatrix `A` of order `m ≥ 2` on finite `V`, in `D = (A.majorizationMatrix).supportDigraph.reverse`, every vertex has out-degree at least `1`, no vertex has `{j}` as its out-neighborhood when `2 ≤ Fintype.card V`, and at least one vertex has out-degree at least `2`.
2. **Yuan–He–You primitive degree bound** (`Hypermatrix.IsPrimitive.primitiveDegree_le_sq_sub_one_add_one`): for every primitive order-`m` (`2 ≤ m`) hypermatrix `A` on nonempty finite `V`, `A.primitiveDegree ≤ (Fintype.card V - 1) ^ 2 + 1`.
3. **Matrix reachability, order-`2` bridge, and Wielandt's bound**: `Matrix.reachSet`, `Matrix.mem_reachSet_iff_nonempty_arrowWalk`, order-`2` bridge via `Hypermatrix.ofMatrix` (`Hypermatrix.ofMatrix_isPrimitive_iff`, `Hypermatrix.ofMatrix_primitiveDegree`), and Wielandt's matrix bound `Matrix.IsPrimitive.primitiveIndex_le_sq_sub_one_add_one`.
4. **Concrete `Fin 3` witnesses**: `Hypermatrix.wielandtOrderThreeFinThree` attaining `(3 - 1) ^ 2 + 1 = 5`, and `Hypermatrix.cyclicOrderThreeFinThree` showing positive out-degree everywhere is insufficient for primitivity.

**Main declarations**

- `Hypermatrix.outNeighborSet_majorizationMatrix_supportDigraph_reverse`, `Hypermatrix.outDegree_majorizationMatrix_supportDigraph_reverse`, `Hypermatrix.IsPrimitive.one_le_outDegree`, `Hypermatrix.IsPrimitive.outNeighborSet_ne_singleton`, `Hypermatrix.IsPrimitive.exists_two_le_outDegree`
- `Hypermatrix.IsPrimitive.indexPrimitiveDegree_le_sq_sub_one_add_one`, `Hypermatrix.IsPrimitive.primitiveDegree_le_sq_sub_one_add_one`
- `Matrix.reachSet`, `Matrix.mem_reachSet_iff_nonempty_arrowWalk`, `Matrix.primitiveIndex_eq_zero_of_nonneg_of_not_isPrimitive`, `Hypermatrix.ofMatrix_isPrimitive_iff`, `Hypermatrix.ofMatrix_primitiveDegree`, `Matrix.IsPrimitive.primitiveIndex_le_sq_sub_one_add_one`
- `Hypermatrix.wielandtOrderThreeFinThree`, `Hypermatrix.primitiveDegree_wielandtOrderThreeFinThree`, `Hypermatrix.cyclicOrderThreeFinThree`, `Hypermatrix.not_isPrimitive_cyclicOrderThreeFinThree`

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Chang, Pearson & Zhang 2011](https://doi.org/10.1137/100807120), *Primitivity, the Convergence of the NQZ Method, and the Largest Eigenvalue for Nonnegative Tensors*; [Shao 2013](https://doi.org/10.1016/j.laa.2013.07.010), *A general product of tensors with applications*; [Wielandt 1950](https://doi.org/10.1007/bf02230720), *Unzerlegbare, nicht negative Matrizen*


### Hypermatrix Determinants, Resultant Uniqueness, and Eigenvalue Characteristic Polynomials

`PaperLib.LinearAlgebra.NonnegativeTensor.Determinant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NonnegativeTensor/Determinant.lean) · 37 public theorems · 10 definitions · 1,308 lines

Flags: 2 formalization caveats

Tensor determinant, Macaulay resultant construction, characteristic polynomial, and eigenvalue multiset spectrum for order-`m` hypermatrices `Hypermatrix m V ℂ := (Fin m → V) → ℂ`, following Hu–Huang–Ling–Qi (2013), *On determinants and eigenvalue theory of tensors* (J. Symbolic Comput. 50, 508–531, Definition 2.1, Proposition 2.4, Theorem 3.2), Shao–Shan–Zhang (2013), and Macaulay resultant degree and irreducibility (Cox–Little–O'Shea 1998, Chapter 3, Theorems 1.3 & 3.1).

**Main declarations**

- `Hypermatrix.IsHypermatrixDetPoly`, `Hypermatrix.eq_of_isHypermatrixDetPoly`, `Hypermatrix.isHypermatrixDetPoly_unique`, `Hypermatrix.isHypermatrixDetPoly_two`, `Hypermatrix.not_exists_detPoly_order_one`, `Hypermatrix.not_exists_real_detPoly_order_three`, `Hypermatrix.not_isHypermatrixDetPoly_of_isEmpty`.
- `Hypermatrix.exists_hypermatrixDetPoly`.
- `Hypermatrix.detPoly`, `Hypermatrix.det`, `Hypermatrix.det_unitTensor`, `Hypermatrix.det_eq_zero_iff`, `Hypermatrix.det_smul`, `Hypermatrix.det_eq_matrix_det_two`, `Hypermatrix.det_unique_index`, `Hypermatrix.detPoly_reindex`, `Hypermatrix.det_reindex`, `Hypermatrix.det_permute`, `Hypermatrix.det_diagonalTensor`, `Hypermatrix.det_ofMajorizationMatrix`.
- `Hypermatrix.charpoly`, `Hypermatrix.spectrumMultiset`, `Hypermatrix.charpoly_eval`, `Hypermatrix.monic_charpoly`, `Hypermatrix.natDegree_charpoly`, `Hypermatrix.charpoly_ne_zero`, `Hypermatrix.mem_spectrumMultiset_iff_isEigenvalue`, `Hypermatrix.charpoly_reindex`, `Hypermatrix.charpoly_permute`, `Hypermatrix.spectrumMultiset_reindex`, `Hypermatrix.spectrumMultiset_permute`, `Hypermatrix.charpoly_ofMajorizationMatrix`.

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Hu, Huang, Ling & Qi 2013](https://doi.org/10.1016/j.jsc.2012.10.001), *On determinants and eigenvalue theory of tensors*; [Qi 2005](https://doi.org/10.1016/j.jsc.2005.05.007), *Eigenvalues of a real supersymmetric tensor*; [Cooper & Dutle 2012](https://doi.org/10.1016/j.laa.2011.11.018), *Spectra of uniform hypergraphs*


### Formal Log-Determinants and Morozov–Shakirov Differential Traces

`PaperLib.LinearAlgebra.NonnegativeTensor.DifferentialTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NonnegativeTensor/DifferentialTrace.lean) · 29 public theorems · 10 definitions · 1,407 lines

Four algebraic and combinatorial identities proved under standard Lean axioms:

1. Univariate log-det: `coeff d (-logOf (1 - B).det) = ∑ N ∈ Icc 1 d, N⁻¹ * coeff d (tr B^N)`.
2. Multivariate row-scaled log-det: `coeff γ (genericLogDet n K) = L⁻¹ • coeff γ (tr S^L)`.
3. Hypermatrix spectral moments: `A.spectralMoment d = d * coeff d (-logOf (deformResultant F))`.
4. Morozov–Shakirov trace: `(d * k) * morozovShakirovTrace k F d = A.shaoQiHuTraceSum d`, with the `n = 1` base case and homogeneous linear-power differential evaluation.

**Public declarations** (extracted from source; the module docstring lists none)

`coeff_neg_logOf_det_one_sub`, `coeff_neg_logOf_det_one_sub_X_smul`, `hypermatrixForm`, `hypermatrixForm_def`, `isHomogeneous_hypermatrixForm`, `eval_hypermatrixForm`, `det_eq_multivariateResultant`, `deformResultant`, `deformResultant_def`, `constantCoeff_deformResultant`, `spectralMoment_eq_mul_coeff_neg_logOf_deformResultant`, `genericRowMat`, `genericRowMat_def`, `genericLogDet`, `genericLogDet_def`, `coeff_genericLogDet`, `pderiv_pow_pairwise`, `polyDiffOp`, `polyDiffOp_def`, `eval_zero_polyDiffOp_linear_pow`, `sqPderiv_pow_pairwise`, `sqRowDiffOp`, `sqRowDiffOp_def`, `sqRowDiffOp_monomial`, `sqRowDiffOp_zero`, `sqRowDiffOp_add`, `sqRowDiffOp_smul`, `sqRowDiffOp_one`, `sqRowDiffOp_comm`, `sqRowDiffOp_mul`, `sqRowDiffOp_pow`, `sqRowDiffOp_pow_pairwise`, `morozovShakirovTrace`, `morozovShakirovTrace_def`, `morozovShakirovTrace_hypermatrixForm_eq`, `coeff_neg_logOf_deformResultant_fin_one`

**Sources**: [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Morozov & Shakirov 2010](https://doi.org/10.1007/s11232-010-0044-0), *New and old results in resultant theory*; [Shao, Qi & Hu 2015](https://doi.org/10.1080/03081087.2014.910208), *Some new trace formulas of tensors with applications in spectral hypergraph theory*; [Hu, Huang, Ling & Qi 2013](https://doi.org/10.1016/j.jsc.2012.10.001), *On determinants and eigenvalue theory of tensors*


### Associated Digraph, Slice Sums, and Diagonal Similarity for Hypermatrices

`PaperLib.LinearAlgebra.NonnegativeTensor.Digraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NonnegativeTensor/Digraph.lean) · 49 public theorems · 4 definitions · 734 lines

Flags: 1 formalization caveat

Layer 3 digraph and scaling infrastructure for order-`r` hypermatrices (`Hypermatrix r V R`) built on `PaperLib.LinearAlgebra.NonnegativeTensor.PerronFrobenius` and `PaperLib.Combinatorics.Digraph`:

1. **Associated digraph (`Hypermatrix.digraph`)**: the directed graph `G_𝒜` on `V` with an arc `i → j` whenever some nonzero entry `A m ≠ 0` has head `m 0 = i` and some tail coordinate `m k = j` (`1 ≤ k`), together with symmetry, nonzero scalar-multiple invariance, completeness of `perturbAllOnes`, equivalence between strong connectivity of `A.digraph` and Friedland–Gaubert–Han weak irreducibility for nonnegative hypermatrices of order `2 ≤ r`, nonzero entry existence, out-neighbor nonemptiness, and finite directed distance/digirth bounds.
2. **Slice sums (`Hypermatrix.sliceSum`)**: the `i`-th slice sum `K_i(𝒜) = contract A 1 i`, additivity, scalar homogeneity, nonnegativity, strict positivity from a nonempty out-neighborhood in `A.digraph`, and upper/lower slice-sum contraction bounds over out-neighbors of `i`.
3. **Shao's diagonal similarity (`Hypermatrix.diagSim`)**: the diagonal similarity transform `D^{-(r-1)} 𝒜 D` for `d : V → R`, its identity and composition laws, preservation of entrywise nonnegativity, associated digraph, weak irreducibility, contraction scaling, Qi–Lim eigenpairs and eigenvalues, complexification, complex spectral radius, and slice-sum transformation `K_i(D^{-(r-1)} 𝒜 D) = (𝒜 d)_i / d_i^{r-1}`.
4. **Non-vacuity witnesses on `Fin 2` and `Fin 3`**: explicit calculations for `allDistinctTensor 2`, `unitTensor 2 (Fin 2)`, and a non-symmetric order-`3` cyclic weakly irreducible nonnegative tensor `cyclicFinThree` on `Fin 3` with digraph girth `3` and explicit diagonal-similarity invariants.

**Main declarations**

- `Hypermatrix.digraph`, `Hypermatrix.digraph_def`, `Hypermatrix.digraph_adj`, `Hypermatrix.digraph_adj_iff_pos`, `Hypermatrix.isSymmetric_digraph_of_isSymmetric`, `Hypermatrix.digraph_smul_of_ne_zero`, `Hypermatrix.digraph_perturbAllOnes`, `Hypermatrix.isStronglyConnected_digraph_iff_isWeaklyIrreducible`, `Hypermatrix.IsWeaklyIrreducible.ne_zero`, `Hypermatrix.IsWeaklyIrreducible.outNeighborSet_digraph_nonempty`, `Hypermatrix.IsWeaklyIrreducible.edist_digraph_ne_top`, `Hypermatrix.IsWeaklyIrreducible.egirth_digraph_ne_top`.
- `Hypermatrix.sliceSum`, `Hypermatrix.sliceSum_def`, `Hypermatrix.sliceSum_apply`, `Hypermatrix.sliceSum_apply_succ`, `Hypermatrix.sliceSum_add`, `Hypermatrix.sliceSum_smul`, `Hypermatrix.sliceSum_nonneg`, `Hypermatrix.sliceSum_pos_of_outNeighborSet_digraph_nonempty`, `Hypermatrix.contract_le_sliceSum_mul_pow`, `Hypermatrix.sliceSum_mul_pow_le_contract`.
- `Hypermatrix.diagSim`, `Hypermatrix.diagSim_def`, `Hypermatrix.diagSim_apply_of_pos`, `Hypermatrix.diagSim_apply_succ`, `Hypermatrix.diagSim_one`, `Hypermatrix.diagSim_diagSim`, `Hypermatrix.isNonneg_diagSim`, `Hypermatrix.digraph_diagSim`, `Hypermatrix.isWeaklyIrreducible_diagSim_iff`, `Hypermatrix.contract_diagSim_apply`, `Hypermatrix.isEigenvector_diagSim_iff`, `Hypermatrix.isEigenvalue_diagSim_iff`, `Hypermatrix.toComplex_diagSim`, `Hypermatrix.spectralRadius_diagSim`, `Hypermatrix.sliceSum_diagSim`.
- `Hypermatrix.cyclicFinThree`, `Hypermatrix.not_isSymmetric_cyclicFinThree`, `Hypermatrix.isWeaklyIrreducible_cyclicFinThree`, `Hypermatrix.egirth_digraph_cyclicFinThree`, `Hypermatrix.not_isStronglyConnected_digraph_unitTensor_fin_two`.

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Friedland, Gaubert & Han 2013](https://doi.org/10.1016/j.laa.2011.02.042), *Perron–Frobenius theorem for nonnegative multilinear forms and extensions*; [Shao 2013](https://doi.org/10.1016/j.laa.2013.07.010), *A general product of tensors with applications*; [Yang & Yang 2010](https://doi.org/10.1137/090778766), *Further Results for Perron–Frobenius Theorem for Nonnegative Tensors*; [Engel & Schneider 1975](https://doi.org/10.21136/cmj.1975.101334), *Diagonal similarity and equivalence for matrices over groups with 0*


### Tensor Reindexing, Zero-Based Reducibility, Left/Right Inverses, and M-Tensors

`PaperLib.LinearAlgebra.NonnegativeTensor.Inverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NonnegativeTensor/Inverse.lean) · 103 public theorems · 11 definitions · 1,440 lines

Reusable algebraic and spectral infrastructure for `Hypermatrix m V R := (Fin m → V) → R`: principal subtensors and index reindexing, Shao permutation similarity `P A Pᵀ = permute σ A`, zero-based reducibility and weak reducibility, row-diagonal product representations, Liu–Li left/right `k`-inverses over fields, `Z`- and `M`-tensors, nonsingular `M`-tensors, row-diagonal matrix equivalences, Neumann-series inverse nonnegativity, nonnegative left inverses, and `Fin 2`/ `Fin 3` witnesses.

**Main declarations**

- `Hypermatrix.subtensor`, `Hypermatrix.reindex`, `Hypermatrix.generalMulTensor_permMatrix_conj`.
- `Hypermatrix.IsReducibleOn`, `Hypermatrix.IsWeaklyReducible`, `Hypermatrix.IsWeaklyIrreducibleZero`.
- `Hypermatrix.generalMulTensor_ofMatrix_unitTensor`, `Hypermatrix.generalMulTensor_unitTensor_ofMatrix_apply`.
- `Hypermatrix.IsLeftInverse`, `Hypermatrix.isLeftInverse_iff`, `Hypermatrix.exists_isLeftInverse_iff`, `Hypermatrix.exists_isRightInverse_iff`.
- `Hypermatrix.IsZTensor`, `Hypermatrix.IsMTensor`, `Hypermatrix.IsNonsingularMTensor`, `Hypermatrix.isNonsingularMTensor_iff_isUnit_and_inv_nonneg`, `Hypermatrix.pos_of_isLeftInverse_of_isWeaklyIrreducibleZero_of_isNonsingularMTensor`, `Hypermatrix.isNonsingularMTensor_iff_exists_isLeftInverse_nonneg_of_odd`.

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Ding, Qi & Wei 2013](https://doi.org/10.1016/j.laa.2013.08.038), *M-tensors and nonsingular M-tensors*; [Brazell, Li, Navasca & Tamon 2013](https://doi.org/10.1137/100804577), *Solving Multilinear Systems via Tensor Inversion*; [Shao 2013](https://doi.org/10.1016/j.laa.2013.07.010), *A general product of tensors with applications*


### Z-Tensor and Nonsingular M-Tensor Equations over the Nonnegative Orthant

`PaperLib.LinearAlgebra.NonnegativeTensor.MTensorEquation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NonnegativeTensor/MTensorEquation.lean) · 24 public theorems · 1 definitions · 907 lines

Reusable finite-dimensional theory of multilinear systems `contract A x = b` (`𝒜 x^{m-1} = b`) for `Z`-tensors and nonsingular `M`-tensors (`2 ≤ m`) over `ℝ` (Ding–Qi–Wei 2013; Ding–Wei 2016; Liu–Li–Vong 2018), extending `PaperLib.LinearAlgebra.NonnegativeTensor.Inverse`:

1. **Z- and M-tensor structural API**: off-diagonal nonpositivity, diagonal-minus-nonnegative decomposition `A = D - B`, principal subtensor and reindexing preservation, and Z-matrix inheritance for the majorization matrix `A.majorizationMatrix`.
2. **Ding–Qi–Wei (2013) characterization and principal inheritance**: a `Z`-tensor `A` (`2 ≤ m`) is a nonsingular `M`-tensor iff `∃ x ∈ posOrthant V, ∀ i, 0 < contract A x i`; consequences include strict diagonal positivity, closure under all principal subtensors `A.subtensor I`, upward closure among `Z`-tensors, and `A.majorizationMatrix.IsNonsingularMMatrix` (Liu–Li–Vong 2018).
3. **Comparison, positivity, uniqueness, and solvability**: positivity of nonnegative vectors with positive contraction, ratio-maximum comparison `contract A x ≤ contract A y → x ≤ y` against positive `y` with `0 < contract A y`, uniqueness for `contract A x = b` with `b > 0`, trivial kernel in `nonnegOrthant V` when `b = 0`, and unique solvability for every `b ∈ posOrthant V`.
4. **Concrete `Fin 2` sharpness witnesses**: an order-3 nonsingular `M`-tensor on `Fin 2` having a unique nonnegative solution for `b = ![3, 1]` yet two nonnegative solutions for `b = ![0, 1]`, and a `Z`-tensor with positive diagonal annihilating `![1, 1]` (not a nonsingular `M`-tensor).

**Main declarations**

- `Hypermatrix.IsZTensor.offDiag_nonpos`, `Hypermatrix.IsZTensor.exists_diagonal_sub`, `Hypermatrix.IsZTensor.subtensor`, `Hypermatrix.IsZTensor.reindex`, `Hypermatrix.isZTensor_reindex_iff`, `Hypermatrix.isMTensor_reindex_iff`, `Hypermatrix.isNonsingularMTensor_reindex_iff`, `Hypermatrix.IsZTensor.majorizationMatrix_isZMatrix`.
- `Hypermatrix.isNonsingularMTensor_iff_exists_pos_contract_pos`, `Hypermatrix.IsNonsingularMTensor.diag_pos`, `Hypermatrix.IsNonsingularMTensor.subtensor`, `Hypermatrix.IsNonsingularMTensor.of_isZTensor_of_le`, `Hypermatrix.IsNonsingularMTensor.majorizationMatrix_isNonsingularMMatrix`, `Hypermatrix.IsNonsingularMTensor.exists_pos_contract_pos_ge`.
- `Hypermatrix.IsZTensor.pos_of_contract_pos_of_nonneg`, `Hypermatrix.IsZTensor.le_of_contract_le_of_pos`, `Hypermatrix.IsZTensor.eq_of_contract_eq_of_pos`, `Hypermatrix.IsNonsingularMTensor.eq_zero_of_contract_eq_zero`, `Hypermatrix.IsNonsingularMTensor.existsUnique_pos_solution_of_pos`, `Hypermatrix.IsNonsingularMTensor.existsUnique_nonneg_solution_of_pos`.
- `Hypermatrix.mTensorWitnessFinTwo`, `Hypermatrix.exists_isNonsingularMTensor_finTwo_nonunique_nonneg_of_not_pos`, `Hypermatrix.exists_isZTensor_not_isNonsingularMTensor_finTwo`.

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Ding, Qi & Wei 2013](https://doi.org/10.1016/j.laa.2013.08.038), *M-tensors and nonsingular M-tensors*; [Ding & Wei 2016](https://doi.org/10.1007/s10915-015-0156-7), *Solving Multi-linear Systems with M-Tensors*


### Morozov–Shakirov Resultant Trace Formula and Shao–Qi–Hu Spectral Moment Identity

`PaperLib.LinearAlgebra.NonnegativeTensor.MorozovShakirov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NonnegativeTensor/MorozovShakirov.lean) · 3 public theorems · 13 definitions · 1,366 lines

This module proves the Morozov–Shakirov differential trace formula for deformed Macaulay resultants over any field `K` of characteristic `0` by induction on `n ≥ 1`, combining the Poisson product formula, algebraic residue trace, affine-linear Lagrange inversion, and block Schur-complement recursion on `genericLogDet`. As an immediate consequence, we obtain the Shao–Qi–Hu spectral moment trace formula for complex hypermatrices over arbitrary finite nonempty index types under standard Lean axioms.

**Main results**

- `Hypermatrix.coeff_neg_logOf_deformResultant_eq_morozovShakirovTrace`: for `1 ≤ n`, `1 ≤ k`, `1 ≤ d`, and homogeneous degree-`k` forms `F : Fin n → MvPolynomial (Fin n) K`, `PowerSeries.coeff d (-PowerSeries.logOf (deformResultant hn hk F))` equals `(k : K) ^ n * morozovShakirovTrace k F d`.
- `Hypermatrix.spectralMoment_eq_shaoQiHuTraceSum_fin`: for `1 ≤ n`, `2 ≤ r`, `1 ≤ d`, and `A : Hypermatrix r (Fin n) ℂ`, `A.spectralMoment d = ((r - 1 : ℂ) ^ (n - 1)) * A.shaoQiHuTraceSum d`.
- `Hypermatrix.spectralMoment_eq_shaoQiHuTraceSum_proved`: the same identity for any finite nonempty index type `V`.

**Sources**: [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Morozov & Shakirov 2010](https://doi.org/10.1007/s11232-010-0044-0), *New and old results in resultant theory*; [Shao, Qi & Hu 2015](https://doi.org/10.1080/03081087.2014.910208), *Some new trace formulas of tensors with applications in spectral hypergraph theory*; [Hu, Huang, Ling & Qi 2013](https://doi.org/10.1016/j.jsc.2012.10.001), *On determinants and eigenvalue theory of tensors*


### Order Lifting, Majorization Equivalence, and Irreducibility Bridges for Nonnegative Tensors

`PaperLib.LinearAlgebra.NonnegativeTensor.OrderLifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NonnegativeTensor/OrderLifting.lean) · 26 public theorems · 3 definitions · 767 lines

Flags: 2 formalization caveats

Order lifting, majorization-supported reachability, and irreducibility bridges extending `PaperLib.LinearAlgebra.NonnegativeTensor.DegreeBound` and `PaperLib.LinearAlgebra.NonnegativeTensor.ZEigenvalue`:

1. **Order lifting (`Hypermatrix.liftOrder`)**: lifting an order-`m` (`1 ≤ m`) hypermatrix to order `m + 1` by repeating the last index preserves nonnegativity, exact `supportStep` and `reachSet` dynamics (`2 ≤ m`), `IsIndexPrimitive`, `indexPrimitiveDegree`, `IsPrimitive`, and `primitiveDegree`.
2. **Majorization-supported reachability and `primitiveDegree` transfer**: `Hypermatrix.IsMajorizationSupported.reachSet_eq`, `Hypermatrix.IsMajorizationSupported.primitiveDegree_eq_majorizationMatrix`, and the finite power-set upper bound `Hypermatrix.IsIndexPrimitive.indexPrimitiveDegree_le_two_pow_sub_one`.
3. **Irreducibility and `j`-primitivity bridges**: every primitive hypermatrix of order `2 ≤ m` has an off-diagonal positive entry in each column of its majorization matrix (`Hypermatrix.IsPrimitive.exists_ne_majorizationMatrix_pos`) and is Chang–Pearson–Zhang irreducible (`Hypermatrix.IsPrimitive.isIrreducible`), order-`2` compatibility (`Hypermatrix.isIrreducible_ofMatrix_iff`), and matrix index-primitivity (`Matrix.IsIndexPrimitive`, `Matrix.indexPrimitiveDegree`, `Matrix.isPrimitive_iff_isIrreducible_and_exists_isIndexPrimitive`).

**Main declarations**

- `Hypermatrix.liftOrder`, `Hypermatrix.liftOrder_def`, `Hypermatrix.liftOrder_apply`, `Hypermatrix.liftOrder_apply_of_one_le`, `Hypermatrix.IsNonneg.liftOrder`, `Hypermatrix.supportStep_liftOrder`, `Hypermatrix.reachSet_liftOrder`, `Hypermatrix.isIndexPrimitive_liftOrder_iff`, `Hypermatrix.indexPrimitiveDegree_liftOrder`, `Hypermatrix.isPrimitive_liftOrder_iff`, `Hypermatrix.primitiveDegree_liftOrder`
- `Hypermatrix.IsMajorizationSupported.reachSet_eq`, `Hypermatrix.IsMajorizationSupported.primitiveDegree_eq_majorizationMatrix`, `Hypermatrix.IsIndexPrimitive.indexPrimitiveDegree_le_two_pow_sub_one`
- `Hypermatrix.IsPrimitive.exists_ne_majorizationMatrix_pos`, `Hypermatrix.IsPrimitive.isIrreducible`, `Hypermatrix.isIrreducible_ofMatrix_iff`
- `Matrix.IsIndexPrimitive`, `Matrix.isIndexPrimitive_def`, `Matrix.isIndexPrimitive_iff`, `Matrix.indexPrimitiveDegree`, `Matrix.indexPrimitiveDegree_def`, `Matrix.indexPrimitiveDegree_eq_zero_of_not_isIndexPrimitive`, `Matrix.IsIndexPrimitive.indexPrimitiveDegree_pos`, `Matrix.IsIndexPrimitive.pow_indexPrimitiveDegree_pos`, `Matrix.indexPrimitiveDegree_le_of_forall_pos`, `Matrix.isIndexPrimitive_ofMatrix_iff`, `Matrix.indexPrimitiveDegree_ofMatrix`, `Matrix.isPrimitive_iff_isIrreducible_and_exists_isIndexPrimitive`

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Chang, Pearson & Zhang 2011](https://doi.org/10.1137/100807120), *Primitivity, the Convergence of the NQZ Method, and the Largest Eigenvalue for Nonnegative Tensors*; [Shao 2013](https://doi.org/10.1016/j.laa.2013.07.010), *A general product of tensors with applications*


### Perron–Frobenius Theory, Qi's Variational Characterization, and Kronecker Spectral Radius

`PaperLib.LinearAlgebra.NonnegativeTensor.PerronFrobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NonnegativeTensor/PerronFrobenius.lean) · 59 public theorems · 3 definitions · 1,086 lines

Layer 3 spectral theory for nonnegative order-`r` hypermatrices (`Hypermatrix r V ℝ`) built on `PaperLib.LinearAlgebra.NonnegativeTensor.Basic`.

**Main declarations**

- `Hypermatrix.principalEigenvector`, `Hypermatrix.isEigenvector_of_isMaxOn_unitSphereNonneg`, `Hypermatrix.norm_le_eval_of_isMaxOn_unitSphereNonneg`, `Hypermatrix.spectralRadius_eq_eval_principalEigenvector`, `Hypermatrix.isEigenvector_principalEigenvector`, `Hypermatrix.isEigenvalue_spectralRadius`, `Hypermatrix.isGreatest_norm_eigenvalues_spectralRadius`, `Hypermatrix.isGreatest_eval_unitSphereNonneg`, `Hypermatrix.eval_eq_spectralRadius_iff_isEigenvector`, `Hypermatrix.isMaxOn_unitSphereNonneg_iff_isEigenvector`, `Hypermatrix.spectralRadius_mono`: Qi's bidirectional variational characterization of the spectral radius of a symmetric nonnegative hypermatrix and entrywise monotonicity of `spectralRadius`.
- `Hypermatrix.le_of_isEigenvector_of_contract_le_of_mem_posOrthant`, `Hypermatrix.ge_of_isEigenvector_of_le_contract_of_mem_posOrthant`, `Hypermatrix.IsWeaklyIrreducible`, `Hypermatrix.mem_posOrthant_of_isMaxOn_unitSphereNonneg`, `Hypermatrix.principalEigenvector_mem_posOrthant`, `Hypermatrix.spectralRadius_pos_of_isWeaklyIrreducible`, `Hypermatrix.eq_of_isEigenvector_of_mem_posOrthant`, `Hypermatrix.eq_spectralRadius_of_isEigenvector_of_mem_posOrthant`, `Hypermatrix.exists_pos_smul_eq_of_isEigenvector_of_mem_posOrthant`, `Hypermatrix.eq_of_isEigenvector_of_mem_unitSphereNonneg_of_mem_posOrthant`, `Hypermatrix.eq_principalEigenvector_of_isEigenvector_of_mem_unitSphereNonneg`, `Hypermatrix.existsUnique_isEigenvector_unitSphereNonneg_posOrthant`: Collatz–Wielandt ratio bounds, weak irreducibility, and the Perron–Frobenius existence, positivity, and uniqueness theorem for nonnegative hypermatrices.
- `Hypermatrix.eval_allDistinctTensor`, `Hypermatrix.contract_allDistinctTensor_apply`, `Hypermatrix.contract_allDistinctTensor_one`, `Hypermatrix.isWeaklyIrreducible_allDistinctTensor`, `Hypermatrix.isEigenvector_allDistinctTensor_uniformVec`, `Hypermatrix.spectralRadius_allDistinctTensor`, `Hypermatrix.eval_allDistinctTensor_le_factorial`, `Hypermatrix.eval_allDistinctTensor_eq_iff_forall_eq`: exact spectral radius `(r - 1)!` and unique unit-sphere maximizer of the all-distinct tensor.
- `Hypermatrix.perturbAllOnes`, `Hypermatrix.spectralRadius_perturbAllOnes_le`, `Hypermatrix.tendsto_spectralRadius_perturbAllOnes_Ioi`, `Hypermatrix.spectralRadius_kronecker_of_isWeaklyIrreducible`, `Hypermatrix.spectralRadius_kronecker`: positive all-ones perturbation continuity and multiplicativity of the spectral radius under Kronecker products of symmetric nonnegative hypermatrices.

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Lemmens & Nussbaum 2012](https://doi.org/10.1017/cbo9781139026079), *Nonlinear Perron–Frobenius Theory*; [Chang, Pearson & Zhang 2008](https://doi.org/10.4310/cms.2008.v6.n2.a12), *Perron-Frobenius theorem for nonnegative tensors*; [Qi 2005](https://doi.org/10.1016/j.jsc.2005.05.007), *Eigenvalues of a real supersymmetric tensor*; [Friedland, Gaubert & Han 2013](https://doi.org/10.1016/j.laa.2011.02.042), *Perron–Frobenius theorem for nonnegative multilinear forms and extensions*; [Yang & Yang 2010](https://doi.org/10.1137/090778766), *Further Results for Perron–Frobenius Theorem for Nonnegative Tensors*


### Shao Tensor Powers, Majorization Matrices, Essential Positivity, and Primitivity

`PaperLib.LinearAlgebra.NonnegativeTensor.Primitivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NonnegativeTensor/Primitivity.lean) · 101 public theorems · 12 definitions · 1,049 lines

Flags: 3 formalization caveats

Algebraic and combinatorial primitivity theory for nonnegative order-`m` hypermatrices on a finite index type `V`, developing Shao's associativity theorem for the general tensor product, Shao tensor powers `𝒜^k`, majorization matrices `M(𝒜)`, majorization-supported hypermatrices, essential positivity, the Chang–Pearson–Zhang nonlinear map `T_𝒜`, primitivity, and the primitive degree `γ(𝒜)`.

**Main declarations**

- `Hypermatrix.castOrder`, `Hypermatrix.majorizationIdx`, `Hypermatrix.majorizationMatrix`, `Hypermatrix.ofMatrix`, `Hypermatrix.IsMajorizationSupported`, `Hypermatrix.ofMajorizationMatrix`: order reindexing, majorization multi-indices and matrices, canonical bijection between `Matrix V V R` and `Hypermatrix 2 V R`, and majorization-supported hypermatrices together with their contraction formula.
- `Hypermatrix.generalMulTensor_unitTensor_left`, `Hypermatrix.generalMulTensor_unitTensor_right`, `Hypermatrix.generalMulTensor_assoc`, `Hypermatrix.contract_generalMulTensor`, `Hypermatrix.majorizationMatrix_generalMulTensor`: left and right identity laws for `unitTensor 2 V`, Shao's associativity law for `generalMulTensor`, and compatibility with contractions and majorization matrices.
- `Hypermatrix.shaoPow`, `Hypermatrix.shaoPow_add`, `Hypermatrix.shaoPow_mul`, `Hypermatrix.majorizationMatrix_shaoPow_succ`, `Hypermatrix.majorizationMatrix_shaoPow_ofMatrix`: Shao's `k`-th tensor power of an order-`m` hypermatrix (of order `(m - 1)^k + 1`), exponent addition and multiplication laws, majorization recurrence, and compatibility with matrix powers.
- `Hypermatrix.IsEssentiallyPositive`, `Hypermatrix.changMap`, `Hypermatrix.IsPrimitive`, `Hypermatrix.primitiveDegree`, `Hypermatrix.isEssentiallyPositive_iff_majorizationMatrix_pos`, `Hypermatrix.isPrimitive_iff_exists_shaoPow_isEssentiallyPositive`, `Hypermatrix.isPrimitive_iff_exists_majorizationMatrix_shaoPow_pos`: essential positivity, the Chang–Pearson–Zhang map, primitivity, primitive degree, and Shao's characterizations.
- `Hypermatrix.majorizationMatrix_shaoPow_pos_of_le`, `Hypermatrix.isPrimitive_shaoPow_iff`, `Hypermatrix.zeroPattern`, `Hypermatrix.isPrimitive_zeroPattern_iff`, `Hypermatrix.majorizationMatrix_shaoPow_pos_iff_pow_pos`: column positivity persistence, power invariance of primitivity, zero-nonzero pattern invariance, and matrix-power equivalence for majorization-supported hypermatrices.

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Chang, Pearson & Zhang 2011](https://doi.org/10.1137/100807120), *Primitivity, the Convergence of the NQZ Method, and the Largest Eigenvalue for Nonnegative Tensors*; [Shao 2013](https://doi.org/10.1016/j.laa.2013.07.010), *A general product of tensors with applications*; [Ng, Qi & Zhou 2009](https://doi.org/10.1137/09074838x), *Finding the Largest Eigenvalue of a Nonnegative Tensor*


### Reachability Sets and $j$-Primitivity for Nonnegative Hypermatrices

`PaperLib.LinearAlgebra.NonnegativeTensor.Reachability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NonnegativeTensor/Reachability.lean) · 33 public theorems · 4 definitions · 591 lines

Flags: 1 formalization caveat

Foundational Layer 3 theory of $j$-primitivity and reachability sets $S_k(\mathcal{A}, j)$ for nonnegative order-$m$ hypermatrices (`m ≥ 2`), extending `PaperLib.LinearAlgebra.NonnegativeTensor.Primitivity`:

1. **Iterated contraction and `changMap` bridges**: `Hypermatrix.contract_iterate_nonneg`, `Hypermatrix.contract_shaoPow`, `Hypermatrix.changMap_iterate_pos_iff_contract_iterate_pos`, `Hypermatrix.primitiveDegree_eq_zero_of_isNonneg_of_not_isPrimitive`.
2. **$j$-primitivity and $j$-primitive degree**: `Hypermatrix.IsIndexPrimitive`, `Hypermatrix.indexPrimitiveDegree`, and its positivity, minimality, and characterization API.
3. **Reachability sets and majorization sufficiency**: `Hypermatrix.supportStep`, `Hypermatrix.reachSet`, exact identification with positive coordinates of $M(\mathcal{A}^k)_{\cdot, j}$ and $((\mathcal{A} \cdot)^k e_j)$, stabilization lemmas, $\gamma(\mathcal{A}) = \max_{j \in V} \gamma_j(\mathcal{A})$, and primitivity transfer from `A.majorizationMatrix`.

**Main declarations**

- `Hypermatrix.contract_iterate_nonneg`, `Hypermatrix.contract_shaoPow`, `Hypermatrix.changMap_iterate_pos_iff_contract_iterate_pos`, `Hypermatrix.primitiveDegree_eq_zero_of_isNonneg_of_not_isPrimitive`
- `Hypermatrix.IsIndexPrimitive`, `Hypermatrix.indexPrimitiveDegree`, `Hypermatrix.indexPrimitiveDegree_of_not_isIndexPrimitive`, `Hypermatrix.indexPrimitiveDegree_pos_of_isIndexPrimitive`, `Hypermatrix.majorizationMatrix_shaoPow_indexPrimitiveDegree_pos`, `Hypermatrix.indexPrimitiveDegree_le_of_forall_pos`
- `Hypermatrix.supportStep`, `Hypermatrix.reachSet`, `Hypermatrix.mem_reachSet_one_iff`, `Hypermatrix.mem_reachSet_iff_majorizationMatrix_shaoPow_pos`, `Hypermatrix.mem_reachSet_iff_contract_iterate_pos`, `Hypermatrix.reachSet_eq_reachSet_of_eq`, `Hypermatrix.reachSet_eq_univ_of_le`, `Hypermatrix.isIndexPrimitive_iff_exists_reachSet_eq_univ`, `Hypermatrix.reachSet_indexPrimitiveDegree`, `Hypermatrix.indexPrimitiveDegree_le_of_reachSet_eq_univ`, `Hypermatrix.forall_changMap_iterate_pos_of_primitiveDegree_le`, `Hypermatrix.lt_primitiveDegree_of_exists_nonpos`, `Hypermatrix.isIndexPrimitive_iff_exists_contract_iterate_pos`, `Hypermatrix.isPrimitive_iff_forall_isIndexPrimitive`, `Hypermatrix.primitiveDegree_eq_sup_indexPrimitiveDegree`, `Hypermatrix.isPrimitive_iff_forall_contract_iterate_pos`, `Hypermatrix.isPrimitive_of_isPrimitive_majorizationMatrix`

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Chang, Pearson & Zhang 2011](https://doi.org/10.1137/100807120), *Primitivity, the Convergence of the NQZ Method, and the Largest Eigenvalue for Nonnegative Tensors*; [Shao 2013](https://doi.org/10.1016/j.laa.2013.07.010), *A general product of tensors with applications*


### Semi-Symmetric Hypermatrices, Semi-Symmetrization, and Vector Contraction Calculus

`PaperLib.LinearAlgebra.NonnegativeTensor.SemiSymmetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NonnegativeTensor/SemiSymmetric.lean) · 44 public theorems · 7 definitions · 830 lines

Reusable theory for semi-symmetric order-`r` hypermatrices (`Hypermatrix r V R := (Fin r → V) → R`), tail-mode semi-symmetrization `Hypermatrix.semiSymmetrize`, the `(r - 2)`-fold matrix contraction `Hypermatrix.contractMatrix`, and the exact Fréchet derivative `Hypermatrix.hasFDerivAt_contract` of `Hypermatrix.contract` over `ℝ` without requiring full symmetry (Ni–Qi 2015; Liu–Guo–Lin 2017):

1. **Semi-symmetry (`Hypermatrix.IsSemiSymmetric`)**: invariance under all mode permutations fixing mode `0`, algebraic closure, equivalence with tail-mode permutation invariance on orders `k + 1`, and automatic satisfaction on orders `r ≤ 2`.
2. **Semi-symmetrization (`Hypermatrix.semiSymmetrize`)**: averaging over the `(r - 1)!` tail-mode permutations, idempotence, linearity, nonnegativity/positivity preservation, exact invariance of `Hypermatrix.contract`, and invariance of `Hypermatrix.majorizationMatrix`.
3. **Matrix contraction and Fréchet derivative (`Hypermatrix.contractMatrix`, `Hypermatrix.contractFDeriv`, `Hypermatrix.hasFDerivAt_contract`)**: exact identity `contractMatrix A x *ᵥ x = contract A x`, comparison with `Hypermatrix.bensonMatrix`, positivity support equivalence, and exact Fréchet derivative `(contract A)'(x) = (m - 1) • contractMatrix (semiSymmetrize A) x`.
4. **Concrete witness on `Fin 2`**: non-symmetric order-3 hypermatrix whose semi-symmetrization is strictly semi-symmetric yet not symmetric, preserving contraction and majorization matrix, and matching the exact Fréchet derivative evaluation at `![1, 2]` along `![1, 1]`.

**Main declarations**

- `Hypermatrix.IsSemiSymmetric`, `Hypermatrix.isSemiSymmetric_def`, `Hypermatrix.isSemiSymmetric_iff`, `Hypermatrix.IsSymmetric.isSemiSymmetric`, `Hypermatrix.isSemiSymmetric_of_le_two`, `Hypermatrix.isSemiSymmetric_succ_iff`.
- `Hypermatrix.semiSymmetrize`, `Hypermatrix.semiSymmetrize_def`, `Hypermatrix.semiSymmetrize_apply_succ`, `Hypermatrix.isSemiSymmetric_semiSymmetrize`, `Hypermatrix.semiSymmetrize_of_isSemiSymmetric`, `Hypermatrix.contract_semiSymmetrize`, `Hypermatrix.majorizationMatrix_semiSymmetrize`.
- `Hypermatrix.contractMatrix`, `Hypermatrix.contractMatrix_apply_add_two`, `Hypermatrix.contractMatrix_two`, `Hypermatrix.contractMatrix_mulVec`, `Hypermatrix.contractMatrix_nonneg`, `Hypermatrix.contractMatrix_pos_iff_bensonMatrix_pos`.
- `Hypermatrix.contractFDeriv`, `Hypermatrix.contractFDeriv_apply`, `Hypermatrix.hasFDerivAt_contract`.
- `Hypermatrix.asymmOrderThreeFinTwo`, `Hypermatrix.exists_semiSymmetric_not_isSymmetric`.

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Ng, Qi & Zhou 2009](https://doi.org/10.1137/09074838x), *Finding the Largest Eigenvalue of a Nonnegative Tensor*; [Shao 2013](https://doi.org/10.1016/j.laa.2013.07.010), *A general product of tensors with applications*; [Yang & Yang 2010](https://doi.org/10.1137/090778766), *Further Results for Perron–Frobenius Theorem for Nonnegative Tensors*


### Contraction Polynomials, Vertex Pushforward, and Shao's Bilateral Conjugation

`PaperLib.LinearAlgebra.NonnegativeTensor.ShaoConjugation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NonnegativeTensor/ShaoConjugation.lean) · 41 public theorems · 3 definitions · 605 lines

Develops the multivariate polynomial representation of hypermatrix contractions (`Hypermatrix.contractPoly`), coordinate-free vertex pushforward (`Hypermatrix.pushforward`), and Shao's bilateral matrix conjugation `Q 𝒜 Qᵀ` (`Hypermatrix.shaoConj`) over arbitrary commutative semirings and rings under standard Lean axioms.

**Main declarations**

- `Hypermatrix.contractPoly`, `Hypermatrix.contractPoly_def`, `Hypermatrix.contractPoly_zero_order`, `Hypermatrix.contractPoly_apply_succ`, `Hypermatrix.isHomogeneous_contractPoly`, `Hypermatrix.eval_contractPoly`: multivariate polynomial tuple realizing `(contract A x)_i` of degree `r - 1` along `e : V ≃ Fin n`.
- `Hypermatrix.map_contractPoly`, `Hypermatrix.contractPoly_add`, `Hypermatrix.contractPoly_sub`, `Hypermatrix.contractPoly_smul`, `Hypermatrix.contractPoly_unitTensor`, `Hypermatrix.contractPoly_ofMatrix`, `Hypermatrix.contractPoly_equiv`: functoriality, linearity, unit/matrix specializations, and numbering-change covariance.
- `Hypermatrix.pushforward`, `Hypermatrix.contract_pushforward`, `Hypermatrix.contractPoly_pushforward`: vertex bijection pushforward along `e : V ≃ W` and compatibility with contractions.
- `Hypermatrix.shaoConj`, `Hypermatrix.shaoConj_eq_generalMulTensor`, `Hypermatrix.generalMulTensor_vecToTensor_eq`, `Hypermatrix.generalMulTensor_vecToTensor_apply`, `Hypermatrix.shaoConj_ofMatrix`, `Hypermatrix.IsSymmetric.shaoConj`, `Hypermatrix.contract_shaoConj`, `Hypermatrix.contractPoly_shaoConj`: Shao's bilateral matrix conjugation via all-mode multilinear contraction, equivalence with iterated `generalMulTensor`, order-1 vector product bridge, matrix congruence at order 2, symmetry preservation, and vector and polynomial contraction intertwining laws.
- `Hypermatrix.givensFinTwo_mul_transpose`, `Hypermatrix.shaoConj_givensFinTwo_unitTensor_three_ne`, `Hypermatrix.exists_orthogonal_shaoConj_unitTensor_three_ne`, `Hypermatrix.permMatrix_mul_transpose`, `Hypermatrix.shaoConj_permMatrix`, `Hypermatrix.shaoConj_permMatrix_unitTensor`: orthogonal Givens counterexample showing `Q * Qᵀ` orthogonality does not preserve `unitTensor 3 (Fin 2)`, contrasted with permutation-matrix invariance of `unitTensor r V`.

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Shao 2013](https://doi.org/10.1016/j.laa.2013.07.010), *A general product of tensors with applications*; [Hu, Huang, Ling & Qi 2013](https://doi.org/10.1016/j.jsc.2012.10.001), *On determinants and eigenvalue theory of tensors*


### Strong Primitivity and Strongly Primitive Degree of Nonnegative Hypermatrices

`PaperLib.LinearAlgebra.NonnegativeTensor.StrongPrimitivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NonnegativeTensor/StrongPrimitivity.lean) · 19 public theorems · 2 definitions · 311 lines

Flags: 1 formalization caveat

Theory of Shao's strong primitivity and the strongly primitive degree `η(𝒜)` for nonnegative order-`m` hypermatrices on a finite index type `V`:

1. **Definitions and order characterization** (`Hypermatrix.IsStronglyPrimitive`, `Hypermatrix.strongPrimitiveDegree`, `Hypermatrix.IsStronglyPrimitive.isLeast_strongPrimitiveDegree`, `Hypermatrix.IsStronglyPrimitive.strongPrimitiveDegree_pos`, `Hypermatrix.IsStronglyPrimitive.shaoPow_strongPrimitiveDegree_pos`, `Hypermatrix.strongPrimitiveDegree_le_of_forall_pos`, `Hypermatrix.strongPrimitiveDegree_eq_zero_of_not_isStronglyPrimitive`): entrywise positivity of some positive Shao power `shaoPow A k` and least-exponent properties.
2. **Comparison with primitivity and order-`2` coincidence** (`Hypermatrix.IsStronglyPrimitive.isPrimitive`, `Hypermatrix.IsStronglyPrimitive.primitiveDegree_le_strongPrimitiveDegree`, `Hypermatrix.isStronglyPrimitive_ofMatrix_iff`, `Hypermatrix.strongPrimitiveDegree_ofMatrix`): every strongly primitive hypermatrix of order `2 ≤ m` is primitive with `γ(𝒜) ≤ η(𝒜)`, and at `m = 2` strong primitivity coincides with matrix primitivity (`(ofMatrix M).strongPrimitiveDegree = M.primitiveIndex` for nonnegative `M`).
3. **Tail-positivity necessary condition and witnesses** (`Hypermatrix.IsStronglyPrimitive.exists_pos_cons`): every tail multi-index `α : Fin d → V` admits `i : V` with `0 < A (Fin.cons i α)`, together with sharpness and `Fin 3` separation witnesses (`shaoPow_one_allOnesTensor`, `isStronglyPrimitive_allOnesTensor`, `strongPrimitiveDegree_allOnesTensor`, `not_isStronglyPrimitive_wielandtOrderThreeFinThree`, `exists_isPrimitive_not_isStronglyPrimitive_fin_three`, `not_isStronglyPrimitive_unitTensor`).

**Main declarations**

- `Hypermatrix.IsStronglyPrimitive`, `Hypermatrix.isStronglyPrimitive_def`, `Hypermatrix.isStronglyPrimitive_iff`, `Hypermatrix.strongPrimitiveDegree`, `Hypermatrix.strongPrimitiveDegree_def`, `Hypermatrix.strongPrimitiveDegree_eq_zero_of_not_isStronglyPrimitive`, `Hypermatrix.IsStronglyPrimitive.isLeast_strongPrimitiveDegree`, `Hypermatrix.IsStronglyPrimitive.strongPrimitiveDegree_pos`, `Hypermatrix.IsStronglyPrimitive.shaoPow_strongPrimitiveDegree_pos`, `Hypermatrix.strongPrimitiveDegree_le_of_forall_pos`
- `Hypermatrix.IsStronglyPrimitive.isPrimitive`, `Hypermatrix.IsStronglyPrimitive.primitiveDegree_le_strongPrimitiveDegree`, `Hypermatrix.isStronglyPrimitive_ofMatrix_iff`, `Hypermatrix.strongPrimitiveDegree_ofMatrix`
- `Hypermatrix.IsStronglyPrimitive.exists_pos_cons`
- `Hypermatrix.shaoPow_one_allOnesTensor`, `Hypermatrix.isStronglyPrimitive_allOnesTensor`, `Hypermatrix.strongPrimitiveDegree_allOnesTensor`, `Hypermatrix.not_isStronglyPrimitive_unitTensor`, `Hypermatrix.not_isStronglyPrimitive_wielandtOrderThreeFinThree`, `Hypermatrix.exists_isPrimitive_not_isStronglyPrimitive_fin_three`

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Shao 2013](https://doi.org/10.1016/j.laa.2013.07.010), *A general product of tensors with applications*; [Chang, Pearson & Zhang 2011](https://doi.org/10.1137/100807120), *Primitivity, the Convergence of the NQZ Method, and the Largest Eigenvalue for Nonnegative Tensors*


### The Shao–Qi–Hu Combinatorial Trace Formula and `r`-Symmetric Characteristic Polynomials

`PaperLib.LinearAlgebra.NonnegativeTensor.TraceFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NonnegativeTensor/TraceFormula.lean) · 22 public theorems · 0 definitions · 510 lines

Formalizes the Shao–Qi–Hu combinatorial trace formula for complex order-`r` hypermatrices (`Hypermatrix r V ℂ`, `2 ≤ r`, `[Fintype V] [DecidableEq V] [Nonempty V]`) unconditionally under standard Lean axioms via the Morozov–Shakirov differential resultant trace formula, together with its eigenvalue, multiplicity, zero-hypermatrix, ordered-`Fin n`, and `r`-symmetric characteristic polynomial factorization corollaries:

1. **Shao–Qi–Hu Combinatorial Trace Formula (`Hypermatrix.spectralMoment_eq_shaoQiHuTraceSum`)**: for every nonempty finite index set `V`, order `r ≥ 2`, complex hypermatrix `A : Hypermatrix r V ℂ`, and integer `d ≥ 1`, `A.spectralMoment d = ((r - 1 : ℂ) ^ (Fintype.card V - 1)) * A.shaoQiHuTraceSum d` (J.-Y. Shao, L. Qi, and S. Hu, *Linear Multilinear Algebra* 63(5) (2015), 971–992, Theorem 3.1 / eq. (3.5)).
2. **Eigenvalue, multiplicity, reindexing, zero-tensor, and ordered-trace corollaries**: `Hypermatrix.card_roots_charpoly`, `Hypermatrix.algMultiplicity_reindex`, `Hypermatrix.orbitMultiplicity_reindex`, `Hypermatrix.spectralMoment_reindex`, `Hypermatrix.isRoot_charpoly_iff_isEigenvalue`, `Hypermatrix.mem_roots_charpoly_iff_isEigenvalue`, `Hypermatrix.algMultiplicity_pos_iff_isEigenvalue`, `Hypermatrix.algMultiplicity_eq_zero_iff_not_isEigenvalue`, `Hypermatrix.exists_isEigenvalue`, `Hypermatrix.spectralMoment_eq_sum_algMultiplicity`, `Hypermatrix.charpoly_zero`, `Hypermatrix.spectralMoment_zero_zero`, `Hypermatrix.spectralMoment_zero_ne_shaoQiHuTraceSum`, `Hypermatrix.spectralMoment_zero_fin_two_order_three`, and `Hypermatrix.shao_qi_hu_trace_formula`.
3. **`r`-symmetric characteristic polynomial factorization**: when `A.spectralMoment d = 0` for all `d ≥ 1` with `¬ (r ∣ d)`, algebraic multiplicities are constant along `r`-th root orbits (`Hypermatrix.algMultiplicity_eq_of_pow_eq`, `Hypermatrix.algMultiplicity_eq_orbitMultiplicity`), giving `A.charpoly = X ^ A.algMultiplicity 0 * ∏ s ∈ S, (X ^ r - C s) ^ A.orbitMultiplicity s` (`Hypermatrix.charpoly_eq_pow_mul_prod_X_pow_sub_C`), the degree decomposition (`Hypermatrix.algMultiplicity_zero_add_mul_sum_orbitMultiplicity`), the `ℓ * r`-th spectral moment expansion (`Hypermatrix.spectralMoment_mul_eq_sum_orbitMultiplicity`), and Vandermonde uniqueness of orbit multiplicities (`Hypermatrix.orbitMultiplicity_eq_of_forall_spectralMoment_mul`).

**Main declarations**

- `Hypermatrix.spectralMoment_eq_shaoQiHuTraceSum`.
- `Hypermatrix.card_roots_charpoly`, `Hypermatrix.algMultiplicity_reindex`, `Hypermatrix.orbitMultiplicity_reindex`, `Hypermatrix.spectralMoment_reindex`, `Hypermatrix.isRoot_charpoly_iff_isEigenvalue`, `Hypermatrix.mem_roots_charpoly_iff_isEigenvalue`, `Hypermatrix.algMultiplicity_pos_iff_isEigenvalue`, `Hypermatrix.algMultiplicity_eq_zero_iff_not_isEigenvalue`, `Hypermatrix.exists_isEigenvalue`, `Hypermatrix.spectralMoment_eq_sum_algMultiplicity`, `Hypermatrix.charpoly_zero`, `Hypermatrix.spectralMoment_zero_zero`, `Hypermatrix.spectralMoment_zero_ne_shaoQiHuTraceSum`, `Hypermatrix.spectralMoment_zero_fin_two_order_three`, `Hypermatrix.shao_qi_hu_trace_formula`.
- `Hypermatrix.algMultiplicity_eq_of_pow_eq`, `Hypermatrix.algMultiplicity_eq_orbitMultiplicity`, `Hypermatrix.charpoly_eq_pow_mul_prod_X_pow_sub_C`, `Hypermatrix.algMultiplicity_zero_add_mul_sum_orbitMultiplicity`, `Hypermatrix.spectralMoment_mul_eq_sum_orbitMultiplicity`, `Hypermatrix.orbitMultiplicity_eq_of_forall_spectralMoment_mul`.

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Shao, Qi & Hu 2015](https://doi.org/10.1080/03081087.2014.910208), *Some new trace formulas of tensors with applications in spectral hypergraph theory*; [Hu, Huang, Ling & Qi 2013](https://doi.org/10.1016/j.jsc.2012.10.001), *On determinants and eigenvalue theory of tensors*; [Morozov & Shakirov 2010](https://doi.org/10.1007/s11232-010-0044-0), *New and old results in resultant theory*


### Hypermatrix Spectral Moments, Shao–Qi–Hu Trace Sums, and Standard-Axiom Base Cases

`PaperLib.LinearAlgebra.NonnegativeTensor.TraceSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NonnegativeTensor/TraceSum.lean) · 45 public theorems · 24 definitions · 930 lines

Flags: 2 formalization caveats

Develops algebraic and `r`-th root orbit multiplicities, spectral moments, multi-arc closed walk counts, ordered and basis-free Shao–Qi–Hu combinatorial trace sums, Vandermonde power-sum uniqueness, and unconditional base cases and `d = 0` sharpness witnesses (under standard Lean axioms) for order-`r` hypermatrices `Hypermatrix r V R`:

1. **Rooted multi-indices, `ofMatrix` compatibility, multiplicities, and spectral moments**: `Hypermatrix.rootedIdx`, reindexing and eigenpair lemmas for `Hypermatrix.ofMatrix`, algebraic multiplicity `Hypermatrix.algMultiplicity`, `r`-th root orbit multiplicity `Hypermatrix.orbitMultiplicity`, spectral moment `Hypermatrix.spectralMoment`, and splitting `Hypermatrix.splits_charpoly`.
2. **Shao–Qi–Hu multi-digraph closed walk counts and trace sums**: vertex-sequence Eulerian walk counts `Hypermatrix.multiArcClosedWalkCount`, ordered tuple families `Hypermatrix.OrderedTupleFamily` (`Hypermatrix.orderedShaoQiHuSum`) matching Shao–Qi–Hu (2015) eq. (3.5), basis-free root-grouped tuple families `Hypermatrix.RootedTupleFamily` (`Hypermatrix.shaoQiHuTraceSum`), and exact reindexing invariance `Hypermatrix.shaoQiHuTraceSum_eq_orderedShaoQiHuSum`.
3. **Vandermonde uniqueness, order-`2` and singleton base cases, and `d = 0` sharpness**: `Finset.eq_of_forall_sum_mul_pow_eq`, `Polynomial.eq_of_monic_of_natDegree_eq_of_sum_roots_pow_eq`, order-`2` matrix agreement (`Hypermatrix.charpoly_ofMatrix`, `Hypermatrix.algMultiplicity_ofMatrix`, `Hypermatrix.spectralMoment_ofMatrix`), singleton index identities (`[Unique V]`: `Hypermatrix.charpoly_of_unique`, `Hypermatrix.isRoot_charpoly_iff_isEigenvalue_of_unique`, `Hypermatrix.spectralMoment_of_unique`, `Hypermatrix.spectralMoment_eq_shaoQiHuTraceSum_of_unique`), and `d = 0` sharpness witnesses (`Hypermatrix.spectralMoment_ofMatrix_zero_ne_shaoQiHuTraceSum`, `Hypermatrix.spectralMoment_zero_ne_shaoQiHuTraceSum_of_unique`).

**Main declarations**

- `Hypermatrix.rootedIdx`, `Hypermatrix.reindex_ofMatrix`, `Hypermatrix.isEigenvector_ofMatrix_iff`, `Hypermatrix.isEigenvalue_ofMatrix_iff`.
- `Hypermatrix.algMultiplicity`, `Hypermatrix.orbitMultiplicity`, `Hypermatrix.spectralMoment`, `Hypermatrix.splits_charpoly`.
- `Hypermatrix.multiArcClosedWalkCount`, `Hypermatrix.OrderedTupleFamily`, `Hypermatrix.orderedShaoQiHuSum`, `Hypermatrix.RootedTupleFamily`, `Hypermatrix.shaoQiHuTraceSum`, `Hypermatrix.shaoQiHuTraceSum_reindex`, `Hypermatrix.shaoQiHuTraceSum_fin_eq_orderedShaoQiHuSum`, `Hypermatrix.shaoQiHuTraceSum_eq_orderedShaoQiHuSum`, `Hypermatrix.orderedShaoQiHuSum_zero`, `Hypermatrix.shaoQiHuTraceSum_zero`.
- `Finset.eq_of_forall_sum_mul_pow_eq`, `Polynomial.eq_of_monic_of_natDegree_eq_of_sum_roots_pow_eq`.
- `Hypermatrix.charpoly_ofMatrix`, `Hypermatrix.algMultiplicity_ofMatrix`, `Hypermatrix.spectralMoment_ofMatrix`, `Hypermatrix.charpoly_of_unique`, `Hypermatrix.isRoot_charpoly_iff_isEigenvalue_of_unique`, `Hypermatrix.spectralMoment_of_unique`, `Hypermatrix.spectralMoment_eq_shaoQiHuTraceSum_of_unique`, `Hypermatrix.spectralMoment_ofMatrix_zero_ne_shaoQiHuTraceSum`, `Hypermatrix.spectralMoment_zero_ne_shaoQiHuTraceSum_of_unique`.

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Shao, Qi & Hu 2015](https://doi.org/10.1080/03081087.2014.910208), *Some new trace formulas of tensors with applications in spectral hypergraph theory*; [Hu, Huang, Ling & Qi 2013](https://doi.org/10.1016/j.jsc.2012.10.001), *On determinants and eigenvalue theory of tensors*; [Cooper & Dutle 2012](https://doi.org/10.1016/j.laa.2011.11.018), *Spectra of uniform hypergraphs*


### Mode-Permutation Transposition, Digraph Connectivity, and Weak Perron–Frobenius Theory

`PaperLib.LinearAlgebra.NonnegativeTensor.WeakPerron` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NonnegativeTensor/WeakPerron.lean) · 55 public theorems · 8 definitions · 1,019 lines

Extensions of `PaperLib.LinearAlgebra.NonnegativeTensor.PerronFrobenius` to arbitrary (non-symmetric) entrywise nonnegative order-`r` hypermatrices over `ℝ` (and arbitrary ordered scalars where applicable):

1. **Mode-permutation transposition (`Hypermatrix.transposeTensor`)**: general permutation action `A.transposeTensor σ m = A (m ∘ σ)` with composition, inverse, involutivity, algebraic linearity, symmetry characterization, nonnegativity preservation, complexification compatibility, and invariance of homogeneous evaluation `eval`.
2. **Benson matrix and connectivity digraphs**: `Hypermatrix.bensonMatrix`, `Hypermatrix.bensonDigraph`, and `Hypermatrix.fghDigraph`, proving `bensonDigraph ≤ fghDigraph`, exact equivalence between `IsWeaklyIrreducible` and `fghDigraph.IsStronglyConnected` (`1 ≤ r` on arbitrary vertex types), sufficiency of strong connectivity of `bensonDigraph` or `bensonMatrix` (`2 ≤ r`), and equality `bensonDigraph = fghDigraph` under tail-mode permutation invariance or full symmetry.
3. **Weak Perron–Frobenius theorem for general nonnegative tensors (under standard Lean axioms)**: Brouwer fixed-point existence on the probability simplex `Hypermatrix.probSimplex` for entrywise strictly positive tensors, non-symmetric Collatz–Wielandt eigenvalue identification on `posOrthant`, sequential all-ones perturbation compactness for arbitrary nonnegative tensors (`2 ≤ r`), quantitative uniform lower bound on sorted coordinates via weak irreducibility, and full weak Perron–Frobenius existence, positivity, uniqueness on `unitSphereNonneg`, and strict spectral-radius positivity.
4. **Non-symmetric `Fin 2` witnesses**: strongly connected order-2 non-symmetric witness with explicit positive eigenpair, reducible order-2 witness, and order-3 non-symmetric weakly irreducible witness whose `bensonDigraph` is not strongly connected.

**Main declarations**

- `Hypermatrix.transposeTensor`, `Hypermatrix.transposeTensor_trans`, `Hypermatrix.transposeTensor_involutive`, `Hypermatrix.eval_transposeTensor`, `Hypermatrix.isSymmetric_iff_forall_transposeTensor_eq`.
- `Hypermatrix.bensonMatrix`, `Hypermatrix.bensonMatrix_nonneg`, `Hypermatrix.bensonMatrix_pos_iff`, `Hypermatrix.bensonDigraph`, `Hypermatrix.bensonDigraph_adj_iff_bensonMatrix_pos`, `Hypermatrix.fghDigraph`, `Hypermatrix.bensonDigraph_le_fghDigraph`, `Hypermatrix.isWeaklyIrreducible_iff_isStronglyConnected_fghDigraph`, `Hypermatrix.isWeaklyIrreducible_of_isStronglyConnected_bensonDigraph`, `Hypermatrix.isWeaklyIrreducible_of_isStronglyConnected_bensonMatrix`, `Hypermatrix.bensonDigraph_eq_fghDigraph_of_tailPerm`, `Hypermatrix.IsSymmetric.bensonDigraph_eq_fghDigraph`.
- `Hypermatrix.probSimplex`, `Hypermatrix.exists_isEigenvector_unitSphereNonneg_posOrthant_of_pos`, `Hypermatrix.eq_spectralRadius_of_isEigenvector_of_mem_posOrthant_of_isNonneg`, `Hypermatrix.exists_isEigenvector_spectralRadius_unitSphereNonneg_of_isNonneg`, `Hypermatrix.isEigenvalue_spectralRadius_of_isNonneg`, `Hypermatrix.exists_pos_le_of_isWeaklyIrreducible_of_contract_le`, `Hypermatrix.exists_isEigenvector_spectralRadius_posOrthant_of_isWeaklyIrreducible`, `Hypermatrix.existsUnique_isEigenvector_unitSphereNonneg_posOrthant_of_isNonneg`, `Hypermatrix.spectralRadius_pos_of_isWeaklyIrreducible_of_isNonneg`.
- `Hypermatrix.finTwoAsymmIrred`, `Hypermatrix.finTwoUpperWitness`, `Hypermatrix.finTwoOrderThreeAsymm`.

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Lemmens & Nussbaum 2012](https://doi.org/10.1017/cbo9781139026079), *Nonlinear Perron–Frobenius Theory*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Friedland, Gaubert & Han 2013](https://doi.org/10.1016/j.laa.2011.02.042), *Perron–Frobenius theorem for nonnegative multilinear forms and extensions*; [Yang & Yang 2010](https://doi.org/10.1137/090778766), *Further Results for Perron–Frobenius Theorem for Nonnegative Tensors*; [Chang, Pearson & Zhang 2008](https://doi.org/10.4310/cms.2008.v6.n2.a12), *Perron-Frobenius theorem for nonnegative tensors*


### Perron–Frobenius Theory for Weakly Irreducible Nonnegative Hypermatrices

`PaperLib.LinearAlgebra.NonnegativeTensor.WeaklyIrreducible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NonnegativeTensor/WeaklyIrreducible.lean) · 17 public theorems · 1 definitions · 957 lines

Flags: 1 formalization caveat

Layer 3 spectral theory for general (possibly non-symmetric) weakly irreducible nonnegative order-`r` hypermatrices (`Hypermatrix r V ℝ`) built on `PaperLib.LinearAlgebra.NonnegativeTensor.Digraph` and `TauCeti`'s Brouwer fixed-point theorem:

1. **General Collatz–Wielandt spectral radius characterization**: without symmetry or weak irreducibility, any nonnegative hypermatrix `A` of order `1 ≤ r` entrywise bounded by `B` with strictly positive eigenpair `(μ, y)` satisfies `A.spectralRadius ≤ μ` (`Hypermatrix.spectralRadius_le_of_le_of_isEigenvector_of_mem_posOrthant`), and every strictly positive eigenpair `(μ, x)` of a nonnegative hypermatrix `A` (`1 ≤ r`) satisfies `μ = A.spectralRadius` (`Hypermatrix.eq_spectralRadius_of_isNonneg_of_isEigenvector_of_mem_posOrthant`).
2. **Positive hypermatrix Perron–Frobenius via Brouwer's fixed-point theorem**: applying `TauCeti.brouwerFixedPoint_compactConvex_continuousOn` to the normalized contraction map `T x i = g x i / ∑ v, g x v` with `g x i = (contract A x i) ^ (1 / (r - 1))` on the standard simplex `Δ` produces a strictly positive eigenpair `(μ, x)` with `0 < μ` and `∑ i, x i = 1` (`Hypermatrix.exists_isEigenvector_pos_of_pos`).
3. **Friedland–Gaubert–Han Perron–Frobenius theorem**: approximating a nonnegative weakly irreducible hypermatrix `A` (`2 ≤ r`) by `perturbAllOnes A ε_n` (`ε_n = 1 / (n + 1)`), extracting a convergent subsequence `(x_{φ k}, μ_{φ k}) → (x, μ)`, and propagating lower bounds along shortest directed paths in `A.digraph` via `isStronglyConnected_digraph_iff_isWeaklyIrreducible` proves existence, strict positivity, unit-sphere uniqueness, scaling uniqueness, and positivity of `A.spectralRadius` on nontrivial vertex types without any symmetry hypothesis.
4. **Non-vacuity and sharpness witnesses**: exact spectral radius `1` and `perronEigenvector = uniformVec 3 (Fin 3)` for the non-symmetric order-`3` weakly irreducible tensor `cyclicFinThree`, and a sharpness witness on `unitTensor 2 (Fin 2)` showing failure of positive eigenvector proportionality without weak irreducibility.

**Main declarations**

- `Hypermatrix.spectralRadius_le_of_le_of_isEigenvector_of_mem_posOrthant`, `Hypermatrix.eq_spectralRadius_of_isNonneg_of_isEigenvector_of_mem_posOrthant`.
- `Hypermatrix.exists_isEigenvector_pos_of_pos`.
- `Hypermatrix.exists_isEigenvector_spectralRadius_mem_posOrthant`, `Hypermatrix.perronEigenvector`, `Hypermatrix.perronEigenvector_def`, `Hypermatrix.perronEigenvector_mem_unitSphereNonneg`, `Hypermatrix.perronEigenvector_mem_posOrthant`, `Hypermatrix.isEigenvector_perronEigenvector`, `Hypermatrix.isEigenvalue_spectralRadius_of_isWeaklyIrreducible`, `Hypermatrix.eq_perronEigenvector_of_isEigenvector_of_mem_unitSphereNonneg`, `Hypermatrix.existsUnique_isEigenvector_unitSphereNonneg_posOrthant_of_isWeaklyIrreducible`, `Hypermatrix.exists_pos_smul_perronEigenvector_of_isEigenvector_of_mem_posOrthant`, `Hypermatrix.IsWeaklyIrreducible.spectralRadius_pos`.
- `Hypermatrix.isEigenvector_cyclicFinThree_one`, `Hypermatrix.spectralRadius_cyclicFinThree`, `Hypermatrix.perronEigenvector_cyclicFinThree`, `Hypermatrix.exists_nonproportional_pos_eigenvectors_unitTensor_fin_two`.

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Lemmens & Nussbaum 2012](https://doi.org/10.1017/cbo9781139026079), *Nonlinear Perron–Frobenius Theory*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Friedland, Gaubert & Han 2013](https://doi.org/10.1016/j.laa.2011.02.042), *Perron–Frobenius theorem for nonnegative multilinear forms and extensions*; [Yang & Yang 2010](https://doi.org/10.1137/090778766), *Further Results for Perron–Frobenius Theorem for Nonnegative Tensors*; [Chang, Pearson & Zhang 2008](https://doi.org/10.4310/cms.2008.v6.n2.a12), *Perron-Frobenius theorem for nonnegative tensors*


### Matrix Zero-Nonzero Patterns, Primitive Indices, and Wielandt's Extremal Matrix

`PaperLib.LinearAlgebra.NonnegativeTensor.WielandtMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NonnegativeTensor/WielandtMatrix.lean) · 20 public theorems · 3 definitions · 503 lines

Flags: 1 formalization caveat

This module defines the zero-nonzero pattern `Matrix.zeroPattern` of an arbitrary matrix, the primitive index (exponent of primitivity) `Matrix.primitiveIndex` of a square matrix over an ordered semiring, and Wielandt's extremal `n × n` matrix `Matrix.wielandtMatrix` over `ℝ`. For every `n ≥ 2`, we prove that `wielandtMatrix n` is primitive, that the `(n - 1, n - 1)` entry of `wielandtMatrix n ^ ((n - 1) ^ 2)` vanishes, and hence that `(n - 1) ^ 2 + 1` is a lower bound for `(wielandtMatrix n).primitiveIndex` (witnessing sharpness of Wielandt's upper bound).

**Main declarations**

- `Matrix.zeroPattern`, `Matrix.zeroPattern_eq_zeroPattern_iff`, `Matrix.zeroPattern_eq_iff_pos_iff_pos`: `0`-`1` zero-nonzero indicator matrix and entrywise characterizations of pattern equality.
- `Matrix.primitiveIndex`, `Matrix.IsPrimitive.primitiveIndex_pos`, `Matrix.IsPrimitive.pow_primitiveIndex_pos`, `Matrix.primitiveIndex_le`, `Matrix.IsPrimitive.pow_pos_of_primitiveIndex_le`, `Matrix.primitiveIndex_eq_iff`: primitive index of a square matrix and its order-theoretic characterization for primitive matrices.
- `Matrix.wielandtMatrix`, `Matrix.wielandtMatrix_nonneg`, `Matrix.isPrimitive_wielandtMatrix`, `Matrix.wielandtMatrix_pow_sq_sub_one_apply_last`, `Matrix.wielandtBound_le_primitiveIndex_wielandtMatrix`: Wielandt's `n × n` matrix, its primitivity for `n ≥ 2`, exact vanishing at exponent `(n - 1) ^ 2`, and the lower bound `(n - 1) ^ 2 + 1 ≤ (wielandtMatrix n).primitiveIndex`.
- `Matrix.primitiveIndex_wielandtMatrix_two`, `Matrix.not_isPrimitive_one_fin_two`: concrete evaluation at `n = 2` and non-primitivity of the `2 × 2` identity matrix.

**Sources**: [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Wielandt 1950](https://doi.org/10.1007/bf02230720), *Unzerlegbare, nicht negative Matrizen*


### Irreducibility, Matrix-Contraction Weak Irreducibility, and Z-Eigenpairs of Hypermatrices

`PaperLib.LinearAlgebra.NonnegativeTensor.ZEigenvalue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NonnegativeTensor/ZEigenvalue.lean) · 55 public theorems · 10 definitions · 937 lines

Reusable spectral theory for real order-`r` hypermatrices (`Hypermatrix r V ℝ`) extending `PaperLib.LinearAlgebra.NonnegativeTensor.PerronFrobenius`:

- **Irreducibility and matrix contraction**: Chang–Pearson–Zhang reducibility and irreducibility (`Hypermatrix.IsReducible`, `Hypermatrix.IsIrreducible`), the mode-collapsed nonnegative matrix `Hypermatrix.collapseMatrix` with entries `M_{ij} = ∑_{j₃,…,jᵣ} |A_{i j j₃ … jᵣ}|`, and the equivalence between `Hypermatrix.IsWeaklyIrreducible` and `(collapseMatrix A).IsIrreducible` for symmetric nonnegative hypermatrices of order `r ≥ 2` on a nontrivial finite index type.
- **Z-eigenpairs**: unnormalized Z-eigenpairs (`Hypermatrix.IsZEigenpair`), `ℓ₁`-normalized `Z₁`-eigenpairs (`Hypermatrix.IsZ1Eigenpair`), and `ℓ₂`-normalized `Z₂`-eigenpairs (`Hypermatrix.IsZ2Eigenpair`), together with scaling laws, even/odd order sign symmetries, and index-permutation invariance (including uniqueness-preserving invariance of the Perron H-eigenvector under automorphisms of `A`).
- **Variational and Chang–Pearson–Zhang `Z₂`-eigenpair existence**: the compact nonnegative Euclidean unit sphere `Hypermatrix.unitSphereL2Nonneg`, first-order variational optimality for maximizers of `Hypermatrix.eval` on `unitSphereL2Nonneg`, existence of nonnegative `Z₂`-eigenpairs for symmetric nonnegative hypermatrices, strict positivity of nonnegative Z-eigenvectors under `Hypermatrix.IsIrreducible`, and existence of strictly positive `Z₂`-eigenpairs for symmetric nonnegative irreducible hypermatrices.

**Main declarations**

- `Hypermatrix.IsReducible`, `Hypermatrix.IsIrreducible`, `Hypermatrix.IsIrreducible.isWeaklyIrreducible`: Chang–Pearson–Zhang tensor irreducibility and implication to weak irreducibility.
- `Hypermatrix.collapseMatrix`, `Hypermatrix.collapseMatrix_nonneg`, `Hypermatrix.collapseMatrix_isSymm`, `Hypermatrix.isWeaklyIrreducible_iff_collapseMatrix`: mode-collapsed matrix and characterization of weak irreducibility via `Matrix.IsIrreducible`.
- `Hypermatrix.IsZEigenpair`, `Hypermatrix.IsZ1Eigenpair`, `Hypermatrix.IsZ2Eigenpair`, `Hypermatrix.IsZEigenpair.smul`, `Hypermatrix.IsZEigenpair.neg_of_even`, `Hypermatrix.IsZEigenpair.neg_of_odd`, `Hypermatrix.IsZ2Eigenpair.neg_of_even`, `Hypermatrix.IsZ2Eigenpair.neg_of_odd`: Z-, `Z₁`-, and `Z₂`-eigenpair APIs.
- `Hypermatrix.permute`, `Hypermatrix.contract_permute`, `Hypermatrix.principalEigenvector_comp_of_permute_eq`: index-permutation equivariance and automorphism invariance of `Hypermatrix.principalEigenvector`.
- `Hypermatrix.unitSphereL2Nonneg`, `Hypermatrix.isCompact_unitSphereL2Nonneg`, `Hypermatrix.unitSphereL2Nonneg_nonempty`, `Hypermatrix.isZ2Eigenpair_of_isMaxOn_unitSphereL2Nonneg`, `Hypermatrix.exists_nonneg_isZ2Eigenpair`, `Hypermatrix.mem_posOrthant_of_isZEigenpair_of_isIrreducible`, `Hypermatrix.exists_pos_isZ2Eigenpair_of_isIrreducible`: variational characterization and Chang–Pearson–Zhang existence and positivity theory for `Z₂`-eigenpairs.
- `Hypermatrix.isIrreducible_allOnesTensor`, `Hypermatrix.exists_isWeaklyIrreducible_not_isIrreducible_fin_three`: positive irreducibility benchmark witness for `allOnesTensor`, concrete order-3 witness separating weak irreducibility from irreducibility, plus positive and negative witnesses for `IsZEigenpair`, `IsZ1Eigenpair`, and `IsZ2Eigenpair`.

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Lemmens & Nussbaum 2012](https://doi.org/10.1017/cbo9781139026079), *Nonlinear Perron–Frobenius Theory*; [Qi 2005](https://doi.org/10.1016/j.jsc.2005.05.007), *Eigenvalues of a real supersymmetric tensor*; [Chang, Pearson & Zhang 2008](https://doi.org/10.4310/cms.2008.v6.n2.a12), *Perron-Frobenius theorem for nonnegative tensors*; [Friedland, Gaubert & Han 2013](https://doi.org/10.1016/j.laa.2011.02.042), *Perron–Frobenius theorem for nonnegative multilinear forms and extensions*


