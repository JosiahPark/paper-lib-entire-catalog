# Module

Area `PaperLib.Algebra.Module` of DeepMind's PaperLib: 32 modules, 1,714 public theorems, 348 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelianSerreClass` | 30 | Serre Classes of Finitely Generated and Finite Abelian Groups |
| `AscentDescent` | 124 | Operator Ascent and Descent, Riesz Decomposition, and Algebraic Weyl–Browder Theory |
| `BaerInjective` | 69 | Baer Multipliers, Closed Submodules, Extending Modules, and the Johnson–Wong Theorem |
| `ClassCover` | 41 | Enochs–Jenda Class Covers, Projective Cover Characterization, and Functorial Lifting |
| `Coneat` | 34 | Coneat and Coclosed Submodules, Retractable Modules, and Max-Projectivity |
| `ExactModuleCategories/ActionAdjunction` | 29 | Action Adjunctions, Dualizable Actions, and Module-Linear Adjoints |
| `ExactModuleCategories/Basic` | 38 | Exact and Coexact Module Categories |
| `ExactModuleCategories/InternalHom` | 22 | Rigid Duality, Regular Actions, and the Internal Hom Criterion |
| `ExactModuleCategories/ModuleFunctors` | 41 | Frobenius Structure and Automatic Exactness of Module Functors |
| `ExtensionCocycle` | 75 | Additivity of the Yoneda Comparison and Symmetric Two-Cocycle Extensions |
| `FittingDecomposition` | 47 | Fitting Kernel-Range Decomposition and Ascent-One Anisotropic Operators |
| `FormalGroupsModules/CartierCurve/Basic` | 75 | Cartier's Curve Theory and Cartier Operators |
| `FormalGroupsModules/CartierCurve/FunctionalEquation` | 16 | Coefficient Descent and Hazewinkel's Second Functional Equation Lemma |
| `FormalGroupsModules/CartierCurve/PTypical` | 10 | p-Typical Formal Group Laws, Cartier Operators, and Cartier–Möbius Projection |
| `FormalGroupsModules/Endomorphism` | 97 | Homomorphism Groups, Endomorphism Rings, Tangent Maps, and Point Actions of Formal Groups |
| `FormalGroupsModules/FormalModule` | 100 | Formal $A$-Modules, Homomorphisms, Strict Isomorphisms, and Rational Linearization |
| `FormalGroupsModules/FrobeniusSeries` | 40 | Lubin–Tate Uniformizers and Frobenius Series |
| `FormalGroupsModules/LubinTate` | 114 | Lubin–Tate Formal $A$-Modules, Endomorphism Algebras, and Division Towers |
| `FormalGroupsModules/PointModule` | 80 | Point Modules and $\mathfrak{a}$-Torsion Submodules of Formal $A$-Modules |
| `GoldieExtending` | 79 | Goldie Torsion, S-Closed Submodules, CLS and Goldie-Extending Modules, and Rational Hulls |
| `InjectiveEnd` | 19 | Utumi's Endomorphism Theorem for Injective Modules and Square-Free Modules |
| `InvolutionCohomology` | 52 | Nine Lemma Diagram Chases and First Cohomology of Linear Involutions |
| `KaplanskySummand` | 39 | Kaplansky's Theorem for $\lambda$-Generated Direct Summands |
| `LaurentDeperiodization` | 66 | Laurent Deperiodization and Homological Shearing Equivalences |
| `LeftPerfect` | 24 | Left T-Nilpotent Ideals and Noncommutative Bass's Theorem P |
| `ProjectiveCover` | 37 | Semiperfect and Left Perfect Rings, Trace Ideals, Heller Stabilization, and Connected Spectra |
| `RelativeEklof` | 12 | Relative Eklof's Lemma and Special `Ext¹`-Preenvelopes in Module Categories |
| `RelativeOjective` | 60 | Relative Injectivity, Ojective Modules, and Ejective Modules |
| `StableEndomorphism` | 73 | Factoring-Through-Free Ideals and Stable Endomorphism Rings |
| `TorsionTower` | 56 | Polynomial Torsion Width, Cyclic Tor Products, and Three-Tower Gysin Bounds |
| `Torsionless` | 36 | Torsionless Modules, Stable Modules, Martsinkovsky's Theorem, and the Baer–Specker Theorem |
| `UnitSectionSplitting` | 79 | Unit-Scaled Section Splittings, Idempotent Decompositions, and Modular Coprime Splittings |

### Serre Classes of Finitely Generated and Finite Abelian Groups

`PaperLib.Algebra.Module.AbelianSerreClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/AbelianSerreClass.lean) · 30 public theorems · 5 definitions · 509 lines

This module develops Serre's theory of the Serre ring $\mathcal{C}_{\mathrm{fg}}$ of finitely generated abelian groups (`Module.Finite ℤ A`) and its two-sided torsion tensor ideal $\mathcal{C}_{\mathrm{fin}}$ of finite abelian groups (`Finite A`) (Serre 1953; Weibel 1994). All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Algebra.Module.AbelianSerreClass.addMonoidHomIntLinearEquiv`: canonical `ℤ`-linear equivalence `(A →+ B) ≃ₗ[ℤ] (A →ₗ[ℤ] B)`.
- `PaperLib.Algebra.Module.AbelianSerreClass.isFinitelyGeneratedObj`: categorical `ObjectProperty AddCommGrpCat.{u}` cutting out $\mathcal{C}_{\mathrm{fg}}$.
- `PaperLib.Algebra.Module.AbelianSerreClass.ratTensorProdEquiv`: canonical `ℚ`-linear equivalence `(ℚ ⊗[ℤ] (A × B)) ≃ₗ[ℚ] (ℚ ⊗[ℤ] A) × (ℚ ⊗[ℤ] B)`.
- `PaperLib.Algebra.Module.AbelianSerreClass.isFiniteAbelianObj`: categorical `ObjectProperty AddCommGrpCat.{u}` cutting out $\mathcal{C}_{\mathrm{fin}}$.
- `PaperLib.Algebra.Module.AbelianSerreClass.InfiniteBooleanTorsion`: the countable Boolean torsion group `⨁ (_ : ℕ), ZMod 2`.

**Main results**

- `finite_int_iff_isNoetherian`, `finite_int_submodule`, `finite_int_addSubgroup`, `finite_int_of_injective`, `finite_int_quotient_addSubgroup`, `finite_int_of_exact`, `finite_int_of_coker_ker_five_exact`, `finite_int_of_five_term_exact`, `finite_int_tensorProduct`, `finite_rat_ratTensor`, `finite_int_linearMap`, `finite_int_addMonoidHom`, `finite_int_prod`, `finite_int_directSum`, `prop_isFinitelyGeneratedObj_iff`, `isSerreClass_isFinitelyGeneratedObj`: closure and Serre ring properties of $\mathcal{C}_{\mathrm{fg}}$.
- `finite_of_exact`, `finite_iff_fg_and_torsion`, `subsingleton_ratTensor_iff_isTorsion`, `finite_iff_fg_and_subsingleton_ratTensor`, `finite_iff_fg_and_finrank_ratTensor_eq_zero`, `finite_tensorProduct_of_left`, `finite_tensorProduct_of_right`, `prop_isFiniteAbelianObj_iff`, `isSerreClass_isFiniteAbelianObj`: torsion and rationalization characterizations, two-sided tensor ideal closure, and Serre class structure of $\mathcal{C}_{\mathrm{fin}}$.
- `isTorsion_infiniteBooleanTorsion`, `subsingleton_ratTensor_infiniteBooleanTorsion`, `not_finite_infiniteBooleanTorsion`: sharpness counterexample showing `Module.Finite ℤ` is indispensable in the rationalization criteria.

**Literature-linked results**

- *theorem, close match* — Proves Serre class axioms for finitely generated and finite abelian groups, five-term exactness closure, Hom/tensor/direct-sum closure, rational tensor torsion equivalence, and sharpness of finite generation. (30 declarations; Serre 1953; Weibel 1994)

**Sources**: [Serre 1953](https://doi.org/10.2307/1969789), *Groupes d'homotopie et classes de groupes abéliens*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Operator Ascent and Descent, Riesz Decomposition, and Algebraic Weyl–Browder Theory

`PaperLib.Algebra.Module.AscentDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/AscentDescent.lean) · 124 public theorems · 19 definitions · 1,003 lines

This module develops operator ascent and descent, Riesz direct-sum decompositions, and algebraic Fredholm, Weyl, and Browder index theory on `PaperLib.RingTheory.SimpleModule.DuoModule`, `Mathlib.Algebra.Module.LinearMap.Index`, and `TauCeti.Algebra.Module.LinearMap.Index`:

1. **Operator ascent and descent** (`Module.End.HasAscentAt`, `Module.End.HasFiniteAscent`, `Module.End.HasDescentAt`, `Module.End.HasFiniteDescent`, `Module.End.ascent`, `Module.End.descent`): stabilization, disjointness, conjugation and product laws, values on $0$ and $1$, and finiteness on Noetherian and Artinian modules over semirings.
2. **Kaashoek–Taylor equality and Riesz decomposition** (`Module.End.ascent_eq_descent`, `Module.End.rieszDecompositionEquiv`): codisjointness, equality of finite ascent and descent, and the Riesz equivalence $M \simeq_R \ker(T^p) \times \mathrm{im}(T^p)$ over rings.
3. **Algebraic Fredholm, Weyl, and Browder operators** (`LinearMap.nullity`, `LinearMap.deficiency`, `LinearMap.IsFredholmLinearMap`, `LinearMap.IsWeylLinearMap`, `LinearMap.IsBrowderLinearMap`): $\mathbb{N}_\infty$ nullity and deficiency, bridges to `LinearMap.index`, composition laws, the Browder $\implies$ Weyl $\implies$ Fredholm hierarchy, Aiena's index inequalities, and nontrivial shift witnesses.

**Main declarations**

- `Module.End.HasAscentAt`, `Module.End.HasFiniteAscent`, `Module.End.HasDescentAt`, `Module.End.HasFiniteDescent`, `Module.End.ascent`, `Module.End.descent`, `Module.End.ascent_eq_descent`, `Module.End.rieszDecompositionEquiv`
- `LinearMap.nullity`, `LinearMap.deficiency`, `LinearMap.HasFiniteKernel`, `LinearMap.HasFiniteCokernel`, `LinearMap.IsFredholmLinearMap`, `LinearMap.IsWeylLinearMap`, `LinearMap.IsBrowderLinearMap`
- `Module.End.nilpotentShift`, `Module.End.finsuppRightShift`, `Module.End.finsuppLeftShift`

**Literature-linked results**

- *theorem, close match* — Stabilization, Riesz decomposition, and algebraic Fredholm–Weyl–Browder index theorems for module endomorphisms. (124 declarations; Taylor 1966; Lay 1970)

**Sources**: [Aiena 2004](https://doi.org/10.1007/1-4020-2525-4), *Fredholm and Local Spectral Theory, with Applications to Multipliers*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Taylor 1966](https://doi.org/10.1007/bf02052483), *Theorems on ascent, descent, nullity and defect of linear operators*; [Lay 1970](https://doi.org/10.1007/bf01351564), *Spectral analysis using ascent, descent, nullity and defect*


### Baer Multipliers, Closed Submodules, Extending Modules, and the Johnson–Wong Theorem

`PaperLib.Algebra.Module.BaerInjective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/BaerInjective.lean) · 69 public theorems · 6 definitions · 956 lines

This module develops three pillars of homological and submodule-lattice module theory:

1. **Baer multipliers and Baer's criterion**: `Ideal.IsBaerMultiplier`, closure under `0`, `+`, `-`, subtraction, commuting scalars, and linear maps, uniqueness modulo `(0 :_M I)` (`Ideal.torsionOf`, `Submodule.torsionBySet`), `Ideal.IsBaerMultiplier.extension`, and Baer's multiplier criteria for `Module.Baer` and `Module.Injective`.
2. **Closed submodules, relative complements, Sandomierski's theorem, and extending (`CS`) modules**: `Submodule.IsClosedSubmodule`, closure of `⊥`, `⊤`, and `IsCompl` summands, Zorn relative complements and closed essential extensions, Sandomierski's reciprocity and **transitivity theorem**, and `Module.IsExtending` with closed-summand equivalence, `LinearEquiv` invariance, `[Module.Injective R M]` instance, and direct-summand inheritance.
3. **Quasi-injective modules and the Johnson–Wong theorem**: `Module.IsQuasiInjective`, monomorphism lifting, `LinearEquiv` and `IsCompl` permanence, left minimality of essential monomorphisms, the **Johnson–Wong theorem** (`Module.isQuasiInjective_iff_isFullyInvariant_range`), `IsQuasiInjective → IsExtending`, and `[Nontrivial]` separation witnesses over `ℤ`.

**Main declarations**

- `Ideal.IsBaerMultiplier`, `Ideal.IsBaerMultiplier.extension`, `Ideal.exists_linearMap_comp_subtype_eq_iff_exists_isBaerMultiplier`, `Module.baer_iff_forall_isBaerMultiplier`, `Module.injective_iff_forall_isBaerMultiplier`.
- `Submodule.IsClosedSubmodule`, `Submodule.exists_le_isClosedSubmodule_and_isEssential`, `Submodule.exists_maximal_disjoint`, `Submodule.isClosedSubmodule_iff_exists_maximal_disjoint`, `Submodule.IsClosedSubmodule.trans`, `Module.IsExtending`, `Module.isExtending_iff_forall_isClosedSubmodule_exists_isCompl`, `Module.Injective.instIsExtending`, `Module.IsExtending.of_isCompl`.
- `Module.IsQuasiInjective`, `LinearEquiv.isQuasiInjective_iff`, `Module.IsQuasiInjective.of_isCompl`, `Module.isQuasiInjective_iff_isFullyInvariant_range`, `Module.IsQuasiInjective.instIsExtending`, `Module.isQuasiInjective_int_zmod_four`, `Module.not_injective_int_zmod_four`, `Submodule.not_isClosedSubmodule_two_smul_top_zmod_four`, `Module.not_isExtending_int_prod_zmod_two`, `Module.not_isQuasiInjective_int_prod_zmod_two`, `Module.isExtending_int_int`, `Module.not_isQuasiInjective_int_int`.

**Literature-linked results**

- *theorem, close match* — Baer's criterion, closure properties of Baer multipliers, and the Johnson–Wong characterization of quasi-injectivity. (69 declarations; Baer 1940; Johnson & Wong 1961)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Baer 1940](https://doi.org/10.1090/s0002-9904-1940-07306-9), *Abelian groups that are direct summands of every containing abelian group*; [Johnson & Wong 1961](https://doi.org/10.1112/jlms/s1-36.1.260), *Quasi-Injective Modules and Irreducible Rings*


### Enochs–Jenda Class Covers, Projective Cover Characterization, and Functorial Lifting

`PaperLib.Algebra.Module.ClassCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/ClassCover.lean) · 41 public theorems · 5 definitions · 486 lines

Following Enochs and Jenda's relative homological algebra over an arbitrary associative unital ring `R` (in exact dual analogy with relative injectivity and class envelopes), this module develops relative projectivity, right minimality, precovers, and `P`-covers of left `R`-modules, proves uniqueness of `P`-covers up to `R`-linear isomorphism, characterizes `TauCeti.IsProjectiveCover` as a cover with respect to the class of projective modules, establishes functorial lifting and epimorphic/isomorphic permanence between projective covers, and records separation witnesses showing that precovers need not be right minimal. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `LinearMap.IsRelProjective`: relative projectivity (`E`-projectivity) of an `R`-linear map `u : K →ₗ[R] M` with respect to a left `R`-module `E`.
- `LinearMap.HasClassRelProjectivity`: relative projectivity of `u : K →ₗ[R] M` with respect to every module in a class `P` of left `R`-modules.
- `LinearMap.IsRightMinimal`: right minimality of an `R`-linear map `u : A →ₗ[R] M` (every endomorphism `φ : A →ₗ[R] A` with `u.comp φ = u` is bijective).
- `LinearMap.IsPrecover`, `LinearMap.IsCover`: Enochs–Jenda `P`-precovers and right-minimal `P`-covers of a left `R`-module.

**Main results**

- `LinearMap.IsCover.bijective_of_comp_eq`, `LinearMap.IsCover.exists_linearEquiv`: uniqueness of `P`-covers up to `R`-linear isomorphism commuting with the cover maps.
- `TauCeti.IsProjectiveCover.isRightMinimal`, `TauCeti.isProjectiveCover_iff_isCover`: cross-universe right minimality of projective covers and equivalence between `TauCeti.IsProjectiveCover` and `LinearMap.IsCover` for the class of projective left `R`-modules.
- `TauCeti.IsProjectiveCover.exists_lift`, `TauCeti.IsProjectiveCover.surjective_of_comp_eq`, `TauCeti.IsProjectiveCover.bijective_of_comp_eq_of_bijective`: functorial lifting across arbitrary linear maps and permanence of surjectivity and bijectivity for lifts between projective covers.
- `LinearMap.not_isRightMinimal_fst_of_nontrivial`, `LinearMap.not_isCover_fst_of_nontrivial`, `LinearMap.isCover_id_rat`, `LinearMap.isPrecover_fst_rat`, `LinearMap.not_isRightMinimal_fst_rat`, `LinearMap.not_isCover_fst_rat`: failure of right minimality for `LinearMap.fst R M M` over nontrivial modules and concrete separation witnesses over `ℚ`.

**Literature-linked results**

- *theorem, close match* — Wakamatsu-type uniqueness, direct-summand retractions, and characterization of projective covers via superfluous kernels. (41 declarations; Enochs 1981; Anderson & Fuller 1992)

**Sources**: [Enochs & Jenda 2000](https://doi.org/10.1515/9783110803662), *Relative Homological Algebra*; [Göbel & Trlifaj 2006](https://doi.org/10.1515/9783110199727), *Approximations and Endomorphism Algebras of Modules*; [Enochs 1981](https://doi.org/10.1007/bf02760849), *Injective and flat covers, envelopes and resolvents*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*


### Coneat and Coclosed Submodules, Retractable Modules, and Max-Projectivity

`PaperLib.Algebra.Module.Coneat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/Coneat.lean) · 34 public theorems · 4 definitions · 850 lines

