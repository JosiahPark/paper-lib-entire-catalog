# Proof Complexity

Area `PaperLib.Logic.ProofComplexity` of DeepMind's PaperLib: 9 modules, 505 public theorems, 205 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CuttingPlanesCalculus` | 52 | Cutting Planes and Polynomial Calculus Proof Systems |
| `ExtendedFrege` | 142 | Propositional Frege and Extended Frege Proof Systems |
| `ExtendedNullstellensatz` | 16 | Extended Nullstellensatz and Unstructured Extended Nullstellensatz Proof Systems |
| `FregeDeMorgan` | 30 | Bounded-Depth De Morgan and $\mathrm{MOD}_p$ Frege Derivation Combinators |
| `FregeModP` | 103 | Bounded-Depth Frege Systems with Modular Counting Connectives $F_\ell(\mathrm{MOD}_p)$ |
| `FregePigeonhole` | 4 | Bounded-Depth $F(\mathrm{MOD}_p)$ Inter-Derivability of $\neg\mathrm{PHP}_n$ and |
| `Nullstellensatz` | 75 | Nullstellensatz Refutations, Degree-$d$ Designs, and Pseudo-Solutions |
| `PigeonholeDesign` | 59 | Pigeonhole Polynomial Systems, Partial Restrictions, and the Razborov–Buss Design Theorem |
| `ResolutionCuttingPlanes` | 24 | Tree-Resolution and Krajíček–Pudlák Feasible Interpolation |

### Cutting Planes and Polynomial Calculus Proof Systems

