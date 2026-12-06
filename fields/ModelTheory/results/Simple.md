# Simple

Area `PaperLib.ModelTheory.Simple` of DeepMind's PaperLib: 6 modules, 235 public theorems, 57 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DividingForkingKim/DividingForking` | 43 | Dividing, Forking, and the Tree Property (`TP`, `TP₁`, `TP₂`) |
| `DividingForkingKim/LocalRank` | 22 | Local Dividing Depth `D(x = x, φ, k)`, Compactness, and Stability Implies Simplicity |
| `DividingForkingKim/SimpleTheories` | 25 | Simple Theories: Rado Graph vs. DLO Separations and Adler–Kim–Pillay Axioms |
| `DividingTreePropertyKim/SimpleIndependence` | 15 | Dividing, Forking, Shelah's Tree Property, and Simple-Theory Independence |
| `LascarInequalityCanonical/CanonicalBaseSimple` | 70 | Canonical Bases and Concrete Models of Simple Forking Systems |
| `LascarInequalityCanonical/LascarRankInequality` | 60 | Supersimple SU-Rank and Lascar Inequalities |

### Dividing, Forking, and the Tree Property (`TP`, `TP₁`, `TP₂`)

`PaperLib.ModelTheory.Simple.DividingForkingKim.DividingForking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Simple/DividingForkingKim/DividingForking.lean) · 43 public theorems · 14 definitions · 703 lines

Foundational theory of the finite and theory-level tree properties (`TP`, `TP₁`, `TP₂`), model transfer via compactness, dividing chains, and simple formulas/theories built directly on the dividing, forking, and strong homogeneity API from `PaperLib.ModelTheory.Classification.{Basic,Forking}` under standard Lean axioms.

**Main declarations**

- **Dividing, forking, and `k`-inconsistency**: `PaperLib.ModelTheory.TypesNIPSimple.FormulaDivides`, `PaperLib.ModelTheory.TypesNIPSimple.FormulaForks`, `PaperLib.ModelTheory.TypesNIPSimple.isKInconsistentIn_congr`, `PaperLib.ModelTheory.TypesNIPSimple.isKInconsistentIn_comp_inj`.
- **Tree property, `TP₁`, `TP₂`, dividing chains, simplicity**: `PaperLib.ModelTheory.TypesNIPSimple.HasTreePropertyWitness`, `PaperLib.ModelTheory.TypesNIPSimple.HasTreePropertyAt`, `PaperLib.ModelTheory.TypesNIPSimple.HasTreeProperty`, `PaperLib.ModelTheory.TypesNIPSimple.IsSimpleFormula`, `PaperLib.ModelTheory.TypesNIPSimple.IsSimpleTheory`, `PaperLib.ModelTheory.TypesNIPSimple.HasTP1Witness`, `PaperLib.ModelTheory.TypesNIPSimple.HasTP1`, `PaperLib.ModelTheory.TypesNIPSimple.HasTP2Witness`, `PaperLib.ModelTheory.TypesNIPSimple.HasTP2`, `PaperLib.ModelTheory.TypesNIPSimple.HasDividingChainOver`, `PaperLib.ModelTheory.TypesNIPSimple.HasDividingChain`.
- **Non-vacuity and separation witnesses**: `PaperLib.ModelTheory.TypesNIPSimple.exists_hasTP2_not_isSimpleTheory`, `PaperLib.ModelTheory.TypesNIPSimple.isStronglyHomogeneous_empty_int`, `PaperLib.ModelTheory.TypesNIPSimple.hasDividingChainOver_empty_int_eq`, `PaperLib.ModelTheory.TypesNIPSimple.hasDividingChain_empty_int_eq`, `PaperLib.ModelTheory.TypesNIPSimple.not_hasDividingChain_empty_int_refl`, `PaperLib.ModelTheory.TypesNIPSimple.exists_isStronglyHomogeneous_hasDividingChain`.

**Literature-linked results**

- *theorem, exact match* — Model transfer for finite tree witnesses, implications TP_1 => TP and TP_2 => TP, and explicit non-simple TP_2 and dividing-chain witnesses. (5 declarations; Shelah 1980; Kim 1998; Wagner 2000; Casanovas 2011)

**Sources**: [Wagner 2000](https://doi.org/10.1007/978-94-017-3002-0), *Simple Theories*; [Casanovas 2011](https://doi.org/10.1017/cbo9781139003728), *Simple Theories and Hyperimaginaries*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Shelah 1980](https://doi.org/10.1016/0003-4843(80)90009-1), *Simple unstable theories*; [Kim 1998](https://doi.org/10.1112/s0024610798005985), *Forking in Simple Unstable Theories*


### Local Dividing Depth `D(x = x, φ, k)`, Compactness, and Stability Implies Simplicity

`PaperLib.ModelTheory.Simple.DividingForkingKim.LocalRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Simple/DividingForkingKim/LocalRank.lean) · 22 public theorems · 3 definitions · 700 lines

