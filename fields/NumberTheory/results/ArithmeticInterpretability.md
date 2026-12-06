# Arithmetic Interpretability

Area `PaperLib.NumberTheory.ArithmeticInterpretability` of DeepMind's PaperLib: 38 modules, 617 public theorems, 223 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BaumslagSolitar` | 43 | Virtually Abelian Groups and Metabelian Baumslag–Solitar Groups |
| `BaumslagSolitarInterpretation` | 35 | Injective Interpretation of the Ring `ℤ` in Metabelian Baumslag–Solitar Groups |
| `DomainInterp` | 13 | First-Order Ring Interpretation Building Blocks |
| `DomainReduction` | 2 | Structural Reductions for Infinite Finitely Generated Integral Domains |
| `FinitelyGenerated` | 52 | Finitely Generated Rings and Fields, Countability, and Polynomial Quotient Interpretations |
| `FreeIntRing` | 26 | Finite-Rank Free ℤ-Algebras and Rings of Algebraic Integers Interpreted in ℤ |
| `FunctionFieldClosure` | 19 | Integral Closures in Positive-Characteristic Global Function Fields |
| `FunctionFieldDeriv` | 13 | Function-Field Derivations, Kernel Characterization, and Mason–Stothers |
| `FunctionFieldInterp` | 1 | First-Order Interpretability of $\mathbb{Z}$ in Positive-Characteristic Function-Field Orders |
| `FunctionFieldOrder` | 65 | Valuation Orders, Product Formula, and Height on Function Fields |
| `FunctionFieldQuad` | 22 | Quadratic Extensions and Infinity-Place Coefficients in Function Fields |
| `FunctionFieldSplit` | 3 | Splitting and Ramification of Infinity Places in Function-Field Quadratic Extensions |
| `FunctionFieldUnit` | 2 | Function-Field Pair `S`-Unit Finiteness and General Domain Reduction |
| `FunctionFieldUnits` | 1 | Norm-One Units of Rank One in Function-Field Quadratic Orders |
| `GroupInterp` | 18 | General Group/Ring Interpretability Helpers and Finite-Index Nilpotent Subgroups |
| `IdealFormula` | 29 | Two-Generator Ideal Formulas and Squarefree Factorization in Dedekind Domains |
| `InjectiveInterpretation` | 56 | Injective First-Order Interpretability and Isomorphism Invariance |
| `IntegralDomain` | 15 | Aschenbrenner–Khélif–Naziazeno–Scanlon Integral-Domain Interpretability Theorem |
| `MetabelianInt` | 1 | First-Order Interpretation of `ℤ` in Finitely Generated Metabelian Groups |
| `ModuleActionInt` | 3 | First-Order Interpretation of `ℤ` from a Definable Faithful Module Action |
| `NilpotentQuotient` | 8 | Definable Nilpotent Torsion-Free 2-Step Quotients |
| `Noskov` | 12 | Noskov's Solvable Group Arithmetic Interpretability Theorem and Consequences |
| `NumberFieldInterp` | 1 | Interpreting `ℤ` in Localizations of Number-Field Rings of Integers |
| `NumberFieldKummer` | 1 | Multi-Quadratic Kummer Theory and Chebotarev Prime Realization |
| `NumberOrderInt` | 3 | Parameter-Free Arithmetic Interpretability in Orders of Number Fields |
| `PadeApprox` | 9 | Archimedean and Non-Archimedean Padé Approximation Bounds for `(1 - z)^{1/5}` |
| `PadeIdentity` | 32 | Explicit Hypergeometric Padé Polynomials and Wronskian for `(1 - z)^{1/5}` |
| `PrimeCardInterp` | 1 | First-Order Interpretation of `ℤ` in Dedekind Domains via Prime-Pair Formulas |
| `RingGroupInterpretability` | 10 | Unconditional Base Cases and Countable Smallness Reductions in Arithmetic Interpretability |
| `Robinson` | 25 | Julia Robinson's Number-Field Arithmetic Interpretability Theorems and Consequences |
| `RobinsonIntProof` | 1 | Proof of Julia Robinson's Interpretability of $\mathbb{Z}$ in $\mathcal{O}_K$ |
| `RobinsonNFProof` | 1 | Proof of Julia Robinson's Definability of Rings of Algebraic Integers in Number Fields |
| `RobinsonTrace` | 9 | Hasse–Minkowski and Quaternion Trace Characterization for Julia Robinson's Theorem |
| `SUnitFiniteness` | 3 | Unconditional Two-Term `S`-Unit Equation Finiteness and Divisor Corollaries |
| `SUnitPade` | 1 | Fifth-Power `S`-Unit Equation Finiteness via Padé Approximation |
| `Sharpness` | 52 | Fraction-Field Interpretations, Base Cases, and Sharpness Counterexamples |
| `SolvableReduction` | 1 | Solvable Group Reduction for Noskov's Theorem |
| `VirtuallyNilpotentInt` | 28 | Arithmetic Interpretability for Finitely Generated Virtually Nilpotent Groups |

### Virtually Abelian Groups and Metabelian Baumslag–Solitar Groups

`PaperLib.NumberTheory.ArithmeticInterpretability.BaumslagSolitar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/BaumslagSolitar.lean) · 43 public theorems · 9 definitions · 592 lines

This module formalizes virtually abelian groups (`Group.IsVirtuallyAbelian`), the metabelian Baumslag–Solitar groups $\mathrm{BS}(1, k) \cong \mathbb{Z}[1/k] \rtimes_k \mathbb{Z}$ (`BaumslagSolitarOne k` for `k : ℕ`), their finite generation, metabelian solvability, and the sharp characterization that `BaumslagSolitarOne k` (`[NeZero k]`) is virtually abelian if and only if `k = 1`, together with centralizer, normal-base, localization exponent-divisibility, and oblong-integer characterizations used to interpret arithmetic in `BaumslagSolitarOne k` (`1 < k`).

**Main declarations**

- `Group.IsVirtuallyAbelian`, `Group.isVirtuallyAbelian_iff`, `Group.IsVirtuallyAbelian.of_isMulCommutative`, `Group.IsVirtuallyAbelian.of_finite`, `Group.IsVirtuallyAbelian.subgroup`, `Group.IsVirtuallyAbelian.of_mulEquiv`, `MulEquiv.isVirtuallyAbelian_iff`: virtually abelian groups and closure under subgroups and multiplicative equivalences.
- `BaumslagSolitarOne.scaleUnit`, `BaumslagSolitarOne.scaleAddEquiv`, `BaumslagSolitarOne.scaleMulAut`, `BaumslagSolitarOne.scaleAction`, `BaumslagSolitarOne`, `BaumslagSolitarOne.a`, `BaumslagSolitarOne.b`, `BaumslagSolitarOne.conj_b_zpow_inl`, `BaumslagSolitarOne.conj_b_a`: semidirect-product construction of $\mathrm{BS}(1, k)$, canonical generators, and defining conjugation relations.
- `BaumslagSolitarOne.instNontrivial`, `BaumslagSolitarOne.instInfinite`, `BaumslagSolitarOne.instFG`, `BaumslagSolitarOne.instIsSolvable`, `BaumslagSolitarOne.isVirtuallyAbelian_one`, `BaumslagSolitarOne.not_isVirtuallyAbelian`, `BaumslagSolitarOne.isVirtuallyAbelian_iff`, `exists_nontrivial_isVirtuallyAbelian`, `exists_fg_solvable_not_isVirtuallyAbelian`: structural group-theoretic properties and the sharp separation between finitely generated solvable groups and virtually abelian groups.
- `BaumslagSolitarOne.commute_b_iff_left_eq_one`, `BaumslagSolitarOne.conj_b_eq_pow_iff_right_eq_one`, `BaumslagSolitarOne.scaleUnit_zpow_sub_one_dvd_iff`, `BaumslagSolitarOne.eq_mul_add_one_iff`: centralizer and normal-base characterizations, localization exponent-divisibility criterion, and oblong-integer divisibility characterization.

**Literature-linked results**

- *theorem, close match* — Virtually abelian group predicate, closure under subgroups and isomorphisms, and characterization for BS(1, k). (12 declarations; Robinson 1996; Lennox & Robinson 2004)
- *theorem, exact match* — Semidirect-product construction of metabelian Baumslag-Solitar groups BS(1, k), finite generation, and solvability. (31 declarations; Baumslag & Solitar 1962; Lennox & Robinson 2004; Robinson 1996)

**Sources**: [Lennox & Robinson 2004](https://doi.org/10.1093/acprof:oso/9780198507284.001.0001), *The Theory of Infinite Soluble Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Baumslag & Solitar 1962](https://doi.org/10.1090/s0002-9904-1962-10745-9), *Some two-generator one-relator non-Hopfian groups*


### Injective Interpretation of the Ring `ℤ` in Metabelian Baumslag–Solitar Groups

`PaperLib.NumberTheory.ArithmeticInterpretability.BaumslagSolitarInterpretation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/BaumslagSolitarInterpretation.lean) · 35 public theorems · 10 definitions · 585 lines

Building on `PaperLib.NumberTheory.ArithmeticInterpretability.BaumslagSolitar`, this module constructs the explicit $1$-dimensional injective first-order interpretation of the ring of integers $(\mathbb{Z}, +, \cdot, -, 0, 1)$ (`FirstOrder.Language.ring`) in the metabelian Baumslag–Solitar group $\mathrm{BS}(1, k)$ (`BaumslagSolitarOne k`, `FirstOrder.Language.group`) over the singleton parameter set `{BaumslagSolitarOne.b k}` for every integer `1 < k`:

1. First-order formulas over `{b k}` cutting out the cyclic centralizer domain `BaumslagSolitarOne.intInBS1DomainFormula` and the normal base subgroup `BaumslagSolitarOne.bs1BaseFormula`.
2. Elementary commutator-based exponent divisibility `BaumslagSolitarOne.bs1ExpDvdFormula`, oblong integer definability `BaumslagSolitarOne.bs1OblongFormula`, and the multiplication graph formula `BaumslagSolitarOne.bs1MulFormula`.
3. Atomic ring-operation translation `BaumslagSolitarOne.intInBS1RingFunFormula`, the explicit $1$-dimensional interpretation `BaumslagSolitarOne.intInBS1Interpretation` with injective coordinate map `BaumslagSolitarOne.injective_intInBS1Interpretation_coord`, and transitivity bridges from interpretability in `ℤ` to interpretability in `BaumslagSolitarOne k`.

**Main declarations**

- `BaumslagSolitarOne.bParamTerm`, `BaumslagSolitarOne.powGroupTerm`, `BaumslagSolitarOne.bs1CommTerm`: syntactic parameter, power, and commutator terms in `FirstOrder.Language.group`.
- `BaumslagSolitarOne.intInBS1DomainFormula`, `BaumslagSolitarOne.bs1BaseFormula`, `BaumslagSolitarOne.bs1ExpDvdFormula`, `BaumslagSolitarOne.bs1OblongFormula`, `BaumslagSolitarOne.bs1MulFormula`: first-order formulas defining the centralizer domain, normal base subgroup, exponent divisibility, oblong relation, and integer multiplication in `BaumslagSolitarOne k` (`1 < k`).
- `BaumslagSolitarOne.intInBS1RingFunFormula`, `BaumslagSolitarOne.intInBS1Interpretation`, `BaumslagSolitarOne.injective_intInBS1Interpretation_coord`, `BaumslagSolitarOne.isInterpretableIn_int`, `BaumslagSolitarOne.interpretable_int`, `BaumslagSolitarOne.isInterpretableIn_of_emptyInterpretable_int`, `BaumslagSolitarOne.interpretable_of_interpretable_int`: explicit $1$-dimensional injective interpretation of `ℤ` in `BaumslagSolitarOne k` over `{BaumslagSolitarOne.b k}` and transitivity corollaries.

**Literature-linked results**

