# Alternating

Area `PaperLib.LinearAlgebra.Alternating` of DeepMind's PaperLib: 12 modules, 439 public theorems, 93 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BaseChange` | 57 | Base change and universal lifting of alternating maps |
| `Basis` | 40 | Coordinate Bases, Grassmann Minor Expansions, and Rank Formulas for Alternating Maps |
| `DividedPower` | 57 | Algebra-valued exterior products and characteristic-free divided exterior powers |
| `DoubleForm/Basic` | 48 | Double Forms and Symmetric Double Two-Forms |
| `DoubleForm/Bianchi` | 28 | Exterior Wedge Map, Natural Inclusion, and Algebraic Bianchi Decomposition |
| `JordanKronecker` | 58 | Jordan-Kronecker Canonical Blocks, Block-Sum Pencils, and Invariants |
| `KroneckerPencil` | 1 | Pure Kronecker Decomposition of Constant-Corank Alternating Pencils |
| `KroneckerPencilSplitting` | 10 | Splitting and Block-Equation Solvers for Kronecker Alternating Pencils |
| `PencilPolyKernel` | 13 | Polynomial Pencil Kernel Chains and Uniqueness of Kronecker Indices |
| `Radical` | 77 | Cauchy Radicals, Nondegeneracy, and Conormal Quotient Descent for Alternating Maps |
| `SkewPencilKernel` | 6 | Scalar Kernel Dimensions of Canonical Skew-Symmetric Pencils |
| `Wedge` | 44 | Characteristic-free paired wedge products and Cartan calculus for alternating maps |

### Base change and universal lifting of alternating maps

`PaperLib.LinearAlgebra.Alternating.BaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Alternating/BaseChange.lean) · 57 public theorems · 5 definitions · 652 lines

Given a commutative ring `R`, a commutative `R`-algebra `A`, and `R`-modules `M`, `P`, we construct both the lifted scalar extension and the tensor-codomain scalar extension of `n`-ary alternating maps indexed by `Fin n`:

1. When the codomain `N` is an `A`-module equipped with a compatible `R`-scalar action, we upgrade the universal property `exteriorPower.alternatingMapLinearEquiv` of `⋀[R]^n M` to an `A`-linear equivalence `exteriorPower.alternatingMapLinearEquivOfAlgebra`. Composing with `LinearMap.liftBaseChangeEquiv` and the exterior-power base-change isomorphism `TauCeti.exteriorPower.equivBaseChange` yields the universal `A`-linear equivalence `AlternatingMap.liftBaseChangeEquiv` between `M [⋀^Fin n]→ₗ[R] N` and `(A ⊗[R] M) [⋀^Fin n]→ₗ[A] N`, together with its underlying map `AlternatingMap.liftBaseChange`.
2. For an arbitrary `R`-module codomain `P`, pushing `f : M [⋀^Fin n]→ₗ[R] P` forward along `TensorProduct.mk R A P 1` and lifting gives the scalar extension `AlternatingMap.baseChange A f : (A ⊗[R] M) [⋀^Fin n]→ₗ[A] (A ⊗[R] P)` and its `R`-linear bundling `AlternatingMap.baseChangeLinearMap`.
3. Both constructions commute with interior products (`AlternatingMap.curryLeft`) on pure tensors and carry the determinant `b.det` of an `R`-basis `b : Module.Basis (Fin n) R M` to the determinant `(b.baseChange A).det` of the base-changed `A`-basis.

**Main declarations**

- `AlternatingMap.instIsScalarTower`: pointwise scalar tower instance on `M [⋀^ι]→ₗ[R] N`.
- `exteriorPower.alternatingMapLinearEquivOfAlgebra`, `exteriorPower.alternatingMapLinearEquivOfAlgebra_def`, `exteriorPower.alternatingMapLinearEquivOfAlgebra_apply`, `exteriorPower.alternatingMapLinearEquivOfAlgebra_symm_apply`, `exteriorPower.alternatingMapLinearEquivOfAlgebra_apply_ιMulti`: `A`-linear universal property of exterior powers for `A`-module codomains.
- `AlternatingMap.liftBaseChangeEquiv`, `AlternatingMap.liftBaseChange`, `AlternatingMap.liftBaseChange_tmul`, `AlternatingMap.liftBaseChange_one_tmul`, `AlternatingMap.liftBaseChange_unique`, `AlternatingMap.eq_liftBaseChange_iff`, `AlternatingMap.ext_tmul_one`: universal `A`-linear base-change equivalence, lifted scalar extension, pure-tensor evaluation, and uniqueness on unit pure tensors.
- `AlternatingMap.liftBaseChange_compLinearMap`, `AlternatingMap.compAlternatingMap_liftBaseChange`, `AlternatingMap.domDomCongr_liftBaseChange`, `AlternatingMap.liftBaseChange_self`: naturality and base-ring identity comparison for `AlternatingMap.liftBaseChange`.
- `AlternatingMap.baseChange`, `AlternatingMap.baseChangeLinearMap`, `AlternatingMap.baseChange_tmul`, `AlternatingMap.baseChange_one_tmul`, `AlternatingMap.baseChange_compLinearMap`, `AlternatingMap.baseChange_compAlternatingMap`, `AlternatingMap.liftBaseChange_id_compAlternatingMap_baseChange`, `AlternatingMap.lid_compAlternatingMap_baseChange_self`: scalar extension of arbitrary-codomain alternating maps, functoriality, factorization of `AlternatingMap.liftBaseChange`, and base-ring unit comparison along `TensorProduct.lid`.
- `AlternatingMap.curryLeft_liftBaseChange_tmul`, `AlternatingMap.curryLeft_baseChange_tmul`: compatibility of lifted and tensor-codomain base change with interior products.
- `AlternatingMap.liftBaseChange_algebraMap_compAlternatingMap_det`, `AlternatingMap.rid_compAlternatingMap_det_baseChange`, `AlternatingMap.algebraTensorModule_rid_compAlternatingMap_det_baseChange`, `AlternatingMap.baseChange_det_tmul`: compatibility of base change with `Module.Basis.det`.
- `AlternatingMap.exists_liftBaseChange_ne_zero`, `AlternatingMap.exists_baseChange_ne_zero`: non-vacuity witnesses extending the 2D integer determinant from `ℤ × ℤ` along `Polynomial ℤ`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Coordinate Bases, Grassmann Minor Expansions, and Rank Formulas for Alternating Maps

`PaperLib.LinearAlgebra.Alternating.Basis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Alternating/Basis.lean) · 40 public theorems · 4 definitions · 668 lines

