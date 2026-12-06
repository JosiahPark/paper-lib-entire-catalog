# Hom Algebra

Area `PaperLib.Algebra.HomAlgebra` of DeepMind's PaperLib: 18 modules, 1,371 public theorems, 355 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 78 | Hom-Modules, Multiplicative Hom-Algebras, and Hom-Associativity |
| `Bialgebra` | 71 | Manin Triples and Transposed Hom-Poisson Bialgebras |
| `BilinearHomAlgebra` | 119 | Hom-Associative and Hom-Lie Algebras |
| `Bimodule` | 56 | Structure Maps, Module Hom-Associators, and Hom-Associative Bimodules |
| `Coalgebra` | 38 | Hom-Coalgebras and Dual Algebra--Coalgebra Correspondence |
| `Duality` | 18 | Finite-Dimensional Bialgebra Duality: Coadjoint Matched Pairs and Standard Manin Triples |
| `Equiv` | 15 | Equivalences of Multiplicative Hom-Algebras |
| `HomLieSeries` | 55 | Subalgebras, Ideals, Center, and Derived/Central Series of $n$-Hom-Lie Algebras |
| `HomNovikov` | 73 | Hom-Novikov Algebras, Twisting, Untwisting, and Operator Constructions |
| `HomNovikovPoisson` | 70 | Hom-Novikov--Poisson Algebras, Tensor Products, and Shifted Group Algebras |
| `Malcev` | 113 | Hom-Lie Algebras, Hom-Malcev Algebras, and Non-Morphic Twisting |
| `MatchedPair` | 46 | Matched Pairs and Bicrossed Products of Hom-Algebras |
| `NHomLie` | 99 | Hom-Lie Algebras and $n$-Hom-Lie Algebras |
| `NonMultiplicative` | 81 | Non-Multiplicative Hom-Algebras |
| `OOperator` | 92 | O-Operators and Rota--Baxter Operators on Hom-Algebras |
| `QuadraticHomNovikov` | 79 | Quadratic Hom-Novikov Algebras, Higher Yau Twists, and Nilpotency |
| `Representation` | 112 | Hom-Algebra Representations, Bimodules, Semidirect Products, and Duals |
| `TransposedPoisson` | 156 | Hom-Algebras, Transposed Hom-Poisson Algebras, and Hom-Pre-Lie Poisson Algebras |

### Hom-Modules, Multiplicative Hom-Algebras, and Hom-Associativity

`PaperLib.Algebra.HomAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomAlgebra/Basic.lean) · 78 public theorems · 27 definitions · 913 lines

Foundational theory of Hom-modules and multiplicative Hom-algebras over a commutative ring `R`, including Hom-module morphisms, Hom-algebras, Hom-algebra morphisms, the Hom-associator, Hom-associative, Hom-alternative, and Hom-Jordan algebras, the anticommutator plus Hom-algebra, and Yau twisting of ordinary algebras along algebra endomorphisms.

**Main declarations**

- `HomModule`, `HomModuleHom`, `HomModuleEquiv`: `R`-modules equipped with an `R`-linear self-map, together with their morphisms and equivalences.
- `HomAlgebra`, `HomAlgebraHom`: multiplicative Hom-algebras `(A, μ, α)` over `R` and their morphisms.
- `HomAlgebra.homAssociator`: the Hom-associator $\mathrm{as}_A(x, y, z) = \mu(\mu(x, y), \alpha(z)) - \mu(\alpha(x), \mu(y, z))$.
- `HomAlgebra.IsHomAssociative`, `HomAlgebra.IsLeftHomAlternative`, `HomAlgebra.IsRightHomAlternative`, `HomAlgebra.IsHomAlternative`, `HomAlgebra.IsCommutative`, `HomAlgebra.IsHomJordan`: defining predicates for Hom-associative, Hom-alternative, and Hom-Jordan algebras.
- `HomAlgebra.plus`: the plus Hom-algebra $A^+ = (A, x \ast y = x y + y x, \alpha)$ and the theorems that `A.plus` is Hom-Jordan whenever `A` is Hom-alternative (in particular, whenever `A` is Hom-associative).
- `HomAlgebra.ofNonUnitalAlg`, `HomAlgebra.yauTwist`, `HomAlgebra.ofNonUnitalAlgTwist`: untwisted Hom-algebras from ordinary non-unital algebras and Yau's twisting deformation $A_\alpha = (A, \alpha \circ \mu, \alpha)$ along an algebra endomorphism $\alpha$.

**Sources**: [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Makhlouf & Silvestrov 2008](https://doi.org/10.4303/jglta/s070206), *Hom-algebra structures*; [Makhlouf & Silvestrov 2010](https://doi.org/10.1515/forum.2010.040), *Notes on 1-parameter formal deformations of Hom-associative and Hom-Lie algebras*


### Manin Triples and Transposed Hom-Poisson Bialgebras

`PaperLib.Algebra.HomAlgebra.Bialgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomAlgebra/Bialgebra.lean) · 71 public theorems · 22 definitions · 1,143 lines

Coordinate-free Manin triples, standard Manin triples, Hom-Lie bialgebras, infinitesimal Hom-bialgebras, transposed Hom-Poisson bialgebras, the simultaneous-invariance `3`-torsion constraint, and nontrivial `3`-dimensional and `4`-dimensional involutive-twist bialgebra witnesses over arbitrary commutative rings `R` and `ZMod 3`.

**Main declarations**

