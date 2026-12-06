# Ring

Area `PaperLib.Algebra.Ring` of DeepMind's PaperLib: 15 modules, 898 public theorems, 175 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CommutatorLadder` | 81 | Pincherle–Weyl Commutators, Associator Defects, and Quiver Word Normal Forms |
| `FormallyRealLevel` | 10 | Lam's Level Invariance and Semireal Dual-Number Extensions |
| `FormallyRealSign` | 56 | Formally Real and Semireal Permanence, Lam's Level, and Graded Sign Characters |
| `GammaRing/Basic` | 103 | $\Gamma$-Rings of Barnes and Nobusawa |
| `GammaRing/Ideal` | 40 | Ideals and Prime $\Gamma$-Rings |
| `GammaRing/Peirce` | 53 | Virtual Peirce Complements and Peirce Decompositions in $\Gamma$-Rings |
| `IdempotentCayley` | 43 | Central Idempotents, Jacobson--Cline Inverses, and Algebraic Cayley Charts |
| `InnerAut` | 43 | Inner Ring Automorphisms and Square-Zero Unipotent Units |
| `InversionIdentity` | 34 | Additive Inversion-Power Identities, Unit-Conjugation Transport, and Division-Ring Classification |
| `MobiAlgebra/Basic` | 84 | Mobility Algebras and Affine Mobi Spaces |
| `PowerCongruence` | 50 | Noncommutative Taylor Remainders, Lucas Powers, $p^k$-Congruences, and Ring Actions |
| `SubstructureQuotient` | 99 | Noncommutative Relation Quotients, Multiplier Rings, and Substructure Correspondence |
| `UnitVanishingSum` | 61 | Vanishing Unit Sums in Rings and Kneser's Upper Bound |
| `ZPlusRing/Basic` | 84 | Unital $\mathbb{Z}_+$-Rings, $\mathbb{Z}_+$-Modules, Submodules, and Isomorphisms |
| `ZPlusRing/Constructions` | 57 | Functorial Constructions, Group Rings, and Benchmark Witnesses for $\mathbb{Z}_+$-Modules |

### Pincherle–Weyl Commutators, Associator Defects, and Quiver Word Normal Forms

`PaperLib.Algebra.Ring.CommutatorLadder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Ring/CommutatorLadder.lean) · 81 public theorems · 10 definitions · 986 lines

This module extends `TauCeti.Algebra.Ring.Commutator`, `TauCeti.Algebra.Ring.Commute`, `TauCeti.Algebra.Ring.Associator`, `TauCeti.Algebra.Ring.LadderValley`, and `TauCeti.Algebra.Ring.ThreeArmVanishing` across associative and non-associative rings:

1. **Pincherle–Weyl commutation, Kleinecke–Shirokov nilpotency, and unipotent commutators**: Pincherle's polynomial commutation identity, iterated adjoint Weyl power formulas, Kleinecke–Shirokov nilpotency for additive and bundled derivations together with its mod-`p` truncated-polynomial obstruction, and the exact quartic group commutator of square-zero units.
2. **Lambe–Stasheff homotopy normalization and Kleinfeld's commutator–associator defect**: one-step square-zero normalization `Ring.normalizeHomotopy d h = h * d * h`, projector idempotence, the bundled `R`-trilinear associator `LinearMap.associator`, and Kleinfeld's identity (`associator_kleinfeld`).
3. **Peak-to-valley ladder conversion, star duality, and sharp star-quiver vanishing**: peak words `TauCeti.ladderPeak`, peak-to-valley sign conversion and negative-bottom vanishing, `StarMul` dualities, `|L| ≤ 1, 2` star-quiver vanishing, and explicit `Fin 3` (`6 × 6`) and `Fin 4` (`3 × 3`) integer matrix sharpness witnesses.

**Main declarations**

- `Polynomial.mul_aeval_eq_aeval_mul_add`, `Polynomial.aeval_commutator_eq`, `Ring.iterate_commutator_pow_eq_descFactorial_nsmul`: Pincherle–Weyl commutation formulas.
- `AddMonoidHom.iterate_pow_self_eq_factorial_nsmul`, `AddMonoidHom.pow_apply_eq_zero_of_iterate_eq_zero`, `Derivation.iterate_pow_eq_zero_of_lt`, `Polynomial.truncPolyPrimeDeriv`: Kleinecke–Shirokov nilpotency and its mod-`p` obstruction.
- `Units.val_commutatorElement_eq_one_add_lie_sub_add_add`: quartic unipotent group commutator.
- `Ring.normalizeHomotopy`, `LinearMap.associator`, `associator_kleinfeld`: square-zero homotopy normalization, trilinear associator, and Kleinfeld's identity.
- `TauCeti.ladderPeak`, `TauCeti.ladderPeak_eq_neg_one_pow_mul_ladderValley`, `TauCeti.star_ladderValley`, `TauCeti.mul_mul_eq_zero_of_card_le_two`, `TauCeti.threeArmSharpU`, `TauCeti.fourArmSharpU`: ladder peak conversion, star duality, and sharp star-quiver vanishing.

**Literature-linked results**

- *theorem, exact match* — Pincherle–Weyl polynomial commutation formulas, Kleinecke–Shirokov nilpotency of iterated commutators, unipotent commutators, associator defects, and quiver-word ladder normal forms. (81 declarations; Kleinecke 1957; Lam 2001; Herstein 1994; Jacobson 1956)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Jacobson 1956](https://doi.org/10.1090/coll/037), *Structure of Rings*; [Kleinecke 1957](https://doi.org/10.1090/s0002-9939-1957-0087914-4), *On operator commutators*; [Herstein 1994](https://doi.org/10.5948/upo9781614440154), *Noncommutative Rings*


### Lam's Level Invariance and Semireal Dual-Number Extensions

`PaperLib.Algebra.Ring.FormallyRealLevel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Ring/FormallyRealLevel.lean) · 10 public theorems · 0 definitions · 151 lines

This module establishes invariance of Lam's level `Ring.level` (`Stufe`) under ring equivalences on subrings, multiplicative opposites, and self-endomorphism rings `Module.End R R`, together with the separation between semireality (`Ring.level = ⊤`) and formal reality via dual-number rings.

**Main results**

- **Level invariance**: `PaperLib.Algebra.Ring.ringLevel_subring_map_ringEquiv`, `PaperLib.Algebra.Ring.ringLevel_subring_comap_ringEquiv`, `PaperLib.Algebra.Ring.ringLevel_mulOpposite`, `PaperLib.Algebra.Ring.ringLevel_end_self`, `PaperLib.Algebra.Ring.isSemireal_end_self_iff`, and `PaperLib.Algebra.Ring.ringLevel_eq_top_of_isFormallyReal`.
- **Dual-number separation of semireality from formal reality**: `PaperLib.Algebra.Ring.not_isFormallyReal_of_exists_sq_zero_ne_zero`, `PaperLib.Algebra.Ring.isSemireal_dualNumber`, `PaperLib.Algebra.Ring.ringLevel_dualNumber_eq_top`, and `PaperLib.Algebra.Ring.not_isFormallyReal_dualNumber`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.Algebra.Ring.FormallyRealLevel`: Invariance of Lam's ring level (Stufe) under ring isomorphisms, opposite rings, and self-endomorphism rings, formal reality versus semireality, and separation of semireal non-formally-real rings via dual numbers. (10 declarations; Lam 1984; Lam 1999)

**Sources**: [Lam 1984](https://doi.org/10.1216/rmj-1984-14-4-767), *An introduction to real algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Formally Real and Semireal Permanence, Lam's Level, and Graded Sign Characters

`PaperLib.Algebra.Ring.FormallyRealSign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Ring/FormallyRealSign.lean) · 56 public theorems · 7 definitions · 898 lines

Flags: 1 formalization caveat

This module develops the structural hierarchy and permanence properties of formally real and semireal rings across homomorphisms, products, opposite rings, subrings, polynomials, formal power series, and matrix rings, introduces Lam's level invariant `Ring.level` (`Stufe`) with its exact semireal and cyclic-ring evaluations, and establishes the universal `ℤ`-graded sign character into central units together with noncommutative alternating telescoping sums.

**Main declarations**

- `IsFormallyReal.toIsSemireal`, `IsFormallyReal.instSubsingleton`, `not_isSemireal_of_subsingleton`, `isFormallyReal_punit`, `not_isSemireal_punit`, `isReduced_rat_prod_zmod_two`, `isSemireal_rat_prod_zmod_two`, `not_isFormallyReal_rat_prod_zmod_two`: hierarchy between `IsFormallyReal` and `IsSemireal`, trivial-ring sharpness, and the reduced commutative separation witness `ℚ × ZMod 2`.
- `IsSemireal.comap`, `RingEquiv.isSemireal_iff`, `IsFormallyReal.of_injective`, `RingEquiv.isFormallyReal_iff`, `Prod.instIsFormallyReal`, `Pi.instIsFormallyReal`, `isFormallyReal_mulOpposite_iff`, `MulOpposite.instIsFormallyReal`, `Subring.instIsFormallyReal`, `PowerSeries.instIsFormallyReal`, `Polynomial.instIsFormallyReal`, `Matrix.not_isFormallyReal`, `Matrix.eq_zero_of_sum_transpose_mul_self_eq_zero`: pullback and categorical/series permanence of semireality and formal reality, failure of `IsFormallyReal` on `Matrix I I R` for `|I| ≥ 2`, and trace positivity `∑ k ∈ s, (A k)ᵀ * A k = 0 → ∀ k ∈ s, A k = 0`.
- `Ring.level`, `Ring.level_def`, `Ring.one_le_level`, `Ring.level_ne_zero`, `Ring.level_eq_top_iff_isSemireal`, `Ring.level_le_iff`, `Ring.le_level_iff`, `Ring.level_le_of_ringHom`, `RingEquiv.level_eq`, `Ring.level_subsingleton`, `Ring.level_zmod_two`, `Ring.level_zmod_three`, `Ring.level_zmod_four`: Lam's level (`Stufe`) valued in `ℕ∞`, semireal characterization, antitone functoriality, and exact cyclic evaluations including `s(ℤ/4ℤ) = 3`.
- `TauCeti.commute_negOnePowCast`, `TauCeti.negOnePowCast_mem_center`, `map_negOnePowCast`, `Units.negOnePowHom`, `Subring.centerUnitsNegOnePowHom`, `Subring.centerNegOnePowCast`, `TauCeti.negOnePowCast_sum_of_ring`, `TauCeti.negOnePowCast_eq_prod_center`, `Int.negOnePow_mul_pred_div_two_eq_one_iff`, `TauCeti.sum_range_negOnePowCast_noncomm_telescope`, `Matrix.noncommTelescopeAlpha`, `Matrix.noncommTelescopeBeta`, `Matrix.noncommTelescopeGamma`, `Matrix.noncommTelescopeAlpha_mul_beta_ne`: universal `ℤ`-graded central unit sign homomorphisms, finite-sum multiplicativity over arbitrary associative rings, `4`-periodic triangular signs, and ordered noncommutative alternating telescoping sums with an explicit noncommuting `2 × 2` integer matrix witness.