`PaperLib.Logic.ProofComplexity.CuttingPlanesCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/ProofComplexity/CuttingPlanesCalculus.lean) · 52 public theorems · 24 definitions · 1,079 lines

Flags: 1 formalization caveat

Sequential DAG Cutting Planes (`CP`) over integer linear inequalities on Boolean variables and Polynomial Calculus (`PC`) over multivariate polynomial rings:

1. **Cutting Planes (`ProofComplexity.CuttingPlanes`)**:
- Integer linear inequalities `LinIneq σ` ($\sum_x c_x x \ge b$) with `add`, `smul`, Chvátal–Gomory division `divCeil`, `zeroLeOne` ($0 \ge 1$), clause encoding `clauseToLinIneq`, semantic evaluation `eval`, and rule soundness (`eval_add`, `eval_smul`, `eval_divCeil`, `not_eval_zeroLeOne`).
- Sequential DAG Cutting Planes derivations `CPProof F` with `size`, `Proves`, `IsRefutation`, `CPProof.sound`, and `CPProof.IsRefutation.unsatisfiable`.
- The Cutting Planes pigeonhole principle `phpCP n` ($\mathrm{PHP}_{n+1}^n$), its unsatisfiability `phpCP_unsatisfiable n`, and an explicit constructive polynomial-size Cook–Coullard–Turán refutation `exists_cpRefutation_php n` of size at most $4(n + 1)^3 + 4$.
2. **Polynomial Calculus (`ProofComplexity.PolynomialCalculus`)**:
- Sequential DAG Polynomial Calculus derivations `PCProof R F` extending `Nullstellensatz` with `size`, `degree`, `Proves`, `IsRefutation`, and semantic soundness `PCProof.sound` / `PCProof.IsRefutation.isUnsolvable`.
- Degree-preserving simulation `ProofComplexity.NSRefutation.toPCProof` of Nullstellensatz refutations in Polynomial Calculus (`π.degree ≤ max L.degree 2`) and an unconditional non-degenerate witness `exists_pcRefutation_witness`.

**Main declarations**

- `ProofComplexity.CuttingPlanes.LinIneq`, `LinIneq.instAdd`, `LinIneq.instSMulInt`, `LinIneq.divCeil`, `LinIneq.zeroLeOne`, `LinIneq.eval`, `clauseToLinIneq`, `CPProof`, `phpCP`, `phpCP_unsatisfiable`, `exists_cpRefutation_php`
- `ProofComplexity.PolynomialCalculus.PCProof`, `PCProof.sound`, `PCProof.IsRefutation.isUnsolvable`, `ProofComplexity.NSRefutation.toPCProof`, `exists_pcRefutation_witness`

**Sources**: [Krajíček 2019](https://doi.org/10.1017/9781108242066), *Proof complexity*; [Jukna 2012](https://doi.org/10.1007/978-3-642-24508-4), *Boolean function complexity. Advances and frontiers*; [Segerlind 2007](https://doi.org/10.2178/bsl/1203350879), *The Complexity of Propositional Proofs*; [Gomory 1958](https://doi.org/10.1090/s0002-9904-1958-10224-4), *Outline of an algorithm for integer solutions to linear programs*; [Chvátal 1973](https://doi.org/10.1016/0012-365x(73)90167-2), *Edmonds polytopes and a hierarchy of combinatorial problems*; [Cook, Coullard & Turán 1987](https://doi.org/10.1016/0166-218x(87)90039-4), *On the complexity of cutting-plane proofs*; [Clegg, Edmonds & Impagliazzo 1996](https://doi.org/10.1145/237814.237860), *Using the Groebner basis algorithm to find proofs of unsatisfiability*; [Razborov 1998](https://doi.org/10.1007/s000370050013), *Lower bounds for the polynomial calculus*


### Propositional Frege and Extended Frege Proof Systems

`PaperLib.Logic.ProofComplexity.ExtendedFrege` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/ProofComplexity/ExtendedFrege.lean) · 142 public theorems · 53 definitions · 1,471 lines

This module formalizes Frege and Extended Frege proof systems over the canonical De Morgan propositional formula type `PropositionalLogic.PropFormula` (`PaperLib.Logic.Propositional.Basic`), the Tseitin--Cook--Reckhow extension soundness theorem, polynomial-size simulation of Frege by Extended Frege via `ProofComplexity.PolySizeSimulates`, linear-size Tseitin compilation of straight-line De Morgan Boolean circuits (`BooleanCircuit.Circuit` from `PaperLib.Computability.Circuit.Defs.Basic`), and concrete non-degenerate witnesses. All results are proved under standard Lean axioms.

**Main declarations**

- `ProofComplexity.propConst`, `ProofComplexity.propSize`, `ProofComplexity.propVars`, `ProofComplexity.propSubst`, `ProofComplexity.propRelabel`, `ProofComplexity.toModPFormula`, `ProofComplexity.DeMorganSchema.instProp`: size, finite variable support, substitution, relabeling, embedding into `ModPFormula`, and schematic instantiation on `PropositionalLogic.PropFormula`.
- `ProofComplexity.FregeProof`: Frege derivations over `FregeCalculus` with `steps`, `size`, `Proves`, `IsRefutation`, `append`, `extendRule`, `weaken`, `sound`, and `IsRefutation.unsatisfiable`.
- `ProofComplexity.ExtendedFregeProof`: Extended Frege derivations with fresh extension axioms `q ↔ ψ`, `extVars`, `empty`, `extendHyp`, `extendRule`, `extendExt`, `exists_satisfying_extension`, `sound_of_disjoint`, and `IsRefutation.unsatisfiable`.
- `ProofComplexity.FregeProof.toExtendedFregeProof`, `ProofComplexity.UnsatFinset`, `ProofComplexity.FregeRefutation`, `ProofComplexity.EFRefutation`, `ProofComplexity.polySizeSimulates_frege_extendedFrege`: Frege-to-EF embedding and polynomial-size simulation bounded by `Polynomial.X`.
- `ProofComplexity.tseitinWireFormula`, `ProofComplexity.tseitinGateFormula`, `ProofComplexity.tseitinGateAxiom`, `ProofComplexity.tseitinExtensionAxioms`, `ProofComplexity.tseitinExtensionProof`, `ProofComplexity.exists_ef_circuit_equiv`: linear-size (`≤ 13 * C.size`) Tseitin compilation of `BooleanCircuit.Circuit` into `ExtendedFregeProof`.
- `ProofComplexity.witnessExtProof`, `ProofComplexity.witnessExtProof_spec`, `ProofComplexity.witnessExt_assignment_repair`, `ProofComplexity.witnessExtRefutation`, `ProofComplexity.witnessExtRefutation_spec`, `ProofComplexity.witnessTseitinAnd_spec`: non-degenerate Extended Frege and Tseitin compilation witnesses over `demorganFrege`.

**Sources**: [Krajíček 1995](https://doi.org/10.1017/cbo9780511529948), *Bounded arithmetic, propositional logic, and complexity theory*; [Cook & Nguyen 2010](https://doi.org/10.1017/cbo9780511676277), *Logical Foundations of Proof Complexity*; [Krajíček 2019](https://doi.org/10.1017/9781108242066), *Proof complexity*; [Cook & Reckhow 1979](https://doi.org/10.2307/2273702), *The relative efficiency of propositional proof systems*; [Tseitin 1968](https://zbmath.org/?q=an:0205.00402), *On the complexity of derivation in propositional calculus*


### Extended Nullstellensatz and Unstructured Extended Nullstellensatz Proof Systems

`PaperLib.Logic.ProofComplexity.ExtendedNullstellensatz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/ProofComplexity/ExtendedNullstellensatz.lean) · 16 public theorems · 22 definitions · 819 lines

