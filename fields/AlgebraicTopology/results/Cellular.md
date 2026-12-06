# Cellular

Area `PaperLib.AlgebraicTopology.Cellular` of DeepMind's PaperLib: 30 modules, 1,461 public theorems, 521 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Bockstein` | 10 | The Cellular Bockstein Long Exact Sequence |
| `Cochain` | 60 | Cellular Cochains, Transpose Coboundary, Universal Coefficients, and Real Projective Cohomology |
| `CochainLift` | 95 | Canonical Integer Lifts and Coboundary-Fixing Cochains on the Cubic Lattice |
| `Coefficients` | 22 | Coefficient Functoriality of Cellular Chain Complexes |
| `ComplexGrassmannian` | 18 | Cellular Homology, Singular Cohomology, and Euler Characteristic of the Complex Grassmannian |
| `Cosheaf/Basic` | 41 | Cellular Cosheaves on Simple Graphs, Boundary Maps, and Cosheaf Homology |
| `Cosheaf/ExactSequence` | 16 | Short Exact Sequences of Cellular Cosheaves and Six-Term Homology Sequence |
| `Cosheaf/SimplicialComplex` | 61 | Cellular Cosheaves on Abstract Simplicial Precomplexes |
| `CubicLattice` | 198 | Cubic Lattice Cellular Chains, Cochains, Half-Translations, and Higher Cup Products |
| `CubicalSet/Acyclicity` | 24 | Acyclicity of Elementary Cubes, Cubical Mayer–Vietoris, and Star-Shaped Cubical Sets |
| `CubicalSet/Basic` | 17 | Cubical Sets in Euclidean Space: Closure, Canonical Cube Sets, and Connectedness |
| `CubicalSet/Defs` | 81 | Elementary Intervals and Elementary Cubes in Euclidean Space |
| `CubicalSet/Homology` | 45 | Kaczyński–Mischaikow–Mrozek Cubical Chain Complex, Homology, and Acyclicity |
| `CubicalSet/Realization` | 40 | Geometric Realization of Combinatorial Cubical Complexes in Euclidean Space |
| `DimensionBound` | 53 | Cellular Dimension Bounds, Equivariant Cover Coinvariants, and Asphericity Obstructions |
| `EulerPoincareKunneth` | 56 | Cellular Euler--Poincaré, Mayer--Vietoris, Künneth, and Universal Coefficient Theorems |
| `GraphSheaf` | 80 | Cellular Sheaves on Oriented Graphs, Sheaf Laplacian, and Hodge Theorem |
| `IncidenceIntegrality` | 11 | Ring-Homomorphism Invariance and Universal Integrality of Cellular Incidence Numbers |
| `IncidenceSign` | 20 | Combinatorial Incidence-Sign Orientations, Gauge Rigidity, and Poset Reconstruction |
| `MayerVietoris` | 29 | Cellular Excision and the Cellular Mayer–Vietoris Sequence for Subcomplexes |
| `MinimalSpace` | 45 | Minimal CW Complexes and Minimal Topological Spaces |
| `ModuleChains` | 11 | Coordinate Presentation and Tensor Base Change of Module-Valued Cellular Chains |
| `PolygonalComplexHomology` | 91 | Cellular Chain Complex, First Homology, and Universal Coefficients for Polygonal Complexes |
| `QuaternionicProjectiveSpace` | 28 | Singular Homology, Additive Cohomology, Euler Characteristic, and Rigidity of `HPⁿ` |
| `RegularIncidence` | 37 | Signed Incidence Calculus and Codimension-Two Pairing on Regular CW Complexes |
| `ReidemeisterTorsion/CochainScaling` | 50 | Differential Scaling and Cochain Conversion of Reidemeister Torsion |
| `ReidemeisterTorsion/FoxJacobian` | 57 | Fox Jacobian Matrices, Reidemeister–Schreier Cyclic Coverings, and Linear Pencils |
| `SheafDiffusion` | 82 | Cellular Sheaf Heat Flow, Spectral Gaps, and Subspace-Restricted Diffusion |
| `Subcomplex` | 51 | Subcomplex Cellular Chains, Incidence Rigidity, and Relative Quotient Splitting |
| `Twisted` | 32 | Twisted Cellular Homology, Twisted Euler–Poincaré, and 2-Skeleton Invariance |

### The Cellular Bockstein Long Exact Sequence

`PaperLib.AlgebraicTopology.Cellular.Bockstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/Bockstein.lean) · 10 public theorems · 5 definitions · 342 lines

This module proves that in an abelian category satisfying Grothendieck's `AB4` axiom, every short exact sequence of coefficient objects induces a short exact sequence of cellular chain complexes, yielding the cellular Bockstein connecting homomorphisms and long exact homology sequence natural with respect to cellular maps and morphisms of short exact coefficient sequences. As an example on two-dimensional real projective space `ℝP²`, it shows that the cellular differential `d_2` is nonzero over `ℤ` yet zero over `ℤ/2ℤ`, and that the degree-`2` cellular Bockstein homomorphism for `0 ⟶ ℤ ⟶ ℤ ⟶ ℤ/2ℤ ⟶ 0` is an isomorphism between nontrivial two-element modules.

**Main declarations**

- `TauCeti.cellularChainComplexCoeffShortComplex`, `TauCeti.shortExact_cellularChainComplexCoeffShortComplex`: short exactness of cellular chain complexes associated to short exact coefficient sequences in `AB4` abelian categories.
- `TauCeti.cellularHomologyBockstein`, `TauCeti.comp_cellularHomologyBockstein`, `TauCeti.cellularHomologyBockstein_comp`, `TauCeti.cellularHomologyBockstein_exact₁`, `TauCeti.cellularHomologyBockstein_exact₂`, `TauCeti.cellularHomologyBockstein_exact₃`, `TauCeti.cellularHomologyBockstein_naturality`, `TauCeti.cellularHomologyBockstein_coeff_naturality`: cellular Bockstein connecting homomorphisms, long exactness, and naturality.
- `TauCeti.intModTwoShortComplex`, `TauCeti.intModTwoShortComplex_shortExact`, `TauCeti.RealProjectiveSpace.instNontrivialRealProjectiveSpaceTwo`, `TauCeti.RealProjectiveSpace.cellularChainComplex_d_two_one_int_ne_zero`, `TauCeti.RealProjectiveSpace.cellularChainComplex_d_two_one_zmod_two_eq_zero`, `TauCeti.RealProjectiveSpace.cellularHomologyOneIntLinearEquiv`, `TauCeti.RealProjectiveSpace.cellularHomologyTwoModTwoLinearEquiv`, `TauCeti.RealProjectiveSpace.nontrivial_cellularHomology_one_int`, `TauCeti.RealProjectiveSpace.nontrivial_cellularHomology_two_mod_two`, `TauCeti.RealProjectiveSpace.isIso_cellularHomologyBockstein_two_mod_two`: `ℝP²` computation of the mod-`2` Bockstein isomorphism.

**Literature-linked results**

- *theorem, exact match* — Exactness and naturality of the cellular Bockstein long exact sequence, instantiated by the isomorphism `β : H₂(ℝP²; ℤ/2) → H₁(ℝP²; ℤ)`. (6 declarations; Hatcher 2002; Spanier 1990; Weibel 1994)

**Sources**: Hatcher 2002, *Algebraic topology*; [Spanier 1990](https://openalex.org/W3107709063), *Algebraic Topology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Dold 1972](https://doi.org/10.1007/978-3-662-00756-3), *Lectures on Algebraic Topology*


### Cellular Cochains, Transpose Coboundary, Universal Coefficients, and Real Projective Cohomology

`PaperLib.AlgebraicTopology.Cellular.Cochain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/Cochain.lean) · 60 public theorems · 37 definitions · 1,056 lines

Dualizing `TauCeti.cellularChainComplex` of a relative CW complex `(C, D)` yields `TauCeti.cellularCochainComplex` and `TauCeti.cellularCohomology`. Finite support of `TauCeti.cellularBoundaryColumn` makes `TauCeti.cellularCoboundary` square-zero on `cell C n → M`, identifying cellular cochains with `TauCeti.cellularCoordCochainComplex` and comparing cellular and singular cohomology via Kronecker evaluation and universal coefficients, including `ℝPᴺ`.

**Main declarations**

- `TauCeti.cellularCochainComplex`, `TauCeti.cellularCohomology`, `TauCeti.cellularCoboundary`, `TauCeti.cellularCochainComplexMap`, `TauCeti.cellularCohomologyMap`, `TauCeti.cellularCoordCochainComplex`, `TauCeti.cellularCochainComplexIsoCoord`, `TauCeti.cellularCohomologyCoordEquiv`.
- `TauCeti.projective_cellularChainGroup`, `TauCeti.projective_cellularChainComplex_X`, `TauCeti.cellularKronecker`, `TauCeti.cellularKroneckerEquivOfInjective`, `TauCeti.cellularKroneckerEquivOfProjectiveLT`, `TauCeti.cellularExtToCohomology`, `TauCeti.cellularKroneckerSection`, `TauCeti.cellularUniversalCoefficientEquiv`.
- `TauCeti.cellularSingularCohomologyZeroEquiv`, `TauCeti.cellularSingularCohomologyFieldEquiv`, `TauCeti.cellularSingularCohomologyEquivOfInjective`, `TauCeti.cellularSingularCohomologyEquiv`, `TauCeti.cellularSingularCohomologyEquivOfProjectiveLT`, `TauCeti.cellularSingularCohomologyEquivOfCWComplex`, `TauCeti.cellularSingularCohomologyEquivUniv`.
- `TauCeti.RealProjectiveSpace.cellularCochainComplex_d_eq_zero_of_two_eq_zero`, `TauCeti.RealProjectiveSpace.singularCohomologyEquivOfTwoEqZero`, `TauCeti.RealProjectiveSpace.isZero_singularCohomology_of_two_eq_zero_of_lt`, `TauCeti.RealProjectiveSpace.singularCohomologyIntZeroLinearEquiv`, `TauCeti.RealProjectiveSpace.singularCohomologyIntLinearEquivOfEven`, `TauCeti.RealProjectiveSpace.isZero_singularCohomology_int_of_odd`, `TauCeti.RealProjectiveSpace.singularCohomologyIntTopLinearEquivOfOdd`, `TauCeti.RealProjectiveSpace.isZero_singularCohomology_int_of_lt`, `TauCeti.RealProjectiveSpace.torsion_shift_realProjectiveSpace_two`.

**Literature-linked results**

- *theorem, exact match* — Square-zero cellular coboundary and the universal coefficient exact sequence `0 → Ext¹(H_{n-1}, M) → Hⁿ → Hom(H_n, M) → 0`. (4 declarations; Hatcher 2002; Weibel 1994; Spanier 1990)

**Sources**: Hatcher 2002, *Algebraic topology*; [Dold 1972](https://doi.org/10.1007/978-3-662-00756-3), *Lectures on Algebraic Topology*; [Spanier 1990](https://openalex.org/W3107709063), *Algebraic Topology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Canonical Integer Lifts and Coboundary-Fixing Cochains on the Cubic Lattice

`PaperLib.AlgebraicTopology.Cellular.CochainLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/CochainLift.lean) · 95 public theorems · 10 definitions · 869 lines

This module develops the universe-polymorphic theory of mod-`k` reduction, canonical integer lifts `ℤ/kℤ → {0, ..., k - 1} ⊂ ℤ` for cochains and finitely supported chains, the sum-fixing `2`-cocycle `Σ(a, b)`, and the cellular coboundary-fixing cochains `Δ_d(a)` on the three-dimensional cubic lattice `AlgebraicTopology.CubicLattice`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.AlgebraicTopology.CubicLattice.modReduce`, `PaperLib.AlgebraicTopology.CubicLattice.modReduceHom`, `PaperLib.AlgebraicTopology.CubicLattice.modReduceFinsupp`, `PaperLib.AlgebraicTopology.CubicLattice.modReduceFinsuppHom`: pointwise mod-`k` reduction maps and additive homomorphisms on integer cochains and finitely supported integer chains.
- `PaperLib.AlgebraicTopology.CubicLattice.valLift`, `PaperLib.AlgebraicTopology.CubicLattice.valLiftFinsupp`: canonical integer lifts `ZMod k → {0, ..., k - 1} ⊂ ℤ` on cochains and finitely supported chains.
- `PaperLib.AlgebraicTopology.CubicLattice.sumFix`: sum-fixing `2`-cocycle `Σ(a, b)` measuring the carry failure of `valLift` under addition in `ZMod k`.
- `PaperLib.AlgebraicTopology.CubicLattice.cobdryFix0`, `PaperLib.AlgebraicTopology.CubicLattice.cobdryFix1`, `PaperLib.AlgebraicTopology.CubicLattice.cobdryFix2`: degree-`0`, degree-`1`, and degree-`2` coboundary-fixing integer cochains `Δ_d(a)` on the cubic lattice.

**Main results**

- `PaperLib.AlgebraicTopology.CubicLattice.modReduce_valLift`, `PaperLib.AlgebraicTopology.CubicLattice.modReduceFinsupp_valLiftFinsupp`, `PaperLib.AlgebraicTopology.CubicLattice.modReduce_pairing`, `PaperLib.AlgebraicTopology.CubicLattice.pairing_valLift_cast`: reduction-lift cancellation and pairing compatibility.
- `PaperLib.AlgebraicTopology.CubicLattice.valLift_nonneg`, `PaperLib.AlgebraicTopology.CubicLattice.valLift_lt`, `PaperLib.AlgebraicTopology.CubicLattice.support_valLift`, `PaperLib.AlgebraicTopology.CubicLattice.finite_support_valLift`, `PaperLib.AlgebraicTopology.CubicLattice.support_valLiftFinsupp`: range bounds and support preservation for canonical integer lifts.
- `PaperLib.AlgebraicTopology.CubicLattice.dvd_valLift_sub_of_modReduce_eq`, `PaperLib.AlgebraicTopology.CubicLattice.dvd_valLift_add_sub`, `PaperLib.AlgebraicTopology.CubicLattice.valLift_add_eq`, `PaperLib.AlgebraicTopology.CubicLattice.sumFix_eq_zero_or_neg_one`, `PaperLib.AlgebraicTopology.CubicLattice.sumFix_comm`, `PaperLib.AlgebraicTopology.CubicLattice.sumFix_cocycle`, `PaperLib.AlgebraicTopology.CubicLattice.finite_support_sumFix`: divisibility, addition decomposition, range dichotomy, symmetry, `2`-cocycle identity, and finite-support closure for `sumFix`.
- `PaperLib.AlgebraicTopology.CubicLattice.modReduce_cobdry0`, `PaperLib.AlgebraicTopology.CubicLattice.modReduce_cobdry1`, `PaperLib.AlgebraicTopology.CubicLattice.modReduce_cobdry2`, `PaperLib.AlgebraicTopology.CubicLattice.modReduceFinsupp_bdryChain1`, `PaperLib.AlgebraicTopology.CubicLattice.modReduceFinsupp_bdryChain2`, `PaperLib.AlgebraicTopology.CubicLattice.modReduceFinsupp_bdryChain3`: mod-`k` compatibility with cellular boundaries and coboundaries.
- `PaperLib.AlgebraicTopology.CubicLattice.valLift_cobdry0_eq`, `PaperLib.AlgebraicTopology.CubicLattice.valLift_cobdry1_eq`, `PaperLib.AlgebraicTopology.CubicLattice.valLift_cobdry2_eq`, `PaperLib.AlgebraicTopology.CubicLattice.valLift_add_cobdry0_eq`, `PaperLib.AlgebraicTopology.CubicLattice.valLift_add_cobdry1_eq`, `PaperLib.AlgebraicTopology.CubicLattice.valLift_add_cobdry2_eq`, `PaperLib.AlgebraicTopology.CubicLattice.cobdryFix0_eq_zero_or_one`, `PaperLib.AlgebraicTopology.CubicLattice.cobdry1_cobdryFix0`, `PaperLib.AlgebraicTopology.CubicLattice.cobdry2_cobdryFix1`: coboundary-lift decompositions, gauge-shift identities, `{0, 1}` dichotomy for `Δ₀`, and coboundary relations.
- `PaperLib.AlgebraicTopology.CubicLattice.finite_support_cobdry0`, `PaperLib.AlgebraicTopology.CubicLattice.finite_support_cobdry1`, `PaperLib.AlgebraicTopology.CubicLattice.finite_support_cobdry2`, `PaperLib.AlgebraicTopology.CubicLattice.finite_support_cobdryFix0`, `PaperLib.AlgebraicTopology.CubicLattice.finite_support_cobdryFix1`, `PaperLib.AlgebraicTopology.CubicLattice.finite_support_cobdryFix2`: finite-support closure for coboundaries and coboundary-fixing cochains.

**Sources**: Hatcher 2002, *Algebraic topology*


### Coefficient Functoriality of Cellular Chain Complexes

`PaperLib.AlgebraicTopology.Cellular.Coefficients` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/Coefficients.lean) · 22 public theorems · 5 definitions · 627 lines

