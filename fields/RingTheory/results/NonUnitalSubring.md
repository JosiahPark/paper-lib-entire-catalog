# Non Unital Subring

Area `PaperLib.RingTheory.NonUnitalSubring` of DeepMind's PaperLib: 10 modules, 665 public theorems, 105 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 135 | Morphisms, Opposite Subrings, Finite-Support Direct Sums, and Unital Closures |
| `CentrallySUnital` | 27 | Centrally $s$-Unital Ideals, AIP Rings, and Quasi-Baer Rings |
| `CommutativeSubring` | 2 | Laffey's Theorem on Commutative Subrings of Infinite Rings |
| `Covering` | 89 | Subring and Ideal Covering Numbers of Associative Non-Unital Rings |
| `CoveringReduction` | 63 | Neumann–Lewin Core Reduction, Primary Decomposition, and Coprime Product Formulas |
| `Idealizer` | 136 | Idealizers, Annihilators, and Multiplicative Power Filtrations of Non-Unital Subrings |
| `LocalUnits` | 70 | Local Units, Non-Unital Chain Conditions, Regularity, and Graded Simplicity |
| `Quotient` | 77 | Two-Sided Ideals and the Isomorphism Theorems for Non-Unital Rings |
| `SUnital` | 63 | One-Sided and Two-Sided $s$-Unital Rings and Annihilator Lifting |
| `ZeroProductSequence` | 3 | Infinite Ramsey Extraction and Zero-Product Sequences in Non-Unital Rings |

### Morphisms, Opposite Subrings, Finite-Support Direct Sums, and Unital Closures

`PaperLib.RingTheory.NonUnitalSubring.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NonUnitalSubring/Basic.lean) · 135 public theorems · 17 definitions · 952 lines

Foundational functorial, lattice-theoretic, product/direct-sum, and unitization API for bundled non-unital subrings `NonUnitalSubring R`:

- Ambient subtype inclusions `NonUnitalSubring.subtype`, functorial subring inclusions `NonUnitalSubring.inclusion`, domain restrictions `NonUnitalRingHom.domRestrict`, and subring restrictions `NonUnitalRingHom.restrict` over arbitrary `NonUnitalNonAssocRing`s.
- Multiplicative opposite non-unital subrings `NonUnitalSubring.op` and `NonUnitalSubring.unop`, complete-lattice order isomorphism `NonUnitalSubring.opEquiv`, center/centralizer/closure/unital subring compatibility, and explicit carrier equivalences `NonUnitalSubring.addEquivOp`, `NonUnitalSubring.ringEquivOpMop`, and `NonUnitalSubring.mopRingEquivOp`.
- Dependent coordinate products `NonUnitalSubring.pi` and finite-support direct sum subrings `NonUnitalSubring.finiteSupport` inside `∀ i, R i` without decidability or finiteness assumptions, two-sided ambient absorption, and the `List.TFAE` unitality dichotomy over nontrivial factors.
- Additive decomposition `x = n + a` of `Subring.closure (A : Set R)`, integer-multiple avoidance exactness of `NonUnitalSubring.unitization`, induced isomorphisms `NonUnitalSubring.unitizationIntAlgEquiv` and `NonUnitalSubring.unitizationRingEquiv`, and separation witnesses `NonUnitalSubring.evenInt` and `NonUnitalSubring.zeroConstIntPoly`.

**Main declarations**

- `NonUnitalSubring.subtype`, `NonUnitalRingHom.domRestrict`, `NonUnitalRingHom.restrict`
- `NonUnitalSubring.op`, `NonUnitalSubring.unop`, `NonUnitalSubring.opEquiv`, `NonUnitalSubring.addEquivOp`, `NonUnitalSubring.ringEquivOpMop`, `NonUnitalSubring.mopRingEquivOp`
- `NonUnitalSubring.pi`, `NonUnitalSubring.piUnivEquiv`, `NonUnitalSubring.finiteSupport`, `NonUnitalSubring.one_mem_finiteSupport_top_iff`, `NonUnitalSubring.finiteSupport_top_eq_top_iff`, `NonUnitalSubring.finiteSupport_eq_top_tfae`
- `NonUnitalSubring.mem_subringClosure_iff`, `NonUnitalSubring.unitization_injective_iff`, `NonUnitalSubring.unitizationIntAlgEquiv`, `NonUnitalSubring.unitizationRingEquiv`, `NonUnitalSubring.evenInt`, `NonUnitalSubring.zeroConstIntPoly`, `NonUnitalSubring.zeroConstIntPolyUnitizationEquiv`

**Literature-linked results**

- *theorem, broader than source* — Proves compatibility of opposite subrings with closures and centralizers, characterizations of `finiteSupport = ⊤`, and the exact criterion for injectivity of the Dorroh unitization map (`2ℤ` vs `Xℤ[X]`). (6 declarations; Jacobson 1956; Bourbaki 1998; Gardner & Wiegandt 2003)

**Sources**: [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Gardner & Wiegandt 2003](https://doi.org/10.1201/9780203913352), *Radical Theory of Rings*


### Centrally $s$-Unital Ideals, AIP Rings, and Quasi-Baer Rings

`PaperLib.RingTheory.NonUnitalSubring.CentrallySUnital` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NonUnitalSubring/CentrallySUnital.lean) · 27 public theorems · 7 definitions · 984 lines

This module develops left, right, and centrally $s$-unital ideals in associative rings, together with left AIP rings, centrally left AIP rings, and quasi-Baer rings:

1. **$s$-Unital and centrally $s$-unital ideals**: `Ideal.IsRightSUnital`, `Ideal.IsLeftSUnital`, and `Ideal.IsCentrallySUnital`, Tominaga's finite-subset central local identity `Ideal.IsCentrallySUnital.exists_finset_mul_eq`, and Fieldhouse's theorem `LinearMap.IsPureMono.isRightSUnital_ideal` that every pure left ideal is right $s$-unital.
2. **AIP, centrally AIP, and quasi-Baer rings**: `Ring.IsLeftAIP`, `Ring.IsCentrallyLeftAIP`, and `Ring.IsQuasiBaerRing`, `RingEquiv` invariance, semiprimeness of centrally left AIP rings (`Ring.IsCentrallyLeftAIP.toIsSemiprimeRing`), primeness of local left AIP rings (`Ring.IsLeftAIP.isPrimeRing_of_isLocalRing`), equivalence with quasi-Baer in the semiprime finite-right-uniform-dimension regime (`Ring.IsCentrallyLeftAIP.toIsQuasiBaerRing_of_hasFiniteGoldieDim`), and positive and negative witnesses over prime rings and `ZMod 4`.

**Main declarations**

- `Ideal.IsRightSUnital`, `Ideal.IsLeftSUnital`, `Ideal.IsCentrallySUnital`, `Ideal.IsCentrallySUnital.exists_finset_mul_eq`, `LinearMap.IsPureMono.isRightSUnital_ideal`.
- `Ring.IsLeftAIP`, `Ring.IsCentrallyLeftAIP`, `Ring.IsQuasiBaerRing`, `RingEquiv.isLeftAIP_iff`, `RingEquiv.isCentrallyLeftAIP_iff`, `RingEquiv.isQuasiBaerRing_iff`.
- `Ring.IsCentrallyLeftAIP.toIsSemiprimeRing`, `Ring.IsLeftAIP.isPrimeRing_of_isLocalRing`, `Ring.IsQuasiBaerRing.toIsCentrallyLeftAIP_of_isSemiprimeRing`, `Ring.IsCentrallyLeftAIP.toIsQuasiBaerRing_of_hasFiniteGoldieDim`.
- `Ring.isCentrallyLeftAIP_of_isPrimeRing`, `Ring.not_isLeftAIP_zmod_four`, `Ring.not_isCentrallyLeftAIP_zmod_four`.

**Literature-linked results**

- *theorem, exact match* — Proves finite-set central local units in centrally s-unital ideals, right s-unitality of pure ideals, primeness of local left-AIP rings, and equivalence between semiprime quasi-Baer and centrally left-AIP rings under finite Goldie dimension. (6 declarations; Tominaga 1976; Pollingher & Zaks 1970; Birkenmeier, Kim & Park 2001; Fieldhouse 1969)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [Tominaga 1976](https://doi.org/10.18926/mjou/33804), *On s-unital rings*; [Pollingher & Zaks 1970](https://doi.org/10.1215/s0012-7094-70-03718-x), *On Baer and quasi-Baer rings*; [Birkenmeier, Kim & Park 2001](https://doi.org/10.1081/agb-100001530), *Principally Quasi-baer Rings*; [Fieldhouse 1969](https://doi.org/10.1007/bf01350610), *Pure theories*


### Laffey's Theorem on Commutative Subrings of Infinite Rings

`PaperLib.RingTheory.NonUnitalSubring.CommutativeSubring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NonUnitalSubring/CommutativeSubring.lean) · 2 public theorems · 5 definitions · 1,474 lines

