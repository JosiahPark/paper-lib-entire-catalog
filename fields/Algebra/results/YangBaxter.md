# Yang Baxter

Area `PaperLib.Algebra.YangBaxter` of DeepMind's PaperLib: 25 modules, 1,676 public theorems, 481 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Bipartite` | 89 | Bipartite Set-Theoretic Solutions of the Yang--Baxter Equation |
| `BraidedGroup` | 84 | Lu--Yan--Zhu Braided Groups and Ghobadi Group Drinfeld Twists |
| `DerivedSolution` | 54 | Derived Solutions and Drinfel'd Equivalences of Yang--Baxter Solutions |
| `Dual` | 81 | Six-Equation QYBE Characterizations, Dual Cycle Sets, and Finite Non-Degeneracy |
| `DualWeakBrace` | 63 | Dual Weak Braces, Clifford Subsemigroups, and Strong Semilattices of Skew Left Braces |
| `IYBGroup` | 12 | Involutive Yang--Baxter Groups and the Cedó--Jespers--del Río Theorem |
| `JacobsonRadical` | 54 | Jacobson Radical Rings and Two-Sided Braces |
| `LeftQuasigroup` | 103 | Left Non-Degenerate Involutive Solutions, Left Quasigroups, and $\Delta$-Bijective Magmas |
| `LeftSemiBrace` | 70 | Left Cancellative Left Semi-Braces, Decomposition, and Semidirect Products |
| `LinearCycleSet` | 127 | Linear Cycle Sets and Equivalence with Right Braces |
| `Pentagon` | 92 | Set-Theoretic and Linear Solutions of the Pentagon Equation |
| `PentagonEquation` | 83 | Set-Theoretic Solutions of the Pentagon Equation |
| `QCycleSet` | 64 | Rump $q$-Cycle Sets, Yang--Baxter Correspondence, Retraction, and Skew Braces |
| `QuasiBijective` | 69 | Quasi-Bijective, Matched-Product, and Strong-Semilattice Yang--Baxter Solutions |
| `Reflection` | 50 | Set-Theoretic Reflections, Guitar Maps, and $k$-Derived Solutions |
| `RightBrace` | 115 | Right Braces, Opposite Correspondence, Two-Sided Braces, and Ring Multiplication |
| `RightBraceIdeal` | 101 | Right Brace Ideals, Factor Braces, Modules, the Socle, and Retraction |
| `SetTheoretic` | 106 | Set-Theoretic Solutions of the Quantum Yang--Baxter Equation and Their Categories |
| `SkewBrace` | 58 | Skew Left Braces and Guarnieri--Vendramin Solutions of the Yang--Baxter Equation |
| `SocleSeries` | 45 | The Ascending Socle Series and Two-Sided Brace Nilpotency |
| `StrongSemilattice` | 31 | Płonka Sums of Shelves and Strong Semilattices of Yang--Baxter Solutions |
| `StrongSemilatticeExt` | 21 | Strong Semilattice Solutions of the Yang--Baxter Equation and Finite Brace Periods |
| `StructureGroup` | 11 | Structure Groups and Lu--Yan--Zhu Braided Group Extensions |
| `StructureMonoid` | 26 | Structure Monoids and Word Extensions of Set-Theoretic Yang--Baxter Maps |
| `WeakBrace` | 67 | Weak Braces and Set-Theoretic Yang--Baxter Solutions |

### Bipartite Set-Theoretic Solutions of the Yang--Baxter Equation

`PaperLib.Algebra.YangBaxter.Bipartite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/YangBaxter/Bipartite.lean) · 89 public theorems · 17 definitions · 943 lines

This module develops the theory of **bipartite set-theoretic solutions** of the braid equation and the quantum Yang--Baxter equation (QYBE) on a disjoint union $Y \oplus Z$, associated to an arbitrary family $g : Y \to \mathrm{Perm}(Z)$ of permutations of $Z$, together with their intrinsic summand partition, isomorphism classification in the non-split case, and explicit automorphism group isomorphisms.

**Main declarations**

- `YangBaxter.Bipartite.braidMap`, `YangBaxter.Bipartite.qybeMap`, `YangBaxter.Bipartite.IsSplit`, `YangBaxter.Bipartite.IsBipartiteBraid`, `YangBaxter.Bipartite.IsBipartiteQYBE`: core bipartite braid/QYBE maps, split predicate, and isomorphism-invariant bipartite solution predicates.
- `YangBaxter.Bipartite.involutive_braidMap`, `YangBaxter.Bipartite.bijective_braidMap`, `YangBaxter.Bipartite.isYBESolution_braidMap`, `YangBaxter.Bipartite.isInvolutiveYBESolution_braidMap`, `YangBaxter.Bipartite.isQYBESolution_qybeMap`, `YangBaxter.Bipartite.isUnitary_qybeMap`, `YangBaxter.Bipartite.bijective_qybeMap`, `YangBaxter.Bipartite.isDiagonal_qybeMap`, `YangBaxter.Bipartite.isLyubashenkoType_qybeMap`: involutivity, bijectivity, braid/QYBE satisfaction, unitarity, diagonal type, and Lyubashenko type.
- `YangBaxter.Bipartite.HasPropertyP`, `YangBaxter.Bipartite.solEquivOfSumCongr`, `YangBaxter.Bipartite.extractSumCongrOfNotIsSplit`, `YangBaxter.Bipartite.nonempty_solEquiv_braidMap_iff_of_not_isSplit`: intrinsic property `(P)`, summand preservation, and isomorphism classification of non-split bipartite solutions.
- `YangBaxter.Bipartite.autSubgroup`, `YangBaxter.Bipartite.autSubgroupHom`, `YangBaxter.Bipartite.autSubgroupMulEquiv`: subgroup $H \le \mathrm{Perm}(Y) \times \mathrm{Perm}(Z)$ and its group isomorphism onto $\mathrm{Aut}(Y \oplus Z, R_g)$ in the non-split case.
- `YangBaxter.Bipartite.setNormalizer`, `YangBaxter.Bipartite.uniqueConjPerm`, `YangBaxter.Bipartite.autEquivSetNormalizer`, `YangBaxter.Bipartite.qybeAutEquivBraidAut`, `YangBaxter.Bipartite.qybeAutEquivSetNormalizer`: set normalizer in $\mathrm{Perm}(Z)$ and explicit group isomorphisms $\mathrm{Aut}(Y \oplus Z, R_g) \simeq \mathrm{Aut}(Y \oplus Z, r_g) \simeq N(\mathrm{range}\,g)$ for non-split injective families $g$.
- `YangBaxter.Bipartite.exists_nontrivial_isSplit`, `YangBaxter.Bipartite.exists_nontrivial_not_isSplit`, `YangBaxter.Bipartite.exists_nontrivial_isBipartiteBraid`, `YangBaxter.Bipartite.exists_nontrivial_not_isBipartiteBraid`, `YangBaxter.Bipartite.exists_nontrivial_isBipartiteQYBE`, `YangBaxter.Bipartite.exists_nontrivial_not_isBipartiteQYBE`: nontrivial positive and negative separation witnesses.

**Literature-linked results**

- *theorem, close match* — Proves involutive braid and diagonal Lyubashenko-type QYBE laws for bipartite maps, unique conjugacy realization inside set normalizers, and existence of nontrivial non-split bipartite solutions. (8 declarations; Drinfeld 1992; Etingof, Schedler & Soloviev 1999; Gateva-Ivanova 2018)

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Majid 1995](https://doi.org/10.1017/cbo9780511613104), *Foundations of Quantum Group Theory*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Drinfeld 1992](https://doi.org/10.1007/bfb0101175), *On some unsolved problems in quantum group theory*; [Etingof, Schedler & Soloviev 1999](https://doi.org/10.1215/s0012-7094-99-10007-x), *Set-theoretical solutions to the quantum Yang-Baxter equation*; [Gateva-Ivanova 2018](https://doi.org/10.1016/j.aim.2018.09.005), *Set-theoretic solutions of the Yang–Baxter equation, braces and symmetric groups*


### Lu--Yan--Zhu Braided Groups and Ghobadi Group Drinfeld Twists

`PaperLib.Algebra.YangBaxter.BraidedGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/YangBaxter/BraidedGroup.lean) · 84 public theorems · 10 definitions · 1,165 lines

This module formalizes Lu--Yan--Zhu **braided groups** $(G, r)$ on canonical `Group` carriers, their equivalence with compatible left/right group actions and with Guarnieri--Vendramin `SkewLeftBrace` structures, the characterization of involutive and rack-type braidings, Kulish--Mudrov / Ghobadi set-theoretic **Drinfeld twists**, and Ghobadi **group Drinfeld twists** including the twisted braided group $(G^F, F r F^{-1})$ and groupoid closure under identities, composition, and inversion.

**Main declarations**

- `YangBaxter.IsBraiding`, `YangBaxter.isBraiding_def`, `YangBaxter.isBraiding_iff`, `YangBaxter.isBraiding_iff_actions`, `YangBaxter.IsBraiding.isYBESolution`, `YangBaxter.IsBraiding.isNondegenerateYBESolution`, `YangBaxter.IsBraiding.ybeLeft_inv_right`, `YangBaxter.IsBraiding.ybeRight_inv_left`: Lu--Yan--Zhu braidings, action laws, inverse formulas, Yang--Baxter non-degeneracy, and compatible-action characterization.
- `SkewLeftBrace.isBraiding_toBraidSolution`, `YangBaxter.braidingAdd`, `YangBaxter.IsBraiding.toSkewLeftBrace`, `YangBaxter.IsBraiding.toBraidSolution_toSkewLeftBrace`, `SkewLeftBrace.braidingAdd_toBraidSolution`, `YangBaxter.IsBraiding.isInvolutive_iff_add_comm`: Guarnieri--Vendramin / Rump correspondence between braided groups and skew left braces.
- `YangBaxter.trivialBraiding`, `YangBaxter.isBraiding_trivialBraiding`, `YangBaxter.isBraiding_swap_iff_comm`, `YangBaxter.IsBraiding.eq_trivialBraiding_iff_fst`: conjugation braiding of a trivial skew brace, abelian characterization of `Prod.swap`, and rack-type characterization.
- `YangBaxter.IsDrinfeldTwist`, `YangBaxter.HasDrinfeldTwist`, `YangBaxter.twistSol`, `YangBaxter.IsDrinfeldTwist.isYBESolution_twist`, `YangBaxter.IsDrinfeldTwist.id`, `YangBaxter.IsDrinfeldTwist.comp`, `YangBaxter.IsDrinfeldTwist.inv`: set-theoretic Drinfeld twists, twisted Yang--Baxter solutions, and groupoid closure.
- `YangBaxter.IsGroupDrinfeldTwist`, `YangBaxter.HasGroupDrinfeldTwist`, `YangBaxter.twistedGroup`, `YangBaxter.IsGroupDrinfeldTwist.isBraiding_twist`, `YangBaxter.IsGroupDrinfeldTwist.id`, `YangBaxter.IsGroupDrinfeldTwist.comp`, `YangBaxter.IsGroupDrinfeldTwist.inv`: Ghobadi group Drinfeld twists, twisted braided group $(G^F, F r F^{-1})$, and groupoid closure.
- Positive and negative nontrivial separation witnesses for `YangBaxter.IsBraiding`, `YangBaxter.IsDrinfeldTwist`, and `YangBaxter.IsGroupDrinfeldTwist`.

**Literature-linked results**

- *theorem, close match* — Proves non-degenerate Yang-Baxter closure of group braidings, commutativity criterion for the swap braiding, Yang-Baxter invariance under Drinfeld twists, and braided-group closure under group Drinfeld twists. (8 declarations; Lu, Yan & Zhu 2000; Doikou 2021; Gateva-Ivanova & Majid 2008)

