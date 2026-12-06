# Finitely Presented Semigroup

Area `PaperLib.GroupTheory.FinitelyPresentedSemigroup` of DeepMind's PaperLib: 8 modules, 437 public theorems, 145 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BandUnion` | 34 | Finite-Index Band Congruences and Unions of Semigroups |
| `Basic` | 87 | Semigroup Presentations, Elementary Rewriting, and Finite Presentability |
| `Commutative` | 34 | Rédei's Theorem and Finite Presentability of Commutative Semigroups |
| `FreeInverse` | 150 | Partial Transformations, Free Inverse Semigroups, and Schein's Presentation of $FI_1$ |
| `LargeSubsemigroup` | 21 | Large Subsemigroups and Ruškuc's Finite Presentability Theorem |
| `MarkovPost` | 3 | Markov–Post Undecidability of the Word Problem for Finitely Presented Semigroups |
| `PostSimulation` | 25 | Post's Two-Phase Semigroup Simulation of Single-Tape Turing Machines |
| `Schein` | 83 | Semilattices, Sign Classification, and Schein's Non-Finite Presentability Theorem |

### Finite-Index Band Congruences and Unions of Semigroups

`PaperLib.GroupTheory.FinitelyPresentedSemigroup.BandUnion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FinitelyPresentedSemigroup/BandUnion.lean) · 34 public theorems · 6 definitions · 639 lines

Theory of band congruences on semigroups, congruence-class fiber subsemigroups, and the Araújo--Branco--Fernandes--Gomes--Ruškuc theorems showing that a semigroup decomposed by a finite-index band congruence is finitely generated (respectively, finitely presented) whenever every congruence-class subsemigroup is finitely generated (respectively, finitely presented).

**Main declarations**

- `Con.IsBandCongruence`, `Con.isBand_quotient_iff_isBandCongruence`, `Con.isBand_quotient_iff_forall_rel_mul_self`, `Con.isBand_quotient_iff_forall_class_mul_mem`, `Con.classSubsemigroup`, `Con.classSubsemigroup_nonempty`, `Con.pairwise_disjoint_classSubsemigroup`, `Con.iUnion_classSubsemigroup`, `Con.mul_mem_classSubsemigroup`: characterizations of congruences with band quotients and their congruence-class subsemigroups.
- `Semigroup.IsBand.mul_mul_self_left`, `Semigroup.IsBand.mul_self_right`, `Semigroup.isMulFG_of_finite_band_quotient`, `Semigroup.isFinitelyPresented_of_finite_band_quotient`: band absorption identities and finite generation and finite presentability of finite-index band unions.
- `Semigroup.isMulFG_of_finiteIndex_con_subsemigroup`, `Semigroup.isFinitelyPresented_of_finiteIndex_con_subsemigroup`, `Semigroup.IsBand.fiberSubsemigroup`, `Semigroup.IsBand.ker_quotient`, `Semigroup.isMulFG_of_mulHom_finite_band`, `Semigroup.isFinitelyPresented_of_mulHom_finite_band`, `Semigroup.isMulFG_of_finite_partition_subsemigroup`, `Semigroup.isFinitelyPresented_of_finite_partition_subsemigroup`, `Semigroup.isMulFG_prod_of_finite_band`, `Semigroup.isFinitelyPresented_prod_of_finite_band`: congruence-class, band-homomorphism fiber, finite-partition, and direct-product interfaces.
- `Semigroup.nontrivial_infinite_noncomm_isFinitelyPresented_bandUnion_witness`, `Semigroup.not_isMulFG_leftZeroSemigroup_nat`, `Semigroup.exists_band_congruence_fp_classes_not_isFinitelyPresented`: concrete infinite non-commutative witness and finite-index hypothesis sharpness counterexample.

**Literature-linked results**

- *theorem, close match* — Proves that a semigroup admitting a finite-index band congruence (or homomorphism onto a finite band) is finitely generated or finitely presented whenever all fiber subsemigroups are. (5 declarations; Araújo 2002)

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*; [Araújo 2002](https://doi.org/10.1142/s0218196702000894), *Finite presentability of semigroup constructions*


### Semigroup Presentations, Elementary Rewriting, and Finite Presentability

`PaperLib.GroupTheory.FinitelyPresentedSemigroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FinitelyPresentedSemigroup/Basic.lean) · 87 public theorems · 12 definitions · 1,017 lines

