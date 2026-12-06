# Computable Structure

Area `PaperLib.Computability.ComputableStructure` of DeepMind's PaperLib: 10 modules, 298 public theorems, 137 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 73 | Computable First-Order Structures, Computable Copies, Coded Maps, and Uniform Families |
| `Categoricity` | 19 | Computable Categoricity, Relative Categoricity, and Degrees of Categoricity |
| `Composite` | 24 | Computably Composite Structures |
| `CompositeDegree` | 22 | Turing Degree Bounds and Computable Stability for Composite Structures |
| `CompositeEquiv` | 21 | Copy Decomposition and Isomorphism Degrees of Composite Structures |
| `Dimension` | 37 | Isomorphism Spectra, Spectral Dimension, Computable Stability, and Uniform Categoricity |
| `GraphExpansion` | 25 | Computable Graph Expansion and Functional Pullback |
| `PosRel` | 6 | Positive-Arity Relational Reduction for Computable Structures |
| `RelationalReduction` | 38 | Relational Reduction and Uniform Positive-Arity Language Lifts |
| `Spectrum` | 33 | Degree Spectra, Iterated Jump Spectra, and Index Sets |

### Computable First-Order Structures, Computable Copies, Coded Maps, and Uniform Families

`PaperLib.Computability.ComputableStructure.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableStructure/Basic.lean) · 73 public theorems · 25 definitions · 1,480 lines

Flags: 1 formalization caveat

Foundational layer of computable structure theory over computable first-order languages `L : Language.{0, 0}` (`[ComputableLanguage L]`):

1. **Coded atomic diagrams and computable structures**: pairing codes `eqAtomCode`, `relAtomCode`, `funAtomCode`; the atomic diagram `atomicDiagramOn L ι` along `ι : M ↪ ℕ`; `IsComputableOn L ι` and `IsComputableStructure L M`; uniform computability characterizations; and computable isomorphism transport.
2. **Coded map and isomorphism degrees**: `codedMapFun ι_M ι_N f : ℕ → ℕ`, `codedMapDeg ι_M ι_N f : TuringDegree`, totality, `ℕ`-specialization, inversion symmetry, composition bounds, `ComputableIn` characterization, and `isoDeg` / `ComputableCopy.isoDeg`.
3. **Computable copies and countability**: `ComputableCopy L` (computable `L`-structures on computable subsets `carrier : Set ℕ`), canonical lifting `ComputableCopy.ofPrimcodable`, extensionality, countability of `ComputableCopy L` and `IsomorphicCopies L M`.
4. **Uniformly computable families**: `IsUniformlyComputableFamily`, `IsUniformlyComputableFamilyOn`, $s$-$m$-$n$ code characterizations, `indexedSumLanguage`, and `ComputableLanguageFamily`.

**Main declarations**

- `FirstOrder.Language.eqAtomCode`, `FirstOrder.Language.relAtomCode`, `FirstOrder.Language.funAtomCode`, `FirstOrder.Language.atomicDiagramOn`, `FirstOrder.Language.IsComputableOn`, `FirstOrder.Language.atomicDiagram`, `FirstOrder.Language.IsComputableStructure`.
- `FirstOrder.Language.codedMapFun`, `FirstOrder.Language.codedMapDeg`, `FirstOrder.Language.codedMapDeg_isTotal`, `FirstOrder.Language.codedMapDeg_refl_nat`, `FirstOrder.Language.codedMapDeg_symm`, `FirstOrder.Language.codedMapDeg_comp_le`, `FirstOrder.Language.isoDeg`, `FirstOrder.Language.ComputableCopy.isoDeg`.
- `FirstOrder.Language.ComputableCopy`, `FirstOrder.Language.ComputableCopy.ofIsComputableOn`, `FirstOrder.Language.ComputableCopy.ofPrimcodable`, `FirstOrder.Language.ComputableCopy.instCountable`, `FirstOrder.Language.IsomorphicCopies`.
- `FirstOrder.Language.IsUniformlyComputableFamily`, `FirstOrder.Language.IsUniformlyComputableFamilyOn`, `FirstOrder.Language.isUniformlyComputableFamilyOn_iff_exists_code`, `FirstOrder.Language.indexedSumLanguage`, `FirstOrder.Language.ComputableLanguageFamily`.

**Literature-linked results**

- *theorem, close match* — Turing degrees of coded maps and structure isomorphisms, uniformly computable sequences of structures via s-m-n indices, and computable families of languages. (3 declarations; Montalbán 2021)

**Sources**: [Ash & Knight 2000](https://doi.org/10.1016/s0049-237x(00)x8001-9), *Computable Structures and the Hyperarithmetical Hierarchy*; [Montalbán 2021](https://doi.org/10.1017/9781108525749), *Computable Structure Theory*; [Harizanov 1998](https://doi.org/10.1016/s0049-237x(98)80002-5), *Chapter 1 Pure computable model theory*


### Computable Categoricity, Relative Categoricity, and Degrees of Categoricity

`PaperLib.Computability.ComputableStructure.Categoricity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableStructure/Categoricity.lean) · 19 public theorems · 12 definitions · 1,203 lines

