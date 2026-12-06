# Morse Theory

Area `PaperLib.AlgebraicTopology.MorseTheory` of DeepMind's PaperLib: 11 modules, 498 public theorems, 188 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BottTowerFibrationCohInterop/FibrationPullbackBridge` | 65 | Generalized Bott Tower Truncation Fibrations and Graded Cohomology Pullback Bridge |
| `DiscreteMorseCW` | 63 | Forman's Discrete Morse Theory: Simplicial, Regular CW, Collapse, and Homotopy Bridges |
| `DiscreteVectorField/CWRealization` | 13 | CW Complex Realization and Cohomology–Dual-Homology Isomorphism |
| `DiscreteVectorField/CellularComplex` | 96 | Finite Cellular Chain Complexes, Induced Subcomplexes, and Duality |
| `DiscreteVectorField/Operations` | 21 | Cohomology Generators, Duality, and Completion of HDVFs |
| `DiscreteVectorField/Reduction` | 70 | Chain Reductions, Homological Discrete Vector Fields, and Canonical (Co)Cycles |
| `DiscreteVectorField/SwapOperators` | 13 | Local Swap Operators `W` and `M` on Homological Discrete Vector Fields |
| `LocalHomologyMVInterop/LocalSingularHomologyExcisiveMVBridge` | 46 | Local Singular Homology and Excisive Mayer–Vietoris Bridge |
| `MorseBettiInequalities` | 28 | Discrete Morse Homology, Strong/Weak Morse Inequalities, and $\mathbb{RP}^2_6$ Witness |
| `MorsePolynomial/WeakStrongInequalities` | 38 | Morse Polynomials, Strong and Weak Morse Inequalities, and the Lacunary Principle |
| `SSetExcisionMVInterop/RelativeExcisionBridge` | 45 | Simplicial Relative Homology, Excision, and Mayer–Vietoris Bridge |

### Generalized Bott Tower Truncation Fibrations and Graded Cohomology Pullback Bridge

