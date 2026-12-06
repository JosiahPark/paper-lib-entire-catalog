# E Real

Area `PaperLib.Data.EReal` of DeepMind's PaperLib: 8 modules, 472 public theorems, 21 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ENNReal` | 33 | Galois Insertion of `ℝ≥0∞` and Upper-Extended Inclusion `WithTop ℝ` in `EReal` |
| `Lattice` | 59 | Complete-Lattice Duality and Real Translation Automorphisms in `EReal` |
| `MoreauInfimalConvolution/MoreauYosidaEnvelope` | 87 | Extended-Real Infimal Convolution and Moreau–Yosida Envelope Calculus |
| `NatCast` | 27 | Natural-Number Level Sets, Monotone Thresholds, and Shift Formulas in `EReal` |
| `PosPartClosure` | 100 | Extended-Real Positive Scaling, `ENNReal` Order Automorphisms, and Positive-Part Closure |
| `Residuation` | 20 | Additive Quantale Residuation Calculus on `EReal` |
| `Scaling` | 97 | Real Scaling, Affine Automorphisms, and Lattice Distributivity in `EReal` |
| `SignedPow` | 49 | Signed Real Powers on `EReal` |

### Galois Insertion of `ℝ≥0∞` and Upper-Extended Inclusion `WithTop ℝ` in `EReal`

`PaperLib.Data.EReal.ENNReal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/EReal/ENNReal.lean) · 33 public theorems · 2 definitions · 274 lines

This module establishes the order-theoretic adjunction between nonnegative truncation `EReal.toENNReal` and the coercion `ENNReal.toEReal`, together with complete-lattice preservation laws for both maps and binary/finite lattice preservation for `WithTop.toEReal`.

**Main declarations**

- `EReal.toENNReal_le_iff`: adjunction inequality `x.toENNReal ≤ y ↔ x ≤ (y : EReal)`.
- `EReal.galoisConnection_toENNReal_coe`: Galois connection between `EReal.toENNReal` and `ENNReal.toEReal`.
- `EReal.galoisInsertionToENNReal`, `EReal.galoisInsertionToENNReal_def`, `EReal.galoisInsertionToENNReal_gc`, `EReal.galoisInsertionToENNReal_choice`: Galois insertion of `ℝ≥0∞` into `EReal`.
- `EReal.toENNReal_iSup`, `EReal.toENNReal_sSup`, `EReal.toENNReal_sSup_image`, `EReal.toENNReal_sup`, `EReal.toENNReal_iInf`, `EReal.toENNReal_sInf`, `EReal.toENNReal_sInf_image`, `EReal.toENNReal_inf`: unconditional preservation of arbitrary and binary suprema and infima by `EReal.toENNReal`.
- `EReal.coe_ennreal_sInf`, `EReal.coe_ennreal_sInf_image`, `EReal.coe_ennreal_iSup`, `EReal.coe_ennreal_sSup`, `EReal.coe_ennreal_sSup_image`, `EReal.coe_ennreal_sSup_empty_ne`, `EReal.coe_ennreal_sup`, `EReal.coe_ennreal_inf`: lattice preservation and empty-supremum non-preservation witness for the coercion `ℝ≥0∞ → EReal`.
- `WithTop.toERealOrderEmbedding`, `WithTop.toERealOrderEmbedding_def`, `WithTop.toERealOrderEmbedding_apply`: bundled order embedding `WithTop ℝ ↪o EReal`.
- `WithTop.range_toEReal`, `WithTop.range_toEReal_eq_Ioi`, `WithTop.toEReal_zero`, `WithTop.toEReal_one`, `WithTop.toEReal_sup`, `WithTop.toEReal_inf`, `WithTop.toEReal_finsetSup'`, `WithTop.toEReal_finsetSup'_eq_biSup`, `WithTop.toEReal_finsetInf`, `WithTop.toEReal_finsetInf_eq_biInf`: range, constants, and finite lattice preservation for `WithTop.toEReal`.

**Sources**: Rudin 1987, *Real and Complex Analysis*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Complete-Lattice Duality and Real Translation Automorphisms in `EReal`

`PaperLib.Data.EReal.Lattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/EReal/Lattice.lean) · 59 public theorems · 4 definitions · 441 lines