Flags: 2 formalization caveats

Formalizes Shelah's local dividing rank `D(X, φ, k)` and theory-level dividing depth `D(x = x, φ, k)`, proves the compactness equivalence between bounded local `D`-rank and absence of the `k`-tree property, connects dividing chains in strongly homogeneous models to local `D`-rank, and derives that every stable formula/theory is both NIP and simple under standard Lean axioms.

**Main declarations**

- `PaperLib.ModelTheory.TypesNIPSimple.HasLocalDRankAtLeast`, `PaperLib.ModelTheory.TypesNIPSimple.localDRank`, `PaperLib.ModelTheory.TypesNIPSimple.theoryLocalDRank`, `PaperLib.ModelTheory.TypesNIPSimple.HasLocalDRankAtLeast.union_split`, `PaperLib.ModelTheory.TypesNIPSimple.HasLocalDRankAtLeast.biUnion_finset_split`.
- `PaperLib.ModelTheory.TypesNIPSimple.HasDividingChain.hasLocalDRankAtLeast`, `exists_hasLocalDRankAtLeast_iff_forall_hasTreePropertyWitness` (in `PaperLib.ModelTheory.TypesNIPSimple`), `PaperLib.ModelTheory.TypesNIPSimple.not_hasTreePropertyAt_iff_theoryLocalDRank_lt_top`, `PaperLib.ModelTheory.TypesNIPSimple.HasDividingChain.not_of_theoryLocalDRank_lt`.
- `PaperLib.ModelTheory.TypesNIPSimple.IsStableFormula.isSimpleFormula`, `PaperLib.ModelTheory.TypesNIPSimple.IsStableTheory.isSimpleTheory`, `PaperLib.ModelTheory.TypesNIPSimple.stableTheory_implies_nip_simple`.

**Literature-linked results**

- *theorem, exact match* — Union-splitting for local D-rank, compactness equivalence between finite D(x = x, phi, k) and absence of the k-tree property, dividing-chain length bounds, and implication from stability to NIP and simplicity. (9 declarations; Shelah 1980; Wagner 2000; Casanovas 2011; Tent & Ziegler 2012)

**Sources**: [Wagner 2000](https://doi.org/10.1007/978-94-017-3002-0), *Simple Theories*; [Casanovas 2011](https://doi.org/10.1017/cbo9781139003728), *Simple Theories and Hyperimaginaries*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Shelah 1980](https://doi.org/10.1016/0003-4843(80)90009-1), *Simple unstable theories*


### Simple Theories: Rado Graph vs. DLO Separations and Adler–Kim–Pillay Axioms

`PaperLib.ModelTheory.Simple.DividingForkingKim.SimpleTheories` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Simple/DividingForkingKim/SimpleTheories.lean) · 25 public theorems · 10 definitions · 1,378 lines

Canonical examples, separations, and abstract independence calculus for simple first-order theories under standard Lean axioms:

1. **Canonical Separations (Rado Random Graph and DLO)**:
- `PaperLib.ModelTheory.TypesNIPSimple.openIntervalFormula`, `PaperLib.ModelTheory.TypesNIPSimple.hasTP1Witness_openIntervalFormula_rat`, `PaperLib.ModelTheory.TypesNIPSimple.hasTP1_openIntervalFormula_dlo`, and `PaperLib.ModelTheory.TypesNIPSimple.not_isSimpleTheory_dlo`: `Language.order.dlo` has `TP₁` (hence the tree property) via nested open intervals in `ℚ` and is not simple (despite being NIP).
- `PaperLib.ModelTheory.TypesNIPSimple.isSimpleTheory_radoGraph`: the complete theory of the countable Rado random graph `TauCeti.radoGraph` is simple (every partitioned formula has finite local `D`-rank bounded by the number of object variables).
- `PaperLib.ModelTheory.TypesNIPSimple.exists_simple_not_nip_theory`: explicit separation of simplicity from NIP via the complete theory of the Rado random graph.
2. **Adler–Kim–Pillay Independence Calculus**:
- `PaperLib.ModelTheory.TypesNIPSimple.IsAutInvariant`, `PaperLib.ModelTheory.TypesNIPSimple.HasFiniteExtension`, `PaperLib.ModelTheory.TypesNIPSimple.HasFiniteLocalCharacter`, and `PaperLib.ModelTheory.TypesNIPSimple.IsAdlerKimPillayIndependence`.
- Derived calculus theorems (invariance, two-sided monotonicity, base monotonicity, symmetry, left/right transitivity, union-base normality equivalence, and independent conjugates).
- Concrete non-vacuity instantiations on infinite pure sets (`PaperLib.ModelTheory.TypesNIPSimple.isAdlerKimPillayIndependence_disjoint_empty`) and the countable Rado random graph (`PaperLib.ModelTheory.TypesNIPSimple.isAdlerKimPillayIndependence_disjoint_radoGraph`), plus a negative witness (`PaperLib.ModelTheory.TypesNIPSimple.exists_not_isAdlerKimPillayIndependence`).

