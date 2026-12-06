# Free Algebra

Area `PaperLib.LinearAlgebra.FreeAlgebra` of DeepMind's PaperLib: 8 modules, 420 public theorems, 80 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AugmentedFiltration/Coordinates` | 37 | Word-Basis Coordinates, Reversal Duality, and Functoriality for Free Algebras |
| `AugmentedFiltration/Filtration` | 34 | Augmentation Ideal, `I`-Adic Filtration, Direct-Sum Splittings, and Krull Intersection |
| `AugmentedFiltration/Grading` | 28 | Canonical `ℕ`-Grading and Ascending Degree Filtration of Free Algebras |
| `Centralizer` | 69 | Locally Nilpotent Associative Derivations, `DegLex` Leading Words, and Generator Centralizers |
| `FormalSeries` | 69 | Formal Word Series, Power-Series Calculus, and the Exponential-Logarithm Bijection |
| `GeneratingSet` | 37 | Generating Sets, Minimal Generating Sets, and Associative Finite Presentation |
| `OperatorPolynomial` | 104 | Noncommutative Operator Polynomials and Star-Algebra Evaluations |
| `Presentation` | 42 | Presentation Independence, Weighted Gradings, and Right-Letter Decomposition of Free Algebras |

### Word-Basis Coordinates, Reversal Duality, and Functoriality for Free Algebras

`PaperLib.LinearAlgebra.FreeAlgebra.AugmentedFiltration.Coordinates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeAlgebra/AugmentedFiltration/Coordinates.lean) · 37 public theorems · 4 definitions · 340 lines

Given a commutative semiring `R` and a generator alphabet `X`, the free unital associative `R`-algebra `FreeAlgebra R X` carries the word basis `FreeAlgebra.basisFreeMonoid R X` indexed by `FreeMonoid X` (`TauCeti.basisFreeMonoid_apply`). This module develops the dual word-coordinate functionals, word-reversal duality, and covariant functoriality along alphabet maps:

1. **Word-basis coordinates and reversal duality**: `FreeAlgebra.coeff R w` extracts the `R`-linear coordinate of `w : FreeMonoid X` with respect to `basisFreeMonoid R X`, giving word-basis orthogonality, basis extensionality (`FreeAlgebra.ext_coeff`), explicit formulas on scalars, generators, and products via prefix-suffix word cuts (`FreeAlgebra.coeff_mul`), and intertwining with Mathlib's word-reversal involution `star` (`FreeAlgebra.star_basisFreeMonoid`, `FreeAlgebra.coeff_star`, `FreeAlgebra.reverseLinearEquiv`).
2. **Covariant functoriality**: `FreeAlgebra.map` and `FreeAlgebra.mapEquiv` lift maps and equivalences of generator alphabets to `R`-algebra homomorphisms and equivalences, compatible with word-basis vectors, word reversal, and contravariant coordinate pullback (`FreeAlgebra.coeff_map_equiv`).

**Main declarations**

- `FreeAlgebra.coeff`, `FreeAlgebra.coeff_def`, `FreeAlgebra.repr_basisFreeMonoid_apply`, `FreeAlgebra.coeff_eq_monoidAlgebra_coeff`, `FreeAlgebra.coeff_list_prod_map_ι`, `FreeAlgebra.coeff_basisFreeMonoid`, `FreeAlgebra.ext_coeff`, `FreeAlgebra.coeff_iff`, `FreeAlgebra.coeff_algebraMap`, `FreeAlgebra.coeff_one`, `FreeAlgebra.coeff_ι`, `FreeAlgebra.coeff_mul_antidiag`, `FreeAlgebra.coeff_mul`.
- `FreeAlgebra.star_list_prod_map_ι`, `FreeAlgebra.star_basisFreeMonoid`, `FreeAlgebra.reverseLinearEquiv`, `FreeAlgebra.coeff_star`.
- `FreeAlgebra.map`, `FreeAlgebra.map_def`, `FreeAlgebra.map_ι`, `FreeAlgebra.map_id`, `FreeAlgebra.map_comp`, `FreeAlgebra.map_basisFreeMonoid`, `FreeAlgebra.star_map`, `FreeAlgebra.mapEquiv`, `FreeAlgebra.mapEquiv_def`, `FreeAlgebra.coeff_map_equiv`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Drensky 2000](https://openalex.org/W583354138), *Free algebras and PI-algebras : graduate course in algebra*


### Augmentation Ideal, `I`-Adic Filtration, Direct-Sum Splittings, and Krull Intersection

`PaperLib.LinearAlgebra.FreeAlgebra.AugmentedFiltration.Filtration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeAlgebra/AugmentedFiltration/Filtration.lean) · 34 public theorems · 6 definitions · 485 lines

