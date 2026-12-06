# DG Nerve

Area `PaperLib.AlgebraicTopology.DGNerve` of DeepMind's PaperLib: 13 modules, 307 public theorems, 171 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `HomotopyInvariance` | 12 | Dold–Kan Homotopy Invariance, Trivial Fibrations, and Quasi-Isomorphism Reflection |
| `HomotopyLimits` | 4 | Quasi-Equivalence Invariance for Homotopy Pullbacks of DG Categories |
| `HomotopyPullback` | 40 | Mapping-Cocone Homotopy Pullbacks and Path Objects for Differential Graded Categories |
| `Limits` | 48 | Finite Limit Preservation and the Strict Segal Characterization for the Differential Graded Nerve |
| `NaturalTransformation/Cylinder` | 21 | Twisted Simplices, Evaluation Pairing, and Cylinder Homotopies on the DG Nerve |
| `NaturalTransformation/Equivalence` | 26 | Natural Isomorphisms and Equivalence Preservation on `dgNerve` |
| `NaturalTransformation/TwoHom` | 10 | Bicategorical 2-Morphisms in `SSet.QCat` and Homotopy-Category Compatibility |
| `Opposite` | 59 | Opposite Duality, Sharp Initiality, and Zero-Object Rigidity for the Differential Graded Nerve |
| `PrismHomotopy/HomotopyEquiv` | 13 | Dold–Kan Homotopies, Universe-Lift Homotopy Invariance, and Weak Equivalences |
| `PrismHomotopy/Naturality` | 27 | Functoriality of Normalized Simplex Chain Maps and Mapping-Space Naturality |
| `PrismHomotopy/Prism` | 5 | Explicit Simplicial Prism Homotopies on Normalized Simplex Chain Maps |
| `QuasiEquivalence` | 36 | Connective Quasi-Isomorphism Criterion and Quasi-Equivalences of Differential Graded Nerves |
| `TabuadaFibration` | 6 | Tabuada Fibrations and Strict-to-Homotopy Pullback Comparison for DG Categories |

### Dold–Kan Homotopy Invariance, Trivial Fibrations, and Quasi-Isomorphism Reflection

