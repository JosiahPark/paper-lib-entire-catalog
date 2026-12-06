# Fraisse

Area `PaperLib.ModelTheory.Fraisse` of DeepMind's PaperLib: 9 modules, 503 public theorems, 138 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AmalgamationLimit/FraisseAgeUltrahomogeneous` | 99 | Fraïssé Classes, Amalgamation Limits, and Ultrahomogeneous Structures |
| `GenericCombination` | 16 | Generic Combinations of Countable $\omega$-Categorical Structures |
| `GenericCombinationExistence` | 4 | Existence Characterization for Generic Combinations of $\omega$-Categorical Structures |
| `KPT` | 37 | The Kechris–Pestov–Todorčević (KPT) Correspondence |
| `KPTRamseyExtremeAmenable/FraisseExtremeAmenability` | 58 | Fraïssé–Ramsey Classes and the Kechris–Pestov–Todorčević Correspondence |
| `KechrisPestovTodorcevic/RamseyExtremeAmenability` | 60 | Kechris–Pestov–Todorčević Correspondence, Nonarchimedean `Aut(M)`, and `Aut(ℚ, <)` |
| `NesetrilRodl` | 26 | The Unrestricted Relational Nešetřil–Rödl Theorem |
| `RamseyTransfer` | 72 | Ramsey Transfer, Set-Valued Amalgamation, and Locally Finite Subclasses |
| `SetValued` | 131 | Set-Valued Structures, Substructures, Free Amalgams, and Completions |

### Fraïssé Classes, Amalgamation Limits, and Ultrahomogeneous Structures

`PaperLib.ModelTheory.Fraisse.AmalgamationLimit.FraisseAgeUltrahomogeneous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Fraisse/AmalgamationLimit/FraisseAgeUltrahomogeneous.lean) · 99 public theorems · 23 definitions · 1,474 lines

Unified API under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Predicates & Age Theory**: `HasHereditaryProperty`, `HasJointEmbedding`, `HasAmalgamationProperty`, `IsFraisseClass`, `IsIsoClosed`, `IsUltrahomogeneous`, monotonicity, cofinality, isomorphism invariance, AP ⇒ JEP without constants, and extension-pair / atomic-type orbit characterizations.
2. **Fraïssé's Theorem**: `fraisse_existsUnique_limit`, uniqueness, countable universality, back-and-forth equivalence, potential isomorphism, and internal Scott rank `1`.
3. **Cantor's DLO & Rado's Random Graph**: direct HP/JEP/AP proofs for finite linear orders and finite simple graphs, Fraïssé limits `(ℚ, ≤)`, `(ℚ, <)`, `TauCeti.radoGraph`, and `SimpleGraph.radoPrimesGraph`.
4. **Witnesses & Separations**: positive limits (`ℕ`, `ℚ`, `TauCeti.radoGraph`) and separations (`PathThreeVertex`, `(ℕ, ≤)`, and `constBoolUniformClass`).

**Public declarations** (extracted from source; the module docstring lists none)

`HasHereditaryProperty`, `hasHereditaryProperty_def`, `hasHereditaryProperty_iff_hereditary`, `hasHereditaryProperty_iff`, `HasJointEmbedding`, `hasJointEmbedding_def`, `hasJointEmbedding_iff_jointEmbedding`, `hasJointEmbedding_iff`, `HasAmalgamationProperty`, `hasAmalgamationProperty_def`, `hasAmalgamationProperty_iff_amalgamation`, `hasAmalgamationProperty_iff`, `IsFraisseClass`, `isFraisseClass_def`, `isFraisseClass_iff`, `isFraisseClass_iff_isFraisse`, `IsUltrahomogeneous`, `isUltrahomogeneous_def`, `isUltrahomogeneous_iff_lang`, `isUltrahomogeneous_iff`, `IsIsoClosed`, `isIsoClosed_def`, `isIsoClosed_iff`, `HasHereditaryProperty.isIsoClosed_of_fg`, `HasHereditaryProperty.inter`, `HasHereditaryProperty.iInter`, `HasHereditaryProperty.union`, `HasJointEmbedding.of_cofinal`, `HasAmalgamationProperty.jointEmbedding_of_hasInitial`, `HasAmalgamationProperty.jointEmbedding_of_isEmpty_constants`, `age_basic_properties`, `age_mono_of_embedding`, `age_eq_of_equiv`, `HasJointEmbedding.congr_equiv`, `HasAmalgamationProperty.congr_equiv`, `HasHereditaryProperty.congr_equiv`, `IsFraisseClass.nonempty`, `IsFraisseClass.fg`, `IsFraisseClass.essentiallyCountable`, `IsFraisseClass.hereditary` …

**Literature-linked results**

- *theorem, exact match* — Proves Fraïssé's theorem: existence and uniqueness up to isomorphism of a countable ultrahomogeneous Fraïssé limit for every Fraïssé class, together with age characterization and countable universality. (4 declarations; Fraïssé 1954)
- *theorem, close match* — Proves the back-and-forth, extension-pair, and atomic-type orbit characterizations of ultrahomogeneity, AP-implies-JEP without constants, and counterexample separations for HP, JEP, and AP. (7 declarations; Hodges 1993)
- *theorem, close match* — Proves that finite linear orders form a Fraïssé class whose unique countable Fraïssé limit is (ℚ, ≤) / (ℚ, &lt;), establishing countable universality and ℵ₀-categoricity of DLO. (6 declarations; Cantor 1895)
- *theorem, close match* — Proves that finite simple graphs form a Fraïssé class whose unique Fraïssé limit is the Rado random graph, characterizes it by the extension property, proves countable universality, and constructs the isomorphism with Rado's prime-divisor graph. (5 declarations; Rado 1964)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Fraïssé 1954](https://doi.org/10.24033/asens.1027), *Sur l'extension aux relations de quelques propriétés des ordres*; [Cantor 1895](https://doi.org/10.1007/bf02124929), *Beiträge zur Begründung der transfiniten Mengenlehre*; [Rado 1964](https://doi.org/10.4064/aa-9-4-331-340), *Universal graphs and universal functions*


### Generic Combinations of Countable $\omega$-Categorical Structures

`PaperLib.ModelTheory.Fraisse.GenericCombination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Fraisse/GenericCombination.lean) · 16 public theorems · 7 definitions · 901 lines

