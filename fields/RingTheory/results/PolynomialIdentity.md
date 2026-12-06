# Polynomial Identity

Area `PaperLib.RingTheory.PolynomialIdentity` of DeepMind's PaperLib: 12 modules, 303 public theorems, 83 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AltRazmyslovCramer` | 32 | Alternating Razmyslov Central Polynomials and the Cramer Identity |
| `ArtinProcesi` | 16 | The Artin–Procesi Theorem and the Azumaya Locus of a Prime PI-Ring |
| `BraunSemiprimeStability` | 2 | Prime-Quotient PI-Degree Bounds and Semiprime Chain Stabilization |
| `BraunTraceReduction` | 20 | Braun's Trace Ring, Amitsur's Radical Theorem, and the Braun–Schelter ACC |
| `CayleyHamiltonTrace` | 52 | Characteristic-Free Capelli–Cayley–Hamilton Identities and Trace Rings of Prime PI-Rings |
| `PosnerOrder` | 26 | Posner's Classical Order Theorem, T-Ideal Equivalence, and Ring-Level Kaplansky Structure |
| `RazmyslovCentral` | 42 | Razmyslov's Multilinear Central Polynomials |
| `RegevCodimensionTensorPI/CapelliIdentity` | 16 | Capelli Identities and Central Simple Algebras of Bounded Dimension |
| `RegevCodimensionTensorPI/MultilinearCodimension` | 14 | Unital Multilinear Codimensions, Base Change, and Multilinearization of PI-Algebras |
| `RegevCodimensionTensorPI/RegevCodimension` | 9 | Regev's Exponential Codimension Bound and Tensor Products of PI-Algebras |
| `ShirshovFiniteness` | 15 | Shirshov's Finiteness Theorem for PI Algebras |
| `StandardIdentity/AmitsurLevitzkiKaplansky` | 59 | Standard Identities, the Amitsur--Levitzki Theorem, and Kaplansky's PI Theorem |

### Alternating Razmyslov Central Polynomials and the Cramer Identity

`PaperLib.RingTheory.PolynomialIdentity.AltRazmyslovCramer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PolynomialIdentity/AltRazmyslovCramer.lean) · 32 public theorems · 8 definitions · 1,499 lines

This module constructs the $n^2$-alternating multilinear Razmyslov central polynomial obtained by substituting the $n^2$-th Capelli polynomial into the distinguished linear slot of Razmyslov's central polynomial, proves its centrality, lower-rank vanishing, and nonvanishing on matrix rings, central simple algebras, and prime $\mathrm{PI}$-rings, and establishes the $(n^2+1)$-alternating Cramer identity on every ring satisfying all multilinear integer identities of $M_n(\mathbb{Z})$. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `AltRazmyslovRestVar`, `AltRazmyslovVar`, `altRazmyslovCentralPoly`, `altRazmyslovEval`, `altRazmyslovCenterIdeal`, `SatisfiesMatrixMultilinearIdentities`

**Main results**

- `mapRingHom_altRazmyslovCentralPoly`, `lift_altRazmyslovCentralPoly`, `map_altRazmyslovEval`, `isMultilinearOn_altRazmyslovCentralPoly`, `altRazmyslovEval_perm`, `altRazmyslovEval_eq_zero_of_eq`, `altRazmyslovEval_update_add`, `altRazmyslovEval_update_center_mul`, `altRazmyslovEval_update_smul`
- `altRazmyslovEval_mem_center_matrix`, `exists_altRazmyslovEval_eq_smul_one`, `satisfiesPoly_altRazmyslovCentralPoly_matrix_of_lt`, `isCentralPoly_altRazmyslovCentralPoly_matrix`, `satisfiesPoly_altRazmyslovCentralPoly_of_deg_lt`, `isCentralPoly_altRazmyslovCentralPoly_of_isSimpleRing`, `altRazmyslovCenterIdeal_le_razmyslovCenterIdeal`, `altRazmyslovCenterIdeal_ne_bot_of_isPrimeRing`
- `satisfiesMatrixMultilinearIdentities_of_isPrimeRing`, `satisfiesMatrixMultilinearIdentities_baseChange`, `satisfiesMatrixMultilinearIdentities_of_surjective`, `satisfiesPoly_of_satisfiesMatrixMultilinearIdentities`, `satisfiesPoly_capelli_of_satisfiesMatrixMultilinearIdentities`, `razmyslovCentralPoly_eval_mem_center_of_satisfiesMatrixMultilinearIdentities`, `altRazmyslovEval_mem_center_of_satisfiesMatrixMultilinearIdentities`, `altRazmyslov_cramer_matrix`, `altRazmyslov_cramer_of_satisfiesMatrixMultilinearIdentities`

**Sources**: [Razmyslov 1973](https://doi.org/10.1070/im1973v007n03abeh001952), *On a problem of Kaplansky*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Artin 1969](https://doi.org/10.1016/0021-8693(69)90091-x), *On Azumaya algebras and finite dimensional representations of rings*; [Braun 1984](https://doi.org/10.1016/0021-8693(84)90224-2), *The nilpotency of the radical in a finitely generated PI ring*


### The Artin–Procesi Theorem and the Azumaya Locus of a Prime PI-Ring

`PaperLib.RingTheory.PolynomialIdentity.ArtinProcesi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PolynomialIdentity/ArtinProcesi.lean) · 16 public theorems · 6 definitions · 1,498 lines