- `LinearMap.IsInvariantHomBilinForm`, `LinearMap.IsHomManinTriple`, `LinearMap.stdManinBilinForm`, `LinearMap.stdManinBilinForm_isSymm`, `LinearMap.stdManinBilinForm_nondegenerate_of_injective_eval`, `LinearMap.stdManinBilinForm_nondegenerate`, `LinearMap.IsStdHomManinTriple`, `LinearMap.IsStdHomManinTriple.isHomManinTriple_of_injective_eval`, `LinearMap.IsStdHomManinTriple.isHomManinTriple`, `LinearMap.IsTransposedHomPoisson.three_nsmul_mul_br_eq_zero_of_invariant`, `LinearMap.IsTransposedHomPoisson.three_nsmul_mul_br_eq_zero_of_invariant_id`: invariant bilinear forms, Manin triples, standard Manin triples, and the `3`-torsion constraint.
- `LinearMap.IsHomLieBialgebra`, `LinearMap.IsCoboundaryHomLieBialgebra`, `LinearMap.IsInfinitesimalHomBialgebra`, `LinearMap.IsCoboundaryInfinitesimalHomBialgebra`, `LinearMap.IsTransposedHomPoissonBialgebra`, `LinearMap.IsTransposedHomPoissonBialgebra.isHomLieBialgebra_id`, `LinearMap.IsTransposedHomPoissonBialgebra.isInfinitesimalHomBialgebra_id`: Hom-Lie, infinitesimal, and transposed Hom-Poisson bialgebra predicates with zero lemmas.
- `LinearMap.bialgWitness0Mul`, `LinearMap.bialgWitness0Br`, `LinearMap.bialgWitness0Delta`, `LinearMap.bialgWitness0DeltaLie`, `LinearMap.isTransposedHomPoissonBialgebra_bialgWitness0`, `LinearMap.bialgWitness0_nontrivial`, `LinearMap.bialgWitnessTwistedMul`, `LinearMap.bialgWitnessTwistedBr`, `LinearMap.bialgWitnessTwistedDelta`, `LinearMap.bialgWitnessTwistedDeltaLie`, `LinearMap.bialgWitnessTwistedAlpha`, `LinearMap.bialgWitnessTwistedAlpha_comp_self`, `LinearMap.bijective_bialgWitnessTwistedAlpha`, `LinearMap.bialgWitnessTwistedAlpha_ne_id`, `LinearMap.isTransposedHomPoissonBialgebra_bialgWitnessTwisted`, `LinearMap.bialgWitnessTwisted_nontrivial`, `LinearMap.bialgWitness3Mul`, `LinearMap.bialgWitness3Br`, `LinearMap.bialgWitness3Delta`, `LinearMap.bialgWitness3DeltaLie`, `LinearMap.isTransposedHomPoissonBialgebra_bialgWitness3`: nontrivial `3`-dimensional and `4`-dimensional twisted bialgebra witnesses over commutative rings `R` and `ZMod 3`.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Sheng & Bai 2013](https://doi.org/10.1016/j.jalgebra.2013.08.046), *A new approach to hom-Lie bialgebras*; [Bai, Bai, Guo & Wu 2023](https://doi.org/10.1016/j.jalgebra.2023.06.006), *Transposed Poisson algebras, Novikov-Poisson algebras and 3-Lie algebras*; [Bai, Guo & Sheng 2019](https://doi.org/10.4310/atmp.2019.v23.n1.a2), *Bialgebras, the classical Yang–Baxter equation and Manin triples for 3-Lie algebras*


### Hom-Associative and Hom-Lie Algebras

`PaperLib.Algebra.HomAlgebra.BilinearHomAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomAlgebra/BilinearHomAlgebra.lean) · 119 public theorems · 27 definitions · 992 lines

Coordinate-free theory of Hom-associative and Hom-Lie algebras over an arbitrary commutative ring `R`, without characteristic or finite-dimensionality restrictions, following Hartwig--Larsson--Silvestrov, Makhlouf--Silvestrov, Yau, and Benayadi--Makhlouf.

**Main declarations**

- `HomAlgebra.IsMultiplicative`, `HomAlgebra.IsCommBilin`, `HomAlgebra.IsSkewBilin`, `HomAlgebra.IsBilinDerivation`, `Derivation.isBilinDerivation_mul`: multiplicative endomorphisms, commutative and skew-symmetric bilinear operations, and derivations of bilinear products.
- `HomAlgebra.IsHomAssoc`, `HomAlgebra.IsMultiplicativeHomAssoc`, `HomAlgebra.IsCommHomAssoc`, `HomAlgebra.isHomAssoc_id_iff`, `HomAlgebra.isHomAssoc_mul_id`, `HomAlgebra.isCommHomAssoc_mul_id`: Hom-associative algebras and untwisted ring bridges.
- `HomAlgebra.HomJacobi`, `HomAlgebra.IsHomLie`, `HomAlgebra.lieBilin`, `HomAlgebra.isHomLie_lieBilin_id`, `HomAlgebra.lieRingOfIsHomLieId`, `HomAlgebra.lieAlgebraOfIsHomLieId`, `HomAlgebra.lieRingOfIsHomLieIdOfInvertibleTwo`, `HomAlgebra.lieAlgebraOfIsHomLieIdOfInvertibleTwo`: Hom-Lie algebras and equivalence with untwisted `LieRing`/`LieAlgebra` structures.
- `HomAlgebra.commBilin`, `HomAlgebra.IsHomAssoc.isHomLie_commBilin`, `HomAlgebra.twistBilin`, `HomAlgebra.IsMultiplicative.isHomAssoc_twistBilin`, `HomAlgebra.IsMultiplicative.isHomAssoc_twistBilin_of_assoc`, `HomAlgebra.IsMultiplicative.isHomLie_twistBilin`, `HomAlgebra.IsMultiplicative.isHomLie_twistBilin_of_isHomLie_id`, `HomAlgebra.IsBilinDerivation.twistBilin_of_commute`: commutator Hom-Lie functor and Yau endomorphism twisting.
- `HomAlgebra.homLieCenter`, `HomAlgebra.homLieLowerCentralSeries`, `HomAlgebra.IsStepNilpotentHomLie`, `HomAlgebra.isStepNilpotentHomLie_two_of_derived_le_center`: Hom-Lie center, lower central series, and two-step nilpotency criterion.
- `HomAlgebra.IsBilinInvariant`, `HomAlgebra.IsSkewBilin.isBilinInvariant_iff`, `HomAlgebra.IsTwistedSelfAdjoint`, `HomAlgebra.twistBilinForm`, `HomAlgebra.twistBilinForm_isSymm`, `HomAlgebra.twistBilinForm_isTwistedSelfAdjoint`, `HomAlgebra.twistBilinForm_nondegenerate`, `HomAlgebra.IsQuadraticLie`, `HomAlgebra.IsQuadraticHomLie`, `HomAlgebra.IsQuadraticLie.isQuadraticHomLie_twist`: quadratic Lie and quadratic Hom-Lie algebras and twisted bilinear forms.
- `HomAlgebra.sepMul`, `HomAlgebra.sepTwist`, `HomAlgebra.isHomAssoc_sepMul_sepTwist`, `HomAlgebra.not_isHomAssoc_sepMul_id`, `HomAlgebra.isHomLie_commBilin_sepMul_sepTwist`, `HomAlgebra.not_homJacobi_commBilin_sepMul_id`, `HomAlgebra.exists_isHomAssoc_not_assoc_not_homJacobi_id`: explicit characteristic-free separation witness on `Fin 3 → R`.

**Sources**: [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Makhlouf & Silvestrov 2008](https://doi.org/10.4303/jglta/s070206), *Hom-algebra structures*; [Hartwig, Larsson & Silvestrov 2005](https://doi.org/10.1016/j.jalgebra.2005.07.036), *Deformations of Lie algebras using σ-derivations*; [Benayadi & Makhlouf 2013](https://doi.org/10.1016/j.geomphys.2013.10.010), *Hom–Lie algebras with symmetric invariant nondegenerate bilinear forms*


### Structure Maps, Module Hom-Associators, and Hom-Associative Bimodules

`PaperLib.Algebra.HomAlgebra.Bimodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomAlgebra/Bimodule.lean) · 56 public theorems · 29 definitions · 703 lines

Foundational representation theory of multiplicative Hom-algebras over a commutative ring `R`: left and right structure maps (presented via `R`-bilinear maps commuting with the twisting endomorphisms, together with their induced tensor-product `R`-linear maps `toTensor`), the three-component module Hom-associator $\mathrm{as}_{A,V}$, naturality of $\mathrm{as}_{A,V}$ under iterates of the twisting maps, split null extensions, left/right modules and bimodules over Hom-associative algebras, and bridges from ordinary alternative and commutative Jordan rings to untwisted and Yau-twisted Hom-algebras.

**Main declarations**

- `HomAlgebra.LeftAction`, `HomAlgebra.RightAction`: left and right structure maps $\rho_l : A \otimes_R V \to V$ and $\rho_r : V \otimes_R A \to V$ as `R`-bilinear maps satisfying $\alpha_V(a \cdot v) = \alpha_A(a) \cdot \alpha_V(v)$ and $\alpha_V(v \cdot a) = \alpha_V(v) \cdot \alpha_A(a)$, together with their induced tensor-product `R`-linear maps `toTensor` and commutation lemmas `twist_comp_toTensor`.
- `HomAlgebra.BimoduleAction`: paired left and right structure maps on a Hom-module `(V, α_V)`.
- `HomAlgebra.BimoduleAction.modAssocL`, `HomAlgebra.BimoduleAction.modAssocM`, `HomAlgebra.BimoduleAction.modAssocR`: the three components of the module Hom-associator $\mathrm{as}_{A,V}$ on $A \times A \times V$, $A \times V \times A$, and $V \times A \times A$, with their naturality under $\alpha_V^n$.
- `HomAlgebra.BimoduleAction.splitNullExt`: the split null extension Hom-algebra on `A × V`.
- `HomAlgebra.IsHomAssocLeftModule`, `HomAlgebra.IsHomAssocRightModule`, `HomAlgebra.IsHomAssocBimodule`: left/right modules and bimodules over a Hom-associative algebra, with the regular bimodule and Hom-associativity of the split null extension.
- `HomAlgebra.isHomAlternative_ofNonUnitalAlg`, `HomAlgebra.isHomAlternative_ofNonUnitalAlgTwist`, `HomAlgebra.isHomJordan_ofNonUnitalAlg`, `HomAlgebra.isHomJordan_ofNonUnitalAlgTwist`: bridges from `IsAlternative` and `IsCommJordan` to untwisted and Yau-twisted Hom-algebras.

**Sources**: [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Makhlouf & Silvestrov 2008](https://doi.org/10.4303/jglta/s070206), *Hom-algebra structures*; [Ammar, Ejbehi & Makhlouf 2011](https://doi.org/10.5802/jolt.650), *Cohomology and Deformations of Hom-algebras*


### Hom-Coalgebras and Dual Algebra--Coalgebra Correspondence

`PaperLib.Algebra.HomAlgebra.Coalgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomAlgebra/Coalgebra.lean) · 38 public theorems · 9 definitions · 465 lines

Coordinate-free Hom-coalgebra predicates (`IsHomCoassociative`, `IsHomCocommutative`, `IsHomCoLie`, `IsHomCoalgebraTransposedLeibniz`, `IsTransposedHomPoissonCoalgebra`), triple-tensor permutation equivalences (`cyclicTensorPerm`, `swapLeft12`), the dual multiplication `dualComulMul Δ` on `Module.Dual R A`, and the finite-dimensional algebra--coalgebra duality equivalences over arbitrary commutative rings `R` (`[Module.Free R A] [Module.Finite R A]`).

**Main declarations**

- `LinearMap.cyclicTensorPerm`, `LinearMap.swapLeft12`: triple-tensor permutation equivalences on `A ⊗[R] (A ⊗[R] A)`.
- `LinearMap.IsHomCoassociative`, `LinearMap.IsHomCocommutative`, `LinearMap.IsHomCoLie`, `LinearMap.IsHomCoalgebraTransposedLeibniz`, `LinearMap.IsTransposedHomPoissonCoalgebra`: Hom-coalgebra predicates with `_def`, `@[simp, grind =] _iff`, projections, and zero lemmas.
- `LinearMap.dualComulMul`, `LinearMap.isCommHomAssociative_dualComulMul_iff`, `LinearMap.isHomLieBracket_dualComulMul_iff`, `LinearMap.isAltMul_dualComulMul_iff`, `LinearMap.isTransposedHomLeibniz_dualComulMul_iff`, `LinearMap.isTransposedHomPoisson_dualComulMul_iff`: algebra/coalgebra duality on `Module.Dual R A`.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Makhlouf & Silvestrov 2010](https://doi.org/10.1142/s0219498810004117), *Hom-Algebras and Hom-Coalgebras*; [Bai, Bai, Guo & Wu 2023](https://doi.org/10.1016/j.jalgebra.2023.06.006), *Transposed Poisson algebras, Novikov-Poisson algebras and 3-Lie algebras*


### Finite-Dimensional Bialgebra Duality: Coadjoint Matched Pairs and Standard Manin Triples

`PaperLib.Algebra.HomAlgebra.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomAlgebra/Duality.lean) · 18 public theorems · 2 definitions · 1,344 lines

