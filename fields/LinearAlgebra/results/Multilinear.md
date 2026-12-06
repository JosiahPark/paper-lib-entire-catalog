# Multilinear

Area `PaperLib.LinearAlgebra.Multilinear` of DeepMind's PaperLib: 15 modules, 1,046 public theorems, 100 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BaseChange` | 55 | Scalar Extension of Finite Indexed Tensor Products and Universal Base Change of Multilinear Maps |
| `Basis` | 41 | Coordinate Bases, Biorthogonality, and Rank Formulas for Multilinear Maps |
| `BiquadraticTensor/Basic` | 170 | Biquadratic Tensors: Symmetries, Contractions, Half-Gradients, and Positivity |
| `BiquadraticTensor/MEigenvalue` | 70 | M-Eigenvalues, KKT Stationarity, and Variational Characterization for Biquadratic Tensors |
| `Derivation` | 73 | Slotwise Endomorphism Derivations, Coproduct Leibniz Laws, and Linear Derivatives |
| `Hyperdeterminant` | 14 | Hyperdeterminants of Order-`k` Hypermatrices via Macaulay Resultants |
| `HyperdeterminantCongruence` | 6 | Congruence Covariance and Nullstellensatz for Hyperdeterminants |
| `HypermatrixMultilinear` | 36 | Thomas Polarization Identity, Hypermatrix Multilinear Forms, and Mode-`k` Congruence |
| `MultilinearMetric` | 100 | Multilinear Spectral Contraction Bounds, Tensor Mahalanobis Metrics, and Graph Laplacians |
| `PartitionRank` | 89 | Partition Rank and Approximate Symmetry for Multilinear Forms |
| `PiezoelectricTensor/Basic` | 115 | Third-Order Tensors, Piezoelectric and Kleinman Symmetries, and Congruence |
| `PiezoelectricTensor/CEigenvalue` | 83 | C-Eigenvalues, Variational Characterization, and Best Rank-One Approximation |
| `PiezoelectricTensor/SphereMax` | 49 | Euclidean Unit-Sphere Extremization, Planar Harmonics, and Two-by-Two Eigenvalues |
| `Radical` | 69 | Slot Radicals, Slotwise Nondegeneracy, and Conormal Quotient Descent for Multilinear Maps |
| `SliceRank` | 76 | Slice Rank of Higher-Order Tensors and Tao's Diagonal Lemma |

### Scalar Extension of Finite Indexed Tensor Products and Universal Base Change of Multilinear Maps

`PaperLib.LinearAlgebra.Multilinear.BaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Multilinear/BaseChange.lean) · 55 public theorems · 6 definitions · 839 lines

Given a commutative semiring `R`, a commutative `R`-algebra `A`, and a finite family of `R`-modules `M : ι → Type*`, this module develops the canonical scalar-extension isomorphism for finite indexed tensor products together with both universal lifted base change and tensor-codomain base change for dependent multilinear maps:

1. **Scalar extension of finite indexed tensor products (`PiTensorProduct.equivBaseChange`)**: Without flatness or freeness hypotheses, the indexed `A`-tensor product `⨂[A] i, A ⊗[R] M i` is canonically `A`-linearly isomorphic to `A ⊗[R] (⨂[R] i, M i)`, mapping `⨂ₜ[A] i, (a i ⊗ₜ[R] m i)` to `(∏ i, a i) ⊗ₜ[R] (⨂ₜ[R] i, m i)` with inverse sending `a ⊗ₜ[R] (⨂ₜ[R] i, m i)` to `a • ⨂ₜ[A] i, (1 ⊗ₜ[R] m i)`. We establish pure-tensor extensionality (`PiTensorProduct.ext_tprod_baseChange`, `PiTensorProduct.ext_tprod_one_tmul`), uniqueness (`PiTensorProduct.equivBaseChange_unique`), factorwise naturality (`PiTensorProduct.equivBaseChange_map`), and index-bijection naturality (`PiTensorProduct.equivBaseChange_reindex`).
2. **`A`-linear universal property (`PiTensorProduct.liftOfAlgebra`) and universal lifted base change (`MultilinearMap.liftBaseChangeEquiv`, `MultilinearMap.liftBaseChange`)**: For an `A`-module codomain `N` equipped with a compatible `R`-module structure, we upgrade `PiTensorProduct.lift` to an `A`-linear equivalence `PiTensorProduct.liftOfAlgebra` and compose it with `LinearMap.liftBaseChangeEquiv` and `PiTensorProduct.equivBaseChange` to obtain the universal `A`-linear equivalence `MultilinearMap.liftBaseChangeEquiv` between `(Π i, M i) →ₘₗ[R] N` and `(Π i, A ⊗[R] M i) →ₘₗ[A] N`, characterized by unit pure-tensor evaluation (`MultilinearMap.ext_one_tmul`, `MultilinearMap.eq_liftBaseChange_iff`).
3. **Tensor-codomain scalar extension (`MultilinearMap.baseChange`, `MultilinearMap.baseChangeLinearMap`)**: For an arbitrary `R`-module `P`, pushing `f : (Π i, M i) →ₘₗ[R] P` forward along `TensorProduct.mk R A P 1` and lifting gives `f.baseChange A : (Π i, A ⊗[R] M i) →ₘₗ[A] A ⊗[R] P` and its `R`-linear bundling `MultilinearMap.baseChangeLinearMap`, together with domain/codomain functoriality, reindexing, factorization of `MultilinearMap.liftBaseChange`, and base-ring identity comparison along `TensorProduct.lid`.
4. **Currying compatibility, symmetry preservation, and non-vacuity witnesses**: Both `MultilinearMap.liftBaseChange` and `MultilinearMap.baseChange` commute with `MultilinearMap.curryLeft` on pure tensors (`MultilinearMap.curryLeft_liftBaseChange_tmul`, `MultilinearMap.curryLeft_baseChange_tmul`) and preserve `MultilinearMap.IsSymmetric` on constant families (`MultilinearMap.IsSymmetric.liftBaseChange`, `MultilinearMap.IsSymmetric.baseChange`). Non-vacuity is witnessed over `Polynomial ℤ` on `ℤ × ℤ` (`MultilinearMap.exists_liftBaseChange_ne_zero`, `MultilinearMap.exists_baseChange_ne_zero`).

**Main declarations**

- `MultilinearMap.instIsScalarTower`: pointwise scalar tower instance on `(Π i, M i) →ₘₗ[R] N`.
- `PiTensorProduct.equivBaseChange`, `PiTensorProduct.equivBaseChange_tprod_tmul`, `PiTensorProduct.equivBaseChange_tprod_one_tmul`, `PiTensorProduct.equivBaseChange_symm_tmul_tprod`, `PiTensorProduct.ext_tprod_baseChange`, `PiTensorProduct.ext_tprod_one_tmul`, `PiTensorProduct.equivBaseChange_unique`, `PiTensorProduct.equivBaseChange_map`, `PiTensorProduct.equivBaseChange_reindex`: scalar-extension `A`-linear isomorphism of finite indexed tensor products, pure-tensor evaluation and extensionality, uniqueness, and naturality.
- `PiTensorProduct.liftOfAlgebra`, `PiTensorProduct.liftOfAlgebra_def`, `PiTensorProduct.liftOfAlgebra_apply`, `PiTensorProduct.liftOfAlgebra_symm_apply`, `PiTensorProduct.liftOfAlgebra_apply_tprod`: `A`-linear universal property of `PiTensorProduct` for codomains with a commuting `A`-module structure.
- `MultilinearMap.liftBaseChangeEquiv`, `MultilinearMap.liftBaseChange`, `MultilinearMap.liftBaseChange_tmul`, `MultilinearMap.liftBaseChange_one_tmul`, `MultilinearMap.ext_one_tmul`, `MultilinearMap.eq_liftBaseChange_iff`, `MultilinearMap.liftBaseChange_unique`, `MultilinearMap.liftBaseChange_compLinearMap`, `MultilinearMap.compMultilinearMap_liftBaseChange`, `MultilinearMap.domDomCongr_liftBaseChange`, `MultilinearMap.liftBaseChange_self`: universal lifted base-change equivalence, evaluation, extensionality, and functoriality.
- `MultilinearMap.baseChange`, `MultilinearMap.baseChangeLinearMap`, `MultilinearMap.baseChange_tmul`, `MultilinearMap.baseChange_one_tmul`, `MultilinearMap.eq_baseChange_iff`, `MultilinearMap.baseChange_unique`, `MultilinearMap.baseChange_compLinearMap`, `MultilinearMap.baseChange_compMultilinearMap`, `MultilinearMap.domDomCongr_baseChange`, `MultilinearMap.liftBaseChange_compMultilinearMap`, `MultilinearMap.lid_compMultilinearMap_baseChange_self`: tensor-codomain scalar extension, linearity, functoriality, factorization, and base-ring identity comparison.
- `MultilinearMap.curryLeft_liftBaseChange_tmul`, `MultilinearMap.curryLeft_liftBaseChange_one_tmul`, `MultilinearMap.curryLeft_baseChange_tmul`, `MultilinearMap.curryLeft_baseChange_one_tmul`, `MultilinearMap.IsSymmetric.liftBaseChange`, `MultilinearMap.IsSymmetric.baseChange`, `MultilinearMap.exists_liftBaseChange_ne_zero`, `MultilinearMap.exists_baseChange_ne_zero`: currying compatibility, symmetry preservation, and nontrivial witnesses over `Polynomial ℤ`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Coordinate Bases, Biorthogonality, and Rank Formulas for Multilinear Maps

`PaperLib.LinearAlgebra.Multilinear.Basis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Multilinear/Basis.lean) · 41 public theorems · 4 definitions · 627 lines

