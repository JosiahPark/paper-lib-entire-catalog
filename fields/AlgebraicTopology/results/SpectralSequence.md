# Spectral Sequence

Area `PaperLib.AlgebraicTopology.SpectralSequence` of DeepMind's PaperLib: 16 modules, 664 public theorems, 364 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AtiyahHirzebruch` | 34 | The Atiyah–Hirzebruch Spectral Sequence on CW Complexes |
| `CochainBicomplex` | 31 | First-Quadrant Cochain Bicomplexes and Row-Filtration First Page |
| `CochainBicomplexConvergence` | 25 | Second Page, Convergence, and Column Symmetry of Cochain Bicomplexes |
| `DoubleComplex` | 17 | Low-Degree Five-Term Exact Sequence for First-Quadrant Double Complexes |
| `ExactCouple` | 80 | Massey Exact Couples, Collapse Criteria, and the Five-Term Exact Sequence |
| `FilteredComplex` | 65 | Approximate Cycles and Spectral Pages of Filtered Complexes |
| `FilteredHomotopy` | 39 | Page Homology, Functoriality, and Filtered Homotopy for Cochain Spectral Sequences |
| `FilteredPretheory` | 34 | Extended Integer Pretheories, Filtered Spectral Objects, and Disk–Sphere Shifting |
| `HomologicalCollapse` | 19 | Homological Spectral Sequence Collapse and Finite-Filtration Abutment |
| `LambdaAlgebra` | 90 | The Mod-$2$ Bousfield–Kan Lambda Algebra and Exponential Dimension Bounds |
| `LoopSphereRing` | 20 | Transgression Derivations and Divided-Power Cohomology Rings of Loop Spheres |
| `MayerVietoris` | 23 | The Čech–Mayer–Vietoris Five-Term Exact Sequence for Open Covers |
| `MayerVietorisCouple` | 95 | Mayer--Vietoris Cochain Exact Couple Bridge |
| `MotivicEffective` | 58 | Motivic Effective Spectral Sequence Degrees, Collapse, and the Graded Five Lemma |
| `SerrePageNaturality` | 3 | Equivariant First-Page Naturality of the Homological Serre Spectral Sequence |
| `WangSequence` | 31 | Two-Column Degeneration, the Wang Sequence, and Loop-Sphere Homology |

### The Atiyah–Hirzebruch Spectral Sequence on CW Complexes

`PaperLib.AlgebraicTopology.SpectralSequence.AtiyahHirzebruch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SpectralSequence/AtiyahHirzebruch.lean) · 34 public theorems · 17 definitions · 1,017 lines

Specializing the filtered-space Verdier spectral object of `PaperLib.AlgebraicTopology.SpectralSequence.FilteredPretheory` to the skeletal filtration `TauCeti.preimageSkeleton C Subtype.val` of a CW complex `C ⊆ B` in a Hausdorff space `B` yields, under standard Lean axioms, the functorial Atiyah–Hirzebruch homological spectral sequence `PaperLib.AlgebraicTopology.SpectralSequence.atiyahHirzebruchSpectralSequence` (`r₀ = 1`). Combining `AB4`-free coproduct additivity on Euclidean disk–boundary pairs with integer disk–sphere dimension shifting identifies the cellular `E^1` page with `∐ _ : cell C p, K_q(pt)`, establishes strong convergence on finite-dimensional CW complexes, proves point-concentrated and even-degree parity collapse, gives the pretheory comparison theorem, and exhibits concrete `[Nontrivial]` and `IsZero` witnesses on `S^2`.

**Main definitions**

- All definitions and results below live in `PaperLib.AlgebraicTopology.SpectralSequence`:
- `preimageSkeletonPairIsoSkeletonPair`: canonical isomorphism between consecutive skeletal filtration pairs and `TauCeti.skeletonPair C p`.
- `atiyahHirzebruchSpectralObject`, `atiyahHirzebruchSpectralObjectMap`, `atiyahHirzebruchSpectralSequence`, `atiyahHirzebruchSpectralSequenceMap`, `atiyahHirzebruchAbutmentIso`: Atiyah–Hirzebruch Verdier spectral object and `E^1` homological spectral sequence of a CW complex, functorial pretheory maps, and canonical abutment isomorphism.
- `atiyahHirzebruchPageXIsoGradedOfEqUniv`, `atiyahHirzebruchPageXIsoGradedOfIsEmptyCell`, `atiyahHirzebruchFirstPageXIso`: strong convergence and cellular `E^1` identification `E^1_{p, q} ≅ ∐ _ : cell C p, K_q(pt)`.
- `atiyahHirzebruchSecondPageXIsoOfPointConcentrated`, `atiyahHirzebruchSecondPageXIsoOfPointConcentratedOfIsEmptyCell`, `atiyahHirzebruchPageXIsoFirstPageOfEven`: point-concentrated `E^2` abutment isomorphism and even-degree parity survival from `E^1`.
- `atiyahHirzebruchHomIsoOfIsIsoPUnit`, `atiyahHirzebruchHomIsoOfIsIsoPUnitOfIsEmptyCell`: canonical comparison isomorphism on finite-dimensional CW complexes.
- `evenShiftedIntTheory`: degree-`2` shifted integral singular homology extraordinary pretheory.

**Main results**

- `isIso_sigmaDesc_diskBoundaryPair`: `AB4`-free additivity of relative homology on disjoint unions of Euclidean disk–boundary pairs.
- `isZero_atiyahHirzebruchSpectralSequence_page_X_of_neg`, `isZero_atiyahHirzebruchAbutmentFiltration_neg_one`, `isIso_atiyahHirzebruchAbutmentFiltrationIota_of_eq_univ`, `preimageSkeleton_eq_univ_of_isEmpty_cell`, `isIso_atiyahHirzebruchAbutmentFiltrationIota_of_isEmpty_cell`: negative-column vanishing and finite-dimensional filtration stabilization.
- `isZero_atiyahHirzebruch_firstPage_of_ne`, `atiyahHirzebruch_d_eq_zero_of_pointConcentrated`, `isZero_atiyahHirzebruch_firstPage_of_odd`, `atiyahHirzebruch_d_eq_zero_of_even`, `atiyahHirzebruchPageXIsoFirstPageOfEven_one`: point-concentrated collapse at `E^2` and even-degree parity collapse at `E^1`.
- `isIso_atiyahHirzebruchSpectralSequenceMap_of_isIso_pUnit`, `isIso_hom_cwComplex_of_isIso_pUnit`, `isIso_hom_cwComplex_of_isIso_pUnit_of_isEmpty_cell`: comparison theorem across AHSS pages (`r ≥ 1`) and finite-dimensional CW complexes for morphisms inducing an isomorphism on `PUnit`.
- `nontrivial_ahss_sphereTwo_zero_two`, `nontrivial_ahss_sphereTwo_two_two`, `isZero_ahss_sphereTwo_of_odd`: positive `[Nontrivial]` and negative (`IsZero`) AHSS witnesses on `S^2`.

**Sources**: [McCleary 2001](https://doi.org/10.1017/cbo9780511626289), *A User's Guide to Spectral Sequences*; [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*; [Atiyah & Hirzebruch 1961](https://doi.org/10.1090/pspum/003/0139181), *Vector bundles and homogeneous spaces*


### First-Quadrant Cochain Bicomplexes and Row-Filtration First Page

`PaperLib.AlgebraicTopology.SpectralSequence.CochainBicomplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SpectralSequence/CochainBicomplex.lean) · 31 public theorems · 30 definitions · 1,243 lines