Structured (`ENS`) and unstructured (`UENS`) Extended Nullstellensatz proof systems over $\mathbb{Z}/p\mathbb{Z}$ and their algebraic soundness:

1. **Companion extension polynomials, disjunctions, and stratified ENS** (`companionFactor`, `companionExtPoly`, `IsCompanionFactor`, `disjPoly`, `ExtensionBlock`, `AreLevelsStratified`, `AreLevelsStratifiedRec`, `areLevelsStratified_iff`, `extFieldAxioms`, `ENSRefutation`, `ENSRefutation.isUnsolvable`).
2. **Unstructured extension polynomials and UENS** (`UnstructuredExtPoly`, `UENSRefutation`, `UENSRefutation.isUnsolvable`).

**Main declarations**

- `ProofComplexity.companionFactor`, `ProofComplexity.companionExtPoly`, `ProofComplexity.IsCompanionFactor`, `ProofComplexity.disjPoly`, `ProofComplexity.ExtensionBlock`, `ProofComplexity.AreLevelsStratified`, `ProofComplexity.AreLevelsStratifiedRec`, `ProofComplexity.areLevelsStratified_iff`, `ProofComplexity.extFieldAxioms`, `ProofComplexity.ENSRefutation`, `ProofComplexity.ENSRefutation.isUnsolvable`.
- `ProofComplexity.UnstructuredExtPoly`, `ProofComplexity.UENSRefutation`, `ProofComplexity.UENSRefutation.isUnsolvable`.

