# Word Series

Area `PaperLib.RingTheory.WordSeries` of DeepMind's PaperLib: 10 modules, 617 public theorems, 123 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelianMilnor` | 32 | Abelianisation Map, Closed Commutator Kernel, and Milnor-Algebra Bridge for Word Series |
| `Calculus` | 140 | Formal Calculus on Noncommutative Word Series |
| `ChainRule` | 17 | Noncommutative Cyclic Chain Rule and Jacobi Coordinate-Change Invariance |
| `CyclicSymm` | 56 | Cyclic Symmetrisation and the Noncommutative Euler Identity |
| `Jacobi` | 87 | Cyclic Derivatives, Filtration-Closed Ideals, and Completed Jacobi Algebras |
| `JacobiWitnesses` | 20 | Concrete Completed Jacobi Algebra Witnesses |
| `PotentialEquivalence` | 72 | Potential Equivalences, Tail Truncation, and Filtration Agreement for Word Series |
| `Shuffle` | 92 | Shuffle Algebra on Noncommutative Word Series |
| `Ultrametric` | 6 | Order Filtration, Properness, and Ultrametric Completeness on Word Series |
| `Unitriangular` | 95 | Filtration Convergence, Automatic Continuity, and Unitriangular Automorphisms |

### Abelianisation Map, Closed Commutator Kernel, and Milnor-Algebra Bridge for Word Series

`PaperLib.RingTheory.WordSeries.AbelianMilnor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WordSeries/AbelianMilnor.lean) · 32 public theorems · 6 definitions · 957 lines

This module establishes the abelianisation homomorphism `toMvPowerSeries`, its closed commutator kernel theorem, and the abelianisation bridge from formal noncommutative Jacobi algebras to commutative Milnor algebras in `MvPowerSeries`:

1. Words of fixed commutative exponent (`FreeMonoid.wordsWithExponent`), the surjective abelianisation homomorphism `toMvPowerSeries`, order bounds (`le_order_toMvPowerSeries`), `pderiv` intertwining (`pderiv_toMvPowerSeries_eq`), and `toMvPowerSeries_mem_span_range_X_pow`.
2. Monomial permutation differences lie in `TwoSidedIdeal.commutatorIdeal`, giving `TwoSidedIdeal.ker toMvPowerSeries.toRingHom = filtrationClosure (commutatorIdeal _)` over any finite alphabet and commutative ring, together with the induced algebra isomorphism `closedAbelianizationEquivMvPowerSeries`.
3. Over a commutative Noetherian ring on a finite alphabet, every ideal of `MvPowerSeries ι R` is `(X_i)`-adically closed (`mvPowerSeries_iInf_sup_span_X_pow_eq`), whence `toMvPowerSeries` sends `jacobiIdeal f` into `MvPowerSeries.jacobianIdeal (toMvPowerSeries f)` and induces the surjective bridges `jacobiToMvMilnor` and `abelianizationJacobiToMvMilnor`, with exact kernel characterisation `toMvPowerSeries_mem_jacobianIdeal_iff`.
4. Under nilpotence or finite filtration containment `filtrationTwoSided N ≤ jacobiIdeal f ⊔ TwoSidedIdeal.commutatorIdeal _`, `abelianizationJacobiToMvMilnor` promotes to an algebra isomorphism `abelianizationJacobiEquivMvMilnorOfFiltrationLe`.
5. Explicit positive and negative `Fin 2` witnesses over `ℚ`.

**Main declarations**

- `FreeMonoid.wordsWithExponent`
- `TauCeti.WordSeries.toMvPowerSeries`
- `TauCeti.WordSeries.toMvPowerSeries_surjective`
- `TauCeti.WordSeries.le_order_toMvPowerSeries`
- `TauCeti.WordSeries.pderiv_toMvPowerSeries_eq`
- `TauCeti.WordSeries.toMvPowerSeries_mem_span_range_X_pow`
- `TauCeti.WordSeries.monomial_sub_monomial_mem_commutatorIdeal`
- `TauCeti.WordSeries.toMvPowerSeries_eq_zero_iff_mem_filtrationClosure_commutatorIdeal`
- `TauCeti.WordSeries.ker_toMvPowerSeries_eq_filtrationClosure_commutatorIdeal`
- `TauCeti.WordSeries.closedAbelianizationEquivMvPowerSeries`
- `TauCeti.WordSeries.mvPowerSeries_iInf_sup_span_X_pow_eq`
- `TauCeti.WordSeries.toMvPowerSeries_jacobiIdeal_le`
- `TauCeti.WordSeries.toMvPowerSeries_mem_jacobianIdeal_iff`
- `TauCeti.WordSeries.jacobiToMvMilnor`
- `TauCeti.WordSeries.abelianizationJacobiToMvMilnor`
- `TauCeti.WordSeries.abelianizationJacobiEquivMvMilnorOfFiltrationLe`
- `TauCeti.WordSeries.exists_abelianMilnor_witnesses`

**Sources**: [Derksen, Weyman & Zelevinsky 2008](https://doi.org/10.1007/s00029-008-0057-9), *Quivers with potentials and their representations I: Mutations*; [Donovan & Wemyss 2016](https://doi.org/10.1215/00127094-3449887), *Noncommutative deformations and flops*; [Greuel, Lossen & Shustin 2007](https://doi.org/10.1007/3-540-28419-2), *Introduction to Singularities and Deformations*; [Milnor 1969](https://doi.org/10.1515/9781400881819), *Singular Points of Complex Hypersurfaces*; [Berstel & Reutenauer 2010](https://doi.org/10.1017/cbo9780511760860), *Noncommutative Rational Series with Applications*


### Formal Calculus on Noncommutative Word Series

`PaperLib.RingTheory.WordSeries.Calculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WordSeries/Calculus.lean) · 140 public theorems · 30 definitions · 1,445 lines

