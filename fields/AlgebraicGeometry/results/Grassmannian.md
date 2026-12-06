# Grassmannian

Area `PaperLib.AlgebraicGeometry.Grassmannian` of DeepMind's PaperLib: 15 modules, 440 public theorems, 154 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineChart` | 33 | Basis Coordinate Rings, Relative Affine-Space Charts, Smoothness, and Integrality |
| `ClosedSubscheme/LinearKernel` | 14 | Linear-Kernel Loci and Closed Sections from Projective Quotients |
| `ClosedSubscheme/Surjective` | 11 | Contravariant Pullback Along Surjective Linear Maps on Grassmannian Schemes |
| `ClosedSubscheme/VanishingLocus` | 30 | Submodule-Vanishing Loci, Quotient Closed Immersions, and Pullback Intersections |
| `Descent` | 29 | Faithfully Flat Descent, Product Base Decompositions, and Flag Incidence Loci |
| `Duality` | 46 | Tautological Splittings, Module Functoriality, and Grassmann Biduality |
| `Functoriality` | 48 | Linear Isomorphism Transport, Slice Automorphisms, and Base Change of Grassmannian Schemes |
| `OddOrthogonal` | 55 | Odd Orthogonal Dimension, Orthogonal Flags, Witt Bases, and Subspace Avoidance |
| `OddOrthogonalChart` | 43 | Witt Polynomial Coordinate Charts and Global Geometry of Odd Orthogonal Grassmannians |
| `Plucker` | 30 | Determinant Line Quotients and the Global Plücker Embedding |
| `ProjectiveSpace/Duality` | 16 | Grassmannian Annihilator Duality and Hyperplane Projective Identification |
| `ProjectiveSpace/ExtremeRank` | 12 | Extreme-Rank Collapse of Grassmannian Schemes |
| `ProjectiveSpace/RankOne` | 17 | Canonical Isomorphism Between Rank-One Grassmannians and `Proj (Sym_R M)` |
| `Relative` | 30 | Relative Grassmannians of Quasi-Coherent Modules |
| `Tangent` | 26 | Infinitesimal Deformations, Zariski Tangent Spaces, and Chart Derivations of Grassmannians |

### Basis Coordinate Rings, Relative Affine-Space Charts, Smoothness, and Integrality

`PaperLib.AlgebraicGeometry.Grassmannian.AffineChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Grassmannian/AffineChart.lean) · 33 public theorems · 3 definitions · 749 lines

Let `R` be a commutative ring, let `M` be an `R`-module, and let `k : ℕ`. Building on the glued Grassmannian scheme `Module.Grassmannian.scheme R M k` over `Spec (.of R)` and its affine chart open immersions `Module.Grassmannian.chartι R x`, this module establishes the coordinate-ring, affine-space, smoothness, flatness, overlap, and integrality geometry of standard Grassmannian charts:

1. **Degenerate chart collapse and rank-bound emptiness**: if `x : Fin k → M` repeats a value at two distinct indices (or fails to be injective), then `ChartAlgebra R x` is subsingleton and `Spec (.of (ChartAlgebra R x))` is empty; consequently, whenever `M` is spanned over `R` by a family `m : Fin n → M` with `n < k` (in particular, when `M` admits a `Fin n`-indexed `R`-basis with `n < k`), `scheme R M k` is empty and `G(k, A ⊗[R] M; A)` is empty over every nontrivial commutative `R`-algebra `A`.
2. **Polynomial coordinate presentation and relative affine-space chart**: for any index type `ι` and `R`-basis `b : Module.Basis (ι ⊕ Fin k) R M`, `ChartAlgebra.basisMvPolynomialAlgEquiv b` gives an explicit `R`-algebra isomorphism `ChartAlgebra R (b ∘ Sum.inr) ≃ₐ[R] MvPolynomial (ι × Fin k) R` compatible with `chartBasisEquiv b A`; on schemes (`R M ι : Type u`), `basisChartAffineSpaceIso b` identifies `Spec (.of (ChartAlgebra R (b ∘ Sum.inr))) ≅ 𝔸(ι × Fin k; Spec (.of R))` over `Spec (.of R)` and `basisAffineSpaceChartι b` embeds `𝔸(ι × Fin k; Spec (.of R))` as an open subscheme of `scheme R M k` classifying the graph submodule `(chartBasisEquiv b A).symm Φ` on `A`-points.
3. **Finite basis cover, smoothness, flatness, chart-overlap non-emptiness, and integrality**: for `b : Module.Basis (Fin n) R M` with `k ≤ n`, injective maps `σ : Fin k → Fin n` give an affine-space open cover of `scheme R M k`, proving `SmoothOfRelativeDimension ((n - k) * k)` and `Flat` for `toSpec R M k`; any two injective `σ, τ : Fin k → Fin n` admit an explicit `R`-point in the intersection of their charts, so over `[Nontrivial R]` their open chart images meet; and over `[IsDomain R]`, `scheme R M k` is an integral scheme, illustrated on concrete `ℤ`-witnesses.

**Main declarations**

- `Module.Grassmannian.ChartAlgebra.subsingleton_of_eq`, `Module.Grassmannian.ChartAlgebra.subsingleton_of_not_injective`, `Module.Grassmannian.isEmpty_spec_chartAlgebra_of_eq`, `Module.Grassmannian.isEmpty_spec_chartAlgebra_of_not_injective`: degenerate chart collapse.
- `Module.Grassmannian.isEmpty_of_span_fin_lt`, `Module.Grassmannian.isEmpty_of_basis_lt`, `Module.Grassmannian.isEmpty_scheme_of_span_fin_lt`, `Module.Grassmannian.isEmpty_scheme_of_basis_lt`: point and scheme emptiness when `n < k`.
- `Module.Grassmannian.ChartAlgebra.basisMvPolynomialAlgEquiv`, `Module.Grassmannian.basisChartAffineSpaceIso`, `Module.Grassmannian.basisAffineSpaceChartι`: polynomial coordinate isomorphism and relative affine-space open immersion attached to a direct-sum basis `b : Module.Basis (ι ⊕ Fin k) R M`.
- `Module.Grassmannian.exists_injective_mem_range_chartι_basis`, `Module.Grassmannian.exists_equiv_fin_sub_sum_fin_of_injective`, `Module.Grassmannian.smoothOfRelativeDimension_toSpec_of_basis`, `Module.Grassmannian.smooth_toSpec_of_basis`, `Module.Grassmannian.flat_toSpec_of_basis`: injective finite-basis cover, smoothness of relative dimension `(n - k) * k`, and flatness of `toSpec R M k`.
- `Module.Grassmannian.exists_mem_chart_inter_of_injective`, `Module.Grassmannian.nonempty_range_chartι_inter_of_injective`, `Module.Grassmannian.isIntegral_scheme_of_basis`: pairwise chart-overlap non-emptiness over nontrivial rings and integrality of `scheme R M k` over integral domains, together with `Module.Grassmannian.isIntegral_scheme_int_fin_four_two` and `Module.Grassmannian.isEmpty_scheme_int_fin_two_three`.

**Sources**: [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Fantechi, Göttsche, Illusie et al. 2006](https://doi.org/10.1090/surv/123), *Fundamental Algebraic Geometry*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Grothendieck & Dieudonné 1960](https://doi.org/10.1007/bf02684778), *Éléments de géométrie algébrique : I. Le langage des schémas*


### Linear-Kernel Loci and Closed Sections from Projective Quotients

`PaperLib.AlgebraicGeometry.Grassmannian.ClosedSubscheme.LinearKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Grassmannian/ClosedSubscheme/LinearKernel.lean) · 14 public theorems · 7 definitions · 430 lines