This module develops covariant functoriality of cellular chain groups and cellular chain complexes in the coefficient object of an abelian category possessing coproducts indexed by types in the ambient universe, without requiring any ring structure or finiteness assumption on the relative CW complex. It further proves compatibility of coefficient morphisms with the characteristic-map coproduct summand identifications, induced chain maps of cellular maps, and the cellular-to-singular homology comparison isomorphisms.

**Main declarations**

- `TauCeti.cellularChainGroupCoeffMap`, `TauCeti.cellularChainComplexCoeffMap`, `TauCeti.cellularChainComplexCoeffFunctor`, `TauCeti.instAdditiveCellularChainComplexCoeffFunctor`: covariant coefficient morphisms on cellular chain groups and cellular chain complexes, assembling into an additive functor `A ⥤ ChainComplex A ℕ`.
- `TauCeti.ι_cellularChainGroupIso_inv_comp_cellularChainGroupCoeffMap`, `TauCeti.cellularChainGroupCoeffMap_comp_cellularChainGroupIso_hom`: compatibility of coefficient morphisms with characteristic-map coproduct summand inclusions.
- `TauCeti.cellularChainGroupMap_comp_coeffMap`, `TauCeti.cellularChainComplexMap_comp_coeffMap`: commutation of cellular map functoriality with coefficient functoriality.
- `TauCeti.cellularCyclesIso_hom_coeff_naturality`, `TauCeti.cellularHomologyIso_hom_coeff_naturality`, `TauCeti.cellularSingularHomologyIso_hom_coeff_naturality`: naturality of the cellular cycle, skeletal homology, and cellular-to-singular homology comparison isomorphisms in the coefficient morphism.

**Literature-linked results**

- *theorem, exact match* — Coefficient functoriality of cellular chains and naturality of the cellular–singular homology isomorphism. (4 declarations; Dold 1972; Hatcher 2002)

**Sources**: [Dold 1972](https://doi.org/10.1007/978-3-662-00756-3), *Lectures on Algebraic Topology*; Hatcher 2002, *Algebraic topology*; [Spanier 1990](https://openalex.org/W3107709063), *Algebraic Topology*


### Cellular Homology, Singular Cohomology, and Euler Characteristic of the Complex Grassmannian

`PaperLib.AlgebraicTopology.Cellular.ComplexGrassmannian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/ComplexGrassmannian.lean) · 18 public theorems · 7 definitions · 536 lines

The classical Schubert CW complex structure `TauCeti.finiteGrassmannian.cwComplex` on the complex Grassmannian `TauCeti.finiteGrassmannian ℂ k n` of `k`-dimensional subspaces of `ℂⁿ` has cells exclusively in even real dimensions `0, 2, …, 2 * (k * (n - k))` (and is empty when `n < k`). Because all odd-dimensional cell sets are empty, no two cells lie in adjacent dimensions and every differential of the cellular chain complex vanishes identically for coefficients in any abelian category with countable coproducts.

**Main definitions**

- `TauCeti.finiteGrassmannian.singularHomologyIsoCellularChainGroup` and `TauCeti.finiteGrassmannian.singularHomologyIsoCoprod`: canonical isomorphisms identifying `Hₘ(finiteGrassmannian ℂ k n; R)` with the `m`-th cellular chain group and cell-indexed coproduct.
- `TauCeti.finiteGrassmannian.cellEvenEquiv`: bijection identifying `(2 * i)`-cells of `cwComplex k n` for `k ≤ n` with Young diagrams of size `i` inside `k × (n - k)`.
- `TauCeti.finiteGrassmannian.singularCohomologyCellEquiv` and `TauCeti.finiteGrassmannian.singularCohomologyEvenEquiv`: `K`-linear equivalences identifying singular cohomology with cell-indexed and bounded-Young-diagram-indexed functions into `M`.

**Main results**

- `TauCeti.finiteGrassmannian.cellularChainComplex_d_eq_zero`: every differential of the cellular chain complex of `finiteGrassmannian ℂ k n` vanishes.
- `TauCeti.finiteGrassmannian.isZero_singularHomology_of_odd`, `TauCeti.finiteGrassmannian.isZero_singularHomology_of_lt`, and `TauCeti.finiteGrassmannian.isZero_singularHomology_of_gt`: vanishing of singular homology in odd degrees, above real dimension `2 * (k * (n - k))`, and for `n < k`.
- `TauCeti.finiteGrassmannian.projective_singularHomology`, `TauCeti.finiteGrassmannian.free_singularCohomology`, `TauCeti.finiteGrassmannian.finite_singularCohomology`, and `TauCeti.finiteGrassmannian.finrank_singularCohomology`: projectivity of singular homology, freeness and finite generation of singular cohomology, and graded `K`-finrank formula in terms of `PaperLib.YoungDiagram.boxPartitionCount`.
- `TauCeti.finiteGrassmannian.isZero_singularCohomology_of_odd`, `TauCeti.finiteGrassmannian.isZero_singularCohomology_of_lt`, and `TauCeti.finiteGrassmannian.isZero_singularCohomology_of_gt`: vanishing of singular cohomology in odd degrees, above real dimension `2 * (k * (n - k))`, and for `n < k`.
- `TauCeti.finiteGrassmannian.cwEulerChar_cwComplex`, `TauCeti.finiteGrassmannian.finsum_finrank_singularCohomology`, and `TauCeti.finiteGrassmannian.eulerChar_complexGrassmannian`: Euler characteristic formulas `χ(finiteGrassmannian ℂ k n) = (n.choose k : ℤ)`.

**Literature-linked results**

- *theorem, exact match* — Zero cellular differentials, odd-degree homology/cohomology vanishing, Betti numbers, and Euler characteristic of `Gr_k(ℂⁿ)` from the Schubert CW decomposition. (5 declarations; Milnor & Stasheff 1974; Hatcher 2002)

**Sources**: [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; Hatcher 2002, *Algebraic topology*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*


### Cellular Cosheaves on Simple Graphs, Boundary Maps, and Cosheaf Homology

`PaperLib.AlgebraicTopology.Cellular.Cosheaf.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/Cosheaf/Basic.lean) · 41 public theorems · 26 definitions · 760 lines

This module develops cellular cosheaves over a simple graph `G : SimpleGraph V` with coefficients in a commutative ring `R`, following Curry (2014, 2017), Cooperband--Ghrist--Hansen (2023), and Kashiwara--Schapira (2006).

**Main definitions**

- `PaperLib.SimpleGraph.CellularCosheaf`, `PaperLib.SimpleGraph.CellularCosheaf.Hom`, `PaperLib.SimpleGraph.CellularCosheaf.Iso`: cellular cosheaves, morphisms, and isomorphisms on `G`.
- `PaperLib.SimpleGraph.CellularCosheaf.Chain0`, `PaperLib.SimpleGraph.CellularCosheaf.Chain1`, `PaperLib.SimpleGraph.CellularCosheaf.edgeContribution`, `PaperLib.SimpleGraph.CellularCosheaf.boundary`, `PaperLib.SimpleGraph.CellularCosheaf.H1`, `PaperLib.SimpleGraph.CellularCosheaf.H0`: cosheaf chain spaces, boundary map, and zeroth/first homology.
- `PaperLib.SimpleGraph.CellularCosheaf.Hom.chain1Map`, `PaperLib.SimpleGraph.CellularCosheaf.Hom.chain0Map`, `PaperLib.SimpleGraph.CellularCosheaf.Hom.h1Map`, `PaperLib.SimpleGraph.CellularCosheaf.Hom.h0Map`, `PaperLib.SimpleGraph.CellularCosheaf.Iso.h1Equiv`, `PaperLib.SimpleGraph.CellularCosheaf.Iso.h0Equiv`: functoriality and isomorphism invariance on chains and homology.
- `PaperLib.SimpleGraph.constantCosheaf`, `PaperLib.SimpleGraph.constantCosheafH0Equiv`: constant cellular cosheaves and canonical zeroth-homology identification over connected graphs.

**Main results**

- `PaperLib.SimpleGraph.CellularCosheaf.boundary_reverse`: orientation reversal negates the boundary map.
- `PaperLib.SimpleGraph.CellularCosheaf.Hom.boundary_comp_chain1Map`: chain-map naturality of cosheaf morphisms.
- `PaperLib.SimpleGraph.CellularCosheaf.finrank_chain0_add_finrank_h1`, `PaperLib.SimpleGraph.CellularCosheaf.eulerChar_chain_eq_homology`: cosheaf Euler characteristic identity over fields.
- `PaperLib.SimpleGraph.mem_range_boundary_constantCosheaf_iff`, `PaperLib.SimpleGraph.finrank_constantCosheafH0`, `PaperLib.SimpleGraph.finrank_constantCosheafH1_add`, `PaperLib.SimpleGraph.finrank_constantCosheafH1_eq_mul_cyclomaticNumber`: constant cosheaf homology and circuit-rank dimension formulas.

**Literature-linked results**

- *theorem, exact match* — Cosheaf Euler–Poincaré identity and constant-cosheaf homology ranks `dim H₀ = c · dim M`, `dim H₁ = β₁(G) · dim M`. (3 declarations; Curry 2014; Cooperband, Ghrist & Hansen 2023)

**Sources**: [Curry 2014](https://doi.org/10.48550/arxiv.1303.3255), *Sheaves, Cosheaves and Applications*; [Curry 2017](https://doi.org/10.1016/j.jpaa.2017.06.001), *Dualities between cellular sheaves and cosheaves*; [Cooperband, Ghrist & Hansen 2023](https://doi.org/10.48550/arxiv.2311.12946), *A Cosheaf Theory of Reciprocal Figures: Planar and Higher Genus Graphic Statics*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Short Exact Sequences of Cellular Cosheaves and Six-Term Homology Sequence

`PaperLib.AlgebraicTopology.Cellular.Cosheaf.ExactSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/Cosheaf/ExactSequence.lean) · 16 public theorems · 2 definitions · 489 lines

This module develops short exact sequences `0 → K → L → Q → 0` of cellular cosheaves over a simple graph `G : SimpleGraph V` and constructs the induced six-term long exact sequence in cosheaf homology:

**Main definitions**

- `PaperLib.SimpleGraph.CellularCosheaf.IsShortExact`: predicate asserting that a pair of cosheaf morphisms `φ : Hom K L` and `π : Hom L Q` is short exact at every vertex and edge stalk.
- `PaperLib.SimpleGraph.CellularCosheaf.IsShortExact.connectingHom`: the `R`-linear connecting homomorphism `ϑ : Q.H1 orient →ₗ[R] K.H0 orient` constructed via the snake/zig-zag diagram chase.

**Main results**

- `PaperLib.SimpleGraph.CellularCosheaf.IsShortExact.connectingHom_apply_of_lift`: lift characterization of the connecting homomorphism.
- `PaperLib.SimpleGraph.CellularCosheaf.IsShortExact.h1Map_injective`, `PaperLib.SimpleGraph.CellularCosheaf.IsShortExact.range_h1Map_eq_ker`, `PaperLib.SimpleGraph.CellularCosheaf.IsShortExact.range_h1Map_pi_eq_ker_connectingHom`, `PaperLib.SimpleGraph.CellularCosheaf.IsShortExact.range_connectingHom_eq_ker_h0Map`, `PaperLib.SimpleGraph.CellularCosheaf.IsShortExact.range_h0Map_eq_ker`, `PaperLib.SimpleGraph.CellularCosheaf.IsShortExact.h0Map_surjective`: all six exactness conditions of the cosheaf homology long exact sequence.
- `PaperLib.SimpleGraph.CellularCosheaf.IsShortExact.alternating_finrank_eq_zero`: alternating Euler characteristic sum of homology dimensions over a field.
- `PaperLib.SimpleGraph.CellularCosheaf.exists_nontrivial_cellularCosheaf_shortExact`: concrete example exhibiting a nontrivial connecting homomorphism `ϑ` over `K_2`.

**Literature-linked results**

- *theorem, exact match* — Exactness of the six-term cosheaf homology long exact sequence for a short exact sequence of cellular cosheaves on a graph. (6 declarations; Curry 2014; Cooperband, Ghrist & Hansen 2023; Weibel 1994)

**Sources**: [Curry 2014](https://doi.org/10.48550/arxiv.1303.3255), *Sheaves, Cosheaves and Applications*; [Cooperband, Ghrist & Hansen 2023](https://doi.org/10.48550/arxiv.2311.12946), *A Cosheaf Theory of Reciprocal Figures: Planar and Higher Genus Graphic Statics*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Cellular Cosheaves on Abstract Simplicial Precomplexes

`PaperLib.AlgebraicTopology.Cellular.Cosheaf.SimplicialComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/Cosheaf/SimplicialComplex.lean) · 61 public theorems · 25 definitions · 1,031 lines

This module develops cellular cosheaves on abstract simplicial precomplexes, subcomplex restrictions, cellular cosheaf chain complexes over arbitrary associative unital rings, functoriality under subcomplex inclusions and natural transformations, and cellular cosheaf homology.

**Main definitions**

