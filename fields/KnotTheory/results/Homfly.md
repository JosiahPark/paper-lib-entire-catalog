# Homfly

Area `PaperLib.KnotTheory.Homfly` of DeepMind's PaperLib: 8 modules, 614 public theorems, 58 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DegreeBounds` | 44 | Lickorish–Millett Pole Bounds, Quantum-Dimension Divisibility, and Morton's z-Degree Bound |
| `HeckeFiltration` | 66 | Matsumoto Positive Braid Lifts, Cayley Reflection Distance, and Hecke Skein Filtrations |
| `Integral` | 144 | Coefficient Functoriality, Integral Lift, and Universal Base Change of HOMFLY-PT |
| `IwahoriHeckeOcneanu/HeckeOcneanuHomfly` | 84 | Type-A Iwahori–Hecke Algebras, the Jones–Ocneanu Trace, and the HOMFLY–PT Polynomial |
| `Parity` | 89 | Variable-Sign Symmetries, Laurent z-Slices, and Characteristic-Free Parity of HOMFLY-PT |
| `PositiveBraids` | 37 | Extremal Monomial, Sharp Bennequin Bound, and Chirality of Positive Closed Braids |
| `Specialization` | 56 | Diagonal Trivialization, Lickorish–Millett Congruence, and Universal Specializations of HOMFLY-PT |
| `TorusLinks` | 94 | Two-Strand Torus Links, Amphicheiral Exponent Obstructions, and the Borromean Rings |

### Lickorish–Millett Pole Bounds, Quantum-Dimension Divisibility, and Morton's z-Degree Bound

`PaperLib.KnotTheory.Homfly.DegreeBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Homfly/DegreeBounds.lean) · 44 public theorems · 6 definitions · 796 lines

Sharp lower and upper $z$-degree bounds and negative-$z$ quantum-dimension divisibility for the integral, universal commutative-ring, and field-level HOMFLY-PT polynomials of closed braids, proved via the writhe-twisted Hecke–HOMFLY evaluation on $(\mathbb{Z}[X])[B_{n + 1}]$ together with the reflection-distance filtration, Jones's symmetric-group coset factorization, and the word-length filtration from `PaperLib.KnotTheory.Homfly.HeckeFiltration`.

**Main declarations**

- `TauCeti.MarkovBraid.homflyZSlice_intReducedHomfly_eq_zero_of_lt`, `TauCeti.MarkovBraid.homflyZSlice_ringReducedHomfly_eq_zero_of_lt`, `TauCeti.MarkovBraid.coeff_coeff_ringReducedHomfly_eq_zero_of_lt_z`, `TauCeti.MarkovBraid.homflyZSlice_reducedHomfly_eq_zero_of_lt`, `TauCeti.MarkovBraid.homflyZSlice_ringHomfly_eq_zero_of_lt`: Lickorish–Millett minimum $z$-exponent bounds over $\mathbb{Z}$, commutative rings, and fields.
- `TauCeti.MarkovBraid.T_one_sub_T_neg_one_pow_dvd_homflyZSlice_intReducedHomfly`, `TauCeti.MarkovBraid.T_one_sub_T_neg_one_pow_dvd_homflyZSlice_ringReducedHomfly`, `TauCeti.MarkovBraid.T_one_sub_T_neg_one_pow_dvd_homflyZSlice_neg_nat_ringReducedHomfly`, `TauCeti.MarkovBraid.T_one_sub_T_neg_one_dvd_homflyZSlice_intReducedHomfly_of_neg`, `TauCeti.MarkovBraid.T_one_sub_T_neg_one_dvd_homflyZSlice_ringReducedHomfly_of_neg`: $(a - a^{-1})^r$ divisibility of negative-$z$ slices over $\mathbb{Z}$ and commutative rings.
- `TauCeti.MarkovBraid.IsKnot.homflyZSlice_intReducedHomfly_eq_zero_of_neg`, `TauCeti.MarkovBraid.IsKnot.homflyZSlice_ringReducedHomfly_eq_zero_of_neg`, `TauCeti.MarkovBraid.IsKnot.eval₂_homflyIncludeA_C_T_two_homflyEvenZCompress_intReducedHomfly`, `TauCeti.MarkovBraid.IsKnot.eval₂_homflyIncludeA_C_T_two_homflyEvenZCompress_ringReducedHomfly`, `TauCeti.MarkovBraid.IsKnot.eval₂_homflyIncludeA_C_T_two_homflyEvenZCompress_reducedHomfly`: knot non-negativity in $z$ and exact $z^2$-polynomial reconstruction via `homflyEvenZCompress`.
- `TauCeti.MarkovBraid.homflyZSlice_intReducedHomfly_toBraid_eq_zero_of_gt`, `TauCeti.MarkovBraid.homflyZSlice_ringReducedHomfly_toBraid_eq_zero_of_gt`, `TauCeti.MarkovBraid.coeff_coeff_ringReducedHomfly_toBraid_eq_zero_of_gt_z`, `TauCeti.MarkovBraid.homflyZSlice_reducedHomfly_toBraid_eq_zero_of_gt`: Morton's upper $z$-degree bound $\deg_z P_R(n, \beta(w)) \le \ell(w) - n$ for closed braid words.
- `TauCeti.KnotTheory.homflyZSlice_ringHomflyUnknot_pow`, `TauCeti.MarkovBraid.homflyZSlice_neg_nat_ringReducedHomfly_one_ne_zero`, `TauCeti.MarkovBraid.not_T_one_sub_T_neg_one_pow_succ_dvd_homflyZSlice_intReducedHomfly_one`, `TauCeti.MarkovBraid.homflyZSlice_two_intReducedHomfly_trefoil_ne_zero`: exact unknot-power slices and sharpness witnesses.

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Lickorish & Millett 1987](https://doi.org/10.1016/0040-9383(87)90025-5), *A polynomial invariant of oriented links*; [Morton 1986](https://doi.org/10.1017/s0305004100063982), *Seifert circles and knot polynomials*; [Jones 1987](https://doi.org/10.2307/1971403), *Hecke Algebra Representations of Braid Groups and Link Polynomials*


### Matsumoto Positive Braid Lifts, Cayley Reflection Distance, and Hecke Skein Filtrations

`PaperLib.KnotTheory.Homfly.HeckeFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Homfly/HeckeFiltration.lean) · 66 public theorems · 6 definitions · 1,022 lines