**Sources**: [Majid 1995](https://doi.org/10.1017/cbo9780511613104), *Foundations of Quantum Group Theory*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Lu, Yan & Zhu 2000](https://doi.org/10.1215/s0012-7094-00-10411-5), *On the set-theoretical Yang-Baxter equation*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*; [Doikou 2021](https://doi.org/10.1088/1751-8121/ac219e), *Set-theoretic Yang–Baxter equation, braces and Drinfeld twists*; [Gateva-Ivanova & Majid 2008](https://doi.org/10.1016/j.jalgebra.2007.10.035), *Matched pairs approach to set theoretic solutions of the Yang–Baxter equation*


### Derived Solutions and Drinfel'd Equivalences of Yang--Baxter Solutions

`PaperLib.Algebra.YangBaxter.DerivedSolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/YangBaxter/DerivedSolution.lean) · 54 public theorems · 12 definitions · 552 lines

This module formalizes **Drinfel'd homomorphisms**, **Drinfel'd equivalences**, and Soloviev's **derived solution** attached to a left non-degenerate set-theoretic solution of the Yang--Baxter (braid) equation, following Soloviev and Doikou--Rybolowicz--Stefanelli, under standard Lean axioms.

**Main declarations**

- `YangBaxter.IsDrinfeldHom`, `YangBaxter.DrinfeldEquiv`, `YangBaxter.SolEquiv.toDrinfeldEquiv`: Drinfel'd homomorphisms, Drinfel'd equivalences, and functoriality from `SolEquiv`.
- `YangBaxter.derivedOp`, `YangBaxter.derivedSol`, `YangBaxter.derivedDrinfeldPerm`, `YangBaxter.derivedDrinfeldEquiv`, `Function.Bijective.derivedSol`: Soloviev's derived map $r'(a, b) = (\lambda_a(\rho_{\lambda_b^{-1}(a)}(b)), a)$ and shear equivalence $\Phi_r(a, b) = (\lambda_a(b), a)$.
- `YangBaxter.IsYBESolution.derivedSol`, `YangBaxter.IsYBESolution.derivedOp_left_distrib`: Soloviev's theorem and left self-distributivity of the derived operation.
- `YangBaxter.derivedSol_eq_swap_of_involutive`, `YangBaxter.involutiveDrinfeldEquivSwap`, `SkewLeftBrace.toBraidSolution_eq_toYBE`, `LeftBrace.isInvolutiveYBESolution_toBraidSolution`, `LeftBrace.derivedSol_toBraidSolution_eq_swap`, `ZMod4LeftBrace.nonempty_drinfeldEquiv_swap_and_isEmpty_solEquiv`: involutive collapse, Rump left brace bridges, and strictness of Drinfel'd equivalence over `SolEquiv`.

**Literature-linked results**

- *theorem, close match* — Proves left self-distributivity of the derived operation, collapse of the derived solution to the flip for involutive solutions, and separation of Drinfeld equivalence from solution isomorphism on a ZMod 4 brace. (8 declarations; Soloviev 2000; Doikou 2021; Bachiller 2018)

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Majid 1995](https://doi.org/10.1017/cbo9780511613104), *Foundations of Quantum Group Theory*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Soloviev 2000](https://doi.org/10.4310/mrl.2000.v7.n5.a4), *Non-unitary set-theoretical solutions to the Quantum Yang-Baxter Equation*; [Lu, Yan & Zhu 2000](https://doi.org/10.1215/s0012-7094-00-10411-5), *On the set-theoretical Yang-Baxter equation*; [Doikou 2021](https://doi.org/10.1088/1751-8121/ac219e), *Set-theoretic Yang–Baxter equation, braces and Drinfeld twists*; [Bachiller 2018](https://doi.org/10.1142/s0218216518500554), *Solutions of the Yang–Baxter equation associated to skew left braces, with applications to racks*


### Six-Equation QYBE Characterizations, Dual Cycle Sets, and Finite Non-Degeneracy

`PaperLib.Algebra.YangBaxter.Dual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/YangBaxter/Dual.lean) · 81 public theorems · 18 definitions · 1,068 lines

This module develops the structural duality between Rump cycle sets and set-theoretic solutions of the quantum Yang--Baxter equation (QYBE):

1. Six-equation QYBE/unitary and YBE characterizations (`YangBaxter.qybeExp`, `YangBaxter.qybeAct`, `YangBaxter.isQYBESolution_iff_three_eqs`, `YangBaxter.isUnitary_iff_two_eqs`, `YangBaxter.isYBESolution_iff_three_eqs`).
2. Bijective correspondence between arbitrary `YangBaxter.CycleSet` structures and left non-degenerate unitary QYBE solutions (`YangBaxter.IsLeftNondegenerateQYBE`, `YangBaxter.LeftNondegenerateUnitaryQYBE`, `YangBaxter.CycleSet.toQYBE`, `YangBaxter.CycleSet.equivLeftNondegenerateUnitaryQYBE`), together with sharp single-equation sufficiency theorems and sharpness counterexamples on `Bool`.
3. Dual cycle sets (`YangBaxter.CycleSet.IsDualOp`, `YangBaxter.CycleSet.isNondegenerate_tfae`, `YangBaxter.CycleSet.dualOp`, `YangBaxter.CycleSet.dualCycleSet`), the equivalence `YangBaxter.NondegenerateCycleSet.equivNondegUnitaryQYBE`, and coordinate-swap laws (`YangBaxter.isYBESolution_swap_conj`, `YangBaxter.isQYBESolution_comp_swap`).
4. Finite non-degeneracy (`YangBaxter.CycleSet.isNondegenerate_of_finite`) and Rump's infinite retraction equivalence (`YangBaxter.CycleSet.instIsNondegenerateRet_of_isNondegenerate`, `YangBaxter.CycleSet.retMul`, `YangBaxter.CycleSet.isNondegenerate_iff_isNondegenerateCycleSetMul_ret`).
5. Concrete degenerate, non-self-dual, and self-dual separation witnesses on `Int`, `ZMod 3`, `Fin 4`, and `Bool`.

**Main declarations**

- `YangBaxter.qybeExp`, `YangBaxter.qybeAct`, `YangBaxter.isQYBESolution_iff_three_eqs`, `YangBaxter.isUnitary_iff_two_eqs`, `YangBaxter.isYBESolution_iff_three_eqs`: coordinate projections and six-equation QYBE/unitarity/YBE characterizations.
- `YangBaxter.IsLeftNondegenerateQYBE`, `YangBaxter.LeftNondegenerateUnitaryQYBE`, `YangBaxter.CycleSet.toQYBE`, `YangBaxter.CycleSet.toLeftNondegenerateUnitaryQYBE`, `YangBaxter.LeftNondegenerateUnitaryQYBE.toCycleSet`, `YangBaxter.CycleSet.equivLeftNondegenerateUnitaryQYBE`: canonical bijection between arbitrary cycle sets and left non-degenerate unitary QYBE solutions.
- `YangBaxter.isQYBESolution_of_isUnitary_of_bijective_exp_eq1`, `YangBaxter.isYBESolution_of_involutive_of_bijective_right_eq1`, `YangBaxter.isYBESolution_of_involutive_of_bijective_left_eq3`, `YangBaxter.isQYBESolution_of_isUnitary_of_bijective_act_eq3`, `YangBaxter.isQYBESolution_of_isUnitary_of_bijective_exp_of_injective_act_eq2`, `YangBaxter.isQYBESolution_of_isUnitary_of_bijective_exp_of_injective_sq_eq2`, `YangBaxter.isQYBESolution_of_isUnitary_of_bijective_exp_of_finite_eq2`, `YangBaxter.isYBESolution_of_involutive_of_eq2_of_bijective_left_or_right_of_finite`, `YangBaxter.isYBESolution_of_involutive_of_isLeftRightNondegenerate_of_one_eq`: sharp single-equation sufficiency criteria.
- `YangBaxter.CycleSet.IsDualOp`, `YangBaxter.CycleSet.isNondegenerate_tfae`, `YangBaxter.CycleSet.dualOp`, `YangBaxter.CycleSet.dualCycleSet`, `YangBaxter.CycleSet.toQYBE_dualCycleSet`, `YangBaxter.NondegUnitaryQYBE`, `YangBaxter.NondegenerateCycleSet.equivNondegUnitaryQYBE`: dual cycle sets and equivalence with non-degenerate unitary QYBE solutions.
- `YangBaxter.CycleSet.isNondegenerate_of_finite`, `YangBaxter.CycleSet.sigma_eq_iff_dualOp_eq`, `YangBaxter.CycleSet.instIsNondegenerateRet_of_isNondegenerate`, `YangBaxter.CycleSet.retMul`, `YangBaxter.CycleSet.isNondegenerate_iff_isNondegenerateCycleSetMul_ret`: finite non-degeneracy and infinite retraction characterization.

**Literature-linked results**

- *theorem, close match* — Proves the three-equation QYBE criterion, finite automatic non-degeneracy from left/right bijectivity, validity of the dual cycle-set operation, and QYBE compatibility under dualization. (8 declarations; Rump 2004; Etingof, Schedler & Soloviev 1999; Gateva-Ivanova 2018)

**Sources**: [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Rump 2004](https://doi.org/10.1016/j.aim.2004.03.019), *A decomposition theorem for square-free unitary solutions of the quantum Yang-Baxter equation*; [Etingof, Schedler & Soloviev 1999](https://doi.org/10.1215/s0012-7094-99-10007-x), *Set-theoretical solutions to the quantum Yang-Baxter equation*; [Gateva-Ivanova 2018](https://doi.org/10.1016/j.aim.2018.09.005), *Set-theoretic solutions of the Yang–Baxter equation, braces and symmetric groups*


### Dual Weak Braces, Clifford Subsemigroups, and Strong Semilattices of Skew Left Braces

`PaperLib.Algebra.YangBaxter.DualWeakBrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/YangBaxter/DualWeakBrace.lean) · 63 public theorems · 10 definitions · 714 lines

This module develops the structure theory of **dual weak braces** (`YangBaxter.DualWeakBrace`, Catino--Mazzotta--Stefanelli), including central idempotents, the Clifford inverse subsemigroups of left ($\lambda$) and right ($\rho$) endofunctions, commuting relative invertibility and range bijectivity of $\lambda_x$ and $\rho_x$, trivial dual weak braces on Clifford semigroups (`YangBaxter.TrivialDualWeakBrace`), strong semilattices of skew left braces (`YangBaxter.StrongSemilatticeSkewBrace`), and non-degenerate separation witnesses.

**Main declarations**

- `YangBaxter.DualWeakBrace.idem`, `YangBaxter.DualWeakBrace.LambdaSubsemigroup`, `YangBaxter.DualWeakBrace.RhoSubsemigroup`, `YangBaxter.DualWeakBrace.isCliffordSemigroup_lambdaSubsemigroup`, `YangBaxter.DualWeakBrace.isCliffordSemigroup_rhoSubsemigroup`.
- `YangBaxter.DualWeakBrace.isRelInv_lambdaFun`, `YangBaxter.DualWeakBrace.hasRelInv_lambdaFun`, `YangBaxter.DualWeakBrace.isRelInv_rhoFun`, `YangBaxter.DualWeakBrace.hasRelInv_rhoFun`, `YangBaxter.DualWeakBrace.bijective_restrict_range_lambdaFun`, `YangBaxter.DualWeakBrace.bijective_restrict_range_rhoFun`.
- `YangBaxter.TrivialDualWeakBrace`, `YangBaxter.StrongSemilatticeSkewBraceBundle`, `YangBaxter.StrongSemilatticeSkewBrace`, `YangBaxter.DualWeakBrace.exists_nontrivial_non_skew`, `YangBaxter.DualWeakBrace.exists_nonabelian_non_skew`.

**Literature-linked results**

- *theorem, close match* — Proves centrality of idempotents, relative invertibility and range bijectivity of lambda_x and rho_x, and Clifford inverse-semigroup structure of the lambda and rho subsemigroups. (7 declarations; Catino, Mazzotta, Miccoli & Stefanelli 2022; Mazzotta, Rybołowicz & Stefanelli 2024; Howie 1995)

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*; [Catino, Mazzotta, Miccoli & Stefanelli 2022](https://doi.org/10.1007/s00233-022-10264-8), *Set-theoretic solutions of the Yang–Baxter equation associated to weak braces*; [Mazzotta, Rybołowicz & Stefanelli 2024](https://doi.org/10.1007/s10231-024-01502-7), *Deformed solutions of the Yang–Baxter equation associated to dual weak braces*; [Catino, Mazzotta & Stefanelli 2021](https://doi.org/10.1016/j.jalgebra.2021.01.009), *Inverse semi-braces and the Yang-Baxter equation*


### Involutive Yang--Baxter Groups and the Cedó--Jespers--del Río Theorem

`PaperLib.Algebra.YangBaxter.IYBGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/YangBaxter/IYBGroup.lean) · 12 public theorems · 6 definitions · 371 lines

This module defines the permutation group $\mathcal{G}(X, r)$ of an involutive non-degenerate set-theoretic solution $(X, r)$ of the Yang--Baxter equation, defines involutive Yang--Baxter groups (`Group.IsIYBGroup`), and proves the forward direction of the Cedó--Jespers--del Río characterization (`LeftBrace.isIYBGroup`): the multiplicative group of every finite left brace is an $\mathrm{IYB}$-group.

**Main declarations**

- `YangBaxter.InvolutiveNondegenerateYBESolution.permGroup`: the permutation group $\mathcal{G}(X, r) = \langle \lambda_x \mid x \in X \rangle \le \mathrm{Sym}(X)$.
- `Group.IsIYBGroup`: predicate asserting that a finite group $G$ is isomorphic to $\mathcal{G}(X, r)$ for some finite nonempty involutive non-degenerate Yang--Baxter solution $(X, r)$.
- `Group.IsIYBGroup.of_mulEquiv`, `Group.isIYBGroup_congr`: isomorphism invariance of `Group.IsIYBGroup`.
- `LeftBrace.isIYBGroup`: every finite left brace $(B, +, \cdot)$ has multiplicative group in `Group.IsIYBGroup` (via the left brace $M \times B$ with $M = (B \to \mathbb{Z}/2\mathbb{Z})$).
- `LeftBrace.isIYBGroup_trivialLeftBrace_zmod2`, `LeftBrace.isIYBGroup_zmod4LeftBrace`, `Group.not_isIYBGroup_of_infinite`: concrete positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Proves agreement with the cycle-set permutation group, isomorphism invariance and finiteness of IYB groups, and the Cedo-Jespers-del Rio theorem that the multiplicative group of every finite left brace is an IYB group. (7 declarations; Cedó, Jespers & del Río 2009; Rump 2006)