Finite-dimensional duality (`[Module.Free R A] [Module.Finite R A]`) between transposed Hom-Poisson bialgebras, coadjoint matched pairs, and standard Manin triples on `A × Module.Dual R A`, together with the forced `3`-torsion identities and `3`-dimensional and `4`-dimensional involutive-twist standard Manin triple witnesses over arbitrary commutative rings `R` and `ZMod 3`.

**Main declarations**

- `LinearMap.coadjDualMulAction`, `LinearMap.coadjDualLieAction`, `LinearMap.isTransposedHomPoissonRep_coadj_iff`, `LinearMap.isTransposedHomPoissonRep_coadj_id_iff`, `LinearMap.isTransposedHomPoissonRep_coadjDual_iff`, `LinearMap.isTransposedHomPoissonRep_coadjDual_id_iff`: coadjoint actions and `3`-torsion representation equivalences.
- `LinearMap.isTransposedHomPoissonBialgebra_iff_isTransposedHomPoissonMatchedPair_coadj`, `LinearMap.isStdHomManinTriple_coadjBicrossed_iff`, `LinearMap.IsStdHomManinTriple.eq_coadjBicrossed`, `LinearMap.IsStdHomManinTriple.three_nsmul_mul_br_eq_zero`, `LinearMap.IsStdHomManinTriple.three_nsmul_mul_br_eq_zero_id`: finite-dimensional duality between bialgebras, coadjoint matched pairs, and standard Manin triples.
- `LinearMap.isStdHomManinTriple_bialgWitness0`, `LinearMap.isTransposedHomPoissonMatchedPair_bialgWitnessTwisted`, `LinearMap.isStdHomManinTriple_bialgWitnessTwisted`, `LinearMap.isStdHomManinTriple_bialgWitness3`, `LinearMap.bialgWitness3_mul_br_ne_zero`: coadjoint matched-pair and standard Manin triple instantiations over commutative rings `R` and `ZMod 3`.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Sheng & Bai 2013](https://doi.org/10.1016/j.jalgebra.2013.08.046), *A new approach to hom-Lie bialgebras*; [Makhlouf & Silvestrov 2010](https://doi.org/10.1142/s0219498810004117), *Hom-Algebras and Hom-Coalgebras*; [Bai, Bai, Guo & Wu 2023](https://doi.org/10.1016/j.jalgebra.2023.06.006), *Transposed Poisson algebras, Novikov-Poisson algebras and 3-Lie algebras*


### Equivalences of Multiplicative Hom-Algebras

`PaperLib.Algebra.HomAlgebra.Equiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomAlgebra/Equiv.lean) · 15 public theorems · 6 definitions · 194 lines

This module defines bundled isomorphisms `HomAlgebra.Equiv` between multiplicative `HomAlgebra` structures over a commutative ring `R`, together with `EquivLike`, `LinearEquivClass`, `refl`, `symm`, `trans`, `ofBijective`, and transfer of `HomAlgebra.IsHomAssociative`, under standard Lean axioms.

**Main declarations**

- `HomAlgebra.Equiv`: bundled isomorphism between `HomAlgebra R A` and `HomAlgebra R B`.
- `HomAlgebra.Equiv.toHomAlgebraHom`, `HomAlgebra.Equiv.refl`, `HomAlgebra.Equiv.symm`, `HomAlgebra.Equiv.trans`, `HomAlgebra.Equiv.ofBijective`.
- `HomAlgebra.Equiv.isHomAssociative_iff`: transfer of Hom-associativity across a Hom-algebra equivalence.

**Sources**: [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Makhlouf & Silvestrov 2008](https://doi.org/10.4303/jglta/s070206), *Hom-algebra structures*; [Makhlouf & Silvestrov 2010](https://doi.org/10.1515/forum.2010.040), *Notes on 1-parameter formal deformations of Hom-associative and Hom-Lie algebras*


### Subalgebras, Ideals, Center, and Derived/Central Series of $n$-Hom-Lie Algebras

`PaperLib.Algebra.HomAlgebra.HomLieSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomAlgebra/HomLieSeries.lean) · 55 public theorems · 15 definitions · 750 lines

Subobjects and solvability/nilpotency theory for skew-symmetric $n$-ary Hom-algebras and $n$-Hom-Lie algebras over a commutative ring `R`, including weak and Hom-subalgebras, weak and Hom-ideals, simplicity, the center $Z(\mathcal{A})$, the $k$-derived series $D_k^p(I)$, the $k$-central descending series $C_k^p(I)$, $k$-solvability and $k$-nilpotency with their classes, image preservation under surjective weak morphisms, weak-ideal and Hom-ideal properties of consecutive terms, and nontriviality of the center of nontrivial nilpotent algebras.

**Main declarations**

- `HomAlgebra.SkewNAryHomAlgebra.IsWeakSubalgebra`, `HomAlgebra.SkewNAryHomAlgebra.IsHomSubalgebra`, `HomAlgebra.SkewNAryHomAlgebra.IsWeakIdealIn`, `HomAlgebra.SkewNAryHomAlgebra.IsHomIdealIn`, `HomAlgebra.SkewNAryHomAlgebra.IsWeakIdeal`, `HomAlgebra.SkewNAryHomAlgebra.IsHomIdeal`, `HomAlgebra.SkewNAryHomAlgebra.IsSimple`: subalgebras, ideals, relative ideals, and simplicity.
- `HomAlgebra.SkewNAryHomAlgebra.bracketSubmodule`, `HomAlgebra.SkewNAryHomAlgebra.derivedSeries`, `HomAlgebra.SkewNAryHomAlgebra.centralSeries`, `HomAlgebra.SkewNAryHomAlgebra.center`: subspace bracket span, $k$-derived series, $k$-central descending series, and center.
- `HomAlgebra.SkewNAryHomAlgebra.IsSolvable`, `HomAlgebra.SkewNAryHomAlgebra.IsSolvableOfClass`, `HomAlgebra.SkewNAryHomAlgebra.IsNilpotent`, `HomAlgebra.SkewNAryHomAlgebra.IsNilpotentOfClass`: $k$-solvability and $k$-nilpotency predicates and exact classes.
- `HomAlgebra.SkewNAryHomAlgebra.WeakHom.map_derivedSeries`, `HomAlgebra.SkewNAryHomAlgebra.WeakHom.map_centralSeries`, `HomAlgebra.SkewNAryHomAlgebra.derivedSeries_succ_isWeakIdealIn`, `HomAlgebra.SkewNAryHomAlgebra.centralSeries_succ_isWeakIdealIn`, `HomAlgebra.SkewNAryHomAlgebra.derivedSeries_succ_isHomIdealIn`, `HomAlgebra.SkewNAryHomAlgebra.centralSeries_succ_isHomIdealIn`, `HomAlgebra.SkewNAryHomAlgebra.isNilpotentOfClass_succ_iff_centralSeries_le_center`, `HomAlgebra.SkewNAryHomAlgebra.center_ne_bot_of_isNilpotent`: core structural theorems and isomorphism invariance.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Filippov 1985](https://doi.org/10.1007/bf00969110), *n-Lie algebras*; [Arnlind, Makhlouf & Silvestrov 2011](https://doi.org/10.1063/1.3653197), *Construction of n-Lie algebras and n-ary Hom-Nambu-Lie algebras*; [Kitouni, Makhlouf & Silvestrov 2016](https://doi.org/10.1515/gmj-2015-0063), *On (n+1)-Hom-Lie algebras induced by n-Hom-Lie algebras*


### Hom-Novikov Algebras, Twisting, Untwisting, and Operator Constructions

`PaperLib.Algebra.HomAlgebra.HomNovikov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomAlgebra/HomNovikov.lean) · 73 public theorems · 10 definitions · 794 lines

Coordinate-free `R`-bilinear theory of Hom-Novikov algebras over an arbitrary commutative ring `R`, without characteristic or finite-dimensionality assumptions, following Yau (2009/2011) and Yuan--You (2012).

**Main declarations**

- `HomAlgebra.IsHomNovikov`, `HomAlgebra.isHomNovikov_id_iff`, `HomAlgebra.IsCommHomAssoc.isHomNovikov`, `HomAlgebra.IsMultiplicativeHomNovikov`, `HomAlgebra.isMultiplicativeHomNovikov_id_iff`, `HomAlgebra.IsInvolutiveHomNovikov`, `HomAlgebra.IsInvolutiveHomNovikov.toLinearEquiv`.
- `HomAlgebra.IsHomNovikov.commBilin_mul_twist_cyclic`, `HomAlgebra.IsHomNovikov.twist_mul_commBilin_cyclic`, `HomAlgebra.IsHomNovikov.homJacobi_commBilin`, `HomAlgebra.IsHomNovikov.isHomLie_commBilin`, `HomAlgebra.IsMultiplicativeHomNovikov.commBilin`.
- `HomAlgebra.IsMultiplicative.isHomNovikov_twistBilin`, `HomAlgebra.IsMultiplicative.isMultiplicativeHomNovikov_twistBilin`, `HomAlgebra.IsMultiplicative.isMultiplicativeHomNovikov_twistBilin_of_leftNovikov`, `HomAlgebra.IsMultiplicativeHomNovikov.twistBilin_pow`, `HomAlgebra.IsMultiplicativeHomNovikov.isLeftNovikovBilin_twistBilin_symm`, `HomAlgebra.IsMultiplicativeHomNovikov.isHomLie_twistBilin_commBilin_symm`, `HomAlgebra.lieRingOfRegularHomNovikov`, `HomAlgebra.lieAlgebraOfRegularHomNovikov`, `HomAlgebra.IsInvolutiveHomNovikov.isLeftNovikovBilin_twistBilin`, `HomAlgebra.IsInvolutiveHomNovikov.isHomLie_twistBilin_commBilin`, `HomAlgebra.lieRingOfInvolutiveHomNovikov`, `HomAlgebra.lieAlgebraOfInvolutiveHomNovikov`.
- `HomAlgebra.isHomNovikov_rightOpMul_of_derivation`, `HomAlgebra.isMultiplicativeHomNovikov_rightOpMul_of_derivation`, `HomAlgebra.isHomAssoc_rightOpMul_of_averaging`, `HomAlgebra.isHomNovikov_rightOpMul_of_averaging`, `HomAlgebra.isMultiplicativeHomNovikov_rightOpMul_of_averaging`, `HomAlgebra.not_isMultiplicative_rightOpMul_mul_id_two_smul_id`.
- `HomAlgebra.dualPolyProj`, `HomAlgebra.dualPolyShift`, `HomAlgebra.not_isBilinDerivation_mul_dualPolyProj`, `HomAlgebra.isLeftNovikovBilin_rightOpMul_mul_dualPolyProj`, `HomAlgebra.rightOpMul_mul_dualPolyProj_monomial_add`, `HomAlgebra.isMultiplicativeHomNovikov_rightOpMul_twistBilin_dualPolyShift`, `HomAlgebra.rightOpMul_twistBilin_dualPolyShift_monomial_add`.

**Sources**: [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Myung 1986](https://doi.org/10.1007/978-1-4899-6661-2), *Malcev-Admissible Algebras*; [Makhlouf & Silvestrov 2008](https://doi.org/10.4303/jglta/s070206), *Hom-algebra structures*; [Guo, Zhang & Wang 2018](https://doi.org/10.1016/j.geomphys.2018.06.011), *The construction and deformation of BiHom-Novikov algebras*; [Liu, Makhlouf, Menini & Panaite 2020](https://doi.org/10.1016/j.jalgebra.2020.06.012), *BiHom-Novikov algebras and infinitesimal BiHom-bialgebras*


### Hom-Novikov--Poisson Algebras, Tensor Products, and Shifted Group Algebras

`PaperLib.Algebra.HomAlgebra.HomNovikovPoisson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomAlgebra/HomNovikovPoisson.lean) · 70 public theorems · 12 definitions · 973 lines

