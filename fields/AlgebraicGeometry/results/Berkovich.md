# Berkovich

Area `PaperLib.AlgebraicGeometry.Berkovich` of DeepMind's PaperLib: 20 modules, 775 public theorems, 143 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdicInterop/AffinoidSupport` | 14 | Affinoid Scheme Support Morphisms |
| `AdicInterop/Connected` | 55 | Idempotent-Clopen Boolean Duality and Connectedness for Adic Spaces |
| `AdicInterop/RankOneTate` | 65 | Rank-One Adic Valuations, Hausdorff Quotients, Tate Algebras, and Affinoid Subdomains |
| `AdicInterop/SpectrumComparison` | 56 | Interoperability Between Bounded Berkovich Spectra |
| `CartierSeries` | 15 | Cartier Divisor Graded Linear Series, Valuative Chart Domination, and Local Vanishing |
| `CutkoskyProof` | 2 | Proof of Cutkosky's Volume-as-a-Limit Theorem |
| `FredholmNewtonPolygon` | 14 | Berkovich Residue Valuation Fields and Continuity of Fredholm Newton Polygons |
| `LeafMultiplicity` | 5 | Leaf-Multiplicity Squeeze Theorem for Graded Linear Series over Arbitrary Fields |
| `Seminorm` | 74 | Berkovich Multiplicative Seminorms and Distinguished Coefficient Tuples |
| `Spectrum` | 71 | Berkovich Spectra, Zariski Support Sections, and Valuation Spectrum Bridges |
| `TateSlice/Basic` | 57 | Unit-Polyradius Tate Algebras: Core Constructors and Gauss Norm API |
| `TateSlice/Eval` | 42 | Polydisc Evaluation and Last-Coordinate Multi-Index Splitting for Tate Algebras |
| `TateSlice/Slice` | 55 | Last-Coordinate Slice Expansions and Canonical Embeddings for Tate Algebras |
| `ValuationExtension/ExtensionData` | 1 | Valuation-Extension Package for Finite Extensions of Rational Function Fields |
| `ValuationExtension/MinpolyBounds` | 5 | Minimal-Polynomial Degree and Newton-Polygon Coordinate Bounds |
| `ValuativeTree/Equivalence` | 31 | Value-Group Equivalence, Pullback Embeddings, and Valuation Subrings |
| `ValuativeTree/Tree` | 51 | Valuation Spectrum Bridge, Valuative Trees, and Evaluation-Valuation Stars |
| `ValuativeTree/ValueGroup` | 76 | Additive Value Groups, Valuative Tree Orders, and Induced Valuations |
| `WeierstrassPreparation/Basic` | 51 | Weierstrass Polynomials, Distinguished Series, and Contracting Tail-Shift Iteration |
| `WeierstrassPreparation/Preparation` | 35 | Weierstrass Preparation, Strict Refinement, and Concrete Witnesses |

### Affinoid Scheme Support Morphisms

`PaperLib.AlgebraicGeometry.Berkovich.AdicInterop.AffinoidSupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Berkovich/AdicInterop/AffinoidSupport.lean) · 14 public theorems · 5 definitions · 660 lines

For a complete Hausdorff sheafy Huber pair `S = (A, A⁺)`, this module constructs the affinoid scheme support morphisms from the locally ringed spaces underlying the presentation-dependent and canonical affinoid adic spaces (`TauCeti.AdicSpace.ofPresentation` and `TauCeti.AdicSpace.ofPair`) to `Spec A`, proves their universal global-sections adjunction identities and contravariant naturality in Huber-pair morphisms `φ : Pair.Hom S T`, and shows that on underlying topological spaces they agree with the valuation support map `suppFun`.

**Main definitions**

- `PaperLib.AdicSpace.ofPresentationGlobalSectionsIso`, `PaperLib.AdicSpace.ofPresentationToSpec`: canonical global-sections isomorphism and affinoid scheme support morphism `(ofPresentation S P hP hsheaf).toLocallyRingedSpace ⟶ Spec A` for an explicit compatible pair of definition `P`.
- `PaperLib.AdicSpace.ofPairGlobalSectionsIso`, `PaperLib.AdicSpace.ofPairToSpec`: canonical global-sections isomorphism and affinoid scheme support morphism `Spa(A, A⁺)^{\mathrm{LRS}} ⟶ Spec A` independent of a chosen pair of definition.

**Main results**

- `PaperLib.AdicSpace.toSpecHomEquiv_ofPresentationToSpec`, `PaperLib.AdicSpace.ofPresentationGlobalSectionsIso_inv_comp_germ`, `PaperLib.AdicSpace.ofPresentationToSpec_base_apply`, `PaperLib.AdicSpace.ofPresentationToSpec_base_eq`, `PaperLib.AdicSpace.comapOfPresentation_ofPresentationGlobalSectionsIso_inv`, `PaperLib.AdicSpace.comapOfPresentation_ofPresentationToSpec`, `PaperLib.AdicSpace.ofPresentationPairChangeIso_comp_ofPresentationToSpec`: global-sections adjunction characterization, germ compatibility, pointwise and function-level support formulas, and contravariant and pair-change naturality at the presentation level.
- `PaperLib.AdicSpace.toSpecHomEquiv_ofPairToSpec`, `PaperLib.AdicSpace.ofPresentationGlobalSectionsIso_inv_comp_ofPairIsoOfPresentation`, `PaperLib.AdicSpace.ofPairToSpec_eq_ofPairIsoOfPresentation_comp`, `PaperLib.AdicSpace.ofPairToSpec_base_apply`, `PaperLib.AdicSpace.ofPairToSpec_base_eq`, `PaperLib.AdicSpace.comapOfPair_ofPairGlobalSectionsIso_inv`, `PaperLib.AdicSpace.comapOfPair_ofPairToSpec`: global-sections adjunction characterization, presentation comparison, identification with `suppFun` under `ofPairHomeomorph`, and contravariant naturality for `ofPairToSpec`.

**Sources**: [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley lectures on p-adic geometry*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Idempotent-Clopen Boolean Duality and Connectedness for Adic Spaces

`PaperLib.AlgebraicGeometry.Berkovich.AdicInterop.Connected` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Berkovich/AdicInterop/Connected.lean) · 55 public theorems · 13 definitions · 809 lines

This module establishes the Boolean-algebra order isomorphism between global idempotent sections and clopen subsets on sheafy pre-adic spaces, adic spaces, and complete Hausdorff sheafy affinoid adic spectra, together with the resulting characterizations of connectedness (including the 4-way `TFAE` via `CanonicalReduction`) and concrete `p`-adic connectedness and separation results.

**Main definitions**

- `PaperLib.PreAdicSpace.nonvanishingLocus`, `PaperLib.PreAdicSpace.idempotentOrderIsoClopens`, `PaperLib.PreAdicSpace.idempotentEquivClopens`: stalk nonvanishing loci and Boolean order isomorphisms between idempotent global sections and `Clopens` on sheafy pre-adic spaces.
- `PaperLib.AdicSpace.idempotentOrderIsoClopens`, `PaperLib.AdicSpace.idempotentEquivClopens`: Boolean order isomorphism and bijection between idempotent global sections and `Clopens` on adic spaces.
- `PaperLib.ValuationSpectrum.spaNonvanishingLocus`, `PaperLib.ValuationSpectrum.pairPlusIdempotentOrderIso`, `PaperLib.ValuationSpectrum.pairPlusIdempotentEquiv`, `PaperLib.ValuationSpectrum.spaIdempotentOrderIsoClopens`, `PaperLib.ValuationSpectrum.spaIdempotentEquivClopens`, `PaperLib.ValuationSpectrum.spaCanonicalReductionIdempotentEquivClopens`: nonvanishing loci on `spa`, idempotent transport between `S.plus`, `A`, and `CanonicalReduction A`, and clopen duality on complete Hausdorff sheafy affinoid adic spectra.

**Main results**

- `PaperLib.IsIdempotentElem.mem_of_isIntegrallyClosedIn`, `PaperLib.IsIdempotentElem.mem_plus`: idempotents lie in every integrally closed subring and in the Huber-pair plus subring `S.plus`.
- `PaperLib.PreAdicSpace.nonempty_iff_nontrivial_globalSections`, `PaperLib.PreAdicSpace.connectedSpace_iff`, `PaperLib.AdicSpace.connectedSpace_iff`: nonemptiness and connectedness criteria for sheafy pre-adic spaces and adic spaces in terms of global sections and idempotents.
- `PaperLib.ValuationSpectrum.nontrivial_iff_nontrivial_canonicalReduction`, `PaperLib.ValuationSpectrum.connectedSpace_spa_tfae`: Hausdorff nontriviality equivalence and 4-way connectedness `TFAE` for complete Hausdorff sheafy Huber pairs via `CanonicalReduction`.
- `PaperLib.ValuationSpectrum.connectedSpace_spa_padic`, `PaperLib.ValuationSpectrum.connectedSpace_spa_padicInt`, `PaperLib.ValuationSpectrum.nonempty_spa_padic_prod`, `PaperLib.ValuationSpectrum.not_connectedSpace_spa_padic_prod`: connectedness of `Spa(ℚ_[p], ℤ_[p])` and `Spa(ℤ_[p], ℤ_[p])`, and nonemptiness and disconnectedness of `Spa(ℚ_[p] × ℚ_[p], ℤ_[p] × ℤ_[p])`.

**Sources**: [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley lectures on p-adic geometry*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Rank-One Adic Valuations, Hausdorff Quotients, Tate Algebras, and Affinoid Subdomains

`PaperLib.AlgebraicGeometry.Berkovich.AdicInterop.RankOneTate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Berkovich/AdicInterop/RankOneTate.lean) · 65 public theorems · 16 definitions · 1,231 lines