Flags: 1 formalization caveat

This module develops the formal algebraic calculus on noncommutative multivariate formal power series `TauCeti.WordSeries ι R` ($R\langle\langle z_i : i \in \iota \rangle\rangle$ over `FreeMonoid ι`): multiplicative inversion via word-composition sums, multivariate formal substitution and its associativity, right and left multiplicative shift substitutions (`z_i ↦ z_i * S` and `z_i ↦ S * z_i`) with their compositional inverses and unique solutions to cumulant-type functional equations, the noncommutative multivariate formal inverse function theorem, degree-homogeneous scaling, and the univariate `R`-algebra equivalence with `PowerSeries R`.

**Main declarations**

- `TauCeti.WordSeries.wordFactorizations`, `TauCeti.WordSeries.nonemptyCompositions`, `TauCeti.WordSeries.invOneSub`, `TauCeti.WordSeries.invUnit`, `TauCeti.WordSeries.unitOfConstantCoeffEqOne`, `TauCeti.WordSeries.isUnit_iff_isUnit_constantCoeff`: word-composition sums, geometric inverse `(1 - f)⁻¹`, unipotent inverse, and unit characterization by invertible constant term.
- `TauCeti.WordSeries.wordsOfLength`, `TauCeti.WordSeries.wordsOfLengthLe`, `TauCeti.WordSeries.subst`, `TauCeti.WordSeries.substAlgHom`, `TauCeti.WordSeries.subst_subst`: multivariate formal substitution, its `R`-algebra homomorphism, and associativity.
- `TauCeti.WordSeries.substRight`, `TauCeti.WordSeries.substLeft`, `TauCeti.WordSeries.invRight`, `TauCeti.WordSeries.invLeft`, `TauCeti.WordSeries.substRightAlgEquiv`, `TauCeti.WordSeries.substLeftAlgEquiv`, `TauCeti.WordSeries.existsUnique_eq_one_add_substRight`, `TauCeti.WordSeries.existsUnique_eq_one_add_substLeft`: multiplicative shift substitutions, their inverses, and unique solutions to `M = 1 + R(z M)` and `M = 1 + R(M z)`.
- `TauCeti.WordSeries.linearPart`, `TauCeti.WordSeries.linearFamily`, `TauCeti.WordSeries.IsFormalInvertible`, `TauCeti.WordSeries.formalInv`, `TauCeti.WordSeries.formalSubstAlgEquiv`, `TauCeti.WordSeries.isFormalInvertible_iff_isUnit_linearPart`, `TauCeti.WordSeries.isFormalInvertible_iff_isUnit_det_linearPart`: linear part, chain rule, and the noncommutative multivariate formal inverse function theorem.
- `TauCeti.WordSeries.scale`, `TauCeti.WordSeries.scaleAlgHom`, `TauCeti.WordSeries.powerSeriesAlgEquiv`: degree-homogeneous scaling and univariate `R`-algebra equivalence with `PowerSeries R`.