**Literature-linked results**

- *theorem, exact match* — Permanence properties of formally real and semireal rings under ring constructions, Lam's level invariant Ring.level (Stufe) with cyclic-ring evaluations, and graded sign characters. (56 declarations; Lam 1984; Pfister 1965; Lam 2004; Scharlau 1985)

**Sources**: [Lam 2004](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Lam 1984](https://doi.org/10.1216/rmj-1984-14-4-767), *An introduction to real algebra*; [Pfister 1965](https://doi.org/10.1112/jlms/s1-40.1.159), *Zur Darstellung von -1 Als Summe von Quadraten in Einem Körper*


### $\Gamma$-Rings of Barnes and Nobusawa

`PaperLib.Algebra.Ring.GammaRing.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Ring/GammaRing/Basic.lean) · 103 public theorems · 13 definitions · 1,006 lines

Foundational algebraic theory of $\Gamma$-rings in the sense of Nobusawa (1964) and Barnes (1966) on genuine additive commutative group carriers:

1. **Barnes and Nobusawa $\Gamma$-rings (`PaperLib.GammaRing`, `PaperLib.NobusawaGammaRing`)**: ternary $\Gamma$-multiplication $\mathrm{gmul} : M \to \Gamma \to M \to M$, bundled tri-additive homomorphism `PaperLib.GammaRing.gmulAddHom`, zero/negation/subtraction/scalar/finite-sum laws, and Nobusawa's duality theorem (`PaperLib.NobusawaGammaRing.dualGammaRing`).
2. **Iterated alternating $\Gamma$-products (`PaperLib.GammaRing.gmulChain`, `PaperLib.GammaRing.gmulSeq`)**: alternating chains $x_0 \gamma_0 x_1 \cdots \gamma_{m-1} x_m$ and general-length products with `Fin.snoc` and `Fin.cons` recursion, zero-factor annihilation, and coordinatewise `Function.update` additivity.
3. **$\gamma$-Unities and $\gamma$-idempotents (`PaperLib.GammaRing.IsGammaUnity`, `PaperLib.GammaRing.IsGammaIdempotent`, `PaperLib.GammaRing.IsNontrivialGammaIdempotent`)**: two-sided $\gamma$-unities, uniqueness of $\gamma$-unities, nonzero $\gamma$-idempotents, and nontrivial $\gamma$-idempotents.
4. **Canonical carriers and separation benchmarks**: global instances on rectangular matrices (`PaperLib.Matrix.instGammaRing`, `PaperLib.Matrix.instNobusawaGammaRing`), linear maps (`PaperLib.LinearMap.instGammaRing`), and binary products (`PaperLib.Prod.instGammaRing`, `PaperLib.Prod.instNobusawaGammaRing`), scoped self and algebra instances (`PaperLib.GammaRing.ofNonUnitalRing`, `PaperLib.NobusawaGammaRing.ofRing`, `PaperLib.GammaRing.ofAlgebra`, `PaperLib.GammaRing.ofNonUnitalAlgebra`), rectangular separation on `Matrix (Fin 2) (Fin 3) ℚ`, and Barnes vs Nobusawa separation on `(ℤ × ℤ, ℤ)`.

**Main definitions**

- `PaperLib.GammaRing`, `PaperLib.NobusawaGammaRing`: Barnes and Nobusawa $\Gamma$-ring typeclasses.
- `PaperLib.GammaRing.gmulAddHom`: bundled tri-additive homomorphism $M \to_+ \Gamma \to_+ M \to_+ M$.
- `PaperLib.NobusawaGammaRing.dualGammaRing`: Nobusawa's dual Barnes $\Gamma$-ring structure on $(\Gamma, M)$.
- `PaperLib.GammaRing.gmulChain`, `PaperLib.GammaRing.gmulSeq`: iterated alternating $\Gamma$-products.
- `PaperLib.GammaRing.IsGammaUnity`, `PaperLib.GammaRing.IsGammaIdempotent`, `PaperLib.GammaRing.IsNontrivialGammaIdempotent`: $\gamma$-unities, $\gamma$-idempotents, and nontrivial $\gamma$-idempotents.
- `PaperLib.Matrix.instGammaRing`, `PaperLib.Matrix.instNobusawaGammaRing`, `PaperLib.LinearMap.instGammaRing`, `PaperLib.Prod.instGammaRing`, `PaperLib.Prod.instNobusawaGammaRing`, `PaperLib.GammaRing.ofNonUnitalRing`, `PaperLib.NobusawaGammaRing.ofRing`, `PaperLib.GammaRing.ofAlgebra`, `PaperLib.GammaRing.ofNonUnitalAlgebra`: canonical $\Gamma$-ring structures on matrices, linear maps, products, rings, and algebras.

**Main results**

- `PaperLib.NobusawaGammaRing.gmulDual_add_left`, `PaperLib.NobusawaGammaRing.gmulDual_assoc`: automatic tri-additivity and associativity of the dual product in Nobusawa $\Gamma$-rings.
- `PaperLib.GammaRing.gmulChain_snoc`, `PaperLib.GammaRing.gmulChain_cons`, `PaperLib.GammaRing.gmulChain_update_add`: recursion and coordinatewise additivity of iterated $\Gamma$-products.
- `PaperLib.GammaRing.IsGammaUnity.eq_of_isGammaUnity`, `PaperLib.GammaRing.isNontrivialGammaIdempotent_iff_ne_of_isGammaUnity`: uniqueness of $\gamma$-unities and characterization of nontrivial $\gamma$-idempotents.
- `PaperLib.Matrix.not_isGammaUnity_of_card_ne`, `PaperLib.Matrix.not_isGammaUnity_fin_two_three_rat`, `PaperLib.Matrix.exists_isNontrivialGammaIdempotent_fin_two_three_rat`, `PaperLib.GammaRing.not_exists_gmulDual_prod_int_algebra`: rectangular matrix and Barnes vs Nobusawa separation results.

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Jacobson 1956](https://doi.org/10.1090/coll/037), *Structure of Rings*; [Nobusawa 1964](https://doi.org/10.18910/12354), *On a generalization of the ring theory*; [Barnes 1966](https://doi.org/10.2140/pjm.1966.18.411), *On the Γ-rings of Nobusawa*; [Luh 1969](https://doi.org/10.1307/mmj/1029000167), *On the theory of simple Γ-rings*


### Ideals and Prime $\Gamma$-Rings

`PaperLib.Algebra.Ring.GammaRing.Ideal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Ring/GammaRing/Ideal.lean) · 40 public theorems · 15 definitions · 1,105 lines

Foundational ideal theory of Barnes $\Gamma$-rings in the sense of Barnes (1966) on genuine additive commutative group carriers:

1. **Subset ternary product (`PaperLib.GammaRing.subsetMul`)**: additive submonoid closure of ternary $\Gamma$-products $A \Theta B$, monotonicity, empty and zero annihilation, negation closure when at least one factor is negation-closed (`PaperLib.GammaRing.subsetMulAddSubgroup`, `PaperLib.GammaRing.subsetMul_addSubgroup`), ternary associativity (`PaperLib.GammaRing.subsetMul_assoc`), and elementwise vanishing (`PaperLib.GammaRing.subsetMul_singleton_univ_eq_zero_iff`).
2. **One-sided and two-sided ideals (`PaperLib.GammaRing.RightIdeal`, `PaperLib.GammaRing.LeftIdeal`, `PaperLib.GammaRing.Ideal`)**: complete lattice structures, ideal multiplication (`PaperLib.GammaRing.idealMul`), principal ideal generation (`PaperLib.GammaRing.idealSpan`), and the four-summand characterization of principal ideals (`PaperLib.GammaRing.mem_idealSpan_singleton_iff`).
3. **Prime ideals and Barnes's primeness theorem (`PaperLib.GammaRing.IsPrimeIdeal`, `PaperLib.GammaRing.IsPrimeGammaRing`, `PaperLib.GammaRing.isPrimeGammaRing_iff_gmul_eq_zero`)**: equivalence of ideal-theoretic primeness $AB = 0 \implies A = 0 \lor B = 0$ and the elementwise condition $(a \Gamma M \Gamma b = 0 \implies a = 0 \lor b = 0)$.
4. **Canonical prime and non-prime examples**: primeness of full square matrix $\Gamma$-rings $M_n(R)$ over prime unital rings (`PaperLib.Matrix.isPrimeGammaRing`, `PaperLib.Matrix.isPrimeGammaRing_of_noZeroDivisors`), and non-primeness of binary Cartesian products `PaperLib.Prod.not_isPrimeGammaRing` and `PaperLib.Prod.not_isPrimeGammaRing_right`.

**Main definitions**

