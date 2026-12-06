# Noncommutative Geometry

Area `PaperLib.RingTheory.NoncommutativeGeometry` of DeepMind's PaperLib: 10 modules, 695 public theorems, 186 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Abelianization` | 88 | Commutator Ideals, Cyclic Quotients, and Commutative Abelianization |
| `DoubleDerivation` | 84 | Double Derivations and Induced Vector Fields on Representation Schemes |
| `DoublePoisson` | 108 | Van den Bergh Double Brackets, Double Poisson Algebras, and Tensor Algebras |
| `FoxCoaction` | 44 | Hopf Shears, Fox Coaction Maps, Quasi-Derivations, and Necklace Cobrackets |
| `FoxPairing` | 104 | Fox Derivatives, Fox Pairings, Hochschild 2-Cocycles, and Hopf Double Brackets |
| `KaroubiOneForms` | 23 | Bimodule Commutators, Karoubi Differentials, and Kähler Comparison |
| `QuasiFree` | 69 | Cuntz–Quillen Quasi-Free Algebras and Associative Infinitesimal Lifting |
| `RelativeOneForms` | 65 | Enveloping Multiplication and Relative Universal One-Forms |
| `RepPoisson` | 46 | Representation-Space Biderivations and Van den Bergh Poisson Brackets |
| `RepresentationFunctor` | 64 | Affine Representation Schemes and Universal Matrix Coordinate Algebras |

### Commutator Ideals, Cyclic Quotients, and Commutative Abelianization

`PaperLib.RingTheory.NoncommutativeGeometry.Abelianization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NoncommutativeGeometry/Abelianization.lean) · 88 public theorems · 16 definitions · 924 lines

This module develops the two-sided commutator ideal `TwoSidedIdeal.commutator A` of a (not necessarily unital or associative) ring `A`, the semiring-congruence commutative abelianization `Ring.Abelianization A` of an associative unital semiring `A`, its comparison with the cyclic quotient `TauCeti.cyclicQuotient R A = A ⧸ TauCeti.commutatorSubmodule R A`, the abelianization isomorphism for free associative algebras, and the matrix trace versus commutator ideal dichotomy.

**Main declarations**

- `TwoSidedIdeal.commutator`, `TwoSidedIdeal.mul_sub_mul_mem_commutator`, `TwoSidedIdeal.map_mem_commutator`, `TwoSidedIdeal.commutator_eq_bot_iff_mul_comm`, `TwoSidedIdeal.commutator_le_ker_of_commRing`, `TwoSidedIdeal.commutatorSubmodule_le_commutator`: two-sided commutator ideal and comparison with `TauCeti.commutatorSubmodule`.
- `Ring.CommutatorRel`, `Ring.Abelianization`, `Ring.Abelianization.mk`, `Ring.Abelianization.mkAlgHom`, `Ring.Abelianization.liftEquiv`, `Ring.Abelianization.liftAlgEquiv`, `Ring.Abelianization.map`, `Ring.Abelianization.mapAlgHom`, `Ring.Abelianization.algEquivOfAlgEquiv`: commutative abelianization of semirings and algebras, its universal property, and functoriality.
- `Ring.Abelianization.ker_mk`, `Ring.Abelianization.quotientCommutatorEquiv`, `Ring.Abelianization.quotientCommutatorAlgEquiv`: identification of `Ring.Abelianization A` with `A ⧸ (TwoSidedIdeal.commutator A).asIdeal` over associative unital rings.
- `TauCeti.cyclicQuotientToAbelianization`, `TauCeti.cyclicQuotientToAbelianization_surjective`: canonical surjective `R`-linear map `TauCeti.cyclicQuotient R A →ₗ[R] Ring.Abelianization A`.
- `FreeAlgebra.abelianizationAlgEquiv`, `FreeAlgebra.abelianizationAlgEquiv_unique`: canonical `R`-algebra isomorphism `Ring.Abelianization (FreeAlgebra R X) ≃ₐ[R] MvPolynomial X R`.
- `TwoSidedIdeal.commutator_matrix_eq_top`, `Ring.Abelianization.subsingleton_matrix`, `TwoSidedIdeal.coe_commutatorSubmodule_matrix_ssubset_commutator`, `TauCeti.not_injective_cyclicQuotientToAbelianization_matrix`: matrix trace versus commutator ideal dichotomy and strict cyclic-to-abelianization kernel witnesses (reusing `Matrix.commutatorSubmodule_eq_ker_traceLinearMap` and `Matrix.cyclicQuotientTraceEquiv` from `PaperLib.Algebra.Algebra.CyclicQuotient`).

**Literature-linked results**

- *theorem, close match* — Universal property and quotient-ideal identification `A ⧸ [A, A]` of `Ring.Abelianization`, isomorphism `Ring.Abelianization (FreeAlgebra R X) ≃ₐ[R] MvPolynomial X R`, and the matrix trace versus two-sided commutator ideal dichotomy. (88 declarations; Loday 1998; Lam 2001; Crawley-Boevey, Etingof & Ginzburg 2006; Procesi 1976)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Aljadeff, Giambruno, Procesi & Regev 2020](https://doi.org/10.1090/coll/066), *Rings with Polynomial Identities and Finite Dimensional Representations of Algebras*; [Crawley-Boevey, Etingof & Ginzburg 2006](https://doi.org/10.1016/j.aim.2006.05.004), *Noncommutative geometry and quiver algebras*; [Procesi 1976](https://doi.org/10.1016/0001-8708(76)90027-x), *The invariant theory of n × n matrices*


### Double Derivations and Induced Vector Fields on Representation Schemes

`PaperLib.RingTheory.NoncommutativeGeometry.DoubleDerivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NoncommutativeGeometry/DoubleDerivation.lean) · 84 public theorems · 15 definitions · 1,003 lines

