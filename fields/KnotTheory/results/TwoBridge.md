# Two Bridge

Area `PaperLib.KnotTheory.TwoBridge` of DeepMind's PaperLib: 7 modules, 296 public theorems, 96 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CharacterVariety` | 17 | Two-Bridge Irreducible $\mathrm{SL}_2$ Character Varieties via Farey Recursion |
| `DoubleTwist` | 37 | Double-Twist Knot Groups and Riley Polynomials |
| `DoubleTwistParabolic` | 17 | Parabolic Representations and Riley Normal Form for Double-Twist Groups |
| `EvenContinuedFraction` | 34 | Even Continued Fractions, Schubert Duality, and the Crossing-Number Identity |
| `FareyRecursion` | 75 | Farey Recursion, Matrix Continued Fractions, and Universal $\mathrm{SL}_2$ Trace Polynomials |
| `Group` | 67 | Two-Bridge Knot Groups, Riley Palindromic Symmetry, and $\mathrm{SL}_2$ Character Varieties |
| `NormalForm` | 49 | Schubert Normal Form, Mirror Symmetry, Genus, and Crossing Number of Two-Bridge Knots |

### Two-Bridge Irreducible $\mathrm{SL}_2$ Character Varieties via Farey Recursion

`PaperLib.KnotTheory.TwoBridge.CharacterVariety` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TwoBridge/CharacterVariety.lean) · 17 public theorems · 7 definitions · 1,024 lines

Flags: 1 formalization caveat

Upper Christoffel matrix products in $\mathrm{SL}_2(S)$ and their identification with the Euclidean matrix product `Farey.euclidMat`, the four-state Riley–Christoffel automaton linking `Farey.fareyT0Poly` directly to the Riley polynomial `rileyPolyEval`, Chesebro's characterization of the irreducible $\mathrm{SL}_2(F)$ character variety of every two-bridge knot group $G(q, p)$ over an algebraically closed field $F$, the defining two-variable polynomial `twoBridgeIrredPoly q p`, and explicit computations and witnesses for the trefoil $1/3$ and figure-eight $3/5$ knots.

**Main declarations**

