# Rigid

Area `PaperLib.AlgebraicGeometry.Rigid` of DeepMind's PaperLib: 20 modules, 1,147 public theorems, 276 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdicTateInterop/AffinoidValuationBridge` | 67 | Affinoid Valuation Spectra, Continuous Rational Subsets, and Spectral Functoriality |
| `AdicTateInterop/RationalGluingBridge` | 28 | Rational Cover Refinement, Laurent Tate Acyclicity, and G-Ringed Space Module Gluing |
| `AffinoidLaurentDescent` | 48 | Classical Laurent Subdomains and Sheaf Gluing on the Weak Affinoid Site |
| `AffinoidRigidDagger` | 38 | Tate Acyclicity, Rigid-Analytic Varieties, and Grosse–Klönne Overconvergent Dagger Spaces |
| `CanonicalTopology` | 64 | Canonical Topologies, Clopen Subdomains, and Non-Affinoidness of the Open Unit Disc |
| `GRingedSpace` | 61 | G-Ringed Spaces, Slightly Finer Stalks, and Admissible Open Subspaces |
| `HuberAdicPerfectoid` | 20 | Huber Pairs, Adic Tilting Maps, Classical-Adic Comparison, and Fargues–Fontaine Quotients |
| `KummerCover` | 58 | Kummer Covering Algebras, Lagrange Idempotents, and Nonarchimedean Principal Units |
| `LaurentIntersection` | 35 | Restricted Power Series and Bilateral Restricted Laurent Intersection |
| `LocallyAnalyticHomogeneous` | 55 | Real Valuation on $\mathbb{C}_p$, Disjoint Ball Covers, and Pilloni's Rigidity Lemma |
| `LocallyRinged` | 26 | Locally G-Ringed Spaces, Open Subspaces, and One-Point Spaces |
| `ModuleGluing` | 55 | Associated Algebraic Module Presheaves and Laurent Module Gluing |
| `OverconvergentLaurent` | 131 | Overconvergent Bilateral Laurent Series Algebras and Unit-Circle Gauss Norm |
| `ProfiniteRigidityLattices/DihedralRigidity` | 42 | Semidirect Structure, Crystallographic Action, and Absolute Profinite Rigidity of $D_\infty$ |
| `RationalSite` | 106 | Multi-Generator Laurent Covers, Huber–BGR Refinements, and Tate's Sheaf Theorem |
| `SpaPreAdicInterop/AnalyticSeparationBridge` | 93 | Analytic Locus, Separation-Quotient, and Pre-Adic Space Bridge |
| `Space` | 47 | Affinoid Spaces, Classical Rigid Analytic Spaces, and the Strict Space Hierarchy |
| `Stalk` | 74 | Functorial Coordinate Presheaves, Local Stalks, Infinitesimal Jets, and Adic Completions |
| `StrongAffinoid` | 24 | Strong Affinoid Functoriality, Rational Open Subspaces, Open Unit Disc, and Non-Affinoidness |
| `StrongSite` | 75 | Strong Affinoid G-Topologies, Strong Structure and Module Sheaves, and Rational Stalks |

### Affinoid Valuation Spectra, Continuous Rational Subsets, and Spectral Functoriality

`PaperLib.AlgebraicGeometry.Rigid.AdicTateInterop.AffinoidValuationBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Rigid/AdicTateInterop/AffinoidValuationBridge.lean) · 67 public theorems · 8 definitions · 1,068 lines

This module establishes the interoperability bridge between Huber's theory of continuous valuation spectra (`Cont(A)`, `Spa(A, A⁺)`, and affinoid adic spaces) and Tate's rigid-analytic theory of classical maximal spectra (`MaximalSpectrum A`, `pointNorm`, and the canonical topology).

**Main declarations**

- **Rational subsets in `Cont(A)` and `Spa(A, A⁺)`**:
- `RigidGeometry.AdicTateInterop.contRationalFamily`, `RigidGeometry.AdicTateInterop.rationalSubset_isQuasiCompactOpen_in_cont`, `RigidGeometry.AdicTateInterop.inter_mem_contRationalFamily`, `RigidGeometry.AdicTateInterop.isTopologicalBasis_contRationalFamily`, `RigidGeometry.AdicTateInterop.spaToCont`, `RigidGeometry.AdicTateInterop.isProConstructible_range_spaToCont`, `RigidGeometry.AdicTateInterop.isSpectralMap_spaToCont`.
- **Power-bounded elements `A°` and rings of integral elements `A⁺`**:
- `RigidGeometry.AdicTateInterop.powerBounded_ringOfIntegralElements_subset`, `RigidGeometry.AdicTateInterop.pairOfDefinition_le_ringOfIntegralElements_le_powerBounded`, `RigidGeometry.AdicTateInterop.pairHomToPowerBounded`, `RigidGeometry.AdicTateInterop.affinoid_ringOfIntegralElements_supSeminorm_le_one`.
- **Spectral and constructible functoriality under adic Huber homomorphisms**:
- `RigidGeometry.AdicTateInterop.contComap`, `RigidGeometry.AdicTateInterop.isSpectralMap_contComap_of_isAdicHom`, `RigidGeometry.AdicTateInterop.isSpectralMap_spaComap_of_isAdicHom`, `RigidGeometry.AdicTateInterop.spectralSpace_constructible_closure_bridge`, `RigidGeometry.AdicTateInterop.isSpectralMap_ofPair_comapOfPair`.
- **Classical affinoid maximal spectrum to `Spa(A, A°)`**:
- `RigidGeometry.AdicTateInterop.pointValuation`, `RigidGeometry.AdicTateInterop.classicalMaxSpecToSpa`, `RigidGeometry.AdicTateInterop.classicalMaxSpec_to_spa_continuousVal`, `RigidGeometry.AdicTateInterop.classicalMaxSpecToSpa_injective`, `RigidGeometry.AdicTateInterop.classicalMaxSpecToSpa_preimage_rationalSubset`, `RigidGeometry.AdicTateInterop.continuous_classicalMaxSpecToSpa_rationalCanonicalTopology`, `RigidGeometry.AdicTateInterop.continuous_classicalMaxSpecToSpa_canonicalTopology`, `RigidGeometry.AdicTateInterop.classicalMaxSpecToSpa_natural`.
- **Non-vacuity witnesses**:
- `RigidGeometry.AdicTateInterop.nonempty_contRationalFamily_nontriviallyNormedField`, `RigidGeometry.AdicTateInterop.exists_distinct_classicalMaxSpecToSpa_tateOne`.

**Sources**: [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Wedhorn 2019](https://leanprover-community.github.io/mathlib4_docs/references.html#wedhorn_adic), *Adic Spaces*; [Huber 1993](https://doi.org/10.1007/bf02571668), *Continuous valuations*; [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*; [Tate 1971](https://doi.org/10.1007/bf01403307), *Rigid analytic spaces*


### Rational Cover Refinement, Laurent Tate Acyclicity, and G-Ringed Space Module Gluing

`PaperLib.AlgebraicGeometry.Rigid.AdicTateInterop.RationalGluingBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Rigid/AdicTateInterop/RationalGluingBridge.lean) · 28 public theorems · 7 definitions · 830 lines

This module completes the rigid-adic interoperability layer by bridging:

1. **Canonical-topology presheaf restrictions**: the `AffinoidSubdomain.presheaf` restriction homomorphism `canonicalPresheafRestrictHom` along any subdomain inclusion `U ≤ V` is compatible with the canonical-topology open embedding `Max(O_A(U)) ↪ Max(O_A(V))` and, on rational subdomains, with the `affinoidGRingedSpace` structure sheaf restriction (`canonicalTopology_presheaf_restriction_hom`).
2. **Admissible cover refinement**: every open cover of a rational subset in `Spa(A, A^+)` or `Cont(A)` refines to a finite cover by quasi-compact open rational subsets (`admissibleCover_refines_finiteRationalCover`, `exists_finite_contRationalFamily_refinement`), pulling back along `classicalMaxSpecToSpa` to a finite cover by classical rational domains (`admissibleCover_classicalMaxSpec_refines_finiteRationalDomain`) alongside finite subcovers for rigid weak and rational G-topologies (`weakGTopology_rationalCover_refines_finite`).
3. **Two-set Laurent cover Tate acyclicity bridge**: the adic two-set Laurent cover `{Spa(A, A°) ∩ {|f| ≤ 1}, Spa(A, A°) ∩ {|f| ≥ 1}}` pulls back along `classicalMaxSpecToSpa` to `{laurentLe f, laurentGe f}` and yields exact two-set Čech acyclicity and sheaf gluing for every `A`-module `M` (`laurentCover_twoSet_tateAcyclicity_bridge`), together with relative and structure-sheaf specializations.
4. **G-ringed space and module gluing cocycle equivalence**: for any `GRingedSpace` sheaf and specifically for `RationalSubdomain.strongModuleSheaf M` on `affinoidGRingedSpace K A`, sections over an admissible open `V` are in canonical bijection (and `K`-linear equivalence) with compatible pairwise-intersection cocycle data on any admissible cover `S` (`gRingedSpaceSheafCocycleEquiv`, `gRingedSpaceModuleGluingCocycleEquiv`, `gRingedSpace_moduleGluing_cocycle_equiv`), specialized to global sections `M` and the two-set Laurent cover.
5. **Non-degenerate witnesses**: verified on the 1-variable Tate algebra `T₁ = K⟨X₀⟩`.

