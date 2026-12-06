# Diffeology

Area `PaperLib.Geometry.Diffeology` of DeepMind's PaperLib: 16 modules, 995 public theorems, 382 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Algebra` | 80 | Diffeological Groups, Rings, Modules, Quotients, and Irrational Tori |
| `Basic` | 154 | Extremal Diffeologies, Coproducts, Products, Smooth Maps, and Diffeomorphisms |
| `Category` | 45 | Categorical Structure, Generating Families, Continuous Diffeology, and Wire Diffeology |
| `DeRham` | 53 | De Rham Cohomology of Diffeological Spaces |
| `DifferentialForm` | 33 | Differential Forms on Diffeological Spaces |
| `DifferentialSpace` | 108 | Sikorski Differential Spaces, the `Φ ⊣ Π` Adjunction, Reflexivity, and Frölicher Spaces |
| `DirectSum` | 50 | Generated Diffeological Vector Spaces, Smooth Direct Sums, and Characteristic Subspaces |
| `ExteriorProduct` | 52 | Exterior Product, Cup Product, and Poincaré Lemma for Diffeological Forms |
| `Frolicher` | 20 | Frölicher Spaces, Equivalence with Reflexive Spaces, and Wire Diffeology Invariance |
| `FunctionSpace` | 68 | Functional Diffeology, Cartesian Closedness, and Smooth Homotopy |
| `GaloisPrincipalBundle` | 13 | Galois Covers as Diffeological Principal Bundles |
| `Groupoid` | 27 | Diffeological Groupoids, Morphisms, Vertex Groups, and Smooth Manifold Bridges |
| `PlotCategory` | 43 | The Site `Cart`, Plot Categories `PlotCat X`, and Smooth Direct Sum Characterizations |
| `PrincipalBundle` | 122 | Diffeological Principal Bundles, Associated Bundles, Atiyah Groupoids, and 1-Cocycles |
| `QuasiLieGroupoid` | 49 | Complex Sikorski Functions, Coset Quotient Groupoids, and Quasi-Lie Groupoids |
| `VectorSpace` | 78 | Diffeological Vector Spaces, the Category `DVect`, and Fine Diffeologies |

### Diffeological Groups, Rings, Modules, Quotients, and Irrational Tori

`PaperLib.Geometry.Diffeology.Algebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeology/Algebra.lean) · 80 public theorems · 18 definitions · 1,123 lines

Algebraic structures compatible with a diffeology, built on `Mathlib.Geometry.Diffeology.Basic`, `TauCeti.Geometry.Diffeology`, and `PaperLib.Geometry.Diffeology.Basic`:

1. **Diffeological algebraic typeclasses**: `DSmoothMul`, `DSmoothAdd`, `DSmoothInv`, `DSmoothNeg`, `IsDiffeologicalGroup`, `IsDiffeologicalAddGroup`, `IsDiffeologicalRing`, `DSmoothSMul`, and `IsDiffeologicalModule`, together with characterizing `_iff` bridges.
2. **Smoothness of derived operations and translation diffeomorphisms**: smooth division, subtraction, natural and integer powers/multiples, left and right translations, and the self-diffeomorphisms `DDiffeomorph.inv`, `DDiffeomorph.neg`, `DDiffeomorph.mulLeft`, `DDiffeomorph.addLeft`, `DDiffeomorph.mulRight`, `DDiffeomorph.addRight`, and `DDiffeomorph.conj`.
3. **Normed spaces and permanence properties**: every smooth-compatible real normed space `E` is a diffeological `ℝ`-module and `ℝ` is a diffeological ring; diffeological monoids, groups, rings, actions, and modules pass to binary products `X × Y`, indexed products `∀ i, X i`, and algebraic subobjects (`Submonoid`, `AddSubmonoid`, `Subgroup`, `AddSubgroup`, `Subring`, `Submodule`) with the subspace diffeology.
4. **Quotient diffeological groups and modules**: quotient diffeologies and `D`-topology compatibility on `G ⧸ N`, `A ⧸ H`, and `M ⧸ W`, subduction of canonical projections, and descent of smooth group and module operations along finite products of subductions.
5. **Dense subgroup quotients of `ℝ`, irrational tori, and separation witnesses**: characterization of indiscreteness of `dTopology` on `ℝ ⧸ Γ` via density of `Γ`, nontriviality and non-discreteness/non-coarseness for countable subgroups `Γ ≤ ℝ`, the diffeological torus `DiffeologicalTorus α = ℝ ⧸ (ℤ + αℤ)` (`dTopology = ⊤ ↔ Irrational α`), and `[Nontrivial]` negative witnesses on `ℝ` separating `DSmoothAdd` and `DSmoothNeg`.

**Main declarations**

- `Diffeology.DSmoothMul`, `Diffeology.DSmoothAdd`, `Diffeology.DSmoothInv`, `Diffeology.DSmoothNeg`, `Diffeology.IsDiffeologicalGroup`, `Diffeology.IsDiffeologicalAddGroup`, `Diffeology.IsDiffeologicalRing`, `Diffeology.DSmoothSMul`, `Diffeology.IsDiffeologicalModule`.
- `Diffeology.DDiffeomorph.inv`, `Diffeology.DDiffeomorph.neg`, `Diffeology.DDiffeomorph.mulLeft`, `Diffeology.DDiffeomorph.addLeft`, `Diffeology.DDiffeomorph.mulRight`, `Diffeology.DDiffeomorph.addRight`, `Diffeology.DDiffeomorph.conj`.
- `Diffeology.instIsDiffeologicalModuleRealOfIsContDiffCompatible`, `Diffeology.instIsDiffeologicalRingReal`.
- `Diffeology.instDiffeologicalSpaceQuotientGroup`, `Diffeology.instDiffeologicalSpaceQuotientAddGroup`, `Diffeology.instDiffeologicalSpaceSubmoduleQuotient`, `Diffeology.instIsDiffeologicalGroupQuotient`, `Diffeology.instIsDiffeologicalAddGroupQuotient`, `Diffeology.instIsDiffeologicalModuleQuotient`.
- `Diffeology.dTopology_quotient_real_eq`, `Diffeology.dTopology_quotient_real_eq_top_iff`, `Diffeology.not_isDiscreteDiffeology_quotient_real_of_countable`, `Diffeology.not_isCoarseDiffeology_quotient_real_of_countable`, `Diffeology.DiffeologicalTorus`, `Diffeology.dTopology_diffeologicalTorus_eq_top_iff`, `Diffeology.exists_diffeology_not_dSmoothAdd_real`, `Diffeology.exists_diffeology_not_dSmoothNeg_real`.

**Sources**: [Iglesias-Zemmour 2013](https://doi.org/10.1090/surv/185), *Diffeology*; [Christensen, Sinnamon & Wu 2014](https://doi.org/10.2140/pjm.2014.272.87), *The D-topology for diffeological spaces*; [Kriegl & Michor 1997](https://doi.org/10.1090/surv/053), *The Convenient Setting of Global Analysis*


### Extremal Diffeologies, Coproducts, Products, Smooth Maps, and Diffeomorphisms

`PaperLib.Geometry.Diffeology.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeology/Basic.lean) · 154 public theorems · 35 definitions · 1,272 lines

Foundational constructions and bundled morphisms for diffeological spaces, built on `Mathlib.Geometry.Diffeology.Basic` and `TauCeti.Geometry.Diffeology`:

1. **Monotonicity of the D-topology and lattice endpoints**: `dTopology_mono`, plot and D-topology characterizations of the discrete (`⊥`) and coarse (`⊤`) diffeologies, mixin classes `IsDiscreteDiffeology` and `IsCoarseDiffeology`, and separation witnesses on `ℝ`.
2. **Indexed products and coproducts**: diffeologies on `∀ i, X i`, `Σ i, X i`, and `X ⊕ Y`, their universal smoothness properties, induction inclusions, and D-topologies.
3. **Bundled smooth maps (`DSmoothMap`)**: categorical constructors, universal product bijection `DSmoothMap.piEquiv`, and pointwise `AddCommGroup` and `Module ℝ` structures on `DSmoothMap X V`.
4. **Diffeomorphisms (`DDiffeomorph`, `X ≃ᵈ Y`)**: induction and subduction criteria, range corestriction of inductions, induced homeomorphisms, self-diffeomorphism group `Group (X ≃ᵈ X)` and faithful action on `X`, and structural product/coproduct diffeomorphisms.

