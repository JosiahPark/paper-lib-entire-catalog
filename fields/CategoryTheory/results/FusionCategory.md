# Fusion Category

Area `PaperLib.CategoryTheory.FusionCategory` of DeepMind's PaperLib: 17 modules, 445 public theorems, 179 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdjointAlgebra` | 84 | Shimizu's Adjoint Algebra, Class Functions, Central Elements, and Categorical Fourier Transform |
| `CenterAdjunction` | 36 | Right Adjunction and Maschke Semisimplicity of the Drinfeld Center |
| `ConjClassFunctoriality` | 25 | Functoriality and Permanence of Fusion-Category Conjugacy Classes |
| `ConjugacyClasses` | 39 | Categorical Conjugacy Classes, Class Sums, and Shimizu Orthogonality |
| `DeligneConjClasses` | 3 | Conjugacy Classes of Deligne Tensor Products |
| `DeligneProduct` | 18 | Categorical Deligne Tensor Product |
| `EquivalenceInvariance` | 17 | Pivotal Functor Preservation and Equivalence Invariance of Modular Invariants |
| `ExternalTensorBox` | 42 | External Tensor Box of Linear Categories |
| `HaradaIdentity` | 6 | Harada's Identity and First Orthogonality for Weakly Integral Fusion Categories |
| `MatRibbon` | 3 | Balanced and Ribbon Structures and Monoidal Functor Lifts on `Mat_` |
| `ModularFactorization` | 14 | Müger Factorization of Modular Fusion Categories |
| `ModularQuantumDouble` | 26 | Modular Quantum Double Equivalence and Central Induction of the Unit |
| `MugerCentralizer` | 24 | Müger Centralizers, $S$-Matrix Characters, and Hermitian Orthogonality |
| `PointedConjClasses` | 6 | Conjugacy Classes of Pointed Fusion Categories and `PointedGradedVec` |
| `PointedModular` | 13 | Universal-Grading Duality and Pointed Müger Centralizers in Modular Categories |
| `Subcategories` | 65 | Fusion Subcategories, Universal Grading Dimensions, Nilpotency, and Weak Integrality |
| `SubcategoryRestriction` | 24 | Restriction of Class Functions and Projection of Conjugacy Class Sums |

### Shimizu's Adjoint Algebra, Class Functions, Central Elements, and Categorical Fourier Transform

`PaperLib.CategoryTheory.FusionCategory.AdjointAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FusionCategory/AdjointAlgebra.lean) · 84 public theorems · 35 definitions · 1,448 lines

For a pivotal fusion category `C` over an algebraically closed field `k` with forgetful functor `Center.forget C : Center C ⥤ C` and right adjoint `Center.induction k C : C ⥤ Center C`, evaluating `Center.induction k C` at `𝟙_ C` produces the central object `adjointCenterObj k C` whose underlying object `adjointObj C = ⨁ S, S.repr ⊗ 𝟙_ C ⊗ S.reprᘁ` carries Shimizu's adjoint algebra structure via the lax monoidal structure of `Center.induction k C`.

**Main declarations**

- `CategoryTheory.leftDimScalar`, `CategoryTheory.rightDimScalar`
- `CategoryTheory.adjointObj`, `CategoryTheory.adjointCenterObj`
- `CategoryTheory.ClassFunctions`, `CategoryTheory.classFunctionsAlgEquivEnd`, `CategoryTheory.irredChar`, `CategoryTheory.irredCharBasis`, `CategoryTheory.splitK0ScalarAlgEquiv`
- `CategoryTheory.CentralElements`, `CategoryTheory.centralIdempotent`, `CategoryTheory.centralIdempotentBasis`, `CategoryTheory.idempotentIntegral`, `CategoryTheory.scaledIntegral`, `CategoryTheory.centralElementChar`
- `CategoryTheory.canonicalPairing`, `CategoryTheory.augmentationChar`, `CategoryTheory.normalizedCointegral`, `CategoryTheory.cfRightAction`, `CategoryTheory.centralAntipode`, `CategoryTheory.shimizuFourier`

**Literature-linked results**

- *theorem, exact match* — Proves the global dimension formula, pairing orthogonality between irreducible characters and central idempotents, idempotence of the normalized cointegral, and explicit Fourier transform evaluation on central idempotents, irreducible characters, and the scaled integral. (7 declarations; Shimizu 2017)

**Sources**: [Shimizu 2017](https://doi.org/10.1016/j.jpaa.2016.12.037), *The monoidal center and the character algebra*; [Shimizu 2016](https://doi.org/10.1093/imrn/rnv394), *On Unimodular Finite Tensor Categories*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*


### Right Adjunction and Maschke Semisimplicity of the Drinfeld Center

`PaperLib.CategoryTheory.FusionCategory.CenterAdjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FusionCategory/CenterAdjunction.lean) · 36 public theorems · 17 definitions · 1,297 lines

Let `C` be a fusion category over an algebraically closed field `k`, with Drinfeld center `Center C`, monoidal forgetful functor `Center.forget C : Center C ⥤ C`, and central induction functor `Center.induction k C : C ⥤ Center C` sending `V` to `⨁ S, S ⊗ V ⊗ Sᘁ` equipped with its dual-basis half-braiding.

**Main declarations**

- `CategoryTheory.Center.inductionUnit`: the unit `𝟭 (Center C) ⟶ forget C ⋙ induction k C`.
- `CategoryTheory.Center.inductionCounit`: the counit `induction k C ⋙ forget C ⟶ 𝟭 C`.
- `CategoryTheory.Center.forgetInductionAdj`: the adjunction `forget C ⊣ induction k C`.
- `CategoryTheory.Center.forgetInductionHomLinearEquiv`: the `k`-linear equivalence `(Z ⟶ (induction k C).obj V) ≃ₗ[k] (Z.1 ⟶ V)`.
- `CategoryTheory.Center.instLaxMonoidalInduction`, `CategoryTheory.Center.instAdditiveInduction`, `CategoryTheory.Center.instLinearInduction`: lax monoidal, additive, and `k`-linear instances for `induction k C`.
- `CategoryTheory.Center.frobeniusPerronDim_forget_induction`: `FPdim (F (R V)) = FPdim C * FPdim V`.
- `CategoryTheory.Center.globalDimScalar`: the scalar of `TauCeti.globalDim C` in `k`.
- `CategoryTheory.Center.maschkeRetractionAux` and `CategoryTheory.Center.maschkeRetraction`: the Maschke averaging retraction splitting the adjunction unit when `globalDim C ≠ 0`.
- `CategoryTheory.Center.isFiniteSemisimpleCategory_of_globalDim_ne_zero`: finite semisimplicity of `Center C`.
- `CategoryTheory.Center.finite_simpleClasses_of_globalDim_ne_zero`: finiteness of `SimpleClasses (Center C)`.
- `CategoryTheory.Center.essentiallySmall_center_of_globalDim_ne_zero`: essential smallness of `Center C`.
- `CategoryTheory.Center.frobeniusPerronDim_center_eq_forget`: `FPdim Z = FPdim Z.1` for `Z : Center C`.
- `CategoryTheory.Center.globalDim_ne_zero_of_isPseudoUnitary`: nonvanishing of `globalDim C` for pseudo-unitary pivotal fusion categories over `ℂ`.

