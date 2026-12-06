# Character

Area `PaperLib.RepresentationTheory.Character` of DeepMind's PaperLib: 33 modules, 1,452 public theorems, 295 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BeilinsonBernstein/ChartModule` | 28 | Rank-One Localized Chart Module Dichotomy and Dominant Annihilator |
| `BeilinsonBernstein/InfinitesimalCharacter` | 59 | Central Reductions of Associative and Universal Enveloping Algebras |
| `BeilinsonBernstein/Localization` | 53 | Abstract Beilinson--Bernstein Categorical Affinity and Localization |
| `BeilinsonBernstein/PicardAtiyah` | 91 | Picard--Atiyah Extensions, Connections, and Split Atiyah Algebroid |
| `BeilinsonBernstein/RankOne/ChartOperators` | 63 | Twisted `𝔰𝔩₂` Chart Differential Operators and Laurent Overlap Gluing |
| `BeilinsonBernstein/RankOne/GlobalSections` | 16 | Rank-One Beilinson–Bernstein Global-Section Faithfulness |
| `BeilinsonBernstein/RankOne/WeylAlgebra` | 11 | Univariate Polynomial Weyl Subalgebra and Grothendieck Order |
| `BeilinsonBernstein/TwistedDifferential` | 70 | Baer Pushouts, Atiyah Momentum Lifts, and Twisted Differential Operators |
| `CayleySpectrum` | 29 | Spectral Theory of Conjugation-Invariant Cayley Matrices and Integral Cayley Sets |
| `Center` | 32 | The Character Center over Integral Domains, Schur's Index Divisibility, and Itô's Theorem |
| `CenterInductionInterop/MackeyConjugateDeterminantBridge` | 29 | Conjugate Transport, Character Centers, Determinant Characters, and Clifford Decomposition |
| `CharacterVariety/FuchsianDensity` | 72 | Fuchsian Elliptic Order Preservation, Topological Density, and $\mathrm{SE}(2)$ Witnesses |
| `Convolution` | 60 | Class-Function Convolution Algebras, Linear-Character Duality, and Normal Subgroup Reconstruction |
| `Determinant` | 49 | Determinant Characters Over Commutative Rings and Commutator Obstructions |
| `Filtration` | 44 | Short Exact Sequences, Invariant Filtrations, Regular Characters, and Modular Non-Determination |
| `FrobeniusReciprocityMultiplicity` | 24 | Frobenius Reciprocity Multiplicities and Cyclic Induction Linear Systems |
| `GroupDeterminant/Basic` | 47 | Group Matrix, Group Determinant, Integer Image, and Prime-Square Classification |
| `GroupDeterminant/DedekindFactorization` | 39 | Dedekind's Group Determinant Factorization and Elementary Abelian Polynomial Evaluations |
| `GroupDeterminant/ElementaryAbelian` | 9 | Elementary Abelian Group Determinants: DeSilva–Pinner and Mossinghoff–Pinner |
| `GroupFourier` | 57 | Operator-Valued Group Fourier Analysis and the Diaconis–Shahshahani Upper Bound |
| `KulshammerGraph/BaseSize` | 21 | The Fritzsche--Külshammer--Reiche Diameter Bound for Külshammer Graphs |
| `KulshammerGraph/Basic` | 55 | The Külshammer Graph, Character Pairings, and Group Invariance |
| `KulshammerGraph/Connectivity` | 50 | Push--Pull Projection, Walk Propagation, and Normal-Core Connectedness |
| `KulshammerGraph/MultiCoset` | 22 | Multi-Coset Conjugate Intersections, Character Positivity, and Stabilizer Base Size |
| `MatrixCoefficient` | 37 | Matrix-Coefficient Amplification and Schur's $L^2$ Identity |
| `NormalCayleySpectrum` | 67 | Spectrum and Real Eigenbases of Weighted Normal Cayley Operators |
| `OrbitBasis` | 19 | Unitary Regular Representations, Equivariant Polar Unitarization, and Orthonormal Orbit Bases |
| `RegularFourier` | 54 | Regular-Representation Fourier Analysis and Peter–Weyl Block Diagonalization |
| `SpinDoubleCover` | 122 | Graded Spin Double Covers, Split Conjugacy Classes, and Spin Characters |
| `StableYoung` | 31 | Young's Inequality and Stability on Finite Groups |
| `SubgroupProjector` | 39 | Normalized Finite-Group Fourier Analysis and Subgroup Trivial Projectors |
| `Support` | 31 | Representation Characters, Linear Characters, Character Convolution, and Subgroup Vanishing |
| `WalkSpectrum` | 22 | Random-Walk Spectral Correspondence, Hermitian Bounds, and Non-Abelian $S_3$ Witnesses |

### Rank-One Localized Chart Module Dichotomy and Dominant Annihilator

`PaperLib.RepresentationTheory.Character.BeilinsonBernstein.ChartModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/BeilinsonBernstein/ChartModule.lean) · 28 public theorems · 8 definitions · 813 lines

For `𝔤 = 𝔰𝔩₂(R) = LieAlgebra.SpecialLinear.sl (Fin 2) R`, this module equips the localized affine chart `R[X]` with its `λ`-twisted `𝔰𝔩₂(R)`-module structure `PaperLib.RepresentationTheory.Character.BeilinsonBernstein.Sl2ChartModule R lam` via `sl2ChartLieHom lam` (and its compatible `U_{χ_λ}(𝔰𝔩₂(K))`-module structure over characteristic-zero fields `K` via `sl2BBGlobalSectionHom lam`), and proves the complete submodule dichotomy and dominant-integral annihilator theorem under standard Lean axioms:

1. **Localized chart module and bounded-degree submodule (`Sl2ChartModule`, `sl2ChartDegreeLeSubmodule`)**: over any commutative ring `R`, `Sl2ChartModule R lam` carries compatible `R`-module and `𝔰𝔩₂(R)`-Lie module structures; at `lam = (n : R)`, polynomials of degree `≤ n` form an `𝔰𝔩₂(R)`-submodule `sl2ChartDegreeLeSubmodule R n` of free rank `n + 1` isomorphic as an `𝔰𝔩₂(R)`-module to `TauCeti.Sl2Std R n`.
2. **Submodule dichotomy over characteristic-zero fields**: over a characteristic-zero field `K`, every `𝔰𝔩₂(K)`-submodule of `Sl2ChartModule K lam` is monomial-spanned; `Sl2ChartModule K lam` is irreducible if and only if `∀ n : ℕ, lam ≠ (n : K)`, whereas at `lam = (n : K)` its submodule lattice has the exact three-element chain `⊥ < sl2ChartDegreeLeSubmodule K n < ⊤`, with both `sl2ChartDegreeLeSubmodule K n` and the infinite-dimensional quotient `Sl2ChartModule K (n : K) ⧸ sl2ChartDegreeLeSubmodule K n` irreducible over `𝔰𝔩₂(K)`.
3. **Dominant integral annihilator and strict Weyl inclusion**: at `lam = (n : K)`, the two-sided annihilator `sl2BBFiniteAnnihilator K n` of `sl2ChartDegreeLeSubmodule K n` inside `U_{χ_n}(𝔰𝔩₂(K))` satisfies `⊥ < sl2BBFiniteAnnihilator K n < ⊤`, showing that `U_{χ_n}(𝔰𝔩₂(K))` is not a simple ring and `(sl2BBGlobalSectionHom (n : K)).range < PaperLib.Polynomial.weylAlgebra K`.

**Main definitions**

- `PaperLib.RepresentationTheory.Character.BeilinsonBernstein.Sl2ChartModule`, `PaperLib.RepresentationTheory.Character.BeilinsonBernstein.Sl2ChartModule.equivPolynomial`: type synonym for `R[X]` carrying the `λ`-twisted `𝔰𝔩₂(R)`-action and its canonical `R`-linear identification with `R[X]`.
- `PaperLib.RepresentationTheory.Character.BeilinsonBernstein.sl2ChartDegreeLeSubmodule`, `PaperLib.RepresentationTheory.Character.BeilinsonBernstein.sl2StdSignEquiv`, `PaperLib.RepresentationTheory.Character.BeilinsonBernstein.sl2ChartDegreeLeLinearEquiv`, `PaperLib.RepresentationTheory.Character.BeilinsonBernstein.sl2ChartDegreeLeEquivSl2Std`: bounded-degree `𝔰𝔩₂(R)`-submodule at `lam = (n : R)` and its alternating-sign Lie module isomorphism onto `TauCeti.Sl2Std R n`.
- `PaperLib.RepresentationTheory.Character.BeilinsonBernstein.sl2BBFiniteActionHom`, `PaperLib.RepresentationTheory.Character.BeilinsonBernstein.sl2BBFiniteAnnihilator`: global-section action homomorphism on `Polynomial.degreeLE K n` and its two-sided annihilator ideal in `U_{χ_n}(𝔰𝔩₂(K))`.

**Main results**

- `PaperLib.RepresentationTheory.Character.BeilinsonBernstein.Sl2ChartModule.lie_def`, `PaperLib.RepresentationTheory.Character.BeilinsonBernstein.Sl2ChartModule.equivPolynomial_lie`, `Sl2ChartModule.centralReduction_smul_def`, `Sl2ChartModule.equivPolynomial_centralReduction_smul`, `Sl2ChartModule.ιCentralReduction_smul`: compatibility of the Lie action and `U_{χ_λ}(𝔰𝔩₂(K))`-action on `Sl2ChartModule`.
- `PaperLib.RepresentationTheory.Character.BeilinsonBernstein.sl2ChartLieHom_mem_degreeLE`, `PaperLib.RepresentationTheory.Character.BeilinsonBernstein.finrank_sl2ChartDegreeLeSubmodule`: invariance and free rank `n + 1` of `sl2ChartDegreeLeSubmodule R n`.
- `PaperLib.RepresentationTheory.Character.BeilinsonBernstein.monomial_mem_of_mem_support`, `isIrreducible_sl2ChartModule_of_forall_ne_natCast`, `PaperLib.RepresentationTheory.Character.BeilinsonBernstein.bot_lt_sl2ChartDegreeLeSubmodule`, `PaperLib.RepresentationTheory.Character.BeilinsonBernstein.sl2ChartDegreeLeSubmodule_lt_top`, `PaperLib.RepresentationTheory.Character.BeilinsonBernstein.isIrreducible_sl2ChartModule_iff`, `exists_isIrreducible_and_not_isIrreducible_sl2ChartModule_rat`: monomial-support extraction, irreducibility criterion, and rational witnesses.
- `eq_bot_or_eq_sl2ChartDegreeLeSubmodule_or_eq_top`, `instIsIrreducibleSl2ChartDegreeLeSubmodule`, `instIsIrreducibleQuotientSl2ChartDegreeLeSubmodule`, `not_finite_quotient_sl2ChartDegreeLeSubmodule`: three-element submodule lattice at dominant integral weights, irreducibility of the finite-dimensional submodule and infinite-dimensional quotient, and infinite dimensionality of the quotient.
- `PaperLib.RepresentationTheory.Character.BeilinsonBernstein.bot_lt_sl2BBFiniteAnnihilator`, `PaperLib.RepresentationTheory.Character.BeilinsonBernstein.sl2BBFiniteAnnihilator_lt_top`, `not_isSimpleRing_centralReduction_slTwoWeight_natCast`, `range_sl2BBGlobalSectionHom_lt_weylAlgebra`: non-simplicity of `U_{χ_n}(𝔰𝔩₂(K))` and strict inclusion in `PaperLib.Polynomial.weylAlgebra K`.

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1–3*


### Central Reductions of Associative and Universal Enveloping Algebras

`PaperLib.RepresentationTheory.Character.BeilinsonBernstein.InfinitesimalCharacter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/BeilinsonBernstein/InfinitesimalCharacter.lean) · 59 public theorems · 19 definitions · 1,006 lines

For a commutative ring `R`, a unital associative `R`-algebra `A`, and an infinitesimal (central) character `χ : Subalgebra.center R A →ₐ[R] R`, this module constructs the two-sided central kernel ideal `PaperLib.Algebra.centralKernelIdeal χ = A · ker(χ)` and the central reduction quotient `R`-algebra `PaperLib.Algebra.CentralReduction χ = A ⧸ PaperLib.Algebra.centralKernelIdeal χ`, develops its universal, functorial, and polynomial-center API, and specializes it to universal enveloping algebras `U(L)`.

**Main definitions**

- `PaperLib.Algebra.centralShift`, `PaperLib.Algebra.centralShiftCenter`: shifted central generators `z - algebraMap R A (χ z)` in `A` and in `Subalgebra.center R A`.
- `PaperLib.Algebra.centralKernelIdeal`, `PaperLib.Algebra.instIsTwoSidedCentralKernelIdeal`: the two-sided central kernel ideal `A · ker(χ)` of `A`.
- `PaperLib.Algebra.CentralReduction`, `PaperLib.Algebra.centralReductionMk`: the central reduction quotient `R`-algebra `A ⧸ I_χ` and canonical projection `A →ₐ[R] CentralReduction χ`.
- `PaperLib.Algebra.centralReductionLift`, `PaperLib.Algebra.centralReductionAlgHomEquiv`, `PaperLib.Algebra.centralReductionMap`, `PaperLib.Algebra.centralReductionMapEquiv`, `PaperLib.Algebra.centralReductionEquivOfEq`: universal descent and functoriality for central reductions.
- `PaperLib.UniversalEnvelopingAlgebra.ιCentralReduction`, `PaperLib.UniversalEnvelopingAlgebra.centralReductionLiftLie`, `PaperLib.UniversalEnvelopingAlgebra.centralReductionAlgHomEquivLieHom`: canonical Lie map and universal bijection for enveloping central reductions `U_χ(L)`.
- `PaperLib.UniversalEnvelopingAlgebra.asLieRingModuleOfCentralReduction`, `PaperLib.UniversalEnvelopingAlgebra.centralReductionRepresentation`, `PaperLib.UniversalEnvelopingAlgebra.asCentralReductionModule`, `PaperLib.UniversalEnvelopingAlgebra.centralReductionLinearMapEquivLieModuleHom`: bidirectional module dictionary between `U_χ(L)`-modules and Lie `L`-modules with central eigenspace `⊤`.
- `PaperLib.UniversalEnvelopingAlgebra.baseAlgEquivCentralReductionOfIsLieAbelian`, `PaperLib.UniversalEnvelopingAlgebra.centralReductionDotActionAlgEquiv`: abelian scalar collapse and Harish-Chandra dot-orbit equivalences.

**Main results**

- `PaperLib.Algebra.range_centralShiftCenter_eq_ker`: the shifted central elements coincide with `RingHom.ker χ`.
- `PaperLib.Algebra.existsUnique_centralReduction_algHom_iff`: universal factorization criterion through `PaperLib.Algebra.centralReductionMk χ`.
- `PaperLib.Algebra.centralKernelIdeal_eq_span_singleton`, `PaperLib.Algebra.mem_centralKernelIdeal_iff_exists_mul`, `PaperLib.Algebra.centralReductionMk_eq_iff_exists_mul`: principal-ideal presentation when `Z_R(A) = R[Ω]`.
- `PaperLib.UniversalEnvelopingAlgebra.centerEigenspace_eq_top_of_centralReductionModule`, `PaperLib.UniversalEnvelopingAlgebra.asCentralReductionModule_unique`: equivalence and uniqueness for the central eigenspace module dictionary.
- `PaperLib.UniversalEnvelopingAlgebra.centralKernelIdeal_eq_iff_of_isLieAbelian`, `PaperLib.UniversalEnvelopingAlgebra.exists_mem_centralKernelIdeal_and_notMem`, `PaperLib.UniversalEnvelopingAlgebra.exists_centralKernelIdeal_ne`: abelian character separation and `[Nontrivial R]` witnesses.
- `PaperLib.UniversalEnvelopingAlgebra.centralKernelIdeal_vermaCentralCharacter_eq_iff`, `PaperLib.UniversalEnvelopingAlgebra.centralKernelIdeal_vermaCentralCharacter_dotAction`: Harish-Chandra dot-orbit classification of Verma central kernel ideals.

**Literature-linked results**

- *theorem, close match* — Equivalence between U_χ(𝔤)-modules and 𝔤-modules with infinitesimal character χ, and Weyl dot-action invariance of Verma central characters. (5 declarations; Humphreys 2008)

