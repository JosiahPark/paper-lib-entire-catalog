# Equations

Area `PaperLib.GroupTheory.Equations` of DeepMind's PaperLib: 25 modules, 1,007 public theorems, 245 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgebraicallyClosed` | 35 | Algebraically Closed Groups, Existentially Closed Groups, and Scott's Theorem |
| `BuchiSenger` | 6 | The Büchi–Senger Undecidability Theorem |
| `CommutatorWidth/Basic` | 60 | Commutator Length, Square Length, and Exact Verbal Widths of Surface Words |
| `ConjunctCompiler` | 25 | Disjoint-Variable Conjunct Compiler for PE-Interpretations |
| `DenefDivisibility` | 24 | Denef's Power-Divisibility Relation and Undecidability over `ℤ` |
| `DiophantineProblem` | 121 | Diophantine Problems with Relations, PE-Definability, and PE-Interpretability |
| `DirectProducts` | 11 | Direct-Product Transfer for `DP(G, ab)` and Decidable Base Witnesses |
| `EquationReduction` | 4 | Syntactic Equation Reduction and Decidability Transfer for Groups |
| `ExponentSum` | 138 | Exponent-Sum Matrices and Nonsingular, $p$-Nonsingular, and Unimodular Equation Systems |
| `FreeMonoidAbelianization` | 30 | Free Monoid Abelianization, Primitive-Word Commutation, and Diophantine Equivalence |
| `GeodesicLanguage` | 8 | Regularity of the Geodesic Language in Word-Hyperbolic Groups (Cannon's Theorem) |
| `GroupWordCompiler` | 20 | Syntactic Group Word Compiler for PE-Interpretations |
| `HyperbolicPillar` | 23 | Regular Geodesic Languages, Quasi-Isometrically Embeddable Constraints, and Hyperbolic Equations |
| `KappaExistentiallyClosed` | 38 | `κ`-Existentially Closed Groups, Multiple HNN Extensions, and Kaya–Kegel–Kuzucuoğlu Embedding |
| `Nonsingular` | 65 | Solvability of Nonsingular Group Equations, Local $p$-Indicability, and Howie Quasivarieties |
| `Overgroup` | 30 | Solvability in Overgroups and Levin's Wreath Solution Theorem |
| `PositiveTheory` | 74 | Single-Equation Reductions, Positive Formulas, and Merzljakov's Theorem |
| `PowerEquation` | 50 | Fine–Wilf Word Periodicity, Power Equations, and Vaught's Square Condition |
| `RingReduction` | 5 | Syntactic Equation Reduction and Decidability Transfer for Rings |
| `RingTermCompiler` | 8 | Syntactic Ring Term Compiler for PE-Interpretations |
| `Shmelkin` | 52 | Shmel'kin's Theorem for Systems of Equations over Nilpotent Groups |
| `Unimodular` | 60 | Unimodular Equations over Groups and the Kervaire--Laudenbach Conjecture |
| `VerballyClosed/Abelian` | 18 | Verbally Closed Subgroups of Abelian Groups and Mazhuga's Theorem |
| `VerballyClosed/Basic` | 81 | Verbally Closed Subgroups, Relatively Algebraically Closed Subgroups, and Retracts |
| `VerballyClosed/Witnesses` | 21 | Separating Witnesses for Verbally Closed, Relatively Algebraically Closed, and Retract Subgroups |

### Algebraically Closed Groups, Existentially Closed Groups, and Scott's Theorem

`PaperLib.GroupTheory.Equations.AlgebraicallyClosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/AlgebraicallyClosed.lean) · 35 public theorems · 17 definitions · 977 lines

Building on B. H. Neumann's coordinate-group criterion and F. Levin's positive-exponent wreath theorem (`PaperLib.GroupTheory.Equations.Overgroup`), this module formalizes consistency of finite equation-inequation systems over a group, B. H. Neumann's equivalence between algebraically closed and existentially closed groups, their structural simplicity and rootability, and W. R. Scott's 1951 embedding theorem:

1. **Consistency, algebraically closed groups, and existentially closed groups**: `TauCeti.EqIneqSystem.IsConsistentOver`, `Group.IsAlgebraicallyClosed`, and `Group.IsExistentiallyClosed` formalize consistency and closedness over `G`, with B. H. Neumann's equivalence `Group.isExistentiallyClosed_iff_isAlgebraicallyClosed` proved via `orderOf_commutator_inl_inr_ofAdd_one` and iterated HNN conjugacy extensions.
2. **Structural properties and concrete non-examples**: Every algebraically closed group is divisible (`IsAlgebraicallyClosed.exists_pow_eq`), realizes conjugacy iff element orders agree (`IsAlgebraicallyClosed.isConj_iff_orderOf_eq`), contains elements of every finite order `m ≥ 1` (`IsAlgebraicallyClosed.exists_orderOf_eq`), is infinite, simple (`IsAlgebraicallyClosed.isSimpleGroup`), nonabelian, and centerless, whereas `Multiplicative ℚ`, finite groups (`Equiv.Perm (Fin 3)`), and free groups are not.
3. **Scott's embedding theorem and existence of algebraically closed groups**: Indexing all consistent finite equation-inequation systems over `G : Type u` within `Type u`, amalgamating witnessing overgroups simultaneously via `Monoid.PushoutI`, and passing to the `ℕ`-indexed directed group colimit embeds `G` into an existentially and algebraically closed group `G* : Type u` (`exists_embedding_isExistentiallyClosed`, `exists_embedding_isAlgebraicallyClosed`) and proving `exists_isAlgebraicallyClosed`.

**Main declarations**

- `TauCeti.EqIneqSystem.IsConsistentOver`, `TauCeti.EqIneqSystem.isConsistentOver_empty`, `TauCeti.EqIneqSystem.not_isConsistentOver_one_ineq`
- `Group.IsAlgebraicallyClosed`, `Group.IsExistentiallyClosed`, `Group.orderOf_commutator_inl_inr_ofAdd_one`, `Group.isExistentiallyClosed_iff_isAlgebraicallyClosed`, `Group.isAlgebraicallyClosed_iff_forall_finite`, `Group.isExistentiallyClosed_iff_forall_finite`
- `Group.IsAlgebraicallyClosed.exists_pow_eq`, `Group.IsAlgebraicallyClosed.isConj_iff_orderOf_eq`, `Group.IsAlgebraicallyClosed.exists_orderOf_eq`, `Group.IsAlgebraicallyClosed.infinite`, `Group.IsAlgebraicallyClosed.isSimpleGroup`, `Group.IsAlgebraicallyClosed.exists_not_commute`, `Group.IsAlgebraicallyClosed.center_eq_bot`
- `Group.exists_embedding_isExistentiallyClosed`, `Group.exists_embedding_isAlgebraicallyClosed`, `Group.exists_isExistentiallyClosed`, `Group.exists_isAlgebraicallyClosed`
- `Group.not_isAlgebraicallyClosed_of_isMulTorsionFree`, `Group.not_isAlgebraicallyClosed_multiplicative_rat`, `Group.not_isExistentiallyClosed_multiplicative_rat`, `Group.not_isAlgebraicallyClosed_of_finite`, `Group.not_isAlgebraicallyClosed_perm_fin_three`, `Group.not_isAlgebraicallyClosed_freeGroup`

**Literature-linked results**

- *theorem, exact match* — B. H. Neumann's (1952) theorem that every nontrivial algebraically closed group is existentially closed and simple (with elements of equal order conjugate), and Scott's (1951) embedding theorem into existentially closed groups. (10 declarations; Scott 1951; Neumann 1952; Higman & Scott 1988)

**Sources**: [Higman & Scott 1988](https://openalex.org/W656263666), *Existentially Closed Groups*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Scott 1951](https://doi.org/10.1090/s0002-9939-1951-0040299-6), *Algebraically closed groups*; [Neumann 1952](https://doi.org/10.1112/jlms/s1-27.2.247), *A Note on Algebraically Closed Groups*


### The Büchi–Senger Undecidability Theorem

`PaperLib.GroupTheory.Equations.BuchiSenger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/BuchiSenger.lean) · 6 public theorems · 9 definitions · 1,046 lines

This module proves the **Büchi–Senger theorem** (Corollary 4 of Büchi–Senger 1988) under standard Lean axioms: on any finite alphabet `α` with `2 ≤ Nat.card α`, satisfiability of systems of word equations over `FreeMonoid α` augmented either with equal-letter-count constraints `||u||_s = ||v||_s` (`FreeMonoid.EqSystemSatisfiableCount`) or with abelianization constraints `ab(u) = ab(v)` (`FreeMonoid.EqSystemSatisfiableAb`) is undecidable (`¬ ComputablePred`).

**Main declarations**

- `FreeMonoid.not_computablePred_eqSystemSatisfiableCount`: undecidability of word equations with letter-count constraints when `2 ≤ Nat.card α`.
- `FreeMonoid.not_computablePred_eqSystemSatisfiableAb`: undecidability of word equations with abelianization constraints when `2 ≤ Nat.card α`.
- `FreeMonoid.computablePred_eqSystemSatisfiableCount_of_isEmpty`, `FreeMonoid.computablePred_eqSystemSatisfiableAb_of_isEmpty`: decidability on empty alphabets.
- `FreeMonoid.mul_comm_of_subsingleton`, `FreeMonoid.abelianize_injective_of_subsingleton`: commutativity and injectivity of abelianization when `Subsingleton α`.

**Literature-linked results**