**Main declarations**

- `Diffeology.dTopology_mono`, `Diffeology.isPlot_bot_iff`, `Diffeology.dTopology_bot`, `Diffeology.IsDiscreteDiffeology`, `Diffeology.isPlot_top`, `Diffeology.isPlot_top_iff`, `Diffeology.dTopology_top`, `Diffeology.IsCoarseDiffeology`.
- `Diffeology.instDiffeologicalSpacePi`, `Diffeology.isPlotOn_pi_iff`, `Diffeology.instDiffeologicalSpaceSigma`, `Diffeology.isPlot_sigma_iff`, `Diffeology.instDiffeologicalSpaceSum`, `Diffeology.isPlot_sum_iff`.
- `Diffeology.DSmoothMap`, `Diffeology.DSmoothMap.piEquiv`.
- `Diffeology.DDiffeomorph` (`≃ᵈ`), `Diffeology.DDiffeomorph.smul_def`.

**Sources**: [Iglesias-Zemmour 2013](https://doi.org/10.1090/surv/185), *Diffeology*; [Baez & Hoffnung 2011](https://doi.org/10.1090/s0002-9947-2011-05107-x), *Convenient categories of smooth spaces*; [Christensen, Sinnamon & Wu 2014](https://doi.org/10.2140/pjm.2014.272.87), *The D-topology for diffeological spaces*; [Kriegl & Michor 1997](https://doi.org/10.1090/surv/053), *The Convenient Setting of Global Analysis*


### Categorical Structure, Generating Families, Continuous Diffeology, and Wire Diffeology

`PaperLib.Geometry.Diffeology.Category` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeology/Category.lean) · 45 public theorems · 26 definitions · 996 lines

This module develops local open-domain plot characterizations, generating families, the continuous diffeology, the complete, cocomplete, Cartesian closed category `Dflg` of diffeological spaces, the adjunction `D ⊣ C` with topological spaces, and the wire diffeology on Euclidean spaces:

1. **Open-domain plot characterizations and D-topology bridges**: equivalence between diffeological smoothness on an open subset `U ⊆ 𝔼ⁿ` and `ContDiffOn ℝ ∞`, smooth reparametrization on open domains, open-cover locality, universal property of `dTopology`, openness of `D`-open subsets of `D`-open subspaces, and openness (hence clopenness) of every `D`-connected component.
2. **Generating families**: open-domain generating families `generateFromOpens`, local smooth factorization characterizations of `DiffeologicalSpace.generateFrom` (general and covering), and generation of `TauCeti.manifoldDiffeology` by inverse atlas charts.
3. **Continuous diffeology**: `continuousDiffeology T` whose plots are continuous maps `𝔼ⁿ → T`, characterizations of its plots and smooth maps into it, and comparison inequalities with `dTopology`.
4. **Category `Dflg` of diffeological spaces**: `Category`, `ConcreteCategory`, completeness (`HasLimits`), cocompleteness (`HasColimits`), preservation of limits and colimits by `forget`, `CartesianMonoidalCategory`, `MonoidalClosed` (via the functional diffeology and `DSmoothMap.curryDDiffeomorph`), and the adjunction `dTopologyFunctor ⊣ continuousDiffeologyFunctor` between `Dflg` and `TopCat`.
5. **Wire diffeology**: `wireDiffeology n` generated by smooth 1-plots `𝔼¹ → 𝔼ⁿ`, its local factorization characterization, strict fineness `wireDiffeology n < NormedSpace.toDiffeology 𝔼ⁿ` for `2 ≤ n` via `wirePlaneInclusion`, sharpness for `n ≤ 1`, and non-vacuity witnesses.

**Main declarations**

- `Diffeology.dSmooth_open_iff_contDiffOn`, `Diffeology.dSmooth_open_comp_contDiffOn`, `Diffeology.dSmooth_open_iff_exists_open_cover`, `Diffeology.dSmooth_open_iff_of_iUnion_eq`, `Diffeology.dTopology_le_iff_forall_isPlot_continuous`, `Diffeology.isOpen_dTopology_image_subtype_val`, `Diffeology.isOpen_dTopology_connectedComponent`, `Diffeology.isClopen_dTopology_connectedComponent`.
- `Diffeology.generateFromOpens`, `Diffeology.generateFromOpens_le_iff`, `Diffeology.isPlot_generateFromOpens_iff`, `Diffeology.dSmooth_open_generateFromOpens_iff`, `Diffeology.isPlot_generateFrom_iff`, `Diffeology.isPlot_generateFrom_iff_of_covering`, `Diffeology.atlasGeneratingFamily`, `Diffeology.manifoldDiffeology_eq_generateFrom_atlas`.
- `Diffeology.continuousDiffeology`, `Diffeology.isPlot_continuousDiffeology_iff`, `Diffeology.dSmooth_continuousDiffeology_iff`, `Diffeology.dTopology_continuousDiffeology_le`, `Diffeology.le_continuousDiffeology_dTopology`.
- `Diffeology.Dflg`, `Diffeology.Dflg.instCategory`, `Diffeology.Dflg.instConcreteCategory`, `Diffeology.Dflg.instHasLimits`, `Diffeology.Dflg.instHasColimits`, `Diffeology.Dflg.instCartesianMonoidalCategory`, `Diffeology.Dflg.instMonoidalClosed`, `Diffeology.dTopologyFunctor`, `Diffeology.continuousDiffeologyFunctor`, `Diffeology.dTopologyContinuousAdjunction`.
- `Diffeology.wireDiffeology`, `Diffeology.wireDiffeology_le`, `Diffeology.isPlot_wireDiffeology_iff`, `Diffeology.wirePlaneInclusion`, `Diffeology.not_isPlot_wireDiffeology_wirePlaneInclusion`, `Diffeology.wireDiffeology_lt_standard`, `Diffeology.wireDiffeology_eq_standard_of_le_one`.

**Sources**: [Baez & Hoffnung 2011](https://doi.org/10.1090/s0002-9947-2011-05107-x), *Convenient categories of smooth spaces*; [Christensen, Sinnamon & Wu 2014](https://doi.org/10.2140/pjm.2014.272.87), *The D-topology for diffeological spaces*; [Iglesias-Zemmour 2013](https://doi.org/10.1090/surv/185), *Diffeology*; [Kriegl & Michor 1997](https://doi.org/10.1090/surv/053), *The Convenient Setting of Global Analysis*


### De Rham Cohomology of Diffeological Spaces

`PaperLib.Geometry.Diffeology.DeRham` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeology/DeRham.lean) · 53 public theorems · 11 definitions · 746 lines

This module develops the exterior calculus and De Rham cohomology of diffeological spaces on top of `PaperLib.Geometry.Diffeology.Basic` and `PaperLib.Geometry.Diffeology.DifferentialForm`:

1. **Diffeomorphism pullback isomorphism**: every diffeomorphism $e : X \simeq_d Y$ induces an $\mathbb{R}$-linear equivalence $e^* : \Omega^k(Y; V) \simeq_{\mathbb{R}} \Omega^k(X; V)$ with inverse $(e^{-1})^*$.
2. **Identification of $0$-forms with smooth maps**: evaluation on constant $0$-dimensional plots defines a canonical $\mathbb{R}$-linear equivalence $\Omega^0(X; V) \simeq_{\mathbb{R}} C^\infty(X, V)$ (`DifferentialForm.zeroFormLinearEquiv`).
3. **Exterior derivative, closed and exact forms, and De Rham cohomology**: plotwise exterior differentiation $d : \Omega^k(X; V) \to \Omega^{k+1}(X; V)$ commutes with pullback along smooth maps and satisfies $d^2 = 0$, yielding the submodules of closed forms $Z^k_{\mathrm{dR}}(X; V)$ and exact forms $B^k_{\mathrm{dR}}(X; V) \subseteq Z^k_{\mathrm{dR}}(X; V)$, the quotient De Rham cohomology spaces $H^k_{\mathrm{dR}}(X; V)$, contravariant functoriality $H^k_{\mathrm{dR}}(f)$, and diffeomorphism invariance.
4. **Explicit witnesses on $\mathbb{R}$**: $d(\mathrm{id}_{\mathbb{R}}) = dx$, separating closed from non-closed $0$-forms and exact from non-exact closed forms, and witnessing `Nontrivial (DeRhamCohomology 0 ℝ ℝ)`.