**Public declarations** (extracted from source; the module docstring lists none)

`GRingedSpaceSheafCocycle`, `ModuleGluingCocycle`, `canonicalPresheafRestrictHom`, `canonicalPresheafRestrictHom_def`, `canonicalPresheafRestrictHom_apply`, `canonicalPresheafRestrictHom_refl`, `canonicalPresheafRestrictHom_comp`, `canonicalPresheafRestrictHom_toSections`, `isOpenEmbedding_maximalSpectrumComap_canonicalPresheafRestrictHom`, `canonicalTopology_presheaf_restriction_hom`, `affinoidGRingedSpace_sheaf_map_eq_canonicalPresheafRestrictHom`, `isClopen_canonicalTopology_rationalSubdomain`, `admissibleCover_refines_finiteRationalCover`, `exists_finite_contRationalFamily_refinement`, `admissibleCover_classicalMaxSpec_refines_finiteRationalDomain`, `weakGTopology_rationalCover_refines_finite`, `laurentCover_adic_classical_preimage_bridge`, `laurentCover_twoSet_tateAcyclicity_bridge`, `laurentCover_twoSet_structureSheaf_tateAcyclicity`, `laurentCover_twoSet_rel_tateAcyclicity`, `gRingedSpaceSheafCocycleEquiv`, `gRingedSpaceSheafCocycleEquiv_sec`, `gRingedSpaceSheafCocycleEquiv_symm_restrict`, `moduleGluingCocycle_zero_sec`, `moduleGluingCocycle_add_sec`, `moduleGluingCocycle_smul_sec`, `gRingedSpaceModuleGluingCocycleEquiv`, `gRingedSpaceModuleGluingCocycleEquiv_sec`, `gRingedSpaceModuleGluingCocycleEquiv_symm_restrict`, `gRingedSpace_moduleGluing_cocycle_equiv`, `moduleEquivModuleGluingCocycleTop`, `strongGTopology_covers_laurentPair`, `gRingedSpaceModuleGluingLaurentPairEquiv`, `exists_nontrivial_laurentPair_gluing_witness_tateOne`, `exists_nontrivial_canonicalPresheafRestrictHom_witness_tateOne`

**Sources**: [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Wedhorn 2019](https://leanprover-community.github.io/mathlib4_docs/references.html#wedhorn_adic), *Adic Spaces*; [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*; [Kiehl 1967](https://doi.org/10.1007/bf01425404), *Theorem A und Theorem B in der nichtarchimedischen Funktionentheorie*; [Tate 1971](https://doi.org/10.1007/bf01403307), *Rigid analytic spaces*


### Classical Laurent Subdomains and Sheaf Gluing on the Weak Affinoid Site

`PaperLib.AlgebraicGeometry.Rigid.AffinoidLaurentDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Rigid/AffinoidLaurentDescent.lean) · 48 public theorems · 9 definitions · 779 lines

Let $K$ be a complete nontrivially normed ultrametric field and $A$ a commutative $K$-algebra satisfying `Fact (IsAffinoidAlgebra K A)` without any chosen norm or reducedness assumption. This module bridges the native Laurent and rational fraction algebras of `TauCeti` with the bundled poset `TauCeti.AffinoidSubdomain K A`, its contravariant pullback maps, its weak $G$-topology `TauCeti.AffinoidSubdomain.weakGTopology`, and its coordinate-algebra presheaf `TauCeti.AffinoidSubdomain.presheaf`:

- **Classical Laurent and rational subdomains**: lower (`laurentLe f`), upper (`laurentGe f`), and overlap (`laurentEq f`) Laurent subdomains of $\mathrm{Sp}(A)$ represented via `TauCeti.LaurentFraction`, relative Laurent subdomains (`relLaurentLe`, `relLaurentGe`, `relLaurentEq`) on $V \subseteq \mathrm{Sp}(A)$ for $f \in \mathcal{O}(V)$, and rational subdomains (`rational g f h`) for unit-ideal generators.
- **Lattice identities, pullback functoriality, and admissible covers**: binary meet and union identities, specializations at `⊤`, contravariant pullback under `comap φ`, and weak-$G$-site admissibility of two-piece Laurent covers and standard rational covers.
- **Full sheaf gluing and Tate-algebra non-degeneracy**: unique algebraic and categorical sheaf gluing (`CategoryTheory.Presieve.IsSheafFor`) on global and relative two-piece Laurent covers (retaining all nilpotents), together with strict properness and overlap non-emptiness witnesses on $K\langle X_0 \rangle$.

**Main declarations**

- `PaperLib.AffinoidSubdomain.laurentLe`, `PaperLib.AffinoidSubdomain.laurentGe`, `PaperLib.AffinoidSubdomain.laurentEq`: classical lower, upper, and overlap Laurent subdomains of $\mathrm{Sp}(A)$.
- `PaperLib.AffinoidSubdomain.relLaurentLe`, `PaperLib.AffinoidSubdomain.relLaurentGe`, `PaperLib.AffinoidSubdomain.relLaurentEq`: relative Laurent subdomains of an arbitrary affinoid subdomain $V \subseteq \mathrm{Sp}(A)$ cut out by $f \in \mathcal{O}(V)$.
- `PaperLib.AffinoidSubdomain.rational`: rational subdomain $R(f/g) \subseteq \mathrm{Sp}(A)$ for unit-ideal generators.
- `PaperLib.AffinoidSubdomain.laurentLe_inf_laurentGe`, `PaperLib.AffinoidSubdomain.relLaurentLe_inf_relLaurentGe`, `PaperLib.AffinoidSubdomain.comap_laurentLe`, `PaperLib.AffinoidSubdomain.comap_laurentGe`, `PaperLib.AffinoidSubdomain.comap_laurentEq`, `PaperLib.AffinoidSubdomain.comap_rational`: semilattice meet and contravariant pullback identities.
- `PaperLib.AffinoidSubdomain.weakGTopology_covers_laurentPair`, `PaperLib.AffinoidSubdomain.weakGTopology_covers_relLaurentPair`, `PaperLib.AffinoidSubdomain.weakGTopology_covers_rationalSelf`: weak $G$-topology admissible cover theorems.
- `PaperLib.AffinoidSubdomain.existsUnique_toSections_laurentPair`, `PaperLib.AffinoidSubdomain.existsUnique_restrict_relLaurentPair`, `PaperLib.AffinoidSubdomain.isSheafFor_relLaurentPair`, `PaperLib.AffinoidSubdomain.isSheafFor_laurentPair`: unique algebraic and categorical sheaf gluing on two-piece Laurent covers.
- `PaperLib.AffinoidSubdomain.instFactIsAffinoidAlgebraTate`: canonical `Fact (IsAffinoidAlgebra K _)` witness for finite-variable Tate algebras.
- `PaperLib.AffinoidSubdomain.bot_lt_laurentLe_tate_scaledX`, `PaperLib.AffinoidSubdomain.laurentLe_tate_scaledX_lt_top`, `PaperLib.AffinoidSubdomain.bot_lt_laurentGe_tate_scaledX`, `PaperLib.AffinoidSubdomain.laurentGe_tate_scaledX_lt_top`, `PaperLib.AffinoidSubdomain.laurentEq_tate_scaledX_ne_bot`: strict properness and overlap non-emptiness witnesses on $K\langle X_0 \rangle$.

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Fresnel & van der Put 2004](https://doi.org/10.1007/978-1-4612-0041-3), *Rigid Analytic Geometry and Its Applications*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Tate 1971](https://doi.org/10.1007/bf01403307), *Rigid analytic spaces*


### Tate Acyclicity, Rigid-Analytic Varieties, and Grosse–Klönne Overconvergent Dagger Spaces

`PaperLib.AlgebraicGeometry.Rigid.AffinoidRigidDagger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Rigid/AffinoidRigidDagger.lean) · 38 public theorems · 11 definitions · 607 lines

Develops the geometric interface over a complete nontrivially normed ultrametric field `K` connecting Tate's sheaf acyclicity on strong affinoid Grothendieck `G`-topologies, quasi-compact and reduced rigid-analytic varieties, and Grosse–Klönne overconvergent affinoid dagger spaces and their rigidification functor into `TauCeti.LocallyGRingedSpace K`, proved under standard Lean axioms:

1. **Tate acyclicity & quasi-compact / reduced rigid-analytic varieties (`PaperLib.AlgebraicGeometry.RigidAnalytic`)**:
- Exposes Tate's acyclicity sheaf theorem for structure presheaves and finite-module presheaves on the strong affinoid Grothendieck `G`-topology (`tate_structure_isSheaf`, `tate_module_isSheaf`, `tate_global_sections_algEquiv`, `tate_global_module_linearEquiv`).
- Introduces `IsQuasiCompactRigidSpace` (finite admissible affinoid covers), `IsReducedAffinoidSpace` (affinoid spaces with reduced coordinate rings), and `IsRigidAnalyticVariety` (locally reduced rigid-analytic spaces), proving isomorphism invariance, inclusion hierarchies, and reducedness criteria on `TauCeti.affinoidSpace K A`.
2. **Grosse–Klönne overconvergent dagger spectra, admissible opens, and rigidification (`PaperLib.AlgebraicGeometry.DaggerSpace`)**:
- Packages the canonical classical-point equivalence `daggerCompletionPointEquiv : MaximalSpectrum (completion K A) ≃ MaximalSpectrum A`, point-norm preservation, and naturality under `K`-dagger algebra homomorphisms.
- Defines strongly admissible overconvergent subsets `IsDaggerStrongOpen K A` of `MaximalSpectrum A` and establishes closure under empty, universe, binary intersection, and functorial preimage.
- Constructs Grosse–Klönne's rigidification `daggerRigidification K A` (`Sp(Â)`), contravariant functoriality `daggerRigidificationMap`, isomorphism transport `daggerRigidificationIso`, the universal rigidification adjunction `daggerRigidificationHomEquiv : (affinoidSpace K B ⟶ daggerRigidification K A) ≃ (A →ₐ[K] B)`, faithfulness when `toCompletion K B` is injective, and concrete `ℚ_[p]` Monsky–Washnitzer vs dual-number separation theorems.

**Main declarations**

- `PaperLib.AlgebraicGeometry.RigidAnalytic.tate_structure_isSheaf`, `PaperLib.AlgebraicGeometry.RigidAnalytic.tate_module_isSheaf`, `PaperLib.AlgebraicGeometry.RigidAnalytic.IsQuasiCompactRigidSpace`, `PaperLib.AlgebraicGeometry.RigidAnalytic.IsReducedAffinoidSpace`, `PaperLib.AlgebraicGeometry.RigidAnalytic.IsRigidAnalyticVariety`
- `PaperLib.AlgebraicGeometry.DaggerSpace.daggerCompletionPointEquiv`, `PaperLib.AlgebraicGeometry.DaggerSpace.IsDaggerStrongOpen`, `PaperLib.AlgebraicGeometry.DaggerSpace.daggerRigidification`, `PaperLib.AlgebraicGeometry.DaggerSpace.daggerRigidificationMap`, `PaperLib.AlgebraicGeometry.DaggerSpace.daggerRigidificationIso`, `PaperLib.AlgebraicGeometry.DaggerSpace.daggerRigidificationHomEquiv`, and `PaperLib.AlgebraicGeometry.DaggerSpace.daggerRigidificationMap_injective_of_toCompletion_injective`
- `PaperLib.AlgebraicGeometry.DaggerSpace.washnitzer_padic_rigidification_separation` and `PaperLib.AlgebraicGeometry.DaggerSpace.not_isReducedAffinoidSpace_daggerRigidification_dualNumber`

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Fresnel & van der Put 2004](https://doi.org/10.1007/978-1-4612-0041-3), *Rigid Analytic Geometry and Its Applications*; [Tate 1971](https://doi.org/10.1007/bf01403307), *Rigid analytic spaces*; [Große-Klönne 2000](https://doi.org/10.1515/crll.2000.018), *Rigid analytic spaces with overconvergent structure sheaf*; [Monsky & Washnitzer 1968](https://doi.org/10.2307/1970571), *Formal Cohomology: I*


### Canonical Topologies, Clopen Subdomains, and Non-Affinoidness of the Open Unit Disc

`PaperLib.AlgebraicGeometry.Rigid.CanonicalTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Rigid/CanonicalTopology.lean) · 64 public theorems · 6 definitions · 918 lines

Over a complete nontrivially normed ultrametric field $K$ and an affinoid $K$-algebra $A$ (retaining nilpotents, with no chosen norm), this module develops the rational-canonical and affinoid-canonical topologies on $\mathrm{Sp}(A) = \mathrm{MaximalSpectrum}\,A$, proves continuity of $x \mapsto |f(x)|$, clopenness of rational/Laurent/Weierstrass domains, Hausdorffness, total separatedness, Zariski refinement, and open subdomain embeddings, and establishes non-affinoidness of the open unit disc $\mathbb{D}^-_K$ and van der Put–Schneider non-conservativity of classical points on $K\langle X_0\rangle$.

**Main declarations**

- `TauCeti.AffinoidSubdomain.rationalCanonicalTopology`, `TauCeti.AffinoidSubdomain.openUnitDisc`, `TauCeti.AffinoidSubdomain.canonicalTopology`, `TauCeti.AffinoidSubdomain.boundaryExhaustionCover`
- `TauCeti.exists_pow_lt_norm_le`, `TauCeti.mem_rationalDomain_iff_forall_le`, `TauCeti.AffinoidSubdomain.continuous_rationalCanonicalTopology_pointNorm`, `TauCeti.AffinoidSubdomain.isClopen_rationalCanonicalTopology_of_isRationalDomain`, `TauCeti.AffinoidSubdomain.totallySeparatedSpace_rationalCanonicalTopology`, `TauCeti.AffinoidSubdomain.isOpenEmbedding_maximalSpectrumComap_canonicalTopology`
- `TauCeti.exists_point_pointNorm_X_pow_eq`, `TauCeti.AffinoidSubdomain.rationalCanonicalTopology_lt_zariski_tateOne`, `TauCeti.AffinoidSubdomain.not_isAffinoidSubdomainMap_openUnitDisc`, `TauCeti.AffinoidSubdomain.not_exists_finite_refinement_boundaryExhaustionCover`, `TauCeti.AffinoidSubdomain.not_isConservativeFamilyOfPoints_weakGTopology_tateOne`

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Fresnel & van der Put 2004](https://doi.org/10.1007/978-1-4612-0041-3), *Rigid Analytic Geometry and Its Applications*; [Tate 1971](https://doi.org/10.1007/bf01403307), *Rigid analytic spaces*; [van der Put & Schneider 1995](https://doi.org/10.1007/bf01444488), *Points and topologies in rigid geometry*


### G-Ringed Spaces, Slightly Finer Stalks, and Admissible Open Subspaces

`PaperLib.AlgebraicGeometry.Rigid.GRingedSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Rigid/GRingedSpace.lean) · 61 public theorems · 23 definitions · 1,005 lines

Foundational category- and sheaf-theoretic infrastructure for $G$-ringed spaces over a commutative ring $K$, independent of affinoid algebras. We establish stalk invariance along slightly finer $G$-topologies (in particular, the finest slightly finer $G$-topology), define the category of $G$-ringed spaces over $K$ with stalks, germs, global sections, and isomorphism constructors, and construct admissible open subspaces together with their stalk isomorphisms and universal property.

**Main declarations**