**Literature-linked results**

- *theorem, exact match* — Proves FPdim(F(R(V))) = FPdim(C)·FPdim(V), splitting of the unit, finite semisimplicity and essential smallness of Center C under globalDim C ≠ 0, FPdim(Z) = FPdim(F(Z)), and globalDim C ≠ 0 for complex pivotal pseudo-unitary fusion categories. (7 declarations; Etingof, Nikshych & Ostrik 2005)

**Sources**: [Müger 2003](https://doi.org/10.1016/s0022-4049(02)00248-7), *From subfactors to categories and topology II: The quantum double of tensor categories and subfactors*; [Etingof, Nikshych & Ostrik 2005](https://doi.org/10.4007/annals.2005.162.581), *On fusion categories*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*


### Functoriality and Permanence of Fusion-Category Conjugacy Classes

`PaperLib.CategoryTheory.FusionCategory.ConjClassFunctoriality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FusionCategory/ConjClassFunctoriality.lean) · 25 public theorems · 2 definitions · 822 lines

Establishes permanence and functoriality properties for conjugacy classes, class functions, pseudo-unitarity, positivity, integrality, and Grothendieck-ring commutativity across Deligne tensor products, fusion subcategories, and monoidal equivalences.

**Main declarations**

- `CategoryTheory.essentiallySmall_of_fusion`, `CategoryTheory.frobeniusPerronDim_universe_eq`, `CategoryTheory.frobeniusPerronGlobalDim_universe_eq`, `CategoryTheory.isWeaklyIntegral_universe_iff`, `CategoryTheory.isIntegral_universe_iff`, `CategoryTheory.isPFusion_universe_iff`, `CategoryTheory.comm_splitK0_universe_iff`: universe independence of Frobenius–Perron invariants and `SplitK0` commutativity.
- `CategoryTheory.isPseudoUnitary_deligneProd_iff`, `CategoryTheory.leftDim_deligneProd_eq_frobeniusPerronDim`, `CategoryTheory.isWeaklyIntegral_deligneProd`, `CategoryTheory.isWeaklyIntegral_fullSubcategory`, `CategoryTheory.isIntegral_deligneProd_iff`, `CategoryTheory.isIntegral_fullSubcategory`, `CategoryTheory.isIntegral_iff_of_equivalence`, `CategoryTheory.isWeaklyIntegral_iff_of_equivalence`, `CategoryTheory.comm_splitK0_deligneProd`, `CategoryTheory.comm_splitK0_of_equivalence`, `CategoryTheory.comm_splitK0_fullSubcategory`, `CategoryTheory.isPointedFusion_of_pointedSubcatProp`, `CategoryTheory.isPointedFusion_of_pointedSubgroupProp`, `CategoryTheory.frobeniusPerronGlobalDim_pointedSubcat_deligneProd`: permanence across Deligne products, fusion subcategories, and monoidal equivalences.
- `CategoryTheory.fusionCoeff_map_of_equivalence`, `CategoryTheory.cfEquivOfEquivalence`, `CategoryTheory.cfEquivOfEquivalence_irredChar`, `CategoryTheory.equivConjClassIndex`, `CategoryTheory.classFuncChar_equivConjClassIndex`, `CategoryTheory.frobeniusPerronDim_equivConjClassIndex`: conjugacy-class functoriality under monoidal equivalences.

**Literature-linked results**

- *theorem, exact match* — Establishes permanence of pseudo-unitarity, weak integrality, and integrality under Deligne tensor products, fusion subcategories, and equivalences, and invariance of central characters and conjugacy-class FPdim. (8 declarations; Etingof, Gelaki, Nikshych & Ostrik 2015)

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Shimizu 2017](https://doi.org/10.1016/j.jpaa.2016.12.037), *The monoidal center and the character algebra*


### Categorical Conjugacy Classes, Class Sums, and Shimizu Orthogonality

`PaperLib.CategoryTheory.FusionCategory.ConjugacyClasses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FusionCategory/ConjugacyClasses.lean) · 39 public theorems · 15 definitions · 1,476 lines

Cohen–Westreich / Shimizu categorical conjugacy classes for fusion categories with commutative Grothendieck ring (`∀ x y : SplitK0 C, x * y = y * x`):

1. `ConjClassIndex k C`, multiplicity-free decomposition `adjointCenterObjIso`, primitive orthogonal idempotents `primClassIdem`, and central characters `classFuncChar`.
2. Inverse Fourier class sums `conjClassSum` in `CentralElements k C`, dual-basis pairing, Shimizu second orthogonality, ENO divisibility `FPdim(F(C^j)) ∣ FPdim(C)` for pseudo-unitary categories, and structure constant denominator integrality (`classStructConst`).

**Main declarations**

