# Deformation Theory

Area `PaperLib.AlgebraicGeometry.DeformationTheory` of DeepMind's PaperLib: 8 modules, 297 public theorems, 99 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CotangentCohomology` | 70 | Lower Cotangent Functors `T^0, T^1, T^2`, Jacobi–Zariski Exactness, and Tjurina Comparison |
| `EmbeddedHilbert` | 57 | Normal Modules and Embedded Square-Zero Deformations of Ideals |
| `HullMorphism` | 41 | Functorial Differentials, Small-Extension Fiber Actions, Formal Smoothness, and Hulls |
| `ObstructedTorsor` | 7 | Small-Extension Lifting Fibers as Obstructed Additive Torsors |
| `ObstructionTheory` | 50 | Fantechi–Manetti Obstruction Theories and Morphism Obstruction Comparison |
| `RegularDivisorLift` | 23 | Dual-Number Flat Embedded Deformations and Nilpotent Regular Divisor Lifting |
| `SimpleExtension` | 16 | Simple Square-Zero Extensions, Curvilinear Extensions, and Shifted Projective Vanishing |
| `SmallExtension` | 33 | Annihilated Extensions, Small-Extension Shear Isomorphisms, and Surjection Factorizations |

### Lower Cotangent Functors `T^0, T^1, T^2`, Jacobi–Zariski Exactness, and Tjurina Comparison

`PaperLib.AlgebraicGeometry.DeformationTheory.CotangentCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DeformationTheory/CotangentCohomology.lean) · 70 public theorems · 30 definitions · 1,130 lines

Formalizes Lichtenbaum–Schlessinger's lower cotangent functors $T^0, T^1$, presentation-model $T^2_{\pi, \rho}$, module and Jacobi–Zariski six-term exact sequences, Koszul vs.\ dual-number dichotomy, and $T^1(B/k, B) \simeq_B T_\partial(f)$ for $B = k[X_i : i \in \sigma]/(f)$.

**Main declarations**

- `Algebra.CotangentT0`, `Algebra.IntrinsicCotangentT0`, `Algebra.CotangentT1`, `Algebra.IntrinsicCotangentT1`, `Algebra.presentationRelKer`, `Algebra.koszulRelSubmodule`, `Algebra.RelModKoszul`, `Algebra.t2ResLinearMap`, `Algebra.PresentationT2`
- `Algebra.CotangentT1.exact_six_term_module`, `Algebra.CotangentT1.exact_six_term_jacobiZariski`
- `Algebra.subsingleton_presentationT2_span_singleton_of_isSMulRegular`, `Algebra.dualNumberPresentationT2Equiv`, `Algebra.finrank_dualNumberPresentationT2`
- `RingTheory.quotientSpanToTjurina`, `RingTheory.quotMapJacobianEquivTjurina`, `MvPolynomial.hypersurfaceCotangentT1EquivTjurina`, `MvPolynomial.hypersurfaceCotangentT1EquivTjurina_restrictScalars`, `MvPolynomial.hypersurfaceCotangentT1EquivTjurina_symm_quotientSpanToTjurina`, `MvPolynomial.length_intrinsicCotangentT1_hypersurface`, `MvPolynomial.subsingleton_intrinsicCotangentT1_X_zero`, `MvPolynomial.nontrivial_intrinsicCotangentT1_X_zero_sq`

**Literature-linked results**

- *theorem, exact match* — Proves the six-term Jacobi–Zariski exact sequence for lower cotangent cohomology, vanishing of T^2 for regular presentations, and Tjurina dimension formulas across characteristics. (5 declarations; Lichtenbaum & Schlessinger 1967; Hartshorne 2009; Sernesi 2006)

**Sources**: [Hartshorne 2009](https://doi.org/10.1007/978-1-4419-1596-2), *Deformation Theory*; [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*; [Lichtenbaum & Schlessinger 1967](https://doi.org/10.1090/s0002-9947-1967-0209339-1), *The Cotangent Complex of a Morphism*


### Normal Modules and Embedded Square-Zero Deformations of Ideals

`PaperLib.AlgebraicGeometry.DeformationTheory.EmbeddedHilbert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DeformationTheory/EmbeddedHilbert.lean) · 57 public theorems · 17 definitions · 957 lines