Building on `PaperLib.LinearAlgebra.FreeAlgebra.AugmentedFiltration.Grading`, this module develops the augmentation ideal, descending word-length filtration, degree-truncation and augmentation direct-sum splittings, ideal-power identification, Krull intersection theorem, and concrete `ℤ`-coefficients separation witnesses for `FreeAlgebra R X`:

1. **Augmentation ideal and descending filtration over `[CommSemiring R]`**: `FreeAlgebra.algebraMapInv` coincides with the empty-word coordinate `FreeAlgebra.coeff R 1` (`FreeAlgebra.algebraMapInv_eq_coeff_one`); its kernel `FreeAlgebra.augIdeal` is spanned as a left (and two-sided) ideal by `Set.range (ι R)` (`FreeAlgebra.augIdeal_eq_span_range_ι`), has `n`-th power equal to `FreeAlgebra.augFiltration R X n` (`FreeAlgebra.augIdeal_pow_eq_augFiltration`), yields the direct-sum truncation splitting `FreeAlgebra.equivDegreeLeProdAugFiltration`, and satisfies the Krull intersection identity `(⨅ n, augIdeal R X ^ n) = ⊥` (`FreeAlgebra.iInf_augIdeal_pow`).
2. **Augmentation splitting over `[CommRing R]`**: `FreeAlgebra.augIdeal R X` complements the scalar submodule (`FreeAlgebra.augIdeal_isAugmentation`) with canonical `R`-linear splitting `FreeAlgebra R X ≃ₗ[R] R × augIdeal R X` (`FreeAlgebra.equivProdAugIdeal`).
3. **Concrete separation witnesses**: over `ℤ`, explicit degree-`2` generator products witness non-commutativity and strict separation `augIdeal ℤ (Fin 2) ^ 3 < augIdeal ℤ (Fin 2) ^ 2`.

**Main declarations**

- `FreeAlgebra.algebraMapInv_eq_coeff_one`, `FreeAlgebra.augIdeal`, `FreeAlgebra.augIdeal_def`, `FreeAlgebra.instIsTwoSidedAugIdeal`, `FreeAlgebra.mem_augIdeal_iff`, `FreeAlgebra.ι_mem_augIdeal`, `FreeAlgebra.basisFreeMonoid_mem_augIdeal_iff`, `FreeAlgebra.augIdeal_eq_span_range_ι`.
- `FreeAlgebra.augFiltration`, `FreeAlgebra.mem_augFiltration_iff`, `FreeAlgebra.augFiltration_zero`, `FreeAlgebra.augFiltration_one_eq_augIdeal`, `FreeAlgebra.augFiltration_antitone`, `FreeAlgebra.mul_mem_augFiltration`, `FreeAlgebra.augFiltration_mul_le`, `FreeAlgebra.instIsTwoSidedAugFiltration`, `FreeAlgebra.iInf_augFiltration`.
- `FreeAlgebra.truncLeLinearMap`, `FreeAlgebra.truncGtLinearMap`, `FreeAlgebra.equivDegreeLeProdAugFiltration`, `FreeAlgebra.augIdeal_pow_eq_augFiltration`, `FreeAlgebra.mem_augIdeal_pow_iff_coeff_eq_zero`, `FreeAlgebra.iInf_augIdeal_pow`.
- `FreeAlgebra.augIdeal_isAugmentation`, `FreeAlgebra.equivProdAugIdeal`, `FreeAlgebra.equivProdAugIdeal_def`.
- `FreeAlgebra.ι_mul_ι_ne_comm_int`, `FreeAlgebra.ι_mul_ι_mem_augIdeal_sq_int`, `FreeAlgebra.ι_mul_ι_notMem_augIdeal_cube_int`, `FreeAlgebra.augIdeal_cube_lt_sq_int`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*