Let `R` be a commutative ring, let `M` be an `R`-module, let `P` be a projective `R`-module, let `ψ : M →ₗ[R] P` be an `R`-linear map, and let `k : ℕ`. This module constructs:

- `Module.Grassmannian.linearKerIdeal ψ N`: the `1 × 1` minors (Ohm--Rush content) ideal of `N.toSubmodule.map (ψ.baseChange A) ≤ A ⊗[R] P`, commuting with scalar extension along any `R`-algebra homomorphism and vanishing if and only if `N.toSubmodule ≤ LinearMap.ker (ψ.baseChange A)`.
- `Module.Grassmannian.schemeLinearKerLocus k ψ`: the glued quasi-coherent ideal sheaf on `scheme R M k` representing on affine `R`-schemes the subfunctor of points satisfying `N.toSubmodule ≤ LinearMap.ker (ψ.baseChange A)`.
- When `P` is finitely generated projective of constant stalk rank `k` and `ψ` is surjective, `Module.Grassmannian.sectionOfSurjective ψ hψ hP : Spec (.of R) ⟶ scheme R M k` is a closed-immersion section factoring through the canonical isomorphism `linearKerSectionIso ψ hψ hP : Spec (.of R) ≅ (schemeLinearKerLocus k ψ).subscheme`, with kernel ideal sheaf `schemeLinearKerLocus k ψ`, accompanied by concrete `ℤ`-witnesses.

**Main declarations**

- `Module.Grassmannian.linearKerIdeal`, `Module.Grassmannian.linearKerIdeal_def`, `Module.Grassmannian.linearKerIdeal_map`, `Module.Grassmannian.linearKerIdeal_eq_bot_iff`, `Module.Grassmannian.eq_ofSurjective_of_le_ker_baseChange`: Ohm--Rush content ideal, base-change naturality, vanishing criterion, and uniqueness for projective quotients of rank `k`.
- `Module.Grassmannian.schemeLinearKerLocus`, `Module.Grassmannian.schemeLinearKerLocus_def`, `Module.Grassmannian.schemeLinearKerLocus_le_ker_toSchemeHom_iff`, `Module.Grassmannian.schemeLinearKerLocusHomEquiv`, `Module.Grassmannian.schemeLinearKerLocusHomEquiv_apply_comp_subschemeι`, `Module.Grassmannian.toSchemeHom_schemeLinearKerLocusHomEquiv_symm_apply`: quasi-coherent ideal sheaf and affine universal property for `N ≤ ker(ψ_A)`.
- `Module.Grassmannian.sectionOfSurjective`, `Module.Grassmannian.sectionOfSurjective_def`, `Module.Grassmannian.sectionOfSurjective_toSpec`, `Module.Grassmannian.linearKerSectionIso`, `Module.Grassmannian.linearKerSectionIso_hom_subschemeι`, `Module.Grassmannian.isClosedImmersion_sectionOfSurjective`, `Module.Grassmannian.ker_sectionOfSurjective`: classifying section of a surjective map onto a rank-`k` finite projective module and its isomorphism onto `(schemeLinearKerLocus k ψ).subscheme`.
- `Module.Grassmannian.exists_linearKerIdeal_eq_bot_and_ne_bot_int`, `Module.Grassmannian.exists_ne_sectionOfSurjective_fin_two_int`: concrete `ℤ`-witnesses.

**Sources**: [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Fantechi, Göttsche, Illusie et al. 2006](https://doi.org/10.1090/surv/123), *Fundamental Algebraic Geometry*; [Grothendieck & Dieudonné 1960](https://doi.org/10.1007/bf02684778), *Éléments de géométrie algébrique : I. Le langage des schémas*


### Contravariant Pullback Along Surjective Linear Maps on Grassmannian Schemes

`PaperLib.AlgebraicGeometry.Grassmannian.ClosedSubscheme.Surjective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Grassmannian/ClosedSubscheme/Surjective.lean) · 11 public theorems · 2 definitions · 291 lines

Let `R` be a commutative ring, let `M` and `M'` be `R`-modules (with no finiteness, freeness, or projectivity hypotheses on `M` or `M'`), and let `k : ℕ`. Following Grothendieck's quotient convention, `Module.Grassmannian.scheme R M k` represents `A ↦ G(k, A ⊗[R] M; A)` on affine `R`-schemes.

**Main declarations**

- `Module.Grassmannian.comapSurjective`, `Module.Grassmannian.comapSurjective_def`, `Module.Grassmannian.toSubmodule_comapSurjective`, `Module.Grassmannian.comapSurjective_injective`, `Module.Grassmannian.map_comapSurjective`, `Module.Grassmannian.comapSurjective_id`, `Module.Grassmannian.comapSurjective_comp`: contravariant pullback on Grassmannian points along surjective `R`-linear maps.
- `Module.Grassmannian.schemeSurjectiveHom`, `Module.Grassmannian.schemeSurjectiveHom_toSpec`, `Module.Grassmannian.toSchemeHom_schemeSurjectiveHom`, `Module.Grassmannian.schemeSurjectiveHom_id`, `Module.Grassmannian.schemeSurjectiveHom_comp`: glued contravariant Grassmannian scheme morphism over `Spec (.of R)` and its functoriality.
- `Module.Grassmannian.comapSurjective_proj_fin_two_int_witness`: concrete `ℤ`-witness separating kernel and non-kernel pure tensors under `comapSurjective`.

**Sources**: [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Fantechi, Göttsche, Illusie et al. 2006](https://doi.org/10.1090/surv/123), *Fundamental Algebraic Geometry*; [Grothendieck & Dieudonné 1960](https://doi.org/10.1007/bf02684778), *Éléments de géométrie algébrique : I. Le langage des schémas*


### Submodule-Vanishing Loci, Quotient Closed Immersions, and Pullback Intersections

`PaperLib.AlgebraicGeometry.Grassmannian.ClosedSubscheme.VanishingLocus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Grassmannian/ClosedSubscheme/VanishingLocus.lean) · 30 public theorems · 12 definitions · 742 lines

Let `R` be a commutative ring, let `M` and `M'` be `R`-modules (with no finiteness, freeness, or projectivity hypotheses on `M` or `M'`), and let `k : ℕ`. For a submodule `K : Submodule R M`, this module constructs the submodule-vanishing ideal `submoduleVanishingIdeal N K := N.rankLocus K 0` and its glued quasi-coherent ideal sheaf `schemeSubmoduleVanishingLocus k K` on `scheme R M k`, cutting out the points `N ∈ G(k, A ⊗[R] M; A)` satisfying `K.baseChange A ≤ N.toSubmodule` (equivalently `∀ m ∈ K, 1 ⊗ₜ m ∈ N.toSubmodule`).

