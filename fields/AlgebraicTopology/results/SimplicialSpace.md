# Simplicial Space

Area `PaperLib.AlgebraicTopology.SimplicialSpace` of DeepMind's PaperLib: 3 modules, 158 public theorems, 63 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 78 | Thin Geometric Realization, Discrete Comparison, and Degeneracy Loci of Simplicial Spaces |
| `Homotopy` | 28 | Combinatorial Simplicial Homotopies, Prism Realization, and Décalage Contractions |
| `Segal` | 52 | Segal Fiber Products, Weak Segal Spaces, and Singular Bisimplicial Nerves |

### Thin Geometric Realization, Discrete Comparison, and Degeneracy Loci of Simplicial Spaces

`PaperLib.AlgebraicTopology.SimplicialSpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSpace/Basic.lean) · 78 public theorems · 29 definitions · 933 lines

Foundations of simplicial topological spaces `X : SimplicialObject TopCat.{u}`: thin geometric realization as a colimit coend cowedge, functoriality, orientation reversal, augmentations, parameter-continuous homotopies, constant realizations, comparison of discrete simplicial spaces with `SSet.toTop`, and point-set topology of degeneracy embeddings and degenerate latching loci.

**Main declarations**

- `CategoryTheory.SimplicialObject.realizationBifunctor`, `CategoryTheory.SimplicialObject.geometricRealization`, `CategoryTheory.SimplicialObject.geometricRealizationFunctor`, `SSet.toSimplicialTop`, `SSet.geometricRealizationIso`, `SSet.toSimplicialTopCompGeometricRealizationIso`, `CategoryTheory.SimplicialObject.HasClosedDegeneracies`, `CategoryTheory.SimplicialObject.HasOpenDegeneracies`, `CategoryTheory.SimplicialObject.HasClopenDegeneracies`, `CategoryTheory.SimplicialObject.degenerateSet`, `CategoryTheory.SimplicialObject.nonDegenerateSet`.

**Literature-linked results**

- *theorem, close match* — Quotient topology characterization of thin geometric realization and closedness witnesses for degeneracy maps. (4 declarations; Segal 1968)

**Sources**: [Segal 1974](https://doi.org/10.1016/0040-9383(74)90022-6), *Categories and cohomology theories*; [Segal 1968](https://doi.org/10.1007/bf02684591), *Classifying spaces and spectral sequences*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


### Combinatorial Simplicial Homotopies, Prism Realization, and Décalage Contractions

`PaperLib.AlgebraicTopology.SimplicialSpace.Homotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSpace/Homotopy.lean) · 28 public theorems · 17 definitions · 885 lines

Discrete-interval cylinder calculus for combinatorial simplicial homotopies in an arbitrary category `C`, prism realization of combinatorial simplicial homotopies in `SimplicialObject TopCat.{u}` onto thin geometric realizations, and resulting homotopy equivalences for simplicial homotopy equivalences, augmented extra degeneracies, and Illusie's initial and final décalages.

**Main declarations**

- `CategoryTheory.SimplicialObject.Homotopy.cylinderStep`, `CategoryTheory.SimplicialObject.Homotopy.map_comp_cylinderStep`, `CategoryTheory.SimplicialObject.discreteCylinder`, `CategoryTheory.SimplicialObject.discreteCylinderι₀`, `CategoryTheory.SimplicialObject.discreteCylinderι₁`, `CategoryTheory.SimplicialObject.Homotopy.toDiscreteCylinder`.
- `SSet.Homotopy.ofSimplicialObjectHomotopy`, `SSet.homotopyEquivSimplicialObjectHomotopy`.
- `CategoryTheory.SimplicialObject.Homotopy.toGeometricRealization`, `CategoryTheory.SimplicialObject.geometricRealization.map_homotopic_of_homotopy`, `CategoryTheory.SimplicialObject.geometricRealization` (`isWeakHomotopyEquivalence_map_iff_of_homotopy`).
- `CategoryTheory.SimplicialObject.HomotopyEquiv.toGeometricRealizationHomotopyEquiv`, `CategoryTheory.SimplicialObject.Augmented.ExtraDegeneracy.geometricRealizationHomotopyEquiv`, `CategoryTheory.SimplicialObject.decalageGeometricRealizationHomotopyEquiv`, `CategoryTheory.SimplicialObject.finalDecalageGeometricRealizationHomotopyEquiv`.

