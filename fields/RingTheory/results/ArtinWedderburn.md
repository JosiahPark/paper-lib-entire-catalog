# Artin Wedderburn

Area `PaperLib.RingTheory.ArtinWedderburn` of DeepMind's PaperLib: 4 modules, 105 public theorems, 27 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DensitySemisimple/JacobsonWedderburn` | 26 | Schur's Lemma, Jacobson Density, and the Artin--Wedderburn Theorem |
| `PreradicalTorsionLocSilo/PreradicalSerreSemisimple` | 17 | Abelian Preradicals, Serre Quotient Localization, and Semisimple Wedderburn Splitting |
| `PrimeGoldieUniformRank/PrimeGoldieQuotient` | 40 | Goldie Uniform Dimension, Right Singular Ideal, and Prime Right Goldie Quotient Rings |
| `SemiprimeGoldieTheorem/SemiprimeGoldieQuotient` | 22 | Right Goldie Theory, Classical Right Quotients, and Minimal Prime Decomposition |

### Schur's Lemma, Jacobson Density, and the Artin--Wedderburn Theorem

`PaperLib.RingTheory.ArtinWedderburn.DensitySemisimple.JacobsonWedderburn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/ArtinWedderburn/DensitySemisimple/JacobsonWedderburn.lean) · 26 public theorems · 8 definitions · 549 lines

This module provides a unified, universe-polymorphic interface to the classical structure theory of simple modules, simple Artinian rings, and semisimple rings, built entirely on standard Lean axioms and canonical Mathlib and TauCeti carriers.

**Main results**

- ### Schur's Lemma
- `RingTheory.ArtinCleanPI.schur_endomorphism_bijective_of_ne_zero`: every nonzero module homomorphism between simple modules is bijective.
- `RingTheory.ArtinCleanPI.schur_endomorphism_isUnit_of_ne_zero`: every nonzero endomorphism of a simple module is a unit.
- `RingTheory.ArtinCleanPI.schur_endomorphism_isDivisionRing`: the endomorphism ring of a simple module admits a division ring structure.
- `RingTheory.ArtinCleanPI.schurEndomorphismAlgEquivSelfOfIsAlgClosed`: over an algebraically closed field, the endomorphism algebra of a finite-dimensional simple module is isomorphic to the base field.
- ### Jacobson Density and the Double Centralizer Theorem
- `RingTheory.ArtinCleanPI.jacobsonDensity_finset_exists`: any endomorphism commuting with `Module.End R M` agrees with multiplication by a single ring element on any finite subset of a semisimple module `M`.
- `RingTheory.ArtinCleanPI.jacobsonDensity_finiteTuple_exists`: for a simple module `M`, any finite tuple linearly independent over `Module.End R M` can be mapped to an arbitrary target tuple by a single element of `R`.
- `RingTheory.ArtinCleanPI.jacobsonDensity_doubleCentralizer_bijective`, `RingTheory.ArtinCleanPI.jacobsonDensity_doubleCentralizer_bijective_of_isSimpleRing`, and `RingTheory.ArtinCleanPI.jacobsonDensityRingEquivDoubleCentralizer`: a faithful semisimple module (in particular any nontrivial semisimple module over a simple ring) finite over its endomorphism ring identifies `R` with its double centralizer.
- `RingTheory.ArtinCleanPI.jacobsonDensity_matrixEquiv_of_finrank`: if a faithful simple `R`-module `M` has finite `Module.End R M`-rank `n`, then `R` is isomorphic to `Matrix (Fin n) (Fin n) (Module.End R M)ᵐᵒᵖ`.
- ### Artin--Wedderburn Theorem for Simple Artinian and Semisimple Rings
- `RingTheory.ArtinCleanPI.artinWedderburn_simpleArtinian_matrixEquiv`, `RingTheory.ArtinCleanPI.artinWedderburn_simpleArtinian_exists_divisionRing`, `RingTheory.ArtinCleanPI.matrix_divisionRing_isSimple_isArtinian`, `RingTheory.ArtinCleanPI.artinWedderburn_simpleArtinian_iff`, `RingTheory.ArtinCleanPI.artinWedderburn_simpleArtinian_unique`, `RingTheory.ArtinCleanPI.artinWedderburn_simpleArtinian_algEquiv`, and `RingTheory.ArtinCleanPI.artinWedderburn_simpleArtinian_algEquiv_of_isAlgClosed`: complete existence, characterization, uniqueness, algebra, and split algebra forms for simple Artinian rings.
- `RingTheory.ArtinCleanPI.artinWedderburn_semisimple_piMatrixEquiv`, `RingTheory.ArtinCleanPI.artinWedderburn_semisimple_iff_piMatrix`, `RingTheory.ArtinCleanPI.artinWedderburnSemisimplePresentation`, `RingTheory.ArtinCleanPI.artinWedderburnSemisimpleAlgebraPresentation`, `RingTheory.ArtinCleanPI.artinWedderburn_blockCount_unique`, `RingTheory.ArtinCleanPI.artinWedderburn_blocks_unique`, and `RingTheory.ArtinCleanPI.artinWedderburn_algEquiv_piMatrix`: complete existence, characterization, presentation, block-uniqueness, and algebra forms for semisimple rings.
- `RingTheory.ArtinCleanPI.artinWedderburn_witness_fin_two_rat` and `RingTheory.ArtinCleanPI.artinWedderburn_witness_prod_fin_two_rat`: concrete non-vacuity witnesses on `Matrix (Fin 2) (Fin 2) ℚ` and `Matrix (Fin 2) (Fin 2) ℚ × ℚ`.

**Sources**: [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Abelian Preradicals, Serre Quotient Localization, and Semisimple Wedderburn Splitting

`PaperLib.RingTheory.ArtinWedderburn.PreradicalTorsionLocSilo.PreradicalSerreSemisimple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/ArtinWedderburn/PreradicalTorsionLocSilo/PreradicalSerreSemisimple.lean) · 17 public theorems · 4 definitions · 882 lines

