# Crystal

Area `PaperLib.RepresentationTheory.Crystal` of DeepMind's PaperLib: 22 modules, 937 public theorems, 165 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Demazure` | 89 | Crystal String Saturation, Kashiwara's Demazure Dichotomy, and Demazure Operators |
| `DemazureStringPolytope` | 78 | String Coordinates, String Cones, String Polytopes, and Demazure String Polytopes |
| `Extremal` | 93 | Crystal Atomic Operators, Extremal Subsets, and Atom-Positivity |
| `LSPath/Crystal` | 64 | Normal Crystal Structure, Connectedness, and Structural Isomorphisms on Lakshmibai–Seshadri Paths |
| `LSPath/Demazure` | 37 | Demazure Subsets, String Recursion, and Character Formulas on Lakshmibai–Seshadri Paths |
| `LSPath/Raise/Dual` | 15 | Dual Lakshmibai–Seshadri Paths |
| `LSPath/Raise/Stability` | 4 | Strict Falling Window and Raising Operator Stability on Lakshmibai–Seshadri Paths |
| `LSPath/Similarity` | 10 | Capped Reflection Composition, Dilation Covariance, and Littelmann's Similarity Theorem |
| `LSPath/Tensor` | 48 | Tensor Products, Concatenation, and Littlewood–Richardson Theory of Lakshmibai–Seshadri Paths |
| `LeviBranching` | 64 | Crystal String Tails, Raising Closures, Levi Branching, and Tensor Demazure Properties |
| `PathCrystal` | 79 | The Lakshmibai--Seshadri Path Crystal and Tensor-Product Multiplicities |
| `PathDemazure` | 18 | Demazure Subcrystals of Lakshmibai--Seshadri Paths and the Weyl Character Formula |
| `PathSimilarity` | 18 | Crystal Similarity Embeddings for Lakshmibai--Seshadri Paths and String Cones |
| `RowInsertion` | 38 | Standard Vector Crystal of `GL_{n+1}` and Robinson--Schensted Crystal Equivariance |
| `Schubert` | 65 | Extremal Lakshmibai--Seshadri Paths, Crystal Demazure Atoms, and Polo's Conjecture |
| `StringConeSimilarity` | 43 | Type B/C Similarity for String Cones, String Polytopes, and Demazure String Polytopes |
| `SymplecticDemazureWord` | 10 | Symplectic Demazure Word and FFLV Coordinate Correspondence |
| `SymplecticStringPolytope` | 24 | Symplectic FFLV-to-Demazure-String Affine Maps and Weight Lifts |
| `SymplecticWeyl` | 10 | Type B/C Weyl-Group Identification and Longest-Element Extensions |
| `SymplecticWordInversions` | 4 | Reducedness and Longest-Element Extensions of the Symplectic Demazure Word |
| `Tableau` | 34 | Kashiwara--Nakashima Tableau Crystals and Schur Characters |
| `WordTensor` | 92 | Iterated Word Tensor Crystals and Highest-Weight Concatenation |

### Crystal String Saturation, Kashiwara's Demazure Dichotomy, and Demazure Operators

