# Flag Variety

Area `PaperLib.AlgebraicGeometry.FlagVariety` of DeepMind's PaperLib: 17 modules, 694 public theorems, 229 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BottSamelson` | 58 | Tits-System Bott--Samelson Resolutions and Scheme-Theoretic One-to-One Loci |
| `BraidVariety` | 58 | Braid Generator Matrices, Affine Braid Varieties, and Positive Distinguished Subexpressions |
| `BrionVinberg` | 8 | Brion–Vinberg Orbit-Finiteness Theorem for Multiple Flag Varieties |
| `FlagRing` | 54 | Iterated Flag Intersection Rings, Staircase Basis, and Demazure Trace |
| `IncidenceScheme` | 81 | Relative Incidence Flag Schemes, Multi-Step Flag Functors, and Annihilator Duality |
| `MomentGraph` | 60 | Moment Graphs and Goresky–Kottwitz–MacPherson Equivariant Localization |
| `MukhinTarasovVarchenko` | 7 | The Mukhin–Tarasov–Varchenko Reality and Transversality Theorem |
| `MultiplicativeHorn/Alcove` | 47 | The Special Unitary Weyl Alcove and Conjugacy Classification |
| `MultiplicativeHorn/Belkale` | 32 | The Multiplicative Horn Condition and Locus on the Special Unitary Group |
| `MultiplicativeHorn/QuantumSchubert` | 39 | The Small Quantum Schubert Ring, Wronski Periodicity, and Grassmannian Gromov–Witten Invariants |
| `PlabicQuiver` | 56 | 3D Plabic Quivers from Soap Films and Braid Variety Cluster Algebras |
| `PluckerImmersion` | 23 | The Global Relative Plücker Closed Immersion |
| `RichardsonCell` | 45 | Opposite Bruhat Cells, Parabolic Richardson Strata, and Longest-Element Duality |
| `SemiInfiniteFlag/BraidSubcases` | 32 | Type $A_2$ Yang–Baxter Transformation: Case 4 and Case 6 Subcase Partitions |
| `SemiInfiniteFlag/WeightModule` | 15 | Semi-Infinite Flag Manifolds: Simply-Laced Equivariant $K$-Theory Weight Module |
| `SoapFilm` | 45 | Combinatorial Soap Films Along Positive Distinguished Subexpressions |
| `TangentSpace` | 34 | Infinitesimal Deformations and Zariski Tangent Spaces of Partial Flag Schemes |

### Tits-System Bott--Samelson Resolutions and Scheme-Theoretic One-to-One Loci

`PaperLib.AlgebraicGeometry.FlagVariety.BottSamelson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVariety/BottSamelson.lean) · 58 public theorems · 13 definitions · 996 lines

This module develops three layers for Bott--Samelson resolutions of Schubert varieties:

1. **Tits-system Bott--Samelson spaces**: minimal parabolics $P_s = P_{\{s\}}$, the quotient $\mathrm{BS}(Q) = (P_{s_1} \times \cdots \times P_{s_m}) / B^m$, the left $B$-equivariant multiplication map $\mu_Q \colon \mathrm{BS}(Q) \to G / P_\emptyset$ with image $X_{\delta(Q)}^{P_\emptyset}$ ($X_{\pi(Q)}^{P_\emptyset}$ when $Q$ is reduced), the injective subword embedding $\{0, 1\}^m \hookrightarrow \mathrm{BS}(Q)$, and open-cell bijectivity of $\mu_Q$ over $C_{\pi(Q)}^{P_\emptyset}$ for reduced $Q$.
2. **Set-theoretic one-to-one / many-to-one loci and $B$-invariant Bruhat paving**: `bottSamelsonOneToOneLocus`, `bottSamelsonManyToOneLocus`, left-$B$-invariance, disjointness from $C_{\pi(Q)}^{P_\emptyset}$ for reduced $Q$, Bruhat-cell and Schubert-variety pavings of left-$B$-invariant subsets of $G / P_\emptyset$, and injectivity/bijectivity away from the many-to-one image.
3. **Scheme-theoretic one-to-one locus**: `f.oneToOneLocus := f ⁻¹ᵁ f.maxIsoOpen`, automorphism equivariance, closedness of `f '' f.exceptionalLocus` for proper `f`, and base-change isomorphism `pullback f ι ≅ Z` away from `f '' f.exceptionalLocus`.

**Main declarations**

- `TauCeti.TitsSystem.minimalParabolic`, `BottSamelsonTuple`, `BottSamelson`, `bottSamelsonMap`, `instMulActionSubgroupBBottSamelson`, `bottSamelsonSubwordPt`, `range_bottSamelsonMap`, `range_bottSamelsonMap_of_isReduced`, `bottSamelsonSubwordPt_injective`, `bijOn_bottSamelsonMap_parabolicSchubertCell`.
- `TauCeti.TitsSystem.bottSamelsonManyToOneLocus`, `bottSamelsonOneToOneLocus`, `compl_bottSamelsonOneToOneLocus_eq`, `smul_bottSamelsonOneToOneLocus`, `disjoint_image_bottSamelsonManyToOneLocus_parabolicSchubertCell`, `exists_smul_eq_of_mem_parabolicSchubertCell`, `eq_biUnion_parabolicSchubertCell_of_smul_invariant`, `eq_biUnion_parabolicSchubertVariety_of_smul_invariant`, `injOn_bottSamelsonMap_of_disjoint_image_manyToOneLocus`, `bijOn_bottSamelsonMap_of_disjoint_image_manyToOneLocus`.
- `AlgebraicGeometry.Scheme.Hom.oneToOneLocus`, `maxIsoOpen_of_iso`, `maxIsoOpen_equivariant`, `oneToOneLocus_equivariant`, `exceptionalLocus_equivariant`, `image_exceptionalLocus_equivariant`, `isClosed_image_exceptionalLocus`, `pullbackIsoOfDisjointImageExceptionalLocus`.

**Sources**: [Brion & Kumar 2005](https://doi.org/10.1007/b137486), *Frobenius Splitting Methods in Geometry and Representation Theory*; [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Bott & Samelson 1958](https://doi.org/10.2307/2372843), *Applications of the Theory of Morse to Symmetric Spaces*; [Demazure 1974](https://doi.org/10.24033/asens.1261), *Désingularisation des variétés de Schubert généralisées*; [Hansen 1973](https://doi.org/10.7146/math.scand.a-11489), *On Cycles in Flag Manifolds*; [Tits 1974](https://doi.org/10.1007/bfb0057391), *Buildings of Spherical Type and Finite BN-Pairs*


### Braid Generator Matrices, Affine Braid Varieties, and Positive Distinguished Subexpressions

`PaperLib.AlgebraicGeometry.FlagVariety.BraidVariety` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVariety/BraidVariety.lean) · 58 public theorems · 16 definitions · 663 lines

Elementary type-$A$ braid matrices, affine braid varieties, and right-to-left Positive Distinguished Subexpressions (PDS) with Case A / Case B decomposition.

**Public declarations** (extracted from source; the module docstring lists none)

`braidGeneratorMatrix`, `braidGeneratorMatrix_def`, `braidGeneratorMatrix_apply_strand_strand`, `braidGeneratorMatrix_apply_strand_strandSucc`, `braidGeneratorMatrix_apply_strandSucc_strand`, `braidGeneratorMatrix_apply_strandSucc_strandSucc`, `braidGeneratorMatrix_apply_of_ne`, `map_braidGeneratorMatrix`, `det_braidGeneratorMatrix`, `braidGeneratorGL`, `coe_braidGeneratorGL`, `map_braidGeneratorGL`, `braidWordMatrix`, `braidWordMatrix_def`, `braidWordMatrix_nil`, `braidWordMatrix_cons`, `det_braidWordMatrix`, `braidWordGL`, `braidWordGL_def`, `coe_braidWordGL`, `braidWordGL_nil`, `braidWordGL_cons`, `map_braidWordGL`, `IsReducedWordFor`, `isReducedWordFor_iff`, `exists_reducedWordFor`, `braidVarietyMatrix`, `braidVarietyMatrix_def`, `map_braidVarietyMatrix`, `braidVarietyIdeal`, `braidVarietyIdeal_def`, `braidVarietyCoordRing`, `braidVarietyScheme`, `braidVarietyScheme_def`, `braidVarietyPoints`, `mem_braidVarietyPoints_iff`, `mem_braidVarietyPoints_iff_eval_ideal`, `braidVarietyPointsEquivAlgHom`, `braidVarietyPointsEquivAlgHom_apply_mk`, `braidVarietyPointsEquivAlgHom_symm_apply` …

**Sources**: [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Marsh & Rietsch 2004](https://doi.org/10.1090/s1088-4165-04-00230-4), *Parametrizations of flag varieties*; [Mellit 2019](https://doi.org/10.48550/arxiv.1905.10685), *Cell decompositions of character varieties*; [Casals, Gorsky, Gorsky et al. 2024](https://doi.org/10.1090/jams/1048), *Cluster structures on braid varieties*; [Deodhar 1985](https://doi.org/10.1007/bf01388520), *On some geometric aspects of Bruhat orderings. I. A finer decomposition of Bruhat cells*


### Brion–Vinberg Orbit-Finiteness Theorem for Multiple Flag Varieties

`PaperLib.AlgebraicGeometry.FlagVariety.BrionVinberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVariety/BrionVinberg.lean) · 8 public theorems · 0 definitions · 338 lines