This module bridges Huber's continuous valuation spectrum `Cont(A)`, the affinoid adic spectrum `Spa(A, A°)`, the maximal-point Hausdorff quotient `Spa(A, A°)ₛₑₚ`, and affinoid adic spaces `TauCeti.AdicSpace.ofPair` with both bounded Berkovich spectrum carriers `_root_.BerkovichSpectrum A` and `AlgebraicGeometry.BerkovichSpectrum A`, and specializes the comparison to multivariate Tate algebras `MvPowerSeries.TateAlgebra n F` and Huber/Berkovich rational, Weierstrass, and Laurent affinoid subdomain loci.

**Main declarations**

- `AlgebraicGeometry.BerkovichAdicInterop.contRankLeOne`, `AlgebraicGeometry.BerkovichAdicInterop.mem_spa_powerBoundedSubring_of_mem_contRankLeOne`, `AlgebraicGeometry.BerkovichAdicInterop.contRankLeOneHomeomorphSpaRankLeOne`: automatic membership of every continuous rank-at-most-one valuation on a Tate ring in `Spa(A, A°)` and its homeomorphism with `spaRankLeOne (powerBoundedSubring A)`.
- `AlgebraicGeometry.BerkovichAdicInterop.rankOneContToBerkovich`, `AlgebraicGeometry.BerkovichAdicInterop.rankOneContToAlgGeomSpectrum`, `AlgebraicGeometry.BerkovichAdicInterop.berkovichToRankOneCont`, `AlgebraicGeometry.BerkovichAdicInterop.bijective_rankOneContToBerkovich`, `AlgebraicGeometry.BerkovichAdicInterop.bijective_rankOneContToAlgGeomSpectrum`: continuous canonical bijections between `contRankLeOne A` and both Berkovich spectrum carriers.
- `AlgebraicGeometry.BerkovichAdicInterop.spaSepHomeomorphAlgGeomSpectrum`, `AlgebraicGeometry.BerkovichAdicInterop.hausdorffQuotient_rankOne_bridge`, `AlgebraicGeometry.BerkovichAdicInterop.affinoidAdicToAlgGeomSpectrum`, `AlgebraicGeometry.BerkovichAdicInterop.affinoidAdicToAlgGeomSpectrum_comapOfPair`: maximal-generalization / Hausdorff-quotient identification `Spa(A, A°)ₛₑₚ ≃ₜ ℳ(A)` and functorial compatibility with `TauCeti.AdicSpace.ofPairHomeomorph` and `comapOfPair`.
- `AlgebraicGeometry.BerkovichAdicInterop.tateGaussPoint`, `AlgebraicGeometry.BerkovichAdicInterop.tateGaussPoint_isMultiplicative`, `AlgebraicGeometry.BerkovichAdicInterop.tateGaussPoint_mem_spectrum`, `AlgebraicGeometry.BerkovichAdicInterop.tateEvalPoint`, `AlgebraicGeometry.BerkovichAdicInterop.tateEvalAlgGeomPoint`: Gauss point seminorm, Shilov maximality, and restricted power series evaluation compatibility on `MvPowerSeries.TateAlgebra n F`.
- `AlgebraicGeometry.BerkovichAdicInterop.berkovichRationalLocus`, `AlgebraicGeometry.BerkovichAdicInterop.rationalDomain_preimage_closed`, `AlgebraicGeometry.BerkovichAdicInterop.weierstrassLocus`, `AlgebraicGeometry.BerkovichAdicInterop.laurentLocus`: closedness, compactness, and Huber `rationalSubset` preimage compatibility for rational, Weierstrass, and Laurent affinoid subdomain loci.

**Sources**: [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Huber 1993](https://doi.org/10.1007/bf02571668), *Continuous valuations*; [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*; [Berkovich 1993](https://doi.org/10.1007/bf02712916), *Étale cohomology for non-Archimedean analytic spaces*


### Interoperability Between Bounded Berkovich Spectra

`PaperLib.AlgebraicGeometry.Berkovich.AdicInterop.SpectrumComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Berkovich/AdicInterop/SpectrumComparison.lean) · 56 public theorems · 17 definitions · 870 lines

This module constructs the canonical interoperability bridge between the two bounded Berkovich spectrum carriers in `PaperLib`:

- `_root_.BerkovichSpectrum A` (`PaperLib.AlgebraicGeometry.Berkovich.Spectrum`), consisting of bounded ultrametric multiplicative ring seminorms on a seminormed ring `A`, and
- `AlgebraicGeometry.BerkovichSpectrum A` (`PaperLib.AlgebraicGeometry.NonarchimedeanMongeAmpere.BerkovichSpectrum`), consisting of all bounded multiplicative ring seminorms on `A` (with closed ultrametric locus `AlgebraicGeometry.BerkovichSpectrum.ultrametricLocus A`).

**Main definitions**

- `AlgebraicGeometry.BerkovichAdicInterop.toAlgGeomSpectrum`, `AlgebraicGeometry.BerkovichAdicInterop.toUltrametricLocus`, `AlgebraicGeometry.BerkovichAdicInterop.ofUltrametricLocus`, `AlgebraicGeometry.BerkovichAdicInterop.ultrametricLocusHomeomorph`: forgetful embedding and canonical homeomorphism `_root_.BerkovichSpectrum A ≃ₜ AlgebraicGeometry.BerkovichSpectrum.ultrametricLocus A` for every seminormed ring `A`.
- `AlgebraicGeometry.BerkovichAdicInterop.spectrumHomeomorph`: canonical pointwise-evaluation homeomorphism `_root_.BerkovichSpectrum A ≃ₜ AlgebraicGeometry.BerkovichSpectrum A` for any commutative ultrametric seminormed ring `A`.
- `AlgebraicGeometry.BerkovichAdicInterop.quotientAbsVal`, `AlgebraicGeometry.BerkovichAdicInterop.residueAbsVal`, `AlgebraicGeometry.BerkovichAdicInterop.berkovichResidueAbsVal`, `AlgebraicGeometry.BerkovichAdicInterop.algGeomResidueAbsVal`, `AlgebraicGeometry.BerkovichAdicInterop.CompletedResidueField`, `AlgebraicGeometry.BerkovichAdicInterop.AlgGeomCompletedResidueField`, `AlgebraicGeometry.BerkovichAdicInterop.toCompletedResidueField`, `AlgebraicGeometry.BerkovichAdicInterop.toAlgGeomCompletedResidueField`, `AlgebraicGeometry.BerkovichAdicInterop.completedResidueFieldEquiv`: completed residue-field valuations `ℋ(x)`, canonical characters, and their isometric ring isomorphism under `spectrumHomeomorph`.
- `AlgebraicGeometry.BerkovichAdicInterop.boundedComap`: contravariant pullback along linearly norm-bounded ring homomorphisms.

**Main results**

- `AlgebraicGeometry.BerkovichAdicInterop.range_toAlgGeomSpectrum`, `AlgebraicGeometry.BerkovichAdicInterop.isClosedEmbedding_toAlgGeomSpectrum`: closed embedding of `_root_.BerkovichSpectrum A` into `AlgebraicGeometry.BerkovichSpectrum A` onto the ultrametric locus.
- `AlgebraicGeometry.BerkovichAdicInterop.isUltrametric_of_isUltrametricDist`, `AlgebraicGeometry.BerkovichAdicInterop.ultrametricLocus_eq_univ_of_isUltrametricDist`, `AlgebraicGeometry.BerkovichAdicInterop.evalSeminorm_spectrumHomeomorph`, `AlgebraicGeometry.BerkovichAdicInterop.compactSpace_algGeom_iff_berkovich`, `AlgebraicGeometry.BerkovichAdicInterop.t2Space_algGeom_iff_berkovich`: automatic ultrametricity on commutative ultrametric seminormed rings and topological transfer across `spectrumHomeomorph`.
- `AlgebraicGeometry.BerkovichAdicInterop.supportIdeal_eq_bridge`, `AlgebraicGeometry.BerkovichAdicInterop.toPrimeSpectrum_spectrumHomeomorph`, `AlgebraicGeometry.BerkovichAdicInterop.toValuation_spectrumHomeomorph`, `AlgebraicGeometry.BerkovichAdicInterop.toSpv_spectrumHomeomorph`: exact compatibility of prime support kernels, Zariski support maps, and Huber valuation-spectrum embeddings.
- `AlgebraicGeometry.BerkovichAdicInterop.norm_completedResidueFieldEquiv`, `AlgebraicGeometry.BerkovichAdicInterop.completedResidueFieldEquiv_toCompletedResidueField`: isometry and character intertwining for completed residue fields.
- `AlgebraicGeometry.BerkovichAdicInterop.comap_spectrumHomeomorph_natural`, `AlgebraicGeometry.BerkovichAdicInterop.comap_spectrumHomeomorph_contractive_natural`, `AlgebraicGeometry.BerkovichAdicInterop.comap_spectrumHomeomorph_algHom_natural`: naturality of `spectrumHomeomorph` under bounded ring and algebra homomorphisms.

**Sources**: [Berkovich 2012](https://doi.org/10.1090/surv/033), *Spectral Theory and Analytic Geometry over Non-Archimedean Fields*; [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Huber 1993](https://doi.org/10.1007/bf02571668), *Continuous valuations*; [Berkovich 1993](https://doi.org/10.1007/bf02712916), *Étale cohomology for non-Archimedean analytic spaces*; [Temkin 2014](https://doi.org/10.1007/978-3-319-11029-5_1), *Introduction to Berkovich Analytic Spaces*


### Cartier Divisor Graded Linear Series, Valuative Chart Domination, and Local Vanishing

`PaperLib.AlgebraicGeometry.Berkovich.CartierSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Berkovich/CartierSeries.lean) · 15 public theorems · 3 definitions · 803 lines

