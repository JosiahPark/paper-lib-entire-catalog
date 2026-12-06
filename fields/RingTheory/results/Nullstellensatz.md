# Nullstellensatz

Area `PaperLib.RingTheory.Nullstellensatz` of DeepMind's PaperLib: 10 modules, 380 public theorems, 41 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Anisotropic` | 113 | Monic Rootless Polynomials, Anisotropic Forms, and Principal Zero-Locus Reduction |
| `FiniteField` | 24 | The Finite-Field Nullstellensatz and Frobenius Vanishing Ideals |
| `Infinite` | 27 | Krull--Lang Infinite-Dimensional Nullstellensatz and Coordinate Pullbacks |
| `Invariant` | 33 | Invariant Nullstellensatz and Reynolds Averaging |
| `Laksov` | 52 | Quasi-Anisotropic Forms, Laksov's $K$-Nullstellensatz, and $K$-Radical Ideals |
| `Quaternionic/AlonParan` | 5 | Alon--Paran Weak and Strong Quaternionic Nullstellensatz |
| `Quaternionic/MatrixEval` | 25 | Complexification Matrix Representations, Central Evaluation, and Quaternionic Left Ideals |
| `Rabinowitsch` | 68 | Affine Zero Loci, Zariski's Lemma, and Rabinowitsch's Trick |
| `ZeroDimensional` | 24 | Zero-Dimensional Polynomial Ideals, Seidenberg's Lemma, and Hillar--Windfeldt Criterion |
| `ZeroDimensionalExt` | 9 | Zero-Dimensional Polynomial Ideals, Dimension Bounds, and the Eigenvalue Theorem |

### Monic Rootless Polynomials, Anisotropic Forms, and Principal Zero-Locus Reduction

`PaperLib.RingTheory.Nullstellensatz.Anisotropic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Nullstellensatz/Anisotropic.lean) · 113 public theorems · 7 definitions · 979 lines

Over a non-algebraically-closed field $k$, homogenizing a monic rootless univariate polynomial $l \in k[X]$ in degree $\deg l$ yields a homogeneous anisotropic binary form in $k[X_0, X_1]$. Evaluating this form on algebra elements and folding across finite generating lists reduces the $k$-rational zero locus of any finitely generated multivariate polynomial ideal (hence every ideal in finitely many variables) to a principal ideal. Conversely, the origin dimension theorem over an algebraically closed field obstructs anisotropic polynomials in at least two variables, giving a five-way characterization of non-algebraically-closed fields.

**Main declarations**

- `Polynomial.IsMonicRootless`, `Polynomial.not_isAlgClosed_iff_exists_isMonicRootless`, `Polynomial.monicRootlessPoly`: monic positive-degree rootless univariate polynomials and their existence iff `¬ IsAlgClosed k`.
- `MvPolynomial.IsAnisotropic`, `MvPolynomial.not_isAnisotropic_of_isAlgClosed`: non-constant polynomials vanishing solely at `0`, and their nonexistence when `[IsAlgClosed K]` and `2 ≤ Nat.card σ`.
- `Polynomial.bivariateHomogenize`, `Polynomial.aeval_homogenize_natDegree_eq_bivariateHomogenize`, `Polynomial.eval_homogenize_natDegree_eq_bivariateHomogenize`, `Polynomial.bivariateHomogenize_eq_pow_mul_aeval_div`, `Polynomial.bivariateHomogenize_eq_pow_mul_eval_div`, `Polynomial.IsMonicRootless.bivariateHomogenize_eq_zero_iff`, `Polynomial.IsMonicRootless.isAnisotropic_homogenize`, `Polynomial.foldHomogenize`: bivariate and iterated list homogenizations, semifield dehomogenization, and zero detection.
- `MvPolynomial.mem_zeroLocus_iff_forall_eval_eq_zero`, `MvPolynomial.mem_zeroLocus_span_iff_forall_eval_eq_zero`, `MvPolynomial.commonZeroPairPoly`, `MvPolynomial.exists_mem_eval_eq_zero_iff_mem_zeroLocus_of_fg`, `MvPolynomial.exists_mem_zeroLocus_span_singleton_eq_zeroLocus_of_fg`, `MvPolynomial.exists_mem_eval_eq_zero_iff_mem_zeroLocus_of_not_isAlgClosed`, `MvPolynomial.zeroLocusGenerator`, `MvPolynomial.not_isAlgClosed_tfae`: principal zero-locus reduction and five-way `List.TFAE` characterization of `¬ IsAlgClosed k`.
- `Polynomial.homogenize_X_sq_add_one`, `MvPolynomial.bivariateHomogenize_X_sq_add_one_X_sub_rat`, `MvPolynomial.sum_sq_X_sub_mem_span_X_zero_sub_one_X_one_sub_two_rat`, `MvPolynomial.isMaximal_span_X_zero_sub_one_X_one_sub_two_rat`, `MvPolynomial.not_isPrincipal_span_X_zero_sub_one_X_one_sub_two_rat`, `MvPolynomial.zeroLocus_span_X_zero_sub_one_X_one_sub_two_eq_singleton_rat`, `MvPolynomial.zeroLocus_span_sum_sq_X_sub_eq_singleton_rat`, `MvPolynomial.zeroLocus_span_X_zero_X_one`, `MvPolynomial.not_exists_mem_zeroLocus_span_singleton_eq_zeroLocus_span_X_zero_X_one`: rational witnesses on `Ideal.span {X 0 - 1, X 1 - 2}` and obstruction on `Ideal.span {X 0, X 1}`.

**Literature-linked results**

- *theorem, close match* — Anisotropy of homogenized monic rootless polynomials, reduction of every affine algebraic set over a non-algebraically-closed field to a single hypersurface `{g = 0}`, nonexistence of anisotropic forms in `≥ 2` variables over algebraically closed fields, and five-way `TFAE` characterization of `¬ IsAlgClosed k`. (113 declarations; Bochnak, Coste & Roy 1998; Cox, Little & O'Shea 2007; Lang 2002; Dubois 1970)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Dubois 1970](https://doi.org/10.1007/bf02589551), *A nullstellensatz for ordered fields*


### The Finite-Field Nullstellensatz and Frobenius Vanishing Ideals

`PaperLib.RingTheory.Nullstellensatz.FiniteField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Nullstellensatz/FiniteField.lean) · 24 public theorems · 2 definitions · 492 lines