**Sources**: [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cedó, Jespers & del Río 2009](https://doi.org/10.1090/s0002-9947-09-04927-7), *Involutive Yang-Baxter groups*; [Etingof, Schedler & Soloviev 1999](https://doi.org/10.1215/s0012-7094-99-10007-x), *Set-theoretical solutions to the quantum Yang-Baxter equation*; [Rump 2006](https://doi.org/10.1016/j.jalgebra.2006.03.040), *Braces, radical rings, and the quantum Yang–Baxter equation*


### Jacobson Radical Rings and Two-Sided Braces

`PaperLib.Algebra.YangBaxter.JacobsonRadical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/YangBaxter/JacobsonRadical.lean) · 54 public theorems · 14 definitions · 711 lines

This module develops **Jacobson radical rings** (`PaperLib.NonUnitalRing.IsJacobsonRadicalRing`), their characterizations via the external unitization (`Unitization ℤ R`), `IsQuasiregular`, and `TauCeti.nonUnitalJacobson ℤ R`, the nil-implies-Jacobson-radical theorem via finite alternating power sums (`PaperLib.NonUnitalRing.IsJacobsonRadicalRing.of_isNil`), uniqueness of two-sided quasi-inverses (`PaperLib.NonUnitalRing.existsUnique_adjoint_inv`), and Rump's mutually inverse correspondence between Jacobson radical rings and two-sided braces (`PaperLib.YangBaxter.AdjointBrace`, `PaperLib.YangBaxter.RingOfTwoSidedBrace`). All results are proved under standard Lean axioms.

**Main declarations**

- `PaperLib.NonUnitalRing.IsJacobsonRadicalRing`, `PaperLib.NonUnitalRing.not_isJacobsonRadicalRing_of_ring`, `PaperLib.NonUnitalRing.existsUnique_adjoint_inv`, `PaperLib.NonUnitalRing.adjointInv`: Jacobson radical ring predicate, unital obstruction, and unique two-sided quasi-inverses.
- `PaperLib.NonUnitalRing.isJacobsonRadicalRing_iff_unitization`, `PaperLib.NonUnitalRing.isJacobsonRadicalRing_iff_forall_isQuasiregular`, `PaperLib.NonUnitalRing.isJacobsonRadicalRing_iff_nonUnitalJacobson_eq_top`: characterizations via unitization, quasiregularity, and the non-unital Jacobson radical.
- `PaperLib.NonUnitalRing.IsNil`, `PaperLib.NonUnitalRing.isNil_iff_forall_isNilpotent_inr`, `PaperLib.NonUnitalRing.IsJacobsonRadicalRing.of_isNil`: nil non-unital rings are Jacobson radical.
- `PaperLib.YangBaxter.AdjointBrace`, `PaperLib.YangBaxter.AdjointBrace.toTwoSidedBrace`, `PaperLib.YangBaxter.AdjointBrace.instTwoSidedBrace`: the adjoint two-sided brace $(R, +, \circ)$ of a Jacobson radical ring with $a \circ b = a + b + ab$.
- `PaperLib.YangBaxter.RingOfTwoSidedBrace`, `PaperLib.YangBaxter.RingOfTwoSidedBrace.instNonUnitalRing`, `PaperLib.YangBaxter.RingOfTwoSidedBrace.isJacobsonRadicalRing`: the Jacobson radical ring $(A, +, *)$ of a two-sided brace with $a * b = a \cdot b - a - b$.
- `PaperLib.NonUnitalRing.ringOfAdjointEquiv`, `PaperLib.YangBaxter.TwoSidedBrace.adjointOfRingLeftBraceEquiv`, `PaperLib.YangBaxter.TwoSidedBrace.adjointOfRingRightBraceEquiv`: mutually inverse ring and brace isomorphisms.
- `PaperLib.YangBaxter.RingOfTwoSidedBrace.zmod4_mul_mk1_mk1_ne_zero`, `PaperLib.NonUnitalRing.strictUpperTri3Rat`, `PaperLib.NonUnitalRing.isJacobsonRadicalRing_strictUpperTri3Rat`, `PaperLib.NonUnitalRing.strictUpperTri3Rat_noncommutative`, `PaperLib.NonUnitalRing.not_isJacobsonRadicalRing_int`: finite, non-commutative nil matrix, and unital separation witnesses.

**Literature-linked results**

- *theorem, close match* — Proves characterization of Jacobson radical rings via quasiregularity, radicality of nil rings via alternating power sums, Rump's circle-multiplication correspondence with two-sided braces, and a noncommutative nil 3x3 matrix witness. (8 declarations; Rump 2006; Lam 2001; Smoktunowicz 2018)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Jacobson 1989](https://openalex.org/W2327816196), *Basic algebra. II*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Rump 2006](https://doi.org/10.1016/j.jalgebra.2006.03.040), *Braces, radical rings, and the quantum Yang–Baxter equation*; [Smoktunowicz 2018](https://doi.org/10.1090/tran/7179), *On Engel groups, nilpotent groups, rings, braces and the Yang-Baxter equation*


### Left Non-Degenerate Involutive Solutions, Left Quasigroups, and $\Delta$-Bijective Magmas

`PaperLib.Algebra.YangBaxter.LeftQuasigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/YangBaxter/LeftQuasigroup.lean) · 103 public theorems · 52 definitions · 1,161 lines

Algebraic and categorical correspondence between left non-degenerate involutive quadratic sets, set-theoretic braid solutions, left quasigroups, $\Delta$-bijective magmas, and Rump cycle sets.

**Main declarations**

- `YangBaxter.IsLeftNondegenerate`, `YangBaxter.IsRightNondegenerate`, `YangBaxter.IsLeftNondegenerate.involutive_iff_ybeRight`, `YangBaxter.IsLeftNondegenerate.isYBESolution_iff_of_involutive`, `YangBaxter.IsLeftNondegenerate.isSolHom_tfae`: non-degeneracy, involutivity, braid criterion, and four-way morphism equivalence.
- `LeftQuasigroup`, `IsLeftQuasigroup`, `MulHom.map_ldiv`, `LeftQuasigroup.instLeftQuasigroupRange`, `exists_mulHom_surjective_not_isLeftQuasigroup`: left quasigroups and Shcherbacov's image theorem.
- `magmaDiag`, `IsDeltaBijective`, `deltaDualOp`, `IsDeltaBijective.bijective_sq`, `LeftQuasigroup.isRightNondegenerate_toQuad_iff_isDeltaBijective`, `YangBaxter.CycleSet.isDeltaBijective_iff_isNondegenerate`: $\Delta$-bijective magmas and bridges.
- `YangBaxter.LNDIQuadCat`, `LeftQuasigroupCat`, `YangBaxter.LNDIBraidCat`, `YangBaxter.CycleSetCat`, `YangBaxter.NDIBraidCat`, `YangBaxter.NDCycleSetCat`, `YangBaxter.lndiQuadEquivLeftQuasigroup`, `YangBaxter.lndiBraidEquivCycleSet`, `YangBaxter.ndiBraidEquivNDCycleSet`: bundled categories and strictly inverse functors.

**Literature-linked results**

- *theorem, close match* — Proves right-component determination by left actions under involutivity, equivalence of right non-degeneracy with Delta-bijectivity (bijectivity of the diagonal squaring map), and round-trip categorical equivalence with non-degenerate cycle sets. (8 declarations; Rump 2004; Etingof, Schedler & Soloviev 1999; Gateva-Ivanova 2018)

**Sources**: [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Rump 2004](https://doi.org/10.1016/j.aim.2004.03.019), *A decomposition theorem for square-free unitary solutions of the quantum Yang-Baxter equation*; [Etingof, Schedler & Soloviev 1999](https://doi.org/10.1215/s0012-7094-99-10007-x), *Set-theoretical solutions to the quantum Yang-Baxter equation*; [Gateva-Ivanova 2018](https://doi.org/10.1016/j.aim.2018.09.005), *Set-theoretic solutions of the Yang–Baxter equation, braces and symmetric groups*


### Left Cancellative Left Semi-Braces, Decomposition, and Semidirect Products

`PaperLib.Algebra.YangBaxter.LeftSemiBrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/YangBaxter/LeftSemiBrace.lean) · 70 public theorems · 41 definitions · 1,342 lines

This module develops the general theory of **left cancellative left semi-braces** $(B, +, \cdot)$ introduced by Catino, Colazzo, and Stefanelli (2017) and further studied by Catino, Cedó, and Stefanelli (2022). A left cancellative left semi-brace consists of a left cancellative additive semigroup $(B, +)$ and a multiplicative group $(B, \cdot)$ sharing the same carrier and satisfying the compatibility identity $$a \cdot (b + c) = a \cdot b + a \cdot (a^{-1} + c)$$ for all $a, b, c \in B$.

**Main declarations**

- `LeftCancelLeftSemiBrace`, `LeftCancelLeftSemiBrace.one_add_one`, `LeftCancelLeftSemiBrace.one_add`, `LeftCancelLeftSemiBrace.IsAddIdempotent`, `LeftCancelLeftSemiBrace.isAddIdempotent_add_one`, `LeftCancelLeftSemiBrace.isAddIdempotent_add_left`: typeclass and basic additive/multiplicative identities.
- `SkewLeftBrace.toLeftCancelLeftSemiBrace`, `LeftCancelLeftSemiBrace.toSkewLeftBraceOfAddGroup`, `TrivialLeftSemiBrace`, `TrivialLeftSemiBrace.instLeftCancelLeftSemiBrace`, `LeftCancelLeftSemiBrace.IsTrivial`: bridges with skew left braces and trivial left semi-braces.
- `LeftCancelLeftSemiBrace.skewBraceSubgroup`, `LeftCancelLeftSemiBrace.SkewBraceCarrier`, `LeftCancelLeftSemiBrace.instSkewLeftBraceSkewBraceSubgroup`, `LeftCancelLeftSemiBrace.idempotentSubgroup`, `LeftCancelLeftSemiBrace.IdempotentCarrier`, `LeftCancelLeftSemiBrace.existsUnique_add_mem_skewBrace_idempotent`, `LeftCancelLeftSemiBrace.existsUnique_mul_mem_skewBrace_idempotent`: canonical skew left brace $G = B + 1$, additive idempotent subgroup $E$, additive direct sum $B = G + E$, and multiplicative factorization $B = G \cdot E$.
- `LeftCancelLeftSemiBrace.lambdaFun`, `LeftCancelLeftSemiBrace.lambdaAddAut`, `LeftCancelLeftSemiBrace.lambda`, `LeftCancelLeftSemiBrace.lambdaFun_mem_idempotents_iff`, `LeftCancelLeftSemiBrace.lambdaFun_one_eq_one_iff`, `LeftCancelLeftSemiBrace.lambdaIdem`: the $\lambda$-action homomorphism into $\mathrm{Aut}(B, +)$ and its restriction $\lambda|_E$ to additive idempotents.
- `LeftCancelLeftSemiBraceHom`, `LeftCancelLeftSemiBraceEquiv`, `LeftCancelLeftSemiBrace.IsIdeal`, `LeftCancelLeftSemiBrace.isIdeal_idempotentSubgroup_iff_normal`, `LeftCancelLeftSemiBrace.isIdeal_skewBraceSubgroup_iff_normal`: morphisms, isomorphisms, and ideals of left cancellative left semi-braces.
- `LeftCancelLeftSemiBrace.SemidirectProduct`, `LeftCancelLeftSemiBrace.equivSemidirectOfNormalIdempotent`, `LeftCancelLeftSemiBrace.isIdeal_idempotentSubgroup_iff_nonempty_equiv_semidirect`: semidirect products $B_1 \rtimes_\alpha B_2$ and the characterization of left cancellative left semi-braces whose additive idempotents form an ideal.

**Literature-linked results**

- *theorem, close match* — Proves multiplicative closure of additive idempotents, unique additive factorization B = G + E into the maximal skew left brace and additive-idempotent subgroup, and normality criteria for ideals. (8 declarations; Catino, Colazzo & Stefanelli 2017; Catino, Mazzotta & Stefanelli 2021)

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*; [Catino, Colazzo & Stefanelli 2017](https://doi.org/10.1016/j.jalgebra.2017.03.035), *Semi-braces and the Yang–Baxter equation*; [Catino, Mazzotta & Stefanelli 2021](https://doi.org/10.1016/j.jalgebra.2021.01.009), *Inverse semi-braces and the Yang-Baxter equation*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*


### Linear Cycle Sets and Equivalence with Right Braces

`PaperLib.Algebra.YangBaxter.LinearCycleSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/YangBaxter/LinearCycleSet.lean) · 127 public theorems · 32 definitions · 1,120 lines

This module develops Rump's **linear cycle sets** (`YangBaxter.LinearCycleSet`), trivial linear cycle sets (`YangBaxter.LinearCycleSet.IsTrivial`), bundled homomorphisms and isomorphisms (`YangBaxter.LinearCycleSetHom`, `YangBaxter.LinearCycleSetEquiv`), automatic cycle-set and non-degeneracy properties including surjectivity onto the permutation group (`YangBaxter.LinearCycleSet.instCycleSet`, `YangBaxter.LinearCycleSet.instIsNondegenerate`, `YangBaxter.LinearCycleSet.sigma_surjective_permGroup`), the inverse-action characterization (`YangBaxter.LinearCycleSet.isLinearCycleSet_iff_sigma_symm`, `YangBaxter.LinearCycleSet.ofSigmaSymm`), Rump's mutually inverse bijective correspondence with right braces (`YangBaxter.RightBrace.toLinearCycleSet`, `YangBaxter.LinearCycleSet.toRightBrace`, `YangBaxter.RightBrace.equivLinearCycleSet`, `YangBaxter.RightBraceHom.equivLinearCycleSetHom`, `YangBaxter.RightBraceEquiv.equivLinearCycleSetEquiv`), and concrete positive and negative witnesses. All results are proved under standard Lean axioms.

