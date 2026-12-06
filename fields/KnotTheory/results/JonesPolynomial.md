# Jones Polynomial

Area `PaperLib.KnotTheory.JonesPolynomial` of DeepMind's PaperLib: 12 modules, 464 public theorems, 73 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 89 | Closed Braids, Mirroring, Reversal, and the Jones Polynomial |
| `ConnectedSum` | 45 | Tower Factorization, Connected Sums, and Disjoint Unions |
| `DegreeBounds` | 36 | Seifert-Circle Degree Bounds and Positive Braids |
| `RootOfUnityEvaluations/ArfEvaluation` | 23 | Evaluation of the Jones Polynomial at `I` (`T = exp(π I / 4)`), Proper Links, and Arf Invariant |
| `RootOfUnityEvaluations/HomologyRank` | 50 | Cube/Sixth-Root Jones Evaluation and First Mod-3 Homology Rank of Double Branched Covers |
| `RootOfUnityEvaluations/JonesLinking` | 36 | Braid Jones Polynomial, Component Count Helpers, and Total Linking Number |
| `RootOfUnityEvaluations/JonesRoots` | 29 | Special Root-of-Unity Evaluations of the Jones Polynomial |
| `RootOfUnityEvaluations/ProperLink` | 13 | Proper Links and Component Total Linking Numbers |
| `RootOfUnityEvaluations/ProperLinkRadical` | 1 | Proper Links and Vanishing of the Seifert Quadratic Form on the Modulo-2 Radical |
| `RootOfUnityEvaluations/SeifertRadical` | 19 | Seifert Surface Modulo-2 Radical, Boundary Cycles, and Parity |
| `SpecialValues` | 57 | Exponent Parity and Root-of-Unity Evaluations of the Braid Jones Polynomial |
| `TorusLinks` | 66 | Two-Strand Torus Links, the Figure-Eight Knot, and the Borromean Rings |

### Closed Braids, Mirroring, Reversal, and the Jones Polynomial

`PaperLib.KnotTheory.JonesPolynomial.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/JonesPolynomial/Basic.lean) · 89 public theorems · 12 definitions · 1,003 lines

This module develops mirror reflection and orientation reversal on Artin braid groups, braid words, Markov braids, and Markov equivalence classes, together with the closed-braid Jones polynomial and its skein characterization, Temperley–Lieb Markov trace and reduced HOMFLY comparisons, and mirror and reversal symmetries.

**Main declarations**

- `TauCeti.BraidGroup.mirror`, `TauCeti.BraidGroup.mirrorEquiv`: mirror automorphism of `BraidGroup n` sending `sigma i ↦ (sigma i)⁻¹`, with `BraidGroup.mirror_def`, `BraidGroup.mirror_sigma`, `BraidGroup.mirror_mirror`, `BraidGroup.mirror_involutive`, `BraidGroup.mirrorEquiv_apply`, `BraidGroup.mirrorEquiv_symm`, `BraidGroup.exponentSum_mirror`, `BraidGroup.permHom_mirror`, `BraidGroup.mirror_strandIncl`, `BraidGroup.mirror_castAdd`, and `BraidGroup.mirror_natAdd`.
- `TauCeti.BraidGroup.reverseOp`, `TauCeti.BraidGroup.reverse`: reversal anti-automorphism of `BraidGroup n` fixing each `sigma i` and reversing products, with `BraidGroup.reverseOp_def`, `BraidGroup.reverse_def`, `BraidGroup.reverse_one`, `BraidGroup.reverse_sigma`, `BraidGroup.reverse_mul`, `BraidGroup.reverse_inv`, `BraidGroup.reverse_pow`, `BraidGroup.reverse_zpow`, `BraidGroup.reverse_reverse`, `BraidGroup.reverse_involutive`, `BraidGroup.reverse_mirror`, `BraidGroup.exponentSum_reverse`, `BraidGroup.permHom_reverse`, and `BraidGroup.reverse_strandIncl`.
- `TauCeti.BraidWord.mirror`, `TauCeti.BraidWord.closure_mirror`, `TauCeti.BraidWord.toBraid_mirror`, `TauCeti.BraidWord.toBraid_reverse`: word-level crossing-sign negation and letter-order reversal and their compatibility with `BraidWord.toBraid` and `BraidWord.closure`.
- `TauCeti.MarkovBraid.mirror`, `TauCeti.MarkovBraid.reverse`, `TauCeti.MarkovBraid.IsKnot`, `TauCeti.MarkovBraid.IsAmphicheiral`: mirror reflection, reversal, knot predicate, and amphicheirality on `MarkovBraid`, with component-count identities (`MarkovBraid.componentCount_eq_orbitCount`, `MarkovBraid.componentCount_eq_card_components`, `MarkovBraid.componentCount_mirror`, `MarkovBraid.componentCount_reverse`, `MarkovBraid.componentCount_strandIncl`, `MarkovBraid.componentCount_pos`), Markov invariance (`IsMarkovMove.mirror`, `MarkovEquiv.mirror`, `markovEquiv_mirror_iff`, `MarkovEquiv.reverse`, `markovEquiv_reverse_iff`), nontriviality (`MarkovBraid.instNontrivial`), and non-vacuity witnesses (`MarkovBraid.isKnot_unknot`, `MarkovBraid.not_isKnot_two_unlink`, `MarkovBraid.isAmphicheiral_unknot`, `MarkovBraid.not_isAmphicheiral_trefoil`).
- `TauCeti.MarkovBraid.jonesPolynomial`, `TauCeti.jonesBraidInvariant`: closed-braid Jones polynomial in `ℤ[T;T⁻¹]` and its quotient invariant on `Quot MarkovEquiv`, with `IsMarkovMove.jonesPolynomial_eq`, `MarkovEquiv.jonesPolynomial_eq`, `MarkovBraid.jonesTrace_eq_jonesDelta_mul_eval₂_jonesPolynomial`, `MarkovBraid.eval₂_reducedHomfly_eq_eval₂_jonesPolynomial`, `MarkovBraid.jonesPolynomial_one_strand`, `MarkovBraid.jonesPolynomial_one`, `MarkovBraid.jonesPolynomial_sigma`, `MarkovBraid.jonesPolynomial_strandIncl`, `MarkovBraid.jonesPolynomial_skein`, `MarkovBraid.eq_jonesPolynomial_of_skein`, `MarkovBraid.jonesPolynomial_mirror`, `MarkovBraid.IsAmphicheiral.invert_jonesPolynomial`, `MarkovBraid.jonesPolynomial_reverse`, `MarkovBraid.jonesPolynomial_sigma_pow_three`, and `MarkovBraid.jonesPolynomial_sigma_inv_pow_three`.

**Literature-linked results**

- *theorem, narrower than source* — Defines the Jones polynomial on closed Markov braids and the quotient invariant under Markov equivalence over Z[T;T^{-1}] with T = t^{1/2}. (4 declarations; Jones 1985; Jones 1987; Lickorish 1997)
- *theorem, exact match* — Unknot normalization V(unknot) = 1, unlink factor (-(T + T^{-1}))^n, and two-sided Jones skein relation T^{-2} V(L_+) - T^2 V(L_-) = (T - T^{-1}) V(L_0) with T = t^{1/2}. (4 declarations; Jones 1985; Lickorish 1997)
- *theorem, exact match* — Mirror reflection T |-> T^{-1}, orientation-reversal invariance, amphicheiral obstruction, and right/left trefoil polynomials T^2 + T^6 - T^8 and T^{-2} + T^{-6} - T^{-8}. (5 declarations; Jones 1985; Lickorish 1997)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Jones 1985](https://doi.org/10.1090/s0273-0979-1985-15304-2), *A polynomial invariant for knots via von Neumann algebras*; Birman 1974, *Braids, Links, and Mapping Class Groups*; [Jones 1987](https://doi.org/10.2307/1971403), *Hecke Algebra Representations of Braid Groups and Link Polynomials*


### Tower Factorization, Connected Sums, and Disjoint Unions

`PaperLib.KnotTheory.JonesPolynomial.ConnectedSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/JonesPolynomial/ConnectedSum.lean) · 45 public theorems · 6 definitions · 940 lines