**Sources**: [Dixmier 1996](https://doi.org/10.1090/gsm/011), *Enveloping Algebras*; [Humphreys 2008](https://doi.org/10.1090/gsm/094), *Representations of Semisimple Lie Algebras in the BGG Category 𝒪*; [Hotta, Takeuchi & Tanisaki 2008](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*


### Abstract Beilinson--Bernstein Categorical Affinity and Localization

`PaperLib.RepresentationTheory.Character.BeilinsonBernstein.Localization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/BeilinsonBernstein/Localization.lean) · 53 public theorems · 15 definitions · 865 lines

This module develops the homological and categorical localization theory underlying the Beilinson--Bernstein equivalence between modules over the endomorphism algebra of a global-section object and an abelian category. Given an object `P` of a category `C`, we introduce the Beilinson--Bernstein affinity predicate `PaperLib.CategoryTheory.IsBBAffine P` combining projectivity of `P` (`CategoryTheory.Projective P`, corresponding to higher-cohomology vanishing of global sections) with the separator property (`CategoryTheory.IsSeparator P`, corresponding to global generation and faithfulness of global sections).

**Main definitions**

- `PaperLib.CategoryTheory.IsBBAffine`: mixin class asserting `Projective P` and `IsSeparator P`.
- `PaperLib.CategoryTheory.preadditiveCoyonedaObjSelfIso`: canonical `(End P)ᵐᵒᵖ`-module isomorphism `(preadditiveCoyonedaObj P).obj P ≅ ModuleCat.of (End P)ᵐᵒᵖ (End P)ᵐᵒᵖ`.
- `PaperLib.CategoryTheory.fullyFaithfulLeftAdjointOfIsIsoUnitRegular`: full faithfulness of the left adjoint `Δ` from regular-module unit invertibility under coproduct preservation.
- `PaperLib.CategoryTheory.beilinsonBernsteinEquivalence`: abstract Beilinson--Bernstein equivalence `ModuleCat.{v} (End P)ᵐᵒᵖ ≌ C` from `[IsBBAffine P]` and unit invertibility.
- `PaperLib.CategoryTheory.IsGrothendieckAbelian.grothendieckBBEquivalence`: specialization to a compact projective separator in a Grothendieck abelian category via the Gabriel--Popescu adjunction.
- `PaperLib.ModuleCat.regularBBEquivalence`: regular dominant model equivalence for `ModuleCat.of R R`.
- `PaperLib.ModuleCat.singularWallProj`, `PaperLib.ModuleCat.singularWallKernel`, `PaperLib.ModuleCat.singularWallBiprodIso`: singular wall direct-summand model in `ModuleCat (R × R)`.

**Main results**

- `PaperLib.CategoryTheory.IsBBAffine.of_retract`, `PaperLib.CategoryTheory.IsBBAffine.of_iso`, `PaperLib.CategoryTheory.isBBAffine_iff_of_iso`, `PaperLib.CategoryTheory.IsBBAffine.of_equivalence`, `PaperLib.CategoryTheory.Equivalence.isBBAffine_iff`: retract, isomorphism, and equivalence invariance of `IsBBAffine`.
- `PaperLib.CategoryTheory.exact_preadditiveCoyonedaObj_iff_projective`, `PaperLib.CategoryTheory.isZero_preadditiveCoyonedaObj_iff`, `PaperLib.CategoryTheory.subsingleton_preadditiveCoyonedaObj_iff`, `PaperLib.CategoryTheory.mono_map_preadditiveCoyonedaObj_iff`, `PaperLib.CategoryTheory.epi_map_preadditiveCoyonedaObj_iff`, `PaperLib.CategoryTheory.isIso_map_preadditiveCoyonedaObj_iff`: exactness, zero-object detection, and conservativity of `preadditiveCoyonedaObj P`.
- `PaperLib.CategoryTheory.isIso_unit_regular_iff`, `PaperLib.CategoryTheory.isIso_unit_regular_of_isIso_counit_self`, `PaperLib.CategoryTheory.isIso_unit_app_of_isIso_unit_regular`: regular-module unit criteria and free-presentation extension to all `(End P)ᵐᵒᵖ`-modules.
- `PaperLib.CategoryTheory.isIso_counit_app_of_isBBAffine`, `PaperLib.CategoryTheory.isBBAffine_of_isIso_unit_counit`, `PaperLib.CategoryTheory.isIso_unit_and_counit_iff_isBBAffine`: abstract Beilinson--Bernstein counit theorem and its sharp converse.
- `PaperLib.ModuleCat.instIsBBAffineSelf`, `PaperLib.ModuleCat.not_faithful_preadditiveCoyonedaObj_singularWallProj`, `PaperLib.ModuleCat.not_isBBAffine_singularWallProj`, `PaperLib.ModuleCat.exists_nontrivial_isBBAffine`, `PaperLib.ModuleCat.exists_nontrivial_not_isBBAffine`: regular dominant versus singular wall parameter models and nontrivial witnesses.

**Literature-linked results**

- *theorem, close match* — Exactness and conservativity of Hom(P, -) for a projective separator P and Morita/Beilinson–Bernstein categorical equivalence in abelian and Grothendieck abelian categories. (4 declarations; Kashiwara & Schapira 2006)
- *theorem, close match* — Singular-wall obstruction witness illustrating failure of faithfulness and Beilinson–Bernstein affinity when the separator condition degenerates. (2 declarations; Hotta, Takeuchi & Tanisaki 2008)

**Sources**: [Hotta, Takeuchi & Tanisaki 2008](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Picard--Atiyah Extensions, Connections, and Split Atiyah Algebroid

`PaperLib.RepresentationTheory.Character.BeilinsonBernstein.PicardAtiyah` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/BeilinsonBernstein/PicardAtiyah.lean) · 91 public theorems · 20 definitions · 1,045 lines

Picard--Atiyah extensions of `(A, R)`-Lie--Rinehart algebras, `λ`-twisted and untwisted connections, curvature `2`-forms and flatness, the split Atiyah algebroid `SplitAtiyah R A` and its `(A, R)`-Lie--Rinehart isomorphism with `TauCeti.differentialOperators R A A A 1`, and flat logarithmic versus curved bivariate connections. All results in this module (in namespace `PaperLib.RepresentationTheory.Character`) are established under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- Inside `PaperLib.RepresentationTheory.Character`:
- `PicardAtiyahExtension`, `PicardAtiyahExtension.liftKernel`, `IsTwistedConnection`, `IsConnection`, `PicardAtiyahExtension.curvature`, `IsFlatConnection`: Picard--Atiyah extensions, twisted and untwisted connection splittings, curvature `2`-forms, and flatness.
- `SplitAtiyah`, `SplitAtiyah.picardAtiyahExtension`, `SplitAtiyah.toEnd`, `SplitAtiyah.differentialOperatorsOneLinearEquiv`, `SplitAtiyah.differentialOperatorsOneLieEquiv`, `SplitAtiyah.differentialOperatorsOneLieRinehartHom`, `SplitAtiyah.connectionEquivForm`, `SplitAtiyah.logForm`, `SplitAtiyah.bivariateCurvedForm`: split Atiyah algebroid, first-order Grothendieck operators, connection-form bijection, and flat vs. curved connections.

**Main results**

- Inside `PaperLib.RepresentationTheory.Character`:
- `PicardAtiyahExtension.anchor_eq_comp_σ`, `PicardAtiyahExtension.anchor_ι`, `isConnection_iff_isTwistedConnection_one`, `isFlatConnection_iff_forall_lie`: anchor factoring, characterization of untwisted connections as `1`-twisted splittings, and flatness criterion.
- `SplitAtiyah.lie_mem_differentialOperators_one`, `SplitAtiyah.toEnd_injective`, `SplitAtiyah.range_toEnd_eq_differentialOperators_one`, `SplitAtiyah.bijective_differentialOperatorsOneLieRinehartHom`: Lie--Rinehart isomorphism between `SplitAtiyah R A` and first-order Grothendieck operators `TauCeti.differentialOperators R A A A 1`.
- `SplitAtiyah.curvature_connectionOfForm_apply`, `SplitAtiyah.isFlatConnection_connectionOfForm_iff`, `SplitAtiyah.isFlatConnection_logForm`, `SplitAtiyah.curvature_bivariateCurvedForm_pderiv`, `SplitAtiyah.not_isFlatConnection_bivariateCurvedForm`, `SplitAtiyah.exists_flat_and_nonflat_connections`: Cartan curvature formula, flatness of logarithmic `1`-forms, and non-flat bivariate polynomial examples.

**Literature-linked results**

- *theorem, close match* — Exactness and anchor laws of Picard-Atiyah extensions, first-order Grothendieck differential operator isomorphism, flat logarithmic connections, and non-flat bivariate connections. (8 declarations; Rinehart 1963; Hotta, Takeuchi & Tanisaki 2008)

**Sources**: [Atiyah 1957](https://doi.org/10.1090/s0002-9947-1957-0086359-5), *Complex Analytic Connections in Fibre Bundles*; [Rinehart 1963](https://doi.org/10.1090/s0002-9947-1963-0154906-3), *Differential Forms on General Commutative Algebras*; [Beilinson & Bernstein 1993](https://doi.org/10.1090/advsov/016.1/01), *A proof of Jantzen conjectures*; [Hotta, Takeuchi & Tanisaki 2008](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*


### Twisted `𝔰𝔩₂` Chart Differential Operators and Laurent Overlap Gluing

`PaperLib.RepresentationTheory.Character.BeilinsonBernstein.RankOne.ChartOperators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/BeilinsonBernstein/RankOne/ChartOperators.lean) · 63 public theorems · 11 definitions · 650 lines

For `𝔤 = 𝔰𝔩₂(R) = LieAlgebra.SpecialLinear.sl (Fin 2) R` with standard basis `(e, f, h)` and Casimir element `Ω = h² + 2h + 4fe`, this module develops the `λ`-twisted `𝔰𝔩₂` chart differential operators on `Spec(R[X]) ⊆ ℙ¹_R`, their Casimir action and Weyl dot symmetry, and the Chevalley–Weyl overlap transition on `Spec(R[T, T⁻¹])`. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.LieAlgebra.SpecialLinear.sl2ChartE`, `PaperLib.LieAlgebra.SpecialLinear.sl2ChartH`, `PaperLib.LieAlgebra.SpecialLinear.sl2ChartF`: twisted chart operators `E_λ = -∂_X`, `H_λ = -2 M_X ∂_X + λ id`, and `F_λ = M_{X²} ∂_X - λ M_X` in `TauCeti.differentialOperators R R[X] R[X] R[X] 1` and `PaperLib.Polynomial.weylAlgebra R`.
- `PaperLib.LieAlgebra.SpecialLinear.sl2ChartLieHom`, `PaperLib.LieAlgebra.SpecialLinear.sl2ChartEnvelopingHom`: Lie and universal enveloping representations landing in `PaperLib.Polynomial.weylAlgebra R`.
- `PaperLib.LieAlgebra.SpecialLinear.laurentDerivLinear`, `PaperLib.LieAlgebra.SpecialLinear.laurentDeriv`, `PaperLib.LieAlgebra.SpecialLinear.laurentChartE`, `PaperLib.LieAlgebra.SpecialLinear.laurentChartH`, `PaperLib.LieAlgebra.SpecialLinear.laurentChartF`, `PaperLib.LieAlgebra.SpecialLinear.laurentTwistEquiv`: formal Laurent derivation, chart operators, and involutive overlap transition intertwining `(E^L, F^L_n, H^L_n) ↦ (F^L_n, E^L, -H^L_n)`.

**Main results**

- `PaperLib.LieAlgebra.SpecialLinear.polynomial_end_ext_X_pow`: monomial extensionality for `Module.End R R[X]`.
- `PaperLib.LieAlgebra.SpecialLinear.sl2ChartE_mem_differentialOperators_one`, `PaperLib.LieAlgebra.SpecialLinear.sl2ChartH_mem_differentialOperators_one`, `PaperLib.LieAlgebra.SpecialLinear.sl2ChartF_mem_differentialOperators_one`: Grothendieck order bounds for the twisted chart operators.
- `PaperLib.LieAlgebra.SpecialLinear.sl2ChartE_mem_weylAlgebra`, `PaperLib.LieAlgebra.SpecialLinear.sl2ChartH_mem_weylAlgebra`, `PaperLib.LieAlgebra.SpecialLinear.sl2ChartF_mem_weylAlgebra`, `PaperLib.LieAlgebra.SpecialLinear.range_sl2ChartEnvelopingHom_le_weylAlgebra`: Weyl subalgebra membership and containment of the enveloping image in `PaperLib.Polynomial.weylAlgebra R`.
- `PaperLib.LieAlgebra.SpecialLinear.lie_sl2ChartE_sl2ChartF`, `PaperLib.LieAlgebra.SpecialLinear.lie_sl2ChartH_sl2ChartE`, `PaperLib.LieAlgebra.SpecialLinear.lie_sl2ChartH_sl2ChartF`, `PaperLib.LieAlgebra.SpecialLinear.eq_sl2ChartLieHom`: `𝔰𝔩₂` commutator identities and uniqueness of the chart representation.
- `PaperLib.LieAlgebra.SpecialLinear.sl2ChartCasimir_eq_smul_one`, `PaperLib.LieAlgebra.SpecialLinear.sl2ChartEnvelopingHom_slTwoOmega`, `PaperLib.LieAlgebra.SpecialLinear.sl2DotReflect_casimir_eq`: Casimir eigenvalue `λ(λ + 2)` and Weyl dot-reflection invariance `λ ↦ -λ - 2`.
- `PaperLib.LieAlgebra.SpecialLinear.laurentTwistEquiv_symm`, `PaperLib.LieAlgebra.SpecialLinear.laurentTwistEquiv_conj_laurentChartE`, `PaperLib.LieAlgebra.SpecialLinear.laurentTwistEquiv_conj_laurentChartH`, `PaperLib.LieAlgebra.SpecialLinear.laurentTwistEquiv_conj_laurentChartF`: involutivity of the overlap transition and Chevalley–Weyl conjugation identities.

**Literature-linked results**

- *theorem, exact match* — 𝔰𝔩₂ commutation relations, scalar Casimir eigenvalue λ(λ + 2) with dot-reflection symmetry, and twisted gluing of chart operators across the ℙ¹ overlap Spec R[T, T⁻¹]. (6 declarations; Hotta, Takeuchi & Tanisaki 2008)

**Sources**: [Hotta, Takeuchi & Tanisaki 2008](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Humphreys 2008](https://doi.org/10.1090/gsm/094), *Representations of Semisimple Lie Algebras in the BGG Category 𝒪*


### Rank-One Beilinson–Bernstein Global-Section Faithfulness

`PaperLib.RepresentationTheory.Character.BeilinsonBernstein.RankOne.GlobalSections` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/BeilinsonBernstein/RankOne/GlobalSections.lean) · 16 public theorems · 5 definitions · 635 lines

For `𝔤 = 𝔰𝔩₂(K) = LieAlgebra.SpecialLinear.sl (Fin 2) K` over a characteristic-zero field `K`, with standard basis `(e, f, h)`, Casimir element `Ω = h² + 2h + 4fe`, and Verma central character `χ_λ = TauCeti.vermaCentralCharacter (TauCeti.slTwoPositiveBase K) (TauCeti.slTwoWeight lam)`, this module establishes the characteristic-zero faithfulness of the rank-one Beilinson–Bernstein global-section homomorphism and its algebraic consequences for the central reduction `U_{χ_λ}(𝔰𝔩₂(K))`. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.LieAlgebra.SpecialLinear.sl2BBGlobalSectionHom`: rank-one Beilinson–Bernstein global-section `K`-algebra homomorphism `U_{χ_λ}(𝔰𝔩₂(K)) →ₐ[K] Module.End K K[X]`.
- `PaperLib.LieAlgebra.SpecialLinear.sl2BBGlobalSectionWeylHom`: codomain restriction of `PaperLib.LieAlgebra.SpecialLinear.sl2BBGlobalSectionHom` into `PaperLib.Polynomial.weylAlgebra K`.
- `PaperLib.LieAlgebra.SpecialLinear.sl2BBGlobalSectionMvWeylHom`: rank-one Beilinson–Bernstein global-section embedding into `MvPolynomial.weylAlgebra K Unit`.

**Main results**

- `PaperLib.LieAlgebra.SpecialLinear.vermaCentralCharacter_slTwoWeight_slTwoOmegaCenter`, `PaperLib.LieAlgebra.SpecialLinear.adjoin_slTwoOmegaCenter_eq_top`, `PaperLib.LieAlgebra.SpecialLinear.mem_centralKernelIdeal_slTwoWeight_iff`: Verma central character evaluation, polynomial generation of `Z_K(U(𝔰𝔩₂(K)))`, and principal-ideal presentation of `PaperLib.Algebra.centralKernelIdeal χ_lam`.
- `PaperLib.LieAlgebra.SpecialLinear.sl2ChartEnvelopingHom_eq_zero_iff_exists_mul`, `PaperLib.LieAlgebra.SpecialLinear.sl2ChartEnvelopingHom_eq_zero_iff_mem_centralKernelIdeal`, `PaperLib.LieAlgebra.SpecialLinear.sl2ChartEnvelopingHom_coe_center`, `PaperLib.LieAlgebra.SpecialLinear.commutant_sl2ChartE_sl2ChartH`: kernel identification `ker(ρ̃_λ) = I_{χ_λ}`, central specialization, and commutant characterization of `(E_λ, H_λ)`.
- `PaperLib.LieAlgebra.SpecialLinear.sl2BBGlobalSectionHom_mk`, `PaperLib.LieAlgebra.SpecialLinear.sl2BBGlobalSectionHom_ιCentralReduction`, `PaperLib.LieAlgebra.SpecialLinear.sl2BBGlobalSectionHom_injective`, `PaperLib.LieAlgebra.SpecialLinear.coe_sl2BBGlobalSectionWeylHom_apply`, `PaperLib.LieAlgebra.SpecialLinear.sl2BBGlobalSectionWeylHom_injective`, `PaperLib.LieAlgebra.SpecialLinear.sl2BBGlobalSectionMvWeylHom_apply`, `PaperLib.LieAlgebra.SpecialLinear.sl2BBGlobalSectionMvWeylHom_injective`: evaluation formulas and injectivity of the global-section embeddings.
- `PaperLib.LieAlgebra.SpecialLinear.instNoZeroDivisorsCentralReductionSl2`, `PaperLib.LieAlgebra.SpecialLinear.instIsDomainCentralReductionSl2`, `PaperLib.LieAlgebra.SpecialLinear.exists_mul_ne_mul_centralReduction_sl2`, `PaperLib.LieAlgebra.SpecialLinear.center_centralReduction_sl2_eq_bot`: domain property, noncommutativity, and scalar center `⊥` of `U_{χ_λ}(𝔰𝔩₂(K))`.

**Literature-linked results**

- *theorem, exact match* — Beilinson–Bernstein global-section theorem in rank one: kernel of U(𝔰𝔩₂) → Γ(ℙ¹, D_λ) is the Verma central kernel ideal (Ω - λ(λ + 2)), yielding injective embeddings U_{χ_λ}(𝔰𝔩₂) ↪ A₁(K), domain property, and trivial center. (5 declarations; Hotta, Takeuchi & Tanisaki 2008)