- `PaperLib.GammaRing.subsetMul`, `PaperLib.GammaRing.subsetMulAddSubgroup`: ternary subset product and its additive subgroup structure.
- `PaperLib.GammaRing.RightIdeal`, `PaperLib.GammaRing.LeftIdeal`, `PaperLib.GammaRing.Ideal`: right, left, and two-sided ideals of a Barnes $\Gamma$-ring with complete lattice structures.
- `PaperLib.GammaRing.idealMul`, `PaperLib.GammaRing.idealSpan`, `PaperLib.GammaRing.twoSidedMulIdeal`, `PaperLib.GammaRing.leftIdealMul`: ideal product and generated ideals.
- `PaperLib.GammaRing.IsPrimeIdeal`, `PaperLib.GammaRing.IsPrimeGammaRing`: prime ideals and prime $\Gamma$-rings.
- `PaperLib.Prod.gammaRingRight`: Cartesian product $\Gamma$-ring over a common parameter group.

**Main results**

- `PaperLib.GammaRing.subsetMul_addSubgroup`, `PaperLib.GammaRing.subsetMul_assoc`, `PaperLib.GammaRing.subsetMul_singleton_univ_eq_zero_iff`: closure, associativity, and vanishing of ternary subset products.
- `PaperLib.GammaRing.idealMul_le_inf`, `PaperLib.GammaRing.idealMul_le_iff`, `PaperLib.GammaRing.mem_idealSpan_singleton_iff`: ideal product universal property and the four-summand principal ideal characterization.
- `PaperLib.GammaRing.isPrimeGammaRing_iff_gmul_eq_zero`: Barnes's elementwise characterization of prime $\Gamma$-rings.
- `PaperLib.Matrix.isPrimeGammaRing`, `PaperLib.Matrix.isPrimeGammaRing_of_noZeroDivisors`, `PaperLib.Prod.not_isPrimeGammaRing`, `PaperLib.Prod.not_isPrimeGammaRing_right`: prime matrix $\Gamma$-rings and non-prime product $\Gamma$-rings.

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Jacobson 1956](https://doi.org/10.1090/coll/037), *Structure of Rings*; [Barnes 1966](https://doi.org/10.2140/pjm.1966.18.411), *On the Γ-rings of Nobusawa*; [Coppage & Luh 1971](https://doi.org/10.2969/jmsj/02310040), *Radicals of gamma rings*; [Kyuno 1978](https://doi.org/10.2140/pjm.1978.75.185), *On prime gamma rings*; [Luh 1969](https://doi.org/10.1307/mmj/1029000167), *On the theory of simple Γ-rings*


### Virtual Peirce Complements and Peirce Decompositions in $\Gamma$-Rings

`PaperLib.Algebra.Ring.GammaRing.Peirce` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Ring/GammaRing/Peirce.lean) · 53 public theorems · 13 definitions · 802 lines

Peirce decomposition theory for $\gamma_0$-idempotents in Barnes $\Gamma$-rings that need not possess a $\gamma_0$-unity:

1. **Virtual Peirce complements (`PaperLib.GammaRing.PeirceComplement`)**: a pair of additive operators $e_2 : \Gamma \to M \to M$ and $e_2' : M \to \Gamma \to M$ modeling left and right multiplication by a virtual complement $1 - e_1$ via $e_2(\gamma_0, a) = a - e_1\gamma_0 a$, $e_2'(a, \gamma_0) = a - a\gamma_0 e_1$, and $e_2'(a, \alpha)\beta b = a\alpha e_2(\beta, b)$, together with the virtual $\gamma_0$-unity operations `gmulVirtualOneLeft` and `gmulVirtualOneRight`.
2. **Orthogonality, Peirce projections, and four-summand direct sum (`PaperLib.GammaRing.PeirceComplement.proj`, `PaperLib.GammaRing.PeirceComplement.summand`, `PaperLib.GammaRing.PeirceComplement.peirce_decomp`, `PaperLib.GammaRing.PeirceComplement.gmul_mem_summand`, `PaperLib.GammaRing.PeirceComplement.gmul_gamma_eq_zero_of_ne`)**: idempotence and pairwise orthogonality of the four Peirce projections $P_{ij}$ ($i, j \in \mathrm{Fin}\;2$), four-part direct-sum decomposition $M = M_{00} \oplus M_{01} \oplus M_{10} \oplus M_{11}$, multiplicative grading $M_{ij}\Gamma M_{kl} \subseteq M_{il}$, and $\gamma_0$-orthogonality $M_{ij}\gamma_0 M_{kl} = \{0\}$ for $j \neq k$.
3. **Automatic outer associativity and $\Gamma$-additivity (`PaperLib.GammaRing.PeirceComplement.gmul_e₂'_assoc_of_right_nondeg`, `PaperLib.GammaRing.PeirceComplement.e₂_gmul_assoc_of_left_nondeg`)**: outer associativity and additivity in the $\Gamma$-argument derived from right or left faithfulness of multiplication.
4. **Canonical unital realization, prime-ring conditions, and non-unital separation (`PaperLib.GammaRing.PeirceComplement.ofIsGammaUnity`, `PaperLib.GammaRing.PeirceComplement.primeUnital_conditions`, `PaperLib.GammaRing.EvenOffDiagMat2Z`, `PaperLib.GammaRing.evenOffDiagPeirceComplement`)**: realization $e_2(\alpha, a) = (u - e_1)\alpha a$ when a $\gamma_0$-unity $u$ exists, prime-ring nondegeneracy consequences, and an explicit non-unital $2 \times 2$ integer matrix $\Gamma$-ring admitting no $\gamma$-unity yet possessing a nontrivial $1$-idempotent with a genuine virtual Peirce complement.

**Main definitions**

- `PaperLib.GammaRing.PeirceComplement`: virtual Peirce complement of an element $e_1 \in M$ at $\gamma_0 \in \Gamma$.
- `PaperLib.GammaRing.PeirceComplement.gmulVirtualOneLeft`, `PaperLib.GammaRing.PeirceComplement.gmulVirtualOneRight`: virtual unity actions $\alpha \cdot a \mapsto e_1\alpha a + e_2(\alpha, a)$ and $a \cdot \alpha \mapsto a\alpha e_1 + e_2'(a, \alpha)$.
- `PaperLib.GammaRing.PeirceComplement.proj`, `PaperLib.GammaRing.PeirceComplement.summand`: the four Peirce projections $M \to_+ M$ and Peirce summands `AddSubgroup M` indexed by `Fin 2 × Fin 2`.
- `PaperLib.GammaRing.PeirceComplement.ofIsGammaUnity`: canonical virtual Peirce complement induced by a $\gamma_0$-unity.
- `PaperLib.GammaRing.EvenOffDiagMat2Z`, `PaperLib.GammaRing.evenOffDiagE00`, `PaperLib.GammaRing.evenOffDiagPeirceComplement`: non-unital $2 \times 2$ integer matrix subring separation witness.

**Main results**