Flags: **1 megatheorem** (stated, not proved) · 4 results depend on megatheorems

This module declares the Brion–Vinberg–Knop finite Borel-orbit theorem for multiple flag varieties of split semisimple Chevalley groups (`TauCeti.DynkinType.ChevalleyDatum`) as a canonical `megatheorem`, together with its `@[megatheorem_corollary]` consequences for double-flag sphericity and diagonal flag-tuple orbit finiteness, and unmarked base-case and hypothesis-sharpness theorems proved under standard Lean axioms.

**Megatheorems (literature results taken as axioms)**

- `brion_vinberg_multipleFlag_finite_borel_orbits` — Brion–Vinberg–Knop orbit-finiteness theorem for multiple flag varieties [Brion 1986; Vinberg 1986; Knop 1995; Timashev 2011]

**Main results**

- All declarations below live in `PaperLib.AlgebraicGeometry.FlagVariety`:
- Canonical `megatheorem`:
- `brion_vinberg_multipleFlag_finite_borel_orbits`: over an algebraically closed field $K$ of arbitrary characteristic, if $B(K)$ has a dense Zariski-open diagonal orbit on a multiple flag variety $\prod_{a \in \mathrm{Fin}\, m} G_D(K) / P_{J(a)}(K)$, then $B(K)$ has only finitely many diagonal orbits.
- `@[megatheorem_corollary]` consequences:
- `isSphericalDoubleFlag_of_hasOpenBorelDoubleFlagOrbit`,
- `finite_tripleFlagOrbit_of_hasOpenBorelDoubleFlagOrbit`,
- `finite_multipleFlagOrbit_of_hasOpenBorelMultipleFlagOrbit`,
- `finite_flagTupleOrbit_succ_of_hasOpenBorelMultipleFlagOrbit`.
- Unmarked base-case and sharpness theorems (proved under standard Lean axioms):
- `finite_multipleFlagOrbit_zero`: empty product ($m = 0$) base case over any field.
- `finite_multipleFlagOrbit_of_finite`: finite-field base case for arbitrary $m$ and $J$.
- `sl2_doubleCompleteFlag_hasOpenBorelOrbit_and_finite`: non-degenerate $\mathrm{SL}_2$ double complete flag base case over any algebraically closed field.
- `sl2_tripleCompleteFlag_not_hasOpenBorelOrbit_and_infinite`: sharpness counterexample showing that dropping the dense open-orbit hypothesis yields infinitely many $B(K)$-orbits on the $\mathrm{SL}_2$ triple complete flag space over every infinite (in particular algebraically closed) field.

**Literature-linked results**

- *theorem, exact match* — Axiomatized statement of the Brion–Vinberg orbit-finiteness theorem: if a split semisimple Chevalley group has a Zariski-open Borel orbit on a multiple flag variety over an algebraically closed field, then the Borel subgroup has only finitely many orbits. (1 declaration; Brion 1986; Vinberg 1986; Knop 1995; Timashev 2011)
- *theorem, exact match* — Corollary reductions deducing finite Borel and parabolic orbit decompositions on double and multiple flag varieties from the Brion–Vinberg theorem. (4 declarations; Brion 1986; Vinberg 1986; Knop 1995; Timashev 2011)
- *theorem, related* — Base cases (empty product, finite fields, and SL_2 double complete flags) and sharpness counterexample (SL_2 triple complete flags) proved unconditionally under standard Lean axioms. (4 declarations; Timashev 2011; Knop 1995)

**Sources**: [Timashev 2011](https://doi.org/10.1007/978-3-642-18399-7), *Homogeneous Spaces and Equivariant Embeddings*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Brion 1986](https://doi.org/10.1007/bf01168684), *Quelques propriétés des espaces homogènes sphériques*; [Vinberg 1986](https://doi.org/10.1007/bf01077308), *Complexity of action of reductive groups*; [Knop 1995](https://doi.org/10.1007/bf02566009), *On the set of orbits for a Borel subgroup*


### Iterated Flag Intersection Rings, Staircase Basis, and Demazure Trace

`PaperLib.AlgebraicGeometry.FlagVariety.FlagRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVariety/FlagRing.lean) · 54 public theorems · 16 definitions · 917 lines

This module develops the universal iterated Grothendieck complete-flag algebra $\mathrm{FlAlg}_R(n, c)$ associated to a formal Chern tuple $c = (c_0, \dots, c_{n-1}) \in R^n$ over an arbitrary commutative ring $R$, together with its free staircase monomial $R$-basis of rank $n!$, faithfully flat Leray–Hirsch decomposition, complete linear Chern factorization and two-way Borel–Hirzebruch splitting principle, and top-degree Grothendieck–Demazure trace functional.

**Main definitions**

- `PaperLib.AlgebraicGeometry.FlagVariety.stepChernPoly`, `PaperLib.AlgebraicGeometry.FlagVariety.stepChern`: residual step Chern polynomial and tuple.
- `PaperLib.AlgebraicGeometry.FlagVariety.FlagAlgebra`, `PaperLib.AlgebraicGeometry.FlagVariety.flagRoots`: iterated Grothendieck complete-flag $R$-algebra and tautological line-bundle roots $\xi = (\xi_0, \dots, \xi_{n-1})$.
- `PaperLib.AlgebraicGeometry.FlagVariety.StaircaseIdx`, `PaperLib.AlgebraicGeometry.FlagVariety.topStaircaseIdx`, `PaperLib.AlgebraicGeometry.FlagVariety.staircaseMonomial`, `PaperLib.AlgebraicGeometry.FlagVariety.staircaseBasis`, `PaperLib.AlgebraicGeometry.FlagVariety.flagLerayHirschEquiv`: staircase exponent index type of cardinality $n!$, top staircase exponent of degree $\binom{n}{2}$, staircase monomials, free $R$-basis of rank $n!$, and Leray–Hirsch isomorphism.
- `PaperLib.AlgebraicGeometry.FlagVariety.flagTrace`: iterated Grothendieck–Demazure fundamental trace functional.

**Main results**

- `PaperLib.AlgebraicGeometry.FlagVariety.card_staircaseIdx`, `PaperLib.AlgebraicGeometry.FlagVariety.sum_topStaircaseIdx`, `PaperLib.AlgebraicGeometry.FlagVariety.rank_flagAlgebra`, `PaperLib.AlgebraicGeometry.FlagVariety.algebraMap_flagAlgebra_injective`, `PaperLib.AlgebraicGeometry.FlagVariety.flagLerayHirschEquiv_apply`: staircase cardinality, split injectivity of $R \to \mathrm{FlAlg}_R(n, c)$, free rank $n!$, faithful flatness, and Leray–Hirsch basis decomposition.
- `PaperLib.AlgebraicGeometry.FlagVariety.map_grothendieckChernPoly_flagAlgebra`, `PaperLib.AlgebraicGeometry.FlagVariety.chernClass_flagRoots`, `PaperLib.AlgebraicGeometry.FlagVariety.instIsChernSplittingExtensionFlagAlgebra`, `PaperLib.AlgebraicGeometry.FlagVariety.borelHirzebruchEval_eq_iff_aeval_flagRoots_eq`: complete linear Chern factorization and two-way Borel–Hirzebruch splitting principle.
- `PaperLib.AlgebraicGeometry.FlagVariety.flagTrace_staircaseMonomial`, `PaperLib.AlgebraicGeometry.FlagVariety.flagTrace_eq_coord_topStaircaseIdx`, `PaperLib.AlgebraicGeometry.FlagVariety.flagTrace_topStaircase`, `PaperLib.AlgebraicGeometry.FlagVariety.flagTrace_algebraMap_of_two_le`, `PaperLib.AlgebraicGeometry.FlagVariety.flagRoots_zero_pow_eq_zero`: top-staircase duality, scalar vanishing in positive fiber dimension ($n \ge 2$), and nilpotency at $c = 0$.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*


### Relative Incidence Flag Schemes, Multi-Step Flag Functors, and Annihilator Duality

`PaperLib.AlgebraicGeometry.FlagVariety.IncidenceScheme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVariety/IncidenceScheme.lean) · 81 public theorems · 39 definitions · 1,065 lines

For a commutative ring `R` and `R`-module `M`, this module constructs the relative two-step incidence flag scheme `incidenceFlagScheme R M k₁ k₂` inside `flagPairScheme R M k₁ k₂` via the Ohm--Rush content ideal sheaf `schemeIncidenceLocus`, establishes its affine point universal property (`incidenceFlagHomEquiv`, `incidenceFlagIteratedHomEquiv`), separation, properness for finite `M`, over-rank emptiness (`k₁ < k₂`), and equal-rank diagonal isomorphism (`incidenceFlagDiagIso`), and develops multi-step quotient flags `Module.QuotientFlag` (`Module.IsQuotientFlag`, `quotientFlagFunctor`), monotone forgetting (`QuotientFlag.forget`), isomorphism transport (`QuotientFlag.congr`), surjective pullback (`QuotientFlag.comapSurjective`, `QuotientFlag.comapSurjectiveEquiv`, `QuotientFlag.comapSurjectiveSuccEquiv`), annihilator duality (`QuotientFlag.dualEquiv`), field specialization (`QuotientFlag.equivPartialFlag`), and `ℤ` cases.