This module develops computable categoricity, $\Delta^0_{k+1}$-categoricity, relative categoricity, categoricity spectra, and degrees of categoricity for countable first-order structures over computable languages `ComputableLanguage L`, building on `PaperLib.Computability.ComputableStructure.Basic` and `PaperLib.Computability.ComputableStructure.Spectrum`:

- **Categoricity hierarchies**: `IsDeltaSuccCategorical L M k`, `IsComputablyCategorical L M`, `IsRelativelyDeltaSuccCategorical L M k`, and `IsRelativelyComputablyCategorical L M`, including monotonicity in `k` and the implication from relative categoricity plus computable presentability to plain categoricity.
- **Categoricity spectra and degrees of categoricity**: `categoricitySpectrum L M`, upper-set closure, isomorphism invariance, `IsDegreeOfCategoricity L M d` (uniqueness and `Set.Ici d` characterization), and `IsStrongDegreeOfCategoricity L M d`.
- **Benchmarks and separations**: every finite computably presentable structure and every countable structure in `Language.empty` is computably categorical, whereas `(ℕ, ≤)` (`Language.order`) is `Δ⁰₂`-categorical (`IsDeltaSuccCategorical Language.order ℕ 1`), not computably categorical, and has strong degree of categoricity `TuringDegree.halting` (`0'`).

**Main declarations**

- `FirstOrder.Language.IsDeltaSuccCategorical`, `FirstOrder.Language.IsComputablyCategorical`, `FirstOrder.Language.IsRelativelyDeltaSuccCategorical`, `FirstOrder.Language.IsRelativelyComputablyCategorical`.
- `FirstOrder.Language.categoricitySpectrum`, `FirstOrder.Language.IsDegreeOfCategoricity`, `FirstOrder.Language.IsStrongDegreeOfCategoricity`.
- `FirstOrder.Language.isComputablyCategorical_of_finite`, `FirstOrder.Language.isComputablyCategorical_empty`, `FirstOrder.Language.isDeltaSuccCategorical_one_order_nat`, `FirstOrder.Language.isStrongDegreeOfCategoricity_halting_order_nat`, `FirstOrder.Language.not_isComputablyCategorical_order_nat`.

**Literature-linked results**

- *theorem, close match* — Categoricity spectra, degrees of categoricity, strong degrees of categoricity, uniqueness of the least degree in a cone categoricity spectrum, and strong degree of categoricity 0' for (ℕ, ≤). (5 declarations; Fokina, Kalimullin & Miller 2010)
- *theorem, close match* — Computable categoricity, Δ⁰_{k+1}-categoricity, relative categoricity, computable categoricity of finite and pure-equality structures, and Δ⁰₂-categoricity without computable categoricity of (ℕ, ≤). (4 declarations; Ash & Knight 2000)