Given a family of `R`-modules `M : ι → Type*` equipped with bases `b : ∀ i, Module.Basis (κ i) R (M i)` over a commutative semiring `R`, every multi-index `p : ∀ i, κ i` determines a basis tuple `Module.Basis.multilinearTuple b p : ∀ i, M i` (`i ↦ b i (p i)`) and—when `ι` is finite—an elementary coordinate multilinear form `Module.Basis.multilinearElem b p : (Π i, M i) →ₘₗ[R] R` evaluating `m : ∀ i, M i` to the product `∏ i, (b i).coord (p i) (m i)` of dual coordinate functionals.

**Main declarations**

- `Module.Basis.multilinearTuple`, `Module.Basis.multilinearTuple_def`, `Module.Basis.multilinearTuple_apply`, `Module.Basis.multilinearTuple_injective`, `Module.Basis.multilinearTuple_inj`, `Module.Basis.ext_multilinearTuple`, `Module.Basis.ext_multilinearTuple_of_eq`, `Module.Basis.piTensorProduct_tprod_multilinearTuple`: indexed basis tuples, extensionality, and pure-tensor identification with `Basis.piTensorProduct`.
- `Module.Basis.multilinearElem`, `Module.Basis.multilinearElem_def`, `Module.Basis.multilinearElem_apply`, `Module.Basis.multilinearElem_apply_repr`, `Module.Basis.multilinearElem_self`, `Module.Basis.multilinearElem_ne`, `Module.Basis.multilinearElem_apply_multilinearTuple`, `Module.Basis.multilinearElem_ne_zero`, `Module.Basis.multilinearElem_smulRight_eq_multilinearMap`, `Module.Basis.lift_multilinearElem`, `Module.Basis.lift_multilinearElem_eq_dualBasis`, `Module.Basis.lift_multilinearElem_eq_dualDistrib`: elementary coordinate multilinear forms, biorthogonality, and bridges to `Basis.multilinearMap`, `Basis.piTensorProduct`, and `PiTensorProduct.dualDistrib`.
- `Module.Basis.multilinearMap_apply_eq_sum_multilinearElem`, `Module.Basis.eq_sum_multilinearElem_smulRight`, `Module.Basis.multilinearMapCoordEquiv`, `Module.Basis.multilinearMapCoordEquiv_def`, `Module.Basis.multilinearMapCoordEquiv_apply`, `Module.Basis.multilinearMapCoordEquiv_symm_apply`, `Module.Basis.multilinearMapCoordEquiv_symm_single`, `Module.Basis.multilinearMapCoordEquiv_compMultilinearMap`, `Module.Basis.multilinearMapCoordEquiv_symm_comp`: coordinate expansions and explicit `S`-linear coordinate equivalence for vector-valued multilinear maps.
- `Module.Basis.multilinearMapScalarBasis`, `Module.Basis.multilinearMapScalarBasis_def`, `Module.Basis.multilinearMapScalarBasis_apply`, `Module.Basis.multilinearMapScalarBasis_repr_apply`, `Module.Basis.multilinearMapScalarBasis_equivFun`, `Module.Basis.lift_multilinearMapScalarBasis`, `Module.Basis.map_lift_multilinearMapScalarBasis`: canonical `R`-basis of scalar multilinear forms and its universal-lift identification with `(Basis.piTensorProduct b).dualBasis`.
- `Module.Basis.finrank_multilinearMap_scalar`, `Module.Basis.finrank_multilinearMap`, `Module.Basis.finrank_multilinearMap_of_basis`, `MultilinearMap.instModuleFree`, `MultilinearMap.instModuleFinite`, `MultilinearMap.finrank_eq_prod_mul`, `MultilinearMap.finrank_scalar_eq_prod`, `MultilinearMap.finrank_const_eq_pow_mul`, `MultilinearMap.finrank_const_scalar_eq_pow`, `MultilinearMap.exists_multilinearElem_ne_zero`, `MultilinearMap.finrank_heterogeneous_witness_eq_twelve`: freeness/finiteness instances, guarded rank product formulas, and concrete `ℤ`-witnesses.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Biquadratic Tensors: Symmetries, Contractions, Half-Gradients, and Positivity

`PaperLib.LinearAlgebra.Multilinear.BiquadraticTensor.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Multilinear/BiquadraticTensor/Basic.lean) · 170 public theorems · 23 definitions · 1,402 lines

Algebraic and order-theoretic foundations for fourth-order biquadratic tensors `PaperLib.BiquadraticTensor I J R := I → J → I → J → R` over general scalar types `R` (semirings, commutative semirings, fields of characteristic zero, strict ordered fields, and `ℝ`): structural predicates (`IsWeaklySymm`, `IsSymm`, `IsNonneg`, `IsPos`, `IsDiagonal`), canonical constructions (`idTensor`, `allOnesTensor`, `kronMatrix`, `symmetrize`, `HasSymmKronDecomp`, `reindex`), biquadratic evaluation `eval`, four mode contractions (`contractXRight`, `contractXLeft`, `contractYRight`, `contractYLeft`), symmetrized half-gradients (`gradX`, `gradY`), associated symmetric quadratic-form matrices (`matX`, `matY`), real positive (semi)definiteness (`IsPosSemidef`, `IsPosDef`), and explicit `Fin 2` non-vacuity and separation witnesses.

**Main declarations**

- `PaperLib.BiquadraticTensor`: `abbrev` for `I → J → I → J → R`.
- `PaperLib.BiquadraticTensor.IsWeaklySymm`, `PaperLib.BiquadraticTensor.IsSymm`, `PaperLib.BiquadraticTensor.IsNonneg`, `PaperLib.BiquadraticTensor.IsPos`, `PaperLib.BiquadraticTensor.IsDiagonal`: structural predicates with characterization equivalences, implication bridges, linear closure, and `reindex` invariance.
- `PaperLib.BiquadraticTensor.idTensor`, `PaperLib.BiquadraticTensor.allOnesTensor`, `PaperLib.BiquadraticTensor.kronMatrix`, `PaperLib.BiquadraticTensor.symmetrize`, `PaperLib.BiquadraticTensor.HasSymmKronDecomp`, `PaperLib.BiquadraticTensor.reindex`: canonical constructions, symmetrization, symmetric Kronecker-product decomposition, and index reindexing.
- `PaperLib.BiquadraticTensor.eval`, `PaperLib.BiquadraticTensor.contractXRight`, `PaperLib.BiquadraticTensor.contractXLeft`, `PaperLib.BiquadraticTensor.contractYRight`, `PaperLib.BiquadraticTensor.contractYLeft`: biquadratic form and four directional contractions.
- `PaperLib.BiquadraticTensor.gradX`, `PaperLib.BiquadraticTensor.gradY`, `PaperLib.BiquadraticTensor.matX`, `PaperLib.BiquadraticTensor.matY`: half-gradients, symmetric quadratic-form matrices, `matX_mulVec`, `matY_mulVec`, `dotProduct_gradX`, `dotProduct_gradY`, `symmetrize_eval`, `symmetrize_gradX`, `symmetrize_gradY`, `HasSymmKronDecomp.eval_eq`, and `IsNonneg.abs_eval_le_eval_abs`.
- `PaperLib.BiquadraticTensor.IsPosSemidef`, `PaperLib.BiquadraticTensor.IsPosDef`: real positive semidefiniteness and positive definiteness on `PaperLib.Matrix.unitDotSphere`.
- `PaperLib.BiquadraticTensor.exists_isSymm_fin_two`, `PaperLib.BiquadraticTensor.exists_isWeaklySymm_not_isSymm`, `PaperLib.BiquadraticTensor.exists_not_isWeaklySymm`, `PaperLib.BiquadraticTensor.exists_isPos_fin_two`, `PaperLib.BiquadraticTensor.exists_isNonneg_not_isPos`, `PaperLib.BiquadraticTensor.exists_not_isNonneg`, `PaperLib.BiquadraticTensor.exists_isDiagonal_fin_two`, `PaperLib.BiquadraticTensor.exists_not_isDiagonal`, `PaperLib.BiquadraticTensor.exists_isPosDef_fin_two`, `PaperLib.BiquadraticTensor.exists_isPosSemidef_not_isPosDef`, `PaperLib.BiquadraticTensor.exists_not_isPosSemidef`: nontrivial `Fin 2` witnesses.

**Literature-linked results**

- *theorem, close match* — Definitions of fourth-order biquadratic tensors, symmetry/positivity classes, symmetrization, directional contractions, associated symmetric matrices, and half-gradients. (17 declarations; Qi & Luo 2017; Qi 2005; Ni, Qi & Wang 2008)
- *theorem, close match* — Symmetry hierarchy, diagonal tensor symmetry, and linear closure properties of biquadratic tensors. (7 declarations; Qi & Luo 2017; Ni, Qi & Wang 2008)

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Qi 2005](https://doi.org/10.1016/j.jsc.2005.05.007), *Eigenvalues of a real supersymmetric tensor*; [Ni, Qi & Wang 2008](https://doi.org/10.1109/tac.2008.923679), *An Eigenvalue Method for Testing Positive Definiteness of a Multivariate Form*


### M-Eigenvalues, KKT Stationarity, and Variational Characterization for Biquadratic Tensors

`PaperLib.LinearAlgebra.Multilinear.BiquadraticTensor.MEigenvalue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Multilinear/BiquadraticTensor/MEigenvalue.lean) · 70 public theorems · 7 definitions · 793 lines