- `CategoryTheory.ConjClassIndex`, `CategoryTheory.unitConjClassIndex`, `CategoryTheory.adjointCenterObjIso`, `CategoryTheory.primClassIdem`, `CategoryTheory.primClassIdemBasis`, `CategoryTheory.classFuncChar`, `CategoryTheory.existsUnique_conjClassIndex_of_algHom`, `CategoryTheory.classFuncChar_dual_irredChar`, `CategoryTheory.classFuncChar_unitConjClassIndex_irredChar`.
- `CategoryTheory.conjClassSum`, `CategoryTheory.conjClassSumBasis`, `CategoryTheory.scaledIntegral_eq_sum_conjClassSum`, `CategoryTheory.canonicalPairing_primClassIdem_conjClassSum`, `CategoryTheory.centralElementChar_conjClassSum`, `CategoryTheory.primClassIdem_eq_sum_irredChar`, `CategoryTheory.shimizu_second_orthogonality`, `CategoryTheory.exists_pos_nat_eq_frobeniusPerronDim_conjClass`, `CategoryTheory.frobeniusPerronGlobalDim_div_conjClass_eq_sum_norm_sq`, `CategoryTheory.frobeniusPerronDim_conjClass_dvd_frobeniusPerronGlobalDim`, `CategoryTheory.classStructConst`, `CategoryTheory.conjClassSum_mul`, `CategoryTheory.isIntegral_conjClass_classStructConst_eigenvalue`.

**Literature-linked results**

- *theorem, exact match* — Proves multiplicity-free decomposition of the adjoint object, bijective correspondence between algebra homomorphisms on CF(C) and conjugacy classes, Shimizu's second orthogonality relation, FPdim(C^j) ∣ FPdim(C), and algebraic integrality of class-sum eigenvalues. (8 declarations; Shimizu 2017)

**Sources**: [Cohen & Westreich 2011](https://doi.org/10.1080/00927872.2011.617265), *Conjugacy Classes, Class Sums and Character Tables for Hopf Algebras*; [Shimizu 2017](https://doi.org/10.1016/j.jpaa.2016.12.037), *The monoidal center and the character algebra*; [Etingof, Nikshych & Ostrik 2010](https://doi.org/10.1016/j.aim.2010.06.009), *Weakly group-theoretical and solvable fusion categories*


### Conjugacy Classes of Deligne Tensor Products

`PaperLib.CategoryTheory.FusionCategory.DeligneConjClasses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FusionCategory/DeligneConjClasses.lean) · 3 public theorems · 5 definitions · 531 lines

Constructs the canonical `k`-algebra isomorphism between `ClassFunctions k (DeligneProd k C D)` and functions on `ConjClassIndex k C × ConjClassIndex k D`, induces the bijection `deligneConjClassEquiv`, and proves multiplicativity of conjugacy-class Frobenius–Perron dimensions under Deligne tensor products.

**Main declarations**

- `CategoryTheory.cfDeligneAlgEquivPi`, `CategoryTheory.cfDeligneAlgEquivPi_irredChar`: `k`-algebra isomorphism `ClassFunctions k (DeligneProd k C D) ≃ₐ[k] (ConjClassIndex k C × ConjClassIndex k D → k)`.
- `CategoryTheory.deligneConjClassEquiv`, `CategoryTheory.classFuncChar_deligneConjClassEquiv`: canonical bijection `ConjClassIndex k C × ConjClassIndex k D ≃ ConjClassIndex k (DeligneProd k C D)` and character factorization.
- `CategoryTheory.frobeniusPerronDim_deligneConjClassEquiv`: multiplicativity `FPdim(C ⊠ D)^{q} = FPdim(C^{q.1}) * FPdim(D^{q.2})`.

**Literature-linked results**

- *theorem, exact match* — Proves multiplicative factorization of irreducible characters, central characters, and conjugacy-class Frobenius–Perron dimensions under Deligne tensor products. (3 declarations; Burciu 2020)

**Sources**: [Shimizu 2017](https://doi.org/10.1016/j.jpaa.2016.12.037), *The monoidal center and the character algebra*; [Burciu 2020](https://doi.org/10.1007/s00605-020-01427-2), *Conjugacy classes and centralizers for pivotal fusion categories*


### Categorical Deligne Tensor Product

`PaperLib.CategoryTheory.FusionCategory.DeligneProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FusionCategory/DeligneProduct.lean) · 18 public theorems · 17 definitions · 1,098 lines

This module defines the categorical Deligne tensor product `CategoryTheory.DeligneProd k C D := Mat_ (ExternalTensorBox k C D)` of two `k`-linear categories `C` and `D` on top of `ExternalTensorBox` and `MatRibbon`, and establishes its abelian, semisimple, fusion, Frobenius–Perron dimension, categorical $S$-matrix, modularity, and bilinear tensor functor properties over an algebraically closed field `k`.

**Main declarations**

- `CategoryTheory.DeligneProd`, `CategoryTheory.deligneBox`, `CategoryTheory.deligneBoxMap`: the Deligne tensor product and its canonical bilinear embedding `(X, Y) ↦ X ⊠ Y`, with `deligneBoxTensorIso`, `deligneBoxUnitIso`, `deligneBoxBiprodLeft`, `deligneBoxBiprodRight`, and `deligneBoxBiproductIso`.
- `CategoryTheory.deligneProdEquivGraded`, `CategoryTheory.instAbelianDeligneProd`, `CategoryTheory.instIsFiniteSemisimpleCategoryDeligneProd`, `CategoryTheory.instFiniteDimensionalHomDeligneProd`, `CategoryTheory.instSimpleDeligneBox`, `CategoryTheory.instSimpleTensorUnitDeligneProd`, `CategoryTheory.instEssentiallySmallDeligneProd`, `CategoryTheory.deligneSimpleClassesEquiv`: abelianness, finite semisimplicity, essential smallness, and simple-class classification.
- `CategoryTheory.fusionCoeff_deligneProd`, `CategoryTheory.frobeniusPerronDim_deligneBox`, `CategoryTheory.frobeniusPerronGlobalDim_deligneProd`: fusion coefficient and Frobenius–Perron dimension multiplicativity.
- `CategoryTheory.categoricalSMatrix_deligneProd`, `CategoryTheory.isModularCategory_deligneProd_iff`: Kronecker-product formula for the categorical $S$-matrix and permanence of modularity.
- `CategoryTheory.deligneTensorFunctor`, `CategoryTheory.deligneTensorFunctorObjBoxIso`, `CategoryTheory.instMonoidalDeligneTensorFunctor`, `CategoryTheory.deligneTensorFunctorBraided`: additive, `k`-linear, strong monoidal, and braided bilinear tensor lifts out of `DeligneProd k C D`.

**Literature-linked results**

