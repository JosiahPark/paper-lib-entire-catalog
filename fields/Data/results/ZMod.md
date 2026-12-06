# Z Mod

Area `PaperLib.Data.ZMod` of DeepMind's PaperLib: 12 modules, 473 public theorems, 43 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BinarySpace/ParityOrthogonality` | 79 | Parity Orthogonality in Binary Vector Spaces and Combinatorial Set-Family Bounds |
| `CongruenceRootBound` | 38 | Prime-Power Polynomial Congruence Root Bounds |
| `CyclicMetric` | 36 | Cyclic (Lee) Metric and Cyclic Span on `ZMod n` |
| `DyadicSquareOrder` | 61 | Dyadic Power Lifting, Multiplicative Order Modulo `2 ^ (k + b)`, and Odd Prime-Power Congruences |
| `HuxleyCongruence` | 13 | Huxley's Univariate Polynomial Congruence Root Bound |
| `IdempotentHom` | 35 | Idempotents, Surjective Cyclic Homomorphisms, and Non-Unital Homomorphisms of Residue Rings |
| `LocalStructure` | 47 | Units, Maximal Ideals, and Local Structure of Integer Residue Rings |
| `PierpontPrime` | 26 | Cyclotomic-Unit Power-Sum Bounds, Prime-Power Order Divisibility, and Pierpont Primes |
| `PowerSum` | 56 | Vanishing Power Sums Modulo Integers: Definitions, Characterizations, and Computability |
| `PowerSumBounds` | 42 | Vanishing Power Sums Modulo Integers: Invariance, Extremal Values, and Order-Two Moduli |
| `PrimePower` | 20 | Vanishing Power Sums Modulo Prime Powers and Pierpont Prime-Power Classification |
| `ProductOrderCount` | 20 | Element Orders, Maximal-Order Enumeration, and Cross-Coprime Homomorphisms on Products of `ZMod` |

### Parity Orthogonality in Binary Vector Spaces and Combinatorial Set-Family Bounds

`PaperLib.Data.ZMod.BinarySpace.ParityOrthogonality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/ZMod/BinarySpace/ParityOrthogonality.lean) · 79 public theorems · 14 definitions · 1,117 lines

This module develops the linear algebra of the standard binary dot product on `ι → ZMod 2` for a finite index type `ι`, its canonical identification with the symmetric-difference space `Finset.SymmDiffSpace ι`, exact dimension and cardinality formulas for orthogonal complements, parity-diagnostic separation vectors, and the classical Eventown and Berlekamp Oddtown extremal theorems with matching equality constructions. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.ZMod2Space.symmDiffVec`, `PaperLib.ZMod2Space.supportFinset`: characteristic vectors of finite subsets in `ι → ZMod 2` and support recovery for binary vectors.
- `PaperLib.ZMod2Space.finsetEquivZMod2Vec`, `PaperLib.ZMod2Space.finsetLinearEquivZMod2Vec`: canonical additive and `ZMod 2`-linear equivalences `Finset.SymmDiffSpace ι ≃+ (ι → ZMod 2)` and `Finset.SymmDiffSpace ι ≃ₗ[ZMod 2] (ι → ZMod 2)`.
- `PaperLib.ZMod2Space.dotBilin`, `PaperLib.ZMod2Space.orthogonalSubspace`, `PaperLib.ZMod2Space.parityFunctional`: the standard symmetric nondegenerate dot-product bilinear form on `ι → ZMod 2`, orthogonal complements, and the coordinate-sum parity linear functional.
- `PaperLib.ZMod2Space.IsIsotropic`, `PaperLib.ZMod2Space.IsEventown`, `PaperLib.ZMod2Space.canonicalEventown`: isotropic (self-orthogonal) subspaces, Eventown set families, and the disjoint-pairs sharpness construction.
- `PaperLib.ZMod2Space.IsOddtown`, `PaperLib.ZMod2Space.canonicalOddtown`: Oddtown set families and the singleton sharpness construction.

**Main results**

- `PaperLib.ZMod2Space.symmDiffVec_symmDiff`, `PaperLib.ZMod2Space.symmDiffVec_inter`, `PaperLib.ZMod2Space.symmDiffVec_union`, `PaperLib.ZMod2Space.symmDiffVec_sdiff`, `PaperLib.ZMod2Space.symmDiffVec_compl`, `PaperLib.ZMod2Space.symmDiffVec_injective`: Boolean algebra identities and injectivity for binary characteristic vectors.
- `PaperLib.ZMod2Space.dotProduct_symmDiffVec`, `PaperLib.ZMod2Space.dotProduct_symmDiffVec_self`, `PaperLib.ZMod2Space.dotProduct_self_eq_sum`, `PaperLib.ZMod2Space.dotProduct_self_add`, `PaperLib.ZMod2Space.isSymm_dotBilin`, `PaperLib.ZMod2Space.nondegenerate_dotBilin`, `PaperLib.ZMod2Space.orthogonal_top_dotBilin`: intersection-cardinality parity formulas, additivity of the diagonal form in characteristic `2`, and nondegeneracy of `dotBilin`.
- `PaperLib.ZMod2Space.finrank_add_finrank_orthogonalSubspace`, `PaperLib.ZMod2Space.finrank_orthogonalSubspace`, `PaperLib.ZMod2Space.orthogonalSubspace_orthogonalSubspace`, `PaperLib.ZMod2Space.card_subspace`, `PaperLib.ZMod2Space.card_orthogonalSubspace`, `PaperLib.ZMod2Space.card_mul_card_orthogonalSubspace`, `PaperLib.ZMod2Space.exists_orthogonal_dotProduct_eq_one_of_notMem`, `PaperLib.ZMod2Space.finrank_inf_ker_parityFunctional_add_one`: exact dimension and cardinality duality, parity-diagnostic separation, and even-weight hyperplane intersection dimension.
- `PaperLib.ZMod2Space.IsIsotropic.finrank_le_half`, `PaperLib.ZMod2Space.eventown_card_le`, `PaperLib.ZMod2Space.exists_eventown_card_eq`: the Eventown bound `#ℱ ≤ 2 ^ (Fintype.card ι / 2)` and exact sharpness for every `n : ℕ`.
- `PaperLib.ZMod2Space.linearIndependent_symmDiffVec_of_isOddtown`, `PaperLib.ZMod2Space.oddTown_card_le`, `PaperLib.ZMod2Space.exists_oddTown_card_eq`: Berlekamp's Oddtown theorem `#ℱ ≤ Fintype.card ι` via `ZMod 2`-linear independence and exact sharpness.