Let `P` be a commutative ring and `I₀ : Ideal P` an ideal with quotient ring `B₀ = P ⧸ I₀` and conormal `B₀`-module `I₀.Cotangent = I₀ ⧸ I₀²`. This module develops the algebraic normal-module and trivial square-zero extension foundations of Grothendieck's local embedded Hilbert functor:

1. **Normal modules (`Ideal.NormalModule`, `Ideal.IntrinsicNormalModule`)**: For any `(P ⧸ I₀)`-module `Q`, `I₀.NormalModule Q` is `I₀.Cotangent →ₗ[P ⧸ I₀] Q` (specializing at `Q = P ⧸ I₀` to `I₀.IntrinsicNormalModule`), equipped with functoriality (`Ideal.NormalModule.lmap`, `Ideal.NormalModule.congr`), vanishing at `⊥` and `⊤`, and the regular-element evaluation isomorphism `Ideal.quotientSpanSingletonNormalEquiv` (with hyperplane specialization `Ideal.polynomialSpanXSubCIntrinsicNormalEquiv`).
2. **Embedded square-zero deformations (`Ideal.IsEmbeddedSqZeroDeformation`)**: Inside `TrivSqZeroExt P N`, an ideal `ℐ` is an embedded square-zero deformation of `I₀` if `ℐ.map (TrivSqZeroExt.fstHom P P N).toRingHom = I₀` and `∀ n : N, TrivSqZeroExt.inr n ∈ ℐ ↔ n ∈ (I₀ • ⊤ : Submodule P N)`. We establish automatic containment `I₀ • N ≤ inr⁻¹(ℐ)` whenever `ℐ` projects onto `I₀`, equivalence with short exactness of `0 → N ⧸ (I₀ • ⊤) → (TrivSqZeroExt P N) ⧸ ℐ → P ⧸ I₀ → 0`, the canonical `TauCeti.SquareZeroExtension` structure on `(TrivSqZeroExt P N) ⧸ ℐ`, and the explicit bijection `Ideal.embeddedSqZeroDeformationEquiv` sending `0` to `Ideal.trivialEmbeddedSqZeroDeformation I₀ N`.

**Main declarations**

- `Ideal.NormalModule`, `Ideal.IntrinsicNormalModule`, `Ideal.NormalModule.lmap`, `Ideal.NormalModule.congr`, `Ideal.quotientSpanSingletonNormalEquiv`, `Ideal.quotientSpanSingletonIntrinsicNormalEquiv`, `Ideal.polynomialSpanXSubCIntrinsicNormalEquiv`.
- `Ideal.IsEmbeddedSqZeroDeformation`, `Ideal.isEmbeddedSqZeroDeformation_iff`, `Ideal.inr_mem_of_map_fstHom_eq`, `Ideal.not_isEmbeddedSqZeroDeformation_comap_fstHom`, `Ideal.trivialEmbeddedSqZeroDeformation`, `Ideal.isEmbeddedSqZeroDeformation_trivial`, `Ideal.embeddedQuotientInr`, `Ideal.embeddedQuotientFst`, `Ideal.exact_embeddedQuotientInr_embeddedQuotientFst`, `Ideal.embeddedQuotientInr_injective_iff`, `Ideal.embeddedQuotient_shortExact_iff`, `Ideal.IsEmbeddedSqZeroDeformation.toSquareZeroExtension`, `Ideal.embeddedSqZeroDeformationOfNormal`, `Ideal.normalOfEmbeddedSqZeroDeformation`, `Ideal.embeddedSqZeroDeformationEquiv`.

**Literature-linked results**

