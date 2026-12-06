# Central Simple

Area `PaperLib.Algebra.CentralSimple` of DeepMind's PaperLib: 16 modules, 535 public theorems, 135 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CyclicHahnStep` | 3 | Unconditional Cyclic Hahn-Series Division Algebra Step |
| `GeneralizedCyclic` | 62 | Inner Order, Generalized Cyclic Central Simple Algebras, and Prime-Degree Division Criteria |
| `GenericDivision` | 6 | Generic Cyclic and Hahn-Series Division Algebras of Prescribed Index and Period |
| `GenericSplittingIndex` | 6 | Schur Index Reduction over Generic Severi–Brauer Splitting Fields |
| `IndexReduction` | 11 | Schofield–Van den Bergh Index Reduction and Amitsur's Severi–Brauer Kernel Theorem |
| `Involution` | 52 | Orthogonal, Symplectic, and Unitary Involutions on Central Simple Algebras |
| `InvolutionIndex` | 59 | Involution Indexes, Adjoint Diagonal Hermitian Involutions, Twists, and Multiquaternion Algebras |
| `InvolutionTraceForm` | 13 | Involution Trace Form on Central Simple Algebras |
| `PrimePrimary` | 23 | Prime-Primary Arithmetic, Cyclic-Orbit Divisibility, Prime-to-`p` Splitting, and Ideal Dimensions |
| `ReducedCharpoly` | 74 | Reduced Characteristic Polynomial, Reduced Trace, and Reduced Norm |
| `ReducedNormPoly` | 14 | The Reduced Norm Polynomial of a Central Simple Algebra |
| `ReducedTrace` | 50 | Characteristic-Free Reduced Trace Duality, Commutators, and Reduced Whitehead Groups |
| `SeveriBrauer` | 69 | Reduced Dimension of Modules, Severi--Brauer Ideals, and Châtelet's Splitting Criterion |
| `SeveriBrauerSplitting` | 10 | Generic Splitting Field of a Central Simple Algebra via Severi–Brauer Function Fields |
| `SymbolSplitting` | 50 | Cyclic Symbol Algebras: Symmetries, Prime Dichotomy, and the Brauer--Kummer Bridge |
| `TwistedMvPolynomial` | 33 | Cocycle-Twisted Polynomial Automorphisms and Generic Function Fields |

### Unconditional Cyclic Hahn-Series Division Algebra Step

`PaperLib.Algebra.CentralSimple.CyclicHahnStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CentralSimple/CyclicHahnStep.lean) · 3 public theorems · 9 definitions · 1,446 lines

This module constructs the Merkurjev--Hahn cyclic division algebra step in arbitrary characteristic, together with the polynomial and fraction-field `NoZeroDivisors` transfer lemmas under tensor products (`\label{lem:csa-hahn-no-zero-divisors}`).

**Main declarations**

- `TauCeti.Algebra.noZeroDivisors_mvPolynomial_tensorProduct`, `TauCeti.Algebra.noZeroDivisors_fractionRing_tensorProduct`: polynomial and fraction-field `NoZeroDivisors` transfer under tensor products.
- `TauCeti.Algebra.exists_cyclicHahnDivisionRing_step`: unconditional cyclic Hahn-series division step over any base field `k : Type u` and any positive integer `m : ℕ`, producing a field extension `K / k` and a central division `K`-algebra `ε` of degree, Schur index, and period `m` that remains a division algebra after tensoring with any central division `k`-algebra `D` and satisfies `BrauerGroup.index (baseChange k K [D] * [ε] ^ e) = deg k D * (m / gcd m |e|)`.

**Literature-linked results**

- *theorem, close match* — Proves preservation of no-zero-divisors under tensoring with multivariate polynomial rings and their fraction fields, and establishes the cyclic Hahn-series division algebra step in arbitrary characteristic. (3 declarations; Tignol & Wadsworth 2015; Merkur'ev 1992; Harbater, Hartmann & Krashen 2009)

**Sources**: [Tignol & Wadsworth 2015](https://doi.org/10.1007/978-3-319-16360-4), *Value Functions on Simple Algebras, and Associated Graded Rings*; [Draxl 1983](https://doi.org/10.1017/cbo9780511661907), *Skew Fields*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Merkur'ev 1992](https://doi.org/10.1070/im1992v038n01abeh002195), *Simple algebras and quadratic forms*; [Harbater, Hartmann & Krashen 2009](https://doi.org/10.1007/s00222-009-0195-5), *Applications of patching to quadratic forms and central simple algebras*


### Inner Order, Generalized Cyclic Central Simple Algebras, and Prime-Degree Division Criteria

`PaperLib.Algebra.CentralSimple.GeneralizedCyclic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CentralSimple/GeneralizedCyclic.lean) · 62 public theorems · 16 definitions · 1,365 lines