This module develops four interrelated notions in module theory over associative rings:

1. **Coneat submodules (`PaperLib.Submodule.IsConeat`)**: a submodule `N ≤ M` is coneat if every linear map `N →ₗ[R] S` into a simple module extends to `M →ₗ[R] S`. We establish universe independence via `isSimpleModule_iff_quot_maximal`, linear-equivalence invariance, and closure under direct summands (`⊥`, `⊤`, `IsCompl`).
2. **Coclosed submodules (`PaperLib.Submodule.IsCoclosed`)**: a submodule `N ≤ M` is coclosed if for every `K ≤ N` with `N.map K.mkQ` superfluous in `M ⧸ K`, one has `K = N`. We prove that every coclosed submodule is coneat (`PaperLib.Submodule.IsCoclosed.isConeat`), and conversely every finitely generated coneat submodule is coclosed (`PaperLib.Submodule.IsConeat.isCoclosed_of_fg`), yielding the finitely generated equivalence `PaperLib.Submodule.isConeat_iff_isCoclosed_of_fg`.
3. **Retractable and coretractable modules (`Module.IsRetractable`, `PaperLib.Module.IsCoretractable`)**: an equivalence (`PaperLib.Module.isRetractable_iff_exists_linearMap_ne_zero`) characterizing the canonical `Module.IsRetractable` (from `PaperLib.RingTheory.Idempotents.EndomorphismBaer`) via nonzero homomorphisms `M →ₗ[R] K` into every nonzero submodule, together with an existential characterization (`PaperLib.Module.isCoretractable_iff_exists_ne_zero`) of `PaperLib.Module.IsCoretractable` (from `PaperLib.RingTheory.Injective.SemiInjective`) and `LinearEquiv` transfer laws for both properties.
4. **Max-projective modules (`PaperLib.Module.IsMaxProjective`)**: modules whose maps to simple quotients `R ⧸ m` lift along `m.mkQ` (equivalently along any epimorphism onto a simple module), permanence under projectivity, binary and finite indexed products, direct sums, retracts, and `LinearEquiv`, and lifting modulo the Jacobson radical `Ring.jacobson R` when `R ⧸ Ring.jacobson R` is semisimple (`PaperLib.Module.IsMaxProjective.exists_comp_mkQ_jacobson_eq`).
5. **Integral and rational separation witnesses**: concrete `[Nontrivial]` witnesses over `ℤ`, `ℚ`, and `ZMod 2`.

**Main definitions**

- `PaperLib.Submodule.IsConeat`: coneat submodules extending maps into simple modules.
- `PaperLib.Submodule.IsCoclosed`: coclosed submodules with no proper superfluous quotient cover.
- `PaperLib.Module.IsMaxProjective`: modules lifting maps into simple quotients `R ⧸ m`.

**Main results**

- `PaperLib.Submodule.IsConeat.exists_extend`, `PaperLib.Submodule.isConeat_iff_univ`, `PaperLib.Submodule.isConeat_map_equiv_iff`, `PaperLib.Submodule.IsConeat.of_isCompl`, `PaperLib.Submodule.isCoclosed_map_equiv_iff`, `PaperLib.Submodule.IsCoclosed.of_isCompl`, `PaperLib.Submodule.IsCoclosed.isConeat`, `PaperLib.Submodule.IsConeat.isCoclosed_of_fg`, `PaperLib.Submodule.isConeat_iff_isCoclosed_of_fg`.
- `PaperLib.Module.isRetractable_iff_exists_linearMap_ne_zero`, `PaperLib.LinearEquiv.isRetractable_iff`, `PaperLib.Module.isCoretractable_iff_exists_ne_zero`, `PaperLib.LinearEquiv.isCoretractable_iff`.
- `PaperLib.Module.IsMaxProjective.exists_lift_of_surjective`, `PaperLib.Module.isMaxProjective_iff_forall_isSimpleModule`, `PaperLib.Module.Projective.toIsMaxProjective`, `PaperLib.Module.IsMaxProjective.of_leftInverse`, `PaperLib.Module.IsMaxProjective.of_isCompl`, `PaperLib.Module.IsMaxProjective.prod`, `PaperLib.Module.IsMaxProjective.pi`, `PaperLib.Module.IsMaxProjective.directSum`, `PaperLib.LinearEquiv.isMaxProjective_iff`, `PaperLib.Module.IsMaxProjective.exists_comp_mkQ_jacobson_eq`.

**Literature-linked results**

- *theorem, close match* — Universe invariance, quotient-superfluity characterizations, and closure properties of coneat submodules and max-projective modules. (34 declarations; Crivei 2013; Khuri 1991)

**Sources**: [Wisbauer 2018](https://doi.org/10.1201/9780203755532), *Foundations of Module and Ring Theory*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Crivei 2013](https://doi.org/10.1017/s0004972713000622), *Neat and coneat submodules of modules over commutative rings*; [Khuri 1991](https://doi.org/10.1017/s000497270002877x), *Nonsingular retractable modules and their endomorphism rings*


### Action Adjunctions, Dualizable Actions, and Module-Linear Adjoints

`PaperLib.Algebra.Module.ExactModuleCategories.ActionAdjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/ExactModuleCategories/ActionAdjunction.lean) · 29 public theorems · 6 definitions · 846 lines

Given a monoidal category `C` acting on the left on a category `M`, any exact pairing `ExactPairing X Y` in `C` induces an adjunction `actionLeft M Y ⊣ actionLeft M X` on `M`. Consequently, left/right dualizable objects act by left/right adjoint endofunctors (preserving all colimits/epimorphisms and limits/monomorphisms respectively, as well as additivity when `M` is preadditive with binary biproducts), and rigid actions preserve projective and injective objects.

**Main declarations**

- `PaperLib.CategoryTheory.MonoidalCategory.MonoidalLeftAction.actionLeftHomEquiv`: hom-set equivalence `(Y ⊙ₗ A ⟶ B) ≃ (A ⟶ X ⊙ₗ B)` attached to `ExactPairing X Y`.
- `PaperLib.CategoryTheory.MonoidalCategory.MonoidalLeftAction.actionLeftAdjunction`: the adjunction `actionLeft M Y ⊣ actionLeft M X` attached to `ExactPairing X Y`.
- `PaperLib.CategoryTheory.MonoidalCategory.MonoidalLeftAction.isRightAdjoint_actionLeft` and `PaperLib.CategoryTheory.MonoidalCategory.MonoidalLeftAction.isLeftAdjoint_actionLeft`: action by an object with a right (resp. left) dual is a right (resp. left) adjoint endofunctor.
- `PaperLib.CategoryTheory.MonoidalCategory.MonoidalLeftAction.additive_actionLeft_of_hasRightDual` and `PaperLib.CategoryTheory.MonoidalCategory.MonoidalLeftAction.additive_actionLeft_of_hasLeftDual`: additivity of dualizable action endofunctors on preadditive categories with binary biproducts.
- `PaperLib.CategoryTheory.MonoidalCategory.MonoidalLeftAction.projective_actionObj_of_exactPairing` and `PaperLib.CategoryTheory.MonoidalCategory.MonoidalLeftAction.projective_actionObj_of_leftRigid`, `PaperLib.CategoryTheory.MonoidalCategory.MonoidalLeftAction.injective_actionObj_of_exactPairing` and `PaperLib.CategoryTheory.MonoidalCategory.MonoidalLeftAction.injective_actionObj_of_rightRigid`: preservation of projective and injective objects under dualizable/rigid actions.
- `PaperLib.CategoryTheory.MonoidalCategory.MonoidalLeftAction.instLaxLeftLinearActionRight`, `PaperLib.CategoryTheory.MonoidalCategory.MonoidalLeftAction.instOplaxLeftLinearActionRight`, `PaperLib.CategoryTheory.MonoidalCategory.MonoidalLeftAction.instLeftLinearActionRight`: canonical strong left `C`-linear structure on the orbit functor `actionRight C X : C ⥤ M` (`c ↦ c ⊙ₗ X`).
- `PaperLib.CategoryTheory.Functor.LaxLeftLinear.ext` and `PaperLib.CategoryTheory.Functor.OplaxLeftLinear.ext`: extensionality of lax and oplax left `C`-linear structures by their lineators.
- `PaperLib.CategoryTheory.Adjunction.leftAdjointOplaxLeftLinear`, `PaperLib.CategoryTheory.Adjunction.rightAdjointLaxLeftLinear_leftAdjointOplaxLeftLinear`, `PaperLib.CategoryTheory.Adjunction.leftAdjointOplaxLeftLinear_rightAdjointLaxLeftLinear`, `PaperLib.CategoryTheory.Adjunction.oplaxLeftLinearEquivLaxLeftLinear`: oplax left-linear structure on the left adjoint of a lax left-linear functor and mutually inverse mate bijection between `F.OplaxLeftLinear C` and `G.LaxLeftLinear C`.
- `PaperLib.CategoryTheory.Adjunction.isIso_rightAdjointLaxLeftLinear_μₗ`, `PaperLib.CategoryTheory.Adjunction.rightAdjointLeftLinear`, `PaperLib.CategoryTheory.Adjunction.isIso_leftAdjointOplaxLeftLinear_δₗ`, `PaperLib.CategoryTheory.Adjunction.leftAdjointLeftLinear`: invertibility of adjoint lineators for dualizable objects and strong left-linearity of adjoints over rigid monoidal categories.

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Ostrik 2003](https://doi.org/10.1007/s00031-003-0515-6), *Module categories, weak Hopf algebras and modular invariants*


### Exact and Coexact Module Categories

`PaperLib.Algebra.Module.ExactModuleCategories.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/ExactModuleCategories/Basic.lean) · 38 public theorems · 5 definitions · 685 lines

Let a monoidal category `C` act on the left on a category `M`. Following Etingof and Ostrik, `M` is an *exact* (resp. *coexact*) module category over `C` if acting by any projective (resp. injective) object of `C` sends every object of `M` to a projective (resp. injective) object of `M`. We also formulate the relative counterparts `PaperLib.ExactStructure.IsExactModule` and `PaperLib.ExactStructure.IsCoexactModule` for Quillen exact structures on additive categories, calibrate them against the canonical abelian and split exact structures, establish invariance under left-linear equivalences and restriction to invariant full subcategories, prove the projective-unit, short-exact-splitting, and finite-semisimple criteria, and exhibit concrete `[Nontrivial]` positive and negative algebraic separation witnesses for both exactness and coexactness on `ModuleCat ℚ` and `ModuleCat ℤ`.

**Main declarations**

- `PaperLib.CategoryTheory.IsExactModuleCategory`, `PaperLib.CategoryTheory.isExactModuleCategory_iff`: `P ⊙ₗ X` is projective whenever `P : C` is projective.
- `PaperLib.CategoryTheory.IsCoexactModuleCategory`, `PaperLib.CategoryTheory.isCoexactModuleCategory_iff`: `I ⊙ₗ X` is injective whenever `I : C` is injective.
- `PaperLib.ExactStructure.IsExactModule`, `PaperLib.ExactStructure.isExactModule_iff`: relative exactness with respect to Quillen exact structures on `C` and `M`.
- `PaperLib.ExactStructure.IsCoexactModule`, `PaperLib.ExactStructure.isCoexactModule_iff`: relative coexactness with respect to Quillen exact structures on `C` and `M`.
- `PaperLib.ExactStructure.abelian_isExactModule_iff`, `PaperLib.ExactStructure.abelian_isCoexactModule_iff`, `PaperLib.ExactStructure.split_isExactModule`, `PaperLib.ExactStructure.split_isCoexactModule`: calibrations for canonical abelian and split Quillen exact structures.
- `PaperLib.CategoryTheory.Equivalence.isExactModuleCategory_iff`, `PaperLib.CategoryTheory.Equivalence.isCoexactModuleCategory_iff`, `PaperLib.CategoryTheory.Equivalence.isExactModuleCategory_transport_iff`, `PaperLib.CategoryTheory.Equivalence.isCoexactModuleCategory_transport_iff`: invariance under left-linear equivalences and transported actions.
- `PaperLib.CategoryTheory.ObjectProperty.isExactModuleCategory_fullSubcategory`, `PaperLib.CategoryTheory.ObjectProperty.isCoexactModuleCategory_fullSubcategory`: restriction to stable full subcategories whose inclusion preserves epimorphisms (resp. monomorphisms).
- `PaperLib.CategoryTheory.isExactModuleCategory_of_forall_projective`, `PaperLib.CategoryTheory.isCoexactModuleCategory_of_forall_injective`, `PaperLib.CategoryTheory.projective_of_isExactModuleCategory_of_projective_unit`, `PaperLib.CategoryTheory.isExactModuleCategory_iff_forall_projective_of_projective_unit`, `PaperLib.CategoryTheory.injective_of_isCoexactModuleCategory_of_injective_unit`, `PaperLib.CategoryTheory.isCoexactModuleCategory_iff_forall_injective_of_injective_unit`: when `𝟙_ C` is projective (resp. injective), exactness (resp. coexactness) holds if and only if every object of `M` is projective (resp. injective).
- `PaperLib.CategoryTheory.forall_projective_iff_forall_shortExact_splitting`, `PaperLib.CategoryTheory.forall_injective_iff_forall_shortExact_splitting`, `PaperLib.CategoryTheory.forall_projective_iff_forall_injective`, `PaperLib.CategoryTheory.tfae_forall_projective_shortExact_splitting_injective`, and `isExactModuleCategory_and_isCoexactModuleCategory_of_forall_shortExact_splitting` (in `PaperLib.CategoryTheory`): in any abelian category `M`, all objects being projective, all short exact sequences splitting, and all objects being injective are equivalent, implying both exactness and coexactness over any acting monoidal category `C`.
- `PaperLib.IsFiniteSemisimpleCategory.isExactModuleCategory`, `PaperLib.IsFiniteSemisimpleCategory.isCoexactModuleCategory`: every finite semisimple abelian category is both exact and coexact over any acting monoidal category.
- `PaperLib.CategoryTheory.instNontrivialModuleCat`, `PaperLib.CategoryTheory.isEmpty_iso_zero_of_self_moduleCat`, `PaperLib.CategoryTheory.isEmpty_iso_zero_tensorUnit_moduleCat`, `PaperLib.CategoryTheory.isExactModuleCategory_moduleCat_of_field`, `PaperLib.CategoryTheory.isCoexactModuleCategory_moduleCat_of_field`, `PaperLib.CategoryTheory.projective_tensorUnit_moduleCat`, `PaperLib.CategoryTheory.not_projective_moduleCat_zmod_two`, `PaperLib.CategoryTheory.not_injective_moduleCat_int`, `PaperLib.CategoryTheory.not_isExactModuleCategory_moduleCat_int_self`, `PaperLib.CategoryTheory.instProjectiveDiscrete`, `PaperLib.CategoryTheory.instInjectiveDiscrete`, `PaperLib.CategoryTheory.not_isExactModuleCategory_discrete_moduleCat_int`, `PaperLib.CategoryTheory.not_isCoexactModuleCategory_discrete_moduleCat_int`, `PaperLib.CategoryTheory.exists_nontrivial_isExactModuleCategory`, `PaperLib.CategoryTheory.exists_nontrivial_not_isExactModuleCategory`, `PaperLib.CategoryTheory.exists_nontrivial_isCoexactModuleCategory`, `PaperLib.CategoryTheory.exists_nontrivial_not_isCoexactModuleCategory`, `PaperLib.CategoryTheory.exists_nontrivial_isExactModule_and_isCoexactModule`, `PaperLib.CategoryTheory.exists_nontrivial_not_isExactModule`, `PaperLib.CategoryTheory.exists_nontrivial_not_isCoexactModule`: categorical non-isomorphism `0 ≇ R` over nontrivial rings and concrete `[Nontrivial]` algebraic separation witnesses on `ModuleCat`.

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Ostrik 2003](https://doi.org/10.1007/s00031-003-0515-6), *Module categories, weak Hopf algebras and modular invariants*; [Bühler 2010](https://doi.org/10.1016/j.exmath.2009.04.004), *Exact categories*; [Quillen 1973](https://doi.org/10.1007/bfb0067053), *Higher algebraic K-theory: I*


### Rigid Duality, Regular Actions, and the Internal Hom Criterion

`PaperLib.Algebra.Module.ExactModuleCategories.InternalHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/ExactModuleCategories/InternalHom.lean) · 22 public theorems · 2 definitions · 430 lines

When the acting monoidal category `C` is rigid, contravariant left and right duality inside `C` exchange projective objects with injective objects. Combining internal duality with the action adjunctions of `PaperLib.Algebra.Module.ExactModuleCategories.ActionAdjunction` yields three structural consequences for module categories:

1. Every right-rigid (resp. left-rigid) monoidal category is an exact (resp. coexact) module category over itself under its regular left tensor action, including non-semisimple modular representation categories such as `FDRep (ZMod 2) (Multiplicative (ZMod 2))` whose monoidal unit is not projective.
2. Over a rigid monoidal category `C`, an abelian left `C`-module category `M` is exact if and only if it is coexact.
3. When the orbit functors `actionRight C X : C ⥤ M` (`c ↦ c ⊙ₗ X`) admit right adjoints `ihom X : M ⥤ C` (internal Hom functors), right rigidity of `C` makes each `ihom X` a strong left `C`-linear functor with lineator isomorphisms `c ⊗ (ihom X).obj Y ≅ (ihom X).obj (c ⊙ₗ Y)`, and when `C` has enough projectives, `M` is exact over `C` if and only if every `ihom X` preserves epimorphisms (and, when `C` and `M` are abelian, if and only if every `ihom X` is exact, preserving both finite limits and finite colimits).

**Main declarations**

- `PaperLib.CategoryTheory.injective_rightDual_iff`, `PaperLib.CategoryTheory.injective_leftDual_iff`, `PaperLib.CategoryTheory.projective_rightDual_iff`, `PaperLib.CategoryTheory.projective_leftDual_iff`: projective–injective duality in a rigid monoidal category.
- `PaperLib.CategoryTheory.isExactModuleCategory_self_of_rightRigid`, `PaperLib.CategoryTheory.isCoexactModuleCategory_self_of_leftRigid`: regular exactness and coexactness of right-rigid and left-rigid monoidal categories over themselves.
- `PaperLib.CategoryTheory.instNontrivialFDRep`, `PaperLib.CategoryTheory.instHasZeroObjectFDRep`, `PaperLib.CategoryTheory.isEmpty_iso_zero_tensorUnit_fdRep`, `PaperLib.CategoryTheory.isExactModuleCategory_fdRep_zmod_two`, `PaperLib.CategoryTheory.not_projective_unit_fdRep_zmod_two` (re-exported from `PaperLib.CategoryTheory.Monoidal.ProjectiveIdeal`), `PaperLib.CategoryTheory.exists_nontrivial_rigid_abelian_exact_self_not_projective_unit`: concrete non-semisimple modular representation witness in characteristic `2`.
- `PaperLib.CategoryTheory.isExactModuleCategory_iff_isCoexactModuleCategory`: equivalence of exactness and coexactness for abelian module categories over rigid monoidal categories.
- `PaperLib.CategoryTheory.Functor.preservesFiniteColimits_of_preservesEpimorphisms`: a left-exact functor between abelian categories that preserves epimorphisms preserves all finite colimits.
- In `PaperLib.CategoryTheory.MonoidalCategory.MonoidalLeftAction`:
- `internalHomLeftLinear`, `internalHomLineatorIso`, `internalHomLineatorIso_hom`, `internalHomLineatorIso_inv`, `instLeftLinearRightAdjointActionRight`: canonical strong left `C`-linear structure and lineator isomorphisms on internal Hom functors.
- `isExactModuleCategory_of_preservesEpimorphisms_internalHom`, `isExactModuleCategory_of_preservesEpimorphisms_rightAdjoint`, `preservesEpimorphisms_internalHom_of_isExactModuleCategory`, `isExactModuleCategory_iff_preservesEpimorphisms_internalHom`, `isExactModuleCategory_iff_preservesEpimorphisms_rightAdjoint`, `isExactModuleCategory_iff_preservesFiniteColimits_internalHom`, `isExactModuleCategory_iff_exact_internalHom`, `isExactModuleCategory_iff_preservesFiniteColimits_rightAdjoint`, `isExactModuleCategory_iff_exact_rightAdjoint`: internal Hom characterization of exact module categories.

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Ostrik 2003](https://doi.org/10.1007/s00031-003-0515-6), *Module categories, weak Hopf algebras and modular invariants*


### Frobenius Structure and Automatic Exactness of Module Functors

`PaperLib.Algebra.Module.ExactModuleCategories.ModuleFunctors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/ExactModuleCategories/ModuleFunctors.lean) · 41 public theorems · 4 definitions · 674 lines

