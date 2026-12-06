# Segal Gamma Set

Area `PaperLib.AlgebraicTopology.SegalGammaSet` of DeepMind's PaperLib: 8 modules, 568 public theorems, 274 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 97 | Internal Hom Enrichment and $\mathbb{S}[\pm 1]$-Modules |
| `DayConvolution` | 64 | Lydakis--Day Convolution, $\mathbb{S}$-Algebra Quotients, and Relative Tensor Products |
| `Defs` | 128 | Segal's Category $\Gamma^{\mathrm{op}}$, $\mathbb{S}$-Modules, and Partial Sums |
| `EilenbergMacLane` | 79 | Eilenberg--MacLane $\Gamma$-Sets, $\mathbb{S}$-Algebras, and Norm Submodules |
| `MonoidSmash` | 62 | Pointed Monoid Smash Products, Level-$1$ Monoids, and Universe Lifts |
| `SheafLimits` | 18 | Limits, Quotients, Filtered Colimits, and Sheaves of Commutative $\mathbb{S}$-Algebras |
| `SphericalAlgebra` | 58 | Spherical Monoid Algebras, Hopf Coproducts, and Odd Frobenius Endomorphisms |
| `ToleranceModule` | 62 | Subset-Sum $\mathbb{S}$-Modules, Tolerance Spaces, and $\mathbb{S}$-Dimension |

### Internal Hom Enrichment and $\mathbb{S}[\pm 1]$-Modules

`PaperLib.AlgebraicTopology.SegalGammaSet.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SegalGammaSet/Basic.lean) · 97 public theorems · 51 definitions · 1,033 lines

Building on Segal's category $\Gamma^{\mathrm{op}}$ and $\mathbb{S}$-modules, this module constructs smash-shifted $\mathbb{S}$-modules, the closed internal hom $\underline{\mathrm{Hom}}_{\mathbb{S}}(M, N)$, and the canonical $\mathbb{S}$-module enrichment $\underline{\mathrm{Hom}}_{\Gamma\mathcal{C}}(F, G)$ on reduced functors $\Gamma^{\mathrm{op}} \to \mathcal{C}$. Reusing Mathlib's pointed sign monoid `SignType` ($\{-1, 0, 1\}$), it develops its additive group action and $\mathbb{Z}/3\mathbb{Z}$ Teichmüller bridge, constructs the spherical monoid $\mathbb{S}$-module $\mathbb{S}[\pm 1]$, and establishes $\mathbb{S}[\pm 1]$-modules, sub-$\mathbb{S}[\pm 1]$-modules, kernels, images, and $\mathbb{S}[\pm 1]$-enriched internal homs.

**Main declarations**

- `SModule.shift`, `SModule.internalHom`, `GammaObj`, `gammaInternalHom`: smash-shifted $\mathbb{S}$-modules, internal hom $\underline{\mathrm{Hom}}_{\mathbb{S}}(M, N)$, reduced $\Gamma\mathcal{C}$-objects in an arbitrary category $\mathcal{C}$, and the enrichment $\underline{\mathrm{Hom}}_{\Gamma\mathcal{C}}(F, G)$ in $\mathbb{S}$-modules.
- `SignType.card_eq`, `SignType.cast_int_injective`, `SignType.abs_cast_int_le_one`, `SignType.act`, `SignType.equivZModThree`, `SpmElem`, `spmSModule`, `spmObjOneEquiv`, `spmUnit`, `spmNeg`: additive group action and $\mathbb{Z}/3\mathbb{Z}$ Teichmüller equivalence on Mathlib's `SignType` ($\{-1, 0, 1\}$), and spherical monoid $\mathbb{S}$-module $\mathbb{S}[\pm 1](k_+) = \{-1, 0, 1\} \wedge k_+$.
- `SpmModule`, `SpmModule.Hom`, `SpmModule.prod`, `SubSpmModule`, `SpmModule.Hom.ker`, `SpmModule.Hom.range`, `SpmModule.internalHom`, `gammaInternalHomSpm`: $\mathbb{S}[\pm 1]$-modules, submodules, kernels, images, and enriched internal homs.

**Literature-linked results**

- *theorem, close match* — Sign-type action laws and internal hom evaluation on shifted Gamma-sets. (3 declarations; Connes & Consani 2015; Connes & Consani 2019)

**Sources**: [Segal 1974](https://doi.org/10.1016/0040-9383(74)90022-6), *Categories and cohomology theories*; [LYDAKIS 1999](https://doi.org/10.1017/s0305004198003260), *Smash products and Γ-spaces*; [Connes & Consani 2015](https://doi.org/10.1016/j.jnt.2015.12.002), *Absolute algebra and Segal's Γ-rings*; [Connes & Consani 2019](https://doi.org/10.21136/hs.2019.05), *Homological algebra in characteristic one*


### Lydakis--Day Convolution, $\mathbb{S}$-Algebra Quotients, and Relative Tensor Products

`PaperLib.AlgebraicTopology.SegalGammaSet.DayConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SegalGammaSet/DayConvolution.lean) · 64 public theorems · 36 definitions · 1,457 lines