`PaperLib.AlgebraicTopology.MorseTheory.BottTowerFibrationCohInterop.FibrationPullbackBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/MorseTheory/BottTowerFibrationCohInterop/FibrationPullbackBridge.lean) · 65 public theorems · 13 definitions · 1,281 lines

This module bridges the smooth complex geometry of stage-truncation fibrations `GeneralizedBottManifold.truncateProj` on generalized Bott manifolds with the graded Borel–Hirzebruch cohomology ring `GeneralizedBottTower.BottCohomologyRing` over an arbitrary commutative ring $R$, establishing section–retraction dualities, graded injectivity, and even-degree Morse/Poincaré polynomial formulas under standard Lean axioms.

**Main declarations**

- **Geometric zero-section & stage-truncation retraction**: `truncateZeroSection`, `truncateZeroSection_mk`, `truncateProj_truncateZeroSection`, `truncateProj_comp_truncateZeroSection`, `truncateZeroSection_injective`, `truncateZeroSection_self`, `truncateZeroSection_comp`, `continuous_truncateZeroSection`, `truncateProjContMap`, `truncateZeroSectionContMap`, `truncateZeroSection_mem_bottAffineOpen`, `bottAffineChart_truncateZeroSection`, `contMDiff_truncateZeroSection`, `contMDiff_truncateZeroSection_real`, `subsingleton_bottManifold_zero`, `bottBasePoint`, `upperFiberZeroInclusion`, `truncateProj_upperFiberZeroInclusion`, `continuous_upperFiberZeroInclusion`, `upperFiberZeroInclusion_injective`.
- **Dual cohomology retractions, graded injectivity & contravariant tower duality**: `zeroStageCohomologyAlgEquiv`, `truncateCohomologyRetract`, `bottAugmentation_comp_truncateCohomology_simp`, `truncateCohomologyAlgHom_mem_bottHomogeneousSubmodule_iff`, `mem_range_truncateCohomologyAlgHom_iff`, `truncateCohomologyAlgHom_injective_graded`, `truncateProj_towerFunctor_section_retract`, `upperFiberCohomologyRestr`, `upperFiberCohomologyRestr_surjective`.
- **Homogeneous bases, Betti ranks & Poincaré polynomials**: `bottHomogeneousBasis`, `finrank_bottHomogeneousSubmodule`, `bottBetti`, `bottBetti_odd`, `bottBetti_two_mul`, `bottBetti_two_mul_eq_finrank`, `bottBetti_isBottTower_choose`, `bottPoincarePoly`, `bottPoincarePoly_coeff_eq_bottBetti`, `bottPoincarePoly_eq_prod`, `bottPoincarePoly_truncate_succ`, `bottTower_poincarePoly_prodOneAddT2_simp`, `bottTower_truncate_poincarePoly_prodOneAddT2`, `bottPoincarePoly_eval_one`, `bottPoincarePoly_eulerChar`.
- **Non-vacuity & sharpness witnesses**: `bottFibrationBridge_twoStage_witness`, `bottPoincarePoly_nonBott_threeStage_witness`.

**Literature-linked results**

- *theorem, close match* — Graded injectivity of stage-truncation pullback on Borel–Hirzebruch cohomology, vanishing of odd Betti numbers, and product formula for the Poincaré polynomial of generalized Bott manifolds. (5 declarations; Choi, Masuda & Suh 2009)

**Sources**: [Choi, Masuda & Suh 2009](https://doi.org/10.1090/s0002-9947-09-04970-8), *Topological classification of generalized Bott towers*; [Grossberg & Karshon 1994](https://doi.org/10.1215/s0012-7094-94-07602-3), *Bott towers, complete integrability, and the extended character of representations*


### Forman's Discrete Morse Theory: Simplicial, Regular CW, Collapse, and Homotopy Bridges

`PaperLib.AlgebraicTopology.MorseTheory.DiscreteMorseCW` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/MorseTheory/DiscreteMorseCW.lean) · 63 public theorems · 23 definitions · 1,497 lines

Unifies simplicial, precomplex, and regular-CW discrete Morse structures on weak simplicial realizations, proving Sublevel Collapse, Fundamental CW Homotopy Equivalence, and Sphere-Wedge theorems with sharp simplex-boundary witnesses under standard Lean axioms only.

**Main definitions**

- `toPreVectorField`, `discreteGradientFieldOfPreVectorField`, `discreteGradientFieldEquivPreGradient`, `sublevelComplex`: precomplex gradient bridge & `K(c)`.
- `CWCellPair`, `CWDiscreteVectorField`, `CWDiscreteMorseFunction`, `facePosetOrderIso`, `cellPairEquiv`, `toCWVectorField`, `discreteGradientFieldEquivAcyclicCW`, `discreteMorseEquivCW`, `sphereBasepoint`, `sphereWedge`: regular-CW Morse & wedge structures.

**Main results**

- `exists_isDiscreteMorse_iff_isGradient`, `isRegular_realizationCWComplex`, `realization_cwVectorField_isGradient_iff_isAcyclic`, `collapsesTo_realization_homotopyEquiv`, `sublevelComplex_collapsesTo_of_no_critical`, `exists_cwComplex_homotopyEquiv_of_isDiscreteMorse`, `exists_homotopyEquiv_sphereWedge_of_discreteGradientField`: realizability, collapse & CW thms.
- `simplexBoundary_exists_twoCell_cwComplex`, `not_isAcyclic_triangleCyclicPairs`: witnesses.

**Literature-linked results**

- *theorem, exact match* — Forman's acyclicity criterion for discrete gradient fields, sublevel collapse theorem, realization homotopy equivalence under elementary collapses, and simplex-boundary sphere-wedge witness. (5 declarations; Forman 1998; Forman 2002; Kozlov 2008)

**Sources**: [Forman 1998](https://doi.org/10.1006/aima.1997.1650), *Morse Theory for Cell Complexes*; [Forman 2002](https://openalex.org/W2101570837), *A User's Guide to Discrete Morse Theory*; [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Björner 1984](https://doi.org/10.1016/s0195-6698(84)80012-8), *Posets, Regular CW Complexes and Bruhat Order*


### CW Complex Realization and Cohomology–Dual-Homology Isomorphism

`PaperLib.AlgebraicTopology.MorseTheory.DiscreteVectorField.CWRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/MorseTheory/DiscreteVectorField/CWRealization.lean) · 13 public theorems · 9 definitions · 499 lines

This module connects finite Hausdorff CW complexes `(C, ∅)` from `Mathlib` and `TauCeti` to `PaperLib.AlgebraicTopology.CellularComplex F` via `TauCeti.universalCellularIncidence` and `Topology.RelCWComplex.Subcomplex.closure`, proves the identification between topological generated subcomplexes `Subcomplex.closure` and algebraic `CellularComplex.inducedSubcomplex`, and establishes the degree-reversing isomorphism `H^q(K) ≃ₗ[F] H_{n-q}(K^*)` for dual cellular complexes.

**Main declarations**

