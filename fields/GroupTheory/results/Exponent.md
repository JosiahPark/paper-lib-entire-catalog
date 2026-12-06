# Exponent

Area `PaperLib.GroupTheory.Exponent` of DeepMind's PaperLib: 11 modules, 286 public theorems, 111 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelianAttainment/ExponentBurnsideThree` | 54 | Group Exponent Attainment, Extension Divisibility, and Levi–van der Waerden's Theorem |
| `AssociatedLieRingKostrik/BurnsideExpFour` | 11 | The Two-Generator Burnside Group of Exponent 4 |
| `AssociatedLieRingKostrik/BurnsideSmallExp` | 6 | Burnside Groups of Small Exponent |
| `AssociatedLieRingKostrik/EngelLieRing` | 4 | Associated Graded Lie Rings and the Magnus–Sanov `(p - 1)`-Engel Theorem |
| `AssociatedLieRingKostrik/MultilinearAlgebra` | 32 | Finite Multilinear Associative Algebra and Magnus Homomorphism over `ZMod p` |
| `AssociatedLieRingKostrik/MultilinearMagnus` | 11 | Multilinear Commutator Subgroups and Left-Normed Spanning in `FreeGroup (Fin p)` |
| `LeviVanDerWaerdenSanov/BurnsideBoundedExponent` | 42 | Burnside Groups of Bounded Exponent: Levi--van der Waerden and Sanov |
| `LeviVanDerWaerdenSanov/KostrikinMagnusEngel` | 14 | Kostrikin--Magnus $(p - 1)$-Engel Theorem for Groups of Prime Exponent |
| `LeviVanDerWaerdenSanov/MagnusPowerSeries` | 40 | Magnus Formal Power Series and the Kostrikin–Higman Linearization Word |
| `QuaternionLowExpPGroupInterop/QuaternionDerivedExponent` | 40 | Generalized Quaternion Exponents, Low-Exponent Derived Length, and Order-8 Dichotomy |
| `SubdirectPowerAbelian` | 32 | Countable Subsemigroups of Bounded Torsion and Bounded-Exponent Abelian Groups |

### Group Exponent Attainment, Extension Divisibility, and Levi–van der Waerden's Theorem

