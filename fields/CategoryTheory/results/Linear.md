# Linear

Area `PaperLib.CategoryTheory.Linear` of DeepMind's PaperLib: 19 modules, 731 public theorems, 178 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelianKernelCokerSilo/KernelCokernelExactness` | 54 | Abelian Kernel–Cokernel Composition Unification and Point-Like Endomorphisms |
| `Adjunction` | 9 | Linear Adjunctions and Hom-Module Isomorphisms |
| `CategoryAlgebra` | 65 | Category Algebras |
| `FreeLinearCategory` | 42 | Free Linear Categories |
| `FreeLinearLift` | 21 | Universal Lifts and Opposite Equivalences for Free Linear Categories |
| `Graded/Basic` | 49 | Internally Graded Linear Categories, Graded Linear Functors, and Isomorphism Rigidity |
| `Graded/Coproduct` | 27 | Disjoint Coproducts of Graded Linear Quivers and Object-Injectivity Witnesses |
| `Graded/PathCochain` | 57 | Path Cochains, Gerstenhaber Brackets, and Maurer–Cartan Elements on Graded Linear Quivers |
| `Graded/QuiverHom` | 59 | Morphisms of Graded Linear Quivers and Total-Module Intertwiners |
| `Graded/ShiftClosure` | 47 | Graded Endomorphism Algebras, Quiver Bridges, and Formal Shift Closures |
| `GradedObject/SupportHom` | 27 | Finite-Support Homomorphism Modules, Rank Additivity, and Infinite-Support Sharpness |
| `GroupoidAlgebra` | 23 | Functoriality of Category Algebras and Locally Trivial Groupoid Algebras |
| `HomCongr` | 55 | Linear Hom-Module Equivalences, Functor Endomorphism Algebras, and Binary Biproducts |
| `PeirceCategory` | 27 | Peirce Decompositions and Linear Categories of Projective Ideals |
| `Prod` | 24 | Componentwise Linear Structures on Product Categories |
| `RelationEnvelope/Basic` | 36 | Linear Relation Categories, Excess-Dimension Cocycle, and Skeletal Equivalence |
| `RelationEnvelope/DegreeOne` | 20 | Degree-One Artin–Wedderburn Decomposition and Sharpness at Critical Parameter $t = 1$ |
| `RelationEnvelope/KnopSemisimplicity` | 18 | Additive and Karoubi Relation Envelopes and Knop's Semisimplicity Theorem |
| `ScalarEndomorphism` | 71 | Scalar Endomorphisms and Simplicity Criteria in Linear Categories |

### Abelian Kernel–Cokernel Composition Unification and Point-Like Endomorphisms

`PaperLib.CategoryTheory.Linear.AbelianKernelCokerSilo.KernelCokernelExactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Linear/AbelianKernelCokerSilo/KernelCokernelExactness.lean) · 54 public theorems · 8 definitions · 1,106 lines

Under standard Lean axioms, this module unifies the six-term kernel–cokernel composition exact sequence in an abelian category `C` (`PaperLib.CategoryTheory.Abelian.kernelCompι`, `kernelCompMap`, `kernelToCokernel`, `cokernelCompMap`, `cokernelCompπ`) with isomorphism-composition invariance, naturality under commutative squares, and the structure of endomorphism rings of heart-level point-like objects `E` (`IsPointLike k ((DerivedCategory.singleFunctor A 0).obj E)`).

**Main definitions**

- **Canonical isomorphisms from zero composites and commutative squares**: `PaperLib.CategoryTheory.Linear.kernelIsoOfCompEqZero`, `PaperLib.CategoryTheory.Linear.cokernelIsoOfCompEqZero`, `PaperLib.CategoryTheory.Linear.kernelIsoOfCommSq`, `PaperLib.CategoryTheory.Linear.cokernelIsoOfCommSq`.
- **Heart-level point-like endomorphism algebra**: `PaperLib.CategoryTheory.Linear.heartPointLikeEndAlgEquiv`.
- **Non-split skyscraper self-extension over `ℚ[X]`**: `PaperLib.CategoryTheory.Linear.affineOriginSelfExtMid`, `PaperLib.CategoryTheory.Linear.affineOriginSelfExtIn`, `PaperLib.CategoryTheory.Linear.affineOriginSelfExtOut`.

**Main results**

- **Six-term exactness & short-exact specializations**: `PaperLib.CategoryTheory.Linear.kernelCompMap_kernelToCokernel_exact`, `PaperLib.CategoryTheory.Linear.shortExact_kernelCompIota_kernelCompMap_of_epi`, `PaperLib.CategoryTheory.Linear.shortExact_cokernelCompMap_cokernelCompPi_of_mono`, `PaperLib.CategoryTheory.Linear.kernelToCokernel_eq_zero_iff_epi_kernelCompMap`, `PaperLib.CategoryTheory.Linear.kernelToCokernel_eq_zero_iff_mono_cokernelCompMap`, `PaperLib.CategoryTheory.Linear.isIso_kernelToCokernel_iff_isZero_subquotients`, `PaperLib.CategoryTheory.Linear.kernelComp_exact_of_comp_eq_zero`.
- **Isomorphism-composition invariance & square naturality**: `PaperLib.CategoryTheory.Linear.kernelComp_iso_comp_invariance_simp`, `PaperLib.CategoryTheory.Linear.kernelComp_comp_iso_invariance`, `PaperLib.CategoryTheory.Linear.kernelCompIota_naturality_of_iso`, `PaperLib.CategoryTheory.Linear.kernelCompMap_naturality_of_iso`, `PaperLib.CategoryTheory.Linear.kernelToCokernel_naturality_of_iso`, `PaperLib.CategoryTheory.Linear.cokernelCompMap_naturality_of_iso`, `PaperLib.CategoryTheory.Linear.cokernelCompPi_naturality_of_iso`, `PaperLib.CategoryTheory.Linear.kernelComp_square_iso_comm`.
- **Heart-level point-like endomorphism rings**: `PaperLib.CategoryTheory.Linear.isPointLike_singleFunctor_zero_iff`, `PaperLib.CategoryTheory.Linear.heartPointLike_end_eq_zero_or_isIso`, `PaperLib.CategoryTheory.Linear.heartPointLike_indecomposable`, `PaperLib.CategoryTheory.Linear.heartPointLike_end_isIso_iff_ne_zero`, `PaperLib.CategoryTheory.Linear.heartPointLike_end_isZero_kernel_iff_ne_zero`, `PaperLib.CategoryTheory.Linear.heartPointLike_end_isZero_cokernel_iff_ne_zero`, `PaperLib.CategoryTheory.Linear.heartPointLike_end_isIso_iff_isZero_kernel_and_cokernel`.
- **Heart-level composition dichotomy**: `PaperLib.CategoryTheory.Linear.heartPointLike_end_sixTerm_nonzero`, `PaperLib.CategoryTheory.Linear.kernelToCokernel_zero_zero_isIso`, `PaperLib.CategoryTheory.Linear.heartPointLike_end_kernelToCokernel_zero_zero_isIso`, `PaperLib.CategoryTheory.Linear.heartPointLike_end_kernelToCokernel_isIso_iff`, `PaperLib.CategoryTheory.Linear.heartPointLike_end_subquotients_isZero_iff`, `PaperLib.CategoryTheory.Linear.heartPointLike_end_comp_exact_shortComplex_iff`.
- **Non-split self-extension & biproduct sharpness**: `PaperLib.CategoryTheory.Linear.affineOriginSelfExt_shortExact`, `PaperLib.CategoryTheory.Linear.affineOriginSelfExt_not_split`, `PaperLib.CategoryTheory.Linear.biproductSkyscraper_end_dichotomy_sharpness`.

**Literature-linked results**

- *theorem, close match* — Exactness of the kernel-cokernel comparison sequence for composable morphisms in an abelian category. (5 declarations; Weibel 1994)
- *theorem, close match* — Schur-type dichotomy (every endomorphism is zero or an isomorphism) and indecomposability for point-like objects, together with non-splitting of the tangent skyscraper self-extension. (4 declarations; Huybrechts 2006)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; Freyd 1964, *Abelian Categories: An Introduction to the Theory of Functors*


### Linear Adjunctions and Hom-Module Isomorphisms

`PaperLib.CategoryTheory.Linear.Adjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Linear/Adjunction.lean) · 9 public theorems · 1 definitions · 149 lines

Given an adjunction `adj : F ⊣ G` between `R`-linear preadditive categories `C` and `D` over a semiring `R`, this module establishes automatic transfer of `R`-linearity between adjoint functors and promotes the adjunction Hom-bijection `(F.obj X ⟶ Y) ≃ (X ⟶ G.obj Y)` to a natural `R`-linear isomorphism of morphism modules. All declarations compile `sorry`-free under standard Lean axioms.

**Main results**

- `PaperLib.CategoryTheory.Adjunction.right_adjoint_linear`: if `F` is additive and `R`-linear, then its right adjoint `G` is `R`-linear.
- `PaperLib.CategoryTheory.Adjunction.left_adjoint_linear`: if `G` is additive and `R`-linear, then its left adjoint `F` is `R`-linear.
- `PaperLib.CategoryTheory.Adjunction.homLinearEquiv`: the `R`-linear isomorphism `(F.obj X ⟶ Y) ≃ₗ[R] (X ⟶ G.obj Y)` induced by `adj : F ⊣ G` when `F` is additive and `R`-linear, together with `homLinearEquiv_def`, `homLinearEquiv_apply`, `homLinearEquiv_symm_apply`, and naturality lemmas in both arguments.

**Literature-linked results**

- *theorem, close match* — Automatic R-linearity of left and right adjoints between R-linear preadditive categories and naturality of the linear Hom-module adjunction isomorphism (Mac Lane 1971, Chapter IV). (8 declarations; Mac Lane 1971)

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*


### Category Algebras

