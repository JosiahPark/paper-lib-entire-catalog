# Game

Area `PaperLib.SetTheory.Game` of DeepMind's PaperLib: 34 modules, 1,763 public theorems, 379 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AtomicWeight` | 42 | Integer Atomic Weights and the Atomic Weight Calculus |
| `Basic` | 65 | Disjunctive Sum and the Partially Ordered Abelian Group of Conway Games |
| `Birthday` | 37 | Ordinal Birthdays and Conway's Canonical Ordinal Embedding on Pre-Games |
| `Blocking` | 43 | Hereditarily Blocking Pre-Games and the Blocking Misère Universe |
| `Dyadic` | 64 | Dyadic Rationals as Short Numeric Pre-Games and Surreal Numbers |
| `Dyadic/Basic` | 20 | Canonical Dyadic Pre-Games: Order and Additive Structure |
| `Dyadic/Int` | 28 | Canonical Integer Pre-Games |
| `Dyadic/ShortSurreal` | 21 | Canonical Dyadic Forms, Simplicity, and Short Surreals |
| `Impartial` | 75 | Impartial Games, Nim Heaps, and the Sprague–Grundy and Bouton Theorems |
| `Infinitesimal` | 116 | Dyadic Powers, Star Translation, and Conway Infinitesimals |
| `Misere` | 124 | Misère Outcome Classes, Recursive Win Predicates, and Universe Congruence on Pre-Games |
| `MisereExpansion` | 27 | $\mathcal{U}$-Expansions and Additive Congruence in Misère Game Theory |
| `MisereForm` | 93 | Augmented Combinatorial Pre-Games and Misère Outcomes |
| `MisereSimplest` | 20 | $\mathcal{U}$-Simplest Forms in Misère Game Theory |
| `MisereUniverse` | 60 | Misère Universes, Modulo-$\mathcal{A}$ Equivalence, and Siegel's Comparison Theorem |
| `OmegaSignExpansion` | 38 | Gonshor Sign-Expansions of Omega-Powers and Ordered Exponential Fields |
| `OrdinalSum` | 108 | Ordinal Sums of Pre-Games, Equivalence Modulo Domination, and McKay's Theorem |
| `PGame` | 146 | Combinatorial Pre-Games and Conway's Recursive Order |
| `RemoteStar` | 84 | All-Small Games, Remote-Star Comparison, and Far-Star Equivalence |
| `SchmidtGame/Defs` | 154 | Schmidt's Game on `ℝ`: Intervals, Strategies, Plays, and Basic Properties |
| `SchmidtGame/Filter` | 29 | The Countably Complete Filter of `α`-Winning Sets in Schmidt's Game |
| `SchmidtGame/Perfect` | 16 | Perfect Null Nowhere-Dense Subsets in Schmidt's Game |
| `SchmidtGame/Regimes` | 33 | Trivial and Non-Trivial Parameter Regimes in Schmidt's Game |
| `Short` | 29 | Canonical Ordinal Game Embedding and Short Pre-Games |
| `Surreal` | 74 | Surreal Pre-Games, Linearly Ordered Group Structure, and Conway's Simplicity Theorem |
| `SurrealExponential` | 6 | Kruskal–Gonshor Surreal Exponential Function |
| `SurrealField` | 34 | Conway Multiplication and the Ordered Field of Surreal Numbers |
| `SurrealHahnExp` | 13 | Hahn-Series Construction of the Kruskal–Gonshor Exponential |
| `SurrealHahnSeries` | 51 | Universe-Bounded Surreal Hahn Series |
| `SurrealNormalForm` | 8 | Conway Normal Form Isomorphism on Surreal Numbers |
| `SurrealOmegaExp` | 24 | Conway's Omega-Map on Surreal Numbers |
| `SurrealReal` | 31 | Real Embedding and Archimedean Omega-Valuation on Surreal Numbers |
| `SurrealSignExpansion` | 43 | Gonshor Sign-Expansions, Conway Simplicity, and Ordinal Sign-Expansions |
| `SurrealValuation` | 7 | Gonshor Omega-Tower Index Bijection |

### Integer Atomic Weights and the Atomic Weight Calculus

`PaperLib.SetTheory.Game.AtomicWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/AtomicWeight.lean) · 42 public theorems · 4 definitions · 976 lines

Flags: 1 formalization caveat

This module develops integer atomic weights (`SetTheory.Game.HasIntAtomicWeight`, `SetTheory.Game.atomicWeight`) for Conway quotient games `SetTheory.Game.{u}` on top of remote-star comparisons and far-star equivalence (`PaperLib.SetTheory.Game.RemoteStar`). It proves uniqueness, negation and short-summand additivity, the Far-Star Criterion, Conway's Two Ahead Rule with sharpness witnesses, Conway's Integer Simplicity Criterion for finite option lists, and the integer-valued Atomic Weight Calculus. All proofs rely solely on standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `SetTheory.Game.HasIntAtomicWeight`: predicate asserting `FarStarEquiv g (n • Game.up)` for an integer `n : ℤ`.
- `SetTheory.Game.atomicWeight`: chosen integer atomic weight of `g : Game.{u}`, returning `0` when no integer atomic weight exists.

**Main results**

- `SetTheory.Game.hasIntAtomicWeight_zsmul_up`, `SetTheory.Game.hasIntAtomicWeight_up`, `SetTheory.Game.hasIntAtomicWeight_down`, `SetTheory.Game.hasIntAtomicWeight_zero`, `SetTheory.Game.hasIntAtomicWeight_nim`, `SetTheory.Game.hasIntAtomicWeight_star`: basic integer atomic weight evaluations.
- `SetTheory.Game.farStarGT_zsmul_up_iff`, `SetTheory.Game.farStarLT_zsmul_up_iff`, `SetTheory.Game.farStarFuzzy_zsmul_up_iff`: remote-star classification of `k • Game.up`.
- `SetTheory.Game.hasIntAtomicWeight_unique`, `SetTheory.Game.atomicWeight_eq_of_hasIntAtomicWeight`, `SetTheory.Game.hasIntAtomicWeight_of_exists`: uniqueness and characterization of `atomicWeight`.
- `SetTheory.Game.HasIntAtomicWeight.neg`, `SetTheory.Game.hasIntAtomicWeight_neg_iff`, `SetTheory.Game.HasIntAtomicWeight.add`, `SetTheory.Game.HasIntAtomicWeight.sub`, `SetTheory.Game.atomicWeight_neg`, `SetTheory.Game.atomicWeight_add`, `SetTheory.Game.atomicWeight_sub`: negation and short-summand linearity.
- `SetTheory.Game.HasIntAtomicWeight.farStarGT_iff`, `SetTheory.Game.HasIntAtomicWeight.farStarLT_iff`, `SetTheory.Game.HasIntAtomicWeight.farStarFuzzy_iff`: the Far-Star Criterion for short games.
- `SetTheory.Game.HasIntAtomicWeight.two_le_pos`, `SetTheory.Game.HasIntAtomicWeight.one_le_not_le_zero`, `SetTheory.Game.HasIntAtomicWeight.le_neg_one_not_zero_le`, `SetTheory.Game.HasIntAtomicWeight.le_neg_two_neg`, `SetTheory.Game.not_pos_up_add_star`, `SetTheory.Game.exists_no_hasIntAtomicWeight_one`, `SetTheory.Game.not_exists_hasIntAtomicWeight_half_up`: Conway's Two Ahead Rule, sharpness at `up + star`, and non-existence of integer atomic weights for `1` and `{2 • up | down}`.
- `SetTheory.Game.exists_lt_and_lt_iff_add_two_le`, `SetTheory.Game.exists_intCast_ofLists_iff`, `SetTheory.Game.not_exists_intCast_ofLists_zero_one`: Conway's Integer Simplicity Criterion for finite option lists.
- `SetTheory.Game.HasIntAtomicWeight.of_ofLists_farStarGT_bounds`, `SetTheory.Game.HasIntAtomicWeight.of_ofLists_farStarLT_bounds`, `SetTheory.Game.HasIntAtomicWeight.of_ofLists_farStarFuzzy`, `SetTheory.Game.HasIntAtomicWeight.of_ofLists_int_farStarGT`, `SetTheory.Game.HasIntAtomicWeight.of_ofLists_int_farStarLT`, `SetTheory.Game.HasIntAtomicWeight.of_ofLists_int_farStarFuzzy`, `SetTheory.Game.HasIntAtomicWeight.of_ofLists_int`: the integer-valued Atomic Weight Calculus.

**Literature-linked results**

- *theorem, narrower than source* — Establishes uniqueness, additivity/negation linearity, and the remote-star sign characterization for integer atomic weights. (10 declarations; Siegel 2013)
- *theorem, narrower than source* — Formalizes Conway's Two-Ahead Rule for integer atomic weights (aw(G) ≥ 2 ⇒ G > 0, aw(G) ≥ 1 ⇒ G ⊴ 0, and duals) together with sharpness at ↑ + *. (6 declarations; Conway 2001)
- *theorem, narrower than source* — Formalizes the recursive atomic weight calculus (including the eccentric-game far-star tie-breakers) in the integer-valued setting. (4 declarations; Berlekamp, Conway & Guy 2018)

**Sources**: Conway 2001, *On numbers and games*; [Berlekamp, Conway & Guy 2018](https://doi.org/10.1201/9780429487330), *Winning Ways for Your Mathematical Plays*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*


### Disjunctive Sum and the Partially Ordered Abelian Group of Conway Games

`PaperLib.SetTheory.Game.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/Basic.lean) · 65 public theorems · 13 definitions · 626 lines

This module constructs the disjunctive sum and difference operations on combinatorial pre-games (`SetTheory.PGame`) and passes to the Conway-equivalence quotient `SetTheory.Game`, establishing its nontrivial partially ordered commutative group structure:

1. **Disjunctive sum and difference on `SetTheory.PGame`**: nested structural recursion defining `x + y` and `x - y = x + -y`, move-index equivalences `toLeftMovesAdd` and `toRightMovesAdd`, and quantifier decomposition lemmas over Left and Right moves of `x + y`.
2. **Structural relabellings of addition and exact distributive negation**: canonical `Relabelling`s for `x + 0`, `0 + x`, `x + y` vs `y + x`, `(x + y) + z` vs `x + (y + z)`, congruence under `Relabelling`, and the exact pre-game tree identity `-(x + y) = -x + -y`.
3. **Monotonicity, Tweedledum–Tweedledee inverse law, and cancellation**: translation monotonicity of `≤`, Conway's copycat strategy proving `(-x + x).Equiv 0` and `(x - x).Equiv 0`, bidirectional order/equivalence/fuzziness cancellation laws, and difference-against-zero characterizations.
4. **Quotient carrier `SetTheory.Game` and partially ordered abelian group**: quotient carrier `Game = Quotient PGame.setoid`, canonical projection `Game.mk`, `AddCommGroup Game`, `PartialOrder Game`, `IsOrderedAddMonoid Game`, `Nontrivial Game` (`0 < 1`), and `Game.star` as a nonzero element of order `2` incomparable with `0`.

**Main declarations**

- `SetTheory.PGame.add`, `SetTheory.PGame.toLeftMovesAdd`, `SetTheory.PGame.toRightMovesAdd`: disjunctive sum of pre-games and disjoint-union move equivalences.
- `SetTheory.PGame.Relabelling.addZero`, `SetTheory.PGame.Relabelling.zeroAdd`, `SetTheory.PGame.Relabelling.addComm`, `SetTheory.PGame.Relabelling.addAssoc`, `SetTheory.PGame.Relabelling.addCongr`, `SetTheory.PGame.neg_add`: structural relabellings of `+` and exact distributive negation.
- `SetTheory.PGame.add_le_add_right`, `SetTheory.PGame.neg_add_cancel_equiv`, `SetTheory.PGame.add_le_add_iff_right`, `SetTheory.PGame.sub_le_zero_iff`, `SetTheory.PGame.equiv_iff_sub_equiv_zero`: monotonicity, Tweedledum–Tweedledee inverse law, and order cancellation on pre-games.
- `SetTheory.Game`, `SetTheory.Game.mk`, `SetTheory.Game.star`, `SetTheory.Game.instAddCommGroup`, `SetTheory.Game.instPartialOrder`, `SetTheory.Game.instIsOrderedAddMonoid`, `SetTheory.Game.star_add_star`, `SetTheory.Game.exists_incomparable`: quotient of Conway games and its partially ordered abelian group structure.

**Literature-linked results**

- *theorem, exact match* — Establishes the abelian group laws (including G + (-G) = 0 and * + * = 0) and translation-invariant partial order on SetTheory.Game. (8 declarations; Conway 2001)

**Sources**: Conway 2001, *On numbers and games*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*


### Ordinal Birthdays and Conway's Canonical Ordinal Embedding on Pre-Games

`PaperLib.SetTheory.Game.Birthday` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/Birthday.lean) · 37 public theorems · 5 definitions · 407 lines

This module develops the transfinite rank hierarchy of combinatorial pre-games via recursive ordinal birthdays and Conway's canonical embedding of ordinals into pre-games:

1. **Recursive ordinal birthday**: structural recursion `SetTheory.PGame.birthday` assigning to each pre-game `x = {xᴸ | xᴿ}` the ordinal `max (⨆ i, (xᴸ i).birthday + 1) (⨆ j, (xᴿ j).birthday + 1)`, together with the upper-bound and strict lower-bound characterizations `birthday_le_iff` and `lt_birthday_iff`.
2. **Option decrease, zero-birthday characterization, and structural invariance**: strict decrease of `birthday` along Left moves, Right moves, `IsOption`, and `Subsequent`; characterization of birthday `0` by empty move types; exact values on `0`, `1`, `-1`, and `star`; and invariance under negation and `Relabelling`.
3. **Canonical Conway ordinal embedding into `PGame`**: well-founded transfinite recursion `Ordinal.toPGame` sending each ordinal `o` to `{b.toPGame | }_{b < o}`, move-index equivalence `Ordinal.toLeftMovesToPGame`, emptiness of Right moves, and structural relabellings identifying `(0 : Ordinal).toPGame` with `0` and `(1 : Ordinal).toPGame` with `1`.
4. **Birthday identity, strict order-embedding, and Conway's Ordinal Bounding Theorem**: exact rank identity `o.toPGame.birthday = o`, strict order-embedding characterizations for `≤`, `LF`, `<`, and `Equiv`, and Conway's sharp two-sided bounds `-x.birthday.toPGame ≤ x ≤ x.birthday.toPGame` and `-o.toPGame < x < o.toPGame` whenever `x.birthday < o`.

**Main declarations**

- `SetTheory.PGame.birthday`, `SetTheory.PGame.birthday_le_iff`, `SetTheory.PGame.lt_birthday_iff`: recursive ordinal birthday and order characterizations.
- `SetTheory.PGame.birthday_moveLeft_lt`, `SetTheory.PGame.birthday_moveRight_lt`, `SetTheory.PGame.IsOption.birthday_lt`, `SetTheory.PGame.Subsequent.birthday_lt`, `SetTheory.PGame.birthday_eq_zero_iff`, `SetTheory.PGame.birthday_neg`, `SetTheory.PGame.Relabelling.birthday_eq`: strict option decrease, zero characterization, and invariance under negation and relabelling.
- `Ordinal.toPGame`, `Ordinal.toLeftMovesToPGame`, `Ordinal.instIsEmptyRightMovesToPGame`, `Ordinal.toPGameZeroRelabelling`, `Ordinal.toPGameOneRelabelling`: canonical Conway ordinal pre-games, move projections, and relabellings at `0` and `1`.
- `Ordinal.birthday_toPGame`, `Ordinal.toPGame_le_iff`, `Ordinal.toPGame_lf_iff`, `Ordinal.toPGame_lt_iff`, `Ordinal.toPGame_equiv_iff`: exact birthday identity and strict order-embedding equivalences.
- `SetTheory.PGame.le_toPGame_of_birthday_le`, `SetTheory.PGame.neg_toPGame_le_of_birthday_le`, `SetTheory.PGame.le_birthday_toPGame`, `SetTheory.PGame.neg_birthday_toPGame_le`, `SetTheory.PGame.lt_toPGame_of_birthday_lt`, `SetTheory.PGame.neg_toPGame_lt_of_birthday_lt`: Conway's Ordinal Bounding Theorem.