**Sources**: [Berstel & Reutenauer 2010](https://doi.org/10.1017/cbo9780511760860), *Noncommutative Rational Series with Applications*; [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*


### Noncommutative Cyclic Chain Rule and Jacobi Coordinate-Change Invariance

`PaperLib.RingTheory.WordSeries.ChainRule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WordSeries/ChainRule.lean) · 17 public theorems · 3 definitions · 452 lines

Split cyclic derivative (`cyclicDerivSplit`), the noncommutative cyclic chain rule (`cyclicDeriv_subst`), and formal coordinate-change invariance of `jacobiIdeal` and `JacobiAlgebra` on `TauCeti.WordSeries ι R`.

**Main declarations**

- `TauCeti.WordSeries.cyclicDerivSplit`
- `TauCeti.WordSeries.cyclicDerivSplit_mul_left`
- `TauCeti.WordSeries.cyclicDeriv_mul`
- `TauCeti.WordSeries.cyclicDerivSplit_mem_of_filtrationClosure`
- `TauCeti.WordSeries.cyclicDeriv_subst`
- `TauCeti.WordSeries.jacobiIdeal_formalSubstAlgEquiv`
- `TauCeti.WordSeries.jacobiAlgebraFormalSubstEquiv`
- `TauCeti.WordSeries.jacobiIdeal_eq_of_cyclicDeriv_eq`
- `TauCeti.WordSeries.jacobiAlgebraAlgEquivOfCyclicDerivEq`

**Sources**: [Derksen, Weyman & Zelevinsky 2008](https://doi.org/10.1007/s00029-008-0057-9), *Quivers with potentials and their representations I: Mutations*; [Rota, Sagan & Stein 1980](https://doi.org/10.1016/0021-8693(80)90133-7), *A cyclic derivative in noncommutative algebra*; [Berstel & Reutenauer 2010](https://doi.org/10.1017/cbo9780511760860), *Noncommutative Rational Series with Applications*; [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*


### Cyclic Symmetrisation and the Noncommutative Euler Identity

`PaperLib.RingTheory.WordSeries.CyclicSymm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WordSeries/CyclicSymm.lean) · 56 public theorems · 7 definitions · 934 lines

Cyclic differential operators and the noncommutative Euler identity on `TauCeti.WordSeries ι R` and `FreeAlgebra R ι`:

1. Left strike-off derivative (`leftStrikeDeriv`), homogeneous projection (`homogeneousPart`), cyclic symmetrisation (`cyclicSymm`), `IsCyclicallySymmetric`, commutator decomposition, and the Euler identity.
2. `FreeAlgebra` counterparts (`FreeAlgebra.leftStrikeDeriv`, `FreeAlgebra.cyclicSymm`, `FreeAlgebra.IsCyclicallySymmetric`) and their Euler identity.

**Main declarations**

- `TauCeti.WordSeries.leftStrikeDeriv`, `TauCeti.WordSeries.homogeneousPart`, `TauCeti.WordSeries.cyclicSymm`, `TauCeti.WordSeries.IsCyclicallySymmetric`, `TauCeti.WordSeries.cyclicDeriv_eq_leftStrikeDeriv_cyclicSymm`, `TauCeti.WordSeries.sum_X_mul_leftStrikeDeriv_sub_eq_zero_iff_coeff_mul_comm`, `TauCeti.WordSeries.sum_X_mul_leftStrikeDeriv_sub_eq_zero_of_isCyclicallySymmetric`.
- `FreeAlgebra.leftStrikeDeriv`, `FreeAlgebra.cyclicSymm`, `FreeAlgebra.IsCyclicallySymmetric`, `FreeAlgebra.sum_ι_mul_leftStrikeDeriv_sub_eq_zero_iff_coeff_mul_comm`, `FreeAlgebra.sum_ι_mul_leftStrikeDeriv_sub_eq_zero_of_isCyclicallySymmetric`.