`PaperLib.AlgebraicTopology.DGNerve.HomotopyInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DGNerve/HomotopyInvariance.lean) · 12 public theorems · 12 definitions · 976 lines

This module establishes the homological and simplicial-module core characterizing connective quasi-isomorphisms and simplicial homotopy equivalences on Dold–Kan spaces over an arbitrary ring `R`:

1. **Good-truncation quasi-isomorphism criterion (`CochainComplex`)**: a morphism `φ : K ⟶ L` in `CochainComplex (ModuleCat R) ℤ` induces a quasi-isomorphism on good homological truncations `HomologicalComplex.truncLE'Map φ ComplexShape.embeddingDownNat` in `ChainComplex (ModuleCat R) ℕ` if and only if `HomologicalComplex.homologyMap φ d` is an isomorphism in every nonpositive cohomological degree `d ≤ 0` (`CochainComplex.quasiIso_truncLE'Map_embeddingDownNat_iff`).
2. **Degreewise surjective projective resolutions and `K`-projective lifting (`ChainComplex`)**: every chain complex `A : ChainComplex (ModuleCat R) ℕ` admits an inductively constructed chain complex `P` of projective `R`-modules together with a degreewise surjective quasi-isomorphism `α : P ⟶ A` (`ChainComplex.exists_projective_surjective_quasiIso`), and any quasi-isomorphism `φ : A ⟶ B` lifts across such resolutions to a chain homotopy equivalence `f : P ⟶ Q` with `f ≫ α_B` chain homotopic to `α_A ≫ φ` (`ChainComplex.exists_projective_homotopyEquiv_of_quasiIso`).
3. **Trivial Kan fibration and Dold shrinking of `Γ(α)` (`ChainComplex`)**: for every degreewise surjective quasi-isomorphism `α : P ⟶ A` in `ChainComplex (ModuleCat R) ℕ`, the underlying simplicial map of `Idempotents.DoldKan.Γ.map α` has the right lifting property with respect to all monomorphisms of simplicial sets (`ChainComplex.rlp_monomorphisms_doldKanΓ_of_surjective_quasiIso`), and therefore admits a section that is a simplicial homotopy inverse (`ChainComplex.exists_homotopy_inverse_doldKanΓ_of_surjective_quasiIso`).
4. **Pointed homotopy invariance on simplicial modules and quasi-isomorphism reflection**: a free simplicial homotopy into a simplicial `R`-module between maps sending a base vertex `x₀` to `0` induces equal maps on positive combinatorial homotopy groups `SSet.KanComplex.π (n + 1)` (`CategoryTheory.SimplicialObject.kanComplex_π_map_eq_of_homotopy`); together with `SSet.KanComplex.π.equivPiZero`, a chain map `f : A ⟶ B` whose Dold–Kan image admits a simplicial homotopy inverse is a quasi-isomorphism (`ChainComplex.quasiIso_of_exists_homotopy_inverse_doldKanΓ`).

**Main declarations**

- `CochainComplex.quasiIso_truncLE'Map_embeddingDownNat_iff`: good-truncation quasi-isomorphism characterization in nonpositive cohomological degrees `d ≤ 0`.
- `ChainComplex.exists_projective_surjective_quasiIso`: inductive construction of degreewise surjective projective resolutions in `ChainComplex (ModuleCat R) ℕ`.
- `ChainComplex.exists_projective_homotopyEquiv_of_quasiIso`: lifting of a quasi-isomorphism in `ChainComplex (ModuleCat R) ℕ` to a chain homotopy equivalence between degreewise surjective projective resolutions.
- `SSet.KanComplex.π.equivPiZero`, `SSet.KanComplex.π.equivPiZero_map`: natural bijection between `SSet.KanComplex.π 0 X x₀` and `SSet.π₀ X` for a simplicial set `X` and base vertex `x₀`.
- `ChainComplex.rlp_monomorphisms_doldKanΓ_of_surjective_quasiIso`, `ChainComplex.exists_homotopy_inverse_doldKanΓ_of_surjective_quasiIso`: trivial Kan fibration property and Dold shrinking homotopy inverse for `Γ(α)` of a degreewise surjective quasi-isomorphism.
- `CategoryTheory.SimplicialObject.kanComplex_π_map_eq_of_homotopy`: pointed homotopy invariance on positive homotopy groups for free simplicial homotopies into simplicial modules.
- `ChainComplex.quasiIso_of_exists_homotopy_inverse_doldKanΓ`: converse reflection of simplicial homotopy equivalences on `Γ(f)` to quasi-isomorphisms, accompanied by `[Nontrivial]` witnesses over `ℤ` (`ChainComplex.not_quasiIso_zero_single_int`, `CochainComplex.quasiIso_truncLE'Map_zero_single_pos_int`).

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; Spaltenstein 1988, *Resolutions of unbounded complexes*; [Dold 1958](https://doi.org/10.2307/1970043), *Homology of symmetric products and other functors of complexes*


### Quasi-Equivalence Invariance for Homotopy Pullbacks of DG Categories

`PaperLib.AlgebraicTopology.DGNerve.HomotopyLimits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DGNerve/HomotopyLimits.lean) · 4 public theorems · 14 definitions · 878 lines

Building on `HomotopyPullbackDGObj` and `pathDG` from `PaperLib.AlgebraicTopology.DGNerve.HomotopyPullback`, this module establishes functoriality and quasi-equivalence invariance of mapping-cocone homotopy pullbacks of differential graded categories under standard Lean axioms.

**Main declarations**

- `CategoryTheory.EnrichedFunctor.homotopyPullbackDGMap`, `CategoryTheory.EnrichedFunctor.homotopyPullbackDGMap_obj`, `CategoryTheory.EnrichedFunctor.homotopyPullbackDGMap_obj_fst`, `CategoryTheory.EnrichedFunctor.homotopyPullbackDGMap_obj_snd`, `CategoryTheory.EnrichedFunctor.isQuasiEquivalence_homotopyPullbackDGMap`.

**Sources**: [Tabuada 2005](https://doi.org/10.1016/j.crma.2004.11.007), *Une structure de catégorie de modèles de Quillen sur la catégorie des dg-catégories*; [Toën 2007](https://doi.org/10.1007/s00222-006-0025-y), *The homotopy theory of dg-categories and derived Morita theory*; [Drinfeld 2004](https://doi.org/10.1016/j.jalgebra.2003.05.001), *DG quotients of DG categories*; [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Keller 2006](https://doi.org/10.4171/022-2/8), *On differential graded categories*


### Mapping-Cocone Homotopy Pullbacks and Path Objects for Differential Graded Categories

`PaperLib.AlgebraicTopology.DGNerve.HomotopyPullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DGNerve/HomotopyPullback.lean) · 40 public theorems · 21 definitions · 1,192 lines

This module constructs differential graded homotopy equivalences, mapping-cocone homotopy pullbacks, and canonical path differential graded categories over a commutative ring `R`, proving the differential graded category structure, coordinate projection functors, and quasi-equivalence of the diagonal embedding into the path differential graded category under standard Lean axioms.

**Main declarations**