**Literature-linked results**

- *theorem, exact match* — Proves birthday(α) = α and that α ↦ α.toPGame preserves and reflects Conway's order. (4 declarations; Conway 2001)
- *theorem, exact match* — Every pre-game x satisfies -birthday(x) ≤ x ≤ birthday(x), and -α &lt; x &lt; α whenever birthday(x) &lt; α. (6 declarations; Conway 2001)

**Sources**: Conway 2001, *On numbers and games*; [Gonshor 1986](https://doi.org/10.1017/cbo9780511629143), *An Introduction to the Theory of Surreal Numbers*


### Hereditarily Blocking Pre-Games and the Blocking Misère Universe

`PaperLib.SetTheory.Game.Blocking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/Blocking.lean) · 43 public theorems · 2 definitions · 530 lines

This module develops *hereditarily blocking* combinatorial pre-games on `SetTheory.PGame.{u}` and shows that they form a canonical misère universe strictly contained in the full pre-game universe:

1. **Hereditarily blocking pre-games (`SetTheory.PGame.IsBlocking`)**: inductive predicate requiring that whenever Left (resp. Right) has no legal moves in `x`, in every Right (resp. Left) option, Left (resp. Right) either has no legal moves (`IsEmpty`) or admits a move to a position with no legal moves for that player, and all Left and Right options are hereditarily blocking. Includes recursive characterization `isBlocking_iff`, constructor characterization `isBlocking_mk_iff`, subposition inheritance (`IsBlocking.moveLeft`, `IsBlocking.moveRight`, `IsBlocking.of_isOption`, `IsBlocking.of_subsequent`), sufficient criteria (`of_nonempty`, `of_isEmpty_both`), evaluations on `0`, `1`, `-1`, `star`, and canonical ordinal pre-games `Ordinal.toPGame`, closure under negation, disjunctive sum, subtraction, and `Relabelling`.
2. **The blocking universe (`SetTheory.PGame.blockingUniverse`)**: carrier set `{x : PGame.{u} | IsBlocking x}`, membership API, proof of `IsMisereUniverse (blockingUniverse.{u})`, specialized congruence laws for `MisereLEOn` and `MisereEquivOn`, and non-vacuity and separation witnesses showing that `IsBlocking` and `IsShort` are independent and that `star + star` remains separated from `0` inside `blockingUniverse`.

**Main definitions**

- `SetTheory.PGame.IsBlocking`: inductive hereditary blocking predicate on `PGame.{u}`.
- `SetTheory.PGame.blockingUniverse`: set `{x : PGame.{u} | IsBlocking x}` of hereditarily blocking pre-games.

**Main results**

- `SetTheory.PGame.isBlocking_iff`, `SetTheory.PGame.isBlocking_mk_iff`, `SetTheory.PGame.IsBlocking.leftCondition`, `SetTheory.PGame.IsBlocking.rightCondition`, `SetTheory.PGame.IsBlocking.moveLeft`, `SetTheory.PGame.IsBlocking.moveRight`, `SetTheory.PGame.IsBlocking.of_isOption`, `SetTheory.PGame.IsBlocking.of_subsequent`, `SetTheory.PGame.IsBlocking.of_nonempty`, `SetTheory.PGame.IsBlocking.of_isEmpty_both`, `SetTheory.PGame.isBlocking_of_isEmpty_left`, `SetTheory.PGame.isBlocking_of_isEmpty_right`: structural characterizations, subposition descent, and sufficient conditions.
- `SetTheory.PGame.isBlocking_zero`, `SetTheory.PGame.isBlocking_one`, `SetTheory.PGame.isBlocking_neg_one`, `SetTheory.PGame.isBlocking_star`, `SetTheory.PGame.IsBlocking.neg`, `SetTheory.PGame.isBlocking_neg_iff`, `SetTheory.PGame.IsBlocking.add`, `SetTheory.PGame.IsBlocking.sub`, `SetTheory.PGame.Relabelling.isBlocking`, `SetTheory.PGame.Relabelling.isBlocking_iff`, `SetTheory.PGame.isBlocking_toPGame`, `SetTheory.PGame.isBlocking_neg_toPGame`: canonical evaluations, algebraic closure, relabelling invariance, and ordinal pre-games.
- `SetTheory.PGame.isMisereUniverse_blockingUniverse`, `SetTheory.PGame.MisereLEOn.blockingUniverse_misereOutcome_le`, `SetTheory.PGame.MisereEquivOn.blockingUniverse_misereOutcome_eq`, `SetTheory.PGame.MisereEquivOn.blockingUniverse_neg_iff`, `SetTheory.PGame.MisereEquivOn.blockingUniverse_add`, `SetTheory.PGame.MisereEquivOn.blockingUniverse_mk_congr`: misère universe structure and specialized congruence laws.
- `SetTheory.PGame.exists_short_isBlocking`, `SetTheory.PGame.exists_short_not_isBlocking`, `SetTheory.PGame.exists_isBlocking_not_isShort`, `SetTheory.PGame.blockingUniverse_ssubset_univ`, `SetTheory.PGame.not_misereLEOn_blockingUniverse_star_add_star_zero`, `SetTheory.PGame.not_misereEquivOn_blockingUniverse_star_add_star_zero`: independence from `IsShort`, proper containment in `Set.univ`, and separation of `star + star` from `0`.

**Literature-linked results**

- *theorem, broader than source* — Proves that hereditarily blocking pre-games are closed under options, conjugation, and disjunctive sum, forming a proper misère universe inside PGame.{u}. (4 declarations; Davies & Milley 2026)
- *theorem, broader than source* — Establishes compatibility of the modulo-blocking preorder and equivalence with outcomes, negation, disjunctive sum, and option constructors. (5 declarations; Davies & Milley 2026)

**Sources**: [Davies & Milley 2026](https://doi.org/10.5070/c66165692), *Order and inverses in the monoid of misère blocking games*; [Larsson, Nowakowski & Santos 2025](https://doi.org/10.1017/9781009565486.006), *Absolute combinatorial game theory*


### Dyadic Rationals as Short Numeric Pre-Games and Surreal Numbers

`PaperLib.SetTheory.Game.Dyadic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/Dyadic.lean) · 64 public theorems · 16 definitions · 1,413 lines

This module develops Conway's canonical binary-tree representation of integers (`ℤ`) and dyadic rationals (`Dyadic`) as short numeric pre-games (`SetTheory.PGame.{u}`) and surreal numbers (`SetTheory.Surreal.{u}`), proves exact birthday and additive/order-embedding theorems, enumerates the `2 ^ b` canonical dyadic forms of surreal birthday `b`, and establishes the Short Surreal Representation Theorem identifying short numeric pre-games up to Conway equivalence with `Dyadic`.

**Main declarations**

- `SetTheory.Surreal.instAddCommGroupWithOne`, `SetTheory.Surreal.instZeroLEOneClass`, `SetTheory.Surreal.instCharZero`: canonical `ℤ`-cast and characteristic-zero instances on `SetTheory.Surreal.{u}` under standard Lean axioms.
- `Int.toPGame`, `Int.toPGame_def`, `Int.instIsShortToPGame`, `Int.instIsNumericToPGame`, `Int.birthday_toPGame`, `Int.surrealMk_toPGame`: canonical integer pre-games, shortness, numericity, exact `natAbs` birthday, and surreal evaluation.
- `Dyadic.denExp`, `Dyadic.surrealBirthday`, `Dyadic.toPGame`, `Dyadic.instIsShortToPGame`, `Dyadic.instIsNumericToPGame`, `Dyadic.birthday_toPGame`: binary denominator exponent, closed-form surreal birthday, recursive binary-cut pre-game `d.toPGame`, and exact birthday identity.
- `Dyadic.toSurreal`, `Dyadic.toSurrealOrderEmbedding`, `Dyadic.toSurreal_le_iff`, `Dyadic.toSurreal_lt_iff`, `Dyadic.toSurreal_injective`: additive and order-embedding homomorphism from `Dyadic` into `SetTheory.Surreal.{u}` proved via Conway's Simplicity Theorem.
- `Dyadic.finsetOfSurrealBirthday`, `Dyadic.card_finsetOfSurrealBirthday`, `Dyadic.finsetOfSurrealBirthdayLE`, `Dyadic.card_finsetOfSurrealBirthdayLE`: exact finite level sets of canonical dyadic forms of birthday `b` (`2 ^ b`) and `≤ b` (`2 ^ (b + 1) - 1`).
- `SetTheory.PGame.IsShort.existsUnique_dyadic_equiv`, `SetTheory.PGame.IsShort.toDyadic`, `SetTheory.PGame.toPGame_toDyadic_equiv`, `SetTheory.PGame.toSurreal_toDyadic`, `SetTheory.PGame.IsShort.toDyadic_eq_iff`: Short Surreal Representation Theorem.

**Literature-linked results**

- *theorem, exact match* — Verifies exact surreal birthday identities, additive and order preservation, and the 2^b enumeration of dyadic rationals born on day b. (6 declarations; Conway 2001)
- *theorem, exact match* — Every short numeric pre-game is Conway-equivalent to a unique dyadic rational. (5 declarations; Conway 2001)

**Sources**: Conway 2001, *On numbers and games*; [Gonshor 1986](https://doi.org/10.1017/cbo9780511629143), *An Introduction to the Theory of Surreal Numbers*


### Canonical Dyadic Pre-Games: Order and Additive Structure

`PaperLib.SetTheory.Game.Dyadic.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/Dyadic/Basic.lean) · 20 public theorems · 5 definitions · 1,032 lines

This module defines `SetTheory.PGame.dyadicToPGame`, proves strict agreement with `intToPGame` on integers, establishes shortness (`instIsShortDyadicToPGame`) and numericity (`instIsNumericDyadicToPGame`), proves the order embedding (`dyadicToPGame_le_iff`, `dyadicToPGame_lt_iff`, `dyadicToPGame_equiv_iff`), constructs structural negation relabellings (`dyadicToPGameNegRelabelling`), and proves additivity (`dyadicToPGame_add_equiv`, `dyadicToPGame_sub_equiv`).

**Main declarations**

- `SetTheory.PGame.dyadicMeasure`, `SetTheory.PGame.dyadicToPGame`, `SetTheory.PGame.dyadicToPGame_zero`, `SetTheory.PGame.dyadicToPGame_ofOdd_nonpos`, `SetTheory.PGame.dyadicToPGame_ofOdd_pos`, `SetTheory.PGame.dyadicToPGame_intCast`, `SetTheory.PGame.dyadicToPGame_one`: canonical dyadic pre-game construction and move API.
- `SetTheory.PGame.instIsShortDyadicToPGame`, `SetTheory.PGame.instIsNumericDyadicToPGame`, `SetTheory.PGame.dyadicToPGame_le_iff`, `SetTheory.PGame.dyadicToPGame_lt_iff`, `SetTheory.PGame.dyadicToPGame_equiv_iff`: shortness, numericity, and order isomorphism.
- `SetTheory.PGame.dyadicToPGameNegRelabelling`, `SetTheory.PGame.dyadicToPGame_neg_equiv`, `SetTheory.PGame.dyadicToPGame_add_equiv`, `SetTheory.PGame.dyadicToPGame_sub_equiv`: negation relabelling and additive equivalence.

**Literature-linked results**

- *theorem, exact match* — Proves that dyadicToPGame preserves and reflects order and commutes with negation, addition, and subtraction up to Conway equivalence. (6 declarations; Conway 2001)

**Sources**: Conway 2001, *On numbers and games*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*


### Canonical Integer Pre-Games

`PaperLib.SetTheory.Game.Dyadic.Int` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/Dyadic/Int.lean) · 28 public theorems · 2 definitions · 419 lines

This module constructs canonical combinatorial pre-game representatives `SetTheory.PGame.natToPGame` and `SetTheory.PGame.intToPGame` for natural numbers and integers, establishes their move APIs, shortness, numericity, exact ordinal birthdays, comparison with `Ordinal.toPGame`, order characterizations, and additive equivalence.

**Main declarations**

- `SetTheory.PGame.natToPGame`, `SetTheory.PGame.natToPGame_zero`, `SetTheory.PGame.natToPGame_one`, `SetTheory.PGame.natToPGame_succ`, `SetTheory.PGame.instIsShortNatToPGame`, `SetTheory.PGame.instIsNumericNatToPGame`, `SetTheory.PGame.birthday_natToPGame`, `SetTheory.PGame.natToPGame_equiv_toPGame`, `SetTheory.PGame.natToPGame_le_iff`, `SetTheory.PGame.natToPGame_lt_iff`, `SetTheory.PGame.natToPGame_add_equiv`: canonical natural-number pre-games.
- `SetTheory.PGame.intToPGame`, `SetTheory.PGame.intToPGame_ofNat`, `SetTheory.PGame.intToPGame_zero`, `SetTheory.PGame.intToPGame_one`, `SetTheory.PGame.intToPGame_neg`, `SetTheory.PGame.instIsShortIntToPGame`, `SetTheory.PGame.instIsNumericIntToPGame`, `SetTheory.PGame.birthday_intToPGame`, `SetTheory.PGame.intToPGame_le_iff`, `SetTheory.PGame.intToPGame_lt_iff`, `SetTheory.PGame.intToPGame_equiv_iff`, `SetTheory.PGame.intToPGame_add_equiv`: canonical integer pre-games and their ordered additive group equivalence.

**Literature-linked results**

- *theorem, exact match* — Verifies birthday(intToPGame z) = |z|, equivalence with Ordinal.toPGame on ℕ, order reflection, and additivity up to Conway equivalence. (6 declarations; Conway 2001)

**Sources**: Conway 2001, *On numbers and games*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*


### Canonical Dyadic Forms, Simplicity, and Short Surreals

`PaperLib.SetTheory.Game.Dyadic.ShortSurreal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/Dyadic/ShortSurreal.lean) · 21 public theorems · 3 definitions · 879 lines