This module supplies the scheme-theoretic bridge between Picard line-bundle classes on a proper variety $X$ over an arbitrary field $k$ and graded linear series in the function field $k(X)$:

1. **Zero-dimensional case**: On a $0$-dimensional proper variety $X$ over $k$, every Picard class is trivial, has finite $0$-th cohomology, and has constant volume ratio.
2. **Cartier divisor cover and graded linear series**: Every Picard class $a \in \mathrm{Pic}(X)$ is represented by a Cartier divisor $D$ admitting a finite nonempty affine open cover $U_0, \dots, U_{r-1}$ with local equations $g_0, \dots, g_{r-1} \in k(X)^\times$ normalized so that $g_0 = 1$, identifying $\Gamma(X, \mathcal{O}_X(mD))$ with the graded linear series $W_m = \{ f \in k(X) \mid \forall i,\, g_i^m f \in \mathcal{O}_X(U_i) \}$.
3. **Valuative criterion chart domination**: Every valuation subring $V \subseteq k(X)$ containing $k$ contains $\mathcal{O}_X(U_i)$ for some chart $U_i$ of the cover.
4. **Local vanishing along closed subschemes**: If a section $s \in \Gamma(X, \mathcal{O}_X(D))$ pulls back to $0$ on a closed subscheme $V(\mathcal{I}) \hookrightarrow X$, then on any affine open $U$ where $D|_U = \mathrm{div}(g)$, the local coordinate $a \in \mathcal{O}_X(U)$ with $a = g \cdot s$ lies in $\mathcal{I}(U)$.

**Main declarations**

- `AlgebraicGeometry.CutkoskyProof.finiteCohomology_and_limit_of_varietyDim_eq_zero`, `exists_finrank_bound_of_varietyDim_eq_zero`: $0$-dimensional proper-variety volume limit and degree-$0$ section bound.
- `AlgebraicGeometry.CutkoskyProof.exists_cartierDivisor_affineCover`, `cartierSeries`, `isGradedLinearSeries_cartierSeries`, `globalSectionsCartierEquiv`: Cartier divisor affine covers and their associated graded linear series in $k(X)$.
- `AlgebraicGeometry.CutkoskyProof.finiteCohomology_pow_iff_finiteDimensional_cartierSeries`, `cohomologyFinrank_pow_eq_finrank_cartierSeries`: identification of $H^0(X, a^m)$ finiteness and dimension with `cartierSeries`.
- `AlgebraicGeometry.CutkoskyProof.exists_chart_range_le_valuationSubring`: valuative criterion chart domination on proper varieties.
- `AlgebraicGeometry.CutkoskyProof.pullbackGlobalSectionsLinearMap`, `mem_ideal_of_pullbackGlobalSections_eq_zero`, `vanishingIdeal_closure_fromSpec_ideal`, `range_subschemeι_vanishingIdeal_closure_fromSpec_ne_univ`: local vanishing along closed subschemes and prime-closure ideal restriction.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Debarre 2001](https://doi.org/10.1007/978-1-4757-5406-3), *Higher-Dimensional Algebraic Geometry*; [Cutkosky 2014](https://doi.org/10.1016/j.aim.2014.07.004), *Asymptotic multiplicities of graded families of ideals and linear series*; [Anderson 2012](https://doi.org/10.1007/s00208-012-0880-3), *Okounkov bodies and toric degenerations*; [Mustaţǎ 2002](https://doi.org/10.1016/s0021-8693(02)00112-6), *On multiplicities of graded sequences of ideals*


### Proof of Cutkosky's Volume-as-a-Limit Theorem

`PaperLib.AlgebraicGeometry.Berkovich.CutkoskyProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Berkovich/CutkoskyProof.lean) · 2 public theorems · 0 definitions · 924 lines

This module completes the proof under standard Lean axioms of Cutkosky's volume-as-a-limit theorem (`AlgebraicGeometry.CutkoskyProof.cutkosky_volume_limit_proof`) for every proper algebraic variety $X$ over an arbitrary field $k$ and every Picard line-bundle class $a \in \mathrm{Pic}(X)$:

1. **Noether Normalization & Valuation Setup** (`exists_noetherNormalization_extension`, `exists_cartier_valuation_setup`): on a proper variety $X$ of dimension $d \ge 1$, apply Noether normalization to the coordinate ring of an affine chart $U_0$ of a Cartier trivializing cover, extend the lexicographic flag valuation on $k(X_0, \dots, X_{d-1})$ to a rank-$d$ valuation $v$ on $k(X)$ with finite residue degree $[k_v : k] < \infty$, and combine the valuative criterion of properness (`exists_chart_range_le_valuationSubring`) with the valuation characterization of integral closure (`iInf_valuationSubring_superset`) to establish uniform boundedness of the rescaled valuation semigroup of the Cartier linear series $W_\bullet$.
2. **Universal Finite Cohomology & Polynomial Growth Bound** (`finiteCohomology_and_finrank_poly_bound`): deduce $\dim_k H^0(X, a^m) < \infty$ for all $m \in \mathbb{N}$ and $\dim_k H^0(X, a^m) \le C (m + 1)^{\dim_k X}$ on every proper variety $X$ over $k$ (both $d = 0$ and $d \ge 1$).
3. **Full Group Generation & Convergence** (`cutkosky_volume_limit_proof`): when $\mathrm{vol}^{\infty}_{k,d}(X, a) = 0$, the volume ratio converges trivially to $0$. When $\mathrm{vol}^{\infty}_{k,d}(X, a) > 0$, clear denominators of the local Cartier equations and valuation-basis functions on every chart $U_i$, apply the universal degree-$(d-1)$ polynomial bound to the finitely many integral closed subvarieties corresponding to the minimal primes of those denominators, extract a nonzero global section $s \in H^0(X, mD)$ vanishing on all of them, take a uniform radical power $h = f^N$ to generate the full lattice $\Gamma \times \mathbb{Z}$, and conclude convergence by `tendsto_finrank_div_pow_of_finite_residueField`.

**Main declarations**

- `AlgebraicGeometry.CutkoskyProof.finiteCohomology_and_finrank_poly_bound`: universal finite-dimensionality of $H^0(X, a^m)$ and degree-$\mathrm{dim}_k X$ polynomial section-growth bound on proper varieties over arbitrary fields.
- `AlgebraicGeometry.CutkoskyProof.cutkosky_volume_limit_proof`: proof in Lean under standard Lean axioms of Cutkosky's volume-as-a-limit theorem on proper varieties over arbitrary fields.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Cutkosky 2004](https://doi.org/10.1090/gsm/063), *Resolution of Singularities*; [Cutkosky 2014](https://doi.org/10.1016/j.aim.2014.07.004), *Asymptotic multiplicities of graded families of ideals and linear series*; [Cutkosky 2015](https://doi.org/10.1142/s0219498815400022), *Teissier's problem on inequalities of nef divisors*; [Mustaţǎ 2002](https://doi.org/10.1016/s0021-8693(02)00112-6), *On multiplicities of graded sequences of ideals*


### Berkovich Residue Valuation Fields and Continuity of Fredholm Newton Polygons

`PaperLib.AlgebraicGeometry.Berkovich.FredholmNewtonPolygon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Berkovich/FredholmNewtonPolygon.lean) · 14 public theorems · 7 definitions · 1,125 lines

This module connects bounded Berkovich spectra (`BerkovichSpectrum A`) over `p`-adic Banach and seminormed `ℚ_[p]`-algebras with `TauCeti`'s Newton polygon theory (`PowerSeries.newtonPolygon`), proving continuity of Newton polygon heights and uniform positive slope-gap bounds on compact Berkovich spaces under standard Lean axioms:

