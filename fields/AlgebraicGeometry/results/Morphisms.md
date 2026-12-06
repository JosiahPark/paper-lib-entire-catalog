# Morphisms

Area `PaperLib.AlgebraicGeometry.Morphisms` of DeepMind's PaperLib: 27 modules, 819 public theorems, 204 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChowLemma` | 27 | Chow's Lemma for Noetherian Schemes over an Affine Base |
| `CofinitePlace` | 67 | Test-Scheme Points, Cofinite Local Solvability, and Local-Global Obstructions |
| `ConnectedFiber` | 31 | Generic Finite Étaleness and Connected-Fiber Isomorphism Rigidity on Normal Schemes |
| `Descent/GlobalAffine` | 60 | Global Effective Fpqc Descent of Affine and Finite Locally Free Morphisms |
| `EtaleDML/PadicArc` | 6 | Poonen's $p$-adic Interpolation of Iterates and Strassmann Dichotomy |
| `EtaleDML/PadicAtlas` | 4 | Pure $p$-Adic Smooth Étale Atlas Dynamics |
| `EtaleDML/SmoothAtlas` | 2 | $p$-Adic Smooth Atlas Lifting and Étale Dynamical Mordell–Lang over `ℂ` |
| `EtaleDML/SmoothChart` | 20 | Standard Smooth Charts, Étale Transitions, and Finite Smooth Atlases |
| `EtaleDML/SmoothReduction` | 1 | Reduction of the Étale Dynamical Mordell–Lang Theorem to Smooth Schemes |
| `FiniteEtale/RelativePiOne` | 9 | Relative Fundamental-Group Kernel of a Scheme Morphism |
| `FrobeniusCover` | 62 | Frobenius Covers of Schemes and Kollár's Purely Inseparable Factorization |
| `InjectiveDominant` | 9 | Generic Isomorphism of Injective Dominant Morphisms in Characteristic Zero |
| `LinearFiberImmersion` | 21 | Local Closed Immersion Criterion for Proper Morphisms via Fibers |
| `LocalSection` | 54 | Zariski-Locally Split Morphisms and Kernel-Pair Coequalizer Descent |
| `MiracleFlatness` | 14 | Global Miracle Flatness, Closed-Point Quasi-Finiteness, and Proper Finite Flat Morphisms |
| `NormalPullback` | 39 | Geometrically and Universally Normal Morphisms, Locally Integral Schemes, and Wide Pullbacks |
| `OpenSection` | 92 | Open, Locally Split, Dense Open, and Almost Global Sections of Scheme Morphisms |
| `Projective` | 21 | Projective Morphisms, Quasi-Projective Compactifications, and Blowup Projectivity |
| `ProjectiveBundle` | 17 | Relative Projective Bundles and Projective Morphism Classes |
| `ProperSyntomic` | 4 | Proper Propagation of Syntomicity over Dimension-One Local Domains |
| `RadicialFactorization` | 14 | Global Radicial–Separable Factorization and Uniqueness Over Normal Schemes |
| `RelativeGraph` | 15 | Relative Graph Morphisms and Pullback Immersion Inheritance |
| `Separable` | 45 | Separable Dominant Morphisms, Separable Integral Intersections, and Affine Factorization |
| `SeparableNormalization` | 33 | Global Separable Normalization and Universal Factorization Descent |
| `SpreadingOut` | 40 | Spreading Out Stalk and Generic Points and the Cuspidal Non-Extension Counterexample |
| `ValuativeCriteria` | 86 | Valuative Square Reindexing, Dominant Valuation Extensions, and Multi-Way Criteria |
| `ValuativeExtension` | 26 | Valuation-Ring Stalks and Properness Upgrade of Almost-Global Sections |

### Chow's Lemma for Noetherian Schemes over an Affine Base

`PaperLib.AlgebraicGeometry.Morphisms.ChowLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/ChowLemma.lean) · 27 public theorems · 9 definitions · 1,497 lines

Proves Chow's lemma for arbitrary Noetherian separated morphisms of finite type and proper morphisms over `Spec A` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `finFiberProd`, `finFiberProdToBase`, `finFiberProdProj`, `finFiberProdLift`
- `openPullbackFstIso`, `openPullbackSndIso`, `toImageRestrict`

**Main results**

- `chow_lemma_separated`, `chow_lemma_proper`, `chow_lemma_nonempty_proper`, `chow_lemma_dualNumber_and_prod`

**Literature-linked results**

- *theorem, exact match* — Chow's lemma for arbitrary Noetherian separated morphisms of finite type and proper morphisms over an affine base (Grothendieck, EGA II, Theorem 5.6.1), without assuming reducedness or irreducibility, plus non-reduced and reducible proper witnesses. (27 declarations; Grothendieck 1961; Görtz & Wedhorn 2020; Hartshorne 1977)

**Sources**: [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Test-Scheme Points, Cofinite Local Solvability, and Local-Global Obstructions

`PaperLib.AlgebraicGeometry.Morphisms.CofinitePlace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/CofinitePlace.lean) · 67 public theorems · 6 definitions · 970 lines

Under standard Lean axioms, this module develops functorial points of scheme morphisms over test schemes, family-indexed everywhere and cofinite local solvability, zero-locus finiteness on Dedekind spectra, and an arithmetic biquadratic counterexample to the Hasse principle over $\mathbb{Z}$ and $\mathbb{Q}$:

- **Test-scheme points and cofinite local solvability** (`HasPointOver`, `pointOverEquivPullbackSection`, `pointOverSpecAlgebraMapEquivAlgHom`, `HasEverywherePointOver`, `HasCofinitePointOver`): canonical graph bijection with global sections of $T \times_S X \to T$, bridges to `HasSectionOn` and `HasGlobalSection`, stalk-to-residue specialization, affine $R$-algebra homomorphism bijection via `TauCeti.AlgebraicGeometry.specOverHomEquivAlgHom`, and cofinite-open section bridges to stalk and residue-field points.
- **Zero-locus finiteness on Dedekind spectra** (`compl_finite_of_nonempty_opens_Spec_dedekindDomain`): every nonzero element of a Dedekind domain (including fields) lies in finitely many height-one primes and has finite Zariski zero locus, so every nonempty open of $\mathrm{Spec}\,R$ has finite complement.
- **Quadratic-character cofinite $p$-adic solvability and local-global obstruction** (`biquadraticProdPoly`): $(X^2 - a)(X^2 - b)(X^2 - ab) \in \mathbb{Z}[X]$ has a mod-$p$ root for every prime $p$ and lifts to $\mathbb{Z}_p$ for all odd primes $p \nmid ab$; at $(a, b) = (2, 17)$, its affine model over $\mathrm{Spec}\,\mathbb{Z}$ admits $\mathbb{R}$-, $\mathbb{Z}_p$-, $\mathbb{Q}_p$-, and $\mathbb{F}_p$-points for every prime $p$, yet admits no $\mathbb{Q}$-point and no dense-open, almost-global, or global section.

**Main definitions**

- `PaperLib.AlgebraicGeometry.Morphisms.HasPointOver`: existence of a $T$-point $x : T \to X$ lifting a test morphism $g : T \to S$ along $f : X \to S$.
- `PaperLib.AlgebraicGeometry.Morphisms.pointOverEquivPullbackSection`: canonical graph bijection between $T$-points of $f$ over $g$ and global sections of `pullback.fst g f`.
- `PaperLib.AlgebraicGeometry.Morphisms.pointOverSpecAlgebraMapEquivAlgHom`: canonical affine bijection between points of $\mathrm{Spec}\,A \to \mathrm{Spec}\,R$ over $\mathrm{Spec}\,B \to \mathrm{Spec}\,R$ and $R$-algebra homomorphisms $A \to_R B$.
- `PaperLib.AlgebraicGeometry.Morphisms.HasEverywherePointOver`, `PaperLib.AlgebraicGeometry.Morphisms.HasCofinitePointOver`: everywhere and cofinite family-indexed local solvability predicates along a test family $g_i : T_i \to S$.
- `PaperLib.AlgebraicGeometry.Morphisms.biquadraticProdPoly`: the monic degree-$6$ integer polynomial $(X^2 - a)(X^2 - b)(X^2 - ab) \in \mathbb{Z}[X]$.

**Main results**

- `PaperLib.AlgebraicGeometry.Morphisms.hasPointOver_ι_iff_hasSectionOn`, `PaperLib.AlgebraicGeometry.Morphisms.hasPointOver_id_iff_hasGlobalSection`, `PaperLib.AlgebraicGeometry.Morphisms.hasPointOver_iff_hasGlobalSection_pullback_fst`, `PaperLib.AlgebraicGeometry.Morphisms.HasPointOver.fromSpecResidueField_of_fromSpecStalk`, `PaperLib.AlgebraicGeometry.Morphisms.hasPointOver_Spec_algebraMap_iff`, `PaperLib.AlgebraicGeometry.Morphisms.hasPointOver_Spec_algebraMap_adjoinRoot_iff`: open and global section bridges, pullback-section equivalence, stalk-to-residue specialization, and affine polynomial-root criteria.
- `PaperLib.AlgebraicGeometry.Morphisms.HasSectionOn.hasCofinitePointOver_fromSpecStalk`, `PaperLib.AlgebraicGeometry.Morphisms.HasSectionOn.hasCofinitePointOver_fromSpecResidueField`: cofinite-open section bridges to stalk and residue-field points.
- `PaperLib.AlgebraicGeometry.Morphisms.finite_heightOneSpectrum_mem_asIdeal`, `PaperLib.AlgebraicGeometry.Morphisms.finite_zeroLocus_singleton_of_ne_zero`, `PaperLib.AlgebraicGeometry.Morphisms.finite_compl_basicOpen_of_ne_zero`, `PaperLib.AlgebraicGeometry.Morphisms.compl_finite_of_nonempty_opens_Spec_dedekindDomain`: finiteness of height-one prime divisors, principal Zariski zero loci, and complements of nonempty opens on Dedekind spectra.
- `PaperLib.AlgebraicGeometry.Morphisms.exists_aeval_zmod_biquadraticProdPoly`, `PaperLib.AlgebraicGeometry.Morphisms.exists_aeval_padicInt_biquadraticProdPoly_of_not_dvd`, `PaperLib.AlgebraicGeometry.Morphisms.finite_not_exists_aeval_padicInt_biquadraticProdPoly`: universal mod-$p$ solvability and cofinite $p$-adic integral solvability of $(X^2 - a)(X^2 - b)(X^2 - ab)$.
- `PaperLib.AlgebraicGeometry.Morphisms.exists_aeval_real_biquadraticProdPoly_two_seventeen`, `PaperLib.AlgebraicGeometry.Morphisms.exists_aeval_padicInt_biquadraticProdPoly_two_seventeen`, `PaperLib.AlgebraicGeometry.Morphisms.not_exists_aeval_rat_biquadraticProdPoly_two_seventeen`, `PaperLib.AlgebraicGeometry.Morphisms.not_exists_eval_int_biquadraticProdPoly_two_seventeen`, `PaperLib.AlgebraicGeometry.Morphisms.hasPointOver_biquadratic_two_seventeen_real`, `PaperLib.AlgebraicGeometry.Morphisms.hasPointOver_biquadratic_two_seventeen_padicInt`, `PaperLib.AlgebraicGeometry.Morphisms.hasPointOver_biquadratic_two_seventeen_padic`, `PaperLib.AlgebraicGeometry.Morphisms.hasPointOver_biquadratic_two_seventeen_zmod`, `PaperLib.AlgebraicGeometry.Morphisms.not_hasPointOver_biquadratic_two_seventeen_rat`, `PaperLib.AlgebraicGeometry.Morphisms.not_hasDenseOpenSection_biquadratic_two_seventeen`, `PaperLib.AlgebraicGeometry.Morphisms.not_hasAlmostGlobalSection_biquadratic_two_seventeen`, `PaperLib.AlgebraicGeometry.Morphisms.not_hasGlobalSection_biquadratic_two_seventeen`: everywhere-local solvability and global/open-section obstructions for $(X^2 - 2)(X^2 - 17)(X^2 - 34)$ at polynomial and scheme levels.

**Literature-linked results**

- *theorem, close match* — Proves pullback-section characterizations of test-scheme points and exhibits a biquadratic local-global obstruction over Spec Z and Spec Q solvable over Z_p at all primes p but lacking global and almost-global sections. (8 declarations; Poonen 2017; Reichardt 1942)