Flags: 3 formalization caveats

Spectral theory of M-eigenpairs and M-eigenvalues for real fourth-order biquadratic tensors `PaperLib.BiquadraticTensor I J ℝ`: the product unit sphere `unitSphereProd I J`, continuity of `eval`, `gradX`, and `gradY`, M-eigenpairs and M-eigenvalues with sign-orbit, reindexing, and symmetrization invariance, purely algebraic KKT stationarity on `unitSphereProd I J`, the Qi–Dai–Han / Qi–Cui variational existence and compactness theorem (`maxMEigenvalue`, `minMEigenvalue`, `mSpectralRadius`), M-eigenvalue characterizations of positive semidefiniteness and positive definiteness, and explicit `Fin 2` witnesses.

**Main declarations**

- `PaperLib.BiquadraticTensor.unitSphereProd`: product of Euclidean unit spheres `PaperLib.Matrix.unitDotSphere I ×ˢ PaperLib.Matrix.unitDotSphere J`, with compactness, closedness, and nonemptiness.
- `PaperLib.BiquadraticTensor.continuous_eval`, `PaperLib.BiquadraticTensor.continuous_gradX`, `PaperLib.BiquadraticTensor.continuous_gradY`: continuity of evaluation and half-gradients.
- `PaperLib.BiquadraticTensor.IsMEigenpair`, `PaperLib.BiquadraticTensor.IsMEigenvalue`, `PaperLib.BiquadraticTensor.mEigenvalueSet`: M-eigenpairs, M-eigenvalues, Rayleigh identity, sign-orbit symmetries, reindexing invariance, and symmetrization invariance.
- `PaperLib.BiquadraticTensor.isMEigenpair_of_isMaxOn_unitSphereProd`, `PaperLib.BiquadraticTensor.isMEigenpair_of_isMinOn_unitSphereProd`: calculus-free algebraic KKT stationarity theorems on `unitSphereProd I J`.
- `PaperLib.BiquadraticTensor.exists_isMEigenpair_isGreatest_eval`, `PaperLib.BiquadraticTensor.exists_isMEigenpair_isLeast_eval`, `PaperLib.BiquadraticTensor.mEigenvalueSet_nonempty`, `PaperLib.BiquadraticTensor.isCompact_mEigenvalueSet`, `PaperLib.BiquadraticTensor.isClosed_mEigenvalueSet`, `PaperLib.BiquadraticTensor.bddAbove_mEigenvalueSet`, `PaperLib.BiquadraticTensor.bddBelow_mEigenvalueSet`: existence and topological properties of the M-spectrum.
- `PaperLib.BiquadraticTensor.maxMEigenvalue`, `PaperLib.BiquadraticTensor.minMEigenvalue`, `PaperLib.BiquadraticTensor.mSpectralRadius`: extremal M-eigenvalues and M-spectral radius, variational identities, reindexing invariance, and definiteness equivalences (`isPosSemidef_iff_forall_isMEigenvalue_nonneg`, `isPosSemidef_iff_minMEigenvalue_nonneg`, `isPosDef_iff_forall_isMEigenvalue_pos`, `isPosDef_iff_minMEigenvalue_pos`).
- `PaperLib.BiquadraticTensor.idTensor_isMEigenpair`, `PaperLib.BiquadraticTensor.idTensor_maxMEigenvalue`, `PaperLib.BiquadraticTensor.exists_idTensor_mEigenvalue_fin_two`, `PaperLib.BiquadraticTensor.exists_neg_idTensor_not_isPosSemidef_fin_two`: concrete `Fin 2` witnesses.

**Literature-linked results**