This module defines generic combinations of countably infinite $\omega$-categorical structures over disjoint relational signatures `L₁` and `L₂`, and proves their oligomorphicity, $\omega$-categoricity, parameter-orbit intersection lemma, and uniqueness up to isomorphism:

1. **Generic combinations (`IsGenericCombination`)**: a countable nonempty `(L₁.sum L₂)`-structure modelling `L₁.completeTheory M₁` and `L₂.completeTheory M₂` on its reducts whose reduct orbits meet on all pairs of injective $k$-tuples and whose joint automorphism orbits on injective $k$-tuples coincide with the intersection of its reduct orbits.
2. **Oligomorphicity, $\omega$-categoricity, parameter-orbit intersection, and uniqueness**: `IsGenericCombination.hasFinitelyManyOrbits`, `IsGenericCombination.isOmegaCategorical`, orbit intersection over finite parameter tuples (`IsGenericCombination.exists_orbit_inter_over_params`), and uniqueness up to `(L₁.sum L₂)`-isomorphism (`IsGenericCombination.nonempty_equiv`).

**Main definitions**

- `PaperLib.ModelTheory.sumStructure`: builds an `(L₁.sum L₂)`-structure on a common carrier from `L₁.Structure M` and `L₂.Structure M`.
- `PaperLib.ModelTheory.leftReduct`, `PaperLib.ModelTheory.rightReduct`: the `L₁`- and `L₂`-reducts of an `(L₁.sum L₂)`-structure.
- `PaperLib.ModelTheory.IsGenericCombination`: predicate that an `(L₁.sum L₂)`-structure `M` is a generic combination of `M₁` and `M₂`.

**Main results**

- `PaperLib.ModelTheory.IsGenericCombination.isOmegaCategorical`: every generic combination of $\omega$-categorical structures over countable relational signatures is $\omega$-categorical.
- `PaperLib.ModelTheory.IsGenericCombination.exists_orbit_inter_over_params`: tuples outside a finite parameter set with identical equality kernels share a common realization in their respective parameter-stabilizer orbits.
- `PaperLib.ModelTheory.IsGenericCombination.nonempty_equiv`: any two generic combinations of `M₁` and `M₂` are `(L₁.sum L₂)`-isomorphic.