This module constructs the Lydakis--Day convolution tensor product on $\mathbb{S}$-modules and commutative $\mathbb{S}$-algebras, establishes its bilinear and coproduct universal properties, develops $\mathbb{S}$-algebra congruences and quotients, and constructs the relative Lydakis--Day tensor product $A \otimes_K B$ of commutative $\mathbb{S}$-algebras over a fixed base $\mathbb{S}$-algebra $K$ together with the Eilenberg--MacLane $\mathbb{S}[\pm 1]$-algebra instantiation $HR$.

**Main declarations**

- `SModule.dayTensor`, `SModule.dayTensorMk`, `SModule.dayTensor_induction`, `SModule.BilinearHom`, `SModule.dayTensorHomEquiv`: Lydakis--Day convolution tensor product of $\mathbb{S}$-modules as a coend quotient, pointed bilinear morphisms, and the universal bijection $(M \otimes_{\mathrm{Day}} N \longrightarrow P) \simeq \mathrm{BilinearHom}(M, N, P)$.
- `IsCommSAlgebra.mul_mul_mul_comm`, `SAlgebra.dayTensor`, `SAlgebra.isCommSAlgebra_dayTensor`, `SAlgebra.dayTensorInl`, `SAlgebra.dayTensorInr`, `SAlgebra.dayTensorHomEquiv`: Lydakis--Day convolution tensor product $A \otimes_{\mathrm{Day}} B$ of commutative $\mathbb{S}$-algebras, canonical inclusions, and its coproduct universal property.
- `SAlgebra.Congruence`, `SAlgebra.Congruence.generate`, `SAlgebra.Quotient`, `SAlgebra.isCommSAlgebra_quotient`, `SAlgebra.Quotient.mkHom`, `SAlgebra.Quotient.liftHom`, `SAlgebra.Quotient.homEquiv`: $\mathbb{S}$-algebra congruences, inductive congruence closure, and quotients preserving commutativity.
- `SegalGammaSet.CommSAlgebraOver`, `SegalGammaSet.CommSAlgebraOver.Hom`, `SegalGammaSet.CommSAlgebraOver.tensor`, `SegalGammaSet.CommSAlgebraOver.tensorInl`, `SegalGammaSet.CommSAlgebraOver.tensorInr`, `SegalGammaSet.CommSAlgebraOver.tensorInl_structureHom_eq_tensorInr`, `SegalGammaSet.CommSAlgebraOver.tensorHomEquiv`, `SegalGammaSet.emCommSAlgebraOverSpm`, `SegalGammaSet.emCommSAlgebraOverSpm_int_tensor_neg_one`: commutative $\mathbb{S}$-algebras over $K$, the relative Lydakis--Day tensor product $A \otimes_K B$, and the $\mathbb{S}[\pm 1]$-algebra structure on $HR$.

**Literature-linked results**

- *theorem, exact match* — Universal bilinear/coproduct properties of Lydakis-Day convolution and relative tensor products of commutative S-algebras. (5 declarations; LYDAKIS 1999; Connes & Consani 2015)