- *theorem, exact match* — First-order group formulas defining the cyclic exponent domain, divisibility, oblong numbers, and ring multiplication of Z inside BS(1, k) for k > 1. (35 declarations; Noskov 1984; Khelif 2007; Baumslag & Solitar 1962; Hodges 1993)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Lennox & Robinson 2004](https://doi.org/10.1093/acprof:oso/9780198507284.001.0001), *The Theory of Infinite Soluble Groups*; [Noskov 1984](https://doi.org/10.1070/im1984v022n03abeh001453), *On the elementary theory of a finitely generated almost solvable group*; [Khelif 2007](https://doi.org/10.1016/j.crma.2007.06.003), *Bi-interprétabilité et structures QFA : étude de groupes résolubles et des anneaux commutatifs*; [Baumslag & Solitar 1962](https://doi.org/10.1090/s0002-9904-1962-10745-9), *Some two-generator one-relator non-Hopfian groups*


### First-Order Ring Interpretation Building Blocks

`PaperLib.NumberTheory.ArithmeticInterpretability.DomainInterp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/DomainInterp.lean) · 13 public theorems · 22 definitions · 962 lines

This module provides reusable parameterized first-order interpretation constructors in `FirstOrder.Language.ring` (with parameters in `Set.univ`):

1. Parameterized ring term constructors (`rZero`, `rOne`, `rCon`, `rAdd`, `rMul`, `rNeg`, `rSub`, `rFinSum`) and ideal membership formulas (`spanMemFormula`) over `Set.univ`.
2. **Quotient ring interpretation** (`interpretable_quotient_of_fg`, `interpretable_quotient_of_isNoetherianRing`): every quotient `R ⧸ I` of a commutative ring `R` by a finitely generated ideal `I` is $1$-dimensionally interpretable with parameters in `R`.
3. **Finite overring interpretation** (`interpretable_overring_of_mul_subset`): if `S ↪ D` is an injective algebra map of integral domains with `S` Noetherian and `c · D ⊆ S` for some nonzero `c : S`, then `D` is $1$-dimensionally injectively interpretable with parameters in `S`.
4. **Quadratic norm-1 unit interpretation of `ℤ`** (`interpretable_int_of_quadNormOneGroup`): given a commutative ring `D`, parameters `a, b : D`, a commutative ring `B` freely generated over `D` by `1` and a root `α` of `X² + a X + b = 0`, and a unit `η : Bˣ` of infinite order whose powers `{η ^ n : n ∈ ℤ}` are cut out as `M`-th powers of norm-1 elements and satisfy `((η ^ m : Bˣ) - 1) ∣ ((η ^ n : Bˣ) - 1) ↔ m ∣ n`, the ring `ℤ` is $2$-dimensionally injectively interpretable with parameters in `D`.

**Main declarations**

- `FirstOrder.Ring.rZero`, `FirstOrder.Ring.rOne`, `FirstOrder.Ring.rCon`, `FirstOrder.Ring.rAdd`, `FirstOrder.Ring.rMul`, `FirstOrder.Ring.rNeg`, `FirstOrder.Ring.rSub`, `FirstOrder.Ring.rFinSum`, `FirstOrder.Ring.spanMemFormula`
- `FirstOrder.Ring.interpretable_quotient_of_fg`, `FirstOrder.Ring.interpretable_quotient_of_isNoetherianRing`
- `FirstOrder.Ring.interpretable_overring_of_mul_subset`
- `FirstOrder.Ring.interpretable_int_of_quadNormOneGroup`

**Literature-linked results**

- *theorem, close match* — Parameterized first-order ring terms, finitely generated ideal membership formulas, and quotient-ring interpretability. (13 declarations; Hodges 1993; Marker 2002; Aschenbrenner, Khélif, Naziazeno & Scanlon 2020; Noskov 1983)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory: An Introduction*; [Aschenbrenner, Khélif, Naziazeno & Scanlon 2020](https://doi.org/10.1093/imrn/rny023), *The Logical Complexity of Finitely Generated Commutative Rings*; [Noskov 1983](https://doi.org/10.1007/bf01141192), *Elementary theory of a finitely generated commutative ring*


### Structural Reductions for Infinite Finitely Generated Integral Domains

`PaperLib.NumberTheory.ArithmeticInterpretability.DomainReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/DomainReduction.lean) · 2 public theorems · 0 definitions · 576 lines

This module implements the algebraic reduction step of the Aschenbrenner–Khélif–Naziazeno–Scanlon interpretability theorem:

- In characteristic `0` (`exists_numberField_localization_interpretable`), any finitely generated integral domain `R` interprets `Localization.Away b` for some nonzero `b : 𝓞 K` in the ring of integers of a number field `K`.
- In positive characteristic `p` (`exists_finite_over_poly_interpretable`), any infinite finitely generated integral domain `R` interprets an integral domain `S` that is a finite injective `(ZMod p)[X]`-algebra.

**Main declarations**

- `FirstOrder.Ring.exists_numberField_localization_interpretable`
- `FirstOrder.Ring.exists_finite_over_poly_interpretable`

**Literature-linked results**

- *theorem, exact match* — Reduction of infinite finitely generated domains to localizations of number-field integer rings in characteristic zero and finite extensions of F_p[t] in characteristic p. (2 declarations; Aschenbrenner, Khélif, Naziazeno & Scanlon 2020; Noskov 1983; Eisenbud 1995; Matsumura 1987)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra: with a View Toward Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Aschenbrenner, Khélif, Naziazeno & Scanlon 2020](https://doi.org/10.1093/imrn/rny023), *The Logical Complexity of Finitely Generated Commutative Rings*; [Noskov 1983](https://doi.org/10.1007/bf01141192), *Elementary theory of a finitely generated commutative ring*


### Finitely Generated Rings and Fields, Countability, and Polynomial Quotient Interpretations

`PaperLib.NumberTheory.ArithmeticInterpretability.FinitelyGenerated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/FinitelyGenerated.lean) · 52 public theorems · 9 definitions · 781 lines

This module develops finitely generated rings (`IsFinitelyGeneratedRing`), finitely generated fields and division rings (`Field.FG`), countability and isomorphism transfer for finitely generated rings, division rings, groups, and algebraic number fields, rational function field witnesses (`RatFunc`), and the canonical $1$-dimensional quotient interpretation of any commutative ring $R$ inside `Polynomial R` over the single parameter $\{X\}$ ($R[X] / (X) \cong R$).

**Main declarations**

- `IsFinitelyGeneratedRing`, `isFinitelyGeneratedRing_iff`, `isFinitelyGeneratedRing_iff_exists_finite`, `IsFinitelyGeneratedRing.of_surjective`, `RingEquiv.isFinitelyGeneratedRing_iff`, `subalgebra_adjoin_int_toSubring`, `isFinitelyGeneratedRing_iff_finiteType_int`: finitely generated rings and their equivalence with `Algebra.FiniteType ℤ R` for arbitrary associative unital rings.
- `IsFinitelyGeneratedRing.of_addGroup_fg`, `IsFinitelyGeneratedRing.of_module_finite_int`, `isFinitelyGeneratedRing_int`, `IsFinitelyGeneratedRing.polynomial`, `isFinitelyGeneratedRing_polynomial_int`, `isFinitelyGeneratedRing_ringOfIntegers`, `IsFinitelyGeneratedRing.countable`, `not_isFinitelyGeneratedRing_rat`: permanence properties, countability, and separation of `Field.FG` from `IsFinitelyGeneratedRing` on `ℚ`.
- `Field.FG.of_surjective`, `RingEquiv.field_fg_iff`, `Field.FG.of_finite`, `IsFinitelyGeneratedRing.field_fg_of_isFractionRing`, `Field.instFieldFGRat`, `Field.FG.of_numberField`, `field_fg_ratFunc`, `Field.instFieldFGRatFuncRat`, `infinite_ratFunc`, `ringChar_ratFunc`, `Field.FG.countable`, `not_field_fg_fractionRing_mvPolynomial_set_nat`, `Group.FG.countable`, `MulEquiv.group_fg_iff`, `MulEquiv.isSolvable_iff`, `NumberField.countable`, `RingEquiv.numberField_iff`: finite generation, countability, characteristic, and isomorphism invariance for fields, groups, and number fields.
- `Polynomial.eval_zero_eq_iff_exists_add_X_mul`, `FirstOrder.Ring.liftPolyFormulaWithX`, `FirstOrder.Ring.polyModXFormula`, `FirstOrder.Ring.polyModXFunFormula`, `FirstOrder.Ring.ringInPolynomialInterpretation`, `FirstOrder.Ring.isInterpretableIn_ring_polynomial`, `FirstOrder.Ring.interpretable_ring_polynomial`, `FirstOrder.Ring.isInterpretableIn_int_polynomial_int`, `FirstOrder.Ring.interpretable_int_polynomial_int`: constant-term quotient interpretation of $R$ in $R[X]$ over $\{X\}$.

**Literature-linked results**

- *theorem, close match* — Canonical one-dimensional quotient interpretation of a commutative ring R in its polynomial ring R[X]. (15 declarations; Hodges 1993; Aschenbrenner, Khélif, Naziazeno & Scanlon 2020)
- *theorem, close match* — Finitely generated rings, fields, and division rings, countability, and closure properties. (37 declarations; Eisenbud 1995; Atiyah & Macdonald 2018; Matsumura 1987)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra: with a View Toward Algebraic Geometry*; [Atiyah & Macdonald 2018](https://doi.org/10.1201/9780429493638), *Introduction to Commutative Algebra*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Aschenbrenner, Khélif, Naziazeno & Scanlon 2020](https://doi.org/10.1093/imrn/rny023), *The Logical Complexity of Finitely Generated Commutative Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Finite-Rank Free ℤ-Algebras and Rings of Algebraic Integers Interpreted in ℤ

`PaperLib.NumberTheory.ArithmeticInterpretability.FreeIntRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/FreeIntRing.lean) · 26 public theorems · 5 definitions · 412 lines

This module constructs an explicit $d$-dimensional injective parameter-free ($\emptyset$-) interpretation in the ring of integers $\mathbb{Z}$ (`FirstOrder.Language.ring`) for any associative unital ring $R$ whose underlying additive group admits a finite $\mathbb{Z}$-basis `b : Module.Basis (Fin d) ℤ R`:

1. Closed integer numeral terms (`FirstOrder.Ring.intRingTerm`) and finite sums of ring terms (`FirstOrder.Ring.finSumRingTerm`) in `FirstOrder.Language.ring`, together with their semantic realization lemmas in arbitrary compatible rings.
2. Bilinear structure-constant expansion (`FirstOrder.Ring.sum_smul_mul_sum_smul_eq`) expressing multiplication of $\mathbb{Z}$-linear combinations along a finite $\mathbb{Z}$-basis via integer structure constants `b.equivFun (b i * b j) k`.
3. Coordinatewise equality (`FirstOrder.Ring.freeIntRingEquivFormula`), atomic ring-operation graph formulas (`FirstOrder.Ring.freeIntRingFunFormula`), and the $d$-dimensional parameter-free interpretation (`FirstOrder.Ring.freeIntRingEmptyInterpretation`) of `(R, +, *, -, 0, 1)` in $\mathbb{Z}$ with injective coordinate map `b.equivFun.symm`.
4. Unconditional injective $\emptyset$-interpretability in $\mathbb{Z}$ for finitely generated $\mathbb{Z}$-free rings (`FirstOrder.Ring.injectiveEmptyInterpretable_int_of_free_finite`), finitely generated torsion-free integral $\mathbb{Z}$-algebras (`FirstOrder.Ring.injectiveEmptyInterpretable_int_of_fg_isIntegral`), finitely generated characteristic-zero integral domains integral over $\mathbb{Z}$ (`FirstOrder.Ring.injectiveEmptyInterpretable_int_of_fg_charZero_domain`), all rings of algebraic integers `NumberField.RingOfIntegers K` (`NumberField.RingOfIntegers.injectiveEmptyInterpretable_in_int`), and the $2$-dimensional product ring `ℤ × ℤ` (`FirstOrder.Ring.injectiveEmptyInterpretable_prod_int`).

**Main declarations**