- *theorem, exact match* — Definitions of the product unit sphere, M-eigenpairs and M-eigenvalues, M-spectrum, extremal M-eigenvalues, and M-spectral radius of a real biquadratic tensor. (7 declarations; Qi & Luo 2017; Qi 2005; Ni, Qi & Wang 2008)
- *theorem, exact match* — Compactness of the product unit sphere, continuity of biquadratic evaluation and half-gradients, and Rayleigh-quotient evaluation identity for M-eigenpairs. (6 declarations; Qi & Luo 2017; Qi 2005; Ni, Qi & Wang 2008)

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Qi 2005](https://doi.org/10.1016/j.jsc.2005.05.007), *Eigenvalues of a real supersymmetric tensor*; [Ni, Qi & Wang 2008](https://doi.org/10.1109/tac.2008.923679), *An Eigenvalue Method for Testing Positive Definiteness of a Multivariate Form*


### Slotwise Endomorphism Derivations, Coproduct Leibniz Laws, and Linear Derivatives

`PaperLib.LinearAlgebra.Multilinear.Derivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Multilinear/Derivation.lean) · 73 public theorems · 10 definitions · 848 lines

Over a commutative semiring `R` and a finite index set `ι`, a family of module endomorphisms `φ : ∀ i, Module.End R (M i)` acts contravariantly on dependent multilinear maps `f : (Π i, M i) →ₘₗ[R] N` by summing single-slot precompositions (`MultilinearMap.compSlot` and `MultilinearMap.slotDerivation`). This module develops the linear, differential, Lie-commutator, and domain-coproduct Leibniz calculus of slotwise derivations:

1. *Single-slot precomposition and slotwise endomorphism derivations*: Bundled single-slot precomposition `MultilinearMap.compSlot`, slotwise derivation `MultilinearMap.slotDerivation`, constant-family `LinearMap.multilinearDerivation`, postcomposition naturality, Euler homogeneity on the identity family, and the universal tensor slot-sum bridge to `TauCeti.PiTensorProduct.slotSum`.
2. *Directional linear derivatives, currying, alternating, and symmetric bridges*: Identification with Mathlib's directional linear derivative `MultilinearMap.linearDeriv` and the semiring Euler identity `MultilinearMap.linearDeriv_self`, left-currying decomposition along `Fin (n + 1)`, compatibility with `LinearMap.alternatingDerivation`, reindexing naturality, and preservation of `MultilinearMap.IsSymmetric`.
3. *Lie commutator reversal and non-commutativity witness*: Contravariant commutator reversal `D_φ ∘ D_ψ - D_ψ ∘ D_φ = D_{ψ ∘ φ} - D_{φ ∘ ψ}` on general dependent multilinear maps and an explicit `ℤ × ℤ` shear witness demonstrating non-commutativity.
4. *Domain-coproduct and bilinear cup-product Leibniz rules*: Exact Leibniz product law for `MultilinearMap.domCoprodDep` and `MultilinearMap.domCoprod`, paired domain-coproducts (`MultilinearMap.pairedDomCoprodDep`, `MultilinearMap.pairedDomCoprod`) along any `R`-bilinear map `μ : N₁ →ₗ[R] N₂ →ₗ[R] P`, their bundled bilinear maps, and cup-product Leibniz rules specialized to non-unital associative algebras via `LinearMap.mul`.

**Main declarations**

- `MultilinearMap.compSlot`, `MultilinearMap.compSlot_def`, `MultilinearMap.compSlot_apply`: `R`-linear single-slot precomposition operator on dependent multilinear maps.
- `MultilinearMap.slotDerivation`, `MultilinearMap.slotDerivation_def`, `MultilinearMap.slotDerivation_apply`, `LinearMap.multilinearDerivation`, `LinearMap.multilinearDerivation_def`, `LinearMap.multilinearDerivation_apply`: slotwise endomorphism derivation on dependent and constant-family multilinear maps.
- `MultilinearMap.slotDerivation_id`, `LinearMap.multilinearDerivation_id`, `MultilinearMap.lift_slotDerivation`, `MultilinearMap.slotDerivation_apply_eq_linearDeriv`, `MultilinearMap.linearDeriv_self`: Euler homogeneity, universal `PiTensorProduct` slot-sum bridge, and directional linear-derivative identities.
- `MultilinearMap.curryLeft_slotDerivation`, `LinearMap.curryLeft_multilinearDerivation`, `LinearMap.toMultilinearMap_alternatingDerivation`, `MultilinearMap.domDomCongrLinearEquiv'_slotDerivation`, `MultilinearMap.domDomCongr_slotDerivation`, `LinearMap.domDomCongr_multilinearDerivation`, `MultilinearMap.IsSymmetric.multilinearDerivation`: currying, alternating, reindexing, and symmetry bridges.
- `MultilinearMap.slotDerivation_slotDerivation_sub`, `MultilinearMap.slotDerivation_comp_sub_comp`, `LinearMap.multilinearDerivation_multilinearDerivation_sub`, `LinearMap.multilinearDerivation_comp_sub_comp`, `MultilinearMap.exists_multilinearDerivation_commutator_ne_zero`: contravariant Lie commutator reversal and concrete `ℤ × ℤ` non-commuting witness.
- `MultilinearMap.slotDerivation_domCoprodDep`, `MultilinearMap.slotDerivation_domCoprod`, `LinearMap.multilinearDerivation_domCoprod`, `MultilinearMap.pairedDomCoprodDep`, `MultilinearMap.pairedDomCoprodDepBilin`, `MultilinearMap.pairedDomCoprod`, `MultilinearMap.pairedDomCoprodBilin`, `MultilinearMap.slotDerivation_pairedDomCoprodDep`, `MultilinearMap.slotDerivation_pairedDomCoprod`, `LinearMap.multilinearDerivation_pairedDomCoprod`, `MultilinearMap.slotDerivation_pairedDomCoprodDep_mul`, `LinearMap.multilinearDerivation_pairedDomCoprod_mul`: domain-coproduct and bilinear cup-product Leibniz derivation rules.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Chevalley & Eilenberg 1948](https://doi.org/10.2307/1990637), *Cohomology Theory of Lie Groups and Lie Algebras*


### Hyperdeterminants of Order-`k` Hypermatrices via Macaulay Resultants

`PaperLib.LinearAlgebra.Multilinear.Hyperdeterminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Multilinear/Hyperdeterminant.lean) · 14 public theorems · 2 definitions · 527 lines

Flags: 1 formalization caveat

This module defines the hyperdeterminant `Hypermatrix.hyperdet` of an order-`k`, dimension-`n` hypermatrix `A : Hypermatrix k (Fin n) R` (`1 ≤ n`, `2 ≤ k`) over an arbitrary commutative ring `R` as the multivariate Macaulay resultant (`PaperLib.MvPolynomial.multivariateResultant`) of its `(k - 1)`-contraction polynomial system `A.contractionPoly` (Gel'fand–Kapranov–Zelevinsky 1994, Ch. 14; Qi 2005, *Eigenvalues of a real supersymmetric tensor*, J. Symbolic Comput. 40), and develops its foundational algebraic properties under standard Lean axioms:

1. **Contraction polynomial system (`Hypermatrix.contractionPoly`)**: For `A : Hypermatrix k (Fin n) R`, `A.contractionPoly i : MvPolynomial (Fin n) R` is the homogeneous degree-`(k - 1)` polynomial `∑ m : Fin (k - 1) → Fin n, C (A (consIdx i m)) * ∏ j, X (m j)` for `1 ≤ k` (and `0` for `k = 0`). Evaluating `A.contractionPoly i` at `x : Fin n → R` equals `A.contract x i` (`Hypermatrix.eval_contractionPoly`), each form is homogeneous of degree `k - 1` (`Hypermatrix.isHomogeneous_contractionPoly`), and base change along `φ : R →+* S` commutes with `contractionPoly` (`Hypermatrix.map_contractionPoly`).
2. **Hyperdeterminant and ring-homomorphism naturality (`Hypermatrix.hyperdet`, `Hypermatrix.hyperdet_eq_multivariateResultant`, `Hypermatrix.map_hyperdet`)**: Defining `A.hyperdet` as `PaperLib.MvPolynomial.multivariateResultant h.1 (fun _ ↦ _) A.contractionPoly` for `1 ≤ n ∧ 2 ≤ k` (and `0` otherwise) yields a polynomial invariant in the entries of `A` commuting with every ring homomorphism `φ : R →+* S`.
3. **Mode-`k` congruence covariance of contraction systems** (`Hypermatrix.contract_congruenceTransform`, `Hypermatrix.contractionPoly_congruenceTransform`): For any `Z : Matrix W V R` and `1 ≤ k`, contracting `A.congruenceTransform Z` with `x` equals `Zᵀ *ᵥ A.contract (Z *ᵥ x)`. On `Fin n` for `1 ≤ k`, this lifts over every commutative semiring `R` to the polynomial identity `(A.congruenceTransform Z).contractionPoly i =` `∑ j, C (Z j i) * aeval (fun b ↦ ∑ c, C (Z b c) * X c) (A.contractionPoly j)`.
4. **Base-case formulas (under standard Lean axioms)**:
- Order `k = 2` (`Hypermatrix.hyperdet_two`, for `1 ≤ n`): `A.hyperdet` equals the ordinary matrix determinant `(Matrix.of fun i j : Fin n ↦ A ![i, j]).det`.
- Dimension `n = 1` (`Hypermatrix.hyperdet_one_dim`, for `2 ≤ k`): `A.hyperdet = A (fun _ ↦ 0)`.
- Dimension `n = 2` (`Hypermatrix.hyperdet_fin_two`, for `2 ≤ k`): `A.hyperdet` equals the univariate Sylvester resultant `Polynomial.resultant` of the dehomogenized contraction polynomials at `X 0 ↦ 1, X 1 ↦ Polynomial.X` (with index `1` first, `0` second).

**Main declarations**

- `Hypermatrix.contractionPoly`, `Hypermatrix.contractionPoly_def`, `Hypermatrix.contractionPoly_zero_order`, `Hypermatrix.contractionPoly_apply_succ`, `Hypermatrix.eval_contractionPoly`, `Hypermatrix.isHomogeneous_contractionPoly`, `Hypermatrix.map_contractionPoly`.
- `Hypermatrix.hyperdet`, `Hypermatrix.hyperdet_def`, `Hypermatrix.hyperdet_eq_multivariateResultant`, `Hypermatrix.map_hyperdet`.
- `Hypermatrix.contract_congruenceTransform`, `Hypermatrix.contractionPoly_congruenceTransform`.
- `Hypermatrix.hyperdet_two`, `Hypermatrix.hyperdet_one_dim`, `Hypermatrix.hyperdet_fin_two`.

**Sources**: [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Qi 2005](https://doi.org/10.1016/j.jsc.2005.05.007), *Eigenvalues of a real supersymmetric tensor*; [Hu, Huang, Ling & Qi 2013](https://doi.org/10.1016/j.jsc.2012.10.001), *On determinants and eigenvalue theory of tensors*


### Congruence Covariance and Nullstellensatz for Hyperdeterminants

`PaperLib.LinearAlgebra.Multilinear.HyperdeterminantCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Multilinear/HyperdeterminantCongruence.lean) · 6 public theorems · 0 definitions · 261 lines

This module establishes the transformation and vanishing laws of `Hypermatrix.hyperdet` from `PaperLib.RingTheory.MvPolynomial.MacaulayResultant.Composition` and `PaperLib.RingTheory.MvPolynomial.MacaulayResultant.ZeroLocus`, together with base-case specializations and sharpness over `ℝ`:

1. **Mode-`k` congruence covariance (`Hypermatrix.hyperdet_congruenceTransform`)**: For `1 ≤ n`, `2 ≤ k`, `A : Hypermatrix k (Fin n) R`, and `Z : Matrix (Fin n) (Fin n) R`, `(A.congruenceTransform Z).hyperdet = Z.det ^ (k * (k - 1) ^ (n - 1)) * A.hyperdet` (Hu–Huang–Ling–Qi 2013, Prop. 4.4), proved via the Macaulay–Jouanolou composition formula `PaperLib.MvPolynomial.multivariateResultant_comp`.
2. **Coordinate-permutation invariance (`Hypermatrix.hyperdet_reindex`)**: For `1 ≤ n`, `2 ≤ k`, and any permutation `e : Fin n ≃ Fin n`, `(fun m : Fin k → Fin n ↦ A (e ∘ m)).hyperdet = A.hyperdet`.
3. **Algebraically closed non-trivial-kernel criterion (`Hypermatrix.hyperdet_eq_zero_iff`)**: Over an algebraically closed field `K`, for `1 ≤ n` and `2 ≤ k`, `A.hyperdet = 0` if and only if there exists `x ≠ 0` in `Fin n → K` such that `A.contract x = 0`, deduced from `PaperLib.MvPolynomial.multivariateResultant_eq_zero_iff`.
4. **Base-case congruences and sharpness over `ℝ`**: Specializations of congruence covariance for `k = 2` (`Hypermatrix.hyperdet_congruenceTransform_two`) and `n = 1` (`Hypermatrix.hyperdet_congruenceTransform_one_dim`), and an example over `ℝ` showing that algebraic closure cannot be dropped in `Hypermatrix.hyperdet_eq_zero_iff`.