This file develops the row filtration and associated first-page spectral sequence of a first-quadrant cochain bicomplex `K : HomologicalComplex₂ C (ComplexShape.up ℕ) (ComplexShape.up ℕ)` in an abelian category `C`, under standard Lean axioms.

**Main declarations**

- `HomologicalComplex₂.CochainBicomplex.instTensorSignsUpNat`, `HomologicalComplex₂.CochainBicomplex.ε_up_ℕ`, `HomologicalComplex₂.CochainBicomplex.instHasTotalUpNat`, `HomologicalComplex₂.CochainBicomplex.instTotalComplexShapeSymmetryUpNat`: scoped instances and Koszul signs for first-quadrant cochain bicomplexes and their total complexes.
- `HomologicalComplex₂.cochainRowsSucc`, `HomologicalComplex₂.cochainRowZeroπ`, `HomologicalComplex₂.cochainRowsSuccι`, `HomologicalComplex₂.cochainRowZeroShortComplex`, `HomologicalComplex₂.cochainRowZeroShortComplex_shortExact`: degreewise split short exact sequence separating row `0` as a quotient of `K.total (ComplexShape.up ℕ)`.
- `HomologicalComplex₂.cochainTotalRowsGE`, `HomologicalComplex₂.cochainTotalRowsGEι`, `HomologicalComplex₂.cochainTotalRowsGEMap`, `HomologicalComplex₂.cochainTotalRow`, `HomologicalComplex₂.cochainTotalRowπ`, `HomologicalComplex₂.cochainTotalRowXIso`, `HomologicalComplex₂.ιTotalCochainRowsGE`, `HomologicalComplex₂.cochainTotalRowShortComplex`, `HomologicalComplex₂.cochainTotalRowShortComplex_shortExact`, `HomologicalComplex₂.cochainTotalRowHomologyIso`: inductive subcomplexes of rows `≥ s`, row quotients, and cohomology identifications.
- `HomologicalComplex₂.cochainRowFiltration`, `HomologicalComplex₂.antitone_cochainRowFiltration`, `HomologicalComplex₂.cochainRowFiltration_zero`, `HomologicalComplex₂.isZero_cochainRowFiltration_homology_of_lt`, `HomologicalComplex₂.cochainRowFiltrationSubIso`, `HomologicalComplex₂.cochainRowFiltrationGradedIso`: decreasing row filtration and graded pieces.
- `HomologicalComplex₂.cochainRowFiltrationSpectralSequence`, `HomologicalComplex₂.cochainRowFiltrationSpectralSequencePageXIso`, `HomologicalComplex₂.cochainRowFiltrationSpectralSequenceFirstPageXIsoCokernel`, `HomologicalComplex₂.cochainRowFiltrationSpectralSequenceFirstPageXIsoTotalRow`, `HomologicalComplex₂.cochainRowFiltrationSpectralSequenceFirstPageXIso`, `HomologicalComplex₂.isZero_cochainRowFiltrationSpectralSequence_page_one_X_of_neg_fst`, `HomologicalComplex₂.isZero_cochainRowFiltrationSpectralSequence_page_one_X_of_neg_snd`, `HomologicalComplex₂.cochainRowFiltrationSpectralSequence_page_one_d`: decreasing row-filtration spectral sequence, first-page cohomology identification, off-quadrant vanishing, and `d₁` differential formula with vertical sign `(-1) ^ k`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [McCleary 2001](https://doi.org/10.1017/cbo9780511626289), *A User's Guide to Spectral Sequences*


### Second Page, Convergence, and Column Symmetry of Cochain Bicomplexes

`PaperLib.AlgebraicTopology.SpectralSequence.CochainBicomplexConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SpectralSequence/CochainBicomplexConvergence.lean) · 25 public theorems · 23 definitions · 862 lines

This file completes the spectral sequence theory of first-quadrant cochain bicomplexes `K : HomologicalComplex₂ C (ComplexShape.up ℕ) (ComplexShape.up ℕ)` in an abelian category `C`, under standard Lean axioms.

**Main declarations**

- `HomologicalComplex₂.isZero_cochainRowFiltrationSpectralSequence_page_two_X_of_neg_fst`, `HomologicalComplex₂.isZero_cochainRowFiltrationSpectralSequence_page_two_X_of_neg_snd`, `HomologicalComplex₂.cochainRowFiltrationSpectralSequenceSecondPageXIso`: off-quadrant vanishing and iterated-cohomology identification of the `E₂`-page of `cochainRowFiltrationSpectralSequence`.
- `HomologicalComplex₂.cochainRowFiltrationAbutmentIso`, `HomologicalComplex₂.cochainRowFiltrationSpectralSequencePageXIsoEInfty`, `HomologicalComplex₂.cochainRowFiltrationTotalHomologyFiltration`, `HomologicalComplex₂.antitone_cochainRowFiltrationTotalHomologyFiltration`, `HomologicalComplex₂.cochainRowFiltrationTotalHomologyFiltration_zero`, `HomologicalComplex₂.cochainRowFiltrationTotalHomologyFiltration_succ_self`, `HomologicalComplex₂.cochainRowFiltrationSpectralSequencePageXIsoGraded`: strong convergence and finite decreasing filtration `0 = φ^{t+1} ≤ ⋯ ≤ φ^0 = H^t(Tot K)` with graded quotients `E_∞^{i,j}`.
- `HomologicalComplex₂.prop_total_homology_of_rowFiltration_page_two`, `HomologicalComplex₂.cochainRowFiltrationSingleRowTotalHomologyIso`: Serre-class transfer from `E₂` to `H^t(Tot K)` and collapse isomorphism when `E₂` is concentrated in a single row `j₀`.
- `HomologicalComplex₂.cochainColumnFiltrationSpectralSequence`, `HomologicalComplex₂.cochainColumnFiltrationSpectralSequenceFirstPageXIso`, `HomologicalComplex₂.cochainColumnFiltrationSpectralSequence_page_one_d`, `HomologicalComplex₂.cochainColumnFiltrationSpectralSequenceSecondPageXIso`, `HomologicalComplex₂.cochainColumnFiltrationTotalHomologyFiltration`, `HomologicalComplex₂.cochainColumnFiltrationSpectralSequencePageXIsoGraded`, `HomologicalComplex₂.prop_total_homology_of_columnFiltration_page_two`, `HomologicalComplex₂.cochainColumnFiltrationSingleColumnTotalHomologyIso`: symmetric column-filtration spectral sequence, finite filtration on `H^t(Tot K)`, Serre-class transfer, and single-column collapse.
- `HomologicalComplex₂.mulTwoShiftedColumnBicomplex`, `HomologicalComplex₂.not_isZero_mulTwoShiftedColumnBicomplex_page_one_zero_one`, `HomologicalComplex₂.isZero_mulTwoShiftedColumnBicomplex_page_two_zero_one`, `HomologicalComplex₂.not_isZero_mulTwoShiftedColumnBicomplex_page_two_one_one`, `HomologicalComplex₂.isZero_mulTwoShiftedColumnBicomplex_total_homology_zero`, `HomologicalComplex₂.isZero_mulTwoShiftedColumnBicomplex_total_homology_one`, `HomologicalComplex₂.not_isZero_mulTwoShiftedColumnBicomplex_total_homology_two`: concrete `ModuleCat ℤ` bicomplex witnessing nontrivial `d₁` cancellation and 2-torsion total cohomology.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Cartan & Eilenberg 1956](https://doi.org/10.1515/9781400883844), *Homological Algebra*


### Low-Degree Five-Term Exact Sequence for First-Quadrant Double Complexes

`PaperLib.AlgebraicTopology.SpectralSequence.DoubleComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SpectralSequence/DoubleComplex.lean) · 17 public theorems · 13 definitions · 1,081 lines