- *theorem, exact match* — Proves multiplicative factorization of fusion coefficients, Frobenius–Perron dimensions, global FPdim, and categorical S-matrices, and proves that C ⊠ D is modular iff both C and D are modular. (5 declarations; Etingof, Gelaki, Nikshych & Ostrik 2015)

**Sources**: [Deligne 2007](https://doi.org/10.1007/978-0-8176-4575-5_3), *Catégories tannakiennes*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Bakalov & Kirillov 2000](https://doi.org/10.1090/ulect/021), *Lectures on Tensor Categories and Modular Functors*


### Pivotal Functor Preservation and Equivalence Invariance of Modular Invariants

`PaperLib.CategoryTheory.FusionCategory.EquivalenceInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FusionCategory/EquivalenceInvariance.lean) · 17 public theorems · 2 definitions · 580 lines

Pivotal preservation for fusion-subcategory inclusions, external tensor box functors, matrix envelope lifts, and Deligne tensor product functors, together with equivalence invariance of categorical Hopf links, $S$-matrices, modularity, pseudo-unitarity, Frobenius–Perron dimensions, pointed subcategories, and universal grading groups.

**Main declarations**

- `CategoryTheory.isPivotal_objectProperty_ι`, `CategoryTheory.isPivotal_externalBoxTensorFunctor`, `CategoryTheory.isPivotal_matLift`, `CategoryTheory.isPivotal_deligneTensorFunctor`.
- `CategoryTheory.hopfLink_map`, `CategoryTheory.endAlgEquivOfSimple_hopfLink_map`, `CategoryTheory.categoricalSMatrix_equiv`, `CategoryTheory.isModularCategory_iff_of_equivalence`, `CategoryTheory.isModularCategory_of_braided_equiv`, `CategoryTheory.isPseudoUnitary_iff_of_equivalence`.
- `CategoryTheory.frobeniusPerronDim_map_of_monoidal`, `CategoryTheory.simpleClasses_dim_eq_of_equivalence`, `CategoryTheory.frobeniusPerronGlobalDim_eq_of_monoidal_equivalence`, `CategoryTheory.invertibleSimpleClassesMulEquivOfMonoidalEquiv`, `CategoryTheory.invertibleSimpleClassesMulEquivOfMonoidalEquiv_coe`, `CategoryTheory.frobeniusPerronGlobalDim_pointedSubcat_eq_of_monoidal_equivalence`.
- `CategoryTheory.universalGradingGroupEquivOfMonoidalEquiv`, `CategoryTheory.universalGradingGroupEquivOfMonoidalEquiv_degree`, `CategoryTheory.natCard_universalGradingGroup_eq_of_monoidal_equivalence`.

**Literature-linked results**

- *theorem, exact match* — Proves pivotal preservation for inclusions and Deligne functors, and proves equivalence invariance of categorical Hopf links, S-matrices, modularity, pseudo-unitarity, FPdim, and universal grading group cardinality. (9 declarations; Etingof, Gelaki, Nikshych & Ostrik 2015)

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Gelaki & Nikshych 2007](https://doi.org/10.1016/j.aim.2007.08.001), *Nilpotent fusion categories*


### External Tensor Box of Linear Categories

`PaperLib.CategoryTheory.FusionCategory.ExternalTensorBox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FusionCategory/ExternalTensorBox.lean) · 42 public theorems · 10 definitions · 1,207 lines

This module constructs the external tensor box `CategoryTheory.ExternalTensorBox k C D` of two `k`-linear categories `C` and `D` over a commutative ring `k`: its objects are pairs `(X, Y)` of objects of `C` and `D`, its morphism modules are tensor products `(X₁ ⟶ X₂) ⊗[k] (Y₁ ⟶ Y₂)`, and composition is induced by the `k`-bilinear map `(f₁ ⊗ₜ g₁) ≫ (f₂ ⊗ₜ g₂) = (f₁ ≫ f₂) ⊗ₜ (g₁ ≫ g₂)`.

**Main declarations**

- `CategoryTheory.ExternalTensorBox`: the external tensor box category with `Category`, `Preadditive`, `Linear k`, `MonoidalCategory`, `MonoidalPreadditive`, `MonoidalLinear k`, `BraidedCategory`, `RigidCategory`, `TauCeti.PivotalCategory`, `TauCeti.SphericalCategory`, `TauCeti.BalancedCategory`, and `TauCeti.RibbonCategory` instances.
- `CategoryTheory.ExternalTensorBox.tmul_comp_tmul`, `CategoryTheory.ExternalTensorBox.isoMk`: pure-tensor composition and componentwise isomorphism constructor.
- `CategoryTheory.ExternalTensorBox.leftTrace_tmul`, `CategoryTheory.ExternalTensorBox.rightTrace_tmul`, `CategoryTheory.ExternalTensorBox.hopfLink_eq_tmul`: multiplicativity of traces and Hopf links.
- `CategoryTheory.externalBoxTensorFunctor`: bilinear functor lift `ExternalTensorBox k C D ⥤ E` with `Additive`, `Functor.Linear k`, `Functor.Monoidal`, and `Functor.Braided` instances.

**Literature-linked results**

- *theorem, exact match* — Proves that left, right, and spherical traces as well as categorical Hopf links factor multiplicatively on pure tensors f ⊗ₜ g. (4 declarations; Etingof, Gelaki, Nikshych & Ostrik 2015)

