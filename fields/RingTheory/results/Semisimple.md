# Semisimple

Area `PaperLib.RingTheory.Semisimple` of DeepMind's PaperLib: 6 modules, 310 public theorems, 77 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CentralIdempotent` | 44 | Central Idempotents, Boolean Ideal Lattice, Morita Invariance, and Center Structure |
| `Homological` | 48 | Homological, Von Neumann Regular, and Radical Characterizations of Semisimple Rings |
| `MonomialBasis` | 61 | Monomial Bases, Lagrange Projectors, and Commutative Semisimple Algebra Towers |
| `RieffelMinimalLeftIdeal/RieffelWedderburnArtin` | 37 | Semisimple Module Equivalences, Isotypic Idempotents, and Rieffel's Wedderburn–Artin Proof |
| `Separable` | 47 | Associative Separability, Geometric Semisimplicity, and Base Change over Fields |
| `SeparableBimoduleCasimir/SeparableAlgebraCasimirElementHochschildZero` | 73 | Separable Algebras via Casimir Operators, Relative Maschke Splitting, and Hochschild Vanishing |

### Central Idempotents, Boolean Ideal Lattice, Morita Invariance, and Center Structure

`PaperLib.RingTheory.Semisimple.CentralIdempotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Semisimple/CentralIdempotent.lean) · 44 public theorems · 12 definitions · 764 lines

This module develops the Boolean algebra of central idempotents of an associative unital ring and applies it to the global two-sided ideal lattice, noncommutative prime spectrum, Morita and endomorphism permanence, and center structure of semisimple rings.

**Main declarations**

- `TauCeti.instPartialOrderCentralIdempotents`, `TauCeti.instBooleanAlgebraCentralIdempotents`, `RingEquiv.centralIdempotentsOrderIso`, `TauCeti.centralIdempotentsPiOrderIso`: Boolean algebra structure, functoriality, and product splitting on `TauCeti.centralIdempotents R`.
- `TwoSidedIdeal.centralIdempotent`, `IsSemisimpleRing.centralIdempotentsOrderIsoTwoSidedIdeal`, `TwoSidedIdeal.complOfIsSemisimple`, `TwoSidedIdeal.ringEquivQuotientProdCompl`: unique central idempotent generators, Boolean ideal isomorphism, and $R \simeq (R / I) \times (R / I^{\complement})$.
- `IsSemisimpleRing.isSimpleRing_tfae`, `TwoSidedIdeal.isPrime_iff_isMaximal_of_isSemisimpleRing`, `IsSemisimpleRing.instDiscreteTopologyPrimeSpectrum`, `IsSemisimpleRing.card_primeSpectrum_eq_card_isotypicComponents`: prime/maximal equivalence, finiteness and discreteness of `TwoSidedIdeal.PrimeSpectrum R`, and block cardinalities.
- `CategoryTheory.Equivalence.isSemisimpleRing_iff`, `IsMoritaEquivalent.isSemisimpleRing_iff`, `IsSemisimpleModule.isSemisimpleRing_moduleEnd_iff_finite`, `IsSemisimpleRing.exists_center_ringEquiv_pi_field`, `CommRing.isSemisimpleRing_tfae`: Morita and endomorphism permanence, center structure, and five-way commutative characterization.

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Pierce 1982](https://doi.org/10.1007/978-1-4757-0163-0), *Associative Algebras*


### Homological, Von Neumann Regular, and Radical Characterizations of Semisimple Rings

`PaperLib.RingTheory.Semisimple.Homological` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Semisimple/Homological.lean) · 48 public theorems · 2 definitions · 856 lines

This module develops the homological, von Neumann regular, orthogonal-idempotent, and Jacobson-radical characterizations of associative unital semisimple rings, together with separating nontrivial witnesses.

**Main declarations**

- `isSemisimpleRing_iff_forall_quotient_projective`, `isSemisimpleRing_iff_forall_ideal_injective`, `isSemisimpleRing_iff_forall_injective`, `TauCeti.globalDimension_le_zero_iff_isSemisimpleRing`, `TauCeti.globalDimension_eq_zero_iff`, `isSemisimpleRing_homological_tfae`: cyclic projective, left-ideal injective, Osofsky injective, and left global dimension characterizations of semisimple rings.
- `Ring.IsOrthogonalIdempotentSeq`, `RingEquiv.isOrthogonalIdempotentSeq_iff`, `IsSemisimpleRing.instIsVonNeumannRegular`, `Ring.IsVonNeumannRegular.exists_isIdempotentElem_span_singleton`, `Ring.IsVonNeumannRegular.exists_isIdempotentElem_sup_span_singleton`, `Ring.IsVonNeumannRegular.exists_isIdempotentElem_eq_span_of_fg`, `Ring.IsVonNeumannRegular.isComplemented_of_fg`, `Ring.IsVonNeumannRegular.jacobson_eq_bot`: infinite orthogonal idempotent sequences, idempotent generation and complementation of finitely generated left ideals, and Jacobson radical vanishing in von Neumann regular rings.
- `IsIdempotentElem.absorbModify`, `IsIdempotentElem.isIdempotentElem_absorbModify`, `IsIdempotentElem.ideal_span_absorbModify_eq`, `IsIdempotentElem.mul_absorbModify`, `IsIdempotentElem.absorbModify_mul`, `IsIdempotentElem.isIdempotentElem_absorbModify_sub`, `Ring.isOrthogonalIdempotentSeq_sub_of_mul_eq_min`, `Ring.not_exists_isOrthogonalIdempotentSeq_of_isNoetherianRing`, `Ring.isSemisimpleRing_iff_isVonNeumannRegular_and_isNoetherianRing`, `Ring.isSemisimpleRing_iff_isVonNeumannRegular_and_isArtinianRing`, `Ring.isSemisimpleRing_iff_isVonNeumannRegular_and_isPrincipalIdealRing`, `Ring.isSemisimpleRing_iff_isVonNeumannRegular_and_not_exists_isOrthogonalIdempotentSeq`, `Ring.isSemisimpleRing_vonNeumannRegular_tfae`: two-sided orthogonal absorption refinement and the five-way Kaplansky--Goodearl theorem.
- `isSemisimpleRing_iff_isSemiprimaryRing_and_jacobson_eq_bot`, `isSemisimpleRing_iff_isSemiperfectRing_and_jacobson_eq_bot`, `Ring.instIsVonNeumannRegularPi`, `Ring.isOrthogonalIdempotentSeq_pi_single`, `Ring.isVonNeumannRegular_nat_fun_rat`, `Ring.jacobson_nat_fun_rat_eq_bot`, `Ring.not_isNoetherianRing_nat_fun_rat`, `Ring.not_isSemisimpleRing_nat_fun_rat`, `Ring.isSemiprimaryRing_zmod_four`, `Ring.jacobson_zmod_four_ne_bot`, `Ring.not_isVonNeumannRegular_zmod_four`, `Ring.not_isSemisimpleRing_zmod_four`: semiprimary and semiperfect radical collapse criteria, arbitrary direct products of von Neumann regular rings, and separating witnesses on `ℕ → ℚ` and `ZMod 4`.

**Sources**: [Goodearl 1979](https://openalex.org/W1603686988), *Von Neumann Regular Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Osofsky 1964](https://doi.org/10.2140/pjm.1964.14.645), *Rings all of whose finitely generated modules are injective*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Monomial Bases, Lagrange Projectors, and Commutative Semisimple Algebra Towers

`PaperLib.RingTheory.Semisimple.MonomialBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Semisimple/MonomialBasis.lean) · 61 public theorems · 10 definitions · 1,399 lines