For an associative unital `R`-algebra `A`, the module of `A`-valued derivations `Der_R(A, A)` carries only a `Z(A)`-module structure and collapses free noncommutative directions. Following Crawley-Boevey–Etingof–Ginzburg and Van den Bergh, replacing the coefficient bimodule `A` by the free rank-one bimodule `A ⊗[R] A` yields the `R`-central `A`-bimodule of double derivations `DoubleDerivation R A`, which represents the enveloping-algebra dual of `RelativeOneForms R A` and induces algebraic vector fields uniformly on the representation coordinate algebras `Algebra.RepCoordRing R n A` for every finite matrix index type `n`.

**Main declarations**

- `TauCeti.outerLeftMul`, `TauCeti.outerRightMul`, `TauCeti.innerLeftMul`, and `TauCeti.innerRightMul`: the four commuting outer and inner `R`-linear `A`-actions on `A ⊗[R] A`.
- `TauCeti.DoubleDerivation`: double derivations `A → A ⊗[R] A` satisfying `Θ 1 = 0` and the outer Leibniz rule `Θ (a * b) = outerLeftMul R A a (Θ b) + outerRightMul R A b (Θ a)`, equipped with their inner `R`-central `A`-bimodule structure (`DoubleDerivation.instModuleLeft`, `DoubleDerivation.instModuleRight`).
- `TauCeti.DoubleDerivation.equivBimoduleDerivationEnveloping` and `TauCeti.DoubleDerivation.equivRelativeOneFormsDual`: `R`-linear identifications of `DoubleDerivation R A` with `BimoduleDerivation R A (EnvelopingBimodule R A (A ⊗[R] Aᵐᵒᵖ))` and `RelativeOneForms R A →ₗ[A ⊗[R] Aᵐᵒᵖ] (A ⊗[R] Aᵐᵒᵖ)`.
- `TauCeti.DoubleDerivation.canonical` and `TauCeti.DoubleDerivation.inner`: the canonical double derivation `a ↦ 1 ⊗ₜ a - a ⊗ₜ 1` and inner double derivations `z ↦ (a ↦ a •_out z - z •_out a)`.
- `TauCeti.DoubleDerivation.freeAlgebraEquiv` and `TauCeti.DoubleDerivation.partialDeriv`: generator evaluation on `FreeAlgebra R X` and the partial double derivations (free difference quotients).
- `TauCeti.DoubleDerivation.repMatrixMul` and `TauCeti.DoubleDerivation.toRepDerivation`: the `R`-linear tangent map sending double derivations to vector fields on `Algebra.RepCoordRing R n A`.

**Literature-linked results**

