# Subtraction Game

Area `PaperLib.Combinatorics.SubtractionGame` of DeepMind's PaperLib: 3 modules, 126 public theorems, 11 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 52 | Subtraction Games, Outcomes, Sprague–Grundy Values, and Conway Embedding |
| `Finite` | 31 | Finite Subtraction Games: Recurrences and Ultimate Periodicity |
| `Periodicity` | 43 | Eventual Periodicity, Minimal Periods, and Minimal Preperiods of Sequences |

### Subtraction Games, Outcomes, Sprague–Grundy Values, and Conway Embedding

`PaperLib.Combinatorics.SubtractionGame.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SubtractionGame/Basic.lean) · 52 public theorems · 8 definitions · 643 lines

This module develops the foundational theory of one-heap normal-play subtraction games parameterized by an arbitrary subtraction set $S \subseteq \mathbb{N}$. A position is a natural-number heap size $u \in \mathbb{N}$, and a legal move from $u$ transitions to $v < u$ whenever $u - v \in S$. Building directly on `Digraph` normal-play game theory, the generalized minimum excludant `Nat.mexGap`, and Conway's impartial pre-game theory (`SetTheory.PGame`), this file provides:

1. **Two-valued outcome carrier (`Combinatorics.ImpartialOutcome`)**: finite type with constructors `.P` and `.N`, cardinality `2`, and canonical equivalence `ImpartialOutcome.equivBool` sending `.P ↦ true` and `.N ↦ false`.
2. **Subtraction game digraph and move neighborhoods**: `Combinatorics.subtractionDigraph`, well-foundedness of reverse moves, out-local finiteness, acyclicity, faithfulness on positive subtraction sets (`subtractionDigraph_eq_iff`), set-valued options `Combinatorics.subtractionNext` (with guarded `ℕ`-subtraction and `ℤ`-subtraction characterizations), and finite option sets `Combinatorics.subtractionNextFinset`.
3. **Normal-play outcomes and Sprague–Grundy function**: `Combinatorics.subtractionOutcome` bridged to `Digraph.IsPPosition` and `Digraph.IsNPosition`, strong-recursive nimber function `Combinatorics.subtractionSG` via `Nat.mexGap 1`, complement infimum identity `subtractionSG_eq_sInf_compl`, mex characterization `subtractionSG_eq_iff`, linear upper bound `subtractionSG_le`, prefix congruence `subtractionSG_congr_le` and `subtractionOutcome_congr_le`, and the Sprague–Grundy P/N criterion (`isPPosition_subtractionDigraph_iff_subtractionSG_eq_zero`, `subtractionOutcome_eq_P_iff_subtractionSG_eq_zero`, `subtractionOutcome_eq_N_iff_subtractionSG_pos`).
4. **Conway `SetTheory.PGame` realization and concrete witnesses**: strong-recursive pre-game embedding `Combinatorics.subtractionPGame` with `IsImpartial` and `IsShort` instances, exact Grundy alignment `grundy_subtractionPGame`, zero-equivalence characterization `equiv_zero_subtractionPGame_iff`, disjunctive-sum XOR law `grundy_subtractionPGame_add`, and concrete evaluations for full Nim ($S = \mathbb{N}_{>0}$), the parity game ($S = \{1\}$), and the degenerate $S = \{0\}$ boundary.

**Main declarations**

- `Combinatorics.ImpartialOutcome`, `Combinatorics.instFintypeImpartialOutcome`, `Combinatorics.card_impartialOutcome`, `Combinatorics.ImpartialOutcome.equivBool`
- `Combinatorics.subtractionDigraph`, `Combinatorics.subtractionDigraph_wellFounded_flip`, `Combinatorics.subtractionDigraph_isOutLocallyFinite`, `Combinatorics.subtractionDigraph_isAcyclic`, `Combinatorics.subtractionDigraph_eq_iff`
- `Combinatorics.subtractionNext`, `Combinatorics.mem_subtractionNext_iff_sub`, `Combinatorics.mem_subtractionNext_iff_int`, `Combinatorics.subtractionNextFinset`, `Combinatorics.coe_subtractionNextFinset`
- `Combinatorics.subtractionOutcome`, `Combinatorics.subtractionOutcome_eq_P_iff_isPPosition`, `Combinatorics.subtractionOutcome_eq_N_iff_isNPosition`, `Combinatorics.subtractionOutcome_eq_P_iff_forall`, `Combinatorics.subtractionOutcome_eq_N_iff_exists`
- `Combinatorics.subtractionSG`, `Combinatorics.subtractionSG_def`, `Combinatorics.subtractionSG_eq_sInf_compl`, `Combinatorics.subtractionSG_eq_iff`, `Combinatorics.subtractionSG_le`, `Combinatorics.subtractionSG_congr_le`, `Combinatorics.subtractionOutcome_congr_le`
- `Combinatorics.isPPosition_subtractionDigraph_iff_subtractionSG_eq_zero`, `Combinatorics.subtractionOutcome_eq_P_iff_subtractionSG_eq_zero`, `Combinatorics.subtractionOutcome_eq_N_iff_subtractionSG_pos`, `Combinatorics.subtractionOutcome_eq_iff_subtractionSG_eq_zero`, `Combinatorics.subtractionOutcome_eq_N_iff_subtractionSG_ne_zero`
- `Combinatorics.subtractionPGame`, `Combinatorics.instIsImpartialSubtractionPGame`, `Combinatorics.instIsShortSubtractionPGame`, `Combinatorics.grundy_subtractionPGame`, `Combinatorics.equiv_zero_subtractionPGame_iff`, `Combinatorics.grundy_subtractionPGame_add`
- `Combinatorics.subtractionSG_pos_univ`, `Combinatorics.subtractionPGame_pos_univ_equiv_nim`, `Combinatorics.subtractionSG_singleton_one`, `Combinatorics.subtractionDigraph_singleton_zero`

**Literature-linked results**

- *theorem, close match* — Proves Sprague–Grundy equivalences, outcome characterizations, and nim-sum properties for normal-play subtraction games. (52 declarations; Golomb 1966; Larsson, Hegarty & Fraenkel 2011; Fraenkel & Yesha 1986; Blass & Fraenkel 1990)

**Sources**: [Conway 2000](https://doi.org/10.1201/9781439864159), *On Numbers and Games*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Golomb 1966](https://doi.org/10.1016/s0021-9800(66)80016-9), *A mathematical investigation of games of “take-away”*; [Larsson, Hegarty & Fraenkel 2011](https://doi.org/10.1016/j.tcs.2010.11.015), *Invariant and dual subtraction games resolving the Duchêne–Rigo conjecture*; [Fraenkel & Yesha 1986](https://doi.org/10.1016/0097-3165(86)90058-0), *The generalized Sprague-Grundy function and its invariance under certain mappings*; [Blass & Fraenkel 1990](https://doi.org/10.1016/0304-3975(90)90098-3), *The Sprague-Grundy function for Wythoff's game*


### Finite Subtraction Games: Recurrences and Ultimate Periodicity

`PaperLib.Combinatorics.SubtractionGame.Finite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SubtractionGame/Finite.lean) · 31 public theorems · 0 definitions · 525 lines