Coordinate-free `R`-bilinear theory of Hom-Novikov--Poisson algebras over an arbitrary commutative ring `R`, without characteristic or finite-dimensionality restrictions, following Yau (2009/2011), Yuan--You (2012), and Xu (1996/1997): Hom-Novikov--Poisson predicates and swapped interchange identities (`HomAlgebra.IsHomNovikovPoisson`, `HomAlgebra.IsMultiplicativeHomNovikovPoisson`); Yau twisting and regular/involutive untwisting (`HomAlgebra.IsHomNovikovPoisson.twistBilin`, `HomAlgebra.IsMultiplicativeHomNovikovPoisson.isNovikovPoissonBilin_twistBilin_symm`); tensor products and twist-tensor commutation (`HomAlgebra.IsHomNovikovPoisson.tensor`, `HomAlgebra.tensorCdot_twistBilin`, `HomAlgebra.tensorStar_twistBilin`); affine derivation constructions and polynomial sharpness (`HomAlgebra.isHomNovikovPoisson_rightOpMul_of_derivation`, `HomAlgebra.not_isMultiplicative_rightOpMul_derivative_two_smul_id`); and characteristic-free unital double twists instantiated on shifted group algebras `Δ →₀ R` (`HomAlgebra.commute_xuDerivation_of_isNovikovPoissonEnd`, `HomAlgebra.shiftedGroupHomStar`).

**Main declarations**

- `HomAlgebra.IsHomNovikovPoisson`, `HomAlgebra.isHomNovikovPoisson_id_iff`, `HomAlgebra.IsHomNovikovPoisson.star_cdot_comm_left`, `HomAlgebra.IsHomNovikovPoisson.cdot_star_right`, `HomAlgebra.IsMultiplicativeHomNovikovPoisson`, `HomAlgebra.isMultiplicativeHomNovikovPoisson_id_iff`.
- `HomAlgebra.IsHomNovikovPoisson.twistBilin`, `HomAlgebra.IsMultiplicativeHomNovikovPoisson.twistBilin_of_commute`, `HomAlgebra.isMultiplicativeHomNovikovPoisson_twistBilin_of_novikovPoisson`, `HomAlgebra.IsMultiplicativeHomNovikovPoisson.isNovikovPoissonBilin_twistBilin_symm`, `HomAlgebra.IsMultiplicativeHomNovikovPoisson.isNovikovPoissonBilin_twistBilin_of_comp_self`.
- `HomAlgebra.IsCommHomAssoc.tensor`, `HomAlgebra.IsHomNovikovPoisson.tensor`, `HomAlgebra.IsMultiplicativeHomNovikovPoisson.tensor`, `HomAlgebra.tensorCdot_twistBilin`, `HomAlgebra.tensorStar_twistBilin`, `HomAlgebra.isMultiplicativeHomNovikovPoisson_tensor_twistBilin`.
- `HomAlgebra.cdot_rightOpMul_add_smul_sub_eq`, `HomAlgebra.isHomNovikovPoisson_rightOpMul_add_smul_of_derivation`, `HomAlgebra.isMultiplicativeHomNovikovPoisson_rightOpMul_add_smul_of_derivation`, `HomAlgebra.isHomNovikovPoisson_rightOpMul_of_derivation`, `HomAlgebra.isMultiplicativeHomNovikovPoisson_rightOpMul_of_derivation`, `HomAlgebra.isHomNovikovPoisson_polynomial_two_smul_id`, `HomAlgebra.not_isMultiplicative_mul_polynomial_two_smul_id`, `HomAlgebra.not_isMultiplicative_rightOpMul_derivative_two_smul_id`.
- `HomAlgebra.IsBilinDerivation.apply_eq_zero_of_idempotent`, `HomAlgebra.commute_xuDerivation_of_isNovikovPoissonEnd`, `HomAlgebra.isBilinDerivation_twistBilin_xuDerivation`, `HomAlgebra.isMultiplicativeHomNovikovPoisson_twistBilin_xuDerivation`, `HomAlgebra.shiftedGroupCdot`, `HomAlgebra.shiftedGroupDeriv`, `HomAlgebra.shiftedGroupStar`, `HomAlgebra.shiftedGroupTwist`, `HomAlgebra.shiftedGroupHomCdot`, `HomAlgebra.shiftedGroupHomStar`, `HomAlgebra.isNovikovPoissonBilin_shiftedGroup`, `HomAlgebra.xuDerivation_shiftedGroup`, `HomAlgebra.shiftedGroupTwistEquiv`, `HomAlgebra.isMultiplicativeHomNovikovPoisson_shiftedGroup`, `HomAlgebra.shiftedGroupHomStar_single_one`.