- *theorem, exact match* — Proves that first-order embedded deformations of V(I_0) ⊆ Spec P over a trivial square-zero extension are canonically parameterized by the normal module Hom_{B_0}(I_0 / I_0^2, B_0 ⊗ M). (4 declarations; Hartshorne 2009; Sernesi 2006)

**Sources**: [Hartshorne 2009](https://doi.org/10.1007/978-1-4419-1596-2), *Deformation Theory*; [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*


### Functorial Differentials, Small-Extension Fiber Actions, Formal Smoothness, and Hulls

`PaperLib.AlgebraicGeometry.DeformationTheory.HullMorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DeformationTheory/HullMorphism.lean) · 41 public theorems · 13 definitions · 940 lines

Building on `PaperLib.AlgebraicGeometry.DeformationTheory.SmallExtension`, this module develops `k`-linear differentials of natural transformations (`TangentSpace.mapLinear`), the additive and torsor action of `TangentSpace F` on small-extension fibers (`smallExtAct`), propagation of formal smoothness from small extensions to arbitrary surjections (`IsSmallExtSmoothNatTrans` and `IsUnobstructedFunctor`), Schlessinger's `(H4)` hull-to-isomorphism criterion (`IsHullMorphism` and `isIso_of_isHullMorphism`), and the `(1 + 𝔪_A)`-orbit sharpness witness (`unitOrbitDefFunctor`).

**Main declarations**

- `TauCeti.Deformation.TangentSpace.mapLinear`, `TauCeti.Deformation.TangentSpace.mapLinearEquiv`, `TauCeti.Deformation.TangentSpace.objPullbackEquiv`.
- `TauCeti.Deformation.smallExtAct`, `TauCeti.Deformation.exists_smallExtAct_eq_of_map_eq`, `TauCeti.Deformation.bijective_smallExtAct_pair_of_hasSchlessingerH4`, `TauCeti.Deformation.existsUnique_smallExtAct_eq_of_map_eq`.
- `TauCeti.Deformation.relPullbackMap`, `TauCeti.Deformation.IsSmallExtSmoothNatTrans`, `TauCeti.Deformation.IsUnobstructedFunctor`, `TauCeti.Deformation.IsHullMorphism`, `TauCeti.Deformation.surjective_relPullbackMap_of_surjective`, `TauCeti.Deformation.isFormallySmoothNatTrans_iff_forall_surjective`, `TauCeti.Deformation.surjective_app_of_isSmallExtSmoothNatTrans`, `TauCeti.Deformation.isUnobstructedFunctor_iff_forall_surjective`, `TauCeti.Deformation.surjective_mapLinear_of_isFormallySmoothNatTrans`, `TauCeti.Deformation.isUnobstructedFunctor_of_isFormallySmoothNatTrans`, `TauCeti.Deformation.isIso_of_isHullMorphism`.
- `TauCeti.Deformation.maxIdealDefFunctor`, `TauCeti.Deformation.maxIdealTangentLinearEquiv`, `TauCeti.Deformation.unitOrbitSetoid`, `TauCeti.Deformation.unitOrbitDefFunctor`, `TauCeti.Deformation.toUnitOrbitNatTrans`, `TauCeti.Deformation.not_isIso_toUnitOrbitNatTrans`, `TauCeti.Deformation.not_hasSchlessingerH4_unitOrbitDefFunctor`, `TauCeti.Deformation.not_isHullMorphism_toTerminal_maxIdealDefFunctor`.

**Literature-linked results**

- *theorem, exact match* — Proves transitive tangent-space action on small-extension fibers under (H4), hull-to-isomorphism criteria, and non-pro-representability of the unit-orbit hull witness. (4 declarations; Schlessinger 1968; Hartshorne 2009; Sernesi 2006)

**Sources**: [Hartshorne 2009](https://doi.org/10.1007/978-1-4419-1596-2), *Deformation Theory*; [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Schlessinger 1968](https://doi.org/10.1090/s0002-9947-1968-0217093-3), *Functors of Artin Rings*


### Small-Extension Lifting Fibers as Obstructed Additive Torsors

`PaperLib.AlgebraicGeometry.DeformationTheory.ObstructedTorsor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DeformationTheory/ObstructedTorsor.lean) · 7 public theorems · 3 definitions · 176 lines