- `CategoryTheory.EnrichedFunctor.DGHomotopyEquiv`: differential graded homotopy equivalences with `refl`, `symm`, `trans`, `map`, `ofEq`, and `toIso`.
- `CategoryTheory.EnrichedFunctor.HomotopyPullbackDGObj`, `CategoryTheory.EnrichedFunctor.homotopyPullbackDGData`, `CategoryTheory.EnrichedFunctor.instDGCategoryHomotopyPullbackDG`, `CategoryTheory.EnrichedFunctor.homotopyPullbackDG`.
- `CategoryTheory.EnrichedFunctor.homotopyPullbackDGFst`, `CategoryTheory.EnrichedFunctor.homotopyPullbackDGSnd`.
- `CategoryTheory.EnrichedFunctor.pathDG`, `CategoryTheory.EnrichedFunctor.pathDGDiag`, `CategoryTheory.EnrichedFunctor.pathDG_quasiEquiv`.

**Sources**: [Drinfeld 2004](https://doi.org/10.1016/j.jalgebra.2003.05.001), *DG quotients of DG categories*; [Tabuada 2005](https://doi.org/10.1016/j.crma.2004.11.007), *Une structure de catégorie de modèles de Quillen sur la catégorie des dg-catégories*; [Toën 2007](https://doi.org/10.1007/s00222-006-0025-y), *The homotopy theory of dg-categories and derived Morita theory*; [Keller 1994](https://doi.org/10.24033/asens.1689), *Deriving DG categories*; [Keller 2006](https://doi.org/10.4171/022-2/8), *On differential graded categories*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Finite Limit Preservation and the Strict Segal Characterization for the Differential Graded Nerve

`PaperLib.AlgebraicTopology.DGNerve.Limits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DGNerve/Limits.lean) · 48 public theorems · 31 definitions · 1,272 lines

Building on `TauCeti.AlgebraicTopology.DGNerve` and `PaperLib.CategoryTheory.Enriched.EnrichedCatLimits`, this module packages the differential graded nerve as a functor `TauCeti.dgNerveFunctor : TauCeti.DGCat R ⥤ SSet`, proves preservation of initiality, terminal objects, binary Cartesian products, pullbacks, and all finite limits, proves naturality and unconditional `0`- and `1`-dimensional bijectivity of `TauCeti.dgNerve.fromNerve`, and establishes the four-way `TFAE` characterizing strict Segal differential graded nerves.

**Main declarations**

- `SSet.IsDiscrete`: discrete simplicial sets, with equivalences to `constHomEquiv` and `toπ₀`.
- `TauCeti.DGCat`, `TauCeti.dgNerveFunctor`: differential graded categories and `DGCat R ⥤ SSet`.
- `TauCeti.dgNerve.nonempty_isInitial_iff_isEmpty`, `TauCeti.dgNerve.isTerminalOfUnique`, `TauCeti.dgNerveTerminalIsoUnit`, `TauCeti.dgNerveTerminalIsoStdSimplex₀`: initial and terminal.
- `TauCeti.DGNerve.Simplex.prodEquiv`, `TauCeti.dgNerveProdIso`, `TauCeti.dgNerve.isPullback_pullbackVCat`, `TauCeti.instPreservesFiniteLimitsDgNerveFunctor`: binary products, pullbacks, and `PreservesFiniteLimits` for `dgNerveFunctor R`.
- `TauCeti.dgNerve.fromNerve_naturality`, `TauCeti.dgNerve.bijective_fromNerve_app_zero`, `TauCeti.dgNerve.bijective_fromNerve_app_one`: naturality and low-dimensional invertibility.
- `TauCeti.dgNerve.isStrictSegal_tfae`, `TauCeti.PosDegBoolDG`, `TauCeti.dgNerve.not_isStrictSegal_cochainComplex_int`: strict Segal `TFAE` and `ℤ`-witnesses.

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Faonte 2017](https://zbmath.org/?q=an%3A1360.18023), *Simplicial nerve of an A-infinity category*; [Keller 2006](https://doi.org/10.4171/022-2/8), *On differential graded categories*; [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of ∞-Category Theory*


### Twisted Simplices, Evaluation Pairing, and Cylinder Homotopies on the DG Nerve

`PaperLib.AlgebraicTopology.DGNerve.NaturalTransformation.Cylinder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DGNerve/NaturalTransformation/Cylinder.lean) · 21 public theorems · 6 definitions · 475 lines

This module constructs the twisted-simplex prism, simplicial evaluation pairing, functor-space comparison morphism, and cylinder homotopies induced by closed degree-zero differential graded natural transformations on Lurie's differential graded nerve `TauCeti.dgNerve`.

**Main declarations**

