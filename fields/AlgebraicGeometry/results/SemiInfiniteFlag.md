# Semi Infinite Flag

Area `PaperLib.AlgebraicGeometry.SemiInfiniteFlag` of DeepMind's PaperLib: 18 modules, 401 public theorems, 183 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlcoveWeightModule` | 7 | Alcove-Path Weight-Module Construction for Semi-Infinite Flag $K$-Theory |
| `Basic` | 49 | Semi-Infinite Flag Manifolds: $K$-Group Basis, Twist-Shift Operators, and Quantum Walks |
| `BraidCancel` | 23 | Type $A_2$ Yang–Baxter Transformation: Case 4 / Case 6 Same-Path Cancellation |
| `BraidCases` | 29 | Type $A_2$ Yang–Baxter Transformation: Local Window Engine and Window-Strata Bijections |
| `BraidInvariance` | 4 | Global Yang–Baxter Invariance of Alcove-Path Walk Sums |
| `BraidSplit` | 4 | Type $A_2$ Yang–Baxter Invariance: Two-Step Window Case (Case 5) |
| `BraidSplitAux` | 21 | Type $A_2$ Yang–Baxter Transformation: Level Relations and Window Helpers |
| `BraidSurviving` | 5 | Type $A_2$ Yang–Baxter Transformation: Case 4 / Case 6 Surviving Bijection |
| `DecoratedWalk` | 79 | Decorated Quantum Walks for Alcove-Path Inverse $K$-Chevalley Sums |
| `DeletionInvariance` | 5 | Deletion Invariance of Alcove-Path Walk Sums |
| `DeletionMap` | 47 | Deletion Reduction Map for Decorated Quantum Walks |
| `KNOS` | 29 | KNOS Combinatorics for Minuscule Inverse $K$-Chevalley Formulas |
| `MinusculeComparison` | 1 | Comparison of KNOS and Alcove-Path Decorated Walk Sums |
| `MinusculeWalk` | 19 | Minuscule Orbits and Minuscule Reduced Alcove Paths |
| `OrthogonalBraid` | 24 | Type $A_1 \times A_1$ Yang–Baxter Invariance |
| `RationalBaseChange` | 9 | Rational Base-Change Comparison for Semi-Infinite Flag Combinatorics |
| `RationalTransport` | 5 | Rational-Model Transport for Semi-Infinite Flag Weight Modules |
| `WalkConcat` | 41 | Concatenation of Decorated Quantum Walks and `twistShift` Factorization |

### Alcove-Path Weight-Module Construction for Semi-Infinite Flag $K$-Theory

`PaperLib.AlgebraicGeometry.SemiInfiniteFlag.AlcoveWeightModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SemiInfiniteFlag/AlcoveWeightModule.lean) · 7 public theorems · 3 definitions · 606 lines

Constructs unconditionally (under standard Lean axioms) the `WeightGroupAlgebra P`-module structure on `SemiInfKGroup P` satisfying `IsScalarTower`, `twistShift`-equivariance, the full alcove-path inverse $K$-Chevalley formula, and the Kouno–Naito–Orr–Sagaki minuscule formula on every finite irreducible reduced crystallographic simply-laced root system `(P, b)` over an Archimedean linearly ordered field `R`:

1. **Global alcove-path independence**: combining `DeletionInvariance`, `BraidInvariance`, and `AlcovePath.reflTransGen_ybdMove_isAlcovePath_of_isReducedAlcovePath` yields `walkSum_eq_of_isAlcovePath`, showing `walkSum P b λ hλ Γ w` is independent of `Γ ∈ AP(λ)`.
2. **Ordered-field alcove weight module**: the `twistShift`-equivariant operators `walkActionOp` defined via `walkSum` assemble into `orderedSimplyLacedWeightModule` satisfying `IsScalarTower`, `twistShift`-equivariance, the full alcove-path formula (including on type `E₈`), and the KNOS minuscule formula.
3. **Uniqueness off `E₈`**: `existsUnique_weightModule_of_isSimplyLaced` proves that when `classifiedDynkinType b ≠ .E8`, this module is uniquely determined by scalar compatibility, `twistShift`-equivariance, and the KNOS minuscule formula.

**Main declarations**

- `RootPairing.SemiInfiniteFlag.walkSum_eq_of_isAlcovePath`
- `RootPairing.SemiInfiniteFlag.orderedSimplyLacedWeightModule`, `orderedSimplyLacedWeightModule_isScalarTower`, `orderedSimplyLacedWeightModule_twistShift`, `orderedSimplyLacedWeightModule_walkSum`, `orderedSimplyLacedWeightModule_knos`, `orderedSimplyLacedWeightModule_nontrivial_of_ne_zero`
- `RootPairing.SemiInfiniteFlag.existsUnique_weightModule_of_isSimplyLaced`

**Sources**: [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; Bourbaki 2002, *Lie Groups and Lie Algebras: Chapters 4–6*; [Lenart & Lubovsky 2014](https://doi.org/10.1007/s10801-014-0552-3), *A generalization of the alcove model and its applications*; [Lenart, Naito, Orr & Sagaki 2023](https://doi.org/10.1016/j.aim.2023.109037), *Inverse K-Chevalley formulas for semi-infinite flag manifolds, II: Arbitrary weights in ADE type*; [Kato, Naito & Sagaki 2020](https://doi.org/10.1215/00127094-2020-0015), *Equivariant K-theory of semi-infinite flag manifolds and the Pieri–Chevalley formula*; [Kouno, Naito, Orr & Sagaki 2021](https://doi.org/10.1017/fms.2021.45), *Inverse K-Chevalley formulas for semi-infinite flag manifolds, I: minuscule weights in ADE type*


### Semi-Infinite Flag Manifolds: $K$-Group Basis, Twist-Shift Operators, and Quantum Walks

`PaperLib.AlgebraicGeometry.SemiInfiniteFlag.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SemiInfiniteFlag/Basic.lean) · 49 public theorems · 13 definitions · 532 lines