**Sources**: [Bodirsky & Greiner 2020](https://doi.org/10.23638/lmcs-16(1:21)2020), *The Complexity of Combinations of Qualitative Constraint Satisfaction Problems*


### Existence Characterization for Generic Combinations of $\omega$-Categorical Structures

`PaperLib.ModelTheory.Fraisse.GenericCombinationExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Fraisse/GenericCombinationExistence.lean) · 4 public theorems · 7 definitions · 1,475 lines

This module proves the Bodirsky–Greiner existence characterization ([BG20], Proposition 1.1) for generic combinations of countably infinite $\omega$-categorical structures over disjoint countable relational signatures `L₁` and `L₂`:

1. **Permutation-invariant sufficient condition**: `exists_isGenericCombination_of_isPreservedByAllPermutations_left` and `exists_isGenericCombination_of_isPreservedByAllPermutations_right`.
2. **No-algebraicity back-and-forth construction**: `exists_isGenericCombination_of_hasNoAlgebraicity`, constructing a bijection `π : M₁ ≃ M₂` via a countable step-by-step finite-bijection chain meeting every parameter-stabilizer orbit pair.
3. **Full equivalence (`exists_isGenericCombination_iff`)**: two countably infinite $\omega$-categorical structures with disjoint countable relational signatures admit a generic combination if and only if either both have no algebraicity or one has algebraicity and the other is preserved by all permutations.

**Main results**

- `PaperLib.ModelTheory.exists_isGenericCombination_of_isPreservedByAllPermutations_left`, `PaperLib.ModelTheory.exists_isGenericCombination_of_isPreservedByAllPermutations_right`: existence of generic combinations when one factor is preserved by all permutations.
- `PaperLib.ModelTheory.exists_isGenericCombination_of_hasNoAlgebraicity`: existence of generic combinations when both factors have no algebraicity.
- `PaperLib.ModelTheory.exists_isGenericCombination_iff`: necessary and sufficient condition for the existence of a generic combination.

**Sources**: [Bodirsky & Greiner 2020](https://doi.org/10.23638/lmcs-16(1:21)2020), *The Complexity of Combinations of Qualitative Constraint Satisfaction Problems*


### The Kechris–Pestov–Todorčević (KPT) Correspondence

`PaperLib.ModelTheory.Fraisse.KPT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Fraisse/KPT.lean) · 37 public theorems · 9 definitions · 1,009 lines

This module formalizes the Kechris–Pestov–Todorčević correspondence under standard Lean axioms for locally finite ultrahomogeneous first-order structures over arbitrary languages and universes.

**Main declarations**

- `PaperLib.FirstOrder.Language.Equiv.instTopologicalSpace`, `PaperLib.FirstOrder.Language.Equiv.isEmbedding_toEquiv`, `PaperLib.FirstOrder.Language.Equiv.isClosedEmbedding_toEquiv`, `PaperLib.FirstOrder.Language.Equiv.continuous_apply`, `PaperLib.FirstOrder.Language.Equiv.continuous_inv_apply`, `PaperLib.FirstOrder.Language.Equiv.continuous_iff_apply`, `PaperLib.FirstOrder.Language.Equiv.instT2Space`, `PaperLib.FirstOrder.Language.Equiv.instIsTopologicalGroup`, `PaperLib.FirstOrder.Language.Equiv.instPolishSpace`, `PaperLib.FirstOrder.Language.Equiv.fixingSubgroup`, `PaperLib.FirstOrder.Language.Equiv.isClosed_fixingSubgroup`, `PaperLib.FirstOrder.Language.Equiv.isOpen_fixingSubgroup`, `PaperLib.FirstOrder.Language.Equiv.hasBasis_nhds_one_fixingSubgroup`, `PaperLib.FirstOrder.Language.Equiv.hasBasis_nhds_one_fixingSubgroup_finset`, `PaperLib.FirstOrder.Language.Equiv.continuousMulEquivCongr`, `PaperLib.FirstOrder.Language.autContinuousMulEquivOfDefinable`: pointwise-convergence topology on `M ≃[L] M`, stabilizer basis, and topological group isomorphism transfer.
- `PaperLib.FirstOrder.Language.IsLocallyFiniteStructure.isExtremelyAmenable_aut_of_isRamseyClass`, `PaperLib.FirstOrder.Language.IsUltrahomogeneous.isRamseyClass_age_of_isExtremelyAmenable`, `PaperLib.FirstOrder.Language.isExtremelyAmenable_aut_iff_isRamseyClass`, `PaperLib.FirstOrder.Language.IsFraisseLimit.isExtremelyAmenable_aut_iff_isRamseyClass`: bidirectional KPT correspondence.
- `PaperLib.FirstOrder.Language.SubstructureCopy`, `PaperLib.FirstOrder.Language.SubstructureCopy.ofEmbedding`, `PaperLib.FirstOrder.Language.SubstructureCopy.map`, `PaperLib.FirstOrder.Language.SubstructurePartitionArrow`, `PaperLib.FirstOrder.Language.IsSubstructureRamseyClass`, `PaperLib.FirstOrder.Language.partitionArrow_implies_substructurePartitionArrow`, `PaperLib.FirstOrder.Language.substructurePartitionArrow_iff_partitionArrow`, `PaperLib.FirstOrder.Language.isSubstructureRamseyClass_iff_isRamseyClass_of_rigid`, `PaperLib.FirstOrder.Language.subsingleton_equiv_of_isLinearlyOrderedRel`, and (in `PaperLib.FirstOrder.Language`) `IsFraisseLimit.isExtremelyAmenable_aut_iff_isSubstructureRamseyClass_of_rigid`, `IsFraisseLimit.isExtremelyAmenable_aut_iff_isSubstructureRamseyClass_of_isLinearlyOrderedRel`: substructure-copy Ramsey property, rigidity equivalence, and Fraïssé specialization.
- `PaperLib.FirstOrder.Language.isExtremelyAmenable_aut_rat_order`, `PaperLib.FirstOrder.Language.not_isExtremelyAmenable_aut_nat_empty`: concrete positive and negative dynamical witnesses.