- `PaperLib.PreAbstractSimplicialComplex.Face`, `PaperLib.PreAbstractSimplicialComplex.Face.mapOfLE`: face poset category of an abstract simplicial precomplex and functorial inclusions along `L ≤ K`.
- `PaperLib.AlgebraicTopology.CellularCosheaf`, `PaperLib.AlgebraicTopology.CellularCosheaf.restrict`: cellular cosheaves `(Face K)ᵒᵖ ⥤ C` and restriction functors along subcomplex inclusions.
- `PaperLib.AlgebraicTopology.CellularCosheaf.chainGroup`, `PaperLib.AlgebraicTopology.CellularCosheaf.chainBoundary`, `PaperLib.AlgebraicTopology.CellularCosheaf.chainComplex`, `PaperLib.AlgebraicTopology.CellularCosheaf.chainMap`, `PaperLib.AlgebraicTopology.CellularCosheaf.mapChainComplex`: cellular cosheaf chain complex over a ring `R` and chain maps induced by subcomplex inclusions and cosheaf morphisms.
- `PaperLib.AlgebraicTopology.CellularCosheaf.homology`, `PaperLib.AlgebraicTopology.CellularCosheaf.homologyMap`, `PaperLib.AlgebraicTopology.CellularCosheaf.mapHomology`: cellular cosheaf homology modules and induced homomorphisms.
- `PaperLib.AlgebraicTopology.CellularCosheaf.cosheafHomology`, `PaperLib.AlgebraicTopology.CellularCosheaf.cosheafHomologyMap`, `PaperLib.AlgebraicTopology.CellularCosheaf.mapCosheafHomology`: orientation-free cellular cosheaf homology and induced homomorphisms.

**Main results**

- `PaperLib.AlgebraicTopology.CellularCosheaf.chainBoundary_comp_chainBoundary`: nilpotency `d_{n+1} ≫ d_n = 0` of the cellular cosheaf boundary homomorphism.
- `PaperLib.AlgebraicTopology.CellularCosheaf.chainComplexOrderIso`, `PaperLib.AlgebraicTopology.CellularCosheaf.homologyOrderIso`: canonical isomorphisms of chain complexes and homology modules under change of vertex ordering, natural in subcomplex inclusions and cosheaf morphisms.

**Literature-linked results**

- *theorem, exact match* — Square-zero property `∂ ∘ ∂ = 0` of the cellular cosheaf chain boundary on simplicial precomplexes. (1 declaration; Curry 2014)

**Sources**: [Curry 2014](https://doi.org/10.48550/arxiv.1303.3255), *Sheaves, Cosheaves and Applications*; [Curry 2017](https://doi.org/10.1016/j.jpaa.2017.06.001), *Dualities between cellular sheaves and cosheaves*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Cubic Lattice Cellular Chains, Cochains, Half-Translations, and Higher Cup Products

`PaperLib.AlgebraicTopology.Cellular.CubicLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/CubicLattice.lean) · 198 public theorems · 56 definitions · 1,489 lines

This module formalizes the three-dimensional cubic lattice $\Lambda = R^3$ over an arbitrary additive abelian group $R$ with a distinguished unit $1 \in R$ (encompassing both the infinite cubic lattice $R = \mathbb{Z}$ and finite periodic three-tori $R = \mathbb{Z}/L\mathbb{Z}$), together with its cellular chain and cochain complexes over any commutative ring $K$.

**Main declarations**

- **Cells, orientations, and translations** (`AlgebraicTopology.CubicLattice`): `Vertex`, `Cube`, `Edge`, `Face`, `basisDir`, `faceAxis1`, `faceAxis2`, `orientSign`, `halfTransVertexCube`, `halfTransCubeVertex`, `invHalfTransVertexCube`, `invHalfTransCubeVertex`, `halfTransEdge`, `halfTransFace`, `invHalfTransEdge`, `invHalfTransFace`, `fullTransVertex`, `fullTransEdge`, `fullTransFace`, `fullTransCube`, together with composition and inverse-cancellation theorems.
- **Chains, coboundaries, Stokes, and half-translation intertwining**: `Cochain0`, `Cochain1`, `Cochain2`, `Cochain3`, `bdryEdge`, `bdryFace`, `bdryCube`, `bdryChain1`, `bdryChain2`, `bdryChain3`, `pairing`, `cobdry0`, `cobdry1`, `cobdry2`, `indVertex`, `indEdge`, `indFace`, `indCube`, $\partial \circ \partial = 0$ (`bdryChain1_bdryFace_eq_zero`, `bdryChain2_bdryCube_eq_zero`), $\delta \circ \delta = 0$ (`cobdry1_cobdry0_eq_zero`, `cobdry2_cobdry1_eq_zero`), adjointness (`pairing_cobdry1_eq_pairing_bdryFace`, `pairing_cobdry2_eq_pairing_bdryCube`), and signed and mod-$2$ half-translation intertwining (`bdryCube_halfTransVertex_eq`, `bdryFace_halfTransEdge_eq`, `cobdry1_halfTransFace_eq`, `bdryEdge_halfTransFace_eq`).
- **Cup products, higher cup products, and Leibniz identities**: `cup21`, `cup12`, `cup1_22`, `cup1_13`, `cup1_31`, `cup2_23`, `cup2_32`, `cup3_33`, `cup1_12`, `cup1_21`, `cup2_22`, `integral3`, `integral3_cup21_ind`, `integral3_cup12_ind`, pointwise coboundary Leibniz identities (`cobdry2_cup1_12`, `cobdry2_cup1_21`, `cobdry2_cup2_22`, `cup3_33_cobdry2_right`), and integrated Leibniz identities (`integral3_cup1_22_cobdry1_left`, `integral3_cup1_31_cobdry2_left`, `integral3_cup1_22_cobdry1_mod2`, `integral3_cup2_32_cobdry2_left`, `integral3_cup3_33_cobdry2_right`).

**Literature-linked results**

- *theorem, close match* — Hirsch–Steenrod higher-cup coboundary formulas and discrete Stokes theorem on 3D cubic lattices. (4 declarations; Chen & Tata 2023; Steenrod 1947)

**Sources**: [Chen & Tata 2023](https://doi.org/10.1063/5.0095189), *Higher cup products on hypercubic lattices: Application to lattice models of topological phases*; [Kaczynski, Mischaikow & Mrozek 2004](https://doi.org/10.1007/b97315), *Computational Homology*; [Steenrod 1947](https://doi.org/10.2307/1969172), *Products of Cocycles and Extensions of Mappings*


### Acyclicity of Elementary Cubes, Cubical Mayer–Vietoris, and Star-Shaped Cubical Sets

`PaperLib.AlgebraicTopology.Cellular.CubicalSet.Acyclicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/CubicalSet/Acyclicity.lean) · 24 public theorems · 4 definitions · 754 lines

This module establishes the three core acyclicity theorems for Euclidean cubical sets `X : Set (EuclideanSpace ℝ ι)` (following Kaczyński–Mischaikow–Mrozek, *Computational Homology*):

1. **Acyclicity of elementary cubes**: via the face isomorphism `PaperLib.ElementaryCube.subface` / `PaperLib.ElementaryCube.toSubcubeBelow` into `CubicalComplex.cube Q.topSubcube _`, every elementary cube `Q` is homologically acyclic over any associative unital ring `R` (`PaperLib.isHomologicallyAcyclic_elementaryCube`) and cubically acyclic over `ℤ` (`PaperLib.isCubicalAcyclic_elementaryCube`).
2. **Cubical Mayer–Vietoris theorem**: using the union-splitting property `PaperLib.IsCubicalSet.subset_union_iff`, the inclusion sequence `0 → C_k(X ∩ Y; R) → C_k(X; R) × C_k(Y; R) → C_k(X ∪ Y; R) → 0` is exact in every degree `k`, yielding `PaperLib.IsCubicalSet.isHomologicallyAcyclic_union_of_inter` and `PaperLib.IsCubicalSet.isCubicalAcyclic_union_of_inter`.
3. **Star-shaped cubical sets**: `PaperLib.IsStarShapedAt`, `PaperLib.IsStarShaped`, and their acyclicity (`PaperLib.IsStarShapedAt.isHomologicallyAcyclic`, `PaperLib.IsStarShaped.isHomologicallyAcyclic`, `PaperLib.IsStarShaped.isCubicalAcyclic`), proved by induction on the cube count via cube intersection and Mayer–Vietoris, together with concrete `Fin 2` witnesses.

**Main definitions**

- `PaperLib.CubicalSet.cubeCellEquiv`, `PaperLib.CubicalSet.cubeChainEquiv`.
- `PaperLib.IsStarShapedAt`, `PaperLib.IsStarShaped`.

**Main results**

- `PaperLib.CubicalSet.augmentation_comp_cubeChainEquiv`, `PaperLib.CubicalSet.cubicalBoundary_comp_cubeChainEquiv`, `PaperLib.isHomologicallyAcyclic_elementaryCube`, `PaperLib.isCubicalAcyclic_elementaryCube`.
- `PaperLib.IsCubicalSet.isHomologicallyAcyclic_union_of_inter`, `PaperLib.IsCubicalSet.isCubicalAcyclic_union_of_inter`.
- `PaperLib.isStarShapedAt_def`, `PaperLib.isStarShaped_def`, `PaperLib.IsStarShapedAt.isCubicalSet`, `PaperLib.IsStarShaped.isCubicalSet`, `PaperLib.isStarShapedAt_biUnion`, `PaperLib.isStarShapedAt_elementaryCube`, `PaperLib.IsStarShapedAt.isHomologicallyAcyclic`, `PaperLib.IsStarShaped.isHomologicallyAcyclic`, `PaperLib.IsStarShapedAt.isCubicalAcyclic`, `PaperLib.IsStarShaped.isCubicalAcyclic`.
- `PaperLib.not_isCubicalAcyclic_empty`, `PaperLib.exists_isStarShaped_nontrivial_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Acyclicity of elementary cubes, the Kaczynski-Mischaikow-Mrozek cubical Mayer-Vietoris acyclicity theorem, and acyclicity of nonempty star-shaped cubical sets. (8 declarations; Kaczynski, Mischaikow & Mrozek 2004)

**Sources**: [Kaczynski, Mischaikow & Mrozek 2004](https://doi.org/10.1007/b97315), *Computational Homology*; [Massey 1980](https://doi.org/10.1007/978-1-4684-9231-6), *Singular Homology Theory*


### Cubical Sets in Euclidean Space: Closure, Canonical Cube Sets, and Connectedness

`PaperLib.AlgebraicTopology.Cellular.CubicalSet.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/CubicalSet/Basic.lean) · 17 public theorems · 3 definitions · 349 lines

This module develops cubical sets (`PaperLib.IsCubicalSet`) as finite unions of elementary cubes in `EuclideanSpace ℝ ι`, proving:

1. **Boolean closure and topological regularity**: `PaperLib.isCubicalSet_empty`, `PaperLib.isCubicalSet_elementaryCube`, `PaperLib.IsCubicalSet.union`, `PaperLib.IsCubicalSet.inter`, `PaperLib.isCubicalSet_biUnion`, compactness (`PaperLib.IsCubicalSet.isCompact`), and closedness (`PaperLib.IsCubicalSet.isClosed`).
2. **Canonical cube collection and midpoint splitting**: `PaperLib.IsCubicalSet.cubes` (`Q ∈ hX.cubes ↔ (Q : Set _) ⊆ X`), `PaperLib.IsCubicalSet.midpoint_mem_iff`, `PaperLib.IsCubicalSet.subset_union_iff`, `PaperLib.IsCubicalSet.cubes_union`, and `PaperLib.IsCubicalSet.cubes_inter`.
3. **Topological connectedness and cube-intersection chaining**: for any cubical set `X`, topological connectedness coincides with path-connectedness (`PaperLib.IsCubicalSet.isPathConnected_iff_isConnected`) and with reachability in the cube-intersection graph (`PaperLib.IsCubicalSet.cubeChainRel_of_isConnected`).

**Main definitions**

- `PaperLib.IsCubicalSet`, `PaperLib.IsCubicalSet.cubes`, `PaperLib.IsCubicalSet.CubeChainRel`.

**Main results**

- `PaperLib.isCubicalSet_def`, `PaperLib.isCubicalSet_empty`, `PaperLib.isCubicalSet_elementaryCube`, `PaperLib.IsCubicalSet.union`, `PaperLib.IsCubicalSet.inter`, `PaperLib.isCubicalSet_biUnion`.
- `PaperLib.IsCubicalSet.isCompact`, `PaperLib.IsCubicalSet.isClosed`, `PaperLib.IsCubicalSet.midpoint_mem_iff`, `PaperLib.IsCubicalSet.subset_union_iff`, `PaperLib.IsCubicalSet.mem_cubes_iff`, `PaperLib.IsCubicalSet.biUnion_cubes`, `PaperLib.IsCubicalSet.cubes_union`, `PaperLib.IsCubicalSet.cubes_inter`, `PaperLib.IsCubicalSet.exists_vertex_mem`.
- `PaperLib.IsCubicalSet.cubeChainRel_of_isConnected`, `PaperLib.IsCubicalSet.isPathConnected_iff_isConnected`.

**Literature-linked results**

- *theorem, exact match* — Closure under finite unions and intersections, compactness and closedness, midpoint inclusion and union splitting, canonical cube collection identities, and equivalence of connectedness, path-connectedness, and cube-chain reachability. (16 declarations; Kaczynski, Mischaikow & Mrozek 2004)