Let a monoidal category `C` act on the left on categories `M` and `N`. This module shows how epimorphisms `π : P ⟶ 𝟙_ C` from projective objects and monomorphisms `ι : 𝟙_ C ⟶ I` into injective objects in `C` propagate along exact and coexact actions to produce projective and injective presentations throughout `M` (exhibiting every projective or injective object of `M` as a retract of an action object). When `C` is rigid with coinciding projective and injective objects and `M` is an abelian exact `C`-module category whose orbit functors preserve monomorphisms and epimorphisms, `M` inherits enough projectives, enough injectives, and coinciding projective and injective objects, upgrading its canonical abelian Quillen exact structure `TauCeti.ExactStructure.abelian M` into a Frobenius exact structure.

**Main declarations**

- `PaperLib.CategoryTheory.epi_actionHomLeft_comp_actionUnitIso_hom`, `PaperLib.CategoryTheory.projectivePresentationOfUnitEpi`, `PaperLib.CategoryTheory.enoughProjectives_of_unitEpi`, `PaperLib.CategoryTheory.enoughProjectives_of_isExactModuleCategory`, `PaperLib.CategoryTheory.retractActionObjOfUnitEpi`: projective presentations, enough projectives, and retract realizations induced by an epimorphism `π : P ⟶ 𝟙_ C`.
- `PaperLib.CategoryTheory.mono_actionUnitIso_inv_comp_actionHomLeft`, `PaperLib.CategoryTheory.injectivePresentationOfUnitMono`, `PaperLib.CategoryTheory.enoughInjectives_of_unitMono`, `PaperLib.CategoryTheory.enoughInjectives_of_isCoexactModuleCategory`, `PaperLib.CategoryTheory.retractActionObjOfUnitMono`: dual injective presentations, enough injectives, and retract realizations induced by a monomorphism `ι : 𝟙_ C ⟶ I`.
- `PaperLib.CategoryTheory.projective_actionObj_of_injective`, `PaperLib.CategoryTheory.injective_actionObj_of_projective`, `PaperLib.CategoryTheory.enoughInjectives_of_isExactModuleCategory`, `PaperLib.CategoryTheory.injective_of_projective_of_isExactModuleCategory`, `PaperLib.CategoryTheory.projective_of_injective_of_isExactModuleCategory`, `PaperLib.CategoryTheory.projective_iff_injective_of_isExactModuleCategory`: coincidence of projective and injective objects in abelian exact module categories over quasi-Frobenius rigid categories.
- `PaperLib.ExactStructure.abelian_isFrobenius_of_isExactModuleCategory`: the canonical abelian Quillen exact structure on `M` is Frobenius.
- `PaperLib.CategoryTheory.Functor.preservesMonomorphisms_of_unitMono_of_isCoexactModuleCategory`, `PaperLib.CategoryTheory.Functor.preservesMonomorphisms_of_unitMono`, `PaperLib.CategoryTheory.Functor.preservesMonomorphisms_of_enoughInjectives`, `PaperLib.CategoryTheory.Functor.preservesFiniteLimits_of_unitMono`, `PaperLib.CategoryTheory.Functor.preservesFiniteLimits_of_enoughInjectives`, `PaperLib.CategoryTheory.Functor.preservesEpimorphisms_of_unitEpi`, `PaperLib.CategoryTheory.Functor.preservesEpimorphisms_of_enoughProjectives`, `PaperLib.CategoryTheory.Functor.preservesFiniteColimits_of_unitEpi`, `PaperLib.CategoryTheory.Functor.preservesFiniteColimits_of_enoughProjectives`: automatic monomorphism, epimorphism, finite-limit, and finite-colimit preservation for strong left `C`-linear functors.
- In `PaperLib.CategoryTheory.Adjunction`: `leftAdjoint_preservesFiniteLimits_of_isExactModuleCategory`, `rightAdjoint_preservesEpimorphisms_of_isExactModuleCategory`, `rightAdjoint_preservesFiniteColimits_of_isExactModuleCategory`, `leftAdjoint_preservesProjectiveObjects_of_isExactModuleCategory`, `rightAdjoint_preservesInjectiveObjects_of_isExactModuleCategory`, `leftAdjoint_preservesInjectiveObjects_of_isExactModuleCategory`, `rightAdjoint_preservesProjectiveObjects_of_isExactModuleCategory`: automatic exactness and projective/injective object preservation for adjoint module functors.

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Ostrik 2003](https://doi.org/10.1007/s00031-003-0515-6), *Module categories, weak Hopf algebras and modular invariants*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*


### Additivity of the Yoneda Comparison and Symmetric Two-Cocycle Extensions

`PaperLib.Algebra.Module.ExtensionCocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/ExtensionCocycle.lean) · 75 public theorems · 25 definitions · 999 lines

Additivity and linearity of the Yoneda-to-derived $\mathrm{Ext}^1$ comparison on `TauCeti.CategoryTheory.Exact.YonedaExt` and symmetric $2$-cocycle classification of abelian group extensions:

1. **Additivity and linearity of `toExt` (`namespace TauCeti.ExactStructure.Ext1`)**: `toExt` preserves Baer addition, negation, subtraction, and `R`-scalar action, upgrading `abelianEquiv` to `abelianAddEquiv` and `abelianLinearEquiv`.
2. **Symmetric $2$-cocycles and Baer-sum classification (`namespace AddCommGroup`)**: pointed symmetric $2$-cocycles modulo pointed $2$-coboundaries (`SymmetricCocycleExt A B`) are isomorphic via `symmetricCocycleExtAddEquiv` to Yoneda $\mathrm{Ext}^1_{\mathrm{Ab}}$ via `TwistedBiprod f`, yielding Baer divisible splitting and the modulo-$2$ carry extension.

**Main declarations**

- `TauCeti.ExactStructure.Ext1.toExt_add`, `TauCeti.ExactStructure.Ext1.toExtAddMonoidHom`, `TauCeti.ExactStructure.Ext1.abelianAddEquiv`, `TauCeti.ExactStructure.Ext1.abelianLinearEquiv`
- `AddCommGroup.IsSymmetricTwoCocycle`, `AddCommGroup.SymmetricTwoCocycle`, `AddCommGroup.symmetricTwoCoboundary`, `AddCommGroup.SymmetricCocycleExt`, `AddCommGroup.TwistedBiprod`, `AddCommGroup.cocycleExtension`, `AddCommGroup.symmetricCocycleExtAddEquiv`, `AddCommGroup.SymmetricCocycleExt.instSubsingletonOfDivisibleBy`, `AddCommGroup.modTwoCarryCocycle`, `AddCommGroup.twistedBiprodModTwoCarryAddEquivZModFour`, `AddCommGroup.nontrivial_symmetricCocycleExt_zmod_two`

**Literature-linked results**

- *theorem, close match* — Additivity and R-linearity of the Yoneda Ext¹ comparison and classification of abelian group extensions by symmetric two-cocycles. (75 declarations; Mac Lane 1963; Weibel 1994; Bühler 2010)

**Sources**: [Cartan & Eilenberg 1956](https://zbmath.org/?q=an%3A0075.24305), *Homological Algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Mac Lane 1963](https://doi.org/10.1007/978-3-642-62029-4), *Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Bühler 2010](https://doi.org/10.1016/j.exmath.2009.04.004), *Exact categories*


### Fitting Kernel-Range Decomposition and Ascent-One Anisotropic Operators

`PaperLib.Algebra.Module.FittingDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/FittingDecomposition.lean) · 47 public theorems · 7 definitions · 632 lines

This module develops Fitting kernel and range cores (`fittingKernelCore`, `fittingRangeCore`), Kaashoek–Taylor stage equivalence, complementary Fitting projections and Jordan-Fitting core operators (`fittingKernelProj`, `fittingRangeProj`, `fittingNilpotentCoreOp`, `fittingInvertibleCoreOp`), and square-anisotropic ascent-one criteria for module endomorphisms.

**Main definitions**

- `PaperLib.Algebra.Module.fittingKernelCore`, `PaperLib.Algebra.Module.fittingRangeCore`: the Fitting kernel core `⨆ k, ker (T ^ k)` and range core `⨅ k, range (T ^ k)` (with definitional unfoldings `fittingKernelCore_def`, `fittingRangeCore_def`).
- `PaperLib.Algebra.Module.fittingDirectSumEquiv`: canonical linear equivalence `M ≃ₗ[R] fittingKernelCore T × fittingRangeCore T` for finite ascent and descent (unfolded by `fittingDirectSumEquiv_def`, with `fittingDirectSumEquiv_symm_apply`, `fittingDirectSumEquiv_of_mem`).
- `PaperLib.Algebra.Module.fittingKernelProj`, `PaperLib.Algebra.Module.fittingRangeProj`, `PaperLib.Algebra.Module.fittingNilpotentCoreOp`, `PaperLib.Algebra.Module.fittingInvertibleCoreOp`: complementary Fitting idempotents and core operators (with definitional unfoldings `fittingKernelProj_def`, `fittingRangeProj_def`, `fittingNilpotentCoreOp_def`, `fittingInvertibleCoreOp_def`).

**Main results**

- **Fitting cores and stabilization**: `ker_pow_le_fittingKernelCore`, `fittingRangeCore_le_range_pow`, `mem_fittingKernelCore_iff`, `mem_fittingRangeCore_iff`, `fittingKernelCore_eq_ker_pow_of_hasAscentAt`, `fittingRangeCore_eq_range_pow_of_hasDescentAt`, `mapsTo_fittingKernelCore`, `mapsTo_fittingRangeCore`, `fittingKernelCore_one`, `fittingRangeCore_one`, `fittingKernelCore_zero`, `fittingRangeCore_zero`, `fittingKernelCore_conjRingEquiv`, `fittingRangeCore_conjRingEquiv`, and `fittingKernelCore_eq_ker_pow_of_isNoetherian`.
- **Kaashoek–Taylor equivalence and Fitting projections**: `hasAscentAt_iff_hasDescentAt_of_finite`, `isCompl_fittingCores_of_hasAscentAt_of_hasDescentAt`, `hasAscentDescent_fittingDirectSum_split`, `fittingKernelProj_add_fittingRangeProj`, `fittingRangeProj_eq_one_sub`, `fittingKernelProj_mul_self`, `fittingRangeProj_mul_self`, `fittingKernelProj_mul_fittingRangeProj`, `fittingRangeProj_mul_fittingKernelProj`, `commute_fittingKernelProj`, `commute_fittingRangeProj`, `fittingNilpotentCoreOp_add_fittingInvertibleCoreOp`, `fittingNilpotentCoreOp_mul_fittingInvertibleCoreOp`, `fittingInvertibleCoreOp_mul_fittingNilpotentCoreOp`, `commute_fittingNilpotentCoreOp_fittingInvertibleCoreOp`, `fittingNilpotentCoreOp_pow_succ_eq_zero`, `isNilpotent_fittingNilpotentCoreOp`, and `fittingDirectSum_of_isNoetherian_isArtinian`.
- **Ascent-one criteria and square-zero ascent/descent**: `hasAscentAt_one_iff_ker_sq_eq_ker`, `eq_zero_of_hasAscentAt_one_of_isNilpotent`, `hasAscentAt_one_hasDescentAt_one_fitting_split`, `ascent_eq_two_of_sq_eq_zero`, and `descent_eq_two_of_sq_eq_zero`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.Algebra.Module.FittingDecomposition`: Generalized Fitting decompositions from finite ascent and descent of module endomorphisms, complementary kernel and range core projections, nilpotent and invertible core restrictions, and finite-dimensional Kaashoek-Taylor stabilization. (47 declarations; Fitting 1933; Taylor 1966; Kaashoek 1967; Lang 2002)

**Sources**: [Fitting 1933](https://doi.org/10.1007/bf01448909), *Die Theorie der Automorphismenringe Abelscher Gruppen und ihr Analogon bei nicht kommutativen Gruppen*; [Taylor 1966](https://doi.org/10.1007/bf02052483), *Theorems on ascent, descent, nullity and defect of linear operators*; [Kaashoek 1967](https://doi.org/10.1007/bf01350090), *Ascent, descent, nullity and defect, a note on a paper by A. E. Taylor*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Cartier's Curve Theory and Cartier Operators

`PaperLib.Algebra.Module.FormalGroupsModules.CartierCurve.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/FormalGroupsModules/CartierCurve/Basic.lean) · 75 public theorems · 8 definitions · 685 lines

This module develops Cartier's theory of centered curves on one-dimensional formal group laws, functorial pushforward along formal group homomorphisms and isomorphisms, and the homothety, Verschiebung, and Frobenius operators on curves together with their commutation relations and naturality.

**Main definitions**

- `PaperLib.FormalGroup.Curve.identity`: the generic curve `T` on a formal group law `F`.
- `PaperLib.FormalGroupIso.mapCurveEquiv`: functorial pushforward of centered curves along a formal group isomorphism, bundled as an additive equivalence `F.Curve ≃+ G.Curve`.
- `PaperLib.FormalGroup.Curve.homothety`, `PaperLib.FormalGroup.Curve.verschiebung`, `PaperLib.FormalGroup.Curve.additiveFrobenius`: homothety `[c]`, Verschiebung `Vₙ`, and additive Frobenius `Fₙ` on curves over arbitrary commutative rings.
- `PaperLib.FormalGroup.Curve.logEquiv`, `PaperLib.FormalGroup.Curve.frobenius`: logarithmic linearization of curves and the curve Frobenius `Fₙ` over `ℚ`-algebras.

**Main results**

- `PaperLib.FormalGroup.Curve.map_comp`, `PaperLib.FormalGroupHom.mapCurve_comp`, `PaperLib.FormalGroupIso.mapCurveEquiv_trans`: base-change and pushforward functoriality for centered curves.
- `PaperLib.FormalGroup.Curve.homothety_comp_verschiebung`, `PaperLib.FormalGroup.Curve.additiveFrobenius_comp_verschiebung`, `PaperLib.FormalGroup.Curve.additiveFrobenius_comp_homothety`, `PaperLib.FormalGroup.Curve.additiveFrobenius_comp_verschiebung_of_coprime`: Cartier operator commutation identities over commutative rings.
- `PaperLib.FormalGroup.instIsCommOfAlgebraRat`: commutativity of one-dimensional formal group laws over `ℚ`-algebras.
- `PaperLib.FormalGroup.Curve.frobenius_mul`, `PaperLib.FormalGroup.Curve.frobenius_comp_verschiebung`, `PaperLib.FormalGroup.Curve.frobenius_comp_homothety`, `PaperLib.FormalGroup.Curve.frobenius_comp_verschiebung_of_coprime`, `PaperLib.FormalGroupHom.mapCurve_frobenius`: Cartier operator relations and naturality of the curve Frobenius over `ℚ`-algebras.