**Sources**: [LYDAKIS 1999](https://doi.org/10.1017/s0305004198003260), *Smash products and Γ-spaces*; [Connes & Consani 2015](https://doi.org/10.1016/j.jnt.2015.12.002), *Absolute algebra and Segal's Γ-rings*; [Connes & Consani 2019](https://doi.org/10.21136/hs.2019.05), *Homological algebra in characteristic one*


### Segal's Category $\Gamma^{\mathrm{op}}$, $\mathbb{S}$-Modules, and Partial Sums

`PaperLib.AlgebraicTopology.SegalGammaSet.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SegalGammaSet/Defs.lean) · 128 public theorems · 53 definitions · 1,141 lines

This module develops Segal's skeletal category $\Gamma^{\mathrm{op}}$ of finite pointed sets $k_+ = \{0, \dots, k\}$ (pointed at $0$), its canonical pointed morphisms and symmetric monoidal smash product, the category of $\mathbb{S}$-modules (reduced covariant functors $\Gamma^{\mathrm{op}} \to \mathsf{Set}_*$), sub-$\mathbb{S}$-modules, the sphere $\mathbb{S}$-module $\mathbb{S}$ with its pointed Yoneda bijection, and partial addition via coordinate projections and fold maps.

**Main declarations**

- `SegalGammaOp`, `SegalGammaOp.toPointedFunctor`, `SegalGammaOp.foldMap`, `SegalGammaOp.coordProj`, `SegalGammaOp.coordIncl`, `SegalGammaOp.smash`, `SegalGammaOp.smashMap`: Segal's category $\Gamma^{\mathrm{op}}$, full and faithful embedding into `Pointed`, fold and coordinate maps, and smash product with coherence isomorphisms.
- `SModule`, `SModule.Hom`, `SModule.prod`, `SubSModule`, `SModule.Hom.ker`, `SModule.Hom.range`: reduced pointed $\Gamma^{\mathrm{op}}$-sets ($\mathbb{S}$-modules), morphisms, products, sub-$\mathbb{S}$-modules, kernels, and images.
- `sphereSModule`, `sphereYonedaEquiv`, `SModule.IsPartialSum`: the sphere $\mathbb{S}$-module $\mathbb{S}(k_+) = k_+$, the pointed Yoneda bijection $\mathrm{Hom}_{\mathbb{S}}(\mathbb{S}, M) \simeq M(1_+)$, and the partial sum relation.

**Literature-linked results**

- *theorem, close match* — Simplicial/pointed set identities for coordinate inclusions, projections, fold maps, and smash pairs in Gamma^op. (3 declarations; Segal 1974; LYDAKIS 1999)

**Sources**: [Segal 1974](https://doi.org/10.1016/0040-9383(74)90022-6), *Categories and cohomology theories*; [LYDAKIS 1999](https://doi.org/10.1017/s0305004198003260), *Smash products and Γ-spaces*; [Connes & Consani 2015](https://doi.org/10.1016/j.jnt.2015.12.002), *Absolute algebra and Segal's Γ-rings*


### Eilenberg--MacLane $\Gamma$-Sets, $\mathbb{S}$-Algebras, and Norm Submodules

`PaperLib.AlgebraicTopology.SegalGammaSet.EilenbergMacLane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SegalGammaSet/EilenbergMacLane.lean) · 79 public theorems · 33 definitions · 1,096 lines

Building on Segal's category $\Gamma^{\mathrm{op}}$, $\mathbb{S}$-modules, internal hom enrichment, and $\mathbb{S}[\pm 1]$-modules, this module develops Segal's Eilenberg--MacLane functor $H$ on additive commutative monoids and additive commutative groups together with its product, shift, and full-faithfulness theorems. It then establishes $\mathbb{S}$-algebras (Segal $\Gamma$-rings) with canonical examples $\mathbb{S}$, $\mathbb{S}[\pm 1]$, and $HR$, and defines the $\ell^1$-norm sub-$\mathbb{S}[\pm 1]$-modules $\|HA\|_r \subseteq HA$ together with smash submultiplicativity.