This module develops the row-homology complexes `E¹_{•, q}(K)`, the degree-2 total homology vanishing criterion, and the low-degree five-term exact sequence `H_2(Tot K) ⟶ E²_{2, 0}(K) ⟶ E²_{0, 1}(K) ⟶ H_1(Tot K) ⟶ E²_{1, 0}(K) ⟶ 0` for an arbitrary first-quadrant double complex `K : HomologicalComplex₂ (ModuleCat.{v} R) (ComplexShape.down ℕ) (ComplexShape.down ℕ)` over an arbitrary unital ring `R`.

**Main declarations**

- `HomologicalComplex₂.rowHomologyComplex`: horizontal `E¹_{•, q}` chain complex of `K`.
- `HomologicalComplex₂.isZero_total_homology_two`: degree-2 total homology vanishing criterion.
- `HomologicalComplex₂.twoRowE201IsoCokernel`, `HomologicalComplex₂.twoRowE101ToE201`, `HomologicalComplex₂.columnZeroι`: cokernel identification of `E²_{0, 1}` and column-0 inclusion.
- `HomologicalComplex₂.twoRowEdgeH2ToE220`, `HomologicalComplex₂.twoRowTransgression`, `HomologicalComplex₂.twoRowEdgeE201ToH1`, `HomologicalComplex₂.twoRowEdgeH1ToE210`: maps of the five-term exact sequence `H_2(Tot K) ⟶ E²_{2, 0} ⟶ E²_{0, 1} ⟶ H_1(Tot K) ⟶ E²_{1, 0} ⟶ 0`.
- `HomologicalComplex₂.twoRow_exact_E220`, `HomologicalComplex₂.twoRow_exact_E201`, `HomologicalComplex₂.twoRow_exact_H1`, `HomologicalComplex₂.twoRow_surjective_edgeH1ToE210`, `HomologicalComplex₂.twoRow_columnZero_comp_edgeE201ToH1`: exactness, surjectivity, and column-0 compatibility of the five-term sequence.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Cartan & Eilenberg 1956](https://doi.org/10.1515/9781400883844), *Homological Algebra*


### Massey Exact Couples, Collapse Criteria, and the Five-Term Exact Sequence

`PaperLib.AlgebraicTopology.SpectralSequence.ExactCouple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SpectralSequence/ExactCouple.lean) · 80 public theorems · 52 definitions · 1,150 lines

Massey exact couples over a unital ring `R`, iterated derived couples and spectral sequences, collapse criteria, single-step abutment isomorphisms, first-quadrant edge homomorphisms, and the five-term exact sequence in an abelian category `C`.

**Main declarations**

- `ExactCouple`, `ExactCouple.Hom`, `ExactCouple.d`, `ExactCouple.page`, `ExactCouple.pageFunctor`, `ExactCouple.derived`, `ExactCouple.derivedEQuotientIso`, `ExactCouple.derivedMap`, `ExactCouple.derivedFunctor`, `ExactCouple.iteratedDerived`, `ExactCouple.toSpectralSequence`, `ExactCouple.toSpectralSequenceFunctor`, `ExactCouple.toHomologicalSpectralSequence`, `ExactCouple.toCohomologicalSpectralSequence`
- `SpectralSequence.IsCollapsedFrom`, `SpectralSequence.IsCollapsedFrom.pageXIso`, `SpectralSequence.isCollapsedFrom_of_single_column`, `SpectralSequence.isCollapsedFrom_of_single_row`, `SpectralSequence.isCollapsedFrom_of_odd_total_isZero`, `Abelian.SpectralObject.singleStepAbutmentIso`
- `SpectralSequence.edgeBaseStep`, `SpectralSequence.edgeFiberStep`, `SpectralSequence.edgeBaseStabilizationIso`, `SpectralSequence.edgeFiberStabilizationIso`, `SpectralSequence.exact_edgeFiberStep_d`, `SpectralSequence.exact_d_edgeBaseStep`, `SpectralSequence.fiveTerm_exact`

**Sources**: [McCleary 2001](https://doi.org/10.1017/cbo9780511626289), *A User's Guide to Spectral Sequences*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Massey 1952](https://doi.org/10.2307/1969805), *Exact Couples in Algebraic Topology (Parts I and II)*


### Approximate Cycles and Spectral Pages of Filtered Complexes

`PaperLib.AlgebraicTopology.SpectralSequence.FilteredComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SpectralSequence/FilteredComplex.lean) · 65 public theorems · 46 definitions · 1,164 lines

Submodule construction of the spectral sequence of a filtered chain or cochain complex of modules over a unital ring `R`, with page-`1` identification, `H(E^r, d^r) ≃ₗ[R] E^{r+1}`, `SpectralSequence` assembly, and first-quadrant strong convergence.

**Main declarations**

- `ChainComplex`: `IsChainFiltration`, `isChainFiltration_iff`, `filtrationSubcomplex`, `filtrationSubcomplexι`, `filtrationSubcomplexMap`, `filtrationGradedComplex`, `homologyFiltration`, `approxCycle`, `approxDenom`, `approxDenom_le_approxCycle`, `spectralPage`, `spectralPageMk`, `spectralPageDiff`, `spectralPageDiff_comp_spectralPageDiff`, `spectralPageOneEquiv`, `filtrationTripleShortComplex`, `filtrationTripleShortComplex_shortExact`, `spectralPageOneEquiv_spectralPageDiff`, `spectralPageHomologyEquiv`, `chainFiltrationSpectralSequence`, `homologyFiltration_neg_one_eq_bot`, `homologyFiltration_self_eq_top`, `spectralPageEquivHomologyGraded`, `unitStepChainComplex`.
- `CochainComplex`: `IsCochainFiltration`, `isCochainFiltration_iff`, `cochainSubcomplex`, `cochainSubcomplexι`, `cochainSubcomplexMap`, `cohomologyFiltration`, `approxCocycle`, `approxCoboundaryDenom`, `approxCoboundaryDenom_le_approxCocycle`, `cochainSpectralPage`, `cochainSpectralPageMk`, `cochainSpectralPageDiff`, `cochainSpectralPageDiff_comp_cochainSpectralPageDiff`, `unitStepCochainComplex`.

