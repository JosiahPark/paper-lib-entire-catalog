# Double Schubert

Area `PaperLib.Combinatorics.DoubleSchubert` of DeepMind's PaperLib: 10 modules, 575 public theorems, 125 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BergeronBilley` | 36 | NilCoxeter Operator Proof of the Bergeron–Billey Formula for Schubert Polynomials |
| `CauchyMolevSagan` | 76 | Bivariate Double-Schubert Rings, Positivity Subsemirings, and the Cauchy–Molev–Sagan Identity |
| `DividedDiff` | 64 | Nil-Hecke Divided Differences and Skew Divided Differences on Countable Polynomials |
| `DominantPerm` | 57 | Dominant Permutations, Dominant Approximations, Grassmannian Permutations, and Elementary Cycles |
| `FinitaryPerm` | 103 | Finitary Permutations of $\mathbb{N}_0$, Coxeter Structure, Right Weak Order, and Lehmer Codes |
| `PipeDream` | 42 | Pipe Dreams (RC-Graphs), Wiring Semantics, Reading Words, and Reducedness |
| `PipeDreamLadder` | 29 | Left-Justified Pipe Dreams, Bottom Pipe Dreams, Ladder Moves, and Bergeron–Billey Connectivity |
| `Polynomial` | 57 | Double Schubert Polynomials, Structure Constants, Chevalley Rule, and Factorial Elementary Sums |
| `SemChmBasis` | 50 | Standard Elementary and Complete Homogeneous Monomial Bases |
| `SingleSchubert` | 61 | Single Schubert Polynomials, Prefix Symmetric Polynomials, and Monk's Rule |

### NilCoxeter Operator Proof of the Bergeron–Billey Formula for Schubert Polynomials

`PaperLib.Combinatorics.DoubleSchubert.BergeronBilley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DoubleSchubert/BergeronBilley.lean) · 36 public theorems · 11 definitions · 951 lines

Proves the Bergeron–Billey pipe-dream expansion formula for single Schubert polynomials $\mathfrak{S}_w(x) = \sum_{D \in \mathrm{RP}(n, w)} \mathrm{wt}(D)$ via the Fomin–Stanley nilCoxeter algebra action on $S_\infty$-indexed polynomial functions and its Yang–Baxter commutation relation. Deduces coefficient combinatorics, integer coefficient nonnegativity, Lehmer-code leading-term unitriangularity, the exact single-monomial characterization ($\mathfrak{S}_w(x)$ is a single monic monomial iff $w$ is dominant), and the explicit $4132$ witness.

**Main declarations**

- NilCoxeter operators & Yang–Baxter relation: `deltaOne`, `nilAct`, `nilAct_nilAct`, `nilAct_comm`, `nilAct_braid`, `hOp`, `hOp_add`, `hOp_comm`, `hOp_yangBaxter`, `rowOp`, `rowOp_comm_hOp`, `hOp_sub_rowOp_pair`.
- Bergeron–Billey formula: `pipeDreamSum`, `fullRowOp`, `fullRowOp_deltaOne_eq_pipeDreamSum`, `adjNatDivDiff_pipeDreamSum`, `schubertPoly_eq_sum_reducedPipeDreams`.
- Consequences & witnesses: `coeff_schubertPoly_eq_card_reducedPipeDreams`, `coeff_schubertPoly_nonneg`, `coeff_schubertPoly_lehmerCode`, `lex_lehmerCode_le_of_coeff_schubertPoly_ne_zero`, `PipeDream.rowMoment`, `PipeDream.rowMoment_eq_sum_rowWeight`, `rowMoment_add_of_ladderStep`, `isSingleMonomial_schubertPoly_iff_isDominant`, `schubertPoly_int_perm4132`, `not_isSingleMonomial_schubertPoly_perm4132`.

**Literature-linked results**

- *theorem, exact match* — Establishes structural characterizations, recurrences, bounds, and identities for nilCoxeter row operators and the Bergeron-Billey / Fomin-Stanley pipe-dream formula for Schubert polynomials. (36 declarations; Bergeron & Billey 1993; Fomin & Stanley 1994; Knutson & Miller 2005)

**Sources**: [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Bergeron & Billey 1993](https://doi.org/10.1080/10586458.1993.10504567), *RC-Graphs and Schubert Polynomials*; [Fomin & Stanley 1994](https://doi.org/10.1006/aima.1994.1009), *Schubert Polynomials and the Nilcoxeter Algebra*; [Knutson & Miller 2005](https://doi.org/10.4007/annals.2005.161.1245), *Gröbner geometry of Schubert polynomials*


### Bivariate Double-Schubert Rings, Positivity Subsemirings, and the Cauchy–Molev–Sagan Identity

`PaperLib.Combinatorics.DoubleSchubert.CauchyMolevSagan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DoubleSchubert/CauchyMolevSagan.lean) · 76 public theorems · 15 definitions · 869 lines

