# Almost

Area `PaperLib.RingTheory.Almost` of DeepMind's PaperLib: 11 modules, 380 public theorems, 49 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Algebra/BaseChange` | 19 | Categorical Scalar Restriction and Base Change for Almost Modules and Algebras |
| `Algebra/Elements` | 14 | Almost Elements of Almost Algebras |
| `Algebra/SetupHom` | 22 | Morphisms of Basic Setups and Strictness Criterion |
| `DerivedAcyclicity` | 45 | Almost Quasi-Isomorphisms, Torsion Induction, and Filtered Colimits |
| `Etale` | 69 | Permanence, Classicalization, and Separation Witnesses for Almost Étale Algebras |
| `FaithfullyFlat` | 27 | Almost Faithfully Flat Descent and Separation Witnesses |
| `Flat` | 69 | Almost Flatness, Tor Vanishing, and Permanence |
| `Projective/Basic` | 23 | General Almost Projective Modules and Closure Properties |
| `Projective/Dualizable` | 21 | Categorical Trace, Internal Hom Exactness, and Monoidal Dualizability in `Almost.Module` |
| `Projective/Finite` | 12 | Gabber–Ramero Bridge, Almost Finite Projective Permanence, and Linear Contraction |
| `Unramified` | 59 | Almost Unramified, Almost Étale, and Almost Finite Étale Algebras |

### Categorical Scalar Restriction and Base Change for Almost Modules and Algebras

`PaperLib.RingTheory.Almost.Algebra.BaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Almost/Algebra/BaseChange.lean) · 19 public theorems · 16 definitions · 534 lines

Let `Φ : S.Hom S'` be a morphism of basic setups from `(V, m)` to `(V', m')`. We descend scalar restriction along `Φ` to an exact additive functor `Module.restrictScalars Φ : Module S' ⥤ Module S` (which is `V`-linear over a `V`-algebra base change), construct its left adjoint shriek scalar extension `Module.extendScalars Φ : Module S ⥤ Module S'` (`M ↦ (V' ⊗[V] M_!)^a`) preserving all colimits and binary tensor products, and equip `Module.restrictScalars Φ` with a lax braided structure.

**Main declarations**

- `TauCeti.Almost.Module.restrictScalars`, `TauCeti.Almost.Module.toAlmostCompRestrictScalarsIso`, `TauCeti.Almost.Module.restrictScalars_map_smul`, `TauCeti.Almost.Module.restrictScalars_linear_of_algebra`: categorical scalar restriction, exactness, additivity, and `V`-linearity over a `V`-algebra.
- `TauCeti.Almost.Module.extendScalars`, `TauCeti.Almost.Module.extendRestrictScalarsAdj`, `TauCeti.Almost.Module.extendScalarsTensorIso`, `TauCeti.Almost.Module.restrictScalarsLaxBraided`: shriek scalar extension, adjunction `Φ^* ⊣ Φ_*`, preservation of binary tensor products, and lax braided structure on scalar restriction.
- `TauCeti.Almost.Module.toAlmostCompExtendScalarsIso`, `TauCeti.Almost.Module.extendScalarsUnitIso`, `TauCeti.Almost.Module.extendScalarsMonoidal`, `TauCeti.Almost.Module.extendScalarsBraided`: strict compatibility with almostification and braided strong monoidal upgrade of `Module.extendScalars Φ`.
- `TauCeti.Almost.Algebra.restrictScalars`, `TauCeti.Almost.Algebra.extendScalars`, `TauCeti.Almost.Algebra.extendRestrictScalarsAdj`, `TauCeti.Almost.Algebra.baseChange`, `TauCeti.Almost.Algebra.baseChangeRestrictScalarsAdj`: scalar restriction and strict base-change adjunction on almost algebras.

**Sources**: [Gabber & Ramero 2003](https://doi.org/10.1007/b10047), *Almost Ring Theory*; [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*; [Faltings 2002](https://openalex.org/W2488698957), *Almost étale extensions*


### Almost Elements of Almost Algebras

`PaperLib.RingTheory.Almost.Algebra.Elements` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Almost/Algebra/Elements.lean) · 14 public theorems · 1 definitions · 429 lines

Let `S = (V, m)` be a basic setup for almost mathematics in the sense of Gabber and Ramero. Because almostification `Module.toAlmost S : ModuleCat V ⥤ Module S` is braided strong monoidal and `Module.adjElements S : Module.toAlmost S ⊣ Module.elements S` is a monoidal adjunction, the right adjoint `Module.elements S` carries a canonical lax braided structure. Passing to commutative monoid objects and composing with the equivalence `CommMon (ModuleCat V) ≌ CommAlgCat V` lifts `Module.elements S` to the functor of almost elements `Algebra.elements S : Algebra S ⥤ CommAlgCat V` on almost `V`-algebras.

**Main declarations**

- `TauCeti.Almost.Module.adjElements_isMonoidal`, `TauCeti.Almost.Module.elementsLaxBraided_toLaxMonoidal`, `TauCeti.Almost.Module.instIsMonoidalAdjElementsLaxBraided`: monoidality of `Module.adjElements S` and compatibility of `Module.elementsLaxBraided S` with `Module.elementsLaxMonoidal S`.
- `TauCeti.Almost.Algebra.elements_def`, `TauCeti.Almost.Algebra.elements_obj_one`, `TauCeti.Almost.Algebra.elements_obj_mul`, `TauCeti.Almost.Algebra.elements_obj_algebraMap`: definitional presentation of `Algebra.elements S` and explicit ring/algebra formulas on `A_*`.
- `TauCeti.Almost.Algebra.adjElements`, `TauCeti.Almost.Algebra.isIso_mapCommMon_adjElements_counit_app`, `TauCeti.Almost.Algebra.isIso_adjElements_counit_app`, `TauCeti.Almost.Algebra.isIso_adjElements_counit`, `TauCeti.Almost.Algebra.instFullElements`, `TauCeti.Almost.Algebra.instFaithfulElements`, `TauCeti.Almost.Algebra.instReflectiveElements`, `TauCeti.Almost.Algebra.adjElements_unit_app_toLinearMap`, `TauCeti.Almost.Algebra.isAlmostIso_adjElements_unit_app`, `TauCeti.Almost.Algebra.eq_zero_of_ideal_smul`, `TauCeti.Almost.Algebra.subsingleton_elements_obj_iff`: algebra adjunction `(-)^a ⊣ (-)_*`, counit isomorphisms, scoped fullness/faithfulness/reflectivity instances, unit almost isomorphism, and `m`-torsion-freeness of `A_*`.
- `TauCeti.Almost.Algebra.subsingleton_elements_zero`, `TauCeti.Almost.Algebra.not_injective_adjElements_unit_zero_int`, `TauCeti.Almost.Algebra.bijective_adjElements_unit_classical`, `TauCeti.Almost.Algebra.subsingleton_elements_toAlmost_residueField`, `TauCeti.Almost.Algebra.nontrivial_elements_toAlmost_self`: zero-setup, classical, and valuation-ring separation witnesses.

**Sources**: [Gabber & Ramero 2003](https://doi.org/10.1007/b10047), *Almost Ring Theory*; [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*


### Morphisms of Basic Setups and Strictness Criterion

`PaperLib.RingTheory.Almost.Algebra.SetupHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Almost/Algebra/SetupHom.lean) · 22 public theorems · 7 definitions · 373 lines