**Public declarations** (extracted from source; the module docstring lists none)

`openIntervalFormula`, `openIntervalFormula_def`, `hasTP1Witness_openIntervalFormula_rat`, `hasTP1_openIntervalFormula_dlo`, `not_isSimpleTheory_dlo`, `isSimpleTheory_radoGraph`, `exists_simple_not_nip_theory`, `IsAutInvariant`, `isAutInvariant_def`, `isAutInvariant_iff`, `HasFiniteExtension`, `hasFiniteExtension_def`, `hasFiniteExtension_iff`, `HasFiniteLocalCharacter`, `hasFiniteLocalCharacter_def`, `hasFiniteLocalCharacter_iff`, `IsAdlerKimPillayIndependence`, `isAdlerKimPillayIndependence_def`, `isAdlerKimPillayIndependence_iff`, `IsAdlerKimPillayIndependence.aut_invariant`, `IsAdlerKimPillayIndependence.mono`, `IsAdlerKimPillayIndependence.base_mono`, `IsAdlerKimPillayIndependence.symm`, `IsAdlerKimPillayIndependence.trans_right`, `IsAdlerKimPillayIndependence.trans_left`, `IsAdlerKimPillayIndependence.iff_union_base`, `IsAdlerKimPillayIndependence.exists_independent_over_finite`, `isAdlerKimPillayIndependence_disjoint_empty`, `isAdlerKimPillayIndependence_disjoint_radoGraph`, `exists_not_isAdlerKimPillayIndependence`

**Literature-linked results**

- *theorem, exact match* — TP_1 and non-simplicity of DLO via nested open intervals in Q, simplicity of the complete theory of the countable Rado random graph, and separation of simple theories from NIP. (5 declarations; Shelah 1980; Wagner 2000; Casanovas 2011; Tent & Ziegler 2012)
- *theorem, exact match* — Adler-Kim-Pillay abstract independence axioms, derived symmetry/transitivity/normality calculus, and disjointness-independence instantiations on infinite pure sets and the Rado random graph. (10 declarations; Kim & Pillay 1997; Adler 2009; Casanovas 2011; Tent & Ziegler 2012)