- `PaperLib.AlgebraicTopology.CellularComplex.ofCWComplex`: canonical finite cellular chain complex over `F` associated to any finite Hausdorff CW complex `(C, ∅)`.
- `PaperLib.AlgebraicTopology.CellularComplex.ofCWComplex_inducedSubcomplex_eq_closure`: exact cell-set agreement between `K.inducedSubcomplex A` and `RelCWComplex.Subcomplex.closure C (⋃ e ∈ A, ...)`.
- `PaperLib.AlgebraicTopology.CellularComplex.cohomologyDualEquiv`: canonical linear equivalence `K.Cohomology q ≃ₗ[F] K.dual.Homology (K.dimBound - q)` for `q ≤ K.dimBound`.

**Literature-linked results**

- *theorem, close match* — Nilpotency ∂ ∘ ∂ = 0 of the CW cellular boundary, agreement of induced subcomplexes with topological cell closures, and identification of dual cycles and boundaries with cocycles and coboundaries. (5 declarations; Forman 1998; Gonzalez-Lorenzo, Bac, Mari & Real 2017)

**Sources**: [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*; Hatcher 2002, *Algebraic topology*; [Forman 1998](https://doi.org/10.1006/aima.1997.1650), *Morse Theory for Cell Complexes*; [Gonzalez-Lorenzo, Bac, Mari & Real 2017](https://doi.org/10.1016/j.topol.2017.05.008), *Allowing cycles in discrete Morse theory*


### Finite Cellular Chain Complexes, Induced Subcomplexes, and Duality

`PaperLib.AlgebraicTopology.MorseTheory.DiscreteVectorField.CellularComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/MorseTheory/DiscreteVectorField/CellularComplex.lean) · 96 public theorems · 51 definitions · 1,487 lines

This module defines finite graded cellular chain complexes over a field `F`, their chain and cochain spaces, cell supports, bilinear evaluation pairings, cellular homology and cohomology spaces, cellular subcomplexes and generated subcomplexes `K(A)`, and dual complexes `(K^*, ∂^*)`.

**Main definitions**

- `PaperLib.AlgebraicTopology.CellularComplex`: finite graded cellular chain complex over a field `F` with boundary operator `∂_q` (`∂_q ∘ ∂_{q+1} = 0`) and graded face poset `faceOrder`.
- `PaperLib.AlgebraicTopology.CellularComplex.Chain`, `TotalCell`, `TotalChain`, `totalBoundary`, `coboundary`, `pairing`, `spanCells`, `projCells`, `inclCells`, `blockBoundaryDeg`, `blockBoundary`, `Homology`, `bettiNumber`, `Cohomology`, `coBettiNumber`.
- `PaperLib.AlgebraicTopology.CellularComplex.CellularSubcomplex`, `inducedSubcomplex`, `dual`: generated subcomplexes and dual complexes.

**Literature-linked results**

- *theorem, close match* — Adjointness of boundary and coboundary under the cell pairing, nilpotency δ ∘ δ = 0, minimality of closed-hull subcomplexes, and the dual cellular complex boundary identity. (4 declarations; Forman 1998; Gonzalez-Lorenzo, Bac, Mari & Real 2017)

**Sources**: [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*; Hatcher 2002, *Algebraic topology*; [Forman 1998](https://doi.org/10.1006/aima.1997.1650), *Morse Theory for Cell Complexes*; [Gonzalez-Lorenzo, Bac, Mari & Real 2017](https://doi.org/10.1016/j.topol.2017.05.008), *Allowing cycles in discrete Morse theory*


### Cohomology Generators, Duality, and Completion of HDVFs

`PaperLib.AlgebraicTopology.MorseTheory.DiscreteVectorField.Operations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/MorseTheory/DiscreteVectorField/Operations.lean) · 21 public theorems · 6 definitions · 1,416 lines

This module develops cohomology generators `(f_q^*(γ))_{γ ∈ C_q}`, the dual HDVF `(S^*, P^*, C^*)` on the dual complex `K.dual`, and completion of an HDVF on a subcomplex `L ≤ K` to a perfect HDVF on `K`.

**Main declarations**

- `PaperLib.AlgebraicTopology.CellularComplex.HDVF.coGenerator`: cohomology generator `f_q^*(γ) ∈ K_q`.
- `PaperLib.AlgebraicTopology.CellularComplex.HDVF.isCohomologyBasis_of_isPerfect`: in a perfect HDVF, `(f_q^*(γ))_{γ ∈ C_q}` is a `q`-cohomology basis of `K`.
- `PaperLib.AlgebraicTopology.CellularComplex.HDVF.dual` and `HDVF.dual_isPerfect`: dual HDVF `(S^*, P^*, C^*)` on `K.dual`, preserving perfection and exchanging primal cohomology with dual homology.
- `PaperLib.AlgebraicTopology.CellularComplex.HDVF.exists_perfect_extension` and `PaperLib.AlgebraicTopology.CellularComplex.exists_perfect`: completion of any HDVF on a subcomplex to a perfect HDVF on `K`, and unconditional existence of perfect HDVFs.

**Literature-linked results**

- *theorem, exact match* — Kronecker duality of canonical HDVF cycle and cocycle generators, cohomology basis theorem for perfect HDVFs, preservation of perfection under duality, and existence of a perfect HDVF on every finite cellular complex over a field. (5 declarations; Gonzalez-Lorenzo, Bac, Mari & Real 2017)

**Sources**: Hatcher 2002, *Algebraic topology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Gonzalez-Lorenzo, Bac, Mari & Real 2017](https://doi.org/10.1016/j.topol.2017.05.008), *Allowing cycles in discrete Morse theory*; [Forman 1998](https://doi.org/10.1006/aima.1997.1650), *Morse Theory for Cell Complexes*


### Chain Reductions, Homological Discrete Vector Fields, and Canonical (Co)Cycles

`PaperLib.AlgebraicTopology.MorseTheory.DiscreteVectorField.Reduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/MorseTheory/DiscreteVectorField/Reduction.lean) · 70 public theorems · 30 definitions · 1,369 lines

This module develops chain reductions between finite cellular chain complexes, homological discrete vector fields (HDVFs) `X = (P, S, C)` over a field `F`, the associated chain reduction onto the critical complex, the Betti number inequality and perfection criterion, the canonical cycle and cocycle maps `z_q` and `z^q` with their uniqueness characterizations, and the equality of Betti and co-Betti numbers over a field.

**Main declarations**

- `PaperLib.AlgebraicTopology.CellularComplex.ChainReduction`: chain reduction `(f, g, h)` between two cellular chain complexes, inducing `homologyEquiv : K.Homology q ≃ₗ[F] L.Homology q` and, when perfect, `perfectHomologyEquiv` and `isHomologyBasis_of_isPerfect`.
- `PaperLib.AlgebraicTopology.CellularComplex.HDVF`: homological discrete vector field `X = (P, S, C)` partitioning the cells of `K` with invertible restricted boundary blocks `∂_{S_{q+1}, P_q}`.
- `PaperLib.AlgebraicTopology.CellularComplex.HDVF.criticalComplex` and `HDVF.toReduction`: the reduced cellular chain complex `(Span C, d)` and its associated chain reduction.
- `PaperLib.AlgebraicTopology.CellularComplex.HDVF.IsPerfect`, `HDVF.bettiNumber_le`, `HDVF.isPerfect_iff_bettiNumber_eq`, `HDVF.isHomologyBasis_of_isPerfect`: perfection characterization and induced homology bases.
- `PaperLib.AlgebraicTopology.CellularComplex.HDVF.canonicalCycle` and `HDVF.canonicalCocycle`: the canonical cycle and cocycle maps `z_q = id - h_{q-1} ∂_q` and `z^q = id - h_q^* ∂_{q+1}^*`, with uniqueness theorems `HDVF.eq_canonicalCycle_of_isPerfect` and `HDVF.eq_canonicalCocycle_of_isPerfect`.

**Literature-linked results**

- *theorem, exact match* — Canonical cycle and cocycle characterizations and homology basis theorems for perfect chain reductions and homological discrete vector fields. (5 declarations; Gonzalez-Lorenzo, Bac, Mari & Real 2017; Rubio & Sergeraert 2002)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; Hatcher 2002, *Algebraic topology*; [Gonzalez-Lorenzo, Bac, Mari & Real 2017](https://doi.org/10.1016/j.topol.2017.05.008), *Allowing cycles in discrete Morse theory*; [Rubio & Sergeraert 2002](https://doi.org/10.1016/s0007-4497(02)01119-3), *Constructive algebraic topology*; [Forman 1998](https://doi.org/10.1006/aima.1997.1650), *Morse Theory for Cell Complexes*


### Local Swap Operators `W` and `M` on Homological Discrete Vector Fields

`PaperLib.AlgebraicTopology.MorseTheory.DiscreteVectorField.SwapOperators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/MorseTheory/DiscreteVectorField/SwapOperators.lean) · 13 public theorems · 4 definitions · 881 lines