Foundational theory of positive semigroup presentations, Thue elementary rewriting sequences, universal factorizations, finite presentability (`Semigroup.IsFinitelyPresented`), Tietze finite generator invariance, retract inheritance, and restriction of presentations to complements of two-sided ideals.

**Main declarations**

- `SemigroupPresentation.SymmMem`, `SemigroupPresentation.IsElementaryStep`, `SemigroupPresentation.isElementaryStep_iff_cases`, `SemigroupPresentation.con_iff_reflTransGen_isElementaryStep`, `SemigroupPresentation.con_iff_exists_elementarySeq`, `SemigroupPresentation.con_iff_exists_finite_subset`, `SemigroupPresentation.mapRels`, `PresentedSemigroup.congrEquiv`: symmetric relation membership, single-step and multi-step Thue rewriting on `FreeSemigroup A`, finite-subset compactness, and alphabet-bijection transport.
- `Semigroup.IsDefinedByPresentation`, `Semigroup.isDefinedByPresentation_of`, `Semigroup.IsDefinedByPresentation.lift_eq_iff`, `Semigroup.IsDefinedByPresentation.lift_eq_iff_exists_elementarySeq`, `Semigroup.IsDefinedByPresentation.mulEquiv`, `Semigroup.IsDefinedByPresentation.desc`, `Semigroup.IsDefinedByPresentation.desc_surjective`, `Semigroup.IsDefinedByPresentation.existsUnique_mulHom_of_rel`: presentations defining `S` via `θ : A → S`, canonical isomorphism `PresentedSemigroup R ≃* S`, and universal factorization.
- `Semigroup.IsFinitelyPresented`, `Semigroup.mulEquiv_isFinitelyPresented_iff`, `Semigroup.isFinitelyPresented_iff_exists_finite_presentation`, `Semigroup.isFinitelyPresented_iff_exists_isDefinedByPresentation`, `Semigroup.IsFinitelyPresented.isMulFG`, `Subsemigroup.FG.of_isFinitelyPresented`, `Semigroup.isFinitelyPresented_of_isEmpty`, `Semigroup.isFinitelyPresented_of_finite`, `Semigroup.isFinitelyPresented_freeSemigroup`, `Semigroup.IsFinitelyPresented.exists_finite_rels_of_surjective`, `Semigroup.IsFinitelyPresented.of_retract`: universe-polymorphic characterizations, finite generation, standard examples, Tietze generator invariance, and retract permanence.
- `Semigroup.idealComplIncl`, `Semigroup.idealComplRels`, `Semigroup.IsTwoSidedIdeal.toIdealComplWord`, `Semigroup.IsDefinedByPresentation.mem_and_lift_notMem_iff_idealComplRels`, `Semigroup.IsDefinedByPresentation.con_toIdealComplWord_of_lift_eq`, `Semigroup.IsDefinedByPresentation.existsUnique_idealCompl_con`, `Semigroup.IsDefinedByPresentation.lift_idealCompl_eq_of_isDefinedByPresentation`, `Semigroup.IsDefinedByPresentation.exists_idealComplIncl_and_lift_eq`, `Semigroup.IsDefinedByPresentation.lift_eq_of_lift_eq_of_notMem`: restriction of a presentation outside a two-sided ideal.

**Literature-linked results**

