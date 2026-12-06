# Seagull Packing

Area `PaperLib.Combinatorics.SeagullPacking` of DeepMind's PaperLib: 1 modules, 38 public theorems, 6 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CompleteSplit` | 38 | Complete Split Graphs, Seymour–Woodall, and Small-Order Independence-Two Clique Minors |

### Complete Split Graphs, Seymour–Woodall, and Small-Order Independence-Two Clique Minors

`PaperLib.Combinatorics.SeagullPacking.CompleteSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SeagullPacking/CompleteSplit.lean) · 38 public theorems · 6 definitions · 863 lines

Flags: states conjecture(s)

Foundational layer for seagull-packing and independence-two minor problems on `SimpleGraph`:

1. **Complete split graphs (`\label{def:sp_complete_split}`)**: `SimpleGraph.completeSplitGraph`, with `_def`, `@[simp, grind =] completeSplitGraph_adj`, `@[simp]` summand adjacency API, and decidable adjacency `SimpleGraph.instDecidableRelCompleteSplitGraphAdj`.
2. **Spanning bridges, parameter monotonicity, star minors, and complete-join gluing (`\label{prop:sp_complete_split_minors}`)**:
- `SimpleGraph.completeBipartiteGraph_le_completeSplitGraph`, `SimpleGraph.completeSplitGraph_le_top`, `SimpleGraph.isMinor_completeBipartiteGraph_completeSplitGraph_min`.
- `SimpleGraph.isMinor_completeSplitGraph_of_le`, `SimpleGraph.HasCliqueMinor.isMinor_completeSplitGraph`.
- `SimpleGraph.isMinor_completeSplitGraph_zero`, `SimpleGraph.isMinor_completeSplitGraph_one_chromaticNumber_sub_one`.
- `SimpleGraph.isMinor_completeSplitGraph_of_isCompleteBetween`, `SimpleGraph.isMinor_completeBipartiteGraph_of_isCompleteBetween`, `SimpleGraph.hasCliqueMinor_add_of_isCompleteBetween`.
3. **Canonical open conjectures (`\label{def:sp_conjectures}`)**: `SimpleGraph.SeymourWoodallConjecture`, `SimpleGraph.IndepTwoHadwigerConjecture`, and `SimpleGraph.IndepTwoHalfOrderMinorConjecture`, each following the `RiemannHypothesis` pattern with `_def`, `_iff_fin`, universe-polymorphic `_iff`, and `.isMinor` / `.hasCliqueMinor` elimination theorems.
4. **Conditional implications, small-order $n \le 6$ theorem, and sharpness witnesses (`\label{prop:sp_small_order_and_sharpness}`)**:
- `SimpleGraph.natCard_le_two_mul_toNat_chromaticNumber_of_indepNum_le_two`, `SimpleGraph.ceilDiv_two_le_toNat_chromaticNumber_of_indepNum_le_two`.
- `SimpleGraph.HadwigerConjecture.seymourWoodallConjecture`, `SimpleGraph.HadwigerConjecture.indepTwoHadwigerConjecture`, `SimpleGraph.IndepTwoHadwigerConjecture.indepTwoHalfOrderMinorConjecture`.
- `SimpleGraph.hasCliqueMinor_half_of_indepNum_le_two_of_card_le_six`.
- `SimpleGraph.not_hasCliqueMinor_bot_fin_three_two`, `SimpleGraph.indepNum_bot_fin_three`, `SimpleGraph.not_isMinor_completeSplitGraph_two_two_cycleGraph_five`, and `SimpleGraph.cycleGraph_five_completeSplit_witness`.

**Main declarations**

- `SimpleGraph.completeSplitGraph`, `SimpleGraph.completeSplitGraph_def`, `SimpleGraph.completeSplitGraph_adj`, `SimpleGraph.completeSplitGraph_adj_inl_inl`, `SimpleGraph.completeSplitGraph_adj_inl_inr`, `SimpleGraph.completeSplitGraph_adj_inr_inl`, `SimpleGraph.completeSplitGraph_adj_inr_inr`, `SimpleGraph.instDecidableRelCompleteSplitGraphAdj`.
- `SimpleGraph.completeBipartiteGraph_le_completeSplitGraph`, `SimpleGraph.completeSplitGraph_le_top`, `SimpleGraph.isMinor_completeBipartiteGraph_completeSplitGraph_min`, `SimpleGraph.isMinor_completeSplitGraph_of_le`, `SimpleGraph.HasCliqueMinor.isMinor_completeSplitGraph`, `SimpleGraph.isMinor_completeSplitGraph_zero`, `SimpleGraph.isMinor_completeSplitGraph_one_chromaticNumber_sub_one`, `SimpleGraph.isMinor_completeSplitGraph_of_isCompleteBetween`, `SimpleGraph.isMinor_completeBipartiteGraph_of_isCompleteBetween`, `SimpleGraph.hasCliqueMinor_add_of_isCompleteBetween`.
- `SimpleGraph.SeymourWoodallConjecture`, `SimpleGraph.IndepTwoHadwigerConjecture`, `SimpleGraph.IndepTwoHalfOrderMinorConjecture`.
- `SimpleGraph.natCard_le_two_mul_toNat_chromaticNumber_of_indepNum_le_two`, `SimpleGraph.ceilDiv_two_le_toNat_chromaticNumber_of_indepNum_le_two`, `SimpleGraph.HadwigerConjecture.seymourWoodallConjecture`, `SimpleGraph.HadwigerConjecture.indepTwoHadwigerConjecture`, `SimpleGraph.IndepTwoHadwigerConjecture.indepTwoHalfOrderMinorConjecture`, `SimpleGraph.hasCliqueMinor_half_of_indepNum_le_two_of_card_le_six`, `SimpleGraph.not_hasCliqueMinor_bot_fin_three_two`, `SimpleGraph.indepNum_bot_fin_three`, `SimpleGraph.not_isMinor_completeSplitGraph_two_two_cycleGraph_five`, `SimpleGraph.cycleGraph_five_completeSplit_witness`.

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Plummer, Stiebitz & Toft 2003](https://doi.org/10.7151/dmgt.1206), *On a special case of Hadwiger's conjecture*; [Duchet & Meyniel 1982](https://doi.org/10.1016/s0304-0208(08)73549-7), *On Hadwiger's Number and the Stability Number*; [Böhme, Kawarabayashi, Maharry & Mohar 2008](https://doi.org/10.1016/j.jctb.2008.07.006), *Linear connectivity forces large complete bipartite minors*; [Kühn & Osthus 2004](https://doi.org/10.1016/j.ejc.2004.02.002), *Forcing unbalanced complete bipartite minors*; [Chudnovsky & Seymour 2012](https://doi.org/10.1007/s00493-012-2594-2), *Packing seagulls*