This module unifies subfunctors of the identity (`CategoryTheory.CopointedEndofunctor.IsSubfunctorOfId`), Stenström preradicals (`CategoryTheory.Abelian.Preradical` and `ModuleCat.ModulePreradical`), Serre quotient localization (`CategoryTheory.ObjectProperty.isoModSerre` and `MorphismProperty.HasTwoOutOfSix`), and semisimple Artin--Wedderburn module categories (`TauCeti.WedderburnPresentation`) under standard Lean axioms.

**Main definitions**

- `PaperLib.RingTheory.ArtinWedderburn.preradicalZeroCoker`: object class `{X : C | Limits.IsZero (P.cokernelQuotient.toFunctor.obj X)}` of objects on which the cokernel quotient of `P` vanishes (`IsIso (P.counit.app X)`).
- `PaperLib.RingTheory.ArtinWedderburn.wedderburnBlockPreradical` and `PaperLib.RingTheory.ArtinWedderburn.wedderburnBlockPreradicalOrderIso`: explicit module preradical attached to a subset of blocks of `TauCeti.WedderburnPresentation R` and full order isomorphism `Set (Fin P.blockCount) ≃o ModuleCat.ModulePreradical.{u, u} R`.

**Main results**

- `PaperLib.RingTheory.ArtinWedderburn.preradicalZeroCoker_isSerreClass`, `PaperLib.RingTheory.ArtinWedderburn.preradicalZeroCoker_hasTwoOutOfSix`, `PaperLib.RingTheory.ArtinWedderburn.preradicalZeroCoker_isHomotopical`, and `PaperLib.RingTheory.ArtinWedderburn.preradicalZeroCoker_isLocalizationSaturated`: when `P` is a left-exact (`PreservesFiniteLimits`) radical (`P.IsRadical`), `preradicalZeroCoker P` is a Serre class and `(preradicalZeroCoker P).isoModSerre` satisfies `HasTwoOutOfSix`, `IsHomotopical`, and `IsLocalizationSaturated`.
- `PaperLib.RingTheory.ArtinWedderburn.copointed_shortComplexObj_splitting` and `PaperLib.RingTheory.ArtinWedderburn.semisimple_idempotentPreradical_split`: canonical splitting of `P.shortComplexObj X` from `IsSplitMono (P.counit.app X)`, `SplitMonoCategory` / `SplitEpiCategory` on `ModuleCat.{v} R` over any semisimple ring `R`, simple Artinian preradical dichotomy `σ = ⊥ ∨ σ = ⊤`, and full classification of `ModuleCat.ModulePreradical.{u, u} R` over semisimple rings.