**Main declarations**

- `YangBaxter.LinearCycleSet`, `YangBaxter.LinearCycleSet.IsTrivial`, `YangBaxter.TrivialLinearCycleSet`, `YangBaxter.LinearCycleSetHom`, `YangBaxter.LinearCycleSetEquiv`: linear cycle set typeclass, triviality wrapper and predicate, and morphisms.
- `YangBaxter.LinearCycleSet.sigma_zero_left`, `YangBaxter.LinearCycleSet.sigma_zero_right`, `YangBaxter.LinearCycleSet.instCycleSet`, `YangBaxter.LinearCycleSet.sigma_add_sigma_symm`, `YangBaxter.LinearCycleSet.sqInv`, `YangBaxter.LinearCycleSet.instIsNondegenerate`, `YangBaxter.LinearCycleSet.sigma_surjective_permGroup`: automatic algebraic properties, non-degeneracy, and surjectivity onto `YangBaxter.CycleSet.permGroup`.
- `YangBaxter.LinearCycleSet.sigma_symm_add`, `YangBaxter.LinearCycleSet.sigma_symm_sigma_symm`, `YangBaxter.LinearCycleSet.ofSigmaSymm`, `YangBaxter.LinearCycleSet.isLinearCycleSet_iff_sigma_symm`: inverse-action characterization via $a^b = \sigma_b^{-1}(a)$ and $a \circ b = a^b + b$.
- `YangBaxter.RightBrace.toLinearCycleSet`, `YangBaxter.LinearCycleSet.toRightBrace`, `YangBaxter.RightBrace.equivLinearCycleSet`, `YangBaxter.RightBraceHom.equivLinearCycleSetHom`, `YangBaxter.RightBraceEquiv.equivLinearCycleSetEquiv`: bijective correspondence between right braces and linear cycle sets.
- `YangBaxter.LinearCycleSet.exists_nontrivial_isTrivial`, `YangBaxter.LinearCycleSet.exists_nontrivial_finite_not_isTrivial`, `YangBaxter.LinearCycleSet.exists_infinite_noncommutative`, `YangBaxter.LinearCycleSet.not_exists_linearCycleSet_eq_intSubPos`: concrete positive and negative separation witnesses.

**Literature-linked results**

- *theorem, close match* — Proves additivity and inverse-action formulas for linear cycle sets, equivalence of right-brace multiplication maps with cycle-set morphisms, and the noncommutative 3x3 upper-triangular witness. (7 declarations; Rump 2006; Rump 2008)

**Sources**: [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Rump 2006](https://doi.org/10.1016/j.jalgebra.2006.03.040), *Braces, radical rings, and the quantum Yang–Baxter equation*; [Rump 2008](https://doi.org/10.1142/s0219498808002904), *Semidirect products in algebraic logic and solutions of the quantum Yang–Baxter equation*; [Cedó, Jespers & del Río 2009](https://doi.org/10.1090/s0002-9947-09-04927-7), *Involutive Yang-Baxter groups*


### Set-Theoretic and Linear Solutions of the Pentagon Equation

`PaperLib.Algebra.YangBaxter.Pentagon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/YangBaxter/Pentagon.lean) · 92 public theorems · 24 definitions · 1,002 lines

This module develops the module-theoretic and set-theoretic pentagon equations, the Kashaev--Sergeev contravariant linearization on finite function spaces, the Colazzo--Jespers--Kubat commutativity and cocommutativity theorem for involutive solutions, the universal semigroup decomposition $s(x, y) = (x \cdot y, \theta_x(y))$ with its structural characterizations, and the Catino--Mazzotta--Miccoli classification on arbitrary groups via normal subgroups and transversals.

**Main declarations**

- `YangBaxter.tensorSwap23`, `YangBaxter.tensorLeg12`, `YangBaxter.tensorLeg23`, `YangBaxter.tensorLeg13`, `YangBaxter.IsLinearPentagon`, `YangBaxter.IsLinearPentagon.congr`, `YangBaxter.isLinearPentagon_congr_iff`: linear pentagon equation on $V \otimes_R V$.
- `YangBaxter.IsPentagonSolution`, `YangBaxter.IsIdempotentMap`, `YangBaxter.SolEquiv.isPentagonSolution_iff`, `YangBaxter.isPentagonSolution_prodSol`, `YangBaxter.IsPentagonSolution.isCommutative_of_involutive`, `YangBaxter.IsPentagonSolution.isCocommutative_of_involutive`: set-theoretic pentagon solutions.
- `YangBaxter.pullbackMap`, `YangBaxter.funProdTensorEquiv`, `YangBaxter.funTensorEquiv`, `YangBaxter.kashaevSergeevOp`, `YangBaxter.IsPentagonSolution.isLinearPentagon_kashaevSergeevOp`, `YangBaxter.isLinearPentagon_kashaevSergeevOp_iff`: Kashaev--Sergeev contravariant linearization.
- `YangBaxter.isPentagonSolution_iff_assoc_and_theta`, `YangBaxter.IsPentagonSolution.toSemigroup`, `YangBaxter.pentagonMap`, `YangBaxter.IsPentagonTheta`, `YangBaxter.IsNondegenerateTheta`, `YangBaxter.isPentagonSolution_pentagonMap_iff`, `YangBaxter.isIdempotentMap_pentagonMap_iff`, `YangBaxter.isCommutative_pentagonMap_iff`, `YangBaxter.isCocommutative_pentagonMap_iff`, `YangBaxter.IsPentagonThetaIso`: semigroup decomposition and structural characterizations.
- `YangBaxter.forall_mul_inv_mem_iff_exists_mul`, `YangBaxter.groupTheta`, `YangBaxter.isPentagonTheta_groupTheta`, `YangBaxter.thetaOneKer`, `YangBaxter.instNormalThetaOneKer`, `YangBaxter.IsPentagonTheta.isComplement_thetaOneKer_range`, `YangBaxter.isPentagonThetaIso_iff_comp_one`: Catino--Mazzotta--Miccoli group classification.
- `YangBaxter.exists_isPentagonSolution_not_idempotent_not_qybe`, `YangBaxter.not_isPentagonSolution_swap`, `YangBaxter.exists_isQYBESolution_not_isPentagonSolution`: concrete separation witnesses.

**Literature-linked results**

- *theorem, close match* — Proves exact equivalence between set-theoretic pentagon solutions and associative operations paired with pentagon theta maps, characterizes commutativity, and proves the group classification formulas. (7 declarations; Kashaev & Sergeev 1998; Colazzo, Jespers & Kubat 2020; Catino, Mazzotta & Miccoli 2019; Catino, Mazzotta & Stefanelli 2020)

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Majid 1995](https://doi.org/10.1017/cbo9780511613104), *Foundations of Quantum Group Theory*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Kashaev & Sergeev 1998](https://doi.org/10.1007/s002200050391), *On Pentagon, Ten-Term, and Tetrahedron Relations*; [Colazzo, Jespers & Kubat 2020](https://doi.org/10.1007/s00220-020-03862-6), *Set-Theoretic Solutions of the Pentagon Equation*; [Catino, Mazzotta & Miccoli 2019](https://doi.org/10.1080/00927872.2019.1632331), *Set-theoretical solutions of the pentagon equation on groups*; [Catino, Mazzotta & Stefanelli 2020](https://doi.org/10.1007/s00233-020-10100-x), *Set-theoretical solutions of the Yang–Baxter and pentagon equations on semigroups*


### Set-Theoretic Solutions of the Pentagon Equation

`PaperLib.Algebra.YangBaxter.PentagonEquation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/YangBaxter/PentagonEquation.lean) · 83 public theorems · 17 definitions · 904 lines

This module develops the foundational theory of set-theoretic solutions of the pentagon equation $s_{23} \circ s_{13} \circ s_{12} = s_{12} \circ s_{23}$ on a set $S$, reusing the triple-action maps, commutativity predicate, and solution equivalences from `YangBaxter` together with the left-zero semigroup theory from `Semigroup`.

**Main declarations**

- `Pentagon.IsSolution`, `Pentagon.mul`, `Pentagon.theta`, `Pentagon.isSolution_iff_equations`, `Pentagon.toSemigroup`, `Pentagon.solOrder`: the set-theoretic pentagon equation, component operations $x \cdot y = (s(x, y))_1$ and $\theta_x(y) = (s(x, y))_2$, equational characterization, underlying semigroup structure, and order of a bijective solution.
- `Pentagon.IsWeakCommutative`, `Pentagon.isCommutative_iff_equations`, `Pentagon.isCommutative_iff_isWeakCommutative`, `Pentagon.IsNondegenerate`, `Pentagon.thetaPerm`, `Pentagon.assocPermGroup`: weak commutative semigroups, commutativity characterizations (note that `isCommutative_iff_equations` holds for arbitrary maps $S \times S \to S \times S$ without requiring `IsSolution`), non-degeneracy, and the associated permutation group $\mathcal{G}(S, s) \le \mathrm{Perm}(S)$.
- `Pentagon.SolEquiv.isSolution_iff`, `Pentagon.SolEquiv.isCommutative_iff`, `Pentagon.SolEquiv.isNondegenerate_iff`, `Pentagon.SolEquiv.solOrder_eq`, `Pentagon.SolEquiv.toSemigroupMulEquiv`, `Pentagon.SolEquiv.assocPermGroupMulEquiv`: invariance and isomorphism transport along `YangBaxter.SolEquiv`.
- `Pentagon.IsSubsolution`, `Pentagon.IsSubsolution.restrictMap`, `Pentagon.isSolution_restrictMap_iff`, `Pentagon.IsSubsolution.isSolution_restrictMap`, `Pentagon.isSubsolution_iff_subsemigroup_and_theta`: subsolutions and their characterization as $\theta$-closed subsemigroups.
- `Pentagon.isCommutative_of_involutive`, `Pentagon.isNondegenerate_of_involutive`, `Pentagon.isCommutative_of_mul_eq_fst`, `Pentagon.isCommutative_of_isLeftZeroSemigroup`, `Pentagon.bijective_iff_isNondegenerate_of_mul_eq_fst`, `Pentagon.isSubsolution_of_invariant_of_mul_eq_fst`: involutive solutions (always commutative and non-degenerate) and solutions on left-zero semigroups (commutative without needing `IsSolution`, bijective iff non-degenerate, and invariant under $\mathcal{G}(S, s)$-orbits).
- `Pentagon.idemEndMap`, `Pentagon.elemAbelianTwoMap`, `Pentagon.assocPermGroupElemAbelianTwoMapMulEquiv`, `Pentagon.commIdemMap`: standard constructions from idempotent semigroup endomorphisms, elementary abelian $2$-groups, and commuting idempotent maps, together with concrete `[Nontrivial]` positive and negative separation witnesses.

**Literature-linked results**