**Sources**: [Wagner 2000](https://doi.org/10.1007/978-94-017-3002-0), *Simple Theories*; [Casanovas 2011](https://doi.org/10.1017/cbo9781139003728), *Simple Theories and Hyperimaginaries*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Shelah 1980](https://doi.org/10.1016/0003-4843(80)90009-1), *Simple unstable theories*; [Rado 1964](https://doi.org/10.4064/aa-9-4-331-340), *Universal graphs and universal functions*; [Kim & Pillay 1997](https://doi.org/10.1016/s0168-0072(97)00019-5), *Simple theories*; [Adler 2009](https://doi.org/10.1142/s0219061309000811), *A geometric introduction to forking and thorn-forking*


### Dividing, Forking, Shelah's Tree Property, and Simple-Theory Independence

`PaperLib.ModelTheory.Simple.DividingTreePropertyKim.SimpleIndependence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Simple/DividingTreePropertyKim/SimpleIndependence.lean) · 15 public theorems · 2 definitions · 952 lines

Extends `PaperLib.ModelTheory.Simple.DividingForkingKim.{DividingForking,LocalRank,SimpleTheories}` and `PaperLib.ModelTheory.Simple.LascarInequalityCanonical.CanonicalBaseSimple` with:

1. Monotonicity, semantic weakening, non-forking compatibility, and complete-type extension lemmas for `k`-dividing, dividing, forking, and Shelah's tree property (`kDividing_kForking_shelahTreeProperty_iff`).
2. Kim–Pillay simple-theory independence (`IsKimPillaySystem`), symmetry, dual transitivity, normal base absorption, and uniqueness of anti-reflexive Adler–Kim–Pillay independence on pure sets (`kimPillay_abstractSimpleIndependence_symm`).
3. 3-Amalgamation (independent triple amalgamation) from amalgamation bases, Lascar `SU`-rank sandwich bounds, and full instantiation on the Rado random graph `TauCeti.radoGraph.structure` with its automorphism group (`typeAmalgamation_threeAmalgamation_lascar`).

**Main definitions**

- `PaperLib.ModelTheory.NIPSimpleImaginaries.IsKimPillaySystem`
- `PaperLib.ModelTheory.NIPSimpleImaginaries.HasIndependentTripleAmalgamation`

**Main results**

- `PaperLib.ModelTheory.NIPSimpleImaginaries.kDividing_kForking_shelahTreeProperty_iff`
- `PaperLib.ModelTheory.NIPSimpleImaginaries.kimPillay_abstractSimpleIndependence_symm`
- `PaperLib.ModelTheory.NIPSimpleImaginaries.isSimpleForkingSystem_disjoint_radoGraph`
- `PaperLib.ModelTheory.NIPSimpleImaginaries.typeAmalgamation_threeAmalgamation_lascar`

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Dividing, Forking, Shelah's Tree Property, and Simple-Theory Independence. (15 declarations; Wagner 2000; Shelah 1980)

**Sources**: [Wagner 2000](https://doi.org/10.1007/978-94-017-3002-0), *Simple Theories*; [Shelah 1980](https://doi.org/10.1016/0003-4843(80)90009-1), *Simple unstable theories*


### Canonical Bases and Concrete Models of Simple Forking Systems

`PaperLib.ModelTheory.Simple.LascarInequalityCanonical.CanonicalBaseSimple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Simple/LascarInequalityCanonical/CanonicalBaseSimple.lean) · 70 public theorems · 17 definitions · 1,496 lines

Galois definable closure, tuple amalgamation bases, parallelism via common non-forking extensions over amalgamation bases, hyperimaginary and real canonical bases with parallelism invariance and stabilizer characterizations, finiteness under supersimplicity, and concrete models connecting `FirstOrder.Language.NonForking`, `disjointIndependence`, and `autSubgroup`.

**Main definitions**

- `PaperLib.ModelTheory.Simple.galoisDcl`: Galois definable closure operator on `Set M`.
- `PaperLib.ModelTheory.Simple.IsTupleAmalgamationBase`, `PaperLib.ModelTheory.Simple.ExistsSmallTupleAmalgamationBase`, `PaperLib.ModelTheory.Simple.IsTupleSimpleForkingSystem`: tuple amalgamation bases and simple forking systems.
- `PaperLib.ModelTheory.Simple.HasCommonNonForkingExtension`, `PaperLib.ModelTheory.Simple.AreParallel`: 1-step non-forking compatibility and parallelism.
- `PaperLib.ModelTheory.Simple.canonicalBase`, `PaperLib.ModelTheory.Simple.smulCanonicalBase`, `PaperLib.ModelTheory.Simple.IsRealCanonicalBase`: hyperimaginary and real canonical bases.
- `PaperLib.ModelTheory.Simple.autSubgroup`, `PaperLib.ModelTheory.Simple.autSubgroupMulEquiv`: automorphism subgroup of an `L`-structure inside `Equiv.Perm M`.

**Main results**

