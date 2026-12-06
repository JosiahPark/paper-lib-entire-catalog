# Triangle Group

Area `PaperLib.GroupTheory.TriangleGroup` of DeepMind's PaperLib: 9 modules, 386 public theorems, 99 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Abelianization` | 22 | Abelianization, Commutator Index, and Perfectness of Triangle Groups |
| `Coxeter` | 47 | Reflection Triangle Groups, Exact Generator Orders, and Tits Linear Faithfulness |
| `EuclideanStructure` | 29 | Translation Subgroups, Solvability, Torus Quotients, and Hopfianity of Euclidean Triangle Groups |
| `EvenLengthSubgroup` | 24 | Even-Length Rotation Subgroup of a Coxeter System |
| `Hurwitz` | 48 | Hurwitz Groups, Riemann–Hurwitz Divisibility, and Klein's `PSL(2, 𝔽₇)` Realization |
| `Macbeath` | 80 | Macbeath's Theorem, Arithmetic Classification, Trace-Square Invariants, and Hurwitz Realizations |
| `MacbeathFamily` | 5 | Macbeath's Infinite Family of Projective Linear Hurwitz Groups |
| `Symmetry` | 72 | Symmetric Parameter Functoriality, Divisibility Quotients, Free Products, and Finiteness |
| `Wallpaper` | 59 | Crystallographic Wallpaper Isomorphisms for Euclidean Triangle Groups |

### Abelianization, Commutator Index, and Perfectness of Triangle Groups

`PaperLib.GroupTheory.TriangleGroup.Abelianization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/TriangleGroup/Abelianization.lean) · 22 public theorems · 9 definitions · 532 lines

For arbitrary natural numbers `a b c : ℕ` (including cuspidal parameters equal to `0`), this module computes the abelianization of the oriented triangle group `TauCeti.TriangleGroup a b c` via an explicit Bézout change of generators, deduces its cardinality, commutator index, finiteness, and Chinese remainder cyclicity criteria, and proves the pairwise-coprime perfectness characterization.

**Main declarations**

- `TauCeti.TriangleGroup.abelianizationHom`, `TauCeti.TriangleGroup.abelianizationInvHom`, `TauCeti.TriangleGroup.abelianizationEquiv`: explicit Bézout group isomorphism `Abelianization (TriangleGroup a b c) ≃* Multiplicative (ZMod g) × Multiplicative (ZMod q)` for `g = Nat.gcd a b` and `q = Nat.gcd (Nat.lcm a b) c`, unconditional across `ℕ³`.
- `TauCeti.TriangleGroup.gcd_mul_gcd_lcm_eq`, `TauCeti.TriangleGroup.natCard_abelianization`, `TauCeti.TriangleGroup.index_commutator`, `TauCeti.TriangleGroup.finite_abelianization_iff`: unconditional identity `g * q = Nat.gcd (a * b) (Nat.gcd (b * c) (c * a))`, abelianization cardinality, commutator subgroup index, and finiteness characterization.
- `TauCeti.TriangleGroup.coprime_gcd_gcd_lcm_of_gcd_eq_one`, `TauCeti.TriangleGroup.abelianizationEquivCyclicOfGcdEqOne`, `TauCeti.TriangleGroup.isCyclic_abelianization_of_gcd_eq_one`: Chinese remainder cyclic isomorphism and cyclicity when `Nat.gcd (Nat.gcd a b) c = 1`.
- `TauCeti.TriangleGroup.isPerfect_iff_gcd_eq_one`, `TauCeti.TriangleGroup.isPerfect_iff`, `TauCeti.TriangleGroup.instIsPerfectTwoThreeSeven`: perfectness of `TriangleGroup a b c` holds if and only if `a, b, c` are pairwise coprime.

**Sources**: [Magnus 1974](https://doi.org/10.1016/s0079-8169(08)x6139-2), *Noneuclidean Tesselations and Their Groups*; [Coxeter & Moser 1972](https://doi.org/10.1007/978-3-662-21946-1), *Generators and Relations for Discrete Groups*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Conder 1990](https://doi.org/10.1090/s0273-0979-1990-15933-6), *Hurwitz groups: A brief survey*


### Reflection Triangle Groups, Exact Generator Orders, and Tits Linear Faithfulness

`PaperLib.GroupTheory.TriangleGroup.Coxeter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/TriangleGroup/Coxeter.lean) · 47 public theorems · 14 definitions · 755 lines