**Sources**: [McCleary 2001](https://doi.org/10.1017/cbo9780511626289), *A User's Guide to Spectral Sequences*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Page Homology, Functoriality, and Filtered Homotopy for Cochain Spectral Sequences

`PaperLib.AlgebraicTopology.SpectralSequence.FilteredHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SpectralSequence/FilteredHomotopy.lean) · 39 public theorems · 15 definitions · 866 lines

Homological and functorial structure of the spectral pages `(E_r^{p, q}, d_r)` of decreasingly filtered cochain complexes of `R`-modules:

1. **Incoming differential and page-homology isomorphism (`cochainSpectralPageCongr`, `cochainSpectralPageIncomingDiff`, `cochainSpectralPageHomologyEquiv`)**: canonical identification `ker d_r / im d_r^{in} ≃ₗ[R] E_{r+1}^{p, q}` between the cohomology of page `r` at `(p, q)` and page `r + 1`.
2. **Functoriality of spectral pages (`cochainSpectralPageMap`)**: induced `R`-linear maps on `E_r^{p, q}` from filtration-preserving cochain morphisms, with identity, zero, composition, and differential-naturality laws.
3. **Filtered cochain homotopy invariance (`cochainSpectralPageMap_eq_of_filteredHomotopyShift`, `cochainSpectralPageMap_eq_of_filteredHomotopy`, `cochainSpectralPageMap_eq_of_homotopy`)**: a cochain homotopy shifting filtration degree by `-s` induces identical maps on `E_r` for all `s + 1 ≤ r`; in particular, shift `-1` identifies induced maps for `2 ≤ r`.
4. **Filtered deformation retracts and submodule subcomplexes (`cochainSpectralPageRetractEquiv`, `submoduleCochainComplex`, `restrictedCochainFiltration`, `cochainSpectralPageSubmoduleRetractEquiv`)**: `R`-linear page equivalences for `2 ≤ r` from shift-`-1` filtered deformation retractions and differential-stable submodule subcomplexes.
5. **Base-case and sharpness witnesses under standard Lean axioms (`unitStepActiveProj`, `unitStepContractingHomotopy`, `cochainSpectralPageMap_unitStepActiveProj_eq_zero_of_two_le`, `cochainSpectralPageMap_unitStepActiveProj_one_ne_zero`, `ker_cochainSpectralPageDiff_unitStep_one_eq_bot`)**: explicit shift-`-1` null-homotopy on `unitStepCochainComplex R` vanishing on `E_r` for `2 ≤ r` yet nonzero on `E_1^{0, 0}` over every nontrivial ring `R`.

**Main declarations**

- `CochainComplex.cochainSpectralPageCongr`, `CochainComplex.cochainSpectralPageIncomingDiff`, `CochainComplex.cochainSpectralPageDiff_comp_cochainSpectralPageIncomingDiff`, `CochainComplex.cochainSpectralPageMk_surjective`, `CochainComplex.cochainSpectralPageMk_eq_iff`
- `CochainComplex.approxCocycleSuccToKerDiff`, `CochainComplex.cochainSpectralPageHomologyEquiv`, `CochainComplex.cochainSpectralPageHomologyEquiv_mk`, `CochainComplex.cochainSpectralPageHomologyEquiv_symm_mk`
- `CochainComplex.cochainSpectralPageMap`, `CochainComplex.cochainSpectralPageMap_mk`, `CochainComplex.cochainSpectralPageMap_id`, `CochainComplex.cochainSpectralPageMap_comp`, `CochainComplex.cochainSpectralPageDiff_comp_cochainSpectralPageMap`
- `CochainComplex.cochainSpectralPageMap_eq_of_filteredHomotopyShift`, `CochainComplex.cochainSpectralPageMap_eq_of_filteredHomotopy`, `CochainComplex.cochainSpectralPageMap_eq_of_homotopy`
- `CochainComplex.cochainSpectralPageRetractEquiv`, `CochainComplex.submoduleCochainComplex`, `CochainComplex.restrictedCochainFiltration`, `CochainComplex.cochainSpectralPageSubmoduleRetractEquiv`
- `CochainComplex.unitStepActiveProj`, `CochainComplex.unitStepContractingHomotopy`, `CochainComplex.cochainSpectralPageMap_unitStepActiveProj_one_ne_zero`, `CochainComplex.ker_cochainSpectralPageDiff_unitStep_one_eq_bot`

**Sources**: [McCleary 2001](https://doi.org/10.1017/cbo9780511626289), *A User's Guide to Spectral Sequences*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Extended Integer Pretheories, Filtered Spectral Objects, and Disk–Sphere Shifting

`PaperLib.AlgebraicTopology.SpectralSequence.FilteredPretheory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SpectralSequence/FilteredPretheory.lean) · 34 public theorems · 25 definitions · 985 lines

For a topological space `Y` with a monotone filtration `X : ℤ → Set Y` and a `ℤ`-graded homology pretheory `K` valued in an abelian category `A` satisfying `HasPairSequence`, the relative objects `K_{-n}(X_v, X_u)` and triple connecting morphisms assemble into an `EInt`-indexed Verdier spectral object `K.filteredSpectralObject hX` and a functorial homological spectral sequence `K.filteredHomologicalSpectralSequence hX` (`r₀ = 1`) converging strongly on finite filtrations. We also construct the `ℤ`-graded extension `HP.extendInt` of any `ℕ`-graded homology pretheory, degree shifts `K.shiftInt s`, and integer disk–sphere dimension shifting `HₚDiskBoundaryPairIsoInt`.

**Main declarations**