**Sources**: [Bollobás 1986](https://openalex.org/W97263645), *Combinatorics: Set Systems, Hypergraphs, Families of Vectors, and Combinatorial Probability*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Prime-Power Polynomial Congruence Root Bounds

`PaperLib.Data.ZMod.CongruenceRootBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/ZMod/CongruenceRootBound.lean) · 38 public theorems · 4 definitions · 854 lines

Flags: 1 formalization caveat

This module formalizes Stewart--Konyagin upper bounds on the number of solutions to univariate polynomial congruences modulo prime powers `p ^ n`. Given `f : ℤ[X]` primitive modulo a prime `p` (`Polynomial.isPrimitiveModPrime`), we define the total root finset `Polynomial.congrRootsFinset` in `ZMod (p ^ n)`, the residue-fiber finset `Polynomial.congrRootsOverFinset` lying over `r : ZMod p`, and the unit root finset `Polynomial.unitCongrRootsFinset` in `(ZMod (p ^ n))ˣ`.

**Main declarations**

- `Polynomial.congrRootsFinset`, `Polynomial.congrRootsOverFinset`, `Polynomial.unitCongrRootsFinset`, `Polynomial.isPrimitiveModPrime`: congruence root finsets modulo `p ^ n` and modulo-`p` primitivity.
- `Nat.ceil_natCast_div_eq`: exact identity `⌈(n : ℝ) / d⌉₊ = (n + d - 1) / d` for `0 < d`.
- `ZMod.card_filter_val_cast_prime_pow`, `ZMod.card_filter_castHom_eq`: prime-power reduction fiber cardinalities.
- `Polynomial.exists_taylorShift_content_decomp`: Taylor-shift content decomposition `f(r₀ + p X) = p ^ l * g(X)` with `1 ≤ l ≤ m` and `natDegree (g mod p) ≤ l`.
- `Polynomial.card_congrRootsOverFinset_le`, `Polynomial.card_congrRootsOverFinset_le_pow_of_eq_one`, `Polynomial.card_congrRootsOverFinset_le_pow_of_le`, `Polynomial.exists_counterexample_propA1_literal`: sharp multiplicity-weighted fiber bound, factor-free special cases, and `X * (X - 2)` witness.
- `Polynomial.card_congrRootsFinset_le_sum_rootMultiplicity`, `Polynomial.card_congrRootsFinset_le_sum_rootMultiplicity_natDiv`, `Polynomial.card_congrRootsFinset_le_mul_pow`, `Polynomial.card_congrRootsFinset_le_natDegree_mul_pow`, `Polynomial.card_congrRootsFinset_le_mul_rpow`, `Polynomial.card_congrRootsFinset_le_natDegree_mul_rpow`: total prime-power root bounds.
- `Polynomial.card_unitCongrRootsFinset_le`, `Polynomial.card_unitCongrRootsFinset_le_rpow`, `Polynomial.filter_laurent_eval₂_eq_unitCongrRootsFinset`, `Polynomial.card_laurentUnitRoots_le`, `Polynomial.card_laurentUnitRoots_le_rpow`: unit and univariate Laurent-polynomial root bounds.

**Literature-linked results**

- *theorem, close match* — Stewart--Konyagin upper bounds on solutions of primitive univariate polynomial congruences modulo prime powers p^n: fiberwise bound m p^(n - ⌈n/m⌉) via Taylor-shift content extraction and total bound d p^(n - ⌈n/d⌉) ≤ d (p^n)^(1 - 1/d), specialized to unit and Laurent roots. (14 declarations; Stewart 1991)

**Sources**: [Stewart 1991](https://doi.org/10.1090/s0894-0347-1991-1119199-x), *On the Number of Solutions of Polynomial Congruences and Thue Equations*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Gouvêa 1997](https://doi.org/10.1007/978-3-642-59058-0), *p-adic Numbers: An Introduction*


### Cyclic (Lee) Metric and Cyclic Span on `ZMod n`

`PaperLib.Data.ZMod.CyclicMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/ZMod/CyclicMetric.lean) · 36 public theorems · 2 definitions · 391 lines

Flags: 1 formalization caveat

This module develops the intrinsic cyclic (Lee) distance `ZMod.cyclicDist` on residue rings `ZMod n` and the cyclic span `ZMod.cyclicSpan` of finite subsets `X : Finset (ZMod n)` modulo nonzero integers `n`.

**Main declarations**