Flags: 2 formalization caveats

Permutation-free algebraic and combinatorial infrastructure for double Schubert polynomials and factorial elementary symmetric polynomials in $R[x; y] = (R[y])[x]$ (`DoublePoly R`):

- **Bivariate ring, specializations, and divided differences**: outer variables `xPoly i`, inner variables `yPoly j`, diagonal evaluation `evalDiag` ($x_i \mapsto y_i$), constant-coefficient evaluation `evalCoeffZero` ($y_j \mapsto 0$), sorted variable substitution `substSubvars R A`, and natural-indexed adjacent divided differences `adjNatDivDiff`.
- **Positivity subsemirings**: the linear-difference subsemiring `diffSubsemiring` ($\mathcal{C}^+(x; y)$) and Graham-nonnegative subsemiring `grahamSubsemiring` ($\mathcal{G}^+(y)$), coefficient nonnegativity under `evalCoeffZero`, and positive/negative membership witnesses.
- **Cauchy expansion and Molev–Sagan column formula**: prefix elementary and negated complete homogeneous symmetric polynomials (`esymmPrefix`, `hsymmNegPrefix`), linear factorial products `linearFactElem`, the Cauchy convolution `cauchyElemSum`, and the Molev–Sagan monotone column sum `molevSaganElemSum`, together with `cauchyElemSum_eq_molevSaganElemSum`, diagonal vanishing `evalDiag_cauchyElemSum`, divided-difference action `adjNatDivDiff_cauchyElemSum`, and substitution positivity in `diffSubsemiring` and `grahamSubsemiring`.

**Main declarations**

- `Combinatorics.DoubleSchubert.DoublePoly`, `Combinatorics.DoubleSchubert.xPoly`, `Combinatorics.DoubleSchubert.yPoly`, `Combinatorics.DoubleSchubert.evalDiag`, `Combinatorics.DoubleSchubert.evalCoeffZero`, `Combinatorics.DoubleSchubert.substSubvars`, `Combinatorics.DoubleSchubert.adjNatDivDiff`.
- `Combinatorics.DoubleSchubert.diffSubsemiring`, `Combinatorics.DoubleSchubert.grahamSubsemiring`, `Combinatorics.DoubleSchubert.X_sub_X_mem_grahamSubsemiring`, `Combinatorics.DoubleSchubert.coeff_evalCoeffZero_nonneg_of_mem_diffSubsemiring`.
- `Combinatorics.DoubleSchubert.esymmPrefix`, `Combinatorics.DoubleSchubert.hsymmNegPrefix`, `Combinatorics.DoubleSchubert.linearFactElem`, `Combinatorics.DoubleSchubert.cauchyElemSum`, `Combinatorics.DoubleSchubert.molevSaganElemSum`, `Combinatorics.DoubleSchubert.cauchyElemSum_eq_molevSaganElemSum`, `Combinatorics.DoubleSchubert.evalDiag_cauchyElemSum`, `Combinatorics.DoubleSchubert.adjNatDivDiff_cauchyElemSum`, `Combinatorics.DoubleSchubert.substSubvars_molevSaganElemSum_mem_diffSubsemiring`, `Combinatorics.DoubleSchubert.evalDiag_substSubvars_molevSaganElemSum_mem_grahamSubsemiring`.

**Literature-linked results**

