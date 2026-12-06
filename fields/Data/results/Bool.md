# Bool

Area `PaperLib.Data.Bool` of DeepMind's PaperLib: 7 modules, 655 public theorems, 169 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgebraicDecisionDiagram/Basic` | 65 | Algebraic Decision Diagrams: Canonical Reduction, Essential Variables, and Size Bounds |
| `AlgebraicDecisionDiagram/Constraints` | 63 | Algebraic Decision Diagram Encodings for Boolean and Pseudo-Boolean Constraints |
| `AlgebraicDecisionDiagram/Operations` | 70 | Algebraic Decision Diagram Operations, Elimination, Differential Calculus, and Compilation |
| `FourierWalshInfluence/WalshBonamiBeckner` | 175 | Walsh-Fourier Analysis, Influence, Noise Stability, and Hypercontractivity on the Boolean Cube |
| `HornKromAffineThreshold/HornKromThreshold` | 90 | Boolean Horn, Krom (2-SAT), Affine `𝔽₂`, and Linear Threshold (Chow) Characterizations |
| `PostCloneShefferBDD/PostCloneZhegalkin` | 106 | Zhegalkin ANF, Post's Five Maximal Clones, Sheffer Completeness, and ROBDD Canonicity |
| `PostCloneShefferPolymorph/PostCloneCompleteness` | 86 | Zhegalkin ANF, Post's Five Maximal Clones, and Functional Completeness |

### Algebraic Decision Diagrams: Canonical Reduction, Essential Variables, and Size Bounds

`PaperLib.Data.Bool.AlgebraicDecisionDiagram.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Bool/AlgebraicDecisionDiagram/Basic.lean) · 65 public theorems · 17 definitions · 886 lines

Formalizes Algebraic Decision Diagrams (ADDs, Bahar et al. 1993) over `{V : Type u} {α : Type v}` under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicDecisionDiagram`: inductive ADD carrier (`leaf`, `branch`).
- `PaperLib.AlgebraicDecisionDiagram.eval`, `PaperLib.AlgebraicDecisionDiagram.vars`, `PaperLib.AlgebraicDecisionDiagram.treeSize`, `PaperLib.AlgebraicDecisionDiagram.subdiagrams`, `PaperLib.AlgebraicDecisionDiagram.dagSize`: semantics, variable support, and size measures.
- `PaperLib.AlgebraicDecisionDiagram.AllVarsGt`, `PaperLib.AlgebraicDecisionDiagram.IsOrdered`, `PaperLib.AlgebraicDecisionDiagram.IsReduced`: variable ordering and reducedness invariants.
- `PaperLib.AlgebraicDecisionDiagram.mkNode`, `PaperLib.AlgebraicDecisionDiagram.restrict`, `PaperLib.AlgebraicDecisionDiagram.ite`, `PaperLib.AlgebraicDecisionDiagram.reduce`: smart node constructor, cofactor restriction, if-then-else synthesis, and canonical reduction.

**Main results**

- `PaperLib.AlgebraicDecisionDiagram.eq_of_isReduced_of_eval_eq`, `PaperLib.AlgebraicDecisionDiagram.reduce_eq_self_of_isReduced`, `PaperLib.AlgebraicDecisionDiagram.reduce_eq_reduce_iff`: Bryant–Bahar canonicity.
- `PaperLib.AlgebraicDecisionDiagram.mem_vars_iff_essential`: essential-variable characterization.
- `PaperLib.AlgebraicDecisionDiagram.treeSize_le_two_pow_sub_one`, `PaperLib.AlgebraicDecisionDiagram.dagSize_le_two_pow_sub_one`, `PaperLib.AlgebraicDecisionDiagram.dagSize_le_two_pow`: exponential size bounds.

**Sources**: [Fujita, McGeer & Yang 1997](https://doi.org/10.1023/a:1008647823331), *Multi-Terminal Binary Decision Diagrams: An Efficient Data Structure for Matrix Representation*; Knuth 2011, *The Art of Computer Programming, Volume 4A: Combinatorial Algorithms, Part 1*


### Algebraic Decision Diagram Encodings for Boolean and Pseudo-Boolean Constraints

`PaperLib.Data.Bool.AlgebraicDecisionDiagram.Constraints` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Bool/AlgebraicDecisionDiagram/Constraints.lean) · 63 public theorems · 14 definitions · 1,497 lines