- `TauCeti.GTopology.SlightlyFiner.isIso_stalkPushforward`, `SlightlyFiner.stalkIso`, `SlightlyFiner.stalkRingEquiv`, `GTopology.isIso_finestSlightlyFinerId_stalkPushforward`, `GTopology.finestSlightlyFinerStalkIso`, `GTopology.finestSlightlyFinerStalkRingEquiv`
- `TauCeti.GRingedSpace`, `GRingedSpace.ringPresheaf`, `GRingedSpace.globalSections`, `GRingedSpace.stalk`, `GRingedSpace.germ`, `GRingedSpace.toStalk`, `GRingedSpace.exists_germ_eq`, `GRingedSpace.germ_eq_germ_iff`, `GRingedSpace.Hom`, `GRingedSpace.hom_ext`, `GRingedSpace.Hom.globalSectionsAlgHom`, `GRingedSpace.Hom.stalkMap`, `GRingedSpace.Hom.stalkAlgHom`, `GRingedSpace.homeomorphOfIso`, `GRingedSpace.globalSectionsAlgEquivOfIso`, `GRingedSpace.stalkAlgEquivOfIso`, `GRingedSpace.isoOfHomeomorph`
- `TauCeti.GRingedSpace.restrict`, `GRingedSpace.ofRestrict`, `GRingedSpace.stalkOfRestrictAlgEquiv`, `GRingedSpace.liftOfRestrict`, `GRingedSpace.liftOfRestrict_comp_ofRestrict`, `GRingedSpace.existsUnique_lift_ofRestrict`

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Tate 1971](https://doi.org/10.1007/bf01403307), *Rigid analytic spaces*


### Huber Pairs, Adic Tilting Maps, Classical-Adic Comparison, and Fargues–Fontaine Quotients

`PaperLib.AlgebraicGeometry.Rigid.HuberAdicPerfectoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Rigid/HuberAdicPerfectoid.lean) · 20 public theorems · 8 definitions · 505 lines

Develops the geometric comparison layer over `TauCeti` Huber pairs, adic spaces, analytic tilts, and the adic Fargues–Fontaine curve, proved under standard Lean axioms:

1. **Scholze's sharp pullback of continuous valuations (`tiltValuation`, `contTilt`)**:
- For any complete Hausdorff uniform Tate ring `B` in which `(p : B)` is topologically nilpotent and any continuous valuation `v : Valuation B Γ₀`, pulls `v` back along the non-additive sharp monoid map `x ↦ x♯ = coeff p B 0 x` to construct a genuine continuous valuation `tiltValuation p hv : Valuation (uniformTilt p B) Γ₀`, establishing the ultrametric triangle inequality via local constancy of continuous valuations on nonzero limits of `(x⁽ᵐ⁾ + y⁽ᵐ⁾)^{p^m}`.
- Descends `tiltValuation` to the continuous valuation spectrum map `contTilt p B : ↥(cont B) → ↥(cont (uniformTilt p B))`, proving exact valuative-relation characterization, continuity, and specialization monotonicity.
2. **Adic spectrum tilting, rational-subset preimages, functoriality, and char-`p` homeomorphism (`spaTilt`, `preimage_spaTilt_spaBasicOpen`, `spaTilt_spaComap`, `spaTiltHomeomorphOfCharP`)**:
- Restricts `contTilt` to `spaTilt p P : ↥(spa P.plus) → ↥(spa (P.tilt (p := p)).plus)` for any Huber pair `P : Pair B` with Tate tilt, proving Scholze's rational-subset preimage identity `spaTilt⁻¹(R(T/s)) = R(T♯ / s♯)`, contravariant naturality along Huber-pair morphisms `Hom.tilt`, and that `spaTilt p P` is a homeomorphism whenever `CharP B p`.
3. **Perfectoid tilt permanence, classical-to-adic embedding, Fargues–Fontaine universal descent, and `ℂ_[p]` vs `ℚ_[p]` separation**:
- Establishes unconditional `IsTateRing` and `IsPerfectoidTateRing` permanence on `uniformTilt p B` from `IsPerfectoidTateRing p B` via compatible pseudouniformizer roots.
- Packages sheafy Huber pairs as bundled `TauCeti.AdicSpace` objects (`affinoidAdicSpace`), exposes Huber's classical-point embedding `classicalPointsToSpa`, derives the universal Frobenius-invariant morphism equivalence `farguesFontaineAdicHomEquiv` for the adic Fargues–Fontaine curve `𝒳 = 𝒴 / φ^ℤ`, and separates `ℂ_[p]` from `ℚ_[p]`.

**Main declarations**

- `PaperLib.AlgebraicGeometry.AdicSpace.tiltValuation`, `PaperLib.AlgebraicGeometry.AdicSpace.isContinuous_tiltValuation`, `PaperLib.AlgebraicGeometry.AdicSpace.contTilt`, `PaperLib.AlgebraicGeometry.AdicSpace.continuous_contTilt`
- `PaperLib.AlgebraicGeometry.AdicSpace.spaTilt`, `PaperLib.AlgebraicGeometry.AdicSpace.continuous_spaTilt`, `PaperLib.AlgebraicGeometry.AdicSpace.preimage_spaTilt_spaBasicOpen`, `PaperLib.AlgebraicGeometry.AdicSpace.spaTilt_spaComap`, `PaperLib.AlgebraicGeometry.AdicSpace.spaTiltHomeomorphOfCharP`
- `PaperLib.AlgebraicGeometry.AdicSpace.isTateRing_uniformTilt_of_perfectoid`, `PaperLib.AlgebraicGeometry.AdicSpace.isPerfectoidTateRing_uniformTilt_of_perfectoid`, `PaperLib.AlgebraicGeometry.AdicSpace.affinoidAdicSpace`, `PaperLib.AlgebraicGeometry.AdicSpace.classicalPointsToSpa`, `PaperLib.AlgebraicGeometry.AdicSpace.farguesFontaineAdicHomEquiv`, `PaperLib.AlgebraicGeometry.AdicSpace.padicComplex_perfectoid_tilt_and_padic_separation`

**Sources**: [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Huber 1993](https://doi.org/10.1007/bf02571668), *Continuous valuations*; [Kedlaya & Liu 2013](https://arxiv.org/abs/1301.0792), *Relative p-adic Hodge theory: Foundations*; [Wedhorn 2019](https://leanprover-community.github.io/mathlib4_docs/references.html#wedhorn_adic), *Adic Spaces*; [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*; [Fargues & Fontaine 2018](https://doi.org/10.24033/ast.1056), *Courbes et fibrés vectoriels en théorie de Hodge p-adique*


### Kummer Covering Algebras, Lagrange Idempotents, and Nonarchimedean Principal Units

`PaperLib.AlgebraicGeometry.Rigid.KummerCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Rigid/KummerCover.lean) · 58 public theorems · 18 definitions · 807 lines

Algebraic and nonarchimedean foundations for cyclic Kummer coverings over arbitrary commutative rings, algebras over fields containing roots of unity, topological rings with power-bounded units, and locally $G$-ringed spaces.

**Main definitions**

- `PaperLib.AlgebraicGeometry.Rigid.Kummer.kummerPoly`, `PaperLib.AlgebraicGeometry.Rigid.Kummer.KummerAlgebra`, `PaperLib.AlgebraicGeometry.Rigid.Kummer.kummerGen`, `PaperLib.AlgebraicGeometry.Rigid.Kummer.kummerGenUnit`: the Kummer polynomial $X^N - u$, the quotient algebra $A[X]/(X^N - u)$, and its canonical generator $t = \overline{X}$.
- `PaperLib.AlgebraicGeometry.Rigid.Kummer.kummerPowerBasis`, `PaperLib.AlgebraicGeometry.Rigid.Kummer.kummerLift`, `PaperLib.AlgebraicGeometry.Rigid.Kummer.kummerMap`: the power basis $\{1, t, \dots, t^{N - 1}\}$, universal property, and functorial base change of Kummer algebras.
- `PaperLib.AlgebraicGeometry.Rigid.Kummer.kummerAut`, `PaperLib.AlgebraicGeometry.Rigid.Kummer.kummerAutHom`, `PaperLib.AlgebraicGeometry.Rigid.Kummer.kummerNorm`: the Galois action of $\mu_N(A)$ and the Galois-invariant algebraic norm $N_{K_N(A, u)/A}$.
- `PaperLib.AlgebraicGeometry.Rigid.Kummer.KummerClassGroup`, `PaperLib.AlgebraicGeometry.Rigid.Kummer.kummerClass`, `PaperLib.AlgebraicGeometry.Rigid.Kummer.kummerAlgebraEquivOfPow`: the Kummer class group $A^\times / (A^\times)^N$ and isomorphisms between Kummer algebras differing by an $N$-th power.
- `PaperLib.AlgebraicGeometry.Rigid.Kummer.splitElement`, `PaperLib.AlgebraicGeometry.Rigid.Kummer.lagrangePoly`, `PaperLib.AlgebraicGeometry.Rigid.Kummer.lagrangeIdempotent`: the split Kummer element $t_0 = t^m u^{-1}$ in degree $d \cdot m$ and its orthogonal Lagrange idempotents.
- `PaperLib.AlgebraicGeometry.Rigid.Kummer.kummerCoverGlobalSections`, `PaperLib.AlgebraicGeometry.Rigid.Kummer.kummerCoverGlobalSectionsMap`: global-section Kummer algebras on locally $G$-ringed spaces.

**Main results**

