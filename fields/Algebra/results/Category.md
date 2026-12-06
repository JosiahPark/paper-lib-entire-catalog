# Category

Area `PaperLib.Algebra.Category` of DeepMind's PaperLib: 8 modules, 552 public theorems, 207 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoolRing` | 69 | Category of Boolean Rings, Stone Epimorphism Surjectivity, and Booleanization Adjunctions |
| `HopfAlgCat` | 111 | Categories of Coalgebras, Bialgebras, and Hopf Algebras |
| `LieAlgCat` | 57 | Categories of Lie Algebras, Abelianization, and Enveloping Bialgebra Adjunctions |
| `LieModCat` | 107 | Bundled Category of Lie Modules, Universal Adjunctions, and Symmetric Monoidal Structure |
| `SemimoduleCat` | 100 | Categories of Semimodules, Scalar-Change Triples, and Additive Non-Balancedness |
| `StarAlgCat/Adjunction` | 69 | Universal Adjunctions for Unital Star-Algebras |
| `StarAlgCat/Basic` | 27 | The Category of Unital Star-Algebras: Objects, Morphisms, and Small Limits |
| `StarAlgCat/StarModule` | 12 | Involutive Modules: Preadditivity, Biproducts, and Small Limits |

### Category of Boolean Rings, Stone Epimorphism Surjectivity, and Booleanization Adjunctions

`PaperLib.Algebra.Category.BoolRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Category/BoolRing.lean) · 69 public theorems · 23 definitions · 984 lines

Develops Stone's surjectivity of epimorphisms and balancedness of `BoolRing` (contrasted with `CommRingCat`), completeness, reflective cocompleteness via Booleanization, non-existence of a right adjoint to `forget₂ BoolRing CommRingCat`, and the idempotent functor with its right adjointness over `CommAlgCat (ZMod 2)`.

**Main declarations**

- `CommRingCat.booleanIdeal`, `CommRingCat.Booleanization`, `CommRingCat.IdemCarrier`, `CommRingCat.idemFunctor`: Boolean ideal/quotient and idempotent Boolean ring functor.
- `BooleanRing.toZModTwoAlgebra`, `BoolRing.toCommAlgF2`, `CommAlgCat.idemSubalgebraF2`, `CommAlgCat.idemF2Functor`: `𝔽₂`-algebra inclusion and idempotent subalgebra functor.
- `BoolRing.mono_iff_injective`, `BoolRing.surjective_of_epi`, `BoolRing.epi_tfae`, `BoolRing.instBalanced`, `CommRingCat.not_balanced`: Stone surjectivity and balancedness.
- `BoolRing.booleanize`, `BoolRing.booleanizeAdj`, `BoolRing.instHasLimits`, `BoolRing.instHasColimits`, `BoolRing.isTerminalPUnit`, `BoolRing.isInitialZModTwo`, `BoolRing.not_isLeftAdjoint_forget₂`, `BoolRing.forget₂CompIdemIso`, `BoolRing.toCommAlgF2Adj`: Booleanization adjunction, completeness/cocompleteness, and `𝔽₂`-algebra right adjoint.

**Literature-linked results**

- *theorem, close match* — Proves universal factorization of Booleanization, Stone's theorem that every epimorphism of Boolean rings is surjective, and the counit/idempotent adjunction identities. (6 declarations; Stone 1937; McCoy & Montgomery 1937; Mac Lane 1971)

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Stone 1937](https://doi.org/10.1090/s0002-9947-1937-1501905-7), *Applications of the theory of Boolean rings to general topology*; [McCoy & Montgomery 1937](https://doi.org/10.1215/s0012-7094-37-00335-1), *A representation of generalized Boolean rings*


### Categories of Coalgebras, Bialgebras, and Hopf Algebras

`PaperLib.Algebra.Category.HopfAlgCat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Category/HopfAlgCat.lean) · 111 public theorems · 33 definitions · 1,115 lines

Group-like adjunction ladder, opposite/coopposite equivalences, zero/terminal objects, and naturality of the antipode across `CoalgCat`, `BialgCat`, and `HopfAlgCat`.