Flags: 1 formalization caveat

This module develops monomial basis criteria via complete orthogonal idempotent families, explicit one-layer and two-layer Lagrange interpolation projectors, canonical splitting and subalgebra tower refinement over algebraically closed fields, and concrete witnesses and sharpness non-examples.

**Main declarations**

- `Algebra.monomialEvalMatrix`, `CompleteOrthogonalIdempotents.basisMonomialsOfIsUnitDet`, `CompleteOrthogonalIdempotents.idem_eq_sum_inv_smul_monomial`, `CompleteOrthogonalIdempotents.monomial_mul_eq_sum`, `CompleteOrthogonalIdempotents.one_eq_sum_inv_smul_monomial`, `CompleteOrthogonalIdempotents.bilin_prod_pow_sum_smul`: monomial evaluation matrices and change-of-basis identities on Mathlib's `CompleteOrthogonalIdempotents`.
- `Algebra.lagrangeProjector`, `Algebra.lagrangeProjector_mul_idem`, `Algebra.lagrangeProjector_eq_idem_oneLayer`, `Algebra.lagrangeProjector_twoLayer_eq`, `Algebra.idem_mem_span_twoLayer`, `Algebra.basisTwoLayerMonomials`: one-layer and two-layer Lagrange interpolation projectors and staircase monomial span reconstruction.
- `IsSemisimpleRing.exists_algEquiv_pi_field`, `Algebra.characterEquivPrimitiveIdempotent`, `Subalgebra.isSemisimpleRing_of_comm_finiteDimensional`, `AlgHom.surjective_comp_inclusion_of_le`, `Subalgebra.primitiveIdempotent_eq_sum_fiber_of_le`, `Subalgebra.character_ne_of_mem_adjoin_insert`, `Subalgebra.eigenvalue_ne_of_le_adjoin_insert`: canonical splitting, subalgebra semisimplicity, character restriction surjectivity, primitive idempotent fiber splitting, and distinctness of sibling eigenvalues in simple extensions.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Pierce 1982](https://doi.org/10.1007/978-1-4757-0163-0), *Associative Algebras*


### Semisimple Module Equivalences, Isotypic Idempotents, and Rieffel's Wedderburn–Artin Proof

`PaperLib.RingTheory.Semisimple.RieffelMinimalLeftIdeal.RieffelWedderburnArtin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Semisimple/RieffelMinimalLeftIdeal/RieffelWedderburnArtin.lean) · 37 public theorems · 14 definitions · 1,343 lines

This module develops the classical structure theory of associative unital semisimple rings in three self-contained stages over standard Lean axioms, placing all declarations in canonical `Mathlib` and domain namespaces (`IsSemisimpleRing`, `IsSimpleRing`, `Ideal`, `Ring`, `Matrix`, `ZMod`):

1. **Six-way equivalence for semisimple rings**: For a ring `R` in `Type u`, the following six conditions are proved equivalent in `IsSemisimpleRing.sixWay_tfae` (together with individual bidirectional equivalences and `IsSemisimpleRing.allModules_projInjSemisimple`): (1) the regular left module `R` is a sum of simple left ideals (`IsSemisimpleRing R`); (2) `R` is a finite internal direct sum of minimal left ideals; (3) every left `R`-module in `Type u` is semisimple; (4) every short exact sequence of left `R`-modules in `Type u` splits; (5) every left `R`-module in `Type u` is projective; (6) every left `R`-module in `Type u` is injective.
2. **Canonical isotypic blocks and unique central block idempotents**: Defining `Ring.IsCentralBlockIdempotent`, we prove `Ring.isCentralBlockIdempotent_iff_isAtom_twoSidedIdeal`, `Ring.isCentralBlockIdempotent_iff_mem_isotypicComponents`, `IsSemisimpleRing.isotypicComponents_centralBlockIdempotents`, and `Ring.centralBlockIdempotents_unique`: every semisimple ring decomposes canonically into finitely many minimal two-sided ideals—equivalently the isotypic components of `R`—cut out by a complete family of central block orthogonal idempotents `e : Fin r → R`, unique up to permutation of indices, yielding `R ≃+* ∀ i, (he.idem i).Corner` into simple semisimple corners.
3. **Rieffel's 1965 Morita-balanced proof of Artin–Wedderburn, uniqueness, and right–left symmetry**: For any simple ring `R` possessing a minimal left ideal `L`, we construct Rieffel's rank-one `R`-endomorphisms `Ideal.rieffelRightMul L r y : Module.End R L` (`x ↦ x * r * y`), establish the balance identity `∑ j, x j * r j = 1` (`IsSimpleRing.rieffel_exists_leftIdeal_rightMul_sum_one`), deduce simultaneously that `L` is finite-dimensional over the division ring `D = Module.End R L` (`IsSimpleRing.rieffel_finite_over_end`) and that left multiplication yields the double-centralizer isomorphism `IsSimpleRing.rieffelLeftMulEquivEndEnd : R ≃+* Module.End (Module.End R L) L`. From this we derive both simple Artinian (`IsSimpleRing.rieffel_simpleArtinian_matrixOverDivRing`) and full semisimple (`IsSemisimpleRing.rieffel_piMatrixOverDivRing`) Artin–Wedderburn theorems, block uniqueness (`Ring.wedderburnArtin_blocks_unique`), right–left symmetry (`IsSemisimpleRing.iff_mulOpposite`, minimal right ideals in `Submodule Rᵐᵒᵖ R`, and opposite matrix decompositions), and concrete positive and negative witnesses (`Matrix (Fin 2) (Fin 2) ℚ`, `Matrix (Fin 2) (Fin 2) ℚ × ℚ`, and `¬ IsSemisimpleRing (ZMod 4)`).

**Main declarations**

- `IsSemisimpleRing.sixWay_tfae`
- `IsSemisimpleRing.allModules_projInjSemisimple`
- `Ring.IsCentralBlockIdempotent`, `Ring.isCentralBlockIdempotent_def`, `Ring.isCentralBlockIdempotent_iff`
- `Ring.isCentralBlockIdempotent_iff_isAtom_twoSidedIdeal`
- `Ring.isCentralBlockIdempotent_iff_mem_isotypicComponents`
- `IsSemisimpleRing.isotypicComponents_centralBlockIdempotents`
- `Ring.centralBlockIdempotents_unique`
- `Ideal.rieffelRightMul`, `Ideal.rieffelLeftMulHom`, `Ideal.rieffel_endEnd_eq_leftMul`
- `IsSimpleRing.rieffelLeftMulEquivEndEnd`
- `IsSimpleRing.rieffel_simpleArtinian_matrixOverDivRing`
- `IsSemisimpleRing.rieffel_piMatrixOverDivRing`
- `Ring.wedderburnArtin_blocks_unique`
- `IsSemisimpleRing.iff_mulOpposite`
- `IsSemisimpleRing.iff_finiteDirectSum_minimalRightIdeals`

**Sources**: [Rieffel 1965](https://doi.org/10.1073/pnas.54.6.1513), *A general Wedderburn theorem*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; Jacobson 1989, *Basic algebra. II*; [Pierce 1982](https://doi.org/10.1007/978-1-4757-0163-0), *Associative Algebras*


### Associative Separability, Geometric Semisimplicity, and Base Change over Fields

`PaperLib.RingTheory.Semisimple.Separable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Semisimple/Separable.lean) · 47 public theorems · 6 definitions · 935 lines