**Main results**

- `Hypermatrix.hyperdet_congruenceTransform`: mode-`k` congruence scaling by `Z.det ^ (k * (k - 1) ^ (n - 1))`.
- `Hypermatrix.hyperdet_reindex`: permutation invariance of `Hypermatrix.hyperdet`.
- `Hypermatrix.hyperdet_eq_zero_iff`: vanishing iff nontrivial contraction kernel over an algebraically closed field.
- `Hypermatrix.hyperdet_congruenceTransform_two`, `Hypermatrix.hyperdet_congruenceTransform_one_dim`: base-case specializations for `k = 2` and `n = 1`.
- `Hypermatrix.exists_real_hyperdet_zero_no_nontrivial_kernel`: sharpness over `ℝ` showing that algebraic closure cannot be omitted.

**Sources**: [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Qi 2005](https://doi.org/10.1016/j.jsc.2005.05.007), *Eigenvalues of a real supersymmetric tensor*; [Hu, Huang, Ling & Qi 2013](https://doi.org/10.1016/j.jsc.2012.10.001), *On determinants and eigenvalue theory of tensors*


### Thomas Polarization Identity, Hypermatrix Multilinear Forms, and Mode-`k` Congruence

`PaperLib.LinearAlgebra.Multilinear.HypermatrixMultilinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Multilinear/HypermatrixMultilinear.lean) · 36 public theorems · 3 definitions · 557 lines

This module builds characteristic-zero and torsion-free polarization lifts on top of `TauCeti.fwdDiffList` and `MultilinearMap.IsSymmetric.fwdDiffList_ofFn_evalDiag`, together with the multilinear form, submodule restriction, and mode-`k` matrix congruence calculus for order-`k` hypermatrices (`Hypermatrix k V R`):

1. **Thomas's polarization identity and torsion-free diagonal rigidity (`MultilinearMap`)**: Thomas's integral polarization identity `MultilinearMap.thomas_polarization_smul` over arbitrary semirings via `TauCeti.fwdDiffList`, characteristic-zero field inversion `MultilinearMap.thomas_polarization` without requiring an explicit `[Module ℚ F]` instance, and diagonal uniqueness `MultilinearMap.eq_of_diag_eq` for symmetric multilinear maps into additively torsion-free codomains (including non-`ℚ`-modules such as `ℤ`).
2. **Hypermatrix multilinear forms, submodule restriction, and mode-`k` congruence (`Hypermatrix`)**: Canonical `k`-multilinear form `Hypermatrix.toMultilinearMap` for `A : Hypermatrix k V R`, diagonal specialization `Hypermatrix.toMultilinearMap_diag` recovering `A.eval`, symmetry preservation `Hypermatrix.IsSymmetric.toMultilinearMap`, algebraic linearity laws, diagonal uniqueness `Hypermatrix.toMultilinearMap_eq_of_eval_eq`, submodule restriction `Hypermatrix.restrictSubmodule` and subspace diagonal rigidity `Hypermatrix.toMultilinearMap_eq_on_submodule_of_eval_eq`, and mode-`k` matrix congruence `Hypermatrix.congruenceTransform` with functoriality under matrix identity and multiplication, evaluation covariance `Hypermatrix.congruenceTransform_eval`, and symmetry preservation.
3. **Positive and sharpness witnesses**: Explicit evaluation of Thomas's polarization identity on symmetric trilinear forms over `ℚ`/`ℝ`, mode-`k` congruence witness on order-`3` hypermatrices, and sharpness counterexamples showing failure of diagonal uniqueness when `MultilinearMap.IsSymmetric` or `Hypermatrix.IsSymmetric` is omitted.

**Main declarations**

- `MultilinearMap.thomas_polarization_smul`, `MultilinearMap.thomas_polarization`, `MultilinearMap.eq_of_diag_eq`: Thomas's polarization identities and torsion-free diagonal recovery of symmetric multilinear maps via `TauCeti.fwdDiffList`.
- `Hypermatrix.toMultilinearMap`, `Hypermatrix.toMultilinearMap_def`, `Hypermatrix.toMultilinearMap_apply`, `Hypermatrix.toMultilinearMap_diag`, `Hypermatrix.IsSymmetric.toMultilinearMap`, `Hypermatrix.toMultilinearMap_zero`, `Hypermatrix.toMultilinearMap_add`, `Hypermatrix.toMultilinearMap_neg`, `Hypermatrix.toMultilinearMap_sub`, `Hypermatrix.toMultilinearMap_smul`, `Hypermatrix.toMultilinearMap_eq_of_eval_eq`: multilinear form associated to a hypermatrix and diagonal uniqueness.
- `Hypermatrix.restrictSubmodule`, `Hypermatrix.restrictSubmodule_def`, `Hypermatrix.restrictSubmodule_apply`, `Hypermatrix.restrictSubmodule_diag`, `Hypermatrix.IsSymmetric.restrictSubmodule`, `Hypermatrix.restrictSubmodule_eq_of_eval_eq`, `Hypermatrix.toMultilinearMap_eq_on_submodule_of_eval_eq`: restriction of hypermatrix multilinear forms to submodules and subspace diagonal uniqueness.
- `Hypermatrix.congruenceTransform`, `Hypermatrix.congruenceTransform_def`, `Hypermatrix.congruenceTransform_apply`, `Hypermatrix.IsSymmetric.congruenceTransform`, `Hypermatrix.congruenceTransform_toMultilinearMap`, `Hypermatrix.congruenceTransform_eval`, `Hypermatrix.congruenceTransform_one`, `Hypermatrix.congruenceTransform_mul`, `Hypermatrix.congruenceTransform_zero`, `Hypermatrix.congruenceTransform_add`, `Hypermatrix.congruenceTransform_neg`, `Hypermatrix.congruenceTransform_sub`, `Hypermatrix.congruenceTransform_smul`: mode-`k` matrix congruence transformation of hypermatrices and its covariance laws.
- `MultilinearMap.thomas_polarization_mkPiAlgebra_fin_three`, `MultilinearMap.thomas_polarization_allOnesTensor_fin_three_real`, `MultilinearMap.exists_not_isSymmetric_diag_eq_ne`, `Hypermatrix.exists_not_isSymmetric_eval_eq_toMultilinearMap_ne`, `Hypermatrix.congruenceTransform_allOnesTensor_fin_two`: positive and sharpness witnesses.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Thomas 2014](https://doi.org/10.1016/j.indag.2013.11.003), *A polarization identity for multilinear maps*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*


### Multilinear Spectral Contraction Bounds, Tensor Mahalanobis Metrics, and Graph Laplacians

`PaperLib.LinearAlgebra.Multilinear.MultilinearMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Multilinear/MultilinearMetric.lean) · 100 public theorems · 8 definitions · 1,471 lines

This module develops multilinear Frobenius-spectral contraction bounds for heterogeneous rectangular matrix families, tensor Mahalanobis transforms and distances with Euclidean recovery and Lipschitz perturbation stability, symmetric real graph Laplacian quadratic/trace forms, Kronecker-lifted Laplacian positivity, and smooth matrix congruence actions inside `namespace PaperLib.Matrix`.

**Main declarations**