Let `S = (V, m)` and `S' = (V', m')` be basic setups for almost mathematics. A morphism of basic setups `BasicSetup.Hom S S'` consists of a ring homomorphism `φ : V →+* V'` such that the extended ideal `m V'` is contained in `m'`. It is *strict* (`BasicSetup.Hom.IsStrict`) if `m V' = m'`.

**Main declarations**

- `TauCeti.Almost.BasicSetup.Hom`, `TauCeti.Almost.BasicSetup.Hom.id`, `TauCeti.Almost.BasicSetup.Hom.comp`, `TauCeti.Almost.BasicSetup.Hom.IsStrict`: bundled morphisms of basic setups, identity, composition, and strictness.
- `TauCeti.Almost.BasicSetup.ofAlgebra`, `TauCeti.Almost.BasicSetup.Hom.baseChangeLiftEquiv`, `TauCeti.Almost.BasicSetup.fromZero`, `TauCeti.Almost.BasicSetup.not_isStrict_fromZero_classical`, `TauCeti.Almost.BasicSetup.not_isStrict_fromZero_classical_int`: universal base-change morphism and non-strict witnesses.
- `TauCeti.Almost.BasicSetup.isAlmostZero_restrictScalars`, `TauCeti.Almost.BasicSetup.isAlmostIso_restrictScalars`, `TauCeti.Almost.BasicSetup.forall_isAlmostZero_extendScalars_iff_isStrict`, `TauCeti.Almost.BasicSetup.isAlmostIso_extendScalars_of_isStrict`: module-level scalar restriction and strictness criterion for scalar extension.