**Sources**: [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*; [Fröhlich 1968](https://doi.org/10.1007/bfb0074373), *Formal Groups*; [Lubin & Tate 1965](https://doi.org/10.2307/1970622), *Formal Complex Multiplication in Local Fields*; Manin 1963, *Theory of commutative formal groups over fields of finite characteristic*


### Coefficient Descent and Hazewinkel's Second Functional Equation Lemma

`PaperLib.Algebra.Module.FormalGroupsModules.CartierCurve.FunctionalEquation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/FormalGroupsModules/CartierCurve/FunctionalEquation.lean) · 16 public theorems · 6 definitions · 375 lines

This module proves coefficient descent for formal group homomorphisms and isomorphisms along injective ring homomorphisms (`PaperLib.FormalGroupHom.ofMap`, `PaperLib.FormalGroupIso.ofMap`), and establishes Hazewinkel's second functional equation lemma descending formal group laws, homomorphisms, and isomorphisms to subrings.

**Main definitions**

- `PaperLib.FormalGroupHom.ofMap`, `PaperLib.FormalGroupIso.ofMap`: coefficient descent of formal group homomorphisms and isomorphisms along injective ring homomorphisms.
- `PaperLib.SatisfiesFunctionalEquation.integralFormalGroup`, `PaperLib.SatisfiesFunctionalEquation.integralHom`, `PaperLib.SatisfiesFunctionalEquation.integralIso`: descended integral formal group laws, homomorphisms, and isomorphisms arising from solutions of Hazewinkel's functional equation.

**Main results**

- `PaperLib.SatisfiesFunctionalEquation.coeff_inv_subst_mem`, `PaperLib.SatisfiesFunctionalEquation.coeff_inv_smul_𝔾ₐ_mem`: series integrality for compositions `f⁻¹(h)` and formal group laws `f⁻¹ • 𝔾ₐ` satisfying Hazewinkel's functional equation.
- `PaperLib.SatisfiesFunctionalEquation.instIsCommIntegralFormalGroup`, `PaperLib.SatisfiesFunctionalEquation.isStrict_integralIso_iff`, `PaperLib.SatisfiesFunctionalEquation.isStrict_integralIso`: commutativity of the descended integral formal group law and characterization of strictness for the descended isomorphism.

**Sources**: [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*; [Fröhlich 1968](https://doi.org/10.1007/bfb0074373), *Formal Groups*


### p-Typical Formal Group Laws, Cartier Operators, and Cartier–Möbius Projection

`PaperLib.Algebra.Module.FormalGroupsModules.CartierCurve.PTypical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/FormalGroupsModules/CartierCurve/PTypical.lean) · 10 public theorems · 0 definitions · 254 lines

Building on `TauCeti.RingTheory.FormalGroup.Typical` (which defines `FormalGroup.IsPTypical`, `FormalGroup.pTypicalCoordinate`, `FormalGroup.pTypicalFormalGroup`, `FormalGroup.pTypicalIso`, and Hazewinkel universality over commutative rings), this module establishes the Cartier-operator and Cartier–Möbius characterizations of `p`-typical formal group laws over `ℚ`-algebras.

**Main results**

- `PaperLib.FormalGroup.isPTypical_iff_cartier_log_eq_zero`: Cartier's power-series characterization of `p`-typicality over a `ℚ`-algebra via `PowerSeries.cartier`.
- `PaperLib.FormalGroup.isPTypical_iff_frobenius_identity_eq_zero`: Cartier's curve-Frobenius characterization `F_q γ₀ = 0` for every prime `q ≠ p`.
- `PaperLib.FormalGroup.hazewinkelFormalGroup_ne_additive` and `PaperLib.FormalGroup.not_isPTypical_multiplicative`: separation of nontrivial Hazewinkel formal group laws from `𝔾ₐ` and non-`p`-typicality of `𝔾ₘ` over nontrivial `ℚ`-algebras.
- `PaperLib.FormalGroup.pTypicalIso_eq_logIso_trans_symm` and `PaperLib.FormalGroup.eq_pTypicalIso`: explicit logarithmic formula and uniqueness of the canonical strict `p`-typification isomorphism over a `ℚ`-algebra.
- `PaperLib.FormalGroup.sum_moebius_mul_coeff_log`, `PaperLib.FormalGroup.moebius_div_smul_coeff_verschiebung_additiveFrobenius_log`, and `PaperLib.FormalGroup.coeff_log_pTypicalFormalGroup_eq_sum_verschiebung_additiveFrobenius`: Cartier–Möbius projection formulas in divisor-sum and operator forms.

**Literature-linked results**

- *theorem, close match* — Cartier's power-series and curve-Frobenius characterizations of p-typicality, separation of Hazewinkel and multiplicative formal group laws, uniqueness of the strict p-typification isomorphism, and Cartier-Mobius projection formulas over Q-algebras. (9 declarations; Quillen 1969; Weibel 1994)

**Sources**: Hazewinkel 1978, *Formal Groups and Applications*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Quillen 1969](https://doi.org/10.1090/s0002-9904-1969-12401-8), *On the formal group laws of unoriented and complex cobordism theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Homomorphism Groups, Endomorphism Rings, Tangent Maps, and Point Actions of Formal Groups

`PaperLib.Algebra.Module.FormalGroupsModules.Endomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/FormalGroupsModules/Endomorphism.lean) · 97 public theorems · 15 definitions · 1,012 lines

This module develops the algebraic structure of homomorphisms and endomorphisms of one-dimensional formal group laws over commutative rings, building on `Mathlib.RingTheory.FormalGroup.Basic` and `TauCeti.RingTheory.FormalGroup`:

1. **Homomorphism group**: `Zero` for arbitrary `F, G`, `AddCommGroup` when `[G.IsComm]`, and functorial base change `PaperLib.FormalGroupHom.mapAddMonoidHom`.
2. **Endomorphism ring**: bilinearity of composition, `MonoidWithZero` for arbitrary `F`, `Ring` when `[F.IsComm]`, and base change `PaperLib.FormalGroupHom.endMapRingHom`.
3. **Automorphism units**: `PaperLib.FormalGroupHom.isUnit_iff_isUnit_coeff_one` and `PaperLib.FormalGroupIso.unitsEquiv`.
4. **Tangent map**: linear coefficient `PaperLib.FormalGroupHom.tangent` and bundled homomorphisms `PaperLib.FormalGroupHom.tangentAddMonoidHom`, `PaperLib.FormalGroupHom.tangentRingHom`.
5. **Faithfulness and commutativity**: injectivity of the tangent map and commutativity of endomorphism rings under `[HasUniqueDiv R]`, together with the ring isomorphism `PaperLib.FormalGroup.additiveEndRingEquiv` (private witnesses over `ℤ` and `Polynomial (ZMod 2)` are verified internally).
6. **Point evaluation**: functorial actions on power-series, topologically nilpotent, and ideal points.

**Main definitions**

- `PaperLib.FormalGroupHom.instZero`, `PaperLib.FormalGroupHom.instAddCommGroup`, `PaperLib.FormalGroupHom.mapAddMonoidHom`
- `PaperLib.FormalGroupHom.instMonoidWithZero`, `PaperLib.FormalGroupHom.instRing`, `PaperLib.FormalGroupHom.instCommRing`, `PaperLib.FormalGroupHom.endMapRingHom`
- `PaperLib.FormalGroupIso.unitsEquiv`
- `PaperLib.FormalGroupHom.tangent`, `PaperLib.FormalGroupHom.tangentAddMonoidHom`, `PaperLib.FormalGroupHom.tangentRingHom`
- `PaperLib.FormalGroup.additiveSMulHom`, `PaperLib.FormalGroup.additiveEndRingEquiv`
- `PaperLib.FormalGroupHom.evalPointAddMonoidHom`, `PaperLib.FormalGroupHom.endPointRingHom`, `PaperLib.FormalGroupHom.evalTopNilpotentPointAddMonoidHom`, `PaperLib.FormalGroupHom.endTopNilpotentPointRingHom`, `PaperLib.FormalGroupHom.evalIdealPointAddMonoidHom`, `PaperLib.FormalGroupHom.endIdealPointRingHom`

**Main results**

- `PaperLib.FormalGroupHom.add_comp`, `PaperLib.FormalGroupHom.comp_add`, `PaperLib.FormalGroupHom.nsmul_eq_nsmulHom_comp`, `PaperLib.FormalGroupHom.zsmul_eq_zsmulHom_comp`
- `PaperLib.FormalGroupHom.isUnit_iff_isUnit_coeff_one`, `PaperLib.FormalGroupHom.isUnit_iff_isUnit_tangent`
- `PaperLib.FormalGroupHom.eq_zero_of_tangent_eq_zero`, `PaperLib.FormalGroupHom.tangent_injective`, `PaperLib.FormalGroupHom.mul_comm_of_hasUniqueDiv`

**Sources**: [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*; [Fröhlich 1968](https://doi.org/10.1007/bfb0074373), *Formal Groups*; [Lubin & Tate 1965](https://doi.org/10.2307/1970622), *Formal Complex Multiplication in Local Fields*


### Formal $A$-Modules, Homomorphisms, Strict Isomorphisms, and Rational Linearization

`PaperLib.Algebra.Module.FormalGroupsModules.FormalModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/FormalGroupsModules/FormalModule.lean) · 100 public theorems · 30 definitions · 1,143 lines

This module develops the general algebraic theory of one-dimensional **formal $A$-modules** (Drinfeld, Hazewinkel, Lubin–Tate, Gross–Hopkins) on `FormalGroup R` and `TauCeti.FormalGroupHom`, building on `PaperLib.Algebra.Module.FormalGroupsModules.Endomorphism`:

1. **Formal $A$-module structures**: `PaperLib.FormalGroup.FormalModule A F` (`action : A →+* TauCeti.FormalGroupHom F F`, `tangent_action`), canonical `int` (`Unique`), `additive`, scalar restriction `comap`, and base change `map`.
2. **Morphisms and $A$-linear structures**: `PaperLib.FormalGroup.FormalModuleHom`, `PaperLib.FormalGroup.FormalModuleIso` (automatic inverse equivariance, `toIso`, `ofFormalGroupIso`), `Module A` (`tangentLinearMap`), and `Algebra A` (`tangentAlgHom`).
3. **Rigidity, rational linearization, and sharpness**: `Subsingleton`, `ofFormalGroupHom`, `tangentLinearMap_injective`, and `CommRing` under `[HasUniqueDiv R]`; `ofRatAlgebra` and unique strict `logIso` over `ℚ`-algebras; plus characteristic-$2$ and non-strictness sharpness results (internal concrete witnesses over `ℚ` and `Polynomial (ZMod 2)` are verified privately).

**Main definitions**

- `PaperLib.FormalGroup.additiveSMulRingHom`, `PaperLib.FormalGroup.FormalModule`, `PaperLib.FormalGroup.FormalModule.int`, `PaperLib.FormalGroup.FormalModule.additive`, `PaperLib.FormalGroup.FormalModule.comap`, `PaperLib.FormalGroup.FormalModule.map`
- `PaperLib.FormalGroup.FormalModuleHom`, `PaperLib.FormalGroup.FormalModuleIso`, `PaperLib.FormalGroup.FormalModuleIso.IsStrict`, `PaperLib.FormalGroup.FormalModuleHom.id`, `PaperLib.FormalGroup.FormalModuleHom.comp`, `PaperLib.FormalGroup.FormalModuleHom.tangent`, `PaperLib.FormalGroup.FormalModuleHom.actionHom`, `PaperLib.FormalGroup.FormalModuleHom.toIso`
- `PaperLib.FormalGroup.FormalModule.conjEndRingEquiv`, `PaperLib.FormalGroup.FormalModule.ofFormalGroupIso`, `PaperLib.FormalGroup.FormalModule.isoOfFormalGroupIso`
- `PaperLib.FormalGroup.FormalModuleHom.tangentLinearMap`, `PaperLib.FormalGroup.FormalModuleHom.tangentAlgHom`, `PaperLib.FormalGroup.FormalModuleHom.ofFormalGroupHom`, `PaperLib.FormalGroup.FormalModuleHom.toFormalGroupHomAddEquiv`, `PaperLib.FormalGroup.FormalModuleHom.toFormalGroupEndRingEquiv`
- `PaperLib.FormalGroup.FormalModule.ofRatAlgebra`, `PaperLib.FormalGroup.FormalModule.logIso`

**Main results**

- `PaperLib.FormalGroup.FormalModule.instUniqueInt`, `PaperLib.FormalGroup.FormalModule.map_id`, `PaperLib.FormalGroup.FormalModule.map_comp`
- `PaperLib.FormalGroup.FormalModuleIso.isUnit_tangent`, `PaperLib.FormalGroup.FormalModuleIso.invHom_map_action`, `PaperLib.FormalGroup.FormalModuleHom.exists_toHom_eq_iff_isUnit_tangent`, `PaperLib.FormalGroup.FormalModuleHom.isUnit_iff_isUnit_tangent`
- `PaperLib.FormalGroup.FormalModuleHom.instAddCommGroup`, `PaperLib.FormalGroup.FormalModuleHom.instModule`, `PaperLib.FormalGroup.FormalModuleHom.instRing`, `PaperLib.FormalGroup.FormalModuleHom.instAlgebra`
- `PaperLib.FormalGroup.FormalModule.instSubsingleton`, `PaperLib.FormalGroup.FormalModuleHom.toFormalGroupHom_bijective`, `PaperLib.FormalGroup.FormalModuleHom.tangentLinearMap_injective`, `PaperLib.FormalGroup.FormalModuleHom.instCommRing`
- `PaperLib.FormalGroup.FormalModule.ofRatAlgebra_action_toPowerSeries`, `PaperLib.FormalGroup.FormalModule.instUniqueOfRatAlgebra`, `PaperLib.FormalGroup.FormalModule.eq_logIso`
- `PaperLib.FormalGroup.FormalModuleHom.exists_formalGroupHom_not_equivariant_poly_zmod_two`, `PaperLib.FormalGroup.FormalModuleIso.exists_not_isStrict`