**Sources**: [Kaczynski, Mischaikow & Mrozek 2004](https://doi.org/10.1007/b97315), *Computational Homology*; Munkres 2000, *Topology*


### Elementary Intervals and Elementary Cubes in Euclidean Space

`PaperLib.AlgebraicTopology.Cellular.CubicalSet.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/CubicalSet/Defs.lean) · 81 public theorems · 22 definitions · 1,161 lines

This module develops the geometric building blocks of cubical sets in Euclidean space `EuclideanSpace ℝ ι`:

1. **Elementary intervals (`PaperLib.ElementaryInterval`)**: degenerate intervals `[a, a] = {a}` and unit intervals `[a, a + 1]` for `a : ℤ`, equipped with `SetLike`, midpoint inclusion, face order `≤`, computable intersection, and open `1/3`-thickenings.
2. **Elementary cubes (`PaperLib.ElementaryCube ι`)**: Cartesian products `∏ i, Q i` in `EuclideanSpace ℝ ι`, equipped with `SetLike`, midpoint inclusion, face order `≤`, combinatorial dimension, codimension-`1` facets, convexity, compactness, closedness, connectedness, finite face sets, and order-isomorphism with faces below `Q.topSubcube`.

**Main definitions**

- `PaperLib.ElementaryInterval`, `PaperLib.ElementaryInterval.point`, `PaperLib.ElementaryInterval.unit`, `PaperLib.ElementaryInterval.upperBase`, `PaperLib.ElementaryInterval.midpoint`, `PaperLib.ElementaryInterval.lowerFace`, `PaperLib.ElementaryInterval.upperFace`, `PaperLib.ElementaryInterval.inter?`, `PaperLib.ElementaryInterval.thicken`.
- `PaperLib.ElementaryCube`, `PaperLib.ElementaryCube.midpoint`, `PaperLib.ElementaryCube.lowerVertex`, `PaperLib.ElementaryCube.facet`, `PaperLib.ElementaryCube.thicken`, `PaperLib.ElementaryCube.freeFinset`, `PaperLib.ElementaryCube.dim`, `PaperLib.ElementaryCube.inter?`, `PaperLib.ElementaryCube.topSubcube`, `PaperLib.ElementaryCube.subface`, `PaperLib.ElementaryCube.toSubcubeBelow`, `PaperLib.ElementaryCube.facesFinset`.

**Main results**

- `PaperLib.ElementaryInterval.midpoint_mem_iff`, `PaperLib.ElementaryInterval.coe_inter?`, `PaperLib.ElementaryInterval.thicken_inter_thicken_eq`.
- `PaperLib.ElementaryCube.midpoint_mem_iff`, `PaperLib.ElementaryCube.le_iff_forall_le`, `PaperLib.ElementaryCube.convex`, `PaperLib.ElementaryCube.isCompact`, `PaperLib.ElementaryCube.isClosed`, `PaperLib.ElementaryCube.isPathConnected`, `PaperLib.ElementaryCube.isConnected`, `PaperLib.ElementaryCube.coe_inter?`, `PaperLib.ElementaryCube.thicken_inter_thicken_eq`, `PaperLib.ElementaryCube.subface_toSubcubeBelow`, `PaperLib.ElementaryCube.toSubcubeBelow_subface`, `PaperLib.ElementaryCube.subface_le_subface_iff`, `PaperLib.ElementaryCube.mem_facesFinset_iff`.

**Literature-linked results**

- *theorem, close match* — Convexity, compactness, closedness, connectedness, midpoint characterization of face inclusion, 1/3-thickening intersection closure, and subface order-isomorphism for elementary intervals and elementary cubes. (17 declarations; Kaczynski, Mischaikow & Mrozek 2004)

**Sources**: [Kaczynski, Mischaikow & Mrozek 2004](https://doi.org/10.1007/b97315), *Computational Homology*


### Kaczyński–Mischaikow–Mrozek Cubical Chain Complex, Homology, and Acyclicity

`PaperLib.AlgebraicTopology.Cellular.CubicalSet.Homology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/CubicalSet/Homology.lean) · 45 public theorems · 21 definitions · 1,129 lines

This module constructs the oriented cubical chain complex, signed boundary operators, augmentation, cubical homology modules `PaperLib.CubicalSet.Homology X R n`, Betti numbers, Euler–Poincaré formula, and acyclicity equivalences for Euclidean cubical sets `X : Set (EuclideanSpace ℝ ι)`:

1. **Cells, chains, boundaries, and homology**: `PaperLib.CubicalSet.Cell X k` (bundled `k`-dimensional elementary cubes contained in `X`), `PaperLib.CubicalSet.Chain X R k`, `PaperLib.CubicalSet.boundary X R k` (`∂_k ∘ ∂_{k+1} = 0`), `PaperLib.CubicalSet.augmentation X R` (`ε ∘ ∂_0 = 0`), `PaperLib.CubicalSet.Homology X R n`, `PaperLib.CubicalSet.bettiNumber X D n`, `PaperLib.CubicalSet.eulerChar X`, and inclusion functoriality `PaperLib.CubicalSet.chainInclusion` / `PaperLib.CubicalSet.homologyMap`.
2. **Euler–Poincaré formula**: `PaperLib.CubicalSet.eulerChar_eq_sum_bettiNumber` for any cubical set `X` and any division ring `D`.
3. **Cubical acyclicity and connectedness**: `PaperLib.IsCubicalAcyclic X` (nonempty, connected, with trivial `H_i(X; ℤ)` for all `i ≥ 1`) and `PaperLib.IsHomologicallyAcyclic X R` (`X.Nonempty`, `im ∂_0 = ker ε`, and `H_{i+1}(X; R) = 0`), proving their equivalence over `ℤ` for all cubical sets, transfer to `ℚ`, and `eulerChar X = 1` for acyclic cubical sets.

**Main definitions**

- `PaperLib.CubicalSet.Cell`, `PaperLib.CubicalSet.faceCount`, `PaperLib.CubicalSet.eulerChar`, `PaperLib.CubicalSet.Chain`, `PaperLib.CubicalSet.PrevCell`, `PaperLib.CubicalSet.PrevChain`, `PaperLib.CubicalSet.augmentation`, `PaperLib.CubicalSet.cellInclusion`, `PaperLib.CubicalSet.chainInclusion`, `PaperLib.CubicalSet.facetCell`, `PaperLib.CubicalSet.boundaryCell`, `PaperLib.CubicalSet.boundary`, `PaperLib.CubicalSet.outBoundary`, `PaperLib.CubicalSet.Homology`, `PaperLib.CubicalSet.bettiNumber`, `PaperLib.CubicalSet.homologyMap`, `PaperLib.CubicalSet.homologyZeroEquivOfRangeEqKerAugmentation`.
- `PaperLib.IsCubicalAcyclic`, `PaperLib.IsHomologicallyAcyclic`.

**Main results**

- `PaperLib.CubicalSet.finite_cell_of_isCubicalSet`, `PaperLib.CubicalSet.augmentation_comp_boundary`, `PaperLib.CubicalSet.boundary_comp_boundary`, `PaperLib.CubicalSet.outBoundary_comp_boundary`, `PaperLib.CubicalSet.boundary_comp_chainInclusion`, `PaperLib.CubicalSet.bettiNumber_eq_zero_of_card_lt`, `PaperLib.CubicalSet.eulerChar_eq_sum_bettiNumber`.
- `PaperLib.IsCubicalSet.range_boundary_zero_eq_ker_augmentation_of_isConnected`, `PaperLib.IsCubicalSet.isConnected_of_range_boundary_zero_eq_ker_augmentation`, `PaperLib.IsCubicalSet.isCubicalAcyclic_iff_isHomologicallyAcyclic_int`, `PaperLib.IsCubicalSet.isHomologicallyAcyclic_rat_of_isCubicalAcyclic`, `PaperLib.IsCubicalSet.eulerChar_eq_one_of_isCubicalAcyclic`.

**Literature-linked results**

- *theorem, exact match* — Cell finiteness, square-zero identities ∂_k ∘ ∂_{k+1} = 0 and ε ∘ ∂_0 = 0, inclusion chain-map commutation, cubical Euler-Poincaré formula over division rings, connectedness equivalence with im ∂_0 = ker ε, rational acyclicity transfer, and χ(X) = 1 for acyclic cubical sets. (12 declarations; Kaczynski, Mischaikow & Mrozek 2004)

**Sources**: [Kaczynski, Mischaikow & Mrozek 2004](https://doi.org/10.1007/b97315), *Computational Homology*; [Massey 1980](https://doi.org/10.1007/978-1-4684-9231-6), *Singular Homology Theory*


### Geometric Realization of Combinatorial Cubical Complexes in Euclidean Space

`PaperLib.AlgebraicTopology.Cellular.CubicalSet.Realization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/CubicalSet/Realization.lean) · 40 public theorems · 6 definitions · 699 lines

This module connects combinatorial cubical complexes `CubicalComplex ι` (`012`-subcube complexes) with Euclidean cubical sets `Set (EuclideanSpace ℝ ι)` via the canonical unit-cube realization embedding `PaperLib.CubicalSet.toElementaryCube`:

1. **Subcube-to-cube embedding**: `PaperLib.CubicalSet.toElementaryInterval` (`none ↦ [0, 1]`, `some false ↦ {0}`, `some true ↦ {1}`) and `PaperLib.CubicalSet.toElementaryCube`, proving injectivity, order-embedding (`PaperLib.CubicalSet.toElementaryCube_le_iff`), facet compatibility on free coordinates, dimension and `freeFinset` preservation, and exact intersection behavior (`PaperLib.CubicalSet.toElementaryCube_inter?_of_compatible`).
2. **Geometric realization of a cubical complex**: `PaperLib.CubicalSet.realization K`, commuting with `⊥`, `⊔`, `⊓`, and `CubicalComplex.cube`, with `PaperLib.IsCubicalSet (PaperLib.CubicalSet.realization K)` over any finite coordinate type `ι`.
3. **Cell, chain, Euler characteristic, and homology isomorphisms**: `PaperLib.CubicalSet.realizationCellEquiv`, `PaperLib.CubicalSet.faceCount_realization`, `PaperLib.CubicalSet.eulerChar_realization`, `PaperLib.CubicalSet.realizationChainEquiv`, `PaperLib.CubicalSet.realizationHomologyEquiv`, and `PaperLib.CubicalSet.bettiNumber_realization`.

**Main definitions**

- `PaperLib.CubicalSet.toElementaryInterval`, `PaperLib.CubicalSet.toElementaryCube`, `PaperLib.CubicalSet.realization`, `PaperLib.CubicalSet.realizationCellEquiv`, `PaperLib.CubicalSet.realizationChainEquiv`, `PaperLib.CubicalSet.realizationHomologyEquiv`.

**Main results**

- `PaperLib.CubicalSet.toElementaryCube_injective`, `PaperLib.CubicalSet.toElementaryCube_le_iff`, `PaperLib.CubicalSet.toElementaryCube_facet`, `PaperLib.CubicalSet.dim_toElementaryCube`, `PaperLib.CubicalSet.toElementaryCube_inter?_of_compatible`.
- `PaperLib.CubicalSet.realization_bot`, `PaperLib.CubicalSet.realization_sup`, `PaperLib.CubicalSet.realization_inf`, `PaperLib.CubicalSet.realization_cube`, `PaperLib.CubicalSet.isCubicalSet_realization`.
- `PaperLib.CubicalSet.faceCount_realization`, `PaperLib.CubicalSet.eulerChar_realization`, `PaperLib.CubicalSet.augmentation_comp_realizationChainEquiv`, `PaperLib.CubicalSet.cubicalBoundary_comp_realizationChainEquiv`, `PaperLib.CubicalSet.bettiNumber_realization`.

**Literature-linked results**

- *theorem, close match* — Preservation of cubical set structure, cell counts, Euler characteristic, signed boundary operators, and Betti numbers under geometric realization. (7 declarations; Kaczynski, Mischaikow & Mrozek 2004)

**Sources**: [Kaczynski, Mischaikow & Mrozek 2004](https://doi.org/10.1007/b97315), *Computational Homology*; [Massey 1980](https://doi.org/10.1007/978-1-4684-9231-6), *Singular Homology Theory*


### Cellular Dimension Bounds, Equivariant Cover Coinvariants, and Asphericity Obstructions

`PaperLib.AlgebraicTopology.Cellular.DimensionBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/DimensionBound.lean) · 53 public theorems · 13 definitions · 1,434 lines

This module develops homology vanishing and top-degree freeness from cellular dimension bounds, computes the coinvariant chain complex of a free cellular covering in terms of the base cellular chains, and derives homological, cohomological, and torsion obstructions to asphericity and finite-dimensional $K(G, 1)$ CW complexes.

**Main declarations**

- **Dimension bounds & vanishing**: `Topology.RelCWComplex.isEmpty_cell_of_cellDim_lt`, `Topology.RelCWComplex.isEmpty_cell_of_cellDim_le`, `Topology.RelCWComplex.finiteDimensional_of_cellDim_lt`, `Topology.RelCWComplex.finiteDimensional_of_cellDim_le`, `AlgebraicTopology.cwComplexUniv`, `AlgebraicTopology.cellDim_cwComplexUniv`, `AlgebraicTopology.isZero_cellularHomology_of_isEmpty_cell`, `AlgebraicTopology.isZero_cellularHomology_of_cellDim_lt`, `AlgebraicTopology.isZero_singularHomology_complexBasePair_of_cellDim_lt`, `AlgebraicTopology.isZero_singularHomology_of_cellDim_lt`, `AlgebraicTopology.isZero_singularHomology_univ_of_cellDim_lt`, `AlgebraicTopology.isZero_singularHomology_of_homotopyEquiv_cellDim_lt`.
- **Top-degree freeness**: `AlgebraicTopology.free_cellularHomology_of_cellDim_le`, `AlgebraicTopology.free_singularHomology_complexBasePair_of_cellDim_le`, `AlgebraicTopology.free_singularHomology_of_isEmpty_cell`, `AlgebraicTopology.free_singularHomology_of_cellDim_le`, `AlgebraicTopology.free_singularHomology_univ_of_cellDim_le`, `AlgebraicTopology.free_singularHomology_of_homotopyEquiv_cellDim_le`.
- **Cover coinvariants & group homology**: `AlgebraicTopology.cellularChainComplexRepCoinvariantsIso`, `AlgebraicTopology.coinvariantsTensorTrivialIso`, `AlgebraicTopology.coinvariantsTensorTrivialComplexIso`, `AlgebraicTopology.cellularChainComplexRepCoinvariantsTensorIso`, `AlgebraicTopology.cellularChainComplexRepCoinvariantsTensorTrivialIso`, `AlgebraicTopology.groupHomologyIsoCellularChainComplexRep`, `AlgebraicTopology.groupHomologyTrivialIsoCellularHomology`, `AlgebraicTopology.groupHomologyTrivialIsoSingularHomology`, `AlgebraicTopology.isZero_groupHomology_of_isEmpty_cell`, `AlgebraicTopology.isZero_groupCohomology_of_isEmpty_cell`, `AlgebraicTopology.isZero_groupHomology_of_cellDim_le`, `AlgebraicTopology.isZero_groupCohomology_of_cellDim_le`, `AlgebraicTopology.free_groupHomology_trivial_of_cellDim_le`, `AlgebraicTopology.isMulTorsionFree_of_contractible_covering_finiteDimensional`.
- **Asphericity obstructions & witnesses**: `AlgebraicTopology.IsAspherical.isMulTorsionFree_fundamentalGroup_of_finiteDimensional`, `AlgebraicTopology.IsAspherical.isZero_groupHomology_fundamentalGroup_of_isEmpty_cell`, `AlgebraicTopology.IsAspherical.isZero_groupCohomology_fundamentalGroup_of_isEmpty_cell`, `AlgebraicTopology.IsAspherical.free_groupHomology_fundamentalGroup_trivial_of_cellDim_le`, `AlgebraicTopology.IsEilenbergMacLaneSpaceOne.isMulTorsionFree`, `AlgebraicTopology.not_isAspherical_of_nontrivial_groupHomology_of_isEmpty_cell`, `AlgebraicTopology.not_isAspherical_of_nontrivial_groupCohomology_of_isEmpty_cell`, `AlgebraicTopology.not_isAspherical_of_not_isMulTorsionFree_of_finiteDimensional`, `AlgebraicTopology.not_isEilenbergMacLaneSpaceOne_of_not_isMulTorsionFree_of_finiteDimensional`, `AlgebraicTopology.circle_kZ1_witness`, `AlgebraicTopology.torus_kZ2_1_witness`, `AlgebraicTopology.presentationComplex_zmod2_not_isAspherical`, `AlgebraicTopology.realProjectiveSpace_two_not_isAspherical`, `AlgebraicTopology.not_isEilenbergMacLaneSpaceOne_zmod2_of_finiteDimensional`, `AlgebraicTopology.sphere_two_torsionFree_not_isAspherical`.

