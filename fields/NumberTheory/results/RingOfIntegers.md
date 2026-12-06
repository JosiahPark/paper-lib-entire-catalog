# Ring Of Integers

Area `PaperLib.NumberTheory.RingOfIntegers` of DeepMind's PaperLib: 3 modules, 198 public theorems, 34 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgebraicIntegers/NewtonSlope` | 97 | Newton Slope Duality, Connected–Étale Splittings, and Dedekind Prime Realizations |
| `MonogenicDedekindCubic/DedekindCubicIndex` | 41 | Reduced Index Forms, Cyclotomic Power Bases, Prime Splitting Obstructions, and Dedekind's Cubic |
| `QuadFormGaussSumInterop/GaussSumGenus` | 60 | Binary Quadratic Form Gram Matrices, Orthogonal Block Gauss Characters, and Mod-p Genus Counts |

### Newton Slope Duality, Connected–Étale Splittings, and Dedekind Prime Realizations

`PaperLib.NumberTheory.RingOfIntegers.AlgebraicIntegers.NewtonSlope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RingOfIntegers/AlgebraicIntegers/NewtonSlope.lean) · 97 public theorems · 27 definitions · 1,099 lines

This module develops the arithmetic theory of $p$-adic Newton slopes and CM conjugation duality inside `namespace PaperLib.NumberTheory.RingOfIntegers`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Slope duality and connected–étale strata (`IsSlopeDuality`)**: for a rational slope function $s : P \to \mathbb{Q}$ and an involution $c : P \to P$ satisfying $s(\nu) \ge 0$ and $s(\nu) + s(c(\nu)) = 1$, the pairwise disjoint partition $P = \mathcal{P}^{\{0\}} \sqcup \mathcal{P}^{(0,1)} \sqcup \mathcal{P}^{\{1\}}$ into étale ($s = 0$), local-local ($0 < s < 1$), and connected-clean ($s = 1$) places, the canonical involutive bijections $\mathcal{P}^{\{0\}} \simeq \mathcal{P}^{\{1\}}$ and $\mathcal{P}^{(0,1)} \simeq \mathcal{P}^{(0,1)}$, the three-factor product, semiring, and $R$-module splittings, characterizations of ordinary, almost-ordinary, and $p$-rank-zero slope profiles, and concrete profiles on `Fin 3`.
2. **Dedekind `HeightOneSpectrum` bridge**: for a Dedekind domain $R$ with an involutive ring automorphism $\sigma : R \simeq+* R$ and $\pi, q \in R$ satisfying $q \ne 0$, $\sigma(q) = q$, and $\pi \cdot \sigma(\pi) = q$, the ideal-multiplicity slope $s_{\pi, q}(\mathfrak{p}) = v_{\mathfrak{p}}(\pi) / v_{\mathfrak{p}}(q)$ on `PrimeDivisor R q` satisfies `IsSlopeDuality` with respect to the conjugation action induced by `IsDedekindDomain.HeightOneSpectrum.equivOfRingEquiv σ` and induces residue ring isomorphisms $R / \mathfrak{p} \simeq+* R / \sigma(\mathfrak{p})$ preserving `Nat.card`.
3. **Gaussian-integer realizations**: in $R = \mathbb{Z}[i]$ (`GaussianInt`) equipped with Mathlib's `starRingAut`, $\pi = 2 + i$ ($q = 5$) yields a nontrivial two-place ordinary slope profile, whereas $\pi = 1 + i$ ($q = 2$) yields an inhabited $p$-rank-zero slope profile of slope $1/2$.

**Main definitions**

- `PaperLib.NumberTheory.RingOfIntegers.IsSlopeDuality`: mixin `Prop` class asserting involutivity of $c : P \to P$, $0 \le s(\nu)$, and $s(\nu) + s(c(\nu)) = 1$.
- `PaperLib.NumberTheory.RingOfIntegers.etalePlaces`, `PaperLib.NumberTheory.RingOfIntegers.localLocalPlaces`, `PaperLib.NumberTheory.RingOfIntegers.connectedCleanPlaces`, `PaperLib.NumberTheory.RingOfIntegers.conjEtaleEquivConnectedClean`, `PaperLib.NumberTheory.RingOfIntegers.conjLocalLocalEquiv`: the three Newton slope strata and CM conjugation equivalences.
- `PaperLib.NumberTheory.RingOfIntegers.IsOrdinarySlope`, `PaperLib.NumberTheory.RingOfIntegers.IsAlmostOrdinarySlope`, `PaperLib.NumberTheory.RingOfIntegers.HasPRankZeroSlope`: ordinary, almost-ordinary, and $p$-rank-zero predicates, with `Fin 3` realizations `almostOrdinaryFinThreeSlope`, `almostOrdinaryFinThreeConj`, and `almostOrdinaryFinThreeDeg`.
- `PaperLib.NumberTheory.RingOfIntegers.connectedEtalePiEquiv`, `PaperLib.NumberTheory.RingOfIntegers.connectedEtaleRingEquiv`, `PaperLib.NumberTheory.RingOfIntegers.connectedEtaleLinearEquiv`: canonical three-factor product, semiring, and $R$-linear decompositions.
- `PaperLib.NumberTheory.RingOfIntegers.PrimeDivisor`, `PaperLib.NumberTheory.RingOfIntegers.PrimeDivisor.conj`, `PaperLib.NumberTheory.RingOfIntegers.PrimeDivisor.elemVal`, `PaperLib.NumberTheory.RingOfIntegers.PrimeDivisor.newtonSlope`, `PaperLib.NumberTheory.RingOfIntegers.PrimeDivisor.quotientConjRingEquiv`: Dedekind `HeightOneSpectrum` prime divisors, ideal-multiplicity slope, and residue ring isomorphism.

**Main results**

- `PaperLib.NumberTheory.RingOfIntegers.disjoint_etalePlaces_localLocalPlaces`, `PaperLib.NumberTheory.RingOfIntegers.disjoint_etalePlaces_connectedCleanPlaces`, `PaperLib.NumberTheory.RingOfIntegers.disjoint_localLocalPlaces_connectedCleanPlaces`, `PaperLib.NumberTheory.RingOfIntegers.etale_union_localLocal_union_clean_eq_univ`: disjointness and covering of $P$ by the three slope strata.
- `PaperLib.NumberTheory.RingOfIntegers.isOrdinarySlope_iff_etale_or_clean`, `PaperLib.NumberTheory.RingOfIntegers.IsAlmostOrdinarySlope.not_isOrdinarySlope`, `PaperLib.NumberTheory.RingOfIntegers.conj_eq_self_of_isAlmostOrdinarySlope`, `PaperLib.NumberTheory.RingOfIntegers.hasPRankZeroSlope_iff_forall_isLocalLocalSlope`: structural characterizations of ordinary, almost-ordinary, and $p$-rank-zero slope profiles.
- `PaperLib.NumberTheory.RingOfIntegers.isSlopeDuality_almostOrdinaryFinThree`, `PaperLib.NumberTheory.RingOfIntegers.isAlmostOrdinarySlope_almostOrdinaryFinThree`, `PaperLib.NumberTheory.RingOfIntegers.hasPRankZeroSlope_const_half`, `PaperLib.NumberTheory.RingOfIntegers.not_isSlopeDuality_const_zero`: concrete `Fin 3` realizations and separation results.
- `PaperLib.NumberTheory.RingOfIntegers.PrimeDivisor.elemVal_add_conj_eq`, `PaperLib.NumberTheory.RingOfIntegers.PrimeDivisor.natCard_quotient_conj`, `PaperLib.NumberTheory.RingOfIntegers.isSlopeDuality_primeDivisor`: Dedekind valuation duality, residue cardinality invariance, and `IsSlopeDuality` realization.
- `PaperLib.NumberTheory.RingOfIntegers.nontrivial_primeDivisor_gaussianInt_five`, `PaperLib.NumberTheory.RingOfIntegers.isOrdinarySlope_gaussianInt_two_add_I`, `PaperLib.NumberTheory.RingOfIntegers.newtonSlope_gaussianInt_one_add_I`, `PaperLib.NumberTheory.RingOfIntegers.hasPRankZeroSlope_gaussianInt_one_add_I`: ordinary and $p$-rank-zero realizations in $\mathbb{Z}[i]$.

**Sources**: [Manin 1963](https://zbmath.org/?q=an%3A0128.15603), *Theory of commutative formal groups over fields of finite characteristic*; [Katz & Mazur 1985](https://doi.org/10.1515/9781400881710), *Arithmetic moduli of elliptic curves*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Reduced Index Forms, Cyclotomic Power Bases, Prime Splitting Obstructions, and Dedekind's Cubic

`PaperLib.NumberTheory.RingOfIntegers.MonogenicDedekindCubic.DedekindCubicIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RingOfIntegers/MonogenicDedekindCubic/DedekindCubicIndex.lean) · 41 public theorems · 3 definitions · 1,125 lines