**Literature-linked results**

- *theorem, exact match* — Pointwise-convergence topology and pointwise-stabilizer neighborhood basis on Aut(M), topological group invariance under definable expansions, and substructure-copy Ramsey partition arrows and classes. (7 declarations; Kechris, Pestov & Todorčević 2005; Pestov 2006; Kechris 1995)
- *theorem, exact match* — Polish topological group structure on Aut(M), the Kechris-Pestov-Todorcevic theorem equating extreme amenability of Aut(F) for a Fraisse limit F with the Ramsey property of Age(F), equivalence with unlabelled substructure Ramsey classes in rigid/ordered signatures, and extreme amenability of Aut(Q, &lt;). (11 declarations; Kechris, Pestov & Todorčević 2005; Pestov 1998; Pestov 2006; Kechris 1995)

**Sources**: [Pestov 2006](https://doi.org/10.1090/ulect/040), *Dynamics of Infinite-dimensional Groups*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Nguyen Van Thé 2010](https://doi.org/10.1090/s0065-9266-10-00586-7), *Structural Ramsey theory of metric spaces and topological dynamics of isometry groups*; [Kechris, Pestov & Todorčević 2005](https://doi.org/10.1007/s00039-005-0503-1), *Fraïssé Limits, Ramsey Theory, and topological dynamics of automorphism groups*; [Pestov 1998](https://doi.org/10.1090/s0002-9947-98-02329-0), *On free actions, minimal flows, and a problem by Ellis*


### Fraïssé–Ramsey Classes and the Kechris–Pestov–Todorčević Correspondence

`PaperLib.ModelTheory.Fraisse.KPTRamseyExtremeAmenable.FraisseExtremeAmenability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Fraisse/KPTRamseyExtremeAmenable/FraisseExtremeAmenability.lean) · 58 public theorems · 19 definitions · 1,265 lines

This module develops the Kechris–Pestov–Todorčević (KPT) correspondence linking extreme amenability of automorphism groups of locally finite ultrahomogeneous structures to rigidity and the structural Ramsey property of their ages, together with Pestov's theorem for `Aut(ℚ, <)`, the Fraïssé–Ramsey theory of the linearly ordered random graph, and positive and negative sharpness witnesses, all under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main contents**

- **Pointwise-convergence topology and compact flows**: Hausdorff topological group and Polish space properties of `M ≃[L] M`, clopen finite-stabilizer neighborhood basis of `1`, conjugation isomorphism transfer, and the compact-flow fixed-point characterization.
- **Rigidity and the structural Ramsey property**: `IsRigidStructure`, `IsRigidClass`, `HasStructuralRamseyProperty`, amalgamation from joint embedding, the KPT rigidity theorem, and equivalence with substructure-copy Ramsey classes.
- **Kechris–Pestov–Todorčević correspondence**: equivalence between extreme amenability, compact-flow fixed points, rigid structural Ramsey ages, and rigid substructure-copy Ramsey ages for locally finite ultrahomogeneous structures and Fraïssé limits.
- **Pestov's theorem**: extreme amenability and compact-flow fixed-point property of `Aut(ℚ, <)` and `Aut(ℚ, ≤)`.
- **Linearly ordered random graph**: Fraïssé class `finiteOrderedGraphClass`, its structural Ramsey property via Nešetřil–Rödl, its Fraïssé limit `orderedRandomGraph`, and extreme amenability of `Aut(orderedRandomGraph)`.
- **Non-vacuity and sharpness witnesses**: non-rigidity and failure of extreme amenability for `(ℕ, =)` and unordered $K_2$, contrasting with `(ℚ, <)` and `orderedRandomGraph`.

**Literature-linked results**

- *theorem, exact match* — Proves the Kechris–Pestov–Todorčević correspondence: an automorphism group of a locally finite ultrahomogeneous structure / Fraïssé limit is extremely amenable (equivalently has the compact-flow fixed-point property) iff its age is rigid and has the structural Ramsey property. (7 declarations; Kechris, Pestov & Todorčević 2005)
- *theorem, exact match* — Proves Nešetřil's amalgamation theorem: any class satisfying the structural Ramsey property and the joint embedding property satisfies the amalgamation property. (1 declaration; Nešetřil 2005)
- *theorem, exact match* — Proves Pestov's theorem: Aut(ℚ, &lt;) and Aut(ℚ, ≤) are extremely amenable and satisfy the compact-flow fixed-point property. (3 declarations; Pestov 1998)
- *theorem, close match* — Proves that finite linearly ordered graphs form a rigid Fraïssé–Ramsey class via the Nešetřil–Rödl theorem, yielding extreme amenability of the automorphism group of the linearly ordered random graph. (5 declarations; Nešetřil & Rödl 1977)

**Sources**: [Pestov 2006](https://doi.org/10.1090/ulect/040), *Dynamics of Infinite-dimensional Groups*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Kechris, Pestov & Todorčević 2005](https://doi.org/10.1007/s00039-005-0503-1), *Fraïssé Limits, Ramsey Theory, and topological dynamics of automorphism groups*; [Nešetřil 2005](https://doi.org/10.1017/s0963548304006716), *Ramsey Classes and Homogeneous Structures*; [Pestov 1998](https://doi.org/10.1090/s0002-9947-98-02329-0), *On free actions, minimal flows, and a problem by Ellis*; [Nešetřil & Rödl 1977](https://doi.org/10.1016/0097-3165(77)90004-8), *Partitions of finite relational and set systems*


### Kechris–Pestov–Todorčević Correspondence, Nonarchimedean `Aut(M)`, and `Aut(ℚ, <)`

`PaperLib.ModelTheory.Fraisse.KechrisPestovTodorcevic.RamseyExtremeAmenability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Fraisse/KechrisPestovTodorcevic/RamseyExtremeAmenability.lean) · 60 public theorems · 10 definitions · 1,390 lines