- *theorem, exact match* — Proves characterization of generated congruences by elementary rewriting chains, retract inheritance of finite presentability, and ideal-complement presentation lift uniqueness. (4 declarations; Howie 1995)

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*; [Ruškuc 1998](https://doi.org/10.1112/s0024611598000124), *On Large Subsemigroups and Finiteness Conditions of Semigroups*


### Rédei's Theorem and Finite Presentability of Commutative Semigroups

`PaperLib.GroupTheory.FinitelyPresentedSemigroup.Commutative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FinitelyPresentedSemigroup/Commutative.lean) · 34 public theorems · 9 definitions · 769 lines

Herzog's binomial congruence ideal characterization, Rédei's theorem (1965) that every finitely generated commutative monoid and every finitely generated commutative semigroup is finitely presented, and the Sit--Siu residue-minimum theorem that every subsemigroup of $(\mathbb{N}_+, +)$ (`Multiplicative ℕ+`) is finitely generated and finitely presented.

**Main declarations**

- `AddCon.binomialIdeal`, `AddCon.ker_mapDomainRingHom_eq_binomialIdeal`, `AddCon.le_iff_binomialIdeal_le`, `AddCon.binomialIdeal_injective`, `AddCon.exists_finite_subset_addConGen_eq_finsupp`, `Con.exists_finset_conGen_eq_of_commMonoid_fg`: Herzog's binomial-ideal theorem and Rédei's congruence finiteness via Hilbert's Basis Theorem.
- `Monoid.IsFinitelyPresented.fg`, `CommMonoid.isFinitelyPresented_of_fg`, `CommMonoid.isFinitelyPresented_iff_fg`, `Submonoid.FG.isFinitelyPresented_of_comm`: Rédei's theorem and finite-presentability equivalence for commutative monoids and submonoids.
- `SemigroupPresentation.commRels`, `PresentedSemigroup.instCommSemigroupCommRels`, `PresentedSemigroup.commRelsMulEquivFreeCommSemigroup`, `Semigroup.isFinitelyPresented_freeCommSemigroup`, `Semigroup.isFinitelyPresented_of_commSemigroup_isMulFG`, `Semigroup.isFinitelyPresented_iff_isMulFG_of_commSemigroup`, `Subsemigroup.FG.isFinitelyPresented_of_comm`: canonical presentation of `FreeCommSemigroup α` and Rédei's theorem for finitely generated commutative semigroups and subsemigroups.
- `Subsemigroup.fg_multiplicative_pnat`, `AddSubsemigroup.fg_pnat`, `Subsemigroup.isFinitelyPresented_multiplicative_pnat`, `Semigroup.fg_and_isFinitelyPresented_of_mulEquiv_multiplicative_pnat`, `Semigroup.isMulFG_and_isFinitelyPresented_of_injective_multiplicative_pnat`, `Subsemigroup.numericalTwoThree`, `Monoid.not_isFinitelyPresented_multiplicative_finsupp_nat`, `Semigroup.not_isFinitelyPresented_freeCommSemigroup_nat`: Sit--Siu theorem and witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Herzog binomial-ideal characterization and Rédei theorem that every finitely generated commutative monoid and semigroup is finitely presented. (4 declarations; Rédei 1965)
- *theorem, exact match* — Proves that every subsemigroup of (N_+, +) is finitely generated and finitely presented. (3 declarations; Sit & Siu 1975)

**Sources**: [Rédei 1965](https://doi.org/10.1016/c2013-0-01797-5), *The Theory of Finitely Generated Commutative Semigroups*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Herzog 1970](https://doi.org/10.1007/bf01273309), *Generators and relations of abelian semigroups and semigroup rings*; [Sit & Siu 1975](https://doi.org/10.1080/0025570x.1975.11976495), *On the Subsemigroups of N*


### Partial Transformations, Free Inverse Semigroups, and Schein's Presentation of $FI_1$

`PaperLib.GroupTheory.FinitelyPresentedSemigroup.FreeInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FinitelyPresentedSemigroup/FreeInverse.lean) · 150 public theorems · 46 definitions · 1,433 lines

This module develops the monoid of partial transformations $\mathcal{PT}(X)$ under left-to-right composition, the general non-unital free inverse semigroup `FreeInverseSemigroup α` via Wagner's congruence on `FreeSemigroup (α × Bool)`, the explicit integer-triple model `InverseSemigroup.MonogenicFreeInverse` ($FI_1$) of the monogenic free inverse semigroup together with its idempotent semilattice, natural partial order, $\mathcal{D}$-classes, and cofinite ideals, Schein's positive semigroup presentation of $FI_1$, and `FreeInverseSemigroup Unit ≃* FI_1`.

**Main declarations**