Matsumoto's reduced-word positive braid lift `TauCeti.BraidGroup.ofPerm` from `Equiv.Perm (Fin n)` to `BraidGroup n`, the strand-inclusion permutation homomorphism `TauCeti.permStrandIncl`, Jones's symmetric-group coset factorization in `Equiv.Perm (Fin (n + 2))`, the Cayley reflection distance `TauCeti.permReflectionDist` and its orbit-count triangle inequality, and the reflection-distance and word-length spanning filtrations in `(ℤ[X])[BraidGroup (n + 1)]` modulo `TauCeti.BraidGroup.heckeSkein (ℤ[X]) Polynomial.X (n + 1)`.

**Main declarations**

- `TauCeti.permStrandIncl`, `TauCeti.length_permStrandIncl`, `TauCeti.orbitCount_permStrandIncl`, `TauCeti.permHom_strandIncl`: group homomorphism extending `Equiv.Perm (Fin (n + 1))` to `Equiv.Perm (Fin (n + 2))` by fixing `Fin.last (n + 1)`, preserving Coxeter length and adding one cycle orbit.
- `TauCeti.BraidGroup.ofPerm`, `TauCeti.BraidGroup.ofPerm_wordProd`, `TauCeti.BraidGroup.permHom_ofPerm`, `TauCeti.BraidGroup.writhe_ofPerm`, `TauCeti.BraidGroup.exists_positive_braidWord_ofPerm`, `TauCeti.BraidGroup.ofPerm_mul_of_length_add`, `TauCeti.BraidGroup.ofPerm_mul_sigma_of_not_isRightDescent`, `TauCeti.BraidGroup.ofPerm_mul_sigma_inv_of_isRightDescent`, `TauCeti.BraidGroup.strandIncl_ofPerm`, `TauCeti.BraidGroup.ofPerm_coset_factorization`: Matsumoto's positive permutation braid lift and Jones's symmetric-group coset factorization.
- `TauCeti.permReflectionDist`, `TauCeti.permReflectionDist_self`, `TauCeti.permReflectionDist_mul_right_same`, `TauCeti.permReflectionDist_mul_swap_right_le`, `TauCeti.permReflectionDist_triangle`, `TauCeti.orbitCount_le_orbitCount_add_permReflectionDist`: Cayley reflection distance on `Equiv.Perm (Fin (n + 1))` and its metric and orbit-count inequalities.
- `TauCeti.BraidGroup.reflectionFiltration`, `TauCeti.BraidGroup.single_mem_reflectionFiltration_sup_heckeSkein`: reflection-distance `ℤ[X]`-submodule filtration in `(ℤ[X])[BraidGroup (n + 1)]` modulo the Hecke skein ideal.
- `TauCeti.BraidGroup.wordLengthFiltration`, `TauCeti.BraidGroup.mul_single_sigma_mem_wordLengthFiltration_sup_heckeSkein`, `TauCeti.BraidGroup.mul_single_sigma_inv_mem_wordLengthFiltration_sup_heckeSkein`, `TauCeti.BraidWord.single_toBraid_mem_wordLengthFiltration_sup_heckeSkein`, `TauCeti.BraidGroup.single_ofPerm_mul_ofPerm_mem_wordLengthFiltration_sup_heckeSkein`: word-length `ℤ`-submodule filtration in `(ℤ[X])[BraidGroup (n + 1)]` modulo the Hecke skein ideal.

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Geck & Pfeiffer 2000](https://doi.org/10.1093/oso/9780198502500.001.0001), *Characters of Finite Coxeter Groups and Iwahori-Hecke Algebras*; [Jones 1987](https://doi.org/10.2307/1971403), *Hecke Algebra Representations of Braid Groups and Link Polynomials*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*


### Coefficient Functoriality, Integral Lift, and Universal Base Change of HOMFLY-PT

`PaperLib.KnotTheory.Homfly.Integral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Homfly/Integral.lean) · 144 public theorems · 17 definitions · 1,150 lines

Coefficientwise ring homomorphisms and ring equivalences on two-variable Laurent polynomials `(R[z, z⁻¹])[a, a⁻¹]`, the universal unknot factor `(a - a⁻¹) z⁻¹` and its regularity over arbitrary commutative rings, existence and uniqueness of the integral reduced and unreduced HOMFLY-PT polynomials over `ℤ`, universal commutative-ring HOMFLY-PT invariants via scalar extension from `ℤ`, characteristic-free agreement with the field-level HOMFLY-PT polynomials, field-extension invariance and characteristic comparison of extremal HOMFLY $a$-exponents and $a$-spread, universal nonvanishing over nontrivial commutative rings, and descent to `TauCeti.MarkovQuotient` together with the disjoint-union multiplicative homomorphism `MarkovQuotient.ringHomflyMulHom`.

**Main declarations**

- `TauCeti.KnotTheory.homflyMapRingHom`, `TauCeti.KnotTheory.homflyMapRingEquiv`: coefficientwise ring homomorphisms and ring equivalences on `LaurentPolynomial (LaurentPolynomial R)`.
- `TauCeti.KnotTheory.ringHomflyUnknot`, `TauCeti.KnotTheory.intHomflyUnknot`, `TauCeti.KnotTheory.isRegular_ringHomflyUnknot`, `TauCeti.KnotTheory.isRegular_intHomflyUnknot`.
- `TauCeti.MarkovBraid.intReducedHomfly`, `TauCeti.MarkovBraid.intHomfly`, `TauCeti.MarkovBraid.eq_intReducedHomfly_of_skein`, `TauCeti.MarkovBraid.eq_intHomfly_of_skein`.
- `TauCeti.MarkovBraid.ringReducedHomfly`, `TauCeti.MarkovBraid.ringHomfly`, `TauCeti.MarkovBraid.ringReducedHomfly_eq_reducedHomfly`, `TauCeti.MarkovBraid.ringHomfly_eq_homfly`, `TauCeti.MarkovBraid.homflyMapRingHom_reducedHomfly`, `TauCeti.MarkovBraid.homflyMapRingHom_homfly`, `TauCeti.MarkovBraid.homflyMinExp_rat_le`, `TauCeti.MarkovBraid.homflyMaxExp_le_rat`, `TauCeti.MarkovBraid.homflySpread_le_rat`, `TauCeti.MarkovBraid.ringReducedHomfly_ne_zero`, `TauCeti.MarkovBraid.ringHomfly_ne_zero`.
- `TauCeti.MarkovQuotient.intReducedHomfly`, `TauCeti.MarkovQuotient.intHomfly`, `TauCeti.MarkovQuotient.ringReducedHomfly`, `TauCeti.MarkovQuotient.ringHomfly`, `TauCeti.MarkovQuotient.reducedHomfly`, `TauCeti.MarkovQuotient.homfly`, `TauCeti.MarkovQuotient.ringHomflyMulHom`.

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Freyd, Yetter, Hoste et al. 1985](https://doi.org/10.1090/s0273-0979-1985-15361-3), *A new polynomial invariant of knots and links*; [Lickorish & Millett 1987](https://doi.org/10.1016/0040-9383(87)90025-5), *A polynomial invariant of oriented links*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*


### Type-A Iwahori–Hecke Algebras, the Jones–Ocneanu Trace, and the HOMFLY–PT Polynomial

`PaperLib.KnotTheory.Homfly.IwahoriHeckeOcneanu.HeckeOcneanuHomfly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Homfly/IwahoriHeckeOcneanu/HeckeOcneanuHomfly.lean) · 84 public theorems · 17 definitions · 1,252 lines