**Main declarations**

- `Module.Grassmannian.submoduleVanishingIdeal`, `Module.Grassmannian.schemeSubmoduleVanishingLocus`, `Module.Grassmannian.schemeSubmoduleVanishingLocusHomEquiv`: submodule-vanishing determinantal ideal, quasi-coherent ideal sheaf, and affine point equivalence.
- `Module.Grassmannian.comapSurjectiveEquiv`, `Module.Grassmannian.schemeSurjectiveSubschemeIso`, `Module.Grassmannian.isClosedImmersion_schemeSurjectiveHom`, `Module.Grassmannian.ker_schemeSurjectiveHom`, `Module.Grassmannian.quotientSubschemeIso`, `Module.Grassmannian.isPullback_quotient_sup`: point and scheme isomorphisms onto `V_Gr(k, ker f)`, closed-immersion instance, quotient identification, and Cartesian fiber-product square for `M ⧸ (K₁ ⊔ K₂)`.
- `Module.Grassmannian.exists_submoduleVanishingIdeal_eq_bot_and_ne_bot_int`, `Module.Grassmannian.nonempty_subscheme_schemeSubmoduleVanishingLocus_span_single_int`: concrete `ℤ`-witnesses.

**Sources**: [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Fantechi, Göttsche, Illusie et al. 2006](https://doi.org/10.1090/surv/123), *Fundamental Algebraic Geometry*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Grothendieck & Dieudonné 1960](https://doi.org/10.1007/bf02684778), *Éléments de géométrie algébrique : I. Le langage des schémas*


### Faithfully Flat Descent, Product Base Decompositions, and Flag Incidence Loci

`PaperLib.AlgebraicGeometry.Grassmannian.Descent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Grassmannian/Descent.lean) · 29 public theorems · 12 definitions · 825 lines

Let `R` be a commutative ring and `M` be an arbitrary `R`-module. Building on Mathlib's Grassmannian functor `A ↦ G(k, A ⊗[R] M; A)`, `TauCeti.RingTheory.Grassmannian.Basic`, `TauCeti.RingTheory.Grassmannian.Localization`, `TauCeti.RingTheory.Grassmannian.ClosedCondition`, and `PaperLib.RingTheory.Coherent.Descent`, this module establishes Grothendieck's faithfully flat (fpqc) descent for Grassmannian points, product base decompositions over binary and finite indexed ring products, the determinantal incidence locus cutting out nested pairs `N₁ ≤ N₂`, the iterated relative flag equivalence, and concrete separation witnesses over `ℤ`:

- **Faithfully flat (fpqc) descent**: module finite presentation descends and reflects along any faithfully flat extension `A → B` (`Module.FinitePresentation.of_tensorProduct_of_faithfullyFlat` and `Module.finitePresentation_tensorProduct_iff_of_faithfullyFlat`, re-exported from `PaperLib.RingTheory.Coherent.Descent`). On Grassmannian points, base change along a faithfully flat `R`-algebra extension `A → B` reflects submodule membership (`PaperLib.Module.Grassmannian.rTensor_mem_map_iff_of_faithfullyFlat`), is injective (`PaperLib.Module.Grassmannian.map_injective_of_faithfullyFlat`), and identifies `G(k, A ⊗[R] M; A)` with the equalizer of the two overlap base changes to `B ⊗[A] B` (`PaperLib.Module.Grassmannian.faithfullyFlatDescentEquiv`, `PaperLib.Module.Grassmannian.existsUnique_map_eq_of_faithfullyFlat`).
- **Binary and finite indexed product decompositions**: coordinate projections induce canonical equivalences `G(k, (A × B) ⊗[R] M; A × B) ≃ G(k, A ⊗[R] M; A) × G(k, B ⊗[R] M; B)` (`PaperLib.Module.Grassmannian.prodBaseEquiv`, natural via `PaperLib.Module.Grassmannian.prodBaseEquiv_naturality`) and `G(k, (∀ i, A i) ⊗[R] M; ∀ i, A i) ≃ ∀ i, G(k, A i ⊗[R] M; A i)` for any finite index type (`PaperLib.Module.Grassmannian.piBaseEquiv`, natural via `PaperLib.Module.Grassmannian.piBaseEquiv_naturality`).
- **Closed incidence locus and iterated relative flag equivalence**: for points `N₁ ∈ G(k₁, A ⊗[R] M; A)` and `N₂ ∈ G(k₂, A ⊗[R] M; A)`, the content ideal `PaperLib.Module.Grassmannian.incidenceLocus N₁ N₂` of the image of `N₁` in `(A ⊗[R] M) ⧸ N₂` represents the closed condition `(map f N₁).toSubmodule ≤ (map f N₂).toSubmodule` (`PaperLib.Module.Grassmannian.incidenceLocus_le_ker_iff`, `PaperLib.Module.Grassmannian.incidenceLocus_eq_bot_iff`), commutes with base change (`PaperLib.Module.Grassmannian.incidenceLocus_map`), and is finitely generated when `M` is finite over `R` (`PaperLib.Module.Grassmannian.fg_incidenceLocus`). Nested pairs `(N₁, N₂)` in `G(k₁, P; A) × G(k₂, P; A)` correspond canonically to dependent pairs `(N₁, K)` with `K ∈ G(k₂, P ⧸ N₁; A)` (`PaperLib.Module.Grassmannian.flagEquiv`), forcing `k₂ ≤ k₁` over nontrivial rings (`PaperLib.Module.Grassmannian.le_of_nested_toSubmodule`).
- **Concrete witnesses over `ℤ`**: explicit Grassmannian points on `ℤ ⊗[ℤ] (Fin 3 → ℤ)` witness injectivity and overlap compatibility along `ℤ → Polynomial ℤ` (`PaperLib.Module.Grassmannian.intDescentWitness_polynomial`), distinctness of opposite pairings over `ℤ × ℤ` (`PaperLib.Module.Grassmannian.intProdBaseWitness_distinct`), and the asymmetry between vanishing and unit incidence loci (`PaperLib.Module.Grassmannian.intIncidenceWitness_bot_and_top`).

**Main declarations**

- `PaperLib.Module.Grassmannian.map_injective_of_faithfullyFlat`, `PaperLib.Module.Grassmannian.rTensor_mem_map_iff_of_faithfullyFlat`: separation and membership reflection along faithfully flat algebra extensions.
- `PaperLib.Module.Grassmannian.faithfullyFlatDescentEquiv`, `PaperLib.Module.Grassmannian.existsUnique_map_eq_of_faithfullyFlat`: effective fpqc descent equivalence and unique existence for Grassmannian points.
- `PaperLib.Module.Grassmannian.piBaseEquiv`, `PaperLib.Module.Grassmannian.piBaseEquiv_naturality`, `PaperLib.Module.Grassmannian.prodBaseEquiv`, `PaperLib.Module.Grassmannian.prodBaseEquiv_naturality`: finite indexed and binary product base decompositions.
- `PaperLib.Module.Grassmannian.incidenceLocus`, `PaperLib.Module.Grassmannian.incidenceLocus_le_ker_iff`, `PaperLib.Module.Grassmannian.incidenceLocus_eq_bot_iff`, `PaperLib.Module.Grassmannian.incidenceLocus_map`, `PaperLib.Module.Grassmannian.fg_incidenceLocus`: determinantal incidence ideal and its universal closed condition, base-change compatibility, and finite generation.
- `PaperLib.Module.Grassmannian.flagEquiv`, `PaperLib.Module.Grassmannian.le_of_nested_toSubmodule`: equivalence between two-step nested Grassmannian pairs and the iterated relative Grassmannian bundle, plus rank monotonicity over nontrivial rings.
- `PaperLib.Module.Grassmannian.intDescentWitness_polynomial`, `PaperLib.Module.Grassmannian.intProdBaseWitness_distinct`, `PaperLib.Module.Grassmannian.intIncidenceWitness_bot_and_top`: concrete `[Nontrivial]` witnesses over `ℤ`.

**Sources**: Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*


### Tautological Splittings, Module Functoriality, and Grassmann Biduality

`PaperLib.AlgebraicGeometry.Grassmannian.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Grassmannian/Duality.lean) · 46 public theorems · 14 definitions · 873 lines