Building on `PaperLib.GroupTheory.TriangleGroup.EvenLengthSubgroup` and `PaperLib.GroupTheory.TriangleGroup.Symmetry`, this module constructs the involutive orientation-reversing automorphism `reflAut` of `Δ(a, b, c)` and the rank-three reflection triangle Coxeter matrix `triangleCoxeterMatrix` for `a, b, c ≠ 1`, proves von Dyck's index-two semidirect product isomorphism `(Δ(a, b, c) ⋊ Multiplicative (ZMod 2)) ≃* W(a, b, c)` identifying `Δ(a, b, c)` with the even-length subgroup of `W(a, b, c)`, deduces the exact generator order formulas across all of `ℕ³`, and constructs Tits' faithful three-dimensional real linear representation of `Δ(a, b, c)` for `a, b, c ≠ 1`.

**Main declarations**

- `TauCeti.TriangleGroup.reflAut`, `TauCeti.TriangleGroup.reflAct`, `TauCeti.TriangleGroup.ExtendedTriangleGroup`: involutive orientation-reversing automorphism and extended triangle group for arbitrary `a, b, c : ℕ`.
- `TauCeti.TriangleGroup.triangleCoxeterMatrix`, `TauCeti.TriangleGroup.toReflectionGroup`, `TauCeti.TriangleGroup.extendedEquivReflectionGroup`, `TauCeti.TriangleGroup.equivEvenLengthSubgroup`: rank-three triangle Coxeter matrix and von Dyck's embedding and semidirect isomorphism for `a, b, c ≠ 1`.
- `TauCeti.TriangleGroup.natCard_reflectionTriangleGroup`, `TauCeti.TriangleGroup.finite_reflectionTriangleGroup_iff`, `TauCeti.TriangleGroup.finite_reflectionTriangleGroup_iff_orbifoldEulerChar_pos`: cardinality doubling and finiteness criteria for `W(a, b, c)`.
- `TauCeti.TriangleGroup.orderOf_x_of_ne_one`, `TauCeti.TriangleGroup.orderOf_y_of_ne_one`, `TauCeti.TriangleGroup.orderOf_z_of_ne_one`, `TauCeti.TriangleGroup.orderOf_x`, `TauCeti.TriangleGroup.orderOf_y`, `TauCeti.TriangleGroup.orderOf_z`: exact generator orders away from `1` and unconditionally across `ℕ³`.
- `TauCeti.TriangleGroup.linearRep`, `TauCeti.TriangleGroup.linearRep_injective`: Tits' faithful three-dimensional real linear representation of `Δ(a, b, c)` for `a, b, c ≠ 1`.
- `TauCeti.TriangleGroup.natCard_reflectionTriangleGroup_two_three_three`, `TauCeti.TriangleGroup.natCard_reflectionTriangleGroup_two_three_four`, `TauCeti.TriangleGroup.natCard_reflectionTriangleGroup_two_three_five`, `TauCeti.TriangleGroup.natCard_reflectionTriangleGroup_two_two`, `TauCeti.TriangleGroup.orderOf_x_two_one_three`: full polyhedral reflection orders (`24`, `48`, `120`, `4 * m`) and order collapse at parameter `1`.