- `DGFunctor.toEnrichedFunctor_mk`, `DGFunctor.eta`: canonical carrier bridges between `TauCeti.DGFunctor R C D` and `CategoryTheory.EnrichedFunctor`.
- `DGFunctor.evalSimplex`, `DGFunctor.evalSimplex_obj`, `DGFunctor.evalSimplex_coh`, `DGFunctor.evalSimplex_map`, `DGFunctor.evalSimplex_whiskerLeft`, `DGFunctor.evalSimplex_mk₀`: twisted `n`-simplices of `dgNerve R D` along composable chains in `TauCeti.DGFunctor R C D` and monotone maps `[n] → [k]`.
- `DGFunctor.nerveEval`, `DGFunctor.nerveToIhom`, `DGFunctor.nerveToIhom_app_nerveEquiv_symm`, `DGFunctor.nerveToIhom_app_nerveEquiv_symm_unitHomEquiv`: simplicial evaluation morphism and curried comparison `nerve (TauCeti.DGFunctor R C D) ⟶ (ihom (dgNerve R C)).obj (dgNerve R D)`.
- `DGNatTrans.dgNerveCylinder`, `DGNatTrans.dgNerveHomotopy`, `DGNatTrans.nerveToIhom_map_edgeMk`, `DGNatTrans.dgNerveCylinder_app_verticalEdge`: cylinder and simplicial homotopies of a closed degree-zero natural transformation and vertical-edge evaluation.

**Sources**: [Faonte 2017](https://zbmath.org/?q=an%3A1360.18023), *Simplicial nerve of an A-infinity category*; [Keller 2006](https://doi.org/10.4171/022-2/8), *On differential graded categories*; [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; [Cartan & Eilenberg 1956](https://doi.org/10.1515/9781400883844), *Homological Algebra*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of ∞-Category Theory*


### Natural Isomorphisms and Equivalence Preservation on `dgNerve`

`PaperLib.AlgebraicTopology.DGNerve.NaturalTransformation.Equivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DGNerve/NaturalTransformation/Equivalence.lean) · 26 public theorems · 9 definitions · 587 lines

This module characterizes isomorphisms in `DGFunctor R C D` objectwise, constructs the induced invertible `2`-morphisms `DGFunctor.isoMapDGNerve` in `SSet.QCat`, proves that equivalences of differential graded categories (both in `DGFunctor` and in `CategoryTheory.EnrichedCat`) induce categorical equivalences of quasicategories on `TauCeti.dgNerve`, and constructs nontrivial invertible and non-invertible examples over `ℤ` and cochain complexes.

**Main declarations**

- `DGNatTrans.neg_neg`: pointwise double negation on `DGNatTrans F G`.
- `DGFunctor.isIso_iff_forall_exists_dgCompZero`, `DGFunctor.isIso_iff_forall_isIso_app`: objectwise invertibility characterizations in `DGFunctor R C D`.
- `DGFunctor.isIso_toQCatHom_map_of_forall_isIso_app`, `DGFunctor.isoMapDGNerve`, `DGFunctor.isoMapDGNerve_hom`, `DGFunctor.isoMapDGNerve_inv`: invertible `2`-morphisms in `SSet.QCat`.
- `DGFunctor.isCategoricalEquivalence_mapDGNerve_of_dgFunctorIso`, `DGFunctor.isEssentiallySurjective_mapDGNerve_of_dgFunctorIso`, `DGFunctor.isEquivalence_mapHomotopyCategory_mapDGNerve_of_dgFunctorIso`, `DGFunctor.isCategoricalEquivalence_mapDGNerve_of_categoryEquivalence`: equivalence preservation for DG functors up to natural isomorphism.
- `CategoryTheory.EnrichedCat.isCategoricalEquivalence_mapDGNerve_of_isIso`, `CategoryTheory.EnrichedCat.isEssentiallySurjective_mapDGNerve_of_isIso`, `CategoryTheory.EnrichedCat.isEquivalence_mapHomotopyCategory_mapDGNerve_of_isIso`, `CategoryTheory.EnrichedCat.isCategoricalEquivalence_mapDGNerve_of_equivalence`, `CategoryTheory.EnrichedCat.isEssentiallySurjective_mapDGNerve_of_equivalence`, `CategoryTheory.EnrichedCat.isEquivalence_mapHomotopyCategory_mapDGNerve_of_equivalence`: equivalence preservation for isomorphisms and unit-graded equivalences in `EnrichedCat`.
- `DGFunctor.IntSingleObj`, `DGFunctor.idIntSingleObj`, `DGFunctor.negEndIntSingleObj`, `DGFunctor.zeroEndIntSingleObj`, `DGFunctor.constZeroCochainDGFunctor`, `DGFunctor.idCochainDGFunctor`, `DGFunctor.zeroToConstZeroCochainNatTrans`: nontrivial invertible and non-invertible examples over `ℤ` and cochain complexes.

**Sources**: [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of ∞-Category Theory*; [Faonte 2017](https://zbmath.org/?q=an%3A1360.18023), *Simplicial nerve of an A-infinity category*; [Joyal 2002](https://doi.org/10.1016/s0022-4049(02)00135-4), *Quasi-categories and Kan complexes*; [Keller 2006](https://doi.org/10.4171/022-2/8), *On differential graded categories*; [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*


### Bicategorical 2-Morphisms in `SSet.QCat` and Homotopy-Category Compatibility

`PaperLib.AlgebraicTopology.DGNerve.NaturalTransformation.TwoHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DGNerve/NaturalTransformation/TwoHom.lean) · 10 public theorems · 4 definitions · 368 lines