**Sources**: [Gabber & Ramero 2003](https://doi.org/10.1007/b10047), *Almost Ring Theory*; [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*


### Almost Quasi-Isomorphisms, Torsion Induction, and Filtered Colimits

`PaperLib.RingTheory.Almost.DerivedAcyclicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Almost/DerivedAcyclicity.lean) · 45 public theorems · 6 definitions · 1,023 lines

Relative to a basic setup `S = (V, m)` (`TauCeti.Almost.BasicSetup V`), this module develops the homological and derived acyclicity toolkit of almost commutative algebra:

1. **Almost exactness, almost five lemma, and short-exact 2-out-of-3**: A short complex `T` of `V`-modules is *almost exact* (`IsAlmostExact`) if its homology is almost zero, equivalently if `S.tilde ⊗[V] -` sends `T` to an exact sequence of `V`-modules (and, in universe `u`, equivalently if `Almost.Module.toAlmost S` sends `T` to an exact short complex). Pulling back the five lemma and short-exact 2-out-of-3 along the exact functor `S.tilde ⊗[V] -` yields the almost five lemma (`isAlmostIso_fiveLemma`, `isAlmostIso_fiveLemma_linearMap`) and short-exact 2-out-of-3 for almost isomorphisms (`isAlmostIso_shortExact_left`, `isAlmostIso_shortExact_middle`, `isAlmostIso_shortExact_right`).
2. **Almost quasi-isomorphisms of cochain complexes**: A morphism `f : K ⟶ L` in `CochainComplex (ModuleCat V) ℤ` is an *almost quasi-isomorphism* (`IsAlmostQuasiIso`) if `HomologicalComplex.homologyMap f n` is an almost isomorphism in every degree `n : ℤ`. Equivalently, `S.tilde ⊗[V] f` is a quasi-isomorphism, or the mapping cone `CochainComplex.mappingCone f` has almost zero cohomology in every degree (`isAlmostQuasiIso_iff_isAlmostZero_mappingCone`). This gives 2-out-of-3 for composition, classical and zero specializations, and 2-out-of-3 for morphisms of short exact sequences of cochain complexes (`isAlmostQuasiIso_of_shortExact_left`, `_middle`, `_right`).
3. **Filtered colimits and torsion-tower induction**: Almost zero modules are preserved under all colimits (`isAlmostZero_colimit`), and almost isomorphisms and almost quasi-isomorphisms are preserved under filtered colimits (`isAlmostIso_colimitMap`, `isAlmostQuasiIso_colimitMap`). Combining short-exact 2-out-of-3 with filtered colimits yields graded torsion-tower induction on modules (`isAlmostIso_graded_tower_induction`), cochain-complex tower induction (`isAlmostQuasiIso_complex_tower_induction`), and the abstract rational-plus-torsion-tower almost-quasi-isomorphism criterion (`isAlmostQuasiIso_of_rational_and_torsionTower`).
4. **Concrete nontrivial separation witnesses**: Positive and negative witnesses over `BasicSetup.classical ℤ`, together with non-classical witnesses over compatible-root setups `ofCompatibleRoots hp hϖ` (and unconditionally over `AddMonoidAlgebra ℤ ℚ≥0`) showing that `single 0 (S.ideal.subtype)` is an almost quasi-isomorphism without being a quasi-isomorphism, while `single 0 (0 : 0 ⟶ V)` is not an almost quasi-isomorphism.

**Main declarations**

- `TauCeti.Almost.BasicSetup.IsAlmostExact`, `TauCeti.Almost.BasicSetup.isAlmostExact_iff_lTensor_exact`, `TauCeti.Almost.BasicSetup.isAlmostExact_iff_toAlmost_exact`, `TauCeti.Almost.BasicSetup.isAlmostExact_classical_iff`, `TauCeti.Almost.BasicSetup.isAlmostIso_fiveLemma`, `TauCeti.Almost.BasicSetup.isAlmostIso_fiveLemma_linearMap`, `TauCeti.Almost.BasicSetup.isAlmostIso_shortExact_left`, `TauCeti.Almost.BasicSetup.isAlmostIso_shortExact_middle`, `TauCeti.Almost.BasicSetup.isAlmostIso_shortExact_right`
- `TauCeti.Almost.BasicSetup.IsAlmostQuasiIso`, `TauCeti.Almost.BasicSetup.isAlmostQuasiIso_id`, `TauCeti.Almost.BasicSetup.isAlmostQuasiIso_of_isIso`, `TauCeti.Almost.BasicSetup.isAlmostQuasiIso_of_quasiIso`, `TauCeti.Almost.BasicSetup.IsAlmostQuasiIso.comp`, `TauCeti.Almost.BasicSetup.isAlmostQuasiIso_comp_left_iff`, `TauCeti.Almost.BasicSetup.isAlmostQuasiIso_comp_right_iff`, `TauCeti.Almost.BasicSetup.isAlmostQuasiIso_classical_iff`, `TauCeti.Almost.BasicSetup.isAlmostQuasiIso_iff_isAlmostZero_mappingCone`, `TauCeti.Almost.BasicSetup.isAlmostQuasiIso_of_shortExact_left`, `TauCeti.Almost.BasicSetup.isAlmostQuasiIso_of_shortExact_middle`, `TauCeti.Almost.BasicSetup.isAlmostQuasiIso_of_shortExact_right`
- `TauCeti.Almost.BasicSetup.isAlmostZero_colimit`, `TauCeti.Almost.BasicSetup.isAlmostIso_colimitMap`, `TauCeti.Almost.BasicSetup.isAlmostQuasiIso_colimitMap`, `TauCeti.Almost.BasicSetup.isAlmostIso_graded_tower_induction`, `TauCeti.Almost.BasicSetup.isAlmostQuasiIso_complex_tower_induction`, `TauCeti.Almost.BasicSetup.isAlmostQuasiIso_of_rational_and_torsionTower`
- `TauCeti.Almost.BasicSetup.isAlmostExact_classical_int_witness`, `TauCeti.Almost.BasicSetup.isAlmostQuasiIso_classical_int_witness`, `TauCeti.Almost.BasicSetup.isAlmostQuasiIso_single_subtype_and_not_quasiIso`, `TauCeti.Almost.BasicSetup.not_isAlmostQuasiIso_single_zero_to_self`, `TauCeti.Almost.BasicSetup.exists_compatible_roots_derivedAcyclicity_witness`

**Sources**: [Gabber & Ramero 2003](https://doi.org/10.1007/b10047), *Almost Ring Theory*; [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*; [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*; [Faltings 2002](https://openalex.org/W2488698957), *Almost étale extensions*


### Permanence, Classicalization, and Separation Witnesses for Almost Étale Algebras

`PaperLib.RingTheory.Almost.Etale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Almost/Etale.lean) · 69 public theorems · 4 definitions · 1,063 lines

Building on `PaperLib.RingTheory.Almost.Unramified`, this module develops permanence, almost-isomorphism invariance, localization classicalization, and separation witnesses for almost unramified, almost étale, and almost finite étale algebras over `S = (V, m)` under standard Lean axioms:

1. **Classical bridges & permanence (`\label{thm:rt-almost-etale-classical-bridge}`, `\label{thm:rt-almost-etale-permanence}`)**: reflexivity, classical separable and étale bridges, base change `R' ⊗[R] B`, binary products `B₁ × B₂`, towers `R → B → C`, and tensor products `B₁ ⊗[R] B₂`.
2. **Almost-isomorphism invariance (`\label{thm:rt-almost-etale-almost-iso}`)**: invariance along any `f : B →ₐ[R] B'` whose `V`-linear (or `S.baseChange R`-linear) map is an almost isomorphism, and along `R`-algebra equivalences `B ≃ₐ[R] B'`.
3. **Classicalization away from `ε ∈ S.ideal` (`\label{thm:rt-almost-etale-localization-away}`)**: inverting `ε ∈ S.ideal` yields separable `R_ε`-algebras and finite projective étale `R_ε`-algebras.
4. **Fibered diagonal vs. dual numbers (`\label{def:rt-almost-etale-fibered-diagonal}`, `\label{thm:rt-almost-etale-fibered-diagonal}`, `\label{def:rt-almost-etale-euler-derivation}`, `\label{thm:rt-almost-etale-separation-witnesses}`)**: `Almost.BasicSetup.fiberedDiagonal S` (`Δ_m(V) ⊆ V × V`) is almost finite étale over `V`, yet étale, separable, or module-finite over `V` iff `S.ideal.FG` (`Almost.BasicSetup.tfae_fiberedDiagonal`); conversely `DualNumber V` is finite free of rank `2` yet almost unramified iff `S.ideal = ⊥`.

**Main declarations**

- `Almost.BasicSetup.IsAlmostFiniteEtale.self`, `Almost.BasicSetup.isAlmostUnramified_of_isSeparableAlgebra`, `Almost.BasicSetup.isAlmostEtale_of_etale`, `Almost.BasicSetup.isAlmostFiniteEtale_of_finite_of_etale`, `Almost.BasicSetup.IsAlmostFiniteEtale.baseChange`, `Almost.BasicSetup.IsAlmostFiniteEtale.tensorProduct`, `Almost.BasicSetup.IsAlmostFiniteEtale.prod`, `Almost.BasicSetup.IsAlmostFiniteEtale.trans`
- `Almost.BasicSetup.IsAlmostIso.isAlmostUnramified_iff`, `Almost.BasicSetup.IsAlmostIso.isAlmostEtale_iff`, `Almost.BasicSetup.IsAlmostIso.isAlmostFiniteEtale_iff`, `AlgEquiv.isAlmostUnramified_iff`, `AlgEquiv.isAlmostEtale_iff`, `AlgEquiv.isAlmostFiniteEtale_iff`, `Almost.BasicSetup.IsAlmostUnramified.isSeparableAlgebra_of_isLocalization_away`, `Almost.BasicSetup.IsAlmostFiniteEtale.finite_and_projective_and_etale_of_isLocalization_away`
- `Almost.BasicSetup.fiberedDiagonal`, `Almost.BasicSetup.isAlmostFiniteEtale_fiberedDiagonal`, `Almost.BasicSetup.tfae_fiberedDiagonal`, `Almost.BasicSetup.exists_fiberedDiagonal_almostFiniteEtale_not_etale_not_finite`, `Almost.BasicSetup.dualNumberEulerDerivation`, `Almost.BasicSetup.isAlmostUnramified_dualNumber_iff`, `Almost.BasicSetup.dualNumber_int_free_finite_and_not_isAlmostUnramified`