**Sources**: [Skorobogatov 2001](https://doi.org/10.1017/cbo9780511549588), *Torsors and Rational Points*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Poonen 2017](https://doi.org/10.1090/gsm/186), *Rational Points on Varieties*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Reichardt 1942](https://doi.org/10.1515/crll.1942.184.12), *Einige im Kleinen überall lösbare, im Großen unlösbare diophantische Gleichungen*


### Generic Finite Étaleness and Connected-Fiber Isomorphism Rigidity on Normal Schemes

`PaperLib.AlgebraicGeometry.Morphisms.ConnectedFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/ConnectedFiber.lean) · 31 public theorems · 9 definitions · 968 lines

Dense open finite étale loci of finite separable morphisms between integral schemes, birational and radicial–separable isomorphism criteria onto normal integral schemes, connected-fiber isomorphism rigidity over algebraically closed fields, Stein-type connected-fiber propagation, and nontrivial examples and sharpness results:

1. **Generic finite étale locus**: `Scheme.Hom.exists_dense_open_etale_of_isSeparableMorphism` produces a nonempty dense affine open `U : Y.Opens` on which any finite dominant separable morphism `q : Z ⟶ Y` over locally Noetherian `Y` is finite, flat, surjective, and étale of constant rank `d ≥ 1`.
2. **Birational and radicial–separable isomorphism criteria**: an integral dominant `q : Z ⟶ Y` onto a normal integral scheme `Y` is an isomorphism iff `q.functionFieldMap` is, so integral dominant separable radicial morphisms onto normal integral schemes are isomorphisms.
3. **Connected-fiber rigidity and Stein propagation**: finite étale morphisms with preconnected fibers over separably closed residue fields have `finrank ≤ 1`, forcing finite dominant separable morphisms onto normal varieties over algebraically closed `k` with preconnected closed-point fibers on a dense open to be isomorphisms, and propagating fiber connectedness globally along Stein factorizations `p = pc ≫ pf` via `exists_isFrobCover_isSeparableMorphism_factorization`.
4. **Nontrivial examples**: `gmSquaringHom k` on `Spec (Localization.Away (X : k[X]))`, `affineLineShiftHom k` on `Spec k[X]`, and the characteristic-`2` Stein Frobenius example.

**Main declarations**

- `AlgebraicGeometry.Scheme.Hom.surjective_of_universallyClosed_of_isDominant`, `AlgebraicGeometry.isDominant_iff_surjective_of_universallyClosed`, `AlgebraicGeometry.Scheme.Hom.exists_dense_open_etale_of_isSeparableMorphism`
- `AlgebraicGeometry.Scheme.Hom.isIso_of_isIntegralHom_of_isIso_functionFieldMap`, `AlgebraicGeometry.Scheme.Hom.isIso_iff_isIso_functionFieldMap_of_isIntegralHom`, `AlgebraicGeometry.Scheme.Hom.isIso_of_isSeparableMorphism_of_isPurelyInseparable`, `AlgebraicGeometry.Scheme.Hom.isIso_of_isSeparableMorphism_of_universallyInjective`
- `AlgebraicGeometry.Scheme.Hom.finrank_le_one_of_etale_of_subsingleton_preimage`, `AlgebraicGeometry.Scheme.Hom.finrank_le_one_of_etale_of_isPreconnected_preimage`, `AlgebraicGeometry.Scheme.Hom.finrank_eq_one_of_etale_of_isConnected_preimage`, `AlgebraicGeometry.Scheme.Hom.isIso_of_isSeparableMorphism_of_preconnected_fibers`
- `AlgebraicGeometry.Scheme.Hom.isIso_and_isConnected_preimage_of_radicial_separable`, `AlgebraicGeometry.Scheme.Hom.isFrobCover_and_isConnected_preimage_of_stein`, `AlgebraicGeometry.Scheme.Hom.isConnected_preimage_of_stein`, `AlgebraicGeometry.Scheme.Hom.isIso_and_isConnected_preimage_of_stein_of_charZero`, `AlgebraicGeometry.isIrreducible_preimage_singleton_of_trivialization_over_open`, `AlgebraicGeometry.Scheme.Hom.isConnected_preimage_of_trivialization_of_stein`
- `AlgebraicGeometry.gmSquaringRingHom`, `AlgebraicGeometry.gmSquaringHom`, `AlgebraicGeometry.exists_nontrivial_not_isIso_separable_of_disconnected_fibers`, `AlgebraicGeometry.affineLineShiftHom`, `AlgebraicGeometry.nontrivial_and_isIso_affineLineShiftHom`, `AlgebraicGeometry.exists_nontrivial_stein_frobCover_connected_fibers`

**Literature-linked results**

- *theorem, exact match* — Dense open finite étale locus of finite separable morphisms, birational and radicial–separable isomorphism criteria onto normal integral schemes, and connected-fiber isomorphism rigidity. (31 declarations; Grothendieck 1961; Grothendieck & Dieudonné 1967; Grothendieck & Raynaud 1971; Görtz & Wedhorn 2020)

**Sources**: [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Grothendieck 1961](https://doi.org/10.1007/bf02684890), *Éléments de géométrie algébrique : III. Étude cohomologique des faisceaux cohérents, Première partie*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Quatrième partie*; [Grothendieck & Raynaud 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*


### Global Effective Fpqc Descent of Affine and Finite Locally Free Morphisms

`PaperLib.AlgebraicGeometry.Morphisms.Descent.GlobalAffine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/Descent/GlobalAffine.lean) · 60 public theorems · 27 definitions · 965 lines

Proves Grothendieck's global effective fpqc descent theorem for affine morphisms over arbitrary base schemes `S` along any surjective, flat, quasi-compact morphism `p : S' ⟶ S` (without affineness on `S`, `S'`, or `p`), together with the open pullback-restriction comparison and specializations to closed immersions, finite morphisms, finite locally free morphisms (with fiber rank preservation), and relative affine morphisms over arbitrary base changes.

**Main declarations**

- `AlgebraicGeometry.Descent.instUniversalEffectiveEpiOfFpqc`, `AlgebraicGeometry.Descent.existsUnique_over_hom_of_descentCategory_hom`, `AlgebraicGeometry.Descent.isIso_comparison_map_iff`: scoped universal effective epimorphism instance for fpqc morphisms and full faithfulness of `PaperLib.CategoryTheory.DescentCategory.comparison` via `DescentCategory.fullyFaithfulComparison`.
- `AlgebraicGeometry.Descent.openPullbackIso`, `AlgebraicGeometry.Descent.openArrowIso`, `DescentDatum.pullbackOpen`, `DescentDatum.restrictOpen`, `DescentDatum.pullbackOpenHomRestrictOpen`, `AlgebraicGeometry.Descent.pullbackOpenFunctor`, `AlgebraicGeometry.Descent.restrictOpenFunctor`, `AlgebraicGeometry.Descent.pullbackOpenNatIsoRestrictOpen`, `DescentDatum.restrictHomOfPullbackAlong`: open pullback vs. open restriction comparison and affine-chart bridge.
- `DescentDatum.exists_isAffineHom_baseChange_hom_isIso`, `AlgebraicGeometry.Descent.AffineOver`, `DescentDatum.descendAffine`, `DescentDatum.fromBaseChangeDescendAffine`, `DescentDatum.baseChangeDescendAffineIso`, `AlgebraicGeometry.Descent.AffineDescentCategory`, `AlgebraicGeometry.Descent.existsUnique_iso_of_baseChange_iso`, `AlgebraicGeometry.Descent.affineBaseChangeFunctor`, `AlgebraicGeometry.Descent.affineOverEquivDescentCategory`: global effective fpqc affine descent and equivalence.
- `DescentDatum.descendAffine_hom_mem`, `DescentDatum.finrank_descendAffine_apply`, `DescentDatum.exists_isClosedImmersion_baseChange_hom_isIso`, `DescentDatum.exists_isFinite_baseChange_hom_isIso`, `DescentDatum.exists_finiteLocallyFree_baseChange_hom_isIso_of_fpqc`, `DescentDatum.exists_relative_isAffineHom_baseChange_hom_isIso`, `DescentDatum.Hom.exists_baseChange_hom_isIso_of_fpqc_of_isAffineHom`, `DescentDatum.Hom.exists_finiteLocallyFree_baseChange_hom_isIso_of_fpqc`: closed, finite, finite locally free (with rank equality), and relative affine fpqc descent.
- `AlgebraicGeometry.Descent.exists_nontrivial_global_affine_descent_rat`: `[Nontrivial]` witnesses over non-affine `projectiveLine ℚ` along `projectiveLineTwoChartCover`.

**Literature-linked results**

- *theorem, exact match* — Global effective fpqc descent of affine morphisms over arbitrary base schemes, open pullback-restriction comparison, and specializations to closed immersions, finite, and finite locally free morphisms. (60 declarations; Grothendieck & Raynaud 1971; Bosch, Lütkebohmert & Raynaud 1990; Görtz & Wedhorn 2020; Bosch 2022)

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Grothendieck & Raynaud 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Bosch 2022](https://doi.org/10.1007/978-1-4471-7523-0), *Algebraic Geometry and Commutative Algebra*


### Poonen's $p$-adic Interpolation of Iterates and Strassmann Dichotomy

`PaperLib.AlgebraicGeometry.Morphisms.EtaleDML.PadicArc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/EtaleDML/PadicArc.lean) · 6 public theorems · 4 definitions · 1,232 lines

This module develops composition of scaled $p$-adic power series, Poonen's $p$-adic interpolation of iterates, and the resulting Dynamical Mordell–Lang finiteness theorem for $4$-scaled $p$-adic endomorphisms (`PaperLib.EtaleDML.isFiniteUnionArithProg_of_scaled_endomorphism`).

**Main definitions**

- `PaperLib.EtaleDML.HasSmallConst`, `PaperLib.EtaleDML.scaledCompose`, `PaperLib.EtaleDML.scaledMap`.

**Main results**

- `PaperLib.EtaleDML.isFiniteUnionArithProg_of_scaled_endomorphism`

**Literature-linked results**

- *theorem, close match* — Scaled p-adic endomorphisms and Mahler/Strassmann return-time theorem: proved theorems in `PaperLib.AlgebraicGeometry.Morphisms.EtaleDML.PadicArc`. (5 declarations; Bell, Ghioca & Tucker 2010)

**Sources**: [Bell, Ghioca & Tucker 2016](https://doi.org/10.1090/surv/210), *The Dynamical Mordell–Lang Conjecture*; [Bell, Ghioca & Tucker 2010](https://doi.org/10.1353/ajm.2010.a404144), *The dynamical Mordell-Lang problem for étale maps*


### Pure $p$-Adic Smooth Étale Atlas Dynamics

`PaperLib.AlgebraicGeometry.Morphisms.EtaleDML.PadicAtlas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/EtaleDML/PadicAtlas.lean) · 4 public theorems · 8 definitions · 1,332 lines

This module formalizes a self-contained $p$-adic smooth étale atlas (`PaperLib.EtaleDML.PadicAtlas`) over `ℤ_[p]`, defines its deterministic chart-switching dynamical step `PadicAtlas.step`, and proves that every simultaneous polynomial vanishing return-time set along a `PadicAtlas` orbit is a finite union of arithmetic progressions (`PadicAtlas.isFiniteUnionArithProg_returnTime`).

**Main definitions**

- `PaperLib.EtaleDML.PadicAtlas`: finite $p$-adic smooth étale atlas data over `ℤ_[p]`.
- `PaperLib.EtaleDML.PadicAtlas.step`: deterministic transition map on valid atlas states.

**Main results**

- `PaperLib.EtaleDML.PadicAtlas.isFiniteUnionArithProg_returnTime`: return-time sets of polynomial vanishing along any `PadicAtlas` orbit are finite unions of arithmetic progressions.

**Literature-linked results**

- *theorem, close match* — Pure p-adic smooth etale atlas dynamics: proved theorems in `PaperLib.AlgebraicGeometry.Morphisms.EtaleDML.PadicAtlas`. (4 declarations; Bell, Ghioca & Tucker 2010)