`PaperLib.CategoryTheory.Linear.CategoryAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Linear/CategoryAlgebra.lean) · 65 public theorems · 14 definitions · 885 lines

Flags: 2 formalization caveats

For a category $\mathcal{C}$ and a semiring $k$, the *category algebra* $k\mathcal{C}$ (`CategoryTheory.CategoryAlgebra k C`) consists of finitely supported formal $k$-linear combinations of bundled morphisms in $\mathcal{C}$ (`CategoryTheory.CatMor C`), equipped with convolution multiplication in standard right-to-left functional composition order: for $v \colon Y \to Z$ and $u \colon X \to Y$, $$ (a [v]) \cdot (b [u]) = (a b) [u \gg v], $$ and the product of non-composable basis morphisms vanishes. Under this convention, left multiplication by the object idempotent $e_Y = [\mathrm{id}_Y]$ projects onto morphisms with target (codomain) $Y$, right multiplication by $e_X = [\mathrm{id}_X]$ projects onto morphisms with source (domain) $X$, the Peirce corner $e_Y (k\mathcal{C}) e_X$ is spanned by morphisms $X \to Y$, and for any monoid $M$ there is a canonical $k$-algebra isomorphism $k(\mathrm{SingleObj}\, M) \cong k[M]$ without opposite-monoid twisting.

**Main declarations**

- `CategoryTheory.CatMor`: morphisms in `C` bundled with their source and target objects, with extensionality (`CatMor.eq_of_eqToHom`) and sigma equivalence (`CatMor.equivSigma`).
- `CategoryTheory.CategoryAlgebra`: finitely supported `k`-linear combinations of `CatMor C`, with `AddCommMonoid`, `Module k`, `NonUnitalSemiring`, `NonUnitalRing`, `IsScalarTower`, `SMulCommClass`, linear induction (`CategoryAlgebra.induction_on`), and canonical `k`-basis `CategoryAlgebra.basis`.
- `CategoryTheory.CategoryAlgebra.idMor`: object idempotents $e_X = [\mathrm{id}_X]$, Peirce projection formulas `CategoryAlgebra.coeff_idMor_mul`, `CategoryAlgebra.coeff_mul_idMor`, and `CategoryAlgebra.coeff_idMor_mul_mul_idMor`, together with unital `Semiring`, `Ring`, `Algebra k`, and `CategoryAlgebra.completeOrthogonalIdempotents_idMor` when `[Fintype C]`.
- `CategoryTheory.CategoryAlgebra.singleObjRingEquiv` and `CategoryTheory.CategoryAlgebra.singleObjAlgEquiv`: canonical ring and `k`-algebra isomorphisms `CategoryAlgebra k (SingleObj M) ≃ₐ[k] MonoidAlgebra k M`.

**Literature-linked results**

- *theorem, exact match* — Convolution product rules in category algebras, complete system of orthogonal object idempotents summing to 1 when Ob(C) is finite, and specialization to monoid algebras. (8 declarations; Steinberg 2016)

**Sources**: [Webb 2016](https://doi.org/10.1017/cbo9781316677216), *A Course in Finite Group Representation Theory*; [Steinberg 2016](https://doi.org/10.1007/978-3-319-43932-7), *Representation Theory of Finite Monoids*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*


### Free Linear Categories

`PaperLib.CategoryTheory.Linear.FreeLinearCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Linear/FreeLinearCategory.lean) · 42 public theorems · 11 definitions · 599 lines

For a semiring (or ring, or commutative ring) `k` and a category `C`, this module constructs the free `k`-linear category `CategoryTheory.FreeLinear k C` (traditionally denoted $k[\mathcal{C}]$), whose objects are wrapped objects of `C` and whose morphism spaces `(X ⟶ Y)` are finitely supported formal `k`-linear combinations `(X.as ⟶ Y.as) →₀ k` of morphisms in `C`, composed by bilinear extension of categorical composition in `C`.

**Main declarations**

- `CategoryTheory.FreeLinear`, `CategoryTheory.FreeLinear.objEquiv`: objects of $k[\mathcal{C}]$ and canonical bijection with `C`.
- `CategoryTheory.FreeLinear.Hom`, `CategoryTheory.FreeLinear.Hom.coeffEquiv`, `CategoryTheory.FreeLinear.Hom.coeffAddEquiv`, `CategoryTheory.FreeLinear.Hom.coeffLinearEquiv`: morphism spaces of $k[\mathcal{C}]$ and equivalences with `(X.as ⟶ Y.as) →₀ k`.
- `CategoryTheory.FreeLinear.single`, `CategoryTheory.FreeLinear.id`, `CategoryTheory.FreeLinear.comp`, `CategoryTheory.FreeLinear.instCategory`, `CategoryTheory.FreeLinear.single_comp_single`: generator morphisms, bilinear composition, and `Category` instance.
- `CategoryTheory.FreeLinear.homBasis`, `CategoryTheory.FreeLinear.instModuleFreeHom`, `CategoryTheory.FreeLinear.instModuleFiniteHom`, `CategoryTheory.FreeLinear.finrank_hom`: canonical `k`-basis of `(X ⟶ Y)` indexed by `X.as ⟶ Y.as` and module rank formulas.
- `CategoryTheory.FreeLinear.embed`, `CategoryTheory.FreeLinear.instFaithfulEmbed`: canonical embedding functor `C ⥤ FreeLinear k C` and its faithfulness over nontrivial semirings.
- `CategoryTheory.FreeLinear.instPreadditive`, `CategoryTheory.FreeLinear.instLinear`: `Preadditive` and `Linear k` structures on `FreeLinear k C`.
- `CategoryTheory.FreeLinear.finrank_hom_discrete_bool_self`, `CategoryTheory.FreeLinear.finrank_hom_discrete_bool_true_false`: concrete rank witnesses on `FreeLinear k (Discrete Bool)`.

**Literature-linked results**

- *theorem, close match* — Basis and dimension properties of morphism spaces in the free k-linearization of a category. (3 declarations; Etingof, Gelaki, Nikshych & Ostrik 2015)

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*


### Universal Lifts and Opposite Equivalences for Free Linear Categories

`PaperLib.CategoryTheory.Linear.FreeLinearLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Linear/FreeLinearLift.lean) · 21 public theorems · 6 definitions · 596 lines

For a commutative ring `k`, a category `C`, and a `k`-linear category `D`, this module constructs the covariant and contravariant universal `k`-linear extensions out of `FreeLinear k C` and proves that a contravariant functor inducing a bijection on objects and a `k`-basis on every morphism space lifts to an equivalence of categories `(FreeLinear k C)ᵒᵖ ≌ D`.

**Main declarations**

- `CategoryTheory.FreeLinear.lift`, `CategoryTheory.FreeLinear.embed_comp_lift`, `CategoryTheory.FreeLinear.instAdditiveLift`, `CategoryTheory.FreeLinear.instLinearLift`, `CategoryTheory.FreeLinear.lift_unique`, `CategoryTheory.FreeLinear.lift_eq_of_embed_comp`, `CategoryTheory.FreeLinear.lift_embed`: covariant universal `k`-linear extension and uniqueness.
- `CategoryTheory.FreeLinear.liftOp`, `CategoryTheory.FreeLinear.instAdditiveLiftOp`, `CategoryTheory.FreeLinear.instLinearLiftOp`, `CategoryTheory.FreeLinear.opHomLinearEquiv`, `CategoryTheory.FreeLinear.liftOpHomLinearEquiv`, `CategoryTheory.FreeLinear.liftOp_map_bijective`: contravariant `k`-linear lift and hom-space linear equivalence.
- `CategoryTheory.FreeLinear.liftOpInverse`, `CategoryTheory.FreeLinear.instAdditiveLiftOpInverse`, `CategoryTheory.FreeLinear.instLinearLiftOpInverse`, `CategoryTheory.FreeLinear.liftOp_comp_liftOpInverse`, `CategoryTheory.FreeLinear.liftOpInverse_comp_liftOp`, `CategoryTheory.FreeLinear.liftOpEquiv`, `CategoryTheory.FreeLinear.liftOpEquiv_functor`, `CategoryTheory.FreeLinear.liftOpEquiv_inverse`, `CategoryTheory.FreeLinear.instAdditiveLiftOpEquivFunctor`, `CategoryTheory.FreeLinear.instLinearLiftOpEquivFunctor`, `CategoryTheory.FreeLinear.instAdditiveLiftOpEquivInverse`, `CategoryTheory.FreeLinear.instLinearLiftOpEquivInverse`: inverse functor and categorical equivalence `(FreeLinear k C)ᵒᵖ ≌ D`.

**Literature-linked results**

- *theorem, close match* — Universal property of the free k-linear category with respect to k-linear functors and compatibility with opposite categories. (4 declarations; Borceux 1994)

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*


### Internally Graded Linear Categories, Graded Linear Functors, and Isomorphism Rigidity

`PaperLib.CategoryTheory.Linear.Graded.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Linear/Graded/Basic.lean) · 49 public theorems · 8 definitions · 730 lines

An `R`-linear preadditive category `C` is internally `ι`-graded (`PaperLib.CategoryTheory.GradedLinear R ι C`) when each morphism `R`-module `X ⟶ Y` carries an internal direct-sum decomposition `TauCeti.InternalGrading R (X ⟶ Y) ι` whose degree-zero pieces contain all identity morphisms and whose pieces add degrees under categorical composition:

1. **Internally graded linear categories and graded linear functors**: homogeneous morphism pieces `GradedLinear.homPiece`, subtypes `GradedLinear.GrHom`, closure under negation and subtraction over arbitrary semirings `R` (deduced via `DirectSum.decompose` inside the ambient abelian group `X ⟶ Y`), homogeneity of `Linear.rightComp` and `Linear.leftComp`, the wide multiplicative degree-zero morphism property `GradedLinear.degreeZeroMorphismProperty`, and `Functor.IsGradedLinear` with degreewise linear maps `Functor.grHomLinearMap` and degree-zero natural-isomorphism transfer.
2. **Automatic homogeneity of categorical inverses and cancellative degree rigidity**: vanishing of off-cancelling homogeneous components of `e.inv` when `(p + ·)` is injective, zero-identity collapse when `p` admits no right additive inverse, degree-zero rigidity for `ℕ`-gradings on nonzero objects, automatic degree `-p` homogeneity of `e.inv` over additive groups, and conjugation linear equivalences `conjPieceLinearEquiv` and `conjPieceLinearEquivComm`.

**Main definitions**