**Sources**: [Rota, Sagan & Stein 1980](https://doi.org/10.1016/0021-8693(80)90133-7), *A cyclic derivative in noncommutative algebra*; [Derksen, Weyman & Zelevinsky 2008](https://doi.org/10.1007/s00029-008-0057-9), *Quivers with potentials and their representations I: Mutations*; [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Berstel & Reutenauer 2010](https://doi.org/10.1017/cbo9780511760860), *Noncommutative Rational Series with Applications*


### Cyclic Derivatives, Filtration-Closed Ideals, and Completed Jacobi Algebras

`PaperLib.RingTheory.WordSeries.Jacobi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WordSeries/Jacobi.lean) · 87 public theorems · 22 definitions · 1,024 lines

Cyclic differential calculus on `TauCeti.WordSeries ι R`, monomial and truncation helpers, degree-filtration closure of two-sided ideals, completed Jacobi algebras of formal potentials, general algebra abelianizations, and a finite-codimension finite-dimensionality criterion. Concrete characteristic-zero dimension, noncommutativity, and sharpness witnesses live in `PaperLib.RingTheory.WordSeries.JacobiWitnesses`.

**Main declarations**

- `TwoSidedIdeal.commutatorIdeal`, `Algebra.Abelianization`, `Algebra.toAbelianization`, `Algebra.abelianizationLift`, `Algebra.abelianizationMap`, `Algebra.abelianizationAlgEquivOfAlgEquiv`, `Algebra.abelianizationAlgEquivSelf`.
- `TauCeti.WordSeries.X_eq_monomial`, `TauCeti.WordSeries.one_eq_monomial_one`, `TauCeti.WordSeries.X_pow_eq_monomial`, `TauCeti.WordSeries.map_monomial_one_eq_lift`, `TauCeti.WordSeries.sub_truncSum_mem_filtration`, `TauCeti.WordSeries.finrank_le_card_of_span_range`.
- `TauCeti.WordSeries.cyclicDeriv`, `coeff_cyclicDeriv`, `cyclicDeriv_X`, `cyclicDeriv_X_pow`, `cyclicDeriv_monomial`, `cyclicDeriv_mul_comm`, `cyclicDeriv_commutator`, `cyclicDeriv_mem_filtration`.
- `TauCeti.WordSeries.filtrationTwoSided`, `filtrationClosure`, `mem_filtrationClosure_iff`, `filtrationClosure_idem`, `filtrationClosure_eq_self_of_filtration_le`, `filtrationClosure_comap_formalSubstAlgEquiv`, `closedTwoSidedIdeal`, `filtrationTwoSided_le_iff_wordsOfLength`, `evalTruncAlgHom`.
- `TauCeti.WordSeries.jacobiIdeal`, `JacobiAlgebra`, `jacobiMk`, `jacobiLift`, `jacobiMk_eq_truncSum`, `jacobiIdeal_le_iff`, `finiteDimensional_jacobiAlgebra_of_filtration_le`.

**Sources**: [Derksen, Weyman & Zelevinsky 2008](https://doi.org/10.1007/s00029-008-0057-9), *Quivers with potentials and their representations I: Mutations*; [Rota, Sagan & Stein 1980](https://doi.org/10.1016/0021-8693(80)90133-7), *A cyclic derivative in noncommutative algebra*; [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*; [Berstel & Reutenauer 2010](https://doi.org/10.1017/cbo9780511760860), *Noncommutative Rational Series with Applications*


### Concrete Completed Jacobi Algebra Witnesses

`PaperLib.RingTheory.WordSeries.JacobiWitnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WordSeries/JacobiWitnesses.lean) · 20 public theorems · 8 definitions · 678 lines

Concrete characteristic-zero formal potentials `x ^ 2 + y ^ n` and `x * y ^ 2 + x ^ 4` on `Fin 2`, explicit finite-dimensional matrix representations (9-dimensional noncommutative and 5-dimensional commutative), exact dimensions of completed Jacobi algebras and their abelianizations, a 9-dimensional noncommutative-vs.-commutative separation witness, and an infinite-dimensionality sharpness witness for the zero potential.

**Main declarations**

- `TauCeti.WordSeries.lengthOnePotential`, `TauCeti.WordSeries.lengthTwoPotential`: concrete two-variable formal potentials `x ^ 2 + y ^ n` and `x * y ^ 2 + x ^ 4`.
- `TauCeti.WordSeries.cyclicDeriv_zero_lengthOne`, `cyclicDeriv_one_lengthOne`, `cyclicDeriv_zero_lengthTwo`, `cyclicDeriv_one_lengthTwo`: explicit cyclic partial derivatives.
- `TauCeti.WordSeries.filtrationTwoSided_pred_le_span_lengthOne`, `filtrationTwoSided_le_span_lengthOne`, `jacobiAlgebraLengthOneAlgEquiv`, `finrank_jacobiAlgebra_lengthOne`, `jacobiAlgebraLengthOne_mul_comm`, `finrank_abelianization_jacobiAlgebra_lengthOne`: explicit isomorphism `JacobiAlgebra (x ^ 2 + y ^ n) ≃ₐ[K] K[X] ⧸ (X ^ (n - 1))` and commutativity.
- `TauCeti.WordSeries.filtrationTwoSided_six_le_span_lengthTwo`, `filtrationTwoSided_seven_le_span_lengthTwo`, `finiteDimensional_jacobiAlgebra_lengthTwo`, `jacobiMk_lengthTwo_not_comm`, `finrank_jacobiAlgebra_lengthTwo`, `finrank_abelianization_jacobiAlgebra_lengthTwo`, `isEmpty_algEquiv_jacobiAlgebra_lengthTwo_lengthOne`, `finrank_jacobiAlgebra_lengthTwo_eq_abelianization_add_four`: 9-dimensional noncommutative Jacobi algebra, 5-dimensional abelianization, Toda-type dimension drop, and non-isomorphism against `JacobiAlgebra (x ^ 2 + y ^ 10)`.
- `TauCeti.WordSeries.not_finiteDimensional_jacobiAlgebra_zero`: sharpness witness showing `JacobiAlgebra 0` is infinite-dimensional over every field and nonempty alphabet.