**Sources**: [Gabber & Ramero 2003](https://doi.org/10.1007/b10047), *Almost Ring Theory*; [Faltings 2002](https://openalex.org/W2488698957), *Almost étale extensions*; [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*


### Almost Faithfully Flat Descent and Separation Witnesses

`PaperLib.RingTheory.Almost.FaithfullyFlat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Almost/FaithfullyFlat.lean) · 27 public theorems · 1 definitions · 699 lines

Building on `PaperLib.RingTheory.Almost.Flat`, this module establishes almost faithfully flat descent along a commutative `V`-algebra `W` over a basic setup `S = (V, m)` together with nontrivial separation witnesses:

1. **Algebra reflection**: for an almost faithfully flat `V`-algebra `W`, reflection of `IsAlmostZero` on `W ⊗[V] N`, reflection of complex homology (`g ∘ₗ f = 0`), kernels, and cokernels of `baseChange W`, and reflection of `IsAlmostIso` along `u.baseChange W`.
2. **Descent of almost flatness and faithfulness**: `W ⊗[V] N` is almost flat, almost faithful, or almost faithfully flat over `S.baseChange W` if and only if `N` has the corresponding property over `S`.
3. **Base change and descent of almost finiteness**: scalar base change of `AlmostFG` and `AlmostFP` along arbitrary commutative `V`-algebras `W`, and faithfully flat descent of `AlmostFG` and `AlmostFP` when `W` is almost faithfully flat over `S`.
4. **Nontrivial separation witnesses**: over `classical ℤ = (ℤ, ℤ)`, `ℚ` is almost flat without being almost faithful while `ℤ × ZMod 2` is almost faithful without being almost flat; over any compatible root setup `ofCompatibleRoots hp hϖ` with `ϖ 0` a non-unit non-zerodivisor (realized unconditionally over `AddMonoidAlgebra ℤ ℚ≥0`), `V ⧸ m` is nontrivial and almost flat without being flat over `V`, whereas `V ⧸ Ideal.span {ϖ 0}` is not almost flat.

**Main declarations**

- `TauCeti.Almost.BasicSetup.IsAlmostFaithfullyFlat.isAlmostZero_homology_lTensor_iff`, `TauCeti.Almost.BasicSetup.IsAlmostFaithfullyFlat.isAlmostZero_ker_lTensor_iff`, `TauCeti.Almost.BasicSetup.IsAlmostFaithfullyFlat.isAlmostIso_lTensor_iff`
- `TauCeti.Almost.BasicSetup.IsAlmostFaithfullyFlat.isAlmostZero_baseChange_tensorProduct_iff`, `TauCeti.Almost.BasicSetup.IsAlmostFaithfullyFlat.isAlmostZero_homology_baseChange_iff`, `TauCeti.Almost.BasicSetup.IsAlmostFaithfullyFlat.isAlmostZero_ker_baseChange_iff`, `TauCeti.Almost.BasicSetup.IsAlmostFaithfullyFlat.isAlmostZero_quotient_range_baseChange_iff`, `TauCeti.Almost.BasicSetup.IsAlmostFaithfullyFlat.isAlmostIso_baseChange_iff`
- `TauCeti.Almost.BasicSetup.IsAlmostFaithfullyFlat.isAlmostFlat_baseChange_iff`, `TauCeti.Almost.BasicSetup.IsAlmostFaithfullyFlat.isAlmostFaithful_baseChange_iff`, `TauCeti.Almost.BasicSetup.IsAlmostFaithfullyFlat.isAlmostFaithfullyFlat_baseChange_iff`
- `TauCeti.Almost.BasicSetup.AlmostFG.baseChange`, `TauCeti.Almost.BasicSetup.AlmostFP.baseChange`, `TauCeti.Almost.BasicSetup.IsAlmostFaithfullyFlat.almostFG_baseChange_iff`, `TauCeti.Almost.BasicSetup.IsAlmostFaithfullyFlat.almostFP_baseChange_iff`
- `TauCeti.Almost.BasicSetup.isAlmostFlat_classical_int_rat_and_not_isAlmostFaithful`, `TauCeti.Almost.BasicSetup.isAlmostFaithful_classical_int_prod_zmod_two_and_not_isAlmostFlat`, `TauCeti.Almost.BasicSetup.not_isAlmostFaithfullyFlat_classical_int_rat`, `TauCeti.Almost.BasicSetup.not_isAlmostFaithfullyFlat_classical_int_prod_zmod_two`, `TauCeti.Almost.BasicSetup.not_isAlmostFaithfullyFlat_classical_int_zmod_two`, `TauCeti.Almost.BasicSetup.isSMulRegular_root_of_zero`, `TauCeti.Almost.BasicSetup.ofCompatibleRoots_separation_witnesses`, `TauCeti.Almost.BasicSetup.exists_compatible_roots_separation_witness`

**Sources**: [Gabber & Ramero 2003](https://doi.org/10.1007/b10047), *Almost Ring Theory*; [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Almost Flatness, Tor Vanishing, and Permanence

`PaperLib.RingTheory.Almost.Flat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Almost/Flat.lean) · 69 public theorems · 5 definitions · 1,138 lines

Relative to a basic setup `S = (V, m)` (`TauCeti.Almost.BasicSetup V`), this module develops the exactness, homological, and permanence theory of almost flat, almost faithful, and almost faithfully flat modules:

1. **Setup compatibility**: iterated base change `baseChange_baseChange`, zero-setup preservation `baseChange_zero`, and base-change invariance of `IsAlmostZero` and `IsAlmostIso` along any commutative `V`-algebra `W`.
2. **Core predicates and universe-polymorphic elimination**: `IsAlmostFlat`, `IsAlmostFaithful`, `IsAlmostFaithfullyFlat`, firmification (`S.IsAlmostFlat M ↔ Module.Flat V (S.tilde ⊗[V] M)`), and elimination across arbitrary module universes.
3. **Characterizations**: equivalences via firmification, monomorphism and finite-limit preservation of `M^a ⊗ -` on `TauCeti.Almost.Module S`, exactness up to almost zero homology, almost vanishing of `Tor` and `Tor'`, and ideal and finitely generated ideal criteria (`tfae_isAlmostFlat`), plus classical and zero setup specializations.
4. **Permanence and projectivity bridge**: flat and almost finite projective modules are almost flat; invariance under almost isomorphisms; closure under binary products, direct sums, linear retracts, tensor products, extensions, `Module.DirectLimit`, base change, and scalar towers.

**Main declarations**

