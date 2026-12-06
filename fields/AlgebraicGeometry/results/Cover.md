# Cover

Area `PaperLib.AlgebraicGeometry.Cover` of DeepMind's PaperLib: 2 modules, 163 public theorems, 15 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Refinement` | 82 | Refinements, Global Sections, and Unconditional Sheaf Descent for Pre-`0`-Hypercovers |
| `SubcanonicalDescent` | 81 | Subcanonical Cover Gluing, Monomorphism Descent, and Locally Split Morphisms |

### Refinements, Global Sections, and Unconditional Sheaf Descent for Pre-`0`-Hypercovers

`PaperLib.AlgebraicGeometry.Cover.Refinement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Cover/Refinement.lean) · 82 public theorems · 6 definitions · 818 lines

This module develops the refinement preorder, split-family characterizations, pullback functoriality, unconditional presheaf amalgamation, and principal affine open-cover section criteria for indexed families of morphisms (`CategoryTheory.PreZeroHypercover`):

- **Refinement morphisms and preorder (`PreZeroHypercover.Refines`)**: an indexed family `𝒰` over `S` refines `𝒱` when `Nonempty (𝒰.Hom 𝒱)` holds across arbitrary index universes. Refinement is reflexive, transitive, invariant under isomorphism, bijective reindexing, and deduplication (`shrink`), monotone on generated sieves (`sieve₀`), and functorial under functors (`map`) and base change (`Hom.pullback₁`, `Refines.pullback₁`, `Refines.pullback₂`). Disjoint sums (`sum`) furnish binary joins, pairwise fiber products (`inter`) furnish binary meets when pullbacks exist, `empty S` is the bottom element, and `singleton (𝟙 S)` is the top element. On schemes, quasi-compactness transfers forward along refinements (`AlgebraicGeometry.QuasiCompactCover.of_refines`).
- **Global sections and split families (`PreZeroHypercover.HasSection`)**: an indexed family `𝒰` over `S` admits a global section when `s ≫ 𝒰.f i = 𝟙 S` for some `i : 𝒰.I₀` and `s : S ⟶ 𝒰.X i` (equivalently, some leg `𝒰.f i` is a split epimorphism). This is equivalent both to `(singleton (𝟙 S)).Refines 𝒰` and to `𝒰.sieve₀ = ⊤` (`hasSection_tfae`). Pulling back any family `𝒰` along one of its own legs `𝒰.f i` universally splits via `pullback.diagonal (𝒰.f i)` (`hasSection_pullback₁_self`), and `𝒰.Refines 𝒱` holds if and only if `𝒱.pullback₁ (𝒰.f i)` admits a global section for every `i : 𝒰.I₀` (`refines_iff_forall_hasSection_pullback₁`).
- **Unconditional presheaf separation and sheaf descent**: without any pullback or Grothendieck topology hypotheses on `C`, any split family `𝒰` satisfies both `𝒰.presieve₀.IsSeparatedFor P` and `𝒰.presieve₀.IsSheafFor P` for every `Type*`-valued presheaf `P` (with explicit amalgamation formula `P.map h.sectionHom.op (x (𝒰.f h.idx) _)`), and hence objectwise for category-valued presheaves via `coyoneda`.
- **Principal affine open covers and polynomial witnesses**: on `Spec R`, the principal affine open cover `Scheme.affineOpenCoverOfSpanRangeEqTop s hs` admits a global section if and only if some generator `s i` is a unit in `R` (`hasSection_affineOpenCoverOfSpanRangeEqTop_iff`). Over `ℚ[X]`, `Spec (.of (Polynomial ℚ))` is nontrivial and carries explicit two-chart principal open covers `![1, X]` (split) and `![X, 1 - X]` (non-split), exhibiting strict refinement asymmetry.

**Main declarations**

- `CategoryTheory.PreZeroHypercover.Hom.pullback₁`, `Hom.pullback₁_def`, `Hom.pullback₁_s₀`, `Hom.pullback₁_h₀`, `Hom.id_pullback₁`, `Hom.comp_pullback₁`: functorial base change of refinement morphisms along `g : T ⟶ S`.
- `CategoryTheory.PreZeroHypercover.Refines`, `CategoryTheory.PreZeroHypercover.refines_def`, `CategoryTheory.PreZeroHypercover.refines_iff_nonempty_hom`, `CategoryTheory.PreZeroHypercover.refines_iff`, `CategoryTheory.PreZeroHypercover.Refines.someHom`: universe-polymorphic refinement preorder on `PreZeroHypercover S` and choice of witnessing refinement morphism.
- `CategoryTheory.PreZeroHypercover.sum_refines_iff`, `refines_inter_iff`, `Refines.pullback₁`, `Refines.pullback₂`, `Refines.sieve₀_le`, `AlgebraicGeometry.QuasiCompactCover.of_refines`: join, meet, base-change, sieve-monotonicity, and scheme quasi-compactness laws.
- `CategoryTheory.PreZeroHypercover.HasSection`, `HasSection.idx`, `HasSection.sectionHom`, `singleton_id_refines_iff`, `sieve₀_eq_top_iff`, `hasSection_tfae`: global-section predicate, extracted witnesses, and three-way characterization.
- `CategoryTheory.PreZeroHypercover.HasSection.pullback₁`, `hasSection_pullback₁_self`, `refines_iff_forall_hasSection_pullback₁`: pullback stability, universal diagonal splitting, and refinement-splitting duality.
- `CategoryTheory.PreZeroHypercover.HasSection.isSeparatedFor`, `HasSection.isSheafFor`, `HasSection.amalgamate_eq`, `HasSection.isSheafFor_coyoneda`: unconditional presheaf separation and sheaf amalgamation.
- `AlgebraicGeometry.Scheme.hasSection_affineOpenCoverOfSpanRangeEqTop_iff`, `nontrivial_spec_polynomial`, `hasSection_affineOpenCover_one_X_rat`, `not_hasSection_affineOpenCover_X_oneSubX_rat`, `exists_openCover_hasSection_and_not_hasSection_spec_polynomial_rat`: unit criterion and `[Nontrivial]` witnesses on `Spec (.of (Polynomial ℚ))`.

**Literature-linked results**

- *theorem, exact match* — Sieve monotonicity and equivalence under mutual refinement, coproduct refinement universal property, and affine open-cover section witnesses. (4 declarations; Artin, Grothendieck & Verdier 1972; Mac Lane & Moerdijk 1994)

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Mac Lane & Moerdijk 1994](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic*; [Vistoli 2004](https://doi.org/10.48550/arxiv.math/0412512), *Notes on Grothendieck topologies, fibered categories and descent theory*


### Subcanonical Cover Gluing, Monomorphism Descent, and Locally Split Morphisms

`PaperLib.AlgebraicGeometry.Cover.SubcanonicalDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Cover/SubcanonicalDescent.lean) · 81 public theorems · 9 definitions · 922 lines

