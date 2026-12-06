# Symmetric Power

Area `PaperLib.LinearAlgebra.SymmetricPower` of DeepMind's PaperLib: 5 modules, 252 public theorems, 35 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 69 | Universal Calculus, Reindexing, Projectivity, and Right-Exactness of Symmetric Tensor Powers |
| `CycleIndex` | 11 | Cycle-Index Trace Formula and Schur Eigenvalue Expansion for Symmetric Powers |
| `Grading` | 62 | Graded Multiplication, Direct-Sum Algebra Isomorphism, Scalar Extension, and Product Decomposition |
| `Pairing` | 48 | Canonical Dual Pairing, Matrix Permanents, Multiplicity Factorials, and Perfect Pairing |
| `Polarization` | 62 | Pure Symmetric Powers, Characteristic-Free Polarization, and Symmetric Tensors |

### Universal Calculus, Reindexing, Projectivity, and Right-Exactness of Symmetric Tensor Powers

`PaperLib.LinearAlgebra.SymmetricPower.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SymmetricPower/Basic.lean) · 69 public theorems · 11 definitions · 852 lines

This module develops the universal, equivariant, functorial, and homological calculus of symmetric tensor powers `Sym[R] ι M` over commutative semirings and commutative rings, building on `Mathlib.LinearAlgebra.TensorPower.Symmetric`, `TauCeti.LinearAlgebra.SymmetricPower`, and `PaperLib.Algebra.Group.SymmetricMultilinear`:

1. **Submodule of symmetric multilinear maps and universal equivalence**: `MultilinearMap.symmetricSubmodule R ι M N`, non-degenerate positive and negative witnesses (`MultilinearMap.dotBilinearFinTwo`, `MultilinearMap.asymBilinearFinTwo`), and the universal `R`-linear equivalence `SymmetricPower.liftLinearEquiv`.
2. **Canonical reindexing and bijection independence**: `SymmetricPower.reindex R M e : Sym[R] ι M ≃ₗ[R] Sym[R] ι' M`, functoriality and naturality, and `SymmetricPower.reindex_eq_reindex` proving that any two bijections `e₁, e₂ : ι ≃ ι'` induce the exact same `R`-linear isomorphism.
3. **Equivariant functoriality, freeness & projectivity, spanning, and low-degree equivalences**: `LinearEquiv.symmetricPower`, zero/scalar/surjective/split-injective/bijective properties of `SymmetricPower.map`, finite-arity freeness and projectivity (`SymmetricPower.free_of_finite`, `SymmetricPower.instProjective`, `SymmetricPower.instProjectiveFin`), spanning criteria (`SymmetricPower.range_map_eq_span`, `SymmetricPower.span_tprod_of_span_eq_top`), and empty/singleton identifications (`SymmetricPower.isEmptyEquiv`, `SymmetricPower.uniqueEquiv`).
4. **Right-exactness and quotient presentation of symmetric tensor powers**: Bourbaki's kernel submodule `SymmetricPower.kerMapSpan f ι`, exactness kernel equality `SymmetricPower.ker_map_eq_kerMapSpan_of_exact`, quotient isomorphism `SymmetricPower.quotientKerMapEquiv`, and the degree-`(k + 1)` tensor presentation `SymmetricPower.consMulTensor` with `SymmetricPower.range_consMulTensor_eq_kerMapSpan` and `SymmetricPower.exact_consMulTensor_map`.

**Main declarations**

- `MultilinearMap.symmetricSubmodule`, `MultilinearMap.dotBilinearFinTwo`: `R`-submodule of symmetric multilinear maps and coordinate dot-product bilinear form on `R²`.
- `SymmetricPower.liftLinearEquiv`: universal `R`-linear equivalence between symmetric multilinear maps `M^ι → N` and `R`-linear maps `Sym[R] ι M →ₗ[R] N`.
- `SymmetricPower.reindex`, `SymmetricPower.reindex_eq_reindex`, `SymmetricPower.reindex_perm_eq_refl`: canonical index reindexing equivalence and bijection independence.
- `LinearEquiv.symmetricPower`, `SymmetricPower.free_of_finite`, `SymmetricPower.instProjective`, `SymmetricPower.isEmptyEquiv`, `SymmetricPower.uniqueEquiv`: functorial equivalences, finite-arity freeness and projectivity, and empty/singleton index identifications.
- `SymmetricPower.kerMapSpan`, `SymmetricPower.ker_map_eq_kerMapSpan_of_exact`, `SymmetricPower.quotientKerMapEquiv`, `SymmetricPower.consMulTensor`, `SymmetricPower.exact_consMulTensor_map`: Bourbaki's right-exact presentation of symmetric tensor powers.

**Literature-linked results**

- *theorem, exact match* — Proves the right-exact presentation ker(M ->> N) tensor Sym^{n-1}(M) -> Sym^n(M) ->> Sym^n(N) -> 0 of symmetric powers. (1 declaration; Bourbaki 1998; Eisenbud 1995)

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Cycle-Index Trace Formula and Schur Eigenvalue Expansion for Symmetric Powers

`PaperLib.LinearAlgebra.SymmetricPower.CycleIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SymmetricPower/CycleIndex.lean) · 11 public theorems · 1 definitions · 680 lines

