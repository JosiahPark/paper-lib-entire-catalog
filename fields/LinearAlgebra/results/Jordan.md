# Jordan

Area `PaperLib.LinearAlgebra.Jordan` of DeepMind's PaperLib: 12 modules, 706 public theorems, 98 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FrobeniusRationalWeyr/FrobeniusRationalForm` | 50 | Frobenius Companion Matrices, Invariant Factors, and Rational Canonical Form |
| `FrobeniusRationalWeyr/WeyrCommutantDuality` | 20 | Field-Extension Invariance, Cyclic Commutants, and Weyr–Ferrers Duality |
| `JordanChevalley/Defs` | 111 | Additive Jordan–Chevalley Decompositions and Spectral Projectors |
| `JordanChevalley/Functoriality` | 101 | Functoriality, Exact Constructions, Commuting Families, and Scalar Extension |
| `JordanChevalley/Invariants` | 92 | Spectral Invariants and the Additive–Multiplicative Jordan–Chevalley Bridge |
| `JordanChevalley/LocallyFinite/Basic` | 61 | Locally Finite Additive Jordan–Chevalley Decomposition: Existence, Uniqueness, and Functoriality |
| `JordanChevalley/LocallyFinite/Spectral` | 28 | Algebraic Compatibility and Spectral Decomposition of Locally Finite Operators |
| `JordanChevalley/Semisimple/Basic` | 42 | Closure Properties, Contragredient Duality, and Split Commuting Operations |
| `JordanChevalley/Semisimple/ImperfectField` | 21 | Sharp Positive-Characteristic Counterexamples over Imperfect Fields |
| `RealJordan/Blocks` | 89 | Real Jordan Blocks, Block-Diagonal Matrices, Inverses, and Adapted Norms |
| `RealJordan/NormalForm` | 40 | Real Jordan Normal Form and Invariant Spectral Block Projections |
| `WeyrPartition/JordanWeyrCommutant` | 51 | Weyr Characteristics, Conjugate Jordan Partitions, and Commutant Dimensions |

### Frobenius Companion Matrices, Invariant Factors, and Rational Canonical Form

`PaperLib.LinearAlgebra.Jordan.FrobeniusRationalWeyr.FrobeniusRationalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Jordan/FrobeniusRationalWeyr/FrobeniusRationalForm.lean) · 50 public theorems · 15 definitions · 1,383 lines

Field-independent Frobenius rational canonical form over arbitrary fields `K`, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Companion matrices**: `companionMatrix`, cyclic vector `Pi.single 0 1`, characteristic and minimal polynomial equality `companionMatrix_charpoly_eq_minpoly`, and `K[X]`-module model `companionMatrixAEvalQuotientEquiv`.
2. **Invariant factors and rational canonical form**: `IsInvariantFactorChain`, `frobeniusCompanionMatrix`, `exists_isSimilar_frobeniusCompanionMatrix`, uniqueness via `matrixInvariantFactors`, similarity classification `frobeniusRationalCanonical_similarity_iff`, and generalized eigenspace kernel dimensions `finrank_ker_sub_pow_eq_sum_min_rootMultiplicity`.

**Public declarations** (extracted from source; the module docstring lists none)

`companionMatrix`, `companionMatrix_def`, `companionMatrix_apply`, `companionMatrix_castSucc_apply`, `companionMatrix_last_apply`, `companionMatrix_map`, `companionMatrix_pow_mulVec_single_zero`, `aeval_companionMatrix_mulVec_single_zero_of_degree_lt`, `aeval_companionMatrix_self_mulVec_single_zero`, `isCyclicVector_toLin'_companionMatrix`, `companionMatrix_isCyclicEnd`, `companionMatrix_minpoly_of_eq`, `companionMatrix_minpoly`, `companionMatrix_charpoly_of_eq`, `companionMatrix_charpoly`, `companionMatrix_charpoly_eq_minpoly_of_eq`, `companionMatrix_charpoly_eq_minpoly`, `companionMatrix_zero_charpoly_eq_minpoly`, `aeval_companionMatrix_eq_zero_iff_dvd`, `companionMatrixAEvalQuotientEquivOfEq`, `companionMatrixAEvalQuotientEquiv`, `IsInvariantFactorChain`, `isInvariantFactorChain_def`, `isInvariantFactorChain_iff`, `isInvariantFactorChain_nil`, `isInvariantFactorChain_singleton_iff`, `isInvariantFactorChain_cons_cons_iff`, `IsInvariantFactorChain.monic`, `IsInvariantFactorChain.one_le_natDegree`, `IsInvariantFactorChain.pairwise_dvd`, `IsInvariantFactorChain.dvd_of_le`, `IsInvariantFactorChain.dvd_getLast`, `IsInvariantFactorChain.prod_monic`, `IsInvariantFactorChain.sum_natDegree_eq_natDegree_prod`, `sum_fin_natDegree_eq_sum_map`, `frobeniusCompanionMatrix`, `frobeniusCompanionMatrix_def`, `frobeniusCompanionMatrix_charpoly`, `frobeniusCompanionMatrix_minpoly`, `frobeniusCompanionMatrix_getLastD_eq_minpoly` …