Given a basis `b : Module.Basis I R M` of an `R`-module `M` over a commutative ring `R` indexed by a linearly ordered type `I`, every `n`-element subset `s : Set.powersetCard I n` determines a strictly increasing basis tuple `b.alternatingTuple s : Fin n → M` and an elementary coordinate alternating `n`-form `b.alternatingElem n s : M [⋀^Fin n]→ₗ[R] R` whose value on `v : Fin n → M` is the `n × n` minor `det (b.coord (s_j) (v i))` of `b`-coordinates.

**Main declarations**

- `Module.Basis.alternatingTuple`, `Module.Basis.alternatingTuple_def`, `Module.Basis.alternatingTuple_apply`, `Module.Basis.exteriorPower_ιMulti_alternatingTuple`, `Module.Basis.alternatingTuple_fin_top`: ordered `n`-tuples of basis vectors indexed by `Set.powersetCard I n`.
- `Module.Basis.alternatingElem`, `Module.Basis.alternatingElem_def`, `Module.Basis.alternatingMapLinearEquiv_alternatingElem`, `Module.Basis.alternatingElem_apply`, `Module.Basis.alternatingElem_apply_repr`, `Module.Basis.alternatingElem_self`, `Module.Basis.alternatingElem_ne`, `Module.Basis.alternatingElem_apply_alternatingTuple`, `Module.Basis.alternatingElem_zero_apply`, `Module.Basis.alternatingElem_one_apply`, `Module.Basis.alternatingElem_one_ofSingleton_apply`, `Module.Basis.alternatingElem_fin_top`: elementary coordinate alternating `n`-forms, minor determinant formulas, biorthogonality, and degree `0`, `1`, and top-degree specializations.
- `Module.Basis.alternatingMap_apply_eq_finsuppSum`, `Module.Basis.alternatingMap_apply_eq_finsuppSum_alternatingElem`, `Module.Basis.ext_alternatingTuple`, `Module.Basis.ext_alternatingTuple_of_eq`, `Module.Basis.alternatingMap_apply_eq_sum_alternatingElem`, `Module.Basis.alternatingMap_apply_eq_sum_det`, `Module.Basis.eq_sum_alternatingElem_smulRight`: Grassmann–Cauchy–Binet minor expansions and ordered-tuple extensionality for vector-valued alternating maps.
- `Module.Basis.alternatingMapCoordEquiv`, `Module.Basis.alternatingMapCoordEquiv_def`, `Module.Basis.alternatingMapCoordEquiv_apply`, `Module.Basis.alternatingMapCoordEquiv_symm_apply`, `Module.Basis.alternatingMapCoordEquiv_compAlternatingMap`, `Module.Basis.alternatingMapBasis`, `Module.Basis.alternatingMapBasis_def`, `Module.Basis.alternatingMapBasis_apply`, `Module.Basis.alternatingMapBasis_repr_apply`, `Module.Basis.alternatingMapLinearEquiv_alternatingMapBasis`: coordinate isomorphism for vector-valued alternating maps and canonical basis of scalar alternating `n`-forms.
- `AlternatingMap.instModuleFree`, `AlternatingMap.instModuleFinite`, `Module.Basis.finrank_alternatingMap`, `Module.Basis.finrank_alternatingMap_vector`, `AlternatingMap.finrank_eq_choose`, `AlternatingMap.finrank_vector_eq_choose_mul`, `AlternatingMap.subsingleton_of_card_basis_lt`, `AlternatingMap.eq_zero_of_card_basis_lt`, `AlternatingMap.subsingleton_of_finrank_lt`, `AlternatingMap.eq_zero_of_finrank_lt`, `AlternatingMap.exists_alternatingElem_ne_zero`, `AlternatingMap.exists_alternatingMap_fin_three_top_and_vanish_four`: rank formulas, high-degree vanishing over semirings and commutative rings, and non-vacuity witnesses over `ℤ`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Algebra-valued exterior products and characteristic-free divided exterior powers