Flags: 2 formalization caveats

This module develops tautological direct-summand splittings, boundary rank classifications, covariant isomorphism transport, surjective-pullback closed immersions, direct-sum products, the locally free direct-summand characterization, and Grassmann biduality for Grothendieck's quotient Grassmannian `Module.Grassmannian R M k` (`G(k, M; R)`) over arbitrary commutative rings:

- **Boundary points and functorial constructions**: `top` ($M \in \mathrm{Gr}_0(M; R)$), `bot` ($\bot \in \mathrm{Gr}_n(M; R)$), linear congruence `congr`, surjective pullback `comapOfSurjective`, and direct-sum product `prod`, all commuting with base change (`congr_map`, `comapEquivOfSurjective`, `map_comapOfSurjective`, `prod_injective`, `prod_map`).
- **Tautological splittings and boundary ranks**: quotient section `mkQSection`, inclusion retraction `subtypeRetraction`, complement existence `exists_isCompl`, stalk-rank additivity `rankAtStalk_toSubmodule_add`, boundary uniqueness (`instUniqueOfSubsingleton`, `instUniqueZero`, `uniqueOfRankEq`), over-rank emptiness `isEmpty_of_rankAtStalk_lt`, and free nonemptiness `nonempty_iff_le_of_basis`.
- **Direct-summand characterization and Grassmann biduality**: `directSummandEquiv` and `dualEquiv : G(k, M; R) ≃ G(l, Module.Dual R M; R)` for finite projective $M$ of constant stalk rank $k + l$, base-change compatibility `dual_map`, and integral coordinate witnesses `intCoordPlane0` and `intCoordPlane1`.

**Main declarations**

- `PaperLib.Module.Grassmannian.top`, `PaperLib.Module.Grassmannian.bot`, `PaperLib.Module.Grassmannian.congr`, `PaperLib.Module.Grassmannian.comapOfSurjective`, `PaperLib.Module.Grassmannian.prod`
- `PaperLib.Module.Grassmannian.mkQSection`, `PaperLib.Module.Grassmannian.subtypeRetraction`, `PaperLib.Module.Grassmannian.exists_isCompl`, `PaperLib.Module.Grassmannian.instFiniteToSubmodule`, `PaperLib.Module.Grassmannian.instProjectiveToSubmodule`, `PaperLib.Module.Grassmannian.rankAtStalk_toSubmodule_add`
- `PaperLib.Module.Grassmannian.instUniqueOfSubsingleton`, `PaperLib.Module.Grassmannian.instUniqueZero`, `PaperLib.Module.Grassmannian.uniqueOfRankEq`, `PaperLib.Module.Grassmannian.isEmpty_of_rankAtStalk_lt`, `PaperLib.Module.Grassmannian.nonempty_iff_le_of_basis`, `PaperLib.Module.Grassmannian.nonempty_iff_le_of_fin_basis`
- `PaperLib.Module.Grassmannian.congr_map`, `PaperLib.Module.Grassmannian.comapEquivOfSurjective`, `PaperLib.Module.Grassmannian.map_comapOfSurjective`, `PaperLib.Module.Grassmannian.prod_injective`, `PaperLib.Module.Grassmannian.prod_map`
- `PaperLib.Module.Grassmannian.directSummandEquiv`, `PaperLib.Module.Grassmannian.dual`, `PaperLib.Module.Grassmannian.dualEquiv`, `PaperLib.Module.Grassmannian.dual_map`
- `PaperLib.Module.Grassmannian.intCoordPlane0`, `PaperLib.Module.Grassmannian.intCoordPlane1`, `PaperLib.Module.Grassmannian.intCoordPlane0_ne_intCoordPlane1`, `PaperLib.Module.Grassmannian.dual_intCoordPlane0_ne_dual_intCoordPlane1`

**Sources**: Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Linear Isomorphism Transport, Slice Automorphisms, and Base Change of Grassmannian Schemes

`PaperLib.AlgebraicGeometry.Grassmannian.Functoriality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Grassmannian/Functoriality.lean) · 48 public theorems · 14 definitions · 954 lines

Let `R` be a commutative ring, let `M` and `M'` be `R`-modules (with no finiteness, freeness, or projectivity hypotheses), and let `k : ℕ`. Following Grothendieck's quotient convention, `Module.Grassmannian.scheme R M k` glues the affine charts `Spec (ChartAlgebra R x)` (`x : Fin k → M`) to represent `A ↦ G(k, A ⊗[R] M; A)`. This module develops:

1. **Covariant linear-isomorphism transport and slice automorphisms**: `mapLinearEquiv e` transports `G(k, A ⊗[R] M; A) ≃ G(k, A ⊗[R] M'; A)` along `e : M ≃ₗ[R] M'`, `ChartAlgebra.congrAlgEquiv e x` identifies `ChartAlgebra R x ≃ₐ[R] ChartAlgebra R (e ∘ x)`, and `schemeCongrHom`, `schemeCongr`, and `schemeOverCongr` glue these to scheme and `Over (Spec (.of R))` isomorphisms, with `ℤ`-coordinate-swap witnesses at `k = 1` and `k = 0`.
2. **Universal base change along commutative ring extensions**: for `[Algebra R S]`, `baseChangePointEquiv` identifies `G(k, B ⊗[S] (S ⊗[R] M); B) ≃ G(k, B ⊗[R] M; B)`, `ChartAlgebra.baseChangeAlgEquiv` identifies `S ⊗[R] ChartAlgebra R x ≃ₐ[S] ChartAlgebra S (fun i ↦ 1 ⊗ₜ[R] x i)`, and `baseChangeProj`, `baseChangeComparison`, `baseChangeIso`, and `isPullback_baseChangeProj` prove that `scheme S (S ⊗[R] M) k` is the Cartesian base change of `scheme R M k` along `Spec S ⟶ Spec R`.