**Main declarations**

- `emMapFun`, `emSModule`, `emSpmModule`, `emMap`, `emSpmMap`, `emProdIso`, `emSpmProdIso`, `emHomEquiv`, `emSpmHomEquiv`, `emShiftIso`, `emInternalHomObjEquiv`, `SubSpmModule.ofAddSubgroup`: Eilenberg--MacLane functor $H$, products/shifts, and full faithfulness.
- `SAlgebra`, `SAlgebra.Hom`, `IsCommSAlgebra`, `sphereSAlgebra`, `spmSAlgebra`, `emSAlgebra`, `spmToEmSAlgebraHom`: $\mathbb{S}$-algebras, $\mathbb{S}$, $\mathbb{S}[\pm 1]$, $HR$, and $\mathbb{S}[\pm 1] \longrightarrow HR$.
- `IsNormBounded`, `normSubSpmModule`, `normSubSpmModule_mono`, `normSubSpmModule_isPartialSum_iff`, `normSubSpmModule_int_eq_floor`, `IsNormBounded.emSAlgebra_mul_div`, `normMulToInternalHom`, `normMulToInternalSpmHom`: $\ell^1$-norm submodules $\|HA\|_r$ and smash submultiplicativity.

**Literature-linked results**

- *theorem, exact match* — Full faithfulness of the Eilenberg-Mac Lane embedding H on additive monoids/groups and commutative S-algebra structures. (7 declarations; Segal 1974; Connes & Consani 2015)

**Sources**: [Segal 1974](https://doi.org/10.1016/0040-9383(74)90022-6), *Categories and cohomology theories*; [Connes & Consani 2015](https://doi.org/10.1016/j.jnt.2015.12.002), *Absolute algebra and Segal's Γ-rings*; [Connes & Consani 2019](https://doi.org/10.21136/hs.2019.05), *Homological algebra in characteristic one*


### Pointed Monoid Smash Products, Level-$1$ Monoids, and Universe Lifts

`PaperLib.AlgebraicTopology.SegalGammaSet.MonoidSmash` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SegalGammaSet/MonoidSmash.lean) · 62 public theorems · 19 definitions · 973 lines

This module develops the $\Gamma^{\mathrm{op}}$ middle-four interchange coherence isomorphisms, the pointed smash product $M \wedge N$ of monoids with zero together with its coproduct universal property on commutative targets, the level-$1$ monoid with zero $A(1_+)$ of an $\mathbb{S}$-algebra, and universe lifts for $\mathbb{S}$-modules, $\mathbb{S}$-algebras, and the spherical monoid algebra $\mathbb{S}[\pm 1]$.

**Main declarations**

- `SegalGammaOp.smashLeftUnitor_mk_one`, `SegalGammaOp.smashRightUnitor_mk_one`, `SegalGammaOp.smashBraiding_mk_one`, `SegalGammaOp.smashAssociator_mk_one`, `SegalGammaOp.smashMiddleFour`, `SegalGammaOp.smashMiddleFour_naturality`: arity-$1$ coherence identities and the middle-four interchange isomorphism in $\Gamma^{\mathrm{op}}$.
- `SegalGammaSet.MonoidWithZeroSmash`, `SegalGammaSet.MonoidWithZeroSmash.smashMk`, `SegalGammaSet.MonoidWithZeroSmash.smashInl`, `SegalGammaSet.MonoidWithZeroSmash.smashInr`, `SegalGammaSet.MonoidWithZeroSmash.liftHom`, `SegalGammaSet.MonoidWithZeroSmash.liftHomEquiv`, `SegalGammaSet.MonoidWithZeroSmash.exists_nontrivial_smash`, `SegalGammaSet.MonoidWithZeroSmash.not_noZeroDivisors_smash_zmod_four`: pointed smash product $M \wedge N$ of monoids with zero, its coproduct universal property for commutative targets, and positive and negative `NoZeroDivisors` witnesses.
- `SAlgebra.Obj1`, `SAlgebra.commMonoidWithZeroObj1`, `SAlgebra.Hom.toObj1Hom`, `SegalGammaSet.emObj1Equiv`, `SModule.ulift`, `SAlgebra.ulift`, `SegalGammaSet.spmSAlgebraU`, `SegalGammaSet.isCommSAlgebra_spmSAlgebraU`, `SegalGammaSet.spmToEmSAlgebraHomU`, `SegalGammaSet.spmSAlgebraUEps`, `SegalGammaSet.spmToEmSAlgebraHomU_eps`: level-$1$ monoid with zero of an $\mathbb{S}$-algebra, universe lifts of $\mathbb{S}$-modules and $\mathbb{S}$-algebras, and the canonical morphism $\mathbb{S}[\pm 1] \longrightarrow HR$ in arbitrary universe $u$.