**Sources**: [Krajíček 2019](https://doi.org/10.1017/9781108242066), *Proof complexity*; [Krajíček 1995](https://doi.org/10.1017/cbo9780511529948), *Bounded arithmetic, propositional logic, and complexity theory*; [Segerlind 2007](https://doi.org/10.2178/bsl/1203350879), *The Complexity of Propositional Proofs*; [Buss, Impagliazzo, Krajíček et al. 1997](https://doi.org/10.1007/bf01294258), *Proof complexity in algebraic systems and bounded depth Frege systems with modular counting*


### Bounded-Depth De Morgan and $\mathrm{MOD}_p$ Frege Derivation Combinators

`PaperLib.Logic.ProofComplexity.FregeDeMorgan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/ProofComplexity/FregeDeMorgan.lean) · 30 public theorems · 5 definitions · 910 lines

This module develops a size-tracked depth-$\ell$ derivation relation `ProofComplexity.DerivAt` for the De Morgan Frege calculus augmented with $\mathrm{MOD}_{p, i}$ counting axioms (`ProofComplexity.demorganFrege`), together with structural combinators for conjunctions, disjunctions, case splits, and sequential accumulation of $\mathrm{MOD}_{p, i}$ formulas.

**Main declarations**

- `ProofComplexity.DerivAt`: inductive witness for depth-$\le \ell$ derivations in `demorganFrege` with an explicit syntactic size bound, compiling via `ProofComplexity.DerivAt.toProof` to a verified `ProofComplexity.ModPFregeProof demorganFrege p H ℓ`, along with depth monotonicity `ProofComplexity.DerivAt.depth_le` and `ProofComplexity.DerivAt.mono_depth`.
- `ProofComplexity.deriv_bigAnd_intro`, `ProofComplexity.deriv_bigAnd_elim`: polynomial-size introduction and elimination combinators for iterated conjunctions `ModPFormula.bigAnd`.
- `ProofComplexity.deriv_mem_imp_bigOr`, `ProofComplexity.deriv_bigOr_cases`: polynomial-size introduction and case-analysis combinators for iterated disjunctions `ModPFormula.bigOr`.
- `ProofComplexity.deriv_neg_of_mod0_singleton`, `ProofComplexity.deriv_mod0_singleton_of_neg`: equivalence between $\neg \varphi$ and $\mathrm{MOD}_{p, 0}([\varphi])$ at depth $\ell \ge \mathrm{dp}(\varphi) + 6$.
- `ProofComplexity.deriv_mod_backward_list`, `ProofComplexity.deriv_mod_forward_ctx`, `ProofComplexity.deriv_mod0_replicate_p`: sequential $\mathrm{MOD}_{p, i}$ counting combinators at depth $\ell \ge 6$ and the $p$-fold repetition rule $\mathrm{MOD}_{p, 0}(x, \dots, x)$.

**Sources**: [Krajíček 1995](https://doi.org/10.1017/cbo9780511529948), *Bounded arithmetic, propositional logic, and complexity theory*; [Krajíček 2019](https://doi.org/10.1017/9781108242066), *Proof complexity*; [Cook & Nguyen 2010](https://doi.org/10.1017/cbo9780511676277), *Logical Foundations of Proof Complexity*; [Buss, Impagliazzo, Krajíček et al. 1997](https://doi.org/10.1007/bf01294258), *Proof complexity in algebraic systems and bounded depth Frege systems with modular counting*


### Bounded-Depth Frege Systems with Modular Counting Connectives $F_\ell(\mathrm{MOD}_p)$

`PaperLib.Logic.ProofComplexity.FregeModP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/ProofComplexity/FregeModP.lean) · 103 public theorems · 37 definitions · 1,022 lines

This module formalizes the propositional proof systems $F(\mathrm{MOD}_p)$ and their bounded-depth fragments $F_\ell(\mathrm{MOD}_p)$ over arbitrary propositional variable carriers, together with the depth-$2$ encoding of multivariate polynomial equations over $\mathbb{Z}/p\mathbb{Z}$ and the propositional and polynomial formulations of the pigeonhole principle ($\mathrm{PHP}_n$, $\neg\mathrm{PHP}_n$, and $\neg\mathcal{PHP}_n$).

**Main declarations**