- *theorem, exact match* — Duality of `DoubleDerivation R A` with `RelativeOneForms R A`, free-algebra generator evaluation and partial difference-quotient laws, and coordinate formulas for induced vector fields on `RepCoordRing R n A`. (84 declarations; Crawley-Boevey, Etingof & Ginzburg 2006; Van den Bergh 2008)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Rosenberg 1995](https://doi.org/10.1007/978-94-015-8430-2), *Noncommutative Algebraic Geometry and Representations of Quantized Algebras*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Crawley-Boevey, Etingof & Ginzburg 2006](https://doi.org/10.1016/j.aim.2006.05.004), *Noncommutative geometry and quiver algebras*; [Van den Bergh 2008](https://doi.org/10.1090/s0002-9947-08-04518-2), *Double Poisson algebras*


### Van den Bergh Double Brackets, Double Poisson Algebras, and Tensor Algebras

`PaperLib.RingTheory.NoncommutativeGeometry.DoublePoisson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NoncommutativeGeometry/DoublePoisson.lean) · 108 public theorems · 32 definitions · 1,424 lines

Following Van den Bergh's theory of double Poisson algebras, a double bracket on an associative unital `R`-algebra `A` is an `R`-bilinear map `B : A →ₗ[R] A →ₗ[R] (A ⊗[R] A)` satisfying skew-symmetry `B b a = -algTensorSwap R A (B a b)` and the outer `A`-bimodule Leibniz rule in the second argument (equivalently, each `B a` is a `TauCeti.DoubleDerivation R A`). Postcomposing with multiplication `LinearMap.mul' R A` produces the associated single bracket `singleBracket B` (`{a, b} = μ({{a, b}})`), which is an associative derivation in the second argument and vanishes on `commutatorSubmodule R A` in the first argument, descending canonically to an action `cyclicAction` and a skew-symmetric bracket `cyclicBracket` on `cyclicQuotient R A = A / [A, A]`.

**Main declarations**

- `TauCeti.algTensorSwap`, `TauCeti.tensorCycle3`, `TauCeti.tripleOuterLeftMul`, `TauCeti.tripleOuterRightMul`, and `TauCeti.tripleMul`: tensor permutation, cyclic shift, outer bimodule actions, and triple multiplication on `A ⊗[R] A` and `(A ⊗[R] A) ⊗[R] A`.
- `TauCeti.IsDoubleBracket`: Van den Bergh double bracket predicate with automatic `map_one_right`, `map_one_left`, `leibniz_left`, `toDoubleDerivation`, and `toDoubleDerivationBimoduleDerivation`.
- `TauCeti.singleBracket`, `TauCeti.IsDoubleBracket.singleBracketBimoduleDerivation`, `TauCeti.IsDoubleBracket.singleBracketDerivation`, `TauCeti.IsDoubleBracket.cyclicAction`, `TauCeti.IsDoubleBracket.cyclicActionBimoduleDerivation`, `TauCeti.IsDoubleBracket.cyclicActionDerivation`, and `TauCeti.IsDoubleBracket.cyclicBracket`: associated single bracket, derivation lifts, commutator vanishing, and cyclic quotient descent.
- `TauCeti.doubleBracketLeft`, `TauCeti.doubleTripleBracket`, and `TauCeti.IsDoublePoissonBracket`: left extension, cyclic triple bracket (with Van den Bergh's outer derivation property and `tripleMul_doubleTripleBracket_sub`), double Poisson predicate, and Van den Bergh's induced Loday–Leibniz and Jacobi identities.
- `TauCeti.BimoduleDerivation.tensorAlgebraEquiv` and `TauCeti.DoubleDerivation.tensorAlgebraEquiv`: generator-evaluation isomorphisms on `TensorAlgebra R V`.
- `TauCeti.tensorDoubleBracket`: explicit double bracket on `TensorAlgebra R V` induced by `ω : V →ₗ[R] V →ₗ[R] R`, with `isDoubleBracket_tensorDoubleBracket_iff`, `isDoublePoissonBracket_tensorDoubleBracket_iff`, `tensorDoubleBracket_listProd_ι`, `tensorSingleBracket_listProd_ι`, and `tensorDoubleBracket_listProd_listProd`.
- `TauCeti.symplecticForm2`, `TauCeti.symmetricForm2`, and `TauCeti.quadraticDoubleBracket`: nontrivial witnesses separating `IsDoublePoissonBracket`, `IsDoubleBracket`, and non-double brackets over `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Outer derivation properties of the cyclic triple bracket, Van den Bergh's Loday–Leibniz and cyclic-quotient Jacobi theorems for double Poisson brackets, and classification of linear double Poisson brackets on tensor algebras. (108 declarations; Van den Bergh 2008; Crawley-Boevey, Etingof & Ginzburg 2006; Bocklandt & Le Bruyn 2002)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Rosenberg 1995](https://doi.org/10.1007/978-94-015-8430-2), *Noncommutative Algebraic Geometry and Representations of Quantized Algebras*; [Van den Bergh 2008](https://doi.org/10.1090/s0002-9947-08-04518-2), *Double Poisson algebras*; [Crawley-Boevey, Etingof & Ginzburg 2006](https://doi.org/10.1016/j.aim.2006.05.004), *Noncommutative geometry and quiver algebras*; [Bocklandt & Le Bruyn 2002](https://doi.org/10.1007/s002090100366), *Necklace Lie algebras and noncommutative symplectic geometry*


### Hopf Shears, Fox Coaction Maps, Quasi-Derivations, and Necklace Cobrackets

`PaperLib.RingTheory.NoncommutativeGeometry.FoxCoaction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NoncommutativeGeometry/FoxCoaction.lean) · 44 public theorems · 18 definitions · 855 lines

For an associative unital algebra, bialgebra, or Hopf algebra `A` over a commutative ring `R`, this module develops the Hopf shear automorphisms `hopfAlpha` and `hopfBeta`, coaction maps `IsCoactionMap` and quasi-derivations `IsQuasiDerivation` with respect to double brackets and Fox pairings, the reduced coaction `reducedCoaction`, the Massuyeau lift `coactionOfQuasiDeriv` from quasi-derivations to coaction maps on involutive Hopf algebras, the descended skew-symmetric necklace cobracket `necklaceCobracket` and `quasiDerivNecklaceCobracket` on `cyclicQuotient R A`, and the conversion of right and left Fox derivatives into `DoubleDerivation`s.

**Main declarations**

- `TauCeti.hopfAlpha`, `TauCeti.hopfBeta`: Hopf shear automorphisms on `A ⊗[R] A` with explicit inverse and Sweedler-sum formulas.
- `TauCeti.IsCoactionMap`, `TauCeti.IsQuasiDerivation`: coaction maps with respect to a bilinear map `B : A →ₗ[R] A →ₗ[R] (A ⊗[R] A)` and quasi-derivations with respect to `ρ : A →ₗ[R] A →ₗ[R] A`.
- `TauCeti.cyclicCounit`, `TauCeti.reducedCoaction`, `TauCeti.isQuasiDerivation_reducedCoaction`, `TauCeti.counitLeftTensor_eq_of_isCoactionMap`: cyclic counit descent and reduction of coaction maps to quasi-derivations.
- `TauCeti.quasiDerivLift`, `TauCeti.coactionOfQuasiDeriv`, `TauCeti.reducedCoaction_coactionOfQuasiDeriv`, `TauCeti.isCoactionMap_coactionOfQuasiDeriv`: Massuyeau lift from quasi-derivations to coaction maps for `foxDoubleBracket R ρ`.
- `TauCeti.coactionCyclicAlt`, `TauCeti.commutatorSubmodule_le_ker_coactionCyclicAlt`, `TauCeti.necklaceCobracket`, `TauCeti.necklaceCobracket_skew`, `TauCeti.quasiDerivNecklaceCobracket`, `TauCeti.quasiDerivNecklaceCobracket_mk`, `TauCeti.quasiDerivNecklaceCobracket_skew`: general necklace cobracket on `cyclicQuotient R A` descended from coaction maps with skew-symmetric brackets and its explicit specialization to quasi-derivations.
- `TauCeti.doubleDerivOfRightFox`, `TauCeti.doubleDerivOfLeftFox`: double derivations induced by right Fox derivatives on arbitrary Hopf algebras and left Fox derivatives on cocommutative Hopf algebras.
- `TauCeti.laurentQuasiDeriv`, `TauCeti.laurentEulerDeriv`: nontrivial positive and negative witnesses on `MonoidAlgebra ℤ (Multiplicative ℤ)` for quasi-derivations, coaction maps, necklace cobrackets, and Fox-to-double-derivation maps.

**Literature-linked results**

- *theorem, close match* — Invertibility and Sweedler formulas for Hopf shears, correspondence between quasi-derivations and coaction maps on involutive Hopf algebras, skew-symmetry of induced necklace cobrackets on cyclic quotients, and double-derivation Leibniz identities for Fox derivatives. (44 declarations; Massuyeau & Turaev 2012; Van den Bergh 2008; Fox 1953; Montgomery 1993)

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Massuyeau & Turaev 2012](https://doi.org/10.1093/imrn/rns215), *Quasi-Poisson Structures on Representation Spaces of Surfaces*; [Van den Bergh 2008](https://doi.org/10.1090/s0002-9947-08-04518-2), *Double Poisson algebras*; [Fox 1953](https://doi.org/10.2307/1969736), *Free Differential Calculus. I: Derivation in the Free Group Ring*


### Fox Derivatives, Fox Pairings, Hochschild 2-Cocycles, and Hopf Double Brackets

`PaperLib.RingTheory.NoncommutativeGeometry.FoxPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NoncommutativeGeometry/FoxPairing.lean) · 104 public theorems · 27 definitions · 1,464 lines

For an associative unital bialgebra or Hopf algebra `A` over a commutative ring `R`, this module develops the Massuyeau–Turaev theory of left and right Fox derivatives, Fox pairings, their antipode transposes, inner and partial-inner Fox pairings, the associated Hochschild 2-cocycle and square-zero extension algebra `FoxPairingExt`, the induced Van den Bergh double bracket `foxDoubleBracket` and single bracket `foxBracket` on involutive Hopf algebras, and vanishing of the single and cyclic brackets for inner and partial-inner Fox pairings.

**Main declarations**

- `TauCeti.sum_outerLeftMul_antipode_rTensor_comul_mul`, `TauCeti.sum_innerRightMul_antipode_rTensor_comul_mul`, `TauCeti.sum_cocomm_innerRightMul_antipode_rTensor_comul_mul`, `TauCeti.sum_counit_outerLeftMul`, `TauCeti.sum_counit_outerRightMul`, `TauCeti.sum_counit_innerRightMul`: Hopf-tensor contraction identities for outer and inner `A`-bimodule actions.
- `TauCeti.IsLeftFoxDeriv`, `TauCeti.IsRightFoxDeriv`: left and right Fox derivatives.
- `TauCeti.IsFoxPairing`, `TauCeti.innerFoxPairing`, `TauCeti.leftPartialInnerFoxPairing`, `TauCeti.rightPartialInnerFoxPairing`, `TauCeti.foxPairingTranspose`, `TauCeti.IsSkewFoxPairing`: Fox pairings, inner and partial-inner Fox pairings, antipode transpose, and skew-symmetry.
- `TauCeti.foxPairingBimoduleLeft`, `TauCeti.foxPairingBimoduleRight`, `TauCeti.foxPairingCocycle`, `TauCeti.foxPairingCocycle_cocycle`, `TauCeti.FoxPairingExt`: Hochschild 2-cocycle and square-zero extension algebra (`fstAlgHom`, `inr`).
- `TauCeti.counitLeftTensor`, `TauCeti.foxDoubleBracket`, `TauCeti.foxBracket`, `TauCeti.counit_lTensor_foxDoubleBracket`, `TauCeti.foxDoubleBracket_leibniz_right`, `TauCeti.foxDoubleBracket_leibniz_left`, `TauCeti.isDoubleBracket_foxDoubleBracket`, `TauCeti.foxDoubleBracket_innerFoxPairing`, `TauCeti.foxBracket_innerFoxPairing`, `TauCeti.mkQ_foxBracket_innerFoxPairing`, `TauCeti.foxDoubleBracket_leftPartialInnerFoxPairing`, `TauCeti.foxBracket_leftPartialInnerFoxPairing_mem_commutator`, `TauCeti.mkQ_foxBracket_leftPartialInnerFoxPairing`, `TauCeti.foxDoubleBracket_rightPartialInnerFoxPairing`, `TauCeti.foxBracket_rightPartialInnerFoxPairing`, `TauCeti.mkQ_foxBracket_rightPartialInnerFoxPairing`: Massuyeau–Turaev double bracket, single bracket, and cyclic quotient vanishing theorems.
- `TauCeti.laurentAugFoxDeriv`, `TauCeti.laurentSkewInnerFoxPairing`: nontrivial positive, separation, and negative witnesses on `MonoidAlgebra ℤ (Multiplicative ℤ)`.

**Literature-linked results**

- *theorem, close match* — Hochschild 2-cocycle identity for Fox pairings, Massuyeau–Turaev theorem that skew-symmetric Fox pairings on involutive Hopf algebras induce Van den Bergh double brackets, and vanishing of single/cyclic brackets for inner and partial-inner Fox pairings. (104 declarations; Massuyeau & Turaev 2012; Fox 1953; Van den Bergh 2008; Weibel 1994)

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Fox 1953](https://doi.org/10.2307/1969736), *Free Differential Calculus. I: Derivation in the Free Group Ring*; [Massuyeau & Turaev 2012](https://doi.org/10.1093/imrn/rns215), *Quasi-Poisson Structures on Representation Spaces of Surfaces*; [Van den Bergh 2008](https://doi.org/10.1090/s0002-9947-08-04518-2), *Double Poisson algebras*


### Bimodule Commutators, Karoubi Differentials, and Kähler Comparison

`PaperLib.RingTheory.NoncommutativeGeometry.KaroubiOneForms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NoncommutativeGeometry/KaroubiOneForms.lean) · 23 public theorems · 13 definitions · 512 lines