This module develops the combinatorial partition centralizer product $z_\beta$, the Pólya–Frobenius cycle-index expansion of the complete homogeneous symmetric polynomials $h_k$ in terms of power-sum products $p_\beta$, the universe-polymorphic cycle-index trace formula $$\mathrm{tr}(\mathrm{Sym}_\iota(f)) = \sum_{\beta \vdash |\iota|} z_\beta^{-1} \prod_{m \in \beta} \mathrm{tr}(f^m)$$ (and its specialization $\mathrm{tr}(\vee^k f)$ on `Sym[K]^k V`) for endomorphisms of finite-dimensional vector spaces over characteristic-zero fields under standard Lean axioms, and the Schur upper-triangular eigenvalue formula $\mathrm{tr}(\vee^k A) = h_k(T_{0,0}, \dots, T_{n-1,n-1})$ for complex square matrices.

**Main declarations**

- `Nat.Partition.centralizerProd`, `Nat.Partition.centralizerProd_def`, `Nat.Partition.centralizerProd_pos`, `Nat.Partition.card_filter_perm_parts_mul_centralizerProd`, `Nat.Partition.centralizerProd_dvd_factorial`: partition centralizer product $z_\beta = \prod_j j^{m_j(\beta)} m_j(\beta)!$, positivity, permutation cycle-type fiber count, and divisibility of $k!$.
- `MvPolynomial.factorial_mul_hsymm_eq_sum_partition`, `MvPolynomial.hsymm_eq_sum_partition`: cycle-index expansions of $k!\, h_k$ over commutative rings and of $h_k$ over characteristic-zero fields.
- `SymmetricPower.trace_map_fintype_eq_sum_partition`, `SymmetricPower.trace_map_eq_sum_partition`: universe-polymorphic cycle-index trace formula for symmetric tensor powers over any characteristic-zero field.
- `SymmetricPower.trace_map_toEuclideanLin_eq_eval_hsymm`, `SymmetricPower.exists_trace_map_toEuclideanLin_eq_eval_hsymm`, `SymmetricPower.trace_map_fin_two_upperTriangular_witness`: Schur upper-triangular eigenvalue formula for traces of symmetric tensor powers of complex matrices and concrete $2 \times 2$ non-normal verification.

**Literature-linked results**

- *theorem, exact match* — Proves the Polya-Frobenius cycle-index expansion of h_k and identifies Tr(Sym^k f) with the cycle-index power-trace sum and h_k evaluated at the eigenvalues of f. (3 declarations; Macdonald 1995; Fulton & Harris 2004)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


### Graded Multiplication, Direct-Sum Algebra Isomorphism, Scalar Extension, and Product Decomposition

`PaperLib.LinearAlgebra.SymmetricPower.Grading` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SymmetricPower/Grading.lean) · 62 public theorems · 12 definitions · 942 lines