**Main declarations**

- `PUnit.instCoalgebra`, `PUnit.zeroCoalgHom`, `CoalgCat.isInitialPUnit`, `CoalgCat.isTerminalRing`, `BialgCat.isZero_ring`, `HopfAlgCat.isZero_ring`, `CoalgCat.not_preservesTerminal_forget`, `BialgCat.not_preservesTerminal_forget`, `HopfAlgCat.not_preservesTerminal_forget`, `HopfAlgCat.fullyFaithfulForget₂ToBialgCat`, `HopfAlgCat.fullyFaithfulForget₂ToBialgCat_def`, `CoalgCat.isIso_iff_bijective`, `BialgCat.isIso_iff_bijective`, `HopfAlgCat.isIso_iff_bijective`.
- `CoalgCat.finsuppFunctor`, `CoalgCat.groupLikeFunctor`, `CoalgCat.finsuppGroupLikeAdjunction`, `BialgCat.monoidAlgebraFunctor`, `BialgCat.groupLikeMonFunctor`, `BialgCat.monoidAlgebraGroupLikeAdjunction`, `HopfAlgCat.groupAlgebraFunctor`, `HopfAlgCat.groupLikeGrpFunctor`, `HopfAlgCat.groupAlgebraGroupLikeAdjunction`.
- `CoalgCat.coopFunctor`, `CoalgCat.coopEquivalence`, `BialgCat.opFunctor`, `BialgCat.opEquivalence`, `BialgCat.coopFunctor`, `BialgCat.coopEquivalence`, `BialgCat.opCompCoopIso`, `HopfAlgCat.opCoopFunctor`, `HopfAlgCat.antipodeNatTrans`, `HopfAlgCat.antipodeIsoOfBijective`, `HopfAlgCat.isIso_antipodeNatTrans_app_iff`.

**Literature-linked results**

- *theorem, close match* — Proves initial/terminal-object properties (including non-preservation of terminal objects by forgetful functors) and compatibility of the group-algebra and coopposite functors with forgetful functors. (5 declarations; Montgomery 1993; Radford 2011; Mac Lane 1971)

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Milnor & Moore 1965](https://doi.org/10.2307/1970615), *On the Structure of Hopf Algebras*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*


### Categories of Lie Algebras, Abelianization, and Enveloping Bialgebra Adjunctions

`PaperLib.Algebra.Category.LieAlgCat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Category/LieAlgCat.lean) · 57 public theorems · 37 definitions · 1,091 lines

Over an arbitrary commutative ring `R`, this module develops the categorical theory of bundled `R`-Lie algebras (`TauCeti.LieAlgCat R`), their small limits, the reflective full subcategory of abelian `R`-Lie algebras (`abelianLieFunctor R` and `abelianizationFunctor R`), and the characteristic-free universal enveloping algebra, bialgebra, and Hopf algebra functors and adjunctions (`envelopingAlgAdj R`, `envelopingBialgAdj R`, `envelopingBialgFunctor_eq_comp`).

**Main declarations**

- `TauCeti.LieAlgCat.instHasForgetToModule`, `TauCeti.LieAlgCat.isIso_iff_bijective`, `TauCeti.LieAlgCat.mono_iff_injective`, `TauCeti.LieAlgCat.instHasZeroMorphisms`, `TauCeti.LieAlgCat.isZero_iff_subsingleton`, `TauCeti.LieAlgCat.instHasZeroObject`.
- `TauCeti.LieAlgCat.sectionsLieSubalgebra`, `TauCeti.LieAlgCat.limitCone`, `TauCeti.LieAlgCat.limitConeIsLimit`, `TauCeti.LieAlgCat.instHasLimitsOfShape`, `TauCeti.LieAlgCat.instHasLimitsOfSize`, `TauCeti.LieAlgCat.instHasLimits`.
- `TauCeti.LieAlgCat.ofAbelianModule`, `TauCeti.LieAlgCat.ofAbelianLinearMap`, `TauCeti.LieAlgCat.abelianLieFunctor`, `TauCeti.LieAlgCat.abelianizationFunctor`, `TauCeti.LieAlgCat.abelianLieFunctor_comp_forget₂`, `TauCeti.LieAlgCat.abelianLieCompForget₂Iso`, `TauCeti.LieAlgCat.fullyFaithfulAbelianLieFunctor`, `TauCeti.LieAlgCat.abelianizationAdj`, `TauCeti.LieAlgCat.instReflectiveAbelianLieFunctor`, `TauCeti.LieAlgCat.not_isLeftAdjoint_abelianLieFunctor`.
- `TauCeti.LieAlgCat.commutatorLieFunctor`, `TauCeti.LieAlgCat.envelopingAlgFunctor`, `TauCeti.LieAlgCat.envelopingAlgAdj`, `TauCeti.LieAlgCat.envelopingBialgFunctor`, `TauCeti.LieAlgCat.envelopingHopfFunctor`, `TauCeti.LieAlgCat.primitiveLieFunctor`, `TauCeti.LieAlgCat.ιPrimitiveLieHom`, `TauCeti.LieAlgCat.liftPrimitiveBialgHom`, `TauCeti.LieAlgCat.envelopingBialgAdj`, `TauCeti.LieAlgCat.envelopingBialgFunctor_eq_comp`.

**Literature-linked results**

- *theorem, close match* — Proves limit-cone characterization, abelianization counit factorization, and the Milnor-Moore universal property lifting Lie morphisms into primitive elements of bialgebras. (6 declarations; Milnor & Moore 1965; Montgomery 1993; Kassel 1995)

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Varadarajan 1984](https://doi.org/10.1007/978-1-4612-1126-6), *Lie Groups, Lie Algebras, and Their Representations*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Milnor & Moore 1965](https://doi.org/10.2307/1970615), *On the Structure of Hopf Algebras*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*


### Bundled Category of Lie Modules, Universal Adjunctions, and Symmetric Monoidal Structure

`PaperLib.Algebra.Category.LieModCat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Category/LieModCat.lean) · 107 public theorems · 43 definitions · 1,436 lines