**Sources**: [Fokina, Kalimullin & Miller 2010](https://doi.org/10.1007/s00153-009-0160-4), *Degrees of categoricity of computable structures*; [Ash & Knight 2000](https://doi.org/10.1016/s0049-237x(00)x8001-9), *Computable Structures and the Hyperarithmetical Hierarchy*; [Montalbán 2021](https://doi.org/10.1017/9781108525749), *Computable Structure Theory*


### Computably Composite Structures

`PaperLib.Computability.ComputableStructure.Composite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableStructure/Composite.lean) · 24 public theorems · 16 definitions · 1,043 lines

This module develops computably composite structures over positive-arity relational languages:

1. **Composite language and structure (`muLanguage`, `compositeLanguage`, `CompositeCarrier`, `compositeStructure`)**: adjoins the binary attachment predicate $\mu$ to `L_S` and `L_C` over the disjoint union `S ⊕ (Σ x : S, A x)`.
2. **Uniform computability and `ComputableCopy.composite`**: defines `ComputableCopy.IsUniformlyComputableOn`, proves computability of `compositeStructure` along `compCarrierTagEmb` (`isComputableOn_compositeStructure`), and lifts `S : ComputableCopy L_S` together with a uniformly computable family `A : S.carrier → ComputableCopy L_C` to `ComputableCopy.composite S A hA_unif`.

**Main declarations**

- `FirstOrder.Language.muLanguage`, `FirstOrder.Language.compositeLanguage`, `FirstOrder.Language.muRelSymbol`, `FirstOrder.Language.baseRelSymbol`, `FirstOrder.Language.compRelSymbol`.
- `FirstOrder.Language.CompositeCarrier`, `FirstOrder.Language.compositeStructure`, `FirstOrder.Language.compCarrierTagEmb`, `FirstOrder.Language.isComputableOn_compositeStructure`, `FirstOrder.Language.ComputableCopy.IsUniformlyComputableOn`, `FirstOrder.Language.ComputableCopy.composite`, `FirstOrder.Language.ComputableCopy.compositeEquiv`, `FirstOrder.Language.ComputableCopy.isUniformlyComputableOn_of_isRelational_rel`.

**Literature-linked results**

- *theorem, close match* — Uniformly attaching families of computable component structures over vertices of a base relational structure via an attachment relation to build composite computable copies. (1 declaration; Hirschfeldt, Khoussainov, Shore & Slinko 2002)

**Sources**: [Hirschfeldt, Khoussainov, Shore & Slinko 2002](https://doi.org/10.1016/s0168-0072(01)00087-2), *Degree spectra and computable dimensions in algebraic structures*; [Montalbán 2021](https://doi.org/10.1017/9781108525749), *Computable Structure Theory*


### Turing Degree Bounds and Computable Stability for Composite Structures

`PaperLib.Computability.ComputableStructure.CompositeDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableStructure/CompositeDegree.lean) · 22 public theorems · 6 definitions · 975 lines

Flags: 1 formalization caveat

This module develops Turing degree bounds for composite structure isomorphisms and the computable-stability decomposition of composite copies, building on `PaperLib.Computability.ComputableStructure.CompositeEquiv`:

1. **Lower degree bounds (`codedMapDeg_compositeBaseEquiv_le`, `codedMapDeg_compositeFiberEquiv_le`, `isoDeg_compositeBaseEquiv_le`, `isoDeg_compositeFiberEquiv_le`)**: every isomorphism between composite structures computes both its induced base isomorphism and each induced fiber isomorphism along `compCarrierTagEmb` and on `ComputableCopy.composite`.
2. **Upper degree bounds (`familyFiberCodedMap`, `codedMapDeg_compositeIsoOfFamily_le`, `isoDeg_compositeIsoOfFamily_le`, `ofFun_familyFiberCodedMap_le_sup`)**: the composite isomorphism assembled from a base isomorphism `θ` and fiber family `ψ` has degree bounded by the join of the degree of `θ` and the uniform coded fiber map `familyFiberCodedMap`, specializing on finite bases to the finite supremum of fiber isomorphism degrees.
3. **Computably stable bases (`copies_are_composite_of_isComputablyStable`, `exists_composite_isomorphismSpectrum_eq_of_isComputablyStable`)**: when the base copy `S` is computably stable, every computable copy `M` of `S[A]` is computably isomorphic (`isoDeg = ⊥`) to a composite copy `S[B']` over the *same* base copy `S` with `A x ≃[L_C] B' x` fiberwise, and `isomorphismSpectrum` with `M` reduces to `isomorphismSpectrum` with `S[B']`.

**Main declarations**

- `FirstOrder.Language.codedMapDeg_compositeBaseEquiv_le`, `FirstOrder.Language.codedMapDeg_compositeFiberEquiv_le`, `FirstOrder.Language.ComputableCopy.compositeBaseEquiv`, `FirstOrder.Language.ComputableCopy.compositeFiberEquiv`, `FirstOrder.Language.ComputableCopy.compositeIsoOfFamily`, `FirstOrder.Language.ComputableCopy.compositeIsoEquiv`, `FirstOrder.Language.isoDeg_compositeBaseEquiv_le`, `FirstOrder.Language.isoDeg_compositeFiberEquiv_le`.
- `FirstOrder.Language.familyFiberCodedMap`, `FirstOrder.Language.codedMapDeg_compositeIsoOfFamily_le`, `FirstOrder.Language.ofFun_familyFiberCodedMap_le_sup`, `FirstOrder.Language.codedMapDeg_compositeIsoOfFamily_le_of_fintype`, `FirstOrder.Language.isoDeg_compositeIsoOfFamily_le`, `FirstOrder.Language.isoDeg_compositeIsoOfFamily_le_of_fintype`, `FirstOrder.Language.isoDeg_compositeIsoOfFamily_le_of_finite`.
- `FirstOrder.Language.ComputableCopy.IsUniformlyComputableOn.comp_of_isoDeg_eq_bot`, `FirstOrder.Language.copies_are_composite_of_isComputablyStable`, `FirstOrder.Language.exists_composite_isomorphismSpectrum_eq_of_isComputablyStable`.