**Main declarations**

- `Module.Grassmannian.scheme_hom_ext`, `Module.Grassmannian.toSchemeHom_chartHomEquiv_id`: chart-cover extensionality for morphisms out of `scheme R M k` and identification of the classifying morphism of the universal chart point with `chartι R x`.
- `Module.Grassmannian.mapLinearEquiv`, `Module.Grassmannian.ChartAlgebra.congrAlgEquiv`: covariant point and chart-algebra equivalences attached to `e : M ≃ₗ[R] M'`.
- `Module.Grassmannian.schemeCongrHom`, `Module.Grassmannian.schemeCongr`, `Module.Grassmannian.schemeOverCongr`: glued scheme morphism, scheme isomorphism, and slice isomorphism in `Over (Spec (.of R))`, together with `Module.Grassmannian.schemeCongrHom_swap_fin_two_int_one_ne_id` and `Module.Grassmannian.schemeCongrHom_swap_fin_two_int_zero_eq_id`.
- `Module.Grassmannian.baseChangePointEquiv`, `Module.Grassmannian.ChartAlgebra.baseChangeAlgEquiv`: scalar-extension equivalences on points and chart coordinate algebras along `R → S`.
- `Module.Grassmannian.baseChangeProj`, `Module.Grassmannian.baseChangeComparison`, `Module.Grassmannian.baseChangeIso`, `Module.Grassmannian.isPullback_baseChangeProj`: base-change projection, pullback comparison isomorphism, and Cartesian square for `scheme S (S ⊗[R] M) k`.