For any module `M` over a commutative semiring `R`, `TauCeti.SymmetricPower.equivHomogeneous` identifies `Sym[R]^n M` with `TauCeti.SymmetricAlgebra.homogeneousSubmodule R M n` without any freeness or flatness assumption. Transporting the graded algebra structure, scalar-extension isomorphisms, and product decompositions of `SymmetricAlgebra R M` across these identifications endows `(Sym[R]^n M)_{n : ℕ}` with degree casts, low-degree identifications, concatenation-induced graded multiplication, external `DirectSum` commutative `R`-algebra (and `CommRing`) instances canonically isomorphic to `SymmetricAlgebra R M`, base-change isomorphisms `Sym[S]^n (S ⊗[R] M) ≃ₗ[S] S ⊗[R] Sym[R]^n M`, and binomial decompositions of `Sym[R]^n (M × N)`.

**Main declarations**

- `SymmetricPower.cast`, `SymmetricPower.zeroEquiv`, `SymmetricPower.oneEquiv`: degree casts and low-degree linear equivalences `Sym[R]^0 M ≃ₗ[R] R`, `Sym[R]^1 M ≃ₗ[R] M`.
- `SymmetricPower.mul`, `SymmetricPower.mulTensor`: graded multiplication and its surjective lift.
- `SymmetricPower.instGOne`, `SymmetricPower.instGMul`, `SymmetricPower.instGSemiring`, `SymmetricPower.instGCommSemiring`, `SymmetricPower.instGAlgebra`, `SymmetricPower.instGRing`, `SymmetricPower.instGCommRing`, `SymmetricPower.directSumAlgEquiv`: graded algebra structure and canonical `R`-algebra isomorphism `(⨁ n, Sym[R]^n M) ≃ₐ[R] SymmetricAlgebra R M`.
- `SymmetricPower.equivBaseChange`: canonical `S`-linear base-change isomorphism `Sym[S]^n (S ⊗[R] M) ≃ₗ[S] S ⊗[R] Sym[R]^n M`.
- `SymmetricPower.prodMulTensor`, `SymmetricPower.prodDirectSumEquiv`, `SymmetricPower.prodEquiv`: binomial direct-sum and product decompositions of `Sym[R]^n (M × N)`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Canonical Dual Pairing, Matrix Permanents, Multiplicity Factorials, and Perfect Pairing