This module defines the local secondary/critical (`W_Σ^Γ X`) and primary/critical (`M_Π^Γ X`) swap operators on a homological discrete vector field `X = (P, S, C)`, proves exact bijectivity criteria (`HDVF.isValidW_iff` and `HDVF.isValidM_iff`) characterizing when a swap produces a valid HDVF, and proves that valid `W` and `M` swaps preserve perfection.

**Main declarations**

- `PaperLib.AlgebraicTopology.CellularComplex.HDVF.isValidW_iff`: `W_Σ^Γ X` is an HDVF iff `j_Σ ∘ g ∘ i_Γ` is bijective in every degree.
- `PaperLib.AlgebraicTopology.CellularComplex.HDVF.wOp`: the valid HDVF `W_Σ^Γ X`.
- `PaperLib.AlgebraicTopology.CellularComplex.HDVF.wOp_isPerfect`: perfection preservation under `W`.
- `PaperLib.AlgebraicTopology.CellularComplex.HDVF.isValidM_iff`: `M_Π^Γ X` is an HDVF iff `j_Γ ∘ f ∘ i_Π` is bijective in every degree.
- `PaperLib.AlgebraicTopology.CellularComplex.HDVF.mOp`: the valid HDVF `M_Π^Γ X`.
- `PaperLib.AlgebraicTopology.CellularComplex.HDVF.mOp_isPerfect`: perfection preservation under `M`.