Auslander--Goldman associative separability (`Algebra.IsAssociativeSeparable`), geometric semisimplicity (`Algebra.IsGeometricallySemisimple`), and base change of semisimple algebras over fields: Villamayor--Zelinsky automatic finiteness, relative Maschke tensor semisimplicity, explicit `R`-linear enveloping retraction descent (`Algebra.envelopingRetract`), the five-way Bourbaki--Chevalley--Auslander--Goldman equivalence, perfection equivalence and Chevalley's tensor product theorem over perfect fields, and the purely inseparable quadratic counterexample `K[X] / (X ^ 2 - T)` over `K = RatFunc (ZMod 2)`.

**Main declarations**

- `Algebra.IsAssociativeSeparable.finite_of_projective`, `Algebra.IsAssociativeSeparable.finiteDimensional`, `Algebra.IsAssociativeSeparable.isSemisimpleRing_tensorProduct`, `Algebra.IsAssociativeSeparable.isSemisimpleRing`, `Algebra.isAssociativeSeparable_iff_isSemisimpleRing_enveloping`
- `Algebra.IsGeometricallySemisimple`, `Algebra.envelopingRetract`, `Algebra.isAssociativeSeparable_iff_baseChange_of_retract`, `Algebra.isAssociativeSeparable_baseChange_iff`
- `Algebra.instIsAssociativeSeparablePi`, `Algebra.isAssociativeSeparable_iff_isSemisimpleRing_of_isAlgClosed`, `Algebra.tfae_isAssociativeSeparable_of_finiteDimensional`, `Algebra.isAssociativeSeparable_iff_isSemisimpleRing_of_perfectField`, `IsSemisimpleRing.tensorProduct_of_perfectField`, `IsSemisimpleRing.tensorProduct_of_charZero`
- `Algebra.inseparableQuadraticPoly`, `Algebra.InseparableQuadraticField`, `Algebra.irreducible_inseparableQuadraticPoly`, `Algebra.inseparableTensorNilpotent`, `Algebra.not_isSemisimpleRing_tensor_inseparableQuadraticField`, `Algebra.not_isGeometricallySemisimple_inseparableQuadraticField`, `Algebra.not_isAssociativeSeparable_inseparableQuadraticField`