**Sources**: [Roman 2007](https://doi.org/10.1007/978-0-387-72831-5), *Advanced Linear Algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Field-Extension Invariance, Cyclic Commutants, and Weyr–Ferrers Duality

`PaperLib.LinearAlgebra.Jordan.FrobeniusRationalWeyr.WeyrCommutantDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Jordan/FrobeniusRationalWeyr/WeyrCommutantDuality.lean) · 20 public theorems · 8 definitions · 914 lines

Extends `FrobeniusRationalForm` with field-extension invariance of similarity, Frobenius's commutant dimension formula and cyclic-commutant theorem, and Ferrers conjugation duality between Jordan-Segre and Weyr characteristics (under standard Lean axioms):

1. **Field-extension invariance**: `matrixInvariantFactors_map` and `isSimilar_map_algebraMap_iff`.
2. **Cyclic-commutant theorem & dimension**: `finrank_centralizer_eq_sum_natDegree_gcd`, `finrank_centralizer_eq_sum_mul_natDegree`, and `matrix_centralizer_eq_adjoin_iff`.
3. **Weyr–Ferrers conjugation duality**: `weyrCharacteristic`, `jordanSegrePartition`, `weyrPartition`, `weyrCharacteristic_eq_weyrChar`, and `weyrCharacteristic_conjugatePartition_jordan`, plus rational separation witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`isInvariantFactorChain_map`, `matrixInvariantFactors_map`, `isSimilar_map_iff`, `isSimilar_map_algebraMap_iff`, `finrank_centralizer_eq_sum_natDegree_gcd`, `finrank_centralizer_eq_sum_mul_natDegree`, `matrix_centralizer_eq_adjoin_iff`, `endomorphism_centralizer_eq_adjoin_iff`, `weyrCharacteristic`, `weyrCharacteristic_def`, `weyrCharacteristic_zero`, `weyrCharacteristic_succ`, `weyrCharacteristic_isSimilar`, `jordanSegrePartition`, `jordanSegrePartition_parts`, `weyrPartition`, `weyrPartition_def`, `weyrCharacteristic_eq_weyrChar`, `weyrCharacteristic_conjugatePartition_jordan`, `weyrPartition_parts_sort_getD`, `witness_rational_rotation_cyclic`, `witness_nilpotent_three_noncyclic_vs_cyclic`, `witness_four_by_four_jordan_weyr_duality`

**Sources**: [O'Meara, Clark & Vinsonhaler 2011](https://openalex.org/W634790569), *Advanced Topics in Linear Algebra: Weaving Matrix Problems through the Weyr Form*; [Roman 2007](https://doi.org/10.1007/978-0-387-72831-5), *Advanced Linear Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Shapiro 1999](https://doi.org/10.1080/00029890.1999.12005141), *The Weyr Characteristic*


### Additive Jordan–Chevalley Decompositions and Spectral Projectors

`PaperLib.LinearAlgebra.Jordan.JordanChevalley.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Jordan/JordanChevalley/Defs.lean) · 111 public theorems · 8 definitions · 1,119 lines

This module develops the additive Jordan–Chevalley decomposition for linear endomorphisms and the polynomial spectral projectors of split endomorphisms in three stages:

1. Over any commutative ring `R` and `R`-module `M`, `PaperLib.Module.End.IsAdditiveJordanDecomposition` expresses `f = n + s` with `n` nilpotent, `s` semisimple, and `Commute n s`. We prove its projection helpers, closure under zero, identity, pure semisimple and pure nilpotent maps, negation, scalar shifts, linear equivalences, and field scalar multiples, generalized-eigenspace uniqueness, and explicit witnesses on `ℚ × ℚ`.
2. Over a perfect field `K` and finite-dimensional `K`-vector space `V`, we package Mathlib's existence and uniqueness theorems into `PaperLib.Module.End.jordanDecomposition`, `PaperLib.Module.End.nilpotentPart`, and `PaperLib.Module.End.semisimplePart`, proving polynomial subalgebra membership, uniqueness (`PaperLib.Module.End.eq_jordanDecomposition_iff`), double-centralizer invariance, idempotence, and `@[simp]` normal forms.
3. Over an arbitrary (not necessarily perfect) field `K` and finite-dimensional `K`-vector space `V`, any split endomorphism (`⨆ μ : K, f.maxGenEigenspace μ = ⊤`) admits a unique additive Jordan–Chevalley decomposition with polynomial parts and diagonalizable semisimple part, together with canonical polynomial spectral projectors `PaperLib.Module.End.spectralProj f hf μ ∈ K[f]` forming a complete family of mutually orthogonal idempotents onto `f.maxGenEigenspace μ` and reconstructing the semisimple part as `∑ μ, μ • spectralProj f hf μ`.

**Main declarations**