This module constructs the functor `DGFunctor.toQCatHom` from `DGFunctor R C D` into the hom-category of the strict bicategory `SSet.QCat` from `dgNerve R C` to `dgNerve R D`, and the induced `2`-morphisms `DGNatTrans.toQCatTwoHom` for closed degree-zero differential graded natural transformations `α : DGNatTrans F G`.

**Main declarations**

- `DGFunctor.toQCatHom`, `DGFunctor.toQCatHom_obj`, `DGFunctor.toQCatHom_map`: functor from `DGFunctor R C D` into the hom-category of `SSet.QCat` from `dgNerve R C` to `dgNerve R D`.
- `DGNatTrans.toQCatTwoHom`, `DGNatTrans.toQCatTwoHom_id`, `DGNatTrans.toQCatTwoHom_comp`: `2`-morphisms in `SSet.QCat` induced by closed degree-zero DG natural transformations.
- `DGNatTrans.homotopyCategoryFunctor_map_toQCatTwoHom_app_heq`, `DGNatTrans.whiskerRight_homotopyCategoryFunctor_map_toQCatTwoHom`, `DGNatTrans.toHomotopyCategory_comp_homotopyCategoryFunctor_comp_fromHomotopyCategory`, `DGNatTrans.whiskerLeft_toHomotopyCategory_whiskerRight_fromHomotopyCategory`: compatibility of `toQCatTwoHom` with `H⁰` and `ho`.
- `DGNatTrans.isIso_mapDGHomotopyCategory_of_isIso_toQCatTwoHom`, `DGNatTrans.isEquivalence_edgeMk_dgApp_of_isIso_toQCatTwoHom`: detection of homotopy-category natural isomorphisms and objectwise equivalences from invertible `2`-morphisms.