This file develops the complete-lattice calculus of negation, real translation, and real-minuend subtraction on the extended real line `EReal`. Because coercions `(c : EReal)` of real numbers avoid the indeterminate `⊥ + ⊤` sum, left and right translation by `(c : EReal)` as well as right subtraction `x ↦ x - (c : EReal)` are order automorphisms of `EReal`, while subtraction from a real minuend `x ↦ (c : EReal) - x` is an antitone involution giving an order isomorphism `EReal ≃o ERealᵒᵈ`. Consequently, all four operations distribute unconditionally over arbitrary indexed and set-indexed suprema and infima, including empty index sets.

**Main declarations**

- `EReal.neg_iSup`, `EReal.neg_iInf`, `EReal.neg_sSup`, `EReal.neg_sInf`, `EReal.neg_sSup_image`, `EReal.neg_sInf_image` — unconditional De Morgan duality of negation with `iSup`, `iInf`, `sSup`, and `sInf` on `EReal`.
- `EReal.neg_coe_add_cancel_left`, `EReal.coe_add_neg_cancel_left`, `EReal.add_neg_coe_cancel_right`, `EReal.neg_coe_add_cancel_right` — unconditional cancellation laws for addition of coerced real constants on `EReal`.
- `EReal.add_le_add_iff_coe_left`, `EReal.add_le_add_iff_coe_right`, `EReal.add_lt_add_iff_coe_left`, `EReal.add_lt_add_iff_coe_right`, `EReal.coe_add_eq_coe_add_iff`, `EReal.add_coe_eq_add_coe_iff` — order and equality reflection for addition of coerced real constants on `EReal`.
- `EReal.addLeftCoeOrderIso`, `EReal.addRightCoeOrderIso`, `EReal.subRightCoeOrderIso` — order automorphisms `EReal ≃o EReal` induced by real left/right addition and right subtraction, with `EReal.addLeftCoeOrderIso_def`, `EReal.addLeftCoeOrderIso_zero`, `EReal.addLeftCoeOrderIso_add`, `EReal.addRightCoeOrderIso_def`, `EReal.addRightCoeOrderIso_zero`, `EReal.addRightCoeOrderIso_add`, `EReal.subRightCoeOrderIso_def`, and `EReal.subRightCoeOrderIso_zero`.
- `EReal.add_iSup_coe`, `EReal.iSup_add_coe`, `EReal.add_sSup_coe`, `EReal.sSup_add_coe`, `EReal.add_sSup_image_coe`, `EReal.sSup_add_image_coe`, `EReal.add_iInf_coe`, `EReal.iInf_add_coe`, `EReal.add_sInf_coe`, `EReal.sInf_add_coe`, `EReal.add_sInf_image_coe`, `EReal.sInf_add_image_coe`, `EReal.sSup_sub_coe`, `EReal.sInf_sub_coe`, `EReal.sSup_sub_image_coe`, `EReal.sInf_sub_image_coe` — unconditional complete-lattice distributivity for real translation and right subtraction.
- `EReal.coe_sub_coe_sub_cancel`, `EReal.coe_sub_le_coe_sub_iff`, `EReal.coe_sub_lt_coe_sub_iff`, `EReal.coe_sub_eq_coe_sub_iff`, `EReal.coeSubOrderIso`, `EReal.coeSubOrderIso_def`, `EReal.coe_sub_iSup`, `EReal.coe_sub_iInf`, `EReal.coe_sub_sSup`, `EReal.coe_sub_sInf`, `EReal.coe_sub_sSup_image`, `EReal.coe_sub_sInf_image` — involutive order-reversing isomorphism `EReal ≃o ERealᵒᵈ` for real-minuend subtraction and its complete-lattice duality laws.