**Sources**: [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Fantechi, Göttsche, Illusie et al. 2006](https://doi.org/10.1090/surv/123), *Fundamental Algebraic Geometry*; [Grothendieck & Dieudonné 1960](https://doi.org/10.1007/bf02684778), *Éléments de géométrie algébrique : I. Le langage des schémas*


### Odd Orthogonal Dimension, Orthogonal Flags, Witt Bases, and Subspace Avoidance

`PaperLib.AlgebraicGeometry.Grassmannian.OddOrthogonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Grassmannian/OddOrthogonal.lean) · 55 public theorems · 6 definitions · 1,212 lines

Let `R` be a commutative ring and let `(M, B)` be an `R`-module equipped with a bilinear form `B`. This module develops the linear-algebraic and combinatorial foundations of odd orthogonal Grassmannians `OG(n, 2n + 1)` — classifying rank-`n` `B`-isotropic direct summands (equivalently, rank-`(n + 1)` locally free quotients in `Module.Grassmannian.scheme R M (n + 1)`) of a rank-`(2n + 1)` symmetric bilinear space:

1. **Odd orthogonal dimension and Witt chart coordinate index**: `Module.Grassmannian.oddOrthogonalDim n := n * (n + 1) / 2` satisfies `2 * oddOrthogonalDim n = n * (n + 1)` and equals `Fintype.card (WittChartCoord n)` (`n + n.choose 2`), where `WittChartCoord n := Fin n ⊕ {p : Fin n × Fin n // p.1 < p.2}` indexes the `n` middle-line coordinates and the `n.choose 2` strictly upper triangular coordinates of an odd Witt chart.
2. **Orthogonal flags and characteristic-free jump-set anti-involution**: `LinearMap.BilinForm.IsOrthogonalFlag B b` (`B.orthogonal (b.flag i) = b.flag (Fin.rev i)`), anti-diagonal unit Gram criteria over arbitrary commutative rings, triangular Gram-matrix criteria over fields, and the characteristic-free pivot anti-involution for `B`-isotropic subspaces (`rev_notMem_flagPivots_of_mem`, `middle_notMem_flagPivots`, `flagPivots_union_image_rev`, `mem_flagPivots_iff_ne_and_rev_notMem`, `mem_flagPivots_iff_rev_notMem`).
3. **Odd Witt Gram matrices, Witt bases, Witt extension, and pairwise subspace avoidance**: `Matrix.oddWitt n c`, `LinearMap.BilinForm.wittFlagEquiv n`, `LinearMap.BilinForm.IsWittBasis B c b`, orthogonal-flag reindexing along `wittFlagEquiv n`, Witt basis extension over any field `K` with `[Invertible (2 : K)]`, normalized Witt bases (`c = 1`) over `[IsAlgClosed K]`, `n`-dimensional isotropic subspaces avoiding any pair of subspaces of dimension `≤ n + 1` over `[Infinite K]`, and concrete `ℤ`-witnesses.

**Main declarations**

- `Module.Grassmannian.oddOrthogonalDim`, `Module.Grassmannian.WittChartCoord`, `Module.Grassmannian.card_wittChartCoord`, `Module.Grassmannian.natCard_ulift_wittChartCoord`: dimension `n * (n + 1) / 2` and Witt coordinate index cardinality.
- `LinearMap.BilinForm.IsOrthogonalFlag`, `LinearMap.BilinForm.isOrthogonalFlag_of_antidiagonal`, `LinearMap.BilinForm.isOrthogonalFlag_of_apply_eq_zero`, `LinearMap.BilinForm.isOrthogonalFlag_odd_of_apply_eq_zero`: orthogonal flags and Gram criteria.
- `LinearMap.BilinForm.IsOrthogonalFlag.rev_notMem_flagPivots_of_mem`, `LinearMap.BilinForm.IsOrthogonalFlag.middle_notMem_flagPivots`, `LinearMap.BilinForm.IsOrthogonalFlag.flagPivots_union_image_rev`, `LinearMap.BilinForm.IsOrthogonalFlag.mem_flagPivots_iff_ne_and_rev_notMem`, `LinearMap.BilinForm.IsOrthogonalFlag.mem_flagPivots_iff_rev_notMem`: characteristic-free isotropic pivot anti-involution.
- `Matrix.oddWitt`, `LinearMap.BilinForm.wittFlagEquiv`, `LinearMap.BilinForm.IsWittBasis`, `LinearMap.BilinForm.IsWittBasis.isOrthogonalFlag_reindex`: odd Witt Gram matrices, Witt bases, and reindexing into anti-diagonal orthogonal flags.
- `LinearMap.BilinForm.IsSymm.exists_isWittBasis_extending`, `LinearMap.BilinForm.IsSymm.exists_isWittBasis_of_isotropic`, `LinearMap.BilinForm.IsSymm.exists_isWittBasis_one`, `LinearMap.BilinForm.IsSymm.exists_isotropic_disjoint_pair`: Witt extension, normalized Witt bases over algebraically closed fields, and pairwise subspace avoidance over infinite fields.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Pragacz & Ratajski 1996](https://doi.org/10.1515/crll.1996.476.143), *A Pieri-type theorem for Lagrangian and odd Orthogonal Grassmannians.*; [Kresch & Tamvakis 2004](https://doi.org/10.1112/s0010437x03000204), *Quantum cohomology of orthogonal Grassmannians*; [Cardinali & Pasini 2013](https://doi.org/10.1007/s10801-013-0429-x), *Grassmann and Weyl embeddings of orthogonal grassmannians*


### Witt Polynomial Coordinate Charts and Global Geometry of Odd Orthogonal Grassmannians

`PaperLib.AlgebraicGeometry.Grassmannian.OddOrthogonalChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Grassmannian/OddOrthogonalChart.lean) · 43 public theorems · 13 definitions · 1,006 lines

Because `Module.Grassmannian.scheme R M k` classifies submodules `N ≤ A ⊗[R] M` whose quotient `(A ⊗[R] M) ⧸ N` is finite locally free of rank `k`, the **odd orthogonal Grassmannian** `OG(n, M, B)` of rank-`n` `B`-isotropic subbundles of a rank-`(2n + 1)` symmetric bilinear module `(M, B)` is canonically the closed subscheme `(Module.Grassmannian.schemeIsotropicLocus (n + 1) B).subscheme` inside `Module.Grassmannian.scheme R M (n + 1)` at complementary quotient rank `k = n + 1`.

**Main declarations**

- `Module.Grassmannian.wittChartMatrix`, `Module.Grassmannian.wittChartCoordOfMatrix`, `Module.Grassmannian.wittChartEquiv`, `Module.Grassmannian.wittQuotientMvPolynomialAlgEquiv`: Witt chart matrices, point equivalence, and polynomial coordinate ring isomorphism.
- `Module.Grassmannian.wittSpecChartι`, `Module.Grassmannian.wittAffineSpaceChartι`, `Module.Grassmannian.wittAffineSpaceChartι₀`, `Module.Grassmannian.isPullback_wittSpecChartι`, `Module.Grassmannian.isPullback_wittAffineSpaceChartι`, `Module.Grassmannian.range_wittAffineSpaceChartι`: Cartesian Witt open immersions from relative affine space into `(schemeIsotropicLocus (n + 1) B).subscheme`.
- `Module.Grassmannian.isProper_schemeIsotropicLocus_toSpec`, `Module.Grassmannian.nonempty_range_wittAffineSpaceChartι_inter`, `Module.Grassmannian.exists_mem_range_wittAffineSpaceChartι`, `Module.Grassmannian.smoothOfRelativeDimension_oddOrthogonal_toSpec`, `Module.Grassmannian.smooth_oddOrthogonal_toSpec`, `Module.Grassmannian.flat_oddOrthogonal_toSpec`, `Module.Grassmannian.isRegular_oddOrthogonal`, `Module.Grassmannian.isNormalScheme_oddOrthogonal`, `Module.Grassmannian.isCohenMacaulay_oddOrthogonal`, `Module.Grassmannian.isReduced_oddOrthogonal`, `Module.Grassmannian.isIntegral_oddOrthogonal`, `Module.Grassmannian.topologicalKrullDim_oddOrthogonal`: global algebro-geometric properties of the odd orthogonal Grassmannian.
- `Module.Grassmannian.ratThreeWittForm`, `Module.Grassmannian.ratThreeWittForm_nonisotropic_witness`, `Module.Grassmannian.nonempty_oddOrthogonal_rat_fin_three`: concrete `ℚ`-witnesses at `n = 1`.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Pragacz & Ratajski 1996](https://doi.org/10.1515/crll.1996.476.143), *A Pieri-type theorem for Lagrangian and odd Orthogonal Grassmannians.*; [Kresch & Tamvakis 2004](https://doi.org/10.1112/s0010437x03000204), *Quantum cohomology of orthogonal Grassmannians*; [Cardinali & Pasini 2013](https://doi.org/10.1007/s10801-013-0429-x), *Grassmann and Weyl embeddings of orthogonal grassmannians*


### Determinant Line Quotients and the Global Plücker Embedding

`PaperLib.AlgebraicGeometry.Grassmannian.Plucker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Grassmannian/Plucker.lean) · 30 public theorems · 7 definitions · 737 lines

In Grothendieck's quotient convention over an arbitrary commutative ring `A` and an arbitrary `A`-module `P`, any point `N ∈ G(k, P; A)` has quotient `Q = P ⧸ N` finitely generated, projective, and of constant stalk rank `k`, so its top exterior power `⋀[A]^k Q` is an invertible `A`-module of constant stalk rank `k.choose k = 1`. Taking the kernel of the canonical surjection `⋀^k π_N : ⋀[A]^k P →ₗ[A] ⋀[A]^k Q` defines the exterior Plücker map `PaperLib.Module.Grassmannian.pluckerPoint : G(k, P; A) → G(1, ⋀[A]^k P; A)` without any freeness, finiteness, or domain assumptions on `A` or `P`.

**Main declarations**

- `PaperLib.Module.Grassmannian.pluckerPoint`, `PaperLib.Module.Grassmannian.toSubmodule_pluckerPoint`: the exterior Plücker map `G(k, P; A) → G(1, ⋀[A]^k P; A)` and its kernel characterization.
- `PaperLib.Module.Grassmannian.functorPlucker`, `PaperLib.Module.Grassmannian.toSubmodule_functorPlucker`, `PaperLib.Module.Grassmannian.toSubmodule_functorPlucker_eq_map`: the functorial Plücker point in `G(1, A ⊗[R] ⋀[R]^k M; A)` and its comparison with `pluckerPoint` via `TauCeti.exteriorPower.equivBaseChange`.
- `PaperLib.Module.Grassmannian.wedgeSingleton`, `PaperLib.Module.Grassmannian.wedgeSingleton_apply`: the `1`-tuple `Fin 1 → ⋀[A]^k P` with sole entry `exteriorPower.ιMulti A k y`.
- `PaperLib.Module.Grassmannian.functorPlucker_map`, `PaperLib.Module.Grassmannian.pluckerNatTrans`, `PaperLib.Module.Grassmannian.pluckerNatTrans_app`: base-change naturality and the bundled natural transformation of Grassmannian functors.
- `PaperLib.Module.Grassmannian.pluckerPoint_mem_chart_wedgeSingleton_iff`, `PaperLib.Module.Grassmannian.functorPlucker_mem_chart_iff`: exact chart pullback equivalences.
- `PaperLib.Module.Grassmannian.pluckerChartFunctional`, `PaperLib.Module.Grassmannian.ker_pluckerChartFunctional`, `PaperLib.Module.Grassmannian.pluckerChartFunctional_ιMulti_self`, `PaperLib.Module.Grassmannian.eq_pluckerChartFunctional_iff`, `PaperLib.Module.Grassmannian.existsUnique_pluckerChartFunctional`, `PaperLib.Module.Grassmannian.pluckerChartFunctional_ιMulti_eq_det_chartMatrix`: the unique normalized chart linear functional `Ψ_{N, x} : ⋀[R]^k M →ₗ[R] R` and its transition-determinant formula.
- `PaperLib.Module.Grassmannian.pluckerPoint_injOn_chart`, `PaperLib.Module.Grassmannian.pluckerPoint_injective`, `PaperLib.Module.Grassmannian.functorPlucker_injective`: local chart injectivity and global injectivity of the Plücker morphism over arbitrary commutative rings and arbitrary modules.
- `PaperLib.Module.Grassmannian.intPluckerPlane01`, `PaperLib.Module.Grassmannian.intPluckerPlane23`, `PaperLib.Module.Grassmannian.intPluckerPlane01_ne_intPluckerPlane23`, `PaperLib.Module.Grassmannian.pluckerPoint_intPluckerPlane01_ne`: concrete `ℤ`-plane witnesses in `G(2, Fin 4 → ℤ; ℤ)`.

**Sources**: Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*


### Grassmannian Annihilator Duality and Hyperplane Projective Identification

`PaperLib.AlgebraicGeometry.Grassmannian.ProjectiveSpace.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Grassmannian/ProjectiveSpace/Duality.lean) · 16 public theorems · 11 definitions · 537 lines

Let `R` be a commutative ring and let `M` be a finitely generated projective `R`-module of constant stalk rank `n` at every prime ideal of `R`. For `k ≤ n`, this module establishes Grassmannian annihilator duality `scheme R M k ≅ scheme R (Module.Dual R M) (n - k)` over `Spec (.of R)`:

1. **Pointwise annihilator duality**: for any commutative `R`-algebra `A` and `N : G(k, A ⊗[R] M; A)`, `N.toSubmodule` has constant stalk rank `n - k` (`rankAtStalk_toSubmodule`), restriction `dualRestriction N` is surjective, and its kernel defines `dualPoint hn hk N` and the natural equivalence `dualPointEquiv hn hk`.
2. **Glued scheme duality and hyperplane specialization**: gluing `dualPoint` across affine charts yields `dualityHom`, `dualityIso`, and the slice isomorphism `dualityOverIso` over `Spec (.of R)`. At `k = n - 1` (`1 ≤ n`), composing with `rankOneIsoProj` gives `hyperplaneIsoProjDual` and `hyperplaneOverIsoProjDual` identifying `scheme R M (n - 1)` with `Proj (Sym_R (Module.Dual R M))`.
3. **Concrete `[Nontrivial]` witness over `ℤ`**: `dualPoint_fin_three_int_witness` exhibits a rank-`1` point on `Fin 3 → ℤ` whose dual point in `G(2, ℤ ⊗[ℤ] Module.Dual ℤ (Fin 3 → ℤ); ℤ)` contains `1 ⊗ₜ LinearMap.proj 0` and excludes `1 ⊗ₜ LinearMap.proj 1`.

**Main declarations**

- `Module.Grassmannian.rankAtStalk_toSubmodule`, `Module.Grassmannian.dualRestriction`, `Module.Grassmannian.dualPoint`, `Module.Grassmannian.dualPointEquiv`, `Module.Grassmannian.dualityHom`, `Module.Grassmannian.dualityIso`, `Module.Grassmannian.dualityOverIso`, `Module.Grassmannian.hyperplaneIsoProjDual`, `Module.Grassmannian.hyperplaneOverIsoProjDual`, `Module.Grassmannian.dualPoint_fin_three_int_witness`.

**Sources**: [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Fantechi, Göttsche, Illusie et al. 2006](https://doi.org/10.1090/surv/123), *Fundamental Algebraic Geometry*; [Grothendieck & Dieudonné 1960](https://doi.org/10.1007/bf02684778), *Éléments de géométrie algébrique : I. Le langage des schémas*


### Extreme-Rank Collapse of Grassmannian Schemes

`PaperLib.AlgebraicGeometry.Grassmannian.ProjectiveSpace.ExtremeRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Grassmannian/ProjectiveSpace/ExtremeRank.lean) · 12 public theorems · 5 definitions · 208 lines

