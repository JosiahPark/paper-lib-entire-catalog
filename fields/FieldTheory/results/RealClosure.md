# Real Closure

Area `PaperLib.FieldTheory.RealClosure` of DeepMind's PaperLib: 8 modules, 389 public theorems, 68 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BudanFourier` | 74 | Budan–Fourier Theorem and Descartes' Rule of Signs Parity |
| `HermiteTraceForm` | 68 | Sylvester–Hermite Trace Signatures and Becker–Serre Order Extensions |
| `OrderConvexValuation/Basic` | 45 | Order-Convex Subrings, Valuation Subrings, Residue Orderings, and Archimedean Hulls |
| `OrderConvexValuation/StandardPart` | 35 | Standard Part Homomorphism on the Archimedean Valuation Subring |
| `PuiseuxHahnSeries` | 47 | Real Puiseux Series, Hahn Valuation Henselianity, and Real Hahn Series Fields |
| `SemialgebraicProjection` | 28 | Abstract Tarski–Seidenberg Theorem, Quantifier Elimination, Model Completeness, and O-Minimality |
| `SylvesterIsolation` | 61 | Sylvester's Theorem, Thomas's Multiplicity Counting, and Dyadic Real Root Isolation |
| `ZeroDimTrace` | 31 | Multivariate Hermite Trace Forms: Rank, Signature, and Separating Certificates |

### Budan–Fourier Theorem and Descartes' Rule of Signs Parity

