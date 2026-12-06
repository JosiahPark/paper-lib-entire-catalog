# Division Ring

Area `PaperLib.RingTheory.DivisionRing` of DeepMind's PaperLib: 7 modules, 157 public theorems, 13 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChipchakovTrace` | 10 | Trace Additivity, Degree Domination, and Prime-Power Bounds in Division Algebras |
| `FormallyRealEndomorphism` | 7 | Formally Real Division Rings and Endomorphism Ring Dichotomy |
| `GenericMinpolyLift` | 3 | Generic Minimal Polynomials and Hensel–Weierstrass Lifting over Division Algebras |
| `NAryHyperopSiloInterop/HyperopEquivalence` | 90 | Equivalence Bridge Between `Hyperstructure.Nary` and `NAry` Operations |
| `SkolemNoetherDoubleCentral/SkolemNoetherBrauer` | 25 | Skolem--Noether Automorphism Quotient, Double Centralizer, and Crossed-Product Realization |
| `WedderburnCartanHua/HersteinBurnsideSubgroups` | 3 | Burnside's `p`-Group Classification and Herstein's Subgroup Theorem |
| `WedderburnCartanHua/WedderburnGordonMotzkin` | 19 | Wedderburn, Cartan-Brauer-Hua, and Gordon-Motzkin Theorems for Division Rings |

### Trace Additivity, Degree Domination, and Prime-Power Bounds in Division Algebras

`PaperLib.RingTheory.DivisionRing.ChipchakovTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DivisionRing/ChipchakovTrace.lean) · 10 public theorems · 0 definitions · 699 lines

In a finite-dimensional central division `K`-algebra `D` of degree `d = deg K D` over an arbitrary field `K`, every element `x : D` generates a subfield `K[x]` of dimension `[K[x] : K] ∣ d`, and the reduced trace satisfies `reducedTrace K D x = (d / [K[x] : K]) • elementTrace K x`. Together with the existence of a separable maximal subfield, this gives an unconditional proof under standard Lean axioms of degree domination and weighted element-trace additivity in every finite-dimensional central division algebra.

**Main results**

- In `namespace PaperLib.RingTheory.DivisionRing`:
- `finrank_adjoin_dvd_deg_and_reducedTrace_eq`: in a finite-dimensional central division `K`-algebra `D`, every `x : D` satisfies `[K[x] : K] ∣ deg K D` and `reducedTrace K D x = (deg K D / [K[x] : K]) • elementTrace K x`.
- `exists_finrank_adjoin_eq_deg_and_elementTrace_add_of_finiteDimensional`: simultaneous degree domination and weighted element-trace additivity in any finite-dimensional central division `K`-algebra via a primitive element of a separable maximal subfield.
- `pow_prime_not_dvd_natDegree_minpoly_of_finiteDimensional` and `exists_pow_prime_not_dvd_natDegree_minpoly_of_finiteDimensional`: uniform prime-power non-divisibility bound for minimal-polynomial degrees in any finite-dimensional division `K`-algebra.
- `isLocallyBoundedDegree_rat_algebraicClosure` and `exists_natDegree_minpoly_eq_pow_prime_algebraicClosure_rat`: `AlgebraicClosure ℚ` has locally bounded degree over `ℚ` yet contains elements of minimal polynomial degree `p ^ (k + 1)` for every prime `p` and every `k : ℕ`, showing centrality cannot be omitted in uniform prime-power degree bounds over number fields.
- `exists_finrank_adjoin_dvd_of_isLocallyBoundedDegree` and `exists_finrank_adjoin_dvd_finset`: Chipchakov's local degree-domination theorem (Proposition 3.1) and its finite-family corollary for division `K`-algebras of locally bounded degree over an infinite field `K`.
- `exists_finrank_adjoin_dvd_and_elementTrace_add` and `exists_finrank_adjoin_dvd_and_elementTrace_sum`: Chipchakov's weighted element-trace additivity theorem (Proposition 3.2) and its finite-sum corollary for division `K`-algebras of locally bounded degree over an infinite field `K`.

**Sources**: [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Chipchakov 1993](https://doi.org/10.1006/jabr.1993.1191), *On the Classification of Central Division Algebras of Linearly Bounded Degree over Global Fields and Local Fields*; [Amitsur 1956](https://doi.org/10.1090/s0002-9939-1956-0075933-2), *Algebras Over Infinite Fields*


### Formally Real Division Rings and Endomorphism Ring Dichotomy

`PaperLib.RingTheory.DivisionRing.FormallyRealEndomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DivisionRing/FormallyRealEndomorphism.lean) · 7 public theorems · 0 definitions · 311 lines