`PaperLib.GroupTheory.Exponent.AbelianAttainment.ExponentBurnsideThree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Exponent/AbelianAttainment/ExponentBurnsideThree.lean) · 54 public theorems · 1 definitions · 979 lines

Flags: 1 formalization caveat

This module provides a self-contained foundation for multiplicative group exponents, finite abelian exponent attainment, cyclicity of finite subgroups of unit groups of integral domains and fields, exponent divisibility and preservation laws under extensions and homomorphisms, commutativity of exponent-two groups, and Levi–van der Waerden's theorem for Burnside groups of exponent three, proved entirely under standard Lean axioms.

**Main declarations**

- **Finite abelian exponent attainment and domain-unit cyclicity**: `abelian_exists_orderOf_eq_exponent`, `abelian_exists_orderOf_eq_exponent_of_isMulCommutative`, `abelian_exponent_eq_iSup_orderOf`, `abelian_exponent_eq_max'_orderOf`, `finiteAbelian_isCyclic_iff_exponent_eq_card`, `finiteAbelian_isCyclic_iff_exponent_eq_card_of_isMulCommutative`, `finiteSubgroup_units_isCyclic_of_isDomain`, `finiteSubgroup_field_isCyclic`, `finiteSubgroup_field_mul_isCyclic`, `finite_units_isCyclic_of_isDomain`.
- **Exponent preservation, extension divisibility, and exponent-two commutativity**: `HasExponentDividing`, `hasExponentDividing_def`, `hasExponentDividing_iff`, `hasExponentDividing_iff_exponent_dvd`, `exponent_dvd_iff_forall_pow_eq_one`, `exponent_dvd_of_injective`, `exponent_subgroup_dvd`, `exponent_dvd_of_surjective`, `exponent_quotient_dvd`, `exponent_eq_of_mulEquiv`, `exponent_prod_eq_lcm`, `exponent_pi_eq_lcm`, `exponent_dvd_natCard`, `exponent_subsingleton_eq_one`, `exponent_eq_one_iff_subsingleton`, `exponent_extension_dvd_mul`, `exponent_exact_dvd_mul`, `exponent_dvd_two_isMulCommutative`, `exponent_eq_two_isMulCommutative`.
- **Levi–van der Waerden's theorem for Burnside groups of exponent $3$**: `burnsideExponentThree_commute_conj`, `burnsideExponentThree_commute_sq_conj`, `burnsideExponentThree_twoEngel_left`, `burnsideExponentThree_twoEngel_right`, `burnsideExponentThree_commutator_rotate`, `burnsideExponentThree_tripleCommutator_pow_three`, `burnsideExponentThree_tripleCommutator_mem_center`, `burnsideExponentThree_lowerCentralSeries_three_eq_bot`, `burnsideExponentThree_nilpotencyClass_le_three`, `burnsideExponentThree_nilpotentClassThree`, `burnsideExponentThree_nilpotentClassThree_of_exponent_eq_three`, `nilpotent_finite_of_fg_isMulTorsion`, `burnsideExponentThree_finite_of_fg`, `burnsideExponentThree_finite_of_fg_exponent_eq_three`.
- **Non-vacuity and sharpness witnesses**: `exponent_witness_multiplicative_zmod_six`, `exponent_witness_klein_four`, `exponent_witness_perm_fin_three`, `exponent_witness_heisenberg_zmod_three`, `exponent_witness_zmod_seven_units`.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Levi & van der Waerden 1933](https://doi.org/10.1007/bf02940639), *Über eine besondere Klasse von Gruppen*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic algebra. Groups, rings and fields*


### The Two-Generator Burnside Group of Exponent 4

`PaperLib.GroupTheory.Exponent.AssociatedLieRingKostrik.BurnsideExpFour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Exponent/AssociatedLieRingKostrik/BurnsideExpFour.lean) · 11 public theorems · 30 definitions · 1,411 lines

This module determines the exact order $|B(2, 4)| = 4096$ of the two-generator Burnside group of exponent $4$ (Tobin 1954; Hall 1959) under standard Lean axioms, combining a purely algebraic upper bound with an explicit order-4096 exponent-4 group model:

1. **Upper bound (`natCard_closure_involution_le_of_pow_four`, `natCard_freeBurnsideGroup_two_four_le`)**: in any group of exponent $4$, a subgroup generated by an involution and one further element has order at most $64$. Applying this involution lemma inside $B(2, 4)$ produces a normal subgroup $U \trianglelefteq B(2, 4)$ of order at most $64$ containing $a^2$ such that $B(2, 4) / U$ is generated by an involution and one element, giving $|B(2, 4)| \le 64 \cdot 64 = 4096$.
2. **Explicit order-4096 model (`BurnsideTwoFourModel`, `burnsideTwoFourModel_natCard`, `burnsideTwoFourModel_pow_four`, `le_natCard_freeBurnsideGroup_two_four`)**: an explicit group extension of an abelian group of order $128$ by a two-generator group of order $32$, verified to be a two-generator group of exponent $4$ and order $4096$, yielding a surjection $B(2, 4) \twoheadrightarrow \mathrm{BurnsideTwoFourModel}$ and hence $|B(2, 4)| \ge 4096$.
3. **Exact order and isomorphism (`natCard_freeBurnsideGroup_two_four`, `freeBurnsideTwoFourEquivModel`, `exponentFour_sanovFinite_twoGenOrder4096`)**: combines both bounds with Sanov's finiteness theorem `finite_freeBurnsideGroup_four` from `BurnsideSmallExp`.

**Public declarations** (extracted from source; the module docstring lists none)

`natCard_closure_involution_le_of_pow_four`, `natCard_freeBurnsideGroup_two_four_le`, `BurnsideTwoFourModel`, `BurnsideTwoFourModel.mul`, `BurnsideTwoFourModel.one`, `burnsideTwoFourModel_mul_eq`, `burnsideTwoFourModel_one_eq`, `burnsideTwoFourModel_natCard`, `burnsideTwoFourModel_pow_four`, `le_natCard_freeBurnsideGroup_two_four`, `natCard_freeBurnsideGroup_two_four`, `freeBurnsideTwoFourEquivModel`, `freeBurnsideTwoFourEquivModel_of_zero`, `freeBurnsideTwoFourEquivModel_of_one`, `exponentFour_sanovFinite_twoGenOrder4096`

**Sources**: [Vaughan-Lee 1993](https://doi.org/10.1093/oso/9780198537861.001.0001), *The Restricted Burnside Problem*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Wright 1960](https://doi.org/10.2140/pjm.1960.10.1097), *On groups of exponent four with generators of order two*; [Gupta & Weston 1971](https://doi.org/10.1016/0021-8693(71)90042-1), *On groups of exponent four*


### Burnside Groups of Small Exponent

`PaperLib.GroupTheory.Exponent.AssociatedLieRingKostrik.BurnsideSmallExp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Exponent/AssociatedLieRingKostrik/BurnsideSmallExp.lean) · 6 public theorems · 10 definitions · 979 lines