Over a finite field `k` of cardinality `q = Nat.card k`, every coordinate evaluation map `x ↦ x ^ q` acts as the identity on `k`, so the polynomials `X s ^ q - X s` vanish identically on all of affine space `σ → k`. For a finite variable index type `σ`, the **Frobenius vanishing ideal** `MvPolynomial.frobeniusVanishingIdeal k σ := Ideal.span (Set.range fun s : σ ↦ X s ^ q - X s)` captures every polynomial vanishing on `σ → k`, and for an arbitrary ideal `I : Ideal (MvPolynomial σ k)`, the vanishing ideal of its `k`-rational zero locus equals `I ⊔ frobeniusVanishingIdeal k σ`. In particular, `I ⊔ frobeniusVanishingIdeal k σ` is always a radical ideal.

**Main declarations**

- `MvPolynomial.frobeniusVanishingIdeal`, `MvPolynomial.frobeniusVanishingIdeal_def`, `MvPolynomial.X_pow_natCard_sub_X_mem_frobeniusVanishingIdeal`, `MvPolynomial.frobeniusVanishingIdeal_le_iff`, `MvPolynomial.frobeniusVanishingIdeal_eq_span_fintype`, `MvPolynomial.frobeniusVanishingIdeal_le_vanishingIdeal_univ`, `MvPolynomial.zeroLocus_frobeniusVanishingIdeal`: the Frobenius vanishing ideal and its basic ideal-theoretic and zero-locus properties.
- `MvPolynomial.finiteFieldIndicator`, `MvPolynomial.finiteFieldIndicator_def`, `MvPolynomial.finiteFieldIndicator_eq_prod`, `MvPolynomial.eval_finiteFieldIndicator_self`, `MvPolynomial.eval_finiteFieldIndicator_of_ne`, `MvPolynomial.eval_finiteFieldIndicator`, `MvPolynomial.aeval_finiteFieldIndicator_self`, `MvPolynomial.aeval_finiteFieldIndicator_of_ne`, `MvPolynomial.aeval_finiteFieldIndicator`: Lagrange-style indicator polynomials on `σ → k`.
- `MvPolynomial.vanishingIdeal_univ_eq_frobeniusVanishingIdeal`: characterization of `vanishingIdeal k (Set.univ : Set (σ → k))` as `frobeniusVanishingIdeal k σ`.
- `MvPolynomial.vanishingIdeal_zeroLocus_eq_sup_frobeniusVanishingIdeal`, `MvPolynomial.isRadical_sup_frobeniusVanishingIdeal`, `MvPolynomial.zeroLocus_eq_empty_iff_sup_frobeniusVanishingIdeal_eq_top`: the finite-field strong and weak Nullstellensatz and automatic radicality of `I ⊔ frobeniusVanishingIdeal k σ`.
- `MvPolynomial.not_isRadical_span_X_zero_sq_zmod_two`, `MvPolynomial.frobeniusVanishingIdeal_zmod_two_fin_one`, `MvPolynomial.sup_frobeniusVanishingIdeal_span_X_zero_sq_zmod_two`, `MvPolynomial.vanishingIdeal_zeroLocus_span_X_zero_sq_zmod_two`, `MvPolynomial.isRadical_vanishingIdeal_zeroLocus_span_X_zero_sq_zmod_two`: positive separation witness over `ZMod 2` on `Ideal.span {X 0 ^ 2}`.
- `MvPolynomial.vanishingIdeal_zeroLocus_span_X_zero_sq_add_one_rat_sharpness`: sharpness witness over `ℚ` showing that finiteness of `k` cannot be dropped.

**Literature-linked results**