**Sources**: [Hotta, Takeuchi & Tanisaki 2008](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Dixmier 1996](https://doi.org/10.1090/gsm/011), *Enveloping Algebras*


### Univariate Polynomial Weyl Subalgebra and Grothendieck Order

`PaperLib.RepresentationTheory.Character.BeilinsonBernstein.RankOne.WeylAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/BeilinsonBernstein/RankOne/WeylAlgebra.lean) · 11 public theorems · 2 definitions · 337 lines

This module develops the univariate polynomial Weyl subalgebra `PaperLib.Polynomial.weylAlgebra R` generated by `LinearMap.mulLeft R Polynomial.X` and `Polynomial.derivative` inside `Module.End R R[X]`, its canonical `R`-algebra isomorphism with `MvPolynomial.weylAlgebra R Unit`, and over characteristic-zero domains and fields its Grothendieck differential order bound, domain property, scalar center, and ring simplicity.

**Main definitions**

- `PaperLib.Polynomial.weylAlgebra`: univariate polynomial Weyl subalgebra `R⟨M_X, ∂_X⟩ ⊆ Module.End R R[X]`.
- `PaperLib.Polynomial.weylAlgebraEquivMvPolynomial`: canonical `R`-algebra isomorphism `PaperLib.Polynomial.weylAlgebra R ≃ₐ[R] MvPolynomial.weylAlgebra R Unit`.

**Main results**

- `PaperLib.Polynomial.weylAlgebra_def`, `PaperLib.Polynomial.mulLeft_X_mem_weylAlgebra`, `PaperLib.Polynomial.derivative_mem_weylAlgebra`, `PaperLib.Polynomial.mulLeft_mem_weylAlgebra`: basic membership lemmas for `PaperLib.Polynomial.weylAlgebra R`.
- `PaperLib.Polynomial.map_conj_weylAlgebra`, `PaperLib.Polynomial.coe_weylAlgebraEquivMvPolynomial_symm_apply`, `PaperLib.Polynomial.coe_weylAlgebraEquivMvPolynomial_apply`: conjugation identification with `MvPolynomial.weylAlgebra R Unit`.
- `PaperLib.Polynomial.derivative_mem_differentialOperators_one`, `PaperLib.Polynomial.mulLeft_mem_differentialOperators_zero`, `PaperLib.Polynomial.weylAlgebra_le_iSup_differentialOperators`: Grothendieck differential order bounds on `R[X]`.
- `PaperLib.Polynomial.instNoZeroDivisorsWeylAlgebra`, `PaperLib.Polynomial.instIsDomainWeylAlgebra`, `PaperLib.Polynomial.instIsSimpleRingWeylAlgebra`, `PaperLib.Polynomial.center_weylAlgebra_eq_bot`: characteristic-zero domain, ring simplicity, and scalar-center theorems.

**Literature-linked results**

- *theorem, close match* — Containment of generators and the polynomial Weyl algebra inside Grothendieck's order filtration of algebraic differential operators. (3 declarations; Grothendieck 1967)
- *theorem, exact match* — Commutator filtration and scalar center Z(A₁(K)) = K of the first Weyl algebra in characteristic zero. (2 declarations; Coutinho 1995)

**Sources**: [Coutinho 1995](https://doi.org/10.1017/cbo9780511623653), *A Primer of Algebraic D-Modules*; [Grothendieck 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Quatrième partie*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*


### Baer Pushouts, Atiyah Momentum Lifts, and Twisted Differential Operators

`PaperLib.RepresentationTheory.Character.BeilinsonBernstein.TwistedDifferential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/BeilinsonBernstein/TwistedDifferential.lean) · 70 public theorems · 21 definitions · 1,189 lines

Baer pushouts `BaerPushout ext λ` of `(A, R)`-Picard--Atiyah extensions along `λ : R`, Atiyah momentum lifts `IsAtiyahLift`, Lie algebra `1`-cocycle torsors `IsAtiyahCocycle`, `λ`-twisted Atiyah lifts `IsTwistedAtiyahLift`, associative TDO representations `IsTwistedTDORep` with induced `1`-twisted pushout representations `BaerPushout.tdoRepOfTwisted`, and universal enveloping descent to central reductions `PaperLib.Algebra.CentralReduction χ`. All results in this module (in namespace `PaperLib.RepresentationTheory.Character`) are established under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- Inside `PaperLib.RepresentationTheory.Character`:
- `baerPushoutKer`, `BaerPushout`, `BaerPushout.mk'`, `BaerPushout.inl`, `BaerPushout.fstHom`, `BaerPushout.picardAtiyahExtension`, `BaerPushout.ofExt`, `BaerPushout.splitAtiyahHom`, `BaerPushout.splitAtiyahInv`: Baer pushout `λ_* E` of a Picard--Atiyah extension along `λ : R` and its canonical trivialization on `SplitAtiyah R A`.
- `IsAtiyahLift`, `IsAtiyahCocycle`, `liftDiffCocycle`, `twistAtiyahLift`, `IsTwistedAtiyahLift`, `BaerPushout.liftPushout`: untwisted and `λ`-twisted Atiyah momentum lifts and `1`-cocycles.
- `IsTwistedTDORep`, `BaerPushout.tdoRepOfTwisted`, `twistedTDOCentralReductionHom`: associative TDO representations and descended central-reduction homomorphisms.

**Main results**

- Inside `PaperLib.RepresentationTheory.Character`:
- `BaerPushout.ofExt_ι`, `BaerPushout.σ_ofExt`, `BaerPushout.splitAtiyahHom_comp_inv`, `BaerPushout.splitAtiyahInv_comp_hom`: pushout exactness and `SplitAtiyah` trivialization.
- `isAtiyahCocycle_liftDiffCocycle`, `existsUnique_cocycle_of_isAtiyahLift`, `isAtiyahLift_twistAtiyahLift`, `isTwistedAtiyahLift_liftPushout`, `existsUnique_cocycle_of_isTwistedAtiyahLift`, `isTwistedAtiyahLift_twistAtiyahLift`: `1`-cocycle torsor classification of untwisted and `λ`-twisted Atiyah lifts.
- `SplitAtiyah.isTwistedTDORep_toEnd`, `SplitAtiyah.not_isTwistedTDORep_zero`, `SplitAtiyah.exists_isTwistedTDORep_and_not`, `BaerPushout.isTwistedTDORep_tdoRepOfTwisted`, `lie_comp_apply_of_isTwistedTDORep`, `commute_enveloping_lift_center`, `enveloping_lift_center_mem_centralizer_range`, `enveloping_lift_sub_algebraMap_eq_zero`, `centralKernelIdeal_le_ker_enveloping_lift`, `existsUnique_twistedTDOCentralReductionHom`: twisted TDO identities, pushout equivalence, center commutation, and unique descent to central reductions `PaperLib.Algebra.CentralReduction χ`.

**Literature-linked results**

- *theorem, close match* — Trivialization of Baer pushouts on the split Atiyah algebroid, 1-cocycle torsor classification of untwisted and λ-twisted Atiyah momentum lifts, pushout induction of TDO representations, and universal central-reduction factorization. (10 declarations; Beilinson & Bernstein 1993; Hotta, Takeuchi & Tanisaki 2008)

**Sources**: [Beilinson & Bernstein 1993](https://doi.org/10.1090/advsov/016.1/01), *A proof of Jantzen conjectures*; [Hotta, Takeuchi & Tanisaki 2008](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Atiyah 1957](https://doi.org/10.1090/s0002-9947-1957-0086359-5), *Complex Analytic Connections in Fibre Bundles*; [Rinehart 1963](https://doi.org/10.1090/s0002-9947-1963-0154906-3), *Differential Forms on General Commutative Algebras*


### Spectral Theory of Conjugation-Invariant Cayley Matrices and Integral Cayley Sets

`PaperLib.RepresentationTheory.Character.CayleySpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/CayleySpectrum.lean) · 29 public theorems · 4 definitions · 1,143 lines

Flags: 1 formalization caveat

This module develops the representation-theoretic spectral decomposition of conjugation-invariant Cayley color digraph adjacency matrices `TauCeti.rightWalkMatrix α` on finite groups (the Foster–Kriloff / Schulman / Babai theorem), complex-conjugate closure of irreducible characters, the bridge to `Digraph.cayley`, algebraic integrality of integer-weighted Cayley eigenvalues, cyclotomic Galois power-map actions on finite-order elements, and **Godsil–Spiga's theorem** characterizing integral normal simple Cayley graphs via `Subgroup.booleanClosure`, all proved under standard Lean axioms.

**Main definitions**

- `PaperLib.CayleySpectrum.cayleyColorEigenvalue`: normalized Fourier–character eigenvalue $\lambda_i(\alpha) = \frac{1}{\chi_i(1)} \sum_{x \in G} \alpha(x)\,\chi_i(x)$ attached to a weight function $\alpha : G \to \mathbb{C}$ and irreducible character index $i$.

**Main results**

- `PaperLib.Representation.isIrreducible_dual`, `PaperLib.CayleySpectrum.exists_irreducibleCharacter_eq_star`: irreducibility of the contragredient dual representation and complex-conjugate closure of complex irreducible characters.
- `PaperLib.CayleySpectrum.rightWalkMatrix_monoidAlgebra_mul`, `PaperLib.CayleySpectrum.rightWalkMatrix_of_isConjInvariant_eq_sum_idempotent`, `PaperLib.CayleySpectrum.orthogonal_idempotents_rightWalkMatrix`, `PaperLib.CayleySpectrum.charpoly_rightWalkMatrix_of_isConjInvariant`, `PaperLib.CayleySpectrum.roots_charpoly_rightWalkMatrix_of_isConjInvariant`, `PaperLib.CayleySpectrum.mem_roots_charpoly_rightWalkMatrix_iff_of_isConjInvariant`, `PaperLib.CayleySpectrum.spectrum_rightWalkMatrix_of_isConjInvariant`, `PaperLib.Digraph.adjMatrix_cayley_eq_rightWalkMatrix_of_isConjInvariant`: idempotent diagonalization and exact characteristic polynomial $\prod_i (X - \lambda_i(\alpha))^{d_i^2}$ of conjugation-invariant Cayley color matrices and normal Cayley digraphs.
- `PaperLib.Matrix.isIntegral_of_mem_roots_charpoly_intMatrix`, `PaperLib.CayleySpectrum.isIntegral_cayleyColorEigenvalue_of_range_int`, `PaperLib.CayleySpectrum.exists_coprime_card_modEq_orderOf`, `PaperLib.IsPrimitiveRoot.exists_algEquiv_cyclotomic_char_pow`: algebraic integrality of integer-matrix roots and integer-weighted Cayley eigenvalues, plus cyclotomic Galois power-map lifting.
- `PaperLib.CayleySpectrum.isIntegral_cayleyColorEigenvalue_iff_mem_booleanClosure`, `PaperLib.CayleySpectrum.isIntegral_rightWalkMatrix_indicator_iff_mem_booleanClosure`, `PaperLib.Digraph.isIntegral_cayley_iff_mem_booleanClosure`: **Godsil–Spiga's theorem** asserting that for any conjugation-invariant subset $S \subseteq G$, all eigenvalues of the Cayley matrix are integers if and only if $S \in \mathrm{Subgroup.booleanClosure}\,G$.
- `PaperLib.DihedralGroup.isIntegral_cayley_r_one_three`, `PaperLib.Digraph.not_isIntegral_cayley_multiplicative_zmod_five`: positive non-abelian example in `DihedralGroup 3` and negative example in `Multiplicative (ZMod 5)`.

**Literature-linked results**

- *theorem, exact match* — Babai's character-polynomial factorization for normal Cayley matrices, algebraic integrality of integer-weighted eigenvalues, and the Bridges-Mena / Alperin-Peterson / Godsil-Spiga integrality criterion via subgroup Boolean closure. (11 declarations; Babai 1979; Bridges & Mena 1982; Alperin & Peterson 2012; Ahmady, Bell & Mohar 2014)

**Sources**: [Babai 1979](https://doi.org/10.1016/0095-8956(79)90079-0), *Spectra of Cayley graphs*; [Bridges & Mena 1982](https://doi.org/10.1016/0097-3165(82)90026-7), *Rational G-matrices with rational eigenvalues*; [Alperin & Peterson 2012](https://doi.org/10.37236/2053), *Integral Sets and Cayley Graphs of Finite Groups*; [Ahmady, Bell & Mohar 2014](https://doi.org/10.1137/130925487), *Integral Cayley Graphs and Groups*; [Godsil & Spiga 2025](https://doi.org/10.1007/s10801-025-01433-3), *Integral normal Cayley graphs*; [Liu & Zhou 2022](https://doi.org/10.37236/8569), *Eigenvalues of Cayley Graphs*


### The Character Center over Integral Domains, Schur's Index Divisibility, and Itô's Theorem

`PaperLib.RepresentationTheory.Character.Center` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/Center.lean) · 32 public theorems · 3 definitions · 803 lines

Building directly on `PaperLib.RepresentationTheory.CharacterTable.Center` (`Representation.scalarCenter`, `FDRep.scalarCenter`, `Representation.scalarCenterHom`), this module extends the theory of the scalar center $Z(\rho)$ to integral domains and proves Schur's central index divisibility theorem and Itô's abelian normal subgroup degree theorem:

1. **Central quotients and faithful Schur center equality**: $[G, Z(\rho)] \le \ker(\rho)$, $Z(\rho) / \ker(\rho) \le Z(G / \ker(\rho))$, $Z(\rho) \le Z(G)$ when $\rho$ is faithful, and $Z(\rho) = Z(G)$ when $\rho$ is faithful and finite-dimensional irreducible over an algebraically closed field.
2. **Integral-domain scalar character homomorphism and cyclic central quotients**: when $V$ is a nontrivial torsion-free module over an integral domain $R$, each $g \in Z(\rho)$ acts by a unique unit $\omega_\rho(g) \in R^\times$, defining $\omega_\rho : Z(\rho) \to R^\times$ (`Representation.domainScalarCenterHom`) with kernel $\ker(\rho) \cap Z(\rho)$ and an injective quotient homomorphism $Z(\rho) / \ker(\rho) \hookrightarrow R^\times$ (`Representation.quotientScalarCenterHom`). Embedding $R$ into its fraction field proves that $Z(\rho) / \ker(\rho)$ is cyclic whenever finite; consequently, any finite group admitting a faithful irreducible representation over an algebraically closed field has cyclic center, ruling out faithful irreducible representations of the Klein four-group $C_2 \times C_2$.
3. **Complex character center locus and unit-norm determinants**: the character center locus `Representation.charCenterSet` $\{g \in G \mid \|\chi(g)\| = \|\chi(1)\|\}$ agrees unconditionally with $Z(\rho)$ on torsion groups, and $\|\det(\rho(g))\| = 1$ on elements of finite order.
4. **Schur's central index divisibility and Itô's abelian normal subgroup degree theorem**: over an algebraically closed field $k$ of characteristic zero and a finite group $G$, every finite-dimensional irreducible representation $(\rho, V)$ satisfies $\dim_k V \mid [G : Z]$ for every central subgroup $Z \le Z(G)$, $\dim_k V \mid [G : Z(\rho)]$, and (Itô, 1951) $\dim_k V \mid [G : A]$ for every abelian normal subgroup $A \trianglelefteq G$, witnessed on `DihedralGroup 4` and its cyclic rotation subgroup of index $2$.

**Main declarations**

- `Representation.charCenterSet`: the complex character center locus $\{g \in G \mid \|\chi(g)\| = \|\chi(1)\|\}$.
- `Representation.commutator_top_scalarCenter_le_ker`, `Representation.map_mk_scalarCenter_le_center`, `Representation.scalarCenter_le_center_of_ker_eq_bot`, `Representation.scalarCenter_eq_center_of_ker_eq_bot`: commutator and quotient centrality and Schur's faithful center equality.
- `Representation.existsUnique_unit_apply_eq_smul`, `Representation.domainScalarCenterHom`, `Representation.ker_domainScalarCenterHom`, `Representation.quotientScalarCenterHom`, `Representation.quotientScalarCenterHom_injective`, `Representation.isCyclic_quotient_scalarCenter`: integral-domain scalar character homomorphism, injective quotient descent, and cyclicity of finite central quotients.
- `Representation.isCyclic_center_of_faithful_isIrreducible`, `Representation.not_exists_faithful_isIrreducible_kleinFour`: cyclic center obstruction and negative witness on `Multiplicative (ZMod 2 × ZMod 2)`.
- `Representation.coe_scalarCenter_eq_charCenterSet`, `Representation.mem_scalarCenter_iff_norm_char_eq_char_one`, `Representation.scalarCenter_eq_of_char_eq`, `Representation.norm_det_apply_eq_one`: complex character center characterization and unit-norm determinant identity.
- `Representation.finrank_dvd_index_of_le_center`, `Representation.finrank_dvd_index_center`, `Representation.finrank_dvd_index_scalarCenter`, `FDRep.finrank_dvd_index_of_le_center`, `FDRep.finrank_dvd_index_center`, `FDRep.finrank_dvd_index_scalarCenter`: Schur's central index divisibility theorem.
- `FDRep.finrank_dvd_index_of_normal_of_isMulCommutative`, `Representation.finrank_dvd_index_of_normal_of_isMulCommutative`, `FDRep.finrank_dihedralFourTwoDim_dvd_index_rotations`, `FDRep.exists_mem_and_exists_not_mem_scalarCenter_dihedralFour`: Itô's theorem and concrete $D_4$ witnesses.

**Literature-linked results**

- *theorem, exact match* — Identification of scalar center with the character center Z(χ), Schur's theorem χ(1) ∣ [G : Z(χ)] ∣ [G : Z(G)], and Itô's (1951) theorem that χ(1) ∣ [G : A] for every abelian normal subgroup A ⊴ G. (10 declarations; Isaacs 1976; Itô 1951; Serre 1977)

**Sources**: [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [Itô 1951](https://doi.org/10.1017/s0027763000012162), *On the Degrees of Irreducible Representations of a Finite Group*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Huppert 1998](https://doi.org/10.1515/9783110809237), *Character Theory of Finite Groups*


### Conjugate Transport, Character Centers, Determinant Characters, and Clifford Decomposition

`PaperLib.RepresentationTheory.Character.CenterInductionInterop.MackeyConjugateDeterminantBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/CenterInductionInterop/MackeyConjugateDeterminantBridge.lean) · 29 public theorems · 2 definitions · 911 lines

This module bridges conjugate induction and restriction (`TauCeti.conjRep`, `TauCeti.conjFDRep`, `TauCeti.conjNormalRep`, `TauCeti.conjNormalFDRep`, and `FDRep.cliffordSum`) with character centers (`Representation.charCenterSet`), scalar centers (`Representation.scalarCenter`), and determinant characters (`Representation.detChar` and `FDRep.detChar`). All results are proved under standard Lean axioms.

**Main declarations**