- `TauCeti.Almost.BasicSetup.baseChange_baseChange`, `TauCeti.Almost.BasicSetup.baseChange_zero`, `LinearMap.restrictScalars_baseChange`, `TauCeti.Almost.BasicSetup.isAlmostZero_baseChange_iff`, `TauCeti.Almost.BasicSetup.isAlmostIso_baseChange_iff`
- `TauCeti.Almost.BasicSetup.IsAlmostFlat`, `TauCeti.Almost.BasicSetup.IsAlmostFaithful`, `TauCeti.Almost.BasicSetup.IsAlmostFaithfullyFlat`
- `TauCeti.Almost.BasicSetup.isAlmostFlat_iff_flat_tilde_tensor`, `TauCeti.Almost.BasicSetup.isAlmostFlat_iff_forall_ideal`, `TauCeti.Almost.BasicSetup.isAlmostFlat_iff_forall_fg_ideal`, `TauCeti.Almost.BasicSetup.isAlmostFlat_iff_exact`, `TauCeti.Almost.BasicSetup.isAlmostFlat_iff_preservesMonomorphisms_tensorLeft`, `TauCeti.Almost.BasicSetup.isAlmostFlat_iff_preservesFiniteLimits_tensorLeft`, `TauCeti.Almost.BasicSetup.isAlmostFlat_iff_isAlmostZero_Tor_succ`, `TauCeti.Almost.BasicSetup.isAlmostFlat_iff_isAlmostZero_Tor_one`, `TauCeti.Almost.BasicSetup.tfae_isAlmostFlat`
- `TauCeti.Almost.BasicSetup.isAlmostFlat_of_flat`, `TauCeti.Almost.BasicSetup.IsAlmostFiniteProjective.isAlmostFlat`, `TauCeti.Almost.BasicSetup.IsAlmostIso.isAlmostFlat_iff`, `TauCeti.Almost.BasicSetup.IsAlmostFlat.prod`, `TauCeti.Almost.BasicSetup.isAlmostFlat_directSum_iff`, `TauCeti.Almost.BasicSetup.IsAlmostFlat.of_retract`, `TauCeti.Almost.BasicSetup.IsAlmostFlat.tensorProduct`, `TauCeti.Almost.BasicSetup.IsAlmostFlat.extension`, `TauCeti.Almost.BasicSetup.IsAlmostFlat.directLimit`, `TauCeti.Almost.BasicSetup.IsAlmostFlat.baseChange`, `TauCeti.Almost.BasicSetup.IsAlmostFlat.trans`

**Sources**: [Gabber & Ramero 2003](https://doi.org/10.1007/b10047), *Almost Ring Theory*; [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*; [Faltings 2002](https://openalex.org/W2488698957), *Almost étale extensions*


### General Almost Projective Modules and Closure Properties

`PaperLib.RingTheory.Almost.Projective.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Almost/Projective/Basic.lean) · 23 public theorems · 1 definitions · 412 lines

This module defines general (not necessarily finitely generated) almost projective modules over a basic setup $S = (V, \mathfrak{m})$, develops universe-polymorphic approximate lifting and cokernel characterizations, establishes specializations (projective modules, almost zero modules, zero and classical setups) and closure properties (retracts, almost isomorphisms, linear equivalences, products, arbitrary direct sums, `Finsupp`, tensor products, and scalar base change), and proves that every almost projective module is almost flat.

**Main declarations**

- `TauCeti.Almost.BasicSetup.IsAlmostProjective`, `TauCeti.Almost.BasicSetup.isAlmostProjective_def`, `TauCeti.Almost.BasicSetup.isAlmostProjective_iff`: approximate lifting against surjections up to every scalar $\varepsilon \in \mathfrak{m}$.
- `TauCeti.Almost.BasicSetup.IsAlmostProjective.exists_comp_eq_smul`, `TauCeti.Almost.BasicSetup.IsAlmostProjective.exists_comp_eq_smul_of_isAlmostZero_quotient`, `TauCeti.Almost.BasicSetup.IsAlmostProjective.isAlmostZero_quotient_llcomp`, `TauCeti.Almost.BasicSetup.isAlmostProjective_iff_forall_surjective_isAlmostZero_quotient`, `TauCeti.Almost.BasicSetup.isAlmostProjective_iff_forall_isAlmostZero_quotient`: universe-polymorphic lifting and Hom-cokernel characterizations.
- `TauCeti.Almost.BasicSetup.isAlmostProjective_of_projective`, `TauCeti.Almost.BasicSetup.IsAlmostZero.isAlmostProjective`, `TauCeti.Almost.BasicSetup.isAlmostProjective_zero`, `TauCeti.Almost.BasicSetup.isAlmostProjective_classical_iff`: specializations.
- `TauCeti.Almost.BasicSetup.IsAlmostProjective.of_forall_exists_comp_eq_smul_id`, `TauCeti.Almost.BasicSetup.IsAlmostProjective.of_retract`, `TauCeti.Almost.BasicSetup.IsAlmostIso.isAlmostProjective_iff`, `LinearEquiv.isAlmostProjective_iff`, `TauCeti.Almost.BasicSetup.IsAlmostProjective.prod`, `TauCeti.Almost.BasicSetup.IsAlmostProjective.directSum`, `TauCeti.Almost.BasicSetup.IsAlmostProjective.finsupp`, `TauCeti.Almost.BasicSetup.IsAlmostProjective.tensorProduct`, `TauCeti.Almost.BasicSetup.IsAlmostProjective.baseChange`: closure and invariance properties.
- `TauCeti.Almost.BasicSetup.IsAlmostProjective.isAlmostZero_ker_rTensor`, `TauCeti.Almost.BasicSetup.IsAlmostProjective.isAlmostFlat`, `TauCeti.Almost.BasicSetup.IsAlmostProjective.flat_tilde_tensor`: every almost projective module is almost flat and has flat firmification.

**Sources**: [Gabber & Ramero 2003](https://doi.org/10.1007/b10047), *Almost Ring Theory*; [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*


### Categorical Trace, Internal Hom Exactness, and Monoidal Dualizability in `Almost.Module`

`PaperLib.RingTheory.Almost.Projective.Dualizable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Almost/Projective/Dualizable.lean) · 21 public theorems · 3 definitions · 656 lines

