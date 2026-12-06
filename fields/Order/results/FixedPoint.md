# Fixed Point

Area `PaperLib.Order.FixedPoint` of DeepMind's PaperLib: 7 modules, 405 public theorems, 134 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ApproximationFixpoint/Defs` | 63 | Approximation Spaces, CPO Least Fixpoints, and Consistent Approximators |
| `ApproximationFixpoint/Stable` | 34 | Supported, Kripke–Kleene, Stable, and Well-Founded Fixpoints in AFT |
| `BekicMuCalculus` | 61 | Bekić Simultaneous Fixed Points, Rolling Rules, Modal μ-Calculus, and Emerson–Jutla Evaluation |
| `BourbakiWittPataraia` | 93 | Bourbaki–Witt, Pataraia, Kleene, and Bekić Fixed-Point Theorems |
| `DavisAlternatingFix` | 71 | Davis's Converse, Bekić's Lemma, Rolling Fusion, and Alternating Fixed Points |
| `FixedPointCalculus` | 48 | Fixed-Point Calculus on Complete Lattices |
| `ParkMuCalculus` | 35 | Generated Moore Systems, Knaster–Tarski Formulas, Park μ-Calculus, and Dual Bekić Theory |

### Approximation Spaces, CPO Least Fixpoints, and Consistent Approximators

`PaperLib.Order.FixedPoint.ApproximationFixpoint.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FixedPoint/ApproximationFixpoint/Defs.lean) · 63 public theorems · 20 definitions · 693 lines

This module lays the order-theoretic foundations of Denecker–Marek–Truszczyński **Approximation Fixpoint Theory (AFT)** over lattices and chain-complete partial orders, proved entirely under standard Lean axioms:

1. **CPO Least Fixpoint Theorem (`PaperLib.Order.cpoLfp`)**:
- Every monotone endomap $f : C \to_o C$ on a chain-complete partial order with bottom element (`ChainCompletePartialOrder C`, `OrderBot C`) admits a least pre-fixpoint, which is also its least fixpoint (`PaperLib.Order.isLeast_cpoLfp_le`, `PaperLib.Order.isLeast_cpoLfp`).
- Bridge constructor `PaperLib.Order.IsChainComplete.toChainCompletePartialOrder` from `Order.IsChainComplete`.
2. **Consistent Approximation Spaces (`PaperLib.Order.ConsistentPair`)**:
- Given a preorder or complete lattice $L$, the consistent approximation space $L^c = \{ \langle x, y \rangle \in L \times_{\preceq} L \mid x \le y \}$ inside `ProductBilattice L L`, equipped with the precision partial order $\le_p$, the pointwise truth preorder $\le_\tau$ (`PaperLib.Order.ConsistentPair.trLE`), the bottom element $\langle \bot, \top \rangle$, meets (`SemilatticeInf`), nonempty infima, chain completeness (`ChainCompletePartialOrder`, `Order.IsChainComplete`), and exact diagonal embedding `PaperLib.Order.ConsistentPair.exact`.
3. **Consistent Approximators (`PaperLib.Order.IsExactApproximator`, `PaperLib.Order.IsConsistentApproximator`)**:
- Precision-monotone operators $A : L^c \to_o L^c$ agreeing with an (in general non-monotone) operator $O : L \to L$ on exact pairs $A(x, x) = (O(x), O(x))$, together with coordinatewise monotonicity and antitonicity of `PaperLib.Order.ConsistentPair.lowerEval` and `PaperLib.Order.ConsistentPair.upperEval`, and concrete witnesses on `Bool`.

**Main definitions**

- `PaperLib.Order.IsChainComplete.toChainCompletePartialOrder`, `PaperLib.Order.cpoPrefixSet`, `PaperLib.Order.cpoLfp`: bridge from `Order.IsChainComplete` and least fixpoint operator on chain-complete partial orders with bottom.
- `PaperLib.Order.ConsistentPair`, `PaperLib.Order.ConsistentPair.trLE`, `PaperLib.Order.ConsistentPair.IsExact`, `PaperLib.Order.ConsistentPair.exact`, `PaperLib.Order.ConsistentPair.chainSup`, `PaperLib.Order.ConsistentPair.instPartialOrder`, `PaperLib.Order.ConsistentPair.instOrderBot`, `PaperLib.Order.ConsistentPair.instSemilatticeInf`, `PaperLib.Order.ConsistentPair.instChainCompletePartialOrder`, `PaperLib.Order.ConsistentPair.instIsChainComplete`: consistent approximation space $L^c$ and its order and completeness structure.
- `PaperLib.Order.IsExactApproximator`, `PaperLib.Order.IsConsistentApproximator`, `PaperLib.Order.ConsistentPair.lowerEval`, `PaperLib.Order.ConsistentPair.upperEval`: consistent approximators and coordinate projections.

**Main results**

- `PaperLib.Order.cpoLfp_le`, `PaperLib.Order.le_cpoLfp`, `PaperLib.Order.map_cpoLfp`, `PaperLib.Order.isFixedPt_cpoLfp`, `PaperLib.Order.isLeast_cpoLfp_le`, `PaperLib.Order.isLeast_cpoLfp`, `PaperLib.Order.cpoLfp_mono`, `PaperLib.Order.cpoLfp_eq_lfp`: CPO least fixpoint theorem and agreement with Knaster–Tarski `OrderHom.lfp`.
- `PaperLib.Order.ConsistentPair.chain_fst_le_snd`, `PaperLib.Order.ConsistentPair.isGLB_sInf_of_nonempty`: chain completeness and nonempty infima in $L^c$.
- `PaperLib.Order.isExactApproximator_iff_exists_isConsistentApproximator`, `PaperLib.Order.ConsistentPair.lowerEval_mono_anti`, `PaperLib.Order.ConsistentPair.upperEval_anti_mono`, `PaperLib.Order.exists_isConsistentApproximator_not_monotone`, `PaperLib.Order.exists_not_isExactApproximator`: characterization of exact/consistent approximators, coordinate monotonicity/antitonicity, and Boolean witnesses.

**Literature-linked results**

- *theorem, exact match* — Markowsky's CPO least fixpoint theorem for monotone operators (without assuming complete-lattice infima) and agreement with Tarski's lfp on complete lattices. (6 declarations; Markowsky 1976; Tarski 1955)
- *theorem, exact match* — Chain-completeness of L^c under precision order, monotone/antitone properties of coordinate evaluators, and characterization of operators admitting consistent approximators. (10 declarations; Denecker, Marek & Truszczyński 2002; Charalambidis, Rondogiannis & Symeonidou 2018)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Markowsky 1976](https://doi.org/10.1007/bf02485815), *Chain-complete posets and directed sets with applications*; [Tarski 1955](https://doi.org/10.2140/pjm.1955.5.285), *A lattice-theoretical fixpoint theorem and its applications*; [Denecker, Marek & Truszczyński 2002](https://doi.org/10.48550/arxiv.cs/0205014), *Ultimate approximations in nonmonotonic knowledge representation systems*; [Charalambidis, Rondogiannis & Symeonidou 2018](https://doi.org/10.1017/s1471068418000108), *Approximation Fixpoint Theory and the Well-Founded Semantics of Higher-Order Logic Programs*


### Supported, Kripke–Kleene, Stable, and Well-Founded Fixpoints in AFT

`PaperLib.Order.FixedPoint.ApproximationFixpoint.Stable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FixedPoint/ApproximationFixpoint/Stable.lean) · 34 public theorems · 16 definitions · 889 lines