**Literature-linked results**

- *theorem, exact match* — Cellular dimension vanishing, Smith/Borel–Serre torsion-freeness of `π₁` for finite-dimensional aspherical CW complexes, and non-existence of finite-dimensional `K(ℤ/2, 1)` complexes. (6 declarations; Hatcher 2002; Davis & Kirk 2001)

**Sources**: Hatcher 2002, *Algebraic topology*; [Wall 1965](https://doi.org/10.2307/1970382), *Finiteness Conditions for CW-Complexes*; [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*; [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*


### Cellular Euler--Poincaré, Mayer--Vietoris, Künneth, and Universal Coefficient Theorems

`PaperLib.AlgebraicTopology.Cellular.EulerPoincareKunneth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/EulerPoincareKunneth.lean) · 56 public theorems · 62 definitions · 1,475 lines

Homological algebra of finite cellular (skeletal) chain complexes over commutative rings, fields, and principal ideal domains, built on Mathlib's `ChainComplex (ModuleCat R) ℕ` under standard Lean axioms.

**Main declarations**

- `PaperLib.AlgebraicTopology.CellularHomology.FiniteCellularComplex`, `CellularChainMap`, `CellularHomotopy`, `mappingCone`, `CellularSubcomplex`, `CellularTriad`, and `FiniteCellularComplex.tensor`.
- `PaperLib.AlgebraicTopology.CellularHomology.eulerPoincare_alternatingBetti_eq`: Euler--Poincaré formula.
- `PaperLib.AlgebraicTopology.CellularHomology.mayerVietoris_longExact_and_eulerAdditivity`: cellular Mayer--Vietoris long exact sequence and Euler characteristic additivity.
- `PaperLib.AlgebraicTopology.CellularHomology.algebraicKunneth_field_iso`: field-linear Künneth isomorphism and multiplicativity of Poincaré polynomials and Euler characteristics.
- `PaperLib.AlgebraicTopology.CellularHomology.universalCoefficient_pid_splitExact`: split universal coefficient theorem over PIDs.

**Literature-linked results**

- *theorem, exact match* — Euler–Poincaré formula, Mayer–Vietoris sequence with Euler-characteristic additivity, field Künneth isomorphism, and PID universal coefficient theorem. (5 declarations; Hatcher 2002; Weibel 1994; Spanier 1990)

**Sources**: Hatcher 2002, *Algebraic topology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Dold 1972](https://doi.org/10.1007/978-3-662-00756-3), *Lectures on Algebraic Topology*; [Spanier 1990](https://openalex.org/W3107709063), *Algebraic Topology*; [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*


### Cellular Sheaves on Oriented Graphs, Sheaf Laplacian, and Hodge Theorem

`PaperLib.AlgebraicTopology.Cellular.GraphSheaf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/GraphSheaf.lean) · 80 public theorems · 17 definitions · 669 lines

Universe-polymorphic cellular sheaves of real vector spaces and real inner product spaces over oriented graphs, parameterized by fixed vertex and edge stalk families so cochain Hilbert spaces remain independent of the restriction maps (Curry 2014; Hansen–Ghrist 2019, 2021).

**Main declarations**

- `CellularSheaf.OrientedGraph`, `IsLoopless`, `reverse`: oriented graphs and edge reversal.
- `CellularSheaf.Sheaf`, `instAddCommGroup`, `instModuleReal`, `constantSheaf`: cellular sheaves on fixed stalks, vector space structure on restriction maps, and constant sheaves.
- `CellularSheaf.ZeroCochain`, `OneCochain`, `Sheaf.coboundaryLinear`, `Sheaf.coboundary`, `Sheaf.coboundaryHom`: `L²` cochain Hilbert spaces and the sheaf coboundary operator.
- `CellularSheaf.Sheaf.discord`, `tgtIncMap`, `srcIncMap`, `laplacian`: Dirichlet discord, incident restriction maps, and the sheaf Laplacian with local vertex formulas.
- `CellularSheaf.Sheaf.globalSections`, `ker_laplacian_eq_globalSections`, `range_laplacian_eq_orthogonal_globalSections`, `isCompl_globalSections_range_laplacian`: global sections and the cellular sheaf Hodge theorem.
- `CellularSheaf.twoVertexGraph`, `twoVertexConstantSheaf`, `exists_globalSection_and_pos_discord_twoVertex`: explicit non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Positive semidefiniteness of the sheaf Laplacian, `ker(L_F) = H⁰(G; F)`, and the orthogonal Hodge decomposition `C⁰ = H⁰ ⊕ im(L_F)`. (4 declarations; Hansen & Ghrist 2019; Hansen & Ghrist 2021)

**Sources**: [Hansen & Ghrist 2019](https://doi.org/10.1007/s41468-019-00038-7), *Toward a spectral theory of cellular sheaves*; [Hansen & Ghrist 2021](https://doi.org/10.1137/20m1341088), *Opinion Dynamics on Discourse Sheaves*; [Curry 2014](https://doi.org/10.48550/arxiv.1303.3255), *Sheaves, Cosheaves and Applications*; [Curry 2017](https://doi.org/10.1016/j.jpaa.2017.06.001), *Dualities between cellular sheaves and cosheaves*


### Ring-Homomorphism Invariance and Universal Integrality of Cellular Incidence Numbers

`PaperLib.AlgebraicTopology.Cellular.IncidenceIntegrality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/IncidenceIntegrality.lean) · 11 public theorems · 10 definitions · 987 lines

This module proves that cellular incidence coefficients of any relative CW complex are invariant under arbitrary unital ring homomorphisms `ρ : R →+* S` between (not necessarily commutative) unital rings, and deduces that every cellular incidence coefficient in `R` is the canonical image of a universal integral cellular incidence number in `ℤ`.

**Main declarations**

- `TauCeti.cellularChainGroupRingHom`, `TauCeti.cellularChainGroupRingHom_smul`, `TauCeti.cellularChainGroupRingHom_cellularChainBasis`, `TauCeti.cellularChainGroupRingHom_cellularChainGroupIso_inv_ι_one`, `TauCeti.cellularChainGroupRingHom_cellularDifferential`: the canonical `ρ`-semilinear additive homomorphism `C_n^{\mathrm{cell}}(C, D; R) →+ C_n^{\mathrm{cell}}(C, D; S)` preserving cellular basis vectors and commuting with cellular differentials.
- `TauCeti.mapRange_cellularBoundaryColumn`, `TauCeti.map_cellularIncidence`: coefficientwise invariance of finitely supported boundary columns and cellular incidence numbers under `ρ`.
- `TauCeti.universalCellularIncidence`, `TauCeti.cellularIncidence_eq_intCast`, `TauCeti.universalCellularIncidence_eq_int`, `TauCeti.cellularIncidence_eq_intCast_zero`: universal integral cellular incidence numbers and integer-cast formulas in arbitrary unital rings.

**Literature-linked results**

- *theorem, exact match* — Every cellular incidence number over an arbitrary unital ring `R` is the canonical image of the universal integral incidence degree in `ℤ`. (3 declarations; Hatcher 2002; Dold 1972; Massey 1980)

**Sources**: Hatcher 2002, *Algebraic topology*; [Dold 1972](https://doi.org/10.1007/978-3-662-00756-3), *Lectures on Algebraic Topology*; [Massey 1980](https://doi.org/10.1007/978-1-4684-9231-6), *Singular Homology Theory*; [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*


### Combinatorial Incidence-Sign Orientations, Gauge Rigidity, and Poset Reconstruction

`PaperLib.AlgebraicTopology.Cellular.IncidenceSign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/IncidenceSign.lean) · 20 public theorems · 17 definitions · 1,431 lines

For a regular CW complex `C` in a Hausdorff space `X`, the face poset `FacePoset C` determines cellular homology and cellular cohomology completely, up to a canonical `{±1}` cell-orientation gauge. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.AlgebraicTopology.Cellular.IsRegularIncidenceSign`: purely combinatorial augmented regular incidence-sign systems `ε : ∀ n, cell C n → cell C (n + 1) → ℤ` on `(C, D)`.
- `PaperLib.AlgebraicTopology.Cellular.regularFaceSupport`: the finite set of `n`-cells strictly below an `(n + 1)`-cell in `FacePoset C`.
- `PaperLib.AlgebraicTopology.Cellular.AreIncidenceSignGaugeEquivalent`: `{±1}` cell-orientation gauge equivalence between two incidence-sign assignments.
- `PaperLib.AlgebraicTopology.Cellular.regularPosetChainComplex`: combinatorial chain complex over a commutative ring `R` built purely from `regularFaceSupport` and `ε`.
- `PaperLib.AlgebraicTopology.Cellular.regularPosetCochainComplex`: combinatorial coordinate cochain complex with coefficients in a module `M`.

**Main results**

- `PaperLib.AlgebraicTopology.Cellular.integralCellularIncidence_isRegularIncidenceSign`: topological realization of `IsRegularIncidenceSign` on every Hausdorff regular CW complex.
- `PaperLib.AlgebraicTopology.Cellular.exists_lt_succ_of_isRegular`: every `(n + 1)`-cell of a Hausdorff regular CW complex has at least one strict `n`-face.
- `PaperLib.AlgebraicTopology.Cellular.existsUnique_unitGauge_eq_cellularIncidence`, `PaperLib.AlgebraicTopology.Cellular.existsUnique_signGauge_eq_integralCellularIncidence`, `PaperLib.AlgebraicTopology.Cellular.areIncidenceSignGaugeEquivalent_of_isRegularIncidenceSign`: Massey–Lundell–Weingram gauge rigidity over any commutative ring `R` and `{±1}` gauge uniqueness over `ℤ`.
- `PaperLib.AlgebraicTopology.Cellular.regularPosetChainComplexIsoCellular`, `PaperLib.AlgebraicTopology.Cellular.regularPosetHomologyIsoSingular`, `PaperLib.AlgebraicTopology.Cellular.regularPosetCohomologyEquivSingular`: canonical isomorphism with cellular chains and direct combinatorial reconstruction of singular homology and (over a field) singular cohomology.
- `PaperLib.AlgebraicTopology.Cellular.unitInterval_isRegularIncidenceSign` and `exists_regular_circle_not_gaugeEquivalent_without_augmentation`: realization on `[0, 1]` and necessity of the degree-`0` augmentation axiom on `|∂Δ²| ≅ S¹`.

**Literature-linked results**

- *theorem, exact match* — Massey–Lundell–Weingram gauge uniqueness of regular CW incidence signs and isomorphism between face-poset homology and singular homology. (5 declarations; Massey 1980; Lundell & Weingram 1969; Björner 1984)

**Sources**: [Massey 1980](https://doi.org/10.1007/978-1-4684-9231-6), *Singular Homology Theory*; [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*; [Björner 1984](https://doi.org/10.1016/s0195-6698(84)80012-8), *Posets, Regular CW Complexes and Bruhat Order*; [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*


### Cellular Excision and the Cellular Mayer–Vietoris Sequence for Subcomplexes

`PaperLib.AlgebraicTopology.Cellular.MayerVietoris` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/MayerVietoris.lean) · 29 public theorems · 15 definitions · 815 lines

For two subcomplexes `E, F : Topology.RelCWComplex.Subcomplex C` of a relative CW complex `(C, D)` in a Hausdorff space `X`, the complete distributive lattice structure on `Subcomplex C` (`PaperLib.Topology.CWComplex.SubcomplexLattice`) identifies `(E ⊓ F).I n = E.I n ∩ F.I n` and `(E ⊔ F).I n = E.I n ∪ F.I n`. Building on `PaperLib.AlgebraicTopology.Cellular.Subcomplex`, this module establishes cellular excision and the cellular Mayer–Vietoris sequence under standard Lean axioms:

1. **Cellular excision**: viewing `E ⊓ F` as a subcomplex of `E` and `F` as a subcomplex of `E ⊔ F` via `Subcomplex.ofLE`, the subspace inclusion `E ↪ E ⊔ F` is cellular from `(E, E ⊓ F)` to `(E ⊔ F, F)` (`PaperLib.Cellular.MayerVietoris.isCellular_subcomplexExcision`), bijects relative `n`-cells (`PaperLib.Cellular.MayerVietoris.subcomplexExcisionCellEquiv`), preserves relative cellular basis vectors (`PaperLib.Cellular.MayerVietoris.subcomplexExcisionChainGroupMap_cellularChainBasis`), and induces isomorphisms of cellular chain complexes (`PaperLib.Cellular.MayerVietoris.subcomplexExcisionChainIso`) and cellular homology groups (`PaperLib.Cellular.MayerVietoris.subcomplexExcisionHomologyIso`) over any unital ring `R`.
2. **Cellular Mayer–Vietoris sequence and witnesses**: the Mayer–Vietoris short complex `PaperLib.Cellular.MayerVietoris.subcomplexMayerVietorisShortComplex` (`C_*^{\mathrm{cell}}(E ⊓ F, D; R) ⟶ C_*^{\mathrm{cell}}(E, D; R) ⊞ C_*^{\mathrm{cell}}(F, D; R) ⟶ C_*^{\mathrm{cell}}(E ⊔ F, D; R)`) splits in every degree via explicit `R`-linear basis retraction and section maps (`PaperLib.Cellular.MayerVietoris.subcomplexMayerVietorisRetraction`, `PaperLib.Cellular.MayerVietoris.subcomplexMayerVietorisSection`, `PaperLib.Cellular.MayerVietoris.subcomplexMayerVietorisSplitting`), is short exact (`PaperLib.Cellular.MayerVietoris.shortExact_subcomplexMayerVietoris`), induces the cellular Mayer–Vietoris long exact sequence (`PaperLib.Cellular.MayerVietoris.subcomplexMayerVietorisδ` and its three exactness theorems), specializes when `E ⊓ F = ⊥` to the coproduct isomorphism (`PaperLib.Cellular.MayerVietoris.subcomplexDisjointSupChainIso`), and is witnessed by proper overlapping subcomplexes on `ℤ` (`PaperLib.Cellular.MayerVietoris.exists_proper_overlapping_subcomplexes_int`).

**Main definitions**

- `PaperLib.Cellular.MayerVietoris.subcomplexExcisionCellEquiv`, `PaperLib.Cellular.MayerVietoris.subcomplexExcisionChainGroupMap`, `PaperLib.Cellular.MayerVietoris.subcomplexExcisionChainMap`, `PaperLib.Cellular.MayerVietoris.subcomplexExcisionChainIso`, `PaperLib.Cellular.MayerVietoris.subcomplexExcisionHomologyIso`
- `PaperLib.Cellular.MayerVietoris.subcomplexMayerVietorisShortComplex`, `PaperLib.Cellular.MayerVietoris.subcomplexMayerVietorisRetraction`, `PaperLib.Cellular.MayerVietoris.subcomplexMayerVietorisSection`, `PaperLib.Cellular.MayerVietoris.subcomplexMayerVietorisSplitting`, `PaperLib.Cellular.MayerVietoris.subcomplexMayerVietorisδ`, `PaperLib.Cellular.MayerVietoris.subcomplexDisjointSupChainIso`

**Main results**

- `PaperLib.Cellular.MayerVietoris.isCellular_subcomplexExcision`, `PaperLib.Cellular.MayerVietoris.subcomplexExcisionChainGroupMap_cellularChainBasis`, `PaperLib.Cellular.MayerVietoris.isIso_subcomplexExcisionChainGroupMap`, `PaperLib.Cellular.MayerVietoris.isIso_subcomplexExcisionChainMap`
- `PaperLib.Cellular.MayerVietoris.shortExact_subcomplexMayerVietoris`, `PaperLib.Cellular.MayerVietoris.subcomplexMayerVietoris_exact₁`, `PaperLib.Cellular.MayerVietoris.subcomplexMayerVietoris_exact₂`, `PaperLib.Cellular.MayerVietoris.subcomplexMayerVietoris_exact₃`, `PaperLib.Cellular.MayerVietoris.isIso_subcomplexMayerVietoris_desc_of_inf_eq_bot`
- `PaperLib.Cellular.MayerVietoris.exists_proper_overlapping_subcomplexes_int`

**Literature-linked results**

- *theorem, exact match* — Cellular excision isomorphism and exactness of the cellular Mayer–Vietoris sequence for pairs of subcomplexes. (6 declarations; Hatcher 2002; Dold 1972; Fritsch & Piccinini 1990)

**Sources**: Hatcher 2002, *Algebraic topology*; [Dold 1972](https://doi.org/10.1007/978-3-662-00756-3), *Lectures on Algebraic Topology*; [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*; [Spanier 1990](https://openalex.org/W3107709063), *Algebraic Topology*


### Minimal CW Complexes and Minimal Topological Spaces

`PaperLib.AlgebraicTopology.Cellular.MinimalSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/MinimalSpace.lean) · 45 public theorems · 4 definitions · 759 lines