This module develops the structural theory of one-heap normal-play subtraction games with a finite subtraction set $S \subseteq \mathbb{N}$:

1. **Zero-filtering invariance and cardinality bounds**: removing $0$ from $S$ leaves `subtractionNextFinset`, `subtractionNext`, `subtractionSG`, and `subtractionOutcome` unchanged (`subtractionNextFinset_filter_pos`, `subtractionNext_filter_pos`, `subtractionSG_filter_pos`, `subtractionOutcome_filter_pos`), while a finite subtraction set uniformly bounds both the number of legal options and the Sprague–Grundy value at every heap size (`card_subtractionNextFinset_le_of_finset`, `card_subtractionNextFinset_le_ncard`, `subtractionSG_le_card`, `subtractionSG_le_ncard`).
2. **Threshold recurrences above $\max S$**: when $S$ is a nonempty finite set of positive integers and $u \ge \max S$, every element $s \in S$ defines a legal move $u - s < u$, yielding unguarded image formulas for options, Sprague–Grundy values, and normal-play outcomes (`subtractionNextFinset_eq_image_sub`, `subtractionNext_eq_image_sub`, `subtractionSG_eq_mexGap_image_of_max_le`, `subtractionOutcome_eq_P_iff_forall_of_max_le`, `subtractionOutcome_eq_N_iff_exists_of_max_le`).
3. **Ultimate periodicity and explicit window bounds**: pigeonhole collision on sliding windows of length $\max S$ proves quantitative preperiod and period upper bounds $(|S| + 1)^{\max S}$ for Sprague–Grundy sequences and $2^{\max S}$ for outcome sequences (`exists_isEventuallyPeriodicFrom_subtractionSG_le_pow`, `minimalEventualPeriod_subtractionSG_le_pow`, `minimalEventualPreperiod_subtractionSG_lt_pow`, `exists_isEventuallyPeriodicFrom_subtractionOutcome_le_two_pow`, `minimalEventualPeriod_subtractionOutcome_le_two_pow`, `minimalEventualPreperiod_subtractionOutcome_lt_two_pow`), and establishes that every finite subtraction set $S \subseteq \mathbb{N}$ yields eventually periodic Sprague–Grundy and outcome sequences (`isEventuallyPeriodicSeq_subtractionSG_of_finite`, `isEventuallyPeriodicSeq_subtractionOutcome_of_finite`).
4. **Concrete take-away witness ($S = \{1, 2, 3\}$) and sharpness examples**: closed-form evaluation `subtractionSG ({1, 2, 3} : Set ℕ) u = u % 4`, exact minimal eventual period `4` and minimal eventual preperiod `0` for both Sprague–Grundy and outcome sequences, alongside sharpness witnesses for the $u \ge \max S$ threshold and the finiteness hypothesis `S.Finite`.