Constructs canonical reduced ordered algebraic decision diagrams (ADDs) for standard Boolean and pseudo-Boolean constraint families over `ℕ` and embeds them into arbitrary linearly ordered variable types via strictly monotone variable maps, all under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicDecisionDiagram.embedVars`, `PaperLib.AlgebraicDecisionDiagram.finOrderEmb`, `PaperLib.AlgebraicDecisionDiagram.embedFinVars`: functorial variable renaming and embedding.
- `PaperLib.AlgebraicDecisionDiagram.clauseNatADD`, `PaperLib.AlgebraicDecisionDiagram.clauseADD`: disjunctive clause ADD encoding $\bigvee_{i < l} (x_i = p_i)$.
- `PaperLib.AlgebraicDecisionDiagram.xorNatADD`, `PaperLib.AlgebraicDecisionDiagram.xorADD`: XOR parity ADD encoding $\bigoplus_{i < l} x_i = \mathrm{rhs}$.
- `PaperLib.AlgebraicDecisionDiagram.cardNatADD`, `PaperLib.AlgebraicDecisionDiagram.cardADD`: cardinality constraint ADD encoding $\sum_{i < l} x_i \ge k$.
- `PaperLib.AlgebraicDecisionDiagram.pbNatADD`, `PaperLib.AlgebraicDecisionDiagram.pbADD`: linear pseudo-Boolean inequality ADD encoding $\sum_{i < l} w_i x_i \ge \mathrm{rhs}$.

**Main results**

- `PaperLib.AlgebraicDecisionDiagram.eval_embedVars`, `PaperLib.AlgebraicDecisionDiagram.IsOrdered.embedVars`, `PaperLib.AlgebraicDecisionDiagram.IsReduced.embedVars`, `PaperLib.AlgebraicDecisionDiagram.dagSize_embedVars_le`, `PaperLib.AlgebraicDecisionDiagram.dagSize_embedFinVars_eq`: variable-embedding invariants.
- `PaperLib.AlgebraicDecisionDiagram.isReduced_clauseADD`, `PaperLib.AlgebraicDecisionDiagram.dagSize_clauseADD_le`, `PaperLib.AlgebraicDecisionDiagram.isReduced_xorADD`, `PaperLib.AlgebraicDecisionDiagram.dagSize_xorADD_le`: $O(l)$ clause and XOR encodings.
- `PaperLib.AlgebraicDecisionDiagram.isReduced_cardADD`, `PaperLib.AlgebraicDecisionDiagram.dagSize_cardADD_le`, `PaperLib.AlgebraicDecisionDiagram.dagSize_cardNatADD_majority_ge`, `PaperLib.AlgebraicDecisionDiagram.exists_pb_dagSize_gt_linear_bound`: $\Theta(l^2)$ cardinality bounds and majority separation.
- `PaperLib.AlgebraicDecisionDiagram.isReduced_pbADD`, `PaperLib.AlgebraicDecisionDiagram.dagSize_pbADD_le`, `PaperLib.AlgebraicDecisionDiagram.dagSize_pbADD_le_sq`: $O(M \cdot l^2)$ pseudo-Boolean bounds.

**Sources**: Knuth 2011, *The Art of Computer Programming, Volume 4A: Combinatorial Algorithms, Part 1*; [Fujita, McGeer & Yang 1997](https://doi.org/10.1023/a:1008647823331), *Multi-Terminal Binary Decision Diagrams: An Efficient Data Structure for Matrix Representation*


### Algebraic Decision Diagram Operations, Elimination, Differential Calculus, and Compilation

`PaperLib.Data.Bool.AlgebraicDecisionDiagram.Operations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Bool/AlgebraicDecisionDiagram/Operations.lean) · 70 public theorems · 11 definitions · 1,075 lines