- `PaperLib.Matrix.IsOrthonormalCols.maxSingularValue_le_one`, `PaperLib.Matrix.maxSingularValue_submatrix_equiv`, `PaperLib.Matrix.sq_frobeniusNorm_multilinearContract_le`, `PaperLib.Matrix.frobeniusNorm_multilinearContract_le`, `PaperLib.Matrix.frobeniusNorm_multilinearContract_le_l2OpNorm`, `PaperLib.Matrix.frobeniusNorm_modeEndo_le`, `PaperLib.Matrix.frobeniusNorm_modeProd_le`, `PaperLib.Matrix.frobeniusNorm_seqModeProd_le`, `PaperLib.Matrix.multilinearContract_injective`.
- `PaperLib.Matrix.tensorMahalanobisDist`, `PaperLib.Matrix.tensorMahalanobisSq`, `PaperLib.Matrix.tensorMahalanobisDist_of_isOrthonormalCols`, `PaperLib.Matrix.tensorMahalanobisDist_of_mem_orthogonalGroup`, `PaperLib.Matrix.tensorMahalanobisDist_eq_zero_iff_of_injective`, `PaperLib.Matrix.tensorMahalanobisDist_eq_zero_iff_of_isUnit_det`, `PaperLib.Matrix.abs_tensorMahalanobisSq_sub_le`, `PaperLib.Matrix.lipschitzWith_tensorMahalanobisDist`, `PaperLib.Matrix.lipschitzOnWith_tensorMahalanobisSq_closedBall`, `PaperLib.Matrix.lipschitzOnWith_tensorMahalanobisSq_of_bounded`, `PaperLib.Matrix.locallyLipschitz_tensorMahalanobisSq`.
- `PaperLib.Matrix.weightedGraphLaplacian`, `PaperLib.Matrix.trace_transpose_mul_weightedGraphLaplacian_mul`, `PaperLib.Matrix.posSemidef_weightedGraphLaplacian_of_nonneg`, `PaperLib.Matrix.trace_modeKronOp`, `PaperLib.Matrix.posSemidef_modeKronOp_weightedGraphLaplacian`, `PaperLib.Matrix.trace_transpose_mul_modeKronOp_weightedGraphLaplacian_nonneg`, `PaperLib.Matrix.trace_transpose_modeKronOp_mul_modeKronOp_weightedGraphLaplacian`, `PaperLib.Matrix.congrAction`, `PaperLib.Matrix.PosSemidef.congrAction`, `PaperLib.Matrix.PosSemidef.trace_congrAction_nonneg`, `PaperLib.Matrix.contDiff_trace_congrAction`, `PaperLib.Matrix.contDiff_sq_frobeniusNorm_multilinearContract`.
- `PaperLib.Matrix.orthogonal_vs_diag_tensorMahalanobisDist_fin_two`, `PaperLib.Matrix.abs_tensorMahalanobisSq_sub_eq_fin_two`, `PaperLib.Matrix.trace_transpose_mul_weightedGraphLaplacian_mul_fin_two`, `PaperLib.Matrix.exists_not_posSemidef_weightedGraphLaplacian_fin_two`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Kolda & Bader 2009](https://doi.org/10.1137/07070111x), *Tensor Decompositions and Applications*; [De Lathauwer, De Moor & Vandewalle 2000](https://doi.org/10.1137/s0895479896305696), *A Multilinear Singular Value Decomposition*


### Partition Rank and Approximate Symmetry for Multilinear Forms

`PaperLib.LinearAlgebra.Multilinear.PartitionRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Multilinear/PartitionRank.lean) · 89 public theorems · 6 definitions · 1,080 lines

Flags: 1 formalization caveat

This module develops Naslund's **partition rank** and **approximate symmetry** for multilinear forms `α : MultilinearMap R (fun _ : ι ↦ V) R`, together with the `k = 2` bilinear rank bridge, explicit `Fin 4` unpacking, and sharp `ZMod 2` witnesses.

**Main declarations**

- `MultilinearMap.bipartiteProd`, `_def`, `_apply`: bipartition product along `S : Finset ι`.
- `MultilinearMap.IsPartitionRankOne`, `MultilinearMap.HasPartitionRankLe`, `MultilinearMap.partitionRank`, `MultilinearMap.HasPartitionRankLe.finrank_bound`, `MultilinearMap.exists_hasPartitionRankLe`: partition rank `1`, bounded rank, `partitionRank`, and finite-dimensional upper bounds.
- `MultilinearMap.IsApproxSymmetric`, `MultilinearMap.isApproxSymmetric_zero_iff_isSymmetric`, `MultilinearMap.isApproxSymmetric_iff_partitionRank_le`, `MultilinearMap.isApproxSymmetric_of_closure_eq_top`: approximate symmetry and generator reduction (`Subgroup.closure S = ⊤`).
- `MultilinearMap.partitionRank_fin_two_eq_finrank_range`: bilinear rank bridge for `k = 2`.
- `MultilinearMap.exists_decomp_fin_four_of_hasPartitionRankLe`: `7`-bucket `Fin 4` unpacking.
- `MultilinearMap.dotProductFinTwo`, `MultilinearMap.partitionRank_dotProductFinTwo_zmod_two`, `MultilinearMap.isApproxSymmetric_asymBilinearFinTwo_zmod_two`, `MultilinearMap.exists_not_hasPartitionRankLe_fin_one`: `Fin 2 → ZMod 2` and `Fin 1` witnesses.

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Naslund 2020](https://doi.org/10.1016/j.jcta.2019.105190), *The partition rank of a tensor and k-right corners in F_q^n*; [Milićević 2019](https://doi.org/10.1007/s00039-019-00505-4), *Polynomial bound for partition rank in terms of analytic rank*


### Third-Order Tensors, Piezoelectric and Kleinman Symmetries, and Congruence

`PaperLib.LinearAlgebra.Multilinear.PiezoelectricTensor.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Multilinear/PiezoelectricTensor/Basic.lean) · 115 public theorems · 11 definitions · 898 lines

Algebraic API for third-order tensors `PaperLib.ThirdOrderTensor I R := I → I → I → R` over commutative semirings, rings, strict ordered rings, and fields: multilinear evaluation and its bundled `MultilinearMap`, quadratic right and bilinear left contractions, rank-1 outer products, Frobenius inner product and squared norm, piezoelectric and Kleinman symmetry predicates (`S₃` permutation invariance, field rank-1 characterization, evaluation symmetries, and polarization), matrix congruence `congrMat`, and explicit `Fin 3` separation witnesses.

**Main declarations**

- `PaperLib.ThirdOrderTensor`: `abbrev` for `I → I → I → R`.
- `PaperLib.ThirdOrderTensor.eval`, `PaperLib.ThirdOrderTensor.toMultilinearMap`: trilinear evaluation and bundled `MultilinearMap R (fun _ : Fin 3 ↦ I → R) R`.
- `PaperLib.ThirdOrderTensor.contractRight`, `PaperLib.ThirdOrderTensor.contractLeft`: right/left contractions.
- `PaperLib.ThirdOrderTensor.rankOneOuter`: rank-1 outer product `u ⊗ v ⊗ w`.
- `PaperLib.ThirdOrderTensor.frobInner`, `PaperLib.ThirdOrderTensor.frobNormSq`: Frobenius inner product and squared norm, residual expansion, and nonnegativity/definiteness over strict ordered rings.
- `PaperLib.ThirdOrderTensor.IsPiezoelectric`, `PaperLib.ThirdOrderTensor.IsKleinmanSymmetric`: symmetry predicates, `isKleinmanSymmetric_iff_perm`, linear closure, `isPiezoelectric_rankOneOuter_iff`, evaluation symmetries, and `IsPiezoelectric.eq_zero_of_forall_eval_eq_zero`.
- `PaperLib.ThirdOrderTensor.congrMat`: multilinear congruence `(Q, Q, Q) · T`, functoriality, contraction intertwining, symmetry preservation, and orthogonal invariance of `frobInner`/`frobNormSq`.
- `PaperLib.ThirdOrderTensor.exists_isKleinmanSymmetric_ne_zero`, `PaperLib.ThirdOrderTensor.exists_isPiezoelectric_not_isKleinmanSymmetric`, `PaperLib.ThirdOrderTensor.exists_not_isPiezoelectric`: nontrivial separation witnesses on `Fin 3`.

**Literature-linked results**