For an associative unital `R`-algebra `A`, this module defines the bimodule commutator submodule `bimoduleCommutator R A M` of an `R`-central `A`-bimodule `M`, constructs Karoubi's noncommutative de Rham module of one-forms `KaroubiOneForms R A` as the coinvariant quotient of `RelativeOneForms R A` together with Karoubi's cyclic differential `karoubiDifferential R A` on `cyclicQuotient R A`, and establishes the canonical `A`-linear comparison isomorphism `karoubiOneFormsEquivKaehler R A : KaroubiOneForms R A ≃ₗ[A] Ω[A⁄R]` when `A` is commutative.

**Main declarations**

- `TauCeti.bimoduleCommutator`: the `R`-submodule `[A, M]_R ⊆ M` spanned by elementary bimodule commutators `a • m - op a • m`.
- `TauCeti.KaroubiOneForms`, `TauCeti.KaroubiOneForms.mk`, and `TauCeti.KaroubiOneForms.lift`: Karoubi's noncommutative de Rham one-forms `DR¹_{A/R}`, the coinvariant projection, and its universal property.
- `TauCeti.karoubiDifferential`: Karoubi's cyclic differential `cyclicQuotient R A →ₗ[R] KaroubiOneForms R A` descended from `KaroubiOneForms.mk R A ∘ RelativeOneForms.derivation R A`.
- `TauCeti.bimoduleCommutatorEnveloping`, `TauCeti.KaroubiOneForms.instModuleComm`, and `TauCeti.karoubiOneFormsEquivKaehler`: enveloping-submodule stability, canonical `A`-module structure, and the `A`-linear comparison isomorphism `KaroubiOneForms R A ≃ₗ[A] Ω[A⁄R]` for commutative `A`.