This module studies formal reality of endomorphism rings `Module.End D V` over a division ring `D`, establishing the equivalence `IsFormallyReal (Module.End R R) ↔ IsFormallyReal R`, the rank-`≤ 1` dichotomy for division-ring modules with formally real endomorphism rings, absence of nonzero nilpotents, ascent-one stabilization, and left multiplications on purely even division superalgebras.

**Main results**

- `PaperLib.RingTheory.DivisionRing.isFormallyReal_end_self_iff`: formal reality of `Module.End R R` is equivalent to formal reality of `R`.
- `PaperLib.RingTheory.DivisionRing.divisionRing_end_self_eq_zero_or_isUnit`: every endomorphism of a division ring over itself is zero or a unit.
- `PaperLib.RingTheory.DivisionRing.isFormallyReal_divisionRing_noNilpotentEnd`: on a formally real division ring `D`, `Module.End D D` is formally real with infinite level, no nonzero nilpotents, and every endomorphism has ascent and descent at `1`.
- `PaperLib.RingTheory.DivisionRing.not_isFormallyReal_end_of_two_le_card`: `Module.End D (ι → D)` is never formally real when `2 ≤ Fintype.card ι`.
- `PaperLib.RingTheory.DivisionRing.exists_sq_zero_ne_zero_of_linearIndependent_pair`: any linearly independent pair in a division-ring module yields a nonzero square-zero endomorphism.
- `PaperLib.RingTheory.DivisionRing.isFormallyReal_end_noNilpotent_and_ascentOne`: if `Module.End D V` is formally real, then every endomorphism has ascent and descent at `1` and no nonzero nilpotents exist.
- `PaperLib.RingTheory.DivisionRing.purelyEven_formallyReal_divisionAlgebra_leftMul`: left multiplications on a purely even formally real division algebra have ascent and descent at `1` with no nonzero nilpotents.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.DivisionRing.FormallyRealEndomorphism`: Formal reality of division-ring endomorphism rings, dimension-at-most-one obstruction via nilpotent rank-1 endomorphisms, ascent-one stabilization, and purely even formally real division algebras. (7 declarations; Lam 1984; Lam 1999; Jacobson 1989)

**Sources**: [Lam 1984](https://doi.org/10.1216/rmj-1984-14-4-767), *An introduction to real algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Jacobson 1989, *Basic algebra. II*


### Generic Minimal Polynomials and Hensel–Weierstrass Lifting over Division Algebras

`PaperLib.RingTheory.DivisionRing.GenericMinpolyLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DivisionRing/GenericMinpolyLift.lean) · 3 public theorems · 3 definitions · 1,026 lines

Let `K` be an infinite field and `D` an algebraic division `K`-algebra. Given `x, y : D` whose affine line `{x + c • y | c ∈ K}` has maximal minimal-polynomial degree `m`, we construct a monic polynomial `F ∈ K[T][Y]` of degree `m` annihilating `x + T • y ∈ D[T]` whose specialization at `T = 0` is a power `(minpoly K x) ^ e` and whose specialization at every `c ∈ K` away from a nonzero discriminant polynomial `Δ ∈ K[T]` equals `minpoly K (x + c • y)`.

**Main results**

- In `namespace PaperLib.RingTheory.DivisionRing`:
- `exists_weierstrass_factorization_mod_pow`: Weierstrass–Hensel factorization modulo `p ^ n` in `R[X]` for any commutative ring `R`.
- `exists_hensel_coprime_lift_mod_X_pow`: Hensel lifting of coprime monic factorizations in `K[X][X]` modulo `X ^ n`.
- `exists_generic_minpoly_of_degree_le`: existence of a monic generic minimal polynomial `F : K[X][X]` of degree `m` along `x + T • y` with `F(0, Y) = (minpoly K x) ^ e` and `F(c, Y) = minpoly K (x + c • y)` whenever `Δ.eval c ≠ 0`.