**Sources**: [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Myung 1986](https://doi.org/10.1007/978-1-4899-6661-2), *Malcev-Admissible Algebras*; [Bai, Bai, Guo & Wu 2023](https://doi.org/10.1016/j.jalgebra.2023.06.006), *Transposed Poisson algebras, Novikov-Poisson algebras and 3-Lie algebras*; [Guo, Zhang & Wang 2018](https://doi.org/10.1016/j.geomphys.2018.06.011), *The construction and deformation of BiHom-Novikov algebras*; [Makhlouf & Silvestrov 2008](https://doi.org/10.4303/jglta/s070206), *Hom-algebra structures*


### Hom-Lie Algebras, Hom-Malcev Algebras, and Non-Morphic Twisting

`PaperLib.Algebra.HomAlgebra.Malcev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomAlgebra/Malcev.lean) · 113 public theorems · 22 definitions · 1,136 lines

Foundational theory of Hom-bracket algebras, Hom-Lie algebras, Hom-Malcev algebras, morphisms, invariant subalgebra restrictions, Yau twisting, and non-morphic twisting via cyclic morphism defects over arbitrary commutative rings `R`:

1. **Hom-bracket algebras (`HomBracketAlgebra`)**: an `R`-module equipped with a twisting endomorphism `twist : M →ₗ[R] M` (via `HomModule R M`) and an alternating `R`-bilinear bracket `bracket : M →ₗ[R] M →ₗ[R] M` (`bracket x x = 0`).
2. **Hom-Jacobiator, Hom-Lie, Hom-Malcev, and multiplicativity**: `homJacobiator`, `IsHomLie`, `IsHomMalcev`, `IsMultiplicative`, and `IsHomLie.toIsHomMalcev`.
3. **Canonical embeddings**: `ofLieAlgebra`, `ofMalcevAlgebra`, and `ofCommutator`, identifying the Hom-Jacobiator of `ofMalcevAlgebra R M` with `-malcevJacobian`.
4. **Twisting and the non-morphic cyclic-defect theorem**: `twistBy`, `morphDefect`, Yau's twisting theorems (`IsHomLie.twistBy_of_map_bracket`, `IsHomMalcev.twistBy_of_map_bracket`), and the cyclic-defect formula `((ofMalcevAlgebra R M).twistBy α).homJacobiator x y z = -α (α (malcevJacobian x y z))`, yielding `isHomLie_ofLieAlgebra_twistBy_of_cyclic` and the exact Hom-Malcev criterion `isHomMalcev_ofMalcevAlgebra_twistBy_iff_of_cyclic`.
5. **Morphisms and invariant subalgebras**: `HomBracketHom` and `HomBracketAlgebra.restrict` with `subtypeHom` and preservation of `IsHomLie`, `IsHomMalcev`, and `IsMultiplicative`.
6. **Domain-authentic witnesses**:
- Positive Lie commutator witness `matrixTraceTwist` (`A ↦ A + tr(A) • 1`) on `Matrix (Fin 3) (Fin 3) ℚ`, where `morphDefect ≡ 0` and `(ofCommutator ...).twistBy α` is Hom-Lie despite `α (1 * 1) ≠ α 1 * α 1`.
- Sharpness counterexample `SagleMalcev4 ℚ` with `α = diag(-1, 2, 1, 1)`, where cyclic `morphDefect` holds identically yet `¬ IsHomMalcev`.

**Main declarations**

- `HomBracketAlgebra`, `HomBracketAlgebra.ofSkew`, `HomBracketAlgebra.ofSkewOfIsAddTorsionFree`, `HomBracketAlgebra.zero`
- `HomBracketAlgebra.homJacobiator`, `HomBracketAlgebra.IsHomLie`, `HomBracketAlgebra.IsHomMalcev`, `HomBracketAlgebra.IsMultiplicative`, `HomBracketAlgebra.IsHomLie.toIsHomMalcev`
- `HomBracketAlgebra.ofLieAlgebra`, `HomBracketAlgebra.ofMalcevAlgebra`, `HomBracketAlgebra.ofCommutator`, `HomBracketAlgebra.ofMalcevAlgebra_homJacobiator`
- `HomBracketAlgebra.twistBy`, `HomBracketAlgebra.morphDefect`, `HomBracketAlgebra.IsHomLie.twistBy_of_map_bracket`, `HomBracketAlgebra.IsHomMalcev.twistBy_of_map_bracket`, `HomBracketAlgebra.ofMalcevAlgebra_twistBy_homJacobiator_of_cyclic`, `HomBracketAlgebra.isHomLie_ofLieAlgebra_twistBy_of_cyclic`, `HomBracketAlgebra.isHomMalcev_ofMalcevAlgebra_twistBy_iff_of_cyclic`
- `HomBracketHom`, `HomBracketAlgebra.restrict`, `HomBracketAlgebra.subtypeHom`
- `HomBracketAlgebra.matrixTraceTwist`, `HomBracketAlgebra.matrixTraceTwist_morphDefect`, `HomBracketAlgebra.isHomLie_ofCommutator_twistBy_matrixTraceTwist`, `HomBracketAlgebra.matrixTraceTwist_one_mul_one_ne`
- `HomBracketAlgebra.SagleMalcev4`, `HomBracketAlgebra.sagleMalcev4Twist`, `HomBracketAlgebra.sagleMalcev4Twist_cyclic_morphDefect`, `HomBracketAlgebra.not_isHomMalcev_ofMalcevAlgebra_twistBy_sagleMalcev4Twist`

**Sources**: [Myung 1986](https://doi.org/10.1007/978-1-4899-6661-2), *Malcev-Admissible Algebras*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Sagle 1961](https://doi.org/10.1090/s0002-9947-1961-0143791-x), *Malcev algebras*; [Makhlouf & Silvestrov 2008](https://doi.org/10.4303/jglta/s070206), *Hom-algebra structures*; [Hartwig, Larsson & Silvestrov 2005](https://doi.org/10.1016/j.jalgebra.2005.07.036), *Deformations of Lie algebras using σ-derivations*


### Matched Pairs and Bicrossed Products of Hom-Algebras

`PaperLib.Algebra.HomAlgebra.MatchedPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomAlgebra/MatchedPair.lean) · 46 public theorems · 12 definitions · 1,342 lines

Coordinate-free matched-pair theory and bicrossed products on `A × B` over any commutative ring `R` for commutative Hom-associative algebras, Hom-Lie algebras, transposed Hom-Poisson algebras, Hom-pre-Lie algebras, and Hom-pre-Lie Poisson algebras, together with sub-adjacent matched-pair reductions and nontrivial / hypothesis-sharpness witnesses.

**Main declarations**

- `LinearMap.homBicrossedCommMul`, `LinearMap.homBicrossedLieBr`, `LinearMap.homBicrossedPreLie`, `LinearMap.commBracket_homBicrossedPreLie`: bicrossed product operations on `A × B` (paired with `LinearMap.homSemidirectAlpha`).
- `LinearMap.IsHomAssocMatchedPair`, `LinearMap.isCommHomAssociative_homBicrossedCommMul_iff`, `LinearMap.IsHomAssocMatchedPair.isCommHomAssociative_bicrossed`: matched pairs of commutative Hom-associative algebras.
- `LinearMap.IsHomLieMatchedPair`, `LinearMap.isHomLieBracket_homBicrossedLieBr_iff`, `LinearMap.IsHomLieMatchedPair.isHomLieBracket_bicrossed`: matched pairs of Hom-Lie algebras.
- `LinearMap.IsTransposedHomPoissonMatchedPair`, `LinearMap.isTransposedHomPoisson_homBicrossed_iff`, `LinearMap.IsTransposedHomPoissonMatchedPair.isTransposedHomPoisson_bicrossed`: matched pairs of transposed Hom-Poisson algebras.
- `LinearMap.IsHomPreLieMatchedPair`, `LinearMap.isHomPreLie_homBicrossedPreLie_iff`, `LinearMap.IsHomPreLieMatchedPair.isHomPreLie_bicrossed`, `LinearMap.IsHomPreLieMatchedPair.isHomLieMatchedPair_sub`: matched pairs of Hom-pre-Lie algebras and sub-adjacent Hom-Lie matched-pair reduction.
- `LinearMap.IsHomPreLiePoissonMatchedPair`, `LinearMap.isHomPreLiePoisson_homBicrossed_iff`, `LinearMap.IsHomPreLiePoissonMatchedPair.isHomPreLiePoisson_bicrossed`, `LinearMap.IsHomPreLiePoissonMatchedPair.isTransposedHomPoissonMatchedPair_sub`: matched pairs of Hom-pre-Lie Poisson algebras and sub-adjacent transposed Hom-Poisson matched-pair reduction.
- `LinearMap.matchedWitnessSA`, `LinearMap.matchedWitnessSB`, `LinearMap.matchedWitnessLA`, `LinearMap.matchedWitnessLB`, `LinearMap.isHomPreLiePoissonMatchedPair_witness`, `LinearMap.isTransposedHomPoissonMatchedPair_witness`, `LinearMap.matchedWitness_nontrivial`, `LinearMap.thpMatchedNeg_not_isTransposedHomPoissonRep`: nontrivial matched-pair witness and sharpness counterexample for `IsTransposedHomPoissonRep`.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Sheng & Bai 2013](https://doi.org/10.1016/j.jalgebra.2013.08.046), *A new approach to hom-Lie bialgebras*; [Bai, Bellier, Guo & Ni 2012](https://doi.org/10.1093/imrn/rnr266), *Splitting of Operations, Manin Products, and Rota–Baxter Operators*; [Bai, Bai, Guo & Wu 2023](https://doi.org/10.1016/j.jalgebra.2023.06.006), *Transposed Poisson algebras, Novikov-Poisson algebras and 3-Lie algebras*


### Hom-Lie Algebras and $n$-Hom-Lie Algebras

`PaperLib.Algebra.HomAlgebra.NHomLie` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomAlgebra/NHomLie.lean) · 99 public theorems · 47 definitions · 1,184 lines