- *theorem, close match* — Preservation of piezoelectric and Kleinman symmetries and Frobenius inner product / norm under orthogonal congruence. (4 declarations; Qi & Luo 2017; Zou, Tang & Pan 2013)

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*; [Zou, Tang & Pan 2013](https://doi.org/10.1098/rspa.2012.0755), *Symmetry types of the piezoelectric tensor and their identification*; [Che, Chen & Wang 2018](https://doi.org/10.1016/j.aml.2018.09.014), *C-eigenvalue inclusion theorems for piezoelectric-type tensors*


### C-Eigenvalues, Variational Characterization, and Best Rank-One Approximation

`PaperLib.LinearAlgebra.Multilinear.PiezoelectricTensor.CEigenvalue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Multilinear/PiezoelectricTensor/CEigenvalue.lean) · 83 public theorems · 5 definitions · 917 lines

Flags: 1 formalization caveat

Coupled eigenvalue (C-eigenvalue) theory for real third-order tensors `PaperLib.ThirdOrderTensor I ℝ`: Frobenius norm and Cauchy–Schwarz bounds, C-eigenpairs and sign-orbit symmetries, scaling and single-sphere reduction of `maxCEigenvalue`, definiteness on piezoelectric tensors, the calculus-free Chen–Jákli–Qi existence and variational characterization theorem, best rank-one piezoelectric-type Frobenius approximation, orthogonal invariance under `congrMat`, and explicit non-vacuity and sharpness witnesses.

**Main declarations**

- `PaperLib.ThirdOrderTensor.frobNorm`, `PaperLib.ThirdOrderTensor.sq_frobInner_le_frobNormSq_mul`, `PaperLib.ThirdOrderTensor.abs_frobInner_le_frobNorm_mul`, `PaperLib.ThirdOrderTensor.abs_eval_le_frobNorm_mul`, `PaperLib.ThirdOrderTensor.frobNorm_congrMat`: Frobenius norm and Cauchy–Schwarz API.
- `PaperLib.ThirdOrderTensor.IsCEigenpair`, `PaperLib.ThirdOrderTensor.IsCEigenvalue`, `PaperLib.ThirdOrderTensor.cRayleighSet`, `PaperLib.ThirdOrderTensor.maxCEigenvalue`, `PaperLib.ThirdOrderTensor.IsCEigenpair.eq_eval`, `PaperLib.ThirdOrderTensor.IsCEigenpair.neg_right`, `PaperLib.ThirdOrderTensor.IsCEigenpair.neg_left`, `PaperLib.ThirdOrderTensor.IsCEigenpair.neg_both`, `PaperLib.ThirdOrderTensor.IsCEigenvalue.neg`, `PaperLib.ThirdOrderTensor.IsCEigenpair.smul`, `PaperLib.ThirdOrderTensor.maxCEigenvalue_smul`, `PaperLib.ThirdOrderTensor.isGreatest_image_sqrt_dotProduct_contractRight`, `PaperLib.ThirdOrderTensor.maxCEigenvalue_eq_of_forall_eval_le_of_exists`, `PaperLib.ThirdOrderTensor.maxCEigenvalue_eq_of_forall_sqrt_le_of_exists`, `PaperLib.ThirdOrderTensor.IsPiezoelectric.maxCEigenvalue_eq_zero_iff`, `PaperLib.ThirdOrderTensor.IsPiezoelectric.maxCEigenvalue_pos_iff`.
- `PaperLib.ThirdOrderTensor.IsPiezoelectric.isCEigenpair_of_eval_eq_maxCEigenvalue`, `PaperLib.ThirdOrderTensor.IsPiezoelectric.isCEigenpair_maxCEigenvalue_iff`, `PaperLib.ThirdOrderTensor.IsPiezoelectric.exists_isCEigenpair_maxCEigenvalue`, `PaperLib.ThirdOrderTensor.IsPiezoelectric.isGreatest_cEigenvalues`, `PaperLib.ThirdOrderTensor.IsPiezoelectric.isLeast_cEigenvalues`, `PaperLib.ThirdOrderTensor.IsPiezoelectric.isGreatest_abs_cEigenvalues`.
- `PaperLib.ThirdOrderTensor.frobNormSq_sub_smul_rankOneOuter_unit`, `PaperLib.ThirdOrderTensor.frobNormSq_sub_rankOneOuter_ge`, `PaperLib.ThirdOrderTensor.frobNormSq_sub_rankOneOuter_eq_iff`, `PaperLib.ThirdOrderTensor.isLeast_frobNormSq_sub_rankOneOuter`, `PaperLib.ThirdOrderTensor.isLeast_frobNormSq_sub_unnormalized_rankOneOuter`, `PaperLib.ThirdOrderTensor.isLeast_frobNorm_sub_unnormalized_rankOneOuter`, `PaperLib.ThirdOrderTensor.IsPiezoelectric.isCEigenpair_of_best_rankOne_approx`, `PaperLib.ThirdOrderTensor.IsPiezoelectric.exists_maximal_cEigenpair_eq_best_rankOne_approx`.
- `PaperLib.ThirdOrderTensor.isCEigenpair_congrMat_iff`, `PaperLib.ThirdOrderTensor.isCEigenvalue_congrMat_iff`, `PaperLib.ThirdOrderTensor.cRayleighSet_congrMat`, `PaperLib.ThirdOrderTensor.maxCEigenvalue_congrMat`, `PaperLib.ThirdOrderTensor.sInf_frobNorm_sub_rankOneOuter_congrMat`.
- `PaperLib.ThirdOrderTensor.isCEigenpair_smul_rankOneOuter`, `PaperLib.ThirdOrderTensor.maxCEigenvalue_smul_rankOneOuter`, `PaperLib.ThirdOrderTensor.maxCEigenvalue_rankOneOuter`, `PaperLib.ThirdOrderTensor.exists_strictly_pos_rankOne_error_fin_three`.

**Literature-linked results**

- *theorem, exact match* — Equivalence between the largest C-eigenvalue and best symmetric rank-1 approximation λ x ⊗ y ⊗ y of a piezoelectric tensor, plus orthogonal invariance. (4 declarations; Qi & Luo 2017; Che, Chen & Wang 2018)

**Sources**: [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*; [Che, Chen & Wang 2018](https://doi.org/10.1016/j.aml.2018.09.014), *C-eigenvalue inclusion theorems for piezoelectric-type tensors*; [Qi 2005](https://doi.org/10.1016/j.jsc.2005.05.007), *Eigenvalues of a real supersymmetric tensor*


### Euclidean Unit-Sphere Extremization, Planar Harmonics, and Two-by-Two Eigenvalues

`PaperLib.LinearAlgebra.Multilinear.PiezoelectricTensor.SphereMax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Multilinear/PiezoelectricTensor/SphereMax.lean) · 49 public theorems · 1 definitions · 616 lines

Foundational real Euclidean unit-sphere extremization over `I → ℝ` with the standard dot product `x ⬝ᵥ y`, planar `n`-th harmonic maxima on the unit circle, and closed-form extremal eigenvalues for real symmetric `2 × 2` matrices. Reuses `Matrix.dotProduct_self_nonneg` from `TauCeti.LinearAlgebra.Matrix.DotProduct` and `Matrix.IsSymm.maxEigenvalue` / `Matrix.IsSymm.minEigenvalue` from `PaperLib.NumericalAnalysis.FiniteElement.StiffnessMatrix.Basic`.

**Main declarations**

- `PaperLib.Matrix.unitDotSphere`: Euclidean unit sphere `{x : I → ℝ | x ⬝ᵥ x = 1}`, coordinate forms on `Fin 2` and `Fin 3`, bridge to `Metric.sphere (0 : EuclideanSpace ℝ I) 1`, compactness, closedness, nonemptiness, antipodal/orthogonal invariance, and Cauchy–Schwarz dot-product inequalities (`PaperLib.Matrix.sq_dotProduct_le_dotProduct_mul`, `PaperLib.Matrix.abs_dotProduct_le_sqrt_mul_sqrt`, `PaperLib.Matrix.dotProduct_le_sqrt_of_mem_unitDotSphere`).
- `PaperLib.Matrix.isGreatest_image_dotProduct_unitDotSphere`, `PaperLib.Matrix.isGreatest_image_abs_dotProduct_unitDotSphere`, `PaperLib.Matrix.isLeast_image_dotProduct_unitDotSphere` (with `sSup`/`sInf` forms): linear extrema on `PaperLib.Matrix.unitDotSphere I`.
- `PaperLib.Matrix.IsSymm.isGreatest_image_dotProduct_mulVec_unitDotSphere`, `PaperLib.Matrix.IsSymm.isLeast_image_dotProduct_mulVec_unitDotSphere` (with `sSup`/`sInf` forms): Rayleigh-quotient extrema of real symmetric matrices on `PaperLib.Matrix.unitDotSphere I`.
- `PaperLib.Matrix.isGreatest_range_cos_sin_mul`, `PaperLib.Matrix.isLeast_range_cos_sin_mul`, `PaperLib.Matrix.isGreatest_range_abs_cos_sin_mul`: `n`-th harmonic extrema on `ℝ`, with algebraic degree-2 and degree-3 planar harmonic corollaries on `{a : Fin 2 → ℝ | a 0 ^ 2 + a 1 ^ 2 = 1}`.
- `PaperLib.Matrix.IsSymm.maxEigenvalue_fin_two`, `PaperLib.Matrix.IsSymm.minEigenvalue_fin_two`, `PaperLib.Matrix.IsSymm.isGreatest_dotProduct_mulVec_circle_fin_two`, `PaperLib.Matrix.IsSymm.isLeast_dotProduct_mulVec_circle_fin_two` (with `sSup`/`sInf` forms): closed-form `2 × 2` symmetric extremal eigenvalues and unit-circle quadratic-form extrema.
- `PaperLib.Matrix.exists_mem_unitDotSphere_fin_two`, `PaperLib.Matrix.exists_notMem_unitDotSphere_fin_two`: nontrivial witnesses on `Fin 2`.

**Literature-linked results**