`PaperLib.RepresentationTheory.Crystal.Demazure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Crystal/Demazure.lean) · 89 public theorems · 10 definitions · 1,007 lines

For a normal crystal `c : NormalCrystal P b B` over a root datum `P : RootDatum ι X Y` with base `b : P.Base`, this module develops the crystal-theoretic avatar of the integral Demazure operators `P.demazureOperator i : AddMonoidAlgebra ℤ X →ₗ[ℤ] AddMonoidAlgebra ℤ X`:

1. **`i`-string heads, fibers, and single-string Demazure characters (`stringHead`, `stringElem`, `stringFiberEquiv`, `sum_stringElem_single_wt`)**: raising `x : B` along `e i` by `c.ε i x` reaches the `i`-string head `c.stringHead i x` (`e i = none`), whose `i`-string fiber `{x : B // c.stringHead i x = u}` corresponds bijectively to `Fin (c.φ i u + 1)` with weight sum `P.demazureOperator i (AddMonoidAlgebra.single (c.wt u) 1)`.
2. **Subset formal characters, lowering saturation, and Demazure string dichotomy (`subsetCharacter`, `setCharacter`, `stringSaturate`, `wordSaturate`, `HasDemazureStringProp`, `hasDemazureStringProp_iff_fiber_dichotomy`)**: subset characters in `AddMonoidAlgebra ℤ X`, lowering saturations $\mathfrak{F}_i$ and $\mathfrak{F}_\omega$, and Kashiwara's Demazure `i`-string condition, equivalent to every `i`-string meeting `S` in `∅`, `{u}`, or the full string.
3. **Kashiwara--Littelmann Demazure character formula and Weyl character formula (`setCharacter_stringSaturate`, `setCharacter_wordSaturate`, `formalCharacter_eq_prod_demazureOperator`, `weylDenominator_mul_formalCharacter`)**: downward `i`-string saturation acts on `c.setCharacter S` by `P.demazureOperator i` whenever `c.HasDemazureStringProp i S` holds, iterating to arbitrary words and specializing on longest Weyl words to the Weyl character formula.
4. **Rank-one symmetric-square crystal witnesses (`typeA1SymSqCrystal`)**: positive and negative witnesses on `Fin 3` over `TauCeti.DynkinType.typeASimplyConnectedRootDatum 1`, proving sharpness of `HasDemazureStringProp` in `setCharacter_stringSaturate`.

**Main declarations**

- `TauCeti.NormalCrystal.stringHead`, `TauCeti.NormalCrystal.stringElem`, `TauCeti.NormalCrystal.stringFiberEquiv`, `TauCeti.NormalCrystal.sum_stringElem_single_wt`, `TauCeti.NormalCrystal.sum_stringFiber_single_wt`: `i`-string heads, fiber parameterization, and single-string Demazure character identity.
- `TauCeti.NormalCrystal.subsetCharacter`, `TauCeti.NormalCrystal.setCharacter`, `TauCeti.NormalCrystal.stringSaturate`, `TauCeti.NormalCrystal.wordSaturate`: subset characters and lowering string/word saturations.
- `TauCeti.NormalCrystal.HasDemazureStringProp`, `TauCeti.NormalCrystal.hasDemazureStringProp_iff_fiber_dichotomy`: Kashiwara's Demazure `i`-string property and 3-way fiber dichotomy.
- `TauCeti.NormalCrystal.setCharacter_stringSaturate`, `TauCeti.NormalCrystal.setCharacter_wordSaturate`, `TauCeti.NormalCrystal.formalCharacter_eq_prod_demazureOperator`, `TauCeti.NormalCrystal.weylDenominator_mul_formalCharacter`: Demazure and Weyl character formulas.
- `TauCeti.NormalCrystal.typeA1SimpleRoot`, `TauCeti.NormalCrystal.typeA1SymSqCrystal`: rank-one symmetric-square crystal and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Crystal i-string heads, subset formal characters, string/word saturation operators F_i and F_ω, and Kashiwara's Demazure string property. (6 declarations; Kashiwara 1993; Bump & Schilling 2017; Hong & Kang 2002)
- *theorem, exact match* — Kashiwara's string-fiber dichotomy, Demazure operator action on saturated subset characters, and the Weyl character formula for normal crystals. (6 declarations; Kashiwara 1993; Littelmann 1995; Bump & Schilling 2017)

**Sources**: [Bump & Schilling 2017](https://openalex.org/W2491288446), *Crystal Bases: Representations And Combinatorics*; [Hong & Kang 2002](https://doi.org/10.1090/gsm/042), *Introduction to Quantum Groups and Crystal Bases*; [Kashiwara 1993](https://doi.org/10.1215/s0012-7094-93-07131-1), *The crystal base and Littelmann’s refined Demazure character formula*; [Littelmann 1995](https://doi.org/10.2307/2118553), *Paths and Root Operators in Representation Theory*


### String Coordinates, String Cones, String Polytopes, and Demazure String Polytopes

`PaperLib.RepresentationTheory.Crystal.DemazureStringPolytope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Crystal/DemazureStringPolytope.lean) · 78 public theorems · 15 definitions · 1,303 lines

For a normal crystal `c : NormalCrystal P b B` over a root datum `P : RootDatum ι X Y` with base `b : P.Base` and any word `ω : List b.support`, this module develops Kashiwara--Littelmann string coordinates, Littelmann's string cone and string polytopes, and their Demazure slices and coordinate projections for Lakshmibai--Seshadri path crystals:

1. **Crystal string coordinates (`TauCeti.NormalCrystal.stringTuple`, `stringCoord`, `stringHeadWord`, `wt_stringHeadWord`, `coroot'_stringCoord_le_of_stringHeadWord_eq`)**: iterated raising string lengths `c.ε ω[k] b_k` along the partial string-head trajectory `b_{k+1} = c.stringHead ω[k] b_k`, their weight balance identity, and the highest-weight upper-triangular coroot inequalities.
2. **Demazure LS path characterization (`TauCeti.LSPath.stringHeadWord_eq_straight_of_mem_crystalDemazureSet`, `stringHeadWord_eq_straight_of_isLongest`, `mem_crystalDemazureSet_iff_stringCoord_tail_eq_zero`)**: membership in `crystalDemazureSet lam w` characterizes vanishing of trailing string coordinates along any reduced longest-element extension `ω ++ tail`.
3. **String cones, string polytopes, and Demazure string polytopes (`DemazureString.stringCone`, `highestWeightRegion`, `stringPolytope`, `demazureStringPolytope`, `projectedStringPolytope`)**: closedness, convexity, Minkowski-sum additivity, backward coordinate boundedness and compactness, and containment of all Demazure LS path string tuples.
4. **Domain-authentic non-vacuity and sharpness witnesses**: rank-one simply connected type `A₁` witnesses separating interior/boundary crystal vectors from cone-violating and chamber-violating points.

**Main declarations**

- `TauCeti.NormalCrystal.stringTuple`, `TauCeti.NormalCrystal.stringCoord`, `TauCeti.NormalCrystal.stringHeadWord`, `TauCeti.NormalCrystal.wt_stringHeadWord`, `TauCeti.NormalCrystal.coroot'_stringCoord_le_of_stringHeadWord_eq`: string coordinates and weight/coroot inequalities on a general normal crystal.
- `TauCeti.LSPath.stringHeadWord_eq_straight_of_mem_crystalDemazureSet`, `TauCeti.LSPath.stringHeadWord_eq_straight_of_isLongest`, `TauCeti.LSPath.mem_crystalDemazureSet_iff_stringCoord_tail_eq_zero`: string-coordinate characterization of `crystalDemazureSet`.
- `DemazureString.padZero`, `DemazureString.padZeroLinearMap`, `DemazureString.truncPrefix`, `DemazureString.truncPrefixLinearMap`: zero-padding and prefix-projection maps.
- `DemazureString.stringCoordinateSet`, `DemazureString.stringCone`, `DemazureString.highestWeightRegion`, `DemazureString.stringPolytope`, `DemazureString.demazureStringPolytope`, `DemazureString.projectedStringPolytope`: real string cones, string polytopes, Demazure slices, and projected string polytopes with closure, convexity, compactness, additivity, and crystal-membership theorems.

**Literature-linked results**

- *theorem, exact match* — String coordinates along a word ω, string cone, highest-weight inequality region, Littelmann string polytope, Demazure string polytope slice, and projected string polytope. (9 declarations; Littelmann 1998; Berenstein & Zelevinsky 2001; Fujita 2018)
- *theorem, exact match* — Tail-vanishing characterization of Demazure subcrystals in string coordinates, convexity of the string cone, and convexity/compactness of string and Demazure string polytopes. (8 declarations; Littelmann 1998; Berenstein & Zelevinsky 2001; Fujita 2018)

**Sources**: [Bump & Schilling 2017](https://openalex.org/W2491288446), *Crystal Bases: Representations And Combinatorics*; [Hong & Kang 2002](https://doi.org/10.1090/gsm/042), *Introduction to Quantum Groups and Crystal Bases*; [Littelmann 1998](https://doi.org/10.1007/bf01236431), *Cones, crystals, and patterns*; [Berenstein & Zelevinsky 2001](https://doi.org/10.1007/s002220000102), *Tensor product multiplicities, canonical bases and totally positive varieties*; [Fujita 2018](https://doi.org/10.1016/j.jalgebra.2018.08.019), *Newton–Okounkov bodies for Bott–Samelson varieties and string polytopes for generalized Demazure modules*


### Crystal Atomic Operators, Extremal Subsets, and Atom-Positivity

`PaperLib.RepresentationTheory.Crystal.Extremal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Crystal/Extremal.lean) · 93 public theorems · 7 definitions · 1,452 lines

For a normal crystal `c : NormalCrystal P b B` over a root datum `P : RootDatum ι X Y` with base `b : P.Base`, and for Lakshmibai--Seshadri path crystals `crystal hlam` of dominant shape `lam`, this module develops:

1. **Atomic operators (`NormalCrystal.atomicOp`, `NormalCrystal.atomicWordOp`)**: difference operators $\widehat{\mathfrak{F}}_i(S) = \mathfrak{F}_i(S) \setminus S$ and word compositions.
2. **Extremal subsets and lowest-weight elements (`NormalCrystal.IsExtremal`, `NormalCrystal.IsLowestWeightIn`, `NormalCrystal.lowestWeightSet`)**: Boolean, component, Levi, and strict-isomorphism closure, tensor-descent left-factor extremality (`IsExtremal.prod_left_of_stringSaturate`), and finite raising generation from lowest-weight elements (`IsExtremal.eq_raiseClosure_lowestWeightSet`).
3. **Atomic generation and atom-positivity of LS Demazure atoms**: `i`-string saturation of `crystalDemazureAtom lam w`, character recursion along reduced words (`crystalSetCharacter_crystalDemazureAtom_of_isReduced`), Armon's recursive atomic generation (`atomicWordOp_singleton_straight`), intermediate raising-vanishing lowering paths (`exists_fWord_of_mem_crystalDemazureAtom`), and `IsStronglyAtomPositive` / `IsWeaklyAtomPositive`.
4. **LS path extremal characterization and single-generator character rigidity**: connectedness via `straight lam` (`IsExtremal.connected_induced_graph`), extremal path characterization of single-generator extremal subsets (`IsExtremal.exists_extremalPath_of_eq_raiseClosure_singleton`), and character uniqueness (`IsExtremal.eq_of_eq_raiseClosure_singleton_of_crystalSetCharacter_eq`).
5. **Type `A₁` non-vacuity and sharpness witnesses**: concrete positive and negative witnesses on `typeA1SymSqCrystal` and simply connected type `A₁` LS paths.

**Main declarations**

- `TauCeti.NormalCrystal.atomicOp`, `TauCeti.NormalCrystal.atomicWordOp`
- `TauCeti.NormalCrystal.IsExtremal`, `TauCeti.NormalCrystal.IsExtremal.prod_left_of_stringSaturate`, `TauCeti.NormalCrystal.IsLowestWeightIn`, `TauCeti.NormalCrystal.lowestWeightSet`, `TauCeti.NormalCrystal.IsExtremal.eq_raiseClosure_lowestWeightSet`
- `TauCeti.LSPath.stringSaturate_crystalDemazureAtom`, `TauCeti.LSPath.crystalSetCharacter_crystalDemazureAtom_of_isReduced`, `TauCeti.LSPath.atomicOp_crystalDemazureAtom`, `TauCeti.LSPath.atomicWordOp_singleton_straight`, `TauCeti.LSPath.exists_fWord_of_mem_crystalDemazureAtom`
- `TauCeti.LSPath.IsStronglyAtomPositive`, `TauCeti.LSPath.IsWeaklyAtomPositive`
- `TauCeti.LSPath.IsExtremal.connected_induced_graph`, `TauCeti.LSPath.IsExtremal.exists_extremalPath_of_eq_raiseClosure_singleton`, `TauCeti.LSPath.IsExtremal.eq_of_eq_raiseClosure_singleton_of_crystalSetCharacter_eq`

**Literature-linked results**

- *theorem, exact match* — Atomic difference operators F̂_i(S) = F_i(S) \ S, extremal subsets, lowest-weight elements, and strong/weak Demazure atom-positivity predicates. (7 declarations; Kashiwara 1993; Littelmann 1995; Polo 1989)
- *theorem, exact match* — Disjoint decomposition of string saturation into atomic operators, extremality and weak atom-positivity of Demazure and Schubert crystal subsets, and raising-closure recovery from lowest-weight sets. (7 declarations; Kashiwara 1993; Littelmann 1995; Polo 1989)

**Sources**: [Bump & Schilling 2017](https://openalex.org/W2491288446), *Crystal Bases: Representations And Combinatorics*; [Hong & Kang 2002](https://doi.org/10.1090/gsm/042), *Introduction to Quantum Groups and Crystal Bases*; [Kashiwara 1993](https://doi.org/10.1215/s0012-7094-93-07131-1), *The crystal base and Littelmann’s refined Demazure character formula*; [Littelmann 1995](https://doi.org/10.2307/2118553), *Paths and Root Operators in Representation Theory*; [Polo 1989](https://openalex.org/W7062567512), *Variétés de Schubert et excellentes filtrations*


### Normal Crystal Structure, Connectedness, and Structural Isomorphisms on Lakshmibai–Seshadri Paths

`PaperLib.RepresentationTheory.Crystal.LSPath.Crystal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Crystal/LSPath/Crystal.lean) · 64 public theorems · 9 definitions · 996 lines

Let `P : RootPairing ι ℤ M N` be a finite reduced integral root pairing with base `b` and dominant shape `λ ∈ dominantChamber P b`. Without assuming `Module.Finite ℤ M` or root spanning, this module equips `TauCeti.LSPath P b lam` with its canonical `TauCeti.NormalCrystal` structure and proves its highest-weight generation, graph connectedness, Weyl-invariant character properties, and crystal intertwiners under central transport, path duality, and positive-integer stretching:

1. **Lattice weight, crystal operators, string lengths, and `NormalCrystal`** (`PaperLib.LSPath.wt`, `PaperLib.LSPath.crystalRaise`, `PaperLib.LSPath.crystalLower`, `PaperLib.LSPath.crystalEps`, `PaperLib.LSPath.crystalPhi`, `PaperLib.LSPath.normalCrystal`): using the injective canonical rational realization `PaperLib.LSPath.toRatPLPath` into `ℚ ⊗[ℤ] M`, every Lakshmibai–Seshadri path of dominant shape has a unique lattice weight in `M`, partial crystal operators lifting `TauCeti.PLPath.raise` and `TauCeti.PLPath.lower`, and natural string lengths satisfying all axioms of `TauCeti.NormalCrystal`, together with iterated and word bridges (`map_toRatPLPath_eIter`, `map_toRatPLPath_fIter`, `map_toRatPLPath_eWord`, `map_toRatPLPath_fWord`).
2. **Highest-weight generation, connectedness, weight cone, and Weyl-invariant character** (`PaperLib.LSPath.forall_normalCrystal_e_eq_none_iff`, `PaperLib.LSPath.exists_fWord_straight_eq_some`, `PaperLib.LSPath.exists_eWord_eq_some_straight`, `PaperLib.LSPath.connected_normalCrystal_graph`, `PaperLib.LSPath.sub_wt_mem_closure_simple_roots`, `PaperLib.LSPath.wt_eq_self_iff`, `PaperLib.LSPath.formalCharacter`, `PaperLib.LSPath.isWeylInvariant_formalCharacter`): `TauCeti.LSPath.straight lam` is the unique highest-weight element, every path is obtained from it by a lowering word (and raised back to it by a raising word), the crystal graph is connected, weights lie in `λ - ℕ Δ` with multiplicity `1` at `λ`, and the formal character in `AddMonoidAlgebra ℤ M` is Weyl-invariant.
3. **Central transport, dual crystal, and similarity crystal laws** (`PaperLib.LSPath.centralTransportCrystalIso`, `PaperLib.LSPath.dualCrystalIso`, `PaperLib.LSPath.wt_stretch`, `PaperLib.LSPath.crystalEps_stretch`, `PaperLib.LSPath.crystalPhi_stretch`, `PaperLib.LSPath.eIter_stretch`, `PaperLib.LSPath.fIter_stretch`): central transport gives a strict crystal isomorphism from the `χ`-weight twist `(normalCrystal hlam).weightTwist χ hχ` onto `normalCrystal (λ + χ)`; longest-element opposition `PaperLib.LSPath.dualEquiv` gives a strict crystal isomorphism from `(normalCrystal hlam).dual` onto `normalCrystal (-(w₀ • λ))`; and positive-integer stretching `TauCeti.LSPath.stretch n` scales weights and string lengths by `n` and intertwines `k`-fold crystal operators with `(k * n)`-fold crystal operators.
4. **Domain-authentic rank-one crystal witnesses** (`PaperLib.LSPath.normalCrystal_e_typeAOneSimplePath`, `PaperLib.LSPath.normalCrystal_e_straight_typeAOne`): on the simply connected `A₁` root datum at dominant weight `2 ω₁`, the crystal raising operator actively sends `typeAOneSimplePath` to `straight typeAOneTwoOmega` while annihilating `straight typeAOneTwoOmega`.

**Main definitions**

- `PaperLib.LSPath.wt`, `PaperLib.LSPath.crystalRaise`, `PaperLib.LSPath.crystalLower`, `PaperLib.LSPath.crystalEps`, `PaperLib.LSPath.crystalPhi`, `PaperLib.LSPath.normalCrystal`.
- `PaperLib.LSPath.formalCharacter`, `PaperLib.LSPath.centralTransportCrystalIso`, `PaperLib.LSPath.dualCrystalIso`.

**Main results**

- `PaperLib.RootPairing.add_mem_dominantChamber_of_forall_coroot_eq_zero`, `PaperLib.RootPairing.neg_smul_longestElement_mem_dominantChamber`.
- `PaperLib.LSPath.map_toRatPLPath_eIter`, `PaperLib.LSPath.map_toRatPLPath_fIter`, `PaperLib.LSPath.map_toRatPLPath_eWord`, `PaperLib.LSPath.map_toRatPLPath_fWord`.
- `PaperLib.LSPath.forall_normalCrystal_e_eq_none_iff`, `PaperLib.LSPath.exists_fWord_straight_eq_some`, `PaperLib.LSPath.exists_eWord_eq_some_straight`, `PaperLib.LSPath.connected_normalCrystal_graph`, `PaperLib.LSPath.sub_wt_mem_closure_simple_roots`, `PaperLib.LSPath.wt_eq_self_iff`.
- `PaperLib.LSPath.coeff_formalCharacter`, `PaperLib.LSPath.coeff_formalCharacter_self`, `PaperLib.LSPath.isWeylInvariant_formalCharacter`.
- `PaperLib.LSPath.wt_stretch`, `PaperLib.LSPath.crystalEps_stretch`, `PaperLib.LSPath.crystalPhi_stretch`, `PaperLib.LSPath.eIter_stretch`, `PaperLib.LSPath.fIter_stretch`.

**Literature-linked results**

- *theorem, exact match* — Equips Lakshmibai-Seshadri paths LSPath P b λ with lattice weights, crystal raising/lowering operators, string lengths, Kashiwara NormalCrystal structure, formal characters, and central-transport/duality crystal isomorphisms. (9 declarations; Littelmann 1995; Littelmann 1994; Naito & Sagaki 2007)
- *theorem, exact match* — Proves the Kashiwara normal crystal axioms on LSPath without finite-rank or root-spanning assumptions, highest-weight generation, crystal graph connectedness, Weyl invariance of the formal character, and dilation/duality intertwining. (62 declarations; Littelmann 1995; Littelmann 1994; Naito & Sagaki 2007)

**Sources**: [Hong & Kang 2002](https://doi.org/10.1090/gsm/042), *Introduction to Quantum Groups and Crystal Bases*; [Bump & Schilling 2017](https://doi.org/10.1142/9876), *Crystal Bases*; [Littelmann 1995](https://doi.org/10.2307/2118553), *Paths and Root Operators in Representation Theory*; [Littelmann 1994](https://doi.org/10.1007/bf01231564), *A Littlewood-Richardson rule for symmetrizable Kac-Moody algebras*; [Naito & Sagaki 2007](https://doi.org/10.1112/plms/pdm034), *Crystal structure on the set of Lakshmibai-Seshadri paths of an arbitrary level-zero shape*


### Demazure Subsets, String Recursion, and Character Formulas on Lakshmibai–Seshadri Paths

`PaperLib.RepresentationTheory.Crystal.LSPath.Demazure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Crystal/LSPath/Demazure.lean) · 37 public theorems · 5 definitions · 1,048 lines

Let `P : RootPairing ι ℤ M N` be a finite reduced integral root pairing with base `b` and dominant shape `λ ∈ dominantChamber P b`. Without assuming `Module.Finite ℤ M`, root spanning, or `2` invertible, this module filters `TauCeti.LSPath P b lam` by Bruhat bounds on initial minimal coset directions in `W / W_λ` and proves Littelmann's Demazure string property, Demazure recursion, Demazure character formula, and combinatorial Weyl character formula:

1. **Demazure subsets, finsets, and characters** (`PaperLib.LSPath.demazureSet`, `PaperLib.LSPath.demazureFinset`, `PaperLib.LSPath.demazureCharacter`): paths `π` with initial direction `(π.dir 0).1` Bruhat-below the minimal coset representative of `w W_λ` (equivalently Bruhat-below `w`, `PaperLib.LSPath.mem_demazureSet_iff_bruhatLE`), the canonical `Finset` carrier `PaperLib.LSPath.demazureFinset`, and their weight sum in `AddMonoidAlgebra ℤ M`.
2. **Demazure string property and recursion** (`PaperLib.LSPath.mem_demazureSet_of_e_eq_some`, `PaperLib.LSPath.dir_zero_fIter_of_e_eq_none`, `PaperLib.LSPath.demazureSet_string_dichotomy`, `PaperLib.LSPath.mem_demazureSet_of_f_eq_some_of_coroot'_nonpos`, `PaperLib.LSPath.demazureSet_simple_mul_of_coroot'_nonneg`): `eᵢ`-closure of `B_w(λ)`, constancy of `τ₀(fᵢ^k π₀)` (`k ≥ 1`) along each maximal `i`-string `S` forcing `S ∩ B_w(λ) ∈ {∅, {π₀}, S}`, `fᵢ`-closure when `⟨w λ, αᵢ^∨⟩ ≤ 0`, and `B_{sᵢ w}(λ) = {fᵢ^k π | π ∈ B_w(λ), k ≥ 0}` when `⟨w λ, αᵢ^∨⟩ ≥ 0`.
3. **Demazure and Weyl character formulas** (`PaperLib.LSPath.demazureCharacter_wordProd_eq_prod_demazureOperator`, `PaperLib.LSPath.demazureCharacter_eq_prod_demazureOperator`, `PaperLib.LSPath.weylDenominator_mul_formalCharacter`): `ch B_w(λ) = D_{i₁} ⋯ D_{iᵣ}(e^λ)` along every reduced word of `w`, and `Δ · ch B(λ) = J(e^λ) = ∑_{w ∈ W} (-1)^{ℓ(w)} e^{w · λ}`.
4. **Rank-one witnesses** (`PaperLib.LSPath.exists_mem_and_exists_notMem_demazureSet_typeAOne`): on simply connected `A₁` at `2 ω₁`, `demazureSet (2 ω₁) 1` separates `straight` from `typeAOneSimplePath`.

**Main definitions**

- `PaperLib.LSPath.demazureSet`, `PaperLib.LSPath.demazureFinset`, `PaperLib.LSPath.demazureCharacter`.

**Main results**

- `PaperLib.LSPath.mem_demazureSet_iff`, `PaperLib.LSPath.mem_demazureSet_iff_bruhatLE`, `PaperLib.LSPath.demazureSet_eq_of_smul_eq`, `PaperLib.LSPath.demazureSet_mono`, `PaperLib.LSPath.straight_mem_demazureSet`, `PaperLib.LSPath.demazureSet_one`, `PaperLib.LSPath.demazureSet_eq_univ_of_forall_isLeftDescent`, `PaperLib.LSPath.demazureSet_eq_univ_of_isLongest`, `PaperLib.LSPath.demazureSet_longestElement`.
- `PaperLib.LSPath.mem_demazureFinset_iff`, `PaperLib.LSPath.coe_demazureFinset`, `PaperLib.LSPath.demazureCharacter_eq_sum_demazureFinset`.
- `PaperLib.LSPath.coeff_demazureCharacter`, `PaperLib.LSPath.demazureCharacter_one`, `PaperLib.LSPath.demazureCharacter_eq_of_smul_eq`, `PaperLib.LSPath.demazureCharacter_eq_formalCharacter_of_demazureSet_eq_univ`, `PaperLib.LSPath.demazureCharacter_longestElement`.
- `PaperLib.LSPath.dir_zero_of_e_eq_some`, `PaperLib.LSPath.mem_demazureSet_of_e_eq_some`, `PaperLib.LSPath.mem_demazureSet_of_eIter_eq_some`, `PaperLib.LSPath.dir_zero_fIter_of_e_eq_none`, `PaperLib.LSPath.demazureSet_string_dichotomy`, `PaperLib.LSPath.mem_demazureSet_of_f_eq_some_of_coroot'_nonpos`, `PaperLib.LSPath.mem_demazureSet_of_fIter_eq_some_of_coroot'_nonpos`, `PaperLib.LSPath.demazureSet_simple_mul_of_coroot'_nonneg`.
- `PaperLib.LSPath.demazureOperator_demazureCharacter_of_coroot'_nonneg`, `PaperLib.LSPath.demazureOperator_demazureCharacter_of_coroot'_nonpos`, `PaperLib.LSPath.demazureCharacter_wordProd_eq_prod_demazureOperator`, `PaperLib.LSPath.demazureCharacter_eq_prod_demazureOperator`, `PaperLib.LSPath.weylDenominator_mul_formalCharacter_eq_dotAlternatization`, `PaperLib.LSPath.weylDenominator_mul_formalCharacter`.
- `PaperLib.LSPath.straight_mem_demazureSet_typeAOne_one`, `PaperLib.LSPath.typeAOneSimplePath_notMem_demazureSet_one`, `PaperLib.LSPath.exists_mem_and_exists_notMem_demazureSet_typeAOne`.

**Literature-linked results**

- *theorem, exact match* — Defines Demazure path subsets B_w(λ) filtered by Bruhat bounds on initial directions, finite carriers, and Demazure formal characters. (3 declarations; Littelmann 1995; Littelmann 1994)
- *theorem, exact match* — Proves Kashiwara-Littelmann string dichotomy on Demazure path sets, Demazure operator recursion for simple reflections and reduced words, and the combinatorial Demazure and Weyl character formulas. (34 declarations; Littelmann 1995; Littelmann 1994)

**Sources**: [Hong & Kang 2002](https://doi.org/10.1090/gsm/042), *Introduction to Quantum Groups and Crystal Bases*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Littelmann 1995](https://doi.org/10.2307/2118553), *Paths and Root Operators in Representation Theory*; [Littelmann 1994](https://doi.org/10.1007/bf01231564), *A Littlewood-Richardson rule for symmetrizable Kac-Moody algebras*


### Dual Lakshmibai–Seshadri Paths

`PaperLib.RepresentationTheory.Crystal.LSPath.Raise.Dual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Crystal/LSPath/Raise/Dual.lean) · 15 public theorems · 4 definitions · 380 lines

For a finite reduced integral root pairing `P : RootPairing ι ℤ M N` with base `b` and dominant shape `λ ∈ dominantChamber P b`, right multiplication of minimal coset directions by the longest Weyl element `w₀` and time reversal `t ↦ 1 - t` give an equivalence `PaperLib.LSPath.dualEquiv` between `LSPath P b lam` and `LSPath P b (-(w₀ • lam))` without assuming root spanning. This duality exchanges `TauCeti.LSPath.straight` and `PaperLib.LSPath.lowest` and realizes path reversal `PLPath.reverse` on every piecewise-linear realization (`toPLPath_dual`, `toRatPLPath_dual`).

**Main definitions**

- `PaperLib.LSPath.lowest`: the lowest straight Lakshmibai–Seshadri path along `w₀ • λ`.
- `PaperLib.LSPath.dual`: the dual Lakshmibai–Seshadri path `π*` of shape `-(w₀ • λ)`.
- `PaperLib.LSPath.dualEquiv`: Littelmann's path duality equivalence between `LSPath P b lam` and `LSPath P b (-(w₀ • lam))`.

**Main results**

- `PaperLib.LSPath.length_lowest`, `PaperLib.LSPath.dir_lowest`, `PaperLib.LSPath.time_lowest`, `PaperLib.LSPath.toPLPath_lowest`.
- `PaperLib.LSPath.length_dual`, `PaperLib.LSPath.dir_dual`, `PaperLib.LSPath.time_dual`, `PaperLib.LSPath.duration_dual`.
- `PaperLib.LSPath.dual_straight`, `PaperLib.LSPath.dual_lowest`.
- `PaperLib.LSPath.toPLPath_dual`, `PaperLib.LSPath.endpoint_toPLPath_dual`, `PaperLib.LSPath.toRatPLPath_dual`.
- `PaperLib.LSPath.dualEquiv_apply`, `PaperLib.LSPath.toRatPLPath_dualEquiv_symm`.

**Literature-linked results**

- *theorem, close match* — Defines the lowest straight-line Lakshmibai-Seshadri path, the time-reversed w_0-twisted dual path, and the duality equivalence between LSPath(λ) and LSPath(-w_0 λ). (3 declarations; Littelmann 1995)
- *theorem, close match* — Proves that Lakshmibai-Seshadri path duality exchanges straight highest and lowest paths and realizes piecewise-linear path reversal. (15 declarations; Littelmann 1995)

**Sources**: [Bump & Schilling 2017](https://doi.org/10.1142/9876), *Crystal Bases*; [Hong & Kang 2002](https://doi.org/10.1090/gsm/042), *Introduction to Quantum Groups and Crystal Bases*; [Littelmann 1995](https://doi.org/10.2307/2118553), *Paths and Root Operators in Representation Theory*


### Strict Falling Window and Raising Operator Stability on Lakshmibai–Seshadri Paths

`PaperLib.RepresentationTheory.Crystal.LSPath.Raise.Stability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Crystal/LSPath/Raise/Stability.lean) · 4 public theorems · 1 definitions · 748 lines

Let `P : RootPairing ι ℤ M N` be a finite reduced integral root pairing with base `b` and dominant shape `λ ∈ dominantChamber P b`. Whenever the simple-coroot running height along a realized Lakshmibai–Seshadri path attains a minimum `h ≤ -1`, the path crosses `h + 1` for the last time before its first minimizer along a single strictly falling piece (`PaperLib.LSPath.exists_raise_toPLPath_eq`). Reflecting that piece in the simple reflection `sᵢ` preserves the Lakshmibai–Seshadri chain conditions, without any root-spanning assumption (`PaperLib.LSPath.exists_toPLPath_eq_of_raise_eq_some`), and hence arbitrary words of lowering and raising operators preserve the class of Lakshmibai–Seshadri paths (`PaperLib.LSPath.exists_toPLPath_eq_of_lowerWord_eq_some`, `PaperLib.LSPath.exists_toPLPath_eq_of_raiseWord_eq_some`).

**Main results**

- `PaperLib.LSPath.exists_raise_toPLPath_eq`.
- `PaperLib.LSPath.exists_toPLPath_eq_of_raise_eq_some`.
- `PaperLib.LSPath.exists_toPLPath_eq_of_lowerWord_eq_some`.
- `PaperLib.LSPath.exists_toPLPath_eq_of_raiseWord_eq_some`.

**Literature-linked results**

- *theorem, exact match* — Proves that Littelmann's raising operator reflects a single strictly falling piece and stabilizes the class of Lakshmibai-Seshadri paths (along with arbitrary raising and lowering words). (4 declarations; Littelmann 1995; Littelmann 1994)

**Sources**: [Hong & Kang 2002](https://doi.org/10.1090/gsm/042), *Introduction to Quantum Groups and Crystal Bases*; [Littelmann 1995](https://doi.org/10.2307/2118553), *Paths and Root Operators in Representation Theory*; [Littelmann 1994](https://doi.org/10.1007/bf01231564), *A Littlewood-Richardson rule for symmetrizable Kac-Moody algebras*


### Capped Reflection Composition, Dilation Covariance, and Littelmann's Similarity Theorem

`PaperLib.RepresentationTheory.Crystal.LSPath.Similarity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Crystal/LSPath/Similarity.lean) · 10 public theorems · 1 definitions · 535 lines

This module proves the shifted-cap composition law for capped record reflections on piecewise-linear paths, deduces positive-integer dilation covariance for multi-step realized Lakshmibai–Seshadri root operators, and characterizes the image of the stretching map `TauCeti.LSPath.stretch`:

- **Composition of capped record reflections**: applying `TauCeti.PLPath.reflectRecords` (or `TauCeti.PLPath.cappedReflection`) with cap $c_1$ followed by shifted cap $c_2 - 2 \max(0, c_1 - \min H)$ agrees up to elementary path moves with a single capped reflection at cap $c_2$ whenever $c_1 \le c_2$ and $f(x) = 2$.
- **Littelmann's similarity theorem and stretching image**: on `TauCeti.LSPath`, stretching by $n > 0$ multiplies minimal simple-coroot heights by $n$, intertwines single-step root operators with $n$-fold root operators on realized paths (with multi-step $(k n)$-fold covariance), and has image consisting of those paths of shape $n \lambda$ whose internal breaks admit $a$-chains for $\lambda$ (equivalently, for dominant $\lambda$, whose break denominators divide `TauCeti.intervalBondGcd` for $\lambda$).

**Main results**

- `PaperLib.PLPath.normalize_reflectRecords_reflectRecords_of_le`, `PaperLib.PLPath.cappedReflection_cappedReflection_of_le`: shifted-cap composition law for successive capped record reflections on segment lists and piecewise-linear paths when `c₁ ≤ c₂`.
- `PaperLib.PLPath.raiseIter_eq_some_reverse_cappedReflection`: closed-form formula for iterated raising operators via `TauCeti.PLPath.cappedReflection`.
- `PaperLib.PLPath.map_smul_injective`: injectivity of nonzero scalar dilation on piecewise-linear paths.
- `PaperLib.LSPath.lowerIter_mul_toPLPath_stretch`, `PaperLib.LSPath.raiseIter_mul_toPLPath_stretch`: multi-step Littelmann similarity for realized stretched Lakshmibai–Seshadri paths.
- `PaperLib.LSPath.mem_range_stretch_iff`, `PaperLib.LSPath.mem_range_stretch_iff_den_dvd_intervalBondGcd`: characterizations of the image of `TauCeti.LSPath.stretch` via $a$-chains and interval bond gcds.
- `PaperLib.PLPath.exists_nontrivial_cappedReflection_composition`, `PaperLib.LSPath.exists_mem_and_exists_notMem_range_stretch`: domain-authentic nontrivial witnesses for two-step capped reflection composition on `PLPath ℚ ℚ` and positive/negative membership in the image of `TauCeti.LSPath.stretch` on the simply connected type $A_1$ root datum.

**Literature-linked results**

- *theorem, exact match* — Proves shifted-cap composition of capped record reflections on piecewise-linear paths and Littelmann's similarity theorem: n-fold path stretching intertwines e_i, f_i with e_i^n, f_i^n and characterizes the stretched image by denominator divisibility. (10 declarations; Littelmann 1996; Littelmann 1995)

**Sources**: [Bump & Schilling 2017](https://doi.org/10.1142/9876), *Crystal Bases*; [Littelmann 1996](https://doi.org/10.1006/aima.1996.0085), *A Plactic Algebra for Semisimple Lie Algebras*; [Littelmann 1995](https://doi.org/10.2307/2118553), *Paths and Root Operators in Representation Theory*


### Tensor Products, Concatenation, and Littlewood–Richardson Theory of Lakshmibai–Seshadri Paths

`PaperLib.RepresentationTheory.Crystal.LSPath.Tensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Crystal/LSPath/Tensor.lean) · 48 public theorems · 4 definitions · 946 lines

Let `P : RootPairing ι ℤ M N` be a finite reduced integral root pairing with base `b` and dominant shapes `λ, μ ∈ dominantChamber P b`. Without assuming `Module.Finite ℤ M` or root spanning, this module establishes Littelmann's concatenation realization of the Kashiwara tensor product `B(λ) ⊗ B(μ)` on `TauCeti.LSPath`, the Littlewood–Richardson highest-weight criterion via `λ`-dominant paths, formal character multiplicativity and connected-component decomposition, and the explicit rank-one `A₁` Clebsch–Gordan path decomposition:

1. **Normal crystal characters**: `formalCharacter` splits over connected components into Weyl-invariant summands in `AddMonoidAlgebra ℤ X`.
2. **Concatenation embedding and intertwining**: `PaperLib.LSPath.concatPLPath` embeds `LSPath P b lam × LSPath P b mu` injectively into `PLPath ℚ (ℚ ⊗[ℤ] M)`, realizes tensor weights and string lengths via endpoints and minimal coroot heights, and intertwines tensor crystal operators and words with `PLPath.raise`, `PLPath.lower`, `PLPath.raiseWord`, and `PLPath.lowerWord`.
3. **`λ`-dominant paths and Littlewood–Richardson generation**: `(π, η)` in `B(λ) ⊗ B(μ)` is highest-weight iff `π = straight λ` and `PaperLib.LSPath.IsWeightDominant hmu lam η` (`εᵢ(η) ≤ ⟨λ, αᵢ^∨⟩`, equivalently `(1 ⊗ λ) + η(t)` stays in the dominant chamber for all `t ∈ [0, 1]`); every `λ`-dominant path satisfies `λ + wt(η) ∈ dominantChamber P b`, and `B(λ) ⊗ B(μ)` is generated under lowering words from `(straight λ, η)` for `λ`-dominant `η`.
4. **Rank-one `A₁` Clebsch–Gordan decomposition**: on `typeASimplyConnectedRootDatum 1` at fundamental weight `ω₁`, `B(ω₁) = {straight ω₁, typeAOneLoweredOmega}`, giving the two highest-weight vertices `(straight ω₁, straight ω₁)` (weight `2 • ω₁`) and the isolated vertex `(straight ω₁, typeAOneLoweredOmega)` (weight `0`) of `B(ω₁) ⊗ B(ω₁)`.

**Main declarations**

- `PaperLib.NormalCrystal.formalCharacter_eq_sum_components`, `PaperLib.NormalCrystal.isWeylInvariant_formalCharacter_component`.
- `PaperLib.LSPath.concatPLPath`, `PaperLib.LSPath.concatPLPath_injective`, `PaperLib.LSPath.endpoint_concatPLPath`, `PaperLib.LSPath.minHeight_concatPLPath`, `PaperLib.LSPath.finalSubMinHeight_concatPLPath`, `PaperLib.LSPath.map_concatPLPath_tensor_e`, `PaperLib.LSPath.map_concatPLPath_tensor_f`, `PaperLib.LSPath.map_concatPLPath_tensor_eWord`, `PaperLib.LSPath.map_concatPLPath_tensor_fWord`.
- `PaperLib.LSPath.IsWeightDominant`, `PaperLib.LSPath.isWeightDominant_iff_forall_evalTimed`, `PaperLib.LSPath.add_wt_mem_dominantChamber_of_isWeightDominant`, `PaperLib.LSPath.forall_tensor_e_eq_none_iff`, `PaperLib.LSPath.exists_weightDominant_fWord_eq_some`, `PaperLib.LSPath.surjective_connectedComponentMk_weightDominant`, `PaperLib.LSPath.formalCharacter_mul_formalCharacter`.
- `PaperLib.LSPath.typeAOneOmega`, `PaperLib.LSPath.typeAOneLoweredOmega`, `PaperLib.LSPath.eq_straight_or_typeAOneLoweredOmega`, `PaperLib.LSPath.forall_tensor_e_eq_none_typeAOneOmega_iff`, `PaperLib.LSPath.tensor_e_isolated_typeAOneOmega`, `PaperLib.LSPath.tensor_f_isolated_typeAOneOmega`, `PaperLib.LSPath.not_isWeightDominant_stretch_typeAOneLoweredOmega`.

**Literature-linked results**

- *theorem, exact match* — Defines piecewise-linear path concatenation PaperLib.LSPath.concatPLPath and λ-dominant Lakshmibai-Seshadri paths PaperLib.LSPath.IsWeightDominant. (2 declarations; Littelmann 1994; Littelmann 1995)
- *theorem, exact match* — Proves that path concatenation intertwines Kashiwara's tensor crystal structure on B(λ) ⊗ B(μ) with piecewise-linear root operators, characterizes highest-weight tensor vertices via λ-dominant paths, and establishes the Littlewood-Richardson character decomposition. (23 declarations; Littelmann 1994; Littelmann 1995)

**Sources**: [Hong & Kang 2002](https://doi.org/10.1090/gsm/042), *Introduction to Quantum Groups and Crystal Bases*; [Bump & Schilling 2017](https://doi.org/10.1142/9876), *Crystal Bases*; [Littelmann 1994](https://doi.org/10.1007/bf01231564), *A Littlewood-Richardson rule for symmetrizable Kac-Moody algebras*; [Littelmann 1995](https://doi.org/10.2307/2118553), *Paths and Root Operators in Representation Theory*


### Crystal String Tails, Raising Closures, Levi Branching, and Tensor Demazure Properties

`PaperLib.RepresentationTheory.Crystal.LeviBranching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Crystal/LeviBranching.lean) · 64 public theorems · 4 definitions · 625 lines

For normal crystals over `P : RootDatum ι X Y` with base `b : P.Base`, this module develops `i`-string tails (`stringTail`) and string reversal, raising saturations (`stringRaiseSaturate`, `raiseClosure`), rigidity of strict morphisms and isomorphisms from a unique highest element, and Levi crystal graphs (`leviGraph`) with tensor-product Demazure string and word-saturation lemmas on `c.tensor d`, together with sharpness benchmarks on `typeA1SymSqCrystal`.

**Main declarations**

- `stringTail`, `stringReflection_stringHead`, `stringReflection_stringTail`: string tails.
- `stringRaiseSaturate`, `raiseClosure`, `stringRaiseSaturate_subset_iff`, `raiseClosure_eq_self_iff`: raising saturation and raising word closure.
- `StrictHom.eq_of_unique_highest`, `StrictIso.eq_of_unique_highest`: highest-element rigidity.
- `leviGraph`, `HasDemazureStringProp.inter_leviComponent_supp`: Levi branching.
- `hasDemazureStringProp_singleton_prod`, `f_closed_of_hasDemazureStringProp_prod`, `stringSaturate_prod_of_e_closed_of_ef_closed`, `wordSaturate_prod_of_forall_ef_closed`: tensor-product Demazure lemmas.

**Literature-linked results**

- *theorem, exact match* — Crystal i-string tail, single-root raising saturation, full raising closure, and Levi crystal graph on a subset of simple roots. (4 declarations; Kashiwara 1993; Bump & Schilling 2017; Hong & Kang 2002)
- *theorem, exact match* — Intersection stability of the Demazure string property on Levi components and Kashiwara's tensor-product Demazure saturation lemma. (5 declarations; Kashiwara 1993; Bump & Schilling 2017)

**Sources**: [Bump & Schilling 2017](https://openalex.org/W2491288446), *Crystal Bases: Representations And Combinatorics*; [Hong & Kang 2002](https://doi.org/10.1090/gsm/042), *Introduction to Quantum Groups and Crystal Bases*; [Kashiwara 1993](https://doi.org/10.1215/s0012-7094-93-07131-1), *The crystal base and Littelmann’s refined Demazure character formula*


### The Lakshmibai--Seshadri Path Crystal and Tensor-Product Multiplicities

`PaperLib.RepresentationTheory.Crystal.PathCrystal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Crystal/PathCrystal.lean) · 79 public theorems · 22 definitions · 1,185 lines

For a finite reduced root datum `P : RootDatum ι X Y` with base `b : P.Base` and dominant weight `lam : X` (`hlam : lam ∈ P.dominantChamber b`), without assuming `[P.IsRootSystem]` or `[Free ℤ Y]`, we construct Littelmann's normal crystal on `TauCeti.LSPath P b lam` via the canonical rational scalar extension `X →+ (ℚ ⊗[ℤ] X)`, establish longest-element path duality, raising stability, and straight-path generation, prove the central-transport strict crystal isomorphism, and classify highest-weight elements and multiplicities in binary tensor products of LS path crystals.

**Main definitions**

- `PaperLib.LSPath.ratWeightMap`, `PaperLib.LSPath.ratCorootForm`, `PaperLib.LSPath.toRatPLPath`: canonical rational realization of the character lattice, simple coroots, and LS paths in `ℚ ⊗[ℤ] X`.
- `PaperLib.LSPath.longestWeyl`, `PaperLib.LSPath.dualRootIndex`, `PaperLib.LSPath.dualSupportPerm`, `PaperLib.LSPath.dualPath`, `PaperLib.LSPath.dualPathEquiv`: longest Weyl element, opposition involution, and involutive LS-path duality.
- `PaperLib.LSPath.crystal`, `PaperLib.LSPath.centralTransportIso`: the normal LS path crystal and its central-transport strict isomorphism.
- `PaperLib.LSPath.IsCrystalWeightDominant`, `PaperLib.LSPath.highestWeightTensorEquiv`: `lam`-dominant LS paths and tensor-product multiplicity bijection.
- `PaperLib.LSPath.typeA1HalfPath`, `PaperLib.LSPath.typeAOneSimpleNode`, `PaperLib.LSPath.typeAOneTwoOmega`, `PaperLib.LSPath.typeAOneSimplePath`: rank-one simply connected type `A₁` witness paths.

**Main results**

- `PaperLib.LSPath.ratWeightMap_injective`, `PaperLib.LSPath.ratCorootForm_tmul`, `PaperLib.LSPath.ratCorootForm_apply_ratWeightMap`, `PaperLib.LSPath.ratCorootForm_apply_root`, `PaperLib.LSPath.pairwise_not_sameRay_ratWeightMap_orbit`, `PaperLib.LSPath.toRatPLPath_straight`, `PaperLib.LSPath.toRatPLPath_injective`, `PaperLib.LSPath.toRatPLPath_inj`, `PaperLib.LSPath.toPLPath_ratWeightMap_injective`: injectivity of the canonical rational realization and ray-disjointness of Weyl orbits.
- `PaperLib.LSPath.isLongest_longestWeyl`, `PaperLib.LSPath.neg_longestWeyl_smul_mem_dominantChamber`, `PaperLib.LSPath.toPLPath_dualPath`, `PaperLib.LSPath.existsUnique_toPLPath_eq_of_raise_eq_some`, `PaperLib.LSPath.exists_toPLPath_ratWeightMap_eq_of_raise_eq_some`, `PaperLib.LSPath.exists_lowerWord_straight_eq_some`: longest-element path duality, raising stability, and straight-path generation.
- `PaperLib.LSPath.isWeylInvariant_formalCharacter_crystal`, `PaperLib.LSPath.forall_crystal_e_eq_none_iff`, `PaperLib.LSPath.isHighestWeight_crystal_iff`, `PaperLib.LSPath.crystal_wt_straight`, `PaperLib.LSPath.exists_crystal_fWord_straight_eq_some`, `PaperLib.LSPath.connected_crystal_graph`: normal-crystal structure, highest-weight uniqueness, connectedness, and Weyl-invariant character.
- `PaperLib.LSPath.isHighestWeight_tensor_crystal_iff`, `PaperLib.LSPath.forall_tensor_crystal_e_eq_none_iff`, `PaperLib.LSPath.add_crystal_wt_mem_dominantChamber`, `PaperLib.LSPath.formalCharacter_tensor_crystal`: tensor-product highest-weight classification and formal character multiplicativity.
- `PaperLib.LSPath.typeA1_two_mem_dominantChamber`, `PaperLib.LSPath.nontrivial_typeA1_two`, `PaperLib.LSPath.typeAOneTwoOmega_mem_dominantChamber`, `PaperLib.LSPath.raise_toRatPLPath_typeAOneSimplePath`, `PaperLib.LSPath.raise_toRatPLPath_straight_typeAOne`: rank-one simply connected type `A₁` non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Canonical rational weight map, base-changed coroot forms, piecewise-linear realization of LS paths, longest Weyl group element, Littelmann dual path involution, normal crystal structure on LS paths, path-dominance predicate, and highest-weight tensor product parametrization. (9 declarations; Littelmann 1994; Littelmann 1995; Naito & Sagaki 2007)
- *theorem, exact match* — Injectivity of the canonical rational weight map without finite-rank assumptions, ray-disjointness of Weyl orbits, faithfulness of the rational piecewise-linear realization of LS paths, path-dominance criterion for tensor highest-weight elements, and the Littlewood-Richardson tensor-product character decomposition. (16 declarations; Littelmann 1994; Littelmann 1995)

**Sources**: [Bump & Schilling 2017](https://openalex.org/W2491288446), *Crystal Bases: Representations And Combinatorics*; [Hong & Kang 2002](https://doi.org/10.1090/gsm/042), *Introduction to Quantum Groups and Crystal Bases*; [Littelmann 1994](https://doi.org/10.1007/bf01231564), *A Littlewood-Richardson rule for symmetrizable Kac-Moody algebras*; [Littelmann 1995](https://doi.org/10.2307/2118553), *Paths and Root Operators in Representation Theory*; [Naito & Sagaki 2007](https://doi.org/10.1112/plms/pdm034), *Crystal structure on the set of Lakshmibai-Seshadri paths of an arbitrary level-zero shape*


### Demazure Subcrystals of Lakshmibai--Seshadri Paths and the Weyl Character Formula

`PaperLib.RepresentationTheory.Crystal.PathDemazure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Crystal/PathDemazure.lean) · 18 public theorems · 1 definitions · 481 lines

For a finite reduced root datum `P : RootDatum ι X Y` with base `b : P.Base`, Weyl group `P.weylGroup`, and dominant weight `lam : X` (`hlam : lam ∈ P.dominantChamber b`), this module constructs Littelmann's Demazure subsets `crystalDemazureSet lam w` of `TauCeti.LSPath P b lam` by filtering LS paths by the parabolic Bruhat order on their initial minimal coset direction, proves the initial-direction `i`-string dichotomy and Kashiwara's Demazure `i`-string property `NormalCrystal.HasDemazureStringProp`, identifies `NormalCrystal.stringSaturate` and `NormalCrystal.wordSaturate` with `0`-Hecke Demazure multiplication on `P.weylGroup`, and deduces both Littelmann's refined Demazure character formula and the Weyl character formula for `(crystal hlam).formalCharacter` from `PaperLib.RepresentationTheory.Crystal.Demazure`.

**Main declarations**

- `TauCeti.LSPath.crystalDemazureSet`: Demazure subset of `LSPath P b lam` at `w : P.weylGroup`, with `TauCeti.LSPath.mem_crystalDemazureSet_iff`, `TauCeti.LSPath.crystalDemazureSet_mono`, `TauCeti.LSPath.crystalDemazureSet_one`, and `TauCeti.LSPath.demazureSet_longestWeyl`.
- `TauCeti.LSPath.dir_zero_fIter_dichotomy`: dichotomy for the initial minimal coset direction `(π.dir 0).1` along any lowering `i`-string in `crystal hlam`.
- `TauCeti.LSPath.hasDemazureStringProp_demazureSet`, `TauCeti.LSPath.stringSaturate_demazureSet_of_isLeftDescent`, `TauCeti.LSPath.stringSaturate_demazureSet_of_not_isLeftDescent`, `TauCeti.LSPath.wordSaturate_singleton_straight`: Demazure `i`-string property and lowering saturation recursion of `crystalDemazureSet lam w` via `0`-Hecke Demazure products.
- `TauCeti.LSPath.setCharacter_demazureSet_demazureProd`, `TauCeti.LSPath.setCharacter_demazureSet_of_isReduced`, `TauCeti.LSPath.formalCharacter_crystal_eq_prod_demazureOperator`, `TauCeti.LSPath.weylDenominator_mul_formalCharacter_crystal_eq_dotAlternatization`, `TauCeti.LSPath.weylDenominator_mul_formalCharacter_crystal`: Littelmann's refined Demazure character formula and Weyl character formula for `crystal hlam`.
- `TauCeti.LSPath.demazureSet_witness_typeA1`: rank-one simply connected type `A₁` non-vacuity witness separating `straight` and `typeA1HalfPath`.

**Literature-linked results**

- *theorem, exact match* — Demazure subset B_w(λ) of Lakshmibai-Seshadri paths of shape λ with initial direction ≤ w in parabolic Bruhat order. (1 declaration; Littelmann 1995; Kashiwara 1993)
- *theorem, exact match* — Demazure string property for B_w(λ), inductive generation via F_{i_1}⋯F_{i_k}{π_λ}, Littelmann's Demazure character formula for reduced words, and the Weyl character formula. (6 declarations; Littelmann 1995; Kashiwara 1993)

**Sources**: [Bump & Schilling 2017](https://openalex.org/W2491288446), *Crystal Bases: Representations And Combinatorics*; [Hong & Kang 2002](https://doi.org/10.1090/gsm/042), *Introduction to Quantum Groups and Crystal Bases*; [Littelmann 1995](https://doi.org/10.2307/2118553), *Paths and Root Operators in Representation Theory*; [Kashiwara 1993](https://doi.org/10.1215/s0012-7094-93-07131-1), *The crystal base and Littelmann’s refined Demazure character formula*


### Crystal Similarity Embeddings for Lakshmibai--Seshadri Paths and String Cones

`PaperLib.RepresentationTheory.Crystal.PathSimilarity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Crystal/PathSimilarity.lean) · 18 public theorems · 2 definitions · 723 lines

For any two finite reduced root data `P₁ : RootDatum ι₁ X₁ Y₁` (base `b₁`) and `P₂ : RootDatum ι₂ X₂ Y₂` (base `b₂`) linked by a simple-root index map `σ : b₁.support → b₂.support`, positive integer scaling factors `d : b₁.support → ℕ`, and a `ℤ`-linear map `θ : X₁ →ₗ[ℤ] X₂` satisfying `θ (P₁.root i) = (d i : ℤ) • P₂.root (σ i)` and `P₂.coroot' (σ i) (θ x) = (d i : ℤ) * P₁.coroot' i x`, this module constructs Kashiwara's crystal similarity embedding on Lakshmibai--Seshadri path crystals and proves the induced diagonal inclusion of real string cones:

1. **Linear-map covariance for iterated root operators (`PaperLib.PLPath.lowerIter_map`, `PaperLib.PLPath.raiseIter_map`)**: `PLPath.lowerIter` and `PLPath.raiseIter` commute with linear maps intertwining the coroot functional and root vector.
2. **Iterated crystal operator realizations (`PaperLib.LSPath.map_toPLPath_crystal_fIter`, `PaperLib.LSPath.map_toPLPath_crystal_eIter`)**: compatibility of `(crystal hlam).fIter` and `(crystal hlam).eIter` with `PLPath.lowerIter` and `PLPath.raiseIter`.
3. **LS-path crystal similarity embedding (`PaperLib.LSPath.similarityPath`, `toPLPath_similarityPath`, `similarityPath_straight`, `crystal_fIter_similarityPath`, `crystal_eIter_similarityPath`, `crystal_ε_similarityPath`, `crystal_φ_similarityPath`, `crystal_stringHead_similarityPath`, `crystal_stringHeadWord_similarityPath`, `crystal_stringCoord_similarityPath`)**: every LS path `π : LSPath P₁ b₁ η` maps canonically to a unique LS path of shape `θ η` whose piecewise-linear realization is the `θ ⊗ ℚ`-image of `π.toPLPath`, scaling `ε`, `φ`, iterated crystal operators, and string coordinates by `d`.
4. **String-cone transport (`PaperLib.DemazureString.scaled_mem_stringCoordinateSet_of_similarity`, `PaperLib.DemazureString.scaled_image_stringCone_subset_of_similarity`)** and a rank-one `A₁` non-vacuity witness (`PaperLib.DemazureString.similarityPath_witness_typeA1`).

**Main definitions**

- `PaperLib.LSPath.similarityPath`: canonical crystal similarity map `LSPath P₁ b₁ η → LSPath P₂ b₂ (θ η)` induced by a root-datum similarity `(σ, d, θ)`.

**Main results**

- `PaperLib.PLPath.lowerIter_map`, `PaperLib.PLPath.raiseIter_map`: linear-map covariance of iterated piecewise-linear root operators.
- `PaperLib.LSPath.map_toPLPath_crystal_fIter`, `PaperLib.LSPath.map_toPLPath_crystal_eIter`: realization of iterated crystal operators on LS paths.
- `PaperLib.LSPath.toPLPath_similarityPath`, `PaperLib.LSPath.crystal_fIter_similarityPath`, `PaperLib.LSPath.crystal_eIter_similarityPath`, `PaperLib.LSPath.crystal_ε_similarityPath`, `PaperLib.LSPath.crystal_φ_similarityPath`, `PaperLib.LSPath.crystal_stringHead_similarityPath`, `PaperLib.LSPath.crystal_stringHeadWord_similarityPath`, `PaperLib.LSPath.crystal_stringCoord_similarityPath`: crystal similarity and string-coordinate scaling for LS paths.
- `PaperLib.DemazureString.scaled_mem_stringCoordinateSet_of_similarity`, `PaperLib.DemazureString.scaled_image_stringCone_subset_of_similarity`: general string-cone inclusion under a root-datum similarity map.
- `PaperLib.DemazureString.similarityPath_witness_typeA1`: non-vacuity witness on simply connected type `A₁` with factor `2`.

**Literature-linked results**

- *theorem, exact match* — Scaled Lakshmibai-Seshadri path image under a root-datum similarity embedding θ(α_i) = d_i β_{σ(i)}. (1 declaration; Kashiwara 1996; Cho, Fujita & Lee 2025)
- *theorem, exact match* — Kashiwara's similarity equivariance of crystal operators e_i^{d_i}, f_i^{d_i}, ε_i, φ_i on LS paths, string-coordinate rescaling, and inclusion of scaled string cones. (7 declarations; Kashiwara 1996; Cho, Fujita & Lee 2025)

**Sources**: [Bump & Schilling 2017](https://openalex.org/W2491288446), *Crystal Bases: Representations And Combinatorics*; [Hong & Kang 2002](https://doi.org/10.1090/gsm/042), *Introduction to Quantum Groups and Crystal Bases*; [Kashiwara 1996](https://doi.org/10.1090/conm/194/02393), *Similarity of crystal bases*; [Cho, Fujita & Lee 2025](https://doi.org/10.1016/j.ejc.2025.104126), *On combinatorics of string polytopes in types B and C*


### Standard Vector Crystal of `GL_{n+1}` and Robinson--Schensted Crystal Equivariance

`PaperLib.RepresentationTheory.Crystal.RowInsertion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Crystal/RowInsertion.lean) · 38 public theorems · 7 definitions · 1,004 lines

Over `(diagonalRootDatum (n + 1), diagonalRootBase n)` of `GL_{n+1}`, this module defines the standard vector crystal `B_{n+1}` on `Fin (n + 1)` together with `[Nontrivial]` rank-one `GL₂` witnesses on `Fin 2`, proves single-row Schensted bumping equivariance on `B_{n+1}*`, and establishes Robinson--Schensted row-insertion crystal commutation and recording-word invariance.

**Main declarations**

- `TauCeti.GeneralLinear.diagonalSimpleNode`, `TauCeti.GeneralLinear.diagonalSimpleSupportEquiv`, `TauCeti.GeneralLinear.standardCrystal`, `TauCeti.GeneralLinear.exponentToDiagonalWeight`, `TauCeti.GeneralLinear.isHighestWeight_standardCrystal_zero`, `TauCeti.GeneralLinear.not_isHighestWeight_standardCrystal_one`.
- `TauCeti.standardCrystal_wordCrystal_ε_reverse_of_sortedLE`, `TauCeti.standardCrystal_wordCrystal_φ_reverse_of_sortedLE`, `TauCeti.exists_sortedLE_of_standardCrystal_wordCrystal_e_reverse`, `TauCeti.standardCrystal_wordCrystal_ε_rowBump`, `TauCeti.standardCrystal_wordCrystal_φ_rowBump`, `TauCeti.standardCrystal_wordCrystal_e_rowBump_isSome_iff`, `TauCeti.standardCrystal_wordCrystal_e_rowBump`.
- `TauCeti.rowsReadingWord`, `TauCeti.standardCrystal_wordCrystal_ε_φ_rowInsert`, `TauCeti.standardCrystal_wordCrystal_e_rowInsert`, `TauCeti.robinsonSchensted_fst_reverse_rowsReadingWord`, `TauCeti.robinsonSchensted_fst_map_length_eq_of_snd_eq`, `TauCeti.standardCrystal_wordCrystal_ε_φ_robinsonSchensted`, `TauCeti.standardCrystal_wordCrystal_e_robinsonSchensted`, `TauCeti.standardCrystal_wordCrystal_e_robinsonSchensted_eq_none_iff`, `TauCeti.standardCrystal_wordCrystal_f_robinsonSchensted`, `TauCeti.standardCrystal_wordCrystal_f_robinsonSchensted_eq_none_iff`.

**Literature-linked results**

- *theorem, exact match* — Standard GL_{n+1} vector crystal on Fin (n + 1), diagonal weight conversion, and top-to-bottom right-to-left tableau row reading word. (3 declarations; Kashiwara & Nakashima 1994; Bump & Schilling 2017; Fulton 1997)
- *theorem, exact match* — Commutation of Kashiwara crystal operators e_i, f_i, ε_i, φ_i with Schensted row insertion and the Robinson-Schensted P-tableau correspondence. (5 declarations; Schensted 1961; Knuth 1970; Kashiwara & Nakashima 1994; Bump & Schilling 2017)

**Sources**: [Bump & Schilling 2017](https://openalex.org/W2491288446), *Crystal Bases: Representations And Combinatorics*; [Fulton 1997](https://openalex.org/W1553824818), *Young Tableaux: With Applications to Representation Theory and Geometry*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Kashiwara & Nakashima 1994](https://doi.org/10.1006/jabr.1994.1114), *Crystal Graphs for Representations of the q-Analogue of Classical Lie Algebras*; [Schensted 1961](https://doi.org/10.4153/cjm-1961-015-3), *Longest Increasing and Decreasing Subsequences*; [Knuth 1970](https://doi.org/10.2140/pjm.1970.34.709), *Permutations, matrices, and generalized Young tableaux*


### Extremal Lakshmibai--Seshadri Paths, Crystal Demazure Atoms, and Polo's Conjecture

`PaperLib.RepresentationTheory.Crystal.Schubert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Crystal/Schubert.lean) · 65 public theorems · 10 definitions · 794 lines

For a finite reduced root datum `P : RootDatum ι X Y` with base `b : P.Base` and dominant weight `lam : X` (`hlam : lam ∈ P.dominantChamber b`), this module develops intrinsic subset formal characters `crystalSetCharacter` without external `Fintype` or `DecidableEq` binders, constructs extremal LS paths `extremalPath lam w` and proves multiplicity-one uniqueness of extremal weights in `crystal hlam`, introduces the right key map `rightKey` and crystal Demazure atoms `crystalDemazureAtom lam w`, and formulates Schubert crystal subsets `schubertCrystalSet`, Schubert characters `schubertCharacter`, and Polo's Conjecture `PoloCharacterConjecture` together with its unconditional `(1, 1)` base case and conditional Demazure-atom positivity consequence.

**Main declarations**

- `TauCeti.LSPath.crystalSetCharacter`, `TauCeti.LSPath.eq_of_subset_of_crystalSetCharacter_eq`, `TauCeti.LSPath.crystalSetCharacter_stringSaturate`, `TauCeti.LSPath.crystalSetCharacter_demazureSet_of_isReduced`: intrinsic subset formal characters.
- `TauCeti.LSPath.extremalPath`, `TauCeti.LSPath.crystal_wt_eq_smul_iff`, `TauCeti.LSPath.stringReflection_extremalPath`: extremal LS paths and multiplicity-one uniqueness.
- `TauCeti.LSPath.rightKey`, `TauCeti.LSPath.crystalDemazureSet_subset_iff_bruhatLE`, `TauCeti.LSPath.crystalDemazureAtom`, `TauCeti.LSPath.crystalDemazureSet_eq_biUnion_crystalDemazureAtom`: right keys and Demazure atoms.
- `TauCeti.LSPath.IsLowerBruhatIdeal`, `TauCeti.LSPath.lowerBruhatClosure`, `TauCeti.LSPath.schubertCrystalSet`, `TauCeti.LSPath.schubertCharacter`, `TauCeti.LSPath.PoloCharacterConjecture`, `TauCeti.LSPath.demazureCharacter_mul_one_one`, `TauCeti.LSPath.poloCharacterConjecture_imp_atom_positive`: Schubert crystals and Polo's Conjecture.

**Literature-linked results**

- *theorem, exact match* — Intrinsic subset formal characters, extremal LS paths, Lascoux-Schützenberger right keys, crystal Demazure atoms, lower Bruhat ideals, and Schubert crystal subsets/characters. (7 declarations; Littelmann 1995; Polo 1989; Bump & Schilling 2017)
- *theorem, close match* — Polo's conjecture asserting that products of Demazure characters (or Schubert filtration characters) expand nonnegatively in Demazure characters / crystal Demazure atoms. (1 declaration; Polo 1989)
- *theorem, exact match* — Demazure string property for Schubert crystal subsets, disjoint decomposition into crystal Demazure atoms, character sum formula, and implication from Polo's conjecture to atom-positivity. (4 declarations; Littelmann 1995; Polo 1989)

**Sources**: [Bump & Schilling 2017](https://openalex.org/W2491288446), *Crystal Bases: Representations And Combinatorics*; [Hong & Kang 2002](https://doi.org/10.1090/gsm/042), *Introduction to Quantum Groups and Crystal Bases*; [Littelmann 1995](https://doi.org/10.2307/2118553), *Paths and Root Operators in Representation Theory*; [Polo 1989](https://openalex.org/W7062567512), *Variétés de Schubert et excellentes filtrations*


### Type B/C Similarity for String Cones, String Polytopes, and Demazure String Polytopes

`PaperLib.RepresentationTheory.Crystal.StringConeSimilarity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Crystal/StringConeSimilarity.lean) · 43 public theorems · 16 definitions · 1,465 lines

For every rank `m : ℕ` and Bourbaki-indexed word `ω : List (Fin m)`, this module formalizes the type `B_m` / `C_m` similarity rescaling of string coordinates due to Kashiwara (1996, *Contemp. Math.* 194, 177--186) and Cho--Fujita--Lee (2025, *European J. Combin.* 126, 104126, Theorem 3.2), together with its extension to highest-weight regions, string polytopes, and Demazure string polytopes:

1. **Simple supports, word casts, and B/C similarity maps (`DemazureString.typeBSimpleSupport`, `typeCSimpleSupport`, `typeBWord`, `typeCWord`, `typeBWordCast`, `typeCWordCast`, `typeBToCWordEquiv`, `bcSimilarityFactor`, `bcSimilarityMap`, `bcSimilarityWordEquiv`, `bcSimilarityWeight`)**: Bourbaki simple-root words in the pinned simply connected root data of types `B_m` and `C_m`, coordinate identification maps, the similarity factors `d_i = 2` for `i + 1 < m` and `d_{m-1} = 1`, the diagonal linear equivalence `x_k ↦ d_{ω_k} x_k`, and the corresponding dominant-weight scaling `η_i ↦ d_i η_i`.
2. **Cartan rescaling and highest-weight regions (`DemazureString.cartan_typeC_eq_similarity_mul_typeB`, `bcSimilarityWordEquiv_image_highestWeightRegion`)**: showing that `a^C_{ij} d_j = d_i a^B_{ij}` and hence that `bcSimilarityWordEquiv m ω` carries the type `B_m` highest-weight region at `η` onto the type `C_m` highest-weight region at `bcSimilarityWeight m η`.
3. **String-cone similarity theorem (`DemazureString.bcSimilarityWordEquiv_image_stringCone`, `DemazureString.cfl25_stringCone_similarity_typeBC`) and polytope corollaries (`bcSimilarityWordEquiv_image_stringPolytope`, `bcSimilarityWordEquiv_image_demazureStringPolytope`, `bcSimilarityMap_image_demazureStringPolytope`)**: unconditional proof of the Cho--Fujita--Lee / Kashiwara `B_m`/`C_m` string-cone similarity theorem via paired LS-path crystal similarity embeddings (`B_m → C_m` with `d_i` and `C_m → B_m` with `e_i = 2 / d_i`), together with its consequences for string polytopes and Demazure string polytopes.
4. **Rank-one direct verification and rank-two sharpness (`DemazureString.cfl25_stringCone_similarity_rankOne`, `cfl25_stringCone_similarity_sharpness_rankTwo`)**: verifying the similarity identity in rank `1` directly and proving in rank `2` along `ω = [0, 1, 0, 1]` that the unscaled coordinate map fails to send the `B₂` string cone onto the `C₂` string cone.

**Main declarations**

- `DemazureString.typeBSimpleSupport`, `DemazureString.typeCSimpleSupport`, `DemazureString.typeBWord`, `DemazureString.typeCWord`: Bourbaki simple-root words in types `B_m` and `C_m`.
- `DemazureString.typeBWordCast`, `DemazureString.typeCWordCast`, `DemazureString.typeBToCWordEquiv`: coordinate linear equivalences between `Fin ω.length → ℝ` and `typeBWord` / `typeCWord` spaces.
- `DemazureString.bcSimilarityFactor`, `DemazureString.bcSimilarityMap`, `DemazureString.bcSimilarityWordEquiv`, `DemazureString.bcSimilarityWeight`: the `B/C` similarity scaling factors, linear equivalences, and weight-lattice homomorphism.
- `DemazureString.cartan_typeC_eq_similarity_mul_typeB`, `DemazureString.bcSimilarityWordEquiv_image_highestWeightRegion`: Cartan similarity identity and highest-weight region transport.
- `DemazureString.bcSimilarityWordEquiv_image_stringCone`, `DemazureString.cfl25_stringCone_similarity_typeBC`: Cho--Fujita--Lee / Kashiwara `B/C` string-cone similarity theorem (general word version and reduced-longest-word specialization).
- `DemazureString.bcSimilarityWordEquiv_image_stringPolytope`, `DemazureString.bcSimilarityWordEquiv_image_demazureStringPolytope`, `DemazureString.bcSimilarityMap_image_demazureStringPolytope`: transport of string polytopes and Demazure string polytopes.
- `DemazureString.cfl25_stringCone_similarity_rankOne`, `DemazureString.cfl25_stringCone_similarity_sharpness_rankTwo`: rank-one direct verification and rank-two sharpness counterexample.

**Literature-linked results**

- *theorem, exact match* — Type B_m / C_m Bourbaki word identification, Kashiwara similarity scaling factors (2 on the long/short end root, 1 elsewhere), diagonal coordinate rescaling, and weight transfer. (5 declarations; Kashiwara 1996; Cho, Fujita & Lee 2025)
- *theorem, exact match* — Cho-Fujita-Lee type B/C similarity theorem identifying rescaled type-B string cones, highest-weight regions, string polytopes, and Demazure string polytopes with their type-C counterparts. (6 declarations; Kashiwara 1996; Cho, Fujita & Lee 2025)

**Sources**: [Bump & Schilling 2017](https://openalex.org/W2491288446), *Crystal Bases: Representations And Combinatorics*; [Hong & Kang 2002](https://doi.org/10.1090/gsm/042), *Introduction to Quantum Groups and Crystal Bases*; [Kashiwara 1996](https://doi.org/10.1090/conm/194/02393), *Similarity of crystal bases*; [Cho, Fujita & Lee 2025](https://doi.org/10.1016/j.ejc.2025.104126), *On combinatorics of string polytopes in types B and C*


### Symplectic Demazure Word and FFLV Coordinate Correspondence

`PaperLib.RepresentationTheory.Crystal.SymplecticDemazureWord` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Crystal/SymplecticDemazureWord.lean) · 10 public theorems · 5 definitions · 432 lines

Combinatorial definition and coordinate identification for the Cleusters--Fourier--Lerner Demazure word `w_n = τ_{2n-1} ⋯ τ_{n+1} σ_n ⋯ σ_1` in 0-based Bourbaki indices `Fin (2 * n - 1)`:

1. **Block decomposition (`DemazureString.cflTauWord`, `DemazureString.cflSigmaWord`, `DemazureString.cflDemazureWord`)**: upper block `τ` of length `(n - 1) * n / 2`, lower block `σ` of length `n * (n + 1) / 2`, and total length `n ^ 2` (`length_cflDemazureWord`).
2. **FFLV-to-string coordinate matching (`DemazureString.cflDemazureWord_getElem_fflvCoordEquiv`, `DemazureString.bcSimilarityFactor_cflDemazureWord_eq_one_iff`)**: under the column-descending, row-ascending bijection `LatticePolytope.fflvCoordEquiv n`, the `k`-th letter of `cflDemazureWord n` is simple reflection `row + col`, and its `B/C` similarity factor equals `1` precisely on the short diagonal `c.isShortDiag`.
3. **Coordinate and vector-space equivalences (`DemazureString.cflWordIdxEquiv`, `DemazureString.cflWordSpaceEquiv`)**: linear identification between `FFLVIdx n → ℝ` and `Fin (cflDemazureWord n).length → ℝ`.

**Main declarations**

- `DemazureString.cflTauWord`, `DemazureString.cflSigmaWord`, `DemazureString.cflDemazureWord`, `DemazureString.cflDemazureWord_def`: the Bourbaki-indexed Demazure word `w_n` and its two blocks.
- `DemazureString.length_cflTauWord`, `DemazureString.length_cflSigmaWord`, `DemazureString.length_cflDemazureWord`: exact length identities.
- `DemazureString.cflDemazureWord_getElem_fflvCoordEquiv`, `DemazureString.bcSimilarityFactor_cflDemazureWord_eq_one_iff`: letter identification and short diagonal similarity criterion.
- `DemazureString.cflWordIdxEquiv`, `DemazureString.cflWordIdxEquiv_apply`, `DemazureString.cflWordIdxEquiv_symm_fflvCoordEquiv`, `DemazureString.cflWordSpaceEquiv`, `DemazureString.cflWordSpaceEquiv_apply`, `DemazureString.cflWordSpaceEquiv_symm_apply`: coordinate equivalences.

**Literature-linked results**

- *theorem, exact match* — Upper τ-block, lower σ-block, concatenated symplectic Demazure word w_n = τ_{2n-1}⋯τ_{n+1} σ_n⋯σ_1, and coordinate bijection with symplectic FFLV indices. (5 declarations; Cleusters, Fourier & Lerner 2024; Cho, Fujita & Lee 2025)
- *theorem, exact match* — Exact word lengths (total n^2), entrywise identification under the FFLV coordinate bijection, and characterization of indices with unit B/C similarity factor. (5 declarations; Cleusters, Fourier & Lerner 2024; Cho, Fujita & Lee 2025)

**Sources**: [Bump & Schilling 2017](https://openalex.org/W2491288446), *Crystal Bases: Representations And Combinatorics*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Cleusters, Fourier & Lerner 2024](https://doi.org/10.18154/rwth-conv-253440), *FFLV polytopes are string polytopes*; [Cho, Fujita & Lee 2025](https://doi.org/10.1016/j.ejc.2025.104126), *On combinatorics of string polytopes in types B and C*


### Symplectic FFLV-to-Demazure-String Affine Maps and Weight Lifts

`PaperLib.RepresentationTheory.Crystal.SymplecticStringPolytope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Crystal/SymplecticStringPolytope.lean) · 24 public theorems · 6 definitions · 474 lines

Unimodular affine maps, additive translation vectors, and odd-indexed weight lifts associated with the Cleusters--Fourier--Lerner correspondence between symplectic FFLV coordinates and Demazure string coordinates:

1. **Unimodular linear matrix (`PaperLib.DemazureString.cflLinearMatrix`, `PaperLib.DemazureString.cflLinearGL`)**: explicit upper-triangular integer matrix `X_n ∈ GL(FFLVIdx n, ℤ)` with entries in `{0, -1, -2}`, diagonal `-1`, and determinant `(-1) ^ (n ^ 2)`.
2. **Additive translation vectors (`PaperLib.DemazureString.cflFundamentalTranslation`, `PaperLib.DemazureString.cflTranslation`)**: fundamental translation vectors `t_{n,ω_i}` and their additive extension `t_{n,μ}` to weight lattices.
3. **Odd-indexed weight lift (`PaperLib.DemazureString.cflLiftWeight`)**: dominant-chamber-preserving weight lift `ω_i ↦ ω_{2i}` into simply connected types `B_{2n-1}` and `C_{2n-1}`, compatible with the type `B/C` similarity scaling `bcSimilarityWeight`.
4. **Unimodular affine equivalence (`PaperLib.DemazureString.cflAffineEquiv`)**: explicit unimodular affine equivalence `T_{n,μ}(x) = X_n x + t_{n,μ}` on `FFLVIdx n → ℝ`, together with an internal rank-two witness verification of the reduced Demazure word, determinant, weight lift, similarity scaling, and affine evaluation.

**Main definitions**

- `PaperLib.DemazureString.cflLinearMatrix`, `PaperLib.DemazureString.cflLinearGL`: the unimodular upper-triangular integer matrix `X_n` and its element in `GL(FFLVIdx n, ℤ)`.
- `PaperLib.DemazureString.cflFundamentalTranslation`, `PaperLib.DemazureString.cflTranslation`: fundamental translation vectors `t_{n, ω_i}` and their additive extension `t_{n, μ}`.
- `PaperLib.DemazureString.cflLiftWeight`: odd-indexed dominant weight lift `ω_i ↦ ω_{2i}` from `Fin n → ℤ` to `Fin (2 * n - 1) → ℤ`.
- `PaperLib.DemazureString.cflAffineEquiv`: unimodular affine equivalence `T_{n, μ}(x) = X_n x + t_{n, μ}`.

**Main results**

- `PaperLib.DemazureString.cflLinearMatrix_apply`, `PaperLib.DemazureString.cflLinearMatrix_entry_range`, `PaperLib.DemazureString.cflLinearMatrix_shortDiag_col`, `PaperLib.DemazureString.cflLinearMatrix_not_isShortDiag_col`, `PaperLib.DemazureString.cflLinearMatrix_diag`, `PaperLib.DemazureString.isUpperTriangular_cflLinearMatrix`, `PaperLib.DemazureString.det_cflLinearMatrix`, `PaperLib.DemazureString.det_cflLinearMatrix_abs_one`, `PaperLib.DemazureString.coe_cflLinearGL`: complete entry evaluation, entry bounds, short-diagonal and off-short-diagonal columns, upper triangularity, and determinant `(-1) ^ (n ^ 2)` of `X_n`.
- `PaperLib.DemazureString.cflFundamentalTranslation_def`, `PaperLib.DemazureString.cflFundamentalTranslation_last`, `PaperLib.DemazureString.cflTranslation_apply`, `PaperLib.DemazureString.cflTranslation_single`: characterization and last-fundamental-weight values of `t_{n, μ}`.
- `PaperLib.DemazureString.cflLiftWeight_even`, `PaperLib.DemazureString.cflLiftWeight_odd`, `PaperLib.DemazureString.cflLiftWeight_mem_typeBDominantChamber`, `PaperLib.DemazureString.cflLiftWeight_mem_typeCDominantChamber`, `PaperLib.DemazureString.bcSimilarityWeight_cflLiftWeight`: coordinate evaluation, dominant-chamber membership in types `B_{2n-1}` and `C_{2n-1}`, and type `B/C` similarity compatibility of `cflLiftWeight`.
- `PaperLib.DemazureString.cflAffineEquiv_def`, `PaperLib.DemazureString.cflAffineEquiv_apply`, `PaperLib.DemazureString.cflAffineEquiv_symm_apply`, `PaperLib.DemazureString.cflAffineEquiv_intCast`, `PaperLib.DemazureString.isUnimodularAffineEquiv_cflAffineEquiv`, `PaperLib.DemazureString.cflAffineEquiv_add_apply`: evaluation, inverse, integer-point action, unimodularity, and additivity of `T_{n, μ}`.

**Literature-linked results**

- *theorem, exact match* — Upper-triangular unimodular integer matrix, fundamental weight translation, odd-indexed weight lift Fin n -> Fin (2n-1), and unimodular affine equivalence. (5 declarations; Cleusters, Fourier & Lerner 2024; Cho, Fujita & Lee 2025; Fujita 2018)
- *theorem, exact match* — Upper-triangularity and unit determinant of the linear transition matrix, dominance and B/C-similarity compatibility of the lifted weight, and unimodularity of the affine equivalence. (6 declarations; Cleusters, Fourier & Lerner 2024; Cho, Fujita & Lee 2025)

**Sources**: [Bump & Schilling 2017](https://openalex.org/W2491288446), *Crystal Bases: Representations And Combinatorics*; [Hong & Kang 2002](https://doi.org/10.1090/gsm/042), *Introduction to Quantum Groups and Crystal Bases*; [Cleusters, Fourier & Lerner 2024](https://doi.org/10.18154/rwth-conv-253440), *FFLV polytopes are string polytopes*; [Cho, Fujita & Lee 2025](https://doi.org/10.1016/j.ejc.2025.104126), *On combinatorics of string polytopes in types B and C*; [Fujita 2018](https://doi.org/10.1016/j.jalgebra.2018.08.019), *Newton–Okounkov bodies for Bott–Samelson varieties and string polytopes for generalized Demazure modules*


### Type B/C Weyl-Group Identification and Longest-Element Extensions

`PaperLib.RepresentationTheory.Crystal.SymplecticWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Crystal/SymplecticWeyl.lean) · 10 public theorems · 3 definitions · 364 lines

Coxeter-theoretic bridge between simply connected root data of types `B_m` and `C_m`:

1. **Longest-element extension (`DemazureString.exists_longest_extension_of_isReduced`)**: every reduced word `ω` in a finite-index reduced root datum extends on the right to a reduced expression `ω ++ tail` for `PaperLib.LSPath.longestWeyl`.
2. **Canonical Bourbaki-marked Weyl-group equivalence (`DemazureString.typeBWeylEquivTypeC`)**: explicit isomorphism between the Weyl groups of types `B_m` and `C_m` matching simple reflections (`typeBWeylEquivTypeC_simple`), Coxeter length (`length_typeBWeylEquivTypeC`), longest elements (`typeBWeylEquivTypeC_longestWeyl`), and word reducedness (`isReduced_typeCWord_iff_isReduced_typeBWord`, `wordProd_typeCWord_eq_longestWeyl_iff`).

**Main declarations**

- `DemazureString.exists_longest_extension_of_isReduced`: right extension of any reduced word to a reduced longest-element expression.
- `DemazureString.typeBWord_eq_of_support_list`, `DemazureString.typeCWord_eq_of_support_list`: Bourbaki-index factorization of arbitrary simple-support words in types `B_m` and `C_m`.
- `DemazureString.typeBWeylEquivTypeC`, `DemazureString.typeBWeylEquivTypeC_simple`, `DemazureString.typeBWeylEquivTypeC_symm_simple`, `DemazureString.typeBWeylEquivTypeC_wordProd`, `DemazureString.length_typeBWeylEquivTypeC`, `DemazureString.typeBWeylEquivTypeC_longestWeyl`: canonical Weyl-group isomorphism between types `B_m` and `C_m`.
- `DemazureString.isReduced_typeCWord_iff_isReduced_typeBWord`, `DemazureString.wordProd_typeCWord_eq_longestWeyl_iff`: equivalence of reducedness and longest-word presentations between types `B_m` and `C_m`.

**Literature-linked results**

- *theorem, exact match* — Canonical Bourbaki-indexed Coxeter group isomorphism between the Weyl groups of simply connected root data of types B_m and C_m. (1 declaration; Humphreys 1972; Bourbaki 1998)
- *theorem, exact match* — Extension of any reduced word to a reduced decomposition of w_0, preservation of Coxeter length and w_0 under the type B_m/C_m Weyl isomorphism, and equivalence of reducedness. (5 declarations; Humphreys 1972; Bourbaki 1998)

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1–3*


### Reducedness and Longest-Element Extensions of the Symplectic Demazure Word

`PaperLib.RepresentationTheory.Crystal.SymplecticWordInversions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Crystal/SymplecticWordInversions.lean) · 4 public theorems · 3 definitions · 810 lines

Explicit inversion-set proof that the Cleusters--Fourier--Lerner Demazure word `DemazureString.cflDemazureWord n` is reduced in both simply connected types `B_{2n-1}` and `C_{2n-1}`, and therefore admits reduced extensions to `PaperLib.LSPath.longestWeyl`:

1. **Signed-basis Weyl action**: explicit computation of the inverse Weyl group element `w_n⁻¹` on signed basis weights `TypeB.weight (2 * n - 1) k`.
2. **Inversion witness map**: injective family `c : FFLVIdx n ↦ α_c` of `n ^ 2` distinct positive roots of `B_{2n-1}` sent to negative roots by `w_n⁻¹`.
3. **Reducedness and longest extensions (`DemazureString.isReduced_typeBWord_cflDemazureWord`, `DemazureString.isReduced_typeCWord_cflDemazureWord`, `DemazureString.exists_longest_extension_typeB_cflDemazureWord`, `DemazureString.exists_longest_extension_typeC_cflDemazureWord`)**: cardinality comparison yields reducedness in `B_{2n-1}`, transfers to `C_{2n-1}` via `SymplecticWeyl`, and produces longest-element extensions in both types.

**Main declarations**

- `DemazureString.isReduced_typeBWord_cflDemazureWord`: reducedness of `typeBWord (2 * n - 1) (cflDemazureWord n)` in type `B_{2n-1}`.
- `DemazureString.isReduced_typeCWord_cflDemazureWord`: reducedness of `typeCWord (2 * n - 1) (cflDemazureWord n)` in type `C_{2n-1}`.
- `DemazureString.exists_longest_extension_typeB_cflDemazureWord`: existence of a reduced longest-element extension in type `B_{2n-1}`.
- `DemazureString.exists_longest_extension_typeC_cflDemazureWord`: existence of a reduced longest-element extension in type `C_{2n-1}`.

**Literature-linked results**

- *theorem, exact match* — Reducedness of the symplectic Demazure word in simply connected types B_{2n-1} and C_{2n-1} and existence of reduced extensions to w_0. (4 declarations; Cleusters, Fourier & Lerner 2024; Cho, Fujita & Lee 2025; Humphreys 1972)

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Bump & Schilling 2017](https://openalex.org/W2491288446), *Crystal Bases: Representations And Combinatorics*; [Cleusters, Fourier & Lerner 2024](https://doi.org/10.18154/rwth-conv-253440), *FFLV polytopes are string polytopes*; [Cho, Fujita & Lee 2025](https://doi.org/10.1016/j.ejc.2025.104126), *On combinatorics of string polytopes in types B and C*


### Kashiwara--Nakashima Tableau Crystals and Schur Characters

`PaperLib.RepresentationTheory.Crystal.Tableau` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Crystal/Tableau.lean) · 34 public theorems · 9 definitions · 556 lines

Over `(diagonalRootDatum (n + 1), diagonalRootBase n)` of `GL_{n+1}`, this module encodes bounded semistandard Young tableaux `BoundedSSYT n μ` by semistandard row-lists and top-to-bottom, right-to-left reading words, constructs the Kashiwara--Nakashima normal crystal on `BoundedSSYT (n + 1) μ` with its injective strict reading-word morphism into `B_{n+1}*`, proves nonemptiness, highest-weight uniqueness, lowering-word generation, and crystal graph connectedness, identifies the formal character with `diagramSchurPoly` and `diagramKostkaNumber`, and provides domain-authentic `[Nontrivial]` single-box witnesses over `GL₂`.

**Main declarations**

- `TauCeti.BoundedSSYT.toRows`, `TauCeti.BoundedSSYT.ofRows`, `TauCeti.BoundedSSYT.readingWord`, `TauCeti.BoundedSSYT.mem_range_readingWord_of_adj`, `TauCeti.BoundedSSYT.crystal`, `TauCeti.BoundedSSYT.readingWordHom`.
- `TauCeti.BoundedSSYT.highestWeight`, `TauCeti.BoundedSSYT.nonempty_iff`, `TauCeti.BoundedSSYT.isHighestWeight_crystal_iff`, `TauCeti.BoundedSSYT.exists_fWord_highestWeight`, `TauCeti.BoundedSSYT.connected_crystal_graph`.
- `TauCeti.BoundedSSYT.crystal_wt_eq_exponentToDiagonalWeight`, `TauCeti.BoundedSSYT.coeff_formalCharacter_crystal`, `TauCeti.BoundedSSYT.coeff_formalCharacter_crystal_eq_kostka`, `TauCeti.BoundedSSYT.diagramSchurPoly_eq_sum_formalCharacter`.
- `TauCeti.BoundedSSYT.singleBoxDiagram`, `TauCeti.BoundedSSYT.singleBoxOne`, `TauCeti.BoundedSSYT.instNontrivialSingleBoxBoundedSSYT`, `TauCeti.BoundedSSYT.isHighestWeight_singleBox_zero`, `TauCeti.BoundedSSYT.not_isHighestWeight_singleBox_one`.

**Literature-linked results**

- *theorem, exact match* — Row-list encoding, reading word, Kashiwara-Nakashima normal crystal structure, strict reading-word morphism into B_{n+1}*, and canonical highest-weight tableau of shape μ. (6 declarations; Kashiwara & Nakashima 1994; Bump & Schilling 2017; Fulton 1997)
- *theorem, exact match* — Uniqueness of the highest-weight tableau, connectivity of the Kashiwara-Nakashima tableau crystal, identification of character coefficients with Kostka numbers, and equality with the Schur polynomial. (5 declarations; Kashiwara & Nakashima 1994; Bump & Schilling 2017; Fulton 1997)

**Sources**: [Bump & Schilling 2017](https://openalex.org/W2491288446), *Crystal Bases: Representations And Combinatorics*; [Hong & Kang 2002](https://doi.org/10.1090/gsm/042), *Introduction to Quantum Groups and Crystal Bases*; [Fulton 1997](https://openalex.org/W1553824818), *Young Tableaux: With Applications to Representation Theory and Geometry*; [Kashiwara & Nakashima 1994](https://doi.org/10.1006/jabr.1994.1114), *Crystal Graphs for Representations of the q-Analogue of Classical Lie Algebras*


### Iterated Word Tensor Crystals and Highest-Weight Concatenation

`PaperLib.RepresentationTheory.Crystal.WordTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Crystal/WordTensor.lean) · 92 public theorems · 21 definitions · 1,020 lines

Over an arbitrary based root datum `(P, b)`, this module develops highest-weight elements and binary character multiplicativity for normal crystals (`TauCeti.NormalCrystal`), constructs the free-monoid word crystal `B*` (`List B`) under Kashiwara's tensor convention, proves the strict monoidal concatenation morphism `B* ⊗ B* → B*` and contragredient word-reversal isomorphism `(B*)^∨ ≃ (B^∨)*`, establishes highest-weight concatenation and prefix-dominance criteria, constructs fixed-length tensor-power crystals `B^k` (`{w : List B // w.length = k}`) with character identity `ch(B^k) = ch(B)^k`, and exhibits explicit `[Nontrivial]` rank-one `SL₂` witnesses on `List Bool`.

**Main declarations**

- `TauCeti.NormalCrystal.IsHighestWeight`: predicate `∀ i : b.support, c.e i x = none`, with `TauCeti.NormalCrystal.IsHighestWeight.mem_dominantChamber`, `TauCeti.NormalCrystal.tensor_e_eq_none_iff`, `TauCeti.NormalCrystal.tensor_e_eq_none_iff_le_coroot`, `TauCeti.NormalCrystal.isHighestWeight_tensor_iff`, and `TauCeti.NormalCrystal.isHighestWeight_tensor_iff_le_φ`.
- `TauCeti.NormalCrystal.formalCharacter_tensor`, `TauCeti.NormalCrystal.formalCharacter_sigma`: multiplicativity `(c.tensor d).formalCharacter = c.formalCharacter * d.formalCharacter` and direct-sum additivity `(sigma c).formalCharacter = ∑ k, (c k).formalCharacter`.
- `TauCeti.NormalCrystal.wordCrystal`: the normal crystal structure on `List B`, with `TauCeti.NormalCrystal.length_of_wordCrystal_e_eq_some`, `TauCeti.NormalCrystal.length_of_wordCrystal_f_eq_some`, `TauCeti.NormalCrystal.singletonHom`, `TauCeti.NormalCrystal.StrictHom.wordMap`, and `TauCeti.NormalCrystal.StrictIso.wordCongr`.
- `TauCeti.NormalCrystal.appendHom`: strict concatenation morphism `StrictHom (c.wordCrystal.tensor c.wordCrystal) c.wordCrystal`, explicit formulas on `u ++ v`, `TauCeti.NormalCrystal.isHighestWeight_wordCrystal_append_iff`, `TauCeti.NormalCrystal.IsHighestWeight.of_isPrefix`, and `TauCeti.NormalCrystal.IsHighestWeight.wt_mem_dominantChamber_of_isPrefix`.
- `TauCeti.NormalCrystal.wordPowerCrystal`, `TauCeti.NormalCrystal.wordPowerZeroIso`, `TauCeti.NormalCrystal.wordPowerSuccIso`, `TauCeti.NormalCrystal.formalCharacter_wordPowerCrystal`: fixed-length word crystals `B^k` and `ch(B^k) = ch(B)^k`.
- `TauCeti.NormalCrystal.reverseIso`: contragredient reversal strict isomorphism `StrictIso c.wordCrystal.dual c.dual.wordCrystal` via `List.reverse`.
- `TauCeti.NormalCrystal.typeAOneStdCrystal`, `TauCeti.NormalCrystal.isHighestWeight_typeAOneStdCrystal_false_true`, `TauCeti.NormalCrystal.not_isHighestWeight_typeAOneStdCrystal_true_false`: `[Nontrivial]` positive and negative witnesses on `List Bool` over `typeASimplyConnectedRootDatum 1`.

**Literature-linked results**

- *theorem, exact match* — Highest-weight element predicate, free-monoid word crystal B*, strict concatenation morphism B* ⊗ B* -> B*, fixed-length tensor power crystal B^{⊗ k}, and contragredient reversal isomorphism. (6 declarations; Kashiwara 1991; Bump & Schilling 2017; Hong & Kang 2002)
- *theorem, exact match* — Equivalence of highest-weight condition with ε_i = 0, dominance of highest weights, and power multiplicativity of formal characters on B^{⊗ k}. (3 declarations; Kashiwara 1991; Bump & Schilling 2017; Hong & Kang 2002)

**Sources**: [Bump & Schilling 2017](https://openalex.org/W2491288446), *Crystal Bases: Representations And Combinatorics*; [Hong & Kang 2002](https://doi.org/10.1090/gsm/042), *Introduction to Quantum Groups and Crystal Bases*; [Kashiwara 1991](https://doi.org/10.1215/s0012-7094-91-06321-0), *On crystal bases of the Q-analogue of universal enveloping algebras*