This module completes the canonical dyadic surreal isomorphism under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Minimal-birthday simplicity, finite birthdays, and non-reversibility**: every canonical dyadic pre-game `dyadicToPGame d` minimizes `birthday` among all numeric pre-games fitting `dyadicToPGame d` (`PaperLib.SetTheory.PGame.dyadicToPGame_birthday_le_of_fits`), hence minimizes `birthday` in its Conway equivalence class (`PaperLib.SetTheory.PGame.dyadicToPGame_minimal_birthday`), has finite ordinal birthday `< ω₀` (`PaperLib.SetTheory.PGame.birthday_dyadicToPGame_lt_omega0`), and has no reversible options (`PaperLib.SetTheory.PGame.dyadicToPGame_hasNoReversibleOptions`), so `dyadicToPGame d` is canonical in McKay's sense.
2. **Dyadic cut simplicity (`PaperLib.SetTheory.PGame.dyadicToPGame_cut_equiv`)**: for any dyadic rationals `a < b`, the two-option pre-game `{dyadicToPGame a | dyadicToPGame b}` is Conway-equivalent to `dyadicToPGame d` for the unique dyadic rational `d ∈ (a, b)` minimizing `(dyadicToPGame d).birthday` (via Conway's Simplicity Theorem).
3. **Short surreal numbers are dyadic**: every short numeric pre-game is Conway-equivalent to a unique `dyadicToPGame d` (`PaperLib.SetTheory.PGame.exists_dyadic_equiv_of_isShort_isNumeric`), yielding an explicit strictly order-preserving additive group isomorphism `PaperLib.SetTheory.Surreal.ofDyadic : Dyadic →+ Surreal.{u}` onto the subgroup of short surreal numbers (`PaperLib.SetTheory.Surreal.mem_range_ofDyadic_iff_isShort`).

**Main definitions**

- `PaperLib.SetTheory.Surreal.IsShort`: predicate asserting that a surreal number admits a short numeric pre-game representative.
- `PaperLib.SetTheory.Surreal.ofDyadic`: canonical additive group homomorphism `Dyadic →+ Surreal`.
- `PaperLib.SetTheory.Surreal.ofDyadicOrderEmbedding`: bundled order embedding `Dyadic ↪o Surreal` underlying `ofDyadic`.

**Main results**

- `PaperLib.SetTheory.PGame.birthday_dyadicToPGame_lt_omega0`, `PaperLib.SetTheory.PGame.intToPGame_birthday_le_of_fits`, `PaperLib.SetTheory.PGame.dyadicToPGame_birthday_le_of_fits`, `PaperLib.SetTheory.PGame.dyadicToPGame_minimal_birthday`, `PaperLib.SetTheory.PGame.dyadicToPGame_hasNoReversibleOptions`: finite birthdays, minimal-birthday simplicity, and non-reversibility of canonical dyadic pre-games.
- `PaperLib.SetTheory.PGame.dyadicToPGame_cut_equiv`, `PaperLib.SetTheory.PGame.exists_dyadic_equiv_of_isShort_isNumeric`: interval simplicity on `(a, b)` and existence/uniqueness of canonical dyadic representatives for short numeric pre-games.
- `PaperLib.SetTheory.Surreal.mem_range_ofDyadic_iff_isShort`, `PaperLib.SetTheory.Surreal.ofDyadic_le_iff`, `PaperLib.SetTheory.Surreal.ofDyadic_lt_iff`, `PaperLib.SetTheory.Surreal.ofDyadic_half`: characterization of short surreals as the image of `Dyadic` under `ofDyadic`.

**Literature-linked results**

- *theorem, exact match* — Proves via Conway's Simplicity Theorem that dyadicToPGame d attains the minimum birthday among all numeric pre-games equivalent to it. (4 declarations; Conway 2001)
- *theorem, exact match* — Shows that every canonical dyadic pre-game dyadicToPGame d satisfies HasNoReversibleOptions. (1 declaration; Clow & McKay 2023)
- *theorem, exact match* — Shows that the range of ofDyadic : Dyadic ↪o Surreal coincides precisely with the short surreal numbers. (5 declarations; Conway 2001)

**Sources**: Conway 2001, *On numbers and games*; [Clow & McKay 2023](https://doi.org/10.48550/arxiv.2305.16516), *Ordinal Sums of Numbers*


### Impartial Games, Nim Heaps, and the Sprague–Grundy and Bouton Theorems

`PaperLib.SetTheory.Game.Impartial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/Impartial.lean) · 75 public theorems · 8 definitions · 755 lines

Flags: 1 formalization caveat

This module develops the theory of *impartial* combinatorial pre-games, transfinite Nim heaps, the bounded ordinal minimum-excluded-value (`Ordinal.mex`) Grundy function, the transfinite Sprague–Grundy theorem, and Bouton's bitwise exclusive-or theorem for finite Nim sums:

- **Impartial pre-games (`SetTheory.PGame.IsImpartial`)**: inductive typeclass predicate, subposition descent, symmetric constructor `IsImpartial.of_symm`, algebraic closure, Two-Outcome Dichotomy (`x.Equiv 0 ∨ x.Fuzzy 0`), and Characteristic-2 Involution (`(x + x).Equiv 0`, `x.Equiv y ↔ (x + y).Equiv 0`).
- **Ordinal `mex`, Nim heaps, and Sprague–Grundy & Bouton Theorems**: bounded `Ordinal.mex` on `[Small.{u} s]` sets, transfinite Nim heaps `SetTheory.PGame.nim`, recursive Grundy value `SetTheory.PGame.grundy`, Conway classification of Nim heaps, `x.Equiv (nim x.grundy)` for all impartial `x`, and Bouton's XOR formula `(nim a + nim b).grundy = (a ^^^ b : ℕ)`.

**Main declarations**

- `SetTheory.PGame.IsImpartial`, `SetTheory.PGame.isImpartial_iff`, `SetTheory.PGame.IsImpartial.of_symm`, `SetTheory.PGame.IsImpartial.equiv_zero_or_fuzzy_zero`, `SetTheory.PGame.IsImpartial.add_self_equiv_zero`, `SetTheory.PGame.IsImpartial.equiv_iff_add_equiv_zero`: impartial pre-games, dichotomy, and involution laws.
- `Ordinal.mex`, `Ordinal.mex_eq_iff`, `SetTheory.PGame.nim`, `SetTheory.PGame.grundy`, `SetTheory.PGame.nim_equiv_iff`, `SetTheory.PGame.nim_fuzzy_iff`: ordinal `mex`, Nim heaps, Grundy value, and Nim classification.
- `SetTheory.PGame.IsImpartial.equiv_nim_grundy`, `SetTheory.PGame.IsImpartial.existsUnique_equiv_nim`, `SetTheory.PGame.grundy_le_birthday`, `SetTheory.PGame.grundy_nim_add_nim`, `SetTheory.PGame.nim_add_nim_equiv`, `SetTheory.PGame.IsImpartial.grundy_add_of_natCast`, `SetTheory.PGame.IsImpartial.exists_nat_grundy_add_of_isShort`: Sprague–Grundy and Bouton theorems.

**Literature-linked results**

- *theorem, broader than source* — Proves that every (possibly transfinite) impartial pre-game x is Conway-equivalent to the unique Nim heap *grundy(x), generalizing Sprague's 1935 finite theorem. (5 declarations; Sprague 1935)
- *theorem, exact match* — Proves that the disjunctive sum of finite Nim heaps *a + *b is equivalent to *(a ⊕ b) via bitwise exclusive-or. (4 declarations; Bouton 1901)

**Sources**: Conway 2001, *On numbers and games*; [Sprague 1935](https://openalex.org/W2508891437), *Über mathematische Kampfspiele*; [Bouton 1901](https://doi.org/10.2307/1967631), *Nim, A Game with a Complete Mathematical Theory*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*


### Dyadic Powers, Star Translation, and Conway Infinitesimals

`PaperLib.SetTheory.Game.Infinitesimal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/Infinitesimal.lean) · 116 public theorems · 14 definitions · 1,397 lines

This module develops finite-option quotient presentations, unit dyadic powers, Norton–Conway star translation on surreal numbers, and Conway's partisan infinitesimals `up` (`↑`) and `down` (`↓`) inside the partially ordered abelian group `SetTheory.Game`:

1. **Integer and natural casts on `SetTheory.Game` and `SetTheory.Surreal`**: canonical `AddCommGroupWithOne` instances extending the group and unit structures on `Game` and `Surreal` without diamonds, ordinal successor equivalence `Ordinal.toPGame_natCast_succ_equiv`, cast compatibility across `Ordinal.toGame`, `Ordinal.toSurreal`, and `Surreal.toGame`, and strict order-embedding and injectivity characterizations for `ℕ` and `ℤ` casts in `Game`.
2. **Quotient Nim heaps (`SetTheory.Game.nim`)**: quotient projection of transfinite Nim heaps `PGame.nim`, evaluations at `0` and `1`, characteristic-`2` self-inverse laws, injectivity and mutual incomparability of distinct Nim heaps, and Bouton's finite XOR addition law in `Game`.
3. **Finite-option quotient constructor (`SetTheory.Game.ofLists`)**: canonical quotient constructor `{L | R}` from finite lists of Left and Right option games, pre-game projection criterion `Game.mk_eq_ofLists`, membership extensionality, negation, recursive comparison `Game.ofLists_le_ofLists_iff`, Gift-Horse and dominated-option reductions directly in `Game`, and standard finite evaluations.
4. **Unit dyadic powers and Norton–Conway star translation**: inductive dyadic powers `PGame.powHalf` (`2⁻ⁿ`), shortness and numericity instances, antitone order characterizations, exact halving `powHalf (n + 1) + powHalf (n + 1) = powHalf n`, simplicity evaluations, strict dominance `star < z` for positive numeric games, and the star-translation identities `{s | s} = s + *` and `{s + * | s + *} = s` for all `s : Surreal`.
5. **Conway infinitesimals and Siegel's multiplicity identities**: pre-game and quotient constructions of `up` (`↑ = {0 | *}`), `down` (`↓ = {* | 0}`), and iterated star-cut families `upSum` and `downSum`, strict monotonicity, fuzziness with `star`, all-small infinitesimal bounds `k • up < powHalf r` and `k • up + star < powHalf r`, and Siegel's multiplicity identities for `{0 | n • up}`, `{0 | n • up + star}`, `{n • down | 0}`, and `{n • down + star | 0}` together with sharpness at `n = 0`.

**Main declarations**

- `SetTheory.Game.instAddCommGroupWithOne`, `SetTheory.Surreal.instAddCommGroupWithOne`, `Ordinal.toPGame_natCast_succ_equiv`, `Ordinal.toGame_natCast`, `Ordinal.toSurreal_natCast`, `SetTheory.Surreal.toGame_intCast`, `SetTheory.Game.intCast_le_intCast_iff`, `SetTheory.Game.intCast_lt_intCast_iff`: `ℕ` and `ℤ` casts and order embeddings on `Game` and `Surreal`.
- `SetTheory.Game.nim`, `SetTheory.Game.nim_add_self`, `SetTheory.Game.nim_inj`, `SetTheory.Game.not_nim_le_nim_of_ne`, `SetTheory.Game.nim_add_nim_natCast`: quotient Nim heaps and Bouton's XOR sum formula in `Game`.
- `SetTheory.Game.ofLists`, `SetTheory.Game.mk_eq_ofLists`, `SetTheory.Game.ofLists_congr`, `SetTheory.Game.neg_ofLists`, `SetTheory.Game.ofLists_le_ofLists_iff`, `SetTheory.Game.ofLists_cons_left_eq_iff`, `SetTheory.Game.ofLists_cons_right_eq_iff`, `SetTheory.Game.ofLists_cons_left_of_le`, `SetTheory.Game.ofLists_cons_right_of_le`: finite-option quotient presentations and Gift-Horse / dominated-option reductions.
- `SetTheory.PGame.powHalf`, `SetTheory.Surreal.powHalf`, `SetTheory.Game.powHalf`, `SetTheory.Game.powHalf_lt_powHalf_iff`, `SetTheory.Game.powHalf_succ_add_powHalf_succ`, `SetTheory.PGame.IsNumeric.star_lt_of_pos`, `SetTheory.Surreal.ofLists_toGame_toGame`, `SetTheory.Surreal.ofLists_toGame_add_star`: unit dyadic powers and Norton–Conway star translation.
- `SetTheory.PGame.up`, `SetTheory.PGame.down`, `SetTheory.PGame.upSum`, `SetTheory.PGame.downSum`, `SetTheory.Game.up`, `SetTheory.Game.down`, `SetTheory.Game.upSum`, `SetTheory.Game.downSum`, `SetTheory.Game.nsmul_up_lt_powHalf`, `SetTheory.Game.ofLists_zero_nsmul_up`, `SetTheory.Game.ofLists_zero_nsmul_up_add_star`, `SetTheory.Game.ofLists_nsmul_down_zero`, `SetTheory.Game.ofLists_nsmul_down_add_star_zero`: Conway infinitesimals and Siegel's multiplicity identities.

**Literature-linked results**

- *theorem, exact match* — Descends Nim heaps to SetTheory.Game and proves *a + *b = *(a ⊕ b) for finite natural numbers a, b. (4 declarations; Bouton 1901)
- *theorem, exact match* — Proves 0 &lt; ↑ and that k·↑ &lt; 2^(-r) and k·↑ + * &lt; 2^(-r) for all k, r : ℕ. (4 declarations; Conway 2001)
- *theorem, exact match* — Establishes standard canonical option identities expressing {0 | k·↑ + *}, {0 | k·↑}, and their negatives in terms of multiples of ↑ and ↓. (4 declarations; Siegel 2013)

**Sources**: Conway 2001, *On numbers and games*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Bouton 1901](https://doi.org/10.2307/1967631), *Nim, A Game with a Complete Mathematical Theory*


### Misère Outcome Classes, Recursive Win Predicates, and Universe Congruence on Pre-Games

`PaperLib.SetTheory.Game.Misere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/Misere.lean) · 124 public theorems · 11 definitions · 905 lines

This module develops combinatorial game theory under *misère play* (where a player with no legal move on their turn wins) on `SetTheory.PGame.{u}`:

1. **Misère outcome classes (`SetTheory.PGame.MisereOutcome`)**: four-element outcome poset `L, R, N, P` with role-swapping involution `swap`, Left-win predicates `leftWinsL` and `leftWinsR`, `PartialOrder` and `BoundedOrder` (`R < N < L`, `R < P < L`, `N ‖ P`), and order-reversing `swap_le_swap_iff`.
2. **Recursive misère win predicates and outcome classification**: `MisereWinsLeftFirst`, `MisereWinsRightFirst`, `misereOutcome`, negation duality, `Relabelling` invariance, `misereOutcome_le_iff`, and evaluations on `0`, `1`, `-1`, and `star`.
3. **Misère universes and congruence**: `IsMisereUniverse`, `MisereLEOn`, `MisereEquivOn`, negation and addition congruence, zero-relabelling witnesses in nonempty universes, option-replacement congruence `MisereEquivOn.mk_congr`, and separation witnesses.

**Main declarations**

- `SetTheory.PGame.MisereOutcome`, `SetTheory.PGame.MisereOutcome.swap`, `SetTheory.PGame.MisereOutcome.leftWinsL`, `SetTheory.PGame.MisereOutcome.leftWinsR`, `SetTheory.PGame.MisereOutcome.instPartialOrder`, `SetTheory.PGame.MisereOutcome.instBoundedOrder`, `SetTheory.PGame.MisereOutcome.swap_le_swap_iff`.
- `SetTheory.PGame.MisereWinsLeftFirst`, `SetTheory.PGame.MisereWinsRightFirst`, `SetTheory.PGame.misereWinsLeftFirst_iff`, `SetTheory.PGame.misereWinsRightFirst_iff`, `SetTheory.PGame.misereWinsLeftFirst_neg_iff`, `SetTheory.PGame.misereWinsRightFirst_neg_iff`, `SetTheory.PGame.Relabelling.misereWinsLeftFirst_iff`, `SetTheory.PGame.Relabelling.misereWinsRightFirst_iff`, `SetTheory.PGame.misereOutcome`, `SetTheory.PGame.misereOutcome_le_iff`, `SetTheory.PGame.misereOutcome_neg`, `SetTheory.PGame.Relabelling.misereOutcome_eq`.
- `SetTheory.PGame.IsMisereUniverse`, `SetTheory.PGame.isMisereUniverse_univ`, `SetTheory.PGame.exists_relabelling_zero_of_option_closed`, `SetTheory.PGame.IsMisereUniverse.exists_relabelling_zero`, `SetTheory.PGame.MisereLEOn`, `SetTheory.PGame.MisereEquivOn`, `SetTheory.PGame.MisereLEOn.misereOutcome_le_of_option_closed`, `SetTheory.PGame.MisereEquivOn.misereOutcome_eq_of_option_closed`, `SetTheory.PGame.MisereEquivOn.neg`, `SetTheory.PGame.MisereEquivOn.add_left`, `SetTheory.PGame.MisereEquivOn.add_right`, `SetTheory.PGame.MisereEquivOn.add`, `SetTheory.PGame.MisereLEOn.mk_congr`, `SetTheory.PGame.MisereEquivOn.mk_congr`.

**Literature-linked results**

- *theorem, exact match* — Proves monotonicity and additive/negation congruence of MisereLEOn/MisereEquivOn, and verifies Conway's classic separation * + * ≢ 0 modulo the full misère universe. (6 declarations; Siegel 2013)

**Sources**: [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Plambeck 2005](https://doi.org/10.48550/arxiv.math/0501315), *Taming the wild in impartial combinatorial games*; [Larsson, Nowakowski & Santos 2016](https://doi.org/10.48550/arxiv.1606.01975), *Absolute Combinatorial Game Theory*


### $\mathcal{U}$-Expansions and Additive Congruence in Misère Game Theory

`PaperLib.SetTheory.Game.MisereExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/MisereExpansion.lean) · 27 public theorems · 7 definitions · 576 lines

