# Hochschild Cohomology

Area `PaperLib.RingTheory.HochschildCohomology` of DeepMind's PaperLib: 12 modules, 413 public theorems, 139 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BimoduleComplex` | 70 | Hochschild bimodule cohomology, character bimodules, and 2-cocycle extensions |
| `Cohomology` | 30 | Hochschild Differential and Graded Cohomology Algebra |
| `Defs` | 50 | Hochschild Cochain Complex and Cup Product |
| `Gerstenhaber` | 25 | Gerstenhaber Bracket on Hochschild Cochains and Split-Projection Counterexample |
| `LowDegree` | 14 | Low-Degree Hochschild Cohomology and Ground-Ring Cohomology |
| `NilpotenceIdeal` | 56 | The Homogeneous Nilpotence Ideal of a Graded Algebra |
| `Retraction` | 36 | Hochschild Cohomology Functoriality Along Split Projections |
| `SeparableVanishing` | 28 | Separable Vanishing and Low-Degree Identifications in Hochschild Bimodule Cohomology |
| `SnashallSolberg` | 22 | The Snashall--Solberg Conjecture and Symmetric Specializations |
| `StarCupProduct` | 38 | The star-cup product in Hochschild cohomology of `⋆`-algebras |
| `TrivialExtension` | 29 | Trivial Extensions and Symmetric Frobenius Structure |
| `TrivialExtensionSection` | 15 | Hochschild Cochain Section and Cohomological Surjectivity for Trivial Extensions |

### Hochschild bimodule cohomology, character bimodules, and 2-cocycle extensions

`PaperLib.RingTheory.HochschildCohomology.BimoduleComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HochschildCohomology/BimoduleComplex.lean) · 70 public theorems · 24 definitions · 1,413 lines

This module packages `TauCeti.hochschildBimoduleCoboundary R A M n` into a cochain complex `HochschildCohomology.hochschildBimoduleCochainComplex` and its cohomology `HochschildCohomology.hochschildBimoduleCohomology` in `ModuleCat R`, together with low-degree identifications in degrees `0` and `1`, non-overlapping bimodule wrappers `HochschildCohomology.CharacterBimodule` and `HochschildCohomology.RepCharacterBimodule`, functorial pullback along character-preserving algebra homomorphisms, normalization of `2`-cocycles with coefficients in `CharacterBimodule ε R`, and the Bichon--Franz--Gerhold 2-cocycle splitting criterion (Lemma 5.4).

**Main definitions**

- `HochschildCohomology.hochschildBimoduleCocycles`, `HochschildCohomology.hochschildBimoduleCoboundaries`: submodules of Hochschild bimodule cocycles and coboundaries.
- `HochschildCohomology.hochschildBimoduleCochainComplex`, `HochschildCohomology.hochschildBimoduleCohomology`: the cochain complex of `M`-valued multilinear cochains and its cohomology `Hⁿ(A, M)`.
- `HochschildCohomology.hochschildBimoduleCohomology.mk`, `HochschildCohomology.hochschildBimoduleCohomology.desc`, `HochschildCohomology.hochschildBimoduleCohomology.descSemilinear`: cohomology classes and universal linear/semilinear descent from cocycles.
- `HochschildCohomology.hochschildBimoduleCohomologyOneEquivCocycles`: identification `H¹(A, M) ≃ₗ[R] Z¹(A, M)` for symmetric bimodules.
- `HochschildCohomology.CharacterBimodule`, `HochschildCohomology.RepCharacterBimodule`: non-overlapping type wrappers endowing an `R`-module with character and `(α, ε)`-representation bimodule structures.
- `HochschildCohomology.hochschildBimoduleCochainsComap`, `HochschildCohomology.hochschildBimoduleCohomologyComap`: contravariant functoriality for character-preserving algebra homomorphisms.
- `HochschildCohomology.normalizedTwoCocycleSub`: canonical normalized representative of a `2`-cocycle in `CharacterBimodule ε R`.
- `HochschildCohomology.characterExtensionLinearMap`, `HochschildCohomology.characterExtension`: the `3 × 3` block-upper-triangular matrix representation associated to a normalized `2`-cocycle and linear map `s`.

**Main results**

- `HochschildCohomology.mem_hochschildBimoduleCocycles_zero_iff`: degree-`0` cocycles are centralizer elements.
- `HochschildCohomology.mem_hochschildBimoduleCoboundaries_one_iff`, `HochschildCohomology.hochschildBimoduleCoboundaries_one_eq_bot_of_comm`: degree-`1` coboundaries are inner derivations and vanish for symmetric bimodules.
- `HochschildCohomology.hochschildBimoduleCoboundary_comap`: pullback commutes with the coboundary.
- `HochschildCohomology.mem_cocycles_two_map_one_left`, `HochschildCohomology.mem_cocycles_two_map_one_right`: a `2`-cocycle in `CharacterBimodule ε R` vanishing at `(1, 1)` vanishes on `(1, a)` and `(a, 1)`.
- `HochschildCohomology.isAlgHom_characterExtension_neg_iff`: Bichon--Franz--Gerhold Lemma 5.4 characterizing when `characterExtensionLinearMap` is a unital algebra homomorphism.

**Sources**: [Witherspoon 2019](https://doi.org/10.1090/gsm/204), *Hochschild Cohomology for Algebras*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Cartan & Eilenberg 1956](https://doi.org/10.1515/9781400883844), *Homological Algebra*; [Hochschild 1945](https://doi.org/10.2307/1969145), *On the Cohomology Groups of an Associative Algebra*; [Bichon, Franz & Gerhold 2017](https://doi.org/10.48550/arxiv.1704.00589), *Homological properties of quantum permutation algebras*


### Hochschild Differential and Graded Cohomology Algebra

`PaperLib.RingTheory.HochschildCohomology.Cohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HochschildCohomology/Cohomology.lean) · 30 public theorems · 9 definitions · 635 lines