This module constructs the concrete `R`-linear category `CategoryTheory.LieModCat.{w} R L` of left Lie modules over an `R`-Lie algebra `L`, establishes its completeness, universal adjunctions with `ModuleCat R`, and scalar restriction along Lie algebra homomorphisms, equips `LieModCat.{u} R L` with its Leibniz derivation symmetric monoidal structure, and proves Heisenberg separation witnesses over any `[Nontrivial R]`:

1. **Concrete `R`-linear category and small limits**: scoped `LieModule` instances on `PUnit`, `∀ i, M i`, and `Shrink.{w} M`, bundled category `CategoryTheory.LieModCat.{w} R L`, `forgetToModule`, isomorphism bridges, `Preadditive` and `Linear R` enrichment, isomorphism / monomorphism / surjective-epimorphism criteria, zero object, and small limits preserved and reflected by `forget` and `forgetToModule`.
2. **Adjoint triple and scalar restriction**: full and faithful `trivialFunctor R L` (`trivialFunctor R L ⋙ forgetToModule R L = 𝟭 _`), `coinvariantsTrivialAdj` and `trivialInvariantsAdj` (`coinvariantsFunctor ⊣ trivialFunctor ⊣ invariantsFunctor`), `adjoint`, diamond-free `LieModule.RestrictScalars f M`, and `restrictLie R f`.
3. **Symmetric monoidal category and monoidal functors**: Leibniz equivalences `assocLie`, `lidLie`, `ridLie`, `commLie`, `MonoidalCategory`, `MonoidalPreadditive`, `MonoidalLinear R`, `BraidedCategory`, and `SymmetricCategory` on `LieModCat.{u} R L`, and `.Monoidal` / `.Braided` upgrades on `forgetToModule`, `trivialFunctor`, and `restrictLie`.
4. **Heisenberg separation witnesses (`[Nontrivial R]`)**: `adjoint R (TauCeti.heisenberg R)` is nonzero and non-trivial, neither adjunction counit/unit is an isomorphism at it, and its underlying module (rank `3`), invariants (rank `1`), and coinvariants (rank `2`) are pairwise non-isomorphic in `ModuleCat R`.