This module proves the classical finiteness and exact-order theorems for the $d$-generator free Burnside group $B(d, n) = F_d / \langle\!\langle \{w^n : w \in F_d\} \rangle\!\rangle$ directly on the canonical Mathlib quotient presentation `FreeGroup (Fin d) ⧸ Subgroup.normalClosure {w ^ n | w : FreeGroup (Fin d)}` (definitionally identical to `FreeBurnsideGroup d n` in `PaperLib.GroupTheory.AsymptoticRigidity.Defs`, which cannot be imported here because its transitive dependency `PaperLib.GroupTheory.ArithmeticLattice.Arithmetic` currently fails to build) under standard Lean axioms:

1. **Levi–van der Waerden theorem for exponent $3$**: `isBoundedEngel_two_of_pow_three`, `natCard_freeBurnsideGroup_three` ($|B(d, 3)| = 3^{d + \binom{d}{2} + \binom{d}{3}}$), `freeBurnsideTwoThreeEquivHeisenberg` ($B(2, 3) \simeq \mathrm{Heis}(\mathbb{Z}/3\mathbb{Z})$), and `burnsideB23_orderTwentySeven_heisenberg_witness`.
2. **Sanov's finiteness theorem for exponent $4$**: `finite_freeBurnsideGroup_four` (every finitely generated Burnside group $B(d, 4)$ of exponent $4$ is finite).

**Public declarations** (extracted from source; the module docstring lists none)

`isBoundedEngel_two_of_pow_three`, `natCard_freeBurnsideGroup_three`, `freeBurnsideTwoThreeEquivHeisenberg`, `freeBurnsideTwoThreeEquivHeisenberg_of_zero`, `freeBurnsideTwoThreeEquivHeisenberg_of_one`, `burnsideB23_orderTwentySeven_heisenberg_witness`, `finite_freeBurnsideGroup_four`

**Sources**: [Vaughan-Lee 1993](https://doi.org/10.1093/oso/9780198537861.001.0001), *The Restricted Burnside Problem*; [Neumann 1967](https://doi.org/10.1007/978-3-642-88599-0), *Varieties of Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Levi & van der Waerden 1933](https://doi.org/10.1007/bf02940639), *Über eine besondere Klasse von Gruppen*; [Adian 1979](https://doi.org/10.1007/978-3-642-66932-3), *The Burnside Problem and Identities in Groups*


### Associated Graded Lie Rings and the Magnus–Sanov `(p - 1)`-Engel Theorem

`PaperLib.GroupTheory.Exponent.AssociatedLieRingKostrik.EngelLieRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Exponent/AssociatedLieRingKostrik/EngelLieRing.lean) · 4 public theorems · 3 definitions · 921 lines

This module packages Lazard–Magnus's associated graded Lie ring on the lower central series of a group `G` (whose Jacobi identity descends from Mathlib's Hall–Witt identity `conj_commutatorElement_left_commutatorElement_mul`), establishes exponent annihilation on `Group.LowerCentralLieRing G` and its homogeneous pieces, and proves the Magnus–Sanov `(p - 1)`-Engel theorem for groups of prime exponent `p`.

**Main results**

- `PaperLib.GroupTheory.Exponent.lowerCentralLieRing_nsmul_eq_zero_of_pow_eq_one`: if `∀ g : G, g ^ n = 1`, then `n • x = 0` for every `x : Group.LowerCentralLieRing G`.
- `PaperLib.GroupTheory.Exponent.lowerCentralAssociatedGraded_isLieRing`: packages the canonical `LieRing` structure on `Group.LowerCentralLieRing G`, alternatingness, the Jacobi identity, and the homogeneous commutator bracket law.
- `PaperLib.GroupTheory.Exponent.lowerCentralGradedPiece_nsmul_eq_zero`: if `∀ g : G, g ^ n = 1`, then `n • u = 0` on every graded piece `γ_m(G) / γ_{m + 1}(G)`.
- `PaperLib.GroupTheory.Exponent.sanovMagnus_primeExponentP_pMinusOneEngel`: if `p` is prime and `∀ g : G, g ^ p = 1`, then `Group.LowerCentralLieRing G` is annihilated by `p` and satisfies the bounded `(p - 1)`-Engel identity `LieRing.IsBoundedEngel (p - 1) (Group.LowerCentralLieRing G)`.

**Sources**: Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1--3*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Gorenstein 2007, *Finite Groups*


### Finite Multilinear Associative Algebra and Magnus Homomorphism over `ZMod p`

`PaperLib.GroupTheory.Exponent.AssociatedLieRingKostrik.MultilinearAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Exponent/AssociatedLieRingKostrik/MultilinearAlgebra.lean) · 32 public theorems · 15 definitions · 964 lines