- `PaperLib.GammaRing.PeirceComplement.proj_proj`, `PaperLib.GammaRing.PeirceComplement.peirce_decomp`, `PaperLib.GammaRing.PeirceComplement.peirce_decomp_unique`, `PaperLib.GammaRing.PeirceComplement.gmul_mem_summand`, `PaperLib.GammaRing.PeirceComplement.gmul_gamma_eq_zero_of_ne`: four-summand direct sum decomposition, multiplicative grading, and $\gamma_0$-orthogonality.
- `PaperLib.GammaRing.PeirceComplement.gmul_e₂'_assoc_of_right_nondeg`, `PaperLib.GammaRing.PeirceComplement.e₂_gmul_assoc_of_left_nondeg`: outer associativity and $\Gamma$-additivity under nondegeneracy.
- `PaperLib.GammaRing.PeirceComplement.primeUnital_conditions`: annihilator and corner nondegeneracy properties in prime $\Gamma$-rings with a $\gamma_0$-unity and nontrivial $\gamma_0$-idempotent.
- `PaperLib.GammaRing.not_isGammaUnity_evenOffDiagMat2Z`, `PaperLib.GammaRing.isNontrivialGammaIdempotent_evenOffDiagE00`: separation of virtual Peirce complements from $\gamma$-unities.

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Jacobson 1956](https://doi.org/10.1090/coll/037), *Structure of Rings*; [Luh 1969](https://doi.org/10.1307/mmj/1029000167), *On the theory of simple Γ-rings*; [Kyuno 1978](https://doi.org/10.2140/pjm.1978.75.185), *On prime gamma rings*; [Barnes 1966](https://doi.org/10.2140/pjm.1966.18.411), *On the Γ-rings of Nobusawa*


### Central Idempotents, Jacobson--Cline Inverses, and Algebraic Cayley Charts

`PaperLib.Algebra.Ring.IdempotentCayley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Ring/IdempotentCayley.lean) · 43 public theorems · 7 definitions · 843 lines

This module develops Boolean symmetric differences and Peirce arithmetic for central idempotents, componentwise unit involutions, Jacobson's explicit inverse formula and Cline's quasiregular shift, smooth numeral invertibility, Hadamard sum-difference automorphisms, and rational normal forms, functoriality, and star compatibility for the algebraic Cayley chart. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.RingEquiv.centralIdempotentsBoolRingEquiv`: Boolean-ring isomorphism `AsBoolRing (TauCeti.centralIdempotents R) ≃+* AsBoolRing (TauCeti.centralIdempotents S)` induced by a ring isomorphism `f : R ≃+* S`.
- `PaperLib.Units.oneSubMulSwap`: two-sided unit `1 - b * a` with explicit inverse `1 + b * ↑u⁻¹ * a` whenever `(u : R) = 1 - a * b`.
- `PaperLib.Prod.sumSubLinearEquiv`: Hadamard sum-difference `R`-linear automorphism `(x, y) ↦ (x + y, x - y)` on `M × M` when `2` is invertible in `R`.

**Main results**

- `PaperLib.Ring.coe_centralIdempotents_symmDiff`, `PaperLib.Ring.exists_nontrivial_centralIdempotent_prod_zmod_two`: symmetric difference coercion and nontriviality witness for `TauCeti.centralIdempotents`.
- `PaperLib.Ring.mul_add_one_sub_mul_of_mem_centralIdempotents`, `PaperLib.Ring.pow_add_one_sub_mul_of_mem_centralIdempotents`, `PaperLib.Ring.isUnit_mul_add_one_sub_mul_iff`, `PaperLib.Ring.isUnit_mul_add_one_sub_mul`: noncommutative Peirce arithmetic, positive powers, and corner unit characterizations.
- `PaperLib.IsIdempotentElem.symmDiff`, `PaperLib.IsIdempotentElem.unitsInvPart_trans`, `PaperLib.IsIdempotentElem.unitsInvPart_comp`, `PaperLib.IsIdempotentElem.unitsInvPart_eq_self_iff`, `PaperLib.IsIdempotentElem.exists_unitsInvPart_zmod_fifteen`: commutative idempotent symmetric difference, composition law, fixed-point criterion, and `(ZMod 15)ˣ` witness.
- `PaperLib.Ring.inverse_one_sub_mul_swap`, `PaperLib.Ring.inverse_one_sub_mul_swap_int_counterexample`, `PaperLib.Ring.circle_inv_mul_swap_left`, `PaperLib.Ring.circle_inv_mul_swap_right`, `PaperLib.Ring.isQuasiregular_mul_comm`, `PaperLib.Nat.isUnit_cast_iff_forall_primeFactors`, `PaperLib.Prod.sumSubLinearEquiv_sq`: Jacobson's `Ring.inverse` formula and `ℤ` counterexample, Cline's quasiregular shift, smooth numeral invertibility, and square of the Hadamard transform.
- `PaperLib.Ring.isUnit_one_add_iff_isUnit_one_sub`, `PaperLib.Ring.cayleyParam_eq_mul_inverse_one_sub_mul`, `PaperLib.Ring.cayleyParam_eq_mul_one_add_mul_inverse_one_sub`, `PaperLib.Ring.isUnit_one_sub_mul_of_isUnit_add`, `PaperLib.Ring.cayleyCoord_eq_neg_one_add_mul_mul_inverse`, `PaperLib.Ring.map_cayleyParam`, `PaperLib.Ring.map_cayleyCoord`, `PaperLib.Ring.units_conj_cayleyParam`, `PaperLib.Ring.units_conj_cayleyCoord`, `PaperLib.Ring.star_cayleyParam_eq_neg_iff`, `PaperLib.Ring.exists_star_cayleyParam_skew_matrix_rat`, `PaperLib.Ring.exists_star_cayleyParam_not_skew_matrix_rat`: rational normal forms, functoriality, inner-conjugation equivariance, and star compatibility of `TauCeti.cayleyParam` and `TauCeti.cayleyCoord` with `Matrix (Fin 4) (Fin 4) ℚ` witnesses.

**Literature-linked results**

- *theorem, exact match* — Boolean symmetric difference and Peirce arithmetic on central idempotents, unit involutions, Jacobson–Cline inverse identities, and algebraic Cayley charts. (43 declarations; Shi, Chen, Li & Zhou 2020; Lam 2001; Lam 1999; Jacobson 1956)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Shi, Chen, Li & Zhou 2020](https://doi.org/10.1080/00927872.2020.1752226), *Jacobson’s lemma and Cline’s formula for generalized inverses in a ring with involution*; [Jacobson 1956](https://doi.org/10.1090/coll/037), *Structure of Rings*


### Inner Ring Automorphisms and Square-Zero Unipotent Units

`PaperLib.Algebra.Ring.InnerAut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Ring/InnerAut.lean) · 43 public theorems · 4 definitions · 403 lines

This module develops square-zero unipotent units in unital rings together with the conjugation homomorphism, normal inner automorphism subgroup, and innerness predicate for semiring automorphisms, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Square-zero unipotent units (`Units.ofSqZero`)**: for any element `u` of a ring `R` satisfying `u ^ 2 = 0`, constructs the unit `1 + u` with explicit inverse `1 - u`, together with its evaluation, zero, negation, orthogonal multiplication, injectivity, and ring-homomorphism functoriality API.
2. **Inner ring automorphisms (`RingAut.conj`, `RingAut.innerSubgroup`)**: defines the conjugation homomorphism `RingAut.conj : Rˣ →* RingAut R` via `ConjAct.unitsMulSemiringAction` and `MulSemiringAction.toRingAut`, identifies its kernel with the units lying in `Subsemiring.center R`, proves equivariance under `Units.map`, establishes normality of `RingAut.innerSubgroup R := (RingAut.conj (R := R)).range` in `RingAut R`, expands conjugation by `Units.ofSqZero`, and proves triviality over commutative semirings.
3. **Innerness predicate (`RingEquiv.IsInnerAut`) and nontrivial witnesses**: develops the subgroup closure, conjugation invariance, and ring-isomorphism transport API for `RingEquiv.IsInnerAut`, characterizes innerness on commutative semirings as equality with `RingEquiv.refl`, and exhibits both a non-identity inner automorphism of `Matrix (Fin 2) (Fin 2) (ZMod 2)` induced by `Units.ofSqZero (Matrix.single 1 0 1)` and a non-inner automorphism `RingEquiv.prodComm` of `ℤ × ℤ`.

**Main definitions**

- `Units.ofSqZero`: unipotent unit `1 + u` associated to a square-zero element `u` of a ring `R`, with explicit inverse `1 - u`.
- `RingAut.conj`: conjugation group homomorphism `Rˣ →* RingAut R` induced by `ConjAct Rˣ`.
- `RingAut.innerSubgroup`: normal subgroup `(RingAut.conj (R := R)).range` of inner ring automorphisms of `R`.
- `RingEquiv.IsInnerAut`: predicate asserting that a ring automorphism `φ : R ≃+* R` lies in `RingAut.innerSubgroup R`.

**Main results**

- `Units.val_ofSqZero`, `Units.val_inv_ofSqZero`, `Units.ofSqZero_zero`, `Units.ofSqZero_neg`, `Units.ofSqZero_mul_ofSqZero`, `Units.ofSqZero_eq_ofSqZero_iff`, `Units.ofSqZero_eq_one_iff`, `Units.map_ofSqZero`: algebraic API for square-zero unipotent units.
- `RingAut.conj_apply`, `RingAut.conj_symm_apply`, `RingAut.conj_one`, `RingAut.conj_mul`, `RingAut.conj_inv`, `RingAut.conj_eq_one_iff`, `RingAut.mem_ker_conj_iff`, `RingAut.conj_unitsMap`, `RingAut.conj_unitsMap_ringEquiv`, `RingAut.conj_ofSqZero_apply`, `RingAut.conj_ofSqZero_symm_apply`, `RingAut.conj_eq_one`: conjugation homomorphism properties, centralizer kernel, functoriality, and commutative triviality.
- `RingAut.mem_innerSubgroup_iff`, `RingAut.conj_mem_innerSubgroup`, `RingAut.instNormalInnerSubgroup`, `RingAut.innerSubgroup_eq_bot`: normal subgroup structure of `RingAut.innerSubgroup`.
- `RingEquiv.isInnerAut_iff`, `RingEquiv.isInner_conj`, `RingEquiv.isInnerAut_refl`, `RingEquiv.IsInnerAut.symm`, `RingEquiv.IsInnerAut.trans`, `RingEquiv.isInnerAut_one`, `RingEquiv.IsInnerAut.mul`, `RingEquiv.IsInnerAut.inv`, `RingEquiv.IsInnerAut.conj_by`, `RingEquiv.IsInnerAut.congr`, `RingEquiv.isInner_congr_iff`, `RingEquiv.isInner_iff_eq_refl`: subgroup closure, conjugation invariance, isomorphism transport, and commutative characterization of `RingEquiv.IsInnerAut`.
- `RingEquiv.exists_isInner_ne_refl_matrix_zmod_two`, `RingAut.innerSubgroup_matrix_zmod_two_ne_bot`, `RingEquiv.not_isInner_prodComm_int`, `RingEquiv.exists_not_isInner_prod_int`: nontrivial inner and non-inner automorphism witnesses.

**Literature-linked results**

- *theorem, exact match* — Square-zero unipotent units Units.ofSqZero, unit-conjugation homomorphism into ring automorphisms, inner automorphism subgroup, and innerness predicates. (43 declarations; Lam 2001; Herstein 1994; Bourbaki 1998; Lang 2002)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Herstein 1994](https://doi.org/10.5948/upo9781614440154), *Noncommutative Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Additive Inversion-Power Identities, Unit-Conjugation Transport, and Division-Ring Classification

`PaperLib.Algebra.Ring.InversionIdentity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Ring/InversionIdentity.lean) · 34 public theorems · 6 definitions · 548 lines

This module develops general semiring and ring infrastructure for rational and inversion-power functional identities on additive endomorphisms `f, g : R →+ R`, together with the unconditional all-characteristic classification of `f(x) = x^n g(x⁻¹)` (`x ≠ 0`) on noncommutative division rings, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Unit conjugation on additive endomorphisms** (`PaperLib.AddEquiv.conjAddEndEquiv`): the left action of `Rˣ` by additive automorphisms `(conjAddEndEquiv u f) X = u * f (u⁻¹ * X * u) * u⁻¹`, preserving the right-multiplication form `∀ X, f X = X * f 1`.
2. **Right-multiplication residual** (`PaperLib.AddMonoidHom.mulRightResidual`): the additive projection `f ↦ (X ↦ f X - X * f 1)` measuring the obstruction to right-multiplication form, together with its unit-conjugation equivariance.
3. **Inversion-power functional identity algebra**: symmetry, sum/difference symmetrization, right-multiplication specialization, residual preservation at exponent `2`, and unit-conjugation invariance for identities of the form `∀ u : Rˣ, f u = (u : R) ^ n * g (u⁻¹ : Rˣ)`.
4. **Non-involution witnesses in noncommutative division rings**: every noncommutative division ring admits a nonzero element `a` with `a ^ 2 ≠ 1`, together with sharp commutative counterexamples on `ZMod 2` and `ZMod 3` and noncommutative matrix witnesses for unit conjugation and residuals.
5. **Unconditional all-characteristic classification on noncommutative division rings**: combining `PaperLib.Algebra.DivisionRing.CharNeTwo` and `PaperLib.Algebra.DivisionRing.CharTwo`, every pair of additive maps `f, g : D →+ D` on a noncommutative division ring `D` of arbitrary characteristic satisfying `f x = x ^ n * g x⁻¹` (`x ≠ 0`) satisfies `f = g`, `f x = x * f 1`, `g x = x * g 1`, and `f = g = 0` whenever `n ≠ 2`.

