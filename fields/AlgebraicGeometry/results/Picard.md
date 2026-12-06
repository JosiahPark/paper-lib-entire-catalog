# Picard

Area `PaperLib.AlgebraicGeometry.Picard` of DeepMind's PaperLib: 9 modules, 343 public theorems, 114 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Affine` | 26 | The Affine Picard Isomorphism $\mathrm{Pic}(R) \cong \mathrm{Pic}(\mathrm{Spec}\,R)$ |
| `Ample` | 51 | Ample Line Bundles: Tensor Closure, Pullback, and Projective-Line Witnesses |
| `Basic` | 68 | Global Sections, Triviality Criteria, and the Picard Functor |
| `Cech` | 13 | The Cohomological Isomorphism $\mathrm{Pic}(X) \cong \check{H}^1(X, \mathcal{O}_X^\times)$ |
| `Cocycle` | 50 | Multiplicative Čech `1`-Cocycles and Glued Invertible Sheaves |
| `DegreeCoset` | 50 | Integer-Indexed Degree Subfunctors, Base-Point Twists, and Genus Zero |
| `DolgachevTwistingInterop/EquivariantPicardBridge` | 32 | Equivariant Picard Dolgachev Obstructions and Čech Data of Serre Twisting Sheaves |
| `EtaleComparison` | 50 | Zariski, Étale, and Fppf Comparison of Relative Picard Sheaves |
| `ZariskiSeparated` | 3 | Zariski Separatedness of the Relative Picard Presheaf |

### The Affine Picard Isomorphism $\mathrm{Pic}(R) \cong \mathrm{Pic}(\mathrm{Spec}\,R)$