This module develops textbook results on the type-$A_{n-1}$ Iwahori–Hecke algebra, finite-stage restrictions of the Jones–Ocneanu Markov trace, braid mirror/reversal/sum operations, the universal integral HOMFLY–PT polynomial in $\mathbb{Z}[z^{\pm 1}][a^{\pm 1}]$, the Ocneanu–Hecke trace bridge, connected-sum/disjoint-union/mirror/reversal symmetries, and classical knot evaluations, extending `TauCeti` carriers directly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.KnotTheory.Homfly.typeAHeckeStageTrace`: restriction of the Jones–Ocneanu trace `TauCeti.InfiniteTypeAHeckeAlgebra.ocneanuTrace` to the finite stage `TauCeti.TypeAHeckeAlgebra R q n`.
- `PaperLib.KnotTheory.Homfly.braidMirror`, `PaperLib.KnotTheory.Homfly.braidReverse`: crossing-sign mirror endomorphism and generator-order reversal anti-automorphism on `TauCeti.BraidGroup n`.
- `PaperLib.KnotTheory.Homfly.markovMirror`, `PaperLib.KnotTheory.Homfly.markovReverse`, `PaperLib.KnotTheory.Homfly.markovConnectedSum`, `PaperLib.KnotTheory.Homfly.markovDisjointUnion`: mirror reflection, orientation reversal, connected sum, and disjoint union on `TauCeti.MarkovBraid`.
- `PaperLib.KnotTheory.Homfly.twoStrandBraid`, `PaperLib.KnotTheory.Homfly.figureEightBraid`: two-strand torus braids and the three-strand figure-eight braid.
- `PaperLib.KnotTheory.Homfly.homflyMirrorEquiv`: the HOMFLY–PT mirror involution $a \mapsto a^{-1}$, $z \mapsto -z$ on $R[z^{\pm 1}][a^{\pm 1}]$.
- `PaperLib.KnotTheory.Homfly.homflyMapRingHom`: coefficientwise ring homomorphism on $R[z^{\pm 1}][a^{\pm 1}]$ induced by a ring homomorphism $R \to S$.
- `PaperLib.KnotTheory.Homfly.intHomflyUnknot`, `PaperLib.KnotTheory.Homfly.intHomflyPoly`: the integral unknot factor $(a - a^{-1}) z^{-1}$ and the universal integral unknot-normalized HOMFLY–PT invariant of closed braids in $\mathbb{Z}[z^{\pm 1}][a^{\pm 1}]$.

**Main results**

- `PaperLib.KnotTheory.Homfly.heckeAlgebra_finrank_eq_factorial`: free rank $n!$ of `TauCeti.TypeAHeckeAlgebra R q n` over any nontrivial commutative ring.
- `PaperLib.KnotTheory.Homfly.eq_typeAHeckeStageTrace_of_markov`: finite-stage tower uniqueness of the Jones–Ocneanu Markov trace.
- `PaperLib.KnotTheory.Homfly.existsUnique_homflyMapRingHom_eq_reducedHomfly_rat`, `PaperLib.KnotTheory.Homfly.homflyMapRingHom_intHomflyPoly`: unique integral lift of `TauCeti.MarkovBraid.reducedHomfly ℚ` and characteristic-free base change to every field $K$.
- `PaperLib.KnotTheory.Homfly.eval₂_reducedHomfly_eq_heckeTrace_ocneanuTrace`, `PaperLib.KnotTheory.Homfly.eval₂_intHomflyPoly_eq_heckeTrace_ocneanuTrace`: bridge equating specialized field and integral HOMFLY–PT polynomials with `TauCeti.MarkovBraid.heckeTrace` at `TauCeti.InfiniteTypeAHeckeAlgebra.ocneanuTrace`.
- `PaperLib.KnotTheory.Homfly.reducedHomfly_connectedSum`, `PaperLib.KnotTheory.Homfly.reducedHomfly_disjointUnion`, `PaperLib.KnotTheory.Homfly.reducedHomfly_mirror`, `PaperLib.KnotTheory.Homfly.reducedHomfly_reverse` (and their `intHomflyPoly_*` integral counterparts): connected-sum, disjoint-union, mirror, and orientation-reversal symmetries.
- `PaperLib.KnotTheory.Homfly.reducedHomfly_rightTrefoil`, `PaperLib.KnotTheory.Homfly.reducedHomfly_leftTrefoil`, `PaperLib.KnotTheory.Homfly.reducedHomfly_figureEight`, `PaperLib.KnotTheory.Homfly.reducedHomfly_figureEight_mirror`, `PaperLib.KnotTheory.Homfly.not_markovEquiv_rightTrefoil_leftTrefoil`: exact evaluations of the trefoils and figure-eight knot, amphicheirality of $4_1$, and chirality separation of $3_1$.

**Sources**: [Kassel & Turaev 2008](https://doi.org/10.1007/978-0-387-68548-9), *Braid Groups*; [Jones 1987](https://doi.org/10.2307/1971403), *Hecke Algebra Representations of Braid Groups and Link Polynomials*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Freyd, Yetter, Hoste et al. 1985](https://doi.org/10.1090/s0273-0979-1985-15361-3), *A new polynomial invariant of knots and links*; [Lickorish & Millett 1987](https://doi.org/10.1016/0040-9383(87)90025-5), *A polynomial invariant of oriented links*


### Variable-Sign Symmetries, Laurent z-Slices, and Characteristic-Free Parity of HOMFLY-PT

`PaperLib.KnotTheory.Homfly.Parity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Homfly/Parity.lean) · 89 public theorems · 10 definitions · 940 lines