Foundational theory of (not necessarily multiplicative) binary Hom-Lie algebras, $n$-ary Hom-algebras, skew-symmetric (alternating) $n$-ary Hom-algebras, and $n$-Hom-Lie algebras over a commutative ring `R`, including weak and strong morphisms, equivalences, multiplicativity and regularity, Yau twisting, and canonical bridges to binary Hom-Lie algebras and Filippov $3$-Lie algebras.

**Main declarations**

- `HomAlgebra.NonMultHomLieAlgebra`, `HomAlgebra.NonMultHomLieWeakHom`, `HomAlgebra.NonMultHomLieHom`, `HomAlgebra.NonMultHomLieEquiv`: (not necessarily multiplicative) binary Hom-Lie algebras, equivalence between cyclic and derivation forms of the Hom-Jacobi identity, morphisms, and multiplicativity/regularity.
- `HomAlgebra.NAryHomAlgebra`, `HomAlgebra.SkewNAryHomAlgebra`, `HomAlgebra.NHomLieAlgebra`: $n$-ary Hom-algebras, alternating $n$-ary Hom-algebras on `AlternatingMap`, and $n$-Hom-Lie algebras satisfying the Hom-Nambu-Filippov identity, together with bridges `ofNonMultHomLie` (arity $2$) and `ofLie3` (arity $3$, from `PaperLib.IsLie3Algebra`).
- `HomAlgebra.SkewNAryHomAlgebra.WeakHom`, `HomAlgebra.SkewNAryHomAlgebra.Hom`, `HomAlgebra.SkewNAryHomAlgebra.Equiv`, `HomAlgebra.SkewNAryHomAlgebra.IsMultiplicative`, `HomAlgebra.SkewNAryHomAlgebra.IsRegular`, `HomAlgebra.NHomLieAlgebra.yauTwist`: morphisms, equivalences, multiplicativity preservation under surjective morphisms, and Yau twisting.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Filippov 1985](https://doi.org/10.1007/bf00969110), *n-Lie algebras*; [Arnlind, Makhlouf & Silvestrov 2011](https://doi.org/10.1063/1.3653197), *Construction of n-Lie algebras and n-ary Hom-Nambu-Lie algebras*; [Kitouni, Makhlouf & Silvestrov 2016](https://doi.org/10.1515/gmj-2015-0063), *On (n+1)-Hom-Lie algebras induced by n-Hom-Lie algebras*


### Non-Multiplicative Hom-Algebras

`PaperLib.Algebra.HomAlgebra.NonMultiplicative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomAlgebra/NonMultiplicative.lean) · 81 public theorems · 31 definitions · 950 lines

This module develops reusable infrastructure for general (not necessarily multiplicative) *Hom-algebras* `(A, μ, τ)` over a commutative ring `R` in the sense of Makhlouf and Silvestrov, where `A` is a non-unital, non-associative `R`-algebra equipped with an arbitrary `R`-linear twisting map `τ : A →ₗ[R] A` that is not assumed to preserve multiplication.

**Main declarations**

- `NonMultHomAlgebra`, `NonMultHomAlgebra.of`, `NonMultHomAlgebra.ofBilinear`, `NonMultHomAlgebra.ofBilinear_mul`, `NonMultHomAlgebra.ofBilinear_twist`: bundled non-multiplicative Hom-algebras over a commutative ring `R` and constructors from existing algebras or bilinear maps.
- `NonMultHomAlgebra.IsMultiplicative`, `NonMultHomAlgebra.IsHomAssociative`, `NonMultHomAlgebra.IsAssociative` (with `_def` and `@[simp, grind =]` `_iff` APIs), `NonMultHomAlgebra.IsAssociative.isHomAssociative_id`, `NonMultHomAlgebra.IsHomAssociative.isAssociative_of_twist_eq_id`, `NonMultHomAlgebra.isHomAssociative_iff_isAssociative_of_twist_eq_id`, `NonMultHomAlgebra.isMultiplicative_of_twist_eq_id`: global Hom-algebra laws and identity-twist relations.
- `NonMultHomAlgebra.isMultiplicative_iff_basis`, `NonMultHomAlgebra.isHomAssociative_iff_basis`, `NonMultHomAlgebra.isAssociative_iff_basis`: basis characterizations reducing global laws on any `b : Module.Basis ι R H` to the basis vectors `b i`.
- `NonMultHomAlgebra.yauTwist`, `NonMultHomAlgebra.yauTwist_isMultiplicative`, `NonMultHomAlgebra.yauTwist_isHomAssociative`: Yau's twisting construction turning an associative `R`-algebra with an algebra endomorphism into a multiplicative Hom-associative algebra.
- `NonMultHomAlgHom`, `NonMultHomAlgEquiv`, `NonMultHomAlgebra.IsMultiplicative.toNonMultHomAlgHom`: bundled Hom-algebra homomorphisms and equivalences, together with full `FunLike` / `EquivLike` / `NonUnitalAlgEquiv` APIs and invariance of `IsMultiplicative`, `IsHomAssociative`, and `IsAssociative` under `NonMultHomAlgEquiv`.
- `NonMultHomAlgebra.nonAssocHomAssocWitness`, `NonMultHomAlgebra.assocNonHomAssocWitness`, `NonMultHomAlgebra.nonMultHomAssocWitness`, `NonMultHomAlgebra.global_predicates_independent`: concrete 2-dimensional rational witnesses showing pairwise independence of `IsMultiplicative`, `IsHomAssociative`, and `IsAssociative`.

**Sources**: [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Makhlouf & Silvestrov 2008](https://doi.org/10.4303/jglta/s070206), *Hom-algebra structures*; [Makhlouf & Silvestrov 2010](https://doi.org/10.1515/forum.2010.040), *Notes on 1-parameter formal deformations of Hom-associative and Hom-Lie algebras*


### O-Operators and Rota--Baxter Operators on Hom-Algebras

`PaperLib.Algebra.HomAlgebra.OOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomAlgebra/OOperator.lean) · 92 public theorems · 15 definitions · 990 lines

Flags: 1 formalization caveat

Coordinate-free theory of $\mathcal{O}$-operators and weight-zero Rota--Baxter operators on commutative Hom-associative, Hom-Lie, and transposed Hom-Poisson algebras over arbitrary commutative base rings `R` (without assuming `2` is invertible or finite dimensionality).

**Main declarations**