- ### Conjugate transport of characters and kernels
- `RepresentationTheory.PeterWeylCharInterop.conjRep_character_eq_conj`
- `RepresentationTheory.PeterWeylCharInterop.conjRep_character_apply_symm`
- `RepresentationTheory.PeterWeylCharInterop.conjFDRep_character_eq_conj`
- `RepresentationTheory.PeterWeylCharInterop.conjNormalRep_character_eq`
- `RepresentationTheory.PeterWeylCharInterop.conjNormalFDRep_character_eq`
- `RepresentationTheory.PeterWeylCharInterop.conjRep_ker_eq`
- `RepresentationTheory.PeterWeylCharInterop.conjNormalRep_ker_eq`
- ### Conjugate transport of character centers and scalar centers
- `RepresentationTheory.PeterWeylCharInterop.conjRep_charCenterSet_eq`
- `RepresentationTheory.PeterWeylCharInterop.mem_conjRep_charCenterSet_iff`
- `RepresentationTheory.PeterWeylCharInterop.coe_conjRep_charCenterSet_eq`
- `RepresentationTheory.PeterWeylCharInterop.conjNormalRep_charCenterSet_eq`
- `RepresentationTheory.PeterWeylCharInterop.conjRep_scalarCenter_eq`
- `RepresentationTheory.PeterWeylCharInterop.conjNormalRep_scalarCenter_eq`
- ### Conjugate transport of determinant characters and functoriality
- `RepresentationTheory.PeterWeylCharInterop.conjRep_detChar_eq`
- `RepresentationTheory.PeterWeylCharInterop.conjRep_detChar_apply`
- `RepresentationTheory.PeterWeylCharInterop.conjFDRep_detChar_eq`
- `RepresentationTheory.PeterWeylCharInterop.conjNormalRep_detChar_eq`
- `RepresentationTheory.PeterWeylCharInterop.conjNormalFDRep_detChar_eq`
- `RepresentationTheory.PeterWeylCharInterop.detChar_conjRep_eq_of_isIso`
- ### Character center characterization for torsion and unitary representations
- `RepresentationTheory.PeterWeylCharInterop.charCenter_mem_iff_abs_char_eq_dim`
- `RepresentationTheory.PeterWeylCharInterop.charCenter_mem_iff_abs_char_eq_dim_of_finite`
- `RepresentationTheory.PeterWeylCharInterop.unitary_charCenter_mem_iff_norm_char_eq_dim`
- `RepresentationTheory.PeterWeylCharInterop.unitary_coe_scalarCenter_eq_charCenterSet`
- ### Clifford restriction into conjugate-isotypic components
- `RepresentationTheory.PeterWeylCharInterop.clifford_iSup_conjSubrepIsotypicComponent_eq_top`
- `RepresentationTheory.PeterWeylCharInterop.clifford_iSupIndep_conjSubrepIsotypicComponent`
- `RepresentationTheory.PeterWeylCharInterop.clifford_isInternal_conjSubrepIsotypicComponent`
- `RepresentationTheory.PeterWeylCharInterop.clifford_restrict_character_eq`
- `RepresentationTheory.PeterWeylCharInterop.clifford_restrict_detChar_eq`
- ### Non-vacuity witness
- `RepresentationTheory.PeterWeylCharInterop.exists_conjRep_dihedral_witness`

**Literature-linked results**

- *theorem, exact match* — Conjugate transport of characters, kernels, and determinant characters, character-center equivalence, and Clifford's (1937) internal direct-sum decomposition into conjugate isotypic components. (11 declarations; Clifford 1937; Mackey 1951; Isaacs 1976)