`PaperLib.AlgebraicGeometry.Picard.Affine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Picard/Affine.lean) · 26 public theorems · 7 definitions · 612 lines

For a commutative ring $R$, the associated quasi-coherent sheaf functor $M \mapsto \widetilde{M}$ identifies invertible $R$-modules with invertible $\mathcal{O}_{\mathrm{Spec}\,R}$-modules, with quasi-inverse given by global sections $\mathcal{L} \mapsto \Gamma(\mathrm{Spec}\,R, \mathcal{L})$. Passing to isomorphism classes yields a canonical multiplicative group isomorphism $\mathrm{Pic}(R) \xrightarrow{\sim} \mathrm{Pic}(\mathrm{Spec}\,R)$ that commutes with extension of scalars along ring homomorphisms $\varphi \colon R \to S$ and scheme pullback along $\mathrm{Spec}\,\varphi$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.isInvertible_tilde_iff` and `TauCeti.AlgebraicGeometry.isInvertible_tilde`: the associated sheaf $\widetilde{M}$ on $\mathrm{Spec}\,R$ is invertible if and only if $M$ is an invertible $R$-module.
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.tilde` and `TauCeti.AlgebraicGeometry.InvertibleSheaf.tildeCongr`: the invertible sheaf $\widetilde{M}$ on $\mathrm{Spec}\,R$ attached to an invertible $R$-module $M$, functorial in linear equivalences.
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.invertible_moduleSpecΓ`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.fromTildeΓIso`, and `TauCeti.AlgebraicGeometry.InvertibleSheaf.fromTildeΓIso_def`: global sections of an invertible sheaf $\mathcal{L}$ on $\mathrm{Spec}\,R$ form an invertible $R$-module whose associated invertible sheaf is canonically isomorphic to $\mathcal{L}$.
- `TauCeti.AlgebraicGeometry.specPicHom` and `TauCeti.AlgebraicGeometry.specPicMulEquiv`: the affine Picard comparison homomorphism and group isomorphism $\mathrm{Pic}(R) \simeq^* \mathrm{Pic}(\mathrm{Spec}\,R)$.
- `TauCeti.AlgebraicGeometry.pullback_specPicMulEquiv`, `TauCeti.AlgebraicGeometry.pullbackHom_comp_specPicMulEquiv`, and `TauCeti.AlgebraicGeometry.pullback_mk_tilde_algebraMap`: naturality of the affine Picard isomorphism under ring homomorphisms and scheme pullback.
- `TauCeti.AlgebraicGeometry.affinePicMulEquiv`: the canonical group isomorphism $\mathrm{Pic}(X) \simeq^* \mathrm{Pic}(\Gamma(X, \top))$ for any affine scheme $X$.
- `TauCeti.AlgebraicGeometry.LineBundleClass.subsingleton_of_isAffine_of_isLocalRing`, `TauCeti.AlgebraicGeometry.LineBundleClass.subsingleton_of_isAffine_of_finite_maximalSpectrum`, `TauCeti.AlgebraicGeometry.LineBundleClass.subsingleton_of_isAffine_of_isGCDMonoid`, `TauCeti.AlgebraicGeometry.LineBundleClass.subsingleton_spec_of_finite_maximalSpectrum`, `TauCeti.AlgebraicGeometry.LineBundleClass.subsingleton_spec_of_isGCDMonoid`, and `TauCeti.AlgebraicGeometry.LineBundleClass.subsingleton_spec_int`: vanishing of $\mathrm{Pic}(X)$ over local, semilocal, and GCD affine coordinate rings, including $\mathrm{Spec}\,\mathbb{Z}$.
- `TauCeti.AlgebraicGeometry.classGroupMulEquivSpecPic`: the canonical isomorphism $\mathrm{Cl}(R) \simeq^* \mathrm{Pic}(\mathrm{Spec}\,R)$ for an integral domain $R$.
- `CommRing.Pic.nontrivial_zsqrtd_neg_five` and `TauCeti.AlgebraicGeometry.LineBundleClass.nontrivial_spec_zsqrtd_neg_five`: nontriviality of $\mathrm{Pic}(\mathbb{Z}[\sqrt{-5}])$ and $\mathrm{Pic}(\mathrm{Spec}\,\mathbb{Z}[\sqrt{-5}])$.

**Literature-linked results**

- *theorem, exact match* — Equivalence of invertible R-modules and invertible sheaves on Spec R, base-change naturality, vanishing of Pic(X) on local/semilocal/GCD affine schemes, and nontriviality of Pic(Z[sqrt(-5)]). (36 declarations; Hartshorne 1977; Eisenbud 1995; Grothendieck & Dieudonné 1971)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*


### Ample Line Bundles: Tensor Closure, Pullback, and Projective-Line Witnesses

`PaperLib.AlgebraicGeometry.Picard.Ample` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Picard/Ample.lean) · 51 public theorems · 6 definitions · 1,024 lines

An isomorphism class `a ∈ Pic(X)` on a scheme `X` is ample (`LineBundleClass.IsAmple`) if `X` is quasi-compact and covered by affine nonvanishing loci `X_s` of global sections of positive powers `aⁿ`. This module establishes permanence properties of ample line-bundle classes on arbitrary schemes together with sharp positive and negative witnesses on the projective line `ℙ¹_K`:

- every global-section nonvanishing locus `X_s` of an invertible sheaf is retrocompact, so any scheme carrying an ample line-bundle class is quasi-separated;
- on a quasi-compact quasi-separated scheme, local sections `t ∈ Γ(M, X_s)` extend to global sections `u ∈ Γ(L^{⊗ k} ⊗ M, ⊤)` (`k ≥ 1`) with `u|_{X_s} = s|_{X_s}^{⊗ k} ⊗ t` and `X_u = X_t`, making the affine nonvanishing loci of positive powers of an ample class a topological basis;
- twisting any invertible sheaf `F` by `aⁿ` for sufficiently large `n ≥ N` covers `X` by affine nonvanishing loci and yields global generation;
- ampleness is closed under tensoring with globally generated invertible sheaves, positive powers (`(aⁿ).IsAmple ↔ a.IsAmple` for `n > 0`), multiplication in `Pic(X)`, pullback along affine morphisms (including closed immersions and finite morphisms), and pullback along open immersions and general immersions from quasi-compact sources;
- on `ℙ¹_K` over any field `K`, `[𝒪(d)]` is ample if and only if `d > 0`; hence `Pic(ℙ¹_K)` is nontrivial, and `[𝒪(1)]` and `[𝒪]` on `ℙ¹_ℚ` witness satisfiability and non-triviality.

**Main declarations**

- `TauCeti.AlgebraicGeometry.InvertibleSheaf.IsAmple`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.npow`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.npowSection`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.tensorPowLeft`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.tensorPowLeftSection`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.mulPowSection`: ampleness predicate and concrete iterated tensor powers.
- `AlgebraicGeometry.Scheme.Modules.isRetrocompact_nonvanishingLocus`, `TauCeti.AlgebraicGeometry.LineBundleClass.IsAmple.quasiSeparatedSpace`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.exists_tensorPowLeftSection_nonvanishingLocus_eq`, `TauCeti.AlgebraicGeometry.LineBundleClass.IsAmple.exists_mem_nonvanishingLocus_le`, `TauCeti.AlgebraicGeometry.LineBundleClass.IsAmple.isBasis_affine_nonvanishingLocus`: retrocompactness, section extension, and the affine nonvanishing neighborhood basis.
- `TauCeti.AlgebraicGeometry.LineBundleClass.IsAmple.exists_forall_ge_isGloballyGenerated`, `TauCeti.AlgebraicGeometry.LineBundleClass.IsAmple.mul_of_isGloballyGenerated`, `TauCeti.AlgebraicGeometry.LineBundleClass.isAmple_pow_iff`, `TauCeti.AlgebraicGeometry.LineBundleClass.IsAmple.mul`: asymptotic global generation, power characterization, and tensor closure.
- `TauCeti.AlgebraicGeometry.LineBundleClass.IsAmple.pullback_of_isAffineHom`, `TauCeti.AlgebraicGeometry.LineBundleClass.IsAmple.pullback_of_isOpenImmersion`, `TauCeti.AlgebraicGeometry.LineBundleClass.IsAmple.pullback_of_isImmersion`: pullback stability.
- `TauCeti.AlgebraicGeometry.projectiveLine.isAmple_twistingSheaf_iff`, `TauCeti.AlgebraicGeometry.projectiveLine.not_isQuasiAffine`, `TauCeti.AlgebraicGeometry.projectiveLine.instNontrivialLineBundleClass`: twisting-sheaf characterization and nontriviality of `Pic(ℙ¹_K)`.

**Literature-linked results**

- *theorem, exact match* — Retrocompactness of X_s, quasi-separatedness under ampleness, extension of sections from X_s, asymptotic global generation, affine/immersion pullback closure, and [O(d)] ampleness iff d > 0 on P^1. (52 declarations; Hartshorne 1977; Lazarsfeld 2004; Grothendieck & Dieudonné 1971)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*


### Global Sections, Triviality Criteria, and the Picard Functor

`PaperLib.AlgebraicGeometry.Picard.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Picard/Basic.lean) · 68 public theorems · 9 definitions · 1,028 lines