- `FirstOrder.Ring.intRingTerm`, `FirstOrder.Ring.finSumRingTerm`: closed integer numeral terms and finite sums of terms in `FirstOrder.Language.ring`.
- `FirstOrder.Ring.sum_smul_mul_sum_smul_eq`: bilinear structure-constant expansion of products with respect to a finite $\mathbb{Z}$-basis.
- `FirstOrder.Ring.freeIntRingEquivFormula`, `FirstOrder.Ring.freeIntRingFunFormula`, `FirstOrder.Ring.freeIntRingEmptyInterpretation`: explicit $d$-dimensional parameter-free interpretation of a finite-rank $\mathbb{Z}$-free ring in $\mathbb{Z}$.
- `FirstOrder.Ring.injectiveEmptyInterpretable_int_of_free_finite`, `FirstOrder.Ring.injectiveEmptyInterpretable_int_of_fg_isIntegral`, `FirstOrder.Ring.injectiveEmptyInterpretable_int_of_fg_charZero_domain`, `NumberField.RingOfIntegers.injectiveEmptyInterpretable_in_int`, `FirstOrder.Ring.injectiveEmptyInterpretable_prod_int`: unconditional injective $\emptyset$-interpretability theorems in $\mathbb{Z}$.

**Literature-linked results**

- *theorem, close match* — Closed integer numeral terms and explicit d-dimensional parameter-free injective interpretation of finite-rank free Z-algebras in Z. (26 declarations; Hodges 1993; Tent & Ziegler 2012; Robinson 1959; Neukirch 1999)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Robinson 1959](https://doi.org/10.1090/s0002-9939-1959-0112842-7), *The undecidability of algebraic rings and fields*


### Integral Closures in Positive-Characteristic Global Function Fields

`PaperLib.NumberTheory.ArithmeticInterpretability.FunctionFieldClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/FunctionFieldClosure.lean) · 19 public theorems · 5 definitions · 1,008 lines

This module establishes the foundational ring-theoretic and valuative properties of integral closures of $\mathbb{F}_p[t]$ and $\mathbb{F}_p[t^{-1}]$ inside an arbitrary (possibly inseparable) finite field extension $K / \mathbb{F}_p(t)$:

- finiteness (`Module.Finite`), Noetherianity (`IsNoetherianRing`), and Dedekind-domain structure (`IsDedekindDomain`) of `integralClosure R K` for any subring `R ≃+* Polynomial (ZMod p)` with `IsFractionRing R F`, proved without separability via the separable closure `separableClosure F K` and the iterated Frobenius homomorphism `IsPurelyInseparable.iterateFrobenius`;
- finiteness of every nonzero ideal quotient `C ⧸ I` of such an integral closure `C`;
- construction of the infinity polynomial ring `infPolySubring p` ($\mathbb{F}_p[t^{-1}] \subset \mathbb{F}_p(t)$) together with `infPolyEquiv p : Polynomial (ZMod p) ≃+* infPolySubring p`;
- boundedness of valuations away from infinity for elements of `integralClosure (Polynomial (ZMod p)) K`, and injectivity of `integralClosure A K ∩ integralClosure A_∞ K` into any residue field at infinity.

**Main declarations**

- `FirstOrder.Ring.isNoetherian_integralClosure_of_ringEquiv_polyZMod`
- `FirstOrder.Ring.moduleFinite_integralClosure_of_ringEquiv_polyZMod`
- `FirstOrder.Ring.isDedekindDomain_integralClosure_of_ringEquiv_polyZMod`
- `FirstOrder.Ring.finite_quotient_of_ne_bot_of_ringEquiv_polyZMod`
- `FirstOrder.Ring.infPolySubring`, `FirstOrder.Ring.infPolyEquiv`, `FirstOrder.Ring.infPolyUInf`
- `FirstOrder.Ring.valuation_le_one_of_mem_polyClosure_of_notMem_uInf`
- `FirstOrder.Ring.eq_zero_of_mem_both_closures_of_valuation_lt_one`
- `FirstOrder.Ring.finite_inter_poly_inf_closures`

**Literature-linked results**

- *theorem, exact match* — Finiteness, Noetherianity, Dedekind-domain structure, finite residue quotients, and infinity-place subring F_p[t⁻¹] in global function fields. (19 declarations; Rosen 2002; Stichtenoth 2009; Matsumura 1987)

**Sources**: [Rosen 2002](https://doi.org/10.1007/978-1-4757-6046-0), *Number Theory in Function Fields*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Function-Field Derivations, Kernel Characterization, and Mason–Stothers

`PaperLib.NumberTheory.ArithmeticInterpretability.FunctionFieldDeriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/FunctionFieldDeriv.lean) · 13 public theorems · 12 definitions · 1,453 lines

Building on the divisor/height theory in `FunctionFieldOrder.lean`, this module constructs the canonical `F`-derivation `ffDeriv` on a finite separable function field `L / F(X)` over an algebraically closed constant field `F`, derives the Mason–Stothers height bound for `S`-units, and characterizes the kernel of `ffDeriv` in characteristic `0` and characteristic `p > 0`.

**Public declarations** (extracted from source; the module docstring lists none)

`ratFuncDeriv`, `ffDeriv`, `invDeriv`, `IsSUnit`, `exists_mason_stothers_bound`, `ffDeriv_eq_zero_iff_charZero`, `ffDeriv_eq_zero_iff_charP`

**Literature-linked results**

- *theorem, exact match* — Canonical F-derivation on a finite separable function field L/F(X), kernel characterization in zero and prime characteristic, and Mason-Stothers height bound for S-units. (13 declarations; Mason 1984; Stothers 1981; Rosen 2002; Stichtenoth 2009)

**Sources**: [Mason 1984](https://doi.org/10.1017/cbo9780511752490), *Diophantine Equations over Function Fields*; [Rosen 2002](https://doi.org/10.1007/978-1-4757-6046-0), *Number Theory in Function Fields*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Stothers 1981](https://doi.org/10.1093/qmath/32.3.349), *Polynomial identities and Hauptmoduln*


### First-Order Interpretability of $\mathbb{Z}$ in Positive-Characteristic Function-Field Orders

`PaperLib.NumberTheory.ArithmeticInterpretability.FunctionFieldInterp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/FunctionFieldInterp.lean) · 1 public theorems · 0 definitions · 835 lines

This module completes the positive-characteristic branch of the Aschenbrenner–Khélif–Naziazeno–Scanlon theorem: for every prime $p$ and every commutative integral domain $S$ that is finite over $\mathbb{F}_p[t]$ via an injective homomorphism $\mathbb{F}_p[t] \hookrightarrow S$, the ring of integers $\mathbb{Z}$ is interpretable with parameters in $S$ in `FirstOrder.Language.ring`.

**Main declarations**

- `FirstOrder.Ring.interpretable_int_of_finite_over_poly_zmod`

**Literature-linked results**

- *theorem, exact match* — Positive-characteristic branch of the AKNS theorem: parameterized first-order interpretability of Z in any domain finite over F_p[t]. (1 declaration; Aschenbrenner, Khélif, Naziazeno & Scanlon 2020; Shlapentokh 2000; Rumely 1980; Rosen 2002)

**Sources**: [Rosen 2002](https://doi.org/10.1007/978-1-4757-6046-0), *Number Theory in Function Fields*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Aschenbrenner, Khélif, Naziazeno & Scanlon 2020](https://doi.org/10.1093/imrn/rny023), *The Logical Complexity of Finitely Generated Commutative Rings*; [Shlapentokh 2000](https://doi.org/10.1215/s0012-7094-00-10115-9), *Defining integrality at prime sets of high density in number fields*; [Rumely 1980](https://doi.org/10.1090/s0002-9947-1980-0583852-6), *Undecidability and definability for the theory of global fields*


### Valuation Orders, Product Formula, and Height on Function Fields

`PaperLib.NumberTheory.ArithmeticInterpretability.FunctionFieldOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/FunctionFieldOrder.lean) · 65 public theorems · 12 definitions · 1,491 lines

Flags: 4 formalization caveats

Given an algebraically closed base field `F` and a finite separable function field `L / F(X)`, this file establishes:

- the inversion automorphism `invEquiv : F⟮X⟯ ≃ₐ[F] F⟮X⟯` sending `X ↦ X⁻¹` and its twisted field `InvField F L`;
- additive finite orders `ordFin` and infinite orders `ordInf` over the finite set `infPlaces`;
- the product formula `sum_ordFin_add_sum_ordInf_eq_zero` via relative ideal norms;
- the constant characterization `mem_range_algebraMap_of_ord_nonneg`;
- the height `ffHeight` and its basic functorial properties (`ffHeight_sub_const`, `ffHeight_mul_le`, `ffHeight_pow`, `ffHeight_eq_zero_iff`).

**Public declarations** (extracted from source; the module docstring lists none)

`invPolyHom`, `invEquiv`, `vX`, `ordX`, `ordFin`, `placesOverX`, `sum_ordFin_eq_intDegree`, `sum_placesOverX_eq_ordX`, `InvField`, `invFieldEquiv`, `infPlaces`, `ordInf`, `sum_ordFin_add_sum_ordInf_eq_zero`, `mem_range_algebraMap_of_ord_nonneg`, `ffHeight`, `ffHeight_eq_sum_pos`, `ffHeight_eq_zero_iff`

**Literature-linked results**

- *theorem, exact match* — Inversion automorphism X ↦ X⁻¹, finite and infinite discrete valuation orders, global product formula, and function-field height. (65 declarations; Rosen 2002; Stichtenoth 2009; Mason 1984; Bombieri & Gubler 2001)

**Sources**: [Rosen 2002](https://doi.org/10.1007/978-1-4757-6046-0), *Number Theory in Function Fields*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Mason 1984](https://doi.org/10.1017/cbo9780511752490), *Diophantine Equations over Function Fields*


### Quadratic Extensions and Infinity-Place Coefficients in Function Fields

`PaperLib.NumberTheory.ArithmeticInterpretability.FunctionFieldQuad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/FunctionFieldQuad.lean) · 22 public theorems · 4 definitions · 1,114 lines

Given a finite extension $K / \mathbb{F}_p(t)$ ($p$ prime), this module constructs the quadratic extension $L = K(\theta)$ defined by $X^2 + a X + b$ with involution $\sigma(\theta) = -a - \theta$ and the $\mathcal{O}_K$-order $\mathcal{O}_K[\theta]$, and selects coefficients $a, b \in \mathcal{O}_K = \mathrm{integralClosure}(\mathbb{F}_p[t], K)$ together with a chosen place $v_1 \mid \infty$ of $K$ such that $v_1(b / a^2) < 1$ while $v(a)^2 < v(b)$ with odd valuation $v(b)$ at every other place $v \mid \infty$ of $K$.

**Main declarations**

- `FirstOrder.Ring.quadPoly`, `FirstOrder.Ring.quadInvolution`
- `FirstOrder.Ring.quadSubring`, `FirstOrder.Ring.quadSubring_basis_bijective`
- `FirstOrder.Ring.exists_inf_place`, `FirstOrder.Ring.exists_quad_coeffs`

**Literature-linked results**

- *theorem, close match* — Quadratic polynomials X² + aX + b over function-field orders, involution automorphisms, and coefficient selection controlling infinity places. (22 declarations; Rosen 2002; Stichtenoth 2009; Aschenbrenner, Khélif, Naziazeno & Scanlon 2020)

**Sources**: [Rosen 2002](https://doi.org/10.1007/978-1-4757-6046-0), *Number Theory in Function Fields*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Aschenbrenner, Khélif, Naziazeno & Scanlon 2020](https://doi.org/10.1093/imrn/rny023), *The Logical Complexity of Finitely Generated Commutative Rings*


### Splitting and Ramification of Infinity Places in Function-Field Quadratic Extensions

`PaperLib.NumberTheory.ArithmeticInterpretability.FunctionFieldSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/FunctionFieldSplit.lean) · 3 public theorems · 1 definitions · 762 lines

Given a finite extension $K / \mathbb{F}_p(t)$ ($p$ prime) and quadratic coefficients $a, b \in \mathcal{O}_K = \mathrm{integralClosure}(\mathbb{F}_p[t], K)$ produced by `FirstOrder.Ring.exists_quad_coeffs`, this module proves that in the quadratic extension $L = K(\theta)$ ($\theta^2 + a\theta + b = 0$) with involution $\sigma(\theta) = -a - \theta$:

- the distinguished infinity place $v_1$ of $K$ splits into two distinct infinity places $w_1 \neq w_1'$ of $L$ swapped by $\sigma$ (with equal ramification indices and inertia degrees over $\mathbb{F}_p[t^{-1}]$);
- every other infinity place $w$ of $L$ is fixed by $\sigma$, i.e., $w(\sigma(x)) = w(x)$ for all $x \in L$.

**Main declarations**