**Main declarations**

- `Module.Grassmannian.flagPairScheme`, `Module.Grassmannian.toFlagPairHom`, `Module.Grassmannian.flagPairHomEquiv`, `Module.Grassmannian.schemeIncidenceLocus`, `Module.Grassmannian.incidenceFlagScheme`, `Module.Grassmannian.incidenceFlagHomEquiv`, `Module.Grassmannian.incidenceFlagIteratedHomEquiv`, `Module.Grassmannian.incidenceFlagDiagIso`.
- `Module.IsQuotientFlag`, `Module.QuotientFlag`, `Module.QuotientFlag.map`, `Module.Grassmannian.quotientFlagFunctor`, `Module.QuotientFlag.forget`, `Module.QuotientFlag.quotientFlagTwoEquiv`, `Module.QuotientFlag.congr`, `Module.QuotientFlag.comapSurjective`, `Module.QuotientFlag.comapSurjectiveEquiv`, `Module.QuotientFlag.comapSurjectiveSuccEquiv`, `Module.QuotientFlag.dualEquiv`, `Module.QuotientFlag.equivPartialFlag`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*


### Moment Graphs and Goresky–Kottwitz–MacPherson Equivariant Localization

`PaperLib.AlgebraicGeometry.FlagVariety.MomentGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVariety/MomentGraph.lean) · 60 public theorems · 23 definitions · 942 lines

This module develops labeled moment graphs over commutative rings and modules, edge-congruence equivariant Goresky–Kottwitz–MacPherson (GKM) subalgebras of vertex-indexed symmetric-algebra products, single-edge free rank-two basis decompositions, and canonical Bruhat reflection moment graphs on Weyl groups and coset spaces of root pairings:

1. **Labeled moment graphs, morphisms, and GKM subalgebras** (`AlgebraicGeometry.MomentGraph`, `AlgebraicGeometry.MomentGraph.Hom`, `AlgebraicGeometry.MomentGraph.IsGKMCompatible`, `AlgebraicGeometry.MomentGraph.gkmSubalgebra`): vertex/edge-indexed moment graphs valued in an `R`-module `M`, morphisms scaling edge labels over `R`, the `Sym_R(M)`-subalgebra `gkmSubalgebra G ≤ (V → SymmetricAlgebra R M)` cut out by `f (G.src e) - f (G.tgt e) ∈ Ideal.span {ι_M (G.label e)}`, injective localization `localizationHom`, faithful diagonal embedding on nonempty vertex sets, and contravariant `Sym_R(M)`-algebra pullback `comapAlgHom`.
2. **Single-edge rank-two free module decomposition** (`AlgebraicGeometry.MomentGraph.singleEdge`, `AlgebraicGeometry.MomentGraph.singleEdgeSpanMap`, `AlgebraicGeometry.MomentGraph.singleEdgeBasis`): for `singleEdge R ℓ` on `Fin 2`, `(p, q) ↦ (p, p + ι_M(ℓ) * q)` is a surjective `Sym_R(M)`-linear map onto `gkmSubalgebra`, injective (hence a `Sym_R(M)`-linear equivalence inducing a rank-two `Fin 2`-basis `{(1, 1), (0, ι_M(ℓ))}`) if and only if `ι_M(ℓ)` is left regular in `Sym_R(M)`, while `(1, 0) ∉ gkmSubalgebra` over every nontrivial ring `R`.
3. **Bruhat reflection and coset moment graphs on root pairings** (`RootPairing.bruhatMomentGraph`, `RootPairing.cosetMomentGraph`): commuting right-translation (`bruhatRightActAlgEquiv`) and left Weyl-twisted (`bruhatLeftTwistedRingEquiv`) automorphism actions on `gkmSubalgebra`, the injective Weyl-equivariant twisted global-section embedding `bruhatGlobalSectionAlgHom : Sym_R(M) →ₐ[R] gkmSubalgebra`, quotient moment-graph morphisms `cosetProjHom H`, and the `Sym_R(M)`-algebra isomorphism `cosetGKMAlgEquivFixed` onto the right-`H`-fixed subalgebra, together with concrete `[Nontrivial]` rank-one `A₁` (`sl₂`) witnesses over `ℤ`.

**Main declarations**

- `AlgebraicGeometry.MomentGraph`, `AlgebraicGeometry.MomentGraph.Hom`, `AlgebraicGeometry.MomentGraph.IsGKMCompatible`, `AlgebraicGeometry.MomentGraph.gkmSubalgebra`, `AlgebraicGeometry.MomentGraph.localizationHom`, `AlgebraicGeometry.MomentGraph.diagAlgHom`, `AlgebraicGeometry.MomentGraph.comapAlgHom`.
- `AlgebraicGeometry.MomentGraph.singleEdge`, `AlgebraicGeometry.MomentGraph.singleEdgeSpanMap`, `AlgebraicGeometry.MomentGraph.singleEdgeSpanMap_injective_iff`, `AlgebraicGeometry.MomentGraph.singleEdgeLinearEquiv`, `AlgebraicGeometry.MomentGraph.singleEdgeBasis`, `AlgebraicGeometry.MomentGraph.not_isGKMCompatible_singleEdge_indicator`.
- `RootPairing.bruhatMomentGraph`, `RootPairing.cosetMomentGraph`, `RootPairing.bruhatRightActAlgEquiv`, `RootPairing.bruhatLeftTwistedRingEquiv`, `RootPairing.bruhatGlobalSectionAlgHom`, `RootPairing.cosetProjHom`, `RootPairing.cosetGKMAlgEquivFixed`, `RootPairing.typeAOne_bruhatMomentGraph_witness`.

**Sources**: [Anderson & Fulton 2023](https://doi.org/10.1017/9781009349994), *Equivariant Cohomology in Algebraic Geometry*; [Brion 1998](https://doi.org/10.1007/978-94-015-9131-7_1), *Equivariant cohomology and equivariant intersection theory*; [Goresky, Kottwitz & MacPherson 1997](https://doi.org/10.1007/s002220050197), *Equivariant cohomology, Koszul duality, and the localization theorem*; [Fiebig 2007](https://doi.org/10.1016/j.aim.2007.08.008), *Sheaves on moment graphs and a localization of Verma flags*; [Tymoczko 2008](https://doi.org/10.1090/conm/460/09030), *Permutation actions on equivariant cohomology of flag varieties*


### The Mukhin–Tarasov–Varchenko Reality and Transversality Theorem

`PaperLib.AlgebraicGeometry.FlagVariety.MukhinTarasovVarchenko` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVariety/MukhinTarasovVarchenko.lean) · 7 public theorems · 1 definitions · 701 lines

Flags: **1 megatheorem** (stated, not proved) · 2 results depend on megatheorems

Pillar leaf module declaring the Mukhin–Tarasov–Varchenko theorem on osculating Schubert intersections in Grassmannians of bounded-degree polynomials over `ℂ`, together with its `@[megatheorem_corollary]` consequences, unmarked base cases, a non-degenerate multi-point witness, and hypothesis-sharpness counterexamples under standard Lean axioms.

**Megatheorems (literature results taken as axioms)**

- `mukhinTarasovVarchenko_osculatingSchubert` — Mukhin–Tarasov–Varchenko Reality and Transversality Theorem [Mukhin, Tarasov & Varchenko 2009; Mukhin, Tarasov & Varchenko 2009]

**Main results**

- All declarations below live in `PaperLib.AlgebraicGeometry.FlagVariety`:
- `mukhinTarasovVarchenko_osculatingSchubert`: canonical missing-pillar `megatheorem` (Mukhin–Tarasov–Varchenko 2009): for `0 ≤ d ≤ m`, any finite family of distinct real osculating points `a : ι → Option ℝ` in `ℝℙ¹`, and any family of Young diagrams `lam : ι → YoungDiagram.BoxDiagram d (m - d)` with `∑ r, (lam r).1.card = d * (m - d)`, the scheme-theoretic intersection `(⨆ r, osculatingSchubertIdeal ℂ hdm (Option.map Complex.ofReal (a r)) (lam r)).subscheme` inside `Module.Grassmannian.scheme ℂ (Polynomial.degreeLT ℂ m) (m - d)` is finite, zero-dimensional and reduced, and every `ℂ`-point over `Spec (.of ℂ)` maps to a real Grassmannian point.
- `iInf_zariskiTangentSubspace_osculatingSchubertIdeal_eq_bot`, `osculatingSchubert_inter_finite_transverse_real`: `@[megatheorem_corollary]` consequences giving trivial intersection of Zariski tangent subspaces and the combined finiteness, reducedness, transversality, and reality package.
- `mukhinTarasovVarchenko_zero_left`, `mukhinTarasovVarchenko_self`, `mukhinTarasovVarchenko_single`: unmarked base cases (`d = 0`, `d = m`, and single-point intersections) proved under standard Lean axioms.
- `exists_nonreal_point_osculatingSchubertIdeal_imag`, `not_finite_and_exists_nonreal_of_not_injective`: unmarked hypothesis-sharpness counterexamples (dropping reality or distinctness of the osculating points) proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Axiomatized statement of the Mukhin–Tarasov–Varchenko reality and transversality theorem (B. and M. Shapiro conjecture) for osculating Schubert intersections in complex Grassmannians. (1 declaration; Mukhin, Tarasov & Varchenko 2009; Mukhin, Tarasov & Varchenko 2009)
- *theorem, exact match* — Transversality, Zariski tangent-space triviality, boundary cases, and nonreal counterexamples when points are nonreal or non-injective. (7 declarations; Mukhin, Tarasov & Varchenko 2009; Mukhin, Tarasov & Varchenko 2009; Sottile 2000)

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Mukhin, Tarasov & Varchenko 2009](https://doi.org/10.4007/annals.2009.170.863), *The B. and M. Shapiro conjecture in real algebraic geometry and the Bethe ansatz*; [Mukhin, Tarasov & Varchenko 2009](https://doi.org/10.1090/s0894-0347-09-00640-7), *Schubert calculus and representations of the general linear group*; [Sottile 2000](https://doi.org/10.1080/10586458.2000.10504644), *Real Schubert Calculus: Polynomial Systems and a Conjecture of Shapiro and Shapiro*


### The Special Unitary Weyl Alcove and Conjugacy Classification

`PaperLib.AlgebraicGeometry.FlagVariety.MultiplicativeHorn.Alcove` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVariety/MultiplicativeHorn/Alcove.lean) · 47 public theorems · 8 definitions · 1,178 lines

This module defines the fundamental Weyl alcove $\Delta(n) \subseteq \mathbb{R}^n$ of the special unitary group $\mathrm{SU}(n) = \mathrm{Matrix.specialUnitaryGroup}\ (\mathrm{Fin}\ n)\ \mathbb{C}$, proves its sharp coordinate bounds, convexity, and compactness, constructs the associated diagonal alcove matrices and conjugacy classes, establishes the bijective classification $\Delta(n) \simeq \mathrm{ConjClasses}(\mathrm{SU}(n))$, constructs the rank-$2$ homeomorphism $[0, \pi] \simeq_{\mathrm{top}} \Delta(2)$, and proves the contragredient inverse-conjugacy involution together with the $1$-factor and $2$-factor multiplicative product characterizations in $\mathrm{SU}(n)$.

**Main declarations**

- `PaperLib.Matrix.specialUnitaryAlcove`, `PaperLib.Matrix.specialUnitaryAlcove_def`, `PaperLib.Matrix.mem_specialUnitaryAlcove_iff`, `PaperLib.Matrix.mem_specialUnitaryAlcove_succ_iff`: the Weyl alcove $\Delta(n) = \{\alpha \in \mathbb{R}^n \mid \alpha_0 \ge \dots \ge \alpha_{n-1}, \ \forall i\, j,\, \alpha_i - \alpha_j \le 1,\ \sum_i \alpha_i = 0\}$ and its $(n+1)$-variable characterization via $\alpha_0 - 1 \le \alpha_n$.
- `PaperLib.Matrix.zero_mem_specialUnitaryAlcove`, `PaperLib.Matrix.eq_zero_of_mem_specialUnitaryAlcove_subsingleton`, `PaperLib.Matrix.specialUnitaryAlcove_zero`, `PaperLib.Matrix.specialUnitaryAlcove_one`, `PaperLib.Matrix.abs_apply_le_sub_one_div_of_mem_specialUnitaryAlcove`, `PaperLib.Matrix.abs_apply_lt_one_of_mem_specialUnitaryAlcove`, `PaperLib.Matrix.abs_apply_le_one_of_mem_specialUnitaryAlcove`, `PaperLib.Matrix.sum_finset_le_of_mem_specialUnitaryAlcove`, `PaperLib.Matrix.convex_specialUnitaryAlcove`, `PaperLib.Matrix.isClosed_specialUnitaryAlcove`, `PaperLib.Matrix.isCompact_specialUnitaryAlcove`: low-rank singletons $\Delta(0) = \{0\}$ and $\Delta(1) = \{0\}$, sharp coordinate bound $|\alpha_i| \le (n - 1) / n$, subset-sum inequalities, convexity, closedness, and compactness of $\Delta(n)$.
- `PaperLib.Matrix.specialUnitaryAlcoveDiag`, `PaperLib.Matrix.coe_specialUnitaryAlcoveDiag`, `PaperLib.Matrix.specialUnitaryAlcoveDiag_zero`, `PaperLib.Matrix.specialUnitaryAlcoveDiag_eq_one_iff_of_mem`, `PaperLib.Matrix.specialUnitaryAlcoveConjClass`, `PaperLib.Matrix.specialUnitaryAlcoveConjClass_def`, `PaperLib.Matrix.mem_specialUnitaryAlcoveConjClass_iff`: diagonal alcove matrices $\mathrm{diag}(\exp(2\pi i \alpha_0), \dots, \exp(2\pi i \alpha_{n-1})) \in \mathrm{SU}(n)$ and their conjugacy classes.
- `PaperLib.Matrix.exists_mem_specialUnitaryAlcove_isConj`, `PaperLib.Matrix.eq_of_mem_specialUnitaryAlcove_of_isConj`, `PaperLib.Matrix.existsUnique_mem_specialUnitaryAlcove_isConj`, `PaperLib.Matrix.specialUnitaryAlcoveEquivConjClasses`, `PaperLib.Matrix.specialUnitaryAlcoveEquivConjClasses_apply`, `PaperLib.Matrix.specialUnitaryAlcoveEquivConjClasses_symm_mk_eq_iff`: existence and uniqueness of the alcove representative in each $\mathrm{SU}(n)$-conjugacy class and the canonical bijection $\Delta(n) \simeq \mathrm{ConjClasses}(\mathrm{SU}(n))$.
- `PaperLib.Matrix.su2AlcoveVec`, `PaperLib.Matrix.su2AlcoveVec_def`, `PaperLib.Matrix.su2AlcoveVec_apply_zero`, `PaperLib.Matrix.su2AlcoveVec_apply_one`, `PaperLib.Matrix.sum_su2AlcoveVec`, `PaperLib.Matrix.su2AlcoveVec_mem_specialUnitaryAlcove_iff`, `PaperLib.Matrix.specialUnitaryAlcoveDiag_su2AlcoveVec`, `PaperLib.Matrix.two_mul_pi_mul_su2AlcoveVec_zero`, `PaperLib.Matrix.su2AlcoveVec_two_mul_pi_mul_apply_zero`, `PaperLib.Matrix.two_mul_pi_mul_apply_zero_mem_Icc_of_mem_specialUnitaryAlcove_two`, `PaperLib.Matrix.continuous_su2AlcoveVec`, `PaperLib.Matrix.su2AlcoveHomeomorphIcc`, `PaperLib.Matrix.su2AlcoveHomeomorphIcc_apply`, `PaperLib.Matrix.su2AlcoveHomeomorphIcc_symm_apply`: rank-$2$ specialization identifying $\theta \in [0, \pi]$ with $(\theta / (2\pi), -\theta / (2\pi)) \in \Delta(2)$ via a topological homeomorphism and matching `TauCeti.SU2.torusExp`.
- `PaperLib.Matrix.dualAlcoveVec`, `PaperLib.Matrix.dualAlcoveVec_def`, `PaperLib.Matrix.dualAlcoveVec_apply`, `PaperLib.Matrix.dualAlcoveVec_dualAlcoveVec`, `PaperLib.Matrix.dualAlcoveVec_su2AlcoveVec`, `PaperLib.Matrix.sum_dualAlcoveVec`, `PaperLib.Matrix.sum_dualAlcoveVec_eq_zero`, `PaperLib.Matrix.dualAlcoveVec_mem_specialUnitaryAlcove`, `PaperLib.Matrix.isConj_inv_specialUnitaryAlcoveDiag_dualAlcoveVec`, `PaperLib.Matrix.inv_mem_specialUnitaryAlcoveConjClass_dualAlcoveVec_iff`, `PaperLib.Matrix.specialUnitary_exists_prod_fin_one_iff`, `PaperLib.Matrix.specialUnitary_exists_prod_fin_two_iff`: the contragredient involution $\alpha^\vee_i = -\alpha_{n - 1 - i}$ on $\Delta(n)$, conjugacy equivalence for inverses, and characterizations of $1$-tuples and $2$-tuples in prescribed $\mathrm{SU}(n)$-conjugacy classes with product $1$.

**Literature-linked results**

- *theorem, close match* — Proves convexity, compactness, and sharp coordinate bounds on the SU(n) Weyl alcove, unique alcove representatives of conjugacy classes, contragredient inverse-conjugacy duality, and 1- and 2-factor product characterizations. (47 declarations; Agnihotri & Woodward 1998; Belkale 2007; Teleman & Woodward 2003)

**Sources**: [Hall 2015](https://doi.org/10.1007/978-3-319-13467-3), *Lie Groups, Lie Algebras, and Representations*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Agnihotri & Woodward 1998](https://doi.org/10.4310/mrl.1998.v5.n6.a10), *Eigenvalues of products of unitary matrices and quantum Schubert calculus*; [Belkale 2007](https://doi.org/10.1090/s0894-0347-07-00584-x), *Quantum generalization of the Horn conjecture*; [Teleman & Woodward 2003](https://doi.org/10.5802/aif.1957), *Parabolic bundles, products of conjugacy classes, and Gromov-Witten invariants*


### The Multiplicative Horn Condition and Locus on the Special Unitary Group

`PaperLib.AlgebraicGeometry.FlagVariety.MultiplicativeHorn.Belkale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVariety/MultiplicativeHorn/Belkale.lean) · 32 public theorems · 3 definitions · 917 lines