This module completes the core machinery of Denecker–Marek–Truszczyński **Approximation Fixpoint Theory (AFT)** on the consistent approximation space `PaperLib.Order.ConsistentPair L` over a complete lattice `L`:

1. **Supported and Kripke–Kleene Fixpoints (`PaperLib.Order.IsSupportedFixpoint`, `PaperLib.Order.kripkeKleeneFixpoint`)**:
- Every $\le_p$-monotone operator $A : L^c \to_o L^c$ admits a $\le_p$-least fixpoint (and $\le_p$-least pre-fixpoint) `PaperLib.Order.kripkeKleeneFixpoint A` via `PaperLib.Order.cpoLfp`.
2. **Stable Fixpoints and Exact Criterion (`PaperLib.Order.IsStableFixpoint`)**:
- A consistent pair $\langle x, y \rangle \in L^c$ is a stable fixpoint of $A$ when $A\langle x, y \rangle = \langle x, y \rangle$ and $x, y$ are respectively the least pre-fixpoints of $A_1(\cdot, y)$ on $[\bot, y]$ and $A_2(x, \cdot)$ on $[x, \top]$.
- Interval invariance (`PaperLib.Order.lowerEval_le_of_le_map`, `PaperLib.Order.le_upperEval_of_le_map`), bundled `OrderHom.lfp` characterization (`PaperLib.Order.isStableFixpoint_iff_lfp`), and exact stable fixpoint characterization (`PaperLib.Order.isStableFixpoint_exact_iff`).
3. **Well-Founded Fixpoint (`PaperLib.Order.wellFoundedFixpoint`)**:
- Every exact approximator $A : L^c \to_o L^c$ on a complete lattice admits a unique $\le_p$-least stable fixpoint `PaperLib.Order.wellFoundedFixpoint A hA` (`PaperLib.Order.isLeast_isStableFixpoint_wellFoundedFixpoint`), above the Kripke–Kleene fixpoint (`PaperLib.Order.kripkeKleeneFixpoint_le_wellFoundedFixpoint`), constructed via Bourbaki–Witt under standard Lean axioms.
4. **Separating Finite Witnesses**:
- Concrete finite operators on `Bool` and `Fin 2 → Bool` separating the Kripke–Kleene, well-founded, and two-valued exact stable fixpoint semantics.

**Main declarations**