**Sources**: [Bell, Ghioca & Tucker 2016](https://doi.org/10.1090/surv/210), *The Dynamical Mordell–Lang Conjecture*; [Bell, Ghioca & Tucker 2010](https://doi.org/10.1353/ajm.2010.a404144), *The dynamical Mordell-Lang problem for étale maps*


### $p$-Adic Smooth Atlas Lifting and Étale Dynamical Mordell–Lang over `ℂ`

`PaperLib.AlgebraicGeometry.Morphisms.EtaleDML.SmoothAtlas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/EtaleDML/SmoothAtlas.lean) · 2 public theorems · 6 definitions · 831 lines

This module lifts the finite complex smooth étale atlas (`SmoothChart.lean`) to a `PadicAtlas` (`PadicAtlas.lean`) via the ring-level Cassels $p$-adic embedding (`CasselsEmbedding.lean`), establishes exact orbit correspondence on the localized Cassels subring, and combines this with the Noetherian smooth reduction (`SmoothReduction.lean`) to prove the Bell–Ghioca–Tucker étale Dynamical Mordell–Lang theorem over `ℂ` under standard Lean axioms.

**Main results**

- `PaperLib.EtaleDML.hasDMLProperty_of_etale_smooth`: every étale `ℂ`-endomorphism of a smooth finite-type `ℂ`-scheme satisfies `HasDMLProperty ℂ`.
- `PaperLib.EtaleDML.hasDMLProperty_of_etale_complex`: every étale `ℂ`-endomorphism of any finite-type `ℂ`-scheme satisfies `HasDMLProperty ℂ`.

**Literature-linked results**

- *theorem, close match* — p-adic atlas lifting and Bell-Ghioca-Tucker etale DML over C: proved theorems in `PaperLib.AlgebraicGeometry.Morphisms.EtaleDML.SmoothAtlas`. (2 declarations; Bell, Ghioca & Tucker 2010)

**Sources**: [Bell, Ghioca & Tucker 2016](https://doi.org/10.1090/surv/210), *The Dynamical Mordell–Lang Conjecture*; [Bell, Ghioca & Tucker 2010](https://doi.org/10.1353/ajm.2010.a404144), *The dynamical Mordell-Lang problem for étale maps*


### Standard Smooth Charts, Étale Transitions, and Finite Smooth Atlases

`PaperLib.AlgebraicGeometry.Morphisms.EtaleDML.SmoothChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/EtaleDML/SmoothChart.lean) · 20 public theorems · 11 definitions · 1,284 lines

Over any commutative ring (and field `k : Type u` for scheme-level existence and point evaluation), this module develops concrete `Fin`-indexed `SubmersivePresentation` charts on affine opens of smooth `k`-schemes, principal-open polynomial transition formulas with explicit polynomial inverse Jacobians derived from Kähler differentials for arbitrary étale `k`-morphisms `f : X ⟶ Y`, rational-point coordinate evaluation, and finite smooth étale atlases for étale endomorphisms.

**Main definitions**

- `PaperLib.AlgebraicGeometry.implDeriv`: formal implicit partial derivative along a submersive chart.
- `PaperLib.AlgebraicGeometry.jacNumPoly`: numerator of the implicit quotient Jacobian of `P / g ^ m`.
- `PaperLib.AlgebraicGeometry.homogEval`: denominator-cleared evaluation of `Q(P / g ^ m)`.
- `PaperLib.AlgebraicGeometry.chartAlgHom`, `PaperLib.AlgebraicGeometry.chartAlgebra`: canonical `k`-algebra structure on `Γ(X, U)` for an open `U` of a `k`-scheme `X`.
- `PaperLib.AlgebraicGeometry.StandardSmoothChart`: concrete `Fin`-indexed submersive presentation and polynomial inverse `z`-Jacobian on an affine open `U`.
- `PaperLib.AlgebraicGeometry.EtaleTransition`: principal-open polynomial transition data and polynomial inverse Jacobian between standard smooth charts along a `k`-morphism `f : X ⟶ Y`.
- `PaperLib.AlgebraicGeometry.ptEval`: `k`-algebra homomorphism evaluating sections on `U` at a `k`-rational point.
- `PaperLib.EtaleDML.EtaleSmoothAtlas`: complete finite polynomial atlas for a `k`-endomorphism `f : X ⟶ X`.

**Main results**

- `PaperLib.AlgebraicGeometry.aeval_homogEval`, `implDeriv_map`, `jacNumPoly_map`, `homogEval_map`: evaluation and base-change compatibility for implicit derivatives and homogenized evaluation.
- `PaperLib.AlgebraicGeometry.exists_standardSmoothChart`: every point of a smooth `k`-scheme admits an affine open neighborhood carrying a `StandardSmoothChart`.
- `PaperLib.AlgebraicGeometry.exists_etaleTransition`: any nonempty basic open `D(g) ≤ f⁻¹(Uβ)` for an étale `k`-morphism `f : X ⟶ Y` carries complete `EtaleTransition` data.
- `PaperLib.AlgebraicGeometry.ptEval_ne_zero_iff_mem_basicOpen`, `ptEval_transition`, `exists_closed_defining_polys`: basic-open detection, transition compatibility, and finite defining polynomials for closed subsets on affine charts.
- `PaperLib.EtaleDML.exists_etaleSmoothAtlas`: constructs an `EtaleSmoothAtlas` for any smooth quasi-compact `k`-scheme `X` and étale `k`-endomorphism `f : X ⟶ X`.

**Literature-linked results**

- *theorem, close match* — Standard smooth charts, etale transitions, and finite smooth etale atlases over general base rings/fields: proved theorems in `PaperLib.AlgebraicGeometry.Morphisms.EtaleDML.SmoothChart`. (20 declarations; Bell, Ghioca & Tucker 2010)

**Sources**: [Bell, Ghioca & Tucker 2016](https://doi.org/10.1090/surv/210), *The Dynamical Mordell–Lang Conjecture*; [Bell, Ghioca & Tucker 2010](https://doi.org/10.1353/ajm.2010.a404144), *The dynamical Mordell-Lang problem for étale maps*


### Reduction of the Étale Dynamical Mordell–Lang Theorem to Smooth Schemes

`PaperLib.AlgebraicGeometry.Morphisms.EtaleDML.SmoothReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/EtaleDML/SmoothReduction.lean) · 1 public theorems · 0 definitions · 443 lines

This module proves the Noetherian stratification reduction of Bell–Ghioca–Tucker (2010), reducing the Dynamical Mordell–Lang property for an étale endomorphism `f : X ⟶ X` of a finite-type `ℂ`-scheme `X` to the case where `X` is smooth over `ℂ`.

**Main results**

- `PaperLib.EtaleDML.hasDMLProperty_of_smooth_case`: if every étale `ℂ`-endomorphism of a smooth finite-type `ℂ`-scheme satisfies `HasDMLProperty ℂ`, then every étale `ℂ`-endomorphism of a finite-type `ℂ`-scheme satisfies `HasDMLProperty ℂ`.

**Literature-linked results**

- *theorem, close match* — Noetherian reduction of etale DML to smooth finite-type C-schemes: proved theorems in `PaperLib.AlgebraicGeometry.Morphisms.EtaleDML.SmoothReduction`. (1 declaration; Bell, Ghioca & Tucker 2010)

**Sources**: [Bell, Ghioca & Tucker 2016](https://doi.org/10.1090/surv/210), *The Dynamical Mordell–Lang Conjecture*; [Bell, Ghioca & Tucker 2010](https://doi.org/10.1353/ajm.2010.a404144), *The dynamical Mordell-Lang problem for étale maps*


### Relative Fundamental-Group Kernel of a Scheme Morphism

`PaperLib.AlgebraicGeometry.Morphisms.FiniteEtale.RelativePiOne` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/FiniteEtale/RelativePiOne.lean) · 9 public theorems · 3 definitions · 212 lines

This module develops the relative fundamental-group kernel of a morphism of schemes `f : X ⟶ S` at a geometric point `η : Spec (.of Ω) ⟶ X` valued in a separably closed field `Ω`.

**Main definitions**

- `PaperLib.AlgebraicGeometry.FiniteEtale.relativePiOneKer`: the relative fundamental-group kernel `ker (mapAutFiber f : Aut (fiber η) →ₜ* Aut (fiber (η ≫ f)))`.
- `PaperLib.AlgebraicGeometry.FiniteEtale.relativePiOneKer.map`: covariant functoriality of `relativePiOneKer` along `S`-morphisms `g : X ⟶ Y` preserving basepoints.
- `PaperLib.AlgebraicGeometry.FiniteEtale.relativePiOneKer.quotientEquiv`: topological group isomorphism `Aut (fiber η) ⧸ relativePiOneKer f η ≃ₜ* Aut (fiber (η ≫ f))` when `mapAutFiber f` is surjective.

**Main results**

- `PaperLib.AlgebraicGeometry.FiniteEtale.relativePiOneKer_def`, `PaperLib.AlgebraicGeometry.FiniteEtale.mem_relativePiOneKer_iff`, `PaperLib.AlgebraicGeometry.FiniteEtale.mapAutFiber_eq_one_iff_mem_relativePiOneKer`: definitional unfolding and membership characterizations for `relativePiOneKer`.
- `PaperLib.AlgebraicGeometry.FiniteEtale.isClosed_relativePiOneKer`, `PaperLib.AlgebraicGeometry.FiniteEtale.instNormalRelativePiOneKer`: closedness and normality of `relativePiOneKer f η` in `Aut (fiber η)`.
- `PaperLib.AlgebraicGeometry.FiniteEtale.relativePiOneKer.map_coe_apply`, `PaperLib.AlgebraicGeometry.FiniteEtale.relativePiOneKer.map_id`, `PaperLib.AlgebraicGeometry.FiniteEtale.relativePiOneKer.map_comp`: evaluation, identity, and composition laws for `relativePiOneKer.map`.
- `PaperLib.AlgebraicGeometry.FiniteEtale.relativePiOneKer.quotientEquiv_mk`: evaluation of `relativePiOneKer.quotientEquiv` on cosets.
- `PaperLib.AlgebraicGeometry.FiniteEtale.surjective_mapAutFiber_iff_forall_openNormalSubgroup`: profinite finite-quotient surjectivity criterion for `mapAutFiber f h`.

**Literature-linked results**

- *theorem, close match* — Proves membership, closedness, normality, functoriality, coset evaluation of the quotient isomorphism, and the open-normal-subgroup surjectivity criterion for `mapAutFiber`. (10 declarations; Grothendieck & Raynaud 1971; Szamuely 2009)

**Sources**: [Grothendieck & Raynaud 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Szamuely 2009](https://doi.org/10.1017/cbo9780511627064), *Galois Groups and Fundamental Groups*


### Frobenius Covers of Schemes and Kollár's Purely Inseparable Factorization

`PaperLib.AlgebraicGeometry.Morphisms.FrobeniusCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/FrobeniusCover.lean) · 62 public theorems · 3 definitions · 985 lines

This module develops Frobenius covers (finite universal homeomorphisms) of schemes, bridges them to `TauCeti`'s universal homeomorphisms, absolute/relative Frobenius morphisms, and normal schemes, and proves Kollár's purely inseparable factorization theorem at the algebraic and scheme levels:

1. **Finite universal homeomorphisms (`AlgebraicGeometry.IsFrobCover`)**: defines `IsFrobCover`, bridges to `TauCeti.AlgebraicGeometry.IsUniversalHomeomorphism`, proves equivalences via locally-of-finite-type universal homeomorphisms, Zariski's Main Theorem (`IsProper` and `LocallyQuasiFinite`), and radiciality (`tfae_isFrobCover`), and establishes permanence under composition, pullbacks, Zariski target covers, and postcomposition (`@UniversallyInjective` and `@IsFrobCover`).
2. **Frobenius bridges**: shows `X.frobenius`, `X.iterateFrobenius` (over a perfect base ring), `π.relativeFrobenius`, `π.iterateRelativeFrobenius` (for locally-of-finite-type `π`), and `Spec.map` of `iterateFrobenius` on perfect rings and `Polynomial R` are Frobenius covers.
3. **Kollár's purely inseparable factorization**: defines `Subalgebra.ofIterateFrobeniusMemRange` and `RingHom.frobeniusFactor` at `[CommSemiring]` and `[ExpChar A q]` generality, proves `IsIntegrallyClosed.exists_frobeniusFactor_of_isPurelyInseparable`, and deduces unique iterated-Frobenius factorizations for affine `IsFrobCover`s of normal integral schemes (`[IsIntegrallyClosed A]` and `[TauCeti.AlgebraicGeometry.IsNormalScheme (Spec (.of A))]`), connecting to `(Spec (.of B)).iterateFrobenius` in prime characteristic `p`.
4. **Nontrivial witnesses**: positive non-identity, non-isomorphism `IsFrobCover` on `Spec (.of (Polynomial (ZMod p)))`, and `[Nontrivial]` negative witnesses `Spec (R[X]) ⟶ Spec R`, `Spec (K × K) ⟶ Spec K`, and `Spec R ⟶ Spec (R × R)`.