**Main definitions**

- `PaperLib.AddEquiv.conjAddEndEquiv`: unit-conjugation additive automorphism group action of `Rˣ` on `R →+ R`.
- `PaperLib.AddMonoidHom.mulRightResidual`: right-multiplication residual `X ↦ f X - X * f 1` of an additive endomorphism `f : R →+ R`.

**Main results**

- `PaperLib.AddEquiv.conjAddEndEquiv_apply`, `PaperLib.AddEquiv.conjAddEndEquiv_symm`, `PaperLib.AddEquiv.conjAddEndEquiv_symm_apply`, `PaperLib.AddEquiv.conjAddEndEquiv_one`, `PaperLib.AddEquiv.conjAddEndEquiv_mul`, `PaperLib.AddEquiv.conjAddEndEquiv_apply_one`, `PaperLib.AddEquiv.conjAddEndEquiv_apply_eq_mul_apply_one_iff`: functoriality and right-multiplication invariance of unit conjugation.
- `PaperLib.AddMonoidHom.mulRightResidual_apply`, `PaperLib.AddMonoidHom.mulRightResidual_one`, `PaperLib.AddMonoidHom.mulRightResidual_eq_zero_iff`, `PaperLib.AddMonoidHom.mulRightResidual_apply_eq_zero_iff`, `PaperLib.AddMonoidHom.mulRightResidual_conjAddEndEquiv`: right-multiplication residual API and conjugation equivariance.
- `PaperLib.AddMonoidHom.symm_of_apply_eq_pow_mul_inv`, `PaperLib.AddMonoidHom.apply_eq_pow_mul_inv_comm`, `PaperLib.AddMonoidHom.add_apply_eq_pow_mul_self_inv`, `PaperLib.AddMonoidHom.sub_apply_add_pow_mul_self_inv`, `PaperLib.AddMonoidHom.mulRight_apply_eq_sq_mul_inv`, `PaperLib.AddMonoidHom.mulRight_apply_eq_pow_mul_inv_iff`, `PaperLib.AddMonoidHom.mulRightResidual_apply_eq_sq_mul_inv`, `PaperLib.AddMonoidHom.conjAddEndEquiv_apply_eq_pow_mul_inv`: inversion-power identity algebra over semirings and rings.
- `PaperLib.DivisionRing.exists_ne_zero_sq_ne_one_of_not_isMulCommutative`, `PaperLib.DivisionRing.forall_sq_eq_one_of_ne_zero_zmod_three`, `PaperLib.DivisionRing.forall_sq_eq_one_of_ne_zero_zmod_two`, `PaperLib.AddEquiv.exists_conjAddEndEquiv_ne_and_mulRightResidual_eq_zero`, `PaperLib.AddMonoidHom.exists_mulRightResidual_ne_zero`: non-involution existence, sharpness, and noncommutative ring witnesses.
- `PaperLib.DivisionRing.eq_of_apply_eq_pow_mul_inv`, `PaperLib.DivisionRing.eq_zero_of_apply_eq_pow_mul_self_inv`, `PaperLib.DivisionRing.apply_eq_mul_apply_one_of_apply_eq_pow_mul_self_inv`, `PaperLib.DivisionRing.eq_zero_of_apply_eq_pow_mul_inv_left`, `PaperLib.DivisionRing.eq_zero_of_apply_eq_pow_mul_inv_right`, `PaperLib.DivisionRing.apply_eq_mul_apply_one_of_apply_eq_pow_mul_inv_left`, `PaperLib.DivisionRing.apply_eq_mul_apply_one_of_apply_eq_pow_mul_inv_right`: unconditional all-characteristic classification of `f(x) = x^n g(x⁻¹)` on noncommutative division rings.

**Literature-linked results**

- *theorem, exact match* — Unit-conjugation action conjAddEndEquiv on additive endomorphisms, right-multiplication residuals, and transport lemmas for inversion-power functional identities. (27 declarations; Herstein 1994; Lam 2001; Cohn 1995; Jacobson 1956)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Herstein 1994](https://doi.org/10.5948/upo9781614440154), *Noncommutative Rings*; [Brešar 2014](https://doi.org/10.1007/978-3-319-08693-4), *Introduction to Noncommutative Algebra*; [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields: Theory of General Division Rings*; [Jacobson 1956](https://doi.org/10.1090/coll/037), *Structure of Rings*; [Hua 1949](https://doi.org/10.1073/pnas.35.7.386), *On the Automorphisms of a Sfield*; [Hua 1949](https://doi.org/10.1073/pnas.35.9.533), *Some Properties of a Sfield*; [Brešar & Vukman 1989](https://doi.org/10.1007/bf01840003), *On some additive mappings in rings with involution*; [Brešar 1993](https://doi.org/10.1006/jabr.1993.1080), *Centralizing Mappings and Derivations in Prime Rings*


### Mobility Algebras and Affine Mobi Spaces

`PaperLib.Algebra.Ring.MobiAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Ring/MobiAlgebra/Basic.lean) · 84 public theorems · 28 definitions · 692 lines

Foundational algebraic and geometric structures for mobility algebras `(A, p, 0, 1/2, 1)` and `A`-mobi spaces `(X, q)`, proved unconditionally under standard Lean axioms:

1. **Mobility algebras (`PaperLib.MobiAlgebra`)**: a carrier `A` equipped with a ternary interpolation operation `p(a, b, c)` and distinguished constants `0`, `1/2`, `1` satisfying endpoint evaluation, idempotence, midpoint reversal `p(1, 1/2, 0) = 1/2`, left midpoint cancellation, middle-argument reparametrization, and the medial law at `1/2`, together with the derived operations `compl`, `mobiMul`, `midpoint`, and `mobiCirc`, and the invertibility-of-`2` and full-medial predicates (`PaperLib.MobiAlgebra.HasTwo`, `PaperLib.MobiAlgebra.IsFullMedial`, `PaperLib.MobiAlgebra.RingHasHalf`).
2. **Mobi algebra morphisms and equivalences (`PaperLib.MobiAlgHom`, `PaperLib.MobiAlgEquiv`)**: bundled structure-preserving maps and bijections with `FunLike`/`EquivLike` coercions, identity/reflexivity, composition/transitivity, symmetry, and preservation of derived operations.
3. **`A`-mobi spaces and affine `A`-mobi spaces (`PaperLib.MobiSpace`, `PaperLib.IsAffineMobiSpace`)**: left interpolation modules `(X, q)` over a mobility algebra `A`, the affine medial condition at `1/2`, and fixed-base, variable-base, and pointed morphisms (`PaperLib.MobiSpaceHom`, `PaperLib.GenMobiSpaceHom`, `PaperLib.PointedAffineMobiSpaceHom`).
4. **Canonical real-line instances**: `PaperLib.MobiAlgebra.instMobiAlgebraReal`, `PaperLib.MobiAlgebra.instMobiSpaceReal`, and `PaperLib.MobiAlgebra.instIsAffineMobiSpaceReal` on `ℝ` via `p(a, b, c) = a - b * a + b * c`.

**Main definitions**

- `PaperLib.MobiAlgebra`: mobility algebra typeclass `(A, p, 0, 1/2, 1)`.
- `PaperLib.MobiAlgebra.compl`, `PaperLib.MobiAlgebra.mobiMul`, `PaperLib.MobiAlgebra.midpoint`, `PaperLib.MobiAlgebra.mobiCirc`: derived complement, multiplication, midpoint, and dual product operations.
- `PaperLib.MobiAlgebra.HasTwo`, `PaperLib.MobiAlgebra.IsFullMedial`, `PaperLib.MobiAlgebra.RingHasHalf`: invertibility-of-`2` and full-medial predicates.
- `PaperLib.MobiAlgHom`, `PaperLib.MobiAlgEquiv`: bundled mobility algebra homomorphisms and equivalences.
- `PaperLib.MobiSpace`, `PaperLib.IsAffineMobiSpace`: `A`-mobi spaces and the affine medial condition.
- `PaperLib.MobiSpaceHom`, `PaperLib.GenMobiSpaceHom`, `PaperLib.PointedAffineMobiSpaceHom`: fixed-base, variable-base, and pointed morphisms of mobi spaces.
- `PaperLib.MobiAlgebra.instMobiAlgebraReal`, `PaperLib.MobiAlgebra.instMobiSpaceReal`, `PaperLib.MobiAlgebra.instIsAffineMobiSpaceReal`: canonical real-line mobility algebra and affine mobi space instances.

**Main results**

- `PaperLib.MobiAlgebra.ext`, `PaperLib.MobiAlgebra.compl_zero`, `PaperLib.MobiAlgebra.compl_one`, `PaperLib.MobiAlgebra.compl_half`, `PaperLib.MobiAlgebra.midpoint_idem`, `PaperLib.MobiAlgebra.one_mobiMul`, `PaperLib.MobiAlgebra.mobiMul_one`, `PaperLib.MobiAlgebra.zero_mobiMul`, `PaperLib.MobiAlgebra.mobiMul_zero`, `PaperLib.MobiAlgebra.hasTwo_iff`, `PaperLib.MobiAlgebra.isFullMedial_iff`, `PaperLib.MobiAlgebra.ringHasHalf_iff`: extensionality, evaluation identities, and predicate characterizations.
- `PaperLib.MobiAlgHom.map_compl`, `PaperLib.MobiAlgHom.map_mobiMul`, `PaperLib.MobiAlgHom.map_midpoint`, `PaperLib.MobiAlgHom.map_mobiCirc`, `PaperLib.MobiAlgEquiv.symm`: preservation of derived operations and inverse equivalences.
- `PaperLib.MobiSpace.ext`, `PaperLib.MobiSpace.isAffineMobiSpace_iff`, `PaperLib.MobiSpaceHom.comp_assoc`, `PaperLib.GenMobiSpaceHom.ofMobiSpaceHom`, `PaperLib.PointedAffineMobiSpaceHom.comp`: mobi space extensionality, affine characterization, and morphism category laws.
- `PaperLib.MobiAlgebra.real_mobiAlgebra_zero`, `PaperLib.MobiAlgebra.real_mobiAlgebra_half`, `PaperLib.MobiAlgebra.real_mobiAlgebra_one`, `PaperLib.MobiAlgebra.real_mobiAlgebra_mobi`, `PaperLib.MobiAlgebra.real_mobiSpace_interp`: evaluation formulas on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Mobility algebras (A, p, 0, 1/2, 1) with ternary interpolation, derived midpoint/complement/multiplication operations, medial laws, morphisms/equivalences, and affine A-mobi spaces. (84 declarations; Cohn 1981; Bourbaki 1998; Lang 2002)

**Sources**: [Cohn 1981](https://doi.org/10.1007/978-94-009-8399-1), *Universal Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Noncommutative Taylor Remainders, Lucas Powers, $p^k$-Congruences, and Ring Actions

`PaperLib.Algebra.Ring.PowerCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Ring/PowerCongruence.lean) · 50 public theorems · 5 definitions · 1,030 lines

