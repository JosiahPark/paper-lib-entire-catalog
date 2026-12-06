# Line Bundle

Area `PaperLib.AlgebraicGeometry.LineBundle` of DeepMind's PaperLib: 19 modules, 453 public theorems, 177 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DolgachevPicard` | 58 | Dolgachev's Obstruction, the 4-Term Equivariant Picard Exact Sequence, and Box Products |
| `EffectiveCartierDivision` | 22 | Dividing Out Effective Cartier Divisors and Rational Maps to Projective Space |
| `EquivariantPicard` | 58 | The Equivariant Picard Group, Cocycle Twists, and the $H^1$ Exact Sequence |
| `GeneratingSection/Chart` | 30 | Universal Twisting Sheaf on `Proj (Sym_R M)` and Local Chart Lifting |
| `GeneratingSection/Family` | 34 | Generating Coordinate Section Families and Equivalence with Linear Pairs |
| `GeneratingSection/LinearMap` | 23 | Basepoint-Free Linear Systems of Sections and Intertwining Uniqueness |
| `Linearization` | 41 | Group Linearizations on Invertible Sheaves and Induced Section Representations |
| `ProjectiveMorphism/ProjSym` | 11 | Universal Property of $\mathrm{Proj}(\mathrm{Sym}_R M)$ |
| `ProjectiveMorphism/ProjectiveSpace` | 19 | Coordinate Specialization to $\mathbb{P}^n_R$ |
| `SectionRing/Localization` | 4 | Homogeneous Localization Isomorphism for Line-Bundle Section Rings |
| `SectionRing/OpenImmersion` | 15 | Open Chart Immersions into `Proj` and the Canonical Ample Embedding |
| `SectionRing/Ratio` | 13 | Homogeneous Nonvanishing Loci and Unique Local Section Ratios |
| `SerreGrothendieck` | 19 | The Serre--Grothendieck Embedding Theorem and Quasi-Projectivity |
| `SymmetricPower/Basic` | 26 | Symmetric Powers of Invertible Sheaves and Graded Section Rings |
| `SymmetricPower/ProjectiveBundle` | 6 | Projective-Bundle Collapse for Invertible Sheaves |
| `SymmetricPower/Trivialization` | 12 | Symmetric-Power Class Identity, Functoriality, and Polynomial Trivialization |
| `VeryAmple/Basic` | 35 | Very Ample Line Bundles: Definition, Coordinate Criterion, Positivity, and Pullback |
| `VeryAmple/Permanence` | 18 | Very Ample Line Bundles: Tensor Closure, Base Change, and Projective-Line Witnesses |
| `VeryAmple/Segre` | 9 | The Segre Closed Immersion |

### Dolgachev's Obstruction, the 4-Term Equivariant Picard Exact Sequence, and Box Products

`PaperLib.AlgebraicGeometry.LineBundle.DolgachevPicard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LineBundle/DolgachevPicard.lean) · 58 public theorems · 25 definitions · 1,432 lines

Let $X$ be a scheme with a left group action $\sigma \colon G \to \mathrm{Aut}(X)$. Extending `PaperLib.AlgebraicGeometry.LineBundle.EquivariantPicard`, each $G$-invariant class $[\mathcal{L}] \in \mathrm{Pic}(X)^G$ admits isomorphisms $\varphi_g \colon \sigma(g)^* \mathcal{L} \xrightarrow{\sim} \mathcal{L}$ whose failure to form a $G$-linearization defines a multiplicative $2$-cocycle in $Z^2\bigl(G, \Gamma(X, \mathcal{O}_X)^\times\bigr)$. Its cohomology class yields a contravariantly natural homomorphism $\mathrm{obs}_G \colon \mathrm{Pic}(X)^G \to H^2\bigl(G, \Gamma(X, \mathcal{O}_X)^\times\bigr)$ fitting into Dolgachev's 4-term exact sequence \[ 1 \;\longrightarrow\; H^1\bigl(G, \Gamma(X, \mathcal{O}_X)^\times\bigr) \;\xrightarrow{\;\delta_G\;}\; \mathrm{Pic}^G(X) \;\xrightarrow{\;\mathrm{forget}_G\;}\; \mathrm{Pic}(X)^G \;\xrightarrow{\;\mathrm{obs}_G\;}\; H^2\bigl(G, \Gamma(X, \mathcal{O}_X)^\times\bigr). \] On a fiber product $X \times_S Y$ with the diagonal $G$-action, the obstruction of an external box product $\mathcal{L}_1 \boxtimes \mathcal{L}_2 = p_1^* \mathcal{L}_1 \otimes p_2^* \mathcal{L}_2$ splits as $p_1^* \mathrm{obs}_G(\mathcal{L}_1) \cdot p_2^* \mathrm{obs}_G(\mathcal{L}_2)$, giving Dolgachev's partner-existence criterion and the $H^1$-torsor of linearizations.

**Main declarations**

- `groupCohomology.MulTwoCocycle`, `groupCohomology.mulTwoCoboundaryHom`, `groupCohomology.mulTwoCoboundarySubgroup`, `groupCohomology.MulH2`, `groupCohomology.MulH2.map`, `groupCohomology.mulH2AddEquivH2`, `groupCohomology.nontrivial_mulH2_zmodTwo_ratUnits`
- `AlgebraicGeometry.Scheme.Modules.globalSectionsSmul_tensorHom`, `AlgebraicGeometry.Scheme.globalUnitsPullbackHom`, `AlgebraicGeometry.Scheme.globalUnitsH2PullbackHom`, `AlgebraicGeometry.Scheme.diagonalAction`, `AlgebraicGeometry.Scheme.overDiagonalAction`
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.obstructionCocycle`, `TauCeti.AlgebraicGeometry.EquivariantPicard.dolgachevObstruction`, `TauCeti.AlgebraicGeometry.EquivariantPicard.range_forgetToFixedHom_eq_ker_dolgachevObstruction`, `TauCeti.AlgebraicGeometry.EquivariantPicard.mulExact_forgetToFixedHom_dolgachevObstruction`, `TauCeti.AlgebraicGeometry.EquivariantPicard.dolgachevExactSequence`, `TauCeti.AlgebraicGeometry.EquivariantPicard.fixedPicardPullbackHom`, `TauCeti.AlgebraicGeometry.EquivariantPicard.pullback_mem_fixedPicardSubgroup_of_equivariant`, `TauCeti.AlgebraicGeometry.EquivariantPicard.dolgachevObstruction_pullback`
- `TauCeti.AlgebraicGeometry.LineBundleClass.boxProdHom`, `TauCeti.AlgebraicGeometry.EquivariantPicard.fixedPicardBoxProdHom`, `TauCeti.AlgebraicGeometry.EquivariantPicard.boxProdHom`, `TauCeti.AlgebraicGeometry.EquivariantPicard.dolgachevObstruction_boxProd`, `TauCeti.AlgebraicGeometry.EquivariantPicard.mem_range_forgetToFixedHom_boxProd_iff`, `TauCeti.AlgebraicGeometry.EquivariantPicard.exists_partner_boxProd_linearizable`, `TauCeti.AlgebraicGeometry.EquivariantPicard.exists_partner_boxProd_linearizable_of_surjective`, `TauCeti.AlgebraicGeometry.EquivariantPicard.forgetToFixedHom_mul_cocycleH1Hom`, `TauCeti.AlgebraicGeometry.EquivariantPicard.forgetToFixedHom_mul_ofCharacter`, `TauCeti.AlgebraicGeometry.EquivariantPicard.nontrivial_mulH2_specRat`, `TauCeti.AlgebraicGeometry.EquivariantPicard.existsUnique_cocycleH1_mul_eq_of_forgetToFixedHom_eq`