- `LinearMap.IsHomAssocOOperator`, `LinearMap.IsHomLieOOperator`, `LinearMap.IsTransposedHomPoissonOOperator`, `LinearMap.IsHomLieRotaBaxter`, `LinearMap.IsTransposedHomPoissonRotaBaxter`: $\mathcal{O}$-operator and Rota--Baxter predicates with `_def`, `@[simp, grind =] _iff`, component projections, and zero lemmas.
- `LinearMap.homAssocOOperatorMul`, `LinearMap.homLieOOperatorMul`: induced commutative Hom-associative and Hom-pre-Lie operations on `V`.
- `LinearMap.IsHomAssocOOperator.isCommHomAssociative`, `LinearMap.IsHomAssocOOperator.isHomAlgHom`, `LinearMap.IsHomLieOOperator.isHomPreLie`, `LinearMap.IsHomLieOOperator.isHomAlgHom_commBracket`, `LinearMap.IsTransposedHomPoissonOOperator.isTransposedHomPoisson`, `LinearMap.IsTransposedHomPoissonOOperator.isHomPairHom`, `LinearMap.IsHomPairHom.isHomSubalgebra_range`, `LinearMap.IsTransposedHomPoissonOOperator.isHomSubalgebra_range`: induced structures and morphism theorems.
- `LinearMap.IsHomLieOOperator.ker_invariant`, `LinearMap.IsTransposedHomPoissonOOperator.isHomIdeal_ker`, `LinearMap.rangeMul`, `LinearMap.rangeBr`, `LinearMap.rangeAlpha`, `LinearMap.IsHomPairHom.subtype_range`, `LinearMap.IsTransposedHomPoisson.isHomSubalgebra`, `LinearMap.IsTransposedHomPoissonOOperator.isTransposedHomPoisson_range`, `LinearMap.rangeOOpPreLie`, `LinearMap.rangeOOpPreLie_rangeRestrict`, `LinearMap.eq_rangeOOpPreLie_of_rangeRestrict`, `LinearMap.existsUnique_rangeOOpPreLie`, `LinearMap.IsHomLieOOperator.isHomPreLie_rangeOOpPreLie`, `LinearMap.IsHomLieOOperator.commBracket_rangeOOpPreLie`, `LinearMap.IsTransposedHomPoissonOOperator.isHomPairHom_rangeRestrict`: kernel invariance and well-defined induced structures on `LinearMap.range T`.
- `LinearMap.IsHomLieBracket.isHomLieRep_regular`, `LinearMap.IsHomLieRotaBaxter.isHomPreLie`, `LinearMap.IsHomLieRotaBaxter.isHomAlgHom_commBracket`, `LinearMap.IsTransposedHomPoissonRotaBaxter.isTransposedHomPoisson`, `LinearMap.IsTransposedHomPoissonRotaBaxter.isHomPairHom`, `LinearMap.IsTransposedHomPoissonRotaBaxter.isHomSubalgebra_range`, `LinearMap.IsTransposedHomPoissonRotaBaxter.isTransposedHomPoisson_range`: Rota--Baxter specializations for multiplicative algebras.
- `LinearMap.truncPolyMul`, `LinearMap.truncPolyBr`, `LinearMap.truncPolyAlpha`, `LinearMap.truncPolyRB`, `LinearMap.isTransposedHomPoisson_truncPoly`, `LinearMap.isTransposedHomPoissonRotaBaxter_truncPoly`, `LinearMap.isTransposedHomPoisson_truncPoly_induced`, `LinearMap.not_isHomPreLiePoisson_truncPoly_induced`, `LinearMap.truncPoly_nontrivial`, `LinearMap.not_isHomAssocOOperator_id`: nontrivial positive and negative witnesses.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Bai, Bellier, Guo & Ni 2012](https://doi.org/10.1093/imrn/rnr266), *Splitting of Operations, Manin Products, and Rota–Baxter Operators*; [Sheng & Bai 2013](https://doi.org/10.1016/j.jalgebra.2013.08.046), *A new approach to hom-Lie bialgebras*; [Bai, Bai, Guo & Wu 2023](https://doi.org/10.1016/j.jalgebra.2023.06.006), *Transposed Poisson algebras, Novikov-Poisson algebras and 3-Lie algebras*


### Quadratic Hom-Novikov Algebras, Higher Yau Twists, and Nilpotency

`PaperLib.Algebra.HomAlgebra.QuadraticHomNovikov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomAlgebra/QuadraticHomNovikov.lean) · 79 public theorems · 14 definitions · 924 lines

Coordinate-free `R`-bilinear theory of quadratic Hom-Novikov algebras over an arbitrary commutative ring `R`, without characteristic or finite-dimensionality assumptions, following Bordemann (1997), Zhu--Chen (2007), Benayadi--Makhlouf (2014), and Yuan--You (2012):

1. **Quadratic Hom-Novikov predicates and untwisted bridges**: twisted bilinear invariance `B (μ x y) (α z) = B (α x) (μ y z)` and equivalence at `LinearMap.id` with `HomAlgebra.IsBilinInvariant` and `NovikovPoisson.IsQuadraticNovikovBilin`.
2. **Sub-adjacent quadratic Hom-Lie algebras and quadratic Novikov Lie twists**: sub-adjacent quadratic Lie structure of quadratic Novikov algebras, `B`-self-adjoint automorphism twists, and sub-adjacent quadratic Hom-Lie structure `(commBilin μ, α, B_α)` of quadratic Hom-Novikov algebras with bijective `B`-self-adjoint twisting map.
3. **Regular/involutive untwisting, Yau twisting, and higher Yau twists**: untwisting via `α⁻¹` or an involution `α`, Yau twisting from quadratic Novikov algebras, and two-parameter higher twists `(twistBilin μ (α ^ n), α ^ (n + 1), twistBilinForm B (α ^ (2 * k)))` specialized to `k = n`, `n = 1`, and odd `n`.
4. **Central derived submodule and two-step Hom-Lie nilpotence**: inclusion `[A, A] ≤ novikovCenter μ ≤ homLieCenter (commBilin μ)` and `2`-step Hom-Lie nilpotence for every regular quadratic Hom-Novikov algebra (without assuming `B`-self-adjointness of `α`).
5. **Exponent-sharpness counterexample and noncommutative regular witness**: failure of `IsHomBilinInvariant` for `B_{α^{n+1}}` at every even `n` on `R × R`, and noncommutative witnesses `Q6 R` and `Q6 R × Q6 R` with nontrivial derived submodules over every nontrivial `R`.

**Main declarations**

- `HomAlgebra.IsHomBilinInvariant`, `HomAlgebra.isHomBilinInvariant_id_iff`, `HomAlgebra.IsHomBilinInvariant.commBilin`, `HomAlgebra.IsQuadraticHomNovikov`, `HomAlgebra.isQuadraticHomNovikov_id_iff`, `HomAlgebra.IsMultiplicativeQuadraticHomNovikov`, `HomAlgebra.isMultiplicativeQuadraticHomNovikov_id_iff`.
- `HomAlgebra.isQuadraticLie_commBilin_of_isQuadraticNovikovBilin`, `HomAlgebra.isQuadraticHomLie_twistBilin_commBilin_of_isQuadraticNovikovBilin`, `HomAlgebra.IsQuadraticHomNovikov.isQuadraticHomLie_commBilin`, `HomAlgebra.IsMultiplicativeQuadraticHomNovikov.isQuadraticHomLie_commBilin`.
- `HomAlgebra.IsMultiplicativeQuadraticHomNovikov.isQuadraticNovikovBilin_twistBilin_symm`, `HomAlgebra.IsInvolutiveHomNovikov.isQuadraticNovikovBilin_twistBilin`, `HomAlgebra.IsMultiplicative.isMultiplicativeQuadraticHomNovikov_twistBilin_of_quadraticNovikov`, `HomAlgebra.isMultiplicativeQuadraticHomNovikov_twistBilin_of_isQuadraticNovikovBilin`, `HomAlgebra.IsTwistedSelfAdjoint.twistBilinForm_pow`, `HomAlgebra.IsTwistedSelfAdjoint.twistBilinForm_pow_two_mul`, `HomAlgebra.IsMultiplicativeQuadraticHomNovikov.twistBilin_pow_two_mul`, `HomAlgebra.IsMultiplicativeQuadraticHomNovikov.twistBilin_pow`, `HomAlgebra.IsMultiplicativeQuadraticHomNovikov.twistBilin_self_sq`, `HomAlgebra.IsMultiplicativeQuadraticHomNovikov.twistBilin_pow_of_odd`.
- `HomAlgebra.novikovCenter_twistBilin_equiv`, `HomAlgebra.novikovCenter_le_homLieCenter_commBilin`, `HomAlgebra.commBilin_mem_novikovCenter`, `HomAlgebra.derived_commBilin_le_novikovCenter`, `HomAlgebra.isStepNilpotentHomLie_two_commBilin`, `HomAlgebra.isStepNilpotentHomLie_two_commBilin_of_isQuadraticNovikovBilin`, `HomAlgebra.isStepNilpotentHomLie_two_twistBilin_commBilin_of_isQuadraticNovikovBilin`.
- `HomAlgebra.swapEquiv`, `HomAlgebra.swapProdMul`, `HomAlgebra.dotFormProd`, `HomAlgebra.isMultiplicativeQuadraticHomNovikov_swapProdMul`, `HomAlgebra.isInvolutiveHomNovikov_swapProdMul`, `HomAlgebra.isTwistedSelfAdjoint_dotFormProd_swapEquiv`, `HomAlgebra.not_isHomBilinInvariant_twistBilin_swapProdMul_of_even`, `HomAlgebra.Q6`, `HomAlgebra.q6Mul`, `HomAlgebra.q6Form`, `HomAlgebra.isQuadraticNovikovBilin_q6`, `HomAlgebra.commBilin_q6Mul_ne_zero`, `HomAlgebra.derived_commBilin_q6Mul_eq_novikovCenter`, `HomAlgebra.q6SwapEquiv`, `HomAlgebra.q6ProdMul`, `HomAlgebra.q6TwistMul`, `HomAlgebra.q6SumForm`, `HomAlgebra.isMultiplicativeQuadraticHomNovikov_q6TwistMul`, `HomAlgebra.isInvolutiveHomNovikov_q6TwistMul`, `HomAlgebra.isTwistedSelfAdjoint_q6SumForm_q6SwapEquiv`, `HomAlgebra.q6SwapEquiv_toLinearMap_ne_id`, `HomAlgebra.derived_commBilin_q6TwistMul_ne_bot`.

**Sources**: [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Myung 1986](https://doi.org/10.1007/978-1-4899-6661-2), *Malcev-Admissible Algebras*; [Benayadi & Makhlouf 2013](https://doi.org/10.1016/j.geomphys.2013.10.010), *Hom–Lie algebras with symmetric invariant nondegenerate bilinear forms*; [Guo, Zhang & Wang 2018](https://doi.org/10.1016/j.geomphys.2018.06.011), *The construction and deformation of BiHom-Novikov algebras*; [Makhlouf & Silvestrov 2008](https://doi.org/10.4303/jglta/s070206), *Hom-algebra structures*


### Hom-Algebra Representations, Bimodules, Semidirect Products, and Duals

`PaperLib.Algebra.HomAlgebra.Representation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomAlgebra/Representation.lean) · 112 public theorems · 19 definitions · 1,359 lines

Coordinate-free representation and bimodule theory for commutative Hom-associative algebras, Hom-Lie algebras, transposed Hom-Poisson algebras, Hom-pre-Lie algebras, and Hom-pre-Lie Poisson algebras over arbitrary commutative base rings `R` (without assuming `2` is invertible or finite dimensionality unless stated).

**Main declarations**