- *theorem, close match* — Proves automatic non-degeneracy of involutive pentagon solutions, closure of subsolutions, weak commutativity for left-zero semigroups, and exact criteria for elementary abelian 2-group and commuting-idempotent solutions. (8 declarations; Colazzo, Jespers & Kubat 2020; Catino, Mazzotta & Stefanelli 2020; Catino, Mazzotta & Miccoli 2019)

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Colazzo, Jespers & Kubat 2020](https://doi.org/10.1007/s00220-020-03862-6), *Set-Theoretic Solutions of the Pentagon Equation*; [Catino, Mazzotta & Stefanelli 2020](https://doi.org/10.1007/s00233-020-10100-x), *Set-theoretical solutions of the Yang–Baxter and pentagon equations on semigroups*; [Kashaev & Sergeev 1998](https://doi.org/10.1007/s002200050391), *On Pentagon, Ten-Term, and Tetrahedron Relations*; [Catino, Mazzotta & Miccoli 2019](https://doi.org/10.1080/00927872.2019.1632331), *Set-theoretical solutions of the pentagon equation on groups*


### Rump $q$-Cycle Sets, Yang--Baxter Correspondence, Retraction, and Skew Braces

`PaperLib.Algebra.YangBaxter.QCycleSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/YangBaxter/QCycleSet.lean) · 64 public theorems · 39 definitions · 1,315 lines

This module formalizes Rump's **$q$-cycle sets** (`YangBaxter.QCycleSet`), regularity and non-degeneracy (`YangBaxter.QCycleSet.IsRegular`, `YangBaxter.QCycleSet.IsNondegenerate`), Rump's construction of bijective non-degenerate set-theoretic solutions of the Yang--Baxter equation (`YangBaxter.QCycleSet.toYBE`, `YangBaxter.QCycleSet.isNondegenerateYBESolution_toYBE`), sub-$q$-cycle sets, homomorphisms, isomorphisms, congruences, the retraction congruence $\sim_{\mathrm{Ret}}$ and iterated retractions (`YangBaxter.QCycleSet.Ret`, `YangBaxter.QCycleSet.iterRet`), indecomposability and permutation-group transitivity (`YangBaxter.QCycleSet.IsIndecomposable`), dynamical pairs and dynamical extensions (`YangBaxter.QCycleSet.DynamicalExt`, `YangBaxter.QCycleSet.exists_dynamicalExt_equiv`), and the canonical non-degenerate $q$-cycle set structure on every Guarnieri--Vendramin skew left brace (`SkewLeftBrace.instQCycleSet`).

**Main declarations**

- `YangBaxter.QCycleSet`, `YangBaxter.QCycleSet.IsRegular`, `YangBaxter.QCycleSet.delta`, `YangBaxter.QCycleSet.sqMul`, `YangBaxter.QCycleSet.sqColon`, `YangBaxter.QCycleSet.IsNondegenerate`, `YangBaxter.CycleSet.toQCycleSet`, `YangBaxter.QCycleSet.toCycleSet`: $q$-cycle sets, regularity, non-degeneracy, and embedding of Rump cycle sets.
- `YangBaxter.QCycleSet.toYBE`, `YangBaxter.QCycleSet.toYBEInv`, `YangBaxter.QCycleSet.bijective_toYBE`, `YangBaxter.QCycleSet.isYBESolution_toYBE`, `YangBaxter.QCycleSet.isNondegenerateYBESolution_toYBE`: Rump's bijective non-degenerate set-theoretic Yang--Baxter solution associated to a non-degenerate $q$-cycle set.
- `YangBaxter.SubQCycleSet`, `YangBaxter.SubQCycleSet.closure`, `YangBaxter.SubQCycleSet.ofMulColonClosed`, `YangBaxter.QCycleSetHom`, `YangBaxter.QCycleSetEquiv`, `YangBaxter.QCycleSet.IsCongruence`, `YangBaxter.QCycleSet.IsCongruence.of_finite`, `YangBaxter.QCycleSet.instQCycleSetQuotient`: sub-$q$-cycle sets, morphisms, congruences, and quotients.
- `YangBaxter.QCycleSet.retractSetoid`, `YangBaxter.QCycleSet.Ret`, `YangBaxter.QCycleSet.retHom`, `YangBaxter.QCycleSet.iterRet`, `YangBaxter.QCycleSet.IsIrretractable`, `YangBaxter.QCycleSet.permGroup`, `YangBaxter.QCycleSet.IsIndecomposable`, `YangBaxter.QCycleSet.isIndecomposable_iff_pretransitive`: retraction congruence, iterated retractions, irretractability, and indecomposability.
- `YangBaxter.QCycleSet.IsDynamicalPair`, `YangBaxter.QCycleSet.DynamicalExt`, `YangBaxter.QCycleSet.exists_dynamicalExt_equiv`: dynamical extensions and covering theorem for epimorphisms out of indecomposable regular $q$-cycle sets.
- `SkewLeftBrace.sigmaPerm`, `SkewLeftBrace.deltaPerm`, `SkewLeftBrace.instQCycleSet`, `SkewLeftBrace.isNondegenerate_qCycleSet`, `LeftBrace.toQCycleSet_eq_instQCycleSet`, `YangBaxter.exists_nontrivial_qCycleSet_not_cycleSet`: canonical non-degenerate $q$-cycle set on a skew left brace and separation witness.

**Literature-linked results**

- *theorem, close match* — Proves bijectivity of Rump's q-cycle-set Yang-Baxter map, surjectivity of iterated retraction steps, and equivalence of indecomposability with pretransitivity of the permutation group action. (8 declarations; Rump 2019; Smoktunowicz & Vendramin 2018)

**Sources**: [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Rump 2019](https://doi.org/10.1016/j.jalgebra.2018.11.007), *A covering theory for non-involutive set-theoretic solutions to the Yang–Baxter equation*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*; [Bachiller 2018](https://doi.org/10.1142/s0218216518500554), *Solutions of the Yang–Baxter equation associated to skew left braces, with applications to racks*


### Quasi-Bijective, Matched-Product, and Strong-Semilattice Yang--Baxter Solutions

`PaperLib.Algebra.YangBaxter.QuasiBijective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/YangBaxter/QuasiBijective.lean) · 69 public theorems · 10 definitions · 1,213 lines

This module develops three foundational constructions for set-theoretic solutions of the braid (Yang--Baxter) equation:

1. **Commuting semigroup inverses and quasi-bijective solutions**: `YangBaxter.IsCommInverse` and `YangBaxter.IsQuasiBijective`, with symmetry, uniqueness, `YangBaxter.SolEquiv` invariance, and embeddings from bijective and $r^3 = r$ solutions.
2. **Quasi-left, quasi-right, and quasi-non-degenerate maps**: `YangBaxter.IsQuasiLeftNondegenerate`, `YangBaxter.IsQuasiRightNondegenerate`, and `YangBaxter.IsQuasiNondegenerate`, with uniqueness of commuting translation inverses, implication from classical left-right non-degeneracy, `YangBaxter.SolEquiv` invariance, and nontrivial separation witnesses.
3. **Matched products of set-theoretic solutions**: `YangBaxter.MatchedProductSolSystem` and `YangBaxter.matchedProductSol`, proving under standard Lean axioms that the matched product of two set-theoretic Yang--Baxter solutions is again a set-theoretic Yang--Baxter solution, with a nontrivial twisted example.
4. **Strong semilattices of set-theoretic solutions**: `YangBaxter.SolStrongSemilatticeBundle` and `YangBaxter.strongSemilatticeSol`, proving under standard Lean axioms that the strong semilattice sum over a meet-semilattice is a Yang--Baxter solution, with fiber homomorphisms and a varying-fiber witness.

**Main declarations**

- `YangBaxter.IsCommInverse`, `YangBaxter.IsQuasiBijective`, `YangBaxter.IsQuasiBijective.existsUnique_inv`, `YangBaxter.IsYBESolution.isQuasiBijective_of_bijective`, `YangBaxter.IsYBESolution.isQuasiBijective_of_cube_eq`, `YangBaxter.IsQuasiBijective.solEquiv`.
- `YangBaxter.IsQuasiLeftNondegenerate`, `YangBaxter.IsQuasiRightNondegenerate`, `YangBaxter.IsQuasiNondegenerate`, `YangBaxter.isQuasiLeftNondegenerate_unique`, `YangBaxter.isQuasiRightNondegenerate_unique`, `YangBaxter.IsLeftRightNondegenerate.isQuasiNondegenerate`, `YangBaxter.IsQuasiNondegenerate.solEquiv`, and separation witnesses.
- `YangBaxter.MatchedProductSolSystem`, `YangBaxter.matchedProductSol`, `YangBaxter.ybeLeft_matchedProductSol`, `YangBaxter.ybeRight_matchedProductSol`, `YangBaxter.isYBESolution_matchedProductSol`, and nontrivial twisted witness.
- `YangBaxter.SolStrongSemilatticeBundle`, `YangBaxter.strongSemilatticeSol`, `YangBaxter.strongSemilatticeSol_of_le`, `YangBaxter.strongSemilatticeSol_mk_mk`, `YangBaxter.isYBESolution_strongSemilatticeSol`, and varying-fiber witness.

**Literature-linked results**

- *theorem, close match* — Proves uniqueness of commuting inverses, invariance of quasi-bijectivity and quasi-non-degeneracy under solution equivalence, idempotent-twist examples, and specialization of matched products to direct products. (8 declarations; Catino, Mazzotta, Miccoli & Stefanelli 2022; Gateva-Ivanova & Majid 2008; Płonka 1967)

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*; [Catino, Mazzotta, Miccoli & Stefanelli 2022](https://doi.org/10.1007/s00233-022-10264-8), *Set-theoretic solutions of the Yang–Baxter equation associated to weak braces*; [Gateva-Ivanova & Majid 2008](https://doi.org/10.1016/j.jalgebra.2007.10.035), *Matched pairs approach to set theoretic solutions of the Yang–Baxter equation*; [Płonka 1967](https://doi.org/10.4064/fm-61-2-183-189), *On a method of construction of abstract algebras*


### Set-Theoretic Reflections, Guitar Maps, and $k$-Derived Solutions

`PaperLib.Algebra.YangBaxter.Reflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/YangBaxter/Reflection.lean) · 50 public theorems · 10 definitions · 733 lines

This module formalizes set-theoretic solutions of the right reflection equation with respect to a map $r : X \times X \to X \times X$, the Lebed--Vendramin $k$-guitar map $J^k(a, b) = (\rho_{k(b)}(a), b)$ and $k$-derived solution $r^{(k)} = J^k \circ r \circ (J^k)^{-1}$, the explicit Drinfeld-twist verification that $J^k$ twists $r$ into a new Yang--Baxter solution $r^{(k)}$, iterated reflection twists and their composition criterion, permutation solutions and their right-derived solutions and reflections, and nontrivial separation witnesses.

**Main declarations**

- `YangBaxter.mapK2`, `YangBaxter.IsReflection`, `YangBaxter.isReflection_iff_components`, `YangBaxter.isReflection_id`: the right reflection equation $k_2 r k_2 r = r k_2 r k_2$ and its component characterization.
- `YangBaxter.IsLeftRightNondegenerate.isRightNondegenerate`, `YangBaxter.isYBESolution_iff_components`: right non-degeneracy transfer and componentwise Yang--Baxter equations.
- `YangBaxter.guitarMap`, `YangBaxter.guitarMapEquiv`, `YangBaxter.kDerived`, `YangBaxter.kDerived_apply`, `YangBaxter.rightDerivedSol`, `YangBaxter.rightDerivedSol_apply`: the $k$-guitar map $J^k$, the $k$-derived solution $r^{(k)}$, and the right-derived solution $r'$.
- `YangBaxter.guitarPhi`, `YangBaxter.guitarPsi`, `YangBaxter.bijective_guitarPhi`, `YangBaxter.bijective_guitarPsi`, `YangBaxter.guitarMap_dt1`, `YangBaxter.guitarMap_dt2`, `YangBaxter.guitarMap_dt3`, `YangBaxter.isYBESolution_kDerived`, `YangBaxter.isRightNondegenerate_kDerived`, `YangBaxter.injective_ybeLeft_kDerived`, `YangBaxter.bijective_ybeLeft_kDerived_of_finite`, `YangBaxter.isNondegenerateYBESolution_kDerived_of_finite`: the explicit Drinfeld-twist triple $(J^k, \Phi, \Psi)$ and preservation of Yang--Baxter and non-degenerate solutions under $k$-derivation.
- `YangBaxter.iteratedRightComp`, `YangBaxter.kDerived_kDerived_apply`, `YangBaxter.kDerived_kDerived_eq_kDerived_iff`, `YangBaxter.kDerived_kDerived_eq_self_iff`, `YangBaxter.rightDerivedSol_kDerived`: explicit formula and composition criterion for iterated reflection twists $(r^{(k)})^{(h)}$.
- `YangBaxter.permSol`, `YangBaxter.bijective_permSol`, `YangBaxter.isRightNondegenerate_permSol`, `YangBaxter.isNondegenerateYBESolution_permSol`, `YangBaxter.rightDerivedSol_permSol`, `YangBaxter.isReflection_permSol_one_iff`: permutation solutions $(a, b) \mapsto (\lambda(b), \rho(a))$, their right-derived solutions, and the commutation criterion for reflections when $\rho = 1$.
- `YangBaxter.exists_nontrivial_isReflection`, `YangBaxter.exists_nontrivial_not_isReflection`: positive and negative nontrivial separation witnesses for `YangBaxter.IsReflection`.

**Literature-linked results**

- *theorem, close match* — Proves bijectivity and the Drinfeld-twist cocycle identity for the k-guitar map, shows r^{(k)} is a (non-degenerate) Yang-Baxter solution, characterizes iterated k-derived composition, and classifies reflections of permutation solutions. (8 declarations; Caudrelier, Crampé & Zhang 2013; De Commer 2019; Doikou & Smoktunowicz 2021; Doikou 2021)

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Majid 1995](https://doi.org/10.1017/cbo9780511613104), *Foundations of Quantum Group Theory*; [Caudrelier, Crampé & Zhang 2013](https://doi.org/10.1088/1751-8113/46/9/095203), *Set-theoretical reflection equation: classification of reflection maps*; [De Commer 2019](https://doi.org/10.1017/s0013091519000129), *Actions of skew braces and set-theoretic solutions of the reflection equation*; [Doikou & Smoktunowicz 2021](https://doi.org/10.1007/s11005-021-01437-7), *Set-theoretic Yang–Baxter & reflection equations and quantum group symmetries*; [Doikou 2021](https://doi.org/10.1088/1751-8121/ac219e), *Set-theoretic Yang–Baxter equation, braces and Drinfeld twists*


### Right Braces, Opposite Correspondence, Two-Sided Braces, and Ring Multiplication

`PaperLib.Algebra.YangBaxter.RightBrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/YangBaxter/RightBrace.lean) · 115 public theorems · 34 definitions · 1,034 lines

This module develops **right braces** (`YangBaxter.RightBrace`), trivial right braces (`YangBaxter.TrivialRightBrace`), the right $\lambda$-action homomorphism (`YangBaxter.RightBrace.lambdaOp : Aᵐᵒᵖ →* Multiplicative (AddAut A)`), bundled morphisms (`YangBaxter.RightBraceHom`, `YangBaxter.RightBraceEquiv`), opposite duality with `LeftBrace` via `MulOpposite`, **two-sided braces** (`YangBaxter.TwoSidedBrace`), and ring-multiplication characterizations of left and right braces (`LeftBrace.isLeftBrace_circle_iff`, `YangBaxter.RightBrace.isRightBrace_circle_iff`). All results are proved under standard Lean axioms.