**Sources**: [Dolgachev 2003](https://doi.org/10.1017/cbo9780511615436), *Lectures on Invariant Theory*; [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*


### Dividing Out Effective Cartier Divisors and Rational Maps to Projective Space

`PaperLib.AlgebraicGeometry.LineBundle.EffectiveCartierDivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LineBundle/EffectiveCartierDivision.lean) · 22 public theorems · 7 definitions · 1,044 lines

Flags: 1 formalization caveat

Given a homogeneous polynomial map `F₀, …, Fₙ` of uniform degree `d` on `ℙⁿ_R` and a `Spec R`-scheme morphism `f : Y ⟶ projectiveSpace R n` whose pullback base locus ideal sheaf `J := I.comap f` is effective Cartier, dividing out the canonical section of `𝒪_Y(J)` produces a globally generated line bundle `L_div := K ⊗ J.sheaf` and chart-compatible morphism `Φ : Y ⟶ projectiveSpace R N`.

**Main declarations**

- `AlgebraicGeometry.monomialTupleSection`, `AlgebraicGeometry.tupleOfDegree`, `AlgebraicGeometry.homogSection`, and `AlgebraicGeometry.sectionRatio_homogSection_eq_projectiveSpaceChartHom`: global sections of `L.npow d` induced by homogeneous polynomials of degree `d` and their chart formula via `TauCeti.dehomogenize`.
- `AlgebraicGeometry.zeroLocusIdealSheaf_comap`, `AlgebraicGeometry.sectionRatio_pullbackSectionsLE`: pullback compatibility of zero-locus ideal sheaves and section ratios along arbitrary scheme morphisms.
- `AlgebraicGeometry.dividedLineBundle`, `AlgebraicGeometry.dividedSection`, `AlgebraicGeometry.dividedLineBundleTensorDivisorIso`, `AlgebraicGeometry.zeroLocusIdealSheaf_dividedSection`, `AlgebraicGeometry.nonvanishingLocus_dividedSection_inf_compl`, `AlgebraicGeometry.sectionRatio_dividedSection`, and `AlgebraicGeometry.isGeneratingSectionFamily_dividedSection`: division of global sections by an effective Cartier ideal sheaf `J`.
- `AlgebraicGeometry.exists_morphism_projectiveSpace_of_principalization`: end-to-end extension of a rational map defined by homogeneous polynomials of uniform degree along a principalization morphism `f : Y ⟶ projectiveSpace R n`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*


### The Equivariant Picard Group, Cocycle Twists, and the $H^1$ Exact Sequence

`PaperLib.AlgebraicGeometry.LineBundle.EquivariantPicard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LineBundle/EquivariantPicard.lean) · 58 public theorems · 28 definitions · 1,084 lines

Let $X$ be a scheme equipped with a left group action $\sigma \colon G \to \mathrm{Aut}(X)$ by scheme automorphisms. Isomorphism classes of $G$-linearized invertible sheaves on $(X, \sigma)$ form a commutative group $\mathrm{Pic}^G(X)$ under tensor product and dualization, contravariantly functorial along $G$-equivariant scheme morphisms.

**Main declarations**