This module extends `PaperLib.Data.Bool.AlgebraicDecisionDiagram.Basic` with structural transformations, binary synthesis, substitution, variable elimination, discrete Boolean differential calculus, and canonical function compilation over `{V : Type u}` and arbitrary terminal value types, all under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicDecisionDiagram.map`: unary terminal mapping.
- `PaperLib.AlgebraicDecisionDiagram.leafPair`, `PaperLib.AlgebraicDecisionDiagram.apply`: top-down synchronous binary synthesis.
- `PaperLib.AlgebraicDecisionDiagram.compose`: Boolean substitution.
- `PaperLib.AlgebraicDecisionDiagram.elimMax`, `PaperLib.AlgebraicDecisionDiagram.elimMin`, `PaperLib.AlgebraicDecisionDiagram.deriv`, `PaperLib.AlgebraicDecisionDiagram.sgn`, `PaperLib.AlgebraicDecisionDiagram.sgnBool`: variable elimination, discrete Boolean differential calculus, and sign thresholding.
- `PaperLib.AlgebraicDecisionDiagram.compileSorted`, `PaperLib.AlgebraicDecisionDiagram.compileOnFinset`: canonical compilation.

**Main results**

- `PaperLib.AlgebraicDecisionDiagram.isReduced_map`, `PaperLib.AlgebraicDecisionDiagram.dagSize_map_le`: invariant preservation and DAG size contraction under unary terminal mapping.
- `PaperLib.AlgebraicDecisionDiagram.notMem_vars_restrict`, `PaperLib.AlgebraicDecisionDiagram.vars_restrict_subset_erase`, `PaperLib.AlgebraicDecisionDiagram.subdiagrams_restrict_subset`, `PaperLib.AlgebraicDecisionDiagram.dagSize_restrict_le`: cofactor restriction bounds.
- `PaperLib.AlgebraicDecisionDiagram.isReduced_apply`, `PaperLib.AlgebraicDecisionDiagram.dagSize_apply_le`, `PaperLib.AlgebraicDecisionDiagram.dagSize_apply_le_two_pow_sub_one`: correctness, reducedness, product DAG bound, and exponential bound for binary synthesis.
- `PaperLib.AlgebraicDecisionDiagram.eval_compose`, `PaperLib.AlgebraicDecisionDiagram.isReduced_compose`, `PaperLib.AlgebraicDecisionDiagram.dagSize_compose_le`: semantics, reducedness, and cubic DAG bound for composition.
- `PaperLib.AlgebraicDecisionDiagram.eval_elimMax`, `PaperLib.AlgebraicDecisionDiagram.isReduced_elimMax`, `PaperLib.AlgebraicDecisionDiagram.dagSize_elimMax_le`, `PaperLib.AlgebraicDecisionDiagram.eval_elimMin`, `PaperLib.AlgebraicDecisionDiagram.isReduced_elimMin`, `PaperLib.AlgebraicDecisionDiagram.dagSize_elimMin_le`, `PaperLib.AlgebraicDecisionDiagram.eval_deriv`, `PaperLib.AlgebraicDecisionDiagram.isReduced_deriv`, `PaperLib.AlgebraicDecisionDiagram.dagSize_deriv_le`, `PaperLib.AlgebraicDecisionDiagram.isReduced_sgn`, `PaperLib.AlgebraicDecisionDiagram.dagSize_sgn_le`, `PaperLib.AlgebraicDecisionDiagram.compose_sgnBool_deriv_eq_elimMax`: variable elimination, differential calculus, and the substitution-elimination identity.
- `PaperLib.AlgebraicDecisionDiagram.isReduced_compileOnFinset`, `PaperLib.AlgebraicDecisionDiagram.eval_compileOnFinset`, `PaperLib.AlgebraicDecisionDiagram.dagSize_compileOnFinset_le`: canonical compilation on finite supports.

**Sources**: [Fujita, McGeer & Yang 1997](https://doi.org/10.1023/a:1008647823331), *Multi-Terminal Binary Decision Diagrams: An Efficient Data Structure for Matrix Representation*; Knuth 2011, *The Art of Computer Programming, Volume 4A: Combinatorial Algorithms, Part 1*


### Walsh-Fourier Analysis, Influence, Noise Stability, and Hypercontractivity on the Boolean Cube

`PaperLib.Data.Bool.FourierWalshInfluence.WalshBonamiBeckner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Bool/FourierWalshInfluence/WalshBonamiBeckner.lean) · 175 public theorems · 25 definitions · 1,400 lines