`PaperLib.FieldTheory.RealClosure.BudanFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RealClosure/BudanFourier.lean) · 74 public theorems · 7 definitions · 1,344 lines

This module formalizes the Budan–Fourier root-counting bound and parity theorem over arbitrary ordered real closed fields, together with the full parity strengthening of Descartes' Rule of Signs:

1. **Extended endpoints (`Polynomial.extOf`, `Polynomial.evalAtExt`, `Polynomial.signVariationsAtExt`, `Polynomial.erealEquivWithBotWithTop`)**: embeds any ordered ring `R` into `WithBot (WithTop R)` (representing `[-∞, +∞]`), evaluates polynomial signs and list sign variations uniformly at `⊥`, `⊤`, and finite points `extOf x`, and provides the order isomorphism `EReal ≃o WithBot (WithTop ℝ)`.
2. **Fourier derivative sequence (`Polynomial.derivList`)**: defines `derivList f = [f, f', ..., f^{(deg f)}]` and computes its sign variations at `+∞` (`0`), `-∞` (`f.natDegree`), and `0` (`f.signVariations`).
3. **Budan–Fourier theorem (`Polynomial.budan_fourier`, `Polynomial.budan_fourier_Ioc`, `Polynomial.budan_fourier_ereal`)**: proves that for a nonzero polynomial `f` over an ordered real closed field `R`, at every point `c : R` the right-hand variations of `derivList f` coincide with its variations at `c`, while the left-hand variations exceed the variations at `c` by at least `f.rootMultiplicity c` with even excess; telescoping across roots via `Finset.sum_jumps` yields `countRootsIoc f a b ≤ V(a) - V(b)` and `Even (V(a) - V(b) - countRootsIoc f a b)` for all `a < b` in `WithBot (WithTop R)`.
4. **Descartes' Rule of Signs parity (`Polynomial.even_signVariations_sub_countP_pos`, `Polynomial.descartes_rule_of_signs`, `Polynomial.descartes_rule_of_signs_neg`)**: specializes Budan–Fourier to `(0, +∞)` to prove both `P.roots.countP (0 < ·) ≤ P.signVariations` and `Even (P.signVariations - P.roots.countP (0 < ·))` for every `P : R[X]` over an ordered real closed field, with negative-root analogue and explicit sharpness witnesses on `ℝ` and `ℚ`.

**Main declarations**

- `Polynomial.extOf`, `Polynomial.evalAtExt`, `Polynomial.signVariationsAtExt`
- `Polynomial.erealEquivWithBotWithTop`
- `Polynomial.derivList`
- `Polynomial.signVariationsAtExt_derivList_top`, `Polynomial.signVariationsAtExt_derivList_bot`, `Polynomial.signVariationsAtExt_derivList_zero`
- `Polynomial.signVariationsRight_derivList`, `Polynomial.signVariationsAt_derivList_add_rootMultiplicity_le_left`, `Polynomial.even_signVariationsLeft_derivList_sub`
- `Polynomial.countRootsIoc`
- `Polynomial.budan_fourier`, `Polynomial.budan_fourier_le`, `Polynomial.even_budan_fourier_sub`
- `Polynomial.budan_fourier_Ioc`, `Polynomial.budan_fourier_Ioc_le`, `Polynomial.even_budan_fourier_Ioc_sub`, `Polynomial.budan_fourier_ereal`
- `Polynomial.even_signVariations_sub_countP_pos`, `Polynomial.descartes_rule_of_signs`, `Polynomial.descartes_rule_of_signs_neg`
- `Polynomial.budan_fourier_quadratic_witness`, `Polynomial.budan_fourier_sharp_quadratic_witness`, `Polynomial.descartes_sharp_decic_witness`, `Polynomial.budan_fourier_decic_Ioc_witness`, `Polynomial.descartes_parity_fails_rat_witness`

**Literature-linked results**

- *theorem, exact match* — For any nonzero polynomial f over an ordered real closed field R and a &lt; b in [-∞, +∞], the number of roots of f in (a, b] counted with multiplicity is at most V(a) - V(b) and differs from V(a) - V(b) by an even nonnegative integer. (11 declarations; Basu, Pollack & Roy 2006)

**Sources**: [Basu, Pollack & Roy 2006](https://doi.org/10.1007/3-540-33099-2), *Algorithms in Real Algebraic Geometry*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*


### Sylvester–Hermite Trace Signatures and Becker–Serre Order Extensions

`PaperLib.FieldTheory.RealClosure.HermiteTraceForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RealClosure/HermiteTraceForm.lean) · 68 public theorems · 9 definitions · 961 lines

Weighted trace pairings over strictly ordered fields and real closures: the Sylvester–Hermite root-counting signature theorem on polynomial quotients and the Becker–Serre theorem on extending orderings of finite field extensions.

**Main declarations**

- `Algebra.weightedTraceBilin`, `Algebra.weightedTraceQuadForm`, `Algebra.traceQuadForm`, `Polynomial.hermiteQuadForm`, `Polynomial.hermiteMatrix`
- `RealSpectrum.extendingOrderings`, `RealSpectrum.algHomEquivExtendingOrderings`, `RealSpectrum.exists_extending_linearOrder_iff_nonempty_algHom`, `Algebra.weightedTraceQuadFormProdIsometryEquiv`, `Algebra.trace_adjoinRoot_pow_mk`, `Polynomial.signature_hermiteQuadForm_pow`, `QuadraticForm.signature_baseChange_of_strictMono`, `Algebra.weightedTraceQuadForm_baseChange`, `Algebra.signature_weightedTraceQuadForm_self`, `Algebra.signature_weightedTraceQuadForm_quadraticAlgebra_neg_one`
- `Polynomial.signature_hermiteQuadForm_eq_signature_hermiteMatrix`, `Polynomial.signature_hermiteQuadForm_eq_tarskiQuery`, `Polynomial.signature_hermiteQuadForm_one_eq_card_roots`, `Polynomial.posDef_traceQuadForm_adjoinRoot_iff`, `Algebra.nondegenerate_traceQuadForm`, `Algebra.signature_traceQuadForm_eq_card_algHom`, `Algebra.signature_traceQuadForm_eq_card_extendingOrderings`
- `RealSpectrum.card_extendingOrderings_le_finrank`, `RealSpectrum.even_finrank_sub_card_extendingOrderings`, `RealSpectrum.card_extendingOrderings_modEq_finrank`, `RealSpectrum.odd_card_extendingOrderings_of_odd_finrank`, `RealSpectrum.card_extendingOrderings_eq_finrank_iff_posDef`, `Polynomial.rat_adjoinRoot_X_sq_sub_two_witness`, `Polynomial.rat_adjoinRoot_X_sq_add_one_witness`, `Polynomial.rat_adjoinRoot_X_cube_sub_two_witness`

**Literature-linked results**

- *theorem, exact match* — Signature of the weighted Hermite quadratic form / matrix equals the Tarski query TaQ(g, p) in a real closure, specializing at g = 1 to the number of distinct real roots of p. (9 declarations; Basu, Pollack & Roy 2006)
- *theorem, exact match* — Collected Papers (2003) reprint of Serre's 1949 note (see also Becker–Wörmann, 1994): for a finite extension L/K of an ordered field, the number of extensions of the ordering of K to L equals the signature of the trace quadratic form Tr_{L/K}(x^2). (9 declarations; Serre 2003)
- *theorem, broader than source* — General trace-signature theorem equating the signature of the trace form with the count of real-closed embeddings / extending orderings. (2 declarations; Becker & Wörmann 1994)

**Sources**: [Basu, Pollack & Roy 2006](https://doi.org/10.1007/3-540-33099-2), *Algorithms in Real Algebraic Geometry*; [Lam 1984](https://doi.org/10.1216/rmj-1984-14-4-767), *An introduction to real algebra*; [Prestel 1984](https://doi.org/10.1007/bfb0101548), *Lectures on Formally Real Fields*; [Serre 2003](https://doi.org/10.1007/978-3-642-39816-2_1), *Extensions de corps ordonnés*; [Becker & Wörmann 1994](https://doi.org/10.1090/conm/155/01385), *On the trace formula for quadratic forms*


### Order-Convex Subrings, Valuation Subrings, Residue Orderings, and Archimedean Hulls

`PaperLib.FieldTheory.RealClosure.OrderConvexValuation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RealClosure/OrderConvexValuation/Basic.lean) · 45 public theorems · 8 definitions · 559 lines

This module develops the foundational theory of order-convex subrings and order-convex valuation subrings of ordered fields:

1. **Field orders from points of the real spectrum** (`PaperLib.RealSpectrum`): canonical strict linear order `PaperLib.RealSpectrum.linearOrder` (`isStrictOrderedRing`, `ofLinearOrder_linearOrder`) and multiplicative sign homomorphism `PaperLib.RealSpectrum.signHom : Fˣ →* ℤˣ`.
2. **Order-convex subrings and valuation subrings** (`Subring.IsOrderConvex`, `ValuationSubring.IsOrderConvex`): absolute-value characterization (`Subring.isOrderConvex_iff_mem_of_abs_le`), valuation dichotomy (`mem_or_inv_mem`, `toValuationSubring`), and the Archimedean valuation subring `ValuationSubring.archimedean` together with its infinitesimal maximal-ideal criterion (`mem_maximalIdeal_archimedean_iff`).
3. **Six-way `TFAE` characterization, residue ordering, and total order**: `ValuationSubring.isOrderConvex_tfae` and its five `iff` projections, unit-interval criterion `isOrderConvex_iff_Icc_zero_one_subset`, induced residue point `hV.residueRealSpectrum` and unique compatible residue linear order `hV.residueLinearOrder` (`residueLinearOrder_unique`), total inclusion ordering `isOrderConvex_total`, and minimality / Archimedean properties of `ValuationSubring.archimedean F` (`archimedean_le`, `isOrderConvex_archimedean`, `archimedean_residueField`, `archimedean_eq_top_iff`).

**Main declarations**

- `PaperLib.RealSpectrum.linearOrder`, `PaperLib.RealSpectrum.linearOrder_def`, `PaperLib.RealSpectrum.linearOrder_le_iff`, `PaperLib.RealSpectrum.linearOrder_nonneg_iff`, `PaperLib.RealSpectrum.linearOrder_pos_iff`, `PaperLib.RealSpectrum.isStrictOrderedRing`, `PaperLib.RealSpectrum.ofLinearOrder_linearOrder`, `PaperLib.RealSpectrum.signHom`, `PaperLib.RealSpectrum.signHom_def`, `PaperLib.RealSpectrum.signHom_eq_one_iff`
- `Subring.IsOrderConvex`, `Subring.isOrderConvex_iff_mem_of_abs_le`, `Subring.IsOrderConvex.mem_or_inv_mem`, `Subring.IsOrderConvex.toValuationSubring`, `Subring.IsOrderConvex.isOrderConvex_toValuationSubring`
- `ValuationSubring.IsOrderConvex`, `ValuationSubring.archimedean`, `ValuationSubring.mem_maximalIdeal_archimedean_iff`, `ValuationSubring.isOrderConvex_tfae`, `ValuationSubring.isOrderConvex_iff_Icc_zero_one_subset`, `ValuationSubring.IsOrderConvex.residueRealSpectrum`, `ValuationSubring.IsOrderConvex.residueLinearOrder`, `ValuationSubring.IsOrderConvex.residueLinearOrder_unique`, `ValuationSubring.archimedean_le`, `ValuationSubring.isOrderConvex_total`, `ValuationSubring.isOrderConvex_archimedean`, `ValuationSubring.archimedean_residueField`, `ValuationSubring.archimedean_eq_top_iff`

**Literature-linked results**

- *theorem, exact match* — Six-way equivalence characterizing order-convexity of a valuation subring, uniqueness of the residue linear order, total inclusion ordering of convex valuation rings, and minimality/Archimedean residue property of O_arch(F). (12 declarations; Engler & Prestel 2005)

**Sources**: [Engler & Prestel 2005](https://doi.org/10.1007/3-540-30035-x), *Valued Fields*; [Lam 1983](https://doi.org/10.1090/cbms/052), *Orderings, Valuations and Quadratic Forms*; [Prestel 1984](https://doi.org/10.1007/bfb0101548), *Lectures on Formally Real Fields*


### Standard Part Homomorphism on the Archimedean Valuation Subring

`PaperLib.FieldTheory.RealClosure.OrderConvexValuation.StandardPart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RealClosure/OrderConvexValuation/StandardPart.lean) · 35 public theorems · 2 definitions · 568 lines

For any strictly ordered field `F`, its Archimedean (finite-element) valuation subring `ValuationSubring.archimedean F` is order-convex (`isOrderConvex_archimedean F`) and its induced ordered residue field `IsLocalRing.ResidueField (archimedean F)` is an Archimedean strictly ordered field (`archimedean_residueField F`). Composing the canonical residue homomorphism with the unique order-preserving Dedekind-cut embedding into `ℝ` produces the canonical *standard part homomorphism* `ValuationSubring.standardPartHom F : archimedean F →+*o ℝ`, completely free of junk values on infinite elements or transparency overrides.

**Main declarations**

- `ValuationSubring.standardPartHom`, `ValuationSubring.standardPartHom_def`
- `ValuationSubring.instSubsingletonOrderRingHomArchimedeanReal`, `ValuationSubring.instUniqueOrderRingHomArchimedeanReal`
- `ValuationSubring.ratCast_mem_archimedean`, `ValuationSubring.instRatCastArchimedean`, `ValuationSubring.standardPartHom_natCast`, `ValuationSubring.standardPartHom_intCast`, `ValuationSubring.standardPartHom_ratCast`, `ValuationSubring.standardPartHom_abs`, `ValuationSubring.standardPartHom_real`
- `ValuationSubring.standardPartHom_eq_zero_iff_mem_maximalIdeal`, `ValuationSubring.standardPartHom_eq_zero_iff`, `ValuationSubring.lt_of_standardPartHom_lt`, `ValuationSubring.coe_lt_of_standardPartHom_lt`, `ValuationSubring.isUnit_of_standardPartHom_ne_zero`, `ValuationSubring.inv_mem_archimedean_of_standardPartHom_ne_zero`, `ValuationSubring.standardPartHom_inv`
- `ValuationSubring.mem_archimedean_map`, `ValuationSubring.mem_archimedean_map_iff`, `ValuationSubring.standardPartHom_map`
- `ValuationSubring.nonempty_ratCast_le`, `ValuationSubring.bddAbove_ratCast_le`, `ValuationSubring.standardPartHom_eq_sSup_rat`, `ValuationSubring.nonempty_le_ratCast`, `ValuationSubring.bddBelow_le_ratCast`, `ValuationSubring.standardPartHom_eq_sInf_rat`
- `ValuationSubring.infinitesimal_sub_standardPartHom_of_orderRingHom`, `ValuationSubring.existsUnique_infinitesimal_sub_of_orderRingHom`
- `ValuationSubring.tendsto_standardPartHom`, `ValuationSubring.eventually_standardPartHom_eq_of_not_archimedean`, `ValuationSubring.hyperreal_epsilon_mem_archimedean`, `ValuationSubring.standardPartHom_hyperreal_epsilon`, `ValuationSubring.exists_tendsto_hyperreal_eventually_standardPartHom_eq`, `ValuationSubring.exists_tendsto_real_not_eventually_standardPartHom_eq`

**Literature-linked results**

- *theorem, exact match* — Characterization of the infinitesimal kernel m_{O_arch(F)}, rational Dedekind-cut supremum/infimum formulas, unique real approximation modulo infinitesimals, and hyperreal witnesses. (10 declarations; Goldblatt 1998)

**Sources**: [Goldblatt 1998](https://doi.org/10.1007/978-1-4612-0615-6), *Lectures on the Hyperreals*; [Robinson 1961](https://doi.org/10.1016/s1385-7258(61)50044-3), *Non-standard analysis*; [Engler & Prestel 2005](https://doi.org/10.1007/3-540-30035-x), *Valued Fields*


### Real Puiseux Series, Hahn Valuation Henselianity, and Real Hahn Series Fields

`PaperLib.FieldTheory.RealClosure.PuiseuxHahnSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RealClosure/PuiseuxHahnSeries.lean) · 47 public theorems · 6 definitions · 753 lines

Real Puiseux series fields, Henselianity of Hahn valuation rings, and the Mac Lane–Krull–Ribemboim theorem on real closed Hahn series fields over a real closed field `R`, a strictly ordered field `K`, and a linearly ordered abelian group `Γ`.

**Main declarations**

- `Lex.instAlgebraLeft`, `Lex.instAlgebraRight`, `Lex.instIsRealClosed`, `Lex.isAlgebraic_left_iff`
- `TauCeti.puiseuxField.mapRingHom`, `TauCeti.puiseuxField.quadraticAlgebraEquiv`, `TauCeti.puiseuxField.instIsRealClosed`, `TauCeti.puiseuxField.instLinearOrder`, `TauCeti.puiseuxField.instIsStrictOrderedRing`, `TauCeti.puiseuxField.isRealClosed_le_iff_toLex_le`
- `TauCeti.puiseuxField.instIsRealClosureLexLaurentSeries`, `TauCeti.puiseuxField.instIsRealClosureAlgebraicClosureLaurentSeries`, `TauCeti.puiseuxField.isRealClosure_lex_laurentSeries_iff`
- `HahnSeries.valuationSubring`, `HahnSeries.constantCoeffHom`, `HahnSeries.residueFieldEquiv`, `HahnSeries.instHenselianLocalRing`, `HahnSeries.valueGroup_rootable_iff_divisible`, `HahnSeries.isAlgClosed_of_divisible`, `HahnSeries.isRealClosed_iff_divisible`, `HahnSeries.isOrderConvex_valuationSubring_lex`, `HahnSeries.archimedean_lex_iff`, `HahnSeries.archimedeanSet_eq_valuationSubring_iff`, `TauCeti.puiseuxField_proper_isRealClosed_hahnSeries`, `LaurentSeries.isSemireal_and_not_isRealClosed_real`

**Literature-linked results**

- *theorem, exact match* — Proves that R⟨⟨X⟩⟩ is real closed (with R⟨⟨X⟩⟩(√-1) ≃ R(√-1)⟨⟨X⟩⟩ algebraically closed) and forms a real closure of the lexicographically ordered Laurent series field K((X)). (7 declarations; Basu, Pollack & Roy 2006)
- *theorem, close match* — Canonical valuation ring {f ∈ K⟦Γ⟧ | supp(f) ≥ 0}, residue field identification with K, Henselianity of Hahn valuation rings, and order-convexity for the lexicographic order. (5 declarations; Krull 1932)
- *theorem, exact match* — Mac Lane's theorem: K⟦Γ⟧ is algebraically closed when K is algebraically closed (char 0) and Γ is divisible. (2 declarations; Mac Lane 1939)
- *theorem, exact match* — Mac Lane–Krull–Ribenboim theorem: for a real closed field R and linearly ordered abelian group Γ, R⟦Γ⟧ is real closed iff Γ is divisible, together with the strict inclusion R⟨⟨X⟩⟩ ⊊ R⟦Q⟧. (6 declarations; Ribenboim 1992)

**Sources**: [Engler & Prestel 2005](https://doi.org/10.1007/3-540-30035-x), *Valued Fields*; [Basu, Pollack & Roy 2006](https://doi.org/10.1007/3-540-33099-2), *Algorithms in Real Algebraic Geometry*; [Krull 1932](https://doi.org/10.1515/crll.1932.167.160), *Allgemeine Bewertungstheorie.*; [Mac Lane 1939](https://doi.org/10.1090/s0002-9904-1939-07110-3), *The universality of formal power series fields*; [Ribenboim 1992](https://doi.org/10.1007/bf02567077), *Fields: Algebraically closed and others*


### Abstract Tarski–Seidenberg Theorem, Quantifier Elimination, Model Completeness, and O-Minimality

`PaperLib.FieldTheory.RealClosure.SemialgebraicProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RealClosure/SemialgebraicProjection.lean) · 28 public theorems · 23 definitions · 870 lines

This module proves semialgebraic projection closure, quantifier elimination, o-minimality, and Robinson's model-completeness and transfer theorems over arbitrary ordered real closed fields—with no Archimedean, metric, or Dedekind-completeness hypothesis—building on `TauCeti.Geometry.RealAlgebraic.Semialgebraic`, `TauCeti.Geometry.RealAlgebraic.SignDetermination`, `PaperLib.FieldTheory.IsRealClosed`, and `PaperLib.ModelTheory.Geometric.OMinimal`.

**Main declarations**

- `TauCeti.SignDetermination.exists_sign_eval_eq_iff`, `exists_sign_eval_eq_iff_exists_root`
- `IsRealClosed.instHasSemialgebraicProjections`, `isSemialgebraic_image_comp_inr`, `isSemialgebraic_image_eval`
- `IsRealClosed.exists_isQF_formula_realize_iff`, `exists_isQF_formula_realize_iff_canonical`, `exists_isQF_boundedFormula_realize_iff`, `exists_isQF_boundedFormula_realize_iff_canonical`, `isSemialgebraic_iff_definable_orderRing`, `isSemialgebraic_iff_definable_orderRing_canonical`, `isSemialgebraic_iff_definable_ring`, `isSemialgebraic_iff_definable_ring_canonical`
- `IsRealClosed.isSemialgebraic_fin_one_iff_isFiniteUnionOfPointsAndIntervals`, `isSemialgebraic_unit_iff_isFiniteUnionOfPointsAndIntervals`, `instIsOMinimalOrderRing`, `instIsOMinimalRing`, `isOMinimal_orderRing_canonical`, `isOMinimal_ring_canonical`
- `IsRealClosed.toOrderRingElementaryEmbedding`, `toRingElementaryEmbedding`, `elementarilyEquivalent_orderRing`, `elementarilyEquivalent_orderRing_canonical`, `elementarilyEquivalent_ring`, `elementarilyEquivalent_ring_canonical`
- `Hyperreal.isOMinimal_and_elementarilyEquivalent_real`, `not_exists_isLUB_archimedeanSubring`, `not_definable₁_archimedeanSubring`, `IsRealClosed.rat_definable_isSquare_and_not_hasSemialgebraicProjections`

**Literature-linked results**

- *theorem, exact match* — Tarski's quantifier elimination, model completeness (every ordered ring embedding of real closed fields is elementary), and Tarski–Robinson transfer principle across arbitrary real closed fields. (10 declarations; Tarski 1951)
- *theorem, exact match* — Coordinate projections of semialgebraic sets over any real closed field are semialgebraic, coinciding with first-order definable sets in both the ordered-ring and pure-ring languages. (6 declarations; Seidenberg 1954)
- *theorem, exact match* — Every unary definable/semialgebraic subset of a real closed field is a finite union of points and intervals (see also Pillay–Steinhorn, 1986), implying o-minimality of all real closed fields and non-definability of the finite-element subring of the hyperreals. (9 declarations; van den Dries 1998)
- *theorem, exact match* — Foundational characterization of o-minimal ordered structures instantiated for arbitrary real closed fields. (2 declarations; Pillay & Steinhorn 1986)

**Sources**: [Basu, Pollack & Roy 2006](https://doi.org/10.1007/3-540-33099-2), *Algorithms in Real Algebraic Geometry*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Tarski 1951](https://doi.org/10.1525/9780520348097), *A Decision Method for Elementary Algebra and Geometry*; [Seidenberg 1954](https://doi.org/10.2307/1969640), *A New Decision Method for Elementary Algebra*; [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-minimal Structures*; [Pillay & Steinhorn 1986](https://doi.org/10.1090/s0002-9947-1986-0833697-x), *Definable Sets in Ordered Structures. I*


### Sylvester's Theorem, Thomas's Multiplicity Counting, and Dyadic Real Root Isolation

`PaperLib.FieldTheory.RealClosure.SylvesterIsolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RealClosure/SylvesterIsolation.lean) · 61 public theorems · 10 definitions · 1,436 lines

Flags: 3 formalization caveats

This module formalizes Sylvester's generalized root-counting theorem with arbitrary extended endpoints, Thomas's recursive Sturm/Sylvester multiplicity counting, and explicit dyadic Sturm bisection for real root isolation over ordered real closed fields:

1. **Sylvester and reduced Sturm sequences (`Polynomial.sylvesterSeq`, `Polynomial.reducedSturmSeq`, `Polynomial.reducedSylvesterSeq`)**: defines `sturmSeq f (f' * g)` and its coprime reduction by the terminal remainder (associated to `gcd`), proving nonvanishing, terminal normalization to `1`, the Euclidean division recurrence, and absence of common roots of consecutive entries.
2. **Sylvester's and Sturm's theorems (`Polynomial.signVariationsLeft_reducedSylvesterSeq`, `Polynomial.signVariationsRight_reducedSylvesterSeq`, `Polynomial.sylvester_theorem`, `Polynomial.sturm_theorem`, `Polynomial.sturmCountIoc`)**: proves the exact one-sided local variation jumps over any ordered field and deduces Sylvester's theorem on `(a, b]` (for `g > 0`) and `[a, b)` (for `g < 0`) for arbitrary `a < b` in `WithBot (WithTop R)`, with finite, `EReal`, and Sturm (`g = ±1`, `(⊥, ⊤]`) specializations.
3. **Thomas's recursive multiplicity counting (`Polynomial.sylvesterMultiplicityCount`, `Polynomial.sturmMultiplicityCount`, `Polynomial.sylvesterMultiplicityCount_eq`, `Polynomial.sturmMultiplicityCount_eq_countRootsIoc`)**: iterates Sylvester/Sturm counting along `f ↦ gcd f f'` to count roots with multiplicity.
4. **Dyadic real root isolation (`Polynomial.IsDyadicIsolatingList`, `Polynomial.dyadicMid`, `Polynomial.sturmBisect`, `Polynomial.isolateRealRoots`, `Polynomial.isDyadicIsolatingList_isolateRealRoots`, `Polynomial.isDyadicIsolatingList_of_sturmCount`)**: isolates all roots of a nonzero polynomial over an Archimedean ordered real closed field into sorted dyadic intervals of width `< ε`, plus a direct Sturm-count verification criterion.
5. **Non-vacuity and sharpness witnesses**: verifies half-open endpoint exactness, double-root multiplicity separation, and dyadic isolation of `±√2` over `ℝ`.

**Main declarations**

- `Polynomial.sylvesterSeq`, `Polynomial.reducedSturmSeq`, `Polynomial.reducedSylvesterSeq`
- `Polynomial.map_mul_last_reducedSturmSeq`, `Polynomial.associated_getLast_sturmSeq_gcd`, `Polynomial.reducedSturmSeq_recurrence`, `Polynomial.reducedSturmSeq_consecutive_not_both_root`
- `Polynomial.signVariationsLeft_reducedSylvesterSeq`, `Polynomial.signVariationsRight_reducedSylvesterSeq`
- `Polynomial.sylvester_theorem`, `Polynomial.sylvester_theorem_ereal`, `Polynomial.sylvester_theorem_finite`
- `Polynomial.sturmCountIoc`, `Polynomial.sturm_theorem`, `Polynomial.sturm_theorem_int`, `Polynomial.sturm_theorem_ereal`, `Polynomial.sturm_theorem_Ioc`, `Polynomial.sturm_theorem_Ico`, `Polynomial.sturm_theorem_univ`
- `Polynomial.sylvesterMultiplicityCount`, `Polynomial.sturmMultiplicityCount`, `Polynomial.sylvesterMultiplicityCount_eq`, `Polynomial.sylvesterMultiplicityCount_one_eq_countRootsIoc`, `Polynomial.sturmMultiplicityCount_eq_countRootsIoc`
- `Polynomial.IsDyadicIsolatingList`, `Polynomial.dyadicMid`, `Polynomial.sturmBisect`, `Polynomial.exists_dyadic_root_bound`, `Polynomial.exists_sturmBisect_depth`, `Polynomial.isolateRealRoots`, `Polynomial.isDyadicIsolatingList_isolateRealRoots`, `Polynomial.exists_dyadic_isolating_intervals`, `Polynomial.isDyadicIsolatingList_of_sturmCount`
- `Polynomial.sylvester_endpoint_sharpness_witness`, `Polynomial.sturmMultiplicityCount_double_root_witness`, `Polynomial.dyadic_isolation_sqrt_two_witness`

**Literature-linked results**

- *theorem, exact match* — Exact variation-drop formula for the reduced Sylvester sequence accounting for roots at endpoints: counts distinct roots with g > 0 on (a, b] minus those with g &lt; 0 on [a, b), recovering Sturm's theorem at g = 1. (13 declarations; Sylvester 1853)
- *theorem, exact match* — Thomas's recursive extension iterating Sylvester/Sturm counting along f ↦ gcd(f, f') to recover root counts weighted by exact algebraic multiplicity. (6 declarations; Thomas 1941)
- *theorem, close match* — Explicit dyadic bisection guided by Sturm root counts on half-open intervals, isolating all real roots of a polynomial over any Archimedean real closed field to prescribed precision. (9 declarations; Collins & Loos 1983)

**Sources**: [Basu, Pollack & Roy 2006](https://doi.org/10.1007/3-540-33099-2), *Algorithms in Real Algebraic Geometry*; [Sylvester 1853](https://doi.org/10.1098/rstl.1853.0018), *XVIII. On a theory of the syzygetic relations of two rational integral functions, comprising an application to the theory of Sturm’s functions, and that of the greatest algebraical common measure*; [Thomas 1941](https://doi.org/10.2307/3028551), *Sturm's Theorem for Multiple Roots*; [Collins & Loos 1983](https://doi.org/10.1007/978-3-7091-7551-4_7), *Real Zeros of Polynomials*


### Multivariate Hermite Trace Forms: Rank, Signature, and Separating Certificates

`PaperLib.FieldTheory.RealClosure.ZeroDimTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/RealClosure/ZeroDimTrace.lean) · 31 public theorems · 3 definitions · 1,447 lines