- `ZMod.cyclicDist`, `ZMod.cyclicDist_def`, `ZMod.cyclicDist_self`, `ZMod.cyclicDist_comm`, `ZMod.cyclicDist_eq_zero_iff`, `ZMod.cyclicDist_pos_iff`, `ZMod.cyclicDist_eq_iff_sub_eq_or_neg`, `ZMod.cyclicDist_triangle`, `ZMod.cyclicDist_add_right`, `ZMod.cyclicDist_add_left`, `ZMod.cyclicDist_sub_right`, `ZMod.cyclicDist_sub_left`, `ZMod.cyclicDist_neg_neg`: the cyclic (Lee) distance on `ZMod n`, its metric axioms, and translation/negation symmetries.
- `ZMod.cyclicDist_le_half`, `ZMod.cyclicDist_lt`, `ZMod.cyclicDist_eq_min_val`, `ZMod.cyclicDist_lt_iff`, `ZMod.cyclicDist_le_iff`, `ZMod.cyclicDist_natCast_eq_min`, `ZMod.cyclicDist_add_natCast_right`, `ZMod.le_cyclicDist_add_natCast`: residue-representative formulas, upper bounds, and cyclic-arc lower bounds for nonzero moduli.
- `ZMod.cyclicSpan`, `ZMod.cyclicSpan_def`, `ZMod.cyclicSpan_lt`, `ZMod.cyclicSpan_le_iff`, `ZMod.cyclicSpan_lt_iff`, `ZMod.cyclicSpan_empty`, `ZMod.cyclicSpan_singleton`, `ZMod.cyclicSpan_pair`, `ZMod.cyclicSpan_mono`, `ZMod.card_sub_one_le_cyclicSpan`, `ZMod.cyclicSpan_eq_zero_iff`, `ZMod.cyclicSpan_eq_zero_iff_card_le_one`, `ZMod.cyclicSpan_univ`, `ZMod.cyclicSpan_image_add_left`, `ZMod.cyclicSpan_image_add_right`, `ZMod.cyclicSpan_image_neg`: computable cyclic span of finite subsets `X : Finset (ZMod n)`, containment characterizations, cardinality lower bound, and translation/negation invariance.
- `ZMod.cyclicMetric_six_witness`: concrete cyclic-distance and cyclic-span witnesses on the nontrivial residue ring `ZMod 6`.

**Sources**: [Lee 1958](https://doi.org/10.1109/tit.1958.1057446), *Some properties of nonbinary error-correcting codes*; [Golomb & Welch 1970](https://doi.org/10.1137/0118025), *Perfect Codes in the Lee Metric and the Packing of Polyominoes*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*


### Dyadic Power Lifting, Multiplicative Order Modulo `2 ^ (k + b)`, and Odd Prime-Power Congruences

`PaperLib.Data.ZMod.DyadicSquareOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/ZMod/DyadicSquareOrder.lean) · 61 public theorems · 3 definitions · 777 lines

Every odd integer `t ∈ ℤ \ {±1}` separates from both `+1` and `-1` at a uniquely determined finite 2-adic precision `2 ^ b` with `b ≥ 3`. Once this threshold `b` is crossed, squaring eliminates the residue ambiguity modulo `4` and yields the exact 2-adic lifting congruences `t ^ 2 ≡ 2 ^ b + 1 [ZMOD 2 ^ (b + 1)]` and `t ^ (2 ^ k) ≡ 2 ^ (k + b - 1) + 1 [ZMOD 2 ^ (k + b)]` for `k ≥ 1`. Consequently, the residue class of `t ^ 2` generates a cyclic subgroup of `(ZMod (2 ^ (k + b)))ˣ` of exact multiplicative order `2 ^ k`, and the exact integer quotients `((t ^ 2) ^ i - 1) / 2 ^ b` vary with exact period `2 ^ k` modulo `2 ^ k`. Combined with prime-power absorption at primes dividing `t` and half-totient periodicity modulo odd prime powers coprime to `t`, these congruences govern the periodicity of `(t ^ 2) ^ i` across composite moduli.

**Main definitions**

- `PaperLib.Int.IsLeastNonPmOneModTwoPow`, `PaperLib.Int.leastNonPmOneModTwoPow`: predicate and canonical threshold function for the least positive exponent `b : ℕ` such that `t ≢ ±1 [ZMOD 2 ^ b]` (taking the value `0` at `t = ±1`).
- `PaperLib.ZMod.sqUnitModTwoPow`: canonical unit in `(ZMod (2 ^ N))ˣ` representing `((t ^ 2 : ℤ) : ZMod (2 ^ N))` for odd `t : ℤ`.

**Main results**

- `PaperLib.Int.existsUnique_isLeastNonPmOneModTwoPow`, `PaperLib.Int.IsLeastNonPmOneModTwoPow.three_le`, `PaperLib.Int.IsLeastNonPmOneModTwoPow.modEq_two_pow_pred_add_or_sub_one`: existence, uniqueness, lower bound `3 ≤ b`, and residue dichotomy `t ≡ 2 ^ (b - 1) ± 1 [ZMOD 2 ^ b]` for odd `t ≠ ±1`.
- `PaperLib.Int.sq_modEq_two_pow_add_one`, `PaperLib.Int.pow_two_pow_modEq`, `PaperLib.Int.sq_pow_two_pow_modEq_two_pow_add_one`: 2-adic square and dyadic power lifting congruences.
- `PaperLib.ZMod.orderOf_sqUnitModTwoPow`, `PaperLib.Int.sq_pow_modEq_iff_two_pow_dvd_sub`, `PaperLib.Int.sq_pow_modEq_iff_two_pow_dvd_int_sub`, `PaperLib.Int.sq_pow_sub_one_ediv_two_pow_modEq_iff`: exact multiplicative order `2 ^ k` in `(ZMod (2 ^ (k + b)))ˣ`, congruence periodicity, and exact quotient periodicity modulo `2 ^ k`.
- `PaperLib.Int.prime_pow_dvd_sq_pow_of_prime_pow_dvd`, `PaperLib.Nat.totient_odd_prime_pow_eq_two_mul`, `PaperLib.Int.sq_pow_totient_div_two_modEq_one`, `PaperLib.Int.sq_pow_modEq_of_totient_div_two_dvd_sub`: prime-power absorption and odd prime-power half-totient congruences for powers of `t ^ 2`.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Huxley's Univariate Polynomial Congruence Root Bound

`PaperLib.Data.ZMod.HuxleyCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/ZMod/HuxleyCongruence.lean) · 13 public theorems · 1 definitions · 963 lines