- `FirstOrder.Ring.prime_span_infPolyUInf`
- `FirstOrder.Ring.cardQuot_span_infPolyUInf_eq`
- `FirstOrder.Ring.exists_split_inf_places_of_quad_coeffs`

**Literature-linked results**

- *theorem, close match* — Splitting of a distinguished infinity place and fixing of remaining infinity places in quadratic extensions of global function fields. (3 declarations; Rosen 2002; Stichtenoth 2009; Neukirch 1999)

**Sources**: [Rosen 2002](https://doi.org/10.1007/978-1-4757-6046-0), *Number Theory in Function Fields*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Function-Field Pair `S`-Unit Finiteness and General Domain Reduction

`PaperLib.NumberTheory.ArithmeticInterpretability.FunctionFieldUnit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/FunctionFieldUnit.lean) · 2 public theorems · 0 definitions · 823 lines

Building on `FunctionFieldDeriv.lean`, this module establishes finiteness of pair `S`-unit equations on finite separable function fields `L / F(X)` (`finite_pair_sunit_of_L`) and deduces pair unit divisor finiteness for arbitrary finitely generated integral domains containing a transcendental element (`finite_pair_sub_one_dvd_of_transcendental`).

**Public declarations** (extracted from source; the module docstring lists none)

`finite_pair_sunit_of_L`, `finite_pair_sub_one_dvd_of_transcendental`

**Literature-linked results**

- *theorem, exact match* — Finiteness of pair S-unit equations over separable function fields and pair unit-divisor finiteness in finitely generated domains with a transcendental element. (2 declarations; Mason 1984; Evertse & Győry 2015; Rosen 2002)

**Sources**: [Mason 1984](https://doi.org/10.1017/cbo9780511752490), *Diophantine Equations over Function Fields*; [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*; [Rosen 2002](https://doi.org/10.1007/978-1-4757-6046-0), *Number Theory in Function Fields*


### Norm-One Units of Rank One in Function-Field Quadratic Orders

`PaperLib.NumberTheory.ArithmeticInterpretability.FunctionFieldUnits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/FunctionFieldUnits.lean) · 1 public theorems · 0 definitions · 1,337 lines

Given a quadratic extension $L = K(\theta)$ of a function field $K / \mathbb{F}_p(t)$ ($p$ prime) with involution $\sigma(\theta) = -a - \theta$ ($a, b \in \mathcal{O}_K$) splitting a single infinity place $v_1$ into $w_1 \neq w_1'$ (with equal ramification indices and inertia degrees over $\mathbb{F}_p[t^{-1}]$) and fixing all other infinity places of $L$, this module proves that the norm-one unit group $$U_1 = \{ u \in \mathcal{O}_K[\theta]^\times : u \cdot \sigma(u) = 1 \}$$ has rank $1$:

- the valuation homomorphism $u \mapsto w_1(u)$ has finite kernel $K_{\mathrm{tors}}$;
- by an elementary pigeonhole argument on bounded-degree $\mathbb{F}_p[t]$-combinations of a basis of $\mathcal{O}_K[\theta]$, there exists $u \in U_1$ with $w_1(u) > 1$;
- hence there exist $\varepsilon_1 \in U_1$ with $w_1(\varepsilon_1) > 1$ and $q_{\mathrm{tors}} > 0$ such that for every multiple $M$ of $q_{\mathrm{tors}}$, the set of $M$-th powers of norm-one elements of $\mathcal{O}_K[\theta]$ equals $\langle \varepsilon_1^M \rangle$.

**Main declarations**

- `FirstOrder.Ring.exists_fundamental_normOne_unit`

**Literature-linked results**

- *theorem, exact match* — Dirichlet unit-theorem rank-one existence of a fundamental norm-one unit in a function-field quadratic order splitting a single infinity place. (1 declaration; Rosen 2002; Stichtenoth 2009; Evertse & Győry 2015; Aschenbrenner, Khélif, Naziazeno & Scanlon 2020)

**Sources**: [Rosen 2002](https://doi.org/10.1007/978-1-4757-6046-0), *Number Theory in Function Fields*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*; [Aschenbrenner, Khélif, Naziazeno & Scanlon 2020](https://doi.org/10.1093/imrn/rny023), *The Logical Complexity of Finitely Generated Commutative Rings*


### General Group/Ring Interpretability Helpers and Finite-Index Nilpotent Subgroups

`PaperLib.NumberTheory.ArithmeticInterpretability.GroupInterp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/GroupInterp.lean) · 18 public theorems · 6 definitions · 1,131 lines

This module provides (under standard Lean axioms) first-order interpretability helpers and the first reduction step for finitely generated virtually nilpotent groups:

1. General interpretability lemmas (`interpretable_subgroup_of_definable`, `interpretable_quotient_of_definable`, `interpretable_ring_quotient_of_annihilator`).
2. Cyclic normal series for finitely generated nilpotent groups (`hasCyclicNormalSeries_of_fg_nilpotent`), implying that every subgroup of a finitely generated nilpotent group is finitely generated (`subgroup_fg_of_fg_nilpotent`).
3. Definability of a finite-index normal nilpotent subgroup `N₀ ⊴ G` as a finite union of cosets of products of `m`-th powers (`exists_definable_normal_nilpotent_finiteIndex`).

**Public declarations** (extracted from source; the module docstring lists none)

`groupConstTerm`, `substGroupFormula1`, `realize_substGroupFormula1_iff`, `listProdGroupTerm`, `interpretable_subgroup_of_definable`, `interpretable_quotient_of_definable`, `ringAnnIdeal`, `ringSingletonTerm`, `interpretable_ring_quotient_of_annihilator`, `HasCyclicNormalSeries`, `hasCyclicNormalSeries_of_fg_nilpotent`, `subgroup_fg_of_hasCyclicNormalSeries`, `subgroup_fg_of_fg_nilpotent`, `exists_definable_normal_nilpotent_finiteIndex`

**Literature-linked results**

- *theorem, close match* — Definable subgroup and quotient interpretability lemmas, ring annihilator quotients, and cyclic normal series for finitely generated nilpotent groups. (18 declarations; Hodges 1993; Segal 1983; Lennox & Robinson 2004; Noskov 1984)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [Lennox & Robinson 2004](https://doi.org/10.1093/acprof:oso/9780198507284.001.0001), *The Theory of Infinite Soluble Groups*; [Noskov 1984](https://doi.org/10.1070/im1984v022n03abeh001453), *On the elementary theory of a finitely generated almost solvable group*


### Two-Generator Ideal Formulas and Squarefree Factorization in Dedekind Domains

`PaperLib.NumberTheory.ArithmeticInterpretability.IdealFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/IdealFormula.lean) · 29 public theorems · 17 definitions · 847 lines

This module provides reusable first-order formulas in `Language.ring[[Set.univ]]` over a commutative ring / Dedekind domain `D` for manipulating two-generated ideals `Ideal.span {a, b}`, squarefree ideals avoiding a fixed element `M₀`, and prime-pair bipartite edge formulas:

- `IdealPairTerm`, `idealPairRelabel`, `idealPairSpan`, `varPair`, `applyFormula2`, `applyFormula4`
- `idealMemFormula`, `idealLeFormula`, `idealEqFormula`, `idealNonzeroFormula`, `idealMemMulFormula`, `idealMulFormula`, `idealCoprimeFormula`, `idealPrimeFormula`
- `GoodSqFree`, `sqFreeGoodFormula`, `edgeFormula`, and their realization characterizations together with finite bipartite ideal realization (`exists_ideal_realizing_bipartite`).

**Main declarations**

- `FirstOrder.Ring.IdealPairTerm`, `FirstOrder.Ring.idealPairRelabel`, `FirstOrder.Ring.idealPairSpan`, `FirstOrder.Ring.varPair`, `FirstOrder.Ring.applyFormula2`, `FirstOrder.Ring.applyFormula4`
- `FirstOrder.Ring.idealMemFormula`, `FirstOrder.Ring.idealLeFormula`, `FirstOrder.Ring.idealEqFormula`, `FirstOrder.Ring.idealNonzeroFormula`, `FirstOrder.Ring.idealMemMulFormula`, `FirstOrder.Ring.idealMulFormula`, `FirstOrder.Ring.idealCoprimeFormula`, `FirstOrder.Ring.idealPrimeFormula`
- `FirstOrder.Ring.GoodSqFree`, `FirstOrder.Ring.sqFreeGoodFormula`, `FirstOrder.Ring.edgeFormula`, `FirstOrder.Ring.exists_ideal_realizing_bipartite`

**Literature-linked results**

- *theorem, close match* — First-order ring formulas encoding membership, containment, multiplication, coprimality, primality, and squarefree factorization of two-generated ideals in Dedekind domains. (29 declarations; Aschenbrenner, Khélif, Naziazeno & Scanlon 2020; Rumely 1980; Neukirch 1999; Hodges 1993)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Aschenbrenner, Khélif, Naziazeno & Scanlon 2020](https://doi.org/10.1093/imrn/rny023), *The Logical Complexity of Finitely Generated Commutative Rings*; [Rumely 1980](https://doi.org/10.1090/s0002-9947-1980-0583852-6), *Undecidability and definability for the theory of global fields*


### Injective First-Order Interpretability and Isomorphism Invariance

`PaperLib.NumberTheory.ArithmeticInterpretability.InjectiveInterpretation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/InjectiveInterpretation.lean) · 56 public theorems · 6 definitions · 710 lines

This module develops injective first-order interpretability between model-theoretic structures and its invariance under first-order, ring, and group isomorphisms:

1. Injective first-order interpretability predicates (`FirstOrder.Language.IsInjectiveInterpretableIn`, `FirstOrder.Language.InjectiveEmptyInterpretable`, `FirstOrder.Language.InjectiveInterpretable`), reflexivity, parameter monotonicity, forgetful bridges to ordinary interpretability, and closure under parameter-free and parameterized composition of interpretations.
2. Pushforward of formulas with parameters (`FirstOrder.Language.mapWithConstantsFormula`), source and target isomorphism transport of interpretations (`FirstOrder.Language.Interpretation.mapSourceEquiv`, `FirstOrder.Language.Interpretation.mapTargetEquiv`), and isomorphism invariance of `EmptyInterpretable`, `Interpretable`, `InjectiveEmptyInterpretable`, and `InjectiveInterpretable`.
3. Canonical first-order equivalence `MulEquiv.groupLanguageEquiv` for `FirstOrder.Language.group`, isomorphism transfer for rings and groups (`FirstOrder.Ring.injectiveEmptyInterpretable_congr`, `FirstOrder.Ring.interpretable_congr`, `FirstOrder.Ring.interpretable_group_congr`, `FirstOrder.Ring.injectiveInterpretable_group_congr`), and positive and negative non-vacuity witnesses on nontrivial ring structures (`ℤ` and `ZMod 2`).

**Main declarations**

- `FirstOrder.Language.IsInjectiveInterpretableIn`, `FirstOrder.Language.InjectiveEmptyInterpretable`, `FirstOrder.Language.InjectiveInterpretable`: injective first-order interpretability over a parameter set, without parameters, and with parameters.
- `FirstOrder.Language.mapWithConstantsFormula`, `FirstOrder.Language.Interpretation.mapSourceEquiv`, `FirstOrder.Language.Interpretation.mapTargetEquiv`: parameter pushforward of formulas and isomorphism transport of interpretations on source and target structures.
- `FirstOrder.Language.EmptyInterpretable.congr`, `FirstOrder.Language.Interpretable.congr`, `FirstOrder.Language.InjectiveEmptyInterpretable.congr`, `FirstOrder.Language.InjectiveInterpretable.congr`: isomorphism invariance of first-order interpretability predicates.
- `FirstOrder.Ring.injectiveEmptyInterpretable_congr`, `FirstOrder.Ring.interpretable_congr`, `FirstOrder.Ring.interpretable_group_congr`, `FirstOrder.Ring.injectiveInterpretable_group_congr`: ring and group isomorphism invariance.

**Literature-linked results**

- *theorem, exact match* — Injective parameter-free and parameterized first-order interpretability between structures and invariance under first-order, ring, and group isomorphisms. (56 declarations; Hodges 1993; Marker 2002; Tent & Ziegler 2012)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory: An Introduction*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Aschenbrenner–Khélif–Naziazeno–Scanlon Integral-Domain Interpretability Theorem

`PaperLib.NumberTheory.ArithmeticInterpretability.IntegralDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/IntegralDomain.lean) · 15 public theorems · 0 definitions · 275 lines

