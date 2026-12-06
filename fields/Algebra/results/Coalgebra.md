# Coalgebra

Area `PaperLib.Algebra.Coalgebra` of DeepMind's PaperLib: 37 modules, 1,690 public theorems, 466 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 75 | Set-Like Coalgebras, Group-Like Universal Lifting, and Coaugmented Coalgebras |
| `BraidedYangBaxter` | 35 | Braided Yang–Baxter Operators on Module Tensor Squares |
| `Coderivation` | 35 | Coderivations Along Coalgebra Homomorphisms, Lie Brackets, and Inner Coderivations |
| `Cogenerator` | 34 | Coalgebras as Injective Cogenerators and Endomorphism Algebras over Convolution Duals |
| `Comatrix` | 33 | Comatrix Coalgebras on Finite-Dimensional Endomorphism Spaces |
| `Comodule/End` | 80 | Comodule Endomorphism Algebras, Equivalences, Direct-Sum Shifts, and Cyclic Orbits |
| `Comodule/Essential` | 99 | Essential and Closed Subcomodules, Closures, and Continuous Comodules |
| `ComoduleDualInterop/RationalModuleConvolutionBridge` | 79 | Rational Modules and Convolution Dual Bridge for Comodules |
| `ComoduleFiltration` | 42 | Descending Comodule Filtrations, Noncommutative Ideal Powers, and Augmentation Duality |
| `Coradical` | 15 | Simple Subcoalgebras, the Coradical, and Jacobson–Coradical Duality |
| `CoradicalFiltration` | 22 | The Coradical Filtration, Almost Connected Coalgebras, and Colocal Coalgebras |
| `Cotensor/Associativity` | 5 | Three-Fold Associativity of the Cotensor Product |
| `Cotensor/Basic` | 21 | Cotensor Products of Bicomodules and Counital Unitors |
| `Cotensor/Coalgebra` | 46 | The Cotensor Coalgebra `Coalgebra.CotensorCoalgebra` |
| `Cotensor/Cofree` | 73 | Kernel Conilpotency and the Nichols–Radford Universal Property |
| `Cotensor/Power` | 34 | Iterated Cotensor Powers and Deconcatenation Splits |
| `Duality` | 76 | Coideal Lattices, Dual Annihilators, and Sweedler's Finite Dual |
| `FiniteDual` | 88 | Coalgebra, Bialgebra, and Hopf Structures on Sweedler's Finite Dual |
| `FiniteDual/Witnesses` | 11 | Explicit Witnesses for Sweedler's Finite Dual over `ℚ` |
| `GradedLimit` | 79 | Graded Coalgebras, Bounded-Below Comodule Towers, and Tensor--Limit Equivariance |
| `Iterated` | 31 | Iterated Multiplication, Iterated Comultiplication, and Graded Convolution |
| `LeftCoideal` | 63 | One-Sided Coideals, Annihilator Duality, and Convolution Endomorphisms |
| `LeftComodule` | 30 | Left Comodules, Morphisms, Endomorphisms, and Dual Actions |
| `Limits` | 56 | Limits, Colimits, and Sweedler's Cofree Coalgebra |
| `LinearRack` | 51 | Linear Shelves, Linear Racks, and Lebed's Braiding Theorem |
| `MatrixDividedPower` | 103 | Matrix Coalgebras, Divided Power Coalgebras, and Trigonometric Coalgebras |
| `Pointed` | 30 | Cosimple, Cosemisimple, and Pointed Coalgebras; Heyneman–Radford Injectivity |
| `PointedCategory` | 10 | Pointed Coalgebra Retractions and the Coreflective Category `PointedCoalgCat K` |
| `PointedPrimitive` | 61 | Pointed Primitive Coalgebras and Their Trivial Square-Zero Convolution Duals |
| `RationalCorner` | 46 | Rational Submodules of Convolution-Dual Modules and Radford's Corner Coalgebra |
| `Relative` | 35 | Relative Coalgebra Homomorphisms |
| `Takeuchi` | 28 | Takeuchi's Lemma, Right-Coideal Character Extension, and Pointed Coalgebras |
| `TensorCoderivTaylor` | 18 | Full Taylor Correspondence for Curved `ℤ`-Graded Coderivations |
| `TensorCofree` | 63 | Cofree Conilpotent Universal Property of Reduced and Coaugmented Tensor Coalgebras |
| `TensorHopfDuality` | 30 | Graded Hopf Duality Between Primitive `TensorAlgebra` and Shuffle `ShuffleTensorWords` |
| `TrilinearRack` | 36 | Trilinear Shelves and Trilinear Racks on Coalgebras |
| `Wedge` | 17 | Sweedler's Wedge Product for Coalgebras |

### Set-Like Coalgebras, Group-Like Universal Lifting, and Coaugmented Coalgebras

`PaperLib.Algebra.Coalgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/Basic.lean) · 75 public theorems · 17 definitions · 887 lines

This module develops set-like coalgebras `X →₀ R`, universal group-like lifting and evaluation, group-like classification over commutative rings with connected prime spectrum, and direct-sum splittings, augmentation coideals, and coassociative reduced coproducts of coaugmented coalgebras:

1. **Set-like coalgebra functoriality (`Finsupp`)**: `Finsupp.singleGroupLike`, `Finsupp.mapDomainCoalgHom`, and `Finsupp.domCongrCoalgEquiv`.
2. **Universal group-like lifting & evaluation (`Finsupp`, `Coalgebra`)**: `Finsupp.liftGroupLikeCoalgHom`, `Finsupp.liftGroupLikeCoalgHomEquiv`, `Coalgebra.evalGroupLikeCoalgHom`, range/image, injectivity over domains, and `Coalgebra.evalGroupLikeCoalgEquiv`.
3. **Connected spectrum classification (`Finsupp`)**: `Finsupp.isGroupLikeElem_iff_existsUnique_single_one`, `Finsupp.singleGroupLikeEquiv`, `Finsupp.mapDomainCoalgHomEquiv`, and a disconnected-spectrum witness over `ℤ × ℤ`.
4. **Coaugmented coalgebras & reduced coproducts (`GroupLike`, `Coalgebra`)**: `Coalgebra.coalgHomRingEquivGroupLike`, `Coalgebra.Coaugmented`, `Coalgebra.coaugProj`, `Coalgebra.coaugSplitEquiv`, `Coalgebra.reducedComul`, `Coalgebra.coassoc_reducedComul`, and `Coalgebra.isSkewPrimitiveElem_coaugUnit_iff`.

**Main declarations**

- `Finsupp.singleGroupLike`, `Finsupp.mapDomainCoalgHom`, `Finsupp.domCongrCoalgEquiv`, `Finsupp.liftGroupLikeCoalgHom`, `Finsupp.liftGroupLikeCoalgHomEquiv`.
- `Coalgebra.evalGroupLikeCoalgHom`, `Coalgebra.range_evalGroupLikeCoalgHom`, `Coalgebra.map_top_evalGroupLikeCoalgHom`, `Coalgebra.evalGroupLikeCoalgHom_injective`, `Coalgebra.evalGroupLikeCoalgEquiv`.
- `Finsupp.isGroupLikeElem_iff_existsUnique_single_one`, `Finsupp.singleGroupLikeEquiv`, `Finsupp.mapDomainCoalgHomEquiv`.
- `GroupLike.toCoalgHom`, `Coalgebra.coalgHomRingEquivGroupLike`, `Coalgebra.Coaugmented`, `Coalgebra.coaugUnit`, `Coalgebra.coaugProj`, `Coalgebra.coaugSplitEquiv`, `Coalgebra.instIsCoidealKerCounitOfCoaugmented`, `Coalgebra.reducedComul`, `Coalgebra.coassoc_reducedComul`, `Coalgebra.isSkewPrimitiveElem_coaugUnit_iff`.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Milnor & Moore 1965](https://doi.org/10.2307/1970615), *On the Structure of Hopf Algebras*


### Braided Yang–Baxter Operators on Module Tensor Squares

`PaperLib.Algebra.Coalgebra.BraidedYangBaxter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/BraidedYangBaxter.lean) · 35 public theorems · 7 definitions · 494 lines

This module develops the linear (braided) Yang–Baxter equation on tensor squares `V ⊗[R] V` over an arbitrary commutative semiring `R`:

1. **Three-factor extensions and Yang–Baxter composites (`LinearMap.braidedMap12`, `LinearMap.braidedMap23`, `LinearMap.braidedYBELeft`, `LinearMap.braidedYBERight`)**: the canonical extensions `α ∘ (r ⊗ id_V) ∘ α⁻¹` and `id_V ⊗ r` of an `R`-linear endomorphism `r : (V ⊗[R] V) →ₗ[R] (V ⊗[R] V)` to `V ⊗[R] (V ⊗[R] V)`, together with the triple composites `r₁₂ ∘ r₂₃ ∘ r₁₂` and `r₂₃ ∘ r₁₂ ∘ r₂₃`.
2. **Solutions and homomorphisms (`LinearMap.IsBraidedYBE`, `LinearMap.IsBraidedYBEHom`)**: pure-tensor (`isBraidedYBE_iff_tmul`) and left-associated (`isBraidedYBE_iff_leftAssoc`) characterizations of the braided Yang–Baxter equation, identity and composition of Yang–Baxter homomorphisms, intertwining along `braidedMap12`/`braidedMap23`/`braidedYBELeft`/ `braidedYBERight`, pushforward along surjective homomorphisms, transport along linear equivalences (`IsBraidedYBE.congr`), and the canonical flip solution `TensorProduct.comm R V V`.
3. **Invertible braided Yang–Baxter operators (`LinearEquiv.IsBraidedYBEOperator`)**: equivalence-bundled solutions closed under inversion (`IsBraidedYBEOperator.symm`) and linear equivalence conjugation (`IsBraidedYBEOperator.congr`).

**Main declarations**

- `LinearMap.braidedMap12`, `LinearMap.braidedMap23`, `LinearMap.braidedYBELeft`, `LinearMap.braidedYBERight`.
- `LinearMap.IsBraidedYBE`, `LinearMap.isBraidedYBE_iff_tmul`, `LinearMap.isBraidedYBE_iff_leftAssoc`, `LinearMap.isBraidedYBE_tensorComm`.
- `LinearMap.IsBraidedYBEHom`, `LinearMap.IsBraidedYBEHom.id`, `LinearMap.IsBraidedYBEHom.comp`, `LinearMap.IsBraidedYBEHom.isBraidedYBE_of_surjective`, `LinearMap.IsBraidedYBEHom.isBraidedYBE_iff_of_linearEquiv`, `LinearMap.IsBraidedYBE.congr`.
- `LinearEquiv.IsBraidedYBEOperator`, `LinearEquiv.IsBraidedYBEOperator.symm`, `LinearEquiv.IsBraidedYBEOperator.congr`, `LinearEquiv.isBraidedYBEOperator_tensorComm`.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Majid 1995](https://doi.org/10.1017/cbo9780511613104), *Foundations of Quantum Group Theory*


### Coderivations Along Coalgebra Homomorphisms, Lie Brackets, and Inner Coderivations

`PaperLib.Algebra.Coalgebra.Coderivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/Coderivation.lean) · 35 public theorems · 6 definitions · 648 lines

This module develops the general theory of coderivations `d : C →ₗ[R] D` along pairs of coalgebra homomorphisms `f, g : C →ₗc[R] D` over commutative semirings and commutative rings, including counit vanishing, group-like and skew-primitive behavior, composition laws, the Lie subalgebra of endomorphism coderivations, homomorphism differences, and convolution inner coderivations:

1. **Coderivations and submodules (`Coalgebra.IsCoderivationAlong`, `Coalgebra.IsCoderivation`)**: co-Leibniz rule `Δ_D ∘ d = (f ⊗ d + d ⊗ g) ∘ Δ_C`, the `R`-submodule `Coalgebra.coderivationSubmodule f g`, endomorphism coderivations `Coalgebra.IsCoderivation R C`, and `Coalgebra.endCoderivationSubmodule R C`.
2. **Counit vanishing, group-like images, and functoriality**: idempotent counit identity `ε_D(d(c)) + ε_D(d(c)) = ε_D(d(c))`, vanishing `ε_D ∘ d = 0` under `[IsCancelAdd R]`, skew-primitivity of `d(x)` at group-like `x`, post/pre-composition with coalgebra homomorphisms, and preservation of `skewPrimitive R x y` when `d x = 0` and `d y = 0`.
3. **Lie bracket, homomorphism differences, and inner coderivations over commutative rings**: commutator closure `IsCoderivation.commutator`, bundled `Coalgebra.coderivationLieSubalgebra`, `(f, g)`-coderivation property of `f - g`, the linear map `Coalgebra.innerCoderivation f g` from `Module.Dual R C` into `C →ₗ[R] D` (with `Repr` and `WithConv` convolution formulas), proof that every inner coderivation is an `(f, g)`-coderivation, and vanishing of `(id, id)`-inner coderivations on cocommutative coalgebras.
4. **Non-vacuity witnesses on `[Nontrivial]` carriers**: explicit nonzero `(id, id)`-coderivation on `HopfAlgebra.SweedlerFour ℤ`, explicit non-coderivation `(r, m) ↦ (r, 0)` on `Coalgebra.Unitization ℤ ℤ`, and explicit nonzero inner coderivation on `Fin 2 →₀ ℤ` along `id` and swap.

**Main declarations**

- `Coalgebra.IsCoderivationAlong`, `Coalgebra.coderivationSubmodule`, `Coalgebra.IsCoderivation`, `Coalgebra.endCoderivationSubmodule`: coderivation predicates and `R`-submodules.
- `Coalgebra.IsCoderivationAlong.counit_add_counit_eq_counit`, `Coalgebra.IsCoderivationAlong.counit_comp_eq_zero`, `Coalgebra.IsCoderivationAlong.isSkewPrimitiveElem_of_isGroupLikeElem`, `Coalgebra.IsCoderivationAlong.comp_coalgHom_left`, `Coalgebra.IsCoderivationAlong.comp_coalgHom_right`, `Coalgebra.IsCoderivation.mem_skewPrimitive_of_map_eq_zero`: counit, group-like, composition, and skew-primitive laws.
- `Coalgebra.IsCoderivation.commutator`, `Coalgebra.coderivationLieSubalgebra`, `Coalgebra.isCoderivationAlong_sub_coalgHom`, `Coalgebra.innerCoderivation`, `Coalgebra.isCoderivationAlong_innerCoderivation`, `Coalgebra.innerCoderivation_id_eq_zero_of_isCocomm`: Lie subalgebra and inner coderivations.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Brzeziński & Wisbauer 2003](https://doi.org/10.1017/cbo9780511546495), *Corings and Comodules*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*


### Coalgebras as Injective Cogenerators and Endomorphism Algebras over Convolution Duals

`PaperLib.Algebra.Coalgebra.Cogenerator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/Cogenerator.lean) · 34 public theorems · 8 definitions · 833 lines

This module develops the injective-cogenerator property of a coalgebra `C` in its category of right `C`-comodules, together with the induced self-injectivity, self-cogeneration, and endomorphism algebra isomorphism for `C` viewed as a left module over its convolution dual `C*`. All definitions and theorems are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `TauCeti.Comodule.Hom.cofreeLid`, `TauCeti.Comodule.Hom.cofreeLidSymm`, `TauCeti.ComoduleCat.cofreeUnitIsoRegular`: mutually inverse comodule morphisms and categorical isomorphism between the cofree right comodule `R ⊗[R] C` and the regular right comodule `C` via `TensorProduct.lid R C`.
- `Coalgebra.homSelfEquivDual`: `R`-linear isomorphism `TauCeti.Comodule.Hom R C P C ≃ₗ[R] (P →ₗ[R] R)` sending `φ ↦ ε ∘ φ` with inverse `g ↦ (fun p ↦ TensorProduct.lid R C (g.rTensor C (TauCeti.Comodule.coact p)))`.
- `Coalgebra.comoduleEval`: evaluation map `P →ₗ[R] (TauCeti.Comodule.Hom R C P C → C)`.
- `Coalgebra.convDualAlgEquivEndOp`: canonical `R`-algebra isomorphism `TauCeti.ConvolutionDual R C ≃ₐ[R] (Module.End (TauCeti.ConvolutionDual R C) C)ᵐᵒᵖ` for any projective `R`-coalgebra `C`.