**Main declarations**

- `CategoryTheory.LieModCat`, `CategoryTheory.LieModCat.of`, `CategoryTheory.LieModCat.Hom`, `CategoryTheory.LieModCat.ofHom`, `CategoryTheory.LieModCat.forgetToModule`, `LieModuleEquiv.toLieModCatIso`, `CategoryTheory.Iso.toLieModuleEquiv`.
- `CategoryTheory.LieModCat.isIso_iff_bijective`, `CategoryTheory.LieModCat.mono_iff_injective`, `CategoryTheory.LieModCat.epi_of_surjective`, `CategoryTheory.LieModCat.instPreadditive`, `CategoryTheory.LieModCat.instLinear`, `CategoryTheory.LieModCat.instHasZeroObject`, `CategoryTheory.LieModCat.sectionsLieSubmodule`, `CategoryTheory.LieModCat.limitCone`, `CategoryTheory.LieModCat.limitConeIsLimit`, `CategoryTheory.LieModCat.instHasLimitsOfSize`, `CategoryTheory.LieModCat.instHasLimits`.
- `CategoryTheory.LieModCat.ofTrivial`, `CategoryTheory.LieModCat.trivialFunctor`, `CategoryTheory.LieModCat.invariantsFunctor`, `CategoryTheory.LieModCat.coinvariantsFunctor`, `CategoryTheory.LieModCat.coinvariantsTrivialAdj`, `CategoryTheory.LieModCat.trivialInvariantsAdj`, `CategoryTheory.LieModCat.adjoint`, `LieModule.RestrictScalars`, `CategoryTheory.LieModCat.restrictLie`.
- `CategoryTheory.LieModCat.assocLie`, `CategoryTheory.LieModCat.lidLie`, `CategoryTheory.LieModCat.ridLie`, `CategoryTheory.LieModCat.commLie`, `CategoryTheory.LieModCat.instMonoidalCategory`, `CategoryTheory.LieModCat.instMonoidalPreadditive`, `CategoryTheory.LieModCat.instMonoidalLinear`, `CategoryTheory.LieModCat.instBraidedCategory`, `CategoryTheory.LieModCat.instSymmetricCategory`, `CategoryTheory.LieModCat.instMonoidalTrivialFunctor`, `CategoryTheory.LieModCat.instMonoidalRestrictLie`.
- `CategoryTheory.LieModCat.not_isZero_adjoint_heisenberg`, `CategoryTheory.LieModCat.not_isTrivial_adjoint_heisenberg`, `CategoryTheory.LieModCat.isEmpty_adjoint_heisenberg_iso_trivialFunctor`, `CategoryTheory.LieModCat.not_isIso_trivialInvariantsAdj_counit_heisenberg`, `CategoryTheory.LieModCat.not_isIso_coinvariantsTrivialAdj_unit_heisenberg`, `CategoryTheory.LieModCat.invariantsAdjointHeisenbergLinearEquiv`, `CategoryTheory.LieModCat.coinvariantsAdjointHeisenbergLinearEquiv`, `CategoryTheory.LieModCat.isEmpty_invariants_iso_coinvariants_heisenberg`.

**Literature-linked results**

- *theorem, close match* — Proves morphism and monoidal coherence formulas on Lie modules together with Heisenberg Lie-algebra witnesses separating the adjoint module from trivial modules and showing non-invertibility of the invariants counit. (7 declarations; Humphreys 1972; Weibel 1994; Etingof, Gelaki, Nikshych & Ostrik 2015)

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*


### Categories of Semimodules, Scalar-Change Triples, and Additive Non-Balancedness