For an invertible `𝒪_X`-module `M` on a scheme `X`, a section `s ∈ Γ(M, U)` is nowhere vanishing on `U` when its nonvanishing locus `X_s` equals `U`. Globally (`U = ⊤`), nowhere-vanishing sections correspond bijectively to isomorphisms `𝒪_X ≅ M`, yielding a global-section characterization of triviality in the Picard group `LineBundleClass X`. We also package contravariant pullback of line-bundle classes into the multiplicative and additive Picard functors and establish the exact compatibility of nonvanishing loci with scheme pullbacks (`Y_{f^* s} = f⁻¹(X_s)`) and tensor products (`X_{s ⊗ t} = X_s ∩ X_t`).

**Main declarations**

- `AlgebraicGeometry.Scheme.Modules.IsNowhereVanishing`: predicate that `M.nonvanishingLocus s = U`, together with positive and negative witnesses on `Spec ℤ` (`AlgebraicGeometry.Scheme.Modules.exists_isNowhereVanishing_spec_int`, `AlgebraicGeometry.Scheme.Modules.exists_not_isNowhereVanishing_spec_int`).
- `AlgebraicGeometry.Scheme.Modules.isIso_unitHomEquivTop_symm_iff`: the morphism `𝒪_X ⟶ M` determined by `s ∈ Γ(M, ⊤)` is an isomorphism if and only if `M.nonvanishingLocus s = ⊤`.
- `AlgebraicGeometry.Scheme.Modules.unitIsoEquivNonvanishingSection`: canonical equivalence between isomorphisms `𝒪_X ≅ M` and nowhere-vanishing global sections `{s : Γ(M, ⊤) // X_s = ⊤}`.
- `TauCeti.AlgebraicGeometry.LineBundleClass.mk_eq_one_iff_exists_nonvanishingLocus_eq_top`: `[L] = 1` in `Pic(X)` if and only if `L` admits a global section `s` with `X_s = ⊤`.
- `TauCeti.AlgebraicGeometry.LineBundleClass.exists_linearEquiv_basicOpen_eq_nonvanishingLocus`: when `[L] = 1`, existence of `Φ : Γ(L, ⊤) ≃ₗ[Γ(X, ⊤)] Γ(X, ⊤)` with `D(Φ s) = X_s`.
- `TauCeti.AlgebraicGeometry.LineBundleClass.pullbackMulEquiv`: group isomorphism `Pic(X) ≃* Pic(Y)` induced by a scheme isomorphism `e : Y ≅ X`.
- `TauCeti.AlgebraicGeometry.picardFunctor` and `TauCeti.AlgebraicGeometry.picardAddFunctor`: the contravariant Picard functors `Schemeᵒᵖ ⥤ CommGrpCat` and `Schemeᵒᵖ ⥤ AddCommGrpCat`.
- `AlgebraicGeometry.Scheme.Modules.nonvanishingLocus_pullbackSections`: `((pullback f).obj M).nonvanishingLocus (f.pullbackSections M U s) = f ⁻¹ᵁ M.nonvanishingLocus s`.
- `AlgebraicGeometry.Scheme.Modules.nonvanishingLocus_sectionsFunctor_μ_tmul` and `TauCeti.AlgebraicGeometry.InvertibleSheaf.tmulSection`: tensor-product section construction and the identity `X_{s ⊗ t} = X_s ⊓ X_t`.

**Literature-linked results**

- *theorem, exact match* — Bijection between isomorphisms O_X ≅ M and nowhere-vanishing global sections, [L] = 1 criterion in Pic(X), compatibility of nonvanishing loci with pullbacks and tensor products, and Spec Z witnesses. (69 declarations; Hartshorne 1977; Grothendieck & Dieudonné 1971)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*


### The Cohomological Isomorphism $\mathrm{Pic}(X) \cong \check{H}^1(X, \mathcal{O}_X^\times)$

`PaperLib.AlgebraicGeometry.Picard.Cech` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Picard/Cech.lean) · 13 public theorems · 23 definitions · 1,001 lines