**Main declarations**

- `YangBaxter.RightBrace`, `YangBaxter.RightBrace.zero_mul`, `YangBaxter.RightBrace.one_eq_zero`, `YangBaxter.RightBrace.mul_zero`, `YangBaxter.RightBrace.add_mul`, `YangBaxter.RightBrace.neg_mul`, `YangBaxter.RightBrace.sub_mul_sub`, `YangBaxter.RightBrace.IsTrivial`: right brace typeclass, core identities, and trivial right brace predicate.
- `YangBaxter.RightBrace.lambdaOpFun`, `YangBaxter.RightBrace.lambdaOpAddEquiv`, `YangBaxter.RightBrace.lambdaOp`, `YangBaxter.RightBrace.lambdaOpFun_mul_apply`, `YangBaxter.RightBrace.mul_eq_lambdaOp_add`, `YangBaxter.RightBrace.add_eq_lambdaOp_inv_mul`, `YangBaxter.RightBrace.inv_eq_neg_lambdaOp_inv`, `YangBaxter.RightBrace.isTrivial_iff_lambdaOp_eq_one`: right $\lambda$-action and identities.
- `YangBaxter.TrivialRightBrace`, `YangBaxter.RightBraceHom`, `YangBaxter.RightBraceEquiv`: trivial right braces and morphisms.
- `LeftBrace.toRightBraceMulOpposite`, `YangBaxter.RightBrace.toLeftBraceMulOpposite`, `LeftBrace.equivRightBraceMulOpposite`, `YangBaxter.RightBrace.equivLeftBraceMulOpposite`, `LeftBrace.mul_add_add_self_iff_mulOpposite`: opposite duality between left and right braces.
- `YangBaxter.TwoSidedBrace`, `YangBaxter.TwoSidedBrace.toRightBrace`, `YangBaxter.TwoSidedBrace.ofLeftBraceOfCommGroup`, `YangBaxter.TwoSidedBrace.ofRightBraceOfCommGroup`, `TrivialLeftBrace.instTwoSidedBrace`: two-sided braces.
- `LeftBrace.ringMul`, `YangBaxter.RightBrace.ringMul`, `YangBaxter.RightBrace.IsRightBraceCircle`, `YangBaxter.RightBrace.isRightBrace_circle_iff`, `LeftBrace.IsLeftBraceCircle`, `LeftBrace.isLeftBrace_circle_iff`: ring multiplication and characterizations.
- `YangBaxter.instTwoSidedBraceZMod4LeftBrace`, `YangBaxter.Dihedral6LeftBrace`, `YangBaxter.Dihedral6LeftBrace.not_rightBrace_law`, `YangBaxter.Dihedral6LeftBrace.not_isRightBraceCircle_ringMul`: nontrivial two-sided and non-two-sided witnesses.

**Literature-linked results**

- *theorem, close match* — Proves right-brace distributivity and triviality identities, circle-product characterizations of left and right braces, and non-two-sidedness of the dihedral order-6 left brace. (7 declarations; Rump 2006; Cedó, Jespers & del Río 2009; Nasybullov 2019)

**Sources**: [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Rump 2006](https://doi.org/10.1016/j.jalgebra.2006.03.040), *Braces, radical rings, and the quantum Yang–Baxter equation*; [Cedó, Jespers & del Río 2009](https://doi.org/10.1090/s0002-9947-09-04927-7), *Involutive Yang-Baxter groups*; [Nasybullov 2019](https://doi.org/10.1016/j.jalgebra.2019.05.005), *Connections between properties of the additive and the multiplicative groups of a two-sided skew brace*


### Right Brace Ideals, Factor Braces, Modules, the Socle, and Retraction

`PaperLib.Algebra.YangBaxter.RightBraceIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/YangBaxter/RightBraceIdeal.lean) · 101 public theorems · 18 definitions · 988 lines

This module develops right ideals, two-sided ideals, simple right braces, and factor right braces (`YangBaxter.RightBrace.IsRightIdeal`, `YangBaxter.RightBrace.IsIdeal`, `YangBaxter.RightBrace.IsSimple`, `YangBaxter.RightBrace.instRightBraceQuotient`, `YangBaxter.RightBrace.Quotient.mk`), right brace modules (`YangBaxter.RightBrace.Module`, `YangBaxter.RightBrace.Module.equivAddAutHom`, `YangBaxter.RightBrace.instModuleSelf`, `YangBaxter.RightBrace.IsRightIdeal.instModule`), the socle ideal (`YangBaxter.RightBrace.socle`), the canonical non-degenerate cycle set of a right brace (`YangBaxter.RightBrace.toCycleSet`, `YangBaxter.RightBrace.isNondegenerate_toCycleSet`, `YangBaxter.RightBraceHom.toCycleSetHom`, `YangBaxter.RightBraceEquiv.toCycleSetEquiv`), and the retraction isomorphism (`YangBaxter.RightBrace.retEquivQuotientSocle`, `YangBaxter.RightBrace.retCycleSetEquivQuotientSocle`), together with concrete witnesses on `ZMod4LeftBraceᵐᵒᵖ`, `Dihedral6LeftBraceᵐᵒᵖ`, and `TrivialRightBrace (ZMod 2)`. All results are proved under standard Lean axioms.

**Main declarations**

- `YangBaxter.RightBrace.IsRightIdeal`, `YangBaxter.RightBrace.IsIdeal`, `YangBaxter.RightBrace.IsSimple`, `YangBaxter.RightBrace.IsRightIdeal.toAddSubgroup`, `YangBaxter.RightBrace.toSubgroupOfLambdaOpInvariant`, `YangBaxter.RightBrace.IsRightIdeal.normal_iff_lambdaOp_sub_mem`, `YangBaxter.RightBrace.IsRightIdeal.isIdeal_iff_ringMul_mem`: right ideals, ideals, simplicity, additive subgroup correspondence, and star-product characterizations.
- `YangBaxter.RightBrace.mul_inv_mem_iff_sub_mem`, `YangBaxter.RightBrace.instRightBraceQuotient`, `YangBaxter.RightBrace.Quotient.mk`, `YangBaxter.RightBrace.Quotient.ker_mk`, `YangBaxter.RightBrace.Quotient.addKer_mk`, `YangBaxter.RightBraceHom.map_ringMul`: coset coincidence and factor right braces.
- `YangBaxter.RightBrace.Module`, `YangBaxter.RightBrace.Module.equivAddAutHom`, `YangBaxter.RightBrace.instModuleSelf`, `YangBaxter.RightBrace.IsRightIdeal.instModule`: right brace modules, additive-automorphism anti-representation equivalence, and canonical instances.
- `YangBaxter.RightBrace.socle`, `YangBaxter.RightBrace.instIsIdealSocle`, `YangBaxter.RightBrace.isTrivial_iff_socle_eq_top`, `YangBaxter.RightBrace.mem_socle_iff_ringMul`, `YangBaxter.RightBrace.mem_socle_iff_ringMul_add`: the socle ideal and ring-multiplication characterizations.
- `YangBaxter.RightBrace.toCycleSet`, `YangBaxter.RightBrace.isNondegenerate_toCycleSet`, `YangBaxter.RightBraceHom.toCycleSetHom`, `YangBaxter.RightBraceEquiv.toCycleSetEquiv`, `YangBaxter.RightBrace.retEquivQuotientSocle`, `YangBaxter.RightBrace.retCycleSetEquivQuotientSocle`: canonical non-degenerate cycle set, functoriality, and retraction cycle-set isomorphism.
- `YangBaxter.instRightBraceZMod4LeftBraceMulOpposite`, `YangBaxter.instRightBraceDihedral6LeftBraceMulOpposite`, `YangBaxter.RightBrace.isSimple_trivialRightBrace_zmod2`, `YangBaxter.RightBrace.zmod4Op_socle_ne_bot_and_ne_top`, `YangBaxter.RightBrace.zmod4Op_module_act_ne_zero`: concrete witnesses.

**Literature-linked results**

- *theorem, close match* — Proves star-product characterizations of two-sided ideals and the socle, quotient kernel formulas, and Rump's theorem identifying the retraction congruence of a right brace with congruence modulo Soc(A). (7 declarations; Rump 2006; Konovalov, Smoktunowicz & Vendramin 2018; Cedó, Smoktunowicz & Vendramin 2018)

**Sources**: [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Rump 2006](https://doi.org/10.1016/j.jalgebra.2006.03.040), *Braces, radical rings, and the quantum Yang–Baxter equation*; [Konovalov, Smoktunowicz & Vendramin 2018](https://doi.org/10.1080/10586458.2018.1492476), *On skew braces and their ideals*; [Cedó, Smoktunowicz & Vendramin 2018](https://doi.org/10.1112/plms.12209), *Skew left braces of nilpotent type*


### Set-Theoretic Solutions of the Quantum Yang--Baxter Equation and Their Categories

`PaperLib.Algebra.YangBaxter.SetTheoretic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/YangBaxter/SetTheoretic.lean) · 106 public theorems · 47 definitions · 1,163 lines

This module extends `PaperLib.Algebra.LeftBrace.YangBaxter` with the set-theoretic quantum Yang--Baxter equation (QYBE), its bi-magma characterization and equivalence with the braid equation via coordinate twist, unitarity, diagonal type, the left-right / right-left non-degeneracy dictionary, Baaj--Long--Skandalis (BLS), Lyubashenko-type, and Frobenius--Separability (FS) solutions, morphisms and automorphism groups, the categories `YangBaxter.QSolCat`, `YangBaxter.BraidSolCat`, and `YangBaxter.LyubashenkoCat`, binary products, and categorical invariance of Barr-exactness and binary products across equivalences of categories.

**Main declarations**

- `YangBaxter.map13`, `YangBaxter.IsQYBESolution`, `YangBaxter.isQYBESolution_iff_bimag`, `YangBaxter.isYBESolution_iff_isQYBESolution_swap_comp`, `YangBaxter.isQYBESolution_iff_isYBESolution_swap_comp`: QYBE, bi-magma axioms, braid dictionary.
- `YangBaxter.IsUnitary`, `YangBaxter.IsDiagonal`, `YangBaxter.IsLeftRightNondegenerate`, `YangBaxter.IsRightLeftNondegenerate`, `YangBaxter.isLeftRightNondegenerate_iff_swap_comp_rightLeft`: unitarity, diagonal type, and non-degeneracy dictionary.
- `YangBaxter.IsCommutative`, `YangBaxter.IsCocommutative`, `YangBaxter.IsLongSolution`, `YangBaxter.IsBLS`, `YangBaxter.IsLyubashenkoType`, `YangBaxter.isLyubashenkoType_iff_exists_partition`, `YangBaxter.IsFSSolution`: BLS, Lyubashenko-type, and FS solutions.
- `YangBaxter.IsSolHom`, `YangBaxter.SolEquiv`, `YangBaxter.SolAut`, `YangBaxter.solAutSwapCompMulEquiv`: homomorphisms, equivalences, automorphism groups, and isomorphism invariants.
- `YangBaxter.QSolCat`, `YangBaxter.BraidSolCat`, `YangBaxter.braidEquivQSol`, `YangBaxter.prodSol`, `YangBaxter.LyubashenkoCat`, `YangBaxter.lyubashenkoToQSol`: bundled categories, binary products, and sub-solution closure.
- `YangBaxter.exists_isKernelPair_of_equivalence_isBarrExact`, `YangBaxter.isEmpty_equivalence_of_not_effective_of_isBarrExact`, `YangBaxter.isEmpty_equivalence_of_not_hasBinaryProducts`: categorical equivalence obstructions.
- Positive and negative nontrivial separation witnesses for all main solution classes.

**Literature-linked results**