- *theorem, exact match* — Büchi–Senger theorem (1988, Corollary 4): on any finite alphabet of size ≥ 2, satisfiability of word equations with equal-letter-count or abelianization constraints is undecidable (reduced from Hilbert's Tenth Problem). (4 declarations; Büchi & Senger 1988)

**Sources**: [Shlapentokh 2006](https://doi.org/10.1017/cbo9780511542954), *Hilbert's Tenth Problem*; [Murty & Fodden 2019](https://doi.org/10.1090/stml/088), *Hilbert’s Tenth Problem*; [Holt, Rees & Röver 2017](https://doi.org/10.1017/9781316588246), *Groups, Languages and Automata*; [Büchi & Senger 1988](https://doi.org/10.1002/malq.19880340410), *Definability in the Existential Theory of Concatenation and Undecidable Extensions of this Theory*


### Commutator Length, Square Length, and Exact Verbal Widths of Surface Words

`PaperLib.GroupTheory.Equations.CommutatorWidth.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/CommutatorWidth/Basic.lean) · 60 public theorems · 9 definitions · 849 lines

Flags: 2 formalization caveats

This module develops commutator length $\mathrm{cl}_G(g)$ and square length $\mathrm{sq}_G(g)$ in arbitrary groups, the Lyndon–Newman and Dyck three-square identities, and the Culler–Edmunds exact genus formulas $\mathrm{cl}(W_g) = g$ and $\mathrm{sq}(W_g) = 2 g + 1$ ($g \ge 1$) for orientable surface words $W_g = [a_1, b_1] \cdots [a_g, b_g]$ in free groups.

**Main declarations**

- `Group.IsProdOfCommutators`, `Group.elemCommutatorLength`, `Group.squareSubgroup`, `Group.IsProdOfSquares`, `Group.squareLength`, `Group.commutatorElement_eq_mul_three_sq`, `Group.commutator_le_squareSubgroup`, `Group.squareLength_commutatorElement_le`, `Group.sq_mul_commutatorElement_eq_mul_three_sq`, `Group.IsProdOfCommutators.isProdOfSquares_two_mul_add_one`, `Group.squareLength_le_two_mul_commutatorLength_add_one`: verbal widths and Dyck's relation.
- `FreeGroup.surfaceCommutatorWord`, `FreeGroup.commutatorLength_surfaceCommutatorWord`, `FreeGroup.squareLength_surfaceCommutatorWord`, `FreeGroup.squareLength_commutatorElement_of_ne`: Culler's commutator-length and Edmunds' square-length formulas for orientable surface words.

**Literature-linked results**

- *theorem, exact match* — Lyndon–Newman and Dyck three-square identities: every commutator is a product of three squares and sq_G(g) ≤ 2 cl_G(g) + 1. (5 declarations; Dyck 1882; Lyndon & Newman 1973)
- *theorem, exact match* — Exact genus formulas in free groups: cl(W_g) = g (Culler 1981) and sq(W_g) = 2g + 1 for g ≥ 1 (Edmunds 1975; sq([x, y]) = 3). (3 declarations; Culler 1981; Edmunds 1975; Lyndon & Newman 1973)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Culler 1981](https://doi.org/10.1016/0040-9383(81)90033-1), *Using surfaces to solve equations in free groups*; [Edmunds 1975](https://doi.org/10.1080/00927877508822028), *On the endomorphism problem for free groups*; [Calegari & Fujiwara 2010](https://doi.org/10.4171/ggd/75), *Stable commutator length in word-hyperbolic groups*; [Dyck 1882](https://doi.org/10.1007/bf01443322), *Gruppentheoretische Studien*; [Lyndon & Newman 1973](https://doi.org/10.1090/s0002-9939-1973-0314997-5), *Commutators as products of squares*


### Disjoint-Variable Conjunct Compiler for PE-Interpretations

`PaperLib.GroupTheory.Equations.ConjunctCompiler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/ConjunctCompiler.lean) · 25 public theorems · 9 definitions · 618 lines

Provides the disjoint-variable block compiler (`blockVar`, `varMap`, `compileConjuncts`) and its semantic invariant (`ConjSat`, `satisfies_compileConjuncts_forward`, `satisfies_compileConjuncts_backward`), together with block patching (`patchBlock`) and constant substitution (`substSecondFormula`) used by both group and ring syntactic equation reductions.

**Main declarations**

- `blockVar`, `varMap`, `compileConjuncts`, `primrec₂_compileConjuncts`.
- `ConjSat`, `conjSat_congr_lt`, `satisfies_compileConjuncts_forward`, `satisfies_compileConjuncts_backward`.
- `patchBlock`, `patchBlock_eq_self`, `patchBlock_lt`, `patchBlock_ne_block`.
- `substSecondWord`, `substSecondFormula`, `satisfies_substSecondFormula`.
- `conjSat_singleton_interp`, `conjSat_singleton_dom`, `conjSat_singleton_const`.

**Literature-linked results**

- *theorem, close match* — Primitive recursiveness, soundness, and completeness of disjoint-variable conjunct compilation for Diophantine interpretability reductions. (5 declarations; Garreta, Miasnikov & Ovchinnikov 2020)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Garreta, Miasnikov & Ovchinnikov 2020](https://doi.org/10.1142/s1664360720500058), *Diophantine problems in solvable groups*


### Denef's Power-Divisibility Relation and Undecidability over `ℤ`

`PaperLib.GroupTheory.Equations.DenefDivisibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/DenefDivisibility.lean) · 24 public theorems · 9 definitions · 747 lines

Develops Denef's signed `p`-power divisibility relation `Int.IsPowDvd p x y` (`x |^p y`, meaning `y = ± x * p ^ r` for some `r : ℕ`) on the integers, constructs the canonical single-generator family `Multiplicative.intGenerators` and relational specification `denefPredSpec p` (encoding ordinary divisibility `x ∣ y` together with `Int.IsPowDvd p x y` on `Multiplicative ℤ`), proves the elementary positive-existential characterizations of positive `p ^ 3`-powers, exponent doubling, squaring, and multiplication for every base `1 < p`, and deduces positive-existential interpretability of the ring `ℤ` and undecidability of the Diophantine problem `DP(ℤ, |, |^p)` (**Denef's Theorem**, 1978).

**Main declarations**

- **Signed power-divisibility (`|^p`) on `ℤ`**: `Int.IsPowDvd`, `Int.isPowDvd_def`, `Int.isPowDvd_iff`, `Int.isPowDvd_refl`, `Int.isPowDvd_neg_left`, `Int.isPowDvd_neg_right`, `Int.zero_isPowDvd_iff`, `Int.isPowDvd_zero_iff`, `Int.isPowDvd_one_iff`, `Int.isPowDvd_two_three_neg_twelve`, `Int.not_isPowDvd_two_two_six`.
- **Canonical generators & Denef relation specification**: `Multiplicative.intGenerators`, `Multiplicative.intGenerators_def`, `Multiplicative.val_intGenerators`, `denefPredSpec`, `denefPredSpec_def`, `length_denefPredSpec`.
- **Arithmetic characterizations of powers, squaring, and multiplication (`1 < p`)**: `Int.isPowDvd_one_and_pow_three_sub_one_dvd_iff`, `Int.isPowDvd_pow_add_one_iff`, `Int.eq_sq_iff_exists_isPowDvd`, `Int.mul_eq_iff_exists_sq`.
- **PE-definability, PE-interpretability of `ℤ`, and Denef's undecidability theorem**: `isPEDefinableIn_sq_denefPredSpec`, `isPEDefinableIn_mul_denefPredSpec`, `isPEInterpretableRing_int_denefPredSpec`, `not_isDecidableDP_int_denefPredSpec`, `not_isDecidableDP_int_denefPredSpec_of_prime`, `not_isDecidableDP_denefPredSpec_of_generators`.

**Literature-linked results**

- *theorem, exact match* — Denef's theorem (1978): squaring and multiplication are positive-existentially definable from (+, |, |^p) over ℤ, so the Diophantine problem DP(ℤ, |, |^p) is undecidable. (7 declarations; Denef 1978)

**Sources**: [Shlapentokh 2006](https://doi.org/10.1017/cbo9780511542954), *Hilbert's Tenth Problem*; [Murty & Fodden 2019](https://doi.org/10.1090/stml/088), *Hilbert’s Tenth Problem*; [Denef 1978](https://doi.org/10.1090/s0002-9947-1978-0491583-7), *The Diophantine problem for polynomial rings and fields of rational functions*


### Diophantine Problems with Relations, PE-Definability, and PE-Interpretability

`PaperLib.GroupTheory.Equations.DiophantineProblem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/DiophantineProblem.lean) · 121 public theorems · 59 definitions · 1,440 lines