This file equips `RingTheory.HochschildComplex R Λ` with the Koszul-signed Hochschild differential `RingTheory.hochschildDifferential R Λ`, proves that it defines a differential graded `R`-algebra (`RingTheory.isDGAlgebra_hochschildComplex`), and constructs the graded Hochschild cohomology algebra `RingTheory.HochschildCohomology R Λ` along with its degreewise API `RingTheory.HochschildCohomologyDeg R Λ n`.

**Main definitions**

- `RingTheory.hochschildCoboundaryDeg`, `RingTheory.hochschildDifferential`: the Hochschild differential in degree `n` and on the full complex.
- `RingTheory.hochschildCoboundariesDeg`: submodule of degree-`n` coboundaries.
- `RingTheory.HochschildCohomology`, `RingTheory.hochschildCohomologyGrading`, `RingTheory.HochschildCohomologyDeg`: the graded cohomology algebra and its degree-`n` modules.
- `RingTheory.HochschildCohomology.mkDeg`, `RingTheory.HochschildCohomology.gradingEquivDeg`: homogeneous cohomology classes and identification of the degree-`n` graded piece with `HochschildCohomologyDeg`.

**Main results**

- `RingTheory.hochschildCoboundaryDeg_apply`, `RingTheory.hochschildCoboundaryDeg_comp`, `RingTheory.hochschildCoboundaryDeg_cupProduct`: explicit formula, square-zero, and graded Leibniz rule for the degreewise coboundary.
- `RingTheory.hochschildDifferential_of_mul_of`, `RingTheory.isDGAlgebra_hochschildComplex`: the Hochschild cochain complex is a differential graded `R`-algebra.
- `RingTheory.HochschildCohomology.mkDeg_mem_grading`, `RingTheory.HochschildCohomology.mkDeg_eq_zero_iff`, `RingTheory.HochschildCohomology.mkDeg_one`, `RingTheory.HochschildCohomology.mkDeg_cupProduct`, `RingTheory.HochschildCohomology.exists_mkDeg_of_mem_grading`, `RingTheory.HochschildCohomology.eq_zero_of_mem_grading_negSucc`: homogeneous class API.

**Sources**: [Witherspoon 2019](https://doi.org/10.1090/gsm/204), *Hochschild Cohomology for Algebras*; [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Hochschild 1945](https://doi.org/10.2307/1969145), *On the Cohomology Groups of an Associative Algebra*; [Gerstenhaber 1963](https://doi.org/10.2307/1970343), *The Cohomology Structure of an Associative Ring*


### Hochschild Cochain Complex and Cup Product

`PaperLib.RingTheory.HochschildCohomology.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HochschildCohomology/Defs.lean) · 50 public theorems · 14 definitions · 617 lines

This file defines the Hochschild cochains `RingTheory.HochschildCochain R Λ n` of an associative `R`-algebra `Λ` with coefficients in itself, the cup product making the direct sum `RingTheory.HochschildComplex R Λ := ⨁ n, RingTheory.HochschildCochain R Λ n` an externally and internally `ℤ`-graded `R`-algebra (`RingTheory.hochschildGrading R Λ`).

**Main definitions**

- `RingTheory.HochschildCochain`: `n`-cochains of an algebra `Λ` over `R` with coefficients in `Λ`.
- `RingTheory.HochschildCochain.piTensorEquiv`: identification of `n`-cochains with linear maps out of `PiTensorProduct R (fun _ : Fin n ↦ Λ)`.
- `RingTheory.HochschildCochain.one`, `RingTheory.HochschildCochain.cupProduct`, `RingTheory.HochschildCochain.cupProductHom`: unit and associative cup product on cochains, inducing `DirectSum.GRing` and `DirectSum.GAlgebra`.
- `RingTheory.HochschildComplex`: the Hochschild cochain complex `⨁ n, HochschildCochain R Λ n`.
- `RingTheory.hochschildGrading`: the internal `ℤ`-grading of `HochschildComplex R Λ`.

**Sources**: [Witherspoon 2019](https://doi.org/10.1090/gsm/204), *Hochschild Cohomology for Algebras*; [Cartan & Eilenberg 1956](https://doi.org/10.1515/9781400883844), *Homological Algebra*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Hochschild 1945](https://doi.org/10.2307/1969145), *On the Cohomology Groups of an Associative Algebra*; [Gerstenhaber 1963](https://doi.org/10.2307/1970343), *The Cohomology Structure of an Associative Ring*


### Gerstenhaber Bracket on Hochschild Cochains and Split-Projection Counterexample

`PaperLib.RingTheory.HochschildCohomology.Gerstenhaber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HochschildCohomology/Gerstenhaber.lean) · 25 public theorems · 18 definitions · 872 lines