- `PaperLib.CategoryTheory.GradedLinear`, `PaperLib.CategoryTheory.GradedLinear.homPiece`, `PaperLib.CategoryTheory.GradedLinear.GrHom`, `PaperLib.CategoryTheory.GradedLinear.instDecompositionHomPiece`, `PaperLib.CategoryTheory.GradedLinear.degreeZeroMorphismProperty`: internally `ι`-graded `R`-linear preadditive categories, homogeneous morphism submodules, subtypes, decomposition instances, and the degree-zero multiplicative morphism property.
- `PaperLib.CategoryTheory.Functor.IsGradedLinear`, `PaperLib.CategoryTheory.Functor.grHomLinearMap`: graded linear functors and induced `R`-linear maps on homogeneous morphism pieces.
- `PaperLib.CategoryTheory.conjPieceLinearEquiv`, `PaperLib.CategoryTheory.conjPieceLinearEquivComm`: conjugation `R`-linear equivalences on homogeneous endomorphism pieces along homogeneous isomorphisms.

**Main results**

- `PaperLib.CategoryTheory.GradedLinear.neg_mem_homPiece`, `PaperLib.CategoryTheory.GradedLinear.sub_mem_homPiece`, `PaperLib.CategoryTheory.GradedLinear.zsmul_mem_homPiece`, `PaperLib.CategoryTheory.GradedLinear.npow_asHom_mem_homPiece`: additive group, `ℤ`-action, and endomorphism power closure of homogeneous morphism pieces over general semirings and monoids.
- `PaperLib.CategoryTheory.isHomogeneous_rightComp`, `PaperLib.CategoryTheory.isHomogeneous_leftComp`: homogeneity of categorical postcomposition and precomposition linear maps.
- `PaperLib.CategoryTheory.Functor.isGradedLinear_iff_isHomogeneous_mapLinearMap`, `PaperLib.CategoryTheory.Functor.isGradedLinear_of_natIso_zero`, `PaperLib.CategoryTheory.Functor.isGradedLinear_iff_of_natIso_zero`: homogeneous-map characterization and degree-zero natural-isomorphism invariance of graded linear functors.
- `PaperLib.CategoryTheory.decompose_inv_eq_zero_of_add_ne_zero`, `PaperLib.CategoryTheory.id_eq_zero_of_hom_mem_of_forall_add_ne_zero`, `PaperLib.CategoryTheory.deg_eq_zero_of_iso_nat`, `PaperLib.CategoryTheory.inv_mem_neg_of_hom_mem`, `PaperLib.CategoryTheory.hom_mem_iff_inv_mem_neg`: automatic homogeneity of categorical inverses and cancellative degree rigidity.

**Literature-linked results**

- *theorem, exact match* — Proves that identities lie in degree 0, composition adds degrees, the inverse of a homogeneous isomorphism of degree d has degree -d, and conjugation by homogeneous isomorphisms shifts degrees cleanly. (5 declarations; Năstăsescu & Van Oystaeyen 2004)