This module formalizes **minimal CW complexes** and **minimal topological spaces** (in the sense of Papadima–Suciu and d'Antonio–Delucchi): CW complexes of finite type in Hausdorff spaces whose cell counts in every degree equal their rational singular Betti numbers, and topological spaces homotopy equivalent to such complexes.

**Main declarations**

- **Definitions and equivalence invariance**:
- `PaperLib.TopologicalSpace.IsMinimalCWComplex`, `PaperLib.TopologicalSpace.isMinimalCWComplex_def`, `PaperLib.TopologicalSpace.isMinimalCWComplex_iff`, `PaperLib.TopologicalSpace.IsMinimalCWComplex.finiteType`, `PaperLib.TopologicalSpace.IsMinimalCWComplex.finite_cell`, `PaperLib.TopologicalSpace.IsMinimalCWComplex.card_cell_eq_bettiNumber`.
- `PaperLib.TopologicalSpace.IsMinimalCWSpace`, `PaperLib.TopologicalSpace.isMinimalCWSpace_def`, `PaperLib.TopologicalSpace.isMinimalCWSpace_iff`, `PaperLib.TopologicalSpace.isMinimalCWSpace_iff_exists_isMinimalCWComplex`, `PaperLib.TopologicalSpace.IsMinimalCWComplex.isMinimalCWSpace`, `PaperLib.TopologicalSpace.IsMinimalCWComplex.isMinimalCWSpace_univ`, `PaperLib.TopologicalSpace.IsMinimalCWSpace.cwType`.
- `PaperLib.ContinuousMap.HomotopyEquiv.isMinimalCWSpace`, `PaperLib.ContinuousMap.HomotopyEquiv.isMinimalCWSpace_iff`, `PaperLib.Homeomorph.isMinimalCWSpace`, `PaperLib.Homeomorph.isMinimalCWSpace_iff`, `PaperLib.Diffeomorph.isMinimalCWSpace`, `PaperLib.Diffeomorph.isMinimalCWSpace_iff`.
- **Universal vanishing of cellular differentials**:
- `PaperLib.TopologicalSpace.IsMinimalCWComplex.universalCellularIncidence_eq_zero`, `PaperLib.TopologicalSpace.IsMinimalCWComplex.cellularIncidence_eq_zero`, `PaperLib.TopologicalSpace.IsMinimalCWComplex.cellularDifferential_eq_zero`, `PaperLib.TopologicalSpace.IsMinimalCWComplex.cellularChainComplex_d_eq_zero`, `PaperLib.TopologicalSpace.IsMinimalCWComplex.cellularCochainComplex_d_eq_zero`.
- **Freeness and torsion-freeness of singular homology and cohomology**:
- `PaperLib.TopologicalSpace.IsMinimalCWSpace.nonempty_singularHomology_linearEquiv`, `PaperLib.TopologicalSpace.IsMinimalCWSpace.free_singularHomology`, `PaperLib.TopologicalSpace.IsMinimalCWSpace.finite_singularHomology`, `PaperLib.TopologicalSpace.IsMinimalCWSpace.nonempty_singularCohomology_linearEquiv`, `PaperLib.TopologicalSpace.IsMinimalCWSpace.free_singularCohomology`, `PaperLib.TopologicalSpace.IsMinimalCWSpace.finite_singularCohomology`.
- `PaperLib.TopologicalSpace.IsMinimalCWSpace.free_singularHomology_uliftInt`, `PaperLib.TopologicalSpace.IsMinimalCWSpace.isTorsionFree_singularHomology_uliftInt`, `PaperLib.TopologicalSpace.IsMinimalCWSpace.free_singularCohomology_uliftInt`, `PaperLib.TopologicalSpace.IsMinimalCWSpace.isTorsionFree_singularCohomology_uliftInt`.
- `PaperLib.TopologicalSpace.IsMinimalCWSpace.free_singularHomology_int`, `PaperLib.TopologicalSpace.IsMinimalCWSpace.isTorsionFree_singularHomology_int`, `PaperLib.TopologicalSpace.IsMinimalCWSpace.free_singularCohomology_int`, `PaperLib.TopologicalSpace.IsMinimalCWSpace.isTorsionFree_singularCohomology_int`.
- **Canonical witnesses and sharpness counterexample**:
- `PaperLib.TopologicalSpace.isMinimalCWSpace_of_isEmpty`, `PaperLib.TopologicalSpace.isMinimalCWSpace_of_contractibleSpace`, `PaperLib.TopologicalSpace.isMinimalCWComplex_sphereCWComplex`, `PaperLib.TopologicalSpace.isMinimalCWSpace_sphere`, `PaperLib.TopologicalSpace.isMinimalCWSpace_topCatSphere`, `PaperLib.TopologicalSpace.isMinimalCWComplex_complexProjectiveSpace`, `PaperLib.TopologicalSpace.isMinimalCWSpace_complexProjectiveSpace`.
- `PaperLib.TopologicalSpace.not_isTorsionFree_singularCohomology_realProjectiveSpace_two`, `PaperLib.TopologicalSpace.not_isMinimalCWSpace_realProjectiveSpace_two`.

**Literature-linked results**

- *theorem, close match* — Vanishing of cellular differentials, torsion-freeness and freeness of integral (co)homology of minimal spaces, minimality of Sⁿ and ℂPⁿ, and non-minimality of ℝP². (6 declarations; Papadima & Suciu 2002)

**Sources**: [Papadima & Suciu 2002](https://doi.org/10.1006/aima.2001.2023), *Higher Homotopy Groups of Complements of Complex Hyperplane Arrangements*; [d'Antonio & Delucchi 2015](https://doi.org/10.4171/jems/508), *Minimality of toric arrangements*; [Randell 2002](https://doi.org/10.1090/s0002-9939-02-06412-2), *Morse theory, Milnor fibers and minimality of hyperplane arrangements*; [Milnor 1963](https://doi.org/10.1515/9781400881802), *Morse Theory*; [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*


### Coordinate Presentation and Tensor Base Change of Module-Valued Cellular Chains

`PaperLib.AlgebraicTopology.Cellular.ModuleChains` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/ModuleChains.lean) · 11 public theorems · 4 definitions · 371 lines

This module constructs the canonical finitely supported coordinate equivalences identifying module-valued cellular chain groups `C_n^{\mathrm{cell}}(C, D; M)` with `cell C n →₀ M` over any unital ring `R`, proves the incidence-sum formula for the cellular differential on single-cell coordinate generators, and establishes the canonical tensor-product base-change isomorphism `C_*^{\mathrm{cell}}(C, D; R) ⊗_R M ≅ C_*^{\mathrm{cell}}(C, D; M)` of chain complexes over any commutative ring `R`, unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Cellular.ModuleChains.cellularChainModuleLinearEquiv`, `PaperLib.Cellular.ModuleChains.cellularChainModuleAddEquiv`: finitely supported coordinate equivalences identifying `C_n^{\mathrm{cell}}(C, D; M)` with `cell C n →₀ M`.
- `PaperLib.Cellular.ModuleChains.cellularChainGroupTensorLinearEquiv`: degreewise `R`-linear tensor base-change isomorphism `(C_n^{\mathrm{cell}}(C, D; R) ⊗_R M) ≃ₗ[R] C_n^{\mathrm{cell}}(C, D; M)`.
- `PaperLib.Cellular.ModuleChains.cellularChainComplexTensorIso`: canonical chain-complex isomorphism `C_*^{\mathrm{cell}}(C, D; R) ⊗_R M ≅ C_*^{\mathrm{cell}}(C, D; M)`.

**Main results**

- `PaperLib.Cellular.ModuleChains.cellularChainModuleLinearEquiv_symm_single`, `PaperLib.Cellular.ModuleChains.cellularChainModuleLinearEquiv_apply`, `PaperLib.Cellular.ModuleChains.cellularChainModuleAddEquiv_symm_single`, `PaperLib.Cellular.ModuleChains.cellularChainModuleAddEquiv_apply`: evaluation on single-cell coordinate generators and coproduct summand embeddings.
- `PaperLib.Cellular.ModuleChains.cellularChainModuleLinearEquiv_differential_symm_single`, `PaperLib.Cellular.ModuleChains.cellularChainModuleAddEquiv_differential_symm_single`: explicit cellular differential formula on single-cell generators in terms of `cellularBoundaryColumn`.
- `PaperLib.Cellular.ModuleChains.cellularChainGroupTensorLinearEquiv_tmul_basis`, `PaperLib.Cellular.ModuleChains.cellularChainComplexTensorIso_hom_f`, `PaperLib.Cellular.ModuleChains.cellularChainComplexTensorIso_inv_f`: evaluation on basis pure tensors and degreewise forward/inverse component formulas.

**Literature-linked results**

- *theorem, exact match* — Coordinate identification and tensor-product base change for module-valued cellular chain complexes. (3 declarations; Dold 1972; Hatcher 2002)

**Sources**: [Dold 1972](https://doi.org/10.1007/978-3-662-00756-3), *Lectures on Algebraic Topology*; Hatcher 2002, *Algebraic topology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Cellular Chain Complex, First Homology, and Universal Coefficients for Polygonal Complexes

`PaperLib.AlgebraicTopology.Cellular.PolygonalComplexHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/PolygonalComplexHomology.lean) · 91 public theorems · 44 definitions · 1,497 lines

This module develops the cellular $1$-cochain calculus, cellular chain complex $(C_2, C_1, C_0)$, first cellular homology $H_1(C; R)$, orientation isomorphism with `TauCeti.SerreGraph.incidenceBoundary` and `TauCeti.SerreGraph.IsSpanningForest.cycleBasis`, rational universal coefficients $\mathbb{Q} \otimes_{\mathbb{Z}} H_1(C; \mathbb{Z}) \simeq H_1(C; \mathbb{Q})$, finite-dimensionality and Euler–cycle rank identities, and the abelian cohomology universal coefficient isomorphism $H^1(C; G) \simeq \mathrm{Hom}(H_1(C; \mathbb{Z}), G)$ for an arbitrary commutative group $G$, built on `TauCeti.PolygonalComplex`.

**Main definitions**

- `PaperLib.PolygonalComplex.dartPath`, `PaperLib.PolygonalComplex.faceBoundary`: oriented dart paths and closed polygonal face boundary paths in `C.graph`.
- `PaperLib.PolygonalComplex.Cochain1`, `PaperLib.PolygonalComplex.evalPath`, `PaperLib.PolygonalComplex.coboundary0`, `PaperLib.PolygonalComplex.coboundary1`, `PaperLib.PolygonalComplex.IsCocycle1`, `PaperLib.PolygonalComplex.IsCoboundary1`: $1$-cochains, path holonomy, $0$- and $1$-coboundaries, cocycles, and coboundaries.
- `PaperLib.PolygonalComplex.Chain0`, `PaperLib.PolygonalComplex.dartRel`, `PaperLib.PolygonalComplex.Chain1`, `PaperLib.PolygonalComplex.chain1Dart`, `PaperLib.PolygonalComplex.Chain2`, `PaperLib.PolygonalComplex.boundary1`, `PaperLib.PolygonalComplex.pathChain1`, `PaperLib.PolygonalComplex.faceBoundaryChain1`, `PaperLib.PolygonalComplex.boundary2`, `PaperLib.PolygonalComplex.Cycle1`, `PaperLib.PolygonalComplex.Boundary1`, `PaperLib.PolygonalComplex.Boundary1Sub`, `PaperLib.PolygonalComplex.FirstHomology`, `PaperLib.PolygonalComplex.firstHomologyMk`: cellular chain complex and first homology over an arbitrary ring `R`.
- `PaperLib.PolygonalComplex.chain1EquivFinsupp`, `PaperLib.PolygonalComplex.cycle1EquivIncidenceKer`: orientation isomorphism with `TauCeti.SerreGraph.incidenceBoundary`.
- `PaperLib.PolygonalComplex.firstHomologyBaseChangeRatEquiv`: rational universal coefficients.
- `PaperLib.PolygonalComplex.Cochain1.evalChain1`, `PaperLib.PolygonalComplex.Cocycle1Subgroup`, `PaperLib.PolygonalComplex.Coboundary1Subgroup`, `PaperLib.PolygonalComplex.cohomology1MulEquivHomFirstHomology`: abelian cohomology universal coefficient isomorphism $H^1(C; G) \simeq \mathrm{Hom}(H_1(C; \mathbb{Z}), G)$.

**Main results**

- `PaperLib.PolygonalComplex.boundary1_comp_boundary2`: chain complex identity $\partial_1 \circ \partial_2 = 0$.
- `PaperLib.PolygonalComplex.finrank_cycle1_add_card`, `PaperLib.PolygonalComplex.finrank_firstHomology_add_finrank_boundary1Sub`, `PaperLib.PolygonalComplex.finrank_firstHomology_le`: cycle rank identity and Betti number bounds.
- `PaperLib.PolygonalComplex.isCocycle1_iff_evalChain1_boundary1_eq_one`, `PaperLib.PolygonalComplex.isCoboundary1_iff_forall_evalChain1_cycle1_eq_one`, `PaperLib.PolygonalComplex.exists_cocycle1_not_isCoboundary1_iff_exists_hom_ne_one`, `PaperLib.PolygonalComplex.finrank_firstHomology_pos_iff_exists_cocycle1_not_isCoboundary1`: cohomological detection of nontrivial first homology.

**Sources**: Hatcher 2002, *Algebraic topology*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*