**Sources**: [Amitsur 1956](https://doi.org/10.1090/s0002-9939-1956-0075933-2), *Algebras Over Infinite Fields*; [Chipchakov 1993](https://doi.org/10.1006/jabr.1993.1191), *On the Classification of Central Division Algebras of Linearly Bounded Degree over Global Fields and Local Fields*


### Equivalence Bridge Between `Hyperstructure.Nary` and `NAry` Operations

`PaperLib.RingTheory.DivisionRing.NAryHyperopSiloInterop.HyperopEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DivisionRing/NAryHyperopSiloInterop/HyperopEquivalence.lean) · 90 public theorems · 6 definitions · 1,289 lines

This module establishes a complete bidirectional interoperability bridge between the two parallel $n$-ary hyperoperation and $n$-ary operation formalizations in `PaperLib`:

- **`Hyperstructure.Nary` (`PaperLib.Algebra.Hyperstructure.Nary.Defs` and `.Basic`)**: `constWith`, `pairConst`, `NaryHyperop.*`, `NaryMulop.*`, `NaryMulop.iterNmul`, `NaryHyperAdd`, and `NaryMul`.
- **`NAry` (`PaperLib.Algebra.Hyperstructure.NAry.Tuple` and `.Operation`)**: `NAryTuple.*`, `NAryOp.*`, and `NAryHyperop.*`.

**Main declarations**

- **Tuple, splicing, and iteration bridges**: `constWith_zero_eq_single`, `pairConst_eq_pair`, `slice_eq_innerSlice`, `splice_eq_outerTuple`, `iterNmul_eq_iter`.
- **Carrier equivalences and lifting bridges**: `naryHyperopEquivNAryOpCarrier`, `naryHyperAddEquivFun`, `naryMulEquivFun`, `naryHyperop_equiv_nAryOp_carrier`, `hopSet_eq_liftSet`, `nmulSet_eq_liftSet`, `hopSet_eq_liftSet_transport_simp`, `liftSet_naryHyperop_eq_hopSet`, `hopAt_eq_liftSlot`, `nmulAt_eq_liftSlot`, `nestAt_eq_assocEval`, `hopAt_eq_liftSlot_sliceCompat`.
- **Predicate transport**: `isTotal_iff_nAryHyperop_isTotal`, `isComm_iff_nAryHyperop_isComm`, `isAssoc_iff_nAryHyperop_isAssoc`, `isQuasihypergroup_iff_isReproductive`, `isScalarNeutral_iff_nAryHyperop_isScalarId`, `naryMulop_isAssoc_iff_nAryOp_isAssoc`, `naryMulop_isComm_iff_nAryOp_isComm`, `naryMulop_isZero_iff_nAryOp_isZero`, `naryMulop_isOne_iff_nAryOp_isScalarId`, `naryMulop_isDistributive_iff_nAryHyperop_isDistributive`, `naryHyperop_singleton_isAssoc_iff`, `naryHyperop_singleton_isComm_iff`, `isAssoc_isComm_transport_iff`, `naryHyperop_isAssoc_isComm_iff`.
- **Dörnte--Post coset laws and division-ring realizations**: `dornteGroupOp`, `dornteCosetHyperop`, `mem_dornteCosetHyperop_iff`, `postCoset_dornteGroupOp_closed`, `isNormalUnitSubgroup_of_normal_divisionRing`, `krasnerQuotient_divisionRing_dornteGroupOp_isAssoc`, `krasnerCosetMulHyperop`, and witnesses `exists_dornteCosetHypergroup_noncomm_perm`, `exists_dornteGroupOp_divisionRing_noncomm`, `exists_postTernaryCoset_not_subgroup`.

**Literature-linked results**

- *theorem, related* — Proves hypergroup axioms for Krasner unit-coset quotients of division rings, noncommutativity witnesses for Dörnte operations, and Post ternary coset separation from subgroups. (4 declarations; Dörnte 1929; Post 1940; Krasner 1983)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Dörnte 1929](https://doi.org/10.1007/bf01180515), *Untersuchungen über einen verallgemeinerten Gruppenbegriff*; [Post 1940](https://doi.org/10.1090/s0002-9947-1940-0002894-7), *Polyadic groups*; [Krasner 1983](https://doi.org/10.1155/s0161171283000265), *A class of hyperrings and hyperfields*


### Skolem--Noether Automorphism Quotient, Double Centralizer, and Crossed-Product Realization

`PaperLib.RingTheory.DivisionRing.SkolemNoetherDoubleCentral.SkolemNoetherBrauer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DivisionRing/SkolemNoetherDoubleCentral/SkolemNoetherBrauer.lean) · 25 public theorems · 4 definitions · 644 lines