**Sources**: [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*; [del Río 1992](https://doi.org/10.5565/publmat_362a92_15), *Categorical methods in graded ring theory*; [Hazrat 2016](https://doi.org/10.1017/cbo9781316717134), *Graded Rings and Graded Grothendieck Groups*


### Disjoint Coproducts of Graded Linear Quivers and Object-Injectivity Witnesses

`PaperLib.CategoryTheory.Linear.Graded.Coproduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Linear/Graded/Coproduct.lean) · 27 public theorems · 8 definitions · 495 lines

Building on `PaperLib.CategoryTheory.Linear.Graded.QuiverHom`, this module constructs the disjoint coproduct `C ⊕ D` of two graded linear quivers over an associative ring `R`, establishes the canonical graded `R`-linear decomposition `TotalHom R (C ⊕ D) ≃ₗ[R] TotalHom R C × TotalHom R D`, and constructs `[Nontrivial R]` positive and negative witnesses demonstrating the necessity of object injectivity for total-module injectivity.

**Main definitions**

- `PaperLib.CategoryTheory.GradedLinearQuiver.instGradedLinearQuiverSum`: scoped `GradedLinearQuiver` instance on the disjoint sum `C ⊕ D`.
- `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.inl`, `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.inr`: canonical left and right coproduct injections `C → C ⊕ D` and `D → C ⊕ D` of graded linear quivers.
- `PaperLib.CategoryTheory.GradedLinearQuiver.sumTotalHomEquiv`: canonical `R`-linear equivalence `TotalHom R (C ⊕ D) ≃ₗ[R] TotalHom R C × TotalHom R D`.

**Main results**

- `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.totalHomMap_inl_injective`, `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.totalHomMap_inl_mem_totalGrading_piece_iff`, `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.totalHomMap_inr_injective`, `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.totalHomMap_inr_mem_totalGrading_piece_iff`: total-module injectivity and degree detection for the coproduct injections `Hom.inl` and `Hom.inr`.
- `PaperLib.CategoryTheory.GradedLinearQuiver.sumTotalHomEquiv_symm_apply`, `PaperLib.CategoryTheory.GradedLinearQuiver.sumTotalHomEquiv_eq_iff`, `PaperLib.CategoryTheory.GradedLinearQuiver.sumTotalHomEquiv_mem_totalGrading_piece_iff`: explicit inverse formula, characterization, and total-grading compatibility of `sumTotalHomEquiv`.
- `PaperLib.CategoryTheory.GradedLinearQuiver.exists_injective_totalHomMap_nontrivial`, `PaperLib.CategoryTheory.GradedLinearQuiver.exists_bijective_map_not_injective_totalHomMap`: `[Nontrivial R]` positive and negative witnesses demonstrating the necessity of object injectivity for total-module injectivity.

**Literature-linked results**

- *theorem, close match* — Proves injectivity of total-hom maps for disjoint coproduct inclusions and gives a nontrivial witness that bijectivity on hom-spaces alone does not imply injectivity on total hom-modules without object injectivity. (4 declarations; Kelly 1982)

**Sources**: [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Keller 2001](https://doi.org/10.4310/hha.2001.v3.n1.a1), *Introduction to A-infinity algebras and modules*


### Path Cochains, Gerstenhaber Brackets, and Maurer–Cartan Elements on Graded Linear Quivers

`PaperLib.CategoryTheory.Linear.Graded.PathCochain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Linear/Graded/PathCochain.lean) · 57 public theorems · 20 definitions · 1,057 lines

Given graded linear quivers `C` and `D` over a commutative ring `R` and an object map `φ : C → D`, a path cochain `TauCeti.GradedLinearQuiver.WordPathCochain φ` is a linear Taylor map from the reduced tensor coalgebra `ReducedTensorWords R (TotalHom R C)` to `TotalHom R D` sending composable words from `X` to `Y` into `φ X ⟶ φ Y` and vanishing on non-composable words.

**Main definitions**

- `PaperLib.CategoryTheory.GradedLinearQuiver.pathEndpoints`, `PaperLib.CategoryTheory.GradedLinearQuiver.IsComposableTuple`, `PaperLib.CategoryTheory.GradedLinearQuiver.pathOfEndpoints`: injective endpoint-pair encoding, composability predicate, and explicit reconstruction on object paths.
- `PaperLib.CategoryTheory.GradedLinearQuiver.WordPathCochain.PathFamily`, `PaperLib.CategoryTheory.GradedLinearQuiver.WordPathCochain.ofComponents`, `PaperLib.CategoryTheory.GradedLinearQuiver.WordPathCochain.componentLinearEquiv`, `PaperLib.CategoryTheory.GradedLinearQuiver.WordPathCochain.letter`: unrestricted path-component assembly, `R`-linear product equivalence, and canonical left-unital letter path cochain.
- `PaperLib.CategoryTheory.GradedLinearQuiver.WordPathCochain.homogeneousSubmodule`, `PaperLib.CategoryTheory.GradedLinearQuiver.WordPathCochain.homogeneousPathOperationEquiv`, `PaperLib.CategoryTheory.GradedLinearQuiver.WordPathCochain.suspendedPathOperationEquiv`: shifted homogeneous path cochains and degreewise/suspended operation equivalences.
- `PaperLib.CategoryTheory.GradedLinearQuiver.WordPathCochain.gerstenhaberBracket`, `PaperLib.CategoryTheory.GradedLinearQuiver.WordPathCochain.IsMaurerCartan`: Gerstenhaber bracket and Maurer–Cartan predicate on endomorphism path cochains.
- `PaperLib.CategoryTheory.GradedLinearQuiver.WordPathCochain.boolQuiver`: concrete two-object `ℤ`-graded linear quiver on `Bool`.

**Main results**

- `PaperLib.CategoryTheory.GradedLinearQuiver.pathEndpoints_injective`, `PaperLib.CategoryTheory.GradedLinearQuiver.range_pathEndpoints`, `PaperLib.CategoryTheory.GradedLinearQuiver.WordPathCochain.ofComponents_eq_iff`, `PaperLib.CategoryTheory.GradedLinearQuiver.WordPathCochain.component_ofComponents`, `PaperLib.CategoryTheory.GradedLinearQuiver.WordPathCochain.ofComponents_component`, `PaperLib.CategoryTheory.GradedLinearQuiver.WordPathCochain.brace_letter_left`: endpoint injectivity, path-component equivalence, and left unitality of `letter`.
- `WordPathCochain.mem_homogeneousSubmodule_iff_component`, `WordPathCochain.letter_mem_homogeneousSubmodule` (in `PaperLib.CategoryTheory.GradedLinearQuiver`): arity-wise homogeneity characterization and degree-zero homogeneity of `letter`.
- `PaperLib.CategoryTheory.GradedLinearQuiver.WordPathCochain.gerstenhaberBracket_swap`, `PaperLib.CategoryTheory.GradedLinearQuiver.WordPathCochain.brace_brace_sub_smul_brace_brace`, `PaperLib.CategoryTheory.GradedLinearQuiver.WordPathCochain.leibniz_gerstenhaberBracket`, `PaperLib.CategoryTheory.GradedLinearQuiver.WordPathCochain.gerstenhaberBracket_self_odd`, `WordPathCochain.gradedCoderiv_comp_self_eq_zero_iff_isMaurerCartan`, `WordPathCochain.IsMaurerCartan.gerstenhaberBracket_gerstenhaberBracket_eq_zero` (in `PaperLib.CategoryTheory.GradedLinearQuiver`): Gerstenhaber graded Lie laws, Maurer–Cartan equation, and characteristic-free adjoint differential law.
- `WordPathCochain.exists_not_isWordPathCompatible_nontrivial`, `WordPathCochain.exists_nonzero_isMaurerCartan_nontrivial`, `WordPathCochain.exists_not_isMaurerCartan_nontrivial` (in `PaperLib.CategoryTheory.GradedLinearQuiver`): nontrivial sharpness witnesses on `Bool`.

**Literature-linked results**

- *theorem, exact match* — Proves componentwise path-cochain uniqueness, the odd self-bracket identity, the equivalence b ∘ b = 0 ↔ IsMaurerCartan for graded coderivations on the tensor/path coalgebra, and nontrivial positive and negative Maurer–Cartan witnesses. (5 declarations; Keller 2001)

**Sources**: [Gerstenhaber 1963](https://doi.org/10.2307/1970343), *The Cohomology Structure of an Associative Ring*; [Keller 2001](https://doi.org/10.4310/hha.2001.v3.n1.a1), *Introduction to A-infinity algebras and modules*


### Morphisms of Graded Linear Quivers and Total-Module Intertwiners

`PaperLib.CategoryTheory.Linear.Graded.QuiverHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Linear/Graded/QuiverHom.lean) · 59 public theorems · 11 definitions · 717 lines

This module develops morphisms between graded linear quivers over an associative ring `R`, their degreewise and graded-object component maps, their induced degree-zero homogeneous intertwiners on total morphism modules `TauCeti.GradedLinearQuiver.TotalHom R C`, universal factorizations through induced quivers, full subquiver embeddings, and opposite graded linear quiver functoriality.

**Main definitions**

- `PaperLib.CategoryTheory.GradedLinearQuiver.Hom`: morphisms between graded linear quivers over an associative ring `R`, together with degreewise homogeneous piece maps `Hom.grHomMap`, `ℤ`-graded `ModuleCat R` morphisms `Hom.gradedHomMap`, identity `Hom.id`, and composition `Hom.comp`.
- `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.totalHomMap`, `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.totalHomLinearEquiv`: the induced degree-zero `R`-linear intertwiner on total morphism modules and its upgrade to a graded `R`-linear equivalence under object and morphism bijectivity.
- `PaperLib.CategoryTheory.GradedLinearQuiver.InducedQuiver.hom`, `PaperLib.CategoryTheory.GradedLinearQuiver.FullSubquiver.hom`, `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.toInduced`, `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.op`: canonical projections from induced quivers and full subquivers, universal lifts through induced quivers, and opposite graded quiver morphisms.

**Main results**

- `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.ext`, `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.ext_of_obj_eq`, `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.isHomogeneous_map`, `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.koszulTwist_map`, `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.gradedHomMap_id`, `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.gradedHomMap_comp`: extensionality, degree-zero homogeneity, Koszul-twist compatibility, and graded-object functoriality.
- `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.totalHomMap_id`, `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.totalHomMap_comp`, `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.isHomogeneous_totalHomMap`, `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.koszulTwist_totalHomMap`, `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.homProjection_totalHomMap_of_injective`, `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.totalHomMap_injective_iff_of_injective`, `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.totalHomMap_mem_totalGrading_piece_iff`, `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.totalHomMap_surjective_iff_of_bijective`, `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.totalGrading_map_totalHomLinearEquiv`: total-module functoriality, Koszul-twist compatibility, projection formulas, and sharp injectivity, degree-detection, surjectivity, and graded linear equivalence criteria.
- `PaperLib.CategoryTheory.GradedLinearQuiver.FullSubquiver.hom_totalHomMap_injective` and `FullSubquiver.hom_totalHomMap_mem_totalGrading_piece_iff` (in `PaperLib.CategoryTheory.GradedLinearQuiver`) establish total-module injectivity and degree detection for full subquiver embeddings, while `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.hom_comp_toInduced`, `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.eq_toInduced`, `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.eq_toInduced_of_injective`, `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.opTotalHomEquiv_totalHomMap`, and `PaperLib.CategoryTheory.GradedLinearQuiver.Hom.opTotalHomEquiv_comp_totalHomMap` establish universal factorization through induced quivers and opposite total-module intertwining.

**Literature-linked results**

- *theorem, close match* — Proves associativity, uniqueness from total-hom maps, identity laws, and compatibility of total-hom maps with opposite graded linear quivers. (4 declarations; Kelly 1982)

**Sources**: [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Keller 2001](https://doi.org/10.4310/hha.2001.v3.n1.a1), *Introduction to A-infinity algebras and modules*


### Graded Endomorphism Algebras, Quiver Bridges, and Formal Shift Closures

`PaperLib.CategoryTheory.Linear.Graded.ShiftClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Linear/Graded/ShiftClosure.lean) · 47 public theorems · 14 definitions · 1,009 lines

Building on `PaperLib.CategoryTheory.Linear.Graded.Basic`, this module develops the algebraic and categorical constructions on internally `ι`-graded `R`-linear categories:

1. **Graded endomorphism algebras, categorical constructions, and graded quiver bridge**: transport of `GradedLinear.homPiece R ι X X` to `endPiece R ι X : ι → Submodule R (End X)` carrying `DirectSum.Decomposition`, `SetLike.GradedMonoid`, `GradedRing`, and `GradedAlgebra`; `GradedLinear` instances on `Cᵒᵖ`, `InducedCategory C F`, and `C × D` (for `ι = ℤ`); and the bridge `GradedLinear.toGradedLinearQuiver` with Keller-ordered binary composition `totalCompMultilinear`, `isPathCompatible_totalCompMultilinear`, and `compPathOperation`.
2. **Formal shift closure and non-degenerate `[Nontrivial R]` witnesses**: `GradedShiftClosure ι C` with shifted grading `(grading X.obj Y.obj).shift (Y.shift - X.shift)`, its fully faithful graded linear inclusion, strict graded linear shift endofunctors, canonical degree-`(-n)` shift isomorphisms `toShiftIso`, and concrete witnesses over `[CommRing R] [Nontrivial R]`.

**Main definitions**

- `PaperLib.CategoryTheory.endPiece`, `PaperLib.CategoryTheory.instGradedRingEndPiece`, `PaperLib.CategoryTheory.instGradedAlgebraEndPiece`, `PaperLib.CategoryTheory.endDecomposeAlgEquiv`: graded endomorphism pieces, ring/algebra structures, and algebra decomposition equivalence for `End X`.
- `PaperLib.CategoryTheory.instGradedLinearOpposite`, `PaperLib.CategoryTheory.instGradedLinearInducedCategory`, `PaperLib.CategoryTheory.instGradedLinearProdInt`: induced internal gradings on opposite, induced, and `ℤ`-graded product linear categories.
- `PaperLib.CategoryTheory.GradedLinear.toGradedLinearQuiver`, `PaperLib.CategoryTheory.totalCompMultilinear`, `PaperLib.CategoryTheory.compPathOperation`: graded linear quiver bridge and binary categorical composition as a multilinear path operation.
- `PaperLib.CategoryTheory.GradedShiftClosure`, `PaperLib.CategoryTheory.GradedShiftClosure.inclusion`, `PaperLib.CategoryTheory.GradedShiftClosure.shiftFunctor`, `PaperLib.CategoryTheory.GradedShiftClosure.toShiftIso`: formal shift closure category, inclusion, shift endofunctors, and canonical nonzero-degree shift isomorphisms.
- `PaperLib.CategoryTheory.GradedLinear.ofTrivialInt`, `PaperLib.CategoryTheory.moduleCatTrivialGradedLinear`: trivial `ℤ`-gradings on `R`-linear categories and `ModuleCat.{w} R`.

**Main results**

- `PaperLib.CategoryTheory.isInternal_endPiece`, `PaperLib.CategoryTheory.mem_endPiece_iff`: internal direct-sum decomposition of `End X` into `endPiece R ι X`.
- `PaperLib.CategoryTheory.mem_homPiece_op_iff`, `PaperLib.CategoryTheory.mem_homPiece_inducedCategory_iff`, `PaperLib.CategoryTheory.mem_homPiece_prod_iff`: homogeneous piece characterizations on opposite, induced, and product linear categories.
- `PaperLib.CategoryTheory.isPathCompatible_totalCompMultilinear`, `PaperLib.CategoryTheory.pathOperationEquiv_restrictToPath_totalCompMultilinear`: path compatibility and path-operation identification for binary categorical composition.
- `PaperLib.CategoryTheory.GradedShiftClosure.toShiftIso_hom_mem`, `PaperLib.CategoryTheory.GradedShiftClosure.toShiftIso_inv_mem`: homogeneous degrees `-n` and `n` of canonical shift isomorphisms.
- `PaperLib.CategoryTheory.exists_nonzero_deg_iso_gradedShiftClosure`, `PaperLib.CategoryTheory.exists_not_isGradedLinear_functor`: concrete `[Nontrivial R]` witnesses for nonzero-degree shift isomorphisms and natural-isomorphism degree sharpness.

**Literature-linked results**

- *theorem, exact match* — Proves internal grading of endomorphism algebras, path compatibility of composition, degree of inverse shift isomorphisms, and concrete nontrivial witnesses of nonzero-degree isomorphisms and non-graded functors. (5 declarations; Keller 2001)

**Sources**: [Keller 2001](https://doi.org/10.4310/hha.2001.v3.n1.a1), *Introduction to A-infinity algebras and modules*; [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*


### Finite-Support Homomorphism Modules, Rank Additivity, and Infinite-Support Sharpness

`PaperLib.CategoryTheory.Linear.GradedObject.SupportHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Linear/GradedObject/SupportHom.lean) · 27 public theorems · 5 definitions · 428 lines

For categories of graded objects `CategoryTheory.GradedObject J C` over a preadditive or `R`-linear category `C`, this module establishes:

1. **Support of finite biproducts**: the categorical support `(⨁ f).support` of a finite biproduct in `GradedObject J C` is contained in `⋃ a, (f a).support` (`PaperLib.CategoryTheory.GradedObject.support_biproduct_subset`), so `HasFiniteSupport` is closed under finite biproducts (`PaperLib.CategoryTheory.GradedObject.HasFiniteSupport.biproduct`).
2. **Degree-restricted Hom equivalences, module finiteness/freeness, and rank additivity**: when `X : GradedObject J C` vanishes outside `s : Finset J`, restricting morphism components to `s` defines an additive isomorphism `PaperLib.CategoryTheory.GradedObject.homRestrictAddEquiv : (X ⟶ Y) ≃+ (∀ i : s, X i ⟶ Y i)` and an `R`-linear isomorphism `PaperLib.CategoryTheory.GradedObject.homRestrictLinearEquiv :` `(X ⟶ Y) ≃ₗ[R] (∀ i : s, X i ⟶ Y i)`. Consequently, `X.HasFiniteSupport` transfers componentwise `Module.Finite` and `Module.Free` on `X j ⟶ Y j` (`j ∈ X.support`) to `X ⟶ Y` (`PaperLib.CategoryTheory.GradedObject.HasFiniteSupport.module_finite_hom_of_mem_support`, `PaperLib.CategoryTheory.GradedObject.HasFiniteSupport.module_finite_hom`, `PaperLib.CategoryTheory.GradedObject.HasFiniteSupport.module_free_hom_of_mem_support`, `PaperLib.CategoryTheory.GradedObject.HasFiniteSupport.module_free_hom`), with additive rank `Module.finrank R (X ⟶ Y) = ∑ i ∈ s, Module.finrank R (X i ⟶ Y i)` (`PaperLib.CategoryTheory.GradedObject.finrank_hom_of_isZero_outside`) over any semiring satisfying `StrongRankCondition`.
3. **Sharpness of finite support (`constMod`)**: over any nontrivial Noetherian commutative ring `R` (and concretely over `ℤ`), the constant `ℤ`-graded `R`-module `PaperLib.CategoryTheory.GradedObject.constMod R` (`ModuleCat.of R R` in every degree) has finite free degreewise endomorphism modules of rank `1` in every degree `n : ℤ`, yet `constMod R ⟶ constMod R` is isomorphic to `ℤ → R` and is not a finitely generated `R`-module (`PaperLib.CategoryTheory.GradedObject.not_module_finite_constMod_end`, `PaperLib.CategoryTheory.GradedObject.not_module_finite_constMod_int_end`).

**Main definitions**

- `PaperLib.CategoryTheory.GradedObject.homRestrictAddEquiv`, `PaperLib.CategoryTheory.GradedObject.homRestrictLinearEquiv`: additive and `R`-linear isomorphisms restricting morphisms out of a graded object supported in `s : Finset J`.
- `PaperLib.CategoryTheory.GradedObject.constMod`, `PaperLib.CategoryTheory.GradedObject.constModSelfHomLinearEquiv`, `PaperLib.CategoryTheory.GradedObject.constModEndLinearEquiv`: constant `ℤ`-graded `R`-module and its degreewise and total endomorphism linear equivalences.

**Main results**

- `PaperLib.CategoryTheory.GradedObject.support_biproduct_subset`, `PaperLib.CategoryTheory.GradedObject.HasFiniteSupport.biproduct`: support inclusion and closure of `HasFiniteSupport` under finite biproducts.
- `PaperLib.CategoryTheory.GradedObject.HasFiniteSupport.module_finite_hom_of_mem_support`, `PaperLib.CategoryTheory.GradedObject.HasFiniteSupport.module_finite_hom`, `PaperLib.CategoryTheory.GradedObject.HasFiniteSupport.module_free_hom_of_mem_support`, `PaperLib.CategoryTheory.GradedObject.HasFiniteSupport.module_free_hom`, `PaperLib.CategoryTheory.GradedObject.finrank_hom_of_isZero_outside`: finiteness, freeness, and rank additivity of graded Hom-modules.
- `PaperLib.CategoryTheory.GradedObject.finrank_constMod_hom`, `PaperLib.CategoryTheory.GradedObject.not_hasFiniteSupport_constMod`, `PaperLib.CategoryTheory.GradedObject.not_module_finite_constMod_end`, `PaperLib.CategoryTheory.GradedObject.not_module_finite_constMod_int_end`: sharpness of `HasFiniteSupport` for graded Hom-module finiteness.

**Literature-linked results**

- *theorem, exact match* — Proves closure of finite support under finite biproducts, transfers Module.Finite and Module.Free componentwise to Hom(X, Y) with additive finrank, and proves failure of Module.Finite on infinite-support constant graded modules. (6 declarations; Năstăsescu & Van Oystaeyen 1982)

**Sources**: [Năstăsescu & Van Oystaeyen 1982](https://doi.org/10.1016/s0924-6509(08)x7017-5), *Graded Ring Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Functoriality of Category Algebras and Locally Trivial Groupoid Algebras

`PaperLib.CategoryTheory.Linear.GroupoidAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Linear/GroupoidAlgebra.lean) · 23 public theorems · 10 definitions · 758 lines

This module develops functoriality of the category algebra $k\mathcal{C}$ along injective-on-objects functors and strict category isomorphisms, introduces *locally trivial* categories (categories in which every endomorphism is an identity morphism, equivalently thin groupoids when $\mathcal{C}$ is a groupoid), and proves the explicit Wedderburn–Artin matrix decomposition and Maschke-type semisimplicity for finite locally trivial groupoids.

**Main declarations**

- `CategoryTheory.CatMor.map`, `CategoryTheory.CategoryAlgebra.mapNonUnitalAlgHom`, `CategoryTheory.CategoryAlgebra.congrNonUnitalAlgEquiv`, `CategoryTheory.CategoryAlgebra.congrAlgEquiv`, `CategoryTheory.CategoryAlgebra.nonUnitalAlgEquivOfCatIso`, `CategoryTheory.CategoryAlgebra.algEquivOfCatIso`: functoriality and invariance of $k\mathcal{C}$ under injective-on-objects functors and strict category isomorphisms.
- `CategoryTheory.CategoryAlgebra.IsLocallyTrivial`: categories with trivial endomorphism monoids, with instances for thin categories (`instIsLocallyTrivialOfIsThin`), discrete categories (`instIsLocallyTrivialDiscrete`), codiscrete categories (`instIsLocallyTrivialCodiscrete`), and free action groupoids (`instIsLocallyTrivialActionCategory`), equivalence with `Quiver.IsThin` for groupoids (`isLocallyTrivial_iff_isThin`), connected non-skeletal 2-object groupoid witness on `ActionCategory (Multiplicative (ZMod 2)) (Multiplicative (ZMod 2))` (`isLocallyTrivial_actionCategory_zmod_two`), and negative witness on `SingleObj (Multiplicative (ZMod 2))` (`not_isLocallyTrivial_singleObj_zmod_two`).
- `CategoryTheory.CategoryAlgebra.algEquivPiMatrixOfLocallyTrivialGroupoid` and `CategoryTheory.CategoryAlgebra.algEquivMatrixOfConnectedLocallyTrivialGroupoid`: explicit $k$-algebra isomorphisms $k\mathcal{C} \cong \prod_{[X]} M_{|[X]|}(k)$ (and $k\mathcal{C} \cong M_{|\mathcal{C}|}(k)$ when $\mathcal{C}$ is connected), sending $a[u]$ for $u \colon X \to Y$ to $a E_{Y, X}$.
- `CategoryTheory.CategoryAlgebra.isSemisimpleRing_of_locallyTrivial_groupoid`: over any field $k$, the groupoid algebra of a finite locally trivial groupoid is semisimple.

**Literature-linked results**

- *theorem, exact match* — Decomposition of the groupoid algebra of a finite locally trivial groupoid as a finite product of full matrix algebras over k and resulting semisimplicity over a semisimple coefficient ring. (5 declarations; Steinberg 2016)

**Sources**: [Steinberg 2016](https://doi.org/10.1007/978-3-319-43932-7), *Representation Theory of Finite Monoids*; [Webb 2016](https://doi.org/10.1017/cbo9781316677216), *A Course in Finite Group Representation Theory*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*


### Linear Hom-Module Equivalences, Functor Endomorphism Algebras, and Binary Biproducts

`PaperLib.CategoryTheory.Linear.HomCongr` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Linear/HomCongr.lean) · 55 public theorems · 5 definitions · 715 lines

This module develops three foundational families of linear and algebra equivalences on morphism spaces in `R`-linear categories, extending Mathlib's `CategoryTheory.Linear.homCongr` and the endomorphism and biproduct infrastructure of `TauCeti.CategoryTheory.Linear`:

1. **Coherence, functoriality, and module invariants of `CategoryTheory.Linear.homCongr`**: identity, symmetry, transitivity, categorical composition, and diagonal identity coherence for `Linear.homCongr`; naturality with respect to functors (`Linear.map_homCongr`) and additive `R`-linear functors (`Linear.mapLinearMap_comp_homCongr`); the bridge to `CategoryTheory.Iso.conjAlgEquiv` via `End.linearEquiv`; and invariance of `Module.Finite`, `Module.Free`, and `Module.finrank` across object isomorphisms over any semiring `R`.
2. **Endomorphism `R`-algebra equivalences along `R`-linear functors**: for an additive `R`-linear functor `F : C ⥤ D` over a commutative semiring `R`, we upgrade `F.mapEndAlgHom R X` to an `R`-algebra equivalence `Functor.endAlgEquivOfBijective` whenever `F.map` is bijective on `X ⟶ X`, and construct `Functor.endAlgEquiv` with explicit `F.preimage` inverse when `F` is fully faithful. We prove identity and composition functoriality, natural isomorphism invariance of endomorphism bijectivity and intertwining with `Iso.conjAlgEquiv` (both locally bijective and fully faithful), and invariance of `Module.Finite`, `Module.Free`, and Hom/endomorphism `Module.finrank` along fully faithful `R`-linear functors over any semiring `R`.
3. **Binary biproduct Hom-module equivalences, $2 \times 2$ block decomposition, and rank additivity**: explicit `R`-linear equivalences `Limits.homBiprodLinearEquiv`, `Limits.homToBiprodLinearEquiv`, and the $2 \times 2$ block decomposition `Limits.biprodHomBiprodLinearEquiv` for binary biproducts `X₁ ⊞ X₂`, together with `Module.Finite` equivalences and instances, `Module.Free` instances, guarded `Module.finrank` additivity formulas under `StrongRankCondition R`, and concrete nontrivial witnesses in `ModuleCat R` (including `ModuleCat ℤ`).

**Main declarations**

- `CategoryTheory.Linear.homCongr_refl`, `CategoryTheory.Linear.homCongr_symm`, `CategoryTheory.Linear.homCongr_trans`, `CategoryTheory.Linear.homCongr_comp`, `CategoryTheory.Linear.homCongr_id`: identity, symmetry, transitivity, categorical composition, and diagonal identity laws for `CategoryTheory.Linear.homCongr`.
- `CategoryTheory.Linear.map_homCongr`, `CategoryTheory.Linear.mapLinearMap_comp_homCongr`: intertwining of `CategoryTheory.Linear.homCongr` with functors and `Functor.mapLinearMap`.
- `CategoryTheory.Iso.conjAlgEquiv_toLinearEquiv`, `CategoryTheory.Iso.conjAlgEquiv_apply_asHom`: bridge between `CategoryTheory.Iso.conjAlgEquiv` and `CategoryTheory.Linear.homCongr` via `CategoryTheory.End.linearEquiv`.
- `CategoryTheory.Linear.homCongr_finite_iff`, `CategoryTheory.Linear.homCongr_free_iff`, `CategoryTheory.Linear.finrank_homCongr`: transfer of `Module.Finite`, `Module.Free`, and `Module.finrank` along `CategoryTheory.Linear.homCongr`.
- `CategoryTheory.Functor.endAlgEquivOfBijective`, `CategoryTheory.Functor.endAlgEquiv`: `R`-algebra equivalences `End X ≃ₐ[R] End (F.obj X)` along locally bijective and fully faithful additive `R`-linear functors.
- `CategoryTheory.Functor.endAlgEquiv_id`, `CategoryTheory.Functor.endAlgEquivOfBijective_comp`, `CategoryTheory.Functor.endAlgEquiv_comp`, `CategoryTheory.Functor.bijective_map_end_iff_of_iso`, `CategoryTheory.Functor.endAlgEquivOfBijective_trans_conjAlgEquiv`, `CategoryTheory.Functor.endAlgEquiv_trans_conjAlgEquiv`: identity, composition, and natural isomorphism coherence for `Functor.endAlgEquivOfBijective` and `Functor.endAlgEquiv`.
- `CategoryTheory.Functor.hom_finite_iff`, `CategoryTheory.Functor.hom_free_iff`, `CategoryTheory.Functor.finrank_hom_obj`, `CategoryTheory.Functor.finrank_end_obj`: invariance of `Module.Finite`, `Module.Free`, and Hom/endomorphism `Module.finrank` along fully faithful additive `R`-linear functors over any semiring `R`.
- `CategoryTheory.Limits.homBiprodLinearEquiv`, `CategoryTheory.Limits.homToBiprodLinearEquiv`, `CategoryTheory.Limits.biprodHomBiprodLinearEquiv`: `R`-linear equivalences decomposing Hom out of, into, and between binary biproducts.
- `CategoryTheory.Limits.hom_biprod_finite_iff`, `CategoryTheory.Limits.homTo_biprod_finite_iff`, `CategoryTheory.Limits.biprod_hom_biprod_finite_iff`: `Module.Finite` characterizations for binary biproduct Hom-modules.
- `CategoryTheory.Limits.finrank_hom_biprod`, `CategoryTheory.Limits.finrank_homTo_biprod`, `CategoryTheory.Limits.finrank_biprod_hom_biprod`: `Module.finrank` additivity for finite free binary biproduct Hom-modules over semirings satisfying `StrongRankCondition`.
- `CategoryTheory.Limits.finrank_moduleCat_biprod_self_hom_self`, `CategoryTheory.Limits.finrank_moduleCat_biprod_self_hom_biprod_self`, `CategoryTheory.Limits.finrank_moduleCat_int_biprod_self_hom_self`: concrete nontrivial rank witnesses in `ModuleCat R` over nontrivial commutative rings and in `ModuleCat ℤ`.

**Literature-linked results**

- *theorem, close match* — Biproduct matrix decompositions of Hom-spaces and additivity of Hom-space dimensions in k-linear categories. (6 declarations; Mac Lane 1971)

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*


### Peirce Decompositions and Linear Categories of Projective Ideals

`PaperLib.CategoryTheory.Linear.PeirceCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Linear/PeirceCategory.lean) · 27 public theorems · 9 definitions · 487 lines

For a semiring or ring `A`, a compatible commutative base ring `k`, and an idempotent element or complete orthogonal family of idempotents in `A`, this module builds on the canonical idempotent ideal, corner, and Peirce APIs of `TauCeti` (`Ideal.span {e}`, `TauCeti.cornerSubmodule`, `TauCeti.spanSingletonHomEquivCorner`, `CompleteOrthogonalIdempotents.isInternal_span_singleton`, `Matrix.isIdempotentElem_single_one`, `Matrix.cornerSingleOneEquiv`) to develop the Peirce linear category $\mathcal{L}(A, e)$ and its one-sided direct-sum and matrix corner identifications under standard Lean axioms:

1. **Composition and one-sided Peirce ideal equivalences (`RingTheory`)**: the three-idempotent composition identity `RingTheory.spanSingletonHomEquivCorner_comp` intertwining `LinearMap.comp` with reversed corner multiplication, the bundled one-sided left `A`-module Peirce isomorphism `RingTheory.peirceLeftModuleEquiv` ($A \simeq_A \bigoplus_i A e_i$) without requiring `[DecidableEq I]`, and the general (diagonal and off-diagonal) matrix corner identification `RingTheory.matrixSingleCornerEquiv` ($E_{ii} M_n(k) E_{jj} \simeq_k k$) compatible with `Matrix.cornerSingleOneEquiv`.
2. **Peirce `k`-linear category (`CategoryTheory.PeirceModuleCat`)**: the full linear category on principal left ideals `(Ideal.span {e i} : Ideal A)`, equipped with `Category`, `Preadditive`, `Linear k`, `homLinearEquiv`, `homEquivCorner`, identity and composition corner formulas (`val_homEquivCorner_id`, `val_homEquivCorner_comp`), and concrete non-commutative $2 \times 2$ matrix results (`matrixFinTwoHomEquiv`, `finrank_hom_matrix_fin_two`, `matrix_fin_two_mul_comm_ne`).

**Main definitions**

- `RingTheory.peirceLeftModuleEquiv`: bundled left `A`-module Peirce equivalence `A ≃ₗ[A] ⨁ i : I, ↥(Ideal.span {e i} : Ideal A)`.
- `RingTheory.matrixSingleCornerEquiv`: entrywise identification `TauCeti.cornerSubmodule k (Matrix.single i i 1) (Matrix.single j j 1) ≃ₗ[k] k`.
- `CategoryTheory.PeirceModuleCat`, `CategoryTheory.PeirceModuleCat.Hom`: objects and morphisms of the Peirce `k`-linear category $\mathcal{L}(A, e)$.
- `CategoryTheory.PeirceModuleCat.homEquiv`, `CategoryTheory.PeirceModuleCat.homAddEquiv`, `CategoryTheory.PeirceModuleCat.homLinearEquiv`, `CategoryTheory.PeirceModuleCat.homEquivCorner`: canonical equivalences on morphism spaces of `PeirceModuleCat`.
- `CategoryTheory.PeirceModuleCat.matrixFinTwoHomEquiv`: entrywise identification of morphism spaces in `PeirceModuleCat` on $M_2(k)$ with `k`.

**Main results**

- `RingTheory.spanSingletonHomEquivCorner_comp`: reversed multiplicative composition for `TauCeti.spanSingletonHomEquivCorner` across three principal left ideals.
- `RingTheory.peirceLeftModuleEquiv_apply`, `RingTheory.peirceLeftModuleEquiv_symm_apply`: component and summation formulas for the one-sided left `A`-module Peirce decomposition.
- `RingTheory.matrixSingleCornerEquiv_diag`: diagonal agreement of `matrixSingleCornerEquiv` with `Matrix.cornerSingleOneEquiv`.
- `CategoryTheory.PeirceModuleCat.val_homEquivCorner_apply`, `CategoryTheory.PeirceModuleCat.val_homEquivCorner_id`, `CategoryTheory.PeirceModuleCat.val_homEquivCorner_comp`: evaluation, identity, and composition formulas for `homEquivCorner`.
- `CategoryTheory.PeirceModuleCat.finrank_hom_matrix_fin_two`, `CategoryTheory.PeirceModuleCat.matrix_fin_two_mul_comm_ne`: concrete rank-`1` hom spaces and non-commutativity on $M_2(k)$.

**Literature-linked results**

- *theorem, close match* — Compatibility of Peirce corner multiplication with module homomorphism composition and matrix-unit corner identifications. (6 declarations; Lam 2001)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*


### Componentwise Linear Structures on Product Categories

`PaperLib.CategoryTheory.Linear.Prod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Linear/Prod.lean) · 24 public theorems · 4 definitions · 508 lines