- `ProofComplexity.ModPFormula`: DeMorgan formulas augmented with unbounded-arity $\mathrm{MOD}_{p,i}$ connectives, with derived connectives `ModPFormula.imp`, `ModPFormula.iff`, `ModPFormula.bigOr`, and `ModPFormula.bigAnd`.
- `ProofComplexity.ModPFormula.depth`, `ProofComplexity.ModPFormula.orSubdepth`, `ProofComplexity.ModPFormula.andSubdepth`, `ProofComplexity.ModPFormula.size`, `ProofComplexity.ModPFormula.eval`: exact alternating connective depth, formula size, and Boolean truth evaluation.
- `ProofComplexity.DeMorganSchema`, `ProofComplexity.FregeRule`, `ProofComplexity.FregeCalculus`, `ProofComplexity.IsModPAxiom`, `ProofComplexity.depth_mod_iff_axiom`, `ProofComplexity.six_le_depth_mod_iff_axiom`, `ProofComplexity.ModPFregeProof`: schematic DeMorgan Frege rules, $\mathrm{MOD}_p$-axioms (strictly the three canonical forms and exact depth $\ge 6$ of the inductive biconditional), bounded-depth $F_\ell(\mathrm{MOD}_p)$ proofs and refutations, and semantic soundness (`ModPFregeProof.sound`, `ModPFregeProof.IsRefutation.unsatisfiable`).
- `ProofComplexity.demorganFrege`, `ProofComplexity.polyToModPFormula`, `ProofComplexity.depth_polyToModPFormula_le`, `ProofComplexity.eval_polyToModPFormula_iff`: a concrete sound DeMorgan Frege calculus and canonical depth-$\le 2$ translation of `MvPolynomial σ (ZMod p)` equations.
- `ProofComplexity.phpFormula`, `ProofComplexity.negPHPFormula`, `ProofComplexity.depth_phpFormula_le`, `ProofComplexity.depth_negPHPFormula_le`, `ProofComplexity.eval_negPHPFormula`, `ProofComplexity.eval_phpFormula`: depth-$\le 3$ propositional pigeonhole formulas and their Boolean evaluation tautology.

**Sources**: [Krajíček 1995](https://doi.org/10.1017/cbo9780511529948), *Bounded arithmetic, propositional logic, and complexity theory*; [Krajíček 2019](https://doi.org/10.1017/9781108242066), *Proof complexity*; [Handbook of Proof Theory 1998](https://doi.org/10.1016/s0049-237x(98)x8014-6), *Handbook of Proof Theory*; [Segerlind 2007](https://doi.org/10.2178/bsl/1203350879), *The Complexity of Propositional Proofs*; [Buss, Impagliazzo, Krajíček et al. 1997](https://doi.org/10.1007/bf01294258), *Proof complexity in algebraic systems and bounded depth Frege systems with modular counting*; [Krajíček, Pudlák & Woods 1995](https://doi.org/10.1002/rsa.3240070103), *An exponential lower bound to the size of bounded depth Frege proofs of the pigeonhole principle*; [Impagliazzo & Segerlind 2006](https://doi.org/10.1145/1131313.1131314), *Constant-depth Frege systems with counting axioms polynomially simulate Nullstellensatz refutations*


### Bounded-Depth $F(\mathrm{MOD}_p)$ Inter-Derivability of $\neg\mathrm{PHP}_n$ and

`PaperLib.Logic.ProofComplexity.FregePigeonhole` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/ProofComplexity/FregePigeonhole.lean) · 4 public theorems · 3 definitions · 1,317 lines

$\neg\mathcal{PHP}_n$

**Main declarations**

- `ProofComplexity.negPHPPolyFormulaSet`, `ProofComplexity.negPHPPolyFormulaSet_def`: finite set of depth-$\le 2$ $F(\mathrm{MOD}_p)$ formulas encoding `ProofComplexity.negPHP p n`.
- `ProofComplexity.exists_proof_negPHPFormula_of_poly`: $O(p^2 n^6)$-size $F_7(\mathrm{MOD}_p)$ derivation of `negPHPFormula p n` from `negPHPPolyFormulaSet p n`.
- `ProofComplexity.exists_proof_poly_of_negPHPFormula`: $O(p^2 n^8)$-size $F_7(\mathrm{MOD}_p)$ derivation of every formula in `negPHPPolyFormulaSet p n` from `{negPHPFormula p n}`.
- `ProofComplexity.not_exists_proof_negPHPFormula_of_poly_depth_le_five`: impossibility of deriving `negPHPFormula p n` from `negPHPPolyFormulaSet p n` in any $F_\ell(\mathrm{MOD}_p)$ system with $\ell \le 5$.