**Main declarations**

- `Diffeology.DDiffeomorph.differentialFormPullback`: $\mathbb{R}$-linear isomorphism $\Omega^k(Y; V) \simeq_{\mathbb{R}} \Omega^k(X; V)$ induced by a diffeomorphism $X \simeq_d Y$.
- `Diffeology.DifferentialForm.ofDSmoothMap`, `Diffeology.DifferentialForm.zeroFormLinearEquiv`: canonical $\mathbb{R}$-linear equivalence $\Omega^0(X; V) \simeq_{\mathbb{R}} C^\infty(X, V)$.
- `Diffeology.DifferentialForm.extDeriv`: plotwise exterior derivative $d : \Omega^k(X; V) \to_{\mathbb{R}} \Omega^{k+1}(X; V)$.
- `Diffeology.DifferentialForm.closedForms`, `Diffeology.DifferentialForm.exactForms`, `Diffeology.DifferentialForm.exactForms_le_closedForms`: De Rham cocycle and coboundary submodules.
- `Diffeology.DeRhamCohomology`, `Diffeology.RealDeRhamCohomology`, `Diffeology.DeRhamCohomology.mk`, `Diffeology.DeRhamCohomology.map`, `Diffeology.DDiffeomorph.deRhamCohomologyLinearEquiv`: De Rham cohomology space $H^k_{\mathrm{dR}}(X; V)$, contravariant functoriality, and diffeomorphism invariance.

**Sources**: [Iglesias-Zemmour 2013](https://doi.org/10.1090/surv/185), *Diffeology*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Differential Forms on Diffeological Spaces

`PaperLib.Geometry.Diffeology.DifferentialForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeology/DifferentialForm.lean) · 33 public theorems · 7 definitions · 876 lines

This module develops differential $k$-forms on diffeological spaces with values in a real normed vector space $V$, their $\mathbb{R}$-vector space structure, local determination on open neighborhoods of plot domains, vanishing on constant plots in positive degree, contravariant pullback along smooth maps, the canonical $\mathbb{R}$-linear equivalence between differential $k$-forms on $\mathbb{R}^n$ and classical smooth $k$-forms on $\mathbb{R}^n$, and the fundamental descent criterion for differential forms along subductions.

**Main declarations**

- `Diffeology.DifferentialForm`: $V$-valued differential $k$-forms on a diffeological space $X$.
- `Diffeology.RealDifferentialForm`: real-valued differential $k$-forms $\Omega^k(X)$ on $X$.
- `Diffeology.DifferentialForm.evalPlot_eq_of_eqOn`, `Diffeology.DifferentialForm.evalPlot_eq_of_eventuallyEq`: local determination of plot values.
- `Diffeology.DifferentialForm.evalPlot_const_of_pos`, `Diffeology.DifferentialForm.evalPlot_const_succ`: vanishing on constant plots in positive degree.
- `Diffeology.DifferentialForm.pullback`: contravariant $\mathbb{R}$-linear pullback $f^*$ along a smooth map $f : X \to Y$.
- `Diffeology.DifferentialForm.cartesianLinearEquiv`, `Diffeology.DifferentialForm.ofCartesianContDiff`: canonical $\mathbb{R}$-linear equivalence between $\Omega^k(\mathbb{R}^n; V)$ and $C^\infty(\mathbb{R}^n, \Lambda^k(\mathbb{R}^n, V))$.
- `Diffeology.DifferentialForm.pullback_injective_of_isSubduction`, `Diffeology.DifferentialForm.mem_range_pullback_iff_of_isSubduction`, `Diffeology.DifferentialForm.existsUnique_pullback_eq_of_isSubduction`: subduction descent theorem for differential forms.
- `Diffeology.DifferentialForm.dx`: canonical nonzero $1$-form $dx \in \Omega^1(\mathbb{R})$.

**Sources**: [Iglesias-Zemmour 2013](https://doi.org/10.1090/surv/185), *Diffeology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*


### Sikorski Differential Spaces, the `Φ ⊣ Π` Adjunction, Reflexivity, and Frölicher Spaces

`PaperLib.Geometry.Diffeology.DifferentialSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeology/DifferentialSpace.lean) · 108 public theorems · 60 definitions · 1,485 lines

This module develops Sikorski differential spaces, their complete and cocomplete category `Dfrn`, the adjoint pair `Φ ⊣ Π` between diffeological spaces (`Dflg`) and differential spaces (`Dfrn`), the initial `I`-topology of a diffeological space, reflexivity, Frölicher spaces (`Frol`), and permanence of reflexivity under manifolds, subspaces, products, limits in `Dflg`, and colimits in `Dfrn`:

1. **Sikorski differential spaces (`DifferentialSpace`)**: real-valued smooth structure functions closed under composition with `C^∞` maps `(Fin k → ℝ) → ℝ` and locality in the induced initial `I`-topology (`iTopology`), `ℝ`-subalgebra `funcsSubalgebra`, complete lattice structure, generating/induced/coinduced structures, smooth regularity of `iTopology`, `DiffSmoothMap`, and `DiffEquiv`.
2. **Smooth manifolds (`manifoldDifferentialSpace`)**: agreement of `iTopology` with the manifold topology on finite-dimensional Hausdorff smooth manifolds and full faithfulness `DiffSmooth f ↔ ContMDiff 𝓘(ℝ, E) 𝓘(ℝ, F) ∞ f` via smooth bump functions.
3. **Category `Dfrn`**: `Category`, `ConcreteCategory`, completeness (`HasLimits`), cocompleteness (`HasColimits`), and preservation of limits and colimits by `forget Dfrn`.
4. **Adjunction `Φ ⊣ Π` and `I`-topology**: `toDifferentialSpace` (`Φ`), `toDiffeologicalSpace` (`Π`), `dflgToDfrn ⊣ dfrnToDflg`, `dflgITopology`, `dTopology_le_dflgITopology`, and smooth regularity of `dflgITopology`.
5. **Reflexivity and Frölicher spaces**: `IsReflexiveDiffeology`, `IsReflexiveDifferentialSpace`, idempotence (`ΠΦΠ = Π`, `ΦΠΦ = Φ`), full subcategories `DflgRefl ≌ DfrnRefl`, `FrolicherSpace`, `Frol`, and the fully faithful embedding `frolToDfrnRefl : Frol ⥤ DfrnRefl`.
6. **Permanence and separation witnesses**: reflexivity of finite-dimensional Hausdorff smooth manifolds, finite-dimensional normed spaces (`ℝ`, `𝔼ⁿ`), induced families, subspaces, products, and limits in `Dflg`; reflexivity of coinduced families and colimits in `Dfrn`; non-reflexivity of irrational diffeological tori `DiffeologicalTorus α` and `continuousDifferentialSpace` on `ℝ`.

**Main declarations**

