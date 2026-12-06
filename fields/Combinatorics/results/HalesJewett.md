# Hales Jewett

Area `PaperLib.Combinatorics.HalesJewett` of DeepMind's PaperLib: 3 modules, 166 public theorems, 40 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CombinatorialLines/GallaiWitt` | 66 | Shelah's Primitive-Recursive Hales–Jewett, Van der Waerden, and Gallai–Witt Theorems |
| `LabeledGraphLineDiscInterop/LineCutBridge` | 52 | Labeled Graph Vertex-Splitting, Combinatorial Line Hypergraphs, and Coloring Discrepancy |
| `ShelahVariableWord/ShelahHalesJewett` | 48 | Shelah's Variable-Word Proof of Hales–Jewett, Van der Waerden, and Gallai–Witt |

### Shelah's Primitive-Recursive Hales–Jewett, Van der Waerden, and Gallai–Witt Theorems

`PaperLib.Combinatorics.HalesJewett.CombinatorialLines.GallaiWitt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HalesJewett/CombinatorialLines/GallaiWitt.lean) · 66 public theorems · 15 definitions · 1,092 lines

This module develops a self-contained, constructive primitive-recursive proof of the Hales–Jewett theorem via Shelah's Cube Lemma and derives quantitative and qualitative forms of the multidimensional Hales–Jewett theorem, Van der Waerden's theorem on arithmetic progressions, and the Gallai–Witt multidimensional homothetic Ramsey theorem under standard Lean axioms.

**Main definitions**

- `PaperLib.DiscreteGeometry.PackingHalesJewett.CombinatorialLine`, `PaperLib.DiscreteGeometry.PackingHalesJewett.CombinatorialSubspace`: indexed combinatorial lines and multidimensional combinatorial subspaces, with active-coordinate sets (`CombinatorialLine.activeSet`, `CombinatorialSubspace.activeSet`) and structural operations (`CombinatorialLine.reindex`, `CombinatorialSubspace.compLine`, `CombinatorialSubspace.consLine`).
- `PaperLib.DiscreteGeometry.PackingHalesJewett.shelahCubeSize`, `PaperLib.DiscreteGeometry.PackingHalesJewett.shelahBound`, `PaperLib.DiscreteGeometry.PackingHalesJewett.shelahSubspaceBound`: primitive-recursive Shelah bounds for the Cube Lemma, Hales–Jewett theorem, and multidimensional subspace Hales–Jewett theorem.
- `PaperLib.DiscreteGeometry.PackingHalesJewett.stepWord`, `PaperLib.DiscreteGeometry.PackingHalesJewett.intervalLine`: step words and interval lines used in Shelah's Cube Lemma induction.
- `PaperLib.DiscreteGeometry.PackingHalesJewett.unitSquareInt`: the integer unit square in `ℤ²`.

**Main results**

- `PaperLib.DiscreteGeometry.PackingHalesJewett.shelah_cube_lemma`: Shelah's Cube Lemma giving an `(a, b)`-insensitive `d`-parameter combinatorial subspace.
- `PaperLib.DiscreteGeometry.PackingHalesJewett.halesJewett_shelah_bound`, `PaperLib.DiscreteGeometry.PackingHalesJewett.halesJewett_exists_monochromatic_line`: quantitative primitive-recursive and qualitative Hales–Jewett theorems.
- `PaperLib.DiscreteGeometry.PackingHalesJewett.halesJewett_subspace_shelah_bound`, `PaperLib.DiscreteGeometry.PackingHalesJewett.halesJewett_exists_monochromatic_subspace`: quantitative and qualitative multidimensional subspace Hales–Jewett theorems.
- `PaperLib.DiscreteGeometry.PackingHalesJewett.vanDerWaerden_shelah_bound`, `PaperLib.DiscreteGeometry.PackingHalesJewett.vanDerWaerden_exists_mono_ap`, `PaperLib.DiscreteGeometry.PackingHalesJewett.vanDerWaerden_exists_mono_ap_int`: Van der Waerden's theorem with explicit Shelah bound on `ℕ` and `ℤ`.
- `PaperLib.DiscreteGeometry.PackingHalesJewett.gallaiWitt_addCommMonoid`, `PaperLib.DiscreteGeometry.PackingHalesJewett.gallaiWitt_finBox_exists_mono_homothetic`, `PaperLib.DiscreteGeometry.PackingHalesJewett.gallaiWitt_multidim_vanDerWaerden`, `PaperLib.DiscreteGeometry.PackingHalesJewett.gallaiWitt_unitSquare_exists_mono_homothetic`: Gallai–Witt multidimensional homothetic Ramsey theorems for commutative monoids and `ℤ^d`.

**Literature-linked results**

- *theorem, exact match* — Develops combinatorial lines and subspaces, proves Shelah's cube lemma and primitive-recursive Hales-Jewett theorem, and derives multidimensional subspace Hales-Jewett, van der Waerden, and Gallai-Witt homothetic theorems. (15 declarations; Shelah 1988; Hales & Jewett 1963)
- *theorem, exact match* — Develops combinatorial lines and subspaces, proves Shelah's cube lemma and primitive-recursive Hales-Jewett theorem, and derives multidimensional subspace Hales-Jewett, van der Waerden, and Gallai-Witt homothetic theorems. (66 declarations; Shelah 1988; Hales & Jewett 1963)

**Sources**: [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Li & Lin 2022](https://doi.org/10.1007/978-3-031-12762-5), *Elementary Methods of Graph Ramsey Theory*; [Shelah 1988](https://doi.org/10.1090/s0894-0347-1988-0929498-x), *Primitive Recursive Bounds for Van Der Waerden Numbers*; [Hales & Jewett 1963](https://doi.org/10.1090/s0002-9947-1963-0143712-1), *Regularity and positional games*


### Labeled Graph Vertex-Splitting, Combinatorial Line Hypergraphs, and Coloring Discrepancy

`PaperLib.Combinatorics.HalesJewett.LabeledGraphLineDiscInterop.LineCutBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HalesJewett/LabeledGraphLineDiscInterop/LineCutBridge.lean) · 52 public theorems · 8 definitions · 1,133 lines