- `groupCohomology.MulOneCocycle`, `groupCohomology.mulOneCoboundarySubgroup`, `groupCohomology.MulH1`, `groupCohomology.mulH1AddEquivH1`: universe-polymorphic multiplicative $1$-cocycles, $1$-coboundaries, and $H^1(G, M)$, bridged to Mathlib's `groupCohomology.H1`.
- `AlgebraicGeometry.Scheme.globalUnitsMulDistribMulAction`, `AlgebraicGeometry.Scheme.sectionsUnitsMulDistribMulAction`: multiplicative $G$-actions on global and $G$-invariant local regular units via $g \cdot u = (\sigma(g^{-1}))^\sharp(u)$.
- `TauCeti.AlgebraicGeometry.EquivariantPicard`, `TauCeti.AlgebraicGeometry.EquivariantPicard.instCommGroup`, `TauCeti.AlgebraicGeometry.EquivariantPicard.pullbackHom`: the commutative equivariant Picard group $\mathrm{Pic}^G(X)$ and contravariant equivariant pullback homomorphism.
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.Linearization.ofCocycle`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.Linearization.toCocycle`, `TauCeti.AlgebraicGeometry.LinearizedInvertibleSheaf.ofCocycle`, `TauCeti.AlgebraicGeometry.LinearizedInvertibleSheaf.ofCharacter`, `TauCeti.AlgebraicGeometry.LinearizedInvertibleSheaf.ofCharacterOfIsTrivial`, `TauCeti.AlgebraicGeometry.LinearizedInvertibleSheaf.nonempty_iso_ofCocycle_iff`: $1$-cocycle and character twists $\mathcal{O}_X(c)$ of $\mathcal{O}_X$ and coboundary classification of their equivariant isomorphisms.
- `TauCeti.AlgebraicGeometry.LineBundleClass.mulDistribMulAction`, `TauCeti.AlgebraicGeometry.EquivariantPicard.forgetHom`, `TauCeti.AlgebraicGeometry.EquivariantPicard.forgetHom_mem_fixedPoints`, `TauCeti.AlgebraicGeometry.EquivariantPicard.fixedPicardSubgroup`, `TauCeti.AlgebraicGeometry.EquivariantPicard.forgetToFixedHom`, `TauCeti.AlgebraicGeometry.EquivariantPicard.cocycleH1Hom`, `TauCeti.AlgebraicGeometry.EquivariantPicard.cocycleH1Hom_injective`, `TauCeti.AlgebraicGeometry.EquivariantPicard.range_cocycleH1Hom_eq_ker_forgetHom`, `TauCeti.AlgebraicGeometry.EquivariantPicard.mulExact_cocycleH1Hom_forgetHom`, `TauCeti.AlgebraicGeometry.EquivariantPicard.mulExact_cocycleH1Hom_forgetToFixedHom`, `TauCeti.AlgebraicGeometry.EquivariantPicard.nontrivial_reflectionRat`: the exact sequence of the equivariant Picard group and reflection witnesses on $\mathrm{Spec}\,\mathbb{Q}[X]$.

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Dolgachev 2003](https://doi.org/10.1017/cbo9780511615436), *Lectures on Invariant Theory*


### Universal Twisting Sheaf on `Proj (Sym_R M)` and Local Chart Lifting

`PaperLib.AlgebraicGeometry.LineBundle.GeneratingSection.Chart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LineBundle/GeneratingSection/Chart.lean) · 30 public theorems · 8 definitions · 532 lines

Over a commutative ring $R$ and an $R$-module $M$, this module constructs the invertible tautological twisting sheaf $\mathcal{O}_{\mathbb{P}(M)}(1)$ on $\mathbb{P}(M) = \mathrm{Proj}(\mathrm{Sym}_R M)$ together with its canonical basepoint-free $R$-linear map $\alpha_M : M \to \Gamma(\mathbb{P}(M), \mathcal{O}(1))$, and builds the local coordinate chart morphisms $X_{v(m)} \to \mathrm{Proj}(\mathrm{Sym}_R M)$ for any basepoint-free linear system $(\mathcal{L}, v)$ on an $R$-scheme $X$, proving agreement on all pairwise overlaps $X_{v(m_1)} \cap X_{v(m_2)}$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.symTwistingOne`, `TauCeti.AlgebraicGeometry.symUniversalLinearMap`, and `TauCeti.AlgebraicGeometry.symUniversalPair`: the tautological invertible sheaf $\mathcal{O}(1)$ on $\mathrm{Proj}(\mathrm{Sym}_R M)$, its canonical linear map $\alpha_M$, and the universal generating pair $(\mathcal{O}(1), \alpha_M)$.
- `TauCeti.AlgebraicGeometry.away_sym_ringHom_ext`: ring-homomorphism extensionality out of $(\mathrm{Sym}_R M)_{(\iota(m_0))}$ on scalars $r \in R$ and degree-zero generator ratios.
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.sectionRatio`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.overlapRatioUnit`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.overlapRatioUnit_val`, and `TauCeti.AlgebraicGeometry.InvertibleSheaf.overlapRatioUnit_inv`: unique coordinate ratio regular functions and transition units on nonvanishing loci.
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.chartSymRingHom`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.chartAwayHom`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.existsUnique_chartAwayHom`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.chartMorphism`, and `TauCeti.AlgebraicGeometry.InvertibleSheaf.homOfLE_chartMorphism_eq`: local chart homomorphisms and scheme morphisms to $\mathrm{Proj}(\mathrm{Sym}_R M)$ agreeing on overlaps.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


### Generating Coordinate Section Families and Equivalence with Linear Pairs

`PaperLib.AlgebraicGeometry.LineBundle.GeneratingSection.Family` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LineBundle/GeneratingSection/Family.lean) · 34 public theorems · 14 definitions · 552 lines

For a commutative ring $R$ and an $R$-scheme $X$, this module develops basepoint-free coordinate section families $s : \iota \to \Gamma(X, \mathcal{L})$ of an invertible $\mathcal{O}_X$-module $\mathcal{L}$ (`IsGeneratingSectionFamily`), global section pullback (`pullbackGlobalSection`), the canonical equivalence between finite generating section families `GeneratingSectionFamily R n X` and basepoint-free linear pairs `GeneratingLinearPair R (Fin (n + 1) → R) X`, and the induced equivalence on isomorphism classes `GeneratingSectionClass R n X ≃ GeneratingLinearClass R (Fin (n + 1) → R) X`.

**Main declarations**

- `TauCeti.AlgebraicGeometry.InvertibleSheaf.IsGeneratingSectionFamily`: predicate that $\bigsqcup_{i : \iota} X_{s_i} = \top$, with `isGeneratingSectionFamily_def`, `isGeneratingSectionFamily_iff`, `isGeneratingSectionFamily_iff_forall`, `isGloballyGenerated`, and `pullback`.
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.pullbackGlobalSection`: pullback of a global section along an arbitrary scheme morphism, with `nonvanishingLocus_pullbackGlobalSection`.
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.isGeneratingSectionFamily_trivial_polynomial_int` and `TauCeti.AlgebraicGeometry.InvertibleSheaf.not_isGeneratingSectionFamily_zero_polynomial_int`: positive and negative `[Nontrivial]` witnesses on $\mathbb{A}^1_{\mathbb{Z}}$.
- `InvertibleSheaf.isGeneratingLinearMap_constr_iff`, `InvertibleSheaf.IsGeneratingLinearMap.isGeneratingSectionFamily_single`, and `InvertibleSheaf.IsGeneratingSectionFamily.hom_ext` (in `TauCeti.AlgebraicGeometry`): correspondence between generating `(n + 1)`-families and basepoint-free maps out of `Fin (n + 1) → R`.
- `TauCeti.AlgebraicGeometry.GeneratingSections`, `TauCeti.AlgebraicGeometry.GeneratingSectionFamily`, `TauCeti.AlgebraicGeometry.GeneratingSectionClass`, `TauCeti.AlgebraicGeometry.generatingSectionFamilyEquivLinearPair`, `TauCeti.AlgebraicGeometry.generatingSectionClassEquivLinearClass`, `TauCeti.AlgebraicGeometry.nontrivial_generatingSectionClass_specInt`, and `TauCeti.AlgebraicGeometry.nontrivial_generatingLinearClass_specInt`: bundled coordinate families, equivalences with `GeneratingLinearPair` and `GeneratingLinearClass`, and `[Nontrivial]` witnesses on $\mathrm{Spec}\,\mathbb{Z}$.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*


### Basepoint-Free Linear Systems of Sections and Intertwining Uniqueness

`PaperLib.AlgebraicGeometry.LineBundle.GeneratingSection.LinearMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LineBundle/GeneratingSection/LinearMap.lean) · 23 public theorems · 10 definitions · 352 lines

For a commutative ring $R$, an $R$-module $M$, and an $R$-scheme $X$ (`[Scheme.Over X (Spec (.of R))]`), this module defines basepoint-free $R$-linear maps $v : M \to_R \Gamma(X, \mathcal{L})$ into the global sections of an invertible $\mathcal{O}_X$-module $\mathcal{L}$, proves global uniqueness of intertwining $\mathcal{O}_X$-module morphisms, and bundles equivalence classes of generating linear pairs $(\mathcal{L}, v)$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.InvertibleSheaf.IsGeneratingLinearMap`: predicate that $\bigsqcup_{m \in M} X_{v(m)} = \top$, with `isGeneratingLinearMap_def`, `isGeneratingLinearMap_iff`, `isGeneratingLinearMap_iff_forall`, `isGloballyGenerated`, and `pullback`.
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.pullbackGlobalSectionsLinearMap`: $R$-linear pullback of global sections along a `Spec R`-morphism.
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.isGeneratingLinearMap_trivial_polynomial_int` and `TauCeti.AlgebraicGeometry.InvertibleSheaf.not_isGeneratingLinearMap_zero_polynomial_int`: positive and negative `[Nontrivial]` witnesses on $\mathbb{A}^1_{\mathbb{Z}}$.
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.IsGeneratingLinearMap.module_hom_ext`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.IsGeneratingLinearMap.hom_ext`, and `TauCeti.AlgebraicGeometry.InvertibleSheaf.IsGeneratingLinearMap.eq_of_intertwining`: uniqueness of morphisms and isomorphisms intertwining basepoint-free linear maps.
- `TauCeti.AlgebraicGeometry.GeneratingLinearMap`, `TauCeti.AlgebraicGeometry.GeneratingLinearPair`, `TauCeti.AlgebraicGeometry.GeneratingLinearPair.Rel`, and `TauCeti.AlgebraicGeometry.GeneratingLinearClass`: bundled generating linear pairs, pullback, and isomorphism classes.

**Sources**: [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


### Group Linearizations on Invertible Sheaves and Induced Section Representations

`PaperLib.AlgebraicGeometry.LineBundle.Linearization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LineBundle/Linearization.lean) · 41 public theorems · 30 definitions · 891 lines