- `Diffeology.DifferentialSpace`, `Diffeology.IsDFunc`, `Diffeology.iTopology`, `Diffeology.DifferentialSpace.funcsSubalgebra`, `Diffeology.exists_isDFunc_bump_of_isOpen_iTopology`, `Diffeology.DifferentialSpace.generateFrom`, `Diffeology.inducedDifferentialSpace`, `Diffeology.coinducedDifferentialSpace`, `Diffeology.DiffSmooth`, `Diffeology.DiffSmoothMap`, `Diffeology.DiffEquiv`.
- `Diffeology.manifoldDifferentialSpace`, `Diffeology.iTopology_manifoldDifferentialSpace`, `Diffeology.diffSmooth_manifoldDifferentialSpace_iff`.
- `Diffeology.Dfrn`, `Diffeology.Dfrn.instHasLimits`, `Diffeology.Dfrn.instHasColimits`.
- `Diffeology.toDifferentialSpace`, `Diffeology.toDiffeologicalSpace`, `Diffeology.dflgToDfrn`, `Diffeology.dfrnToDflg`, `Diffeology.dflgDfrnAdjunction`, `Diffeology.dflgITopology`, `Diffeology.dTopology_le_dflgITopology`, `Diffeology.exists_dSmooth_bump_of_isOpen_dflgITopology`.
- `Diffeology.IsReflexiveDiffeology`, `Diffeology.IsReflexiveDifferentialSpace`, `Diffeology.isReflexiveDiffeology_toDiffeologicalSpace`, `Diffeology.isReflexiveDifferentialSpace_toDifferentialSpace`, `Diffeology.DflgRefl`, `Diffeology.DfrnRefl`, `Diffeology.dflgReflEquivDfrnRefl`, `Diffeology.FrolicherSpace`, `Diffeology.Frol`, `Diffeology.frolToDfrnRefl`.
- `Diffeology.isReflexiveDiffeology_manifold`, `Diffeology.isReflexiveDiffeology_normedSpace`, `Diffeology.isReflexiveDiffeology_subtype`, `Diffeology.isReflexiveDiffeology_pi`, `Diffeology.isReflexiveDiffeology_prod`, `Diffeology.isReflexiveDiffeology_limit`, `Diffeology.isReflexiveDifferentialSpace_colimit`, `Diffeology.not_isReflexiveDiffeology_diffeologicalTorus`, `Diffeology.not_isReflexiveDifferentialSpace_continuousDifferentialSpace`.

**Sources**: [Sikorski 1971](https://doi.org/10.4064/cm-24-1-45-79), *Differential modules*; [Stacey 2011](https://doi.org/10.70930/tac/wyn9kucs), *Comparative Smootheology*; [Baez & Hoffnung 2011](https://doi.org/10.1090/s0002-9947-2011-05107-x), *Convenient categories of smooth spaces*; [Frölicher & Kriegl 1988](https://openalex.org/W2296333763), *Linear Spaces and Differentiation Theory*; [Kriegl & Michor 1997](https://doi.org/10.1090/surv/053), *The Convenient Setting of Global Analysis*; [Iglesias-Zemmour 2013](https://doi.org/10.1090/surv/185), *Diffeology*


### Generated Diffeological Vector Spaces, Smooth Direct Sums, and Characteristic Subspaces

`PaperLib.Geometry.Diffeology.DirectSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeology/DirectSum.lean) · 50 public theorems · 13 definitions · 1,419 lines

Diffeologies on real vector spaces generated by plot families, smooth direct sum decompositions, the diffeological dual and maximal isotropic subspace, characteristic subspaces, and finite- dimensional splitting theorems:

1. **Vector space diffeology generated by plots**: `dvsGenerateFrom V g` as the infimum of all diffeological vector space diffeologies containing `g`, its universal property, equality with `fineDiffeology V` when `g = ∅`, linear smoothness criterion (`dSmooth_dvsGenerateFrom_iff`), surjective linear pushforwards (`coinducedDiffeology_surjective_dvsGenerateFrom`), and local finite-sum plot characterizations (`isPlot_dvsGenerateFrom_iff`, `isPlot_dvsGenerateFrom_normedSpace_iff`).
2. **Smooth direct sums and decomposability**: `IsSmoothDirectSum`, equivalence with bundled smooth linear equivalences `DSmoothLinearEquiv (V₁ × V₂) V`, fineness transfer, smooth complementation (`IsSmoothComplemented`), decomposability (`IsDecomposableDVS`), and obstruction to kernel-range splittings on indecomposable spaces.
3. **Diffeological dual, maximal isotropic subspace, and characteristic subspaces**: `diffeologicalDualSubspace`, `maximalIsotropicSubspace`, `IsCharacteristicSubspace`, existence of characteristic subspaces in finite dimensions, identification of smooth complements of any characteristic subspace with `maximalIsotropicSubspace` without finite-dimensionality, Pervova's finite-dimensional splitting theorem (`exists_isSmoothDirectSum_maximalIsotropicSubspace`), and existence of both smooth and non-smooth nontrivial decompositions when both the dimension and codimension of `maximalIsotropicSubspace V` are positive.
4. **Non-vacuity and separation witnesses**: explicit witnesses on `ℝ` and `ℝ × ℝ` separating `fineDiffeology`, `dvsGenerateFrom`, and `⊤`, and exhibiting non-smooth direct sums with positive dimension and codimension of `maximalIsotropicSubspace`.

**Main declarations**

- `Diffeology.dvsGenerateFrom`, `Diffeology.isDiffeologicalModule_dvsGenerateFrom`, `Diffeology.dvsGenerateFrom_le_iff`, `Diffeology.isPlot_dvsGenerateFrom_of_mem`, `Diffeology.dvsGenerateFrom_empty_eq_fineDiffeology`, `Diffeology.dSmooth_dvsGenerateFrom_iff`, `Diffeology.coinducedDiffeology_surjective_dvsGenerateFrom`, `Diffeology.isPlot_dvsGenerateFrom_iff`, `Diffeology.isPlot_dvsGenerateFrom_normedSpace_iff`.
- `Diffeology.IsSmoothDirectSum`, `Diffeology.isSmoothDirectSum_iff_dSmoothLinearEquiv`, `Diffeology.IsSmoothDirectSum.dSmoothLinearEquiv`, `Diffeology.IsSmoothDirectSum.dDiffeomorph`, `Diffeology.IsSmoothDirectSum.isFine_iff`, `Diffeology.isSmoothDirectSum_of_isFine`, `Diffeology.IsSmoothComplemented`, `Diffeology.IsDecomposableDVS`, `Diffeology.not_exists_dSmoothLinearEquiv_ker_prod_range_of_not_isDecomposable`.
- `Diffeology.diffeologicalDualSubspace`, `Diffeology.maximalIsotropicSubspace`, `Diffeology.IsCharacteristicSubspace`, `Diffeology.exists_isCharacteristicSubspace`, `Diffeology.eq_maximalIsotropicSubspace_of_isCharacteristicSubspace`, `Diffeology.exists_isSmoothDirectSum_maximalIsotropicSubspace`, `Diffeology.exists_nontrivial_isSmoothDirectSum_of_pos_dim_codim`, `Diffeology.exists_nontrivial_not_isSmoothDirectSum_of_pos_dim_codim`.

**Sources**: [Wu 2015](https://doi.org/10.4310/hha.2015.v17.n1.a17), *Homological algebra for diffeological vector spaces*; [Christensen & Wu 2019](https://doi.org/10.2140/pjm.2019.303.73), *Diffeological vector spaces*; [Pervova 2018](https://doi.org/10.13001/1081-3810.3121), *On the Notion of Scalar Product for Finite-dimensional Diffeological Vector Spaces*; [Iglesias-Zemmour 2013](https://doi.org/10.1090/surv/185), *Diffeology*; [Kriegl & Michor 1997](https://doi.org/10.1090/surv/053), *The Convenient Setting of Global Analysis*; [Frölicher & Kriegl 1988](https://openalex.org/W2296333763), *Linear Spaces and Differentiation Theory*


### Exterior Product, Cup Product, and Poincaré Lemma for Diffeological Forms

`PaperLib.Geometry.Diffeology.ExteriorProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeology/ExteriorProduct.lean) · 52 public theorems · 12 definitions · 991 lines

This module develops the graded-commutative exterior algebra of real-valued differential forms on diffeological spaces, the induced cup product on diffeological De Rham cohomology, and the diffeological Poincaré lemma on star-convex open subsets of Euclidean spaces (Iglesias-Zemmour, *Diffeology*, Chapter 6, Articles 6.31–6.38):