This module develops the symmetric monoidal endomorphism trace associated to explicit exact pairings, proves the four-way equivalence (`Almost.BasicSetup.tfae_isAlmostProjective`) connecting almost projectivity to exactness of `TauCeti.Almost.Module.alHom`, proves the five-way dualizability equivalence (`Almost.Module.tfae_isAlmostFiniteProjective_dualizable`) in `TauCeti.Almost.Module S`, constructs the $V$-linear categorical trace `Almost.Module.trace` compatible with `LinearMap.projectiveTrace`, and provides infinite-rank and $\mathbb{Z}$-module separation witnesses. All results are proved under standard Lean axioms.

**Main declarations**

- `CategoryTheory.exactPairingTrace`, `CategoryTheory.exactPairingTrace_def`, `CategoryTheory.exactPairingTrace_eq`, `CategoryTheory.exactPairingTrace_comp_comm`, `CategoryTheory.exactPairingTrace_id_unit`, `CategoryTheory.Functor.map_exactPairingTrace`, `CategoryTheory.exactPairingTraceLinear`, `CategoryTheory.exactPairingTraceLinear_apply`: symmetric monoidal endomorphism trace for explicit exact pairings.
- `Almost.Module.preservesEpimorphisms_alHom_iff_preservesFiniteColimits`, `Almost.BasicSetup.tfae_isAlmostProjective`: internal Hom exactness and four-way characterization of almost projectivity.
- `Almost.Module.isIso_ihomComparison_of_isFirm`, `Almost.Module.isIso_dualTensorIhom_toAlmost_iff`, `Almost.Module.nonempty_hasLeftDual_iff_nonempty_hasRightDual`, `Almost.Module.tfae_isAlmostFiniteProjective_dualizable`, `Almost.Module.nonempty_hasLeftDual_toAlmost_iff`: dual-tensor comparison and five-way dualizability theorem in `TauCeti.Almost.Module S`.
- `Almost.Module.trace`, `Almost.Module.trace_def`, `Almost.Module.trace_apply`, `Almost.Module.trace_eq_exactPairingTrace`, `Almost.Module.trace_comp_comm`, `Almost.Module.trace_id_unit`, `Almost.Module.trace_toAlmost_map_eq_projectiveTrace_smul`: categorical trace on dualizable almost modules and compatibility with `LinearMap.projectiveTrace`.
- `Almost.Module.finsupp_nat_isAlmostProjective_and_not_hasLeftDual`, `Almost.Module.exists_isAlmostProjective_and_not_isAlmostProjective_int`: separation and non-vacuity witnesses.