1. **Strict vertex criterion and two-point chord characterization for lower convex envelopes** (`PowerSeries.lowerConvexEnvelope_eq_of_unitSlope_lt`, `PowerSeries.coe_le_lowerConvexEnvelope_iff_chords`): proves that any strict slope break `unitSlope h (n₀ - 1) < unitSlope h n₀` of `h = lowerConvexEnvelope a` forces `h n₀ = a n₀`, and characterizes `(r : WithTop ℝ) ≤ lowerConvexEnvelope a n₀` (when `0 < n₀` and `a 0 ≠ ⊤`) purely in terms of `a n₀` and two-point chords `(n_-, n_+)` with `n_- < n₀ < n_+`.
2. **`p`-adic additive valuations and residue valuation fields of Berkovich seminorms** (`BerkovichSeminorm.padicAddValuation`, `BerkovichSeminorm.ResidueField`, `BerkovichSeminorm.residueFieldHom`, `BerkovichSeminorm.norm_residueFieldHom`, `BerkovichSeminorm.padicNormAddVal_residueFieldHom`, `BerkovichSpectrum.apply_algebraMap_padic`, `BerkovichSpectrum.newtonPolygon`, `BerkovichSpectrum.newtonPolygon_eq_map_residueField`): equips `FractionRing (A ⧸ v.toValuation.supp)` with its canonical ultrametric `NormedField` structure so `residueFieldHom : A →+* v.ResidueField` satisfies `‖residueFieldHom a‖ = v a`, shows every `z : BerkovichSpectrum A` on a `NormedAlgebra ℚ_[p] A` with `[NormOneClass A]` is isometric on `ℚ_[p]`, and identifies the fiberwise Newton polygon `z.newtonPolygon p F` with the `padicNormAddVal` Newton polygon over `z.toBerkovichSeminorm.ResidueField`.
3. **Continuity of Fredholm Newton polygons and compact slope-gap lower bounds** (`BerkovichSpectrum.continuous_newtonPolygon_untop0`, `BerkovichSpectrum.exists_pos_le_slope_diff_of_forall_lt`): proves that if `F ∈ A⟦t⟧` has constant term `1`, is Fredholm-entire (`∀ r > 0, F.IsRestricted r`), and its coefficients `{F.coeff i | n₀ ≤ i ≤ n₁}` generate the unit ideal in `A`, then `z ↦ (z.newtonPolygon p F n₀).untop₀` is finite and continuous on `BerkovichSpectrum A`; consequently, pointwise strict convexity at `n₀` across `BerkovichSpectrum A` implies a uniform positive lower bound `ε > 0` on the slope jump `unitSlope n₀ - unitSlope (n₀ - 1)`.

**Main declarations**

- `PowerSeries.lowerConvexEnvelope_eq_of_unitSlope_lt`, `PowerSeries.coe_le_lowerConvexEnvelope_iff_chords`.
- `BerkovichSeminorm.padicAddValuation`, `BerkovichSeminorm.ResidueField`, `BerkovichSeminorm.residueFieldHom`, `BerkovichSeminorm.norm_residueFieldHom`, `BerkovichSeminorm.padicNormAddVal_residueFieldHom`.
- `BerkovichSpectrum.apply_algebraMap_padic`, `BerkovichSpectrum.newtonPolygon`, `BerkovichSpectrum.newtonPolygon_eq_map_residueField`, `BerkovichSpectrum.continuous_newtonPolygon_untop0`, `BerkovichSpectrum.exists_pos_le_slope_diff_of_forall_lt`.

**Sources**: [Berkovich 2012](https://doi.org/10.1090/surv/033), *Spectral Theory and Analytic Geometry over Non-Archimedean Fields*; [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Coleman 1997](https://doi.org/10.1007/s002220050127), *P-adic Banach spaces and families of modular forms*; [Berkovich 1993](https://doi.org/10.1007/bf02712916), *Étale cohomology for non-Archimedean analytic spaces*


### Leaf-Multiplicity Squeeze Theorem for Graded Linear Series over Arbitrary Fields

`PaperLib.AlgebraicGeometry.Berkovich.LeafMultiplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Berkovich/LeafMultiplicity.lean) · 5 public theorems · 0 definitions · 554 lines

When a `k`-algebra valuation `v : AlgebraValuation k K Γ` has a finite-dimensional residue field `IsLocalRing.ResidueField v.valuationSubring` over `k` (not necessarily equal to `k`, as happens over non-algebraically closed or imperfect fields), the graded leaves of `W m` can have dimension up to `f = [k_v : k]`.

**Main results**

- `PaperLib.AlgebraicGeometry.CutkoskyProof.finiteDimensional_and_finrank_eq_sum_leaf`: finite-dimensionality and leaf-dimension sum decomposition for `LinearValuation`.
- `PaperLib.AlgebraicGeometry.CutkoskyProof.finiteDimensional_and_finrank_restrict_leaf_le`: residue-field dimension bound on restricted leaves of a field `AlgebraValuation`.
- `PaperLib.AlgebraicGeometry.CutkoskyProof.finrank_restrict_leaf_le_add_of_mem`: multiplication injection on restricted leaves of a graded linear series.
- `PaperLib.AlgebraicGeometry.CutkoskyProof.finiteDimensional_and_finrank_bound_of_isBounded`: uniform finite-dimensionality and polynomial growth bound from bounded rescaled points.
- `PaperLib.AlgebraicGeometry.CutkoskyProof.tendsto_finrank_div_pow_of_finite_residueField`: Leaf-Multiplicity Squeeze Theorem for graded linear series with finite residue degree.

**Sources**: [Favre & Jonsson 2004](https://doi.org/10.1007/b100262), *The Valuative Tree*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Cutkosky 2014](https://doi.org/10.1016/j.aim.2014.07.004), *Asymptotic multiplicities of graded families of ideals and linear series*; [Harada & Kaveh 2015](https://doi.org/10.1007/s00222-014-0574-4), *Integrable systems, toric degenerations and Okounkov bodies*; [Ciliberto, Farnik, Küronya et al. 2016](https://doi.org/10.1007/s12215-016-0285-3), *Newton–Okounkov bodies sprouting on the valuative tree*


### Berkovich Multiplicative Seminorms and Distinguished Coefficient Tuples

`PaperLib.AlgebraicGeometry.Berkovich.Seminorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Berkovich/Seminorm.lean) · 74 public theorems · 15 definitions · 740 lines

This module develops the algebraic and ultrametric theory of Berkovich multiplicative seminorms `v : R → ℝ` on general unital rings `R` and commutative rings:

1. **Berkovich multiplicative seminorms**: the unbundled predicate `IsBerkovichSeminorm` and the bundled structure `BerkovichSeminorm R` extending Mathlib's `MulRingSeminorm R` with the ultrametric inequality `v (x + y) ≤ max (v x) (v y)`, `ℝ≥0`-valued evaluation `BerkovichSeminorm.toNNReal : R →*₀ ℝ≥0`, and the canonical equivalence `BerkovichSeminorm.equivNonarchMulRingSeminorm` with `{ v : MulRingSeminorm R // IsNonarchimedean v }`.
2. **Isosceles principle, unit balls, prime support, and pullback**: equality in the ultrametric inequality when values differ (`BerkovichSeminorm.map_add_eq_max_of_ne`, `BerkovichSeminorm.map_sub_eq_max_of_ne`), the closed unit ball subring `BerkovichSeminorm.closedUnitBall`, the proper open unit ball ideal `BerkovichSeminorm.openUnitBall`, the proper support ideal `BerkovichSeminorm.supp` (prime when `R` is commutative), and contravariant pullback `BerkovichSeminorm.comap` and `BerkovichSeminorm.comapEquiv` along ring homomorphisms and isomorphisms.
3. **Trivial Berkovich seminorm and concrete witnesses**: `BerkovichSeminorm.trivial D` on any nontrivial zero-divisor-free ring `D`, its support and unit balls, and concrete positive and negative witnesses on `ℤ` (including the archimedean `MulRingSeminorm ℤ` that fails `IsNonarchimedean`).
4. **Tuple Gauss norms and Weierstrass distinguished tuples**: the finite supremum Gauss norm `BerkovichSeminorm.gaussNorm` on coefficient tuples `Fin (N + 1) → R`, Weierstrass distinguished tuples `BerkovichSeminorm.IsWeierstrassDistinguished`, uniqueness of the distinguished degree, and concrete witnesses on `ℤ`.

**Main declarations**

- `IsBerkovichSeminorm`, `isBerkovichSeminorm_iff`: predicate characterizing real-valued Berkovich multiplicative seminorms on a ring `R`.
- `BerkovichSeminorm`: bundled Berkovich multiplicative seminorms on `R`.
- `BerkovichSeminorm.ofMulRingSeminorm`, `BerkovichSeminorm.ofIsBerkovichSeminorm`, `BerkovichSeminorm.toNNReal`, `BerkovichSeminorm.equivNonarchMulRingSeminorm`: constructors, `ℝ≥0`-valued `MonoidWithZeroHom`, and equivalence with nonarchimedean `MulRingSeminorm`s.
- `BerkovichSeminorm.closedUnitBall`, `BerkovichSeminorm.openUnitBall`, `BerkovichSeminorm.supp`, `BerkovichSeminorm.isPrime_supp`: unit balls and prime support ideal.
- `BerkovichSeminorm.comap`, `BerkovichSeminorm.comapEquiv`: contravariant functoriality along ring homomorphisms and ring equivalences.
- `BerkovichSeminorm.trivial`, `BerkovichSeminorm.intArchimedeanMulRingSeminorm`: trivial Berkovich seminorm on zero-divisor-free nontrivial rings and archimedean counterexample on `ℤ`.
- `BerkovichSeminorm.gaussNorm`, `BerkovichSeminorm.IsWeierstrassDistinguished`, `BerkovichSeminorm.IsWeierstrassDistinguished.eq_of_isWeierstrassDistinguished`: tuple Gauss norm and Weierstrass distinguished tuples with degree uniqueness.