1. **Degree transport (`castDeg`)**: canonical $\mathbb{R}$-linear equivalences `DifferentialForm.castDeg` and `DeRhamCohomology.castDeg` transporting forms and cohomology classes across equalities of degrees, compatible with pullback, exterior differentiation, and closed/exact submodules.
2. **Exterior (wedge) product on real diffeological forms**: plotwise wedge product $\wedge : \Omega^r(X) \times \Omega^s(X) \to \Omega^{r+s}(X)$ (`DifferentialForm.wedge`), naturality under pullback, graded Leibniz rule, graded commutativity, associativity, the unit constant $0$-form $1_X$ (`DifferentialForm.one`), and closure properties on closed and exact forms.
3. **Cup product in diffeological De Rham cohomology**: bilinear cup product $\smile : H^r_{\mathrm{dR}}(X) \times H^s_{\mathrm{dR}}(X) \to H^{r+s}_{\mathrm{dR}}(X)$ (`DeRhamCohomology.cup`), contravariant naturality, graded commutativity, associativity, and cohomological unit $1_X \in H^0_{\mathrm{dR}}(X)$.
4. **Poincaré lemma on star-convex open subsets of $\mathbb{R}^n$**: every closed $V$-valued diffeological $(k + 1)$-form on a star-convex open subset $U \subseteq \mathbb{R}^n$ (with the subspace diffeology) into a real Banach space $V$ is exact, yielding vanishing of $H^{k+1}_{\mathrm{dR}}(U; V)$, $H^{k+1}_{\mathrm{dR}}(\mathbb{R}^n; V)$, and $H^{k+1}_{\mathrm{dR}}(\mathbb{R}; V)$, together with explicit non-vacuity witnesses for the wedge and cup products.

**Main declarations**

- `Diffeology.DifferentialForm.castDeg`, `Diffeology.DeRhamCohomology.castDeg`: degree transport equivalences on differential forms and De Rham cohomology.
- `Diffeology.DifferentialForm.wedge`, `Diffeology.DifferentialForm.pullback_wedge`, `Diffeology.DifferentialForm.extDeriv_wedge`, `Diffeology.DifferentialForm.wedge_comm`, `Diffeology.DifferentialForm.wedge_assoc`, `Diffeology.DifferentialForm.one`: exterior product algebra on real diffeological forms.
- `Diffeology.DifferentialForm.wedge_mem_closedForms`, `Diffeology.DifferentialForm.wedge_mem_exactForms_left`, `Diffeology.DifferentialForm.wedge_mem_exactForms_right`: ideal properties of exact forms inside closed forms.
- `Diffeology.DeRhamCohomology.cup`, `Diffeology.DeRhamCohomology.map_cup`, `Diffeology.DeRhamCohomology.cup_comm`, `Diffeology.DeRhamCohomology.cup_assoc`, `Diffeology.DeRhamCohomology.one`: cup product on diffeological De Rham cohomology.
- `Diffeology.DifferentialForm.ofOpenContDiffOn`, `Diffeology.DifferentialForm.mem_exactForms_of_starConvex`, `Diffeology.DeRhamCohomology.subsingleton_of_starConvex`, `Diffeology.DeRhamCohomology.subsingleton_euclidean`, `Diffeology.DeRhamCohomology.subsingleton_real`: Poincaré lemma on star-convex open sets and Euclidean spaces.
- `Diffeology.DifferentialForm.wedge_coord_ne_zero_fin_two`, `Diffeology.DeRhamCohomology.cup_one_one_ne_zero_real`: non-vacuity witnesses.

**Sources**: [Iglesias-Zemmour 2013](https://doi.org/10.1090/surv/185), *Diffeology*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Frölicher Spaces, Equivalence with Reflexive Spaces, and Wire Diffeology Invariance

`PaperLib.Geometry.Diffeology.Frolicher` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeology/Frolicher.lean) · 20 public theorems · 12 definitions · 452 lines

This module completes the equivalence between Frölicher spaces and reflexive diffeological and Sikorski differential spaces using Boman's theorem (`ContDiff.contDiff_iff_comp_contDiff_curve`), and establishes the topological, differential, and non-reflexivity properties of the wire diffeology on Euclidean spaces using the curve-determined `D`-topology characterization (`ContDiff.isOpen_dTopology_iff_forall_onePlot`):

1. **Frölicher structures from reflexive differential spaces**: `FrolicherSpace.ofDifferentialSpace` equips any reflexive differential space with a canonical Frölicher space structure whose smooth curves are maps `c : ℝ → X` with `f ∘ c` smooth for all structure functions `f`, giving the curve-only characterization `isReflexiveDifferentialSpace_iff_forall_curve`, the Frölicher plot characterization `isPlot_frolicherToDiffeologicalSpace_iff`, and the Frölicher reflection `FrolicherSpace.ofDiffeologicalSpace` of any diffeological space.
2. **Categorical equivalences and reflective/coreflective adjunctions**: `dfrnReflToFrol : DfrnRefl ⥤ Frol` provides the explicit quasi-inverse to `frolToDfrnRefl`, yielding full categorical equivalences `frolEquivDfrnRefl : Frol ≌ DfrnRefl` and `frolEquivDflgRefl : Frol ≌ DflgRefl`, together with the reflective adjunction `dflgFrolAdjunction : dflgToFrol ⊣ frolToDflg` and the coreflective adjunction `frolDfrnAdjunction : frolToDfrn ⊣ dfrnToFrol`.
3. **Wire diffeology invariance and non-reflexivity**: the `1`-plots of `wireDiffeology n` coincide with the smooth curves `𝔼¹ → 𝔼ⁿ` (`isPlot_wireDiffeology_one_iff`), so `wireDiffeology n` induces the standard Euclidean topology as both its `D`-topology (`dTopology_wireDiffeology_eq`) and its `I`-topology (`dflgITopology_wireDiffeology_eq`), and has the exact same associated Sikorski differential space (`toDifferentialSpace_wireDiffeology_eq`) and Frölicher reflection (`ofDiffeologicalSpace_wireDiffeology_eq`) as `𝔼ⁿ`. Consequently, `wireDiffeology n` fails to be reflexive for every `2 ≤ n` (`not_isReflexiveDiffeology_wireDiffeology`), sharply contrasting with `n ≤ 1` (`isReflexiveDiffeology_wireDiffeology_of_le_one`).

**Main declarations**

- `Diffeology.FrolicherSpace.ofDifferentialSpace`, `Diffeology.isFrolFunc_ofDifferentialSpace_iff`, `Diffeology.isFrolCurve_ofDifferentialSpace_iff`, `Diffeology.toDifferentialSpace_ofDifferentialSpace`, `Diffeology.ofDifferentialSpace_toDifferentialSpace`, `Diffeology.isReflexiveDifferentialSpace_iff_forall_curve`, `Diffeology.FrolicherSpace.toDiffeologicalSpace`, `Diffeology.isPlot_frolicherToDiffeologicalSpace_iff`, `Diffeology.FrolicherSpace.ofDiffeologicalSpace`.
- `Diffeology.dfrnReflToFrol`, `Diffeology.frolEquivDfrnRefl`, `Diffeology.frolEquivDflgRefl`, `Diffeology.frolToDfrnRefl_isEquivalence`, `Diffeology.frolToDflg`, `Diffeology.dflgToFrol`, `Diffeology.dflgFrolAdjunction`, `Diffeology.frolToDfrn`, `Diffeology.dfrnToFrol`, `Diffeology.frolDfrnAdjunction`.
- `Diffeology.isPlot_wireDiffeology_one_iff`, `Diffeology.dTopology_wireDiffeology_eq`, `Diffeology.dSmooth_wireDiffeology_real_iff`, `Diffeology.toDifferentialSpace_wireDiffeology_eq`, `Diffeology.dflgITopology_wireDiffeology_eq`, `Diffeology.toDiffeologicalSpace_toDifferentialSpace_wireDiffeology_eq`, `Diffeology.not_isReflexiveDiffeology_wireDiffeology`, `Diffeology.isReflexiveDiffeology_wireDiffeology_of_le_one`, `Diffeology.not_isReflexiveDiffeology_wireDiffeology_two`, `Diffeology.ofDiffeologicalSpace_wireDiffeology_eq`.