Let $X$ be a scheme equipped with a left group action $\sigma \colon G \to \mathrm{Aut}(X)$ by scheme automorphisms. A **$G$-linearization** on an invertible $\mathcal{O}_X$-module $\mathcal{L}$ is a `AlgebraicGeometry.Scheme.Modules.Linearization` on its underlying $\mathcal{O}_X$-module $\mathcal{L}.\mathrm{obj}$, i.e., a compatible family of $\mathcal{O}_X$-module isomorphisms $\Phi_g \colon \sigma(g)^* \mathcal{L} \xrightarrow{\sim} \mathcal{L}$ ($g \in G$) satisfying the identity normalization $\Phi_1 = \mathrm{can}_1$ and the $1$-cocycle identity $\Phi_{g h} = \Phi_h \circ \sigma(h)^*(\Phi_g) \circ \mathrm{can}_{h, g}$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.InvertibleSheaf.Linearization`, `InvertibleSheaf.Linearization.trivial`, `InvertibleSheaf.Linearization.tensorProduct`, `InvertibleSheaf.Linearization.dual`, `InvertibleSheaf.Linearization.pullback`: $G$-linearizations on invertible $\mathcal{O}_X$-modules (defined as `Scheme.Modules.Linearization` on `L.obj`) and their invertible-sheaf trivial, tensor product, dual, and equivariant pullback operations.
- `TauCeti.AlgebraicGeometry.LinearizedInvertibleSheaf`, `LinearizedInvertibleSheaf.toEquivariantModule`, `LinearizedInvertibleSheaf.Hom`, `LinearizedInvertibleSheaf.instCategory`, `LinearizedInvertibleSheaf.unit`, `LinearizedInvertibleSheaf.trivial`, `LinearizedInvertibleSheaf.tensorProduct`, `LinearizedInvertibleSheaf.dual`, `LinearizedInvertibleSheaf.pullback`, `LinearizedInvertibleSheaf.pullbackFunctor`: bundled $G$-linearized invertible sheaves, equivariant morphisms, monoidal coherence isomorphisms, and equivariant pullback.
- `TauCeti.AlgebraicGeometry.LinearizedInvertibleSheaf.sectionsDistribMulAction`, `LinearizedInvertibleSheaf.smul_section_smul`, `LinearizedInvertibleSheaf.fixedSectionsAddSubgroup`, `LinearizedInvertibleSheaf.fixedSectionsModule`, `LinearizedInvertibleSheaf.nontrivial_fixedSectionsAddSubgroup_unit_specInt`: induced additive $G$-action on $\Gamma(U, \mathcal{L})$ over $G$-invariant opens $U$, semilinearity over $\Gamma(U, \mathcal{O}_X)$, the $\Gamma(U, \mathcal{O}_X)^G$-module $\Gamma(U, \mathcal{L})^G$, and a nontrivial invariant-section witness on $\mathrm{Spec}\,\mathbb{Z}$.
- `TauCeti.AlgebraicGeometry.LinearizedInvertibleSheaf.nonvanishingLocus_smul_section`, `LinearizedInvertibleSheaf.nonvanishingLocus_smul_section_eq_image`, `LinearizedInvertibleSheaf.isInvariant_nonvanishingLocus_of_semiInvariant`, `LinearizedInvertibleSheaf.isInvariant_nonvanishingLocus_of_fixed`: equivariance $X_{g \cdot s} = \sigma(g^{-1})^{-1}(X_s) = \sigma(g)(X_s)$ and $G$-invariance of $X_s$ for unit-semi-invariant and $G$-invariant sections.

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Dolgachev 2003](https://doi.org/10.1017/cbo9780511615436), *Lectures on Invariant Theory*


### Universal Property of $\mathrm{Proj}(\mathrm{Sym}_R M)$

`PaperLib.AlgebraicGeometry.LineBundle.ProjectiveMorphism.ProjSym` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LineBundle/ProjectiveMorphism/ProjSym.lean) · 11 public theorems · 4 definitions · 728 lines

Over a commutative ring $R$ and an arbitrary $R$-module $M$ (with no freeness or finite-generation hypothesis), Grothendieck's projective spectrum $\mathbb{P}(M) = \mathrm{Proj}(\mathrm{Sym}_R M)$ classifies pairs $(\mathcal{L}, v)$ consisting of an invertible $\mathcal{O}_X$-module $\mathcal{L}$ on an $R$-scheme $X$ and a basepoint-free $R$-linear map $v : M \to \Gamma(X, \mathcal{L})$ up to unique intertwining isomorphism (`\label{thm:lb-proj-universal-property}`(a)–(b)).

**Main declarations**

- `TauCeti.AlgebraicGeometry.InvertibleSheaf.toProjSym`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.toProjSym_projToSpec`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.toProjSym_preimage_basicOpen_ι`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.resLE_toProjSym_comp_basicOpenIsoSpec`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.pullbackTwistingIsoOfToProjSym`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.pullbackTwistingIsoOfToProjSym_hom_app_top`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.toProjSym_pullback_symUniversalPair`, and `TauCeti.AlgebraicGeometry.projSymOverEquivGeneratingLinearClass`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


### Coordinate Specialization to $\mathbb{P}^n_R$

`PaperLib.AlgebraicGeometry.LineBundle.ProjectiveMorphism.ProjectiveSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LineBundle/ProjectiveMorphism/ProjectiveSpace.lean) · 19 public theorems · 7 definitions · 716 lines

Specializing the universal property of $\mathrm{Proj}(\mathrm{Sym}_R M)$ from `PaperLib.AlgebraicGeometry.LineBundle.ProjectiveMorphism.ProjSym` along the canonical `Spec R`-isomorphism `projSymmetricAlgebraIsoProjectiveSpace` for $M = R^{n+1}$, this module establishes part (c) of `\label{thm:lb-proj-universal-property}`:

1. **Tautological sheaf and coordinate sections**: `projectiveSpaceTwistingOne` ($\mathcal{O}_{\mathbb{P}^n_R}(1)$), coordinate global sections `projectiveSpaceCoordSection` ($Z_0, \dots, Z_n$) with nonvanishing loci `projectiveSpaceBasicOpen R n i`, and the universal generating section family `projectiveSpaceUniversalFamily`.
2. **Coordinate morphism and explicit polynomial charts**: `InvertibleSheaf.toProjectiveSpace`, preimage formula `InvertibleSheaf.toProjectiveSpace_preimage_basicOpen`, explicit polynomial chart homomorphisms `InvertibleSheaf.projectiveSpaceChartHom` and `InvertibleSheaf.resLE_toProjectiveSpace_comp_chartIsoSpec`, and twisting pullback isomorphism `InvertibleSheaf.pullbackTwistingIsoOfToProjectiveSpace`.
3. **Bijection and nontriviality witness for $\mathbb{P}^n_R$**: `projectiveSpaceOverEquivGeneratingSectionClass` establishes the canonical equivalence between `Spec R`-morphisms $X \to \mathbb{P}^n_R$ and `GeneratingSectionClass R n X`, and `nontrivial_hom_specInt_projectiveSpace_one` witnesses nontriviality of the `Spec ℤ`-morphism set into $\mathbb{P}^1_{\mathbb{Z}}$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.projectiveSpaceTwistingOne`, `TauCeti.AlgebraicGeometry.projectiveSpaceCoordSection`, `TauCeti.AlgebraicGeometry.nonvanishingLocus_projectiveSpaceCoordSection`, `TauCeti.AlgebraicGeometry.isGeneratingSectionFamily_projectiveSpaceCoordSection`, and `TauCeti.AlgebraicGeometry.projectiveSpaceUniversalFamily`.
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.toProjectiveSpace`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.toProjectiveSpace_preimage_basicOpen`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.projectiveSpaceChartHom`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.resLE_toProjectiveSpace_comp_chartIsoSpec`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.pullbackTwistingIsoOfToProjectiveSpace`, `TauCeti.AlgebraicGeometry.projectiveSpaceOverEquivGeneratingSectionClass`, and `TauCeti.AlgebraicGeometry.nontrivial_hom_specInt_projectiveSpace_one`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*


### Homogeneous Localization Isomorphism for Line-Bundle Section Rings

`PaperLib.AlgebraicGeometry.LineBundle.SectionRing.Localization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LineBundle/SectionRing/Localization.lean) · 4 public theorems · 5 definitions · 543 lines

Let $X$ be a quasi-compact and quasi-separated scheme and let $\mathcal{L}$ be an invertible $\mathcal{O}_X$-module with global graded section ring $R(X, \mathcal{L}) = \bigoplus_{n \ge 0} \Gamma(X, \mathrm{Sym}^n_{\mathcal{O}_X}(\mathcal{L}))$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.InvertibleSheaf.homogeneousLocalizationAwayToSections`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.homogeneousLocalizationAwayToSections_mk`: canonical ring homomorphism $R(X, \mathcal{L})_{(t)} \to \Gamma(X_t, \mathcal{O}_X)$ on any scheme.
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.homogeneousLocalizationAwayRingEquiv`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.homogeneousLocalizationAwayRingEquiv_apply`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.homogeneousLocalizationAwayRingEquiv_mk`: homogeneous localization ring isomorphism $R(X, \mathcal{L})_{(t)} \simeq+* \Gamma(X_t, \mathcal{O}_X)$ on a quasi-compact quasi-separated scheme.
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.sectionLocalizationRingEquiv`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.sectionLocalizationRingEquiv_mk`: degree-one localization isomorphism $\Psi_{\mathcal{L}, s} : R(X, \mathcal{L})_{(\tilde{s})} \simeq+* \Gamma(X_s, \mathcal{O}_X)$.

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Open Chart Immersions into `Proj` and the Canonical Ample Embedding

`PaperLib.AlgebraicGeometry.LineBundle.SectionRing.OpenImmersion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LineBundle/SectionRing/OpenImmersion.lean) · 15 public theorems · 7 definitions · 710 lines

Let $X$ be a quasi-compact and quasi-separated scheme and let $\mathcal{L}$ be an invertible $\mathcal{O}_X$-module with global graded section ring $R(X, \mathcal{L}) = \bigoplus_{n \ge 0} \Gamma(X, \mathrm{Sym}^n_{\mathcal{O}_X}(\mathcal{L}))$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.InvertibleSheaf.map_homogeneousLocalizationAwayRingEquiv`: restriction compatibility of `homogeneousLocalizationAwayRingEquiv` with `HomogeneousLocalization.awayMap`.
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.homogeneousProjChartImmersion`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.homogeneousProjChartImmersion_def`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.isOpenImmersion_homogeneousProjChartImmersion`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.opensRange_homogeneousProjChartImmersion`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.homogeneousProjChartIso`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.homogeneousProjChartIso_hom_ι`: open chart immersions and chart isomorphisms $X_t \cong D_+(t)$.
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.sectionProjChartImmersion`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.sectionProjChartImmersion_def`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.isOpenImmersion_sectionProjChartImmersion`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.opensRange_sectionProjChartImmersion`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.sectionProjChartIso`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.sectionProjChartIso_hom_ι`: degree-one chart immersions and chart isomorphisms $X_s \cong D_+(\tilde{s})$.
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.isAffineOpen_homogeneousNonvanishingLocus_inf`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.homOfLE_homogeneousProjChartImmersion_left`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.homOfLE_homogeneousProjChartImmersion_eq`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.homogeneousProjChartImmersion_preimage_basicOpen`: intersection affineness, overlap compatibility, and basic-open preimages.
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.ampleOpenImmersionToProj`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.ampleOpenImmersionToProj_comp_ι`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.ampleOpenImmersionToProj_preimage_basicOpen`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.ampleOpenImmersionToProj_morphismRestrict`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.isIso_ampleOpenImmersionToProj_morphismRestrict`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.isOpenImmersion_ampleOpenImmersionToProj`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.quasiCompact_ampleOpenImmersionToProj`: canonical quasi-compact open immersion $j_{\mathcal{L}} : X \hookrightarrow \mathrm{Proj}\,R(X, \mathcal{L})$ for ample $\mathcal{L}$ and its chart restrictions.
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.instNontrivialProjGlobalSectionRingProjectiveLine`: domain-authentic `[Nontrivial]` witness on $\mathbb{P}^1_K$.

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*


### Homogeneous Nonvanishing Loci and Unique Local Section Ratios

`PaperLib.AlgebraicGeometry.LineBundle.SectionRing.Ratio` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LineBundle/SectionRing/Ratio.lean) · 13 public theorems · 3 definitions · 363 lines

Let $X$ be a scheme and let $\mathcal{L}$ be an invertible $\mathcal{O}_X$-module with global graded section ring $R(X, \mathcal{L}) = \bigoplus_{n \ge 0} \Gamma(X, \mathrm{Sym}^n_{\mathcal{O}_X}(\mathcal{L}))$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.InvertibleSheaf.homogeneousNonvanishingLocus`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.homogeneousNonvanishingLocus_def`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.homogeneousNonvanishingLocus_zero`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.homogeneousNonvanishingLocus_toGlobalDegreeOneSection`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.homogeneousNonvanishingLocus_mul`: nonvanishing loci of homogeneous global sections and their multiplicativity.
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.existsUnique_restrict_eq_smul_pow_of_mem_grade`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.homogeneousSectionRatio`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.homogeneousSectionRatio_smul_pow`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.eq_homogeneousSectionRatio_of_smul_pow_eq`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.homogeneousSectionRatio_zero`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.homogeneousSectionRatio_eq_of_mk_eq`: unique regular quotient functions on $X_t$ and invariance under fraction equivalence.
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.existsUnique_restrict_eq_smul_pow`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.sectionPowerRatio`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.sectionPowerRatio_smul_pow`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.eq_sectionPowerRatio_of_smul_pow_eq`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.sectionPowerRatio_zero`: degree-one specialization for global sections $s \in \Gamma(X, \mathcal{L})$.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*