- *theorem, close match* — Establishes structural characterizations, recurrences, bounds, and identities for double Schubert Cauchy identities, factorial elementary and complete homogeneous symmetric polynomials, and Molev-Sagan column sums. (76 declarations; Molev & Sagan 1999; Fulton 1992; Billey, Jockusch & Stanley 1993)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Molev & Sagan 1999](https://doi.org/10.1090/s0002-9947-99-02381-8), *A Littlewood-Richardson rule for factorial Schur functions*; [Fulton 1992](https://doi.org/10.1215/s0012-7094-92-06516-1), *Flags, Schubert polynomials, degeneracy loci, and determinantal formulas*; [Billey, Jockusch & Stanley 1993](https://doi.org/10.1023/a:1022419800503), *Some Combinatorial Properties of Schubert Polynomials*


### Nil-Hecke Divided Differences and Skew Divided Differences on Countable Polynomials

`PaperLib.Combinatorics.DoubleSchubert.DividedDiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DoubleSchubert/DividedDiff.lean) · 64 public theorems · 6 definitions · 928 lines

Develops the $S_\infty$-action `permAlgHom`, variable-splitting isomorphism `splitFinAlgEquiv`, word-independent divided differences `divDiff S w`, left $S[x]$-linear independence of `{divDiff S u | u ∈ S_n}`, and skew divided differences `skewDivDiff S u w` (generalized Leibniz rule, right-descent recurrence, diagonal evaluation, and linear-factor evaluation).

**Public declarations** (extracted from source; the module docstring lists none)

`permAlgHom`, `permAlgHom_X`, `permAlgHom_one`, `permAlgHom_mul`, `permAlgHom_comp`, `permAlgHom_inv_mul`, `permAlgHom_mul_inv`, `permAlgHom_C`, `permAlgHom_simpleReflection`, `permAlgHom_simpleReflection_self`, `permAlgHom_eq_self_of_notMem_vars`, `splitFinEquiv`, `splitFinEquiv_inl`, `splitFinEquiv_inr`, `splitFinEquiv_symm_of_lt`, `splitFinEquiv_symm_of_ge`, `splitFinAlgEquiv`, `splitFinAlgEquiv_X_of_lt`, `splitFinAlgEquiv_X_of_ge`, `splitFinAlgEquiv_C`, `splitFinAlgEquiv_symm_X`, `splitFinAlgEquiv_symm_C_X`, `splitFinAlgEquiv_permAlgHom`, `splitFinAlgEquiv_adjNatDivDiff`, `divDiff`, `divDiff_eq_prod_of_reduced`, `splitFinAlgEquiv_divDiff`, `eq_zero_of_sum_lmul_divDiff_eq_zero`, `divDiff_one`, `divDiff_simpleReflection`, `divDiff_mul_of_length_add`, `divDiff_mul_of_length_add_apply`, `divDiff_mul_eq_zero_of_length_lt`, `divDiff_mul_eq_zero_of_length_lt_apply`, `divDiff_eq_zero_of_totalDegree_lt`, `divDiff_mul_of_vars_ge`, `divDiff_eq_zero_of_vars_ge`, `wordSkewDivDiff`, `wordSkewDivDiff_nil`, `wordSkewDivDiff_append_singleton` …

**Literature-linked results**

- *theorem, close match* — Establishes structural characterizations, recurrences, bounds, and identities for Newton-Demazure divided-difference operators, Leibniz rules, braid relations, and word-independent skew divided-difference operators. (64 declarations; Demazure 1974; Fulton 1992; Fomin & Stanley 1994)

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Fulton & Pragacz 1998](https://doi.org/10.1007/bfb0096380), *Schubert Varieties and Degeneracy Loci*; [Demazure 1974](https://doi.org/10.24033/asens.1261), *Désingularisation des variétés de Schubert généralisées*; [Fulton 1992](https://doi.org/10.1215/s0012-7094-92-06516-1), *Flags, Schubert polynomials, degeneracy loci, and determinantal formulas*; [Fomin & Stanley 1994](https://doi.org/10.1006/aima.1994.1009), *Schubert Polynomials and the Nilcoxeter Algebra*


### Dominant Permutations, Dominant Approximations, Grassmannian Permutations, and Elementary Cycles

`PaperLib.Combinatorics.DoubleSchubert.DominantPerm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DoubleSchubert/DominantPerm.lean) · 57 public theorems · 14 definitions · 708 lines

Flags: 1 formalization caveat