**Main results**

- `TauCeti.Comodule.transport_cofree_lid`, `Coalgebra.homSelfEquivDual_symm_ofConv`, `Coalgebra.homSelfEquivDual_rightComodEndOfDual`: transport identification of the regular right comodule with `R ⊗[R] C` and specialization of `homSelfEquivDual` to `Coalgebra.rightComodEndOfDual`.
- `Coalgebra.exists_comoduleHom_comp_eq`, `TauCeti.ComoduleCat.instInjectiveSelf`: universe-polymorphic extension property and categorical injectivity of `C` in right `C`-comodules over a field `K`.
- `Coalgebra.exists_comoduleHom_apply_ne_zero`, `Coalgebra.comoduleEval_injective`, `TauCeti.ComoduleCat.isCoseparator_self`: point-separation and categorical cogenerator (coseparator) property of `C` over a field `K`.
- `Coalgebra.exists_convDual_linearMap_comp_eq`, `Coalgebra.exists_convDual_linearMap_subtype_eq`, `Coalgebra.exists_convDual_linearMap_quotient_ne_zero`, `Coalgebra.exists_convDual_linearMap_quotient_ne_zero_of_ne_top`: self-injectivity (quasi-injectivity) and self-cogeneration of `C` over `C*`.
- `Coalgebra.finsupp_fin_two_rat_cogenerator_and_end_witness`, `Coalgebra.pointedPrimitive_fin_one_rat_cogenerator_and_end_witness`, `Coalgebra.not_moduleBaer_convDual_finsupp_nat_rat`, `Coalgebra.not_moduleInjective_convDual_finsupp_nat_rat`: concrete witnesses on `Fin 2 →₀ ℚ` and `PointedPrimitive ℚ (Fin 1)`, and failure of ambient `C*`-injectivity for `ℕ →₀ ℚ`.

**Sources**: [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*; [Brzeziński & Wisbauer 2003](https://doi.org/10.1017/cbo9780511546495), *Corings and Comodules*; [Lin 1977](https://doi.org/10.1016/0021-8693(77)90246-0), *Semiperfect coalgebras*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*


### Comatrix Coalgebras on Finite-Dimensional Endomorphism Spaces

`PaperLib.Algebra.Coalgebra.Comatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/Comatrix.lean) · 33 public theorems · 16 definitions · 893 lines

For a finite-dimensional vector space $V$ over a field $K$, the endomorphism space `Module.End K V` carries a canonical basis-free $K$-coalgebra structure dual to composition multiplication, via the contraction equivalence $V^* \otimes_K V \simeq \mathrm{End}_K(V)$: its counit is `LinearMap.trace K V` and its comultiplication is built from `coevaluation K V` so that on rank-one operators $e_{\beta, v}(x) = \beta(x) v$ it satisfies $\Delta(e_{\beta, v}) = \sum_i e_{\beta, b_i} \otimes e_{b_i^*, v}$ and $\varepsilon(e_{\beta, v}) = \beta(v)$ for every finite basis $(b_i)$ of $V$.

**Main declarations**

- `Coalgebra.Comatrix.comatrixComul`, `Coalgebra.Comatrix.comatrixCoalgebraStruct`, `Coalgebra.Comatrix.comatrixCoalgebra`, `Coalgebra.Comatrix.instComatrixCoalgebraStruct`, `Coalgebra.Comatrix.instComatrixCoalgebra`: basis-free comatrix coalgebra on `Module.End K V`.
- `Coalgebra.Comatrix.linearMap_ext`, `Coalgebra.Comatrix.comul_eq_comatrixComul`, `Coalgebra.Comatrix.counit_eq_trace`, `Coalgebra.Comatrix.counit_apply`, `Coalgebra.Comatrix.counit_dualTensorHom`, `Coalgebra.Comatrix.comul_dualTensorHom_eq_sum`, `Coalgebra.Comatrix.counit_one`, `Coalgebra.Comatrix.comul_one`, `Coalgebra.Comatrix.isCocomm_iff`: rank-one extensionality, counit/comultiplication basis formulas, identity formulas, and cocommutativity criterion.
- `Coalgebra.Comatrix.convDualAlgEquiv`: $K$-algebra isomorphism `TauCeti.ConvolutionDual K (Module.End K V) ≃ₐ[K] Module.End K V` under the trace pairing.
- `Coalgebra.Comatrix.conjCoalgEquiv`, `Coalgebra.Comatrix.conjCoalgAut`: conjugation coalgebra isomorphisms induced by linear equivalences and invertible endomorphisms.
- `Coalgebra.Comatrix.tensorCoalgEquiv`: tensor-product coalgebra isomorphism `Module.End K V ⊗[K] Module.End K W ≃ₗc[K] Module.End K (V ⊗[K] W)`.
- `Coalgebra.Comatrix.matrixCoefficientCoalgHom`, `Coalgebra.Comatrix.dualTensorComodule`, `Coalgebra.Comatrix.comatrixComodule`, `Coalgebra.Comatrix.matrixCoefficientComoduleHom`: canonical coalgebra and comodule morphism from `Module.End K V` into any coalgebra `C` carrying a right `C`-comodule structure on `V`.

**Sources**: [Brzeziński & Wisbauer 2003](https://doi.org/10.1017/cbo9780511546495), *Corings and Comodules*; [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*


### Comodule Endomorphism Algebras, Equivalences, Direct-Sum Shifts, and Cyclic Orbits

`PaperLib.Algebra.Coalgebra.Comodule.End` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/Comodule/End.lean) · 80 public theorems · 21 definitions · 861 lines

This module develops the endomorphism algebra and isomorphism API for right comodules over a coalgebra, the flat-coalgebra subcomodule lattice and Peirce/idempotent direct-sum decompositions, coproduct comodules on external direct sums together with Ó Searcóid's cleanness theorem for the countable forward shift endomorphism, and Wisbauer's `α`-map criterion lifting cyclic convolution-dual orbits to subcomodules.

**Main declarations**

- `TauCeti.Comodule.End`: the endomorphism semiring, `R`-algebra, and (over a commutative ring) ring of a right `C`-comodule `M`, together with faithful embeddings `End.toModuleEndAlgHom` and `End.toConvModuleEndRingHom` and the unit criterion `End.isUnit_iff_bijective`.
- `TauCeti.Comodule.Equiv`: bundled `R`-linear right `C`-comodule equivalences, with `refl`, `symm`, `trans`, `ofBijective`, `endUnitsEquiv`, and `prodCongr`.
- `TauCeti.Subcomodule.instMin`, `TauCeti.Subcomodule.instSemilatticeInf`, `TauCeti.Subcomodule.instLattice`: binary meets and full lattice structure on subcomodules over a flat coalgebra, internal direct-sum equivalences `Subcomodule.supEquivProdOfDisjoint` and `Subcomodule.equivProdOfIsCompl`, and Peirce decompositions `End.ker_eq_range_one_sub`, `End.range_eq_ker_one_sub`, `End.isCompl_ker_range`, `Subcomodule.isIdempotentElem_projection`, `Subcomodule.range_projection_eq`, and `Subcomodule.ker_projection_eq`.
- `DirectSum.instComodule`, `DirectSum.lofComodHom`, `DirectSum.toComodHom`, `DirectSum.comodShift`, `DirectSum.isCleanElem_comodShift`: external direct sums of right comodules and cleanness of the unilateral shift on `⨁ _ : ℕ, M`.
- `Coalgebra.alphaMap`, `Coalgebra.alphaMap_injective_of_projective`, `TauCeti.Comodule.convOrbit`, `TauCeti.Comodule.convOrbitSubcomodule`: Wisbauer's tensor-to-dual map `α_N : N ⊗[R] C →ₗ[R] ((C →ₗ[R] R) →ₗ[R] N)` and subcomodule lifting of cyclic convolution-dual orbits under `α`-injectivity on the quotient.

**Sources**: [Brzeziński & Wisbauer 2003](https://doi.org/10.1017/cbo9780511546495), *Corings and Comodules*; [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*


### Essential and Closed Subcomodules, Closures, and Continuous Comodules

`PaperLib.Algebra.Coalgebra.Comodule.Essential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/Comodule/Essential.lean) · 99 public theorems · 18 definitions · 1,358 lines

Lattice-theoretic theory of essential subcomodules, relative essential extensions, closed subcomodules, closures, closed complements, and the CS/quasi-continuous/continuous hierarchy for right comodules over coalgebras, with strict separation witnesses over `ℤ`.

**Main declarations**

- `TauCeti.Subcomodule.IsEssential`, `TauCeti.Subcomodule.IsEssentialIn`, `TauCeti.Subcomodule.IsClosed`, `TauCeti.Subcomodule.IsClosureOf`, `TauCeti.Subcomodule.IsSummand`: essential, relative-essential, closed, closure, and summand predicates on subcomodules.
- `TauCeti.Subcomodule.subcomoduleOrderIso`, `TauCeti.Subcomodule.isEssentialIn_iff_comap_subtype`, `TauCeti.Subcomodule.IsEssentialIn.trans`, `TauCeti.Subcomodule.exists_isClosureOf`, `TauCeti.Subcomodule.exists_isClosed_disjoint_and_isEssential_sup`, `TauCeti.Subcomodule.exists_isClosed_pair_of_disjoint`: restriction order-isomorphism, transitivity, Zorn closures, closed complements, and Tuganbaev's closed enlargement theorem.
- `TauCeti.Subcomodule.instIsModularLattice`, `TauCeti.Subcomodule.isSummand_comap_subtype_iff`, `TauCeti.Subcomodule.IsSummand.isClosed`: modularity, relative summands, and closedness.
- `TauCeti.Comodule.HasCM1`, `TauCeti.Comodule.HasCM2`, `TauCeti.Comodule.HasCM3`, `TauCeti.Comodule.IsCSComodule`, `TauCeti.Comodule.IsQuasiContinuousComodule`, `TauCeti.Comodule.IsContinuousComodule`, `TauCeti.Comodule.IsUniformComodule`: extending, quasi-continuous, continuous, and uniform comodules, `isCSComodule_iff_forall_isClosed_isSummand`, equivalence invariance, summand permanence, and `IsQuasiContinuousComodule.exists_isIdempotentElem_extends`.
- `TauCeti.Subcomodule.selfCoalgOrderIso`, `TauCeti.Comodule.isContinuousComodule_rat`, `TauCeti.Comodule.not_isCompletelyReducible_rat`, `TauCeti.Comodule.isQuasiContinuousComodule_int`, `TauCeti.Comodule.not_isContinuousComodule_int`, `TauCeti.Comodule.isCSComodule_zmod2_prod_zmod4`, `TauCeti.Comodule.not_isQuasiContinuousComodule_zmod2_prod_zmod4`, `TauCeti.Comodule.not_isCSComodule_zmod2_prod_zmod8`: self-coalgebra identification and strict hierarchy separations over `ℤ`.

**Sources**: [Mohamed & Müller 1990](https://doi.org/10.1017/cbo9780511600692), *Continuous and Discrete Modules*; [Brzeziński & Wisbauer 2003](https://doi.org/10.1017/cbo9780511546495), *Corings and Comodules*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*


### Rational Modules and Convolution Dual Bridge for Comodules

`PaperLib.Algebra.Coalgebra.ComoduleDualInterop.RationalModuleConvolutionBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/ComoduleDualInterop/RationalModuleConvolutionBridge.lean) · 79 public theorems · 32 definitions · 1,225 lines

This module establishes the interoperation bridge between right comodules over a coalgebra `C` and left modules over its convolution dual `TauCeti.ConvolutionDual R C` (rational modules), worked out under standard Lean axioms.

**Main declarations**

- `Algebra.ComoduleDualInterop.dualModuleAction_of_comodule`: the `R`-algebra homomorphism from `TauCeti.ConvolutionDual R C` into `Module.End R M` induced by contracting the right coaction.
- `Algebra.ComoduleDualInterop.IsDualModuleLinearMap` and `Algebra.ComoduleDualInterop.comoduleHom_iff_dualModuleLinearMap`: characterization of comodule morphisms as `R`-linear maps intertwining the convolution-dual actions when `C` is projective.
- `Algebra.ComoduleDualInterop.comoduleToDualSemimoduleFunctor`, `Algebra.ComoduleDualInterop.comoduleToDualModuleFunctor`, and `Algebra.ComoduleDualInterop.fgComoduleToDualModuleFunctor`: faithful (and, for projective `C`, full) functors from comodules and finitely generated comodules to modules over the convolution dual.
- `Algebra.ComoduleDualInterop.finiteCoalgebra_comoduleEquivDualModule`: category equivalence `TauCeti.ComoduleCat R C ≌ ModuleCat (TauCeti.ConvolutionDual R C)` for a finite projective coalgebra `C` over a commutative ring `R`, together with its finite-free specialization.
- `Algebra.ComoduleDualInterop.comoduleProdBinaryBicone`, `Algebra.ComoduleDualInterop.comoduleProdBinaryBiconeIsBilimit`, and `Algebra.ComoduleDualInterop.fgComoduleProd`: explicit binary biproduct structure on product comodules and preservation/reflection along the forgetful and dual-module functors.
- `Algebra.ComoduleDualInterop.cyclicSubcomodule` and `Algebra.ComoduleDualInterop.matrixCoefficient_subcoalgebra_fg`: fundamental finiteness results for cyclic subcomodules and matrix-coefficient subcoalgebras, including the quadratic dimension bound `Algebra.ComoduleDualInterop.finrank_matrixCoefficientSubcoalgebra_le` over a field.
- `Algebra.ComoduleDualInterop.convolutionDualEvalPairing` and `Algebra.ComoduleDualInterop.convolutionDual_evaluationPairing_multiplicative`: evaluation pairing identities for convolution products, group-like elements, finite projective bialgebras, and matrix coefficients, together with concrete positive and negative non-vacuity witnesses.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*; [Brzeziński & Wisbauer 2003](https://doi.org/10.1017/cbo9780511546495), *Corings and Comodules*


### Descending Comodule Filtrations, Noncommutative Ideal Powers, and Augmentation Duality

`PaperLib.Algebra.Coalgebra.ComoduleFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/ComoduleFiltration.lean) · 42 public theorems · 15 definitions · 796 lines

General Layer 3 infrastructure for $\mathbb{Z}$-indexed descending filtrations on right comodules over a bialgebra, their surjective quotient towers and completion bridges, exact-sequence induction along comodule filtrations with trivial associated graded coaction, noncommutative two-sided ideal-adic filtrations $I^n M$, and the convolution-dual augmentation ideal characterization of trivial coactions over a field.

**Main declarations**

- `Submodule.DescendingFiltration.{quotientTower,completionEquivLim,equivQuotientTowerLim}`, `grToQuotientSucc`, `grToQuotientSucc_injective`, `exact_grToQuotientSucc_transition`, `transition_succ_surjective`, `isComplete_of_step_eq_bot`: quotient tower bridge, completion isomorphism, associated graded short exact sequences, and finite-termination completeness.
- `Submodule.DescendingFiltration.{IsComoduleFiltration,HasTrivialGradedCoaction,stepSubcomodule}`, `transitionComodHom`, `grToQuotientSuccComodHom`, `comodule_filtration_induction`, `comodule_filtration_induction_of_isComplete`: comodule filtration predicates, induced comodule short exact sequences, and inductive/completeness propagation.
- `Submodule.DescendingFiltration.{ofTwoSidedIdealPow,ofTwoSidedIdealPow_step_nat}`, `ofTwoSidedIdealPow_step_zero`, `isNonnegative_ofTwoSidedIdealPow`, `smul_mem_ofTwoSidedIdealPow_step`, `isFilteredHom_lsmul_ofTwoSidedIdealPow`, `smul_mem_ofTwoSidedIdealPow_succ`, `smul_gr_eq_zero_of_mem_twoSidedIdeal`: noncommutative two-sided ideal power filtration over an arbitrary associative `k`-algebra.
- `Coalgebra.{convAugIdeal,mem_convAugIdeal}`, `Coalgebra.convolutionAction_eq_zero_of_coact_eq_tmul_one`, `Coalgebra.coact_eq_tmul_one_iff_forall_convAugIdeal`, `Submodule.DescendingFiltration.hasTrivialGradedCoaction_iff_forall_convAugIdeal`: convolution augmentation ideal and its exact field equivalence with trivial coaction.
- `Submodule.DescendingFiltration.noncomm_zmodTwo_twoSidedIdealPow_witness`: concrete nontrivial noncommutative `ZMod 2`-algebra witness separating complete and non-complete two-sided `I`-adic filtrations.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Brzeziński & Wisbauer 2003](https://doi.org/10.1017/cbo9780511546495), *Corings and Comodules*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*


### Simple Subcoalgebras, the Coradical, and Jacobson–Coradical Duality

`PaperLib.Algebra.Coalgebra.Coradical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/Coradical.lean) · 15 public theorems · 7 definitions · 920 lines

This module develops simple subcoalgebras and the coradical of a coalgebra `C` over a field `K`, together with unconditional duality with the Jacobson radical `Ring.jacobson` of the convolution dual `TauCeti.ConvolutionDual K C`, building on Sweedler's wedge product in `PaperLib.Algebra.Coalgebra.Wedge`:

1. **Simple subcoalgebras (`Coalgebra.SimpleSubcoalgebra`)**: automatic finite-dimensionality (`finiteDimensional_of_isAtom`), existence below every nonzero subcoalgebra (`exists_simpleSubcoalgebra_le`), linear independence of all simple subcoalgebras (`iSupIndep_simpleSubcoalgebra`), and simplicity, Artinianity, and semisimplicity of each dual algebra `TauCeti.ConvolutionDual K S.1`.
2. **Coradical and Jacobson duality (`Coalgebra.coradical`)**: internal direct sum decomposition `directSumSimpleSubcoalgebraLinearEquivCoradical`, `coradical_eq_bot_iff_subsingleton`, `coradical_inf_eq`, unconditional identification `jacobson_convDual_eq_convAnnihilator_coradical : J(C*) = Corad(C)^⊥` and `convCoannihilator_jacobson_convDual : J(C*)^⊤ = Corad(C)` for all (including infinite-dimensional) coalgebras, product algebra isomorphisms `coradicalDualAlgEquivPi` and `quotientJacobsonDualAlgEquivPi`, and indicator-counit lifting `exists_convDual_restrict_ite`.

**Main declarations**

- `Coalgebra.SimpleSubcoalgebra`, `Coalgebra.finiteDimensional_of_isAtom`, `Coalgebra.exists_simpleSubcoalgebra_le`, `Coalgebra.iSupIndep_simpleSubcoalgebra`, `Coalgebra.SimpleSubcoalgebra.instIsSimpleRingConvDual`, `Coalgebra.SimpleSubcoalgebra.instIsArtinianRingConvDual`, `Coalgebra.SimpleSubcoalgebra.instIsSemisimpleRingConvDual`.
- `Coalgebra.coradical`, `Coalgebra.coradical_eq_iSup_simpleSubcoalgebra`, `Coalgebra.coradical_eq_bot_iff_subsingleton`, `Coalgebra.coradical_inf_eq`, `Coalgebra.directSumSimpleSubcoalgebraLinearEquivCoradical`, `Coalgebra.jacobson_convDual_eq_convAnnihilator_coradical`, `Coalgebra.convCoannihilator_jacobson_convDual`, `Coalgebra.coradicalDualAlgEquivPi`, `Coalgebra.quotientJacobsonDualAlgEquivPi`, `Coalgebra.exists_convDual_restrict_ite`.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Heyneman & Radford 1974](https://doi.org/10.1016/0021-8693(74)90035-0), *Reflexivity and coalgebras of finite type*


### The Coradical Filtration, Almost Connected Coalgebras, and Colocal Coalgebras

`PaperLib.Algebra.Coalgebra.CoradicalFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/CoradicalFiltration.lean) · 22 public theorems · 5 definitions · 554 lines