This module develops the Kechris–Pestov–Todorčević (2005) correspondence under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Compact Fixed-Point Property and Nonarchimedean `Aut(M)`:** We bridge `HasCompactFixedPointProperty` to `TauCeti.IsExtremelyAmenable`, prove `NonarchimedeanGroup` for `M ≃[L] M`, establish `autFraisseLimit_polishNonarchimedean_closed` (Hausdorff topological group, nonarchimedean, Polish, closed subgroup of `_root_.Equiv.Perm M`, clopen `fixingSubgroup` basis at `1`, and transitivity on age copies), and show the closure of any `G ≤ Equiv.Perm V` equals the automorphism group of `subgroupOrbitStructure G`.
2. **Derived Rigidity and Full KPT Correspondence:** Acting continuously on the nonempty compact Hausdorff space `strictLinearOrderSet M`, extreme amenability yields an invariant linear order and rigidity of `L.age M`; we also derive rigidity from `IsRamseyClass`, prove `kptTheorem_extremelyAmenable_iff_rigidRamsey` and `kptTheorem_extremelyAmenable_tfae`, and give the non-rigidity separation on `ℕ ≃[Language.empty] ℕ`.
3. **`FinLinOrd` and Pestov's Theorem for `Aut(ℚ, <)`:** Using classical finite Ramsey (`Finset.exists_isHypergraphRamsey`), we prove `IsRamseyClass` and `IsFraisseClass` for `finiteStrictLinearOrderClass`, identify `(ℚ, <)` as its limit, deduce `rationalLinearOrder_autQ_extremelyAmenable` (with `(ℚ ≃[Language.strictOrder] ℚ) ≃ₜ*` `(ℚ ≃[Language.order] ℚ)`), and separate `(ℤ, <)` for failure of ultrahomogeneity.

**Main declarations**