- `TopPair.filteredSetEInt`, `TopPair.monotone_filteredSetEInt`: extension of a monotone filtration `X : ℤ → Set Y` to `EInt` (`⊥ ↦ ∅`, `(p : ℤ) ↦ X p`, `⊤ ↦ Set.univ`).
- `TopPair.HomologyPretheory.extendInt`, `TopPair.HomologyPretheory.extendIntMap`, `TopPair.HomologyPretheory.shiftInt`: functorial extension of `ℕ`-graded pretheories to `ℤ` (placing `0` in negative degrees) and integer degree shifts, preserving all Eilenberg–Steenrod axioms.
- `TopPair.HomologyPretheory.filteredSpectralObject`, `TopPair.HomologyPretheory.filteredSpectralObjectMap`: Verdier spectral object of a filtered topological space in an arbitrary abelian category, functorial in pretheory morphisms.
- `TopPair.HomologyPretheory.filteredHomologicalSpectralSequence`, `TopPair.HomologyPretheory.filteredHomologicalSpectralSequenceMap`, `TopPair.HomologyPretheory.filteredHomologicalSpectralSequenceFirstPageXIso`, `TopPair.HomologyPretheory.filteredHomologicalSpectralSequence_first_page_d_eq`, `TopPair.HomologyPretheory.filteredAbutmentIso`, `TopPair.HomologyPretheory.filteredHomologicalSpectralSequencePageXIsoGradedOfFinite`: `E^1` homological spectral sequence of a filtered space, first-page object and differential identifications, abutment isomorphism, and strong convergence on finite filtrations.
- `TopPair.HomologyPretheory.HₚDiskBoundaryPairIsoInt`, `TopPair.HomologyPretheory.isIso_homₚ_diskBoundaryPair_of_isIso_pUnit`: disk–sphere dimension shifting `K_{q + d}(D^d, S^{d - 1}) ≅ K_q(pt)` and comparison on Euclidean disk–boundary pairs.

**Sources**: [McCleary 2001](https://doi.org/10.1017/cbo9780511626289), *A User's Guide to Spectral Sequences*; [Eilenberg & Steenrod 1952](https://doi.org/10.1515/9781400877492), *Foundations of Algebraic Topology*


### Homological Spectral Sequence Collapse and Finite-Filtration Abutment

`PaperLib.AlgebraicTopology.SpectralSequence.HomologicalCollapse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SpectralSequence/HomologicalCollapse.lean) · 19 public theorems · 5 definitions · 558 lines

Single-column, single-row, and even-total-degree parity collapse criteria for general homological spectral sequences in an abelian category `C`, together with total-vanishing and single-column abutment theorems for finite increasing filtrations `F : ℤ → Subobject K` (`F a = ⊥`, `F b = ⊤`), and concrete `[Nontrivial]` `ModuleCat R` witnesses. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `CochainComplex.homologicalFiltrationSingleColumnAbutmentIso`: canonical single-column abutment isomorphism `E¹_{p₀, q} ≅ K.homology (-(p₀ + q))` for a finite increasing filtration.
- `CochainComplex.singleColumnStepFiltration`: step filtration concentrated at a single jump `p₀`.
- `CochainComplex.twoTermIdComplex`: two-term contractible cochain complex over `ModuleCat R`.
- `CochainComplex.twoStepAcyclicFiltration`: two-step finite filtration on `twoTermIdComplex R 0 ⊞ twoTermIdComplex R 1`.

**Main results**

- `CategoryTheory.SpectralSequence.isCollapsedFrom_homological_of_single_column`, `CategoryTheory.SpectralSequence.isCollapsedFrom_homological_of_single_row`, `CategoryTheory.SpectralSequence.isCollapsedFrom_homological_of_odd_total_isZero`: single-column, single-row, and even-total-degree parity collapse criteria for homological spectral sequences.
- `CochainComplex.isZero_homology_of_homologicalFiltration_firstPage_isZero`, `CochainComplex.isZero_homology_of_homologicalFiltration_firstPage_isZero_all`: total-degree and global `E¹`-vanishing theorems forcing homology vanishing and acyclicity.
- `CochainComplex.homologicalFiltration_singleColumn_isZero_homology_iff`, `CochainComplex.homologicalFiltration_singleColumn_exists_not_isZero_iff`: homology vanishing and nonvanishing equivalences under single-column concentration of `E¹`.
- `CochainComplex.homologicalFiltration_singleColumnStep_witness`, `CochainComplex.isZero_twoTermIdComplex_homology`, `CochainComplex.homologicalFiltration_acyclic_witness`: concrete `[Nontrivial]` `ModuleCat R` realizability and acyclicity results.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [McCleary 2001](https://doi.org/10.1017/cbo9780511626289), *A User's Guide to Spectral Sequences*


### The Mod-$2$ Bousfield–Kan Lambda Algebra and Exponential Dimension Bounds

`PaperLib.AlgebraicTopology.SpectralSequence.LambdaAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SpectralSequence/LambdaAlgebra.lean) · 90 public theorems · 23 definitions · 984 lines

This module develops the combinatorial and linear-algebraic foundations of the mod-$2$ Bousfield–Kan–Curtis lambda algebra $\Lambda$, its unstable and monomial-length filtrations $\Lambda(n)$ and $\Lambda^s$, its reduced complement $\tilde{\Lambda}$, its Adem relations and generator differential, and sharp composition-theoretic exponential dimension bounds:

1. **Allowable sequences, filtrations, and unique trailing-$\lambda_0$ decomposition**: `LambdaAlgebra.IsAllowableSeq` ($2 i_r \ge i_{r+1}$), `AllowableMonomial`, homological degree `seqDegree`, monomial length `seqLength`, unstable condition `IsUnstable` ($i_1 < n$), reduced condition `IsReduced` (not ending in $0$), strict positivity of all entries in reduced allowable sequences (`pos_of_mem_of_isAllowableSeq_of_isReduced`), and the canonical trailing-zero decomposition `splitTrailingZeros` ($I = J \mathbin{++} 0^k$ with $J$ reduced allowable).
2. **The $\mathbb{Z}/2$-vector space $\Lambda$, Adem relations, differential, and graded submodules**: `LambdaSpace := AllowableMonomial →₀ ZMod 2`, monomial basis elements `lambdaBasis`, degree-$i$ generators `lambdaGen`, Adem relation right-hand sides `lambdaAdemRHS`, generator differential `lambdaDiffGen` with low-degree evaluations, finite basis sets `reducedAllowableFinset` and `unstableAllowableFinset`, and graded submodules `reducedLambdaSubmodule` and `unstableLambdaSubmodule` with exact `Module.finrank` formulas.
3. **Exact composition injection and exponential dimension bounds**: injection from `reducedAllowableFinset q` into `Composition q`, yielding `#reducedAllowableFinset q ≤ 2 ^ (q - 1)` for $q \ge 1$, cumulative bounds `∑ j ∈ Icc 1 q, #reducedAllowableFinset j ≤ 2 ^ q - 1` and `∑ j ∈ range (q + 1), #reducedAllowableFinset j ≤ 2 ^ q`, and graded tensor product bounds `gradedTensorDim v q ≤ a * 2 ^ q` and `gradedTensorDimUpTo v q ≤ a * 2 ^ q ≤ a * 2 ^ (q + 1)` whenever $\sum_{i=0}^q v(i) \le a$.

**Main declarations**