Formalization of T. J. Laffey's theorem (*On Commutative Subrings of Infinite Rings*, Bull. London Math. Soc. 4 (1972), 3--5) under standard Lean axioms: every infinite associative (non-unital or unital) ring $R$ contains an infinite multiplicatively commutative subring.

**Main declarations**

- `NonUnitalRing.exists_infinite_isMulCommutative_nonUnitalSubring`: non-unital Laffey theorem.
- `Ring.exists_infinite_isMulCommutative_subring`: unital Laffey theorem.

**Literature-linked results**

- *theorem, exact match* — Proves Laffey's theorem: every infinite associative ring (unital or non-unital) contains an infinite commutative subring. (2 declarations; Laffey 1972; Lam 2001)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Herstein 1994](https://doi.org/10.5948/upo9781614440154), *Noncommutative Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Laffey 1972](https://doi.org/10.1112/blms/4.1.3), *On Commutative Subrings of Infinite Rings*


### Subring and Ideal Covering Numbers of Associative Non-Unital Rings

`PaperLib.RingTheory.NonUnitalSubring.Covering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NonUnitalSubring/Covering.lean) · 89 public theorems · 13 definitions · 1,023 lines

This module develops the theory of finite proper coverings of associative (not necessarily unital or commutative) rings `[NonUnitalRing R]` by proper non-unital subrings, proper left ideals, proper right ideals, and proper two-sided ideals:

1. **Four `ℕ∞` covering numbers and proper cover predicates**: `NonUnitalSubring.coveringNumber` ($\sigma_{\mathrm{ring}}(R)$), `NonUnitalSubring.leftIdealCoveringNumber` ($\eta_\ell(R)$), `NonUnitalSubring.rightIdealCoveringNumber` ($\eta_r(R)$), and `TwoSidedIdeal.coveringNumber` ($\eta(R)$), together with `IsProperCover`, `IsProperLeftIdealCover`, `IsProperRightIdealCover`, `TwoSidedIdeal.IsProperCover`, `IsCoverable` predicates, unfolding `_def`/`_iff` characterizations, and identification of `TwoSidedIdeal.coveringNumber R` with covers by `NonUnitalSubring.IsTwoSidedIdeal`.
2. **Fundamental inequalities, opposite-ring duality, and identity obstructions**: $3 \le \sigma(R^+) \le \sigma_{\mathrm{ring}}(R) \le \min(\eta_\ell(R), \eta_r(R)) \le \max(\eta_\ell(R), \eta_r(R)) \le \eta(R)$, collapse of all five invariants on zero-multiplication rings, `RingEquiv` invariance, chiral `MulOpposite` duality (`Rᵐᵒᵖ` swaps $\eta_\ell$ and $\eta_r$ while preserving $\sigma_{\mathrm{ring}}$ and $\eta$), commutative collapse on `[NonUnitalCommRing R]`, and one- and two-sided identity obstructions (any right identity forces $\eta_\ell(R) = \eta(R) = \top$, any left identity forces $\eta_r(R) = \eta(R) = \top$, and any unital `[Ring R]` has $\eta_\ell(R) = \eta_r(R) = \eta(R) = \top$).
3. **Surjective pullback and quotient invariance**: monotonicity along surjective `R →ₙ+* Q` for all four invariants and exact quotient invariance `coveringNumber (R ⧸ I) = coveringNumber R` when an optimal proper cover contains a two-sided ideal `I`.

**Main declarations**

- `NonUnitalSubring.IsProperCover`, `NonUnitalSubring.IsCoverable`, `NonUnitalSubring.coveringNumber`, `NonUnitalSubring.IsProperLeftIdealCover`, `NonUnitalSubring.IsLeftIdealCoverable`, `NonUnitalSubring.leftIdealCoveringNumber`, `NonUnitalSubring.IsProperRightIdealCover`, `NonUnitalSubring.IsRightIdealCoverable`, `NonUnitalSubring.rightIdealCoveringNumber`, `TwoSidedIdeal.IsProperCover`, `TwoSidedIdeal.IsCoverable`, `TwoSidedIdeal.coveringNumber`, `NonUnitalSubring.twoSidedIdealCoveringNumber_eq`.
- `NonUnitalSubring.addSubgroupCoveringNumber_le_coveringNumber`, `NonUnitalSubring.three_le_coveringNumber`, `NonUnitalSubring.coveringNumber_le_leftIdealCoveringNumber`, `NonUnitalSubring.coveringNumber_le_rightIdealCoveringNumber`, `NonUnitalSubring.leftIdealCoveringNumber_le_twoSidedIdealCoveringNumber`, `NonUnitalSubring.rightIdealCoveringNumber_le_twoSidedIdealCoveringNumber`, `NonUnitalSubring.three_le_idealCoveringNumbers`, `NonUnitalSubring.coveringNumber_eq_of_mul_eq_zero`, `RingEquiv.nonUnitalSubringCoveringNumber_eq`, `RingEquiv.leftIdealCoveringNumber_eq`, `RingEquiv.rightIdealCoveringNumber_eq`, `RingEquiv.twoSidedIdealCoveringNumber_eq`, `NonUnitalSubring.coveringNumber_op`, `NonUnitalSubring.leftIdealCoveringNumber_op`, `NonUnitalSubring.rightIdealCoveringNumber_op`, `TwoSidedIdeal.coveringNumber_op`, `NonUnitalSubring.leftIdealCoveringNumber_eq_twoSided_of_comm`, `NonUnitalSubring.leftIdealCoveringNumber_eq_top_of_exists_right_id`, `NonUnitalSubring.rightIdealCoveringNumber_eq_top_of_exists_left_id`, `NonUnitalSubring.coveringNumber_eq_top_of_isAddCyclic`, `NonUnitalSubring.leftIdealCoveringNumber_eq_top_of_ring`, `NonUnitalSubring.rightIdealCoveringNumber_eq_top_of_ring`, `TwoSidedIdeal.coveringNumber_eq_top_of_ring`.
- `NonUnitalSubring.coveringNumber_le_of_surjective`, `NonUnitalSubring.leftIdealCoveringNumber_le_of_surjective`, `NonUnitalSubring.rightIdealCoveringNumber_le_of_surjective`, `TwoSidedIdeal.coveringNumber_le_of_surjective`, `NonUnitalSubring.coveringNumbers_le_quotient`, `NonUnitalSubring.coveringNumber_quotient_eq_of_cover`, `NonUnitalSubring.leftIdealCoveringNumber_quotient_eq_of_cover`, `NonUnitalSubring.rightIdealCoveringNumber_quotient_eq_of_cover`, `TwoSidedIdeal.coveringNumber_quotient_eq_of_cover`.

**Literature-linked results**

- *theorem, exact match* — Proves the fundamental inequalities `3 ≤ σ_+(R) ≤ σ(R) ≤ σ_L(R) ≤ σ_2(R)`, non-coverability of unital rings by proper ideals, monotonicity under surjections, and quotient invariance of covering numbers. (8 declarations; Werner 2015; Swartz & Werner 2024; O'Neill 1980; Neumann 1954)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Werner 2015](https://doi.org/10.4169/amer.math.monthly.122.6.552), *Covering Numbers of Finite Rings*; [Swartz & Werner 2021](https://doi.org/10.1016/j.jpaa.2020.106622), *Covering numbers of commutative rings*; [Swartz & Werner 2024](https://doi.org/10.1016/j.jalgebra.2023.10.016), *The covering numbers of rings*; [O'Neill 1980](https://doi.org/10.1080/00927878008822472), *Rings covered by proper ideals*; [Neumann 1954](https://doi.org/10.1112/jlms/s1-29.2.236), *Groups Covered By Permutable Subsets*


### Neumann–Lewin Core Reduction, Primary Decomposition, and Coprime Product Formulas

`PaperLib.RingTheory.NonUnitalSubring.CoveringReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NonUnitalSubring/CoveringReduction.lean) · 63 public theorems · 10 definitions · 1,250 lines