**Literature-linked results**

- *theorem, close match* — Upper and lower Turing degree bounds relating isomorphisms of composite structures to their induced base isomorphism and uniform fiberwise component isomorphisms. (7 declarations; Hirschfeldt, Khoussainov, Shore & Slinko 2002)
- *theorem, close match* — Computable stability (triviality of computable self-isomorphism degrees on a rigid/stable base) reduces arbitrary computable copies and isomorphism spectra of composite structures to fiberwise copies over the fixed base. (2 declarations; Goncharov 1975)

**Sources**: [Hirschfeldt, Khoussainov, Shore & Slinko 2002](https://doi.org/10.1016/s0168-0072(01)00087-2), *Degree spectra and computable dimensions in algebraic structures*; [Goncharov 1975](https://doi.org/10.1007/bf01668470), *Autostability and computable families of constructivizations*; [Ash & Knight 2000](https://doi.org/10.1016/s0049-237x(00)x8001-9), *Computable Structures and the Hyperarithmetical Hierarchy*


### Copy Decomposition and Isomorphism Degrees of Composite Structures

`PaperLib.Computability.ComputableStructure.CompositeEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableStructure/CompositeEquiv.lean) · 21 public theorems · 10 definitions · 1,235 lines

This module develops the copy decomposition and isomorphism characterization for computably composite structures over positive-arity relational languages, building on `PaperLib.Computability.ComputableStructure.Composite`:

1. **Computable-copy decomposition (`copies_are_composite`)**: given any computable copy `M : ComputableCopy (compositeLanguage L_S L_C)` isomorphic to `ComputableCopy.composite S A`, defines the extracted computable base copy `extractedBaseCopy L_S L_C M` and uniformly computable fiber family `extractedFiberCopy L_S L_C M`, proves `S ≃[L_S] G` and fiberwise `(A x) ≃[L_C] B (θ x)`, and constructs a computable isomorphism (`isoDeg = ⊥`) between `ComputableCopy.composite G B` and `M`.
2. **Isomorphism characterization (`compositeEquiv`)**: establishes the canonical bijection between composite isomorphisms `CompositeCarrier S A ≃[compositeLanguage L_S L_C] CompositeCarrier G B` and pairs `(θ, ψ)` consisting of a base isomorphism `θ : S ≃[L_S] G` and fiber isomorphisms `ψ x : A x ≃[L_C] B (θ x)`.

**Main declarations**

- `FirstOrder.Language.extractedBaseCopy`, `FirstOrder.Language.extractedFiberCopy`, `FirstOrder.Language.extractedFiberCopy_isUniformlyComputableOn`, `FirstOrder.Language.copies_are_composite`.
- `FirstOrder.Language.compositeBaseEquiv`, `FirstOrder.Language.compositeFiberEquiv`, `FirstOrder.Language.compositeIsoOfFamily`, `FirstOrder.Language.compositeEquiv`.

**Literature-linked results**

- *theorem, close match* — Canonical extraction of computable base and uniformly computable fiber copies from any computable presentation of a composite structure, and bijection between composite isomorphisms and base-plus-fiber isomorphism pairs. (2 declarations; Hirschfeldt, Khoussainov, Shore & Slinko 2002)

**Sources**: [Hirschfeldt, Khoussainov, Shore & Slinko 2002](https://doi.org/10.1016/s0168-0072(01)00087-2), *Degree spectra and computable dimensions in algebraic structures*; [Montalbán 2021](https://doi.org/10.1017/9781108525749), *Computable Structure Theory*


### Isomorphism Spectra, Spectral Dimension, Computable Stability, and Uniform Categoricity

`PaperLib.Computability.ComputableStructure.Dimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableStructure/Dimension.lean) · 37 public theorems · 8 definitions · 909 lines