- **Upper Christoffel matrix products**: `christoffelStep`, `christoffelPrefix`, `christoffelPrefix_one_left`, `christoffelPrefix_eq_euclidMat`.
- **Farey–Riley polynomial bridge**: `fareyT0Poly_aeval_eq_pm_rileyPolyEval_of_sq`, `fareyT0Poly_aeval_eq_pm_rileyPolyEval`.
- **Two-bridge irreducible character variety (Chesebro's characterization)**: `twoBridgeIrredPoly`, `aeval_twoBridgeIrredPoly`, `mem_twoBridgeIrredCharVariety_iff`, `mem_twoBridgeIrredCharVariety_iff_twoBridgeIrredPoly`.
- **Explicit formulas and witnesses**: `twoBridgeIrredPoly_one_three`, `fareyT0Poly_three_fifths`, `twoBridgeIrredPoly_three_fifths`, `exists_irred_trefoil_charCoords`, `exists_irred_figureEight_charCoords`, `not_mem_twoBridgeIrredCharVariety_two`.

**Literature-linked results**

- *theorem, exact match* — Chesebro's Farey-recursion characterization of the irreducible SL_2(F) character variety of every two-bridge knot group G(q, p) over an algebraically closed field. (4 declarations; Chesebro 2020)
- *theorem, close match* — Explicit defining polynomials of the irreducible SL_2 character varieties of the trefoil (1/3) and figure-eight (3/5) knots. (2 declarations; Riley 1984)

**Sources**: [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Kawauchi 1996](https://doi.org/10.1007/978-3-0348-9227-8), *A Survey of Knot Theory*; [Chesebro 2020](https://doi.org/10.1090/conm/760/15284), *Farey recursion and the character varieties for 2-bridge knots*; [Riley 1984](https://doi.org/10.1093/qmath/35.2.191), *Nonabelian representations of 2-bridge knot groups*


### Double-Twist Knot Groups and Riley Polynomials

`PaperLib.KnotTheory.TwoBridge.DoubleTwist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TwoBridge/DoubleTwist.lean) · 37 public theorems · 11 definitions · 918 lines

General theory of double-twist knot groups $G(J(k, 2n))$ ($k \in \mathbb{N}$, $n \in \mathbb{Z}$) and their $\mathrm{SL}_2$ Riley representations:

1. **Cayley–Hamilton power expansion in $\mathrm{SL}_2(R)$**: integer power formulas $V^l = S_{l-1}(\mathrm{tr}\,V) V - S_{l-2}(\mathrm{tr}\,V) I$ and $V^l = S_l(\mathrm{tr}\,V) I - S_{l-1}(\mathrm{tr}\,V) V^{-1}$ in terms of second-kind Chebyshev polynomials `Polynomial.Chebyshev.S`.
2. **Double-twist knot group presentation**: two-generator Wirtinger presentation $G(J(k, 2n)) = \langle a, b \mid w^n a = b w^n \rangle$, universal property (`mk`, `genA`, `genB`, `rel_eq`, `lift`, `hom_ext`, `map_mk`, `lift_mk`), specialization of the longitude word $w$ for even $k = 2m$ and odd $k = 2m + 1$, and reducibility characterization on generators.
3. **Matrix expansion and Riley polynomial**: explicit $2 \times 2$ matrix formulas for $\rho(w)$ under the Riley assignment $\rho(a) = G(M)$, $\rho(b) = H(M, 2 - y)$, trace polynomial $z = \mathrm{tr}\,\rho(w)$, auxiliary factor $t$, the representation criterion $\rho(w)^n \rho(a) = \rho(b) \rho(w)^n \iff R_{J(k, 2n)}(M + M^{-1}, y) = 0$, and the canonical Riley homomorphism `rileyDoubleTwistRep`.

**Main declarations**

- `KnotTheory.TwoBridge.sl2_zpow_eq_chebyshevS_mul_sub`, `KnotTheory.TwoBridge.sl2_zpow_eq_chebyshevS_sub_inv`.
- `KnotTheory.TwoBridge.doubleTwistWord`, `KnotTheory.TwoBridge.doubleTwistWord_even`, `KnotTheory.TwoBridge.doubleTwistWord_odd`, `KnotTheory.TwoBridge.doubleTwistWord_odd_eq`, `KnotTheory.TwoBridge.doubleTwistRel`, `KnotTheory.TwoBridge.DoubleTwistGroup`, `KnotTheory.TwoBridge.DoubleTwistGroup.instGroup`, `KnotTheory.TwoBridge.DoubleTwistGroup.mk`, `KnotTheory.TwoBridge.DoubleTwistGroup.genA`, `KnotTheory.TwoBridge.DoubleTwistGroup.genB`, `KnotTheory.TwoBridge.DoubleTwistGroup.rel_eq`, `KnotTheory.TwoBridge.DoubleTwistGroup.genA_conjugate_genB`, `KnotTheory.TwoBridge.DoubleTwistGroup.lift`, `KnotTheory.TwoBridge.DoubleTwistGroup.hom_ext`, `KnotTheory.TwoBridge.DoubleTwistGroup.instNontrivial`, `KnotTheory.TwoBridge.doubleTwistRel_ker_iff`, `KnotTheory.TwoBridge.isReducibleSL2Rep_doubleTwistGroup_iff`.
- `KnotTheory.TwoBridge.rileyRep_doubleTwistWord_even`, `KnotTheory.TwoBridge.rileyRep_doubleTwistWord_odd`, `KnotTheory.TwoBridge.rileyTraceZ`, `KnotTheory.TwoBridge.rileyFactorT`, `KnotTheory.TwoBridge.rileyPoly`, `KnotTheory.TwoBridge.trace_rileyRep_doubleTwistWord`, `KnotTheory.TwoBridge.rileyRep_doubleTwistRel_iff`, `KnotTheory.TwoBridge.rileyDoubleTwistRep`.

**Literature-linked results**

- *theorem, close match* — Character variety and Riley polynomial criterion for double-twist knots J(k, 2n). (2 declarations; Macasieb, Petersen & van Luijk 2011)
- *theorem, exact match* — Explicit Chebyshev-polynomial formula R_{J(k, 2n)}(x, y) = t S_{n-1}(z) - S_{n-2}(z) for the nonabelian Riley polynomial of double-twist knots. (4 declarations; Tran 2016)

**Sources**: [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Hoste & Shanahan 2004](https://doi.org/10.1142/s0218216504003081), *A Formula for the A-Polynomial of Twist Knots*; [Macasieb, Petersen & van Luijk 2011](https://doi.org/10.1112/plms/pdr003), *On character varieties of two-bridge knot groups*; [Tran 2016](https://doi.org/10.1142/s0218216516400137), *Nonabelian representations and signatures of double twist knots*; [Riley 1984](https://doi.org/10.1093/qmath/35.2.191), *Nonabelian representations of 2-bridge knot groups*


### Parabolic Representations and Riley Normal Form for Double-Twist Groups

`PaperLib.KnotTheory.TwoBridge.DoubleTwistParabolic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TwoBridge/DoubleTwistParabolic.lean) · 17 public theorems · 3 definitions · 754 lines

Conjugation of irreducible trace-equal $\mathrm{SL}_2(F)$ pairs to Riley normal form, commutativity of reducible parabolic representations of $G(J(k, 2n))$, conjugation of non-abelian parabolic representations to parabolic Riley pairs, integral polynomial model $P_{k, n}(Y) \in \mathbb{Z}[Y]$, root integrality and existence, and trefoil non-injectivity.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_conj_riley_of_trace_eq`, `commute_of_isReducibleSL2Rep_parabolic`, `exists_conj_riley_of_parabolic_irred`, `exists_conj_riley_of_parabolic_nonabelian`, `rileyTraceZInt`, `rileyFactorTInt`, `rileyPolyInt`, `eval_map_rileyPolyInt`, `rileyPolyInt_natDegree_pos_and_leadingCoeff`, `isIntegral_of_parabolic_rileyPoly_eq_zero`, `exists_parabolic_rileyRoot`, `exists_parabolic_rileyRoot_ne_two`, `rileyPoly_two_one_parabolic_iff`, `not_exists_injective_parabolic_sl2_trefoil`, `genA_one_one_eq_genB`

**Literature-linked results**

- *theorem, close match* — Riley normal form for nonabelian parabolic SL_2 representations, monicity up to sign of the integral parabolic Riley polynomial, algebraic integrality and existence of parabolic roots, and non-injectivity for the trefoil. (7 declarations; Riley 1972)
- *theorem, exact match* — Conjugation of any irreducible trace-equal pair in SL_2(F) over an algebraically closed field to Riley normal form (G(m), H(m, u)). (1 declaration; Riley 1984)

**Sources**: [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Riley 1972](https://doi.org/10.1112/plms/s3-24.2.217), *Parabolic Representations of Knot Groups, I*; [Riley 1984](https://doi.org/10.1093/qmath/35.2.191), *Nonabelian representations of 2-bridge knot groups*; [Tran 2016](https://doi.org/10.1142/s0218216516400137), *Nonabelian representations and signatures of double twist knots*


### Even Continued Fractions, Schubert Duality, and the Crossing-Number Identity

`PaperLib.KnotTheory.TwoBridge.EvenContinuedFraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TwoBridge/EvenContinuedFraction.lean) · 34 public theorems · 6 definitions · 965 lines