This module develops O'Donnell's Fourier-Walsh calculus for real- and Boolean-valued functions on the finite Boolean cube $\iota \to \mathrm{Bool}$ over an arbitrary finite index type $\iota$, proved completely under standard Lean axioms.

**Main Definitions**

- `Data.BoolWalshKleisliCount.cubeExpect`, `cubeInner`, `cubeVariance`, `cubeLpNorm`: uniform expectation, inner product, variance, and $L^p$ norms on $\iota \to \mathrm{Bool}$.
- `Data.BoolWalshKleisliCount.walshCharacter`, `walshCoeff`, `boolConvolution`: orthonormal Walsh characters $\chi_S(x) = \prod_{i \in S} (-1)^{x_i}$, Walsh-Fourier coefficients $\widehat{f}(S) = \langle f, \chi_S \rangle$, and XOR convolution $f * g$.
- `Data.BoolWalshKleisliCount.coordDeriv`, `coordInfluence`, `totalInfluence`: discrete coordinate derivatives $D_i f$, coordinate influences $\mathrm{Inf}_i[f]$, and total influence $\mathbf{I}[f]$.
- `Data.BoolWalshKleisliCount.pBiasedWeight`, `pBiasedExpect`, `pBiasedCoordInfluence`, `pBiasedTotalInfluence`: $p$-biased product measure, expectation, and influences for monotone Boolean functions.
- `Data.BoolWalshKleisliCount.noiseOperator`, `noiseStability`: the Bonami-Beckner $\rho$-correlated noise operator $T_\rho$ and noise stability $\mathrm{Stab}_\rho[f]$.
- `Data.BoolWalshKleisliCount.blrAcceptProb`: acceptance probability of the Blum-Luby-Rubinfeld (BLR) linearity test.

**Main Results**

- `Data.BoolWalshKleisliCount.walsh_inversion`, `walsh_plancherel_parseval`, `walshCoeff_boolConvolution`, `walshCoeff_mul`: exact Walsh-Fourier inversion, Plancherel, Parseval, variance identity, and convolution-multiplication duality.
- `Data.BoolWalshKleisliCount.totalInfluence_eq_degreeWeightedWalsh`, `poincare_variance_le_totalInfluence`, `poincare_eq_iff_hasWalshDegLE_one`: spectral total influence formula and discrete Poincaré inequality with equality characterization.
- `Data.BoolWalshKleisliCount.hasDerivAt_pBiasedExpect`, `russo_margulis_monotone`: direct $p$-biased derivative identity and Russo-Margulis theorem $\frac{d}{dp}\mathbb{E}_p[f] = \mathbf{I}^{(p)}[f]$ for monotone $f : (\iota \to \mathrm{Bool}) \to \mathrm{Bool}$.
- `Data.BoolWalshKleisliCount.noiseOperator_walshMultiplier`, `bonamiLemma_twoFour_hypercontractive`, `friedgut_juntaApprox_lowInfluence`: spectral diagonalization of $T_\rho$, Bonami's $(2, 4)$ hypercontractive inequality with degree-$d$ moment bounds, and Friedgut's junta theorem.
- `Data.BoolWalshKleisliCount.schwartzZippel_boolCube_support_card_ge`: Boolean Schwartz-Zippel / Alon-Füredi support lower bound $2^{|\iota| - d} \le |\{x \mid f(x) \ne 0\}|$ for nonzero degree-$\le d$ functions.
- `Data.BoolWalshKleisliCount.blrAcceptProb_eq_half_add_half_sum_cube`, `blr_linearity_soundness`: exact cubic spectral formula and soundness of the BLR linearity test.