This module constructs the Gerstenhaber circle insertion `∘` and graded bracket `[-, -]` on `RingTheory.HochschildCochain`, proves that the `(1, 0)`-bracket descends to a bilinear map `HH¹(Λ) →ₗ[R] HH⁰(Λ) →ₗ[R] HH⁰(Λ)`, and builds an explicit counterexample over every nontrivial commutative ring `R` demonstrating that a split cohomology retraction need not preserve the Gerstenhaber bracket.

**Main definitions**

- `RingTheory.HochschildCochain.insertSlice`, `RingTheory.HochschildCochain.circleInsert`, `RingTheory.HochschildCochain.gerstenhaberBracket`: Gerstenhaber circle insertion and bracket on Hochschild cochains.
- `RingTheory.gerstenhaberBracketOneZero`: the descended `(1, 0)`-Gerstenhaber bracket `HH¹ × HH⁰ → HH⁰`.
- `RingTheory.GerstenhaberCounterexampleBase`, `RingTheory.GerstenhaberCounterexampleExt`, `RingTheory.gerstenhaberCounterexampleZeroCocycle`, `RingTheory.gerstenhaberCounterexampleOneCocycle`: the trivial-extension counterexample over any commutative ring `R`.

**Main results**

- `RingTheory.hochschildCoboundaryDeg_gerstenhaberBracket_one_zero`, `RingTheory.gerstenhaberBracket_one_zero_of_mem_coboundaries`: cocycle and coboundary properties for the `(1, 0)`-Gerstenhaber bracket.
- `RingTheory.retractMap_gerstenhaberBracket_ne_counterexample`, `RingTheory.cohomologyRetractDegHom_gerstenhaberBracketOneZero_ne`: failure of cohomology retractions to preserve the `(1, 0)`-Gerstenhaber bracket over every nontrivial commutative ring.

**Sources**: [Witherspoon 2019](https://doi.org/10.1090/gsm/204), *Hochschild Cohomology for Algebras*; [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Gerstenhaber 1963](https://doi.org/10.2307/1970343), *The Cohomology Structure of an Associative Ring*; [Assem, Gatica, Schiffler & Taillefer 2015](https://doi.org/10.1016/j.jpaa.2015.11.015), *Hochschild cohomology of relation extension algebras*


### Low-Degree Hochschild Cohomology and Ground-Ring Cohomology

`PaperLib.RingTheory.HochschildCohomology.LowDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HochschildCohomology/LowDegree.lean) · 14 public theorems · 9 definitions · 429 lines

This module identifies degree-zero Hochschild cohomology `HH⁰(Λ)` with the center of `Λ`, degree-one cocycles and cohomology `HH¹(Λ)` with bimodule and outer derivations (and `Derivation R Λ Λ` when `Λ` is commutative), and proves that `HH^*(R) ≃ₐ[R] R` for any commutative ground ring `R`.

**Main definitions**

- `RingTheory.HochschildCohomology.centerEquivKerZero`, `RingTheory.HochschildCohomology.centerEquivDegZero`, `RingTheory.HochschildCohomology.centerEquivGradingZero`, `RingTheory.HochschildCohomology.centerAlgEquivGradeZero`: degree-zero center identifications.
- `RingTheory.HochschildCohomology.kerOneEquivBimoduleDerivation`, `RingTheory.HochschildCohomology.commEquivDegZero`, `RingTheory.HochschildCohomology.derivationEquivDegOne`: degree-one derivation and commutative identifications.
- `RingTheory.hochschildCohomologyDegSelfZero`, `RingTheory.hochschildCohomologySelfAlgEquiv`: cohomology of the ground ring `R`.

**Main results**

- `RingTheory.hochschildCoboundaryDeg_ofSubsingleton_bimoduleDerivation`, `RingTheory.HochschildCohomology.mem_coboundariesDeg_one_iff`: cocycle and coboundary characterizations in degree `1`.
- `RingTheory.hochschildCoboundaryDeg_zero_eq_zero`, `RingTheory.hochschildCoboundariesDeg_one_eq_bot`: vanishing in degrees `0` and `1` for commutative algebras.
- `RingTheory.subsingleton_hochschildCohomologyDeg_self_succ`: vanishing of positive-degree Hochschild cohomology of the ground ring `R`.

**Sources**: [Witherspoon 2019](https://doi.org/10.1090/gsm/204), *Hochschild Cohomology for Algebras*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Cartan & Eilenberg 1956](https://doi.org/10.1515/9781400883844), *Homological Algebra*; [Hochschild 1945](https://doi.org/10.2307/1969145), *On the Cohomology Groups of an Associative Algebra*


### The Homogeneous Nilpotence Ideal of a Graded Algebra

`PaperLib.RingTheory.HochschildCohomology.NilpotenceIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HochschildCohomology/NilpotenceIdeal.lean) · 56 public theorems · 14 definitions · 932 lines