**Sources**: [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*


### Harada's Identity and First Orthogonality for Weakly Integral Fusion Categories

`PaperLib.CategoryTheory.FusionCategory.HaradaIdentity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FusionCategory/HaradaIdentity.lean) · 6 public theorems · 1 definitions · 931 lines

Establishes two fundamental identities for complex fusion categories `C` with commutative Grothendieck ring `SplitK0 C` under their canonical positive spherical pivotal structure (`leftDim X = FPdim X • 𝟙`):

1. **First orthogonality (dual to Shimizu second orthogonality)**: `∑ j, (FPdim(C^j) / FPdim(C)) * μ_j(χ_{S*}) * μ_j(χ_T) = δ_{S, T}`, and in particular `∑ j, FPdim(C^j) = FPdim(C)`.
2. **Galois action on `ConjClassIndex ℂ C` and Harada's identity** (`[Bur24, Theorem 1]`):
- Under weak integrality, any Galois automorphism `σ` of a finite Galois splitting field over `ℚ` permutes `ConjClassIndex ℂ C` while preserving `FPdim(C^j)`.
- Consequently, `∏ j, FPdim(C^j)⁻¹ • C_j = ∑ S ∈ G(C), ε_S • E_S` with `ε_S ∈ {1, -1}`, and `(∏ j, FPdim(C^j)⁻¹ • C_j) ^ 2 = (FPdim(C_pt) / FPdim(C)) • ∑ j ∈ J_{C_pt}, C_j`.

**Main declarations**

- `CategoryTheory.globalDim_ne_zero_of_leftDim_eq_fpDim`: `globalDim C ≠ 0` under canonical positive pivotal dimensions.
- `CategoryTheory.sum_conjClassDim_div_globalDim_mul_classFuncChar_mul`: first orthogonality.
- `CategoryTheory.sum_frobeniusPerronDim_conjClass`: `∑ j, FPdim(C^j) = FPdim(C)`.
- `CategoryTheory.prod_invDim_smul_conjClassSum_eq_sum_sign_centralIdempotent`: linear Harada product formula.
- `CategoryTheory.prod_invDim_smul_conjClassSum_sq`: Harada's squared identity (`[Bur24, Thm. 1]`).
- `CategoryTheory.prod_conjClassSum_sq`: denominator-cleared form of Harada's identity.

**Literature-linked results**

- *theorem, exact match* — Proves nonvanishing of global dimension under canonical positive pivotal dimensions, first orthogonality of central characters, and ∑_j FPdim(C^j) = FPdim(C). (3 declarations; Shimizu 2017)
- *theorem, exact match* — Proves Burciu's Theorem 1 (Harada's identity): the product of normalized conjugacy class sums equals a signed sum of invertible central idempotents, and its square equals (FPdim(C_pt)/FPdim(C)) times the sum of class sums supported on C_pt. (3 declarations; Burciu 2024)

**Sources**: [Burciu 2024](https://doi.org/10.36045/j.bbms.231026), *On Harada's identity and some other consequences*; [Shimizu 2017](https://doi.org/10.1016/j.jpaa.2016.12.037), *The monoidal center and the character algebra*


### Balanced and Ribbon Structures and Monoidal Functor Lifts on `Mat_`

`PaperLib.CategoryTheory.FusionCategory.MatRibbon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FusionCategory/MatRibbon.lean) · 3 public theorems · 2 definitions · 876 lines

Building on the `R`-linear monoidal, braided, pivotal, and spherical matrix-envelope instances in `PaperLib.CategoryTheory.ModularTensorExtension.EnvelopeRibbon`, this module provides:

1. Entrywise trace and Hopf-link evaluation on embedded singletons (`Mat_.trace_embedding_map_apply` and `Mat_.hopfLink_embedding_apply`).
2. Diagonal balanced twist and ribbon instances on `Mat_ C` (`Mat_.instBalancedCategory` and `Mat_.instRibbonCategory`).
3. Strong monoidal (`Mat_.liftMonoidal`) and braided (`Mat_.liftBraided`) lifts of additive functors along `Mat_.lift : (C ⥤ E) → (Mat_ C ⥤ E)`.

**Main declarations**

- `CategoryTheory.Mat_.braiding_hom_apply_swap`: swap-diagonal entry of `(β_ M N).hom`.
- `CategoryTheory.Mat_.trace_embedding_map_apply`, `CategoryTheory.Mat_.hopfLink_embedding_apply`: singleton trace and Hopf-link preservation under `Mat_.embedding`.
- `CategoryTheory.Mat_.matTwistApp`, `CategoryTheory.Mat_.instBalancedCategory`, `CategoryTheory.Mat_.instRibbonCategory`: diagonal balanced twist and ribbon structure on `Mat_ C`.
- `CategoryTheory.Mat_.liftCoreMonoidal`, `CategoryTheory.Mat_.liftMonoidal`, `CategoryTheory.Mat_.liftBraided`: strong monoidal and braided lifts of additive functors along `Mat_.lift`.

**Literature-linked results**

- *theorem, exact match* — Evaluates swap-diagonal braiding entries and proves that Mat_.embedding preserves categorical traces and Hopf links on singletons. (3 declarations; Turaev 2010)