- **Allowable sequences & trailing-zero factorization**: `LambdaAlgebra.IsAllowableSeq`, `AllowableMonomial`, `seqDegree`, `seqLength`, `IsUnstable`, `IsReduced`, `pos_of_mem_of_isAllowableSeq_of_isReduced`, `isReduced_iff_forall_pos_of_isAllowableSeq`, `splitTrailingZeros`, `splitTrailingZeros_spec`, `splitTrailingZeros_allowable`, `splitTrailingZeros_reduced`, `splitTrailingZeros_unique`, `seqDegree_splitTrailingZeros`, `seqLength_splitTrailingZeros`.
- **Lambda space, Adem relations, differential & graded submodules**: `LambdaAlgebra.LambdaSpace`, `lambdaBasis`, `lambdaUnit`, `lambdaGen`, `lambdaAdemRHS`, `lambdaDiffGen`, `lambdaDiffGen_zero`, `lambdaDiffGen_one`, `lambdaDiffGen_two`, `lambdaDiffGen_three`, `lambdaDiffGen_four`, `lambdaDiffGen_five`, `reducedAllowableFinset`, `unstableAllowableFinset`, `allowableLengthFinset`, `reducedLambdaSubmodule`, `finrank_reducedLambdaSubmodule`, `unstableLambdaSubmodule`, `finrank_unstableLambdaSubmodule`.
- **Exponential combinatorial bounds**: `LambdaAlgebra.reducedAllowableToComposition`, `card_reducedAllowableFinset_zero`, `card_reducedAllowableFinset_one`, `card_reducedAllowableFinset_two`, `card_reducedAllowableFinset_three`, `card_reducedAllowableFinset_le_two_pow_pred`, `card_reducedAllowableFinset_le_two_pow`, `card_reducedAllowablePosUpTo_le_two_pow_sub_one`, `card_reducedAllowablePosUpTo_le_two_pow`, `card_reducedAllowableUpTo_le_two_pow`, `gradedTensorDim`, `gradedTensorDimUpTo`, `gradedTensorDim_le_mul_two_pow`, `gradedTensorDimUpTo_le_mul_two_pow`, `gradedTensorDimUpTo_le_mul_two_pow_succ`.

**Sources**: [Ravenel 2003](https://doi.org/10.1090/chel/347), *Complex Cobordism and Stable Homotopy Groups of Spheres*; [McCleary 2001](https://doi.org/10.1017/cbo9780511626289), *A User's Guide to Spectral Sequences*; [Bousfield, Curtis, Kan et al. 1966](https://doi.org/10.1016/0040-9383(66)90024-3), *The mod-p lower central series and the Adams spectral sequence*; [Curtis 1971](https://doi.org/10.1016/0001-8708(71)90015-6), *Simplicial homotopy theory*


### Transgression Derivations and Divided-Power Cohomology Rings of Loop Spheres

`PaperLib.AlgebraicTopology.SpectralSequence.LoopSphereRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SpectralSequence/LoopSphereRing.lean) · 20 public theorems · 11 definitions · 647 lines

This module develops graded transgression derivations and the divided-power and exterior--divided-power algebra structure of the cohomology rings of loop spheres $\Omega S^{2m+1}$ and $\Omega S^{2m}$, together with the characteristic-zero versus prime-characteristic dichotomy:

1. **Graded transgression derivations**: `DividedPowerAlgebra.IsTransgressionDerivation` packages degree-$(-s)$ $R$-linear maps satisfying the Koszul graded Leibniz rule on $\mathbb{N}$-graded $R$-algebras, together with positive and negative `[Nontrivial R]` witnesses on $\Lambda_R(R)$.
2. **Odd-sphere divided-power law ($S^{2m+1}$)**: even-step ($s = 2m$) transgression derivations injective in positive multiples of $2m$ force $y_1 y_k = (k + 1) y_{k+1}$, $y_1^k = k!\, y_k$, and $y_k y_l = \binom{k+l}{k} y_{k+l}$, inducing $\Gamma_R(R) \simeq_R A$.
3. **Even-sphere exterior--divided-power law ($S^{2m}$)**: odd-step ($s = 2m - 1$) transgression derivations force $e_1 e_{2k} = e_{2k+1}$, $e_1 e_{2k+1} = 0$, and $e_{2k} e_{2l} = \binom{k+l}{k} e_{2(k+l)}$, inducing $\Lambda_R(R) \otimes_R \Gamma_R(R) \simeq_R A$.
4. **Rational polynomial equivalence versus modular nilpotence**: $R[X] \simeq_R \Gamma_R(R)$ over $\mathbb{Q}$-algebras, whereas $\gamma_1(1)^p = 0 \neq \gamma_p(1)$ in prime characteristic $p$.

**Main declarations**

- **Transgression derivations**: `DividedPowerAlgebra.IsTransgressionDerivation`, `isTransgressionDerivation_iff`, `IsTransgressionDerivation.map_one`, `IsTransgressionDerivation.map_algebraMap`, `exists_nontrivial_isTransgressionDerivation`, `exists_nontrivial_not_isTransgressionDerivation`.
- **Odd-sphere divided-power ring**: `DividedPowerAlgebra.evenTransgression_one_mul_eq_succ_nsmul`, `evenTransgression_one_pow_eq_factorial_nsmul`, `evenTransgression_mul_eq_choose_nsmul`, `evenTransgressionAlgEquiv`, `evenTransgressionAlgEquiv_dp`.
- **Even-sphere exterior--divided-power ring**: `DividedPowerAlgebra.oddTransgression_sq_eq_zero_of_koszul`, `mem_center_of_koszul_even`, `oddTransgression_mul_even_eq_succ`, `oddTransgression_mul_odd_eq_zero`, `oddTransgression_even_mul_even_eq_choose_nsmul`, `oddTransgression_two_mul_even_eq_succ_nsmul`, `oddTransgressionAlgEquiv`, `oddTransgressionAlgEquiv_tmul_ι_one`, `oddTransgressionAlgEquiv_one_tmul_dp`.
- **Characteristic dichotomy**: `DividedPowerAlgebra.polynomialAlgEquivDividedPowerAlgebra`, `polynomialAlgEquivDividedPowerAlgebra_X`, `dp_one_pow_charP_eq_zero`, `dp_one_ne_zero`.

**Sources**: Hatcher 2002, *Algebraic topology*; [McCleary 2001](https://doi.org/10.1017/cbo9780511626289), *A User's Guide to Spectral Sequences*; [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynomes et lois formelles en théorie des modules*; [Serre 1951](https://doi.org/10.2307/1969485), *Homologie Singuliere Des Espaces Fibres*


### The Čech–Mayer–Vietoris Five-Term Exact Sequence for Open Covers

`PaperLib.AlgebraicTopology.SpectralSequence.MayerVietoris` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SpectralSequence/MayerVietoris.lean) · 23 public theorems · 28 definitions · 1,303 lines

This module specializes the first-quadrant double-complex five-term exact sequence and degree-2 vanishing criterion from `PaperLib.AlgebraicTopology.SpectralSequence.DoubleComplex` to the ordered Čech–singular double complex `TauCeti.cechDoubleComplex U (ModuleCat.of R R)` of an open cover `U : ι → Opens X` indexed by a linearly ordered type `ι`, over an arbitrary unital ring `R`.

**Main declarations**

- `AlgebraicTopology.cechRowComplex`, `AlgebraicTopology.cechRowZeroComplexIsoNerveChains`, `AlgebraicTopology.cechRowZeroHomologyIsoNerveSingular`: nerve identification of `E¹_{•, 0}` and `E²_{p, 0}`.
- `AlgebraicTopology.cechE101IsoDirectSum`, `AlgebraicTopology.cechE111IsoDirectSum`, `AlgebraicTopology.cechPairDiff`, `AlgebraicTopology.cechCoverH1Map`, `AlgebraicTopology.cechCokerToH1`: explicit direct-sum identifications of `E¹_{0, 1}`, `E¹_{1, 1}`, `d¹`, and the cover inclusion map into `H_1(X; R)`.
- `AlgebraicTopology.cech_fiveTerm_exact_H2Nerve`, `AlgebraicTopology.cech_fiveTerm_exact_coker`, `AlgebraicTopology.cech_fiveTerm_exact_H1X`, `AlgebraicTopology.cech_fiveTerm_surjective_H1X`, `AlgebraicTopology.cechCokerSumH1IsoNerveH1`, `AlgebraicTopology.cech_surjective_sum_H1_of_nerve_H1_zero`, `AlgebraicTopology.cech_not_surjective_sum_H1_of_nerve_H1_nontrivial`, `AlgebraicTopology.cechKerCokerIsoNerveH2`, `AlgebraicTopology.cech_H2_eq_zero_of_rowZero_H2_zero`, `AlgebraicTopology.cech_H2_eq_zero`: Čech–Mayer–Vietoris five-term exact sequence and corollaries.

**Sources**: [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Mayer--Vietoris Cochain Exact Couple Bridge

`PaperLib.AlgebraicTopology.SpectralSequence.MayerVietorisCouple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SpectralSequence/MayerVietorisCouple.lean) · 95 public theorems · 29 definitions · 1,443 lines