This module formalizes A. N. Siegel's theory of $\mathcal{U}$-expansions ($\hat{\mathcal{U}}$) and local reduction predicates for augmented short game forms (`SetTheory.AugGame`) modulo a misère universe `SetTheory.MisereUniverse`:

1. **Local reduction predicates (`IsLeftReversible`, `IsRightReversible`, `IsLeftDominated`, `IsRightDominated`, `HasUnnecessaryLeftTomb`, `HasUnnecessaryRightTomb`)**: $\mathcal{U}$-reversibility, $\mathcal{U}$-domination, and unnecessary Left/Right tombstones, together with conjugation symmetries and tombstone/option independence of Left/Right $\mathcal{U}$-strength (`isLeftStrong_mk_iff`, `isRightStrong_mk_iff`).
2. **$\mathcal{U}$-expansions (`AugGame.HasExpansion`, $\hat{\mathcal{U}}$)**: augmented forms whose subpositions are $\equiv_{\mathcal{U}}$-equivalent to elements of $\mathcal{U}$ and whose end-like subpositions admit plain end bounds in $\mathcal{U}$. Includes closure under conjugation and addition (`HasExpansion.conj`, `HasExpansion.add`), pomonoid monotonicity (`hasExpansion_add_le_add`), and additive congruence (`hasExpansion_add_congr`, Siegel [2024, Theorem 5.23]).

**Main declarations**

- `SetTheory.AugGame.IsLeftReversible`, `SetTheory.AugGame.IsRightReversible`: $\mathcal{U}$-reversibility.
- `SetTheory.AugGame.IsLeftDominated`, `SetTheory.AugGame.IsRightDominated`: $\mathcal{U}$-domination.
- `SetTheory.AugGame.HasUnnecessaryLeftTomb`, `SetTheory.AugGame.HasUnnecessaryRightTomb`: redundancy of Left and Right tombstones.
- `SetTheory.AugGame.HasExpansion`, `SetTheory.AugGame.HasExpansion.add`: membership and additive closure of $\hat{\mathcal{U}}$.
- `SetTheory.AugGame.hasExpansion_add_le_add`, `SetTheory.AugGame.hasExpansion_add_congr`: pomonoid monotonicity and additive congruence on $\hat{\mathcal{U}}$.

**Literature-linked results**

- *theorem, exact match* — Proves closure of Û under conjugation and addition, and Siegel's additive congruence theorem on Û (cited in source as Siegel [2024, Theorem 5.23] referring to arXiv:2312.16259). (4 declarations; Siegel 2025)

**Sources**: [Siegel 2025](https://doi.org/10.1017/9781009565486.008), *On the general dead-ending universe of partizan games*; [Larsson, Milley, Nowakowski et al. 2025](https://doi.org/10.1017/9781009565486.010), *Reversibility, canonical form, and invertibility in dead-ending misère play*


### Augmented Combinatorial Pre-Games and Misère Outcomes

`PaperLib.SetTheory.Game.MisereForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/MisereForm.lean) · 93 public theorems · 37 definitions · 1,412 lines

This module formalizes Siegel's augmented combinatorial game forms `SetTheory.AugGame`, the canonical quotient of hereditarily finite two-player game trees adorned with Left and Right tombstone flags under structural form isomorphism, together with misère outcome algebra and the bridge to plain short pre-games in `SetTheory.PGame`:

1. **Extensional augmented game forms (`SetTheory.AugGame`)**: quotient of raw finite augmented trees `RawAugGame` by recursive set-of-options and tombstone isomorphism, equipped with the constructor `AugGame.mk (L R : Finset AugGame) (tL tR : Bool)`, projections `leftOpts`, `rightOpts`, `hasLeftTomb`, `hasRightTomb`, extensionality `@[ext]`, `DecidableEq`, `Countable`, and well-founded induction along `formalBirthday : AugGame → ℕ`.
2. **Disjunctive sum and role-swapping conjugation**: commutative monoid addition `AddCommMonoid` on `AugGame` with Siegel's tombstone propagation rules, end-likeness predicates `IsLeftEnd`, `IsRightEnd`, `IsLeftEndLike`, `IsRightEndLike`, and involutive conjugation `AugGame.conj` (`G + H` and `conj G` satisfying `(G + H).IsLeftEndLike ↔ G.IsLeftEndLike ∧ H.IsLeftEndLike` and `conj (G + H) = conj G + conj H`).
3. **Misère outcomes (`SetTheory.MisereOutcome`)**: four-element outcome poset `{L, N, P, R}` (`R < N < L`, `R < P < L`, `N` and `P` incomparable), recursive Left-first and Right-first misère win predicates `winsLeft` / `winsRight`, outcome maps `outcomeL`, `outcomeR`, and `outcome`, and conjugation symmetry.
4. **Plain short games and `SetTheory.PGame` bridge**: predicate `AugGame.IsPlain` characterizing tombstone-free forms, translations `AugGame.toPGame : AugGame → SetTheory.PGame.{u}` and `SetTheory.PGame.toAugGame (x : PGame.{u}) [IsShort x] : AugGame`, with `PGame.IsShort` and `AugGame.IsPlain` preservation.

**Main declarations**

- `SetTheory.AugGame`, `SetTheory.AugGame.mk`, `SetTheory.AugGame.leftOpts`, `SetTheory.AugGame.rightOpts`, `SetTheory.AugGame.hasLeftTomb`, `SetTheory.AugGame.hasRightTomb`, `SetTheory.AugGame.ext`, `SetTheory.AugGame.formalBirthday`, `SetTheory.AugGame.inductionOn`: extensional augmented forms and formal birthday recursion.
- `SetTheory.AugGame.IsLeftEnd`, `SetTheory.AugGame.IsRightEnd`, `SetTheory.AugGame.IsLeftEndLike`, `SetTheory.AugGame.IsRightEndLike`, `SetTheory.AugGame.instAddCommMonoid`, `SetTheory.AugGame.conj`, `SetTheory.AugGame.star`: end-likeness, disjunctive sum, conjugation, and fundamental forms.
- `SetTheory.MisereOutcome`, `SetTheory.AugGame.winsLeft`, `SetTheory.AugGame.winsRight`, `SetTheory.AugGame.outcomeL`, `SetTheory.AugGame.outcomeR`, `SetTheory.AugGame.outcome`: misère outcomes and recursive play evaluation.
- `SetTheory.AugGame.IsPlain`, `SetTheory.AugGame.toPGame`, `SetTheory.PGame.toAugGame`: identification of tombstone-free augmented forms with short `SetTheory.PGame` trees.

**Sources**: [Siegel 2025](https://doi.org/10.1017/9781009565486.008), *On the general dead-ending universe of partizan games*; [Siegel 2007](https://doi.org/10.48550/arxiv.math/0703565), *Misère canonical forms of partizan games*


### $\mathcal{U}$-Simplest Forms in Misère Game Theory

`PaperLib.SetTheory.Game.MisereSimplest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/MisereSimplest.lean) · 20 public theorems · 4 definitions · 1,119 lines

This module formalizes A. N. Siegel's canonical-form theory of $\mathcal{U}$-simplest forms for augmented short game forms (`SetTheory.AugGame`) modulo a misère universe `SetTheory.MisereUniverse`, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **$\mathcal{U}$-simplest forms (`SetTheory.AugGame.IsSimplestForm`)**: augmented forms with no $\mathcal{U}$-reversible options, no $\mathcal{U}$-dominated options, no unnecessary Left or Right tombstones, and all ordinary options recursively in $\mathcal{U}$-simplest form.
2. **Uniqueness (`SetTheory.AugGame.IsSimplestForm.eq_of_misereEquiv`)**: any two $\mathcal{U}$-simplest forms that are equivalent modulo $\mathcal{U}$ are equal as augmented forms.
3. **Constructive existence (`SetTheory.AugGame.exists_isSimplestForm`, `SetTheory.AugGame.simplestForm`)**: every augmented form admits a unique $\mathcal{U}$-simplest form `simplestForm U G ≡[U] G` of formal birthday at most `G.formalBirthday`, commuting with conjugation (`simplestForm_conj`) and preserving membership in $\hat{\mathcal{U}}$ (`simplestForm_hasExpansion_of_hasExpansion`, `simplestForm_hasExpansion`).

**Main definitions**

- `SetTheory.AugGame.IsSimplestForm`: $\mathcal{U}$-simplest form predicate on `AugGame`.
- `SetTheory.AugGame.simplestForm`: canonical $\mathcal{U}$-simplest form representative of an augmented game form.

**Main results**

- `SetTheory.AugGame.IsSimplestForm.eq_of_misereEquiv`: uniqueness of $\mathcal{U}$-simplest forms up to `MisereEquiv U`.
- `SetTheory.AugGame.exists_isSimplestForm`: existence of a $\mathcal{U}$-simplest form equivalent modulo `U`, with non-increasing formal birthday and $\hat{\mathcal{U}}$-preservation.
- `SetTheory.AugGame.simplestForm_eq_iff`: characterization of `MisereEquiv U` via equality of $\mathcal{U}$-simplest forms.
- `SetTheory.AugGame.simplestForm_conj`: commutation of `simplestForm` with conjugation.
- `SetTheory.AugGame.simplestForm_hasExpansion_of_hasExpansion`, `SetTheory.AugGame.simplestForm_hasExpansion`: $\hat{\mathcal{U}}$ membership of simplest forms.

**Literature-linked results**

- *theorem, exact match* — Proves that every augmented game form admits a unique U-simplest form modulo U, with non-increasing formal birthday, preservation of Û, and commutation with conjugation. (9 declarations; Siegel 2025)

**Sources**: [Siegel 2025](https://doi.org/10.1017/9781009565486.008), *On the general dead-ending universe of partizan games*; [Siegel 2007](https://doi.org/10.48550/arxiv.math/0703565), *Misère canonical forms of partizan games*


### Misère Universes, Modulo-$\mathcal{A}$ Equivalence, and Siegel's Comparison Theorem

`PaperLib.SetTheory.Game.MisereUniverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/MisereUniverse.lean) · 60 public theorems · 20 definitions · 1,226 lines

This module formalizes A. N. Siegel's ambient universe framework for misère combinatorial game theory, the modulo-$\mathcal{A}$ outcome preorder and equivalence relation on `SetTheory.AugGame`, the structural conditions of Left/Right maintenance and Left/Right strength, and Siegel's Comparison Theorem characterizing $G \ge_{\mathcal{U}} H$ over any misère universe $\mathcal{U}$:

1. **Misère universes (`SetTheory.MisereUniverse`)**: nonempty sets of plain short forms (`AugGame.IsPlain`) closed under disjunctive sum `+`, role-swapping conjugation `AugGame.conj`, taking Left/Right options, and dicotic game formation `AugGame.mk L R false false` for nonempty finite `L, R ⊆ U`. Includes canonical universes `MisereUniverse.full` ($\mathcal{M}$), `MisereUniverse.dicot` ($\mathcal{D}$), and `MisereUniverse.deadEnding` ($\mathcal{E}$), together with general `Set AugGame` closure predicates.
2. **Modulo-$\mathcal{A}$ preorder and equivalence (`SetTheory.AugGame.MisereLE`, `MisereEquiv`)**: $G \ge_{\mathcal{A}} H$ iff $o(G + X) \ge o(H + X)$ for every $X \in \mathcal{A}$, forming an additive preorder compatible with conjugation and outcome comparison.
3. **Maintenance and Left/Right strength (`IsLeftMaintained`, `IsRightMaintained`, `IsLeftStrong`, `IsRightStrong`)**: the local structural conditions comparing options and characterizing behavior on end-like games.
4. **Siegel's Comparison Theorem (`AugGame.misereLE_of_maintained_and_strong`, `AugGame.maintained_and_strong_of_misereLE`, `AugGame.misereLE_iff`)**: sufficiency of maintenance and end-like strength provisos over any hereditary $\mathcal{A} \subseteq \mathcal{M}_{\mathrm{aug}}$, and full equivalence over any misère universe $\mathcal{U}$ via dicotic Left- and Right-killer sequences and outcome separators.

**Main declarations**

- `SetTheory.MisereUniverse`, `SetTheory.MisereUniverse.full`, `SetTheory.MisereUniverse.dicot`, `SetTheory.MisereUniverse.deadEnding`: misère universes and standard subuniverses.
- `SetTheory.AugGame.MisereLE`, `SetTheory.AugGame.MisereEquiv`: modulo-$\mathcal{A}$ preorder and equivalence.
- `SetTheory.AugGame.IsLeftMaintained`, `SetTheory.AugGame.IsRightMaintained`, `SetTheory.AugGame.IsLeftStrong`, `SetTheory.AugGame.IsRightStrong`: maintenance and Left/Right strength predicates.
- `SetTheory.AugGame.misereLE_of_maintained_and_strong`, `SetTheory.AugGame.maintained_and_strong_of_misereLE`, `SetTheory.AugGame.misereLE_iff`: Siegel's Comparison Theorem.

**Literature-linked results**

- *theorem, exact match* — Proves via dicotic killer/separator games that G ≥_U H holds iff (G, H) satisfies Left/Right maintenance and Left/Right U-strength. (7 declarations; Siegel 2025)

**Sources**: [Siegel 2025](https://doi.org/10.1017/9781009565486.008), *On the general dead-ending universe of partizan games*; [Larsson, Milley, Nowakowski et al. 2022](https://doi.org/10.1515/9783110755411-016), *Recursive comparison tests for dicot and dead-ending games under misère play*; [Davies & Yadav 2025](https://doi.org/10.37236/13504), *Invertibility in the Misère Multiverse*


### Gonshor Sign-Expansions of Omega-Powers and Ordered Exponential Fields

`PaperLib.SetTheory.Game.OmegaSignExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/OmegaSignExpansion.lean) · 38 public theorems · 6 definitions · 670 lines