We formalize the characteristic-free Artin–Procesi characterization of Azumaya algebras of constant rank `n ^ 2` and describe the Azumaya locus of a prime `PI`-ring via evaluations of multilinear central polynomials, following Artin (1969), Razmyslov (1973), Rowen (1980, Chapter 1, §1.8), Braun (1984, §3), and McConnell–Robson (2001, §13.7). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.RingTheory.PolynomialIdentity.azumayaLocus`: the Azumaya locus `{p ∈ PrimeSpectrum (Subring.center A) | IsAzumaya Z_p (Z_p ⊗[Z] A)}`.

**Main results**

- `moduleFinite_and_projective_baseChange_of_altRazmyslovCenterIdeal_map_eq_top`, `moduleFinite_and_projective_of_altRazmyslovCenterIdeal_eq_top`: finite projective dual bases.
- `isAzumaya_baseChange_of_altRazmyslovCenterIdeal_map_eq_top`, `isAzumaya_of_altRazmyslovCenterIdeal_eq_top`, `altRazmyslovCenterIdeal_eq_top_iff_razmyslovCenterIdeal_eq_top`, `artinProcesi_tfae`.
- `nonempty_basis_localizationAway_of_altRazmyslovEval`, `isAzumaya_localizationAway_of_altRazmyslovEval`.
- `isAzumaya_localizationAway_of_mem_razmyslovCenterIdeal`, `mem_azumayaLocus_iff_not_le_razmyslovCenterIdeal`, `mem_azumayaLocus_iff_not_le_altRazmyslovCenterIdeal`, `azumayaLocus_eq_compl_zeroLocus`, `isOpen_azumayaLocus`, `azumayaLocus_nonempty`.

**Sources**: [Artin 1969](https://doi.org/10.1016/0021-8693(69)90091-x), *On Azumaya algebras and finite dimensional representations of rings*; [Razmyslov 1973](https://doi.org/10.1070/im1973v007n03abeh001952), *On a problem of Kaplansky*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*; [Braun 1984](https://doi.org/10.1016/0021-8693(84)90224-2), *The nilpotency of the radical in a finitely generated PI ring*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*


### Prime-Quotient PI-Degree Bounds and Semiprime Chain Stabilization

`PaperLib.RingTheory.PolynomialIdentity.BraunSemiprimeStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PolynomialIdentity/BraunSemiprimeStability.lean) · 2 public theorems · 6 definitions · 1,423 lines

This module isolates the two technical pillars of the Braun–Schelter ascending chain condition for semiprime two-sided ideals in finitely generated polynomial identity (`PI`) algebras over a commutative Noetherian ring (Schelter 1978, Braun 1984 §4, McConnell–Robson 2001 §13.10):

1. A uniform prime-quotient PI-degree bound `piDegree_prime_quotient_le_of_satisfiesPoly`: if a ring `A` satisfies a `ℤ`-polynomial identity with a unit word coefficient of total degree `D`, then every prime quotient `A ⧸ P` has `Algebra.piDegree (A ⧸ P) ≤ D`.
2. Chain stabilization `stabilizes_of_piDegree_le`: if a finitely generated `R`-algebra `B` over a commutative Noetherian ring `R` has `Algebra.piDegree (B ⧸ P) ≤ n` for every prime two-sided ideal `P`, then every monotone sequence of semiprime two-sided ideals of `B` stabilizes, proved by strong induction on `n` via diagonal embedding into a product of Posner quotients and a product Noetherian trace ring with uniform Razmyslov central conductor.

**Public declarations** (extracted from source; the module docstring lists none)

`stabilizes_of_piDegree_le`, `piDegree_prime_quotient_le_of_satisfiesPoly`