- `PaperLib.Order.IsSupportedFixpoint`, `PaperLib.Order.kripkeKleeneFixpoint`, `PaperLib.Order.map_kripkeKleeneFixpoint`, `PaperLib.Order.kripkeKleeneFixpoint_le`, `PaperLib.Order.isLeast_isSupportedFixpoint_kripkeKleeneFixpoint`, `PaperLib.Order.isLeast_kripkeKleeneFixpoint_le`: supported and Kripke–Kleene fixpoints.
- `PaperLib.Order.IsStableFixpoint`, `PaperLib.Order.lowerStableRevision`, `PaperLib.Order.upperStableRevision`, `PaperLib.Order.lowerIntervalOp`, `PaperLib.Order.upperIntervalOp`, `PaperLib.Order.lowerEval_le_of_le_map`, `PaperLib.Order.le_upperEval_of_le_map`, `PaperLib.Order.isStableFixpoint_iff_revisions`, `PaperLib.Order.isStableFixpoint_iff_lfp`, `PaperLib.Order.isStableFixpoint_exact_iff`: stable fixpoints and their `OrderHom.lfp` and exact characterizations.
- `PaperLib.Order.wellFoundedFixpoint`, `PaperLib.Order.isStableFixpoint_wellFoundedFixpoint`, `PaperLib.Order.wellFoundedFixpoint_le`, `PaperLib.Order.isLeast_isStableFixpoint_wellFoundedFixpoint`, `PaperLib.Order.kripkeKleeneFixpoint_le_wellFoundedFixpoint`: existence and leastness of the well-founded fixpoint.
- `PaperLib.Order.idApproxBool`, `PaperLib.Order.kripkeKleene_lt_wellFounded_id`, `PaperLib.Order.notApproxBool`, `PaperLib.Order.wellFounded_eq_bot_not`, `PaperLib.Order.coupledNotApprox`, `PaperLib.Order.exists_two_exact_stableFixpoints_coupledNot`: finite separating witnesses.

**Literature-linked results**