- *theorem, exact match* — Identity `I(k^σ) = ⟨X_s^q - X_s⟩`, strong and weak finite-field Nullstellensatz `I(V_k(I)) = I + ⟨X_s^q - X_s⟩`, and automatic radicality of `I ⊔ frobeniusVanishingIdeal k σ`. (24 declarations; Alon 1999; Cox, Little & O'Shea 2007; Lang 2002)

**Sources**: [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Alon 1999](https://doi.org/10.1017/s0963548398003411), *Combinatorial Nullstellensatz*


### Krull--Lang Infinite-Dimensional Nullstellensatz and Coordinate Pullbacks

`PaperLib.RingTheory.Nullstellensatz.Infinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Nullstellensatz/Infinite.lean) · 27 public theorems · 4 definitions · 740 lines

This module establishes the Krull--Lang--Amitsur infinite-dimensional forms of Zariski's lemma and Hilbert's weak and strong Nullstellensatz under the strict cardinal bound `#σ < #K`, develops the coordinate-projection pullback formulas and finite-subset directed-colimit presentation for multivariate polynomial rings in arbitrary variable sets, and provides both positive uncountable witnesses over `ℂ` and countable sharpness counterexamples over `AlgebraicClosure ℚ`.

**Main declarations**

- `Algebra.linearIndependent_inv_sub_algebraMap_of_not_isAlgebraic`: `F`-linear independence of `fun a : F ↦ (t - algebraMap F E a)⁻¹` for `t : E` transcendental over `F`.
- `Algebra.isAlgebraic_of_rank_lt_card`, `Algebra.isAlgebraic_of_rank_lt_card'`: algebraicity of a field extension `E / F` whose `F`-vector-space rank is strictly smaller than `#F`.
- `MvPolynomial.quotient_isAlgebraic_of_isMaximal_of_lift_card_lt`, `MvPolynomial.quotient_isAlgebraic_of_isMaximal_of_card_lt`: cardinality Zariski lemma for maximal ideals of `MvPolynomial σ K` when `#σ < #K`.
- `MvPolynomial.eq_vanishingIdeal_singleton_of_isMaximal_of_lift_card_lt`, `MvPolynomial.eq_vanishingIdeal_singleton_of_isMaximal_of_card_lt`, `MvPolynomial.isMaximal_iff_eq_vanishingIdeal_singleton_of_lift_card_lt`, `MvPolynomial.isMaximal_iff_eq_vanishingIdeal_singleton_of_card_lt`: maximal-ideal characterization over algebraically closed `K` when `#σ < #K`.
- `MvPolynomial.zeroLocus_eq_empty_iff_of_lift_card_lt`, `MvPolynomial.zeroLocus_eq_empty_iff_of_card_lt`, `MvPolynomial.zeroLocus_nonempty_iff_ne_top_of_lift_card_lt`, `MvPolynomial.zeroLocus_nonempty_iff_ne_top_of_card_lt`, `MvPolynomial.vanishingIdeal_zeroLocus_eq_radical_of_lift_card_lt`, `MvPolynomial.vanishingIdeal_zeroLocus_eq_radical_of_card_lt`: infinite-dimensional weak and strong Hilbert Nullstellensatz when `#σ < #K`.
- `MvPolynomial.mem_zeroLocus_map_rename_iff`, `MvPolynomial.zeroLocus_map_rename`, `MvPolynomial.zeroLocus_map_rename_subtype`, `MvPolynomial.vanishingIdeal_preimage_restrict`: coordinate-projection pullback identities for `zeroLocus` and `vanishingIdeal`.
- `MvPolynomial.finsetDirectLimitAlgEquiv`, `MvPolynomial.finsetDirectLimitAlgEquiv_of`, `MvPolynomial.finsetDirectLimitAlgEquiv_symm_X`: canonical `R`-algebra isomorphism identifying the directed colimit of `MvPolynomial I R` over `I : Finset σ` with `MvPolynomial σ R`.
- `MvPolynomial.vanishingIdeal_zeroLocus_nat_complex`, `MvPolynomial.exists_isMaximal_zeroLocus_eq_empty_of_countable`, `MvPolynomial.exists_isMaximal_zeroLocus_eq_empty_algebraicClosure_rat`: positive witness on `MvPolynomial ℕ ℂ` and countable sharpness counterexamples over `AlgebraicClosure ℚ`.

**Literature-linked results**

- *theorem, exact match* — Amitsur's partial-fraction linear independence of `a ↦ (t - a)⁻¹` for transcendental `t` and algebraicity of field extensions with `rank_F E < #F`. (3 declarations; Amitsur 1956; Bourbaki 1989)
- *theorem, exact match* — Krull–Lang infinite-cardinal Zariski lemma and weak/strong Hilbert Nullstellensatz when `#σ < #K`, coordinate-projection pullbacks, and countable sharpness counterexample over `AlgebraicClosure ℚ`. (24 declarations; Lang 1952; Amitsur 1956; Lang 2002; Bourbaki 1989)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Amitsur 1956](https://doi.org/10.1090/s0002-9939-1956-0075933-2), *Algebras Over Infinite Fields*; [Lang 1952](https://doi.org/10.1090/s0002-9939-1952-0047019-0), *Hilbert’s Nullstellensatz in infinite-dimensional space*


### Invariant Nullstellensatz and Reynolds Averaging

`PaperLib.RingTheory.Nullstellensatz.Invariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Nullstellensatz/Invariant.lean) · 33 public theorems · 2 definitions · 556 lines

Flags: 1 formalization caveat

This module develops variable-action invariant subrings of multivariate polynomial rings, the Reynolds averaging operator in non-modular characteristic, ideal contraction from the ambient polynomial ring to the invariant subring, and Hilbert's Invariant Nullstellensatz.

**Main declarations**

- `Subring.fixedPoints`, `Subring.fixedPoints_def`, `Subring.mem_fixedPoints`: the subring of elements fixed under a `MulSemiringAction`.
- `MvPolynomial.mulSemiringAction`, `MvPolynomial.smulCommClass`, `MvPolynomial.smul_def`, `MvPolynomial.smul_X`, `MvPolynomial.smul_C`, `MvPolynomial.mem_fixedPoints_iff`, `MvPolynomial.aeval_smul`, `MvPolynomial.mem_zeroLocus_map_fixedPoints_smul_iff`: the `MulSemiringAction` on `MvPolynomial σ R` induced by `[MulAction M σ]` and `G`-stability of zero loci of invariant-generated ideals.
- `MvPolynomial.reynoldsAvg`, `MvPolynomial.reynoldsAvg_def`, `MvPolynomial.reynoldsAvg_apply`, `MvPolynomial.reynoldsAvg_mem_fixedPoints`, `MvPolynomial.reynoldsAvg_of_mem_fixedPoints`, `MvPolynomial.reynoldsAvg_idempotent`, `MvPolynomial.reynoldsAvg_mul_left_of_mem_fixedPoints`, `MvPolynomial.reynoldsAvg_mul_right_of_mem_fixedPoints`: the Reynolds averaging operator, idempotent projection onto `Subring.fixedPoints G (MvPolynomial σ k)`, and `R`-bilinearity.
- `MvPolynomial.reynoldsAvg_mem_of_mem_map_fixedPoints`, `MvPolynomial.mem_of_mem_map_fixedPoints_of_mem_fixedPoints`, `MvPolynomial.comap_subtype_map_fixedPoints_eq`, `MvPolynomial.comap_subtype_radical_map_fixedPoints_eq`: Reynolds contraction of extended ideals and radicals in non-modular characteristic.
- `MvPolynomial.mem_radical_of_forall_aeval_eq_zero_of_mem_fixedPoints`, `MvPolynomial.exists_pow_mem_of_forall_aeval_eq_zero_of_mem_fixedPoints`, `MvPolynomial.comap_subtype_vanishingIdeal_zeroLocus_fixedPoints`, `MvPolynomial.zeroLocus_map_fixedPoints_eq_empty_iff`, `MvPolynomial.one_mem_iff_zeroLocus_map_fixedPoints_eq_empty`: the strong and weak Invariant Nullstellensatz over algebraically closed extensions `K / k`.
- `MvPolynomial.reynoldsAvg_X_zero_rat`, `MvPolynomial.reynoldsAvg_X_zero_add_X_one_rat`, `MvPolynomial.card_perm_fin_two_zmod_two_eq_zero`, `MvPolynomial.X_zero_add_X_one_mem_fixedPoints_zmod_two`, `MvPolynomial.reynoldsAvg_X_zero_add_X_one_zmod_two_eq_zero`, `MvPolynomial.reynoldsAvg_X_zero_add_X_one_zmod_two_ne_self`, `MvPolynomial.not_exists_equivariant_addMonoidHom_retraction_zmod_two`: non-modular benchmark over `ℚ` and modular-characteristic sharpness witnesses for `S₂` acting on `Fin 2` over `ZMod 2`.

**Literature-linked results**

- *theorem, exact match* — Idempotent `k[X]^G`-linear projection and ideal contraction `(I · k[X]) ∩ k[X]^G = I` of `reynoldsAvg` when `|G| ∈ kˣ`, weak and strong Hilbert Invariant Nullstellensatz over algebraically closed extensions, and modular-characteristic sharpness over `𝔽₂`. (33 declarations; Derksen & Kemper 2002; Eisenbud 1995; Cox, Little & O'Shea 2007; Atiyah & Macdonald 1969)

**Sources**: [Derksen & Kemper 2002](https://doi.org/10.1007/978-3-662-04958-7), *Computational Invariant Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*


### Quasi-Anisotropic Forms, Laksov's $K$-Nullstellensatz, and $K$-Radical Ideals

`PaperLib.RingTheory.Nullstellensatz.Laksov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Nullstellensatz/Laksov.lean) · 52 public theorems · 7 definitions · 814 lines

This module extends `PaperLib.RingTheory.Nullstellensatz.{Rabinowitsch, Anisotropic}` with Laksov's $K$-Nullstellensatz (1987) and the Adkins–Gianni–Tognoli characterization of $K$-radical ideals (1978), valid over an arbitrary field $K$ (finite or infinite, algebraically closed or not).

**Main declarations**

- `MvPolynomial.IsQuasiAnisotropicAt`, `MvPolynomial.IsQuasiAnisotropic`: polynomials whose zeros force a distinguished coordinate (or the last coordinate `Fin.last m`) to vanish, together with implications from `MvPolynomial.IsAnisotropic`, nonvanishing, multiplication by powers of the distinguished variable, and equivalence invariance under `MvPolynomial.rename`.
- `MvPolynomial.linearSubstLast`, `MvPolynomial.isHomogeneous_linearSubstLast`, `MvPolynomial.IsQuasiAnisotropic.linearSubstLast`, `MvPolynomial.aeval_linearSubstLast`: linear substitution in the non-distinguished variables preserving homogeneity and quasi-anisotropy.
- `MvPolynomial.homogenizeLast`, `MvPolynomial.isHomogeneous_homogenizeLast`, `MvPolynomial.aeval_homogenizeLast_snoc_mul`, `MvPolynomial.isQuasiAnisotropic_homogenizeLast_of_forall_eval_ne_zero`: degree-`d` homogenization in the last variable, division-free evaluation identity over arbitrary commutative algebras, and quasi-anisotropy of homogenizations of rootless polynomials over fields.
- `MvPolynomial.kRadicalSet`, `MvPolynomial.mem_kRadicalSet_iff`, `MvPolynomial.mem_kRadicalSet_iff_pos_deg`, `MvPolynomial.vanishingIdeal_zeroLocus_eq_kRadicalSet`: Laksov's $K$-radical set and $K$-Nullstellensatz over arbitrary fields and finite variable sets.
- `MvPolynomial.kRadical`, `MvPolynomial.vanishingIdeal_zeroLocus_eq_kRadical`, `MvPolynomial.kRadical_idem`, `MvPolynomial.zeroLocus_kRadical`, `MvPolynomial.kRadical_eq_radical_of_isAlgClosed`, `MvPolynomial.kRadical_eq_realRadical_of_isRealClosed`: the bundled $K$-radical ideal and its specializations to algebraically closed and real closed fields.
- `MvPolynomial.IsKRadical`, `MvPolynomial.isKRadical_vanishingIdeal`, `MvPolynomial.isKRadical_iff_kRadical_eq_self`, `MvPolynomial.isKRadical_iff_isRadical_of_isAlgClosed`, `MvPolynomial.isKRadical_iff_isReal_of_isRealClosed`, `MvPolynomial.isKRadical_map_renameEquiv_iff`: Adkins–Gianni–Tognoli $K$-radical ideals.
- `MvPolynomial.isQuasiAnisotropic_not_isAnisotropic_real_fin_three`, `MvPolynomial.kRadical_span_X_sq_sub_two_eq_top_rat`: separating witnesses showing that quasi-anisotropy is strictly weaker than anisotropy over `ℝ` and that `Ideal.IsRadical` is strictly weaker than `MvPolynomial.IsKRadical` over `ℚ`.

**Literature-linked results**

- *theorem, close match* — Laksov's `K`-Nullstellensatz `I(V_K(I)) = kRadical I` over arbitrary fields `K`, idempotence and `K`-radical characterization of vanishing ideals, and specialization to `I.radical` (`IsAlgClosed K`) and `realRadical` (`IsRealClosed K`). (52 declarations; Bochnak, Coste & Roy 1998; Dubois 1970; Lasserre, Laurent & Rostalski 2007; Eisenbud 1995)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Dubois 1970](https://doi.org/10.1007/bf02589551), *A nullstellensatz for ordered fields*; [Lasserre, Laurent & Rostalski 2007](https://doi.org/10.1007/s10208-007-9004-y), *Semidefinite Characterization and Computation of Zero-Dimensional Real Radical Ideals*


### Alon--Paran Weak and Strong Quaternionic Nullstellensatz

`PaperLib.RingTheory.Nullstellensatz.Quaternionic.AlonParan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Nullstellensatz/Quaternionic/AlonParan.lean) · 5 public theorems · 1 definitions · 982 lines

This module establishes the Alon--Paran weak and strong Nullstellensätze over Hamilton's real quaternions `ℍ[ℝ]` for polynomial rings `AddMonoidAlgebra ℍ[ℝ] (σ →₀ ℕ)` in finitely many central indeterminates:

- **Weak Nullstellensatz**: for finite `σ` and any left ideal `I`, the commuting zero locus `commZeroLocus ℍ[ℝ] I` is empty if and only if `I = ⊤` (`AddMonoidAlgebra.commZeroLocus_eq_empty_iff_eq_top_quaternion`, `AddMonoidAlgebra.commZeroLocus_nonempty_iff_ne_top_quaternion`).
- **Singleton maximal left ideals**: at any commuting point `p ∈ commPointSet ℍ[ℝ] σ`, the vanishing left ideal `commVanishingIdeal {p}` is maximal (`AddMonoidAlgebra.isMaximal_commVanishingIdeal_singleton_quaternion`).
- **Strong Nullstellensatz**: for finite `σ` and any left ideal `I`, the left radical `I.leftRadical` equals the commuting vanishing left ideal `commVanishingIdeal (commZeroLocus ℍ[ℝ] I)` (`AddMonoidAlgebra.leftRadical_eq_commVanishingIdeal`, `AddMonoidAlgebra.commVanishingIdeal_commZeroLocus_eq_leftRadical`).

**Main declarations**

- `AddMonoidAlgebra.commZeroLocus_eq_empty_iff_eq_top_quaternion`, `AddMonoidAlgebra.commZeroLocus_nonempty_iff_ne_top_quaternion`: Alon--Paran weak quaternionic Nullstellensatz.
- `AddMonoidAlgebra.isMaximal_commVanishingIdeal_singleton_quaternion`: maximality of singleton commuting vanishing left ideals in `AddMonoidAlgebra ℍ[ℝ] (σ →₀ ℕ)`.
- `AddMonoidAlgebra.leftRadical_eq_commVanishingIdeal`, `AddMonoidAlgebra.commVanishingIdeal_commZeroLocus_eq_leftRadical`: Alon--Paran strong quaternionic Nullstellensatz.

**Literature-linked results**

- *theorem, close match* — Weak and strong quaternionic Nullstellensatz (`commZeroLocus ℍ[ℝ] I = ∅ ↔ I = ⊤` and `commVanishingIdeal (commZeroLocus ℍ[ℝ] I) = I.leftRadical`) and maximality of singleton commuting vanishing left ideals in `ℍ[ℝ][X_σ]`, extending division-ring and quaternionic polynomial zero theory. (5 declarations; Gordon & Motzkin 1965; Niven 1941; Gentili & Struppa 2007; Voight 2021)

**Sources**: [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Gordon & Motzkin 1965](https://doi.org/10.1090/s0002-9947-1965-0195853-2), *On the Zeros of Polynomials over Division Rings*; [Niven 1941](https://doi.org/10.1080/00029890.1941.11991158), *Equations in Quaternions*; [Gentili & Struppa 2007](https://doi.org/10.1016/j.aim.2007.05.010), *A new theory of regular functions of a quaternionic variable*


### Complexification Matrix Representations, Central Evaluation, and Quaternionic Left Ideals

`PaperLib.RingTheory.Nullstellensatz.Quaternionic.MatrixEval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Nullstellensatz/Quaternionic/MatrixEval.lean) · 25 public theorems · 9 definitions · 921 lines