This module develops the two-sided ideal generated by homogeneous nilpotent elements in an arbitrary (possibly noncommutative) internally graded ring or `R`-algebra, its quotient graded algebra, functoriality along graded algebra homomorphisms, the universal property and quotient isomorphism onto targets without nonzero homogeneous nilpotents, and the finite-type contrapositive along surjective graded morphisms.

**Main declarations**

- `GradedAlgebra.homogeneousNilpotents`, `GradedAlgebra.mem_homogeneousNilpotents_iff`, `GradedAlgebra.homogeneousNilpotentIdeal`, `GradedAlgebra.homogeneousNilpotentIdeal_def`, `GradedAlgebra.isHomogeneous_homogeneousNilpotentIdeal`: the set of homogeneous nilpotent elements and the homogeneous two-sided ideal `𝒩` it generates.
- `GradedAlgebra.ModHomogeneousNilpotent`, `GradedAlgebra.modHomogeneousNilpotentGrading`, `GradedAlgebra.instGradedAlgebraModHomogeneousNilpotent`, `GradedAlgebra.quotientMkModNil`, `GradedAlgebra.quotientMkModNil_apply`, `GradedAlgebra.quotientMkModNil_surjective`, `GradedAlgebra.ker_quotientMkModNil`: the quotient `A ⧸ 𝒩`, its induced `GradedAlgebra` structure, and the canonical graded quotient homomorphism.
- `GradedAlgebra.homogeneousNilpotentIdeal_le_comap`, `GradedAlgebra.mapModHomogeneousNilpotent`, `GradedAlgebra.mapModHomogeneousNilpotent_mk`, `GradedAlgebra.mapModHomogeneousNilpotent_id`, `GradedAlgebra.mapModHomogeneousNilpotent_comp`, `GradedAlgebra.mapModHomogeneousNilpotent_surjective`, `GradedAlgebra.equivModHomogeneousNilpotent`, `GradedAlgebra.not_finiteType_modHomogeneousNilpotent_of_surjective`: functoriality on `ModHomogeneousNilpotent`, surjectivity preservation, and finite-type contrapositive.
- `GradedAlgebra.homogeneousNilpotentIdeal_le_ker`, `GradedAlgebra.homogeneousNilpotentIdeal_le_ker_of_isReduced`, `GradedAlgebra.descModHomogeneousNilpotent`, `GradedAlgebra.gradedAlgEquivOfKerModHomogeneousNilpotent`, `GradedAlgebra.gradedAlgEquivOfKerModHomogeneousNilpotentOfIsReduced`: universal property and graded quotient isomorphism onto targets with no nonzero homogeneous nilpotents (and `[IsReduced]` targets).
- `GradedAlgebra.homogeneousNilpotentIdeal_eq_bot_of_isReduced`, `GradedAlgebra.modHomogeneousNilpotentEquivSelfOfIsReduced`, `GradedAlgebra.dualNumberFstGradedAlgHom`, `GradedAlgebra.dualNumberModNilEquiv`, `GradedAlgebra.dualNumber_rat_homogeneousNilpotent_witness`, `GradedAlgebra.polynomial_rat_homogeneousNilpotent_witness`, `GradedAlgebra.mvPolynomial_dualNumber_rat_not_finiteType_witness`, `GradedAlgebra.matrix_two_rat_homogeneousNilpotent_witness`: general reduced identification and `[Nontrivial]` witnesses on `DualNumber ℚ`, `ℚ[X]`, `MvPolynomial ℕ (DualNumber ℚ)`, and noncommutative `Matrix (Fin 2) (Fin 2) ℚ`.