This module formalizes the quantum Horn linear-inequality predicate `PaperLib.AlgebraicGeometry.quantumHornCondition`, the realizable eigenvalue locus `PaperLib.AlgebraicGeometry.multiplicativeHornLocus` on `Matrix.specialUnitaryGroup (Fin n) ℂ`, and the Agnihotri–Woodward–Teleman–Belkale characterization predicate `PaperLib.AlgebraicGeometry.MultiplicativeHornProperty n s`, proves polyhedral degree bounds, compactness, closedness, permutation symmetry, and target-conjugacy reductions, establishes conditional convexity and target-conjugacy consequences under `MultiplicativeHornProperty`, and proves unconditional base cases (`n ≤ 1`, `s = 0`, `s = 1`) alongside sharpness counterexamples.

**Main declarations**

- `PaperLib.AlgebraicGeometry.quantumHornCondition`, `PaperLib.AlgebraicGeometry.quantumHornCondition_iff`, `PaperLib.AlgebraicGeometry.quantumHornCondition_zero`, `PaperLib.AlgebraicGeometry.convex_setOf_quantumHornCondition`, `PaperLib.AlgebraicGeometry.isClosed_setOf_quantumHornCondition`, `PaperLib.AlgebraicGeometry.quantumHornCondition_comp_perm`, `PaperLib.AlgebraicGeometry.quantumHornCondition_comp_perm_iff`, `PaperLib.AlgebraicGeometry.le_mul_sub_of_grassmannianGW_ne_zero`, `PaperLib.AlgebraicGeometry.le_mul_sub_of_grassmannianGW_eq_one`, `PaperLib.AlgebraicGeometry.quantumHornCondition_iff_bounded`: the quantum Horn linear-inequality predicate on `(Fin s → Fin n → ℝ)`, its convexity, closedness, `Equiv.Perm (Fin s)`-symmetry, and finite degree bound `d ≤ s * r * (n - r)`.
- `PaperLib.AlgebraicGeometry.multiplicativeHornLocus`, `PaperLib.AlgebraicGeometry.mem_multiplicativeHornLocus_iff`, `PaperLib.AlgebraicGeometry.zero_mem_multiplicativeHornLocus`, `PaperLib.AlgebraicGeometry.multiplicativeHornLocus_subset_pi_alcove`, `PaperLib.AlgebraicGeometry.isCompact_multiplicativeHornLocus`, `PaperLib.AlgebraicGeometry.isClosed_multiplicativeHornLocus`, `PaperLib.AlgebraicGeometry.mem_multiplicativeHornLocus_comp_perm`, `PaperLib.AlgebraicGeometry.mem_multiplicativeHornLocus_comp_perm_iff`, `PaperLib.AlgebraicGeometry.specialUnitary_exists_prod_mem_conjClass_iff_mem_locus`: the realizable eigenvalue locus `ℋ(n, s) ⊆ Δ(n)^s` of ordered `s`-tuples in `SU(n)` with product `1`, its compactness, closedness, `Equiv.Perm (Fin s)`-symmetry, and `(s + 1)`-factor target-conjugacy reduction.
- `PaperLib.AlgebraicGeometry.MultiplicativeHornProperty`, `PaperLib.AlgebraicGeometry.multiplicativeHornProperty_iff`: the Agnihotri–Woodward–Teleman–Belkale equivalence between product realization in `SU(n)` and `quantumHornCondition` for rank `n` and `s` conjugacy classes.
- `PaperLib.AlgebraicGeometry.convex_multiplicativeHornLocus`, `PaperLib.AlgebraicGeometry.specialUnitary_exists_prod_mem_conjClass_iff_quantumHorn`: convexity and target-conjugacy quantum Horn consequences conditional on `MultiplicativeHornProperty`.
- `PaperLib.AlgebraicGeometry.specialUnitary_exists_prod_eq_one_of_le_one`, `PaperLib.AlgebraicGeometry.quantumHornCondition_of_le_one`, `PaperLib.AlgebraicGeometry.multiplicativeHornProperty_of_le_one`, `PaperLib.AlgebraicGeometry.specialUnitary_exists_prod_fin_zero`, `PaperLib.AlgebraicGeometry.quantumHornCondition_fin_zero`, `PaperLib.AlgebraicGeometry.multiplicativeHornProperty_fin_zero`, `PaperLib.AlgebraicGeometry.quantumHornCondition_fin_one_iff_eq_zero`, `PaperLib.AlgebraicGeometry.specialUnitary_exists_prod_fin_one_iff_quantumHornCondition`, `PaperLib.AlgebraicGeometry.multiplicativeHornProperty_fin_one`, `PaperLib.AlgebraicGeometry.classical_horn_holds_central_su2_fin_three`, `PaperLib.AlgebraicGeometry.not_exists_prod_eq_one_central_su2_fin_three_and_quantum_violation`, `PaperLib.AlgebraicGeometry.exists_prod_eq_one_and_not_quantumHornCondition_outside_alcove`: unconditional base cases (`n ≤ 1`, `s = 0`, `s = 1`) and `SU(2)` sharpness counterexamples.