- `PaperLib.Module.End.IsAdditiveJordanDecomposition`: predicate that `(n, s)` is an additive Jordan–Chevalley decomposition of `f` (`IsNilpotent n ∧ s.IsSemisimple ∧ Commute n s ∧ f = n + s`).
- `PaperLib.Module.End.jordanBlockRat`, `PaperLib.Module.End.jordanNilpotentRat`, `PaperLib.Module.End.jordanSemisimpleRat`: explicit rank-two Jordan block witnesses on `ℚ × ℚ` exhibiting nontrivial positive and negative instances of `IsAdditiveJordanDecomposition`.
- `PaperLib.Module.End.jordanDecomposition`, `PaperLib.Module.End.nilpotentPart`, `PaperLib.Module.End.semisimplePart`: canonical additive Jordan–Chevalley pair and its nilpotent and semisimple components over a perfect field, characterized by `PaperLib.Module.End.eq_jordanDecomposition_iff`.
- `PaperLib.Module.End.exists_isAdditiveJordanDecomposition_of_iSup_maxGenEigenspace_eq_top`, `PaperLib.Module.End.isAdditiveJordanDecomposition_unique_of_iSup_maxGenEigenspace_eq_top`: existence and uniqueness of the additive Jordan–Chevalley decomposition for split endomorphisms without `[PerfectField K]`.
- `PaperLib.Module.End.spectralProj`: polynomial spectral projector onto `f.maxGenEigenspace μ` along `⨆ ν ≠ μ, f.maxGenEigenspace ν` for a split endomorphism `f`, with range, kernel, idempotence, orthogonality, resolution of the identity, and spectral reconstruction of the semisimple part.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Tauvel & Yu 2005](https://doi.org/10.1007/b139060), *Lie Algebras and Algebraic Groups*


### Functoriality, Exact Constructions, Commuting Families, and Scalar Extension

`PaperLib.LinearAlgebra.Jordan.JordanChevalley.Functoriality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Jordan/JordanChevalley/Functoriality.lean) · 101 public theorems · 6 definitions · 1,174 lines

Functoriality, exactness, tensor, commuting-family, scalar-extension, internal-Hom, and derivation properties of additive Jordan–Chevalley decompositions (`PaperLib.Module.End.IsAdditiveJordanDecomposition`, `PaperLib.Module.End.jordanDecomposition`, `PaperLib.Module.End.nilpotentPart`, `PaperLib.Module.End.semisimplePart`).

**Main declarations**

- `PaperLib.Module.End.comp_nilpotentPart_eq_of_comp_eq`, `PaperLib.Module.End.comp_semisimplePart_eq_of_comp_eq`, `PaperLib.Module.End.mem_invtSubmodule_iff_nilpotentPart_and_semisimplePart`, `PaperLib.Module.End.kroneckerSum`, `PaperLib.IsNilpotent.kroneckerSum`, `PaperLib.Module.End.nilpotentPart_tensorProduct`, `PaperLib.Module.End.semisimplePart_tensorProduct`, `PaperLib.Module.End.nilpotentPart_ad`, `PaperLib.Module.End.semisimplePart_ad`.
- `PaperLib.Module.End.semisimplePart_add_of_commute`, `PaperLib.Module.End.nilpotentPart_add_of_commute`, `PaperLib.Module.End.semisimplePart_mul_of_commute`, `PaperLib.Module.End.nilpotentPart_mul_of_commute`, `PaperLib.Module.End.semisimplePart_pow`, `PaperLib.Module.End.nilpotentPart_pow`, `PaperLib.Module.End.IsSemisimple.mapValue`, `PaperLib.Module.End.IsSemisimple.baseChange`, `PaperLib.Module.End.nilpotentPart_mapValue`, `PaperLib.Module.End.semisimplePart_mapValue`, `PaperLib.Module.End.nilpotentPart_baseChange`, `PaperLib.Module.End.semisimplePart_baseChange`.
- `PaperLib.Module.End.intertwiningCommutator`, `PaperLib.Module.End.ker_intertwiningCommutator_eq_inf`, `PaperLib.Module.End.nilpotentPart_map_bilinear_of_leibniz`, `PaperLib.Module.End.semisimplePart_map_bilinear_of_leibniz`, `PaperLib.Module.End.nilpotentPart_map_mul_of_leibniz`, `PaperLib.Module.End.semisimplePart_map_mul_of_leibniz`, `PaperLib.Derivation.nilpotentPart`, `PaperLib.Derivation.semisimplePart`, `PaperLib.LieDerivation.nilpotentPart`, `PaperLib.LieDerivation.semisimplePart`.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; Bourbaki 1998, *Lie Groups and Lie Algebras. Chapters 1–3*; [Tauvel & Yu 2005](https://doi.org/10.1007/b139060), *Lie Algebras and Algebraic Groups*


### Spectral Invariants and the Additive–Multiplicative Jordan–Chevalley Bridge

`PaperLib.LinearAlgebra.Jordan.JordanChevalley.Invariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Jordan/JordanChevalley/Invariants.lean) · 92 public theorems · 5 definitions · 956 lines

This module develops the spectral invariants of additive Jordan–Chevalley decompositions, the algebraic equivalence between additive and multiplicative Jordan–Chevalley decompositions, and contragredient and field-extension functoriality in `LinearMap.GeneralLinearGroup`:

1. Over any commutative ring `R`, if `IsNilpotent n`, `s.IsFinitelySemisimple`, and `Commute n s`, then `(n + s).maxGenEigenspace μ = s.eigenspace μ`, `(n + s).eigenspace μ = ker n ⊓ s.eigenspace μ`, and `(n + s).HasEigenvalue μ ↔ s.HasEigenvalue μ`.
2. Without `[PerfectField K]`: invertibility (`IsUnit`, `Function.Bijective`) over any semiring, trace and power traces (`LinearMap.trace`) over reduced commutative rings, and characteristic polynomial (`LinearMap.charpoly`) and determinant (`LinearMap.det`) over arbitrary fields on finite-dimensional vector spaces.
3. Over any commutative ring `R`, `PaperLib.LinearMap.GeneralLinearGroup.IsMulJordanDecomposition` (with nontrivial witnesses on `ℚ × ℚ`) and `PaperLib.LinearMap.GeneralLinearGroup.addMulJordanDecompositionEquiv` bridging additive and multiplicative decompositions; over perfect fields, `coe_semisimplePart`, `nilpotentPart_coe_eq`, `coe_unipotentPart_eq`, `coe_unipotentPart_mem_adjoin`, and group `1`, `⁻¹`, `^ n`, `^ m` laws.
4. Extending `TauCeti.LinearAlgebra.JordanChevalley.*`, transpose, contragredient, and direct field-extension `baseChange` formulas on `LinearMap.GeneralLinearGroup`.

**Main declarations**