**Sources**: [Witherspoon 2019](https://doi.org/10.1090/gsm/204), *Hochschild Cohomology for Algebras*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Snashall & Solberg 2004](https://doi.org/10.1112/s002461150301459x), *Support varieties and Hochschild cohomology rings*; [Snashall 2008](https://doi.org/10.48550/arxiv.0811.4506), *Support varieties and the Hochschild cohomology ring modulo nilpotence*


### Hochschild Cohomology Functoriality Along Split Projections

`PaperLib.RingTheory.HochschildCohomology.Retraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HochschildCohomology/Retraction.lean) · 36 public theorems · 7 definitions · 612 lines

This module develops cochain-level and cohomology-level functoriality of Hochschild cohomology along split `R`-algebra retractions `(p : Γ →ₐ[R] Λ, ι : Λ →ₐ[R] Γ)` satisfying `p ∘ ι = id`, showing that pullback-pushforward induces a differential graded algebra homomorphism on cochains, a graded algebra homomorphism on Hochschild cohomology, and a graded homomorphism modulo the homogeneous nilpotence ideal (as well as graded algebra equivalences from algebra equivalences).

**Main definitions**

- `RingTheory.HochschildCochain.retractMap`: cochain retraction `HochschildCochain R Γ n →ₗ[R] HochschildCochain R Λ n` along `(p, ι)`.
- `RingTheory.cochainRetractComplexHom`: the differential graded algebra morphism `HochschildComplex R Γ → HochschildComplex R Λ` induced by a retraction `p ∘ ι = id`.
- `RingTheory.cohomologyRetractHom`, `RingTheory.cohomologyRetractDegHom`, `RingTheory.cohomologyRetractModNilHom`: induced maps on graded Hochschild cohomology, degree-`n` cohomology modules, and cohomology modulo the homogeneous nilpotence ideal.
- `RingTheory.cohomologyAlgEquivOfAlgEquiv`: graded algebra equivalence on Hochschild cohomology induced by an `R`-algebra equivalence.

**Main results**

- `RingTheory.HochschildCochain.retractMap_cupProduct`, `RingTheory.HochschildCochain.retractMap_coboundary`: compatibility of cochain retraction with the cup product and coboundary.
- `RingTheory.cohomologyRetractHom_mkDeg`, `RingTheory.cohomologyRetractDegHom_mk`: action of cohomology retraction on cocycle classes.
- `RingTheory.cohomologyRetractModNilHom_surjective`, `RingTheory.not_finiteType_modHomogeneousNilpotent_of_cohomologyRetract_surjective`: transfer of surjectivity and non-finite-generation modulo homogeneous nilpotents.

**Sources**: [Witherspoon 2019](https://doi.org/10.1090/gsm/204), *Hochschild Cohomology for Algebras*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Assem, Gatica, Schiffler & Taillefer 2015](https://doi.org/10.1016/j.jpaa.2015.11.015), *Hochschild cohomology of relation extension algebras*; [Happel 1989](https://doi.org/10.1007/bfb0084073), *Hochschild cohomology of finite-dimensional algebras*; [Snashall 2008](https://doi.org/10.48550/arxiv.0811.4506), *Support varieties and the Hochschild cohomology ring modulo nilpotence*


### Separable Vanishing and Low-Degree Identifications in Hochschild Bimodule Cohomology

`PaperLib.RingTheory.HochschildCohomology.SeparableVanishing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HochschildCohomology/SeparableVanishing.lean) · 28 public theorems · 14 definitions · 785 lines

Building directly on the Hochschild bimodule cochain complex `HochschildCohomology.hochschildBimoduleCochainComplex` and cohomology `HochschildCohomology.hochschildBimoduleCohomology` from `PaperLib.RingTheory.HochschildCohomology.BimoduleComplex`, this module establishes low-degree identifications in degrees `0` and `1`, constructs an explicit contracting homotopy from any enveloping element `z : A ⊗[R] Aᵐᵒᵖ`, and proves positive-degree Hochschild vanishing for associative separable algebras and matrix algebras.

**Main definitions**

