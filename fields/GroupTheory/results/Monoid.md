# Monoid

Area `PaperLib.GroupTheory.Monoid` of DeepMind's PaperLib: 21 modules, 1,282 public theorems, 260 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ActionCatNerveMonoidInterop/ActionSimplicialNerve` | 78 | Naturality of Action Category Maps, Simplicial Nerves, and Partial Categories |
| `AlmeidaCharacterization` | 18 | Almeida and Tesson–Thérien Characterizations of $\mathbf{DS}$ and $\mathbf{DA}$ |
| `BruhatIdealHeckeInterop/DualBruhatSubmodule` | 94 | Bruhat Order Ideals, Longest-Element Duality, and `0`-Hecke Submodule Bridges |
| `Kiselman/Basic` | 55 | Kiselman Monoids: Defining Presentation, Shortening Identities, Functoriality, and Duality |
| `Kiselman/Extremal` | 29 | Exponential Multiplicity Bounds, Finiteness, and Extremal-Letter Cancellation in Kiselman Monoids |
| `Kiselman/NormalForm` | 90 | Convergent Deletion Rewriting, Canonical Words, and Content in Kiselman Monoids |
| `Kiselman/Structure` | 83 | Kiselman Monoids: Subset Idempotents, Zero Element, and Automorphism Rigidity |
| `PseudovarietiesDA` | 42 | Finite Monoid Pseudovarieties $\mathbf{A}$, $\mathbf{DA}$, $\mathbf{DO}$, and $\mathbf{DS}$ |
| `ReesQuotient/TranslationMedial` | 52 | Translations, Regular Congruence Probabilities, Retract Ideal Extensions, and Mediality |
| `RegularElement` | 23 | Regular Elements, Green's $\mathcal{J}$-Preorder, and Unions of Subgroups in Monoids |
| `Rewriting/Complexity` | 101 | Rewriting Complexity, Derivational Depth, Word Distance, and Dehn Functions |
| `Rewriting/DehnAlgorithm` | 44 | Dehn Presentations, Greendlinger–Dehn Shortening, and Dehn's Algorithm for the Word Problem |
| `Rewriting/KnuthBendix` | 65 | Levi's Word Splitting, Overlap and Inclusion Critical Pairs, and the Knuth–Bendix Theorem |
| `Rewriting/SignedMonoid` | 76 | Signed Alphabets, Free-Group Cancellation Rewriting, and Monoid Presentations of Groups |
| `Rewriting/StringRewriting` | 164 | String Rewriting Systems, Thue Congruence, Admissible Termination, and Normal-Form Transversals |
| `Rewriting/StringTietze` | 50 | Elementary Tietze Transformations for String Rewriting Systems |
| `SturmianChristolGreenRees/ChristolGreenRees` | 38 | Christol's Ore-Subspace Theorem and the Rees–Suschkewitsch Representation |
| `SturmianChristolGreenRees/SturmianBalancedWord` | 43 | Fine–Wilf Periodicity, Morse–Hedlund Theorem, and Sturmian Balanced Words |
| `SyntacticVarietyEilenberg/AperiodicSyntacticVariety` | 68 | Aperiodic Finite Monoids, Syntactic Monoids, and Eilenberg Pseudovarieties |
| `SyntacticVarietyEilenberg/MonoidKrohnRhodes` | 27 | Iterated Monoid Wreath Products and the Monoid Krohn–Rhodes Theorem |
| `SyntacticVarietyEilenberg/ReesSuschkewitschMatrix` | 42 | Rees $0$-Matrix Semigroups and the Rees–Suschkewitsch Theorem |

### Naturality of Action Category Maps, Simplicial Nerves, and Partial Categories

`PaperLib.GroupTheory.Monoid.ActionCatNerveMonoidInterop.ActionSimplicialNerve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Monoid/ActionCatNerveMonoidInterop/ActionSimplicialNerve.lean) · 78 public theorems · 3 definitions · 1,368 lines

This module develops the coordinate bridge between `CategoryTheory.ActionCategory.map`, `TauCeti.ActionGroupoid.nerveEquiv`, Mathlib's simplicial nerve `CategoryTheory.nerve`, and single-sorted partial categories `CategoryTheory.PartialCategory.ofSmallCategory`.

**Main declarations**

- `CategoryTheory.ActionNervePartialInterop.nerveCoordsMap`: action of an equivariant map on nerve coordinates `X × (Fin n → M) → Y × (Fin n → N)`.
- `CategoryTheory.ActionNervePartialInterop.actionCategory_map_nerveEquiv_natural`: naturality of `TauCeti.ActionGroupoid.nerveEquiv` with respect to `ActionCategory.map` and `nerveMap`.
- `CategoryTheory.ActionNervePartialInterop.nerveEquiv_δ_zero`, `CategoryTheory.ActionNervePartialInterop.nerveEquiv_δ_last`, `CategoryTheory.ActionNervePartialInterop.nerveEquiv_δ_inner`, `CategoryTheory.ActionNervePartialInterop.nerveEquiv_σ`: explicit simplicial face and degeneracy formulas in `nerveEquiv` coordinates for arbitrary monoid actions.
- `CategoryTheory.ActionNervePartialInterop.nerveEquiv_lowDegree_oneTwoSimplex_simp`: low-degree vertex, label, and face summary for `1`- and `2`-simplices.
- `CategoryTheory.ActionNervePartialInterop.faithful_actionCategory_map_of_injective`, `CategoryTheory.ActionNervePartialInterop.injective_mapComposableArrows_iff`, `CategoryTheory.ActionNervePartialInterop.injective_mapComposableArrows_zero_iff`, `CategoryTheory.ActionNervePartialInterop.injective_mapComposableArrows_succ_iff`, `CategoryTheory.ActionNervePartialInterop.full_map_nerve_oneSimplex_lift_iff`, `CategoryTheory.ActionNervePartialInterop.range_mapComposableArrows_inclusion_of_slice`, `CategoryTheory.ActionNervePartialInterop.singleObjFunctor_nerveEquiv`, `CategoryTheory.ActionNervePartialInterop.nerve_two_faces_partialCategory_comp`: faithfulness, injectivity on composable arrows, slice characterizations, fixed-point classifying nerves, and partial-category composition matching `(δ 2, δ 0, δ 1)`.
- `CategoryTheory.ActionNervePartialInterop.finiteCyclicAction_partialNerve_witness`: concrete `[Nontrivial]` cyclic action witness on orders `2` and `4` comparing slice fullness with a faithful non-full quotient action map.

**Sources**: Riehl 2017, *Category Theory in Context*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### Almeida and Tesson–Thérien Characterizations of $\mathbf{DS}$ and $\mathbf{DA}$

`PaperLib.GroupTheory.Monoid.AlmeidaCharacterization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Monoid/AlmeidaCharacterization.lean) · 18 public theorems · 2 definitions · 996 lines

This module proves Almeida's characterization of finite monoids outside the pseudovariety $\mathbf{DS}$ via morphic recognition of the binary languages $(ab)^*$ and $(ab + b)^*$, its aperiodic specialization to $\mathbf{A} \setminus \mathbf{DA}$ (Tesson and Thérien, 2001), and a single-element acceptance upgrade on balanced binary words, under standard Lean axioms.

**Main definitions**

- `PaperLib.Language.altABStar`: the alternating binary language $(ab)^*$ over `Bool` (`false = a`, `true = b`).
- `PaperLib.Language.altABBStar`: the binary language $(ab + b)^*$ over `Bool`.

**Main results**

- `PaperLib.Language.mem_altABBStar_iff_mem_altABStar_of_count_eq`: on binary words with equally many `false` and `true` letters, membership in $(ab + b)^*$ coincides with membership in $(ab)^*$.
- `PaperLib.Monoid.not_isInDS_iff_recognizes_altABStar_or_altABBStar`: Almeida's theorem (1994, Exercise 8.1.6): `M ∉ DS` iff some morphism `FreeMonoid Bool →* M` recognizes $(ab)^*$ or $(ab + b)^*$.
- `PaperLib.Monoid.not_isInDA_iff_recognizes_altABStar_or_altABBStar`: Tesson and Thérien's lemma (2001, Lemma 10) for finite aperiodic monoids.
- `PaperLib.Monoid.exists_singleton_acceptor_altABStar_of_not_isInDS`: for every finite monoid `M ∉ DS`, there exist `θ : FreeMonoid Bool →* M` and a single element `m₀ : M` deciding $(ab)^*$ on all nonempty balanced words (`w.count false = w.count true`).