**Sources**: [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*; [Fröhlich 1968](https://doi.org/10.1007/bfb0074373), *Formal Groups*; [Drinfeld 1974](https://doi.org/10.1070/sm1974v023n04abeh001731), *Elliptic modules*; [Lubin & Tate 1965](https://doi.org/10.2307/1970622), *Formal Complex Multiplication in Local Fields*; [Strauch 2008](https://doi.org/10.1016/j.aim.2007.07.005), *Deformation spaces of one-dimensional formal modules and their cohomology*


### Lubin–Tate Uniformizers and Frobenius Series

`PaperLib.Algebra.Module.FormalGroupsModules.FrobeniusSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/FormalGroupsModules/FrobeniusSeries.lean) · 40 public theorems · 9 definitions · 1,011 lines

Let $A$ be a commutative ring, $p$ a prime number, and $r$ a natural number. A **Lubin–Tate uniformizer** (`PaperLib.IsLubinTateUniformizer p r π`) is a non-zero-divisor $\pi \in A$ dividing $p$ such that $a^{p^r} \equiv a \pmod{\pi}$ for all $a \in A$ and $1 - \pi^d \in A^\times$ for all $d \ge 1$. Over a local ring, any non-zero-divisor $\pi$ in the maximal ideal dividing $p$ and inducing the $p^r$-power Frobenius on $A / (\pi)$ satisfies the unit condition automatically (`PaperLib.IsLubinTateUniformizer.ofIsLocalRing`). Standard mixed-characteristic and equal-characteristic instances are $(p : \mathbb{Z}_p)$ (`PaperLib.PadicInt.instIsLubinTateUniformizer`) and $X \in \mathbb{F}_p\llbracket X \rrbracket$ (`PaperLib.PowerSeries.instIsLubinTateUniformizerX`).

**Main definitions**

- `PaperLib.IsLubinTateUniformizer`: axiomatic Lubin–Tate uniformizer mixin over a commutative ring.
- `PaperLib.FrobeniusSeries`, `PaperLib.FrobeniusSeries.polynomial`, `PaperLib.FrobeniusSeries.cyclotomic`: bundled Frobenius series and canonical polynomial and cyclotomic examples.
- `PaperLib.FrobeniusSeries.intertwiner`: unique multivariate intertwining power series for a pair of Frobenius series and prescribed linear coefficients.
- `PaperLib.FrobeniusSeries.formalGroup`, `PaperLib.FrobeniusSeries.intertwineHom`, `PaperLib.FrobeniusSeries.strictIso`: Lubin–Tate formal group laws, intertwining homomorphisms, and canonical strict isomorphisms.

**Main results**

- `PaperLib.IsLubinTateUniformizer.ofIsLocalRing`, `PaperLib.IsLubinTateUniformizer.mul_right`, `PaperLib.PadicInt.instIsLubinTateUniformizer`, `PaperLib.PowerSeries.instIsLubinTateUniformizerX`, `PaperLib.not_isLubinTateUniformizer_two_int`, `PaperLib.two_int_lubinTateUniformizer_sharpness`: local-ring criterion, parameter multiples, mixed-characteristic and equal-characteristic instances, and sharpness witnesses for `PaperLib.IsLubinTateUniformizer`.
- `PaperLib.FrobeniusSeries.existsUnique_intertwiner`, `PaperLib.FrobeniusSeries.subst_intertwiner_eq_intertwiner`: existence, uniqueness, and composition law for Lubin–Tate multivariate intertwining series.
- `PaperLib.FrobeniusSeries.instIsCommFormalGroup`, `PaperLib.FrobeniusSeries.intertwineHom_add`, `PaperLib.FrobeniusSeries.intertwineHom_comp`, `PaperLib.FrobeniusSeries.intertwineHom_pi`, `PaperLib.FrobeniusSeries.nsmulSeries_formalGroup`: commutativity and homomorphism laws for Lubin–Tate formal group laws.
- `PaperLib.FrobeniusSeries.formalGroup_cyclotomic`, `PaperLib.FrobeniusSeries.height_map_residue_formalGroup`, `PaperLib.FrobeniusSeries.exists_formalGroup_padicInt_height_eq`: cyclotomic identification with `FormalGroup.𝔾ₘ`, residue-field height formula $h = r e$, and arbitrary finite height existence over $\mathbb{Z}_p$.

**Sources**: [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*; [Fröhlich 1968](https://doi.org/10.1007/bfb0074373), *Formal Groups*; [Lubin & Tate 1965](https://doi.org/10.2307/1970622), *Formal Complex Multiplication in Local Fields*


### Lubin–Tate Formal $A$-Modules, Endomorphism Algebras, and Division Towers

`PaperLib.Algebra.Module.FormalGroupsModules.LubinTate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/FormalGroupsModules/LubinTate.lean) · 114 public theorems · 21 definitions · 1,274 lines

Let $A$ be a commutative ring, $p$ a prime number, $r \in \mathbb{N}$, and $\pi \in A$ a Lubin–Tate uniformizer of parameters $(p, r)$ (`PaperLib.IsLubinTateUniformizer p r π`). Combining `PaperLib.FormalGroup.FormalModule` and its point and torsion modules with `PaperLib.FrobeniusSeries`, this module develops Lubin–Tate formal $A$-modules, their characteristic-free endomorphism algebras and strict isomorphisms, and their $\pi^n$-division towers unconditionally under standard Lean axioms:

1. **Lubin–Tate formal $A$-modules and the cyclotomic formal module**: `PaperLib.FrobeniusSeries.formalModule` on `f.formalGroup` (`[a]_f = f.intertwineHom f a`, `[π]_f(T) = f(T)`), base change `PaperLib.FrobeniusSeries.baseChangeFormalModule`, and `PaperLib.FormalGroup.multiplicativeFormalModule` / `PaperLib.FormalGroup.padicMultiplicativeFormalModule` on `FormalGroup.𝔾ₘ`.
2. **Intertwining module morphisms, characteristic-free `Hom_A` linearity, and unique strict isomorphism**: `PaperLib.FrobeniusSeries.intertwineModuleHom`, characteristic-free $\pi$-equivariance rigidity (`PaperLib.FrobeniusSeries.eq_intertwineHom_of_commute_pi`, `PaperLib.FrobeniusSeries.eq_intertwineModuleHom`), `PaperLib.FrobeniusSeries.homLinearEquiv`, and the unique strict isomorphism `PaperLib.FrobeniusSeries.strictModuleIso`.
3. **Endomorphism $A$-algebras, automorphisms, and torsion-free full endomorphism rings**: characteristic-free commutativity of `PaperLib.FormalGroup.FormalModuleHom`, `PaperLib.FrobeniusSeries.endAlgEquiv`, `PaperLib.FrobeniusSeries.endRingEquiv`, `PaperLib.FrobeniusSeries.autUnitsEquiv`, `PaperLib.FrobeniusSeries.autEquiv`, and torsion-free upgrades `PaperLib.FrobeniusSeries.formalGroupHomAddEquiv` and `PaperLib.FrobeniusSeries.formalGroupEndRingEquiv` (plus the `ℤ_[p]` specialization).
4. **Lubin–Tate $\pi^n$-torsion modules $\Lambda_{f, n}$ and division towers**: `PaperLib.FrobeniusSeries.piPowTorsion` and `PaperLib.FrobeniusSeries.idealPiPowTorsion`, iterated Frobenius-series characterizations, filtrations, $\pi$-transition maps and exact kernels, $(A / (\pi^n))$-module structures, model-independence along `PaperLib.FrobeniusSeries.strictModuleIso`, and cyclotomic $p^n$-th root-of-unity characterizations.

**Main definitions**

- `PaperLib.FrobeniusSeries.formalModule`, `PaperLib.FrobeniusSeries.baseChangeFormalModule`, `PaperLib.FormalGroup.multiplicativeFormalModule`, `PaperLib.FormalGroup.padicMultiplicativeFormalModule`: Lubin–Tate formal $A$-module structures, base change, and cyclotomic formal module on `𝔾ₘ`.
- `PaperLib.FrobeniusSeries.intertwineModuleHom`, `PaperLib.FrobeniusSeries.homLinearEquiv`, `PaperLib.FrobeniusSeries.strictModuleIso`: intertwining formal $A$-module homomorphisms, linear isomorphism with `A`, and canonical strict isomorphisms.
- `PaperLib.FrobeniusSeries.instCommRingFormalModuleEnd`, `PaperLib.FrobeniusSeries.endAlgEquiv`, `PaperLib.FrobeniusSeries.endRingEquiv`, `PaperLib.FrobeniusSeries.autUnitsEquiv`, `PaperLib.FrobeniusSeries.autEquiv`, `PaperLib.FrobeniusSeries.formalGroupHomAddEquiv`, `PaperLib.FrobeniusSeries.formalGroupEndRingEquiv`, `PaperLib.FrobeniusSeries.padicIntFormalGroupEndRingEquiv`: endomorphism algebras, automorphism groups, and torsion-free full formal-group endomorphism identifications.
- `PaperLib.FrobeniusSeries.iterSeries`, `PaperLib.FrobeniusSeries.piPowTorsion`, `PaperLib.FrobeniusSeries.idealPiPowTorsion`, `PaperLib.FrobeniusSeries.piTransitionLinearMap`, `PaperLib.FrobeniusSeries.idealPiTransitionLinearMap`, `PaperLib.FrobeniusSeries.piPowTorsionQuotientModule`, `PaperLib.FrobeniusSeries.idealPiPowTorsionQuotientModule`, `PaperLib.FrobeniusSeries.piPowTorsionLinearEquiv`, `PaperLib.FrobeniusSeries.idealPiPowTorsionLinearEquiv`: iterated Frobenius series, $\pi^n$-torsion division towers, $\pi$-transition maps, quotient module actions, and model-independence equivalences.

**Main results**

- `PaperLib.FrobeniusSeries.eq_intertwineHom_of_commute_pi`, `PaperLib.FrobeniusSeries.eq_intertwineModuleHom`, `PaperLib.FrobeniusSeries.eq_strictModuleIso`: characteristic-free rigidity and uniqueness of strict Lubin–Tate formal $A$-module isomorphisms.
- `PaperLib.FrobeniusSeries.endFormalModule_mul_comm`, `PaperLib.FrobeniusSeries.eq_intertwineHom_of_hasUniqueDiv`, `PaperLib.FrobeniusSeries.eq_strictIso_of_hasUniqueDiv`: commutativity of endomorphisms and torsion-free formal-group rigidity.
- `PaperLib.FormalGroup.FormalModule.IdealPoint.subtypeLinearMap_injective`: injectivity of the canonical inclusion of adic-ideal points into topologically nilpotent points.
- `PaperLib.FrobeniusSeries.mem_piPowTorsion_iff_eval₂_iterSeries_eq_zero`, `PaperLib.FrobeniusSeries.map_subtype_ker_piTransitionLinearMap`, `PaperLib.FrobeniusSeries.mem_idealPiPowTorsion_iff_eval₂_iterSeries_eq_zero`, `PaperLib.FrobeniusSeries.map_subtype_ker_idealPiTransitionLinearMap`, `PaperLib.FrobeniusSeries.mem_cyclotomic_piPowTorsion_iff`, `PaperLib.FrobeniusSeries.mem_cyclotomic_idealPiPowTorsion_iff`: iterated-series and $p^n$-th root-of-unity characterizations of the Lubin–Tate division tower.

**Sources**: Hazewinkel 1978, *Formal Groups and Applications*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Point Modules and $\mathfrak{a}$-Torsion Submodules of Formal $A$-Modules

`PaperLib.Algebra.Module.FormalGroupsModules.PointModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/FormalGroupsModules/PointModule.lean) · 80 public theorems · 29 definitions · 1,031 lines

This module equips the power-series, topologically nilpotent, and adic-ideal point groups of a one-dimensional formal $A$-module `M : PaperLib.FormalGroup.FormalModule A F` with canonical global `Module A` structures, proves $A$-linear functoriality of `PaperLib.FormalGroup.FormalModuleHom` and `PaperLib.FormalGroup.FormalModuleIso`, identifies adic points of the additive formal $R$-module with the ideal $I$ as an $R$-module, and develops $\mathfrak{a}$-torsion and $a$-torsion $A$-submodules:

1. **Action ring homomorphisms and point $A$-module carriers**: `pointActionRingHom`, `topNilpotentPointActionRingHom`, and `idealPointActionRingHom` compose `M.action` with the evaluation ring homomorphisms from `PaperLib.Algebra.Module.FormalGroupsModules.Endomorphism`; the wrapper types `M.Point σ`, `M.TopNilpotentPoint B`, and `M.IdealPoint I` carry clash-free global `AddCommGroup` and `Module A` instances together with additive equivalences `toPointAddEquiv` to `F.Point σ`, `F.TopNilpotentPoint B`, and `F.idealPointSubgroup I`.
2. **Additive adic-ideal isomorphism**: `PaperLib.FormalGroup.FormalModule.additiveIdealPointLinearEquiv` refines `Ideal.additiveFormalGroupPointEquiv I` to an $R$-linear equivalence `(PaperLib.FormalGroup.FormalModule.additive R R).IdealPoint I ≃ₗ[R] I` for any adic ideal `I : Ideal B` of a complete Hausdorff linearly topologized `R`-algebra `B`.
3. **$A$-linear functoriality**: `PaperLib.FormalGroup.FormalModuleHom` induces $A$-linear maps `toPointLinearMap`, `toTopNilpotentPointLinearMap`, and `toIdealPointLinearMap`, and `PaperLib.FormalGroup.FormalModuleIso` induces $A$-linear equivalences `toPointLinearEquiv`, `toTopNilpotentPointLinearEquiv`, and `toIdealPointLinearEquiv`.
4. **$\mathfrak{a}$-torsion and $a$-torsion $A$-submodules**: `M.idealTorsion B 𝔞`, `M.elemTorsion B a` (with `M.elemTorsion B a = M.idealTorsion B (Ideal.span {a})`), and `M.idealPointTorsion I 𝔞`, together with $A$-linear functoriality under homomorphisms and isomorphisms (an internal nontrivial torsion witness over `ℤ` is verified privately).

**Main definitions**

- `PaperLib.FormalGroup.FormalModule.pointActionRingHom`, `PaperLib.FormalGroup.FormalModule.topNilpotentPointActionRingHom`, `PaperLib.FormalGroup.FormalModule.idealPointActionRingHom`
- `PaperLib.FormalGroup.FormalModule.Point`, `PaperLib.FormalGroup.FormalModule.Point.toPointAddEquiv`, `PaperLib.FormalGroup.FormalModule.TopNilpotentPoint`, `PaperLib.FormalGroup.FormalModule.TopNilpotentPoint.toPointAddEquiv`, `PaperLib.FormalGroup.FormalModule.IdealPoint`, `PaperLib.FormalGroup.FormalModule.IdealPoint.toPointAddEquiv`, `PaperLib.FormalGroup.FormalModule.IdealPoint.subtypeLinearMap`, `PaperLib.FormalGroup.FormalModule.additiveIdealPointLinearEquiv`
- `PaperLib.FormalGroup.FormalModuleHom.toPointLinearMap`, `PaperLib.FormalGroup.FormalModuleIso.toPointLinearEquiv`, `PaperLib.FormalGroup.FormalModuleHom.toTopNilpotentPointLinearMap`, `PaperLib.FormalGroup.FormalModuleIso.toTopNilpotentPointLinearEquiv`, `PaperLib.FormalGroup.FormalModuleHom.toIdealPointLinearMap`, `PaperLib.FormalGroup.FormalModuleIso.toIdealPointLinearEquiv`
- `PaperLib.FormalGroup.FormalModule.idealTorsion`, `PaperLib.FormalGroup.FormalModule.elemTorsion`, `PaperLib.FormalGroup.FormalModule.idealPointTorsion`, `PaperLib.FormalGroup.FormalModule.idealPointElemTorsion`, `PaperLib.FormalGroup.FormalModuleHom.idealTorsionLinearMap`, `PaperLib.FormalGroup.FormalModuleHom.elemTorsionLinearMap`, `PaperLib.FormalGroup.FormalModuleHom.idealPointTorsionLinearMap`, `PaperLib.FormalGroup.FormalModuleHom.idealPointElemTorsionLinearMap`, `PaperLib.FormalGroup.FormalModuleIso.idealTorsionLinearEquiv`, `PaperLib.FormalGroup.FormalModuleIso.elemTorsionLinearEquiv`, `PaperLib.FormalGroup.FormalModuleIso.idealPointTorsionLinearEquiv`, `PaperLib.FormalGroup.FormalModuleIso.idealPointElemTorsionLinearEquiv`

**Main results**

- `PaperLib.FormalGroup.FormalModule.Point.instAddCommGroup`, `PaperLib.FormalGroup.FormalModule.Point.instModule`, `PaperLib.FormalGroup.FormalModule.TopNilpotentPoint.instAddCommGroup`, `PaperLib.FormalGroup.FormalModule.TopNilpotentPoint.instModule`, `PaperLib.FormalGroup.FormalModule.IdealPoint.instAddCommGroup`, `PaperLib.FormalGroup.FormalModule.IdealPoint.instModule`
- `PaperLib.FormalGroup.FormalModule.coe_additiveIdealPointLinearEquiv`, `PaperLib.FormalGroup.FormalModule.val_additiveIdealPointLinearEquiv_symm`
- `PaperLib.FormalGroup.FormalModuleHom.toPointLinearMap_id`, `PaperLib.FormalGroup.FormalModuleHom.toPointLinearMap_comp`, `PaperLib.FormalGroup.FormalModuleHom.toTopNilpotentPointLinearMap_id`, `PaperLib.FormalGroup.FormalModuleHom.toTopNilpotentPointLinearMap_comp`, `PaperLib.FormalGroup.FormalModuleHom.toIdealPointLinearMap_id`, `PaperLib.FormalGroup.FormalModuleHom.toIdealPointLinearMap_comp`
- `PaperLib.FormalGroup.FormalModule.elemTorsion_eq_idealTorsion_span`, `PaperLib.FormalGroup.FormalModule.idealTorsion_bot`, `PaperLib.FormalGroup.FormalModule.idealTorsion_top`, `PaperLib.FormalGroup.FormalModule.idealTorsion_anti`, `PaperLib.FormalGroup.FormalModule.idealPointElemTorsion_eq_idealPointTorsion_span`
- `PaperLib.FormalGroup.FormalModuleHom.map_idealTorsion_le`, `PaperLib.FormalGroup.FormalModuleHom.map_elemTorsion_le`, `PaperLib.FormalGroup.FormalModuleHom.map_idealPointTorsion_le`, `PaperLib.FormalGroup.FormalModuleHom.map_idealPointElemTorsion_le`

**Sources**: [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*; [Fröhlich 1968](https://doi.org/10.1007/bfb0074373), *Formal Groups*; [Lubin & Tate 1965](https://doi.org/10.2307/1970622), *Formal Complex Multiplication in Local Fields*; [Drinfeld 1974](https://doi.org/10.1070/sm1974v023n04abeh001731), *Elliptic modules*; [Strauch 2008](https://doi.org/10.1016/j.aim.2007.07.005), *Deformation spaces of one-dimensional formal modules and their cohomology*


### Goldie Torsion, S-Closed Submodules, CLS and Goldie-Extending Modules, and Rational Hulls

`PaperLib.Algebra.Module.GoldieExtending` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/GoldieExtending.lean) · 79 public theorems · 14 definitions · 1,330 lines

This module develops singular modules, Goldie's second singular (torsion) submodule $Z_2(M)$, $\mathscr{S}$-closed (nonsingularly closed) submodules, Tercan's `CLS`-modules, Akalan–Birkenmeier–Tercan's Goldie-extending (`G`-extending) modules, and Findlay–Lambek rational hulls:

1. **Singular modules and direct-sum essentiality**: `Module.IsSingular`, closure under injective and surjective linear maps, vanishing of modules that are simultaneously singular and nonsingular, singularity of quotients modulo essential submodules, product decomposition of `Module.singularSubmodule`, and essentiality of binary products and internal disjoint suprema.
2. **Second singular (Goldie torsion) submodule**: `Module.secondSingularSubmodule`, Goodearl's theorem (`Module.isNonsingular_quotient_secondSingularSubmodule`), functoriality, injective pullback, idempotence (`Module.secondSingularSubmodule_self`), external product and internal `IsCompl` decompositions, and vanishing of homomorphisms into nonsingular modules.
3. **$\mathscr{S}$-closed submodules, `CLS`-modules, and Goldie-extending modules**: `Submodule.IsSClosed`, comparison with `Submodule.IsClosedSubmodule`, the Smith–Tercan extension lemma (`Submodule.IsClosedSubmodule.isCompl_of_forall_extend`), `Module.IsCLS` with direct summand inheritance and extending quotients modulo $\mathscr{S}$-closed submodules, `Module.IsGoldieExtending`, extending instances for uniform and semisimple modules, the implication chain `IsExtending → IsGoldieExtending → IsCLS`, and equivalence of all three over nonsingular modules (`Module.IsNonsingular.isExtending_tfae`).
4. **Idempotent lifting, Findlay–Lambek rational hulls, and separation witnesses**: `Module.IsCLS.of_isEssential_of_idempotent_lift`, `TauCeti.IsInjectiveEnvelope.rationalHull` with uniqueness up to `R`-linear isomorphism, unique endomorphism and idempotent extension from `M` to its rational hull, `CLS` ascent to `Module.rationalHull`, collapse of the rational hull to the injective envelope for nonsingular modules, and concrete `[Nontrivial]` separation witnesses over `ℤ`, `ZMod 4`, and `Polynomial ℤ`.

**Main declarations**

- `Module.IsSingular`, `LinearEquiv.isSingular_iff`, `Module.subsingleton_of_isSingular_and_isNonsingular`, `TauCeti.IsEssential.isSingular_quotient`, `TauCeti.IsEssential.prod`, `Submodule.isEssential_sup_of_disjoint`.
- `Module.secondSingularSubmodule`, `Module.secondSingularSubmodule_eq_bot_iff`, `Module.isNonsingular_quotient_secondSingularSubmodule`, `LinearMap.map_secondSingularSubmodule_le`, `LinearMap.comap_secondSingularSubmodule_of_injective`, `Module.secondSingularSubmodule_self`, `Module.secondSingularSubmodule_prod`, `Module.secondSingularSubmoduleProdEquiv`, `Module.secondSingularSubmodule_eq_sup_of_isCompl`, `LinearMap.eq_zero_of_secondSingularSubmodule_eq_top_of_isNonsingular`.
- `Submodule.IsSClosed`, `Module.isSClosed_secondSingularSubmodule`, `Submodule.IsSClosed.isClosedSubmodule`, `Submodule.IsClosedSubmodule.isSClosed_of_isNonsingular`, `Submodule.IsClosedSubmodule.isCompl_of_forall_extend`, `Module.IsCLS`, `Module.IsCLS.of_isCompl`, `Module.IsCLS.isExtending_quotient_of_isSClosed`, `Module.IsGoldieExtending`, `Module.IsGoldieExtending.instIsCLS`, `Module.IsNonsingular.isExtending_tfae`, `Module.IsUniform.instIsExtending`, `IsSemisimpleModule.instIsExtending`.
- `Module.IsCLS.of_isEssential_of_idempotent_lift`, `TauCeti.IsInjectiveEnvelope.rationalHull`, `TauCeti.IsInjectiveEnvelope.rationalHullEquiv`, `TauCeti.IsInjectiveEnvelope.exists_idempotent_end_rationalHull`, `TauCeti.IsInjectiveEnvelope.isCLS_rationalHull`, `Module.rationalHull`, `Module.toRationalHull`, `Module.IsCLS.rationalHull`.

**Literature-linked results**

- *theorem, close match* — Properties of Goldie's torsion submodule, S-closed complements, Goldie-extending decompositions, and Findlay–Lambek rational hulls. (79 declarations; Goldie 1964; Findlay & Lambek 1958; Akalan, Birkenmeier & Tercan 2009)

**Sources**: [Mohamed & Müller 1990](https://doi.org/10.1017/cbo9780511600692), *Continuous and Discrete Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Goldie 1964](https://doi.org/10.1016/0021-8693(64)90023-7), *Torsion-free modules and rings*; [Findlay & Lambek 1958](https://doi.org/10.4153/cmb-1958-009-3), *A Generalized Ring of Quotients I*; [Akalan, Birkenmeier & Tercan 2009](https://doi.org/10.1080/00927870802254843), *Goldie Extending Modules*


### Utumi's Endomorphism Theorem for Injective Modules and Square-Free Modules

`PaperLib.Algebra.Module.InjectiveEnd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/InjectiveEnd.lean) · 19 public theorems · 1 definitions · 957 lines