This module develops finite-quotient reduction, primary decomposition, and coprime product formulas for substructure covering invariants of associative (not necessarily unital or commutative) rings `[NonUnitalRing R]`:

1. **Neumann–Lewin Finite-Index Two-Sided Ideal Core Reduction**:
- *Lewin's finite-index core lemma*: every non-unital subring `K : NonUnitalSubring R` of finite additive index `m = K.toAddSubgroup.index` contains a two-sided ideal `I : TwoSidedIdeal R` of finite additive index with `I.toAddSubgroup.relIndex K.toAddSubgroup ≤ m ^ (2 * m + m ^ 2)` and `I.toAddSubgroup.index ≤ m ^ (1 + 2 * m + m ^ 2)` (`NonUnitalSubring.exists_twoSidedIdeal_le_and_relIndex_le`), sharpened to `≤ m ^ m` and `≤ m ^ (1 + m)` when `K` is already a left or right ideal.
- *Irredundant extraction and finite-quotient reduction*: combining B. H. Neumann's theorem on irredundant coset covers (`AddSubgroup.IsIrredundantLeftCosetCover.finiteIndex`) with Lewin's core lemma shows that whenever `NonUnitalSubring.coveringNumber R ≠ ⊤` (respectively `leftIdealCoveringNumber R ≠ ⊤`, `rightIdealCoveringNumber R ≠ ⊤`, `TwoSidedIdeal.coveringNumber R ≠ ⊤`), there exists a two-sided ideal `I : TwoSidedIdeal R` with `I.toAddSubgroup.FiniteIndex` and `Finite (R ⧸ I)` such that `R ⧸ I` has the exact same covering number as `R`.
2. **Primary Decomposition and Coprime-Order Product Formula**:
- *Prime-primary two-sided ideals and ring decomposition*: `TwoSidedIdeal.primaryComponent R p`, distinct-prime annihilation `x * y = 0`, prime-power cardinality `p ^ (Nat.card R).factorization p` on finite rings, and the canonical non-unital ring isomorphism `TwoSidedIdeal.primaryDecomposition R`.
- *Coprime-order product decomposition and exact `min` / `⨅` formulas*: for associative non-unital rings of coprime orders, every non-unital subring, left ideal, right ideal, and two-sided ideal of `R₁ × R₂` splits as a product of its coordinate projections, turning all five covering numbers into exact minima across binary products and exact infima over `(Nat.card R).primeFactors`.
3. **Concrete Ring Covering Witnesses and Strict Separations**:
- `ZeroMul (ZMod p × ZMod p)` realizing `p + 1` for all five invariants, and coprime product `ZeroMul (ZMod 2 × ZMod 2) × ZeroMul (ZMod 3 × ZMod 3)` of order `36` realizing `3`;
- unital ring `ZMod 2 × ZMod 2` with `NonUnitalSubring.coveringNumber = 3` and all three ideal covering numbers equal to `⊤`;
- chiral `Ring.LeftColumnRing (ZMod p)` and `(Ring.LeftColumnRing (ZMod p))ᵐᵒᵖ` strictly separating `leftIdealCoveringNumber` and `rightIdealCoveringNumber` (`p + 1` vs. `⊤`).