**Sources**: [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of ∞-Category Theory*; [Joyal 2002](https://doi.org/10.1016/s0022-4049(02)00135-4), *Quasi-categories and Kan complexes*; [Faonte 2017](https://zbmath.org/?q=an%3A1360.18023), *Simplicial nerve of an A-infinity category*; [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*


### Opposite Duality, Sharp Initiality, and Zero-Object Rigidity for the Differential Graded Nerve

`PaperLib.AlgebraicTopology.DGNerve.Opposite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DGNerve/Opposite.lean) · 59 public theorems · 17 definitions · 1,090 lines

In an $R$-linear differential graded category $\mathcal{C}$, the opposite differential graded category $\mathcal{C}^{\mathrm{op}}$ keeps the differentials and identities of $\mathcal{C}$ on reversed Hom complexes while twisting composition by $(-1)^{pq}$. Reversing vertex order on $[n]$ via $\rho_n(k) = n - k$ and twisting each $r$-ary coherence ($r = \#S$) by $\varepsilon(r) = (-1)^{\binom{r}{2}}$ reconciles face signs and absorbs the Koszul braiding (`DGNerve.rev_face_sign`, `DGNerve.rev_koszul_sign`), yielding a natural isomorphism `DGNerve.opIso : TauCeti.dgNerve R Cᵒᵖ ≅ (TauCeti.dgNerve R C).op`.

**Main declarations**

- `DGNerve.opSign`, `DGNerve.rev_face_sign`, `DGNerve.rev_koszul_sign`: quadratic reversal sign $\varepsilon(r) = (-1)^{\binom{r}{2}}$ and its face and Koszul sign laws.
- `DGNerve.Simplex.toOp`, `DGNerve.Simplex.fromOp`, `DGNerve.Simplex.opEquiv`: Koszul-signed simplex reversal equivalence `TauCeti.DGNerve.Simplex R C n ≃ TauCeti.DGNerve.Simplex R Cᵒᵖ n` compatible with simplicial pullback.
- `DGNerve.opIso`, `DGNerve.mapDGNerve_op_comp_opIso_hom`, `DGNerve.fromNerve_comp_opIso_hom`, `DGNerve.opEdgeEquiv`: opposite duality isomorphism `TauCeti.dgNerve R Cᵒᵖ ≅ (TauCeti.dgNerve R C).op`, functorial naturality, ordinary-nerve compatibility, and action on vertices and edges.
- `DGNerve.isInitialVertex_iff`, `DGNerve.isZeroVertex_tfae`: sharp initial-vertex criterion and six-way zero-object / contractibility equivalence, together with non-degeneracy and separating examples `DGNerve.idConeInt` and `DGNerve.asymBoolDGCategory`.

**Sources**: [Keller 2006](https://doi.org/10.4171/022-2/8), *On differential graded categories*; [Faonte 2017](https://zbmath.org/?q=an%3A1360.18023), *Simplicial nerve of an A-infinity category*; [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of ∞-Category Theory*


### Dold–Kan Homotopies, Universe-Lift Homotopy Invariance, and Weak Equivalences

`PaperLib.AlgebraicTopology.DGNerve.PrismHomotopy.HomotopyEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DGNerve/PrismHomotopy/HomotopyEquiv.lean) · 13 public theorems · 7 definitions · 338 lines

This module transports the explicit prism homotopy on `CochainComplex.simplexChainMaps` along the normalized-chain Dold–Kan isomorphism to `TauCeti.cochainToSSet` and `Idempotents.DoldKan.Γ`, proves that `SSet.uliftFunctor` both preserves and reflects simplicial homotopies and homotopy equivalences via a canonical cylinder isomorphism, and deduces simplicial homotopy equivalences and Kan–Quillen weak equivalences from homotopy equivalences of cochain complexes and of their good truncations $\tau_{\le 0}$.

**Main declarations**

- `TauCeti.cochainToSSetHomotopy`, `ChainComplex.doldKanΓHomotopy`: explicit simplicial homotopies on `cochainToSSet` and on the Dold–Kan functor $\Gamma$ induced by cochain and chain homotopies.
- `SSet.uliftCylinderIso`, `SSet.ι₀_uliftCylinderIso_hom`, `SSet.ι₁_uliftCylinderIso_hom`, `SSet.unliftHom`, `SSet.Homotopy.ulift`, `SSet.Homotopy.unlift`, `SSet.nonempty_homotopy_uliftFunctor_map_iff`, `SSet.exists_homotopy_inverse_uliftFunctor_map_iff`: preservation and reflection of simplicial homotopies and homotopy equivalences across universe lifts.
- `CochainComplex.exists_homotopy_inverse_simplexChainMapsMap_of_homotopyEquiv`, `CochainComplex.exists_homotopy_inverse_simplexChainMapsMap_of_homotopyEquiv_truncLE'`, `CochainComplex.weakEquivalence_ulift_simplexChainMapsMap_of_homotopyEquiv`, `TauCeti.weakEquivalence_ulift_cochainToSSet_map_of_homotopyEquiv`: simplicial homotopy equivalences and Kan–Quillen weak equivalences induced by homotopy equivalences of cochain complexes and of their good truncations.

**Sources**: [Dold 1958](https://doi.org/10.2307/1970043), *Homology of symmetric products and other functors of complexes*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Functoriality of Normalized Simplex Chain Maps and Mapping-Space Naturality

`PaperLib.AlgebraicTopology.DGNerve.PrismHomotopy.Naturality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DGNerve/PrismHomotopy/Naturality.lean) · 27 public theorems · 4 definitions · 424 lines

This module establishes the functoriality of normalized simplex chain maps $\mathrm{Ch}_{\Delta}(-)$ along morphisms of cochain complexes, proves naturality of the normalized-chain Dold–Kan identification $\mathrm{Ch}_{\Delta}(-) \cong \Gamma(\tau_{\le 0}(-))$ and its phrasing via `TauCeti.cochainToSSet`, and establishes naturality of the right-mapping-space isomorphisms on the differential graded nerve $N_{\mathrm{dg}}$ under any differential graded functor.

**Main declarations**

- `CochainComplex.SimplexChainMap.mapHom`, `CochainComplex.SimplexChainMap.map_mapHom`, `CochainComplex.SimplexChainMap.mapHomLinear`: degreewise pushforward of normalized simplex chain maps along a cochain morphism, its linearity, and compatibility with simplicial pullback.
- `CochainComplex.simplexChainModuleMap`, `CochainComplex.simplexChainMapsMap`: induced morphisms on simplicial `R`-modules and simplicial sets of normalized simplex chain maps.
- `CochainComplex.simplexChainMapEquiv_mapHom`, `CochainComplex.simplexChainMapsIso_hom_naturality`, `CochainComplex.simplexChainMapsIso_cochainToSSet_map`: naturality of the normalized-chain Dold–Kan comparison with respect to cochain morphisms.
- `TauCeti.dgNerve.mapDGNerve_app_vertex`, `TauCeti.dgNerve.mapDGNerve_app_dgNerveEquiv_symm`, `TauCeti.dgNerve.rightMappingSpaceIso_mapDGNerve`, `TauCeti.dgNerve.rightMappingSpaceIsoCochainToSSet_mapDGNerve`: action of a differential graded functor on vertices and naturality of the right-mapping-space isomorphisms on $N_{\mathrm{dg}}$.

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Faonte 2017](https://zbmath.org/?q=an%3A1360.18023), *Simplicial nerve of an A-infinity category*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Lurie 2009](https://doi.org/10.1515/9781400830558), *Higher Topos Theory*


### Explicit Simplicial Prism Homotopies on Normalized Simplex Chain Maps

`PaperLib.AlgebraicTopology.DGNerve.PrismHomotopy.Prism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DGNerve/PrismHomotopy/Prism.lean) · 5 public theorems · 5 definitions · 582 lines

Given morphisms $\varphi, \psi : K \to L$ of cochain complexes of $R$-modules equipped with a nonpositive cochain homotopy $(h^d : K^d \to L^{d-1})_{d \le 0}$ (or a global cochain homotopy $H : \mathrm{Homotopy}\;\varphi\;\psi$), this module constructs an explicit simplicial prism morphism $\mathrm{Ch}_{\Delta}(K) \otimes \Delta[1] \to \mathrm{Ch}_{\Delta}(L)$ and the resulting simplicial homotopy between `CochainComplex.simplexChainMapsMap φ` and `CochainComplex.simplexChainMapsMap ψ`.

**Main declarations**

- `CochainComplex.simplexChainMapsPrism`: explicit prism morphism `K.simplexChainMaps ⊗ Δ[1] ⟶ L.simplexChainMaps` attached to a nonpositive cochain homotopy.
- `CochainComplex.simplexChainMapsPrism_def`, `CochainComplex.simplexChainMapsPrism_app_val_empty`, `CochainComplex.simplexChainMapsPrism_app_val_of_empty`, `CochainComplex.simplexChainMapsPrism_app_val_of_card_one`: value formulas for the prism.
- `CochainComplex.simplexChainMapsHomotopyOfLeZero`, `CochainComplex.simplexChainMapsHomotopyOfLeZero_h`, `CochainComplex.simplexChainMapsHomotopy`: explicit simplicial homotopies on `simplexChainMaps` from nonpositive and global cochain homotopies.

**Sources**: [Dold 1958](https://doi.org/10.2307/1970043), *Homology of symmetric products and other functors of complexes*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Faonte 2017](https://zbmath.org/?q=an%3A1360.18023), *Simplicial nerve of an A-infinity category*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Connective Quasi-Isomorphism Criterion and Quasi-Equivalences of Differential Graded Nerves

`PaperLib.AlgebraicTopology.DGNerve.QuasiEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DGNerve/QuasiEquivalence.lean) · 36 public theorems · 9 definitions · 972 lines

This module completes the characterization of simplicial homotopy equivalences on connective Dold–Kan spaces and proves how differential graded functors and quasi-equivalences act on `TauCeti.dgNerve`:

1. **Connective Dold–Kan four-way equivalence**: a chain map `f : A ⟶ B` in `ChainComplex (ModuleCat R) ℕ` is a quasi-isomorphism iff its Dold–Kan image is a simplicial (weak) homotopy equivalence, yielding four-way `List.TFAE` criteria and universe-lifted equivalences for `simplexChainMapsMap` and `cochainToSSet`.
2. **Mapping-space equivalences and reflection**: a differential graded functor `F : C → D` induces cohomology isomorphisms in degrees `d ≤ 0` on Hom complexes iff `F.mapDGNerve` induces simplicial (weak) homotopy equivalences on right mapping spaces (implying `IsFullyFaithful`).
3. **Quasi-equivalences**: if `F` is a quasi-equivalence, `F.mapDGNerve` is fully faithful, essentially surjective, and induces an equivalence `SSet.mapHomotopyCategory F.mapDGNerve`.
4. **Sharpness witnesses over `ℤ`**: `sharpPosDegFunctor` has invertible `mapDGNerve` yet fails `IsIso` on `H¹` and `IsQuasiFullyFaithful`; `sharpQuasiEquivFunctor` into `CodiscreteBoolDG` is a non-surjective quasi-equivalence.

**Main declarations**

- `ChainComplex.exists_homotopy_inverse_doldKanΓ_iff_quasiIso`, `ChainComplex.isWeakHomotopyEquivalence_doldKanΓ_iff_quasiIso`.
- `CochainComplex.exists_homotopy_inverse_simplexChainMapsMap_iff`, `CochainComplex.isWeakHomotopyEquivalence_simplexChainMapsMap_iff`, `CochainComplex.isWeakHomotopyEquivalence_simplexChainMapsMap_tfae`, `CochainComplex.exists_homotopy_inverse_ulift_simplexChainMapsMap_iff`, `CochainComplex.isWeakHomotopyEquivalence_ulift_simplexChainMapsMap_iff`, `CochainComplex.weakEquivalence_ulift_simplexChainMapsMap_of_isIso_homologyMap_le_zero`.
- `TauCeti.exists_homotopy_inverse_cochainToSSet_map_iff`, `TauCeti.isWeakHomotopyEquivalence_cochainToSSet_map_iff`, `TauCeti.isWeakHomotopyEquivalence_cochainToSSet_map_tfae`, `TauCeti.exists_homotopy_inverse_ulift_cochainToSSet_map_iff`, `TauCeti.isWeakHomotopyEquivalence_ulift_cochainToSSet_map_iff`, `TauCeti.weakEquivalence_ulift_cochainToSSet_map_of_isIso_homologyMap_le_zero`.
- `CategoryTheory.EnrichedFunctor.exists_homotopy_inverse_rightMappingSpace_mapDGNerve`, `EnrichedFunctor.isWeakHomotopyEquivalence_rightMappingSpace_of_isIso_homologyMap_le_zero`, `CategoryTheory.EnrichedFunctor.isFullyFaithful_mapDGNerve_of_isIso_homologyMap_le_zero`, `EnrichedFunctor.IsQuasiFullyFaithful.exists_homotopy_inverse_rightMappingSpace_mapDGNerve`, `CategoryTheory.EnrichedFunctor.IsQuasiFullyFaithful.isFullyFaithful_mapDGNerve`, `CategoryTheory.EnrichedFunctor.isWeakHomotopyEquivalence_rightMappingSpace_mapDGNerve_iff`, `CategoryTheory.EnrichedFunctor.isIso_homologyMap_le_zero_of_isWeakHomotopyEquivalence`.
- `EnrichedFunctor.IsQuasiEquivalence.exists_homotopy_inverse_rightMappingSpace_mapDGNerve`, `CategoryTheory.EnrichedFunctor.IsQuasiEquivalence.isFullyFaithful_mapDGNerve`, `CategoryTheory.EnrichedFunctor.IsQuasiEquivalence.isEquivalence_mapHomotopyCategory_mapDGNerve`, `CategoryTheory.EnrichedFunctor.IsQuasiEquivalence.isEssentiallySurjective_mapDGNerve`.
- `TauCeti.DiscreteBoolDG`, `TauCeti.dgNerve.sharpPosDegFunctor`, `TauCeti.dgNerve.isIso_sharpPosDegFunctor_mapDGNerve`, `TauCeti.dgNerve.not_isIso_homologyMap_sharpPosDegFunctor_one`, `TauCeti.dgNerve.not_isQuasiFullyFaithful_sharpPosDegFunctor`, `TauCeti.CodiscreteBoolDG`, `TauCeti.dgNerve.sharpQuasiEquivFunctor`, `TauCeti.dgNerve.isQuasiEquivalence_sharpQuasiEquivFunctor`, `TauCeti.dgNerve.not_surjective_sharpQuasiEquivFunctor_obj`.

**Sources**: [Dold 1958](https://doi.org/10.2307/1970043), *Homology of symmetric products and other functors of complexes*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Faonte 2017](https://zbmath.org/?q=an%3A1360.18023), *Simplicial nerve of an A-infinity category*; [Keller 2006](https://doi.org/10.4171/022-2/8), *On differential graded categories*; [Toën 2007](https://doi.org/10.1007/s00222-006-0025-y), *The homotopy theory of dg-categories and derived Morita theory*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of ∞-Category Theory*


### Tabuada Fibrations and Strict-to-Homotopy Pullback Comparison for DG Categories

`PaperLib.AlgebraicTopology.DGNerve.TabuadaFibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/DGNerve/TabuadaFibration.lean) · 6 public theorems · 32 definitions · 1,252 lines

Defines `IsTabuadaFibration` for differential graded functors, proves that the canonical inclusion from the strict pullback into the mapping-cocone homotopy pullback is a quasi-equivalence whenever one leg is a Tabuada fibration, and constructs concrete non-degenerate witnesses on two-object differential graded categories and `dgNerve` under standard Lean axioms.

**Main declarations**

- `CategoryTheory.EnrichedFunctor.IsTabuadaFibration`, `CategoryTheory.EnrichedFunctor.isTabuadaFibration_def`, `CategoryTheory.EnrichedFunctor.isTabuadaFibration_iff`, `CategoryTheory.EnrichedFunctor.strictToHomotopyPullbackDG`, `CategoryTheory.EnrichedFunctor.strictToHomotopyPullbackDG_obj`, `CategoryTheory.EnrichedFunctor.strictToHomotopyPullbackDG_dgMap`, `CategoryTheory.EnrichedFunctor.isQuasiEquivalence_strictToHomotopyPullbackDG`.
- `CategoryTheory.EnrichedFunctor.dgNerve_homotopyPullbackDG_witness`.

**Sources**: [Tabuada 2005](https://doi.org/10.1016/j.crma.2004.11.007), *Une structure de catégorie de modèles de Quillen sur la catégorie des dg-catégories*; [Keller 2006](https://doi.org/10.4171/022-2/8), *On differential graded categories*; [Toën 2007](https://doi.org/10.1007/s00222-006-0025-y), *The homotopy theory of dg-categories and derived Morita theory*; [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*