This module develops the algebraic index-form theory of monogenic rings of integers, establishes the cyclotomic power basis and coprime discriminant compositum theorems, proves the prime splitting common-index-divisor obstruction for reduced index forms, and applies it to Dedekind's 1878 non-monogenic cubic field $\mathbb{Q}(\theta)$ with $\theta^3 - \theta^2 - 2\theta - 8 = 0$. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.NumberTheory.RingOfIntegers.reducedIndexFormPoly`: the reduced $(n - 1)$-variable index form polynomial $I_b^{\mathrm{red}} \in \mathbb{Z}[X_0, \ldots, X_{n-2}]$ attached to a $\mathbb{Z}$-basis $b = (b_0, \ldots, b_{n-1})$ of a commutative ring $O$, obtained by setting $X_0 \mapsto 0$ and $X_{j+1} \mapsto X_j$ in `PaperLib.NumberField.indexFormPoly b`.
- `PaperLib.NumberTheory.RingOfIntegers.dedekindCubicPoly`: Dedekind's defining cubic polynomial $X^3 - X^2 - 2X - 8 \in \mathbb{Z}[X]$.
- `PaperLib.NumberTheory.RingOfIntegers.dedekindCubicBasis`: the integral basis $(1, \theta, (\theta^2 - \theta)/2)$ of Dedekind's cubic field $\mathbb{Q}(\theta)$.