This module develops two general pieces of module-theoretic infrastructure over associative rings and semirings `R`:

1. **Utumi's theorem for `Module.End R M` of an injective module `M`** (`[Module.Injective R M]`):
- **Jacobson radical via essential kernels**: an endomorphism `f : Module.End R M` lies in `Ring.jacobson (Module.End R M)` if and only if `TauCeti.IsEssential (LinearMap.ker f)` (`Module.End.mem_jacobson_iff_isEssential_ker`).
- **Von Neumann regularity of the radical quotient**: `Module.End R M ⧸ Ring.jacobson _` is a von Neumann regular ring (`Module.End.isVonNeumannRegular_quotient_jacobson`).
- **Idempotent lifting modulo `Ring.jacobson`**: every idempotent modulo `Ring.jacobson` (`f - f * f ∈ Ring.jacobson (Module.End R M)`) lifts to a genuine idempotent `e : Module.End R M` with `e - f ∈ Ring.jacobson (Module.End R M)` (`Module.End.exists_isIdempotentElem_sub_mem_jacobson`); consequently, every `f` shares its left and right principal ideals modulo `Ring.jacobson` with idempotents (`Module.End.exists_isIdempotentElem_eq_mul_add_mem_jacobson_left`, `Module.End.exists_isIdempotentElem_eq_mul_add_mem_jacobson_right`), and `f ∈ e * S` holds if and only if `LinearMap.range f ≤ LinearMap.range e` (`Module.End.mem_mul_top_iff_range_le`).
- **Osofsky–Utumi left-congruence criterion**: `g - h * f ∈ Ring.jacobson (Module.End R M)` for some `h` holds if and only if `LinearMap.ker f ⊓ A ≤ LinearMap.ker g` for some essential submodule `A` of `M` (`Module.End.exists_sub_mul_mem_jacobson_iff_exists_isEssential_ker_inf_le`).
2. **Summand-square-free modules** (`Module.IsSquareFree`): a module `M` over a semiring `R` satisfies `Module.IsSquareFree R M` if it contains no pair of isomorphic nonzero disjoint submodules `A, B` whose sum `A ⊔ B` is a direct summand of `M` (equivalently, over a ring `R`, no direct summand `D` linearly equivalent to `X × X` for a nonzero submodule `X` of `M`). For injective modules this coincides with the classical square-free condition (having no nonzero square submodule), while for general non-injective modules it is strictly weaker. We establish `LinearEquiv` invariance, direct-summand inheritance, indecomposable sufficiency, intersection-envelope lemmas for injective `Module.IsSquareFree` modules (`Module.IsSquareFree.isInjectiveEnvelope_inf_of_equiv`, `Module.IsSquareFree.isInjectiveEnvelope_inf_sup_inf_of_isCompl`), and concrete examples over `ℤ`: `ℚ` is injective and summand-square-free, while `ℚ × ℚ` is injective and not summand-square-free.

**Main declarations**

- `Module.End.mem_jacobson_iff_isEssential_ker`, `Module.End.isVonNeumannRegular_quotient_jacobson`, `Module.End.exists_isIdempotentElem_sub_mem_jacobson`, `Module.End.exists_isIdempotentElem_quotient_mk_eq`, `Module.End.exists_isIdempotentElem_eq_mul_add_mem_jacobson_left`, `Module.End.exists_isIdempotentElem_eq_mul_add_mem_jacobson_right`, `Module.End.mem_mul_top_iff_range_le`, `Module.End.exists_sub_mul_mem_jacobson_iff_exists_isEssential_ker_inf_le`.
- `Module.IsSquareFree`, `Module.isSquareFree_def`, `Module.isSquareFree_iff`, `Module.isSquareFree_iff_forall_isCompl`, `Module.IsSquareFree.of_linearEquiv`, `LinearEquiv.isSquareFree_iff`, `Module.IsSquareFree.of_isCompl`, `Module.IsSquareFree.of_isIndecomposableModule`, `Module.IsSquareFree.isInjectiveEnvelope_inf_of_equiv`, `Module.IsSquareFree.isInjectiveEnvelope_inf_sup_inf_of_isCompl`.
- `Module.isSquareFree_int_rat`, `Module.not_isSquareFree_int_rat_prod`.

**Literature-linked results**

- *theorem, close match* — Utumi's theorem identifying the Jacobson radical of End_R(M) with essential-kernel endomorphisms and von Neumann regularity of End_R(M)/J(End_R(M)). (19 declarations; Utumi 1965; Faith & Utumi 1964)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Facchini 1998](https://doi.org/10.1007/978-3-0348-0303-8), *Module Theory: Endomorphism rings and direct sum decompositions in some classes of modules*; [Utumi 1965](https://doi.org/10.1090/s0002-9947-1965-0174592-8), *On Continuous Rings and Self Injective Rings*; [Faith & Utumi 1964](https://doi.org/10.1007/bf01589182), *Quasi-injective modules and their endomorphism rings*


### Nine Lemma Diagram Chases and First Cohomology of Linear Involutions

`PaperLib.Algebra.Module.InvolutionCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/InvolutionCohomology.lean) · 52 public theorems · 12 definitions · 807 lines

This module develops elementwise homological diagram chases for module grids together with the first group cohomology of a linear involution over an arbitrary ring, extending `PaperLib.Algebra.CharP.Two`:

1. **Three-by-three Nine Lemma diagram chases (`PaperLib.LinearMap`)**: sharp elementwise chases on commutative $3 \times 3$ and four-column resolution grids of $R$-linear maps, deriving bottom-row surjectivity over a semiring, bottom-row injectivity, middle exactness (`Function.Exact`), and full bottom-row short exactness over a ring.
2. **First group cohomology of a linear involution (`PaperLib.Module.End`)**: for $\sigma \in \mathrm{End}_R(M)$ over any ring $R$, the fixed submodule $\ker(1 - \sigma)$, the anti-fixed submodule $\ker(1 + \sigma)$, the coboundary operator $1 - \sigma : M \to \ker(1 + \sigma)$ when $\sigma^2 = 1$, and first involution cohomology $H^1(\langle \sigma \rangle, M)$, equipped with its canonical $\mathbb{F}_2$-vector space structure, equivariant functoriality (`involutionH1Map`, `involutionH1Congr`), vanishing when $2 \in R^\times$, guarded finite-rank $\mathbb{F}_2$-basis isomorphism, and integral separation results on $\mathbb{Z}$ versus $R \times R$.

**Main definitions**

- `PaperLib.Module.End.involutionFixed`, `PaperLib.Module.End.involutionAntiFixed`: fixed (`+1`-eigenspace) and anti-fixed (`-1`-eigenspace) submodules of `σ : Module.End R M`.
- `PaperLib.Module.End.oneSubToAntiFixed`, `PaperLib.Module.End.involutionCoboundary`: coboundary operator `1 - σ : M →ₗ[R] involutionAntiFixed σ` (for `σ * σ = 1`) and coboundary submodule `((1 - σ)(M)) ∩ ker (1 + σ)`.
- `PaperLib.Module.End.InvolutionH1`, `PaperLib.Module.End.InvolutionH1.instAddCommGroup`, `PaperLib.Module.End.InvolutionH1.mk`, `PaperLib.Module.End.InvolutionH1.instModuleZModTwo`: first involution cohomology `H¹(⟨σ⟩, M)` with its quotient homomorphism and canonical `ZMod 2`-vector space structure.
- `PaperLib.Module.End.involutionAntiFixedMap`, `PaperLib.Module.End.involutionH1Map`, `PaperLib.Module.End.involutionH1Congr`: equivariant restriction, covariant `ZMod 2`-linear pushforward, and equivariant equivalence on `InvolutionH1`.
- `PaperLib.Module.End.involutionFixedAntiFixedEquiv`, `PaperLib.Module.End.involutionH1EquivFinZModTwo`, `PaperLib.Module.End.involutionH1NegOneIntEquiv`: eigenspace splitting when `2` is invertible, finite-rank `ZMod 2`-basis isomorphism, and explicit `ZMod 2` isomorphism for `-1` on `ℤ`.

**Main results**

- `PaperLib.LinearMap.surjective_bottom_of_surjective_middle_and_column`, `PaperLib.LinearMap.injective_bottom_of_injective_rows_and_columns`, `PaperLib.LinearMap.injective_bottom_of_exact`, `PaperLib.LinearMap.exact_bottom_of_exact_rows_and_columns`, `PaperLib.LinearMap.exact_bottom_of_exact`, `PaperLib.LinearMap.exact_bottom_of_surjective_top`, `PaperLib.LinearMap.shortExact_bottom_of_nine_lemma`: elementwise $3 \times 3$ and four-column Nine Lemma diagram chases for $R$-linear maps.
- `PaperLib.Module.End.involutionCoboundary_eq_top_of_isUnit_two`, `PaperLib.Module.End.surjective_oneSubToAntiFixed_of_isUnit_two`, `PaperLib.Module.End.subsingleton_involutionH1_of_isUnit_two`: vanishing of `InvolutionH1 σ` when `2` is a unit in `R`.
- `PaperLib.Module.End.natCard_involutionH1_eq_two_pow_finrank`: cardinality `2 ^ finrank` for finite-dimensional `InvolutionH1 σ`.
- `PaperLib.Module.End.nontrivial_involutionH1_neg_one_int`, `PaperLib.Module.End.finrank_involutionH1_neg_one_int`, `PaperLib.Module.End.subsingleton_involutionH1_swapProd`: integral separation between `-1 : Module.End ℤ ℤ` (`dim = 1`) and coordinate swap `swapProd R` (`H¹ = 0`).

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cartan & Eilenberg 1956](https://zbmath.org/?q=an%3A0075.24305), *Homological Algebra*


### Kaplansky's Theorem for $\lambda$-Generated Direct Summands

`PaperLib.Algebra.Module.KaplanskySummand` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/KaplanskySummand.lean) · 39 public theorems · 8 definitions · 1,486 lines

This module develops the cardinality-bounded generation API (`IsCardGenerated`) for modules over associative unital semirings and proves Kaplansky's theorem for arbitrary infinite cardinals $\lambda \ge \aleph_0$, together with a sharpness counterexample at $\lambda = 1$:

1. **Cardinality-bounded module generation (`PaperLib.Algebra.Module.IsCardGenerated`)**: equivalent characterizations via $\le \lambda$-indexed generating families and free quotients, monotonicity in $\lambda$, identification of $\le \aleph_0$-generation with countable generation, inclusion of finitely generated modules, closure under surjective $R$-linear maps, isomorphisms, retracts, direct summands, and $\le \lambda$-indexed direct sums.
2. **Coordinate submodules and invariant extensions**: coordinate submodules `coordSubmodule` along an isomorphism `M ≃ₗ[R] ⨁ i, G i`, their lattice and support properties, support containment for $\le \lambda$-generated submodules, and the $\omega$-step invariant extension and successor-step splitting lemmas.
3. **Kaplansky's theorem (`PaperLib.Algebra.Module.kaplansky_lambda_summand_internal`, `PaperLib.Algebra.Module.kaplansky_lambda_summand_retract`, `PaperLib.Algebra.Module.kaplansky_countable_summand`)**: for any associative unital ring `R` and infinite cardinal $\lambda \ge \aleph_0$, every direct summand of a direct sum of $\le \lambda$-generated left `R`-modules is isomorphic to a direct sum of $\le \lambda$-generated left `R`-modules (and internally decomposes as such a direct sum).
4. **Sharpness at $\lambda = 1$**: over $\mathbb{Z}[\sqrt{-5}]$, the non-principal ideal $(2, 1 + \sqrt{-5})$ is a direct summand of $R \times R$ yet is not isomorphic to any direct sum of $\le 1$-generated modules.

**Main definitions**

- `PaperLib.Algebra.Module.IsCardGenerated`
- `PaperLib.Algebra.Module.coordSubmodule`
- `PaperLib.Algebra.Module.IsCoordInvariant`

**Main results**

- `PaperLib.Algebra.Module.isCardGenerated_tfae`, `PaperLib.Algebra.Module.isCardGenerated_aleph0_iff_countable`, `PaperLib.Algebra.Module.IsCardGenerated.directSum`
- `PaperLib.Algebra.Module.exists_subset_coordSubmodule_of_isCardGenerated`
- `PaperLib.Algebra.Module.exists_invariant_extend`, `PaperLib.Algebra.Module.exists_step_split`
- `PaperLib.Algebra.Module.kaplansky_lambda_summand_internal`, `PaperLib.Algebra.Module.kaplansky_lambda_summand_retract`, `PaperLib.Algebra.Module.kaplansky_lambda_summand_prod`, `PaperLib.Algebra.Module.kaplansky_countable_summand`
- `PaperLib.Algebra.Module.not_nonempty_linearEquiv_directSum_one_generated_zsqrtd_neg_five`

**Literature-linked results**

- *theorem, close match* — Proves the cardinality-bounded generation characterizations and closure properties, coordinate submodule lattice and support containment lemmas, invariant extension and successor-step splitting lemmas, Kaplansky's theorem for infinite cardinals (internal, retract, external product, and countably generated forms), and the lambda = 1 sharpness counterexample in Z[sqrt(-5)]. (39 declarations; Kaplansky 1958)

**Sources**: [Kaplansky 1958](https://doi.org/10.2307/1970252), *Projective Modules*


### Laurent Deperiodization and Homological Shearing Equivalences

`PaperLib.Algebra.Module.LaurentDeperiodization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/LaurentDeperiodization.lean) · 66 public theorems · 36 definitions · 1,219 lines

This module develops Laurent deperiodization for periodic `ℤ`-graded modules over a `ℤ`-graded ring and the homological shearing autoequivalence on `ℤ`-graded cochain complexes, together with positive and negative separation witnesses. All results are proved under standard Lean axioms.

**Main definitions**

- `GradedModule.PeriodicGradedModule`, `GradedModule.PeriodicGradedModule.Hom`, `GradedModule.PeriodicGradedModule.toZero`, `GradedModule.PeriodicGradedModule.shiftIso`: periodic `ℤ`-graded modules over a `ℤ`-graded ring `𝒜 : ℤ → σ` with invertible degree-`1` periodicity isomorphism commuting with homogeneous scalar multiplication, their category, and canonical transition isomorphisms.
- `GradedModule.PeriodicGradedModule.degZeroRingHom`, `GradedModule.PeriodicGradedModule.degZeroModule`: reconstructed ungraded `A`-module structure on the degree-`0` component `N.piece 0`.
- `GradedModule.deperiodizeFunctor`, `GradedModule.degZeroFunctor`, `GradedModule.deperiodizationEquivalence`: the Laurent deperiodization equivalence `ModuleCat A ≌ GradedModule.PeriodicGradedModule 𝒜`.
- `GradedModule.PeriodicGradedModule.laurentRingHom`, `GradedModule.PeriodicGradedModule.laurentModule`: canonical `LaurentPolynomial ℤ`-module structure on `⨁ n : ℤ, N.piece n` sending `T 1` to `shift` and `T (-1)` to `shift.symm`.
- `CochainComplex.shearFunctor`, `CochainComplex.unshearFunctor`, `CochainComplex.shearingEquivalence`, `CochainComplex.shearFunctorZero`, `CochainComplex.shearFunctorShiftComm`, `CochainComplex.shearFunctorObjX`: the homological shearing autoequivalence `(X^⇒)_i = (X_i)⟦-2i⟧` on `Discrete ℤ ⥤ CochainComplex C ℤ`.
- `GradedModule.SemiPeriodicGradedModule`, `GradedModule.semiPeriodicDegZeroFunctor`: semi-periodic `ℤ`-graded modules with a possibly non-invertible degree-`1` shift map.

**Main results**

- `GradedModule.PeriodicGradedModule.toZero_hsmul`, `GradedModule.PeriodicGradedModule.shiftIso_hsmul`: equivariance of the degree-shift identifications with respect to the homogeneous `𝒜`-action.
- `GradedModule.PeriodicGradedModule.laurentAction_T_one`, `GradedModule.PeriodicGradedModule.laurentAction_T_neg_one`, `GradedModule.PeriodicGradedModule.laurentAction_comm_hsmul`: action of `T 1` and `T (-1)` and commutativity of the `LaurentPolynomial ℤ`-action with `hsmulSum`.
- `CochainComplex.shearFunctor_sign_even`: differentials are untwisted under homological shearing because `-2 * i` is even.
- `GradedModule.laurentIntDeperiodizationWitness`, `GradedModule.not_faithful_semiPeriodicDegZeroFunctor`, `GradedModule.not_isEquivalence_semiPeriodicDegZeroFunctor`, `CochainComplex.shearedWeightOneWitness`: positive instantiation witnesses and a non-invertible semi-periodic counterexample showing `semiPeriodicDegZeroFunctor` is not faithful.

**Literature-linked results**