This module develops the matrix-algebraic and evaluation machinery underlying the Alon--Paran weak and strong quaternionic Nullstellensätze over `AddMonoidAlgebra ℍ[ℝ] (σ →₀ ℕ)`:

- **Complexification splitting `ℍ[ℂ] ≃ₐ[ℂ] M₂(ℂ)`**: `Quaternion.complexQuaternionEquivMatrix`, matching `Quaternion.toComplexMatrix` on `Quaternion.toComplex`.
- **Proper left ideals of $2 \times 2$ matrix algebras**: `Matrix.exists_mulVec_eq_zero_and_ne_zero_of_ne_top` and `Matrix.exists_mulVec_eq_zero_of_ne_top`.
- **Central-variable evaluation homomorphisms and `SU(2)` point extraction**: `AddMonoidAlgebra.centralPolyAlgHom`, `AddMonoidAlgebra.evalQuaternion`, `AddMonoidAlgebra.evalToComplexMatrix`, `AddMonoidAlgebra.ker_evalQuaternion_le_of_comap`, `AddMonoidAlgebra.ker_evalToComplexMatrix_le_of_comap`, and `AddMonoidAlgebra.exists_commPointSet_commEval_eq_zero_iff_mulVec_eq_zero`.
- **Left ideals of quaternion algebras over fields of characteristic `≠ 2`**: `Quaternion.finrank_quaternion_eq_four`, `Quaternion.finrank_leftIdeal_le_two`, `Quaternion.finrank_leftIdeal_eq_two_of_ne_bot`, `Quaternion.isMaximal_of_isCompletelyPrimeLeft`, and `Quaternion.normSq_smul_add_smul_eq_zero_of_add`.