`PaperLib.Algebra.Category.SemimoduleCat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Category/SemimoduleCat.lean) · 100 public theorems · 31 definitions · 1,019 lines

Categorical limits, free–forgetful adjunction, scalar-change adjoint triple, and non-balancedness for `SemimoduleCat R` and `AddCommMonCat`.

**Main declarations**

- `SemimoduleCat.isIso_iff_bijective`, `SemimoduleCat.mono_iff_injective`, `SemimoduleCat.epi_of_surjective`, `SemimoduleCat.isZero_of_punit`, `SemimoduleCat.binaryBiproductData`, `SemimoduleCat.limitCone`, `SemimoduleCat.limitConeIsLimit`: morphism criteria, biproducts, and small limit cones via `SemimoduleCat.sectionsSubmodule`.
- `SemimoduleCat.free`, `SemimoduleCat.adj`, `SemimoduleCat.nontrivial_free_obj`: free–forgetful adjunction on `SemimoduleCat R`.
- `SemimoduleCat.restrictScalars`, `SemimoduleCat.extendScalars`, `SemimoduleCat.CoextendHom`, `SemimoduleCat.coextendScalars`, `SemimoduleCat.extendScalarsRestrictScalarsAdj`, `SemimoduleCat.restrictScalarsCoextendScalarsAdj`: scalar-change functors and adjoint triple.
- `AddCommMonCat.natToInt`, `AddCommMonCat.not_balanced`, `SemimoduleCat.natToInt`, `SemimoduleCat.not_balanced_nat`, `SemimoduleCat.exists_mono_epi_not_isIso_nat`: epimorphic inclusion `ℕ ↪ ℤ` and failure of balancedness.

**Literature-linked results**

- *theorem, close match* — Proves bijectivity characterization of isomorphisms, adjunction unit/counit evaluations for scalar change, and epimorphicity of N -> Z witnessing non-balancedness of SemimoduleCat N and AddCommMonCat. (8 declarations; Golan 1999; Mac Lane 1971; Borceux 1994)

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra*


### Universal Adjunctions for Unital Star-Algebras

`PaperLib.Algebra.Category.StarAlgCat.Adjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Category/StarAlgCat/Adjunction.lean) · 69 public theorems · 24 definitions · 728 lines

Group `⋆`-algebra structure on `MonoidAlgebra R G` (scoped in `GroupStarAlgebra`) with its unitary-representation universal property `MonoidAlgebra.liftUnitary`, together with three universal adjunctions for `StarAlgCat R`:

- Free `⋆`-polynomials left adjoint to `forget (StarAlgCat R)` (`StarAlgCat.adj`).
- Group `⋆`-algebras left adjoint to the unitary group functor (`StarAlgCat.groupStarAlgUnitaryAdj`).
- Cofree conjugate-opposite `⋆`-algebras right adjoint to `forget₂ (StarAlgCat R) (AlgCat R)` (`StarAlgCat.forget₂CofreeAdj`).

**Main declarations**

- `MonoidAlgebra.instStarOfGroup`, `MonoidAlgebra.star_of_group_def`, `MonoidAlgebra.instStarRingOfGroup`, `MonoidAlgebra.instStarModuleOfGroup` (scoped in `GroupStarAlgebra`), `MonoidAlgebra.mapDomainAlgHom_star`, `MonoidAlgebra.liftUnitary`.
- `StarAlgCat.free`, `StarAlgCat.adj`, `StarAlgCat.instIsRightAdjointForget`.
- `StarAlgCat.groupStarAlgFunctor`, `StarAlgCat.unitaryFunctor`, `StarAlgCat.groupStarAlgUnitaryAdj`.
- `StarAlgCat.ConjOp`, `StarAlgCat.CofreeStarAlg`, `StarAlgCat.cofreeFunctor`, `StarAlgCat.forget₂CofreeAdj`, `StarAlgCat.instIsLeftAdjointForgetToAlgCat`.

**Literature-linked results**

- *theorem, close match* — Proves coefficient and functoriality formulas for group star-algebras, unit/counit identities for the free, unitary, and cofree adjunctions, and existence of unitary and non-unitary elements in group star-algebras. (8 declarations; Takesaki 1979; Davidson 1996; Mac Lane 1971)