- `PaperLib.Module.End.maxGenEigenspace_add_eq_eigenspace_of_isNilpotent_of_isFinitelySemisimple`, `PaperLib.Module.End.eigenspace_add_eq_ker_inf_eigenspace_of_isNilpotent_of_isFinitelySemisimple`, `PaperLib.Module.End.hasEigenvalue_add_iff_of_isNilpotent_of_isFinitelySemisimple`.
- `PaperLib.Module.End.isUnit_add_iff_of_isNilpotent_of_commute`, `PaperLib.Module.End.trace_add_of_isNilpotent`, `PaperLib.Module.End.trace_pow_add_of_isNilpotent_of_commute`, `PaperLib.Module.End.charpoly_add_of_isNilpotent_of_commute`, `PaperLib.Module.End.det_add_of_isNilpotent_of_commute`.
- `PaperLib.LinearMap.GeneralLinearGroup.IsMulJordanDecomposition`, `PaperLib.LinearMap.GeneralLinearGroup.addMulJordanDecompositionEquiv`, `PaperLib.LinearMap.GeneralLinearGroup.coe_semisimplePart`, `PaperLib.LinearMap.GeneralLinearGroup.nilpotentPart_coe_eq`, `PaperLib.LinearMap.GeneralLinearGroup.coe_unipotentPart_eq`, `PaperLib.LinearMap.GeneralLinearGroup.coe_unipotentPart_mem_adjoin`, `PaperLib.LinearMap.GeneralLinearGroup.jordanDecomposition_zpow`, `PaperLib.LinearMap.GeneralLinearGroup.jordanDecomposition_ofLinearEquiv_dualMap`, `PaperLib.LinearMap.GeneralLinearGroup.jordanDecomposition_ofLinearEquiv_symm_dualMap`, `PaperLib.LinearMap.GeneralLinearGroup.jordanDecomposition_ofLinearEquiv_baseChange`.

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; Bourbaki 1990, *Algebra. II. Chapters 4--7*


### Locally Finite Additive Jordan–Chevalley Decomposition: Existence, Uniqueness, and Functoriality

`PaperLib.LinearAlgebra.Jordan.JordanChevalley.LocallyFinite.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Jordan/JordanChevalley/LocallyFinite/Basic.lean) · 61 public theorems · 5 definitions · 1,131 lines

For a locally finite linear endomorphism $f \in \mathrm{End}_K(V)$ of an arbitrary (possibly infinite-dimensional) vector space $V$ over a perfect field $K$, restricting $f$ to its finite-dimensional Krylov orbit submodules $K_f(x)$ yields compatible finite-dimensional Jordan–Chevalley decompositions whose pointwise limits define canonical global endomorphisms $f_{\mathrm{nil}}$ (locally nilpotent) and $f_{\mathrm{ss}}$ (semisimple) satisfying $f = f_{\mathrm{nil}} + f_{\mathrm{ss}}$ and $f_{\mathrm{nil}} \circ f_{\mathrm{ss}} = f_{\mathrm{ss}} \circ f_{\mathrm{nil}}$.

**Main declarations**

- `PaperLib.Module.End.IsLocallyFiniteAdditiveJordanDecomposition`, `PaperLib.Module.End.isLocallyFiniteAdditiveJordanDecomposition_def`: predicate asserting `IsLocallyNilpotent n ∧ s.IsSemisimple ∧ Commute n s ∧ f = n + s`.
- `PaperLib.Module.End.IsSemisimple.of_isLocallyFinite_of_isFinitelySemisimple`, `PaperLib.Module.End.IsSemisimple.isLocallyFinite`, `PaperLib.Module.End.isSemisimple_iff_isLocallyFinite_and_isFinitelySemisimple`, `PaperLib.Module.End.IsSemisimple.add_of_commute_infinite`, `PaperLib.Module.End.IsSemisimple.sub_of_commute_infinite`, `PaperLib.Module.End.IsSemisimple.mul_of_commute_infinite`: equivalence between global semisimplicity and local finiteness plus finite semisimplicity over fields, and commuting closure without finite dimensionality over perfect fields.
- `PaperLib.LinearEquiv.isLocallyFiniteAdditiveJordanDecomposition_conj_iff`: conjugation invariance under linear equivalences.
- `PaperLib.Module.End.lfNilpotentPart`, `PaperLib.Module.End.lfSemisimplePart`, `PaperLib.Module.End.lfNilpotentPart_apply_of_mem_invtSubmodule`, `PaperLib.Module.End.lfSemisimplePart_apply_of_mem_invtSubmodule`: canonical locally finite additive Jordan–Chevalley parts over a perfect field, agreeing on every finite-dimensional invariant subspace with the finite-dimensional Jordan–Chevalley parts.
- `PaperLib.Module.End.isLocallyFiniteAdditiveJordanDecomposition_lf`, `PaperLib.Module.End.exists_isLocallyFiniteAdditiveJordanDecomposition`, `PaperLib.Module.End.isLocallyFiniteAdditiveJordanDecomposition_unique`, `PaperLib.Module.End.eq_lfJordanDecomposition_iff`: existence and uniqueness of the locally finite additive Jordan–Chevalley decomposition over a perfect field.
- `PaperLib.Module.End.comp_lfNilpotentPart_eq_of_comp_eq`, `PaperLib.Module.End.comp_lfSemisimplePart_eq_of_comp_eq`, `PaperLib.Module.End.commute_lfNilpotentPart_of_commute`, `PaperLib.Module.End.commute_lfSemisimplePart_of_commute`, `PaperLib.Module.End.lfNilpotentPart_one_sub`, `PaperLib.Module.End.lfSemisimplePart_one_sub`, `PaperLib.Module.End.lfNilpotentPart_add_of_commute`, `PaperLib.Module.End.lfSemisimplePart_add_of_commute`, `PaperLib.Module.End.lfNilpotentPart_baseChange`, `PaperLib.Module.End.lfSemisimplePart_baseChange`: intertwiner naturality, double-centralizer invariance, commuting operations, and scalar extension.

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*; [Tauvel & Yu 2005](https://doi.org/10.1007/b139060), *Lie Algebras and Algebraic Groups*


### Algebraic Compatibility and Spectral Decomposition of Locally Finite Operators

`PaperLib.LinearAlgebra.Jordan.JordanChevalley.LocallyFinite.Spectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Jordan/JordanChevalley/LocallyFinite/Spectral.lean) · 28 public theorems · 3 definitions · 738 lines