Flags: 1 formalization caveat

Under standard Lean axioms, foundational algebraic and combinatorial structures for the $(H \times \mathbb{C}^*)$-equivariant $K$-group $\mathbf{K} \subset K_{H \times \mathbb{C}^*}(\mathbf{Q}_G^{\mathrm{rat}})$ of the semi-infinite flag manifold associated with a finite crystallographic reduced root system `(P, b)`:

1. **Integral pairing & root-to-coroot bilinear form**: `intPairing`, `weylGroup_smul_mem_rootSpan`, `rootToCorootEquiv`, `intForm`, symmetry `intForm_comm`, evenness `even_intForm_self`, and Weyl invariance `intForm_weylGroup_smul` in simply-laced types.
2. **Quantum walks in the quantum Bruhat graph**: `walkEnd`, `IsQuantumWalk`, `QuantumWalk`, and `downStepSet`.
3. **Free $\mathbb{Z}[q^{\pm 1}]$-module $\mathbf{K}$ and equivariant weight algebra**: `SemiInfKGroup`, canonical twisted Schubert line-bundle basis `schubertLineBundle` and untwisted Schubert classes `schubertClass`, the equivariant weight group algebra `WeightGroupAlgebra` with formal exponentials `weightChar`, and the `ℤ[q^{±1}]`-linear shift-and-twist operators `twistShift` satisfying the cocycle law `twistShift_comp`.

**Main declarations**

- `RootPairing.SemiInfiniteFlag.intPairing`, `cast_intPairing`, `intPairing_weylGroup_smul`, `intPairing_root_coroot`, `intPairing_add_left`, `intPairing_add_right`
- `RootPairing.SemiInfiniteFlag.weylGroup_smul_mem_rootSpan`, `rootToCorootEquiv`, `rootToCorootEquiv_mem_corootSpan`, `rootToCorootEquiv_root`, `intForm`, `intForm_comm`, `even_intForm_self`, `intForm_weylGroup_smul`
- `RootPairing.SemiInfiniteFlag.walkEnd`, `IsQuantumWalk`, `QuantumWalk`, `downStepSet`
- `RootPairing.SemiInfiniteFlag.SemiInfKGroup`, `schubertLineBundle`, `schubertClass`, `WeightGroupAlgebra`, `weightChar`, `twistShift`, `twistShift_schubertLineBundle`, `twistShift_schubertClass`, `twistShift_zero`, `twistShift_comp`