- `HochschildCohomology.hochschildBimoduleCenter`, `HochschildCohomology.hochschildBimoduleCocyclesZeroCenterEquiv`, `HochschildCohomology.hochschildBimoduleCohomology.degreeZeroEquiv`: bimodule center `Mᴬ` and identification `H⁰(A, M) ≃ₗ[R] Mᴬ`.
- `HochschildCohomology.hochschildBimoduleDerivationSubmodule`, `HochschildCohomology.hochschildBimoduleInnerDerivationMap`, `HochschildCohomology.hochschildBimoduleInnerDerivationSubmodule`, `HochschildCohomology.hochschildBimoduleInnerInDerivationSubmodule`, `HochschildCohomology.hochschildBimoduleCocyclesOneEquiv`, `HochschildCohomology.hochschildBimoduleCohomology.degreeOneEquiv`: derivation and inner derivation submodules and identification `H¹(A, M) ≃ₗ[R] Der_R(A, M) ⧸ InnDer_R(A, M)`.
- `HochschildCohomology.separableHomotopyAux`, `HochschildCohomology.separableHomotopy`: enveloping contracting homotopy `Cⁿ⁺¹(A, M) →ₗ[R] Cⁿ(A, M)`.
- `HochschildCohomology.hochschildBimoduleCohomologyZeroSelfEquiv`: canonical equivalence `H⁰(R, R) ≃ₗ[R] R`.

**Main results**

- `HochschildCohomology.coboundary_separableHomotopy_add_separableHomotopy_coboundary`, `HochschildCohomology.coboundary_separableHomotopy_add`: general enveloping homotopy identity and contracting homotopy equation `δₙ (sₙ ω) + sₙ₊₁ (δₙ₊₁ ω) = ω` for an enveloping separability idempotent.
- `HochschildCohomology.subsingleton_hochschildBimoduleCohomology_of_isAssociativeSeparable`, `HochschildCohomology.subsingleton_hochschildBimoduleCohomology_matrix`: vanishing of `Hⁿ(A, M)` for `n ≥ 1` over associative separable algebras and matrix algebras `Matrix ι ι R`.
- `HochschildCohomology.nontrivial_hochschildBimoduleCohomology_zero_self`, `HochschildCohomology.nontrivial_hochschildBimoduleCohomology_zero_matrix`, `HochschildCohomology.nontrivial_hochschildBimoduleCohomology_one_polynomial`: sharpness witnesses in degrees `0` and `1`.

**Sources**: [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras Over Commutative Rings*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Witherspoon 2019](https://doi.org/10.1090/gsm/204), *Hochschild Cohomology for Algebras*; [Cartan & Eilenberg 1956](https://doi.org/10.1515/9781400883844), *Homological Algebra*; [Hochschild 1945](https://doi.org/10.2307/1969145), *On the Cohomology Groups of an Associative Algebra*


### The Snashall--Solberg Conjecture and Symmetric Specializations

`PaperLib.RingTheory.HochschildCohomology.SnashallSolberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HochschildCohomology/SnashallSolberg.lean) · 22 public theorems · 8 definitions · 435 lines

This module formalizes the Snashall--Solberg finite-generation conjecture for Hochschild cohomology rings modulo homogeneous nilpotent elements (`RingTheory.SnashallSolbergConjecture`), together with its self-injective (`RingTheory.SnashallSolbergSelfInjectiveConjecture`) and symmetric (`RingTheory.SnashallSolbergSymmetricConjecture`) specializations over a field `K`.

**Main definitions**

- `RingTheory.SnashallSolbergConjecture`, `RingTheory.SnashallSolbergSelfInjectiveConjecture`, `RingTheory.SnashallSolbergSymmetricConjecture`: the general, self-injective, and symmetric Snashall--Solberg conjectures over a field `K`, with `_def` and `_iff` APIs.

**Main results**

- `RingTheory.SnashallSolbergConjecture.to_selfInjective`, `RingTheory.SnashallSolbergSelfInjectiveConjecture.to_symmetric`, `RingTheory.SnashallSolbergConjecture.to_symmetric`: implication hierarchy among the variants.
- `RingTheory.algebraFiniteType_modHomogeneousNilpotent_of_algEquiv`, `RingTheory.algebraFiniteType_modHomogeneousNilpotent_iff_of_algEquiv`: universe-polymorphic invariance under `R`-algebra equivalence.
- `RingTheory.not_snashallSolbergConjecture_of_not_finiteType`, `RingTheory.not_snashallSolbergSelfInjectiveConjecture_of_not_finiteType`, `RingTheory.not_snashallSolbergSymmetricConjecture_of_not_finiteType`, `RingTheory.not_snashallSolbergSymmetricConjecture_of_base_not_finiteType`, `RingTheory.not_snashallSolbergSelfInjectiveConjecture_of_base_not_finiteType`, `RingTheory.not_snashallSolbergConjecture_of_base_not_finiteType`, `RingTheory.trivialExtension_symmetricCounterexample_of_base_not_finiteType`: refutation criteria across arbitrary universes and trivial-extension counterexample upgrades.
- `RingTheory.algebraFiniteType_hochschildCohomology_self`, `RingTheory.algebraFiniteType_modHomogeneousNilpotent_hochschildCohomology_self`, `RingTheory.isReduced_hochschildCohomology_self`, `RingTheory.hochschildCohomologySelfModNilAlgEquiv`, `RingTheory.isSymmetricFrobeniusFunctional_id`: unconditional ground-ring finite-type theorems and field base case.

**Sources**: [Witherspoon 2019](https://doi.org/10.1090/gsm/204), *Hochschild Cohomology for Algebras*; [Snashall & Solberg 2004](https://doi.org/10.1112/s002461150301459x), *Support varieties and Hochschild cohomology rings*; [Erdmann, Holloway, Snashall et al. 2004](https://doi.org/10.1007/s10977-004-0838-7), *Support Varieties for Selfinjective Algebras*; [Snashall 2008](https://doi.org/10.48550/arxiv.0811.4506), *Support varieties and the Hochschild cohomology ring modulo nilpotence*; [Assem, Gatica, Schiffler & Taillefer 2015](https://doi.org/10.1016/j.jpaa.2015.11.015), *Hochschild cohomology of relation extension algebras*


### The star-cup product in Hochschild cohomology of `⋆`-algebras

`PaperLib.RingTheory.HochschildCohomology.StarCupProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HochschildCohomology/StarCupProduct.lean) · 38 public theorems · 9 definitions · 887 lines