This module establishes Huxley's (1981) and Stewart's (1991) discriminant-controlled upper bound on the number of roots of a univariate integer polynomial `f : ℤ[X]` modulo an arbitrary nonzero modulus `ℓ : ℕ`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) via the non-archimedean geometry of the algebraic closure `PadicAlgCl p` of `ℚ_[p]`.

**Main definitions**

- `Polynomial.modRootsFinset`: the finite set of roots of `f : ℤ[X]` in `ZMod ℓ` for nonzero `ℓ`.

**Main results**

- `Polynomial.modRootsFinset_def`, `Polynomial.mem_modRootsFinset_iff`, `Polynomial.modRootsFinset_prime_pow`: unfolding, membership, and prime-power agreement with `Polynomial.congrRootsFinset`.
- `Polynomial.card_modRootsFinset_one`, `Polynomial.card_modRootsFinset_mul_of_coprime`, `Polynomial.card_modRootsFinset_eq_prod_primeFactors`: modulus-`1` bound, Chinese Remainder Theorem multiplicativity, and prime-power factorization of `#(f.modRootsFinset ℓ)`.
- `Polynomial.card_congrRootsFinset_le_pow_padicValInt_discr_of_isPrimitiveModPrime`: prime-power Huxley bound for primitive-mod-`p` polynomials of degree `≥ 1`.
- `Polynomial.card_congrRootsFinset_le_natDegree_mul_pow_padicValInt_discr`: unconditional prime-power Huxley bound for polynomials of degree `≥ 2` with `f.discr ≠ 0`.
- `Polynomial.card_modRootsFinset_sq_le_pow_omega_mul_natAbs_discr`, `Polynomial.card_modRootsFinset_le_pow_omega_mul_sqrt_discr`, `Polynomial.card_modRootsFinset_le_pow_omega_mul_sqrt_discr_of_le`: general-modulus Huxley congruence root bounds (exact squared integer form and real square-root forms).
- `Polynomial.card_modRootsFinset_X_mul_X_add_one_six`, `Polynomial.exists_linear_nonprimitive_counterexample_huxley`: sharp equality witness `X * (X + 1)` at `ℓ = 6` and sharpness counterexample `C 2 * X` at `ℓ = 2` showing `2 ≤ f.natDegree` cannot be dropped without primitivity.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Gouvêa 1997](https://doi.org/10.1007/978-3-642-59058-0), *p-adic Numbers: An Introduction*


### Idempotents, Surjective Cyclic Homomorphisms, and Non-Unital Homomorphisms of Residue Rings

`PaperLib.Data.ZMod.IdempotentHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/ZMod/IdempotentHom.lean) · 35 public theorems · 5 definitions · 705 lines

Multiplicative and dependent-product equivalences for idempotent elements, idempotent cardinalities in local rings, domains, `ZMod n`, and finite products of residue rings, totient enumeration of surjective homomorphisms between finite cyclic groups and between residue rings, the Gallian–Van Buskirk classification and exact cardinality formulas for non-unital ring homomorphisms `ZMod m →ₙ+* ZMod n`, and the sharp `2`-adic criterion for `2 ^ n.primeFactors.card ∣ n.totient`.

**Main declarations**

- `IsIdempotentElem.pi_iff`, `MulEquiv.idempotentEquiv`, `Pi.idempotentEquiv`, `IsLocalRing.natCard_isIdempotentElem`, `IsDomain.natCard_isIdempotentElem`, `ZMod.natCard_isIdempotentElem`, `ZMod.natCard_isIdempotentElem_pi`: idempotent equivalences and cardinalities across local rings, domains, `ZMod n`, and finite products of residue rings.
- `MonoidHom.dvd_natCard_of_surjective`, `AddMonoidHom.dvd_natCard_of_surjective`, `IsCyclic.natCard_surjective_monoidHom_of_dvd`, `IsAddCyclic.natCard_surjective_addMonoidHom_of_dvd`, `IsCyclic.natCard_surjective_monoidHom`, `IsAddCyclic.natCard_surjective_addMonoidHom`, `ZMod.natCard_surjective_addMonoidHom_of_dvd`, `ZMod.natCard_surjective_addMonoidHom`: divisibility and Euler-totient cardinality formulas for surjective cyclic homomorphisms.
- `NonUnitalRingHom.mkOfAddMul`, `ZMod.nonUnitalRingHomEquiv`, `ZMod.nonUnitalRingHomEquivIdempotent`, `ZMod.natCard_nonUnitalRingHom_of_dvd`, `ZMod.natCard_nonUnitalRingHom_prime_pow`, `ZMod.natCard_nonUnitalRingHom`, `ZMod.natCard_nonUnitalRingHom_eq_sub`: Gallian–Van Buskirk classification and exact cardinality formulas for non-unital ring homomorphisms out of `ZMod m`.
- `Nat.two_pow_card_primeFactors_dvd_totient_iff`, `ZMod.natCard_nonUnitalRingHom_twelve_six`, `ZMod.natCard_nonUnitalRingHom_six_twelve`, `ZMod.not_dvd_totient_six_witness`, `ZMod.dvd_totient_ten_witness`: sharp characterization of `2 ^ ω(n) ∣ φ(n)` and concrete benchmark witnesses.

**Literature-linked results**

- *theorem, exact match* — Gallian--Van Buskirk classification and exact count of non-unital ring homomorphisms ZMod m →ₙ+* ZMod n via m-torsion idempotents: 2^(ω(n) - ω(n / gcd(m, n))). (8 declarations; Gallian & Van Buskirk 1984)

**Sources**: [Gallian & Van Buskirk 1984](https://doi.org/10.1080/00029890.1984.11971375), *The Number of Homomorphisms From Zm Into Zn*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*


### Units, Maximal Ideals, and Local Structure of Integer Residue Rings

`PaperLib.Data.ZMod.LocalStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/ZMod/LocalStructure.lean) · 47 public theorems · 3 definitions · 696 lines