### The Serre--Grothendieck Embedding Theorem and Quasi-Projectivity

`PaperLib.AlgebraicGeometry.LineBundle.SerreGrothendieck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LineBundle/SerreGrothendieck.lean) · 19 public theorems · 2 definitions · 656 lines

Let $R$ be a commutative ring and let $p : X \to \mathrm{Spec}\,R$ be an $R$-scheme. While ampleness of a Picard class $a \in \mathrm{Pic}(X)$ is an intrinsic open-covering condition on all positive powers $a^n$, very ampleness over $R$ embeds $X$ into a single projective space $\mathbb{P}^n_R$. The **Serre--Grothendieck theorem** bridges the two notions whenever $X$ is quasi-compact and locally of finite type over $R$:

1. **Very ample twisted by globally generated**: on a quasi-compact $R$-scheme $X$, tensoring a very ample invertible sheaf $\mathcal{V}$ (or Picard class $a$) with any globally generated invertible sheaf $\mathcal{G}$ yields an invertible sheaf $\mathcal{V} \otimes \mathcal{G}$ (or class $a \cdot [\mathcal{G}]$) very ample over $R$, via a finite generating subcover of $\mathcal{G}$, the graph-product immersion into $\mathbb{P}^n_R \times_{\mathrm{Spec}\,R} \mathbb{P}^\ell_R$, and `segreEmbedding`.
2. **Affine finite-type chart criterion (`\label{thm:lb-ample-power-very-ample}`(a))**: if $X$ is quasi-compact and covered by finitely many affine nonvanishing loci $X_{s_k}$ of global sections $s_k \in \Gamma(X, \mathcal{L})$ whose coordinate rings $\Gamma(X, X_{s_k})$ are finitely generated $R$-algebras, then there exists $m \ge 1$ such that $\mathcal{L}^{\otimes m}$ is very ample over $R$.
3. **Asymptotic very ampleness and morphism consequences (`\label{thm:lb-ample-power-very-ample}`(b))**: when $p : X \to \mathrm{Spec}\,R$ is locally of finite type,
- $X$ is quasi-compact and $a \in \mathrm{Pic}(X)$ is ample if and only if there exists $m \ge 1$ such that $a^m$ is very ample over $R$;
- when $a$ is ample, there exists $N \ge 1$ such that $a^n$ is very ample over $R$ for **every** integer $n \ge N$;
- any $R$-scheme locally of finite type carrying an ample Picard class has quasi-projective structure morphism $p : X \to \mathrm{Spec}\,R$, and when $p$ is proper it is projective (`IsProjective p` and `X.IsProjectiveOver R`).

**Main declarations**

- All declarations live in namespace `TauCeti.AlgebraicGeometry`:
- `InvertibleSheaf.IsGloballyGenerated.exists_fin_isGeneratingSectionFamily`, `LineBundleClass.IsVeryAmple.mul_of_isGloballyGenerated`, and `InvertibleSheaf.IsVeryAmple.tensorProduct_of_isGloballyGenerated`.
- `InvertibleSheaf.exists_npow_isVeryAmple_of_finite_cover` and `InvertibleSheaf.exists_npow_isVeryAmple_of_fin_cover`.
- `LineBundleClass.IsAmple.exists_forall_ge_pow_isVeryAmple` and `InvertibleSheaf.IsAmple.exists_forall_ge_npow_isVeryAmple`.
- `LineBundleClass.isAmple_iff_compactSpace_and_exists_pow_isVeryAmple`, `LineBundleClass.isAmple_iff_exists_pow_isVeryAmple`, `LineBundleClass.compactSpace_and_isAmple_iff_exists_pow_isVeryAmple`, `LineBundleClass.compactSpace_and_isAmple_iff_exists_pow_isVeryAmple_of_isNoetherianRing`, and `InvertibleSheaf.isAmple_iff_exists_npow_isVeryAmple`.
- `LineBundleClass.IsVeryAmple.isQuasiProjective_over`, `LineBundleClass.IsVeryAmple.isProjective_over`, `LineBundleClass.IsVeryAmple.isProjectiveOver`, `LineBundleClass.IsAmple.isQuasiProjective_over`, `LineBundleClass.IsAmple.isProjective_over`, and `LineBundleClass.IsAmple.isProjectiveOver`.
- `exists_nontrivial_projective_and_forall_ge_pow_isVeryAmple_rat`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*


### Symmetric Powers of Invertible Sheaves and Graded Section Rings

`PaperLib.AlgebraicGeometry.LineBundle.SymmetricPower.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LineBundle/SymmetricPower/Basic.lean) · 26 public theorems · 12 definitions · 412 lines

Let $X$ be a scheme and let $\mathcal{L}$ be an invertible $\mathcal{O}_X$-module. Because $\mathcal{L}$ has constant rank one at every point of $X$, every symmetric power $\mathrm{Sym}^n_{\mathcal{O}_X}(\mathcal{L})$ is again an invertible $\mathcal{O}_X$-module, and the symmetric powers assemble into the nonnegatively graded quasi-coherent symmetric algebra $\mathcal{R}(\mathcal{L}) = \bigoplus_{n \ge 0} \mathrm{Sym}^n_{\mathcal{O}_X}(\mathcal{L})$ together with its graded section rings $R(U, \mathcal{L}) = \bigoplus_{n \ge 0} \Gamma(U, \mathrm{Sym}^n_{\mathcal{O}_X}(\mathcal{L}))$.

**Main declarations**

- `Polynomial.monomial_mem_homogeneousSubmodule`, `Polynomial.C_mem_homogeneousSubmodule`, `Polynomial.mem_homogeneousSubmodule_iff_eq_monomial`, `Polynomial.homogeneousDecomposeAlgHom`: standard monomial grading on univariate polynomial rings `R[X]`.
- `AlgebraicGeometry.Scheme.Modules.isIso_of_epi_of_isInvertible`: every epimorphism between invertible `𝒪_X`-modules is an isomorphism.
- `TauCeti.AlgebraicGeometry.SheafOfModules.isInvertible_symmetricPower_obj`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.toQuasicoherent`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.symmetricPower`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.gradedSymmetricAlgebra`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.gradedSectionRing`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.gradedSectionRingGrading`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.gradedSectionRingComponentEquiv`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.gradedSectionRingComponentEquiv_apply`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.globalSectionRing`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.globalSectionRingGrading`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.degreeOneComponentIso`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.toDegreeOneSection`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.toGlobalDegreeOneSection`: symmetric-power invertible sheaves, graded section rings, and degree-one embeddings.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*