**Sources**: [Turaev 2010](https://openalex.org/W1521147094), *Quantum Invariants of Knots and 3-Manifolds*; [Bakalov & Kirillov 2000](https://doi.org/10.1090/ulect/021), *Lectures on Tensor Categories and Modular Functors*


### Müger Factorization of Modular Fusion Categories

`PaperLib.CategoryTheory.FusionCategory.ModularFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FusionCategory/ModularFactorization.lean) · 14 public theorems · 4 definitions · 1,118 lines

Müger's prime factorization theorem (`[Müg03, Theorem 4.2]`; `[DGNO10, Theorems 3.10 & 3.13]`) for modular fusion categories and coprime pointed specializations.

**Main declarations**

- `CategoryTheory.deligneTensorFunctorBraidedMugerCentralizer`, `CategoryTheory.isPivotal_deligneTensorFunctor_muger`, `CategoryTheory.finrank_hom_tensor_of_isModularCategory`, `CategoryTheory.finrank_hom_deligneTensorFunctor_simpleBox`, `CategoryTheory.instFaithful_deligneTensorFunctor_muger`, `CategoryTheory.instFull_deligneTensorFunctor_muger`, `CategoryTheory.instSimple_deligneTensorFunctor_muger_simpleBox`, `CategoryTheory.injective_classOf_deligneTensorFunctor_muger`.
- `CategoryTheory.mugerFactorizationEquivOfFpDimMulEq`, `CategoryTheory.isModularCategory_mugerCentralizer_of_fpDim_mul_eq`, `CategoryTheory.ribbonCategory_balancedOfBraidedPivotal_of_spherical`, `CategoryTheory.frobeniusPerronGlobalDim_mul_mugerCentralizer_eq`, `CategoryTheory.mugerFactorizationEquiv`, `CategoryTheory.isModularCategory_mugerCentralizer`.
- `CategoryTheory.frobeniusPerronGlobalDim_mugerCentralizer_pointedSubgroupProp_of_coprime`, `CategoryTheory.pointedMugerFactorizationEquivOfCoprime`, `CategoryTheory.isModularCategory_mugerCentralizer_pointedSubgroupProp_of_coprime`.

**Literature-linked results**

- *theorem, exact match* — Proves FPdim(D) · FPdim(D') = FPdim(C) for any fusion subcategory D of a complex modular fusion category C, and its specialization to coprime pointed subgroups. (2 declarations; Drinfeld, Gelaki, Nikshych & Ostrik 2010)
- *theorem, exact match* — Proves hom-space agreement, essential surjectivity, and modularity of the Müger centralizer D' in Müger's factorization theorem. (5 declarations; Müger 2003)

**Sources**: [Müger 2003](https://doi.org/10.1112/s0024611503014187), *On the Structure of Modular Categories*; [Drinfeld, Gelaki, Nikshych & Ostrik 2010](https://doi.org/10.1007/s00029-010-0017-z), *On braided fusion categories I*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*


### Modular Quantum Double Equivalence and Central Induction of the Unit

`PaperLib.CategoryTheory.FusionCategory.ModularQuantumDouble` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FusionCategory/ModularQuantumDouble.lean) · 26 public theorems · 20 definitions · 1,490 lines

Let `C` be a modular fusion category over an algebraically closed field `k`, with braiding-reversed partner `BraidedRev C` and Drinfeld center `Center C`. Following Müger and Drinfeld–Gelaki–Nikshych–Ostrik, this module constructs the braided strong monoidal embeddings `centerEmbedPos C : C ⥤ Center C` and `centerEmbedRev C : BraidedRev C ⥤ Center C`, proves that their images Müger-centralize each other in `Center C`, assembles the braided bilinear lift `quantumDoubleFunctor k C : DeligneProd k C (BraidedRev C) ⥤ Center C`, proves that it is an equivalence of categories (`quantumDoubleEquiv k C`), and deduces the multiplicity-free decomposition of `(Center.induction k C).obj (𝟙_ C)` into simple summands `Ψ(S ⊠ Sᘁ)` of Frobenius–Perron dimension `FPdim(S)²`.

**Main declarations**

- `CategoryTheory.BraidedRev.simpleClassesEquiv`, `CategoryTheory.BraidedRev.frobeniusPerronDim_eq_unrev`, `CategoryTheory.BraidedRev.frobeniusPerronDim_of`, `CategoryTheory.BraidedRev.frobeniusPerronGlobalDim_eq`.
- `CategoryTheory.centerEmbedPos`, `CategoryTheory.centerEmbedRev`, `CategoryTheory.centerEmbedPos_braidedCentralizes_centerEmbedRev`, `CategoryTheory.quantumDoubleFunctor`, `CategoryTheory.quantumDoubleFunctorObjBoxIso`.
- `CategoryTheory.nonempty_iso_unit_of_braiding_comp_braiding_eq_id`, `CategoryTheory.isTransparent_simple_iff_nonempty_iso_unit`, `CategoryTheory.IsModularCategory.globalDim_ne_zero`, `CategoryTheory.IsModularCategory.isFiniteSemisimpleCategory_center`.
- `CategoryTheory.finrank_hom_centerEmbedPos_centerEmbedRev`, `CategoryTheory.finrank_hom_quantumDoubleFunctor_simpleBox`, `CategoryTheory.quantumDoubleEquiv`, `CategoryTheory.quantumDoubleSimpleClassesEquiv`.
- `CategoryTheory.centerInductionUnitIso`, `CategoryTheory.centerInductionUnitSimpleEquiv`, `CategoryTheory.frobeniusPerronDim_centerInductionUnitSimpleEquiv`.

**Literature-linked results**

- *theorem, exact match* — Proves mutual Müger centralization of C and C^rev in Z(C), triviality of transparent simple objects, globalDim(C) ≠ 0, finite semisimplicity of Z(C), and FPdim(Ψ(S ⊠ S*)) = FPdim(S)². (6 declarations; Müger 2003)

**Sources**: [Müger 2003](https://doi.org/10.1016/s0022-4049(02)00248-7), *From subfactors to categories and topology II: The quantum double of tensor categories and subfactors*; [Drinfeld, Gelaki, Nikshych & Ostrik 2010](https://doi.org/10.1007/s00029-010-0017-z), *On braided fusion categories I*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*


### Müger Centralizers, $S$-Matrix Characters, and Hermitian Orthogonality

`PaperLib.CategoryTheory.FusionCategory.MugerCentralizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FusionCategory/MugerCentralizer.lean) · 24 public theorems · 6 definitions · 853 lines

Let `C` be a braided fusion category. For any object property `P : ObjectProperty C`, the **Müger centralizer** `mugerCentralizerProp P` cuts out all objects `Y : C` satisfying `(β_ X Y).hom ≫ (β_ Y X).hom = 𝟙 (X ⊗ Y)` for every `X` with `P X`.

**Main declarations**

- `CategoryTheory.mugerCentralizerProp`, `CategoryTheory.instIsFusionSubcategoryMugerCentralizer`, `CategoryTheory.mugerCenterProp`, `CategoryTheory.mugerCenterProp_eq_muegerCenterProp`, `CategoryTheory.instIsFusionSubcategoryMugerCenter`, `CategoryTheory.instIsFusionSubcategoryMuegerCenter`.
- `CategoryTheory.hopfLink_fullSubcategory`, `CategoryTheory.categoricalSMatrix_fullSubcategory_apply`, `CategoryTheory.isPseudoUnitary_fullSubcategory`.
- `CategoryTheory.sMatrix_mul_eq_sum_fusionCoeff`, `CategoryTheory.sMatrixChar`, `CategoryTheory.categoricalSMatrix_dual_left`, `CategoryTheory.categoricalSMatrix_dual_right`, `CategoryTheory.nonempty_iso_unit_of_isModularCategory_of_centralizes`, `CategoryTheory.sum_categoricalSMatrix_mul_conj_row`, `CategoryTheory.sum_categoricalSMatrix_mul_conj_col`, `CategoryTheory.categoricalSMatrix_mul_conjTranspose`, `CategoryTheory.sMatrixCharEquiv`.

**Literature-linked results**

- *theorem, exact match* — Proves symmetry of the categorical S-matrix, triviality of the Müger center of a modular category, normalized character multiplication, Hermitian row/column orthogonality, and completeness of S-matrix characters. (8 declarations; Bakalov & Kirillov 2000)