- *theorem, close match* — Equivalence between modules over a Z-graded ring and periodic graded modules over its Laurent extension, and homological shearing equivalences. (66 declarations; Năstăsescu & Van Oystaeyen 2004; Dade 1980)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Cartan & Eilenberg 1956](https://zbmath.org/?q=an%3A0075.24305), *Homological Algebra*; [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*; [Dade 1980](https://doi.org/10.1007/bf01161413), *Group-graded rings and modules*


### Left T-Nilpotent Ideals and Noncommutative Bass's Theorem P

`PaperLib.Algebra.Module.LeftPerfect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/LeftPerfect.lean) · 24 public theorems · 3 definitions · 934 lines

This module develops left T-nilpotent ideals over general (not necessarily commutative) associative unital rings `R`, establishes Nakayama's lemma and superfluity for arbitrary modules, and proves the noncommutative Bass Theorem P characterizing left perfect rings:

1. **Left T-nilpotent ideals (`Ideal.IsLeftTNilpotent`)**: using the ordered finite prefix product `Ideal.leftSeqProd a n = a 0 * a 1 * ... * a (n - 1)`, a left ideal `I` of `R` is left T-nilpotent if every sequence `a : ℕ → R` in `I` satisfies `Ideal.leftSeqProd a N = 0` for some `N`. We establish closure under nilpotent ideals, nilness, containment in `Ring.jacobson R`, downward closure, preservation along surjective ring homomorphisms, equivalence with `Ideal.IsTNilpotent` over commutative rings, Nakayama's lemma (`Subsingleton M` when `I • ⊤ = ⊤`) for arbitrary left `R`-modules, and superfluity of `I • ⊤`.
2. **Noncommutative Bass's Theorem P (`Ring.isLeftPerfect_ring_tfae`)**: for any ring `R : Type u`, the following four conditions are equivalent:
1. `R` is left perfect (`Ring.IsLeftPerfect R`);
2. `R` satisfies DCC on principal right ideals (`Ring.HasDCCPrincipalRightIdeals R`);
3. every left `R`-module in `Type u` satisfying `Module.IsFlat R M` is projective;
4. `R ⧸ Ring.jacobson R` is a semisimple ring and `Ring.jacobson R` is left T-nilpotent.
3. **Structural corollaries and non-vacuity witnesses**: consequences of `Ring.IsLeftPerfect R`, universe-polymorphic projective covers (`Ring.IsLeftPerfect.exists_isProjectiveCover_univ`), existence of maximal submodules for nontrivial projective modules, and concrete witnesses that `Matrix (Fin 2) (Fin 2) ℚ` is left perfect (and noncommutative) whereas `ℤ` fails DCC on principal right ideals.

**Main declarations**

- `Ideal.leftSeqProd`, `Ideal.leftSeqProd_zero`, `Ideal.leftSeqProd_succ`, `Ideal.IsLeftTNilpotent`, `Ideal.isLeftTNilpotent_def`, `Ideal.isLeftTNilpotent_iff`, `Ideal.IsLeftTNilpotent.of_isNilpotent`, `Ideal.IsLeftTNilpotent.isNil`, `Ideal.IsLeftTNilpotent.le_jacobson`, `Ideal.IsLeftTNilpotent.of_le`, `Ideal.isLeftTNilpotent_bot`, `Ideal.IsLeftTNilpotent.map`, `Ideal.isLeftTNilpotent_iff_isTNilpotent`, `Ideal.IsLeftTNilpotent.nakayama`, `Ideal.IsLeftTNilpotent.isSuperfluous`
- `Ring.HasDCCPrincipalRightIdeals`, `Ring.hasDCCPrincipalRightIdeals_def`, `Ring.hasDCCPrincipalRightIdeals_iff`, `Ring.isLeftPerfect_ring_tfae`
- `Ring.IsLeftPerfect.isSemisimpleRing_quotient_jacobson`, `Ring.IsLeftPerfect.isLeftTNilpotent_jacobson`, `Ring.IsLeftPerfect.hasDCCPrincipalRightIdeals`, `Ring.IsLeftPerfect.projective_of_isFlat`, `Ring.IsLeftPerfect.exists_isProjectiveCover_univ`, `Ring.IsLeftPerfect.exists_coatom_of_projective`
- `Ring.isLeftPerfect_matrix_two_rat`, `Ring.not_hasDCCPrincipalRightIdeals_int`

**Literature-linked results**

- *theorem, close match* — Properties of left T-nilpotent ideals and noncommutative Bass's Theorem P characterizing left perfect rings. (24 declarations; Bass 1960; Jacobson 1956)

**Sources**: [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Bass 1960](https://doi.org/10.1090/s0002-9947-1960-0157984-8), *Finitistic Dimension and a Homological Generalization of Semi-Primary Rings*; [Jacobson 1956](https://doi.org/10.1090/coll/037), *Structure of Rings*


### Semiperfect and Left Perfect Rings, Trace Ideals, Heller Stabilization, and Connected Spectra

`PaperLib.Algebra.Module.ProjectiveCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/ProjectiveCover.lean) · 37 public theorems · 2 definitions · 869 lines

This module develops four pillars of projective module theory on top of `TauCeti` and `PaperLib`:

1. **Bass's semiperfect characterization and left perfect rings**: permanence of `TauCeti.IsProjectiveCover` under finite products, superfluous lifts, and semilinear equivalences; Bass's Characterization Theorem identifying `TauCeti.IsSemiperfectRing R` with projective-cover existence for finitely generated modules (in any universe) and for cyclic quotients `R ⧸ I`; and `Ring.IsLeftPerfect`, its semiprimary sufficiency, `RingEquiv` invariance, and implication of `TauCeti.IsSemiperfectRing`.
2. **Trace ideal of a module and projective idempotence**: `Module.traceIdeal R M` over any semiring `R`, its two-sided ideal instance, finite dual-evaluation membership criterion, `LinearEquiv` invariance, binary product additivity, bridge to `TauCeti.Module.IsGenerator`, dual-basis generation `traceIdeal R P • ⊤ = ⊤`, and idempotence `(traceIdeal R P) ^ 2 = traceIdeal R P` for projective modules.
3. **Heller–Schanuel stable isomorphism theorem**: homotopy invariance of `PaperLib.LinearMap.IsProjectiveHomotopyEquiv`, Heller's morphism-level and module-level stabilization equivalences via `A × P ≃ₗ[R] B × Q` (`P, Q` projective), Schanuel syzygy invariance, and comparison with `TauCeti.StableEquivalent`.
4. **Prime spectrum connectedness and separation witnesses**: unconditional equivalence `ConnectedSpace (PrimeSpectrum R) ↔ TauCeti.IsIndecomposableModule R R` over any commutative ring `R`, together with `[Nontrivial]` separation witnesses over `ℤ`, `ZMod 4`, and `ZMod 6`.

**Main declarations**

- `Ring.IsLeftPerfect`, `Ring.IsLeftPerfect.of_isSemiprimaryRing`, `Ring.IsLeftPerfect.isSemiperfectRing`, `RingEquiv.isLeftPerfect_iff`
- `TauCeti.IsSemiperfectRing.exists_isProjectiveCover_of_finite`, `TauCeti.isSemiperfectRing_iff_forall_quotient_ideal`, `TauCeti.isSemiperfectRing_iff_forall_finite`, `TauCeti.isSemiperfectRing_tfae`, `RingEquiv.isSemiperfectRing_iff`
- `Module.traceIdeal`, `Module.apply_mem_traceIdeal`, `Module.mem_traceIdeal_iff`, `Module.traceIdeal_prod`, `Module.isGenerator_iff_traceIdeal_eq_top`, `Module.mem_traceIdeal_smul_top`, `Module.traceIdeal_smul_top`, `Module.traceIdeal_sq_of_projective`
- `LinearMap.isProjectiveHomotopyEquiv_iff_exists_finsupp_linearEquiv`, `LinearMap.isProjectiveHomotopyEquiv_iff_exists_linearEquiv_projectiveHomotopic`, `LinearMap.isProjectiveHomotopyEquiv_iff_exists_linearEquiv_eq`, `LinearMap.isProjectiveHomotopyEquiv_tfae`, `Module.isProjectiveHomotopyEquiv_iff_exists_linearEquiv`, `Module.isProjectiveHomotopyEquiv_ker_of_surjective`, `TauCeti.StableEquivalent.isProjectiveHomotopyEquiv`
- `PrimeSpectrum.connectedSpace_iff_isIndecomposableModule_self`, `TauCeti.isIndecomposableModule_self_of_noZeroDivisors`, `TauCeti.not_isSemiperfectRing_int`, `Ring.zmod_four_isLeftPerfect_and_isIndecomposableModule`, `Ring.zmod_six_isLeftPerfect_and_not_isIndecomposableModule`

**Literature-linked results**

- *theorem, close match* — Bass's characterization of semiperfect rings via projective covers, trace-ideal criteria, and Heller stabilization. (37 declarations; Bass 1960; Kaplansky 1958; Heller 1960)

**Sources**: [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Facchini 1998](https://doi.org/10.1007/978-3-0348-0303-8), *Module Theory: Endomorphism rings and direct sum decompositions in some classes of modules*; [Bass 1960](https://doi.org/10.1090/s0002-9947-1960-0157984-8), *Finitistic Dimension and a Homological Generalization of Semi-Primary Rings*; [Kaplansky 1958](https://doi.org/10.2307/1970252), *Projective Modules*; [Heller 1960](https://doi.org/10.1090/s0002-9947-1960-0116045-4), *The Loop-Space Functor in Homological Algebra*


### Relative Eklof's Lemma and Special `Ext¹`-Preenvelopes in Module Categories

`PaperLib.Algebra.Module.RelativeEklof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/RelativeEklof.lean) · 12 public theorems · 8 definitions · 1,381 lines

This module develops transfinite extensions (`OrdinalFiltration`, `IsTransfiniteExtension`), the relative Eklof's Lemma with respect to an injective-pure exact structure `injectivePure (ExactStructure.abelian (ModuleCat.{v} R)) Y` and the exact structure of an admissible balanced pair `(X, Y)`, and the Eklof–Trlifaj small-object construction of special `Ext¹`-preenvelopes (`exists_specialExtOnePreenvelope`) for any ring `R : Type u` and independent module universe `v`.

**Main declarations**

- `ModuleCat.OrdinalFiltration`, `ModuleCat.IsTransfiniteExtension`: transfinite filtrations whose steps are `E`-inflations with successive quotients in `𝒢`, and API lemmas `isTransfiniteExtension_def`, `isTransfiniteExtension_iff`, `le_isTransfiniteExtension`, `isTransfiniteExtension_of_iso`, `coproduct_mem_isTransfiniteExtension`, `isClosedUnderColimitsOfShape_discrete_isTransfiniteExtension`.
- `ModuleCat.eklof_isExtOneOrthogonal`, `ModuleCat.isBalancedPair_eklof_isExtOneOrthogonal`: relative Eklof's Lemma for injective-pure exact structures and admissible balanced pairs.
- `ModuleCat.exists_specialExtOnePreenvelope`: existence of special `(S^{⊥₁})`-preenvelopes for the exact structure of any admissible balanced pair on `ModuleCat.{v} R`.
- `ModuleCat.isTransfiniteExtension_zmodFour_of_zmodTwo`, `ModuleCat.not_isExtOneOrthogonal_zmodTwo_int`, `ModuleCat.exists_specialExtOnePreenvelope_intMod_zmodTwo`: concrete witnesses in `ModuleCat.{0} ℤ`.

**Literature-linked results**

- *theorem, close match* — Relative Eklof's lemma for Ext¹-orthogonality and small-object special preenvelope constructions. (12 declarations; Eklof 1977; Eklof & Trlifaj 2001)

**Sources**: [Göbel & Trlifaj 2006](https://doi.org/10.1515/9783110199727), *Approximations and Endomorphism Algebras of Modules*; [Enochs & Jenda 2000](https://doi.org/10.1515/9783110803662), *Relative Homological Algebra*; [Eklof 1977](https://doi.org/10.1090/s0002-9947-1977-0453520-x), *Homological Algebra and Set Theory*; [Eklof & Trlifaj 2001](https://doi.org/10.1112/blms/33.1.41), *How To Make Ext Vanish*


### Relative Injectivity, Ojective Modules, and Ejective Modules

`PaperLib.Algebra.Module.RelativeOjective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/RelativeOjective.lean) · 60 public theorems · 7 definitions · 1,438 lines

This module develops pairwise relative injectivity (Azumaya), ojective and relatively ojective modules (Mohamed–Müller), and ejective modules (Akalan–Birkenmeier–Tercan):

1. **Pairwise relative injectivity (`Module.IsRelativelyInjective`)**: universe-polymorphic `M`-injectivity of `E`, equivalence with `LinearMap.IsRelativelyInjective` and `Module.IsQuasiInjective`, permanence properties, and **Azumaya's finite direct-sum laws** (`Module.isRelativelyInjective_prod_right_iff`, `Module.isRelativelyInjective_dfinsupp_right_iff`, `Module.isRelativelyInjective_isInternal_right_iff`).
2. **Ojective and relatively ojective modules (`Module.IsRelOjective`, `Module.IsRelativelyOjective`)**: relative-complement characterization of closed submodules (`Submodule.IsClosedSubmodule.maximal_disjoint_of_isEssential_sup`), **Mohamed–Müller Proposition 8, Lemma 6, and Theorem 7** (`Module.IsRelOjective.of_isCompl_right`, `Module.IsRelOjective.of_isCompl_left`, `Module.IsRelativelyOjective.isExtending_of_isCompl`, `Module.IsRelativelyOjective.isExtending_prod`), and `Module.IsRelativelyInjective.isRelOjective`.
3. **Ejective modules (`Module.IsRelEjective`)**: direct-summand inheritance, implications from relative injectivity and semisimplicity, **Akalan–Birkenmeier–Tercan Proposition 2.6** (`Module.IsRelEjective.prod_right`, `Module.IsRelEjective.dfinsupp_right`, `Module.IsRelEjective.isInternal_right`), and concrete `[Nontrivial]` witnesses over `ℤ`.

**Main declarations**

- `Module.IsRelativelyInjective`, `Module.isRelativelyInjective_iff_forall_subtype`, `Module.isQuasiInjective_iff_isRelativelyInjective_self`, `Module.IsRelativelyInjective.of_injective`, `LinearEquiv.isRelativelyInjective_congr`, `Module.isRelativelyInjective_prod_right_iff`, `Module.isRelativelyInjective_prod_left_iff`, `Module.isRelativelyInjective_of_isCompl_right_iff`, `Module.isRelativelyInjective_of_isCompl_left_iff`, `Module.isRelativelyInjective_dfinsupp_right_iff`, `Module.isRelativelyInjective_isInternal_right_iff`.
- `Module.IsRelOjective`, `LinearEquiv.isRelOjective_congr`, `Module.isRelOjective_iff_of_isCompl`, `Module.IsRelativelyOjective`, `Module.IsRelativelyOjective.symm`, `Submodule.IsClosedSubmodule.maximal_disjoint_of_isEssential_sup`, `Module.IsRelOjective.of_isCompl_right`, `Module.IsRelOjective.of_isCompl_left`, `Module.IsRelativelyOjective.of_isCompl`, `Module.IsRelativelyInjective.isRelOjective`, `Module.IsRelOjective.exists_isCompl_of_isClosedSubmodule`, `Module.IsRelativelyOjective.isExtending_of_isCompl`, `Module.IsRelativelyOjective.isExtending_prod`.
- `Module.IsRelEjective`, `LinearEquiv.isRelEjective_congr`, `Module.isRelEjective_iff_of_isCompl`, `Module.IsRelEjective.of_isCompl_left`, `Module.IsRelEjective.of_isCompl_right`, `Module.IsRelEjective.of_isCompl`, `Module.IsRelativelyInjective.isRelEjective`, `IsSemisimpleModule.isRelEjective`, `Module.IsRelEjective.prod_right`, `Module.IsRelEjective.of_isCompl_sum_right`, `Module.IsRelEjective.dfinsupp_right`, `Module.IsRelEjective.isInternal_right`, `Module.isRelativelyInjective_int_rat_zmod`, `Module.isRelOjective_int_rat_zmod`, `Module.isRelEjective_int_rat_zmod`, `Module.isRelOjective_int_zmod_two_zmod_four`, `Module.not_isRelEjective_int_zmod_two_zmod_four`, `Module.not_isRelativelyInjective_int_zmod_two_zmod_four`, `Module.not_isRelOjective_int_zmod_two_int`.

**Literature-linked results**

- *theorem, close match* — Closure laws, direct-summand permanence, and extending characterizations for relatively injective, ojective, and ejective modules. (60 declarations; Azumaya, Mbuntum & Varadarajan 1975; Mohamed & Müller 2002; Akalan, Birkenmeier & Tercan 2009)