This module constructs the finite multilinear associative algebra `MLAlg p` over `ZMod p` spanned by duplicate-free words in `Fin p`, defines the multilinear Magnus homomorphism `magnusHom p : FreeGroup (Fin p) →* (MLAlg p)ˣ`, and computes its action on left-normed commutators and on the polarized `p`-th power word `polarizedPowWord p`.

**Main definitions and theorems**

- `MLWord p` and `MLAlg p`: duplicate-free words in `Fin p` and their finite-support `ZMod p`-span, endowed with the ring instance `instRingMLAlg p`.
- `mlX i`, `mlGenUnit i`, and `magnusHom p`: the generators `X_i` (`X_i^2 = 0`) and the Magnus homomorphism `FreeGroup (Fin p) →* (MLAlg p)ˣ` sending `FreeGroup.of i ↦ 1 + X_i`.
- `MLMinLen`, `MLExactSupp`, `leftNormedComm`, and `leftNormedML`: length and support filtrations on `MLAlg p`, showing `magnusHom p (leftNormedComm _) = 1 + leftNormedML _` with leading coefficient `1` on the matching word (`leftNormedML_apply_cons_head`).
- `projFree S` and `polarizedPowWord p`: coordinate projections on `FreeGroup (Fin p)` and the inclusion–exclusion polarization of `(x_0 ⋯ x_{p-1})^p`, with `magnusHom_polarizedPowWord`.
- All proofs use standard Lean axioms.

**Sources**: [Vaughan-Lee 1993](https://doi.org/10.1093/oso/9780198537861.001.0001), *The Restricted Burnside Problem*; Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1--3*; Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Magnus 1935](https://doi.org/10.1007/bf01472217), *Beziehungen zwischen Gruppen und Idealen in einem speziellen Ring*; [Magnus 1950](https://doi.org/10.2307/1969512), *A Connection between The Baker-Hausdorff Formula and a Problem of Burnside*; [Lyndon 1954](https://doi.org/10.1090/s0002-9947-1954-0064049-x), *On Burnside's problem*


### Multilinear Commutator Subgroups and Left-Normed Spanning in `FreeGroup (Fin p)`

`PaperLib.GroupTheory.Exponent.AssociatedLieRingKostrik.MultilinearMagnus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Exponent/AssociatedLieRingKostrik/MultilinearMagnus.lean) · 11 public theorems · 6 definitions · 1,004 lines

This module establishes the free-group multilinear commutator calculus underlying the Magnus–Sanov `(p - 1)`-Engel theorem:

- `multKer S`, `multCommSub S`, and `multErrSub S`: coordinate-erasing kernel intersection, inductively defined multilinear commutator subgroup, and higher-weight error subgroup in `FreeGroup (Fin p)`.
- `multKer_eq_multCommSub`: every element annihilated by all single-letter erasures `i ∈ S` belongs to `multCommSub S`.
- `multCommSub_map_le_lcs` and `multErrSub_map_le_lcs`: weight bounds mapping `multCommSub S` and `multErrSub S` into the lower central series of any group `G`.
- `magnusHom_eq_one_of_mem_multErrSub_univ`: the full-support error subgroup `multErrSub univ` lies in the kernel of `magnusHom p`.
- `leftNormedSub S i₀` and `multCommSub_le_leftNormed_sup_err`: modulo `multErrSub S`, every element of `multCommSub S` is a product of duplicate-free left-normed commutators rooted at `i₀`.

**Public declarations** (extracted from source; the module docstring lists none)

`multKer`, `mem_multKer_iff`, `multCommSub`, `multErrSub`, `multErrSub_eq_sup`, `multCommSub_normal`, `multErrSub_normal`, `multKer_eq_multCommSub`, `multCommSub_map_le_lcs`, `multErrSub_map_le_lcs`, `magnusHom_eq_one_of_mem_multErrSub_univ`, `leftNormedSub`, `leftNormedSub_le_iff`, `leftNormedComm_mem_multCommSub`, `multCommSub_le_leftNormed_sup_err`

**Sources**: [Vaughan-Lee 1993](https://doi.org/10.1093/oso/9780198537861.001.0001), *The Restricted Burnside Problem*; Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Magnus 1935](https://doi.org/10.1007/bf01472217), *Beziehungen zwischen Gruppen und Idealen in einem speziellen Ring*; [Magnus 1950](https://doi.org/10.2307/1969512), *A Connection between The Baker-Hausdorff Formula and a Problem of Burnside*; [Hall & Higman 1956](https://doi.org/10.1112/plms/s3-6.1.1), *On the p-Length of p-Soluble Groups and Reduction Theorems for Burnside's Problem*


### Burnside Groups of Bounded Exponent: Levi--van der Waerden and Sanov

`PaperLib.GroupTheory.Exponent.LeviVanDerWaerdenSanov.BurnsideBoundedExponent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Exponent/LeviVanDerWaerdenSanov/BurnsideBoundedExponent.lean) · 42 public theorems · 16 definitions · 1,340 lines