**Sources**: [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; Bourbaki 2002, *Lie Groups and Lie Algebras: Chapters 4–6*; [Postnikov 2004](https://doi.org/10.1090/s0002-9939-04-07614-2), *Quantum Bruhat graph and Schubert polynomials*; [Lenart & Postnikov 2007](https://doi.org/10.1093/imrn/rnm038), *Affine Weyl Groups in K-Theory and Representation Theory*; [Lenart & Lubovsky 2014](https://doi.org/10.1007/s10801-014-0552-3), *A generalization of the alcove model and its applications*; [Feigin & Frenkel 1990](https://doi.org/10.1007/bf02097051), *Affine Kac-Moody algebras and semi-infinite flag manifolds*; [Kato 2025](https://doi.org/10.4007/annals.2025.202.3.2), *Loop structure on equivariant K-theory of semi-infinite flag manifolds*


### Type $A_2$ Yang–Baxter Transformation: Case 4 / Case 6 Same-Path Cancellation

`PaperLib.AlgebraicGeometry.SemiInfiniteFlag.BraidCancel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SemiInfiniteFlag/BraidCancel.lean) · 23 public theorems · 17 definitions · 1,301 lines

Window patching constructors, surviving vs canceling predicates, and the same-path sign-reversing involution pairing canceling Case 4 and Case 6 subcases (`4.1↔6.1`, `4.2↔6.2`, `4.5↔6.5`, `4.6↔6.6`) for the type $A_2$ Yang–Baxter transformation `pre ++ [α, α+β, β] ++ suf ↦ pre ++ [β, α+β, α] ++ suf`.

**Main declarations**

- Window patching constructors & round-trips: `ybPatchWs3`, `ybPatchBb3`, `mkThreeStepWalk`, `mkCase4ActiveWalk`, `mkCase4InactiveWalk`
- Surviving and canceling predicates: `IsYBCase46Surviving`, `IsYBCase46Cancel`, `isYBCase4_or_threeStep_iff_surviving_or_cancel`, `not_isYBCase46Surviving_and_cancel`
- Same-path sign-reversing involution: `ybCase46CancelInv`, `ybCase46CancelInv_involutive`, `ybCase46CancelInv_ne`, `ybCase46CancelInv_oppInv`

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Lenart & Lubovsky 2014](https://doi.org/10.1007/s10801-014-0552-3), *A generalization of the alcove model and its applications*; [Lenart & Postnikov 2007](https://doi.org/10.1093/imrn/rnm038), *Affine Weyl Groups in K-Theory and Representation Theory*; [Lenart, Naito, Orr & Sagaki 2023](https://doi.org/10.1016/j.aim.2023.109037), *Inverse K-Chevalley formulas for semi-infinite flag manifolds, II: Arbitrary weights in ADE type*


### Type $A_2$ Yang–Baxter Transformation: Local Window Engine and Window-Strata Bijections

`PaperLib.AlgebraicGeometry.SemiInfiniteFlag.BraidCases` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SemiInfiniteFlag/BraidCases.lean) · 29 public theorems · 25 definitions · 1,487 lines

Local setup, 3-step window invariance engine, and invariant-preserving window-strata bijections (`windowAllStayEquiv`, `windowFirstToLastMoveEquiv`, `windowLastToFirstMoveEquiv`) together with the middle-move and all-move window predicates (`IsWindowMiddleMove`, `IsWindowAllMove`) for the type $A_2$ Yang–Baxter move `pre ++ [α, α+β, β] ++ suf ↦ pre ++ [β, α+β, α] ++ suf` with `⟨α, β^∨⟩ = ⟨β, α^∨⟩ = -1`.

**Main declarations**

- `PaperLib.SemiInfiniteFlag.YBSameInv`, `YBOppInv`, `yangBaxterSeq_three_of_pairingIn_neg_one`, `yangBaxterStep_ybA2`
- `PaperLib.SemiInfiniteFlag.alcoveStepLevels_ybA2_outside`, `alcoveStepLevels_ybA2_window`, `alcoveStepCoLevels_ybA2_outside`, `alcoveStepCoLevels_ybA2_window`
- `PaperLib.SemiInfiniteFlag.ybReplaceWs`, `ybReplaceBb`, `ybWindowSign`, `ybWindowQwt`, `ybWindowQwtCoroot`, `ybWindowWt`, `ybWindowLocalDeg'`, `ybSameInv_of_window`, `ybOppInv_of_window`
- `PaperLib.SemiInfiniteFlag.IsWindowAllStay`, `windowAllStayEquiv`, `windowAllStayEquiv_sameInv`, `IsWindowFirstMove`, `IsWindowLastMove`, `windowFirstToLastMoveEquiv`, `windowFirstToLastMoveEquiv_sameInv`, `windowLastToFirstMoveEquiv`, `windowLastToFirstMoveEquiv_sameInv`
- `PaperLib.SemiInfiniteFlag.IsWindowMiddleMove`, `IsWindowAllMove`

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; Bourbaki 2002, *Lie Groups and Lie Algebras: Chapters 4–6*; [Lenart & Postnikov 2007](https://doi.org/10.1093/imrn/rnm038), *Affine Weyl Groups in K-Theory and Representation Theory*; [Lenart & Lubovsky 2014](https://doi.org/10.1007/s10801-014-0552-3), *A generalization of the alcove model and its applications*; [Lenart, Naito, Orr & Sagaki 2023](https://doi.org/10.1016/j.aim.2023.109037), *Inverse K-Chevalley formulas for semi-infinite flag manifolds, II: Arbitrary weights in ADE type*


### Global Yang–Baxter Invariance of Alcove-Path Walk Sums

`PaperLib.AlgebraicGeometry.SemiInfiniteFlag.BraidInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SemiInfiniteFlag/BraidInvariance.lean) · 4 public theorems · 4 definitions · 979 lines

Assembles the simply-laced Yang–Baxter invariance of alcove-path decorated walk sums under standard Lean axioms:

1. **Simply-laced `(YB)` dichotomy**: any `AlcovePath.YangBaxterStep` on a root pairing with symmetric `P.pairingIn ℤ` has pairing `0` (length `2`, `[α, β] ↦ [β, α]`) or `-1` (length `3`, `[α, s_α(β), β] ↦ [β, s_α(β), α]`).
2. **Global Yang–Baxter theorem**:
- `exists_yangBaxter_A2_equiv_and_involution`: patches Cases 1, 2–3, 5, and 4/6 into a single `S₁ ≃ S₂` preserving all six invariants and fixed-point-free sign-reversing involutions on `S₁ᶜ` and `S₂ᶜ`.
- `exists_yangBaxter_equiv_and_involution`: unified bijection and involutions for arbitrary `AlcovePath.YangBaxterStep P Γ Ξ`.
- `walkSum_eq_of_yangBaxterStep`: invariance of `walkSum` under any simply-laced `(YB)` move.

**Main declarations**

- `RootPairing.SemiInfiniteFlag.pairingIn_eq_zero_or_neg_one_of_yangBaxterStep`
- `RootPairing.SemiInfiniteFlag.exists_yangBaxter_A2_equiv_and_involution`
- `RootPairing.SemiInfiniteFlag.exists_yangBaxter_equiv_and_involution`
- `RootPairing.SemiInfiniteFlag.walkSum_eq_of_yangBaxterStep`

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Lenart & Postnikov 2007](https://doi.org/10.1093/imrn/rnm038), *Affine Weyl Groups in K-Theory and Representation Theory*; Bourbaki 2002, *Lie Groups and Lie Algebras: Chapters 4–6*; [Lenart & Lubovsky 2014](https://doi.org/10.1007/s10801-014-0552-3), *A generalization of the alcove model and its applications*; [Lenart, Naito, Orr & Sagaki 2023](https://doi.org/10.1016/j.aim.2023.109037), *Inverse K-Chevalley formulas for semi-infinite flag manifolds, II: Arbitrary weights in ADE type*


### Type $A_2$ Yang–Baxter Invariance: Two-Step Window Case (Case 5)

`PaperLib.AlgebraicGeometry.SemiInfiniteFlag.BraidSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SemiInfiniteFlag/BraidSplit.lean) · 4 public theorems · 8 definitions · 1,335 lines

Proves the type $A_2$ two-step window (Case 5) Yang–Baxter identity : for a simply-laced crystallographic reduced root pairing `P`, the sum of `walkTerm` over Case 5 decorated walks along `pre ++ [α, s_α(β), β] ++ suf` equals the sum over Case 5 decorated walks along `pre ++ [β, s_α(β), α] ++ suf`, via a sign-preserving bijection on `S₁ ≃ S₂` and fixed-point-free sign-reversing involutions on `S₁ᶜ` and `S₂ᶜ`.

**Main declarations**

- `RootPairing.SemiInfiniteFlag.IsYBCase5`
- `RootPairing.SemiInfiniteFlag.ybCase5_exists_bij_and_involutions`
- `RootPairing.SemiInfiniteFlag.sum_walkTerm_ybCase5_eq`

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Lenart & Lubovsky 2014](https://doi.org/10.1007/s10801-014-0552-3), *A generalization of the alcove model and its applications*; [Lenart, Naito, Orr & Sagaki 2023](https://doi.org/10.1016/j.aim.2023.109037), *Inverse K-Chevalley formulas for semi-infinite flag manifolds, II: Arbitrary weights in ADE type*


### Type $A_2$ Yang–Baxter Transformation: Level Relations and Window Helpers

`PaperLib.AlgebraicGeometry.SemiInfiniteFlag.BraidSplitAux` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SemiInfiniteFlag/BraidSplitAux.lean) · 21 public theorems · 12 definitions · 1,486 lines

Shared infrastructure for type $A_2$ Yang–Baxter invariance: alcove-step level/colevel identities, local window invariance (`window_invariants`, `YBPairInvariants`, `sum_filter_eq_of_bij_and_involutions`), 3-step patching (`patchWs3`, `patchBb3`, `patch_isDecoratedWalk`), and $A_2$ window evaluation (`a2_eval_win4`, `a2_eval_win5a`–`c`, `a2_eval_win6`).

**Main declarations**

- `RootPairing.SemiInfiniteFlag.ybA2_alcoveStepLevels`
- `RootPairing.SemiInfiniteFlag.ybA2_alcoveStepCoLevels`
- `RootPairing.SemiInfiniteFlag.YBPairInvariants`

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; Bourbaki 2002, *Lie Groups and Lie Algebras: Chapters 4–6*; [Lenart & Postnikov 2007](https://doi.org/10.1093/imrn/rnm038), *Affine Weyl Groups in K-Theory and Representation Theory*; [Lenart & Lubovsky 2014](https://doi.org/10.1007/s10801-014-0552-3), *A generalization of the alcove model and its applications*; [Lenart, Naito, Orr & Sagaki 2023](https://doi.org/10.1016/j.aim.2023.109037), *Inverse K-Chevalley formulas for semi-infinite flag manifolds, II: Arbitrary weights in ADE type*


### Type $A_2$ Yang–Baxter Transformation: Case 4 / Case 6 Surviving Bijection

`PaperLib.AlgebraicGeometry.SemiInfiniteFlag.BraidSurviving` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SemiInfiniteFlag/BraidSurviving.lean) · 5 public theorems · 12 definitions · 1,126 lines

Constructs the cross-path invariant-preserving bijection `ybCase46Equiv` on surviving Case 4 and Case 6 walks (`4.3↔6.3`, `4.4↔6.4`, `4.7↔6.7`, `4.8↔4.8`, `6.8↔6.9`, `6.9↔6.8`, `6.10↔6.10`) and proves equality of filtered `walkTerm` sums for Cases 4 and 6 of the type $A_2$ Yang–Baxter transformation.

**Main declarations**

- Cross-path invariant-preserving bijection: `ybCase46Equiv`, `ybCase46Equiv_sameInv`
- Combined Case 4 / Case 6 predicate & filtered `walkTerm` sum equality: `IsYBCase4Or6`, `sum_walkTerm_ybCase4_or_threeStep_eq`
- Non-vacuity witnesses on simple rank-2 pairs (`⟨α, β^∨⟩ = -1`): `exists_ybCase46Surviving_of_simple`, `exists_ybCase46Cancel_of_simple`

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Lenart & Lubovsky 2014](https://doi.org/10.1007/s10801-014-0552-3), *A generalization of the alcove model and its applications*; [Lenart, Naito, Orr & Sagaki 2023](https://doi.org/10.1016/j.aim.2023.109037), *Inverse K-Chevalley formulas for semi-infinite flag manifolds, II: Arbitrary weights in ADE type*


### Decorated Quantum Walks for Alcove-Path Inverse $K$-Chevalley Sums

`PaperLib.AlgebraicGeometry.SemiInfiniteFlag.DecoratedWalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SemiInfiniteFlag/DecoratedWalk.lean) · 79 public theorems · 21 definitions · 1,091 lines

Develops the combinatorial theory of decorated quantum walks along arbitrary weight-space alcove paths, building on `PaperLib.AlgebraicGeometry.SemiInfiniteFlag.Basic`:

1. Root negation `negRoot`, root sign `rootSign`, and Weyl-conjugation reflection identities.
2. Decorated quantum walks `IsDecoratedWalk` / `DecoratedWalk` (`decoratedWalkEquivSigma`), step sets `stepSet`, stay-simple sets `staySimpleSet`, and quantum-walk edge characterizations.
3. Walk statistics: `walkSign` (three equivalent formulas), `qwt` and `qwtCoroot` (with evenness `even_intPairing_qwt_qwtCoroot`), affine reflection sequence `rHat` (`rHat_apply_eq`), weight steps `wtStep` (`wtStep_eq`), final weight `walkWt`, and degrees `walkDeg'` and `walkDeg`.
4. Walk summands `walkTerm`, walk sums `walkSum`, bijection-and-involution cancellation lemmas on `SemiInfKGroup`, and type $A_2$ non-vacuity/non-tautology witnesses.

**Main declarations**

- `RootPairing.SemiInfiniteFlag.negRoot`, `rootSign`, `mul_ofIdx_inv_weylGroupToPerm`, `mul_ofIdx_posRootAbs_inv`, `intPairing_coroot_eq_corootInt`
- `RootPairing.SemiInfiniteFlag.stepSet`, `staySimpleSet`, `IsDecoratedWalk`, `DecoratedWalk`, `decoratedWalkEquivSigma`
- `RootPairing.SemiInfiniteFlag.walkSign`, `walkSign_eq_step_pos`, `walkSign_eq_step_neg`, `qwtStep`, `qwtPrefix`, `qwt`, `qwtCorootStep`, `qwtCorootPrefix`, `qwtCoroot`, `even_intPairing_qwt_qwtCoroot`, `two_mul_halfQwtNorm_eq`
- `RootPairing.SemiInfiniteFlag.rHat`, `rHat_apply_eq`, `wtStep`, `wtStep_eq`, `walkWt`, `walkWt_eq_sum`, `walkDeg'`, `walkDeg`
- `RootPairing.SemiInfiniteFlag.walkTerm`, `walkSum`, `walkSum_nil`, `walkSum_eq_of_bij_and_involutions`, `walkSum_eq_of_bij_and_left_involution`
- Type $A_2$ witnesses: `exists_isQuantumWalk_typeA_two`, `exists_not_isQuantumWalk_typeA_two`, `exists_decoratedWalk_typeA_two`

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; Bourbaki 2002, *Lie Groups and Lie Algebras: Chapters 4–6*; [Lenart & Postnikov 2007](https://doi.org/10.1093/imrn/rnm038), *Affine Weyl Groups in K-Theory and Representation Theory*; [Lenart & Lubovsky 2014](https://doi.org/10.1007/s10801-014-0552-3), *A generalization of the alcove model and its applications*; [Lenart, Naito, Orr & Sagaki 2023](https://doi.org/10.1016/j.aim.2023.109037), *Inverse K-Chevalley formulas for semi-infinite flag manifolds, II: Arbitrary weights in ADE type*; [Kouno, Naito, Orr & Sagaki 2021](https://doi.org/10.1017/fms.2021.45), *Inverse K-Chevalley formulas for semi-infinite flag manifolds, I: minuscule weights in ADE type*


### Deletion Invariance of Alcove-Path Walk Sums

`PaperLib.AlgebraicGeometry.SemiInfiniteFlag.DeletionInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SemiInfiniteFlag/DeletionInvariance.lean) · 5 public theorems · 5 definitions · 1,336 lines

Constructs the sign-reversing involution `delInv` on `(delGoodSet)ᶜ` and proves deletion invariance for decorated quantum walks along an alcove path `Γ = pre ++ [α, -α] ++ suf ∈ AP(λ)` with deletion `Ξ = pre ++ suf ∈ AP(λ)`, building on `PaperLib.AlgebraicGeometry.SemiInfiniteFlag.DeletionMap`.

**Main declarations**

- `RootPairing.SemiInfiniteFlag.delInv`, `RootPairing.SemiInfiniteFlag.delInv_involutive`: explicit fixed-point-free sign-reversing involution on `(delGoodSet)ᶜ`.
- `RootPairing.SemiInfiniteFlag.exists_deletion_equiv_and_involution`: combined bijection and cancellation involution for a deletion move.
- `RootPairing.SemiInfiniteFlag.walkSum_eq_of_deletion`, `RootPairing.SemiInfiniteFlag.walkSum_eq_of_deletionStep`: invariance of `walkSum` under deletion.
- `RootPairing.SemiInfiniteFlag.exists_delGoodSet_and_compl_typeA_two`: type `A₂` non-vacuity witness showing both `delGoodSet` and its complement are nonempty.

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Lenart & Lubovsky 2014](https://doi.org/10.1007/s10801-014-0552-3), *A generalization of the alcove model and its applications*; [Lenart & Postnikov 2007](https://doi.org/10.1093/imrn/rnm038), *Affine Weyl Groups in K-Theory and Representation Theory*; [Lenart, Naito, Orr & Sagaki 2023](https://doi.org/10.1016/j.aim.2023.109037), *Inverse K-Chevalley formulas for semi-infinite flag manifolds, II: Arbitrary weights in ADE type*


### Deletion Reduction Map for Decorated Quantum Walks

`PaperLib.AlgebraicGeometry.SemiInfiniteFlag.DeletionMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SemiInfiniteFlag/DeletionMap.lean) · 47 public theorems · 15 definitions · 987 lines

Develops the combinatorial and geometric infrastructure for deletion invariance along an alcove path `Γ = pre ++ [α, -α] ++ suf ∈ AP(λ)` with deletion `Ξ = pre ++ suf`:

1. Deletion-pair index embeddings `delIdx0`, `delIdx1`, `delVtx0`, `delVtx1`, `delVtx2`, `delEmbed`, and sum/product splitting formulas across `{delIdx0, delIdx1}` and `delEmbed`.
2. Opposite-wall level and colevel negation `getElem_alcoveStepLevels_deletion_pair`, `getElem_alcoveStepCoLevels_deletion_pair`, and embedded colevel preservation `getElem_alcoveStepCoLevels_deletion_embed`.
3. Per-step factorization helpers `qwtStepMap`, `walkSignFactor` (`walkSign_eq_prod`), and `walkDeg'Term` (`walkDeg'_eq_sum`).
4. The surviving subset `delGoodSet` (`mem_delGoodSet`), the bijection `delEquiv : delGoodSet ≃ DecoratedWalk P b (pre ++ suf) w`, and all six invariant-preservation identities.

**Main declarations**

- `RootPairing.SemiInfiniteFlag.delIdx0`, `delIdx1`, `delVtx0`, `delVtx1`, `delVtx2`, `delEmbed`, `sum_del_eq`, `prod_del_eq`, `sum_eq_of_del_pair`, `prod_eq_neg_of_del_pair`
- `RootPairing.SemiInfiniteFlag.getElem_alcoveStepLevels_deletion_pair`, `getElem_alcoveStepCoLevels_deletion_pair`, `getElem_alcoveStepCoLevels_deletion_embed`
- `RootPairing.SemiInfiniteFlag.mem_support_of_qbgEdge_roundTrip`, `qbgEdge_of_mem_support`, `qwtStepMap`, `walkSignFactor`, `walkSign_eq_prod`, `walkDeg'Term`, `walkDeg'_eq_sum`
- `RootPairing.SemiInfiniteFlag.delGoodSet`, `delGoodSet_def`, `mem_delGoodSet`, `delEquiv`, `delEquiv_walkSign`, `delEquiv_walkEnd`, `delEquiv_qwt`, `delEquiv_qwtCoroot`, `delEquiv_walkWt`, `delEquiv_walkDeg`

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; Bourbaki 2002, *Lie Groups and Lie Algebras: Chapters 4–6*; [Lenart & Postnikov 2007](https://doi.org/10.1093/imrn/rnm038), *Affine Weyl Groups in K-Theory and Representation Theory*; [Lenart & Lubovsky 2014](https://doi.org/10.1007/s10801-014-0552-3), *A generalization of the alcove model and its applications*; [Lenart, Naito, Orr & Sagaki 2023](https://doi.org/10.1016/j.aim.2023.109037), *Inverse K-Chevalley formulas for semi-infinite flag manifolds, II: Arbitrary weights in ADE type*


### KNOS Combinatorics for Minuscule Inverse $K$-Chevalley Formulas

`PaperLib.AlgebraicGeometry.SemiInfiniteFlag.KNOS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SemiInfiniteFlag/KNOS.lean) · 29 public theorems · 17 definitions · 426 lines

Under standard Lean axioms, combinatorial infrastructure for the Kouno–Naito–Orr–Sagaki (2021, §3) inverse $K$-Chevalley formula for minuscule weights in simply-laced types:

1. **KNOS positive-root sequence (`\vec{\eta}`)**: `minusculePrefixRoots`, `minusculeSuffixRoots`, and `knosRootSeq` attached to reduced words `ωx, ωy` spelling `x` and `y`.
2. **KNOS decorated walks and signs**: `knosStayNegSet`, `knosStayPosSet`, `knosStaySet`, `IsKNOSDecoratedWalk`, `KNOSDecoratedWalk`, `instFintypeKNOSDecoratedWalk`, and `knosSign`.
3. **KNOS weights, $q$-degrees, and walk sum**: `knosWtStep`, `knosWtPrefix`, `knosWt`, `knosDegMinus`, `knosDegPlus`, `knosDeg`, the closed-form quadratic identity `knosDeg_eq_half_intForm_add`, `knosWalkTerm`, and `knosWalkSum`.

**Main declarations**

- `RootPairing.SemiInfiniteFlag.minusculePrefixRoots`, `minusculeSuffixRoots`, `knosRootSeq`
- `RootPairing.SemiInfiniteFlag.knosStayNegSet`, `knosStayPosSet`, `knosStaySet`, `IsKNOSDecoratedWalk`, `KNOSDecoratedWalk`, `knosSign`
- `RootPairing.SemiInfiniteFlag.knosWtStep`, `knosWtPrefix`, `knosWt`, `knosDegMinus`, `knosDegPlus`, `knosDeg`, `knosDeg_eq_half_intForm_add`, `knosWalkTerm`, `knosWalkSum`

**Sources**: [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; Bourbaki 2002, *Lie Groups and Lie Algebras: Chapters 4–6*; [Kouno, Naito, Orr & Sagaki 2021](https://doi.org/10.1017/fms.2021.45), *Inverse K-Chevalley formulas for semi-infinite flag manifolds, I: minuscule weights in ADE type*


### Comparison of KNOS and Alcove-Path Decorated Walk Sums

`PaperLib.AlgebraicGeometry.SemiInfiniteFlag.MinusculeComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SemiInfiniteFlag/MinusculeComparison.lean) · 1 public theorems · 3 definitions · 484 lines

Establishes the term-by-term identification between the Kouno–Naito–Orr–Sagaki combinatorial minuscule sum `knosWalkSum` and the alcove-path walk sum `walkSum` along `minusculeAlcovePath`

**Main declarations**

- `RootPairing.SemiInfiniteFlag.knosDecoratedWalkEquiv`
- `RootPairing.SemiInfiniteFlag.knosWalkSum_eq_walkSum`

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Kouno, Naito, Orr & Sagaki 2021](https://doi.org/10.1017/fms.2021.45), *Inverse K-Chevalley formulas for semi-infinite flag manifolds, I: minuscule weights in ADE type*; [Lenart, Naito, Orr & Sagaki 2023](https://doi.org/10.1016/j.aim.2023.109037), *Inverse K-Chevalley formulas for semi-infinite flag manifolds, II: Arbitrary weights in ADE type*


### Minuscule Orbits and Minuscule Reduced Alcove Paths

`PaperLib.AlgebraicGeometry.SemiInfiniteFlag.MinusculeWalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SemiInfiniteFlag/MinusculeWalk.lean) · 19 public theorems · 2 definitions · 801 lines

Develops minuscule parabolic coset theory and the minuscule reduced alcove path construction attached to reduced words `ωx, ωy`:

1. **Minuscule orbits and minimal coset representatives**: uniqueness of `ϖ_k ∈ W • λ`, parabolic stabilizer `Stab_W(ϖ_k) = W_{J_k}`, minimal representative `x` (`x • ϖ_k = λ`), complementary `y` (`y * x = w_{J_k}`), and length additivity `ℓ(y * x) = ℓ(y) + ℓ(x)`.
2. **Minuscule reduced alcove path**: `minusculeAlcovePath`, proof that `Γ ∈ RAP(λ)`, and exact evaluation of its wall levels `(0, …, 0, 1, …, 1)` and colevels `(1, …, 1, 0, …, 0)`.

**Main declarations**

- `RootPairing.SemiInfiniteFlag.weylGroup_smul_fundamentalWeightBasis_eq_self_iff`, `existsUnique_fundamentalWeightBasis_of_isMinusculeWeight`, `existsUnique_minimal_weyl_of_isMinusculeWeight`, `length_mul_eq_add_of_intertwiningWeyl`
- `RootPairing.SemiInfiniteFlag.minusculeAlcovePath`, `minusculeAlcovePath_isAlcovePath`, `alcoveStepLevels_minusculeAlcovePath`, `alcoveStepCoLevels_minusculeAlcovePath`, `minusculeAlcovePath_isReduced`

**Sources**: Bourbaki 2002, *Lie Groups and Lie Algebras: Chapters 4–6*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Kouno, Naito, Orr & Sagaki 2021](https://doi.org/10.1017/fms.2021.45), *Inverse K-Chevalley formulas for semi-infinite flag manifolds, I: minuscule weights in ADE type*; [Lenart & Postnikov 2007](https://doi.org/10.1093/imrn/rnm038), *Affine Weyl Groups in K-Theory and Representation Theory*; [Lenart, Naito, Orr & Sagaki 2023](https://doi.org/10.1016/j.aim.2023.109037), *Inverse K-Chevalley formulas for semi-infinite flag manifolds, II: Arbitrary weights in ADE type*


### Type $A_1 \times A_1$ Yang–Baxter Invariance

`PaperLib.AlgebraicGeometry.SemiInfiniteFlag.OrthogonalBraid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SemiInfiniteFlag/OrthogonalBraid.lean) · 24 public theorems · 8 definitions · 1,399 lines