Let `R` be a commutative ring and let `M` be an `R`-module. Following Grothendieck's quotient convention, `Module.Grassmannian.scheme R M k` glues the affine charts `Spec (ChartAlgebra R x)` (`x : Fin k → M`) to represent `A ↦ G(k, A ⊗[R] M; A)`. This module establishes collapse to the base scheme `Spec (.of R)` at both boundary ranks:

1. **Rank zero (`k = 0`)**: `topPoint R P` (`toSubmodule = ⊤`) is the unique element of `G(0, P; R)` for every `R` and `P`, so `toSpec R M 0 : scheme R M 0 ⟶ Spec (.of R)` is an isomorphism (`rankZeroIsoSpec`, `isIso_toSpec_zero`) for arbitrary `R` and `M`.
2. **Top rank (`k = n`)**: when `M` is finitely generated projective over `R` of constant stalk rank `n`, `botPoint hn` (`toSubmodule = ⊥`) is the unique element of `G(n, A ⊗[R] M; A)` (`uniqueTopRank`), so `toSpec R M n : scheme R M n ⟶ Spec (.of R)` is an isomorphism (`topRankIsoSpec`, `isIso_toSpec_of_rankAtStalk_eq`).

**Main declarations**

- `Module.Grassmannian.topPoint`, `Module.Grassmannian.rankZeroIsoSpec`, `Module.Grassmannian.isIso_toSpec_zero`.
- `Module.Grassmannian.botPoint`, `Module.Grassmannian.uniqueTopRank`, `Module.Grassmannian.topRankIsoSpec`, `Module.Grassmannian.isIso_toSpec_of_rankAtStalk_eq`.
- `Module.Grassmannian.nonempty_scheme_int_fin_two_zero_and_two`.

**Sources**: [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Fantechi, Göttsche, Illusie et al. 2006](https://doi.org/10.1090/surv/123), *Fundamental Algebraic Geometry*; [Grothendieck & Dieudonné 1960](https://doi.org/10.1007/bf02684778), *Éléments de géométrie algébrique : I. Le langage des schémas*


### Canonical Isomorphism Between Rank-One Grassmannians and `Proj (Sym_R M)`

`PaperLib.AlgebraicGeometry.Grassmannian.ProjectiveSpace.RankOne` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Grassmannian/ProjectiveSpace/RankOne.lean) · 17 public theorems · 13 definitions · 658 lines

Let `R` be an arbitrary commutative ring and let `M` be an arbitrary `R`-module. This module establishes Grothendieck's unconditional rank-one Grassmannian identification `Module.Grassmannian.scheme R M 1 ≅ Proj (TauCeti.SymmetricAlgebra.homogeneousSubmodule R M)` over `Spec (.of R)`:

1. **Affine chart dehomogenization**: for every `x : M`, dehomogenization `ChartAlgebra.dehomogenize R x : SymmetricAlgebra R M →ₐ[R] ChartAlgebra R (fun _ : Fin 1 ↦ x)` maps `SymmetricAlgebra.ι R M x` to `1` and descends to the `R`-algebra isomorphism `ChartAlgebra.rankOneAwayAlgEquiv R x` from the degree-zero homogeneous localization away from `SymmetricAlgebra.ι R M x`.
2. **Glued scheme and slice isomorphisms**: gluing `rankOneAwayAlgEquiv` across singleton charts yields `rankOneToProj`, `projToRankOne`, `rankOneIsoProj`, and the slice isomorphism `rankOneOverIsoProj` in `Over (Spec (.of R))`.

**Main declarations**