**Main declarations**

- `Quaternion.complexQuaternionEquivMatrix`, `Quaternion.complexQuaternionEquivMatrix_toComplex`: explicit splitting `ℍ[ℂ] ≃ₐ[ℂ] Matrix (Fin 2) (Fin 2) ℂ` extending `toComplexMatrix`.
- `Matrix.exists_mulVec_eq_zero_and_ne_zero_of_ne_top`, `Matrix.exists_mulVec_eq_zero_of_ne_top`: common column-vector annihilation for proper left ideals of `M₂(K)`.
- `AddMonoidAlgebra.centralPolyAlgHom`, `AddMonoidAlgebra.centralPolyAlgHom_mem_center`, `AddMonoidAlgebra.exists_coordMvPoly_eq_sum_centralPolyAlgHom_mul`: canonical central inclusion `MvPolynomial σ ℝ →ₐ[ℝ] AddMonoidAlgebra ℍ[ℝ] (σ →₀ ℕ)` and finite basis decomposition.
- `AddMonoidAlgebra.evalQuaternion`, `AddMonoidAlgebra.evalToComplexMatrix`, `AddMonoidAlgebra.ker_evalQuaternion_le_of_comap`, `AddMonoidAlgebra.ker_evalToComplexMatrix_le_of_comap`, `AddMonoidAlgebra.commEval_coe_eq_evalQuaternion`: central-variable evaluation homomorphisms into `ℍ[R]` and `M₂(ℂ)`, left-ideal kernel containment, and real specialization compatibility.
- `AddMonoidAlgebra.exists_commPointSet_commEval_eq_zero_iff_mulVec_eq_zero`: `SU(2)` point extraction equating commuting quaternionic vanishing with matrix column annihilation.
- `Quaternion.finrank_quaternion_eq_four`, `Quaternion.finrank_leftIdeal_le_two`, `Quaternion.finrank_leftIdeal_eq_two_of_ne_bot`, `Quaternion.isMaximal_of_isCompletelyPrimeLeft`, `Quaternion.normSq_smul_add_smul_eq_zero_of_add`: reduced-norm isotropy, dimension bounds, and maximality of completely prime left ideals in `ℍ[K]`.

