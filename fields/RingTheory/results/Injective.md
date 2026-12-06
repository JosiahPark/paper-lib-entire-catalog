# Injective

Area `PaperLib.RingTheory.Injective` of DeepMind's PaperLib: 16 modules, 437 public theorems, 159 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EssentialMatlisHull/BaerInjectiveHull` | 65 | Baer's Criterion, Divisible Modules, Essential Extensions, Injective Hulls, Bass–Papp & Matlis |
| `GreenleesAbelianModelAT/BorelSplicedModel` | 4 | Two-Stratum Polynomial Borel Euler-Spliced Category, Global Dimension, and Rank-`2` Collapse |
| `GreenleesAbelianModelAT/CircleComponentBaer` | 4 | Circle Component Submodules, Idempotent Decomposition, and Baer Extension |
| `GreenleesAbelianModelAT/CircleTorsionInjectives` | 1 | Rank-`1` Circle Torsion-Splicing Category and Divisible Torsion Injectives |
| `GreenleesAbelianModelAT/CircleTorsionResolutions` | 1 | Length-`1` Injective Resolutions in the Circle Torsion-Splicing Category |
| `GreenleesAbelianModelAT/CircleTorsionSplicing` | 4 | Rank-`1` Circle Torsion-Splicing Sphere `Ext¹` Calculation and Global Dimension `1` |
| `GreenleesAbelianModelAT/DimFlagBorel` | 79 | Dimension-Stratified Borel Product Rings and Flag Borel Rings |
| `GreenleesAbelianModelAT/EulerSplicedAbelian` | 33 | Euler-Spliced Abelian Categories and Basic Injectives |
| `GreenleesAbelianModelAT/EulerSplicedCategory` | 5 | Symmetric Monoidal Structure and `Ext` on Euler-Spliced Categories |
| `GreenleesAbelianModelAT/EulerSplicedDimension` | 1 | Global Homological Dimension of Noetherian Euler-Spliced Module Categories |
| `GreenleesAbelianModelAT/FlagTateCocycle` | 20 | Flag Euler Submonoids, Localized Flag Tate Rings, and Component-Slice Cocycle |
| `GreenleesAbelianModelAT/GradedBorelSheaf` | 50 | Graded Borel Structure Sheaf and Relative Euler Localizations |
| `GreenleesAbelianModelAT/GradedBorelTorsion` | 7 | Homogeneous Maximal Ideals and Euler-Torsion Finiteness for Graded Borel Sheaves |
| `MatlisNoetherianIndecomp/MatlisDualityBass` | 90 | Bass--Papp Direct Sums, Matlis Indecomposable Injectives, Localization, and Bass Numbers |
| `SemiInjective` | 32 | Semi-Injective Modules, Coretractable Modules, and Superdecomposable Envelopes |
| `SubcomodDualAnnihInterop/DualAnnihilatorBridge` | 41 | Finite Subcomodule Dual Annihilator Colimit Bridge |

### Baer's Criterion, Divisible Modules, Essential Extensions, Injective Hulls, Bass–Papp & Matlis

`PaperLib.RingTheory.Injective.EssentialMatlisHull.BaerInjectiveHull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Injective/EssentialMatlisHull/BaerInjectiveHull.lean) · 65 public theorems · 7 definitions · 1,356 lines

Development of injective modules over associative and commutative rings, building on `Mathlib` and `TauCeti` essential-submodule and injective-envelope foundations:

1. **Essential monomorphisms** (`IsEssentialMono`): range-intersection and scalar-multiplier characterizations, composition/cancellation, linear-equivalence transport, left-composition injectivity, and bijectivity from a linear retraction.
2. **Divisible modules and Baer's criterion** (`IsModuleDivisible`, `baerCriterion_iff_injective`, `baerCriterion_iff_exists_multiplier`, `baer_iff_divisible_of_pid`, `injective_iff_divisible_of_pid`, `injective_int_iff_divisibleBy`): quotient, product, and direct-sum permanence, equivalence with `DivisibleBy M ℤ`, and PID characterization.
3. **Eckmann–Schöpf injective hulls** (`IsInjectiveHull`, `injectiveHull_exists_uniqueUpToIso`): maximal-essential and minimal-injective characterizations, extension and rigidity properties, existence, and uniqueness up to non-canonical isomorphism preserving the base module.
4. **The Bass–Papp theorem** (`bassPapp_directSumInjective_iff_noetherian`, `bassPapp_nat_directSumInjective_iff_noetherian`): left Noetherianity iff arbitrary (or countable) direct sums of injectives are injective, alongside product and finite direct-sum injectivity over arbitrary rings.
5. **Matlis structure over commutative Noetherian rings** (`IsUniformModule`, `matlisIndecomposable_endLocal_of_noetherian`, `matlis_quotientPrime_hull_iso_iff`, `matlis_indecomposable_classification_of_noetherian`, `matlis_directSum_decomposition_of_noetherian`): indecomposability, uniformity, `p`-primary torsion (`p.primaryComponent E = ⊤`), bijective `s`-multiplication iff `s ∉ p`, local endomorphism rings, prime-hull classification, and direct-sum decomposition.
6. **Positive and negative witnesses**: `ℤ ↪ ℚ`, non-injectivity of `ℤ` and `ZMod 2`, non-essential `ℤ ↪ ℤ × ℤ`, Prüfer `2`-group as injective hull of `ℤ ⧸ (2)`, nontrivial automorphism fixing `ℤ ⧸ (2)` (multiplication by `3`), and the `MvPolynomial ℕ ℚ` Bass–Papp counterexample.

**Public declarations** (extracted from source; the module docstring lists none)

`IsEssentialMono`, `isEssentialMono_def`, `isEssentialMono_iff_forall_exists_smul`, `isEssentialMono_id`, `IsEssentialMono.comp`, `IsEssentialMono.of_comp`, `isEssentialMono_comp_iff`, `IsEssentialMono.of_linearEquiv`, `isEssentialMono_linearEquiv_comp_iff`, `isEssentialMono_comp_linearEquiv_iff`, `IsEssentialMono.injective_of_comp_injective`, `isEssentialMono_bijective_of_leftInverse`, `isEssentialMono_iff_forall_comp_injective`, `IsModuleDivisible`, `isModuleDivisible_def`, `isModuleDivisible_iff`, `isModuleDivisible_of_subsingleton`, `isModuleDivisible_of_divisionRing`, `IsModuleDivisible.of_surjective`, `IsModuleDivisible.quotient`, `IsModuleDivisible.of_linearEquiv`, `isModuleDivisible_iff_of_linearEquiv`, `isModuleDivisible_pi_iff`, `isModuleDivisible_directSum_iff`, `isModuleDivisible_int_iff_divisibleBy`, `baerCriterion_iff_injective`, `baerCriterion_iff_exists_multiplier`, `IsModuleDivisible.of_baer`, `baer_iff_divisible_of_pid`, `injective_iff_divisible_of_pid`, `injective_int_iff_divisibleBy`, `IsInjectiveHull`, `isInjectiveHull_def`, `isInjectiveHull_id_iff`, `isInjectiveHull_linearEquiv_comp_iff`, `IsInjectiveHull.extend_of_injective`, `IsInjectiveHull.bijective_end_of_comp_eq`, `IsInjectiveHull.bijective_of_comp_eq`, `isInjectiveHull_iff_maximal_essential`, `isInjectiveHull_iff_minimal_injective` …

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Injective.EssentialMatlisHull.BaerInjectiveHull` covering essential monomorphisms, Baer's criterion, divisible modules, Eckmann–Schöpf injective hulls, the Bass–Papp theorem, and Matlis's structure theorem over Noetherian rings. (65 declarations; Matlis 1958; Bass 1962; Eckmann & Schöpf 1953; Lam 1999)