**Literature-linked results**

- *theorem, exact match* — Proves convexity, closedness, permutation symmetry, and finite degree bounds d &lt;= s r (n - r) for quantum Horn inequalities; unconditional compactness, closedness, permutation symmetry, and target-conjugacy reduction for the multiplicative Horn locus; conditional convexity and target-conjugacy quantum Horn consequences; unconditional low-rank/few-factor cases; and central SU(2) quantum-violation witnesses. (32 declarations; Agnihotri & Woodward 1998; Teleman & Woodward 2003; Belkale 2007)

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Hall 2015](https://doi.org/10.1007/978-3-319-13467-3), *Lie Groups, Lie Algebras, and Representations*; [Agnihotri & Woodward 1998](https://doi.org/10.4310/mrl.1998.v5.n6.a10), *Eigenvalues of products of unitary matrices and quantum Schubert calculus*; [Teleman & Woodward 2003](https://doi.org/10.5802/aif.1957), *Parabolic bundles, products of conjugacy classes, and Gromov-Witten invariants*; [Belkale 2007](https://doi.org/10.1090/s0894-0347-07-00584-x), *Quantum generalization of the Horn conjecture*


### The Small Quantum Schubert Ring, Wronski Periodicity, and Grassmannian Gromov–Witten Invariants

`PaperLib.AlgebraicGeometry.FlagVariety.MultiplicativeHorn.QuantumSchubert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVariety/MultiplicativeHorn/QuantumSchubert.lean) · 39 public theorems · 17 definitions · 1,408 lines

The Siebert–Tian small quantum Schubert ring of the Grassmannian over an arbitrary commutative ring, Wronski periodicity of special quantum Schubert classes, classical specialization at `q = 0` and the canonical `R`-algebra isomorphism `𝒬𝒮_{k, m}(R) / ⟨q⟩ ≃ₐ[R] 𝒮_{k, m}(R)`, the free finite `R[q]`-module basis of rectangular box quantum Schubert classes of rank `(k + m).choose k` proved via bialternant modulo-`(k + m)` reduction, and genus-zero Grassmannian Gromov–Witten intersection numbers with degree bounds and closed evaluations on `Gr(1, 2) = ℙ¹`.

**Main declarations**

- `PaperLib.MvPolynomial.quantumParam`, `PaperLib.MvPolynomial.quantumSchubertIdeal`, `PaperLib.MvPolynomial.QuantumSchubertRing`, `PaperLib.MvPolynomial.quantumSchubertClass`, `PaperLib.MvPolynomial.quantumSpecialSchubertClass`.
- `PaperLib.MvPolynomial.quantumSpecialSchubertClass_eq_zero_of_Ioo`, `PaperLib.MvPolynomial.quantumSpecialSchubertClass_period`, `PaperLib.MvPolynomial.quantumSpecialSchubertClass_add_period`, `PaperLib.MvPolynomial.quantumSpecialSchubertClass_add_mul_period`, `PaperLib.MvPolynomial.quantumSchubertClass_eq_det_quantumSpecialSchubertClass`.
- `PaperLib.MvPolynomial.quantumToClassicalAlgHom`, `PaperLib.MvPolynomial.quantumToClassicalAlgHom_surjective`, `PaperLib.MvPolynomial.ker_quantumToClassicalAlgHom`, `PaperLib.MvPolynomial.quantumQuotientEquivSchubertRing`, `PaperLib.MvPolynomial.not_exists_ringHom_quantumSchubertRing_zero_zero`.
- `PaperLib.MvPolynomial.quantumSchubertBasis`, `PaperLib.MvPolynomial.module_free_quantumSchubertRing`, `PaperLib.MvPolynomial.module_finite_quantumSchubertRing`, `PaperLib.MvPolynomial.finrank_quantumSchubertRing`.
- `PaperLib.AlgebraicGeometry.grassmannianBoxDiagram`, `PaperLib.AlgebraicGeometry.rowLen_grassmannianBoxDiagram_of_lt`, `PaperLib.AlgebraicGeometry.grassmannianGW`, `PaperLib.AlgebraicGeometry.grassmannianGW_zero_eq_schubertDegree`, `PaperLib.AlgebraicGeometry.grassmannianGW_eq_zero_of_sum_card_ne`, `PaperLib.AlgebraicGeometry.grassmannianGW_eq_zero_of_mul_sub_lt`, `PaperLib.AlgebraicGeometry.grassmannianGW_comp_perm`, `PaperLib.AlgebraicGeometry.grassmannianBoxDiagram_filter_lt`, `PaperLib.AlgebraicGeometry.grassmannianGW_fin_one_filter_lt_zero`, `PaperLib.AlgebraicGeometry.grassmannianGW_one_two`, `PaperLib.AlgebraicGeometry.grassmannianGW_one_two_fin_three_eq_one_iff`.

**Literature-linked results**

- *theorem, exact match* — Proves Wronski periodicity of special quantum Schubert classes, quantum Giambelli determinantal formulas, isomorphism modulo (q) with the classical Schubert ring, free R[q]-basis rank C(k+m, k), and Gr(1, 2) Gromov–Witten evaluations. (39 declarations; Siebert & Tian 1997; Bertram 1997; Bertram, Ciocan-Fontanine & Fulton 1999)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Siebert & Tian 1997](https://doi.org/10.4310/ajm.1997.v1.n4.a2), *On quantum cohomology rings of Fano manifolds and a formula of Vafa and Intriligator*; [Bertram 1997](https://doi.org/10.1006/aima.1997.1627), *Quantum Schubert Calculus*; [Bertram, Ciocan-Fontanine & Fulton 1999](https://doi.org/10.1006/jabr.1999.7960), *Quantum Multiplication of Schur Polynomials*


### 3D Plabic Quivers from Soap Films and Braid Variety Cluster Algebras

`PaperLib.AlgebraicGeometry.FlagVariety.PlabicQuiver` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVariety/PlabicQuiver.lean) · 56 public theorems · 22 definitions · 823 lines

This module constructs the mutable/frozen bridge partition, canonical vertex ordering, half-arrow matrix $H^{u, \beta}$, and extended exchange matrix $B^{u, \beta}$ from combinatorial soap films along a Positive Distinguished Subexpression (PDS), proves skew-symmetry and mutable-column integrality of $H^{u, \beta}$, and defines the initial ice cluster seed and extended cluster algebra $\mathcal{A}(k, u, \beta)$. All definitions and theorems are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.AlgebraicGeometry.FlagVariety.isFrozenBridge`, `PaperLib.AlgebraicGeometry.FlagVariety.isMutableBridge`, `PaperLib.AlgebraicGeometry.FlagVariety.mutableBridges`, `PaperLib.AlgebraicGeometry.FlagVariety.frozenBridges`, `PaperLib.AlgebraicGeometry.FlagVariety.orderedBridges`, `PaperLib.AlgebraicGeometry.FlagVariety.numMutable`, `PaperLib.AlgebraicGeometry.FlagVariety.numFrozen`, `PaperLib.AlgebraicGeometry.FlagVariety.numVertices`, `PaperLib.AlgebraicGeometry.FlagVariety.mutableEmb`, `PaperLib.AlgebraicGeometry.FlagVariety.frozenEmb`, `PaperLib.AlgebraicGeometry.FlagVariety.frozenComplEquiv`: mutable/frozen bridge partition and canonical vertex ordering.
- `PaperLib.AlgebraicGeometry.FlagVariety.multTop`, `PaperLib.AlgebraicGeometry.FlagVariety.multBot`, `PaperLib.AlgebraicGeometry.FlagVariety.multRight`, `PaperLib.AlgebraicGeometry.FlagVariety.multLeft`, `PaperLib.AlgebraicGeometry.FlagVariety.localDoubleHalfArrow`, `PaperLib.AlgebraicGeometry.FlagVariety.halfArrowMatrix`: local multiplicities and rational half-arrow matrix.
- `PaperLib.AlgebraicGeometry.FlagVariety.plabicExtendedMatrix`, `PaperLib.AlgebraicGeometry.FlagVariety.plabicExchangeMatrix`, `PaperLib.AlgebraicGeometry.FlagVariety.plabicInitialSeed`, `PaperLib.AlgebraicGeometry.FlagVariety.plabicClusterAlgebra`: extended exchange matrix, bundled exchange matrix, initial ice seed, and extended cluster algebra.

**Main results**

- `PaperLib.AlgebraicGeometry.FlagVariety.isBridge_iff_mutable_or_frozen`, `PaperLib.AlgebraicGeometry.FlagVariety.not_isMutableBridge_and_isFrozenBridge`, `PaperLib.AlgebraicGeometry.FlagVariety.nodup_orderedBridges`, `PaperLib.AlgebraicGeometry.FlagVariety.isMutableBridge_orderedBridges_iff`, `PaperLib.AlgebraicGeometry.FlagVariety.orderedBridges_lt_iff`: bridge partition, duplicate-freeness, and total order characterization.
- `PaperLib.AlgebraicGeometry.FlagVariety.halfArrowMatrix_self`, `PaperLib.AlgebraicGeometry.FlagVariety.halfArrowMatrix_swap`, `PaperLib.AlgebraicGeometry.FlagVariety.halfArrowMatrix_transpose`, `PaperLib.AlgebraicGeometry.FlagVariety.halfArrowMatrix_mutable_int`, `PaperLib.AlgebraicGeometry.FlagVariety.plabicExtendedMatrix_cast`, `PaperLib.AlgebraicGeometry.FlagVariety.plabicExtendedMatrix_self`, `PaperLib.AlgebraicGeometry.FlagVariety.plabicExtendedMatrix_mutable_swap`: skew-symmetry and mutable-column integrality of $H^{u, \beta}$ and $B^{u, \beta}$.

**Literature-linked results**

- *theorem, exact match* — Disjointness of mutable and frozen bridges, vertex-count formulas, and integrality of mutable quiver columns. (6 declarations; Galashin, Lam, Sherman-Bennett & Speyer 2025; Casals, Gorsky, Gorsky et al. 2024)

**Sources**: [Postnikov 2006](https://doi.org/10.48550/arxiv.math/0609764), *Total positivity, Grassmannians, and networks*; [Casals, Gorsky, Gorsky et al. 2024](https://doi.org/10.1090/jams/1048), *Cluster structures on braid varieties*; [Galashin, Lam, Sherman-Bennett & Speyer 2025](https://doi.org/10.1007/s00222-025-01390-5), *Braid variety cluster structures, II: general type*


### The Global Relative Plücker Closed Immersion

`PaperLib.AlgebraicGeometry.FlagVariety.PluckerImmersion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVariety/PluckerImmersion.lean) · 23 public theorems · 10 definitions · 916 lines

For a commutative ring `R` and an `R`-module `M` (with no finiteness, freeness, or projectivity hypotheses), this module glues `Module.Grassmannian.functorPlucker` into global Grassmannian, projective-spectrum, and two-step incidence flag morphisms over `Spec (.of R)` and proves unconditionally that each is a closed immersion:

1. **Plücker chart coordinate homomorphisms and Cramer surjectivity**: `ChartAlgebra.pluckerAlgHom x : ChartAlgebra R (wedgeSingleton x) →ₐ[R] ChartAlgebra R x` evaluates pure-wedge coordinates to universal transition determinants, satisfies Cramer's column-replacement identity (`ChartAlgebra.transitionDet_update`), and is surjective (`ChartAlgebra.pluckerAlgHom_surjective`).
2. **Glued global and projective Plücker morphisms and chart Cartesian squares**: `schemePluckerHom R M k` and `projPluckerHom R M k` glue the chart morphisms over `Spec (.of R)`, intertwine `toSchemeHom` with `functorPlucker`, and form Cartesian chart pullback squares (`isPullback_chartι_schemePluckerHom`).
3. **Unconditional Grassmannian and incidence-flag Plücker closed immersions**: covering each exterior singleton chart by pure-wedge basic opens establishes `isClosedImmersion_schemePluckerHom`, `isClosedImmersion_projPluckerHom`, and `isClosedImmersion_flagPluckerHom`, together with `ℤ`-witnesses for embedded flags and Plücker quadric non-surjectivity.

**Main declarations**

- `Module.Grassmannian.ChartAlgebra.pluckerAlgHom`, `Module.Grassmannian.ChartAlgebra.pluckerAlgHom_universalLinearMap_ιMulti`, `Module.Grassmannian.ChartAlgebra.transitionDet_update`, `Module.Grassmannian.ChartAlgebra.pluckerAlgHom_surjective`, `Module.Grassmannian.isClosedImmersion_spec_pluckerAlgHom`.
- `Module.Grassmannian.schemePluckerHom`, `Module.Grassmannian.projPluckerHom`, `Module.Grassmannian.chartι_schemePluckerHom`, `Module.Grassmannian.schemePluckerHom_toSpec`, `Module.Grassmannian.toSchemeHom_schemePluckerHom`, `Module.Grassmannian.projPluckerHom_toSpec`, `Module.Grassmannian.isPullback_chartι_schemePluckerHom`.
- `Module.Grassmannian.isClosedImmersion_schemePluckerHom`, `Module.Grassmannian.isClosedImmersion_projPluckerHom`, `Module.Grassmannian.flagPluckerHom`, `Module.Grassmannian.isClosedImmersion_flagPluckerHom`.
- `Module.Grassmannian.exists_distinct_flagPluckerHom_fin_three_int`, `Module.Grassmannian.not_surjective_schemePluckerHom_fin_four_int_two`, `Module.Grassmannian.not_isIso_schemePluckerHom_fin_four_int_two`.

**Sources**: [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*


### Opposite Bruhat Cells, Parabolic Richardson Strata, and Longest-Element Duality

`PaperLib.AlgebraicGeometry.FlagVariety.RichardsonCell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVariety/RichardsonCell.lean) · 45 public theorems · 8 definitions · 916 lines

This module develops opposite Borel subgroups, opposite Bruhat and parabolic Schubert cells, parabolic Richardson strata, and longest-element Bruhat order-reversal duality for arbitrary Tits systems $(G, B, N, S)$ whose Weyl Coxeter system admits a longest element $w_0 \in W$:

- **Opposite Borel subgroups and Schubert cells**: the conjugate Borel subgroup $B^-(n_0) \coloneqq n_0 B n_0^{-1}$ attached to a normalizer lift $n_0 \in N$ of $w_0$, lift independence across coset representatives of $w_0$, opposite Bruhat cells $C_w^-(n_0) \coloneqq n_0 \cdot B(w_0 w)B = B^-(n_0) n B$ in $G$, opposite parabolic Schubert cells $C_w^{P_J, -}(n_0) \subseteq G / P_J$, opposite parabolic Schubert varieties $X_u^{P_J, -}(n_0) \subseteq G / P_J$, and open and closed parabolic Richardson strata $\mathring{R}_{u, v}^{P_J}(n_0)$ and $R_{u, v}^{P_J}(n_0)$.
- **Order-reversing duality and opposite cellular paving**: the involution $\tau_J(u) \coloneqq \mathrm{proj}_J(w_0 u)$ on minimal coset representatives $W^J$ reversing Bruhat order, the disjoint cellular paving $G / P_J = \bigsqcup_{u \in W^J} C_u^{P_J, -}(n_0)$, and the Deodhar--Richardson non-emptiness criterion $\mathring{R}_{u, v}^{P_J}(n_0) \ne \emptyset \iff u \le v$ for $u, v \in W^J$.
- **Closed Richardson interval decomposition**: disjoint decomposition of $R_{u, v}^{P_J}(n_0)$ into open Richardson strata over $u \le x \le y \le v$ in $W^J$, diagonal cell collapse $R_{u, u}^{P_J}(n_0) = \mathring{R}_{u, u}^{P_J}(n_0)$, interval containment characterization, and concrete nontrivial witnesses on $\mathrm{GL}_2(\mathbb{Q})$.

**Main declarations**

- `TauCeti.TitsSystem.oppositeBorel`, `TauCeti.TitsSystem.oppositeBorel_eq_of_mk_eq`
- `TauCeti.TitsSystem.oppositeBruhatCell`, `TauCeti.TitsSystem.oppositeBruhatCell_mk`
- `TauCeti.TitsSystem.oppositeParabolicCell`, `TauCeti.TitsSystem.oppositeParabolicVariety`
- `TauCeti.TitsSystem.openRichardsonCell`, `TauCeti.TitsSystem.closedRichardsonVariety`
- `TauCeti.TitsSystem.oppositeMinimalCosetRep`, `TauCeti.TitsSystem.oppositeMinimalCosetRepEquiv`, `TauCeti.TitsSystem.coe_oppositeMinimalCosetRepEquiv_apply`, `TauCeti.TitsSystem.oppositeMinimalCosetRepEquiv_symm`, `TauCeti.TitsSystem.bruhatLE_oppositeMinimalCosetRep_iff`
- `TauCeti.TitsSystem.oppositeParabolicCell_tfae`, `TauCeti.TitsSystem.pairwise_disjoint_oppositeParabolicCell`, `TauCeti.TitsSystem.iUnion_oppositeParabolicCell_eq_univ`, `TauCeti.TitsSystem.oppositeParabolicVariety_eq_biUnion`
- `TauCeti.TitsSystem.bruhatCell_mul_of_length_eq`, `TauCeti.TitsSystem.bruhatCell_longest_mul_subset_mul`, `TauCeti.TitsSystem.bruhatCell_inter_oppositeBruhatCell_nonempty_iff`, `TauCeti.TitsSystem.openRichardsonCell_nonempty_iff_bruhatLE`
- `TauCeti.TitsSystem.closedRichardsonVariety_eq_biUnion_openRichardsonCell`, `TauCeti.TitsSystem.closedRichardsonVariety_nonempty_iff_bruhatLE`, `TauCeti.TitsSystem.closedRichardsonVariety_self`, `TauCeti.TitsSystem.closedRichardsonVariety_subset_iff`

**Sources**: [Tits 1974](https://doi.org/10.1007/bfb0057391), *Buildings of Spherical Type and Finite BN-Pairs*; [Brion & Kumar 2005](https://doi.org/10.1007/b137486), *Frobenius Splitting Methods in Geometry and Representation Theory*; [Richardson 1992](https://doi.org/10.1016/0019-3577(92)90028-j), *Intersections of double cosets in algebraic groups*; [Deodhar 1985](https://doi.org/10.1007/bf01388520), *On some geometric aspects of Bruhat orderings. I. A finer decomposition of Bruhat cells*


### Type $A_2$ Yang–Baxter Transformation: Case 4 and Case 6 Subcase Partitions

`PaperLib.AlgebraicGeometry.FlagVariety.SemiInfiniteFlag.BraidSubcases` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVariety/SemiInfiniteFlag/BraidSubcases.lean) · 32 public theorems · 19 definitions · 1,158 lines

Subcase predicates, complete disjoint partitions, edge-type bridges, and local-window invariance wrappers for Cases 4 and 6 of the type $A_2$ Yang–Baxter transformation `pre ++ [α, α+β, β] ++ suf ↦ pre ++ [β, α+β, α] ++ suf` with `⟨α, β^∨⟩ = ⟨β, α^∨⟩ = -1`

**Main declarations**

- Case 4 subcase predicates: `IsYBCase4Active`, `IsYBSubcase41`–`IsYBSubcase48`, `isYBCase4_mid_downStep_iff`, `isYBCase4Active_stay_dichotomy`, `isYBCase4_partition`, `not_isYBSubcase45_and_46`, `isYBSubcase4_pairwise_disjoint`
- Case 6 subcase predicates: `IsYBSubcase61`–`IsYBSubcase610`, `isYBThreeStep_edges_iff`, `isYBThreeStep_partition`, `not_isYBCase4_and_isYBThreeStep`, `isYBSubcase6_unique`
- Local-window invariance wrappers: `ybCase4_vs_threeStep_samePath_oppInv`, `ybCase4_vs_threeStep_crossPath_sameInv`, `ybThreeStep_vs_threeStep_crossPath_sameInv`, `ybCase4_inactive_crossPath_sameInv`

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Lenart & Lubovsky 2014](https://doi.org/10.1007/s10801-014-0552-3), *A generalization of the alcove model and its applications*; [Lenart, Naito, Orr & Sagaki 2023](https://doi.org/10.1016/j.aim.2023.109037), *Inverse K-Chevalley formulas for semi-infinite flag manifolds, II: Arbitrary weights in ADE type*


### Semi-Infinite Flag Manifolds: Simply-Laced Equivariant $K$-Theory Weight Module

`PaperLib.AlgebraicGeometry.FlagVariety.SemiInfiniteFlag.WeightModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVariety/SemiInfiniteFlag/WeightModule.lean) · 15 public theorems · 2 definitions · 693 lines

Construction under standard Lean axioms of the `WeightGroupAlgebra P`-module structure on `SemiInfKGroup P` modeling the $(H \times \mathbb{C}^*)$-equivariant $K$-group $\mathbf{K} \subset K_{H \times \mathbb{C}^*}(\mathbf{Q}_G^{\mathrm{rat}})$ of the semi-infinite flag manifold for every simply-laced finite irreducible reduced crystallographic root system `(P, b)` over a characteristic-zero field `R` (Kato–Naito–Sagaki 2020, Sec. 6 & Thm. 6.5; Orr 2023, Thm. 5.1; Kouno–Naito–Orr–Sagaki 2021, Thm. 3.14). The action is constructed via alcove-path walk sums (`AlcoveWeightModule`) and characteristic-zero rational-model transport (`RationalTransport`), including on type `E₈`:

1. **Simply-laced equivariant $K$-theory weight module and KNOS formula**: `semiInfWeightModule`, `semiInfWeightModule_isScalarTower`, `semiInfWeightAction`, `semiInfWeightAction_zero`, `semiInfWeightAction_add`, `semiInfWeightAction_smul`, `semiInfWeightAction_add_right`, `semiInfWeightAction_sum`, `semiInfWeightAction_twistShift`, `semiInfWeightAction_schubertLineBundle`, `knos_inverseKChevalley_minuscule`, `semiInfWeightAction_ne_self_of_isSimplyLaced` (nontriviality on all simply-laced types, including `E₈`), and `kns_orr_knos_semiInfKGroup_weightModule`.
2. **Rank-one model and hypothesis-sharpness counterexamples**:
- `exists_nontrivial_twistShift_equivariant_weightModule_typeA_one`: explicit construction of a nontrivial `twistShift`-equivariant `WeightGroupAlgebra`-module structure on type `A₁` via invertible operators `T₊, T₋`.
- `exists_not_twistShift_equivariant`: explicit `LaurentPolynomial ℤ`-linear `WeightGroupAlgebra`-module failing `twistShift`-equivariance for every finite irreducible reduced crystallographic root system over an integral domain of characteristic zero.
- `exists_trivial_module_satisfies_knos_typeE8`: on type `E₈`, the trivial augmentation module satisfies `IsScalarTower`, `twistShift`-equivariance, and (vacuously) the KNOS minuscule formula, showing `classifiedDynkinType b ≠ .E8` is sharp for KNOS-uniqueness.

**Main declarations**

- All declarations live in `namespace PaperLib.RootPairing.SemiInfiniteFlag`:
- `semiInfWeightModule`, `semiInfWeightModule_isScalarTower`, `semiInfWeightAction`, `semiInfWeightAction_twistShift`, `knos_inverseKChevalley_minuscule`, `semiInfWeightAction_ne_self_of_isSimplyLaced`, `kns_orr_knos_semiInfKGroup_weightModule`
- `exists_nontrivial_twistShift_equivariant_weightModule_typeA_one`
- `exists_not_twistShift_equivariant`
- `exists_trivial_module_satisfies_knos_typeE8`

**Sources**: [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; Bourbaki 2002, *Lie Groups and Lie Algebras: Chapters 4–6*; [Kato, Naito & Sagaki 2020](https://doi.org/10.1215/00127094-2020-0015), *Equivariant K-theory of semi-infinite flag manifolds and the Pieri–Chevalley formula*; [Orr 2023](https://doi.org/10.1007/s00029-023-00848-9), *Equivariant K-theory of the semi-infinite flag manifold as a nil-DAHA module*; [Kouno, Naito, Orr & Sagaki 2021](https://doi.org/10.1017/fms.2021.45), *Inverse K-Chevalley formulas for semi-infinite flag manifolds, I: minuscule weights in ADE type*; [Kato 2025](https://doi.org/10.4007/annals.2025.202.3.2), *Loop structure on equivariant K-theory of semi-infinite flag manifolds*


### Combinatorial Soap Films Along Positive Distinguished Subexpressions

`PaperLib.AlgebraicGeometry.FlagVariety.SoapFilm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVariety/SoapFilm.lean) · 45 public theorems · 14 definitions · 675 lines