This module develops the theory of dominant permutations in `SymmInf := Equiv.Perm.finitary ℕ`, their code Young diagrams and downward-induction covers from longest elements $w_0(n)$, the recursive dominant approximation $\mu_v$ and reduced recursion word $W_v$ with its parabolic word-support containment property, the dominant partition $\lambda(v) = Y(\mu_v)^{\mathrm{t}}$, Grassmannian permutations $w_{\mu; m}$, and elementary cycles $c_{p, k} = w_{(1^p); k}$.

**Main declarations**

- `Combinatorics.DoubleSchubert.IsDominant`, `codeDiagram`, `dominantDiagram`, `isDominant_longestPerm`, `exists_dominant_step_of_ne_longestPerm`: dominant permutations, code Young diagrams $Y(\mu)$, and single-cell dominant covers toward $w_0(n)$.
- `Combinatorics.DoubleSchubert.ascentCodeIndices`, `domApprox`, `domApproxWord`, `isDominant_domApprox`, `mul_wordProd_domApproxWord`, `wordProd_domApproxWord`, `length_domApproxWord`, `rightWeakLE_domApprox`, `domPartition`, `rowLen_domPartition`, `card_domPartition`: dominant approximation $\mu_v$, reduced word $W_v$, right weak order bound $v \le_R \mu_v$, and dominant partition $\lambda(v)$.
- `Combinatorics.DoubleSchubert.forall_gt_ascent_iff_forall_gt_lehmerCode_eq_zero`, `mem_domApproxWord_lt_of_forall_gt_ascent`, `mem_of_wordProd_eq_inv_mul_domApprox`: tail-ascent vanishing criterion and universal support containment of $W_v$ in any word for $v^{-1} \mu_v$.
- `Combinatorics.DoubleSchubert.IsGrassmannian`, `grassmannianPerm`, `lehmerCode_grassmannianPerm`, `isGrassmannian_grassmannianPerm`, `grassmannianPerm_strictMono_ge`, `grassmannianPerm_apply_of_lt`, `coxeterLength_grassmannianPerm`, `elemCyclePerm`, `lehmerCode_elemCyclePerm`, `coxeterLength_elemCyclePerm`, `isGrassmannian_elemCyclePerm`, `coxeterLength_elemCyclePerm_mul_simpleReflection_lt_iff`, `colOneDiagram`, `rowLen_colOneDiagram`, `elemCyclePerm_eq_grassmannianPerm`: Grassmannian permutations and elementary cycles.

**Literature-linked results**