Building directly on `Mathlib`, `TauCeti`, `PaperLib.Algebra.CentralSimple.ReducedTrace`, `PaperLib.NumberTheory.ClassFieldTheory.GlobalBrauerAdmissibility.SchurIndex`, and `PaperLib.NumberTheory.GlobalBrauerAdmissibility.IndexPeriod`, this module develops complementary theorems in the structure theory of finite-dimensional central simple algebras, central division algebras, crossed-product realization, and Brauer period--index divisibility under standard Lean axioms:

1. **Skolem--Noether subalgebra extension and inner-automorphism quotient**: extension of isomorphisms between simple subalgebras to inner automorphisms (`PaperLib.RingTheory.DivisionRing.skolemNoether_subalgebraEquiv_extends_inner`, `PaperLib.RingTheory.DivisionRing.skolemNoether_subalgebraEquiv_extends_algEquiv`), and the exact sequence `1 → Kˣ → Aˣ → Aut_K(A) → 1` realized via `PaperLib.RingTheory.DivisionRing.skolemNoetherInnerAutHom`, `PaperLib.RingTheory.DivisionRing.skolemNoetherBaseUnitsMulEquivKer`, and `PaperLib.RingTheory.DivisionRing.skolemNoetherQuotientUnitsMulEquivAut`.
2. **Double centralizer theorem with ambient centrality**: dimension products and simplicity of `C_A(B)` assuming only ambient centrality of `A` and simplicity of `B` (`PaperLib.RingTheory.DivisionRing.doubleCentralizer_simpleSubalgebra_dimProd`, `PaperLib.RingTheory.DivisionRing.doubleCentralizer_simpleSubalgebra_isSimple`), plus the specialized centrality, simplicity, and bicommutant identities for commutative subfield subalgebras `L ⊆ A`.
3. **Central division algebras and Wedderburn degree presentation**: subalgebra degree bound `[L : K] ≤ deg K D`, maximal-subfield characterization `[L : K] = deg K D ↔ C_D(L) = L`, and Wedderburn's degree presentation `deg K A = n * deg K D`.
4. **Crossed-product realization and Brauer period--index divisibility**: isomorphism of central simple algebras from equal Brauer class and equal degree, crossed-product realization of split central simple algebras of degree `[L : K]` or admitting a Galois maximal subfield, and CSA period-divides-index / period-divides-degree corollaries.

**Main definitions**

- `PaperLib.RingTheory.DivisionRing.skolemNoetherInnerAutHom`: conjugation homomorphism `Aˣ →* (A ≃ₐ[K] A)` sending `u` to `x ↦ u * x * u⁻¹`.
- `PaperLib.RingTheory.DivisionRing.skolemNoetherBaseUnitsMulEquivKer`: group isomorphism `Kˣ ≃* (skolemNoetherInnerAutHom K A).ker` for a central simple `K`-algebra `A`.
- `PaperLib.RingTheory.DivisionRing.skolemNoetherQuotientUnitsMulEquivAut`: Skolem--Noether quotient isomorphism `(Aˣ ⧸ (skolemNoetherInnerAutHom K A).ker) ≃* (A ≃ₐ[K] A)`.

**Main results**

- `PaperLib.RingTheory.DivisionRing.skolemNoether_subalgebraEquiv_extends_inner`, `PaperLib.RingTheory.DivisionRing.skolemNoether_innerAutHom_apply`, `PaperLib.RingTheory.DivisionRing.skolemNoether_innerAutHom_symm_apply`, `PaperLib.RingTheory.DivisionRing.skolemNoether_innerAutHom_algebraMap`, `PaperLib.RingTheory.DivisionRing.skolemNoether_subalgebraEquiv_extends_algEquiv`, `PaperLib.RingTheory.DivisionRing.skolemNoether_innerAutHom_surjective`: inner conjugation identities, extension of simple subalgebra isomorphisms, and surjectivity of inner conjugation.
- `PaperLib.RingTheory.DivisionRing.doubleCentralizer_simpleSubalgebra_dimProd`, `PaperLib.RingTheory.DivisionRing.doubleCentralizer_simpleSubalgebra_isSimple`, `PaperLib.RingTheory.DivisionRing.doubleCentralizer_subfield_isCentral`, `PaperLib.RingTheory.DivisionRing.doubleCentralizer_subfield_isSimple`, `PaperLib.RingTheory.DivisionRing.doubleCentralizer_subfield_bicommutant`: double centralizer theory with ambient centrality.
- `PaperLib.RingTheory.DivisionRing.centralDivisionAlg_subalgebra_finrank_le_deg`, `PaperLib.RingTheory.DivisionRing.centralDivisionAlg_maximalSubfield_centralizer_eq_self`, `PaperLib.RingTheory.DivisionRing.csa_wedderburn_matrix_deg`: subfield degree bound, maximal subfield characterization, and Wedderburn degree decomposition.
- `PaperLib.RingTheory.DivisionRing.csa_nonempty_algEquiv_of_mk_eq_mk_of_deg_eq`, `PaperLib.RingTheory.DivisionRing.crossedProduct_realization_of_deg_eq_finrank`, `PaperLib.RingTheory.DivisionRing.crossedProduct_realization_of_subfield`, `PaperLib.RingTheory.DivisionRing.brauer_orderOf_dvd_index`, `PaperLib.RingTheory.DivisionRing.brauer_orderOf_dvd_deg`, `PaperLib.RingTheory.DivisionRing.brauer_pow_deg_eq_one_divisionRing`: crossed-product realization and CSA Brauer period--index divisibility.