**Literature-linked results**

- *theorem, exact match* — Universal coinvariant property of `KaroubiOneForms R A`, descent of the universal derivation to `cyclicQuotient R A`, and canonical `A`-linear isomorphism `KaroubiOneForms R A ≃ₗ[A] Ω[A⁄R]` for commutative `A`. (23 declarations; Karoubi 1987; Loday 1998; Cuntz & Quillen 1995)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Karoubi 1987](https://openalex.org/W2039796501), *Homologie cyclique et K-théorie*; [Cuntz & Quillen 1995](https://doi.org/10.1090/s0894-0347-1995-1303029-0), *Algebra extensions and nonsingularity*


### Cuntz–Quillen Quasi-Free Algebras and Associative Infinitesimal Lifting

`PaperLib.RingTheory.NoncommutativeGeometry.QuasiFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NoncommutativeGeometry/QuasiFree.lean) · 69 public theorems · 19 definitions · 1,011 lines

Cuntz–Quillen *quasi-free* (associatively formally smooth) unital `R`-algebras: two-sided ideal products/powers and quotient `AlgHom`s; `Algebra.IsQuasiFree` with universe-polymorphic square-zero, nilpotent, and presentation characterizations; `TauCeti.PullbackBimodule` and `BimoduleDerivation` equivalences with `TrivSqZeroExt` lifts; square-zero idempotent lifting and `IsIdempotentElem` corner `AlgHom`s; permanence properties; and the Heisenberg obstruction for `MvPolynomial σ R`.

**Main declarations**

- `TwoSidedIdeal.asIdeal_ker`, `TwoSidedIdeal.pow_zero_eq_top`, `TwoSidedIdeal.map_mem_pow_of_mapsTo`, `TwoSidedIdeal.pow_eq_span_list_prod`, `TwoSidedIdeal.sq_eq_bot_iff`, `TwoSidedIdeal.isNilpotent_iff_asIdeal`, `TwoSidedIdeal.isNilpotent_iff`, `TwoSidedIdeal.Quotient.mkAlgHom`, `TwoSidedIdeal.Quotient.ker_mkAlgHom`, `TwoSidedIdeal.Quotient.liftAlgHom`, `TwoSidedIdeal.Quotient.factorAlgHom`, `AlgHom.twoSidedKerSquareLift`.
- `Algebra.freePresentation`, `Algebra.freePresentationKer`, `Algebra.freeSquareZeroPresentation`, `Algebra.IsQuasiFree`, `Algebra.IsQuasiFree.exists_lift`, `Algebra.IsQuasiFree.lift`, `Algebra.IsQuasiFree.iff_lifting`, `Algebra.IsQuasiFree.iff_lifting_elem`, `Algebra.IsQuasiFree.exists_lift_of_isNilpotent`, `Algebra.IsQuasiFree.iff_exists_section_of_surjective`.
- `TauCeti.PullbackBimodule`, `TauCeti.PullbackBimodule.of`, `TauCeti.BimoduleDerivation.trivSqZeroExtLiftEquiv`, `TauCeti.BimoduleDerivation.trivSqZeroExtSectionEquiv`.
- `isIdempotentElem_three_mul_sq_sub_two_mul_cube`, `isIdempotentElem_lift_of_ker_sq_eq_bot`, `exists_isIdempotentElem_lift_of_ker_sq_eq_bot`, `IsIdempotentElem.cornerAlgHom`, `IsIdempotentElem.ker_cornerAlgHom_sq_eq_bot`, `IsIdempotentElem.algHomOfMapOne`, `IsIdempotentElem.prodCornerAlgHom`, `Algebra.isQuasiFree_mvPolynomial_iff`, `Algebra.isQuasiFree_int_mvPolynomial_fin_one`, `Algebra.not_isQuasiFree_int_mvPolynomial_fin_two`.

**Literature-linked results**

- *theorem, close match* — Equivalence of square-zero, nilpotent, and split-surjection lifting criteria for `Algebra.IsQuasiFree`, bijection between `TrivSqZeroExt` lifts and `BimoduleDerivation`s, permanence under free/tensor/retract/product constructions, and Heisenberg obstruction showing `MvPolynomial σ R` is quasi-free iff `Subsingleton σ` (over nontrivial `R`). (69 declarations; Cuntz & Quillen 1995; Loday 1998; Crawley-Boevey, Etingof & Ginzburg 2006)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Rosenberg 1995](https://doi.org/10.1007/978-94-015-8430-2), *Noncommutative Algebraic Geometry and Representations of Quantized Algebras*; [Cuntz & Quillen 1995](https://doi.org/10.1090/s0894-0347-1995-1303029-0), *Algebra extensions and nonsingularity*; [Crawley-Boevey, Etingof & Ginzburg 2006](https://doi.org/10.1016/j.aim.2006.05.004), *Noncommutative geometry and quiver algebras*


### Enveloping Multiplication and Relative Universal One-Forms

`PaperLib.RingTheory.NoncommutativeGeometry.RelativeOneForms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NoncommutativeGeometry/RelativeOneForms.lean) · 65 public theorems · 20 definitions · 1,028 lines