This module extends `TauCeti.Algebra.Ring.GeomSum`, `TauCeti.Algebra.Ring.FrobeniusLift`, `TauCeti.Algebra.Ring.Action.End`, and `TauCeti.Algebra.Ring.Action.PrimeOrder` across associative power identities, $p^k$-congruence lifting, and finite group actions on semirings and rings, proved unconditionally under standard Lean axioms:

1. **Sylvester intertwiners, constructive Taylor remainders, Lucas power reduction, and nilpotent binomial truncation**: noncommutative Sylvester intertwining, Pascal-triangle Taylor remainders `PaperLib.Ring.oneAddPowRem`, two-parameter Lucas sequences `PaperLib.Ring.quadraticLucas`, arbitrary-index nilpotent binomial truncation, and invertible-exponent unipotent torsion rigidity.
2. **Teichmüller–Witt lifting, Dieudonné–Cartier–Dwork Frobenius-lift congruences, and Legendre factorial divisibility**: prime-power congruence lifting in arbitrary rings, Frobenius-lift congruences modulo `p ^ (k + 1)` with `ℤ[X]` sharpness witnesses (`PaperLib.Ring.frobShiftTwoPolyHom`), and Legendre divisibility of `s ^ (n.factorial.factorization p)` and `s ^ n` by `n.factorial`.
3. **Faithful quotient actions, invariant subring lattices, and finite norm-trace maps**: faithfulness via `MonoidHom.ker (MulSemiringAction.toRingAut G S)`, faithful quotient actions, generating-set orbit faithfulness, Galois descent `(R^N)^{G/N} = R^G`, bundled finite trace and norm (`PaperLib.MulSemiringAction.algTrace`, `PaperLib.MulSemiringAction.algNorm`), Serre's prime-order invariant-ideal expansion, and coordinate permutation actions on `ι → R`.

**Main definitions**

- `PaperLib.Ring.oneAddPowRem`: constructive `k`-th order binomial Taylor remainder of `(1 + x) ^ r` in an associative unital semiring.
- `PaperLib.Ring.quadraticLucas`: two-parameter Lucas sequence `U_n(c, d)` in an associative unital semiring.
- `PaperLib.Ring.frobShiftTwoPolyHom`: polynomial Frobenius-lift endomorphism `ℤ[X] →+* ℤ[X]` sending `X ↦ X ^ 2 + 2`.
- `PaperLib.MulSemiringAction.algTrace`, `PaperLib.MulSemiringAction.algNorm`: bundled `R^G`-linear trace and multiplicative norm homomorphisms into `FixedPoints.subsemiring R G`.

**Main results**

- `PaperLib.Ring.mul_geom_sum₂_sub_geom_sum₂_mul`, `PaperLib.Ring.mul_geom_sum₂_eq_geom_sum₂_mul_of_pow_eq`, `PaperLib.Ring.commute_oneAddPowRem`, `PaperLib.Ring.one_add_pow_eq_sum_add_pow_mul_oneAddPowRem`: Sylvester intertwining and exact constructive Taylor expansion.
- `PaperLib.Ring.pow_succ_eq_quadraticLucas_mul_add`, `PaperLib.Ring.pow_succ_eq_mul_quadraticLucas_add`, `PaperLib.Ring.quadraticLucas_add_one`: noncommutative quadratic power reduction and two-index Lucas addition law.
- `PaperLib.Commute.add_pow_eq_sum_range_of_pow_eq_zero`, `PaperLib.Ring.one_add_pow_eq_sum_range_of_pow_eq_zero`, `PaperLib.Ring.eq_zero_of_isNilpotent_of_one_add_pow_eq_one`: arbitrary-index nilpotent binomial truncation and unipotent torsion rigidity.
- `PaperLib.Ring.exists_pow_prime_pow_sub_pow_prime_pow_eq`, `PaperLib.Ring.pow_prime_add_dvd_pow_prime_pow_sub`, `PaperLib.Ring.pow_prime_dvd_apply_pow_prime_pow_sub`, `PaperLib.Ring.pow_prime_dvd_pow_apply_pow_prime_pow_sub`, `PaperLib.Ring.dvd_frobShiftTwoPolyHom_sub_sq`, `PaperLib.Ring.not_four_dvd_frobShiftTwoPolyHom_sq_X`, `PaperLib.Ring.not_four_dvd_frobShiftTwoPolyHom_sq_two`, `PaperLib.Ring.natCast_factorial_dvd_pow_factorization`, `PaperLib.Ring.natCast_factorial_dvd_pow`: Teichmüller–Witt lifting, Dieudonné–Cartier–Dwork congruences, sharpness witnesses, and Legendre factorial divisibility.
- `PaperLib.MulSemiringAction.faithfulSMul_iff_ker_toRingAut_eq_bot`, `PaperLib.MulSemiringAction.smul_restrict_injective_of_adjoin_eq_top`, `PaperLib.FixedPoints.subsemiring_antitone`, `PaperLib.FixedPoints.subring_antitone`, `PaperLib.FixedPoints.mem_subring_quotient_iff`, `PaperLib.FixedPoints.map_subtype_subring_quotient`, `PaperLib.MulSemiringAction.exists_coe_algNorm_one_add_eq_of_prime_card`: faithful quotient actions, Galois fixed-subring descent, and Serre's prime-order invariant-ideal expansion.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; Hazewinkel 1978, *Formal Groups and Applications*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Serre 1968, *Corps locaux*


### Noncommutative Relation Quotients, Multiplier Rings, and Substructure Correspondence

`PaperLib.Algebra.Ring.SubstructureQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Ring/SubstructureQuotient.lean) · 99 public theorems · 21 definitions · 1,016 lines

This module develops universal two-sided ideal identifications and covariant functoriality for noncommutative relation quotients (`RingQuot`), left, right, and two-sided multiplier rings of additive subgroups of unital rings together with their opposite-ring duality and module structure, kernel-lifting order isomorphisms for subsemirings and subrings along surjective ring homomorphisms, and additive period subgroups of arbitrary maps on additive groups and non-associative rings.

**Main declarations**

- `RingQuot.relTwoSidedIdeal`, `RingQuot.ker_mkRingHom_eq_relTwoSidedIdeal`, `RingQuot.twoSidedKer_mkRingHom_eq_relTwoSidedIdeal`, `RingQuot.mkRingHom_eq_iff`, `RingQuot.ringQuotEquivTwoSidedQuotient`, `RingQuot.ringQuotAlgEquivTwoSidedQuotient`: the two-sided relation ideal `I(r) = ⟨a - b ∣ r a b⟩` of an arbitrary unital associative ring `A` and the canonical ring and `R`-algebra isomorphisms `RingQuot r ≃+* A ⧸ (relTwoSidedIdeal r).asIdeal` and `RingQuot r ≃ₐ[R] A ⧸ (relTwoSidedIdeal r).asIdeal`.
- `RingQuot.map`, `RingQuot.map_unique`, `RingQuot.map_id`, `RingQuot.map_comp`, `RingQuot.ofImplies`, `RingQuot.congr`, `RingQuot.mapAlgHom`, `RingQuot.mapAlgHom_unique`, `RingQuot.mapAlgHom_id`, `RingQuot.mapAlgHom_comp`, `RingQuot.congrAlgEquiv`: covariant functoriality and isomorphism transport for `RingQuot` over arbitrary unital associative semirings and algebras.
- `AddSubgroup.mulOp`, `AddSubgroup.unmulOp`, `AddSubgroup.mulOpOrderIso`, `AddSubgroup.rightMultiplierRing`, `AddSubgroup.biMultiplierRing`, `AddSubgroup.instModuleMultiplierRing`, `AddSubgroup.multiplierRing_mulOp`, `AddSubgroup.rightMultiplierRing_mulOp`, `AddSubgroup.biMultiplierRing_mulOp`, `AddSubgroup.coe_multiplierRing_eq_self_iff`, `AddSubgroup.coe_rightMultiplierRing_eq_self_iff`, `AddSubgroup.coe_biMultiplierRing_eq_self_iff`, `AddSubgroup.intTopRowMatrixAddSubgroup`: right and two-sided multiplier subrings of `W ≤ (R, +)`, canonical left `W.multiplierRing`-module structure on `W`, opposite-ring duality, multiplicative-closure characterizations, and the `2 × 2` rational matrix separation witness (`multiplierRing ≠ rightMultiplierRing`).
- `Subsemiring.kerSubsetOrderIso`, `Subsemiring.natSubsemiringInt`, `Subsemiring.comap_map_natSubsemiringInt_zmodTwo`, `Subsemiring.comap_map_natSubsemiringInt_zmodTwo_ne_self`, `Subring.kerLeOrderIso`: kernel-lifting order isomorphisms for `Subsemiring` and `Subring` along surjective ring homomorphisms `f : A →+* B`, plus sharpness on `ℕ ⊆ ℤ` along `ℤ →+* ZMod 2`.
- `Function.periods`, `Function.Periodic.sum_zsmul`, `Function.Periodic.sum_int_mul`, `Function.periodsLift`, `Function.periods_intCastRingHom_zmod`: the period subgroup `Per(f) = {c ∈ G ∣ ∀ x, f (x + c) = f x}`, closure under finite `ℤ`-linear combinations in non-associative rings, quotient descent to `G ⧸ Per(f) → X`, and evaluation on `ℤ →+* ZMod n`.

**Literature-linked results**

- *theorem, exact match* — Universal two-sided ideal identification for RingQuot, left/right/two-sided multiplier rings of additive subgroups, opposite-ring duality, and kernel-lifting substructure order isomorphisms. (99 declarations; Lam 1999; Lam 2001; Bourbaki 1998; Cohn 2003)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*


### Vanishing Unit Sums in Rings and Kneser's Upper Bound

`PaperLib.Algebra.Ring.UnitVanishingSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Ring/UnitVanishingSum.lean) · 61 public theorems · 3 definitions · 886 lines