### Canonical `ℕ`-Grading and Ascending Degree Filtration of Free Algebras

`PaperLib.LinearAlgebra.FreeAlgebra.AugmentedFiltration.Grading` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeAlgebra/AugmentedFiltration/Grading.lean) · 28 public theorems · 4 definitions · 399 lines

Building on `PaperLib.LinearAlgebra.FreeAlgebra.AugmentedFiltration.Coordinates`, this module constructs the internal `ℕ`-grading by word length and the exhaustive ascending degree filtration on `FreeAlgebra R X` over an arbitrary commutative semiring `R`:

1. **Internal `ℕ`-grading**: `FreeAlgebra.homogeneousSubmodule R X n` defines the `n`-th homogeneous component as the `n`-th power of the `R`-linear span of `ι R`, characterizes membership by vanishing of `FreeAlgebra.coeff R w` off word length `n` (`FreeAlgebra.mem_homogeneousSubmodule_iff_coeff`), equips `FreeAlgebra R X` with its canonical `GradedAlgebra` instance via `FreeAlgebra.gradedDecomposeHom`, and provides the degree-`n` projections `FreeAlgebra.homogeneousProj`.
2. **Ascending degree filtration**: `FreeAlgebra.degreeLeSubmodule R X n` consists of elements supported on words of length at most `n`; it is monotone, filtered under multiplication (`FreeAlgebra.degreeLeSubmodule_mul_le`), equals the finite supremum of homogeneous components up to degree `n` (`FreeAlgebra.degreeLeSubmodule_eq_sup_homogeneousSubmodule`), and is exhaustive (`FreeAlgebra.iSup_degreeLeSubmodule`).

**Main declarations**