For an associative unital `R`-algebra `A` with enveloping algebra `A ⊗[R] Aᵐᵒᵖ`, this module constructs the bimodule of relative universal one-forms `RelativeOneForms R A` as the kernel left ideal of `envelopingMul R A`, establishes the split fundamental exact sequence and universal property representing associative bimodule derivations `BimoduleDerivation R A M`, and computes the free `(F ⊗[R] Fᵐᵒᵖ)`-basis of `RelativeOneForms R F` for `F = FreeAlgebra R X`.

**Main declarations**

- `TauCeti.EnvelopingBimodule` and `TauCeti.BimoduleEnveloping`: type synonyms bridging left `(A ⊗[R] Aᵐᵒᵖ)`-modules and `R`-central `A`-bimodules without typeclass diamonds.
- `TauCeti.envelopingMul`, `TauCeti.envelopingSection`, and `TauCeti.tensorEquivEnveloping`: enveloping multiplication, its left `A`-linear section `a ↦ a ⊗ₜ 1`, and tensor transposition `(A ⊗[R] A) ≃ₗ[R] (A ⊗[R] Aᵐᵒᵖ)`.
- `TauCeti.RelativeOneForms`, `TauCeti.RelativeOneForms.derivation`, `TauCeti.RelativeOneForms.retraction`, `TauCeti.RelativeOneForms.liftEquiv`, and `TauCeti.RelativeOneForms.bimoduleLiftEquiv`: relative universal one-forms, the universal derivation, the fundamental left `A`-linear retraction, and the universal property equivalences.
- `TauCeti.BimoduleDerivation.freeAlgebraEquiv` and `TauCeti.RelativeOneForms.freeAlgebraBasis`: generator evaluation for derivations on `FreeAlgebra R X` and the free enveloping basis of `RelativeOneForms R (FreeAlgebra R X)`.

**Literature-linked results**