**Sources**: [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Beckner 1975](https://doi.org/10.2307/1970980), *Inequalities in Fourier Analysis*; [Bonami 1970](https://doi.org/10.5802/aif.357), *Étude des coefficients de Fourier des fonctions de L p ( G )*; [Russo 1982](https://doi.org/10.1007/bf00537230), *An approximate zero-one law*; [Friedgut 1998](https://doi.org/10.1007/pl00009809), *Boolean Functions With Low Average Sensitivity Depend On Few Coordinates*; [Alon & Füredi 1993](https://doi.org/10.1006/eujc.1993.1011), *Covering the Cube by Affine Hyperplanes*


### Boolean Horn, Krom (2-SAT), Affine `𝔽₂`, and Linear Threshold (Chow) Characterizations

`PaperLib.Data.Bool.HornKromAffineThreshold.HornKromThreshold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Bool/HornKromAffineThreshold/HornKromThreshold.lean) · 90 public theorems · 25 definitions · 1,488 lines

This module formalizes four foundational characterizations of Boolean relations and functions unconditionally under standard Lean axioms, building on canonical `TwoSAT` and `BooleanFunction` carriers:

1. **Horn-CNF and Componentwise Conjunction (Horn 1951; Schaefer 1978)**: A Boolean relation `S ⊆ {0,1}^n` is Horn-definable iff it is closed under `&&`. Iterated unit propagation computes the least satisfying assignment in at most `n` steps; dual-Horn closure under `||` follows via `BooleanFunction.boolAntipode`.
2. **Krom / 2-CNF, Majority, and Implication Graph (Baker–Pixley 1975; Schaefer 1978; Aspvall–Plass–Tarjan 1979)**: On canonical `TwoSAT.Formula (Fin n)` and `TwoSAT.boolMedian`, under the sharp guard `S.Nonempty ∨ 0 < n`, `S` is 2-CNF definable iff closed under ternary majority; combined with `TwoSAT.isSatisfiable_iff_not_exists_reflTransGen` for implication-graph satisfiability.
3. **Affine `𝔽₂`-Linear Systems and Ternary XOR (Schaefer 1978)**: A relation `S ⊆ {0,1}^n` is the solution set of an affine `𝔽₂` system iff closed under `(x, y, z) ↦ x ⊕ y ⊕ z`.
4. **Normalized Fourier–Chow Degree-`≤ 1` Parameters and Chow's Theorem (Chow 1961)**: Normalized degree-`≤ 1` Fourier–Chow parameters `PaperLib.Data.Bool.chowZeroParam` and `PaperLib.Data.Bool.chowDegOneParam` on `BooleanFunction.boolSignVec`, their exact affine relations to `BooleanFunction.chowTotal` and `BooleanFunction.chowCoordWeight`, and Chow's uniqueness theorem on canonical `BooleanFunction.IsLinearThreshold` via `BooleanFunction.eq_of_isLinearThreshold_of_chow_eq`.

**Main definitions**

- `PaperLib.Data.Bool.HornClause`, `PaperLib.Data.Bool.HornClause.Satisfies`, `PaperLib.Data.Bool.HornFormula`, `PaperLib.Data.Bool.HornFormula.Satisfies`, `PaperLib.Data.Bool.HornFormula.IsSatisfiable`, `PaperLib.Data.Bool.HornFormula.solutionSet`, `PaperLib.Data.Bool.ClosedUnderBitwiseAnd`, `PaperLib.Data.Bool.ClosedUnderBitwiseOr`: propositional Horn clauses, formulas, solution sets, and bitwise closure predicates.
- `PaperLib.Data.Bool.hornUnitPropStep`, `PaperLib.Data.Bool.hornUnitProp`: one-step and `n`-step iterated unit propagation on `HornFormula n`.
- `PaperLib.Data.Bool.ClosedUnderMajority`: componentwise ternary majority closure predicate.
- `PaperLib.Data.Bool.boolAffine`, `PaperLib.Data.Bool.AffineBoolEq`, `PaperLib.Data.Bool.AffineBoolEq.Satisfies`, `PaperLib.Data.Bool.AffineBoolSystem`, `PaperLib.Data.Bool.AffineBoolSystem.Satisfies`, `PaperLib.Data.Bool.AffineBoolSystem.IsSatisfiable`, `PaperLib.Data.Bool.AffineBoolSystem.solutionSet`, `PaperLib.Data.Bool.ClosedUnderAffineXor`: ternary XOR, affine `𝔽₂`-linear equations and systems, and ternary XOR closure.
- `PaperLib.Data.Bool.chowZeroParam`, `PaperLib.Data.Bool.chowDegOneParam`: normalized degree-`0` and degree-`1` Fourier–Chow parameters on `(ι → Bool) → Bool`.

**Main results**

- `PaperLib.Data.Bool.closedUnderBitwiseAnd_iff_exists_hornFormula`, `PaperLib.Data.Bool.closedUnderBitwiseOr_iff_image_complement`, `PaperLib.Data.Bool.hornFormula_isSatisfiable_iff_unitProp`, `PaperLib.Data.Bool.hornFormula_closedUnderBitwiseAnd_minSat`: Horn–Schaefer definability, dual-Horn symmetry, and completeness and minimality of unit propagation.
- `PaperLib.Data.Bool.closedUnderMajority_iff_exists_twoSATFormula`, `PaperLib.Data.Bool.empty_fin0_closedUnderMajority_not_twoSAT`, `PaperLib.Data.Bool.kromTwoSAT_closedUnderMajority_implGraph`: Baker–Pixley / Schaefer 2-CNF characterization with sharp guard and Aspvall–Plass–Tarjan implication-graph equivalence.
- `PaperLib.Data.Bool.closedUnderAffineXor_iff_exists_affineBoolSystem`: Schaefer's affine `𝔽₂`-linear definability theorem.
- `PaperLib.Data.Bool.chowZeroParam_eq_chowTotal`, `PaperLib.Data.Bool.chowDegOneParam_eq_chowCoordWeight`, `PaperLib.Data.Bool.chowTheorem_linearThreshold_uniqueMoments`: affine Fourier–Chow relations and Chow's uniqueness theorem for linear threshold functions.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; Knuth 2011, *The Art of Computer Programming, Volume 4A: Combinatorial Algorithms, Part 1*


### Zhegalkin ANF, Post's Five Maximal Clones, Sheffer Completeness, and ROBDD Canonicity

`PaperLib.Data.Bool.PostCloneShefferBDD.PostCloneZhegalkin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Bool/PostCloneShefferBDD/PostCloneZhegalkin.lean) · 106 public theorems · 48 definitions · 1,482 lines