This module establishes an interoperability bridge connecting `k`-labeled graphs (`TauCeti.DenseGraphLimits.LabeledGraph`), finite uniform hypergraphs (`TauCeti.UniformHypergraph`), Shelah's quantitative Hales–Jewett theorem (`PaperLib.DiscreteGeometry.PackingHalesJewett.halesJewett_shelah_bound`), and multi-color discrepancy (`Discrepancy.colorDiscrepancy`, `Discrepancy.relColorDiscrepancy`) under standard Lean axioms.

**Main definitions**

- `PaperLib.Combinatorics.HalesJewett.LabeledGraphLineDiscInterop.labeledVertexFinset`, `PaperLib.Combinatorics.HalesJewett.LabeledGraphLineDiscInterop.unlabeledVertexFinset`, `PaperLib.Combinatorics.HalesJewett.LabeledGraphLineDiscInterop.sumEquivImage`: vertex splitting and split-coordinate transport on `k`-labeled graphs.
- `PaperLib.Combinatorics.HalesJewett.LabeledGraphLineDiscInterop.lineFinset`, `combinatorialLineUniformHypergraph`, `activeLineUniformHypergraph`, `unlabeledActiveLineHypergraph`, `partitionedLineHypergraph`: finite uniform hypergraphs of combinatorial lines and their active-coordinate, unlabeled-active, and partition-localized subhypergraphs.

**Main results**

- `labeledGraph_sumEquiv_inducedCut_simp`, `labeledGraph_interedges_disjSum_eq`, `labeledGraph_glue_interedges_unlabeled_eq_zero`: induced cut transport, four-block decompositions, and gluing cross-cut vanishing for labeled graphs.
- `colorDiscrepancy_lineFinset_of_isMono`, `combinatorialCube_colorDiscrepancy_lower`, `activeCube_colorDiscrepancy_lower`, `unlabeledCube_colorDiscrepancy_lower`, `odd_alphabet_line_colorDiscrepancy_ge_half`: quantitative Hales–Jewett coloring-discrepancy lower bounds and odd-alphabet parity barriers on combinatorial line hypergraphs.

**Literature-linked results**

- *theorem, close match* — Connects vertex-splitting cut identities on k-labeled graphs with uniform hypergraphs of combinatorial lines, deriving multi-color discrepancy lower bounds on combinatorial cubes from Shelah's quantitative Hales-Jewett bound. (8 declarations; Shelah 1988; Hales & Jewett 1963)
- *theorem, close match* — Connects vertex-splitting cut identities on k-labeled graphs with uniform hypergraphs of combinatorial lines, deriving multi-color discrepancy lower bounds on combinatorial cubes from Shelah's quantitative Hales-Jewett bound. (52 declarations; Shelah 1988; Hales & Jewett 1963)

**Sources**: [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Shelah 1988](https://doi.org/10.1090/s0894-0347-1988-0929498-x), *Primitive Recursive Bounds for Van Der Waerden Numbers*; [Hales & Jewett 1963](https://doi.org/10.1090/s0002-9947-1963-0143712-1), *Regularity and positional games*


### Shelah's Variable-Word Proof of Hales–Jewett, Van der Waerden, and Gallai–Witt

`PaperLib.Combinatorics.HalesJewett.ShelahVariableWord.ShelahHalesJewett` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HalesJewett/ShelahVariableWord/ShelahHalesJewett.lean) · 48 public theorems · 17 definitions · 1,004 lines