### Singular Homology, Additive Cohomology, Euler Characteristic, and Rigidity of `HPⁿ`

`PaperLib.AlgebraicTopology.Cellular.QuaternionicProjectiveSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/QuaternionicProjectiveSpace.lean) · 28 public theorems · 7 definitions · 626 lines

The classical finite CW structure `TauCeti.QuaternionicProjectiveSpace.cwComplex` on quaternionic projective space `HPⁿ` (`TauCeti.QuaternionicProjectiveSpace`) has a single cell in each dimension `0, 4, 8, …, 4n` and no cells in other dimensions. Because no two cells ever sit in adjacent dimensions, every differential in the cellular chain complex of `HPⁿ` vanishes identically for coefficients in any abelian category with countable coproducts.

**Main definitions**

- `PaperLib.QuaternionicProjectiveSpace.singularHomologyIso`: canonical isomorphism `H₄ᵢ(HPⁿ; R) ≅ R` for `i ≤ n`.
- `PaperLib.QuaternionicProjectiveSpace.projective_singularHomology`: scoped instance showing that `Hₘ(HPⁿ; R)` is projective in every degree for projective `R`.
- `PaperLib.QuaternionicProjectiveSpace.singularCohomologyEquiv` and `PaperLib.QuaternionicProjectiveSpace.singularCohomologyEquivSelf`: linear equivalences `H⁴ⁱ(HPⁿ; R, M) ≃ₗ[k] (R ⟶ M)` and `H⁴ⁱ(HPⁿ; k, M) ≃ₗ[k] M` for `i ≤ n`, with `free_*` and `finite_*` scoped instances for `k` and `ℤ` coefficients.
- `PaperLib.QuaternionicProjectiveSpace.homeomorphComplexProjectiveSpaceZero`: canonical homeomorphism `HP⁰ ≃ₜ CP⁰`, together with `instContractibleSpaceZero`.

**Main results**

- `PaperLib.QuaternionicProjectiveSpace.cellularChainComplex_d_eq_zero`, `PaperLib.QuaternionicProjectiveSpace.isZero_singularHomology_of_not_dvd`, and `PaperLib.QuaternionicProjectiveSpace.isZero_singularHomology_of_lt`: vanishing cellular differentials and vanishing of singular homology outside degrees `4i ≤ 4n`.
- `PaperLib.QuaternionicProjectiveSpace.isZero_singularCohomology_of_not_dvd`, `PaperLib.QuaternionicProjectiveSpace.isZero_singularCohomology_of_lt`, `PaperLib.QuaternionicProjectiveSpace.finrank_singularCohomology`, and `PaperLib.QuaternionicProjectiveSpace.finrank_singularCohomology_int`: vanishing and exact Betti-rank formulas for singular cohomology.
- `PaperLib.QuaternionicProjectiveSpace.cwEulerChar_cwComplex`, `PaperLib.QuaternionicProjectiveSpace.eulerChar_quaternionicProjectiveSpace`, `PaperLib.QuaternionicProjectiveSpace.finsum_finrank_singularCohomology`, and `PaperLib.QuaternionicProjectiveSpace.finsum_finrank_singularCohomology_int`: cellular, topological, and cohomological Euler characteristic formulas `χ(HPⁿ) = n + 1`.
- `PaperLib.QuaternionicProjectiveSpace.contractibleSpace_iff` and `PaperLib.QuaternionicProjectiveSpace.not_contractibleSpace`: sharp contractibility dichotomy.
- `PaperLib.QuaternionicProjectiveSpace.nonempty_homotopyEquiv_tfae`, `PaperLib.QuaternionicProjectiveSpace.nonempty_homotopyEquiv_iff`, and `PaperLib.QuaternionicProjectiveSpace.nonempty_homeomorph_iff`: homotopy and topological rigidity within the quaternionic projective family.
- `PaperLib.QuaternionicProjectiveSpace.nonempty_homotopyEquiv_complexProjectiveSpace_tfae`, `PaperLib.QuaternionicProjectiveSpace.nonempty_homotopyEquiv_complexProjectiveSpace_iff`, and `PaperLib.QuaternionicProjectiveSpace.nonempty_homeomorph_complexProjectiveSpace_iff`: incomparability between quaternionic and complex projective spaces outside dimension zero.

**Literature-linked results**

- *theorem, exact match* — Degree-`4k` homology/cohomology computation and Euler characteristic `n + 1` of `ℍPⁿ` from its single-cell-per-`4k` CW decomposition. (6 declarations; Hatcher 2002; Milnor & Stasheff 1974)

**Sources**: Hatcher 2002, *Algebraic topology*; [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*


### Signed Incidence Calculus and Codimension-Two Pairing on Regular CW Complexes

`PaperLib.AlgebraicTopology.Cellular.RegularIncidence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/RegularIncidence.lean) · 37 public theorems · 4 definitions · 767 lines

For a regular relative CW complex `(C, D)` in a Hausdorff space `X` (`RelCWComplex.IsRegular C`), attaching maps are closed embeddings, open cells are either disjoint from or wholly contained in adjacent-dimension cell frontiers, and cellular incidence numbers reduce to signed combinatorial invariants of the face poset `FacePoset C`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.AlgebraicTopology.Cellular.cellFrontierSubcomplex`: the frontier of a cell `e : FacePoset C` as a subcomplex of `C` under `HasCellClosureProperty C`.
- `PaperLib.AlgebraicTopology.Cellular.integralCellularIncidence`: the integral cellular incidence number `[j : i]_ℤ ∈ ℤ` defined via universe-lifted integer coefficients `ULift.{w} ℤ`.
- `PaperLib.AlgebraicTopology.Cellular.codimTwoCells`: the `Finset` of intermediate `(n + 1)`-cells strictly between an `n`-cell `k` and an `(n + 2)`-cell `j` in `FacePoset C`.
- `PaperLib.AlgebraicTopology.Cellular.codimTwoCellsEquivIoo`: canonical bijection between `codimTwoCells C n k j` and the open face-poset interval `Set.Ioo ⟨n, k⟩ ⟨n + 2, j⟩`.

**Main results**

- `PaperLib.AbstractSimplicialComplex.isRegular_realizationCWComplex`: every simplicial realization `realizationCWComplex K` of an abstract simplicial complex with linearly ordered vertices is a regular CW complex.
- `PaperLib.AlgebraicTopology.Cellular.openCell_subset_cellFrontier_iff_nonempty_inter`, `PaperLib.AlgebraicTopology.Cellular.facePoset_lt_succ_iff_nonempty_inter`, `PaperLib.AlgebraicTopology.Cellular.cellAttachingMap_injective`: adjacent-dimension open-cell frontier dichotomy and injectivity of attaching maps in Hausdorff regular relative CW complexes.
- `PaperLib.AlgebraicTopology.Cellular.cellularIncidence_eq_zero_of_disjoint`, `PaperLib.AlgebraicTopology.Cellular.cellularIncidence_eq_zero_of_not_lt`, `PaperLib.AlgebraicTopology.Cellular.isUnit_cellularIncidence_of_lt`, `PaperLib.AlgebraicTopology.Cellular.integralCellularIncidence_eq_one_or_neg_one_of_lt`, `PaperLib.AlgebraicTopology.Cellular.integralCellularIncidence_mem_sign_set`: signed `{-1, 0, +1}` incidence trichotomy over `ℤ` and unit/zero dichotomy over arbitrary unital rings.
- `PaperLib.AlgebraicTopology.Cellular.mem_support_cellularBoundaryColumn_iff`, `PaperLib.AlgebraicTopology.Cellular.support_cellularBoundaryColumn_eq`: ring-independence of the support of regular cellular boundary columns over nontrivial rings.
- `PaperLib.AlgebraicTopology.Cellular.exists_endpoints_integralCellularIncidence_zero`, `PaperLib.AlgebraicTopology.Cellular.finsum_integralCellularIncidence_zero`: endpoint sign pair and augmentation vanishing for `1`-cells of a regular CW complex.
- `PaperLib.AlgebraicTopology.Cellular.sum_codimTwoCells_integralCellularIncidence_mul`, `PaperLib.AlgebraicTopology.Cellular.sum_codimTwoCells_cellularIncidence_mul`, `PaperLib.AlgebraicTopology.Cellular.card_filter_pos_eq_card_filter_neg_codimTwoCells`, `PaperLib.AlgebraicTopology.Cellular.even_card_codimTwoCells`, `PaperLib.AlgebraicTopology.Cellular.even_natCard_Ioo_codimTwo`, `PaperLib.AlgebraicTopology.Cellular.integralCellularIncidence_mul_eq_neg_of_codimTwoCells_pair`, `PaperLib.AlgebraicTopology.Cellular.cellularIncidence_mul_add_eq_zero_of_codimTwoCells_pair`: codimension-two incidence cancellation, evenness parity of codimension-two intervals, and the diamond sign-cancellation law.
- `PaperLib.AlgebraicTopology.Cellular.hasCellClosureProperty_sphere_not_isUnit_incidence`, `PaperLib.AlgebraicTopology.Cellular.not_mem_sign_set_realProjectiveSpace_two`: sharpness of regularity on the minimal CW structures of `S¹` and `ℝP²`.

**Literature-linked results**

- *theorem, exact match* — Regularity of simplicial realizations and `{0, ±1}` characterization of integral incidence numbers on regular CW complexes. (4 declarations; Massey 1980; Lundell & Weingram 1969; Björner 1984)

**Sources**: [Massey 1980](https://doi.org/10.1007/978-1-4684-9231-6), *Singular Homology Theory*; [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*; [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*; [Björner 1984](https://doi.org/10.1016/s0195-6698(84)80012-8), *Posets, Regular CW Complexes and Bruhat Order*


### Differential Scaling and Cochain Conversion of Reidemeister Torsion

`PaperLib.AlgebraicTopology.Cellular.ReidemeisterTorsion.CochainScaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/ReidemeisterTorsion/CochainScaling.lean) · 50 public theorems · 11 definitions · 1,035 lines

Flags: 1 formalization caveat

This module develops scalar differential rescaling for `ℤ`-graded chain and cochain complexes of modules over a commutative ring `R`, establishes the differential scaling laws for Reidemeister torsion of based chain complexes (with and without homology bases) over a field `F`, and builds the regrading bridge defining Reidemeister torsion and its differential scaling law for based cochain complexes over `F`.

**Main definitions**

- `PaperLib.ChainComplex.scaleD`, `PaperLib.CochainComplex.scaleD`: differential rescaling of `ℤ`-graded chain and cochain complexes in `ModuleCat R`.
- `PaperLib.ChainComplex.scaleDIso`, `PaperLib.CochainComplex.scaleDIso`: canonical isomorphisms between a unit-scaled complex and the original complex, yielding `PaperLib.ChainComplex.acyclic_scaleD_iff` and `PaperLib.CochainComplex.acyclic_scaleD_iff`.
- `PaperLib.ChainComplex.reidemeisterTorsion_scaleD`, `PaperLib.ChainComplex.reidemeisterTorsionWithHomology_map`, `PaperLib.ChainComplex.reidemeisterTorsionWithHomology_scaleD`, `PaperLib.ChainComplex.reidemeisterTorsionWithHomology_scaleD_homology`: differential scaling laws for Reidemeister torsion of based chain complexes with and without homology bases.
- `PaperLib.CochainComplex.toChainComplex`, `PaperLib.CochainComplex.reidemeisterTorsion`: cochain-to-chain regrading via `ChainComplex.regradeEquivalence (ModuleCat F) 0` and cochain Reidemeister torsion.
- `PaperLib.CochainComplex.acyclic_toChainComplex_iff`, `PaperLib.CochainComplex.reidemeisterTorsion_eq_zero_iff`, `PaperLib.CochainComplex.reidemeisterTorsion_ne_zero`, `PaperLib.CochainComplex.reidemeisterTorsion_scaleD`, `PaperLib.CochainComplex.reidemeisterTorsion_scaleD_of_supported_Icc`, `PaperLib.CochainComplex.weightedEulerExponent_rev`, `PaperLib.CochainComplex.weightedEulerExponent_rev_of_eulerChar_eq_zero`: acyclicity, vanishing criterion, differential scaling law, finite `[0, N]` range form, and reversed-index identity for cochain Reidemeister torsion.
- `PaperLib.ChainComplex.twoTermScaleWitness`, `PaperLib.ChainComplex.reidemeisterTorsion_twoTermScaleWitness`, `PaperLib.ChainComplex.reidemeisterTorsion_twoTermZeroWitness`, `PaperLib.CochainComplex.twoTermScaleWitness`, `PaperLib.CochainComplex.twoTermScaleWitness_mul`, `PaperLib.CochainComplex.reidemeisterTorsion_twoTermScaleWitness`: concrete two-term acyclic and non-acyclic witnesses over any field `F`.

**Literature-linked results**

- *theorem, close match* — Differential scaling laws for chain and cochain Reidemeister torsion (with and without homology bases). (5 declarations; Milnor 1962; Turaev 1986)