**Main declarations**

- `AlgebraicGeometry.IsFrobCover`, `AlgebraicGeometry.isFrobCover_iff`, `AlgebraicGeometry.isFrobCover_eq`, `AlgebraicGeometry.IsFrobCover.isUniversalHomeomorphism`, `AlgebraicGeometry.isFrobCover_iff_isFinite_and_isUniversalHomeomorphism`, `AlgebraicGeometry.isFrobCover_iff_locallyOfFiniteType_and_isUniversalHomeomorphism`, `AlgebraicGeometry.isFrobCover_iff_isProper_locallyQuasiFinite_surjective_universallyInjective`, `AlgebraicGeometry.tfae_isFrobCover`
- `AlgebraicGeometry.Scheme.isFrobCover_frobenius`, `AlgebraicGeometry.Scheme.isFrobCover_iterateFrobenius`, `AlgebraicGeometry.Scheme.Hom.isFrobCover_relativeFrobenius`, `AlgebraicGeometry.Scheme.Hom.isFrobCover_iterateRelativeFrobenius`, `AlgebraicGeometry.instIsFrobCoverSpecMapIterateFrobeniusPolynomial`
- `Subalgebra.ofIterateFrobeniusMemRange`, `RingHom.frobeniusFactor`, `IsIntegrallyClosed.exists_frobeniusFactor_of_isPurelyInseparable`, `AlgebraicGeometry.IsFrobCover.exists_SpecMap_frobeniusFactor_of_isIntegrallyClosed`, `AlgebraicGeometry.IsFrobCover.exists_SpecMap_frobeniusFactor_of_isNormalScheme`, `AlgebraicGeometry.IsFrobCover.exists_iterateFrobenius_factor_of_isNormalScheme`
- `AlgebraicGeometry.isFrobCover_SpecMap_iterateFrobenius_polynomial_zmod`, `AlgebraicGeometry.SpecMap_iterateFrobenius_polynomial_zmod_ne_id`, `AlgebraicGeometry.not_isFrobCover_SpecMap_polynomial_C`, `AlgebraicGeometry.not_isFrobCover_SpecMap_algebraMap_prod`

**Literature-linked results**

- *theorem, exact match* — Finite universal homeomorphisms IsFrobCover, TFAE characterizations via properness/radiciality/local quasi-finiteness, Frobenius covers, and Kollár's purely inseparable factorization. (62 declarations; Kollar 1997; Grothendieck & Dieudonné 1967; Görtz & Wedhorn 2020)

**Sources**: [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Kollar 1997](https://doi.org/10.2307/2951823), *Quotient Spaces Modulo Algebraic Groups*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Quatrième partie*


### Generic Isomorphism of Injective Dominant Morphisms in Characteristic Zero

`PaperLib.AlgebraicGeometry.Morphisms.InjectiveDominant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/InjectiveDominant.lean) · 9 public theorems · 4 definitions · 1,118 lines

Over an algebraically closed field `K` of characteristic zero, any dominant `K`-morphism `f : X ⟶ Y` between algebraic varieties over `K` that is injective on closed points restricts to an isomorphism `f ∣_ U : (f ⁻¹ᵁ U).toScheme ⟶ U` over a dense open subscheme `U ⊆ Y`. We establish the closed-point Chevalley bridge in arbitrary characteristic, prove the affine and global generic isomorphism theorems in characteristic zero, and construct non-degenerate characteristic-zero and characteristic-two witnesses.

**Main definitions**

- `AlgebraicGeometry.Scheme.Hom.specLocalizationAwayXHom`: canonical open immersion `Spec (Localization.Away X) ⟶ Spec K[X]` over `K = AlgebraicClosure ℚ`.
- `AlgebraicGeometry.Scheme.Hom.specRelativeFrobeniusPolyZModTwo`: `K`-linear relative Frobenius endomorphism `X ↦ X²` on the affine line over `K = AlgebraicClosure (ZMod 2)`.

**Main results**

- `AlgebraicGeometry.Scheme.Hom.isClosed_image_closedPoint`, `AlgebraicGeometry.Scheme.Hom.image_inter_closedPoints_of_isConstructible`: closed-point Chevalley bridge over an arbitrary algebraically closed field.
- `AlgebraicGeometry.Scheme.Hom.exists_basicOpen_isIso_specMap_of_injOn_closedPoints`, `AlgebraicGeometry.Scheme.Hom.exists_dense_isIso_morphismRestrict_of_injOn_closedPoints`: affine and global generic isomorphism theorems in characteristic zero.
- `AlgebraicGeometry.Scheme.Hom.specLocalizationAwayXHom_def`, `AlgebraicGeometry.Scheme.Hom.not_isIso_specLocalizationAwayXHom`, `AlgebraicGeometry.Scheme.Hom.injOn_closedPoints_and_exists_dense_isIso_specLocalizationAwayXHom`: characteristic-zero witness separating generic isomorphism from global isomorphism.
- `AlgebraicGeometry.Scheme.Hom.specRelativeFrobeniusPolyZModTwo_def`, `AlgebraicGeometry.Scheme.Hom.isDominant_and_injOn_closedPoints_specRelativeFrobeniusPolyZModTwo`: characteristic-two relative Frobenius sharpness witness showing `[CharZero K]` is necessary.

**Literature-linked results**

- *theorem, exact match* — Generic isomorphism over a dense open subscheme for dominant morphisms between varieties in characteristic 0 that are injective on closed points, plus characteristic-2 Frobenius sharpness witness. (9 declarations; Humphreys 1975; Borel 1991; Hartshorne 1977)

**Sources**: [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Local Closed Immersion Criterion for Proper Morphisms via Fibers

`PaperLib.AlgebraicGeometry.Morphisms.LinearFiberImmersion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/LinearFiberImmersion.lean) · 21 public theorems · 4 definitions · 965 lines

For a proper morphism of schemes `f : X ⟶ Y` and a point `p : Y`, this module proves that `f` restricts to a closed immersion over an open neighborhood of `p` if and only if the scheme-theoretic fiber morphism `f.fiberToSpecResidueField p : f.fiber p ⟶ Spec (Y.residueField p)` is a closed immersion—equivalently, `f.fiber p` is empty or `f.fiberToSpecResidueField p` is an isomorphism. The same criterion holds at any field-valued point `pHom : Spec (.of k) ⟶ Y` (and in particular at any `k`-rational point of a `k`-scheme `Y`), generalizing the Artin–Tate–Van den Bergh 0-dimensional linear-fiber immersion criterion to arbitrary schemes.

**Main declarations**

- `AlgebraicGeometry.isEmpty_fiber_iff_not_mem_range`, `AlgebraicGeometry.exists_isClosedImmersion_morphismRestrict_of_not_mem_range`, `AlgebraicGeometry.exists_isClosedImmersion_morphismRestrict_of_isEmpty_fiber`
- `AlgebraicGeometry.exists_surjective_awayMap_of_surjective_tensorResidueField`, `AlgebraicGeometry.isClosedImmersion_SpecMap_iff`, `AlgebraicGeometry.isClosedImmersion_to_spec_field_iff`
- `AlgebraicGeometry.isClosedImmersion_fiberToSpecResidueField_of_morphismRestrict`, `exists_isClosedImmersion_morphismRestrict_iff_isClosedImmersion_fiberToSpecResidueField`, `AlgebraicGeometry.exists_isClosedImmersion_morphismRestrict_iff_isEmpty_or_isIso_fiber`, `AlgebraicGeometry.exists_isClosedImmersion_morphismRestrict_of_isIso_fiberToSpecResidueField`, `AlgebraicGeometry.exists_isClosedImmersion_morphismRestrict_iff_of_specField`, `AlgebraicGeometry.exists_isClosedImmersion_morphismRestrict_of_specField`
- `AlgebraicGeometry.evalZeroSpecHom`, `AlgebraicGeometry.evalZeroSpecHom_def`, `AlgebraicGeometry.evalZeroSpecHom_apply`, `AlgebraicGeometry.nontrivial_evalZeroSpecHom_fiber_witness`, `AlgebraicGeometry.dualNumbersRatHom`, `AlgebraicGeometry.dualNumbersRatHom_def`, `AlgebraicGeometry.dualNumbersRatHom_apply`, `AlgebraicGeometry.dualNumbersRatHom_sharpness_witness`, `AlgebraicGeometry.sqrtTwoFieldRatHom`, `AlgebraicGeometry.sqrtTwoFieldRatHom_def`, `AlgebraicGeometry.sqrtTwoFieldRatHom_apply`, `AlgebraicGeometry.sqrtTwoFieldRatHom_sharpness_witness`

**Literature-linked results**

- *theorem, exact match* — Local closed-immersion criterion for proper morphisms: f restricts to a closed immersion over a neighborhood of p iff the scheme-theoretic fiber f⁻¹(p) → Spec κ(p) is a closed immersion. (21 declarations; Grothendieck 1961; Grothendieck & Dieudonné 1967; Hartshorne 1977; Görtz & Wedhorn 2020)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02684890), *Éléments de géométrie algébrique : III. Étude cohomologique des faisceaux cohérents, Première partie*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Quatrième partie*


### Zariski-Locally Split Morphisms and Kernel-Pair Coequalizer Descent

`PaperLib.AlgebraicGeometry.Morphisms.LocalSection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/LocalSection.lean) · 54 public theorems · 12 definitions · 852 lines

Building on `PaperLib.AlgebraicGeometry.Morphisms.IsLocallySplit` from `PaperLib.AlgebraicGeometry.Morphisms.OpenSection`, under standard Lean axioms this module (in namespace `PaperLib.AlgebraicGeometry.Morphisms`) establishes the topological, categorical, and descent properties of Zariski-locally split morphisms of schemes `p : Y ⟶ X`.

**Main definitions**

- `PaperLib.AlgebraicGeometry.Morphisms.IsKernelPairInvariant`: kernel-pair invariance `pullback.fst p p ≫ g = pullback.snd p p ≫ g` of `g : Y ⟶ Z` along `p : Y ⟶ X`.
- `PaperLib.AlgebraicGeometry.Morphisms.openCoverOfIsLocallySplit`: canonical Zariski open cover of `X` indexed by points `x : X` over which `p : Y ⟶ X` admits local sections.
- `PaperLib.AlgebraicGeometry.Morphisms.descOfIsLocallySplit`: unique descent `X ⟶ Z` of a kernel-pair invariant morphism `g : Y ⟶ Z` along a Zariski-locally split morphism `p : Y ⟶ X`.
- `PaperLib.AlgebraicGeometry.Morphisms.isColimitCoforkOfIsLocallySplit`: colimit cofork structure witnessing that `p : Y ⟶ X` is the coequalizer of its kernel pair.
- `PaperLib.AlgebraicGeometry.Morphisms.descEquivariantOfIsLocallySplit` and `PaperLib.AlgebraicGeometry.Morphisms.isoEquivariantOfIsLocallySplit`: equivariant morphism and isomorphism descent along Zariski-locally split morphisms.

**Main results**

- `PaperLib.AlgebraicGeometry.Morphisms.surjective_of_isLocallySplit`, `PaperLib.AlgebraicGeometry.Morphisms.universally_surjective_of_isLocallySplit`, `PaperLib.AlgebraicGeometry.Morphisms.isQuotientMap_of_isLocallySplit`, `PaperLib.AlgebraicGeometry.Morphisms.universally_isQuotientMap_of_isLocallySplit`, `PaperLib.AlgebraicGeometry.Morphisms.hom_ext_of_isLocallySplit`, `PaperLib.AlgebraicGeometry.Morphisms.epi_of_isLocallySplit`, and `PaperLib.AlgebraicGeometry.Morphisms.isReduced_target_of_isLocallySplit`: universal surjectivity, universal topological quotient-map property, epimorphism cancellation, and reducedness descent.
- `PaperLib.AlgebraicGeometry.Morphisms.comp_descOfIsLocallySplit`, `PaperLib.AlgebraicGeometry.Morphisms.existsUnique_comp_eq_of_isLocallySplit`, `PaperLib.AlgebraicGeometry.Morphisms.isRegularEpi_of_isLocallySplit`, `PaperLib.AlgebraicGeometry.Morphisms.effectiveEpi_of_isLocallySplit`, and `PaperLib.AlgebraicGeometry.Morphisms.coe_base_descOfIsLocallySplit_eq_quotientLift`: unique coequalizer descent into arbitrary target schemes `Z`, regular/effective epimorphism structure, and topological quotient-map compatibility.
- `PaperLib.AlgebraicGeometry.Morphisms.comp_descEquivariantOfIsLocallySplit`, `PaperLib.AlgebraicGeometry.Morphisms.descEquivariantOfIsLocallySplit_comp`, `PaperLib.AlgebraicGeometry.Morphisms.isIso_descEquivariantOfIsLocallySplit`, `PaperLib.AlgebraicGeometry.Morphisms.isKernelPairInvariant_of_fromSpecResidueField_eq`, and `PaperLib.AlgebraicGeometry.Morphisms.isKernelPairInvariant_of_apply_eq_of_isLocallySplit`: equivariant morphism and isomorphism descent and reduced-source fiber-constancy criteria.
- `PaperLib.AlgebraicGeometry.Morphisms.isLocallySplit_Spec_algebraMap_polynomial_rat`, `PaperLib.AlgebraicGeometry.Morphisms.isKernelPairInvariant_shiftBasePolyRatEnd`, `PaperLib.AlgebraicGeometry.Morphisms.not_isKernelPairInvariant_shearPolyRatEnd`, `PaperLib.AlgebraicGeometry.Morphisms.isRegularEpi_Spec_algebraMap_int_away_two_prod_three`, `PaperLib.AlgebraicGeometry.Morphisms.effectiveEpi_Spec_algebraMap_int_away_two_prod_three`, and `PaperLib.AlgebraicGeometry.Morphisms.not_isSplitEpi_Spec_algebraMap_int_away_two_prod_three`: explicit positive and negative separation examples over `Spec (ℚ[X])` and `Spec ℤ`.

**Sources**: Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Global Miracle Flatness, Closed-Point Quasi-Finiteness, and Proper Finite Flat Morphisms

`PaperLib.AlgebraicGeometry.Morphisms.MiracleFlatness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/MiracleFlatness.lean) · 14 public theorems · 0 definitions · 506 lines