For preadditive categories `C` and `D` equipped with `R`-linear structures over a semiring `R`, this module equips the Cartesian product category `C × D` (with `TauCeti`'s componentwise preadditive structure `TauCeti.instPreadditiveProd`) with the componentwise `R`-module structure on morphism spaces and the induced `R`-linear category structure.

**Main declarations**

- `CategoryTheory.instModuleProdHom`: the componentwise `R`-module structure on `X ⟶ Y` in `C × D`.
- `CategoryTheory.instLinearProd`: the componentwise `R`-linear structure on `C × D`.
- `CategoryTheory.fst_smul_hom`, `CategoryTheory.snd_smul_hom`: coordinate projections of scalar multiples of morphisms in `C × D`.
- `CategoryTheory.prodHomLinearEquiv`, `CategoryTheory.prodHomLinearEquiv_def`, `CategoryTheory.prodHomLinearEquiv_eq_refl`, `CategoryTheory.prodHomLinearEquiv_apply`, `CategoryTheory.prodHomLinearEquiv_symm_apply`: canonical `R`-linear equivalence `(X ⟶ Y) ≃ₗ[R] (X.1 ⟶ Y.1) × (X.2 ⟶ Y.2)`.
- `CategoryTheory.prodEndRingEquiv`, `CategoryTheory.prodEndRingEquiv_def`, `CategoryTheory.prodEndRingEquiv_apply_fst`, `CategoryTheory.prodEndRingEquiv_apply_snd`, `CategoryTheory.prodEndRingEquiv_symm_apply_asHom`: canonical ring equivalence `End X ≃+* End X.1 × End X.2`.
- `CategoryTheory.prodEndAlgEquiv`, `CategoryTheory.prodEndAlgEquiv_def`, `CategoryTheory.prodEndAlgEquiv_toRingEquiv`, `CategoryTheory.prodEndAlgEquiv_apply_fst`, `CategoryTheory.prodEndAlgEquiv_apply_snd`, `CategoryTheory.prodEndAlgEquiv_symm_apply_asHom`: canonical `R`-algebra equivalence `End X ≃ₐ[R] End X.1 × End X.2`.
- `CategoryTheory.instAdditiveProdSwap`, `CategoryTheory.instAdditiveFunctorProd'`, `CategoryTheory.instLinearProdFst`, `CategoryTheory.instLinearProdSnd`, `CategoryTheory.instLinearProdSwap`, `CategoryTheory.instLinearFunctorProd`, `CategoryTheory.instLinearFunctorProd'`, `CategoryTheory.instLinearFunctorDiag`, `CategoryTheory.instLinearProdSectLZero`, `CategoryTheory.instLinearProdSectRZero`: additivity and `R`-linearity instances for canonical product functors.
- `CategoryTheory.instModuleFiniteProdHom`, `CategoryTheory.instModuleFreeProdHom`, `CategoryTheory.finrank_prod_hom`: transfer of `Module.Finite` and `Module.Free` and rank additivity for morphism modules in `C × D`.
- `ModuleCat.prodSelfEndAlgEquiv`, `ModuleCat.prodSelfEndAlgEquiv_def`, `ModuleCat.prodSelfEndAlgEquiv_apply_fst`, `ModuleCat.prodSelfEndAlgEquiv_apply_snd`, `ModuleCat.prodSelfEndAlgEquiv_symm_apply_asHom`, `ModuleCat.finite_prod_self_end`, `ModuleCat.free_prod_self_end`, `ModuleCat.finrank_prod_self_end`, `ModuleCat.exists_orthogonal_idempotents_prod_self`: concrete `R × R` endomorphism algebra equivalence, finite generation, freeness, rank-`2` identity, and nontrivial orthogonal idempotent coordinate projectors in `ModuleCat.{u} R × ModuleCat.{u} R`.

**Literature-linked results**

- *theorem, close match* — Dimension additivity of Hom-spaces and orthogonal idempotents in endomorphism algebras of product linear categories. (3 declarations; Etingof, Gelaki, Nikshych & Ostrik 2015)

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*


### Linear Relation Categories, Excess-Dimension Cocycle, and Skeletal Equivalence

`PaperLib.CategoryTheory.Linear.RelationEnvelope.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Linear/RelationEnvelope/Basic.lean) · 36 public theorems · 17 definitions · 808 lines

This module develops the coordinate-free algebra of composable linear relations together with Knop's $k$-linear category of linear relations over a finite field $\mathbb{F}_q$ at degree parameter $t \in k$ and its skeletal model on $\mathbb{N}$.

**Main definitions**

- `PaperLib.Submodule.relKernel`, `PaperLib.Submodule.relExcessDim`: excess fiber kernel `{v ∈ V | (0, v) ∈ P ∧ (v, 0) ∈ Q}` and its `finrank`.
- `PaperLib.CategoryTheory.LinearRelationCat`, `PaperLib.CategoryTheory.LinearRelationCat.of`: coordinate-free $k$-linear category of linear relations on `FGModuleCat Fq`.
- `PaperLib.CategoryTheory.LinearRelationCat.isoOfLinearEquiv`: functorial promotion of an `Fq`-linear equivalence `U ≃ₗ[Fq] V` to an isomorphism in `PaperLib.CategoryTheory.LinearRelationCat Fq k t`.
- `PaperLib.CategoryTheory.SkeletalLinearRelationCat`, `PaperLib.CategoryTheory.SkeletalLinearRelationCat.toLinearRelationCat`, `PaperLib.CategoryTheory.SkeletalLinearRelationCat.equivalence`: skeletal model on `ℕ` and its $k$-linear equivalence with `LinearRelationCat Fq k t`.
- `PaperLib.CategoryTheory.LinearRelationCat.endSubsingletonAlgEquiv`, `PaperLib.CategoryTheory.SkeletalLinearRelationCat.endZeroAlgEquiv`: degree-zero endomorphism algebra identification `End ⟨0⟩ ≃ₐ[k] k`.

**Main results**

- `PaperLib.Submodule.graph_relKernel`, `PaperLib.Submodule.graph_relExcessDim`, `PaperLib.Submodule.relKernel_graph_of_injective`, `PaperLib.Submodule.relExcessDim_graph_of_injective`: vanishing of excess fiber kernels and dimensions against graphs of linear maps and injective linear maps.
- `PaperLib.Submodule.relExcessDim_cocycle`: rank-nullity associativity cocycle for `PaperLib.Submodule.relExcessDim`.
- `PaperLib.CategoryTheory.LinearRelationCat.isSemisimpleRing_end_of_subsingleton`, `PaperLib.CategoryTheory.SkeletalLinearRelationCat.isSemisimpleRing_end_zero`: semisimplicity of degree-zero endomorphism rings over any field `K`.

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Freyd & Scedrov 1990](https://doi.org/10.1016/s0924-6509(08)x7003-5), *Categories, Allegories*; [Knop 2007](https://doi.org/10.1016/j.aim.2007.03.001), *Tensor envelopes of regular categories*


### Degree-One Artin–Wedderburn Decomposition and Sharpness at Critical Parameter $t = 1$

`PaperLib.CategoryTheory.Linear.RelationEnvelope.DegreeOne` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Linear/RelationEnvelope/DegreeOne.lean) · 20 public theorems · 15 definitions · 986 lines

This module classifies all $q + 3$ subspaces of $\mathbb{F}_q \times \mathbb{F}_q$, computes the exact multiplication table of the degree-one endomorphism algebra `End (PaperLib.CategoryTheory.LinearRelationCat.of Fq k t Fq)` (and `End (⟨1⟩ : PaperLib.CategoryTheory.SkeletalLinearRelationCat Fq k t)`), and proves both its generic Artin–Wedderburn splitting and its critical degeneration at $t = 1 = q^0$:

1. **Subspace classification**: `degreeOneSubspaceEquiv` establishes a canonical bijection `(Fin 4 ⊕ Fqˣ) ≃ Submodule Fq (Fq × Fq)` enumerating `⊥`, `Fq × {0}`, `{0} × Fq`, `⊤`, and the graphs `((a : Fq) • LinearMap.id).graph` for `a : Fqˣ`.
2. **Artin–Wedderburn decomposition away from $t = 1$**: over any commutative ring `k` with `IsUnit (t - 1)`, `PaperLib.CategoryTheory.LinearRelationCat.endDegreeOneAlgEquiv` and `PaperLib.CategoryTheory.SkeletalLinearRelationCat.endOneAlgEquiv` establish explicit $k$-algebra isomorphisms `End (LinearRelationCat.of Fq k t Fq) ≃ₐ[k] Matrix (Fin 2) (Fin 2) k × MonoidAlgebra k Fqˣ` and `End (⟨1⟩ : SkeletalLinearRelationCat Fq k t) ≃ₐ[k] Matrix (Fin 2) (Fin 2) k × k[Fqˣ]`. Over a field `k` of characteristic zero with `t ≠ 1`, Maschke's theorem on `Fqˣ` and Wedderburn–Artin semisimplicity of `Matrix (Fin 2) (Fin 2) k` yield `IsSemisimpleRing` for both degree-one endomorphism algebras under standard Lean axioms.
3. **Critical degeneration at $t = 1$**: over any nontrivial commutative ring `k`, the alternating element `y = h_⊤ - h_L - h_R + h_⊥ ≠ 0` satisfies `y * x * y = 0` for every endomorphism `x`, refuting von Neumann regularity and proving `¬ IsSemisimpleRing` at $t = 1$.

**Main definitions**

- `PaperLib.CategoryTheory.LinearRelationCat.fstAxis`, `PaperLib.CategoryTheory.LinearRelationCat.sndAxis`, `PaperLib.CategoryTheory.LinearRelationCat.unitGraph`, `PaperLib.CategoryTheory.LinearRelationCat.degreeOneSubspace`, `PaperLib.CategoryTheory.LinearRelationCat.degreeOneSubspaceEquiv`: classification `(Fin 4 ⊕ Fqˣ) ≃ Submodule Fq (Fq × Fq)` of all subspaces in degree one.
- `PaperLib.CategoryTheory.LinearRelationCat.endDegreeOneAlgHom`, `PaperLib.CategoryTheory.LinearRelationCat.endDegreeOneAlgEquiv`, `PaperLib.CategoryTheory.LinearRelationCat.endDegreeOneAlgEquivOfNeOne`: canonical $k$-algebra homomorphism and `IsUnit (t - 1)` / `t ≠ 1` $k$-algebra isomorphism `End (LinearRelationCat.of Fq k t Fq) ≃ₐ[k] Matrix (Fin 2) (Fin 2) k × MonoidAlgebra k Fqˣ`.
- `PaperLib.CategoryTheory.SkeletalLinearRelationCat.endOneAlgEquiv`, `PaperLib.CategoryTheory.SkeletalLinearRelationCat.endOneAlgEquivOfNeOne`: transferred degree-one $k$-algebra isomorphism for `End ⟨1⟩`.
- `PaperLib.CategoryTheory.LinearRelationCat.criticalDegenerateEnd`: critical alternating element `y = h_⊤ - h_L - h_R + h_⊥` at `t = 1`.

**Main results**

- `PaperLib.CategoryTheory.LinearRelationCat.isSemisimpleRing_end_degreeOne`, `PaperLib.CategoryTheory.SkeletalLinearRelationCat.isSemisimpleRing_end_one`: semisimplicity of `End([1])` over `[Field k] [CharZero k]` when `t ≠ 1` (standard Lean axioms).
- `PaperLib.CategoryTheory.LinearRelationCat.criticalDegenerateEnd_ne_zero`, `PaperLib.CategoryTheory.LinearRelationCat.criticalDegenerateEnd_mul_mul_self`, `PaperLib.CategoryTheory.LinearRelationCat.not_isSemisimpleRing_end_one`, `PaperLib.CategoryTheory.SkeletalLinearRelationCat.not_isSemisimpleRing_end_one`: non-regularity and non-semisimplicity at the critical parameter $t = 1 = q^0$ (standard Lean axioms).

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Knop 2007](https://doi.org/10.1016/j.aim.2007.03.001), *Tensor envelopes of regular categories*


### Additive and Karoubi Relation Envelopes and Knop's Semisimplicity Theorem

`PaperLib.CategoryTheory.Linear.RelationEnvelope.KnopSemisimplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Linear/RelationEnvelope/KnopSemisimplicity.lean) · 18 public theorems · 7 definitions · 461 lines