Right-to-left combinatorial soap film states on $n$ strands, local bridge and crossing transitions, recursive soap film propagation along a Positive Distinguished Subexpression (PDS), Coxeter monotonicity invariants, linearized region-indicator transitions at crossings, and Case A / Case B inductive shift identities.

**Main declarations**

- `BraidVariety.StrandRel`, `BraidVariety.SoapState`: strand passage relation and slice state of a soap film.
- `BraidVariety.soapBridgeStep`, `BraidVariety.soapCrossingStep`, `BraidVariety.soapStep`, `BraidVariety.soapFilm`: local transitions and recursive right-to-left soap film propagation.
- `BraidVariety.SoapState.IsMonotoneFor`, `BraidVariety.soapFilm_isMonotoneFor`, `BraidVariety.soapCrossingStep_reg_int`: Coxeter monotonicity invariant and linearized crossing indicator formula.
- `BraidVariety.soapFilm_caseB_succ`, `BraidVariety.soapFilm_caseB_zero`, `BraidVariety.soapFilm_caseA_succ`, `BraidVariety.soapFilm_caseA_zero`: Case A and Case B shift identities.

**Sources**: [Postnikov 2006](https://doi.org/10.48550/arxiv.math/0609764), *Total positivity, Grassmannians, and networks*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Galashin, Lam, Sherman-Bennett & Speyer 2025](https://doi.org/10.1007/s00222-025-01390-5), *Braid variety cluster structures, II: general type*; [Marsh & Rietsch 2004](https://doi.org/10.1090/s1088-4165-04-00230-4), *Parametrizations of flag varieties*


### Infinitesimal Deformations and Zariski Tangent Spaces of Partial Flag Schemes

`PaperLib.AlgebraicGeometry.FlagVariety.TangentSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVariety/TangentSpace.lean) · 34 public theorems · 18 definitions · 1,021 lines

First-order deformation theory and parabolic Zariski tangent spaces for multi-step quotient flags `(F₀, …, F_{r-1}) ∈ ∏_t G(k t, A ⊗[R] M; A)` (`i ≤ j → Fᵢ ≤ Fⱼ`) along `TrivSqZeroExt A I` and `DualNumber A`:

1. Two-step square-zero lift nestedness (`squareZeroLift_le_iff`), parabolic compatibility (`IsFlagTangentCompatible`, `flagSquareZeroTangentSubmodule`, `flagTangentSubmodule`), and adjacent-step reduction (`mem_flagTangentSubmodule_iff_succ`).
2. Multi-step fiber bijections (`flagSquareZeroFiberEquiv`, `flagDualNumberFiberEquiv`) with zero sections and base-change naturality (`flagDualNumberFiberEquiv_naturality`).
3. Nested complement splitting (`exists_isCompl_comap_of_le`, `flagTangentSplitEquiv`), finite projectivity (`instFiniteFlagTangentSubmodule`, `instProjectiveFlagTangentSubmodule`), and stalk rank `(n - k 0) * k 0 + ∑ t, (k t.castSucc - k t.succ) * k t.succ` (`n.choose 2` for complete flags via `rankAtStalk_completeFlagTangent`).
4. Integral witnesses on `Fin 3 → ℤ` (`intCompleteFlag3`, nontrivial dual-number deformation, and compatibility failure).

**Main definitions**

- `PaperLib.AlgebraicGeometry.FlagVariety.IsFlagTangentCompatible`, `PaperLib.AlgebraicGeometry.FlagVariety.flagSquareZeroTangentSubmodule`, `PaperLib.AlgebraicGeometry.FlagVariety.flagTangentSubmodule`, `PaperLib.AlgebraicGeometry.FlagVariety.flagTangentLinearEquivSquareZeroSelf`
- `PaperLib.AlgebraicGeometry.FlagVariety.flagSquareZeroFiberEquiv`, `PaperLib.AlgebraicGeometry.FlagVariety.flagDualNumberFiberEquiv`
- `PaperLib.AlgebraicGeometry.FlagVariety.flagTangentSplitEquiv`, `PaperLib.AlgebraicGeometry.FlagVariety.flagTangentSubmoduleOneEquiv`, `PaperLib.AlgebraicGeometry.FlagVariety.intCompleteFlag3`

**Main results**

- `PaperLib.AlgebraicGeometry.FlagVariety.squareZeroLift_le_iff`, `PaperLib.AlgebraicGeometry.FlagVariety.squareZeroLift_le_iff_of_le`, `PaperLib.AlgebraicGeometry.FlagVariety.dualNumberFiberEquiv_le_iff`
- `PaperLib.AlgebraicGeometry.FlagVariety.mem_flagTangentSubmodule_iff_succ`, `PaperLib.AlgebraicGeometry.FlagVariety.flagDualNumberFiberEquiv_naturality`
- `PaperLib.AlgebraicGeometry.FlagVariety.exists_isCompl_comap_of_le`, `PaperLib.AlgebraicGeometry.FlagVariety.rankAtStalk_flagTangentSubmodule`, `PaperLib.AlgebraicGeometry.FlagVariety.rankAtStalk_completeFlagTangent`
- `PaperLib.AlgebraicGeometry.FlagVariety.exists_nontrivial_flagDualNumber_deformation_int`, `PaperLib.AlgebraicGeometry.FlagVariety.exists_not_isFlagTangentCompatible_int`

**Sources**: Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