- *theorem, exact match* — Existence and precision-leastness of the Kripke–Kleene fixpoint among supported fixpoints and pre-fixpoints in L^c. (3 declarations; Denecker, Marek & Truszczyński 2002; Charalambidis, Rondogiannis & Symeonidou 2018)
- *theorem, exact match* — Denecker–Marek–Truszczyński theorems that the well-founded fixpoint is the unique precision-least stable fixpoint, refines the Kripke–Kleene fixpoint, and admits multiple exact stable extensions on coupled negation. (10 declarations; Denecker, Marek & Truszczyński 2002; Charalambidis, Rondogiannis & Symeonidou 2018)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Denecker, Marek & Truszczyński 2002](https://doi.org/10.48550/arxiv.cs/0205014), *Ultimate approximations in nonmonotonic knowledge representation systems*; [Charalambidis, Rondogiannis & Symeonidou 2018](https://doi.org/10.1017/s1471068418000108), *Approximation Fixpoint Theory and the Well-Founded Semantics of Higher-Order Logic Programs*


### Bekić Simultaneous Fixed Points, Rolling Rules, Modal μ-Calculus, and Emerson–Jutla Evaluation

`PaperLib.Order.FixedPoint.BekicMuCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FixedPoint/BekicMuCalculus.lean) · 61 public theorems · 30 definitions · 1,398 lines

This module develops fixed-point calculus on complete lattices and complete Boolean algebras together with Kozen's modal μ-calculus and Emerson–Jutla's parity-game evaluation theorem, all proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Order.FixedPoint.bekicInnerLfp`, `PaperLib.Order.FixedPoint.bekicReducedLfp`, `PaperLib.Order.FixedPoint.bekicInnerLfpFst`, `PaperLib.Order.FixedPoint.bekicReducedLfpSnd`, `PaperLib.Order.FixedPoint.bekicInnerGfp`, `PaperLib.Order.FixedPoint.bekicReducedGfp`: inner and reduced unary operators for simultaneous least and greatest fixed-point elimination on product complete lattices.
- `PaperLib.Order.FixedPoint.diagHom`, `PaperLib.Order.FixedPoint.curryLfp`, `PaperLib.Order.FixedPoint.curryGfp`: diagonal and curried fixed-point operators.
- `PaperLib.Order.FixedPoint.complDualOp`: complement-dual monotone operator `x ↦ (f xᶜ)ᶜ` on a complete Boolean algebra.
- `PaperLib.Order.FixedPoint.KripkeFrame`, `PaperLib.Order.FixedPoint.MuFormula`, `PaperLib.Order.FixedPoint.envUpdate`, `PaperLib.Order.FixedPoint.evalFormulaHom`, `PaperLib.Order.FixedPoint.evalFormula`, `PaperLib.Order.FixedPoint.dualFormula`, `PaperLib.Order.FixedPoint.alternationDepthAux`, `PaperLib.Order.FixedPoint.alternationDepth`: Kripke frames, positive-normal-form modal μ-calculus formulas, denotational semantics, syntactic De Morgan duality, and alternation depth.
- `PaperLib.Order.FixedPoint.cpreEve`, `PaperLib.Order.FixedPoint.cpreAdam`, `PaperLib.Order.FixedPoint.parityMuBody`, `PaperLib.Order.FixedPoint.parityMuEvalAuxHom`, `PaperLib.Order.FixedPoint.parityMuEvalAux`, `PaperLib.Order.FixedPoint.parityMuEval`: controllable predecessors and alternating `ν`/`μ` parity-game evaluation.

**Main results**

- `PaperLib.Order.FixedPoint.bekicLemma_simultaneousLfp_nestedElimination`, `PaperLib.Order.FixedPoint.bekicLemma_simultaneousLfp_symm`, `PaperLib.Order.FixedPoint.bekicLemma_simultaneousGfp_nestedElimination`: Bekić elimination reducing simultaneous least and greatest fixed points on `L × M` to nested unary fixed points via Park induction and coinduction.
- `PaperLib.Order.FixedPoint.rollingRule_lfp`, `PaperLib.Order.FixedPoint.rollingRule_gfp`, `PaperLib.Order.FixedPoint.diagonalRule_lfp`, `PaperLib.Order.FixedPoint.diagonalRule_gfp`, `PaperLib.Order.FixedPoint.unfoldRule_lfp`, `PaperLib.Order.FixedPoint.unfoldRule_gfp`, `PaperLib.Order.FixedPoint.squareRule_lfp`, `PaperLib.Order.FixedPoint.squareRule_gfp`, `PaperLib.Order.FixedPoint.iterateRule_lfp`, `PaperLib.Order.FixedPoint.galoisFusion_lfp`, `PaperLib.Order.FixedPoint.galoisFusion_gfp`, `PaperLib.Order.FixedPoint.rollingDiagonalRule_muComposition_shift_simp`: rolling, diagonal, unfolding/shift, squaring, positive-iterate, and Galois fusion laws.
- `PaperLib.Order.FixedPoint.complDualOp_lfp`, `PaperLib.Order.FixedPoint.complDualOp_gfp`, `PaperLib.Order.FixedPoint.lfpApprox_complDualOp_compl`, `PaperLib.Order.FixedPoint.gfpApprox_complDualOp_compl`, `PaperLib.Order.FixedPoint.iterate_card_bot_eq_lfp`, `PaperLib.Order.FixedPoint.iterate_card_top_eq_gfp`: De Morgan duality for fixed points and transfinite ordinal approximants, and finite-lattice stabilization bounds.
- `PaperLib.Order.FixedPoint.evalFormula_dualFormula`, `PaperLib.Order.FixedPoint.alternationDepth_dualFormula`: semantic De Morgan duality and alternation-depth invariance for Kozen's modal μ-calculus.
- `PaperLib.Order.FixedPoint.emersonJutla_parityMuEval_iff_eveWinsFrom`, `PaperLib.Order.FixedPoint.emersonJutla_positionalDeterminacy`, `PaperLib.Order.FixedPoint.alternatingMuNu_deMorganDual_parityApproximants`: Emerson–Jutla evaluation equivalence `v ∈ parityMuEval G d ↔ G.EveWinsFrom v`, uniform positional determinacy for sink-free parity games, and unified alternating `μ`/`ν` duality.

**Literature-linked results**

- *theorem, exact match* — Bekić's lemma reducing simultaneous least and greatest fixed points on product complete lattices to nested unary fixed points. (2 declarations; Bekić 1984)
- *theorem, close match* — Rolling, diagonal, squaring, and iteration laws of equational fixed-point calculus. (6 declarations; Bloom & Ésik 1993)
- *theorem, exact match* — Emerson–Jutla parity-game evaluation theorem, positional determinacy, and alternating μ/ν parity approximants. (3 declarations; Wilke 2001)

**Sources**: [Bekić 1984](https://doi.org/10.1007/bfb0048939), *Definable operations in general algebras, and the theory of automata and flowcharts*; [Bloom & Ésik 1993](https://doi.org/10.1007/978-3-642-78034-9), *Iteration Theories*; [Kozen 1983](https://doi.org/10.1016/0304-3975(82)90125-6), *Results on the propositional μ-calculus*; [Wilke 2001](https://doi.org/10.36045/bbms/1102714178), *Alternating tree automata, parity games, and modal μ-calculus*; [Arnold & Niwiński 2001](https://doi.org/10.1016/s0049-237x(01)x8001-4), *Rudiments of μ-Calculus*


### Bourbaki–Witt, Pataraia, Kleene, and Bekić Fixed-Point Theorems

`PaperLib.Order.FixedPoint.BourbakiWittPataraia` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FixedPoint/BourbakiWittPataraia.lean) · 93 public theorems · 21 definitions · 1,478 lines

This module develops order-theoretic fixed-point theory on chain-complete and directed-complete partial orders (ccpos and dcpos), unifying the Bourbaki–Witt theorem (without Zorn's lemma), Pataraia's lemma and fixed-point theorem, Kleene `ω`-Scott-continuous iteration, and Bekić's bisection lemma with concrete witnesses on `Set ℕ` and `Set ℕ × Set ℕ`. All proofs use standard Lean axioms (and the `CompletePartialOrder` Pataraia constructions use no choice).

**Main definitions**

- `PaperLib.Order.FixedPoint.IsInflationary`, `PaperLib.Order.FixedPoint.IsDeflationary`: inflationary and deflationary self-maps.
- `PaperLib.Order.FixedPoint.chainCompletePartialOrderOfIsChainComplete`: `ChainCompletePartialOrder` structure induced by `Order.IsChainComplete`.
- `PaperLib.Order.FixedPoint.monotoneInflationarySet`, `PaperLib.Order.FixedPoint.pataraiaGreatestInflationaryCPO`, `PaperLib.Order.FixedPoint.pataraiaGreatestInflationary`: greatest monotone inflationary endomap on a `CompletePartialOrder` (choice-free) and on a dcpo.
- `PaperLib.Order.FixedPoint.pataraiaLfp`, `PaperLib.Order.FixedPoint.pataraiaGfp`: monotone least and greatest fixed-point operators on pointed dcpos and co-pointed co-dcpos.
- `PaperLib.Order.FixedPoint.kleeneIter`, `PaperLib.Order.FixedPoint.kleeneChain`, `PaperLib.Order.FixedPoint.orderHomDirectedSup`: Kleene iterates `f^[n] ⊥`, ascending `ω`-chain, and pointwise directed supremum of order homomorphisms.
- `PaperLib.Order.FixedPoint.bekicParamSnd`, `PaperLib.Order.FixedPoint.bekicSndLfp`, `PaperLib.Order.FixedPoint.bekicReducedFst` (and symmetric `bekicParamFst`, `bekicFstLfp`, `bekicReducedSnd`): parameterized slice, inner least fixed-point, and reduced endomaps for Bekić bisection.

**Main results**

- `PaperLib.Order.FixedPoint.bourbakiWitt_inflationary_fixedPoint`, `PaperLib.Order.FixedPoint.bourbakiWitt_inflationary_fixedPoint_of_isChainComplete`, `PaperLib.Order.FixedPoint.bourbakiWitt_deflationary_fixedPoint`: Bourbaki–Witt fixed-point theorems above or below a base point.
- `PaperLib.Order.FixedPoint.bourbakiWitt_inflationary_leastFixedPoint_above`, `PaperLib.Order.FixedPoint.bourbakiWitt_deflationary_greatestFixedPoint_below`: least pre-fixed / fixed point above `a` and dual greatest post-fixed / fixed point below `a` for monotone maps (with `Order.IsChainComplete` variants).
- `PaperLib.Order.FixedPoint.isGreatest_pataraiaGreatestInflationaryCPO`, `PaperLib.Order.FixedPoint.pataraiaGreatestInflationaryCPO_common_fixedPoint`, `PaperLib.Order.FixedPoint.isGreatest_pataraiaGreatestInflationary`, `PaperLib.Order.FixedPoint.pataraia_common_fixedPoint`: Pataraia's lemma showing the greatest monotone inflationary endomap yields common fixed points.
- `PaperLib.Order.FixedPoint.pataraia_monotone_cpo_leastFixedPoint`, `PaperLib.Order.FixedPoint.pataraia_monotone_dcpo_leastFixedPoint`, `PaperLib.Order.FixedPoint.pataraia_monotone_dcpo_greatestFixedPoint`: Pataraia's least and greatest fixed-point theorems (choice-free on `CompletePartialOrder`), with induction (`pataraiaLfp_induction`), rolling (`pataraiaLfp_comp`, `pataraiaGfp_comp`), and Knaster–Tarski comparison (`pataraiaLfp_le_pataraiaGfp`).
- `PaperLib.Order.FixedPoint.kleene_leastFixedPoint_eq_dirSup`, `PaperLib.Order.FixedPoint.isLeast_kleene_ωSup`, `PaperLib.Order.FixedPoint.kleene_leastFixedPoint_eq_ωSup`, `PaperLib.Order.FixedPoint.pataraiaLfp_directedSup_scottContinuous`: Kleene's `ω`-chain fixed-point theorem and Scott continuity of `pataraiaLfp`.
- `PaperLib.Order.FixedPoint.bekic_simultaneous_leastFixedPoint`, `PaperLib.Order.FixedPoint.bekic_simultaneous_leastFixedPoint_symm`, `PaperLib.Order.FixedPoint.bekic_scottContinuous_kleene`: Bekić's mutual-recursion bisection lemma and its Scott-continuous / Kleene iteration corollary.

**Literature-linked results**

- *theorem, exact match* — Bourbaki–Witt fixed-point theorem for inflationary (and dual deflationary) self-maps on chain-complete partial orders. (3 declarations; Bourbaki 1949)
- *theorem, close match* — Witt's chain-complete proof yielding least/greatest fixed points for monotone inflationary/deflationary self-maps. (2 declarations; Witt 1950)
- *theorem, exact match* — Pataraia's lemma (greatest monotone inflationary endomap on a dcpo) and constructive fixed-point theorem for monotone self-maps. (4 declarations; Escardó 2003)
- *theorem, close match* — Kleene fixed-point theorem computing least fixed points of Scott-continuous maps as ω-chain suprema. (3 declarations; Kleene 1952)
- *theorem, exact match* — Bekić's simultaneous least fixed-point theorem on pointed dcpos. (2 declarations; Bekić 1984)

**Sources**: [Bourbaki 1949](https://doi.org/10.1007/bf02036949), *Sur le théorème de Zorn*; [Witt 1950](https://doi.org/10.1002/mana.3210040138), *Beweisstudien zum Satz von M. Zorn. Herrn Erhard. Schmidt zum 75. Geburtstag gewidmet*; [Escardó 2003](https://doi.org/10.1023/a:1023555514029), *Joins in the Frame of Nuclei*; [Kleene 1952](https://openalex.org/W1483568252), *Introduction to Metamathematics*; [Bekić 1984](https://doi.org/10.1007/bfb0048939), *Definable operations in general algebras, and the theory of automata and flowcharts*; [Markowsky 1976](https://doi.org/10.1007/bf02485815), *Chain-complete posets and directed sets with applications*


### Davis's Converse, Bekić's Lemma, Rolling Fusion, and Alternating Fixed Points

`PaperLib.Order.FixedPoint.DavisAlternatingFix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FixedPoint/DavisAlternatingFix.lean) · 71 public theorems · 33 definitions · 1,365 lines

This module develops four classical pillars of fixed-point theory on lattices under standard Lean axioms:

1. **Anne C. Davis's Converse to Knaster–Tarski (1955)**: a lattice `L` is complete if and only if every monotone self-map `f : L →o L` has a fixed point.
2. **Bekić's Simultaneous Fixed-Point Theorem (1984)**: decomposing least and greatest fixed points on product complete lattices `α × β` into nested one-dimensional fixed points.
3. **Park's Rolling Rule and Plotkin's Strictness Fusion Law**: dinaturality of `lfp`/`gfp` under composition (`parkRollingRule_lfp`, `parkRollingRule_gfp`) and fusion along `sSup`-preserving, `sInf`-preserving, and Galois-adjoint morphisms.
4. **Emerson–Jutla / Kozen Alternating `μ/ν` Fixed Points and Finite Stabilization**: binary alternation inequality `μ x. ν y. F (x, y) ≤ ν y. μ x. F (x, y)` with a strict example on `Set Bool`, `d`-level nested alternating fixed points, parity-rank collapse, and exact finite-lattice stabilization bounds.

**Main definitions**

- `PaperLib.Order.FixedPoint.Lattice.IsCompleteLattice`: lattice completeness predicate requiring least upper bounds and greatest lower bounds for all subsets.
- `PaperLib.Order.FixedPoint.Lattice.completeLatticeOfFixedPointProp`: `CompleteLattice` instance constructed from the monotone fixed-point property via Davis's theorem.
- `PaperLib.Order.FixedPoint.Lattice.bekicReducedFst`, `bekicReducedSnd`, `bekicReducedFstGfp`, `bekicReducedSndGfp`: reduced coordinate operators for Bekić's least and greatest fixed-point decompositions.
- `PaperLib.Order.FixedPoint.Lattice.alternatingMuNu`, `alternatingNuMu`: binary alternating fixed points `μ x. ν y. F (x, y)` and `ν y. μ x. F (x, y)`.
- `PaperLib.Order.FixedPoint.Lattice.alternatingFix`, `alternatingIter`, `parityRank`: `d`-level nested alternating fixed points, bounded iteration unroller, and block parity rank.

**Main results**

- `PaperLib.Order.FixedPoint.Lattice.davisTheorem_fixedPointProp_iff_complete`: Davis's converse characterizing complete lattices by the fixed-point property.
- `PaperLib.Order.FixedPoint.Lattice.bekicLemma_simultaneousLeastFixedPoint`, `bekicLemma_simultaneousGreatestFixedPoint`: Bekić's simultaneous `lfp` and `gfp` theorems.
- `PaperLib.Order.FixedPoint.Lattice.parkRollingRule_lfp`, `parkRollingRule_gfp`, `plotkinStrictnessFusion_lfp`, `plotkinStrictnessFusion_gfp`: rolling rule and strictness / Galois fusion laws (`rollingRule_dinaturalFixedPoint_fusion`).
- `PaperLib.Order.FixedPoint.Lattice.alternatingMuNu_le_alternatingNuMu`, `isFixedPt_alternatingFix`, `alternatingFix_mono_pol`, `alternatingIter_card_eq_alternatingFix`, `banachMazur_alternatingMuNu_parityRank`: alternation inequality, nested fixed-point verification, and finite-lattice stabilization.

**Literature-linked results**

- *theorem, exact match* — Anne C. Davis's converse to Knaster–Tarski: a lattice is complete iff every monotone self-map has a fixed point. (2 declarations; Davis 1955)
- *theorem, exact match* — Bekić's simultaneous least and greatest fixed-point theorems on product complete lattices. (2 declarations; Bekić 1984)
- *theorem, close match* — Park's rolling rule and strictness/Galois fusion laws for extremal fixed points. (5 declarations; Bloom & Ésik 1993)
- *theorem, close match* — Alternating μ/ν fixed-point hierarchy, alternation inequality, parity rank, and finite-lattice stabilization. (4 declarations; Arnold & Niwiński 2001)

**Sources**: [Davis 1955](https://doi.org/10.2140/pjm.1955.5.311), *A characterization of complete lattices*; [Bekić 1984](https://doi.org/10.1007/bfb0048939), *Definable operations in general algebras, and the theory of automata and flowcharts*; [Bloom & Ésik 1993](https://doi.org/10.1007/978-3-642-78034-9), *Iteration Theories*; [Arnold & Niwiński 2001](https://doi.org/10.1016/s0049-237x(01)x8001-4), *Rudiments of μ-Calculus*; [Cousot & Cousot 1979](https://doi.org/10.2140/pjm.1979.82.43), *Constructive versions of Tarski’s fixed point theorems*


### Fixed-Point Calculus on Complete Lattices

`PaperLib.Order.FixedPoint.FixedPointCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FixedPoint/FixedPointCalculus.lean) · 48 public theorems · 5 definitions · 487 lines

This module provides unbundled least and greatest fixed-point operators `PaperLib.Order.lfp`, `PaperLib.Order.gfp`, and polarity-indexed `PaperLib.Order.fix` on arbitrary self-maps of a complete lattice, together with the full equational fixed-point calculus (computation, constant, rolling, square, monotonicity, diagonal, unfolding, solve, and Beki\v{c} identities) and mixed-sign fixed-point inequalities (including the Beki\v{c} inequalities) and strictness witnesses.

**Main declarations**

- `PaperLib.Order.FixSign`: binary fixed-point polarity (`mu` for least, `nu` for greatest) with involution `PaperLib.Order.FixSign.dual`.
- `PaperLib.Order.lfp`, `PaperLib.Order.gfp`, `PaperLib.Order.fix`: unbundled extremal fixed-point operators on a complete lattice, with induction principles (`PaperLib.Order.lfp_le`, `PaperLib.Order.le_gfp`), unconditional monotonicity (`PaperLib.Order.lfp_mono`, `PaperLib.Order.gfp_mono`, `PaperLib.Order.fix_mono`), order duality (`PaperLib.Order.lfp_toDual`, `PaperLib.Order.gfp_toDual`, `PaperLib.Order.fix_toDual`), and bridges to `OrderHom.lfp` and `OrderHom.gfp`.
- **Equational fixed-point calculus**: `PaperLib.Order.apply_fix`, `PaperLib.Order.fix_const`, `PaperLib.Order.fix_comp`, `PaperLib.Order.fix_comp_self`, `PaperLib.Order.fix_diag`, `PaperLib.Order.fix_unfold`, `PaperLib.Order.fix_solve`, and `PaperLib.Order.fix_bekic` (plus `lfp` and `gfp` specializations where convenient).
- **Mixed-sign inequalities and strictness**: `PaperLib.Order.lfp_le_gfp`, `PaperLib.Order.lfp_id_le`, `PaperLib.Order.le_gfp_id`, `PaperLib.Order.lfp_gfp_le_gfp_lfp`, `PaperLib.Order.lfp_bekic_le`, `PaperLib.Order.gfp_bekic_ge`, and strict-inequality witnesses `PaperLib.Order.lfp_id_lt_gfp_id_bool`, `PaperLib.Order.lfp_gfp_lt_gfp_lfp_prod_bool`, and `PaperLib.Order.lfp_bekic_lt_bool`.

**Literature-linked results**

- *theorem, exact match* — Knaster–Tarski least and greatest fixed-point computation and induction rules on complete lattices. (5 declarations; Tarski 1955)
- *theorem, close match* — Bekić simultaneous fixed-point identity and mixed-polarity Bekić inequalities. (3 declarations; Bekić 1984)
- *theorem, close match* — Equational fixed-point calculus laws (constant, square, diagonal, unfolding, and solve rules). (5 declarations; Bloom & Ésik 1993)

**Sources**: [Tarski 1955](https://doi.org/10.2140/pjm.1955.5.285), *A lattice-theoretical fixpoint theorem and its applications*; [Bekić 1984](https://doi.org/10.1007/bfb0048939), *Definable operations in general algebras, and the theory of automata and flowcharts*; [Bloom & Ésik 1993](https://doi.org/10.1007/978-3-642-78034-9), *Iteration Theories*; [Arnold & Niwiński 2001](https://doi.org/10.1016/s0049-237x(01)x8001-4), *Rudiments of μ-Calculus*


### Generated Moore Systems, Knaster–Tarski Formulas, Park μ-Calculus, and Dual Bekić Theory

`PaperLib.Order.FixedPoint.ParkMuCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FixedPoint/ParkMuCalculus.lean) · 35 public theorems · 9 definitions · 709 lines

Building on the canonical Moore-family (`PaperLib.OrderTheory.ClosureModular`) and Bourbaki–Witt / Pataraia (`PaperLib.Order.FixedPoint`) foundations, this module develops generated Moore families, the order isomorphism `c.Closeds ≃o Function.fixedPoints c`, Knaster–Tarski complete-lattice formulas on fixed points, Park's μ-calculus rolling, diagonal, and fusion rules, the dual greatest-fixed-point Bekić decomposition on product co-dcpos, and concrete non-vacuity and separation witnesses on `Set (Fin 3)` and `Set ℕ`. All proofs use standard Lean axioms.

**Main definitions**

- `PaperLib.Order.FixedPoint.mooreSystemGenerated`: smallest Moore family containing a subset `S : Set α`.
- `PaperLib.Order.FixedPoint.closedsEquivFixedPoints`: order isomorphism `c.Closeds ≃o Function.fixedPoints c` for a closure operator `c`.
- `PaperLib.Order.FixedPoint.diagMap`, `PaperLib.Order.FixedPoint.innerSlice`, `PaperLib.Order.FixedPoint.curryPataraiaLfp`, `PaperLib.Order.FixedPoint.curryPataraiaGfp`: diagonal restriction, inner slice, and curried least and greatest fixed-point maps for Park's μ-calculus.
- `PaperLib.Order.FixedPoint.instIsDirectedCompleteProdDual`, `PaperLib.Order.FixedPoint.bekicSndGfp`, `PaperLib.Order.FixedPoint.bekicReducedFstGfp`: scoped co-directed completeness on `(P × Q)ᵒᵈ` and dual parameterized / reduced operators for greatest-fixed-point Bekić decomposition.

**Main results**

- `PaperLib.Order.FixedPoint.isMooreFamily_mooreSystemGenerated`, `PaperLib.Order.FixedPoint.subset_mooreSystemGenerated`, `PaperLib.Order.FixedPoint.mooreSystemGenerated_minimal`, `PaperLib.Order.FixedPoint.mooreSystemGenerated_eq_self`, `PaperLib.Order.FixedPoint.mooreSystemGenerated_mono`: closure, minimality, idempotence, and monotonicity of `mooreSystemGenerated`.
- `PaperLib.Order.FixedPoint.pataraia_dcpo_monotone_leastFixedPoint`, `PaperLib.Order.FixedPoint.bourbakiWitt_chainComplete_inflationaryFix`: recalls of Pataraia's dcpo fixed-point theorem and the Bourbaki–Witt fixed-point theorem.
- `PaperLib.Order.FixedPoint.coe_bot_fixedPoints_eq_pataraiaLfp`, `PaperLib.Order.FixedPoint.coe_top_fixedPoints_eq_pataraiaGfp`, `PaperLib.Order.FixedPoint.isLeast_coe_sSup_fixedPoints`, `PaperLib.Order.FixedPoint.coe_sSup_fixedPoints_eq_pataraiaLfp`, `PaperLib.Order.FixedPoint.isGreatest_coe_sInf_fixedPoints`, `PaperLib.Order.FixedPoint.coe_sInf_fixedPoints_eq_pataraiaGfp`, `PaperLib.Order.FixedPoint.coe_sup_fixedPoints_eq_pataraiaLfp`, `PaperLib.Order.FixedPoint.coe_inf_fixedPoints_eq_pataraiaGfp`: Knaster–Tarski extrema, `sSup`, `sInf`, `⊔`, and `⊓` formulas in `Function.fixedPoints f`.
- `PaperLib.Order.FixedPoint.park_rolling_rule`, `PaperLib.Order.FixedPoint.park_rolling_rule_gfp`, `PaperLib.Order.FixedPoint.park_diagonal_rule`, `PaperLib.Order.FixedPoint.park_diagonal_rule_gfp`: Park's μ-calculus rolling and diagonal identities for least and greatest fixed points.
- `PaperLib.Order.FixedPoint.park_fusion_le`, `PaperLib.Order.FixedPoint.park_fusion_ge`, `PaperLib.Order.FixedPoint.park_fusion_eq_of_scottContinuous`, `PaperLib.Order.FixedPoint.park_fusion_eq_of_galoisConnection`: Park's fusion inequalities and Scott-continuous / Galois-adjoint fusion rules.
- `PaperLib.Order.FixedPoint.bekic_mutualLeastFixedPoint_decomposition`, `PaperLib.Order.FixedPoint.bekic_mutualGreatestFixedPoint_decomposition`: Bekić mutual least and greatest fixed-point decompositions.

**Literature-linked results**

- *theorem, close match* — Pataraia's fixed-point theorem on pointed dcpos. (1 declaration; Escardó 2003)
- *theorem, close match* — Bourbaki–Witt fixed-point theorem for inflationary self-maps on chain-complete posets. (1 declaration; Bourbaki 1949)
- *theorem, exact match* — Knaster–Tarski complete lattice structure of the fixed-point set of a monotone endomap. (2 declarations; Tarski 1955)
- *theorem, close match* — Rolling, diagonal, and Scott-continuous / Galois-adjoint fusion rules of μ-calculus on dcpos. (6 declarations; Bloom & Ésik 1993)
- *theorem, exact match* — Bekić mutual least and greatest fixed-point decompositions. (2 declarations; Bekić 1984)

**Sources**: [Escardó 2003](https://doi.org/10.1023/a:1023555514029), *Joins in the Frame of Nuclei*; [Bourbaki 1949](https://doi.org/10.1007/bf02036949), *Sur le théorème de Zorn*; [Tarski 1955](https://doi.org/10.2140/pjm.1955.5.285), *A lattice-theoretical fixpoint theorem and its applications*; [Bloom & Ésik 1993](https://doi.org/10.1007/978-3-642-78034-9), *Iteration Theories*; [Bekić 1984](https://doi.org/10.1007/bfb0048939), *Definable operations in general algebras, and the theory of automata and flowcharts*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