This module develops shifted strand embeddings on the Temperley–Lieb tower, proves multiplicative factorization of abstract unnormalized Markov traces across shared-strand and disjoint-strand products over arbitrary commutative semirings without division, and establishes the mirror, component-count, knot-predicate, Jones trace, and closed-braid Jones polynomial formulas for connected sums and disjoint unions of Markov braids and braid words.

**Main declarations**

- `TauCeti.TemperleyLieb.castAdd`, `TauCeti.TemperleyLieb.natAdd`: bottom-strand and top-strand $R$-algebra embeddings $\mathrm{TL}_{n+1}(R, \delta) \to \mathrm{TL}_{n+m+1}(R, \delta)$ and $\mathrm{TL}_{m+1}(R, \delta) \to \mathrm{TL}_{n+m+1}(R, \delta)$ over a commutative semiring $R$, together with `TauCeti.TemperleyLieb.castAdd_def`, `TauCeti.TemperleyLieb.castAdd_e`, `TauCeti.TemperleyLieb.castAdd_zero`, `TauCeti.TemperleyLieb.castAdd_one`, `TauCeti.TemperleyLieb.castAdd_succ`, `TauCeti.TemperleyLieb.natAdd_def`, `TauCeti.TemperleyLieb.natAdd_e`, `TauCeti.TemperleyLieb.natAdd_zero`, `TauCeti.TemperleyLieb.natAdd_strandIncl`, and `TauCeti.TemperleyLieb.commute_castAdd_natAdd_succ`.
- `TauCeti.TemperleyLieb.IsMarkovTrace.mul_map_castAdd_mul_natAdd`, `TauCeti.TemperleyLieb.IsMarkovTrace.map_castAdd_succ_mul_natAdd_succ`: division-free shared-strand and disjoint-strand factorization of any unnormalized Markov trace over a commutative semiring.
- `TauCeti.BraidGroup.exponentSum_castAdd`, `TauCeti.BraidGroup.exponentSum_natAdd`, `TauCeti.BraidGroup.permHom_castAdd_castLE`, `TauCeti.BraidGroup.permHom_castAdd_of_lt`, `TauCeti.BraidGroup.permHom_natAdd_natAdd`, `TauCeti.BraidGroup.permHom_natAdd_of_lt`, `TauCeti.BraidGroup.commute_castAdd_strandIncl_natAdd_succ`, `TauCeti.TemperleyLieb.jones_castAdd`, `TauCeti.TemperleyLieb.jones_natAdd`: exponent-sum, strand-permutation, commutation, and Jones-representation compatibilities for `BraidGroup.castAdd` and `BraidGroup.natAdd`.
- `TauCeti.MarkovBraid.connectedSum`, `TauCeti.MarkovBraid.disjointUnion`: connected sum $\beta_1 \# \beta_2$ (sharing middle strand $n$) and disjoint union $\beta_1 \sqcup \beta_2$ (with no shared strands) of Markov braids, with `TauCeti.MarkovBraid.connectedSum_def`, `TauCeti.MarkovBraid.predStrands_connectedSum`, `TauCeti.MarkovBraid.braid_connectedSum`, `TauCeti.MarkovBraid.connectedSum_mk`, `TauCeti.MarkovBraid.disjointUnion_def`, `TauCeti.MarkovBraid.predStrands_disjointUnion`, `TauCeti.MarkovBraid.braid_disjointUnion`, `TauCeti.MarkovBraid.disjointUnion_mk`, `TauCeti.MarkovBraid.mirror_connectedSum`, and `TauCeti.MarkovBraid.mirror_disjointUnion`.
- `TauCeti.MarkovBraid.componentCount_disjointUnion`, `TauCeti.MarkovBraid.componentCount_connectedSum_add_one`, `TauCeti.MarkovBraid.componentCount_connectedSum_eq_one_iff`, `TauCeti.MarkovBraid.isKnot_connectedSum_iff`, `TauCeti.MarkovBraid.not_isKnot_disjointUnion`: closure component-count laws $c(\beta_1 \sqcup \beta_2) = c(\beta_1) + c(\beta_2)$ and $c(\beta_1 \# \beta_2) + 1 = c(\beta_1) + c(\beta_2)$, knot-presentation criterion for connected sums, and non-knot property of disjoint unions.
- `TauCeti.MarkovBraid.jonesDelta_mul_jonesTrace_connectedSum`, `TauCeti.MarkovBraid.jonesTrace_disjointUnion`: factorization of the writhe-normalized Temperley–Lieb Jones trace over any commutative ring.
- `TauCeti.BraidWord.disjointUnion`, `TauCeti.BraidWord.disjointUnion_def`, `TauCeti.BraidWord.length_disjointUnion`, `TauCeti.BraidWord.toBraid_disjointUnion`, `TauCeti.BraidWord.jonesPolynomial_closure_connectedSum`, `TauCeti.BraidWord.jonesPolynomial_closure_disjointUnion`, `TauCeti.MarkovBraid.jonesPolynomial_connectedSum`, `TauCeti.MarkovBraid.jonesPolynomial_disjointUnion`: disjoint union of braid words and multiplicativity of the closed-braid Jones polynomial on braid words and Markov braids in $\mathbb{Z}[T, T^{-1}]$.

**Literature-linked results**

- *theorem, narrower than source* — Block-sum embeddings of Temperley-Lieb algebras and closed-braid connected sum / split union models. (4 declarations; Lickorish 1997; Kassel 1995)
- *theorem, exact match* — Connected-sum multiplicativity V(L_1 # L_2) = V(L_1) V(L_2) and disjoint-union product law -(T + T^{-1}) V(L_1) V(L_2). (4 declarations; Jones 1985; Lickorish 1997)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; Birman 1974, *Braids, Links, and Mapping Class Groups*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Jones 1985](https://doi.org/10.1090/s0273-0979-1985-15304-2), *A polynomial invariant for knots via von Neumann algebras*


### Seifert-Circle Degree Bounds and Positive Braids

`PaperLib.KnotTheory.JonesPolynomial.DegreeBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/JonesPolynomial/DegreeBounds.lean) · 36 public theorems · 1 definitions · 641 lines

This module establishes Seifert-state exponent bounds for the Jones polynomial of oriented planar diagram codes and closed braids, together with the exact minimum-degree monomial and non-unknotting theorems for closures of positive braid words.

**Main declarations**

- `TauCeti.OrientedPDCode.card_filter_ne_seifertState`: decomposition of the Hamming distance from `seifertState` into positive `B`-flips and negative `A`-flips.
- `TauCeti.OrientedPDCode.jonesStateWeight_eq_pow_mul_T`: Seifert-flip monomial formula for `jonesStateWeight`.
- `TauCeti.OrientedPDCode.coeff_neg_T_add_T_neg_pow_eq_zero_of_lt`, `TauCeti.OrientedPDCode.coeff_neg_T_add_T_neg_pow_eq_zero_of_gt`, `TauCeti.OrientedPDCode.coeff_neg_T_add_T_neg_pow_neg`, `TauCeti.OrientedPDCode.coeff_neg_T_add_T_neg_pow_pos`: support bounds and extremal coefficients of powers of the Jones loop factor `-(T 1 + T (-1))`.
- `TauCeti.OrientedPDCode.coeff_jonesPolynomial_eq_zero_of_lt`, `TauCeti.OrientedPDCode.coeff_jonesPolynomial_eq_zero_of_gt`, `TauCeti.OrientedPDCode.degree_jonesPolynomial_le`: Seifert-circle degree bounds for the Jones polynomial of an oriented diagram code.
- `TauCeti.BraidWord.positiveCrossingCount_closure`, `TauCeti.BraidWord.negativeCrossingCount_closure`, `TauCeti.BraidWord.stateLoopCount_seifertState_closure`: crossing-sign counts and Seifert circle count of a braid closure.
- `TauCeti.BraidWord.coeff_jonesPolynomial_closure_eq_zero_of_lt`, `TauCeti.BraidWord.coeff_jonesPolynomial_closure_eq_zero_of_gt`, `TauCeti.BraidWord.degree_jonesPolynomial_closure_le`: degree bounds for the Jones polynomial of a closed braid on `k + 1` strands.
- `TauCeti.BraidWord.IsPositive`, `TauCeti.BraidWord.isPositive_iff`, `TauCeti.BraidWord.isPositive_single_pos`, `TauCeti.BraidWord.not_isPositive_single_neg`: positive braid words, structural simplification rules, and non-vacuity witnesses on `BraidWord 2`.
- `TauCeti.BraidWord.card_circlesAt_seifertState_closure`: two distinct Seifert circles pass through every crossing of a closed braid.
- `TauCeti.BraidWord.IsPositive.coeff_jonesPolynomial_closure_min`, `TauCeti.BraidWord.IsPositive.jonesPolynomial_closure_ne_zero`, `TauCeti.BraidWord.IsPositive.jonesPolynomial_closure_ne_one`, `TauCeti.BraidWord.IsPositive.not_reidemeisterEquiv_closure_unknot`, `TauCeti.BraidWord.IsPositive.not_markovEquiv_toBraid_one`: exact minimum-degree coefficient and non-unknotting theorems for positive closed braids.

**Literature-linked results**

- *theorem, exact match* — Upper and lower Laurent degree bounds for the Jones polynomial via Seifert-circle state-sum expansions. (4 declarations; Kauffman 1987; Lickorish 1997)
- *theorem, narrower than source* — Extremal Seifert-state monomial for closures of nonempty positive braid words, proving non-triviality of V and non-unknotting when s &lt; w.length. (5 declarations; Jones 1987; Rudolph 1982; Lickorish 1997)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Jones 1987](https://doi.org/10.2307/1971403), *Hecke Algebra Representations of Braid Groups and Link Polynomials*; [Kauffman 1987](https://doi.org/10.1016/0040-9383(87)90009-7), *State models and the Jones polynomial*; [Rudolph 1982](https://doi.org/10.1016/0040-9383(82)90014-3), *Non-trivial positive braids have positive signature*


### Evaluation of the Jones Polynomial at `I` (`T = exp(π I / 4)`), Proper Links, and Arf Invariant

`PaperLib.KnotTheory.JonesPolynomial.RootOfUnityEvaluations.ArfEvaluation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/JonesPolynomial/RootOfUnityEvaluations/ArfEvaluation.lean) · 23 public theorems · 7 definitions · 1,334 lines

Flags: 1 formalization caveat

This module builds directly on precompiled `TauCeti` braid, Markov-braid, and Seifert-matrix carriers (via `JonesRoots` and `ProperLinkRadical`). It establishes Murakami's evaluation theorem for the Jones polynomial `braidJones` at the primitive eighth root of unity `unitZeta8 = exp(π I / 4)` (corresponding to `t = ζ₈² = I`), proper links `IsProperLink`, component total linking `componentTotalLinking`, the modulo-`2` kernel of the Seifert intersection form `seifertModTwoBilin`, `braidArfInvariant`, and the headline evaluation theorem `jonesEval_atI_arfInvariant_properLink` together with concrete witnesses. All results are proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`unitZeta8`, `unitZeta8_def`, `val_unitZeta8`, `val_unitZeta8_eq`, `val_unitZeta8_inv_eq`, `unitZeta8_sq_eq_unitI`, `val_unitZeta8_add_inv`, `val_unitZeta8_sub_inv`, `eval₂_unitZeta8_braidJones_skein`, `eval₂_unitZeta8_braidJones_strandIncl`, `eval₂_unitZeta8_braidJones_eq_arfGaussSum`, `seifertArfGaussSum_eq_zero_of_exists_ker_seifertModTwoQuad_ne_zero`, `sq_seifertArfGaussSum_eq_of_forall_ker_seifertModTwoQuad_eq_zero`, `braidArfInvariant`, `braidArfInvariant_def`, `braidArfInvariant_eq_of_toBraid_eq`, `braidArfInvariant_eq_zero_of_not_isProperLink`, `braidArfInvariant_eq_of_markovEquiv`, `jonesEval_atI_arfInvariant_properLink`, `braidArfInvariant_strandIncl`, `jonesEval_atI_knot_arfInvariant`, `trefoil_isProperLink_and_arfInvariant`, `hopfLink_not_isProperLink_and_eval`, `torusTwoFour_isProperLink_and_arfInvariant`, `unlinkTwo_isProperLink_and_arfInvariant`

**Literature-linked results**

- *theorem, narrower than source* — Arf invariant of a Markov braid via the mod-2 Seifert matrix; totalized unconditionally to 0 in Lean on non-proper links where the classical Arf invariant is undefined. (1 declaration; Robertello 1965; Hoste 1984; Murakami 1986)
- *theorem, exact match* — Murakami's Gauss-sum identity for V(i): (-sqrt(2))^{c-1} (-1)^{Arf(L)} on proper links and 0 on non-proper links. (4 declarations; Murakami 1986; Jones 1985; Lickorish 1997)
- *theorem, narrower than source* — Concrete root-of-unity Arf witnesses for the trefoil, Hopf link, (2,4) torus link, and two-component unlink. (4 declarations; Murakami 1986; Lickorish 1997)

**Sources**: [Murakami 1986](https://doi.org/10.2969/jmsj/03820335), *A recursive calculation of the Arf invariant of a link*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Robertello 1965](https://doi.org/10.1002/cpa.3160180309), *An invariant of knot cobordism*; [Hoste 1984](https://doi.org/10.1016/0166-8641(84)90008-7), *The Arf invariant of a totally proper link*; [Jones 1985](https://doi.org/10.1090/s0273-0979-1985-15304-2), *A polynomial invariant for knots via von Neumann algebras*


### Cube/Sixth-Root Jones Evaluation and First Mod-3 Homology Rank of Double Branched Covers

`PaperLib.KnotTheory.JonesPolynomial.RootOfUnityEvaluations.HomologyRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/JonesPolynomial/RootOfUnityEvaluations/HomologyRank.lean) · 50 public theorems · 10 definitions · 1,190 lines

This module builds directly on precompiled `TauCeti` braid, Markov-braid, and Seifert-matrix carriers (via `PaperLib.KnotTheory.JonesPolynomial.RootOfUnityEvaluations.JonesRoots`). It establishes the Lickorish--Millett evaluation at `unitZeta12 = exp (π * I / 6)` (corresponding to `t = exp (π * I / 3)`), expressing `V_β(unitZeta12)` via `PaperLib.KnotTheory.JonesPolynomial.seifertModThreeGaussSum (V + Vᵀ)` and deducing `‖V_β(unitZeta12)‖ = √3 ^ PaperLib.KnotTheory.JonesPolynomial.braidFirstHomologyModThreeRank β`, together with evaluations for the right-handed trefoil, positive Hopf link, two-component unlink, `(2, 5)` torus knot, and `(2, 6)` torus link. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.JonesPolynomial.unitZeta12`, `PaperLib.KnotTheory.JonesPolynomial.zeta3`: distinguished primitive twelfth and cube roots of unity in `ℂ`.
- `PaperLib.KnotTheory.JonesPolynomial.seifertModThreeGaussSum`: normalized mod-`3` quadratic Gauss sum `G_3(S)` of an integer matrix `S`.
- `PaperLib.KnotTheory.JonesPolynomial.wordFirstHomologyModThreeRank`, `PaperLib.KnotTheory.JonesPolynomial.braidFirstHomologyModThreeRank`: first mod-`3` homology rank of the double branched cover of a closed braid.

**Main results**

- `PaperLib.KnotTheory.JonesPolynomial.seifertModThreeGaussSum_congr`, `PaperLib.KnotTheory.JonesPolynomial.seifertModThreeGaussSum_enlargeColumn_add_transpose`, `PaperLib.KnotTheory.JonesPolynomial.seifertModThreeGaussSum_enlargeRow_add_transpose`: unimodular congruence and Seifert-matrix enlargement formulas for `seifertModThreeGaussSum`.
- `PaperLib.KnotTheory.JonesPolynomial.seifertModThreeGaussSum_norm_sq`: polarization norm-squared identity for symmetric integer matrices.
- `PaperLib.KnotTheory.JonesPolynomial.eval₂_unitZeta12_braidJones_eq_gaussSum`: exact Lickorish--Millett Gauss-sum evaluation of `braidJones β` at `unitZeta12`.
- `PaperLib.KnotTheory.JonesPolynomial.jonesEval_cubeSixthRoot_firstHomologyRank`, `PaperLib.KnotTheory.JonesPolynomial.norm_eval₂_unitZeta12_braidJones`: headline Lickorish--Millett modulus and mod-`3` homology rank identities.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*


### Braid Jones Polynomial, Component Count Helpers, and Total Linking Number

`PaperLib.KnotTheory.JonesPolynomial.RootOfUnityEvaluations.JonesLinking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/JonesPolynomial/RootOfUnityEvaluations/JonesLinking.lean) · 36 public theorems · 5 definitions · 657 lines

This module builds directly on precompiled `TauCeti` braid, Markov-braid, and Laurent-polynomial carriers (independent of `PaperLib.KnotTheory.JonesPolynomial.Basic`). It provides helper lemmas on the canonical link component count `TauCeti.MarkovBraid.componentCount` (`componentCount_eq_orbitCount`, `componentCount_pos`, `componentCount_strandIncl`, `componentCount_sigma_mul_eq_inv`, `componentCount_sigma_mul_cases`), defines the Laurent-polynomial Jones invariant `braidJones` on closed Markov braids, and defines the doubled and halved total linking numbers `braidDoubledLinking` and `braidTotalLinking` via `wordDoubledLinkingAux` and `wordDoubledLinking`. It proves Markov invariance, the Jones skein relation, parity of doubled linking, crossing-change formulas, and the Laurent-unit inversion helper `val_unit_T_inv`. All results are proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`val_unit_T_inv`, `componentCount_eq_orbitCount`, `componentCount_pos`, `componentCount_strandIncl`, `componentCount_sigma_mul_eq_inv`, `componentCount_sigma_mul_cases`, `braidJones`, `braidJones_def`, `braidJones_eq_of_toBraid_eq`, `braidJones_mk`, `jonesTrace_eq_mul_eval₂_braidJones`, `braidJones_eq_of_markovEquiv`, `braidJones_one_zero`, `braidJones_strandIncl`, `braidJones_skein`, `braidJones_sigma_zero`, `wordDoubledLinkingAux`, `wordDoubledLinkingAux_nil`, `wordDoubledLinkingAux_cons`, `wordDoubledLinking`, `wordDoubledLinking_def`, `wordDoubledLinking_nil`, `braidDoubledLinking`, `braidDoubledLinking_def`, `braidDoubledLinking_eq_of_toBraid_eq`, `braidDoubledLinking_mk`, `braidDoubledLinking_eq_of_markovEquiv`, `braidDoubledLinking_strandIncl`, `braidDoubledLinking_crossing_change`, `even_braidDoubledLinking`, `braidTotalLinking`, `braidTotalLinking_def`, `two_mul_braidTotalLinking`, `braidTotalLinking_eq_of_markovEquiv`, `braidTotalLinking_one`, `braidTotalLinking_one_zero`, `braidTotalLinking_strandIncl`, `braidTotalLinking_eq_zero_of_componentCount_eq_one`, `braidTotalLinking_sigma_pow_two`, `braidTotalLinking_hopfLink` …

**Literature-linked results**

- *theorem, narrower than source* — Defines closed-braid Jones polynomial braidJones via the Temperley-Lieb Markov trace and the Markov-invariant total linking number braidTotalLinking. (2 declarations; Jones 1985; Jones 1987; Lickorish 1997)
- *theorem, exact match* — Skein relation and Markov invariance of braidJones and braidTotalLinking, including crossing-change jump ±1 and Hopf link witness. (5 declarations; Jones 1985; Lickorish 1997)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Jones 1985](https://doi.org/10.1090/s0273-0979-1985-15304-2), *A polynomial invariant for knots via von Neumann algebras*; [Jones 1987](https://doi.org/10.2307/1971403), *Hecke Algebra Representations of Braid Groups and Link Polynomials*


### Special Root-of-Unity Evaluations of the Jones Polynomial

`PaperLib.KnotTheory.JonesPolynomial.RootOfUnityEvaluations.JonesRoots` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/JonesPolynomial/RootOfUnityEvaluations/JonesRoots.lean) · 29 public theorems · 2 definitions · 902 lines

This module builds directly on precompiled `TauCeti` braid, Markov-braid, Laurent-polynomial, and Conway-polynomial carriers (via `JonesLinking`). It establishes the classical root-of-unity evaluations of the Jones polynomial on closed Markov braids, relating its values and derivatives at special roots of unity (`1`, `-1`, `I`, and primitive cube and sixth roots) to link component counts, total linking numbers, knot determinants via the Seifert matrix, divisibility of `W_β(t) - 1` by `(t - 1)^2 * (t^2 + t + 1)`, and second-derivative congruences modulo `6`, `12`, `24`, and `48`. Concrete witnesses are included for the positive Hopf link and right-handed trefoil. All results are proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`eval₂_braidJones_skein`, `eval₂_one_braidJones`, `eval₂_neg_one_braidJones`, `eval₂_one_derivative_braidJones`, `eval₂_sq_neg_one_braidJones`, `unitI`, `unitI_def`, `val_unitI`, `val_unitI_inv`, `norm_eval₂_I_braidJones_eq_det`, `eval₂_cubeRoot_braidJones`, `eval₂_sixthRoot_braidJones`, `jonesEval_atOne_negOne_linkingDet_simp`, `rescale_neg_one_braidJones`, `jonesHalf`, `jonesHalf_def`, `eval₂_jonesHalf_sq`, `eval₂_sq_jonesHalf_self`, `knot_jonesHalf_sub_one_dvd`, `knot_secondDeriv_congruences`, `componentCount_hopfLink`, `braidJones_hopfLink`, `eval₂_one_derivative_braidJones_hopfLink`, `componentCount_trefoil`, `braidTotalLinking_trefoil`, `braidJones_trefoil`, `jonesHalf_braidJones_trefoil`, `eval₂_one_secondDeriv_jonesHalf_trefoil`, `eval₂_one_secondDeriv_braidJones_trefoil`, `eval₂_I_jonesHalf_trefoil`, `norm_eval₂_I_braidJones_trefoil`

**Literature-linked results**

- *theorem, exact match* — Evaluations V(1) = (-2)^{c-1}, V(-1) at T=-1, V'(1) = -6(-2)^{c-2} lk(L) (with T = t^{1/2}), V_L(-1) = Delta_L(i) = ±det(L), and evaluations at cube/sixth roots of unity. (8 declarations; Jones 1985; Jones 1987; Lickorish 1997)
- *theorem, exact match* — Mod-6 and mod-12 congruences on the second derivative at t=1 relating V''(1) to the Arf / c_2 invariant, plus right-handed trefoil witness. (3 declarations; Jones 1985; Murakami 1986; Lickorish 1997)

**Sources**: [Jones 1985](https://doi.org/10.1090/s0273-0979-1985-15304-2), *A polynomial invariant for knots via von Neumann algebras*; [Jones 1987](https://doi.org/10.2307/1971403), *Hecke Algebra Representations of Braid Groups and Link Polynomials*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Murakami 1986](https://doi.org/10.2969/jmsj/03820335), *A recursive calculation of the Arf invariant of a link*


### Proper Links and Component Total Linking Numbers

`PaperLib.KnotTheory.JonesPolynomial.RootOfUnityEvaluations.ProperLink` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/JonesPolynomial/RootOfUnityEvaluations/ProperLink.lean) · 13 public theorems · 7 definitions · 895 lines

This module builds directly on precompiled `TauCeti` braid and Markov-braid carriers (via `JonesLinking` and `TauCeti.KnotTheory.Markov.Components`). It defines the per-component total linking number `componentTotalLinking` and the proper-link predicate `IsProperLink` for closed Markov braids, and proves parity, Markov invariance, knot properness, and invariance under adding an uncrossed strand. All results are proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`properLinkWordDoubledLinkingAux`, `properLinkWordDoubledLinkingAux_nil`, `properLinkWordDoubledLinkingAux_cons`, `properLinkWordDoubledLinking`, `properLinkWordDoubledLinking_def`, `properLinkWordDoubledLinking_nil`, `even_properLinkWordDoubledLinking`, `componentTotalLinking`, `componentTotalLinking_eq_of_toBraid_eq`, `componentTotalLinking_conjComponentsEquiv`, `componentTotalLinking_stabilizeComponentsEquiv`, `componentTotalLinking_stabilizeInvComponentsEquiv`, `IsProperLink`, `isProperLink_iff`, `IsProperLink.of_markovEquiv`, `isProperLink_of_componentCount_eq_one`, `isProperLink_strandIncl_iff`

**Literature-linked results**

- *theorem, exact match* — Defines proper links (every component has even total linking number with the complementary components) for closed braids. (2 declarations; Robertello 1965; Hoste 1984; Murakami 1986)
- *theorem, exact match* — Markov invariance of IsProperLink, automatic properness of knots, and stabilization preservation. (4 declarations; Hoste 1984; Lickorish 1997)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Hoste 1984](https://doi.org/10.1016/0166-8641(84)90008-7), *The Arf invariant of a totally proper link*; [Robertello 1965](https://doi.org/10.1002/cpa.3160180309), *An invariant of knot cobordism*; [Murakami 1986](https://doi.org/10.2969/jmsj/03820335), *A recursive calculation of the Arf invariant of a link*


### Proper Links and Vanishing of the Seifert Quadratic Form on the Modulo-2 Radical

`PaperLib.KnotTheory.JonesPolynomial.RootOfUnityEvaluations.ProperLinkRadical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/JonesPolynomial/RootOfUnityEvaluations/ProperLinkRadical.lean) · 1 public theorems · 1 definitions · 1,064 lines

This module builds directly on precompiled `TauCeti` braid, Markov-braid, and Seifert-matrix carriers (via `ProperLink` and `SeifertRadical`). It proves that a closed braid `w.toBraid` is a proper link (`IsProperLink ⟨n, w.toBraid⟩`) if and only if the modulo-`2` Seifert quadratic form `seifertModTwoQuad w.seifertMatrix` vanishes identically on the modulo-`2` radical `LinearMap.ker (seifertModTwoBilin w.seifertMatrix)`, by relating `seifertModTwoQuad` on component boundary cycles `braidBoundaryCycle` to the component total linking numbers modulo `2`. All results are proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`properLink_iff_forall_ker_seifertModTwoQuad_eq_zero`

**Literature-linked results**

- *theorem, exact match* — A closed braid is a proper link if and only if the mod-2 Seifert quadratic form vanishes identically on ker(V + V^T mod 2). (1 declaration; Hoste 1984; Murakami 1986; Murasugi 1969)

**Sources**: [Hoste 1984](https://doi.org/10.1016/0166-8641(84)90008-7), *The Arf invariant of a totally proper link*; [Murasugi 1969](https://doi.org/10.1090/s0002-9939-1969-0238301-5), *The Arf Invariant for Knot Types*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Murakami 1986](https://doi.org/10.2969/jmsj/03820335), *A recursive calculation of the Arf invariant of a link*


### Seifert Surface Modulo-2 Radical, Boundary Cycles, and Parity

`PaperLib.KnotTheory.JonesPolynomial.RootOfUnityEvaluations.SeifertRadical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/JonesPolynomial/RootOfUnityEvaluations/SeifertRadical.lean) · 19 public theorems · 15 definitions · 1,356 lines

This module builds directly on precompiled `TauCeti` braid, Markov-braid, and Seifert-matrix carriers together with `PaperLib.KnotTheory.SeifertMatrix.ArfInvariant`. For any braid word `w : BraidWord (n + 1)` with Seifert matrix `w.seifertMatrix`, it characterizes `LinearMap.ker (seifertModTwoBilin w.seifertMatrix)` via component boundary cycles, computes its `ZMod 2`-dimension `c - 1 - u` (where `c` is the link component count and `u` is the number of unused Artin generator levels in `w`), and proves the parity relation `u - #loops ≡ c - 1 (mod 2)`. All results are proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`even_unusedLevelCount_sub_seifertLoops_card_sub`, `braidPrefixPerm`, `braidPrefixPerm_def`, `braidPrefixPerm_zero`, `braidPrefixPerm_length`, `braidPrefixPerm_succ`, `braidActiveSum`, `braidActiveSum_def`, `braidActiveSum_at_snd_eq`, `braidActiveSum_succ_at_fst_eq`, `braidStrandSumBelow`, `braidStrandSumBelow_def`, `braidStrandSumBelow_zero`, `braidStrandSumBelow_succ_add_eq`, `braidBoundaryCycle`, `braidBoundaryCycle_def`, `braidBoundaryCycle_add`, `braidBoundaryCycle_smul`, `braidActiveSum_braidBoundaryCycle`, `braidBoundaryCycle_mem_ker`, `exists_braidBoundaryCycle_eq_of_mem_ker`, `finrank_ker_seifertModTwoBilin`, `unusedLevelCount_le_componentCount_sub_one`

**Literature-linked results**

- *theorem, narrower than source* — Boundary cycles associated to closed-braid link components in the Seifert surface homology over Z/2. (1 declaration; Hoste 1984; Murakami 1986)
- *theorem, exact match* — Surjectivity of component boundary cycles onto ker(V + V^T mod 2) and nullity formula in terms of component count and unused braid levels. (4 declarations; Hoste 1984; Murasugi 1969; Lickorish 1997)

**Sources**: [Hoste 1984](https://doi.org/10.1016/0166-8641(84)90008-7), *The Arf invariant of a totally proper link*; [Murasugi 1969](https://doi.org/10.1090/s0002-9939-1969-0238301-5), *The Arf Invariant for Knot Types*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Murakami 1986](https://doi.org/10.2969/jmsj/03820335), *A recursive calculation of the Arf invariant of a link*


### Exponent Parity and Root-of-Unity Evaluations of the Braid Jones Polynomial

`PaperLib.KnotTheory.JonesPolynomial.SpecialValues` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/JonesPolynomial/SpecialValues.lean) · 57 public theorems · 1 definitions · 892 lines

This module establishes the component-parity sign law, Laurent exponent parity, odd-component compression into integral powers of $t = T^2$, nonvanishing, component-count recovery, and special evaluations at roots of unity ($T = \pm 1$, $T^2 = -1$, and primitive third and sixth roots of unity) for the closed-braid Jones polynomial `TauCeti.MarkovBraid.jonesPolynomial`.

**Main declarations**

- `TauCeti.halfExponentCompress`: Laurent coefficient-halving map sending $P \in R[T; T^{-1}]$ to the Laurent polynomial with $k$-th coefficient $[T^{2k}] P$, together with `TauCeti.halfExponentCompress_def`, `TauCeti.coeff_halfExponentCompress`, `TauCeti.halfExponentCompress_eval₂_sq`, `TauCeti.eval₂_C_genericUnit_sq_injective`, `TauCeti.eval₂_sq_halfExponentCompress_of_coeff_two_mul_add_one_eq_zero`, and `TauCeti.exists_eval₂_sq_iff_coeff_two_mul_add_one_eq_zero`.
- `TauCeti.MarkovBraid.componentCount_sigma_mul_eq_sigma_inv_mul`, `TauCeti.MarkovBraid.componentCount_mul_sigma_mul_eq_mul_sigma_inv_mul`, `TauCeti.MarkovBraid.neg_one_pow_componentCount_sigma_mul_sub_one`, `TauCeti.MarkovBraid.even_componentCount_sigma_mul_iff`, `TauCeti.MarkovBraid.odd_componentCount_sigma_mul_iff`, `TauCeti.MarkovBraid.neg_one_pow_componentCount_strandIncl_sub_one`: invariance of the closure component count under crossing-sign reversal and parity flip under single crossing insertion or strand inclusion.
- `TauCeti.MarkovBraid.rescale_neg_one_jonesPolynomial`, `TauCeti.MarkovBraid.eval₂_neg_jonesPolynomial`, `TauCeti.MarkovBraid.coeff_jonesPolynomial_eq_zero_of_not_even_iff`: sign-substitution law $V(\beta)(-T) = (-1)^{c(\beta) - 1} V(\beta)(T)$ and vanishing of Laurent coefficients of opposite parity to $c(\beta) - 1$.
- `TauCeti.MarkovBraid.rescale_neg_one_jonesPolynomial_of_odd`, `TauCeti.MarkovBraid.coeff_jonesPolynomial_two_mul_add_one_of_odd`, `TauCeti.MarkovBraid.eval₂_sq_halfExponentCompress_of_odd`, `TauCeti.MarkovBraid.existsUnique_eval₂_sq_eq_jonesPolynomial_of_odd`, `TauCeti.MarkovBraid.IsKnot.rescale_neg_one_jonesPolynomial`, `TauCeti.MarkovBraid.IsKnot.coeff_jonesPolynomial_two_mul_add_one`, `TauCeti.MarkovBraid.IsKnot.eval₂_sq_halfExponentCompress`, `TauCeti.MarkovBraid.IsKnot.existsUnique_eval₂_sq_eq_jonesPolynomial`, `TauCeti.MarkovBraid.rescale_neg_one_jonesPolynomial_of_even`, `TauCeti.MarkovBraid.coeff_jonesPolynomial_two_mul_of_even`: odd-component and knot compression into $t = T^2$, and even-component anti-invariance under $T \mapsto -T$.
- `TauCeti.MarkovBraid.eval₂_one_jonesPolynomial`, `TauCeti.MarkovBraid.eval₂_neg_one_jonesPolynomial`, `TauCeti.MarkovBraid.sum_coeff_jonesPolynomial`, `TauCeti.MarkovBraid.jonesPolynomial_ne_zero`, `TauCeti.MarkovBraid.componentCount_eq_of_jonesPolynomial_eq`, `TauCeti.MarkovBraid.odd_componentCount_iff_exists_eval₂_sq`: evaluations at $T = \pm 1$, universal nonvanishing $V(\beta) \neq 0$, determination of $c(\beta)$ from $V(\beta)$, and the equivalence between odd component count and $T^2$-compression.
- `TauCeti.MarkovBraid.eval₂_jonesPolynomial_eq_eval₂_conwayPolynomial`, `TauCeti.MarkovBraid.eval₂_jonesPolynomial_eq_normalizedBurauAlexander`, `TauCeti.MarkovBraid.eval₂_jonesPolynomial_of_sq_add_add_one_eq_zero`, `TauCeti.MarkovBraid.eval₂_jonesPolynomial_of_sq_sub_add_one_eq_zero`: specializations at $T^2 = -1$ (recovering the Conway and normalized Burau Alexander invariants) and at roots of $T^2 \pm T + 1 = 0$.

**Literature-linked results**

- *theorem, close match* — Compresses even Laurent exponents T^{2k} |-> t^k so V_K(T) maps to the single-variable polynomial in t = T^2. (1 declaration; Jones 1985; Lickorish 1997)
- *theorem, exact match* — Relates V(T) at T^2 = -1 to the Conway/Alexander polynomial and proves primitive cube-root and sixth-root evaluations on knots and braids. (6 declarations; Jones 1985; Jones 1987; Lickorish 1997)

**Sources**: [Jones 1985](https://doi.org/10.1090/s0273-0979-1985-15304-2), *A polynomial invariant for knots via von Neumann algebras*; [Jones 1987](https://doi.org/10.2307/1971403), *Hecke Algebra Representations of Braid Groups and Link Polynomials*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Two-Strand Torus Links, the Figure-Eight Knot, and the Borromean Rings

`PaperLib.KnotTheory.JonesPolynomial.TorusLinks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/JonesPolynomial/TorusLinks.lean) · 66 public theorems · 6 definitions · 990 lines

This module computes closed-form Jones polynomials, closure component counts, mirror and amphicheirality properties, and Markov-inequivalence classifications for the family of two-strand braids `β₂(m) = (1, σ₀^m)` (`m : ℤ`) as well as the classical Hopf links, trefoils, granny and square knots, figure-eight knot, and Borromean rings.

**Main declarations**

- `TauCeti.MarkovBraid.twoStrand`: two-strand Markov braid `(1, σ₀^m)` with integer crossing exponent `m : ℤ`, together with `MarkovBraid.twoStrand_def`, `MarkovBraid.predStrands_twoStrand`, `MarkovBraid.braid_twoStrand`, `MarkovBraid.mirror_twoStrand`, `MarkovBraid.reverse_twoStrand`, `MarkovBraid.jonesPolynomial_twoStrand_neg`, `MarkovBraid.componentCount_twoStrand`, `MarkovBraid.componentCount_twoStrand_eq_one_iff`, and `MarkovBraid.isKnot_twoStrand_iff`.
- `TauCeti.MarkovBraid.jonesPolynomial_twoStrand_add_two`, `TauCeti.MarkovBraid.mul_jonesPolynomial_twoStrand`, `TauCeti.MarkovBraid.jonesPolynomial_twoStrand_natCast`, `TauCeti.MarkovBraid.jonesPolynomial_twoStrand_odd`: second-order skein recurrence and division-free closed-form formulas for `V(β₂(m))`, together with extremal-coefficient and classification theorems (`MarkovBraid.coeff_jonesPolynomial_twoStrand_odd_min`, `MarkovBraid.coeff_jonesPolynomial_twoStrand_odd_max`, `MarkovBraid.coeff_jonesPolynomial_twoStrand_odd_eq_zero_of_lt`, `MarkovBraid.coeff_jonesPolynomial_twoStrand_odd_eq_zero_of_gt`, `MarkovBraid.not_markovEquiv_twoStrand_odd`, `MarkovBraid.not_markovEquiv_twoStrand_odd_neg`, `MarkovBraid.not_isAmphicheiral_twoStrand_odd`, `MarkovBraid.not_markovEquiv_twoStrand_odd_unknot`).
- `TauCeti.MarkovBraid.grannyKnot`, `TauCeti.MarkovBraid.squareKnot`: connected-sum presentations of the granny knot and square knot on three strands, their Jones polynomials, and their Markov inequivalence (`MarkovBraid.not_markovEquiv_grannyKnot_squareKnot`, `MarkovBraid.not_isAmphicheiral_grannyKnot`, `MarkovBraid.isAmphicheiral_squareKnot`).
- `TauCeti.MarkovBraid.figureEightBraid`, `TauCeti.MarkovBraid.borromeanBraid`: three-strand braid presentations of the amphicheiral figure-eight knot and the three-component Borromean rings, their amphicheirality via three-strand half-twist conjugation, their exact Jones polynomials, and their inequivalence from trivial and trefoil links.

**Literature-linked results**

- *theorem, narrower than source* — Closed-braid representatives of (2, m) torus links, the figure-eight knot 4_1, and the Borromean rings. (3 declarations; Jones 1985; Burde & Zieschang 2003; Rolfsen 1976)
- *theorem, exact match* — Closed formula for the Jones polynomial of (2, m) torus links and chirality/non-triviality of (2, 2k+1) torus knots. (4 declarations; Jones 1985; Jones 1987; Lickorish 1997)
- *theorem, narrower than source* — Exact Jones polynomials, amphicheirality, and non-equivalence witnesses for the figure-eight knot and Borromean rings. (6 declarations; Jones 1985; Lickorish 1997; Rolfsen 1976)

**Sources**: [Jones 1985](https://doi.org/10.1090/s0273-0979-1985-15304-2), *A polynomial invariant for knots via von Neumann algebras*; [Jones 1987](https://doi.org/10.2307/1971403), *Hecke Algebra Representations of Braid Groups and Link Polynomials*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*