This module extends `PaperLib.LinearAlgebra.Jordan.JordanChevalley.LocallyFinite.Basic` with:

1. **Derivation and algebra-endomorphism compatibility**: over any perfect field $K$ and any (not necessarily associative, unital, or finite-dimensional) $K$-algebra $A$, the canonical locally finite nilpotent and semisimple parts of a locally finite derivation remain derivations (`PaperLib.DerivationLieAlgebra.lfNilpotentPart`, `PaperLib.DerivationLieAlgebra.lfSemisimplePart`), while the canonical locally finite semisimple part of a locally finite non-unital algebra endomorphism remains multiplicative (`PaperLib.NonUnitalAlgHom.lfSemisimplePart`).
2. **Eigenspace grading and spectral range decompositions**: over an algebraically closed field $K$, the eigenspaces of $f_{\mathrm{ss}}$ form an internal direct sum equal to the generalized eigenspaces of $f$, satisfy the additive/multiplicative grading laws under derivations and algebra endomorphisms, and yield exact kernel and image decompositions for $f$ and $1 - \varphi$ including $\mathrm{im}(f_{\mathrm{nil}}) \le \mathrm{im}(f)$.
3. **Infinite-dimensional witnesses**: on $\mathbb{Q}[X]$ and $\mathbb{Q}[X] \times \mathbb{Q}[X]$, the Euler operator $X \frac{\mathrm{d}}{\mathrm{d}X}$ is globally semisimple, $\frac{\mathrm{d}}{\mathrm{d}X} \times X \frac{\mathrm{d}}{\mathrm{d}X}$ exhibits a nontrivial locally finite Jordan–Chevalley decomposition whose nilpotent part is not globally nilpotent, and multiplication by $X$ admits no locally finite Jordan–Chevalley decomposition.

**Main declarations**

- `PaperLib.Module.End.lfNilpotentPart_map_mul_of_leibniz`, `PaperLib.Module.End.lfSemisimplePart_map_mul_of_leibniz`, `PaperLib.DerivationLieAlgebra.lfNilpotentPart`, `PaperLib.DerivationLieAlgebra.lfSemisimplePart`, `PaperLib.Module.End.lfSemisimplePart_map_mul_of_algHom`, `PaperLib.NonUnitalAlgHom.lfSemisimplePart`: derivation and non-unital algebra endomorphism compatibility.
- `PaperLib.Module.End.mul_mem_eigenspace_add_of_leibniz`, `PaperLib.Module.End.mul_mem_eigenspace_mul_of_algHom`: eigenspace grading under derivations and algebra endomorphisms.
- `PaperLib.Module.End.iSup_eigenspace_lfSemisimplePart_eq_top`, `PaperLib.Module.End.isInternal_eigenspace_lfSemisimplePart`, `PaperLib.Module.End.maxGenEigenspace_eq_eigenspace_lfSemisimplePart`, `PaperLib.Module.End.ker_sub_algebraMap_eq_ker_lfNilpotentPart_inf_eigenspace`, `PaperLib.Module.End.ker_eq_ker_lfNilpotentPart_inf_eigenspace_zero`, `PaperLib.Module.End.ker_le_eigenspace_lfSemisimplePart_zero`, `PaperLib.Module.End.eigenspace_lfSemisimplePart_le_range_of_ne_zero`, `PaperLib.Module.End.range_lfNilpotentPart_le_range`, `PaperLib.Module.End.range_eq_map_eigenspace_zero_sup_iSup`, `PaperLib.Module.End.ker_one_sub_eq_ker_lfNilpotentPart_inf_eigenspace_one`, `PaperLib.Module.End.ker_one_sub_le_eigenspace_lfSemisimplePart_one`, `PaperLib.Module.End.eigenspace_lfSemisimplePart_le_range_one_sub_of_ne_one`, `PaperLib.Module.End.range_one_sub_eq_map_eigenspace_one_sup_iSup`: spectral decompositions over algebraically closed fields.
- `PaperLib.Polynomial.isSemisimple_euler`, `PaperLib.Polynomial.isLocallyFiniteAdditiveJordanDecomposition_derivative'_prodMap_euler`, `PaperLib.Polynomial.not_exists_isLocallyFiniteAdditiveJordanDecomposition_mul_X`: infinite-dimensional non-vacuity and sharpness witnesses.

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*; Bourbaki 1998, *Lie Groups and Lie Algebras. Chapters 1–3*


### Closure Properties, Contragredient Duality, and Split Commuting Operations