This module continues `PaperLib.Algebra.Coalgebra.Coradical` by developing the coradical filtration of a coalgebra `C` over a field `K`, its unconditional duality with powers of the Jacobson radical `Ring.jacobson` of the convolution dual `TauCeti.ConvolutionDual K C`, and the classes of almost connected and colocal coalgebras:

1. **Coradical filtration (`Coalgebra.coradicalFiltration`, `Coalgebra.HasFiniteCoradicalFiltration`)**: monotonicity, unconditional exhaustion `iSup_coradicalFiltration_eq_top`, unconditional duality `coradicalFiltration_eq_convCoannihilator_jacobson_pow_succ : C_n = (J(C*)^{n+1})^⊤`, and equivalence of finite coradical filtration with nilpotence of `J(C*)`.
2. **Almost connected and colocal coalgebras (`Coalgebra.IsAlmostConnected`, `Coalgebra.IsColocal`)**: finiteness of simple subcoalgebras, semisimplicity of `C* ⧸ J(C*)`, and characterizations of colocality via locality of `C*` and simplicity of `(Corad C)*` as a left module over itself.
3. **Non-vacuity witnesses**: base field `K` (`coradical_self`, `isAlmostConnected_self`, `isColocal_self`, `hasFiniteCoradicalFiltration_self`).

**Main declarations**