Develops three pillars of Boolean function theory natively on `Bool` and `Fin n → Bool` under standard Lean axioms, bridging the Zhegalkin/ANF and Post clone layers cleanly to `PaperLib.Combinatorics.BooleanFunction.AlgebraicNormalForm` and `PaperLib.Logic.Propositional.Clone`, and the ROBDD layer to `PaperLib.Data.Bool.AlgebraicDecisionDiagram.Basic`:

1. **Zhegalkin ANF**: `zhegalkinCoeff`, `zhegalkinEval`, `IsAffineBool`, and `zhegalkinANF_mobiusBijection`.
2. **Post's Theorem & Sheffer Completeness**: `BoolCloneGen`, `IsFunctionallyCompleteBool`, $T_0, T_1, M, D, L$, `post_functionalCompleteness_fiveMaximalClones`, maximality via `insertOpBool`, and `isFunctionallyCompleteBool_binarySingleton_iff` for `nandOp` / `norOp`.
3. **Bryant's ROBDD Canonicity**: `BDDNode`, `OBDD`, `OBDD.eval`, `OBDD.Reachable`, `OBDD.IsReachable`, `OBDD.IsReduced`, `ROBDDIso`, `buildROBDD`, `exists_robdd_representing`, `robdd_bryantCanonical_uniqueUpToIso`, and concrete non-vacuity/sharpness witnesses.

**Main declarations**

- `Data.SuffixCarrylessPost.zhegalkinANFMobiusEquiv`
- `Data.SuffixCarrylessPost.zhegalkinANF_mobiusBijection`
- `Data.SuffixCarrylessPost.post_functionalCompleteness_fiveMaximalClones`
- `Data.SuffixCarrylessPost.robdd_bryantCanonical_uniqueUpToIso`

