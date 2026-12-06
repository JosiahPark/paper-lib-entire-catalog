# Nuclear

Area `PaperLib.Condensed.Nuclear` of DeepMind's PaperLib: 4 modules, 314 public theorems, 61 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BasicNuclearColimitDual/NuclearTraceColimit` | 75 | Categorical Nuclear Modules, Trace-Class Maps, and Sequential Colimits |
| `BasicTraceNuclearModule/NuclearColimitClosure` | 93 | Categorical Trace-Class Morphisms, Basic Nuclear Sequences, and Nuclear Closure |
| `RapidDecaySpaces/NuclearPietschSumming` | 54 | Rapidly Decreasing Sequence Spaces, Nuclear Diagonal Maps, and Absolutely $p$-Summing Operators |
| `TraceClassNuclearFrechet/KotheNuclearFrechet` | 92 | Grothendieck–Pietsch Nuclearity for Köthe Echelon Fréchet Sequence Spaces |

### Categorical Nuclear Modules, Trace-Class Maps, and Sequential Colimits

`PaperLib.Condensed.Nuclear.BasicNuclearColimitDual.NuclearTraceColimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Nuclear/BasicNuclearColimitDual/NuclearTraceColimit.lean) · 75 public theorems · 9 definitions · 1,356 lines

This module develops Clausen–Scholze's categorical theory of dualizable objects and `κ`-nuclear objects in a closed symmetric monoidal category, built under standard Lean axioms on top of the canonical trace-class API (`CategoryTheory.MonoidalClosed.internalDual`, `dualTensorComparison`, `IsTraceClass`, `IsTraceClassClassifier`, and `IsBasicNuclear`).

**Main definitions**

- `PaperLib.Condensed.NuclearLiquidAccessible.realizeTraceClass`: realization map sending a global element `η : 𝟙_ C ⟶ internalDual X ⊗ Y` to the morphism `X ⟶ Y` it classifies.
- `PaperLib.Condensed.NuclearLiquidAccessible.IsDualizable`: dualizability predicate on objects of a monoidal category.
- `PaperLib.Condensed.NuclearLiquidAccessible.IsNuclearObject`: Clausen–Scholze `κ`-nuclearity via bijective realization for all `κ`-presentable test objects.
- `PaperLib.Condensed.NuclearLiquidAccessible.rapidDecayFactorialDiagram`, `PaperLib.Condensed.NuclearLiquidAccessible.intDoubleDiagram`: sequential diagrams in `ModuleCat.{0} ℤ` realizing a factorial rapid-decay colimit and `ℤ[1/2]`.

**Main results**

- `PaperLib.Condensed.NuclearLiquidAccessible.isTraceClass_id_iff_isDualizable`: equivalence between dualizability of `X` and `IsTraceClass (𝟙 X)`.
- `PaperLib.Condensed.NuclearLiquidAccessible.isTraceClassMorphism_idealComp_tensorClosed`: two-sided ideal, tensor product, zero-object, dualizable-factor, and dual stability of `IsTraceClass`.
- `PaperLib.Condensed.NuclearLiquidAccessible.isNuclearObject_compactUnit_traceClass_iff`: unit-hom trace-class characterization of `κ`-nuclear objects, together with closure under retracts, biproducts, colimits, `κ`-filtered colimits, and preserved limits/products.
- `PaperLib.Condensed.NuclearLiquidAccessible.basicNuclear_sequentialTraceColimit_isNuclear`: `ℵ₀`-nuclearity of cofinally trace-class sequential colimits (and compatibility with `IsBasicNuclear`).
- `PaperLib.Condensed.NuclearLiquidAccessible.nuclearObject_dualizable_iff_compact`: equivalence between dualizable objects and `κ`-presentable `κ`-nuclear objects.

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; [Scholze 2026](https://doi.org/10.48550/arxiv.2605.03655), *Lectures on Analytic Geometry*


### Categorical Trace-Class Morphisms, Basic Nuclear Sequences, and Nuclear Closure

`PaperLib.Condensed.Nuclear.BasicTraceNuclearModule.NuclearColimitClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Nuclear/BasicTraceNuclearModule/NuclearColimitClosure.lean) · 93 public theorems · 16 definitions · 1,354 lines