- `PaperLib.AlgebraicGeometry.Rigid.Kummer.minpoly_kummerGen`: over a nontrivial ring, the minimal polynomial of `kummerGen u N` is `kummerPoly u N`.
- `PaperLib.AlgebraicGeometry.Rigid.Kummer.kummerNorm_algebraMap`, `PaperLib.AlgebraicGeometry.Rigid.Kummer.kummerNorm_kummerGen`, `PaperLib.AlgebraicGeometry.Rigid.Kummer.kummerNorm_aut`: base-ring, generator, and Galois-invariance formulas for `kummerNorm`.
- `PaperLib.AlgebraicGeometry.Rigid.Kummer.kummerClass_eq_iff`, `PaperLib.AlgebraicGeometry.Rigid.Kummer.exists_kummerAlgebraEquiv_of_kummerClass_eq`: units in the same Kummer class define isomorphic Kummer algebras.
- `PaperLib.AlgebraicGeometry.Rigid.Kummer.sum_lagrangeIdempotent_eq_one`, `PaperLib.AlgebraicGeometry.Rigid.Kummer.lagrangeIdempotent_mul_of_ne`, `PaperLib.AlgebraicGeometry.Rigid.Kummer.lagrangeIdempotent_mul_self`, `PaperLib.AlgebraicGeometry.Rigid.Kummer.splitElement_mul_lagrangeIdempotent`, `PaperLib.AlgebraicGeometry.Rigid.Kummer.lagrangeIdempotent_ne_zero`: complete orthogonal idempotent decomposition of a split Kummer algebra.
- `PaperLib.AlgebraicGeometry.Rigid.Kummer.isTopologicallyNilpotent_inv_sub_one_of_isPowerBounded`: inversion preserves topological nilpotence of $u - 1$ when $u^{-1}$ is power-bounded.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Tate 1971](https://doi.org/10.1007/bf01403307), *Rigid analytic spaces*


### Restricted Power Series and Bilateral Restricted Laurent Intersection

`PaperLib.AlgebraicGeometry.Rigid.LaurentIntersection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Rigid/LaurentIntersection.lean) · 35 public theorems · 8 definitions · 754 lines

This module develops the Buzzard–Calegari restricted Laurent intersection theorem on `TauCeti`'s canonical univariate Tate algebras `PowerSeries.IsRestricted.subring (R := A) 1` and two-sided restricted Laurent algebras `TauCeti.Huber.twoSidedRestrictedSubmodule A A`, together with the punctured-disc bounded analytic extension lemma and a connected reduced affinoid sharpness counterexample showing that injectivity of the base restriction morphism cannot be omitted.

**Main declarations**

- `PaperLib.AlgebraicGeometry.ofRestrictedPowerSeries`, `PaperLib.AlgebraicGeometry.ofRestrictedPowerSeriesAlgHom`: canonical embedding $A\langle T\rangle \hookrightarrow A\langle T, T^{-1}\rangle$ extending by zero in negative degrees, with characterization of its range (`mem_range_ofRestrictedPowerSeries_iff`).
- `PaperLib.AlgebraicGeometry.mapTwoSidedRestricted`, `PaperLib.AlgebraicGeometry.mapTwoSidedRestrictedRingHom`, `PaperLib.AlgebraicGeometry.mapRestrictedPowerSeries`: coefficientwise functoriality along continuous (in particular bounded) ring homomorphisms, compatible with `TauCeti.MvPowerSeries.restrictedMap`.
- `PaperLib.AlgebraicGeometry.existsUnique_of_restricted_laurent_intersection`, `PaperLib.AlgebraicGeometry.existsUnique_of_restricted_laurent_intersection_of_bounded`: Buzzard–Calegari intersection theorem for an injective continuous (or bounded) ring homomorphism $\varphi \colon A \hookrightarrow B$, showing $B\langle T\rangle \cap A\langle T, T^{-1}\rangle = A\langle T\rangle$ inside $B\langle T, T^{-1}\rangle$.
- `PaperLib.AlgebraicGeometry.coeff_eq_zero_of_neg_of_norm_mul_zpow_le`, `PaperLib.AlgebraicGeometry.norm_coeff_le_of_norm_mul_zpow_le`, `PaperLib.AlgebraicGeometry.isRestricted_of_punctured_disc_bounded`, `PaperLib.AlgebraicGeometry.existsUnique_extension_of_punctured_disc_bounded`: punctured-disc bounded analytic extension for bilateral Laurent series with uniform annulus Gauss bounds.
- `PaperLib.AlgebraicGeometry.crossAffinoidSubring`, `PaperLib.AlgebraicGeometry.isReduced_crossAffinoidSubring`, `PaperLib.AlgebraicGeometry.eq_zero_or_eq_one_of_isIdempotentElem_crossAffinoid`, `PaperLib.AlgebraicGeometry.crossAffinoidFst`, `PaperLib.AlgebraicGeometry.crossAffinoid_laurent_intersection_counterexample`: connected reduced fiber-product algebra $K\langle X\rangle \times_K K\langle Y\rangle$ witnessing failure of Laurent intersection without injectivity.

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Fresnel & van der Put 2004](https://doi.org/10.1007/978-1-4612-0041-3), *Rigid Analytic Geometry and Its Applications*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Buzzard & Calegari 2005](https://doi.org/10.1112/s0010437x04001034), *Slopes of overconvergent 2-adic modular forms*


### Real Valuation on $\mathbb{C}_p$, Disjoint Ball Covers, and Pilloni's Rigidity Lemma

`PaperLib.AlgebraicGeometry.Rigid.LocallyAnalyticHomogeneous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Rigid/LocallyAnalyticHomogeneous.lean) · 55 public theorems · 9 definitions · 994 lines

This module develops the canonical real additive valuation on $\mathbb{C}_p$, disjoint closed-ball covers of $\mathbb{Z}_p^\times (1 + p^u \mathcal{O}_{\mathbb{C}_p})$, ball-analyticity and locally analytic $p$-adic weights over `TauCeti`, Pilloni's rigidity lemma, one-dimensionality and unique analytic continuation of homogeneous ball-analytic sections, and algebraic/cyclotomic witnesses.

**Main declarations**

- `PaperLib.PadicComplex.addVal`, `PaperLib.AlgebraicGeometry.padicUnitsNeighborhood`: real additive valuation $v_p(p) = 1$ on $\mathbb{C}_p$ and tubular neighborhoods $\mathbb{Z}_p^\times (1 + p^u \mathcal{O}_{\mathbb{C}_p})$.
- `PaperLib.AlgebraicGeometry.IsBallAnalyticAt`, `PaperLib.WeightSpace.IsLocallyAnalyticAtLevel`, `PaperLib.WeightSpace.IsAnalyticWeight`: closed-ball restricted power-series analyticity and locally analytic / analytic $p$-adic weights.
- `PaperLib.WeightSpace.eq_eval_one_mul_of_homogeneous_ballAnalytic`, `PaperLib.WeightSpace.eq_eval_one_mul_of_inv_homogeneous_ballAnalytic`: Pilloni's rigidity lemma (standard and inverse-action variants).
- `PaperLib.WeightSpace.homogeneousBallAnalyticSubmodule`, `PaperLib.WeightSpace.homogeneousBallAnalyticEvalOneEquiv`, `PaperLib.WeightSpace.finrank_homogeneousBallAnalyticSubmodule`, `PaperLib.WeightSpace.existsUnique_analyticContinuation_of_homogeneousBallAnalytic`: one-dimensionality and unique analytic continuation of homogeneous ball-analytic sections.
- `PaperLib.WeightSpace.isLocallyAnalyticAtLevel_inclusion_pow`, `PaperLib.WeightSpace.isAnalyticWeight_inclusion_pow`, `PaperLib.WeightSpace.exists_locallyAnalytic_gt_depth_not_at_depth`, `PaperLib.WeightSpace.exists_not_isAnalyticWeight`: algebraic and cyclotomic level witnesses.

**Sources**: [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Schneider 2011](https://doi.org/10.1007/978-3-642-21147-8), *p-Adic Lie Groups*; [Fresnel & van der Put 2004](https://doi.org/10.1007/978-1-4612-0041-3), *Rigid Analytic Geometry and Its Applications*; [Coleman 1997](https://doi.org/10.1007/s002220050127), *P-adic Banach spaces and families of modular forms*; [Coleman 1996](https://doi.org/10.1007/s002220050051), *Classical and overconvergent modular forms*; [Andreatta, Iovita & Stevens 2014](https://doi.org/10.1007/s11856-014-1045-8), *Overconvergent modular sheaves and modular forms for GL 2/F*


### Locally G-Ringed Spaces, Open Subspaces, and One-Point Spaces

`PaperLib.AlgebraicGeometry.Rigid.LocallyRinged` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Rigid/LocallyRinged.lean) · 26 public theorems · 20 definitions · 753 lines

Category- and sheaf-theoretic infrastructure for locally $G$-ringed spaces over a commutative ring $K$, independent of affinoid algebras. Building on `PaperLib.AlgebraicGeometry.Rigid.GRingedSpace`, we define locally $G$-ringed spaces and their local morphisms, admissible open subspaces with universal property and functorial restriction isomorphisms (`restrictTopIso`, `restrictRestrictIso`, `restrictComapIsoOfIso`), and the one-point constant-sheaf construction together with non-vacuity and negative witnesses separating $G$-ringed and locally $G$-ringed spaces and local vs. non-local morphisms.

**Main declarations**