- `PaperLib.ModelTheory.Simple.smulCanonicalBase_eq_self_iff`, `PaperLib.ModelTheory.Simple.fixesCanonicalBase_of_ind`: hyperimaginary stabilizer theory.
- `PaperLib.ModelTheory.Simple.IsRealCanonicalBase.finite_of_isSupersimple`, `PaperLib.ModelTheory.Simple.AreParallel.galoisDcl_realCanonicalBase_eq`, `PaperLib.ModelTheory.Simple.AreParallel.realCanonicalBase_eq`, `PaperLib.ModelTheory.Simple.IsRealCanonicalBase.fixesPointwise_iff_areParallel`, `PaperLib.ModelTheory.Simple.IsTupleAmalgamationBase.canonicalBase_eq`, `IsTupleSimpleForkingSystem.exists_amalgamationBase_nonForking_canonicalBase_eq`: finiteness, parallelism invariance, stabilizer characterization, and amalgamation-base theory.
- `PaperLib.ModelTheory.Simple.isTupleSimpleForkingSystem_disjointIndependence`, `PaperLib.ModelTheory.Simple.isSimpleForkingSystem_disjointIndependence`, `PaperLib.ModelTheory.Simple.hasSURank_disjointIndependence`, `PaperLib.ModelTheory.Simple.galoisDcl_perm_eq_self`, `PaperLib.ModelTheory.Simple.isRealCanonicalBase_disjointIndependence`, `PaperLib.ModelTheory.Simple.nonForking_empty_iff_disjointIndependence`, `PaperLib.ModelTheory.Simple.isTupleSimpleForkingSystem_disjoint_emptyAut`, `PaperLib.ModelTheory.Simple.isSimpleForkingSystem_disjoint_emptyAut`: concrete models and `SU`-rank/canonical-base witnesses.

**Sources**: [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Supersimple SU-Rank and Lascar Inequalities

`PaperLib.ModelTheory.Simple.LascarInequalityCanonical.LascarRankInequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Simple/LascarInequalityCanonical/LascarRankInequality.lean) · 60 public theorems · 11 definitions · 993 lines

Equivariant Kim–Pillay simple forking calculus on a carrier `M`, transfinite ordinal `SU`-rank, non-forking preservation of `SU`-rank, the supersimple chain characterization, and the lower and upper Lascar inequalities together with Hessenberg natural sum equality under independence, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.ModelTheory.Simple.FixesPointwise`: pointwise stabilization of a set `C : Set M` by `g : G`.
- `PaperLib.ModelTheory.Simple.IsGroupInvariant`, `PaperLib.ModelTheory.Simple.HasSmallFiniteExtension`, `PaperLib.ModelTheory.Simple.IsAmalgamationBase`, `PaperLib.ModelTheory.Simple.ExistsSmallAmalgamationBase`, `PaperLib.ModelTheory.Simple.IsSimpleForkingSystem`: equivariant Kim–Pillay simple forking axioms.
- `PaperLib.ModelTheory.Simple.NoInfiniteForkingChain`, `PaperLib.ModelTheory.Simple.IsSupersimple`: chain condition for supersimplicity.
- `PaperLib.ModelTheory.Simple.SURankGe`, `PaperLib.ModelTheory.Simple.HasSURank`, `PaperLib.ModelTheory.Simple.suRank`: transfinite ordinal `SU`-rank lower bound, exact rank predicate, and ordinal rank value.

**Main results**

- `PaperLib.ModelTheory.Simple.SURankGe.anti_base`, `PaperLib.ModelTheory.Simple.SURankGe.mono_rank`, `PaperLib.ModelTheory.Simple.SURankGe.mono_left`, `PaperLib.ModelTheory.Simple.SURankGe.congr_group`: monotonicity and `G`-invariance of `SU`-rank.
- `PaperLib.ModelTheory.Simple.exists_not_suRankGe_iff_noInfiniteForkingChain`, `PaperLib.ModelTheory.Simple.isSupersimple_iff_forall_exists_hasSURank`, `PaperLib.ModelTheory.Simple.IsSupersimple.hasFiniteLocalCharacter`: equivalence between supersimplicity and ordinal-valued `SU`-rank, and derived finite local character.
- `PaperLib.ModelTheory.Simple.IsSimpleForkingSystem.suRankGe_union_iff_of_ind`, `PaperLib.ModelTheory.Simple.IsSimpleForkingSystem.hasSURank_union_iff_of_ind`, `PaperLib.ModelTheory.Simple.suRank_nonforking_symmetryMonotonicity`: non-forking preservation, symmetry, monotonicity, and supersimple summary.
- `PaperLib.ModelTheory.Simple.lt_nadd_iff_exists_le`, `PaperLib.ModelTheory.Simple.IsSimpleForkingSystem.suRankGe_add_of_suRankGe`, `PaperLib.ModelTheory.Simple.le_nadd_of_suRankGe`, `PaperLib.ModelTheory.Simple.IsSimpleForkingSystem.suRankGe_nadd_of_ind`, `PaperLib.ModelTheory.Simple.lascarInequality_ordinalPlus_suRankSandwich`: Hessenberg predecessor lemma, lower and upper Lascar inequalities, and natural sum equality under independence.

**Sources**: [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