For an arbitrary scheme `X`, this module descends the cocycle-gluing construction of `PaperLib.AlgebraicGeometry.Picard.Cocycle` to an injective homomorphism `CoverUnitCechH1 U →* LineBundleClass X` whose image consists of the Picard classes trivialized on every member of an open cover `U`, identifies `CoverUnitCechH1 U` with degree-`1` homology of the Čech cochain complex (with alternating-sign differential) `Č•(U, 𝒪_X^×)` naturally under cover refinements, and passes to the colimit over point-neighborhood open covers to establish the canonical isomorphism `Ȟ¹(X, 𝒪_X^×) ≃+ Additive (LineBundleClass X)` with no extra hypotheses on `X`.

**Main declarations**

- `AlgebraicGeometry.Scheme.additiveUnitSheaf`: the sheaf `𝒪_X^×` of regular units written additively on an arbitrary scheme `X`.
- `AlgebraicGeometry.coverUnitCechH1ToPic`, `AlgebraicGeometry.mk_gluedInvertibleSheaf_pullbackHom`, `AlgebraicGeometry.coverUnitCechH1ToPic_pullbackHom`: injective group homomorphism `CoverUnitCechH1 U →* LineBundleClass X` with range `⨅ i, (LineBundleClass.pullbackHom (U i).ι).ker`, together with its compatibility under cover refinement.
- `AlgebraicGeometry.homologyOneCechUnitsAddEquiv`: isomorphism between degree-`1` homology of the Čech cochain complex (with alternating-sign differential) `Č•(U, 𝒪_X^×)` and `Additive (CoverUnitCechH1 U)`.
- `AlgebraicGeometry.exists_pointOpenCover_mem_range`, `AlgebraicGeometry.small_lineBundleClass`: every Picard class lies in the image of `coverUnitCechH1ToPic` for some point-neighborhood open cover, so `LineBundleClass X` is `u`-small.
- `AlgebraicGeometry.cechCohomologyOneUnitsAddEquivPic`: canonical isomorphism `Ȟ¹(X, 𝒪_X^×) ≃+ Additive (LineBundleClass X)`.
- `AlgebraicGeometry.exists_nontrivial_openCover_unitOneCocycle_witnesses`, `AlgebraicGeometry.nontrivial_cechCohomologyOne_units_projectiveLine_rat`, `AlgebraicGeometry.notMem_range_coverUnitCechH1ToPic_top_projectiveLine_rat`: non-vacuity and sharpness witnesses on `ℙ¹_ℚ`.

**Literature-linked results**

- *theorem, exact match* — Injectivity and cover-trivialized image of coverUnitCechH1ToPic, refinement compatibility, u-smallness of LineBundleClass X, global isomorphism Ȟ^1(X, O_X^×) ≅ Pic(X), and P^1_Q witnesses. (13 declarations; Hartshorne 1977; Mumford 1966)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Mumford 1966](https://doi.org/10.1515/9781400882069), *Lectures on Curves on an Algebraic Surface*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*


### Multiplicative Čech `1`-Cocycles and Glued Invertible Sheaves

`PaperLib.AlgebraicGeometry.Picard.Cocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Picard/Cocycle.lean) · 50 public theorems · 27 definitions · 1,009 lines

For an arbitrary scheme `X` and an indexed family `U : ι → X.Opens` of open subsets of `X`, this module develops multiplicative Čech `1`-cocycles and coboundaries of the unit sheaf `𝒪_X^×`, constructs invertible `𝒪_X`-modules by gluing along `1`-cocycles on an open cover, and proves the canonical triviality, tensor-product multiplicativity, refinement compatibility, and cohomologous classification of glued invertible sheaves.

**Main declarations**

- `AlgebraicGeometry.Scheme.resUnits`: unit restriction homomorphism `Γ(X, V)ˣ →* Γ(X, U)ˣ` along `U ≤ V`.
- `AlgebraicGeometry.unitOneCocycleSubgroup`, `AlgebraicGeometry.UnitOneCocycle`, `AlgebraicGeometry.UnitOneCocycle.pullbackHom`: commutative group of multiplicative Čech `1`-cocycles of `𝒪_X^×` on `U : ι → X.Opens` and contravariant pullback along refinements.
- `AlgebraicGeometry.unitCoboundaryHom`, `AlgebraicGeometry.IsUnitCohomologous`, `AlgebraicGeometry.CoverUnitCechH1`, `AlgebraicGeometry.CoverUnitCechH1.mk_eq_mk_iff`, `AlgebraicGeometry.CoverUnitCechH1.pullbackHom`: coboundary homomorphism, cohomology equivalence relation, cover-level first Čech cohomology group `Ȟ¹_mult(U, 𝒪_X^×)`, and its refinement map.
- `AlgebraicGeometry.gluedModuleOfCocycle`, `AlgebraicGeometry.gluedOverTrivialization`, `AlgebraicGeometry.isInvertible_gluedModuleOfCocycle`, `AlgebraicGeometry.gluedInvertibleSheaf`: gluing an invertible `𝒪_X`-module `𝓛_g` from a multiplicative `1`-cocycle `g` on an open cover `U`.
- `AlgebraicGeometry.gluedInvertibleSheafOneIso`, `AlgebraicGeometry.gluedInvertibleSheafTensorIso`, `AlgebraicGeometry.nonempty_iso_gluedInvertibleSheaf_iff`, `AlgebraicGeometry.gluedInvertibleSheafPullbackIso`: triviality for `1`, multiplicativity under tensor product, classification of isomorphisms `𝓛_g ≅ 𝓛_h` by cohomologous cocycles, and compatibility with cover refinement.
- `AlgebraicGeometry.subsingleton_coverUnitCechH1_top`, `AlgebraicGeometry.one_mem_unitOneCocycleSubgroup_specInt`, `AlgebraicGeometry.neg_one_notMem_unitOneCocycleSubgroup_specInt`, `AlgebraicGeometry.unitCoboundaryHom_ne_one_and_isUnitCohomologous_specInt`, `AlgebraicGeometry.isCocycleSectionTuple_one_const_one_specInt`, `AlgebraicGeometry.not_isCocycleSectionTuple_one_indicator_specInt`: single-member cover vanishing and concrete positive/negative witnesses on `Spec (.of ℤ)`.

**Literature-linked results**

- *theorem, exact match* — Cocycle symmetry and refinement functoriality, invertibility of gluedModuleOfCocycle, multiplicativity under tensor product, and equivalence of glued sheaf isomorphism with cohomologous cocycles. (50 declarations; Hartshorne 1977; Mumford 1966)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Mumford 1966](https://doi.org/10.1515/9781400882069), *Lectures on Curves on an Algebraic Surface*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*


### Integer-Indexed Degree Subfunctors, Base-Point Twists, and Genus Zero

`PaperLib.AlgebraicGeometry.Picard.DegreeCoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Picard/DegreeCoset.lean) · 50 public theorems · 12 definitions · 1,090 lines