**Sources**: [Milnor 1962](https://doi.org/10.2307/1970268), *A Duality Theorem for Reidemeister Torsion*; [Milnor 1966](https://doi.org/10.1090/s0002-9904-1966-11484-2), *Whitehead torsion*; [Turaev 1986](https://doi.org/10.1070/rm1986v041n01abeh003204), *Reidemeister torsion in knot theory*; [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*


### Fox Jacobian Matrices, Reidemeister–Schreier Cyclic Coverings, and Linear Pencils

`PaperLib.AlgebraicTopology.Cellular.ReidemeisterTorsion.FoxJacobian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/ReidemeisterTorsion/FoxJacobian.lean) · 57 public theorems · 11 definitions · 965 lines

Building on `PaperLib.GroupTheory.FreeGroup.FoxCalculus`, this module develops the matrix calculus of evaluated Fox Jacobians over rings, the Reidemeister–Schreier generator and relator lifts for finite cyclic coverings of deficiency-$1$ Seifert presentations, block flattening and companion cyclic shift matrices $C_q(x)$, and the Reidemeister–Schreier Fox Jacobian linear pencil theorem identifying the cyclic-covering Fox Jacobian with $\Upsilon(V - t U)(x)$.

**Main declarations**

- `PaperLib.FreeGroup.foxJacobianMatrix`, `PaperLib.FreeGroup.foxJacobianMatrix_def`, `PaperLib.FreeGroup.foxJacobianMatrix_apply`, `PaperLib.FreeGroup.foxJacobianMatrix_eq_foxDeriv`, `PaperLib.FreeGroup.sum_foxJacobianMatrix_mul_sub_one`, `PaperLib.FreeGroup.foxJacobianMatrix_mulVec_sub_one`, `PaperLib.FreeGroup.foxJacobianMatrix_mulVec_sub_one_eq_zero`, `PaperLib.FreeGroup.foxJacobianMatrix_inv_of_map_eq_one`, `PaperLib.FreeGroup.foxJacobianMatrix_mul_of_map_eq_one`, `PaperLib.FreeGroup.foxJacobianMatrix_conj_of_map_eq_one`, `PaperLib.FreeGroup.foxJacobianMatrix_lift`, `PaperLib.FreeGroup.foxGroupDeriv_commutator_left_of_ne`, `PaperLib.FreeGroup.foxGroupDeriv_commutator_ne_zero`, `PaperLib.FreeGroup.exists_foxGroupDeriv_commutator_ne_zero`: evaluated Fox Jacobian matrices of relator families, Fox's fundamental row-sum and matrix-vector identities, Tietze-type relator-product, inverse, and conjugation formulas, the multivariable Fox Jacobian chain rule, and general-alphabet commutator witnesses.
- `PaperLib.FreeGroup.reidemeisterSchreierMeridian`, `PaperLib.FreeGroup.reidemeisterSchreierGenerator`, `PaperLib.FreeGroup.reidemeisterSchreierCoveringHom`, `PaperLib.FreeGroup.reidemeisterSchreierSheetWord`, `PaperLib.FreeGroup.reidemeisterSchreierRelator`, `PaperLib.FreeGroup.reidemeisterSchreierCoveringHom_meridian`, `PaperLib.FreeGroup.reidemeisterSchreierCoveringHom_generator`, `PaperLib.FreeGroup.reidemeisterSchreierCoveringHom_sheetWord`, `PaperLib.FreeGroup.reidemeisterSchreierCoveringHom_relator`, `PaperLib.FreeGroup.foxGroupDeriv_reidemeisterSchreierSheetWord`, `PaperLib.FreeGroup.foxGroupDeriv_meridian_reidemeisterSchreierSheetWord`, `PaperLib.FreeGroup.map_foxGroupDeriv_reidemeisterSchreierSheetWord`, `PaperLib.FreeGroup.foxGroupDeriv_meridian_reidemeisterSchreierRelator`, `PaperLib.FreeGroup.map_foxGroupDeriv_meridian_reidemeisterSchreierRelator`: Reidemeister–Schreier cyclic covering lifts, conjugation equivariance of the covering homomorphism, and Fox partial derivatives of sheet-lifted words and relators with respect to sheet and meridian generators.
- `PaperLib.Matrix.flattenBlock`, `PaperLib.Matrix.companionCyclicShift`, `PaperLib.Matrix.upsilonLinearPencil`, `PaperLib.Matrix.reidemeisterSchreierJacobian`, `PaperLib.Matrix.companionCyclicShift_one_apply`, `PaperLib.Matrix.trace_companionCyclicShift_of_one_lt`, `PaperLib.Matrix.det_companionCyclicShift_two`, `PaperLib.Matrix.upsilonLinearPencil_eq_reidemeisterSchreierJacobian`, `PaperLib.Matrix.flattenBlock_upsilonLinearPencil`, `PaperLib.FreeGroup.reidemeisterSchreierFoxJacobian`, `PaperLib.FreeGroup.reidemeisterSchreierFoxJacobian_eq_reidemeisterSchreierJacobian`, `PaperLib.FreeGroup.reidemeisterSchreierFoxJacobian_eq_upsilonLinearPencil`, `PaperLib.FreeGroup.reidemeisterSchreierFoxJacobian_augmentation`, `PaperLib.FreeGroup.exists_reidemeisterSchreierFoxJacobian_nontrivial`: block matrix flattening, companion cyclic shift matrices $C_q(x)$ and their trace and determinant laws, the Reidemeister–Schreier Fox Jacobian linear pencil theorem, canonical cyclic-cover augmentation representations, and `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, close match* — Fox fundamental identity and identification of the Reidemeister-Schreier cyclic cover Fox Jacobian with the Seifert linear pencil Upsilon(V - tU). (5 declarations; Fox 1953; Turaev 1986; Kirk & Livingston 1999)

**Sources**: [Fox 1953](https://doi.org/10.2307/1969736), *Free Differential Calculus. I: Derivation in the Free Group Ring*; [Milnor 1962](https://doi.org/10.2307/1970268), *A Duality Theorem for Reidemeister Torsion*; [Turaev 1986](https://doi.org/10.1070/rm1986v041n01abeh003204), *Reidemeister torsion in knot theory*; [Kirk & Livingston 1999](https://doi.org/10.1016/s0040-9383(98)00039-1), *TWISTED ALEXANDER INVARIANTS, REIDEMEISTER TORSION, AND CASSON–GORDON INVARIANTS*


### Cellular Sheaf Heat Flow, Spectral Gaps, and Subspace-Restricted Diffusion

`PaperLib.AlgebraicTopology.Cellular.SheafDiffusion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/SheafDiffusion.lean) · 82 public theorems · 16 definitions · 1,252 lines

Flags: 2 formalization caveats

Heat diffusion on finite cellular sheaves over oriented graphs, spectral-gap exponential convergence to global sections, subspace-restricted sheaf Laplacians, harmonic extensions, and the vertex-subset specialization (Hansen–Ghrist 2019, 2021), verified under standard Lean axioms.

**Main definitions**

- `CellularSheaf.Sheaf.heatFlow`: continuous-time sheaf heat semigroup `exp(-(α t) L_F)`.
- `CellularSheaf.Sheaf.spectralGap`: Rayleigh infimum spectral gap on `H⁰(G; F)ᗮ`.
- `CellularSheaf.Sheaf.restrictedCoboundary`, `Sheaf.restrictedLaplacianOp`, `Sheaf.SubspaceRelativeCohomologyZero`, `Sheaf.restrictedLaplacianEquiv`, `Sheaf.restrictedSpectralGap`: subspace-restricted operators and spectral gap.
- `CellularSheaf.Sheaf.IsSubspaceHarmonicExtension`, `Sheaf.subspaceHarmonicShift`, `Sheaf.subspaceHarmonicExtension`, `Sheaf.restrictedFlow`: subspace harmonic extension and flow.
- `CellularSheaf.vertexFreeSubspace`, `Sheaf.RelativeCohomologyZero`, `Sheaf.IsHarmonicExtension`, `Sheaf.harmonicExtension`: vertex-subset Dirichlet specialization.

**Main results**

- `CellularSheaf.Sheaf.hasDerivAt_heatFlow`, `Sheaf.eq_heatFlow_of_hasDerivWithinAt`, `Sheaf.norm_heatFlow_sub_starProjection_le`, `Sheaf.discord_heatFlow_le`, `CellularSheaf.Sheaf.tendsto_heatFlow_starProjection`: ODE characterization and exponential convergence of unrestricted sheaf diffusion.
- `CellularSheaf.Sheaf.restrictedLaplacianOp_bijective`, `CellularSheaf.Sheaf.exists_pos_inner_restrictedLaplacianOp`, `CellularSheaf.Sheaf.restrictedSpectralGap_pos`: coercivity and invertibility under `SubspaceRelativeCohomologyZero`.
- `CellularSheaf.Sheaf.isSubspaceHarmonicExtension_iff_isMinOn_discord`, `CellularSheaf.Sheaf.existsUnique_isSubspaceHarmonicExtension`, `CellularSheaf.Sheaf.tendsto_restrictedFlow_subspaceHarmonicExtension`: variational harmonic extension and exponential convergence of subspace-restricted diffusion.
- `CellularSheaf.Sheaf.existsUnique_isHarmonicExtension_of_relativeCohomologyZero`, `CellularSheaf.Sheaf.tendsto_vertexRestrictedFlow_harmonicExtension`: vertex-subset harmonic extension and diffusion convergence.

**Literature-linked results**

- *theorem, exact match* — ODE characterization of sheaf heat flow, Dirichlet-energy minimization and uniqueness of harmonic extensions under `H⁰(G, B; F) = 0`, and asymptotic convergence of boundary-clamped diffusion. (5 declarations; Hansen & Ghrist 2021; Hansen & Ghrist 2019)

**Sources**: [Hansen & Ghrist 2021](https://doi.org/10.1137/20m1341088), *Opinion Dynamics on Discourse Sheaves*; [Hansen & Ghrist 2019](https://doi.org/10.1007/s41468-019-00038-7), *Toward a spectral theory of cellular sheaves*; [Curry 2014](https://doi.org/10.48550/arxiv.1303.3255), *Sheaves, Cosheaves and Applications*


### Subcomplex Cellular Chains, Incidence Rigidity, and Relative Quotient Splitting

`PaperLib.AlgebraicTopology.Cellular.Subcomplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/Subcomplex.lean) · 51 public theorems · 18 definitions · 877 lines

For a relative CW complex `(C, D)` in a Hausdorff space `X` and a subcomplex `E : Topology.RelCWComplex.Subcomplex C`, the relative cells of `(C, D)` partition into the cells `E.I n` of `(E, D)` and the complementary cells `(E.I n)ᶜ` of `(C, E)` (`Topology.RelCWComplex.Subcomplex.relCWComplex`). This module establishes the cellular chain and homology consequences of this partition for a single subcomplex (cellular excision and the cellular Mayer–Vietoris sequence for pairs of subcomplexes are developed in `PaperLib.AlgebraicTopology.Cellular.MayerVietoris`):

1. **Subcomplex inclusions and quotient cellular maps**: the subspace inclusions `TauCeti.subcomplexHomOfLE` (`F ↪ E` for `F ≤ E`) and `TauCeti.subcomplexInclusion` (`E ↪ C`), their functoriality, cellularity (`TauCeti.isCellular_subcomplexHomOfLE`, `TauCeti.isCellular_subcomplexInclusion`), cellularity of the identity as a quotient map `q_E : (C, D) → (C, E)` (`TauCeti.isCellular_subcomplexQuotient`), and induced chain maps (`TauCeti.subcomplexChainMap`, `TauCeti.subcomplexHomOfLEChainMap`, `TauCeti.subcomplexQuotientChainMap`).
2. **Basis action and incidence rigidity**: over any unital ring `R`, subcomplex inclusions preserve cellular basis vectors (`TauCeti.subcomplexChainGroupMap_cellularChainBasis`, `TauCeti.subcomplexHomOfLEChainGroupMap_cellularChainBasis`), cellular incidence coefficients restrict unchanged (`TauCeti.cellularIncidence_subcomplex`) and vanish across subcomplex boundaries (`TauCeti.cellularIncidence_eq_zero_of_mem_of_notMem`), and the quotient chain map annihilates cells of `E` (`TauCeti.subcomplexQuotientChainGroupMap_cellularChainBasis_of_mem`) while preserving complementary cells (`TauCeti.subcomplexQuotientChainGroupMap_cellularChainBasis_of_notMem`), yielding `TauCeti.cellularIncidence_relCWComplex`.
3. **Degreewise split short exactness and separation witness**: `TauCeti.subcomplexChainShortComplex` splits in every degree via explicit `R`-linear basis retraction and section maps (`TauCeti.subcomplexChainRetraction`, `TauCeti.subcomplexChainSection`, `TauCeti.subcomplexChainSplitting`, `TauCeti.subcomplexChainLinearEquivProd`), is short exact (`TauCeti.shortExact_subcomplexChainShortComplex`), induces the long exact cellular homology sequence (`TauCeti.subcomplexCellularHomologyδ` and its three exactness theorems), and admits a domain-authentic separation witness on `ℤ` (`TauCeti.exists_nontrivial_subcomplex_mono_not_epi_int`).

**Main declarations**

- `TauCeti.subcomplexInclusion`, `TauCeti.subcomplexHomOfLE`, `TauCeti.isCellular_subcomplexInclusion`, `TauCeti.isCellular_subcomplexHomOfLE`, `TauCeti.isCellular_subcomplexQuotient`
- `TauCeti.subcomplexChainMap`, `TauCeti.subcomplexHomOfLEChainMap`, `TauCeti.subcomplexQuotientChainMap`
- `TauCeti.cellularIncidence_subcomplex`, `TauCeti.cellularIncidence_eq_zero_of_mem_of_notMem`, `TauCeti.subcomplexQuotientChainGroupMap_cellularChainBasis_of_mem`, `TauCeti.subcomplexQuotientChainGroupMap_cellularChainBasis_of_notMem`, `TauCeti.cellularIncidence_relCWComplex`
- `TauCeti.subcomplexChainShortComplex`, `TauCeti.subcomplexChainRetraction`, `TauCeti.subcomplexChainSection`, `TauCeti.subcomplexChainSplitting`, `TauCeti.subcomplexChainLinearEquivProd`, `TauCeti.shortExact_subcomplexChainShortComplex`, `TauCeti.subcomplexCellularHomologyδ`
- `TauCeti.exists_nontrivial_subcomplex_mono_not_epi_int`

**Literature-linked results**

- *theorem, exact match* — Incidence preservation for subcomplexes and exactness/splitting of the relative cellular chain sequence of a CW triple `(C, E, D)`. (4 declarations; Hatcher 2002; Fritsch & Piccinini 1990)

**Sources**: Hatcher 2002, *Algebraic topology*; [Dold 1972](https://doi.org/10.1007/978-3-662-00756-3), *Lectures on Algebraic Topology*; [Fritsch & Piccinini 1990](https://doi.org/10.1017/cbo9780511983948), *Cellular Structures in Topology*; [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*


### Twisted Cellular Homology, Twisted Euler–Poincaré, and 2-Skeleton Invariance

`PaperLib.AlgebraicTopology.Cellular.Twisted` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cellular/Twisted.lean) · 32 public theorems · 39 definitions · 1,498 lines

Twisted cellular homology on relative and absolute CW complexes, cellular–singular comparison, twisted Euler–Poincaré over a division ring, and 2-skeleton invariance of `H₀` and `H₁`.

**Main declarations**

- **Pairs & skeleta**: `TopPair.twistedHomologyEmptyIso`, `TauCeti.twistedHomologyDiskBoundaryPairIso`, `TauCeti.isZero_twistedHomology_skeletonPair_of_ne`, `TauCeti.twistedCellularChainGroupIso`.
- **Chain complex & comparison**: `TauCeti.twistedCellularChainComplex`, `TauCeti.twistedCellularHomologyIso`, `TauCeti.twistedCellularSingularHomologyIso`, `TauCeti.twistedCellularSingularHomologyIsoOfCWComplex`, `TauCeti.twistedCellularSingularHomologyIsoUniv`.
- **Euler–Poincaré & 2-complexes**: `TauCeti.finsum_finrank_twistedHomology_of_finite_cwComplex`, `TauCeti.finrank_twistedHomology_twoComplex`, `TauCeti.cwEulerChar_eq_finrank_twistedHomology_two`, `TauCeti.cwEulerChar_eq_zero_iff_isZero_twistedHomology_two`.
- **Group homology & witness**: `TauCeti.twistedHomologyIsoGroupHomologyOfIsAspherical`, `TauCeti.twistedHomologyZeroIsoGroupHomology`, `TauCeti.twistedHomologyOneIsoGroupHomology`, `TauCeti.sphere1MobiusSystem`, `TauCeti.finsum_finrank_twistedHomology_sphere1MobiusSystem`.

**Literature-linked results**

- *theorem, exact match* — Cellular–singular comparison isomorphism, twisted Euler–Poincaré identity, and agreement of low-degree twisted homology with group homology. (7 declarations; Davis & Kirk 2001; Whitehead 1978)

**Sources**: [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; Hatcher 2002, *Algebraic topology*; [Spanier 1990](https://openalex.org/W3107709063), *Algebraic Topology*