`PaperLib.LinearAlgebra.Alternating.DividedPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Alternating/DividedPower.lean) · 57 public theorems · 11 definitions · 1,059 lines

When the target module is an associative `R`-algebra `A`, specializing `AlternatingMap.pairedWedge` to the multiplication pairing `LinearMap.mul R A` endows `M [⋀^Fin k]→ₗ[R] A` with an associative, unital exterior product `AlternatingMap.wedge` and iterated exterior powers `AlternatingMap.wedgePow`. When `A` is a commutative `R`-algebra, `AlternatingMap.wedge` is Koszul graded-commutative, every `1`-form squares to zero without dividing by `2`, and every `2`-form `ω : M [⋀^Fin 2]→ₗ[R] A` admits characteristic-free divided exterior powers `AlternatingMap.dividedPow ω m : M [⋀^Fin (2 * m)]→ₗ[R] A` constructed inductively via `AlternatingMap.curryLeftSubmoduleEquiv` without any factorial invertibility assumptions.

**Main declarations**

- `AlternatingMap.wedge`, `AlternatingMap.wedge_def`, `AlternatingMap.wedgeBilin`, `AlternatingMap.wedgeBilin_apply`: exterior product of `A`-valued alternating maps over an associative `R`-algebra `A`, with `@[simp]` bilinearity, pullback, and `AlgHom` pushforward API.
- `AlternatingMap.unitForm`, `AlternatingMap.unitForm_def`, `AlternatingMap.unitForm_apply`, `AlternatingMap.wedgePow`, `AlternatingMap.wedgePow_zero`, `AlternatingMap.wedgePow_succ`, `AlternatingMap.wedgePow_one`: multiplicative unit `0`-form and iterated exterior powers.
- `AlternatingMap.unitForm_wedge`, `AlternatingMap.wedge_unitForm`, `AlternatingMap.wedge_assoc`, `AlternatingMap.wedge_comm`, `AlternatingMap.wedge_self_one`: unitality, associativity, Koszul graded commutativity over commutative algebras, and characteristic-free `α ∧ α = 0` on `1`-forms.
- `AlternatingMap.matrixTwoNoncommOneForm`, `AlternatingMap.matrixTwoNoncommOneForm_def`, `AlternatingMap.matrixTwoNoncommOneForm_apply`, `AlternatingMap.wedge_self_matrixTwoNoncommOneForm_apply`, `AlternatingMap.exists_one_form_wedge_self_ne_zero`: noncommutative `2 × 2` integer matrix witness showing that commutativity of `A` cannot be omitted in `wedge_self_one`.
- `AlternatingMap.dividedPow`, `AlternatingMap.dividedPow_zero`, `AlternatingMap.dividedPow_one`, `AlternatingMap.curryLeft_dividedPow_succ`, `AlternatingMap.dividedPow_succ_succ`: characteristic-free divided exterior powers `γ_m(ω)` of a `2`-form `ω` over a commutative `R`-algebra `A` and their interior-contraction recurrence `ι_x(γ_{m+1}(ω)) = (ι_x ω) ∧ γ_m(ω)`.
- `AlternatingMap.wedge_one_two_apply`, `AlternatingMap.dividedPow_two_apply`, `AlternatingMap.wedge_self_two`, `AlternatingMap.exists_dividedPow_two_ne_zero`, `AlternatingMap.exists_ne_zero_dividedPow_two_eq_zero`: explicit degree-`3` evaluation, four-argument Pfaffian formula for `γ_2(ω)`, `ω ∧ ω = 2 • γ_2(ω)`, and universal `[Nontrivial]` non-vacuity and degenerate-vanishing witnesses on `Fin 4 → R₀`.
- `AlternatingMap.dividedPow_add`, `AlternatingMap.dividedPow_add_antidiagonal`, `AlternatingMap.dividedPow_smul`, `AlternatingMap.dividedPow_smul_algebra`, `AlternatingMap.dividedPow_zero_form_succ`, `AlternatingMap.dividedPow_compLinearMap`, `AlternatingMap.algHom_compAlternatingMap_dividedPow`: divided-power binomial expansion, scalar homogeneity, pullback naturality, and `AlgHom` functoriality.
- `AlternatingMap.wedge_dividedPow`, `AlternatingMap.wedgePow_two_eq_factorial_smul_dividedPow`: divided-power multiplication law `γ_p(ω) ∧ γ_q(ω) = C(p + q, p) • γ_{p+q}(ω)` and factorial comparison `ω^{∧ m} = m! • γ_m(ω)`.
- `LinearMap.alternatingDerivation_dividedPow_succ`, `AlternatingMap.charTwoSymplecticTwoForm`, `AlternatingMap.exists_char_two_wedgePow_eq_zero_and_dividedPow_ne_zero`: endomorphism derivation chain rule `D_f(γ_{m+1}(ω)) = (D_f ω) ∧ γ_m(ω)` and characteristic-`2` separation witness on `Fin 4 → ZMod 2` where `ω^{∧ 2} = 0` while `γ_2(ω) ≠ 0`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Berthelot & Ogus 2015](https://doi.org/10.1515/9781400867318), *Notes on Crystalline Cohomology*; [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynomes et lois formelles en théorie des modules*


### Double Forms and Symmetric Double Two-Forms

`PaperLib.LinearAlgebra.Alternating.DoubleForm.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Alternating/DoubleForm/Basic.lean) · 48 public theorems · 15 definitions · 969 lines

Algebraic foundations for $(p, q)$-double forms `DoubleForm R M p q` (alternating $p$-forms valued in alternating $q$-forms), pullbacks along linear maps, the submodule `SymDoubleTwoForm R M` of symmetric double $2$-forms ($\omega(u, v) = \omega(v, u)$), its equivalent 4-tensor symmetry characterization `SymDoubleTwoForm.fourLinearSymmSubmodule`, the symmetric tensor product $\alpha \odot \beta = \alpha \otimes \beta + \beta \otimes \alpha$, and the canonical linear isomorphism with `Sym[R]^2(M [⋀^Fin 2]→ₗ[R] R)` when $2$ is invertible on finite free modules.

**Main definitions**