**Sources**: [Stacey 2011](https://doi.org/10.70930/tac/wyn9kucs), *Comparative Smootheology*; [Baez & Hoffnung 2011](https://doi.org/10.1090/s0002-9947-2011-05107-x), *Convenient categories of smooth spaces*; [Frölicher & Kriegl 1988](https://openalex.org/W2296333763), *Linear Spaces and Differentiation Theory*; [Kriegl & Michor 1997](https://doi.org/10.1090/surv/053), *The Convenient Setting of Global Analysis*; [Iglesias-Zemmour 2013](https://doi.org/10.1090/surv/185), *Diffeology*


### Functional Diffeology, Cartesian Closedness, and Smooth Homotopy

`PaperLib.Geometry.Diffeology.FunctionSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeology/FunctionSpace.lean) · 68 public theorems · 22 definitions · 716 lines

This module equips spaces of bundled smooth maps `Diffeology.DSmoothMap X Y` with the functional diffeology, establishes Cartesian closedness of diffeological spaces via the exponential law `DSmoothMap (X × Y) Z ≃ᵈ DSmoothMap X (DSmoothMap Y Z)`, and develops smooth paths and smooth homotopy as an equivalence relation compatible with composition.

**Main declarations**

- `Diffeology.DSmoothMap.instDiffeologicalSpace`: functional diffeology on `DSmoothMap X Y`, characterized by `Diffeology.DSmoothMap.isPlot_iff` and `Diffeology.DSmoothMap.isPlot_iff_comp`.
- `Diffeology.dSmooth_eval_prod`, `Diffeology.DSmoothMap.evalProd`, `Diffeology.DSmoothMap.evalAt`: smoothness and bundled forms of joint and pointwise evaluation.
- `Diffeology.dSmooth_comp_prod`, `Diffeology.DSmoothMap.compProd`, `Diffeology.DSmoothMap.postcomp`, `Diffeology.DSmoothMap.precomp`: smoothness of composition.
- `Diffeology.dSmooth_constMap`, `Diffeology.DSmoothMap.constMap`, `Diffeology.DSmoothMap.isInduction_const`: smoothness and induction property of constant maps.
- `Diffeology.DSmoothMap.slice`, `Diffeology.DSmoothMap.curry`, `Diffeology.DSmoothMap.uncurry`, `Diffeology.DSmoothMap.curryDDiffeomorph`, `Diffeology.DDiffeomorph.arrowCongr`: exponential law and congruence diffeomorphisms on mapping spaces.
- `Diffeology.DSmoothPath`, `Diffeology.DSmoothHomotopy`, `Diffeology.DSmoothHomotopic`, `Diffeology.dSmoothHomotopic_iff_exists_path`, `Diffeology.dSmoothHomotopicSetoid`: smooth paths, smooth homotopies, path-space characterization, equivalence relation, and separating witnesses.

**Sources**: [Iglesias-Zemmour 2013](https://doi.org/10.1090/surv/185), *Diffeology*; [Baez & Hoffnung 2011](https://doi.org/10.1090/s0002-9947-2011-05107-x), *Convenient categories of smooth spaces*; [Christensen, Sinnamon & Wu 2014](https://doi.org/10.2140/pjm.2014.272.87), *The D-topology for diffeological spaces*; [Kriegl & Michor 1997](https://doi.org/10.1090/surv/053), *The Convenient Setting of Global Analysis*


### Galois Covers as Diffeological Principal Bundles

`PaperLib.Geometry.Diffeology.GaloisPrincipalBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeology/GaloisPrincipalBundle.lean) · 13 public theorems · 6 definitions · 671 lines

This module bridges regular connected covering spaces (`AlgebraicTopology.GaloisCover`) and diffeological principal bundles (`Diffeology.PrincipalBundle`), proved solely under standard Lean axioms:

1. **Continuous-plot diffeologies (`Diffeology.ContinuousPlots`)**: diffeological spaces whose Cartesian plots are continuous with respect to an ambient topology, including manifold-compatible diffeologies (`TauCeti.manifoldDiffeology`) and discrete diffeologies (`⊥`). Every open set in such a space is `D`-open, and any group with the discrete diffeology `⊥` is a diffeological group.
2. **Covering diffeology (`AlgebraicTopology.GaloisCover.coveringDiffeology`)**: for a Galois cover `C : AlgebraicTopology.GaloisCover L` over a continuous-plot base `L`, the diffeology on `C.Carrier` whose plots are continuous maps lifting plots of `L` along `C.projCarrier`.
3. **Principal bundle structure and Galois extensions**: equipping `C.galoisGroup` with the discrete diffeology `⊥` and right action `MulOpposite.op φ • e = φ⁻¹ • e` turns `C.projCarrier` into a diffeological principal `C.galoisGroup`-bundle `C.toPrincipalBundle`, together with the extension predicate `Diffeology.PrincipalBundle.IsGaloisExtension`.
4. **Concrete witnesses over `ℝ` and `Circle`**: positive and negative witnesses contrasting the trivial Galois cover of `ℝ` and the universal Galois cover of `Circle`.

**Public declarations** (extracted from source; the module docstring lists none)

`ContinuousPlots`, `continuousPlots_iff`, `IsOpen.isOpen_dTopology`, `coveringDiffeology`, `isPlot_coveringDiffeology_iff`, `dSmooth_projCarrier`, `op_smul_carrier`, `toPrincipalBundle`, `toPrincipalBundle_proj`, `toPrincipalBundle_proj_apply`, `IsGaloisExtension`, `isGaloisExtension_def`, `isGaloisExtension_iff`, `toPrincipalBundle_isGaloisExtension`, `realTrivialPrincipalBundle_witness`, `circleUniversalPrincipalBundle_witness`, `not_isGaloisExtension_trivial_of_universal_circle`