**Sources**: [Almeida 1995](https://doi.org/10.1142/2481), *Finite Semigroups and Universal Algebra*


### Bruhat Order Ideals, Longest-Element Duality, and `0`-Hecke Submodule Bridges

`PaperLib.GroupTheory.Monoid.BruhatIdealHeckeInterop.DualBruhatSubmodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Monoid/BruhatIdealHeckeInterop/DualBruhatSubmodule.lean) · 94 public theorems · 27 definitions · 1,292 lines

This module bridges Bruhat order ideals, longest-element Bruhat duality, and covering relations (`PaperLib.CoxeterSystem.IsBruhatIdeal`, `PaperLib.CoxeterSystem.longestDual`, `PaperLib.CoxeterSystem.dualBruhatIdeal`, `CoxeterSystem.BruhatCovBy`) with the `q = 0` Demazure / `0`-Hecke specialization (`CoxeterSystem.demazureLeftStep`, `CoxeterSystem.demazureRightStep`, `CoxeterSystem.demazureMul`, `CoxeterSystem.demazureProd`, `CoxeterSystem.heckeLeftMatrix`) directly on `W →₀ R` and its `0`-Hecke operator subalgebras under standard Lean axioms.

**Main declarations**

- **`0`-Hecke specialization on `W →₀ R`**: `heckeZeroLeftPi`, `heckeZeroRightPi`, `heckeZeroLeftBar`, `heckeZeroLeftOp`, `heckeZeroRightOp`, `heckeLeftMatrix_zero_mul_self`, `heckeRightMatrix_zero_mul_self`, `commute_heckeZeroLeftPi_heckeZeroRightPi`, `commute_heckeZeroLeftSubalgebra_heckeZeroRightSubalgebra`, braid relations, and `heckeZero_monoid_idempotent_law`.
- **Bruhat upper sets & longest-element duality**: `IsBruhatUpperSet`, `principalBruhatUpperSet`, `isBruhatUpperSet_compl_iff`, `isBruhatIdeal_compl_iff`, `longestDualEquiv`, `longestDualOrderIso`, `longestDual_bruhatAntiIso_cover`, and `w₀ • Θ` left-translation theorems.
- **`0`-Hecke submodule & subalgebra stability**: `heckeZeroUpperSubmodule`, `heckeZeroLeftOp_mem_heckeZeroUpperSubmodule`, `heckeZeroRightOp_mem_heckeZeroUpperSubmodule`, `heckeZeroLeftSubalgebra_mem_heckeZeroUpperSubmodule`, `heckeZeroRightSubalgebra_mem_heckeZeroUpperSubmodule`, `bruhatUpperSet_heckeZeroInvariant`, and `bruhatUpperSet_heckeZeroSubalgebraInvariant`.
- **Dual quotient filtration isomorphisms**: `heckeZeroUpperQuotientEquivFinsupp`, `heckeZeroCoidealQuotientEquivFinsupp`, `heckeZeroDualSubmoduleEquivFinsupp`, `heckeZeroDualSubmoduleEquivQuotient`, `heckeZeroQuotientLeftHom`, `heckeZeroQuotientRightHom`, `heckeZeroCoidealFactor`, `heckeZeroFiltrationStepEquivDualStep`, `heckeZeroDualStepEquivKerFactor`, and balanced-ideal theorems.

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Norton 1979](https://doi.org/10.1017/s1446788700012453), *0-Hecke algebras*


### Kiselman Monoids: Defining Presentation, Shortening Identities, Functoriality, and Duality

`PaperLib.GroupTheory.Monoid.Kiselman.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Monoid/Kiselman/Basic.lean) · 55 public theorems · 13 definitions · 591 lines

Foundations of the Kiselman monoid `PaperLib.KiselmanMonoid α` over an arbitrary linearly ordered alphabet `α`, defined as the presented monoid generated by idempotents `i` (`i ∈ α`) subject to the absorption relations `i * j * i = i * j` and `j * i * j = i * j` for `j < i`. When `α = Fin n`, `PaperLib.KiselmanMonoid (Fin n)` is Kiselman's monoid `K_n`.

**Main declarations**

- `PaperLib.KiselmanRel`, `PaperLib.kiselmanRel_iff`: defining relations of the Kiselman monoid on `FreeMonoid α`.
- `PaperLib.KiselmanMonoid`, `PaperLib.KiselmanMonoid.mk`, `PaperLib.KiselmanMonoid.of`: presented Kiselman monoid, quotient epimorphism from `FreeMonoid α`, and generator embedding `α → PaperLib.KiselmanMonoid α`.
- `PaperLib.KiselmanMonoid.of_mul_of_self`, `PaperLib.KiselmanMonoid.isIdempotentElem_of`, `PaperLib.KiselmanMonoid.of_mul_of_mul_of_of_gt`, `PaperLib.KiselmanMonoid.of_mul_of_mul_of_of_lt`: defining generator identities in `PaperLib.KiselmanMonoid α`.
- `PaperLib.KiselmanMonoid.IsKiselmanMap`, `PaperLib.KiselmanMonoid.lift`, `PaperLib.KiselmanMonoid.homEquiv`: universal property of `PaperLib.KiselmanMonoid α` for maps into an arbitrary monoid `M`.
- `PaperLib.KiselmanMonoid.of_mul_mk_mul_of_of_forall_lt`, `PaperLib.KiselmanMonoid.of_mul_mk_mul_of_of_forall_gt`: Kudryavtseva–Mazorchuk word-shortening lemmas.
- `PaperLib.KiselmanMonoid.mapEmb`, `PaperLib.KiselmanMonoid.mapOrderIso`: covariance along `β ↪o α` and `β ≃o α`.
- `PaperLib.KiselmanMonoid.dualAntiEquiv`, `PaperLib.KiselmanMonoid.finRevOrderIso`, `PaperLib.KiselmanMonoid.finAntiEquiv`: order-dual anti-isomorphism `PaperLib.KiselmanMonoid α ≃* (PaperLib.KiselmanMonoid αᵒᵈ)ᵐᵒᵖ` and involutive antiautomorphism `τ` on `PaperLib.KiselmanMonoid (Fin n)` sending `of i ↦ op (of i.rev)`.

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Ganyushkin & Mazorchuk 2008](https://doi.org/10.1007/978-1-84800-281-4), *Classical Finite Transformation Semigroups*; [Kiselman 2002](https://doi.org/10.1090/s0002-9947-02-02915-x), *A semigroup of operators in convexity theory*; [Kudryavtseva & Mazorchuk 2005](https://openalex.org/W1691327491), *On Kiselman's semigroup*


### Exponential Multiplicity Bounds, Finiteness, and Extremal-Letter Cancellation in Kiselman Monoids

`PaperLib.GroupTheory.Monoid.Kiselman.Extremal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Monoid/Kiselman/Extremal.lean) · 29 public theorems · 2 definitions · 1,006 lines

Sharp exponential letter-multiplicity bounds for canonical words over an arbitrary linearly ordered alphabet `α`, finiteness of `PaperLib.KiselmanMonoid α` for finite `α`, exact low-rank enumerations and cardinalities for `PaperLib.KiselmanMonoid (Fin 0)`, `PaperLib.KiselmanMonoid (Fin 1)`, and `PaperLib.KiselmanMonoid (Fin 2)`, extremal-letter canonical prefix preservation, and erasure cancellation injectivity.

**Main declarations**

- `PaperLib.KiselmanMonoid.count_le_two_pow_card_filter_lt`, `PaperLib.KiselmanMonoid.count_le_two_pow_card_filter_gt`, `PaperLib.KiselmanMonoid.count_le_two_pow_toFinset_Iio`, `PaperLib.KiselmanMonoid.count_le_two_pow_toFinset_Ioi`: sharp predecessor and successor multiplicity bounds on canonical words over an arbitrary linearly ordered alphabet.
- `PaperLib.KiselmanMonoid.count_le_two_pow_card_lt`, `PaperLib.KiselmanMonoid.count_le_two_pow_card_gt`, `PaperLib.KiselmanMonoid.count_le_two_pow_min_card`, `PaperLib.KiselmanMonoid.length_le_sum_two_pow_min`: multiplicity and total word-length bounds over a finite linearly ordered alphabet.
- `PaperLib.KiselmanMonoid.count_le_two_pow_val`, `PaperLib.KiselmanMonoid.count_le_two_pow_sub`, `PaperLib.KiselmanMonoid.count_le_two_pow_min_fin`: rank-`n` letter-multiplicity bounds on `FreeMonoid (Fin n)`.
- `PaperLib.KiselmanMonoid.count_eq_zero_or_one_of_forall_le`, `PaperLib.KiselmanMonoid.count_bot_le_one`, `PaperLib.KiselmanMonoid.count_eq_zero_or_one_of_forall_ge`, `PaperLib.KiselmanMonoid.count_top_le_one`: at-most-once occurrence of minimal and maximal letters in canonical words.
- `PaperLib.KiselmanMonoid.finite_canonicalSubtype`, `PaperLib.KiselmanMonoid.instFintypeCanonicalSubtype`, `PaperLib.KiselmanMonoid.instFintype`, `PaperLib.KiselmanMonoid.instFinite`, `PaperLib.KiselmanMonoid.card_eq_card_canonical`: finiteness of canonical words and of `PaperLib.KiselmanMonoid α` for finite `α`.
- `PaperLib.KiselmanMonoid.instUniqueOfIsEmpty`, `PaperLib.KiselmanMonoid.card_fin_zero`, `PaperLib.KiselmanMonoid.isCanonicalWord_fin_one_iff`, `PaperLib.KiselmanMonoid.univ_fin_one`, `PaperLib.KiselmanMonoid.card_fin_one`, `PaperLib.KiselmanMonoid.isCanonicalWord_fin_two_iff`, `PaperLib.KiselmanMonoid.univ_fin_two`, `PaperLib.KiselmanMonoid.card_fin_two`: low-rank canonical-word classifications and exact cardinalities `|K_0| = 1`, `|K_1| = 2`, and `|K_2| = 5`.
- `PaperLib.KiselmanMonoid.exists_sublist_can_mul_of_forall_gt`, `PaperLib.KiselmanMonoid.exists_sublist_can_mul_bot_mul`, `PaperLib.KiselmanMonoid.exists_eq_mul_bot_mul_of_can_mul_eq`, `PaperLib.KiselmanMonoid.eq_of_mk_mul_eq_of_isCanonicalWord_bot`, `PaperLib.KiselmanMonoid.mk_mul_ne_of_ne_of_isCanonicalWord_bot`: extremal-letter canonical prefix preservation and erasure cancellation injectivity for a least element.

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Ganyushkin & Mazorchuk 2008](https://doi.org/10.1007/978-1-84800-281-4), *Classical Finite Transformation Semigroups*; [Kiselman 2002](https://doi.org/10.1090/s0002-9947-02-02915-x), *A semigroup of operators in convexity theory*; [Kudryavtseva & Mazorchuk 2005](https://openalex.org/W1691327491), *On Kiselman's semigroup*; [Collina & D'Andrea 2014](https://doi.org/10.1007/s10801-014-0569-7), *A graph-dynamical interpretation of Kiselman's semigroups*


### Convergent Deletion Rewriting, Canonical Words, and Content in Kiselman Monoids

`PaperLib.GroupTheory.Monoid.Kiselman.NormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Monoid/Kiselman/NormalForm.lean) · 90 public theorems · 17 definitions · 1,120 lines