- `Coalgebra.coradicalFiltration`, `Coalgebra.coradicalFiltration_zero`, `Coalgebra.coradicalFiltration_succ`, `Coalgebra.coradicalFiltration_mono`, `Coalgebra.coradicalFiltration_eq_convCoannihilator_jacobson_pow_succ`, `Coalgebra.iSup_coradicalFiltration_eq_top`, `Coalgebra.HasFiniteCoradicalFiltration`, `Coalgebra.hasFiniteCoradicalFiltration_def`, `Coalgebra.coradicalFiltration_eq_top_iff_jacobson_pow_succ_eq_bot`, `Coalgebra.hasFiniteCoradicalFiltration_iff_exists_jacobson_pow_eq_bot`, `Coalgebra.hasFiniteCoradicalFiltration_iff_isNilpotent_jacobson`.
- `Coalgebra.IsAlmostConnected`, `Coalgebra.isAlmostConnected_def`, `Coalgebra.isAlmostConnected_iff_finite_simpleSubcoalgebra`, `Coalgebra.IsAlmostConnected.isSemisimpleRing_quotient_jacobson`, `Coalgebra.IsColocal`, `Coalgebra.isColocal_iff_isLocalRing_convDual`, `Coalgebra.isColocal_iff_isSimpleModule_coradical_dual`, `Coalgebra.IsColocal.isAlmostConnected`.
- `Coalgebra.coradical_self`, `Coalgebra.isAlmostConnected_self`, `Coalgebra.isColocal_self`, `Coalgebra.hasFiniteCoradicalFiltration_self`, `Coalgebra.not_isAlmostConnected_finsupp_nat_rat`, `Coalgebra.isAlmostConnected_and_not_isColocal_finsupp_fin_two_rat`, `Coalgebra.not_hasFiniteCoradicalFiltration_dividedPower_rat`.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Heyneman & Radford 1974](https://doi.org/10.1016/0021-8693(74)90035-0), *Reflexivity and coalgebras of finite type*


### Three-Fold Associativity of the Cotensor Product

`PaperLib.Algebra.Coalgebra.Cotensor.Associativity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/Cotensor/Associativity.lean) · 5 public theorems · 4 definitions · 754 lines

This module constructs the canonical associativity equivalence `(U □_C V) □_C W ≃ₗ[K] U □_C (V □_C W)` for bicomodules over a coalgebra `C` over a field `K`, and proves its left and right bicomodule equivariance.

**Main declarations**

- `Coalgebra.cotensorAssoc`: canonical `K`-linear equivalence `(U □_C V) □_C W ≃ₗ[K] U □_C (V □_C W)` on `Coalgebra.cotensorProduct`.
- `Coalgebra.cotensorAssoc_apply`, `Coalgebra.cotensorAssoc_symm_apply`, `Coalgebra.cotensorAssoc_def`: characteristic underlying tensor equations and definitional characterization of `Coalgebra.cotensorAssoc`.
- `Coalgebra.cotensorAssoc_lcoact`, `Coalgebra.cotensorAssoc_coact`: left `L`-comodule and right `L'`-comodule equivariance of `Coalgebra.cotensorAssoc`.

**Sources**: [Milnor & Moore 1965](https://doi.org/10.2307/1970615), *On the Structure of Hopf Algebras*; [Takeuchi 1977](https://doi.org/10.15083/00039690), *Morita theorems for categories of comodules*; [Brzeziński & Wisbauer 2003](https://doi.org/10.1017/cbo9780511546495), *Corings and Comodules*; [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*


### Cotensor Products of Bicomodules and Counital Unitors

`PaperLib.Algebra.Coalgebra.Cotensor.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/Cotensor/Basic.lean) · 21 public theorems · 7 definitions · 1,167 lines

This module develops functoriality, induced bicomodule structures, and counital unitors for the cotensor product `Coalgebra.cotensorProduct`:

1. **Functoriality**: `Coalgebra.cotensorMap` sends a right `C`-colinear map and a left `C`-colinear map to a linear map between cotensor products, preserving identities and composition.
2. **Induced bicomodule structures**: when `V` is an `(L, C)`-bicomodule and `W` is a `(C, L')`-bicomodule over a field `K`, `Coalgebra.cotensorProduct K C V W` inherits a left `L`-comodule structure (`Coalgebra.instLeftComoduleCotensorProduct`), a right `L'`-comodule structure (`Coalgebra.instComoduleCotensorProduct`), and an `(L, L')`-bicomodule structure (`Coalgebra.instBicomoduleCotensorProduct`), functorial in colinear maps.
3. **Counital unitors**: `Coalgebra.cotensorLeftSelfEquiv` establishes `C □_C W ≃ₗ[R] W`, and both `Coalgebra.cotensorLeftSelfEquiv` and `Coalgebra.cotensorSelfEquiv` intertwine the induced left and right coactions.

**Main declarations**

- `Coalgebra.cotensorMap_mem`, `Coalgebra.cotensorMap`, `Coalgebra.cotensorMap_def`, `Coalgebra.cotensorMap_apply`, `Coalgebra.cotensorMap_id`, `Coalgebra.cotensorMap_comp`: functoriality of `Coalgebra.cotensorProduct` in right- and left-colinear maps.
- `Coalgebra.lcoactCotensorLinearMap`, `Coalgebra.instLeftComoduleCotensorProduct`, `Coalgebra.coe_lcoact_cotensorProduct`, `Coalgebra.coactCotensorLinearMap`, `Coalgebra.instComoduleCotensorProduct`, `Coalgebra.coe_coact_cotensorProduct`, `Coalgebra.instBicomoduleCotensorProduct`: induced left, right, and `(L, L')`-bicomodule structures on `Coalgebra.cotensorProduct K C V W`.
- `Coalgebra.lcoact_cotensorMap`, `Coalgebra.coact_cotensorMap`: equivariance of `Coalgebra.cotensorMap` with respect to induced left and right coactions.
- `Coalgebra.lcoact_mem_cotensorProduct`, `Coalgebra.cotensorLeftSelfEquiv`, `Coalgebra.cotensorLeftSelfEquiv_def`, `Coalgebra.cotensorLeftSelfEquiv_apply`, `Coalgebra.coe_cotensorLeftSelfEquiv_symm_apply`: left counit unitor `C □_C W ≃ₗ[R] W`.
- `Coalgebra.cotensorLeftSelfEquiv_symm_lcoact`, `Coalgebra.cotensorLeftSelfEquiv_lcoact`, `Coalgebra.cotensorLeftSelfEquiv_symm_coact`, `Coalgebra.cotensorLeftSelfEquiv_coact`, `Coalgebra.cotensorSelfEquiv_rightCoact`, `Coalgebra.cotensorSelfEquiv_symm_rightCoact`, `Coalgebra.cotensorSelfEquiv_lcoact`, `Coalgebra.cotensorSelfEquiv_symm_lcoact`: coaction compatibility for the left and right counit unitors.

**Sources**: [Milnor & Moore 1965](https://doi.org/10.2307/1970615), *On the Structure of Hopf Algebras*; [Takeuchi 1977](https://doi.org/10.15083/00039690), *Morita theorems for categories of comodules*; [Brzeziński & Wisbauer 2003](https://doi.org/10.1017/cbo9780511546495), *Corings and Comodules*; [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*


### The Cotensor Coalgebra `Coalgebra.CotensorCoalgebra`

`PaperLib.Algebra.Coalgebra.Cotensor.Coalgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/Cotensor/Coalgebra.lean) · 46 public theorems · 14 definitions · 1,466 lines

This module constructs the cotensor coalgebra `Coalgebra.CotensorCoalgebra K S M` over a field `K` for an `(S, S)`-bicomodule `M` over a `K`-coalgebra `S`, together with its canonical grading, pointedness when `S = G →₀ K`, coalgebra retraction onto `S`, and induced `(S, S)`-bicomodule structure:

1. **Carrier, grading, and coalgebra structure**:
- `Coalgebra.CotensorCoalgebra K S M`: structure wrapping `⨁ n : ℕ, cotensorPower K S M n`, equipped with `AddCommGroup`, `Module K`, inclusions `Coalgebra.cotensorIncl n`, projections `Coalgebra.cotensorProj n`, and graded subspaces `Coalgebra.cotensorGrade n`.
- `Coalgebra.instCoalgebraCotensorCoalgebra`: deconcatenation coalgebra structure with comultiplication on degree `n` given by summing `(cotensorIncl ij.1 ⊗ cotensorIncl ij.2)` applied to `cotensorSplit K S M ij.1 ij.2` over `Finset.antidiagonal n`, and counit supported in degree `0` via `Coalgebra.counit ∘ cotensorPowerZeroEquiv`.
2. **Retraction, pointedness, and induced `(S, S)`-bicomodule structure**:
- `Coalgebra.cotensorInclZero : S →ₗc[K] CotensorCoalgebra K S M` and `Coalgebra.cotensorRetract : CotensorCoalgebra K S M →ₗc[K] S` with `cotensorRetract.comp cotensorInclZero = CoalgHom.id K S`, plus `Coalgebra.cotensorProjOne : CotensorCoalgebra K S M →ₗ[K] M`.
- `Coalgebra.isPointed_cotensorCoalgebra_finsupp`: `CotensorCoalgebra K (G →₀ K) M` is pointed.
- `Coalgebra.cotensorLeftComodule`, `Coalgebra.cotensorRightComodule`, `Coalgebra.cotensorBicomodule`: induced `(S, S)`-bicomodule structure via `cotensorRetract`, matching the degreewise coactions on `cotensorPower K S M n`.

**Main declarations**

- `Coalgebra.CotensorCoalgebra`, `Coalgebra.cotensorIncl`, `Coalgebra.cotensorProj`, `Coalgebra.instCoalgebraCotensorCoalgebra`, `Coalgebra.cotensorComul_cotensorIncl`, `Coalgebra.cotensorCounit_cotensorIncl`.
- `Coalgebra.cotensorInclZero`, `Coalgebra.cotensorRetract`, `Coalgebra.cotensorRetract_comp_cotensorInclZero`, `Coalgebra.cotensorProjOne`, `Coalgebra.cotensorGrade`, `Coalgebra.cotensorGrade_zero`, `Coalgebra.iSup_cotensorGrade_eq_top`, `Coalgebra.comul_mem_cotensorGrade`, `Coalgebra.isPointed_cotensorCoalgebra_finsupp`.
- `Coalgebra.cotensorLeftCoact`, `Coalgebra.cotensorRightCoact`, `Coalgebra.cotensorLeftComodule`, `Coalgebra.cotensorRightComodule`, `Coalgebra.cotensorBicomodule`, `Coalgebra.cotensorIncl_lcoact`, `Coalgebra.cotensorIncl_coact`, `Coalgebra.cotensorProj_lcoact`, `Coalgebra.cotensorProj_coact`.

**Sources**: [Nichols 1978](https://doi.org/10.1080/00927877808822306), *Bialgebras of type one*; [Radford 1982](https://doi.org/10.1016/0021-8693(82)90274-5), *On the structure of pointed coalgebras*; [Takeuchi 1977](https://doi.org/10.15083/00039690), *Morita theorems for categories of comodules*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Brzeziński & Wisbauer 2003](https://doi.org/10.1017/cbo9780511546495), *Corings and Comodules*


### Kernel Conilpotency and the Nichols–Radford Universal Property

`PaperLib.Algebra.Coalgebra.Cotensor.Cofree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/Cotensor/Cofree.lean) · 73 public theorems · 23 definitions · 1,499 lines

This module defines split coalgebra retractions (`Coalgebra.CoalgRetraction`) with their induced `(S, S)`-bicomodule structures and conilpotency of the retraction-reduced comultiplication, proves that `Coalgebra.cotensorRetract` on `Coalgebra.CotensorCoalgebra K S M` is conilpotent, and establishes the Nichols–Radford universal property over an arbitrary field `K` under standard Lean axioms, together with concrete non-degenerate rational witnesses.

**Main declarations**

- `Coalgebra.RetractionIterTensor`, `Coalgebra.retractionIterTensorMap`, `Coalgebra.retractionIterMap`, `Coalgebra.retractionIterComul`, `Coalgebra.retractionIterTensorMap_retractionIterComul_eq_zero_of_le`.
- `Coalgebra.CoalgRetraction`, `Coalgebra.CoalgRetraction.reducedComul`, `Coalgebra.CoalgRetraction.iterReducedComul`, `Coalgebra.CoalgRetraction.IsConilpotent`, `Coalgebra.CoalgRetraction.isConilpotent_iff_forall_iterComul`, `Coalgebra.cotensorCoalgRetraction`, `Coalgebra.cotensorRetract_isConilpotent`.
- `Coalgebra.cotensorLift`, `Coalgebra.cotensorLift_retract`, `Coalgebra.cotensorLift_comp_inclZero`, `Coalgebra.cotensorLift_projOne`, `Coalgebra.cotensorLift_lcoact`, `Coalgebra.cotensorLift_coact`, `Coalgebra.cotensorLift_unique`.
- `Coalgebra.cotensorCoalgebra_unit_witness`, `Coalgebra.cotensorCoalgebra_finTwo_witness`.

**Sources**: [Nichols 1978](https://doi.org/10.1080/00927877808822306), *Bialgebras of type one*; [Radford 1982](https://doi.org/10.1016/0021-8693(82)90274-5), *On the structure of pointed coalgebras*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*


### Iterated Cotensor Powers and Deconcatenation Splits

`PaperLib.Algebra.Coalgebra.Cotensor.Power` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/Cotensor/Power.lean) · 34 public theorems · 20 definitions · 1,484 lines

This module constructs the `n`-fold iterated cotensor powers `Coalgebra.cotensorPower K S M n` of an `(S, S)`-bicomodule `M` over a `K`-coalgebra `S` (with `K` a field), together with their induced `(S, S)`-bicomodule structures, low-degree linear equivalences, and coassociative, counital deconcatenation splits `Coalgebra.cotensorSplit K S M i j`:

1. **Iterated cotensor powers**:
- `Coalgebra.cotensorPower K S M n`: `0`-th power isomorphic to `S` via `Coalgebra.cotensorPowerZeroEquiv` and `(n + 1)`-st power isomorphic to `cotensorProduct K S M (cotensorPower K S M n)` via `Coalgebra.cotensorPowerSuccEquiv`, carrying `(S, S)`-bicomodule structures for all `n : ℕ`.
- `Coalgebra.cotensorPowerOneEquiv` (`cotensorPower K S M 1 ≃ₗ[K] M`) and degree-cast equivalences `Coalgebra.cotensorPowerCongr`, all intertwining left and right `S`-coactions.
2. **Deconcatenation splits**:
- `Coalgebra.cotensorSplit K S M i j`: linear maps `cotensorPower K S M (i + j) →ₗ[K] cotensorPower K S M i ⊗[K] cotensorPower K S M j` landing in `cotensorProduct K S (cotensorPower K S M i) (cotensorPower K S M j)` and intertwining left and right `S`-coactions.
- `Coalgebra.lid_counit_cotensorSplit_zero`, `Coalgebra.rid_counit_cotensorSplit_zero`, `Coalgebra.cotensorSplit_one_succ`, and `Coalgebra.cotensorSplit_coassoc`: left/right counitality, degree-`(1, n)` projection compatibility, and coassociativity.

**Main declarations**

- `Coalgebra.cotensorPower`, `Coalgebra.cotensorPowerZeroEquiv`, `Coalgebra.cotensorPowerSuccEquiv`, `Coalgebra.cotensorPowerOneEquiv`, `Coalgebra.cotensorPowerCongr`: iterated cotensor powers and canonical equivalences with left and right `S`-coaction equivariance.
- `Coalgebra.cotensorSplit`, `Coalgebra.cotensorSplit_mem_cotensorProduct`, `Coalgebra.cotensorSplit_lcoact`, `Coalgebra.cotensorSplit_coact`, `Coalgebra.cotensorSplit_one`, `Coalgebra.cotensorSplit_one_succ`, `Coalgebra.cotensorSplit_one_injective`, `Coalgebra.lid_counit_cotensorSplit_zero`, `Coalgebra.rid_counit_cotensorSplit_zero`, `Coalgebra.cotensorSplit_coassoc`, `Coalgebra.cotensorSplit_coassoc_apply`: deconcatenation splits and their comodule, counital, and coassociative laws.

**Sources**: [Nichols 1978](https://doi.org/10.1080/00927877808822306), *Bialgebras of type one*; [Radford 1982](https://doi.org/10.1016/0021-8693(82)90274-5), *On the structure of pointed coalgebras*; [Brzeziński & Wisbauer 2003](https://doi.org/10.1017/cbo9780511546495), *Corings and Comodules*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*


### Coideal Lattices, Dual Annihilators, and Sweedler's Finite Dual

`PaperLib.Algebra.Coalgebra.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/Duality.lean) · 76 public theorems · 16 definitions · 1,110 lines

This module formalizes orthogonal annihilators in `TauCeti.ConvolutionDual`, closure properties of coideals in coalgebras, orthogonal annihilator duality between subcoalgebras, coideals, two-sided convolution ideals, and unital convolution subalgebras, contravariant coalgebra functoriality of the finite dual of finitely generated projective algebras, and Sweedler's four-way characterization of Sweedler's finite dual subspace `Algebra.sweedlerFiniteDual` over a field.

**Main declarations**

- `Coalgebra.convAnnihilator`, `Coalgebra.convCoannihilator`, `Coalgebra.gc_convAnnihilator_convCoannihilator`, `Coalgebra.convCoannihilator_convAnnihilator_eq`, `Coalgebra.convAnnihilator_convCoannihilator_eq`: dual and primal orthogonal annihilators for `TauCeti.ConvolutionDual`, Galois connection, bridges to `Submodule.dualAnnihilator` and `Submodule.dualCoannihilator`, and double-annihilator identities over a field.
- `Submodule.IsCoideal.instBot`, `Submodule.IsCoideal.le_ker_counit`, `Submodule.IsCoideal.ker_counit_of_surjective`, `Submodule.IsCoideal.instKerCounitField`, `Submodule.IsCoideal.sup`, `Submodule.IsCoideal.instSup`, `Submodule.IsCoideal.iSup`, `Submodule.IsCoideal.instISup`, `Submodule.IsCoideal.sSup`, `TauCeti.Subcoalgebra.isCoideal_inf_ker_counit`: closure of coideals under `⊥`, counit kernels, suprema, and counit-kernel intersections of subcoalgebras over a field.
- `TauCeti.Subcoalgebra.convAnnihilatorIdeal`, `Submodule.IsCoideal.convAnnihilatorSubalgebra`, `Submodule.IsCoideal.quotientConvDualAlgEquiv`, `Coalgebra.subcoalgebraOfTwoSidedIdeal`, `Coalgebra.isCoideal_convCoannihilator_subalgebra`: orthogonal duality between subcoalgebras and two-sided convolution ideals and between coideals and unital convolution subalgebras, with the canonical convolution-algebra isomorphism `(C ⧸ I)* ≃ₐ[R] I^⊥`.
- `TauCeti.ConvolutionDual.mapAlgHom`, `TauCeti.ConvolutionDual.mapAlgEquiv`: contravariant coalgebra functoriality of `TauCeti.ConvolutionDual` on finitely generated projective algebras.
- `Algebra.dualLeftHit`, `Algebra.dualRightHit`, `Algebra.leftHitCyclicSubmodule`, `Algebra.rightHitCyclicSubmodule`, `Algebra.sweedlerFiniteDual`, `Algebra.mem_sweedlerFiniteDual_tfae`, `Algebra.lcoeff_zero_mem_sweedlerFiniteDual`, `Algebra.lacunaryPolyFunctional`, `Algebra.lacunaryPolyFunctional_notMem_sweedlerFiniteDual`: canonical `(A, A)`-bimodule hit actions on `Module.Dual R A`, Sweedler's finite dual `A°`, its four-way equivalence, hit-action stability, and rational polynomial witnesses.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*; [Heyneman & Sweedler 1969](https://doi.org/10.1016/0021-8693(69)90071-4), *Affine Hopf algebras, I*; [Radford 1973](https://doi.org/10.1016/0021-8693(73)90012-4), *Coreflexive coalgebras*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*


### Coalgebra, Bialgebra, and Hopf Structures on Sweedler's Finite Dual

`PaperLib.Algebra.Coalgebra.FiniteDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/FiniteDual.lean) · 88 public theorems · 17 definitions · 1,051 lines

Equips Sweedler's finite dual `Algebra.FiniteDual K A` over a field `K` with its coalgebra, bialgebra, and Hopf algebra structures, contravariant functoriality, finite-dimensional comparison with `TauCeti.ConvolutionDual`, and group-like character/units isomorphisms. Explicit witnesses over `ℚ` are provided in `PaperLib.Algebra.Coalgebra.FiniteDual.Witnesses`.

**Main declarations**

- `TensorProduct.dualDistrib_injective`, `TensorProduct.dualDistribTriple`, `TensorProduct.dualDistribTriple_injective`: injectivity of dual-tensor distribution maps.
- `Algebra.FiniteDual`, `Algebra.FiniteDual.toDualLinearMap`, `Algebra.FiniteDual.toDualLinearEquiv`, `Algebra.FiniteDual.toDualTensor`, `Algebra.FiniteDual.toDualTriple`, `Algebra.FiniteDual.exists_comul_tensor`, `Algebra.FiniteDual.instCoalgebra`, `Algebra.FiniteDual.instIsCocomm`, `Algebra.FiniteDual.equivConvolutionDual`, `Algebra.FiniteDual.mapCoalgHom`, `Algebra.FiniteDual.mapCoalgEquiv`: coalgebra API.
- `Algebra.FiniteDual.counit_mem_sweedlerFiniteDual`, `Algebra.FiniteDual.convMul_mem_sweedlerFiniteDual`, `Algebra.FiniteDual.instRing`, `Algebra.FiniteDual.instAlgebra`, `Algebra.FiniteDual.instBialgebra`, `Algebra.FiniteDual.toConvAlgHom`, `Algebra.FiniteDual.toConvLinearMapHom`, `Algebra.FiniteDual.bialgEquivConvolutionDual`, `Algebra.FiniteDual.mapBialgHom`, `Algebra.FiniteDual.mapBialgEquiv`, `Algebra.FiniteDual.antipode_mem_sweedlerFiniteDual`, `Algebra.FiniteDual.instHopfAlgebra`: bialgebra and Hopf algebra API.
- `Algebra.FiniteDual.algHomMem`, `Algebra.FiniteDual.isGroupLikeElem_iff`, `Algebra.FiniteDual.groupLikeEquivAlgHom`, `Algebra.FiniteDual.groupLikeUnitsEquivAlgHomUnits`, `Algebra.FiniteDual.groupLikeUnitsEquivSubtypeUnits`: group-like character and unit bridges.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*; [Block & Leroux 1985](https://doi.org/10.1016/0022-4049(85)90060-x), *Generalized dual coalgebras of algebras, with applications to cofree coalgebras*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*


### Explicit Witnesses for Sweedler's Finite Dual over `ℚ`

`PaperLib.Algebra.Coalgebra.FiniteDual.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/FiniteDual/Witnesses.lean) · 11 public theorems · 3 definitions · 291 lines

Provides nontrivial infinite-dimensional, negative lacunary, and noncommutative/noncocommutative finite-dimensional witnesses for Sweedler's finite dual `Algebra.FiniteDual` over `ℚ`, proved under standard Lean axioms.

**Main declarations**

- `Algebra.FiniteDual.intGroupChar`, `Algebra.FiniteDual.intGroupChar_single`, `Algebra.FiniteDual.intGroupChar_isGroupLike`, `Algebra.FiniteDual.intGroupChar_mul`, `Algebra.FiniteDual.intGroupChar_antipode`, `Algebra.FiniteDual.intGroupChar_two_witness`: group-like characters on the infinite-dimensional Hopf algebra `ℚ[ℤ]`, their evaluation, multiplicativity, antipode, and nontrivial unit witness.
- `Algebra.FiniteDual.lacunaryIntGroupFunctional`, `Algebra.FiniteDual.lacunaryIntGroupFunctional_single`, `Algebra.FiniteDual.lacunaryIntGroupFunctional_notMem_sweedlerFiniteDual`: explicit lacunary linear functional on `ℚ[ℤ]` outside `Algebra.sweedlerFiniteDual`.
- `Algebra.FiniteDual.permSignChar`, `Algebra.FiniteDual.permSignChar_single`, `Algebra.FiniteDual.permSignChar_witness`, `Algebra.FiniteDual.permFiniteDual_not_isCocomm`, `Algebra.FiniteDual.doubleFiniteDual_perm_noncomm`: order-2 group-like sign character on `ℚ[S₃]`, failure of cocommutativity of `ℚ[S₃]°`, and noncommutativity of the double finite dual `(ℚ[S₃]°)°`.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*


### Graded Coalgebras, Bounded-Below Comodule Towers, and Tensor--Limit Equivariance

`PaperLib.Algebra.Coalgebra.GradedLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/GradedLimit.lean) · 79 public theorems · 34 definitions · 1,356 lines

Layer 3 infrastructure for $\mathbb{Z}$-graded coalgebras and comodules, uniformly bounded-below towers, finite-slice tensor commutation with degreewise inverse limits, Mittag--Leffler $\lim^1$ vanishing, canonical graded limit comodules, and comodule equivariance of tensor--limit commutation.

**Main declarations**

- `TauCeti.InternalGrading.{IsBoundedBelow,IsNonneg,concentrated,degreeShift}`, `Coalgebra.IsGraded`, `TauCeti.Comodule.{IsGraded,isGraded_trivial,isGraded_tensor}`: graded coalgebra/comodule mixins.
- `TauCeti.InternalGrading.{directSumTensorEquiv,directSumSliceEquivPi,tensorProductPieceEquiv}`, `tensorProduct_piece_finite_free`, `finite_pi_shift_isBoundedBelow_finite_free`: slice reduction.
- `TauCeti.ModuleTower.{IsUniformlyBoundedBelow,gradedLevel,gradedLim,gradedTensorTower}`, `gradedTensorLimEquiv`, `gradedLimTensorEquiv`, `gradedLim_rTensor_jointly_injective`, `subsingleton_limOne_of_degreewise_surjective`, `exact_gradedLim_of_isMittagLeffler`.
- `TauCeti.ModuleTower.{gradedLimCoact,gradedLimComodule,isGraded_gradedLimComodule}`, `gradedLimπComodHom`, `gradedLimLiftComodHom`, `gradedLimπComodHom_comp_gradedLimLiftComodHom`, `gradedLimLiftComodHom_unique`: degreewise limit comodule and universal property.
- `TauCeti.ModuleTower.{gradedTensorLevelComodule,gradedTensorLevel_transition_compat}`, `isGraded_gradedTensorLevelComodule`, `gradedTensorLimComodule`, `map_coact_gradedLimTensorEquiv`, `gradedLimTensorComodHom`, `gradedLimTensorComodEquiv`.

**Sources**: [Năstăsescu & Torrecillas 1993](https://doi.org/10.21099/tkbjm/1496162273), *Graded coalgebras*; [Dăscălescu, Năstăsescu, Raianu & Van Oystaeyen 1995](https://doi.org/10.21099/tkbjm/1496162878), *Graded coalgebras and Morita-Takeuchi contexts*; [Milnor & Moore 1965](https://doi.org/10.2307/1970615), *On the Structure of Hopf Algebras*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*; [Brzeziński & Wisbauer 2003](https://doi.org/10.1017/cbo9780511546495), *Corings and Comodules*


### Iterated Multiplication, Iterated Comultiplication, and Graded Convolution

`PaperLib.Algebra.Coalgebra.Iterated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/Iterated.lean) · 31 public theorems · 3 definitions · 906 lines

This module develops iterated multiplication on tensor powers of an algebra, iterated comultiplication on tensor powers of a coalgebra, the master convolution product identity relating `iteratedMul ∘ PiTensorProduct.map f ∘ iteratedComul` to list products in `WithConv`, graded tensor projections `GradedAlgebra.piTensorProj`, connected `ℕ`-graded vanishing and degree-zero counit reduction lemmas, base change of `Bialgebra.IsConnectedGraded`, and a concrete witness on `Polynomial ℤ`.

**Main declarations**

- `Algebra.iteratedMul`, `Algebra.iteratedMul_def`, `Algebra.iteratedMul_tprod`, `Algebra.iteratedMul_zero_algebraMap₀`, `Algebra.iteratedMul_one_oneEquiv_symm`, `Algebra.iteratedMul_add`, `Algebra.iteratedMul_comp_piTensorProduct_map_algHom`: iterated `k`-fold multiplication `TensorPower R k A →ₗ[R] A` and its algebraic properties.
- `Coalgebra.iteratedComul`, `Coalgebra.iteratedComul_zero`, `Coalgebra.iteratedComul_one`, `Coalgebra.iteratedComul_succ`, `Coalgebra.iteratedComul_add`, `Coalgebra.iteratedComul_comp_coalgHom`: iterated `k`-fold comultiplication `C →ₗ[R] TensorPower R k C` and coassociative splitting.
- `Coalgebra.iteratedMul_comp_piTensorProduct_map_iteratedComul`, `Coalgebra.iteratedMul_piTensorProduct_map_iteratedComul`: master convolution identity identifying `iteratedMul R A k ∘ₗ PiTensorProduct.map f ∘ₗ iteratedComul R C k` with the ordered convolution product in `WithConv (C →ₗ[R] A)`.
- `GradedAlgebra.proj_mem`, `GradedAlgebra.proj_of_mem`, `GradedAlgebra.proj_eq_zero_of_ne`, `GradedAlgebra.piTensorProj`, `GradedAlgebra.piTensorProj_def`, `GradedAlgebra.piTensorProj_tprod`: homogeneous projection API and tensor-power projections along degree lists.
- `Bialgebra.IsConnectedGraded.piTensorProj_iteratedComul_eq_zero_of_sum_ne`, `Bialgebra.IsConnectedGraded.algHom_comp_proj_zero`, `Bialgebra.IsConnectedGraded.toConv_algHom_comp_proj_zero`, `Bialgebra.IsConnectedGraded.convProd_list_filter_ne_zero`, `Bialgebra.IsConnectedGraded.baseChange`, `Bialgebra.polynomial_int_iterated_convolution_witness`: connected graded bialgebra vanishing, degree-zero counit reduction, zero-filtering of convolution products, scalar base change, and non-degenerate witness on `ℤ[X]`.

**Sources**: [Milnor & Moore 1965](https://doi.org/10.2307/1970615), *On the Structure of Hopf Algebras*; [Takeuchi 1971](https://doi.org/10.2969/jmsj/02340561), *Free Hopf algebras generated by coalgebras*; [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*


### One-Sided Coideals, Annihilator Duality, and Convolution Endomorphisms

`PaperLib.Algebra.Coalgebra.LeftCoideal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/LeftCoideal.lean) · 63 public theorems · 16 definitions · 946 lines

Left and right coideals of an `R`-coalgebra `C` and their annihilator duality in `TauCeti.ConvolutionDual R C`, the algebra isomorphism `C* ≃ₐ[R] LeftComodEnd R C C`, closure of principal one-sided ideals, comodule extension for disjoint left coideals, and subcoalgebra dual restriction `(C* ⧸ D^⊥) ≃ₐ[K] D*`. The foundational definitions of `Coalgebra.LeftComodule`, `Coalgebra.LeftComodHom`, and `Coalgebra.LeftComodEnd` live in `PaperLib.Algebra.Coalgebra.LeftComodule`.

**Main declarations**

- `Coalgebra.IsLeftCoideal`, `Coalgebra.IsRightCoideal`, `Coalgebra.isLeftCoideal_iff_forall_mul_mem_convAnnihilator`, `Coalgebra.isRightCoideal_iff_forall_mul_mem_convAnnihilator`, `Coalgebra.isLeftCoideal_convCoannihilator_of_ideal`, `Coalgebra.isRightCoideal_convCoannihilator_of_rightMul`, `Coalgebra.isLeftCoideal_of_subcoalgebra`, `Coalgebra.IsLeftCoideal.subtypeLeftComodHom`, `Coalgebra.IsLeftCoideal.mkQLeftComodHom`, `Coalgebra.IsLeftCoideal.convAnnihilatorLeftIdeal`, `Coalgebra.IsLeftCoideal.quotientConvAnnihilatorLinearEquivDual`, `Coalgebra.IsLeftCoideal.dualQuotientLinearEquivConvAnnihilator`, `Coalgebra.IsLeftCoideal.exists_gt_finiteDimensional_quotient`: one-sided coideals and their annihilator duality.
- `Coalgebra.leftComodEndOfDual`, `Coalgebra.dualAlgEquivLeftComodEnd`, `Coalgebra.rightComodEndOfDual`, `Coalgebra.convAnnihilator_convCoannihilator_span_singleton`, `Coalgebra.convAnnihilator_convCoannihilator_rightPrincipal`, `Coalgebra.exists_leftComodEndOfDual_eq_zero_and_id`: convolution endomorphisms, principal ideal closure, and the comodule extension lemma.
- `TauCeti.Subcoalgebra.dualRestrictAlgHom`, `TauCeti.Subcoalgebra.quotientConvAnnihilatorAlgEquiv`, `Coalgebra.isLeftCoideal_subcoalgebra_iff`: subcoalgebra dual restriction and left-coideal descent.
- Witnesses: `Coalgebra.isLeftCoideal_top_rat_and_dualAlgEquiv`, `Coalgebra.exists_isLeftCoideal_and_not_isLeftCoideal_finsupp_rat`, `Coalgebra.exists_isRightCoideal_and_not_isRightCoideal_finsupp_rat`.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*


### Left Comodules, Morphisms, Endomorphisms, and Dual Actions

`PaperLib.Algebra.Coalgebra.LeftComodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/LeftComodule.lean) · 30 public theorems · 6 definitions · 403 lines

Left comodules over an `R`-coalgebra `C`, their morphisms and endomorphism algebras (`Coalgebra.LeftComodHom`, `Coalgebra.LeftComodEnd`), and the induced left `TauCeti.ConvolutionDual R C`-module structure on `Module.Dual R M`. One-sided coideals, annihilator duality, `C* ≃ₐ[R] LeftComodEnd R C C`, principal ideal closure, and comodule extension are built on top of this module in `PaperLib.Algebra.Coalgebra.LeftCoideal`.

**Main declarations**

- `Coalgebra.LeftComodule`, `Coalgebra.LeftComodule.ext`, `Coalgebra.LeftComodule.lcoassoc_apply`, `Coalgebra.LeftComodule.lcounit_apply`, `Coalgebra.LeftComodule.lid_rTensor_counit_lcoact`, `Coalgebra.LeftComodule.instSelf`, `Coalgebra.LeftComodule.lcoact_self`.
- `Coalgebra.LeftComodule.lid_rTensor_lcoact_comp`, `Coalgebra.LeftComodule.instModuleConvDual`, `Coalgebra.LeftComodule.smul_dual_apply`, `Coalgebra.LeftComodule.smul_dual_apply_eq_rTensor`, `Coalgebra.LeftComodule.instIsScalarTowerConvDual`, `Coalgebra.LeftComodule.smul_dual_self_eq_mul`.
- `Coalgebra.LeftComodHom`, `Coalgebra.LeftComodHom.id`, `Coalgebra.LeftComodHom.comp`, `Coalgebra.LeftComodHom.dualLinearMap`.
- `Coalgebra.LeftComodEnd`, `Coalgebra.LeftComodEnd.instSemiring`, `Coalgebra.LeftComodEnd.instAlgebra`, `Coalgebra.LeftComodEnd.instRing`.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*; [Brzeziński & Wisbauer 2003](https://doi.org/10.1017/cbo9780511546495), *Corings and Comodules*


### Limits, Colimits, and Sweedler's Cofree Coalgebra

`PaperLib.Algebra.Coalgebra.Limits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/Limits.lean) · 56 public theorems · 39 definitions · 1,397 lines

Constructs all small limits and colimits of coalgebras over a field `K` (and coproducts and coequalizers over general commutative rings), together with Sweedler's cofree coalgebra on a vector space and explicit non-vacuity and separation witnesses over `ℚ`:

1. **Equalizers (`Coalgebra.equalizerSubcoalgebra`, `Coalgebra.equalizerIncl`)**: the largest subcoalgebra of `C` contained in `LinearMap.eqLocus f.toLinearMap g.toLinearMap`, with universal equivalence `Coalgebra.equalizerLiftEquiv`.
2. **Sweedler's cofree coalgebra (`Coalgebra.Cofree`, `Coalgebra.cofreeCounit`, `Coalgebra.cofreeLift`)**: carved out of `Algebra.FiniteDual K (FreeAlgebra K (Module.Dual K V))` as the largest subcoalgebra whose elements restrict on `FreeAlgebra.ι K` to evaluations at vectors of `V`, with universal equivalence `Coalgebra.cofreeLiftEquiv`.
3. **Products (`Coalgebra.Product`, `Coalgebra.productProj`)**: the largest subcoalgebra of `Coalgebra.Cofree K (∀ i, C i)` on which each coordinate projection `LinearMap.proj i ∘ₗ Coalgebra.cofreeCounit K (∀ j, C j)` preserves `counit` and `comul`, with universal equivalence `Coalgebra.productLiftEquiv`.
4. **Coproducts (`Coalgebra.instCoalgebraDirectSum`, `Coalgebra.coproductIncl`)**: the direct-sum coalgebra `⨁ i, C i` over any commutative semiring `R`, with universal equivalence `Coalgebra.coproductDescEquiv`.
5. **Coequalizers (`Coalgebra.coequalizerCoideal`, `Coalgebra.coequalizerProj`)**: the quotient `D ⧸ LinearMap.range (f.toLinearMap - g.toLinearMap)` over any commutative ring `R`, with universal equivalence `Coalgebra.coequalizerDescEquiv`.
6. **Categorical completeness and cocompleteness (`CoalgCat`)**: `HasEqualizers`, `HasProducts`, `HasLimits`, `HasCoequalizers`, `HasCoproducts`, and `HasColimits` for `CoalgCat.{v, u} K`.
7. **Witnesses over `ℚ`**: infinite-dimensionality and group-like separation for `Cofree ℚ ℚ`, comparison of binary products `Product ℚ (fun _ : Fin 2 ↦ ℚ) ≃ₗc[ℚ] ℚ` and `Product ℚ (fun _ : Fin 2 ↦ (Fin 2 →₀ ℚ))` against coproducts, and strict containment `equalizerSubcoalgebra f g < LinearMap.eqLocus f.toLinearMap g.toLinearMap` on `Fin 3 →₀ ℚ`.

**Main declarations**

- `Coalgebra.equalizerSubcoalgebra`, `Coalgebra.equalizerIncl`, `Coalgebra.equalizer_condition`, `Coalgebra.equalizerLift`, `Coalgebra.equalizerLiftEquiv`.
- `Coalgebra.cofreeSubmodule`, `Coalgebra.cofreeSubcoalgebra`, `Coalgebra.Cofree`, `Coalgebra.cofreeCounit`, `Coalgebra.cofreeLift`, `Coalgebra.cofreeCounit_comp_cofreeLift`, `Coalgebra.cofreeLiftEquiv`.
- `Coalgebra.productSubcoalgebra`, `Coalgebra.Product`, `Coalgebra.productProj`, `Coalgebra.productLift`, `Coalgebra.productLiftEquiv`.
- `Coalgebra.instCoalgebraDirectSum`, `Coalgebra.coproductIncl`, `Coalgebra.coproductDesc`, `Coalgebra.coproductDescEquiv`.
- `Coalgebra.coequalizerCoideal`, `Coalgebra.instIsCoidealCoequalizerCoideal`, `Coalgebra.coequalizerProj`, `Coalgebra.coequalizerDesc`, `Coalgebra.coequalizerDescEquiv`.
- `CoalgCat.instHasEqualizers`, `CoalgCat.instHasProducts`, `CoalgCat.instHasLimits`, `CoalgCat.instHasCoequalizers`, `CoalgCat.instHasCoproducts`, `CoalgCat.instHasColimits`.
- Witnesses: `Coalgebra.nontrivial_cofree_rat`, `Coalgebra.not_finiteDimensional_cofree_rat`, `Coalgebra.productFinTwoRatEquiv`, `Coalgebra.nontrivial_product_fin_two_setLike_rat`, `Coalgebra.equalizerSubcoalgebra_lt_eqLocus_witness_rat`.

**Sources**: [Block & Leroux 1985](https://doi.org/10.1016/0022-4049(85)90060-x), *Generalized dual coalgebras of algebras, with applications to cofree coalgebras*; [Fox 1993](https://doi.org/10.1016/0022-4049(93)90038-u), *The construction of cofree coalgebras*; [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*


### Linear Shelves, Linear Racks, and Lebed's Braiding Theorem

`PaperLib.Algebra.Coalgebra.LinearRack` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/LinearRack.lean) · 51 public theorems · 9 definitions · 961 lines

This module develops the coalgebraic theory of linear shelves, linear racks, and Lebed's braiding construction over arbitrary commutative semirings:

1. **Linear shelves and linear racks (`Coalgebra.IsLinearShelf`, `Coalgebra.IsLinearRack`, `Coalgebra.IsLinearRackHom`)**: coalgebraic self-distributivity `(u ◁ v) ◁ w = (u ◁ w_{(1)}) ◁ (v ◁ w_{(2)})`, twisted rack invertibility `(u ◁ v_{(2)}) ◁⁻¹ v_{(1)} = ε(v) • u = (u ◁⁻¹ v_{(2)}) ◁ v_{(1)}`, automatic preservation of `invAct` by linear rack homomorphisms (`Coalgebra.IsLinearRackHom.invAct`), and uniqueness of `invAct` (`Coalgebra.IsLinearRack.invAct_unique`).
2. **Lebed's braiding (`Coalgebra.IsLinearShelf.braiding`, `Coalgebra.IsLinearShelf.isBraidedYBE`, `Coalgebra.IsLinearRack.braidingEquiv`, `Coalgebra.IsLinearRack.isBraidedYBEOperator`)**: the braiding `u ⊗ v ↦ v_{(1)} ⊗ (u ◁ v_{(2)})`, Lebed's theorem that every linear shelf on a cocommutative coalgebra yields a braided Yang–Baxter solution, two-sided invertibility for linear racks without assuming cocommutativity, and functoriality under linear rack homomorphisms (`Coalgebra.IsLinearRackHom.isBraidedYBEHom`).
3. **Canonical models and `[Nontrivial]` witnesses**: the trivial linear rack on any coalgebra (`Coalgebra.trivialLinearRackAct`), permutation linear racks on set-like coalgebras `X →₀ R` (`Finsupp.permLinearRackAct`), and the right-projection linear shelf (`Coalgebra.rightProjLinearShelfAct`) witnessing on `Fin 2 →₀ ℤ` that `Coalgebra.IsLinearShelf` is strictly weaker than `Coalgebra.IsLinearRack`.

**Main declarations**

- `Coalgebra.IsLinearShelf`, `Coalgebra.IsLinearRack`, `Coalgebra.IsLinearRack.invAct_unique`, `Coalgebra.IsLinearRackHom`, `Coalgebra.IsLinearRackHom.invAct`.
- `Coalgebra.IsLinearShelf.braiding`, `Coalgebra.IsLinearShelf.isBraidedYBE`, `Coalgebra.IsLinearRack.braidingInv`, `Coalgebra.IsLinearRack.braidingEquiv`, `Coalgebra.IsLinearRack.isBraidedYBEOperator`, `Coalgebra.IsLinearRackHom.isBraidedYBEHom`.
- `Coalgebra.trivialLinearRackAct`, `Coalgebra.isLinearRack_trivial`, `Coalgebra.braiding_trivialLinearRackAct`, `Finsupp.permLinearRackAct`, `Finsupp.isLinearRack_permLinearRackAct`, `Coalgebra.rightProjLinearShelfAct`, `Coalgebra.isLinearShelf_rightProjLinearShelfAct`, `Finsupp.not_exists_isLinearRack_rightProjLinearShelfAct_fin_two`, `Finsupp.not_exists_isLinearRack_rightProjLinearShelfAct_fin_two_rat`.

**Sources**: [Lebed 2013](https://doi.org/10.1016/j.jalgebra.2013.06.009), *Homologies of algebraic structures via braidings and quantum shuffles*; [Andruskiewitsch & Graña 2003](https://doi.org/10.1016/s0001-8708(02)00071-3), *From racks to pointed Hopf algebras*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Majid 1995](https://doi.org/10.1017/cbo9780511613104), *Foundations of Quantum Group Theory*


### Matrix Coalgebras, Divided Power Coalgebras, and Trigonometric Coalgebras

`PaperLib.Algebra.Coalgebra.MatrixDividedPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/MatrixDividedPower.lean) · 103 public theorems · 19 definitions · 1,271 lines

This module constructs the three coordinate coalgebra models over commutative semirings and commutative rings, proves their coalgebra axioms and cocommutativity criteria, and identifies their convolution dual algebras (`TauCeti.ConvolutionDual`) and group-like / skew-primitive / subcoalgebra structures:

1. **Matrix coalgebra (`Coalgebra.MatrixCoalgebra n R`)**: isolates the matrix coalgebra structure `Δ(e_{i, j}) = ∑ k, e_{i, k} ⊗ e_{k, j}`, `ε(A) = Matrix.trace A` from `Pi.instCoalgebraStruct` on `Matrix n n R`, proves `IsCocomm ↔ Subsingleton n ∨ Subsingleton R`, and builds `MatrixCoalgebra.convDualAlgEquiv : TauCeti.ConvolutionDual R (MatrixCoalgebra n R) ≃ₐ[R] Matrix n n R`.
2. **Divided power coalgebra (`Coalgebra.DividedPower R`)**: isolates the divided-power coalgebra `Δ(x^{(n)}) = ∑_{k = 0}^n x^{(k)} ⊗ x^{(n - k)}`, `ε(x^{(n)}) = δ_{n, 0}` from `Finsupp.instCoalgebra` on `ℕ →₀ R`, constructs its coaugmentation `coaugCoalgHom`, group-like element `x^{(0)}`, skew-primitive generator `x^{(1)}`, exhausting truncation subcoalgebras `truncSubcoalgebra R N`, and `DividedPower.convDualAlgEquiv : TauCeti.ConvolutionDual R (DividedPower R) ≃ₐ[R] PowerSeries R`.
3. **Trigonometric coalgebra (`Coalgebra.TrigCoalgebra R`)**: free rank-`2` cocommutative `R`-coalgebra on `cosGen R` ($c$) and `sinGen R` ($s$) with `Δ(c) = c ⊗ c - s ⊗ s`, `Δ(s) = s ⊗ c + c ⊗ s`, `ε(c) = 1`, `ε(s) = 0`, group-like elements `c ± i • s` when `i ^ 2 = -1`, and simplicity (`D = ⊥ ∨ D = ⊤`) over `ℝ`.

**Main declarations**

- `Coalgebra.MatrixCoalgebra`, `Coalgebra.MatrixCoalgebra.ofMatrix`, `Coalgebra.MatrixCoalgebra.stdBasis`, `Coalgebra.MatrixCoalgebra.basis`, `Coalgebra.MatrixCoalgebra.finrank_matrixCoalgebra`, `Coalgebra.MatrixCoalgebra.instCoalgebra`, `Coalgebra.MatrixCoalgebra.isCocomm_iff`, `Coalgebra.MatrixCoalgebra.isCocomm_iff_card_le_one`, `Coalgebra.MatrixCoalgebra.not_isCocomm_fin_two`, `Coalgebra.MatrixCoalgebra.convDualAlgEquiv`: matrix coalgebra, cocommutativity, and dual matrix algebra isomorphism.
- `Coalgebra.DividedPower`, `Coalgebra.DividedPower.ofFinsupp`, `Coalgebra.DividedPower.dpBasis`, `Coalgebra.DividedPower.coeff`, `Coalgebra.DividedPower.basis`, `Coalgebra.DividedPower.instCoalgebra`, `Coalgebra.DividedPower.instIsCocomm`, `Coalgebra.DividedPower.coaugCoalgHom`, `Coalgebra.DividedPower.isGroupLikeElem_dpBasis_zero`, `Coalgebra.DividedPower.dpBasisZeroGroupLike`, `Coalgebra.DividedPower.isSkewPrimitiveElem_dpBasis_one`, `Coalgebra.DividedPower.truncSubcoalgebra`, `Coalgebra.DividedPower.iSup_truncSubcoalgebra`, `Coalgebra.DividedPower.iUnion_truncSubcoalgebra`, `Coalgebra.DividedPower.convDualAlgEquiv`: divided power coalgebra, truncation filtration, and formal power series convolution dual isomorphism.
- `Coalgebra.TrigCoalgebra`, `Coalgebra.TrigCoalgebra.cosGen`, `Coalgebra.TrigCoalgebra.sinGen`, `Coalgebra.TrigCoalgebra.basis`, `Coalgebra.TrigCoalgebra.finrank_trigCoalgebra`, `Coalgebra.TrigCoalgebra.instCoalgebra`, `Coalgebra.TrigCoalgebra.instIsCocomm`, `Coalgebra.TrigCoalgebra.isGroupLikeElem_cosGen_add_smul_sinGen`, `Coalgebra.TrigCoalgebra.isGroupLikeElem_cosGen_sub_smul_sinGen`, `Coalgebra.TrigCoalgebra.not_isGroupLikeElem_trigCoalgebra_real`, `Coalgebra.TrigCoalgebra.instIsEmptyGroupLikeTrigCoalgebraReal`, `Coalgebra.TrigCoalgebra.finrank_subcoalgebra_ne_one_trigCoalgebra_real`, `Coalgebra.TrigCoalgebra.eq_bot_or_eq_top_subcoalgebra_trigCoalgebra_real`: trigonometric coalgebra, group-like elements, and simplicity over `ℝ`.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*


### Cosimple, Cosemisimple, and Pointed Coalgebras; Heyneman–Radford Injectivity

`PaperLib.Algebra.Coalgebra.Pointed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/Pointed.lean) · 30 public theorems · 4 definitions · 1,283 lines

This module develops the structural theory of cosimple, cosemisimple, and pointed coalgebras over a field `K` under standard Lean axioms, building on Sweedler's wedge product and the coradical filtration:

1. **Cosimple and cosemisimple coalgebras (`Coalgebra.IsCosimple`, `Coalgebra.IsCosemisimple`)**: equivalence with `IsAtom (⊤ : TauCeti.Subcoalgebra K C)`, automatic finite-dimensionality, cosimplicity of subcoalgebras, cosimplicity of `MatrixCoalgebra n K` for `[Nonempty n]`, pointedness criterion `IsPointed K (MatrixCoalgebra n K) ↔ Fintype.card n ≤ 1`, and cosemisimplicity and pointedness of group-like coalgebras `G →₀ K`.
2. **Tensor kernels, wedge preimages, and Heyneman–Radford injectivity**: the field-level tensor kernel formula `Coalgebra.ker_tensorProduct_map`, preimage formula `Coalgebra.wedge_eq_comap_comul`, wedge-exhaustion bound `Coalgebra.coradical_le_of_iSup_wedge_eq_top`, coideal image stability `CoalgHom.isCoideal_map`, wedge pushforward `CoalgHom.map_wedge_le`, and the Heyneman–Radford coalgebra injectivity theorem `CoalgHom.injective_iff_injOn_coradicalFiltration_one`.
3. **Closure properties of pointed coalgebras and `Coalgebra.pointedPart`**: characterization `isPointed_iff_coradical_eq_groupLikeSetSpan`, stability under subcoalgebras, surjections (`coradical_le_map_of_surjective`, `IsPointed.of_surjective`), nonnegatively graded coalgebras with group-like degree-`0` part (`IsPointed.of_graded`), cocommutative coalgebras over algebraically closed fields (`IsPointed.of_isCocomm_isAlgClosed`), the largest pointed subcoalgebra `Coalgebra.pointedPart`, and directed exhaustion by finite-dimensional pointed subcoalgebras.

**Main declarations**

- `Coalgebra.IsCosimple`, `Coalgebra.isCosimple_def`, `Coalgebra.isCosimple_iff`, `Coalgebra.IsCosimple.finiteDimensional`, `Coalgebra.isCosimple_subcoalgebra_iff_isAtom`, `Coalgebra.isCosimple_matrixCoalgebra`, `Coalgebra.isPointed_matrixCoalgebra_iff`, `Coalgebra.isPointed_matrixCoalgebra_iff_card_eq_one`, `Coalgebra.IsCosemisimple`, `Coalgebra.isCosemisimple_def`, `Coalgebra.isCosemisimple_iff`, `Coalgebra.isCosemisimple_finsupp`, `Coalgebra.isPointed_iff_coradical_eq_groupLikeSetSpan`, `Coalgebra.isPointed_finsupp`.
- `Coalgebra.ker_tensorProduct_map`, `Coalgebra.wedge_eq_comap_comul`, `Coalgebra.coradical_le_of_iSup_wedge_eq_top`, `CoalgHom.isCoideal_map`, `CoalgHom.map_wedge_le`, `CoalgHom.injective_iff_injOn_coradicalFiltration_one`.
- `Coalgebra.coradical_le_map_of_surjective`, `Coalgebra.IsPointed.subcoalgebra`, `Coalgebra.IsPointed.of_surjective`, `Coalgebra.coradical_eq_map_of_surjective_of_isPointed`, `Coalgebra.IsPointed.of_graded`, `Coalgebra.IsPointed.of_isCocomm_isAlgClosed`, `Coalgebra.pointedPart`, `Coalgebra.pointedPart_def`, `Coalgebra.isPointed_pointedPart`, `Coalgebra.le_pointedPart_iff`, `Coalgebra.pointedPart_eq_top_iff`, `Coalgebra.sSup_finiteDimensional_pointedSubcoalgebras_eq_top`, `Coalgebra.directedOn_finiteDimensional_pointedSubcoalgebras`.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Heyneman & Radford 1974](https://doi.org/10.1016/0021-8693(74)90035-0), *Reflexivity and coalgebras of finite type*; [Radford 1982](https://doi.org/10.1016/0021-8693(82)90274-5), *On the structure of pointed coalgebras*; [Larson & Radford 1988](https://doi.org/10.1016/0021-8693(88)90107-x), *Finite dimensional cosemisimple Hopf algebras in characteristic 0 are semisimple*; [Sweedler 1967](https://doi.org/10.1090/s0002-9904-1967-11677-x), *Cocommutative Hopf algebras with antipode*; [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*


### Pointed Coalgebra Retractions and the Coreflective Category `PointedCoalgCat K`

`PaperLib.Algebra.Coalgebra.PointedCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/PointedCategory.lean) · 10 public theorems · 13 definitions · 1,079 lines

This module builds on `PaperLib.Algebra.Coalgebra.Pointed` and `PaperLib.Algebra.Coalgebra.Limits` to establish two main results for pointed coalgebras over an arbitrary field `K` under standard Lean axioms:

1. **Coradical coalgebra retractions (`Coalgebra.IsPointed.exists_coradical_retraction`)**: canonical equivalence `(GroupLike K C →₀ K) ≃ₗc[K] coradical K C` for pointed coalgebras, and existence of a coalgebra retraction `C →ₗc[K] coradical K C` (and onto `GroupLike K C →₀ K`) proved via finite-dimensional orthogonal idempotent lifting modulo nilpotent ideals and Zorn's lemma.
2. **The coreflective category `Coalgebra.PointedCoalgCat K`**: full faithful forgetful functor to `CoalgCat K`, right adjoint `coreflector` via `pointedPart`, `CategoryTheory.Coreflective` instance, and resulting completeness and cocompleteness (`HasLimits`, `HasColimits`), accompanied by concrete rational witnesses.

**Main declarations**

- `Coalgebra.IsPointed.groupLikeFinsuppEquivCoradical`, `Coalgebra.IsPointed.coe_groupLikeFinsuppEquivCoradical_single`, `Coalgebra.IsPointed.exists_coradical_retraction`, `Coalgebra.IsPointed.exists_groupLike_retraction`.
- `Coalgebra.PointedCoalgCat`, `Coalgebra.PointedCoalgCat.of`, `Coalgebra.PointedCoalgCat.Hom`, `Coalgebra.PointedCoalgCat.ofHom`, `Coalgebra.PointedCoalgCat.forgetToCoalgCat`, `Coalgebra.PointedCoalgCat.coreflector`, `Coalgebra.PointedCoalgCat.adjunction`, `Coalgebra.PointedCoalgCat.instCoreflective`, `Coalgebra.PointedCoalgCat.instHasLimits`, `Coalgebra.PointedCoalgCat.instHasColimits`.
- `Coalgebra.isCosimple_and_not_isPointed_matrixCoalgebra_fin_two_rat`, `Coalgebra.isCosimple_and_isPointed_matrixCoalgebra_fin_one_rat`, `Coalgebra.pointedPart_matrix_bot_and_finsupp_top_rat`, `Coalgebra.exists_coradical_retraction_pointedPrimitive_fin_one_rat`.

**Sources**: [Radford 1982](https://doi.org/10.1016/0021-8693(82)90274-5), *On the structure of pointed coalgebras*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*


### Pointed Primitive Coalgebras and Their Trivial Square-Zero Convolution Duals

`PaperLib.Algebra.Coalgebra.PointedPrimitive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/PointedPrimitive.lean) · 61 public theorems · 13 definitions · 661 lines

This module constructs the canonical pointed primitive coalgebra `Coalgebra.PointedPrimitive R I` over a commutative semiring `R` indexed by `I`, with basis `{g} ∪ {x_i | i ∈ I}`, `Δ(g) = g ⊗ g`, `Δ(x_i) = x_i ⊗ g + g ⊗ x_i`, `ε(g) = 1`, and `ε(x_i) = 0`. Over a field `K` with `I` infinite, it separates finite Loewy length / finite coradical filtration (`C = C₁`, `J(C*)^2 = 0`, `C*` local semiprimary) from finite-dimensionality (`C`, `C*` infinite-dimensional, `J(C*)` not finitely generated).

**Main declarations**

- `Coalgebra.PointedPrimitive`, `toFinsuppLinearEquiv`, `basis`, `g`, `prim`, `coordPrim`: carrier wrapping `Option I →₀ R`, coordinate equivalence, canonical basis, and generators.
- `instCoalgebra`, `instIsCocomm`, `isGroupLikeElem_g`, `gGroupLike`, `isSkewPrimitiveElem_prim`: coassociative, counital, cocommutative coalgebra structure and generator classification.
- `convDualAlgEquivTrivSqZeroExt`, `evalGAlgHom`, `evalGAlgHom_surjective`: explicit isomorphism `TauCeti.ConvolutionDual R (PointedPrimitive R I) ≃ₐ[R] TrivSqZeroExt R (I → R)` and `g`-eval.
- `instIsLocalRingConvDual`, `jacobson_convDual_eq_ker_evalGAlgHom`, `jacobson_sq_eq_bot`, `quotientJacobsonAlgEquiv`, `isSemisimpleRing_quotient_jacobson_convDual`, `instIsSemiprimaryRingConvDual`: locality, square-zero Jacobson radical, and semisimple quotient.
- `subcoalgebraG`, `g_mem_of_ne_bot`, `subcoalgebraG_le_of_ne_bot`, `isAtom_subcoalgebraG`, `eq_subcoalgebraG_of_isAtom`: uniqueness of the atomic subcoalgebra `K · g`.
- `not_finite_of_infinite`, `not_finite_convDual_of_infinite`, `not_fg_jacobson_of_infinite`, `finite_iff_finite`, `finite_convDual_iff_finite`, `fg_jacobson_iff_finite`, `rat_nat_witness`, `rat_fin_one_witness`: finiteness criteria and concrete separation witnesses over `ℚ`.

**Sources**: [Taft & Wilson 1974](https://doi.org/10.1016/0021-8693(74)90107-0), *On antipodes in pointed Hopf algebras*; [Radford 1982](https://doi.org/10.1016/0021-8693(82)90274-5), *On the structure of pointed coalgebras*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Heyneman & Radford 1974](https://doi.org/10.1016/0021-8693(74)90035-0), *Reflexivity and coalgebras of finite type*; [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*


### Rational Submodules of Convolution-Dual Modules and Radford's Corner Coalgebra

`PaperLib.Algebra.Coalgebra.RationalCorner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/RationalCorner.lean) · 46 public theorems · 7 definitions · 842 lines

This module develops two foundational constructions for modules over the convolution dual algebra `TauCeti.ConvolutionDual R C` of a coalgebra `C`:

1. **Rational submodule (`Coalgebra.IsRationalElem`, `Coalgebra.ratSubmodule`)**: for any left `TauCeti.ConvolutionDual R C`-module `M`, the submodule `ratSubmodule R C M` of elements `m : M` whose `C*`-action is given by a finite sum `f • m = ∑ i, f(cᵢ) • mᵢ` (`cᵢ ∈ C`, `mᵢ ∈ M`). Over a field `K`, every cyclic submodule `span C* {m}` (`m ∈ ratSubmodule K C M`) is finite-dimensional over `K`, hence `ratSubmodule K C M` is semiartinian (`instIsSemiartinianRatSubmodule`). If `ratSubmodule K C C* = ⊤`, then both `C*` and `C` are finite-dimensional over `K`. Conversely, every element annihilated by the dual annihilator ideal `D^⊥` of a finite-dimensional subcoalgebra `D` is rational, so `ratSubmodule K C M = ⊤` whenever `C` is finite-dimensional.
2. **Radford's corner coalgebra (`Coalgebra.cornerProj`, `Coalgebra.CornerCoalgebra`)**: for an idempotent `e : TauCeti.ConvolutionDual R C` (`he : IsIdempotentElem e`), the commuting left and right comodule contractions define an idempotent projection `cornerProj e : C →ₗ[R] C` whose image `CornerCoalgebra he` carries a canonical `R`-coalgebra structure (with counit `e` and projected comultiplication `(p ⊗ p) ∘ Δ`) whose convolution dual is canonically isomorphic as an `R`-algebra to the Peirce corner ring `he.Corner` (`Coalgebra.cornerCoalgebraDualAlgEquiv`).

**Main declarations**

- `Coalgebra.IsRationalElem`, `Coalgebra.isRationalElem_def`, `Coalgebra.ratSubmodule`, `Coalgebra.ratSubmodule_def`, `Coalgebra.mem_ratSubmodule_iff`, `Coalgebra.map_ratSubmodule_le`: rational elements, the rational submodule, and functoriality.
- `Coalgebra.finite_span_singleton_of_mem_ratSubmodule`, `Coalgebra.isSemiartinian_span_singleton_of_mem_ratSubmodule`, `Coalgebra.instIsSemiartinianRatSubmodule`, `Coalgebra.finite_convDual_of_ratSubmodule_eq_top`, `Coalgebra.finite_of_ratSubmodule_eq_top`, `Coalgebra.mem_ratSubmodule_of_annihilated_by_finiteDimensional_subcoalgebra`, `Coalgebra.ratSubmodule_eq_top_of_finite`: finite-dimensionality of rational cyclic submodules, semiartinianness of `ratSubmodule`, finiteness from rationality of `C*`, and rationality from annihilation by `D^⊥`.
- `Coalgebra.cornerProj`, `Coalgebra.cornerProj_def`, `Coalgebra.cornerProj_apply`, `Coalgebra.rightComodEndOfDual_comp_leftComodEndOfDual_comm`, `Coalgebra.cornerProj_comp_cornerProj`, `Coalgebra.eval_cornerProj`, `Coalgebra.map_cornerProj_comul_comp_cornerProj`: the corner projection and its idempotence, evaluation, and coproduct identities.
- `Coalgebra.CornerCoalgebra`, `Coalgebra.CornerCoalgebra.proj`, `Coalgebra.CornerCoalgebra.incl`, `Coalgebra.CornerCoalgebra.instCoalgebra`, `Coalgebra.cornerCoalgebraDualAlgEquiv`: Radford's corner coalgebra `e ⇀ C ↼ e` and the canonical algebra isomorphism `(e ⇀ C ↼ e)* ≃ₐ[R] e C* e`.
- Witnesses: `Coalgebra.ratSubmodule_rat_eq_top`, `Coalgebra.one_notMem_ratSubmodule_finsupp_nat_rat`, `Coalgebra.cornerCoalgebra_one_rat_nontrivial`, `Coalgebra.cornerCoalgebra_zero_rat_subsingleton`.

**Sources**: [Radford 1973](https://doi.org/10.1016/0021-8693(73)90012-4), *Coreflexive coalgebras*; [Radford 1977](https://doi.org/10.1016/0021-8693(77)90400-8), *Finiteness conditions for a Hopf algebra with a nonzero integral*; [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*; [Brzeziński & Wisbauer 2003](https://doi.org/10.1017/cbo9780511546495), *Corings and Comodules*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*


### Relative Coalgebra Homomorphisms

`PaperLib.Algebra.Coalgebra.Relative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/Relative.lean) · 35 public theorems · 11 definitions · 793 lines

This module develops `(R, A)`-relative coalgebra homomorphisms `f : H →ₗ[R] G` from an `R`-coalgebra `H` to an `A`-coalgebra `G`, where `A` is a commutative `R`-algebra.

**Main declarations**

- `Coalgebra.IsRelativeCoalgHom`, `Coalgebra.isRelativeCoalgHom_def`, `Coalgebra.isRelativeCoalgHom_iff`, `Coalgebra.IsRelativeCoalgHom.toCoalgHom`, `Coalgebra.isRelativeCoalgHom_liftBaseChangeEquiv_symm`, `Coalgebra.isRelativeCoalgHom_symm_iff`, `Coalgebra.relativeCoalgHomEquiv`, `Coalgebra.baseChangeTensorMap`, `Coalgebra.isRelativeCoalgHom_iff_apply`: definition, adjunction equivalence, and pointwise law.
- `LinearMap.isAlgHom_iff_liftBaseChange`, `AlgHom.isAlgHom_liftBaseChange_iff`, `LinearMap.liftBaseChange_mem_iff`, `LinearMap.liftBaseChange_graded_iff`: algebra/grading compatibility under `liftBaseChange`.
- `Coalgebra.baseChangeCoalgHom`, `Coalgebra.cancelBaseChangeCoalgEquiv`: base-change functoriality.
- `Coalgebra.IsRelativeCoalgHom.comp_coalgHom_left`, `Coalgebra.IsRelativeCoalgHom.comp_coalgHom_right`, `Coalgebra.IsRelativeCoalgHom.baseChange_left`, `Coalgebra.IsRelativeCoalgHom.map_tensor_left`, `Coalgebra.IsBaseChangeTensorModule`, `Coalgebra.IsBaseChangeTensorCoalgebra`, `Coalgebra.IsRelativeCoalgHom.lTensor_baseChange`, `Coalgebra.IsRelativeCoalgHom.comp_relative`: composition and base-change laws (with scoped instances in `Coalgebra.BaseChangeTensor`).
- `Coalgebra.IsRelativeCoalgHom.toBialgHom`, `Coalgebra.IsRelativeCoalgHom.comp_antipode`, `Coalgebra.IsRelativeCoalgHom.map_antipode`: antipode preservation for Hopf-algebra homs.
- `Coalgebra.polynomial_int_relativeCoalgHom_witness`, `Coalgebra.polynomial_int_not_isRelativeCoalgHom_witness`: `Polynomial ℤ` witnesses.

**Sources**: [Takeuchi 1979](https://doi.org/10.1016/0021-8693(79)90093-0), *Relative Hopf modules—Equivalences and freeness criteria*; [Brzeziński & Wisbauer 2003](https://doi.org/10.1017/cbo9780511546495), *Corings and Comodules*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Takeuchi's Lemma, Right-Coideal Character Extension, and Pointed Coalgebras

`PaperLib.Algebra.Coalgebra.Takeuchi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/Takeuchi.lean) · 28 public theorems · 6 definitions · 1,185 lines

This module develops Takeuchi's convolution-invertibility criterion (Takeuchi 1971, Lemma 14), the classification of right-colinear endomorphisms of the regular right comodule `(C, Δ)`, the coradical extension theorem for right coideals, and pointed coalgebras on `Coalgebra.coradical`:

1. **Takeuchi's convolution-invertibility criterion**:
- `Coalgebra.isUnit_convDual_iff_isUnit_dualRestrict_coradical`: a functional `f : C*` on a `K`-coalgebra `C` is convolution-invertible iff its restriction to `coradical K C` is convolution-invertible.
- `Coalgebra.isUnit_convDual_iff_forall_simpleSubcoalgebra`: equivalently, its restriction to every simple subcoalgebra `S : SimpleSubcoalgebra K C` is convolution-invertible.
2. **Right-colinear endomorphisms of `(C, Δ)`**:
- `Coalgebra.rightComodEndOfDual_counit_comp` and `Coalgebra.dualEquivRightComodEnd`: every right `C`-comodule endomorphism `U : TauCeti.Comodule.Hom R C C C` has the unique form `rightComodEndOfDual (WithConv.toConv (Coalgebra.counit ∘ₗ U.toLinearMap))`.
- `Coalgebra.bijective_rightComodEndOfDual_iff_isUnit` and `Coalgebra.bijective_rightComodEnd_iff_isUnit_counit_comp`: a right-colinear endomorphism is bijective iff its associated functional is convolution-invertible.
3. **Right coideals, coradical intersection, simple-subcoalgebra extension, and main TFAE**:
- `Coalgebra.inf_coradical_ne_bot_of_isRightCoideal_ne_bot`: every nonzero right coideal meets `coradical K C` nontrivially.
- `Coalgebra.isRightCoideal_inf_coradical_eq_iSup`: `B ⊓ Corad(C) = ⨆ S, B ⊓ S`.
- `Coalgebra.rightCoidealCoact` and `Coalgebra.rightCoidealEval`: the induced right coaction and evaluation map `j_t : B →ₗ[K] C` for a right coideal `B` and `t : B →ₗ[K] K`, with `counit_rightCoidealEval`, `rightComodEndOfDual_eq_rightCoidealEval_of_extends`, `isRightCoideal_ker_rightCoidealEval`, and `rightCoidealEval_mem_subcoalgebra`.
- `Coalgebra.rightCoidealEval_injective_tfae`: four-way `List.TFAE` equivalence between injectivity of `rightCoidealEval hB t`, injectivity on `B ⊓ Corad(C)`, extension of `t` to a convolution-invertible functional `f : C*`, and extension of `rightCoidealEval hB t` to a bijective right-colinear endomorphism of `C`.
4. **Pointed coalgebras (`Coalgebra.IsPointed`)**:
- `Coalgebra.IsPointed`: every simple subcoalgebra has `K`-dimension `1`, with `isPointed_def`, `isPointed_iff`, `coradical_eq_groupLikeSetSpan_of_isPointed`, and `rightCoidealEval_injective_iff_of_isPointed`.
- Non-vacuity and separating witnesses on `Fin 2 →₀ ℚ`, `TrigCoalgebra ℝ`, and `PointedPrimitive ℚ (Fin 1)`.

**Main declarations**

- `Coalgebra.isUnit_convDual_iff_isUnit_dualRestrict_coradical`, `Coalgebra.isUnit_convDual_iff_forall_simpleSubcoalgebra`.
- `Coalgebra.rightComodEndOfDual_counit_comp`, `Coalgebra.dualEquivRightComodEnd`, `Coalgebra.bijective_rightComodEndOfDual_iff_isUnit`, `Coalgebra.bijective_rightComodEnd_iff_isUnit_counit_comp`.
- `Coalgebra.inf_coradical_ne_bot_of_isRightCoideal_ne_bot`, `Coalgebra.isRightCoideal_inf_coradical_eq_iSup`, `Coalgebra.rightCoidealCoact`, `Coalgebra.rightCoidealEval`, `Coalgebra.rightCoidealEval_injective_tfae`.
- `Coalgebra.IsPointed`, `Coalgebra.isPointed_def`, `Coalgebra.isPointed_iff`, `Coalgebra.coradical_eq_groupLikeSetSpan_of_isPointed`, `Coalgebra.rightCoidealEval_injective_iff_of_isPointed`.
- Witnesses: `Coalgebra.isPointed_finsupp_fin_two_rat`, `Coalgebra.not_isPointed_trigCoalgebra_real`, `Coalgebra.isUnit_convDual_pointedPrimitive_fin_one_rat_iff`.

**Sources**: [Takeuchi 1971](https://doi.org/10.2969/jmsj/02340561), *Free Hopf algebras generated by coalgebras*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*; [Heyneman & Radford 1974](https://doi.org/10.1016/0021-8693(74)90035-0), *Reflexivity and coalgebras of finite type*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*


### Full Taylor Correspondence for Curved `ℤ`-Graded Coderivations

`PaperLib.Algebra.Coalgebra.TensorCoderivTaylor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/TensorCoderivTaylor.lean) · 18 public theorems · 5 definitions · 402 lines

This module constructs the `K`-submodule `TensorWords.gradedCoderivations` of all curved `q`-twisted `ℤ`-graded coderivations on `TauCeti.TensorWords K M` and the curvature coderivation `TensorWords.curvatureGradedCoderiv`, proves the canonical curvature-plus-uncurved splitting and full Taylor `K`-linear equivalences `TensorWords.curvedGradedCoderivEquivProd` and `TensorWords.curvedGradedCoderivEquivTaylor`, and provides a `[Nontrivial]` strict containment witness over `ℤ`.

**Main declarations**

- `TensorWords.gradedCoderivations`, `TensorWords.gradedCoderivations_def`, `TensorWords.mem_gradedCoderivations`, `TensorWords.coaugmentationPreservingGradedCoderivations_le`: submodule of curved `q`-twisted graded coderivations and inclusion of coaugmentation-preserving coderivations.
- `TensorWords.curvatureGradedCoderiv`, `TensorWords.curvatureGradedCoderiv_def`, `TensorWords.curvatureGradedCoderiv_apply`, `TensorWords.curvatureGradedCoderiv_one`, `TensorWords.letter_reducedProjection_curvatureGradedCoderiv`, `TensorWords.letter_comp_reducedProjection_comp_curvatureGradedCoderiv`, `TensorWords.isGradedCoderivation_curvatureGradedCoderiv`: curvature coderivation, single-letter projection, and twisted co-Leibniz identity.
- `TensorWords.IsGradedCoderivation.apply_one_eq`, `TensorWords.IsGradedCoderivation.eq_curvatureGradedCoderiv_add_extendReduced`, `TensorWords.curvedGradedCoderivEquivProd`, `TensorWords.curvedGradedCoderivEquivProd_def`, `TensorWords.curvedGradedCoderivEquivProd_apply_fst`, `TensorWords.curvedGradedCoderivEquivProd_apply_snd`, `TensorWords.curvedGradedCoderivEquivProd_symm_apply`, `TensorWords.curvedGradedCoderivEquivTaylor`, `TensorWords.curvedGradedCoderivEquivTaylor_apply`, `TensorWords.curvedGradedCoderivEquivTaylor_symm_apply`: canonical splitting and full Taylor `K`-linear equivalences.
- `TensorWords.coaugmentationPreservingGradedCoderivations_lt_int`: `[Nontrivial]` strict inclusion witness on `TauCeti.TensorWords ℤ ℤ`.

**Sources**: [Positselski 2010](https://doi.org/10.1090/s0065-9266-2010-00631-8), *Two kinds of derived categories, Koszul duality, and comodule-contramodule correspondence*; [Stasheff 1963](https://doi.org/10.2307/1993608), *Homotopy Associativity of H-Spaces. I*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Markl, Shnider & Stasheff 2007](https://doi.org/10.1090/surv/096), *Operads in Algebra, Topology and Physics*


### Cofree Conilpotent Universal Property of Reduced and Coaugmented Tensor Coalgebras

`PaperLib.Algebra.Coalgebra.TensorCofree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/TensorCofree.lean) · 63 public theorems · 13 definitions · 1,306 lines

This module proves the cofree conilpotent universal properties of `TauCeti.ReducedTensorWords K M` and `TauCeti.TensorWords K M` over a commutative ring `K`, conilpotence of `TensorWords K M`, coaugmentation-preserving coalgebra morphisms, separation witnesses on `Fin 2 →₀ ℤ`, and arity-one invertibility for coaugmentation-preserving tensor coalgebra morphisms. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.InfinitesimalBialgebra.iteratedTensorEquivTensorPower`: canonical flattening `K`-linear isomorphism `IteratedTensor K M n ≃ₗ[K] TensorPower K (n + 1) M`.
- `PaperLib.ReducedTensorWords.cofreeLift`, `PaperLib.ReducedTensorWords.cofreeLiftEquiv`: universal cofree conilpotent lift from a connected non-counital coalgebra `(D, δ)` into `ReducedTensorWords K M` and the induced bijection with `D →ₗ[K] M`.
- `PaperLib.CoalgHom.PreservesCoaug`: predicate for coalgebra homomorphisms preserving the coaugmentation.
- `PaperLib.Coalgebra.IsConilpotentCoaugmented`, `PaperLib.Coalgebra.coaugProjKer`, `PaperLib.Coalgebra.mapCoaugUnitZeroLinearEquiv`, `PaperLib.Coalgebra.kerCounitComul`: conilpotence of a coaugmented coalgebra, projection onto `ker ε`, the canonical equivalence with linear maps vanishing on `coaugUnit`, and the restricted non-counital coproduct on `ker ε`.
- `PaperLib.TensorWords.cofreeCoalgHom`, `PaperLib.TensorWords.cofreeCoalgHomEquiv`, `PaperLib.TensorWords.cofreeCoalgHomKerEquiv`, `PaperLib.TensorWords.coalgEquivOfLetterBijective`: universal coaugmented cofree lift from a conilpotent coaugmented coalgebra into `TensorWords K M`, the induced universal bijections, and arity-one coalgebra equivalence lifting.

**Main results**

- `PaperLib.InfinitesimalBialgebra.mulEquiv_symm_cast_iteratedComul`: bidegree splitting of flattened iterated coproducts for a coassociative non-counital coproduct.
- `PaperLib.ReducedTensorWords.existsUnique_cofreeLift`: universal existence and uniqueness of non-counital coalgebra lifts from a connected coassociative coalgebra into `ReducedTensorWords K M`.
- `PaperLib.Coalgebra.isCoassociativeComul_kerCounitComul`, `PaperLib.Coalgebra.mem_primFiltration_kerCounitComul_iff`, `PaperLib.Coalgebra.IsConilpotentCoaugmented.isConnectedCoalgebra_kerCounitComul`: the augmentation kernel `(ker ε, kerCounitComul K C)` is a connected coassociative non-counital coalgebra whenever `C` is conilpotent.
- `PaperLib.TensorWords.isConilpotentCoaugmented`, `PaperLib.TensorWords.existsUnique_cofreeCoalgHom_of_map_coaugUnit_eq_zero`: conilpotence and cofree universal property of `TensorWords K M`.
- `PaperLib.TensorWords.bijective_iff_bijective_letter_comp_ofLetter`: a coaugmentation-preserving morphism `TensorWords K M →ₗc[K] TensorWords K N` is bijective iff its arity-one linear part `M →ₗ[K] N` is bijective.
- `PaperLib.Finsupp.preservesCoaug_id_fin_two_int`, `PaperLib.Finsupp.not_preservesCoaug_mapDomainCoalgHom_swap_fin_two_int`, `PaperLib.TensorWords.isConilpotentCoaugmented_int`, `PaperLib.Finsupp.not_isConilpotentCoaugmented_fin_two_int`: positive and negative separation theorems over `ℤ`.

**Sources**: [Quillen 1969](https://doi.org/10.2307/1970725), *Rational Homotopy Theory*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*


### Graded Hopf Duality Between Primitive `TensorAlgebra` and Shuffle `ShuffleTensorWords`

`PaperLib.Algebra.Coalgebra.TensorHopfDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/TensorHopfDuality.lean) · 30 public theorems · 4 definitions · 624 lines

Given a commutative semiring `R` and an `R`-module `M`, this module completes the graded bialgebra and Hopf duality between the cocommutative primitive bialgebra `TensorAlgebra R (Module.Dual R M)` ($T_R(M^*)$) and the commutative shuffle bialgebra `TauCeti.ShuffleTensorWords R M` ($T^{\mathrm{sh}}_R(M)$).

**Main definitions**

- `PaperLib.ShuffleTensorWords.toShuffleCoalgEquiv`: canonical `R`-coalgebra equivalence `TensorWords R M ≃ₗc[R] ShuffleTensorWords R M`.
- `PaperLib.ShuffleTensorWords.dualPairingLinearMap`: graded dual pairing `R`-linear map on `ShuffleTensorWords R M`.
- `PaperLib.ShuffleTensorWords.dualPairingAlgHom`: graded dual pairing `R`-algebra homomorphism into the convolution dual `WithConv (Module.Dual R (ShuffleTensorWords R M))`.

**Main results**

- `PaperLib.ShuffleTensorWords.dualPairingAlgHom_injective_of_projective_of_finite`, `PaperLib.ShuffleTensorWords.dualPairingAlgHom_injective_of_field`: injectivity for finitely generated projective modules and arbitrary vector spaces over a field.
- `PaperLib.ShuffleTensorWords.dualPairingLinearMap_mul'`, `PaperLib.ShuffleTensorWords.dualPairingLinearMap_mul`, `PaperLib.TensorWords.dualPairingLinearMap_lift_shuffleMul`, `PaperLib.TensorWords.dualPairingLinearMap_shuffleMul`: primitive-coproduct vs. shuffle-product duality.
- `PaperLib.TensorWords.dualPairingLinearMap_reverse`, `PaperLib.TensorWords.dualPairingLinearMap_antipode`, `PaperLib.TensorWords.dualPairingLinearMap_hopfAntipode`, `PaperLib.ShuffleTensorWords.dualPairingLinearMap_antipode`, `PaperLib.ShuffleTensorWords.dualPairingLinearMap_hopfAntipode`: unsigned word-reversal and signed word-reversal Hopf antipode intertwining.
- `PaperLib.ShuffleTensorWords.exists_dualPairingLinearMap_mul_ne_zero_int`, `PaperLib.ShuffleTensorWords.exists_dualPairingLinearMap_hopfAntipode_nontrivial_int`: concrete integer non-vacuity witnesses on `Fin 2 → ℤ`.

**Sources**: [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Milnor & Moore 1965](https://doi.org/10.2307/1970615), *On the Structure of Hopf Algebras*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*


### Trilinear Shelves and Trilinear Racks on Coalgebras

`PaperLib.Algebra.Coalgebra.TrilinearRack` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/TrilinearRack.lean) · 36 public theorems · 6 definitions · 1,193 lines

This module develops the coalgebraic theory of trilinear (ternary) shelves and trilinear racks over arbitrary commutative semirings:

1. **Trilinear shelves and trilinear racks (`Coalgebra.IsTrilinearShelf`, `Coalgebra.IsTrilinearRack`, `Coalgebra.IsTrilinearRackHom`)**: coalgebraic ternary self-distributivity `T(T(x, y, z), u, v) = T(T(x, u_{(1)}, v_{(1)}), T(y, u_{(2)}, v_{(2)}),` `T(z, u_{(3)}, v_{(3)}))`, twisted trilinear rack invertibility `invT(T(x, y_{(2)}, z_{(2)}), z_{(1)}, y_{(1)}) = (ε y * ε z) • x = T(invT(x, y_{(2)}, z_{(2)}), z_{(1)}, y_{(1)})`, automatic preservation of `invT` by trilinear rack homomorphisms (`Coalgebra.IsTrilinearRackHom.invT`), and uniqueness of `invT` (`Coalgebra.IsTrilinearRack.invT_unique`).
2. **Canonical models and `[Nontrivial]` witnesses**: the trivial trilinear rack on any coalgebra (`Coalgebra.trivialTrilinearRackAct`), permutation trilinear racks on set-like coalgebras `X →₀ R` (`Finsupp.permTrilinearRackAct`), and the right-projection trilinear shelf (`Coalgebra.rightProjTrilinearShelfAct`) witnessing on `Fin 2 →₀ R` (for `[Nontrivial R]` and in particular over `ℚ`) that `Coalgebra.IsTrilinearShelf` is strictly weaker than `Coalgebra.IsTrilinearRack`.

**Main declarations**

- `Coalgebra.IsTrilinearShelf`, `Coalgebra.isTrilinearShelf_def`, `Coalgebra.isTrilinearShelf_iff`, `Coalgebra.isTrilinearShelf_iff_tmul`, `Coalgebra.IsTrilinearShelf.self_distrib₃_repr_right`, `Coalgebra.IsTrilinearShelf.self_distrib₃_repr_left`, `Coalgebra.IsTrilinearShelf.self_distrib₃_of_isGroupLikeElem`.
- `Coalgebra.IsTrilinearRack`, `Coalgebra.isTrilinearRack_def`, `Coalgebra.isTrilinearRack_iff`, `Coalgebra.isTrilinearRack_iff_tmul`, `Coalgebra.IsTrilinearRack.isTrilinearShelf_left`, `Coalgebra.IsTrilinearRack.isTrilinearShelf_right`, `Coalgebra.IsTrilinearRack.symm`, `Coalgebra.IsTrilinearRack.invT_T_repr`, `Coalgebra.IsTrilinearRack.T_invT_repr`.
- `Coalgebra.IsTrilinearRackHom`, `Coalgebra.isTrilinearRackHom_def`, `Coalgebra.isTrilinearRackHom_iff`, `Coalgebra.isTrilinearRackHom_iff_tmul`, `Coalgebra.IsTrilinearRackHom.id`, `Coalgebra.IsTrilinearRackHom.map_tmul`, `Coalgebra.IsTrilinearRackHom.comp`, `Coalgebra.IsTrilinearRackHom.invT`, `Coalgebra.IsTrilinearRack.invT_unique`.
- `Coalgebra.trivialTrilinearRackAct`, `Coalgebra.isTrilinearShelf_trivial`, `Coalgebra.isTrilinearRack_trivial`, `Finsupp.permTrilinearRackAct`, `Finsupp.isTrilinearShelf_permTrilinearRackAct`, `Finsupp.isTrilinearRack_permTrilinearRackAct`, `Finsupp.permTrilinearRackAct_swap_fin_two_ne_trivial`, `Coalgebra.rightProjTrilinearShelfAct`, `Coalgebra.isTrilinearShelf_rightProjTrilinearShelfAct`, `Finsupp.not_exists_isTrilinearRack_rightProjTrilinearShelfAct_fin_two`, `Finsupp.not_exists_isTrilinearRack_rightProjTrilinearShelfAct_fin_two_rat`.

**Sources**: [Lebed 2013](https://doi.org/10.1016/j.jalgebra.2013.06.009), *Homologies of algebraic structures via braidings and quantum shuffles*; [Andruskiewitsch & Graña 2003](https://doi.org/10.1016/s0001-8708(02)00071-3), *From racks to pointed Hopf algebras*; [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*


### Sweedler's Wedge Product for Coalgebras

`PaperLib.Algebra.Coalgebra.Wedge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Coalgebra/Wedge.lean) · 17 public theorems · 2 definitions · 287 lines

Sweedler's wedge product `Coalgebra.wedge` on subspaces of a `K`-coalgebra `C` and its closure `TauCeti.Subcoalgebra.wedge` on subcoalgebras, together with dual-functional and convolution-annihilator characterizations (`mem_wedge_iff_forall_convMul_eq_zero`, `wedge_eq_convCoannihilator_mul`, `convAnnihilator_wedge_eq_span_mul`), associativity, monotonicity, and boundary laws (`⊥ ∧ ⊥ = ⊥`, `⊤ ∧ V = ⊤ = U ∧ ⊤`). Simple subcoalgebras, the coradical, and Jacobson–coradical duality are built on top of this module in `PaperLib.Algebra.Coalgebra.Coradical`.

**Main declarations**

- `Coalgebra.wedge`, `Coalgebra.wedge_def`, `Coalgebra.mem_wedge_iff_forall_convMul_eq_zero`, `Coalgebra.wedge_eq_convCoannihilator_mul`, `Coalgebra.convAnnihilator_wedge_eq_span_mul`, `Coalgebra.wedge_assoc`, `Coalgebra.wedge_mono`, `Coalgebra.wedge_bot_bot`, `Coalgebra.wedge_top_left`, `Coalgebra.wedge_top_right`, `Coalgebra.convCoannihilator_ideal_mul`, `Coalgebra.le_wedge_of_subcoalgebra_left`, `Coalgebra.le_wedge_of_subcoalgebra_right`.
- `TauCeti.Subcoalgebra.wedge`, `TauCeti.Subcoalgebra.wedge_toSubmodule`, `TauCeti.Subcoalgebra.le_wedge_left`, `TauCeti.Subcoalgebra.le_wedge_right`, `TauCeti.Subcoalgebra.wedge_mono`, `TauCeti.Subcoalgebra.wedge_assoc`.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*; [Heyneman & Radford 1974](https://doi.org/10.1016/0021-8693(74)90035-0), *Reflexivity and coalgebras of finite type*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*