Two-step bigraded cohomological exact couple attached to any short exact sequence of `ℕ`-indexed cochain complexes of `R`-modules, its `E₁`-to-`E₂` collapse and `E₂`-page kernel/cokernel identifications, functoriality, specialization to the simplicial Mayer--Vietoris cochain short exact sequence, splitting characterizations, and non-degenerate witnesses over `ℤ` under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`cochainDegreeHomology`, `cochainDegreeHomology_def`, `cochainDegreeHomology_ofNat`, `cochainDegreeHomology_natCast_add_one`, `cochainDegreeHomology_negSucc`, `isZero_cochainDegreeHomology_of_neg`, `cochainDegreeHomologyMap`, `cochainDegreeHomologyMap_def`, `cochainDegreeHomologyMap_ofNat`, `cochainDegreeHomologyMap_negSucc`, `cochainDegreeHomologyMap_id`, `cochainDegreeHomologyMap_comp`, `cochainDegreeHomologyMap_eqToHom`, `shortExactCoupleA`, `shortExactCoupleE`, `shortExactCoupleA_def`, `shortExactCoupleE_def`, `shortExactCoupleA_zero`, `shortExactCoupleA_one`, `shortExactCoupleA_negSucc`, `shortExactCoupleA_add_two`, `shortExactCoupleE_zero`, `shortExactCoupleE_one`, `shortExactCoupleE_negSucc`, `shortExactCoupleE_add_two`, `isZero_shortExactCoupleA_of_two_le`, `isZero_shortExactCoupleE_of_ne`, `shortExactCoupleI`, `shortExactCoupleI_def`, `shortExactCoupleI_one`, `shortExactCoupleI_add_two`, `shortExactCoupleJ`, `shortExactCoupleJ_def`, `shortExactCoupleJ_zero_nat_eq`, `shortExactCoupleJ_one`, `shortExactCoupleK`, `shortExactCoupleK_def`, `shortExactCoupleK_zero_ofNat`, `shortExactCoupleK_zero_negSucc`, `shortExactCoupleK_one` …

**Literature-linked results**

- *theorem, close match* — Massey exact-couple exactness triangle and `E₂`-collapse for the two-step cohomological exact couple of a short exact sequence of cochain complexes. (4 declarations; Massey 1952; Weibel 1994; Hatcher 2002)

**Sources**: [Massey 1952](https://doi.org/10.2307/1969805), *Exact Couples in Algebraic Topology (Parts I and II)*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; Hatcher 2002, *Algebraic topology*; [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*


### Motivic Effective Spectral Sequence Degrees, Collapse, and the Graded Five Lemma

`PaperLib.AlgebraicTopology.SpectralSequence.MotivicEffective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SpectralSequence/MotivicEffective.lean) · 58 public theorems · 13 definitions · 629 lines

This module provides reusable Layer 3 infrastructure for trigraded motivic effective spectral sequences over `ℤ × ℤ × ℤ` and graded long-exact-sequence comparisons:

1. **Trigraded motivic effective degrees (`MotivicEffective`)**: canonical coordinate projections `stem` (`s`), `adamsNovikovFiltration` (`f = 2q - s`), `motivicWeight` (`w`), `coweight` (`s - w`), and `effectiveFiltration` (`(s + f) / 2`), with parity theorems and full `@[simp]` APIs.
2. **Effective differential degree and degeneration (`ComplexShape.effective`, `CategoryTheory.SpectralSequence`)**: `MotivicEffective.diffDeg r = (-1, 2 * r + 1, 0)` satisfying `coweight (d + diffDeg r) = coweight d - 1`, `effectiveFiltration (d + diffDeg r) = effectiveFiltration d + r`, and parity preservation, together with specializations of `CategoryTheory.SpectralSequence.page_d_eq_zero_of_forall_isZero`, `pageXIsoOfLEOfIsZero`, and `IsCollapsedFrom` (including coweight-band and effective-filtration-band collapse).
3. **Graded Five Lemma (`AddMonoidHom`)**: pointwise and global five-lemma bijectivity for `κ`-indexed long exact sequences of additive groups with arbitrary shift `δ : κ`.
4. **Nontrivial and sharpness witnesses**: a concrete `ModuleCat ℤ` complex of shape `ComplexShape.effective 1` with active differential `d₁ : (4, 0, 2) ⟶ (3, 3, 2)`, `[Nontrivial]` homology and spectral sequence survival, plus a sharpness witness confirming why `diffDeg 1 = (-1, 3, 0)` and not `(-1, 1, 0)`.

**Main declarations**

- `MotivicEffective.stem`, `MotivicEffective.adamsNovikovFiltration`, `MotivicEffective.motivicWeight`, `MotivicEffective.coweight`, `MotivicEffective.effectiveFiltration`, `MotivicEffective.two_mul_effectiveFiltration_eq`, `MotivicEffective.adamsNovikovFiltration_eq_two_mul_effective_sub_stem`, `MotivicEffective.diffDeg`, `MotivicEffective.coweight_add_diffDeg`, `MotivicEffective.effectiveFiltration_add_diffDeg`, `MotivicEffective.parity_add_diffDeg`
- `ComplexShape.effective`, `CategoryTheory.SpectralSequence.page_d_effective_eq_zero_of_forall_isZero`, `CategoryTheory.SpectralSequence.pageXIsoOfNeighborsIsZero`, `CategoryTheory.SpectralSequence.isCollapsedFrom_effective_of_forall_isZero`, `CategoryTheory.SpectralSequence.pageXIsoOfCoweightNotMem`, `CategoryTheory.SpectralSequence.isCollapsedFrom_effective_of_coweight_not_mem`, `CategoryTheory.SpectralSequence.isCollapsedFrom_effective_of_effectiveFiltration_band`
- `AddMonoidHom.bijective_of_longExact`, `AddMonoidHom.forall_bijective_of_longExact`
- `MotivicEffective.witnessComplex`, `MotivicEffective.witnessSpectralSequence`, `MotivicEffective.witnessComplex_d_ne_zero`, `MotivicEffective.witnessComplex_homology_nontrivial`, `MotivicEffective.witnessSpectralSequence_survival`, `MotivicEffective.diffDeg_sharpness_witness`

**Sources**: [Ravenel 2003](https://doi.org/10.1090/chel/347), *Complex Cobordism and Stable Homotopy Groups of Spheres*; [McCleary 2001](https://doi.org/10.1017/cbo9780511626289), *A User's Guide to Spectral Sequences*; [Levine 2015](https://doi.org/10.2140/gt.2015.19.2691), *The Adams–Novikov spectral sequence and Voevodsky’s slice tower*; [Röndigs, Spitzweck & Østvær 2019](https://doi.org/10.4007/annals.2019.189.1.1), *The first stable homotopy groups of motivic spheres*; [Cartan & Eilenberg 1956](https://doi.org/10.1515/9781400883844), *Homological Algebra*


### Equivariant First-Page Naturality of the Homological Serre Spectral Sequence

`PaperLib.AlgebraicTopology.SpectralSequence.SerrePageNaturality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SpectralSequence/SerrePageNaturality.lean) · 3 public theorems · 4 definitions · 1,058 lines