- `LinearMap.IsHomAssocBimodule`, `LinearMap.IsHomLieRep`, `LinearMap.IsTransposedHomPoissonRep`, `LinearMap.IsHomPreLieBimodule`, `LinearMap.IsHomPreLiePoissonBimodule`: bimodule and representation predicates with `_def`, `@[simp, grind =] _iff`, component projections, and zero lemmas.
- `LinearMap.homSemidirectCommMul`, `LinearMap.homSemidirectLieBr`, `LinearMap.homSemidirectPreLie`, `LinearMap.homSemidirectAlpha`: semidirect product operations on `A × V`.
- `LinearMap.isCommHomAssociative_homSemidirectCommMul_iff`, `LinearMap.IsHomAssocBimodule.isCommHomAssociative_semidirect`, `LinearMap.isHomLieBracket_homSemidirectLieBr_iff`, `LinearMap.IsHomLieRep.isHomLieBracket_semidirect`, `LinearMap.isTransposedHomPoisson_homSemidirect_iff`, `LinearMap.IsTransposedHomPoissonRep.isTransposedHomPoisson_semidirect`, `LinearMap.isHomPreLie_homSemidirectPreLie_iff`, `LinearMap.IsHomPreLieBimodule.isHomPreLie_semidirect`, `LinearMap.isHomPreLiePoisson_homSemidirect_iff`, `LinearMap.IsHomPreLiePoissonBimodule.isHomPreLiePoisson_semidirect`, `LinearMap.isMultiplicativeHomAlg_homSemidirectCommMul_iff`, `LinearMap.isMultiplicativeHomAlg_homSemidirectPreLie_iff`: semidirect product characterizations.
- `LinearMap.IsHomPreLieBimodule.isHomLieRep_sub`, `LinearMap.IsHomPreLiePoissonBimodule.isTransposedHomPoissonRep_sub`: sub-adjacent representation functors.
- `LinearMap.leftAction`, `LinearMap.rightAction`, `LinearMap.IsTransposedHomPoisson.isTransposedHomPoissonRep_regular`, `LinearMap.IsHomPreLiePoisson.isHomPreLiePoissonBimodule_regular`, `LinearMap.IsHomPairHom.isTransposedHomPoissonRep_pullback`, `LinearMap.IsHomPairHom.isHomPreLiePoissonBimodule_pullback`: regular and pullback bimodules.
- `LinearMap.twistAction`, `LinearMap.IsHomPreLiePoissonBimodule.twist`, `LinearMap.IsHomPreLiePoissonBimodule.twist_pow`: twisting Hom-pre-Lie Poisson bimodules.
- `LinearMap.dualNegTrans`, `LinearMap.IsTransposedHomPoissonRep.dual`, `LinearMap.isTransposedHomPoissonRep_dual_iff_of_injective_eval`, `LinearMap.isTransposedHomPoissonRep_dual_iff_of_isReflexive`, `LinearMap.isTransposedHomPoissonRep_dual_iff_of_projective`, `LinearMap.isTransposedHomPoissonRep_dual_iff`: sharp dual representations on `Module.Dual R V`.
- `LinearMap.repWitnessMul`, `LinearMap.repWitnessAst`, `LinearMap.repWitnessAlpha`, `LinearMap.repWitnessS`, `LinearMap.repWitnessL`, `LinearMap.repWitnessBeta`, plus negative witnesses for non-multiplicative regular actions and un-compatible dual actions.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Ammar, Ejbehi & Makhlouf 2011](https://doi.org/10.5802/jolt.650), *Cohomology and Deformations of Hom-algebras*; [Sheng & Bai 2013](https://doi.org/10.1016/j.jalgebra.2013.08.046), *A new approach to hom-Lie bialgebras*; [Bai, Bai, Guo & Wu 2023](https://doi.org/10.1016/j.jalgebra.2023.06.006), *Transposed Poisson algebras, Novikov-Poisson algebras and 3-Lie algebras*


### Hom-Algebras, Transposed Hom-Poisson Algebras, and Hom-Pre-Lie Poisson Algebras

`PaperLib.Algebra.HomAlgebra.TransposedPoisson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HomAlgebra/TransposedPoisson.lean) · 156 public theorems · 36 definitions · 1,427 lines

Coordinate-free foundations of Hom-associative, Hom-Lie, Hom-Poisson, transposed Hom-Poisson, and Hom-pre-Lie Poisson algebras over arbitrary commutative base rings `R` (using `[Invertible (2 : R)]` only where cancellation or division by `2` is needed), reusing `LinearMap.cyclicSum`, `LinearMap.commBracket`, `LinearMap.IsLieBracket`, `LinearMap.IsAssociative`, `LinearMap.IsLeftSymmetric`, `LinearMap.IsTransposedLeibniz`, `LinearMap.IsTransposedPoissonBracket`, and `LinearMap.IsMulDerivation` from `PaperLib.Algebra.NonAssoc.LeftSymmetric` and `PaperLib.Algebra.TransposedPoisson.Basic`.

**Main declarations**

- `LinearMap.IsHomIntertwiner`, `LinearMap.IsSymmMul`, `LinearMap.IsSkewMul`, `LinearMap.IsAltMul`, `LinearMap.isAltMul_iff_isSkewMul`, `LinearMap.IsMultiplicativeHomAlg`, `LinearMap.homAssociator`, `LinearMap.IsHomAssociative`, `LinearMap.isHomAssociative_iff_homAssociator_eq_zero`, `LinearMap.IsCommHomAssociative`, `LinearMap.IsHomDerivation`, `LinearMap.IsHomJacobi`, `LinearMap.IsHomLieBracket`, `LinearMap.IsAltHomLieBracket`, `LinearMap.IsHomLeibniz`, `LinearMap.isHomLeibniz_iff_left`, `LinearMap.IsHomPoisson`, `LinearMap.IsTransposedHomLeibniz`, `LinearMap.IsTransposedHomPoisson`, `LinearMap.IsHomPreLie`, `LinearMap.IsHomPreLiePoisson`.
- `Submodule.IsHomSubalgebra`, `Submodule.IsHomIdeal`, `Submodule.IsTwoSidedHomIdeal`, `LinearMap.IsHomAlgHom`, `LinearMap.IsHomPairHom`, `LinearMap.IsHomPairHom.isTwoSidedHomIdeal_ker`, `LinearMap.IsHomPairHom.isHomIdeal_ker`.
- `LinearMap.commDerivBracket`, `LinearMap.IsCommHomAssociative.isHomLieBracket_commDerivBracket`, `LinearMap.IsCommHomAssociative.isHomPoisson_commDerivBracket`, `LinearMap.homWronskianBracket`, `LinearMap.IsCommHomAssociative.isTransposedHomPoisson_homWronskianBracket`.
- `LinearMap.IsHomPreLie.isHomLieBracket_commBracket`, `LinearMap.IsHomPreLiePoisson.isTransposedHomPoisson_commBracket`, `LinearMap.IsTransposedHomPoisson.two_nsmul_cyclic_mul_apply`, `LinearMap.IsTransposedHomPoisson.cyclic_mul_apply`, `LinearMap.isHomPoisson_and_isTransposedHomPoisson_iff`.
- `LinearMap.homTensorMul`, `LinearMap.homTensorBracket`, `LinearMap.homTensorAlpha`, `LinearMap.IsCommHomAssociative.homTensorMul`, `LinearMap.IsTransposedHomPoisson.homTensor`, `LinearMap.IsHomPreLiePoisson.homTensor`.
- `LinearMap.yauTwist`, `LinearMap.IsHomAlgHom.yauTwist`, `LinearMap.IsHomPairHom.yauTwist`, `LinearMap.IsTransposedHomPoisson.yauTwist_of_id`, `LinearMap.IsHomPreLiePoisson.yauTwist_of_id`, `LinearMap.IsHomPreLiePoisson.twist_morphism`, `LinearMap.IsHomPreLiePoisson.derivedType1`, `LinearMap.IsHomPreLiePoisson.derivedType2`, `LinearMap.IsRigid`, `LinearMap.not_isRigid_of_yauTwist`, `LinearMap.isTransposedHomPoisson_id_iff`, `LinearMap.IsTransposedPoissonBracket.isTransposedHomPoisson_mulLeft`.
- `LinearMap.commNonAssocHomMul`, `LinearMap.commNonAssocHomAlpha`, `LinearMap.dualNumMul`, `LinearMap.dualNumDeriv`, `LinearMap.dualNumBracket`, `LinearMap.nonMultPreLieMul`, `LinearMap.nonMultPreLieAst`, `LinearMap.nonMultPreLieAlpha`.

**Sources**: [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Bai, Bai, Guo & Wu 2023](https://doi.org/10.1016/j.jalgebra.2023.06.006), *Transposed Poisson algebras, Novikov-Poisson algebras and 3-Lie algebras*; [Yuan & Hua 2021](https://doi.org/10.1080/03081087.2021.2003287), *1/2-(Bi)derivations and Transposed Poisson Algebra Structures on Lie Algebras*; [Makhlouf & Silvestrov 2008](https://doi.org/10.4303/jglta/s070206), *Hom-algebra structures*