- `Module.Grassmannian.ChartAlgebra.dehomogenize`, `Module.Grassmannian.ChartAlgebra.rankOneAwayAlgEquiv`, `Module.Grassmannian.rankOneToProj`, `Module.Grassmannian.projToRankOne`, `Module.Grassmannian.rankOneIsoProj`, `Module.Grassmannian.rankOneOverIsoProj`, `Module.Grassmannian.nonempty_scheme_and_proj_int_fin_two_one`.

**Sources**: [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fantechi, Göttsche, Illusie et al. 2006](https://doi.org/10.1090/surv/123), *Fundamental Algebraic Geometry*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


### Relative Grassmannians of Quasi-Coherent Modules

`PaperLib.AlgebraicGeometry.Grassmannian.Relative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Grassmannian/Relative.lean) · 30 public theorems · 14 definitions · 880 lines

Let `X` be a scheme, let `M` be a quasi-coherent `𝒪_X`-module, and let `k : ℕ`. Over every affine open `U` of `X`, the Grassmannian scheme `Module.Grassmannian.scheme Γ(X, U) Γ(M, U) k` lies over `Spec Γ(X, U) ≅ U`. For an inclusion `i : U ⟶ V` of affine opens `U ⊆ V` in `X.AffineZariskiSite`, quasi-coherence identifies `Γ(M, U)` with the base change `Γ(X, U) ⊗[Γ(X, V)] Γ(M, V)`, so `Module.Grassmannian.scheme` over `U` is the Cartesian base change of `Module.Grassmannian.scheme` over `V`. Gluing these charts via `AlgebraicGeometry.Scheme.Cover.RelativeGluingData` produces the **relative Grassmannian** `M.grassmannian k ⟶ X` (`Gr_X(k, M)`).

**Main definitions**

- `AlgebraicGeometry.Scheme.Modules.restrictionBaseChangeEquiv`, `AlgebraicGeometry.Scheme.Modules.restrictionGrassmannianHom`, `AlgebraicGeometry.Scheme.Modules.relativeGrassmannianFunctor`, `AlgebraicGeometry.Scheme.Modules.relativeGrassmannianToSpec`: gluing diagram of affine Grassmannian charts over `X.AffineZariskiSite`.
- `AlgebraicGeometry.Scheme.Modules.grassmannianGluingData`, `AlgebraicGeometry.Scheme.Modules.grassmannian`, `AlgebraicGeometry.Scheme.Modules.grassmannianToBase`, `AlgebraicGeometry.Scheme.Modules.grassmannianCover`: glued relative Grassmannian scheme over `X`, its structure morphism, and its Cartesian affine-base open cover.
- `AlgebraicGeometry.Scheme.Modules.grassmannianIsoOfIsAffine`, `AlgebraicGeometry.Scheme.Modules.grassmannianSpecIso`, `AlgebraicGeometry.Scheme.Modules.grassmannianFiberIso`: canonical comparisons over affine schemes, affine spectra `Spec R`, and residue-field points `Spec (X.residueField x)`.

**Main results**

- `AlgebraicGeometry.Scheme.Modules.equifibered_relativeGrassmannianToSpec`, `AlgebraicGeometry.Scheme.Modules.isPullback_grassmannianCover`: Cartesian naturality of the gluing diagram and pullback identification of the affine-base chart cover.
- `AlgebraicGeometry.Scheme.Modules.grassmannianToBase_iff_forall_isAffineOpen`: Zariski-local descent at the target for morphism properties of `M.grassmannianToBase k`.
- `AlgebraicGeometry.Scheme.Modules.isIso_grassmannianToBase_zero`, `AlgebraicGeometry.Scheme.Modules.isEmpty_grassmannian_of_iSup_eq_top`, `AlgebraicGeometry.Scheme.Modules.isEmpty_grassmannian_of_affineOpenCover`, `AlgebraicGeometry.Scheme.Modules.isEmpty_grassmannian_of_forall_span_fin_lt`: rank-zero collapse and rank-bound emptiness criteria.
- `AlgebraicGeometry.Scheme.Modules.isPullback_grassmannianFiber_of_mem`, `AlgebraicGeometry.Scheme.Modules.nonempty_grassmannianFiber_iff_le_finrank`: residue-field fiber pullback square and finite-type nonemptiness characterization.

**Sources**: [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Fantechi, Göttsche, Illusie et al. 2006](https://doi.org/10.1090/surv/123), *Fundamental Algebraic Geometry*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck & Dieudonné 1960](https://doi.org/10.1007/bf02684778), *Éléments de géométrie algébrique : I. Le langage des schémas*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


### Infinitesimal Deformations, Zariski Tangent Spaces, and Chart Derivations of Grassmannians

`PaperLib.AlgebraicGeometry.Grassmannian.Tangent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Grassmannian/Tangent.lean) · 26 public theorems · 21 definitions · 940 lines

First-order infinitesimal deformation theory of Grothendieck's Grassmannian functor `A ↦ G(k, A ⊗[R] M; A)` along trivial square-zero extensions `TrivSqZeroExt A I` and dual numbers `DualNumber A`:

1. **Square-zero lifts**: `trivSqZeroExtTensorEquiv` decomposes `TrivSqZeroExt A I ⊗[R] M`, and `squareZeroLiftSubmodule` defines the `(TrivSqZeroExt A I)`-submodule lifting `N` along `θ`.
2. **Fiber classification and Zariski tangent spaces**: `squareZeroLift` and `squareZeroFiberEquiv` classify the fiber along `TrivSqZeroExt.fstHom`; `dualNumberFiberEquiv`, `dualNumberFiberEquiv_naturality`, and `rankAtStalk_tangentHom` specialize to `DualNumber A`.
3. **Chart openness and derivations**: `mem_chart_trivSqZeroExt_iff` proves infinitesimal openness of standard charts, and `chartDerivationLinearEquiv` identifies `R`-derivations of `ChartAlgebra R x` into `I` `A`-linearly with `Hom_A(N_x, I ⊗[A] ((A ⊗[R] M) ⧸ N_x))`.
4. **Integral witnesses**: `intTangentBasePoint`, `intTangentDeform0`, and `intTangentDeform1` exhibit three distinct dual-number deformations over `ℤ`.

**Main declarations**

- `PaperLib.Module.Grassmannian.trivSqZeroExtTensorEquiv`, `PaperLib.Module.Grassmannian.squareZeroLiftSubmodule`, `PaperLib.Module.Grassmannian.squareZeroLift`, `PaperLib.Module.Grassmannian.squareZeroFiberEquiv`
- `PaperLib.Module.Grassmannian.dualNumberFiberEquiv`, `PaperLib.Module.Grassmannian.dualNumberFiberEquiv_naturality`, `PaperLib.Module.Grassmannian.rankAtStalk_tangentHom`
- `PaperLib.Module.Grassmannian.mem_chart_trivSqZeroExt_iff`, `PaperLib.Module.Grassmannian.chartDerivationLinearEquiv`
- `PaperLib.Module.Grassmannian.intTangentBasePoint`, `PaperLib.Module.Grassmannian.intTangentDeform0`, `PaperLib.Module.Grassmannian.intTangentDeform1`, `PaperLib.Module.Grassmannian.exists_three_distinct_dualNumber_deformations_int`

**Sources**: [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*