Unit and zero-divisor cardinalities of finite rings and integer residue rings `ZMod n`, field characterization of `ZMod n`, explicit bijection between distinct prime factors of `n ≠ 0` and maximal ideals of `ZMod n` via `p ↦ (p)` and residue-field characteristic, prime-power characterization of local residue rings `ZMod n`, and Chinese remainder unit-sum / zero-divisor-product triangles for odd composite moduli that are not prime powers.

**Main declarations**

- `Nat.card_isUnit`, `Ring.notMem_nonZeroDivisors_iff_not_isUnit_of_finite`, `Ring.card_isUnit_add_card_notMem_nonZeroDivisors`, `Ring.card_notMem_nonZeroDivisors`: unit / non-regular partition and `Nat.card` identities for finite rings.
- `ZMod.nontrivial_of_two_le`, `ZMod.card_isUnit`, `ZMod.card_notMem_nonZeroDivisors`, `ZMod.not_isUnit_two_of_even`, `ZMod.isField_iff_prime`, `ZMod.exists_isMaximal_card_quotient_eq_two_of_even`: unit and zero-divisor counts, field characterization, and index-two maximal ideals of `ZMod n`.
- `ZMod.ker_castHom_eq_span`, `ZMod.isMaximal_span_of_prime`, `Ideal.IsPrime.natPrime_of_natCast_mem_of_lt_not_mem`, `Ideal.dvd_of_natCast_mem_of_lt_not_mem`, `ZMod.exists_prime_mem_primeFactors_of_isMaximal`, `ZMod.primeFactorsToMaximalIdeal`, `ZMod.ringChar_quotient_span`, `ZMod.ringChar_quotient_mem_primeFactors_of_isMaximal`, `ZMod.span_ringChar_quotient_of_isMaximal`, `ZMod.maximalIdealToPrimeFactors`, `ZMod.primeFactorsEquivMaximalIdeal`, `ZMod.bijective_primeFactorsToMaximalIdeal`, `ZMod.card_maximalIdeal_eq_card_primeFactors`: classification and canonical equivalence between `n.primeFactors` and `{m : Ideal (ZMod n) // m.IsMaximal}` for `n ≠ 0`.
- `ZMod.isLocalRing_prime_pow`, `ZMod.card_isUnit_prime_pow`, `ZMod.card_notMem_nonZeroDivisors_prime_pow`, `ZMod.isLocalRing_iff_isPrimePow`: local-ring structure, prime-power counts, and prime-power characterization of `ZMod n`.
- `Nat.exists_coprime_odd_mul_of_odd_not_isPrimePow`, `ZMod.isUnit_two_of_odd`, `RingEquiv.unit_sum_notMem_nonZeroDivisors_mul_triangle`, `RingEquiv.unit_sum_zero_divisor_mul_triangle`, `RingEquiv.exists_unit_sum_notMem_nonZeroDivisors_mul_triangle`, `RingEquiv.exists_unit_sum_zero_divisor_mul_triangle`, `ZMod.exists_crt_triangle_of_odd_not_isPrimePow`, `ZMod.exists_crt_triangle_of_odd_forall_ne_prime_pow`: coprime odd factorization and Chinese remainder unit-sum / zero-divisor-product triangles.
- `ZMod.isLocalRing_nine_witness`, `ZMod.not_isLocalRing_six_witness`, `ZMod.crt_triangle_fifteen_witness`: concrete nontrivial witnesses in `ZMod 9`, `ZMod 6`, and `ZMod 15`.

**Sources**: [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Cyclotomic-Unit Power-Sum Bounds, Prime-Power Order Divisibility, and Pierpont Primes

`PaperLib.Data.ZMod.PierpontPrime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/ZMod/PierpontPrime.lean) · 26 public theorems · 1 definitions · 344 lines

This module develops the cyclotomic-unit upper bound for minimal vanishing power-sum lengths $m(q, e)$ (`ZMod.minPowerZeroSumLen`), the multiplicative-order divisibility relations between $\mathrm{ord}_{p^k}(q)$ and $\mathrm{ord}_p(q)$ modulo prime powers $p^k$, the least-prime-factor equality $\mathrm{minFac}(\mathrm{ord}_{p^k}(q)) = \mathrm{minFac}(\mathrm{ord}_p(q))$ and upper bound $m(q, p^k) \le \mathrm{minFac}(\mathrm{ord}_{p^k}(q))$, the parity equivalence $2 \mid \mathrm{ord}_{p^k}(q) \iff 2 \mid \mathrm{ord}_p(q)$ for odd primes $p$, and the arithmetic and prime-factor characterization of Pierpont primes $p = 1 + 2^a 3^b$ (`Nat.IsPierpontPrime`).

**Main declarations**

- `ZMod.hasPowerZeroSum_of_dvd_orderOf_of_isUnit`, `ZMod.minPowerZeroSumLen_le_of_dvd_orderOf_of_isUnit`: cyclotomic-unit vanishing power sum and upper bound $m(q, e) \le r$ when $r \mid \mathrm{ord}_e(q)$ and $(q : \mathbb{Z}/e\mathbb{Z})^{\mathrm{ord}_e(q)/r} - 1$ is a unit in $\mathbb{Z}/e\mathbb{Z}$.
- `ZMod.orderOf_prime_dvd_sub_one`, `ZMod.orderOf_prime_dvd_orderOf_prime_pow`, `ZMod.orderOf_prime_pow_dvd_orderOf_prime_mul_pow`, `ZMod.isUnit_pow_orderOf_div_sub_one_of_prime_dvd`, `ZMod.minPowerZeroSumLen_prime_pow_le_of_prime_dvd_orderOf_prime`: prime-power multiplicative order divisibilities, cyclotomic-unit criterion, and prime-divisor upper bound $m(q, p^k) \le r$.
- `ZMod.minFac_orderOf_prime_lt`, `ZMod.minFac_orderOf_prime_pow_eq`, `ZMod.minPowerZeroSumLen_prime_pow_le_minFac`, `ZMod.two_dvd_orderOf_prime_pow_iff`: least-prime-factor bound and invariance across prime powers, least-prime-factor upper bound on $m(q, p^k)$, and order parity invariance for odd prime powers.
- `Nat.IsPierpontPrime`, `Nat.isPierpontPrime_iff_prime_and_forall_prime_dvd_sub_one`: Pierpont primes $p = 1 + 2^a 3^b$, prime-divisor characterization of $p - 1$, and small examples.

**Sources**: [Pierpont 1895](https://doi.org/10.1090/s0002-9904-1895-00317-1), *On an undemonstrated theorem of the Disquisitiones Arithmeticæ*; [Gleason 1988](https://doi.org/10.1080/00029890.1988.11971989), *Angle Trisection, the Heptagon, and the Triskaidecagon*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Lam & Leung 2000](https://doi.org/10.1006/jabr.1999.8089), *On Vanishing Sums of Roots of Unity*


### Vanishing Power Sums Modulo Integers: Definitions, Characterizations, and Computability

`PaperLib.Data.ZMod.PowerSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/ZMod/PowerSum.lean) · 56 public theorems · 8 definitions · 824 lines