**Sources**: [Clifford 1937](https://doi.org/10.2307/1968599), *Representations Induced in an Invariant Subgroup*; [Mackey 1951](https://doi.org/10.2307/2372309), *On Induced Representations of Groups*; [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*


### Fuchsian Elliptic Order Preservation, Topological Density, and $\mathrm{SE}(2)$ Witnesses

`PaperLib.RepresentationTheory.Character.CharacterVariety.FuchsianDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/CharacterVariety/FuchsianDensity.lean) · 72 public theorems · 13 definitions · 1,009 lines

This module develops modular elliptic-order preservation, cyclic $\mathbb{Z}/m_j\mathbb{Z}$ branch homomorphisms, and topological $G$-density and finite-index $H$-density for representations $\rho : \Gamma(\sigma) \to G$ of cocompact Fuchsian groups `PaperLib.FuchsianSignature.CocompactGroup` into topological groups. For preconnected topological groups $G$, finite-index pushforwards of dense homomorphisms remain dense (`PaperLib.MonoidHom.dense_map_of_finiteIndex_of_dense_range`), so $H$-density and $G$-density coincide (`PaperLib.FuchsianSignature.isHDense_iff_isGDense_of_preconnectedSpace`). We equip `AffineSemidirectGroup H V` with the product topology and topological group structure, and construct separating witnesses on $\mathrm{SE}(2) = S^1 \ltimes \mathbb{C}$, $\mathrm{SE}(2) \times \{\pm 1\}$, and $S^1$ for $(3; [2, 2])$ and $(2; [2])$. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.FuchsianSignature.PreservesEllipticOrders`, `PaperLib.FuchsianSignature.branchZModHom`: elliptic order preservation and cyclic $\mathbb{Z}/m_j\mathbb{Z}$ branch homomorphisms for $\rho : \Gamma(\sigma) \to G$.
- `PaperLib.FuchsianSignature.IsGDense`, `PaperLib.FuchsianSignature.IsHDense`: topological $G$-density and finite-index $H$-density predicates for Fuchsian representations.
- `PaperLib.AffineSemidirectGroup.equivProd`, `PaperLib.AffineSemidirectGroup.instTopologicalSpace`, `PaperLib.AffineSemidirectGroup.homeomorphProd`, `PaperLib.AffineSemidirectGroup.instIsTopologicalGroup`, `PaperLib.AffineSemidirectGroup.leviHom`, `PaperLib.AffineSemidirectGroup.fstHom`: product homeomorphism, topological group structure, and canonical Levi section and retraction on $H \ltimes V$.
- `PaperLib.FuchsianSignature.disconnectedSe2Vector`, `PaperLib.FuchsianSignature.disconnectedSe2Hom`, `PaperLib.FuchsianSignature.se2Hom`, `PaperLib.FuchsianSignature.se2PureRotHom`, `PaperLib.FuchsianSignature.circleSqRotHom`: explicit $(3; [2, 2])$ homomorphisms into $\mathrm{SE}(2) \times \{\pm 1\}$, $\mathrm{SE}(2)$, and $S^1$.

**Main results**

- `PaperLib.FuchsianSignature.injective_branchZModHom_iff`, `PaperLib.FuchsianSignature.preservesEllipticOrders_iff_injective_branchZModHom`, `PaperLib.FuchsianSignature.PreservesEllipticOrders.comp_of_disjoint_ker`, `PaperLib.FuchsianSignature.not_preservesEllipticOrders_of_commGroup_of_length_eq_one`: injectivity criteria, kernel-disjoint pushforward permanence, and single-branch commutative obstruction for elliptic order preservation.
- `PaperLib.MonoidHom.dense_map_of_finiteIndex_of_dense_range`, `PaperLib.FuchsianSignature.IsHDense.isGDense`, `PaperLib.FuchsianSignature.IsGDense.comp_of_surjective`, `PaperLib.FuchsianSignature.IsHDense.comp_of_surjective`, `PaperLib.FuchsianSignature.isHDense_iff_isGDense_of_preconnectedSpace`: finite-index density in preconnected topological groups, continuous surjective pushforward, and preconnected equivalence of $H$-density and $G$-density.
- `PaperLib.AffineSemidirectGroup.continuous_mk`, `PaperLib.AffineSemidirectGroup.continuous_levi`, `PaperLib.AffineSemidirectGroup.continuous_rad`, `PaperLib.AffineSemidirectGroup.exists_mul_ne_mul_circle_complex`: continuity criteria on $H \ltimes V$ and non-commutativity of $\mathrm{SE}(2) = S^1 \ltimes \mathbb{C}$.
- `PaperLib.FuchsianSignature.isGDense_disconnectedSe2Hom`, `PaperLib.FuchsianSignature.not_isHDense_disconnectedSe2Hom`, `PaperLib.FuchsianSignature.isGDense_se2Hom`, `PaperLib.FuchsianSignature.isHDense_se2Hom`, `PaperLib.FuchsianSignature.preservesEllipticOrders_se2PureRotHom`, `PaperLib.FuchsianSignature.not_isGDense_se2PureRotHom`, `PaperLib.FuchsianSignature.dense_range_circleSqRotHom`, `PaperLib.FuchsianSignature.not_preservesEllipticOrders_circleSqRotHom`, `PaperLib.FuchsianSignature.not_preservesEllipticOrders_two_two_of_commGroup`: separation of `IsHDense`, `IsGDense`, `PreservesEllipticOrders`, and dense range on $(3; [2, 2])$, together with the commutative obstruction on $(2; [2])$.

**Sources**: [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of Mathematics. General Topology. Part 1*; Lyndon & Schupp 1977, *Combinatorial Group Theory*


### Class-Function Convolution Algebras, Linear-Character Duality, and Normal Subgroup Reconstruction

`PaperLib.RepresentationTheory.Character.Convolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/Convolution.lean) · 60 public theorems · 8 definitions · 960 lines

Flags: 1 formalization caveat

This module formalizes the commutative convolution algebra on class functions of a finite group, its canonical `k`-algebra isomorphism with the center $Z(k[G])$ of the group algebra, Fourier diagonalization of irreducible characters and normalized character idempotents, the bijection between multiplicative linear characters and degree-one irreducible characters with the commutator index formula, and normal-subgroup and commutator reconstruction from the complex character table:

1. **Class-function convolution and center isomorphism**: group convolution `ClassFunction.conv` with unit `convOne = classIndicator 1`, central synthesis `toCenter`, canonical convolution algebra instances on `WithConv (ClassFunction k G)`, and `TauCeti.centerAlgEquivWithConv : Z(k[G]) ≃ₐ[k] WithConv (ClassFunction k G)`.
2. **Fourier character convolution and orthogonal idempotents**: $\chi_\rho \star \chi_\sigma = \delta_{[\rho], [\sigma]} (|G| / \chi_\rho(1)) \chi_\rho$ and orthogonal idempotents `charIdempotent ρ` summing across `irreducibleRepresentation k` to `convOne`.
3. **Degree-one characters and abelianization index**: `linearCharEquivDegreeOneIndex`, `linearCharEquivDegreeOneIrreducible`, `#\{i \mid d_i = 1\} = |G / [G, G]| = [G : [G, G]]`, and the four-way commutativity equivalence `isMulCommutative_tfae`.
4. **Normal subgroup and commutator reconstruction**: complex character kernels `irreducibleCharKer G i`, normal reconstruction `normal_eq_iInf_irreducibleCharKer`, simplicity criterion `isSimpleGroup_iff_forall_irreducibleCharKer_eq_bot`, commutator formula `commutator_eq_iInf_irreducibleCharKer_degree_one`, and $S_3$ `[Nontrivial]` witnesses.

**Main declarations**

- `TauCeti.ClassFunction.convOne`, `TauCeti.ClassFunction.toCenter`, `TauCeti.ClassFunction.conv`, `TauCeti.ClassFunction.instCommSemiringWithConv`, `TauCeti.ClassFunction.instAlgebraWithConv`, `TauCeti.ClassFunction.instCommRingWithConv`, `TauCeti.centerAlgEquivWithConv`: convolution algebra on `WithConv (ClassFunction k G)` and isomorphism with $Z(k[G])$.
- `TauCeti.ClassFunction.charIdempotent`, `TauCeti.ClassFunction.conv_ofCharacter_ofCharacter`, `TauCeti.ClassFunction.conv_charIdempotent_charIdempotent`, `TauCeti.ClassFunction.sum_charIdempotent_irreducibleRepresentation`: Fourier convolution and idempotent resolution of `convOne`.
- `TauCeti.linearCharEquivDegreeOneIndex`, `TauCeti.linearCharEquivDegreeOneIrreducible`, `TauCeti.card_degreeOneIndex_eq_card_abelianization`, `TauCeti.card_degreeOneIndex_eq_commutator_index`, `TauCeti.isMulCommutative_tfae`: linear-character bijections, commutator-index count, and four-way commutativity `TFAE`.
- `TauCeti.irreducibleCharKer`, `TauCeti.normal_eq_iInf_irreducibleCharKer`, `TauCeti.isSimpleGroup_iff_forall_irreducibleCharKer_eq_bot`, `TauCeti.commutator_eq_iInf_irreducibleCharKer_degree_one`, `TauCeti.card_degreeOneIndex_perm_fin_three`, `TauCeti.exists_characterDegree_gt_one_perm_fin_three`: character kernels, normal and commutator reconstruction, simplicity criterion, and $S_3$ witnesses.

**Literature-linked results**

- *theorem, exact match* — Commutative algebra isomorphism between class-function convolution and Z(k[G]), abelianity TFAE, reconstruction of every normal subgroup as an intersection of irreducible character kernels, simplicity criterion, and [G, G] = ⋂_{χ(1)=1} ker χ. (7 declarations; Serre 1977; Isaacs 1976; James & Liebeck 2001)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [James & Liebeck 2001](https://doi.org/10.1017/cbo9780511814532), *Representations and Characters of Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*


### Determinant Characters Over Commutative Rings and Commutator Obstructions

`PaperLib.RepresentationTheory.Character.Determinant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/Determinant.lean) · 49 public theorems · 6 definitions · 773 lines

This module develops the multiplicative determinant character of a linear representation over an arbitrary commutative ring, together with its functoriality, exactness on finite free modules, contragredient dual, character twist, and tensor-product formulas, top exterior power identification, degree-`2` Adams trace formula, and commutator subgroup obstructions:

1. **Determinant endomorphism and linear character** (`\label{def:det_char}`):
- `Representation.detEnd`: the multiplicative monoid homomorphism `G →* R` sending `g` to `LinearMap.det (ρ g)` for any representation `ρ : Representation R G M` of a monoid `G` over a commutative ring `R`.
- `Representation.detChar` and `Representation.detRep`: when `G` is a group, the determinant linear character `G →* Rˣ` and its rank-one determinant line representation `Representation.ofLinearCharacter ρ.detChar : Representation R G R`.
- `FDRep.detChar` and `FDRep.detFDRep`: bundled counterparts on `FDRep R G`.
2. **Functoriality, exactness, duals, twists, and tensor products** (`\label{thm:det_char_calculus}` (i)–(iii)):
- Isomorphism invariance (`Representation.detEnd_eq_of_equiv`, `Representation.detChar_eq_of_equiv`, `FDRep.detChar_eq_of_iso`), pullback along homomorphisms (`Representation.detEnd_comp`, `Representation.detChar_comp`), triviality (`Representation.detEnd_trivial`, `Representation.detChar_trivial`), and rank-one recovery (`Representation.detEnd_ofLinearCharacter`, `Representation.detChar_ofLinearCharacter`).
- Multiplicativity across direct products (`Representation.detEnd_prod`, `Representation.detChar_prod`) and short exact sequences `0 → M₁ → M₂ → M₃ → 0` with finite free outer modules (`Representation.detEnd_eq_mul_of_exact`, `Representation.detChar_eq_mul_of_exact`, and `Subrepresentation.detChar_mul_quotient` over fields).
- Contragredient dual (`Representation.detChar_dual`), character twist (`Representation.detEnd_charTwist`, `Representation.detChar_charTwist`), and tensor product (`Representation.detEnd_tprod`, `Representation.detChar_tprod`) on finite free modules.
3. **Top exterior power equivalence and degree-`2` Adams trace formula** (`\label{thm:det_char_calculus}` (iv)):
- `Representation.exteriorPowerTopEquivDetRep`: explicit `R[G]`-equivariant linear equivalence between `ρ.exteriorPower m` and `ρ.detRep` induced by a `Fin m`-indexed `R`-basis `b` of `M`.
- `Representation.char_exteriorPower_finrank`: over a field `k`, the character of the top exterior power `⋀^(finrank k V) ρ` equals `g ↦ (ρ.detChar g : k)`.
- `Representation.coe_detChar_eq_of_finrank_eq_two`: when `finrank k V = 2` and `(2 : k) ≠ 0`, `(ρ.detChar g : k) = (ρ.character g ^ 2 - ρ.character (g ^ 2)) / 2`.
4. **Commutator subgroup obstruction, regular parity sign, and nontrivial witnesses** (`\label{thm:det_char_calculus}` (v)):
- `Representation.commutator_le_ker_detChar` and `Representation.detChar_eq_one_of_isPerfect`: vanishing of `ρ.detChar` on `commutator G`, and triviality on every perfect group.
- `Representation.detChar_leftRegular`: identification of `(leftRegular k G).detChar` with the permutation sign character `(TauCeti.signLinearCharacter k G).comp (MulAction.toPermHom G G)`.
- `Representation.detChar_leftRegular_zmod_two_ne_one` and `Representation.detChar_alternatingGroup_fin_five_eq_one`: `[Nontrivial]` separation witnesses contrasting `Multiplicative (ZMod 2)` over `ℚ` against `alternatingGroup (Fin 5)`.

**Main declarations**

- `Representation.detEnd`, `Representation.detChar`, `Representation.detRep`
- `FDRep.detChar`, `FDRep.detFDRep`
- `Representation.detEnd_eq_of_equiv`, `Representation.detChar_eq_of_equiv`, `FDRep.detChar_eq_of_iso`
- `Representation.detChar_comp`, `Representation.detChar_trivial`, `Representation.detChar_ofLinearCharacter`
- `Representation.detChar_prod`, `Representation.detEnd_eq_mul_of_exact`, `Representation.detChar_eq_mul_of_exact`, `Subrepresentation.detChar_mul_quotient`
- `Representation.detChar_dual`, `Representation.detChar_charTwist`, `Representation.detChar_tprod`
- `Representation.exteriorPowerTopEquivDetRep`, `Representation.char_exteriorPower_finrank`, `Representation.coe_detChar_eq_of_finrank_eq_two`
- `Representation.commutator_le_ker_detChar`, `Representation.detChar_eq_one_of_isPerfect`, `Representation.detChar_leftRegular`, `Representation.detChar_leftRegular_zmod_two_ne_one`, `Representation.detChar_alternatingGroup_fin_five_eq_one`

**Literature-linked results**

- *theorem, exact match* — Dual and tensor-product determinant formulas, top exterior power character, degree-2 identity det(g) = (χ(g)² - χ(g²))/2, vanishing on [G, G] and perfect groups (e.g. A₅), and sign character of the left regular representation. (8 declarations; Isaacs 1976; Serre 1977; Fulton & Harris 2004)

**Sources**: [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Short Exact Sequences, Invariant Filtrations, Regular Characters, and Modular Non-Determination

`PaperLib.RepresentationTheory.Character.Filtration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/Filtration.lean) · 44 public theorems · 5 definitions · 684 lines

This module develops four foundational aspects of trace characters for finite-dimensional linear representations of monoids and groups over fields:

1. **Short exact sequences of representations and `FDRep` objects (`Representation.char_eq_add_of_exact`, `FDRep.char_eq_add_of_shortExact`)**: additivity of trace characters $\chi_{\rho_V} = \chi_{\rho_U} + \chi_{\rho_W}$ across $G$-equivariant short exact sequences $0 \to U \to V \to W \to 0$ over any field $k$ and monoid $G$, in both the unbundled `Representation` setting and the abelian category `FDRep k G`.
2. **Subrepresentations, quotients, and inclusion–exclusion (`Subrepresentation.quotientMk`, `Subrepresentation.char_add_char_quotient`, `Subrepresentation.char_sup_add_char_inf`)**: the bundled $G$-equivariant quotient projection $V \twoheadrightarrow V / U$, character additivity $\chi_{\rho|_U} + \chi_{\rho_{V / U}} = \chi_\rho$, and subrepresentation character inclusion–exclusion $\chi_{\rho|_{U_1 \sqcup U_2}} + \chi_{\rho|_{U_1 \sqcap U_2}} = \chi_{\rho|_{U_1}} + \chi_{\rho|_{U_2}}$.
3. **Pulled-back subrepresentations, subquotients, and finite invariant filtrations (`Subrepresentation.inclusion`, `Subrepresentation.ofLe`, `Subrepresentation.subquotient`, `Subrepresentation.char_eq_sum_subquotient`)**: for any ascending filtration $0 = F_0 \le F_1 \le \dots \le F_n = V$ of $G$-subrepresentations, the character decomposes as $\chi_\rho = \sum_{i = 0}^{n - 1} \chi_{F_{i + 1} / F_i}$.
4. **Regular character formula, pairing dimension recovery, Fourier expansion, and modular non-determination (`Representation.char_leftRegular`, `TauCeti.ClassFunction.characterPairing_leftRegular`, `Representation.char_leftRegular_eq_sum_irreducibleCharacter`, `Representation.zmodShearRep`, `Representation.isEmpty_equiv_zmodShearRep_trivial`, `Representation.char_trivial_fin_prime_eq_zero`)**: exact evaluation $\chi_{\mathrm{reg}}(g) = |G|\,\delta_{g, 1}$, character pairing $\langle \chi_{\mathrm{reg}}, \chi_\sigma \rangle_G = \dim_k W$, expansion $\chi_{\mathrm{reg}} = \sum_i d_i\,\chi_i$ over algebraically closed fields with $|G| \in k^\times$, and explicit characteristic-$p$ counterexamples on $C_p = \mathrm{Multiplicative}(\mathbb{Z}/p\mathbb{Z})$ showing that characters neither distinguish non-isomorphic representations nor detect nonzero dimension in modular characteristic.

**Main declarations**

- `Representation.char_apply_eq_add_of_exact`, `Representation.char_eq_add_of_exact`: character additivity along exact pairs of intertwining maps.
- `FDRep.char_apply_eq_add_of_shortExact`, `FDRep.char_eq_add_of_shortExact`: character additivity on short exact `ShortComplex (FDRep k G)` sequences.
- `Subrepresentation.quotientMk`, `Subrepresentation.char_apply_add_char_quotient`, `Subrepresentation.char_add_char_quotient`: bundled quotient intertwiner and quotient character additivity.
- `Subrepresentation.inclusion`, `Subrepresentation.char_apply_sup_add_char_inf`, `Subrepresentation.char_sup_add_char_inf`: inclusion intertwiner and lattice inclusion–exclusion for subrepresentation characters.
- `Subrepresentation.ofLe`, `Subrepresentation.subquotient`, `Subrepresentation.char_subquotient`, `Subrepresentation.char_apply_eq_sum_subquotient`, `Subrepresentation.char_eq_sum_subquotient`: pulled-back subrepresentations, successive subquotients, and finite invariant filtration character sums.
- `Representation.char_leftRegular`, `TauCeti.ClassFunction.characterPairing_leftRegular`, `TauCeti.ClassFunction.ofCharacter_leftRegular_eq_sum`, `Representation.char_leftRegular_apply_eq_sum_irreducibleCharacter`, `Representation.char_leftRegular_eq_sum_irreducibleCharacter`: regular representation character formula, dimension-recovering character pairing, and Fourier expansion in irreducible characters.
- `Representation.zmodShearRep`, `Representation.char_zmodShearRep_eq_char_trivial`, `Representation.finrank_invariants_zmodShearRep`, `Representation.finrank_invariants_trivial_prod`, `Representation.isEmpty_equiv_zmodShearRep_trivial`, `Representation.char_trivial_fin_prime_eq_zero`, `Representation.isEmpty_equiv_trivial_fin_prime_fin_zero`, `Representation.char_zmodShearRep_zmodTwo`, `Representation.char_trivial_fin_two_zmodTwo_eq_zero`: modular characteristic-$p$ failure of character determination and concrete `ZMod 2` witnesses.

**Literature-linked results**

- *theorem, exact match* — Trace-character additivity on short exact sequences, decomposition χ_reg = ∑ χ_i(1) χ_i, and modular non-determination: the unipotent shear representation shares the trivial trace character over 𝔽_p without being isomorphic to the trivial representation. (6 declarations; Serre 1977; Curtis & Reiner 1981; James & Liebeck 2001)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [James & Liebeck 2001](https://doi.org/10.1017/cbo9780511814532), *Representations and Characters of Groups*


### Frobenius Reciprocity Multiplicities and Cyclic Induction Linear Systems

`PaperLib.RepresentationTheory.Character.FrobeniusReciprocityMultiplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/FrobeniusReciprocityMultiplicity.lean) · 24 public theorems · 3 definitions · 630 lines

This module develops the restriction--induction multiplicity matrix `Subgroup.indResMultiplicity` relating the irreducible characters of a finite group `G` and a subgroup `H ≤ G`, together with character orthogonality relations, uniqueness of character decompositions, degree identities for induced characters, and solvability of the rational linear system expressing nontrivial simple characters in terms of characters induced from cyclic subgroups.

**Main definitions**

- `Representation.charMultiplicity`: normalized character inner product `⟨f, χ^i⟩_G` of a function `f : G → k` with the `i`-th irreducible character of `G`.
- `FDRep.irredMultiplicity`: multiplicity `dim_k Hom_G(V, ρ_i)` of the `i`-th irreducible representation in a finite-dimensional representation `V`.
- `Subgroup.indResMultiplicity`: multiplicity `r_{ν, i}` of the `ν`-th irreducible character of `H` in the restriction `Res_H^G χ^i` (equivalently, of `χ^i` in `Ind_H^G ψ_ν`).

**Main results**

- `FDRep.character_eq_sum_irredMultiplicity` and `FDRep.irredMultiplicity_cast_eq_charMultiplicity`: decomposition of any finite-dimensional representation character into irreducible characters.
- `Representation.sum_irreducibleCharacter_mul_inv` and `Representation.sum_irreducibleCharacter_conjClass`: first and second orthogonality relations.
- `Subgroup.res_irreducibleCharacter_eq_sum`, `Subgroup.indResMultiplicity_eq_irredMultiplicity_ind`, and `Subgroup.indClassFun_irreducibleCharacter_eq_sum`: restriction and induction decompositions with equal nonnegative integer multiplicity matrix `r_{ν, i}` (Frobenius reciprocity).
- `Subgroup.sum_indResMultiplicity_mul_characterDegree`: degree identity `∑ ν, r_{j, ν} * f_ν = H.index * ψ_j(1)`.
- `Representation.eq_zero_of_cyclic_indResMultiplicity_mul_eq_zero` and `Representation.exists_rat_cyclic_indResMultiplicity_linear_comb`: Artin's cyclic-subgroup linear system showing every nontrivial irreducible character is a `ℚ`-linear combination of nontrivial characters induced from cyclic subgroups.

**Literature-linked results**

- *theorem, exact match* — Frobenius reciprocity for the restriction-induction matrix, degree sum identity, and solvability of the rational cyclic-subgroup induction system (Artin's induction theorem perspective). (7 declarations; Serre 1977; Isaacs 1976; Artin 1931)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [Artin 1931](https://doi.org/10.1515/crll.1931.164.1), *Die gruppentheoretische Struktur der Diskriminanten algebraischer Zahlkörper.*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*


### Group Matrix, Group Determinant, Integer Image, and Prime-Square Classification

`PaperLib.RepresentationTheory.Character.GroupDeterminant.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/GroupDeterminant/Basic.lean) · 47 public theorems · 4 definitions · 523 lines

This module develops the foundational theory of the group matrix and group determinant of a finite group `G` over a commutative ring `R`, its realization via the left regular representation on the group algebra `MonoidAlgebra R G`, the multiplicative closure properties of the integral group determinant image `PaperLib.Group.intGroupDetImage G ⊆ ℤ`, and the classification of groups of order `p ^ 2`.

**Main definitions**

- `PaperLib.Group.groupMatrix`: the `G × G` group matrix `(g, h) ↦ a (g * h⁻¹)` associated to `a : G → R`.
- `PaperLib.Group.groupDet`: the group determinant `(groupMatrix a).det` without a `[DecidableEq G]` typeclass binder.
- `PaperLib.MonoidAlgebra.groupDet`: the group determinant of `x : MonoidAlgebra R G`.
- `PaperLib.Group.intGroupDetImage`: the set `Set.range (PaperLib.Group.groupDet (G := G) (R := ℤ))` of integral group determinant values.

**Main results**

- `PaperLib.Group.groupMatrix_toMatrix_mulLeft`, `PaperLib.Group.groupMatrix_mul_groupMatrix`, `PaperLib.Group.groupMatrix_pow`, and `PaperLib.Group.trace_groupMatrix`: identification with the matrix of `LinearMap.mulLeft R x` in `MonoidAlgebra.basis G R`, multiplicativity, powers, and trace.
- `PaperLib.Group.groupDet_eq_det`, `PaperLib.Group.groupDet_eq_det_mulLeft`, `PaperLib.Group.groupDet_congr`, and `PaperLib.Group.sum_dvd_groupDet`: left-regular determinant formula, isomorphism invariance, and augmentation divisibility.
- `PaperLib.MonoidAlgebra.groupDet_one`, `PaperLib.MonoidAlgebra.groupDet_mul`, `PaperLib.MonoidAlgebra.groupDet_pow`, `PaperLib.MonoidAlgebra.groupDet_single_one`, `PaperLib.MonoidAlgebra.groupDet_single_pow_orderOf`, and `PaperLib.MonoidAlgebra.groupDet_map`: multiplicativity and ring-homomorphism properties on `MonoidAlgebra R G`.
- `PaperLib.Group.mul_mem_intGroupDetImage`, `PaperLib.Group.pow_mem_intGroupDetImage`, `PaperLib.Group.neg_mem_intGroupDetImage_of_odd_card`, and `PaperLib.Group.intGroupDetImage_congr`: closure and invariance properties of `PaperLib.Group.intGroupDetImage`.
- `PaperLib.Group.isMulCommutative_and_exists_mulEquiv_of_card_eq_prime_sq`: every group of order `p ^ 2` (`p` prime) is commutative and isomorphic either to `Multiplicative (ZMod (p ^ 2))` or to `Multiplicative (ZMod p) × Multiplicative (ZMod p)`.

**Sources**: [Johnson 2019](https://doi.org/10.1007/978-3-030-28300-1), *Group Matrices, Group Determinants and Representation Theory*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*


### Dedekind's Group Determinant Factorization and Elementary Abelian Polynomial Evaluations

`PaperLib.RepresentationTheory.Character.GroupDeterminant.DedekindFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/GroupDeterminant/DedekindFactorization.lean) · 39 public theorems · 8 definitions · 851 lines

This module establishes Dedekind's factorization of the group determinant for finite commutative groups over fields containing enough roots of unity, together with specialization to complex characters, matrix power traces, characteristic polynomials, and multivariate polynomial projections onto elementary abelian `p`-groups.

**Main definitions**

- `PaperLib.Group.charBasis`: the `K`-basis of `MonoidAlgebra K G` indexed by `G →* Kˣ` formed from the character idempotents `TauCeti.charIdempotent`.
- `PaperLib.MvPolynomial.evalGroupAlgebra`, `PaperLib.MvPolynomial.elemAbelianGroupDet`: surjective `ℤ`-algebra projection from `MvPolynomial (Fin n) ℤ` onto `MonoidAlgebra ℤ (Fin n → Multiplicative (ZMod p))` and its integral group determinant.
- `PaperLib.MvPolynomial.biPolyToGroupAlgebra`, `PaperLib.MvPolynomial.biPolyGroupDet`: bivariate specialization for `Multiplicative (ZMod p) × Multiplicative (ZMod p)`.

**Main results**

- `PaperLib.Group.linearIndependent_charIdempotent`, `PaperLib.Group.span_charIdempotent`, `PaperLib.Group.toMatrix_charBasis_mulLeft_apply`, and `PaperLib.Group.toMatrix_charBasis_mulLeft`: diagonalization of left multiplication on `MonoidAlgebra K G` in the character-idempotent basis.
- `PaperLib.Group.algebraMap_groupDet_eq_prod_hom`: Dedekind's determinant factorization over any field `K` with enough roots of unity in which `Nat.card G` is a unit.
- `PaperLib.Group.groupDet_eq_prod_complex`, `PaperLib.Group.intCast_groupDet_eq_prod_complex`, `PaperLib.Group.intCast_trace_groupMatrix_pow_eq_sum_complex`, and `PaperLib.Group.charpoly_neg_groupMatrix_map_complex`: complex specializations of the determinant, power traces, and characteristic polynomial of `-groupMatrix a`.
- `PaperLib.MvPolynomial.evalGroupAlgebra_surjective`, `PaperLib.MvPolynomial.intGroupDetImage_fin_elemAbelian_eq_range`, `PaperLib.MvPolynomial.intCast_elemAbelianGroupDet_eq_prod_of_isPrimitiveRoot`, and `PaperLib.MvPolynomial.intCast_elemAbelianGroupDet_eq_prod_complex`: root-of-unity product formulas for elementary abelian `p`-groups.
- `PaperLib.MvPolynomial.biPolyToGroupAlgebra_surjective`, `PaperLib.MvPolynomial.biPolyGroupDet_eq_elemAbelianGroupDet`, `PaperLib.MvPolynomial.intGroupDetImage_prod_zmod_eq_range`, `PaperLib.MvPolynomial.intCast_biPolyGroupDet_eq_prod_of_isPrimitiveRoot`, and `PaperLib.MvPolynomial.intCast_biPolyGroupDet_eq_prod_complex`: bivariate specializations.

**Sources**: [Johnson 2019](https://doi.org/10.1007/978-3-030-28300-1), *Group Matrices, Group Determinants and Representation Theory*; [Conrad 1998](https://doi.org/10.5169/seals-63909), *The origin of representation theory*


### Elementary Abelian Group Determinants: DeSilva–Pinner and Mossinghoff–Pinner

`PaperLib.RepresentationTheory.Character.GroupDeterminant.ElementaryAbelian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/GroupDeterminant/ElementaryAbelian.lean) · 9 public theorems · 8 definitions · 1,481 lines

This module proves the DeSilva–Pinner characterization of `p`-coprime integral group determinants for elementary abelian `p`-groups `Fin n → Multiplicative (ZMod p)` (for odd primes `p`) and the Mossinghoff–Pinner extra-divisibility theorem (`p ∣ d → p ^ (p + 3) ∣ d`) for rank-two elementary abelian `p`-groups `Multiplicative (ZMod p) × Multiplicative (ZMod p)` (for odd primes `p`).

**Main results**

- `PaperLib.Group.pow_sub_one_eq_one_of_mem_intGroupDetImage_elemAbelian`: DeSilva–Pinner necessity for odd primes `p`.
- `PaperLib.Group.mem_intGroupDetImage_elemAbelian_of_pow_sub_one_eq_one`: DeSilva–Pinner sufficiency for all primes `p`.
- `PaperLib.Group.intGroupDetImage_elemAbelian_inter_not_dvd`, `PaperLib.Group.intGroupDetImage_elemAbelian_inter_not_dvd_of_pos`, and `PaperLib.Group.intGroupDetImage_prod_zmod_inter_not_dvd`: combined characterizations of the `p`-coprime integral group determinant image.
- `PaperLib.MvPolynomial.pow_add_three_dvd_biPolyGroupDet_of_dvd` and `PaperLib.Group.pow_add_three_dvd_of_mem_intGroupDetImage_prod_zmod`: Mossinghoff–Pinner divisibility theorem for odd primes `p`.

**Sources**: [Johnson 2019](https://doi.org/10.1007/978-3-030-28300-1), *Group Matrices, Group Determinants and Representation Theory*; [DeSilva & Pinner 2014](https://doi.org/10.1090/s0002-9939-2014-11954-x), *The Lind-Lehmer constant for Z_p^n*; [DeSilva, Mossinghoff, Pigno & Pinner 2018](https://doi.org/10.1090/mcom/3350), *The Lind-Lehmer constant for certain p-groups*


### Operator-Valued Group Fourier Analysis and the Diaconis–Shahshahani Upper Bound

`PaperLib.RepresentationTheory.Character.GroupFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/GroupFourier.lean) · 57 public theorems · 6 definitions · 1,079 lines

Flags: 1 formalization caveat

Finite-group convolution, operator-valued Fourier analysis, Schur matrix-entry orthogonality, Fourier inversion and Plancherel identities, the Diaconis–Shahshahani upper-bound lemma (in unitary, central/class-function, and abelian specializations), and the spectral correspondence for right-invariant random-walk operators on finite groups.

**Main declarations**

- `TauCeti.groupConv`, `TauCeti.groupConvPow`, `TauCeti.uniformProb`: finite-group convolution, iterated powers, uniform distribution, and `IsProbDist` / `ClassFunction.conv` compatibility.
- `TauCeti.fourierTransform`, `TauCeti.fourierTransform_groupConv`, `TauCeti.fourierTransform_groupConvPow`, `TauCeti.fourierTransform_uniform_eq_zero`, `TauCeti.fourierTransform_of_isConjInvariant`: operator-valued Fourier transform, convolution theorem, uniform vanishing, and Schur scalar evaluation.
- `TauCeti.schur_orthogonality_matrix_entry_of_isEmpty_equiv`, `TauCeti.schur_orthogonality_matrix_entry_self`, `TauCeti.schur_orthogonality_matrix_entry_unitary`, `TauCeti.fourier_inversion`, `TauCeti.plancherel_bilinear`, `TauCeti.fourierTransform_star_inv_eq_adjoint`, `TauCeti.plancherel_unitary`: Schur matrix-entry orthogonality, Fourier inversion, and Plancherel.
- `TauCeti.diaconis_shahshahani_upper_bound`, `TauCeti.diaconis_shahshahani_upper_bound_central`, `TauCeti.diaconis_shahshahani_upper_bound_abelian`: Diaconis–Shahshahani upper-bound lemma.
- `TauCeti.rightWalkMatrix`, `TauCeti.hasEigenvalue_rightWalkMatrix_of_fourierTransform`, `TauCeti.hasEigenvalue_rightWalkMatrix_iff_abelian`: random-walk operator eigenvalues.

**Literature-linked results**

- *theorem, exact match* — Convolution theorem, Fourier inversion and Plancherel identities, the Diaconis-Shahshahani (1981) upper-bound lemma (general unitary, central/class-function, and abelian forms), and walk-operator eigenvalue correspondence. (12 declarations; Diaconis 1988; Diaconis & Shahshahani 1981; Terras 1999; Ceccherini-Silberstein, Scarabotti & Tolli 2008)

**Sources**: [Diaconis 1988](https://doi.org/10.1214/lnms/1215467407), *Group representations in probability and statistics*; [Diaconis & Shahshahani 1981](https://doi.org/10.1007/bf00535487), *Generating a random permutation with random transpositions*; [Terras 1999](https://doi.org/10.1017/cbo9780511626265), *Fourier Analysis on Finite Groups and Applications*; [Ceccherini-Silberstein, Scarabotti & Tolli 2008](https://doi.org/10.1017/cbo9780511619823), *Harmonic Analysis on Finite Groups*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*


### The Fritzsche--Külshammer--Reiche Diameter Bound for Külshammer Graphs

`PaperLib.RepresentationTheory.Character.KulshammerGraph.BaseSize` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/KulshammerGraph/BaseSize.lean) · 21 public theorems · 0 definitions · 435 lines

This module combines the character-power walk theory of `PaperLib.RepresentationTheory.Character.KulshammerGraph.Connectivity` with the multi-coset trivial-intersection character positivity and subgroup base-size machinery of `PaperLib.RepresentationTheory.Character.KulshammerGraph.MultiCoset` to prove the **Fritzsche--Külshammer--Reiche diameter bound** for Külshammer graphs over an algebraically closed field `k` of characteristic zero:

- For every nontrivial finite group `G` and every core-free subgroup `H ≤ G` (`H.normalCore = ⊥`), the Külshammer graph `kulshammerGraph k H` is connected and satisfies `(kulshammerGraph k H).diam + 1 ≤ H.baseSize`.
- In particular, for every faithful and transitive action of a nontrivial finite group `G` on a set `Ω` and every point `ω : Ω`, the point-stabilizer Külshammer graph `Subgroup.kulshammerGraph k (stabilizer G ω)` is connected and satisfies `(Subgroup.kulshammerGraph k (stabilizer G ω)).diam + 1 ≤ MulAction.baseSize G Ω`.

**Main declarations**

- `PaperLib.KulshammerGraph.finite_irreducibleCharacters_of_charZero`, `PaperLib.KulshammerGraph.instFiniteIrreducibleCharactersOfCharZero`: finiteness of `TauCeti.irreducibleCharacters k G` for any finite group `G` over an algebraically closed field `k` of characteristic zero.
- `PaperLib.Subgroup.ediam_kulshammerGraph_ne_top_iff_connected`, `PaperLib.Subgroup.ediam_kulshammerGraph_ne_top_iff_normalCore_eq_bot`, `PaperLib.Subgroup.dist_le_diam_of_connected`, `PaperLib.Subgroup.dist_le_diam_of_normalCore_eq_bot`, `PaperLib.MulAction.dist_kulshammerGraph_stabilizer_le_diam`: finiteness of extended diameter and `dist ≤ diam` bounds for connected and core-free Külshammer graphs and faithful transitive point stabilizers.
- `PaperLib.Subgroup.exists_nat_characterPairing_mul_pow_indFDRep`, `PaperLib.Subgroup.characterPairing_mul_pow_indFDRep_ne_zero_of_iInf_conj_eq_bot`, `PaperLib.Subgroup.exists_pos_nat_characterPairing_mul_pow_indIrreducible`, `PaperLib.Subgroup.characterPairing_mul_pow_indIrreducible_ne_zero_of_iInf_conj_eq_bot`: multi-coset trivial-intersection character positivity phrased directly via `PaperLib.ClassFunction.mul` and `PaperLib.ClassFunction.pow` over any characteristic-zero field `k`.
- `PaperLib.Subgroup.dist_kulshammerGraph_le_of_iInf_conj_eq_bot`, `PaperLib.Subgroup.edist_kulshammerGraph_le_of_iInf_conj_eq_bot`, `PaperLib.Subgroup.edist_kulshammerGraph_add_one_le_baseSize`, `PaperLib.Subgroup.dist_kulshammerGraph_succ_le_baseSize`: pairwise vertex reachability and distance upper bounds in `kulshammerGraph k H` from trivial intersections of conjugates and from `H.baseSize`.
- `PaperLib.Subgroup.ediam_kulshammerGraph_add_one_le_baseSize`, `PaperLib.Subgroup.diam_kulshammerGraph_succ_le_baseSize`, `PaperLib.Subgroup.connected_and_diam_kulshammerGraph_succ_le_baseSize`: the Fritzsche--Külshammer--Reiche diameter bound `diam + 1 ≤ H.baseSize` for core-free subgroups of nontrivial finite groups.
- `PaperLib.MulAction.dist_kulshammerGraph_stabilizer_succ_le_baseSize`, `PaperLib.MulAction.ediam_kulshammerGraph_stabilizer_add_one_le_baseSize`, `PaperLib.MulAction.diam_kulshammerGraph_stabilizer_succ_le_baseSize`, `PaperLib.MulAction.connected_and_diam_kulshammerGraph_stabilizer_succ_le_baseSize`: the Fritzsche--Külshammer--Reiche diameter bound `diam + 1 ≤ baseSize G Ω` for point stabilizers of faithful transitive actions of nontrivial finite groups.
- Sharpness and boundary benchmarks in `PaperLib.RepresentationTheory.Character.KulshammerGraph.MultiCoset`: `PaperLib.MulAction.kulshammerGraph_stabilizer_perm_fin_three_eq_top`, `PaperLib.MulAction.diam_kulshammerGraph_stabilizer_perm_fin_three`, and `PaperLib.Subgroup.subsingleton_diam_kulshammerGraph_succ_gt_baseSize`.

**Sources**: [Isaacs 2006](https://doi.org/10.1090/chel/359), *Character Theory of Finite Groups*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Fritzsche, Külshammer & Reiche 2013](https://doi.org/10.1016/j.jalgebra.2013.02.002), *The depth of Young subgroups of symmetric groups*; [Burciu, Kadison & Külshammer 2009](https://doi.org/10.48550/arxiv.0906.0440), *On subgroup depth*


### The Külshammer Graph, Character Pairings, and Group Invariance

`PaperLib.RepresentationTheory.Character.KulshammerGraph.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/KulshammerGraph/Basic.lean) · 55 public theorems · 13 definitions · 1,090 lines

This module defines the **Külshammer graph** `kulshammerGraph k H` (`PaperLib.Subgroup.kulshammerGraph`) on the set `TauCeti.irreducibleCharacters k H` of irreducible `k`-characters of a subgroup `H ≤ G` of a finite group `G`, together with canonical degree-one character vertices, character-pairing and Hermitian inner-product characterizations of adjacency, functoriality under group isomorphisms, conjugation invariance, basepoint independence for transitive point stabilizers, and boundary and disconnectedness benchmarks.

**Main declarations**

- `PaperLib.KulshammerGraph.trivialIrreducibleCharacter`: the trivial irreducible character `1_G` in `TauCeti.irreducibleCharacters k G`.
- `PaperLib.KulshammerGraph.linearIrreducibleCharacter`: the degree-one irreducible character in `TauCeti.irreducibleCharacters k G` attached to `χ : G →* kˣ`.
- `PaperLib.MulAction.pmOneIrreducibleCharacter`: the sign-type irreducible character in `TauCeti.irreducibleCharacters k G` attached to `ϕ : G →* ℤˣ`.
- `PaperLib.IrreducibleCharacters.toClassFunction`, `PaperLib.IrreducibleCharacters.exists_simple_fdRep`: class-function bundling and simple `FDRep` realization of an irreducible character.
- `PaperLib.Subgroup.indIrreducibleCharacter`, `PaperLib.Subgroup.indClassFun_eq_character_indFDRep`, `PaperLib.Subgroup.exists_simple_fdRep_indIrreducibleCharacter`: induced class function of an irreducible subgroup character and its identification with `(TauCeti.indFDRep V).character`.
- `PaperLib.Subgroup.kulshammerGraph`: the simple graph on `TauCeti.irreducibleCharacters k H` in which distinct `α ≠ β` are adjacent iff `H.indClassFun α.1` and `H.indClassFun β.1` share an irreducible constituent in `TauCeti.irreducibleCharacters k G`.
- `PaperLib.Subgroup.kulshammerGraph_adj_iff_fintype`, `PaperLib.Subgroup.kulshammerGraph_adj_iff_characterPairing`, `PaperLib.Subgroup.kulshammerGraph_adj_iff_hermitianPairing`: constituent, bilinear `characterPairing`, and complex `hermitianPairing` characterizations of adjacency.
- `PaperLib.MulEquiv.irreducibleCharactersEquiv`, `PaperLib.Subgroup.kulshammerGraphIsoOfMulEquiv`, `PaperLib.Subgroup.kulshammerGraphIsoConj`, `PaperLib.MulAction.kulshammerGraphIsoStabilizer`: transport of irreducible characters and Külshammer graph isomorphisms across group equivalences, inner conjugation, and transitive point stabilizers, preserving `diam` and canonical distances.
- `PaperLib.KulshammerGraph.uniqueIrreducibleCharactersOfSubsingleton`, `PaperLib.KulshammerGraph.subsingleton_irreducibleCharacters`, `PaperLib.Subgroup.bot_kulshammerGraph_connected`, `PaperLib.Subgroup.diam_bot_kulshammerGraph`, `PaperLib.Subgroup.top_kulshammerGraph_eq_bot`, `PaperLib.Subgroup.not_connected_top_kulshammerGraph`, `PaperLib.Subgroup.kulshammerGraph_eq_bot_of_le_center`, `PaperLib.Subgroup.not_connected_kulshammerGraph_of_le_center`, `PaperLib.Subgroup.dihedralTwo_zpowers_sr_kulshammerGraph_disconnected`: boundary cases `H = ⊥` and `H = ⊤`, central subgroup disconnectedness, and the `(DihedralGroup 2, C₂)` disconnected witness.

**Sources**: [Isaacs 2006](https://doi.org/10.1090/chel/359), *Character Theory of Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*; [Fritzsche, Külshammer & Reiche 2013](https://doi.org/10.1016/j.jalgebra.2013.02.002), *The depth of Young subgroups of symmetric groups*; [Burciu, Kadison & Külshammer 2009](https://doi.org/10.48550/arxiv.0906.0440), *On subgroup depth*


### Push--Pull Projection, Walk Propagation, and Normal-Core Connectedness

`PaperLib.RepresentationTheory.Character.KulshammerGraph.Connectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/KulshammerGraph/Connectivity.lean) · 50 public theorems · 3 definitions · 1,487 lines

This module develops the character-power walk theory and the normal-core connectedness criterion for the Külshammer graph `PaperLib.Subgroup.kulshammerGraph k H` of a subgroup `H ≤ G` of a finite group `G`.

**Main declarations**

- `PaperLib.ClassFunction.one`, `PaperLib.ClassFunction.mul`: pointwise unit and multiplication on `TauCeti.ClassFunction k G`, together with algebraic laws and `PaperLib.ClassFunction.pow` compatibility (`PaperLib.ClassFunction.pow_zero_eq_one`, `PaperLib.ClassFunction.pow_one`, `PaperLib.ClassFunction.pow_succ_eq_pow_mul`, `PaperLib.ClassFunction.pow_succ_eq_mul_pow`, `PaperLib.ClassFunction.pow_add`).
- `PaperLib.IrreducibleCharacters.characterPairing_toClassFunction_self`, `PaperLib.IrreducibleCharacters.characterPairing_toClassFunction_eq_zero_of_ne`, `PaperLib.IrreducibleCharacters.characterPairing_toClassFunction_ne_zero_iff`: row orthonormality on `TauCeti.irreducibleCharacters k G`.
- `PaperLib.KulshammerGraph.toClassFunction_trivialIrreducibleCharacter`, `PaperLib.KulshammerGraph.nonempty_irreducibleCharacters`, `PaperLib.KulshammerGraph.instNonemptyIrreducibleCharacters`: trivial-character class function identity and nonemptiness of `TauCeti.irreducibleCharacters k G`.
- `PaperLib.Subgroup.indClassFunction_comap_subtype`, `PaperLib.Subgroup.indClassFun_comp_subtype_character`, `PaperLib.Subgroup.character_indFDRep_resFDRep`, `PaperLib.Subgroup.indClassFunction_comap_indIrreducibleCharacter_trivial`, `PaperLib.Subgroup.indClassFunction_comap_mul_pow_indIrreducibleCharacter_trivial`, `PaperLib.Subgroup.indClassFunction_comap_pow_indIrreducibleCharacter_trivial`: push--pull projection identities for class functions, representation characters, and powers of `χ_H`.
- `PaperLib.Subgroup.indIrreducibleCharacter_trivial_eq_permClassFunction`, `PaperLib.Subgroup.character_indFDRep_trivial_eq`: identification of `PaperLib.Subgroup.indIrreducibleCharacter H` applied to `PaperLib.KulshammerGraph.trivialIrreducibleCharacter k H` with the coset permutation character `PaperLib.MulAction.permClassFunction k G (G ⧸ H)` and the character of `TauCeti.indFDRep (FDRep.of (Representation.trivial k H k))`.
- `PaperLib.Subgroup.characterPairing_indIrreducibleCharacter_mul_pow_ne_zero_of_walk`, `PaperLib.Subgroup.characterPairing_indIrreducibleCharacter_mul_pow_length_ne_zero_of_walk`, `PaperLib.Subgroup.characterPairing_pow_indIrreducibleCharacter_ne_zero_of_walk`, `PaperLib.Subgroup.characterPairing_pow_length_indIrreducibleCharacter_ne_zero_of_walk`: forward walk-power pairing propagation along walks in `PaperLib.Subgroup.kulshammerGraph k H`.
- `PaperLib.Subgroup.reachable_and_dist_le_of_characterPairing_mul_pow_ne_zero`, `PaperLib.Subgroup.edist_le_of_characterPairing_mul_pow_ne_zero`, `PaperLib.Subgroup.characterPairing_pow_indIrreducibleCharacter_ne_zero_iff_dist_le`, `PaperLib.Subgroup.characterPairing_pow_indIrreducibleCharacter_ne_zero_iff_edist_le`, `PaperLib.Subgroup.isLeast_characterPairing_pow_ne_zero_dist`, `PaperLib.Subgroup.dist_trivial_eq_sInf_characterPairing_pow_ne_zero`: converse pairing-to-distance bound and exact character-power characterization of distances from `1_H`.
- `PaperLib.Subgroup.connected_kulshammerGraph_iff_normalCore_eq_bot`: the Burciu--Kadison--Külshammer theorem characterizing connectedness of `PaperLib.Subgroup.kulshammerGraph k H` by `H.normalCore = ⊥`.
- `PaperLib.MulAction.normalCore_stabilizer_eq_bot`, `PaperLib.MulAction.connected_kulshammerGraph_stabilizer`, `PaperLib.MulAction.perm_fin_three_stabilizer_kulshammerGraph_connected`: connectedness for point stabilizers of faithful transitive group actions and a concrete non-abelian connected witness on `Equiv.Perm (Fin 3)`.

**Sources**: [Isaacs 2006](https://doi.org/10.1090/chel/359), *Character Theory of Finite Groups*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Burciu, Kadison & Külshammer 2009](https://doi.org/10.48550/arxiv.0906.0440), *On subgroup depth*; [Fritzsche, Külshammer & Reiche 2013](https://doi.org/10.1016/j.jalgebra.2013.02.002), *The depth of Young subgroups of symmetric groups*


### Multi-Coset Conjugate Intersections, Character Positivity, and Stabilizer Base Size

`PaperLib.RepresentationTheory.Character.KulshammerGraph.MultiCoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/KulshammerGraph/MultiCoset.lean) · 22 public theorems · 9 definitions · 1,131 lines

This module develops the multi-coset representation-theoretic and permutation-base machinery underlying the Fritzsche--Külshammer--Reiche diameter bound for Külshammer graphs. Given a subgroup `H ≤ G` of a finite group `G` and `m + 2` conjugates of `H` intersecting trivially, shifting by `(g (Fin.last (m + 1)))⁻¹` produces an `(m + 1)`-tuple of left cosets in `G ⧸ H` on which `H` acts regularly. Decomposing the restricted multi-coset representation `Res_H^G (Ind_H^G W₁ ⊗ k[(G ⧸ H)^m])` into the free `H`-orbit summand and its complement proves that `⟨(Ind_H^G α) · χ_H^m, Ind_H^G β⟩_G` is a positive integer `(n : k)` with `n ≥ d_α d_β ≥ 1` over any field `k` of characteristic zero.

**Main declarations**

- `PaperLib.Subgroup.shiftedCosetTuple`, `PaperLib.Subgroup.inf_iInf_conj_shifted_eq_bot_iff`, `PaperLib.Subgroup.isRegularTuple_shiftedCosetTuple_iff`, `PaperLib.Subgroup.natCard_orbit_shiftedCosetTuple_eq`: equivalence between trivial intersection of `m + 2` conjugates of `H` and `H`-regularity of the shifted `(m + 1)`-tuple of left cosets.
- `PaperLib.Subgroup.exists_nat_pairing_indClassFun_mul_pow_of_iInf_conj_eq_bot`, `PaperLib.Subgroup.pairing_indClassFun_mul_pow_ne_zero_of_iInf_conj_eq_bot`, `PaperLib.Subgroup.exists_nat_characterPairing_indFDRep_mul_pow`, `PaperLib.Subgroup.characterPairing_indFDRep_mul_pow_ne_zero_of_iInf_conj_eq_bot`, `PaperLib.Subgroup.exists_pos_nat_characterPairing_indIrreducible_mul_pow`, `PaperLib.Subgroup.characterPairing_indIrreducible_mul_pow_ne_zero_of_iInf_conj_eq_bot`, `PaperLib.Subgroup.pairing_indIrreducibleCharacter_mul_pow_ne_zero_of_iInf_conj_eq_bot`: multi-coset trivial-intersection character positivity over any characteristic-zero field, alongside the sharpness counterexample `PaperLib.Subgroup.top_zmod_two_pairing_mul_pow_eq_zero`.
- `PaperLib.Subgroup.baseSize_pos_of_normalCore_eq_bot`, `PaperLib.Subgroup.eq_bot_of_baseSize_le_one_of_normalCore_eq_bot`, `PaperLib.Subgroup.exists_iInf_conj_eq_bot_of_two_le_baseSize`: core-free subgroup base-size dichotomy.
- `PaperLib.MulAction.stabilizer_baseSize_eq`, `PaperLib.MulAction.stabilizer_regularOrbitCount_eq`: equality of subgroup and permutation base sizes and regular orbit counts for faithful transitive actions.
- `PaperLib.MulAction.stabilizer_perm_fin_three_two`, `PaperLib.MulAction.kulshammerGraph_stabilizer_perm_fin_three_eq_top`, `PaperLib.MulAction.diam_kulshammerGraph_stabilizer_perm_fin_three`, `PaperLib.Subgroup.subsingleton_diam_kulshammerGraph_succ_gt_baseSize`: `S₃` sharpness computation and `|G| = 1` nontriviality counterexample.

**Sources**: [Isaacs 2006](https://doi.org/10.1090/chel/359), *Character Theory of Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*; [Fritzsche, Külshammer & Reiche 2013](https://doi.org/10.1016/j.jalgebra.2013.02.002), *The depth of Young subgroups of symmetric groups*; [Burciu, Kadison & Külshammer 2009](https://doi.org/10.48550/arxiv.0906.0440), *On subgroup depth*


### Matrix-Coefficient Amplification and Schur's $L^2$ Identity

`PaperLib.RepresentationTheory.Character.MatrixCoefficient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/MatrixCoefficient.lean) · 37 public theorems · 4 definitions · 714 lines

Flags: 1 formalization caveat

Opposite distributions, symmetric probability distributions, symmetrized alternating convolution powers, uniform subgroup measures, Schur's matrix-coefficient $L^2$ identity, and matrix-coefficient amplification for quasirandom unitary representations on finite groups.

**Main declarations**

- `TauCeti.groupOpp`, `TauCeti.IsSymmetricProb`, `TauCeti.symGroupConvPow`, `TauCeti.uniformSubgroupProb`: opposite distribution, symmetric probability distributions (with nontrivial witnesses), symmetrized convolution powers, and uniform subgroup measures.
- `TauCeti.unitary_inner_of_norm`, `TauCeti.schur_matrix_coeff_l2`: unitary polarization and Schur's matrix-coefficient $L^2$ identity.
- `TauCeti.forall_finrank_le_of_isIrreducible_iff`, `TauCeti.sum_norm_inner_le_of_min_irrep_dim`, `TauCeti.matrix_coeff_avg_sq_le`, `TauCeti.matrix_coeff_avg_le`, `TauCeti.matrix_coeff_avg_le_of_norm_eq_one`: quasirandomness characterization and matrix-coefficient amplification bound for all powers of two $2^k$.

**Literature-linked results**

- *theorem, exact match* — Schur's L² matrix-coefficient identity and Gowers-type minimum-irreducible-dimension damping/amplification bounds for unitary matrix coefficients on quasirandom groups. (6 declarations; Serre 1977; Gowers 2008; Babai, Nikolov & Pyber 2008)

**Sources**: [Gowers 2008](https://doi.org/10.1017/s0963548307008826), *Quasirandom Groups*; [Babai, Nikolov & Pyber 2008](https://openalex.org/W2001753575), *Product growth and mixing in finite groups*; [Diaconis 1988](https://doi.org/10.1214/lnms/1215467407), *Group representations in probability and statistics*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*


### Spectrum and Real Eigenbases of Weighted Normal Cayley Operators

`PaperLib.RepresentationTheory.Character.NormalCayleySpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/NormalCayleySpectrum.lean) · 67 public theorems · 19 definitions · 1,463 lines

Flags: 1 formalization caveat

Develops weighted normal Cayley operators (`weightedDegree`, `realRightWalkMatrix`, `regularWalkOp`), Rockmore–Peter–Weyl complex eigenbases (`cayleyEigenvalue`), real-eigenbasis spectral transfer for symmetric conjugation-invariant weights, algebraic integrality of integer-weight spectra, and concrete non-symmetric (`ZMod 3`) and symmetric (`Equiv.Perm (Fin 3)`) witnesses.

**Main declarations**

- `RepresentationTheory.weightedDegree`, `RepresentationTheory.realRightWalkMatrix`, `RepresentationTheory.regularWalkOp`
- `RepresentationTheory.cayleyEigenvalue`, `RepresentationTheory.star_matrixCoeff_mem_eigenspace_rightWalkMatrix`, `RepresentationTheory.finrank_eigenspace_rightWalkMatrix`, `RepresentationTheory.hasEigenvalue_rightWalkMatrix_iff_of_isConjInvariant`, `RepresentationTheory.spectrum_rightWalkMatrix_of_isConjInvariant`, `RepresentationTheory.exists_complex_eigenbasis_rightWalkMatrix`
- `RepresentationTheory.finrank_eigenspace_realMatrix_map_ofReal`, `RepresentationTheory.finrank_eigenspace_realRightWalkMatrix`, `RepresentationTheory.hasEigenvalue_realRightWalkMatrix_iff`, `RepresentationTheory.spectrum_realRightWalkMatrix`, `RepresentationTheory.exists_real_orthonormal_eigenbasis_realRightWalkMatrix`, `RepresentationTheory.exists_real_eigenbasis_realRightWalkMatrix`
- `RepresentationTheory.isIntegral_of_hasEigenvalue_matrix_int`, `RepresentationTheory.exists_int_eq_of_hasEigenvalue_matrix_int`, `RepresentationTheory.isIntegral_cayleyEigenvalue_int`, `RepresentationTheory.exists_int_eq_cayleyEigenvalue_int_of_rat`, `RepresentationTheory.exists_int_eq_of_mem_spectrum_realRightWalkMatrix_int`, `RepresentationTheory.exists_int_eq_cayleyEigenvalue_of_rat_char`
- `RepresentationTheory.zmodThreeWeight`, `RepresentationTheory.zmodThreeChar`, `RepresentationTheory.exists_hasEigenvalue_rightWalkMatrix_nonreal_zmodThree`, `RepresentationTheory.permFinThreeZeroSumSubmodule`, `RepresentationTheory.permFinThreeStdRep`, `RepresentationTheory.permFinThreeIrreps`, `RepresentationTheory.cayleyEigenvalue_permFinThreeIrreps`, `RepresentationTheory.permFinThreeTransWeight`, `RepresentationTheory.spectrum_realRightWalkMatrix_transposition`, `RepresentationTheory.permFinThreeNonOneWeight`, `RepresentationTheory.spectrum_and_multiplicities_realRightWalkMatrix_nonOne`

**Literature-linked results**

- *theorem, exact match* — Eigenspace multiplicities d_ρ² via matrix-coefficient eigenbases, real spectral transfer for symmetric conjugation-invariant weights, integrality of integer-weight spectra, and S₃ transposition spectrum. (8 declarations; Babai 1979; Rockmore 1990; Diaconis & Shahshahani 1981; Liu & Zhou 2022)

**Sources**: [Babai 1979](https://doi.org/10.1016/0095-8956(79)90079-0), *Spectra of Cayley graphs*; [Rockmore 1990](https://doi.org/10.1016/0196-8858(90)90008-m), *Fast Fourier analysis for abelian group extensions*; [Diaconis & Shahshahani 1981](https://doi.org/10.1007/bf00535487), *Generating a random permutation with random transpositions*; [Ceccherini-Silberstein, Scarabotti & Tolli 2008](https://doi.org/10.1017/cbo9780511619823), *Harmonic Analysis on Finite Groups*; [Liu & Zhou 2022](https://doi.org/10.37236/8569), *Eigenvalues of Cayley Graphs*


### Unitary Regular Representations, Equivariant Polar Unitarization, and Orthonormal Orbit Bases

`PaperLib.RepresentationTheory.Character.OrbitBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/OrbitBasis.lean) · 19 public theorems · 11 definitions · 625 lines

For a finite group `G` and a finite-dimensional complex Hilbert space `V` carrying a unitary representation `ρ : G →* (V ≃ₗᵢ[ℂ] V)`, this module develops the theory of orthonormal `G`-orbit bases and equivariant polar unitarization, proved unconditionally under standard Lean axioms:

1. **Unitary left-regular representation (`Representation.regularUnitary`)**: the canonical unitary action `(regularUnitary G g f) x = f (g⁻¹ * x)` on `EuclideanSpace ℂ G`, its permutation action on the standard orthonormal basis `EuclideanSpace.single`, and its character formula `unitaryCharacter (regularUnitary G) g = if g = 1 then |G| else 0`.
2. **Equivariant polar unitarization (`Representation.LinearEquivRep.toUnitaryEquiv`)**: any `G`-equivariant `ℂ`-linear isomorphism `T : V₁ ≃ₗ[ℂ] V₂` between finite-dimensional unitary `G`-representations induces a `G`-equivariant unitary isomorphism `V₁ ≃ₗᵢ[ℂ] V₂` via the Lagrange-interpolated positive inverse square root `(T† T)^{-1/2}`.
3. **Orthonormal orbit basis characterization**: `V` admits a vector `v` whose `G`-orbit `g ↦ ρ g v` forms an `OrthonormalBasis G ℂ V` (`Representation.HasOrthonormalOrbitBasis ρ`) if and only if `ρ` is unitarily equivalent — equivalently, `G`-equivariantly `ℂ`-linearly isomorphic — to `Representation.regularUnitary G`.
4. **Sharpness on `Multiplicative (ZMod 2)`**: the two-dimensional unitary regular representation admits an orthonormal orbit basis, whereas the two-dimensional trivial representation has equal dimension `2` yet fails `HasOrthonormalOrbitBasis` by character nonvanishing at the generator.

**Main definitions**

- `Representation.regularUnitary`: canonical unitary left-regular representation on `EuclideanSpace ℂ G`.
- `Representation.UnitaryEquiv`: `G`-equivariant `ℂ`-linear isometric isomorphism between unitary representations.
- `Representation.LinearEquivRep`: `G`-equivariant `ℂ`-linear isomorphism between unitary representations.
- `Representation.unitaryCharacter`: character trace `g ↦ tr(ρ g)` of a unitary representation.
- `Representation.LinearEquivRep.toUnitaryEquiv`: equivariant polar unitarization `U = T ∘ (T† T)^{-1/2}` upgrading a linear equivalence to a unitary equivalence.
- `Representation.HasOrthonormalOrbitBasis`: predicate asserting that `ρ` admits an orthonormal `G`-orbit basis `g ↦ ρ g v`.
- `Representation.trivialUnitary`: trivial unitary representation of a group on a complex Hilbert space.

**Main results**

- `Representation.regularUnitary_single`: permutation action on `EuclideanSpace.single`.
- `Representation.unitaryCharacter_one`, `Representation.unitaryCharacter_conj`, `Representation.UnitaryEquiv.unitaryCharacter_eq`, `Representation.unitaryCharacter_regularUnitary`: basic character identities and the regular character formula.
- `Representation.hasOrthonormalOrbitBasis_regularUnitary`, `Representation.HasOrthonormalOrbitBasis.finrank_eq_card`, `Representation.HasOrthonormalOrbitBasis.unitaryCharacter_eq`, `Representation.hasOrthonormalOrbitBasis_iff_nonempty_unitaryEquiv`, `Representation.hasOrthonormalOrbitBasis_iff_nonempty_linearEquivRep`: characterization of orthonormal `G`-orbit bases via unitary and general-linear equivalence with the regular representation.
- `Representation.hasOrthonormalOrbitBasis_regularZModTwo`, `Representation.not_hasOrthonormalOrbitBasis_trivialZModTwo`: two-dimensional positive and sharpness witnesses on `Multiplicative (ZMod 2)`.

**Literature-linked results**

- *theorem, exact match* — Equivalence of admitting an orthonormal G-orbit basis with unitary (and, via polar unitarization, linear) isomorphism to the left-regular representation. (5 declarations; Serre 1977; Horn & Johnson 2013; Ceccherini-Silberstein, Scarabotti & Tolli 2008)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Ceccherini-Silberstein, Scarabotti & Tolli 2008](https://doi.org/10.1017/cbo9780511619823), *Harmonic Analysis on Finite Groups*


### Regular-Representation Fourier Analysis and Peter–Weyl Block Diagonalization

`PaperLib.RepresentationTheory.Character.RegularFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/RegularFourier.lean) · 54 public theorems · 11 definitions · 1,129 lines

This module develops operator-valued Fourier analysis on the regular representations of a finite group $G$ and establishes the Peter–Weyl / Wedderburn Fourier algebra isomorphism together with both algebraic and unitary Peter–Weyl block diagonalizations of group-walk operators. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Representation.rightRegular`: the right-regular representation of $G$ on $k[G]$ given by $g \cdot \delta_x = \delta_{x g^{-1}}$.
- `Representation.leftWalkMatrix`: left-invariant walk matrix $L_\nu(s, t) = \nu(s^{-1} t)$.
- `Representation.regularFourierAlgHom`, `Representation.regularFourierAlgEquiv`: the Wedderburn / Peter–Weyl Fourier algebra homomorphism and isomorphism $\mathbb{C}[G] \simeq_{\mathbb{C}} \prod_{i \in I} \mathrm{End}_{\mathbb{C}}(V_i)$.
- `Representation.peterWeylLinearEquiv`, `Representation.equivLeftRegularPi`: the multiplicity-expanded Peter–Weyl linear equivalence and $G$-equivariant equivalence $\mathbb{C}[G] \simeq_G \bigoplus_{i \in I} V_i^{d_i}$.
- `Representation.peterWeylLeftMatrix`, `Representation.peterWeylRightMatrix`, `Representation.peterWeylLeftIsometry`: unitary Peter–Weyl change-of-basis matrices and the Hilbert-space isometry $L^2(\bigoplus_i \mathbb{C}^{d_i \times d_i}) \simeq L^2(G)$.

**Main results**

- `Representation.leftWalkMatrix_mul`, `Representation.rightWalkMatrix_mul`, `Representation.leftWalkMatrix_pow`, `Representation.rightWalkMatrix_pow`, `Representation.trace_rightWalkMatrix_pow`: matrix-algebra, convolution-power, and trace laws for `TauCeti.rightWalkMatrix` and `Representation.leftWalkMatrix`.
- `Representation.toMatrix_fourierTransform_leftRegular`, `Representation.toMatrix_fourierTransform_groupOpp_leftRegular`, `Representation.toMatrix_fourierTransform_rightRegular`, `Representation.charpoly_fourierTransform_leftRegular_eq_rightWalkMatrix`, `Representation.charpoly_fourierTransform_rightRegular_eq_leftWalkMatrix`: exact matrix and characteristic-polynomial identification of the regular-representation Fourier transforms with `(rightWalkMatrix f)ᵀ`, `rightWalkMatrix f`, and `leftWalkMatrix f`.
- `Representation.sum_finrank_sq_eq_card`, `Representation.regularFourierAlgEquiv_symm_apply`, `Representation.toMatrix_conj_peterWeylLinearEquiv_fourierTransform`, `Representation.basis_toMatrix_mul_rightWalkMatrix_transpose_mul`: degree-square identity, explicit Fourier-inversion inverse, and algebraic Peter–Weyl block diagonalization over arbitrary bases.
- `Representation.peterWeylLeftMatrix_conjTranspose_mul_self`, `Representation.peterWeylLeftMatrix_mul_conjTranspose`, `Representation.peterWeylRightMatrix_conjTranspose_mul_self`, `Representation.peterWeylRightMatrix_mul_conjTranspose`, `Representation.peterWeylLeftMatrix_blockDiagonalize`, `Representation.peterWeylRightMatrix_blockDiagonalize`, `Representation.peterWeylLeftIsometry_symm_toEuclideanLin`: unitarity and exact unitary block diagonalization of `(rightWalkMatrix f)ᵀ` and `rightWalkMatrix f`.

**Literature-linked results**

- *theorem, exact match* — Unitarity of the finite-group Peter-Weyl matrix and exact block-diagonalization of left- and right-invariant group-walk matrices into irreducible Fourier blocks f̂(ρ_i). (8 declarations; Serre 1977; Diaconis 1988; Terras 1999; Ceccherini-Silberstein, Scarabotti & Tolli 2008)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Diaconis 1988](https://doi.org/10.1214/lnms/1215467407), *Group representations in probability and statistics*; [Terras 1999](https://doi.org/10.1017/cbo9780511626265), *Fourier Analysis on Finite Groups and Applications*; [Ceccherini-Silberstein, Scarabotti & Tolli 2008](https://doi.org/10.1017/cbo9780511619823), *Harmonic Analysis on Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*


### Graded Spin Double Covers, Split Conjugacy Classes, and Spin Characters

`PaperLib.RepresentationTheory.Character.SpinDoubleCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/SpinDoubleCover.lean) · 122 public theorems · 32 definitions · 1,452 lines

General theory of graded central $\mathbb{Z}/2\mathbb{Z}$-extensions (spin double covers) of groups, split conjugacy classes, spin and $\mathbb{Z}/2\mathbb{Z}$-graded (super) representations, character vanishing outside even-split classes, and central parity criteria governing odd split classes:

1. **Graded spin double covers**: `PaperLib.SpinDoubleCover.IsSpinDoubleCover θ z ε` packages a surjective group homomorphism `θ : G' →* G` with central kernel `{1, z}` of order `2` and even parity `ε : G' →* Multiplicative (ZMod 2)` (`ε z = 1`), with base parity descent `parityBase` and the Pin-subgroup realization bridge `isSpinDoubleCover_pinSubgroup`.
2. **Split elements and conjugacy-class dichotomy**: `IsSplitElement z x` (`¬ IsConj x (z * x)`), `IsEvenElement`, `IsOddElement`, `IsEvenSplit`, `IsOddSplit`, `IsSplitBase`, and the complete fiber dichotomy (two disjoint classes bijecting onto the base class with doubled centralizer in the split case; full `θ`-preimage with doubled class size in the non-split case).
3. **Spin/super-representations and character vanishing**: `IsSpinRep`, `IsSuperRep`, `paritySignChar`, `parityTwistRep`, `IsSuperRep.equivParityTwistRep`, character vanishing outside `IsEvenSplit` (`character_eq_zero_of_not_isEvenSplit`), and converse supermodule constructions via `Superalgebra.involutionGrading` and `doubleSuperRep`.
4. **Central parity criteria**: anticommutation with odd elements rules out odd split elements (`not_isOddSplit_of_exists_anticomm_odd`), whereas a central odd element induces explicit bijections `evenSplitEquivOddSplit` and `evenSplitClassEquivOddSplitClass`.
5. **Domain-authentic `[Nontrivial]` witnesses**: `DihedralGroup 4`, `Multiplicative (ZMod 4)`, and a `2`-dimensional `ℚ × ℚ` graded spin representation.

**Main declarations**

- All public declarations live under `PaperLib.SpinDoubleCover.*`:
- `PaperLib.SpinDoubleCover.IsSpinDoubleCover`, `IsSpinDoubleCover.ker_eq_pair`, `IsSpinDoubleCover.fiber_eq_pair`, `IsSpinDoubleCover.card_eq_two_mul`, `IsSpinDoubleCover.parityBase`, `IsSpinDoubleCover.parityBase_comp`, `isSpinDoubleCover_quotientMk'`, `isSpinDoubleCover_pinSubgroup`.
- `IsSplitElement`, `IsEvenElement`, `IsOddElement`, `IsEvenSplit`, `IsOddSplit`, `IsSplitClass`, `IsEvenSplitClass`, `IsOddSplitClass`, `IsSplitBase`, `exists_lift_isSplitElement_iff`, `carrierEquivOfIsSplitElement`, `natCard_carrier_eq_of_isSplitElement`, `card_carrier_eq_of_isSplitElement`, `natCard_centralizer_eq_two_mul_of_isSplitElement`, `carrier_eq_preimage_of_not_isSplitElement`, `natCard_carrier_eq_two_mul_of_not_isSplitElement`.
- `IsSpinRep`, `IsSuperRep`, `paritySignChar`, `parityTwistRep`, `IsSuperRep.equivParityTwistRep`, `IsSuperRep.character_eq_zero_of_isOddElement`, `IsSpinRep.character_eq_zero_of_not_isSplitElement`, `character_eq_zero_of_not_isEvenSplit`, `isSuperRep_involutionGrading_of_intertwines`, `isSuperRep_prod_parityTwistRep`, `doubleSuperRep`, `isSuperRep_doubleSuperRep`, `doubleSuperRepEquivProdParityTwist`.
- `not_isSplitElement_of_exists_anticomm_odd`, `not_isOddSplit_of_exists_anticomm_odd`, `isSplitElement_mul_iff_of_central_odd`, `evenSplitEquivOddSplit`, `evenSplitClassEquivOddSplitClass`, `natCard_evenSplitClass_eq_oddSplitClass`.

**Sources**: [Hoffman & Humphreys 1992](https://doi.org/10.1093/oso/9780198535560.001.0001), *Projective Representations of the Symmetric Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*; [Stembridge 1989](https://doi.org/10.1016/0001-8708(89)90005-4), *Shifted tableaux and the projective representations of symmetric groups*


### Young's Inequality and Stability on Finite Groups

`PaperLib.RepresentationTheory.Character.StableYoung` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/StableYoung.lean) · 31 public theorems · 3 definitions · 1,211 lines

Flags: 2 formalization caveats

Uniform finset and coset probability measures, the finite-group counting $\ell^2$ norm, Young's $\ell^2$ convolution inequality, quantitative stability of Young's inequality (general symmetric coset stability and subgroup stability for symmetrized self-convolutions $\sigma^\circ \star \sigma$ and power-of-two symmetrized convolution powers), and sharpness counterexamples to unrepaired formulations.

**Main declarations**

- `TauCeti.uniformFinsetProb`, `TauCeti.uniformCosetProb`, `TauCeti.groupL2Norm`: uniform subset and coset probability measures and the finite-group $\ell^2$ norm.
- `TauCeti.groupL2Norm_groupConv_le_right`, `TauCeti.groupL2Norm_groupConv_le_left`: Young's $\ell^2$ convolution inequalities.
- `TauCeti.young_stability_coset`, `TauCeti.groupConv_groupOpp_self_coset_le_half`, `TauCeti.young_stability_subgroup`, `TauCeti.young_stability_subgroup_symGroupConvPow`: quantitative stability of Young's inequality (coset and repaired self-convolution subgroup forms).
- `TauCeti.groupL2Norm_sq_le_groupL2Norm_groupConv_self`, `TauCeti.counterexample_young_stability_sq_norm`, `TauCeti.counterexample_young_stability_nonselfconv`: sharpness counterexamples to unrepaired stability statements.

**Literature-linked results**

- *theorem, close match* — Young's ℓ² convolution inequality on finite groups, quantitative stability near coset/subgroup uniform measures for symmetrized self-convolutions, and sharpness counterexamples. (7 declarations; Fournier 1977; Eisner & Tao 2012; Gowers 2008)

**Sources**: [Fournier 1977](https://doi.org/10.2140/pjm.1977.72.383), *Sharpness in Young’s inequality for convolution*; [Eisner & Tao 2012](https://doi.org/10.1007/s11854-012-0018-2), *Large values of the Gowers-Host-Kra seminorms*; [Gowers 2008](https://doi.org/10.1017/s0963548307008826), *Quasirandom Groups*; [Babai, Nikolov & Pyber 2008](https://openalex.org/W2001753575), *Product growth and mixing in finite groups*


### Normalized Finite-Group Fourier Analysis and Subgroup Trivial Projectors

`PaperLib.RepresentationTheory.Character.SubgroupProjector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/SubgroupProjector.lean) · 39 public theorems · 3 definitions · 704 lines

Flags: 3 formalization caveats

This module develops normalized operator-valued Fourier analysis on finite groups, group-algebra averaging idempotents associated to finite subgroups, orthogonal subgroup trivial-representation projectors, vanishing on nontrivial irreducible restrictions, and left-coset factorization of normalized Fourier transforms for right-subgroup-invariant functions. All results are established unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `MonoidAlgebra.subgroupTrivialIdempotent`: the group-algebra averaging element $|H|^{-1} \sum_{h \in H} h \in k[G]$ associated to a finite subgroup $H \le G$ over a field $k$.
- `Representation.normalizedFourierTransform`: the normalized operator-valued group Fourier transform $\widehat{f}_{\mathrm{norm}}(\rho) = |G|^{-1} \sum_{s \in G} f(s)\,\rho(s)$ on a finite group $G$.
- `Representation.subgroupTrivialProjector`: the subgroup trivial-representation averaging operator $\tau_H(\rho) = |H|^{-1} \sum_{h \in H} \rho(h)$ on a $k$-linear representation $(\rho, V)$ of $G$.

**Main results**

- `Representation.normalizedFourierTransform_leftTranslate`, `Representation.normalizedFourierTransform_leftTranslate_adjoint`, `Representation.normalizedFourierTransform_star_inv_eq_adjoint`: left-translation covariance and unitary adjoint identities for the normalized group Fourier transform.
- `Representation.normalizedFourier_inversion`, `Representation.normalizedPlancherel_bilinear`, `Representation.normalizedPlancherel_unitary`: normalized Fourier inversion, bilinear Plancherel identity, and unitary $L^2$ Plancherel identity on finite groups.
- `MonoidAlgebra.subgroupTrivialIdempotent_coeff`, `MonoidAlgebra.subgroupTrivialIdempotent_mul_single`, `MonoidAlgebra.single_mul_subgroupTrivialIdempotent`, `MonoidAlgebra.isIdempotentElem_subgroupTrivialIdempotent`: coefficient formula, two-sided $H$-absorption, and characteristic-zero idempotence of $e_H \in k[G]$.
- `Representation.isSymmetricProjection_subgroupTrivialProjector`, `Representation.adjoint_subgroupTrivialProjector`, `Representation.range_subgroupTrivialProjector_eq_invariants`, `Representation.isProj_subgroupTrivialProjector`: projection onto the $H$-invariant subspace $V^H$ and self-adjointness in unitary representations.
- `Representation.subgroupTrivialProjector_eq_zero_of_isIrreducible_res`, `Representation.normalizedFourierTransform_comp_subgroupTrivialProjector_eq_self`, `Representation.normalizedFourierTransform_eq_coset_sum_comp_subgroupTrivialProjector`: vanishing on nontrivial irreducible restrictions and left-coset factorization on $G/H$.
- `Representation.subgroupTrivialProjector_bot`, `Representation.subgroupTrivialProjector_of_isTrivial`, `Representation.subgroupTrivialProjector_top_eq_zero_of_isIrreducible`, `Representation.subgroupTrivialProjector_ofLinearCharacter`, `Representation.subgroupTrivialProjector_unitsInt_sign`: boundary specializations at $H = \bot$ and $H = \top$, linear-character dichotomy, and concrete unitary witness on $\mathbb{Z}^\times$.

**Literature-linked results**

- *theorem, exact match* — Self-adjoint idempotence and invariant-subspace range of the subgroup averaging projector, vanishing on nontrivial irreducible restrictions, and coset factorization of normalized Fourier transforms. (7 declarations; Serre 1977; Diaconis 1988; Ceccherini-Silberstein, Scarabotti & Tolli 2008)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Diaconis 1988](https://doi.org/10.1214/lnms/1215467407), *Group representations in probability and statistics*; [Ceccherini-Silberstein, Scarabotti & Tolli 2008](https://doi.org/10.1017/cbo9780511619823), *Harmonic Analysis on Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*


### Representation Characters, Linear Characters, Character Convolution, and Subgroup Vanishing

`PaperLib.RepresentationTheory.Character.Support` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/Support.lean) · 31 public theorems · 2 definitions · 419 lines

This module develops finite-dimensional representation characters (`Representation.IsRepCharacter`), one-dimensional multiplicative linear characters (`Representation.IsLinearCharacter`), irreducible character convolution and squared-$L^2$ norm identities, and idempotent subgroup character vanishing for left and right coset averages under standard Lean axioms.

**Main definitions**

- `Representation.IsRepCharacter`: predicate identifying trace characters of nonzero finite-dimensional representations $G \to \mathrm{End}_k(k^n)$ ($n \ge 1$).
- `Representation.IsLinearCharacter`: predicate identifying characters afforded by monoid homomorphisms $G \to k^\times$.

**Main results**

- `Representation.IsRepCharacter.of_mem_irreducibleCharacters`, `Representation.IsRepCharacter.of_fdRep`, `Representation.IsRepCharacter.one`, `Representation.IsRepCharacter.of_monoidHom_units`, `Representation.IsRepCharacter.apply_one`, `Representation.IsRepCharacter.map_conj`, `Representation.IsRepCharacter.map_mul_comm`, `Representation.IsRepCharacter.conj_apply`, `Representation.IsRepCharacter.norm_apply_le`, `Representation.IsRepCharacter.eq_sum_nsmul_irreducibleCharacter`: constructors, conjugacy invariance, complex bounds, and irreducible decomposition for representation characters.
- `Representation.IsLinearCharacter.one`, `Representation.IsLinearCharacter.apply_one`, `Representation.IsLinearCharacter.map_mul`, `Representation.IsLinearCharacter.mem_irreducibleCharacters`, `Representation.IsLinearCharacter.isRepCharacter`, `Representation.IsLinearCharacter.norm_apply_eq_one`: arithmetic, irreducibility, and unimodularity of linear characters.
- `Representation.apply_one_ne_zero_of_mem_irreducibleCharacters`, `Representation.sum_mul_inv_of_mem_irreducibleCharacters`, `Representation.sum_norm_sq_of_mem_irreducibleCharacters`, `Representation.sum_mul_eq_zero_of_isRepCharacter_of_sum_eq_zero`, `Representation.mul_sum_eq_zero_of_isRepCharacter_of_sum_eq_zero`, `Representation.finsum_mul_eq_zero_of_isRepCharacter_of_finsum_eq_zero`, `Representation.finsum_left_mul_eq_zero_of_isRepCharacter_of_finsum_eq_zero`: character convolution, squared-norm identity, and idempotent subgroup character vanishing.

**Literature-linked results**

- *theorem, exact match* — Unimodularity and irreducibility of linear characters, Schur orthogonality/convolution identity, and character vanishing on zero-sum coset averages. (6 declarations; Serre 1977; Isaacs 1976; James & Liebeck 2001)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [James & Liebeck 2001](https://doi.org/10.1017/cbo9780511814532), *Representations and Characters of Groups*


### Random-Walk Spectral Correspondence, Hermitian Bounds, and Non-Abelian $S_3$ Witnesses

`PaperLib.RepresentationTheory.Character.WalkSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Character/WalkSpectrum.lean) · 22 public theorems · 14 definitions · 1,404 lines

This module proves the complete general spectral correspondence for right- and left-invariant random walks on arbitrary (possibly non-abelian) finite groups, derives central diagonalization and Hermitian spectral convergence bounds for symmetric walks, and instantiates concrete non-abelian witnesses on $S_3 = \mathrm{Equiv.Perm}(\mathrm{Fin}\,3)$.

**Main declarations**

- `Representation.charpoly_fourierTransform_leftRegular`, `Representation.charpoly_rightWalkMatrix`, `Representation.charpoly_leftWalkMatrix`: exact characteristic-polynomial factorization $\chi_{P_f}(X) = \chi_{L_f}(X) = \prod_{i \in I} \chi_{\widehat{f}(\rho_i)}(X)^{d_i}$.
- `Representation.hasEigenvalue_rightWalkMatrix_iff`, `Representation.hasEigenvalue_leftWalkMatrix_iff`, `Representation.mem_spectrum_rightWalkMatrix_iff`: exact eigenvalue and spectrum correspondence.
- `Representation.rootMultiplicity_charpoly_rightWalkMatrix`, `Representation.finrank_eigenspace_rightWalkMatrix`, `Representation.finrank_eigenspace_leftWalkMatrix`: algebraic and geometric multiplicity formulas on arbitrary finite groups.
- `Representation.charpoly_rightWalkMatrix_of_isConjInvariant`, `Representation.hasEigenvalue_rightWalkMatrix_iff_of_isConjInvariant`, `Representation.finrank_eigenspace_rightWalkMatrix_of_isConjInvariant`, `Representation.peterWeylRightMatrix_diagonalize_of_isConjInvariant`: central walk spectrum and unitary diagonalization.
- `Representation.isHermitian_toMatrix_fourierTransform`, `Representation.im_eq_zero_of_hasEigenvalue_fourierTransform`, `Representation.im_eq_zero_of_hasEigenvalue_rightWalkMatrix`, `Representation.norm_le_one_of_hasEigenvalue_fourierTransform`, `Representation.norm_le_one_of_hasEigenvalue_rightWalkMatrix`, `Representation.diaconis_shahshahani_upper_bound_symmetric_eigenvalues`, `Representation.diaconis_shahshahani_upper_bound_spectral_gap`: reality, contraction, and Hermitian spectral convergence bounds.
- `Representation.witness_s3_lazy_transpositions`, `Representation.witness_s3_two_swaps`: concrete central and non-central witnesses on $S_3$.

**Literature-linked results**

- *theorem, exact match* — Exact characteristic-polynomial factorization of finite-group random-walk matrices into irreducible Fourier blocks, reality and unit-disk bounds for symmetric walks, and eigenvalue/spectral-gap forms of the Diaconis-Shahshahani bound. (12 declarations; Diaconis 1988; Diaconis & Shahshahani 1981; Terras 1999; Ceccherini-Silberstein, Scarabotti & Tolli 2008)

**Sources**: [Diaconis 1988](https://doi.org/10.1214/lnms/1215467407), *Group representations in probability and statistics*; [Diaconis & Shahshahani 1981](https://doi.org/10.1007/bf00535487), *Generating a random permutation with random transpositions*; [Terras 1999](https://doi.org/10.1017/cbo9780511626265), *Fourier Analysis on Finite Groups and Applications*; [Ceccherini-Silberstein, Scarabotti & Tolli 2008](https://doi.org/10.1017/cbo9780511619823), *Harmonic Analysis on Finite Groups*; [Babai 1979](https://doi.org/10.1016/0095-8956(79)90079-0), *Spectra of Cayley graphs*