**Literature-linked results**

- *theorem, close match* — Coherence of Gamma^op middle-four interchange and coproduct universal property of pointed monoid smash. (3 declarations; LYDAKIS 1999; Connes & Consani 2015)

**Sources**: [LYDAKIS 1999](https://doi.org/10.1017/s0305004198003260), *Smash products and Γ-spaces*; [Connes & Consani 2015](https://doi.org/10.1016/j.jnt.2015.12.002), *Absolute algebra and Segal's Γ-rings*


### Limits, Quotients, Filtered Colimits, and Sheaves of Commutative $\mathbb{S}$-Algebras

`PaperLib.AlgebraicTopology.SegalGammaSet.SheafLimits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SegalGammaSet/SheafLimits.lean) · 18 public theorems · 23 definitions · 898 lines

This module develops categorical infrastructure for the category `CommSAlgebraOver K` of commutative $\mathbb{S}$-algebras over a fixed base $\mathbb{S}$-algebra $K$: the level-$k$ evaluation functors `CommSAlgebraOver.levelFunctor`, quotients by $\mathbb{S}$-algebra congruences, fiber products (pullbacks), equalizers and fixed subalgebras under sets of endomorphisms, levelwise sheaf detection on topological spaces, and explicit filtered colimits together with levelwise filtered-colimit detection.

**Main declarations**

- `SegalGammaSet.CommSAlgebraOver.levelFunctor`: level-$k$ evaluation functor $\mathrm{CommSAlgebraOver}\;K \to \mathsf{Type}\;u$.
- `SegalGammaSet.CommSAlgebraOver.quotient`, `SegalGammaSet.CommSAlgebraOver.quotientMkHom`, `SegalGammaSet.CommSAlgebraOver.quotientLift`, `SegalGammaSet.CommSAlgebraOver.quotientHomEquiv`: quotients of commutative $K$-algebras by $\mathbb{S}$-algebra congruences and their universal bijection.
- `SegalGammaSet.CommSAlgebraOver.pullback`, `SegalGammaSet.CommSAlgebraOver.pullbackFst`, `SegalGammaSet.CommSAlgebraOver.pullbackSnd`, `SegalGammaSet.CommSAlgebraOver.pullbackLift`, `SegalGammaSet.CommSAlgebraOver.isLimitPullbackCone`: levelwise fiber products in `SegalGammaSet.CommSAlgebraOver K` and their categorical limit cones.
- `SegalGammaSet.CommSAlgebraOver.equalizer`, `SegalGammaSet.CommSAlgebraOver.equalizerι`, `SegalGammaSet.CommSAlgebraOver.equalizerLift`, `SegalGammaSet.CommSAlgebraOver.isLimitEqualizerFork`, `SegalGammaSet.CommSAlgebraOver.fixedSubalgebra`, `SegalGammaSet.CommSAlgebraOver.fixedSubalgebraι`, `SegalGammaSet.CommSAlgebraOver.fixedSubalgebraLift`: equalizers and fixed subalgebras under arbitrary sets of endomorphisms.
- `SegalGammaSet.CommSAlgebraOver.isSheaf_of_forall_isSheaf_type`: sheaf detection criterion reducing `TopCat.Presheaf.IsSheaf F` to levelwise type-valued sheaf conditions.
- `SegalGammaSet.CommSAlgebraOver.filteredColimit`, `SegalGammaSet.CommSAlgebraOver.filteredColimitCocone`, `SegalGammaSet.CommSAlgebraOver.isColimitFilteredColimitCocone`, `SegalGammaSet.CommSAlgebraOver.isColimitOfIsFilteredForallType`: explicit filtered colimits and levelwise filtered-colimit detection in `SegalGammaSet.CommSAlgebraOver K`.

**Literature-linked results**

- *theorem, close match* — Levelwise sheaf detection and filtered colimit S-algebra structure in CAlg_K. (3 declarations; Connes & Consani 2015; Connes & Consani 2021)

**Sources**: [Connes & Consani 2015](https://doi.org/10.1016/j.jnt.2015.12.002), *Absolute algebra and Segal's Γ-rings*; [Connes & Consani 2021](https://doi.org/10.1016/j.aim.2021.107909), *On absolute algebraic geometry the affine case*


### Spherical Monoid Algebras, Hopf Coproducts, and Odd Frobenius Endomorphisms

`PaperLib.AlgebraicTopology.SegalGammaSet.SphericalAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SegalGammaSet/SphericalAlgebra.lean) · 58 public theorems · 34 definitions · 1,200 lines