This module computes the Gonshor sign-expansions of Conway `ω`-powers `ω^(-o)` and `ω^o` for arbitrary ordinals `o` (`SetTheory.SignSeq.plusMinusSeq`, `SetTheory.SignSeq.negOmegaSeq` of length `1 + ω₀ * o`, `SetTheory.SignSeq.epsSeq` of length `1 + ω₀^o`, and `Ordinal.toSurreal_toSignSeq_omega0_opow`), defines the typeclass `SetTheory.OrderedExpField` of linearly ordered exponential-logarithmic fields together with its `@[simp, grind =]` API, and provides both an unconditional `0`-axiom positive witness on the reals (`instOrderedExpFieldReal`) and an unconditional `0`-axiom negative sharpness witness proving no ordered exponential structure exists on the rationals (`isEmpty_orderedExpField_rat`) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Public declarations** (extracted from source; the module docstring lists none)

`plusMinusSeq`, `len_plusMinusSeq`, `at_plusMinusSeq_zero`, `at_plusMinusSeq_one_add`, `at_plusMinusSeq_of_le`, `toSurreal_plusMinusSeq`, `epsSeq`, `len_epsSeq`, `at_epsSeq_zero`, `at_epsSeq_one_add`, `at_epsSeq_of_le`, `toSurreal_epsSeq_zero`, `toSurreal_epsSeq_zero_ne`, `toSurreal_epsSeq_one`, `toSurreal_epsSeq_one_add`, `toSurreal_epsSeq_of_pos`, `negOmegaSeq`, `len_negOmegaSeq`, `at_negOmegaSeq_zero`, `at_negOmegaSeq_one_add`, `at_negOmegaSeq_of_le`, `toSurreal_negOmegaSeq`, `toSurreal_toSignSeq_omega0_opow`, `OrderedExpField`, `exp_pos`, `exp_ne_zero`, `exp_neg`, `exp_sub`, `exp_nsmul`, `exp_natCast_mul`, `exp_lt_exp_iff`, `exp_le_exp_iff`, `exp_inj`, `log_one`, `log_mul`, `log_inv`, `log_div`, `log_strictMonoOn`, `log_lt_log_iff`, `log_le_log_iff` …

**Literature-linked results**

- *theorem, exact match* — Evaluates the surreal numbers realized by plusMinusSeq, epsSeq, and negOmegaSeq, identifying negOmegaSeq o with ω^(-o) and computing the sign-expansion of ω₀^o. (4 declarations; Gonshor 1986)

**Sources**: [Gonshor 1986](https://doi.org/10.1017/cbo9780511629143), *An Introduction to the Theory of Surreal Numbers*; [van den Dries & Ehrlich 2001](https://doi.org/10.4064/fm167-2-3), *Fields of surreal numbers and exponentiation*


### Ordinal Sums of Pre-Games, Equivalence Modulo Domination, and McKay's Theorem

`PaperLib.SetTheory.Game.OrdinalSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/OrdinalSum.lean) · 108 public theorems · 20 definitions · 1,334 lines

This module develops Conway's ordinal sum operation on combinatorial pre-games, proves the Colon Principle and closure of shortness and numericity, lifts ordinal sums to `SetTheory.Game` and `SetTheory.Surreal`, and develops equivalence modulo domination (`EquivModDom`), Clow's congruence theorem, and McKay's canonical-base theorem:

1. **Ordinal sums and iterated list ordinal sums**: recursive definition `SetTheory.PGame.ordinalSum` on the subordinate pre-game together with disjoint-union move equivalences and the finite list fold `SetTheory.PGame.listOrdinalSum`.
2. **Structural relabellings**: canonical `Relabelling`s for right/left `0` identities, associativity, negation distributivity, and congruence, plus Conway-equivalence corollaries.
3. **Colon Principle and Strict Colon Principle**: preservation and reflection of `≤`, `LF`, `<`, `Equiv`, and `Fuzzy` in the subordinate argument of `ordinalSum`.
4. **Closure under `IsShort` and `IsNumeric` and quotient lifts**: exact `iff` closure characterizations for `IsShort` and `IsNumeric` under `ordinalSum` and `listOrdinalSum`, and order embeddings `Game.ordinalSumOrderEmbedding` and `Surreal.ordinalSumOrderEmbedding`.
5. **Equivalence modulo domination, Clow's theorem, and McKay's theorem**: `EquivModDom` defined via second-player winning responses in the opposite summand of `g + -h`, option-domination characterization `equivModDom_iff`, dominated-option elimination, Clow's congruence theorem in both arguments of `ordinalSum`, non-reversible options `HasNoReversibleOptions`, McKay's theorem, and concrete separation witnesses between `Equiv` and `EquivModDom`.

**Main declarations**

- `SetTheory.PGame.ordinalSum`, `SetTheory.PGame.toLeftMovesOrdinalSum`, `SetTheory.PGame.toRightMovesOrdinalSum`, `SetTheory.PGame.listOrdinalSum`: ordinal sum of pre-games, move-index equivalences, and iterated list ordinal sum.
- `SetTheory.PGame.Relabelling.ordinalSumZero`, `SetTheory.PGame.Relabelling.zeroOrdinalSum`, `SetTheory.PGame.Relabelling.ordinalSumAssoc`, `SetTheory.PGame.neg_ordinalSum`, `SetTheory.PGame.Relabelling.negOrdinalSum`, `SetTheory.PGame.Relabelling.ordinalSumCongr`: structural relabellings and exact negation distributivity for `ordinalSum`.
- `SetTheory.PGame.ordinalSum_le_ordinalSum_right`, `SetTheory.PGame.ordinalSum_lf_ordinalSum_right`, `SetTheory.PGame.ordinalSum_lt_ordinalSum_right`, `SetTheory.PGame.Equiv.ordinalSum_right`, `SetTheory.PGame.ordinalSum_le_ordinalSum_iff_right`, `SetTheory.PGame.ordinalSum_lt_ordinalSum_iff_right`, `SetTheory.PGame.ordinalSum_equiv_ordinalSum_iff_right`: Colon Principle, Strict Colon Principle, and right-argument order reflection.
- `SetTheory.PGame.instIsShortOrdinalSum`, `SetTheory.PGame.instIsNumericOrdinalSum`, `SetTheory.PGame.isShort_listOrdinalSum`, `SetTheory.PGame.isNumeric_listOrdinalSum`, `SetTheory.Game.ordinalSum`, `SetTheory.Game.ordinalSumOrderEmbedding`, `SetTheory.Surreal.ordinalSum`, `SetTheory.Surreal.ordinalSumOrderEmbedding`: closure of shortness and numericity and descended quotient order embeddings.
- `SetTheory.PGame.EquivModDom`, `SetTheory.PGame.equivModDom_iff`, `SetTheory.PGame.equivModDomSetoid`, `SetTheory.PGame.EquivModDom.equiv`, `SetTheory.PGame.EquivModDom.neg`, `SetTheory.PGame.EquivModDom.add_congr`, `SetTheory.PGame.insertLeft_equivModDom_of_le_moveLeft`, `SetTheory.PGame.insertRight_equivModDom_of_moveRight_le`, `SetTheory.PGame.subtype_equivModDom`, `SetTheory.PGame.EquivModDom.ordinalSum_left`, `SetTheory.PGame.EquivModDom.ordinalSum_right`, `SetTheory.PGame.HasReversibleLeft`, `SetTheory.PGame.HasReversibleRight`, `SetTheory.PGame.HasNoReversibleOptions`, `SetTheory.PGame.equivModDom_of_hasNoReversibleOptions`, `SetTheory.PGame.ordinalSum_equiv_of_hasNoReversibleOptions`: equivalence modulo domination, Clow's theorem, and McKay's theorem.

**Literature-linked results**

- *theorem, exact match* — Proves that h₁ ≤ h₂ ⇔ g : h₁ ≤ g : h₂ (and strict/equivalence/fuzzy variants) in the subordinate argument of ordinal sum. (7 declarations; Conway 2001)
- *theorem, exact match* — Proves that equivalence modulo domination is a congruence in both the base and subordinate arguments of ordinal sum. (4 declarations; Clow & McKay 2023)
- *theorem, exact match* — Shows that Conway-equivalent pre-games having no reversible options are equivalent modulo domination and therefore induce equivalent ordinal sums. (5 declarations; McKay 2016)

**Sources**: Conway 2001, *On numbers and games*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Clow & McKay 2023](https://doi.org/10.48550/arxiv.2305.16516), *Ordinal Sums of Numbers*; [McKay 2016](https://openalex.org/W2511772612), *FORMS AND VALUES OF NUMBER-LIKE AND NIMBER-LIKE GAMES*


### Combinatorial Pre-Games and Conway's Recursive Order

`PaperLib.SetTheory.Game.PGame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/PGame.lean) · 146 public theorems · 30 definitions · 976 lines

This module develops the foundational type of combinatorial two-player pre-games (`SetTheory.PGame`) and Conway's recursive comparison theory without quotienting by game equivalence:

1. **Pre-game tree, move projections, options, and well-foundedness**: inductive tree carrier `PGame.{u} : Type (u + 1)`, move projections `LeftMoves`, `RightMoves`, `moveLeft`, `moveRight`, immediate options `IsOption`, and transitive subpositions `Subsequent` (`WellFoundedRelation`), together with irreflexivity and acyclicity.
2. **Constants, involutive negation, and structural relabellings**: canonical pre-games `0`, `1`, and `star` (`* = {0 | 0}`), `Nontrivial PGame.{u}`, recursive role-swapping negation `InvolutiveNeg PGame.{u}`, move-index equivalences `toLeftMovesNeg` and `toRightMovesNeg`, and structural move-bijection equivalences `Relabelling`.
3. **Conway's recursive preorder, less-or-fuzzy relation, equivalence, and fuzziness**: kernel structural recursion defining `x ≤ y` and `LF x y` (`¬ y ≤ x`), option characterizations `le_iff_forall_lf` and `lf_iff_exists_le`, `Preorder PGame`, order-reversing negation, game equivalence `Equiv` (`PGame.setoid`), confused incomparability `Fuzzy`, and `Relabelling.equiv`.
4. **Conway's four outcome classes and concrete witnesses**: zero-comparison criteria, the four-way comparison partition `lt_or_equiv_or_gt_or_fuzzy`, the four-outcome partition around `0` (`zero_lt_or_lt_zero_or_equiv_zero_or_fuzzy_zero`) with pairwise mutual exclusion, and concrete order and fuzziness witnesses on `0`, `1`, `-1`, and `star`.
5. **Conway's gift-horse theorem and dominated-option elimination**: option insertion operations `insertLeft` and `insertRight`, full bidirectional `iff` characterizations `insertLeft_le_iff`, `insertLeft_equiv_iff`, `le_insertRight_iff`, and `insertRight_equiv_iff`, and Conway equivalence under adjoining `LF`-bounded or dominated options.

**Main declarations**

- `SetTheory.PGame`, `SetTheory.PGame.LeftMoves`, `SetTheory.PGame.RightMoves`, `SetTheory.PGame.moveLeft`, `SetTheory.PGame.moveRight`: pre-game carrier and move projections.
- `SetTheory.PGame.IsOption`, `SetTheory.PGame.Subsequent`, `SetTheory.PGame.isOption_wf`, `SetTheory.PGame.subsequent_wf`: immediate and transitive options and well-foundedness.
- `SetTheory.PGame.star`, `SetTheory.PGame.neg`, `SetTheory.PGame.toLeftMovesNeg`, `SetTheory.PGame.toRightMovesNeg`, `SetTheory.PGame.Relabelling`: constants, negation, and structural relabellings.
- `SetTheory.PGame.LF`, `SetTheory.PGame.le_iff_forall_lf`, `SetTheory.PGame.lf_iff_exists_le`, `SetTheory.PGame.Equiv`, `SetTheory.PGame.setoid`, `SetTheory.PGame.Fuzzy`, `SetTheory.PGame.Relabelling.equiv`: Conway's recursive preorder, equivalence, and fuzziness.
- `SetTheory.PGame.lt_or_equiv_or_gt_or_fuzzy`, `SetTheory.PGame.zero_lt_or_lt_zero_or_equiv_zero_or_fuzzy_zero`, `SetTheory.PGame.fuzzy_star_zero`, `SetTheory.PGame.exists_fuzzy_zero`, `SetTheory.PGame.exists_not_fuzzy_zero`: four-outcome partition and non-vacuity witnesses.
- `SetTheory.PGame.insertLeft`, `SetTheory.PGame.insertRight`, `SetTheory.PGame.insertLeft_equiv_iff`, `SetTheory.PGame.insertLeft_equiv_of_lf`, `SetTheory.PGame.insertLeft_equiv_of_le_moveLeft`, `SetTheory.PGame.insertRight_equiv_iff`, `SetTheory.PGame.insertRight_equiv_of_lf`, `SetTheory.PGame.insertRight_equiv_of_moveRight_le`: Conway's gift-horse theorem and dominated-option elimination.

**Literature-linked results**

- *theorem, exact match* — Proves that every pair of pre-games satisfies exactly one of x &lt; y, x ≡ y, y &lt; x, or x ‖ y, yielding the four outcome classes L, R, P, N around 0. (3 declarations; Conway 2001)
- *theorem, exact match* — Proves that adjoining a Left option x' to x preserves Conway equivalence iff x' ⊴ x, and dually for Right options x'' with x ⊴ x''. (4 declarations; Siegel 2013)

**Sources**: Conway 2001, *On numbers and games*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*


### All-Small Games, Remote-Star Comparison, and Far-Star Equivalence

`PaperLib.SetTheory.Game.RemoteStar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/RemoteStar.lean) · 84 public theorems · 8 definitions · 834 lines

All-small games (`SetTheory.PGame.IsAllSmall`, `SetTheory.Game.IsAllSmall`), short quotient games (`SetTheory.Game.IsShort`), `SameOutcome`, remote-star (`★ = Game.nim m` for `∀ᶠ m in Filter.atTop`) stabilization (`FarStarGT`, `FarStarLT`, `FarStarFuzzy`), additivity and minimality of `Game.up`, and Conway's Fundamental Theorem of Far-Star Equivalence (`FarStarEquiv`, `farStarEquiv_iff_down_lt_sub_lt_up`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsAllSmall`, `isAllSmall_iff`, `isAllSmall_mk_iff`, `IsAllSmall.nonempty_leftMoves_iff`, `IsAllSmall.moveLeft`, `IsAllSmall.moveRight`, `IsAllSmall.of_subsequent`, `isAllSmall_neg_iff`, `Relabelling.isAllSmall`, `Relabelling.isAllSmall_iff`, `IsAllSmall.not_one_le`, `not_isAllSmall_one`, `not_isAllSmall_powHalf`, `IsShort`, `isShort_iff`, `isShort_mk`, `isShort_neg_iff`, `IsShort.ofLists`, `IsShort.exists_natCast_bounds`, `exists_not_isShort`, `IsAllSmall`, `isAllSmall_iff`, `isAllSmall_mk`, `isAllSmall_neg_iff`, `IsAllSmall.ofLists`, `not_isAllSmall_one`, `not_isAllSmall_powHalf`, `SameOutcome`, `sameOutcome_iff`, `sameOutcome_def`, `SameOutcome.refl`, `SameOutcome.symm`, `SameOutcome.trans`, `sameOutcome_self`, `SameOutcome.zero_lt_iff`, `sameOutcome_zero_iff`, `sameOutcome_neg_iff`, `SameOutcome.neg`, `SameOutcome.of_pos`, `SameOutcome.of_neg` …

**Literature-linked results**

- *theorem, exact match* — Proves both the remote-star and interval characterizations of far-star equivalence on short games: G ≡_★ H iff ↓ &lt; G - H &lt; ↑. (4 declarations; Conway 2001)