**Sources**: Rudin 1987, *Real and Complex Analysis*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Extended-Real Infimal Convolution and Moreau–Yosida Envelope Calculus

`PaperLib.Data.EReal.MoreauInfimalConvolution.MoreauYosidaEnvelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/EReal/MoreauInfimalConvolution/MoreauYosidaEnvelope.lean) · 87 public theorems · 3 definitions · 1,251 lines

Extended-real calculus of infimal convolution, Moreau–Yosida regularization, and Hilbert-space proximal duality in `EReal`, bridging `VariationalAnalysis.infConv`, `TauCeti.moreauYosida`, `TauCeti.moreauEnvelope`, `TauCeti.proximalMap`, `TauCeti.strictEpigraph`, and `TauCeti.fenchelConjugate`.

**Main declarations**

- `NumberTheory.NormalMoreauKakutani.erealInfimalConvolution`: universe-polymorphic extended-real infimal convolution `(f □ g)(x) = ⨅ z, (f z + g (x - z))` over additive commutative groups, with commutative monoid laws, indicator translation, strict-epigraph Minkowski-sum characterization (`mem_strictEpigraph_erealInfimalConvolution_iff`), convexity preservation (`convex_epigraph_erealInfimalConvolution`), Rockafellar–Moreau conjugation (`fenchelConjugate_erealInfimalConvolution`), and exact subdifferential intersection.
- `NumberTheory.NormalMoreauKakutani.moreauYosidaEReal` and `NumberTheory.NormalMoreauKakutani.moreauYosidaEnvelope`: extended-real and real-valued Moreau–Yosida envelopes, quadratic infimal convolution identification (`eq_erealInfimalConvolution`), monotonicity in the regularization parameter `τ`, pointwise monotone convergence `moreauEnvelope_tendsto_at_zero` as `τ → 0⁺`, and global minimizer and infimum preservation (`moreauEnvelope_argmin_eq`, `iInf_moreauEnvelope_eq`).
- `NumberTheory.NormalMoreauKakutani.moreauEnvelope_lipschitzGrad_proximalDiff`: global Fréchet differentiability, exact Hilbert gradient formula, `τ⁻¹`-Lipschitz continuity of the gradient, convexity of `moreauYosidaEnvelope φ τ`, and firm nonexpansiveness of `TauCeti.proximalMap φ τ`.
- `NumberTheory.NormalMoreauKakutani.moreauIdentity_proximal_fenchelDual` and `NumberTheory.NormalMoreauKakutani.moreauIdentity_proximal_fenchelDual_one`: Moreau's primal–dual proximal and envelope decomposition identities for arbitrary `τ > 0` and `τ = 1`.
- Concrete calculus witnesses: Huber loss (`erealInfimalConvolution_abs_sq_div_eq_huberLoss`, `moreauYosidaEnvelope_abs_eq_huberLoss`), self-conjugate quadratic energy (`fenchelConjugate_innerₗ_half_norm_sq`, `moreauIdentity_half_norm_sq`), block soft-thresholding of the Hilbert norm (`proximalMap_norm`, `moreauYosidaEnvelope_norm`), non-exact exponential convolution (`erealInfimalConvolution_exp_zero`, `not_isInfConvExactAt_exp_zero`), and failure of associativity without lower-boundedness (`exists_erealInfimalConvolution_not_assoc`).

**Sources**: [Moreau 1965](https://doi.org/10.24033/bsmf.1625), *Proximité et dualité dans un espace hilbertien*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Natural-Number Level Sets, Monotone Thresholds, and Shift Formulas in `EReal`

`PaperLib.Data.EReal.NatCast` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/EReal/NatCast.lean) · 27 public theorems · 0 definitions · 403 lines

This module analyzes `sInf` and `sSup` of subsets of `EReal` cut out by natural-number predicates `P : ℕ → Prop`, establishing the well-ordering dichotomy between attained minimum and `⊤`, top/bottom boundary characterizations, monotonicity in `P`, unconditional `+ n` and `+ 1` shift identities, and exact non-strict and strict threshold recovery for general, monotone, and antitone predicates. All results are proved under standard Lean axioms.

**Main results**

- `PaperLib.EReal.sInf_natCast_eq_coe_or_eq_top`: well-ordering dichotomy for `sInf {x : EReal | ∃ k : ℕ, P k ∧ x = (k : EReal)}`.
- `PaperLib.EReal.sInf_natCast_eq_top_iff`, `PaperLib.EReal.sInf_natCast_ne_top_iff`, `PaperLib.EReal.sInf_natCast_lt_top_iff`, `PaperLib.EReal.sInf_natCast_nonneg`, `PaperLib.EReal.sInf_natCast_ne_bot`: boundary and nonnegativity properties of natural-number infima in `EReal`.
- `PaperLib.EReal.sSup_natCast_eq_bot_iff`, `PaperLib.EReal.sSup_natCast_ne_bot_iff`, `PaperLib.EReal.bot_lt_sSup_natCast_iff`, `PaperLib.EReal.sSup_natCast_eq_top_iff`: bottom and top characterizations for natural-number suprema in `EReal`.
- `PaperLib.EReal.sInf_natCast_le_sInf_natCast`, `PaperLib.EReal.sSup_natCast_le_sSup_natCast`, `PaperLib.EReal.sInf_natCast_le_sSup_natCast`: predicate monotonicity/antitonicity and nonempty `sInf ≤ sSup` comparison.
- `PaperLib.EReal.sInf_natCast_add`, `PaperLib.EReal.sInf_natCast_add_one`, `PaperLib.EReal.sSup_natCast_add`, `PaperLib.EReal.sSup_natCast_add_one`: unconditional `+ n` and `+ 1` translation identities for natural-number infima and suprema in `EReal`.
- `PaperLib.EReal.sInf_natCast_le_natCast_iff`, `PaperLib.EReal.natCast_le_sInf_natCast_iff`, `PaperLib.EReal.sInf_natCast_le_natCast_iff_of_monotone`, `PaperLib.EReal.natCast_le_sSup_natCast_iff`, `PaperLib.EReal.sSup_natCast_le_natCast_iff`, `PaperLib.EReal.natCast_le_sSup_natCast_iff_of_antitone`, `PaperLib.EReal.sInf_natCast_lt_natCast_iff`, `PaperLib.EReal.natCast_lt_sInf_natCast_iff`, `PaperLib.EReal.natCast_lt_sSup_natCast_iff`, `PaperLib.EReal.sSup_natCast_lt_natCast_iff`: non-strict and strict threshold equivalences for general, monotone, and antitone predicates on `ℕ`.

**Sources**: Rudin 1987, *Real and Complex Analysis*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Extended-Real Positive Scaling, `ENNReal` Order Automorphisms, and Positive-Part Closure

`PaperLib.Data.EReal.PosPartClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/EReal/PosPartClosure.lean) · 100 public theorems · 4 definitions · 772 lines