**Sources**: [Matlis 1958](https://doi.org/10.2140/pjm.1958.8.511), *Injective modules over Noetherian rings*; [Bass 1962](https://doi.org/10.1090/s0002-9947-1962-0138644-8), *Injective Dimension in Noetherian Rings*; [Eckmann & Schöpf 1953](https://doi.org/10.1007/bf01899665), *Über injektive Moduln*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*


### Two-Stratum Polynomial Borel Euler-Spliced Category, Global Dimension, and Rank-`2` Collapse

`PaperLib.RingTheory.Injective.GreenleesAbelianModelAT.BorelSplicedModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Injective/GreenleesAbelianModelAT/BorelSplicedModel.lean) · 4 public theorems · 16 definitions · 735 lines

This module specializes `EulerSplicedModule` to the ungraded two-stratum `{⊥, ⊤}` polynomial Borel Euler-spliced category `BorelEulerSplicedModule r` over `(R_⊥, ℰ_⊤)`, where `R_⊥ = H^*(BT^r; ℚ) ≃ ℚ[c₀, …, c_{r-1}]` is the polynomial Borel cohomology ring of `T^r` and `ℰ_⊤` is the multiplicative submonoid of nonzero-character Euler classes. It proves the global injective-dimension bound `inj.dim ≤ r` (yielding `(r + 1)`-line vanishing `Ext^s = 0` for `s > r`) and evaluates the exact rank-`2` sphere invariant (`inj.dim(S⁰) = 2`, `globalHomologicalDim = 2`, `Ext⁰(S⁰, S⁰) ≃+ ℚ`, nontrivial `Ext¹(S⁰, S⁰)` and `Ext²(ℚ, S⁰)`, and `3`-line collapse `Ext^s = 0` for `s ≥ 3`).

**Main definitions**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.BorelEulerSplicedModule`: the ungraded two-stratum `{⊥, ⊤}` polynomial Euler-spliced category over `(R_⊥, ℰ_⊤)`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.borelEulerSplicedSphere`: the sphere unit object `S⁰` in `BorelEulerSplicedModule r`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.rankTwoSkyscraper`: the torsion skyscraper `ℚ` at the augmentation ideal of `R_⊥(T²) ≃ ℚ[c₀, c₁]`.

**Main results**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.borelEulerSpliced_abelianSymmetricMonoidal`: `BorelEulerSplicedModule r` is an abelian symmetric monoidal category.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.borelEulerSpliced_injectiveDim_le_rank`: `inj.dim (BorelEulerSplicedModule r) ≤ r` for every `r : ℕ`, yielding `(r + 1)`-line vanishing `Ext^s(X, Y) = 0` for all `s > r`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.rankTwoBorelEulerSplicedSphere_adamsCollapse`: in rank `2`, `inj.dim(S⁰) = 2`, `globalHomologicalDim (BorelEulerSplicedModule 2) = 2`, `Ext⁰(S⁰, S⁰) ≃+ ℚ`, nontrivial `Ext¹(S⁰, S⁰)` and `Ext²(ℚ, S⁰)`, and `3`-line collapse `Ext^s = 0` for `s ≥ 3`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Injective.GreenleesAbelianModelAT.BorelSplicedModel` covering two-stratum polynomial Borel Euler-spliced abelian symmetric monoidal categories `B(T^r)` and injective-dimension bounds from the Greenlees–Shipley rational torus model. (4 declarations; Greenlees & Shipley 2018; Greenlees 2007; Greenlees 2012; Greenlees 1999)

**Sources**: [Greenlees & Shipley 2018](https://doi.org/10.1112/topo.12060), *An algebraic model for rational torus‐equivariant spectra*; [Greenlees 2007](https://doi.org/10.1016/j.jpaa.2007.05.010), *Rational torus-equivariant stable homotopy I: Calculating groups of stable maps*; [Greenlees 2012](https://doi.org/10.1016/j.jpaa.2012.02.009), *Rational torus-equivariant stable homotopy II: Algebra of the standard model*; [Greenlees 1999](https://doi.org/10.1090/memo/0661), *Rational S^1-equivariant stable homotopy theory*


### Circle Component Submodules, Idempotent Decomposition, and Baer Extension

`PaperLib.RingTheory.Injective.GreenleesAbelianModelAT.CircleComponentBaer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Injective/GreenleesAbelianModelAT/CircleComponentBaer.lean) · 4 public theorems · 2 definitions · 378 lines

This module constructs the idempotent component decomposition of `ℰ_1`-torsion modules over `CircleBorelProduct = ∏_{n ≥ 1} ℚ[c_n]`, equips each `n`-th component `e_n M` with its canonical `ℚ[c_n]`-module structure, proves Baer's criterion for `X`-torsion `X`-divisible `ℚ[X]`-modules, and proves submodule extension for componentwise `c_n`-divisible `ℰ_1`-torsion `𝒪_ℱ`-modules.

**Main definitions**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.circleComponentSubmodule`: idempotent `n`-th component `e_n M` of an `𝒪_ℱ`-module.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.circleComponentPolyModule`: canonical `ℚ[c_n]`-module structure on `e_n M`.

**Main results**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.circleTorsion_finite_idempotent_sum`: every element of an `ℰ_1`-torsion `𝒪_ℱ`-module decomposes as a finite sum of idempotent components.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.circleTorsion_submodule_extend`: extending `𝒪_ℱ`-linear maps into componentwise `c_n`-divisible `ℰ_1`-torsion modules across inclusions with `ℰ_1`-torsion cokernel.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Injective.GreenleesAbelianModelAT.CircleComponentBaer` covering idempotent component submodules of circle torsion modules and finite-support Baer extension lemmas for Greenlees's rational S¹-model. (4 declarations; Greenlees 1999; Greenlees 2012; Greenlees & Shipley 2018)

**Sources**: [Greenlees 1999](https://doi.org/10.1090/memo/0661), *Rational S^1-equivariant stable homotopy theory*; [Greenlees 2012](https://doi.org/10.1016/j.jpaa.2012.02.009), *Rational torus-equivariant stable homotopy II: Algebra of the standard model*; [Greenlees & Shipley 2018](https://doi.org/10.1112/topo.12060), *An algebraic model for rational torus‐equivariant spectra*


### Rank-`1` Circle Torsion-Splicing Category and Divisible Torsion Injectives

`PaperLib.RingTheory.Injective.GreenleesAbelianModelAT.CircleTorsionInjectives` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Injective/GreenleesAbelianModelAT/CircleTorsionInjectives.lean) · 1 public theorems · 2 definitions · 285 lines

This module defines Greenlees's ungraded rank-`1` circle torsion-splicing category `CircleGreenleesModule` over `(𝒪_ℱ, ℰ_1)` and proves that every componentwise `c_n`-divisible `ℰ_1`-torsion module defines an injective object `(E, 0, 0)` in `CircleGreenleesModule`.

**Main definitions**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.CircleGreenleesModule`: Greenlees's ungraded rank-`1` circle torsion-splicing category over `(𝒪_ℱ, ℰ_1)`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.circleGreenleesSphere`: the circle sphere unit `S⁰`.

**Main results**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.circleTorsion_injective_of_component_divisible` — every componentwise `c_n`-divisible `ℰ_1`-torsion module defines an injective object in `CircleGreenleesModule`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Injective.GreenleesAbelianModelAT.CircleTorsionInjectives` covering rank-1 circle torsion-splicing category and componentwise divisibility criterion for injective torsion modules in Greenlees's rational S¹-model. (1 declaration; Greenlees 1999; Greenlees 2012; Greenlees & Shipley 2018)

**Sources**: [Greenlees 1999](https://doi.org/10.1090/memo/0661), *Rational S^1-equivariant stable homotopy theory*; [Greenlees 2012](https://doi.org/10.1016/j.jpaa.2012.02.009), *Rational torus-equivariant stable homotopy II: Algebra of the standard model*; [Greenlees & Shipley 2018](https://doi.org/10.1112/topo.12060), *An algebraic model for rational torus‐equivariant spectra*


### Length-`1` Injective Resolutions in the Circle Torsion-Splicing Category

`PaperLib.RingTheory.Injective.GreenleesAbelianModelAT.CircleTorsionResolutions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Injective/GreenleesAbelianModelAT/CircleTorsionResolutions.lean) · 1 public theorems · 0 definitions · 377 lines

This module proves that every object `X` in `CircleGreenleesModule` embeds into an injective object `I₀ = f(X_V) ⊕ (J, 0, 0)` with componentwise `c_n`-divisible torsion cokernel `I₁`, yielding a short exact sequence `0 → X → I₀ → I₁ → 0` with `I₀` and `I₁` injective.

**Main results**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.circleGreenlees_exists_shortExact_injective`: every object of `CircleGreenleesModule` admits a length-`1` injective resolution.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Injective.GreenleesAbelianModelAT.CircleTorsionResolutions` covering explicit length-1 injective resolutions in Greenlees's ungraded rank-1 circle torsion-splicing category. (1 declaration; Greenlees 1999; Greenlees 2012; Greenlees & Shipley 2018)

**Sources**: [Greenlees 1999](https://doi.org/10.1090/memo/0661), *Rational S^1-equivariant stable homotopy theory*; [Greenlees 2012](https://doi.org/10.1016/j.jpaa.2012.02.009), *Rational torus-equivariant stable homotopy II: Algebra of the standard model*; [Greenlees & Shipley 2018](https://doi.org/10.1112/topo.12060), *An algebraic model for rational torus‐equivariant spectra*


### Rank-`1` Circle Torsion-Splicing Sphere `Ext¹` Calculation and Global Dimension `1`

`PaperLib.RingTheory.Injective.GreenleesAbelianModelAT.CircleTorsionSplicing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Injective/GreenleesAbelianModelAT/CircleTorsionSplicing.lean) · 4 public theorems · 2 definitions · 321 lines

This module proves the general sphere `Ext⁰` and `Ext¹` identifications for `EulerSplicedModule R S`, constructs length-`1` injective resolutions in `CircleGreenleesModule` using componentwise injective envelopes over `ℚ[c_n]`, and proves `globalHomologicalDim CircleGreenleesModule = 1` with `Ext⁰(S⁰, S⁰) ≃+ ℚ`, `Ext¹(S⁰, S⁰) ≃+ t_ℱ / 𝒪_ℱ` (nontrivial), and `Ext^s = 0` for `s ≥ 2`.

**Main definitions**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.eulerSplicedSphereEndEquiv`: canonical additive equivalence `(S⁰ ⟶ S⁰) ≃+ ℚ` whenever `R → S⁻¹ R` is injective.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.eulerSplicedSphereExt1Equiv`: canonical additive equivalence `Ext¹(S⁰, S⁰) ≃+ S⁻¹ R / R` whenever `R → S⁻¹ R` is injective.

**Main results**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.greenleesRankOne_circleTorsionSplicing_ext1`: in `CircleGreenleesModule`, `globalHomologicalDim = 1`, `inj.dim(S⁰) = 1`, `Ext⁰(S⁰, S⁰) ≃+ ℚ`, `Ext¹(S⁰, S⁰) ≃+ t_ℱ / 𝒪_ℱ` (nontrivial, realizing the total graded `Ext¹`), and `Ext^s = 0` for `s ≥ 2`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Injective.GreenleesAbelianModelAT.CircleTorsionSplicing` covering sphere `Ext^0` and `Ext^1` calculations in Euler-spliced categories and Greenlees's rank-1 circle splicing classification. (4 declarations; Greenlees 1999; Greenlees 2012; Greenlees & Shipley 2018)

**Sources**: [Greenlees 1999](https://doi.org/10.1090/memo/0661), *Rational S^1-equivariant stable homotopy theory*; [Greenlees 2012](https://doi.org/10.1016/j.jpaa.2012.02.009), *Rational torus-equivariant stable homotopy II: Algebra of the standard model*; [Greenlees & Shipley 2018](https://doi.org/10.1112/topo.12060), *An algebraic model for rational torus‐equivariant spectra*


### Dimension-Stratified Borel Product Rings and Flag Borel Rings

`PaperLib.RingTheory.Injective.GreenleesAbelianModelAT.DimFlagBorel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Injective/GreenleesAbelianModelAT/DimFlagBorel.lean) · 79 public theorems · 27 definitions · 903 lines

This module constructs the dimension-stratified rational Borel product rings `𝒪_d = DimBorelProduct r d` (`d : Fin (r + 1)`) and Greenlees–Shipley flag Borel rings `FlagBorelRing r S` indexed by chains of connected closed subgroups over a nonempty dimension set `S ⊆ {0, …, r}`, establishes central idempotent splittings and canonical boundary identifications `𝒪_r ≃ₐ[ℚ] ℚ` and `𝒪_0 ≃ₐ[ℚ] 𝒪^{gr}_{ℱ/⊥}`, proves functoriality of flag inflation, and proves flatness of `FlagBorelRing r S` over `DimBorelProduct r d` for every `d ∈ S`.

**Main definitions**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.DimSubgroup` and `PaperLib.AlgebraicTopology.GreenleesRationalTorus.DimConnectedSubgroup`: closed and connected closed subgroups of `T^r` of exact dimension `d`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.DimBorelProduct`: the bounded-degree subalgebra `𝒪_d ⊆ ∏_{dim K = d} R_K`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.NonemptyDimFlag` and `PaperLib.AlgebraicTopology.GreenleesRationalTorus.DimFlagChain`: nonempty dimension subsets `S ⊆ {0, …, r}` and monotone chains of connected subgroups over `S` anchored at a base subgroup of dimension `min S`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.FlagBorelRing`, `PaperLib.AlgebraicTopology.GreenleesRationalTorus.flagBorelInflation`, and `PaperLib.AlgebraicTopology.GreenleesRationalTorus.dimToFlagBorel`: bounded-degree flag Borel rings `𝒪_S` and functorial inflation homomorphisms.

**Main results**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.dimBorelTopEquivRat` and `PaperLib.AlgebraicTopology.GreenleesRationalTorus.dimBorelBotEquivGraded`: boundary identifications `𝒪_r ≃ₐ[ℚ] ℚ` and `𝒪_0 ≃ₐ[ℚ] 𝒪^{gr}_{ℱ/⊥}`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.dimToFlagBorel_flat`: `FlagBorelRing r S` is flat over `DimBorelProduct r d` for every `d ∈ S`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Injective.GreenleesAbelianModelAT.DimFlagBorel` covering dimension-stratified rational Borel product rings and Greenlees–Shipley dimension-flag Borel rings `O_S` with boundary identifications and inflation maps. (79 declarations; Greenlees & Shipley 2018; Greenlees 2007; Greenlees 2012)

**Sources**: [Greenlees & Shipley 2018](https://doi.org/10.1112/topo.12060), *An algebraic model for rational torus‐equivariant spectra*; [Greenlees 2007](https://doi.org/10.1016/j.jpaa.2007.05.010), *Rational torus-equivariant stable homotopy I: Calculating groups of stable maps*; [Greenlees 2012](https://doi.org/10.1016/j.jpaa.2012.02.009), *Rational torus-equivariant stable homotopy II: Algebra of the standard model*


### Euler-Spliced Abelian Categories and Basic Injectives

`PaperLib.RingTheory.Injective.GreenleesAbelianModelAT.EulerSplicedAbelian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Injective/GreenleesAbelianModelAT/EulerSplicedAbelian.lean) · 33 public theorems · 18 definitions · 973 lines

This module constructs the ungraded abelian category `EulerSplicedModule R S` of quasi-coherent Euler-spliced modules `(N, V, β : N → S⁻¹ R ⊗_ℚ V)` with `S`-torsion kernel and cokernel over a commutative `ℚ`-algebra `R` and multiplicative submonoid `S : Submonoid R`, together with its sphere unit `S⁰`, basic geometric/free injectives `f(V)`, and `S`-torsion skyscraper injectives `(E, 0, 0)`.

**Main definitions**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.EulerSplicedModule`: ungraded quasi-coherent Euler-spliced modules `(N, V, β)` over `(R, S)`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.EulerSplicedHom`: morphisms of Euler-spliced modules.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.eulerSplicedSphere`: the sphere unit `S⁰`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.eulerSplicedFreeInj`: basic geometric injective `f(V)`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.eulerSplicedTorsion`: `S`-torsion skyscraper object.

**Main results**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.eulerSplicedAbelian`: `Abelian` instance.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.eulerSpliced_mono_iff`, `PaperLib.AlgebraicTopology.GreenleesRationalTorus.eulerSpliced_epi_iff`, `PaperLib.AlgebraicTopology.GreenleesRationalTorus.eulerSpliced_shortExact_iff`: componentwise monomorphism, epimorphism, and short-exactness characterizations.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.eulerSplicedFreeInj_injective`: `f(V)` is injective.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.eulerSplicedTorsion_injective_of_extends`: `S`-torsion injectives.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Injective.GreenleesAbelianModelAT.EulerSplicedAbelian` covering abelian structure and componentwise exactness of ungraded Euler-spliced modules over `(R, S)`, sphere unit, and free/torsion injective objects. (33 declarations; Greenlees & Shipley 2018; Greenlees 2007; Greenlees 2012; Greenlees 1999)

**Sources**: [Greenlees & Shipley 2018](https://doi.org/10.1112/topo.12060), *An algebraic model for rational torus‐equivariant spectra*; [Greenlees 2007](https://doi.org/10.1016/j.jpaa.2007.05.010), *Rational torus-equivariant stable homotopy I: Calculating groups of stable maps*; [Greenlees 2012](https://doi.org/10.1016/j.jpaa.2012.02.009), *Rational torus-equivariant stable homotopy II: Algebra of the standard model*; [Greenlees 1999](https://doi.org/10.1090/memo/0661), *Rational S^1-equivariant stable homotopy theory*


### Symmetric Monoidal Structure and `Ext` on Euler-Spliced Categories

`PaperLib.RingTheory.Injective.GreenleesAbelianModelAT.EulerSplicedCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Injective/GreenleesAbelianModelAT/EulerSplicedCategory.lean) · 5 public theorems · 6 definitions · 535 lines

This module constructs the symmetric monoidal tensor product `X ⊗ Y` with unit `S⁰` on `EulerSplicedModule R S`, establishes `MonoidalCategory`, `BraidedCategory`, and `SymmetricCategory` instances, and equips `EulerSplicedModule R S` with `HasExt`.

**Main definitions**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.eulerSplicedTensorObj`: tensor product `X ⊗ Y`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.tensorSplicingMap`: tensor-product splicing map.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.eulerSplicedTensorHom`: tensor product of morphisms.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.eulerSplicedIsoOfEquiv`: componentwise isomorphisms.

**Main results**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.eulerSplicedSymmetric`: `SymmetricCategory` instance.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.instHasExtEulerSplicedModule`: `HasExt` instance.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Injective.GreenleesAbelianModelAT.EulerSplicedCategory` covering symmetric monoidal tensor structure and `Ext` groups on the category of Euler-spliced modules over `(R, S)`. (5 declarations; Greenlees & Shipley 2018; Greenlees 2007; Greenlees 2012)

**Sources**: [Greenlees & Shipley 2018](https://doi.org/10.1112/topo.12060), *An algebraic model for rational torus‐equivariant spectra*; [Greenlees 2007](https://doi.org/10.1016/j.jpaa.2007.05.010), *Rational torus-equivariant stable homotopy I: Calculating groups of stable maps*; [Greenlees 2012](https://doi.org/10.1016/j.jpaa.2012.02.009), *Rational torus-equivariant stable homotopy II: Algebra of the standard model*


### Global Homological Dimension of Noetherian Euler-Spliced Module Categories

`PaperLib.RingTheory.Injective.GreenleesAbelianModelAT.EulerSplicedDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Injective/GreenleesAbelianModelAT/EulerSplicedDimension.lean) · 1 public theorems · 1 definitions · 726 lines

This module proves the general global injective-dimension bound `HasGlobalHomologicalDimLE (EulerSplicedModule R S) r` for any Noetherian commutative `ℚ`-algebra `R` of global dimension `≤ r` and multiplicative submonoid `S ⊆ R` (with `S = ⊥` when `r = 0`), by Matlis injective-envelope splitting of `S`-torsion submodules, surjective localization of injectives, and the three-term short-exact-sequence argument for Euler-spliced objects.

**Main results**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.eulerSpliced_hasGlobalHomologicalDimLE`: `HasGlobalHomologicalDimLE (EulerSplicedModule R S) r` whenever `R` is a commutative Noetherian `ℚ`-algebra with `TauCeti.globalDimension.{u} R ≤ r` and `r = 0 → S = ⊥`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Injective.GreenleesAbelianModelAT.EulerSplicedDimension` covering global homological dimension bounds for Euler-spliced module categories over Noetherian polynomial Borel rings. (1 declaration; Greenlees & Shipley 2018; Greenlees 2012; Matlis 1958; Weibel 2013)

**Sources**: [Greenlees & Shipley 2018](https://doi.org/10.1112/topo.12060), *An algebraic model for rational torus‐equivariant spectra*; [Greenlees 2012](https://doi.org/10.1016/j.jpaa.2012.02.009), *Rational torus-equivariant stable homotopy II: Algebra of the standard model*; [Matlis 1958](https://doi.org/10.2140/pjm.1958.8.511), *Injective modules over Noetherian rings*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*


### Flag Euler Submonoids, Localized Flag Tate Rings, and Component-Slice Cocycle

`PaperLib.RingTheory.Injective.GreenleesAbelianModelAT.FlagTateCocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Injective/GreenleesAbelianModelAT/FlagTateCocycle.lean) · 20 public theorems · 19 definitions · 1,382 lines

This module constructs Greenlees–Shipley flag representation Euler classes `flagEulerElem`, multiplicative Euler submonoids `flagEulerSubmonoid`, and localized flag Tate rings `FlagTateRing r S` for arbitrary torus rank `r : ℕ`, proves non-zero-divisor properties, injectivity of localization, functoriality and flatness of `FlagTateRing r S` over `DimBorelProduct r d`, the multiplicative splitting `e(S; d_a, d_b; χ) = e(S; d_a, m; χ) · e(S; m, d_b; χ)`, and the Greenlees–Shipley component-slice cocycle isomorphism `T_{d₁,d₂} ⊗[𝒪_{d₂}] (T_{d₂,d₃} ⊗[𝒪_{d₃}] W) ≃ₗ[𝒪_{d₁}] T_{d₁,d₂,d₃} ⊗[𝒪_{d₃}] W`.

**Main definitions**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.flagEulerElem` and `PaperLib.AlgebraicTopology.GreenleesRationalTorus.flagEulerSubmonoid`: flag representation Euler classes and multiplicative submonoids `ℰ_S ⊆ FlagBorelRing r S`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.FlagTateRing`, `PaperLib.AlgebraicTopology.GreenleesRationalTorus.flagTateMap`, and `PaperLib.AlgebraicTopology.GreenleesRationalTorus.dimToFlagTate`: localized flag Tate rings `T_S = ℰ_S⁻¹ 𝒪_S` and functorial maps.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.flagTateCocycleHom` and `PaperLib.AlgebraicTopology.GreenleesRationalTorus.flagTateComponentSliceEquiv`: the cocycle algebra homomorphism and the component-slice linear equivalence.

**Main results**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.flagEulerElem_split`: multiplicative splitting of flag Euler classes across intermediate dimensions `d_a ≤ m ≤ d_b`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.flagTate_flat`: `FlagTateRing r S` is flat over `DimBorelProduct r d` for every `d ∈ S`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.flagTateComponentSliceEquiv`: linear equivalence `T_{d₁,d₂} ⊗[𝒪_{d₂}] (T_{d₂,d₃} ⊗[𝒪_{d₃}] W) ≃ₗ[𝒪_{d₁}] T_{d₁,d₂,d₃} ⊗[𝒪_{d₃}] W`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Injective.GreenleesAbelianModelAT.FlagTateCocycle` covering greenlees–Shipley flag Euler submonoids `E_S`, localized flag Tate rings `T_S`, flatness, and transitive cocycle maps across dimension flags. (20 declarations; Greenlees & Shipley 2018; Greenlees 2007; Greenlees 2012)

**Sources**: [Greenlees & Shipley 2018](https://doi.org/10.1112/topo.12060), *An algebraic model for rational torus‐equivariant spectra*; [Greenlees 2007](https://doi.org/10.1016/j.jpaa.2007.05.010), *Rational torus-equivariant stable homotopy I: Calculating groups of stable maps*; [Greenlees 2012](https://doi.org/10.1016/j.jpaa.2012.02.009), *Rational torus-equivariant stable homotopy II: Algebra of the standard model*


### Graded Borel Structure Sheaf and Relative Euler Localizations

`PaperLib.RingTheory.Injective.GreenleesAbelianModelAT.GradedBorelSheaf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Injective/GreenleesAbelianModelAT/GradedBorelSheaf.lean) · 50 public theorems · 15 definitions · 1,022 lines

This module constructs the bounded-degree (graded) rational Borel structure sheaf `𝒪^{gr}_{ℱ/H}` over `ConnectedTorusSubgroup r`, proves basis-independent polynomial degree bounds and flatness of inflation and relative Euler localizations, and establishes the localization tensor cocycle across specialization chains `H₁ ≤ H₂ ≤ H₃`.

**Main definitions**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.borelDegreeLe`: basis-independent polynomial degree filtration `R_K^{≤ d}` on `RationalBorelRing K`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.gradedBorelSubalgebra` and `PaperLib.AlgebraicTopology.GreenleesRationalTorus.GradedBorelProduct`: the bounded-degree Borel product ring `𝒪^{gr}_{ℱ/H}` over closed subgroups with identity component `H`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.gradedBorelProductInflation`: functorial inflation `𝒪^{gr}_{ℱ/H₂} →ₐ[ℚ] 𝒪^{gr}_{ℱ/H₁}` along `H₁ ≤ H₂`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.gradedRepEulerClass` and `PaperLib.AlgebraicTopology.GreenleesRationalTorus.gradedEulerSubmonoid`: relative representation Euler classes and multiplicative submonoids `ℰ_{H₂/H₁} ⊆ 𝒪^{gr}_{ℱ/H₁}`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.gradedEulerLocalizationCocycleEquiv`: relative Euler localization tensor-product cocycle isomorphism across `H₁ ≤ H₂ ≤ H₃`.

**Main results**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.finrank_borelDegreeLe` and `PaperLib.AlgebraicTopology.GreenleesRationalTorus.borelInflation_mvPolynomial_decomposition`: exact dimension `Nat.choose (d + K.codim) K.codim` and polynomial decomposition of inflation.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.gradedBorelProduct_flat`: flatness of `GradedBorelProduct H₁` over `GradedBorelProduct H₂` via inflation.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.gradedEulerLocalization_flat`: flatness of relative Euler localizations `ℰ_{H₂/H₁}⁻¹ 𝒪^{gr}_{ℱ/H₁}` over `𝒪^{gr}_{ℱ/H₂}`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Injective.GreenleesAbelianModelAT.GradedBorelSheaf` covering polynomial degree filtrations on rational Borel rings `R_K`, inflation decompositions, graded Borel products, and graded Euler localizations. (50 declarations; Greenlees & Shipley 2018; Greenlees 2007; Greenlees 2012)

**Sources**: [Greenlees & Shipley 2018](https://doi.org/10.1112/topo.12060), *An algebraic model for rational torus‐equivariant spectra*; [Greenlees 2007](https://doi.org/10.1016/j.jpaa.2007.05.010), *Rational torus-equivariant stable homotopy I: Calculating groups of stable maps*; [Greenlees 2012](https://doi.org/10.1016/j.jpaa.2012.02.009), *Rational torus-equivariant stable homotopy II: Algebra of the standard model*


### Homogeneous Maximal Ideals and Euler-Torsion Finiteness for Graded Borel Sheaves

`PaperLib.RingTheory.Injective.GreenleesAbelianModelAT.GradedBorelTorsion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Injective/GreenleesAbelianModelAT/GradedBorelTorsion.lean) · 7 public theorems · 6 definitions · 589 lines

This module constructs the homogeneous augmentation maximal ideals `𝔪_K = ker(R_K → ℚ)` for closed subgroups `K ≤ T^r`, proves Euler-torsion finite support, idempotent component decomposition, and `𝔪_K`-power annihilation for modules over the bounded-degree Borel structure sheaf `GradedBorelProduct H`, and establishes the rank-`0` and rank-`1` identifications of `GradedBorelProduct` with `ℚ` and the bounded-degree subalgebra of `CircleBorelProduct`.

**Main definitions**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.borelAugmentation`: augmentation homomorphism `R_K →ₐ[ℚ] ℚ` vanishing on degree-`1` classes.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.borelMaximalIdeal`: homogeneous augmentation maximal ideal `𝔪_K = ker(R_K → ℚ)`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.borelMaximalIdealQuotientEquivRat`: canonical `ℚ`-algebra isomorphism `R_K ⧸ 𝔪_K ≃ₐ[ℚ] ℚ`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.gradedBorelProductTopEquivRat`, `PaperLib.AlgebraicTopology.GreenleesRationalTorus.boundedCircleBorelSubalgebra`, and `PaperLib.AlgebraicTopology.GreenleesRationalTorus.gradedBorelProductOneEquiv`: canonical identifications at `H = T^r` and in rank `1`.

**Main results**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.borelMaximalIdeal_eq_span_eulerClasses`: `𝔪_K` is generated by the rational Borel Euler classes `{ e_χ | χ ∈ K^⊥ }`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.gradedEulerTorsion_finiteSupport`: every `ℰ_{L/H}`-torsion element `x` (for all connected `L > H`) has finite idempotent support, decomposes as `x = ∑ K ∈ S, e_K • x`, and has each component `e_K • x` annihilated by a power of `𝔪_K`.
- `circleEulerSubmonoid_le_boundedCircleBorelSubalgebra`: every element of `circleEulerSubmonoid` lies in the bounded-degree circle Borel subalgebra.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Injective.GreenleesAbelianModelAT.GradedBorelTorsion` covering borel augmentation ideals, top/rank-1 boundary identifications, and finite-support Euler-torsion maximal-ideal annihilation. (7 declarations; Greenlees & Shipley 2018; Greenlees 2007; Greenlees 2012; Greenlees 1999)

**Sources**: [Greenlees & Shipley 2018](https://doi.org/10.1112/topo.12060), *An algebraic model for rational torus‐equivariant spectra*; [Greenlees 2007](https://doi.org/10.1016/j.jpaa.2007.05.010), *Rational torus-equivariant stable homotopy I: Calculating groups of stable maps*; [Greenlees 2012](https://doi.org/10.1016/j.jpaa.2012.02.009), *Rational torus-equivariant stable homotopy II: Algebra of the standard model*; [Greenlees 1999](https://doi.org/10.1090/memo/0661), *Rational S^1-equivariant stable homotopy theory*


### Bass--Papp Direct Sums, Matlis Indecomposable Injectives, Localization, and Bass Numbers

`PaperLib.RingTheory.Injective.MatlisNoetherianIndecomp.MatlisDualityBass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Injective/MatlisNoetherianIndecomp/MatlisDualityBass.lean) · 90 public theorems · 30 definitions · 1,400 lines

This module collects results on injective modules over Noetherian rings:

1. **Bass--Papp**: left Noetherianity iff direct sums (`⨁`, `Π₀`) preserve injectivity/Baer.
2. **Matlis Classification**: `IndecomposableInjectiveModule/Class`, `matlis_indecomposable_tfae`, unique associated prime, `PrimeSpectrum R ≃ IndecomposableInjectiveClass R`, decompositions.
3. **Localization & Endomorphisms**: bijective `s • ·` (`s ∉ p`), unique `R_p`-action, localized hull of `κ(p)`, and `AdicCompletion 𝔪_p R_p ≃ₐ Module.End R_p E` (plus local/complete cases).
4. **Matlis Anti-Equivalence & Bass Numbers**: `(FGModuleCat.{v} R)ᵒᵖ ≌ Artinian`, biduality, lattice anti-isomorphisms, and local Bass numbers.
5. **Examples**: `ℚ`, Prüfer `2`-group, `MvPolynomial ℕ ℚ`, and incomplete `ℤ_(2)`.

**Public declarations** (extracted from source; the module docstring lists none)

`bassPapp_tfae`, `bassPapp_directSumInjective_iff_noetherian`, `bassPapp_countableDirectSum_iff_noetherian`, `bassPapp_dfinsuppInjective_iff_noetherian`, `bassPapp_baerDirectSum_iff_noetherian`, `bassPapp_directSum_injective`, `bassPapp_directSum_baer`, `bassPapp_not_isNoetherianRing_mvPolynomial_nat_rat`, `bassPapp_exists_injective_not_injective_directSum_mvPolynomial`, `IndecomposableInjectiveModule`, `ofEnvelope`, `ofEnvelope_carrier`, `isUniform`, `isLocalRing_end`, `setoid`, `equiv_iff`, `IndecomposableInjectiveClass`, `mk`, `mk_eq_mk_iff`, `mk_surjective`, `ind`, `matlis_indecomposable_tfae`, `matlis_isIndecomposableModule_iff_exists_isInjectiveEnvelope`, `matlis_associatedPrimes_indecomposable`, `matlis_indecomposable_iso_iff_prime_eq`, `matlis_existsUnique_associatedPrime_of_indecomposable`, `matlisIndecomposableInjectiveEquivSpec`, `matlis_indecomposableInjective_equiv_spec_apply`, `matlis_indecomposableInjective_equiv_spec_apply_iff`, `matlis_indecomposableInjective_equiv_spec_symm_mk_ofEnvelope`, `matlis_indecomposableInjective_equiv_spec_symm_asIdeal_mem`, `matlis_indecomposableInjective_equiv_spec_symm_apply_eq_iff`, `matlis_indecomposableInjective_equiv_spec_symm_associatedPrimes`, `matlis_indecomposableInjective_equiv_spec`, `matlis_injective_internal_decomp`, `matlis_injective_directSum_decomp`, `matlis_injective_family_directSum_decomp`, `matlis_smul_bijective_of_notMem_prime`, `matlis_smul_bijective_iff_notMem_prime`, `matlis_isLocalizedModule_id_atPrime` …

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Injective.MatlisNoetherianIndecomp.MatlisDualityBass` covering bass–Papp theorem, Matlis classification `Spec R ≃ IndInj(R)`, endomorphism rings as adic completions, Matlis duality, and Bass numbers `μ^i(p, M)`. (90 declarations; Matlis 1958; Bass 1962; Matsumura 1987; Bruns & Herzog 1998)

**Sources**: [Matlis 1958](https://doi.org/10.2140/pjm.1958.8.511), *Injective modules over Noetherian rings*; [Bass 1962](https://doi.org/10.1090/s0002-9947-1962-0138644-8), *Injective Dimension in Noetherian Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Semi-Injective Modules, Coretractable Modules, and Superdecomposable Envelopes

`PaperLib.RingTheory.Injective.SemiInjective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Injective/SemiInjective.lean) · 32 public theorems · 4 definitions · 806 lines

Foundational theory of semi-injective and coretractable modules over associative unital rings, characterizing when the injective envelope of a module or its opposite endomorphism ring is superdecomposable:

1. **Injective envelopes and uniform submodules**: for a nontrivial module `M` over a ring `R`, an injective envelope `E` of `M` is superdecomposable if and only if `M` contains no nonzero uniform submodules (`PaperLib.IsInjectiveEnvelope.isSuperdecomposable_iff_forall_submodule_not_isUniform`). In particular, an injective envelope of the right regular module `R_R` is superdecomposable if and only if `R` has no nonzero uniform right ideals (`PaperLib.Module.no_uniform_rightIdeal_iff_isSuperdecomposable_envelope`).
2. **Semi-injective and coretractable modules**: `PaperLib.Module.IsSemiInjective R M` asks that every linear map `(M ⧸ K) →ₗ[R] M` extend along any monomorphism `(M ⧸ K) →ₗ[R] M` to an endomorphism of `M`, equivalently that right annihilators of kernels of endomorphisms are principal right ideals in `S := (Module.End R M)ᵐᵒᵖ` (`PaperLib.Module.isSemiInjective_iff_annihilator_eq_span`). `PaperLib.Module.IsCoretractable R M` asks that every proper quotient `M ⧸ N` admit a nonzero `R`-linear map into `M`, equivalently that `PaperLib.Module.endOpRightAnnihilator R M N ≠ ⊥` whenever `N ≠ ⊤` (`PaperLib.Module.isCoretractable_iff_endOpRightAnnihilator_ne_bot`).
3. **Hollow quotients and uniform right ideals in the endomorphism ring**: for a nontrivial semi-injective coretractable module `M`, if `M ⧸ N` is a nonzero hollow quotient, then `PaperLib.Module.endOpRightAnnihilator R M N` is a nonzero uniform right ideal of `S = (Module.End R M)ᵐᵒᵖ` (`PaperLib.Module.IsHollow.isUniform_endOpRightAnnihilator`). Consequently, `S` has no nonzero uniform right ideals—equivalently, the injective hull of `S_S` is superdecomposable—if and only if `M` has no nonzero hollow factor modules (`PaperLib.Module.no_uniform_rightIdeal_endOp_iff_not_isHollow_quotient`, `PaperLib.Module.isSuperdecomposable_envelope_endOp_iff`, `PaperLib.Module.isSuperdecomposable_envelope_endOp_iff_forall_surjective`), with transfer across ring isomorphisms (`PaperLib.RingEquiv.forall_not_isUniform_right_iff`, `PaperLib.RingEquiv.isSuperdecomposable_op_envelope_iff`).
4. **Domain-authentic witnesses**: `ℚ` over `ℚ` as a nontrivial semi-injective, coretractable, hollow module whose opposite endomorphism ring admits a nonzero uniform right ideal and whose right regular injective envelope is not superdecomposable; and `ℤ` over `ℤ` as a nontrivial module that is neither semi-injective nor coretractable.

**Main definitions**

- `PaperLib.Module.IsSemiInjective`: semi-injective left `R`-modules.
- `PaperLib.Module.endOpRightAnnihilator`: right annihilator of a submodule in `(Module.End R M)ᵐᵒᵖ`.
- `PaperLib.Module.IsCoretractable`: coretractable left `R`-modules.

**Main results**

- `PaperLib.IsInjectiveEnvelope.not_isUniform_of_isSuperdecomposable`, `PaperLib.IsInjectiveEnvelope.isSuperdecomposable_iff_forall_submodule_not_isUniform`, `PaperLib.Module.no_uniform_rightIdeal_iff_isSuperdecomposable_envelope`.
- `PaperLib.Module.isSemiInjective_iff`, `PaperLib.Module.IsSemiInjective.exists_comp_eq_of_surjective`, `PaperLib.Module.isSemiInjective_iff_surjective`, `PaperLib.Module.Injective.isSemiInjective`, `PaperLib.Module.isSemiInjective_iff_annihilator_eq_span`.
- `PaperLib.Module.isCoretractable_iff`, `PaperLib.Module.IsCoretractable.exists_ne_zero_hom_quotient`, `PaperLib.Module.isCoretractable_iff_endOpRightAnnihilator_ne_bot`.
- `PaperLib.Module.IsHollow.of_linearEquiv`, `PaperLib.LinearEquiv.isHollow_iff`, `PaperLib.Module.IsHollow.isUniform_endOpRightAnnihilator`, `PaperLib.Module.no_uniform_rightIdeal_endOp_iff_not_isHollow_quotient`, `PaperLib.Module.isSuperdecomposable_envelope_endOp_iff`, `PaperLib.Module.not_isHollow_of_surjective_of_isSuperdecomposable_endOp`, `PaperLib.Module.isSuperdecomposable_envelope_endOp_iff_forall_surjective`, `PaperLib.RingEquiv.forall_not_isUniform_right_iff`, `PaperLib.RingEquiv.isSuperdecomposable_op_envelope_iff`.

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Faith 1967](https://doi.org/10.1007/bfb0074319), *Lectures on Injective Modules and Quotient Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*


### Finite Subcomodule Dual Annihilator Colimit Bridge

`PaperLib.RingTheory.Injective.SubcomodDualAnnihInterop.DualAnnihilatorBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Injective/SubcomodDualAnnihInterop/DualAnnihilatorBridge.lean) · 41 public theorems · 4 definitions · 872 lines

This module bridges dual annihilators (`TauCeti.Subcomodule.dualAnnihilator` and `Submodule.dualAnnihilator`), pullback subcomodules (`TauCeti.Subcomodule.comap`), and the local finiteness / directed colimit theory (`TauCeti.Subcomodule.finiteSubcomodules` and `TauCeti.Subcomodule.finiteSubcomoduleLift`) for comodules over coalgebras and Hopf algebras.

**Main declarations**

- `dualAnnihilator_sSup_eq_iInf`, `dualAnnihilator_iSup_eq_iInf`, `dualAnnihilator_sSup_finiteSubcomodules_eq_iInf`, `iInf_finiteSubcomodules_dualAnnihilator_eq_bot`, `dualAnnihilator_subcomodule_eq_iInf_finite_le`, and `mem_dualAnnihilator_finiteSubcomodules_iff_eq_zero`: dual annihilators convert suprema into intersections, so over a projective coalgebra a functional vanishing on all finite subcomodules is zero, connecting directly with `TauCeti.Subcomodule.finiteSubcomoduleLift`.
- `finiteSubcomodules_comap_directedClosure`, `sSup_finiteSubcomodules_comap_eq_top`, `sSup_image_comap_finiteSubcomodules_eq_top`, `dualAnnihilator_map_eq_comap_dualMap`, `map_dualMap_dualAnnihilator_le`, and `dualAnnihilator_comap_adjoint_le`: directed closure of comap-pulled-back finite subcomodules and the adjoint duality between `map`, `comap`, and `LinearMap.dualMap` (with full equivalence over a field).
- `comoduleHomDualMap`, `subcomodule_dualAnnihilator_map_eq`, `subcomodule_dualAnnihilator_comap_eq`, `subcomodule_dualAnnihilator_sSup_toSubmodule`, `dualMap_subtype_surjective_of_injective`, `ker_dualMap_subtype_eq_dualAnnihilator`, `dualToFiniteSubcomoduleDuals_injective`, and `finiteDualAnnihilator_zmod2_witness`: dual comodule homomorphisms, injective splitting of restriction to subcomodules, and a concrete positive and negative witness on the regular comodule `ℚ[ZMod 2]`.
- All proofs use only standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main sections**

- Section 1 (`dualAnnihilator_sSup_finiteSubcomodules_eq_iInf` and colimit lift): `\label{thm:dab-sup-colimit}`.
- Section 2 (`finiteSubcomodules_comap_directedClosure` and adjoint duality): `\label{thm:dab-comap-duality}`.
- Section 3 (`comoduleHomDualMap`, injective restriction, and `ℚ[ZMod 2]` witness): `\label{thm:dab-dual-witness}`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.Injective.SubcomodDualAnnihInterop.DualAnnihilatorBridge` covering coalgebra and comodule dual annihilator lattice identities, finite-subcomodule colimit approximation, and pullback/adjoint compatibility. (41 declarations; Montgomery 1993; Lam 1999; Stenström 1975)

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*