- `PaperLib.DoubleForm`: alternating $p$-forms on $M$ valued in alternating $q$-forms on $M$.
- `PaperLib.DoubleForm.pullback`: functorial pullback of $(p, q)$-double forms along linear maps.
- `PaperLib.SymDoubleTwoForm`: submodule of symmetric double $2$-forms $\Lambda^{2,2}_{\mathrm{sym}}(M)$.
- `PaperLib.SymDoubleTwoForm.eval4`, `PaperLib.SymDoubleTwoForm.fourLinearSymmSubmodule`, `PaperLib.SymDoubleTwoForm.equivFourLinearSymm`: four-vector evaluation and 4-tensor isomorphism.
- `PaperLib.SymDoubleTwoForm.symProd`, `PaperLib.SymDoubleTwoForm.symProdBilin`: symmetric product $\alpha \odot \beta = \alpha \otimes \beta + \beta \otimes \alpha$ on $\Lambda^2(M)$.
- `PaperLib.SymDoubleTwoForm.ofSymPower`, `PaperLib.SymDoubleTwoForm.symPowerEquiv`: universal lift from `Sym[R]^2(M [⋀^Fin 2]→ₗ[R] R)` and linear equivalence when `2` is invertible on finite free modules.

**Main results**

- `PaperLib.SymDoubleTwoForm.equivFourLinearSymm`: canonical linear equivalence with symmetric alternating 4-multilinear forms.
- `PaperLib.SymDoubleTwoForm.symPowerEquiv`: isomorphism with `Sym[R]^2(M [⋀^Fin 2]→ₗ[R] R)` when `2` is invertible on finite free modules.
- `PaperLib.SymDoubleTwoForm.exists_symProd_ne_zero`, `PaperLib.SymDoubleTwoForm.exists_notMem_symDoubleTwoForm`, `PaperLib.SymDoubleTwoForm.exists_symDoubleTwoForm_zmod_two_not_in_range_ofSymPower`: non-vacuity, asymmetry separation, and characteristic-$2$ sharpness results.

**Literature-linked results**

- *theorem, close match* — Pair-exchange and skew-symmetry laws for symmetric double 2-forms, commutativity and pullback naturality of α ⊙ β, and linear equivalence with the second symmetric power of 2-forms. (5 declarations; Kulkarni 1972; Gray 1970; Besse 1987)

**Sources**: [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Kulkarni 1972](https://doi.org/10.1007/bf01429873), *On the Bianchi identities*; [Gray 1970](https://doi.org/10.1007/bf01350854), *Some relations between curvature and characteristic classes*


### Exterior Wedge Map, Natural Inclusion, and Algebraic Bianchi Decomposition

`PaperLib.LinearAlgebra.Alternating.DoubleForm.Bianchi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Alternating/DoubleForm/Bianchi.lean) · 28 public theorems · 9 definitions · 806 lines

Develops the characteristic-free exterior wedge map `PaperLib.SymDoubleTwoForm.wedge : SymDoubleTwoForm R M →ₗ[R] (M [⋀^Fin 4]→ₗ[R] R)`, its kernel `PaperLib.SymDoubleTwoForm.bianchiSubmodule R M` (symmetric double `2`-forms satisfying the algebraic Bianchi identity), the natural inclusion `PaperLib.SymDoubleTwoForm.incl : (M [⋀^Fin 4]→ₗ[R] R) →ₗ[R] SymDoubleTwoForm R M`, the identity `wedge (incl η) = (3 : R) • η`, the `24`-term expansion of `incl (α₁ ∧ α₂ ∧ α₃ ∧ α₄)` into three symmetric products, the split direct-sum decomposition `SymDoubleTwoForm R M = bianchiSubmodule R M ⊕ range (incl R M)` when `3` is invertible, exact polynomial rank formulas when `2` and `3` are invertible on finite free modules, and nontrivial examples in dimension `4` together with a characteristic-`3` sharpness counterexample.

**Main definitions**

- `PaperLib.SymDoubleTwoForm.wedge`: exterior wedge map $\wedge \colon \Lambda^{2,2}_{\mathrm{sym}}(M) \to \Lambda^4(M)$ defined via the Bianchi cyclic sum.
- `PaperLib.SymDoubleTwoForm.bianchiSubmodule`: submodule $\Lambda^{2,2}_0(M) = \ker(\wedge)$ of forms satisfying the algebraic Bianchi identity.
- `PaperLib.SymDoubleTwoForm.incl`: natural inclusion $i \colon \Lambda^4(M) \hookrightarrow \Lambda^{2,2}_{\mathrm{sym}}(M)$.
- `PaperLib.SymDoubleTwoForm.decompEquiv`: canonical direct-sum isomorphism when `3` is invertible.

**Main results**

- `PaperLib.SymDoubleTwoForm.wedge_symProd`: compatibility $\wedge(\alpha \odot \beta) = \alpha \wedge \beta$ with `AlternatingMap.pairedWedge`.
- `PaperLib.SymDoubleTwoForm.wedge_incl`, `PaperLib.SymDoubleTwoForm.incl_wedge_four`: the $3$-fold splitting law $\wedge(i(\eta)) = 3\eta$ and the three-term symmetric product decomposition of $i(\alpha_1 \wedge \alpha_2 \wedge \alpha_3 \wedge \alpha_4)$.
- `PaperLib.SymDoubleTwoForm.wedge_surjective`, `PaperLib.SymDoubleTwoForm.isCompl_bianchiSubmodule_range_incl`: surjectivity of $\wedge$ and direct-sum decomposition $\Lambda^{2,2}_{\mathrm{sym}}(M) = \Lambda^{2,2}_0(M) \oplus \mathrm{im}(i)$ when `3` is invertible.
- `PaperLib.SymDoubleTwoForm.finrank_symDoubleTwoForm`, `PaperLib.SymDoubleTwoForm.finrank_bianchiSubmodule`: exact rank formulas $\frac{1}{8}n(n-1)(n^2-n+2)$ and $\frac{1}{12}n^2(n+1)(n-1)$.
- `PaperLib.SymDoubleTwoForm.exists_bianchiSubmodule_ne_zero_fin_four`, `PaperLib.SymDoubleTwoForm.exists_incl_mem_bianchiSubmodule_zmod_three`: nontrivial rank-`4` Bianchi result and characteristic-`3` sharpness result.

**Literature-linked results**

- *theorem, exact match* — Compatibility ∧(α ⊙ β) = α ∧ β, three-fold section identity ∧(i(η)) = 3η, algebraic Bianchi splitting Sym²(Λ² M) = ker(∧) ⊕ Λ⁴ M when 3 is invertible, and exact rank formula n²(n² - 1)/12. (6 declarations; Kulkarni 1972; Gray 1970; Besse 1987)

**Sources**: [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Kulkarni 1972](https://doi.org/10.1007/bf01429873), *On the Bianchi identities*; [Gray 1970](https://doi.org/10.1007/bf01350854), *Some relations between curvature and characteristic classes*


### Jordan-Kronecker Canonical Blocks, Block-Sum Pencils, and Invariants

`PaperLib.LinearAlgebra.Alternating.JordanKronecker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Alternating/JordanKronecker.lean) · 58 public theorems · 21 definitions · 771 lines