**Sources**: [Berkovich 2012](https://doi.org/10.1090/surv/033), *Spectral Theory and Analytic Geometry over Non-Archimedean Fields*; [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Berkovich 1993](https://doi.org/10.1007/bf02712916), *Étale cohomology for non-Archimedean analytic spaces*; [Temkin 2014](https://doi.org/10.1007/978-3-319-11029-5_1), *Introduction to Berkovich Analytic Spaces*; [Poineau 2013](https://doi.org/10.24033/bsmf.2648), *Les espaces de Berkovich sont angéliques*


### Berkovich Spectra, Zariski Support Sections, and Valuation Spectrum Bridges

`PaperLib.AlgebraicGeometry.Berkovich.Spectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Berkovich/Spectrum.lean) · 71 public theorems · 10 definitions · 792 lines

This module develops the topological, order-theoretic, and spectral structure of Berkovich multiplicative seminorms (`BerkovichSeminorm R`) and bounded Berkovich spectra (`BerkovichSpectrum A`), bridging directly to `PrimeSpectrum` and `TauCeti.ValuationSpectrum`:

1. **Pointwise order, Gel'fand topology, closed embedding, and functoriality**: the pointwise domination `PartialOrder` on `BerkovichSeminorm R`, order-reversal on supports and closed unit balls, the Berkovich pointwise-evaluation topology induced from `R → ℝ`, closedness of `{f : R → ℝ | IsBerkovichSeminorm f}`, `Topology.IsClosedEmbedding` into `R → ℝ`, Hausdorff separation (`T2Space`), and continuous contravariant functoriality (`comap_mono`, `continuous_comap`, `comapHomeomorph`).
2. **Zariski prime support, trivial-seminorm section, and `TauCeti.ValuationSpectrum` bridge**: the continuous projection `BerkovichSeminorm.toPrimeSpectrum : BerkovichSeminorm R → PrimeSpectrum R` (reversing specialization under `≤`), its canonical right inverse `BerkovichSeminorm.ofPrimeSpectrum`, and the rank-one valuation bridge `BerkovichSeminorm.toValuation : Valuation R ℝ≥0` and `BerkovichSeminorm.toValuationSpectrum : BerkovichSeminorm R → TauCeti.ValuationSpectrum R` commuting with `supp`, `suppFun`, `comap`, and `TauCeti.ValuationSpectrum.trivialSection`.
3. **Bounded Berkovich spectrum `BerkovichSpectrum A` (Berkovich 1990, Theorem 1.2.1)**: the boundedness predicate `BerkovichSeminorm.IsBounded` (`v a ≤ ‖a‖`) with concrete positive and negative witnesses on `ℤ` and `ℚ`, the bundled `BerkovichSpectrum A` over any `SeminormedRing A`, its closed embedding into `BerkovichSeminorm A` and `A → ℝ`, Hausdorff compactness (`T2Space`, `CompactSpace`) via Tychonoff's theorem on `∏ a, [0, ‖a‖]`, contractive functoriality (`BerkovichSpectrum.comap`, `BerkovichSpectrum.comapHomeomorph`), and nonemptiness over ultrametric normed division rings (`BerkovichSpectrum.ofNorm`).

**Main declarations**

- `BerkovichSeminorm.instPartialOrder`, `BerkovichSeminorm.instTopologicalSpace`, `BerkovichSeminorm.instT2Space`, `isClosed_setOf_isBerkovichSeminorm`, `BerkovichSeminorm.isClosedEmbedding_coe`: pointwise partial order, Gel'fand topology, Hausdorff separation, and closed embedding into `R → ℝ`.
- `BerkovichSeminorm.comapHomeomorph`: contravariant homeomorphism induced by a ring isomorphism.
- `BerkovichSeminorm.toPrimeSpectrum`, `BerkovichSeminorm.continuous_toPrimeSpectrum`, `BerkovichSeminorm.ofPrimeSpectrum`, `BerkovichSeminorm.surjective_toPrimeSpectrum`: continuous Zariski support map and its canonical trivial-seminorm section.
- `BerkovichSeminorm.toValuation`, `BerkovichSeminorm.toValuationSpectrum`, `BerkovichSeminorm.suppFun_toValuationSpectrum`, `BerkovichSeminorm.toValuationSpectrum_comap`, `BerkovichSeminorm.toValuationSpectrum_ofPrimeSpectrum`: bridge from `BerkovichSeminorm R` to `TauCeti.ValuationSpectrum R`.
- `BerkovichSeminorm.IsBounded`, `BerkovichSpectrum`, `BerkovichSpectrum.instCompactSpace`, `BerkovichSpectrum.instT2Space`, `BerkovichSpectrum.comap`, `BerkovichSpectrum.comapHomeomorph`, `BerkovichSpectrum.ofNorm`: bounded Berkovich spectrum of a seminormed ring, compactness, contractive functoriality, and canonical norm point over ultrametric normed division rings.

**Sources**: [Berkovich 2012](https://doi.org/10.1090/surv/033), *Spectral Theory and Analytic Geometry over Non-Archimedean Fields*; [Baker & Rumely 2010](https://doi.org/10.1090/surv/159), *Potential Theory and Dynamics on the Berkovich Projective Line*; [Berkovich 1993](https://doi.org/10.1007/bf02712916), *Étale cohomology for non-Archimedean analytic spaces*; [Temkin 2014](https://doi.org/10.1007/978-3-319-11029-5_1), *Introduction to Berkovich Analytic Spaces*; [Poineau 2013](https://doi.org/10.24033/bsmf.2648), *Les espaces de Berkovich sont angéliques*


### Unit-Polyradius Tate Algebras: Core Constructors and Gauss Norm API

`PaperLib.AlgebraicGeometry.Berkovich.TateSlice.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Berkovich/TateSlice/Basic.lean) · 57 public theorems · 6 definitions · 503 lines

For an ultrametric normed ring `F` and `n : ℕ`, this module introduces the canonical unit-polyradius Tate algebra `MvPowerSeries.TateAlgebra n F` (`F⟨x₁, …, xₙ⟩`) as an abbreviation for `TauCeti`'s restricted multivariate power series subring `MvPowerSeries.IsRestricted.subring` at unit radii `fun _ : Fin n ↦ (1 : ℝ)` and develops its core algebraic and analytic API:

1. **Constructors and coefficient extraction (`MvPowerSeries.TateAlgebra`)**:
- `F`-linear coefficient extraction `coeff`, constant coefficient homomorphism `constantCoeff`, scalar embedding `C`, restricted monomials `monomial`, coordinate variables `X`, and coefficient extensionality `ext`.
2. **Gauss norm, norm attainment, and monomial series expansion**:
- Direct bridges from the inherited `TauCeti` Gauss norm `‖f‖` to coefficient suprema: `norm_eq_iSup_coeff`, `norm_coeff_le_norm`, `norm_le_iff`, `norm_lt_iff`, `norm_C`, `norm_monomial`, `norm_X`, ultrametric triangle inequalities `norm_add_le_max`, `norm_sub_le_max`, and `norm_add_eq_max_of_ne`, constant-term norm domination `norm_eq_of_norm_sub_C_lt`, and unit-inverse Gauss norm `norm_units_inv`.
- Finiteness of coefficient superlevel sets `finite_le_norm_coeff` and attainment loci `finite_achievesNorm`, norm attainment `exists_norm_coeff_eq_norm`, and existence and uniqueness of the lexicographically minimal norm-achieving multi-index `existsUnique_lex_min_achievesNorm` for nonzero series (`Finsupp.Lex`).
- Unconditional monomial series expansion `hasSum_monomial_coeff` and `tsum_monomial_coeff` in the Gauss norm topology, continuous `F`-algebra homomorphism rigidity `algHom_ext_of_continuous` and `algHom_eq_iff_of_continuous`, continuous additive multiplicativity from monomials `map_mul_of_continuous_of_monomial`, and geometric-series units `isUnit_one_sub_of_norm_lt_one` and `isUnit_one_add_of_norm_lt_one`.

**Main declarations**