**Sources**: [Müger 2003](https://doi.org/10.1112/s0024611503014187), *On the Structure of Modular Categories*; [Bakalov & Kirillov 2000](https://doi.org/10.1090/ulect/021), *Lectures on Tensor Categories and Modular Functors*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*


### Conjugacy Classes of Pointed Fusion Categories and `PointedGradedVec`

`PaperLib.CategoryTheory.FusionCategory.PointedConjClasses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FusionCategory/PointedConjClasses.lean) · 6 public theorems · 3 definitions · 373 lines

Proves that every conjugacy class in a pointed fusion category over `ℂ` (with commutative `SplitK0`) has Frobenius–Perron dimension `1`, and gives explicit `PointedGradedVec` identifications: central elements `CentralElements k (PointedGradedVec k G ω) ≃ₐ[k] (G → k)`, pointedness, global Frobenius–Perron dimension `Nat.card G`, weak integrality, positive symmetric pivotal left dimensions, and `ConjClassIndex ℂ (PointedGradedVec ℂ G 1) ≃ (G →* ℂˣ)` for finite abelian `G`.

**Main declarations**

- `CategoryTheory.frobeniusPerronDim_conjClass_eq_one_of_isPointedFusion`: every conjugacy class in a pointed complex fusion category has `FPdim = 1`.
- `CategoryTheory.MonoidalCategory.PointedGradedVec.instFintypeSimpleClasses`, `CategoryTheory.MonoidalCategory.PointedGradedVec.instEssentiallySmall`, `CategoryTheory.MonoidalCategory.PointedGradedVec.centralElementsAlgEquivFun`, `CategoryTheory.MonoidalCategory.PointedGradedVec.isPointedFusion`, `CategoryTheory.MonoidalCategory.PointedGradedVec.frobeniusPerronDim_simpleObj`, `CategoryTheory.MonoidalCategory.PointedGradedVec.frobeniusPerronGlobalDim_eq_card`, `CategoryTheory.MonoidalCategory.PointedGradedVec.isWeaklyIntegral`: general `PointedGradedVec k G ω` invariants and central elements algebra.
- `CategoryTheory.MonoidalCategory.PointedGradedVec.leftDim_simpleObj_trivial`, `CategoryTheory.MonoidalCategory.PointedGradedVec.conjClassIndexEquivMonoidHom`: explicit conjugacy-class character identification for abelian `PointedGradedVec ℂ G 1`.

**Literature-linked results**

- *theorem, exact match* — Proves FPdim(C^j) = 1 for every conjugacy class in a pointed complex fusion category with commutative K₀, and proves pointedness, global FPdim = |G|, and weak integrality for PointedGradedVec. (4 declarations; Shimizu 2017)

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Shimizu 2017](https://doi.org/10.1016/j.jpaa.2016.12.037), *The monoidal center and the character algebra*


### Universal-Grading Duality and Pointed Müger Centralizers in Modular Categories

`PaperLib.CategoryTheory.FusionCategory.PointedModular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FusionCategory/PointedModular.lean) · 13 public theorems · 5 definitions · 1,449 lines

This module develops Gelaki–Nikshych universal-grading duality and the dimension, divisibility, and modularity theory of pointed Müger centralizers for complex pseudo-unitary braided fusion categories:

1. **Gelaki–Nikshych universal-grading duality**: commutativity of `universalGradingGroup D` in any braided fusion category, unit-circle $S$-matrix bounds `norm_categoricalSMatrix_invertible_right`, the canonical group isomorphism `invertibleEquivUniversalGradingChar` between `InvertibleSimpleClasses ℂ C` and `universalGradingGroup C →* ℂˣ`, and `|U(C)| = |G(C)| = FPdim(C_pt)` for modular `C`.
2. **Pointed Lagrange divisibility**: `card_subgroup_invertibleSimpleClasses_dvd` proves `|K| ∣ M` for any subgroup `K ≤ InvertibleSimpleClasses ℂ E` when `FPdim(E) = M ∈ ℕ` via central induction idempotents on `Center.inductionObj (𝟙_ E)`.
3. **Pointed Müger centralizers and coprime modularity**: characterization of `(C_pt(H))'` via $S$-matrix entries, `(C_pt)' = C_ad`, the character sum `sum_categoricalSMatrix_div_leftDimChar_subgroup`, the dimension formula `|H| · FPdim((C_pt(H))') = FPdim(C)`, and modularity of `C_pt(H)` whenever `FPdim(C) = |H| · M` with `Nat.Coprime |H| M`.

**Main declarations**

- `CategoryTheory.universalGradingGroup_mul_comm`, `CategoryTheory.norm_categoricalSMatrix_invertible_right`, `CategoryTheory.invertibleEquivUniversalGradingChar`, `CategoryTheory.natCard_universalGradingGroup_eq_card_invertibleSimpleClasses`, `CategoryTheory.frobeniusPerronGlobalDim_pointedSubcat_eq_card_universalGradingGroup`.
- `CategoryTheory.card_subgroup_invertibleSimpleClasses_dvd`.
- `CategoryTheory.mugerCentralizerProp_pointedSubgroupProp_repr_iff`, `CategoryTheory.mugerCentralizerProp_pointedSubcat_eq_adjointSubcat`, `CategoryTheory.sum_categoricalSMatrix_div_leftDimChar_subgroup`, `CategoryTheory.card_mul_frobeniusPerronGlobalDim_mugerCentralizer_pointedSubgroup`, `CategoryTheory.isModularCategory_pointedSubgroupProp_iff`, `CategoryTheory.mugerCenter_pointedSubgroupProp_trivial_of_coprime`, `CategoryTheory.isModularCategory_pointedSubgroupProp_of_coprime`.

**Literature-linked results**