This module proves the Aschenbrenner–Khélif–Naziazeno–Scanlon (AKNS) theorem on first-order interpretability of the ring of integers $\mathbb{Z}$ (`FirstOrder.Language.ring`) in every infinite finitely generated commutative integral domain under standard Lean axioms, and derives its unconditional consequences across independent universes:

- arbitrary infinite finitely generated commutative integral domains (`IsFinitelyGeneratedRing R` and `Algebra.FiniteType ℤ R`), including characteristic-zero domains and rings of algebraic integers `NumberField.RingOfIntegers K`;
- univariate polynomial rings `Polynomial R` (in particular `Polynomial (ZMod p)` for prime $p$ and characteristic-$2$ `Polynomial (ZMod 2)`), multivariate polynomial rings `MvPolynomial (Fin n) R` for $n > 0$, and infinite prime quotients `R ⧸ P`;
- the exact dichotomy characterizing interpretability of $\mathbb{Z}$ in a finitely generated commutative integral domain $R$ by `Infinite R` (and its finiteness contrapositive);
- transitive transfer of interpretability from $\mathbb{Z}$ to any infinite finitely generated commutative integral domain $R$, including all finitely generated free $\mathbb{Z}$-algebras and rings of algebraic integers `NumberField.RingOfIntegers K`.

**Main declarations**

- Main theorem:
- `aschenbrennerKhelifNaziazenoScanlon_fg_domain_int`
- Unconditional consequences:
- `interpretable_int_of_fg_domain`
- `interpretable_int_of_finiteType_int_domain`
- `interpretable_int_of_fg_domain_charZero`
- `interpretable_int_ringOfIntegers_of_fg_domain`
- `interpretable_int_polynomial_of_fg_domain`
- `interpretable_int_polynomial_zmod`
- `interpretable_int_polynomial_zmod_two`
- `interpretable_int_mvPolynomial_of_fg_domain`
- `interpretable_int_quotient_prime`
- `interpretable_int_of_fg_domain_iff_infinite`
- `finite_of_not_interpretable_int_fg_domain`
- `interpretable_of_interpretable_int_fg_domain`
- `interpretable_free_finite_ring_of_fg_domain`
- `interpretable_ringOfIntegers_of_fg_domain`

**Literature-linked results**

- *theorem, exact match* — Interpretability of the ring of integers Z in infinite finitely generated commutative integral domains across arbitrary universes, polynomial rings, and prime quotients. (15 declarations; Khelif 2007; Pop 2002; Rumely 1980; Robinson 1959)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra: with a View Toward Algebraic Geometry*; [Khelif 2007](https://doi.org/10.1016/j.crma.2007.06.003), *Bi-interprétabilité et structures QFA : étude de groupes résolubles et des anneaux commutatifs*; [Pop 2002](https://doi.org/10.1007/s00222-002-0238-7), *Elementary equivalence versus isomorphism*; [Rumely 1980](https://doi.org/10.1090/s0002-9947-1980-0583852-6), *Undecidability and definability for the theory of global fields*; [Robinson 1959](https://doi.org/10.1090/s0002-9939-1959-0112842-7), *The undecidability of algebraic rings and fields*


### First-Order Interpretation of `ℤ` in Finitely Generated Metabelian Groups

`PaperLib.NumberTheory.ArithmeticInterpretability.MetabelianInt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/MetabelianInt.lean) · 1 public theorems · 14 definitions · 1,162 lines

This module proves Noskov's interpretability theorem for finitely generated metabelian groups (`Group.interpretable_int_of_fg_metabelian`): every finitely generated group `G` whose commutator subgroup `commutator G` is abelian (`IsMulCommutative (commutator G)`) and which is not virtually abelian interprets the ring of integers `(Language.ring, ℤ)` with parameters in `(Language.group, G)`.

**Public declarations** (extracted from source; the module docstring lists none)

`interpretable_int_of_fg_metabelian`

**Literature-linked results**

- *theorem, exact match* — Noskov's interpretability theorem for finitely generated metabelian groups that are not virtually abelian. (1 declaration; Noskov 1984; Khelif 2007; Lennox & Robinson 2004)

**Sources**: [Lennox & Robinson 2004](https://doi.org/10.1093/acprof:oso/9780198507284.001.0001), *The Theory of Infinite Soluble Groups*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Noskov 1984](https://doi.org/10.1070/im1984v022n03abeh001453), *On the elementary theory of a finitely generated almost solvable group*; [Khelif 2007](https://doi.org/10.1016/j.crma.2007.06.003), *Bi-interprétabilité et structures QFA : étude de groupes résolubles et des anneaux commutatifs*


### First-Order Interpretation of `ℤ` from a Definable Faithful Module Action

`PaperLib.NumberTheory.ArithmeticInterpretability.ModuleActionInt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/ModuleActionInt.lean) · 3 public theorems · 10 definitions · 1,227 lines

This module establishes the core uniform model-theoretic engine for Case 2 of Noskov's solvable group interpretability theorem, working identically in characteristic `0` and characteristic `p > 0` and for arbitrary finite-rank finitely generated acting groups `T ≤ Dˣ`:

1. **Uniform Pair-Divisor Finiteness** (`exists_infiniteOrder_finite_pair_sub_one_dvd`): For any finitely generated integral domain `D` generated as a subring by a finite subset `s₀` contained in a finitely generated infinite subgroup `T ≤ Dˣ`, there exists an infinite-order element `u ∈ T` such that for every nonzero `M ∈ D`, only finitely many `t ∈ T` satisfy both `(t - 1) ∣ M` and `(t * u - 1) ∣ M`.
- If some generator in `s₀` is transcendental over the prime field (`ℚ` or `ZMod p`), it gives `u` directly via `FunctionField.finite_pair_sub_one_dvd_of_transcendental`.
- Otherwise `FractionRing D` is a finite extension of the prime field; in char `p` this forces `D` to be finite (contradicting `Infinite T`), and in char `0` `FractionRing D` is a number field so `SUnitFiniteness.finite_sub_one_dvd_sinteger` applies.
2. **Linear Functional Separation** (`exists_linearMap_ne_zero`): For any finitely generated torsion-free module `M` over an integral domain `D` and any nonzero `a ∈ M`, there exists a `D`-linear map `f : M →ₗ[D] D` with `f a ≠ 0`.
3. **Garbage-Free Exact Arithmetic-Progression Coding** (`interpretable_int_of_definable_module_action`): Given a group `G`, a definable nonzero finitely generated `D`-torsion-free `D`-module section `e : M ↪ G`, and a surjective homomorphism `π : G →* T` realizing conjugation on `e(M)`, the 4-parameter definable finite sets $$U(a_1, a_2, a_3, s) = \{t \in T \mid t, t u \in F(a_1) \wedge t s \in F(a_2) \wedge t s u \in F(a_3)\}$$ realize exact geometric progressions `{x^1, ..., x^k}` with zero extraneous elements for every `x = u^m` (`m ≥ 1`) and `k ≥ 1`. This defines the cyclic subgroup `⟨u⟩ ⊆ T` and divisibility on exponents in `G / ker π`, hence interprets `(Language.ring, ℤ)` in `G` via oblong integers.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_infiniteOrder_finite_pair_sub_one_dvd`, `exists_linearMap_ne_zero`, `interpretable_int_of_definable_module_action`

**Literature-linked results**

- *theorem, close match* — Uniform pair-divisor finiteness and interpretation of Z from a definable faithful module action in arbitrary characteristic. (3 declarations; Noskov 1984; Evertse & Győry 2015; Lennox & Robinson 2004)

**Sources**: [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*; [Lennox & Robinson 2004](https://doi.org/10.1093/acprof:oso/9780198507284.001.0001), *The Theory of Infinite Soluble Groups*; [Noskov 1984](https://doi.org/10.1070/im1984v022n03abeh001453), *On the elementary theory of a finitely generated almost solvable group*


### Definable Nilpotent Torsion-Free 2-Step Quotients

`PaperLib.NumberTheory.ArithmeticInterpretability.NilpotentQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/NilpotentQuotient.lean) · 8 public theorems · 1 definitions · 823 lines

This module implements Steps 2 and 3 of the reduction under standard Lean axioms for finitely generated virtually nilpotent non-virtually-abelian groups:

1. Finiteness and `∅`-definability of the torsion subgroup `τ(N)` of any finitely generated nilpotent group via `MonoidHom.transferCenterPow` (`exists_finite_torsionSubgroup_of_fg_nilpotent`).
2. Unique roots in torsion-free nilpotent groups (`eq_of_pow_eq_of_torsionFree_nilpotent`), yielding a `0`-interpretable finitely generated torsion-free 2-step nilpotent non-abelian quotient `Q` (`exists_interpretable_twoStep_torsionFree_nonAbelian`).

**Public declarations** (extracted from source; the module docstring lists none)

`exists_finite_torsionSubgroup_of_fg_nilpotent`, `exists_interpretable_torsionFree_nonAbelian_nilpotent`, `eq_of_pow_eq_of_torsionFree_nilpotent`, `torsionFree_quotient_upperCentralSeries`, `upperCentralFormula`, `realize_upperCentralFormula_iff`, `exists_interpretable_twoStep_torsionFree_nonAbelian`

**Literature-linked results**

- *theorem, close match* — Finiteness and parameter-free definability of torsion subgroups in finitely generated nilpotent groups and reduction to torsion-free two-step nilpotent quotients. (8 declarations; Segal 1983; Robinson 1996; Mal′cev 1965; Hodges 1993)

**Sources**: [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Mal′cev 1965](https://doi.org/10.1090/trans2/045/14), *On a correspondence between rings and groups*


### Noskov's Solvable Group Arithmetic Interpretability Theorem and Consequences

`PaperLib.NumberTheory.ArithmeticInterpretability.Noskov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/Noskov.lean) · 12 public theorems · 0 definitions · 229 lines

This module proves G. A. Noskov's 1983 arithmetic interpretability theorem for finitely generated non-virtually-abelian solvable groups under standard Lean axioms (`noskov_solvable_group_int`), and derives its unconditional consequences across arbitrary universes, transitivity transfers, finite-rank free $\mathbb{Z}$-rings, rings of algebraic integers, non-virtually-abelian subgroups, injective and surjective group homomorphisms, and direct products.

**Main declarations**

- Main theorem:
- `noskov_solvable_group_int`
- Unconditional consequences:
- `interpretable_int_of_fg_solvable_not_virtuallyAbelian`
- `isVirtuallyAbelian_of_not_interpretable_int`
- `isVirtuallyAbelian_or_interpretable_int`
- `interpretable_of_interpretable_int_solvable_group`
- `interpretable_free_finite_ring_of_fg_solvable`
- `interpretable_ringOfIntegers_of_fg_solvable`
- `interpretable_int_of_subgroup_not_virtuallyAbelian`
- `interpretable_int_of_injective_not_virtuallyAbelian`
- `interpretable_int_of_surjective_not_virtuallyAbelian`
- `interpretable_int_prod_left`
- `interpretable_int_prod_right`

**Literature-linked results**

- *theorem, exact match* — Noskov's theorem interpreting Z in every finitely generated non-virtually-abelian solvable group, with universe-polymorphic and transitivity corollaries. (12 declarations; Noskov 1984; Khelif 2007; Lennox & Robinson 2004; Hodges 1993)

**Sources**: [Lennox & Robinson 2004](https://doi.org/10.1093/acprof:oso/9780198507284.001.0001), *The Theory of Infinite Soluble Groups*; [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Noskov 1984](https://doi.org/10.1070/im1984v022n03abeh001453), *On the elementary theory of a finitely generated almost solvable group*; [Khelif 2007](https://doi.org/10.1016/j.crma.2007.06.003), *Bi-interprétabilité et structures QFA : étude de groupes résolubles et des anneaux commutatifs*


### Interpreting `ℤ` in Localizations of Number-Field Rings of Integers

`PaperLib.NumberTheory.ArithmeticInterpretability.NumberFieldInterp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/NumberFieldInterp.lean) · 1 public theorems · 2 definitions · 1,387 lines