`PaperLib.LinearAlgebra.SymmetricPower.Pairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SymmetricPower/Pairing.lean) · 48 public theorems · 5 definitions · 802 lines

This module develops the canonical bilinear pairing between the symmetric tensor power $\mathrm{Sym}_R(\iota, M^*)$ of the linear dual $M^* = \mathrm{Hom}_R(M, R)$ of an $R$-module $M$ and $\mathrm{Sym}_R(\iota, M)$ over a commutative semiring $R$, its evaluation on pure symmetric tensors via the matrix permanent, the combinatorics of multiplicity factorials and permutation stabilizers on unordered $n$-tuples, diagonal evaluation in a module basis, characteristic-zero injectivity, factorial-invertible duality, and sharp modular and integral counterexamples:

1. **Canonical dual pairing and permanent evaluation**: for any finite index type $\iota$, `SymmetricPower.multilinearMapToDual` precomposes factorwise tensor-power evaluation with the symmetrization homomorphism `SymmetricPower.toTensorPower`, evaluating on pure symmetric tensors via `Matrix.permanent`. Because permuting rows leaves the permanent invariant, this multilinear map descends through `SymmetricPower.lift` to `SymmetricPower.pairingDual`, which is symmetric under double-dual evaluation (`SymmetricPower.pairingDual_map_eval`) and contravariantly adjoint to `SymmetricPower.map` (`SymmetricPower.pairingDual_map_right`, `SymmetricPower.pairingDual_comp_map_dualMap`).
2. **Multiplicity factorials and stabilizer orders**: for any unordered $n$-tuple $s \in \mathrm{Sym}^n(\kappa)$, `Sym.multiplicityFactorial` defines $\mu!(s) = \prod_{a \in \mathrm{supp}(s)} (\mathrm{mult}_s(a))! > 0$, identifies it with the cardinality of the stabilizer of any ordered representative $f : \mathrm{Fin}\,n \to \kappa$ in $\mathfrak{S}_n$ (`Sym.natCard_stabilizer_ofFn`, `Sym.card_filter_stabilizer_ofFn`), and deduces $\mu!(s) \mid n!$ via Lagrange's theorem (`Sym.multiplicityFactorial_dvd_factorial`).
3. **Diagonal basis pairing, cancellative injectivity, perfect pairing, and sharpness**: for any basis $b$ of $M$ (with index set $\kappa$ possibly infinite), pairing pure symmetric tensors of coordinate functionals against the induced monomial basis `b.symmetricPower n` diagonalizes with diagonal entries $\mu!(s)$ (`Module.Basis.pairingDual_tprodOfSym_coord_symmetricPower`) and extracts coordinates up to $\mu!(s)$ (`Module.Basis.pairingDual_tprodOfSym_coord_eq_mul_repr`). On finite free modules, `SymmetricPower.pairingDual` is injective over every characteristic-zero semiring with cancellative nonzero multiplication (`SymmetricPower.pairingDual_injective_of_free`) and upgrades when $(n! : R)$ is a unit to the linear equivalence `SymmetricPower.dualEquiv` and perfect pairing `SymmetricPower.isPerfPair_pairingDual`. Both hypotheses are shown sharp at $n = 2$ on rank-$1$ free modules over $\mathbb{Z}/2\mathbb{Z}$ and $\mathbb{Z}$.

**Main declarations**

- `SymmetricPower.multilinearMapToDual`, `SymmetricPower.multilinearMapToDual_def`, `SymmetricPower.multilinearMapToDual_apply_tprod`, `SymmetricPower.multilinearMapToDual_apply_tprod_eq_sum`, `SymmetricPower.multilinearMapToDual_domDomCongr`
- `SymmetricPower.pairingDual`, `SymmetricPower.pairingDual_def`, `SymmetricPower.pairingDual_tprod`, `SymmetricPower.pairingDual_tprod_tprod`, `SymmetricPower.pairingDual_tprod_tprod_eq_sum`, `SymmetricPower.pairingDual_mk_apply`, `SymmetricPower.pairingDual_apply_eq_tensorPower_pairingDual`, `SymmetricPower.pairingDual_apply_mk_eq_tensorPower_pairingDual`, `SymmetricPower.tensorPower_pairingDual_toTensorPower`, `SymmetricPower.pairingDual_comp_map_eval`, `SymmetricPower.pairingDual_map_eval`, `SymmetricPower.pairingDual_comp_map_dualMap`, `SymmetricPower.pairingDual_map_right`
- `Sym.multiplicityFactorial`, `Sym.multiplicityFactorial_def`, `Sym.multiplicityFactorial_zero`, `Sym.multiplicityFactorial_pos`, `Sym.multiplicityFactorial_ne_zero`, `Sym.multiplicityFactorial_ofFn_const`, `Sym.multiplicityFactorial_eq_one_of_nodup`, `Sym.multiplicityFactorial_eq_one_iff`, `Sym.multiplicityFactorial_ofFn_of_injective`, `Sym.multiplicityFactorial_map_of_injective`, `Sym.natCard_stabilizer_ofFn`, `Sym.card_filter_stabilizer_ofFn`, `Sym.multiplicityFactorial_dvd_factorial`, `Sym.isUnit_multiplicityFactorial_of_isUnit_factorial`
- `Module.Basis.pairingDual_tprodOfSym_coord_tprodOfSym`, `Module.Basis.pairingDual_tprodOfSym_coord_symmetricPower`, `Module.Basis.pairingDual_dualBasis_symmetricPower`, `Module.Basis.pairingDual_tprodOfSym_coord`, `Module.Basis.pairingDual_tprodOfSym_coord_eq_mul_repr`, `Module.Basis.pairingDual_dualBasis_symmetricPower_eq_mul_repr`, `Module.Basis.pairingDual_apply_symmetricPower_eq_repr_mul`
- `SymmetricPower.pairingDual_injective_of_free`, `SymmetricPower.pairingDual_bijective_of_isUnit_factorial`, `SymmetricPower.dualEquiv`, `SymmetricPower.dualEquiv_def`, `SymmetricPower.dualEquiv_apply`, `SymmetricPower.dualEquiv_toLinearMap`, `SymmetricPower.dualEquiv_symm_coord`, `SymmetricPower.isPerfPair_pairingDual`
- `SymmetricPower.nontrivial_symPow_dual_zmod_two_fin_two`, `SymmetricPower.pairingDual_zmod_two_fin_two_eq_zero`, `SymmetricPower.not_injective_pairingDual_zmod_two_fin_two`, `SymmetricPower.injective_pairingDual_int_fin_two`, `SymmetricPower.not_surjective_pairingDual_int_fin_two`

**Literature-linked results**

- *theorem, exact match* — Proves perfection of the symmetric-power dual pairing when n! is invertible on finitely generated projective modules, and exhibits its non-injectivity over F_2 and non-surjectivity over Z. (3 declarations; Bourbaki 1998)

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Iarrobino & Kanev 1999](https://doi.org/10.1007/bfb0093426), *Power Sums, Gorenstein Algebras, and Determinantal Loci*


### Pure Symmetric Powers, Characteristic-Free Polarization, and Symmetric Tensors

`PaperLib.LinearAlgebra.SymmetricPower.Polarization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/SymmetricPower/Polarization.lean) · 62 public theorems · 6 definitions · 841 lines