**Sources**: [Mohamed & Müller 1990](https://doi.org/10.1017/cbo9780511600692), *Continuous and Discrete Modules*; [Wisbauer 2018](https://doi.org/10.1201/9780203755532), *Foundations of Module and Ring Theory*; [Azumaya, Mbuntum & Varadarajan 1975](https://doi.org/10.2140/pjm.1975.59.9), *On M-projective and M-injective modules*; [Mohamed & Müller 2002](https://doi.org/10.1081/agb-120013218), *Ojective modules*; [Akalan, Birkenmeier & Tercan 2009](https://doi.org/10.1080/00927870802254843), *Goldie Extending Modules*


### Factoring-Through-Free Ideals and Stable Endomorphism Rings

`PaperLib.Algebra.Module.StableEndomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/StableEndomorphism.lean) · 73 public theorems · 19 definitions · 1,259 lines

This module develops the domain-agnostic theory of morphisms factoring through free or projective modules, the two-sided factoring ideal in `Module.End R M`, the stable endomorphism ring $\underline{\mathrm{End}}_R(M)$, and the contraction-algebra quotient presentation:

1. **Free and projective factorization (`LinearMap.FactorsThroughFree`)**: building on `PaperLib.LinearMap.FactorsThroughProjective` from `PaperLib.AlgebraicTopology.PoincareDuality.ProjectiveHomotopy`, we define `LinearMap.FactorsThroughFree`, prove its unconditional equivalence with `PaperLib.LinearMap.FactorsThroughProjective`, establish finite-free factorization through `Fin n → R` under `[Module.Finite R M]` (or `[Module.Finite R N]`), bridge to `TauCeti`'s `ExactStructure.projectiveStableIdeal` on `ModuleCat.{v} R`, and package the factoring submodule `LinearMap.freeFactoringSubmodule` (over a commutative ring) and additive subgroup `LinearMap.freeFactoringAddSubgroup` (over any ring).
2. **Factoring endomorphism ideal and stable endomorphism ring (`Module.End.freeFactoringIdeal`, `Module.StableEnd`)**: we define the two-sided ideal `Module.End.freeFactoringIdeal R M` of `Module.End R M` and the quotient ring `Module.StableEnd R M` (with `Ring` and `Algebra k` structures), its universal property (`Module.stableEndMk`, `Module.stableEndLift`, `Module.stableEndMkₐ`, `Module.stableEndLiftₐ`), the projectivity vanishing criterion `Module.subsingleton_stableEnd_iff_projective`, invariance under linear equivalences (`Module.stableEndRingEquivOfLinearEquiv`, `Module.stableEndAlgEquivOfLinearEquiv`), invariance under projective direct summands (`Module.stableEndRingEquivProdProjective`, `Module.stableEndAlgEquivProdProjective`), and the exact ring isomorphism with endomorphisms in `TauCeti`'s projective stable category of `ModuleCat.{v} R` (`Module.stableEndRingEquivProjectiveStableEnd`).
3. **Contraction-algebra presentation (`Module.stableEndRingEquivQuotSpanIdempotent`, `Module.stableEndAlgEquivQuotSpanIdempotent`)**: for the projection idempotent `e = Module.End.projLeftIdempotent R M` on `R × M`, we prove unconditionally that `TwoSidedIdeal.span {e}` consists precisely of endomorphisms factoring through `Fin n → R`, deduce `TwoSidedIdeal.span {e} = Module.End.freeFactoringIdeal R (R × M)` under `[Module.Finite R M]`, and construct the contraction-algebra ring and `k`-algebra equivalences $\underline{\mathrm{End}}_R(M) \cong \mathrm{End}_R(R \times M) / \langle e \rangle$.
4. **Nontrivial and sharpness witnesses**: over `ℤ`, `ZMod 2` has zero factoring ideal and `Module.StableEnd ℤ (ZMod 2) ≃+* ZMod 2`, while `ℤ × ZMod 2` has factoring ideal strictly between `⊥` and `⊤` with `Module.StableEnd ℤ (ℤ × ZMod 2) ≃+* ZMod 2`; over any ring `R`, `Module.StableEnd R R` is subsingleton (with `freeFactoringIdeal R R = ⊤ ≠ ⊥` when `[Nontrivial R]`).

**Main declarations**

- `LinearMap.FactorsThroughFree`, `LinearMap.factorsThroughFree_iff_factorsThroughProjective`, `LinearMap.factorsThroughFree_iff_exists_fin`, `LinearMap.factorsThroughFree_iff_mem_projectiveStableIdeal`, `LinearMap.freeFactoringAddSubgroup`, `LinearMap.freeFactoringSubmodule`
- `Module.End.freeFactoringIdeal`, `Module.End.mem_freeFactoringIdeal`, `Module.End.freeFactoringIdeal_eq_top_iff`
- `Module.StableEnd`, `Module.stableEndMk`, `Module.stableEndLift`, `Module.stableEndMkₐ`, `Module.stableEndLiftₐ`, `Module.subsingleton_stableEnd_iff_projective`, `Module.stableEndRingEquivOfLinearEquiv`, `Module.stableEndAlgEquivOfLinearEquiv`, `Module.stableEndRingEquivProdProjective`, `Module.stableEndAlgEquivProdProjective`, `Module.stableEndRingEquivProjectiveStableEnd`
- `Module.End.projLeftIdempotent`, `Module.End.mem_span_projLeftIdempotent_iff`, `Module.End.span_projLeftIdempotent_eq_freeFactoringIdeal`, `Module.stableEndRingEquivQuotSpanIdempotent`, `Module.stableEndAlgEquivQuotSpanIdempotent`
- `Module.freeFactoringIdeal_int_zmod_two`, `Module.stableEndIntZModTwoRingEquiv`, `Module.bot_lt_freeFactoringIdeal_int_prod_zmod_two_lt_top`, `Module.stableEndIntProdZModTwoRingEquiv`, `Module.subsingleton_stableEnd_self`

**Literature-linked results**

- *theorem, close match* — Equivalence of free and projective factorization, ideal properties, and quotient structure of the stable endomorphism algebra. (73 declarations; Auslander & Bridger 1969; Heller 1960)

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Auslander & Bridger 1969](https://doi.org/10.1090/memo/0094), *Stable module theory*; [Heller 1960](https://doi.org/10.1090/s0002-9947-1960-0116045-4), *The Loop-Space Functor in Homological Algebra*


### Polynomial Torsion Width, Cyclic Tor Products, and Three-Tower Gysin Bounds

`PaperLib.Algebra.Module.TorsionTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/TorsionTower.lean) · 56 public theorems · 14 definitions · 1,006 lines

Flags: 1 formalization caveat

Under standard Lean axioms, this module develops infrastructure for nilpotent endomorphism torsion widths, explicit `Tor` calculations over $k[X]$, graded torsion summand span bounds, three-tower Gysin exact-sequence width inequalities, and subgroup-closure obstructions:

1. **Torsion submodules and torsion width (`Module.End`)**: `torsionSubmodule U`, `HasTorsionWidthLE U N`, and `torsionWidth U`, with monotonicity, conjugation invariance, binary and indexed product laws, vanishing on $k[X]$, and exact evaluation $n$ on $k[X]/(X^n)$.
2. **Explicit cyclic `Tor` and connected-sum maximum law (`Polynomial`)**: $\ker$ ($\mathrm{Tor}_1$) and cokernel / tensor product ($\mathrm{Tor}_0$) of multiplication by $X^n$ on $k[X]/(X^m)$ are $k[X]$-isomorphic to $k[X]/(X^{\min(n, m)})$, yielding the Künneth / `Tor` connected-sum maximum law for tower-plus-torsion $k[X]$-modules.
3. **Graded span bounds and three-tower Gysin width (`Module`)**: $\mathbb{Q}$-graded torsion span bounds, $\mathbb{Z}$-graded `iterNegTwoInt` / `iterNegFourInt` iteration and $U^2 = V$ intertwining, the core Gysin tower-truncation lemma, and $\mathrm{Pin}(2)$-width bounds $\delta - \min(\delta, \beta) \le t + 1$, $\beta - \gamma \le t + 1$, $\delta - \gamma \le 2t + 2$, $\alpha - \delta \le 2t + 2$, and $\alpha - \gamma \le 4t + 4$.
4. **Subgroup-closure obstructions (`AddSubgroup`)** and concrete `[Nontrivial]` `ZMod 2` witnesses.

**Main definitions**

- `Module.End.torsionSubmodule`, `Module.End.HasTorsionWidthLE`, `Module.End.torsionWidth`
- `Polynomial.cyclicQuotLsmulXPowKerEquiv`, `Polynomial.cyclicQuotLsmulXPowCokernelEquiv`, `Polynomial.cyclicQuotTensorProductEquiv`, `Polynomial.towerTorsionTensorProductEquiv`
- `Module.gradeCast`, `Module.iterNegTwoRat`, `Module.iterShiftInt`, `Module.iterNegTwoInt`, `Module.iterNegFourInt`

**Main results**

- `Module.End.torsionWidth_prodMap`, `Module.End.torsionWidth_piMap`
- `Polynomial.torsionWidth_lsmul_X`, `Polynomial.torsionWidth_lsmul_X_quot`, `Polynomial.torsionWidth_lsmul_X_tensorProduct_towerTorsion`, `Polynomial.torsionWidth_lsmul_X_kunnethSum_towerTorsion`
- `Module.rat_graded_torsion_span_bound`, `Module.map_iterNegTwoInt_two_mul`, `Module.gysin_tower_truncation_mod`, `Module.gysin_tower_truncation`, `Module.gysin_three_tower_lower_bound`, `Module.gysin_three_tower_width`
- `AddSubgroup.torsionWidth_mem_closure_le`, `AddSubgroup.width_mem_closure_le`, `AddSubgroup.not_mem_closure_of_width_eq_two_mul`

**Literature-linked results**

- *theorem, close match* — Torsion-width inequalities across exact towers and explicit Tor calculations for cyclic polynomial quotients. (56 declarations; Weibel 1994; Eisenbud 1995)

**Sources**: [Cartan & Eilenberg 1956](https://zbmath.org/?q=an%3A0075.24305), *Homological Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*


### Torsionless Modules, Stable Modules, Martsinkovsky's Theorem, and the Baer–Specker Theorem

`PaperLib.Algebra.Module.Torsionless` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/Torsionless.lean) · 36 public theorems · 3 definitions · 692 lines

This module develops torsionless modules, projective-free (stable) modules, Martsinkovsky's dual-vanishing characterization over hereditary and semihereditary rings, and the Baer–Specker theorem over `ℤ`, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Torsionless modules (`Module.IsTorsionless`)**: a left `R`-module `M` is *torsionless* if every nonzero element `m : M` is separated from `0` by some functional `φ : Module.Dual R M`. We establish equivalence with injectivity of `TauCeti.opDualEval R M` and with embeddability into a direct product `ι → R`, closure under submodules, arbitrary products, binary products, `R` itself, and projective modules, as well as dual nontriviality for nontrivial torsionless modules.
2. **Projective-free / stable modules (`Module.IsStable`)**: a left `R`-module `M` is *stable* (projective-free) if every projective direct summand `P` of `M` is `⊥`. We establish product and retract characterizations across arbitrary universes, `LinearEquiv` invariance, closure under direct summands and arbitrary surjective quotients, and stability whenever `Module.Dual R M` is subsingleton.
3. **Martsinkovsky's dual-vanishing equivalence**: over a left hereditary ring `R` (`Ring.IsHereditary R`), or for a finitely generated module over a left semihereditary ring `R` (`Ring.IsSemihereditary R`), `Subsingleton (Module.Dual R M) ↔ Module.IsStable R M`. Consequently, no nontrivial torsionless module in these settings is stable.
4. **The Baer–Specker theorem and separation witnesses**: `ℕ → ℤ` is not projective (and hence not free) over `ℤ`, even though it is torsionless (and therefore not stable over the hereditary ring `ℤ`), whereas `ZMod 2` over `ℤ` is stable and not torsionless.

**Main definitions**

- `Module.IsTorsionless`: a left `R`-module `M` in which every nonzero element is separated from `0` by some `R`-linear functional `φ : Module.Dual R M`.
- `Module.IsStable`: a left `R`-module `M` with no nonzero projective direct summand.

**Main results**

- `Module.isTorsionless_iff_injective_opDualEval`, `Module.isTorsionless_iff_exists_injective_pi`, `Module.isTorsionless_tfae`: evaluation and product-embedding characterizations of torsionless modules.
- `Module.IsTorsionless.of_injective`, `LinearEquiv.isTorsionless_iff`, `Submodule.isTorsionless`, `Module.isTorsionless_pi_iff`, `Module.isTorsionless_prod_iff`, `Module.isTorsionless_self`, `Module.Projective.isTorsionless`, `Module.IsTorsionless.not_subsingleton_dual`: closure properties and dual nontriviality for torsionless modules.
- `Module.IsStable.subsingleton_of_retract`, `Module.IsStable.subsingleton_of_equiv_prod`, `Module.isStable_iff_forall_equiv_prod`, `Module.isStable_iff_forall_retract`, `LinearEquiv.isStable_iff`, `Module.IsStable.not_projective`, `Module.IsStable.of_surjective`, `Module.IsStable.of_isCompl`, `Module.IsStable.quotient`, `Module.IsStable.of_dual_subsingleton`: retract, equivalence, quotient, and dual-vanishing criteria for stability.
- `Ring.IsHereditary.dual_subsingleton_iff_isStable`, `Ring.IsSemihereditary.dual_subsingleton_iff_isStable_of_finite`, `Module.IsTorsionless.not_isStable_of_isHereditary`, `Module.IsTorsionless.not_isStable_of_isSemihereditary_of_finite`: Martsinkovsky's dual-vanishing theorem and separation between torsionless and stable modules.
- `Int.not_projective_nat_pi`, `Int.not_free_nat_pi`, `Int.isTorsionless_nat_pi`, `Int.not_isStable_nat_pi`, `Int.subsingleton_dual_zmod`, `Int.isStable_zmod_two`, `Int.not_isTorsionless_zmod_two`: the Baer–Specker theorem over `ℤ` and concrete separation witnesses.

**Literature-linked results**

- *theorem, close match* — Dual-separation and product-embedding characterizations of torsionless modules, hereditary dual-vanishing criteria, and Baer–Specker consequences. (36 declarations; Bass 1960; Chase 1960; Garfinkel 1976)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Bass 1960](https://doi.org/10.1090/s0002-9947-1960-0157984-8), *Finitistic Dimension and a Homological Generalization of Semi-Primary Rings*; [Chase 1960](https://doi.org/10.1090/s0002-9947-1960-0120260-3), *Direct Products of Modules*; [Garfinkel 1976](https://doi.org/10.1090/s0002-9947-1976-0404334-7), *Universally Torsionless and Trace Modules*


### Unit-Scaled Section Splittings, Idempotent Decompositions, and Modular Coprime Splittings

`PaperLib.Algebra.Module.UnitSectionSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Module/UnitSectionSplitting.lean) · 79 public theorems · 15 definitions · 1,233 lines

This module develops general section and retraction splittings for pairs of linear maps whose composite is scalar multiplication by a unit, the associated idempotent projections and direct-sum decompositions, specializations to modular quotients `ZMod m` and prime-power quotients `ZMod (l ^ nu)`, a Maschke-style finite-group invariant averaging splitting, and sharp obstructions demonstrating that invertibility of the scaling factor cannot be omitted.

**Main definitions**

- `PaperLib.Algebra.Module.unitScaledSection`, `PaperLib.Algebra.Module.unitScaledRetract`: unit-rescaled section `(u⁻¹ : Rˣ) • f` and retraction `(u⁻¹ : Rˣ) • g` over a commutative semiring `R`.
- `PaperLib.Algebra.Module.centralUnitScaledSection`, `PaperLib.Algebra.Module.centralUnitScaledRetract`: central-unit variants over an arbitrary semiring `R` with `u : (Submonoid.center R)ˣ`.
- `PaperLib.Algebra.Module.unitSplitProj`, `PaperLib.Algebra.Module.unitSplitEquiv`: idempotent projector `(unitScaledSection f u).comp g` on `N` and direct-sum isomorphism `N ≃ₗ[R] M × LinearMap.ker g` when `g.comp f = (u : R) • LinearMap.id`.
- `PaperLib.Algebra.Module.coprimeUnitSection`, `PaperLib.Algebra.Module.coprimeUnitRetract`, `PaperLib.Algebra.Module.coprimeUnitSplitEquiv`, `PaperLib.Algebra.Module.primePowUnitSection`: modular unit sections, retractions, and splittings over `ZMod m` for `Nat.Coprime d m` and over `ZMod (l ^ nu)` for `[Fact (Nat.Prime l)]` and `¬ l ∣ d`.
- `PaperLib.Algebra.Module.fixedPointSubmodule`, `PaperLib.Algebra.Module.invariantSum`, `PaperLib.Algebra.Module.unitScaledInvariantRetract`, `PaperLib.Algebra.Module.invariantSplitProj`, `PaperLib.Algebra.Module.invariantSplittingEquiv`: fixed-point submodule, group-averaging sum map, unit-scaled invariant retraction, and direct-sum equivalence when `(Fintype.card G : R)` is a unit.

**Main results**

- `PaperLib.Algebra.Module.comp_unitScaledSection_eq_id`, `PaperLib.Algebra.Module.unitScaledRetract_comp_eq_id`, `PaperLib.Algebra.Module.injective_of_comp_eq_unit_smul`, `PaperLib.Algebra.Module.surjective_of_comp_eq_unit_smul`, `PaperLib.Algebra.Module.range_unitScaledSection`, `PaperLib.Algebra.Module.ker_unitScaledRetract`: unit-scaled section and retraction splitting identities, plus central-unit analogues over noncommutative semirings.
- `PaperLib.Algebra.Module.isIdempotentElem_unitSplitProj`, `PaperLib.Algebra.Module.range_unitSplitProj`, `PaperLib.Algebra.Module.ker_unitSplitProj`, `PaperLib.Algebra.Module.isCompl_range_ker_of_comp_eq_unit_smul`, `PaperLib.Algebra.Module.projective_of_comp_eq_unit_smul`: idempotent range/kernel identifications, complementary splitting, and projectivity inheritance.
- `PaperLib.Algebra.Module.comp_coprimeUnitSection_eq_id`, `PaperLib.Algebra.Module.not_dvd_prime_pow_coprime`, `PaperLib.Algebra.Module.primePow_comp_section_eq_id`, `PaperLib.Algebra.Module.primePow_isCompl_range_ker`: coprime and prime-power modular splittings.
- `PaperLib.Algebra.Module.invariantSum_comp_subtype`, `PaperLib.Algebra.Module.unitScaledInvariantRetract_comp_subtype`, `PaperLib.Algebra.Module.invariantSplitting`: Maschke-style finite-group invariant splitting.
- `PaperLib.Algebra.Module.exists_comp_eq_smul_not_surjective_of_not_isUnit`, `PaperLib.Algebra.Module.not_surjective_comp_of_not_coprime`, `PaperLib.Algebra.Module.not_surjective_comp_of_dvd_modulus`, `PaperLib.Algebra.Module.not_surjective_comp_primePow_of_dvd`: sharpness obstructions for non-units and non-coprime modular factors.

**Literature-linked results**

- *theorem, close match* — Proves the splitting identities, idempotent range/kernel characterizations, direct-sum complementarity, projectivity inheritance, ZMod coprime and prime-power splittings, Maschke invariant splitting, and non-unit sharpness obstructions in `PaperLib.Algebra.Module.UnitSectionSplitting`. (79 declarations; Lang 2002; Weibel 1994; Lam 1999)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