Flags: 1 formalization caveat

This module builds the spectral-dimension and uniformity layer of computable structure theory on top of `PaperLib.Computability.ComputableStructure.Categoricity` and `PaperLib.Computability.TuringDegree.ConeAvoidance`:

1. **Isomorphism spectra**: `isomorphismSpectrum L A B` (Turing degrees computing an isomorphism `A.carrier ≃[L] B.carrier`), upper-set closure, symmetry, reflexivity (`Set.univ`), total witnessing, computable-equivalence invariance, intersection formula for `categoricitySpectrum`, and the strong-degree characterization.
2. **Spectral dimension (`spectralDimension L M : ℕ∞`)**: finite spectral dimension `HasFiniteSpectralDimension L M k`, minimum dimension `spectralDimension`, exact `1`-dimension iff strong degree of categoricity, computable categoricity gives dimension `1`, the Bazhenov–Kalimullin–Yamaleev (2016) Theorem 3.1 (infinite spectral dimension yields a pair of computable copies whose isomorphism spectrum is not finitely generated), and the finite-automorphism corollary (`Infinite (M ≃[L] M)`).
3. **Computable stability**: `IsComputablyStable L M`, single-copy equivalence, implication to computable categoricity, and the separation `(ℕ, =)` (`Language.empty`) is computably categorical yet not computably stable.
4. **Uniform computable categoricity**: `IsUniformlyComputablyCategoricalIn L M d`, `uniformCategoricitySpectrum L M`, `IsDegreeOfUniformCategoricity L M d`, and sequence-uniform categoricity `IsUniformlyComputablyCategoricalWithin L M d C` with `IsUniformlyComputablyCategoricalIn.within` and `IsUniformlyComputablyCategoricalIn.mem_categoricitySpectrum`.

**Main declarations**

- `PaperLib.FirstOrder.Language.isomorphismSpectrum`, `PaperLib.FirstOrder.Language.isomorphismSpectrum_symm`, `PaperLib.FirstOrder.Language.isomorphismSpectrum_self_eq_univ`, `PaperLib.FirstOrder.Language.categoricitySpectrum_eq_iInter_isomorphismSpectrum`, `PaperLib.FirstOrder.Language.isStrongDegreeOfCategoricity_iff_exists_isomorphismSpectrum`.
- `PaperLib.FirstOrder.Language.HasFiniteSpectralDimension`, `PaperLib.FirstOrder.Language.spectralDimension`, `PaperLib.FirstOrder.Language.one_le_spectralDimension`, `PaperLib.FirstOrder.Language.spectralDimension_eq_one_iff_isStrongDegreeOfCategoricity`, `PaperLib.FirstOrder.Language.infinite_equiv_of_infinite_spectralDimension`.
- `PaperLib.FirstOrder.Language.IsComputablyStable`, `PaperLib.FirstOrder.Language.not_isComputablyStable_nat_empty`.
- `PaperLib.FirstOrder.Language.IsUniformlyComputablyCategoricalIn`, `PaperLib.FirstOrder.Language.uniformCategoricitySpectrum`, `PaperLib.FirstOrder.Language.IsDegreeOfUniformCategoricity`, `PaperLib.FirstOrder.Language.IsUniformlyComputablyCategoricalWithin`.

**Literature-linked results**

- *theorem, close match* — Isomorphism spectra of pairs of computable copies, characterization of strong degrees of categoricity, and Theorem 3.1 showing that infinite spectral dimension yields a pair of computable copies with non-finitely-generated isomorphism spectrum (forcing infinitely many automorphisms). (5 declarations; Bazhenov, Kalimullin & Yamaleev 2016)
- *theorem, close match* — Spectral dimension of a computable structure as the minimum number of pairs of computable copies whose isomorphism spectra intersect to the categoricity spectrum. (2 declarations; Bazhenov, Kalimullin & Yamaleev 2018)
- *theorem, close match* — Computable stability (every isomorphism between computable copies is computable), separation from computable categoricity on (ℕ, =), and uniform computable categoricity relative to Turing degrees. (2 declarations; Ash & Knight 2000)