Flags: 1 formalization caveat

This module develops real and nonnegative-real scaling, division, and negative-reflection laws for the nonnegative truncation `EReal.toENNReal : EReal → ℝ≥0∞` and canonical embedding `ENNReal.toEReal : ℝ≥0∞ → EReal`, constructs positive scaling and division order automorphisms on `ℝ≥0∞`, proves equivariance of the Galois insertion `EReal.galoisInsertionToENNReal` over arbitrary suprema and infima, and studies the induced positive-part closure operator `PaperLib.posPartClosure : ClosureOperator EReal` together with its affine conjugations and affine sub/superadditivity bounds, strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.ennrealMulLeftOrderIso`, `PaperLib.ennrealMulRightOrderIso`, `PaperLib.ennrealDivRightOrderIso`: order automorphisms `ℝ≥0∞ ≃o ℝ≥0∞` given by left multiplication, right multiplication, and right division by `ENNReal.ofReal c` for `0 < c`.
- `PaperLib.posPartClosure`: the closure operator `x ↦ (x.toENNReal : EReal) = max 0 x` on `EReal` induced by `EReal.galoisInsertionToENNReal`.

**Main results**

- `PaperLib.toENNReal_coe_mul_of_nonneg`, `PaperLib.toENNReal_mul_coe_of_nonneg`, `PaperLib.toENNReal_nnreal_mul_left`, `PaperLib.toENNReal_nnreal_mul_right`, `PaperLib.toENNReal_coe_ennreal_nnreal_mul`, `PaperLib.toENNReal_mul_coe_div_cancel`, `PaperLib.toENNReal_inv_coe_mul_cancel_left`, `PaperLib.toENNReal_coe_mul_inv_cancel_left`, `PaperLib.coe_ennreal_ofReal_mul_of_nonneg`, `PaperLib.coe_ennreal_mul_ofReal_of_nonneg`, `PaperLib.coe_ennreal_nnreal_mul`, `PaperLib.coe_ennreal_mul_toENNReal_of_nonneg`, `PaperLib.toENNReal_div_coe_of_pos`, `PaperLib.toENNReal_coe_mul_of_neg`, `PaperLib.toENNReal_mul_coe_of_neg`: nonnegative scaling, cancellation, positive division, and negative multiplier reflection laws for `EReal.toENNReal` and `ENNReal.toEReal`.
- `PaperLib.galoisInsertionToENNReal_l_mulLeftCoeOrderIso`, `PaperLib.toENNReal_coe_mul_iSup_of_nonneg`, `PaperLib.toENNReal_coe_mul_iInf_of_pos`, `PaperLib.toENNReal_iSup_div_coe_of_pos`, `PaperLib.toENNReal_coe_mul_sSup_image_of_pos`, `PaperLib.toENNReal_coe_mul_sInf_image_of_pos`, `PaperLib.toENNReal_zero_mul_sSup_empty_eq`, `PaperLib.toENNReal_zero_mul_sInf_empty_ne`: equivariance of `EReal.galoisInsertionToENNReal` and commutation of scaled suprema, infima, and empty-set extrema.
- `PaperLib.posPartClosure_conjBy_mulLeftCoeOrderIso`, `PaperLib.posPartClosure_conjBy_affineCoeOrderIso_apply`, `PaperLib.posPartClosure_affine_upper`, `PaperLib.posPartClosure_affine_lower`: scaling conjugation invariance, shifted-threshold affine conjugation, and two-sided affine bounds for `PaperLib.posPartClosure`.

**Literature-linked results**

- *theorem, close match* — Scaling laws for nonnegative truncation, preservation of scaled suprema and infima, affine conjugation of positive-part closure, and limsup subadditivity. (5 declarations; Davey & Priestley 2002)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; Bourbaki 1966, *Elements of mathematics. General topology. Part 1*


### Additive Quantale Residuation Calculus on `EReal`

`PaperLib.Data.EReal.Residuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/EReal/Residuation.lean) · 20 public theorems · 0 definitions · 216 lines