For a unital complex `⋆`-algebra `A`, a `⋆`-representation `π : A →⋆ₐ[ℂ] (H →L[ℂ] H)` on a complex Hilbert space `H`, and a `⋆`-character `ε : A →⋆ₐ[ℂ] ℂ`, this module equips `H` with the `(π, ε)`-bimodule structure `HochschildCohomology.HilbertRepBimodule π ε` and constructs the sesquilinear star-cup product pairing `∪⋆ : H¹(A, H_{π,ε}) →ₗ⋆[ℂ] H¹(A, H_{π,ε}) →ₗ[ℂ] H²(A, ℂ_ε)` given on `1`-cocycles `(η₁, η₂)` by `(η₁ ∪⋆ η₂)(x, y) = ⟪η₁(x⋆), η₂(y)⟫_ℂ`.

**Main definitions**

- `HochschildCohomology.continuousLinearMapToEndHom`: algebra embedding `(H →L[ℂ] H) →ₐ[ℂ] Module.End ℂ H`.
- `HochschildCohomology.HilbertRepBimodule`: Hilbert-space `(π, ε)`-bimodule wrapping `HochschildCohomology.RepCharacterBimodule`.
- `HochschildCohomology.starCupProductCochain`, `HochschildCohomology.starCupProductCochainSesquilinear`: the cochain-level star-cup product `(x, y) ↦ ⟪η₁(x⋆), η₂(y)⟫_ℂ`.
- `HochschildCohomology.starCupProduct`: the induced sesquilinear cup product `H¹(A, H_{π,ε}) →ₗ⋆[ℂ] H¹(A, H_{π,ε}) →ₗ[ℂ] H²(A, ℂ_ε)`.

**Main results**

- `HochschildCohomology.starCupProductCochain_mem_cocycles`: the star-cup product of `1`-cocycles is a `2`-cocycle in `CharacterBimodule ε.toAlgHom ℂ`.
- `HochschildCohomology.starCupProductCochain_mem_coboundaries_left`, `HochschildCohomology.starCupProductCochain_mem_coboundaries_right`: the star-cup product of a `1`-cocycle with a `1`-coboundary (on either side) is a `2`-coboundary.
- `HochschildCohomology.starCupProductCochain_self_apply_star`, `HochschildCohomology.starCupProductCochain_self_eq_zero_iff`: positivity and non-degeneracy `(η ∪⋆ η)(x⋆, x) = ‖η(x)‖² ≥ 0`.
- `HochschildCohomology.starCupProduct_self_apply_eq_zero_of_sq_eq`: cohomological descent of positivity on elements satisfying `x⋆ = x` and `x * x = (2 * ε x) • x`.
- `HochschildCohomology.coboundary_commutator_eq_zero`: commutator pairing invariance on `H²` for commuting elements.