This module formalizes the bounded-exponent predicate, free Burnside groups $B(m, n)$, and the classical positive solutions to the Burnside problem for exponents $3$ and $4$ under standard Lean axioms directly on Mathlib's quotient presentation (note that `PaperLib.GroupTheory.AsymptoticRigidity.Defs` cannot be imported here because its transitive dependency `PaperLib.GroupTheory.ArithmeticLattice.Arithmetic` currently fails to build under Lean `v4.36.0`, matching `BurnsideSmallExp.lean`).

**Main declarations**

- `GroupTheory.BrieskornSanovSpecker.HasExponentDividing`: $1 \le n$ and $g^n = 1$ for all $g$.
- `GroupTheory.BrieskornSanovSpecker.FreeBurnsideGroup`: $B(m, n) = F_m / \langle\!\langle w^n \rangle\!\rangle$.
- `GroupTheory.BrieskornSanovSpecker.leviVanDerWaerden_burnsideThree_card`: Levi--van der Waerden theorem for exponent $3$.
- `GroupTheory.BrieskornSanovSpecker.sanov_burnsideExponentFour_locallyFinite`: Sanov's theorem for exponent $4$.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Vaughan-Lee 1993](https://doi.org/10.1093/oso/9780198537861.001.0001), *The Restricted Burnside Problem*; [Neumann 1967](https://doi.org/10.1007/978-3-642-88599-0), *Varieties of Groups*; [Adian 1979](https://doi.org/10.1007/978-3-642-66932-3), *The Burnside Problem and Identities in Groups*; [Levi & van der Waerden 1933](https://doi.org/10.1007/bf02940639), *Über eine besondere Klasse von Gruppen*


### Kostrikin--Magnus $(p - 1)$-Engel Theorem for Groups of Prime Exponent

`PaperLib.GroupTheory.Exponent.LeviVanDerWaerdenSanov.KostrikinMagnusEngel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Exponent/LeviVanDerWaerdenSanov/KostrikinMagnusEngel.lean) · 14 public theorems · 7 definitions · 1,077 lines

This module transfers the Magnus--Higman deletion congruence for `burnsideTestWord p` from `FreeGroup (Fin p)` into the associated lower central Lie ring `Group.LowerCentralLieRing G`, proves the Jacobi-shift word decomposition modulo $\gamma_p(F_p)$, and establishes the Kostrikin--Magnus $(p - 1)$-Engel theorem `PaperLib.GroupTheory.Exponent.associatedLieRing_exponentP_engelPSubOne` and its adjoint operator form under standard Lean axioms.

**Main definitions**

- `PaperLib.GroupTheory.Exponent.iterRightLie`: right-nested Lie bracket along a list.

**Main results**

- `PaperLib.GroupTheory.Exponent.lowerCentralLieRing_nsmul_eq_zero`: bounded exponent $n$ annihilates the associated Lie ring $\mathcal{L}(G)$.
- `PaperLib.GroupTheory.Exponent.iterRightLie_nil`, `PaperLib.GroupTheory.Exponent.iterRightLie_cons`, `PaperLib.GroupTheory.Exponent.iterRightLie_append`, `PaperLib.GroupTheory.Exponent.iterRightLie_replicate`, `PaperLib.GroupTheory.Exponent.iterRightLie_zero`, `PaperLib.GroupTheory.Exponent.iterRightLie_add`, `PaperLib.GroupTheory.Exponent.iterRightLie_neg`, `PaperLib.GroupTheory.Exponent.iterRightLie_sub`, `PaperLib.GroupTheory.Exponent.iterRightLie_nsmul`, `PaperLib.GroupTheory.Exponent.iterRightLie_zsmul`: equational and additive API for `iterRightLie`.
- `PaperLib.GroupTheory.Exponent.burnsideTestWord_eq_prod_mul_rem`: Jacobi-shift expansion of `burnsideTestWord p` modulo $\gamma_p(F_p)$.
- `PaperLib.GroupTheory.Exponent.associatedLieRing_exponentP_engelPSubOne`: $(p - 1)$-Engel identity $(\mathrm{ad}\, x)^{p - 1}(y) = 0$ on $\mathcal{L}(G)$ for prime exponent $p$.
- `PaperLib.GroupTheory.Exponent.toEnd_pow_sub_one_eq_zero_of_exponent_prime`: adjoint operator formulation `LieModule.toEnd ℤ (Group.LowerCentralLieRing G) (Group.LowerCentralLieRing G) x ^ (p - 1) = 0`.

**Sources**: Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1--3*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Magnus Formal Power Series and the Kostrikin–Higman Linearization Word

`PaperLib.GroupTheory.Exponent.LeviVanDerWaerdenSanov.MagnusPowerSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Exponent/LeviVanDerWaerdenSanov/MagnusPowerSeries.lean) · 40 public theorems · 11 definitions · 1,233 lines