This module develops the algebraic and complete-lattice calculus of additive quantale residuation `AddQuantale.rightAddResiduation` and `AddQuantale.leftAddResiduation` on `EReal`.

**Main results**

- `EReal.leftAddResiduation_eq_rightAddResiduation`, `EReal.leftAddResiduation_eq`: coincidence of left and right additive residuation on commutative `EReal` and explicit `if`-formula.
- `EReal.add_rightAddResiduation_le`, `EReal.le_rightAddResiduation_add`: counit and unit inequalities of the addition-residuation adjunction.
- `EReal.rightAddResiduation_zero_left`, `EReal.rightAddResiduation_coe_left`, `EReal.rightAddResiduation_top_left_of_ne_top`, `EReal.rightAddResiduation_self`: boundary and diagonal evaluations of `AddQuantale.rightAddResiduation`.
- `EReal.rightAddResiduation_add_coe_right`, `EReal.rightAddResiduation_sub_coe_right`, `EReal.rightAddResiduation_add_left`, `EReal.rightAddResiduation_left_comm`: real-shift laws in the second argument, iterated currying law, and left-argument commutativity.
- `EReal.rightAddResiduation_mono_right`, `EReal.rightAddResiduation_anti_left`, `EReal.rightAddResiduation_iSup_left`, `EReal.rightAddResiduation_sSup_left`, `EReal.rightAddResiduation_sSup_image_left`, `EReal.rightAddResiduation_iInf_right`, `EReal.rightAddResiduation_sInf_right`, `EReal.rightAddResiduation_sInf_image_right`: variance and complete-lattice interaction laws sending suprema on the left and infima on the right to infima (both bounded and image forms).