This module develops global scheme-theoretic miracle flatness in arbitrary dimension, closed-point and rational-point fiber criteria for local quasi-finiteness, and the combined dominance, surjectivity, finiteness, and flatness theorem for proper morphisms of equal dimension with finite fibers (Stacks Project 00R4; Hartshorne III, Exercise 9.3(a)).

**Main declarations**

- `AlgebraicGeometry.Scheme.Hom.flat_of_isCohenMacaulay_of_locallyQuasiFinite`: global scheme-theoretic miracle flatness in arbitrary dimension for a dominant locally quasi-finite morphism locally of finite type from a Cohen–Macaulay integral scheme to a regular integral scheme.
- `AlgebraicGeometry.Scheme.Hom.flat_of_isCohenMacaulay_of_locallyQuasiFinite_of_stalks`: stalkwise variant taking `[IsLocallyNoetherian Y]` and `[∀ y : Y, IsRegularLocalRing (Y.presheaf.stalk y)]`.
- `AlgebraicGeometry.locallyQuasiFinite_of_finite_preimage_singleton`: a morphism locally of finite type with finite topological fibers is locally quasi-finite.
- `AlgebraicGeometry.locallyQuasiFinite_of_finite_preimage_closedPoints`: a morphism locally of finite type into a Jacobson scheme whose fibers over closed points are finite is locally quasi-finite.
- `AlgebraicGeometry.locallyQuasiFinite_of_finite_preimage_closedPoints_over_field`: specialization over a field `K`, assuming `Y` is locally of finite type over `Spec K`.
- `AlgebraicGeometry.locallyQuasiFinite_of_finite_preimage_ratPoints`: over an algebraically closed field `K`, a morphism `f : X ⟶ Y` locally of finite type into a locally finite-type `K`-scheme whose fibers over all `K`-rational points of `Y` are finite is locally quasi-finite.
- `AlgebraicGeometry.Scheme.Hom.isDominant_and_surjective_of_isProper_of_locallyQuasiFinite`: a proper locally quasi-finite morphism between integral schemes of equal finite topological Krull dimension is dominant and surjective.
- `AlgebraicGeometry.Scheme.Hom.isFinite_and_flat_of_isProper_of_finite_fibers`: a proper morphism between integral schemes of equal finite Krull dimension, with Cohen–Macaulay source, regular target, and finite fibers, is finite, flat, and surjective.
- `AlgebraicGeometry.Scheme.Hom.isFinite_and_flat_of_isProper_of_finite_closed_fibers`: closed-point fiber version over a Jacobson target.
- `AlgebraicGeometry.Scheme.Hom.isFinite_and_flat_of_isProper_of_finite_closed_fibers_over_field`: closed-point fiber version over a field `K`.
- `AlgebraicGeometry.Scheme.Hom.isFinite_and_flat_of_isProper_of_finite_rat_fibers`: `K`-rational-point fiber version over an algebraically closed field `K`.
- `AlgebraicGeometry.miracleFlatness_quadratic_witness`: positive non-vacuity witness on `Spec ℚ[X] ⟶ Spec ℚ[X]` (`X ↦ X ^ 2`).
- `AlgebraicGeometry.not_isFinite_projectiveLine_toSpec` and `AlgebraicGeometry.not_isFinite_specLocalizationAwayX`: sharpness counterexamples showing that dropping finite fibers (`ℙ¹_ℚ ⟶ Spec ℚ`) or properness (`Spec ℚ[X, X⁻¹] ⟶ Spec ℚ[X]`) destroys finiteness.

**Literature-linked results**

- *theorem, exact match* — Global miracle flatness in arbitrary dimension, closed/rational-point fiber criteria for local quasi-finiteness, and proper equal-dimensional finite-fiber dominance, finiteness, and flatness. (14 declarations; Matsumura 1987; Bruns & Herzog 1998; Grothendieck & Dieudonné 1967; Hartshorne 1977)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Quatrième partie*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Geometrically and Universally Normal Morphisms, Locally Integral Schemes, and Wide Pullbacks

`PaperLib.AlgebraicGeometry.Morphisms.NormalPullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/NormalPullback.lean) · 39 public theorems · 11 definitions · 996 lines

Under standard Lean axioms, this module develops relative normality, local integrality, connected-component (`π₀`) pullback homeomorphisms, and finite wide-pullback (`CategoryTheory.Limits.widePullback`) permanence on `Scheme`, building on `TauCeti.AlgebraicGeometry.IsNormalScheme`:

1. `AlgebraicGeometry.GeometricallyNormal` and `AlgebraicGeometry.UniversallyNormal`: base-change and composition permanence, Zariski locality on source and target, open-immersion and étale inheritance, and `AlgebraicGeometry.GeometricallyIntegral.comp_of_flat_of_universallyOpen`.
2. `AlgebraicGeometry.IsLocallyIntegralScheme` and `AlgebraicGeometry.connectedComponentsPullbackHomeomorph`: Zariski locality, `IsIntegral X ↔ ConnectedSpace X ∧ IsLocallyIntegralScheme X`, locally Noetherian normal local integrality, and binary `π₀` pullback homeomorphisms.
3. Finite `Limits.widePullback` permanence along `WidePullback.base`, `WidePullback.π`, and `widePullbackMap` (with specializations and `connectedComponentsWidePullbackHomeomorph`), together with concrete positive and negative arithmetic witnesses.

**Main definitions**

- `AlgebraicGeometry.GeometricallyNormal`: scheme morphisms whose geometric fibers over all fields are normal schemes.
- `AlgebraicGeometry.UniversallyNormal`: scheme morphisms whose base changes along arbitrary morphisms from normal schemes remain normal.
- `AlgebraicGeometry.IsLocallyIntegralScheme`: reduced schemes locally covered by preirreducible open subschemes.
- `AlgebraicGeometry.connectedComponentsPullbackHomeomorph`: canonical homeomorphism on `ConnectedComponents` induced by binary `pullback.map` of geometrically connected universally open morphisms.
- `AlgebraicGeometry.widePullbackMap` and `AlgebraicGeometry.connectedComponentsWidePullbackHomeomorph`: functorial morphism between finite wide fiber products over a base scheme and its induced `ConnectedComponents` homeomorphism.

**Main results**

- `AlgebraicGeometry.GeometricallyNormal.eq_geometrically`, `AlgebraicGeometry.UniversallyNormal.eq_universally`, `AlgebraicGeometry.instUniversallyNormalOfEtale`, and `AlgebraicGeometry.GeometricallyIntegral.comp_of_flat_of_universallyOpen`.
- `AlgebraicGeometry.isIntegral_iff_connectedSpace_and_isLocallyIntegralScheme`, `AlgebraicGeometry.instIsLocallyIntegralSchemeOfIsNormalScheme`, and `AlgebraicGeometry.geometricallyConnected_pullbackMap`.
- `AlgebraicGeometry.widePullbackMap_mem`, `AlgebraicGeometry.widePullback_base_mem`, `AlgebraicGeometry.widePullback_π_mem_of_ne`, `AlgebraicGeometry.widePullback_π_mem`, and `AlgebraicGeometry.geometricallyNormal_widePullback_base_of_universallyNormal_ne`.

**Sources**: Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Open, Locally Split, Dense Open, and Almost Global Sections of Scheme Morphisms

`PaperLib.AlgebraicGeometry.Morphisms.OpenSection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/OpenSection.lean) · 92 public theorems · 12 definitions · 961 lines

For a morphism of schemes `f : X ⟶ S` and `U : S.Opens`, an open section of `f` on `U` is a morphism `s : U.toScheme ⟶ X` satisfying `s ≫ f = U.ι`. Varying the domain and patching requirements on `U` yields `HasGlobalSection`, `IsLocallySplit`, `HasAlmostGlobalSection`, and `HasDenseOpenSection`. Under standard Lean axioms, this module develops open-section calculus (restriction, pushforward, canonical bijection with global sections of `f ∣_ U`, base-change stability including `IsLocallySplit`, irreducible/cofinite criteria, four-way collapse over one-point/field bases, and the finite-cover biconditional on compact bases), Zariski and separated generic-stalk gluing on integral bases, canonical affine `Spec` retraction bijections into `R` and `Localization.Away`, and arithmetic separation witnesses showing that every implication in the hierarchy is strict.

**Main definitions**

- `PaperLib.AlgebraicGeometry.Morphisms.IsSectionOn`, `PaperLib.AlgebraicGeometry.Morphisms.HasSectionOn`, `PaperLib.AlgebraicGeometry.Morphisms.HasGlobalSection`, `PaperLib.AlgebraicGeometry.Morphisms.HasDenseOpenSection`, `PaperLib.AlgebraicGeometry.Morphisms.HasAlmostGlobalSection`, `PaperLib.AlgebraicGeometry.Morphisms.IsLocallySplit`: open, global, dense-open, almost-global, and Zariski-locally split section predicates on `f : X ⟶ S`.
- `PaperLib.AlgebraicGeometry.Morphisms.sectionOnEquivMorphismRestrict`: canonical bijection between open sections of `f` on `U` and global sections of `f ∣_ U`.
- `PaperLib.AlgebraicGeometry.Morphisms.glueSections`: Zariski gluing of pairwise compatible open morphisms into a global morphism `S ⟶ X`.
- `PaperLib.AlgebraicGeometry.Morphisms.globalSectionSpecAlgebraMapEquivAlgHom`, `PaperLib.AlgebraicGeometry.Morphisms.sectionOnBasicOpenSpecAlgebraMapEquivAlgHom`: canonical affine `Spec` retraction bijections into `R`-algebra homomorphisms into `R` and `Localization.Away r`.

**Main results**