**Main declarations**

- `NonUnitalSubring.IsLeftIdeal.exists_twoSidedIdeal_le_and_relIndex_le`, `NonUnitalSubring.IsRightIdeal.exists_twoSidedIdeal_le_and_relIndex_le`, `NonUnitalSubring.exists_twoSidedIdeal_le_and_relIndex_le`, `NonUnitalSubring.exists_finiteIndex_twoSidedIdeal_coveringNumber_quotient_eq`, `NonUnitalSubring.exists_finiteIndex_twoSidedIdeal_leftIdealCoveringNumber_quotient_eq`, `NonUnitalSubring.exists_finiteIndex_twoSidedIdeal_rightIdealCoveringNumber_quotient_eq`, `TwoSidedIdeal.exists_finiteIndex_coveringNumber_quotient_eq`.
- `TwoSidedIdeal.primaryComponent`, `TwoSidedIdeal.mem_primaryComponent`, `TwoSidedIdeal.toAddSubgroup_primaryComponent`, `TwoSidedIdeal.mul_eq_zero_of_mem_primaryComponent`, `TwoSidedIdeal.natCard_primaryComponent`, `TwoSidedIdeal.primaryDecomposition`, `TwoSidedIdeal.primaryDecomposition_apply`, `TwoSidedIdeal.primaryDecomposition_def`.
- `TwoSidedIdeal.prod`, `TwoSidedIdeal.eq_prod_map_of_coprime`, `NonUnitalSubring.eq_prod_map_of_coprime`, `NonUnitalSubring.coveringNumber_prod_of_coprime`, `NonUnitalSubring.leftIdealCoveringNumber_prod_of_coprime`, `NonUnitalSubring.rightIdealCoveringNumber_prod_of_coprime`, `TwoSidedIdeal.coveringNumber_prod_of_coprime`, `NonUnitalSubring.addSubgroupCoveringNumber_eq_iInf_primaryComponent`, `NonUnitalSubring.coveringNumber_eq_iInf_primaryComponent`, `NonUnitalSubring.leftIdealCoveringNumber_eq_iInf_primaryComponent`, `NonUnitalSubring.rightIdealCoveringNumber_eq_iInf_primaryComponent`, `TwoSidedIdeal.coveringNumber_eq_iInf_primaryComponent`.
- `ZeroMul.coveringNumbers_eq`, `ZeroMul.coveringNumbers_zmod_prod_zmod`, `ZeroMul.coveringNumbers_coprime_prod_two_three`, `NonUnitalSubring.coveringNumber_zmod_two_prod_zmod_two`, `Ring.LeftColumnRing`, `Ring.LeftColumnRing.coveringNumbers_zmod`, `Ring.LeftColumnRing.coveringNumbers_zmod_op`.

**Literature-linked results**

- *theorem, exact match* — Proves Lewin's finite-index two-sided ideal containment, reduction of arbitrary non-unital ring covering numbers to finite quotients and `p`-primary components, and left-vs-right separation on `LeftColumnRing`. (8 declarations; Neumann 1954; Lewin 1967; Swartz & Werner 2024; Werner 2015)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Lewin 1967](https://doi.org/10.1016/0021-8693(67)90027-0), *Subrings of finite index in finitely generated rings*; [Swartz & Werner 2024](https://doi.org/10.1016/j.jalgebra.2023.10.016), *The covering numbers of rings*; [Werner 2015](https://doi.org/10.4169/amer.math.monthly.122.6.552), *Covering Numbers of Finite Rings*; [Neumann 1954](https://doi.org/10.1112/jlms/s1-29.2.236), *Groups Covered By Permutable Subsets*


### Idealizers, Annihilators, and Multiplicative Power Filtrations of Non-Unital Subrings