- `PaperLib.ModelTheory.ScottKPTCooper.HasCompactFixedPointProperty`, `PaperLib.ModelTheory.ScottKPTCooper.autFraisseLimit_polishNonarchimedean_closed`, `PaperLib.ModelTheory.ScottKPTCooper.exists_relational_ultrahomogeneous_autMulEquiv`, `PaperLib.ModelTheory.ScottKPTCooper.isRigid_of_isExtremelyAmenable_aut_embedding`, `PaperLib.ModelTheory.ScottKPTCooper.kptTheorem_extremelyAmenable_iff_rigidRamsey`, `PaperLib.ModelTheory.ScottKPTCooper.partitionArrow_fin_strictOrder_of_ramsey_fin`, `PaperLib.ModelTheory.ScottKPTCooper.rationalLinearOrder_autQ_extremelyAmenable`.

**Literature-linked results**

- *theorem, exact match* — Proves nonarchimedean Polish closed-subgroup topology of Aut(M), the closed-subgroup orbit characterization, derived rigidity from extreme amenability via invariant linear orders, and the full four-way KPT equivalence without pre-assuming rigidity. (8 declarations; Kechris, Pestov & Todorčević 2005)
- *theorem, exact match* — Derives the Ramsey and Fraïssé properties of finite strict linear orders from finite Ramsey theory, identifies (ℚ, &lt;) as its Fraïssé limit, and proves Pestov's theorem that Aut(ℚ, &lt;) is extremely amenable. (5 declarations; Pestov 1998)

**Sources**: [Pestov 2006](https://doi.org/10.1090/ulect/040), *Dynamics of Infinite-dimensional Groups*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Kechris, Pestov & Todorčević 2005](https://doi.org/10.1007/s00039-005-0503-1), *Fraïssé Limits, Ramsey Theory, and topological dynamics of automorphism groups*; [Pestov 1998](https://doi.org/10.1090/s0002-9947-98-02329-0), *On free actions, minimal flows, and a problem by Ellis*


### The Unrestricted Relational Nešetřil–Rödl Theorem

`PaperLib.ModelTheory.Fraisse.NesetrilRodl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Fraisse/NesetrilRodl.lean) · 26 public theorems · 4 definitions · 1,169 lines

This module formalizes the unrestricted relational Nešetřil–Rödl theorem in Lean with standard axioms directly on Mathlib's `FirstOrder.Language` (`[L.IsRelational]`) for arbitrary relational languages `L` (without any finiteness or countability restriction on the signature).

**Main declarations**

- `PaperLib.FirstOrder.Language.IsLinearlyOrderedRel`: predicate stating that a binary relation symbol `lt : L.Relations 2` is interpreted as a strict total order on an `L`-structure.
- `PaperLib.FirstOrder.Language.RelPartitionArrow`: structural Ramsey partition arrow `γ → (β)^α_r` for `FirstOrder.Language.Embedding`s and `Fin r`-colorings, stated via constancy on `g ∘ Emb(α, β)` so that empty `α ↪[L] β` and `r = 0` hold cleanly without auxiliary nonemptiness guards, together with functoriality, equivalence invariance, and reduct/`LEquiv` transfer (`relPartitionArrow_reduct_iff_of_surjective`, `relPartitionArrow_lequiv_iff`).
- `PaperLib.FirstOrder.Language.exists_relational_partite_lemma`: the Partite Lemma for finite relational `L`-structures, producing an amalgamated partite structure `D` with an `lt`-preserving projection to `A` and copies of `B` via combinatorial lines.
- `PaperLib.FirstOrder.Language.nesetrilRodl_relational`: the unrestricted relational Nešetřil–Rödl theorem, producing a finite `lt`-linearly ordered `L`-structure `C : Type` witnessing `RelPartitionArrow L A B C r`.
- `PaperLib.FirstOrder.Language.nesetrilRodl_relational_univ`: universe-polymorphic version returning `C : Type w`.

**Literature-linked results**

- *theorem, exact match* — Definitions of linearly ordered relational structures and structural embedding partition arrows C -> (B)^A_r. (2 declarations; Nešetřil & Rödl 1977; Nešetřil & Rödl 1983; Abramson & Harrington 1978)
- *theorem, exact match* — Relational Partite Lemma and the Nesetril-Rodl / Abramson-Harrington theorem that finite linearly ordered structures in any relational signature form a Ramsey class. (7 declarations; Nešetřil & Rödl 1977; Nešetřil & Rödl 1983; Nešetřil & Rödl 1989; Abramson & Harrington 1978)

**Sources**: [Fraïssé 1986](https://openalex.org/W1561798411), *Theory of relations*; [Pestov 2006](https://doi.org/10.1090/ulect/040), *Dynamics of Infinite-dimensional Groups*; [Nešetřil & Rödl 1977](https://doi.org/10.1016/0097-3165(77)90004-8), *Partitions of finite relational and set systems*; [Nešetřil & Rödl 1983](https://doi.org/10.1016/0097-3165(83)90055-9), *Ramsey classes of set systems*; [Abramson & Harrington 1978](https://doi.org/10.2307/2273534), *Models Without Indiscernibles*; [Nešetřil & Rödl 1989](https://doi.org/10.1016/0012-365x(89)90097-6), *The partite construction and ramsey set systems*


### Ramsey Transfer, Set-Valued Amalgamation, and Locally Finite Subclasses

`PaperLib.ModelTheory.Fraisse.RamseyTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Fraisse/RamseyTransfer.lean) · 72 public theorems · 19 definitions · 1,012 lines