- `MvPowerSeries.TateAlgebra`: the `n`-variable unit-polyradius Tate algebra `F⟨x₁, …, xₙ⟩`.
- `MvPowerSeries.TateAlgebra.coeff`, `MvPowerSeries.TateAlgebra.constantCoeff`, `MvPowerSeries.TateAlgebra.C`, `MvPowerSeries.TateAlgebra.monomial`, `MvPowerSeries.TateAlgebra.X`: canonical constructors and coefficient extractors.
- `MvPowerSeries.TateAlgebra.existsUnique_lex_min_achievesNorm`: unique lexicographically minimal multi-index attaining `‖f‖` for `f ≠ 0`.
- `MvPowerSeries.TateAlgebra.hasSum_monomial_coeff`, `MvPowerSeries.TateAlgebra.algHom_ext_of_continuous`, `MvPowerSeries.TateAlgebra.map_mul_of_continuous_of_monomial`: unconditional monomial expansion and continuous homomorphism principles.
- `MvPowerSeries.TateAlgebra.isUnit_one_sub_of_norm_lt_one`, `MvPowerSeries.TateAlgebra.isUnit_one_add_of_norm_lt_one`: geometric-series units.

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Berkovich 2012](https://doi.org/10.1090/surv/033), *Spectral Theory and Analytic Geometry over Non-Archimedean Fields*; [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*; [Berkovich 1993](https://doi.org/10.1007/bf02712916), *Étale cohomology for non-Archimedean analytic spaces*


### Polydisc Evaluation and Last-Coordinate Multi-Index Splitting for Tate Algebras

`PaperLib.AlgebraicGeometry.Berkovich.TateSlice.Eval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Berkovich/TateSlice/Eval.lean) · 42 public theorems · 6 definitions · 398 lines

This module develops universal and pointwise closed unit-polydisc evaluation on the unit-polyradius Tate algebra `MvPowerSeries.TateAlgebra n F` together with the combinatorial last-coordinate multi-index splitting `(Fin n →₀ ℕ) × ℕ ≃ (Fin (n + 1) →₀ ℕ)`:

1. **Universal and pointwise polydisc evaluation (`MvPowerSeries.TateAlgebra`)**:
- Universal polydisc evaluation `aeval` delegating to `MvPowerSeries.restrictedEval₂`, together with unconditional evaluation summation `hasSum_aeval`, Gauss-norm contractivity `norm_aeval_le`, `1`-Lipschitz continuity `lipschitzWith_aeval`, continuity `continuous_aeval`, pointwise evaluation `eval` and `evalAlgHom`, and origin evaluation `eval_zero`, `isUnit_eval_zero`, and `eval_unit_zero_ne_zero`.
2. **Last-coordinate multi-index splitting**:
- Last-coordinate multi-index operations `snocFinsupp`, `initFinsupp`, and `snocFinsuppEquiv` identifying `(Fin n →₀ ℕ) × ℕ ≃ (Fin (n + 1) →₀ ℕ)`, together with algebraic and order identities for zero, addition, `Finsupp.embDomain Fin.castSuccEmb`, and single last-coordinate shifts.

**Main declarations**

- `MvPowerSeries.TateAlgebra.aeval`, `MvPowerSeries.TateAlgebra.evalAlgHom`, `MvPowerSeries.TateAlgebra.eval`: universal and pointwise unit-polydisc evaluation.
- `MvPowerSeries.TateAlgebra.hasSum_aeval`, `MvPowerSeries.TateAlgebra.lipschitzWith_aeval`, `MvPowerSeries.TateAlgebra.eval_zero`, `MvPowerSeries.TateAlgebra.isUnit_eval_zero`: analytic and origin-evaluation properties.
- `MvPowerSeries.TateAlgebra.snocFinsupp`, `MvPowerSeries.TateAlgebra.initFinsupp`, `MvPowerSeries.TateAlgebra.snocFinsuppEquiv`: last-coordinate multi-index splitting.

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Berkovich 2012](https://doi.org/10.1090/surv/033), *Spectral Theory and Analytic Geometry over Non-Archimedean Fields*; [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*; [Berkovich 1993](https://doi.org/10.1007/bf02712916), *Étale cohomology for non-Archimedean analytic spaces*


### Last-Coordinate Slice Expansions and Canonical Embeddings for Tate Algebras

`PaperLib.AlgebraicGeometry.Berkovich.TateSlice.Slice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Berkovich/TateSlice/Slice.lean) · 55 public theorems · 4 definitions · 577 lines

This module develops last-coordinate slice expansions, the canonical variable-extension embedding, and the canonical polynomial embedding for unit-polyradius Tate algebras `MvPowerSeries.TateAlgebra (n + 1) F`:

1. **Last-coordinate slice extraction (`sliceCoeff`, `sliceCoeffLinearMap`)**:
- `F`-linear last-coordinate slice extraction `sliceCoeff` and `sliceCoeffLinearMap`, slice extensionality `ext_sliceCoeff`, shift identities `sliceCoeff_X_last_pow` and `sliceCoeff_mul_X_last_pow`, norm identities `norm_sliceCoeff_le`, `continuous_sliceCoeff`, `norm_eq_iSup_sliceCoeff`, `exists_norm_sliceCoeff_eq`, and decay `tendsto_norm_sliceCoeff_atTop`.
2. **Canonical embeddings, slice series expansion, and evaluation compatibilities**:
- Canonical isometric variable-extension `F`-algebra embedding `castSuccAlgHom` (preserving and reflecting units via `isUnit_castSuccAlgHom_iff`), unconditional slice series expansion `hasSum_sliceCoeff` and `tsum_sliceCoeff`, left scalar compatibility `sliceCoeff_castSuccAlgHom_mul`, and Cauchy slice products `sliceCoeff_mul` and `sliceCoeff_mul_antidiagonal`.
- Injective polynomial embedding `polyToTate` (`sliceCoeff_polyToTate`, `polyToTate_injective`) and closed unit-polydisc evaluation compatibilities `eval_castSuccAlgHom`, `eval_castSuccAlgHom_snoc`, `eval_polyToTate_snoc`, and `eval_polyToTate_snoc_eq_sum`.

**Main declarations**

- `MvPowerSeries.TateAlgebra.sliceCoeff`, `MvPowerSeries.TateAlgebra.sliceCoeffLinearMap`: last-coordinate slice extraction `TateAlgebra (n + 1) F →ₗ[F] TateAlgebra n F`.
- `MvPowerSeries.TateAlgebra.castSuccAlgHom`, `MvPowerSeries.TateAlgebra.hasSum_sliceCoeff`, `MvPowerSeries.TateAlgebra.sliceCoeff_mul`, `MvPowerSeries.TateAlgebra.polyToTate`: isometric variable-extension embedding, slice series expansion, Cauchy slice product, and canonical polynomial embedding.

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Berkovich 2012](https://doi.org/10.1090/surv/033), *Spectral Theory and Analytic Geometry over Non-Archimedean Fields*; [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*; [Temkin 2014](https://doi.org/10.1007/978-3-319-11029-5_1), *Introduction to Berkovich Analytic Spaces*


### Valuation-Extension Package for Finite Extensions of Rational Function Fields

`PaperLib.AlgebraicGeometry.Berkovich.ValuationExtension.ExtensionData` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Berkovich/ValuationExtension/ExtensionData.lean) · 1 public theorems · 0 definitions · 390 lines

Assembles the full valuation-extension theorem `exists_valuation_extension_data`: for a field `k`, a positive integer `d`, and a finite field extension `K / FractionRing (MvPolynomial (Fin d) k)`, extends `(lexFlagValFrac k d).valuationSubring` to a valuation subring `V` on `K` with finite residue degree over `k`, a free abelian group isomorphism `e : ValGroup V ≃+ (Fin d → ℤ)`, and a uniform coordinate bound `|e γ i| ≤ C * M` for nonzero elements integral over `MvPolynomial (Fin d) k` and controlled at infinity by `degInfSubring k d`.

**Main results**

- `PaperLib.AlgebraicGeometry.CutkoskyProof.exists_valuation_extension_data`: valuation-extension package with finite residue degree, rank-`d` free abelian value group identification, and uniform coordinate bound.

**Sources**: [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Kuhlmann 2004](https://doi.org/10.1090/s0002-9947-04-03463-4), *Value groups, residue fields, and bad places of rational function fields*; [Cutkosky 2014](https://doi.org/10.1016/j.aim.2014.07.004), *Asymptotic multiplicities of graded families of ideals and linear series*


### Minimal-Polynomial Degree and Newton-Polygon Coordinate Bounds

`PaperLib.AlgebraicGeometry.Berkovich.ValuationExtension.MinpolyBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Berkovich/ValuationExtension/MinpolyBounds.lean) · 5 public theorems · 0 definitions · 457 lines

Establishes minimal-polynomial scaling, degree, integrality, and Newton-polygon coordinate bounds for elements of a finite field extension `K / FractionRing (MvPolynomial (Fin d) k)` that are integral over both `MvPolynomial (Fin d) k` and (after scaling by `X_0^{-M}`) the infinity valuation subring `degInfSubring k d`.

**Main declarations**

- `AlgebraicGeometry.CutkoskyProof.minpoly_mul_scalar_coeff`: coefficient scaling formula for `minpoly F (algebraMap F K α * f)`.
- `AlgebraicGeometry.CutkoskyProof.minpoly_natDegree_le_finrank`: degree bound `(minpoly F f).natDegree ≤ Module.finrank F K`.
- `AlgebraicGeometry.CutkoskyProof.minpoly_coeff_mem_valuationSubring`: integrality of minimal polynomial coefficients over a valuation subring.
- `AlgebraicGeometry.CutkoskyProof.minpoly_coeffs_mvPolynomial_bound`: polynomial integrality and total-degree bound `[K : F] * M` on minimal polynomial coefficients.
- `AlgebraicGeometry.CutkoskyProof.minpoly_psi_coord_bound`: Newton-polygon coordinate bound for the ramified value-group embedding `ψ : ValGroup V →ₗ[ℤ] (Fin d → ℤ)`.

**Sources**: [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Kuhlmann 2004](https://doi.org/10.1090/s0002-9947-04-03463-4), *Value groups, residue fields, and bad places of rational function fields*; [Coleman 1997](https://doi.org/10.1007/s002220050127), *P-adic Banach spaces and families of modular forms*


### Value-Group Equivalence, Pullback Embeddings, and Valuation Subrings

`PaperLib.AlgebraicGeometry.Berkovich.ValuativeTree.Equivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Berkovich/ValuativeTree/Equivalence.lean) · 31 public theorems · 5 definitions · 391 lines