This module develops inner automorphisms and inner order of ring automorphisms, generalized cyclic central simple algebras `S[t; σ] / (t^m - a)`, and the prime-degree division criterion (repaired Jacobson's theorem in the left-polynomial convention `t * s = σ(s) * t`):

1. **Inner ring automorphisms and inner order**: `RingEquiv.IsInner`, `RingEquiv.innerRingAut`, and `RingEquiv.innerOrder` (the order of `σ` in `RingAut S ⧸ innerRingAut S`).
2. **Skolem–Noether center order theorem**: `TauCeti.Algebra.centerRestrict`, `isInner_pow_iff_forall_center`, `innerOrder_eq_orderOf_center`, and the Artin fixed-field consequence `finrank_eq_innerOrder_of_fixed_center`.
3. **Generalized cyclic algebras**: `TauCeti.Algebra.GeneralizedCyclicAlgebra σ m a`, its universal property `lift`, free left `S`-basis `{1, t, ..., t^{m-1}}`, dimensions `m * finrank C S` over `C` and `m ^ 2 * finrank C S` over `F`, simplicity, centrality, and degree `m * deg C S`.
4. **Prime-degree division criterion**: `isDivision_generalizedCyclicAlgebra_iff_of_prime` showing that for prime `q` and a finite-dimensional central division `C`-algebra `A`, `(A, σ, a)` is a division ring iff `a` is not a Lam–Leroy skew `q`-th power `normPower σ.toAlgHom 0 b q`.
5. **Concrete witnesses**: complex conjugation on `ℂ` has inner order `2`, while `ℂ[t; conj] / (t^2 + 1)` is a division algebra over `ℝ` and `ℂ[t; conj] / (t^2 - 1)` is split.

**Public declarations** (extracted from source; the module docstring lists none)

`IsInner`, `isInner_iff`, `isInner_one`, `isInner_refl`, `IsInner.mul`, `IsInner.inv`, `IsInner.pow`, `IsInner.conj`, `isInner_toRingEquiv_iff_mem_innerAlgAut`, `isInner_iff_eq_one_of_comm`, `innerRingAut`, `mem_innerRingAut_iff`, `innerOrder`, `innerOrder_def`, `pow_innerOrder_isInner`, `innerOrder_dvd_of_isInner`, `innerOrder_eq_iff`, `innerOrder_eq_one_iff`, `innerOrder_eq_zero_iff`, `innerOrder_pos_iff`, `centerRestrict`, `algebraMap_centerRestrict`, `centerRestrict_eq_iff`, `centerRestrict_one`, `centerRestrict_mul`, `centerRestrictMonoidHom`, `centerRestrictMonoidHom_apply`, `algebraMap_centerRestrict_pow`, `centerRestrict_eq_one_of_isInner`, `isInner_iff_forall_center`, `isInner_pow_iff_forall_center`, `innerOrder_eq_orderOf_center`, `finrank_eq_innerOrder_of_fixed_center`, `GeneralizedCyclicAlgebra`, `mk`, `mk_def`, `mk_surjective`, `mk_eq_zero_iff`, `mk_rel`, `inc` …

**Literature-linked results**

- *theorem, close match* — Proves Skolem-Noether characterization of inner order via center restriction, skew commutation t*s = sigma(s)*t, rank, simplicity, and degree of generalized cyclic central simple algebras. (8 declarations; Ore 1933; Jacobson 1996; Cohn 1995)

**Sources**: [Jacobson 1996](https://doi.org/10.1007/978-3-642-02429-0), *Finite-Dimensional Division Algebras over Fields*; [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields: Theory of General Division Rings*; [Pierce 1982](https://doi.org/10.1007/978-1-4757-0163-0), *Associative Algebras*; [Ore 1933](https://doi.org/10.2307/1968173), *Theory of Non-Commutative Polynomials*


### Generic Cyclic and Hahn-Series Division Algebras of Prescribed Index and Period

`PaperLib.Algebra.CentralSimple.GenericDivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CentralSimple/GenericDivision.lean) · 6 public theorems · 1 definitions · 411 lines

Building on the unconditional Merkurjev--Hahn cyclic division algebra step in `PaperLib.Algebra.CentralSimple.CyclicHahnStep`, this module proves the independent tuple index-sum theorem (`\label{thm:csa-existence-of-disjoint-algebras}`), the prescribed-index/period division algebra existence theorem with universal tensor-division stability (`\label{thm:csa-existence-of-division}`), the unitary diagonal Hermitian involution-index anisotropy bridge (`\label{prop:csa-unitary-hermitian-anisotropic}`), and active `[Nontrivial]` witnesses.

**Main declarations**

- `TauCeti.Algebra.exists_centralDivisionRing_tuple_index_sum`: finite tuple of central division algebras realizing `BrauerGroup.index (∏ i, [A i] ^ e i) = ∏ i, n i / gcd (n i) |e i|`.
- `TauCeti.Algebra.exists_centralDivisionRing_index_exp_tensor_divisionRing`: central division algebra of prescribed index `n` and period `d` remaining a division algebra after tensoring with any central division `k`-algebra.
- `TauCeti.Algebra.involutionIndex_matrix_hermitianDiag_eq_zero_of_isUnitaryInvolution`, `TauCeti.Algebra.involutionIndex_matrix_hermitianDiag_eq_zero_of_hermitianForm`: unitary diagonal Hermitian involution-index anisotropy bridge.
- `TauCeti.Algebra.exists_centralDivisionRing_index_four_orderOf_two_rat`, `TauCeti.BrauerGroup.index_eq_one_of_orderOf_eq_one`: active `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, close match* — Proves existence of independent tuples and generic central division algebras of prescribed index and exponent stable under tensoring, anisotropy of diagonal unitary Hermitian involutions, and an index-4 period-2 witness. (6 declarations; Tignol & Wadsworth 2015; Merkur'ev 1992; Knus, Merkurjev, Rost & Tignol 1998)

**Sources**: [Tignol & Wadsworth 2015](https://doi.org/10.1007/978-3-319-16360-4), *Value Functions on Simple Algebras, and Associated Graded Rings*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Merkur'ev 1992](https://doi.org/10.1070/im1992v038n01abeh002195), *Simple algebras and quadratic forms*


### Schur Index Reduction over Generic Severi–Brauer Splitting Fields

`PaperLib.Algebra.CentralSimple.GenericSplittingIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CentralSimple/GenericSplittingIndex.lean) · 6 public theorems · 6 definitions · 1,032 lines

This module proves the core divisibility half of the Schofield–Van den Bergh index reduction formula over the Galois-invariant Severi–Brauer function field `L = TwistedMvPolynomial.invariantField (SeveriBrauerSplitting.normalizedSplittingConjugator φ)` constructed in `PaperLib.Algebra.CentralSimple.SeveriBrauerSplitting`:

- For any central simple `K`-algebra `B` of degree `n ≥ 2` split by a finite Galois extension `E / K` (`φ : E ⊗[K] B ≃ₐ[E] Matrix (Fin n) (Fin n) E`), any central simple `K`-algebra `A`, and any `m : ℕ`, a natural graded `E`-subspace `N_m ⊆ Frac(E[X_0, ..., X_{n-1}])^r` carries a commuting module action of `A ⊗[K] CrossedProduct (c ^ (-m : ℤ))`, yielding the divisibility `deg K A * index (a * b ^ (-m : ℤ)) ∣ Module.finrank E N_m`.
- Comparing `N_m` with the `(m + d)`-th graded piece of an equi-homogeneous graded `S`-submodule `N' ≤ (Fin r → E[X_0, ..., X_{n-1}])` whose filtration ideals contain a nonzero homogeneous denominator `Q`, iterated `(n - 1)`-st forward differences (`PaperLib.RingTheory.GradedAlgebra.HilbertFiniteDifference`) extract the Schofield–Van den Bergh divisibility `d_div ∣ index (baseChange K L a)` whenever `d_div ∣ index (a * b ^ i)` for all `i : ℤ`.

**Main declarations**

- `GenericSplittingIndex.crossedProductClass_pow`, `GenericSplittingIndex.crossedProductClass_zpow`: multiplicative compatibility of `BrauerGroup.crossedProductClass` with integer powers of 2-cocycles.
- `GenericSplittingIndex.dvd_index_baseChange_invariantField`: Schofield–Van den Bergh gcd lower bound over `invariantField (normalizedSplittingConjugator φ)` for `2 ≤ n`.
- `GenericSplittingIndex.index_baseChange_invariantField_dvd`: universal divisibility `index (baseChange K L a) ∣ index (a * b ^ i)` over any splitting field `invariantField`.
- `GenericSplittingIndex.index_reduction_invariantField`: full Schofield–Van den Bergh index reduction formula over `invariantField (normalizedSplittingConjugator φ)`.
- `GenericSplittingIndex.index_reduction_real_quaternion_invariantField`: concrete non-vacuous real-quaternion (`ℝ`, `ℍ[ℝ]`, `ℂ`, `n = 2`) witness.

**Literature-linked results**

- *theorem, close match* — Proves both divisibility halves and equality of the Schofield-Van den Bergh index reduction formula ind(A tensor L) = gcd_i ind(A tensor B^{tensor i}) over the Severi-Brauer invariant function field L. (6 declarations; Schofield & Van den Bergh 1992; Merkur'ev 1992; Blanchet 1991)

**Sources**: [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Gille & Szamuely 2017](https://doi.org/10.1017/9781316661277), *Central Simple Algebras and Galois Cohomology*; [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Schofield & Van den Bergh 1992](https://doi.org/10.1090/s0002-9947-1992-1061778-x), *The index of a Brauer class on a Brauer-Severi variety*; [Merkur'ev 1992](https://doi.org/10.1070/im1992v038n01abeh002195), *Simple algebras and quadratic forms*; [Blanchet 1991](https://doi.org/10.1080/00927879108824131), *Function fields of generalized Brauer-Severi varieties*


### Schofield–Van den Bergh Index Reduction and Amitsur's Severi–Brauer Kernel Theorem

`PaperLib.Algebra.CentralSimple.IndexReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CentralSimple/IndexReduction.lean) · 11 public theorems · 0 definitions · 528 lines

This module proves unconditionally (under standard Lean axioms) the Schofield–Van den Bergh / Merkurjev / Blanchet index reduction formula over the Galois-invariant Severi–Brauer function field `K(SB(b))` of a Brauer class `b : BrauerGroup K`, together with its multi-class, submodule, Amitsur kernel, base-case, and sharpness consequences:

1. **Schofield–Van den Bergh index reduction**: `TauCeti.BrauerGroup.schofieldVanDenBergh_index_reduction` shows that for an arbitrary field `K` and Brauer class `b : BrauerGroup K`, there exists a field extension `L / K` (realized by the invariant function field of a Severi–Brauer variety representing `b` when `b ≠ 1`, and by `K` when `b = 1`) splitting `b` such that for every `a : BrauerGroup K`, `index (baseChange K L a)` equals `gcd_{i ∈ ℤ} index (a * b ^ i)`.
2. **Multi-class, submodule, and Amitsur kernel consequences**:
- `schofieldVanDenBergh_tuple_index_reduction`: iterated Severi–Brauer index reduction for any finite tuple `b : Fin m → BrauerGroup K`.
- `schofieldVanDenBergh_submodule_index_reduction`: index reduction over a base tower `k → K₁` for any `ℤ`-submodule `M : Submodule ℤ (Fin r → ℤ)` (using Noetherianity of `Fin r → ℤ`), splitting every monomial `∏ s, x s ^ m s` with `m ∈ M` and preserving common divisors of `index (a * ∏ s, x s ^ m s)`.
- `amitsur_ker_baseChange_severiBrauer`, `exists_baseChange_eq_one_iff_mem_zpowers`, and `exists_baseChange_eq_one_and_ne_one_of_notMem_zpowers`: Amitsur's generic-splitting kernel theorem `(baseChange K L).ker = Subgroup.zpowers b`, proved from Schofield–Van den Bergh index reduction and primary decomposition (`primaryProj`, `brauerGroupEquivDirectSumPrimary`).
3. **Base cases and sharpness witnesses**:
- `schofieldVanDenBergh_index_reduction_one`: explicit `b = 1` case via `L = K`.
- `schofieldVanDenBergh_index_reduction_eval_one`: explicit `a = 1` evaluation for any splitting extension of `b`.
- `schofieldVanDenBergh_index_reduction_of_isAlgClosed`: explicit case over any algebraically closed field `K`.
- `schofieldVanDenBergh_index_reduction_real_quaternion` and `not_index_reduction_real_quaternion_self`: nontrivial witness over `ℝ` using Hamilton's quaternion class `[ℍ]`, plus sharpness counterexamples showing that splitting `b` and testing nonzero exponents `i ≠ 0` are both indispensable.

**Main declarations**

- `TauCeti.BrauerGroup.schofieldVanDenBergh_index_reduction`
- `TauCeti.BrauerGroup.schofieldVanDenBergh_tuple_index_reduction`
- `TauCeti.BrauerGroup.schofieldVanDenBergh_submodule_index_reduction`
- `TauCeti.BrauerGroup.amitsur_ker_baseChange_severiBrauer`
- `TauCeti.BrauerGroup.exists_baseChange_eq_one_iff_mem_zpowers`
- `TauCeti.BrauerGroup.exists_baseChange_eq_one_and_ne_one_of_notMem_zpowers`
- `TauCeti.BrauerGroup.schofieldVanDenBergh_index_reduction_one`
- `TauCeti.BrauerGroup.schofieldVanDenBergh_index_reduction_eval_one`
- `TauCeti.BrauerGroup.schofieldVanDenBergh_index_reduction_of_isAlgClosed`
- `TauCeti.BrauerGroup.schofieldVanDenBergh_index_reduction_real_quaternion`
- `TauCeti.BrauerGroup.not_index_reduction_real_quaternion_self`

**Literature-linked results**

- *theorem, close match* — Proves single-class, multi-class tuple, and subgroup forms of the Schofield-Van den Bergh index reduction formula over Severi-Brauer function fields, together with real quaternion witnesses. (5 declarations; Schofield & Van den Bergh 1992; Merkur'ev 1992; Blanchet 1991)
- *theorem, exact match* — Proves Amitsur's theorem that the kernel of Br(K) -> Br(K(SB(b))) is precisely the cyclic subgroup generated by b. (3 declarations; Amitsur 1955; Gille & Szamuely 2006; Blanchet 1991)

**Sources**: [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Gille & Szamuely 2017](https://doi.org/10.1017/9781316661277), *Central Simple Algebras and Galois Cohomology*; [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Schofield & Van den Bergh 1992](https://doi.org/10.1090/s0002-9947-1992-1061778-x), *The index of a Brauer class on a Brauer-Severi variety*; [Merkur'ev 1992](https://doi.org/10.1070/im1992v038n01abeh002195), *Simple algebras and quadratic forms*; [Blanchet 1991](https://doi.org/10.1080/00927879108824131), *Function fields of generalized Brauer-Severi varieties*; [Amitsur 1955](https://doi.org/10.2307/2007098), *Generic Splitting Fields of Central Simple Algebras*


### Orthogonal, Symplectic, and Unitary Involutions on Central Simple Algebras

`PaperLib.Algebra.CentralSimple.Involution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CentralSimple/Involution.lean) · 52 public theorems · 17 definitions · 1,179 lines

Symmetrized dimensions, Skolem--Noether matrix adjoint classification, scalar-extension and tensor-product parity laws, degree-parity obstructions, matrix and quaternion witnesses, and characteristic-free unitary Galois descent.

**Main declarations**

- `PaperLib.Matrix.finrank_selfAdjoint`, `PaperLib.Matrix.finrank_skewAdjoint`, `PaperLib.Matrix.exists_unit_transpose_eq_of_starModule`, `PaperLib.Matrix.transpose_eq_iff_finrank_selfAdjoint`, `PaperLib.Matrix.transpose_eq_neg_iff_finrank_selfAdjoint`: matrix symmetrized dimensions and Skolem--Noether classification of first-kind matrix involutions.
- `PaperLib.Algebra.IsOrthogonalInvolution`, `PaperLib.Algebra.IsSymplecticInvolution`, `PaperLib.Algebra.IsUnitaryInvolution`: orthogonal, symplectic, and unitary involutions.
- `PaperLib.Algebra.isOrthogonalInvolution_or_isSymplecticInvolution`, `PaperLib.Algebra.not_isOrthogonalInvolution_and_isSymplecticInvolution`, `PaperLib.Algebra.isOrthogonalInvolution_baseChange_iff`, `PaperLib.Algebra.isSymplecticInvolution_baseChange_iff`, `PaperLib.Algebra.even_deg_of_isSymplecticInvolution`, `PaperLib.Algebra.deg_eq_one_of_divisionRing_of_odd_deg`: dichotomy, scalar extension, even-degree obstruction, and odd-degree division rigidity.
- `PaperLib.Algebra.selfAdjointTensorEquiv`, `PaperLib.Algebra.isOrthogonalInvolution_tensorProduct_iff`, `PaperLib.Algebra.isSymplecticInvolution_tensorProduct_iff`: tensor-product parity laws.
- `PaperLib.Algebra.isOrthogonalInvolution_matrix`, `PaperLib.Matrix.symplecticStarRing`, `PaperLib.Algebra.isSymplecticInvolution_matrix_symplectic`, `PaperLib.Algebra.isSymplecticInvolution_quaternionAlgebra`, `PaperLib.Algebra.unitarySelfAdjointEquiv`, `PaperLib.Algebra.finrank_selfAdjoint_eq_deg_sq_of_isUnitaryInvolution`, `PaperLib.Algebra.finrank_real_selfAdjoint_complex_matrix`: matrix/quaternion witnesses and characteristic-free unitary Galois descent.

**Literature-linked results**

- *theorem, close match* — Proves Skolem-Noether matrix adjoint classification, dichotomy of orthogonal and symplectic involutions via symmetric/skew dimensions, odd-degree orthogonality, tensor-product dimension laws, and unitary dimension d^2. (9 declarations; Knus, Merkurjev, Rost & Tignol 1998; Scharlau 1985; Haile, Knus, Rost & Tignol 1996)

**Sources**: [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; [Haile, Knus, Rost & Tignol 1996](https://doi.org/10.1007/bf02937309), *Algebras of odd degree with involution, trace forms and dihedral extensions*


### Involution Indexes, Adjoint Diagonal Hermitian Involutions, Twists, and Multiquaternion Algebras

`PaperLib.Algebra.CentralSimple.InvolutionIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CentralSimple/InvolutionIndex.lean) · 59 public theorems · 20 definitions · 1,497 lines

Reusable theory for central simple algebras with involution:

1. `star`-isotropic right ideals, involution index, and `p`-index (`IsStarIsotropicRightIdeal`, `involutionIndex`, `involutionPIndex`), bound `2 * reducedDim K Aᵐᵒᵖ I ≤ deg K A`, `p`-closed collapse, and `p`-primary divisibility.
2. Adjoint diagonal Hermitian involutions on `Matrix (Fin k) (Fin k) D` (`PaperLib.Matrix.hermitianDiagStar`), preservation of orthogonal/symplectic/unitary kinds, and the anisotropy bridge.
3. Twisted involutions `τ^(u)(x) = u⁻¹ * star x * u` (`twistedStar`), Petersson's inner-conjugation `⋆`-isomorphism (`twistedStarConjStarAlgEquiv`), and skew-unit parity flips.
4. Unconditional Hahn-series multiquaternion division algebras of every `2`-power degree `2 ^ s` in characteristic `0` with orthogonal, symplectic (`1 ≤ s`), and unitary involutions.

**Main declarations**

- `PaperLib.Algebra.IsStarIsotropicRightIdeal`, `PaperLib.Algebra.involutionIndex`, `PaperLib.Algebra.involutionPIndex`, `PaperLib.Algebra.two_mul_reducedDim_le_deg_of_isStarIsotropicRightIdeal`, `PaperLib.Algebra.involutionPIndex_eq_involutionIndex_of_isPClosed`, `PaperLib.Algebra.pow_padicValNat_index_dvd_of_mem_involutionPIndex`
- `PaperLib.Matrix.hermitianDiagStar`, `PaperLib.Matrix.hermitianDiagStarRing`, `PaperLib.Algebra.involutionIndex_matrix_hermitianDiag_eq_zero_of_anisotropic`, `PaperLib.Algebra.isOrthogonalInvolution_matrix_hermitianDiag_iff`, `PaperLib.Algebra.isSymplecticInvolution_matrix_hermitianDiag_iff`
- `PaperLib.Algebra.twistedStar`, `PaperLib.Algebra.twistedStarRing`, `PaperLib.Algebra.twistedStarConjStarAlgEquiv`, `PaperLib.Algebra.isOrthogonalInvolution_twistedStar_of_skew`, `PaperLib.Algebra.isSymplecticInvolution_twistedStar_of_skew`
- `PaperLib.Algebra.exists_divisionRing_deg_two_mul_of_divisionRing`, `PaperLib.Algebra.exists_divisionRing_deg_two_pow_orthogonal`, `PaperLib.Algebra.exists_divisionRing_deg_two_pow_symplectic`, `PaperLib.Algebra.exists_divisionRing_deg_two_pow_unitary`, `PaperLib.Algebra.exists_divisionRing_deg_two_pow`

**Literature-linked results**

- *theorem, close match* — Proves the half-degree reduced-dimension bound on isotropic right ideals, triviality of the index for division algebras, type change under symmetric/skew twists, and existence of 2^n-degree symplectic division algebras. (8 declarations; Knus, Merkurjev, Rost & Tignol 1998; Scharlau 1985; Harbater, Hartmann & Krashen 2009)

**Sources**: [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Tignol & Wadsworth 2015](https://doi.org/10.1007/978-3-319-16360-4), *Value Functions on Simple Algebras, and Associated Graded Rings*; [Harbater, Hartmann & Krashen 2009](https://doi.org/10.1007/s00222-009-0195-5), *Applications of patching to quadratic forms and central simple algebras*


### Involution Trace Form on Central Simple Algebras

`PaperLib.Algebra.CentralSimple.InvolutionTraceForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CentralSimple/InvolutionTraceForm.lean) · 13 public theorems · 2 definitions · 201 lines

This file defines the involution trace bilinear form $T_\sigma(x, y) = \mathrm{Trd}_A(\sigma(x) y)$ and the twisted involution trace form $T_{\sigma, a}(x, y) = \mathrm{Trd}_A(\sigma(x) a y)$ on a finite-dimensional central simple $K$-algebra with involution of the first kind $(A, \sigma)$, following Knus–Merkurjev–Rost–Tignol (*The Book of Involutions*, §11) and Garrel (*Invariants cohomologiques de groupes algébriques et d'algèbres à involution*, Ch. 2).

**Main definitions**

- `TauCeti.Algebra.reducedTrace_star`: invariance of the reduced trace under a $K$-linear involution of the first kind.
- `TauCeti.Algebra.involutionTraceBilin`: the involution trace bilinear form $T_\sigma(x, y) = \mathrm{Trd}_A(\sigma(x) y)$.
- `TauCeti.Algebra.twistedInvolutionTraceBilin`: the twisted involution trace bilinear form $T_{\sigma, a}(x, y) = \mathrm{Trd}_A(\sigma(x) a y)$.
- `TauCeti.Algebra.isSymm_involutionTraceBilin` and `TauCeti.Algebra.nondegenerate_involutionTraceBilin`: symmetry and nondegeneracy of $T_\sigma$.

**Literature-linked results**

- *theorem, close match* — Proves invariance of reduced trace under involutions of the first kind, symmetry and nondegeneracy of T_sigma, symmetry of twisted trace forms for symmetric twists, and real quaternion witnesses. (7 declarations; Knus, Merkurjev, Rost & Tignol 1998; Haile, Knus, Rost & Tignol 1996; Scharlau 1985)

**Sources**: [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Haile, Knus, Rost & Tignol 1996](https://doi.org/10.1007/bf02937309), *Algebras of odd degree with involution, trace forms and dihedral extensions*


### Prime-Primary Arithmetic, Cyclic-Orbit Divisibility, Prime-to-`p` Splitting, and Ideal Dimensions

`PaperLib.Algebra.CentralSimple.PrimePrimary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CentralSimple/PrimePrimary.lean) · 23 public theorems · 3 definitions · 676 lines

This module develops four reusable arithmetic, combinatorial, and structural tools for central simple algebras and prime-primary reduction:

1. **`p`-adic valuation of prime-power binomial coefficients** (`PaperLib.Nat.choose_prime_pow_pos`, `PaperLib.Nat.factorization_choose_prime_pow_prime_pow`, `PaperLib.Nat.pow_dvd_choose_prime_pow_iff`): for every prime `p` and `m ≤ n`, `Nat.choose (p ^ n) (p ^ m)` is positive and has exact `p`-adic valuation `n - m`.
2. **Cyclic `ℤ / p`-orbit divisibility on `p`-tuples** (`PaperLib.Algebra.cyclicShift`, `PaperLib.Algebra.cyclicShift_eq_self_iff_const`, `PaperLib.Algebra.const_and_sum_eq_prime_pow_iff`, `PaperLib.Algebra.exists_const_of_sum_eq_prime_pow`, `PaperLib.Algebra.prime_dvd_sum_of_cyclicShift_invariant`): cyclic shift on `Fin p → α`, fixed-point characterization as constant tuples, unique constant `p`-tuple summing to `p ^ m`, and divisibility by `p` of cyclic-shift-invariant sums over shift-stable sets free of constant tuples.
3. **Prime-to-`p` splitting to the `p`-primary division component** (`PaperLib.Algebra.index_baseChange_eq_of_coprime`, `PaperLib.BrauerGroup.exists_primeToP_baseChange_eq_primaryProj`, `PaperLib.Algebra.exists_primeToP_splitting_primaryProj`, `PaperLib.Algebra.exists_primaryProj_divisionRing_and_primeToP_splitting`): for any finite-dimensional central simple `K`-algebra `A` and prime `p`, there exists a finite separable extension `L / K` of degree coprime to `p` over which `[A]_L = [D]_L` in `BrauerGroup L` for a central division `K`-algebra `D` representing `primaryProj K p hp [A]` of degree `p ^ (index K A).factorization p`, preserving the `p`-primary Schur index.
4. **Existence criterion for left and right ideals and flags of prescribed reduced dimensions** (`PaperLib.Algebra.exists_ideal_reducedDim_iff`, `PaperLib.Algebra.exists_rightIdeal_reducedDim_iff`, `PaperLib.Algebra.exists_rightIdeal_flag_iff`, `PaperLib.Algebra.exists_rightIdeal_flag_endpoints`): a finite-dimensional central simple `K`-algebra `A` contains a left ideal (equivalently, a right ideal) of reduced dimension `k` if and only if `index K A ∣ k` and `k ≤ deg K A`, and admits a flag of right ideals with weakly increasing reduced dimensions `dims` in `[0, deg K A]` if and only if `index K A` divides every entry of `dims`.

**Main declarations**

- `PaperLib.Nat.choose_prime_pow_pos`, `PaperLib.Nat.factorization_choose_prime_pow_prime_pow`, `PaperLib.Nat.pow_dvd_choose_prime_pow_iff`, `PaperLib.Nat.factorization_choose_eight_two`
- `PaperLib.Algebra.cyclicShift`, `PaperLib.Algebra.cyclicShift_eq_self_iff_const`, `PaperLib.Algebra.const_and_sum_eq_prime_pow_iff`, `PaperLib.Algebra.exists_const_of_sum_eq_prime_pow`, `PaperLib.Algebra.prime_dvd_sum_of_cyclicShift_invariant`
- `PaperLib.Algebra.index_baseChange_eq_of_coprime`, `PaperLib.BrauerGroup.exists_primeToP_baseChange_eq_primaryProj`, `PaperLib.Algebra.exists_primeToP_splitting_primaryProj`, `PaperLib.Algebra.exists_primaryProj_divisionRing_and_primeToP_splitting`
- `PaperLib.Algebra.reducedDim_rightIdealOrderIso`, `PaperLib.Algebra.exists_ideal_reducedDim_iff`, `PaperLib.Algebra.exists_rightIdeal_reducedDim_iff`, `PaperLib.Algebra.exists_rightIdeal_flag_iff`, `PaperLib.Algebra.exists_rightIdeal_flag_endpoints`, `PaperLib.Algebra.exists_rightIdeal_reducedDim_real_quaternion`, `PaperLib.Algebra.exists_rightIdeal_reducedDim_matrix_fin_two_rat`

**Literature-linked results**

- *theorem, close match* — Proves exact p-adic valuation n - m of choose(p^n, p^m), cyclic-orbit p-divisibility, existence of prime-to-p extensions isolating p-primary components, and existence criteria for right ideals and flags of prescribed reduced dimension. (8 declarations; Pierce 1982; Gille & Szamuely 2006; Draxl 1983)

**Sources**: [Pierce 1982](https://doi.org/10.1007/978-1-4757-0163-0), *Associative Algebras*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Draxl 1983](https://doi.org/10.1017/cbo9780511661907), *Skew Fields*


### Reduced Characteristic Polynomial, Reduced Trace, and Reduced Norm

`PaperLib.Algebra.CentralSimple.ReducedCharpoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CentralSimple/ReducedCharpoly.lean) · 74 public theorems · 6 definitions · 933 lines

For a finite-dimensional central simple `K`-algebra `A` of degree `d = TauCeti.Algebra.deg K A ≥ 1`, splitting `A` over `SeparableClosure K` and applying Skolem–Noether + Galois descent produces the canonical reduced characteristic polynomial, reduced trace, and reduced norm over `K`, agreeing with every splitting over every field extension `F / K`.

**Main declarations**

- `Matrix.charpoly_algEquiv`, `Matrix.charpoly_one_kronecker`: automorphism and Kronecker invariance of matrix invariants.
- `TauCeti.Algebra.reducedCharpoly`, `TauCeti.Algebra.reducedTrace`, `TauCeti.Algebra.reducedNorm`, `TauCeti.Algebra.reducedNormUnits`: reduced invariants and universal splitting characterizations.
- `TauCeti.Algebra.aeval_self_reducedCharpoly`, `TauCeti.Algebra.isUnit_iff_reducedNorm_ne_zero`, `TauCeti.Algebra.charpoly_mulLeft_eq_reducedCharpoly_pow_deg`, `TauCeti.Algebra.finrank_dvd_deg_of_algHom`, `TauCeti.Algebra.reducedCharpoly_algHom_subfield`: Cayley–Hamilton, invertibility, regular representation, and subfield restriction.

**Literature-linked results**

- *theorem, close match* — Proves splitting invariance of reducedCharpoly, exact degree d, coefficient relation to reducedTrace, regular trace/determinant identities Tr = d * Trd and N = Nrd^d, maximal-subfield agreement, and shared roots with the minimal polynomial. (9 declarations; Reiner 2003; Gille & Szamuely 2006; Draxl 1983)

**Sources**: [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Draxl 1983](https://doi.org/10.1017/cbo9780511661907), *Skew Fields*; [Pierce 1982](https://doi.org/10.1007/978-1-4757-0163-0), *Associative Algebras*


### The Reduced Norm Polynomial of a Central Simple Algebra

`PaperLib.Algebra.CentralSimple.ReducedNormPoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CentralSimple/ReducedNormPoly.lean) · 14 public theorems · 3 definitions · 493 lines

For a finite-dimensional central simple `K`-algebra `A` of degree `d = TauCeti.Algebra.deg K A ≥ 1` and any finite `K`-basis `b : Module.Basis ι K A`, splitting `A` over `SeparableClosure K` and applying Skolem–Noether conjugation invariance + Galois descent produces a canonical homogeneous polynomial `Algebra.reducedNormPoly K b : MvPolynomial ι K` of degree `d`. Under any splitting `Ψ : F ⊗[K] A ≃ₐ[F] Matrix (Fin n) (Fin n) F` over any field extension `F / K`, its base change to `MvPolynomial ι F` equals the determinant of the generic matrix `∑ i : ι, MvPolynomial.X i • (Ψ (1 ⊗ₜ b i)).map MvPolynomial.C`.

**Main declarations**

- `Algebra.reducedNormPoly`: the reduced norm polynomial in `MvPolynomial ι K` attached to a finite `K`-basis `b : Module.Basis ι K A` of a central simple `K`-algebra `A`.
- `Algebra.map_reducedNormPoly_eq_det`, `Algebra.reducedNormPoly_eq_of_map_eq_det`: universal splitting characterization and uniqueness via any splitting `Ψ` over any field extension `F / K`.
- `Algebra.isHomogeneous_reducedNormPoly`, `Algebra.reducedNormPoly_ne_zero`, `Algebra.reducedNormPoly_map_algEquiv`: homogeneity of degree `deg K A`, nonvanishing, and invariance under `K`-algebra isomorphisms.
- `Algebra.eval_reducedNormPoly`, `Algebra.eval_reducedNormPoly_sum`, `Algebra.aeval_reducedNormPoly_smul`, `Algebra.aeval_reducedNormPoly_one`, `Algebra.aeval_reducedNormPoly_mul_one`, `Algebra.aeval_reducedNormPoly_mem_ideal`: evaluation at `K`-points and `S`-points of commutative `K`-algebras, scaling law, unit normalization, and ideal preservation.
- `Algebra.reducedNormPoly_self`, `Algebra.reducedNormPoly_matrix_fin_two_rat`, `Algebra.reducedNormPoly_quaternion_real`: concrete witnesses on `K`, `Matrix (Fin 2) (Fin 2) ℚ`, and Hamilton's real quaternions `ℍ[ℝ]`.

**Literature-linked results**

- *theorem, close match* — Proves determinant agreement under arbitrary field splittings, homogeneity of degree d, evaluation at elements recovering reducedNorm, equivariance under algebra isomorphisms, and the real quaternion norm form. (8 declarations; Gille & Szamuely 2006; Knus, Merkurjev, Rost & Tignol 1998; Reiner 2003)

**Sources**: [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*; [Draxl 1983](https://doi.org/10.1017/cbo9780511661907), *Skew Fields*


### Characteristic-Free Reduced Trace Duality, Commutators, and Reduced Whitehead Groups

`PaperLib.Algebra.CentralSimple.ReducedTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CentralSimple/ReducedTrace.lean) · 50 public theorems · 16 definitions · 940 lines

For a finite-dimensional central simple `K`-algebra `A` of degree `d = TauCeti.Algebra.deg K A ≥ 1`, this module establishes:

1. The reduced trace bilinear form `reducedTraceForm K A`, the reduced norm-one subgroup `reducedNormOneSubgroup K A = SL₁(K, A)`, and the commutative reduced Whitehead group `ReducedWhiteheadGroup K A = SK₁(K, A) = SL₁(K, A) ⧸ [Aˣ, Aˣ]`.
2. Unconditional symmetric Frobenius duality of `reducedTrace K A` in arbitrary characteristic (contrasted with `Algebra.regularTraceForm K A = d • reducedTraceForm K A`), together with the exact commutator-kernel identity `TauCeti.commutatorSubmodule K A = ker (reducedTrace K A)` and canonical `K`-linear cyclic-quotient equivalence `TauCeti.cyclicQuotient K A ≃ₗ[K] K`.
3. Isomorphism and scalar-extension functoriality of `SL₁` and `SK₁`, vanishing of `SK₁(K, A)` for split algebras whenever `deg K A ≠ 2` or `|K| > 2`, the sharp `SK₁(𝔽₂, M₂(𝔽₂)) ≃* ℤˣ` obstruction, and Hilbert-90 commutator generation on degree-`2` central division algebras.

**Main declarations**

- `PaperLib.Algebra.reducedTraceForm`, `PaperLib.Algebra.reducedNormOneSubgroup`, `PaperLib.Algebra.ReducedWhiteheadGroup`, `PaperLib.Algebra.reducedWhiteheadMk`: reduced trace bilinear form, norm-one subgroup `SL₁(K, A)`, and reduced Whitehead group `SK₁`.
- `PaperLib.Algebra.isSymmetricFrobeniusFunctional_reducedTrace`, `PaperLib.Algebra.nondegenerate_reducedTraceForm`, `PaperLib.Algebra.reducedTraceDualEquiv`, `PaperLib.Algebra.regularTraceForm_eq_deg_smul_reducedTraceForm`, `PaperLib.Algebra.nondegenerate_regularTraceForm_iff`: characteristic-free Frobenius duality.
- `PaperLib.Algebra.commutatorSubmodule_eq_ker_reducedTrace`, `PaperLib.Algebra.finrank_commutatorSubmodule_eq_deg_sq_sub_one`, `PaperLib.Algebra.reducedTraceCyclicQuotientEquiv`: exact additive commutator kernel and `HH₀`.
- `PaperLib.Algebra.reducedNormOneSubgroupCongr`, `PaperLib.Algebra.reducedWhiteheadGroupCongr`, `PaperLib.Algebra.reducedNormOneSubgroupBaseChange`, `PaperLib.Algebra.reducedWhiteheadGroupBaseChange`, `PaperLib.Algebra.reducedNormOneSubgroup_eq_commutator_of_isSplittingField`, `PaperLib.Algebra.reducedWhiteheadGroupMatrixF2Equiv`, `PaperLib.Algebra.skolemNoether_of_isCentral_target`, `PaperLib.Algebra.exists_commutator_eq_of_normOne_quadratic`, `PaperLib.Algebra.reducedNormOneSubgroup_eq_commutator_of_deg_eq_two`: functoriality, split dichotomy, small-field obstruction, and Hilbert-90 quaternion commutators.

**Literature-linked results**

- *theorem, close match* — Proves symmetric nondegeneracy and surjectivity of the reduced trace in arbitrary characteristic, Dieudonne/split triviality of SK_1(M_n(K)), and Wang's theorem that SK_1(A) = 1 for degree-2 central simple algebras. (8 declarations; Wang 1950; Platonov 1976; Amitsur & Rowen 1994; Draxl 1983)

**Sources**: [Draxl 1983](https://doi.org/10.1017/cbo9780511661907), *Skew Fields*; [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*; [Swan 1968](https://doi.org/10.1007/bfb0080281), *Algebraic K-theory*; [Wang 1950](https://doi.org/10.2307/2372036), *On the Commutator Group of a Simple Algebra*; [Platonov 1976](https://doi.org/10.1070/im1976v010n02abeh001686), *The Tannaka-Artin problem and reduced K-theory*; [Amitsur & Rowen 1994](https://doi.org/10.1007/bf02772992), *Elements of reduced trace 0*


### Reduced Dimension of Modules, Severi--Brauer Ideals, and Châtelet's Splitting Criterion

`PaperLib.Algebra.CentralSimple.SeveriBrauer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CentralSimple/SeveriBrauer.lean) · 69 public theorems · 7 definitions · 818 lines

For a field `K` and a finite-dimensional central simple `K`-algebra `A` of degree `d = deg K A ≥ 1` and Schur index `i = index K A ≥ 1`, every finitely generated left `A`-module `M` has `K`-dimension divisible by `d * i`. Thus `reducedDim K A M = finrank K M / deg K A` is an exact, additive, base-change-invariant complete isomorphism invariant of finitely generated left `A`-modules. This module establishes the reduced dimension calculus, Severi--Brauer left and right ideals, Châtelet's splitting theorem (over `K`, in `BrauerGroup K`, and over extensions `F / K`), primitive-idempotent generation, and concrete matrix and quaternion witnesses.

**Main declarations**

- `PaperLib.Algebra.reducedDim`: reduced dimension `Module.finrank K M / deg K A`, with exact divisibility (`deg_mul_index_dvd_finrank`, `deg_dvd_finrank`, `deg_mul_reducedDim`, `index_dvd_reducedDim`), regular value (`reducedDim_self`), vanishing (`reducedDim_eq_zero_iff`), additivity (`reducedDim_prod`, `reducedDim_eq_add_of_exact`), base-change invariance (`reducedDim_baseChange`), and module classification (`nonempty_linearEquiv_iff_reducedDim_eq`).
- `PaperLib.Algebra.IsSeveriBrauerIdeal`, `PaperLib.Algebra.IsSeveriBrauerRightIdeal`, `PaperLib.Algebra.rightIdealOrderIso`: Severi--Brauer left and right ideals and the canonical order isomorphism `Submodule Aᵐᵒᵖ A ≃o Ideal Aᵐᵒᵖ`.
- `PaperLib.Algebra.isSimpleModule_iff_reducedDim_eq_index`, `PaperLib.Algebra.isSimpleModule_ideal_iff_finrank_eq_deg_mul_index`: simple-module and minimal left-ideal characterization via the Schur index.
- `PaperLib.Algebra.tfae_isSplittingField_self`, `PaperLib.Algebra.tfae_mk_brauerGroup_eq_one`, `PaperLib.Algebra.isSplittingField_self_iff_exists_isSeveriBrauerIdeal`, `PaperLib.Algebra.isSplittingField_iff_exists_isSeveriBrauerIdeal`: Châtelet's splitting theorem over `K`, in `BrauerGroup K`, and over extensions `F / K`, plus primitive-idempotent generation (`IsSeveriBrauerIdeal.isSimpleModule`, `IsSeveriBrauerIdeal.exists_isPrimitiveIdempotent`).
- `PaperLib.Algebra.matrixColIdeal`, `PaperLib.Algebra.isSeveriBrauerIdeal_matrixColIdeal`, `PaperLib.Algebra.not_exists_isSeveriBrauerIdeal_real_quaternion`, `PaperLib.Algebra.exists_isSeveriBrauerIdeal_complex_quaternion`: active witnesses.

**Literature-linked results**

- *theorem, close match* — Proves base-change invariance and additivity of reduced dimension, exact equality rdim(S) = ind(A) for simple modules, and Chatelet's criterion equating splitting of A with existence of a Severi-Brauer ideal. (9 declarations; Gille & Szamuely 2006; Knus, Merkurjev, Rost & Tignol 1998; Amitsur 1955)

**Sources**: [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Pierce 1982](https://doi.org/10.1007/978-1-4757-0163-0), *Associative Algebras*; [Amitsur 1955](https://doi.org/10.2307/2007098), *Generic Splitting Fields of Central Simple Algebras*


### Generic Splitting Field of a Central Simple Algebra via Severi–Brauer Function Fields

`PaperLib.Algebra.CentralSimple.SeveriBrauerSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CentralSimple/SeveriBrauerSplitting.lean) · 10 public theorems · 7 definitions · 891 lines

For any finite-dimensional central simple algebra `B / K` of degree `n = deg K B` split by a finite Galois extension `E / K` (`φ : E ⊗[K] B ≃ₐ[E] Matrix (Fin n) (Fin n) E`), normalizing the Skolem–Noether descent conjugators at the identity (`g 1 = 1`) produces a normalized 2-cocycle `normalizedSplittingCocycle φ` cohomologous to `TauCeti.cocycleOfSplitting φ`, hence representing the Brauer class `[B]`.

**Main declarations**

- `SeveriBrauerSplitting.normalizedSplittingConjugator`, `SeveriBrauerSplitting.normalizedSplittingCocycle`: identity-normalized splitting conjugators and 2-cocycle representing `[B]`.
- `SeveriBrauerSplitting.crossedProductClass_normalizedSplittingCocycle`: equality `crossedProductClass (normalizedSplittingCocycle φ) = mk (CSA.of K B)`.
- `SeveriBrauerSplitting.isSplittingField_invariantField`, `SeveriBrauerSplitting.baseChange_invariantField_eq_one`: Galois descent proof that `B` splits over `invariantField (normalizedSplittingConjugator φ)`.

**Literature-linked results**

- *theorem, close match* — Proves the normalized cocycle relation, cohomology equivalence with the splitting cocycle of B, and Amitsur's theorem that the Severi-Brauer invariant function field splits B. (7 declarations; Amitsur 1955; Gille & Szamuely 2006; Blanchet 1991)

**Sources**: [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Gille & Szamuely 2017](https://doi.org/10.1017/9781316661277), *Central Simple Algebras and Galois Cohomology*; [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Amitsur 1955](https://doi.org/10.2307/2007098), *Generic Splitting Fields of Central Simple Algebras*; [Blanchet 1991](https://doi.org/10.1080/00927879108824131), *Function fields of generalized Brauer-Severi varieties*


### Cyclic Symbol Algebras: Symmetries, Prime Dichotomy, and the Brauer--Kummer Bridge

`PaperLib.Algebra.CentralSimple.SymbolSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CentralSimple/SymbolSplitting.lean) · 50 public theorems · 13 definitions · 1,461 lines

This module establishes structural symmetries, base-change and $m$-th root splitting theory, prime-degree split-or-division dichotomy (and its degree-$4$ counterexample), cohomological Brauer--Kummer identification, the Steinberg relation, Albert's norm-splitting criteria, and real classification for degree-$m$ cyclic symbol algebras `(a, b)_ζ = CyclicSymbolAlgebra m a b ζ`.

**Main declarations**

- Symmetries & splitting: `Algebra.cyclicOpAlgEquiv`, `Algebra.brauerGroup_mk_cyclicSymbolAlgebra_inv`, `Algebra.brauerGroup_mk_cyclicSymbolAlgebra_mul_left`, `Algebra.cyclicInvRootAlgEquiv`, `Algebra.cyclicSymbolBaseChangeEquiv`, `Algebra.baseChange_brauerGroup_mk_cyclicSymbolAlgebra`, `Algebra.cyclicSplitOfPowEqAlgEquiv`, `Algebra.isSplittingField_cyclicSymbolAlgebra_of_pow_eq`, `Algebra.nonempty_algEquiv_matrix_of_add_eq_one`, `Algebra.brauerGroup_mk_cyclicSymbolAlgebra_eq_one_of_add_eq_one`
- Degree, index & prime dichotomy: `Algebra.deg_cyclicSymbolAlgebra`, `Algebra.index_cyclicSymbolAlgebra_dvd`, `Algebra.isSplittingField_or_forall_isUnit_cyclicSymbolAlgebra`, `Algebra.nonempty_algEquiv_matrix_or_forall_isUnit_cyclicSymbolAlgebra`, `Algebra.cyclicFourSqAlgEquivMatrixQuaternion`, `Algebra.not_isSplittingField_and_not_forall_isUnit_cyclicSymbolAlgebra_four_gaussianRat`, `Algebra.exists_not_isSplittingField_and_not_forall_isUnit_cyclicSymbolAlgebra_four`
- Brauer--Kummer bridge & norm splitting: `Algebra.brauerGroupEquivBr_cyclicSymbolAlgebra_eq_kummerBrauerClass`, `Algebra.brauerGroup_mk_cyclicSymbolAlgebra_eq_one_iff_mem_normGroup`, `Algebra.brauerGroup_mk_cyclicSymbolAlgebra_eq_one_iff_mem_normGroup_left`, `Algebra.nonempty_algEquiv_matrix_iff_mem_normGroup_left`, `Algebra.forall_isUnit_cyclicSymbolAlgebra_iff_notMem_normGroup`, `Algebra.cyclicSymbolBrauer_two_eq_one_iff_of_ringEquiv_real`, `Algebra.nonempty_algEquiv_matrix_real_two_neg_one_two`, `Algebra.forall_isUnit_cyclicSymbolAlgebra_real_neg_one_neg_one`

**Literature-linked results**

- *theorem, close match* — Proves bilinearity and skew-symmetry of cyclic symbol Brauer classes, the prime-degree split-or-division dichotomy (and degree-4 counterexample over Q(i)), Brauer-Kummer identification, and norm-group splitting criteria. (8 declarations; Gille & Szamuely 2006; Draxl 1983; Serre 1979)

**Sources**: [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Draxl 1983](https://doi.org/10.1017/cbo9780511661907), *Skew Fields*; [Pierce 1982](https://doi.org/10.1007/978-1-4757-0163-0), *Associative Algebras*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*


### Cocycle-Twisted Polynomial Automorphisms and Generic Function Fields

`PaperLib.Algebra.CentralSimple.TwistedMvPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/CentralSimple/TwistedMvPolynomial.lean) · 33 public theorems · 9 definitions · 854 lines

For a field extension `E / K` and a 1-cochain `g : (E ≃ₐ[K] E) → GL_n(E)` satisfying a 2-cocycle relation `scalar_n(c(σ, τ)) * g(σ) * σ(g(τ)) = g(σ * τ)` with `g(1) = 1`, this module constructs the cocycle-twisted `E`-semilinear ring automorphisms on `S = E[X_0, ..., X_{n-1}]` and the resulting genuine `Gal(E / K)`-Galois action on the degree-zero rational function subfield `E(ℙ^{n-1}) ⊆ Frac(S)`, yielding the invariant function field `L = E(ℙ^{n-1})^{Gal(E / K)}`.

**Main declarations**

- `TwistedMvPolynomial.twistedPolyRingHom`, `TwistedMvPolynomial.twistedPolyEquiv`: `σ`-semilinear endomorphisms and automorphisms of `MvPolynomial (Fin n) E` sending `C a ↦ C (σ a)` and `X i ↦ ∑ j, C (M j i) * X j`.
- `TwistedMvPolynomial.isHomogeneous_twistedPolyEquiv`, `TwistedMvPolynomial.twistedPolyEquiv_mul_of_cocycle`: homogeneity preservation and the cocycle-twisted composition law `ρ_σ (ρ_τ p) = C (((z⁻¹ : Eˣ) : E) ^ m) * ρ_{στ} p` on degree-`m` homogeneous polynomials.
- `TwistedMvPolynomial.degZeroSubfield`, `TwistedMvPolynomial.degZeroBaseHom`: the subfield of degree-zero homogeneous fractions `p / q` in `FractionRing (MvPolynomial ι E)` and its canonical embedding of `E`.
- `TwistedMvPolynomial.twistedFracRingEquiv`, `TwistedMvPolynomial.twistedDegZeroEquiv`, `TwistedMvPolynomial.mulSemiringActionDegZero`, `TwistedMvPolynomial.faithfulSMul_degZeroSubfield`: lift of `twistedPolyEquiv` to `FractionRing` and the resulting faithful `MulSemiringAction (E ≃ₐ[K] E)` on `degZeroSubfield (Fin n) E`.
- `TwistedMvPolynomial.invariantField`, `TwistedMvPolynomial.invariantBaseHom`, `TwistedMvPolynomial.isGaloisGroup_invariantField`: the fixed subfield `L ⊆ degZeroSubfield`, embedding of `K`, and Galois group identification `IsGaloisGroup (E ≃ₐ[K] E) L degZeroSubfield`.
- `TwistedMvPolynomial.algebraMap_X_notMem_degZeroSubfield`, `TwistedMvPolynomial.invariantField_complex_quaternion_witness`: strictness and nontrivial real-quaternion twisted conic witnesses.

**Literature-linked results**

- *theorem, close match* — Proves homogeneity, twisted composition up to scalar cocycle factors, invariance of degree-zero rational functions, faithfulness of the induced Galois action, and Galois correspondence for the invariant function field. (7 declarations; Amitsur 1955; Gille & Szamuely 2006; Blanchet 1991)

**Sources**: [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Amitsur 1955](https://doi.org/10.2307/2007098), *Generic Splitting Fields of Central Simple Algebras*; [Blanchet 1991](https://doi.org/10.1080/00927879108824131), *Function fields of generalized Brauer-Severi varieties*