**Main declarations**

- `Combinatorics.subtractionNextFinset_filter_pos`, `Combinatorics.subtractionNext_filter_pos`, `Combinatorics.subtractionSG_filter_pos`, `Combinatorics.subtractionOutcome_eq_ite_subtractionSG`, `Combinatorics.subtractionOutcome_filter_pos`
- `Combinatorics.card_subtractionNextFinset_le_of_finset`, `Combinatorics.card_subtractionNextFinset_le_ncard`, `Combinatorics.subtractionSG_le_card`, `Combinatorics.subtractionSG_le_ncard`
- `Combinatorics.subtractionNextFinset_eq_image_sub`, `Combinatorics.subtractionNext_eq_image_sub`, `Combinatorics.subtractionSG_eq_mexGap_image_of_max_le`, `Combinatorics.subtractionOutcome_eq_P_iff_forall_of_max_le`, `Combinatorics.subtractionOutcome_eq_N_iff_exists_of_max_le`
- `Combinatorics.exists_isEventuallyPeriodicFrom_subtractionSG_le_pow`, `Combinatorics.minimalEventualPeriod_subtractionSG_le_pow`, `Combinatorics.minimalEventualPreperiod_subtractionSG_lt_pow`, `Combinatorics.exists_isEventuallyPeriodicFrom_subtractionOutcome_le_two_pow`, `Combinatorics.minimalEventualPeriod_subtractionOutcome_le_two_pow`, `Combinatorics.minimalEventualPreperiod_subtractionOutcome_lt_two_pow`, `Combinatorics.isEventuallyPeriodicSeq_subtractionSG_of_finite`, `Combinatorics.isEventuallyPeriodicSeq_subtractionOutcome_of_finite`
- `Combinatorics.subtractionSG_takeAwayThree`, `Combinatorics.subtractionOutcome_takeAwayThree_eq_P_iff`, `Combinatorics.minimalEventualPeriod_subtractionSG_takeAwayThree`, `Combinatorics.minimalEventualPreperiod_subtractionSG_takeAwayThree`, `Combinatorics.minimalEventualPeriod_subtractionOutcome_takeAwayThree`, `Combinatorics.minimalEventualPreperiod_subtractionOutcome_takeAwayThree`, `Combinatorics.subtractionSG_ne_mexGap_image_zero_takeAwayThree`, `Combinatorics.not_isEventuallyPeriodicSeq_subtractionSG_pos_univ`, `Combinatorics.isEventuallyPeriodicFrom_subtractionOutcome_pos_univ`

**Literature-linked results**