This module develops the additive matrix envelope `Mat_` and Karoubi envelope `Karoubi (Mat_ _)` of linear relation categories over a finite field, establishing:

1. **Universe-polymorphic additive-envelope equivalence transfer**: `PaperLib.CategoryTheory.Mat_.mapFunctor` and `PaperLib.CategoryTheory.Equivalence.mapMat_` lift any additive functor or additive equivalence `C ≌ D` across arbitrary object and morphism universes to `Mat_ C ≌ Mat_ D`, yielding `PaperLib.CategoryTheory.Equivalence.hasSemisimpleEnd_mat_iff`.
2. **Categorical sharpness at critical parameter $t = 1 = q^0$ and non-vacuity**: `PaperLib.CategoryTheory.LinearRelationCat.not_hasSemisimpleEnd_mat_one`, `PaperLib.CategoryTheory.LinearRelationCat.not_hasSemisimpleEnd_mat_pow_zero`, and `PaperLib.CategoryTheory.SkeletalLinearRelationCat.not_hasSemisimpleEnd_mat_one` refute both von Neumann regularity and endomorphism-ring semisimplicity of the matrix envelope at $t = 1 = q^0$, while `PaperLib.CategoryTheory.LinearRelationCat.zero_ne_card_pow` and `PaperLib.CategoryTheory.LinearRelationCat.neg_one_ne_card_pow` witness non-critical parameters in every characteristic-zero field.
3. **Knop's Semisimplicity Theorem and Karoubi consequences**: `PaperLib.CategoryTheory.LinearRelationCat.hasSemisimpleEnd_mat` proves Knop's theorem (Adv. Math. 214 (2007), Theorems 6.3 and 8.4) that `HasSemisimpleEnd (Mat_ (LinearRelationCat Fq k t))` holds over any finite field `Fq` and characteristic-zero field `k` whenever `∀ n : ℕ, t ≠ (Nat.card Fq : k) ^ n`. Combining this with Jannsen's categorical semisimplicity criterion from `PaperLib.AlgebraicGeometry.Motives.SemisimpleKaroubi` yields semisimplicity of `Mat_` and finite-semisimple abelianity of `Karoubi (Mat_ _)` for `LinearRelationCat`, `SkeletalLinearRelationCat`, and any additively equivalent category `C`.