This module develops spherical monoid $\mathbb{S}$-algebras $\mathbb{S}[M]$ and $\mathbb{S}[\pm 1][M]$ for monoids with zero $M$, their adjunction with the level-$1$ monoid functor $A \mapsto A(1_+)$, their compatibility with Lydakis--Day and relative tensor products, the canonical Hopf coproduct and pointwise convolution algebra structure on $\mathrm{Hom}_{\mathbb{S}[\pm 1]}(\mathbb{S}[\pm 1][M], A)$ (together with sharpness counterexamples), and odd Frobenius endomorphisms.

**Main declarations**

- `SegalGammaSet.SphericalElem`, `SegalGammaSet.sphericalSAlgebra`, `SegalGammaSet.isCommSAlgebra_sphericalSAlgebra`, `SegalGammaSet.sphericalObj1Equiv`, `SegalGammaSet.sphericalMap`, `SegalGammaSet.sphericalHomEquiv`, `SegalGammaSet.sphericalDayTensorIso`: spherical monoid $\mathbb{S}$-algebras $\mathbb{S}[M]$, their level-$1$ identification, left-adjoint universal property, and Lydakis--Day tensor compatibility $\mathbb{S}[M] \otimes_{\mathrm{Day}} \mathbb{S}[N] \cong \mathbb{S}[M \wedge N]$.
- `SegalGammaSet.spmBaseOver`, `SegalGammaSet.spmBaseOverInitialHom`, `SegalGammaSet.spmSphericalSAlgebra`, `SegalGammaSet.spmSphericalOver`, `SegalGammaSet.spmSphericalMap`, `SegalGammaSet.spmSphericalHomEquiv`, `SegalGammaSet.spmSphericalEmHomEquiv`, `SegalGammaSet.spmSphericalTensorIso`: initial base object $\mathbb{S}[\pm 1]$, spherical $\mathbb{S}[\pm 1]$-algebras $\mathbb{S}[\pm 1][M]$, universal property, Eilenberg--MacLane specialization, and relative tensor compatibility $\mathbb{S}[\pm 1][M] \otimes_{\mathbb{S}[\pm 1]} \mathbb{S}[\pm 1][N] \cong \mathbb{S}[\pm 1][M \wedge N]$.
- `SegalGammaSet.spmSphericalCoproduct`, `SegalGammaSet.spmPointConvMul`, `SegalGammaSet.spmPointConvOne`, `SegalGammaSet.spmPointConvInv`, `SegalGammaSet.spmPointConvCommSemigroup`, `SegalGammaSet.spmPointConvCommMonoid`, `SegalGammaSet.spmPointConvCommGroup`, `SegalGammaSet.not_exists_twoSided_id_zmodTwoProd`, `SegalGammaSet.not_exists_twoSided_id_punit`: diagonal Hopf coproduct, pointwise convolution commutative semigroup/monoid/group structures on morphism sets, and sharpness counterexamples.
- `SegalGammaSet.spmSphericalFrobenius`, `SegalGammaSet.spmSphericalFrobenius_one`, `SegalGammaSet.spmSphericalFrobenius_mul`, `SegalGammaSet.not_exists_sq_spmSAlgebraU_endomorphism`: odd Frobenius endomorphisms $x \mapsto x^n$ and even-exponent obstruction witness.