**Sources**: [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*; [Davidson 1996](https://doi.org/10.1090/fim/006), *C*-Algebras by Example*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra*


### The Category of Unital Star-Algebras: Objects, Morphisms, and Small Limits

`PaperLib.Algebra.Category.StarAlgCat.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Category/StarAlgCat/Basic.lean) · 27 public theorems · 11 definitions · 437 lines

Definition of the concrete category `StarAlgCat R` of associative unital `R`-`⋆`-algebras over a commutative `⋆`-ring `R`, equivalences between categorical isomorphisms and `StarAlgEquiv`, forgetful functors to `AlgCat R`, `TauCeti.StarModuleCat R`, and `RingCat`, isomorphism and monomorphism characterizations, and small limits via `StarAlgCat.sectionsStarSubalgebra`.

**Main declarations**

- `StarAlgCat`, `StarAlgCat.of`, `StarAlgCat.Hom`, `StarAlgCat.ofHom`, `StarAlgEquiv.toStarAlgCatIso`, `CategoryTheory.Iso.toStarAlgEquiv`, `StarAlgCat.instHasForgetToAlgCat`, `StarAlgCat.instHasForgetToStarModuleCat`, `StarAlgCat.instHasForgetToRingCat`, `StarAlgCat.isIso_iff_bijective`, `StarAlgCat.mono_iff_injective`.
- `StarAlgCat.sectionsStarSubalgebra`, `StarAlgCat.limitCone`, `StarAlgCat.limitConeIsLimit`, `StarAlgCat.instHasLimitsOfSize`, `StarAlgCat.instHasLimits`, `StarAlgCat.instPreservesLimitsOfSizeForget`, `StarAlgCat.instReflectsLimitsOfSizeForget`.

**Literature-linked results**

- *theorem, close match* — Proves equivalence between categorical isomorphisms and star-algebra equivalences, bijectivity and injectivity criteria for isomorphisms and monomorphisms, and membership in the limit sections star-subalgebra. (7 declarations; Takesaki 1979; Mac Lane 1971; Borceux 1994)

**Sources**: [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*; [Davidson 1996](https://doi.org/10.1090/fim/006), *C*-Algebras by Example*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra*


### Involutive Modules: Preadditivity, Biproducts, and Small Limits

`PaperLib.Algebra.Category.StarAlgCat.StarModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Category/StarAlgCat/StarModule.lean) · 12 public theorems · 5 definitions · 319 lines

Star-structure instances on `PUnit` and `Shrink`, together with isomorphism/monomorphism criteria, preadditivity, zero object, binary biproducts, and small limits (preserved and reflected by `forget` and `forget₂ _ (ModuleCat R)`) for `TauCeti.StarModuleCat R`.

**Main declarations**

- `PUnit.instStarRing`, `PUnit.instStarModule`, `Shrink.instStar`, `Shrink.equivShrink_symm_star`, `Shrink.instStarAddMonoid`, `Shrink.instStarRing`, `Shrink.instStarModule`.
- `TauCeti.StarModuleCat.isIso_iff_bijective`, `TauCeti.StarModuleCat.instPreadditive`, `TauCeti.StarModuleCat.isZero_of_subsingleton`, `TauCeti.StarModuleCat.instHasZeroObject`, `TauCeti.StarModuleCat.mono_iff_injective`, `TauCeti.StarModuleCat.sectionsStarModule`, `TauCeti.StarModuleCat.limitCone`, `TauCeti.StarModuleCat.limitConeIsLimit`, `TauCeti.StarModuleCat.instHasLimitsOfSize`, `TauCeti.StarModuleCat.instHasLimits`, `TauCeti.StarModuleCat.instHasBinaryBiproducts`.

**Literature-linked results**

- *theorem, close match* — Proves isomorphism, monomorphism, and zero-object characterizations along with limit-cone projection evaluations in StarModuleCat R. (6 declarations; Takesaki 1979; Mac Lane 1971; Borceux 1994)

**Sources**: [Takesaki 1979](https://doi.org/10.1007/978-1-4612-6188-9), *Theory of Operator Algebras I*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra*