**Sources**: [Farb & Dennis 1993](https://doi.org/10.1007/978-1-4612-0889-1), *Noncommutative Algebra*; Jacobson 1989, *Basic algebra. II*


### Burnside's `p`-Group Classification and Herstein's Subgroup Theorem

`PaperLib.RingTheory.DivisionRing.WedderburnCartanHua.HersteinBurnsideSubgroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DivisionRing/WedderburnCartanHua/HersteinBurnsideSubgroups.lean) · 3 public theorems · 0 definitions · 1,205 lines

This module proves Burnside's classification of finite `p`-groups whose abelian subgroups are all cyclic, and applies it via `finiteAbelianSubgroup_isCyclic` (from `WedderburnGordonMotzkin`) to classify finite `p`-subgroups of division ring unit groups under standard Lean axioms:

1. **Burnside's Classification of `p`-Groups**:
- `burnside_pGroup_cyclic_or_quaternion`: a finite `p`-group whose abelian subgroups are all cyclic is either cyclic or (when `p = 2`) isomorphic to `QuaternionGroup (2 ^ k)` (`1 ≤ k`).
2. **Herstein's Theorem for Finite `p`-Subgroups of Division Rings**:
- `herstein_finiteMultiplicativeSubgroup_abelianOrQuat`: every finite `p`-subgroup of `Dˣ` is either cyclic or a generalized quaternion `2`-group.
3. **Concrete Non-Vacuity Witness**:
- `quaternionGroupTwo_emb_quaternionRealUnits`: explicit injective embedding of `QuaternionGroup 2` (`Q₈`) into `(Quaternion ℝ)ˣ`.

**Public declarations** (extracted from source; the module docstring lists none)

`burnside_pGroup_cyclic_or_quaternion`, `herstein_finiteMultiplicativeSubgroup_abelianOrQuat`, `quaternionGroupTwo_emb_quaternionRealUnits`

**Literature-linked results**

- *theorem, exact match* — Proves Burnside's theorem that a finite p-group whose abelian subgroups are cyclic is cyclic or generalized quaternion, deduces Herstein's classification for finite p-subgroups of division rings, and embeds Q_8 into ℍ^×. (3 declarations; Lam 2001; Herstein 1953)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Herstein 1953](https://doi.org/10.2140/pjm.1953.3.121), *Finite multiplicative subgroups in division rings*


### Wedderburn, Cartan-Brauer-Hua, and Gordon-Motzkin Theorems for Division Rings

`PaperLib.RingTheory.DivisionRing.WedderburnCartanHua.WedderburnGordonMotzkin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DivisionRing/WedderburnCartanHua/WedderburnGordonMotzkin.lean) · 19 public theorems · 0 definitions · 496 lines