General syntactic framework for Diophantine problems over groups, monoids, and rings enriched with finitary relational constraints (`RelSpec`), generating-set invariance, undecidability of the ring Diophantine problem over `ℤ` (Hilbert's Tenth Problem), positive-existential definability (`Set.IsPEDefinableIn`), and positive-existential interpretability (`IsPEInterpretableGroup`, `IsPEInterpretableRing`). See `PaperLib.GroupTheory.Equations.EquationReduction` for syntactic equation reduction, many-one decidability transfer, and direct-product undecidability transfer.

**Main declarations**

- **Relational specifications & group Diophantine problem**: `RelSpec`, `GroupEqWord`, `GroupEqWord.eval`, `GroupRelAtom`, `GroupEqClause`, `GroupEqFormula`, `IsDecidableDP`, `isDecidableDP_iff_formula`, `abelianPredSpec`, `IsDecidableDPAb`, `isDecidableDP_iff_of_generators`, `isDecidableDPAb_iff_of_generators`.
- **Monoid & ring Diophantine problems**: `MonoidEqWord`, `MonoidEqWord.eval`, `MonoidRelAtom`, `MonoidEqClause`, `MonoidEqFormula`, `IsDecidableMonoidDP`, `RingEqTerm`, `RingEqTerm.eval`, `RingRelAtom`, `RingEqClause`, `RingEqFormula`, `IsDecidableRingDP`, `not_isDecidableRingDP_int`.
- **PE-definability and PE-interpretability**: `Set.IsPEDefinableIn`, `Set.isPEDefinableIn_centralizer`, `interpTuplePred`, `IsPEInterpretableGroup`, `IsPEInterpretableGroup.of_dimOne`, `IsPEInterpretableGroup.refl`, `IsPEInterpretableRing`, `IsPEInterpretableRing.of_dimOne`.

**Literature-linked results**

- *theorem, close match* — Generating-set invariance of decidability of DP(G, R) and DP(G, ab), undecidability of the ring Diophantine problem over ℤ (Hilbert's Tenth Problem), and PE-definability of centralizers. (5 declarations; Garreta, Miasnikov & Ovchinnikov 2020; Shlapentokh 2006)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Shlapentokh 2006](https://doi.org/10.1017/cbo9780511542954), *Hilbert's Tenth Problem*; [Murty & Fodden 2019](https://doi.org/10.1090/stml/088), *Hilbert’s Tenth Problem*; [Garreta, Miasnikov & Ovchinnikov 2020](https://doi.org/10.1142/s1664360720500058), *Diophantine problems in solvable groups*; [Kharlampovich, López & Myasnikov 2020](https://doi.org/10.1090/mcom/3533), *The Diophantine problem in some metabelian groups*


### Direct-Product Transfer for `DP(G, ab)` and Decidable Base Witnesses

`PaperLib.GroupTheory.Equations.DirectProducts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/DirectProducts.lean) · 11 public theorems · 1 definitions · 356 lines

Proves direct-product undecidability transfer (`\label{l: DPab_in_direct_products}`): if either factor of a direct product `G₁ × G₂` has an undecidable Diophantine problem with abelianisation constraints (`DP(Gᵢ, ab)`), then so does `G₁ × G₂` relative to any finite generating set. Also provides the (under standard Lean axioms) decidable base `isDecidableDPAb_punit` and nontrivial satisfiability / unsatisfiability witnesses over `FreeGroup (Fin 2)` and `ℤ`.

**Main declarations**

- **Product generating sets & direct-product transfer (`\label{l: DPab_in_direct_products}`)**: `Group.Generators.prod`, `isDecidableDPAb_of_prod_left`, `isDecidableDPAb_of_prod_right`, `not_isDecidableDPAb_prod_of_left`, `not_isDecidableDPAb_prod_of_right`, `not_isDecidableDPAb_of_prod_left_finite`, `not_isDecidableDPAb_of_prod_right_finite`.
- **Decidable base and (under standard Lean axioms) separation witnesses**: `isDecidableDPAb_punit`, `exists_satisfiable_and_unsatisfiable_abelian_freeGroup2`, `exists_satisfiable_and_unsatisfiable_ring_int`.

**Literature-linked results**

- *theorem, close match* — Direct-product transfer for Diophantine problems with abelianization constraints: decidability of DP(G₁ × G₂, ab) descends to both factors, so undecidability lifts from either factor. (7 declarations; Garreta, Miasnikov & Ovchinnikov 2020)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Garreta, Miasnikov & Ovchinnikov 2020](https://doi.org/10.1142/s1664360720500058), *Diophantine problems in solvable groups*


### Syntactic Equation Reduction and Decidability Transfer for Groups

`PaperLib.GroupTheory.Equations.EquationReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/EquationReduction.lean) · 4 public theorems · 3 definitions · 896 lines

Constructs the syntactic equation-reduction compiler for positive-existential interpretations of groups inside enriched groups (`equation_reduction_group`, `equation_reduction_group_isSatisfiable`), and proves primitive-recursive many-one decidability transfer (`\label{prop:DPred}`): `manyOneReducible_formula_of_isPEInterpretableGroup`, `isDecidableDP_of_isPEInterpretableGroup`.

**Main declarations**

- `equation_reduction_group`, `equation_reduction_group_isSatisfiable`.
- `manyOneReducible_formula_of_isPEInterpretableGroup`, `isDecidableDP_of_isPEInterpretableGroup`.

**Literature-linked results**

- *theorem, close match* — Primitive-recursive syntactic equation reduction for PE-interpretations of groups: if H is PE-interpretable in G, then DP(H) many-one reduces to DP(G). (4 declarations; Garreta, Miasnikov & Ovchinnikov 2020; Kharlampovich, López & Myasnikov 2020)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Garreta, Miasnikov & Ovchinnikov 2020](https://doi.org/10.1142/s1664360720500058), *Diophantine problems in solvable groups*; [Kharlampovich, López & Myasnikov 2020](https://doi.org/10.1090/mcom/3533), *The Diophantine problem in some metabelian groups*


### Exponent-Sum Matrices and Nonsingular, $p$-Nonsingular, and Unimodular Equation Systems

`PaperLib.GroupTheory.Equations.ExponentSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/ExponentSum.lean) · 138 public theorems · 14 definitions · 1,158 lines

Over a group $G$ and variable alphabet $X$, a formal group equation is an element of the free product $G[X] = G * F(X)$ (`TauCeti.GroupAlgGeom.GX G X`). Abelianizing the variable factor while killing all coefficients in $G$ produces the finitely supported integer exponent-sum vector `exponentSum w : X →₀ ℤ`, its coordinate entries `expSum x w : ℤ`, and its scalar extensions `expSumRow R w : X →₀ R` to any ring $R$ (with rational and modular specializations `exponentSumRat` and `exponentSumZMod p`).

**Main declarations**

- `TauCeti.GroupAlgGeom.exponentSumHom`, `TauCeti.GroupAlgGeom.exponentSum`, `TauCeti.GroupAlgGeom.expSum`, `TauCeti.GroupAlgGeom.expSumRow`, `TauCeti.GroupAlgGeom.exponentSumRat`, `TauCeti.GroupAlgGeom.exponentSumZMod`.
- `TauCeti.GroupAlgGeom.IsNonsingular`, `TauCeti.GroupAlgGeom.IsNonsingularSystem`, `TauCeti.GroupAlgGeom.IsPNonsingular`, `TauCeti.GroupAlgGeom.IsPNonsingularSystem`, `TauCeti.GroupAlgGeom.IsUnimodular`, `TauCeti.GroupAlgGeom.IsUnimodularSystem`.
- `TauCeti.GroupAlgGeom.isNonsingular_iff_linearIndependent_int`, `TauCeti.GroupAlgGeom.IsPNonsingular.isNonsingular`, `TauCeti.GroupAlgGeom.IsUnimodular.isNonsingular`, `TauCeti.GroupAlgGeom.map_id_freeGroup_injective`.
- `TauCeti.GroupAlgGeom.mikheenkoWords`, `TauCeti.GroupAlgGeom.mikheenkoWords_system_properties`.

**Literature-linked results**

- *theorem, exact match* — Implication hierarchy unimodular ⇒ p-nonsingular ⇒ nonsingular, finite-subsystem characterizations, and strict separation via Mikheenko's 3×3 word system (nonsingular and 2,3-nonsingular, not 5-nonsingular or unimodular). (10 declarations; Howie 1981; Gerstenhaber & Rothaus 1962; Edjvet & Juhász 2010)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Howie 1981](https://doi.org/10.1515/crll.1981.324.165), *On pairs of 2-complexes and systems of equations over groups.*; [Gerstenhaber & Rothaus 1962](https://doi.org/10.1073/pnas.48.9.1531), *The Solution of Sets of Equations in Groups*; [Gersten 1987](https://doi.org/10.1515/9781400882083-007), *Nonsingular Equations of Small Weight over Groups*; [Edjvet & Juhász 2010](https://doi.org/10.1080/00927870902971312), *Nonsingular Equations over Groups II*


### Free Monoid Abelianization, Primitive-Word Commutation, and Diophantine Equivalence

`PaperLib.GroupTheory.Equations.FreeMonoidAbelianization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/FreeMonoidAbelianization.lean) · 30 public theorems · 10 definitions · 959 lines

This module develops the combinatorial and computability foundations for the Büchi–Senger theorem on free monoids `FreeMonoid Σ`:

1. **Word evaluation, letter counts, and abelianization**: `FreeMonoid.wordEval`, `FreeMonoid.letterCount`, `FreeMonoid.abelianize`, and the equivalence between `ab(u) = ab(v)`, list permutation `u.toList.Perm v.toList`, and equality of all letter counts `∀ s, ||u||_s = ||v||_s`.
2. **Primitive-word commutation**: characterization of centralizers `W * a = a * W ↔ ∃ n, W = a^n` and `W * (a^m * b) = (a^m * b) * W ↔ ∃ t, W = (a^m * b)^t` for distinct letters `a ≠ b`.
3. **Diophantine satisfiability and constraint equivalence**: `FreeMonoid.EqSystemSatisfiableCount`, `FreeMonoid.EqSystemSatisfiableAb`, and primitive-recursive many-one inter-reducibility between them over any finite alphabet `[Finite Σ] [Primcodable Σ]`.

**Main declarations**

- `FreeMonoid.wordEval`, `FreeMonoid.letterCount`, `FreeMonoid.abelianize`, `FreeMonoid.abelianize_eq_iff_perm`, `FreeMonoid.abelianize_eq_iff_forall_letterCount`.
- `FreeMonoid.mul_of_eq_of_mul_iff`, `FreeMonoid.comm_of_pow_mul_of_ne`.
- `FreeMonoid.EqSystemSatisfiableCount`, `FreeMonoid.EqSystemSatisfiableAb`.
- `FreeMonoid.computablePred_eqSystemSatisfiableAb_of_count`, `FreeMonoid.computablePred_eqSystemSatisfiableCount_of_ab`, `FreeMonoid.computablePred_eqSystemSatisfiableCount_iff_ab`.

**Literature-linked results**

- *theorem, exact match* — Characterization of free-monoid abelianization via list permutation and letter counts, and computability equivalence between letter-count and abelianization constraints. (4 declarations; Büchi & Senger 1988)

**Sources**: [Holt, Rees & Röver 2017](https://doi.org/10.1017/9781316588246), *Groups, Languages and Automata*; [Büchi & Senger 1988](https://doi.org/10.1002/malq.19880340410), *Definability in the Existential Theory of Concatenation and Undecidable Extensions of this Theory*


### Regularity of the Geodesic Language in Word-Hyperbolic Groups (Cannon's Theorem)

`PaperLib.GroupTheory.Equations.GeodesicLanguage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/GeodesicLanguage.lean) · 8 public theorems · 2 definitions · 355 lines

This module proves Cannon's regular geodesic language theorem under standard Lean axioms via cone-type finiteness in Rips-hyperbolic Cayley graphs:

1. **Word-length and Cayley Rips-hyperbolicity bridges**:
- `Group.Generators.wordLength_eq_cayleyWordLength_symmUnit` identifies Mathlib's `Group.Generators.wordLength` with `Group.cayleyWordLength (Group.symmUnit (Set.range P.val))`.
- `Group.Generators.isRipsHyperbolic_mulCayley` upgrades `TauCeti.IsWordHyperbolicGroup G` with a finite generating family `P : Group.Generators G ι` to combinatorial Rips hyperbolicity `P.mulCayley.IsRipsHyperbolic`.
2. **All-geodesics language and Cannon's theorem**:
- `Group.Generators.geodesicLanguage` defines `{w : List (ι × Bool) | P.IsGeodesic w}`.
- `Group.Generators.isRegular_geodesicLanguage_of_isRipsHyperbolic` proves via Myhill–Nerode and `R = 2 * δ + 1` ball-restricted distance-difference cone types that `P.geodesicLanguage.IsRegular` whenever `[Finite ι]` and `P.mulCayley.IsRipsHyperbolic`.
- `Group.Generators.exists_isRegular_geodesicLanguage_of_isWordHyperbolicGroup` derives the full surjective regular geodesic language statement for any `TauCeti.IsWordHyperbolicGroup G`.

**Main declarations**

- `Group.Generators.wordLength_eq_cayleyWordLength_symmUnit`
- `Group.Generators.isRipsHyperbolic_mulCayley`
- `Group.Generators.geodesicLanguage`, `Group.Generators.geodesicLanguage_def`, `Group.Generators.mem_geodesicLanguage`, `Group.Generators.nil_mem_geodesicLanguage`, `Group.Generators.wordProd_image_geodesicLanguage`
- `Group.Generators.isRegular_geodesicLanguage_of_isRipsHyperbolic`
- `Group.Generators.exists_isRegular_geodesicLanguage_of_isWordHyperbolicGroup`

**Literature-linked results**

- *theorem, exact match* — Cannon's theorem (1984): for every finite generating set of a word-hyperbolic group, the language of geodesic words is regular (via finiteness of cone types in δ-hyperbolic Cayley graphs). (4 declarations; Cannon 1984; Gromov 1987; Epstein, Cannon, Holt et al. 1992)

**Sources**: [Epstein, Cannon, Holt et al. 1992](https://doi.org/10.1201/9781439865699), *Word Processing in Groups*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Holt, Rees & Röver 2017](https://doi.org/10.1017/9781316588246), *Groups, Languages and Automata*; [Cannon 1984](https://doi.org/10.1007/bf00146825), *The combinatorial structure of cocompact discrete hyperbolic groups*; [Gromov 1987](https://doi.org/10.1007/978-1-4613-9586-7_3), *Hyperbolic Groups*


### Syntactic Group Word Compiler for PE-Interpretations

`PaperLib.GroupTheory.Equations.GroupWordCompiler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/GroupWordCompiler.lean) · 20 public theorems · 4 definitions · 718 lines

Compiles `GroupEqWord` expressions (`compileGroupLetter`, `compileGroupWord`) and argument word lists (`compileGroupWordList`) into disjoint-variable group-equation conjuncts, proves their variable-bound, soundness, and completeness invariants, and establishes their primitive recursiveness (`primrec_compileGroupWord`, `primrec_compileGroupWordList`).

**Main declarations**

- `compileGroupLetter`, `compileGroupWordStep`, `compileGroupWord`, `compileGroupWordList`.
- `compileGroupWord_bound`, `compileGroupWord_forward`, `compileGroupWord_backward`.
- `compileGroupWordList_bound`, `compileGroupWordList_forward`, `compileGroupWordList_backward`.
- `primrec_compileGroupLetter`, `primrec_compileGroupWord`, `primrec_compileGroupWordList`.

**Literature-linked results**

- *theorem, close match* — Variable-bound, soundness, completeness, and primitive-recursiveness theorems for GroupEqWord compilation. (7 declarations; Garreta, Miasnikov & Ovchinnikov 2020)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Garreta, Miasnikov & Ovchinnikov 2020](https://doi.org/10.1142/s1664360720500058), *Diophantine problems in solvable groups*


### Regular Geodesic Languages, Quasi-Isometrically Embeddable Constraints, and Hyperbolic Equations

`PaperLib.GroupTheory.Equations.HyperbolicPillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/HyperbolicPillar.lean) · 23 public theorems · 5 definitions · 713 lines

Flags: **1 megatheorem** (stated, not proved) · 2 results depend on megatheorems

This module develops the formal-language and decidability infrastructure for quasi-isometrically embeddable rational constraints and systems of group equations in word-hyperbolic groups, together with the proof (under standard Lean axioms) of Cannon's regular geodesic language theorem and the Dahmani–Guirardel external pillar:

1. **Foundations (under standard Lean axioms)** (`Group.Generators.IsQIEmbedded`, `Group.Generators.IsQIEmbeddableRational`, `Group.Generators.EqConstraintSatisfiable`): quasi-isometrically embedded regular languages, quasi-isometrically embeddable rational subsets of a group, finite closure properties, and the unconditional reduction showing that every recognisable subset becomes quasi-isometrically embeddable rational whenever a regular language of geodesic representatives exists (`Group.Generators.IsRecognisable.isQIEmbeddableRational_of_exists_isRegular_geodesicLanguage`).
2. **Base cases (under standard Lean axioms) and hypothesis-sharpness witnesses** (unmarked, zero `.megatheoremAx` dependencies):
- Unconditional decidability (`ComputablePred`) of constraint-system satisfiability for every finite group (`Group.Generators.computablePred_eqConstraintSatisfiable_of_finite`) and quasi-isometric embeddability of all subsets of a finite group (`Group.Generators.isQIEmbeddableRational_of_finite_group`).
- Concrete separation witnesses showing that regularity of a representing language does not imply `IsQIEmbedded` (`Group.Generators.isRegular_alternating_not_isQIEmbedded`) and that `IsQIEmbeddableRational` is strictly broader than `IsRecognisable` on `Multiplicative ℤ` (`Group.Generators.isQIEmbeddableRational_singleton_one_int_not_isRecognisable`).
3. **Cannon's theorem (under standard Lean axioms) and the Dahmani–Guirardel megatheorem**:
- **Cannon's theorem** (`TauCeti.IsWordHyperbolicGroup.exists_isRegular_geodesicLanguage`, proved under standard Lean axioms via `PaperLib.GroupTheory.Equations.GeodesicLanguage`): every word-hyperbolic group admits a regular language of geodesic word representatives over any finite generating family, yielding `isQIEmbeddableRational_of_isRecognisable`.
- **Dahmani–Guirardel's theorem** (`TauCeti.IsWordHyperbolicGroup.computablePred_eqConstraintSatisfiable_qiRational`): decidability of finite systems of group equations with quasi-isometrically embeddable rational constraints in any word-hyperbolic group, specialized to recognisable constraints (`computablePred_eqConstraintSatisfiable_recognisable`) and finite-abelianization preimages (`computablePred_eqConstraintSatisfiable_abelianization`).

**Megatheorems (literature results taken as axioms)**

- `computablePred_eqConstraintSatisfiable_qiRational` — Dahmani–Guirardel Theorem for Quasi-Isometrically Embeddable Rational Constraints [Dahmani & Guirardel 2010; Dahmani 2009]

**Main declarations**

- `Group.Generators.IsQIEmbedded`, `Group.Generators.isQIEmbedded_def`, `Group.Generators.isQIEmbedded_iff`, `Group.Generators.IsQIEmbedded.isRegular`, `Group.Generators.IsQIEmbedded.of_isGeodesic`, `Group.Generators.IsQIEmbedded.inter_left`.
- `Group.Generators.IsQIEmbeddableRational`, `Group.Generators.isQIEmbeddableRational_def`, `Group.Generators.isQIEmbeddableRational_iff`, `Group.Generators.IsQIEmbeddableRational.isRational`, `Group.Generators.isQIEmbeddableRational_empty`, `Group.Generators.isQIEmbeddableRational_singleton`, `Group.Generators.IsQIEmbeddableRational.union`, `Group.Generators.isQIEmbeddableRational_of_finite`, `Group.Generators.IsRecognisable.isQIEmbeddableRational_of_exists_isRegular_geodesicLanguage`.
- `Group.Generators.EqConstraintSatisfiable`, `Group.Generators.eqConstraintSatisfiable_def`, `Group.Generators.eqConstraintSatisfiable_iff`.
- `Group.Generators.isQIEmbeddableRational_of_finite_group`, `Group.Generators.computablePred_eqConstraintSatisfiable_of_finite`, `Group.Generators.isRegular_alternating_not_isQIEmbedded`, `Group.Generators.isQIEmbeddableRational_singleton_one_int_not_isRecognisable`.
- `TauCeti.IsWordHyperbolicGroup.exists_isRegular_geodesicLanguage`, `TauCeti.IsWordHyperbolicGroup.isQIEmbeddableRational_of_isRecognisable`, `TauCeti.IsWordHyperbolicGroup.computablePred_eqConstraintSatisfiable_qiRational`, `TauCeti.IsWordHyperbolicGroup.computablePred_eqConstraintSatisfiable_recognisable`, `TauCeti.IsWordHyperbolicGroup.computablePred_eqConstraintSatisfiable_abelianization`.

**Literature-linked results**

- *theorem, exact match* — Axiomatized PaperLib megatheorem (not proved from standard Lean axioms): decidability of systems of equations with quasi-isometrically embeddable rational constraints in word-hyperbolic groups (Dahmani–Guirardel 2010, J. Topol. 3(2), Thm. 4.2 & Cor. 4.3; Dahmani 2009). (1 declaration; Dahmani & Guirardel 2010; Dahmani 2009)
- *theorem, exact match* — Unconditional proof of Cannon's regular geodesic language theorem, recognisability ⇒ QI-embeddable rationality, and decidability of equations with recognisable or abelianization constraints in word-hyperbolic groups (via the Dahmani–Guirardel megatheorem). (7 declarations; Cannon 1984; Dahmani & Guirardel 2010; Dahmani 2009)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Epstein, Cannon, Holt et al. 1992](https://doi.org/10.1201/9781439865699), *Word Processing in Groups*; [Holt, Rees & Röver 2017](https://doi.org/10.1017/9781316588246), *Groups, Languages and Automata*; [Dahmani 2009](https://doi.org/10.1007/s11856-009-0084-z), *Existential questions in (relatively) hyperbolic groups*; [Dahmani & Guirardel 2010](https://doi.org/10.1112/jtopol/jtq010), *Foliations for solving equations in groups: free, virtually free, and hyperbolic groups*; [Cannon 1984](https://doi.org/10.1007/bf00146825), *The combinatorial structure of cocompact discrete hyperbolic groups*


### `κ`-Existentially Closed Groups, Multiple HNN Extensions, and Kaya–Kegel–Kuzucuoğlu Embedding

`PaperLib.GroupTheory.Equations.KappaExistentiallyClosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/KappaExistentiallyClosed.lean) · 38 public theorems · 26 definitions · 1,428 lines