**Sources**: [Ward & Dilworth 1938](https://doi.org/10.1007/978-1-4899-3558-8_32), *Residuated Lattices*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Real Scaling, Affine Automorphisms, and Lattice Distributivity in `EReal`

`PaperLib.Data.EReal.Scaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/EReal/Scaling.lean) · 97 public theorems · 6 definitions · 744 lines

This file develops the order automorphisms, order-reversing isomorphisms, and complete-lattice distributivity laws induced by real scaling, division by positive reals, and positive affine transformations on `EReal`. Positive real multipliers `0 < c` yield order automorphisms `EReal ≃o EReal` that commute unconditionally with arbitrary `iSup`, `iInf`, `sSup`, and `sInf`; nonnegative multipliers `0 ≤ c` commute over nonempty index types and nonempty sets (with sharp empty-set failure at `c = 0`); negative multipliers `c < 0` yield order isomorphisms `EReal ≃o ERealᵒᵈ` that interchange suprema and infima unconditionally; and positive affine maps `x ↦ (a : EReal) * x + (b : EReal)` (`0 < a`) form order automorphisms with explicit inverse `y ↦ ((a⁻¹ : ℝ) : EReal) * (y - (b : EReal))` satisfying the affine group laws.

**Main declarations**

- `EReal.inv_coe_mul_cancel_left`, `EReal.coe_mul_inv_cancel_left`, `EReal.mul_inv_coe_cancel_right`, `EReal.inv_coe_mul_cancel_right`, `EReal.div_coe_mul_cancel`, `EReal.mul_coe_div_cancel`, `EReal.coe_mul_eq_coe_mul_iff`, `EReal.mul_coe_eq_mul_coe_iff`, `EReal.div_coe_eq_div_coe_iff` — cancellation and injectivity for nonzero real multipliers and divisors on `EReal`.
- `EReal.mul_coe_le_mul_coe_iff`, `EReal.coe_mul_lt_coe_mul_iff`, `EReal.mul_coe_lt_mul_coe_iff`, `EReal.div_coe_le_div_coe_iff`, `EReal.div_coe_lt_div_coe_iff` — order reflection for positive real multipliers and divisors on `EReal`.
- `EReal.mulLeftCoeOrderIso`, `EReal.mulRightCoeOrderIso`, `EReal.divRightCoeOrderIso` — order automorphisms `EReal ≃o EReal` for positive real scaling and division, together with `EReal.mulLeftCoeOrderIso_def`, `EReal.mulLeftCoeOrderIso_one`, `EReal.mulLeftCoeOrderIso_mul`, `EReal.mulRightCoeOrderIso_def`, `EReal.mulRightCoeOrderIso_one`, `EReal.mulRightCoeOrderIso_mul`, `EReal.divRightCoeOrderIso_def`, `EReal.divRightCoeOrderIso_one`, and `EReal.divRightCoeOrderIso_mul`.
- `EReal.coe_mul_iSup_of_pos`, `EReal.iSup_mul_coe_of_pos`, `EReal.coe_mul_sSup_of_pos`, `EReal.sSup_mul_coe_of_pos`, `EReal.coe_mul_sSup_image_of_pos`, `EReal.sSup_mul_image_coe_of_pos`, `EReal.coe_mul_iInf_of_pos`, `EReal.iInf_mul_coe_of_pos`, `EReal.coe_mul_sInf_of_pos`, `EReal.sInf_mul_coe_of_pos`, `EReal.coe_mul_sInf_image_of_pos`, `EReal.sInf_mul_image_coe_of_pos`, `EReal.iSup_div_coe_of_pos`, `EReal.iInf_div_coe_of_pos`, `EReal.sSup_div_coe_of_pos`, `EReal.sInf_div_coe_of_pos`, `EReal.sSup_div_image_coe_of_pos`, `EReal.sInf_div_image_coe_of_pos` — unconditional lattice distributivity for `0 < c`.
- `EReal.coe_mul_iSup_of_nonneg`, `EReal.iSup_mul_coe_of_nonneg`, `EReal.coe_mul_iInf_of_nonneg`, `EReal.iInf_mul_coe_of_nonneg`, `EReal.coe_mul_sSup_of_nonneg`, `EReal.sSup_mul_coe_of_nonneg`, `EReal.coe_mul_sSup_image_of_nonneg`, `EReal.sSup_mul_image_coe_of_nonneg`, `EReal.coe_mul_sInf_of_nonneg`, `EReal.sInf_mul_coe_of_nonneg`, `EReal.coe_mul_sInf_image_of_nonneg`, `EReal.sInf_mul_image_coe_of_nonneg`, `EReal.zero_mul_sSup_empty_ne`, `EReal.zero_mul_sInf_empty_ne`, `EReal.zero_mul_sSup_image_empty_ne`, `EReal.zero_mul_sInf_image_empty_ne` — nonnegative real scaling over nonempty families/sets and sharp empty-set boundary witnesses at `c = 0`.
- `EReal.coe_mul_le_coe_mul_iff_of_neg`, `EReal.mul_coe_le_mul_coe_iff_of_neg`, `EReal.mulLeftNegCoeOrderIso`, `EReal.mulLeftNegCoeOrderIso_def`, `EReal.mulRightNegCoeOrderIso`, `EReal.mulRightNegCoeOrderIso_def`, `EReal.coe_mul_iSup_of_neg`, `EReal.iSup_mul_coe_of_neg`, `EReal.coe_mul_iInf_of_neg`, `EReal.iInf_mul_coe_of_neg`, `EReal.coe_mul_sSup_of_neg`, `EReal.sSup_mul_coe_of_neg`, `EReal.coe_mul_sInf_of_neg`, `EReal.sInf_mul_coe_of_neg`, `EReal.coe_mul_sSup_image_of_neg`, `EReal.sSup_mul_image_coe_of_neg`, `EReal.coe_mul_sInf_image_of_neg`, `EReal.sInf_mul_image_coe_of_neg` — left and right negative real scaling isomorphisms `EReal ≃o ERealᵒᵈ` and order-reversing lattice distributivity.
- `EReal.coe_mul_add_coe_of_pos`, `EReal.inv_coe_mul_sub_coe_of_pos`, `EReal.affineCoeOrderIso`, `EReal.affineCoeOrderIso_def`, `EReal.affineCoeOrderIso_one_zero`, `EReal.affineCoeOrderIso_trans`, `EReal.affineCoeOrderIso_symm`, `EReal.affine_iSup_of_pos`, `EReal.affine_iInf_of_pos`, `EReal.affine_sSup_of_pos`, `EReal.affine_sSup_image_of_pos`, `EReal.affine_sInf_of_pos`, `EReal.affine_sInf_image_of_pos` — positive affine order automorphisms of `EReal`, affine group laws, and lattice distributivity.

**Sources**: Rudin 1987, *Real and Complex Analysis*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Signed Real Powers on `EReal`

`PaperLib.Data.EReal.SignedPow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/EReal/SignedPow.lean) · 49 public theorems · 2 definitions · 433 lines