**Sources**: [Schelter 1978](https://doi.org/10.1016/0021-8693(78)90131-x), *Non-commutative affine PI rings are catenary*; [Braun 1984](https://doi.org/10.1016/0021-8693(84)90224-2), *The nilpotency of the radical in a finitely generated PI ring*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*


### Braun's Trace Ring, Amitsur's Radical Theorem, and the Braun–Schelter ACC

`PaperLib.RingTheory.PolynomialIdentity.BraunTraceReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PolynomialIdentity/BraunTraceReduction.lean) · 20 public theorems · 5 definitions · 1,378 lines

This module establishes the trace-ring and radical-reduction machinery for finitely generated associative polynomial identity (`PI`) algebras over commutative Noetherian rings, following Amitsur (1957), Schelter (1978), Braun (1984, §§3–4), and McConnell–Robson (2001, §§13.7–13.10). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.RingTheory.PolynomialIdentity.noetherianTraceCenter`: the finite-type central trace subalgebra of `IsPrimeRing.PosnerQuotient A` generated over `R` by `primeLeftCharpolyCoeff` of words in a finite set `S : Finset A` of length `< 2 * Algebra.piDegree A`.
- `PaperLib.RingTheory.PolynomialIdentity.noetherianTraceRing`: the Noetherian trace ring generated over `R` by `noetherianTraceCenter R A S` and the image of `A` in its Posner quotient.

**Main results**

- `isNoetherianRing_noetherianTraceCenter`, `moduleFinite_noetherianTraceRing`, `isNoetherianRing_noetherianTraceRing`, `isNoetherianRing_mulOpposite_noetherianTraceRing`, `altRazmyslovCenterIdeal_mul_noetherianTraceRing_le`, `exists_noetherianTraceRing_of_isPrimeRing`: Braun's left- and right-Noetherian trace ring for prime affine `PI`-algebras with central Razmyslov conductor.
- `ring_jacobson_eq_bot_of_isPrimeRing_of_finiteType`, `twoSidedIdeal_jacobson_bot_eq_primeRadical_of_finiteType`, `ring_jacobson_eq_asIdeal_primeRadical_bot_of_finiteType`, `isNil_jacobson_of_finiteType`: Amitsur's theorem on the vanishing of the Jacobson radical in prime affine `PI`-algebras over Noetherian Jacobson rings and nilness of the Jacobson radical for general affine `PI`-algebras.
- `acc_isSemiprime_twoSidedIdeal_of_finiteType_isPI`, `exists_eq_of_monotone_isSemiprime_twoSidedIdeal`, `finite_minimalPrimes_of_acc_isSemiprime`, `finite_minimalPrimes_of_finiteType_isPI`, `exists_finset_minimalPrimes_inf_eq_primeRadical_of_finiteType_isPI`: Braun–Schelter ACC on semiprime two-sided ideals and finiteness of minimal primes.
- `isNilpotent_primeRadical_bot_of_isNoetherianRing`, `jacobson_eq_finset_inf_minimalPrimes_of_finiteType`: Levitzki's theorem for left-Noetherian rings and prime-quotient reduction for nilpotency of the Jacobson radical.

**Sources**: [Braun 1984](https://doi.org/10.1016/0021-8693(84)90224-2), *The nilpotency of the radical in a finitely generated PI ring*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Amitsur 1957](https://doi.org/10.1090/s0002-9939-1957-0087644-2), *A generalization of Hilbert's Nullstellensatz*; [Schelter 1978](https://doi.org/10.1016/0021-8693(78)90131-x), *Non-commutative affine PI rings are catenary*


### Characteristic-Free Capelli–Cayley–Hamilton Identities and Trace Rings of Prime PI-Rings

`PaperLib.RingTheory.PolynomialIdentity.CayleyHamiltonTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PolynomialIdentity/CayleyHamiltonTrace.lean) · 52 public theorems · 14 definitions · 1,350 lines

This module develops the characteristic-free Capelli–Cayley–Hamilton theory of Razmyslov (1974), Braun (1984, §3), and Zubrilin (1995), together with the textbook treatment of trace rings of prime `PI`-rings in Rowen (1980, Chapter 1) and McConnell–Robson (2001, §13.7). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `alternatingZubrilin`, `zubrilinLeft`, `zubrilinRight`, `altRazmyslovZubrilinLeft`, `altRazmyslovZubrilinRight`
- `primeReducedCharpoly`, `primeLeftCharpoly`, `primeLeftCharpolyCoeff`
- `leftTraceCenter`, `leftTraceRing`, `reducedTraceCenter`, `reducedTraceRing`

**Main results**

- `charpoly_mulLeft_matrix_eq_charpoly_pow`, `charpoly_mulRight_matrix_eq_charpoly_pow`, `alternatingZubrilin_eq_coeff_charpoly_smul`
- `zubrilinRight_cayleyHamilton`, `zubrilinLeft_cayleyHamilton`, `capelliEval_snoc_eq`, `capelliEval_cons_eq`, `capelli_cramer_right`, `capelli_cramer_left`, `capelli_zubrilinRight_cayleyHamilton`, `capelli_zubrilinLeft_cayleyHamilton`
- `altRazmyslov_cramer_left_of_satisfiesMatrixMultilinearIdentities`, `altRazmyslov_zubrilinRight_cayleyHamilton`, `altRazmyslov_zubrilinLeft_cayleyHamilton`, `altRazmyslovZubrilinLeft_matrix`, `altRazmyslovZubrilinRight_matrix`
- `monic_primeReducedCharpoly`, `natDegree_primeReducedCharpoly`, `aeval_primeReducedCharpoly`, `primeLeftCharpoly_eq_charpoly_mulLeft`, `aeval_primeLeftCharpoly`, `altRazmyslovZubrilinLeft_primeRing`, `altRazmyslovZubrilinRight_primeRing`, `leftTraceRing_le_reducedTraceRing`, `altRazmyslovCenterIdeal_mul_leftTraceCenter_le`, `altRazmyslovCenterIdeal_mul_leftTraceRing_le`, `isIntegral_primeReducedCharpoly_coeff_leftTraceCenter`, `isIntegral_primeReducedCharpoly_coeff_of_isIntegral`

**Sources**: [Razmyslov 1974](https://doi.org/10.1070/im1974v008n04abeh002126), *Trace identities of full matrix algebras over a field of characteristic zero*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*; [Giambruno & Zaicev 2005](https://doi.org/10.1090/surv/122), *Polynomial Identities and Asymptotic Methods*; [Braun 1984](https://doi.org/10.1016/0021-8693(84)90224-2), *The nilpotency of the radical in a finitely generated PI ring*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*


### Posner's Classical Order Theorem, T-Ideal Equivalence, and Ring-Level Kaplansky Structure

`PaperLib.RingTheory.PolynomialIdentity.PosnerOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PolynomialIdentity/PosnerOrder.lean) · 26 public theorems · 3 definitions · 1,080 lines

This module establishes the ring-level Kaplansky structure theorem for left and right primitive polynomial identity (`PI`) rings without assuming a base field, Posner's full polynomial-identity and verbal $T$-ideal equivalence between a prime ring and its Posner quotient, and Posner's classical order theorem realizing every prime `PI` ring as a two-sided Goldie order in its finite-dimensional central simple Posner quotient. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.RingTheory.PolynomialIdentity.exists_monic_multilinear_satisfiesPoly_of_isPrimeRing`: every prime `PI` ring satisfies a monic homogeneous multilinear integer identity of minimal degree `2 * Algebra.piDegree A`.
- `PaperLib.RingTheory.PolynomialIdentity.satisfiesPoly_posnerQuotient_iff_of_isMultilinearOn`, `PaperLib.RingTheory.PolynomialIdentity.satisfiesPoly_posnerQuotient_iff`, `PaperLib.RingTheory.PolynomialIdentity.satisfiesPoly_int_posnerQuotient_iff`, `PaperLib.RingTheory.PolynomialIdentity.tIdeal_posnerQuotient_eq`: Posner's polynomial-identity and $T$-ideal equivalence between a prime ring `A` and its Posner quotient `IsPrimeRing.PosnerQuotient A` (for arbitrary, not necessarily multilinear, polynomials).
- `PaperLib.RingTheory.PolynomialIdentity.kaplansky_leftPrimitive_pi`, `PaperLib.RingTheory.PolynomialIdentity.kaplansky_rightPrimitive_pi`, `PaperLib.RingTheory.PolynomialIdentity.isSimpleRing_iff_isLeftPrimitiveRing_of_isPI`, `PaperLib.RingTheory.PolynomialIdentity.isSimpleRing_iff_isRightPrimitiveRing_of_isPI`, `PaperLib.RingTheory.PolynomialIdentity.isPrimitive_iff_isMaximal_twoSidedIdeal_of_isPI`: ring-level Kaplansky structure theorem for left and right primitive `PI` rings and coincidence of primitive and maximal two-sided ideals in `PI` rings.
- `PaperLib.RingTheory.PolynomialIdentity.isArtinianRing_posnerQuotient`, `PaperLib.RingTheory.PolynomialIdentity.isSemisimpleRing_posnerQuotient`, `PaperLib.RingTheory.PolynomialIdentity.isUnit_numeratorRingHom_of_mem_nonZeroDivisors`, `PaperLib.RingTheory.PolynomialIdentity.isDenominatorSet_nonZeroDivisors_of_isPrimeRing_isPI`, `PaperLib.RingTheory.PolynomialIdentity.isGoldieRing_of_isPrimeRing_isPI`, `PaperLib.RingTheory.PolynomialIdentity.goldieQuotientRingEquivPosnerQuotient`, `PaperLib.RingTheory.PolynomialIdentity.isLeftAndRightOreLocalization_posnerQuotient`, `PaperLib.RingTheory.PolynomialIdentity.exists_mul_eq_centerNonZero_of_mem_nonZeroDivisors`, `PaperLib.RingTheory.PolynomialIdentity.exists_mem_center_ne_zero_of_isEssential`, `PaperLib.RingTheory.PolynomialIdentity.posner_classical_order_theorem`: Posner's classical order and two-sided Goldie theorem for prime `PI` rings.

**Sources**: [Posner 1960](https://doi.org/10.1090/s0002-9939-1960-0111765-5), *Prime Rings Satisfying a Polynomial Identity*; [Rowen 1973](https://doi.org/10.1090/s0002-9904-1973-13162-3), *Some results on the center of a ring with polynomial identity*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*; [Kaplansky 1948](https://doi.org/10.1090/s0002-9904-1948-09049-8), *Rings with a polynomial identity*; [Braun 1984](https://doi.org/10.1016/0021-8693(84)90224-2), *The nilpotency of the radical in a finitely generated PI ring*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*


### Razmyslov's Multilinear Central Polynomials

`PaperLib.RingTheory.PolynomialIdentity.RazmyslovCentral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PolynomialIdentity/RazmyslovCentral.lean) · 42 public theorems · 14 definitions · 1,387 lines