This module develops `κ`-existentially closed groups for an infinite cardinal `κ`, multiple identity HNN extensions, directed chain colimits over linear orders, the Kaya–Kegel–Kuzucuoğlu embedding theorem into `κ`-existentially closed groups of prescribed cardinality, and the exponential lower bound $2^{<\kappa} \le \#G$:

1. **Systems of equations and inequations & `κ`-existentially closed groups**: Over `TauCeti.GroupAlgGeom.GX G X` and `TauCeti.GroupAlgGeom.eval`, we define `Group.IsEqIneqSolution`, `Group.IsEqIneqConsistentOver`, and `Group.IsKappaExistentiallyClosed`, proving isomorphism invariance, monotonicity, equivalence with `Group.IsExistentiallyClosed` at `κ = ℵ₀`, trivial center, `#G ≤ #(MulAut G)`, non-existence of finite `κ`-existentially closed groups for `ℵ₀ ≤ κ`, and simultaneous conjugation of `< κ`-sized subsets along subgroup isomorphisms via HNN extensions.
2. **Multiple identity HNN extensions (`Group.MultiHNN`)**: Given `A : I → Subgroup G`, `Group.MultiHNN G A` amalgamates the single identity HNN extensions `HNNExtension G (A i) (A i) (MulEquiv.refl (A i))` over `G` via `Monoid.PushoutI`, providing injective base embedding, `Commute (base g) (t i) ↔ g ∈ A i`, generation by base and stable letters, and `#(MultiHNN G A) ≤ max (max #G #I) ℵ₀`.
3. **Directed chain colimits (`Group.ChainColimit`)**: Specializing Mathlib's `DirectLimit` to linear-order-indexed `DirectedSystem`s of groups, we expose `Group.ChainColimit`, `iota`, `lift`, cardinality bounds, lifting of `< κ`-sized subsets below cofinality, and preservation of `IsKappaExistentiallyClosed` along cofinal families.
4. **Kaya–Kegel–Kuzucuoğlu embedding and exponential lower bound**: For `ℵ₁ ≤ κ`, `ℵ₀ ≤ λ`, `λ ^< κ = λ`, and `#L ≤ λ`, every group `L` embeds into a `κ`-existentially closed group `G` of cardinality `#G = λ` (`Group.exists_embedding_isKappaExistentiallyClosed_card_eq`). Conversely, every `κ`-existentially closed group with `ℵ₀ ≤ κ` satisfies `2 ^< κ ≤ #G` (`Group.two_powerlt_le_of_isKappaExistentiallyClosed`).

**Main declarations**

- `Group.IsEqIneqSolution`, `Group.IsEqIneqConsistentOver`, `Group.IsKappaExistentiallyClosed`
- `Group.isKappaExistentiallyClosed_aleph0_iff_isExistentiallyClosed`, `Group.IsKappaExistentiallyClosed.isExistentiallyClosed`, `Group.IsKappaExistentiallyClosed.isAlgebraicallyClosed`, `Group.IsKappaExistentiallyClosed.center_eq_bot`, `Group.IsKappaExistentiallyClosed.card_le_card_mulAut`, `Group.not_isKappaExistentiallyClosed_of_finite`, `Group.IsKappaExistentiallyClosed.exists_conj_eq_of_mulEquiv`
- `Group.MultiHNN`, `Group.MultiHNN.base`, `Group.MultiHNN.t`, `Group.MultiHNN.base_injective`, `Group.MultiHNN.commute_base_t_iff`, `Group.MultiHNN.closure_base_union_t`, `Group.MultiHNN.mk_le`
- `Group.ChainColimit`, `Group.ChainColimit.iota`, `Group.ChainColimit.iota_injective`, `Group.ChainColimit.lift`, `Group.ChainColimit.exists_lift_set`, `Group.ChainColimit.isKappaExistentiallyClosed_of_cofinal`
- `Group.exists_embedding_isKappaExistentiallyClosed_card_eq`, `Group.two_powerlt_le_of_isKappaExistentiallyClosed`, `Group.exists_isKappaExistentiallyClosed_aleph_one`, `Group.not_isKappaExistentiallyClosed_zmod2`

**Literature-linked results**

- *theorem, close match* — Agreement at κ = ℵ₀ with ordinary existentially closed groups, injectivity of multiple HNN base embeddings and chain colimits, embedding every group into a κ-existentially closed group of prescribed cardinality, and the lower bound 2^{&lt;κ} ≤ #G. (11 declarations; Higman & Scott 1988; Scott 1951; Neumann 1952; Higman, Neumann & Neumann 1949)