Bridges Fantechi–Manetti linear obstruction theories (`PaperLib.AlgebraicGeometry.DeformationTheory.ObstructionTheory`) and small-extension tangent actions (`PaperLib.AlgebraicGeometry.DeformationTheory.HullMorphism`) to the obstructed additive torsor calculus (`TauCeti.Deformation.IsObstructedAddTorsor` and `TauCeti.Deformation.ObstructedTorsorHom` in `PaperLib.AlgebraicGeometry.Deformation.InfinitesimalLifting`):

1. **`SmallExtLiftFiber` and additive tangent action**: For an annihilated extension `p : A' ⟶ A`, kernel element `t : AnnihilatedKer p`, and base deformation `x : F.obj A`, `SmallExtLiftFiber F t x` carries a canonical `AddAction` of `TangentSpace F` via `smallExtAct p t`.
2. **`IsObstructedAddTorsor` and `ObstructedTorsorHom` comparison**: Along any small extension `p : A' ⟶ A` with generator `t ≠ 0`, when `F` satisfies `(H0)`, `(H2)`, and `(H4)` and `O : ObstructionTheory F V` is complete, `SmallExtLiftFiber F tKer x` is an `IsObstructedAddTorsor (TangentSpace F)` with obstruction `O.ob p x` (`isObstructedAddTorsor_smallExtLiftFiber`), and any `ObstructionTheory.IsCompatible O_F O_G η ω` induces an equivariant `ObstructedTorsorHom` (`smallExtObstructedTorsorHom`).

**Main declarations**

- `Deformation.SmallExtLiftFiber`, `Deformation.SmallExtLiftFiber.map`, `Deformation.SmallExtLiftFiber.instAddAction`, `Deformation.isObstructedAddTorsor_smallExtLiftFiber`, `Deformation.smallExtObstructedTorsorHom`, `Deformation.nonempty_smallExtLiftFiber_maxIdealDefFunctor`, `Deformation.isEmpty_smallExtLiftFiber_sqZeroMaxIdeal_eps`.

**Literature-linked results**

- *theorem, close match* — Proves that under Schlessinger's (H4) and a complete obstruction theory, every small-extension lifting fiber forms an obstructed additive torsor under T_F ⊗ ker(p). (3 declarations; Sernesi 2006; Hartshorne 2009; Huybrechts & Thomas 2009)