Convergence of the Kudryavtseva–Mazorchuk right/left deletion string rewriting system on `FreeMonoid α` for an arbitrary linearly ordered alphabet `α`, normal-form theory of canonical words, unique minimal-length representatives, scattered-subword bounds, the content homomorphism to `(Finset α, ∪)`, injectivity of functorial maps along order embeddings, parabolic submonoid isomorphisms, and canonical-word symmetry under order reversal.

**Main declarations**

- `PaperLib.KiselmanMonoid.RightDelRule`, `PaperLib.KiselmanMonoid.LeftDelRule`, `PaperLib.KiselmanMonoid.StepRule`, `PaperLib.KiselmanMonoid.RightStep`, `PaperLib.KiselmanMonoid.LeftStep`, `PaperLib.KiselmanMonoid.Step`, `PaperLib.KiselmanMonoid.StepsTo`, `PaperLib.KiselmanMonoid.IsCanonicalWord`, `PaperLib.KiselmanMonoid.equivClass`.
- `PaperLib.KiselmanMonoid.isCanonicalWord_iff_isRewriteIrreducible`, `PaperLib.KiselmanMonoid.isLengthReducing_stepRule`, `PaperLib.KiselmanMonoid.isTerminatingSystem_stepRule`, `PaperLib.KiselmanMonoid.isLocallyConfluentSystem_stepRule`, `PaperLib.KiselmanMonoid.isConvergentSystem_stepRule`, `PaperLib.KiselmanMonoid.conGen_stepRule_eq`, `PaperLib.KiselmanMonoid.mk_eq_mk_iff_thueEquiv`.
- `PaperLib.KiselmanMonoid.can`, `PaperLib.KiselmanMonoid.toCanonicalWord`, `PaperLib.KiselmanMonoid.canonicalEquiv`, `PaperLib.KiselmanMonoid.existsUnique_minimal_length_mem_equivClass`, `PaperLib.KiselmanMonoid.can_sublist`.
- `PaperLib.KiselmanMonoid.content`, `PaperLib.KiselmanMonoid.mapEmb_injective`, `PaperLib.KiselmanMonoid.mem_closure_image_of_iff`, `PaperLib.KiselmanMonoid.submonoidClosureEquiv`, `PaperLib.KiselmanMonoid.finsetClosureEquiv`, `PaperLib.KiselmanMonoid.isCanonicalWord_map_orderDual_iff`, `PaperLib.KiselmanMonoid.isCanonicalWord_map_finRev_iff`.

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Holt, Rees & Röver 2017](https://doi.org/10.1017/9781316588246), *Groups, Languages and Automata*; [Kudryavtseva & Mazorchuk 2005](https://openalex.org/W1691327491), *On Kiselman's semigroup*; [Kiselman 2002](https://doi.org/10.1090/s0002-9947-02-02915-x), *A semigroup of operators in convexity theory*; [Collina & D'Andrea 2014](https://doi.org/10.1007/s10801-014-0569-7), *A graph-dynamical interpretation of Kiselman's semigroups*


### Kiselman Monoids: Subset Idempotents, Zero Element, and Automorphism Rigidity

`PaperLib.GroupTheory.Monoid.Kiselman.Structure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Monoid/Kiselman/Structure.lean) · 83 public theorems · 6 definitions · 1,033 lines

Complete algebraic structure theory of idempotents, the two-sided zero element, multiplicative irreducibles, and automorphism/antiautomorphism rigidity for the Kiselman monoid `PaperLib.KiselmanMonoid α` over a linearly ordered alphabet `α` (Kudryavtseva–Mazorchuk, Propositions 11 and 20).

**Main declarations**

- `PaperLib.KiselmanMonoid.idemWord`, `PaperLib.KiselmanMonoid.idem`: strictly decreasing subset word `e_X` in `FreeMonoid α` and its image in `PaperLib.KiselmanMonoid α` for `X : Finset α`.
- `PaperLib.KiselmanMonoid.leftStep_of_mul_idemWord`, `PaperLib.KiselmanMonoid.rightStep_idemWord_mul_of`, `PaperLib.KiselmanMonoid.stepsTo_mul_idemWord`, `PaperLib.KiselmanMonoid.stepsTo_idemWord_mul`, `PaperLib.KiselmanMonoid.mk_mul_idem_of_subset`, `PaperLib.KiselmanMonoid.idem_mul_of_subset`, `PaperLib.KiselmanMonoid.isCanonicalWord_idemWord_mul_iff`: two-sided deletion absorption by `idemWord Y` and `idem Y`.
- `PaperLib.KiselmanMonoid.zeroWord`, `PaperLib.KiselmanMonoid.zeroElem`, `PaperLib.KiselmanMonoid.zeroElem_mul`, `PaperLib.KiselmanMonoid.mul_zeroElem`, `PaperLib.KiselmanMonoid.finAntiEquiv_zeroElem`, `PaperLib.KiselmanMonoid.idemWord_univ_erase_zero_mul_of`, `PaperLib.KiselmanMonoid.idem_univ_erase_zero_mul_of`: canonical zero word and two-sided absorbing element `f` when `[Fintype α]`, together with its invariance under `finAntiEquiv n`.
- `PaperLib.KiselmanMonoid.eq_idem_content_of_isIdempotentElem`, `PaperLib.KiselmanMonoid.isIdempotentElem_iff`, `PaperLib.KiselmanMonoid.idemEquiv`, `PaperLib.KiselmanMonoid.natCard_idempotents`: Kudryavtseva–Mazorchuk classification of idempotents `Finset α ≃ {x : KiselmanMonoid α // IsIdempotentElem x}` and cardinality `2 ^ Fintype.card α` over finite alphabets.
- `PaperLib.KiselmanMonoid.of_injective`, `PaperLib.KiselmanMonoid.mul_ne_one_of_left`, `PaperLib.KiselmanMonoid.mul_ne_one_of_right`, `PaperLib.KiselmanMonoid.nonunitsSubsemigroup`, `PaperLib.KiselmanMonoid.eq_one_or_eq_of_of_content_subset_singleton`, `PaperLib.KiselmanMonoid.isMulIrreducible_iff_mem_range_of`, `PaperLib.KiselmanMonoid.of_mul_of_mul_of_eq_of_mul_of_iff`: non-unit subsemigroup `K_α \ {1}` and intrinsic recovery of generators and the alphabet order purely from monoid multiplication.
- `PaperLib.KiselmanMonoid.exists_orderIso_eq_mapOrderIso`, `PaperLib.KiselmanMonoid.eq_refl_of_mulEquiv`, `PaperLib.KiselmanMonoid.instUniqueMulEquiv`, `PaperLib.KiselmanMonoid.eq_finAntiEquiv`, `PaperLib.KiselmanMonoid.instUniqueFinAntiEquiv`: complete rigidity of automorphisms over finite linear orders and uniqueness of the reversal antiautomorphism on `PaperLib.KiselmanMonoid (Fin n)`.

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Ganyushkin & Mazorchuk 2008](https://doi.org/10.1007/978-1-84800-281-4), *Classical Finite Transformation Semigroups*; [Kudryavtseva & Mazorchuk 2005](https://openalex.org/W1691327491), *On Kiselman's semigroup*; [Kiselman 2002](https://doi.org/10.1090/s0002-9947-02-02915-x), *A semigroup of operators in convexity theory*


### Finite Monoid Pseudovarieties $\mathbf{A}$, $\mathbf{DA}$, $\mathbf{DO}$, and $\mathbf{DS}$

`PaperLib.GroupTheory.Monoid.PseudovarietiesDA` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Monoid/PseudovarietiesDA.lean) · 42 public theorems · 13 definitions · 981 lines

This module develops the finite-monoid pseudovarieties $\mathbf{A}$ (aperiodic monoids), $\mathbf{DA}$ (monoids whose regular $\mathcal{D}$-classes are aperiodic semigroups), $\mathbf{DO}$ (monoids whose regular $\mathcal{D}$-classes are orthodox semigroups), and $\mathbf{DS}$ (monoids whose regular $\mathcal{D}$-classes are subsemigroups), defined by their canonical $\omega$-power equations, together with deterministic semiautomata and their transition monoids, under standard Lean axioms.

**Main definitions**

- `PaperLib.Monoid.IsAperiodicMonoid`: finite monoids satisfying `x ^ (ω + 1) = x ^ ω`.
- `PaperLib.Monoid.IsInDA`: finite monoids satisfying `(x * y) ^ ω * x * (x * y) ^ ω = (x * y) ^ ω`.
- `PaperLib.Monoid.IsInDO`: finite monoids satisfying `(x * y) ^ ω * (y * x) ^ ω * (x * y) ^ ω = (x * y) ^ ω`.
- `PaperLib.Monoid.IsInDS`: finite monoids satisfying `((x * y) ^ ω * (y * x) ^ ω * (x * y) ^ ω) ^ ω = (x * y) ^ ω`.
- `PaperLib.Monoid.jAbove`: the $\mathcal{J}$-upper set `{s : M | ∃ u v, u * s * v = e}` of `e : M`.
- `PaperLib.Monoid.Semiautomaton`: deterministic semiautomata `(Q, A, δ)` with transition monoid `TransitionMonoid` and counter-freeness predicate `IsCounterFree`.

**Main results**

- `PaperLib.Monoid.IsInDA.isAperiodicMonoid`, `PaperLib.Monoid.IsInDA.isInDO`, `PaperLib.Monoid.IsInDO.isInDS`: the inclusions $\mathbf{DA} \subseteq \mathbf{A}$ and $\mathbf{DA} \subseteq \mathbf{DO} \subseteq \mathbf{DS}$.
- `PaperLib.Monoid.isInDS_and_isAperiodic_iff_isInDA`, `PaperLib.Monoid.isInDO_and_isAperiodic_iff_isInDA`: collapse under aperiodicity ($\mathbf{DS} \cap \mathbf{A} = \mathbf{DO} \cap \mathbf{A} = \mathbf{DA}$).
- `PaperLib.Monoid.IsInDA.idem_sandwich`, `PaperLib.Monoid.IsInDA.idem_sandwich_mul`: local idempotent absorption in $\mathbf{DA}$.
- `PaperLib.Monoid.IsInDO.sandwich_mul`, `PaperLib.Monoid.IsInDO.idem_sandwich_idem`: orthodox sandwich homomorphism into the maximal subgroup $H_e$ in $\mathbf{DO}$.
- `PaperLib.Monoid.Semiautomaton.isCounterFree_iff_isAperiodicMonoid`: McNaughton--Papert equivalence between counter-free semiautomata and aperiodic transition monoids.
- `PaperLib.Monoid.Semiautomaton.not_isInDA_iff_forbiddenPattern`: 5-state forbidden-pattern characterization of deterministic semiautomata whose transition monoid lies outside $\mathbf{DA}$.

**Sources**: [Thierrin 1976](https://doi.org/10.1007/bf02194922), *Regular prefix codes and right power-bounded languages*; [Straubing 2002](https://doi.org/10.1142/9789812776884_0020), *FINITE SEMIGROUPS AND THE LOGICAL DESCRIPTION OF REGULAR LANGUAGES*; [McNaughton & Papert 1971](https://zbmath.org/?q=an:0232.94024), *Counter-Free Automata*; [Almeida 1995](https://doi.org/10.1142/2481), *Finite Semigroups and Universal Algebra*


### Translations, Regular Congruence Probabilities, Retract Ideal Extensions, and Mediality

`PaperLib.GroupTheory.Monoid.ReesQuotient.TranslationMedial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Monoid/ReesQuotient/TranslationMedial.lean) · 52 public theorems · 20 definitions · 1,248 lines

This module develops the theory of left and right translations of semigroups, the kernel congruences of the left and right regular representations, coincidence probabilities of congruences on finite magmas and semigroups, retract ideal extensions of left zero semigroups by null semigroups, quotient criteria for mediality and one-sided commutativity, and the classification of two-element left commutative semigroups, all proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Semigroup.IsRightTranslation`, `PaperLib.Semigroup.IsLeftTranslation`, `PaperLib.Semigroup.LeftTranslation`, `PaperLib.Semigroup.innerLeftTranslation`, `PaperLib.Semigroup.leftRegHom`, `PaperLib.Semigroup.leftRegCon`: left and right translation predicates, the left translation monoid, and the left regular kernel congruence.
- `PaperLib.MulEquiv.rightRegConQuotient`, `PaperLib.MulEquiv.leftRegConQuotient`: functoriality of right and left regular quotients under multiplicative equivalences.
- `PaperLib.Con.coincidenceProb`, `PaperLib.Semigroup.rightRegProb`: congruence coincidence probability on finite magmas and right regular coincidence probability on finite semigroups.
- `PaperLib.Semigroup.TwoSidedIdeal.reesCon`, `PaperLib.Semigroup.IsSemilatticeSemigroup`, `PaperLib.Semigroup.IsRetractLeftZeroByNull`: bundled Rees congruences, semilattices, and retract ideal extensions of left zero semigroups by null semigroups.
- `PaperLib.Semigroup.TwoElemSemilattice`, `PaperLib.Semigroup.TwoElemZeroSemigroup`, `PaperLib.Semigroup.TwoElemGroup`, `PaperLib.Semigroup.TwoElemRightZeroSemigroup`, `PaperLib.Semigroup.TwoElemRightZeroSemigroup.mulEquivRightZeroBool`: canonical models of the four isomorphism classes of two-element left commutative semigroups.

**Main results**

- `PaperLib.Semigroup.subsingleton_mul_rightRegCon_class`, `PaperLib.Semigroup.card_image_mul_rightRegCon_class`, `PaperLib.Semigroup.subsingleton_leftRegCon_class_mul`: translate bounds on regular congruence classes.
- `PaperLib.Con.one_div_card_le_coincidenceProb`, `PaperLib.Con.coincidenceProb_eq_one_div_card_iff`, `PaperLib.Con.coincidenceProb_eq_half_iff_of_card_eq_two`, `PaperLib.Semigroup.one_div_card_le_rightRegProb`, `PaperLib.Semigroup.rightRegProb_eq_one_div_card_iff`, `PaperLib.Semigroup.rightRegProb_eq_half_iff_of_card_eq_two`: Cauchy--Schwarz lower bounds and equipartition equality criteria for coincidence probabilities.
- `PaperLib.Semigroup.isNullSemigroup_reesQuotient_iff`, `PaperLib.Semigroup.isRetractLeftZeroByNull_iff_exists_retractIdealExtensionByNull`, `PaperLib.Semigroup.rightRegCon_eq_top_iff`, `PaperLib.Semigroup.rightRegCon_class_retract_of_mul_closed`, `PaperLib.Semigroup.retract_leftZero_extension_props`: characterization and structure of retract left-zero extensions by null semigroups.
- `PaperLib.Semigroup.isMedial_iff_quotient_rightRegCon_isLeftCommutative`, `PaperLib.Semigroup.isRightCommutative_iff_quotient_rightRegCon_comm`, `PaperLib.Semigroup.isMedial_iff_quotient_leftRegCon_isRightCommutative`, `PaperLib.Semigroup.isLeftCommutative_iff_quotient_leftRegCon_comm`, `PaperLib.Semigroup.not_isLeftCommutative_of_isLeftZeroSemigroup`, `PaperLib.Semigroup.two_elem_isLeftCommutative_classification`: quotient criteria for mediality and one-sided commutativity, and classification of two-element left commutative semigroups.

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic algebra. Groups, rings and fields*; [Rees 1940](https://doi.org/10.1017/s0305004100017436), *On semi-groups*


### Regular Elements, Green's $\mathcal{J}$-Preorder, and Unions of Subgroups in Monoids

`PaperLib.GroupTheory.Monoid.RegularElement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Monoid/RegularElement.lean) · 23 public theorems · 7 definitions · 528 lines

This module develops the basic algebraic theory of group-regular (strongly regular) elements, subgroups of monoids (subsets forming a group under the ambient multiplication), Green's $\mathcal{J}$-preorder, and the commuting divisibility relation in semigroups and monoids, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Semigroup.IsJBelow` and `PaperLib.Semigroup.JEquiv`: Green's $\mathcal{J}$-preorder and equivalence relation on a semigroup.
- `PaperLib.Monoid.IsRegular`: group-regularity of an element `s` of a monoid (`∃ t, s * s * t = s` and `t * s = s * t`).
- `PaperLib.Monoid.IsSubgroupSet`: a subset `G` of a monoid that forms a group under the ambient binary operation (with its own identity element `e ∈ G`).
- `PaperLib.Monoid.IsUnionOfSubgroups` and `PaperLib.Submonoid.IsUnionOfSubgroups`: a monoid (or submonoid) whose elements all belong to subgroups of itself.
- `PaperLib.Monoid.IsAbelianBelow` and `PaperLib.Monoid.IsAbelianStrictlyBelow`: the commuting divisibility relation `a ⊑ᴬ b` (`∃ c, Commute b c ∧ b * c = a`) and its strict part.

**Main results**

- `PaperLib.Monoid.isRegular_tfae`: in a finite monoid, `IsRegular s`, `∃ k > 1, s ^ k = s`, `∃ G, IsSubgroupSet G ∧ s ∈ G`, and `Semigroup.IsJBelow s (s * s)` are equivalent.
- `PaperLib.Monoid.isUnionOfSubgroups_iff_exists_pow_eq_self`: a finite monoid is a union of subgroups if and only if there is a uniform exponent `k > 1` with `s ^ k = s` for all `s`.
- `PaperLib.Monoid.isAbelianStrictlyBelow_mul_right_of_commute`: if `a, b, c` commute pairwise and `a * b * c ⊏ᴬ a * b`, then `a * c ⊏ᴬ a`.

**Sources**: [Larrauri & Živný 2024](https://doi.org/10.1145/3698106), *Solving Promise Equations over Monoids and Groups*; [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*


### Rewriting Complexity, Derivational Depth, Word Distance, and Dehn Functions

`PaperLib.GroupTheory.Monoid.Rewriting.Complexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Monoid/Rewriting/Complexity.lean) · 101 public theorems · 25 definitions · 1,406 lines

Flags: 4 formalization caveats

Complexity-theoretic infrastructure for string rewriting systems and finitely presented monoids on canonical `FreeMonoid`, `PresentedMonoid`, `ENat`, and `Asymptotics.IsTheta` carriers inside `namespace PaperLib.FreeMonoid`:

1. **Symmetrized rewriting and length-preserving systems (`symmRel`, `IsLengthPreserving`)**: symmetzed rule relations bridging `RewritesTo (symmRel R)` directly to `ThueEquiv R`, word-length invariance under length-preserving systems, and finiteness of fixed-length words and `ThueEquiv`-classes over finite alphabets.
2. **Explicit rewrite chains (`RewriteChain`)**: inductive step sequences carrying exact length and visited-word lists, concatenation, reversal under `symmRel R`, two-sided context and functorial pushforward maps, cycle-erasing shortcutting producing `Nodup` chains, and cardinality bounds in finite reachable sets.
3. **Derivational complexity, word distance, and Dehn functions (`derivDepth`, `derivComplexity`, `simpleRewriteDepth`, `rewriteDist`, `wordMaxDist`, `maxRewriteDist`, `dehnFunction`)**: canonical `ℕ∞`-valued derivational depth and complexity (`δ` and `Δ`), cycle-free depth (`γ`), word metric `rewriteDist`, fixed-length maximum distance (`Γ`), and Dehn function `D` with the length-preserving identity `dehnFunction R n = (Finset.range (n / 2 + 1)).sup (maxRewriteDist R)`.
4. **Dehn asymptotic dominance and equivalence (`DehnLe`, `DehnEquiv`, `DehnLt`)**: quasi-order `≼`, equivalence `~`, and strict dominance `≺` on functions `ℕ → ℝ`, bridged to `Asymptotics.IsTheta` (including `f ~ n log₂ n ↔ f =Θ[atTop] (n log₂ n)` for non-decreasing nonnegative `f`, the `Dehn`–`maxRewriteDist` transfer theorem, and `n ≺ n log₂ n ≺ n²`).

**Main declarations**

- `PaperLib.FreeMonoid.symmRel`, `PaperLib.FreeMonoid.IsLengthPreserving`, `PaperLib.FreeMonoid.IsLengthPreserving.finite_thueEquiv`.
- `PaperLib.FreeMonoid.RewriteChain`, `PaperLib.FreeMonoid.RewriteChain.length`, `PaperLib.FreeMonoid.RewriteChain.words`, `PaperLib.FreeMonoid.RewriteChain.Nodup`, `PaperLib.FreeMonoid.RewriteChain.exists_nodup_le`.
- `PaperLib.FreeMonoid.derivDepth`, `PaperLib.FreeMonoid.derivComplexity`, `PaperLib.FreeMonoid.simpleRewriteDepth`, `PaperLib.FreeMonoid.rewriteDist`, `PaperLib.FreeMonoid.wordMaxDist`, `PaperLib.FreeMonoid.maxRewriteDist`,
- `PaperLib.FreeMonoid.dehnFunction`, `PaperLib.FreeMonoid.IsLengthPreserving.dehnFunction_eq_sup_maxRewriteDist`.
- `PaperLib.FreeMonoid.DehnLe`, `PaperLib.FreeMonoid.DehnEquiv`, `PaperLib.FreeMonoid.DehnLt`, `PaperLib.FreeMonoid.dehnEquiv_nLog2_iff_isTheta`, `PaperLib.FreeMonoid.isTheta_nLog2_of_dehnFunction_maxRewriteDist`, `PaperLib.FreeMonoid.dehnLt_id_nLog2`, `PaperLib.FreeMonoid.dehnLt_nLog2_sq`.

**Sources**: Baader & Nipkow 1998, *Term Rewriting and All That*; Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Squier 1987](https://doi.org/10.1016/0022-4049(87)90129-0), *Word problems and a homological finiteness condition for monoids*; [Geser, Hofbauer & Waldmann 2004](https://doi.org/10.1007/s00200-004-0162-8), *Match-Bounded String Rewriting Systems*


### Dehn Presentations, Greendlinger–Dehn Shortening, and Dehn's Algorithm for the Word Problem

`PaperLib.GroupTheory.Monoid.Rewriting.DehnAlgorithm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Monoid/Rewriting/DehnAlgorithm.lean) · 44 public theorems · 11 definitions · 821 lines

Combinatorial small-cancellation / hyperbolic string rewriting on signed words over arbitrary alphabets: sound shortening rule sets, Dehn string rewriting systems, half-relator shortening rules, Dehn relator sets, termination and group-evaluation soundness, Dehn's linear-length reduction characterization of the word problem (`List.TFAE`), normal-closure agreement, positive free-group and cyclic-$2$ witnesses, unsymmetrized negative witness, and the sharp non-hyperbolic $\mathbb{Z}^2$ obstruction proving that the commutator presentation of $\mathbb{Z}^2$ admits no finite Dehn relator set.

**Main declarations**

- `PaperLib.FreeMonoid.IsSoundShorteningRuleSet`: binary relations `D` on `FreeMonoid (α × Bool)` strictly decreasing word length and preserving evaluation in `PresentedGroup S`.
- `PaperLib.FreeMonoid.dehnRel`: Dehn string rewriting system adjoining `D` to `freeGroupCancelRel α`.
- `PaperLib.FreeMonoid.dehnHalfRules`: half-relator shortening rule set `u * wordInv v ∈ R_D ∧ v.toList.length < u.toList.length` attached to `R_D`.
- `PaperLib.FreeMonoid.IsDehnRelatorSet`: Dehn relator sets satisfying relator soundness in `PresentedGroup S` and the Greendlinger–Dehn shortening property on nonempty freely reduced identity words.
- `PaperLib.FreeMonoid.IsSoundShorteningRuleSet.isLengthReducing_dehnRel`, `PaperLib.FreeMonoid.IsSoundShorteningRuleSet.isTerminatingSystem_dehnRel`, `PaperLib.FreeMonoid.IsSoundShorteningRuleSet.presentedGroup_mk_eq_of_rewritesTo_dehnRel`: termination and group-evaluation soundness for arbitrary sound shortening rule sets.
- `PaperLib.FreeMonoid.IsDehnRelatorSet.normalClosure_toFreeGroup_eq`, `PaperLib.FreeMonoid.IsDehnRelatorSet.word_problem_one_tfae`, `PaperLib.FreeMonoid.IsDehnRelatorSet.presentedGroup_mk_toFreeGroup_eq_iff`: **Dehn's Algorithm** for the word problem in `PresentedGroup S`.
- `PaperLib.FreeMonoid.isDehnRelatorSet_empty`, `PaperLib.FreeMonoid.unitSqRelators`, `PaperLib.FreeMonoid.symmSqDehnWords`, `PaperLib.FreeMonoid.isDehnRelatorSet_symmSqDehnWords`, `PaperLib.FreeMonoid.posSqDehnWords`, `PaperLib.FreeMonoid.not_isDehnRelatorSet_posSqDehnWords`: positive free-group and cyclic-$2$ witnesses and unsymmetrized separation witness.
- `PaperLib.FreeMonoid.commutatorRelatorSetBool`, `PaperLib.FreeMonoid.not_isDehnRelatorSet_commutatorRelatorSetBool_of_finite`: **Abelian $\mathbb{Z}^2$ obstruction** ruling out finite Dehn relator sets for $\langle x, y \mid x y x^{-1} y^{-1} \rangle_{\mathrm{grp}}$.

**Sources**: Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Greendlinger 1960](https://doi.org/10.1002/cpa.3160130108), *Dehn's algorithm for the word problem*; [Boone 1959](https://doi.org/10.2307/1970103), *The Word Problem*; [Britton 1963](https://doi.org/10.2307/1970200), *The Word Problem*


### Levi's Word Splitting, Overlap and Inclusion Critical Pairs, and the Knuth–Bendix Theorem

`PaperLib.GroupTheory.Monoid.Rewriting.KnuthBendix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Monoid/Rewriting/KnuthBendix.lean) · 65 public theorems · 10 definitions · 776 lines

This module develops Levi's prefix and relative-factor word-splitting lemmas on canonical free monoids `FreeMonoid α`, overlap and inclusion critical pairs and critical-pair joinability for string rewriting systems `R : FreeMonoid α → FreeMonoid α → Prop`, the unconditional Knuth–Bendix Critical Pair Theorem characterizing local confluence, Nivat's convergence `List.TFAE` criterion under termination, finiteness of the critical-pair locus for finite rule sets, and concrete convergent commutation versus terminating non-confluent overlap and inclusion separation witnesses over `Bool`.

**Main declarations**

- `PaperLib.FreeMonoid.levi_prefix_of_length_le`, `PaperLib.FreeMonoid.levi_prefix_unique`, `PaperLib.FreeMonoid.levi_prefix_or`, `PaperLib.FreeMonoid.levi_factor_trichotomy`: Levi's prefix equidivisibility and relative factor-position trichotomy in `FreeMonoid α`.
- `PaperLib.FreeMonoid.IsOverlapCriticalPair`, `PaperLib.FreeMonoid.overlapCriticalPairs`, `PaperLib.FreeMonoid.IsInclusionCriticalPair`, `PaperLib.FreeMonoid.inclusionCriticalPairs`, `PaperLib.FreeMonoid.IsCriticalPair`, `PaperLib.FreeMonoid.criticalPairs`, `PaperLib.FreeMonoid.IsCriticalPairJoinable`: overlap critical pairs, inclusion critical pairs, critical-pair sets, and critical-pair joinability.
- `PaperLib.FreeMonoid.rewriteStep_left_of_overlap`, `PaperLib.FreeMonoid.rewriteStep_right_of_overlap`, `PaperLib.FreeMonoid.IsOverlapCriticalPair.exists_common_rewriteStep`, `PaperLib.FreeMonoid.rewriteStep_left_of_inclusion`, `PaperLib.FreeMonoid.rewriteStep_right_of_inclusion`, `PaperLib.FreeMonoid.IsInclusionCriticalPair.exists_common_rewriteStep`, `PaperLib.FreeMonoid.IsCriticalPair.exists_common_rewriteStep`: common one-step ancestors of critical pairs.
- `PaperLib.FreeMonoid.IsLocallyConfluentSystem.isCriticalPairJoinable`, `PaperLib.FreeMonoid.isLocallyConfluentSystem_of_isCriticalPairJoinable`, `PaperLib.FreeMonoid.isLocallyConfluentSystem_iff_isCriticalPairJoinable`, `PaperLib.FreeMonoid.isLocallyConfluentSystem_iff_overlap_and_inclusion`: the Knuth–Bendix Critical Pair Theorem.
- `PaperLib.FreeMonoid.knuth_bendix_convergence_tfae`, `PaperLib.FreeMonoid.isConvergentSystem_iff_isCriticalPairJoinable`, `PaperLib.FreeMonoid.isConfluentSystem_iff_isCriticalPairJoinable`, `PaperLib.FreeMonoid.finite_overlapCriticalPairs`, `PaperLib.FreeMonoid.finite_inclusionCriticalPairs`, `PaperLib.FreeMonoid.finite_criticalPairs`: Nivat's convergence criterion and finiteness of critical-pair sets for finite rewriting systems.
- `PaperLib.FreeMonoid.commBoolRel`, `PaperLib.FreeMonoid.isConvergentSystem_commBoolRel`, `PaperLib.FreeMonoid.instCommMonoidPresentedMonoidCommBoolRel`, `PaperLib.FreeMonoid.infinite_presentedMonoid_commBoolRel`, `PaperLib.FreeMonoid.nonConfluentOverlapRel`, `PaperLib.FreeMonoid.not_isConfluentSystem_nonConfluentOverlapRel`, `PaperLib.FreeMonoid.nonConfluentInclusionRel`, `PaperLib.FreeMonoid.not_isConfluentSystem_nonConfluentInclusionRel`: convergent commutation system and terminating non-confluent overlap and inclusion separation witnesses on `FreeMonoid Bool`.

**Sources**: Baader & Nipkow 1998, *Term Rewriting and All That*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Huet 1980](https://doi.org/10.1145/322217.322230), *Confluent reductions: Abstract properties and applications to term rewriting systems*; [Squier 1987](https://doi.org/10.1016/0022-4049(87)90129-0), *Word problems and a homological finiteness condition for monoids*; [Otto, Katsura & Kobayashi 1998](https://doi.org/10.1006/jsco.1998.0230), *Infinite Convergent String-rewriting Systems and Cross-sections for Finitely Presented Monoids*


### Signed Alphabets, Free-Group Cancellation Rewriting, and Monoid Presentations of Groups

`PaperLib.GroupTheory.Monoid.Rewriting.SignedMonoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Monoid/Rewriting/SignedMonoid.lean) · 76 public theorems · 13 definitions · 907 lines

Signed-word involutions, free-group cancellation string rewriting, convergence onto reduced signed words, and canonical multiplicative equivalences between signed monoid presentations and group presentations inside `namespace PaperLib.FreeMonoid`.

**Main declarations**

- `PaperLib.FreeMonoid.signedInv`, `PaperLib.FreeMonoid.signedInvEquiv`: formal sign-flip involution on `α × Bool`.
- `PaperLib.FreeMonoid.wordInv`, `PaperLib.FreeMonoid.wordInvEquiv`: formal anti-involution on `FreeMonoid (α × Bool)`.
- `PaperLib.FreeMonoid.toFreeGroup`: canonical surjective monoid homomorphism `FreeMonoid (α × Bool) →* FreeGroup α`.
- `PaperLib.FreeMonoid.freeGroupCancelRel`, `PaperLib.FreeMonoid.signedGroupRel`: free-group cancellation rules and signed relator monoid presentation rules on `FreeMonoid (α × Bool)`.
- `PaperLib.FreeMonoid.isLengthReducing_freeGroupCancelRel`, `PaperLib.FreeMonoid.isConvergentSystem_freeGroupCancelRel`, `PaperLib.FreeMonoid.isRewriteIrreducible_freeGroupCancelRel_iff`, `PaperLib.FreeMonoid.thueEquiv_freeGroupCancelRel_iff`, `PaperLib.FreeMonoid.presentedMonoidFreeGroupCancelEquiv`.
- `PaperLib.FreeMonoid.instGroupPresentedMonoidSignedGroupRel`, `PaperLib.FreeMonoid.presentedMonoidSignedGroupRelEquiv`, `PaperLib.FreeMonoid.presentedMonoidSignedGroupRelEquivOfNormalClosureEq`.
- `PaperLib.FreeMonoid.presentedMonoidEquivPresentedGroupOfRel`, `PaperLib.FreeMonoid.IsConvergentSystem.presentedGroup_mk_toFreeGroup_eq_iff_normalForm_eq`, `PaperLib.FreeMonoid.IsConvergentSystem.irreducibleEquivPresentedGroup`.

**Sources**: Lyndon & Schupp 1977, *Combinatorial Group Theory*; Baader & Nipkow 1998, *Term Rewriting and All That*; [Squier 1987](https://doi.org/10.1016/0022-4049(87)90129-0), *Word problems and a homological finiteness condition for monoids*; [Otto, Katsura & Kobayashi 1998](https://doi.org/10.1006/jsco.1998.0230), *Infinite Convergent String-rewriting Systems and Cross-sections for Finitely Presented Monoids*; [Evans 1951](https://doi.org/10.1112/jlms/s1-26.1.64), *The Word Problem for Abstract Algebras*


### String Rewriting Systems, Thue Congruence, Admissible Termination, and Normal-Form Transversals

`PaperLib.GroupTheory.Monoid.Rewriting.StringRewriting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Monoid/Rewriting/StringRewriting.lean) · 164 public theorems · 27 definitions · 1,137 lines

Foundations of string rewriting systems (semi-Thue systems) over arbitrary alphabets on canonical `FreeMonoid`, `Con`, `PresentedMonoid`, and `Relation` carriers inside `namespace FreeMonoid`.

**Main declarations**

- `PaperLib.FreeMonoid.RewriteStep`, `PaperLib.FreeMonoid.RewritesTo`, `PaperLib.FreeMonoid.ThueEquiv`, `PaperLib.FreeMonoid.RewriteJoinable`, `PaperLib.FreeMonoid.IsRewriteIrreducible`, `PaperLib.FreeMonoid.rewriteIrreducibles`.
- `PaperLib.FreeMonoid.IsTerminatingSystem`, `PaperLib.FreeMonoid.IsLocallyConfluentSystem`, `PaperLib.FreeMonoid.IsConfluentSystem`, `PaperLib.FreeMonoid.IsChurchRosserSystem`, `PaperLib.FreeMonoid.IsConvergentSystem`, `PaperLib.FreeMonoid.IsLengthReducing`, `PaperLib.FreeMonoid.IsTwoSidedCompatibleWF`, `PaperLib.FreeMonoid.IsReductionOrder`, `PaperLib.FreeMonoid.IsOrderCompatible`, `PaperLib.FreeMonoid.ShortlexLT`.
- `PaperLib.FreeMonoid.thueCon`, `PaperLib.FreeMonoid.thueCon_eq_conGen`, `PaperLib.FreeMonoid.thueEquiv_iff_conGen`, `PaperLib.FreeMonoid.presentedMonoid_mk_eq_iff_thueEquiv`, `PaperLib.FreeMonoid.hom_respects_rewriting_tfae`, `PaperLib.FreeMonoid.lift_respects_rewriting_tfae`.
- `PaperLib.FreeMonoid.IsConvergentSystem.normalForm`, `PaperLib.FreeMonoid.IsConvergentSystem.word_problem_tfae`, `PaperLib.FreeMonoid.IsConvergentSystem.irreducibleEquivPresentedMonoid`, `PaperLib.FreeMonoid.NormalFormMonoid`, `PaperLib.FreeMonoid.IsConvergentSystem.normalFormMulEquiv`, `PaperLib.FreeMonoid.eraseSqRule`, `PaperLib.FreeMonoid.loopRule`.

**Sources**: Baader & Nipkow 1998, *Term Rewriting and All That*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Huet 1980](https://doi.org/10.1145/322217.322230), *Confluent reductions: Abstract properties and applications to term rewriting systems*; [Squier 1987](https://doi.org/10.1016/0022-4049(87)90129-0), *Word problems and a homological finiteness condition for monoids*; [Geser, Hofbauer & Waldmann 2004](https://doi.org/10.1007/s00200-004-0162-8), *Match-Bounded String Rewriting Systems*


### Elementary Tietze Transformations for String Rewriting Systems

`PaperLib.GroupTheory.Monoid.Rewriting.StringTietze` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Monoid/Rewriting/StringTietze.lean) · 50 public theorems · 16 definitions · 1,487 lines

This module formalizes elementary Tietze transformations of types 1–4 for string rewriting systems (`R : FreeMonoid α → FreeMonoid α → Prop`) over arbitrary alphabets `α : Type u`, invariance of the presented monoid `PresentedMonoid R` under elementary Tietze sequences, equivariance and invertibility up to alphabet bijection, Tietze's theorem connecting any two finite presentations of isomorphic monoids up to alphabet bijection, and concrete nontrivial finite-presentation witnesses for `Multiplicative (ZMod 2)`.

**Main declarations**

- `PaperLib.FreeMonoid.mapHomRel`, `PaperLib.FreeMonoid.elimGenHom`, `PaperLib.FreeMonoid.sumRel`, `PaperLib.FreeMonoid.presentedMonoidSumRelEquivCoprod`: relation pushforward along monoid homomorphisms, generator-elimination homomorphisms, disjoint-union SRS presentations, and the canonical isomorphism `PresentedMonoid (sumRel R L) ≃* PresentedMonoid R ∗ PresentedMonoid L`.
- `PaperLib.FreeMonoid.ElementaryTietzeStep`, `PaperLib.FreeMonoid.ElementaryTietzeSeq`: one-step elementary Tietze transformations (types 1–4: `addRel`, `delRel`, `addGen`, `delGen`) and their reflexive transitive closure on `Sigma (fun α : Type u ↦ FreeMonoid α → FreeMonoid α → Prop)`.
- `PaperLib.FreeMonoid.ElementaryTietzeStep.presentedMonoidEquiv`, `PaperLib.FreeMonoid.ElementaryTietzeSeq.presentedMonoidEquiv`: invariance of `PresentedMonoid` up to monoid isomorphism along elementary Tietze steps and sequences.
- `PaperLib.FreeMonoid.ElementaryTietzeStep.mapEquiv`, `PaperLib.FreeMonoid.ElementaryTietzeSeq.mapEquiv`, `PaperLib.FreeMonoid.ElementaryTietzeStep.symm`, `PaperLib.FreeMonoid.ElementaryTietzeSeq.symm`: equivariance and invertibility of elementary Tietze transformations up to alphabet bijection.
- `PaperLib.FreeMonoid.tietze_theorem`: Tietze's theorem showing that any two finite string rewriting presentations `(α, R)` and `(β, L)` with isomorphic presented monoids are connected by `ElementaryTietzeSeq` up to an alphabet bijection `e : γ ≃ β`.
- `PaperLib.FreeMonoid.zmod2Rel1`, `PaperLib.FreeMonoid.zmod2Rel2`, `PaperLib.FreeMonoid.nontrivial_presentedMonoid_zmod2Rel1`, `PaperLib.FreeMonoid.nontrivial_presentedMonoid_zmod2Rel2`, `PaperLib.FreeMonoid.zmod2Presentation1Equiv`, `PaperLib.FreeMonoid.zmod2Presentation2Equiv`, `PaperLib.FreeMonoid.elementaryTietzeSeq_zmod2Rel1_zmod2Rel2`: concrete `[Nontrivial]` finite presentations of `Multiplicative (ZMod 2)` connected by `ElementaryTietzeSeq` up to alphabet bijection.

**Sources**: Lyndon & Schupp 1977, *Combinatorial Group Theory*; Baader & Nipkow 1998, *Term Rewriting and All That*; [Squier 1987](https://doi.org/10.1016/0022-4049(87)90129-0), *Word problems and a homological finiteness condition for monoids*; [Otto, Katsura & Kobayashi 1998](https://doi.org/10.1006/jsco.1998.0230), *Infinite Convergent String-rewriting Systems and Cross-sections for Finitely Presented Monoids*; [Evans 1951](https://doi.org/10.1112/jlms/s1-26.1.64), *The Word Problem for Abstract Algebras*


### Christol's Ore-Subspace Theorem and the Rees–Suschkewitsch Representation

`PaperLib.GroupTheory.Monoid.SturmianChristolGreenRees.ChristolGreenRees` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Monoid/SturmianChristolGreenRees/ChristolGreenRees.lean) · 38 public theorems · 7 definitions · 964 lines

This module develops two classical algebraic results in `namespace PaperLib.GroupTheory.Monoid.ChristolGreenRees`, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Christol's Ore-Subspace Theorem over $\mathbb{F}_q((t))$**: the algebraicity bridge between $K[X]$ and $\mathrm{RatFunc}\, K$ inside $K⸨X⸩$, finite-dimensional Cartier-stable subspaces, Ore equations, and the four-way equivalence characterizing $q$-automatic formal power series over finite fields.
2. **Green's Relations and the Rees–Suschkewitsch Theorem**: Green's lemma, maximal subgroups attached to idempotent $\mathcal{H}$-classes, $\mathcal{D} = \mathcal{J}$ on finite semigroups, Rees $0$-matrix semigroups $\mathcal{M}^0[G; I, \Lambda; P]$, complete $0$-simplicity, and the Rees–Suschkewitsch representation theorem.

**Main definitions**

- `PaperLib.GroupTheory.Monoid.ChristolGreenRees.HasFiniteCartierSubspace`: existence of a finite-dimensional Cartier-stable $K$-subspace of $K⟦X⟧$ containing $f$.
- `PaperLib.GroupTheory.Monoid.ChristolGreenRees.SatisfiesOreEquation`: existence of a nontrivial Frobenius-linear Ore equation over $K[X]$ annihilating $f$.
- `PaperLib.GroupTheory.Monoid.ChristolGreenRees.ReesMatrixWithZero`: the Rees $0$-matrix semigroup $\mathcal{M}^0[G; I, \Lambda; P]$ over a sandwich matrix $P : \Lambda \to I \to G^0$.
- `PaperLib.GroupTheory.Monoid.ChristolGreenRees.IsRegularSandwichMatrix`: row and column nonvanishing regularity condition on a sandwich matrix.
- `PaperLib.GroupTheory.Monoid.ChristolGreenRees.IsCompletelyZeroSimple`: complete $0$-simplicity of a semigroup with zero ($0$-simple with a $0$-primitive idempotent).

**Main results**

- `PaperLib.GroupTheory.Monoid.ChristolGreenRees.isAlgebraic_poly_iff_isAlgebraic_ratFunc_laurent`: algebraicity of $f \in K⟦X⟧$ over $K[X]$ iff its Laurent image is algebraic over `RatFunc K`.
- `PaperLib.GroupTheory.Monoid.ChristolGreenRees.hasFiniteCartierSubspace_iff_isAutomatic_coeff`, `PaperLib.GroupTheory.Monoid.ChristolGreenRees.satisfiesOreEquation_iff_isAlgebraic`, `PaperLib.GroupTheory.Monoid.ChristolGreenRees.christol_qAutomatic_iff_algebraicPowerSeries`, `PaperLib.GroupTheory.Monoid.ChristolGreenRees.christol_ore_characterization_iff`: Christol's theorem and four-way Ore–Cartier equivalence over finite fields.
- `PaperLib.GroupTheory.Monoid.ChristolGreenRees.green_lemma_rightMul`, `PaperLib.GroupTheory.Monoid.ChristolGreenRees.green_lemma_leftMul`, `PaperLib.GroupTheory.Monoid.ChristolGreenRees.greenHClass_maximalSubgroup_of_idempotent`, `PaperLib.GroupTheory.Monoid.ChristolGreenRees.greenD_iff_greenJ_of_finite`: Green's lemma, Green's subgroup theorem, and $\mathcal{D} = \mathcal{J}$ for finite semigroups.
- `PaperLib.GroupTheory.Monoid.ChristolGreenRees.isCompletelyZeroSimple_of_finite_isZeroSimple`, `PaperLib.GroupTheory.Monoid.ChristolGreenRees.reesMatrix_completelySimpleZero_iso`, `PaperLib.GroupTheory.Monoid.ChristolGreenRees.finite_isZeroSimple_iso_reesMatrix`: complete $0$-simplicity of finite $0$-simple semigroups and the Rees–Suschkewitsch theorem.

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Christol, Kamae, Mendès France & Rauzy 1980](https://doi.org/10.24033/bsmf.1926), *Suites algébriques, automates et substitutions*; [Green 1951](https://doi.org/10.2307/1969317), *On the Structure of Semigroups*; [Rees 1940](https://doi.org/10.1017/s0305004100017436), *On semi-groups*


### Fine–Wilf Periodicity, Morse–Hedlund Theorem, and Sturmian Balanced Words

`PaperLib.GroupTheory.Monoid.SturmianChristolGreenRees.SturmianBalancedWord` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Monoid/SturmianChristolGreenRees/SturmianBalancedWord.lean) · 43 public theorems · 8 definitions · 1,461 lines

Self-contained development of finite/infinite Fine–Wilf periodicity, biconditional Morse–Hedlund, floor/ceiling letter counts for mechanical codings, irrational orbit density in `AddCircle 1`, Sturmian Rauzy-graph balance, and `morseHedlund_sturmian_balanced_iff` under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`wordSlice`, `wordSlice_def`, `length_wordSlice`, `wordSlice_zero`, `wordSlice_one`, `getElem_wordSlice`, `wordSlice_add`, `wordSlice_take`, `wordSlice_drop`, `wordFactorsOfLength`, `wordFactorsOfLength_def`, `mem_wordFactorsOfLength_iff`, `wordFactorsOfLength_finite`, `wordComplexity`, `wordComplexity_def`, `wordComplexity_zero`, `wordComplexity_mono`, `IsEventuallyPeriodicWord`, `isEventuallyPeriodicWord_def`, `isEventuallyPeriodicWord_iff`, `fineWilf_oneSided_prefix`, `fineWilf_oneSided`, `fineWilf_eventuallyPeriodic`, `wordComplexity_le_of_eventuallyPeriodic`, `morseHedlund_oneSided_iff_exists_le`, `morseHedlund_oneSided_iff_bounded`, `IsBalancedWord`, `isBalancedWord_def`, `isBalancedWord_iff`, `IsSturmianWord`, `isSturmianWord_def`, `isSturmianWord_iff`, `IsLowerMechanicalWord`, `isLowerMechanicalWord_def`, `isLowerMechanicalWord_iff`, `IsUpperMechanicalWord`, `isUpperMechanicalWord_def`, `isUpperMechanicalWord_iff`, `count_wordSlice_lower`, `isUpperMechanicalWord_iff_isLowerMechanicalWord` …

**Sources**: [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Morse & Hedlund 1940](https://doi.org/10.2307/2371431), *Symbolic Dynamics II. Sturmian Trajectories*; [Fine & Wilf 1965](https://doi.org/10.1090/s0002-9939-1965-0174934-9), *Uniqueness theorems for periodic functions*


### Aperiodic Finite Monoids, Syntactic Monoids, and Eilenberg Pseudovarieties

`PaperLib.GroupTheory.Monoid.SyntacticVarietyEilenberg.AperiodicSyntacticVariety` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Monoid/SyntacticVarietyEilenberg/AperiodicSyntacticVariety.lean) · 68 public theorems · 20 definitions · 1,138 lines

This module develops finite monoid $\omega$-powers, the equivalence between aperiodicity and $\mathcal{H}$-triviality, syntactic congruences and monoids on `FreeMonoid`, the Myhill–Nerode / Kleene–Eilenberg finiteness theorem for regular languages, monoid divisibility, pseudovarieties of finite monoids, Eilenberg closure properties for syntactic monoids, and concrete syntactic monoid separation witnesses, all under standard Lean axioms:

1. **Finite monoid $\omega$-powers and aperiodicity (`omegaPow`, `aperiodicMonoid_hTrivial_omegaIdempotent_iff`)**: the canonical idempotent power $x^\omega = x^{|M|!}$, uniqueness in $\langle x \rangle$, homomorphism compatibility, and the four-way equivalence among `Semigroup.IsAperiodic M`, `Semigroup.IsCombinatorial M` ($\mathcal{H}$-triviality), $x^{\omega + 1} = x^\omega$, and threshold power stabilization.
2. **Syntactic congruences, syntactic monoids, and Kleene–Myhill–Nerode (`syntacticCon`, `SyntacticMonoid`, `isFinite_syntacticMonoid_iff_exists_dfa`, `isRegular_iff_finite_syntacticMonoid`)**: syntactic quotients of `FreeMonoid A`, the universal syntactic division theorem, and the equivalence between finiteness of the syntactic monoid and recognizability by a finite `DFA`.
3. **Monoid divisibility, pseudovarieties, and Eilenberg closure (`MonoidDivides`, `MonoidPseudovariety`, `aperiodicPseudovariety`, `finiteGroupsPseudovariety`, `commFiniteMonoids`, `semilatticePseudovariety`)**: canonical pseudovarieties, structural inclusions and trivial intersection of aperiodics with finite groups, and Eilenberg's Boolean, quotient, and inverse-morphism closure theorems for syntactic monoids.
4. **Concrete syntactic monoid separation witnesses (`langABStar`, `langEvenParity`)**: the $5$-element non-commutative aperiodic syntactic monoid of $a^* b^*$ and the $2$-element group syntactic monoid $\mathbb{Z}/2\mathbb{Z}$ of the even-parity language.

**Public declarations** (extracted from source; the module docstring lists none)

`omegaPow`, `omegaPow_one`, `omegaPow_mul_comm`, `pow_add_eq_of_pow_succ_eq`, `isIdempotentElem_omegaPow`, `omegaPow_mul_omegaPow`, `omegaPow_eq_of_isIdempotentElem_mem_closure`, `map_omegaPow`, `aperiodicMonoid_hTrivial_omegaIdempotent_tfae`, `aperiodicMonoid_hTrivial_omegaIdempotent_iff`, `syntacticCon`, `syntacticCon_iff`, `SyntacticMonoid`, `syntacticHom`, `syntacticHom_surjective`, `syntacticHom_eq_iff`, `mem_iff_syntacticHom_mem`, `syntacticCon_compl`, `syntacticMonoidComplMulEquiv`, `syntacticMonoidComplMulEquiv_apply`, `syntacticMonoidComplMulEquiv_symm_apply`, `MonoidDivides`, `monoidDivides_iff`, `MonoidDivides.toSemigroupDivides`, `monoidDivides_syntacticMonoid_of_recognizes`, `exists_surjective_hom_syntacticMonoid_of_recognizes`, `monoidDivides_syntacticMonoid_iff`, `transitionMonoidHom`, `transitionMonoidHom_unop_apply`, `isFinite_syntacticMonoid_iff_exists_dfa`, `isRegular_iff_finite_syntacticMonoid`, `refl`, `of_mulEquiv`, `of_injective`, `of_surjective`, `trans`, `prod`, `pi`, `finite`, `of_subsingleton` …

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Krohn & Rhodes 1965](https://doi.org/10.1090/s0002-9947-1965-0188316-1), *Algebraic Theory of Machines. I. Prime Decomposition Theorem for Finite Semigroups and Machines*; [Green 1951](https://doi.org/10.2307/1969317), *On the Structure of Semigroups*


### Iterated Monoid Wreath Products and the Monoid Krohn–Rhodes Theorem

`PaperLib.GroupTheory.Monoid.SyntacticVarietyEilenberg.MonoidKrohnRhodes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Monoid/SyntacticVarietyEilenberg/MonoidKrohnRhodes.lean) · 27 public theorems · 4 definitions · 608 lines

This module develops iterated unital monoid wreath products, the monoid-level Krohn–Rhodes prime decomposition theorem, preservation of finiteness and aperiodicity under wreath products, and concrete prime-base sharpness witnesses, all under standard Lean axioms:

1. **Prime bases and iterated monoid wreath products (`IsSimpleGroupMonoid`, `IsFiniteSimpleGroupOrFlipFlopRightMonoid`, `InIteratedMonoidWreath`, `MonoidCoveredByIteratedWreath`)**: monoid-level simple group and flip-flop prime classes, the inductive closure `InIteratedMonoidWreath` under finite unital wreath products `Semigroup.WreathProduct H act` with `Semigroup.WreathProduct.toMonoid`, and the transformation-covering bridge `covers_to_monoidDivides` to monoid divisibility `MonoidDivides`.
2. **Monoid Krohn–Rhodes prime decomposition (`krohnRhodes_flipFlopMonoid_wreathDivision`)**: covering every finite group (`finite_group_monoidCoveredByIteratedWreath`), every finite right-zero reset monoid (`rightZeroAction_monoidCoveredByIteratedWreath`), every group-or-constant submonoid (`groupOrConstSubmonoid_monoidCoveredByIteratedWreath`), and every full transformation monoid `EndRight (Fin n)` (`endRight_fin_monoidCoveredByIteratedWreath`) by iterated unital wreath products of finite simple groups and `Semigroup.FlipFlopRight` ($U_2 = R_2^1$), yielding both `MonoidDivides M T` and `Semigroup.Divides M T`.
3. **Wreath-product preservation of aperiodicity (`isAperiodic_wreathProduct_of_finite`, `inIteratedMonoidWreath_flipFlopRight_isAperiodic`)**: proof that finite unital wreath products of finite aperiodic monoids remain aperiodic, so every iterated monoid wreath product generated by `Semigroup.FlipFlopRight` lies in `aperiodicPseudovariety`.
4. **Prime-base separation witnesses (`flipFlopRight_aperiodic_witness`, `zmodTwo_simpleGroup_witness`)**: explicit `[Nontrivial]` witnesses showing that `Semigroup.FlipFlopRight` is a $3$-element non-commutative aperiodic ($\mathcal{H}$-trivial) non-group prime base and `Multiplicative (ZMod 2)` is a $2$-element commutative simple-group non-aperiodic prime base.

**Public declarations** (extracted from source; the module docstring lists none)

`IsSimpleGroupMonoid`, `isSimpleGroupMonoid_iff`, `IsSimpleGroupMonoid.of_group`, `IsFiniteSimpleGroupOrFlipFlopRightMonoid`, `isFiniteSimpleGroupOrFlipFlopRightMonoid_iff`, `IsFiniteSimpleGroupOrFlipFlopRightMonoid.finite`, `IsFiniteSimpleGroupOrFlipFlopRightMonoid.of_group`, `finite_flipFlopRight`, `IsFiniteSimpleGroupOrFlipFlopRightMonoid.flipFlopRight`, `IsFiniteSimpleGroupOrFlipFlopRightMonoid.toSemigroup`, `InIteratedMonoidWreath`, `finite`, `toInIteratedWreath`, `covers_to_monoidDivides`, `MonoidCoveredByIteratedWreath`, `monoidCoveredByIteratedWreath_iff`, `of_covers`, `wreath`, `to_monoidDividesIteratedWreath`, `finite_group_monoidCoveredByIteratedWreath`, `rightZeroAction_monoidCoveredByIteratedWreath`, `groupOrConstSubmonoid_monoidCoveredByIteratedWreath`, `endRight_fin_monoidCoveredByIteratedWreath`, `krohnRhodes_flipFlopMonoid_wreathDivision`, `isAperiodic_wreathProduct_of_finite`, `inIteratedMonoidWreath_flipFlopRight_isAperiodic`, `flipFlopRight_aperiodic_witness`, `zmodTwo_simpleGroup_witness`

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Wielandt 1964](https://doi.org/10.1016/c2013-0-11702-3), *Finite Permutation Groups*; [Krohn & Rhodes 1965](https://doi.org/10.1090/s0002-9947-1965-0188316-1), *Algebraic Theory of Machines. I. Prime Decomposition Theorem for Finite Semigroups and Machines*


### Rees $0$-Matrix Semigroups and the Rees–Suschkewitsch Theorem

`PaperLib.GroupTheory.Monoid.SyntacticVarietyEilenberg.ReesSuschkewitschMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Monoid/SyntacticVarietyEilenberg/ReesSuschkewitschMatrix.lean) · 42 public theorems · 9 definitions · 1,065 lines

This module develops the structure theory of Rees $0$-matrix semigroups and proves the Rees–Suschkewitsch representation theorem in `namespace PaperLib.GroupTheory.Monoid` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

**Main definitions**

- `PaperLib.GroupTheory.Monoid.ReesMatrixZero`: the $0$-matrix semigroup $\mathcal{M}^0(G; I, \Lambda; P) = \{0\} \sqcup (I \times G \times \Lambda)$ over a semigroup or group $G$, index types $I, \Lambda$, and sandwich matrix $P : \Lambda \to I \to G^0$, with equivalence `PaperLib.GroupTheory.Monoid.ReesMatrixZero.equivOption` to `Option (I × G × Λ)` and `PaperLib.GroupTheory.Monoid.ReesMatrixZero.instSemigroupWithZero`.
- `PaperLib.GroupTheory.Monoid.IsRegularSandwichMatrix`: regularity of a sandwich matrix $P$ (every row and column has a nonzero entry).
- `PaperLib.GroupTheory.Monoid.brandtSandwich`, `PaperLib.GroupTheory.Monoid.brandtMulEquivReesMatrixZero`: the Brandt identity sandwich matrix and canonical multiplicative isomorphism $\mathcal{B}^0(G, I) \simeq^* \mathcal{M}^0(G; I, I; \Delta_{G,I})$.

**Main results**

- `PaperLib.GroupTheory.Monoid.isZeroSimple_reesMatrixZero_iff`, `PaperLib.GroupTheory.Monoid.isZeroSimple_reesMatrixZero`: characterization of $0$-simplicity of $\mathcal{M}^0(G; I, \Lambda; P)$ by regularity of $P$.
- `PaperLib.GroupTheory.Monoid.isIdempotentElem_reesMatrixZero_iff`, `PaperLib.GroupTheory.Monoid.isZeroPrimitiveIdempotent_of_isIdempotentElem_reesMatrixZero`, `PaperLib.GroupTheory.Monoid.isZeroPrimitiveIdempotent_reesMatrixZero`, `PaperLib.GroupTheory.Monoid.exists_isZeroPrimitiveIdempotent_reesMatrixZero`, `PaperLib.GroupTheory.Monoid.isRegular_reesMatrixZero`: idempotent classification, $0$-primitivity of nonzero idempotents, and von Neumann regularity.
- `PaperLib.GroupTheory.Monoid.forall_exists_mul_eq_of_isZeroSimple`, `PaperLib.GroupTheory.Monoid.exists_isZeroPrimitiveIdempotent_of_finite_isZeroSimple`, `PaperLib.GroupTheory.Monoid.isZeroPrimitiveIdempotent_of_isZeroSimple_of_ne_zero`: principal-factor property for $0$-simple semigroups, existence of $0$-primitive idempotents in finite $0$-simple semigroups, and transfer of $0$-primitivity across nonzero idempotents.
- `PaperLib.GroupTheory.Monoid.reesSuschkewitsch_completelyZeroSimple_iso`, `PaperLib.GroupTheory.Monoid.reesSuschkewitsch_finite_isZeroSimple_iso`: the Rees–Suschkewitsch representation theorem for completely $0$-simple semigroups and finite $0$-simple semigroups.
- `PaperLib.GroupTheory.Monoid.exists_finite_isZeroSimple_not_hasUniqueInverses`: finite completely $0$-simple regular non-inverse semigroup counterexample realized by a $2 \times 2$ Rees $0$-matrix semigroup over the trivial group.

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