Formalizes the orthogonal (`⟨α, β^∨⟩ = ⟨β, α^∨⟩ = 0`, `m = 2`) case of the Yang–Baxter transformation `pre ++ [α, β] ++ suf ↦ pre ++ [β, α] ++ suf` for decorated quantum walks and proves invariance of `walkSum`.

**Main declarations**

- `RootPairing.SemiInfiniteFlag.yangBaxterSeq_two_of_pairingIn_zero`, `yangBaxterStep_ybA1A1`
- `RootPairing.SemiInfiniteFlag.qbgEdge_orthogonal_comm`
- `RootPairing.SemiInfiniteFlag.alcoveStepLevels_ybA1A1_outside`, `alcoveStepLevels_ybA1A1_window`, `alcoveStepCoLevels_ybA1A1_outside`, `alcoveStepCoLevels_ybA1A1_window`
- `RootPairing.SemiInfiniteFlag.yb2ReplaceWs`, `yb2ReplaceBb`
- `RootPairing.SemiInfiniteFlag.ybA1A1Equiv`, `ybA1A1Equiv_symm`, `ybA1A1Equiv_apply_ws_mid`, `ybA1A1Equiv_sameInv`
- `RootPairing.SemiInfiniteFlag.exists_yangBaxter_A1A1_equiv`, `walkSum_eq_of_yangBaxter_A1A1`
- `RootPairing.SemiInfiniteFlag.exists_ybA1A1Equiv_nontrivial_typeA_three`

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; Bourbaki 2002, *Lie Groups and Lie Algebras: Chapters 4–6*; [Lenart & Postnikov 2007](https://doi.org/10.1093/imrn/rnm038), *Affine Weyl Groups in K-Theory and Representation Theory*; [Postnikov 2004](https://doi.org/10.1090/s0002-9939-04-07614-2), *Quantum Bruhat graph and Schubert polynomials*; [Lenart & Lubovsky 2014](https://doi.org/10.1007/s10801-014-0552-3), *A generalization of the alcove model and its applications*; [Lenart, Naito, Orr & Sagaki 2023](https://doi.org/10.1016/j.aim.2023.109037), *Inverse K-Chevalley formulas for semi-infinite flag manifolds, II: Arbitrary weights in ADE type*


### Rational Base-Change Comparison for Semi-Infinite Flag Combinatorics

`PaperLib.AlgebraicGeometry.SemiInfiniteFlag.RationalBaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SemiInfiniteFlag/RationalBaseChange.lean) · 9 public theorems · 1 definitions · 813 lines

Compares an arbitrary finite irreducible reduced crystallographic root system `(P, b)` over a characteristic-zero field `R` with the pinned rational root system `(t.rationalRootSystem ht, t.rationalBase ht)` over `ℚ` of the same Cartan–Killing Dynkin type `t`, using `TauCeti.rootPairingBaseChange` and Cartan–Killing rigidity (`TauCeti.map_equivOfCartanMatrixEq`). Establishes compatibility of heights, coroot heights, Coxeter lengths, maximal-parabolic intertwining Weyl elements, weight and coroot lattices, `rootToCorootEquiv`, minuscule weights, and the KNOS minuscule inverse $K$-Chevalley walk sum `knosWalkSum`.

**Main declarations**

- `RootPairing.SemiInfiniteFlag.exists_rationalBaseChange_comparison`
- `RootPairing.SemiInfiniteFlag.baseSupportEquiv`
- `RootPairing.SemiInfiniteFlag.rationalBaseChange_height`, `rationalBaseChange_flip_height`
- `RootPairing.SemiInfiniteFlag.rationalBaseChange_wordProd_and_length`
- `RootPairing.SemiInfiniteFlag.rationalBaseChange_intertwiningWeyl`
- `RootPairing.SemiInfiniteFlag.rationalBaseChange_weightLattice_and_corootSpan`
- `RootPairing.SemiInfiniteFlag.rationalBaseChange_knosWalkSum`

**Sources**: Bourbaki 2002, *Lie Groups and Lie Algebras: Chapters 4–6*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Kouno, Naito, Orr & Sagaki 2021](https://doi.org/10.1017/fms.2021.45), *Inverse K-Chevalley formulas for semi-infinite flag manifolds, I: minuscule weights in ADE type*


### Rational-Model Transport for Semi-Infinite Flag Weight Modules

`PaperLib.AlgebraicGeometry.SemiInfiniteFlag.RationalTransport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SemiInfiniteFlag/RationalTransport.lean) · 5 public theorems · 7 definitions · 693 lines