**Main results**

- `PaperLib.NumberTheory.RingOfIntegers.isHomogeneous_reducedIndexFormPoly`, `PaperLib.NumberTheory.RingOfIntegers.discr_powerTuple_eq_reducedIndexFormPoly_sq_mul_discr`, `PaperLib.NumberTheory.RingOfIntegers.index_eq_natAbs_eval_reducedIndexFormPoly`, `PaperLib.NumberTheory.RingOfIntegers.isMonogenic_iff_exists_reducedIndexFormPoly_natAbs_eq_one`, `PaperLib.NumberTheory.RingOfIntegers.monogenicIndexForm_homogeneousDeg_nChoose2`: homogeneity of degree $n(n - 1)/2$, Hensel's discriminant factorization, the index identity, and the $|I_b^{\mathrm{red}}(y)| = 1$ monogenicity criterion.
- `PaperLib.NumberTheory.RingOfIntegers.cyclotomic_primePow_norm_zeta_sub_one`, `PaperLib.NumberTheory.RingOfIntegers.cyclotomic_coprime_discr_compositum`, `PaperLib.NumberTheory.RingOfIntegers.cyclotomicRingOfIntegers_zetaPowerBasis`: prime-power and composite norms of $\zeta_m - 1$, coprime discriminant compositum, and the explicit $\mathbb{Z}$-power basis $\mathcal{O}_K = \mathbb{Z}[\zeta_m]$ for every $m \ge 1$.
- `PaperLib.NumberTheory.RingOfIntegers.ncard_monicIrreduciblesOfDegree_one_zmod`, `PaperLib.NumberTheory.RingOfIntegers.primeSplitting_inertiaDeg_obstruction_not_monogenic`, `PaperLib.NumberTheory.RingOfIntegers.primeSplitting_degreeOne_obstruction_not_monogenic`: the Kummer--Dedekind prime-splitting obstruction forcing $p$ to be a common index divisor and to divide every value of $I_b^{\mathrm{red}}$.
- `PaperLib.NumberTheory.RingOfIntegers.reducedIndexFormPoly_eq_binaryCubic_of_dedekindBasis`, `PaperLib.NumberTheory.RingOfIntegers.dedekindCubic_x3SubX2Sub2XSub8_nonmonogenic`, `PaperLib.NumberTheory.RingOfIntegers.dedekindCubic_theta_index_and_exponent`: explicit binary cubic index form $2x_1^3 - x_1^2 x_2 - x_1 x_2^2 - 2x_2^3$, complete splitting of $2$ into $3 > 2$ primes of residue degree $1$, common index divisor $2$, and non-monogenicity of Dedekind's cubic field.
- `PaperLib.NumberTheory.RingOfIntegers.exists_nonmonogenic_dedekindCubicField`, `PaperLib.NumberTheory.RingOfIntegers.isMonogenic_cyclotomicField_fifteen`, `PaperLib.NumberTheory.RingOfIntegers.exists_monogenic_cubic23Field`: concrete existence and monogenicity/non-monogenicity witnesses.