**Sources**: Conway 2001, *On numbers and games*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Berlekamp, Conway & Guy 2018](https://doi.org/10.1201/9780429487330), *Winning Ways for Your Mathematical Plays*


### Schmidt's Game on `ℝ`: Intervals, Strategies, Plays, and Basic Properties

`PaperLib.SetTheory.Game.SchmidtGame.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/SchmidtGame/Defs.lean) · 154 public theorems · 37 definitions · 1,105 lines

Flags: 5 formalization caveats

Foundational development of W. M. Schmidt's `(α, β)` intersection game on `ℝ`: closed intervals (`Interval`, `IsPosInterval`), full-history strategies and joint plays (`AliceStrategy`, `BobStrategy`, `playStrategies`), legality predicates, Cantor nested-interval limit points, game outcomes (`IsWinning`, `IsLosing`, `IsDetermined`, `IsUndetermined`, `IsAlphaWinning`, `IsWinningFrom`, `IsWinningOfDiam`), monotonicity, mutual exclusivity, global/local equivalences, density, affine invariance, boundary obstructions, and nontrivial positive/negative witnesses.

**Main definitions**

- `Interval`, `IsPosInterval`, `Interval.toSet`, `Interval.length`, `Interval.center`, `Interval.ofCenterLength`, `Interval.shift`, `Interval.scale`, `Interval.thickening`.
- `AliceStrategy`, `BobStrategy`, `playAlice`, `playBob`, `prefixAlice`, `prefixBob`, `playStrategies`, `IsLegalMove`, `IsLegalBobPrefix`, `IsLegalAlicePrefix`, `IsLegalPlay`, `IsLegalAliceStrategy`, `IsLegalAliceStrategyFrom`, `IsLegalBobStrategy`.
- `IsLegalPlay.limitPoint`.
- `IsWinningAliceStrategy`, `IsWinningAliceStrategyFrom`, `IsWinningBobStrategy`, `IsWinning`, `IsLosing`, `IsDetermined`, `IsUndetermined`, `IsAlphaWinning`, `IsWinningFrom`, `IsWinningOfDiam`.

**Main results**

- `existsUnique_mem_iInter_of_isLegalPlay`, `IsLegalPlay.length_bob`, `IsLegalPlay.length_alice`, `IsLegalPlay.antitone_bob`, `IsLegalPlay.antitone_alice`, `IsLegalPlay.iInter_alice_eq_iInter_bob`: Cantor nested-interval convergence for legal plays.
- Monotonicity, mutual exclusivity (`IsWinning.not_isLosing`), global/local equivalences (`isWinning_iff_forall_isWinningFrom`, `isWinningOfDiam_iff_forall_isWinningFrom`), `isWinning_univ`, `isAlphaWinning_univ`, `not_isWinning_empty`, `isLosing_empty`, `IsWinning.dense`, affine invariance, and parameter boundary obstructions.

**Literature-linked results**

- *theorem, close match* — Cantor nested-interval uniqueness for αβ &lt; 1, mutual exclusivity of winning and losing strategies, equivalence of global and local winning, density of winning sets, and invariance under translations and positive dilations. (20 declarations; Schmidt 1966; Dani 1988)

**Sources**: [Schmidt 1980](https://doi.org/10.1007/bfb0087376), *Diophantine Approximation*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Schmidt 1966](https://doi.org/10.1090/s0002-9947-1966-0195595-4), *On Badly Approximable Numbers and Certain Games*; [Dani 1988](https://doi.org/10.1017/s0143385700004673), *On orbits of endomorphisms of tori and the Schmidt game*


### The Countably Complete Filter of `α`-Winning Sets in Schmidt's Game

`PaperLib.SetTheory.Game.SchmidtGame.Filter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/SchmidtGame/Filter.lean) · 29 public theorems · 8 definitions · 699 lines

This module establishes the three fundamental structural theorems for `α`-winning sets in W. M. Schmidt's one-dimensional `(α, β)` intersection game on `ℝ`:

1. **Schmidt's countable intersection theorem** (`IsAlphaWinning.iInter_nat`, `IsAlphaWinning.iInter`, `IsAlphaWinning.sInter`, `IsAlphaWinning.biInter`, `IsAlphaWinning.inter`): for `0 < α ≤ 1`, every countable intersection of `α`-winning subsets of `ℝ` is `α`-winning, proved by time-sharing winning strategies along the 2-adic arithmetic progression partition `n(k, m) = 2^k (2m + 1) - 1` of `ℕ`.
2. **Monotonicity in `α`** (`IsWinningFrom.of_le_alpha_mul`, `IsWinning.of_le_alpha_mul`, `IsWinningOfDiam.of_le_alpha_mul`, `IsAlphaWinning.mono_alpha`): decreasing Alice's contraction ratio from `α` to `α'` with `0 < α' ≤ α` preserves winning after rescaling Bob's ratio via `β = (α' / α) * β'`, hence enlarges the family of `α`-winning sets.
3. **The `α`-winning countably complete filter** (`alphaWinningFilter`): for `0 < α < 1`, the `α`-winning subsets of `ℝ` form a proper `CountableInterFilter` on `ℝ`, invariant under translations, positive dilations, and reflection (`map_add_const_alphaWinningFilter`, `map_mul_pos_alphaWinningFilter`, `map_neg_alphaWinningFilter`), monotone in `α` under Mathlib's reversed filter order (`alphaWinningFilter_mono`), and consisting solely of dense subsets of `ℝ`.

**Main definitions**

- `alphaWinningFilter`: proper countably complete filter of `α`-winning subsets of `ℝ` for `0 < α < 1`.

**Main results**

- `IsAlphaWinning.iInter_nat`, `IsAlphaWinning.iInter`, `IsAlphaWinning.sInter`, `IsAlphaWinning.biInter`, `IsAlphaWinning.inter`, `isAlphaWinning_iInter_iff`, `isAlphaWinning_sInter_iff`, `isAlphaWinning_biInter_iff`, `isAlphaWinning_inter_iff`.
- `IsWinningFrom.of_le_alpha_mul`, `IsWinning.of_le_alpha_mul`, `IsWinningOfDiam.of_le_alpha_mul`, `IsAlphaWinning.mono_alpha`.
- `isWinningFrom_image_neg_iff`, `isWinning_image_neg_iff`, `isAlphaWinning_image_neg_iff`.
- `mem_alphaWinningFilter_iff`, `instCountableInterFilterAlphaWinningFilter`, `instNeBotAlphaWinningFilter`, `alphaWinningFilter_mono`, `dense_of_mem_alphaWinningFilter`, `map_add_const_alphaWinningFilter`, `map_mul_pos_alphaWinningFilter`, `map_neg_alphaWinningFilter`.

**Literature-linked results**

- *theorem, narrower than source* — Schmidt's countable intersection theorem specialized to ℝ: countable intersections of α-winning subsets of ℝ remain α-winning via 2-adic arithmetic-progression strategy interleaving. (9 declarations; Schmidt 1966; Schmidt 1980)
- *theorem, narrower than source* — Parameter monotonicity in Schmidt's game: decreasing Alice's contraction ratio from α to α' ≤ α preserves winning after rescaling Bob's ratio by α'/α, so α-winning is antitone in α. (4 declarations; Schmidt 1966; Schmidt 1980)
- *theorem, close match* — Countable-intersection and properness instances on alphaWinningFilter, monotonicity in α, density of filter members, and invariance under translations, positive dilations, and reflection. (13 declarations; Schmidt 1966; McMullen 2010)

**Sources**: [Schmidt 1980](https://doi.org/10.1007/bfb0087376), *Diophantine Approximation*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Schmidt 1966](https://doi.org/10.1090/s0002-9947-1966-0195595-4), *On Badly Approximable Numbers and Certain Games*; [McMullen 2010](https://doi.org/10.1007/s00039-010-0078-3), *Winning Sets, Quasiconformal Maps and Diophantine Approximation*


### Perfect Null Nowhere-Dense Subsets in Schmidt's Game

`PaperLib.SetTheory.Game.SchmidtGame.Perfect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/SchmidtGame/Perfect.lean) · 16 public theorems · 7 definitions · 1,024 lines

Whenever Alice's contraction parameter lies above the threshold `2 - 1 / β`, Bob can repeatedly push plays flush-left or flush-right inside Alice's moves for a fixed number `M ≥ 1` of rounds until the two branches are strictly separated by a positive gap. Iterating this binary splitting against any winning strategy for Alice produces a nonempty compact perfect subset `P` homeomorphic to Cantor space `ℕ → Bool` inside the target set `T` that has Lebesgue measure zero and is nowhere dense in `ℝ`. Symmetrically, when `2 - 1 / α < β`, Alice can split any winning strategy for Bob to construct a nonempty compact perfect Lebesgue-null nowhere-dense subset `P ⊆ Tᶜ` homeomorphic to `ℕ → Bool`.

**Main results**

- `exists_flushPush_bounds_of_isLegalAliceStrategyFrom`, `exists_flushPush_split_of_isLegalAliceStrategyFrom`, `exists_flushPush_bounds_of_isLegalBobStrategy`, `exists_flushPush_split_of_isLegalBobStrategy`: `m`-step and separated `M`-step flush-push gap amplification for legal Alice and Bob strategies.
- `exists_cantor_null_nowhereDense_subset_of_isWinningFrom`, `exists_perfect_measure_zero_isNowhereDense_subset_of_isWinningFrom`, `exists_perfect_measure_zero_isNowhereDense_subset_of_isWinning`: nonempty compact perfect, Cantor-homeomorphic, Lebesgue-null, nowhere-dense subsets inside winning sets for `2 - 1 / β < α`.
- `exists_cantor_null_nowhereDense_subset_compl_of_isWinningBobStrategy`, `exists_perfect_measure_zero_isNowhereDense_subset_compl_of_isLosing`: nonempty compact perfect, Cantor-homeomorphic, Lebesgue-null, nowhere-dense subsets outside losing sets for `2 - 1 / α < β`.
- `not_isWinningFrom_of_countable`, `not_isWinning_of_countable`, `not_isLosing_of_countable_compl`, `not_isAlphaWinning_of_countable`, `not_isWinning_range_ratCast`, `not_isAlphaWinning_range_ratCast`, `not_isLosing_compl_singleton`: countable/co-countable obstructions and concrete witnesses.

**Literature-linked results**

- *theorem, close match* — Schmidt's cardinality/splitting obstruction on ℝ: for 2 - 1/β &lt; α (equivalently 1 - 2β + αβ > 0), winning sets have continuum cardinality so no countable set is (α, β)-winning or α-winning, and symmetrically no co-countable set is (α, β)-losing when 2 - 1/α &lt; β. (7 declarations; Schmidt 1966; Schmidt 1980)

**Sources**: [Schmidt 1980](https://doi.org/10.1007/bfb0087376), *Diophantine Approximation*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Schmidt 1966](https://doi.org/10.1090/s0002-9947-1966-0195595-4), *On Badly Approximable Numbers and Certain Games*; [Fishman 2009](https://doi.org/10.1007/s11856-009-0041-x), *Schmidt’s game on fractals*


### Trivial and Non-Trivial Parameter Regimes in Schmidt's Game

`PaperLib.SetTheory.Game.SchmidtGame.Regimes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/SchmidtGame/Regimes.lean) · 33 public theorems · 3 definitions · 728 lines

This module classifies the parameter square `(0, 1)^2` of W. M. Schmidt's one-dimensional `(α, β)` intersection game on `ℝ` along the threshold curves `α = 2 - 1 / β` and `β = 2 - 1 / α`:

1. **Non-trivial parameter regime and disjointness of the trivial regimes** (`IsNontrivialParams`, `isNontrivialParams_iff_not_trivial`, `not_le_two_sub_one_div_and_symm`): within `(0, 1)^2`, the first trivial regime `α ≤ 2 - 1 / β` and the second trivial regime `β ≤ 2 - 1 / α` are disjoint (forcing `1 / 2 < β`, `α < β` and `1 / 2 < α`, `β < α`, respectively), and their complement in `(0, 1)^2` is the non-trivial parameter regime `IsNontrivialParams α β`.
2. **First trivial regime (`α ≤ 2 - 1 / β`)**: Alice pins a single dense point `x ∈ T` inside the central buffer `[b_n⁻ + α/2 * L_n, b_n⁺ - α/2 * L_n]`, so every dense subset of `ℝ` is `(α, β)`-winning (`isWinning_of_dense_of_le_two_sub_one_div`), `IsWinning α β T ↔ Dense T` (`isWinning_iff_dense_of_le_two_sub_one_div`), every subset of `ℝ` is `(α, β)`-determined (`isDetermined_of_le_two_sub_one_div`), and these properties sharply characterize `α ≤ 2 - 1 / β` (`forall_dense_isWinning_iff`, `le_two_sub_one_div_right_tfae`).
3. **Fixed-interval forced-complement obstruction (`β ≤ 2 - 1 / α`)**: if `y ∉ T` satisfies `|y - B₀.center| ≤ (α - 1/2 - αβ/2) * B₀.length` (equivalently endpoint margin `1 - α + αβ/2`), Bob has a legal strategy from `B₀` forcing `⋂ n, (B n).toSet = {y}` (`exists_isLegalBobStrategy_iInter_eq_singleton`, `not_isWinningFrom_of_mem_forced_compl`, `not_isWinningFrom_of_forced_compl_margin`, `isLosing_of_mem_forced_compl`).
4. **Second trivial regime (`β ≤ 2 - 1 / α`) and co-countable winning above `2 - 1 / α`**: when `β ≤ 2 - 1 / α`, every `T ≠ Set.univ` is `(α, β)`-losing (`isLosing_of_ne_univ_of_le_two_sub_one_div`), `IsWinning α β T ↔ T = Set.univ` (`isWinning_iff_eq_univ_of_le_two_sub_one_div`), and every subset of `ℝ` is `(α, β)`-determined (`isDetermined_of_le_two_sub_one_div_left`). When `2 - 1 / α < β`, Alice dodges any countable complement in `M`-turn flush blocks (`isWinning_of_countable_compl`, `isWinning_compl_singleton`), yielding `forall_ne_univ_isLosing_iff`, `forall_isWinning_iff_eq_univ`, and `le_two_sub_one_div_tfae`.

**Main definitions**

- `IsNontrivialParams`: non-trivial parameter region `0 < α, β < 1` with `2 - 1 / β < α` and `2 - 1 / α < β`.

**Main results**

- `isNontrivialParams_iff_not_trivial`, `IsNontrivialParams.symm`, `isNontrivialParams_comm`, `not_le_two_sub_one_div_and_symm`, `one_half_lt_of_pos_of_le_two_sub_one_div`, `lt_of_lt_one_of_le_two_sub_one_div`.
- `isWinningFrom_of_dense_of_le_two_sub_one_div`, `isWinning_of_dense_of_le_two_sub_one_div`, `isWinning_of_dense_of_lt`, `isWinning_iff_dense_of_le_two_sub_one_div`, `isDetermined_of_le_two_sub_one_div`, `forall_dense_isWinning_iff`, `forall_isWinning_iff_dense`, `le_two_sub_one_div_right_tfae`.
- `abs_sub_center_le_iff_forced_compl_margin`, `exists_isLegalBobStrategy_iInter_eq_singleton`, `not_isWinningFrom_of_mem_forced_compl`, `not_isWinningFrom_of_forced_compl_margin`, `isLosing_of_mem_forced_compl`.
- `isLosing_of_ne_univ_of_le_two_sub_one_div`, `isWinning_iff_eq_univ_of_le_two_sub_one_div`, `isDetermined_of_le_two_sub_one_div_left`, `isWinning_of_countable_compl`, `isWinning_compl_singleton`, `forall_ne_univ_isLosing_iff`, `forall_isWinning_iff_eq_univ`, `le_two_sub_one_div_tfae`.