This file defines the signed real power operation `z.signedPow p = (sign z : EReal) * (z.abs ^ p)` on the extended real line `EReal`, extending `x ↦ sign x * |x|^p` to `±∞` with `0.signedPow p = 0` for every `p : ℝ`. We establish its algebraic, boundary, real-coercion, sign/abs, unconditional multiplicativity, and exponent-composition laws, bundle `signedPowOrderIso p hp : EReal ≃o EReal` for `0 < p`, prove unconditional complete-lattice distributivity over `iSup`, `iInf`, `sSup`, and `sInf`, and record concrete evaluation and hypothesis-sharpness boundary witnesses. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `EReal.signedPow`: signed real power `|z|_±^p = sign(z) * |z|^p` on `EReal`.
- `EReal.signedPowOrderIso`: order automorphism `EReal ≃o EReal` given by `z ↦ z.signedPow p` for `0 < p`.

**Main results**

- `EReal.signedPow_def`, `EReal.signedPow_zero`, `EReal.signedPow_zero_exp`, `EReal.signedPow_one`, `EReal.signedPow_one_base`, `EReal.signedPow_neg_one`, `EReal.signedPow_neg`: definitional formula, evaluation at special bases and exponents, extended inversion at `p = -1`, and odd symmetry.
- `EReal.signedPow_top_of_pos`, `EReal.signedPow_bot_of_pos`, `EReal.signedPow_top_of_neg`, `EReal.signedPow_bot_of_neg`, `EReal.signedPow_coe_of_pos`, `EReal.signedPow_coe_of_nonneg`, `EReal.signedPow_coe_of_neg`, `EReal.signedPow_coe_of_nonpos`: evaluations at `±∞` and finite real coercions.
- `EReal.abs_signedPow_of_ne_zero`, `EReal.abs_signedPow_of_pos`, `EReal.sign_signedPow_of_pos`, `EReal.signedPow_eq_zero_iff_of_pos`, `EReal.signedPow_pos_iff_of_pos`, `EReal.signedPow_nonneg_iff_of_pos`, `EReal.signedPow_neg_iff_of_pos`, `EReal.signedPow_nonpos_iff_of_pos`, `EReal.signedPow_nonneg_iff_of_nonneg`: modulus, sign, zero, and sign-order characterizations.
- `EReal.signedPow_mul`, `EReal.signedPow_signedPow_of_nonneg`, `EReal.signedPow_signedPow_of_ne_bot_ne_top`, `EReal.signedPow_signedPow_inv`, `EReal.signedPow_inv_signedPow`, `EReal.signedPow_eq_signedPow_iff`, `EReal.signedPow_le_signedPow_iff`, `EReal.signedPow_lt_signedPow_iff`, `EReal.signedPow_strictMono`, `EReal.signedPow_injective`: unconditional multiplicativity, exponent composition, inverse exponent cancellation, and strict monotonicity / injectivity for `0 < p`.
- `EReal.signedPowOrderIso_def`, `EReal.signedPowOrderIso_apply`, `EReal.signedPowOrderIso_symm_apply`, `EReal.signedPowOrderIso_symm`, `EReal.signedPowOrderIso_one`, `EReal.signedPowOrderIso_trans`, `EReal.signedPow_iSup_of_pos`, `EReal.signedPow_iInf_of_pos`, `EReal.signedPow_sSup_of_pos`, `EReal.signedPow_sInf_of_pos`, `EReal.signedPow_sSup_image_of_pos`, `EReal.signedPow_sInf_image_of_pos`: automorphism group laws and unconditional complete-lattice distributivity for `0 < p`.
- `EReal.signedPow_neg_eight_third`, `EReal.signedPow_top_neg_one_signedPow_zero_ne`, `EReal.signedPow_zero_zero_ne_coe`: concrete evaluation and hypothesis-sharpness witnesses.

**Sources**: Rudin 1987, *Real and Complex Analysis*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