For a Hurewicz fibration `p : E ⟶ B` with lifting function `Λ` over a simply-connected CW complex `B` and a cellular endomorphism `(φ, g)` satisfying `φ ≫ p = p ≫ g`, this module establishes naturality of the identification between the `q`-th row `k ↦ E¹_{k, q}` of the homological Serre spectral sequence and the tensored cellular chain complex `C_*(B; ℤ) ⊗_ℤ H_q(F; ℤ)`, together with compatibility on passage to `E²`-page homology.

**Main definitions**

- `preimageSkeletonPairMap`: morphism of preimage-skeleton pairs `(p⁻¹(X^k), p⁻¹(X^{k-1}))` induced by a cellular fibration endomorphism `(φ, g)`.
- `serreFirstPageRowMap`: chain map on `serreFirstPageRow p ℤ q` induced by `(φ, g)`.

**Main results**

- `serreFirstPageRowIso_naturality`: naturality of the chain isomorphism between `serreFirstPageRow p ℤ q` and `C_*(B; ℤ) ⊗_ℤ H_q(p⁻¹(b₀); ℤ)` under cellular endomorphisms `(φ, g)`.
- `serreFirstPageRowHomologyIsoSecondPage_naturality`: naturality of the isomorphism identifying the `k`-th homology of `serreFirstPageRow p ℤ q` with `E²_{k, q}`.

**Sources**: [Serre 1951](https://doi.org/10.2307/1969485), *Homologie Singuliere Des Espaces Fibres*; Hatcher 2002, *Algebraic topology*


### Two-Column Degeneration, the Wang Sequence, and Loop-Sphere Homology

`PaperLib.AlgebraicTopology.SpectralSequence.WangSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SpectralSequence/WangSequence.lean) · 31 public theorems · 30 definitions · 872 lines

This module develops two-column spectral sequence degeneration, the topological Wang long exact sequence for Serre fibrations over spheres, and the singular homology and cohomology modules of based loop spaces $\Omega S^{n+1}$:

1. **Algebraic two-column degeneration and Wang sequence**: two-column homological $E^2$ spectral sequences concentrated in columns $0$ and $d \ge 2$ degenerate outside page $d$ and splice across abutment short exact sequences into the algebraic Wang long exact sequence.
2. **Topological Wang long exact sequence**: for Serre fibrations $p : E \longrightarrow S^d$ ($d \ge 2$), the pair $(E, p^{-1}(x_0))$ vanishes in relative homology below degree $d$ and satisfies $H_{m+d}(E, p^{-1}(x_0); R) \cong H_m(p^{-1}(x_0); R)$, yielding low-degree fiber-inclusion isomorphisms and the exact Wang sequence in every degree.
3. **Loop-sphere homology and cohomology modules**: specializing to the contractible path-loop fibration of `TopCat.sphere (n + 1)` ($n \ge 1$) gives $H_m(\Omega S^{n+1}; R) \cong H_{m+n}(\Omega S^{n+1}; R)$ and closed-form homology and universal-coefficient cohomology.

**Main declarations**

- **Algebraic Wang sequence**: `CategoryTheory.SpectralSequence.twoColumn_page_d_eq_zero`, `twoColumnPageXIsoPageTwo`, `twoColumnPageXIsoPageSucc`, `twoColumnTransgression`, `twoColumnFourTermIn`, `twoColumnFourTermOut`, `twoColumn_exact_in_d`, `twoColumn_exact_d_out`, `twoColumnWangProj`, `twoColumnWangIncl`, `twoColumnWang_exact_abutment_left`, `twoColumnWang_exact_colD`, `twoColumnWang_exact_colZero`, `twoColumnWang_exact_abutment_right`.
- **Topological Wang sequence**: `TauCeti.TopCat.fiberSingularHomologyIsoOfPath`, `subsingleton_homotopyGroup_topCatSphere`, `isZero_singularHomology_preimage_sphere_singleton`, `preimageSphereSingletonSingularHomologyIso`, `isIso_singularHomologyMap_sphere_fiberι`, `epi_singularHomologyMap_sphere_fiberι`, `wangProj`, `wangDerivation`, `wang_exact_total`, `wang_exact_proj_derivation`, `wang_exact_derivation_fiberι`.
- **Loop spheres**: `TauCeti.TopCat.pathConnectedSpace_loopSpace_topCatSphere`, `loopSphereSingularHomologyPeriodIso`, `loopSphereSingularHomologyIsoOfDvd`, `isZero_loopSphereSingularHomology_of_not_dvd`, `loopSphereSingularCohomologyEquivOfDvd`, `isZero_loopSphereSingularCohomology_of_not_dvd`, `nontrivial_loopSphere_three_singularHomology_int`, `nontrivial_loopSphere_two_singularCohomology_int`.

**Sources**: [McCleary 2001](https://doi.org/10.1017/cbo9780511626289), *A User's Guide to Spectral Sequences*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Wang 1949](https://doi.org/10.1215/s0012-7094-49-01603-8), *The homology groups of the fibre bundles over a sphere*; [Serre 1951](https://doi.org/10.2307/1969485), *Homologie Singuliere Des Espaces Fibres*