This module develops the linear-algebraic and real-algebraic theory of weighted trace symmetric bilinear and quadratic forms on zero-dimensional multivariate polynomial quotients `MvPolynomial σ K ⧸ I` (Hermite's method; Basu--Pollack--Roy, Theorem 4.72):

1. **Sylvester's law of inertia, rank, and spectral formulas for symmetric bilinear forms**: basis-independent rank and signature of Gram matrices (`LinearMap.BilinForm.finrank_range_eq_rank_toMatrix`, `LinearMap.BilinForm.rank_toMatrix_eq_of_basis`, `LinearMap.BilinForm.signature_toMatrix_eq_of_basis`), rank invariance under field base change (`LinearMap.BilinForm.rank_baseChange`) and surjective pullback (`LinearMap.BilinForm.finrank_range_comp_surjective`), and eigenvalue counts for Hermitian and real symmetric matrices (`Matrix.IsHermitian.rank_eq_card_eigenvalues_ne_zero`, `Matrix.IsHermitian.signature_eq_card_pos_sub_card_neg`, `Matrix.IsHermitian.signature_eq_matrix_signature`).
2. **Multivariate trace-form rank theorem (all characteristics and characteristic zero)**: scalar base change of `Algebra.weightedTraceBilin` in arbitrary characteristic (`Algebra.weightedTraceBilin_baseChange`), the exact characteristic-free rank formula counting points `z ∈ zeroLocus Ω I` with `h(z) ≠ 0` and `(pointMultiplicity I_Ω z : Ω) ≠ 0` (`MvPolynomial.finrank_range_weightedTraceBilin`), its characteristic-zero and unit-weight specializations (`MvPolynomial.finrank_range_weightedTraceBilin_of_charZero`, `MvPolynomial.finrank_range_traceForm_of_charZero`), and Gram-matrix counterparts.
3. **Local nilpotent trace scaling and the multivariate Hermite signature theorem**: the filtration trace formula for finite-dimensional commutative algebras with a nilpotent maximal ideal (`Algebra.trace_local_eq_nat_mul_trace_residue`), finite-product signature additivity (`Algebra.signature_weightedTraceQuadForm_pi`), the multivariate Hermite / Basu--Pollack--Roy signature theorem over ordered fields embedding into real closed fields (`MvPolynomial.signature_weightedTraceQuadForm`, `MvPolynomial.signature_traceQuadForm`), Gram-matrix and `ℝ` specializations, and the trace-rank separating-form criterion (`MvPolynomial.injOn_eval_zeroLocus_iff_natDegree_rurSquarefreePart_eq_finrank_range_traceForm`).
4. **Non-vacuity and characteristic-`p` sharpness witnesses**: a non-radical four-dimensional ideal in `ℚ[X₀, X₁]` with both real and non-real complex roots verifying rank, signature, and separating certification simultaneously, together with a characteristic-`2` witness in `(ZMod 2)[X₀]` demonstrating sharpness of `[CharZero K]`.

**Main declarations**

- `LinearMap.BilinForm.finrank_range_eq_rank_toMatrix`, `LinearMap.BilinForm.rank_toMatrix_eq_of_basis`, `LinearMap.BilinForm.signature_toMatrix_eq_of_basis`, `LinearMap.BilinForm.rank_baseChange`, `LinearMap.BilinForm.finrank_range_comp_surjective`.
- `Matrix.IsHermitian.rank_eq_card_eigenvalues_ne_zero`, `Matrix.IsHermitian.signature_eq_card_pos_sub_card_neg`, `Matrix.IsHermitian.signature_eq_matrix_signature`.
- `Algebra.weightedTraceBilin_baseChange`, `Algebra.weightedTraceBilin_comp_algEquiv`, `MvPolynomial.finrank_range_weightedTraceBilin`, `MvPolynomial.finrank_range_weightedTraceBilin_of_charZero`, `MvPolynomial.finrank_range_traceForm_of_charZero`, `MvPolynomial.rank_toMatrix_weightedTraceBilin`, `MvPolynomial.rank_toMatrix_weightedTraceBilin_of_charZero`, `MvPolynomial.rank_toMatrix_traceForm_of_charZero`.
- `Algebra.finrank_residue_dvd_finrank_of_isNilpotent`, `Algebra.finrank_div_finrank_residue_pos_of_isNilpotent`, `Algebra.trace_local_eq_nat_mul_trace_residue`, `Algebra.signature_weightedTraceQuadForm_pi`, `MvPolynomial.signature_weightedTraceQuadForm`, `MvPolynomial.signature_traceQuadForm`, `MvPolynomial.signature_toMatrix_weightedTraceBilin`, `MvPolynomial.signature_toMatrix_traceForm`, `MvPolynomial.signature_weightedTraceQuadForm_real`, `MvPolynomial.signature_traceQuadForm_real`, `MvPolynomial.signature_isHermitian_toMatrix_weightedTraceBilin_real`, `MvPolynomial.injOn_eval_zeroLocus_iff_natDegree_rurSquarefreePart_eq_finrank_range_traceForm`, `MvPolynomial.injOn_eval_zeroLocus_iff_natDegree_rurSquarefreePart_eq_rank_toMatrix_traceForm`.
- `MvPolynomial.rat_fin2_nonRadical_rank_signature_witness`, `MvPolynomial.zmod_two_fin1_sq_traceForm_rank_zero_witness`.

**Literature-linked results**

- *theorem, exact match* — Multivariate Hermite's method (Basu–Pollack–Roy, Theorem 4.72): rank of S_h counts geometric zeros in V_Ω(I) with h(z) ≠ 0 and nonvanishing multiplicity in Ω, signature of Q_h computes the multivariate Tarski query on V_R(I), and equality of the trace-form rank with the degree of the squarefree minimal polynomial certifies a separating linear form. (15 declarations; Basu, Pollack & Roy 2006)
- *theorem, exact match* — Original multivariate Hermite–Pedersen–Roy–Szpirglas trace-form rank and signature theorem for zero-dimensional ideals (independently proved in Becker–Wörmann, 1994). (3 declarations; Pedersen, Roy & Szpirglas 1993)
- *theorem, exact match* — Independent proof of the multivariate trace-signature theorem on zero-dimensional polynomial quotients K[X]/I. (2 declarations; Becker & Wörmann 1994)

**Sources**: [Basu, Pollack & Roy 2006](https://doi.org/10.1007/3-540-33099-2), *Algorithms in Real Algebraic Geometry*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Pedersen, Roy & Szpirglas 1993](https://doi.org/10.1007/978-1-4612-2752-6_15), *Counting real zeros in the multivariate case*; [Becker & Wörmann 1994](https://doi.org/10.1090/conm/155/01385), *On the trace formula for quadratic forms*