**Sources**: [Gaál 2019](https://doi.org/10.1007/978-3-030-23865-0), *Diophantine Equations and Power Integral Bases*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Binary Quadratic Form Gram Matrices, Orthogonal Block Gauss Characters, and Mod-p Genus Counts

`PaperLib.NumberTheory.RingOfIntegers.QuadFormGaussSumInterop.GaussSumGenus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RingOfIntegers/QuadFormGaussSumInterop/GaussSumGenus.lean) · 60 public theorems · 4 definitions · 1,011 lines

This module bridges integral binary quadratic forms (`TauCeti.BinaryQuadraticForm`) with the finite-field symmetric-matrix Gauss sum, punctured Galois sum, and affine-shift fiber count framework (`PaperLib.NumberTheory.GaussSum.QuadraticForm`), verified unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.NumberTheory.RingOfIntegers.GaussSumGenus.gramMatrixTwo`: integral twice-Gram matrix `!![2 * f.a, f.b; f.b, 2 * f.c]` over any commutative ring `R`, avoiding division by `2`.
- `PaperLib.NumberTheory.RingOfIntegers.GaussSumGenus.gramMatrix`: field Gram matrix `!![f.a, 2⁻¹ * f.b; 2⁻¹ * f.b, f.c]` over any field `F`.
- `PaperLib.NumberTheory.RingOfIntegers.GaussSumGenus.gramMatrixMod`: prime-field reduction modulo `p` of an integral binary quadratic form's Gram matrix over `ZMod p`.
- `PaperLib.NumberTheory.RingOfIntegers.GaussSumGenus.modRepCount`: number of pairs `v : Fin 2 → ZMod p` representing `t : ZMod p` by an integral binary quadratic form `f` mod `p`.

**Main results**

- `det_gramMatrixTwo`, `dotProduct_gramMatrixTwo_mulVec`, `gramMatrixTwo_smul`, `gramMatrixTwo_map`, `two_smul_gramMatrix`, `det_gramMatrix`, `gramMatrix_smul`, `gramMatrix_reflected`: algebraic, congruence, reflection, and base-change identities for twice-Gram and field Gram matrices.
- `det_gramMatrixMod_ne_zero_iff`, `rank_gramMatrixMod_eq_two_of_not_dvd`, `rank_gramMatrixMod_eq_zero_iff`, `rank_gramMatrixMod_eq_one_of_dvd_of_not_dvd_content`, `diagQuadChar_gramMatrixMod_eq_legendreSym`: rank stratification and diagonal quadratic character of `gramMatrixMod p f`.
- `diagQuadChar_multiplicative_orthSum`, `diagQuadChar_gramMatrixMod_orthSum`: orthogonal block multiplicativity of `Matrix.IsSymm.diagQuadChar` for arbitrary finite index types and ranks over any odd finite field.
- `puncturedQuadGaussSum_congr_isUnit`, `sum_stdAddChar_binaryForm_eq_legendreSym_mul`, `binaryForm_puncturedGaussSum_evaluation`, `binaryForm_puncturedGaussSum_of_dvd_discrim_of_not_dvd_content`: congruence invariance, exact nondegenerate evaluation, and rank-`1` vanishing of punctured binary quadratic Gauss sums.
- `modRepCount_smul`, `modRepCount_reflected`, `modRepCount_eq_of_not_dvd_discrim`, `countAffineShift_gramMatrixMod_eq_modRepCount`, `modRepCount_eq_of_discrim_eq`, `puncturedQuadGaussSum_eq_of_discrim_eq`: exact mod-`p` representation counts, affine-shift fiber bridge, and genus-level invariance modulo odd primes.

**Sources**: [Cox 2013](https://doi.org/10.1002/9781118400722), *Primes of the Form x^2 + ny^2*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*