Given a commutative ring or field `K`, this module develops the block-level canonical models, simultaneous congruence equivalence, combinatorial invariants, and block matrix-vector / kernel-splitting infrastructure for pairs of alternating bilinear forms `(A, B)`:

- **Elementary Jordan-Kronecker blocks (`LinearMap.BilinForm.SkewPencilBlock`)**: odd-dimensional Kronecker blocks of dimension `2m + 1` and even-dimensional finite or infinite skew-Jordan blocks of dimension `2(r + 1)`, with skew-symmetric zero-diagonal matrices `matA` and `matB`, explicit block-row formulas (`kronecker_mulVec_first`, `kronecker_mulVec_last`), and the auxiliary `jordanPairMatrix` normal form (`linearComb_jordanFinite_eq`, `linearComb_jordanInfty_eq`, `jordanPairMatrix_mulVec_upper`, `jordanPairMatrix_mulVec_lower`).
- **Canonical block-sum alternating pencils (`LinearMap.BilinForm.SkewPencilCarrier`, `LinearMap.BilinForm.canonicalPencilA`, `LinearMap.BilinForm.canonicalPencilB`)**: orthogonal block sums `∀ i : Fin blocks.length, Fin (blocks.get i).dim → K` over any commutative ring `K`, together with coordinatewise kernel splitting (`linearComb_canonicalPencil_add_eq_zero_iff`, `mem_ker_linearComb_canonicalPencil_iff`, `kerCanonicalPencilEquiv`).
- **Simultaneous congruence (`LinearMap.BilinForm.SkewPencilEquiv`) and combinatorial invariants (`LinearMap.BilinForm.JordanKroneckerInvariants`, `LinearMap.BilinForm.jordanKroneckerInvariantsOfBlocks`)**: kernel-dimension invariance and extraction of odd Kronecker block sizes and unlabeled projective Segre multisets.

**Main declarations**

- `LinearMap.BilinForm.SkewPencilBlock`, `LinearMap.BilinForm.SkewPencilBlock.jordanPairMatrix`, `LinearMap.BilinForm.SkewPencilCarrier`, `LinearMap.BilinForm.canonicalPencilA`, `LinearMap.BilinForm.canonicalPencilB`, `LinearMap.BilinForm.isAlt_canonicalPencilA`, `LinearMap.BilinForm.isAlt_canonicalPencilB`, `LinearMap.BilinForm.kerCanonicalPencilEquiv`.
- `LinearMap.BilinForm.SkewPencilEquiv`, `LinearMap.BilinForm.JordanKroneckerInvariants`, `LinearMap.BilinForm.jordanKroneckerInvariantsOfBlocks`, `LinearMap.BilinForm.jordanSegre_eq_zero_iff`, `LinearMap.BilinForm.sum_kroneckerSizes_add_sum_jordanSegre`, `LinearMap.BilinForm.card_kroneckerSizes_eq_sum_ite`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Thompson 1991](https://doi.org/10.1016/0024-3795(91)90238-r), *Pencils of complex and real symmetric and skew matrices*; [Bolsinov & Zhang 2016](https://doi.org/10.1007/s00031-015-9353-6), *Jordan–Kronecker invariants of finite-dimensional Lie algebras*


### Pure Kronecker Decomposition of Constant-Corank Alternating Pencils

`PaperLib.LinearAlgebra.Alternating.KroneckerPencil` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Alternating/KroneckerPencil.lean) · 1 public theorems · 0 definitions · 1,170 lines

Over an algebraically closed field `K`, an alternating bilinear pencil `(A, B)` on a finite-dimensional vector space `V` whose linear combinations `μ • A + lam • B` for all `(μ, lam) ≠ (0, 0)` have constant kernel dimension `r` decomposes purely into `r` Kronecker blocks (`exists_pureKronecker_of_const_finrank_ker`).

**Main results**