Transports the alcove-path `WeightGroupAlgebra`-module structure `orderedSimplyLacedWeightModule` from the pinned rational root system `(t.rationalRootSystem ht, t.rationalBase ht)` over `ℚ` to any finite irreducible reduced crystallographic simply-laced root system `(P, b)` over an arbitrary characteristic-zero field `R`, using the base-change comparison in `RationalBaseChange`.

**Main declarations**

- `RootPairing.SemiInfiniteFlag.simplyLacedWeightModule`, `simplyLacedWeightModule_isScalarTower`, `simplyLacedWeightModule_twistShift`, `simplyLacedWeightModule_knos`, `simplyLacedWeightModule_nontrivial_of_ne_zero`
- `RootPairing.SemiInfiniteFlag.exists_weightModule_of_isSimplyLaced`

**Sources**: Bourbaki 2002, *Lie Groups and Lie Algebras: Chapters 4–6*; [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Kato, Naito & Sagaki 2020](https://doi.org/10.1215/00127094-2020-0015), *Equivariant K-theory of semi-infinite flag manifolds and the Pieri–Chevalley formula*; [Kouno, Naito, Orr & Sagaki 2021](https://doi.org/10.1017/fms.2021.45), *Inverse K-Chevalley formulas for semi-infinite flag manifolds, I: minuscule weights in ADE type*; [Lenart, Naito, Orr & Sagaki 2023](https://doi.org/10.1016/j.aim.2023.109037), *Inverse K-Chevalley formulas for semi-infinite flag manifolds, II: Arbitrary weights in ADE type*


### Concatenation of Decorated Quantum Walks and `twistShift` Factorization

`PaperLib.AlgebraicGeometry.SemiInfiniteFlag.WalkConcat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SemiInfiniteFlag/WalkConcat.lean) · 41 public theorems · 10 definitions · 1,186 lines

Develops the concatenation theory of decorated quantum walks along concatenated alcove paths `Γ ++ Ξ`:

1. **Concatenation of decorated walks**: index embeddings `appendIdxLeft` / `appendIdxRight`, walk-sequence concatenation `walkSeqAppend` and decoration concatenation `walkDecAppend`, the concatenated decorated walk `walkAppend`, the canonical bijection `decoratedWalkAppendEquiv`, and the disjoint step-set partitions `stepSet_walkAppend`, `downStepSet_walkAppend`, and `staySimpleSet_walkAppend`.
2. **Additivity of walk invariants**: multiplicativity of signs (`walkSign_walkAppend`), additivity of quantum weights and coweights (`qwt_walkAppend`, `qwtCoroot_walkAppend`), additivity of walk weights (`walkWt_walkAppend`), and the cross-term formulas for auxiliary and total degrees (`walkDeg'_walkAppend`, `walkDeg_walkAppend`).
3. **Reduced path existence and `walkSum` factorization**: `isAlcovePath_flatten`, `exists_isReducedAlcovePath`, and the algebraic `twistShift` factorization `walkSum_append`.

**Main declarations**

- `RootPairing.SemiInfiniteFlag.appendIdxLeft`, `appendIdxRight`, `walkSeqAppend`, `walkDecAppend`, `walkAppend`, `decoratedWalkAppendEquiv`
- `RootPairing.SemiInfiniteFlag.walkEnd_walkAppend`, `stepSet_walkAppend`, `downStepSet_walkAppend`, `staySimpleSet_walkAppend`
- `RootPairing.SemiInfiniteFlag.walkSign_walkAppend`, `qwt_walkAppend`, `qwtCoroot_walkAppend`, `walkWt_walkAppend`, `walkDeg'_walkAppend`, `walkDeg_walkAppend`
- `RootPairing.SemiInfiniteFlag.isAlcovePath_flatten`, `exists_isReducedAlcovePath`
- `RootPairing.SemiInfiniteFlag.walkSum_append`

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Lenart & Postnikov 2007](https://doi.org/10.1093/imrn/rnm038), *Affine Weyl Groups in K-Theory and Representation Theory*; [Lenart & Lubovsky 2014](https://doi.org/10.1007/s10801-014-0552-3), *A generalization of the alcove model and its applications*; [Lenart, Naito, Orr & Sagaki 2023](https://doi.org/10.1016/j.aim.2023.109037), *Inverse K-Chevalley formulas for semi-infinite flag manifolds, II: Arbitrary weights in ADE type*; [Kato, Naito & Sagaki 2020](https://doi.org/10.1215/00127094-2020-0015), *Equivariant K-theory of semi-infinite flag manifolds and the Pieri–Chevalley formula*