Characteristic-free construction of Yu. P. Razmyslov's multilinear central polynomials on matrix rings over arbitrary commutative rings, and transfer to finite-dimensional central simple algebras and prime `PI`-rings. Proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.RingTheory.PolynomialIdentity.{splitAtNone,razmyslovWordSwap,razmyslovTransform}`
- `PaperLib.RingTheory.PolynomialIdentity.{RazmyslovVar,razmyslovPrePoly,razmyslovCentralPoly}`
- `PaperLib.RingTheory.PolynomialIdentity.razmyslovCenterIdeal`

**Main results**

- `PaperLib.RingTheory.PolynomialIdentity.trace_lift_razmyslovTransform_mul`
- `PaperLib.RingTheory.PolynomialIdentity.matrix_mem_center_iff_forall_trace_mul_commutator_eq_zero`
- `PaperLib.RingTheory.PolynomialIdentity.isMultilinearOn_razmyslovCentralPoly`, `isMonic_razmyslovCentralPoly`, `totalDegree_razmyslovCentralPoly`
- `PaperLib.RingTheory.PolynomialIdentity.razmyslovCentralPoly_eval_mem_center`, `satisfiesPoly_razmyslovCentralPoly_matrix_of_lt`, `exists_razmyslovCentralPoly_eval_eq_neg_one_pow_smul_one`
- `PaperLib.RingTheory.PolynomialIdentity.isCentralPoly_razmyslovCentralPoly_matrix`, `isCentralPoly_razmyslovCentralPoly_of_isSimpleRing`, `isCentralPoly_razmyslovCentralPoly_of_isPrimeRing`, `razmyslovCenterIdeal_ne_bot_of_isPrimeRing`