This module develops equivalence of additive valuations via value-group isomorphisms, pushforward rigidity via convex kernels, pullback value-group embeddings, and field valuation-subring residue criteria for `AddValuation A (WithTop Λ)`:

1. **Value-group equivalence (`AddValuation.IsValueGroupEquiv`, `AddValuation.IsEquiv`)**: equality of support ideals (`IsEquiv.supp_eq`), the equivalence relation `IsValueGroupEquiv`, the canonical ordered group isomorphism `IsEquiv.valueGroupOrderIso`, uniqueness `existsUnique_valueGroupOrderIso_of_isEquiv`, equivalence with Mathlib's `AddValuation.IsEquiv` (`isValueGroupEquiv_iff_isEquiv`), and pushforward characterization `isEquiv_map_toValueGroup_iff_ker_eq_bot`.
2. **Pullback value-group homomorphisms (`AddValuation.comapValueGroupHom`)**: the canonical injective ordered homomorphism `(μ.comap f).valueGroup →+o μ.valueGroup`, characterization of `(μ.comap f).IsEquiv v` via value-group embeddings (`isEquiv_comap_iff_exists_valueGroupHom`), and uniqueness `orderAddMonoidHom_unique_of_map_toValueGroup`.
3. **Field valuation subrings and residue-field criteria**: `ne_zero_of_eq_coe`, `map_inv_eq_neg_of_eq_coe`, `mem_maximalIdeal_iff`, `notMem_maximalIdeal_iff`, `residue_eq_zero_iff`, and `residue_ne_zero_iff`.

**Main declarations**

- `AddValuation.IsEquiv.supp_eq`: equivalent additive valuations have equal support ideals.
- `AddValuation.IsValueGroupEquiv`, `AddValuation.IsEquiv.valueGroupOrderIso`, `AddValuation.existsUnique_valueGroupOrderIso_of_isEquiv`, `AddValuation.isValueGroupEquiv_iff_isEquiv`: value-group equivalence and canonical isomorphisms.
- `AddValuation.isEquiv_map_toValueGroup_iff_ker_eq_bot`: pushforward equivalence iff trivial kernel.
- `AddValuation.comapValueGroupHom`, `AddValuation.isEquiv_comap_iff_exists_valueGroupHom`, `AddValuation.orderAddMonoidHom_unique_of_map_toValueGroup`: pullback value-group embeddings.
- `AddValuation.ne_zero_of_eq_coe`, `AddValuation.map_inv_eq_neg_of_eq_coe`, `AddValuation.residue_eq_zero_iff`, `AddValuation.residue_ne_zero_iff`: valuation-subring residue criteria.

**Sources**: [Favre & Jonsson 2004](https://doi.org/10.1007/b100262), *The Valuative Tree*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Huber 1993](https://doi.org/10.1007/bf02571668), *Continuous valuations*; [Kuhlmann 2004](https://doi.org/10.1090/s0002-9947-04-03463-4), *Value groups, residue fields, and bad places of rational function fields*


### Valuation Spectrum Bridge, Valuative Trees, and Evaluation-Valuation Stars

`PaperLib.AlgebraicGeometry.Berkovich.ValuativeTree.Tree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Berkovich/ValuativeTree/Tree.lean) · 51 public theorems · 12 definitions · 540 lines

This module constructs the canonical bridge between additive ring valuations and Huber's valuation spectrum `TauCeti.ValuationSpectrum` (`Spv A`), defines the valuative tree inside `Spv (Polynomial K)` as the fiber of the affine-line projection over a base valuation, proves the value-group embedding characterization, and builds concrete branching witnesses via trivial and evaluation valuations:

1. **Valuation spectrum bridge (`TauCeti.ValuationSpectrum`)**: `ofAddValuation`, `addValuation`, `surjective_ofAddValuation`, support compatibility `supp_ofAddValuation` / `suppFun_ofAddValuation`, and pullback naturality `comap_ofAddValuation`.
2. **Affine-line projection and valuative tree (`TauCeti.ValuationSpectrum`)**: `affineLineProj`, `continuous_affineLineProj`, `valuativeTree`, the value-group embedding characterization `ofAddValuation_mem_valuativeTree_iff_exists_valueGroupHom`, and the unique canonical embedding `valuativeTreeValueGroupHom` / `existsUnique_valueGroupHom_of_mem_valuativeTree`.
3. **Trivial valuations, evaluation branches, and `TrivialValuativeStar` (`AddValuation`)**: `trivial`, `evalTrivial`, non-vacuity and separation witnesses (`isEquiv_evalTrivial_int_rat`, `not_isEquiv_evalTrivial_of_ne`, `exists_ne_mem_valuativeTree_trivial`), and the branching `IsValuativeTreeOrder` witness `TrivialValuativeStar` together with its injective map `toValuativeTree` into `valuativeTree (trivial K Λ)`.

**Main declarations**

- `TauCeti.ValuationSpectrum.ofAddValuation`, `TauCeti.ValuationSpectrum.addValuation`, `TauCeti.ValuationSpectrum.surjective_ofAddValuation`, `TauCeti.ValuationSpectrum.comap_ofAddValuation`: bridge between `AddValuation` and `Spv A`.
- `TauCeti.ValuationSpectrum.affineLineProj`, `TauCeti.ValuationSpectrum.valuativeTree`, `TauCeti.ValuationSpectrum.valuativeTreeValueGroupHom`, `TauCeti.ValuationSpectrum.existsUnique_valueGroupHom_of_mem_valuativeTree`: affine-line projection, valuative tree fiber, and unique value-group embedding.
- `AddValuation.trivial`, `AddValuation.evalTrivial`, `AddValuation.TrivialValuativeStar`, `AddValuation.TrivialValuativeStar.toValuativeTree_injective`: trivial/evaluation valuations and branching valuative star embedding into `valuativeTree (trivial K Λ)`.

**Sources**: [Favre & Jonsson 2004](https://doi.org/10.1007/b100262), *The Valuative Tree*; [Huber 1996](https://doi.org/10.1007/978-3-663-09991-8), *Étale Cohomology of Rigid Analytic Varieties and Adic Spaces*; [Huber 1993](https://doi.org/10.1007/bf02571668), *Continuous valuations*; [Ciliberto, Farnik, Küronya et al. 2016](https://doi.org/10.1007/s12215-016-0285-3), *Newton–Okounkov bodies sprouting on the valuative tree*; [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*


### Additive Value Groups, Valuative Tree Orders, and Induced Valuations

`PaperLib.AlgebraicGeometry.Berkovich.ValuativeTree.ValueGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Berkovich/ValuativeTree/ValueGroup.lean) · 76 public theorems · 14 definitions · 636 lines

This module develops foundational order-theoretic and valuation-theoretic infrastructure for additive ring valuations `AddValuation A (WithTop Λ)`:

1. **Order-preserving additive homomorphisms (`OrderAddMonoidHom`)**: order-convexity of kernels (`ordConnected_ker`) and canonical lifts `withTopMap` to `WithTop`.
2. **Rooted valuative tree orders (`IsValuativeTreeOrder`)**: partially ordered types with `⊥` whose lower intervals are totally ordered, transfer across order isomorphisms, linear-order instance, and the non-example `Bool × Bool`.
3. **Value sets, value groups, corestriction, and pairwise differences (`AddValuation`)**: `valueSet`, `valueGroup`, `corestrict`, `toValueGroup`, `valueGroupSubtypeHom`, `untopValueGroup`, and `pairDiff`, together with the characterization of `valueGroup` as pairwise differences of finite values.
4. **Induced valuations on quotients, localizations, fraction rings, and residue fields**: `onQuot_mk`, `valueGroup_onQuot`, `quotientSupp`, `extendToLocalization`, `existsUnique_extendToLocalization`, `extendToFractionRing`, and `residueFieldValuation`.

**Main declarations**

- `OrderAddMonoidHom.ordConnected_ker`, `OrderAddMonoidHom.withTopMap`: order-convexity of kernels and lifting `G →+o H` to `WithTop G →+o WithTop H`.
- `IsValuativeTreeOrder`: rooted partial orders with totally ordered lower intervals.
- `AddValuation.valueSet`, `AddValuation.valueGroup`, `AddValuation.corestrict`, `AddValuation.toValueGroup`, `AddValuation.valueGroupSubtypeHom`, `AddValuation.untopValueGroup`, `AddValuation.pairDiff`.
- `AddValuation.quotientSupp`, `AddValuation.extendToLocalization`, `AddValuation.extendToFractionRing`, `AddValuation.residueFieldValuation`.