### Projective-Bundle Collapse for Invertible Sheaves

`PaperLib.AlgebraicGeometry.LineBundle.SymmetricPower.ProjectiveBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LineBundle/SymmetricPower/ProjectiveBundle.lean) · 6 public theorems · 3 definitions · 390 lines

Let $X$ be a scheme and let $\mathcal{L}$ be an invertible $\mathcal{O}_X$-module. Because $\mathcal{L}$ is locally free of rank one, its Grothendieck projective bundle $p_{\mathcal{L}} : \mathbb{P}_X(\mathcal{L}) \to X$ collapses to an isomorphism of schemes, and the tautological twisting sheaves $\mathcal{O}_{\mathbb{P}_X(\mathcal{L})}(n)$ correspond under $p_{\mathcal{L}}$ to the tensor powers $\mathcal{L}^{\otimes n}$ for all $n \in \mathbb{Z}$.

**Main declarations**

- `AlgebraicGeometry.Scheme.isIso_projectiveBundleToBase_invertible`, `AlgebraicGeometry.Scheme.projectiveBundleInvertibleIso`: collapse of the projective bundle of an invertible sheaf to an isomorphism over the base scheme.
- `AlgebraicGeometry.Scheme.pullbackProjectiveBundleTwistingOneIso`, `AlgebraicGeometry.Scheme.pullback_projectiveBundleToBase_mk`, `AlgebraicGeometry.Scheme.pullback_projectiveBundleInvertibleIso_inv_twistingClass_one`, `AlgebraicGeometry.Scheme.pullback_projectiveBundleInvertibleIso_inv_twistingClass`: identification of tautological twisting sheaves and Picard classes under collapse.
- `AlgebraicGeometry.Scheme.nontrivial_projectiveBundle_trivial_specIntPoly`: nontriviality witness for the projective bundle of the trivial invertible sheaf on `Spec ℤ[X]`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


### Symmetric-Power Class Identity, Functoriality, and Polynomial Trivialization

`PaperLib.AlgebraicGeometry.LineBundle.SymmetricPower.Trivialization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LineBundle/SymmetricPower/Trivialization.lean) · 12 public theorems · 5 definitions · 714 lines

Let $X$ be a scheme and let $\mathcal{L}$ be an invertible $\mathcal{O}_X$-module. Building on `PaperLib.AlgebraicGeometry.LineBundle.SymmetricPower.Basic`, this module establishes the Picard-class identification, functoriality, nonvanishing-locus formulas, and local polynomial trivialization of the graded symmetric algebra and graded section rings of $\mathcal{L}$:

- the unit and homogeneous multiplication morphisms in $\mathcal{R}(\mathcal{L})$ and $\mathrm{Sym}^i(\mathcal{L}) \otimes \mathrm{Sym}^j(\mathcal{L}) \to \mathrm{Sym}^{i+j}(\mathcal{L})$ are isomorphisms (`isIso_one_gradedSymmetricAlgebra`, `isIso_mul_gradedSymmetricAlgebra`, `isIso_symmetricPowerMul`), giving an explicit isomorphism $\mathrm{Sym}^n(\mathcal{L}) \cong \mathcal{L}^{\otimes n}$ (`symmetricPowerIsoNpow`) and the Picard class identity $[\mathrm{Sym}^n(\mathcal{L})] = [\mathcal{L}]^n$ (`mk_symmetricPower`);
- base-change compatibility $f^*\mathcal{R}(\mathcal{L}) \cong \mathcal{R}(f^*\mathcal{L})$ (`pullbackGradedSymmetricAlgebraIso`) inducing the functorial graded ring homomorphism $R(U, \mathcal{L}) \to+*ᵍ R(f^{-1}(U), f^*\mathcal{L})$ over $f^\sharp$ (`pullbackGradedSectionRingGradedHom`), together with isomorphism invariance `gradedSectionRingAlgEquivOfIso`;
- nonvanishing-locus identities for graded units, products, and homogeneous powers (`nonvanishingLocus_gOne_gradedSectionRing`, `nonvanishingLocus_gMul_gradedSectionRing`, `nonvanishingLocus_pow_of_mem_gradedSectionRingGrading`, `exists_pow_toDegreeOneSection`);
- univariate polynomial trivialization $\Gamma(X, U)[X] \simeq_{\Gamma(X, U)} R(U, \mathcal{L})$ over any open $U \subseteq X$ admitting a nowhere-vanishing section $e \in \Gamma(U, \mathcal{L})$ (`polynomialGradedSectionRingAlgEquiv`), and a nontrivial witness on $\mathrm{Spec}\,\mathbb{Z}[X]$ (`instNontrivialGlobalSectionRingSpecIntPoly`).

**Main declarations**

- `TauCeti.AlgebraicGeometry.InvertibleSheaf.isIso_one_gradedSymmetricAlgebra`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.isIso_mul_gradedSymmetricAlgebra`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.isIso_symmetricPowerMul`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.symmetricPowerIsoNpow`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.mk_symmetricPower`: symmetric-power multiplication isomorphisms and Picard class identity.
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.pullbackGradedSymmetricAlgebraIso`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.pullbackGradedSectionRingGradedHom`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.gradedSectionRingAlgEquivOfIso`: pullback functoriality and isomorphism invariance of graded section rings.
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.nonvanishingLocus_gOne_gradedSectionRing`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.nonvanishingLocus_gMul_gradedSectionRing`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.nonvanishingLocus_pow_of_mem_gradedSectionRingGrading`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.exists_pow_toDegreeOneSection`: nonvanishing loci of graded units, products, and powers.
- `TauCeti.AlgebraicGeometry.InvertibleSheaf.polynomialGradedSectionRingAlgEquiv`, `TauCeti.AlgebraicGeometry.InvertibleSheaf.instNontrivialGlobalSectionRingSpecIntPoly`: univariate polynomial trivialization and nontriviality witness.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*


### Very Ample Line Bundles: Definition, Coordinate Criterion, Positivity, and Pullback

`PaperLib.AlgebraicGeometry.LineBundle.VeryAmple.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LineBundle/VeryAmple/Basic.lean) · 35 public theorems · 2 definitions · 559 lines

Over a commutative ring $R$ and an $R$-scheme $p : X \to \mathrm{Spec}\,R$, an invertible $\mathcal{O}_X$-module $\mathcal{L}$ (or Picard class $a \in \mathrm{Pic}(X)$) is **very ample over $R$** if $X$ admits an $R$-scheme immersion $i : X \hookrightarrow \mathbb{P}^n_R$ into a finite-dimensional projective space pulling the tautological twisting sheaf $\mathcal{O}_{\mathbb{P}^n_R}(1)$ back to $\mathcal{L}$ (or $a$).

**Main declarations**

