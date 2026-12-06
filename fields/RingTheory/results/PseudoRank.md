# Pseudo Rank

Area `PaperLib.RingTheory.PseudoRank` of DeepMind's PaperLib: 1 modules, 50 public theorems, 8 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `PseudoRank` | 50 | Pseudo-Rank and Rank Functions on Associative Rings |

### Pseudo-Rank and Rank Functions on Associative Rings

`PaperLib.RingTheory.PseudoRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PseudoRank.lean) · 50 public theorems · 8 definitions · 711 lines

This module develops pseudo-rank functions (`Ring.IsPseudoRankFunction`) and rank functions (`Ring.IsRankFunction`) on associative unital rings (Goodearl, *Von Neumann Regular Rings*, Chapter 16 and Lemma 19.1), together with their elementary calculus, functoriality under ring homomorphisms, automatic subadditivity on commutative von Neumann regular rings, induced pseudometric/metric topological ring structures, uniform continuity, closed kernel ideals, and concrete separation and sharpness witnesses.

**Main declarations**

- `Ring.IsPseudoRankFunction`, `Ring.IsRankFunction`, `Ring.isPseudoRankFunction_def`, `Ring.isPseudoRankFunction_iff`, `Ring.isRankFunction_def`, `Ring.isRankFunction_iff`: axiomatic definitions and unfolding lemmas for pseudo-rank and rank functions.
- `Ring.N_nonneg`, `Ring.N_le_one`, `Ring.N_one`, `Ring.N_zero`, `Ring.N_neg`, `Ring.N_mul_le_left`, `Ring.N_mul_le_right`, `Ring.N_add_le`, `Ring.N_sub_le`, `Ring.abs_N_sub_le`, `Ring.IsPseudoRankFunction.comp_ringHom`, `Ring.IsRankFunction.comp_ringHom_of_injective`: basic calculus and pullback functoriality.
- `Ring.isPseudoRankFunction_of_commRing_isVonNeumannRegular`: automatic subadditivity on commutative von Neumann regular rings from axioms (i)–(iv) alone.
- `Ring.pseudoMetricSpaceOfIsPseudoRankFunction`, `Ring.metricSpaceOfIsRankFunction`, `Ring.isTopologicalRing_of_isPseudoRankFunction`, `Ring.uniformContinuous_of_isPseudoRankFunction`, `Ring.kerIdealOfIsPseudoRankFunction`, `Ring.isClosed_kerIdealOfIsPseudoRankFunction`, `Ring.t2Space_of_isPseudoRankFunction_iff`: Goodearl's Lemma 19.1 induced topological ring, uniform continuity of `N`, and closed kernel ideal.
- `Ring.divisionRingRank`, `Ring.isRankFunction_divisionRingRank`, `Ring.isRankFunction_realRank`, `Ring.realProdFstPseudoRank`, `Ring.isPseudoRankFunction_realProdFstPseudoRank`, `Ring.not_isRankFunction_realProdFstPseudoRank`, `Ring.constOne_real_sharpness`, `Ring.intNonSubadditiveMap`, `Ring.intNonSubadditiveMap_sharpness`: canonical rank, non-rank pseudo-rank, and hypothesis-sharpness witnesses.

**Sources**: [Goodearl 1979](https://openalex.org/W1603686988), *Von Neumann Regular Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