- *theorem, exact match* — Proves commutativity of U(C) for braided fusion categories, unit-circle S-matrix bounds for invertible objects, |U(C)| = |G(C)| = FPdim(C_pt), Lagrange divisibility for pointed subgroups, and (C_pt)' = C_ad. (6 declarations; Gelaki & Nikshych 2007)
- *theorem, exact match* — Proves |H| · FPdim((C_pt(H))') = FPdim(C) and proves that C_pt(H) is modular whenever |H| is coprime to FPdim(C)/|H|. (4 declarations; Drinfeld, Gelaki, Nikshych & Ostrik 2010)

**Sources**: [Gelaki & Nikshych 2007](https://doi.org/10.1016/j.aim.2007.08.001), *Nilpotent fusion categories*; [Drinfeld, Gelaki, Nikshych & Ostrik 2010](https://doi.org/10.1007/s00029-010-0017-z), *On braided fusion categories I*


### Fusion Subcategories, Universal Grading Dimensions, Nilpotency, and Weak Integrality

`PaperLib.CategoryTheory.FusionCategory.Subcategories` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FusionCategory/Subcategories.lean) · 65 public theorems · 25 definitions · 1,484 lines

Fusion subcategories on `ObjectProperty.FullSubcategory`, invertible simple classes and pointed subcategories, adjoint subcategories, universal grading dimension factorization, upper central series and nilpotency, weak integrality, integrality, `p`-fusion categories, and the Etingof–Nikshych–Ostrik quadratic and adjoint integrality theorems under standard Lean axioms via finite Galois closures in `ℂ`.

**Main declarations**

- `simpleSetObjProp`, `IsFusionSubcategory`, `isFusionSubcategory_iff`, `isFusionSubcategory_simpleSetObjProp_iff`, `IsFusionSubcategory.eq_simpleSetObjProp`, `simple_iff_simple_obj`, `simpleClassesFullSubcategoryEquiv`, `fullSubcategoryRigidCategory`, `fullSubcategoryPivotalCategory`, `fullSubcategorySphericalCategory`, `fullSubcategoryBalancedCategory`, `fullSubcategoryRibbonCategory`, `frobeniusPerronDim_fullSubcategory_eq`, `frobeniusPerronGlobalDim_fullSubcategory`, `leftTrace_fullSubcategory`, `leftDim_fullSubcategory`, `rightTrace_fullSubcategory`, `rightDim_fullSubcategory`, `quantumDim_fullSubcategory`.
- `IsInvertibleSimpleClass`, `isInvertibleSimpleClass_iff_nonempty_iso_unit`, `InvertibleSimpleClasses`, `pointedSubcatProp`, `pointedSubgroupProp`, `frobeniusPerronGlobalDim_pointedSubcat`, `frobeniusPerronGlobalDim_pointedSubgroupProp`, `IsPointedFusion`, `IsPerfectFusion`.
- `adjointSubcatProp`, `sum_sq_frobeniusPerronDim_of_degree_eq`, `frobeniusPerronGlobalDim_eq_card_universalGradingGroup_mul_adjoint`, `adjointSimpleClosure`, `upperCentralSeriesSimpleSet`, `IsNilpotentFusion`, `isNilpotentFusion_fullSubcategory`, `isWeaklyIntegral_of_isNilpotentFusion`.
- `IsWeaklyIntegral`, `IsWeaklyIntegral.fpDimNat`, `IsIntegral`, `IsPFusion`, `exists_nat_eq_sq_frobeniusPerronDim_of_isWeaklyIntegral`, `exists_nat_eq_frobeniusPerronDim_of_isAdjoint_of_isWeaklyIntegral`, `isIntegral_adjointSubcat_of_isWeaklyIntegral`.

**Literature-linked results**

- *theorem, exact match* — Proves equidistribution of squared FPdim across universal grading components, FPdim(C) = |U(C)|·FPdim(C_ad), weak integrality of nilpotent fusion categories, FPdim(X)² ∈ ℕ for simple X, and integrality of C_ad for weakly integral fusion categories. (7 declarations; Etingof, Nikshych & Ostrik 2005)

**Sources**: [Gelaki & Nikshych 2007](https://doi.org/10.1016/j.aim.2007.08.001), *Nilpotent fusion categories*; [Etingof, Nikshych & Ostrik 2005](https://doi.org/10.4007/annals.2005.162.581), *On fusion categories*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*


### Restriction of Class Functions and Projection of Conjugacy Class Sums

`PaperLib.CategoryTheory.FusionCategory.SubcategoryRestriction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FusionCategory/SubcategoryRestriction.lean) · 24 public theorems · 10 definitions · 943 lines

Let `C` be a pivotal fusion category over an algebraically closed field `k` with commutative Grothendieck ring `SplitK0 C`, and let `P : ObjectProperty C` be a fusion subcategory (`[IsFusionSubcategory P]`) with underlying category `D := P.FullSubcategory`.

**Main declarations**

- `CategoryTheory.adjointObjProj`, `CategoryTheory.adjointObjIncl`, `CategoryTheory.adjointObjIncl_comp_proj`.
- `CategoryTheory.cfResHom`, `CategoryTheory.cfResHom_injective`, `CategoryTheory.cfResHom_irredChar`, `CategoryTheory.cfResHom_augmentationChar`.
- `CategoryTheory.ceProjHom`, `CategoryTheory.ceProjHom_surjective`, `CategoryTheory.ceProjHom_centralIdempotent`, `CategoryTheory.ceProjHom_idempotentIntegral`, `CategoryTheory.ceProjHom_scaledIntegral`.
- `CategoryTheory.canonicalPairing_cfResHom_ceProjHom`.
- `CategoryTheory.relClassMap`, `CategoryTheory.relClassMap_surjective`, `CategoryTheory.cfResHom_primClassIdem`, `CategoryTheory.ceProjHom_conjClassSum`, `CategoryTheory.ceProjHom_invLeftDim_smul_conjClassSum`.
- `CategoryTheory.subcatSupport`, `CategoryTheory.cfResHom_normalizedCointegral`.

**Literature-linked results**

- *theorem, exact match* — Proves injectivity of cfResHom, surjectivity of ceProjHom and relClassMap, pairing compatibility ⟨π_f(f), a⟩_C = ⟨f, π_e(a)⟩_D, decomposition of restricted primitive idempotents, projection of conjugacy class sums, and normalized cointegral restriction. (7 declarations; Burciu 2020)

**Sources**: [Burciu 2020](https://doi.org/10.1007/s00605-020-01427-2), *Conjugacy classes and centralizers for pivotal fusion categories*; [Shimizu 2017](https://doi.org/10.1016/j.jpaa.2016.12.037), *The monoidal center and the character algebra*