Flags: 2 formalization caveats

Rational continued fractions with nonzero even partial quotients $[2a_1, \dots, 2a_n] = \frac{1}{2a_1 + \frac{1}{\ddots + \frac{1}{2a_n}}}$, their bijection between even-length nonzero integer lists and reduced rationals $r \in (-1, 1)$ with odd denominator and even numerator, Schubert reversal-negation duality via matrix transposition of `KnotTheory.Farey.cfProd`, sign changes, the positive continued-fraction partial-quotient sum `posCFSum`, and the crossing-number identity relating `posCFSum` to $\sum_i 2|a_i|$ minus the number of sign changes. All proofs use only standard Lean axioms.

**Main declarations**

- `EvenCFList`, `evenCFVal`, `evenCFVal_nil`, `evenCFVal_cons`, `cfSlope_map_two_mul`
- `evenCFVal_abs_lt_one`, `evenCFVal_ne_zero`, `evenCFVal_pos_iff`, `evenCFVal_neg_iff`, `evenCFVal_map_neg`
- `evenCFVal_parity_of_even`, `evenCFVal_parity_of_odd`, `evenCFVal_injective`, `exists_evenCFVal_eq`, `evenCFEquiv`, `evenCFEquiv_apply`, `evenCFVal_evenCFEquiv_symm`
- `cfProd_reverse`, `evenCFVal_neg_reverse_den`, `evenCFVal_neg_reverse_mul_mod`
- `signChanges`, `signChanges_map_neg`, `signChanges_reverse`, `signChanges_le_length_sub_one`, `signChanges_le_sum_two_mul_natAbs`
- `posCFSum`, `posCFSum_zero_left`, `posCFSum_step`, `posCFSum_sub_eq`, `posCFSum_evenCFVal`
- Concrete witnesses `evenCFVal_one_neg_one`, `signChanges_one_neg_one`, `posCFSum_two_three`, `evenCFVal_one_one`, `signChanges_one_one`, `posCFSum_two_five`