Laurent $z$-slice linear extraction, finite $z$-support reconstruction, and canonical inclusion of $R[a, a^{-1}]$ into two-variable Laurent polynomials $(R[z, z^{-1}])[a, a^{-1}]$; individual $a$-sign and $z$-sign algebra automorphisms together with even-$z$ polynomial compression and $z^2$-evaluation recovery; component-count sign symmetries of the integral, universal commutative-ring, and field-level reduced and unreduced HOMFLY-PT polynomials; characteristic-free individual exponent parity over arbitrary commutative rings (including characteristic $2$); and unconditional component-count parity of extremal HOMFLY-PT $a$-exponents together with evenness of the HOMFLY-PT $a$-spread over arbitrary fields.

**Main declarations**

- `TauCeti.KnotTheory.homflyZSlice`, `TauCeti.KnotTheory.homflyIncludeA`, `TauCeti.KnotTheory.homflyZSupport`: $R$-linear extraction of the $z^k$-slice in $R[a, a^{-1}]$, canonical ring inclusion $R[a, a^{-1}] \to (R[z, z^{-1}])[a, a^{-1}]$, and finite $z$-exponent support with exact slice reconstruction `TauCeti.KnotTheory.sum_homflyZSupport_mul_C_T`.
- `TauCeti.KnotTheory.homflyNegAEquiv`, `TauCeti.KnotTheory.homflyNegZEquiv`, `TauCeti.KnotTheory.homflyEvenZCompress`: individual variable-sign $R$-algebra automorphisms ($a \mapsto -a$ and $z \mapsto -z$) factoring `TauCeti.KnotTheory.homflyParityEquiv`, and even-$z$ polynomial compression into $(R[a, a^{-1}])[X]$ with reconstruction theorem `TauCeti.KnotTheory.eval₂_homflyIncludeA_C_T_two_homflyEvenZCompress`.
- `TauCeti.MarkovBraid.homflyNegAEquiv_intReducedHomfly`, `TauCeti.MarkovBraid.homflyNegZEquiv_intReducedHomfly`, `TauCeti.MarkovBraid.homflyNegAEquiv_ringReducedHomfly`, `TauCeti.MarkovBraid.homflyNegZEquiv_ringReducedHomfly`, `TauCeti.MarkovBraid.homflyNegAEquiv_ringHomfly`, `TauCeti.MarkovBraid.homflyNegZEquiv_ringHomfly`: component-count sign symmetries over $\mathbb{Z}$, every commutative ring $R$, and every field $K$.
- `TauCeti.MarkovBraid.coeff_ringReducedHomfly_eq_zero_of_not_even_a`, `TauCeti.MarkovBraid.coeff_ringReducedHomfly_eq_zero_of_not_even_z`, `TauCeti.MarkovBraid.coeff_ringHomfly_eq_zero_of_not_even_a`, `TauCeti.MarkovBraid.coeff_ringHomfly_eq_zero_of_not_even_z`: characteristic-free vanishing of coefficients of opposite parity to $c(\beta) - 1$ (reduced) or $c(\beta)$ (unreduced).
- `TauCeti.MarkovBraid.even_homflyMinExp_sub_componentCount_sub_one`, `TauCeti.MarkovBraid.even_homflyMaxExp_sub_componentCount_sub_one`, `TauCeti.MarkovBraid.even_homflySpread`: unconditional parity of extremal $a$-exponents and evenness of `homflySpread` over every field $K$.

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Lickorish & Millett 1987](https://doi.org/10.1016/0040-9383(87)90025-5), *A polynomial invariant of oriented links*; [Morton 1986](https://doi.org/10.1017/s0305004100063982), *Seifert circles and knot polynomials*; [Freyd, Yetter, Hoste et al. 1985](https://doi.org/10.1090/s0273-0979-1985-15361-3), *A new polynomial invariant of knots and links*


### Extremal Monomial, Sharp Bennequin Bound, and Chirality of Positive Closed Braids

`PaperLib.KnotTheory.Homfly.PositiveBraids` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Homfly/PositiveBraids.lean) · 37 public theorems · 0 definitions · 703 lines