**Sources**: [Donovan & Wemyss 2016](https://doi.org/10.1215/00127094-3449887), *Noncommutative deformations and flops*; [Derksen, Weyman & Zelevinsky 2008](https://doi.org/10.1007/s00029-008-0057-9), *Quivers with potentials and their representations I: Mutations*; [Greuel, Lossen & Shustin 2007](https://doi.org/10.1007/3-540-28419-2), *Introduction to Singularities and Deformations*; [Berstel & Reutenauer 2010](https://doi.org/10.1017/cbo9780511760860), *Noncommutative Rational Series with Applications*


### Potential Equivalences, Tail Truncation, and Filtration Agreement for Word Series

`PaperLib.RingTheory.WordSeries.PotentialEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WordSeries/PotentialEquivalence.lean) · 72 public theorems · 8 definitions · 891 lines

This module develops high-degree tail truncation, filtration agreement, unitriangular equivalence, and the hierarchy of equivalence relations on formal potentials in `TauCeti.WordSeries ι R`:

1. High-degree tail truncation `truncGeSeries R ι n` (`f - truncSeries R ι n f`), its coefficient and filtration API, and the big-O filtration agreement relation `AgreeBelow n f g` (`f - g ∈ filtration n`).
2. Unitriangular algebra equivalences `IsUnitriangularEquiv e` (`∀ i, e (X i) - X i ∈ filtration 2`) and their characterization via `HasUnitriangularDepth e.toAlgHom 1`.
3. Cyclic equivalence `CyclicEquiv f g` (`f - g ∈ closedCommutatorSubmodule`), its linearity and algebra-homomorphism invariance, degree-by-degree homogeneous characterization `cyclicEquiv_iff_forall_homogeneousPart`, vanishing of `cyclicSymm` and `cyclicDeriv` on `closedCommutatorSubmodule`, and characteristic-zero characterization via `constantCoeff` and `cyclicSymm`.
4. Jacobi-ideal equality `JacobiIdealEq f g` (`jacobiIdeal f = jacobiIdeal g`) and potential equivalence `PotentialEquiv R f g` (`Nonempty (JacobiAlgebra f ≃ₐ[R] JacobiAlgebra g)`), the implication chain `CyclicEquiv → JacobiIdealEq → PotentialEquiv`, invariance under formal substitution equivalences, and invariance of Jacobson dimension `Algebra.jdim` and `Algebra.Group.Abelianization`.
5. Explicit `Fin 2` witnesses over `ℚ` proving that all inclusions in the hierarchy `Eq ⊂ CyclicEquiv ⊂ JacobiIdealEq ⊂ PotentialEquiv` are strict.

**Main declarations**

- `WordSeries.truncGeSeries`, `truncGeSeries_def`, `truncGeSeries_apply`, `coeff_truncGeSeries`, `truncSeries_add_truncGeSeries`, `truncGeSeries_mem_filtration`, `truncGeSeries_eq_self_iff`, `truncSeries_eq_sum_homogeneousPart`.
- `WordSeries.AgreeBelow`, `agreeBelow_def`, `agreeBelow_iff`, `agreeBelow_iff_coeff`, `agreeBelow_iff_truncSeries_eq`, `AgreeBelow.refl`, `AgreeBelow.symm`, `AgreeBelow.trans`, `agreeBelow_equivalence`, `AgreeBelow.antitone`, `AgreeBelow.add`, `AgreeBelow.sub`, `AgreeBelow.mul`, `eq_of_forall_agreeBelow`.
- `WordSeries.IsUnitriangularEquiv`, `isUnitriangularEquiv_def`, `isUnitriangularEquiv_iff`, `isUnitriangularEquiv_iff_hasUnitriangularDepth_one`, `isUnitriangularEquiv_refl`, `IsUnitriangularEquiv.symm`, `IsUnitriangularEquiv.trans`, `IsUnitriangularEquiv.agreeBelow_two`.
- `WordSeries.CyclicEquiv`, `cyclicEquiv_def`, `cyclicEquiv_iff`, `CyclicEquiv.refl`, `CyclicEquiv.symm`, `CyclicEquiv.trans`, `cyclicEquiv_equivalence`, `cyclicEquiv_mul_comm`, `cyclicEquiv_add`, `cyclicEquiv_smul`, `cyclicEquiv_map_of_filtration_preserving`, `cyclicEquiv_map`, `homogeneousPart_mul`, `cyclicEquiv_iff_forall_homogeneousPart`, `cyclicSymm_eq_zero_of_mem_closedCommutatorSubmodule`, `cyclicEquiv_iff_constantCoeff_and_cyclicSymm`, `cyclicDeriv_eq_zero_of_mem_closedCommutatorSubmodule`, `CyclicEquiv.cyclicDeriv_eq`.
- `WordSeries.JacobiIdealEq`, `jacobiIdealEq_def`, `jacobiIdealEq_iff`, `JacobiIdealEq.refl`, `JacobiIdealEq.symm`, `JacobiIdealEq.trans`, `jacobiIdealEq_equivalence`, `JacobiIdealEq.smul_isUnit`.
- `WordSeries.PotentialEquiv`, `potentialEquiv_def`, `potentialEquiv_iff`, `PotentialEquiv.refl`, `PotentialEquiv.symm`, `PotentialEquiv.trans`, `potentialEquiv_equivalence`, `CyclicEquiv.jacobiIdealEq`, `CyclicEquiv.jacobiAlgebraEquiv`, `CyclicEquiv.potentialEquiv`, `JacobiIdealEq.jacobiAlgebraEquiv`, `JacobiIdealEq.potentialEquiv`, `PotentialEquiv.of_formalSubstAlgEquiv`, `PotentialEquiv.jdim_eq`, `PotentialEquiv.abelianizationEquiv`.
- `WordSeries.exists_cyclicEquiv_noncomm_witness`, `WordSeries.exists_potentialEquiv_not_cyclicEquiv_witness`, `WordSeries.exists_potentialEquiv_not_jacobiIdealEq_witness`.

**Sources**: [Derksen, Weyman & Zelevinsky 2008](https://doi.org/10.1007/s00029-008-0057-9), *Quivers with potentials and their representations I: Mutations*; [Donovan & Wemyss 2016](https://doi.org/10.1215/00127094-3449887), *Noncommutative deformations and flops*; [Berstel & Reutenauer 2010](https://doi.org/10.1017/cbo9780511760860), *Noncommutative Rational Series with Applications*; [Greuel, Lossen & Shustin 2007](https://doi.org/10.1007/3-540-28419-2), *Introduction to Singularities and Deformations*


### Shuffle Algebra on Noncommutative Word Series

`PaperLib.RingTheory.WordSeries.Shuffle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WordSeries/Shuffle.lean) · 92 public theorems · 12 definitions · 1,075 lines