Develops categorical trace-class morphisms, categorical traces, basic nuclear sequences, and `P`-nuclear objects in symmetric monoidal closed categories (`dualObj`, `dualMap`, `dualTensorToIhom`, `IsTraceClassMorphism`, `traceOfWitness`, `traceClassInterleaver`, `IsBasicNuclearSequence`, `IsBasicNuclearObject`, `IsNuclearObject`, `IsIndBasicNuclearObject`), with dualizable trace comparison (`nuclearModule_dualizableEvaluation_trace`), closure (`nuclearObjects_colimitFiniteLimit_closed`), and `ModuleCat` separation witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`dualObj`, `dualObj_def`, `dualMap`, `dualMap_def`, `dualMap_id`, `dualMap_comp`, `dualTensorToIhom`, `dualTensorToIhom_def`, `uncurry_dualTensorToIhom`, `whiskerLeft_dualTensorToIhom_comp_ev`, `whiskerLeft_comp_dualTensorToIhom`, `dualMap_whiskerRight_comp_dualTensorToIhom`, `dualTensorToIhom_unit_right`, `dualTensorToIhom_unit_left_comp_unitIsoSelf`, `isIso_dualTensorToIhom_unit_left`, `IsTraceClassMorphism`, `isTraceClassMorphism_def`, `isTraceClassMorphism_iff`, `IsTraceClassMorphism.of_classifier`, `IsTraceClassMorphism.of_isIso_dualTensorToIhom`, `IsTraceClassMorphism.comp_right`, `IsTraceClassMorphism.comp_left`, `IsTraceClassMorphism.id_of_exactPairing`, `IsTraceClassMorphism.of_exactPairing_left`, `IsTraceClassMorphism.of_exactPairing_right`, `IsTraceClassMorphism.of_isDualizable_left`, `IsTraceClassMorphism.of_isDualizable_right`, `IsTraceClassMorphism.of_unit_left`, `IsTraceClassMorphism.of_unit_right`, `IsTraceClassMorphism.zero`, `IsTraceClassMorphism.neg`, `IsTraceClassMorphism.add`, `IsTraceClassMorphism.sub`, `dualTensorProduct`, `dualTensorProduct_def`, `IsTraceClassMorphism.tensorHom`, `traceOfWitness`, `traceOfWitness_def`, `traceOfWitness_comp_comm`, `nuclearModule_dualizableEvaluation_trace` …

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; [Scholze 2026](https://doi.org/10.48550/arxiv.2605.03655), *Lectures on Analytic Geometry*


### Rapidly Decreasing Sequence Spaces, Nuclear Diagonal Maps, and Absolutely $p$-Summing Operators

`PaperLib.Condensed.Nuclear.RapidDecaySpaces.NuclearPietschSumming` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Nuclear/RapidDecaySpaces/NuclearPietschSumming.lean) · 54 public theorems · 8 definitions · 1,205 lines

This module develops four interconnected foundational pillars for nuclear Fréchet sequence spaces and Banach operator ideals over `[RCLike 𝕜]` under standard Lean axioms:

1. **Grothendieck–Schwartz rapidly decreasing sequences $s(\mathbb{N})$**: realized as the $\lambda_0$-Köthe sequence space `KotheSeqSpace 𝕜 rapidDecayWeight 0`, with Fréchet completeness and continuous linear isomorphism onto the $\ell^1$-Köthe space.
2. **Grothendieck–Pietsch summability and quantitative nuclear linking maps**: direct proof that $\sum_{n=0}^\infty (1 + n)^{-2} \le 2$ and nuclear gauge bound `≤ 2` for step-two local linking maps.
3. **Trace-class / nuclear diagonal operators and $\ell^\infty \to \ell^1$ factorization**: `IsNuclearDiagonalMap`, `diagInftyToOne : ℓ^∞(ι, 𝕜) →L[𝕜] ℓ^1(ι, 𝕜)`, contractive inclusions `lpInclusionOfLe`, universal factorization of `lp.diagonalCLM`, and Tong's equivalence for `1 ≤ p < ∞`.
4. **Absolutely $p$-summing operators and Hilbert–Schmidt comparison**: `IsAbsolutelyPSumming`, ideal closure, exponent monotonicity, exact `p = 2` Hilbert–Schmidt identity, and the finite-dimensional dimension-exponent comparison for `1 ≤ p ≤ 2`.

**Main definitions**

- `PaperLib.Condensed.Nuclear.rapidDecayWeight`, `PaperLib.Condensed.Nuclear.RapidDecaySeq`, `PaperLib.Condensed.Nuclear.rapidDecaySeminorm`: the polynomial weight `(1 + n) ^ k`, the Grothendieck–Schwartz space $s(\mathbb{N}, \mathbb{K})$, and its generating seminorms.
- `PaperLib.Condensed.Nuclear.rapidDecaySeqEquivKoetheLpOne`: continuous linear isomorphism from `RapidDecaySeq 𝕜` onto `KoetheSpace 𝕜 (lp (fun _ : ℕ ↦ 𝕜) 1) rapidlyDecreasingMatrix`.
- `PaperLib.Condensed.Nuclear.IsNuclearDiagonalMap`, `PaperLib.Condensed.Nuclear.diagInftyToOne`, `PaperLib.Condensed.Nuclear.lpInclusionOfLe`: nuclear diagonal weights, canonical `ℓ^∞ → ℓ^1` diagonal operator, and contractive `ℓ^p` inclusions.
- `PaperLib.Condensed.Nuclear.IsAbsolutelyPSumming`: absolutely `p`-summing bounded linear operators (`T ∈ TauCeti.absolutelySummingOperators 𝕜 p E F`).