- `FreeAlgebra.homogeneousSubmodule`, `FreeAlgebra.homogeneousSubmodule_def`, `FreeAlgebra.homogeneousSubmodule_zero`, `FreeAlgebra.homogeneousSubmodule_one`, `FreeAlgebra.homogeneousSubmodule_mul`, `FreeAlgebra.instGradedMonoidHomogeneousSubmodule`, `FreeAlgebra.basisFreeMonoid_mem_homogeneousSubmodule`, `FreeAlgebra.homogeneousSubmodule_eq_span_basisFreeMonoid`.
- `FreeAlgebra.gradedDecomposeHom`, `FreeAlgebra.gradedDecomposeHom_def`, `FreeAlgebra.gradedAlgebra`, `FreeAlgebra.homogeneousProj`, `FreeAlgebra.homogeneousProj_def`, `FreeAlgebra.homogeneousProj_mem_homogeneousSubmodule`, `FreeAlgebra.coeff_homogeneousProj`, `FreeAlgebra.mem_homogeneousSubmodule_iff_coeff`.
- `FreeAlgebra.degreeLeSubmodule`, `FreeAlgebra.mem_degreeLeSubmodule_iff`, `FreeAlgebra.degreeLeSubmodule_mono`, `FreeAlgebra.mul_mem_degreeLeSubmodule`, `FreeAlgebra.degreeLeSubmodule_mul_le`, `FreeAlgebra.degreeLeSubmodule_eq_sup_homogeneousSubmodule`, `FreeAlgebra.iSup_degreeLeSubmodule`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Drensky 2000](https://openalex.org/W583354138), *Free algebras and PI-algebras : graduate course in algebra*


### Locally Nilpotent Associative Derivations, `DegLex` Leading Words, and Generator Centralizers

`PaperLib.LinearAlgebra.FreeAlgebra.Centralizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeAlgebra/Centralizer.lean) · 69 public theorems · 8 definitions · 952 lines

Flags: 2 formalization caveats

1. **Locally nilpotent derivations and noncommutative Taylor exponentials** (`DerivationLieAlgebra`): local nilpotence `IsLocallyNilpotent`, closure properties, quotient descent, noncommutative general and divided Leibniz rules, and the Taylor exponential automorphism `taylorExp` (and `taylorExpOfRatModule`) with quotient intertwining `mk_taylorExp`.

**Main declarations**

- `DerivationLieAlgebra`: `IsLocallyNilpotent`, `isLocallyNilpotent_iff_mem_adjoin`, `isLocallyNilpotent_derivationEquiv_iff`, `isLocallyNilpotent_congr_iff`, `IsLocallyNilpotent.quotient`, `inv_factorial_smul_pow_apply_mul`, `taylorExpOfRatModule`, `taylorExp`, `mk_taylorExp`, `exists_matrix_innerDerivation_isLocallyNilpotent_ne_zero`.
- `FreeAlgebra`: `support`, `degLexDeg`, `leadingWord`, `leadingCoeff`, `leadingWord_sub_of_degLexDeg_lt`, `leadingCoeff_sub_of_degLexDeg_lt`, `leadingWord_mul`, `leadingCoeff_mul`, `commute_ι_iff_mem_adjoin`, `centralizer_singleton_ι`, `aeval_ι_injective`, `adjoinIotaAlgEquivPolynomial`, `adjoin_ι_inf_adjoin_ι_eq_bot`, `center_eq_bot`, `isLocallyNilpotent_innerDerivation_iff`, `innerDerivation_ι_unit_isLocallyNilpotent_and_notMem_bot`, `not_isLocallyNilpotent_innerDerivation_ι_fin_two`.

**Sources**: [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*; [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Bergman 1969](https://doi.org/10.1090/s0002-9947-1969-0236208-5), *Centralizers in Free Associative Algebras*; [Drensky 2000](https://openalex.org/W583354138), *Free algebras and PI-algebras : graduate course in algebra*


### Formal Word Series, Power-Series Calculus, and the Exponential-Logarithm Bijection

`PaperLib.LinearAlgebra.FreeAlgebra.FormalSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeAlgebra/FormalSeries.lean) · 69 public theorems · 14 definitions · 953 lines

This module embeds `FreeAlgebra R X` into `TauCeti.WordSeries X R`, identifies its image with the finitely supported subalgebra `TauCeti.WordSeries.finSupportSubalgebra R X`, constructs homogeneous and bounded-length truncations together with functorial pushforward `TauCeti.WordSeries.map`, and develops continuous univariate power-series evaluation `TauCeti.WordSeries.evalPowerSeries`, formal exponential `TauCeti.WordSeries.exp`, formal shifted logarithm `TauCeti.WordSeries.logOneAdd`, their bijection `TauCeti.WordSeries.expEquiv` over commutative `ℚ`-algebras, the commuting exponential addition law, and the two-letter Baker-Campbell-Hausdorff obstruction over `ℚ`.

**Main declarations**