**Literature-linked results**

- *theorem, exact match* — Monoidal/Hopf algebra compatibility and odd Frobenius multiplicativity for spherical monoid algebras. (5 declarations; Connes & Consani 2015; Connes & Consani 2021)

**Sources**: [Connes & Consani 2015](https://doi.org/10.1016/j.jnt.2015.12.002), *Absolute algebra and Segal's Γ-rings*; [Connes & Consani 2021](https://doi.org/10.1016/j.aim.2021.107909), *On absolute algebraic geometry the affine case*


### Subset-Sum $\mathbb{S}$-Modules, Tolerance Spaces, and $\mathbb{S}$-Dimension

`PaperLib.AlgebraicTopology.SegalGammaSet.ToleranceModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SegalGammaSet/ToleranceModule.lean) · 62 public theorems · 25 definitions · 913 lines

Develops subset-sum sub-$\mathbb{S}$-modules $(HA)_X \subseteq HA$, the unit-ball $\mathbb{S}$-algebra $\|HR\|_1$ and its action on $(H\mathbb{R})_{[-r, r]}$, the categories of tolerance spaces $\mathcal{T}$, pointed tolerance spaces $\mathcal{T}_*$, and tolerant $\mathbb{S}$-modules $\Gamma\mathcal{T}_*$, metric tolerant $\mathbb{S}$-modules, and the $\mathbb{S}$-dimension $\dim_{\mathbb{S}}(E)$ with isomorphism and pullback invariance.

**Public declarations** (extracted from source; the module docstring lists none)

`IsSubsetSumIn`, `isSubsetSumIn_emMapFun`, `subsetSumSubSModule`, `subsetSumSModule`, `subsetSumObjOneEquiv`, `subsetSumSubSpmModule`, `subsetSumSModule_isPartialSum_iff`, `mem_subsetSumSubSModule_real_Icc_iff`, `normOneSAlgebra`, `normRealOneSAlgebra`, `SAlgebraModule`, `mul_real_Icc_mem`, `normRealOneActRealIcc`, `ToleranceSpace`, `ToleranceSpace.Hom`, `PointedToleranceSpace`, `PointedToleranceSpace.Hom`, `GammaTolerance`, `Rel`, `levelSpace`, `Hom`, `diagGammaTolerance`, `metricTolerantModule`, `IsSGeneratingFamily`, `IsSGeneratingSet`, `exists_isSGeneratingSet_iff`, `IsSGeneratingSubset`, `isSGeneratingSubset_finite_iff`, `HasSGeneratingDim`, `sDim`, `le_sDim_iff`, `sDim_le_coe_iff`, `sDim_eq_coe_iff`, `sDim_zero_iff`, `sDim_diag_zero_iff`, `sDim_eq_sInf_set_encard`, `sDim_eq_of_iso`, `pullbackGammaTolerance`, `hasSGeneratingDim_of_pullback`, `hasSGeneratingDim_pullback_iff` …

**Literature-linked results**

- *theorem, exact match* — Unit-ball module characterization on [-r, r] and isomorphism invariance of S-dimension. (4 declarations; Connes & Consani 2023; Connes & Consani 2019)

**Sources**: [Connes & Consani 2019](https://doi.org/10.21136/hs.2019.05), *Homological algebra in characteristic one*; [Connes & Consani 2023](https://doi.org/10.1016/j.bulsci.2023.103293), *Riemann-Roch for SpecZ‾*; [Connes & Consani 2015](https://doi.org/10.1016/j.jnt.2015.12.002), *Absolute algebra and Segal's Γ-rings*