**Sources**: [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Hartshorne 2009](https://doi.org/10.1007/978-1-4419-1596-2), *Deformation Theory*; [Schlessinger 1968](https://doi.org/10.1090/s0002-9947-1968-0217093-3), *Functors of Artin Rings*; [Huybrechts & Thomas 2009](https://doi.org/10.1007/s00208-009-0397-6), *Deformation-obstruction theory for complexes via Atiyah and Kodaira–Spencer classes*


### Fantechi–Manetti Obstruction Theories and Morphism Obstruction Comparison

`PaperLib.AlgebraicGeometry.DeformationTheory.ObstructionTheory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DeformationTheory/ObstructionTheory.lean) · 50 public theorems · 10 definitions · 815 lines

Building on `PaperLib.AlgebraicGeometry.DeformationTheory.SmallExtension` and `PaperLib.AlgebraicGeometry.DeformationTheory.HullMorphism`, this module develops linear obstruction theories in the sense of Fantechi and Manetti for covariant deformation functors on `TauCeti.Deformation.ArtinLocalAlg W k`:

1. **Linear obstruction theories and completeness (`ObstructionTheory`, `IsComplete`)**: An obstruction theory `(V, ob)` for `F : ArtinLocalAlg W k ⥤ Type w` assigns to every annihilated extension `p : A' ⟶ A` a map `ob p : F.obj A → V ⊗[k] AnnihilatedKer p` satisfying base-change naturality along commutative squares of annihilated extensions and soundness `ob p (F.map p x') = 0`, with completeness `O.IsComplete` characterizing liftability by `O.ob p x = 0 ↔ ∃ x', F.map p x' = x`.
2. **Compatible obstruction morphisms (`ObstructionTheory.IsCompatible`)**: Compatibility `O_G.ob p (η.app A x) = LinearMap.rTensor (AnnihilatedKer p) ω (O_F.ob p x)` for `η : F ⟶ G` and `ω : V_F →ₗ[k] V_G`, closed under identities and compositions.
3. **Unobstructedness and standard smoothness, hull, and isomorphism criteria**: Split vanishing (`ObstructionTheory.ob_eq_zero_of_section`), unobstructedness from complete subsingleton obstruction spaces (`ObstructionTheory.isUnobstructedFunctor_of_isComplete_of_subsingleton`), and the standard smoothness (`isFormallySmoothNatTrans_of_obstruction`), hull (`isHullMorphism_of_obstruction`), and isomorphism (`isIso_of_obstruction`) criteria from differential conditions on `TangentSpace.mapLinear η` and injectivity of `ω`.
4. **Square-zero maximal-ideal deformation functor and sharpness witnesses**: The functor `sqZeroMaxIdealDefFunctor W k` (`A ↦ {a ∈ 𝔪_A | a * a = 0}`) satisfies `(H0)`–`(H4)` with one-dimensional tangent space `sqZeroMaxIdealTangentLinearEquiv W k`, carries a complete one-dimensional obstruction theory `sqZeroMaxIdealObstructionTheory W k` with nonzero obstruction along `cubeAlgToDualNumbers W k`, and embeds via `sqZeroToMaxIdealNatTrans W k` into `maxIdealDefFunctor W k` with bijective differential and compatible zero obstruction map while failing formal smoothness.

**Main declarations**

- `TauCeti.Deformation.ObstructionTheory`, `TauCeti.Deformation.ObstructionTheory.trivial`, `TauCeti.Deformation.ObstructionTheory.zero`, `TauCeti.Deformation.ObstructionTheory.IsComplete`, `TauCeti.Deformation.ObstructionTheory.IsComplete.of_exists_of_ob_eq_zero`.
- `TauCeti.Deformation.ObstructionTheory.IsCompatible`, `TauCeti.Deformation.ObstructionTheory.isCompatible_id`, `TauCeti.Deformation.ObstructionTheory.IsCompatible.comp`.
- `TauCeti.Deformation.ObstructionTheory.ob_eq_zero_of_section`, `TauCeti.Deformation.ObstructionTheory.surjective_map_of_isComplete_of_subsingleton`, `TauCeti.Deformation.ObstructionTheory.isUnobstructedFunctor_of_isComplete_of_subsingleton`, `TauCeti.Deformation.ObstructionTheory.isComplete_zero_iff`, `TauCeti.Deformation.isFormallySmoothNatTrans_of_obstruction`, `TauCeti.Deformation.surjective_relPullbackMap_of_obstruction`, `TauCeti.Deformation.isHullMorphism_of_obstruction`, `TauCeti.Deformation.isIso_of_obstruction`.
- `TauCeti.Deformation.sqZeroMaxIdealDefFunctor`, `TauCeti.Deformation.sqZeroToMaxIdealNatTrans`, `TauCeti.Deformation.bijective_mapLinear_sqZeroToMaxIdealNatTrans`, `TauCeti.Deformation.sqZeroMaxIdealTangentLinearEquiv`, `TauCeti.Deformation.finrank_tangentSpace_sqZeroMaxIdealDefFunctor`, `TauCeti.Deformation.sqZeroMaxIdealObstructionTheory`, `TauCeti.Deformation.sqZeroMaxIdealObstructionTheory_ob_of_lift`, `TauCeti.Deformation.isComplete_sqZeroMaxIdealObstructionTheory`, `TauCeti.Deformation.sqZeroMaxIdealDualNumbersEps`, `TauCeti.Deformation.ob_cubeAlgToDualNumbers_eps_ne_zero`, `TauCeti.Deformation.not_isUnobstructedFunctor_sqZeroMaxIdealDefFunctor`, `TauCeti.Deformation.isCompatible_sqZeroToMaxIdealNatTrans`, `TauCeti.Deformation.not_isFormallySmoothNatTrans_sqZeroToMaxIdealNatTrans`, `TauCeti.Deformation.not_isComplete_zero_sqZeroMaxIdealDefFunctor`, `TauCeti.Deformation.not_isCompatible_sqZeroMaxIdeal_id_zero`.

**Literature-linked results**

- *theorem, exact match* — Proves the standard tangent-surjective / obstruction-injective criteria for formal smoothness, hulls, and functor isomorphisms. (4 declarations; Sernesi 2006; Hartshorne 2009; Schlessinger 1968)

**Sources**: [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Hartshorne 2009](https://doi.org/10.1007/978-1-4419-1596-2), *Deformation Theory*; [Huybrechts & Thomas 2009](https://doi.org/10.1007/s00208-009-0397-6), *Deformation-obstruction theory for complexes via Atiyah and Kodaira–Spencer classes*; [Schlessinger 1968](https://doi.org/10.1090/s0002-9947-1968-0217093-3), *Functors of Artin Rings*


### Dual-Number Flat Embedded Deformations and Nilpotent Regular Divisor Lifting

`PaperLib.AlgebraicGeometry.DeformationTheory.RegularDivisorLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DeformationTheory/RegularDivisorLift.lean) · 23 public theorems · 5 definitions · 591 lines