- `FreeAlgebra.toWordSeries`, `FreeAlgebra.coeff_toWordSeries`, `FreeAlgebra.constantCoeff_toWordSeries`, `FreeAlgebra.toWordSeries_injective`, `FreeAlgebra.range_toWordSeries`, `FreeAlgebra.toFinSupportAlgEquiv`, `FreeAlgebra.algEquivPolynomial`, `TauCeti.WordSeries.powerSeriesAlgEquiv`.
- `TauCeti.WordSeries.finSupportSubalgebra`, `TauCeti.WordSeries.homogeneousProj`, `TauCeti.WordSeries.truncLtSeries`, `TauCeti.WordSeries.truncLtFreeAlgebra`, `TauCeti.WordSeries.quotientFiltrationEquivRangeTruncLt`, `TauCeti.WordSeries.map`.
- `TauCeti.WordSeries.evalPowerSeries`, `TauCeti.WordSeries.evalPowerSeries_subst`, `TauCeti.WordSeries.exp`, `TauCeti.WordSeries.logOneAdd`, `TauCeti.WordSeries.expEquiv`, `TauCeti.WordSeries.exp_add_of_commute`, `TauCeti.WordSeries.exp_X_add_X_ne_mul_rat`.

**Sources**: [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Generating Sets, Minimal Generating Sets, and Associative Finite Presentation

`PaperLib.LinearAlgebra.FreeAlgebra.GeneratingSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeAlgebra/GeneratingSet.lean) · 37 public theorems · 5 definitions · 623 lines

For a commutative semiring `R` and a unital associative `R`-algebra `A`, this module develops set evaluation from `FreeAlgebra R S` (`FreeAlgebra.evalSet`), generating sets (`Algebra.IsGeneratingSet`), minimal generating sets (`Algebra.IsMinimalGeneratingSet`), quotient presentations (`Algebra.IsGeneratingSet.quotientKerAlgEquiv`), and associative finite presentations (`Algebra.IsAssocFinitelyPresented`) via two-sided relation ideals and finite `RingQuot` relations.

**Main declarations**

- `FreeAlgebra.evalSet`, `FreeAlgebra.evalSet_def`, `FreeAlgebra.evalSet_ι`, `FreeAlgebra.evalSet_list_prod_map_ι`, `FreeAlgebra.evalSet_basisFreeMonoid`, `FreeAlgebra.range_evalSet`: canonical set evaluation from `FreeAlgebra R S` into `A`.
- `Algebra.IsGeneratingSet`, `Algebra.isGeneratingSet_iff`, `Algebra.isGeneratingSet_iff_adjoin_eq_top`, `Algebra.IsGeneratingSet.mono`, `Algebra.isGeneratingSet_univ`, `Algebra.isGeneratingSet_range_ι`, `Algebra.IsGeneratingSet.map_algEquiv`, `Algebra.isGeneratingSet_image_algEquiv_iff`, `Algebra.IsGeneratingSet.quotientKerAlgEquiv`: generating sets of associative `R`-algebras and the canonical quotient presentation.
- `Algebra.IsMinimalGeneratingSet`, `Algebra.isMinimalGeneratingSet_iff`, `Algebra.IsMinimalGeneratingSet.isGeneratingSet`, `Algebra.isMinimalGeneratingSet_iff_notMem_adjoin_diff`, `Algebra.IsGeneratingSet.exists_isMinimalGeneratingSet`, `Algebra.IsMinimalGeneratingSet.map_algEquiv`, `Algebra.isMinimalGeneratingSet_image_algEquiv_iff`, `Algebra.isMinimalGeneratingSet_range_ι`: minimal generating sets, finite extraction, and minimality of free-algebra generators.
- `Algebra.IsAssocFinitelyPresented`, `Algebra.isAssocFinitelyPresented_iff`, `Algebra.IsAssocFinitelyPresented.exists_finite_isGeneratingSet`, `Algebra.IsAssocFinitelyPresented.of_algEquiv`, `Algebra.IsAssocFinitelyPresented.congr`, `Algebra.isAssocFinitelyPresented_quotient_span`, `Algebra.isAssocFinitelyPresented_quotient_of_finite`, `Algebra.isAssocFinitelyPresented_freeAlgebra_fin`, `Algebra.isAssocFinitelyPresented_mvPolynomial_fin`, `Algebra.isAssocFinitelyPresented_ringQuot_finset`, `Algebra.isAssocFinitelyPresented_iff_exists_ringQuot_finset`: associative finite presentation via finitely generated two-sided ideals and `RingQuot` finite relation sets.
- `Algebra.exists_nontrivial_isMinimalGeneratingSet`, `Algebra.exists_nontrivial_not_isGeneratingSet`, `Algebra.exists_nontrivial_not_isMinimalGeneratingSet_of_isGeneratingSet`, `Algebra.exists_nontrivial_isAssocFinitelyPresented`, `Algebra.exists_nontrivial_not_isAssocFinitelyPresented`: domain-authentic nontrivial separation witnesses.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Drensky 2000](https://openalex.org/W583354138), *Free algebras and PI-algebras : graduate course in algebra*; [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*


### Noncommutative Operator Polynomials and Star-Algebra Evaluations

`PaperLib.LinearAlgebra.FreeAlgebra.OperatorPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeAlgebra/OperatorPolynomial.lean) · 104 public theorems · 28 definitions · 949 lines