**Literature-linked results**

- *theorem, close match* — Symmetry of the non-trivial parameter regime and disjointness of the two trivial regimes α ≤ 2 - 1/β and β ≤ 2 - 1/α inside (0, 1)². (7 declarations; Schmidt 1966; Schmidt 1980)
- *theorem, close match* — Sharp characterization of the first trivial regime α ≤ 2 - 1/β (1 - 2β + αβ ≤ 0): every dense subset of ℝ is (α, β)-winning, winning coincides with density, and every subset of ℝ is (α, β)-determined. (8 declarations; Schmidt 1966; Schmidt 1980)
- *theorem, close match* — Sharp characterization of the second trivial regime β ≤ 2 - 1/α (1 - 2α + αβ ≤ 0), where Bob can pin a point in the complement so ℝ is the unique (α, β)-winning set, contrasted with co-countable winning sets above 2 - 1/α. (12 declarations; Schmidt 1966; Schmidt 1980)

**Sources**: [Schmidt 1980](https://doi.org/10.1007/bfb0087376), *Diophantine Approximation*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Schmidt 1966](https://doi.org/10.1090/s0002-9947-1966-0195595-4), *On Badly Approximable Numbers and Certain Games*


### Canonical Ordinal Game Embedding and Short Pre-Games

`PaperLib.SetTheory.Game.Short` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/Short.lean) · 29 public theorems · 2 definitions · 378 lines

This module descends Conway's canonical ordinal pre-game embedding to an order embedding into the Conway game quotient `SetTheory.Game` and develops the theory of *short* (hereditarily finite) combinatorial pre-games:

1. **Quotient order embedding `Ordinal.toGame`**: bundled order embedding `Ordinal.{u} ↪o SetTheory.Game.{u}` sending each ordinal `o` to `SetTheory.Game.mk o.toPGame`, together with `@[simp]` compatibility at `0` and `1`, order-reflection equivalences, and injectivity.
2. **Short (hereditarily finite) pre-games (`SetTheory.PGame.IsShort`)**: inductive typeclass predicate characterizing pre-games with finite Left and Right move index types and hereditarily short options, option/subposition inheritance along `IsOption` and `Subsequent`, and constructor equivalences.
3. **Algebraic closure, finite birthday bound, and `Ordinal.omega0.toPGame`**: closure of `IsShort` under `0`, `1`, `-1`, `star`, negation, disjunctive sum, subtraction, structural `Relabelling`, and natural-number ordinals `(n : Ordinal).toPGame`; the strict rank bound `x.birthday < Ordinal.omega0` and finite archimedean ordinal bounds `-(N : Ordinal).toPGame ≤ x ≤ (N : Ordinal).toPGame` for short pre-games; the exact characterization `IsShort o.toPGame ↔ o < Ordinal.omega0`; and non-shortness of `Ordinal.omega0.toPGame` despite all of its options being short.

**Main declarations**

- `Ordinal.toGame`, `Ordinal.mk_toPGame`, `Ordinal.toGame_zero`, `Ordinal.toGame_one`, `Ordinal.toGame_le_iff`, `Ordinal.toGame_lt_iff`, `Ordinal.toGame_injective`, `Ordinal.toGame_inj`: canonical order embedding of ordinals into `SetTheory.Game`.
- `SetTheory.PGame.IsShort`, `SetTheory.PGame.isShort_iff`, `SetTheory.PGame.isShort_mk_iff`, `SetTheory.PGame.IsShort.finite_leftMoves`, `SetTheory.PGame.IsShort.finite_rightMoves`, `SetTheory.PGame.IsShort.moveLeft`, `SetTheory.PGame.IsShort.moveRight`, `SetTheory.PGame.IsShort.of_isOption`, `SetTheory.PGame.IsShort.of_subsequent`: short pre-games and subposition descent.
- `SetTheory.PGame.instIsShortZero`, `SetTheory.PGame.instIsShortOne`, `SetTheory.PGame.instIsShortStar`, `SetTheory.PGame.instIsShortNeg`, `SetTheory.PGame.isShort_neg_iff`, `SetTheory.PGame.isShort_neg_one`, `SetTheory.PGame.instIsShortAdd`, `SetTheory.PGame.instIsShortSub`, `SetTheory.PGame.Relabelling.isShort`, `SetTheory.PGame.Relabelling.isShort_iff`, `Ordinal.instIsShortNatCastToPGame`: algebraic and finite-ordinal closure of short pre-games.
- `SetTheory.PGame.IsShort.birthday_lt_omega0`, `SetTheory.PGame.IsShort.exists_nat_birthday`, `SetTheory.PGame.IsShort.exists_nat_toPGame_bounds`, `Ordinal.isShort_toPGame_iff`, `Ordinal.not_isShort_omega0_toPGame`, `Ordinal.isShort_moveLeft_omega0_toPGame`, `Ordinal.isShort_of_isOption_omega0_toPGame`, `SetTheory.PGame.exists_isShort`, `SetTheory.PGame.exists_not_isShort`: finite birthday bound, archimedean bounding by finite ordinals, non-shortness of `Ordinal.omega0.toPGame`, and non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Characterizes short pre-games (finite move sets and hereditarily short options), establishes birthday &lt; ω₀ and finite integer bounds, and proves α.toPGame is short iff α &lt; ω₀. (5 declarations; Siegel 2013)

**Sources**: Conway 2001, *On numbers and games*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*


### Surreal Pre-Games, Linearly Ordered Group Structure, and Conway's Simplicity Theorem

`PaperLib.SetTheory.Game.Surreal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/Surreal.lean) · 74 public theorems · 10 definitions · 708 lines

This module carves out Conway's *numeric* (or *surreal*) pre-games inside `SetTheory.PGame`, constructs the linearly ordered abelian group `SetTheory.Surreal` (`No`) modulo Conway equivalence, and establishes Conway's Simplicity Theorem together with the dyadic half `{0 | 1}`:

1. **Numeric pre-games (`SetTheory.PGame.IsNumeric`)**: hereditary cross-option cut condition `x.moveLeft i < x.moveRight j` with descent along `IsOption` and `Subsequent`.
2. **Total order and option sandwiching**: linear comparability `x ≤ y ∨ y ≤ x`, `LF ↔ <`, absence of `Fuzzy`, and strict option sandwiching `x.moveLeft i < x < x.moveRight j`.
3. **Algebraic closure and `SetTheory.Surreal`**: closure of `IsNumeric` under `0`, `1`, `-1`, `o.toPGame`, `-`, `+`, and `Relabelling`; the nontrivial linearly ordered abelian group `Surreal`; and order embeddings `Surreal.toGameOrderEmbedding` and `Ordinal.toSurreal`.
4. **Conway's Simplicity Theorem and the dyadic half**: option-betweenness `PGame.Fits`, simplicity and minimal-birthday criteria, and `PGame.half = {0 | 1}` with `(half + half).Equiv 1`.

**Main declarations**

- `SetTheory.PGame.IsNumeric`, `SetTheory.PGame.isNumeric_iff`, `SetTheory.PGame.isNumeric_mk_iff`, `SetTheory.PGame.IsNumeric.moveLeft_lt_moveRight`, `SetTheory.PGame.IsNumeric.moveLeft`, `SetTheory.PGame.IsNumeric.moveRight`, `SetTheory.PGame.IsNumeric.of_isOption`, `SetTheory.PGame.IsNumeric.of_subsequent`: numeric pre-games and subposition inheritance.
- `SetTheory.PGame.IsNumeric.le_total`, `SetTheory.PGame.IsNumeric.lf_iff_lt`, `SetTheory.PGame.IsNumeric.not_le_iff_lt`, `SetTheory.PGame.IsNumeric.not_fuzzy`, `SetTheory.PGame.IsNumeric.le_iff_forall_lt`, `SetTheory.PGame.IsNumeric.moveLeft_lt`, `SetTheory.PGame.IsNumeric.lt_moveRight`: linear comparability and strict option sandwiching.
- `SetTheory.PGame.instIsNumericZero`, `SetTheory.PGame.instIsNumericOne`, `SetTheory.PGame.instIsNumericNeg`, `SetTheory.PGame.instIsNumericAdd`, `SetTheory.PGame.instIsNumericSub`, `Ordinal.instIsNumericToPGame`, `SetTheory.PGame.Relabelling.isNumeric`, `SetTheory.PGame.not_isNumeric_star`, `SetTheory.Surreal`, `SetTheory.Surreal.toGame`, `SetTheory.Surreal.toGameOrderEmbedding`, `SetTheory.Surreal.star_notMem_range_toGame`, `Ordinal.toSurreal`: closure of numeric pre-games, the linearly ordered group of surreal numbers, and embeddings into `Game` and from `Ordinal`.
- `SetTheory.PGame.Fits`, `SetTheory.PGame.IsNumeric.equiv_of_fits_of_not_fits`, `SetTheory.PGame.IsNumeric.equiv_of_fits_minimal_birthday`, `SetTheory.PGame.IsNumeric.exists_minimal_birthday_fits`, `SetTheory.PGame.half`, `SetTheory.PGame.birthday_half`, `SetTheory.PGame.half_add_half_equiv_one`, `SetTheory.Surreal.half`, `SetTheory.Surreal.half_add_half`: Conway's Simplicity Theorem and the dyadic half.

**Literature-linked results**

- *theorem, exact match* — Proves both the option-betweenness and minimal-birthday forms of Conway's Simplicity Theorem for numeric pre-games. (4 declarations; Conway 2001)

**Sources**: Conway 2001, *On numbers and games*; [Gonshor 1986](https://doi.org/10.1017/cbo9780511629143), *An Introduction to the Theory of Surreal Numbers*


### Kruskal–Gonshor Surreal Exponential Function

`PaperLib.SetTheory.Game.SurrealExponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/SurrealExponential.lean) · 6 public theorems · 0 definitions · 106 lines

This module establishes the Kruskal–Gonshor exponential existence theorem `SetTheory.Surreal.exists_kruskalGonshorExp` on `SetTheory.Surreal.{u}` (Gonshor 1986, Ch. 10; van den Dries & Ehrlich 2001), together with its consequences (`nonempty_orderedExpField_surreal` and `exists_kruskalGonshorExp_omega_tower`), a strict growth bound for exponential structures on surreal numbers (`SetTheory.OrderedExpField.omegaMap_lt_exp`), and existence/nonexistence results for ordered exponential field structures on `ℝ` and `ℚ` (`SetTheory.OrderedExpField.exists_orderedExpField_real` and `SetTheory.OrderedExpField.not_orderedExpField_rat`).

**Main declarations**

- `SetTheory.OrderedExpField.omegaMap_lt_exp`, `SetTheory.OrderedExpField.exists_orderedExpField_real`, `SetTheory.OrderedExpField.not_orderedExpField_rat`
- `SetTheory.Surreal.exists_kruskalGonshorExp`, `SetTheory.Surreal.nonempty_orderedExpField_surreal`, `SetTheory.Surreal.exists_kruskalGonshorExp_omega_tower`

**Literature-linked results**

- *theorem, exact match* — Proved under standard Lean axioms via Conway Normal Form and the Hahn-series Kruskal–Gonshor construction. Establishes an ordered exponential-logarithmic structure on SetTheory.Surreal.{u} satisfying exp(ω^n) = ω^(ω^n) for n ≥ 1, exp(ω^ω) = ω^(ω^ω), and log(ω) = ω^(ω^(-1)), following Gonshor (1986, Chapter 10). (1 declaration; Gonshor 1986)
- *theorem, exact match* — Proved under standard Lean axioms following van den Dries & Ehrlich (2001) alongside Gonshor (1986, Ch. 10). (1 declaration; van den Dries & Ehrlich 2001)
- *theorem, close match* — Derives Nonempty (OrderedExpField Surreal) and the ω-tower corollary from exists_kruskalGonshorExp, alongside unconditional growth inequality ω^x &lt; exp(ω^x) and positive/negative witnesses on ℝ and ℚ. (5 declarations; van den Dries & Ehrlich 2001)

**Sources**: [Gonshor 1986](https://doi.org/10.1017/cbo9780511629143), *An Introduction to the Theory of Surreal Numbers*; [van den Dries & Ehrlich 2001](https://doi.org/10.4064/fm167-2-3), *Fields of surreal numbers and exponentiation*


### Conway Multiplication and the Ordered Field of Surreal Numbers

`PaperLib.SetTheory.Game.SurrealField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/SurrealField.lean) · 34 public theorems · 22 definitions · 1,468 lines

Flags: 1 formalization caveat

This module constructs Conway's recursive multiplication on combinatorial pre-games `SetTheory.PGame.{u}`, establishes its algebraic laws up to Conway equivalence, proves closure of numeric pre-games, monotonicity, and equivalence congruence via Gonshor sign-expansions and Conway's Simplicity Theorem, constructs Conway's reciprocal on positive surreal numbers, and equips `SetTheory.Surreal.{u}` with its canonical `CommRing`, `IsStrictOrderedRing`, `IsDomain`, and `Field` structures under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`mul`, `mul_def`, `leftMoves_mul`, `rightMoves_mul`, `toLeftMovesMul`, `toRightMovesMul`, `mul_moveLeft_inl`, `mul_moveLeft_inr`, `mul_moveRight_inl`, `mul_moveRight_inr`, `forall_leftMoves_mul`, `forall_rightMoves_mul`, `exists_leftMoves_mul`, `exists_rightMoves_mul`, `zero_mul_equiv`, `mul_zero_equiv`, `one_mul_equiv`, `Relabelling.negMul`, `neg_mul_equiv`, `Relabelling.mulComm`, `mul_comm_equiv`, `mul_one_equiv`, `Relabelling.mulNeg`, `mul_neg_equiv`, `left_distrib_equiv`, `right_distrib_equiv`, `mul_assoc_equiv`, `Equiv.mul_congr`, `mul_add_mul_lt`, `IsNumeric.mul_pos`, `mul_lt_mul_of_pos_left`, `mul_lt_mul_of_pos_right`, `mk_mul`, `inv`, `inv_def`, `inv_zero`, `mul_inv_cancel`, `half_mul_two`, `half_eq_two_inv`, `zero_lt_omega0` …

**Literature-linked results**

- *theorem, exact match* — Equips SetTheory.Surreal.{u} with CommRing, IsStrictOrderedRing, IsDomain, and Field instances. (4 declarations; Conway 2001)

**Sources**: Conway 2001, *On numbers and games*; [Gonshor 1986](https://doi.org/10.1017/cbo9780511629143), *An Introduction to the Theory of Surreal Numbers*; [Alling 1987](https://doi.org/10.1016/s0304-0208(08)x7160-9), *Foundations of Analysis Over Surreal Number Fields*


### Hahn-Series Construction of the Kruskal–Gonshor Exponential

`PaperLib.SetTheory.Game.SurrealHahnExp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/SurrealHahnExp.lean) · 13 public theorems · 11 definitions · 1,074 lines

This module constructs the Kruskal–Gonshor exponential and logarithm on the universe-`u` small-support surreal Hahn field `SurrealHahnSeries.{u}` following van den Dries and Ehrlich (2001) and Gonshor (1986, Ch. 10), transports the resulting ordered exponential field structure across Conway's Normal Form isomorphism to `SetTheory.Surreal.{u}`, and proves the `ω`-tower and `log ω = ω^(ω^(-1))` identities.