This module develops the Veronese pure symmetric power map on symmetric tensor powers, proves the characteristic-free inclusion-exclusion polarization identity and pure-power spanning theorems, and establishes the quantitative comparison between coinvariant symmetric powers $\mathrm{Sym}_R^n(M)$ and permutation-invariant tensors $(M^{\otimes n})^{\mathfrak{S}_n}$:

1. **Pure symmetric power (Veronese) map** (`SymmetricPower.purePower`): over any commutative semiring $R$, index type $\iota$, and $R$-module $M$, sends $x \in M$ to the constant pure symmetric tensor $x^{\odot \iota} = \bigotimes_{s, i \in \iota} x$, together with homogeneous zero and scalar laws (`SymmetricPower.purePower_zero`, `SymmetricPower.purePower_smul`), functoriality (`SymmetricPower.map_purePower`), universal-property evaluation (`SymmetricPower.lift_purePower`), degree-shift multiplication (`SymmetricPower.consMul_purePower`), tensor-power symmetrization (`SymmetricPower.toTensorPower_purePower`), symmetric-algebra power compatibility (`SymmetricPower.toSymmetricAlgebra_purePower`), and monomial coordinate formulas (`Module.Basis.symmetricPower_repr_purePower_ofFn_const`, `Module.Basis.symmetricPower_repr_purePower_ne_zero`).
2. **Characteristic-free polarization and pure-power spanning**: over any commutative ring $R$ and finite index set $\iota$, the alternating subset sum of pure symmetric powers equals $(|\iota|!)$ times any pure symmetric tensor (`SymmetricPower.sum_neg_one_pow_card_smul_purePower_sum_compl`), placing $(|\iota|!) \cdot z$ in the $R$-span of pure powers for every $z \in \mathrm{Sym}_R(\iota, M)$ (`SymmetricPower.factorial_smul_mem_span_purePower`). Whenever $(|\iota|!)$ is a unit in $R$ (in particular over $\mathbb{Q}$-algebras and characteristic-zero fields), pure symmetric powers span $\mathrm{Sym}_R(\iota, M)$ and determine $R$-linear maps out of $\mathrm{Sym}_R(\iota, M)$ (`SymmetricPower.span_range_purePower_eq_top`, `SymmetricPower.ext_purePower`, `SymmetricPower.ext_purePower_iff`), whereas over $\mathbb{Z}/2\mathbb{Z}$ on $M = (\mathbb{Z}/2\mathbb{Z})^2$ in degree $2$, $e_0 \odot e_1$ lies outside the span of pure powers (`SymmetricPower.tprod_stdBasis_notMem_span_purePower_zmod_two`, `SymmetricPower.span_range_purePower_ne_top_zmod_two`).
3. **Symmetric coinvariants versus permutation-invariant tensors**: over any commutative semiring $R$ and $n \in \mathbb{N}$, restricts `SymmetricPower.toTensorPower` to `SymmetricPower.toSymmetricTensors` ($\mathrm{Sym}_R^n(M) \to (M^{\otimes n})^{\mathfrak{S}_n}$) and `SymmetricPower.mk` to `SymmetricPower.mkSymmetricTensors` ($(M^{\otimes n})^{\mathfrak{S}_n} \to \mathrm{Sym}_R^n(M)$), proves that both round-trip compositions equal scalar multiplication by $n!$, establishes characteristic-zero cancellative injectivity on free modules (`SymmetricPower.toSymmetricTensors_injective_of_free`, `SymmetricPower.toTensorPower_injective_of_free`, `SymmetricPower.mkSymmetricTensors_injective_of_free`), constructs the $R$-linear isomorphism `SymmetricPower.equivSymmetricTensors` for arbitrary modules when $n!$ is a unit in $R$, and proves that neither comparison map is surjective on $\mathbb{Z}^2$ in degree $2$ (`SymmetricPower.not_surjective_toSymmetricTensors_int`, `SymmetricPower.not_surjective_mkSymmetricTensors_int`).