**Sources**: [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Gabriel 1962](https://doi.org/10.24033/bsmf.1583), *Des catégories abéliennes*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*


### Goldie Uniform Dimension, Right Singular Ideal, and Prime Right Goldie Quotient Rings

`PaperLib.RingTheory.ArtinWedderburn.PrimeGoldieUniformRank.PrimeGoldieQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/ArtinWedderburn/PrimeGoldieUniformRank/PrimeGoldieQuotient.lean) · 40 public theorems · 7 definitions · 1,315 lines

This module develops the right-sided Goldie theory and uniqueness of uniform rank over associative unital rings:

1. **Uniform right ideals, right uniform dimension, and Steinitz/Kurosh--Ore replacement**:
- `IsUniformRightIdeal`, `rightUniformDim`, opposite-ring duality with `Ring.leftUniformDim`, existence of finite independent essential families of uniform submodules (`exists_iSupIndep_isUniform_isEssential`), Steinitz/Kurosh--Ore replacement (`steinitz_replacement_isUniform_isEssential`), and well-definedness of Goldie uniform dimension via essential direct sums of uniform submodules (`goldieUniformDim_directSumEssential_wellDefined`, `rightUniformDim_directSumEssential_wellDefined`).
2. **The right singular ideal and Goldie's Regular Element Theorem**:
- `rightSingularIdeal` as a `TwoSidedIdeal R`, equality with `Module.singularSubmodule Rᵐᵒᵖ R`, characterization of `Ring.IsRightNonsingular R`, vanishing of `rightSingularIdeal R` and the essential-regular correspondence `TauCeti.IsEssential I ↔ ∃ c ∈ I, c ∈ R⁰` over semiprime right Goldie rings (`rightSingularIdeal_zero_essentialRegular_goldie`), and the prime right Goldie corollary for nonzero two-sided ideals.
3. **Semiprime and prime right Goldie quotient rings**:
- Canonical classical right quotient ring `rightGoldieQuotient R := (GoldieQuotient Rᵐᵒᵖ)ᵐᵒᵖ`, embedding `rightNumeratorHom`, right Ore localization theorem, characterization of semiprime right Goldie rings as right orders in semisimple Artinian rings (`semiprimeRightGoldie_oreSet_artinianQuotient`, `isSemiprimeRing_and_isRightGoldieRing_iff_exists_isRightOreLocalization`), Goldie's Second Theorem on the right with Wedderburn--Artin matrix form (`primeRightGoldie_simpleArtinian_matrixQuotient`, `isPrimeRing_and_isRightGoldieRing_iff_exists_isRightOreLocalization`), and separating witnesses on `Matrix (Fin 2) (Fin 2) ℤ`, `ZMod 4`, and `ℕ → ZMod 2`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsUniformRightIdeal`, `isUniformRightIdeal_def`, `isUniformRightIdeal_iff`, `isUniformRightIdeal_iff_inf_ne_bot`, `isUniformRightIdeal_iff_uniformDim_eq_one`, `rightUniformDim`, `rightUniformDim_def`, `rightUniformDim_eq_leftUniformDim_op`, `rightUniformDim_iff_leftUniformDim_op`, `rightUniformDim_eq_zero_iff`, `rightUniformDim_eq_one_iff_isUniform`, `rightUniformDim_eq_one_iff_isUniformRightIdeal_top`, `exists_iSupIndep_isUniform_isEssential`, `exists_iSupIndep_isUniformRightIdeal_isEssential`, `goldieUniformDim_directSumEssential_wellDefined`, `rightUniformDim_directSumEssential_wellDefined`, `steinitz_replacement_isUniform_iSupIndep`, `steinitz_replacement_isUniform_isEssential`, `rightSingularIdeal`, `rightSingularIdeal_def`, `mem_rightSingularIdeal_iff`, `coe_rightSingularIdeal_eq_singularSubmodule`, `rightSingularIdeal_eq_bot_iff_isRightNonsingular`, `rightSingularIdeal_zero_essentialRegular_goldie`, `rightSubmoduleOfTwoSided`, `rightSubmoduleOfTwoSided_def`, `mem_rightSubmoduleOfTwoSided_iff`, `isPrimeRing_isEssential_and_exists_nonZeroDivisor_of_ne_bot`, `rightGoldieQuotient`, `rightNumeratorHom`, `rightNumeratorHom_def`, `rightNumeratorHom_apply`, `isRightOreLocalization_rightNumeratorHom`, `rightNumeratorHom_injective`, `rightGoldieQuotient_eq_mul_inv`, `isSimpleRing_mulOpposite_iff`, `semiprimeRightGoldie_artinianQuotient`, `semiprimeRightGoldie_oreSet_artinianQuotient`, `isSemiprimeRing_and_isRightGoldieRing_of_isRightOreLocalization`, `isSemiprimeRing_and_isRightGoldieRing_iff_exists_isRightOreLocalization` …

**Sources**: [Goldie 1958](https://doi.org/10.1112/plms/s3-8.4.589), *The Structure of Prime Rings Under Ascending Chain Conditions*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*


### Right Goldie Theory, Classical Right Quotients, and Minimal Prime Decomposition

`PaperLib.RingTheory.ArtinWedderburn.SemiprimeGoldieTheorem.SemiprimeGoldieQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/ArtinWedderburn/SemiprimeGoldieTheorem/SemiprimeGoldieQuotient.lean) · 22 public theorems · 8 definitions · 1,306 lines

Right-handed Goldie structure theory and minimal prime decomposition over canonical `IsRightGoldieRing` and `OreLocalization.IsRightOreLocalization` carriers under standard Lean axioms: right nonsingularity (`Ring.isRightNonsingular_iff_forall_essential_rightAnnihilator`, `IsSemiprimeRing.isRightNonsingular`), Goldie's regular element theorem for essential right and left ideals, denominator set and opposite-ring duality for classical right quotient rings, Goldie's First and Second Theorems (including the Wedderburn–Artin matrix equivalence), finite minimal prime decomposition for semiprime left and right Goldie rings, right Noetherian specializations, and concrete non-vacuity witnesses (`M₂(ℤ)`, `ℤ × ℤ`).

**Public declarations** (extracted from source; the module docstring lists none)

`Ring.isRightNonsingular_iff_forall_essential_rightAnnihilator`, `IsSemiprimeRing.isRightNonsingular`, `IsSemiprimeRing.isEssential_rightIdeal_iff_exists_mem_nonZeroDivisors`, `IsSemiprimeRing.mem_nonZeroDivisors_iff_isEssential_rightSpan`, `IsSemiprimeRing.mem_nonZeroDivisors_iff_isEssential_leftSpan`, `IsSemiprimeRing.isRightDenominatorSet_nonZeroDivisors`, `IsSemiprimeRing.hasRightClassicalQuotient`, `OreLocalization.isRightOreLocalization_iff_op_isLeftOreLocalization`, `IsSemiprimeRing.isSemisimple_and_isArtinian_of_isRightOreLocalization`, `OreLocalization.isSemiprimeRing_and_isRightGoldieRing_of_isRightOreLocalization`, `Ring.isSemiprimeRing_and_isRightGoldieRing_iff_exists_isRightOreLocalization`, `IsPrimeRing.isSimpleRing_and_isArtinianRing_of_isRightOreLocalization`, `OreLocalization.isPrimeRing_and_isRightGoldieRing_of_isRightOreLocalization`, `Ring.isPrimeRing_and_isRightGoldieRing_iff_exists_isRightOreLocalization`, `IsPrimeRing.exists_ringEquiv_matrix_divisionRing_of_isRightOreLocalization`, `Ring.isPrimeRing_and_isRightGoldieRing_iff_exists_matrix_isRightOreLocalization`, `IsSemiprimeRing.exists_finitePrimeDecomposition_leftGoldie`, `IsSemiprimeRing.exists_finitePrimeDecomposition_rightGoldie`, `IsSemiprimeRing.exists_semisimpleArtinian_rightQuot_of_isNoetherian_op`, `IsPrimeRing.exists_matrix_isRightOreLocalization_of_isNoetherian_op`, `IsPrimeRing.exists_noncomm_rightGoldie_matrix_witness`, `IsSemiprimeRing.exists_nonPrime_rightGoldie_witness`

**Sources**: [Goldie 1960](https://doi.org/10.1112/plms/s3-10.1.201), *Semi-Prime Rings with Maximum Condition*; [Goldie 1958](https://doi.org/10.1112/plms/s3-8.4.589), *The Structure of Prime Rings Under Ascending Chain Conditions*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*