**Sources**: [Krajíček 2019](https://doi.org/10.1017/9781108242066), *Proof complexity*; [Segerlind 2007](https://doi.org/10.2178/bsl/1203350879), *The Complexity of Propositional Proofs*; [Buss, Impagliazzo, Krajíček et al. 1997](https://doi.org/10.1007/bf01294258), *Proof complexity in algebraic systems and bounded depth Frege systems with modular counting*


### Nullstellensatz Refutations, Degree-$d$ Designs, and Pseudo-Solutions

`PaperLib.Logic.ProofComplexity.Nullstellensatz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/ProofComplexity/Nullstellensatz.lean) · 75 public theorems · 24 definitions · 911 lines

Flags: 2 formalization caveats

Hilbert's Nullstellensatz proof system, degree-$d$ designs, polynomial decision trees, and Krajíček's pseudo-solutions over commutative rings and prime fields:

1. **Polynomial systems & partial evaluation** (`booleanAxiom`, `fieldAxiom`, `HasBooleanAxioms`, `IsSolution`, `IsSolvable`, `IsUnsolvable`, `evalRight`, `totalDegree_evalRight_le`).
2. **Nullstellensatz refutations & degree** (`NSRefutation`, `NSRefutation.degree`, `HasNSRefutation`, `NSRefutation.mono`, `NSRefutation.isUnsolvable`).
3. **Degree-$d$ designs & conflict pairs** (`Design`, `Design.eval`, `Design.ofAdditiveZMod`, `Design.ofSolution`, `Design.not_hasNSRefutation`, `Design.IsConflictPair`, `Design.exists_isConflictPair_of_isUnsolvable`).
4. **Polynomial decision trees & pseudo-solutions** (`PolyTree`, `PolyTree.HeightLE`, `PolyTree.height`, `PolyTree.eval`, `PolyTree.bind`, `PolyTree.binarySearchIndex`, `PolyTree.binarySearchList`, `IsPseudoSolution`).

**Main declarations**

- `ProofComplexity.booleanAxiom`, `ProofComplexity.fieldAxiom`, `ProofComplexity.HasBooleanAxioms`, `ProofComplexity.IsSolution`, `ProofComplexity.IsSolvable`, `ProofComplexity.IsUnsolvable`, `ProofComplexity.IsSolution.eval_booleanAxiom_eq_zero_or_one`, `ProofComplexity.eval_fieldAxiom_eq_zero`, `ProofComplexity.evalRight`, `ProofComplexity.totalDegree_evalRight_le`.
- `ProofComplexity.NSRefutation`, `ProofComplexity.NSRefutation.degree`, `ProofComplexity.HasNSRefutation`, `ProofComplexity.NSRefutation.mono`, `ProofComplexity.NSRefutation.isUnsolvable`.
- `ProofComplexity.Design`, `ProofComplexity.Design.eval`, `ProofComplexity.Design.ofAdditiveZMod`, `ProofComplexity.Design.ofSolution`, `ProofComplexity.Design.not_hasNSRefutation`, `ProofComplexity.Design.IsConflictPair`, `ProofComplexity.Design.exists_isConflictPair_of_isUnsolvable`.
- `ProofComplexity.PolyTree`, `ProofComplexity.PolyTree.HeightLE`, `ProofComplexity.PolyTree.eval`, `ProofComplexity.PolyTree.height`, `ProofComplexity.PolyTree.bind`, `ProofComplexity.PolyTree.binarySearchIndex`, `ProofComplexity.PolyTree.binarySearchList`, `ProofComplexity.IsPseudoSolution`, `ProofComplexity.isPseudoSolution_singleton_ofSolution`, `ProofComplexity.isPseudoSolution_booleanAxiom_singleton`, `ProofComplexity.isEmpty_design_contradictoryLinear`, `ProofComplexity.isEmpty_design_contradictoryLinear_zmod2`.

**Sources**: [Krajíček 2019](https://doi.org/10.1017/9781108242066), *Proof complexity*; [Jukna 2012](https://doi.org/10.1007/978-3-642-24508-4), *Boolean function complexity. Advances and frontiers*; [Urquhart 1995](https://doi.org/10.2307/421131), *The Complexity of Propositional Proofs*; [Beame, Impagliazzo, Krajíček et al. 1996](https://doi.org/10.1112/plms/s3-73.1.1), *Lower Bounds on Hilbert's Nullstellensatz and Propositional Proofs*; [Buss, Impagliazzo, Krajíček et al. 1997](https://doi.org/10.1007/bf01294258), *Proof complexity in algebraic systems and bounded depth Frege systems with modular counting*; [Buss 1998](https://zbmath.org/?q=an:0890.03029), *Lower bounds on Nullstellensatz proofs via designs*


### Pigeonhole Polynomial Systems, Partial Restrictions, and the Razborov–Buss Design Theorem

`PaperLib.Logic.ProofComplexity.PigeonholeDesign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/ProofComplexity/PigeonholeDesign.lean) · 59 public theorems · 29 definitions · 1,463 lines