**Sources**: [Favre & Jonsson 2004](https://doi.org/10.1007/b100262), *The Valuative Tree*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Huber 1993](https://doi.org/10.1007/bf02571668), *Continuous valuations*; [Kuhlmann 2004](https://doi.org/10.1090/s0002-9947-04-03463-4), *Value groups, residue fields, and bad places of rational function fields*


### Weierstrass Polynomials, Distinguished Series, and Contracting Tail-Shift Iteration

`PaperLib.AlgebraicGeometry.Berkovich.WeierstrassPreparation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Berkovich/WeierstrassPreparation/Basic.lean) · 51 public theorems · 8 definitions · 576 lines

Over an ultrametric normed field `F`, this module develops the foundational objects and analytic iteration underlying Weierstrass preparation in `MvPowerSeries.TateAlgebra (n + 1) F` under standard Lean axioms:

1. **Gauss Berkovich seminorm, distinguished series, and Weierstrass polynomials**: `gaussBerkovichSeminorm`, `IsDistinguished`, `IsDistinguishedPos`, `IsWeierstrassPolynomial`, `IsStrictWeierstrassPolynomial`, order uniqueness `IsDistinguished.eq_of_isDistinguished`, tuple `BerkovichSeminorm.IsWeierstrassDistinguished` bridges, and `isWeierstrassPolynomial_tfae`.
2. **Tail-shift operator and contracting Weierstrass iteration**: `F`-linear `1`-Lipschitz `tailShift`, `weierstrassStep`, `weierstrassUnitSeries`, iterated contraction estimate `norm_tailShift_iterate_weierstrassStep_le`, iterate decay `tendsto_norm_iterate_weierstrassStep_one`, and Banach convergence and unit bounds.

**Main declarations**

- `MvPowerSeries.TateAlgebra.gaussBerkovichSeminorm`: Gauss `BerkovichSeminorm` on `TateAlgebra n F`.
- `MvPowerSeries.TateAlgebra.IsDistinguished`, `MvPowerSeries.TateAlgebra.IsDistinguishedPos`, `MvPowerSeries.TateAlgebra.IsWeierstrassPolynomial`, `MvPowerSeries.TateAlgebra.IsStrictWeierstrassPolynomial`: distinguished and Weierstrass predicates in `X (Fin.last n)`.
- `MvPowerSeries.TateAlgebra.IsDistinguished.eq_of_isDistinguished`, `MvPowerSeries.TateAlgebra.isWeierstrassPolynomial_tfae`: order uniqueness and monic polynomial `List.TFAE` characterization via `polyToTate`.
- `MvPowerSeries.TateAlgebra.tailShift`, `MvPowerSeries.TateAlgebra.weierstrassStep`, `MvPowerSeries.TateAlgebra.weierstrassUnitSeries`: tail-shift, contracting step, and unit series.
- `MvPowerSeries.TateAlgebra.tailShift_mul_weierstrassUnitSeries`, `MvPowerSeries.TateAlgebra.norm_weierstrassUnitSeries_sub_one_le`, `MvPowerSeries.TateAlgebra.isUnit_weierstrassUnitSeries`, `MvPowerSeries.TateAlgebra.norm_weierstrassUnitSeries`: Banach convergence, tail-shift cancellation, quantitative distance bound, and unit-norm property for `weierstrassUnitSeries`.

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Berkovich 2012](https://doi.org/10.1090/surv/033), *Spectral Theory and Analytic Geometry over Non-Archimedean Fields*; [Huber 1994](https://doi.org/10.1007/bf02571959), *A generalization of formal schemes and rigid analytic varieties*; [Berkovich 1993](https://doi.org/10.1007/bf02712916), *Étale cohomology for non-Archimedean analytic spaces*


### Weierstrass Preparation, Strict Refinement, and Concrete Witnesses

`PaperLib.AlgebraicGeometry.Berkovich.WeierstrassPreparation.Preparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Berkovich/WeierstrassPreparation/Preparation.lean) · 35 public theorems · 2 definitions · 597 lines

Building on the distinguished series, Weierstrass polynomial characterizations, and contracting tail-shift iteration of `PaperLib.AlgebraicGeometry.Berkovich.WeierstrassPreparation.Basic`, this module establishes the Weierstrass and strict Weierstrass preparation theorems for unit Tate algebras `MvPowerSeries.TateAlgebra (n + 1) F` over an ultrametric normed field `F` under standard Lean axioms (with uniqueness over any ultrametric normed field `F` and existence over complete `F`):

1. **Weierstrass preparation (uniqueness, existence, and perturbation bounds)**: unconditional uniqueness (`PaperLib.MvPowerSeries.TateAlgebra.eq_and_eq_of_isWeierstrassPolynomial_of_mul_eq`), canonical unit and Weierstrass polynomial witnesses (`PaperLib.MvPowerSeries.TateAlgebra.weierstrassUnit`, `PaperLib.MvPowerSeries.TateAlgebra.weierstrassPolynomial`), bundled `Units`, unbundled `IsUnit`, and coefficient-tuple `∃!` factorizations, and the quantitative perturbation bound (`PaperLib.MvPowerSeries.TateAlgebra.exists_unit_mul_polyToTate_of_norm_sliceCoeff_le`).
2. **Positive-order and strict Weierstrass preparation**: positive-order corollaries and the strict lower-degree refinement (`PaperLib.MvPowerSeries.TateAlgebra.isStrictWeierstrassPolynomial_weierstrassPolynomial`, `PaperLib.MvPowerSeries.TateAlgebra.IsDistinguished.isStrictWeierstrassPolynomial_of_mul_eq`).
3. **Concrete witnesses and sharpness**: positive and negative witnesses on `0`, `1`, and `X (Fin.last n) ^ s₀`, and sharpness of the strict lower-degree hypothesis on `X (Fin.last n) + 1`.

**Main definitions**

- `PaperLib.MvPowerSeries.TateAlgebra.weierstrassUnit`, `PaperLib.MvPowerSeries.TateAlgebra.weierstrassPolynomial`: canonical unit and Weierstrass polynomial witnesses over complete ultrametric normed fields.

**Main results**

- `PaperLib.MvPowerSeries.TateAlgebra.eq_and_eq_of_isWeierstrassPolynomial_of_mul_eq`: uniqueness of Weierstrass factorization over any ultrametric normed field `F`.
- `PaperLib.MvPowerSeries.TateAlgebra.IsDistinguished.isUnit_weierstrassUnitSeries_inv_mul`, `PaperLib.MvPowerSeries.TateAlgebra.weierstrassUnit_def`, `PaperLib.MvPowerSeries.TateAlgebra.weierstrassPolynomial_def`, `PaperLib.MvPowerSeries.TateAlgebra.mul_weierstrassUnit`, `PaperLib.MvPowerSeries.TateAlgebra.eval_weierstrassUnit_zero_ne_zero`, `PaperLib.MvPowerSeries.TateAlgebra.isWeierstrassPolynomial_weierstrassPolynomial`, `PaperLib.MvPowerSeries.TateAlgebra.weierstrassPolynomial_spec`: properties of the canonical Weierstrass unit and polynomial witnesses over complete `F`.
- `PaperLib.MvPowerSeries.TateAlgebra.existsUnique_units_weierstrassPolynomial`, `PaperLib.MvPowerSeries.TateAlgebra.existsUnique_isUnit_weierstrassPolynomial`, `PaperLib.MvPowerSeries.TateAlgebra.IsWeierstrassPolynomial.eq_X_last_pow_add_sum`, `PaperLib.MvPowerSeries.TateAlgebra.weierstrassPolynomial_eq_X_last_pow_add_sum`, `PaperLib.MvPowerSeries.TateAlgebra.existsUnique_weierstrass_expansion`, `PaperLib.MvPowerSeries.TateAlgebra.exists_unit_mul_polyToTate_of_norm_sliceCoeff_le`: existence, uniqueness, coordinate expansion, and quantitative perturbation bounds.
- `PaperLib.MvPowerSeries.TateAlgebra.IsDistinguishedPos.existsUnique_units_weierstrassPolynomial`, `PaperLib.MvPowerSeries.TateAlgebra.IsDistinguishedPos.existsUnique_isUnit_weierstrassPolynomial`, `PaperLib.MvPowerSeries.TateAlgebra.isStrictWeierstrassPolynomial_weierstrassPolynomial`, `PaperLib.MvPowerSeries.TateAlgebra.IsDistinguished.isStrictWeierstrassPolynomial_of_mul_eq`, `PaperLib.MvPowerSeries.TateAlgebra.IsDistinguishedPos.isStrictWeierstrassPolynomial_of_mul_eq`: positive-order and strict Weierstrass preparation.
- `PaperLib.MvPowerSeries.TateAlgebra.not_isDistinguished_zero`, `PaperLib.MvPowerSeries.TateAlgebra.isStrictWeierstrassPolynomial_X_last_pow`, `PaperLib.MvPowerSeries.TateAlgebra.isWeierstrassPolynomial_X_last_add_one`, `PaperLib.MvPowerSeries.TateAlgebra.not_isStrictWeierstrassPolynomial_X_last_add_one`, `PaperLib.MvPowerSeries.TateAlgebra.mul_X_last_add_one_ne_of_isStrictWeierstrassPolynomial`, `PaperLib.MvPowerSeries.TateAlgebra.not_exists_isStrictWeierstrassPolynomial_mul_X_last_add_one`: concrete witnesses and sharpness on `X (Fin.last n) + 1`.

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*