Flags: 1 formalization caveat

Shuffle product `f ⧢ g` on `TauCeti.WordSeries ι R`, commutative algebra wrapper `ShuffleWordSeries ι R`, shuffle powers, geometric shuffle inversion, `Pi`-valued product isomorphism, and concrete witnesses on `Fin 2` over `ℤ`.

**Main declarations**

- `List.unshuffleSplits`, `List.unshuffleSplits_nil`, `List.unshuffleSplits_cons`, `List.length_add_length_of_mem_unshuffleSplits`, `List.unshuffleSplits_perm_swap`, `List.count_unshuffleSplits_eq_count_shuffleWords`.
- `TauCeti.WordSeries.shuffleMul`, `TauCeti.WordSeries.coeff_shuffleMul`, `TauCeti.WordSeries.shuffleMul_comm`, `TauCeti.WordSeries.shuffleMul_assoc`, `TauCeti.WordSeries.constantCoeff_shuffleMul`, `TauCeti.WordSeries.shuffleMul_mem_filtration`, `TauCeti.WordSeries.coeff_monomial_shuffleMul_monomial`, `TauCeti.WordSeries.coeff_of_mul_shuffleMul`, `TauCeti.WordSeries.X_mul_shuffleMul_X_mul`, `TauCeti.WordSeries.X_mul_shuffleMul_C`, `TauCeti.WordSeries.C_shuffleMul_X_mul`.
- `TauCeti.WordSeries.ShuffleWordSeries`, `TauCeti.WordSeries.toShuffle`, `TauCeti.WordSeries.shuffleConstantCoeff`, `TauCeti.WordSeries.shuffleFiltration`, `TauCeti.WordSeries.shufflePow`.
- `TauCeti.WordSeries.shInvOneSub`, `TauCeti.WordSeries.shInvUnit`, `TauCeti.WordSeries.shInv`, `TauCeti.WordSeries.shuffleMul_shInv_self`, `TauCeti.WordSeries.shInv_shuffleMul_self`, `TauCeti.WordSeries.constantCoeff_shInv`, `TauCeti.WordSeries.shInv_shInv`, `TauCeti.WordSeries.shInv_shuffleMul`, `TauCeti.WordSeries.isUnit_toShuffle_iff`.
- `TauCeti.WordSeries.piShuffleEquiv`, `TauCeti.WordSeries.coeff_shuffleMul_pi`, `TauCeti.WordSeries.isUnit_toShuffle_pi_iff`, `TauCeti.WordSeries.mk_coeff_shInv_pi`, `TauCeti.WordSeries.coeff_shInv_pi`.
- `TauCeti.WordSeries.X_zero_shuffleMul_X_one`, `TauCeti.WordSeries.X_zero_shuffleMul_X_one_ne_mul`, `TauCeti.WordSeries.shInvOneSub_X_zero_coeff_zero_zero`.