For a morphism of schemes `f : X ⟶ S` and `n : ℤ`, this module constructs the degree-`n` relative Picard subfunctor `Pic^n_{X/S}` (`PaperLib.AlgebraicGeometry.relativePicardDegreeSubfunctor`) of `TauCeti.AlgebraicGeometry.relativePicardPresheaf f`, consisting of classes whose fiber degree `TauCeti.AlgebraicGeometry.relativePicardFiberDegree f ξ c` equals `n` at every geometric point `ξ : Spec Ω ⟶ T` with `Ω` algebraically closed. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicGeometry.relativePicardFiberDegreeAddHom`: bundled fiber-degree group homomorphism `Additive ((relativePicardPresheaf f).obj T) →+ ℤ`.
- `PaperLib.AlgebraicGeometry.relativePicardDegreeSubfunctor`: the degree-`n` relative Picard subfunctor `Pic^n_{X/S}`.
- `PaperLib.AlgebraicGeometry.relativePicardDegreeSubfunctorBaseChangeIso`: base-change natural isomorphism `Pic^n_{X'/S'} ≅ (Over.map g).op ⋙ Pic^n_{X/S}`.
- `PaperLib.AlgebraicGeometry.abelMapOfDegree`: unnormalized degree-`d` Abel map `Div^d_{X/S} ⟶ Pic^d_{X/S}` requiring no section of `f`.
- `PaperLib.AlgebraicGeometry.basePointPicardClass` and `PaperLib.AlgebraicGeometry.picZeroTwistDegreeIso`: base-point class `β_{x₀, T}` and twisting natural isomorphism `Pic⁰_{X/S} ≅ Pic^n_{X/S}`.
- `PaperLib.AlgebraicGeometry.projectiveLine.twistingRelativePicardClass`, `PaperLib.AlgebraicGeometry.projectiveLine.twistingRelativePicardSpecClass`, `PaperLib.AlgebraicGeometry.projectiveLine.uniqueRelativePicardDegreeSubfunctorObj`, and `PaperLib.AlgebraicGeometry.projectiveLine.relativePicardSpecAddEquiv`: twisting-sheaf classes, degree-`n` singleton classification over field extensions, and `Pic_{ℙ¹_K/K}(Spec K) ≃+ ℤ`.

**Main results**

- `PaperLib.AlgebraicGeometry.relativePicardDegreeSubfunctor_zero`, `PaperLib.AlgebraicGeometry.relativePicardDegreeSubfunctor_obj_eq_univ_of_isEmpty`, and `PaperLib.AlgebraicGeometry.disjoint_relativePicardDegreeSubfunctor_obj`: identification with `Pic⁰_{X/S}` at `n = 0`, empty-base behavior, and disjointness of distinct degree cosets over nonempty test schemes.
- `PaperLib.AlgebraicGeometry.mul_mem_relativePicardDegreeSubfunctor_obj`, `PaperLib.AlgebraicGeometry.inv_mem_relativePicardDegreeSubfunctor_obj`, `PaperLib.AlgebraicGeometry.div_mem_relativePicardDegreeSubfunctor_obj`, `PaperLib.AlgebraicGeometry.pow_mem_relativePicardDegreeSubfunctor_obj`, `PaperLib.AlgebraicGeometry.zpow_mem_relativePicardDegreeSubfunctor_obj`, and `PaperLib.AlgebraicGeometry.abelMapOfDegree_app_mul_val`: coset group laws and multiplicativity of `abelMapOfDegree`.
- `PaperLib.AlgebraicGeometry.picZeroTwistDegreeIso_zero`, `PaperLib.AlgebraicGeometry.picZeroTwistDegreeIso_hom_app_mul`, and `PaperLib.AlgebraicGeometry.abelJacobiMapOfDegreeToPicZero_comp_picZeroTwistDegreeIso_hom`: normalization, multiplicativity, and intertwining of `abelJacobiMapOfDegreeToPicZero` with `abelMapOfDegree`.
- `PaperLib.AlgebraicGeometry.subsingleton_relativePicardDegreeZeroFunctor_obj_of_genus_eq_zero` and `PaperLib.AlgebraicGeometry.abelJacobiMap_app_eq_one_of_genus_eq_zero`: collapse of `Pic⁰_{X/K}(Spec L)` and the Abel–Jacobi map in genus zero.
- `PaperLib.AlgebraicGeometry.projectiveLine.instGeometricallyConnected` and `PaperLib.AlgebraicGeometry.projectiveLine.mem_relativePicardDegreeSubfunctor_obj_iff_eq_twisting` (geometric connectedness of `ℙ¹_R` and characterization of `Pic^n_{ℙ¹_K/K}(Spec L)` by `[𝒪(n)]`).

**Sources**: [Görtz & Wedhorn 2023](https://doi.org/10.1007/978-3-658-43031-3), *Algebraic geometry II: cohomology of schemes*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Equivariant Picard Dolgachev Obstructions and Čech Data of Serre Twisting Sheaves

`PaperLib.AlgebraicGeometry.Picard.DolgachevTwistingInterop.EquivariantPicardBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Picard/DolgachevTwistingInterop/EquivariantPicardBridge.lean) · 32 public theorems · 12 definitions · 1,349 lines