This module constructs the conjugate-linear opposite $K$-algebra `ConjOp A` (together with its functorial maps `ConjOp.map` and `ConjOp.mapEquiv`, canonical $*$-equivalences `ConjOp.starRingEquiv` and `ConjOp.starAlgEquiv`, and compatibility `ConjOp.starAlgEquiv_starPolynomial_eq` with `TauCeti.StarPolynomial`) as well as multivariable and univariate noncommutative operator polynomial algebras $B\langle X_i : i \in I \rangle$ (`MvNoncommPoly`) and $B\langle X \rangle$ (`NoncommPoly`) over a not necessarily commutative base $K$-algebra $B$. It establishes their universal lifting homomorphisms and bundled equivalences, canonical bridges to `LinearAlgebra.FreeProduct` and `FreeAlgebra`, injectivity and genuine non-commutativity witnesses, induction principles, and canonical conjugate-linear $*$-algebra structures preserved under self-adjoint operator evaluations.

**Main declarations**

- `ConjOp`, `ConjOp.op`, `ConjOp.unop`, `ConjOp.instAlgebra`, `ConjOp.instStarRing`, `ConjOp.instStarModule`, `ConjOp.map`, `ConjOp.mapEquiv`, `ConjOp.starRingEquiv`, `ConjOp.starAlgEquiv`, `ConjOp.starPolynomialSwapLift`, `ConjOp.starAlgEquiv_starPolynomial_eq`
- `MvNoncommPoly`, `MvNoncommPoly.mk`, `MvNoncommPoly.C`, `MvNoncommPoly.X`, `MvNoncommPoly.lift`, `MvNoncommPoly.liftEquiv`, `MvNoncommPoly.hom_ext`, `MvNoncommPoly.induction_on`, `MvNoncommPoly.subalgebra_eq_top`, `MvNoncommPoly.freeProductAlgEquiv`, `MvNoncommPoly.scalarAlgEquivFreeAlgebra`, `MvNoncommPoly.C_injective`, `MvNoncommPoly.X_injective`, `MvNoncommPoly.X_ne_zero`, `MvNoncommPoly.mul_X_ne_comm`
- `NoncommPoly`, `NoncommPoly.C`, `NoncommPoly.X`, `NoncommPoly.lift`, `NoncommPoly.liftEquiv`, `NoncommPoly.hom_ext`, `NoncommPoly.subalgebra_eq_top`, `NoncommPoly.C_injective`, `NoncommPoly.X_ne_zero`, `NoncommPoly.C_mul_X_ne_X_mul_C`
- `MvNoncommPoly.starCoeffHom`, `MvNoncommPoly.starConjHom`, `MvNoncommPoly.instStarRing`, `MvNoncommPoly.instStarModule`, `MvNoncommPoly.isSelfAdjoint_X`, `MvNoncommPoly.lift_star`, `MvNoncommPoly.liftStarAlgHom`, `MvNoncommPoly.liftStarAlgHomEquiv`, `MvNoncommPoly.starAlgHom_ext`, `NoncommPoly.isSelfAdjoint_X`, `NoncommPoly.lift_star`, `NoncommPoly.liftStarAlgHom`, `NoncommPoly.starAlgHom_ext`, `NoncommPoly.exists_ne_zero_isSelfAdjoint_matrix_int`, `NoncommPoly.exists_not_isSelfAdjoint_matrix_int`