**Sources**: [Razmyslov 1973](https://doi.org/10.1070/im1973v007n03abeh001952), *On a problem of Kaplansky*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras: Graduate Course in Algebra*; [Formanek 1972](https://doi.org/10.1016/0021-8693(72)90050-6), *Central polynomials for matrix rings*; [Braun 1984](https://doi.org/10.1016/0021-8693(84)90224-2), *The nilpotency of the radical in a finitely generated PI ring*


### Capelli Identities and Central Simple Algebras of Bounded Dimension

`PaperLib.RingTheory.PolynomialIdentity.RegevCodimensionTensorPI.CapelliIdentity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PolynomialIdentity/RegevCodimensionTensorPI/CapelliIdentity.lean) · 16 public theorems · 6 definitions · 1,326 lines

This module defines the Capelli polynomials `capelliFreePoly R m` of degree `2 * m + 1` in the free associative algebra, establishes their multilinearity, alternating symmetry, and evaluation properties (`capelliEval`), proves exact vanishing criteria for matrix and endomorphism algebras (`capelli_matrix_vanishes_iff`, `capelli_end_vanishes_iff`), and proves the Capelli characterization of central simple algebras of bounded dimension over a field (`capelliPolynomial_vanishes_iff_boundedDim`).

**Main definitions**

- `PaperLib.RingTheory.PolynomialIdentity.capelliFreePoly`: the `(m + 1)`-st Capelli polynomial of degree `2 * m + 1` in `FreeAlgebra R (Fin (m + 1) ⊕ Fin m)`.
- `PaperLib.RingTheory.PolynomialIdentity.capelliEval`: evaluation of the `(m + 1)`-st Capelli polynomial on alternating and interleaving tuples in a ring `A`.

**Main results**

- `PaperLib.RingTheory.PolynomialIdentity.lift_capelliFreePoly`, `PaperLib.RingTheory.PolynomialIdentity.hasUnitWordCoeff_capelliFreePoly`, `PaperLib.RingTheory.PolynomialIdentity.satisfiesPoly_capelliFreePoly_iff`: lifting, unit-word coefficient, and polynomial-identity satisfaction characterization for `capelliFreePoly`.
- `PaperLib.RingTheory.PolynomialIdentity.capelliEval_perm`, `PaperLib.RingTheory.PolynomialIdentity.capelliEval_swap`, `PaperLib.RingTheory.PolynomialIdentity.capelliEval_eq_zero_of_eq`, `PaperLib.RingTheory.PolynomialIdentity.capelliEval_update_add`, `PaperLib.RingTheory.PolynomialIdentity.capelliEval_update_smul`: alternating symmetry and coordinatewise multilinearity of `capelliEval`.
- `PaperLib.RingTheory.PolynomialIdentity.capelli_eq_zero_of_finrank_le`: every algebra of dimension at most `m` over a field satisfies the `(m + 1)`-st Capelli identity.
- `PaperLib.RingTheory.PolynomialIdentity.capelli_matrix_vanishes_iff`: `Matrix (Fin n) (Fin n) R` over a nontrivial commutative ring `R` satisfies `capelliFreePoly R m` iff `n ^ 2 ≤ m`.
- `PaperLib.RingTheory.PolynomialIdentity.capelli_end_vanishes_iff`: `Module.End F V` satisfies `capelliFreePoly F m` iff `Module.Finite F V` and `(Module.finrank F V) ^ 2 ≤ m`.
- `PaperLib.RingTheory.PolynomialIdentity.capelliPolynomial_vanishes_iff_boundedDim`: a central simple algebra `A` over a field `F` satisfies `capelliFreePoly F m` iff `Module.Finite F A` and `Module.finrank F A ≤ m`.

**Literature-linked results**

- *theorem, exact match* — Alternating symmetry and exact vanishing of Capelli polynomials on algebras of dimension ≤ m (in particular M_n iff n² ≤ m). (5 declarations; Giambruno & Zaicev 2005; Rowen 1980; Razmyslov 1974)

**Sources**: [Giambruno & Zaicev 2005](https://doi.org/10.1090/surv/122), *Polynomial Identities and Asymptotic Methods*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras*; [Razmyslov 1974](https://doi.org/10.1070/im1974v008n04abeh002126), *Trace identities of full matrix algebras over a field of characteristic zero*


### Unital Multilinear Codimensions, Base Change, and Multilinearization of PI-Algebras

`PaperLib.RingTheory.PolynomialIdentity.RegevCodimensionTensorPI.MultilinearCodimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PolynomialIdentity/RegevCodimensionTensorPI/MultilinearCodimension.lean) · 14 public theorems · 5 definitions · 970 lines