- *theorem, close match* — Proves the bi-magma characterization of QYBE, equivalence of unitarity with braid involutivity, characterizations of BLS, Lyubashenko, and Frobenius-separability solutions, and invariance under solution equivalence. (8 declarations; Drinfeld 1992; Etingof, Schedler & Soloviev 1999; Baaj & Skandalis 1993; Lu, Yan & Zhu 2000)

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Majid 1995](https://doi.org/10.1017/cbo9780511613104), *Foundations of Quantum Group Theory*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Drinfeld 1992](https://doi.org/10.1007/bfb0101175), *On some unsolved problems in quantum group theory*; [Etingof, Schedler & Soloviev 1999](https://doi.org/10.1215/s0012-7094-99-10007-x), *Set-theoretical solutions to the quantum Yang-Baxter equation*; [Baaj & Skandalis 1993](https://doi.org/10.24033/asens.1677), *Unitaires multiplicatifs et dualité pour les produits croisés de C*-algèbres*; [Turaev 1988](https://doi.org/10.1007/bf01393746), *The Yang-Baxter equation and invariants of links*; [Lu, Yan & Zhu 2000](https://doi.org/10.1215/s0012-7094-00-10411-5), *On the set-theoretical Yang-Baxter equation*


### Skew Left Braces and Guarnieri--Vendramin Solutions of the Yang--Baxter Equation

`PaperLib.Algebra.YangBaxter.SkewBrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/YangBaxter/SkewBrace.lean) · 58 public theorems · 10 definitions · 573 lines

This module formalizes Guarnieri--Vendramin **skew left braces** $(A, +, \cdot)$—where $(A, +)$ and $(A, \cdot)$ are (not necessarily abelian) groups on the same carrier satisfying $a \cdot (b + c) = a \cdot b - a + a \cdot c$—together with the additive automorphism action $\lambda : A \to \mathrm{Aut}(A, +)$, trivial skew left braces on arbitrary additive groups, the canonical embedding of `LeftBrace` into `SkewLeftBrace`, and the Guarnieri--Vendramin construction of bijective non-degenerate set-theoretic solutions of the Yang--Baxter equation.

**Main declarations**

- `SkewLeftBrace`, `SkewLeftBrace.mul_zero`, `SkewLeftBrace.one_eq_zero`, `SkewLeftBrace.zero_mul`, `SkewLeftBrace.mul_neg`, `SkewLeftBrace.mul_sub`: skew left brace typeclass and basic identities.
- `SkewLeftBrace.lambdaFun`, `SkewLeftBrace.lambdaAddAut`, `SkewLeftBrace.lambda`, `SkewLeftBrace.mul_eq_add_lambdaFun`, `SkewLeftBrace.add_eq_mul_lambdaFun_inv`, `SkewLeftBrace.IsTrivial`, `SkewLeftBrace.isTrivial_iff_lambda_eq_one`: the $\lambda$-action homomorphism into `Multiplicative (AddAut A)` and triviality characterization.
- `TrivialSkewLeftBrace`, `TrivialSkewLeftBrace.instSkewLeftBrace`, `TrivialSkewLeftBrace.isTrivial`, `LeftBrace.toSkewLeftBrace`: trivial skew left braces on arbitrary (possibly non-abelian) additive groups and canonical inclusion of left braces.
- `SkewLeftBrace.rhoFun`, `SkewLeftBrace.lambdaFun_mul_rhoFun`, `SkewLeftBrace.lambdaFun_mul_right`, `SkewLeftBrace.rhoFun_mul`, `SkewLeftBrace.rhoFun_one`, `SkewLeftBrace.rhoFun_inv_rhoFun`, `SkewLeftBrace.rhoFun_rhoFun_inv`: the right map $\rho_b(a) = (\lambda_a(b))^{-1} \cdot a \cdot b$ and its anti-action laws.
- `SkewLeftBrace.toBraidSolution`, `SkewLeftBrace.toBraidSolutionInv`, `SkewLeftBrace.toBraidSolution_leftInverse`, `SkewLeftBrace.toBraidSolution_rightInverse`, `SkewLeftBrace.bijective_toBraidSolution`, `SkewLeftBrace.isYBESolution_toBraidSolution`, `SkewLeftBrace.isNondegenerateYBESolution_toBraidSolution`: Guarnieri--Vendramin bijective non-degenerate set-theoretic Yang--Baxter solution associated to any skew left brace.
- `SkewLeftBrace.exists_nonabelian_trivial_skewLeftBrace`, `SkewLeftBrace.exists_nontrivial_isTrivial`, `SkewLeftBrace.exists_nontrivial_not_isTrivial`: concrete non-abelian, positive, and negative separation witnesses.

**Literature-linked results**

- *theorem, close match* — Proves the fundamental skew-brace identities, factorization lambda_a(b) * rho_b(a) = a * b, anti-homomorphism law for rho, bijectivity and Yang-Baxter equation for the canonical braid solution, and a nonabelian trivial witness. (9 declarations; Smoktunowicz & Vendramin 2018; Bachiller 2018; Cedó, Smoktunowicz & Vendramin 2018)

**Sources**: [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*; [Bachiller 2018](https://doi.org/10.1142/s0218216518500554), *Solutions of the Yang–Baxter equation associated to skew left braces, with applications to racks*; [Lu, Yan & Zhu 2000](https://doi.org/10.1215/s0012-7094-00-10411-5), *On the set-theoretical Yang-Baxter equation*; [Cedó, Smoktunowicz & Vendramin 2018](https://doi.org/10.1112/plms.12209), *Skew left braces of nilpotent type*


### The Ascending Socle Series and Two-Sided Brace Nilpotency

`PaperLib.Algebra.YangBaxter.SocleSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/YangBaxter/SocleSeries.lean) · 45 public theorems · 8 definitions · 631 lines

This module develops the **ascending socle series** (`YangBaxter.RightBrace.socleSeries`) of a right brace, its ideal and monotonicity properties (`YangBaxter.RightBrace.instIsIdealSocleSeries`, `YangBaxter.RightBrace.socleSeries_mono`), its characterization via right-associated iterated ring products (`YangBaxter.RightBrace.rightFoldRingMul`, `YangBaxter.RightBrace.mem_socleSeries_iff_rightFoldRingMul`), the nilpotency criterion for two-sided braces in terms of $(n + 1)$-fold products in `PaperLib.YangBaxter.RingOfTwoSidedBrace` (`NonUnitalRing.finProd`, `YangBaxter.RingOfTwoSidedBrace.toBrace_finProd`, `YangBaxter.TwoSidedBrace.socleSeries_eq_top_iff`, `YangBaxter.TwoSidedBrace.socleSeries_eq_top_iff_list_prod`), and concrete separation witnesses on `YangBaxter.Unitri3F2RightBrace`, `ZMod4LeftBraceᵐᵒᵖ`, `ZMod4LeftBrace`, `PaperLib.YangBaxter.AdjointBrace PaperLib.NonUnitalRing.strictUpperTri3Rat`, `YangBaxter.Dihedral6LeftBraceᵐᵒᵖ`, and `YangBaxter.TrivialRightBrace (ZMod 2)`. All results are proved under standard Lean axioms.

**Main declarations**

- `YangBaxter.RightBrace.socleSeries`, `YangBaxter.RightBrace.instIsIdealSocleSeries`, `YangBaxter.RightBrace.mem_socleSeries_succ_iff_mk_mem_socle`, `YangBaxter.RightBrace.mem_socleSeries_succ_iff`, `YangBaxter.RightBrace.socleSeries_one_eq_socle`, `YangBaxter.RightBrace.socleSeries_mono`, `YangBaxter.RightBrace.socleSeries_eq_bot_of_socle_eq_bot`: ascending socle series, ideal structure, step recursion, and monotonicity.
- `YangBaxter.RightBrace.rightFoldRingMul`, `YangBaxter.RightBrace.mem_socleSeries_iff_rightFoldRingMul`: right-associated iterated ring multiplication and membership characterization of $\mathrm{Soc}_n(A)$.
- `NonUnitalRing.finProd`, `NonUnitalRing.inr_finProd`, `YangBaxter.RingOfTwoSidedBrace.toBrace_finProd`, `YangBaxter.TwoSidedBrace.socleSeries_eq_top_iff`, `YangBaxter.TwoSidedBrace.socleSeries_eq_top_iff_list_prod`: $(n + 1)$-fold ring products and nilpotency criterion for two-sided braces.
- `YangBaxter.Unitri3F2RightBrace`, `YangBaxter.Unitri3F2RightBrace.socle_eq_bot`, `YangBaxter.Unitri3F2RightBrace.socleSeries_eq_bot`, `YangBaxter.RightBrace.zmod4Op_socleSeries_one_ne_top_and_two_eq_top`, `YangBaxter.RightBrace.zmod4_socleSeries_one_ne_top_and_two_eq_top`, `YangBaxter.RightBrace.adjoint_strictUpperTri3Rat_socleSeries_one_ne_top`, `YangBaxter.RightBrace.adjoint_strictUpperTri3Rat_socleSeries_two_and_three_eq_top`, `YangBaxter.RightBrace.dihedral6Op_socle_and_socleSeries_witness`, `YangBaxter.RightBrace.exists_nontrivial_socle_eq_bot`, `YangBaxter.RightBrace.exists_nontrivial_isSimple`, `YangBaxter.RightBrace.exists_nontrivial_not_isSimple`: concrete finite and infinite separation witnesses.

**Literature-linked results**

- *theorem, close match* — Proves monotonicity and vanishing persistence of the socle series, characterizes right nilpotency of two-sided braces via vanishing of iterated radical-ring products, and gives explicit simple and nilpotent witnesses. (8 declarations; Rump 2006; Cedó, Smoktunowicz & Vendramin 2018; Smoktunowicz 2018)

**Sources**: [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Rump 2006](https://doi.org/10.1016/j.jalgebra.2006.03.040), *Braces, radical rings, and the quantum Yang–Baxter equation*; [Cedó, Smoktunowicz & Vendramin 2018](https://doi.org/10.1112/plms.12209), *Skew left braces of nilpotent type*; [Smoktunowicz 2018](https://doi.org/10.1090/tran/7179), *On Engel groups, nilpotent groups, rings, braces and the Yang-Baxter equation*


### Płonka Sums of Shelves and Strong Semilattices of Yang--Baxter Solutions

`PaperLib.Algebra.YangBaxter.StrongSemilattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/YangBaxter/StrongSemilattice.lean) · 31 public theorems · 17 definitions · 568 lines

This module formalizes Płonka sums of left shelves over meet-semilattices, the three-equation component characterization for set-theoretic solutions of the braid (Yang--Baxter) equation, and strong semilattices of set-theoretic Yang--Baxter solutions, together with nontrivial witnesses whose left multiplications or solution maps fail to be bijective.

**Main declarations**

- `Shelf.leftMul`, `Shelf.leftMul_def`, `Shelf.leftMul_apply`, `Shelf.leftMul_comp_leftMul`: left multiplication operators on a shelf and left self-distributivity in operator form.
- `Shelf.PlonkaBundle`, `Shelf.PlonkaBundle.const`, `Shelf.PlonkaSum`, `Shelf.PlonkaSum.instShelf`, `Shelf.PlonkaSum.proj`, `Shelf.PlonkaSum.proj_act`, `Shelf.PlonkaSum.fiberHom`, `Shelf.PlonkaSum.fiberHom_injective`, `Shelf.exists_nontrivial_plonkaSum_not_bijective_leftMul`: functorial bundles of shelf homomorphisms over a meet-semilattice, Płonka sums of shelves, index projection, canonical fiber shelf embeddings, and a nontrivial Płonka sum with non-bijective left multiplication.
- `YangBaxter.isYBESolution_iff_y1_y2_y3`: three-equation characterization `(Y1)`, `(Y2)`, `(Y3)` of set-theoretic Yang--Baxter solutions in terms of `ybeLeft` and `ybeRight`.
- `YangBaxter.StrongSemilatticeSolBundle`, `YangBaxter.StrongSemilatticeSolBundle.const`, `YangBaxter.StrongSemilatticeSol`, `YangBaxter.StrongSemilatticeSol.sol`, `YangBaxter.StrongSemilatticeSol.ybeLeft_sol`, `YangBaxter.StrongSemilatticeSol.ybeRight_sol`, `YangBaxter.StrongSemilatticeSol.fiberMap`, `YangBaxter.StrongSemilatticeSol.isYBESolution`, `YangBaxter.exists_nontrivial_strongSemilatticeSol_not_bijective`: strong semilattices of set-theoretic Yang--Baxter solutions over a meet-semilattice, verification of the Yang--Baxter equation on the total space, and a nontrivial non-bijective strong-semilattice solution witness.

**Literature-linked results**

- *theorem, close match* — Proves left self-distributivity and Plonka-sum shelf closure, fiber embedding injectivity, a nontrivial non-bijective Plonka sum witness, and that strong semilattices of Yang-Baxter solutions satisfy the braid equation. (8 declarations; Płonka 1967; Mazzotta, Rybołowicz & Stefanelli 2024; Catino, Mazzotta, Miccoli & Stefanelli 2022)

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*; [Płonka 1967](https://doi.org/10.4064/fm-61-2-183-189), *On a method of construction of abstract algebras*; [Mazzotta, Rybołowicz & Stefanelli 2024](https://doi.org/10.1007/s10231-024-01502-7), *Deformed solutions of the Yang–Baxter equation associated to dual weak braces*; [Catino, Mazzotta, Miccoli & Stefanelli 2022](https://doi.org/10.1007/s00233-022-10264-8), *Set-theoretic solutions of the Yang–Baxter equation associated to weak braces*


### Strong Semilattice Solutions of the Yang--Baxter Equation and Finite Brace Periods

`PaperLib.Algebra.YangBaxter.StrongSemilatticeExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/YangBaxter/StrongSemilatticeExt.lean) · 21 public theorems · 9 definitions · 742 lines

This module formalizes **strong semilattices of set-theoretic Yang--Baxter solutions** over an arbitrary meet-semilattice $Y$ (Catino--Colazzo--Stefanelli), together with iteration and period theorems and the parity theorem for the period of the Guarnieri--Vendramin braid solution of a finite nontrivial skew left brace (Smoktunowicz--Vendramin).

**Main declarations**