**Sources**: [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Presentation Independence, Weighted Gradings, and Right-Letter Decomposition of Free Algebras

`PaperLib.LinearAlgebra.FreeAlgebra.Presentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FreeAlgebra/Presentation.lean) · 42 public theorems · 11 definitions · 1,316 lines

Building on `PaperLib.LinearAlgebra.FreeAlgebra.GeneratingSet`, `PaperLib.LinearAlgebra.FreeAlgebra.AugmentedFiltration.Coordinates`, and `PaperLib.RingTheory.FilteredAlgebra.Basic.Exhaustive`, this module develops three structural pillars for free associative algebras `FreeAlgebra R X` and associative finite presentations:

1. **Presentation independence, quotient permanence, and countability of `Algebra.IsAssocFinitelyPresented`**: every associatively finitely presented `R`-algebra is of finite type (`Algebra.IsAssocFinitelyPresented.finiteType`); every subsingleton algebra is associatively finitely presented (`Algebra.IsAssocFinitelyPresented.subsingleton`); finite generation of the two-sided kernel ideal is independent of the choice of finite presentation (`Algebra.IsAssocFinitelyPresented.exists_finset_ker_eq_span`); associative finite presentation passes to quotients by finitely generated two-sided ideals (`Algebra.IsAssocFinitelyPresented.of_surjective_ker_eq_span`) and to arbitrary quotients of left-Noetherian rings (`Algebra.IsAssocFinitelyPresented.of_surjective_of_isNoetherianRing`); free algebras over countable data are countable (`FreeAlgebra.countable_of_countable`), yielding countability of pairwise non-isomorphic families and a countable set of isomorphism representatives (`Algebra.countable_of_pairwise_nonisomorphic_isAssocFinitelyPresented`, `Algebra.exists_countable_rep_isAssocFinitelyPresented`).
2. **Weighted `ℕ`-grading and weighted filtration on `FreeAlgebra R X`**: for any weight function `w : X → ℕ`, `FreeMonoid.weightedLength w` defines the additive word weight, generating an internal `ℕ`-grading `FreeAlgebra.weightedGrade R w` with homogeneous projections `FreeAlgebra.weightedProj R w`, `GradedAlgebra` instance `FreeAlgebra.instGradedAlgebraWeightedGrade`, and (over a commutative ring `R`) an exhaustive increasing ring filtration `FreeAlgebra.weightedFiltration R w` whose associated graded algebra is canonically isomorphic to `FreeAlgebra R X` (`FreeAlgebra.weightedAssociatedGradedEquiv`).
3. **Right-letter free left-module decomposition of the augmentation ideal**: for each generator `i : X`, the `R`-linear map `FreeAlgebra.rightLetterCoord R i` extracts the coefficient of words ending in `i`, behaves left-linearly on products whose right factor has zero constant term (`FreeAlgebra.rightLetterCoord_mul_of_coeff_one_eq_zero`), and on finite alphabets yields the unique left-module basis decomposition `∑ i, rightLetterCoord R i b * ι R i = b` (`FreeAlgebra.sum_rightLetterCoord_mul_ι`, `FreeAlgebra.rightLetterCoord_sum_mul_ι`).
4. **Concrete `[Nontrivial]` separation witnesses**: explicit witnesses over `ℚ` on `Fin 2` for the non-uniform weight `w = ![1, 2]` and for `FreeAlgebra.rightLetterCoord`.

**Main declarations**

- `Algebra.IsAssocFinitelyPresented.finiteType`, `Algebra.IsAssocFinitelyPresented.subsingleton`, `Algebra.IsAssocFinitelyPresented.exists_finset_ker_eq_span`, `Algebra.IsAssocFinitelyPresented.of_surjective_ker_eq_span`, `Algebra.IsAssocFinitelyPresented.of_surjective_of_isNoetherianRing`, `FreeAlgebra.countable_of_countable`, `Algebra.countable_of_pairwise_nonisomorphic_isAssocFinitelyPresented`, `Algebra.exists_countable_rep_isAssocFinitelyPresented`.
- `FreeMonoid.weightedLength`, `FreeMonoid.weightedLength_def`, `FreeMonoid.weightedLength_one`, `FreeMonoid.weightedLength_of`, `FreeMonoid.weightedLength_mul`, `FreeMonoid.weightedLength_eq_zero_iff_of_pos`.
- `FreeAlgebra.weightedGrade`, `FreeAlgebra.weightedGrade_def`, `FreeAlgebra.mem_weightedGrade_iff`, `FreeAlgebra.basisFreeMonoid_mem_weightedGrade`, `FreeAlgebra.ι_mem_weightedGrade`, `FreeAlgebra.algebraMap_mem_weightedGrade_zero`, `FreeAlgebra.one_mem_weightedGrade_zero`, `FreeAlgebra.instGradedMonoidWeightedGrade`, `FreeAlgebra.weightedProj`, `FreeAlgebra.coeff_weightedProj`, `FreeAlgebra.weightedProj_mem_weightedGrade`, `FreeAlgebra.weightedProj_of_mem_weightedGrade`, `FreeAlgebra.instGradedAlgebraWeightedGrade`, `FreeAlgebra.coeff_decompose_weightedGrade`, `FreeAlgebra.mem_weightedGrade_zero_iff_of_pos`.
- `FreeAlgebra.weightedFiltration`, `FreeAlgebra.weightedFiltration_def`, `FreeAlgebra.mem_weightedFiltration_iff`, `FreeAlgebra.weightedFiltration_mono`, `FreeAlgebra.weightedGrade_le_weightedFiltration`, `FreeAlgebra.instGradedMonoidWeightedFiltration`, `FreeAlgebra.instIsRingFiltrationWeightedFiltration`, `FreeAlgebra.instIsExhaustiveWeightedFiltration`, `FreeAlgebra.weightedAssociatedGradedEquiv`, `FreeAlgebra.weightedAssociatedGradedEquiv_of_mem_weightedGrade`, `FreeAlgebra.weightedAssociatedGradedEquiv_ι`, `FreeAlgebra.weightedAssociatedGradedEquiv_symm_symbol`.
- `FreeAlgebra.rightLetterCoord`, `FreeAlgebra.coeff_rightLetterCoord`, `FreeAlgebra.rightLetterCoord_algebraMap`, `FreeAlgebra.rightLetterCoord_one`, `FreeAlgebra.rightLetterCoord_ι`, `FreeAlgebra.rightLetterCoord_mul_of_coeff_one_eq_zero`, `FreeAlgebra.rightLetterCoord_mul_ι`, `FreeAlgebra.sum_rightLetterCoord_mul_ι`, `FreeAlgebra.rightLetterCoord_sum_mul_ι`.
- `FreeAlgebra.weightedGrade_rat_fin2_witness`, `FreeAlgebra.rightLetterCoord_rat_fin2_witness`.

**Sources**: [Drensky 2000](https://openalex.org/W583354138), *Free algebras and PI-algebras : graduate course in algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Cohn 2006](https://doi.org/10.1017/cbo9780511542794), *Free Ideal Rings and Localization in General Rings*