This module proves that for any number field `K` and any nonzero algebraic integer `b : 𝓞 K`, the ring `ℤ` is first-order interpretable (with parameters) in `Localization.Away b`.

**Main declarations**

- `FirstOrder.Ring.interpretable_int_localization_ringOfIntegers`: interprets `ℤ` with parameters in `Localization.Away b` for every number field `K` and nonzero `b : 𝓞 K`.

**Literature-linked results**

- *theorem, exact match* — Characteristic-zero branch of the AKNS theorem: parameterized interpretability of Z in Localization.Away b for nonzero algebraic integers b. (1 declaration; Aschenbrenner, Khélif, Naziazeno & Scanlon 2020; Rumely 1980; Shlapentokh 2000; Neukirch 1999)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Aschenbrenner, Khélif, Naziazeno & Scanlon 2020](https://doi.org/10.1093/imrn/rny023), *The Logical Complexity of Finitely Generated Commutative Rings*; [Rumely 1980](https://doi.org/10.1090/s0002-9947-1980-0583852-6), *Undecidability and definability for the theory of global fields*; [Shlapentokh 2000](https://doi.org/10.1215/s0012-7094-00-10115-9), *Defining integrality at prime sets of high density in number fields*


### Multi-Quadratic Kummer Theory and Chebotarev Prime Realization

`PaperLib.NumberTheory.ArithmeticInterpretability.NumberFieldKummer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/NumberFieldKummer.lean) · 1 public theorems · 0 definitions · 646 lines

This module proves the Kummer-theoretic and Chebotarev density step used to interpret `ℤ` in localizations of rings of integers of number fields: given a finite set of nonzero algebraic integers `W` and a finite family `π : α → 𝓞 K` independent modulo squares over `W`, there exist primes `𝔮` of `𝓞 K` avoiding any prescribed finite set of primes such that every element of `W` is a square modulo `𝔮` and each `π i` has a prescribed quadratic residue character modulo `𝔮`.

**Main declarations**

- `NumberField.exists_prime_quadRes_spec`: realizes any prescribed quadratic residue pattern on a finite family of algebraic integers independent modulo squares over a finite auxiliary set `W`, via Kummer theory in a multiquadratic splitting field and the Chebotarev density theorem.

**Literature-linked results**

- *theorem, exact match* — Existence of primes in a number field realizing prescribed quadratic residue behaviors via multi-quadratic Kummer theory and Chebotarev's density theorem. (1 declaration; Tschebotareff 1926; Neukirch 1999; Lang 1994; Aschenbrenner, Khélif, Naziazeno & Scanlon 2020)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Lang 1994](https://doi.org/10.1007/978-1-4612-0853-2), *Algebraic Number Theory*; [Tschebotareff 1926](https://doi.org/10.1007/bf01206606), *Die Bestimmung der Dichtigkeit einer Menge von Primzahlen, welche zu einer gegebenen Substitutionsklasse gehören*; [Aschenbrenner, Khélif, Naziazeno & Scanlon 2020](https://doi.org/10.1093/imrn/rny023), *The Logical Complexity of Finitely Generated Commutative Rings*


### Parameter-Free Arithmetic Interpretability in Orders of Number Fields

`PaperLib.NumberTheory.ArithmeticInterpretability.NumberOrderInt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/NumberOrderInt.lean) · 3 public theorems · 6 definitions · 608 lines

Using the unconditional double-divisor finiteness theorem `finite_add_one_and_add_two_dvd` from `SUnitFiniteness.lean`, this module proves that for any commutative ring `R` admitting an injective ring homomorphism `ι : R →+* 𝓞 K` into the ring of integers of a number field `K`, the ring of integers `ℤ` is injectively `∅`-interpretable (and in particular interpretable with parameters) in `R` in `FirstOrder.Language.ring`.

**Public declarations** (extracted from source; the module docstring lists none)

`injectiveEmptyInterpretable_int_of_injective_ringOfIntegers`, `interpretable_int_of_injective_ringOfIntegers`, `interpretable_int_of_subring_ringOfIntegers`

**Literature-linked results**

- *theorem, exact match* — Injective parameter-free interpretability of Z in any commutative ring embedding into the ring of integers of a number field via double-divisor finiteness. (3 declarations; Robinson 1959; Evertse & Győry 2015; Neukirch 1999)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*; [Robinson 1959](https://doi.org/10.1090/s0002-9939-1959-0112842-7), *The undecidability of algebraic rings and fields*


### Archimedean and Non-Archimedean Padé Approximation Bounds for `(1 - z)^{1/5}`

`PaperLib.NumberTheory.ArithmeticInterpretability.PadeApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/PadeApprox.lean) · 9 public theorems · 1 definitions · 1,186 lines

Derives unified archimedean (`ℂ`) and non-archimedean (ultrametric `AbsoluteValue`) approximation bounds for the explicit integer Padé polynomials constructed in `PadeIdentity`, using only the finite truncation polynomial `truncFifth (2 * r) ∈ ℚ[z]`.

**Public declarations** (extracted from source; the module docstring lists none)

`pade_approx_archimedean`, `pade_approx_nonarchimedean`

**Literature-linked results**

- *theorem, exact match* — Coefficient bounds and archimedean/ultrametric approximation inequalities for explicit hypergeometric Padé approximants to (1 - z)^(1/5). (9 declarations; Baker 1964; Thue 1909; Siegel 1921; Bombieri & Gubler 2001)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Lang 1983](https://doi.org/10.1007/978-1-4757-1810-2), *Fundamentals of Diophantine Geometry*; [Baker 1964](https://doi.org/10.1112/plms/s3-14.3.385), *Rational Approximations to Certain Algebraic Numbers*; [Thue 1909](https://doi.org/10.1515/crll.1909.135.284), *Über Annäherungswerte algebraischer Zahlen*; [Siegel 1921](https://doi.org/10.1007/bf01211608), *Approximation algebraischer Zahlen*


### Explicit Hypergeometric Padé Polynomials and Wronskian for `(1 - z)^{1/5}`

`PaperLib.NumberTheory.ArithmeticInterpretability.PadeIdentity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/PadeIdentity.lean) · 32 public theorems · 9 definitions · 1,338 lines

Constructs explicit integer Padé approximants `padePolyP r, padePolyQ r ∈ ℤ[z]` of degree at most `r` for `(1 - z)^{1/5}`, proves 5-adic integrality of their rational binomial coefficients, establishes order-`2r + 1` vanishing via the two-way binomial identity at `2r + 1` integer points, and proves nonvanishing of the Wronskian `p_r(z) q_{r+1}(z) - p_{r+1}(z) q_r(z)`.

**Public declarations** (extracted from source; the module docstring lists none)

`ratChoose`, `polyChoose`, `binomSeries`, `padePCoeff`, `padeQCoeff`, `padePolyP`, `padePolyQ`, `truncFifth`

**Literature-linked results**

- *theorem, exact match* — Hypergeometric Padé polynomials for (1 - z)^(1/5), 5-adic coefficient integrality, vanishing order, and Wronskian nonvanishing. (32 declarations; Baker 1964; Thue 1909; Siegel 1921)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Lang 1983](https://doi.org/10.1007/978-1-4757-1810-2), *Fundamentals of Diophantine Geometry*; [Baker 1964](https://doi.org/10.1112/plms/s3-14.3.385), *Rational Approximations to Certain Algebraic Numbers*; [Thue 1909](https://doi.org/10.1515/crll.1909.135.284), *Über Annäherungswerte algebraischer Zahlen*; [Siegel 1921](https://doi.org/10.1007/bf01211608), *Approximation algebraischer Zahlen*


### First-Order Interpretation of `ℤ` in Dedekind Domains via Prime-Pair Formulas

`PaperLib.NumberTheory.ArithmeticInterpretability.PrimeCardInterp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/PrimeCardInterp.lean) · 1 public theorems · 7 definitions · 1,298 lines

This module constructs a $4$-dimensional parameterized interpretation of `ℤ` in any Dedekind domain `D` equipped with a nonzero element `M₀` avoiding infinitely many height-one primes, a definable family `IsTestPrime` of height-one primes, and a definable binary relation `Rel` between primes avoiding `M₀` and test primes realizing every finite bipartition (`interpretable_int_of_primePairFormula`).

**Main declarations**

- `FirstOrder.Ring.interpretable_int_of_primePairFormula`

**Literature-linked results**

- *theorem, exact match* — Interpretation of Z in a Dedekind domain equipped with a definable prime-pair relation realizing every finite bipartition. (1 declaration; Aschenbrenner, Khélif, Naziazeno & Scanlon 2020; Rumely 1980; Hodges 1993; Neukirch 1999)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Aschenbrenner, Khélif, Naziazeno & Scanlon 2020](https://doi.org/10.1093/imrn/rny023), *The Logical Complexity of Finitely Generated Commutative Rings*; [Rumely 1980](https://doi.org/10.1090/s0002-9947-1980-0583852-6), *Undecidability and definability for the theory of global fields*


### Unconditional Base Cases and Countable Smallness Reductions in Arithmetic Interpretability

`PaperLib.NumberTheory.ArithmeticInterpretability.RingGroupInterpretability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/RingGroupInterpretability.lean) · 10 public theorems · 0 definitions · 175 lines

This module provides shared model-theoretic group structure wrapping, unconditional arithmetic interpretability base cases under standard Lean axioms, and countable small-universe isomorphism reductions for algebraic number fields, finitely generated integral domains, and finitely generated solvable groups:

1. **Scoped First-Order Group Structure**: `instGroupLanguageStructure` wraps `TauCeti.Group.structureOfGroup` inside `PaperLib.NumberTheory.ArithmeticInterpretability` as an `@[instance_reducible]` scoped instance for `FirstOrder.Language.group`.
2. **Unconditional Base Cases**:
- `injectiveEmptyInterpretable_int_ringOfIntegers_rat` and `interpretable_int_ringOfIntegers_rat`: injective $\emptyset$-interpretability and parameterized interpretability of $\mathbb{Z}$ in `NumberField.RingOfIntegers ℚ`.
- `unconditional_polynomial_int_interpretability`: infinitude, finite ring generation, and parameterized interpretability of $\mathbb{Z}$ in `Polynomial ℤ` over `{Polynomial.X}`.
- `BaumslagSolitarOne.isInjectiveInterpretableIn_int_bs1`, `BaumslagSolitarOne.injectiveInterpretable_int_bs1`, `BaumslagSolitarOne.isInjectiveInterpretableIn_ringOfIntegers_bs1`, and `BaumslagSolitarOne.injectiveInterpretable_ringOfIntegers_bs1`: injective parameterized interpretability of $\mathbb{Z}$ and `NumberField.RingOfIntegers K` in `BaumslagSolitarOne k` for every $k > 1$.
3. **Countable Smallness Reductions**:
- `exists_small_numberField_ringEquiv`: ring isomorphism from a universe-`0` algebraic number field `K₀ : Type` to any algebraic number field `K : Type u`.
- `exists_small_fg_domain_ringEquiv`: ring isomorphism from a universe-`0` infinite finitely generated commutative integral domain `R₀ : Type` to any `R : Type u`.
- `exists_small_fg_solvable_mulEquiv`: group isomorphism from a universe-`0` finitely generated non-virtually-abelian solvable group `G₀ : Type` to any `G : Type u`.

**Public declarations** (extracted from source; the module docstring lists none)

`injectiveEmptyInterpretable_int_ringOfIntegers_rat`, `interpretable_int_ringOfIntegers_rat`, `unconditional_polynomial_int_interpretability`, `BaumslagSolitarOne.isInjectiveInterpretableIn_int_bs1`, `BaumslagSolitarOne.injectiveInterpretable_int_bs1`, `BaumslagSolitarOne.isInjectiveInterpretableIn_ringOfIntegers_bs1`, `BaumslagSolitarOne.injectiveInterpretable_ringOfIntegers_bs1`, `exists_small_numberField_ringEquiv`, `exists_small_fg_domain_ringEquiv`, `exists_small_fg_solvable_mulEquiv`

**Literature-linked results**