**Main results**

- `PaperLib.Condensed.Nuclear.mem_rapidDecaySeq_iff`, `PaperLib.Condensed.Nuclear.isNuclearSpace_rapidDecaySeq`: bounded-weight characterization and nuclear Fréchet property of `RapidDecaySeq 𝕜`.
- `PaperLib.Condensed.Nuclear.nuclearGauge_localLinking_rapidDecaySeminorm_le`, `PaperLib.Condensed.Nuclear.localLinking_rapidDecaySeminorm_mem_nuclearOperators`: step-two local linking maps on `RapidDecaySeq 𝕜` are nuclear with gauge at most `2`.
- `PaperLib.Condensed.Nuclear.lpDiagonal_factor_through_infty_one`, `PaperLib.Condensed.Nuclear.isNuclearDiagonalMap_iff_mem_nuclearOperators_lp`: universal factorization through `ℓ^∞ → ℓ^1` and characterization of nuclear diagonal operators on `ℓ^p`.
- `PaperLib.Condensed.Nuclear.summingENorm_two_eq_rpow_hilbertSchmidtEnergy`, `PaperLib.Condensed.Nuclear.summingENorm_le_finrank_mul_hilbertSchmidtNorm`: exact `p = 2` Hilbert–Schmidt identity and finite-dimensional `1 ≤ p ≤ 2` comparison.

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; [Diestel, Jarchow & Tonge 1995](https://doi.org/10.1017/cbo9780511526138), *Absolutely Summing Operators*; [Ryan 2002](https://doi.org/10.1007/978-1-4471-3903-4), *Introduction to Tensor Products of Banach Spaces*


### Grothendieck–Pietsch Nuclearity for Köthe Echelon Fréchet Sequence Spaces

`PaperLib.Condensed.Nuclear.TraceClassNuclearFrechet.KotheNuclearFrechet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Nuclear/TraceClassNuclearFrechet/KotheNuclearFrechet.lean) · 92 public theorems · 28 definitions · 1,364 lines

This module develops positive monotone Köthe sequence matrices (`KotheSequenceMatrix`), their echelon spaces `λ^1(A)`, `λ^∞(A)`, and `λ^0(A)` (`KotheL1Space`, `KotheLInftySpace`, `KotheC0Space`), Montel Heine–Borel compactness (`montelSpace_of_isNuclearSpace`) for canonical nuclear locally convex spaces (`IsNuclearSpace`), nuclearity and projective nuclear gauge of diagonal operators on `ℓ^1(ℕ, 𝕜)`, the Grothendieck–Pietsch nuclearity criterion via diagonal factorization of local connecting maps (`localCompletionEquivLp1`, `localLinking_conjugate_diagonal`, `nuclearGauge_localLinking_eq`, `grothendieckPietsch_nuclear_criterion`), rapid-decay and holomorphic power-series models (`rapidDecaySchwartzSeq_isNuclear`), and a canonical topological equivalence bridge to `KotheSeqSpace` (`KotheL1Space.equivKotheSeqSpace`), all under standard Lean axioms.

**Main declarations**

- `PaperLib.Condensed.NuclearLiquidSolid.KotheSequenceMatrix`, `.KotheL1Space`, `.KotheLInftySpace`, `.KotheC0Space`: positive monotone Köthe matrices over nonempty preorders and echelon spaces.
- `PaperLib.Condensed.NuclearLiquidSolid.montelSpace_of_isNuclearSpace`: Heine–Borel Montel compactness for complete polynormable `IsNuclearSpace` locally convex spaces.
- `PaperLib.Condensed.NuclearLiquidSolid.lpDiagonal_mem_nuclearOperators_iff`, `.nuclearGauge_lpDiagonal_eq`, `.grothendieckPietsch_nuclear_criterion`: exact diagonal nuclear gauge and Grothendieck–Pietsch criterion.
- `PaperLib.Condensed.NuclearLiquidSolid.KotheL1Space.equivKotheSeqSpace`, `.KotheSeqSpace_isNuclearSpace_iff`: canonical bridge to `KotheSeqSpace`.

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; Rudin 1991, *Functional Analysis*