**Main definitions**

- `PaperLib.CategoryTheory.Mat_.mapFunctor`, `PaperLib.CategoryTheory.Equivalence.mapMat_`: universe-polymorphic functoriality and equivalence lifting on `Mat_`.
- `PaperLib.CategoryTheory.LinearRelationCat.karoubiMatAbelian`, `PaperLib.CategoryTheory.SkeletalLinearRelationCat.karoubiMatAbelian`, `PaperLib.CategoryTheory.LinearRelationCat.karoubiMatAbelianOfEquivalence`, `PaperLib.CategoryTheory.SkeletalLinearRelationCat.karoubiMatAbelianOfEquivalence`: abelian category structures on Karoubi-additive relation envelopes at non-critical parameters.

**Main results**

- `PaperLib.CategoryTheory.Equivalence.hasSemisimpleEnd_mat_iff`: invariance of `HasSemisimpleEnd (Mat_ _)` across additive equivalences.
- `PaperLib.CategoryTheory.LinearRelationCat.not_isVonNeumannRegularCategory_mat_one`, `PaperLib.CategoryTheory.LinearRelationCat.not_hasSemisimpleEnd_mat_one`, `PaperLib.CategoryTheory.LinearRelationCat.not_hasSemisimpleEnd_mat_pow_zero`, `PaperLib.CategoryTheory.SkeletalLinearRelationCat.not_hasSemisimpleEnd_mat_one`: sharpness refuting `HasSemisimpleEnd` and `IsVonNeumannRegularCategory` at $t = 1 = q^0$.
- `PaperLib.CategoryTheory.LinearRelationCat.hasSemisimpleEnd_mat`: Knop's Semisimplicity Theorem proved under standard Lean axioms.
- `PaperLib.CategoryTheory.SkeletalLinearRelationCat.hasSemisimpleEnd_mat`, `PaperLib.CategoryTheory.LinearRelationCat.isFiniteSemisimpleCategory_karoubiMat`, `PaperLib.CategoryTheory.SkeletalLinearRelationCat.isFiniteSemisimpleCategory_karoubiMat`, `PaperLib.CategoryTheory.LinearRelationCat.hasSemisimpleEnd_mat_of_equivalence`, `LinearRelationCat.isFiniteSemisimpleCategory_karoubiMat_of_equivalence`, `PaperLib.CategoryTheory.SkeletalLinearRelationCat.hasSemisimpleEnd_mat_of_equivalence`, `SkeletalLinearRelationCat.isFiniteSemisimpleCategory_karoubiMat_of_equivalence` (all under `PaperLib.CategoryTheory`): semisimplicity and finite-semisimple abelianity for skeletal and equivalent envelopes.

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Knop 2007](https://doi.org/10.1016/j.aim.2007.03.001), *Tensor envelopes of regular categories*; [Jannsen 1992](https://doi.org/10.1007/bf01231898), *Motives, numerical equivalence, and semi-simplicity*


### Scalar Endomorphisms and Simplicity Criteria in Linear Categories

`PaperLib.CategoryTheory.Linear.ScalarEndomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Linear/ScalarEndomorphism.lean) · 71 public theorems · 5 definitions · 928 lines

In a `k`-linear preadditive category `C` over a semiring `k`, scalar multiplication of the identity morphism `𝟙 E` of an object `E : C` defines the canonical `k`-linear map `LinearMap.toSpanSingleton k (E ⟶ E) (𝟙 E) : k →ₗ[k] (E ⟶ E)` sending `c ↦ c • 𝟙 E`. Bijectivity of this map expresses that every endomorphism of `E` is a unique scalar multiple of `𝟙 E` (often called Schur simplicity or brick simplicity).

**Main declarations**

- `CategoryTheory.toSpanSingletonIdLinearEquiv`: canonical `k`-linear equivalence `k ≃ₗ[k] (E ⟶ E)` induced by `c ↦ c • 𝟙 E` when bijective.
- `CategoryTheory.Iso.homCongr_comp_toSpanSingleton_id`, `CategoryTheory.Iso.bijective_toSpanSingleton_id_iff`, `CategoryTheory.Iso.toSpanSingletonIdLinearEquiv_trans_homCongr`, `CategoryTheory.Iso.homCongr_trans_toSpanSingletonIdLinearEquiv_symm`, `CategoryTheory.Iso.conjAlgEquiv_trans_scalarEndAlgEquiv`: conjugation invariance of scalar endomorphisms along `e : E ≅ E'`.
- `CategoryTheory.Functor.mapLinearMap_comp_toSpanSingleton_id`, `CategoryTheory.Functor.injective_toSpanSingleton_id_of_obj`, `CategoryTheory.Functor.injective_toSpanSingleton_id_obj_iff_of_bijective`, `CategoryTheory.Functor.surjective_toSpanSingleton_id_obj_iff_of_bijective`, `CategoryTheory.Functor.bijective_toSpanSingleton_id_obj_iff`, `CategoryTheory.Functor.toSpanSingletonIdLinearEquiv_trans_homLinearEquiv`, `CategoryTheory.Functor.scalarEndAlgEquiv_comp_mapEndAlgHom`: intertwining of scalar endomorphisms along additive `k`-linear functors `F : C ⥤ D`.
- `CategoryTheory.injective_toSpanSingleton_id_op_iff`, `CategoryTheory.surjective_toSpanSingleton_id_op_iff`, `CategoryTheory.bijective_toSpanSingleton_id_op_iff`, `CategoryTheory.toSpanSingletonIdLinearEquiv_op_apply`: invariance under `Cᵒᵖ` duality.
- `CategoryTheory.scalarEndAlgEquiv`: canonical `k`-algebra equivalence `End E ≃ₐ[k] k` inverse to `Algebra.ofId k (End E)` when `c ↦ c • 𝟙 E` is bijective over a commutative semiring `k`.
- `CategoryTheory.scalarHomPairing`: canonical `k`-bilinear composition pairing `(E ⟶ X) →ₗ[k] (X ⟶ E) →ₗ[k] k` characterized by `scalarHomPairing h X f g • 𝟙 E = f ≫ g`.
- `CategoryTheory.not_surjective_toSpanSingleton_id_biprod_self`, `CategoryTheory.idempotent_eq_zero_or_id_of_bijective_toSpanSingleton_id`, `CategoryTheory.indecomposable_of_bijective_toSpanSingleton_id`, `CategoryTheory.indecomposable_of_bijective_toSpanSingleton_id_of_isDomain`: self-biproduct obstruction, idempotent rigidity, and indecomposability criteria.
- `CategoryTheory.bijective_toSpanSingleton_id_iff_finrank_eq_one`, `CategoryTheory.bijective_toSpanSingleton_id_iff_nonempty_linearEquiv`: division-ring dimension and linear-equivalence characterizations.
- `ModuleCat.selfEndLinearEquiv`, `ModuleCat.selfEndAlgEquiv`, `ModuleCat.selfEndLinearEquiv_eq_toSpanSingletonIdLinearEquiv`, `ModuleCat.selfEndAlgEquiv_eq_scalarEndAlgEquiv`, `ModuleCat.injective_toSpanSingleton_id_prod_self`, `ModuleCat.not_surjective_toSpanSingleton_id_prod_self`, `ModuleCat.finrank_end_self`: concrete constructive equivalences and positive/negative witnesses in `ModuleCat.{u} k`.

**Literature-linked results**

- *theorem, close match* — Indecomposability of objects with scalar endomorphism ring over a connected/domain base ring and 1-dimensionality criterion over a field. (5 declarations; Etingof, Gelaki, Nikshych & Ostrik 2015)

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*