**Sources**: [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Berstel & Reutenauer 2010](https://doi.org/10.1017/cbo9780511760860), *Noncommutative Rational Series with Applications*; [Murua & Sanz-Serna 2015](https://doi.org/10.1007/s10208-015-9295-3), *Word Series for Dynamical Systems and Their Numerical Integrators*


### Order Filtration, Properness, and Ultrametric Completeness on Word Series

`PaperLib.RingTheory.WordSeries.Ultrametric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WordSeries/Ultrametric.lean) · 6 public theorems · 9 definitions · 834 lines

This module develops the order valuation `TauCeti.WordSeries.order`, the proper/non-proper/purely improper dichotomy, the parameterized ultrametric `TauCeti.WordSeries.kappa`, the bundled complete ultrametric wrapper `TauCeti.WordSeries.UltrametricWordSeries`, and Banach contraction fixed-point principles on `TauCeti.WordSeries ι R`.

**Main declarations**

- `TauCeti.WordSeries.order`, `order_def`, `order_zero`, `order_eq_top_iff`, `order_ne_top_iff`, `le_order_iff`, `natCast_le_order_iff`, `exists_coeff_ne_zero_of_order_eq_coe`, `min_order_le_add`, `order_neg`, `order_sub_comm`, `order_add_order_le_mul`, `order_C`, `order_one`, `order_X`, `order_monomial`: `ℕ∞`-valued order of a noncommutative word series.
- `TauCeti.WordSeries.properPart`, `TauCeti.WordSeries.IsProper`, `TauCeti.WordSeries.IsNonProper`, `TauCeti.WordSeries.IsPurelyImproper`, `isProper_properPart`, `constantCoeff_properPart`, `one_le_order_properPart`, `isProper_iff_one_le_order`, `isPurelyImproper_pi_iff`, `isPurelyImproper_implies_isNonProper`, `isPurelyImproper_iff_isNonProper_of_unique`, `exists_isNonProper_not_isPurelyImproper_of_nontrivial`: properness and constant-term units.
- `TauCeti.WordSeries.ultrametricPow`, `TauCeti.WordSeries.kappa`, `ultrametricPow_top`, `ultrametricPow_coe`, `ultrametricPow_nonneg`, `ultrametricPow_antitone`, `ultrametricPow_add`, `kappa_def`, `kappa_nonneg`, `kappa_self`, `kappa_eq_zero_iff`, `kappa_symm`, `kappa_triangle_max`, `kappa_triangle`, `kappa_le_pow_iff`, `kappa_filtration_shift`: the order ultrametric `κ_σ(f, g) = σ ^ order (f - g)`.
- `TauCeti.WordSeries.UltrametricWordSeries`, `UltrametricWordSeries.ofWordSeries`, `isClosed_isProper`, `completeSpace_isProper`: complete ultrametric space wrapper and closedness of the proper subspace.
- `TauCeti.WordSeries.existsUnique_fixedPt_of_kappa_le`, `TauCeti.WordSeries.existsUnique_fixedPt_isProper_of_kappa_le`: unbundled Banach fixed-point theorems for contractions with respect to `kappa`.
- `TauCeti.WordSeries.order_X_zero`, `TauCeti.WordSeries.kappa_half_X_zero_X_one`, `TauCeti.WordSeries.existsUnique_fixedPt_one_add_X_zero_mul`, `TauCeti.WordSeries.existsUnique_fixedPt_isProper_X_zero_add_sq`: concrete witnesses on `Fin 2` over `ℤ`.

**Sources**: [Berstel & Reutenauer 2010](https://doi.org/10.1017/cbo9780511760860), *Noncommutative Rational Series with Applications*; [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Filtration Convergence, Automatic Continuity, and Unitriangular Automorphisms

`PaperLib.RingTheory.WordSeries.Unitriangular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WordSeries/Unitriangular.lean) · 95 public theorems · 18 definitions · 1,482 lines