**Sources**: [Bazhenov, Kalimullin & Yamaleev 2016](https://doi.org/10.1007/s10469-016-9385-6), *Degrees of Categoricity vs. Strong Degrees of Categoricity*; [Bazhenov, Kalimullin & Yamaleev 2018](https://doi.org/10.1017/jsl.2017.70), *Degrees of Categoricity and Spectral Dimension*; [Ash & Knight 2000](https://doi.org/10.1016/s0049-237x(00)x8001-9), *Computable Structures and the Hyperarithmetical Hierarchy*; [Montalbán 2021](https://doi.org/10.1017/9781108525749), *Computable Structure Theory*


### Computable Graph Expansion and Functional Pullback

`PaperLib.Computability.ComputableStructure.GraphExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableStructure/GraphExpansion.lean) · 25 public theorems · 14 definitions · 848 lines

This module develops the computability theory of the relational graph expansion `L.graphLanguage` and `graphExpansion L M` of an arbitrary computable first-order language `L`:

1. **Computable graph language (`instComputableLanguageGraphLanguage`)**: equips `L.graphLanguage` with the canonical parity symbol encoding (`graphRelEnc`), placing base relations at even codes and function-graph relations at odd codes.
2. **Isomorphism bijection and diagram equivalence**: establishes `graphExpansionEquiv`, proves `isComputableOn_graphExpansion_iff` and `computablePred_diagram_graphExpansionCopy`, and lifts computable copies via `graphExpansionCopy` preserving `isomorphismSpectrum`.
3. **Functional graph structures and pullback (`IsFunctionalGraphStructure`, `ungraphCopy`)**: characterizes `L.graphLanguage`-structures arising from `L`-structures, pulls back functional computable copies on the exact same carrier subset of `ℕ`, and proves invariance of `IsUniformlyComputablyCategoricalIn` under `graphExpansion`.

**Public declarations** (extracted from source; the module docstring lists none)

`graphRelEnc`, `graphRelEnc_base`, `graphRelEnc_graph`, `encodeRel_graphRelation_base`, `encodeRel_graphRelation_graph`, `graphExpansionEquiv`, `graphExpansionEquiv_toEquiv`, `graphExpansionEquiv_symm_toEquiv`, `graphExpansionEquiv_symm_apply`, `isComputableOn_graphExpansion_iff`, `isComputableOn_graphExpansion`, `graphExpansionCopy`, `graphExpansionCopy_carrier`, `graphExpansionCopy_injective`, `computablePred_diagram_graphExpansionCopy`, `isomorphismSpectrum_graphExpansionCopy`, `IsFunctionalGraphStructure`, `isFunctionalGraphStructure_def`, `isFunctionalGraphStructure_iff`, `isFunctionalGraphStructure_graphExpansion`, `IsFunctionalGraphStructure.of_equiv`, `ungraphStructure`, `graphExpansion_ungraphStructure`, `ungraphCopy`, `ungraphCopy_carrier`, `graphExpansion_ungraphCopy_str`, `graphExpansionCopy_ungraphCopy`, `ungraphCopy_graphExpansionCopy`, `isUniformlyComputableFamilyOn_ungraphCopy`, `isUniformlyComputablyCategoricalIn_graphExpansion_iff`

**Literature-linked results**

- *theorem, close match* — Replacing function symbols by their graph relations preserves computable presentations, structure isomorphisms, isomorphism spectra, and uniform computable categoricity via functional pullback. (4 declarations; Hirschfeldt, Khoussainov, Shore & Slinko 2002)

**Sources**: [Hirschfeldt, Khoussainov, Shore & Slinko 2002](https://doi.org/10.1016/s0168-0072(01)00087-2), *Degree spectra and computable dimensions in algebraic structures*; [Montalbán 2021](https://doi.org/10.1017/9781108525749), *Computable Structure Theory*


### Positive-Arity Relational Reduction for Computable Structures

`PaperLib.Computability.ComputableStructure.PosRel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableStructure/PosRel.lean) · 6 public theorems · 6 definitions · 418 lines

This module defines the canonical positive-arity relational lift `posRelLanguage L` of an arbitrary relational language `L`, shifting $0$-ary relation symbols into unary constant-in-the-element relation symbols while preserving:

- `IsRelational` (`instIsRelationalPosRelLanguage`) and positive arity (`instIsEmptyPosRelRelationsZero`);
- `ComputableLanguage` (`instComputableLanguagePosRelLanguage`);
- structure-isomorphism correspondence (`posRelEquivOfAgree`, `posRelEquiv`);
- computable presentations (`isComputableOn_posRelStructure`, `posRelCopy`) and isomorphism spectra (`isomorphismSpectrum_posRelCopy`).

**Main declarations**