This module develops the unital and non-unital multilinear codimension API for associative algebras over fields, scalar-extension invariance of multilinear polynomial identities, and multilinearization of polynomial identities over fields, together with a concrete separating example over `ℚ` contrasting `unitalCodim ℚ ℚ` with `NonUnitalFreeAlgebra ℚ ℕ` and `FreeAlgebra ℚ ℕ`.

**Main definitions**

- `PaperLib.RingTheory.PolynomialIdentity.unitalMultilinearSubmodule`, `PaperLib.RingTheory.PolynomialIdentity.unitalMultilinearSubmodule_def`: the `F`-submodule of homogeneous multilinear polynomials of degree `n` in `FreeAlgebra F (Fin n)`.
- `PaperLib.RingTheory.PolynomialIdentity.unitalCodim`, `PaperLib.RingTheory.PolynomialIdentity.unitalCodim_def`: the `n`-th unital multilinear codimension of an `F`-algebra.

**Main results**

- `PaperLib.RingTheory.PolynomialIdentity.finrank_unitalMultilinearSubmodule`, `PaperLib.RingTheory.PolynomialIdentity.unitalCodim_zero`, `PaperLib.RingTheory.PolynomialIdentity.unitalCodim_of_subsingleton`, `PaperLib.RingTheory.PolynomialIdentity.unitalCodim_eq_codim`: dimension `n!` of the unital multilinear space, degree-zero and subsingleton behavior, and coincidence with ordinary codimensions in degree `n ≥ 1`.
- `PaperLib.RingTheory.PolynomialIdentity.codim_le_of_nonUnitalAlgHom_surjective`, `PaperLib.RingTheory.PolynomialIdentity.codim_le_of_surjective`, `PaperLib.RingTheory.PolynomialIdentity.codim_le_of_nonUnitalAlgHom_injective`, `PaperLib.RingTheory.PolynomialIdentity.codim_le_of_injective`, `PaperLib.RingTheory.PolynomialIdentity.codim_eq_of_algEquiv`, `PaperLib.RingTheory.PolynomialIdentity.codim_le_factorial`: functoriality and the universal `n!` upper bound for ordinary codimensions.
- `PaperLib.RingTheory.PolynomialIdentity.satisfiesPoly_baseChange_of_multilinear`: invariance of homogeneous multilinear polynomial identities under scalar extension.
- `PaperLib.RingTheory.PolynomialIdentity.exists_monic_multilinear_satisfiesPoly_of_isPI`: every unital `PI`-algebra over a field satisfies a monic homogeneous multilinear polynomial identity.