- `PaperLib.KroneckerPencil.exists_pureKronecker_of_const_finrank_ker`: constant corank across the projective line `ℙ¹(K)` implies simultaneous equivalence to a canonical pure Kronecker pencil.

**Literature-linked results**

- *theorem, exact match* — Proves that any alternating bilinear pencil over an algebraically closed field whose linear combinations have constant corank across P^1(K) is simultaneously equivalent to a pure Kronecker block pencil. (1 declaration; Thompson 1991; Bolsinov & Zhang 2016)

**Sources**: [Thompson 1991](https://doi.org/10.1016/0024-3795(91)90238-r), *Pencils of complex and real symmetric and skew matrices*; [Bolsinov & Zhang 2016](https://doi.org/10.1007/s00031-015-9353-6), *Jordan–Kronecker invariants of finite-dimensional Lie algebras*


### Splitting and Block-Equation Solvers for Kronecker Alternating Pencils

`PaperLib.LinearAlgebra.Alternating.KroneckerPencilSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Alternating/KroneckerPencilSplitting.lean) · 10 public theorems · 1 definitions · 1,448 lines

This module provides the algebraic building blocks for decomposing constant-corank alternating bilinear pencils into canonical Kronecker blocks:

- `LinearMap.BilinForm.skewPencilEquivCons`: prepending an orthogonal block to a canonical pencil equivalence.
- `LinearMap.BilinForm.finrank_eq_zero_of_ker_eq_bot`: triviality of a nondegenerate pencil over an algebraically closed field.
- `LinearMap.BilinForm.exists_nonzero_isPencilPolyKernel`: existence of a nonzero polynomial pencil kernel chain when every `1 • A + t • B` is degenerate over an infinite field.
- `LinearMap.BilinForm.kronecker_matA_apply`, `LinearMap.BilinForm.kronecker_matB_apply`, and `LinearMap.BilinForm.exists_canonical_kronecker_solution`: explicit closed-form solver for the coupled functional equations `B y_j - A y_{j+1} = ψ_j` on pure Kronecker pencils with block indices at least `m`.
- `LinearMap.BilinForm.exists_isotropic_shift_coeffs`: explicit closed-form solver for the coupled skew-symmetric shift equations `c i j - c j i = α i j`, `c i (j + 1) - c j (i + 1) = β i j`.
- `LinearMap.BilinForm.exists_dual_vectors_of_linearIndependent`: existence of dual vectors for linearly independent linear functionals.

**Public declarations** (extracted from source; the module docstring lists none)

`isAlt_swap`, `skewPencilEquivCons`, `finrank_eq_zero_of_ker_eq_bot`, `exists_nonzero_isPencilPolyKernel`, `kronecker_matA_apply`, `kronecker_matB_apply`, `exists_canonical_kronecker_solution`, `exists_isotropic_shift_coeffs`, `exists_dual_vectors_of_linearIndependent`, `step_m_zero`, `step_m_pos_assemble`

**Sources**: [Thompson 1991](https://doi.org/10.1016/0024-3795(91)90238-r), *Pencils of complex and real symmetric and skew matrices*; [Bolsinov & Zhang 2016](https://doi.org/10.1007/s00031-015-9353-6), *Jordan–Kronecker invariants of finite-dimensional Lie algebras*


### Polynomial Pencil Kernel Chains and Uniqueness of Kronecker Indices

`PaperLib.LinearAlgebra.Alternating.PencilPolyKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Alternating/PencilPolyKernel.lean) · 13 public theorems · 5 definitions · 682 lines