- `PaperLib.AlgebraicGeometry.Morphisms.hasSectionOn_iff_hasGlobalSection_morphismRestrict`, `PaperLib.AlgebraicGeometry.Morphisms.hasSectionOn_iff_isSplitEpi_morphismRestrict`, `PaperLib.AlgebraicGeometry.Morphisms.HasSectionOn.pullback_fst`, `PaperLib.AlgebraicGeometry.Morphisms.HasGlobalSection.pullback_fst`, `PaperLib.AlgebraicGeometry.Morphisms.IsLocallySplit.pullback_fst`: global-section and split-epimorphism characterizations and base-change stability.
- `PaperLib.AlgebraicGeometry.Morphisms.hasDenseOpenSection_iff_exists_nonempty`, `PaperLib.AlgebraicGeometry.Morphisms.hasAlmostGlobalSection_iff_exists_compl_finite`, `PaperLib.AlgebraicGeometry.Morphisms.isLocallySplit_iff_hasGlobalSection_of_subsingleton`, `PaperLib.AlgebraicGeometry.Morphisms.tfae_solvability_of_subsingleton`, `PaperLib.AlgebraicGeometry.Morphisms.isLocallySplit_iff_hasGlobalSection_Spec_field`, `PaperLib.AlgebraicGeometry.Morphisms.tfae_solvability_Spec_field`, `PaperLib.AlgebraicGeometry.Morphisms.isLocallySplit_iff_exists_finset_iSup_eq_top`: topological reductions over irreducible, subsingleton, field, and compact bases.
- `PaperLib.AlgebraicGeometry.Morphisms.existsUnique_section_of_iSup_eq_top`, `PaperLib.AlgebraicGeometry.Morphisms.fromSpecStalk_genericPoint_glueSections`, `PaperLib.AlgebraicGeometry.Morphisms.existsUnique_section_restrict_and_fromSpecStalk_eq`, `PaperLib.AlgebraicGeometry.Morphisms.existsUnique_section_of_fromSpecStalkOfMem_eq`: Zariski and separated generic-stalk gluing on integral bases.
- `PaperLib.AlgebraicGeometry.Morphisms.hasGlobalSection_Spec_algebraMap_iff`, `PaperLib.AlgebraicGeometry.Morphisms.hasSectionOn_basicOpen_Spec_algebraMap_iff`: affine `Spec` section existence criteria.
- `PaperLib.AlgebraicGeometry.Morphisms.hasAlmostGlobalSection_Spec_algebraMap_int_away_two`, `PaperLib.AlgebraicGeometry.Morphisms.not_isLocallySplit_Spec_algebraMap_int_away_two`, `PaperLib.AlgebraicGeometry.Morphisms.isLocallySplit_Spec_algebraMap_int_away_two_prod_three`, `not_hasGlobalSection_Spec_algebraMap_int_away_two_prod_three`, `PaperLib.AlgebraicGeometry.Morphisms.hasDenseOpenSection_Spec_algebraMap_polynomial_int_away_X`, `not_hasAlmostGlobalSection_Spec_algebraMap_polynomial_int_away_X`, `PaperLib.AlgebraicGeometry.Morphisms.not_hasDenseOpenSection_Spec_algebraMap_int_zmod_two`: arithmetic separation witnesses across the solvability hierarchy.

**Literature-linked results**

- *theorem, close match* — Establishes open-section restriction, base-change stability, Zariski gluing on separated integral bases, and arithmetic witnesses separating global, locally split, almost-global, and dense-open sections. (8 declarations; Grothendieck & Dieudonné 1971; Bosch, Lütkebohmert & Raynaud 1990)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*


### Projective Morphisms, Quasi-Projective Compactifications, and Blowup Projectivity

`PaperLib.AlgebraicGeometry.Morphisms.Projective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/Projective.lean) · 21 public theorems · 10 definitions · 823 lines

Building on `PaperLib.AlgebraicGeometry.Morphisms.ProjectiveBundle`, this module proves affine-base equivalences (`Scheme.IsProjectiveOver` and `MvPolynomial` projective space), schematic-closure open-in-projective factorizations and compactifiability of quasi-projective morphisms, projectivity of blowups along finite-type quasi-coherent ideal sheaves, permanence and base-change laws for `IsProjective` and `IsQuasiProjective`, and `[Nontrivial]` field witnesses.

**Main declarations**

- `AlgebraicGeometry.isProjective_iff_exists_proj_symmetricAlgebra`, `AlgebraicGeometry.Scheme.isProjectiveOver_iff_isProjective`, `AlgebraicGeometry.isProjective_iff_exists_proj_mvPolynomial`
- `AlgebraicGeometry.isQuasiProjective_iff_exists_isOpenImmersion_isProjective`, `AlgebraicGeometry.isCompactifiable_of_isQuasiProjective`, `AlgebraicGeometry.isSeparated_of_isQuasiProjective`
- `AlgebraicGeometry.Scheme.IdealSheafData.blowupToProjectiveBundle`, `AlgebraicGeometry.Scheme.IdealSheafData.isProjective_blowupToBase`, `AlgebraicGeometry.Scheme.IdealSheafData.isProjective_blowupToBase_of_fg`, `AlgebraicGeometry.Scheme.IdealSheafData.isProjective_blowupToBase_of_isLocallyNoetherian`, `AlgebraicGeometry.Scheme.IdealSheafData.isIso_blowupToBase_top`
- `AlgebraicGeometry.IsProjective.pullback_snd_of_isOpenImmersion`, `AlgebraicGeometry.IsProjective.pullback_snd_spec_algebraMap`, `AlgebraicGeometry.IsQuasiProjective.pullback_snd_of_isOpenImmersion`, `AlgebraicGeometry.IsQuasiProjective.pullback_snd_spec_algebraMap`

**Literature-linked results**

- *theorem, exact match* — Affine-base equivalences for projective morphisms, schematic-closure compactifications of quasi-projective morphisms, Rees-algebra degree-1 generation, and projectivity of blowups. (21 declarations; Grothendieck 1961; Hartshorne 1977; Görtz & Wedhorn 2020; Bosch 2022)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Bosch 2022](https://doi.org/10.1007/978-1-4471-7523-0), *Algebraic Geometry and Commutative Algebra*


### Relative Projective Bundles and Projective Morphism Classes

`PaperLib.AlgebraicGeometry.Morphisms.ProjectiveBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/ProjectiveBundle.lean) · 17 public theorems · 17 definitions · 610 lines

Over an arbitrary base scheme `S`, this module defines the relative projective bundle `S.projectiveBundle E := Proj_S(Sym_{𝒪_S}(E))` associated to a quasi-coherent `𝒪_S`-module `E`, constructs its twisting sheaves, affine-open charts, contravariant functoriality along module epimorphisms, and affine-base comparison isomorphisms over `Spec (.of R)`, introduces the classes `AlgebraicGeometry.IsProjective` and `AlgebraicGeometry.IsQuasiProjective` of projective and quasi-projective morphisms of schemes, and proves properness of finite-type projective bundles and projective morphisms.

**Main declarations**

- `AlgebraicGeometry.Scheme.projectiveBundle`, `AlgebraicGeometry.Scheme.projectiveBundleToBase`, `AlgebraicGeometry.Scheme.projectiveBundleTwistingSheaf`, `AlgebraicGeometry.Scheme.projectiveBundleChart`
- `AlgebraicGeometry.Scheme.projectiveBundleMapOfEpi`, `AlgebraicGeometry.Scheme.projectiveBundleCongr`, `AlgebraicGeometry.Scheme.projectiveBundleSpecIso`, `AlgebraicGeometry.Scheme.projectiveBundleSpecModuleIso`
- `AlgebraicGeometry.IsProjective`, `AlgebraicGeometry.isProjective_iff`, `AlgebraicGeometry.IsQuasiProjective`, `AlgebraicGeometry.isQuasiProjective_iff`
- `AlgebraicGeometry.Scheme.isSeparated_projectiveBundleToBase`, `AlgebraicGeometry.Scheme.isProper_projectiveBundleToBase`, `AlgebraicGeometry.Scheme.isProjective_projectiveBundleToBase`, `AlgebraicGeometry.isProper_of_isProjective`, `AlgebraicGeometry.isQuasiProjective_of_isProjective`

**Literature-linked results**

- *theorem, exact match* — Relative projective bundle Proj_S(Sym_{𝒪_S}(E)) over an arbitrary base scheme S, affine charts, contravariant functoriality along epimorphisms, and IsProjective / IsQuasiProjective definitions. (17 declarations; Grothendieck 1961; Hartshorne 1977; Görtz & Wedhorn 2020)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


### Proper Propagation of Syntomicity over Dimension-One Local Domains

`PaperLib.AlgebraicGeometry.Morphisms.ProperSyntomic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/ProperSyntomic.lean) · 4 public theorems · 0 definitions · 338 lines

Over a local integral domain `R` of Krull dimension at most one (in particular, any discrete valuation ring), this module proves that a proper, flat morphism `π : 𝒳 ⟶ Spec R` locally of finite presentation is syntomic of relative dimension `d` whenever its special fiber is syntomic of relative dimension `d` and the generic fiber has Krull dimension at most `d` on affine charts covering the special fiber.

**Main results**

- `PaperLib.AlgebraicGeometry.Morphisms.syntomicOfRelativeDimension_open_of_away`
- `syntomicOfRelativeDimension_of_isProper_of_specialFiber_of_affineCover`
- `syntomicOfRelativeDimension_of_isProper_of_specialFiber_of_isDiscreteValuationRing`
- `syntomicOfRelativeDimension_of_isProper_of_specialFiber_of_affineOpen`

**Sources**: [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*


### Global Radicial–Separable Factorization and Uniqueness Over Normal Schemes

`PaperLib.AlgebraicGeometry.Morphisms.RadicialFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/RadicialFactorization.lean) · 14 public theorems · 3 definitions · 751 lines

This module establishes the global properties, universal uniqueness, and normal rigidity of the global separable normalization `f.separableNormalization` constructed in `PaperLib.AlgebraicGeometry.Morphisms.SeparableNormalization`:

1. **Global properties and radicial–separable factorization**: proves integrality, dominance, and surjectivity of `f.fromSeparableNormalization`, integrality of `f.separableNormalization`, universal homeomorphism and separability for integral dominant morphisms, normality inheritance (`TauCeti.AlgebraicGeometry.IsNormalScheme`), and the global `IsFrobCover`–separable factorization for finite dominant morphisms over locally Noetherian bases (`exists_isFrobCover_isSeparableMorphism_factorization`).
2. **Universal property and uniqueness over normal schemes**: proves the factorization identities `toSeparableNormalization_separableNormalizationDesc` and `separableNormalizationDesc_fromSeparableNormalization`, uniqueness over $Y$ (`separableNormalizationDesc_unique`, `existsUnique_separableNormalizationDesc`), and scheme isomorphism over normal intermediate schemes (`isIso_separableNormalizationDesc`, `separableNormalizationIso`).
3. **Nontrivial characteristic-$2$ witness**: verifies on $\mathrm{Spec}(\mathbb{F}_2[T])$ that the Frobenius endomorphism $T \mapsto T^2$ has nontrivial normal separable normalization with non-isomorphism `IsFrobCover` first factor and isomorphism second factor (`frobenius_polynomial_zmod_two_separableNormalization`).

**Main declarations**

- `AlgebraicGeometry.Scheme.Hom.instIsIntegralHomFromSeparableNormalization`, `AlgebraicGeometry.Scheme.Hom.instIsIntegralSeparableNormalization`, `AlgebraicGeometry.Scheme.Hom.isUniversalHomeomorphism_toSeparableNormalization`, `AlgebraicGeometry.Scheme.Hom.isSeparableMorphism_fromSeparableNormalization`, `AlgebraicGeometry.Scheme.Hom.isNormalScheme_separableNormalization`, `AlgebraicGeometry.Scheme.Hom.isFrobCover_toSeparableNormalization`, `AlgebraicGeometry.Scheme.Hom.isFinite_fromSeparableNormalization`, `AlgebraicGeometry.Scheme.Hom.exists_isFrobCover_isSeparableMorphism_factorization`
- `AlgebraicGeometry.Scheme.Hom.toSeparableNormalization_separableNormalizationDesc`, `AlgebraicGeometry.Scheme.Hom.separableNormalizationDesc_fromSeparableNormalization`, `AlgebraicGeometry.Scheme.Hom.separableNormalization_hom_ext`, `AlgebraicGeometry.Scheme.Hom.separableNormalizationDesc_unique`, `AlgebraicGeometry.Scheme.Hom.existsUnique_separableNormalizationDesc`, `AlgebraicGeometry.Scheme.Hom.isIso_separableNormalizationDesc`, `AlgebraicGeometry.Scheme.Hom.separableNormalizationIso`
- `AlgebraicGeometry.Scheme.Hom.frobenius_polynomial_zmod_two_separableNormalization`

**Literature-linked results**