**Main definitions**

- `PaperLib.SetTheory.Surreal.hahnExpInf`: formal exponential power series on infinitesimals.
- `PaperLib.SetTheory.Surreal.hahnLogInf`: formal logarithmic power series on infinitesimals.
- `PaperLib.SetTheory.Surreal.hahnExp`: Kruskal–Gonshor exponential on `SurrealHahnSeries.{u}`.
- `PaperLib.SetTheory.Surreal.hahnLog`: Kruskal–Gonshor logarithm on `SurrealHahnSeries.{u}`.
- `PaperLib.SetTheory.Surreal.kruskalGonshorOrderedExpField`: `SetTheory.OrderedExpField` structure on `SetTheory.Surreal.{u}`.

**Main results**

- `PaperLib.SetTheory.Surreal.hahnExpInf_add`, `PaperLib.SetTheory.Surreal.hahnExpInf_hahnLogInf`, `PaperLib.SetTheory.Surreal.hahnLogInf_hahnExpInf`, `PaperLib.SetTheory.Surreal.one_add_le_hahnExpInf`: power-series laws on infinitesimals.
- `PaperLib.SetTheory.Surreal.kruskalGonshorExp_omegaMap_nat`, `PaperLib.SetTheory.Surreal.kruskalGonshorExp_omegaMap_omega`, `PaperLib.SetTheory.Surreal.kruskalGonshorLog_omega`: explicit `ω`-tower values.

**Literature-linked results**

- *theorem, exact match* — Proves the OrderedExpField axioms together with exp(ω^n) = ω^(ω^n) (n ≥ 1), exp(ω^ω) = ω^(ω^ω), and log(ω) = ω^(ω^(-1)). (5 declarations; Gonshor 1986)

**Sources**: [van den Dries & Ehrlich 2001](https://doi.org/10.4064/fm167-2-3), *Fields of surreal numbers and exponentiation*; [Gonshor 1986](https://doi.org/10.1017/cbo9780511629143), *An Introduction to the Theory of Surreal Numbers*


### Universe-Bounded Surreal Hahn Series

`PaperLib.SetTheory.Game.SurrealHahnSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/SurrealHahnSeries.lean) · 51 public theorems · 9 definitions · 759 lines

This module defines the universe-`u` small-support Hahn field `SurrealHahnSeries.{u}` with real coefficients and reverse-well-ordered exponents in `SetTheory.Surreal.{u}`, equips it with its linearly ordered field structure, and develops its coefficient, upper-exponent truncation, and ordinal support order-type API.

**Main definitions**

- `PaperLib.SetTheory.Surreal.SurrealHahnSeries`: universe-`u` small-support surreal Hahn series.
- `PaperLib.SetTheory.Surreal.SurrealHahnSeries.single`: monomial surreal Hahn series.
- `PaperLib.SetTheory.Surreal.SurrealHahnSeries.coeff`: real coefficient at a surreal exponent.
- `PaperLib.SetTheory.Surreal.SurrealHahnSeries.truncGT`: truncation above `y`.
- `PaperLib.SetTheory.Surreal.SurrealHahnSeries.ordType`: ordinal order-type of the support.

**Main results**

- `PaperLib.SetTheory.Surreal.SurrealHahnSeries.instField`, `PaperLib.SetTheory.Surreal.SurrealHahnSeries.instLinearOrder`, `PaperLib.SetTheory.Surreal.SurrealHahnSeries.instIsStrictOrderedRing`: ordered field instances.
- `PaperLib.SetTheory.Surreal.SurrealHahnSeries.ordType_truncGT_lt`: strict decrease of support order-type under truncation at a support element.

**Literature-linked results**

- *theorem, close match* — Proves closure of u-small supports under Hahn field operations (including Neumann-series inversion) and strict decrease of support order-type under truncation. (4 declarations; van den Dries & Ehrlich 2001)

**Sources**: [van den Dries & Ehrlich 2001](https://doi.org/10.4064/fm167-2-3), *Fields of surreal numbers and exponentiation*


### Conway Normal Form Isomorphism on Surreal Numbers

`PaperLib.SetTheory.Game.SurrealNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/SurrealNormalForm.lean) · 8 public theorems · 10 definitions · 1,446 lines

This module constructs Conway's normal-form evaluation map `evalSurreal` from the universe-`u` small-support Hahn field `SurrealHahnSeries.{u}` onto `SetTheory.Surreal.{u}`, proves that it is a surjective, strictly monotone ring isomorphism sending each monomial `single y r` to `ofReal r * omegaMap y`, and packages the resulting ring and order isomorphisms `normalFormRingEquiv` and `normalFormOrderIso`.

**Main definitions**

- `PaperLib.SetTheory.Surreal.evalSurreal`: Conway normal-form evaluation into `Surreal.{u}`.
- `PaperLib.SetTheory.Surreal.normalFormRingEquiv`: ring isomorphism onto `Surreal.{u}`.
- `PaperLib.SetTheory.Surreal.normalFormOrderIso`: order isomorphism onto `Surreal.{u}`.

**Main results**

- `PaperLib.SetTheory.Surreal.evalSurreal_single`: `evalSurreal (single y r) = ofReal r * ω^y`.
- `PaperLib.SetTheory.Surreal.evalSurreal_strictMono`: `evalSurreal` is strictly monotone.
- `PaperLib.SetTheory.Surreal.evalSurreal_add`: `evalSurreal` preserves addition.
- `PaperLib.SetTheory.Surreal.evalSurreal_mul`: `evalSurreal` preserves multiplication.
- `PaperLib.SetTheory.Surreal.evalSurreal_surjective`: `evalSurreal` is surjective onto `Surreal`.

**Literature-linked results**

- *theorem, exact match* — Proves that Conway normal-form evaluation sends single y r to ofReal r * ω^y and is a surjective, strictly monotone ring isomorphism. (5 declarations; Gonshor 1986)

**Sources**: Conway 2001, *On numbers and games*; [Gonshor 1986](https://doi.org/10.1017/cbo9780511629143), *An Introduction to the Theory of Surreal Numbers*


### Conway's Omega-Map on Surreal Numbers

`PaperLib.SetTheory.Game.SurrealOmegaExp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/SurrealOmegaExp.lean) · 24 public theorems · 9 definitions · 1,201 lines

This module constructs Conway's `ω`-power map `SetTheory.Surreal.omegaMap` (`x ↦ ω^x`) on `SetTheory.Surreal.{u}` by well-founded recursion on Gonshor sign-expansion length, exposes the canonical pre-game realization `SetTheory.omegaPGame` with its numeric and move-classification API, and proves positivity, strict monotonicity, Archimedean dominance (`q * ω^x < ω^y` for `x < y`), and exponential homomorphism laws (`ω^0 = 1`, `ω^(-x) = (ω^x)⁻¹`, `ω^(x + y) = ω^x * ω^y`, `ω^(x - y) = ω^x / ω^y`, and `ω^o = (ω₀ ^ o).toSurreal` on ordinals) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Public declarations** (extracted from source; the module docstring lists none)

`omegaPGame`, `omegaPGame_moveLeft_cases`, `omegaPGame_moveRight_cases`, `omegaPGame_moveRight_of_minus`, `omegaMap`, `omegaMap_pos`, `omegaMap_ne_zero`, `omegaMap_zero`, `omegaMap_strictMono`, `omegaMap_lt_omegaMap_iff`, `omegaMap_le_omegaMap_iff`, `omegaMap_inj`, `two_zpow_mul_omegaMap_lt_of_lt`, `rat_mul_omegaMap_lt_of_lt`, `mk_omegaPGame`, `neg`, `len_neg`, `at_neg`, `prefix_neg`, `neg_neg`, `toSurreal_neg`, `omegaMap_neg`, `omegaMap_add`, `omegaMap_sub`, `omegaMap_ordinal_toSurreal`, `omegaMap_one`, `exists_omegaMap_tower_witness`

**Literature-linked results**

- *theorem, exact match* — Proves ω^x > 0, strict monotonicity, q·ω^x &lt; ω^y for x &lt; y and q ∈ ℚ, ω^(-x) = (ω^x)⁻¹, ω^(x+y) = ω^x·ω^y, and agreement with ordinal exponentiation ω₀^o. (7 declarations; Conway 2001)

**Sources**: Conway 2001, *On numbers and games*; [Gonshor 1986](https://doi.org/10.1017/cbo9780511629143), *An Introduction to the Theory of Surreal Numbers*


### Real Embedding and Archimedean Omega-Valuation on Surreal Numbers

`PaperLib.SetTheory.Game.SurrealReal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/SurrealReal.lean) · 31 public theorems · 8 definitions · 1,334 lines

This module constructs Conway's canonical ordered ring embedding `ofReal : ℝ →+* Surreal.{u}` of the real numbers into the surreal field over an arbitrary universe `u`, establishes real Archimedean `ω`-dominance, and constructs Conway's Archimedean `ω`-valuation `omegaVal` and leading real coefficient `leadingReal` on positive surreal numbers.

**Main definitions**

- `PaperLib.SetTheory.Surreal.realPGame`: dyadic-cut pre-game associated to a real number `r : ℝ`.
- `PaperLib.SetTheory.Surreal.ofReal`: canonical ring homomorphism `ℝ →+* SetTheory.Surreal.{u}`.
- `PaperLib.SetTheory.Surreal.IsAppreciablePos`: predicate that a surreal number lies in `[n⁻¹, n]` for some integer `n ≥ 1`.
- `PaperLib.SetTheory.Surreal.omegaVal`: Conway's Archimedean `ω`-valuation on positive surreals.
- `PaperLib.SetTheory.Surreal.leadingReal`: leading positive real coefficient of a positive surreal.

**Main results**

- `PaperLib.SetTheory.Surreal.ofReal_strictMono`: `ofReal` is strictly monotone.
- `PaperLib.SetTheory.Surreal.ofReal_mul_omegaMap_lt_of_lt`: `ofReal r * ω^x < ω^y` for `x < y`.
- `PaperLib.SetTheory.Surreal.existsUnique_omegaVal`: existence and uniqueness of `omegaVal`.
- `PaperLib.SetTheory.Surreal.exists_leading_monomial`: leading real `ω`-monomial extraction on nonzero surreal numbers.

**Literature-linked results**

- *theorem, exact match* — Proves strict monotonicity of ofReal, real ω-dominance, existence and uniqueness of the ω-valuation, and leading real monomial extraction. (4 declarations; Gonshor 1986)

**Sources**: Conway 2001, *On numbers and games*; [Gonshor 1986](https://doi.org/10.1017/cbo9780511629143), *An Introduction to the Theory of Surreal Numbers*


### Gonshor Sign-Expansions, Conway Simplicity, and Ordinal Sign-Expansions

`PaperLib.SetTheory.Game.SurrealSignExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/SurrealSignExpansion.lean) · 43 public theorems · 22 definitions · 962 lines

This module develops Gonshor's sign-expansion representation of surreal numbers `SetTheory.Surreal`, connects sign-expansion length to minimal pre-game birthday and Conway's Simplicity Theorem, and computes canonical sign-expansions of ordinals.

**Main declarations**

- `SetTheory.Sign`, `SetTheory.SignSeq`, `SetTheory.SignSeq.at`, `SetTheory.SignSeq.prefix`, `SetTheory.SignSeq.instLinearOrder`, `SetTheory.SignSeq.PrefixLe`, `SetTheory.SignSeq.PrefixLT`, `SetTheory.SignSeq.wellFounded_prefixLT`: binary sign sequences of arbitrary ordinal length, lexicographic linear order (`some .minus < none < some .plus`), and well-founded prefix simplicity.
- `SetTheory.SignSeq.toPGame`, `SetTheory.SignSeq.birthday_toPGame`, `SetTheory.SignSeq.instIsNumericToPGame`, `SetTheory.SignSeq.toPGame_lt_of_lt`, `SetTheory.SignSeq.toSurreal`, `SetTheory.SignSeq.toSurrealOrderIso`: canonical pre-game realization, exact birthday equality, numericity, and Gonshor's order isomorphism `SignSeq.{u} ≃o SetTheory.Surreal.{u}`.
- `SetTheory.Surreal.birthday`, `SetTheory.SignSeq.birthday_toSurreal`, `SetTheory.Surreal.Fits`, `SetTheory.Surreal.simplicity_birthday_le`, `SetTheory.Surreal.exists_simplest_between`: minimal-representative surreal birthday and Conway's Simplicity Theorem on `SetTheory.Surreal`.
- `Ordinal.toSignSeq`, `Ordinal.toSurreal_toSignSeq`, `Ordinal.birthday_toSurreal`: canonical ordinal sign-expansions, relabelling equivalence with `Ordinal.toPGame`, and exact birthday.

**Literature-linked results**

- *theorem, exact match* — Constructs the canonical pre-game realization of every sign sequence and establishes the order isomorphism SignSeq.{u} ≃o SetTheory.Surreal.{u}. (6 declarations; Gonshor 1986)
- *theorem, exact match* — Identifies surreal birthday with sign-expansion length, proves Conway's Simplicity Theorem directly on Surreal, and computes the all-'+' sign-expansion of ordinals. (8 declarations; Gonshor 1986)

**Sources**: [Gonshor 1986](https://doi.org/10.1017/cbo9780511629143), *An Introduction to the Theory of Surreal Numbers*; [Ehrlich 2001](https://doi.org/10.2307/2695104), *Number systems with simplicity hierarchies: a generalization of Conway's theory of surreal numbers*


### Gonshor Omega-Tower Index Bijection

`PaperLib.SetTheory.Game.SurrealValuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Game/SurrealValuation.lean) · 7 public theorems · 6 definitions · 1,093 lines

This module constructs Gonshor's `ω`-tower index bijection `kruskalIndexOrderIso : {y : Surreal.{u} // 0 < y} ≃o Surreal.{u}` by transfinite simplicity recursion over positive Gonshor sign-expansions, proves the valuation growth inequality `omegaVal y < kruskalIndex y` and surjectivity onto `Surreal.{u}`, and evaluates `kruskalIndex` on positive natural numbers, `ω^1`, and `ω^(-1)`.

**Main definitions**

- `PaperLib.SetTheory.Surreal.kruskalIndex`: Gonshor's `ω`-tower index map on positive surreals.
- `PaperLib.SetTheory.Surreal.kruskalIndexOrderIso`: order isomorphism `{y : Surreal.{u} // 0 < y} ≃o Surreal.{u}`.

**Main results**

- `PaperLib.SetTheory.Surreal.omegaVal_lt_kruskalIndex`: `omegaVal y < kruskalIndex y` for `0 < y`.
- `PaperLib.SetTheory.Surreal.kruskalIndex_strictMono`: `kruskalIndex` is strictly monotone.
- `PaperLib.SetTheory.Surreal.kruskalIndex_surjective`: `kruskalIndex` is surjective onto `Surreal`.
- `PaperLib.SetTheory.Surreal.kruskalIndex_natCast`, `PaperLib.SetTheory.Surreal.kruskalIndex_omega`, `PaperLib.SetTheory.Surreal.kruskalIndex_omegaInv`: explicit values at `n ≥ 1`, `ω^1`, `ω^(-1)`.

**Literature-linked results**

- *theorem, exact match* — Proves omegaVal y &lt; kruskalIndex y, strict monotonicity, surjectivity onto Surreal, and explicit evaluations at n ≥ 1, ω^1, and ω^(-1). (6 declarations; Gonshor 1986)

**Sources**: [Gonshor 1986](https://doi.org/10.1017/cbo9780511629143), *An Introduction to the Theory of Surreal Numbers*