`PaperLib.RingTheory.NonUnitalSubring.Idealizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NonUnitalSubring/Idealizer.lean) · 136 public theorems · 16 definitions · 1,056 lines

This module develops ideal predicates, Ore–Robson idealizers, annihilator subrings, and the shift-indexed multiplicative power filtration on `NonUnitalSubring R` over an associative non-unital ring `R`:

1. Left, right, and two-sided ideal predicates (`NonUnitalSubring.IsLeftIdeal`, `NonUnitalSubring.IsRightIdeal`, `NonUnitalSubring.IsTwoSidedIdeal`), lattice and morphism permanence, pointwise additive join `A + B`, unitality dichotomy `(1 : R) ∈ A ↔ A = ⊤`, and quasiregular descent (`IsQuasiregular`).
2. Ore–Robson idealizers (`NonUnitalSubring.leftIdealizer`, `NonUnitalSubring.rightIdealizer`, `NonUnitalSubring.idealizer`), bundled trace ideal `NonUnitalSubring.idealizerTraceIdeal` (making `A.idealizer ⧸ A.idealizerTraceIdeal` a non-unital ring), and universal maximality.
3. Annihilator subrings (`NonUnitalSubring.leftAnnihilator`, `NonUnitalSubring.rightAnnihilator`, `NonUnitalSubring.biAnnihilator`), absorption, antitone Galois duality, stabilization, `closure` invariance, and `[NoZeroDivisors R]` dichotomy.
4. Product sets `NonUnitalSubring.prodSet`, tuple product `NonUnitalSubring.tupleProd`, shift-indexed powers `NonUnitalSubring.powSucc` ($A^{\langle n+1 \rangle}$), nilpotency `NonUnitalSubring.IsNilpotent`, idempotent vanishing, and the strict idealizer tower $\bot < N < \mathbb{I}(N) = B < \top$ with negative non-tautology witnesses in $M_2(\mathbb{Z})$.

**Main declarations**

- `NonUnitalSubring.IsLeftIdeal`, `NonUnitalSubring.IsRightIdeal`, `NonUnitalSubring.IsTwoSidedIdeal`, `NonUnitalSubring.mem_sup_of_isLeftIdeal`, `NonUnitalSubring.IsLeftIdeal.one_mem_iff_eq_top`, `NonUnitalSubring.IsRightIdeal.isQuasiregular_coe_iff`
- `NonUnitalSubring.leftIdealizer`, `NonUnitalSubring.rightIdealizer`, `NonUnitalSubring.idealizer`, `NonUnitalSubring.idealizerTraceIdeal`, `NonUnitalSubring.forall_mul_mem_iff_le_idealizer`, `NonUnitalSubring.isTwoSidedIdeal_comap_subtype_iff_le_idealizer`
- `NonUnitalSubring.leftAnnihilator`, `NonUnitalSubring.rightAnnihilator`, `NonUnitalSubring.biAnnihilator`, `NonUnitalSubring.gc_leftAnnihilator_rightAnnihilator`, `NonUnitalSubring.leftAnnihilator_closure`, `NonUnitalSubring.subset_singleton_zero_or_leftAnnihilator_eq_bot`
- `NonUnitalSubring.prodSet`, `NonUnitalSubring.tupleProd`, `NonUnitalSubring.powSucc`, `NonUnitalSubring.IsNilpotent`, `NonUnitalSubring.mul_mem_powSucc_add`, `NonUnitalSubring.powSucc_eq_bot_iff_prodSet`, `NonUnitalSubring.powSucc_eq_bot_iff_ofFn_prod`, `NonUnitalSubring.IsNilpotent.eq_zero_of_isIdempotentElem`, `NonUnitalSubring.IsNilpotent.one_notMem`
- `Matrix.strictlyUpperTriangular2Int`, `Matrix.upperTriangular2Int`, `Matrix.powSucc_one_strictlyUpperTriangular2Int`, `Matrix.idealizer_strictlyUpperTriangular2Int`, `Matrix.bot_lt_strictlyUpperTriangular2Int`, `Matrix.strictlyUpperTriangular2Int_lt_idealizer`, `Matrix.idealizer_strictlyUpperTriangular2Int_lt_top`, `Matrix.not_isLeftIdeal_strictlyUpperTriangular2Int`, `Matrix.not_isRightIdeal_strictlyUpperTriangular2Int`, `Matrix.not_isTwoSidedIdeal_strictlyUpperTriangular2Int`, `Matrix.not_isNilpotent_upperTriangular2Int`

**Literature-linked results**

- *theorem, exact match* — Proves maximality of the idealizer, the Galois connection between left and right annihilators, tuple-product characterizations of subring nilpotency, and the `2 × 2` strictly upper triangular idealizer witness. (8 declarations; Robson 1972; McConnell & Robson 2001; Lam 2001)

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Robson 1972](https://doi.org/10.1016/0021-8693(72)90104-4), *Idealizers and hereditary noetherian prime rings*


### Local Units, Non-Unital Chain Conditions, Regularity, and Graded Simplicity

`PaperLib.RingTheory.NonUnitalSubring.LocalUnits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NonUnitalSubring/LocalUnits.lean) · 70 public theorems · 14 definitions · 860 lines

This module develops four foundational structural notions for associative and non-associative non-unital rings and graded rings, together with equivalence invariance, unital bridges, and concrete separation witnesses:

1. **Sets of local units (`Ring.IsSetOfLocalUnits`, `Ring.HasLocalUnits`)**: existence of a family of idempotents acting simultaneously as two-sided identities on every finite subset of a non-unital ring, unital realization via `{1}`, invariance under `RingEquiv` and `NonUnitalAlgEquiv`, and automatic `k`-scalar closure of one-sided and two-sided ideal subrings in any non-unital `k`-algebra with local units.
2. **Non-unital left and right chain conditions (`Ring.IsNonUnitalLeftNoetherian`, `Ring.IsNonUnitalRightNoetherian`, `Ring.IsNonUnitalLeftArtinian`, `Ring.IsNonUnitalRightArtinian`)**: well-foundedness of strict inclusions on left and right ideal non-unital subrings, monotone/antitone stabilization equivalences, strict-chain refutation criteria, bridges to Mathlib's `IsNoetherianRing` and `IsArtinianRing` for unital rings, `MulOpposite` left–right duality, and `RingEquiv` / `NonUnitalAlgEquiv` invariance.
3. **Von Neumann regularity (`Ring.IsNonUnitalVonNeumannRegular`)**: global elementwise von Neumann regularity built on `IsVonNeumannRegularElem`, invariance under `MulEquiv`, `RingEquiv`, `NonUnitalAlgEquiv`, and `MulOpposite`, division-ring regularity, and non-regularity of `ℤ`.
4. **Simplicity, graded two-sided ideals, graded simplicity, and locally finite gradings (`RingEquiv.isSimpleRing_iff`, `NonUnitalAlgEquiv.isSimpleRing_iff`, `Ring.IsGradedTwoSidedIdeal`, `Ring.IsGradedSimple`, `Ring.IsLocallyFiniteGrading`)**: equivalence invariance of `IsSimpleRing`, homogeneity of two-sided ideal spans generated by homogeneous elements under `SetLike.GradedMul`, implication `IsSimpleRing → Ring.IsGradedSimple` with proper-nonzero graded ideal refutation criteria, and refutation of locally finite gradings via infinite linearly independent homogeneous families.
5. **Concrete `[Nontrivial]` positive and negative separation witnesses**: `ℚ` (positive witness for local units, all four non-unital chain conditions, von Neumann regularity, and simplicity), `NonUnitalSubring.evenInt` ($2\mathbb{Z}$, failing `Ring.HasLocalUnits`), and `ℤ` (left Noetherian yet neither left Artinian nor von Neumann regular).

**Main declarations**

- `Ring.IsSetOfLocalUnits`, `Ring.HasLocalUnits`, `Ring.isSetOfLocalUnits_singleton_one`, `Ring.hasLocalUnits_of_ring`, `Ring.HasLocalUnits.exists_idempotent_mul_eq`, `RingEquiv.isSetOfLocalUnits_image_iff`, `RingEquiv.hasLocalUnits_iff`, `NonUnitalAlgEquiv.hasLocalUnits_iff`, `Ring.HasLocalUnits.smul_mem_of_isLeftIdeal`, `Ring.HasLocalUnits.smul_mem_of_isRightIdeal`, `Ring.HasLocalUnits.smul_mem_of_isTwoSidedIdeal`
- `Ring.IsNonUnitalLeftNoetherian`, `Ring.IsNonUnitalRightNoetherian`, `Ring.IsNonUnitalLeftArtinian`, `Ring.IsNonUnitalRightArtinian`, `Ring.isNonUnitalLeftNoetherian_iff_monotone_stabilizes`, `Ring.isNonUnitalRightNoetherian_iff_monotone_stabilizes`, `Ring.isNonUnitalLeftArtinian_iff_antitone_stabilizes`, `Ring.isNonUnitalRightArtinian_iff_antitone_stabilizes`, `Ring.not_isNonUnitalLeftNoetherian_of_strictMono`, `Ring.not_isNonUnitalRightNoetherian_of_strictMono`, `Ring.not_isNonUnitalLeftArtinian_of_strictAnti`, `Ring.not_isNonUnitalRightArtinian_of_strictAnti`, `Ring.isNonUnitalLeftNoetherian_iff_isNoetherianRing`, `Ring.isNonUnitalLeftArtinian_iff_isArtinianRing`, `Ring.isNonUnitalRightNoetherian_iff_op`, `Ring.isNonUnitalRightArtinian_iff_op`, `RingEquiv.isNonUnitalLeftNoetherian_iff`, `RingEquiv.isNonUnitalRightNoetherian_iff`, `RingEquiv.isNonUnitalLeftArtinian_iff`, `RingEquiv.isNonUnitalRightArtinian_iff`, `NonUnitalAlgEquiv.isNonUnitalLeftNoetherian_iff`, `NonUnitalAlgEquiv.isNonUnitalRightNoetherian_iff`, `NonUnitalAlgEquiv.isNonUnitalLeftArtinian_iff`, `NonUnitalAlgEquiv.isNonUnitalRightArtinian_iff`
- `Ring.IsNonUnitalVonNeumannRegular`, `MulEquiv.isNonUnitalVonNeumannRegular_iff`, `RingEquiv.isNonUnitalVonNeumannRegular_iff`, `NonUnitalAlgEquiv.isNonUnitalVonNeumannRegular_iff`, `Ring.isNonUnitalVonNeumannRegular_op_iff`, `Ring.isNonUnitalVonNeumannRegular_of_divisionRing`, `Ring.not_isNonUnitalVonNeumannRegular_int`
- `RingEquiv.isSimpleRing_iff`, `NonUnitalAlgEquiv.isSimpleRing_iff`, `Ring.IsGradedTwoSidedIdeal`, `Ring.IsGradedSimple`, `Ring.isGradedTwoSidedIdeal_bot`, `Ring.isGradedTwoSidedIdeal_top`, `Ring.isGradedTwoSidedIdeal_span_of_homogeneous`, `Ring.isGradedSimple_of_isSimpleRing`, `Ring.not_isGradedSimple_of_exists_graded_ideal`, `Ring.not_isSimpleRing_of_exists_graded_ideal`, `Ring.IsLocallyFiniteGrading`, `Ring.not_isLocallyFiniteGrading_of_infinite_linearIndependent`
- `Ring.hasLocalUnits_rat`, `Ring.isNonUnitalLeftNoetherian_rat`, `Ring.isNonUnitalRightNoetherian_rat`, `Ring.isNonUnitalLeftArtinian_rat`, `Ring.isNonUnitalRightArtinian_rat`, `Ring.isNonUnitalVonNeumannRegular_rat`, `Ring.isSimpleRing_rat`, `Ring.not_hasLocalUnits_evenInt`, `Ring.isNonUnitalLeftNoetherian_int`, `Ring.not_isNonUnitalLeftArtinian_int`