Characteristic-free Morton $a$-support bounds over `ℤ` and arbitrary commutative rings, together with the bi-extremal monomial, exact maximum HOMFLY-PT $a$-exponent, sharpness of Morton's Bennequin self-linking inequality, attainment of Morton's upper $z$-degree bound, chirality, and unlink non-equivalence for closures of positive braid words and their mirror duals, all proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.MarkovBraid.coeff_intReducedHomfly_eq_zero_of_lt`, `PaperLib.MarkovBraid.coeff_intReducedHomfly_eq_zero_of_gt`, `PaperLib.MarkovBraid.coeff_ringReducedHomfly_eq_zero_of_lt`, `PaperLib.MarkovBraid.coeff_ringReducedHomfly_eq_zero_of_gt`: characteristic-free Morton $a$-support bounds over `ℤ` and commutative rings `R`.
- `PaperLib.BraidWord.IsPositive.writhe_toBraid`, `PaperLib.BraidWord.IsPositive.selfLinking_toBraid`, `PaperLib.BraidWord.IsPositive.coeff_intReducedHomfly_toBraid_eq_zero_of_gt_a`, `PaperLib.BraidWord.IsPositive.coeff_ringReducedHomfly_toBraid_eq_zero_of_gt_a`, `PaperLib.BraidWord.IsPositive.coeff_reducedHomfly_toBraid_eq_zero_of_gt_a`, `PaperLib.BraidWord.IsPositive.coeff_intReducedHomfly_toBraid_eq_zero_of_lt_a`, `PaperLib.BraidWord.IsPositive.coeff_ringReducedHomfly_toBraid_eq_zero_of_lt_a`, `PaperLib.BraidWord.IsPositive.coeff_reducedHomfly_toBraid_eq_zero_of_lt_a`: writhe, self-linking number, and $a$-support bounds for positive braid words.
- `PaperLib.BraidWord.IsPositive.coeff_intReducedHomfly_toBraid_max`, `PaperLib.BraidWord.IsPositive.coeff_ringReducedHomfly_toBraid_max`, `PaperLib.BraidWord.IsPositive.coeff_reducedHomfly_toBraid_max`, `PaperLib.BraidWord.IsPositive.coeff_ringReducedHomfly_toBraid_max_a_ne_zero`, `PaperLib.BraidWord.IsPositive.coeff_intReducedHomfly_toBraid_max_a_ne_zero`: unit bi-extremal coefficient $[a^{n - \ell(w)} z^{\ell(w) - n}] P_R(n, \beta(w)) = 1$ over `ℤ`, commutative rings, and fields.
- `PaperLib.BraidWord.IsPositive.homflyMaxExp_toBraid`, `PaperLib.BraidWord.IsPositive.selfLinking_toBraid_eq_neg_homflyMaxExp_sub_one`, `PaperLib.BraidWord.IsPositive.selfLinking_le_of_markovEquiv`: exact maximum HOMFLY-PT $a$-exponent $n - \ell(w)$ in every characteristic and sharpness of Morton's Bennequin bound.
- `PaperLib.BraidWord.IsPositive.homflyZSlice_ringReducedHomfly_toBraid_ne_zero`, `PaperLib.BraidWord.IsPositive.homflyZSlice_intReducedHomfly_toBraid_ne_zero`, `PaperLib.BraidWord.IsPositive.homflyZSlice_reducedHomfly_toBraid_ne_zero`, `PaperLib.BraidWord.IsPositive.mem_homflyZSupport_ringReducedHomfly_toBraid`, `PaperLib.BraidWord.IsPositive.mem_homflyZSupport_intReducedHomfly_toBraid`, `PaperLib.BraidWord.IsPositive.homflyZSupport_ringReducedHomfly_toBraid_nonempty`, `PaperLib.BraidWord.IsPositive.max'_homflyZSupport_ringReducedHomfly_toBraid`: attainment of Morton's upper $z$-degree bound $\ell(w) - n$ over every nontrivial commutative ring.
- `PaperLib.BraidWord.IsPositive.not_isAmphicheiral_toBraid`, `PaperLib.BraidWord.IsPositive.not_markovEquiv_toBraid_mirror`, `PaperLib.BraidWord.IsPositive.not_markovEquiv_toBraid_unlink`, `PaperLib.BraidWord.IsPositive.homflyMinExp_toBraid_mirror`, `PaperLib.BraidWord.IsPositive.not_isAmphicheiral_toBraid_mirror`, `PaperLib.BraidWord.IsPositive.not_markovEquiv_toBraid_mirror_unlink`, `PaperLib.MarkovBraid.isAmphicheiral_one`, `PaperLib.BraidWord.isAmphicheiral_toBraid_nil`, `PaperLib.BraidWord.isAmphicheiral_toBraid_single_pos`, `PaperLib.BraidWord.exists_isPositive_lt_length_not_isAmphicheiral`: chirality and unlink non-equivalence of positive closed braids with $n < \ell(w)$, mirror-dual corollaries, and boundary sharpness witnesses at $\ell(w) \le n$.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*