This module develops the polynomial pigeonhole principle system $\neg\mathcal{PHP}_n$, partial injective restrictions $\rho$, the isomorphism between $(\neg\mathcal{PHP}_n)^\rho$ and $\neg\mathcal{PHP}_{n_\rho}$ (up to $0$), and a complete proof under standard Lean axioms of the Razborov–Buss design existence theorem over arbitrary commutative rings and prime fields.

**Main declarations**

- `ProofComplexity.phpColPoly`, `ProofComplexity.phpRowPoly`, `ProofComplexity.phpPigeonPoly`, `ProofComplexity.phpBoolPoly`, `ProofComplexity.negPHPRing`, `ProofComplexity.negPHP`, `ProofComplexity.phpBoolPoly_eq_linear_comb`, `ProofComplexity.negPHPRing_isUnsolvable`, `ProofComplexity.negPHPRing_totalDegree_le_two`, `ProofComplexity.negPHPRing_card_le`.
- `ProofComplexity.PartialInjection`, `ProofComplexity.PartialInjection.dom`, `ProofComplexity.PartialInjection.rng`, `ProofComplexity.PartialInjection.freeDom`, `ProofComplexity.PartialInjection.freeRng`, `ProofComplexity.PartialInjection.remSize`, `ProofComplexity.PartialInjection.restrictVar`, `ProofComplexity.PartialInjection.restrictPoly`, `ProofComplexity.PartialInjection.restrictedNegPHP`, `ProofComplexity.PartialInjection.freeDomEquiv`, `ProofComplexity.PartialInjection.freeRngEquiv`, `ProofComplexity.PartialInjection.freeVarEmbed`, `ProofComplexity.PartialInjection.embedPoly`, `ProofComplexity.PartialInjection.restrictPoly_embed`, `ProofComplexity.PartialInjection.mem_restrictedNegPHP_iff`, `ProofComplexity.exists_partialInjection_remSize`.
- `ProofComplexity.exists_negPHP_design_linearMap`, `ProofComplexity.exists_negPHP_half_design_linearMap`, `ProofComplexity.exists_restrictedNegPHP_design_linearMap`: Razborov–Buss degree-$\lfloor n/2 \rfloor$ design linear maps over any `CommRing R`.