- *theorem, close match* — Establishes structural characterizations, recurrences, bounds, and identities for Lehmer codes, 132-avoiding dominant permutations, Grassmannian permutations, and elementary cycle permutations. (57 declarations; Fulton 1992; Billey, Jockusch & Stanley 1993; Molev & Sagan 1999)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Fulton 1992](https://doi.org/10.1215/s0012-7094-92-06516-1), *Flags, Schubert polynomials, degeneracy loci, and determinantal formulas*; [Billey, Jockusch & Stanley 1993](https://doi.org/10.1023/a:1022419800503), *Some Combinatorial Properties of Schubert Polynomials*; [Molev & Sagan 1999](https://doi.org/10.1090/s0002-9947-99-02381-8), *A Littlewood-Richardson rule for factorial Schur functions*


### Finitary Permutations of $\mathbb{N}_0$, Coxeter Structure, Right Weak Order, and Lehmer Codes

`PaperLib.Combinatorics.DoubleSchubert.FinitaryPerm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DoubleSchubert/FinitaryPerm.lean) · 103 public theorems · 15 definitions · 946 lines

This module develops the Coxeter-combinatorial foundation for `SymmInf := Equiv.Perm.finitary ℕ` on $\mathbb{N}_0$: finite symmetric subgroups `symmSubgroup n` (`Equiv.Perm (Fin n)` via `TauCeti.permCoxeterSystem n`), longest elements $w_0(n)$, inversions, Coxeter length, cover laws, the right weak partial order $\le_R$ with simple-reflection cover chains and lower-set finiteness, and the Lehmer code bijection $S_\infty \simeq (\mathbb{N}_0 \to_0 \mathbb{N}_0)$.

**Main declarations**

- `SymmInf`, `swapPerm`, `simpleReflection`, `wordProd`, `symmSubgroup`, `ofPermFin`, `symmSubgroupEquivPermFin`, `longestPerm`, `longestPerm_mul_longestPerm_succ`.
- `inversionFinset`, `coxeterLength`, `exists_reduced_word`, `coxeterLength_ofPermFin`, `coxeterLength_eq_permCoxeterSystem_length`, `coxeterLength_inv_mul_longestPerm_add`, `coxeterLength_mul_simpleReflection_of_lt`, `coxeterLength_mul_simpleReflection_of_gt`, `coxeterLength_mul_swapPerm_eq_add_one_iff`.
- `RightWeakLE`, `rightWeakPartialOrder`, `rightWeakLE_iff_reflTransGen`, `mem_of_wordProd_eq_of_reduced`, `mem_symmSubgroup_of_rightWeakLE`, `finite_setOf_rightWeakLE`.
- `lehmerCode`, `lehmerCodeEquiv`, `lehmerCode_mul_simpleReflection_of_lt`, `coxeterLength_mul_simpleReflection_eq_add_one_iff_lehmerCode_le`, `lehmerCode_longestPerm_of_le`, `lehmerCode_longestPerm_of_gt`.

**Literature-linked results**

- *theorem, close match* — Establishes structural characterizations, recurrences, bounds, and identities for the finitary symmetric group on natural numbers, simple reflections, inversions, Coxeter length, Bruhat covers, and reduced words. (103 declarations; Billey, Jockusch & Stanley 1993; Fomin & Stanley 1994)

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Billey, Jockusch & Stanley 1993](https://doi.org/10.1023/a:1022419800503), *Some Combinatorial Properties of Schubert Polynomials*; [Fomin & Stanley 1994](https://doi.org/10.1006/aima.1994.1009), *Schubert Polynomials and the Nilcoxeter Algebra*


### Pipe Dreams (RC-Graphs), Wiring Semantics, Reading Words, and Reducedness

`PaperLib.Combinatorics.DoubleSchubert.PipeDream` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DoubleSchubert/PipeDream.lean) · 42 public theorems · 22 definitions · 786 lines

This module develops the combinatorial model of pipe dreams (RC-graphs, following Bergeron–Billey 1993 and Knutson–Miller 2005) for finite symmetric groups $S_n \le S_\infty$. A pipe dream of size $n$ is a finite set of crossings $(r, c)$ strictly above the anti-diagonal $r + c = n - 1$, interpreted as a planar wiring diagram whose wires enter from the left of rows $0, \dots, n - 1$, travel right and up through crosses and bumping elbows, and exit at the top of columns $0, \dots, n - 1$.

**Main declarations**

- `PipeDream`, `PipeDream.equivUpperFinset`, `instDecidableEqPipeDream`, `instFintypePipeDream`, `PipeDream.empty`, `PipeDream.full`, `PipeDream.colSum`, `PipeDream.rowWeight`, `PipeDream.weight`, `PipeDream.weight_eq_prod_X`.
- `PipeDream.wireExit`, `PipeDream.topWire`, `PipeDream.rightWire`, `PipeDream.leftWire`, `PipeDream.botWire`, `PipeDream.wirePermFin`, `PipeDream.wirePerm`, `PipeDream.IsReduced`.
- `PipeDream.rowWord`, `PipeDream.readingWord`, `PipeDream.length_readingWord`, `PipeDream.wirePerm_eq_wordProd_readingWord`, `PipeDream.leftWire_ne_botWire_of_mem`, `PipeDream.mem_inversionFinset_wirePerm_iff_odd`, `PipeDream.isReduced_iff_card_eq_coxeterLength`, `PipeDream.isReduced_iff_length_readingWord`, `reducedPipeDreams`.

**Literature-linked results**

- *theorem, close match* — Establishes structural characterizations, recurrences, bounds, and identities for pipe dreams (RC-graphs), wiring semantics, reading words, reduced pipe dreams, and monomial weights. (42 declarations; Bergeron & Billey 1993; Knutson & Miller 2005; Billey, Jockusch & Stanley 1993)

**Sources**: [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Bergeron & Billey 1993](https://doi.org/10.1080/10586458.1993.10504567), *RC-Graphs and Schubert Polynomials*; [Knutson & Miller 2005](https://doi.org/10.4007/annals.2005.161.1245), *Gröbner geometry of Schubert polynomials*; [Billey, Jockusch & Stanley 1993](https://doi.org/10.1023/a:1022419800503), *Some Combinatorial Properties of Schubert Polynomials*


### Left-Justified Pipe Dreams, Bottom Pipe Dreams, Ladder Moves, and Bergeron–Billey Connectivity

`PaperLib.Combinatorics.DoubleSchubert.PipeDreamLadder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DoubleSchubert/PipeDreamLadder.lean) · 29 public theorems · 8 definitions · 800 lines