### Diagonal Trivialization, Lickorish–Millett Congruence, and Universal Specializations of HOMFLY-PT

`PaperLib.KnotTheory.Homfly.Specialization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Homfly/Specialization.lean) · 56 public theorems · 0 definitions · 967 lines

Universal commutative-ring specializations of `intReducedHomfly`, `intHomfly`, `ringReducedHomfly`, and `ringHomfly`: positive-diagonal trivialization at $u = x - x^{-1}$, the signed-diagonal component-parity identity at $u = x^{-1} - x$, component-count parity recovery, the Lickorish–Millett constant-$z$ knot congruence $(a - a^{-1})^2 \mid (p_0(\beta)(a) - 1)$ with exact quotient formula and $a = \pm 1$ evaluations, and division-free specializations over arbitrary commutative rings to the writhe-normalized $\mathfrak{sl}_N$ Jimbo trace, Temperley–Lieb trace and reduced Jones polynomial, normalized Burau–Alexander invariant, and Seifert-matrix Conway polynomial.

**Main declarations**

- `TauCeti.KnotTheory.eval₂_homflyNegAEquiv`, `TauCeti.KnotTheory.eval₂_homflyNegZEquiv`: intertwining of `homflyNegAEquiv` and `homflyNegZEquiv` with iterated Laurent evaluation.
- `TauCeti.KnotTheory.eval₂_ringHomflyUnknot_diagonal`, `TauCeti.MarkovBraid.eval₂_ringReducedHomfly_diagonal`, `TauCeti.MarkovBraid.eval₂_ringHomfly_diagonal`, `TauCeti.KnotTheory.eval₂_ringHomflyUnknot_signed_diagonal`, `TauCeti.MarkovBraid.eval₂_ringReducedHomfly_signed_diagonal`, `TauCeti.MarkovBraid.eval₂_ringHomfly_signed_diagonal`: positive- and signed-diagonal evaluations.
- `TauCeti.MarkovBraid.even_componentCount_iff_of_ringReducedHomfly_eq`, `TauCeti.MarkovBraid.even_componentCount_iff_of_intReducedHomfly_eq`, `TauCeti.MarkovBraid.IsKnot.odd_componentCount_of_intReducedHomfly_eq`: parity recovery of `componentCount` from `ringReducedHomfly` and `intReducedHomfly`.
- `TauCeti.MarkovBraid.IsKnot.homflyZSlice_zero_intReducedHomfly_sub_one_eq`, `MarkovBraid.IsKnot.T_one_sub_T_neg_one_sq_dvd_homflyZSlice_zero_intReducedHomfly_sub_one`, `TauCeti.MarkovBraid.IsKnot.eval₂_one_homflyZSlice_zero_intReducedHomfly`, `TauCeti.MarkovBraid.IsKnot.eval₂_neg_one_homflyZSlice_zero_intReducedHomfly`: Lickorish–Millett constant-$z$ knot congruence, exact quotient formula, and $a = \pm 1$ evaluations.
- `TauCeti.MarkovBraid.jimboTrace_strandIncl`, `TauCeti.KnotTheory.eval₂_ringHomflyUnknot_jimbo`, `TauCeti.MarkovBraid.eval₂_ringHomfly_jimbo`, `TauCeti.MarkovBraid.sum_jimboWeight_mul_eval₂_ringReducedHomfly_jimbo`, `TauCeti.MarkovBraid.eval₂_ringReducedHomfly_jimbo_of_unit`: universal $\mathfrak{sl}_N$ Jimbo specialization over commutative rings.
- `TauCeti.KnotTheory.eval₂_ringHomflyUnknot_jones`, `TauCeti.MarkovBraid.eval₂_ringHomfly_jones`, `TauCeti.MarkovBraid.jonesDelta_mul_eval₂_ringReducedHomfly_jones`, `TauCeti.MarkovBraid.eval₂_ringReducedHomfly_eq_eval₂_jonesPolynomial`, `TauCeti.BraidWord.eval₂_ringReducedHomfly_toBraid`: universal Temperley–Lieb and reduced Jones specializations without invertibility assumptions on $\delta$.
- `TauCeti.MarkovBraid.eval₂_ringReducedHomfly_eq_normalizedBurauAlexander`, `TauCeti.MarkovBraid.eval₂_one_homflyZSlice_intReducedHomfly_of_neg`, `TauCeti.MarkovBraid.conwayPolynomial_eq_sum_homflyZSupport`, `TauCeti.MarkovBraid.coeff_conwayPolynomial_eq_eval₂_one_homflyZSlice`, `TauCeti.MarkovBraid.coeff_conwayPolynomial_zero`: universal Burau–Alexander specialization and exact integral Conway polynomial recovery from `homflyZSlice`.

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Lickorish & Millett 1987](https://doi.org/10.1016/0040-9383(87)90025-5), *A polynomial invariant of oriented links*; [Freyd, Yetter, Hoste et al. 1985](https://doi.org/10.1090/s0273-0979-1985-15361-3), *A new polynomial invariant of knots and links*; [Turaev 1988](https://doi.org/10.1007/bf01393746), *The Yang-Baxter equation and invariants of links*; [Jones 1987](https://doi.org/10.2307/1971403), *Hecke Algebra Representations of Braid Groups and Link Polynomials*


### Two-Strand Torus Links, Amphicheiral Exponent Obstructions, and the Borromean Rings

`PaperLib.KnotTheory.Homfly.TorusLinks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Homfly/TorusLinks.lean) · 94 public theorems · 2 definitions · 981 lines