This module develops a self-contained, primitive-recursive proof of the Hales–Jewett theorem following Shelah's variable-word method, together with quantitative and qualitative multidimensional Hales–Jewett, Van der Waerden, and Gallai–Witt theorems over standard Lean axioms.

**Main definitions**

- `PaperLib.SetTheory.NashWilliamsEllentuckHJ.CombinatorialLine`: canonical alias of `Combinatorics.Line`.
- `PaperLib.SetTheory.NashWilliamsEllentuckHJ.CombinatorialSubspace`: canonical alias of `Combinatorics.Subspace`.
- `PaperLib.SetTheory.NashWilliamsEllentuckHJ.lineWildcards`, `PaperLib.SetTheory.NashWilliamsEllentuckHJ.subspaceWildcards`: active wildcard coordinate sets.
- `PaperLib.SetTheory.NashWilliamsEllentuckHJ.reindexLine`, `PaperLib.SetTheory.NashWilliamsEllentuckHJ.compSubspaceLine`, `PaperLib.SetTheory.NashWilliamsEllentuckHJ.concatLineSubspace`: variable-word combinators.
- `PaperLib.SetTheory.NashWilliamsEllentuckHJ.shelahCubeDim`, `PaperLib.SetTheory.NashWilliamsEllentuckHJ.shelahHJ`, `PaperLib.SetTheory.NashWilliamsEllentuckHJ.shelahSubspaceHJ`: primitive-recursive Shelah dimension bounds.
- `PaperLib.SetTheory.NashWilliamsEllentuckHJ.shelahStepWord`, `PaperLib.SetTheory.NashWilliamsEllentuckHJ.shelahIntervalLine`: step words and interval variable words.

**Main results**

- `PaperLib.SetTheory.NashWilliamsEllentuckHJ.shelah_cube_lemma`: Shelah's Cube Lemma for block products.
- `PaperLib.SetTheory.NashWilliamsEllentuckHJ.halesJewett_shelah_quantitative`: primitive-recursive quantitative Hales–Jewett theorem.
- `PaperLib.SetTheory.NashWilliamsEllentuckHJ.halesJewett_monochromaticLine`: qualitative Hales–Jewett theorem for arbitrary finite alphabets and color types.
- `PaperLib.SetTheory.NashWilliamsEllentuckHJ.halesJewett_subspace_shelah_quantitative` and `PaperLib.SetTheory.NashWilliamsEllentuckHJ.halesJewett_monochromaticSubspace`: quantitative and qualitative multidimensional Hales–Jewett theorems.
- `PaperLib.SetTheory.NashWilliamsEllentuckHJ.vanDerWaerden_shelah_quantitative` and `PaperLib.SetTheory.NashWilliamsEllentuckHJ.vanDerWaerden_monochromaticAP`: quantitative and qualitative Van der Waerden theorems.
- `PaperLib.SetTheory.NashWilliamsEllentuckHJ.gallaiWitt_addCommMonoid`, `PaperLib.SetTheory.NashWilliamsEllentuckHJ.gallaiWitt_homotheticCopy`, `PaperLib.SetTheory.NashWilliamsEllentuckHJ.gallaiWitt_finGrid_quantitative`, `PaperLib.SetTheory.NashWilliamsEllentuckHJ.gallaiWitt_int_homotheticCopy`, and `PaperLib.SetTheory.NashWilliamsEllentuckHJ.gallaiWitt_unitSquare`: Gallai–Witt theorems over commutative monoids, finite grids, integer lattices, and the planar unit square.

**Literature-linked results**

- *theorem, exact match* — Formalizes variable-word combinatorial lines and subspaces, Shelah's cube lemma, primitive-recursive bounds for Hales-Jewett and multidimensional Hales-Jewett numbers, and quantitative van der Waerden and Gallai-Witt theorems. (16 declarations; Shelah 1988; Hales & Jewett 1963)
- *theorem, exact match* — Formalizes variable-word combinatorial lines and subspaces, Shelah's cube lemma, primitive-recursive bounds for Hales-Jewett and multidimensional Hales-Jewett numbers, and quantitative van der Waerden and Gallai-Witt theorems. (48 declarations; Shelah 1988; Hales & Jewett 1963)

**Sources**: [Li & Lin 2022](https://doi.org/10.1007/978-3-031-12762-5), *Elementary Methods of Graph Ramsey Theory*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Shelah 1988](https://doi.org/10.1090/s0894-0347-1988-0929498-x), *Primitive Recursive Bounds for Van Der Waerden Numbers*; [Hales & Jewett 1963](https://doi.org/10.1090/s0002-9947-1963-0143712-1), *Regularity and positional games*