Flags: 1 formalization caveat

This module develops vanishing sums of units drawn from a subgroup `A : Subgroup Rˣ` of the unit group of a (not necessarily commutative) unital semiring or ring `R`, defines the minimal positive vanishing unit-sum length `Subgroup.minVanishingUnitSumLen`, establishes its basic algebraic and functorial API (boundary values, positive-characteristic and finite-ring existence, subgroup monotonicity, ring homomorphism functoriality, ring isomorphism invariance, and exact product-ring characterization with `lcm`/submultiplicative bounds), proves Kneser's ceiling upper bound `A.minVanishingUnitSumLen ≤ ⌈|R| / |A|⌉` for every finite (not necessarily commutative) ring `R`, and bridges to modular vanishing power sums `ZMod.minPowerZeroSumLen`.

**Main declarations**

- `Subgroup.HasUnitZeroSum`, `Subgroup.hasUnitZeroSum_iff`, `Subgroup.minVanishingUnitSumLen`, `Subgroup.minVanishingUnitSumLen_def`: vanishing unit-sum predicate and minimal positive length.
- `Subgroup.hasUnitZeroSum_zero`, `Subgroup.hasUnitZeroSum_one_iff`, `Subgroup.HasUnitZeroSum.add`, `Subgroup.HasUnitZeroSum.mul_left`, `Subgroup.HasUnitZeroSum.mul_right`, `Subgroup.HasUnitZeroSum.of_dvd`, `Subgroup.hasUnitZeroSum_minVanishingUnitSumLen`, `Subgroup.minVanishingUnitSumLen_pos_iff`, `Subgroup.minVanishingUnitSumLen_eq_zero_iff`, `Subgroup.minVanishingUnitSumLen_le_of_hasUnitZeroSum`, `Subgroup.not_hasUnitZeroSum_of_lt_minVanishingUnitSumLen`, `Subgroup.minVanishingUnitSumLen_eq_one_iff`, `Subgroup.minVanishingUnitSumLen_of_subsingleton`, `Subgroup.two_le_minVanishingUnitSumLen_of_pos`, `Subgroup.minVanishingUnitSumLen_eq_iff_of_pos`, `Subgroup.minVanishingUnitSumLen_eq_iff`: core minimality and boundary API.
- `Subgroup.hasUnitZeroSum_of_charP`, `Subgroup.minVanishingUnitSumLen_pos_of_charP`, `Subgroup.minVanishingUnitSumLen_le_of_charP`, `Subgroup.minVanishingUnitSumLen_bot_of_charZero`, `Subgroup.hasUnitZeroSum_two_of_neg_one_mem`, `Subgroup.minVanishingUnitSumLen_le_two_of_neg_one_mem`, `Subgroup.minVanishingUnitSumLen_eq_two_of_neg_one_mem`, `Subgroup.hasUnitZeroSum_natCard`, `Subgroup.minVanishingUnitSumLen_pos_of_finite`, `Subgroup.minVanishingUnitSumLen_le_natCard`: characteristic, negation, and finite-ring bounds.
- `Subgroup.HasUnitZeroSum.mono`, `Subgroup.minVanishingUnitSumLen_antitone_of_exists`, `Subgroup.minVanishingUnitSumLen_antitone_of_charP`, `Subgroup.minVanishingUnitSumLen_antitone_of_finite`, `Subgroup.HasUnitZeroSum.map`, `Subgroup.minVanishingUnitSumLen_map_le_of_exists`, `Subgroup.minVanishingUnitSumLen_map_le_of_finite`, `Subgroup.hasUnitZeroSum_map_ringEquiv_iff`, `Subgroup.minVanishingUnitSumLen_map_ringEquiv`, `Subgroup.hasUnitZeroSum_prod_iff`, `Subgroup.HasUnitZeroSum.prod`, `Subgroup.minVanishingUnitSumLen_prod_le_lcm`, `Subgroup.minVanishingUnitSumLen_prod_le_mul`, `Subgroup.max_le_minVanishingUnitSumLen_prod_of_exists`: functoriality and product rings.
- `Subgroup.minVanishingUnitSumLen_le_of_natCard_le_mul`, `Subgroup.minVanishingUnitSumLen_le_add_sub_one_div_natCard`, `Subgroup.minVanishingUnitSumLen_le_ceil_div_natCard`, `Subgroup.minVanishingUnitSumLen_le_ceil_div_natCard_real`, `Subgroup.minVanishingUnitSumLen_le_ceil_div_card`, `Subgroup.minVanishingUnitSumLen_le_ceil_div_card_real`: Kneser ceiling upper bound for arbitrary finite (not necessarily commutative) rings.
- `Subgroup.hasUnitZeroSum_zpowers_unitOfCoprime_iff`, `Subgroup.minVanishingUnitSumLen_zpowers_unitOfCoprime`, `ZMod.minPowerZeroSumLen_le_add_sub_one_div_orderOf`, `ZMod.minPowerZeroSumLen_le_ceil_div_orderOf`, `ZMod.minPowerZeroSumLen_le_ceil_div_orderOf_real`: bridge to `ZMod.minPowerZeroSumLen`.
- `Subgroup.hasUnitZeroSum_zpowers_four_seven_three`, `Subgroup.not_hasUnitZeroSum_zpowers_four_seven_two`, `Subgroup.minVanishingUnitSumLen_zpowers_four_seven`, `Subgroup.exists_hasUnitZeroSum_nontrivial`, `Subgroup.exists_not_hasUnitZeroSum_nontrivial`, `Subgroup.exists_minVanishingUnitSumLen_eq_ceil_div_natCard`, `Subgroup.minVanishingUnitSumLen_int_bot_and_top`, `Subgroup.exists_noncomm_finite_ring_minVanishingUnitSumLen`: non-vacuity, Kneser sharpness, characteristic-zero separation, and noncommutative finite-ring witnesses.

**Literature-linked results**

- *theorem, exact match* — Vanishing sums of units from subgroups A ≤ Rˣ, minimal positive vanishing unit-sum length minVanishingUnitSumLen, positive-characteristic/finite-ring bounds, and Kneser's upper bound. (61 declarations; Kneser 1953; Mann 1965; Conway & Jones 1976; Lam 2001)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Kneser 1953](https://doi.org/10.1007/bf01174162), *Abschätzung der asymptotischen Dichte von Summenmengen*; [Mann 1965](https://doi.org/10.1112/s0025579300005210), *On linear relations between roots of unity*; [Conway & Jones 1976](https://doi.org/10.4064/aa-30-3-229-240), *Trigonometric diophantine equations (On vanishing sums of roots of unity)*


### Unital $\mathbb{Z}_+$-Rings, $\mathbb{Z}_+$-Modules, Submodules, and Isomorphisms