This module develops coordinate-zeroing endomorphisms `zeroVar`, the characteristic-`p` Freshman's Dream identity `one_add_pow_prime`, coordinate-deletion endomorphisms `freeGroupDel` on `FreeGroup (Fin p)`, and the filtration-order bounds on `FreeGroup.magnusHom` into `TauCeti.WordSeries.magnusUnitSubgroup` over `ZMod p`, culminating in the Magnus coefficient congruence `burnsideTestWord_magnus_coeff_mod_prime` for the Kostrikin–Higman test word `burnsideTestWord p`.

**Main definitions**

- `PaperLib.GroupTheory.Exponent.zeroVar`: coordinate-zeroing ring endomorphism on `TauCeti.WordSeries X R` sending `X j ↦ 0`.
- `PaperLib.GroupTheory.Exponent.freeGroupDel`: coordinate-deletion endomorphism on `FreeGroup (Fin p)`.
- `PaperLib.GroupTheory.Exponent.powClosureSubgroup`: subgroup of `FreeGroup (Fin p)` generated by all `p`-th powers.
- `PaperLib.GroupTheory.Exponent.burnsideTestWord0`, `PaperLib.GroupTheory.Exponent.burnsideTestWordRec`, `PaperLib.GroupTheory.Exponent.burnsideTestWord`: base word `(x_0 ⋯ x_{p-1})^p` and the recursive Kostrikin–Higman inclusion–exclusion word annihilated by every `freeGroupDel j`.
- `PaperLib.GroupTheory.Exponent.iterRightComm`, `PaperLib.GroupTheory.Exponent.evalSymComm`, `PaperLib.GroupTheory.Exponent.iterRightAssoc`: right-nested group, symbolic free-group, and associative ring commutators.
- `PaperLib.GroupTheory.Exponent.permIndexWord`: permutation index word in `List (Fin p)` associated to `τ : Equiv.Perm (Fin (p - 1))`.

**Main results**

- `PaperLib.GroupTheory.Exponent.one_add_pow_prime`: Freshman's Dream `(1 + q) ^ p = 1 + q ^ p` in `TauCeti.WordSeries X (ZMod p)`.
- `PaperLib.GroupTheory.Exponent.burnsideTestWord_mem_powClosureSubgroup`, `PaperLib.GroupTheory.Exponent.freeGroupDel_burnsideTestWord_eq_one`: `burnsideTestWord p` lies in `powClosureSubgroup p` and is annihilated by every coordinate deletion.
- `PaperLib.GroupTheory.Exponent.zeroVar_magnusHom`: intertwining of `freeGroupDel j` and `zeroVar j` under `FreeGroup.magnusHom (ZMod p)`.
- `PaperLib.GroupTheory.Exponent.mem_filtration_magnusHom_lowerCentralSeries`: lower central filtration bound sending `γ_m(F_p)` into `1 + TauCeti.WordSeries.filtration (m + 1)`.
- `PaperLib.GroupTheory.Exponent.burnsideTestWord_magnus_coeff_mod_prime`: coefficient congruences `c τ ≡ 1 (mod p)` in the commutator expansion of `burnsideTestWord p`.

**Sources**: Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1--3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Gorenstein 2007, *Finite Groups*


### Generalized Quaternion Exponents, Low-Exponent Derived Length, and Order-8 Dichotomy