**Literature-linked results**

- *theorem, exact match* — Basic properties of codimension sequences (dim P_n = n!, c_n(A) ≤ n!), scalar-extension invariance, and multilinearization of PI algebras. (6 declarations; Regev 1972; Giambruno & Zaicev 2005)

**Sources**: [Giambruno & Zaicev 2005](https://doi.org/10.1090/surv/122), *Polynomial Identities and Asymptotic Methods*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*; [Regev 1972](https://doi.org/10.1007/bf02762615), *Existence of identities in A ⊗ B*


### Regev's Exponential Codimension Bound and Tensor Products of PI-Algebras

`PaperLib.RingTheory.PolynomialIdentity.RegevCodimensionTensorPI.RegevCodimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PolynomialIdentity/RegevCodimensionTensorPI/RegevCodimension.lean) · 9 public theorems · 4 definitions · 867 lines

This module proves the Dilworth chain-partition bound on permutations avoiding decreasing subsequences of length `d`, the Latyshev--Regev exponential codimension upper bound `c_n(A) ≤ (d - 1) ^ (2 * n)` for unital and non-unital `PI`-algebras over fields, the submultiplicativity of multilinear codimensions under tensor products, and Regev's theorem that the tensor product of two `PI`-algebras over a field is again a `PI`-algebra.

**Main definitions**

- `PaperLib.RingTheory.PolynomialIdentity.AvoidsDecSubseq`, `PaperLib.RingTheory.PolynomialIdentity.avoidsDecSubseq_def`, `PaperLib.RingTheory.PolynomialIdentity.avoidsDecSubseq_iff`, `PaperLib.RingTheory.PolynomialIdentity.instDecidableAvoidsDecSubseq`: permutations avoiding a decreasing subsequence of length `d` and their decidability instance.

**Main results**

- `PaperLib.RingTheory.PolynomialIdentity.card_avoidsDecSubseq_le_via_dilworth`: the `(d - 1) ^ (2 * n)` upper bound on permutations avoiding decreasing subsequences of length `d` via Dilworth's chain-partition theorem.
- `PaperLib.RingTheory.PolynomialIdentity.multilinearCodimension_piAlgebra_expUpperBound`, `PaperLib.RingTheory.PolynomialIdentity.codim_le_pow_of_multilinearPoly`, `PaperLib.RingTheory.PolynomialIdentity.exists_expBound_unitalCodim_of_isPI`: Latyshev--Regev exponential upper bounds for unital and ordinary codimensions.
- `PaperLib.RingTheory.PolynomialIdentity.unitalCodim_tensorProduct_le`, `PaperLib.RingTheory.PolynomialIdentity.codim_tensorProduct_le`, `PaperLib.RingTheory.PolynomialIdentity.regevTheorem_tensorProduct_piAlgebras_isPI`: tensor-product submultiplicativity of codimensions and Regev's tensor-product theorem for `PI`-algebras.

**Sources**: [Dilworth 1950](https://doi.org/10.2307/1969503), *A decomposition theorem for partially ordered sets*; [Regev 1972](https://doi.org/10.1007/bf02762615), *Existence of identities in A ⊗ B*; [Giambruno & Zaicev 2005](https://doi.org/10.1090/surv/122), *Polynomial Identities and Asymptotic Methods*


### Shirshov's Finiteness Theorem for PI Algebras

`PaperLib.RingTheory.PolynomialIdentity.ShirshovFiniteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PolynomialIdentity/ShirshovFiniteness.lean) · 15 public theorems · 5 definitions · 877 lines

This module proves **Shirshov's Finiteness Theorem** (1957), solving the Kurosh problem for finitely generated associative polynomial identity (`PI`) algebras over arbitrary commutative rings. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `IsShirshovReducible`, `HasBoundedPower`, `IsShirshovIrreducible`: Shirshov `d`-reducible words, bounded-length `m`-th powers, and Shirshov `(d, m)`-irreducible words over `Fin l`.