**Sources**: [Higman & Scott 1988](https://openalex.org/W656263666), *Existentially Closed Groups*; [Kegel & Wehrfritz 1973](https://openalex.org/W653198658), *Locally Finite Groups*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Higman, Neumann & Neumann 1949](https://doi.org/10.1112/jlms/s1-24.4.247), *Embedding Theorems for Groups*; [Scott 1951](https://doi.org/10.1090/s0002-9939-1951-0040299-6), *Algebraically closed groups*; [Neumann 1952](https://doi.org/10.1112/jlms/s1-27.2.247), *A Note on Algebraically Closed Groups*


### Solvability of Nonsingular Group Equations, Local $p$-Indicability, and Howie Quasivarieties

`PaperLib.GroupTheory.Equations.Nonsingular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/Nonsingular.lean) · 65 public theorems · 10 definitions · 1,015 lines

Flags: states conjecture(s)

Building on the unified exponent-sum and nonsingularity/unimodularity infrastructure of `PaperLib.GroupTheory.Equations.ExponentSum`, this module develops solvability of systems of equations inside a group, in arbitrary overgroups, and within classes and quasivarieties of groups:

1. **Solvability in `G`, solvability in a class, compactness, and variable reduction**: `TauCeti.GroupAlgGeom.IsSolvableIn` and `TauCeti.GroupAlgGeom.IsSolvableInClass` (with its retraction characterization), finite-subsystem compactness `TauCeti.GroupAlgGeom.isSolvableInOvergroup_iff_forall_finite`, and reduction to finite systems on `ULift.{u} (Fin n)` variables (`exists_fin_system_equiv_of_finite`, `isSolvableInOvergroup_of_forall_finite_fin`).
2. **Locally $p$-indicable groups**: `Group.IsLocallyPIndicable`, implication from `Group.IsLocallyIndicable`, converse when a group is locally $p$-indicable for arbitrarily large primes $p$, and positive/negative witnesses on `Multiplicative ℤ` and `Multiplicative (ZMod 2)`.
3. **The Howie conjecture, Howie classes, Howie quasivarieties, and Howie subclasses**: `TauCeti.GroupAlgGeom.HowieConjectureAt` (pointwise at a group $G$, with finite-system and `Fin n`-variable compactness equivalences), `TauCeti.GroupAlgGeom.HowieConjecture` (universal in universe `u`, equivalent to `∀ G, HowieConjectureAt G` and to `IsHowieClass (fun _ _ ↦ True)`), `TauCeti.GroupAlgGeom.IsHowieClass`, `TauCeti.GroupAlgGeom.IsHowieQuasivariety`, `TauCeti.GroupAlgGeom.howieSubClass`, and `TauCeti.GroupAlgGeom.howieFinSubClass`.
4. **Divisible abelian base case and fundamental Howie quasivarieties**: solvability inside any divisible commutative group via Baer splitting (`IsNonsingularSystem.isSolvableIn_of_isDivisible`, `howieConjectureAt_of_isDivisible`), and proofs that the quasivarieties of trivial groups, torsion-free abelian groups, and all abelian groups are Howie quasivarieties.
5. **Concrete solvability and separation witnesses**: solvability of Mikheenko's $3 \times 3$ system inside `Multiplicative ℚ`, the square-root equation $x^2 = g$ over `Multiplicative ℤ` (nonsingular, non-unimodular, unsolvable in `ℤ`, solvable in $\mathbb{Q}$), and the singular unsolvable conjugacy equation $x a x^{-1} = a^2$ over `Multiplicative (ZMod 4)`.

**Main declarations**

- `TauCeti.GroupAlgGeom.IsSolvableIn`, `TauCeti.GroupAlgGeom.IsSolvableInClass`, `TauCeti.GroupAlgGeom.isSolvableInClass_iff_exists_retraction`, `TauCeti.GroupAlgGeom.isSolvableInOvergroup_iff_forall_finite`, `TauCeti.GroupAlgGeom.exists_fin_system_equiv_of_finite`, `TauCeti.GroupAlgGeom.isSolvableInOvergroup_of_forall_finite_fin`.
- `Group.IsLocallyPIndicable`, `Group.IsLocallyIndicable.isLocallyPIndicable`, `Group.isLocallyIndicable_of_locallyPIndicable_arbitrarily_large`.
- `TauCeti.GroupAlgGeom.HowieConjectureAt`, `TauCeti.GroupAlgGeom.HowieConjecture`, `TauCeti.GroupAlgGeom.howieConjectureAt_iff_forall_finite`, `TauCeti.GroupAlgGeom.howieConjectureAt_iff_forall_fin`, `TauCeti.GroupAlgGeom.howieConjecture_iff_forall_howieConjectureAt`, `TauCeti.GroupAlgGeom.IsHowieClass`, `TauCeti.GroupAlgGeom.IsHowieQuasivariety`, `TauCeti.GroupAlgGeom.howieSubClass`, `TauCeti.GroupAlgGeom.howieFinSubClass`.
- `TauCeti.GroupAlgGeom.IsNonsingularSystem.isSolvableIn_of_isDivisible`, `TauCeti.GroupAlgGeom.howieConjectureAt_of_isDivisible`, `TauCeti.GroupAlgGeom.isHowieQuasivariety_subsingleton`, `TauCeti.GroupAlgGeom.isHowieQuasivariety_torsionFreeAbelian`, `TauCeti.GroupAlgGeom.isHowieQuasivariety_mem_torsionFreeAbelian`, `TauCeti.GroupAlgGeom.isHowieQuasivariety_isMulCommutative`.
- `TauCeti.GroupAlgGeom.isSolvableIn_multiplicative_rat_mikheenkoWords`, `TauCeti.GroupAlgGeom.nonsingular_not_unimodular_sq_eq_int_witness`, `TauCeti.GroupAlgGeom.singular_not_isSolvableInOvergroup_conjEquationWord_zmod_four`.

**Literature-linked results**

- *conjecture, exact match* — Howie's conjecture (1981), generalizing Kervaire–Laudenbach to systems: every nonsingular system of equations over an arbitrary group G is solvable in an overgroup of G. (2 declarations; Howie 1981; Gerstenhaber & Rothaus 1962)
- *theorem, exact match* — Compactness of overgroup solvability, characterization via retractions, solvability of nonsingular systems in divisible abelian groups, and proof that abelian and torsion-free abelian groups form Howie quasivarieties. (10 declarations; Howie 1981; Howie 1982; Gerstenhaber & Rothaus 1962)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Howie 1981](https://doi.org/10.1515/crll.1981.324.165), *On pairs of 2-complexes and systems of equations over groups.*; [Howie 1982](https://doi.org/10.1007/bf01214717), *On locally indicable groups*; [Rhemtulla & Rolfsen 2002](https://doi.org/10.1090/s0002-9939-02-06413-4), *Local indicability in ordered groups: Braids and elementary amenable groups*; [Wise 2020](https://doi.org/10.1017/s1474748020000237), *Coherence, Local Indicability and Nonpositive Immersions*; [Gerstenhaber & Rothaus 1962](https://doi.org/10.1073/pnas.48.9.1531), *The Solution of Sets of Equations in Groups*


### Solvability in Overgroups and Levin's Wreath Solution Theorem

`PaperLib.GroupTheory.Equations.Overgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/Overgroup.lean) · 30 public theorems · 6 definitions · 537 lines

Given a group `G` and a system of formal equations `S ⊆ G[X] = G ∗ F(X)`, solutions need not exist inside `G` itself; a classical theory initiated by B. H. Neumann (1943, 1952) and F. Levin (1962) studies when `G` embeds into an overgroup `H ⊇ G` in which `S` acquires a simultaneous solution.

**Main declarations**

- `TauCeti.GroupAlgGeom.IsSolvableInOvergroup`, `TauCeti.GroupAlgGeom.isSolvableInOvergroup_iff_injective_coeff`, `TauCeti.GroupAlgGeom.isSolvableInOvergroup_iff_inl_not_mem_normalClosure`
- `TauCeti.GroupAlgGeom.conjEquationWord`, `TauCeti.GroupAlgGeom.exists_overgroup_conj_eq_of_orderOf_eq`, `TauCeti.GroupAlgGeom.isSolvableInOvergroup_conjEquationWord_iff`, `TauCeti.GroupAlgGeom.not_isSolvableInOvergroup_conjEquationWord_zmod_four`
- `RegularWreathProduct.const`, `RegularWreathProduct.const_injective`, `List.prod_ofFn_mul_rev_inv`, `List.prod_ofFn_palindromic`, `TauCeti.GroupAlgGeom.positiveExpWord`, `TauCeti.GroupAlgGeom.levinWreathSolution`, `TauCeti.GroupAlgGeom.prod_const_mul_levinWreathSolution`, `TauCeti.GroupAlgGeom.eval_positiveExpWord_levinWreathSolution`, `TauCeti.GroupAlgGeom.isSolvableInOvergroup_positiveExpWord`, `TauCeti.GroupAlgGeom.card_regularWreathProduct_zmod`, `TauCeti.GroupAlgGeom.exists_pow_eq_in_regularWreathProduct`, `TauCeti.GroupAlgGeom.isSolvableInOvergroup_root`

**Literature-linked results**

- *theorem, exact match* — B. H. Neumann's (1943) coordinate-group criterion (G ↪ G[X]/⟨⟨S⟩⟩), HNN conjugacy criterion (equal order), and F. Levin's (1962) theorem solving every single-variable positive-exponent equation in G ≀ C_n. (8 declarations; Neumann 1943; Higman, Neumann & Neumann 1949; Levin 1962)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Higman & Scott 1988](https://openalex.org/W656263666), *Existentially Closed Groups*; [Neumann 1943](https://doi.org/10.1112/jlms/s1-18.1.4), *Adjunction of Elements To Groups*; [Levin 1962](https://doi.org/10.1090/s0002-9904-1962-10868-4), *Solutions of equations over groups*; [Higman, Neumann & Neumann 1949](https://doi.org/10.1112/jlms/s1-24.4.247), *Embedding Theorems for Groups*


### Single-Equation Reductions, Positive Formulas, and Merzljakov's Theorem

`PaperLib.GroupTheory.Equations.PositiveTheory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/PositiveTheory.lean) · 74 public theorems · 7 definitions · 982 lines

Combining Lyndon's square theorem (`IsFreeGroup.isVaught`) with Mal'cev's conjunctive and disjunctive words unconditionally collapses finite systems and finite unions of algebraic sets over nonabelian free, fully residually free, and limit groups to single equations, and connects group algebraic geometry to Lyndon's positive homomorphism preservation and Merzljakov's formal Skolem word theorem for positive $\forall\exists$-sentences.

**Main declarations**

- `FirstOrder.Language.BoundedFormula.IsQFPositive`, `IsPositive.realize_of_leftInverse`, `IsPositiveExistential.realize_iff_of_leftInverse`, `TauCeti.Group.coeffStructure`.
- `FirstOrder.Language.group.forallEqOneSentence`, `FirstOrder.Language.group.existsNeOneSentence`, `FirstOrder.Language.group.qfPositive_iff_systems`, `FirstOrder.Language.group.qfPositive_iff_wordLists`.
- `IsFreeGroup.exists_V_singleton_eq_of_finite`, `IsFreeGroup.exists_V_singleton_eq_biUnion`, `TauCeti.LimitGroup.IsFullyResiduallyFree.exists_V_singleton_eq_of_finite`, `TauCeti.LimitGroup.IsFullyResiduallyFree.exists_V_singleton_eq_biUnion`, `TauCeti.GroupAlgGeom.exists_eval_eq_one_iff_of_isQFPositive`.
- `TauCeti.GroupAlgGeom.genericTuple`, `TauCeti.GroupAlgGeom.merzljakov_skolem_eval`, `TauCeti.GroupAlgGeom.merzljakov_generic_tfae`, `FirstOrder.Language.group.forallExistsSentence`, `FirstOrder.Language.group.merzljakov_freeGroup_tfae`, `FirstOrder.Language.group.nonPositiveForallExistsSentence`.

**Literature-linked results**

- *theorem, exact match* — Lyndon's (1959) positive homomorphism preservation, Mal'cev single-equation collapse of finite systems and unions over free/limit groups, and Merzljakov's (1966) formal Skolem word theorem for positive ∀∃-sentences over nonabelian free groups. (14 declarations; Lyndon 1959; Lyndon 1960; Makanin 1983; Makanin 1985)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Lyndon 1959](https://doi.org/10.2140/pjm.1959.9.143), *Properties preserved under homomorphism*; [Baumslag, Myasnikov & Remeslennikov 1999](https://doi.org/10.1006/jabr.1999.7881), *Algebraic Geometry over Groups I. Algebraic Sets and Ideal Theory*; [Makanin 1985](https://doi.org/10.1070/im1985v025n01abeh001269), *Decidability of the Universal and Positive Theories of a Free Group*; [Lyndon 1960](https://doi.org/10.1090/s0002-9947-1960-0151503-8), *Equations in free groups*; [Makanin 1983](https://doi.org/10.1070/im1983v021n03abeh001803), *Equations in a Free Group*


### Fine–Wilf Word Periodicity, Power Equations, and Vaught's Square Condition

`PaperLib.GroupTheory.Equations.PowerEquation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/PowerEquation.lean) · 50 public theorems · 1 definitions · 956 lines

Cancellation between powers of reduced words in free groups is governed by simultaneous periodicity of finite words over an alphabet. Building on `TauCeti`'s `List.commonPrefixLength`, `FreeGroup.norm_inv_mul_add_two_mul_commonPrefixLength`, `IsFreeGroup.commute_iff_exists_common_zpow`, `TauCeti.HeisenbergGroup`, and `Group.IsVaught`, this module develops:

1. **Word periodicity and the sharp Fine–Wilf theorem**: `List.HasWordPeriod p w` ($w_{i+p} = w_i$ for $i + p < |w|$), closure under prefixes, suffixes, infixes, reversals, and replications, the sharp greatest-common-divisor theorem `List.HasWordPeriod.gcd` at threshold $p + q - \gcd(p, q) \le |w|$, the threshold witness $[a, b, a]$ of length $2 + 3 - \gcd(2, 3) - 1 = 3$, and word-power prefix commutation.
2. **Two-power commutation and cyclically reduced three-power overlap**: commutation and cyclic root extraction for $x^m = y^n$ ($m, n \neq 0$) in any free group, reduced-word normal forms for powers of cyclically reduced elements of `FreeGroup α`, Fine–Wilf commutation under prefix overlap of $(u^{-1})^m$ and $v^n$, and pairwise commutation for cyclically reduced solutions of $x^m y^n z^p = 1$ with $m, n, p \ge 4$.
3. **Lyndon's square theorem and universal transfer**: Vaught's square condition `Group.IsVaught` in every free group (`IsFreeGroup.isVaught`, via Nielsen–Schreier rank reduction modulo $2$ and $2 \times 2$ determinant parity in `TauCeti.HeisenbergGroup ℤ`), cyclic parameterization of $x^2 y^2 z^2 = 1$ and $x^2 y^2 = z^2$, permanence under subgroups, embeddings, isomorphisms, products, and residual separation (yielding Vaught's condition for residually free, fully residually free, and limit groups), and sharpness witnesses in exponent and `DihedralGroup n`.

**Main declarations**

- `List.HasWordPeriod`: word periodicity predicate $w_{i+p} = w_i$ ($i + p < |w|$) on `List α`.
- `List.HasWordPeriod.getElem_eq_getElem_mod`, `List.hasWordPeriod_replicate_flatten`, `List.eq_replicate_flatten_take_of_hasWordPeriod`: modular residue indexing and power decomposition under divisibility of word length.
- `List.HasWordPeriod.gcd`, `List.HasWordPeriod.getElem_eq_getElem_mod_gcd`: the Fine–Wilf periodicity theorem at length threshold $p + q - \gcd(p, q) \le |w|$.
- `List.hasWordPeriod_pair_three_and_not_one_of_ne`, `List.exists_hasWordPeriod_two_three_not_one`: sharpness of the Fine–Wilf threshold $p + q - d$.
- `List.replicate_flatten_comm_of_take_eq`, `List.replicate_flatten_comm_of_le_commonPrefixLength`: common-root decomposition and free-monoid commutation of word powers sharing a prefix of length at least $|u| + |v| - \gcd(|u|, |v|)$.
- `IsFreeGroup.commute_of_zpow_eq_zpow`, `IsFreeGroup.exists_common_zpow_of_zpow_eq_zpow`, `IsFreeGroup.commute_of_pow_eq_pow`, `IsFreeGroup.exists_common_zpow_of_pow_eq_pow`: two-power commutation and common cyclic root extraction in arbitrary free groups.
- `FreeGroup.toWord_pow_of_isCyclicallyReduced`, `FreeGroup.norm_pow_of_isCyclicallyReduced`, `FreeGroup.commute_of_isCyclicallyReduced_of_le_commonPrefixLength`, `FreeGroup.commute_of_pow_mul_pow_mul_pow_eq_one_of_isCyclicallyReduced`: cyclically reduced power normal form, Fine–Wilf overlap commutation, and high-exponent ($m, n, p \ge 4$) three-power commutation in `FreeGroup α`.
- `FreeGroup.isVaught`, `IsFreeGroup.exists_common_zpow_of_sq_mul_sq_mul_sq_eq_one`, `IsFreeGroup.commute_of_sq_mul_sq_eq_sq`: Lyndon's square theorem consequences for free groups.
- `Group.IsVaught.of_injective`, `MulEquiv.isVaught_iff`, `Group.IsVaught.subgroup`, `Group.IsVaught.prod`, `Group.IsVaught.pi`, `Group.IsVaught.of_forall_exists_monoidHom`, `TauCeti.LimitGroup.IsFullyResiduallyFree.isVaught`, `TauCeti.LimitGroup.IsLimitGroup.isVaught`: permanence and transfer of Vaught's square condition.
- `FreeGroup.mul_sq_mul_eq_one_and_not_commute_of_ne`, `DihedralGroup.not_isVaught`: exponent-$1$ and dihedral ($n \ge 3$) sharpness counterexamples.

**Literature-linked results**

- *theorem, exact match* — Fine–Wilf theorem (1965): a word of length ≥ p + q - gcd(p, q) with periods p and q has period gcd(p, q), with sharp counterexample at length p + q - gcd(p, q) - 1. (3 declarations; Fine & Wilf 1965)
- *theorem, exact match* — Lyndon–Schützenberger (1962) theorem on a^m b^n c^p = 1 in free groups, Lyndon's square theorem (x² y² = z² ⇒ [x, y] = 1, Vaught's condition), and transfer to fully residually free and limit groups. (9 declarations; Lyndon & Schützenberger 1962; Lyndon 1960; Baumslag, Myasnikov & Remeslennikov 1999)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Holt, Rees & Röver 2017](https://doi.org/10.1017/9781316588246), *Groups, Languages and Automata*; [Fine & Wilf 1965](https://doi.org/10.1090/s0002-9939-1965-0174934-9), *Uniqueness theorems for periodic functions*; [Lyndon & Schützenberger 1962](https://doi.org/10.1307/mmj/1028998766), *The equation $a^M=b^Nc^P$ in a free group.*; [Lyndon 1960](https://doi.org/10.1090/s0002-9947-1960-0151503-8), *Equations in free groups*; [Baumslag, Myasnikov & Remeslennikov 1999](https://doi.org/10.1006/jabr.1999.7881), *Algebraic Geometry over Groups I. Algebraic Sets and Ideal Theory*


### Syntactic Equation Reduction and Decidability Transfer for Rings

`PaperLib.GroupTheory.Equations.RingReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/RingReduction.lean) · 5 public theorems · 7 definitions · 1,298 lines

Constructs the syntactic equation-reduction compiler for positive-existential interpretations of rings inside enriched groups (`equation_reduction_ring`, `equation_reduction_ring_isSatisfiable`), proves primitive-recursive many-one decidability transfer (`\label{prop:DPred}` / `\label{RedCor}`): `manyOneReducible_formula_of_isPEInterpretableRing`, `isDecidableRingDP_of_isPEInterpretableRing`, and deduces undecidability of `DP(G, R_G)` whenever `(ℤ, [])` is PE-interpretable in `(G, R_G)` (`not_isDecidableDP_of_isPEInterpretableRing_int`).

**Main declarations**

- `equation_reduction_ring`, `equation_reduction_ring_isSatisfiable`.
- `manyOneReducible_formula_of_isPEInterpretableRing`, `isDecidableRingDP_of_isPEInterpretableRing`, `not_isDecidableDP_of_isPEInterpretableRing_int`.

**Literature-linked results**

- *theorem, close match* — Syntactic ring-equation reduction for PE-interpretations: if the ring ℤ is PE-interpretable in an enriched group G, then DP(G) is undecidable (via Hilbert's Tenth Problem). (5 declarations; Garreta, Miasnikov & Ovchinnikov 2020; Kharlampovich, López & Myasnikov 2020; Shlapentokh 2006)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Shlapentokh 2006](https://doi.org/10.1017/cbo9780511542954), *Hilbert's Tenth Problem*; [Garreta, Miasnikov & Ovchinnikov 2020](https://doi.org/10.1142/s1664360720500058), *Diophantine problems in solvable groups*; [Kharlampovich, López & Myasnikov 2020](https://doi.org/10.1090/mcom/3533), *The Diophantine problem in some metabelian groups*


### Syntactic Ring Term Compiler for PE-Interpretations

`PaperLib.GroupTheory.Equations.RingTermCompiler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/RingTermCompiler.lean) · 8 public theorems · 11 definitions · 816 lines

Compiles integer constants (`compileNatConst`, `compileIntConst`) and arbitrary `RingEqTerm` expressions (`compileRingTerm`) into disjoint-variable group-equation conjuncts, proves their variable-bound, soundness, and completeness invariants, and establishes primitive recursiveness of `compileRingTerm` via a shift-invariant raw compiler (`compileRingTermRaw`, `resolveRaw`, `primrec_compileRingTerm`).

**Main declarations**

- `compileNatConst`, `compileIntConst`, `compileRingTerm`.
- `compileRingTerm_bound`, `compileRingTerm_forward`, `compileRingTerm_backward`.
- `primrec_compileRingTerm`.

**Literature-linked results**

- *theorem, close match* — Variable-bound, soundness, completeness, and primitive-recursiveness theorems for RingEqTerm compilation. (4 declarations; Garreta, Miasnikov & Ovchinnikov 2020)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Garreta, Miasnikov & Ovchinnikov 2020](https://doi.org/10.1142/s1664360720500058), *Diophantine problems in solvable groups*


### Shmel'kin's Theorem for Systems of Equations over Nilpotent Groups

`PaperLib.GroupTheory.Equations.Shmelkin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/Shmelkin.lean) · 52 public theorems · 2 definitions · 1,383 lines

Develops prime-to-`p` divisibility (`Group.IsPrimeToPDivisible` / `AddGroup.IsPrimeToPDivisible`), normalizer-condition center and quotient permanence for nilpotent groups, finite integer matrix inversion via the cokernel `Q := (J → ℤ) ⧸ LinearMap.range M.mulVecLin`, the central perturbation formula on `GX G I`, and all three cases of Shmel'kin's theorem (`[Sh67]`):

1. Every finite non-singular system over a divisible torsion-free nilpotent group is solvable in `G`, and square non-singular systems over a torsion-free nilpotent group have at most one solution (hence a unique solution when `G` is divisible).
2. Every finite unimodular system over a nilpotent group is solvable in `G`, and square unimodular systems have a unique solution in `G`.
3. For a prime `p`, every finite `p`-nonsingular system over a `p'`-torsion-free, `p'`-divisible nilpotent group is solvable in `G`, and square `p`-nonsingular systems over a `p'`-torsion-free nilpotent group have at most one solution (hence a unique solution under `p'`-divisibility).

**Main declarations**

- `Group.IsPrimeToPDivisible`, `AddGroup.IsPrimeToPDivisible`, `IsPGroup.isPrimeToPDivisible`, `Group.IsPrimeToPDivisible.exists_pow_eq_of_not_dvd`, `Group.IsPrimeToPTorsionFree.eq_one_of_pow_eq_one_of_not_dvd`.
- `Group.IsNilpotent.mem_center_of_pow_mem_center`, `Group.IsNilpotent.isMulTorsionFree_quotient_center`, `Group.IsNilpotent.isPrimeToPTorsionFree_quotient_center`, `CommGroup.IsDivisible.quotient`, `CommGroup.IsDivisible.center_of_isMulTorsionFree`, `Group.IsPrimeToPDivisible.quotient`, `Group.IsPrimeToPDivisible.center_of_isPrimeToPTorsionFree`.
- `Matrix.finite_quotient_range_mulVecLin`, `Matrix.exists_mul_eq_natCard_smul_one`, `Matrix.not_dvd_natCard_quotient_range_mulVecLin`, `Matrix.exists_mul_eq_smul_one_of_linearIndependent_rat`, `Matrix.exists_mul_eq_smul_one_of_linearIndependent_zmod`, `Matrix.exists_mul_eq_one_of_forall_linearIndependent_zmod`, `Matrix.mul_eq_smul_one_comm_of_card_eq`.
- `TauCeti.GroupAlgGeom.eval_mul_center`.
- `TauCeti.GroupAlgGeom.IsNonsingular` / `IsNonsingularSystem` (`.isSolvableIn_of_isNilpotent_isDivisible_isMulTorsionFree`, `.eq_of_mem_V_of_isNilpotent_isMulTorsionFree`, `.existsUnique_of_isNilpotent_isDivisible_isMulTorsionFree`), `TauCeti.GroupAlgGeom.IsUnimodular` / `IsUnimodularSystem` (`.isSolvableIn_of_isNilpotent`, `.eq_of_mem_V_of_isNilpotent`, `.existsUnique_of_isNilpotent`), `TauCeti.GroupAlgGeom.IsPNonsingular` / `IsPNonsingularSystem` (`.isSolvableIn_of_isNilpotent_isPrimeToP`, `.eq_of_mem_V_of_isNilpotent_isPrimeToP`, `.existsUnique_of_isNilpotent_isPrimeToP`).
- `TauCeti.GroupAlgGeom.shmelkin_heisenbergRat_mikheenkoWords`, `TauCeti.GroupAlgGeom.shmelkin_heisenbergInt_unimodular`, `TauCeti.GroupAlgGeom.shmelkin_heisenbergZModTwo_mikheenkoWords`, `TauCeti.GroupAlgGeom.not_unique_nonSquare_multiplicativeRat`.

**Literature-linked results**

- *theorem, exact match* — All three cases of Shmel'kin's theorem (1967): unique solvability in nilpotent groups of (1) nonsingular systems over divisible torsion-free nilpotent groups, (2) unimodular systems over arbitrary nilpotent groups, and (3) p-nonsingular systems over p'-divisible p'-torsion-free nilpotent groups. (8 declarations; Šmel'kin 1967; Duchin, Liang & Shapiro 2015)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Šmel'kin 1967](https://doi.org/10.1070/im1967v001n02abeh000566), *A Note to My Paper "Wreath Products and Varieties of Groups"*; [Duchin, Liang & Shapiro 2015](https://doi.org/10.1090/proc/12630), *Equations in nilpotent groups*


### Unimodular Equations over Groups and the Kervaire--Laudenbach Conjecture

`PaperLib.GroupTheory.Equations.Unimodular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/Unimodular.lean) · 60 public theorems · 6 definitions · 800 lines