- *theorem, close match* — Planar trigonometric harmonic maxima on the unit circle and closed-form extremal Rayleigh-quotient eigenvalues for symmetric 2 × 2 real matrices. (5 declarations; Horn & Johnson 2013)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Qi & Luo 2017](https://doi.org/10.1137/1.9781611974751), *Tensor Analysis: Spectral Theory and Special Tensors*


### Slot Radicals, Slotwise Nondegeneracy, and Conormal Quotient Descent for Multilinear Maps

`PaperLib.LinearAlgebra.Multilinear.Radical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Multilinear/Radical.lean) · 69 public theorems · 9 definitions · 898 lines

Given a semiring `R`, an index type `ι`, a family of left `R`-modules `M : ι → Type*`, and a left `R`-module `N`, each coordinate `i : ι` of an `R`-multilinear map `f : (Π i, M i) →ₘₗ[R] N` possesses an independent **slot radical** submodule `f.slotRadical i : Submodule R (M i)` consisting of all vectors in `M i` that annihilate `f` regardless of the remaining arguments. Unlike alternating maps on a constant module, distinct slots of a general multilinear map can have distinct radicals even when all domain factors coincide.

**Main declarations**

- `MultilinearMap.slotRadical`, `MultilinearMap.slotRadical_eq_iInf_ker`, `MultilinearMap.slotRadical_compLinearMap_of_surjective`, `MultilinearMap.slotRadical_eq_ker_curryMid`, `MultilinearMap.slotRadical_zero_eq_ker_toBilinMap`, `MultilinearMap.slotRadical_one_eq_ker_flip_toBilinMap`, `MultilinearMap.map_add_mem_slotRadical`: slot radical submodule, specialization-kernel and currying characterizations, functoriality, and finite-index translation invariance.
- `AlternatingMap.slotRadical_toMultilinearMap_eq_slotRadical`: invariance of multilinear slot radicals across slots for alternating maps.
- `MultilinearMap.IsSlotNondegenerate`, `MultilinearMap.IsNondegenerate`, `MultilinearMap.isNondegenerate_def`, `MultilinearMap.isNondegenerate_iff`, `MultilinearMap.isNondegenerate_iff_forall_isSlotNondegenerate`, `MultilinearMap.IsNondegenerate.slotRadical_eq_bot`, `MultilinearMap.IsNondegenerate.isSlotNondegenerate`, `MultilinearMap.IsNondegenerate.eq_zero_of_mem_slotRadical`, `MultilinearMap.isNondegenerate_of_isEmpty`, `MultilinearMap.isSlotNondegenerate_compMultilinearMap_of_injective`, `MultilinearMap.isNondegenerate_compMultilinearMap_of_injective`, `MultilinearMap.isSlotNondegenerate_neg`, `MultilinearMap.isNondegenerate_neg`, `MultilinearMap.isSlotNondegenerate_zero_iff_separatingLeft`, `MultilinearMap.isSlotNondegenerate_one_iff_separatingRight`, `MultilinearMap.isNondegenerate_fin_two_iff_toBilinMap_nondegenerate`, `MultilinearMap.isSlotNondegenerate_iff_curryMid_injective`, `MultilinearMap.exists_slotRadical_zero_ne_slotRadical_one`, `MultilinearMap.exists_isNondegenerate_fin_two`, `MultilinearMap.exists_not_isNondegenerate_ne_zero`: single-slot and slotwise nondegeneracy predicates, Mathlib bilinear nondegeneracy bridges, currying injectivity criteria, and `ℤ × ℤ` witnesses.
- `MultilinearMap.conormalSubmodule`, `MultilinearMap.jointSlotRadical`, `MultilinearMap.galoisConnection_conormalSubmodule`: family conormal submodules, joint slot radicals, and their antitone Galois connection.
- `MultilinearMap.liftQ_hyp_of_le_slotRadical`, `MultilinearMap.conormalSubmoduleEquiv`, `MultilinearMap.comap_mkQ_slotRadical_liftQ`, `MultilinearMap.slotRadical_liftQ`, `MultilinearMap.isSlotNondegenerate_liftQ_iff`, `MultilinearMap.isNondegenerate_liftQ_iff`, `MultilinearMap.isNondegenerate_liftQ_slotRadical`: universal quotient equivalence and radical reduction on quotient modules.

**Sources**: Bourbaki 2007, *Algèbre. Chapitre IX*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Slice Rank of Higher-Order Tensors and Tao's Diagonal Lemma

`PaperLib.LinearAlgebra.Multilinear.SliceRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Multilinear/SliceRank.lean) · 76 public theorems · 5 definitions · 1,142 lines

This module develops the general theory of slice rank for heterogeneous order-`d` tensors `T : (∀ j : Fin d, A j) → R` over commutative semirings, rings, and fields, together with Tao's diagonal tensor slice-rank lower bound for all orders `2 ≤ d` and the exact slice rank of the co-diagonal binary tensor on `Fin d → Fin 2`.

**Main declarations**

- `PaperLib.PiTensor.IsModeSlice`, `PaperLib.PiTensor.isModeSlice_def`, `PaperLib.PiTensor.isModeSlice_iff`, `PaperLib.PiTensor.IsSlice`, `PaperLib.PiTensor.isSlice_def`, `PaperLib.PiTensor.isSlice_iff`, `PaperLib.PiTensor.HasSliceRankLe`, `PaperLib.PiTensor.hasSliceRankLe_def`, `PaperLib.PiTensor.hasSliceRankLe_iff`, `PaperLib.PiTensor.sliceRank`, `PaperLib.PiTensor.sliceRank_def`: mode slices, slices, slice-rank bounds, and slice rank.
- `PaperLib.PiTensor.HasSliceRankLe.zero`, `PaperLib.PiTensor.hasSliceRankLe_zero_iff`, `PaperLib.PiTensor.HasSliceRankLe.mono`, `PaperLib.PiTensor.HasSliceRankLe.add`, `PaperLib.PiTensor.HasSliceRankLe.sum`, `PaperLib.PiTensor.HasSliceRankLe.smul`, `PaperLib.PiTensor.IsSlice.hasSliceRankLe_one`, `PaperLib.PiTensor.hasSliceRankLe_one_iff`, `PaperLib.PiTensor.hasSliceRankLe_iff_exists_mode_sum`: algebraic laws and mode-grouped slice decompositions.
- `PaperLib.PiTensor.IsModeSlice.comp`, `PaperLib.PiTensor.IsSlice.comp`, `PaperLib.PiTensor.HasSliceRankLe.comp`, `PaperLib.PiTensor.hasSliceRankLe_comp_equiv_iff`, `PaperLib.PiTensor.sliceRank_comp_equiv`, `PaperLib.PiTensor.HasSliceRankLe.reindex`, `PaperLib.PiTensor.sliceRank_reindex`: coordinate pullbacks, bijections, and mode permutations.
- `PaperLib.PiTensor.hasSliceRankLe_card`, `PaperLib.PiTensor.exists_hasSliceRankLe_of_pos`, `PaperLib.PiTensor.hasSliceRankLe_sliceRank`, `PaperLib.PiTensor.hasSliceRankLe_sliceRank_of_pos`, `PaperLib.PiTensor.sliceRank_le_iff`, `PaperLib.PiTensor.sliceRank_le_iff_of_pos`, `PaperLib.PiTensor.sliceRank_zero`, `PaperLib.PiTensor.sliceRank_eq_zero_iff`, `PaperLib.PiTensor.sliceRank_eq_one_iff`, `PaperLib.PiTensor.sliceRank_eq_one_iff_of_pos`, `PaperLib.PiTensor.sliceRank_le_card`, `PaperLib.PiTensor.sliceRank_add_le`, `PaperLib.PiTensor.sliceRank_comp_le`, `PaperLib.PiTensor.sliceRank_comp_le_of_pos`: finite-domain slice bounds and `sliceRank` API.
- `PaperLib.PiTensor.exists_mem_ncard_support_ge_finrank`, `PaperLib.PiTensor.HasSliceRankLe.card_le_of_isDiagonal`, `PaperLib.PiTensor.sliceRank_eq_card_of_isDiagonal`, `PaperLib.PiTensor.HasSliceRankLe.finset_card_le_of_isDiagonalOn`, `PaperLib.PiTensor.finset_card_le_sliceRank_of_isDiagonalOn`: maximum-support subspace vector, Tao's diagonal tensor slice-rank theorem, and subtensor lower bound.
- `PaperLib.PiTensor.coDiagonalTensor`, `PaperLib.PiTensor.not_isSlice_coDiagonalTensor`, `PaperLib.PiTensor.sliceRank_coDiagonalTensor`, `PaperLib.PiTensor.sliceRank_const_one_finOne_finTwo_rat`, `PaperLib.PiTensor.exists_finOne_isDiagonal_sliceRank_lt_card`, `PaperLib.PiTensor.not_exists_hasSliceRankLe_const_one_finZero_rat`: co-diagonal binary tensor and order-threshold sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Evaluates the exact slice rank of the binary co-diagonal tensor via Tao's diagonal tensor slice-rank bound. (2 declarations; Naslund & Sawin 2017)

**Sources**: [Naslund & Sawin 2017](https://doi.org/10.1017/fms.2017.12), *Upper bounds for sunflower-free sets*; [Landsberg 2012](https://doi.org/10.1090/gsm/128), *Tensors: Geometry and Applications*