This module develops left-justified pipe dreams, the canonical bottom pipe dream attached to the Lehmer code of $w \in S_n$, ladder moves (of order $k \ge 0$ and simple ladder moves of order $0$), and the Bergeron–Billey connectivity theorem (Bergeron–Billey 1993, *RC-graphs and Schubert polynomials*, Experimental Mathematics 2(4):257–269): every reduced pipe dream for $w \in S_n$ is obtained from the bottom pipe dream of $w$ by a finite sequence of ladder moves.

**Main declarations**

- Left-justified & bottom pipe dreams: `PipeDream.IsLeftJustified`, `PipeDream.lehmerCode_wirePerm_of_isLeftJustified`, `PipeDream.isReduced_of_isLeftJustified`, `bottomPipeDream`, `rowWeight_bottomPipeDream`, `wirePerm_bottomPipeDream`, `isReduced_bottomPipeDream`, `eq_bottomPipeDream_of_isLeftJustified`.
- Ladder moves & invariants: `LadderStep`, `SimpleLadderStep`, `LadderMove`, `card_crossings_of_ladderStep`, `colSum_lt_of_ladderStep`, `lex_rowWeight_lt_of_ladderStep`, `wirePerm_of_ladderStep`, `isReduced_iff_of_ladderStep`.
- Bergeron–Billey Theorem 3.7 & witnesses: `exists_ladderStep_of_not_isLeftJustified`, `mem_reducedPipeDreams_iff_reflTransGen_ladderMove`, `reducedPipeDreams_of_isDominant`, `reducedPipeDreams_perm4132`, `not_isReduced_doubleCross3`.

**Literature-linked results**

- *theorem, close match* — Establishes structural characterizations, recurrences, bounds, and identities for chute and ladder moves on reduced pipe dreams and connectedness of reduced pipe-dream complexes. (29 declarations; Bergeron & Billey 1993; Knutson & Miller 2005)