Flags: 2 formalization caveats

This module introduces vanishing sums of powers modulo integers $e$ (`ZMod.HasPowerZeroSum`) and their minimal positive length $m(q, e)$ (`ZMod.minPowerZeroSumLen`), establishes equivalent formulations via bounded exponents, cyclic unit subgroups, multiplicity tuples, order-two linear congruences, and finite reachability sets (`ZMod.powerSumReach`), and provides kernel-reducible decision and evaluation procedures (`ZMod.instDecidableHasPowerZeroSum`, `ZMod.computeMinPowerZeroSumLen`) valid for all $q, e, t \in \mathbb{N}$.

**Main declarations**

- `ZMod.HasPowerZeroSum`, `ZMod.minPowerZeroSumLen`: vanishing power-sum predicate and minimal positive length $m(q, e)$ modulo $e$.
- `ZMod.orderOf_unitOfCoprime`, `ZMod.orderOf_natCast_pos`, `ZMod.orderOf_natCast_dvd_totient`, `ZMod.mem_zpowers_unitOfCoprime_iff`, `ZMod.hasPowerZeroSum_iff_exists_lt_orderOf`, `ZMod.hasPowerZeroSum_iff_exists_zpowers`, `ZMod.hasPowerZeroSum_iff_exists_multiplicity`, `ZMod.hasPowerZeroSum_tfae`: unit order bridges and bounded-exponent, cyclic unit-subgroup, multiplicity, and bundled four-way `List.TFAE` characterizations of vanishing power sums.
- `ZMod.powerSumReach`, `ZMod.powModListAux`, `ZMod.stepPowerModReach`, `ZMod.powerModReach`, `ZMod.instDecidableHasPowerZeroSum`, `ZMod.minPowerZeroSumLenAux`, `ZMod.computeMinPowerZeroSumLen`: finite reachability sets and kernel-reducible decision and evaluation procedures for `ZMod.HasPowerZeroSum` and $m(q, e)$ over all $q, e, t \in \mathbb{N}$.

**Sources**: [Gao & Geroldinger 2006](https://doi.org/10.1016/j.exmath.2006.07.002), *Zero-sum problems in finite abelian groups: A survey*; [Lam & Leung 2000](https://doi.org/10.1006/jabr.1999.8089), *On Vanishing Sums of Roots of Unity*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Geroldinger & Halter-Koch 2006](https://doi.org/10.1201/9781420003208), *Non-Unique Factorizations*


### Vanishing Power Sums Modulo Integers: Invariance, Extremal Values, and Order-Two Moduli

`PaperLib.Data.ZMod.PowerSumBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/ZMod/PowerSumBounds.lean) · 42 public theorems · 0 definitions · 750 lines

This module establishes invariance, monotonicity, and submultiplicativity properties of `ZMod.HasPowerZeroSum` and `ZMod.minPowerZeroSumLen`, characterizes the extremal vanishing power-sum lengths $m(q, e) \in \{1, 2, e\}$, proves divisibility by $\gcd(e, q - 1)$ together with the geometric-sum upper bound $m(q, e) \le \mathrm{ord}_e(q) \gcd(e, q - 1)$, and establishes the complete order-two dichotomy $m(q, e) \in \{\gcd(e, q - 1), 2 \gcd(e, q - 1)\}$ with concrete witnesses for both branches when $\mathrm{ord}_e(q) = 2$.

**Main declarations**

- `ZMod.minPowerZeroSumLen_eq_of_modEq`, `ZMod.minPowerZeroSumLen_mod_left`, `ZMod.minPowerZeroSumLen_eq_of_zpowers_eq`, `ZMod.zpowers_unitOfCoprime_eq_of_orderOf_eq_of_isCyclic`, `ZMod.minPowerZeroSumLen_le_pow`, `ZMod.minPowerZeroSumLen_pow_eq_of_coprime`, `ZMod.minPowerZeroSumLen_le_of_dvd`, `ZMod.minPowerZeroSumLen_mul_le`: congruence invariance, cyclic-subgroup invariance, power and divisor monotonicities, and submultiplicativity across products of moduli.
- `ZMod.minPowerZeroSumLen_eq_one_iff`, `ZMod.minPowerZeroSumLen_one_right`, `ZMod.minPowerZeroSumLen_one_left`, `ZMod.minPowerZeroSumLen_eq_self_iff`, `ZMod.minPowerZeroSumLen_eq_two_iff`, `ZMod.minPowerZeroSumLen_prime_pow_eq_two_iff`: characterization of extremal lengths $m(q, e) \in \{1, 2, e\}$.
- `ZMod.gcd_sub_one_dvd_minPowerZeroSumLen`, `ZMod.gcd_sub_one_le_minPowerZeroSumLen`, `ZMod.minPowerZeroSumLen_le_orderOf_mul_gcd_sub_one`, `ZMod.minPowerZeroSumLen_eq_or_two_mul_of_orderOf_eq_two`, `ZMod.minPowerZeroSumLen_eq_gcd_iff_of_orderOf_eq_two`, `ZMod.minPowerZeroSumLen_eq_two_mul_gcd_iff_of_orderOf_eq_two`: divisibility by $\gcd(e, q - 1)$, geometric-sum upper bound, and order-two dichotomy criteria.
- `ZMod.minPowerZeroSumLen_four_fifteen`, `ZMod.minPowerZeroSumLen_eight_nine`, `ZMod.minPowerZeroSumLen_seven_twelve`, `ZMod.minPowerZeroSumLen_seven_eight`, `ZMod.minPowerZeroSumLen_three_eight`: concrete witnesses realizing both branches of the order-two dichotomy and dyadic parity cases.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Gao & Geroldinger 2006](https://doi.org/10.1016/j.exmath.2006.07.002), *Zero-sum problems in finite abelian groups: A survey*


### Vanishing Power Sums Modulo Prime Powers and Pierpont Prime-Power Classification

`PaperLib.Data.ZMod.PrimePower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/ZMod/PrimePower.lean) · 20 public theorems · 0 definitions · 628 lines

