# Cell Structure

Area `PaperLib.Topology.CellStructure` of DeepMind's PaperLib: 2 modules, 74 public theorems, 31 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 49 | Cellular Graphs, Cellular Inverse Sequences, and Disjoint-Sum Semicontinuity |
| `Quotient` | 25 | Cell Structures, Generalized Cell Structures, Quotients, and Cell Maps |

### Cellular Graphs, Cellular Inverse Sequences, and Disjoint-Sum Semicontinuity

`PaperLib.Topology.CellStructure.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CellStructure/Basic.lean) · 49 public theorems · 17 definitions · 631 lines

This module develops the basic infrastructure for cellular graphs, countable inverse sequences of cellular graphs, closeness and Cauchy convergence of cells, and set-valued semicontinuity on countable disconnected topological sums:

- `Topology.CellularGraph`, its iterated neighborhoods `ball`, `ballSet`, `ballTwo`, and `ballThree`, and canonical diagonal and complete cellular graphs (`CellularGraph.ofEq`, `CellularGraph.complete`).
- `Topology.CellularInverseSeq`, bridging directly to `Topology.InverseSeq` and `Topology.InverseLimit`, together with iterated relation-preserving bonding maps, the limit relation `CellularInverseSeq.limitRel`, cell closeness `CellularInverseSeq.CloseCells`, Cauchy sequences of cells `CellularInverseSeq.IsCauchyCellSeq`, convergence `CellularInverseSeq.ConvergesToThread`, and completeness `CellularInverseSeq.IsCompleteCellSeq`, plus concrete complete and incomplete nontrivial witnesses.
- `Topology.lowerHemicontinuous_sigma_iff`, `Topology.upperHemicontinuous_sigma_iff`, and `Topology.UpperHemicontinuous.isOpen_levelSlice_subset`: characterizations of lower and upper hemicontinuity for set-valued maps between countable topological disjoint sums `Σ n, α n` and `Σ k, β k`, together with a negative witness showing that single-summand upper semicontinuity is strictly weaker than full upper hemicontinuity.

**Main declarations**

- `Topology.CellularGraph`, `Topology.CellularGraph.ball`, `Topology.CellularGraph.ballSet`, `Topology.CellularGraph.ballTwo`, `Topology.CellularGraph.ballThree`.
- `Topology.CellularInverseSeq`, `Topology.CellularInverseSeq.toInverseSeq`, `Topology.CellularInverseSeq.limitRel`, `Topology.CellularInverseSeq.CloseCells`, `Topology.CellularInverseSeq.IsCauchyCellSeq`, `Topology.CellularInverseSeq.ConvergesToThread`, `Topology.CellularInverseSeq.IsCompleteCellSeq`.
- `Topology.lowerHemicontinuous_sigma_iff`, `Topology.upperHemicontinuous_sigma_iff`, `Topology.UpperHemicontinuous.isOpen_levelSlice_subset`, `Topology.exists_singleSummandUpper_not_upperHemicontinuous`.

**Sources**: Engelking 1989, *General Topology*; [Mardešić & Segal 1982](https://doi.org/10.1016/c2009-0-07328-0), *Shape Theory: The Inverse System Approach*; [Dębski & Tymchatyn 2017](https://doi.org/10.4064/cm6576-10-2016), *Cell structures and completely metrizable spaces and their mappings*; [Dębski & Tymchatyn 2018](https://doi.org/10.1016/j.topol.2018.02.020), *Cell structures and topologically complete spaces*; [Hernández-Dávila, Itzá-Ortiz & Leonel-Gómez 2022](https://doi.org/10.1016/j.topol.2022.108140), *Generalized cell structures*


### Cell Structures, Generalized Cell Structures, Quotients, and Cell Maps

`PaperLib.Topology.CellStructure.Quotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/CellStructure/Quotient.lean) · 25 public theorems · 14 definitions · 689 lines

This module builds the theory of Debski–Tymchatyn cell structures (`Topology.IsCellStructure`), generalized cell structures (`Topology.IsGCellStructure`), quotient spaces `Topology.GCellQuotient`, tail-separated quotient subsets (`Topology.CellularInverseSeq.leonelBasicSet`), the neighborhood separation property (`Topology.CellularInverseSeq.HasNeighborhoodSep`), and Debski–Tymchatyn cell maps (`Topology.IsDTCellMap`) on top of `Topology.CellularInverseSeq`.

**Main declarations**

- `Topology.IsCellStructure`: Debski–Tymchatyn cell structure on a `CellularInverseSeq`, together with `IsCellStructure.ballThree_refine` and `IsCellStructure.toIsGCellStructure`.
- `Topology.IsGCellStructure`: generalized cell structure requiring `C.limitRel` to be transitive (hence an equivalence relation `C.limitSetoid`).
- `Topology.GCellQuotient`, `Topology.CellularInverseSeq.gcellQuotProj`: the quotient topological space `G^* = G_∞ / r` and its quotient projection.
- `Topology.CellularInverseSeq.tailSepThreadPred`, `Topology.CellularInverseSeq.leonelBasicSet`: tail-separated quotient subsets $A_{i, U} \subseteq G^\ast$, coordinate-membership invariance, saturation under levelwise transitivity, and a counterexample without levelwise transitivity.
- `Topology.CellularInverseSeq.HasNeighborhoodSep` and `Topology.IsDTCellMap`: neighborhood separation property and Debski–Tymchatyn cell maps, together with positive and negative witnesses.

**Sources**: Engelking 1989, *General Topology*; [Mardešić & Segal 1982](https://doi.org/10.1016/c2009-0-07328-0), *Shape Theory: The Inverse System Approach*; [Dębski & Tymchatyn 2017](https://doi.org/10.4064/cm6576-10-2016), *Cell structures and completely metrizable spaces and their mappings*; [Dębski & Tymchatyn 2018](https://doi.org/10.1016/j.topol.2018.02.020), *Cell structures and topologically complete spaces*; [Hernández-Dávila, Itzá-Ortiz & Leonel-Gómez 2022](https://doi.org/10.1016/j.topol.2022.108140), *Generalized cell structures*