- `Semigroup.PartialTrans`, `Semigroup.PartialTrans.instMonoid`, `Semigroup.PartialTrans.empty`: partial transformations $\mathcal{PT}(X)$ under left-to-right `Option.bind` composition.
- `FreeSemigroup.signedStar`, `wagnerSemigroupRel`, `wagnerSemigroupCon`, `FreeInverseSemigroup`, `FreeInverseSemigroup.mk`, `FreeInverseSemigroup.of`, `FreeInverseSemigroup.lift`, `FreeInverseSemigroup.liftEquiv`: non-unital free inverse semigroups and universal property.
- `InverseSemigroup.MonogenicFreeInverse`, `InverseSemigroup.MonogenicFreeInverse.toIntTriple`, `InverseSemigroup.MonogenicFreeInverse.range_toIntTriple`, `InverseSemigroup.MonogenicFreeInverse.instInverseSemigroup`, `InverseSemigroup.MonogenicFreeInverse.gen`, `InverseSemigroup.MonogenicFreeInverse.genInv`, `InverseSemigroup.MonogenicFreeInverse.swapMulEquiv`: integer-triple model of $FI_1$, reflection automorphism, positive-power formulas, idempotents (`idem`, `idempotentOrderIso`), and $\mathcal{D}$-classes (`dClass`, `cSet`, `idealFrom`).
- `InverseSemigroup.MonogenicFreeInverse.genEval`, `InverseSemigroup.MonogenicFreeInverse.scheinRels`, `InverseSemigroup.MonogenicFreeInverse.normalWord`, `InverseSemigroup.MonogenicFreeInverse.ker_lift_genEval_eq_con_scheinRels`, `InverseSemigroup.MonogenicFreeInverse.presentedScheinMulEquiv`, `InverseSemigroup.MonogenicFreeInverse.freeInverseUnitMulEquiv`, `InverseSemigroup.MonogenicFreeInverse.liftEquiv`: Schein's semigroup presentation of $FI_1$, universal isomorphism $FI(\{*\}) \cong FI_1$, and monogenic universal property.

**Literature-linked results**

- *theorem, exact match* — Proves the quotient/induction and universal-property identities for free inverse semigroups and the monogenic free inverse semigroup FI_1. (4 declarations; Lawson 1998)

**Sources**: [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Scheiblich 1973](https://doi.org/10.1090/s0002-9939-1973-0310093-1), *Free inverse semigroups*; [Munn 1974](https://doi.org/10.1112/plms/s3-29.3.385), *Free Inverse Semigroups*


### Large Subsemigroups and Ruškuc's Finite Presentability Theorem

`PaperLib.GroupTheory.FinitelyPresentedSemigroup.LargeSubsemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FinitelyPresentedSemigroup/LargeSubsemigroup.lean) · 21 public theorems · 22 definitions · 1,311 lines

Theory of large (cofinite) subsemigroups of semigroups and Ruškuc's theorem establishing that a subsemigroup `T` of a semigroup `S` whose set-theoretic complement `(T : Set S)ᶜ` is finite is finitely generated (respectively, finitely presented) if and only if `S` is finitely generated (respectively, finitely presented). Both directions handle all degenerate and boundary regimes uniformly, including empty semigroups, `T = ⊥`, and `T = ⊤`.

**Main declarations**

- `Subsemigroup.FG.isMulFG_of_compl_finite`, `Subsemigroup.fg_of_isMulFG_of_compl_finite`, `Subsemigroup.isMulFG_iff_fg_of_compl_finite`, `Subsemigroup.fg_iff_isMulFG_of_compl_finite`, `Subsemigroup.fg_iff_of_le_of_sdiff_finite`: preservation and reflection of finite generation across cofinite subsemigroups and relative subsemigroup pairs.
- `Semigroup.IsFinitelyPresented.of_subsemigroup_of_compl_finite`, `Semigroup.IsFinitelyPresented.subsemigroup_of_compl_finite`, `Subsemigroup.isFinitelyPresented_iff_of_compl_finite`, `Semigroup.isFinitelyPresented_iff_subsemigroup_of_compl_finite`, `Subsemigroup.isFinitelyPresented_iff_of_le_of_sdiff_finite`: Ruškuc's finite presentability theorem for cofinite subsemigroups (via word rewriting and the associative extension `Q ⊕ F`) and relative subsemigroup pairs.
- `FreeSemigroup.wordsLengthGeTwo`, `FreeSemigroup.compl_wordsLengthGeTwo_eq_range_of`, `FreeSemigroup.finite_compl_wordsLengthGeTwo`, `FreeSemigroup.fg_wordsLengthGeTwo`, `FreeSemigroup.isFinitelyPresented_wordsLengthGeTwo`, `Semigroup.nontrivial_infinite_noncomm_large_subsemigroup_witness`, `FreeSemigroup.lastLetterFalseSubsemigroup`, `FreeSemigroup.not_fg_lastLetterFalseSubsemigroup`, `Semigroup.exists_subsemigroup_not_fg_not_isFinitelyPresented_of_isFinitelyPresented`: concrete `[Nontrivial]`, infinite, non-commutative large-subsemigroup witness in `FreeSemigroup Bool` and sharpness counterexample showing that dropping finiteness of `(T : Set S)ᶜ` fails.

**Literature-linked results**

- *theorem, exact match* — Proves Ruškuc theorem that finite generation and finite presentability transfer in both directions between a semigroup and any subsemigroup with finite complement. (5 declarations; Ruškuc 1998)

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Ruškuc 1998](https://doi.org/10.1112/s0024611598000124), *On Large Subsemigroups and Finiteness Conditions of Semigroups*


### Markov–Post Undecidability of the Word Problem for Finitely Presented Semigroups

`PaperLib.GroupTheory.FinitelyPresentedSemigroup.MarkovPost` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FinitelyPresentedSemigroup/MarkovPost.lean) · 3 public theorems · 19 definitions · 455 lines

This module proves the Markov–Post theorem (1947): there exists a finite alphabet $B$ and a finite symmetric set of defining relations $R \subseteq B^+ \times B^+$ whose semigroup word problem `SemigroupPresentation.con (R : Set _) u v` is undecidable (`¬ ComputablePred`).

**Main declarations**

- `SemigroupPresentation.exists_finite_symmetric_undecidable_wordProblem`: Markov–Post (1947) undecidability of the word problem for a finite symmetric semigroup presentation.
- `SemigroupPresentation.con_empty_iff`, `SemigroupPresentation.computablePred_con_empty`: decidability of the word problem for the empty presentation as a boundary sharpness witness.

**Literature-linked results**

- *theorem, exact match* — Proves the Markov–Post theorem: there exists a finite alphabet and finite symmetric set of defining semigroup relations whose word problem is undecidable. (3 declarations; Post 1947)

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Post 1947](https://doi.org/10.2307/2267170), *Recursive Unsolvability of a problem of Thue*


### Post's Two-Phase Semigroup Simulation of Single-Tape Turing Machines

`PaperLib.GroupTheory.FinitelyPresentedSemigroup.PostSimulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FinitelyPresentedSemigroup/PostSimulation.lean) · 25 public theorems · 19 definitions · 1,436 lines