**Sources**: [Post 1942](https://doi.org/10.1515/9781400882366), *The Two-Valued Iterative Systems of Mathematical Logic*; [Sheffer 1913](https://doi.org/10.1090/s0002-9947-1913-1500960-1), *A Set of Five Independent Postulates for Boolean Algebras, with Application to Logical Constants*; Knuth 2011, *The Art of Computer Programming, Volume 4A: Combinatorial Algorithms, Part 1*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Zhegalkin ANF, Post's Five Maximal Clones, and Functional Completeness

`PaperLib.Data.Bool.PostCloneShefferPolymorph.PostCloneCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Bool/PostCloneShefferPolymorph/PostCloneCompleteness.lean) · 86 public theorems · 29 definitions · 1,469 lines

This module develops the Zhegalkin Algebraic Normal Form (ANF) Möbius involution over `ZMod 2` for Boolean operations `(Fin n → Bool) → Bool`, characterizes affine Boolean functions via explicit linear-plus-constant expansions, ANF degree at most one, and ternary exclusive-or preservation, constructs Post's five maximal clones (`T₀`, `T₁`, `M`, `D`, `L`) inside `Clone Bool`, proves Post's functional completeness criterion (`postFiveMaximalClones_functionalComplete_iff`), establishes maximality (`IsCoatom`) and pairwise non-containment of all five clones, and classifies binary Sheffer operations as precisely `boolNand` and `boolNor`, all under standard Lean axioms.

**Main declarations**

- `Data.BitVecPostCloneVector.boolSupport`, `Data.BitVecPostCloneVector.boolOfSupport`, `Data.BitVecPostCloneVector.boolSupportEquiv`: canonical bijection between Boolean vectors and coordinate support subsets.
- `Data.BitVecPostCloneVector.zhegalkinEval`, `Data.BitVecPostCloneVector.zhegalkinCoeff`, `Data.BitVecPostCloneVector.zhegalkinEquiv`, `Data.BitVecPostCloneVector.zhegalkinLinearEval`, `Data.BitVecPostCloneVector.IsAffineBool`, `Data.BitVecPostCloneVector.booleanZhegalkin_anfMobius_bijection`: Zhegalkin ANF Möbius inversion and the three equivalent characterizations of affine Boolean functions.
- `Data.BitVecPostCloneVector.IsZeroPreserving`, `Data.BitVecPostCloneVector.IsOnePreserving`, `Data.BitVecPostCloneVector.IsMonotoneBool`, `Data.BitVecPostCloneVector.IsSelfDualBool`, `Data.BitVecPostCloneVector.postCloneT0`, `Data.BitVecPostCloneVector.postCloneT1`, `Data.BitVecPostCloneVector.postCloneM`, `Data.BitVecPostCloneVector.postCloneD`, `Data.BitVecPostCloneVector.postCloneL`: Post's five maximal clones and their membership APIs.
- `Data.BitVecPostCloneVector.postFiveMaximalClones_functionalComplete_iff`, `Data.BitVecPostCloneVector.isFunctionallyComplete_iff_exists_not_mem_postClones`, `Data.BitVecPostCloneVector.isCoatom_postCloneT0`, `Data.BitVecPostCloneVector.isCoatom_postCloneT1`, `Data.BitVecPostCloneVector.isCoatom_postCloneM`, `Data.BitVecPostCloneVector.isCoatom_postCloneD`, `Data.BitVecPostCloneVector.isCoatom_postCloneL`: Post's completeness theorem and coatom maximality in `Clone Bool`.
- `Data.BitVecPostCloneVector.boolNand`, `Data.BitVecPostCloneVector.boolNor`, `Data.BitVecPostCloneVector.isShefferOp_boolNand`, `Data.BitVecPostCloneVector.isShefferOp_boolNor`, `Data.BitVecPostCloneVector.isShefferOp_binary_iff`: Sheffer completeness and classification of binary single-generator Boolean operations.

**Sources**: [Post 1942](https://doi.org/10.1515/9781400882366), *The Two-Valued Iterative Systems of Mathematical Logic*; [Sheffer 1913](https://doi.org/10.1090/s0002-9947-1913-1500960-1), *A Set of Five Independent Postulates for Boolean Algebras, with Application to Logical Constants*; Knuth 2011, *The Art of Computer Programming, Volume 4A: Combinatorial Algorithms, Part 1*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