**Sources**: [Gabber & Ramero 2003](https://doi.org/10.1007/b10047), *Almost Ring Theory*; [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*


### Gabber–Ramero Bridge, Almost Finite Projective Permanence, and Linear Contraction

`PaperLib.RingTheory.Almost.Projective.Finite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Almost/Projective/Finite.lean) · 12 public theorems · 0 definitions · 308 lines

This module establishes the Gabber–Ramero bridge characterizing almost finite projective modules (`TauCeti.Almost.BasicSetup.IsAlmostFiniteProjective`) as modules that are both almost projective and almost finitely generated (re-exporting `IsAlmostFiniteProjective.almostFP` from `TauCeti.RingTheory.Almost.Projective.Presentation`), develops permanence properties (products, tensor products, scalar base change, scalar towers, linear duals, and firmified duals), characterizes almost finite projectivity via the linear dual-tensor contraction `dualTensorHom`, and constructs the infinite-rank witness $\bigoplus_{k \in \mathbb{N}} V$.

**Main declarations**

- `TauCeti.Almost.BasicSetup.isAlmostFiniteProjective_iff_isAlmostProjective_and_almostFG`, `TauCeti.Almost.BasicSetup.IsAlmostFiniteProjective.isAlmostProjective`: Gabber–Ramero bridge.
- `TauCeti.Almost.BasicSetup.IsAlmostFiniteProjective.prod`, `TauCeti.Almost.BasicSetup.IsAlmostFiniteProjective.tensorProduct`, `TauCeti.Almost.BasicSetup.IsAlmostFiniteProjective.baseChange`, `TauCeti.Almost.BasicSetup.IsAlmostFiniteProjective.trans`, `TauCeti.Almost.BasicSetup.IsAlmostFiniteProjective.dual`, `TauCeti.Almost.BasicSetup.IsAlmostFiniteProjective.dual_tilde_tensor`: permanence properties.
- `TauCeti.Almost.BasicSetup.IsAlmostFiniteProjective.isAlmostIso_dualTensorHom`, `TauCeti.Almost.BasicSetup.isAlmostFiniteProjective_of_isAlmostIso_dualTensorHom`: linear dual-tensor contraction characterization.
- `TauCeti.Almost.BasicSetup.not_almostFG_finsupp_nat`, `TauCeti.Almost.BasicSetup.not_isAlmostFiniteProjective_finsupp_nat`: infinite-rank witness $\mathbb{N} \to_0 V$ when $\mathfrak{m} \ne 0$.

**Sources**: [Gabber & Ramero 2003](https://doi.org/10.1007/b10047), *Almost Ring Theory*; [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*


### Almost Unramified, Almost Étale, and Almost Finite Étale Algebras

`PaperLib.RingTheory.Almost.Unramified` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Almost/Unramified.lean) · 59 public theorems · 5 definitions · 825 lines

Relative to a basic setup `S = (V, m)` (`TauCeti.Almost.BasicSetup V`), a commutative `V`-algebra `R`, and a commutative `R`-algebra `B` (`V → R → B`), this module introduces $\varepsilon$-separability (approximate diagonal) elements and the Faltings–Gabber–Ramero hierarchy of almost unramified, almost étale, and almost finite étale algebras, and proves their diagonal calculus, enveloping projectivity characterization, and Kähler differential vanishing:

1. **Definitions (`\label{def:almost-unramified-etale-hierarchy}`)**: `IsAlmostSeparabilityElem R ε e` (at `CommSemiring` generality, recovering `Algebra.IsSeparabilityIdempotent R e` at `ε = 1`), `S.IsAlmostUnramified R B`, `S.IsAlmostEtale R B`, and `S.IsAlmostFiniteEtale R B`.
2. **Diagonal calculus (`\label{thm:almost-unramified-diagonal-calculus}`)**: left/right absorption, kernel annihilation, cross-uniqueness `δ • e = e * f = ε • f`, `e ^ 2 = ε • e`, swap preservation, approximate swap symmetry, and closure under `0`, `+`, `-`, `•`, `*`, and `algebraMap V R`.
3. **Setup invariance & enveloping projectivity (`\label{thm:almost-unramified-enveloping-projective}`)**: invariance under `S.baseChange R` and the 4-way equivalence (`tfae_isAlmostUnramified`) with almost (finite) projectivity of `B` as a `(B ⊗[R] B)`-module over `S.baseChange (B ⊗[R] B)`.
4. **Differential vanishing & specializations (`\label{thm:almost-unramified-kaehler-classical}`)**: annihilation of `Derivation R B M` and `Ω[B⁄R]`, classical/zero setup equivalences, and nontrivial separation witnesses on `ℤ`, `ℚ`, and `ℤ[X]` (`\label{prop:almost-unramified-witnesses}`).

**Main declarations**

- `TauCeti.Almost.BasicSetup.IsAlmostSeparabilityElem`, `TauCeti.Almost.BasicSetup.isAlmostSeparabilityElem_one_iff`, `TauCeti.Almost.BasicSetup.isAlmostSeparabilityElem_iff_sub_mul_eq_zero`, `TauCeti.Almost.BasicSetup.not_isAlmostSeparabilityElem_one_zero`
- `TauCeti.Almost.BasicSetup.IsAlmostUnramified`, `TauCeti.Almost.BasicSetup.IsAlmostEtale`, `TauCeti.Almost.BasicSetup.IsAlmostFiniteEtale`, `isAlmostFiniteEtale_iff_isAlmostUnramified_and_isAlmostFiniteProjective`
- `TauCeti.Almost.BasicSetup.IsAlmostSeparabilityElem.mul_eq_lmul'_tmul_one_mul`, `TauCeti.Almost.BasicSetup.IsAlmostSeparabilityElem.mul_eq_one_tmul_lmul'_mul`, `TauCeti.Almost.BasicSetup.IsAlmostSeparabilityElem.mul_eq_zero_of_lmul'_eq_zero`, `TauCeti.Almost.BasicSetup.IsAlmostSeparabilityElem.smul_eq_smul`, `TauCeti.Almost.BasicSetup.IsAlmostSeparabilityElem.sq_eq_smul`, `TauCeti.Almost.BasicSetup.IsAlmostSeparabilityElem.comm`, `TauCeti.Almost.BasicSetup.IsAlmostSeparabilityElem.smul_comm_eq_smul`
- `TauCeti.Almost.BasicSetup.isAlmostUnramified_baseChange_iff`, `TauCeti.Almost.BasicSetup.isAlmostEtale_baseChange_iff`, `TauCeti.Almost.BasicSetup.isAlmostFiniteEtale_baseChange_iff`, `TauCeti.Almost.BasicSetup.isAlmostUnramified_iff_isAlmostFiniteProjective_enveloping`, `TauCeti.Almost.BasicSetup.isAlmostUnramified_iff_isAlmostProjective_enveloping`, `TauCeti.Almost.BasicSetup.tfae_isAlmostUnramified`
- `TauCeti.Almost.BasicSetup.IsAlmostUnramified.smul_derivation_eq_zero`, `TauCeti.Almost.BasicSetup.IsAlmostUnramified.isAlmostZero_derivation`, `TauCeti.Almost.BasicSetup.IsAlmostUnramified.isAlmostZero_kaehlerDifferential`, `TauCeti.Almost.BasicSetup.isAlmostUnramified_classical_iff`, `TauCeti.Almost.BasicSetup.isAlmostEtale_classical_iff`, `TauCeti.Almost.BasicSetup.isAlmostFiniteEtale_classical_iff`
- `TauCeti.Almost.BasicSetup.isAlmostFiniteEtale_classical_int_self`, `TauCeti.Almost.BasicSetup.isAlmostEtale_classical_int_rat_and_not_isAlmostFiniteEtale`, `TauCeti.Almost.BasicSetup.flat_int_polynomial_and_not_isAlmostUnramified`

**Sources**: [Gabber & Ramero 2003](https://doi.org/10.1007/b10047), *Almost Ring Theory*; [Faltings 2002](https://openalex.org/W2488698957), *Almost étale extensions*; [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*