**Sources**: [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Bergeron & Billey 1993](https://doi.org/10.1080/10586458.1993.10504567), *RC-Graphs and Schubert Polynomials*; [Knutson & Miller 2005](https://doi.org/10.4007/annals.2005.161.1245), *Gröbner geometry of Schubert polynomials*


### Double Schubert Polynomials, Structure Constants, Chevalley Rule, and Factorial Elementary Sums

`PaperLib.Combinatorics.DoubleSchubert.Polynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DoubleSchubert/Polynomial.lean) · 57 public theorems · 12 definitions · 979 lines

Flags: 2 formalization caveats · states conjecture(s)

Constructs double Schubert polynomials $\mathfrak{S}_u(x; y) \in R[x; y]$ ($u \in S_\infty$) over a commutative ring $R$, proves stability in $n$, divided-difference action, diagonal vanishing $\mathfrak{S}_u(y; y) = \delta_{1, u}$ via `AlgebraicGeometry.EquivariantFlag`, the free $R[y]$-basis theorem and uniqueness criterion, trivariate structure constants $c_{u, v}^w(y; z)$ and the positivity conjecture, Macdonald's dominant formula, the single-variable Chevalley rule, factorial Schur polynomials, and the Cauchy and Molev–Sagan formulas for $E_{p, k}(x; y)$.

**Main declarations**

- `topDoubleSchubert`, `doubleSchubert`, `doubleSchubert_eq_of_mem_symmSubgroup`, `doubleSchubert_one`, `doubleSchubert_longestPerm`, `doubleSchubert_simpleReflection`, `map_doubleSchubert`, `divDiff_doubleSchubert`, `divDiff_simpleReflection_doubleSchubert`, `divDiff_doubleSchubert_of_length_le`, `evalDiag_doubleSchubert`, `evalDiag_divDiff_doubleSchubert`, `evalDiag_divDiff_doubleSchubert_mul`.
- `eq_zero_of_evalDiag_eq_zero_of_forall_adjNatDivDiff_eq_zero`, `eq_zero_of_forall_evalDiag_divDiff_eq_zero`, `doubleSchubert_linearIndependent`, `doubleSchubertBasis`, `eq_sum_evalDiag_divDiff_mul_doubleSchubert`, `doubleSchubertCoeff`, `finite_support_doubleSchubertCoeff`, `doubleSchubert_mul_doubleSchubert_eq_sum`, `HasDiffNonnegStructureConstant`, `DoubleSchubertPositivityConjecture`.
- `factorialSchur`, `doubleSchubert_of_isDominant`, `doubleSchubert_domApprox`, `chevalleyCovers`, `X_sub_C_mul_doubleSchubert`, `factElemSymm`, `factElemSymm_eq_cauchyElemSum`, `factElemSymm_eq_molevSaganElemSum`.

**Literature-linked results**

- *conjecture, close match* — Formalizes the open double Schubert positivity conjecture on polynomial structure constants in the difference-nonnegative subsemiring, strengthening equivariant Schubert positivity. (1 declaration; Graham 2001; Knutson & Miller 2005)
- *theorem, close match* — Establishes structural characterizations, recurrences, bounds, and identities for double Schubert polynomials, vanishing on Bruhat-incomparable evaluations, free basis theorems, equivariant Chevalley formulas, and factorial Schur specializations. (57 declarations; Fulton 1992; Knutson & Miller 2005; Graham 2001; Ikeda, Mihalcea & Naruse 2010)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Fulton & Pragacz 1998](https://doi.org/10.1007/bfb0096380), *Schubert Varieties and Degeneracy Loci*; [Fulton 1992](https://doi.org/10.1215/s0012-7094-92-06516-1), *Flags, Schubert polynomials, degeneracy loci, and determinantal formulas*; [Knutson & Miller 2005](https://doi.org/10.4007/annals.2005.161.1245), *Gröbner geometry of Schubert polynomials*; [Molev & Sagan 1999](https://doi.org/10.1090/s0002-9947-99-02381-8), *A Littlewood-Richardson rule for factorial Schur functions*; [Graham 2001](https://doi.org/10.1215/s0012-7094-01-10935-6), *Positivity in equivariant Schubert calculus*; [Ikeda, Mihalcea & Naruse 2010](https://doi.org/10.1016/j.aim.2010.07.008), *Double Schubert polynomials for the classical groups*


### Standard Elementary and Complete Homogeneous Monomial Bases

`PaperLib.Combinatorics.DoubleSchubert.SemChmBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DoubleSchubert/SemChmBasis.lean) · 50 public theorems · 14 definitions · 1,051 lines

Flags: 1 formalization caveat · states conjecture(s)

Develops standard elementary monomials (SEMs) $e_a(x) = \prod_i e^{i+1}_{a_i}(x)$ and complete homogeneous monomials (CHMs) $h_a(x) = \prod_i h^{i+1}_{a_i}(x)$ in $R[x]$ over any commutative semiring or ring $R$: product-splitting and divided-difference laws, integer coefficient nonnegativity, `Finsupp.Lex` leading-monomial unitriangularity, the Fomin--Gelfand--Postnikov free $R$-module basis theorems `chmBasis` and `semBasis`, and the canonical SEM positivity conjecture `SemPositivityConjecture`.

**Main declarations**

- `IsSEMCode`, `SEMCode`, `semPoly`, `chmPoly`, `IsSingleSEM`, `IsSingleCHM`, `map_semPoly`, `map_chmPoly`, `adjNatDivDiff_semPoly`, `adjNatDivDiff_chmPoly`.
- `coeff_esymmPrefixPoly`, `coeff_hsymmPrefixPoly`, `coeff_esymmPrefixPoly_nonneg`, `coeff_semPoly_nonneg`, `coeff_hsymmPrefixPoly_nonneg`, `coeff_chmPoly_nonneg`, `esymmMinExp`, `coeff_esymmPrefixPoly_esymmMinExp`, `esymmMinExp_le_lex_of_coeff_ne_zero`, `semMinExp`, `coeff_semPoly_semMinExp`, `semMinExp_le_lex_of_coeff_ne_zero`, `semMinExp_le_succ_add_one`, `coeff_hsymmPrefixPoly_single`, `single_le_lex_of_coeff_hsymmPrefixPoly_ne_zero`, `coeff_chmPoly_self`, `le_lex_of_coeff_chmPoly_ne_zero`, `chmPoly_ne_zero`, `semPoly_ne_zero`.
- `chmPoly_linearIndependent`, `chmBasis`, `semPoly_mem_staircaseSubmodule`, `semPoly_linearIndependent`, `semBasis`, `SemPositivityConjecture`.