Building on `PaperLib.AlgebraicGeometry.DeformationTheory.EmbeddedHilbert`, this module proves the equivalence between flatness over `DualNumber k` and `Ideal.IsEmbeddedSqZeroDeformation`, constructs non-flat thickened-ideal counterexamples for proper ideals, and establishes nilpotent regularity lifting and unobstructedness of regular effective Cartier divisors:

1. **Dual-number flatness equivalence and non-flat counterexample (`DualNumber`)**: Equipping `DualNumber P` with its canonical `DualNumber k`-algebra structure over a field `k`, we prove `Module.Flat (DualNumber k) (DualNumber P ⧸ ℐ) ↔ I₀.IsEmbeddedSqZeroDeformation ℐ` whenever `ℐ` projects onto `I₀`, deduce `DualNumber.flatEmbeddedDeformationEquiv`, and build for every `I₀ ≠ ⊤` the non-flat thickened ideal `DualNumber.badEmbeddedIdeal I₀` (`I₀ × P`) projecting onto `I₀` (specializing to `Ideal.span {Polynomial.X} ≤ k[X]`).
2. **Nilpotent regularity lifting and unobstructedness of regular divisors (`Module.Flat`)**: For a nilpotent ideal `K : Ideal A'`, a flat commutative `A'`-algebra `P'`, and `g' : P'` whose reduction `ḡ` in `P = P' ⧸ K.map (algebraMap A' P')` satisfies `IsSMulRegular P ḡ` with `P ⧸ Ideal.span {ḡ}` flat over `A' ⧸ K`, induction on nilpotency proves injectivity of `LinearMap.lTensor M (LinearMap.mulLeft A' g')` for every `A'`-module `M`, yielding `IsSMulRegular P' g'`, `Module.Flat A' (P' ⧸ Ideal.span {g'})`, the special-fiber reduction isomorphism `Ideal.quotientSpanReductionAlgEquiv`, and the `[Nontrivial]` witness deforming `X ∈ k[X]` to `X - C m ∈ A[X]` over any `A : TauCeti.Deformation.ArtinLocalAlg W k`.

