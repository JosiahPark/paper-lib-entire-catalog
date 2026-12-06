# Fell Metric

Area `PaperLib.Topology.FellMetric` of DeepMind's PaperLib: 1 modules, 41 public theorems, 5 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FellMetric` | 41 | The Fell `U(K, F)` Basis and Compact Metric Hausdorff–Fell Correspondence |

### The Fell `U(K, F)` Basis and Compact Metric Hausdorff–Fell Correspondence

`PaperLib.Topology.FellMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FellMetric.lean) · 41 public theorems · 5 definitions · 583 lines

This module develops the explicit Fell neighborhood basis `U(K, F)` on the Chabauty–Fell hyperspace `TopologicalSpace.ChabautyCloseds Y`, isolates the empty closed set over compact spaces, identifies `ChabautyCloseds X` with `TopologicalSpace.Compacts X` over compact Hausdorff spaces, establishes the compact metric Hausdorff–Fell correspondence (`Beer93` Corollary 5.1.11) via explicit homeomorphisms onto `TopologicalSpace.Closeds X` and `TopologicalSpace.NonemptyCompacts X` without introducing a `TopologicalSpace` diamond on `ChabautyCloseds X`, and provides concrete witnesses on `unitInterval`.

**Main declarations**

- `TopologicalSpace.ChabautyCloseds.fellBasisSet`, `TopologicalSpace.ChabautyCloseds.fellBasisSet_def`, `TopologicalSpace.ChabautyCloseds.mem_fellBasisSet`, `TopologicalSpace.ChabautyCloseds.isOpen_fellBasisSet`, `TopologicalSpace.ChabautyCloseds.isTopologicalBasis_fellBasis`, `TopologicalSpace.ChabautyCloseds.mem_nhds_iff_fellBasis`: explicit Fell `U(K, F)` basic sets for compact `K` and finite families `F` of nonempty open sets, forming a topological basis on `ChabautyCloseds Y` for every topological space `Y`.
- `TopologicalSpace.ChabautyCloseds.isClosed_singleton_bot`, `TopologicalSpace.ChabautyCloseds.isOpen_singleton_bot_of_compactSpace`, `TopologicalSpace.ChabautyCloseds.isClopen_singleton_bot_of_compactSpace`, `TopologicalSpace.ChabautyCloseds.tendsto_bot_iff_eventually_eq_bot`: isolation of `{⊥}` in `ChabautyCloseds Y` when `Y` is compact.
- `TopologicalSpace.ChabautyCloseds.mapHomeomorph`, `TopologicalSpace.ChabautyCloseds.toCompactsHomeomorph`: functorial homeomorphism invariance of `ChabautyCloseds` and the canonical homeomorphism `ChabautyCloseds X ≃ₜ Compacts X` over compact Hausdorff spaces `X`.
- `TopologicalSpace.ChabautyCloseds.toClosedsHomeomorph`, `TopologicalSpace.ChabautyCloseds.nonemptyHomeomorph`, `TopologicalSpace.ChabautyCloseds.tendsto_iff_hausdorffEDist`, `TopologicalSpace.ChabautyCloseds.tendsto_iff_hausdorffDist_of_nonempty`, `TopologicalSpace.ChabautyCloseds.homeomorph_closeds_of_equiv`, `TopologicalSpace.ChabautyCloseds.nonempty_homeomorph_nonemptyCompacts_of_equiv`: compact uniform/metric Hausdorff–Fell homeomorphisms onto `Closeds X` (equipped with `Metric.hausdorffEDist`) and `NonemptyCompacts X` (equipped with real-valued `Metric.hausdorffDist`), filter convergence characterizations, and homeomorphism transport.
- `TopologicalSpace.Closeds.hausdorffEDist_bot_top_unitInterval`, `TopologicalSpace.NonemptyCompacts.hausdorffDist_singleton_zero_one_unitInterval`, `TopologicalSpace.ChabautyCloseds.exists_fellBasisSet_separating_unitInterval`: concrete witnesses on `unitInterval` (`[0, 1]`).

**Sources**: [Fell 1962](https://doi.org/10.1090/s0002-9939-1962-0139135-6), *A Hausdorff Topology for the Closed Subsets of a Locally Compact Non-Hausdorff Space*; [Chabauty 1950](https://doi.org/10.24033/bsmf.1412), *Limite d'ensembles et géométrie des nombres*; [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*