**Literature-linked results**

- *theorem, close match* — Common column-kernel vectors for proper left ideals of `M₂(K)`, `SU(2)` point extraction relating commuting `ℍ[ℝ]`-vanishing to `M₂(ℂ)` column annihilation, and dimension/maximality properties of nonzero proper left ideals in `ℍ[K]`. (25 declarations; Voight 2021; Lam 2001; Gordon & Motzkin 1965; Niven 1941)

**Sources**: [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Gordon & Motzkin 1965](https://doi.org/10.1090/s0002-9947-1965-0195853-2), *On the Zeros of Polynomials over Division Rings*; [Niven 1941](https://doi.org/10.1080/00029890.1941.11991158), *Equations in Quaternions*


### Affine Zero Loci, Zariski's Lemma, and Rabinowitsch's Trick

`PaperLib.RingTheory.Nullstellensatz.Rabinowitsch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Nullstellensatz/Rabinowitsch.lean) · 68 public theorems · 8 definitions · 894 lines

This module develops the lattice and coordinate-transport calculus of affine polynomial zero loci and vanishing ideals, records the maximal-contraction, integral, module-finite, and algebraic residue-field forms of Zariski's lemma for maximal ideals of multivariate polynomial rings, and formalizes Rabinowitsch's localization trick over arbitrary commutative rings and extension fields together with the maximal-ideal and radical-variety bijections over algebraically closed fields.

**Main declarations**

- `MvPolynomial.zeroLocus_radical`, `MvPolynomial.zeroLocus_pow`: radical and power invariance of affine zero loci (complementing the lattice and union identities `MvPolynomial.zeroLocus_sup`, `MvPolynomial.zeroLocus_iSup`, `MvPolynomial.zeroLocus_sSup`, `MvPolynomial.zeroLocus_mul`, `MvPolynomial.zeroLocus_inf`, and `MvPolynomial.vanishingIdeal_union` from `PaperLib.Geometry.RealAlgebraic.AlgebraicSet`).
- `MvPolynomial.algHomQuotientEquivZeroLocus`: bijection `((MvPolynomial σ k ⧸ I) →ₐ[k] K) ≃ zeroLocus K I`.
- `MvPolynomial.affineCoordAlgEquiv`, `MvPolynomial.aeval_affineCoordAlgEquiv`, `MvPolynomial.mem_zeroLocus_map_algEquiv_iff`, `MvPolynomial.zeroLocus_map_algEquiv_eq_preimage`, `MvPolynomial.zeroLocus_map_algEquiv_eq_image`, `MvPolynomial.zeroLocusMapAlgEquiv`, `MvPolynomial.zeroLocus_map_algEquiv_nonempty_iff`: coordinate pullback and zero-locus transport.
- `MvPolynomial.quotient_isIntegral_of_isMaximal`, `MvPolynomial.quotient_finite_of_isMaximal`, `MvPolynomial.isMaximal_comap_C_of_isMaximal`, `MvPolynomial.quotient_isAlgebraic_of_isMaximal`: Zariski's lemma, maximal contraction, and Artin--Tate finiteness.
- `MvPolynomial.rabinowitschPoly`, `MvPolynomial.rabinowitschIdeal`, `MvPolynomial.one_mem_rabinowitschIdeal_iff_mem_radical`, `MvPolynomial.rabinowitschIdeal_eq_top_iff_mem_radical`: Rabinowitsch ideal and radical criterion.
- `MvPolynomial.zeroLocusRabinowitschEquiv`, `MvPolynomial.zeroLocus_rabinowitschIdeal_eq_empty_iff_mem_vanishingIdeal`: punctured zero-locus fiber equivalence.
- `MvPolynomial.one_mem_iff_zeroLocus_eq_empty`, `MvPolynomial.zeroLocus_nonempty_iff_ne_top`, `MvPolynomial.zeroLocus_nonempty_iff_one_notMem`, `MvPolynomial.vanishingIdeal_zeroLocus_eq_radical_of_option_weak`, `MvPolynomial.forall_fin_zeroLocus_eq_empty_iff_eq_top_iff_vanishingIdeal_eq_radical`: weak Nullstellensatz corollaries and weak-strong equivalence.
- `MvPolynomial.vanishingIdeal_singleton_eq_span_X_sub_C`, `MvPolynomial.zeroLocus_span_X_sub_C`, `MvPolynomial.zeroLocus_vanishingIdeal_singleton`, `MvPolynomial.pointEquivMaximalIdeal`, `MvPolynomial.vanishingIdeal_isRadical`, `MvPolynomial.zeroLocus_vanishingIdeal_zeroLocus`, `MvPolynomial.radicalIdealOrderIsoAlgebraicSet`: maximal-ideal and radical-variety bijections.
- `MvPolynomial.rabinowitschIdeal_span_X_zero_sq_X_zero_eq_top`, `MvPolynomial.rabinowitschIdeal_span_X_zero_sq_one_ne_top`, `MvPolynomial.span_X_zero_sq_add_one_ne_top_and_zeroLocus_rat_eq_empty`, `MvPolynomial.vanishingIdeal_zeroLocus_span_X_zero_sq_add_one_eq_top_rat`, `MvPolynomial.radical_lt_vanishingIdeal_zeroLocus_span_X_zero_sq_add_one_rat`: sharpness witnesses over `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Zariski's Lemma: for any maximal ideal `𝔪` of `MvPolynomial σ k` (`σ` finite), `k[X_σ] ⧸ 𝔪` is a module-finite algebraic field extension of `k` and `𝔪 ∩ k` is maximal. (4 declarations; Atiyah & Macdonald 1969; Matsumura 1987; Eisenbud 1995; Lang 2002)
- *theorem, exact match* — Rabinowitsch's localization trick (`1 ∈ ⟨I, 1 - Y · f⟩ ↔ f ∈ I.radical`) and punctured zero-locus emptiness criterion. (21 declarations; Rabinowitsch 1930; Eisenbud 1995; Atiyah & Macdonald 1969; Cox, Little & O'Shea 2007)
- *theorem, exact match* — Equivalence of weak and strong Hilbert Nullstellensatz and the maximal-ideal and radical-variety bijections over algebraically closed fields. (43 declarations; Eisenbud 1995; Matsumura 1987; Atiyah & Macdonald 1969; Lang 2002)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Rabinowitsch 1930](https://doi.org/10.1007/bf01782361), *Zum Hilbertschen Nullstellensatz*; [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*


### Zero-Dimensional Polynomial Ideals, Seidenberg's Lemma, and Hillar--Windfeldt Criterion

`PaperLib.RingTheory.Nullstellensatz.ZeroDimensional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Nullstellensatz/ZeroDimensional.lean) · 24 public theorems · 0 definitions · 763 lines

This module develops zero-dimensional multivariate polynomial ideals over fields and extensions: the splitting-product Nullstellensatz by Lagrange interpolation, Seidenberg's lemma on radicality from univariate separable polynomials in every variable, Dedekind's bound from linear independence of evaluations, the Hillar--Windfeldt (2008) Lemma 2.1 radicality and dimension-cardinality criterion together with its Gröbner / standard-monomial specialization, and concrete witnesses.

**Main declarations**

- `Ideal.vanishingIdeal_zeroLocus_eq_self_of_forall_prod_X_sub_C_mem`, `Ideal.isRadical_of_forall_prod_X_sub_C_mem`
- `Ideal.isRadical_of_forall_exists_separable_mem`, `MvPolynomial.vanishingIdeal_zeroLocus_eq_self_of_forall_exists_separable_mem`
- `MvPolynomial.linearIndependent_eval_zeroLocus`, `MvPolynomial.finite_zeroLocus_of_finite`, `MvPolynomial.natCard_zeroLocus_le_finrank_quotient`
- `MvPolynomial.isRadical_of_finrank_quotient_le_card`, `MvPolynomial.zeroLocus_eq_of_finrank_quotient_le_card`, `MvPolynomial.natCard_zeroLocus_eq_finrank_of_finrank_quotient_le_card`
- `MonomialOrder.IsGroebnerBasis.finite_quotient`, `MonomialOrder.IsGroebnerBasis.finrank_quotient_eq_natCard_standardMonomials`, `MvPolynomial.finite_quotient_of_finite_standardMonomials`, `MvPolynomial.finrank_quotient_eq_natCard_standardMonomials`, `MvPolynomial.isRadical_of_natCard_standardMonomials_le_card`, `MvPolynomial.zeroLocus_eq_of_natCard_standardMonomials_le_card`, `MvPolynomial.natCard_zeroLocus_eq_natCard_standardMonomials_of_le_card`

**Literature-linked results**

- *theorem, exact match* — Splitting-product Nullstellensatz and Seidenberg's Lemma (Lemma 92): an ideal containing a univariate separable polynomial in every variable is radical and coincides with the vanishing ideal of its zero locus. (6 declarations; Seidenberg 1974; Cox, Little & O'Shea 2005; Cox, Little & O'Shea 2007)
- *theorem, exact match* — Dedekind's linear-independence bound `|V(I)| ≤ dim_F (F[X]/I)`, Hillar–Windfeldt Lemma 2.1 (`dim_F (F[X]/I) ≤ |Z|` for `Z ⊆ V(I)` implies radicality, `V(I) = Z`, and `|V(I)| = dim_F (F[X]/I)`), and specialization to Gröbner standard monomials. (18 declarations; Hillar & Windfeldt 2007; Buchberger 2005; Cox, Little & O'Shea 2005; Cox, Little & O'Shea 2007)

**Sources**: [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*; [Cox, Little & O'Shea 2005](https://doi.org/10.1007/b138611), *Using Algebraic Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Seidenberg 1974](https://doi.org/10.1090/s0002-9947-1974-0349648-2), *Constructions in Algebra*; [Hillar & Windfeldt 2007](https://doi.org/10.1016/j.jctb.2007.08.004), *Algebraic characterization of uniquely vertex colorable graphs*; [Buchberger 2005](https://doi.org/10.1016/j.jsc.2005.09.007), *Bruno Buchberger’s PhD thesis 1965: An algorithm for finding the basis elements of the residue class ring of a zero dimensional polynomial ideal*


### Zero-Dimensional Polynomial Ideals, Dimension Bounds, and the Eigenvalue Theorem

`PaperLib.RingTheory.Nullstellensatz.ZeroDimensionalExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Nullstellensatz/ZeroDimensionalExt.lean) · 9 public theorems · 1 definitions · 723 lines