`PaperLib.GroupTheory.Exponent.QuaternionLowExpPGroupInterop.QuaternionDerivedExponent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Exponent/QuaternionLowExpPGroupInterop/QuaternionDerivedExponent.lean) · 40 public theorems · 0 definitions · 802 lines

This module bridges the explicit presentation and exponent formulas for generalized quaternion (dicyclic) groups `QuaternionGroup n` ($Q_{4n}$) with Philip Hall's low-exponent $p$-group derived-length bounds (`PaperLib.GroupTheory.PGroup.LowExponentDerived`), derived length and metabelianity (`PaperLib.GroupTheory.Solvable.DerivedLength`), and the exact classification of non-abelian groups of order $8$ via dihedral recognition (`TauCeti.nonempty_dihedralGroup_mulEquiv`) and `TauCeti.exponent_quaternionGroup_two`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- **Exponents**: `PaperLib.GroupTheory.Exponent.quaternionGroup_exponent_of_even`, `PaperLib.GroupTheory.Exponent.quaternionGroup_exponent_of_odd`, `PaperLib.GroupTheory.Exponent.quaternionGroup_exponent_eq_natCard_of_odd`, `PaperLib.GroupTheory.Exponent.quaternionGroup_two_mul_exponent_eq_natCard_of_even`, `PaperLib.GroupTheory.Exponent.quaternionTwoPow_exponent_exact`, `PaperLib.GroupTheory.Exponent.quaternionTwoPow_exponent_all`, `PaperLib.GroupTheory.Exponent.quaternionTwoPow_two_mul_exponent_eq_natCard`, `PaperLib.GroupTheory.Exponent.quaternionTwoPow_exponent_half_card`, `PaperLib.GroupTheory.Exponent.dihedralTwoPow_exponent_eq_quaternionTwoPow_exponent`, `PaperLib.GroupTheory.Exponent.dihedralFour_exponent_ne_quaternionFour_exponent`, `PaperLib.GroupTheory.Exponent.quaternionZero_exponent_eq_zero`, `PaperLib.GroupTheory.Exponent.quaternionFour_exponent_eq_four`, `PaperLib.GroupTheory.Exponent.quaternionSixteen_exponent_eq_eight`, `PaperLib.GroupTheory.Exponent.quaternionThirtyTwo_exponent_eq_sixteen`.
- **Derived length and Hall sharpness**: `PaperLib.GroupTheory.Exponent.quaternionGroup_isMetabelian`, `PaperLib.GroupTheory.Exponent.quaternionGroup_derivedLength_le_two`, `PaperLib.GroupTheory.Exponent.quaternionGroup_one_derivedLength_eq_one`, `PaperLib.GroupTheory.Exponent.quaternionGroup_derivedLength_eq_two_of_ne_one`, `PaperLib.GroupTheory.Exponent.quaternionGroup_derivedLength_exact`, `PaperLib.GroupTheory.Exponent.dihedralGroup_derivedLength_exact`, `PaperLib.GroupTheory.Exponent.quaternionZero_derivedLength_eq_two`, `PaperLib.GroupTheory.Exponent.quaternionEight_derivedLength_eq_two`, `PaperLib.GroupTheory.Exponent.quaternionSixteen_derivedLength_eq_two`, `PaperLib.GroupTheory.Exponent.quaternionThirtyTwo_derivedLength_eq_two`, `PaperLib.GroupTheory.Exponent.quaternionTwoPow_derivedLength_exact`, `PaperLib.GroupTheory.Exponent.quaternionTwoPow_hall_derivedLength_sharpness`, `PaperLib.GroupTheory.Exponent.quaternionTwoPow_sixtyFour_beyond_hall_exponent`.
- **Order-8 classification and prime-cube contrast**: `PaperLib.GroupTheory.Exponent.orderEight_nonabelian_has_orderFour_element`, `PaperLib.GroupTheory.Exponent.orderEight_nonabelian_dihedral_of_noncentral_involution`, `PaperLib.GroupTheory.Exponent.orderEight_nonabelian_dihedralOrQuaternion`, `PaperLib.GroupTheory.Exponent.not_nonempty_dihedralFour_and_quaternionTwo`, `PaperLib.GroupTheory.Exponent.orderEight_nonabelian_exclusive_dichotomy`, `PaperLib.GroupTheory.Exponent.orderEight_nonabelian_noncentral_involution_iff_dihedral`, `PaperLib.GroupTheory.Exponent.orderEight_nonabelian_all_involutions_central_iff_quaternion`, `PaperLib.GroupTheory.Exponent.orderEight_nonabelian_exponent_eq_four`, `PaperLib.GroupTheory.Exponent.orderEight_nonabelian_isMetabelian`, `PaperLib.GroupTheory.Exponent.orderEight_nonabelian_derivedLength_eq_two`, `PaperLib.GroupTheory.Exponent.orderEight_nonabelian_center_card_eq_two`, `PaperLib.GroupTheory.Exponent.exists_nonabelian_order_prime_cube`, `PaperLib.GroupTheory.Exponent.orderPrimeCube_odd_vs_two_noncentral_contrast`.

**Sources**: Gorenstein 2007, *Finite Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Countable Subsemigroups of Bounded Torsion and Bounded-Exponent Abelian Groups

`PaperLib.GroupTheory.Exponent.SubdirectPowerAbelian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Exponent/SubdirectPowerAbelian.lean) · 32 public theorems · 12 definitions · 611 lines