Amphicheirality obstructions and disjoint-union/unlink laws for extremal HOMFLY-PT $a$-exponents, complete resolution of the two-strand torus braid family `twoStrand m` ($m \in \mathbb{Z}$) across integral, commutative-ring, and arbitrary-characteristic field coefficients (second-order skein recurrence, low-crossing closed forms through $\lvert m \rvert \le 5$, extremal $a$-slice recurrences, unit and minus-one bi-extremal coefficients, exact `homflyMinExp`, `homflyMaxExp`, `homflySpread`, and `braidIndex`, strict chirality for $\lvert m \rvert \ge 2$, and the complete Markov equivalence classification `markovEquiv_twoStrand_iff`), and the integral/ring/field HOMFLY-PT and Conway polynomials, extremal $a$-degrees, and Conway non-splittability of the three-strand Borromean rings `borromeanBraid`.

**Main declarations**

- `MarkovBraid.IsAmphicheiral.homflyMinExp_nonpos`, `MarkovBraid.IsAmphicheiral.homflyMaxExp_nonneg`, `MarkovBraid.homflyMinExp_disjointUnion`, `MarkovBraid.homflyMaxExp_disjointUnion`, `MarkovBraid.homflyMinExp_one`, `MarkovBraid.homflyMaxExp_one`, `MarkovBraid.homflySpread_one`.
- `MarkovBraid.intReducedHomfly_twoStrand_add_two`, `MarkovBraid.coeff_intReducedHomfly_twoStrand_min`, `MarkovBraid.coeff_intReducedHomfly_twoStrand_max`, `MarkovBraid.homflyMinExp_twoStrand`, `MarkovBraid.homflyMaxExp_twoStrand`, `MarkovBraid.homflySpread_twoStrand`, `MarkovBraid.braidIndex_twoStrand`, `MarkovBraid.isAmphicheiral_twoStrand_iff`, `MarkovBraid.markovEquiv_twoStrand_iff`.
- `MarkovBraid.conwayPolynomial_disjointUnion`, `MarkovBraid.not_markovEquiv_disjointUnion_of_conwayPolynomial_ne_zero`, `MarkovBraid.intReducedHomfly_borromeanBraid`, `MarkovBraid.conwayPolynomial_borromeanBraid`, `MarkovBraid.homflyMinExp_borromeanBraid`, `MarkovBraid.homflyMaxExp_borromeanBraid`, `MarkovBraid.homflySpread_borromeanBraid`.

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Franks & Williams 1987](https://doi.org/10.1090/s0002-9947-1987-0896009-2), *Braids and the Jones Polynomial*; [Morton 1986](https://doi.org/10.1017/s0305004100063982), *Seifert circles and knot polynomials*; [Lickorish & Millett 1987](https://doi.org/10.1016/0040-9383(87)90025-5), *A polynomial invariant of oriented links*; [Conway 1970](https://doi.org/10.1016/b978-0-08-012975-4.50034-5), *An enumeration of knots and links, and some of their algebraic properties*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*