This module constructs Post's (1947) finite symmetric semigroup presentation simulating an arbitrary finite deterministic single-tape Turing machine `M : Turing.TM0.Machine Γ Λ`, proves Post's shortest-path lemma on special words, and establishes the exact halting reduction.

**Main declarations**

- `SemigroupPresentation.PostSym`, `SemigroupPresentation.PostSym.equivSum`, `SemigroupPresentation.PostSym.instFintype`, `SemigroupPresentation.PostSym.instPrimcodable`: finite primitive-codable alphabet for Post's two-phase `TM0` semigroup simulation.
- `SemigroupPresentation.postDirRels`, `SemigroupPresentation.postSymRels`, `SemigroupPresentation.postSymRels_symm`, `SemigroupPresentation.postInitWord`, `SemigroupPresentation.postHaltWord`, `SemigroupPresentation.primrec_postInitWord`: finite directed and symmetric defining relations, initial/halting words, and primitive recursiveness of the input word encoding.
- `SemigroupPresentation.IsDirStep`, `SemigroupPresentation.IsSpecialWord`, `SemigroupPresentation.IsDirStep.deterministic_of_isSpecialWord`, `SemigroupPresentation.not_isDirStep_postHaltWord`, `SemigroupPresentation.con_postSymRels_iff_reflTransGen_isDirStep`: forward rewriting, special-word invariance, determinism, and Post's shortest-path lemma.
- `SemigroupPresentation.con_postSymRels_postInitWord_iff`: exact equivalence between `con (postSymRels M : Set _) (postInitWord input) postHaltWord` and `(Turing.TM0.eval M input).Dom`.

**Literature-linked results**