This module develops classical structure theorems for division rings, their subfields and subrings, polynomial roots, and finite multiplicative subgroups in positive characteristic under standard Lean axioms (the companion module `HersteinBurnsideSubgroups` treats finite `p`-subgroups in general characteristic via Burnside's theorem):

1. **Hua's Identity and the Cartan-Brauer-Hua Theorem**:
- `hua_identity`: for nonzero `a, b` in a division ring with `a * b ≠ 1`, `b⁻¹ - a ≠ 0`, `a⁻¹ + (b⁻¹ - a)⁻¹ ≠ 0`, and `a - (a⁻¹ + (b⁻¹ - a)⁻¹)⁻¹ = a * b * a` (via `PaperLib.Algebra.DivisionRing.HuaIdentity`).
- `hua_semiHom_mul_triple`: additive maps between division rings preserving nonzeroness and inverses preserve triple products `a * b * a`.
- `cartanBrauerHua_invariantSubdivisionRing` and `cartanBrauerHua_proper_subset_center`: any `Dˣ`-conjugation-invariant `Subfield D` is either contained in `Subring.center D` or equal to `⊤` (via `PaperLib.Algebra.Field.Centralizer`).
- `cartanBrauerHua_normalSubgroup_subfieldClosure_eq_top` and `cartanBrauerHua_commutatorSubgroup_subfieldClosure_eq_top`: any non-central normal subgroup of `Dˣ` (in particular `commutator Dˣ` when `D` is noncommutative) generates `D` as a subfield (`Subfield.closure`).
2. **Wedderburn's Little Theorem and Finite Subrings**:
- `wedderburn_finiteDivisionRing_comm`, `wedderburn_center_eq_top`, and `finiteDivisionRing_units_isCyclic`: every finite division ring is commutative, equals its center, and has cyclic unit group.
- `finiteSubring_inv_mem` and `finiteSubring_comm`: every finite subring of a division ring is a commutative subfield.
3. **Gordon-Motzkin and Wedderburn Root-Conjugacy Theorems**:
- `isConj_of_mem_center`: elements in `Subring.center D` are `IsConj`-conjugate only to themselves.
- `eval_mul_X_sub_C_of_ne`: Lam's evaluation lemma for linear factors (delegating directly to `PaperLib.LinearAlgebra.Matrix.DivisionRingSpectrum.PolynomialEval`).
- `gordonMotzkin_divisionRing_polyConjRoots`: a nonzero polynomial `f : D[X]` has roots in at most `f.natDegree` distinct `IsConj`-conjugacy classes.
- `eval_prod_X_sub_C_eq_zero_exists_conj`: every right root of a product of linear factors is `IsConj`-conjugate to one of the roots of the linear factors.
4. **Finite Commutative and Positive-Characteristic Multiplicative Subgroups**:
- `finiteAbelianSubgroup_isCyclic`: every finite commutative subgroup of `Dˣ` is cyclic.
- `herstein_finiteMultiplicativeSubgroup_isCyclic_of_posChar`: in positive characteristic, every finite subgroup of `Dˣ` is cyclic.
5. **Concrete Non-Vacuity and Sharpness Witnesses**:
- `quaternionReal_X_sq_add_one_root_conj` and `zmodFive_wedderburn_witness`.

**Public declarations** (extracted from source; the module docstring lists none)

`hua_identity`, `hua_semiHom_mul_triple`, `cartanBrauerHua_invariantSubdivisionRing`, `cartanBrauerHua_proper_subset_center`, `cartanBrauerHua_normalSubgroup_subfieldClosure_eq_top`, `cartanBrauerHua_commutatorSubgroup_subfieldClosure_eq_top`, `wedderburn_finiteDivisionRing_comm`, `wedderburn_center_eq_top`, `finiteSubring_inv_mem`, `finiteSubring_comm`, `finiteDivisionRing_units_isCyclic`, `isConj_of_mem_center`, `eval_mul_X_sub_C_of_ne`, `gordonMotzkin_divisionRing_polyConjRoots`, `eval_prod_X_sub_C_eq_zero_exists_conj`, `finiteAbelianSubgroup_isCyclic`, `herstein_finiteMultiplicativeSubgroup_isCyclic_of_posChar`, `quaternionReal_X_sq_add_one_root_conj`, `zmodFive_wedderburn_witness`

**Literature-linked results**

- *theorem, exact match* — Proves Hua's identity, the Cartan-Brauer-Hua theorem, Wedderburn's little theorem on commutativity of finite division rings, the Gordon-Motzkin root-conjugacy theorem, and Herstein's positive-characteristic subgroup cyclicity theorem. (5 declarations; Lam 2001; Hua 1949; Herstein 1953)

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Herstein 1953](https://doi.org/10.2140/pjm.1953.3.121), *Finite multiplicative subgroups in division rings*; [Hua 1949](https://doi.org/10.1073/pnas.35.9.533), *Some Properties of a Sfield*