- *theorem, exact match* — Split fundamental exact sequence `0 → Ω¹_{A/R} → A ⊗_R Aᵐᵒᵖ → A → 0`, universal property corepresenting `BimoduleDerivation R A M`, and freeness/projectivity of `RelativeOneForms R (FreeAlgebra R X)` over the enveloping algebra. (65 declarations; Cuntz & Quillen 1995; Loday 1998)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Cuntz & Quillen 1995](https://doi.org/10.1090/s0894-0347-1995-1303029-0), *Algebra extensions and nonsingularity*


### Representation-Space Biderivations and Van den Bergh Poisson Brackets

`PaperLib.RingTheory.NoncommutativeGeometry.RepPoisson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NoncommutativeGeometry/RepPoisson.lean) · 46 public theorems · 12 definitions · 934 lines

Following Van den Bergh's noncommutative Poisson geometry, any `R`-bilinear map `B : A →ₗ[R] A →ₗ[R] (A ⊗[R] A)` on an associative unital `R`-algebra `A` that satisfies the outer `A`-bimodule Leibniz rule in its second argument and the inner `A`-bimodule Leibniz rule in its first argument (`IsDoubleBiderivation B`) induces a canonical `R`-bilinear biderivation `hB.repBracket` on the universal matrix representation coordinate algebra `Algebra.RepCoordRing R n A` for every finite matrix index type `n`. On coordinate generators `x_{ij}(a) = Algebra.RepCoordRing.coord R n a i j`, it is uniquely determined by the tensor evaluation formula

**Main declarations**

- `TauCeti.repTensorEval` and `TauCeti.repTripleEval`: `R`-linear evaluations of `A ⊗[R] A` and `(A ⊗[R] A) ⊗[R] A` in `Algebra.RepCoordRing R n A` with their equivariance rules under `algTensorSwap`, `tensorCycle3`, and the four outer/inner `A`-actions.
- `TauCeti.IsDoubleBiderivation`: predicate for `R`-bilinear maps `A →ₗ[R] A →ₗ[R] (A ⊗[R] A)` satisfying the right outer and left inner `A`-bimodule Leibniz rules, together with closure under `0`, `+`, `•`, `-`, vanishing on `1` and scalars, and the inclusions from `IsDoubleBracket` and `tensorDoubleBracket`.
- `TauCeti.IsDoubleBiderivation.repBracket`: the canonical biderivation on `Algebra.RepCoordRing R n A`, its coordinate formula `repBracket_coord`, Leibniz rules, uniqueness characterization `eq_repBracket_iff`, and linearity in `B`.
- `TauCeti.IsDoubleBracket.repBracket_skew`, `TauCeti.IsDoubleBracket.repBracket_jacobi_coord`, `TauCeti.IsDoubleBracket.repBracket_self`, `TauCeti.IsDoublePoissonBracket.repBracket_jacobi`, and `TauCeti.IsDoublePoissonBracket.isPoissonBracket_repBracket`: Van den Bergh's induced skew-symmetry, Jacobi identity, and Poisson bracket structure on `Algebra.RepCoordRing R n A`.
- `TauCeti.not_isDoubleBiderivation_tensorMk`, `TauCeti.isDoubleBiderivation_tensorDoubleBracket_symmetricForm2`, `TauCeti.repBracket_symmetricForm2_not_skew`, `TauCeti.isPoissonBracket_repBracket_symplecticForm2`, `TauCeti.repBracket_symplecticForm2_ne_zero`, and `TauCeti.repBracket_quadraticDoubleBracket_skew`: nontrivial separation witnesses on `TensorAlgebra ℚ (Fin 2 → ℚ)` and `TensorAlgebra ℚ ℚ`.

**Literature-linked results**

- *theorem, exact match* — Coordinate evaluation formula `{x_{ij}(a), x_{uv}(b)} = B(a,b)'_{uj} B(a,b)''_{iv}`, uniqueness, skew-symmetry from `IsDoubleBracket`, and Van den Bergh's theorem that every double Poisson bracket induces a Poisson bracket on `RepCoordRing R n A`. (46 declarations; Van den Bergh 2008; Crawley-Boevey, Etingof & Ginzburg 2006; Massuyeau & Turaev 2012)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Rosenberg 1995](https://doi.org/10.1007/978-94-015-8430-2), *Noncommutative Algebraic Geometry and Representations of Quantized Algebras*; [Aljadeff, Giambruno, Procesi & Regev 2020](https://doi.org/10.1090/coll/066), *Rings with Polynomial Identities and Finite Dimensional Representations of Algebras*; [Van den Bergh 2008](https://doi.org/10.1090/s0002-9947-08-04518-2), *Double Poisson algebras*; [Crawley-Boevey, Etingof & Ginzburg 2006](https://doi.org/10.1016/j.aim.2006.05.004), *Noncommutative geometry and quiver algebras*; [Massuyeau & Turaev 2012](https://doi.org/10.1093/imrn/rns215), *Quasi-Poisson Structures on Representation Spaces of Surfaces*


### Affine Representation Schemes and Universal Matrix Coordinate Algebras

`PaperLib.RingTheory.NoncommutativeGeometry.RepresentationFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NoncommutativeGeometry/RepresentationFunctor.lean) · 64 public theorems · 14 definitions · 990 lines

For an associative unital $R$-algebra $A$ over a commutative semiring $R$ and a finite matrix index type $n$, the functor sending a commutative $R$-algebra $B$ to the set $\mathrm{Hom}_{R\text{-}\mathrm{Alg}}(A, M_n(B))$ of $n \times n$ matrix representations of $A$ over $B$ is corepresented by a universal commutative $R$-algebra $\mathcal{O}(\mathrm{Rep}_n(A))$ (`Algebra.RepCoordRing R n A`). Following Cohn, Bergman, Procesi, and Kontsevich–Rosenberg, this module constructs $\mathcal{O}(\mathrm{Rep}_n(A))$ and establishes its representability adjunction, covariant functoriality, universal character traces, general linear conjugation automorphisms, and explicit polynomial presentation for free associative algebras:

1. **Universal Matrix Representation Coordinate Algebra (`Algebra.RepCoordRing`)**: Constructed as the semiring quotient `RingQuot (Algebra.RepRel R n A)` of $R[X_{(a, i, j)} \mid (a, i, j) \in A \times n \times n]$ by scalar linearity, additivity, identity-matrix normalization, and matrix-multiplication relations, equipped with coordinate generators `coord R n a i j`, the universal representation `universalRep R n A : A →ₐ[R] Matrix n n (RepCoordRing R n A)`, algebra generation `adjoin_range_coord_eq_top`, structural induction `induction_on`, and extensionality principles `algHom_ext`, `algEquiv_ext`, and `derivation_ext`.
2. **Kontsevich–Rosenberg Representability Adjunction and Functoriality**: `homEquiv R n A B : (RepCoordRing R n A →ₐ[R] B) ≃ (A →ₐ[R] Matrix n n B)` sending $\varphi$ to $\varphi.\mathrm{mapMatrix} \circ \rho^{\mathrm{univ}}_{A, n}$ with naturality in $B$ and $A$, covariant functoriality `mapAlgHom R n f` satisfying `mapAlgHom_id` and `mapAlgHom_comp`, and algebra isomorphism functoriality `algEquivOfAlgEquiv R n e`.
3. **Universal Character Traces and $\mathrm{GL}_n(R)$ Conjugation Invariance**: The universal trace `universalTrace R n A : A →ₗ[R] RepCoordRing R n A` sending $a \mapsto \sum_{i \in n} x_{ii}(a) = \mathrm{tr}(\rho^{\mathrm{univ}}_{A, n}(a))$, its cyclic symmetry `universalTrace_mul_comm`, vanishing on `TauCeti.commutatorSubmodule R A`, descent to `cyclicTrace R n A : TauCeti.cyclicQuotient R A →ₗ[R] RepCoordRing R n A`, and the conjugation action `conjAlgEquiv R g` of $g \in (M_n(R))^\times$ fixing all universal and cyclic traces.
4. **Free Associative Algebra Isomorphism and Nontrivial Witnesses**: `freeAlgebraAlgEquiv R n X : RepCoordRing R n (FreeAlgebra R X) ≃ₐ[R] MvPolynomial (X × n × n) R` together with concrete $\mathbb{Z}$-witnesses on $\mathrm{FreeAlgebra}\,\mathbb{Z}\,(\mathrm{Fin}\,2)$ exhibiting nontriviality, non-vanishing universal traces, non-invariance of off-diagonal coordinates under shear conjugation `shearUnitFinTwo`, and a nonzero commutator acting nontrivially in `universalRep` while vanishing under `universalTrace`.

**Main declarations**

- `Algebra.RepRel`, `Algebra.RepCoordRing`, `Algebra.RepCoordRing.coord`, `Algebra.RepCoordRing.universalRep`: defining congruence relations, universal commutative coordinate algebra $\mathcal{O}(\mathrm{Rep}_n(A))$, coordinate generators $x_{ij}(a)$, and universal matrix representation $\rho^{\mathrm{univ}}_{A, n}$.
- `Algebra.RepCoordRing.algHom_ext`, `Algebra.RepCoordRing.algEquiv_ext`, `Algebra.RepCoordRing.adjoin_range_coord_eq_top`, `Algebra.RepCoordRing.induction_on`, `Algebra.RepCoordRing.derivation_ext`: coordinate generation, induction, and extensionality for algebra homomorphisms, equivalences, and derivations.
- `Algebra.RepCoordRing.homEquiv`, `Algebra.RepCoordRing.mapAlgHom`, `Algebra.RepCoordRing.algEquivOfAlgEquiv`: Kontsevich–Rosenberg representability bijection and covariant functoriality.
- `Algebra.RepCoordRing.universalTrace`, `Algebra.RepCoordRing.cyclicTrace`, `Algebra.RepCoordRing.conjAlgEquiv`: universal trace, cyclic-quotient trace on `TauCeti.cyclicQuotient R A`, and $(M_n(R))^\times$-conjugation automorphisms.
- `Algebra.RepCoordRing.freeAlgebraAlgEquiv`, `Algebra.RepCoordRing.instNontrivialFreeAlgebra`, `Algebra.RepCoordRing.shearUnitFinTwo`, `Algebra.RepCoordRing.exists_conjAlgEquiv_fixes_universalTrace_and_moves_coord`, `Algebra.RepCoordRing.universalRep_commutator_int_ne_zero_and_universalTrace_eq_zero`: polynomial presentation for free algebras and concrete $\mathbb{Z}$-witnesses.

**Literature-linked results**

- *theorem, exact match* — Kontsevich–Rosenberg representability adjunction `Hom_{R-Alg}(RepCoordRing R n A, B) ≃ Hom_{R-Alg}(A, M_n(B))`, functoriality, `GL_n(R)`-invariance and commutator vanishing of universal traces, and polynomial presentation `RepCoordRing R n (FreeAlgebra R X) ≃ₐ[R] MvPolynomial (X × n × n) R`. (64 declarations; Kontsevich & Rosenberg 2000; Procesi 1976; Crawley-Boevey, Etingof & Ginzburg 2006)

**Sources**: [Aljadeff, Giambruno, Procesi & Regev 2020](https://doi.org/10.1090/coll/066), *Rings with Polynomial Identities and Finite Dimensional Representations of Algebras*; [Rosenberg 1995](https://doi.org/10.1007/978-94-015-8430-2), *Noncommutative Algebraic Geometry and Representations of Quantized Algebras*; [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Kontsevich & Rosenberg 2000](https://doi.org/10.1007/978-1-4612-1340-6_5), *Noncommutative Smooth Spaces*; [Procesi 1976](https://doi.org/10.1016/0001-8708(76)90027-x), *The invariant theory of n × n matrices*; [Crawley-Boevey, Etingof & Ginzburg 2006](https://doi.org/10.1016/j.aim.2006.05.004), *Noncommutative geometry and quiver algebras*