- In `AlgebraicGeometry`: `AlgebraicGeometry.isClosedImmersion_of_isImmersion_of_isProper`, `AlgebraicGeometry.isClosedImmersion_of_isImmersion_of_isProper_comp`, `AlgebraicGeometry.isClosedImmersion_of_isImmersion_projectiveSpace`, `AlgebraicGeometry.isImmersion_pullback_lift_left`, `AlgebraicGeometry.isImmersion_pullback_lift_right`, `AlgebraicGeometry.isClosedImmersion_morphismRestrict_of_resLE`, `AlgebraicGeometry.isImmersion_of_iSup_preimage_eq_top`, and `AlgebraicGeometry.isAffineOpen_projectiveSpaceBasicOpen`.
- In `TauCeti.AlgebraicGeometry`:
- `InvertibleSheaf.IsVeryAmple`, `InvertibleSheaf.isVeryAmple_iff_of_iso`, `InvertibleSheaf.isClosedImmersion_resLE_toProjectiveSpace_of_surjective`, `LineBundleClass.IsVeryAmple`, `LineBundleClass.isVeryAmple_mk_iff`, `isVeryAmple_projectiveSpaceTwistingOne`, and `isVeryAmple_mk_projectiveSpaceTwistingOne`.
- `InvertibleSheaf.isVeryAmple_iff_exists_isImmersion_toProjectiveSpace`, `InvertibleSheaf.isVeryAmple_iff_exists_isClosedImmersion`, `InvertibleSheaf.isVeryAmple_iff_exists_isClosedImmersion_toProjectiveSpace`, `LineBundleClass.isVeryAmple_iff_exists_isClosedImmersion`, `InvertibleSheaf.IsVeryAmple.isGloballyGenerated`, `isAmple_projectiveSpaceTwistingOne`, `LineBundleClass.IsVeryAmple.isAmple`, and `InvertibleSheaf.IsVeryAmple.isAmple`.
- `LineBundleClass.IsVeryAmple.pullback_of_isImmersion` and `InvertibleSheaf.IsVeryAmple.pullback_of_isImmersion`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


### Very Ample Line Bundles: Tensor Closure, Base Change, and Projective-Line Witnesses

`PaperLib.AlgebraicGeometry.LineBundle.VeryAmple.Permanence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LineBundle/VeryAmple/Permanence.lean) · 18 public theorems · 1 definitions · 376 lines

Building on `PaperLib.AlgebraicGeometry.LineBundle.VeryAmple.Basic` and the Segre closed immersion from `PaperLib.AlgebraicGeometry.LineBundle.VeryAmple.Segre`, this module establishes the multiplicative permanence laws, base-ring change invariance, and complete projective-line classification of very ample invertible sheaves and Picard classes (`prop:lb-very-ample-permanence`(c)–(d)):

1. **Tensor-product and positive-power closure (`prop:lb-very-ample-permanence`(c))**: composition of the graph-product immersion with `segreEmbedding` shows that very ampleness over $R$ is closed under multiplication in $\mathrm{Pic}(X)$ (`LineBundleClass.IsVeryAmple.mul`), tensor product (`InvertibleSheaf.IsVeryAmple.tensorProduct`), and positive powers (`pow`, `npow`).
2. **Base-ring change permanence (`prop:lb-very-ample-permanence`(c))**: in any cartesian base-change square over $\mathrm{Spec}\,S \to \mathrm{Spec}\,R$, pulling back a class very ample over $R$ yields a class very ample over $S$ (`of_isPullback_algebraMap`, `baseChange`).
3. **Projective-line classification and `[Nontrivial]` witnesses (`prop:lb-very-ample-permanence`(d))**: on $\mathbb{P}^1_K$ over any field $K$, $[\mathcal{O}_{\mathbb{P}^1_K}(d)]$ is very ample over $K$ if and only if $1 \le d$, supplying sharp positive ($d = 1$) and negative ($d = 0$) witnesses on $\mathbb{P}^1_{\mathbb{Q}}$.

**Main declarations**

- All declarations below lie in `TauCeti.AlgebraicGeometry`:
- `LineBundleClass.IsVeryAmple.mul`, `InvertibleSheaf.IsVeryAmple.tensorProduct`, `LineBundleClass.IsVeryAmple.pow`, and `InvertibleSheaf.IsVeryAmple.npow`.
- `LineBundleClass.IsVeryAmple.of_isPullback_algebraMap`, `InvertibleSheaf.IsVeryAmple.of_isPullback_algebraMap`, `LineBundleClass.IsVeryAmple.baseChange`, and `InvertibleSheaf.IsVeryAmple.baseChange`.
- `projectiveLine.isVeryAmple_twistingSheaf_one`, `projectiveLine.isVeryAmple_twistingSheaf_of_one_le`, `projectiveLine.not_isVeryAmple_one`, `projectiveLine.not_isVeryAmple_twistingSheaf_of_nonpos`, `projectiveLine.isVeryAmple_twistingSheaf_iff`, `projectiveLine.isVeryAmple_twistingSheaf_iff_pos`, `projectiveLine.exists_isVeryAmple_projectiveLine_rat`, `projectiveLine.exists_not_isVeryAmple_projectiveLine_rat`, `projectiveLine.exists_invertibleSheaf_isVeryAmple_projectiveLine_rat`, and `projectiveLine.exists_invertibleSheaf_not_isVeryAmple_projectiveLine_rat`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*


### The Segre Closed Immersion

`PaperLib.AlgebraicGeometry.LineBundle.VeryAmple.Segre` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LineBundle/VeryAmple/Segre.lean) · 9 public theorems · 4 definitions · 585 lines

Over any commutative ring $R$ and integers $n, m \ge 0$, the exterior tensor product $\mathcal{O}_{\mathbb{P}^n_R}(1) \boxtimes \mathcal{O}_{\mathbb{P}^m_R}(1) = \mathrm{pr}_1^* \mathcal{O}_{\mathbb{P}^n_R}(1) \otimes \mathrm{pr}_2^* \mathcal{O}_{\mathbb{P}^m_R}(1)$ on $\mathbb{P}^n_R \times_{\mathrm{Spec}\,R} \mathbb{P}^m_R$ is globally generated by the $(n + 1)(m + 1)$ pairwise pure-tensor coordinate sections $Z_u \otimes W_v$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.segreIndexEquiv` and `TauCeti.AlgebraicGeometry.segreIndexEquiv_def`.
- `TauCeti.AlgebraicGeometry.segreLineBundle`, `TauCeti.AlgebraicGeometry.segreCoordSection`, `TauCeti.AlgebraicGeometry.nonvanishingLocus_segreCoordSection`, and `TauCeti.AlgebraicGeometry.isGeneratingSectionFamily_segreCoordSection`.
- `TauCeti.AlgebraicGeometry.segreEmbedding`, `TauCeti.AlgebraicGeometry.segreEmbedding_over`, `TauCeti.AlgebraicGeometry.instIsOverSegreEmbedding`, `TauCeti.AlgebraicGeometry.segreEmbedding_preimage_basicOpen`, `TauCeti.AlgebraicGeometry.pullback_segreEmbedding_twistingOne`, `TauCeti.AlgebraicGeometry.instIsClosedImmersionSegreEmbedding`, and `TauCeti.AlgebraicGeometry.instIsImmersionSegreEmbedding`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*