This module develops subcanonical cover amalgamation, relative $S$-morphism descent, universe-polymorphic subcanonical descent of monomorphisms, isomorphisms, and pullback squares, morphisms splitting along an indexed family, the characterization of isomorphisms as subcanonically locally split monomorphisms, and `[Nontrivial]` sharpness and fppf/fpqc-splitting witnesses on polynomial spectra:

1. **Subcanonical `0`-Hypercover Amalgamation (`CategoryTheory.Precoverage.ZeroHypercover`)**: Restriction along a subcanonical `0`-hypercover $\mathcal{U}$ (in any index universe $w$) gives `ZeroHypercover.homEquiv`, preserving $\mathrm{id}_X$ (`ZeroHypercover.glueMorphisms_f`, `ZeroHypercover.homEquiv_id`) and postcomposition (`ZeroHypercover.glueMorphisms_comp`, `ZeroHypercover.homEquiv_comp`).
2. **Universe-Polymorphic Subcanonical Descent (`CategoryTheory.Precoverage.ZeroHypercover`)**: Along arbitrary $J$-covers $\mathcal{U}$ (in any index universe $w$) for a base-change-stable subcanonical precoverage $J$, monomorphisms, isomorphisms, and pullback squares descend (`ZeroHypercover.mono_iff_forall_pullback_snd`, `ZeroHypercover.isIso_iff_forall_pullback_snd`, `ZeroHypercover.isPullback_iff_forall_zeroHypercover`, `ZeroHypercover.instIsLocalAtTargetMonomorphisms`).
3. **Morphisms Splitting Along a Family (`CategoryTheory.PreZeroHypercover.IsSplitAlong`)**: Splitting along $\mathcal{U}$ is equivalent to every projection $X \times_S U_i \to U_i$ being a split epimorphism (`PreZeroHypercover.isSplitAlong_iff_forall_isSplitEpi_pullback_snd`), is contravariant along refinements (`PreZeroHypercover.IsSplitAlong.of_hom`), is stable under base change (`PreZeroHypercover.IsSplitAlong.pullback₁`), and characterizes isomorphisms among monomorphisms on subcanonical covers (`ZeroHypercover.isIso_iff_mono_and_isSplitAlong`).
4. **Relative $S$-Scheme Descent and Subcanonical Topologies on `Scheme.{u}`**: On `Scheme.{u}`, amalgamation specializes to `Scheme.Cover.homEquiv`, relative $S$-morphism locality `Scheme.Cover.isOver_iff_of_cover`, `Scheme.Cover.overHomEquiv`, and `Scheme.Cover.overCatHomEquiv` (`Scheme.Cover.glueMorphismsOver`), together with cover descent across the fpqc, pro-étale, fppf, étale, Nisnevich, and Zariski precoverages, single-morphism fpqc descent, and fpqc/fppf `DescendsAlong` for monomorphisms.
5. **Sharpness and fppf/fpqc-Splitting Witnesses on Polynomial Spectra**: `AlgebraicGeometry.codiagSpecRatPoly` on $\mathrm{Spec}(\mathbb{Q}[X])$ splits along every indexed family yet is not a monomorphism, while `AlgebraicGeometry.specComplexOverRealPoly` on $\mathrm{Spec}(\mathbb{C}[X]) \to \mathrm{Spec}(\mathbb{R}[X])$ splits along its singleton fppf/fpqc cover yet admits no global section and is neither a monomorphism nor an isomorphism.