**Sources**: [Auslander & Goldman 1960](https://doi.org/10.1090/s0002-9947-1960-0121392-6), *The Brauer Group of a Commutative Ring*; [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras Over Commutative Rings*; [Pierce 1982](https://doi.org/10.1007/978-1-4757-0163-0), *Associative Algebras*; Jacobson 1989, *Basic algebra. II*


### Separable Algebras via Casimir Operators, Relative Maschke Splitting, and Hochschild Vanishing

`PaperLib.RingTheory.Semisimple.SeparableBimoduleCasimir.SeparableAlgebraCasimirElementHochschildZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Semisimple/SeparableBimoduleCasimir/SeparableAlgebraCasimirElementHochschildZero.lean) · 73 public theorems · 33 definitions · 1,368 lines

Auslander--Goldman and DeMeyer--Ingraham theory of separable algebras on `Mathlib` and `TauCeti`: `EnvelopingRegularBimodule`, `envelopingMulMap`, `IsSeparabilityIdempotent`, `HasFiniteSeparabilityCasimir`, Casimir projections onto `Mᴬ`, relative Maschke splitting and semisimplicity, Casimir derivation witnesses and `Hⁿ = 0` (`n ≥ 1`) with Hochschild's converse, base-change/tensor permanence, and matrix/polynomial witnesses under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`EnvelopingRegularBimodule`, `of`, `val_of`, `of_val`, `toEnd`, `smul_def`, `smul_tmul_of`, `mulOpLinear`, `mulOpLinear_tmul`, `mulOpLinear_one`, `envelopingMulMap`, `envelopingMulMap_tmul`, `envelopingMulMap_eq_of_mulOpLinear`, `envelopingMulMap_surjective`, `IsSeparabilityIdempotent`, `isSeparabilityIdempotent_iff`, `IsSeparabilityIdempotent.mul_eq_mulOpLinear_tmul_one_mul`, `IsSeparabilityIdempotent.isIdempotentElem`, `IsSeparableAlgebra`, `HasFiniteSeparabilityCasimir`, `hasFiniteSeparabilityCasimir_iff`, `finiteCasimirTensor`, `mulOpLinear_finiteCasimirTensor`, `isSeparabilityIdempotent_finiteCasimirTensor_iff`, `IsSeparabilityIdempotent.envelopingMulSection`, `IsSeparabilityIdempotent.envelopingMulMap_comp_section`, `projective_envelopingBimodule_iff_exists_isSeparabilityIdempotent`, `isSeparableAlgebra_iff_exists_isSeparabilityIdempotent`, `exists_isSeparabilityIdempotent_iff_hasFiniteSeparabilityCasimir`, `envelopingSeparabilityIdempotent`, `isSeparabilityIdempotent_envelopingSeparabilityIdempotent`, `tfae_isSeparableAlgebra_casimir`, `isSeparableAlgebra_iff_separabilityIdempotent`, `hochschildBimoduleCenter`, `mem_hochschildBimoduleCenter_iff`, `casimirBimoduleOp`, `casimirBimoduleOp_tmul`, `casimirBimoduleOp_eq_self_of_mem_center`, `casimirBimoduleOp_mul`, `casimirBimoduleOp_mem_center` …

**Sources**: [Auslander & Goldman 1960](https://doi.org/10.1090/s0002-9947-1960-0121392-6), *The Brauer Group of a Commutative Ring*; [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras Over Commutative Rings*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Pierce 1982](https://doi.org/10.1007/978-1-4757-0163-0), *Associative Algebras*