- *theorem, exact match* — Global radicial–separable factorization through the separable normalization, universal property, uniqueness up to unique isomorphism, and rigidity over normal schemes. (14 declarations; Kollar 1997; Grothendieck & Dieudonné 1967; Görtz & Wedhorn 2020)

**Sources**: [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Kollar 1997](https://doi.org/10.2307/2951823), *Quotient Spaces Modulo Algebraic Groups*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Quatrième partie*


### Relative Graph Morphisms and Pullback Immersion Inheritance

`PaperLib.AlgebraicGeometry.Morphisms.RelativeGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/RelativeGraph.lean) · 15 public theorems · 2 definitions · 285 lines

For composable morphisms of schemes `f : X ⟶ Y` and `g : Y ⟶ Z`, the relative graph morphism `f.graphOver g : X ⟶ pullback (f ≫ g) g` is the unique pullback lift with projections `𝟙 X` and `f`, exhibiting `f` as a split-monomorphic immersion followed by `pullback.snd (f ≫ g) g` and arising as the base change of `pullback.diagonal g` along `f ×_Z 𝟙 Y`. We bridge `f.graphOver g` to `TauCeti.AlgebraicGeometry.graphSection`, establish unconditional split-monomorphism and immersion structure together with quasi-compact, closed-immersion, separated, proper, and open-immersion inheritance from `g`, witness non-vacuity on `Spec ℤ`, and prove sharpness of `[LocallyOfFiniteType g]` in `instIsOpenImmersionGraphOver` via `ℕ → ZMod 2` over `ZMod 2`.

**Main declarations**

- `AlgebraicGeometry.Scheme.Hom.graphOver`, `AlgebraicGeometry.Scheme.Hom.graphOver_eq_graphSection`, `AlgebraicGeometry.Scheme.Hom.eq_graphOver_iff`, `AlgebraicGeometry.Scheme.Hom.graphOver_id_left`.
- `AlgebraicGeometry.Scheme.Hom.isPullback_graphOver_diagonal`, `AlgebraicGeometry.Scheme.Hom.isPullback_diagonal_graphOver`, `AlgebraicGeometry.Scheme.Hom.instIsSplitMonoGraphOver`, `AlgebraicGeometry.Scheme.Hom.instIsImmersionGraphOver`.
- `AlgebraicGeometry.Scheme.Hom.instQuasiCompactGraphOver`, `AlgebraicGeometry.Scheme.Hom.instIsClosedImmersionGraphOver`, `AlgebraicGeometry.Scheme.Hom.isProper_graphOver`, `AlgebraicGeometry.Scheme.Hom.isOpenImmersion_graphOver_of_diagonal`, `AlgebraicGeometry.Scheme.Hom.instIsOpenImmersionGraphOver`.
- `AlgebraicGeometry.exists_nontrivial_isOpenImmersion_graphOver`, `AlgebraicGeometry.exists_formallyUnramified_not_isOpenImmersion_graphOver`.

**Literature-linked results**

- *theorem, exact match* — Relative graph morphism f.graphOver g as a base change of the diagonal, split monomorphism, separatedness/properness/open-immersion inheritance, and nontrivial witness. (15 declarations; Grothendieck & Dieudonné 1971; Hartshorne 1977; Görtz & Wedhorn 2020)

**Sources**: Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Separable Dominant Morphisms, Separable Integral Intersections, and Affine Factorization

`PaperLib.AlgebraicGeometry.Morphisms.Separable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/Separable.lean) · 45 public theorems · 6 definitions · 888 lines

Separable integral-closure intersections (`separableIntegralSubalgebra`, `separableInterSubalgebra`, `separableInterRestrict`, `isLocalization_separableInterSubalgebra`), generic étaleness (`exists_away_etale_of_isSeparable_fractionRing`), separable dominant morphisms (`AlgebraicGeometry.Scheme.Hom.IsSeparableMorphism`), affine radicial–separable factorization (`AlgebraicGeometry.Scheme.Hom.affine_radicial_separable_factorization`), and $\mathbb{F}_2[T]$ witnesses (`not_isSeparableMorphism_specMap_frobenius_polynomial_zmod_two`).

**Main declarations**

- `separableIntegralSubalgebra`, `separableInterSubalgebra`, `separableInterRestrict`, `isIntegrallyClosed_separableInterSubalgebra`, `isFractionRing_separableInterSubalgebra`, `exists_pow_mem_separableInterSubalgebra`, `bijective_separableInterRestrict_of_isIntegrallyClosed`, `isLocalization_separableInterSubalgebra`, `isLocalization_away_separableInterSubalgebra`, `exists_away_etale_of_isSeparable_fractionRing`
- `AlgebraicGeometry.Scheme.Hom.functionFieldAlgebra`, `AlgebraicGeometry.Scheme.Hom.IsSeparableMorphism`, `AlgebraicGeometry.Scheme.Hom.affine_radicial_separable_factorization`, `AlgebraicGeometry.Scheme.Hom.not_isSeparableMorphism_specMap_frobenius_polynomial_zmod_two`

**Literature-linked results**

- *theorem, exact match* — Separable integral-closure intersections, localization compatibility, generic étaleness, separable dominant morphisms IsSeparableMorphism, and affine radicial–separable factorization. (45 declarations; Grothendieck & Dieudonné 1967; Grothendieck & Raynaud 1971; Matsumura 1987; Görtz & Wedhorn 2020)

