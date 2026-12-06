# Closure Space

Area `PaperLib.Topology.ClosureSpace` of DeepMind's PaperLib: 1 modules, 146 public theorems, 21 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 146 | Closure Spaces, Closure Operators, and Morphisms |

### Closure Spaces, Closure Operators, and Morphisms

`PaperLib.Topology.ClosureSpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ClosureSpace/Basic.lean) · 146 public theorems · 21 definitions · 1,041 lines

This module develops the foundational theory of closure spaces (`ClosureSpace`), defined via Moore families of closed subsets preserved under arbitrary set intersections, their complete lattice of structures ordered by refinement, the closure operation (`ClosureSpace.closure`), order isomorphisms with order-theoretic closure operators on `Set X` and with Moore families on `X`, open subsets (`ClosureSpace.IsOpen`), closure maps (`ClosureSpace.IsClosureMap` and bundled `ClosureSpace.ClosureMap`) with their five-way characterization, closed maps (`ClosureSpace.IsClosedMap`) with their three-way characterization, open maps (`ClosureSpace.IsOpenMap`) with their four-way characterization, induced, coinduced, and subspace closure space structures, canonical constructions from topological spaces and preorders, and concrete finite separation witnesses on `Fin 3` and `Fin 2`.

**Main declarations**

- `ClosureSpace`, `ClosureSpace.IsClosed`, `ClosureSpace.ext`, `ClosureSpace.generateFrom`, `ClosureSpace.instCompleteLattice`: closure spaces, extensionality, and the complete lattice of closure space structures on `X`.
- `ClosureSpace.closure`, `ClosureSpace.closureOperator`, `ClosureSpace.ofClosureOperator`, `ClosureSpace.equivClosureOperator`: closure operation and `ClosureSpace X ≃o ClosureOperator (Set X)`.
- `ClosureSpace.IsMooreFamily`, `ClosureSpace.closeds`, `ClosureSpace.ofMooreFamily`, `ClosureSpace.equivMooreFamily`: Moore families and `(ClosureSpace X)ᵒᵈ ≃o {𝒞 // IsMooreFamily 𝒞}`.
- `ClosureSpace.IsOpen`, `ClosureSpace.IsClosureMap`, `ClosureSpace.ClosureMap`, `ClosureSpace.isClosureMap_tfae`, `ClosureSpace.IsClosedMap`, `ClosureSpace.IsClosureMap.isClosedMap_tfae`, `ClosureSpace.IsOpenMap`, `ClosureSpace.IsClosureMap.isOpenMap_tfae`: open sets, morphisms, and multi-way characterizations.
- `ClosureSpace.induced`, `ClosureSpace.coinduced`, `ClosureSpace.instSubtype`, `ClosureSpace.coinduced_le_iff_le_induced`, `ClosureSpace.ofTopologicalSpace`, `ClosureSpace.ofPreorder`, `ClosureSpace.exists_nontrivial_closure_union_ne`, `ClosureSpace.exists_nontrivial_not_isClosed_empty`: (co)induced and subspace structures, topological and preorder embeddings, and finite separation witnesses.

**Literature-linked results**

- *theorem, close match* — Main theorems and characterizations for closure spaces via Moore families, Kuratowski-free closure operators, Galois lattice structure, closure morphisms, and induced/coinduced constructions. (28 declarations; Ore 1943)

**Sources**: [Dikranjan & Tholen 1995](https://doi.org/10.1007/978-94-015-8400-5), *Categorical Structure of Closure Operators*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Ward 1942](https://doi.org/10.2307/1968865), *The Closure Operators of a Lattice*; [Ore 1943](https://doi.org/10.2307/1968978), *Combinations of Closure Relations*