Given a commutative semiring, commutative ring, or field `K`, this module formalizes polynomial pencil kernel chains `(A + λ B)(∑_{n=0}^d λ^n c_n) = 0` (`IsPencilPolyKernel`, `pencilPolyKernelSubmodule`), proving vanishing on Jordan blocks, support/degree bounds on Kronecker blocks, the Bolsinov-Zhang degree-matching theorem, uniqueness of `kroneckerSizes` under `SkewPencilEquiv`, and concrete non-equivalence witnesses under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`IsPencilPolyKernel`, `isPencilPolyKernel_iff`, `SkewPencilEquiv.isPencilPolyKernel_comp_iff`, `IsPencilPolyKernel.eq_zero_of_not_isKronecker`, `IsPencilPolyKernel.kronecker_zero_eq_smul_and_le`, `exists_equiv_halfIndex_le_of_isPencilPolyKernel`, `kroneckerSizes_eq_of_isPencilPolyKernel_sum_eq`, `kroneckerSizes_eq_of_isPencilPolyKernel_finrank_eq`, `pencilPolyKernelSubmodule`, `mem_pencilPolyKernelSubmodule_iff`, `SkewPencilEquiv.finrank_pencilPolyKernelSubmodule_eq`, `finrank_pencilPolyKernelSubmodule_canonicalPencil`, `kroneckerSizes_eq_of_skewPencilEquiv`, `not_nonempty_skewPencilEquiv_kronecker_one_three_zeros`, `not_nonempty_skewPencilEquiv_jordanFinite_two_zeros`

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Bolsinov & Zhang 2016](https://doi.org/10.1007/s00031-015-9353-6), *Jordan–Kronecker invariants of finite-dimensional Lie algebras*; [Thompson 1991](https://doi.org/10.1016/0024-3795(91)90238-r), *Pencils of complex and real symmetric and skew matrices*


### Cauchy Radicals, Nondegeneracy, and Conormal Quotient Descent for Alternating Maps

`PaperLib.LinearAlgebra.Alternating.Radical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Alternating/Radical.lean) · 77 public theorems · 12 definitions · 906 lines

Given a commutative semiring `R`, `R`-modules `M` and `N`, and an index type `ι`, this module develops bundled degree-one and interior-product uncurrying equivalences, the Cauchy radical submodule and nondegeneracy predicate of an alternating map `f : M [⋀^ι]→ₗ[R] N` built directly on `PaperLib.LinearAlgebra.Multilinear.Radical`, vector-valued conormal submodules with their Galois connection to joint radicals, and universal quotient descent along conormal submodules.

**Main declarations**

- `AlternatingMap.ofSubsingletonLinearEquiv`, `AlternatingMap.toMultilinearMap_ofSubsingletonLinearEquiv`, `AlternatingMap.curryLeftZeroLinearEquiv`: `S`-linear equivalences between linear maps `M →ₗ[R] N` and alternating maps indexed by a subsingleton type or `Fin 1`, together with the Mathlib bridge to `MultilinearMap.ofSubsingletonₗ`.
- `AlternatingMap.squareZeroCurrySubmodule`, `AlternatingMap.curryLeftSubmoduleEquiv`: the `S`-submodule of square-zero interior-product families and its `S`-linear equivalence with `M [⋀^Fin (n + 2)]→ₗ[R] N`.
- `AlternatingMap.exists_mem_squareZeroCurrySubmodule_ne_zero`, `AlternatingMap.exists_notMem_squareZeroCurrySubmodule`: non-vacuity and non-tautology witnesses for `AlternatingMap.squareZeroCurrySubmodule` on `ℤ × ℤ`.
- `AlternatingMap.radical`, `AlternatingMap.radical_eq_iInf_slotRadical`, `AlternatingMap.slotRadical_toMultilinearMap_eq_radical`, `AlternatingMap.radical_eq_ker_curryLeft`, `AlternatingMap.mem_radical_fin_succ_iff`, `AlternatingMap.map_add_mem_radical`: Cauchy radical submodule unified onto `MultilinearMap.slotRadical`, its interior-product kernel characterization, and finite-index translation invariance.
- `AlternatingMap.IsNondegenerate`, `AlternatingMap.isNondegenerate_iff_toMultilinearMap`, `AlternatingMap.isNondegenerate_of_isEmpty_iff`, `AlternatingMap.isNondegenerate_fin_two_iff_toBilinMap_nondegenerate`, `AlternatingMap.isNondegenerate_fin_two_iff_toBilinMap_separatingLeft`, `AlternatingMap.isNondegenerate_fin_two_iff_toBilinMap_separatingRight`, `AlternatingMap.isNondegenerate_compAlternatingMap_of_injective`, `AlternatingMap.isNondegenerate_alternatingMapCongrRight_iff`, `AlternatingMap.isNondegenerate_neg`, `AlternatingMap.isNondegenerate_fin_succ_iff_curryLeft_injective`, `AlternatingMap.isNondegenerate_topDegree_iff_ne_zero`: nondegeneracy predicate, unification with `MultilinearMap.IsNondegenerate` and Mathlib's `LinearMap.Nondegenerate` / `LinearMap.SeparatingLeft` / `LinearMap.SeparatingRight`, invariance under negation and injective or equivalent codomain maps, injectivity of `curryLeft`, and the top-degree dichotomy over fields.
- `AlternatingMap.exists_isNondegenerate_fin_two`, `AlternatingMap.exists_not_isNondegenerate_ne_zero`: non-vacuity and non-tautology witnesses for `AlternatingMap.IsNondegenerate` on `ℤ × ℤ` and `ℤ × ℤ × ℤ`.
- `AlternatingMap.conormalSubmodule`, `AlternatingMap.conormalSubmodule_eq_comap`, `AlternatingMap.conormalSubmodule_self_eq_conormalForms`, `AlternatingMap.jointRadical`, `AlternatingMap.jointRadical_eq_iInf_jointSlotRadical`, `AlternatingMap.galoisConnection_conormalSubmodule`: vector-valued conormal submodules unified onto `MultilinearMap.conormalSubmodule`, bridge to `Submodule.conormalForms`, joint radical, and Galois connection.
- `AlternatingMap.liftQ`, `AlternatingMap.conormalSubmoduleEquiv`, `AlternatingMap.coe_conormalSubmoduleEquiv_self_eq_conormalFormsEquiv`, `AlternatingMap.radical_liftQ`, `AlternatingMap.comap_mkQ_radical_liftQ`, `AlternatingMap.isNondegenerate_liftQ_iff`, `AlternatingMap.isNondegenerate_liftQ_radical`: quotient descent of conormal alternating maps, conormal submodule equivalence with its scalar bridge to `Submodule.conormalFormsEquiv`, radical correspondence, and nondegeneracy modulo the radical.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Scalar Kernel Dimensions of Canonical Skew-Symmetric Pencils

`PaperLib.LinearAlgebra.Alternating.SkewPencilKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Alternating/SkewPencilKernel.lean) · 6 public theorems · 0 definitions · 448 lines

Given a field `K` and a block list `blocks : List (SkewPencilBlock K)`, this module proves the scalar kernel-dimension bounds and generic rank formulas for linear combinations `μ • canonicalPencilA blocks + λ • canonicalPencilB blocks`, together with simultaneous congruence (`SkewPencilEquiv`) transport corollaries:

- `LinearMap.BilinForm.card_kroneckerSizes_le_finrank_ker`: the kernel dimension at every `(μ, λ)` is at least the number of Kronecker blocks.
- `LinearMap.BilinForm.finrank_ker_canonicalPencil_of_all_isKronecker`: when every block is Kronecker and `(μ, λ) ≠ (0, 0)`, the kernel dimension equals `blocks.length`.
- `LinearMap.BilinForm.exists_ne_zero_finrank_ker_ge_add_two_of_not_all_isKronecker`: if at least one block is a Jordan block, some `(μ, λ) ≠ (0, 0)` raises the kernel dimension by at least `2` above the Kronecker count.
- `LinearMap.BilinForm.exists_finrank_ker_eq_card_kroneckerSizes`: over an infinite field `K`, a generic scalar `λ` makes the kernel dimension equal to the exact Kronecker count.
- `LinearMap.BilinForm.finrank_ker_linearComb_eq_of_skewPencilEquiv_all_isKronecker` and `LinearMap.BilinForm.exists_ne_zero_card_add_two_le_finrank_ker_of_skewPencilEquiv`: transport versions for any pair `(A, B)` simultaneously equivalent to `blocks`.

**Public declarations** (extracted from source; the module docstring lists none)

`card_kroneckerSizes_le_finrank_ker`, `finrank_ker_canonicalPencil_of_all_isKronecker`, `exists_ne_zero_finrank_ker_ge_add_two_of_not_all_isKronecker`, `exists_finrank_ker_eq_card_kroneckerSizes`, `finrank_ker_linearComb_eq_of_skewPencilEquiv_all_isKronecker`, `exists_ne_zero_card_add_two_le_finrank_ker_of_skewPencilEquiv`

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Thompson 1991](https://doi.org/10.1016/0024-3795(91)90238-r), *Pencils of complex and real symmetric and skew matrices*; [Bolsinov & Zhang 2016](https://doi.org/10.1007/s00031-015-9353-6), *Jordan–Kronecker invariants of finite-dimensional Lie algebras*


### Characteristic-free paired wedge products and Cartan calculus for alternating maps

`PaperLib.LinearAlgebra.Alternating.Wedge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Alternating/Wedge.lean) · 44 public theorems · 10 definitions · 1,042 lines

Given a commutative semiring `R`, an `R`-module `M`, target `R`-modules `N₁`, `N₂`, `N₃` whose underlying additive monoids are abelian groups, and an `R`-bilinear pairing `B : N₁ →ₗ[R] N₂ →ₗ[R] N₃`, this module constructs the characteristic-free paired wedge `AlternatingMap.pairedWedge B φ ψ : M [⋀^Fin (k + l)]→ₗ[R] N₃` of `φ : M [⋀^Fin k]→ₗ[R] N₁` and `ψ : M [⋀^Fin l]→ₗ[R] N₂` by reindexing `φ.domCoprod ψ` along `finSumFinEquiv` and applying `TensorProduct.lift B`. Summing over `Equiv.Perm.ModSumCongr (Fin k) (Fin l)` avoids dividing by `k! l!`, requiring no factorial invertibility in `R`.

**Main declarations**

- `AlternatingMap.pairedWedge`, `AlternatingMap.pairedWedge_def`, `AlternatingMap.pairedWedgeBilin`, `AlternatingMap.pairedWedgeBilin_apply`: paired wedge product on `Fin k` and `Fin l` along `B` and its `R`-bilinear bundling, with `@[simp]` linearity API.
- `AlternatingMap.pairedWedge_compLinearMap`, `AlternatingMap.compAlternatingMap_pairedWedge`: pullback functoriality and intertwining coefficient naturality.
- `AlternatingMap.pairedWedge_alternatization`, `AlternatingMap.nsmul_factorial_pairedWedge_eq_alternatization`, `AlternatingMap.nsmul_factorial_pairedWedge_apply`: alternatization bridges and factorial-scaled full permutation sum formula.
- `AlternatingMap.pairedWedge_zero_deg_right`, `AlternatingMap.pairedWedge_zero_deg_right_apply`, `AlternatingMap.pairedWedge_zero_deg_left`, `AlternatingMap.pairedWedge_zero_deg_left_apply`, `AlternatingMap.pairedWedge_one_one_apply`: low-degree evaluation formulas.
- `AlternatingMap.curryLeft_pairedWedge`, `AlternatingMap.curryLeft_pairedWedge_zero_right`, `AlternatingMap.curryLeft_pairedWedge_zero_left`: interior-product graded Leibniz antiderivation.
- `AlternatingMap.curryLeft_domDomCongr_finCongr`, `AlternatingMap.domDomCongr_finCongr_trans`, `AlternatingMap.pairedWedge_domDomCongr_finCongr_left`, `AlternatingMap.pairedWedge_domDomCongr_finCongr_right`: `finCongr` domain-reindexing compatibility lemmas for `curryLeft`, iterated `domDomCongr`, and `pairedWedge`.
- `AlternatingMap.pairedWedge_flip`, `AlternatingMap.pairedWedge_flip_apply`, `AlternatingMap.pairedWedge_comm_of_symm`, `AlternatingMap.pairedWedge_anticomm_of_skew`: Koszul graded flip, commutativity, and anticommutativity laws.
- `AlternatingMap.pairedWedge_assoc`, `AlternatingMap.pairedWedge_assoc_apply`: associativity of iterated paired wedge products.
- `LinearMap.alternatingDerivation_pairedWedge`, `AlternatingMap.lie_pairedWedge`: degree-zero Leibniz derivation rules for endomorphism derivations and Lie algebra actions.
- `AlternatingMap.exists_pairedWedge_ne_zero`, `AlternatingMap.exists_pairedWedge_not_comm`: non-vacuity and non-commutativity witnesses on `ℤ × ℤ`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