This module establishes odd prime-power order invariance for the minimal positive vanishing power-sum length $m(q, p^k)$ (`ZMod.minPowerZeroSumLen`), proves exact prime-power evaluations $m(q, p^k) = \gcd(p^k, q - 1) = p^k / \mathrm{ord}_{p^k}(q)$ when $q \equiv 1 \pmod p$ for odd primes $p$, gives the complete dyadic evaluation of $m(q, 2^k)$ for all odd $q$ across both congruence classes modulo $4$ together with divisibility $m(q, 2^k) \mid 2^k$, and proves the order-divisible-by-$3$ evaluation $m(q, p^k) = 3$ and the complete three-branch prime-power classification for odd Pierpont primes $p = 1 + 2^a 3^b$ (`Nat.IsPierpontPrime`).

**Main declarations**

- `ZMod.minPowerZeroSumLen_prime_pow_eq_of_orderOf_eq`: odd prime-power order invariance $m(q, p^k) = m(q', p^k)$ when $\mathrm{ord}_{p^k}(q) = \mathrm{ord}_{p^k}(q')$.
- `ZMod.gcd_prime_pow_sub_one_eq_div_orderOf`, `ZMod.minPowerZeroSumLen_prime_pow_of_modEq_one`, `ZMod.minPowerZeroSumLen_prime_pow_eq_div_orderOf_of_modEq_one`: exact evaluation of $m(q, p^k)$ as $\gcd(p^k, q - 1)$ and $p^k / \mathrm{ord}_{p^k}(q)$ for odd primes $p$ when $q \equiv 1 \pmod p$.
- `ZMod.gcd_two_pow_sub_one_eq_div_orderOf`, `ZMod.minPowerZeroSumLen_two_pow_of_modEq_one`, `ZMod.minPowerZeroSumLen_two_pow_eq_div_orderOf_of_modEq_one`, `ZMod.minPowerZeroSumLen_two_of_odd`, `ZMod.hasPowerZeroSum_two_pow_four_of_modEq_three`, `ZMod.minPowerZeroSumLen_two_pow_of_modEq_three`, `ZMod.minPowerZeroSumLen_two_pow_dvd`: complete dyadic evaluation of $m(q, 2^k)$ for odd $q$ and divisibility $m(q, 2^k) \mid 2^k$.
- `ZMod.minPowerZeroSumLen_prime_pow_eq_three`, `ZMod.minPowerZeroSumLen_prime_pow_eq_three_of_orderOf_prime_pow`, `ZMod.minPowerZeroSumLen_prime_pow_eq_three_of_three_lt`, `ZMod.minPowerZeroSumLen_pierpont_prime_pow`, `ZMod.minPowerZeroSumLen_pierpont_prime_pow_eq_div_orderOf`, `ZMod.minPowerZeroSumLen_pierpont_prime_pow_mem_pair`: evaluation $m(q, p^k) = 3$ when $2 \nmid \mathrm{ord}_p(q)$ and $3 \mid \mathrm{ord}_p(q)$, and complete prime-power classification for odd Pierpont primes.
- `ZMod.minPowerZeroSumLen_eight_fortyNine`, `ZMod.minPowerZeroSumLen_three_fortyNine`, `ZMod.minPowerZeroSumLen_two_fortyNine`: concrete Pierpont prime-power witnesses on the nontrivial residue ring $\mathbb{Z}/49\mathbb{Z}$ ($p = 7$, $k = 2$) realizing all three classification branches.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Gleason 1988](https://doi.org/10.1080/00029890.1988.11971989), *Angle Trisection, the Heptagon, and the Triskaidecagon*; [Pierpont 1895](https://doi.org/10.1090/s0002-9904-1895-00317-1), *On an undemonstrated theorem of the Disquisitiones Arithmeticæ*; [Lam & Leung 2000](https://doi.org/10.1006/jabr.1999.8089), *On Vanishing Sums of Roots of Unity*; [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### Element Orders, Maximal-Order Enumeration, and Cross-Coprime Homomorphisms on Products of `ZMod`

`PaperLib.Data.ZMod.ProductOrderCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/ZMod/ProductOrderCount.lean) · 20 public theorems · 2 definitions · 962 lines

This module develops exact element-order formulas, divisor-tuple totient enumerations, closed-form maximal-order cardinalities, sharp dyadic divisibility criteria, and cross-coprime additive and non-unital ring homomorphism diagonalizations on finite products `Π i, ZMod (m i)`:

1. **Element orders and order-`d` enumeration** (`orderOf_pi_eq_lcm`, `addOrderOf_pi_eq_lcm`, `orderOf_pi_eq_lcm_of_finite`, `addOrderOf_pi_eq_lcm_of_finite`, `ZMod.addOrderOf_pi_dvd_lcm`, `ZMod.addOrderOf_pi_one`, `ZMod.forall_addOrderOf_pi_le_iff`, `ZMod.card_filter_addOrderOf_pi_eq_sum_totient`, `ZMod.natCard_addOrderOf_pi_eq_sum_totient`): least-common-multiple order identities in finite products of groups, attainment of the exponent $\mathrm{lcm}_i(m_i)$ by $1 \in \prod_i \mathbb{Z}/m_i\mathbb{Z}$, and exact fiberwise totient product sums counting elements of additive order $d$.
2. **Prime-power and composite maximal-order counts and $2^{\omega(M)}$ divisibility** (`ZMod.natCard_addOrderOf_pi_prime_pow_max`, `ZMod.natCard_addOrderOf_pi_eq_lcm`, `ZMod.two_pow_card_primeFactors_lcm_dvd_natCard_maxAddOrder_iff`): closed-form prime-power maximal-order count via complementation of $p^{E - 1}$-torsion on maximal-exponent coordinates, Chinese remainder product formula over $p \in M.\mathrm{primeFactors}$ for $M = \mathrm{lcm}_i(n_i)$, and the exact criterion for $2^{\omega(M)}$ to divide the number of maximal-order elements of $\prod_i \mathbb{Z}/n_i\mathbb{Z}$.
3. **Cross-coprime homomorphism diagonalization and concrete examples** (`ZMod.piAddMonoidHomEquivOfCrossCoprime`, `ZMod.surjective_iff_of_crossCoprime`, `ZMod.piNonUnitalRingHomEquivOfCrossCoprime`, `ZMod.natCard_maxAddOrder_six_six`, `ZMod.natCard_maxAddOrder_two_six`): coordinatewise splitting of additive and non-unital ring homomorphisms $\prod_i \mathbb{Z}/m_i\mathbb{Z} \to \prod_i \mathbb{Z}/n_i\mathbb{Z}$ when $\gcd(m_i, n_j) = 1$ for $i \ne j$, coordinatewise surjectivity equivalence, and concrete evaluations on $\mathbb{Z}/6\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z}$ ($24$ elements of order $6$, divisible by $2^2$) versus $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z}$ ($6$ elements of order $6$, not divisible by $2^2$).

**Main declarations**

- `orderOf_pi_eq_lcm`, `addOrderOf_pi_eq_lcm`, `orderOf_pi_eq_lcm_of_finite`, `addOrderOf_pi_eq_lcm_of_finite`: element order in a finite product of groups equals the least common multiple of coordinate orders.
- `ZMod.addOrderOf_pi_dvd_lcm`, `ZMod.addOrderOf_pi_one`, `ZMod.forall_addOrderOf_pi_le_iff`: divisibility into $\mathrm{lcm}_i(m_i)$, order of $1$, and characterization of maximal-order elements in $\prod_i \mathbb{Z}/m_i\mathbb{Z}$.
- `ZMod.card_filter_addOrderOf_pi_eq_sum_totient`, `ZMod.natCard_addOrderOf_pi_eq_sum_totient`: number of elements of additive order $d$ in $\prod_i \mathbb{Z}/m_i\mathbb{Z}$ as a divisor-tuple sum of Euler totient products.
- `ZMod.natCard_addOrderOf_pi_prime_pow_max`, `ZMod.natCard_addOrderOf_pi_eq_lcm`: closed-form number of maximal-order elements in prime-power and general finite products of `ZMod`.
- `ZMod.two_pow_card_primeFactors_lcm_dvd_natCard_maxAddOrder_iff`: sharp necessary and sufficient condition for $2^{\omega(\mathrm{lcm}_i(n_i))}$ to divide the maximal-order element count.
- `ZMod.piAddMonoidHomEquivOfCrossCoprime`, `ZMod.piAddMonoidHomEquivOfCrossCoprime_symm_apply`, `ZMod.piAddMonoidHomEquivOfCrossCoprime_apply_single`, `ZMod.piAddMonoidHomEquivOfCrossCoprime_apply_coord`, `ZMod.surjective_iff_of_crossCoprime`, `ZMod.piNonUnitalRingHomEquivOfCrossCoprime`, `ZMod.piNonUnitalRingHomEquivOfCrossCoprime_symm_apply`, `ZMod.piNonUnitalRingHomEquivOfCrossCoprime_apply_single`: cross-coprime diagonalization of additive and non-unital ring homomorphisms and coordinatewise surjectivity criterion.
- `ZMod.natCard_maxAddOrder_six_six`, `ZMod.natCard_maxAddOrder_two_six`, `ZMod.two_pow_dvd_natCard_maxAddOrder_six_six`, `ZMod.not_two_pow_dvd_natCard_maxAddOrder_two_six`: concrete examples illustrating the $2^{\omega(\mathrm{lcm}_i(n_i))}$ divisibility criterion.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Gallian & Van Buskirk 1984](https://doi.org/10.1080/00029890.1984.11971375), *The Number of Homomorphisms From Zm Into Zn*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