- `FirstOrder.Language.posRelLanguage`, `FirstOrder.Language.posRelStructure`.
- `FirstOrder.Language.posRelEquivOfAgree`, `FirstOrder.Language.posRelEquiv`.
- `FirstOrder.Language.isComputableOn_posRelStructure`, `FirstOrder.Language.posRelCopy`, `FirstOrder.Language.isomorphismSpectrum_posRelCopy`.

**Literature-linked results**

- *theorem, close match* — Elimination of 0-ary relation symbols by shifting them to constant unary predicates while preserving computable presentations, isomorphisms, and isomorphism spectra. (5 declarations; Hirschfeldt, Khoussainov, Shore & Slinko 2002)

**Sources**: [Hirschfeldt, Khoussainov, Shore & Slinko 2002](https://doi.org/10.1016/s0168-0072(01)00087-2), *Degree spectra and computable dimensions in algebraic structures*; [Montalbán 2021](https://doi.org/10.1017/9781108525749), *Computable Structure Theory*


### Relational Reduction and Uniform Positive-Arity Language Lifts

`PaperLib.Computability.ComputableStructure.RelationalReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableStructure/RelationalReduction.lean) · 38 public theorems · 25 definitions · 1,461 lines

This module combines the computable graph expansion (`GraphExpansion`) with the positive-arity relational lift (`PosRel`) and extends the reduction uniformly across computable families of languages:

1. **Combined positive-arity relational lift `posRelGraphLanguage`**: associates to an arbitrary computable language `L` the positive-arity relational language `posRelGraphLanguage L`, preserving isomorphism spectra (`isomorphismSpectrum_posRelGraphCopy`, `isomorphismSpectrum_posRelGraphCopy_of_iso`) and, on nonempty structures, `IsomorphicCopies`, `categoricitySpectrum`, degrees and strong degrees of categoricity, spectral dimension, and uniform categoricity spectra.
2. **Uniform family lift over `ComputableLanguageFamily`**: lifts `ComputableLanguageFamily` across `graphLanguage` and `posRelLanguage` and embeds copy sequences across `L_fam` into the single positive-arity relational language `indexedSumPosRelLanguage L_fam` while preserving pairwise isomorphism spectra and uniform computability.

**Public declarations** (extracted from source; the module docstring lists none)

`posRelGraphLanguage`, `posRelGraphStructure`, `posRelGraphEquivOfAgree`, `posRelGraphEquiv`, `posRelGraphEquiv_toEquiv`, `posRelGraphEquiv_symm_toEquiv`, `isComputableOn_posRelGraphStructure`, `isComputableOn_posRelGraphStructure_iff`, `isComputableStructure_posRelGraphStructure`, `isComputableStructure_posRelGraphStructure_iff`, `posRelGraphCopy`, `posRelGraphCopy_carrier`, `isomorphismSpectrum_posRelGraphCopy`, `isomorphismSpectrum_posRelGraphCopy_of_iso`, `isomorphicCopiesPosRelGraphEquiv`, `isomorphicCopiesPosRelGraphEquiv_apply_val`, `posRelGraphCopy_isomorphicCopiesPosRelGraphEquiv_symm`, `isComputablyPresentable_posRelGraphStructure_iff`, `categoricitySpectrum_posRelGraphStructure`, `isDeltaSuccCategorical_posRelGraphStructure_iff`, `isComputablyCategorical_posRelGraphStructure_iff`, `isDegreeOfCategoricity_posRelGraphStructure_iff`, `isStrongDegreeOfCategoricity_posRelGraphStructure_iff`, `hasFiniteSpectralDimension_posRelGraphStructure_iff`, `spectralDimension_posRelGraphStructure`, `isUniformlyComputablyCategoricalWithin_posRelGraphCopy_iff`, `exists_uniform_posRelGraphCopy_pullback`, `isUniformlyComputableFamilyOn_posRelGraphCopy`, `isUniformlyComputablyCategoricalIn_posRelStructure_iff`, `isUniformlyComputablyCategoricalIn_posRelGraphStructure_iff`, `uniformCategoricitySpectrum_posRelGraphStructure`, `isDegreeOfUniformCategoricity_posRelGraphStructure_iff`, `ComputableLanguageFamily.toComputableLanguage`, `ComputableLanguageFamily.toComputableLanguage_encodeFunc`, `ComputableLanguageFamily.toComputableLanguage_encodeRel`, `instComputableLanguageFamilyPosRelGraph`, `indexedSumPosRelLanguage`, `encodeRel_indexedSumPosRelLanguage`, `indexedSumPosRelStructure`, `indexedSumPosRelStructure_relMap_same` …

**Literature-linked results**

- *theorem, close match* — Combined positive-arity relational reduction of arbitrary computable first-order languages (and uniform families of languages) preserving computable presentability, isomorphism and categoricity spectra, degrees of categoricity, and spectral dimension. (9 declarations; Hirschfeldt, Khoussainov, Shore & Slinko 2002)

**Sources**: [Hirschfeldt, Khoussainov, Shore & Slinko 2002](https://doi.org/10.1016/s0168-0072(01)00087-2), *Degree spectra and computable dimensions in algebraic structures*; [Montalbán 2021](https://doi.org/10.1017/9781108525749), *Computable Structure Theory*


### Degree Spectra, Iterated Jump Spectra, and Index Sets

`PaperLib.Computability.ComputableStructure.Spectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/ComputableStructure/Spectrum.lean) · 33 public theorems · 15 definitions · 1,187 lines