**Sources**: [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; Bourbaki 2002, *Lie Groups and Lie Algebras, Chapters 4–6*; [Davis 2025](https://doi.org/10.1007/978-3-031-91303-7), *The Geometry and Topology of Coxeter Groups*; [Coxeter & Moser 1972](https://doi.org/10.1007/978-3-662-21946-1), *Generators and Relations for Discrete Groups*; [Magnus 1974](https://doi.org/10.1016/s0079-8169(08)x6139-2), *Noneuclidean Tesselations and Their Groups*


### Translation Subgroups, Solvability, Torus Quotients, and Hopfianity of Euclidean Triangle Groups

`PaperLib.GroupTheory.TriangleGroup.EuclideanStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/TriangleGroup/EuclideanStructure.lean) · 29 public theorems · 7 definitions · 471 lines

Building on `PaperLib.GroupTheory.TriangleGroup.Wallpaper` and `PaperLib.GroupTheory.Quotient.Hopfian`, this module constructs the torsion-free rank-two translation normal subgroup `euclideanTranslationSubgroup` of finite index `lcm(lcm(a, b), c)` for every Euclidean triangle signature `IsEuclideanSignature a b c`, proves metabelian commutativity of the derived subgroup and solvability, constructs parameterized modulo-`k` discrete torus quotients of exact cardinality `lcm(lcm(a, b), c) * k ^ 2`, and establishes residual finiteness and Hopfianity of all Euclidean triangle groups via Malcev's theorem.

**Main declarations**

- `TauCeti.TriangleGroup.euclideanTranslationSubgroup`, `TauCeti.TriangleGroup.euclideanTranslationSubgroupEquiv`, `TauCeti.TriangleGroup.quotientEuclideanTranslationSubgroupEquiv`, `TauCeti.TriangleGroup.index_euclideanTranslationSubgroup`, `TauCeti.TriangleGroup.eq_one_of_isOfFinOrder_euclideanTranslationSubgroup`, `TauCeti.TriangleGroup.commutator_le_euclideanTranslationSubgroup`: torsion-free rank-two translation normal subgroup of finite index `lcm(lcm(a, b), c)`.
- `TauCeti.TriangleGroup.isMulCommutative_commutator_of_isEuclideanSignature`, `TauCeti.TriangleGroup.isSolvable_of_isEuclideanSignature`: metabelian commutativity of the derived subgroup and solvability of Euclidean triangle groups.
- `TauCeti.TriangleGroup.latticeModRotOfSignature`, `TauCeti.TriangleGroup.wallpaperModActOfEuclidean`, `TauCeti.TriangleGroup.torusQuotientHom`, `TauCeti.TriangleGroup.torusQuotientHom_surjective`, `TauCeti.TriangleGroup.natCard_torusSemidirect`, `TauCeti.TriangleGroup.residuallyFinite_of_isEuclideanSignature`, `TauCeti.TriangleGroup.isHopfian_of_isEuclideanSignature`, `TauCeti.TriangleGroup.injective_of_surjective_of_isEuclideanSignature`: finite torus quotients of cardinality `d * k ^ 2`, residual finiteness, and Hopfianity via Malcev's theorem.

**Sources**: [Coxeter & Moser 1972](https://doi.org/10.1007/978-3-662-21946-1), *Generators and Relations for Discrete Groups*; [Magnus 1974](https://doi.org/10.1016/s0079-8169(08)x6139-2), *Noneuclidean Tesselations and Their Groups*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Schattschneider 1978](https://doi.org/10.1080/00029890.1978.11994612), *The Plane Symmetry Groups: Their Recognition and Notation*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Even-Length Rotation Subgroup of a Coxeter System

`PaperLib.GroupTheory.TriangleGroup.EvenLengthSubgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/TriangleGroup/EvenLengthSubgroup.lean) · 24 public theorems · 4 definitions · 327 lines

For any Coxeter system `cs : CoxeterSystem M W` on an index type `B`, this module defines the even-length (rotation) normal subgroup `cs.evenLengthSubgroup := cs.lengthParity.ker`, proves its word-length parity characterization, establishes its index `2` and explicit semidirect product splitting `cs.evenLengthSubgroup ⋊[cs.evenLengthConjAct i₀] Multiplicative (ZMod 2) ≃* W` for any base index `i₀ : B`, and proves generation by pairwise reflection products `cs.simple i₀ * cs.simple j` and `cs.simple i * cs.simple j`.

**Main declarations**

- `CoxeterSystem.evenLengthSubgroup`, `CoxeterSystem.mem_evenLengthSubgroup_iff`, `CoxeterSystem.index_evenLengthSubgroup`: the normal subgroup of even-length elements and its index `2` under `[Nonempty B]`.
- `CoxeterSystem.evenLengthConjAut`, `CoxeterSystem.evenLengthConjAct`, `CoxeterSystem.evenLengthSemidirectEquiv`: conjugation action by a chosen simple reflection and the explicit semidirect splitting `cs.evenLengthSubgroup ⋊ Multiplicative (ZMod 2) ≃* W`.
- `CoxeterSystem.closure_simple_mul_simple`, `CoxeterSystem.closure_simple_mul_range`: generation of `cs.evenLengthSubgroup` by pairwise products of simple reflections.

**Sources**: [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; Bourbaki 2002, *Lie Groups and Lie Algebras, Chapters 4–6*; [Davis 2025](https://doi.org/10.1007/978-3-031-91303-7), *The Geometry and Topology of Coxeter Groups*


### Hurwitz Groups, Riemann–Hurwitz Divisibility, and Klein's `PSL(2, 𝔽₇)` Realization

`PaperLib.GroupTheory.TriangleGroup.Hurwitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/TriangleGroup/Hurwitz.lean) · 48 public theorems · 11 definitions · 641 lines

Building on `PaperLib.GroupTheory.TriangleGroup.Abelianization`, this module develops the algebraic and combinatorial Riemann–Hurwitz theory of Hurwitz groups (finite nontrivial quotients of `TauCeti.TriangleGroup 2 3 7`), realizes Klein's Hurwitz subgroup on `Fin 8`, proves its explicit group isomorphism with `Matrix.ProjectiveSpecialLinearGroup (Fin 2) (ZMod 7)` of exact cardinality `168` and simplicity, and separates `Group.IsHurwitzGroup` from finite nontrivial perfect non-solvable groups via `alternatingGroup (Fin 5)`.

**Main declarations**

- `Group.IsHurwitzGroup`, `Group.isHurwitzGroup_iff`, `Group.isHurwitzGroup_iff_exists_generators`, `Group.IsHurwitzGroup.of_mulEquiv`, `MulEquiv.isHurwitzGroup_iff`: Hurwitz group mixin class, two-generator presentation characterization, and isomorphism invariance.
- `Group.IsHurwitzGroup.isPerfect`, `Group.IsHurwitzGroup.not_isMulCommutative`, `Group.IsHurwitzGroup.not_isSolvable`, `Group.orderOf_apply_x_of_surjective`, `Group.orderOf_apply_y_of_surjective`, `Group.orderOf_apply_z_of_surjective`: perfectness, non-commutativity, non-solvability, and exact generator image orders `(2, 3, 7)`.
- `Group.IsHurwitzGroup.exists_genus_natCard_eq`, `Group.IsHurwitzGroup.eighty_four_dvd_natCard`, `Group.IsHurwitzGroup.eighty_four_le_natCard`: Riemann–Hurwitz genus realization `|G| = 84 * (g - 1)` with `g ≥ 2` and `84`-divisibility.
- `TauCeti.TriangleGroup.kleinPermP`, `TauCeti.TriangleGroup.kleinPermR`, `TauCeti.TriangleGroup.kleinPermQ`, `TauCeti.TriangleGroup.kleinRep`, `TauCeti.TriangleGroup.kleinHurwitzSubgroup`, `TauCeti.TriangleGroup.instIsHurwitzGroupKleinHurwitzSubgroup`, `TauCeti.TriangleGroup.onePointSevenEquiv`, `TauCeti.TriangleGroup.psl2SevenToPerm`, `TauCeti.TriangleGroup.kleinHurwitzSubgroupEquivPSL2`, `TauCeti.TriangleGroup.natCard_kleinHurwitzSubgroup`, `TauCeti.TriangleGroup.isSimpleGroup_kleinHurwitzSubgroup`: Klein's projective Hurwitz subgroup inside `Equiv.Perm (Fin 8)`, its isomorphism with `PSL(2, 𝔽₇)` of cardinality `168`, and its simplicity.
- `TauCeti.TriangleGroup.not_isHurwitzGroup_alternatingGroup_fin_five`, `TauCeti.TriangleGroup.alternatingGroup_fin_five_perfect_not_hurwitz`: `alternatingGroup (Fin 5)` is finite, nontrivial, perfect, and non-solvable, yet not a Hurwitz group.

**Sources**: [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Magnus 1974](https://doi.org/10.1016/s0079-8169(08)x6139-2), *Noneuclidean Tesselations and Their Groups*; Gorenstein 2007, *Finite Groups*; [Hurwitz 1892](https://doi.org/10.1007/bf01443420), *Ueber algebraische Gebilde mit eindeutigen Transformationen in sich*; [Klein 1878](https://doi.org/10.1007/bf01677143), *Ueber die Transformation siebenter Ordnung der elliptischen Functionen*; [Conder 1990](https://doi.org/10.1090/s0273-0979-1990-15933-6), *Hurwitz groups: A brief survey*; [Wilson, Conway & Norton 1985](https://openalex.org/W12766527), *ATLAS of Finite Groups*


### Macbeath's Theorem, Arithmetic Classification, Trace-Square Invariants, and Hurwitz Realizations

`PaperLib.GroupTheory.TriangleGroup.Macbeath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/TriangleGroup/Macbeath.lean) · 80 public theorems · 14 definitions · 1,416 lines

Flags: 2 formalization caveats

Extending `PaperLib.GroupTheory.TriangleGroup.Hurwitz`, this module develops the finite simple-group index-factorial obstruction, Macbeath's arithmetic classification of Hurwitz prime powers (`q = 7`, primes `q ≡ ±1 (mod 7)`, and prime cubes `q = p ^ 3` with `p ≠ 7`, `p ≢ ±1 (mod 7)`), exact cardinalities of `PSL(2, F)` in every finite field characteristic, Riemann--Hurwitz genus formulas `psl2HurwitzGenus q = psl2Order q / 84 + 1`, the conjugation-invariant `traceSquare` map on `PSL(2, R)`, an algebraic unipotent prime-order criterion, and Macbeath's two flagship realizations beyond Klein's `PSL(2, 𝔽₇)`: `PSL(2, 𝔽₈)` (`|G| = 504`, genus `7`) and `PSL(2, 𝔽₂₉)` (`|G| = 12180`, genus `146`) together with all three pairwise non-conjugate Hurwitz surjections `Δ(2, 3, 7) →* PSL(2, 𝔽₂₉)`.

**Main declarations**

- `IsSimpleGroup.natCard_dvd_index_factorial_of_ne_top`: `Nat.card G ∣ (H.index)!` for `H ≠ ⊤`.
- `Matrix.SpecialLinearGroup.sq_eq_trace_smul_sub_one`, `Matrix.SpecialLinearGroup.sub_one_sq_eq_zero_of_trace_eq_two`, `Matrix.SpecialLinearGroup.coe_pow_of_trace_eq_two`, `Matrix.SpecialLinearGroup.pow_char_eq_one_of_trace_eq_two`, `Matrix.ProjectiveSpecialLinearGroup.mk_pow_char_eq_one_of_trace_eq_pos_or_neg_two`: 2×2 Cayley--Hamilton identity and unipotent prime-order criterion when `tr(M) = ±2`.
- `Matrix.ProjectiveSpecialLinearGroup.traceSquare`, `traceSquare_def`, `traceSquare_mk`, `traceSquare_inv`, `traceSquare_eq_of_isConj`, `traceSquare_cubic_of_pow_seven_eq_one`: well-defined, inversion/conjugation-invariant squared trace on `PSL(2, R)` and its universal seventh-root cubic `s ^ 3 - 5 * s ^ 2 + 6 * s - 1 = 0`.
- `Group.MacbeathCase`, `Group.MacbeathCase.Matches`, `Group.IsMacbeathPrime`, `Group.IsMacbeathPrimePower`, `Group.isMacbeathPrimePower_iff_exists_case`, `Group.psl2Order`, `Group.psl2HurwitzGenus`, `Group.dvd_84_psl2Order_of_isMacbeathPrimePower`, `Group.two_le_psl2HurwitzGenus_of_isMacbeathPrimePower`, `Group.mul_psl2HurwitzGenus_sub_one_eq_psl2Order`, `Group.satisfiesRiemannHurwitz_macbeath_psl2`.
- `TauCeti.TriangleGroup.natCard_psl2_of_char_two`, `natCard_psl2_of_two_ne_zero`, `natCard_psl2_eq_psl2Order`, `natCard_psl2_zmod_prime`, `natCard_psl2_gf8`, `natCard_psl2_zmod_thirteen`, `natCard_psl2_zmod_29`.
- `TauCeti.TriangleGroup.instIsHurwitzGroupPSL2GaloisFieldTwoThree`, `TauCeti.TriangleGroup.seventhRootTraceSquaresZMod29`, `TauCeti.TriangleGroup.traceSquare_mem_of_pow_seven_eq_one`, `psl2ZMod29P`, `psl2ZMod29Q`, `psl2ZMod29ClassRep`, `psl2ZMod29ClassRep_surjective`, `traceSquare_psl2ZMod29ClassRep_z`, `not_isConj_psl2ZMod29ClassRep_z`, `instIsHurwitzGroupPSL2ZMod29`.

**Sources**: Gorenstein 2007, *Finite Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Macbeath 1969](https://doi.org/10.1090/pspum/012/0262379), *Generators of the linear fractional groups*; [Conder 1990](https://doi.org/10.1090/s0273-0979-1990-15933-6), *Hurwitz groups: A brief survey*; [Conder 2010](https://doi.org/10.1515/gcc.2010.002), *An update on Hurwitz groups*; [Macbeath 1961](https://doi.org/10.1017/s2040618500034365), *On a Theorem of Hurwitz*


### Macbeath's Infinite Family of Projective Linear Hurwitz Groups

`PaperLib.GroupTheory.TriangleGroup.MacbeathFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/TriangleGroup/MacbeathFamily.lean) · 5 public theorems · 0 definitions · 1,074 lines

This module proves Macbeath's prime-family theorem: for every Macbeath prime `p` (`p.Prime ∧ (p % 7 = 1 ∨ p % 7 = 6)`), the projective special linear group `Matrix.ProjectiveSpecialLinearGroup (Fin 2) (ZMod p)` is a Hurwitz group. Combined with Dirichlet's theorem on primes in arithmetic progressions (`Nat.forall_exists_prime_gt_and_modEq`), this yields infinitely many Macbeath primes (in both residue classes `p ≡ 1 [MOD 7]` and `p ≡ 6 [MOD 7]`) and arbitrarily large finite simple Hurwitz groups `PSL(2, 𝔽_p)`.

**Main declarations**

- `Group.infinite_setOf_isMacbeathPrime`: the set `{p : ℕ | Group.IsMacbeathPrime p}` is infinite.
- `TauCeti.TriangleGroup.isHurwitzGroup_psl2_zmod_of_isMacbeathPrime`: for every Macbeath prime `p`, `PSL(2, ZMod p)` is a Hurwitz group.
- `TauCeti.TriangleGroup.exists_gt_isMacbeathPrime_isHurwitzGroup`: for every `N : ℕ`, there exists a Macbeath prime `p > N` such that `PSL(2, ZMod p)` is a Hurwitz group.
- `TauCeti.TriangleGroup.exists_gt_prime_modEq_one_isHurwitzGroup`: for every `N : ℕ`, there exists a prime `p > N` with `p ≡ 1 [MOD 7]` such that `PSL(2, ZMod p)` is a Hurwitz group.
- `TauCeti.TriangleGroup.exists_gt_prime_modEq_six_isHurwitzGroup`: for every `N : ℕ`, there exists a prime `p > N` with `p ≡ 6 [MOD 7]` such that `PSL(2, ZMod p)` is a Hurwitz group.

**Sources**: Gorenstein 2007, *Finite Groups*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Macbeath 1969](https://doi.org/10.1090/pspum/012/0262379), *Generators of the linear fractional groups*; [Macbeath 1961](https://doi.org/10.1017/s2040618500034365), *On a Theorem of Hurwitz*; [Conder 1990](https://doi.org/10.1090/s0273-0979-1990-15933-6), *Hurwitz groups: A brief survey*


### Symmetric Parameter Functoriality, Divisibility Quotients, Free Products, and Finiteness

`PaperLib.GroupTheory.TriangleGroup.Symmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/TriangleGroup/Symmetry.lean) · 72 public theorems · 16 definitions · 959 lines

This module develops the parameter symmetry, divisibility quotients, cuspidal free-product decomposition, and unconditional finiteness classification of oriented triangle groups $\Delta(a, b, c)$ across all parameter triples $(a, b, c) \in \mathbb{N}^3$, extending `TauCeti.GroupTheory.TriangleGroup`.

**Main declarations**

- `TauCeti.TriangleGroup.y_mul_x_mul_z`, `TauCeti.TriangleGroup.x_mul_z_mul_y`, `TauCeti.TriangleGroup.y_eq`, `TauCeti.TriangleGroup.x_eq`, `TauCeti.TriangleGroup.instFG`, `TauCeti.TriangleGroup.instIsFinitelyPresented`: cyclic product identities, generator inversion formulas, finite generation, and finite presentation of $\Delta(a, b, c)$.
- `TauCeti.TriangleGroup.gen`, `TauCeti.TriangleGroup.swapXY`, `TauCeti.TriangleGroup.swapYZ`, `TauCeti.TriangleGroup.swapXZ`, `TauCeti.TriangleGroup.permEquiv`: indexed generators on `Fin 3`, orientation-reversing involutive transposition isomorphisms, and the strict functorial signed `Equiv.Perm (Fin 3)` parameter action.
- `TauCeti.TriangleGroup.quotientHom`, `TauCeti.TriangleGroup.ker_quotientHom`, `TauCeti.TriangleGroup.quotientMulEquiv`: surjective divisibility quotient homomorphisms $\Delta(a, b, c) \twoheadrightarrow \Delta(a', b', c')$, exact normal-closure kernel identification, and the induced quotient group isomorphism.
- `TauCeti.TriangleGroup.equivCoprodZero`, `TauCeti.TriangleGroup.infinite_zero_right`, `TauCeti.TriangleGroup.finite_iff`: cuspidal free-product isomorphism $\Delta(a, b, 0) \simeq^* (\mathbb{Z}/a\mathbb{Z}) * (\mathbb{Z}/b\mathbb{Z})$, infiniteness at a zero parameter away from $1$, and the unconditional finiteness criterion across $\mathbb{N}^3$.
- `TauCeti.TriangleGroup.finite_one_five_zero`, `TauCeti.TriangleGroup.natCard_one_five_zero`, `TauCeti.TriangleGroup.infinite_one_zero_zero`, `TauCeti.TriangleGroup.equivOneZeroZero`, `TauCeti.TriangleGroup.infinite_three_two_zero`, `TauCeti.TriangleGroup.finite_five_two_three`, `TauCeti.TriangleGroup.equivIcosahedralFiveTwoThree`, `TauCeti.TriangleGroup.natCard_five_two_three`: cuspidal and unsorted sharpness witnesses.

**Sources**: [Magnus 1974](https://doi.org/10.1016/s0079-8169(08)x6139-2), *Noneuclidean Tesselations and Their Groups*; [Coxeter & Moser 1972](https://doi.org/10.1007/978-3-662-21946-1), *Generators and Relations for Discrete Groups*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Takeuchi 1977](https://doi.org/10.2969/jmsj/02910091), *Arithmetic triangle groups*


### Crystallographic Wallpaper Isomorphisms for Euclidean Triangle Groups

`PaperLib.GroupTheory.TriangleGroup.Wallpaper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/TriangleGroup/Wallpaper.lean) · 59 public theorems · 24 definitions · 981 lines

Planar integer-lattice rotations `R_3, R_4, R_6` on `ℤ × ℤ`, orientation-preserving wallpaper semidirect products `p3`, `p4`, and `p6`, and explicit group isomorphisms `Δ(3, 3, 3) ≃* W_3`, `Δ(2, 4, 4) ≃* W_4`, `Δ(2, 3, 6) ≃* W_6`, and `equivWallpaperOfEuclidean` for every Euclidean signature `IsEuclideanSignature a b c`.

**Main declarations**

- `TauCeti.TriangleGroup.liftZModAddAut`, `TauCeti.TriangleGroup.liftZModAddAut_apply`: lifting an additive automorphism `R : AddAut A` with `d • R = 0` to a `Multiplicative (ZMod d)` action on `Multiplicative A`.
- `TauCeti.TriangleGroup.latticeRot3`, `TauCeti.TriangleGroup.latticeRot4`, `TauCeti.TriangleGroup.latticeRot6`: planar integer-lattice rotation automorphisms on `ℤ × ℤ` of orders `3`, `4`, and `6`.
- `TauCeti.TriangleGroup.wallpaperAct3`, `TauCeti.TriangleGroup.wallpaperAct4`, `TauCeti.TriangleGroup.wallpaperAct6`, `TauCeti.TriangleGroup.WallpaperGroup3`, `TauCeti.TriangleGroup.WallpaperGroup4`, `TauCeti.TriangleGroup.WallpaperGroup6`: multiplicative rotation actions on `Multiplicative (ℤ × ℤ)` and orientation-preserving wallpaper groups `p3`, `p4`, and `p6`.
- `TauCeti.TriangleGroup.equivWallpaper3`, `TauCeti.TriangleGroup.equivWallpaper4`, `TauCeti.TriangleGroup.equivWallpaper6`, `TauCeti.TriangleGroup.latticeRotOfSignature`, `TauCeti.TriangleGroup.wallpaperActOfEuclidean`, `TauCeti.TriangleGroup.equivWallpaperOfEuclidean`: explicit semidirect product isomorphisms for `Δ(3, 3, 3)`, `Δ(2, 4, 4)`, `Δ(2, 3, 6)`, and any Euclidean signature `IsEuclideanSignature`.

**Sources**: [Coxeter & Moser 1972](https://doi.org/10.1007/978-3-662-21946-1), *Generators and Relations for Discrete Groups*; [Conway, Burgiel & Goodman-Strauss 2016](https://doi.org/10.1201/b21368), *The Symmetries of Things*; [Schattschneider 1978](https://doi.org/10.1080/00029890.1978.11994612), *The Plane Symmetry Groups: Their Recognition and Notation*