**Sources**: [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Quatrième partie*; [Grothendieck & Raynaud 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*


### Global Separable Normalization and Universal Factorization Descent

`PaperLib.AlgebraicGeometry.Morphisms.SeparableNormalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/SeparableNormalization.lean) · 33 public theorems · 13 definitions · 788 lines

This module globalizes the affine separable integral-closure intersection from `PaperLib.AlgebraicGeometry.Morphisms.Separable` across the small affine Zariski site of any integral base scheme, constructing the global separable normalization of a dominant quasi-compact quasi-separated morphism $f : X \to Y$ between integral schemes together with its canonical factorization morphisms and universal descent morphism:

1. **Affine Frobenius-cover bridge**: upgrades `Spec B ⟶ Spec (separableInterSubalgebra A K L B)` to `AlgebraicGeometry.IsFrobCover` (`isFrobCover_specMap_separableInterSubalgebra_val`) and packages the affine Frobenius-cover–separable factorization (`affine_isFrobCover_isSeparableMorphism_factorization`).
2. **Separable normalization presheaf and localization**: defines `f.separableNormalizationSubalgebra U` over every open $U \subseteq Y$, identifies it over nonempty opens with `separableInterSubalgebra`, packages the presheaf `f.separableNormalizationDiagram` and structure morphism `f.separableNormalizationDiagramMap`, and proves principal localization compatibility (`isLocalization_away_separableNormalizationSubalgebra`, `coequifibered_separableNormalizationDiagramMap`).
3. **Global gluing and universal descent**: glues the relative affine spectra into `f.separableNormalization` with canonical morphisms `f.toSeparableNormalization` and `f.fromSeparableNormalization` satisfying `f.toSeparableNormalization ≫ f.fromSeparableNormalization = f`, and constructs the universal factorization descent morphism `f.separableNormalizationDesc`.

**Main declarations**

- `AlgebraicGeometry.Scheme.Hom.isFrobCover_specMap_separableInterSubalgebra_val`, `AlgebraicGeometry.Scheme.Hom.affine_isFrobCover_isSeparableMorphism_factorization`
- `AlgebraicGeometry.Scheme.Hom.genericPoint_mem_preimage`, `AlgebraicGeometry.Scheme.Hom.appAlgebra`, `AlgebraicGeometry.Scheme.Hom.separableNormalizationSubalgebra`, `AlgebraicGeometry.Scheme.Hom.sectionFunctionFieldAlgebra`, `AlgebraicGeometry.Scheme.Hom.separableNormalizationDiagram`, `AlgebraicGeometry.Scheme.Hom.separableNormalizationDiagramMap`, `AlgebraicGeometry.Scheme.Hom.isLocalization_away_separableNormalizationSubalgebra`, `AlgebraicGeometry.Scheme.Hom.coequifibered_separableNormalizationDiagramMap`
- `AlgebraicGeometry.Scheme.Hom.separableNormalizationGlueData`, `AlgebraicGeometry.Scheme.Hom.separableNormalization`, `AlgebraicGeometry.Scheme.Hom.separableNormalizationOpenCover`, `AlgebraicGeometry.Scheme.Hom.separableNormalizationChart`, `AlgebraicGeometry.Scheme.Hom.toSeparableNormalization`, `AlgebraicGeometry.Scheme.Hom.fromSeparableNormalization`, `AlgebraicGeometry.Scheme.Hom.toSeparableNormalization_fromSeparableNormalization`, `AlgebraicGeometry.Scheme.Hom.separableNormalizationDesc`

**Literature-linked results**

- *theorem, exact match* — Globalization of separable integral-closure intersections across the affine Zariski site of an integral base scheme to construct the global separable normalization. (33 declarations; Kollar 1997; Grothendieck 1961; Grothendieck & Dieudonné 1967; Görtz & Wedhorn 2020)

**Sources**: [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Kollar 1997](https://doi.org/10.2307/2951823), *Quotient Spaces Modulo Algebraic Groups*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Quatrième partie*


### Spreading Out Stalk and Generic Points and the Cuspidal Non-Extension Counterexample

`PaperLib.AlgebraicGeometry.Morphisms.SpreadingOut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/SpreadingOut.lean) · 40 public theorems · 5 definitions · 779 lines

Under standard Lean axioms, this module develops spreading out of stalk, generic, and fraction-field points to open, dense-open, and almost-global sections on locally-of-finite-type morphisms, together with the cuspidal cubic counterexample over a non-normal one-dimensional base:

- **Stalk and generic-point spreading out** (`exists_isSectionOn_of_fromSpecStalk`, `hasPointOver_fromSpecStalk_iff_exists_hasSectionOn`, `hasEverywherePointOver_fromSpecStalk_iff_isLocallySplit`, `hasPointOver_genericPoint_iff_hasDenseOpenSection`): Zariski stalks $\mathcal{O}_{S,s}$ are filtered colimits of sections over open neighborhoods of $s$, so when $f : X \to S$ is locally of finite type and $S$ has locally injective germ maps at $s$, any stalk point $\mathrm{Spec}\,\mathcal{O}_{S,s} \to X$ over $S$ spreads out to an open section around $s$.
- **Integral, cofinite-closed, and Dedekind spreading out** (`hasPointOver_Spec_algebraMap_fractionRing_iff_genericPoint`, `hasPointOver_fractionRing_iff_hasAlmostGlobalSection`, `hasAlmostGlobalSection_iff_exists_basicOpen_Spec_dedekindDomain`, `hasCofinitePointOver_fromSpecStalk_of_hasPointOver_fractionRing`): over Dedekind spectra $\mathrm{Spec}\,R$, $K$-rational solvability coincides with almost-global solvability and principal basic-open sections on $D(d)$ ($d \ne 0$), yielding cofinite stalk and residue-field solvability.
- **Cuspidal curve non-extension counterexample** (`cuspidalSqGen`, `cuspidalCubeGen`, `cuspidalOriginPrime`, `cuspidalAwayAlgHom`, `isProper_Spec_algebraMap_cuspidalSubalgebra`, `hasAlmostGlobalSection_Spec_algebraMap_cuspidalSubalgebra`, `not_hasGlobalSection_Spec_algebraMap_cuspidalSubalgebra`): the normalization $\mathrm{Spec}\,\mathbb{Q}[X] \to \mathrm{Spec}\,\mathbb{Q}[X^2, X^3]$ is finite (hence proper) over a one-dimensional non-normal integral base and splits over the dense open $D(X^2)$ with singleton complement $\{\mathfrak{m}_0\}$, yet admits no global section.

**Main definitions**

- All public declarations live in `namespace PaperLib.AlgebraicGeometry.Morphisms`:
- `cuspidalSqGen`, `cuspidalCubeGen`: the degree-$2$ and degree-$3$ generators $X^2, X^3$ of `Polynomial.cuspidalSubalgebra`.
- `cuspidalOriginPrime`: the singular origin maximal prime $\mathfrak{m}_0 = \{p \in \mathbb{Q}[X^2, X^3] \mid p(0) = 0\}$.
- `cuspidalAwayAlgHom`: the explicit retraction $\mathbb{Q}[X] \to \mathbb{Q}[X^2, X^3][1/X^2]$ sending $X \mapsto X^3 / X^2$.

**Main results**

- `HasSectionOn.hasPointOver_fromSpecStalk`, `HasSectionOn.hasPointOver_fromSpecResidueField`, `IsLocallySplit.hasEverywherePointOver_fromSpecStalk`, `IsLocallySplit.hasEverywherePointOver_fromSpecResidueField`, `HasDenseOpenSection.hasPointOver_genericPoint`, `HasAlmostGlobalSection.hasCofinitePointOver_fromSpecStalk`, `HasAlmostGlobalSection.hasCofinitePointOver_fromSpecResidueField`, `hasAlmostGlobalSection_iff_hasDenseOpenSection_of_compl_finite`: open, dense-open, locally split, and almost-global bridges to stalk and residue-field points.
- `exists_isSectionOn_of_fromSpecStalk`, `hasPointOver_fromSpecStalk_iff_exists_hasSectionOn`, `hasEverywherePointOver_fromSpecStalk_iff_isLocallySplit`: stalk spreading out and global stalk-to-Zariski-local equivalence.
- `exists_isSectionOn_dense_of_fromSpecStalk_genericPoint`, `hasPointOver_genericPoint_iff_hasDenseOpenSection`, `hasPointOver_genericPoint_iff_hasAlmostGlobalSection_of_compl_finite`: generic-point spreading out on integral schemes.
- `hasDenseOpenSection_iff_exists_basicOpen_Spec_domain`, `hasPointOver_Spec_algebraMap_fractionRing_iff_genericPoint`, `hasPointOver_fractionRing_iff_hasDenseOpenSection`, `hasPointOver_fractionRing_iff_exists_basicOpen`, `hasAlmostGlobalSection_iff_hasDenseOpenSection_Spec_dedekindDomain`, `hasAlmostGlobalSection_iff_exists_basicOpen_Spec_dedekindDomain`, `hasPointOver_fractionRing_iff_hasAlmostGlobalSection`, `hasCofinitePointOver_fromSpecStalk_of_hasPointOver_fractionRing`, `hasCofinitePointOver_fromSpecResidueField_of_hasPointOver_fractionRing`: domain and Dedekind-spectrum fraction-field spreading out and cofinite local solvability.
- `instModuleFiniteCuspidalSubalgebra`, `zeroLocus_cuspidalSqGen`, `isEmpty_algHom_cuspidalSubalgebra`, `isFinite_Spec_algebraMap_cuspidalSubalgebra`, `isProper_Spec_algebraMap_cuspidalSubalgebra`, `hasSectionOn_basicOpen_Spec_algebraMap_cuspidalSubalgebra`, `hasAlmostGlobalSection_Spec_algebraMap_cuspidalSubalgebra`, `not_hasGlobalSection_Spec_algebraMap_cuspidalSubalgebra`: finiteness, properness, almost-global solvability over $D(X^2)$, and global non-solvability of the cuspidal normalization morphism.

**Literature-linked results**

- *theorem, close match* — Proves spreading out of stalk and generic points for locally finite-type morphisms to open, dense-open, and almost-global sections, together with the cuspidal cubic proper non-normal non-extension counterexample. (8 declarations; Grothendieck & Dieudonné 1966; Poonen 2017)

**Sources**: [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck & Dieudonné 1966](https://doi.org/10.1007/bf02684343), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Troisième partie)*; [Poonen 2017](https://doi.org/10.1090/gsm/186), *Rational Points on Varieties*


### Valuative Square Reindexing, Dominant Valuation Extensions, and Multi-Way Criteria

`PaperLib.AlgebraicGeometry.Morphisms.ValuativeCriteria` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/ValuativeCriteria.lean) · 86 public theorems · 18 definitions · 907 lines

On `ValuativeCommSq f`, we develop square reindexing (`postcomp`, `precomp`, `ofIsPullback`), dominant local valuation-ring extensions (`ValuativeCommSq.Extension`), `HasLiftUpToExtension`, and `ValuativeCriterion.ExistenceUpToExtension`, proving multiplicativity, isomorphism invariance, base-change stability, separated cancellation via `Scheme.Hom.graphOver`, collapse to `ValuativeCriterion.Existence` and universal specialization, extended lift uniqueness, multi-way `List.TFAE` characterizations of `IsSeparated`, `UniversallyClosed`, and `IsProper`, and relative affine-line (`IsProper.SpecMap_iff`) and non-surjective quadratic DVR extension witnesses.

**Main declarations**

- `AlgebraicGeometry.ValuativeCommSq.postcomp`, `AlgebraicGeometry.ValuativeCommSq.precomp`, `AlgebraicGeometry.ValuativeCommSq.ofIsPullback`, `AlgebraicGeometry.ValuativeCommSq.Extension`, `AlgebraicGeometry.ValuativeCommSq.HasLiftUpToExtension`, `AlgebraicGeometry.ValuativeCriterion.ExistenceUpToExtension`.
- `AlgebraicGeometry.ValuativeCriterion.existenceUpToExtension_eq_existence`, `AlgebraicGeometry.ValuativeCriterion.ExistenceUpToExtension.of_comp_of_isSeparated`, `AlgebraicGeometry.ValuativeCommSq.Extension.liftStruct_l_eq_specMap_comp`, `AlgebraicGeometry.ValuativeCommSq.Extension.nonempty_unique_liftStruct`, `AlgebraicGeometry.tfae_isSeparated`, `AlgebraicGeometry.tfae_universallyClosed`, `AlgebraicGeometry.tfae_isProper`.
- `AlgebraicGeometry.specPolynomialπ`, `AlgebraicGeometry.specPolynomialZeroSection`, `AlgebraicGeometry.not_isProper_specPolynomialπ`, `AlgebraicGeometry.polynomialLocValuativeSq`, `AlgebraicGeometry.polynomialLocSqExtension`, `AlgebraicGeometry.not_surjective_mapR_polynomialLocSqExtension`.

**Literature-linked results**

- *theorem, exact match* — Valuative commutative-square reindexing, dominant local valuation-ring extensions, lift existence up to extension, and multi-way permanence/cancellation lemmas. (86 declarations; Grothendieck 1961; Hartshorne 1977; Görtz & Wedhorn 2020; Liu 2002)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*


### Valuation-Ring Stalks and Properness Upgrade of Almost-Global Sections

`PaperLib.AlgebraicGeometry.Morphisms.ValuativeExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Morphisms/ValuativeExtension.lean) · 26 public theorems · 1 definitions · 556 lines

Under standard Lean axioms, this module establishes valuation-ring stalks on Dedekind spectra and upgrades generic, dense-open, and almost-global sections to unique global sections along universally closed separated finite-type (in particular, proper) scheme morphisms over separated integral bases whose local rings are valuation rings:

- **Valuation-ring stalks on Dedekind spectra** (`isDiscreteValuationRing_stalk_Spec_of_ne_bot`, `valuationRing_stalk_Spec_of_isDedekindDomain`): for any Dedekind domain $R$ (including fields) and any prime ideal $\mathfrak{p} \in \mathrm{Spec}\,R$, the stalk $\mathcal{O}_{\mathrm{Spec}\,R,\mathfrak{p}} \cong R_{\mathfrak{p}}$ is a discrete valuation ring when $\mathfrak{p} \ne (0)$ and the fraction field when $\mathfrak{p} = (0)$, hence a valuation ring at every point of $\mathrm{Spec}\,R$.
- **Valuative extension of generic, dense-open, and almost-global sections** (`sectionOfFunctionField`, `existsUnique_section_of_valuationRing_stalk`, `tfae_solvability_of_valuationRing_stalk`, `tfae_almostGlobal_of_valuationRing_stalk`): when $S$ is a separated integral scheme whose stalks $\mathcal{O}_{S,s}$ are valuation rings and $f : X \to S$ is universally closed, locally of finite type, and separated (or proper), every generic point $\varphi : \mathrm{Spec}\,K(S) \to X$ over $S$ extends uniquely to a global section $\sigma : S \to X$ of $f$ (`TauCeti`'s `Scheme.homOfFunctionField`), collapsing global sections, Zariski-local splittings, dense-open sections, and generic points into a four-way equivalence, and including almost-global sections whenever nonempty opens of $S$ have finite complement.
- **Dedekind-domain properness upgrade and arithmetic witnesses** (`tfae_solvability_of_isProper_Spec_dedekindDomain`, `hasGlobalSection_iff_hasAlmostGlobalSection_of_isProper_Spec_dedekindDomain`, `hasGlobalSection_iff_hasPointOver_fractionRing_of_isProper_Spec_dedekindDomain`, `isProper_Spec_algebraMap_int_adjoinRoot_X_sub_one`, `isProper_Spec_algebraMap_int_adjoinRoot_X_sq_sub_two`, `not_hasAlmostGlobalSection_Spec_algebraMap_int_adjoinRoot_X_sq_sub_two`): for any Dedekind domain $R$ with fraction field $K = \mathrm{Frac}(R)$ and any proper morphism $f : X \to \mathrm{Spec}\,R$, global, Zariski-locally split, almost-global, dense-open, and $K$-rational solvability are equivalent, witnessed both positively and negatively by finite (hence proper) affine schemes over the nontrivial base $\mathrm{Spec}\,\mathbb{Z}$.

**Main definitions**

- `PaperLib.AlgebraicGeometry.Morphisms.sectionOfFunctionField`: unique valuative extension of a generic point $\mathrm{Spec}\,K(S) \to X$ over $S$ to a global section $S \to X$.

**Main results**

- All public declarations live in `namespace PaperLib.AlgebraicGeometry.Morphisms`:
- `isDiscreteValuationRing_stalk_Spec_of_ne_bot`, `valuationRing_stalk_Spec_of_isDedekindDomain`: discrete-valuation-ring stalks at nonzero primes and valuation-ring stalks everywhere on $\mathrm{Spec}\,R$ for any Dedekind domain $R$.
- `sectionOfFunctionField_comp`, `fromSpecStalk_genericPoint_sectionOfFunctionField`, `eq_sectionOfFunctionField_iff`, `existsUnique_section_of_valuationRing_stalk`: unique valuative extension of a generic point $\mathrm{Spec}\,K(S) \to X$ over $S$ to a global section $S \to X$.
- `tfae_solvability_of_valuationRing_stalk`, `hasGlobalSection_iff_isLocallySplit_of_valuationRing_stalk`, `hasGlobalSection_iff_hasDenseOpenSection_of_valuationRing_stalk`, `hasGlobalSection_iff_hasPointOver_genericPoint_of_valuationRing_stalk`, `tfae_almostGlobal_of_valuationRing_stalk`, `hasGlobalSection_iff_hasAlmostGlobalSection_of_valuationRing_stalk`: four-way and five-way solvability equivalences under valuation-ring stalks (applying directly to any `[IsProper f]` via typeclass synthesis).
- `existsUnique_section_of_isProper_Spec_dedekindDomain`, `tfae_solvability_of_isProper_Spec_dedekindDomain`, `hasGlobalSection_iff_isLocallySplit_of_isProper_Spec_dedekindDomain`, `hasGlobalSection_iff_hasAlmostGlobalSection_of_isProper_Spec_dedekindDomain`, `hasGlobalSection_iff_hasDenseOpenSection_of_isProper_Spec_dedekindDomain`, `hasGlobalSection_iff_hasPointOver_fractionRing_of_isProper_Spec_dedekindDomain`: five-way solvability equivalence for proper morphisms over $\mathrm{Spec}\,R$.
- `isProper_Spec_algebraMap_int_self`, `isProper_Spec_algebraMap_int_adjoinRoot_X_sub_one`, `hasGlobalSection_Spec_algebraMap_int_adjoinRoot_X_sub_one`, `isProper_Spec_algebraMap_int_adjoinRoot_X_sq_sub_two`, `not_hasPointOver_Spec_algebraMap_int_adjoinRoot_X_sq_sub_two_rat`, `not_hasAlmostGlobalSection_Spec_algebraMap_int_adjoinRoot_X_sq_sub_two`, `not_hasGlobalSection_Spec_algebraMap_int_adjoinRoot_X_sq_sub_two`: nontrivial positive and negative proper arithmetic witnesses over $\mathrm{Spec}\,\mathbb{Z}$.

**Literature-linked results**

- *theorem, close match* — Establishes valuation-ring stalks on Dedekind spectra and applies the valuative criterion of properness to prove unique extension and equivalence of generic, dense-open, almost-global, locally split, and global sections. (8 declarations; Hartshorne 1977; Grothendieck 1961)

**Sources**: [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


