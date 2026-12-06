# Bm Independence

Area `PaperLib.Probability.BmIndependence` of DeepMind's PaperLib: 1 modules, 93 public theorems, 29 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 93 | Poset $bm$-Independence, Monotone and Boolean Bridges, and Noncommutative Moments |

### Poset $bm$-Independence, Monotone and Boolean Bridges, and Noncommutative Moments

`PaperLib.Probability.BmIndependence.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BmIndependence/Basic.lean) · 93 public theorems · 29 definitions · 1,043 lines

Wysoczański's algebraic $bm$-independence for non-unital subalgebras indexed by a preorder or partial order, exact specializations to Muraki's monotone independence on linear orders and `ProbabilityTheory.IsBooleanIndependent` on totally disordered posets, valley reduction and uniqueness of mixed moments from marginals, and bridges between noncommutative positive unital states, moment distributions on $\mathbb{R}$, and `TauCeti.stateSpace`.

**Main declarations**

- `ProbabilityTheory.PosetComparable`, `ProbabilityTheory.PosetIncomparable`, `ProbabilityTheory.poset_quadrichotomy`, `ProbabilityTheory.IsTotallyDisordered`, `ProbabilityTheory.DiscretePoset`, `ProbabilityTheory.isTotallyDisordered_discretePoset`.
- `ProbabilityTheory.IsBmPeakTriple`, `ProbabilityTheory.isBmPeakTriple_iff_not_le`, `ProbabilityTheory.SatisfiesBm1`, `ProbabilityTheory.IsBmValleyCutpoints`, `ProbabilityTheory.IsBmValleySeq`, `ProbabilityTheory.SatisfiesBm2`, `ProbabilityTheory.IsBmIndependent`, `ProbabilityTheory.IsBmIndependentElements`, `ProbabilityTheory.IsBmIndependentStarSubalgebras`, `ProbabilityTheory.IsBmIndependentStarElements`.
- `ProbabilityTheory.IsMonotonePeakTriple`, `ProbabilityTheory.SatisfiesM1`, `ProbabilityTheory.IsMonotoneValleySeq`, `ProbabilityTheory.SatisfiesM2`, `ProbabilityTheory.IsMonotoneIndependent`, `ProbabilityTheory.isBmIndependent_iff_isMonotoneIndependent`, `ProbabilityTheory.isBmIndependent_iff_isBooleanIndependent`.
- `ProbabilityTheory.isBmValleySeq_iff_no_adj_eq_and_no_peak`, `ProbabilityTheory.exists_bmValley_reduction`, `ProbabilityTheory.eq_of_isBmIndependent_of_eqOn`.
- `ProbabilityTheory.IsPosUnitalState`, `ProbabilityTheory.isPosUnitalState_of_mem_stateSpace`, `ProbabilityTheory.IsPosUnitalState.map_star`, `ProbabilityTheory.ncMoment`, `ProbabilityTheory.IsPosUnitalState.ncMoment_posDef`, `ProbabilityTheory.IsMomentDistribution`.

**Literature-linked results**

- *theorem, close match* — Specialization of poset-indexed bm-independence to Muraki's monotone independence on linear orders and Boolean independence on discrete posets, valley-factorization uniqueness, and Hankel moment positivity. (93 declarations; Muraki 2003; Muraki 2002; Accardi, Ben Ghorbal & Obata 2004; Bożejko, Leinert & Speicher 1996)

**Sources**: [Hora & Obata 2007](https://doi.org/10.1007/3-540-48863-4), *Quantum Probability and Spectral Analysis of Graphs*; [Nica & Speicher 2006](https://doi.org/10.1017/cbo9780511735127), *Lectures on the Combinatorics of Free Probability*; [Voiculescu, Dykema & Nica 1992](https://doi.org/10.1090/crmm/001), *Free Random Variables*; [Muraki 2003](https://doi.org/10.1142/s0219025703001365), *The five independences as natural products*; [Muraki 2002](https://doi.org/10.1142/s0219025702000742), *The five independences as quasi-universal products*; [Franz 2001](https://doi.org/10.1142/s0219025701000565), *Monotone independence is associative*; [Speicher 1996](https://doi.org/10.1090/fic/012/12), *On universal products*; [Accardi, Ben Ghorbal & Obata 2004](https://doi.org/10.1142/s0219025704001645), *Monotone independence, comb graphs and Bose-Einstein condensation*; [Bożejko, Leinert & Speicher 1996](https://doi.org/10.2140/pjm.1996.175.357), *Convolution and limit theorems for conditionally free random variables*