`PaperLib.LinearAlgebra.Jordan.JordanChevalley.Semisimple.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Jordan/JordanChevalley/Semisimple/Basic.lean) · 42 public theorems · 0 definitions · 725 lines

This module develops functorial closure properties of semisimple and nilpotent linear endomorphisms, characteristic-free contragredient duality, and commuting operations and adjoint actions for split semisimple endomorphisms over arbitrary fields:

1. Surjective intertwiners (`PaperLib.Module.End.IsSemisimple.of_surjective`), invariant quotients (`PaperLib.Module.End.IsSemisimple.mapQ`), retracts (`PaperLib.Module.End.IsSemisimple.of_retract`), binary products (`PaperLib.Module.End.isSemisimple_prodMap_iff`, `PaperLib.LinearMap.isNilpotent_prodMap_iff`), external direct sums (`PaperLib.Module.End.isSemisimple_lmap_iff`, `PaperLib.DirectSum.isNilpotent_lmap_iff`), and finite dependent products (`PaperLib.Module.End.isSemisimple_piMap_iff`, `PaperLib.LinearMap.isNilpotent_piMap_iff`).
2. Characteristic-free contragredient transposes (`PaperLib.Module.End.aeval_dualMap`, `PaperLib.LinearMap.dualMap_injective`, `PaperLib.Module.End.isNilpotent_dualMap_iff`, `PaperLib.Module.End.minpoly_dualMap`, `PaperLib.Module.End.isSemisimple_dualMap_iff`) and `GeneralLinearGroup` semisimplicity and unipotence equivalences without `[PerfectField K]`.
3. Simultaneous eigenspaces (`PaperLib.Module.End.iSup_inf_eigenspace_eq_top_of_commute`), `f + g`, `f - g`, `f * g`, and `LieAlgebra.ad K (Module.End K V) s` semisimplicity for split endomorphisms over arbitrary fields without `[PerfectField K]`.

**Main declarations**

- `PaperLib.Module.End.IsSemisimple.of_surjective`, `PaperLib.Module.End.IsSemisimple.mapQ`, `PaperLib.Module.End.IsSemisimple.of_retract`, `PaperLib.Module.End.IsSemisimple.of_retract_or_section`, `PaperLib.Module.End.isSemisimple_prodMap_iff`, `PaperLib.Module.End.isSemisimple_lmap_iff`, `PaperLib.Module.End.isSemisimple_piMap_iff`, `PaperLib.Module.End.isSemisimple_directSum_pi_tfae`.
- `PaperLib.Module.End.aeval_dualMap`, `PaperLib.LinearMap.dualMap_injective`, `PaperLib.Module.End.isNilpotent_dualMap_iff`, `PaperLib.Module.End.minpoly_dualMap`, `PaperLib.Module.End.isSemisimple_dualMap_iff`, `PaperLib.LinearMap.GeneralLinearGroup.isSemisimple_ofLinearEquiv_dualMap_iff`, `PaperLib.LinearMap.GeneralLinearGroup.isSemisimple_ofLinearEquiv_symm_dualMap_iff`.
- `PaperLib.Module.End.iSup_inf_eigenspace_eq_top_of_commute`, `PaperLib.Module.End.iSup_eigenspace_add_eq_top_of_commute`, `PaperLib.Module.End.iSup_eigenspace_sub_eq_top_of_commute`, `PaperLib.Module.End.iSup_eigenspace_mul_eq_top_of_commute`, `PaperLib.Module.End.iSup_eigenspace_eq_top_of_aeval_prod_X_sub_C`, `PaperLib.Module.End.iSup_eigenspace_ad_eq_top`, `PaperLib.Module.End.isSemisimple_ad_of_iSup_eigenspace_eq_top`.

**Sources**: Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*


### Sharp Positive-Characteristic Counterexamples over Imperfect Fields

`PaperLib.LinearAlgebra.Jordan.JordanChevalley.Semisimple.ImperfectField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Jordan/JordanChevalley/Semisimple/ImperfectField.lean) · 21 public theorems · 0 definitions · 686 lines

This module constructs sharp positive-characteristic counterexamples over imperfect fields showing that the `[PerfectField K]` hypothesis is essential for:

1. Closure of semisimplicity under commuting differences/sums on `L ⊗[K] L` for `L = AdjoinRoot (X ^ p - C t)` in prime characteristic `p` with `∀ c : K, c ^ p ≠ t` (`Module.End.not_isSemisimple_adjoinRoot_rTensor_sub_lTensor`).
2. Preservation of semisimplicity under purely inseparable scalar extension (`Module.End.not_isSemisimple_lmul_baseChange`, `Module.End.minpoly_powerBasis_gen_baseChange_charP`).
3. Preservation of semisimplicity under the Lie adjoint operator `LieAlgebra.ad` (`Module.End.not_isSemisimple_ad_adjoinRoot_lmul_root`).
4. Tensor products of semisimple automorphisms: contrast between odd prime characteristic (`Module.End.isSemisimple_adjoinRoot_tensorSquare_of_ne_two`), characteristic `2` (`Module.End.not_isSemisimple_adjoinRoot_tensorSquare_two`), and contragredient tensor products in arbitrary prime characteristic (`Module.End.exists_contragredient_tensorProduct_unipotent_not_isSemisimple`), together with unconditional `[Nontrivial]` witnesses over `RatFunc (ZMod 2)`.

**Main declarations**