Erdős–Rado partition arrows and Ramsey classes for set-valued and ordinary structures, Nešetřil's amalgamation criterion (`JEP + Ramsey → AP`), completion transfer along homomorphism-embeddings, locally finite subclasses, and KPT-free Ramsey transfer across languages sharing the same automorphism group (including expansions by `∅`-definable symbols).

**Main declarations**

- `PaperLib.FirstOrder.Language.SVPartitionArrow`, `PaperLib.FirstOrder.Language.PartitionArrow`, `PaperLib.FirstOrder.Language.IsSVRamseyClass`, `PaperLib.FirstOrder.Language.IsRamseyClass`: Erdős–Rado partition arrows and Ramsey classes for set-valued and ordinary structures.
- `PaperLib.FirstOrder.Language.SVHereditary`, `PaperLib.FirstOrder.Language.SVJointEmbedding`, `PaperLib.FirstOrder.Language.SVAmalgamation`, `PaperLib.FirstOrder.Language.IsSVRamseyClass.svAmalgamation_of_svJointEmbedding`, `PaperLib.FirstOrder.Language.IsRamseyClass.amalgamation_of_jointEmbedding`, `PaperLib.FirstOrder.Language.IsRamseyClass.isFraisse`: set-valued Fraïssé properties and Nešetřil's amalgamation theorem (`JEP + Ramsey → AP`).
- `PaperLib.FirstOrder.Language.SVHom.IsHomEmbedding.compSVEmbedding`, `PaperLib.FirstOrder.Language.SVPartitionArrow.of_isCompletion`, `PaperLib.FirstOrder.Language.IsLocallyFiniteSubclass`: homomorphism-embedding composition, completion transfer of partition arrows, and locally finite subclasses.
- `PaperLib.FirstOrder.Language.IsEmptyDefinableFun`, `PaperLib.FirstOrder.Language.IsLocallyFiniteStructure`, `PaperLib.FirstOrder.Language.autMulEquivOfDefinable`, `PaperLib.FirstOrder.Language.ramsey_witness_transfer`, `PaperLib.FirstOrder.Language.isRamseyClass_age_iff_of_aut_eq`, `PaperLib.FirstOrder.Language.isRamseyClass_age_iff_of_definable`: `∅`-definable functions, local finiteness, automorphism group preservation, and KPT-free hull-based Ramsey witness transfer.
- `PaperLib.FirstOrder.Language.not_partitionArrow_empty_fin2`, `PaperLib.FirstOrder.Language.not_isRamseyClass_empty_finite`, `PaperLib.FirstOrder.Language.isRamseyClass_age_rat_order`, `PaperLib.FirstOrder.Language.exists_definable_order_expansion_ramsey`: nontrivial positive and negative structural Ramsey and definability transfer witnesses on `Fin 2` and `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Definitions of ordinary and set-valued structural partition arrows, Ramsey classes, hereditary/JEP/amalgamation classes, locally finite structures, and automorphism-group equivalence under 0-definable expansions. (13 declarations; Nešetřil 2005; Hubička & Nešetřil 2019; Kechris, Pestov & Todorčević 2005; Fraïssé 1954)
- *theorem, exact match* — Nesetril's theorem that every Ramsey class with JEP has the amalgamation property (hence is a Fraisse class when hereditary), partition-arrow transfer along strong completions, invariance of the Ramsey property of Age(M) under Aut-preserving and 0-definable expansions, and Ramseyness of Age(Q, &lt;). (11 declarations; Nešetřil 2005; Hubička & Nešetřil 2019; Kechris, Pestov & Todorčević 2005; Fraïssé 1954)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Fraïssé 1986](https://openalex.org/W1561798411), *Theory of relations*; [Pestov 2006](https://doi.org/10.1090/ulect/040), *Dynamics of Infinite-dimensional Groups*; [Nešetřil 2005](https://doi.org/10.1017/s0963548304006716), *Ramsey Classes and Homogeneous Structures*; [Hubička & Nešetřil 2019](https://doi.org/10.1016/j.aim.2019.106791), *All those Ramsey classes (Ramsey classes with closures and forbidden homomorphisms)*; [Kechris, Pestov & Todorčević 2005](https://doi.org/10.1007/s00039-005-0503-1), *Fraïssé Limits, Ramsey Theory, and topological dynamics of automorphism groups*; [Fraïssé 1954](https://doi.org/10.24033/asens.1027), *Sur l'extension aux relations de quelques propriétés des ordres*


### Set-Valued Structures, Substructures, Free Amalgams, and Completions

`PaperLib.ModelTheory.Fraisse.SetValued` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Fraisse/SetValued.lean) · 131 public theorems · 40 definitions · 1,108 lines

Set-valued first-order structures for structural Ramsey theory and locally finite subclasses: set-valued and partial interpretations, homomorphisms, embeddings, equivalences, substructures, hulls, free amalgams, irreducibility, homomorphism-embeddings, and completions.

**Main declarations**

- `PaperLib.FirstOrder.Language.SetValuedStructure`, `PaperLib.FirstOrder.Language.SetValuedStructure.svConst`, `PaperLib.FirstOrder.Language.SetValuedStructure.IsOrdinary`, `PaperLib.FirstOrder.Language.SetValuedStructure.IsPartial`, `PaperLib.FirstOrder.Language.Structure.toSetValuedStructure`, `PaperLib.FirstOrder.Language.SetValuedStructure.toStructure`, `PaperLib.FirstOrder.Language.LHom.reductSetValued`: set-valued, ordinary, and partial structures, conversions with `Structure`, and reducts.
- `PaperLib.FirstOrder.Language.SVHom`, `PaperLib.FirstOrder.Language.SVEmbedding`, `PaperLib.FirstOrder.Language.SVEquiv`, `PaperLib.FirstOrder.Language.Embedding.toSVEmbedding`, `PaperLib.FirstOrder.Language.svEmbeddingEquivEmbedding`: structure-preserving maps and ordinary embedding equivalence.
- `PaperLib.FirstOrder.Language.SVSubstructure`, `PaperLib.FirstOrder.Language.svHull`, `PaperLib.FirstOrder.Language.SVHullMem`, `PaperLib.FirstOrder.Language.IsSVFinitelyGenerated`, `PaperLib.FirstOrder.Language.IsSVLocallyFinite`: substructures (`CompleteLattice`), hulls, inductive closure, and finiteness.
- `PaperLib.FirstOrder.Language.SVSubstructure.IsFreeAmalgamOf`, `PaperLib.FirstOrder.Language.SetValuedStructure.IsIrreducible`, `PaperLib.FirstOrder.Language.SVSubstructure.IsIrreducible`, `PaperLib.FirstOrder.Language.SVHom.IsHomEmbedding`, `PaperLib.FirstOrder.Language.IsCompletion`: free amalgams, irreducibility criteria/invariance, homomorphism-embeddings, completions, and witnesses.

**Literature-linked results**

- *theorem, close match* — Set-valued structures with nonempty function-value sets and singleton constants, ordinary and partial specializations, morphisms and strong embeddings, closed substructures and hulls, free amalgams, irreducibility, and strong completions. (19 declarations; Hubička & Nešetřil 2019; Nešetřil 2005; Hodges 1993)
- *theorem, close match* — Bijective correspondence between ordinary set-valued structures and standard L-structures, inductive characterization of generated hulls, equivalence between irreducibility and absence of proper free amalgams, irreducibility of linearly ordered structures, and compositionality of strong completions. (9 declarations; Hubička & Nešetřil 2019; Nešetřil 2005; Fraïssé 1954; Hodges 1993)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Fraïssé 1986](https://openalex.org/W1561798411), *Theory of relations*; [Hubička & Nešetřil 2019](https://doi.org/10.1016/j.aim.2019.106791), *All those Ramsey classes (Ramsey classes with closures and forbidden homomorphisms)*; [Nešetřil 2005](https://doi.org/10.1017/s0963548304006716), *Ramsey Classes and Homogeneous Structures*; [Fraïssé 1954](https://doi.org/10.24033/asens.1027), *Sur l'extension aux relations de quelques propriétés des ordres*