`PaperLib.Algebra.Ring.ZPlusRing.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Ring/ZPlusRing/Basic.lean) · 84 public theorems · 24 definitions · 1,219 lines

This module develops the foundational algebra and matrix representation theory of finite-rank unital $\mathbb{Z}_+$-rings and their $\mathbb{Z}_+$-modules under standard Lean axioms, following Lusztig (1987), Ostrik (2003), and Etingof–Gelaki–Nikshych–Ostrik (*Tensor Categories*, 2015, §§3.1 and 3.4).

**Main declarations**

- `PaperLib.ZPlusRing`: finite-rank unital $\mathbb{Z}_+$-ring structure on an associative unital ring `R` indexed by `I`, bundling a distinguished $\mathbb{Z}$-basis `basis : Module.Basis I ℤ R`, unit index `oneIdx : I` with `basis oneIdx = 1`, and non-negativity of multiplication coordinates.
- `PaperLib.ZPlusRing.rank`, `PaperLib.ZPlusRing.structConst`, `PaperLib.ZPlusRing.basis_mul_eq_sum`, `PaperLib.ZPlusRing.structConst_oneIdx_left`, `PaperLib.ZPlusRing.structConst_oneIdx_right`, `PaperLib.ZPlusRing.structConst_assoc`, `PaperLib.ZPlusRing.ofNatStructConst`, `PaperLib.ZPlusRing.reindex`: rank, $\mathbb{N}$-valued multiplication constants, unit and associativity laws, constructor from explicit $\mathbb{N}$-valued constants, and basis reindexing.
- `PaperLib.ZPlusModule`: finite-rank $\mathbb{Z}_+$-module structure on a left `R`-module `M` indexed by `J` over `ZR : PaperLib.ZPlusRing I R`, bundling a distinguished $\mathbb{Z}$-basis `basis : Module.Basis J ℤ M` with non-negative action coordinates.
- `PaperLib.ZPlusModule.rank`, `PaperLib.ZPlusModule.actionMatrix`, `PaperLib.ZPlusModule.cast_actionMatrix_eq_toMatrix`, `PaperLib.ZPlusModule.smul_basis_eq_sum`, `PaperLib.ZPlusModule.actionMatrix_oneIdx`, `PaperLib.ZPlusModule.actionMatrix_mul`, `PaperLib.ZPlusModule.actionMatrix_pow`, `PaperLib.ZPlusModule.ofNatAction`, `PaperLib.ZPlusRing.selfModule`, `PaperLib.ZPlusModule.reindex`: rank, $\mathbb{N}$-valued action matrices (with row `k`, column `j` matching `LinearMap.toMatrix`), semiring representation identities, scalar power law, explicit constructor, regular $\mathbb{Z}_+$-module, and basis reindexing.
- `PaperLib.ZPlusModule.IsSubmoduleSet`, `PaperLib.ZPlusModule.isSubmoduleSet_iff_exists_submodule`, `PaperLib.ZPlusModule.isSubmoduleSet_iff_actionMatrix`, `PaperLib.ZPlusModule.genSubmoduleSet`, `PaperLib.ZPlusModule.card_genSubmoduleSet_singleton_le`, `PaperLib.ZPlusModule.IsIrreducible`, `PaperLib.ZPlusModule.genSubmoduleSet_singleton_eq_univ`: $\mathbb{Z}_+$-submodule index sets, the exact off-support matrix vanishing criterion, generated $\mathbb{Z}_+$-submodules, column-sparsity rank bounds, and irreducibility.
- `PaperLib.ZPlusIso`, `PaperLib.ZPlusIso.ofLinearMap`, `PaperLib.ZPlusIso.refl`, `PaperLib.ZPlusIso.symm`, `PaperLib.ZPlusIso.trans`, `PaperLib.ZPlusModule.IsIsomorphic`, `PaperLib.ZPlusModule.isIsomorphic_iff_exists_equiv_actionMatrix`, `PaperLib.ZPlusModule.isIsomorphic_iff_exists_permMatrix`, `PaperLib.ZPlusModule.permMatrixHom_mul_inv`: $\mathbb{Z}_+$-module isomorphisms, automatic invertibility of basis-permuting `R`-linear maps, invariance of rank and irreducibility, and the equivalence of $\mathbb{Z}_+$-module isomorphism with simultaneous permutation conjugation of action matrices.

**Literature-linked results**

- *theorem, close match* — Proves matrix representation compatibility and power laws for Z_+-module action matrices, intersection closure of submodule index sets, automatic irreducibility in rank 1, and isomorphism invariance of irreducibility and rank. (9 declarations; Etingof, Gelaki, Nikshych & Ostrik 2015; Ostrik 2003; Lusztig 1987)

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Ostrik 2003](https://doi.org/10.1007/s00031-003-0515-6), *Module categories, weak Hopf algebras and modular invariants*; [Lusztig 1987](https://doi.org/10.1090/pspum/047.2/933415), *Leading coefficients of character values of Hecke algebras*


### Functorial Constructions, Group Rings, and Benchmark Witnesses for $\mathbb{Z}_+$-Modules

`PaperLib.Algebra.Ring.ZPlusRing.Constructions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Ring/ZPlusRing/Constructions.lean) · 57 public theorems · 19 definitions · 1,068 lines

This module develops functorial constructions on finite-rank unital $\mathbb{Z}_+$-rings and $\mathbb{Z}_+$-modules under standard Lean axioms, together with canonical instances and noncommutative separation witnesses:

1. **Restriction of scalars along $\mathbb{Z}_+$-ring maps**: restricting a $\mathbb{Z}_+$-module along a ring homomorphism `f : R₁ →+* R₂` compatible with a map `ι : I₁ → I₂` of distinguished basis indices (`PaperLib.ZPlusModule.compHom`).
2. **Direct sums and block-diagonal recognition**: binary direct sums (`PaperLib.ZPlusModule.prod`), finite indexed product and direct-sum $\mathbb{Z}_+$-modules (`PaperLib.ZPlusModule.pi`, `PaperLib.ZPlusModule.directSum`), block-diagonal isomorphism with $\prod_k M_k$ and $\bigoplus_k M_k$ (`PaperLib.ZPlusModule.isIsomorphic_pi_of_blockDiag`, `PaperLib.ZPlusModule.isIsomorphic_directSum_of_blockDiag`), and reducibility of block-diagonal $\mathbb{Z}_+$-modules with at least two blocks (`PaperLib.ZPlusModule.not_isIrreducible_of_blockDiag`).
3. **Tensor products over $\mathbb{Z}$**: binary tensor products of unital $\mathbb{Z}_+$-rings and $\mathbb{Z}_+$-modules (`PaperLib.ZPlusRing.tensorProduct`, `PaperLib.ZPlusModule.tensorProduct`) and finite indexed multilinear tensor products (`PaperLib.ZPlusRing.piTensorProduct`, `PaperLib.ZPlusModule.piTensorProduct`).
4. **Canonical instances and noncommutative $S_3$ benchmark**: the rank-1 $\mathbb{Z}_+$-ring `PaperLib.ZPlusRing.int` and classification of its irreducible $\mathbb{Z}_+$-modules, the integral group ring `PaperLib.ZPlusRing.monoidAlgebra G` of a finite group `G`, its irreducible regular and trivial $\mathbb{Z}_+$-modules (`PaperLib.ZPlusRing.isIrreducible_monoidAlgebra_selfModule`, `PaperLib.ZPlusModule.trivialMonoidAlgebra`), and the noncommutative non-domain witness on `Equiv.Perm (Fin 3)`.

**Main declarations**

- `PaperLib.ZPlusModule.compHom`, `PaperLib.ZPlusModule.compHom_actionMatrix`: restriction of scalars of a $\mathbb{Z}_+$-module along a basis-preserving ring homomorphism.
- `PaperLib.ZPlusModule.prod`, `PaperLib.ZPlusModule.pi`, `PaperLib.ZPlusModule.directSum`, `PaperLib.ZPlusModule.isIsomorphic_directSum_pi`: binary and finite indexed direct sums of $\mathbb{Z}_+$-modules.
- `PaperLib.ZPlusModule.isIsomorphic_pi_of_blockDiag`, `PaperLib.ZPlusModule.isIsomorphic_directSum_of_blockDiag`, `PaperLib.ZPlusModule.not_isIrreducible_of_blockDiag`: block-diagonal recognition and reducibility criteria.
- `PaperLib.ZPlusRing.tensorProduct`, `PaperLib.ZPlusModule.tensorProductModule`, `PaperLib.ZPlusModule.tensorProduct`: binary tensor products of $\mathbb{Z}_+$-rings and $\mathbb{Z}_+$-modules over $\mathbb{Z}$.
- `PaperLib.ZPlusRing.piTensorProduct`, `PaperLib.ZPlusModule.piTensorProductModule`, `PaperLib.ZPlusModule.piTensorProduct`: finite family tensor products over $\mathbb{Z}$ on `⨂[ℤ] a, R a` and `⨂[ℤ] a, M a`.
- `PaperLib.ZPlusRing.int`, `PaperLib.ZPlusRing.isIrreducible_int_selfModule`, `PaperLib.ZPlusModule.rank_eq_one_of_isIrreducible_int`, `PaperLib.ZPlusModule.isIsomorphic_int_selfModule_of_isIrreducible`: rank-1 $\mathbb{Z}_+$-ring on `ℤ` and complete classification of its irreducible $\mathbb{Z}_+$-modules.
- `PaperLib.ZPlusRing.monoidAlgebra`, `PaperLib.ZPlusRing.isIrreducible_monoidAlgebra_selfModule`, `PaperLib.ZPlusModule.trivialMonoidAlgebraModule`, `PaperLib.ZPlusModule.trivialMonoidAlgebra`: integral group ring of a finite group `G` and its regular and trivial $\mathbb{Z}_+$-modules.
- `PaperLib.ZPlusRing.not_comm_monoidAlgebra_perm_fin3`, `PaperLib.ZPlusRing.not_isDomain_monoidAlgebra_perm_fin3`, `PaperLib.ZPlusModule.isIrreducible_trivialMonoidAlgebra_perm_fin3`, `PaperLib.ZPlusRing.isIrreducible_monoidAlgebra_perm_fin3_selfModule`, `PaperLib.ZPlusModule.not_isIsomorphic_trivial_selfModule_perm_fin3`: noncommutative non-domain $S_3$ benchmark and separation of irreducible $\mathbb{Z}_+$-modules.

**Literature-linked results**

- *theorem, close match* — Proves action-matrix compatibility of restriction and direct sums, reducibility from block-diagonal structure, uniqueness of the rank-1 irreducible Z_+-module over Z, and noncommutative S_3 group-ring irreducibility. (9 declarations; Etingof, Gelaki, Nikshych & Ostrik 2015; Ostrik 2003; Lusztig 1987)

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Ostrik 2003](https://doi.org/10.1007/s00031-003-0515-6), *Module categories, weak Hopf algebras and modular invariants*; [Lusztig 1987](https://doi.org/10.1090/pspum/047.2/933415), *Leading coefficients of character values of Hecke algebras*