**Literature-linked results**

- *theorem, exact match* — Proves idempotent-unit existence, equivalence of non-unital chain conditions with unital Noetherian/Artinian conditions for unital rings, left-right symmetry of von Neumann regularity, and failure of local units in `2ℤ`. (7 declarations; Abrams 1983; Lam 1999; Jacobson 1956)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Abrams 1983](https://doi.org/10.1080/00927878308822881), *Morita equivalence for rings with local units*


### Two-Sided Ideals and the Isomorphism Theorems for Non-Unital Rings

`PaperLib.RingTheory.NonUnitalSubring.Quotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NonUnitalSubring/Quotient.lean) · 77 public theorems · 15 definitions · 939 lines

This module establishes the lattice embedding of two-sided ideals into non-unital subrings over arbitrary non-associative non-unital rings (`[NonUnitalNonAssocRing R]`), the bridge to the intrinsic ideal predicates `NonUnitalSubring.IsLeftIdeal`, `NonUnitalSubring.IsRightIdeal`, and `NonUnitalSubring.IsTwoSidedIdeal` over associative non-unital rings (`[NonUnitalRing A]`), the pointwise additive-sum formula for the join of a non-unital subring and a two-sided ideal, and the First, Second (Diamond), Third, and Fourth (Lattice Correspondence) Isomorphism Theorems built on `TauCeti.RingTheory.TwoSidedIdeal.Quotient`. Concrete non-vacuity and separation witnesses in `2ℤ` (`NonUnitalSubring.evenInt`) and `Matrix (Fin 2) (Fin 2) ℤ` (`Matrix.strictlyUpperTriangular2Int`) exhibit a nontrivial diamond quotient ring possessing no multiplicative identity element and strict separation between generated non-unital subring closure and generated two-sided ideal span.

**Main declarations**

- `TwoSidedIdeal.toNonUnitalSubring`, `TwoSidedIdeal.toNonUnitalSubringOrderEmbedding`, `TwoSidedIdeal.toNonUnitalSubring_bot`, `TwoSidedIdeal.toNonUnitalSubring_top`, `TwoSidedIdeal.toNonUnitalSubring_inf`, `TwoSidedIdeal.toNonUnitalSubring_sInf`, `TwoSidedIdeal.toNonUnitalSubring_iInf`, `TwoSidedIdeal.toNonUnitalSubring_sup`, `TwoSidedIdeal.isLeftIdeal_toNonUnitalSubring`, `TwoSidedIdeal.isRightIdeal_toNonUnitalSubring`, `TwoSidedIdeal.isTwoSidedIdeal_toNonUnitalSubring`: canonical order embedding `TwoSidedIdeal R ↪o NonUnitalSubring R` preserving `⊥`, `⊤`, arbitrary meets, and binary joins, together with ideal-predicate bridges over `[NonUnitalRing A]`.
- `NonUnitalSubring.mem_sup_toNonUnitalSubring_iff`, `NonUnitalSubring.mem_toNonUnitalSubring_sup_iff`: pointwise additive-sum characterization `x ∈ S ⊔ I.toNonUnitalSubring ↔ ∃ s ∈ S, ∃ y ∈ I, s + y = x` over `[NonUnitalNonAssocRing R]`.
- `NonUnitalRingHom.quotientKerToRange`, `NonUnitalRingHom.quotientKerEquivRange`, `NonUnitalRingHom.quotientKerEquivOfRightInverse`, `NonUnitalRingHom.quotientKerEquivOfSurjective`: First Isomorphism Theorem for non-unital ring homomorphisms `f : A →ₙ+* B` between associative non-unital rings, including the computable explicit-inverse equivalence associated to a right inverse `g : B → A`.
- `NonUnitalSubring.toSupQuotient`, `NonUnitalSubring.ker_toSupQuotient`, `NonUnitalSubring.toSupQuotient_surjective`, `NonUnitalSubring.quotientInfEquivSupQuotient`, `NonUnitalSubring.quotientInfEquivMapMk`, `NonUnitalSubring.map_quotientMk_eq_top_of_sup_eq_top`, `NonUnitalSubring.quotientInfEquivOfSupEqTop`: Second (Diamond) Isomorphism Theorem `S ⧸ I|_S ≃+* (S ⊔ I) ⧸ I|_{S ⊔ I}` and image form `S ⧸ I|_S ≃+* S.map (TwoSidedIdeal.Quotient.mk I)`.
- `TwoSidedIdeal.Quotient.mem_ker_factor_iff`, `TwoSidedIdeal.Quotient.quotientKerFactorEquiv`: Third Isomorphism Theorem `(A ⧸ I) ⧸ ker (factor h) ≃+* A ⧸ J` for `I ≤ J`.
- `NonUnitalSubring.comap_map_quotientMk`, `NonUnitalSubring.map_comap_quotientMk`, `NonUnitalSubring.le_comap_quotientMk`, `NonUnitalSubring.quotientSubringOrderIso`, `NonUnitalSubring.isTwoSidedIdeal_iff_map_quotientMk`, `TwoSidedIdeal.quotientOrderIso`: Fourth (Lattice Correspondence) Theorem identifying non-unital subrings (and two-sided ideals) of `A` containing `I` order-isomorphically with those of `A ⧸ I`.
- `NonUnitalSubring.sixSubringInEvenInt`, `NonUnitalSubring.eightIdealInEvenInt`, `NonUnitalSubring.sixSubring_sup_eightIdeal_eq_top`, `NonUnitalSubring.instNontrivialQuotientEightIdealInEvenInt`, `NonUnitalSubring.no_mul_identity_quotient_eightIdealInEvenInt`, `NonUnitalSubring.sixSubringQuotientEightIdealEquiv`, `NonUnitalSubring.closure_single_zero_one_eq_strictlyUpperTriangular2Int`, `NonUnitalSubring.twoSidedIdeal_span_single_zero_one_eq_top`, `NonUnitalSubring.closure_single_zero_one_lt_span_toNonUnitalSubring`: concrete non-unital diamond quotient in `2ℤ` (`NonUnitalSubring.evenInt`) without multiplicative identity and strict closure-vs.-span separation in `Matrix (Fin 2) (Fin 2) ℤ`.

**Literature-linked results**

- *theorem, exact match* — Proves bijectivity and order-isomorphism properties for all four isomorphism theorems in non-unital rings together with the genuinely non-unital quotient `6ℤ / 8ℤ` inside `2ℤ`. (7 declarations; Jacobson 1956; Bourbaki 1998; Lang 2002)

**Sources**: [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### One-Sided and Two-Sided $s$-Unital Rings and Annihilator Lifting

`PaperLib.RingTheory.NonUnitalSubring.SUnital` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NonUnitalSubring/SUnital.lean) · 63 public theorems · 7 definitions · 809 lines

This module develops Tominaga's theory of left, right, and two-sided $s$-unital associative non-unital rings (`Ring.IsLeftSUnital`, `Ring.IsRightSUnital`, `Ring.IsSUnital`), four-way `List.TFAE` local-identity characterizations (`Ring.isLeftSUnital_tfae`, `Ring.isRightSUnital_tfae`), two-sided finite-subset local identities (`Ring.IsSUnital.exists_finset_mul_eq`), bridges from `Ring.HasLocalUnits` and `[Ring R]`, permanence under surjective homomorphisms, quotients `R ⧸ I`, equivalences, opposite rings, products, and `NonUnitalSubring.finiteSupport`, the canonical ring annihilator ideal `TwoSidedIdeal.ringAnnihilator` with quotient-$s$-unitality vanishing, and `[Nontrivial]` separation witnesses (`ℚ`, `ℕ → ℚ` finite-support direct sum, `2ℤ`, and `Matrix.topRow2Rat`).

**Main declarations**

- `Ring.IsLeftSUnital`, `Ring.IsRightSUnital`, `Ring.IsSUnital`, `Ring.isLeftSUnital_tfae`, `Ring.isRightSUnital_tfae`, `Ring.IsSUnital.exists_finset_mul_eq`, `Ring.HasLocalUnits.isSUnital`, `Ring.instIsSUnitalOfRing`, `Ring.IsLeftSUnital.top_mul_top`, `Ring.IsRightSUnital.top_mul_top`
- `Ring.isLeftSUnital_mulOpposite_iff`, `Ring.IsLeftSUnital.of_surjective`, `TwoSidedIdeal.Quotient.instIsLeftSUnital`, `TwoSidedIdeal.Quotient.instIsSUnital`, `Ring.isLeftSUnital_prod_iff`, `Ring.isLeftSUnital_pi_iff`, `NonUnitalSubring.instIsSUnitalFiniteSupportTop`
- `TwoSidedIdeal.ringAnnihilator`, `TwoSidedIdeal.toNonUnitalSubring_ringAnnihilator`, `TwoSidedIdeal.top_mul_top_eq_top_iff`, `TwoSidedIdeal.eq_bot_of_closure_mul_eq_top_of_isLeftSUnital_quotient`, `TwoSidedIdeal.eq_bot_of_le_ringAnnihilator_of_isLeftSUnital_quotient`, `TwoSidedIdeal.eq_bot_of_le_ringAnnihilator_of_isRightSUnital_quotient`
- `Ring.isSUnital_rat`, `Ring.isSUnital_finiteSupport_nat_rat`, `Ring.not_isUnital_finiteSupport_nat_rat`, `Ring.not_isLeftSUnital_evenInt`, `Matrix.topRow2Rat`, `Matrix.isLeftSUnital_topRow2Rat`, `Matrix.not_isRightSUnital_topRow2Rat`

**Literature-linked results**

- *theorem, exact match* — Proves Tominaga's finite-subset s-unitality characterization, implication from local units to s-unitality, idempotency `R² = R`, annihilator vanishing modulo s-unital quotients, and the `topRow2Rat` separation witness. (9 declarations; Tominaga 1976; Abrams 1983; Lam 1999)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Tominaga 1976](https://doi.org/10.18926/mjou/33804), *On s-unital rings*; [Abrams 1983](https://doi.org/10.1080/00927878308822881), *Morita equivalence for rings with local units*


### Infinite Ramsey Extraction and Zero-Product Sequences in Non-Unital Rings

`PaperLib.RingTheory.NonUnitalSubring.ZeroProductSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/NonUnitalSubring/ZeroProductSequence.lean) · 3 public theorems · 1 definitions · 608 lines