**Literature-linked results**

- *theorem, close match* — Realization of combinatorial simplicial homotopies and homotopy equivalences to topological homotopies and weak equivalences. (2 declarations; Illusie 1972)

**Sources**: [Illusie 1972](https://doi.org/10.1007/bfb0059573), *Complexe Cotangent et Déformations II*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


### Segal Fiber Products, Weak Segal Spaces, and Singular Bisimplicial Nerves

`PaperLib.AlgebraicTopology.SimplicialSpace.Segal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialSpace/Segal.lean) · 52 public theorems · 17 definitions · 955 lines

Segal comparison morphisms, weak Segal spaces, topological-nerve Segality, and singular bisimplicial sets for simplicial spaces `SimplicialObject TopCat.{u}`:

1. **Products and discrete spaces**: `ContinuousMap.IsWeakHomotopyEquivalence.prodMap` proves binary product closure (`prodSimplicialSpace`, `prodSimplicialSpaceFst`, `prodSimplicialSpaceSnd`, `isWeakHomotopyEquivalence_prod_map_app`), and `ContinuousMap.isWeakHomotopyEquivalence_iff_bijective_of_discrete` characterizes discrete maps.
2. **Segal fiber products and weak Segal spaces (`segalFiberProd`, `segalMap`, `IsWeakSegal`)**: `X.segalMap p q : X _⦋p + q⦌ ⟶ X.segalFiberProd p q` equates `X.IsSegal` with levelwise isomorphisms (`isSegal_iff_forall_isIso_segalMap`) and defines `X.IsWeakSegal`, with boundary isomorphisms (`isWeakSegal_iff_pos`), `instIsWeakSegalOfIsSegal`, closure under isomorphisms, `opFunctor`, and binary products, and `exists_pullback_map_not_isWeakHomotopyEquivalence`.
3. **Topological nerves and singular bisimplicial functors**: `ComposableArrows.oneHomeomorphOfIsTopologicalCategory` makes `TauCeti.topologicalNerve C` strict `1`-Segal and weak Segal; `singularBisimplicial` (and `singularDiag`) preserves limits and `IsSegal` and induces `π₀` bijections; `K ⋙ TopCat.discrete` is weak (or strict) Segal iff `K.IsSegal`, with `[Nontrivial]` witnesses on `TauCeti.topologicalNerve ℝ` and `Λ[2, 1]`.

**Main declarations**

- `ContinuousMap.IsWeakHomotopyEquivalence.prodMap`, `ContinuousMap.isWeakHomotopyEquivalence_iff_bijective_of_discrete`
- `CategoryTheory.SimplicialObject.prodSimplicialSpace`, `prodSimplicialSpaceFst`, `prodSimplicialSpaceSnd`, `segalFiberProd`, `segalMap`, `IsWeakSegal`, `isSegal_iff_forall_isIso_segalMap`, `isWeakSegal_iff_pos`, `instIsWeakSegalOfIsSegal`, `segalFiberProdMap`, `segalFiberProdOpIso`, `instIsWeakSegalProd`, `exists_pullback_map_not_isWeakHomotopyEquivalence`, `singularBisimplicial`, `singularDiag`, `isSegal_comp_discrete_iff`, `isWeakSegal_comp_discrete_iff`, `not_discreteTopology_topologicalNerve_real_zero`, `not_surjective_σ_zero_topologicalNerve_real`
- `CategoryTheory.ComposableArrows.oneHomeomorphOfIsTopologicalCategory`, `TauCeti.instIsSegalTopologicalNerve`, `TauCeti.isWeakSegal_topologicalNerve`

**Literature-linked results**

- *theorem, exact match* — Characterization of strict and weak Segal spaces via Segal maps, Segality of topological nerves, and discrete comparison. (6 declarations; Rezk 2001)

**Sources**: [Segal 1974](https://doi.org/10.1016/0040-9383(74)90022-6), *Categories and cohomology theories*; [Rezk 2001](https://doi.org/10.1090/s0002-9947-00-02653-2), *A model for the homotopy theory of homotopy theory*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