Flags: 1 formalization caveat

Filtration Cauchy convergence and limits on `TauCeti.WordSeries ι R`, filtration-closed additive submodules and the closed commutator submodule, automatic continuity and filtration preservation of algebra endomorphisms over finite-alphabet fields, powers of the augmentation filtration ideal, a closed-ideal Nakayama lemma, degree truncation `truncSeries`, unitriangular automorphisms with finite depth, projective limits of depth-growing automorphisms, the commutator-chase limit lemma, elementary properties of closed ideals in quotients, and concrete non-trivial witnesses over `Fin 2` and `ℤ`.

**Main declarations**

- `TauCeti.WordSeries.IsFiltCauchy`, `IsFiltLimit`, `filtLimit`, `isFiltLimit_unique`, `isFiltLimit_filtLimit`, `isFiltCauchy_iff_exists_isFiltLimit`, `isFiltCauchy_of_step_mem_filtration`, `sub_filtLimit_mem_filtration`, `isFiltLimit_add`, `isFiltLimit_sub`, `isFiltLimit_neg`, `isFiltLimit_smul`, `isFiltLimit_mul`, `isFiltLimit_mem_filtrationClosure`, `isFiltLimit_map_of_filtration_le`.
- `TauCeti.WordSeries.filtClosureSubmodule`, `mem_filtClosureSubmodule_iff`, `filtClosureSubmodule_idem`, `isFiltLimit_mem_filtClosureSubmodule`, `commutatorSubmodule`, `sub_mul_mem_commutatorSubmodule`, `closedCommutatorSubmodule`, `closedCommutatorSubmodule_comap_of_filtration_preserving`, `map_mem_closedCommutatorSubmodule_of_algHom`.
- `TauCeti.WordSeries.constantCoeff_algHom_eq`, `algHom_mem_filtration`, `algHom_eq_subst`, `map_mem_closedCommutatorSubmodule`, `filtrationClosure_comap_of_algEquiv`, `pow_filtration_one_eq_filtration`, `TwoSidedIdeal.pow_le_of_filtrationClosure_eq`.
- `TauCeti.WordSeries.truncSeries`, `truncSeries_def`, `coeff_truncSeries`, `ker_truncSeries`, `TauCeti.WordSeries.unitriangularAlgEquiv`, `HasUnitriangularDepth`, `hasUnitriangularDepth_iff_truncSeries`, `hasUnitriangularDepth_iff_sub_mem_filtration`, `isUnitriangular_bijective_of_depth`, `hasUnitriangularDepth_unitriangularAlgEquiv`, `hasUnitriangularDepth_comp`, `hasUnitriangularDepth_symm`, `compPrefix`, `unitriangularLimitAlgEquiv`, `isFiltLimit_compPrefix`, `unitriangularLimitAlgEquiv_mem_filtration_iff`, `chaseLimitEquiv`, `chase_limit_exists`, `chase_limit_exists_of_depth`.
- `TauCeti.WordSeries.closedTwoSidedIdeal_range_mul_units`, `quotientFiltrationClosure`, `comap_quotientFiltrationClosure`, `quotientAlgEquivOfFiltrationPreserving`.
- `TauCeti.WordSeries.shearUnitriangular_depth_and_action`, `TauCeti.WordSeries.chaseLimitEquiv_witness_coeff_zero_one_one`, `TauCeti.WordSeries.commutator_mem_and_X_zero_not_mem_closedCommutatorSubmodule`.

**Sources**: [Derksen, Weyman & Zelevinsky 2008](https://doi.org/10.1007/s00029-008-0057-9), *Quivers with potentials and their representations I: Mutations*; [Berstel & Reutenauer 2010](https://doi.org/10.1017/cbo9780511760860), *Noncommutative Rational Series with Applications*; [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*