**Main declarations**

- `CategoryTheory.Precoverage.ZeroHypercover.homEquiv`, `CategoryTheory.Precoverage.ZeroHypercover.glueMorphisms_f`, `CategoryTheory.Precoverage.ZeroHypercover.glueMorphisms_comp`: subcanonical amalgamation.
- `CategoryTheory.Precoverage.ZeroHypercover.mono_iff_forall_pullback_snd`, `CategoryTheory.Precoverage.ZeroHypercover.instIsLocalAtTargetMonomorphisms`, `CategoryTheory.Precoverage.ZeroHypercover.isIso_iff_forall_pullback_snd`, `CategoryTheory.Precoverage.ZeroHypercover.isPullback_iff_forall_zeroHypercover`: universe-polymorphic subcanonical descent of `Mono`, `IsIso`, and `IsPullback`.
- `CategoryTheory.PreZeroHypercover.IsSplitAlong`, `CategoryTheory.PreZeroHypercover.IsSplitAlong.sectionHom`, `CategoryTheory.Precoverage.ZeroHypercover.isIso_iff_mono_and_isSplitAlong`: local splitting and characterization of isomorphisms as locally split monomorphisms.
- `AlgebraicGeometry.Scheme.Cover.homEquiv`, `AlgebraicGeometry.Scheme.Cover.isOver_iff_of_cover`, `AlgebraicGeometry.Scheme.Cover.overHomEquiv`, `AlgebraicGeometry.Scheme.Cover.glueMorphismsOver`, `AlgebraicGeometry.Scheme.Cover.overCatHomEquiv`, `AlgebraicGeometry.instDescendsAlongMonomorphismsFpqc`: relative $S$-scheme descent and subcanonical scheme topologies.
- `AlgebraicGeometry.codiagSpecRatPoly`, `AlgebraicGeometry.specComplexOverRealPoly`: `[Nontrivial]` polynomial-spectrum witnesses.

**Literature-linked results**

- *theorem, exact match* — Pullback characterization of locally split morphisms, isomorphism descent from monomorphism + local splitting, and C/R fpqc descent witness. (4 declarations; Vistoli 2004; Artin, Grothendieck & Verdier 1972; Grothendieck & Raynaud 1971)

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Vistoli 2004](https://doi.org/10.48550/arxiv.math/0412512), *Notes on Grothendieck topologies, fibered categories and descent theory*; [Grothendieck & Raynaud 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*