**Sources**: [Krajíček 2019](https://doi.org/10.1017/9781108242066), *Proof complexity*; [Segerlind 2007](https://doi.org/10.2178/bsl/1203350879), *The Complexity of Propositional Proofs*; [Beame, Impagliazzo, Krajíček et al. 1996](https://doi.org/10.1112/plms/s3-73.1.1), *Lower Bounds on Hilbert's Nullstellensatz and Propositional Proofs*; [Buss, Impagliazzo, Krajíček et al. 1997](https://doi.org/10.1007/bf01294258), *Proof complexity in algebraic systems and bounded depth Frege systems with modular counting*; [Buss 1998](https://zbmath.org/?q=an:0890.03029), *Lower bounds on Nullstellensatz proofs via designs*


### Tree-Resolution and Krajíček–Pudlák Feasible Interpolation

`PaperLib.Logic.ProofComplexity.ResolutionCuttingPlanes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/ProofComplexity/ResolutionCuttingPlanes.lean) · 24 public theorems · 8 definitions · 778 lines

This module extends `PropositionalResolution` (`PaperLib.Logic.ProofTheory.Resolution.Basic`) with inductive Tree-Resolution derivations and formalizes Krajíček–Pudlák feasible interpolation over straight-line De Morgan circuits (`BooleanCircuit.Circuit` from `PaperLib.Computability.Circuit`):

1. **Tree-Resolution (`PropositionalResolution.TreeDerivation`)**: inductive tree-like Resolution derivations over `PropositionalResolution.CNFFormula` supporting axiom clauses, weakening (`C ⊆ D`), and binary resolution (`PropositionalResolution.IsResolvent`), with `leafSize`, `nodeSize`, `leafSize_le_nodeSize`, semantic soundness (`entailsClause`, `unsatisfiable`), and exact flattening to DAG `PropositionalResolution.Derivation` / `Refutation` (`toRefutation`).
2. **Krajíček–Pudlák Feasible Interpolation**: partitioned clauses (`IsLeftPartitionClause`, `IsRightPartitionClause`), shared-variable literal restriction (`restrictSharedLiteral`), general feasible interpolation (`treeResolution_feasible_interpolation`) extracting a `BooleanCircuit.Circuit γ` of size at most `6 * t.nodeSize`, Krajíček's monotone feasible interpolation (`treeResolution_monotone_feasible_interpolation`) producing a monotone circuit (`BooleanCircuit.Circuit.IsMonotone`), and an explicit non-degenerate witness (`exists_treeResolution_feasible_interpolation_witness`).

**Main declarations**

- `PropositionalResolution.TreeDerivation`, `PropositionalResolution.TreeDerivation.leafSize`, `PropositionalResolution.TreeDerivation.nodeSize`, `PropositionalResolution.TreeDerivation.leafSize_le_nodeSize`, `PropositionalResolution.TreeDerivation.entailsClause`, `PropositionalResolution.TreeDerivation.sound`, `PropositionalResolution.TreeDerivation.unsatisfiable`, `PropositionalResolution.TreeDerivation.exists_derivation_subset`, `PropositionalResolution.TreeDerivation.toRefutation`: tree-like Resolution derivations, soundness, and flattening to DAG Resolution refutations.
- `ProofComplexity.restrictSharedLiteral`, `ProofComplexity.IsLeftPartitionClause`, `ProofComplexity.IsRightPartitionClause`, `ProofComplexity.treeResolution_feasible_interpolation`, `ProofComplexity.treeResolution_monotone_feasible_interpolation`, `ProofComplexity.exists_treeResolution_feasible_interpolation_witness`: variable-partitioned CNFs, Krajíček–Pudlák feasible interpolation (general and monotone) via `BooleanCircuit.Circuit`, and a concrete satisfiable-component refutation witness.

**Sources**: [Krajíček 2019](https://doi.org/10.1017/9781108242066), *Proof complexity*; [Jukna 2012](https://doi.org/10.1007/978-3-642-24508-4), *Boolean function complexity. Advances and frontiers*; [Cook & Nguyen 2010](https://doi.org/10.1017/cbo9780511676277), *Logical Foundations of Proof Complexity*; [Robinson 1965](https://doi.org/10.1145/321250.321253), *A machine-oriented logic based on the resolution principle*; [Ben-Sasson, Impagliazzo & Wigderson 2004](https://doi.org/10.1007/s00493-004-0036-5), *Near optimal separation of tree-like and general resolution*; [Krajíček 1997](https://doi.org/10.2307/2275541), *Interpolation theorems, lower bounds for proof systems, and independence results for bounded arithmetic*; [Pudlák 1997](https://doi.org/10.2307/2275583), *Lower bounds for resolution and cutting plane proofs and monotone computations*