This module develops degree spectra, iterated jump spectra, and index sets of computable presentations for countable first-order structures over computable languages `ComputableLanguage L`, building on `PaperLib.Computability.ComputableStructure.Basic` and `PaperLib.Computability.TuringDegree`:

- **Iterated jump on total Turing degrees**: `TuringDegree.IsTotal.iterateJump`, monotonicity, unfolding, and congruence laws.
- **Degree spectra and iterated jump spectra**: `degreeSpectrum L M` (degrees of atomic diagrams over computable subsets of `ℕ`, coinciding with `univDegreeSpectrum L M` on domain `ℕ` whenever `M` is infinite), `IsComputablyPresentable L M` (`⊥ ∈ degreeSpectrum L M`), `nthJumpDegreeSpectrum`, and `jumpDegreeSpectrum`; isomorphism invariance and exact benchmark spectra (`Language.empty` has spectrum `{⊥}`, while `(ℕ, ≤)` realizes every total degree).
- **Index sets of computable presentations**: `structureCodes L` and `indexSet L M` via `Denumerable.ofNat Nat.Partrec.Code`, isomorphism invariance, nonemptiness iff computably presentable, and pairwise disjointness for non-isomorphic structures.

**Main declarations**

- `TuringDegree.IsTotal.iterateJump`: `n`-th Turing jump on total Turing degrees.
- `FirstOrder.Language.degreeSpectrum`, `FirstOrder.Language.IsComputablyPresentable`, `FirstOrder.Language.univDegreeSpectrum`, `FirstOrder.Language.degreeSpectrum_eq_univDegreeSpectrum_of_infinite`, `FirstOrder.Language.nthJumpDegreeSpectrum`, `FirstOrder.Language.jumpDegreeSpectrum`, `FirstOrder.Language.degreeSpectrum_empty_eq_singleton_bot`, `FirstOrder.Language.degreeSpectrum_order_nat`.
- `FirstOrder.Language.structureCodes`, `FirstOrder.Language.indexSet`, `FirstOrder.Language.mem_indexSet_iff_exists_computableCopy`, `FirstOrder.Language.indexSet_nonempty_iff`, `FirstOrder.Language.disjoint_indexSet_of_not_nonempty_equiv`.

**Literature-linked results**

- *theorem, close match* — Degree spectra of countable structures, agreement with presentations on domain ℕ for infinite structures, trivial spectrum {0} for pure-equality structures, and upward closure to all total Turing degrees for nontrivial linear orderings such as (ℕ, ≤). (3 declarations; Knight 1986)
- *theorem, close match* — Index sets I(M) of partial-recursive indices coding computable copies of a countable structure M, isomorphism invariance, and disjointness across non-isomorphic structures. (4 declarations; Goncharov & Knight 2002)
- *theorem, close match* — Finite iterations of the Turing jump on total degrees and n-th jump degree spectra of countable first-order structures. (1 declaration; Ash & Knight 2000)

**Sources**: [Knight 1986](https://doi.org/10.2307/2273915), *Degrees coded in jumps of orderings*; [Goncharov & Knight 2002](https://doi.org/10.1023/a:1021758312697), *Computable Structure and Non-Structure Theorems*; [Ash & Knight 2000](https://doi.org/10.1016/s0049-237x(00)x8001-9), *Computable Structures and the Hyperarithmetical Hierarchy*; [Harizanov 1998](https://doi.org/10.1016/s0049-237x(98)80002-5), *Chapter 1 Pure computable model theory*