This module bridges the global-units / Dolgachev obstruction machinery of `PaperLib.AlgebraicGeometry.LineBundle.DolgachevPicard`, the Čech Picard theory of `PaperLib.AlgebraicGeometry.Picard.Cech`, and the homogeneous chart cocycles of `TwistingChartBridge`:

1. **Global units, diagonal actions, and $H^2$ pullback functoriality**: `globalUnitsPullbackHom_id`, `globalUnitsPullbackHom_comp`, `globalUnitsPullback_aut_inv_eq_smul`, `globalUnitsPullback_diagonalAction_inv`, `globalUnitsH2Pullback_functorial`, and pullback composition laws with `diagonalAction` and `dolgachevObstruction`.
2. **Serre twisting sheaves `𝒪(n)` as glued Čech invertible sheaves**: `twistingChartCocycle`, `twistingChartCocycleHom`, `twistingSheafIsoGlued`, `twistingSheaf_invertibleCechData`, and `twistingSheaf_eq_gluedInvertibleSheaf_twistingChartCocycle`.
3. **Equivariant Čech pullbacks, linearization criteria, and twisting invariance**: `unitOneCocycle_pullback_eq_of_equivariant`, `linearization_iff_obstructionCocycle_eq_one`, `mem_range_forgetToFixedHom_of_cechCocycle_invariant`, `dolgachevObstruction_gluedInvertibleSheaf_pullback`, `dolgachevObstruction_twistingSheaf_invariant`, and the tensor-power scaling law `dolgachevObstruction_twistingSheaf_zpow`.
4. **Non-vacuity and sharpness witnesses** over `projectiveLine ℚ`, `MvPolynomial (Fin 2) ℚ`, and `Spec (.of ℚ)`.

**Public declarations** (extracted from source; the module docstring lists none)

`globalUnitsPullbackHom_id`, `globalUnitsPullbackHom_comp`, `globalUnitsPullback_aut_inv_eq_smul`, `globalUnitsPullback_aut_hom_eq_inv_smul`, `globalUnitsPullback_diagonalAction_inv`, `globalUnitsPullback_diagonalAction_fst_inv`, `globalUnitsPullback_diagonalAction_snd_inv`, `globalUnitsPullback_overDiagonalAction_inv`, `globalUnitsH2PullbackHom_id`, `globalUnitsH2Pullback_functorial`, `globalUnitsH2Pullback_diagonalAction_fst_comp`, `globalUnitsH2Pullback_diagonalAction_snd_comp`, `dolgachevObstruction_pullback_comp`, `twistingChartCocycle`, `twistingChartCocycle_apply`, `twistingChartCocycle_zero`, `twistingChartCocycle_add`, `twistingChartCocycle_neg`, `twistingChartCocycleHom`, `twistingChartCocycleHom_apply`, `twistingChartCocycle_one_zpow`, `isInvertible_twistingSheaf_of_isOpenCover`, `twistingSheafIsoGlued`, `twistingSheafIsoGlued_app_chartGenerator`, `twistingSheaf_eq_gluedInvertibleSheaf_twistingChartCocycle`, `twistingSheaf_invertibleCechData`, `unitOneCocycle_pullback_eq_of_equivariant`, `linearization_iff_obstructionCocycle_eq_one`, `mem_range_forgetToFixedHom_of_cechCocycle_invariant`, `dolgachevObstruction_gluedInvertibleSheaf_pullback`, `dolgachevObstruction_twistingSheaf_invariant`, `dolgachevObstruction_twistingSheaf_zpow`, `exists_twistingChartCocycle_ne_one_projectiveLine_rat`, `exists_nontrivial_diagonalAction_mulH2_witness`, `exists_twistingSheaf_zmodTwo_invariant_witness`