**Literature-linked results**

- *theorem, exact match* — Necessary and sufficient block-bijectivity criteria for valid W and M swaps and preservation of perfection under wOp and mOp. (4 declarations; Gonzalez-Lorenzo, Bac, Mari & Real 2017)

**Sources**: [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*; Hatcher 2002, *Algebraic topology*; [Gonzalez-Lorenzo, Bac, Mari & Real 2017](https://doi.org/10.1016/j.topol.2017.05.008), *Allowing cycles in discrete Morse theory*


### Local Singular Homology and Excisive Mayer–Vietoris Bridge

`PaperLib.AlgebraicTopology.MorseTheory.LocalHomologyMVInterop.LocalSingularHomologyExcisiveMVBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/MorseTheory/LocalHomologyMVInterop/LocalSingularHomologyExcisiveMVBridge.lean) · 46 public theorems · 15 definitions · 1,314 lines

This module establishes an add-only excisive small-chain approximation and excisive Mayer–Vietoris long exact sequence for covers whose interiors cover the ambient space, proves agreement with `TopCat.mayerVietorisδ` on open covers, and bridges this excisive Mayer–Vietoris calculus with punctured-neighborhood local singular homology (`TauCeti.singularHomologyComplSingletonIsoOfChart`, `TauCeti.singularHomologyComplSingletonIso`, `TauCeti.singularHomologyComplSingletonIsoOfFinrankEq`, `TauCeti.singularHomologyComplSingletonIsoOfFinrankEqZero`, `TauCeti.isIso_singularHomologyMap_compl_of_chart`). All results are proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`excisiveCoverChainHomotopyEquiv`, `excisiveCoverRetraction`, `excisiveCoverHomologyIso`, `isIso_homologyMap_smallSingularChainι_of_interior_cover`, `excisiveCoverMayerVietorisδ`, `excisiveCoverMayerVietorisδ_eq_mayerVietorisδ`, `excisiveCoverMayerVietoris_exact₁`, `excisiveCoverMayerVietoris_exact₂`, `excisiveCoverMayerVietoris_exact₃`, `epi_excisiveCoverMayerVietorisFromBiprod_zero`, `isIso_mayerVietorisToBiprod_of_interior_cover`, `excisiveCoverMayerVietorisIso`, `mayerVietorisToBiprod_inclusion_naturality`, `interior_union_compl_eq_univ_of_isClosed_subset`, `interior_union_compl_singleton_eq_univ`, `chart_source_compl_singleton_interior_cover`, `chart_source_compl_singleton_iUnion_interior`, `chart_source_compl_symm_image_interior_cover`, `chartComplSmallSingularRetraction`, `chartComplSmallSingularChainHomotopyEquiv`, `chartComplSmallSingularHomologyIso`, `interToInterPairSnd`, `excisiveCoverMayerVietorisδ_eq_pairδ`, `excisiveCoverMayerVietorisδ_inclusion_naturality`, `excisionMap_chart_singularHomologyδ_naturality`, `puncturedChartToComplHom`, `singularHomologyComplSingletonIsoOfChart_δ_comm`, `excisiveCoverMayerVietorisδ_comp_puncturedChart`, `localHomologyCompl_excisiveMV_boundary`, `chartCompl_excisiveMV_exact₁`, `chartCompl_excisiveMV_exact₂`, `chartCompl_excisiveMV_exact₃`, `chartCompl_excisiveMV_epi_zero`, `chartComplExcisiveMVBiprodIso`, `euclideanComplExcisiveMVBiprodIso`, `euclideanContractibleExcisiveMVComplIso`, `localHomologyHomeomorphIso`, `localHomology_homeomorph_naturality`, `localHomology_twoSided_homeomorph_naturality`, `localHomologyComplSingletonIso_homeomorph_naturality` …

**Literature-linked results**

- *theorem, close match* — Barycentric small-chain isomorphism, exactness of the excisive Mayer–Vietoris sequence, and naturality of punctured-neighborhood local singular homology. (5 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*


### Discrete Morse Homology, Strong/Weak Morse Inequalities, and $\mathbb{RP}^2_6$ Witness

`PaperLib.AlgebraicTopology.MorseTheory.MorseBettiInequalities` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/MorseTheory/MorseBettiInequalities.lean) · 28 public theorems · 15 definitions · 1,122 lines

Develops Forman's homological discrete Morse theory under standard Lean axioms only:

1. **Discrete Morse homology and Morse inequalities**: canonical homology isomorphisms to ordered simplicial homology and singular homology of `|K|`, the signed gradient-path boundary formula, strong and weak discrete Morse inequalities, and the Morse Euler characteristic identities.
2. **Rank criterion for Hasse gradient acyclicity**: a strict-descent rank function on faces certifies acyclicity of the modified Hasse digraph of a simplicial matching.
3. **Six-vertex $\mathbb{RP}^2_6$ witness**: an optimal three-cell discrete gradient field on $\mathbb{RP}^2_6$ with $c_0 = c_1 = c_2 = 1$, explicit Morse differentials ($\partial_1 = 0$, $\partial_2 = \cdot 2$), integral Morse homology ($\mathbb{Z}$, $\mathbb{Z}/2\mathbb{Z}$, $0$), and Betti numbers over $\mathbb{Z}/2\mathbb{Z}$ (attaining equality in the weak Morse inequalities) and over $\mathbb{Q}$ (strict inequalities $b_1 < c_1$, $b_2 < c_2$).

**Main definitions**

- `PaperLib.AlgebraicTopology.MorseBettiInequalities.criticalCount`: number of $V$-critical $q$-simplices of `K`.
- `PaperLib.AlgebraicTopology.MorseBettiInequalities.discreteMorseHomologyIso`, `PaperLib.AlgebraicTopology.MorseBettiInequalities.discreteMorseSingularHomologyIso`: canonical isomorphisms from discrete Morse homology to ordered simplicial homology and singular homology of `|K|`.
- `PaperLib.AlgebraicTopology.MorseBettiInequalities.rp2SixRawPairs`, `PaperLib.AlgebraicTopology.MorseBettiInequalities.rp2SixGradientField`, `PaperLib.AlgebraicTopology.MorseBettiInequalities.rp2SixCrit0`, `PaperLib.AlgebraicTopology.MorseBettiInequalities.rp2SixCrit1`, `PaperLib.AlgebraicTopology.MorseBettiInequalities.rp2SixCrit2`: optimal three-cell discrete gradient field on $\mathbb{RP}^2_6$.

**Main results**

- `PaperLib.AlgebraicTopology.MorseBettiInequalities.morseBoundaryLinear_single_apply_eq_sum_paths`: signed gradient-path formula for Forman's discrete Morse boundary map.
- `PaperLib.AlgebraicTopology.MorseBettiInequalities.finrank_morseChain_eq_criticalCount`, `PaperLib.AlgebraicTopology.MorseBettiInequalities.finrank_discreteMorseHomology_eq_bettiNumber`: Morse chain rank and homology dimension identities over a division ring.
- `PaperLib.AlgebraicTopology.MorseBettiInequalities.strong_discrete_morse_inequality`, `PaperLib.AlgebraicTopology.MorseBettiInequalities.weak_discrete_morse_inequality`: strong and weak discrete Morse inequalities.
- `PaperLib.AlgebraicTopology.MorseBettiInequalities.eulerChar_eq_sum_criticalCount`, `PaperLib.AlgebraicTopology.MorseBettiInequalities.eulerChar_eq_finsum_criticalCount`: discrete Morse Euler characteristic identities.
- `PaperLib.AlgebraicTopology.MorseBettiInequalities.isAcyclic_hasseGradientDigraph_of_rank`: strict-descent rank criterion for Hasse gradient digraph acyclicity.
- `PaperLib.AlgebraicTopology.MorseBettiInequalities.rp2Six_morseHomology_int_zero`, `PaperLib.AlgebraicTopology.MorseBettiInequalities.rp2Six_morseHomology_int_one`, `PaperLib.AlgebraicTopology.MorseBettiInequalities.rp2Six_morseHomology_int_two_isZero`, `PaperLib.AlgebraicTopology.MorseBettiInequalities.bettiNumber_rp2Six_zmod2`, `PaperLib.AlgebraicTopology.MorseBettiInequalities.bettiNumber_rp2Six_rat`: integral Morse homology and Betti numbers of $\mathbb{RP}^2_6$ over $\mathbb{Z}/2\mathbb{Z}$ and $\mathbb{Q}$.

**Literature-linked results**

- *theorem, exact match* — Discrete Morse homology isomorphism, gradient-path boundary formula, strong and weak Morse inequalities, and Euler characteristic identity. (6 declarations; Forman 1998; Forman 2002; Milnor 1963)

**Sources**: [Forman 1998](https://doi.org/10.1006/aima.1997.1650), *Morse Theory for Cell Complexes*; [Forman 2002](https://openalex.org/W2101570837), *A User's Guide to Discrete Morse Theory*; [Milnor 1963](https://doi.org/10.1515/9781400881802), *Morse Theory*; [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*


### Morse Polynomials, Strong and Weak Morse Inequalities, and the Lacunary Principle

`PaperLib.AlgebraicTopology.MorseTheory.MorsePolynomial.WeakStrongInequalities` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/MorseTheory/MorsePolynomial/WeakStrongInequalities.lean) · 38 public theorems · 5 definitions · 1,131 lines

This module develops a unified algebraic and geometric theory of Morse polynomials and Poincaré polynomials over `ℕ[X]` and `ℤ[X]`, extending the canonical `TauCeti` singular homology and Morse-theoretic infrastructure under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.AlgebraicTopology.MorsePoly.morsePolynomial`: the degree-`n` Morse polynomial `∑ i ≤ n, c i · X ^ i` in `ℕ[X]` associated with a sequence of critical counts `c : ℕ → ℕ`.
- `PaperLib.AlgebraicTopology.MorsePoly.poincarePolynomial`: the degree-`n` Poincaré polynomial `∑ i ≤ n, b i · X ^ i` in `ℕ[X]` associated with a sequence of Betti numbers `b : ℕ → ℕ`.
- `PaperLib.AlgebraicTopology.MorsePoly.eulerCharacteristic`: the alternating sum `∑ i ≤ n, (-1) ^ i * b i` in `ℤ`.
- `PaperLib.AlgebraicTopology.MorsePoly.manifoldMorsePolynomial`: the Morse polynomial of a function `f` on a smooth manifold `M`, encoding critical point counts by Morse index up to `dim M`.
- `PaperLib.AlgebraicTopology.MorsePoly.manifoldPoincarePolynomial`: the Poincaré polynomial of a topological space `M` with coefficients in a division ring `k`.

**Main results**

- `PaperLib.AlgebraicTopology.MorsePoly.triple_poincare_subadditive_polynomial`, `PaperLib.AlgebraicTopology.MorsePoly.filtration_poincare_subadditive_polynomial`, and `PaperLib.AlgebraicTopology.MorsePoly.filtration_handle_morse_polynomial`: subadditivity of Poincaré polynomials across exact singular-homology triangles of topological triples and filtered pairs `(A_{j+1}, A_j)`, with quotient polynomial coefficients given explicitly by ranks of connecting homomorphisms `δ`.
- `PaperLib.AlgebraicTopology.MorsePoly.strong_morse_polynomial_factorization` and `PaperLib.AlgebraicTopology.MorsePoly.strong_morse_polynomial_factorization_int`: the **Strong Morse Polynomial Identity** `M_f(t) = P_M(t) + (1 + t) Q(t)` with `Q ∈ ℕ[X]` for any Morse function on a compact boundaryless smooth manifold `M`.
- `PaperLib.AlgebraicTopology.MorsePoly.strong_morse_alternating_le`: all **Strong Alternating Morse Inequalities** `∑_{j ≤ m} (-1)^{m - j} b_j ≤ ∑_{j ≤ m} (-1)^{m - j} c_j`.
- `PaperLib.AlgebraicTopology.MorsePoly.weak_morse_betti_le` and `PaperLib.AlgebraicTopology.MorsePoly.weak_morse_total_betti_le`: the **Weak Morse Inequalities** `b_j ≤ c_j` and `∑_{j ≤ n} b_j ≤ totalCriticalCount`.
- `PaperLib.AlgebraicTopology.MorsePoly.morse_alternating_euler_eq`: the exact **Morse–Euler Identity** `∑ (-1)^j c_j = χ(M)` obtained by evaluating at `t = -1`.
- `PaperLib.AlgebraicTopology.MorsePoly.morse_lacunary_even_collapse`: **Morse's Lacunary Principle** (`Q = 0` and `b_j = c_j` identically whenever no two critical indices differ by `1`, in particular when all critical indices are even).
- `PaperLib.AlgebraicTopology.MorsePoly.reeb_two_criticalPts_betti`: **Reeb's two-critical-point Betti corollary** showing that a compact boundaryless manifold of positive dimension carrying a Morse function with exactly two critical points has the Betti numbers and Poincaré polynomial of `S^d`.

**Sources**: [Milnor 1963](https://doi.org/10.1515/9781400881802), *Morse Theory*; Hatcher 2002, *Algebraic topology*


### Simplicial Relative Homology, Excision, and Mayer–Vietoris Bridge

`PaperLib.AlgebraicTopology.MorseTheory.SSetExcisionMVInterop.RelativeExcisionBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/MorseTheory/SSetExcisionMVInterop/RelativeExcisionBridge.lean) · 45 public theorems · 17 definitions · 1,381 lines

This module bridges TauCeti's simplicial homology excision (`TauCeti.AlgebraicTopology.SimplicialSet.Homology.Excision`), relative pair long exact sequences (`TauCeti.AlgebraicTopology.SimplicialSet.Homology.Relative.Basic`), absolute and relative Mayer–Vietoris sequences (`TauCeti.AlgebraicTopology.SimplicialSet.Homology.MayerVietoris`, `TauCeti.AlgebraicTopology.SimplicialSet.Homology.Relative.MayerVietoris`), and the Euler–Poincaré characteristic of finite simplicial sets (`TauCeti.Algebra.Homology.EulerCharacteristic.ChainComplex`).

**Main declarations**

- `AlgebraicTopology.SSetExcisionMVInterop.subcomplexUnionPair`, `AlgebraicTopology.SSetExcisionMVInterop.subcomplexUnionExcisionMap`, `AlgebraicTopology.SSetExcisionMVInterop.excisionUnionIso`: unconditional excision isomorphism `(A, A ∩ B) ⟶ (A ∪ B, B)` for arbitrary subcomplexes `A, B : X.Subcomplex`, together with comparison `excisionShortComplexMap` when `A ⊔ B = ⊤`.
- `AlgebraicTopology.SSetExcisionMVInterop.excisionMap_connectingNatTrans_comm`: naturality commutativity of the relative connecting transformation `SSetPair.homologyδNatTrans` along `SSet.Subcomplex.excisionMap A B`, plus the inverse form under `A ⊔ B = ⊤`.
- `AlgebraicTopology.SSetExcisionMVInterop.mayerVietoris_relativeHomology_factor`, `AlgebraicTopology.SSetExcisionMVInterop.mayerVietorisδ_eq_excision`: exact factorization of the Mayer–Vietoris connecting morphism `SSet.mayerVietorisδ` through relative homology and excision, unconditionally for `(A ⊓ B, A, B, A ⊔ B)` and against `B.pair` when `A ⊔ B = ⊤`.
- `AlgebraicTopology.SSetExcisionMVInterop.retractPairRelativeChainSplitting`, `AlgebraicTopology.SSetExcisionMVInterop.retractPair_relativeHomology_splits`: chain-level and homology-level splittings of `0 ⟶ Hₙ(P.left) ⟶ Hₙ(P.right) ⟶ Hₙ(P) ⟶ 0` whenever `P : SSetPair.{w}` admits a simplicial retraction `r : P.right ⟶ P.left`.
- `AlgebraicTopology.SSetExcisionMVInterop.subcomplexUnion_eulerCharacteristic_add`, `AlgebraicTopology.SSetExcisionMVInterop.mayerVietoris_eulerCharacteristic_add`: inclusion– exclusion additivity `χ(A ∪ B) + χ(A ∩ B) = χ(A) + χ(B)` for homology Euler characteristics of finite simplicial subcomplexes with finite-dimensional division-ring coefficients, and `deltaTwoBoundaryPair_witness` on `∂Δ[2]`.

**Literature-linked results**

- *theorem, close match* — Simplicial excision, compatibility of Mayer–Vietoris boundary with relative excision, splitting of relative homology for retracts, and inclusion–exclusion additivity of Euler characteristic. (4 declarations; Hatcher 2002)

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; Hatcher 2002, *Algebraic topology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