**Main results**

- `exists_length_bound_shirshovIrreducible`, `finite_shirshovIrreducible`: combinatorial Shirshov word finiteness theorem.
- `moduleFinite_of_satisfiesPoly_multilinear_of_isIntegral_words`, `moduleFinite_of_satisfiesPoly_int_multilinear_of_isIntegral_words`: Shirshov's finiteness theorem over an arbitrary commutative ring for monic multilinear `C`- and `ℤ`-identities.
- `moduleFinite_of_finiteType_of_satisfiesPoly_multilinear_of_isIntegral`, `moduleFinite_of_finiteType_of_satisfiesPoly_int_multilinear_of_isIntegral`, `moduleFinite_of_finiteType_of_isPI_of_isIntegral`: finite-type integral PI algebra corollaries, including the classical Kurosh problem for algebraic PI algebras over a field.

**Sources**: [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras*; [Giambruno & Zaicev 2005](https://doi.org/10.1090/surv/122), *Polynomial Identities and Asymptotic Methods*


### Standard Identities, the Amitsur--Levitzki Theorem, and Kaplansky's PI Theorem

`PaperLib.RingTheory.PolynomialIdentity.StandardIdentity.AmitsurLevitzkiKaplansky` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/PolynomialIdentity/StandardIdentity/AmitsurLevitzkiKaplansky.lean) · 59 public theorems · 7 definitions · 810 lines

This module provides a self-contained `PaperLib.RingTheory.PolynomialIdentity` foundation for polynomial identity (`PI`) ring theory, uniting the alternating standard polynomial calculus, the Amitsur--Levitzki matrix identity with staircase minimality, and Kaplansky's structure theorems for primitive, simple, and division `PI`-algebras over canonical `Mathlib`, `TauCeti`, and `PaperLib` carriers, derived under standard Lean axioms. Concrete `ℤ` and `ℚ` matrix examples illustrate strict `2n` minimality and Kaplansky's bounds.

**Main definitions**

- `standardPolynomial`: the degree-`d` alternating standard polynomial evaluation $S_d$ in an associative ring.
- `freeStandardPolynomial`: the universal degree-`d` standard polynomial $S_d \in R\langle X_0, \dots, X_{d-1} \rangle$.
- `IsPIAlgebra`, `SatisfiesPolynomial`: canonical predicates for polynomial-identity algebras and polynomial satisfaction.

**Main results**

- **Standard polynomial calculus**: `isPIAlgebra_iff`, `satisfiesPolynomial_iff`, `standardPolynomial_succ`, `standardPolynomial_comp_perm`, `standardPolynomial_eq_zero_of_eq`, `standardPolynomial_eq_zero_of_finrank_lt`, `standardPolynomial_even_of_commute`, `unop_standardPolynomial_op`, and `exteriorAlgebra_triple_commutator_zero`.
- **Amitsur--Levitzki theorem**: `amitsurLevitzki_matrix_vanishes_twoN`, `amitsurLevitzki_matrix_vanishes_of_le`, `amitsurLevitzki_fintype_matrix_vanishes`, `amitsurLevitzki_injective_matrix_subalgebra`, `amitsurLevitzki_end_free_module`, and `amitsurLevitzki_satisfiesFreePoly`.
- **Strict `2n` minimality**: `standardPolynomial_staircase_nonvanishing`, `amitsurLevitzki_minimal_degree`, `amitsurLevitzki_iff_two_mul_le`, `multilinear_identity_degree_lower_bound`, and `polynomial_identity_degree_lower_bound`.
- **Kaplansky's structure theorems**: `kaplansky_primitivePI_matrix_divisionRing`, `kaplansky_primitivePI_simpleArtinian_finiteCenter`, `kaplansky_primitivePI_of_isPI`, `simplePI_finiteCenter_matrix_embedding`, `divisionPI_finiteCenter`, and `end_finsupp_not_isPI`.

**Literature-linked results**

- *theorem, exact match* — Amitsur–Levitzki theorem with strict 2n degree minimality and Kaplansky's theorem that every primitive PI ring is simple Artinian and finite-dimensional over its center. (6 declarations; Amitsur & Levitzki 1950; Kaplansky 1948; Rowen 1980)

**Sources**: [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*; [Giambruno & Zaicev 2005](https://doi.org/10.1090/surv/122), *Polynomial Identities and Asymptotic Methods*; [Drensky 2000](https://openalex.org/W583354138), *Free Algebras and PI-Algebras*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Amitsur & Levitzki 1950](https://doi.org/10.1090/s0002-9939-1950-0036751-9), *Minimal Identities for Algebras*; [Kaplansky 1948](https://doi.org/10.1090/s0002-9904-1948-09049-8), *Rings with a polynomial identity*