- `YangBaxter.SolutionBundle`: a bundle $(Y; X_\alpha, r_\alpha; \phi_{\alpha,\beta})$ over a meet-semilattice $Y$ of maps $r_\alpha : X_\alpha \times X_\alpha \to X_\alpha \times X_\alpha$ with functorial connecting solution homomorphisms $\phi_{\alpha,\beta} : X_\alpha \to X_\beta$ for $\beta \le \alpha$.
- `YangBaxter.SolutionBundle.r_map`, `YangBaxter.SolutionBundle.const`: homomorphism transport law and constant strong semilattice bundles.
- `YangBaxter.StrongSemilatticeSolution`: the induced map on $(\Sigma \alpha, X_\alpha)^2$ mapping $(\langle \alpha, x \rangle, \langle \beta, y \rangle)$ into the meet fiber $\alpha \sqcap \beta$ via $r_{\alpha \sqcap \beta}(\phi_{\alpha, \alpha \sqcap \beta}(x), \phi_{\beta, \alpha \sqcap \beta}(y))$, with API lemmas `strongSemilatticeSolution_def`, `strongSemilatticeSolution_apply`, `strongSemilatticeSolution_fst_fst`, and `strongSemilatticeSolution_snd_fst`.
- `YangBaxter.StrongSemilatticeSolution.isYBESolution`: if every fiber map $r_\alpha$ solves the set-theoretic Yang--Baxter (braid) equation, then so does `StrongSemilatticeSolution B`.
- `YangBaxter.StrongSemilatticeSolution.iterate_succ_apply`, `YangBaxter.StrongSemilatticeSolution.iterate_succ_eq_self_of_forall_iterate`, `YangBaxter.StrongSemilatticeSolution.iterate_cubic_of_involutive`, `YangBaxter.StrongSemilatticeSolution.iterate_lcm_orderOf`, `YangBaxter.StrongSemilatticeSolution.two_dvd_lcm_orderOf_of_skewLeftBrace`: iteration formula, common-period theorem $R^{m+1} = R$, cubic law $R^3 = R$ for involutive fibers, finite LCM-period theorem, and even-period corollary when a fiber is a nontrivial finite skew left brace.
- `SkewLeftBrace.toBraidSolution_zero_left`, `SkewLeftBrace.toBraidSolution_zero_right`, `SkewLeftBrace.iterate_toBraidSolution_zero_left`, `SkewLeftBrace.sq_toBraidSolution_zero_left`, `SkewLeftBrace.two_dvd_orderOf_toBraidSolution`, `SkewLeftBrace.orderOf_pos_and_two_dvd_toBraidSolution`: parity and positivity of the order of the Guarnieri--Vendramin braid solution of any nontrivial (and finite) skew left brace.
- `YangBaxter.exists_nontrivial_strongSemilatticeSolution`, `YangBaxter.exists_nontrivial_involutive_strongSemilatticeSolution`, `YangBaxter.exists_nontrivial_not_isYBESolution_strongSemilatticeSolution`: concrete positive, sharpness, and negative witnesses on `Bool`, `ZMod 2`, and `Equiv.Perm (Fin 3)`.

**Literature-linked results**

- *theorem, close match* — Proves r^3 = r for strong semilattices of involutive solutions, LCM period bounds, and that the order of the canonical braid solution of any finite nontrivial skew left brace is even. (7 declarations; Smoktunowicz & Vendramin 2018; Catino, Mazzotta, Miccoli & Stefanelli 2022; Płonka 1967)

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Płonka 1967](https://doi.org/10.4064/fm-61-2-183-189), *On a method of construction of abstract algebras*; [Catino, Mazzotta, Miccoli & Stefanelli 2022](https://doi.org/10.1007/s00233-022-10264-8), *Set-theoretic solutions of the Yang–Baxter equation associated to weak braces*; [Smoktunowicz & Vendramin 2018](https://doi.org/10.4171/jca/2-1-3), *On skew braces (with an appendix by N. Byott and L. Vendramin)*


### Structure Groups and Lu--Yan--Zhu Braided Group Extensions

`PaperLib.Algebra.YangBaxter.StructureGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/YangBaxter/StructureGroup.lean) · 11 public theorems · 5 definitions · 1,167 lines

This module formalizes the structure group $G(X, r)$ of a set-theoretic Yang--Baxter map $r : X \times X \to X \times X$, its signed monoid rewriting presentation via `signedYBESol` on `X × Bool`, and Lu--Yan--Zhu's theorem equipping $G(X, r)$ with a unique braiding $\bar{r}$ extending $r$ whenever $r$ is a bijective left-right non-degenerate Yang--Baxter solution.

**Main declarations**

- `YangBaxter.signedYBESol`, `YangBaxter.bijective_signedYBESol`, `YangBaxter.isYBESolution_signedYBESol`: Lu--Yan--Zhu's bijective Yang--Baxter extension of $r$ to the signed alphabet `X × Bool`.
- `YangBaxter.signedStructureRel`, `YangBaxter.structureGroupEquivPresentedMonoid`: equivalence between $G(X, r)$ (`YangBaxter.StructureGroup r` from `PaperLib.Algebra.LeftBrace.StructureGroup`) and the signed monoid presentation combining free-group cancellation with positive structure relations.
- `YangBaxter.structureGroupR`, `YangBaxter.structureGroupR_of`, `YangBaxter.isBraiding_structureGroupR`, `YangBaxter.structureGroupR_unique`: construction and uniqueness of the Lu--Yan--Zhu braiding $\bar{r}$ on $G(X, r)$.
- `YangBaxter.exists_nontrivial_structureGroup_not_injective_of`: `Fin 2` witness showing $G(X, r)$ can be nontrivial while `StructureGroup.of r` fails injectivity.

**Literature-linked results**

- *theorem, close match* — Proves bijectivity and Yang-Baxter validity of signedYBESol, Lu-Yan-Zhu's existence and uniqueness of the braided-group extension on G(X, r), and a witness where X -> G(X, r) is not injective. (6 declarations; Lu, Yan & Zhu 2000; Etingof, Schedler & Soloviev 1999; Lebed & Vendramin 2019)

**Sources**: [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Majid 1995](https://doi.org/10.1017/cbo9780511613104), *Foundations of Quantum Group Theory*; [Lu, Yan & Zhu 2000](https://doi.org/10.1215/s0012-7094-00-10411-5), *On the set-theoretical Yang-Baxter equation*; [Etingof, Schedler & Soloviev 1999](https://doi.org/10.1215/s0012-7094-99-10007-x), *Set-theoretical solutions to the quantum Yang-Baxter equation*; [Lebed & Vendramin 2019](https://doi.org/10.1017/s0013091518000548), *On Structure Groups of Set-Theoretic Solutions to the Yang–Baxter Equation*


### Structure Monoids and Word Extensions of Set-Theoretic Yang--Baxter Maps

`PaperLib.Algebra.YangBaxter.StructureMonoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/YangBaxter/StructureMonoid.lean) · 26 public theorems · 4 definitions · 650 lines

This module develops the word-level strand-sliding extension `YangBaxter.listSlideR` and `YangBaxter.listExtendR` of any pair map $r : Y \times Y \to Y \times Y$, its descent modulo arbitrary Thue equivalences, and the induced Yang--Baxter map $\bar{r}$ on the canonical structure monoid `YangBaxter.StructureMonoid r` (from `PaperLib.Algebra.LeftBrace.StructureGroup`).

**Main declarations**

- `YangBaxter.listSlideR`, `YangBaxter.listExtendR`: inductive strand-sliding extensions of $r : Y \times Y \to Y \times Y$ to `List Y × List Y`.
- `YangBaxter.isYBESolution_listExtendR`: the list extension satisfies the Yang--Baxter equation on `List Y × List Y` whenever `IsYBESolution r`.
- `YangBaxter.listSlideR_thueEquiv_of_step`, `YangBaxter.listExtendR_thueEquiv_left`, `YangBaxter.listExtendR_thueEquiv_right`: general Thue-congruence descent for `listSlideR` and `listExtendR`.
- `YangBaxter.structureMonoidR`, `YangBaxter.isYBESolution_structureMonoidR`: the well-defined Yang--Baxter map $\bar{r}$ on `YangBaxter.StructureMonoid r`, unitality, concatenation hexagons, and product preservation.
- `YangBaxter.exists_nontrivial_structureMonoid_injective`: nontriviality witness on `Fin 2`.

**Literature-linked results**

- *theorem, close match* — Proves length preservation, append multiplicativity, word-level Yang-Baxter law, Thue-congruence invariance, and the induced Yang-Baxter solution on the structure monoid. (9 declarations; Etingof, Schedler & Soloviev 1999; Lu, Yan & Zhu 2000; Gateva-Ivanova 2018)

**Sources**: [Jespers & Okniński 2007](https://doi.org/10.1007/1-4020-5810-1), *Noetherian Semigroup Algebras*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Etingof, Schedler & Soloviev 1999](https://doi.org/10.1215/s0012-7094-99-10007-x), *Set-theoretical solutions to the quantum Yang-Baxter equation*; [Lu, Yan & Zhu 2000](https://doi.org/10.1215/s0012-7094-00-10411-5), *On the set-theoretical Yang-Baxter equation*; [Lebed & Vendramin 2019](https://doi.org/10.1017/s0013091518000548), *On Structure Groups of Set-Theoretic Solutions to the Yang–Baxter Equation*; [Gateva-Ivanova 2018](https://doi.org/10.1016/j.aim.2018.09.005), *Set-theoretic solutions of the Yang–Baxter equation, braces and symmetric groups*


### Weak Braces and Set-Theoretic Yang--Baxter Solutions

`PaperLib.Algebra.YangBaxter.WeakBrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/YangBaxter/WeakBrace.lean) · 67 public theorems · 17 definitions · 772 lines

This module formalizes **weak braces** (`YangBaxter.WeakBrace`, Catino--Mazzotta--Miccoli--Stefanelli) and **dual weak braces** (`YangBaxter.DualWeakBrace`, Catino--Mazzotta--Stefanelli), their core structure theory, canonical and opposite braid solutions, commuting relative inverse relations, the embedding of skew left braces (`YangBaxter.SkewLeftBraceAsWeakBrace`), and a Brandt semigroup witness separating weak braces from dual weak braces.

**Main declarations**

- `YangBaxter.WeakBrace`, `YangBaxter.WeakBrace.IsDual`, `YangBaxter.DualWeakBrace`, `YangBaxter.WeakBrace.addIdempotents_eq_idempotents`, `YangBaxter.WeakBrace.mul_eq_add_of_mem_idempotents`, `YangBaxter.WeakBrace.isAddClifford`, `YangBaxter.WeakBrace.add_neg_eq_neg_add`, `YangBaxter.WeakBrace.idempotent_add_comm`, `YangBaxter.WeakBrace.idempotent_mul_eq_add`.
- `YangBaxter.WeakBrace.lambdaFun`, `YangBaxter.WeakBrace.lambdaFun_add`, `YangBaxter.WeakBrace.lambdaFun_neg`, `YangBaxter.WeakBrace.add_lambdaFun`, `YangBaxter.WeakBrace.lambdaFun_mul`, `YangBaxter.WeakBrace.rhoFun`, `YangBaxter.WeakBrace.rhoFun_eq_star_add_mul`, `YangBaxter.WeakBrace.lambdaFun_mul_rhoFun`, `YangBaxter.WeakBrace.lambdaFun_mul_right`, `YangBaxter.WeakBrace.rhoFun_mul`.
- `YangBaxter.WeakBrace.toBraidSolution`, `YangBaxter.WeakBrace.isYBESolution_toBraidSolution`, `YangBaxter.WeakBrace.AddOp`, `YangBaxter.WeakBrace.toBraidSolutionOp`, `YangBaxter.WeakBrace.isYBESolution_toBraidSolutionOp`, `YangBaxter.WeakBrace.toBraidSolutionOp_comp_toBraidSolution`, `YangBaxter.WeakBrace.toBraidSolution_comp_toBraidSolutionOp`, `YangBaxter.WeakBrace.toBraidSolution_comp_op_eq`, `YangBaxter.WeakBrace.toBraidSolution_comp_op_comp_self`, `YangBaxter.WeakBrace.op_comp_toBraidSolution_comp_op`, `YangBaxter.WeakBrace.isRelInv_toBraidSolution_toBraidSolutionOp`, `YangBaxter.WeakBrace.hasRelInv_toBraidSolution`.
- `YangBaxter.SkewLeftBraceAsWeakBrace`, `YangBaxter.WeakBrace.exists_not_isDual`.

**Literature-linked results**

- *theorem, close match* — Proves coincidence and commutativity of additive and multiplicative idempotents, lambda/rho factorization, Yang-Baxter validity of the opposite solution, and commuting relative-inverse composition of the two solutions. (8 declarations; Catino, Mazzotta, Miccoli & Stefanelli 2022; Mazzotta, Rybołowicz & Stefanelli 2024; Catino, Mazzotta & Stefanelli 2021)

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Clifford & Preston 1961](https://doi.org/10.1090/surv/007.1), *The Algebraic Theory of Semigroups, Volume I*; [Catino, Mazzotta, Miccoli & Stefanelli 2022](https://doi.org/10.1007/s00233-022-10264-8), *Set-theoretic solutions of the Yang–Baxter equation associated to weak braces*; [Mazzotta, Rybołowicz & Stefanelli 2024](https://doi.org/10.1007/s10231-024-01502-7), *Deformed solutions of the Yang–Baxter equation associated to dual weak braces*; [Catino, Mazzotta & Stefanelli 2021](https://doi.org/10.1016/j.jalgebra.2021.01.009), *Inverse semi-braces and the Yang-Baxter equation*