**Literature-linked results**

- *conjecture, close match* — Formalizes the open positivity conjecture for coefficients in the standard elementary monomial expansion associated with Schubert calculus. (1 declaration; Fomin, Gelfand & Postnikov 1997; Billey, Jockusch & Stanley 1993)
- *theorem, close match* — Establishes structural characterizations, recurrences, bounds, and identities for standard elementary monomial (SEM) and complete homogeneous monomial bases for polynomial rings and Schubert expansions. (50 declarations; Fomin, Gelfand & Postnikov 1997; Billey, Jockusch & Stanley 1993)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Fomin, Gelfand & Postnikov 1997](https://doi.org/10.1090/s0894-0347-97-00237-3), *Quantum Schubert polynomials*; [Billey, Jockusch & Stanley 1993](https://doi.org/10.1023/a:1022419800503), *Some Combinatorial Properties of Schubert Polynomials*


### Single Schubert Polynomials, Prefix Symmetric Polynomials, and Monk's Rule

`PaperLib.Combinatorics.DoubleSchubert.SingleSchubert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DoubleSchubert/SingleSchubert.lean) · 61 public theorems · 8 definitions · 836 lines

Specializes double Schubert polynomials $\mathfrak{S}_u(x; y)$ at $y = 0$ to obtain single Schubert polynomials $\mathfrak{S}_u(x) \in R[x]$ over any commutative ring $R$, proves their divided-difference action, constant-term evaluation, free $R$-basis theorem, finite-level staircase submodule basis theorem, prefix elementary and complete homogeneous symmetric polynomial divided-difference laws, and Monk's multiplication rule.

**Main declarations**

- Single Schubert polynomials & bases: `schubertPoly`, `schubertPoly_of_isDominant`, `map_schubertPoly`, `adjNatDivDiff_schubertPoly`, `divDiff_schubertPoly`, `evalZero_schubertPoly`, `evalZero_divDiff_schubertPoly`, `schubertPoly_linearIndependent`, `eq_sum_evalZero_divDiff_mul_schubertPoly`, `schubertPolyBasis`.
- Staircase submodule & monomials: `staircaseSubmodule`, `schubertPoly_mem_staircaseSubmodule`, `staircaseSchubertBasis`, `IsSingleMonomial`, `isSingleMonomial_schubertPoly_of_isDominant`.
- Prefix symmetric polynomials & Monk's rule: `esymmPrefixPoly`, `hsymmPrefixPoly`, `esymmPrefixPoly_succ_succ`, `hsymmPrefixPoly_succ_succ`, `adjNatDivDiff_esymmPrefixPoly_of_ne`, `adjNatDivDiff_esymmPrefixPoly_succ`, `adjNatDivDiff_hsymmPrefixPoly_of_ne`, `adjNatDivDiff_hsymmPrefixPoly_succ`, `monkPairs`, `esymmPrefixPoly_one_mul_schubertPoly`, `hsymmPrefixPoly_one_mul_schubertPoly`.

**Literature-linked results**

- *theorem, close match* — Establishes structural characterizations, recurrences, bounds, and identities for single Schubert polynomials via specialization of double Schubert polynomials, divided-difference recurrences, and pipe-dream expansions. (61 declarations; Billey, Jockusch & Stanley 1993; Fomin & Stanley 1994; Bergeron & Billey 1993)

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Billey, Jockusch & Stanley 1993](https://doi.org/10.1023/a:1022419800503), *Some Combinatorial Properties of Schubert Polynomials*; [Fomin & Stanley 1994](https://doi.org/10.1006/aima.1994.1009), *Schubert Polynomials and the Nilcoxeter Algebra*; [Bergeron & Billey 1993](https://doi.org/10.1080/10586458.1993.10504567), *RC-Graphs and Schubert Polynomials*