**Literature-linked results**

- *theorem, close match* — Even continued-fraction bijection for odd-denominator, even-numerator rationals in (-1, 1) and Schubert reversal-negation duality (multiplicative inverse numerators modulo denominator). (3 declarations; Schubert 1956)
- *theorem, close match* — Existence and uniqueness of even continued-fraction expansions and conversion identity relating the positive continued-fraction sum to ∑ 2|a_i| minus sign changes. (5 declarations; Kauffman & Lambropoulou 2004)

**Sources**: [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Kawauchi 1996](https://doi.org/10.1007/978-3-0348-9227-8), *A Survey of Knot Theory*; [Schubert 1956](https://doi.org/10.1007/bf01473875), *Knoten mit zwei Brücken*; [Kauffman & Lambropoulou 2004](https://doi.org/10.1016/j.aam.2003.06.002), *On the classification of rational tangles*


### Farey Recursion, Matrix Continued Fractions, and Universal $\mathrm{SL}_2$ Trace Polynomials

`PaperLib.KnotTheory.TwoBridge.FareyRecursion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TwoBridge/FareyRecursion.lean) · 75 public theorems · 22 definitions · 1,103 lines

Farey pairs and integer Farey sums on $\mathbb{P}^1(\mathbb{Q})$ (`WithTop ℚ`), matrix continued fractions with Farey truncation identities, the Euclidean Christoffel matrix product in $\mathrm{SL}_2(S)$, $\mathrm{SL}_2$ trace functions satisfying the Farey recursion, existence and uniqueness of Farey-recursive functions over any commutative ring, and the parity factorization $T_\alpha(w, z) = \mathrm{factor}(\alpha) \cdot T^0_\alpha(w^2, z^2)$ over $\mathbb{Z}[w, z]$.

**Main declarations**

- `fareyDet`, `IsFareyPair`, `fareySumZ`, `isFareyPair_iff_abs_fareyDet`, `isFareyPair_fareySumZ_right`, `cfMat`, `cfProd`, `cfRawVec`, `cfRawNum`, `cfRawDen`, `cfSlope`, `cfSign`, `det_cfProd`, `gcd_cfRawNum_cfRawDen`, `isFareyPair_cfSlope_append_singleton`, `cfSlope_append_two`, `cfSlope_singleton_eq_fareySumZ`
- `euclidMat`, `euclidMat_add_of_det_one`, `euclidMat_one_right`, `euclidMat_one_left`, `trace_mul_sq`, `sl2FareyTrace`, `IsFareyRecursive`, `isFareyRecursive_sl2FareyTrace`, `IsFareyRecursive.fareySumZ_add_two`, `IsFareyRecursive.fareySumZ_sub_two`, `IsFareyRecursive.eq_of_values`, `fareyEval`, `isFareyRecursive_fareyEval`, `map_fareyEval`
- `fareyT`, `fareyFactor`, `fareyT0Poly`, `fareyT0`, `exists_fareyT0Poly`, `fareyT_eq_fareyFactor_mul_fareyT0`, `fareyT0_mem_adjoin_sq`, `aeval_fareyT_eq_fareyEval`

**Sources**: [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Chesebro 2020](https://doi.org/10.1090/conm/760/15284), *Farey recursion and the character varieties for 2-bridge knots*; [Conway 1970](https://doi.org/10.1016/b978-0-08-012975-4.50034-5), *An enumeration of knots and links, and some of their algebraic properties*


### Two-Bridge Knot Groups, Riley Palindromic Symmetry, and $\mathrm{SL}_2$ Character Varieties

`PaperLib.KnotTheory.TwoBridge.Group` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TwoBridge/Group.lean) · 67 public theorems · 19 definitions · 1,035 lines

Flags: 2 formalization caveats

Schubert two-bridge knot group presentation $G(q, p) = \langle a, b \mid w a = b w \rangle$ with Schubert exponents $\varepsilon_i = (-1)^{\lfloor i q / p \rfloor}$, palindromic symmetry $\varepsilon_{p - i} = \varepsilon_i$, Riley's involution matrix $J(u)$ and palindromic matrix relation $J(u) W^{-1} = W J(u)$, the Riley polynomial criterion $W G(m) = H(m, u) W \iff \phi_{q,p}(m, u) = 0$ and trace hook $\mathrm{tr}(J(u) W G(m)) = -u \, \phi_{q,p}(m, u)$, $\mathrm{SL}_2(F)$ character coordinates $(x, y) = (\chi_\rho(a), \chi_\rho(a b^{-1}))$, conjugation of irreducible representations to Riley normal form over algebraically closed fields, reducible locus characterization $y = 2$, and the complete and irreducible character varieties of the trefoil group $G(1, 3)$.

**Main declarations**

- **Two-bridge group**: `TwoBridgeGroup`, `schubertExp`, `schubertLetter`, `schubertWord`, `schubertWordRev`, `schubertRel`, `mk`, `genA`, `genB`, `meridian`, `schubertEpsilon`, `longitude`, `rel_eq`, `lift`, `hom_ext`, `genA_conjugate_genB`, `trefoil_braid_rel`, `instNontrivial`.
- **Palindromic Riley symmetry**: `schubertExp_symm`, `rileyPolyEval`, `J`, `J_mul_rileyG_inv`, `J_mul_rileyH_inv`, `J_mul_rileyG`, `J_mul_rileyH`, `J_mul_schubertWord_inv`, `schubertWord_entry_10`, `riley_rel_iff`, `trace_J_mul_schubertWord_mul_rileyG`, `rileyPolyEval_one_three`, `rileyRep`.
- **$\mathrm{SL}_2$ character varieties**: `sl2Char`, `twoBridgeCharCoords`, `twoBridgeCharCoords_conj`, `twoBridgeCharCoords_riley`, `isReducibleSL2Rep_twoBridgeGroup_iff`, `twoBridgeCharCoords_of_isReducible`, `exists_conj_riley_of_not_isReducible`, `mem_trefoilCharVariety_iff`, `mem_trefoilIrredCharVariety_iff`, `isReducibleSL2Rep_trivialRep`, `trefoilParabolicRep`, `not_isReducibleSL2Rep_trefoilParabolicRep`.

**Literature-linked results**

- *theorem, exact match* — Riley's involution symmetry J(u) W⁻¹ = W J(u), the Riley polynomial representation criterion φ_{q,p}(m, u) = 0, conjugation of irreducible representations to Riley normal form, and the trefoil character variety. (7 declarations; Riley 1984)

**Sources**: [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Schubert 1956](https://doi.org/10.1007/bf01473875), *Knoten mit zwei Brücken*; [Riley 1984](https://doi.org/10.1093/qmath/35.2.191), *Nonabelian representations of 2-bridge knot groups*; [Culler & Shalen 1983](https://doi.org/10.2307/2006973), *Varieties of Group Representations and Splittings of 3-Manifolds*


### Schubert Normal Form, Mirror Symmetry, Genus, and Crossing Number of Two-Bridge Knots

`PaperLib.KnotTheory.TwoBridge.NormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/TwoBridge/NormalForm.lean) · 49 public theorems · 28 definitions · 1,102 lines