- `TauCeti.LocallyGRingedSpace`, `LocallyGRingedSpace.Hom`, `LocallyGRingedSpace.instCategory`, `LocallyGRingedSpace.Hom.globalSectionsAlgHom`, `LocallyGRingedSpace.isoOfGRingedSpaceIso`, `LocallyGRingedSpace.globalSectionsAlgEquivOfIso`, `LocallyGRingedSpace.homeomorphOfIso`
- `TauCeti.LocallyGRingedSpace.restrict`, `LocallyGRingedSpace.ofRestrict`, `LocallyGRingedSpace.liftOfRestrict`, `LocallyGRingedSpace.liftOfRestrict_comp_ofRestrict`, `LocallyGRingedSpace.existsUnique_lift_ofRestrict`, `LocallyGRingedSpace.restrictTopIso`, `LocallyGRingedSpace.restrictRestrictIso`, `LocallyGRingedSpace.restrictComapIsoOfIso`
- `TauCeti.GRingedSpace.singlePointPresheaf`, `GRingedSpace.isSheaf_singlePointPresheaf`, `GRingedSpace.singlePoint`, `GRingedSpace.singlePointGlobalSectionsAlgEquiv`, `GRingedSpace.singlePointStalkAlgEquiv`, `GRingedSpace.singlePointHom`, `LocallyGRingedSpace.singlePoint`
- `TauCeti.isLocalRing_stalk_singlePoint_rat`, `TauCeti.not_isLocalRing_stalk_singlePoint_ratProd`, `TauCeti.exists_nonlocal_hom_between_locallyGRingedSpaces`

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Tate 1971](https://doi.org/10.1007/bf01403307), *Rigid analytic spaces*


### Associated Algebraic Module Presheaves and Laurent Module Gluing

`PaperLib.AlgebraicGeometry.Rigid.ModuleGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Rigid/ModuleGluing.lean) · 55 public theorems · 15 definitions · 847 lines

For an affinoid $K$-algebra $A$ over a complete nontrivially normed ultrametric field $K$ and an arbitrary $A$-module $M$ (requiring no finite generation, flatness, or Banach topology), this module constructs the associated algebraic module presheaf $U \mapsto \widetilde{M}(U) := \mathcal{O}(U) \otimes_A M$ on classical affinoid subdomains of $\mathrm{Sp}(A)$, proves global recovery, exactness, and faithfully flat separation on finite affinoid covers, and establishes Kiehl-type algebraic module gluing on global and relative two-piece Laurent covers with non-flat torsion and infinitely generated free witnesses over $T_1(K) = K\langle X_0\rangle$.

**Main declarations**

- `TauCeti.AffinoidSubdomain.moduleSections`, `TauCeti.AffinoidSubdomain.moduleRestrict`, `TauCeti.AffinoidSubdomain.modulePresheaf`: sections `U.sections ⊗[A] M`, restrictions, and the presheaf `(AffinoidSubdomain K A)ᵒᵖ ⥤ ModuleCat.{u} K`.
- `TauCeti.AffinoidSubdomain.modulePresheafMap`, `TauCeti.AffinoidSubdomain.comapModuleSectionsLinearEquiv`: functoriality and base change.
- `TauCeti.AffinoidSubdomain.globalModuleSectionsLinearEquiv`, `TauCeti.AffinoidSubdomain.mapModuleSections_exact`, `TauCeti.AffinoidSubdomain.isSeparatedFor_modulePresheaf_of_covers`: global recovery, exactness, and faithfully flat separation.
- `TauCeti.AffinoidSubdomain.existsUnique_moduleRestrict_relLaurentPair`, `TauCeti.AffinoidSubdomain.isSheafFor_modulePresheaf_relLaurentPair`: two-piece Laurent gluing.
- `TauCeti.AffinoidSubdomain.not_flat_tateOne_quotient_span_sq`, `TauCeti.AffinoidSubdomain.toModuleSections_laurentLe_tateOne_quotient_ne_zero`, `TauCeti.AffinoidSubdomain.not_finite_finsupp_tateOne`: $T_1(K)$ witnesses.

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Kiehl 1967](https://doi.org/10.1007/bf01425404), *Theorem A und Theorem B in der nichtarchimedischen Funktionentheorie*; [Tate 1971](https://doi.org/10.1007/bf01403307), *Rigid analytic spaces*


### Overconvergent Bilateral Laurent Series Algebras and Unit-Circle Gauss Norm

`PaperLib.AlgebraicGeometry.Rigid.OverconvergentLaurent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Rigid/OverconvergentLaurent.lean) · 131 public theorems · 22 definitions · 1,208 lines

Flags: 1 formalization caveat

Overconvergent bilateral Laurent series over ultrametric normed rings, their bilateral Cauchy-convolution algebra structure, the unit-circle Gauss norm, the integral subalgebra over `Subring.unitClosedBall`, and geometric-unit and separation witnesses.

**Main declarations**