- `Module.End.finrank_adjoinRoot_X_pow_sub_C`, `Module.End.minpoly_adjoinRoot_lmul_root`, `Module.End.isSemisimple_adjoinRoot_lmul_root`.
- `Module.End.adjoinRoot_rTensor_sub_lTensor_ne_zero`, `Module.End.adjoinRoot_rTensor_sub_lTensor_pow_eq_zero`, `Module.End.isNilpotent_adjoinRoot_rTensor_sub_lTensor`, `Module.End.not_isSemisimple_adjoinRoot_rTensor_sub_lTensor`.
- `Module.End.ad_adjoinRoot_lmul_root_ne_zero`, `Module.End.ad_adjoinRoot_lmul_root_pow_eq_zero`, `Module.End.isNilpotent_ad_adjoinRoot_lmul_root`, `Module.End.not_isSemisimple_ad_adjoinRoot_lmul_root`.
- `Module.End.lmul_baseChange_sub_algebraMap_ne_zero`, `Module.End.lmul_baseChange_sub_algebraMap_pow_eq_zero`, `Module.End.not_isSemisimple_lmul_baseChange`, `Module.End.minpoly_powerBasis_gen_baseChange_charP`.
- `Module.End.isSemisimple_adjoinRoot_tensorSquare_of_ne_two`, `Module.End.not_isSemisimple_adjoinRoot_tensorSquare_two`, `Module.End.exists_contragredient_tensorProduct_unipotent_not_isSemisimple`.
- `Module.End.exists_commute_isSemisimple_sub_not_isSemisimple_ratFunc_zmod_two`, `Module.End.exists_isSemisimple_ad_not_isSemisimple_ratFunc_zmod_two`, `Module.End.exists_isSemisimple_baseChange_not_isSemisimple_ratFunc_zmod_two`.

**Sources**: Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*


### Real Jordan Blocks, Block-Diagonal Matrices, Inverses, and Adapted Norms

`PaperLib.LinearAlgebra.Jordan.RealJordan.Blocks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Jordan/RealJordan/Blocks.lean) · 89 public theorems · 19 definitions · 1,425 lines

Concrete matrix theory of real Jordan blocks over general rings and `ℝ`, block-diagonal real Jordan matrices, truncated Neumann-series inverses, and constructive diagonally weighted adapted Euclidean norms for contractive and expansive blocks:

1. `PaperLib.Matrix.realBlockTwo`: `2 × 2` conformal blocks `[[a, b], [-b, a]]`, determinants, inverses, and isotropic Euclidean scaling.
2. `PaperLib.Matrix.realJordanBlockOne`: `lam • 1 + superdiagonalShift n` over semirings and rings, vector action, determinant `lam ^ n`, invertibility, and Neumann-series inverse.
3. `PaperLib.Matrix.realJordanBlockTwo`: `2 * l × 2 * l` real Jordan blocks with `realBlockTwo a b` on diagonal `2 × 2` blocks and `1` on superdiagonal `2 × 2` blocks, `PaperLib.Matrix.pairSlice`, determinant `(a ^ 2 + b ^ 2) ^ l`, invertibility, and Neumann-series inverse.
4. `PaperLib.Matrix.RealJordanBlockSpec` and `PaperLib.Matrix.realBlockDiag`: inductive specification of real and complex-conjugate Jordan blocks, block-diagonal assembly via `Matrix.blockDiagonal'` and `finSigmaFinEquiv`, determinants, invertibility, and slice actions of `realBlockDiag` and `(realBlockDiag)⁻¹`.
5. Adapted contractive norms (`PaperLib.Matrix.blockWeightedEuclideanNorm`, `PaperLib.Matrix.adaptedRealBlockNorm`, `PaperLib.Matrix.adaptedComplexBlockNorm`), equivalence with `‖·‖`, contraction by `(1 + modulus) / 2` for `modulus < 1`, and exponential decay of `(spec.matrix⁻¹ ^ k) *ᵥ x` for `1 < spec.modulus`.

**Main definitions**

- `PaperLib.Matrix.realBlockTwo`, `PaperLib.Matrix.realJordanBlockOne`, `PaperLib.Matrix.pairSlice`, `PaperLib.Matrix.realJordanBlockTwo`, `PaperLib.Matrix.blockDiagTwo`, `PaperLib.Matrix.superdiagonalBlockShiftTwo`.
- `PaperLib.Matrix.RealJordanBlockSpec`, `PaperLib.Matrix.realBlockDiag`, `PaperLib.Matrix.realBlockSlice`.
- `PaperLib.Matrix.blockWeightedEuclideanNorm`, `PaperLib.Matrix.adaptedRealBlockNorm`, `PaperLib.Matrix.adaptedComplexBlockNorm`.

**Main results**