**Literature-linked results**

- *theorem, close match* — Functoriality of global-unit H^2 pullbacks and Dolgachev obstructions, identification of O(n) with gluedInvertibleSheaf, vanishing-obstruction linearization criterion, and zpow scaling. (32 declarations; Dolgachev 2003; Hartshorne 1977)

**Sources**: [Dolgachev 2003](https://doi.org/10.1017/cbo9780511615436), *Lectures on Invariant Theory*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Zariski, Étale, and Fppf Comparison of Relative Picard Sheaves

`PaperLib.AlgebraicGeometry.Picard.EtaleComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Picard/EtaleComparison.lean) · 50 public theorems · 17 definitions · 935 lines

For a morphism of schemes `f : X ⟶ S`, the additive relative Picard presheaf `TauCeti.AlgebraicGeometry.relativePicardAddPresheaf f` on `Over S` can be sheafified with respect to the Zariski, étale, and fppf topologies. Along the site inclusions `Zariski ≤ étale ≤ fppf` on `Over S`, the universal property of sheafification produces canonical comparison transformations `relativePicardZariskiSheaf f ⟶ relativePicardEtaleSheaf f ⟶ relativePicardFppfSheaf f`, together with their degree-zero counterparts and étale Abel–Jacobi maps for smooth proper geometrically connected curves. Pre-sheafification Zariski separatedness of `relativePicardPresheaf f` via Čech `1`-cocycle descent is proved in `PaperLib.AlgebraicGeometry.Picard.ZariskiSeparated`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicGeometry.relativePicardZariskiSheaf`, `PaperLib.AlgebraicGeometry.relativePicardToZariskiSheaf`, `PaperLib.AlgebraicGeometry.relativePicardZariskiSheafHomEquiv`: the Zariski relative Picard sheaf on `Over S`, its sheafification unit, and its universal adjunction equivalence.
- `PaperLib.AlgebraicGeometry.relativePicardEtaleSheaf`, `PaperLib.AlgebraicGeometry.relativePicardToEtaleSheaf`, `PaperLib.AlgebraicGeometry.relativePicardEtaleSheafHomEquiv`: the étale relative Picard sheaf on `Over S`, its sheafification unit, and its universal adjunction equivalence.
- `PaperLib.AlgebraicGeometry.relativePicardZariskiToEtale`, `PaperLib.AlgebraicGeometry.relativePicardEtaleToFppf`, `PaperLib.AlgebraicGeometry.relativePicardZariskiToFppf`: canonical site comparison morphisms between Zariski, étale, and fppf relative Picard sheaves.
- `PaperLib.AlgebraicGeometry.relativePicardDegreeZeroEtaleSheaf`, `PaperLib.AlgebraicGeometry.relativePicardDegreeZeroToEtaleSheaf`, `PaperLib.AlgebraicGeometry.relativePicardDegreeZeroToEtaleSheafOfMul`, `PaperLib.AlgebraicGeometry.relativePicardDegreeZeroEtaleSheafHomEquiv`, `PaperLib.AlgebraicGeometry.relativePicardDegreeZeroEtaleSheafι`, `PaperLib.AlgebraicGeometry.relativePicardDegreeZeroEtaleToFppf`: the degree-zero étale relative Picard sheaf of a smooth proper geometrically connected curve, its monomorphic inclusion into `relativePicardEtaleSheaf`, and its comparison to `relativePicardDegreeZeroFppfSheaf`.
- `PaperLib.AlgebraicGeometry.abelJacobiMapOfDegreeToPicZeroEtale`, `PaperLib.AlgebraicGeometry.abelJacobiMapToPicZeroEtale`: normalized degree-`d` and pointed étale Abel–Jacobi maps into `relativePicardDegreeZeroEtaleSheaf`.

**Main results**

- `PaperLib.AlgebraicGeometry.zariskiTopology_over_le_etaleTopology_over`, `PaperLib.AlgebraicGeometry.etaleTopology_over_le_fppfTopology_over`, `PaperLib.AlgebraicGeometry.zariskiTopology_over_le_fppfTopology_over`: Grothendieck topology inequalities comparing the Zariski, étale, and fppf sites on `Over S`.
- `PaperLib.AlgebraicGeometry.relativePicardToZariskiSheaf_comp_homEquiv_symm`, `PaperLib.AlgebraicGeometry.relativePicardToEtaleSheaf_comp_homEquiv_symm`, `PaperLib.AlgebraicGeometry.relativePicardDegreeZeroToEtaleSheaf_comp_homEquiv_symm`: unit-cancellation laws for the universal sheafification equivalences.
- `PaperLib.AlgebraicGeometry.relativePicardZariskiToEtale_unique`, `PaperLib.AlgebraicGeometry.relativePicardEtaleToFppf_unique`, `PaperLib.AlgebraicGeometry.relativePicardZariskiToFppf_unique`, `PaperLib.AlgebraicGeometry.relativePicardZariskiToEtale_comp_relativePicardEtaleToFppf`: uniqueness and transitivity coherence of the Zariski–étale–fppf comparison triangle.
- `PaperLib.AlgebraicGeometry.instMonoRelativePicardDegreeZeroEtaleSheafι`, `PaperLib.AlgebraicGeometry.relativePicardDegreeZeroToEtale_comp_iota_hom`, `PaperLib.AlgebraicGeometry.relativePicardDegreeZeroToEtale_comp_etaleToFppf`, `PaperLib.AlgebraicGeometry.relativePicardDegreeZeroEtaleToFppf_unique`, `PaperLib.AlgebraicGeometry.relativePicardDegreeZeroToEtaleOfMul_comp_whiskerRight`, `PaperLib.AlgebraicGeometry.relativePicardDegreeZeroEtaleSheafι_hom_comp_relativePicardEtaleToFppf`: left-exact monomorphism of the degree-zero étale subsheaf and its compatibility square with fppf.
- `PaperLib.AlgebraicGeometry.abelJacobiMapOfDegreeToPicZeroEtale_comp_whiskerRight`, `PaperLib.AlgebraicGeometry.abelJacobiMapToPicZeroEtale_app_basePoint`, `PaperLib.AlgebraicGeometry.abelJacobiMapToPicZeroEtale_comp_whiskerRight`: factorization of the fppf Abel–Jacobi maps through the étale Abel–Jacobi maps and base-point vanishing.
- `PaperLib.AlgebraicGeometry.exists_nontrivial_relativePicard_etale_comparison`, `PaperLib.AlgebraicGeometry.exists_nontrivial_relativePicard_etale_comparison_rat`: concrete non-vacuity witnesses built on `ℙ¹_K → Spec K` and `ℙ¹_ℚ → Spec ℚ`.

**Literature-linked results**

- *theorem, exact match* — Grothendieck site inclusions Zariski &lt;= étale &lt;= fppf on Over S, universal properties and transitivity of relative Picard comparison transformations, and degree-zero curve specializations. (51 declarations; Bosch, Lütkebohmert & Raynaud 1990; Fantechi, Göttsche, Illusie et al. 2006; Artin, Grothendieck & Verdier 1972)

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Fantechi, Göttsche, Illusie et al. 2006](https://doi.org/10.1090/surv/123), *Fundamental Algebraic Geometry*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*


### Zariski Separatedness of the Relative Picard Presheaf

`PaperLib.AlgebraicGeometry.Picard.ZariskiSeparated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Picard/ZariskiSeparated.lean) · 3 public theorems · 1 definitions · 315 lines

When a morphism of schemes `f : X ⟶ S` admits a section `x₀ : S ⟶ X` (`x₀ ≫ f = 𝟙 S`), the relative Picard presheaf `TauCeti.AlgebraicGeometry.relativePicardPresheaf f` identifies naturally with the rigidified Picard functor along `x₀`. If an `S`-scheme `T` satisfies `(pullback.fst T.hom f).app V` being an isomorphism on regular functions for every open subset `V ⊆ T` (that is, `p_{T,*} 𝒪_{X_T} = 𝒪_T`), cover-level Čech `1`-cocycle classification and descent of unit `1`-cocycles along `p_T : X_T ⟶ T` force `relativePicardPresheaf f` to be separated on arbitrary Zariski open covers of `T`: any relative Picard class on `T` restricting trivially to every member of an open cover of `T` is trivial.

**Main results**

- All public declarations live in `namespace PaperLib.AlgebraicGeometry`:
- `relativePicardPresheaf_zariski_restriction_injective`: injectivity of joint restriction of `relativePicardPresheaf f` along any Zariski open cover of `T` when `f` has a section and `(pullback.fst T.hom f).app V` is an isomorphism for every open `V ⊆ T`.
- `relativePicardPresheaf_zariski_restriction_injective_of_flat`: specialization to flat `S`-schemes `T` when `f` is quasi-compact and quasi-separated with `f_* 𝒪_X = 𝒪_S` on affine opens of `S`.
- `relativePicardPresheaf_zariski_restriction_injective_of_universallyClosed`: specialization to arbitrary `K`-schemes `T` when `X` is integral, universally closed, and quasi-separated over `Spec K` with a `K`-rational point.

**Sources**: [Görtz & Wedhorn 2023](https://doi.org/10.1007/978-3-658-43031-3), *Algebraic geometry II: cohomology of schemes*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