- `PaperLib.AlgebraicGeometry.IsOverconvergentLaurentRadius`, `PaperLib.AlgebraicGeometry.IsOverconvergentLaurent`, `PaperLib.AlgebraicGeometry.IsIntegralOverconvergentLaurent`, `PaperLib.AlgebraicGeometry.laurentConv`
- `PaperLib.AlgebraicGeometry.OverconvergentLaurent`, `PaperLib.AlgebraicGeometry.OverconvergentLaurent.C`, `PaperLib.AlgebraicGeometry.OverconvergentLaurent.varTUnit`, `PaperLib.AlgebraicGeometry.OverconvergentLaurent.involutionAlgEquiv`, `PaperLib.AlgebraicGeometry.OverconvergentLaurent.nonnegSubalgebra`, `PaperLib.AlgebraicGeometry.OverconvergentLaurent.instNormedCommRing`, `PaperLib.AlgebraicGeometry.OverconvergentLaurent.instNormMulClass`
- `PaperLib.AlgebraicGeometry.IntegralOverconvergentLaurent`, `PaperLib.AlgebraicGeometry.integralOverconvergentLaurentTUnit`, `PaperLib.AlgebraicGeometry.padicGeometricOverconvergentLaurentUnit`

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Fresnel & van der Put 2004](https://doi.org/10.1007/978-1-4612-0041-3), *Rigid Analytic Geometry and Its Applications*; [Monsky & Washnitzer 1968](https://doi.org/10.2307/1970571), *Formal Cohomology: I*; [Große-Klönne 2000](https://doi.org/10.1515/crll.2000.018), *Rigid analytic spaces with overconvergent structure sheaf*


### Semidirect Structure, Crystallographic Action, and Absolute Profinite Rigidity of $D_\infty$

`PaperLib.AlgebraicGeometry.Rigid.ProfiniteRigidityLattices.DihedralRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Rigid/ProfiniteRigidityLattices/DihedralRigidity.lean) · 42 public theorems · 7 definitions · 876 lines

The infinite dihedral group $D_\infty$ (`DihedralGroup 0`, where `ZMod 0` is $\mathbb{Z}$) is the non-abelian cocompact crystallographic group of $\mathbb{R}$ generated by integer translations and point reflections. Unlike Baumslag's virtually infinite-cyclic groups `Group.BaumslagGroupOne` and `Group.BaumslagGroupTwo`, $D_\infty$ is **absolutely profinitely rigid** and **Grothendieck rigid**. All definitions and theorems in this module are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.DihedralGroup.negAction`, `PaperLib.DihedralGroup.infiniteSemidirectMulEquiv`: semidirect presentation `DihedralGroup 0 ≃* (Multiplicative ℤ ⋊[negAction] Multiplicative (ZMod 2))`.
- `PaperLib.DihedralGroup.modHom`, `PaperLib.DihedralGroup.abelianizationZeroToProdHom`, `PaperLib.DihedralGroup.abelianizationZeroMulEquiv`: modular reduction homomorphisms and Klein four abelianization.
- `PaperLib.DihedralGroup.euclideanIsometryHom`: Euclidean crystallographic action of `DihedralGroup 0` on `ℝ`.

**Main results**

- `PaperLib.DihedralGroup.instFG`, `PaperLib.DihedralGroup.instIsVirtuallyCyclic`, `PaperLib.DihedralGroup.instResiduallyFiniteZero`, `PaperLib.DihedralGroup.natCard_abelianization_zero`: finite generation, virtual cyclicity, residual finiteness, and order-$4$ abelianization of $D_\infty$.
- `PaperLib.DihedralGroup.euclideanIsometryHom_injective`, `PaperLib.DihedralGroup.exists_mem_Icc_zero_half_euclideanIsometryHom`, `PaperLib.DihedralGroup.finite_inter_isCompact_euclideanIsometryHom`: faithfulness, cocompactness, and proper discontinuity of the Euclidean action.
- `PaperLib.DihedralGroup.profinitelyIsomorphic_iff_nonempty_mulEquiv`, `PaperLib.DihedralGroup.inProfiniteGenus_iff_nonempty_mulEquiv`, `PaperLib.DihedralGroup.isProfinitelyRigid_zero`, `PaperLib.DihedralGroup.eq_top_of_surjective_profiniteCompletionMap`, `PaperLib.DihedralGroup.isGrothendieckRigid_zero`: absolute profinite and Grothendieck rigidity of `DihedralGroup 0`.
- `PaperLib.DihedralGroup.not_profinitelyIsomorphic_zero_multiplicative_int`, `PaperLib.DihedralGroup.not_inProfiniteGenus_zero_multiplicative_int`, `PaperLib.DihedralGroup.not_inProfiniteGenus_zero_baumslagGroupOne`: non-tautology separation witnesses.

**Sources**: [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Wilson 1998](https://doi.org/10.1093/oso/9780198500827.001.0001), *Profinite Groups*; [Grunewald, Pickel & Segal 1980](https://doi.org/10.2307/1971220), *Polycyclic groups with isomorphic finite quotients*; [Bridson, McReynolds, Reid & Spitler 2020](https://doi.org/10.4007/annals.2020.192.3.1), *Absolute profinite rigidity and hyperbolic geometry*; [Baumslag 1974](https://openalex.org/W7024480892), *Residually finite groups with the same finite images*


### Multi-Generator Laurent Covers, Huber–BGR Refinements, and Tate's Sheaf Theorem

`PaperLib.AlgebraicGeometry.Rigid.RationalSite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Rigid/RationalSite.lean) · 106 public theorems · 17 definitions · 1,196 lines

Following Bosch, Güntzer, and Remmert, §§7.2.4, 8.2.1, and 9.1.4, we prove Tate's degree-zero sheaf theorem and module sheaf gluing on the rational affinoid site via a type-valued descent pipeline.

**Main declarations**

- `laurentSign`, `relRational`, `RationalSubdomain`, `rationalGTopology`, `presheaf`, `modulePresheaf`, `isSheaf_presheaf`, `isSheaf_ringPresheaf`, `isSheaf_modulePresheaf`.

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Tate 1971](https://doi.org/10.1007/bf01403307), *Rigid analytic spaces*; [Kiehl 1967](https://doi.org/10.1007/bf01425404), *Theorem A und Theorem B in der nichtarchimedischen Funktionentheorie*; [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*


### Analytic Locus, Separation-Quotient, and Pre-Adic Space Bridge

`PaperLib.AlgebraicGeometry.Rigid.SpaPreAdicInterop.AnalyticSeparationBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Rigid/SpaPreAdicInterop/AnalyticSeparationBridge.lean) · 93 public theorems · 13 definitions · 1,180 lines

This module develops the unified topological, algebraic, and categorical bridge connecting the valuation-spectrum analytic locus `Spa(A, A⁺)ᵃ`, its passage to the separated quotient `A / closure (0)` and completion `Â`, its rational-basis geometry in the spectral space `Spa(A, A⁺)`, and the intrinsic analytic locus `X_a` of a pre-adic or adic space `X`.

**Main definitions**

- `AlgebraicGeometry.SpaPreAdicInterop.spaAnalyticSubspace`: the analytic locus viewed as a subset of `spa Aplus`, i.e., `Subtype.val ⁻¹' spaAnalytic Aplus`.
- `AlgebraicGeometry.SpaPreAdicInterop.spaAnalyticOpens`: the analytic locus as an open subset of `spa Aplus` for a Huber ring `A`.
- `AlgebraicGeometry.SpaPreAdicInterop.spaAnalyticSeparationHomeomorph`: the canonical homeomorphism between the analytic locus subspace of `Spa(A / closure(0), A⁺ / ...)` and that of `Spa(A, A⁺)`.
- `AlgebraicGeometry.SpaPreAdicInterop.spaAnalyticCompletionHomeomorph`: the canonical homeomorphism between the analytic locus subspace of `Spa(Â, Â⁺)` and that of `Spa(A, A⁺)` for a Huber ring `A`.
- `AlgebraicGeometry.SpaPreAdicInterop.spaAnalyticComap`: the continuous map on analytic locus subspaces induced by an adic ring homomorphism.
- `AlgebraicGeometry.SpaPreAdicInterop.preAdicAnalyticLocusOpens`: the open set `X.analyticPoints` as an element of `TopologicalSpace.Opens X`.
- `AlgebraicGeometry.SpaPreAdicInterop.preAdicAnalyticLocusHomeomorph`: the canonical homeomorphism from the underlying space of `X.analyticLocus` to `↥X.analyticPoints`.
- `presentationLimitAnalyticLocusHomeomorph` and `presentationLimitAnalyticLocusSeparationHomeomorph`: homeomorphisms identifying `(presentationLimitPreAdicSpace ...).analyticLocus` with `↥(spaAnalyticSubspace Aplus)` and with the analytic locus of the separated quotient.

**Main results**

- `AlgebraicGeometry.SpaPreAdicInterop.isAnalyticPoint_iff_topNilpotentNonzero`: over a Huber ring, a point `v : Spv A` is analytic if and only if there is a topologically nilpotent element `a` with `¬ v.toValuativeRel.vle a 0`.
- `AlgebraicGeometry.SpaPreAdicInterop.rationalSubset_subset_spaAnalytic_of_topNilpotent`: every rational subset with topologically nilpotent denominator lies inside `spaAnalytic Aplus`.
- `exists_finset_spaRationalFamily_biUnion_eq_inter_spaAnalyticSubspace`: the intersection of any rational basis subset (or any compact open subset) with `spaAnalyticSubspace Aplus` is a finite union of rational basis sets, hence compact and open.
- `AlgebraicGeometry.SpaPreAdicInterop.preAdicAnalyticLocus_isOpen` and `AlgebraicGeometry.SpaPreAdicInterop.preAdicAnalyticLocus_range_isOpen`: openness of the analytic locus of a pre-adic space and of the range of its canonical open immersion, together with the full comparison with `presentationLimitPreAdicSpace`, `AdicSpace.analyticLocus`, open-immersion pullbacks, universal lifts, and the adic-morphism criterion.
- Non-vacuity witnesses for nontrivially normed ultrametric fields (Tate rings with nonempty `spaAnalytic = spa`), the `p`-adic integers `ℤ_[2]` (non-Tate Huber ring with nonempty proper analytic locus), and discrete `ℤ` (empty analytic locus inside a nonempty adic spectrum).

**Sources**: [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Wedhorn 2019](https://leanprover-community.github.io/mathlib4_docs/references.html#wedhorn_adic), *Adic Spaces*; [Huber 1993](https://doi.org/10.1007/bf02571668), *Continuous valuations*; [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*


### Affinoid Spaces, Classical Rigid Analytic Spaces, and the Strict Space Hierarchy

`PaperLib.AlgebraicGeometry.Rigid.Space` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Rigid/Space.lean) · 47 public theorems · 15 definitions · 970 lines

Assembles the Bosch–Güntzer–Remmert classical rigid analytic spaces over a complete nontrivially normed ultrametric field $K$ inside the category `LocallyGRingedSpace K`:

1. For every affinoid $K$-algebra $A$, the spectrum $\mathrm{Sp}(A)$ equipped with the strong rational-affinoid $G$-topology $\mathcal{T}_{\mathrm{Sp}(A)}^{\mathrm{str}}$ and strong structure sheaf $\mathcal{O}_{\mathrm{Sp}(A)}^{\mathrm{str}}$ forms a $G$-ringed space `affinoidGRingedSpace K A` whose stalks are canonically $K$-algebra isomorphic to the rational-site stalks `RationalSubdomain.stalk x`, hence local rings with residue field $A / \mathfrak{m}_x$, defining the affinoid locally $G$-ringed space `affinoidSpace K A`.
2. Defines `IsAffinoidSpace` and `IsRigidAnalyticSpace` as isomorphism-invariant predicates on `LocallyGRingedSpace K`.
3. Constructs the contravariant affinoid spectrum functor `affinoidSpaceMap`, proves full faithfulness `affinoidSpaceHomEquiv : (affinoidSpace K B ⟶ affinoidSpace K A) ≃ (A →ₐ[K] B)` retaining nilpotent elements, and identifies rational open subspaces `(affinoidSpace K A).restrict (StrongAdmissibleOpen.toStrong U) ≅ affinoidSpace K U.sections`.
4. Proves the strict three-level hierarchy $\mathrm{Affinoid}_K \subsetneq \mathrm{Rigid}_K \subsetneq \mathrm{LGRS}_K$ via the open unit disc `openUnitDiscSpace K` (nonempty rigid analytic space that is not affinoid) and the one-point $K(t)$-space `ratFuncPointSpace K` (locally $G$-ringed space that is not rigid analytic).

**Main declarations**

- `TauCeti.affinoidGRingedSpace`, `TauCeti.affinoidGRingedSpaceStalkAlgEquiv`, `TauCeti.instIsLocalRingAffinoidGRingedSpaceStalk`, `TauCeti.affinoidSpace`, `TauCeti.affinoidSpaceGlobalSectionsAlgEquiv`, `TauCeti.affinoidSpaceStalkAlgEquiv`, `TauCeti.comap_maximalIdeal_affinoidSpace_toStalk`, `TauCeti.affinoidSpaceStalkResidueFieldAlgEquiv`
- `TauCeti.IsAffinoidSpace`, `TauCeti.isAffinoidSpace_affinoidSpace`, `TauCeti.IsAffinoidSpace.of_iso`, `TauCeti.isAffinoidSpace_iff_of_iso`, `TauCeti.IsRigidAnalyticSpace`, `TauCeti.IsRigidAnalyticSpace.of_isAffinoidSpace`, `TauCeti.isRigidAnalyticSpace_affinoidSpace`, `TauCeti.IsRigidAnalyticSpace.of_iso`, `TauCeti.isRigidAnalyticSpace_iff_of_iso`
- `TauCeti.affinoidSpaceMap`, `TauCeti.affinoidSpaceGlobalHom`, `TauCeti.affinoidSpaceHomEquiv`, `TauCeti.affinoidSpaceMap_id`, `TauCeti.affinoidSpaceMap_comp`, `TauCeti.affinoidSpaceMap_bijective`, `TauCeti.affinoidSpaceRestrictIso`, `TauCeti.isAffinoidSpace_restrict_toStrong`
- `TauCeti.openUnitDiscSpace`, `TauCeti.nonempty_openUnitDiscSpace`, `TauCeti.isRigidAnalyticSpace_openUnitDiscSpace`, `TauCeti.not_isAffinoidSpace_openUnitDiscSpace`, `TauCeti.ratFuncPointSpace`, `TauCeti.not_isRigidAnalyticSpace_ratFuncPointSpace`, `TauCeti.exists_isRigidAnalyticSpace_not_isAffinoidSpace`, `TauCeti.exists_not_isRigidAnalyticSpace`

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Fresnel & van der Put 2004](https://doi.org/10.1007/978-1-4612-0041-3), *Rigid Analytic Geometry and Its Applications*; [Tate 1971](https://doi.org/10.1007/bf01403307), *Rigid analytic spaces*


### Functorial Coordinate Presheaves, Local Stalks, Infinitesimal Jets, and Adic Completions

`PaperLib.AlgebraicGeometry.Rigid.Stalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Rigid/Stalk.lean) · 74 public theorems · 19 definitions · 1,074 lines

Coordinate presheaf pullbacks, filtered-colimit stalks $\mathcal{O}_{\mathrm{Sp}(A), x}$, locality, faithful flatness over $A_{\mathfrak{m}_x}$, jet/adic completion equivalences, and Tate origin witnesses for classical affinoid $K$-algebras (`Fact (IsAffinoidAlgebra K _)`).

**Main declarations**

- `TauCeti.surjective_of_residue_comp`, `TauCeti.isLocalRing_of_residue_isUnit_iff`, `TauCeti.maximalIdeal_eq_ker_of_residue_isUnit_iff`, `TauCeti.comap_maximalIdeal_eq_of_residue_comp`, `TauCeti.residueFieldAlgEquivOfResidue`.
- `TauCeti.AffinoidSubdomain.ringPresheaf`, `AlgHom.weakAffinoidPresheafMap`, `AlgHom.weakAffinoidRingPresheafMap`, `TauCeti.AffinoidSubdomain.stalk`, `TauCeti.AffinoidSubdomain.germ`, `TauCeti.AffinoidSubdomain.toStalk`, `TauCeti.AffinoidSubdomain.stalkResidue`, `AlgHom.weakAffinoidStalkMap`, `AlgHom.weakAffinoidStalkAlgHom`.
- `TauCeti.AffinoidSubdomain.isUnit_germ_iff`, `TauCeti.AffinoidSubdomain.instIsLocalRingStalk`, `TauCeti.AffinoidSubdomain.stalkResidueFieldAlgEquiv`, `TauCeti.AffinoidSubdomain.locToStalk`, `TauCeti.AffinoidSubdomain.flat_toStalk`, `TauCeti.AffinoidSubdomain.faithfullyFlat_locToStalk`, `TauCeti.AffinoidSubdomain.quotientMaximalIdealPowStalkAlgEquiv`, `TauCeti.AffinoidSubdomain.adicCompletionStalkAlgEquiv`, `TauCeti.AffinoidSubdomain.tateOrigin`.

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Fresnel & van der Put 2004](https://doi.org/10.1007/978-1-4612-0041-3), *Rigid Analytic Geometry and Its Applications*; [Tate 1971](https://doi.org/10.1007/bf01403307), *Rigid analytic spaces*; [Kiehl 1967](https://doi.org/10.1007/bf01425404), *Theorem A und Theorem B in der nichtarchimedischen Funktionentheorie*


### Strong Affinoid Functoriality, Rational Open Subspaces, Open Unit Disc, and Non-Affinoidness

`PaperLib.AlgebraicGeometry.Rigid.StrongAffinoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Rigid/StrongAffinoid.lean) · 24 public theorems · 9 definitions · 1,017 lines