**Main declarations**

- `DualNumber.instAlgebraDualNumber`, `DualNumber.instIsScalarTowerDualNumber`, `DualNumber.flat_quotient_iff_isEmbeddedSqZeroDeformation`, `DualNumber.map_fstHom_eq_and_flat_iff_isEmbeddedSqZeroDeformation`, `DualNumber.flatEmbeddedDeformationEquiv`, `DualNumber.badEmbeddedIdeal`, `DualNumber.not_flat_quotient_badEmbeddedIdeal`, `DualNumber.not_flat_quotient_badEmbeddedIdeal_polynomial_X`.
- `Module.Flat.lTensor_mulLeft_injective_of_isNilpotent`, `Module.Flat.isSMulRegular_of_isNilpotent`, `Module.Flat.quotient_span_singleton_of_isNilpotent`, `Ideal.quotientSpanReductionAlgEquiv`, `Deformation.ArtinLocalAlg.isSMulRegular_and_flat_quotient_X_sub_C`.

**Literature-linked results**

- *theorem, exact match* — Proves the flatness characterization of first-order embedded deformations and nilpotent regularity/flatness lifting for principal Cartier divisors. (4 declarations; Hartshorne 2009; Sernesi 2006; Matsumura 1987)

**Sources**: [Hartshorne 2009](https://doi.org/10.1007/978-1-4419-1596-2), *Deformation Theory*; [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Simple Square-Zero Extensions, Curvilinear Extensions, and Shifted Projective Vanishing

`PaperLib.AlgebraicGeometry.DeformationTheory.SimpleExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DeformationTheory/SimpleExtension.lean) · 16 public theorems · 13 definitions · 541 lines

This module develops the algebraic theory of simple square-zero extensions, curvilinear extensions in characteristic zero, simple obstruction factorization through Kähler differentials, and derived-category vanishing for shifted projective objects:

1. **Conormal differential and simple square-zero extensions**: `TauCeti.SquareZeroExtension.toAlgebraExtension`, `TauCeti.SquareZeroExtension.moduleEquivCotangent`, `TauCeti.SquareZeroExtension.conormalDifferential`, `TauCeti.SquareZeroExtension.IsSimpleExtension`, `TauCeti.SquareZeroExtension.isSimpleExtension_iff_shortExact_conormal`, and `TauCeti.SquareZeroExtension.simpleObstruction_factors_through_kaehler`.
2. **Curvilinear extensions in characteristic zero and characteristic-`2` sharpness**: `Algebra.TruncatedPoly`, `Algebra.curvilinearExtension`, `Algebra.isSimpleExtension_curvilinearExtension_of_isSMulRegular`, `Algebra.isSimpleExtension_curvilinearExtension_of_charZero`, and `Algebra.not_isSimpleExtension_curvilinearExtension_charTwo`.
3. **Vanishing of compositions with shifted projective objects in `DerivedCategory`**: `DerivedCategory.hom_singleFunctor_shift_eq_zero_of_projective`, and `DerivedCategory.comp_singleFunctor_shift_eq_zero_of_projective`.

**Main declarations**

- `TauCeti.SquareZeroExtension.toAlgebraExtension`, `TauCeti.SquareZeroExtension.moduleEquivCotangent`, `TauCeti.SquareZeroExtension.conormalDifferential`, `TauCeti.SquareZeroExtension.IsSimpleExtension`, `TauCeti.SquareZeroExtension.isSimpleExtension_iff_shortExact_conormal`, `TauCeti.SquareZeroExtension.simpleObstruction_factors_through_kaehler`
- `Algebra.TruncatedPoly`, `Algebra.curvilinearExtension`, `Algebra.isSimpleExtension_curvilinearExtension_of_isSMulRegular`, `Algebra.isSimpleExtension_curvilinearExtension_of_charZero`, `Algebra.not_isSimpleExtension_curvilinearExtension_charTwo`
- `DerivedCategory.hom_singleFunctor_shift_eq_zero_of_projective`, `DerivedCategory.comp_singleFunctor_shift_eq_zero_of_projective`

**Literature-linked results**

- *theorem, close match* — Proves Kähler factorization on simple extensions, simplicity of curvilinear extensions in characteristic zero vs failure at n = 2 in characteristic 2, and Hom_{D(A)}(P, M[n]) = 0 for n > 0. (5 declarations; Sernesi 2006; Illusie 1971; Kashiwara & Schapira 2005)

**Sources**: [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Hartshorne 2009](https://doi.org/10.1007/978-1-4419-1596-2), *Deformation Theory*; [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*; [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Annihilated Extensions, Small-Extension Shear Isomorphisms, and Surjection Factorizations

`PaperLib.AlgebraicGeometry.DeformationTheory.SmallExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DeformationTheory/SmallExtension.lean) · 33 public theorems · 8 definitions · 720 lines