- *theorem, exact match* — Unconditional base-case interpretability of Z in O_Q and countable smallness isomorphism reduction for algebraic number fields. (3 declarations; Robinson 1959; Neukirch 1999)
- *theorem, exact match* — Unconditional polynomial-ring base case and countable smallness isomorphism reduction for finitely generated commutative integral domains. (2 declarations; Aschenbrenner, Khélif, Naziazeno & Scanlon 2020)
- *theorem, exact match* — Unconditional Baumslag-Solitar interpretability base cases and countable smallness isomorphism reduction for finitely generated non-virtually-abelian solvable groups. (5 declarations; Noskov 1984; Baumslag & Solitar 1962; Hodges 1993)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Robinson 1959](https://doi.org/10.1090/s0002-9939-1959-0112842-7), *The undecidability of algebraic rings and fields*; [Aschenbrenner, Khélif, Naziazeno & Scanlon 2020](https://doi.org/10.1093/imrn/rny023), *The Logical Complexity of Finitely Generated Commutative Rings*; [Noskov 1984](https://doi.org/10.1070/im1984v022n03abeh001453), *On the elementary theory of a finitely generated almost solvable group*; [Baumslag & Solitar 1962](https://doi.org/10.1090/s0002-9904-1962-10745-9), *Some two-generator one-relator non-Hopfian groups*


### Julia Robinson's Number-Field Arithmetic Interpretability Theorems and Consequences

`PaperLib.NumberTheory.ArithmeticInterpretability.Robinson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/Robinson.lean) · 25 public theorems · 0 definitions · 293 lines

This module establishes Julia Robinson's two uniform parameter-free arithmetic interpretability theorems for algebraic number fields and their rings of algebraic integers under standard Lean axioms, and derives their unconditional consequences across independent universes:

1. **Main Number-Field Interpretability Theorems**:
- `juliaRobinson_ringOfIntegers_int`: injective $\emptyset$-interpretability of $\mathbb{Z}$ in `NumberField.RingOfIntegers K` for every algebraic number field `K : Type` (J. Robinson 1959).
- `juliaRobinson_integers_in_numberField`: injective $\emptyset$-interpretability of `NumberField.RingOfIntegers K` in `K` for every algebraic number field `K : Type` (J. Robinson 1959; cf. J. Robinson 1949 for $\mathbb{Z}$ in $\mathbb{Q}$).
2. **Universe-Polymorphic Elimination and Mutual Interpretability**:
- Injective $\emptyset$-interpretability, $\emptyset$-interpretability, and parameterized interpretability of $\mathbb{Z}$ in `NumberField.RingOfIntegers K`, of `NumberField.RingOfIntegers K` in `K`, and of $\mathbb{Z}$ in `K` (and in particular $\mathbb{Z}$ in $\mathbb{Q}$) across arbitrary universes `u` and `v`.
- Mutual injective $\emptyset$-interpretability between rings of algebraic integers `NumberField.RingOfIntegers K` and `NumberField.RingOfIntegers L`, and mutual $\emptyset$-interpretability between arbitrary algebraic number fields `K` and `L`.
- Functorial transfer of injective $\emptyset$-interpretability in $\mathbb{Z}$ (including finitely generated $\mathbb{Z}$-free rings) into `NumberField.RingOfIntegers K` and `K`, and parameterized interpretability of $\mathbb{Z}$ in `Polynomial (NumberField.RingOfIntegers K)` and `Polynomial K`.

**Main declarations**

- Main theorems:
- `juliaRobinson_ringOfIntegers_int`
- `juliaRobinson_integers_in_numberField`
- Unconditional universe-polymorphic consequences:
- `injectiveEmptyInterpretable_int_ringOfIntegers`, `emptyInterpretable_int_ringOfIntegers`, `interpretable_int_ringOfIntegers`
- `injectiveEmptyInterpretable_ringOfIntegers_numberField`, `emptyInterpretable_ringOfIntegers_numberField`, `interpretable_ringOfIntegers_numberField`
- `injectiveEmptyInterpretable_int_numberField`, `emptyInterpretable_int_numberField`, `interpretable_int_numberField`
- `injectiveEmptyInterpretable_int_rat`, `interpretable_int_rat`
- `injectiveEmptyInterpretable_ringOfIntegers_ringOfIntegers`, `injectiveEmptyInterpretable_ringOfIntegers_in_numberField`, `emptyInterpretable_numberField_ringOfIntegers`, `emptyInterpretable_numberField_numberField`, `emptyInterpretable_rat_ringOfIntegers`, `emptyInterpretable_rat_numberField`
- `injectiveEmptyInterpretable_ringOfIntegers_of_free_finite`, `injectiveEmptyInterpretable_numberField_of_free_finite`, `injectiveEmptyInterpretable_of_injectiveEmptyInterpretable_int_ringOfIntegers`, `injectiveEmptyInterpretable_of_injectiveEmptyInterpretable_int_numberField`
- `interpretable_int_polynomial_ringOfIntegers`, `interpretable_int_polynomial_numberField`

**Literature-linked results**

- *theorem, exact match* — Julia Robinson's uniform parameter-free injective interpretability of Z in O_K and of O_K in K for every algebraic number field K, plus universe-polymorphic corollaries. (25 declarations; Robinson 1949; Robinson 1959; Rumely 1980; Poonen 2009)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Robinson 1949](https://doi.org/10.2307/2266510), *Definability and decision problems in arithmetic*; [Robinson 1959](https://doi.org/10.1090/s0002-9939-1959-0112842-7), *The undecidability of algebraic rings and fields*; [Rumely 1980](https://doi.org/10.1090/s0002-9947-1980-0583852-6), *Undecidability and definability for the theory of global fields*; [Poonen 2009](https://doi.org/10.1353/ajm.0.0057), *Characterizing integers among rational numbers with a universal-existential formula*


### Proof of Julia Robinson's Interpretability of $\mathbb{Z}$ in $\mathcal{O}_K$

`PaperLib.NumberTheory.ArithmeticInterpretability.RobinsonIntProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/RobinsonIntProof.lean) · 1 public theorems · 12 definitions · 649 lines

This module proves `juliaRobinson_ringOfIntegers_int_proof`, establishing that for every algebraic number field `K : Type`, the ring of rational integers $\mathbb{Z}$ is injectively $\emptyset$-interpretable in `NumberField.RingOfIntegers K` in `FirstOrder.Language.ring`.

**Public declarations** (extracted from source; the module docstring lists none)

`juliaRobinson_ringOfIntegers_int_proof`

**Literature-linked results**

- *theorem, exact match* — Proof of parameter-free injective interpretability of Z in the ring of integers O_K of every algebraic number field K. (1 declaration; Robinson 1959; Evertse & Győry 2015; Neukirch 1999)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*; [Robinson 1959](https://doi.org/10.1090/s0002-9939-1959-0112842-7), *The undecidability of algebraic rings and fields*


### Proof of Julia Robinson's Definability of Rings of Algebraic Integers in Number Fields

`PaperLib.NumberTheory.ArithmeticInterpretability.RobinsonNFProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/RobinsonNFProof.lean) · 1 public theorems · 12 definitions · 1,137 lines

This module proves `FirstOrder.Ring.injectiveEmptyInterpretable_ringOfIntegers_in_numberField`: for every algebraic number field `K : Type`, its ring of algebraic integers `NumberField.RingOfIntegers K` is injectively $\emptyset$-interpretable in `K` in `FirstOrder.Language.ring`.

**Main declarations**

- `FirstOrder.Ring.injectiveEmptyInterpretable_ringOfIntegers_in_numberField`: injective $\emptyset$-interpretability of `NumberField.RingOfIntegers K` in `K`.

**Literature-linked results**

- *theorem, exact match* — Poonen-Robinson quaternion-trace proof of parameter-free injective interpretability of O_K in every number field K. (1 declaration; Robinson 1959; Poonen 2009; Park 2013; Rumely 1980)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Robinson 1959](https://doi.org/10.1090/s0002-9939-1959-0112842-7), *The undecidability of algebraic rings and fields*; [Poonen 2009](https://doi.org/10.1353/ajm.0.0057), *Characterizing integers among rational numbers with a universal-existential formula*; [Park 2013](https://doi.org/10.4310/mrl.2013.v20.n5.a12), *A universal first-order formula defining the ring of integers in a number field*; [Rumely 1980](https://doi.org/10.1090/s0002-9947-1980-0583852-6), *Undecidability and definability for the theory of global fields*


### Hasse–Minkowski and Quaternion Trace Characterization for Julia Robinson's Theorem

`PaperLib.NumberTheory.ArithmeticInterpretability.RobinsonTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/RobinsonTrace.lean) · 9 public theorems · 3 definitions · 542 lines

This helper module establishes the quadratic-form core of the Poonen–Robinson quaternion-trace proof of Julia Robinson's definability theorem for rings of algebraic integers in number fields:

1. **Hasse–Minkowski in ranks 3, 4, and 5** over every algebraic number field `K : Type`, deduced from `TauCeti`'s quadratic cyclic Hasse norm theorem and quaternary/higher-rank descent.
2. **Totally positive elements (`FirstOrder.Ring.IsTP`)**: characterization of nonzero sums of four squares as elements positive at every real place of `K`.
3. **Quaternion norm-1 trace predicate (`FirstOrder.Ring.QuatTrace`)**: local-global characterization of `t^2 + 4 a b x^2 = 4 + 4 a v^2 + 4 b w^2` in terms of nonsquareness of `t^2 - 4` at the finite places where the Hilbert symbol `(a, b)_v = -1`.

**Main declarations**

- `FirstOrder.Ring.IsTP`, `FirstOrder.Ring.QuatTrace`, `FirstOrder.Ring.QuatDiff`: first-order arithmetic predicates used in the Poonen–Robinson formula.
- `FirstOrder.Ring.isTP_iff_forall_realPlace_pos`: sum-of-four-squares characterization of totally positive elements.
- `FirstOrder.Ring.quatTrace_iff_forall_hilbertSymbol`: local-global characterization of the quaternion norm-1 trace predicate.

**Literature-linked results**

- *theorem, exact match* — Totally positive elements, quaternion-trace predicates, Hilbert-symbol characterization, and Hasse-Minkowski local-global principles in ranks 3, 4, and 5. (9 declarations; O’Meara 1973; Lam 2005; Serre 1973; Poonen 2009)

**Sources**: [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Poonen 2009](https://doi.org/10.1353/ajm.0.0057), *Characterizing integers among rational numbers with a universal-existential formula*; [Robinson 1959](https://doi.org/10.1090/s0002-9939-1959-0112842-7), *The undecidability of algebraic rings and fields*


### Unconditional Two-Term `S`-Unit Equation Finiteness and Divisor Corollaries

`PaperLib.NumberTheory.ArithmeticInterpretability.SUnitFiniteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/SUnitFiniteness.lean) · 3 public theorems · 0 definitions · 256 lines

Building on `finite_fifth_power_sunit_eq` in `SUnitPade.lean`, this module establishes:

1. `finite_two_term_sunit_eq`: for any number field `K`, finitely generated subgroup `Γ ≤ Kˣ`, and nonzero `α, β ∈ K`, the equation `α u + β v = 1` has only finitely many solutions in `Γ × Γ`.
2. `finite_sub_one_dvd_sinteger`: for any finite set `S` of finite places and nonzero `M ∈ K`, only finitely many `S`-units `t` satisfy `(t - 1) ∣ M` in `S.integer K`.
3. `finite_add_one_and_add_two_dvd`: for any nonzero `M ∈ 𝓞 K`, only finitely many `x ∈ 𝓞 K` satisfy both `(1 + x) ∣ M` and `(1 + 2 * x) ∣ M`.

**Public declarations** (extracted from source; the module docstring lists none)

`finite_two_term_sunit_eq`, `finite_sub_one_dvd_sinteger`, `finite_add_one_and_add_two_dvd`

**Literature-linked results**

- *theorem, exact match* — Finiteness of solutions to α u + β v = 1 in a finitely generated subgroup of K× and resulting S-integer and double-divisor finiteness theorems. (3 declarations; Evertse & Győry 2015; Bombieri & Gubler 2001; Siegel 1921)

**Sources**: [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Lang 1983](https://doi.org/10.1007/978-1-4757-1810-2), *Fundamentals of Diophantine Geometry*; [Siegel 1921](https://doi.org/10.1007/bf01211608), *Approximation algebraischer Zahlen*


### Fifth-Power `S`-Unit Equation Finiteness via Padé Approximation

`PaperLib.NumberTheory.ArithmeticInterpretability.SUnitPade` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/SUnitPade.lean) · 1 public theorems · 2 definitions · 1,281 lines

This module proves unconditional finiteness of the fifth-power `S`-unit equation `A * x^5 - B * y^5 = D` over any number field `K` (`finite_fifth_power_sunit_eq`), combining the explicit Padé approximations from `PadeApprox.lean` with Northcott's theorem, the global product formula, compact ball coverings, and finite-place congruence pigeonholing.

**Public declarations** (extracted from source; the module docstring lists none)

`finite_fifth_power_sunit_eq`

**Literature-linked results**

- *theorem, exact match* — Finiteness of fifth-power S-unit equations over number fields via explicit hypergeometric Padé approximations, Northcott's theorem, and the product formula. (1 declaration; Evertse & Győry 2015; Baker 1964; Thue 1909; Bombieri & Gubler 2001)

**Sources**: [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Baker 1964](https://doi.org/10.1112/plms/s3-14.3.385), *Rational Approximations to Certain Algebraic Numbers*; [Thue 1909](https://doi.org/10.1515/crll.1909.135.284), *Über Annäherungswerte algebraischer Zahlen*


### Fraction-Field Interpretations, Base Cases, and Sharpness Counterexamples

`PaperLib.NumberTheory.ArithmeticInterpretability.Sharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/Sharpness.lean) · 52 public theorems · 7 definitions · 837 lines