**Sources**: [Iglesias-Zemmour 2013](https://doi.org/10.1090/surv/185), *Diffeology*; [Magnot & Watts 2017](https://doi.org/10.1016/j.topol.2017.10.011), *The diffeology of Milnor's classifying space*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


### Diffeological Groupoids, Morphisms, Vertex Groups, and Smooth Manifold Bridges

`PaperLib.Geometry.Diffeology.Groupoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeology/Groupoid.lean) · 27 public theorems · 19 definitions · 721 lines

This module develops the theory of **diffeological groupoids**, their smooth morphisms and natural transformations, vertex diffeological automorphism groups, and the faithful bridge from Lie groupoids to diffeological groupoids, following Iglesias-Zemmour (*Diffeology*, AMS, 2013, §8.3) and Baez--Hoffnung (*Convenient Categories of Smooth Spaces*, 2011):

1. **Diffeological groupoids** (`Diffeology.DiffeologicalGroupoid`): groupoids `X₁ ⇉ X₀` over diffeological spaces `X₀` and `X₁` with smooth source `src`, target `tgt`, unit `unit`, inversion `inv`, and partial multiplication `mul` smooth on the composable subspace `{q : X₁ × X₁ // src q.1 = tgt q.2}` with its induced subspace diffeology.
2. **Derived groupoid laws, self-diffeomorphism of inversion, and vertex diffeological groups**: derived cancellation and inversion laws (`mul_left_cancel`, `mul_right_cancel`, `inv_inv`, `inv_unit`, `inv_mul`), the involutive arrow diffeomorphism `invDDiffeomorph : X₁ ≃ᵈ X₁`, `toCategoryGroupoid : CategoryTheory.Groupoid X₀`, and vertex automorphism groups `AutGroup x` equipped with `Group` and `IsDiffeologicalGroup` instances under the subspace diffeology.
3. **Smooth morphisms and smooth natural transformations** (`DiffeologicalGroupoid.Morphism`, `DiffeologicalGroupoid.SmoothNatTrans`): smooth functors, derived inversion preservation (`map_inv`), identity and associative composition, and smooth natural transformations with vertical groupoid laws (`vcomp`, `inv`, `toHomGroupoid`).
4. **Canonical constructors, manifold bridge, and irrational-torus witness**: discrete (`discrete`), pair (`pair`), one-object group and additive-group diffeological groupoids (`ofDiffeologicalGroup`, `ofDiffeologicalAddGroup`), the bridge `ofLieGroupoid` and `Morphism.ofLieGroupoid` from boundaryless smooth `LieGroupoid`s with compatible diffeologies, and a nontrivial non-discrete, non-coarse diffeological groupoid witness on the irrational torus `DiffeologicalTorus √2` whose arrow `D`-topology is indiscrete (`dTopology = ⊤`).

**Main declarations**

- `Diffeology.DiffeologicalGroupoid`, `Diffeology.DiffeologicalGroupoid.ComposableSubtype`, `Diffeology.DiffeologicalGroupoid.dSmooth_mul_comp`, `Diffeology.DiffeologicalGroupoid.invDDiffeomorph`, `Diffeology.DiffeologicalGroupoid.toCategoryGroupoid`, `Diffeology.DiffeologicalGroupoid.AutGroup`, `Diffeology.DiffeologicalGroupoid.instGroupAutGroup`, `Diffeology.DiffeologicalGroupoid.instIsDiffeologicalGroupAutGroup`.
- `Diffeology.DiffeologicalGroupoid.Morphism`, `Diffeology.DiffeologicalGroupoid.Morphism.id`, `Diffeology.DiffeologicalGroupoid.Morphism.comp`, `Diffeology.DiffeologicalGroupoid.Morphism.map_inv`, `Diffeology.DiffeologicalGroupoid.SmoothNatTrans`, `Diffeology.DiffeologicalGroupoid.toHomGroupoid`.
- `Diffeology.DiffeologicalGroupoid.discrete`, `Diffeology.DiffeologicalGroupoid.pair`, `Diffeology.DiffeologicalGroupoid.ofDiffeologicalGroup`, `Diffeology.DiffeologicalGroupoid.ofDiffeologicalAddGroup`, `Diffeology.DiffeologicalGroupoid.ofLieGroupoid`, `Diffeology.DiffeologicalGroupoid.Morphism.ofLieGroupoid`, `Diffeology.DiffeologicalGroupoid.exists_irrationalTorus_groupoid_witness`.

**Sources**: [Iglesias-Zemmour 2013](https://doi.org/10.1090/surv/185), *Diffeology*; [Kriegl & Michor 1997](https://doi.org/10.1090/surv/053), *The Convenient Setting of Global Analysis*


### The Site `Cart`, Plot Categories `PlotCat X`, and Smooth Direct Sum Characterizations

`PaperLib.Geometry.Diffeology.PlotCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeology/PlotCategory.lean) · 43 public theorems · 33 definitions · 961 lines

Flags: 1 formalization caveat

Formalizes the site `Cart` of open subsets of Euclidean spaces, the plot category `PlotCat X`, the equalizer plot category `EqualizerPlotCat V V₁ V₂`, and the Remark 3.5 smooth direct sum characterization:

1. **The site `Cart`**: small concrete category of `(dim : ℕ, opens : Opens 𝔼^{dim})` with `DSmoothMap` morphisms, equivalent to `ContDiffOn ℝ ∞` (`Cart.homEquivContDiffOn`).
2. **The category `PlotCat X`**: concrete category of open-domain plots `(dom, map)` with `plotDomainFunctor X : PlotCat X ⥤ Cart` and postcomposition `PlotCat.postcomp`.
3. **The equalizer plot category `EqualizerPlotCat V V₁ V₂`**: compatible plot pairs into `V₁, V₂ ≤ V`, proved to be the equalizer (`isLimitEqualizerFork`, `isoEqualizer`) and pullback (`isPullback`, `isoPullback`) over `Cart` in `Cat`.
4. **Smooth direct sum equivalence (`addPlotFunctor_isCatIso_iff`)**: `addPlotFunctor V V₁ V₂` is an isomorphism of categories iff `V₁, V₂` are complementary with smooth projections, iff addition induces a `DSmoothLinearEquiv (V₁ × V₂) V`, holding automatically on fine spaces.
5. **Nontrivial witnesses**: splitting on `ℝ × ℝ`, non-splitting diffeology on `ℝ × ℝ` whose coordinate subspaces are linearly diffeomorphic to `ℝ`, and `PlotCat (ℝ ⊕ ℝ)`.

**Main declarations**

- `Diffeology.Cart`, `Diffeology.Cart.Hom`, `Diffeology.Cart.dSmooth_iff_contDiffOn`, `Diffeology.Cart.homEquivContDiffOn`, `Diffeology.PlotCat`, `Diffeology.PlotCat.Hom`, `Diffeology.plotDomainFunctor`, `Diffeology.PlotCat.postcomp`.
- `Diffeology.EqualizerPlotCat`, `Diffeology.EqualizerPlotCat.Hom`, `Diffeology.EqualizerPlotCat.equalizerFork`, `Diffeology.EqualizerPlotCat.isLimitEqualizerFork`, `Diffeology.EqualizerPlotCat.isPullback`, `Diffeology.EqualizerPlotCat.isoEqualizer`, `Diffeology.EqualizerPlotCat.isoPullback`.
- `Diffeology.addPlotFunctor`, `Diffeology.dSmoothLinearEquivOfIsCompl`, `Diffeology.addPlotFunctor_isCatIso_iff`, `Diffeology.addPlotFunctor_isCatIso_iff_dSmoothLinearEquiv`, `Diffeology.addPlotFunctor_isCatIso_of_isFine`.
- `Diffeology.exists_isCatIso_addPlotFunctor_prod_real`, `Diffeology.exists_nonSplitting_diffeology_prod_real`, `Diffeology.plotCat_sum_factorization`, `Diffeology.isEmpty_hom_plotCat_sum_inl_inr`.

**Sources**: [Iglesias-Zemmour 2013](https://doi.org/10.1090/surv/185), *Diffeology*; [Baez & Hoffnung 2011](https://doi.org/10.1090/s0002-9947-2011-05107-x), *Convenient categories of smooth spaces*; [Christensen & Wu 2019](https://doi.org/10.2140/pjm.2019.303.73), *Diffeological vector spaces*; [Kriegl & Michor 1997](https://doi.org/10.1090/surv/053), *The Convenient Setting of Global Analysis*


### Diffeological Principal Bundles, Associated Bundles, Atiyah Groupoids, and 1-Cocycles

`PaperLib.Geometry.Diffeology.PrincipalBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeology/PrincipalBundle.lean) · 122 public theorems · 55 definitions · 1,454 lines

Flags: 4 formalization caveats

Reusable theory of **diffeological principal bundles** over arbitrary diffeological spaces and diffeological groups, proved under standard Lean axioms: local trivializations and principal bundles (`PrincipalLocalTriv`, `PrincipalBundle`), fiberwise division and subduction projection, morphisms, equivalences, isomorphism classes, trivial bundles (`TrivialPrincipalTotal`, `trivial`), quotient bundles and extensions (`QuotientTotal`, `quotient`, `IsExtension`), associated bundles, pushforward, inner group bundles, Atiyah groupoids (`atiyahGroupoid`), smooth 1-cocycles (`DSmoothGroupCocycle`, `cocycleOfTriv`), and concrete witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`PrincipalLocalTriv`, `proj_equiv_symm`, `equiv_symm_smul`, `sectionAt`, `sectionAt_def`, `sectionAt_apply`, `proj_sectionAt`, `dSmooth_sectionAt`, `sectionAt_mem_preimage`, `PrincipalBundle`, `surjective_proj`, `smul_eq_smul_iff`, `existsUnique_smul_eq`, `division`, `division_def`, `smul_division`, `eq_division_iff`, `division_self`, `division_smul_right`, `division_smul_left`, `division_mul_division`, `inv_division`, `dSmooth_division`, `isSubduction_proj`, `Morphism`, `ext`, `dSmooth_base`, `id`, `id_apply`, `comp`, `comp_apply`, `Equiv`, `ext`, `refl`, `refl_apply`, `symm`, `symm_apply`, `trans`, `trans_apply`, `toMorphism` …

**Sources**: [Iglesias-Zemmour 2013](https://doi.org/10.1090/surv/185), *Diffeology*; [Magnot & Watts 2017](https://doi.org/10.1016/j.topol.2017.10.011), *The diffeology of Milnor's classifying space*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Complex Sikorski Functions, Coset Quotient Groupoids, and Quasi-Lie Groupoids

`PaperLib.Geometry.Diffeology.QuasiLieGroupoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeology/QuasiLieGroupoid.lean) · 49 public theorems · 18 definitions · 909 lines

This module extends `PaperLib.Geometry.Diffeology.DifferentialSpace` with the complex-valued structure algebra $C^\infty(X, \mathbb{C})$, product Sikorski differential spaces, smooth submersions between differential spaces, conjugation-invariant coset quotient groupoids $\Gamma / S \rightrightarrows S$, and quasi-Lie groupoids $G \rightrightarrows G_0$:

1. **Product differential spaces and complex structure functions**:
- `Diffeology.prodDifferentialSpace`: initial product differential structure on $X \times Y$ characterized by `DiffSmooth h ↔ DiffSmooth (Prod.fst ∘ h) ∧ DiffSmooth (Prod.snd ∘ h)`.
- `Diffeology.IsComplexDFunc`: complex-valued smooth functions $f : X \to \mathbb{C}$, closed under addition, multiplication, conjugation, composition with $C^\infty$ maps $(\mathrm{Fin}\, k \to \mathbb{C}) \to \mathbb{C}$, and `iTopology` locality.
2. **Smooth submersions on differential spaces (`Diffeology.IsDiffSubmersion`)**:
- Maps $f : X \to Y$ locally equivalent via a `DiffEquiv` over `iTopology`-open neighborhoods to a Cartesian projection $Y \times (\mathrm{Fin}\, n \to \mathbb{R}) \to Y$, closed under precomposition with diffeomorphisms.
3. **Coset quotient groupoids (`Diffeology.CosetQuotientArrow`)**:
- For a group $\Gamma$ and a conjugation-invariant family $S$ of subgroups of $\Gamma$, the arrows $A = \gamma H \eta \subseteq \Gamma$ ($H \in S$) form a groupoid over $S$ with source $A^{-1} A \in S$, target $A A^{-1} \in S$, unit $H \mapsto H$, inverse $A \mapsto A^{-1}$, and partial product $(B, A) \mapsto B A$ when $B^{-1} B = A A^{-1}$.
4. **Quasi-Lie groupoids (`Diffeology.QuasiLieGroupoid`)**:
- Groupoids $G \rightrightarrows G_0$ over Sikorski differential spaces whose structure maps are smooth and whose source map $s : G \to G_0$ is a smooth submersion, proving that $\iota$ is a `DiffEquiv`, $u$ is an injective smooth section, $r = s \circ \iota$ is a smooth submersion, and every group / pair differential space forms a quasi-Lie groupoid.

**Main declarations**

- `Diffeology.prodDifferentialSpace`, `Diffeology.IsComplexDFunc`, `Diffeology.DifferentialSpace.complexFuncsSubalgebra`, `Diffeology.IsComplexDFunc.comp_contDiff_complex`, `Diffeology.IsComplexDFunc.of_locally`.
- `Diffeology.IsLocalDiffEquivOn`, `Diffeology.IsDiffSubmersion`.
- `Diffeology.IsConjInvariantSubgroupFamily`, `Diffeology.CosetQuotientArrow`, `Diffeology.CosetQuotientArrow.src`, `Diffeology.CosetQuotientArrow.tgt`, `Diffeology.CosetQuotientArrow.unit`, `Diffeology.CosetQuotientArrow.inv`, `Diffeology.CosetQuotientArrow.mul`, `Diffeology.CosetQuotientArrow.toCategoryGroupoid`.
- `Diffeology.QuasiLieGroupoid`, `Diffeology.QuasiLieGroupoid.invDiffEquiv`, `Diffeology.QuasiLieGroupoid.isDiffSubmersion_tgt`, `Diffeology.QuasiLieGroupoid.trivial`, `Diffeology.QuasiLieGroupoid.euclideanPair`.

**Sources**: [Sikorski 1971](https://doi.org/10.4064/cm-24-1-45-79), *Differential modules*; [Iglesias-Zemmour 2013](https://doi.org/10.1090/surv/185), *Diffeology*; [Kriegl & Michor 1997](https://doi.org/10.1090/surv/053), *The Convenient Setting of Global Analysis*


### Diffeological Vector Spaces, the Category `DVect`, and Fine Diffeologies

`PaperLib.Geometry.Diffeology.VectorSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Diffeology/VectorSpace.lean) · 78 public theorems · 35 definitions · 1,056 lines

Functional, categorical, and fine-diffeology theory of real diffeological vector spaces:

1. Closure of `IsDiffeologicalModule` under `⊤`, `sInf`, `iInf`, and linear-map pullbacks.
2. Bundled smooth linear maps `DSmoothLinearMap V W` (`L^∞(V, W)`) with subdiffeology from `DSmoothMap V W`, `IsDiffeologicalModule ℝ`, smooth evaluation, and `DSmoothLinearEquiv V W`.
3. `fineDiffeology V`, `IsFineDiffeologicalVectorSpace`, local finite-dimensional plot characterization, identification with `NormedSpace.toDiffeology` in finite dimensions, permanence under equivalences, submodules, quotients, binary and finite products, and witnesses.
4. Category `DVect.{u}`, forgetful functors to `Dflg` and `ModuleCat ℝ`, limits/colimits, and adjunctions `freeDVectFunctor ⊣ forgetToDflg` and `fine ⊣ forgetToModuleCat ⊣ coarse`.

**Main declarations**

- Lattice closure: `isDiffeologicalModule_top`, `isDiffeologicalModule_sInf`, `isDiffeologicalModule_iInf`, `isDiffeologicalModule_induced_linearMap`.
- Smooth linear maps: `DSmoothLinearMap`, `DSmoothLinearMap.instDiffeologicalSpace`, `DSmoothLinearMap.instIsDiffeologicalModule`, `dSmooth_eval_dSmoothLinearMap`, `DSmoothLinearEquiv`.
- Fine diffeology: `fineDiffeology`, `instIsDiffeologicalModuleFine`, `fineDiffeology_le`, `dSmooth_linearMap_of_fine`, `IsFineDiffeologicalVectorSpace`, `isPlot_fineDiffeology_iff`, `fineDiffeology_eq_standard_of_finiteDimensional`, `isFine_submodule`, `isFine_quotient`, `isFine_prod`, `isFine_pi`, `isFineDiffeologicalVectorSpace_real`, `not_isFineDiffeologicalVectorSpace_top_real`.
- Category `DVect`: `DVect`, `DVect.forgetToDflg`, `DVect.forgetToModuleCat`, `DVect.instHasLimits`, `DVect.instHasColimits`, `freeDVectFunctor`, `freeDVectAdjunction`, `fineDVectFunctor`, `fineDVectAdjunction`, `coarseDVectFunctor`, `coarseDVectAdjunction`.

**Sources**: [Wu 2015](https://doi.org/10.4310/hha.2015.v17.n1.a17), *Homological algebra for diffeological vector spaces*; [Iglesias-Zemmour 2013](https://doi.org/10.1090/surv/185), *Diffeology*; [Kriegl & Michor 1997](https://doi.org/10.1090/surv/053), *The Convenient Setting of Global Analysis*; [Frölicher & Kriegl 1988](https://openalex.org/W2296333763), *Linear Spaces and Differentiation Theory*