Flags: states conjecture(s)

A single-variable equation word `w ∈ G[x] = G ∗ F(Unit)` over a group `G` has an integer variable exponent sum `TauCeti.GroupAlgGeom.varExponentSum w : ℤ` (agreeing with `exponentSum w ()`) obtained by killing the coefficient group `G` and summing the signed exponents of the variable `x`. When `varExponentSum w = ±1`, the singleton system `fun _ : Unit ↦ w` is unimodular in the sense of `TauCeti.GroupAlgGeom.IsUnimodular` (`PaperLib.GroupTheory.Equations.Nonsingular`).

**Main declarations**

- `TauCeti.GroupAlgGeom.varExponentSumHom`, `TauCeti.GroupAlgGeom.varExponentSumAddHom`, `TauCeti.GroupAlgGeom.varExponentSum`, `TauCeti.GroupAlgGeom.varExponentSum_def`, `TauCeti.GroupAlgGeom.varExponentSum_eq_exponentSum`, `TauCeti.GroupAlgGeom.varExponentSum_inl`, `TauCeti.GroupAlgGeom.varExponentSum_inr`, `TauCeti.GroupAlgGeom.varExponentSum_inr_eq_freeGroupUnitEquivInt`, `TauCeti.GroupAlgGeom.varExponentSum_inr_of`, `TauCeti.GroupAlgGeom.varExponentSum_one`, `TauCeti.GroupAlgGeom.varExponentSum_mul`, `TauCeti.GroupAlgGeom.varExponentSum_inv`, `TauCeti.GroupAlgGeom.varExponentSum_div`, `TauCeti.GroupAlgGeom.varExponentSum_pow`, `TauCeti.GroupAlgGeom.varExponentSum_zpow`, `TauCeti.GroupAlgGeom.varExponentSum_map`
- `TauCeti.GroupAlgGeom.isUnimodular_unit_iff_varExponentSum`, `TauCeti.GroupAlgGeom.isUnimodular_unit_iff_natAbs`, `TauCeti.GroupAlgGeom.IsUnimodular.unit_inv`, `TauCeti.GroupAlgGeom.IsUnimodular.unit_map`, `TauCeti.GroupAlgGeom.IsUnimodular.unit_conj`, `TauCeti.GroupAlgGeom.IsUnimodular.unit_inl_mul`, `TauCeti.GroupAlgGeom.IsUnimodular.unit_mul_inl`, `TauCeti.GroupAlgGeom.isUnimodular_unit_inr_of`, `TauCeti.GroupAlgGeom.isUnimodular_unit_inr_of_inv`
- `TauCeti.GroupAlgGeom.IsSolvableInOvergroupOfDerivedLength`, `TauCeti.GroupAlgGeom.isSolvableInOvergroupOfDerivedLength_def`, `TauCeti.GroupAlgGeom.isSolvableInOvergroupOfDerivedLength_iff`, `TauCeti.GroupAlgGeom.IsSolvableInOvergroupOfDerivedLengthLe`, `TauCeti.GroupAlgGeom.isSolvableInOvergroupOfDerivedLengthLe_def`, `TauCeti.GroupAlgGeom.isSolvableInOvergroupOfDerivedLengthLe_iff`, `TauCeti.GroupAlgGeom.IsSolvableInOvergroupOfDerivedLength.isSolvableInOvergroup`, `TauCeti.GroupAlgGeom.IsSolvableInOvergroupOfDerivedLengthLe.isSolvableInOvergroup`, `IsSolvableInOvergroupOfDerivedLength.isSolvableInOvergroupOfDerivedLengthLe`, `TauCeti.GroupAlgGeom.IsSolvableInOvergroupOfDerivedLength.mono`, `TauCeti.GroupAlgGeom.IsSolvableInOvergroupOfDerivedLengthLe.mono`, `TauCeti.GroupAlgGeom.IsSolvableInOvergroupOfDerivedLengthLe.mono_derivedLength`, `TauCeti.GroupAlgGeom.isSolvableInOvergroupOfDerivedLengthLe_iff_exists_le`, `TauCeti.GroupAlgGeom.isSolvableInOvergroupOfDerivedLengthLe_empty`, `TauCeti.GroupAlgGeom.subsingleton_of_isSolvableInOvergroupOfDerivedLength_zero`, `TauCeti.GroupAlgGeom.not_isSolvableInOvergroupOfDerivedLength_of_forall_not`, `TauCeti.GroupAlgGeom.not_isSolvableInOvergroupOfDerivedLengthLe_of_forall_not`, `TauCeti.GroupAlgGeom.exists_same_universe_overgroup`, `TauCeti.GroupAlgGeom.exists_same_universe_overgroup_of_derivedLengthLe`, `TauCeti.GroupAlgGeom.forall_not_mem_V_of_not_isSolvableInOvergroup`, `TauCeti.GroupAlgGeom.forall_not_mem_V_of_not_isSolvableInOvergroupOfDerivedLengthLe`, `TauCeti.GroupAlgGeom.not_isSolvableInOvergroupOfDerivedLength_of_forall_ulift`, `TauCeti.GroupAlgGeom.not_isSolvableInOvergroupOfDerivedLengthLe_of_forall_ulift`
- `TauCeti.GroupAlgGeom.eval_inr_eq_zpow_varExponentSum`, `TauCeti.GroupAlgGeom.eval_eq_zpow_mul_eval_one_of_isMulCommutative_hom`, `TauCeti.GroupAlgGeom.eval_eq_zpow_mul_eval_one_of_isMulCommutative`, `TauCeti.GroupAlgGeom.exists_sol_of_isUnimodular_of_isMulCommutative`, `isSolvableInOvergroupOfDerivedLengthLe_one_of_isUnimodular_of_isMulCommutative`
- `TauCeti.GroupAlgGeom.KervaireLaudenbachConjecture`, `TauCeti.GroupAlgGeom.kervaireLaudenbachConjecture_def`, `TauCeti.GroupAlgGeom.kervaireLaudenbachConjecture_iff`, `TauCeti.GroupAlgGeom.kervaireLaudenbachConjecture_iff_exists_overgroup`, `TauCeti.GroupAlgGeom.kervaireLaudenbachConjecture_of_forall_exists_overgroup`
- `TauCeti.GroupAlgGeom.isUnimodular_witness_example`, `TauCeti.GroupAlgGeom.isUnimodular_witness_freeGroup_fin_two`, `TauCeti.GroupAlgGeom.exists_sol_witness_multiplicative_int`, `TauCeti.GroupAlgGeom.not_isUnimodular_sq_mul_inv_four`, `TauCeti.GroupAlgGeom.not_isUnimodular_sq_mul_inv_zmod_four`, `TauCeti.GroupAlgGeom.not_isUnimodular_sq_mul_inv`, `TauCeti.GroupAlgGeom.not_isUnimodular_conj_mul`, `TauCeti.GroupAlgGeom.not_isSolvableInOvergroupOfDerivedLengthLe_conj_zmod_four`

**Literature-linked results**

- *conjecture, exact match* — The Kervaire–Laudenbach conjecture (Kervaire 1965): every single-variable unimodular equation w = 1 (exponent sum ±1) over an arbitrary group G is solvable in some overgroup of G. (1 declaration; Kervaire 1965; Klyachko 1993; Howie 1981)
- *theorem, exact match* — Exponent-sum ±1 characterization of unimodularity, universe-lowering for overgroups, unconditional solvability over commutative groups, and equivalent formulations of the conjecture. (6 declarations; Kervaire 1965; Klyachko 1993; Howie 1981; Gerstenhaber & Rothaus 1962)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Kervaire 1965](https://doi.org/10.1515/9781400874842-008), *On Higher Dimensional Knots*; [Klyachko 1993](https://doi.org/10.1080/00927879308824692), *A funny property of sphere and equations over groups*; [Howie 1981](https://doi.org/10.1515/crll.1981.324.165), *On pairs of 2-complexes and systems of equations over groups.*; [Gerstenhaber & Rothaus 1962](https://doi.org/10.1073/pnas.48.9.1531), *The Solution of Sets of Equations in Groups*


### Verbally Closed Subgroups of Abelian Groups and Mazhuga's Theorem

`PaperLib.GroupTheory.Equations.VerballyClosed.Abelian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/VerballyClosed/Abelian.lean) · 18 public theorems · 3 definitions · 624 lines

This module develops the abelian theory of verbally closed subgroups:

1. **Word exponent sums and purity**:
- `FreeGroup.evalWord_eq_prod_zpow_exponentSum`: every free-group word evaluated in a commutative group reduces to a product of integer powers `f r ^ (exponentSum w) r`.
- `Subgroup.IsPure` (with `@[to_additive]` `AddSubgroup.IsPure`): a subgroup `H ≤ G` is pure if `g ^ m ∈ H` implies `∃ h ∈ H, h ^ m = g ^ m` (`m : ℕ`).
- `Subgroup.isVerballyClosed_iff_isPure` and `AddSubgroup.isVerballyClosed_iff_isPure`: in any abelian group, verbal closedness coincides with purity.
2. **Splitting in finitely generated abelian groups and finite-quotient extensions**:
- `AddSubgroup.IsPure.isRetract_of_fg_quotient`, `AddSubgroup.IsPure.isRetract_of_fg`, `AddSubgroup.IsVerballyClosed.isRetract_of_fg`: every pure (equivalently verbally closed) subgroup of an additive abelian group with finitely generated quotient (in particular, any finitely generated additive abelian group) is a retract.
- `Subgroup.IsPure.isRetract_of_fg_quotient`, `Subgroup.IsVerballyClosed.isRetract_of_fg_quotient_abelian`, `Subgroup.IsVerballyClosed.isRetract_of_fg_abelian`, `Subgroup.isVerballyClosed_tfae_of_fg_abelian`: multiplicative counterparts and the full five-way `TFAE` equivalence.
3. **Mazhuga's theorem and KMM combination**:
- `CommGroup.isStronglyVerballyClosed`: every commutative group `H : Type u` is strongly verbally closed (`Group.IsStronglyVerballyClosed H`).
- `MonoidHom.IsVerballyClosed.isRetract_of_fg_comm`: combining Mazhuga's theorem, downward Löwenheim–Skolem, and KMM's criterion, every injective verbally closed homomorphism from an abelian group into any finitely generated (possibly nonabelian) group `G` is a retract.

**Main declarations**

- `FreeGroup.evalWord_eq_prod_zpow_exponentSum`
- `Subgroup.IsPure`, `AddSubgroup.IsPure`, `Subgroup.isVerballyClosed_iff_isPure`, `AddSubgroup.IsVerballyClosed`, `AddSubgroup.isVerballyClosed_iff_isPure`
- `AddSubgroup.IsPure.isRetract_of_fg_quotient`, `AddSubgroup.IsVerballyClosed.isRetract_of_fg`, `Subgroup.IsPure.isRetract_of_fg_quotient`, `Subgroup.IsVerballyClosed.isRetract_of_fg_abelian`, `Subgroup.isVerballyClosed_tfae_of_fg_abelian`
- `CommGroup.isStronglyVerballyClosed`, `MonoidHom.IsVerballyClosed.isRetract_of_fg_comm`

**Literature-linked results**

- *theorem, exact match* — Equivalence of verbal closedness and purity in abelian groups, splitting of pure subgroups with finitely generated quotient (Fuchs), and Mazhuga's theorem that every abelian group is strongly verbally closed. (7 declarations; Fuchs 2015; Mazhuga 2018; Myasnikov & Roman'kov 2014; Klyachko, Miroshnichenko & Olshanskii 2022)

**Sources**: [Fuchs 2015](https://doi.org/10.1007/978-3-319-19422-6), *Abelian Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Myasnikov & Roman'kov 2014](https://doi.org/10.1515/jgt-2013-0034), *Verbally closed subgroups of free groups*; [Mazhuga 2018](https://doi.org/10.1016/j.jalgebra.2017.09.021), *Strongly verbally closed groups*; [Klyachko, Miroshnichenko & Olshanskii 2022](https://doi.org/10.1142/s0219498823501888), *Finite and nilpotent strongly verbally closed groups*


### Verbally Closed Subgroups, Relatively Algebraically Closed Subgroups, and Retracts

`PaperLib.GroupTheory.Equations.VerballyClosed.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/VerballyClosed/Basic.lean) · 81 public theorems · 10 definitions · 1,456 lines