This module builds on `MvPolynomial.finiteDimensional_quotient_iff_finite_zeroLocus` in `PaperLib.FieldTheory.IsAlgClosed.Nullstellensatz` to establish the generator-span finiteness criterion, a coordinate-ring dimension lower bound from distinct affine zeros, the Eigenvalue Theorem for multiplication operators, and an eigenvector characterization on transposed multiplication matrices.

**Main declarations**

- `MvPolynomial.finiteDimensional_quotient_span_iff_finite_zeroLocus`: finiteness criterion for an ideal generated by a set of multivariate polynomials.
- `MvPolynomial.finrank_quotient_ge_of_inj_zeroLocus`: if `MvPolynomial σ F ⧸ I` is finite-dimensional over `F` and `x : Fin m → (σ → K)` is injective with range contained in `MvPolynomial.zeroLocus K I`, then `m ≤ Module.finrank F (MvPolynomial σ F ⧸ I)`.
- `MvPolynomial.isRoot_minpoly_lmul_iff`: for a finite-dimensional quotient `A = MvPolynomial σ F ⧸ I` and `f : MvPolynomial σ F`, an element `λ : K` is a root of the minimal polynomial of left multiplication `M_f : A →ₗ[F] A` if and only if `λ = MvPolynomial.aeval x f` for some `x ∈ MvPolynomial.zeroLocus K I`.
- `MvPolynomial.hasEigenvalue_baseChange_lmul_iff`: **Eigenvalue Theorem** — over an algebraically closed extension `K / F`, the eigenvalues of the base-changed multiplication operator `LinearMap.baseChange K M_f` in `K` are precisely the evaluations `MvPolynomial.aeval x f` at points `x ∈ MvPolynomial.zeroLocus K I`.
- `MvPolynomial.hasEigenvalue_lmul_iff`: characterization of eigenvalues of `M_f` in the base field `F` itself.
- `MvPolynomial.basisEvalVec`, `MvPolynomial.basisEvalVec_def`, `MvPolynomial.basisEvalVec_apply`, `MvPolynomial.eigenvector_transpose_toMatrix_lmul`, `MvPolynomial.eq_evalVec_of_eigenvector_transpose`: evaluation vectors on a basis of `MvPolynomial σ F ⧸ I` are nonzero right eigenvectors of the transposed multiplication matrix and are uniquely determined by normalization when the operator has `m` distinct eigenvalues.

**Literature-linked results**

- *theorem, exact match* — Zero-dimensional coordinate-ring finiteness criterion (`dim_F (F[X_σ]/⟨S⟩) < ∞ ↔ |V_K(⟨S⟩)| < ∞`) and lower bound `m ≤ finrank_F (F[X_σ]/I)` from `m` distinct affine zeros. (2 declarations; Cox, Little & O'Shea 2007; Cox, Little & O'Shea 2005; Eisenbud 1995)
- *theorem, exact match* — Eigenvalue Theorem and Stickelberger transposed-matrix eigenvector characterization: eigenvalues of multiplication `M_f` on `F[X_σ]/I` over `K` coincide with evaluations `f(x)` (`x ∈ V_K(I)`), and normalized basis-evaluation vectors are the transposed right eigenvectors. (7 declarations; Cox, Little & O'Shea 2005; Cox, Little & O'Shea 2007)

**Sources**: [Cox, Little & O'Shea 2005](https://doi.org/10.1007/b138611), *Using Algebraic Geometry*; [Cox, Little & O'Shea 2007](https://doi.org/10.1007/978-0-387-35651-8), *Ideals, Varieties, and Algorithms*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