- `PaperLib.Matrix.det_realBlockTwo`, `PaperLib.Matrix.isUnit_realBlockTwo_iff`, `PaperLib.Matrix.inv_realBlockTwo`, `PaperLib.Matrix.norm_realBlockTwo_mulVec`.
- `PaperLib.Matrix.realJordanBlockOne_mulVec_apply`, `PaperLib.Matrix.det_realJordanBlockOne`, `PaperLib.Matrix.isUnit_realJordanBlockOne_iff`, `PaperLib.Matrix.inv_realJordanBlockOne_eq_sum`, `PaperLib.Matrix.isUpperTriangular_inv_realJordanBlockOne`.
- `PaperLib.Matrix.realJordanBlockTwo_mulVec_pair`, `PaperLib.Matrix.det_realJordanBlockTwo`, `PaperLib.Matrix.isUnit_realJordanBlockTwo_iff`, `PaperLib.Matrix.realJordanBlockTwo_eq_add`, `PaperLib.Matrix.inv_realJordanBlockTwo_eq_sum`, `PaperLib.Matrix.blockTriangular_inv_realJordanBlockTwo`.
- `PaperLib.Matrix.det_realJordanBlockSpec_matrix`, `PaperLib.Matrix.abs_det_realJordanBlockSpec_matrix`, `PaperLib.Matrix.isUnit_realJordanBlockSpec_matrix_iff`, `PaperLib.Matrix.det_realBlockDiag`, `PaperLib.Matrix.isUnit_realBlockDiag_iff`, `PaperLib.Matrix.realBlockDiag_mulVec`, `PaperLib.Matrix.realBlockDiag_inv_mulVec`, `PaperLib.Matrix.realBlockDiag_inv_pow_mulVec`.
- `PaperLib.Matrix.adaptedRealBlockNorm_mulVec_le`, `PaperLib.Matrix.adaptedComplexBlockNorm_mulVec_le`, `PaperLib.Matrix.exists_adapted_contractive_norm_of_modulus_lt_one`, `PaperLib.Matrix.realJordanBlockSpec_inv_pow_norm_le`, `PaperLib.Matrix.tendsto_realJordanBlockSpec_inv_pow_mulVec_norm`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Hirsch, Smale & Devaney 2013](https://doi.org/10.1016/c2009-0-61160-0), *Differential Equations, Dynamical Systems, and an Introduction to Chaos*


### Real Jordan Normal Form and Invariant Spectral Block Projections

`PaperLib.LinearAlgebra.Jordan.RealJordan.NormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Jordan/RealJordan/NormalForm.lean) · 40 public theorems · 12 definitions · 1,031 lines

Existence of the real Jordan normal form for arbitrary real square matrices over `ℝ`, determinant modulus consequences, invariant spectral block projections onto the expansive, unimodular, and contractive block subspaces, and asymptotic decay along negative powers on the expansive subspace.

**Main definitions**

- `PaperLib.Matrix.realBlockFilterProj`, `PaperLib.Matrix.realBlockExpansiveProj`, `PaperLib.Matrix.realBlockUnimodularProj`, `PaperLib.Matrix.realBlockContractiveProj`.

**Main results**

- `PaperLib.Matrix.exists_realJordanForm`, `PaperLib.Matrix.exists_realJordanForm_gl`, `PaperLib.Matrix.realBlockDiag_modulus_pos_of_det_ne_zero`, `PaperLib.Matrix.exists_modulus_ge_one_of_one_le_abs_det`.
- `PaperLib.Matrix.realBlockExpansiveProj_add_unimodularProj_add_contractiveProj`, `PaperLib.Matrix.tendsto_norm_realBlockExpansiveProj_inv_pow`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Hirsch, Smale & Devaney 2013](https://doi.org/10.1016/c2009-0-61160-0), *Differential Equations, Dynamical Systems, and an Introduction to Chaos*


### Weyr Characteristics, Conjugate Jordan Partitions, and Commutant Dimensions

`PaperLib.LinearAlgebra.Jordan.WeyrPartition.JordanWeyrCommutant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Jordan/WeyrPartition/JordanWeyrCommutant.lean) · 51 public theorems · 17 definitions · 1,209 lines

This module develops the Weyr characteristic of a finite-dimensional linear endomorphism, its Ferrers-conjugate duality with the nilpotent Jordan block partition, cyclic Jordan chain decompositions, complete similarity invariants, Frobenius's commutant dimension formula via the sum of squares of Weyr characteristics, the Fitting and primary commutant decompositions for split endomorphisms, and concrete four-dimensional rational witnesses.

**Main definitions**

- `weyrCharacteristic`: the `k`-th Weyr characteristic `dim ker(N ^ k) - dim ker(N ^ (k - 1))`.
- `jordanBlockSizes`: the nilpotent Jordan block-size partition of `finrank K V`.
- `weyrPartition`: the Ferrers conjugate partition of `jordanBlockSizes`.
- `jordanCyclicSubmodule`: the cyclic Jordan block subspace spanned by a single Jordan chain.
- `jordanChainBasisCommutantEquiv`: linear equivalence between `Z(N)` and `∀ i, ker(N ^ c.len i)`.
- `splitCommutantEquivPi`: primary linear equivalence decomposing `Z(f)` over the eigenvalues of a split endomorphism `f`.
- `nilpotentTwoTwoRat`, `nilpotentThreeOneRat`: concrete four-dimensional rational nilpotent operators of Jordan types `(2, 2)` and `(3, 1)`.

**Main results**

- `sum_weyrCharacteristic_Icc`, `sum_weyrCharacteristic_eq_finrank`, `weyrCharacteristic_antitoneOn`: telescoping kernel dimension sums and monotonicity of Weyr characteristics.
- `count_jordanBlockSizes_succ`, `count_jordanBlockSizes_int`, `weyrCharacteristic_succ_eq_card_filter`, `sum_sq_weyrPartition_eq_sum_sq_weyrCharacteristic`: Jordan block multiplicity formulas and Ferrers–Weyr partition duality.
- `isInternal_jordanCyclicSubmodule`, `nilpotent_exists_jordanCyclicDecomposition`: internal direct sum decomposition into invariant cyclic Jordan block subspaces.
- `nilpotent_similar_iff_weyrEq`, `nilpotent_similar_iff_jordanBlockSizes_parts_eq`: complete similarity invariants for nilpotent endomorphisms.
- `nilpotent_commutant_finrank_eq_sumSqWeyr`, `nilpotent_commutant_finrank_eq_finrank_iff_single_block`: Frobenius's commutant dimension formula and minimal-centralizer characterization.
- `fitting_isCompl_ker_range`, `split_commutant_finrank_eq_sum_sumSqWeyr`: Fitting decomposition and primary commutant dimension formula for split endomorphisms.

**Sources**: [O'Meara, Clark & Vinsonhaler 2011](https://openalex.org/W634790569), *Advanced Topics in Linear Algebra: Weaving Matrix Problems through the Weyr Form*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Roman 2007](https://doi.org/10.1007/978-0-387-72831-5), *Advanced Linear Algebra*; [Shapiro 1999](https://doi.org/10.1080/00029890.1999.12005141), *The Weyr Characteristic*; [Karcanias & Kalogeropoulos 1986](https://doi.org/10.1080/00207178608933647), *On the Segré, Weyr characteristics of right (left) regular matrix pencils*