This module develops the core theory of equation-theoretic closedness for subgroups and group homomorphisms, strongly verbally closed groups in the sense of Myasnikov–Roman'kov and Mazhuga, Klyachko–Miroshnichenko–Myasnikov's (KMM) retract criterion, abelianization injectivity, and normal-complement / semidirect-product characterizations of retracts:

1. **Subgroup closedness predicates and implication chain**:
- `Subgroup.IsVerballyClosed`: every word equation `w(x₁, …, xₙ) = h` (`w : FreeGroup (Fin n)`, `h : H`) solvable in `G` is already solvable in `H` (equivalently `w(G) ∩ H = w(H)`).
- `Subgroup.IsRelAlgebraicallyClosed`: every finite system `S ⊆ H[Fin n]` solvable in `G` is solvable in `H`.
- `Subgroup.IsInfAlgebraicallyClosed`: every (possibly infinite) system `S ⊆ H[Fin n]` solvable in `G` is solvable in `H`.
- `Subgroup.IsRetract` (with `@[to_additive]` `AddSubgroup.IsRetract`): `H` admits a retract homomorphism `r : G →* H` with `r.comp H.subtype = MonoidHom.id H`. Together with `IsRetract → IsInfAlgebraicallyClosed → IsRelAlgebraicallyClosed → IsVerballyClosed`, the equational Noetherian converse (`IsRelAlgebraicallyClosed ↔ IsInfAlgebraicallyClosed`), and `IsRelAlgebraicallyClosed ↔ IsRetract` for finite groups.
2. **Homomorphism predicates and `Group.IsStronglyVerballyClosed`**:
- `MonoidHom.IsVerballyClosed`, `MonoidHom.IsRelAlgebraicallyClosed`, `MonoidHom.IsInfAlgebraicallyClosed`, `MonoidHom.IsRetract`, bridging cleanly to `ι.range`.
- `Group.IsStronglyVerballyClosed`: every injective verbally closed embedding `ι : H →* G` into an overgroup `G : Type u` is relatively algebraically closed.
- `Group.IsStronglyVerballyClosed.isRelAlgebraicallyClosed_of_inj`: downward Löwenheim–Skolem transfer to overgroups `G : Type v` in arbitrary universes via `GX H (Fin n) ⧸ (eval ι v).ker`.
3. **KMM's criterion, abelianization injectivity, and retract characterizations**:
- `Subgroup.IsRelAlgebraicallyClosed.isRetract_of_isEquationallyNoetherian`: KMM's criterion for `K = H ⊔ Subgroup.closure (Set.range a)` when `H` is equationally Noetherian.
- `Subgroup.IsVerballyClosed.comap_commutator_eq` and `Subgroup.IsVerballyClosed.abelianization_map_injective`: verbal closedness preserves the derived subgroup intersection and induces an injective map `Hᵃᵇ →* Gᵃᵇ`.
- `Subgroup.isRetract_iff_exists_isCompl_normal`, `Subgroup.IsRetract.mulEquivSemidirectProduct`, `Subgroup.isRetract_iff_exists_mulEquiv_semidirectProduct`, and `AddSubgroup.isRetract_iff_exists_isCompl_normal`: normal-complement and semidirect-product characterizations of retracts.

**Main declarations**

- `Subgroup.IsVerballyClosed`, `Subgroup.IsRelAlgebraicallyClosed`, `Subgroup.IsInfAlgebraicallyClosed`, `Subgroup.IsRetract`, `AddSubgroup.IsRetract`
- `Subgroup.isRelAlgebraicallyClosed_iff_isInfAlgebraicallyClosed_of_isEquationallyNoetherian`, `Subgroup.isRelAlgebraicallyClosed_iff_isRetract_of_finite`
- `MonoidHom.IsVerballyClosed`, `MonoidHom.IsRelAlgebraicallyClosed`, `MonoidHom.IsInfAlgebraicallyClosed`, `MonoidHom.IsRetract`
- `Group.IsStronglyVerballyClosed`, `Group.IsStronglyVerballyClosed.isRelAlgebraicallyClosed_of_inj`, `Group.IsStronglyVerballyClosed.subgroup_isRelAlgebraicallyClosed`, `Group.IsStronglyVerballyClosed.of_mulEquiv`
- `Subgroup.IsRelAlgebraicallyClosed.isRetract_of_isEquationallyNoetherian`, `Subgroup.IsVerballyClosed.abelianization_map_injective`, `Subgroup.isRetract_iff_exists_isCompl_normal`, `Subgroup.IsRetract.mulEquivSemidirectProduct`, `Subgroup.isRetract_iff_exists_mulEquiv_semidirectProduct`

**Literature-linked results**

- *theorem, exact match* — Implication chain retract ⇒ inf. alg. closed ⇒ rel. alg. closed ⇒ verbally closed, equationally Noetherian collapse, Klyachko–Miroshnichenko–Myasnikov retract criterion for finitely generated groups, and abelianization injectivity. (9 declarations; Myasnikov & Roman'kov 2014; Mazhuga 2018; Klyachko, Mazhuga & Miroshnichenko 2018; Mazhuga 2019)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Myasnikov & Roman'kov 2014](https://doi.org/10.1515/jgt-2013-0034), *Verbally closed subgroups of free groups*; [Mazhuga 2018](https://doi.org/10.1016/j.jalgebra.2017.09.021), *Strongly verbally closed groups*; [Roman’kov, Khisamiev & Konyrkhanova 2017](https://doi.org/10.1134/s0037446617030168), *Algebraically and verbally closed subgroups and retracts of finitely generated nilpotent groups*; [Klyachko, Mazhuga & Miroshnichenko 2018](https://doi.org/10.1016/j.jalgebra.2018.05.028), *Virtually free finite-normal-subgroup-free groups are strongly verbally closed*; [Mazhuga 2019](https://doi.org/10.1070/sm9115), *Free products of groups are strongly verbally closed*; [Baumslag, Myasnikov & Remeslennikov 1999](https://doi.org/10.1006/jabr.1999.7881), *Algebraic Geometry over Groups I. Algebraic Sets and Ideal Theory*


### Separating Witnesses for Verbally Closed, Relatively Algebraically Closed, and Retract Subgroups

`PaperLib.GroupTheory.Equations.VerballyClosed.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Equations/VerballyClosed/Witnesses.lean) · 21 public theorems · 5 definitions · 965 lines

This module provides concrete, machine-checked separating counterexamples and positive witnesses for every level of the subgroup closedness hierarchy:

1. **Finite cyclic / infinite cyclic / nonabelian elementary witnesses**:
- `zpowersZModFour`: index-`2` subgroup of `Multiplicative (ZMod 4)` fails verbal closedness.
- `not_isVerballyClosed_zpowers_two_int` and `not_isVerballyClosed_zmultiples_two_addInt`: `2ℤ ≤ ℤ` fails verbal closedness; `eq_bot_or_eq_top_of_isVerballyClosed_addInt` and `eq_bot_or_eq_top_of_isVerballyClosed_int` show `ℤ` has no nontrivial proper verbally closed subgroups; `isStronglyVerballyClosed_int` records `Multiplicative ℤ` as strongly verbally closed via Mazhuga's theorem.
- `not_isVerballyClosed_alternatingGroup_finThree`: `A₃ ≤ S₃` fails verbal closedness.
- `isRetract_zpowers_swap_finThree`: a transposition subgroup of `S₃` is a retract.
2. **`IsVerballyClosed` does not imply `IsRelAlgebraicallyClosed`**:
- `quaternionCentralSubgroup`: `Q₈` inside the central product `(Q₈ × C₄) / ⟨(-1, 2)⟩` is verbally closed (`isVerballyClosed_quaternionCentralSubgroup`), yet neither relatively algebraically closed (`not_isRelAlgebraicallyClosed_quaternionCentralSubgroup`) nor a retract (`not_isRetract_quaternionCentralSubgroup`).
3. **`IsRelAlgebraicallyClosed` does not imply `IsInfAlgebraicallyClosed`**:
- `Subgroup.finitelySupportedPi`: finitely supported sequences in `ℕ → S₃` are relatively algebraically closed (`isRelAlgebraicallyClosed_finitelySupportedPi`), yet not infinitely algebraically closed (`not_isInfAlgebraicallyClosed_finitelySupportedPi_permFinThree`) and not a retract.
4. **`IsInfAlgebraicallyClosed` does not imply `IsRetract` (sharpness of `[Group.FG G]`)**:
- Finitely supported sequences in `∀ k : ℕ, Multiplicative (ZMod (2 ^ (k + 1)))` are infinitely algebraically closed (`isInfAlgebraicallyClosed_finitelySupportedPi_zmodPowTwo`), yet fail to be a retract (`not_isRetract_finitelySupportedPi_zmodPowTwo`).

**Main declarations**

- `Subgroup.zpowersZModFour`, `Subgroup.not_isVerballyClosed_zpowersZModFour`
- `Subgroup.not_isVerballyClosed_zpowers_two_int`, `AddSubgroup.not_isVerballyClosed_zmultiples_two_addInt`, `AddSubgroup.eq_bot_or_eq_top_of_isVerballyClosed_addInt`, `Subgroup.eq_bot_or_eq_top_of_isVerballyClosed_int`, `Group.isStronglyVerballyClosed_int`
- `Subgroup.not_isVerballyClosed_alternatingGroup_finThree`, `Subgroup.isRetract_zpowers_swap_finThree`
- `Subgroup.quaternionCentralKernel`, `Subgroup.quaternionCentralSubgroup`, `Subgroup.isVerballyClosed_quaternionCentralSubgroup`, `Subgroup.not_isRelAlgebraicallyClosed_quaternionCentralSubgroup`
- `Subgroup.isRelAlgebraicallyClosed_finitelySupportedPi`, `Subgroup.not_isInfAlgebraicallyClosed_finitelySupportedPi_permFinThree`, `Subgroup.not_isRetract_finitelySupportedPi_permFinThree`, `Subgroup.isInfAlgebraicallyClosed_finitelySupportedPi_zmodPowTwo`, `Subgroup.not_isRetract_finitelySupportedPi_zmodPowTwo`

**Literature-linked results**

- *theorem, close match* — Strict separation witnesses at every step of retract ⊊ inf. alg. closed ⊊ rel. alg. closed ⊊ verbally closed ⊊ subgroup. (9 declarations; Myasnikov & Roman'kov 2014; Mazhuga 2018; Roman’kov, Khisamiev & Konyrkhanova 2017; Klyachko, Miroshnichenko & Olshanskii 2022)

**Sources**: [Fuchs 2015](https://doi.org/10.1007/978-3-319-19422-6), *Abelian Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Myasnikov & Roman'kov 2014](https://doi.org/10.1515/jgt-2013-0034), *Verbally closed subgroups of free groups*; [Mazhuga 2018](https://doi.org/10.1016/j.jalgebra.2017.09.021), *Strongly verbally closed groups*; [Roman’kov, Khisamiev & Konyrkhanova 2017](https://doi.org/10.1134/s0037446617030168), *Algebraically and verbally closed subgroups and retracts of finitely generated nilpotent groups*; [Klyachko, Miroshnichenko & Olshanskii 2022](https://doi.org/10.1142/s0219498823501888), *Finite and nilpotent strongly verbally closed groups*