Infinite Ramsey extraction for monotone tuples and Laffey's zero-product / finite-value product lemmas for injective sequences in associative non-unital rings, proved under standard Lean axioms.

**Main declarations**

- `NonUnitalRing.exists_infinite_isMulCommutative_of_injective_pair_mul_finite`: if pairwise products $w_i w_j$ ($i \ne j$) of an injective sequence lie in a finite set, then $R$ contains an infinite multiplicatively commutative non-unital subring.
- `NonUnitalRing.exists_infinite_isMulCommutative_of_injective_tuple_mul_zero`: if all ordered $(m+2)$-fold products of distinct terms of an injective sequence vanish, then $R$ contains an infinite multiplicatively commutative non-unital subring.
- `NonUnitalRing.exists_infinite_isMulCommutative_of_injective_tuple_mul_finite`: if all ordered $(m+2)$-fold products of distinct terms of an injective sequence lie in a finite set, then $R$ contains an infinite multiplicatively commutative non-unital subring.

**Literature-linked results**

- *theorem, exact match* — Proves that an infinite sequence in a non-unital ring with finite pairwise/tuple product images yields an infinite commutative non-unital subring. (3 declarations; Laffey 1972; Lam 2001)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Herstein 1994](https://doi.org/10.5948/upo9781614440154), *Noncommutative Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Laffey 1972](https://doi.org/10.1112/blms/4.1.3), *On Commutative Subrings of Infinite Rings*