Develops contravariant functoriality of the BGR §9.1.4 strong rational-affinoid $G$-topology and strong structure sheaf (`AlgHom.strongAffinoidMap`, `AlgHom.strongStructureSheafMap`), the canonical $G$-homeomorphism and structure-sheaf isomorphism for rational open subspaces (`RationalSubdomain.strongRestrictHomeomorph`, `RationalSubdomain.strongRestrictStructureSheafIso`), boundary-exhaustion non-admissibility and Van der Put–Schneider non-conservativity of classical points on $T_1(K) = K\langle X_0\rangle$, strong admissibility of the open unit disc $\mathbb{D}^-_K$ and its Weierstrass exhaustion, and non-affinoidness of $K(t)$.

**Main declarations**

- `AlgHom.strongAffinoidMap`, `AlgHom.comapFunctor_strong_toStrong`, `AlgHom.rationalAffinoidPresheafMap`, `AlgHom.strongStructureSheafMap`, `AlgHom.strongStructureSheafToStrongAlgEquiv_strongStructureSheafMap`, `AlgHom.strongGlobalSectionsAlgEquiv_strongStructureSheafMap`, `AlgHom.strongStructureSheafMap_id`, `AlgHom.strongStructureSheafMap_comp`.
- `TauCeti.RationalSubdomain.strongRestrictHomeomorph`, `TauCeti.RationalSubdomain.strongRestrictStructureSheafIso`.
- `TauCeti.RationalSubdomain.boundaryExhaustionCover`, `TauCeti.RationalSubdomain.biUnion_boundaryExhaustionCover_eq_univ`, and non-admissibility / non-conservativity of classical points on `rationalGTopology`, `finestSlightlyFiner`, and `strongGTopology` for $T_1(K)$.
- `TauCeti.RationalSubdomain.isStrongAdmissibleOpen_openUnitDisc`, `TauCeti.RationalSubdomain.openUnitDiscStrongOpen`, `TauCeti.RationalSubdomain.strongGTopology_covers_openUnitDiscStrongOpen`.
- `TauCeti.not_isAffinoidAlgebra_ratFunc`.

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Fresnel & van der Put 2004](https://doi.org/10.1007/978-1-4612-0041-3), *Rigid Analytic Geometry and Its Applications*; [Tate 1971](https://doi.org/10.1007/bf01403307), *Rigid analytic spaces*; [van der Put & Schneider 1995](https://doi.org/10.1007/bf01444488), *Points and topologies in rigid geometry*


### Strong Affinoid G-Topologies, Strong Structure and Module Sheaves, and Rational Stalks

`PaperLib.AlgebraicGeometry.Rigid.StrongSite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Rigid/StrongSite.lean) · 75 public theorems · 32 definitions · 1,192 lines

Develops the Bosch–Güntzer–Remmert §9.1.4 strong rational-affinoid $G$-topology $\mathcal{T}_{\mathrm{Sp}(A)}^{\mathrm{str}}$, its saturation and slightly finer comparison with `RationalSubdomain.rationalGTopology`, dense-subsite extensions of the coordinate and associated module sheaves (`strongStructureSheaf`, `strongModuleSheaf`), and rational-site stalks with locality and residue-field identification.

**Main declarations**

- `TauCeti.IsStrongAdmissibleOpen`, `TauCeti.not_isStrongAdmissibleOpen_singleton_tateOrigin`, `TauCeti.exists_not_isStrongAdmissibleOpen`, `TauCeti.StrongAdmissibleOpen`, `TauCeti.StrongAdmissibleOpen.toStrong`, `TauCeti.StrongAdmissibleOpen.comap`.
- `TauCeti.RationalSubdomain.strongGTopology`, `TauCeti.RationalSubdomain.saturated_strongGTopology`, `TauCeti.RationalSubdomain.strongToRationalId`, `TauCeti.RationalSubdomain.slightlyFiner_strongGTopology`, `TauCeti.RationalSubdomain.generateFrom_range_setEmbedding_eq`, `TauCeti.RationalSubdomain.generateFrom_range_strongSetEmbedding_eq`.
- `TauCeti.RationalSubdomain.strongAlgSheafEquiv`, `TauCeti.RationalSubdomain.strongStructureSheaf`, `TauCeti.RationalSubdomain.strongRingPresheaf`, `TauCeti.RationalSubdomain.strongStructureSheafRestrictIso`, `TauCeti.RationalSubdomain.strongStructureSheafToStrongAlgEquiv`, `TauCeti.RationalSubdomain.strongGlobalSectionsAlgEquiv`, `TauCeti.RationalSubdomain.strongStructureSheaf_hom_ext`.
- `TauCeti.RationalSubdomain.strongModSheafEquiv`, `TauCeti.RationalSubdomain.strongModuleSheaf`, `TauCeti.RationalSubdomain.strongModuleSheafMap`, `TauCeti.RationalSubdomain.strongModuleSheafRestrictIso`, `TauCeti.RationalSubdomain.strongModuleSheafToStrongLinearEquiv`, `TauCeti.RationalSubdomain.strongGlobalModuleSectionsLinearEquiv`.
- `TauCeti.RationalSubdomain.stalk`, `TauCeti.RationalSubdomain.germ`, `TauCeti.RationalSubdomain.toStalk`, `TauCeti.RationalSubdomain.stalkToAffinoidStalk`, `TauCeti.RationalSubdomain.stalkResidue`, `TauCeti.RationalSubdomain.laurentLeRational`, `TauCeti.RationalSubdomain.laurentGeRational`, `TauCeti.RationalSubdomain.laurentEqRational`, `TauCeti.RationalSubdomain.instIsLocalRingStalk`, `TauCeti.RationalSubdomain.stalkResidueFieldAlgEquiv`.

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Tate 1971](https://doi.org/10.1007/bf01403307), *Rigid analytic spaces*; [Kiehl 1967](https://doi.org/10.1007/bf01425404), *Theorem A und Theorem B in der nichtarchimedischen Funktionentheorie*