standard Lean axioms-provable companion results for the arithmetic interpretability theorems of Julia Robinson, Poonen–Pop–Scanlon, Aschenbrenner–Khélif–Naziazeno–Scanlon (AKNS), and Noskov:

1. **Parameter-Free Fraction-Field Interpretation**: explicit $2$-dimensional $\emptyset$- interpretation of `FractionRing R` in any commutative integral domain $R$, specializing to `IsFractionRing R K`, `ℚ` in `ℤ`, `RatFunc F` in `Polynomial F`, and every number field `K` in `NumberField.RingOfIntegers K` and in `ℤ`.
2. **Base-Case (under standard Lean axioms) Witnesses**: degree-$1$ number-field witnesses, finite-variable polynomial domains `MvPolynomial (Fin n) ℤ`, characteristic-$0$ and odd-characteristic Scanlon witnesses (`ℚ` and `RatFunc (ZMod 3)`), and concrete Baumslag–Solitar witnesses `BS(1, 2)` and `BS(1, 3)`.
3. **Order-Property / Strong-Minimality Obstruction and Sharpness Counterexamples**: Lagrange's four-square ordering formula on `ℤ`, backward transfer of `Formula.HasOrderPropertyIn` along interpretations, $\omega$-stability and non-interpretability of `ℤ` in strongly minimal structures over countable languages, and sharpness counterexamples (`ℂ`, `AlgebraicClosure ℚ`, `ZMod p`, `Multiplicative ℚ`, `Equiv.Perm (Fin 3)`, `Multiplicative (ZMod 2)`).

**Main declarations**

- `FirstOrder.Ring.fractionDomainFormula`, `FirstOrder.Ring.fractionEquivFormula`, `FirstOrder.Ring.fractionFunFormula`, `FirstOrder.Ring.fractionRingEmptyInterpretation`, `FirstOrder.Ring.emptyInterpretable_fractionRing`, `FirstOrder.Ring.emptyInterpretable_of_isFractionRing`, `FirstOrder.Ring.emptyInterpretable_rat_int`, `FirstOrder.Ring.emptyInterpretable_ratFunc_polynomial`, `NumberField.emptyInterpretable_in_ringOfIntegers`, `NumberField.emptyInterpretable_in_int`.
- `injectiveEmptyInterpretable_int_ringOfIntegers_of_finrank_eq_one`, `injectiveEmptyInterpretable_ringOfIntegers_in_ringOfIntegers_rat`, `injectiveEmptyInterpretable_ringOfIntegers_iff_int_rat_of_finrank_eq_one`, `FirstOrder.Ring.isFinitelyGeneratedRing_mvPolynomial_fin`, `FirstOrder.Ring.interpretable_int_mvPolynomial_int`, `FirstOrder.Ring.unconditional_mvPolynomial_two_int_interpretability`, `exists_infinite_fg_field_char_ne_two_rat`, `exists_infinite_fg_field_char_ne_two_ratFunc_zmod_three`, `BaumslagSolitarOne.unconditional_noskov_base_two`, `BaumslagSolitarOne.unconditional_noskov_base_three`.
- `FirstOrder.Ring.intLeFormula`, `FirstOrder.Ring.realize_intLeFormula`, `FirstOrder.Ring.hasOrderPropertyIn_intLeFormula`, `FirstOrder.Language.Interpretation.exists_hasOrderProperty_of_hasOrderPropertyIn`, `FirstOrder.Language.IsStronglyMinimal.isOmegaStable`, `FirstOrder.Language.IsStronglyMinimal.not_interpretable_int_ring`.
- `FirstOrder.Ring.not_interpretable_int_of_isAlgClosed`, `FirstOrder.Ring.not_interpretable_int_complex`, `FirstOrder.Ring.not_interpretable_int_algebraicClosure_rat`, `FirstOrder.Ring.not_interpretable_int_zmod`, `FirstOrder.Ring.not_interpretable_int_group_multiplicative_rat`, `FirstOrder.Ring.not_interpretable_int_group_perm_fin_three`, `FirstOrder.Ring.not_interpretable_int_group_multiplicative_zmod_two`, and the seven `not_forall_*_interpretable_int` sharpness refutations.

**Literature-linked results**

- *theorem, close match* — Parameter-free two-dimensional interpretation of FractionRing R in an integral domain R, Lagrange four-squares order formula on Z, and finiteness/virtually-abelian sharpness counterexamples. (52 declarations; Hodges 1993; Robinson 1949; Robinson 1959; Aschenbrenner, Khélif, Naziazeno & Scanlon 2020)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory: An Introduction*; [Robinson 1949](https://doi.org/10.2307/2266510), *Definability and decision problems in arithmetic*; [Robinson 1959](https://doi.org/10.1090/s0002-9939-1959-0112842-7), *The undecidability of algebraic rings and fields*; [Aschenbrenner, Khélif, Naziazeno & Scanlon 2020](https://doi.org/10.1093/imrn/rny023), *The Logical Complexity of Finitely Generated Commutative Rings*; [Scanlon 2008](https://doi.org/10.1090/s0894-0347-08-00598-5), *Infinite finitely generated fields are biinterpretable with ℕ*; [Noskov 1984](https://doi.org/10.1070/im1984v022n03abeh001453), *On the elementary theory of a finitely generated almost solvable group*


### Solvable Group Reduction for Noskov's Theorem

`PaperLib.NumberTheory.ArithmeticInterpretability.SolvableReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/SolvableReduction.lean) · 1 public theorems · 8 definitions · 930 lines

This module completes the proof of Noskov's 1983 arithmetic interpretability theorem for all finitely generated non-virtually-abelian solvable groups by reducing the general solvable case to the virtually nilpotent case (`VirtuallyNilpotentInt`) and the metabelian case (`MetabelianInt`).

**Main Strategy**

- **Fitting's theorem for finitely many normal abelian subgroups**: if `L : ι → Subgroup G` is a family of normal abelian subgroups, then for every finite set `s : Finset ι`, the join `⨆ i ∈ s, L i` is nilpotent of class at most `s.card`.
- **One-parameter definable normal abelian subgroups**: for any `a : G` and `k : ℕ`, the iterated commutator set of conjugates of `a` generates the `k`-th ambient derived subgroup `B_k` of `normalClosure {a}`. Hence its double centralizer `N_k := C_G(C_G(B_k))` is a normal subgroup definable over `{a}` containing `B_k`, and is abelian whenever `B_k` is abelian.
- **Strong induction on `∑ i : Fin r, ambDerivedLen (normalClosure {g i})`**:
- If every `normalClosure {g i}` has derived length `≤ 1`, then `G` is nilpotent (hence virtually nilpotent) by (1), so `interpretable_int_of_fg_virtuallyNilpotent` applies.
- Otherwise choose `i₀` with `2 ≤ ambDerivedLen (normalClosure {g i₀})` and take the definable normal abelian subgroup `N := C_G(C_G(B_{i₀}))`.
- If `¬ Group.IsVirtuallyAbelian (G ⧸ N)`, apply the induction hypothesis to `G ⧸ N` (whose derived-length sum strictly decreases) and pull back via `interpretable_quotient_of_definable`.
- If `Group.IsVirtuallyAbelian (G ⧸ N)`, pass to a normal abelian finite-index subgroup `H₀ ⊴ G ⧸ N` of index `m`. Its preimage `K₀ ≤ G` is finitely generated, non-virtually-abelian, metabelian (`commutator K₀ ≤ N`), and definable in `G` via finite coset representatives of `H₀ ⧸ H₀^m` together with `y ↦ y ^ m` and `N`. Apply `interpretable_int_of_fg_metabelian` to `K₀` and pull back via `interpretable_subgroup_of_definable`.

**Main Declarations**

- `Group.noskov_solvable_group_int_proof`: Noskov's interpretability theorem for finitely generated non-virtually-abelian solvable groups in `Type`, proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Fitting-subgroup reduction completing the proof of Noskov's arithmetic interpretability theorem for finitely generated solvable groups. (1 declaration; Noskov 1984; Lennox & Robinson 2004; Segal 1983; Robinson 1996)

**Sources**: [Lennox & Robinson 2004](https://doi.org/10.1093/acprof:oso/9780198507284.001.0001), *The Theory of Infinite Soluble Groups*; [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Noskov 1984](https://doi.org/10.1070/im1984v022n03abeh001453), *On the elementary theory of a finitely generated almost solvable group*


### Arithmetic Interpretability for Finitely Generated Virtually Nilpotent Groups

`PaperLib.NumberTheory.ArithmeticInterpretability.VirtuallyNilpotentInt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticInterpretability/VirtuallyNilpotentInt.lean) · 28 public theorems · 11 definitions · 879 lines

This module completes Steps 4 and 5 of Case 1 of Noskov's theorem:

1. For any finitely generated torsion-free 2-step nilpotent non-abelian group `Q`, the commutator pairing induces a non-degenerate alternating `ℤ`-bilinear form `commBilin Q` on the free finite- rank `ℤ`-module `Additive (TwoStepAb Q)` (where `TwoStepAb Q = Q ⧸ Subgroup.center Q`).
2. The center `SelfAdjCenterRing Q` of the self-adjoint `ℤ`-endomorphisms of `(TwoStepAb Q, β)` is a nontrivial finitely generated `ℤ`-torsion-free commutative ring that is first-order interpretable in `Q` (`interpretable_selfAdjCenterRing`).
3. Quotienting any such commutative ring by a maximal annihilator prime ideal `P = ringAnnIdeal a₀` produces a `ℤ`-finite characteristic-zero integral domain `D` embedding into `𝓞 (FractionRing D)` for a number field `FractionRing D`, whence `NumberOrderInt` interprets `ℤ`.
4. Composing with `NilpotentQuotient.exists_interpretable_twoStep_torsionFree_nonAbelian` yields `interpretable_int_of_fg_virtuallyNilpotent`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsTwoStep`, `CenterGrp`, `TwoStepAb`, `twoStepMk`, `commPairing`, `commBilin`, `IsSelfAdj`, `SelfAdjCenterRing`, `SelfAdjCenterRing.valLinearMap`, `listInfFormula`, `finProdInfFormula`, `interpretable_selfAdjCenterRing`, `interpretable_int_of_finite_domain_charZero`, `interpretable_int_of_finite_torsionFree_commRing`, `interpretable_int_of_twoStep_torsionFree_nonAbelian`, `interpretable_int_of_fg_virtuallyNilpotent`

**Literature-linked results**

- *theorem, exact match* — Alternating bilinear commutator pairing on two-step torsion-free nilpotent groups, self-adjoint centroid ring, and first-order interpretation of Z. (28 declarations; Mal′cev 1965; Noskov 1984; Segal 1983; Hodges 1993)

**Sources**: [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Mal′cev 1965](https://doi.org/10.1090/trans2/045/14), *On a correspondence between rings and groups*; [Noskov 1984](https://doi.org/10.1070/im1984v022n03abeh001453), *On the elementary theory of a finitely generated almost solvable group*