- *theorem, exact match* — Proves determinism of directed steps on special words, Post shortest-path lemma equating symmetric congruence to directed reachability, and the exact Turing-machine halting reduction. (3 declarations; Post 1947)

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Post 1947](https://doi.org/10.2307/2267170), *Recursive Unsolvability of a problem of Thue*


### Semilattices, Sign Classification, and Schein's Non-Finite Presentability Theorem

`PaperLib.GroupTheory.FinitelyPresentedSemigroup.Schein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FinitelyPresentedSemigroup/Schein.lean) · 83 public theorems · 12 definitions · 793 lines

This module develops commutative-band semilattices (`Semigroup.IsSemilattice`), finitely generated inverse subsemigroups (`InverseSemigroup.InverseSubsemigroup.FG`), the sign classification and incomparable-idempotent algebra on `InverseSemigroup.MonogenicFreeInverse` ($FI_1$), Schein's positive semigroup presentation of $FI_1$, Schein's partial transformations $\alpha_n, \beta_n$ on $\{0, \dots, n\}$, and Schein's theorem (1975) that neither $FI_1$ nor any free inverse semigroup `FreeInverseSemigroup X` on a nonempty alphabet `X` is finitely presented as a semigroup.

**Main declarations**

- `Semigroup.IsSemilattice`, `Semigroup.isSemilattice_iff_forall_isIdempotentElem`, `Semigroup.IsSemilattice.toSemilatticeInf`, `InverseSemigroup.InverseSubsemigroup.toSubsemigroup`, `InverseSemigroup.InverseSubsemigroup.toSubsemigroupMulEquiv`, `InverseSemigroup.InverseSubsemigroup.FG`, `InverseSemigroup.InverseSubsemigroup.fg_iff_exists_finset_closure`, `InverseSemigroup.InverseSubsemigroup.fg_iff_toSubsemigroup_fg`, `InverseSemigroup.InverseSubsemigroup.fg_iff_isMulFG`: semilattices and finitely generated inverse subsemigroups.
- `InverseSemigroup.MonogenicFreeInverse.IsPositiveElem`, `InverseSemigroup.MonogenicFreeInverse.IsNegativeElem`, `InverseSemigroup.MonogenicFreeInverse.HasSignZero`, `InverseSemigroup.MonogenicFreeInverse.hasSignZero_iff_isIdempotentElem`, `InverseSemigroup.MonogenicFreeInverse.sign_trichotomy`, `InverseSemigroup.MonogenicFreeInverse.AreIncomparableIdempotents`, `InverseSemigroup.MonogenicFreeInverse.areIncomparableIdempotents_iff_mul_neg`, `InverseSemigroup.MonogenicFreeInverse.finite_idempotents_subtype_iff`, `InverseSemigroup.MonogenicFreeInverse.infinite_idempotents_subtype_iff`, `InverseSemigroup.MonogenicFreeInverse.isDefinedByPresentation_monogenicFreeInverse`: sign classification, natural-order incomparability, and Schein's defining presentation of $FI_1$.
- `InverseSemigroup.MonogenicFreeInverse.scheinAlpha`, `InverseSemigroup.MonogenicFreeInverse.scheinBeta`, `InverseSemigroup.MonogenicFreeInverse.scheinPsi`, `InverseSemigroup.MonogenicFreeInverse.scheinAlpha_mul_scheinBeta_mul_scheinAlpha`, `InverseSemigroup.MonogenicFreeInverse.scheinBeta_mul_scheinAlpha_mul_scheinBeta`, `InverseSemigroup.MonogenicFreeInverse.scheinBeta_pow_comm_of_gt_or_add_le`, `InverseSemigroup.MonogenicFreeInverse.scheinBeta_pow_ne_comm_of_add_gt`: Schein's partial transformations and commutation / non-commutation laws on `Semigroup.PartialTrans (Fin (n + 1))`.
- `InverseSemigroup.MonogenicFreeInverse.not_isFinitelyPresented_monogenicFreeInverse`, `InverseSemigroup.not_isFinitelyPresented_freeInverseSemigroup_unit`, `InverseSemigroup.not_isFinitelyPresented_freeInverseSemigroup`, `InverseSemigroup.isFinitelyPresented_freeInverseSemigroup_of_isEmpty`, `scheinBeta_zero_mul_scheinAlpha_zero_mul_scheinBeta_zero_ne` (in namespace `InverseSemigroup.MonogenicFreeInverse`): Schein's non-finite presentability theorem and boundary sharpness checks.

**Literature-linked results**

- *theorem, exact match* — Proves Schein theorem that FI_1 and every free inverse semigroup on a nonempty alphabet are not finitely presented as semigroups (while the empty one is). (5 declarations; Schein 1975)

**Sources**: [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Schein 1975](https://doi.org/10.1007/bf01895947), *Free inverse semigroups are not finitely presentable*