**Sources**: [Witherspoon 2019](https://doi.org/10.1090/gsm/204), *Hochschild Cohomology for Algebras*; [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Bichon, Franz & Gerhold 2017](https://doi.org/10.48550/arxiv.1704.00589), *Homological properties of quantum permutation algebras*


### Trivial Extensions and Symmetric Frobenius Structure

`PaperLib.RingTheory.HochschildCohomology.TrivialExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HochschildCohomology/TrivialExtension.lean) · 29 public theorems · 6 definitions · 353 lines

Let `R` be a commutative ring and `Λ` an associative unital `R`-algebra. Its **trivial extension** by its `R`-linear dual bimodule `RingTheory.TrivialExtensionDual R Λ` (wrapping `Λ →ₗ[R] R` with bimodule actions `(a • f) x = f (x * a)` and `(op b • f) x = f (b * x)`) is `RingTheory.TrivialExtension R Λ := TrivSqZeroExt Λ (RingTheory.TrivialExtensionDual R Λ)`.

**Main definitions**

- `RingTheory.TrivialExtensionDual`, `RingTheory.TrivialExtensionDual.linearEquivDual`: wrapped dual bimodule and `R`-linear equivalence with `Module.Dual R Λ`.
- `RingTheory.TrivialExtension`, `RingTheory.TrivialExtension.fstHom`, `RingTheory.TrivialExtension.inlAlgHom`: trivial extension algebra and split projection/inclusion.
- `RingTheory.TrivialExtension.frobeniusFunctional`: the trace functional `x ↦ x.snd 1`.

**Main results**

- `RingTheory.TrivialExtension.fstHom_comp_inlAlgHom`, `RingTheory.TrivialExtension.frobeniusFunctional_mul`, `RingTheory.TrivialExtension.isFrobeniusFunctional_frobeniusFunctional`, `RingTheory.TrivialExtension.isSymmetricFrobeniusFunctional_frobeniusFunctional`, `RingTheory.TrivialExtension.isQuasiFrobenius_trivialExtension`, `RingTheory.TrivialExtension.isSelfInjective_trivialExtension`.

**Sources**: [Fossum, Griffith & Reiten 1975](https://doi.org/10.1007/bfb0065404), *Trivial Extensions of Abelian Categories*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Witherspoon 2019](https://doi.org/10.1090/gsm/204), *Hochschild Cohomology for Algebras*; [Hughes & Waschbüsch 1983](https://doi.org/10.1112/plms/s3-46.2.347), *Trivial Extensions of Tilted Algebras*


### Hochschild Cochain Section and Cohomological Surjectivity for Trivial Extensions

`PaperLib.RingTheory.HochschildCohomology.TrivialExtensionSection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HochschildCohomology/TrivialExtensionSection.lean) · 15 public theorems · 7 definitions · 1,213 lines

This module constructs the explicit `R`-linear cochain section `RingTheory.TrivialExtension.cochainSection R Λ n` of `HochschildCochain.retractMap`, proves that it is a chain map commuting with `hochschildCoboundaryDeg`, and deduces surjectivity of `cohomologyRetractHom` and `cohomologyRetractModNilHom` from `HH^*(TrivialExtension R Λ)` to `HH^*(Λ)` over any commutative ring `R`, together with transfer of non-finite-generation modulo nilpotence and concrete witnesses over `ℚ` and `Matrix (Fin 2) (Fin 2) ℚ`.

**Main definitions**

- `RingTheory.TrivialExtension.rotInsert`: cyclic insertion into an `n`-tuple.
- `RingTheory.TrivialExtension.cochainSection`: explicit `R`-linear cochain section of `HochschildCochain.retractMap (fstHom R Λ) (inlAlgHom R Λ) n`.

**Main results**

- `RingTheory.TrivialExtension.retractMap_cochainSection`, `RingTheory.TrivialExtension.hochschildCoboundaryDeg_cochainSection`: cochain section and coboundary compatibility.
- `RingTheory.TrivialExtension.cohomologyRetractHom_trivialExtension_surjective`, `RingTheory.TrivialExtension.cohomologyRetractDegHom_trivialExtension_surjective`, `RingTheory.TrivialExtension.cohomologyRetractModNilHom_trivialExtension_surjective`, `RingTheory.TrivialExtension.not_finiteType_trivialExtension_modNil_of_not_finiteType`: surjectivity on Hochschild cohomology and non-finite-generation transfer.
- `RingTheory.TrivialExtension.trivialExtension_rat_witness`, `RingTheory.TrivialExtension.trivialExtension_matrix_two_rat_witness`: concrete finite-dimensional symmetric Frobenius witnesses.

**Sources**: [Fossum, Griffith & Reiten 1975](https://doi.org/10.1007/bfb0065404), *Trivial Extensions of Abelian Categories*; [Witherspoon 2019](https://doi.org/10.1090/gsm/204), *Hochschild Cohomology for Algebras*; [Assem, Gatica, Schiffler & Taillefer 2015](https://doi.org/10.1016/j.jpaa.2015.11.015), *Hochschild cohomology of relation extension algebras*; [Snashall 2008](https://doi.org/10.48550/arxiv.0811.4506), *Support varieties and the Hochschild cohomology ring modulo nilpotence*