This module develops annihilated extensions (`IsAnnihilatedHom`), their canonical finite-dimensional `k`-vector space kernels (`AnnihilatedKer` and `annihilatedKerMap`), one-dimensional kernel identifications and fiber-product shear isomorphisms (`smallExtKerLinearEquiv` and `smallExtShearIso`) for small extensions, inductive small-extension chains (`IsSmallExtensionChain`) factorizing arbitrary surjections in `TauCeti.Deformation.ArtinLocalAlg W k`, and the canonical small extension `cubeAlgToDualNumbers` (`k[X]/(X³) ⟶ k[ε]`).

**Main declarations**

- `TauCeti.Deformation.ArtinLocalAlg.IsAnnihilatedHom`, `TauCeti.Deformation.ArtinLocalAlg.AnnihilatedKer`, `TauCeti.Deformation.ArtinLocalAlg.annihilatedKerMap`, `TauCeti.Deformation.ArtinLocalAlg.smallExtKerLinearEquiv`, `TauCeti.Deformation.ArtinLocalAlg.finrank_annihilatedKer_of_isSmallExtension`.
- `TauCeti.Deformation.ArtinLocalAlg.smallExtShearHom`, `TauCeti.Deformation.ArtinLocalAlg.smallExtShearInv`, `TauCeti.Deformation.ArtinLocalAlg.smallExtShearIso`.
- `TauCeti.Deformation.ArtinLocalAlg.IsSmallExtensionChain`, `TauCeti.Deformation.ArtinLocalAlg.isIso_of_bijective`, `TauCeti.Deformation.ArtinLocalAlg.isSmallExtensionChain_of_surjective`, `TauCeti.Deformation.ArtinLocalAlg.isSmallExtensionChain_iff_surjective`, `TauCeti.Deformation.ArtinLocalAlg.isSmallExtensionChain_toResidue`, `TauCeti.Deformation.ArtinLocalAlg.not_isSmallExtensionChain_fromResidueDualNumbers`.
- `TauCeti.Deformation.ArtinLocalAlg.cubeAlg_root_mul_self_ne_zero`, `TauCeti.Deformation.ArtinLocalAlg.cubeAlgToDualNumbers`, `TauCeti.Deformation.ArtinLocalAlg.isSmallExtension_cubeAlgToDualNumbers`.

**Literature-linked results**

- *theorem, exact match* — Proves 1-dimensionality of small-extension kernels and the theorem that every surjection in ArtinLocalAlg factors into a finite chain of small extensions. (3 declarations; Schlessinger 1968; Hartshorne 2009; Sernesi 2006)

**Sources**: [Hartshorne 2009](https://doi.org/10.1007/978-1-4419-1596-2), *Deformation Theory*; [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Schlessinger 1968](https://doi.org/10.1090/s0002-9947-1968-0217093-3), *Functors of Artin Rings*