Group-theoretic core for the countability of countable subdirect powers of finite abelian groups (Hickin--Plotkin 1981, McKenzie 1982; cf. Clayton--Ruškuc 2022): nonempty subsemigroups of bounded-torsion groups (and finite-group direct powers `X → G`) are subgroups; countable bounded-exponent abelian groups are classified by countable multiplicity profiles via primary decomposition and Prüfer's first theorem; and finite commutative groups have countably many isomorphism classes of countable nonempty subsemigroups (and subgroups) of `ℕ → G`.

**Main declarations**

- `PaperLib.Group.subgroupOfSubsemigroupOfPowEqOne`, `PaperLib.Group.subsemigroupMulEquivSubgroupOfPowEqOne`, `PaperLib.Group.exists_subgroup_of_subsemigroup_of_pow_eq_one`, `PaperLib.Group.pi_pow_natCard_eq_one`, `PaperLib.Group.exists_subgroup_of_subsemigroup_pi_of_finite`
- `PaperLib.AddCommGroup.BoundedAbelianIndex`, `PaperLib.AddCommGroup.instFiniteBoundedAbelianIndex`, `PaperLib.AddCommGroup.instCountableBoundedAbelianProfile`, `PaperLib.AddCommGroup.BoundedAbelianModel`, `PaperLib.AddCommGroup.boundedAbelianModelEquiv`, `PaperLib.AddCommGroup.zmodFourProdZmodTwoEquiv`, `PaperLib.AddCommGroup.exists_addEquiv_boundedAbelianModel_of_countable`
- `PaperLib.Group.exists_mulEquiv_multiplicative_boundedAbelianModel_of_countable`, `PaperLib.Group.subsemigroupMulEquivSetoid`, `PaperLib.Group.subgroupMulEquivSetoid`, `PaperLib.Group.countable_quotient_of_subsemigroup_pi_family`, `PaperLib.Group.countable_quotient_mulEquiv_subsemigroup_pi`, `PaperLib.Group.countable_quotient_mulEquiv_of_finite_commGroup_subsemigroup`, `PaperLib.Group.cardinalMk_quotient_mulEquiv_of_finite_commGroup_subsemigroup`, `PaperLib.Group.countable_quotient_mulEquiv_of_finite_commGroup_subgroup`, `PaperLib.Group.cardinalMk_quotient_mulEquiv_of_finite_commGroup_subgroup`
- `PaperLib.AddCommGroup.zmodFourProdZmodTwoProfile`, `PaperLib.AddCommGroup.exists_nontrivial_zmodFourProdZmodTwo_boundedAbelianModel`, `PaperLib.Group.exists_nontrivial_top_subsemigroup_pi_bool_zmodTwo`, `PaperLib.Group.exists_nontrivial_subsemigroup_not_subgroup_of_unbounded`, `PaperLib.Group.exists_nontrivial_quotient_mulEquiv_zmodTwo`

**Literature-linked results**

- *theorem, close match* — Subgroup closure of nonempty subsemigroups in bounded-torsion groups, Prüfer's first theorem classifying countable bounded-exponent abelian groups into direct sums of cyclic `p^k`-groups, and countability of isomorphism classes of countable subsemigroups of `ℕ → G` for finite abelian `G`. (32 declarations; Fuchs 2015; Fuchs 1960; Hickin & Plotkin 1981)

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Fuchs 2015](https://doi.org/10.1007/978-3-319-19422-6), *Abelian Groups*; [Hickin & Plotkin 1981](https://doi.org/10.1090/s0002-9947-1981-0610969-0), *Boolean Powers: Direct Decomposition and Isomorphism Types*; [Fuchs 1960](https://openalex.org/W3135668875), *Abelian Groups*