**Main declarations**

- `SymmetricPower.purePower`, `SymmetricPower.purePower_zero`, `SymmetricPower.purePower_smul`, `SymmetricPower.map_purePower`, `SymmetricPower.lift_purePower`, `SymmetricPower.consMul_purePower`, `SymmetricPower.toTensorPower_purePower`, `SymmetricPower.toSymmetricAlgebra_purePower`, `Module.Basis.symmetricPower_repr_purePower_ofFn_const`, `Module.Basis.symmetricPower_repr_purePower_ne_zero`
- `SymmetricPower.sum_neg_one_pow_card_smul_purePower_sum_compl`, `SymmetricPower.factorial_smul_tprod_mem_span_purePower`, `SymmetricPower.factorial_smul_mem_span_purePower`, `SymmetricPower.tprod_mem_span_purePower`, `SymmetricPower.span_range_purePower_eq_top`, `SymmetricPower.ext_purePower`, `SymmetricPower.ext_purePower_iff`, `SymmetricPower.span_range_purePower_eq_top_of_ratAlgebra`, `SymmetricPower.ext_purePower_of_ratAlgebra`, `SymmetricPower.span_range_purePower_eq_top_of_charZero`, `SymmetricPower.tprod_stdBasis_notMem_span_purePower_zmod_two`, `SymmetricPower.span_range_purePower_ne_top_zmod_two`, `SymmetricPower.exists_linearMap_ne_of_eq_on_purePower_zmod_two`
- `SymmetricPower.toTensorPower_mem_symmetricTensors`, `SymmetricPower.toSymmetricTensors`, `SymmetricPower.mkSymmetricTensors`, `SymmetricPower.mkSymmetricTensors_comp_toSymmetricTensors`, `SymmetricPower.mkSymmetricTensors_toSymmetricTensors`, `SymmetricPower.toSymmetricTensors_comp_mkSymmetricTensors`, `SymmetricPower.toSymmetricTensors_mkSymmetricTensors`, `SymmetricPower.toSymmetricTensors_injective_of_free`, `SymmetricPower.toTensorPower_injective_of_free`, `SymmetricPower.mkSymmetricTensors_injective_of_free`, `SymmetricPower.equivSymmetricTensors`, `SymmetricPower.equivSymmetricTensorsOfRatAlgebra`, `SymmetricPower.tprod_stdBasis_zero_notMem_range_toSymmetricTensors_int`, `SymmetricPower.not_surjective_toSymmetricTensors_int`, `SymmetricPower.tprod_stdBasis_notMem_range_mkSymmetricTensors_int`, `SymmetricPower.not_surjective_mkSymmetricTensors_int`

**Literature-linked results**

- *theorem, exact match* — Proves bijectivity between coinvariant symmetric powers and symmetric tensors when |iota|! is a unit and non-surjectivity over Z. (2 declarations; Bourbaki 1990)

**Sources**: Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*