Formalizes Schubert's classification of oriented two-bridge knots as the quotient `TwoBridgeKnot` of odd-denominator rationals `OddDenRat` by the equivalence relation `SchubertEquiv`, its bijection with even-length nonzero integer lists modulo reversal-negation, mirror image and amphicheirality (`TwoBridgeKnotUpToMirror`), canonical Seifert genus and crossing number derived from even continued fractions and `posCFSum`, finiteness of fixed crossing-number slices, and concrete knot witnesses (unknot, trefoil, figure-eight). All proofs use only standard Lean axioms.

**Main declarations**

- `EvenCFList.neg`, `EvenCFList.reverse`, `EvenCFList.negReverse`
- `OddDenRat`, `SchubertEquiv`, `schubertEquiv_def`, `schubertEquiv_iff`, `schubertSetoid`
- `TwoBridgeKnot`, `TwoBridgeKnot.mk`, `TwoBridgeKnot.ofRat`, `TwoBridgeKnot.mk_eq_iff`, `existsUnique_canonicalEvenRep`, `TwoBridgeKnot.ofEvenCF`, `TwoBridgeKnot.ofEvenCF_surjective`, `TwoBridgeKnot.ofEvenCF_eq_iff`
- `TwoBridgeKnot.mirror`, `TwoBridgeKnot.mirror_mk`, `TwoBridgeKnot.mirror_mirror`, `TwoBridgeKnot.mirror_ofEvenCF`, `TwoBridgeKnot.mirror_ofEvenCF_reverse`, `TwoBridgeKnot.IsAmphicheiral`, `TwoBridgeKnot.isAmphicheiral_def`, `TwoBridgeKnot.isAmphicheiral_iff`, `TwoBridgeKnot.isAmphicheiral_ofEvenCF_iff`
- `TwoBridgeKnot.MirrorEquiv`, `TwoBridgeKnot.mirrorEquiv_def`, `TwoBridgeKnot.mirrorEquiv_iff`, `TwoBridgeKnot.mirrorSetoid`, `TwoBridgeKnotUpToMirror`, `TwoBridgeKnotUpToMirror.mk`, `TwoBridgeKnotUpToMirror.mk_surjective`, `TwoBridgeKnotUpToMirror.mk_eq_iff`, `TwoBridgeKnotUpToMirror.ofEvenCF`, `TwoBridgeKnotUpToMirror.ofEvenCF_surjective`, `TwoBridgeKnotUpToMirror.ofEvenCF_eq_iff`
- `TwoBridgeKnot.genus`, `TwoBridgeKnot.genus_ofEvenCF`, `TwoBridgeKnot.genus_mirror`, `TwoBridgeKnot.crossingNumber`, `TwoBridgeKnot.crossingNumber_ofEvenCF`, `TwoBridgeKnot.crossingNumber_mirror`, `TwoBridgeKnot.unknot`, `TwoBridgeKnot.crossingNumber_eq_zero_iff`, `TwoBridgeKnot.three_le_crossingNumber_of_ne_unknot`, `TwoBridgeKnot.two_mul_genus_add_one_le_crossingNumber`, `TwoBridgeKnot.not_isAmphicheiral_of_odd_crossingNumber`
- `TwoBridgeKnotUpToMirror.genus`, `TwoBridgeKnotUpToMirror.crossingNumber`, `TwoBridgeKnotUpToMirror.genus_mk`, `TwoBridgeKnotUpToMirror.crossingNumber_mk`, `TwoBridgeKnotUpToMirror.genus_ofEvenCF`, `TwoBridgeKnotUpToMirror.crossingNumber_ofEvenCF`
- `TwoBridgeKnot.finite_crossingNumber`, `TwoBridgeKnotUpToMirror.finite_crossingNumber`
- `TwoBridgeKnot.trefoil`, `TwoBridgeKnot.figureEight`, `TwoBridgeKnot.genus_unknot`, `TwoBridgeKnot.crossingNumber_unknot`, `TwoBridgeKnot.isAmphicheiral_unknot`, `TwoBridgeKnot.genus_trefoil`, `TwoBridgeKnot.crossingNumber_trefoil`, `TwoBridgeKnot.not_isAmphicheiral_trefoil`, `TwoBridgeKnot.genus_figureEight`, `TwoBridgeKnot.crossingNumber_figureEight`, `TwoBridgeKnot.isAmphicheiral_figureEight`

**Literature-linked results**

- *theorem, exact match* — Schubert's normal-form classification of two-bridge knots up to oriented isotopy and mirror image, and the palindromic continued-fraction criterion for amphicheirality. (5 declarations; Schubert 1956)
- *theorem, close match* — Crossing number of alternating two-bridge knots given by the positive continued-fraction partial-quotient sum and finiteness of fixed crossing-number slices. (3 declarations; Murasugi 1987)
- *theorem, close match* — Seifert genus formula g(K) = m from an even continued fraction of length 2m and the bound 2g(K) + 1 ≤ c(K) for nontrivial two-bridge knots. (3 declarations; Burde & Zieschang 2003)

**Sources**: [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Kawauchi 1996](https://doi.org/10.1007/978-3-0348-9227-8), *A Survey of Knot Theory*; [Schubert 1956](https://doi.org/10.1007/bf01473875), *Knoten mit zwei Brücken*; [Murasugi 1987](https://doi.org/10.1016/0040-9383(87)90058-9), *Jones polynomials and classical conjectures in knot theory*