- *theorem, close match* — Proves bounded-window recurrences and ultimate periodicity of both outcomes and Sprague–Grundy sequences for finite subtraction sets. (31 declarations; Golomb 1966; Larsson, Hegarty & Fraenkel 2011; Althöfer & Bültermann 1995; Dress, Flammenkamp & Pink 1999)

**Sources**: [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Berlekamp, Conway & Guy 2004](https://doi.org/10.1201/9780429487309), *Winning Ways for Your Mathematical Plays, Volume 4*; [Golomb 1966](https://doi.org/10.1016/s0021-9800(66)80016-9), *A mathematical investigation of games of “take-away”*; [Larsson, Hegarty & Fraenkel 2011](https://doi.org/10.1016/j.tcs.2010.11.015), *Invariant and dual subtraction games resolving the Duchêne–Rigo conjecture*; [Althöfer & Bültermann 1995](https://doi.org/10.1016/0304-3975(95)00019-s), *Superlinear period lengths in some subtraction games*; [Dress, Flammenkamp & Pink 1999](https://doi.org/10.1006/aama.1998.0632), *Additive Periodicity of the Sprague–Grundy Function of Certain Nim Games*; [Larsson 2012](https://doi.org/10.1016/j.tcs.2011.11.021), *The *-operator and invariant subtraction games*


### Eventual Periodicity, Minimal Periods, and Minimal Preperiods of Sequences

`PaperLib.Combinatorics.SubtractionGame.Periodicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SubtractionGame/Periodicity.lean) · 43 public theorems · 3 definitions · 636 lines

Flags: 2 formalization caveats

This module develops the structural theory of eventually periodic sequences `a : ℕ → α` in `namespace Function`, building directly on `Function.IsEventuallyPeriodicSeq` from `PaperLib.Computability.Automata.Substitution` without duplicating its predicate.

**Main declarations**

- `Function.IsEventuallyPeriodicFrom`, `Function.isEventuallyPeriodicSeq_iff_exists_from`, `Function.IsEventuallyPeriodicFrom.apply_eq_add_sub_mod`, `Function.IsEventuallyPeriodicFrom.gcd`, `Function.IsEventuallyPeriodicFrom.preperiod_transfer`
- `Function.minimalEventualPeriod`, `Function.minimalEventualPreperiod`, `Function.isEventuallyPeriodicFrom_minimalEventualPreperiod_minimalEventualPeriod`
- `Function.minimalEventualPeriod_dvd`, `Function.minimalEventualPreperiod_le`, `Function.isEventuallyPeriodicFrom_iff_dvd_and_le`, `Function.minimalEventualPeriod_eq_iff`, `Function.minimalEventualPeriod_eq_iff_dvd`, `Function.minimalEventualPreperiod_eq_iff`, `Function.minimalEventualPeriod_comp_injective`, `Function.minimalEventualPreperiod_comp_injective`
- `Function.countable_setOf_isEventuallyPeriodicSeq`, `Function.not_isEventuallyPeriodicSeq_of_long_avoidance`, `Function.not_isEventuallyPeriodicSeq_indicator_of_unbounded_gaps`

**Literature-linked results**

- *theorem, close match* — Proves existence, minimality, and divisibility properties of minimal periods and preperiods for eventually periodic sequences. (43 declarations; Golomb 1966; Blass & Fraenkel 1990; Althöfer & Bültermann 1995; Dress, Flammenkamp & Pink 1999)

**Sources**: [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Berlekamp, Conway & Guy 2018](https://doi.org/10.1201/9780429487330), *Winning Ways for Your Mathematical Plays*; [Golomb 1966](https://doi.org/10.1016/s0021-9800(66)80016-9), *A mathematical investigation of games of “take-away”*; [Blass & Fraenkel 1990](https://doi.org/10.1016/0304-3975(90)90098-3), *The Sprague-Grundy function for Wythoff's game*; [Althöfer & Bültermann 1995](https://doi.org/10.1016/0304-3975(95)00019-s), *Superlinear period lengths in some subtraction games*; [Dress, Flammenkamp & Pink 1999](https://doi.org/10.1006/aama.1998.0632), *Additive Periodicity of the Sprague–Grundy Function of Certain Nim Games*


