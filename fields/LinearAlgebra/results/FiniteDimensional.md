# Finite Dimensional

Area `PaperLib.LinearAlgebra.FiniteDimensional` of DeepMind's PaperLib: 25 modules, 663 public theorems, 66 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineFlat` | 74 | Affine Flats, Point–Flat Variance, and Incidence Bounds |
| `ChowdhuryPatkos` | 20 | The Chowdhury–Patkós Subspace Co-Shadow Theorem and Subspace Lovász Shadow Bound |
| `ComplementBijection` | 4 | Complement Bijections in Finite Grassmannians |
| `GaussianBinomial` | 23 | Gaussian Binomial Coefficients |
| `GaussianBinomialBounds` | 29 | Analytic Bounds and Asymptotics for Gaussian Binomial Coefficients |
| `GaussianBinomialInt` | 20 | Integer-Indexed Gaussian Binomial Coefficients and $q$-Chu--Vandermonde |
| `GaussianInversion` | 27 | Gaussian Binomial Absorption, Cauchy's Identity, Möbius Inversion, and Landsberg's Identity |
| `GeneralPositionMap` | 16 | Subspace Union Avoidance and General-Position Linear Maps |
| `GrassmannAdjacency` | 22 | Spectral Theory of the Grassmann Adjacency Operator and Grassmann Poincaré Inequality |
| `GrassmannBooleanBase` | 2 | Base Case and Witnesses for Degree-1 Boolean Functions on the Binary Grassmann Scheme |
| `GrassmannDegreeOne` | 1 | Classification of Degree-1 Boolean Functions on the Binary Grassmann Scheme |
| `GrassmannDuality` | 36 | Point and Hyperplane Indicators and Projective Duality on the Grassmann Scheme |
| `GrassmannScheme` | 67 | The Grassmann Scheme: Incidence Operators, Harmonic Decomposition, and $q$-Kneser Eigenvalues |
| `Hsieh` | 35 | Hsieh's $q$-Erdős–Ko–Rado Theorem and Spectral Equality Rigidity for Subspace Families |
| `HsiehMiddle` | 19 | Middle-Dimension Rigidity and Full Equality Classification for Hsieh's $q$-Erdős–Ko–Rado Theorem |
| `MatrixRankCount` | 48 | Matrix Rank Enumeration over Finite Fields and Cauchy $q$-Binomial Identities |
| `QBinomComposition` | 28 | Weighted Composition Expansion of Gaussian Binomial Coefficients |
| `QBinomialInversion` | 15 | Gaussian Binomial Inversion and Projective Spanning Subset Enumeration |
| `RealGaussianBinomial` | 28 | Real-Variable Gaussian Binomial Coefficients |
| `RowSpaceCount` | 15 | Finite-Field Matrix Row-Space Fibers, Row-Extension Enumeration, and Vector Avoidance |
| `SubspaceCount` | 22 | Subspace Intersection Existence and Enumeration over Division Rings |
| `SubspaceCovering` | 31 | Linear Coverings and Subspace Avoidance |
| `SubspaceMobius` | 14 | Cauchy $q$-Binomial Product Identity, Subspace Lattice Möbius Function, and Hall Radical Vanishing |
| `SubspaceMobiusExt` | 15 | Möbius Inversion on Finite-Dimensional Subspace Lattices |
| `ZeroPadding` | 52 | Zero-Padding Dimension Augmentation |

### Affine Flats, Point–Flat Variance, and Incidence Bounds

`PaperLib.LinearAlgebra.FiniteDimensional.AffineFlat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteDimensional/AffineFlat.lean) · 74 public theorems · 10 definitions · 1,351 lines

This module develops the theory and enumeration of affine $k$-flats in vector spaces over division rings, exact first and second central moments of point–flat incidences over finite division rings, Haemers' point–flat incidence upper bounds, finite Cantelli lower-tail inequalities, and Lund–Saraf upper bounds on poor flats and hyperplanes.

**Main declarations**

- `AffineSubspace.IsFlatOfDim`, `AffineSubspace.isFlatOfDim_def`, `AffineSubspace.isFlatOfDim_iff`, `AffineSubspace.isFlatOfDim_mk'`, `AffineSubspace.isFlatOfDim_iff_exists_mk'`, `AffineSubspace.eq_or_disjoint_of_direction_eq`, `AffineSubspace.IsFlatOfDim.le_finrank`, `AffineSubspace.not_isFlatOfDim_of_finrank_lt`, `AffineSubspace.IsFlatOfDim.le_of_le`, `AffineSubspace.IsFlatOfDim.eq_of_le`: affine $k$-flats over a division ring, translate characterizations, parallel-flat dichotomy, and dimension bounds.
- `AffineSubspace.flatWithDirectionEquivQuotient`, `AffineSubspace.flatThroughPointEquivSubmodule`: canonical bijections between parallel flats and quotient spaces $V \mathbin{/} W$, and between $k$-flats through $p$ and $k$-dimensional subspaces.
- `AffineSubspace.flatFinset`, `AffineSubspace.flatPointCount`, `AffineSubspace.card_flatFinset`, `AffineSubspace.natCard_isFlatOfDim`, `AffineSubspace.card_filter_mem_flatFinset`, `AffineSubspace.natCard_isFlatOfDim_and_mem`, `AffineSubspace.card_filter_mem_and_mem_flatFinset`, `AffineSubspace.card_filter_mem_and_mem_flatFinset_zero`, `AffineSubspace.natCard_isFlatOfDim_and_mem_and_mem`, `AffineSubspace.natCard_isFlatOfDim_zero_and_mem_and_mem`: enumeration of $k$-flats, point counts, point-degrees, and distinct-pair codegrees over finite division rings.
- `AffineSubspace.pointFlatIncidences`, `AffineSubspace.IsRichFlat`, `AffineSubspace.IsPoorFlat`, `AffineSubspace.richFlatFinset`, `AffineSubspace.poorFlatFinset`, `AffineSubspace.sum_flatFinset_flatPointCount_sub_sq`, `AffineSubspace.pointFlatIncidences_le_haemers_sharp`, `AffineSubspace.pointFlatIncidences_le_haemers`: point–flat incidences, exact second central moment, and Haemers' incidence bounds.
- `Finset.card_filter_mul_le_cantelli`, `Finset.card_filter_le_cantelli`, `AffineSubspace.card_poorFlatFinset_le`, `AffineSubspace.card_poorFlatFinset_hyperplane_lt`: finite Cantelli lower-tail inequality and Lund–Saraf poor-flat and hyperplane upper bounds.
- `AffineSubspace.card_flatFinset_zmod_two_fin_three_one`, `AffineSubspace.card_flatFinset_zmod_two_fin_three_two`, `AffineSubspace.card_poorFlatFinset_shift_gt_zmod_two_fin_three`: concrete evaluation and threshold-shift sharpness witnesses in $\mathbb{F}_2^3$.

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lund & Saraf 2016](https://doi.org/10.1137/140996707), *Incidence Bounds for Block Designs*; [Haemers 1995](https://doi.org/10.1016/0024-3795(95)00199-2), *Interlacing eigenvalues and graphs*


### The Chowdhury–Patkós Subspace Co-Shadow Theorem and Subspace Lovász Shadow Bound

`PaperLib.LinearAlgebra.FiniteDimensional.ChowdhuryPatkos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteDimensional/ChowdhuryPatkos.lean) · 20 public theorems · 3 definitions · 1,430 lines

This module develops the extremal shadow and co-shadow theory of uniform subspace families in a finite-dimensional left vector space $V$ over a finite division ring $F$ of cardinality $q = \mathrm{Nat.card}\, F$:

- **Canonical subspace co-shadow and lower shadow**: `Submodule.subspaceCoShadow` ($\chi_k(\mathcal{H})$, the $(k + 1)$-dimensional subspaces of $V$ whose $k$-dimensional subspaces all lie in $\mathcal{H}$) and `Submodule.subspaceShadow` ($\partial_k(\mathcal{H})$, the $(k - 1)$-dimensional subspaces of $V$ contained in at least one member of $\mathcal{H}$), with membership equivalences, monotonicity, exact Grassmannian evaluations inside an ambient subspace $M \le V$, and the unit-inclusion adjunction $\mathcal{H} \subseteq \chi_{k - 1}(\partial_k(\mathcal{H}))$ for $k$-uniform families ($k \ge 1$).
- **Chowdhury–Patkós co-shadow theorem and equality rigidity**: for $k \ge 1$, any $k$-uniform family $\mathcal{H}$ of subspaces of $V$, and any real parameter $m \ge k$ satisfying $|\mathcal{H}| = \binom{m}{k}_q$, the co-shadow obeys $|\chi_k(\mathcal{H})| \le \binom{m}{k + 1}_q$ (`Submodule.card_subspaceCoShadow_le_realQBinom`), with equality if and only if $m = m_0 \in \mathbb{N}$ ($m_0 \ge k$) and $\mathcal{H}$ consists of all $k$-dimensional subspaces of an $m_0$-dimensional subspace $M \le V$ (`Submodule.card_subspaceCoShadow_eq_realQBinom_iff`).
- **Subspace Lovász lower-shadow theorem and equality rigidity**: deducing via the shadow/co-shadow adjunction that whenever $k \ge 1$, $m \ge k$, and $|\mathcal{H}| \ge \binom{m}{k}_q$, the lower shadow satisfies $|\partial_k(\mathcal{H})| \ge \binom{m}{k - 1}_q$ (`Submodule.realQBinom_le_card_subspaceShadow`), and for $k \ge 2$ and $|\mathcal{H}| = \binom{m}{k}_q$, equality $|\partial_k(\mathcal{H})| = \binom{m}{k - 1}_q$ holds if and only if $\mathcal{H}$ is the full $k$-Grassmannian of an $m_0$-dimensional subspace $M \le V$ with $m_0 = m$ (`Submodule.card_subspaceShadow_eq_realQBinom_iff`).
- **Concrete `[Nontrivial]` witnesses over $\mathbb{F}_2$**: attainment, strict non-attainment, and hypothesis-sharpness witnesses on $\mathbb{F}_2^4$.

**Main declarations**

- `Submodule.subspaceCoShadow`, `Submodule.subspaceCoShadow_def`, `Submodule.mem_subspaceCoShadow_iff`, `Submodule.subspaceCoShadow_mono`, `Submodule.mem_subspaceCoShadow_iff_of_forall_mem_iff`, `Submodule.card_subspaceCoShadow_of_eq_le`: subspace co-shadow $\chi_k(\mathcal{H})$, monotonicity, and evaluation on full subspace Grassmannians $\mathcal{G}_k(M)$.
- `Submodule.subspaceShadow`, `Submodule.subspaceShadow_def`, `Submodule.subspaceShadow_zero`, `Submodule.mem_subspaceShadow_iff`, `Submodule.subspaceShadow_mono`, `Submodule.card_subspaceShadow_of_eq_le`, `Submodule.subset_subspaceCoShadow_subspaceShadow`: subspace lower shadow $\partial_k(\mathcal{H})$, zero-rank boundary, monotonicity, Grassmannian evaluation, and co-shadow adjunction.
- `Submodule.card_subspaceCoShadow_le_realQBinom`, `Submodule.card_subspaceCoShadow_eq_realQBinom_iff`: the Chowdhury–Patkós upper bound and exact Grassmannian equality characterization.
- `Submodule.realQBinom_le_card_subspaceShadow`, `Submodule.realQBinom_le_card_subspaceShadow_of_card_eq`, `Submodule.card_subspaceShadow_eq_realQBinom_iff`: the subspace Lovász lower-shadow bound and equality characterization for $k \ge 2$.
- `Submodule.exists_subspaceShadow_attainment_zmod_two_fin_four`, `Submodule.exists_subspaceCoShadow_strict_lt_zmod_two_fin_four`, `Submodule.subspaceShadow_empty_lt_realQBinom_zmod_two_fin_four`, `Submodule.exists_card_subspaceShadow_eq_one_non_nat_zmod_two_fin_four`: concrete attainment and sharpness witnesses on `Fin 4 → ZMod 2`.

**Sources**: [Godsil & Meagher 2015](https://doi.org/10.1017/cbo9781316414958), *Erdős–Ko–Rado Theorems: Algebraic Approaches*; [Chowdhury & Patkós 2009](https://doi.org/10.1016/j.jcta.2009.10.010), *Shadows and intersections in vector spaces*


### Complement Bijections in Finite Grassmannians

`PaperLib.LinearAlgebra.FiniteDimensional.ComplementBijection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteDimensional/ComplementBijection.lean) · 4 public theorems · 1 definitions · 238 lines

This module proves the Frankl–Tokushige complement-bijection theorem in the subspace lattice of a finite-dimensional left vector space $V$ over a finite division ring $F$:

1. **Dimension-sum characterizations of complements**: over any division ring $F$ and finite-dimensional left vector space $V$, subspaces $A, B \le V$ with $\dim_F A + \dim_F B = \dim_F V$ satisfy `IsCompl A B` if and only if $A \sqcap B = \bot$, and equivalently if and only if $A \sqcup B = \top$.
2. **Frankl–Tokushige complement bijection**: over any finite division ring $F$ and for every $a \le \dim_F V$, the bipartite complement incidence graph between the $a$-dimensional and $(\dim_F V - a)$-dimensional Grassmannians of $V$ is regular of positive degree $|F|^{a(\dim_F V - a)}$, so Hall's marriage theorem yields a bijection $\psi$ pairing every $a$-dimensional subspace $A \le V$ with a complementary $(\dim_F V - a)$-dimensional subspace $\psi(A) \le V$ (`Submodule.exists_equiv_finrank_compl`), and transporting along `Submodule.MapSubtype.orderIso U` yields the relative bijection inside any $U \le V$ (`Submodule.exists_equiv_le_finrank_compl`).

**Main results**

- `Submodule.isCompl_iff_inf_eq_bot_of_add_finrank_eq`, `Submodule.isCompl_iff_sup_eq_top_of_add_finrank_eq`: dimension-sum criteria reducing `IsCompl A B` to $A \sqcap B = \bot$ or $A \sqcup B = \top$.
- `Submodule.exists_equiv_finrank_compl`: Frankl–Tokushige complement-preserving bijection between $a$-dimensional and $(\dim_F V - a)$-dimensional subspaces of $V$.
- `Submodule.exists_equiv_le_finrank_compl`: relative complement-preserving bijection inside the subspace interval $[\bot, U]$ for any $U \le V$ and $a \le \dim_F U$.

**Sources**: [Hall 1935](https://doi.org/10.1112/jlms/s1-10.37.26), *On Representatives of Subsets*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Gaussian Binomial Coefficients

`PaperLib.LinearAlgebra.FiniteDimensional.GaussianBinomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteDimensional/GaussianBinomial.lean) · 23 public theorems · 1 definitions · 362 lines

This module defines the Gaussian $q$-binomial coefficients $\binom{n}{k}_q$ (`qBinom`) over an arbitrary semiring $R$ by the $q$-Pascal recurrence and develops their algebraic and arithmetic theory: vanishing above the diagonal, boundary and geometric-sum evaluations, the dual $q$-Pascal recurrence, reflection symmetry, ring-homomorphism functoriality, specializations at $q = 1$ and $q = 0$, the multiplicative step identity over rings and over $\mathbb{N}$, positivity on $\mathbb{N}$, and the algebraic subspace-step identity used in counting subspaces over finite division rings.

**Main declarations**

- `qBinom`: the Gaussian $q$-binomial coefficient $\binom{n}{k}_q$ over a semiring $R$.
- `qBinom_def`, `qBinom_zero_right`, `qBinom_zero_left_succ`, `qBinom_succ_succ`: defining cases and primary $q$-Pascal recurrence.
- `qBinom_eq_zero_of_lt`, `qBinom_self`, `qBinom_one_right`, `commute_qBinom`, `commute_pow_qBinom`: above-diagonal vanishing, diagonal evaluation, geometric-sum formula for $k = 1$, and multiplicative commutation with $q$ and $q^m$.
- `qBinom_succ_succ_dual`, `qBinom_symm`: dual $q$-Pascal recurrence and reflection symmetry.
- `RingHom.map_qBinom`, `qBinom_one_eq_choose`, `qBinom_zero_eq_ite`: functoriality under ring homomorphisms and specializations at $q = 1$ and $q = 0$.
- `qBinom_mul_pow_sub_one_ring`: multiplicative step identity over an arbitrary ring.
- `Nat.qBinom_pos`, `qBinom_one_right_mul_sub_one`, `qBinom_succ_self_mul_sub_one`, `qBinom_mul_pow_sub_one`, `qBinom_subspace_step_eq`: positivity and multiplicative and subspace step identities over $\mathbb{N}$.
- `qBinom_two_three_one`, `qBinom_two_four_two`, `qBinom_neg_two_three_one`: concrete evaluation witnesses over $\mathbb{N}$ and $\mathbb{Z}$.

**Sources**: [Kac & Cheung 2002](https://doi.org/10.1007/978-1-4613-0071-7), *Quantum Calculus*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*


### Analytic Bounds and Asymptotics for Gaussian Binomial Coefficients

`PaperLib.LinearAlgebra.FiniteDimensional.GaussianBinomialBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteDimensional/GaussianBinomialBounds.lean) · 29 public theorems · 1 definitions · 682 lines

Flags: 1 formalization caveat

This module develops reusable real-analytic bounds and asymptotics for the Gaussian $q$-binomial coefficients $\binom{n}{r}_q$ (`qBinom`) for real parameters $q > 1$ (and their $\mathbb{N}$-cast specializations for $q \ge 2$):

- The Euler/$q$-Pochhammer reciprocal constant $C_q := \prod_{j=0}^{\infty} (1 - q^{-(j+1)})^{-1}$ (`qBinomConst`), its convergence (`multipliable_qBinomConst`), partial-product lower bound (`prod_range_le_qBinomConst`), strict lower bound $C_q > 1$ (`one_lt_qBinomConst`), explicit exponential upper bound $C_q \le \exp(q / (q - 1)^2)$ (`qBinomConst_le_exp`), and asymptotic limit $\lim_{q \to \infty} C_q = 1$ (`tendsto_qBinomConst_atTop`).
- Product representations of $\binom{n}{r}_q$ (`qBinom_eq_prod_div_prod`, `qBinom_eq_pow_mul_prod_div_prod`), uniform two-sided bounds $q^{r(n-r)} \le \binom{n}{r}_q \le C_q q^{r(n-r)}$ (`pow_mul_sub_le_qBinom`, `qBinom_le_qBinomConst_mul_pow`, and their $\mathbb{N}$-cast counterparts), and uniform $(1 + o(1))$ convergence as $q \to \infty$ (`qBinom_uniform_bounds_atTop`).
- Total subspace-sum bounds and logarithmic asymptotics $\lim_{t \to \infty} t^{-2} \log_q \sum_{r=0}^t \binom{t}{r}_q = 1/4$ (`pow_middle_le_sum_qBinom`, `sum_qBinom_le_mul_qBinomConst_mul_pow_middle`, `middle_le_logb_sum_qBinom`, `logb_sum_qBinom_le`, `tendsto_logb_sum_qBinom_div_sq`).
- Step ratio bound $\binom{t-1}{r}_q \le q^{-r} \binom{t}{r}_q$ (`qBinom_sub_one_le`) and the middle-layer asymptotic $\lim_{t \to \infty} (\binom{t}{\lfloor t/2 \rfloor}_q - t \binom{t-1}{\lfloor t/2 \rfloor}_q) / \binom{t}{\lfloor t/2 \rfloor}_q = 1$ (`one_sub_mul_qBinom_middle_le_sub`, `tendsto_qBinom_middle_sub_div`).
- Concrete evaluation and constant-bound witnesses at $q = 2$ (`two_pow_four_le_qBinom_two_four_two`, `one_lt_qBinomConst_two`, `qBinomConst_two_le_exp_two`).

**Main declarations**

- `qBinomConst`, `qBinomConst_def`: the Euler/$q$-Pochhammer reciprocal constant $C_q = \prod_{j=0}^{\infty} (1 - q^{-(j+1)})^{-1}$.
- `multipliable_qBinomConst`, `prod_range_le_qBinomConst`, `one_lt_qBinomConst`, `qBinomConst_pos`, `qBinomConst_le_exp`, `tendsto_qBinomConst_atTop`: convergence, bounds, and $q \to \infty$ limit of `qBinomConst`.
- `qBinom_nonneg`, `one_le_qBinom`, `qBinom_pos`, `qBinom_natCast`: nonnegativity, positivity, and natural-number cast compatibility for `qBinom`.
- `qBinom_eq_prod_div_prod`, `qBinom_eq_pow_mul_prod_div_prod`, `pow_mul_sub_le_qBinom`, `qBinom_le_qBinomConst_mul_pow`, `natCast_pow_mul_sub_le_qBinom`, `natCast_qBinom_le_qBinomConst_mul_pow`, `qBinom_uniform_bounds_atTop`: product formulas and uniform two-sided estimates.
- `pow_middle_le_sum_qBinom`, `sum_qBinom_le_mul_qBinomConst_mul_pow_middle`, `middle_le_logb_sum_qBinom`, `logb_sum_qBinom_le`, `tendsto_logb_sum_qBinom_div_sq`: total subspace-sum bounds and $1/4$ logarithmic growth rate.
- `qBinom_sub_one_le`, `one_sub_mul_qBinom_middle_le_sub`, `tendsto_qBinom_middle_sub_div`: dimension-decrement ratio bound and middle-layer asymptotic ratio.
- `two_pow_four_le_qBinom_two_four_two`, `one_lt_qBinomConst_two`, `qBinomConst_two_le_exp_two`: concrete witnesses at $q = 2$.

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*


### Integer-Indexed Gaussian Binomial Coefficients and $q$-Chu--Vandermonde

`PaperLib.LinearAlgebra.FiniteDimensional.GaussianBinomialInt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteDimensional/GaussianBinomialInt.lean) · 20 public theorems · 2 definitions · 738 lines

Flags: 1 formalization caveat

This module extends the Gaussian $q$-binomial coefficients `qBinom` to arbitrary integer arguments `a b : ℤ` over `ℚ` following Andrews's convention (`QAnalogue.qBinomZZ`), establishes its boundary, falling-factorial product, primary and dual $q$-Pascal recurrence, and nonnegative multiplicative step identities together with a negative-index sharpness counterexample, and proves both forms of the integer-indexed $q$-Chu--Vandermonde identity for all `a b c : ℤ` whenever `q ≠ 0`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `QAnalogue.qBinomZZ`: Andrews's integer-indexed Gaussian $q$-binomial coefficient $\binom{a}{b}_q$ for `a b : ℤ` over `ℚ`.

**Main results**

- `QAnalogue.qBinomZZ_zero_right`, `QAnalogue.qBinomZZ_of_neg_right`, `QAnalogue.qBinomZZ_of_nonneg_of_lt`, `QAnalogue.qBinomZZ_of_nonneg`, `QAnalogue.qBinomZZ_natCast`, `QAnalogue.qBinomZZ_of_neg_left_pos_right`, `QAnalogue.qBinomZZ_of_neg_left_nonneg_right`, `QAnalogue.qBinomZZ_self`: region-by-region evaluation and compatibility with `qBinom`.
- `QAnalogue.qBinomZZ_eq_prod_div_prod_of_ne`, `QAnalogue.qBinomZZ_eq_prod_div_prod`: rational falling-factorial product formula for all `a : ℤ` and `b : ℕ`.
- `QAnalogue.qBinomZZ_succ_succ_dual`, `QAnalogue.qBinomZZ_succ_succ`: dual and primary integer-index $q$-Pascal recurrences for all `a : ℤ`, `k : ℕ`, and `q ≠ 0`.
- `QAnalogue.qBinomZZ_mul_qBinomZZ_of_nonneg`, `QAnalogue.not_qBinomZZ_mul_qBinomZZ_neg_one`: nonnegative multiplicative step identity and its sharpness failure at `a = -1`.
- `QAnalogue.qBinomZZ_add_eq_sum`, `QAnalogue.qBinomZZ_add_eq_sum_alt`: both forms of the integer-indexed $q$-Chu--Vandermonde identity for all `a b c : ℤ` and `q ≠ 0`.

**Sources**: [Kac & Cheung 2002](https://doi.org/10.1007/978-1-4613-0071-7), *Quantum Calculus*; [Gasper & Rahman 2004](https://doi.org/10.1017/cbo9780511526251), *Basic Hypergeometric Series*


### Gaussian Binomial Absorption, Cauchy's Identity, Möbius Inversion, and Landsberg's Identity

`PaperLib.LinearAlgebra.FiniteDimensional.GaussianInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteDimensional/GaussianInversion.lean) · 27 public theorems · 0 definitions · 713 lines

This module develops multiplicative trinomial absorption, Cauchy's finite $q$-binomial product, alternating interval orthogonality, lower and upper Gaussian Möbius poset inversion, and Landsberg's rank-counting power identity for Gaussian $q$-binomial coefficients $\binom{n}{k}_q$ (`qBinom`):

- Trinomial absorption $\binom{i}{m}_q \binom{m}{j}_q = \binom{i}{j}_q \binom{i - j}{m - j}_q = \binom{i}{j}_q \binom{i - j}{i - m}_q$ over commutative semirings (`qBinom_mul_qBinom`, `qBinom_mul_qBinom_sub_right`) and truncation sharpness over $\mathbb{Z}$ (`qBinom_mul_qBinom_counterexample_of_lt`).
- Cauchy's finite $q$-binomial theorem $\prod_{k=0}^{n-1} (1 + z q^k) = \sum_{m=0}^n z^m q^{\binom{m}{2}} \binom{n}{m}_q$ over commutative semirings (`prod_one_add_mul_pow_eq_sum_qBinom`), alternating vanishing at $z = -1$ over commutative rings (`sum_range_neg_one_pow_mul_pow_choose_two_mul_qBinom`), and upper/lower interval orthogonality (`sum_Icc_neg_one_pow_sub_mul_qBinom_mul_qBinom`, `sum_Icc_neg_one_pow_sub_low_mul_qBinom_mul_qBinom`).
- Lower and upper Gaussian Möbius inversion for $R$-module-valued (`•`) and ring-valued (`*`) sequences (`eq_sum_neg_one_pow_qBinom_of_eq_sum_qBinom`, `eq_sum_qBinom_of_eq_sum_neg_one_pow_qBinom`, `forall_le_eq_sum_qBinom_iff`, `forall_eq_sum_qBinom_iff`, `eq_sum_Icc_neg_one_pow_qBinom_of_eq_sum_Icc_qBinom`, `eq_sum_Icc_qBinom_of_eq_sum_Icc_neg_one_pow_qBinom`, `forall_le_eq_sum_Icc_qBinom_iff`, and `*_mul*` specializations).
- Landsberg's rank-counting power identity $q^{j r} = \sum_{i=0}^r \binom{j}{i}_q \binom{r}{i}_q \prod_{s=0}^{i-1} (q^i - q^s)$ over commutative rings (`pow_mul_eq_sum_qBinom_mul_qBinom_prod`), its $\mathbb{N}$ form for $q \ge 1$ (`nat_pow_mul_eq_sum_qBinom_mul_qBinom_prod`), sharpness at $q = 0$ (`nat_pow_mul_ne_sum_qBinom_mul_qBinom_prod_zero`), and concrete witnesses at $q = 2$ under standard Lean axioms.

**Main declarations**

- `GaussianBinomial.qBinom_mul_qBinom`, `GaussianBinomial.qBinom_mul_qBinom_sub_right`, `GaussianBinomial.qBinom_mul_qBinom_counterexample_of_lt`: trinomial absorption identities and truncation sharpness.
- `GaussianBinomial.prod_one_add_mul_pow_eq_sum_qBinom`, `GaussianBinomial.sum_range_neg_one_pow_mul_pow_choose_two_mul_qBinom`, `GaussianBinomial.sum_Icc_neg_one_pow_sub_mul_qBinom_mul_qBinom`, `GaussianBinomial.sum_Icc_neg_one_pow_sub_low_mul_qBinom_mul_qBinom`: Cauchy's finite $q$-binomial theorem, alternating vanishing, and interval orthogonality.
- `GaussianBinomial.eq_sum_neg_one_pow_qBinom_of_eq_sum_qBinom`, `GaussianBinomial.eq_sum_qBinom_of_eq_sum_neg_one_pow_qBinom`, `GaussianBinomial.forall_le_eq_sum_qBinom_iff`, `GaussianBinomial.forall_eq_sum_qBinom_iff`, `GaussianBinomial.eq_sum_neg_one_pow_qBinom_mul_of_eq_sum_qBinom_mul`, `GaussianBinomial.eq_sum_qBinom_mul_of_eq_sum_neg_one_pow_qBinom_mul`, `GaussianBinomial.forall_le_eq_sum_qBinom_mul_iff`, `GaussianBinomial.forall_eq_sum_qBinom_mul_iff`: lower Gaussian Möbius inversion.
- `GaussianBinomial.eq_sum_Icc_neg_one_pow_qBinom_of_eq_sum_Icc_qBinom`, `GaussianBinomial.eq_sum_Icc_qBinom_of_eq_sum_Icc_neg_one_pow_qBinom`, `GaussianBinomial.forall_le_eq_sum_Icc_qBinom_iff`, `GaussianBinomial.eq_sum_Icc_neg_one_pow_qBinom_mul_of_eq_sum_Icc_qBinom_mul`, `GaussianBinomial.eq_sum_Icc_qBinom_mul_of_eq_sum_Icc_neg_one_pow_qBinom_mul`, `GaussianBinomial.forall_le_eq_sum_Icc_qBinom_mul_iff`: upper Gaussian Möbius inversion.
- `GaussianBinomial.pow_mul_eq_sum_qBinom_mul_qBinom_prod`, `GaussianBinomial.nat_pow_mul_eq_sum_qBinom_mul_qBinom_prod`, `GaussianBinomial.nat_pow_mul_ne_sum_qBinom_mul_qBinom_prod_zero`: Landsberg's power identity and $q = 0$ sharpness.
- `GaussianBinomial.cauchy_qBinom_two_one_three`, `GaussianBinomial.sum_qBinom_two_two_mul_prod_eq_sixteen`, `GaussianBinomial.sum_neg_one_pow_qBinom_two_inversion_witness`: concrete evaluations at $q = 2$.

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Rota 1964](https://doi.org/10.1007/bf00531932), *On the foundations of combinatorial theory I. Theory of Möbius Functions*


### Subspace Union Avoidance and General-Position Linear Maps

`PaperLib.LinearAlgebra.FiniteDimensional.GeneralPositionMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteDimensional/GeneralPositionMap.lean) · 16 public theorems · 1 definitions · 486 lines

This module develops sharp finite subspace union avoidance over fields and the theory of general-position linear maps: finite union avoidance for up to `ENat.card F` proper subspaces (with `[Infinite F]` specializations), the `LinearMap.InGeneralPosition` predicate and its functoriality API, sharp existence under `finrank F V ≤ finrank F W ∨ Fintype.card ι ≤ ENat.card F`, the Babai--Frankl product bound, the `[Infinite F]` corollary, and concrete `ZMod 3` / `ZMod 2` witnesses.

**Main declarations**

- `Submodule.exists_notMem_of_card_le_enatCard`, `Submodule.exists_ne_zero_notMem_of_card_le_enatCard`, `Submodule.exists_notMem_of_infinite`, `Submodule.exists_ne_zero_notMem_of_infinite`.
- `LinearMap.InGeneralPosition`, `LinearMap.inGeneralPosition_def`, `LinearMap.inGeneralPosition_iff`, `LinearMap.InGeneralPosition.apply_finrank`, `LinearMap.InGeneralPosition.of_injective`, `LinearMap.InGeneralPosition.comp_linearEquiv_left`, `LinearMap.InGeneralPosition.comp_linearEquiv_right`, `LinearMap.InGeneralPosition.reindex`.
- `LinearMap.exists_inGeneralPosition_of_le_enatCard`, `LinearMap.exists_inGeneralPosition_of_mul_lt_enatCard`, `LinearMap.exists_inGeneralPosition_of_infinite`.
- `LinearMap.exists_inGeneralPosition_zmod_three`, `LinearMap.exists_not_exists_inGeneralPosition_zmod_two`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Alon 1999](https://doi.org/10.1017/s0963548398003411), *Combinatorial Nullstellensatz*


### Spectral Theory of the Grassmann Adjacency Operator and Grassmann Poincaré Inequality

`PaperLib.LinearAlgebra.FiniteDimensional.GrassmannAdjacency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteDimensional/GrassmannAdjacency.lean) · 22 public theorems · 4 definitions · 902 lines

Flags: 2 formalization caveats

This module develops the adjacency operator of the Grassmann graph on `GrassmannScheme.Space F V k` over a finite division ring $F$ of cardinality $q = |F|$ and a finite left $F$-vector space $V$ of dimension $n = \dim_F V$:

- **Grassmann adjacency and degree**: `GrassmannScheme.grassmannGraphDegree` ($d = q \binom{n - k}{1}_q \binom{k}{1}_q$), the unnormalized adjacency operator `GrassmannScheme.adjOp` summing $x(B)$ over neighbors $B$ with $\dim_F(A \sqcap B) + 1 = k$, and the normalized Markov adjacency operator `GrassmannScheme.normAdjOp`.
- **Inclusion-adjoint factorization**: for every $1 \le k$, $W_{k - 1, k}^{\top} \circ W_{k - 1, k} = \binom{k}{1}_q I + \mathrm{adjOp}\, k$ (`GrassmannScheme.inclOpAdj_comp_inclOp_pred`).
- **Exact harmonic spectrum (Brouwer–Cohen–Neumaier Thm. 9.3.3; Godsil–Meagher Thm. 9.6.3)**: every harmonic subspace $V_{k, i}$ ($0 \le i \le k$) is an eigenspace of `adjOp k` with explicit eigenvalue `GrassmannScheme.adjEigenvalue` $\mu_i(q, n, k) = \bigl(\binom{n - k + 1}{1}_q - \binom{i}{1}_q\bigr) \binom{k - i}{1}_q - \binom{k}{1}_q$ (`GrassmannScheme.adjOp_eq_smul_of_mem_harmonicSubspace`), and for $1 \le i \le k < n$ and $q \ge 1$ the normalized eigenvalue satisfies $\mu_i / d \le 1 / q$ (`GrassmannScheme.adjEigenvalue_mul_le_degree`).
- **Grassmann Poincaré inequality**: for $q \ge 2$, every $f \in \mathrm{Space}\, F\, V\, k$ satisfies $\langle f, (I - T_{\mathsf{Gr}}) f \rangle \ge (1 - 1/q) \|f - f_0\|^2 \ge \frac{1}{2} \|f - f_0\|^2$ (`GrassmannScheme.poincare_normAdjOp`), together with `[Nontrivial]` evaluation and sharpness witnesses on `Fin 4 → ZMod 2`.

**Main declarations**

- `GrassmannScheme.grassmannGraphDegree`, `GrassmannScheme.adjOp`, `GrassmannScheme.normAdjOp`, `GrassmannScheme.adjEigenvalue`.
- `GrassmannScheme.inclOpAdj_comp_inclOp_pred`, `GrassmannScheme.adjOp_self_inner_symm`, `GrassmannScheme.normAdjOp_self_inner_symm`.
- `GrassmannScheme.adjOp_eq_smul_of_mem_harmonicSubspace`, `GrassmannScheme.normAdjOp_eq_smul_of_mem_harmonicSubspace`, `GrassmannScheme.adjEigenvalue_mul_le_degree`, `GrassmannScheme.poincare_normAdjOp_sharp`, `GrassmannScheme.poincare_normAdjOp`.
- `GrassmannScheme.adjEigenvalue_two_four_two_eval`, `GrassmannScheme.exists_adj_eigen_witness_zmod_two_fin_four`.

**Sources**: [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Delsarte 1976](https://doi.org/10.1016/0097-3165(76)90017-0), *Association schemes and t-designs in regular semilattices*; [Godsil & Meagher 2015](https://doi.org/10.1017/cbo9781316414958), *Erdős–Ko–Rado Theorems: Algebraic Approaches*


### Base Case and Witnesses for Degree-1 Boolean Functions on the Binary Grassmann Scheme

`PaperLib.LinearAlgebra.FiniteDimensional.GrassmannBooleanBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteDimensional/GrassmannBooleanBase.lean) · 2 public theorems · 2 definitions · 906 lines

This module proves the $(\ell, \dim_{\mathbb{F}_2} V) = (2, 4)$ base case of the Filmus–Ihringer (2019) classification of $\{0, 1\}$-valued functions in the degree-$1$ inclusion subspace `GrassmannScheme.inclSubspace 2 1` over $\mathbb{F}_2$, together with explicit `[Nontrivial]` non-vacuity and separation witnesses on $\mathbb{F}_2^4$:

- **Base case at $(\ell, \dim V) = (2, 4)$**: every Boolean function $f \in \mathrm{inclSubspace}\,2\,1$ on $2$-planes in a $4$-dimensional $\mathbb{F}_2$-vector space coincides, up to Boolean complementation $f \mapsto \mathbf{1} - f$, with $0$, a point indicator, a hyperplane indicator, or a disjoint point-plus-hyperplane indicator (`GrassmannScheme.boolean_degree_one_classification_finrank_four`).
- **Witnesses on $\mathbb{F}_2^4$**: `GrassmannScheme.exists_boolean_degree_one_witnesses_zmod_two_fin_four` exhibits `[Nontrivial]` witnesses for all four canonical degree-$1$ Boolean forms together with an explicit Boolean function outside `inclSubspace 2 1`.

**Main declarations**

- `GrassmannScheme.boolean_degree_one_classification_finrank_four`
- `GrassmannScheme.exists_boolean_degree_one_witnesses_zmod_two_fin_four`

**Sources**: [Godsil & Meagher 2015](https://doi.org/10.1017/cbo9781316414958), *Erdős–Ko–Rado Theorems: Algebraic Approaches*; [Filmus & Ihringer 2018](https://doi.org/10.1016/j.jcta.2018.11.006), *Boolean degree 1 functions on some classical association schemes*


### Classification of Degree-1 Boolean Functions on the Binary Grassmann Scheme

`PaperLib.LinearAlgebra.FiniteDimensional.GrassmannDegreeOne` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteDimensional/GrassmannDegreeOne.lean) · 1 public theorems · 2 definitions · 1,047 lines

This module proves the Filmus–Ihringer (2019) classification of $\{0, 1\}$-valued functions in the degree-$1$ inclusion subspace `GrassmannScheme.inclSubspace ℓ 1` over $\mathbb{F}_2$ (`GrassmannScheme.boolean_degree_one_classification`), building on the $(\ell, \dim V) = (2, 4)$ base case established in `PaperLib.LinearAlgebra.FiniteDimensional.GrassmannBooleanBase`:

- For all $\ell \ge 2$ and $\ell + 2 \le \dim_{\mathbb{F}_2} V$, every $\{0, 1\}$-valued function $f \in \mathrm{inclSubspace}\,\ell\,1$ coincides, up to Boolean complementation $f \mapsto \mathbf{1} - f$, with $0$, a point indicator $\mathbf{1}_{x \in A}$, a hyperplane indicator $\mathbf{1}_{A \le W}$, or a disjoint sum $\mathbf{1}_{x \in A} + \mathbf{1}_{A \le W}$ with $x \notin W$.
- The induction on $\dim_{\mathbb{F}_2} V \ge 4$ splits between the codimension-two boundary $\ell + 2 = \dim V$ (transported via `GrassmannScheme.dualSpaceMap` to $\ell' = 2$) and the hyperplane-restriction regime $\ell + 3 \le \dim V$ (reconstructed via `GrassmannScheme.inclOpAdj_one_injective` and the pairwise distinctness of the eight canonical line-weight values).

**Main declarations**

- `GrassmannScheme.boolean_degree_one_classification`

**Sources**: [Godsil & Meagher 2015](https://doi.org/10.1017/cbo9781316414958), *Erdős–Ko–Rado Theorems: Algebraic Approaches*; [Filmus & Ihringer 2018](https://doi.org/10.1016/j.jcta.2018.11.006), *Boolean degree 1 functions on some classical association schemes*


### Point and Hyperplane Indicators and Projective Duality on the Grassmann Scheme

`PaperLib.LinearAlgebra.FiniteDimensional.GrassmannDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteDimensional/GrassmannDuality.lean) · 36 public theorems · 4 definitions · 712 lines

This module develops canonical point and hyperplane indicator vectors on `GrassmannScheme.Space F V k` and projective duality maps between `GrassmannScheme.Space F V k` and `GrassmannScheme.Space F (Module.Dual F V) (Module.finrank F V - k)`:

- **Point and hyperplane indicators**: `GrassmannScheme.pointIndicator` and `GrassmannScheme.hyperplaneIndicator` on `GrassmannScheme.Space F V k`, explicit line-weight preimages (`GrassmannScheme.pointIndicator_eq_inclOpAdj`, `GrassmannScheme.ones_eq_inclOpAdj`, `GrassmannScheme.hyperplaneIndicator_eq_inclOpAdj`), membership in the degree-$1$ inclusion subspace `inclSubspace k 1` (`GrassmannScheme.pointIndicator_mem_inclSubspace_one`, `GrassmannScheme.hyperplaneIndicator_mem_inclSubspace_one`, `GrassmannScheme.const_mem_inclSubspace_one`), and closure under Boolean complementation $f \mapsto \mathbf{1} - f$ (`GrassmannScheme.one_sub_mem_inclSubspace_one`).
- **Grassmannian duality transport**: `GrassmannScheme.dualAnnihilatorEquiv` and `GrassmannScheme.dualSpaceMap` induced by `Submodule.dualAnnihilator`, preserving $\{0, 1\}$- valuedness, Boolean complements, and the degree-$1$ inclusion subspace (`GrassmannScheme.dualSpaceMap_mem_inclSubspace_one`), while interchanging point and hyperplane indicators.

**Main declarations**

- `GrassmannScheme.pointIndicator`, `GrassmannScheme.pointIndicator_def`, `GrassmannScheme.pointIndicator_apply`, `GrassmannScheme.pointIndicator_apply_of_mem`, `GrassmannScheme.pointIndicator_apply_of_notMem`, `GrassmannScheme.pointIndicator_apply_ite`, `GrassmannScheme.pointIndicator_zero_or_one`, `GrassmannScheme.pointIndicator_eq_inclOpAdj`, `GrassmannScheme.pointIndicator_mem_inclSubspace_one`.
- `GrassmannScheme.hyperplaneIndicator`, `GrassmannScheme.hyperplaneIndicator_def`, `GrassmannScheme.hyperplaneIndicator_apply`, `GrassmannScheme.hyperplaneIndicator_apply_of_le`, `GrassmannScheme.hyperplaneIndicator_apply_of_not_le`, `GrassmannScheme.hyperplaneIndicator_apply_ite`, `GrassmannScheme.hyperplaneIndicator_zero_or_one`, `GrassmannScheme.hyperplaneIndicator_eq_inclOpAdj`, `GrassmannScheme.hyperplaneIndicator_mem_inclSubspace_one`.
- `GrassmannScheme.ones_eq_inclOpAdj`, `GrassmannScheme.const_mem_inclSubspace_one`, `GrassmannScheme.one_sub_mem_inclSubspace_one`.
- `GrassmannScheme.dualAnnihilatorEquiv`, `GrassmannScheme.dualAnnihilatorEquiv_submodule`, `GrassmannScheme.dualAnnihilatorEquiv_symm_submodule`, `GrassmannScheme.dualAnnihilatorEquiv_le_iff`.
- `GrassmannScheme.dualSpaceMap`, `GrassmannScheme.dualSpaceMap_def`, `GrassmannScheme.dualSpaceMap_apply`, `GrassmannScheme.dualSpaceMap_symm_apply`, `GrassmannScheme.dualSpaceMap_apply_equiv`, `GrassmannScheme.dualSpaceMap_zero_or_one_iff`, `GrassmannScheme.dualSpaceMap_one_sub`, `GrassmannScheme.dualSpaceMap_symm_one_sub`, `GrassmannScheme.dualSpaceMap_pointIndicator`, `GrassmannScheme.dualSpaceMap_symm_pointIndicator`, `GrassmannScheme.dualSpaceMap_hyperplaneIndicator`, `GrassmannScheme.dualSpaceMap_symm_hyperplaneIndicator`, `GrassmannScheme.dualSpaceMap_point_add_hyperplaneIndicator`, `GrassmannScheme.dualSpaceMap_symm_point_add_hyperplaneIndicator`, `GrassmannScheme.dualSpaceMap_mem_inclSubspace_one`.

**Sources**: [Godsil & Meagher 2015](https://doi.org/10.1017/cbo9781316414958), *Erdős–Ko–Rado Theorems: Algebraic Approaches*; [Filmus & Ihringer 2018](https://doi.org/10.1016/j.jcta.2018.11.006), *Boolean degree 1 functions on some classical association schemes*


### The Grassmann Scheme: Incidence Operators, Harmonic Decomposition, and $q$-Kneser Eigenvalues

`PaperLib.LinearAlgebra.FiniteDimensional.GrassmannScheme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteDimensional/GrassmannScheme.lean) · 67 public theorems · 11 definitions · 1,424 lines

Flags: 1 formalization caveat

This module develops the real Hilbert-space and spectral foundations of the Grassmann ($q$-Johnson) association scheme on the $k$-dimensional subspaces of a finite-dimensional vector space $V$ over a finite division ring $F$ of cardinality $q = |F|$, paralleling the Boolean Johnson scheme in `PaperLib.Combinatorics.SetFamily.JohnsonSpace`:

- **$q$-Möbius orthogonality and $q$-Newton interpolation**: the alternating $q$-binomial sum $\sum_{r = 0}^d (-1)^r q^{\binom{r}{2}} \binom{d}{r}_q = \delta_{d, 0}$ over any commutative ring (`GrassmannScheme.qMobiusSum`, `GrassmannScheme.qMobiusSum_eq_ite`), its subspace-lattice specialization (`GrassmannScheme.sum_subspace_qMobius_eq_ite`), unitriangular $q$-Newton interpolation (`GrassmannScheme.exists_qBinom_interp`), diagonal monotonicity (`GrassmannScheme.qBinom_le_add_add`), and simultaneous index-step absorption (`GrassmannScheme.qBinom_succ_succ_mul_pow_sub_one`).
- **Grassmannians, Euclidean spaces, and incidence operators**: the cardinality `GrassmannScheme.card_grassmannian` of the canonical subspace Grassmannian `Grassmannian F j V`, the real Euclidean space `GrassmannScheme.Space F V j`, family indicators `GrassmannScheme.sliceIndicator`, general kernel operators `GrassmannScheme.kernelOp`, the downward and upward subspace inclusion operators `GrassmannScheme.inclOp` ($W_{j, k}$) and `GrassmannScheme.inclOpAdj` ($W_{j, k}^{\top}$) with adjointness and $q$-binomial composition laws, and the trivial-intersection ($q$-Kneser) incidence operator `GrassmannScheme.disjOp` ($\overline{W}_{s, k}$).
- **Orthogonal harmonic decomposition**: the nested inclusion subspaces `GrassmannScheme.inclSubspace` ($U_{k, i} = \mathrm{im}(W_{i, k}^{\top})$) and pairwise orthogonal harmonic subspaces `GrassmannScheme.harmonicSubspace` ($V_{k, i}$), constant and line-weight characterizations of $U_{k, 0}$ and $U_{k, 1}$, orthogonal Parseval decomposition on $\mathcal{H}_k$, projection norm onto $V_{k, 0}$, and the exact harmonic image characterization $V_{k, i} = W_{i, k}^{\top}(\ker W_{i - 1, i})$ (`GrassmannScheme.harmonicSubspace_eq_map_ker`).
- **Spectral action of the $q$-Kneser operator**: quotient-space enumeration of $k$-subspaces containing $T$ and disjoint from $S$ (`GrassmannScheme.card_le_and_finrank_eq_and_disjoint`), the operator intertwining identity (`GrassmannScheme.disjOp_comp_inclOpAdj`), $q$-Möbius evaluation on $\ker W_{i - 1, i}$ (`GrassmannScheme.disjOp_eq_smul_inclOpAdj_of_mem_ker`), the exact eigenvalues $\lambda_i(q, n, k) = (-1)^i q^{k(k - i) + \binom{i}{2}} \binom{n - k - i}{k - i}_q$ on $V_{k, i}$ (`GrassmannScheme.disjOp_self_eq_smul_of_mem_harmonicSubspace`), strict dominance of the minimum eigenvalue $\lambda_1 < \lambda_i$ for all $2 \le i \le k$ whenever $2k \le n$ (`GrassmannScheme.kneserEigenvalue_one_lt_of_two_le`), and the Hoffman ratio identity (`GrassmannScheme.kneserEigenvalue_zero_sub_one_mul`).

**Main declarations**

- `GrassmannScheme.qMobiusSum`, `GrassmannScheme.qMobiusSum_eq_ite`, `GrassmannScheme.sum_subspace_qMobius_eq_ite`, `GrassmannScheme.exists_qBinom_interp`, `GrassmannScheme.qBinom_le_add_add`, `GrassmannScheme.qBinom_succ_succ_mul_pow_sub_one`: $q$-binomial Möbius, interpolation, monotonicity, and step-absorption identities.
- `GrassmannScheme.card_grassmannian`, `GrassmannScheme.Space`, `GrassmannScheme.sliceIndicator`, `GrassmannScheme.kernelOp`, `GrassmannScheme.inclOp`, `GrassmannScheme.inclOpAdj`, `GrassmannScheme.disjOp`: Grassmannian cardinality, Euclidean spaces, and incidence operators.
- `GrassmannScheme.inclSubspace`, `GrassmannScheme.harmonicSubspace`, `GrassmannScheme.exists_harmonic_decomp`, `GrassmannScheme.norm_sq_harmonic_zero`, `GrassmannScheme.harmonicSubspace_eq_map_ker`: inclusion and harmonic subspaces, orthogonal decomposition, and harmonic kernel-image characterization.
- `GrassmannScheme.kneserEigenvalue`, `GrassmannScheme.disjOp_comp_inclOpAdj`, `GrassmannScheme.disjOp_eq_smul_inclOpAdj_of_mem_ker`, `GrassmannScheme.disjOp_self_eq_smul_of_mem_harmonicSubspace`, `GrassmannScheme.kneserEigenvalue_one_lt_of_two_le`, `GrassmannScheme.kneserEigenvalue_zero_sub_one_mul`: $q$-Kneser eigenvalues, spectral action on $V_{k, i}$, strict minimum-eigenvalue bound, and Hoffman ratio identity.

**Sources**: [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Delsarte 1976](https://doi.org/10.1016/0097-3165(76)90017-0), *Association schemes and t-designs in regular semilattices*; [Godsil & Meagher 2015](https://doi.org/10.1017/cbo9781316414958), *Erdős–Ko–Rado Theorems: Algebraic Approaches*


### Hsieh's $q$-Erdős–Ko–Rado Theorem and Spectral Equality Rigidity for Subspace Families

`PaperLib.LinearAlgebra.FiniteDimensional.Hsieh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteDimensional/Hsieh.lean) · 35 public theorems · 4 definitions · 1,072 lines

This module proves the vector-space ($q$-analogue) Erdős–Ko–Rado theorem of Hsieh (1975), Frankl–Wilson (1986), and Newman–Godsil–Meagher via the spectral theory of the Grassmann scheme developed in `PaperLib.LinearAlgebra.FiniteDimensional.GrassmannScheme`:

- **Intersecting, star, and hyperplane co-star subspace families**: `Submodule.IsIntersectingFamily` ($A \sqcap B \ne \bot$ for all $A, B \in \mathcal{F}$), `Submodule.IsStarSubspaceFamily` (existence of a $1$-dimensional line $L \le V$ contained in every member of $\mathcal{F}$, bridged to `Projectivization F V`), the canonical $k$-uniform star `Submodule.starSubspaceSet` of size $\binom{\dim_F V - 1}{k - 1}_q$, and the hyperplane co-star `Submodule.hyperplaneSubspaceSet` certifying non-star equality at the middle dimension $\dim_F V = 2k$ ($k \ge 2$).
- **Subspace Hoffman bound and harmonic degree-$1$ reduction**: for any finite division ring $F$ of cardinality $q = |F|$, any finite $F$-vector space $V$ of dimension $n = \dim_F V$ with $1 \le k$ and $2k \le n$, and any $k$-uniform intersecting family $\mathcal{F}$, `#ℱ ≤ qBinom q (n - 1) (k - 1)`, and equality forces every harmonic component $f_i$ ($2 \le i \le k$) of `GrassmannScheme.sliceIndicator ℱ k` to vanish (`sliceIndicator ℱ k ∈ inclSubspace k 1`).
- **Injectivity of $W_{1, k}^{\top}$ and strict star rigidity for $2k < \dim_F V$**: whenever $1 \le k$ and $k + 1 \le \dim_F V$, `GrassmannScheme.inclOpAdj 1 k` is injective; consequently, for $2k < \dim_F V$, a $k$-uniform intersecting family attains $\binom{\dim_F V - 1}{k - 1}_q$ if and only if it is the full star centered at a projective point $p \in \mathbb{P}_F(V)$.
- **`Nat.card` and Grassmannian bridges and `[Nontrivial]` witnesses**: transport to `Set (Submodule F V)` under `[Finite F] [FiniteDimensional F V]`, `Grassmannian F k V`, and `TauCeti.finiteGrassmannian`, together with concrete witnesses over $\mathbb{F}_2^4$ and $\mathbb{F}_2^5$.

**Main declarations**

- `Submodule.IsIntersectingFamily`, `Submodule.IsStarSubspaceFamily`, `Submodule.starSubspaceSet`, `Submodule.hyperplaneSubspaceSet`, `Submodule.isStarSubspaceFamily_iff_exists_projectivization`, `Submodule.natCard_starSubspaceSet`, `Submodule.card_filter_starSubspace`: intersecting, star, and hyperplane co-star subspace families and their cardinalities.
- `GrassmannScheme.disjOp_self_inner_sliceIndicator_eq_zero`, `GrassmannScheme.card_le_qBinom_pred_of_isIntersectingFamily`, `GrassmannScheme.harmonic_eq_zero_of_two_le_of_card_eq`, `GrassmannScheme.sliceIndicator_mem_inclSubspace_one_of_card_eq`: spectral Hoffman upper bound and harmonic degree-$1$ reduction at equality.
- `GrassmannScheme.inclOpAdj_one_injective`, `Submodule.isStarSubspaceFamily_of_card_eq_qBinom_pred`, `Submodule.card_eq_qBinom_pred_iff_exists_line`, `Submodule.natCard_le_qBinom_pred_of_isIntersectingFamily`, `Submodule.natCard_eq_qBinom_pred_iff_exists_starSubspaceSet`, `GrassmannScheme.card_grassmannian_intersecting_le`, `GrassmannScheme.card_finiteGrassmannian_intersecting_le`: strict star rigidity for $2k < \dim_F V$ and `Nat.card` / Grassmannian corollaries.
- `Submodule.not_isStarSubspaceFamily_hyperplaneSubspaceSet`, `Submodule.exists_hyperplane_extremal_non_star_zmod_two_fin_four`, `Submodule.exists_star_rigidity_witness_zmod_two_fin_five`: middle-dimension non-star sharpness and `[Nontrivial]` witnesses.

**Sources**: [Godsil & Meagher 2015](https://doi.org/10.1017/cbo9781316414958), *Erdős–Ko–Rado Theorems: Algebraic Approaches*; [Hsieh 1975](https://doi.org/10.1016/0012-365x(75)90091-6), *Intersection theorems for systems of finite vector spaces*; [Frankl & Wilson 1986](https://doi.org/10.1016/0097-3165(86)90063-4), *The Erdős–Ko–Rado theorem for vector spaces*


### Middle-Dimension Rigidity and Full Equality Classification for Hsieh's $q$-Erdős–Ko–Rado Theorem

`PaperLib.LinearAlgebra.FiniteDimensional.HsiehMiddle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteDimensional/HsiehMiddle.lean) · 19 public theorems · 1 definitions · 1,404 lines

This module completes the equality classification of Hsieh's $q$-Erdős–Ko–Rado theorem at the critical middle dimension $\dim_F V = 2k$ over any finite division ring $F$ ($q = |F|$), unifying it with the strict-inequality regime $2k < \dim_F V$ from `PaperLib.LinearAlgebra.FiniteDimensional.Hsieh` and contrasting it with the sub-middle regime $\dim_F V = 2k - 1$:

- **Middle-dimension maximality, pencil rigidity, and local trace kernels**: for an extremal $k$-uniform intersecting family $\mathcal{F}$ of size $\binom{2k - 1}{k - 1}_q$ in a $2k$-space $V$ ($k \ge 1$), every excluded $k$-subspace $B \notin \mathcal{F}$ meets some $A' \in \mathcal{F}$ trivially (`Submodule.exists_disjoint_mem_of_notMem_middle`); consequently, any pencil $[W, U]_k$ ($\dim_F W = k - 1$, $\dim_F U = k + 1$) containing two distinct members of $\mathcal{F}$ lies wholly in $\mathcal{F}$ (`Submodule.mem_of_pencil_two_mem_middle`), and on every $(k + 1)$-subspace $U$ meeting $\mathcal{F}$, membership in $\mathcal{F}$ among $k$-subspaces of $U$ is governed by containing the local trace kernel $K_U = \bigsqcap \{A \in \mathcal{F} \mid A \le U\}$ (`Submodule.mem_iff_sInf_le_of_finrank_succ_middle`).
- **Spectral line-weight trichotomy**: expanding $\mathbf{1}_{\mathcal{F}, k} = W_{1, k}^{\top} y$ via `GrassmannScheme.sliceIndicator_mem_inclSubspace_one_of_card_eq`, the line weights satisfy $\sum_L y(L) = 1$, $\sum_{L \not\le A} y(L) = 0$ for $A \in \mathcal{F}$, the exact line-degree identity $|\{A \in \mathcal{F} \mid L_0 \le A\}| = q^{k - 1} \binom{2k - 2}{k - 1}_q y(L_0) + \binom{2k - 2}{k - 2}_q$, and—by injectivity of $W_{1, k}^{\top}$ on $U$—an explicit local formula determined by $r_U = \dim_F K_U \in \{0, \dots, k\}$ (`GrassmannScheme.line_weight_eq_of_finrank_succ_middle`).
- **Middle-dimension and unified equality classifications**: if $r_U = 1$ occurs, $y(K_U) = 1$ yields a star; otherwise the positive-weight lines span a $(2k - 1)$-dimensional hyperplane $Y \le V$ containing every $A \in \mathcal{F}$ (`Submodule.isStar_or_exists_hyperplane_of_card_eq_middle`, `Submodule.card_eq_qBinom_middle_iff`, `Submodule.natCard_eq_qBinom_middle_iff`), yielding the unified $2k \le \dim_F V$ classification (`Submodule.card_eq_qBinom_pred_iff_of_two_mul_le`, `Submodule.natCard_eq_qBinom_pred_iff_of_two_mul_le`).
- **Sub-middle $\dim_F V = 2k - 1$ regime and `[Nontrivial]` witnesses**: when $\dim_F V < 2k$, every $k$-uniform family is intersecting (`Submodule.isIntersectingFamily_of_finrank_lt_two_mul`), with unique maximum $\binom{2k - 1}{k}_q$ attained only by the full $k$-Grassmannian when $\dim_F V = 2k - 1$ (`Submodule.card_le_qBinom_of_finrank_eq_two_mul_sub_one`, `Submodule.card_eq_qBinom_iff_of_finrank_eq_two_mul_sub_one`), certified on $\mathbb{F}_2^4$ and $\mathbb{F}_2^3$.

**Main declarations**

- `Submodule.exists_disjoint_mem_of_notMem_middle`, `Submodule.eq_of_mem_pencil_of_notMem_middle`, `Submodule.mem_of_pencil_two_mem_middle`, `Submodule.mem_iff_sInf_le_of_finrank_succ_middle`: maximality, middle-dimension pencil lemma, and local trace-kernel characterization on $(k + 1)$-subspaces.
- `GrassmannScheme.sum_line_weight_eq_one_middle`, `GrassmannScheme.sum_line_weight_not_le_eq_zero_middle`, `GrassmannScheme.card_filter_line_le_eq_weight_middle`, `GrassmannScheme.line_weight_eq_of_finrank_succ_middle`: global and local spectral line-weight laws at $\dim_F V = 2k$.
- `Submodule.isStar_or_exists_hyperplane_of_card_eq_middle`, `Submodule.natCard_hyperplaneSubspaceSet`, `Submodule.card_eq_qBinom_middle_iff`, `Submodule.natCard_eq_qBinom_middle_iff`: middle-dimension star-or-hyperplane equality classifications in `Finset` and `Set` / `Nat.card` forms.
- `Submodule.card_eq_qBinom_pred_iff_of_two_mul_le`, `Submodule.natCard_eq_qBinom_pred_iff_of_two_mul_le`, `Submodule.isIntersectingFamily_of_finrank_lt_two_mul`, `Submodule.card_le_qBinom_of_finrank_eq_two_mul_sub_one`, `Submodule.card_eq_qBinom_iff_of_finrank_eq_two_mul_sub_one`, `Submodule.exists_middle_rigidity_witness_zmod_two_fin_four`, `Submodule.exists_two_mul_sub_one_witness_zmod_two_fin_three`: unified $2k \le \dim_F V$ classification, sub-middle $\dim_F V = 2k - 1$ classification, and `[Nontrivial]` witnesses.

**Sources**: [Godsil & Meagher 2015](https://doi.org/10.1017/cbo9781316414958), *Erdős–Ko–Rado Theorems: Algebraic Approaches*; [Hsieh 1975](https://doi.org/10.1016/0012-365x(75)90091-6), *Intersection theorems for systems of finite vector spaces*; [Frankl & Wilson 1986](https://doi.org/10.1016/0097-3165(86)90063-4), *The Erdős–Ko–Rado theorem for vector spaces*


### Matrix Rank Enumeration over Finite Fields and Cauchy $q$-Binomial Identities

`PaperLib.LinearAlgebra.FiniteDimensional.MatrixRankCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteDimensional/MatrixRankCount.lean) · 48 public theorems · 5 definitions · 875 lines

This module develops the Cauchy finite $q$-binomial theorem, the algebraic $q$-Vandermonde identity, the finite $q$-Pochhammer polynomial, and Landsberg's enumeration of matrices by rank over finite fields on top of the Gaussian $q$-binomial coefficients `qBinom`:

- Over any commutative ring $R$, the Cauchy finite $q$-binomial product expansions `prod_sub_mul_pow_eq_sum_qBinom` and `prod_one_sub_mul_pow_eq_sum_qBinom`, together with the finite $q$-Pochhammer polynomial `qPochhammerPoly` and its evaluation and coefficient API.
- Over any semiring $R$, the additive $q$-Vandermonde identity `qBinom_add_eq_sum`.
- Over $\mathbb{N}$ and finite fields $F$, the order `Matrix.cardGL` of the general linear group $\mathrm{GL}_r(\mathbb{F}_q)$, the matrix rank counting function `Matrix.rankCount`, and Landsberg's theorem (`Matrix.natCard_rank_eq_prod`, `Matrix.natCard_rank_eq`, `Matrix.natCard_fin_rank_eq`, `Matrix.sum_rankCount_eq_pow`).
- The matrix rank generating polynomial `Matrix.rankPoly` over $\mathbb{Z}$ with row-step and square-matrix recurrences (`Matrix.rankPoly_succ_left`, `Matrix.rankPoly_succ_sq`, `Matrix.rankPoly_sq_rec`).
- Concrete finite-field non-vacuity witnesses over $\mathbb{F}_2$ and $\mathbb{F}_3$.

**Main declarations**

- `prod_sub_mul_pow_eq_sum_qBinom`, `prod_one_sub_mul_pow_eq_sum_qBinom`, `qBinom_add_eq_sum`: Cauchy finite $q$-binomial theorem and algebraic $q$-Vandermonde convolution for `qBinom`.
- `qPochhammerPoly`, `qPochhammerPoly_def`, `qPochhammerPoly_zero`, `qPochhammerPoly_succ`, `qPochhammerPoly_eval`, `qPochhammerPoly_eq_sum_monomial`, `qPochhammerPoly_coeff`: finite $q$-Pochhammer polynomial $\prod_{i=0}^{n-1} (1 - q^i X)$ and its expansion.
- `Matrix.cardGL`, `Matrix.cardGL_def`, `Matrix.cardGL_zero`, `Matrix.cardGL_one`, `Matrix.cardGL_succ`, `Matrix.cardGL_pos`, `Matrix.natCard_GL_eq_cardGL`: general linear group cardinality over $\mathbb{F}_q$.
- `Matrix.rankCount`, `Matrix.rankCount_def`, `Matrix.rankCount_zero_rank`, `Matrix.rankCount_comm`, `Matrix.rankCount_eq_zero_of_lt_left`, `Matrix.rankCount_eq_zero_of_lt_right`, `Matrix.rankCount_pos`, `Matrix.rankCount_pos_iff`, `Matrix.qBinom_mul_cardGL`, `Matrix.rankCount_eq_qBinom_mul_prod`, `Matrix.rankCount_eq_prod_mul_qBinom`, `Matrix.rankCount_cast_eq_prod_div`, `Matrix.rankCount_rat_eq_prod_div`: matrix rank counting function, product forms, and field/rational formulas.
- `Matrix.natCard_rank_eq_prod`, `Matrix.natCard_rank_rat_eq_prod_div`, `Matrix.natCard_rank_eq`, `Matrix.natCard_fin_rank_eq`, `Matrix.sum_rankCount_eq_pow`: Landsberg's rank-counting theorem over finite fields and total matrix-count identity.
- `Matrix.rankPoly`, `Matrix.rankPoly_def`, `Matrix.rankPoly_zero_left`, `Matrix.rankPoly_zero_right`, `Matrix.rankPoly_comm`, `Matrix.rankPoly_coeff`, `Matrix.rankPoly_eval_one`, `Matrix.rankCount_succ_left_zero`, `Matrix.rankCount_succ_left_succ`, `Matrix.rankPoly_succ_left`, `Matrix.rankPoly_succ_sq`, `Matrix.rankPoly_sq_rec`: matrix rank generating polynomial and row/square recurrences.
- `Matrix.natCard_fin_two_two_rank_zero_zmod_two`, `Matrix.natCard_fin_two_two_rank_one_zmod_two`, `Matrix.natCard_fin_two_two_rank_two_zmod_two`, `Matrix.natCard_fin_two_three_rank_two_zmod_two`, `Matrix.natCard_fin_two_two_rank_one_zmod_three`: concrete finite-field witnesses over $\mathbb{F}_2$ and $\mathbb{F}_3$.

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Landsberg 1893](https://doi.org/10.1515/crll.1893.111.87), *Ueber eine Anzahlbestimmung und eine damit zusammenhängende Reihe*


### Weighted Composition Expansion of Gaussian Binomial Coefficients

`PaperLib.LinearAlgebra.FiniteDimensional.QBinomComposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteDimensional/QBinomComposition.lean) · 28 public theorems · 2 definitions · 421 lines

This module develops the bounded weak-composition expansion of Gaussian $q$-binomial coefficients `qBinom` over arbitrary semirings and its application to finite-field matrix rank enumeration, proved entirely under standard Lean axioms:

- Bounded weak compositions `qBinomWComp r k` of weight at most $k$ into $r$ parts (`Fin r → ℕ` with $\sum_{i=0}^{r-1} j_i \le k$), membership and coordinate bounds, boundary singleton evaluations, and the weighted exponent function `qBinomWCompWeight`.
- The weighted composition expansion `qBinom_add_eq_sum_wComp` proving $\binom{r + k}{r}_q = \sum_{j \in \mathcal{C}(r, k)} q^{\sum_{i=0}^{r-1} (i + 1) j_i}$ over any semiring $R$, its guarded and unconditional piecewise forms for $\binom{m}{r}_q$, and the $q = 1$ cardinality specialization counting bounded weak compositions by $\binom{r + k}{r}$.
- The division-free weighted composition formula for Landsberg's matrix rank count `Matrix.rankCount` and its finite-field and prime-field specializations.
- Concrete evaluation witnesses over $\mathbb{F}_2$ and a boundary sharpness witness at $m = 1 < 2 = r$ showing why $r \le m$ is needed in the truncated-subtraction formula.

**Main definitions**

- `qBinomWComp`: the finite set of bounded weak compositions $j : \mathrm{Fin}\, r \to \mathbb{N}$ satisfying $\sum_{i=0}^{r-1} j_i \le k$.
- `qBinomWCompWeight`: the weighted exponent $\sum_{i=0}^{r-1} (i + 1) j_i$ attached to a tuple $j : \mathrm{Fin}\, r \to \mathbb{N}$.

**Main results**

- `qBinom_add_eq_sum_wComp`, `qBinom_eq_sum_wComp_of_le`, `qBinom_eq_ite_sum_wComp`: weighted composition expansion of `qBinom` over any semiring $R$.
- `card_qBinomWComp`, `Nat.choose_eq_card_qBinomWComp`, `Nat.choose_eq_card_qBinomWComp_sub`: binomial cardinality of `qBinomWComp`.
- `Matrix.rankCount_eq_prod_mul_sum_wComp`, `Matrix.rankCount_eq_ite_prod_mul_sum_wComp`, `Matrix.natCard_rank_eq_prod_mul_sum_wComp`, `Matrix.natCard_fin_rank_eq_prod_mul_sum_wComp`, `Matrix.natCard_fin_rank_zmod_eq_prod_mul_sum_wComp`: weighted composition formulas for `Matrix.rankCount` and finite-field matrix rank counts.

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Landsberg 1893](https://doi.org/10.1515/crll.1893.111.87), *Ueber eine Anzahlbestimmung und eine damit zusammenhängende Reihe*


### Gaussian Binomial Inversion and Projective Spanning Subset Enumeration

`PaperLib.LinearAlgebra.FiniteDimensional.QBinomialInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteDimensional/QBinomialInversion.lean) · 15 public theorems · 1 definitions · 787 lines

This module develops $q$-binomial inversion over arbitrary commutative rings, Möbius inversion on the subspace lattice of a finite-dimensional left vector space over a finite division ring, and the exact enumeration of $s$-element spanning subsets of finite projective spaces, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- **Algebraic $q$-binomial identities and inversion**: the product identity $\binom{n}{k}_q \prod_{j=0}^{k-1} (q^{j+1} - 1) = \prod_{j=0}^{k-1} (q^{n-j} - 1)$ over any commutative ring, the subset-chain identity $\binom{r}{t}_q \binom{t}{u}_q = \binom{r}{u}_q \binom{r - u}{t - u}_q$ ($u \le t \le r$) over any commutative semiring, alternating $q$-binomial orthogonality $\sum_{d=0}^m (-1)^{m-d} q^{\binom{m-d}{2}} \binom{m}{d}_q = \delta_{m, 0}$, and the Gaussian $q$-binomial inversion equivalence.
- **Subspace-lattice Möbius inversion over finite division rings**: locally finite order structure on `Submodule F V`, interval orthogonality $\sum_{T \in [U, W]} (-1)^{\dim_F W - \dim_F T} q^{\binom{\dim_F W - \dim_F T}{2}} = \delta_{U, W}$ for $U \le W$, and Möbius inversion on intervals $[U, W]$ and at $\top = V$.
- **Projective spanning-subset enumeration**: finite-type instance and point count $|\mathbb{P}(V)| = \binom{\dim_F V}{1}_q$, the count `Projectivization.spanningSubsetCount` of $s$-element spanning subsets of $\mathbb{P}(V)$, its closed alternating $q$-binomial formula, dimension invariance, and concrete Fano-plane $\mathbb{P}(\mathbb{F}_2^3)$ witnesses.

**Main definitions**

- `Projectivization.spanningSubsetCount`: the number of $s$-element subsets $S \subseteq \mathbb{P}(V)$ whose projective span equals $\top = \mathbb{P}(V)$.

**Main results**

- `qBinom.mul_prod_pow_sub_one`, `qBinom.mul_qBinom_eq`, `qBinom.alternating_sum_pow_choose_two`, `qBinom.inversion`, `qBinom.inversion_iff`: algebraic $q$-binomial identities and inversion over commutative semirings and rings.
- `Submodule.instLocallyFiniteOrder`, `Submodule.sum_Icc_neg_one_pow_mul_qBinom`, `Submodule.mobius_inversion_interval`, `Submodule.mobius_inversion_top`: subspace-lattice Möbius orthogonality and inversion over finite division rings.
- `Projectivization.instFintype`, `Projectivization.card_projectivization_eq_qBinom`, `Projectivization.spanningSubsetCount_def`, `Projectivization.spanningSubsetCount_zero`, `Projectivization.spanningSubsetCount_eq_of_finrank_eq`, `Projectivization.spanningSubsetCount_eq_sum`: projective point count, spanning-subset enumeration, and closed inversion formula.
- `Projectivization.spanningSubsetCount_zmod_two_fin_three_three`, `Projectivization.spanningSubsetCount_zmod_two_fin_three_two`: Fano-plane $\mathbb{P}(\mathbb{F}_2^3)$ witnesses ($28$ spanning triples and $0$ spanning pairs).

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Rota 1964](https://doi.org/10.1007/bf00531932), *On the foundations of combinatorial theory I. Theory of Möbius Functions*; [Stanley 1976](https://doi.org/10.1016/0097-3165(76)90028-5), *Binomial posets, Möbius inversion, and permutation enumeration*


### Real-Variable Gaussian Binomial Coefficients

`PaperLib.LinearAlgebra.FiniteDimensional.RealGaussianBinomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteDimensional/RealGaussianBinomial.lean) · 28 public theorems · 1 definitions · 432 lines

Flags: 1 formalization caveat

This module defines the real-variable Gaussian $q$-binomial coefficient `Real.realQBinom q m k` ($\binom{m}{k}_q$ for $q, m \in \mathbb{R}$ and $k \in \mathbb{N}$) by the falling $q$-product quotient $$\binom{m}{k}_q = \prod_{i=0}^{k-1} \frac{q^{m-i} - 1}{q^{k-i} - 1}$$ and develops its algebraic, order-theoretic, and topological API:

- Boundary evaluations at $k = 0$ and $k = 1$, quotient-of-products representation, and agreement with `qBinom q n k` for natural-number upper arguments when $q > 1$.
- Multiplicative absorption, telescopic upper-argument shift, and primary and dual real-variable $q$-Pascal recurrences for $q > 1$.
- Boundary vanishing at $m = k - 1$, diagonal evaluation at $m = k$, nonnegativity on $[k - 1, \infty)$, strict positivity on $(k - 1, \infty)$, strict monotonicity and injectivity on $[k - 1, \infty)$ for $k \ge 1$ and $q > 1$, continuity in $m$ for $q > 0$, and intermediate-value surjectivity onto $[0, \infty)$.
- Concrete evaluation and non-integer preimage witnesses at $q = 2$.

**Main declarations**

- `Real.realQBinom`, `Real.realQBinom_def`, `Real.realQBinom_zero_right`, `Real.realQBinom_one_right`: definition and boundary evaluations of the real-variable Gaussian $q$-binomial coefficient.
- `Real.realQBinom_eq_prod_div_prod`, `Real.realQBinom_natCast`, `Real.realQBinom_natCast_both`: product-quotient representation and compatibility bridges to `qBinom` at natural-number arguments.
- `Real.mul_realQBinom_succ`, `Real.mul_realQBinom_of_pos`, `Real.mul_realQBinom_sub_one`, `Real.realQBinom_succ`, `Real.realQBinom_eq_pow_mul_sub_one_add`, `Real.realQBinom_succ_dual`, `Real.realQBinom_eq_rpow_mul_sub_one_add`: multiplicative absorption, telescopic shift, and primary and dual real $q$-Pascal identities.
- `Real.realQBinom_self_sub_one`, `Real.realQBinom_self`, `Real.realQBinom_nonneg_of_sub_one_le`, `Real.realQBinom_pos_of_sub_one_lt`, `Real.strictMonoOn_realQBinom`, `Real.monotoneOn_realQBinom`, `Real.realQBinom_injOn`, `Real.realQBinom_le_iff_le`, `Real.realQBinom_lt_iff_lt`, `Real.realQBinom_eq_qBinom_iff`, `Real.realQBinom_eq_natCast_iff`, `Real.continuous_realQBinom`, `Real.exists_realQBinom_eq`: boundary values, sign, strict and weak monotonicity, order-reflection equivalences, continuity, and surjectivity onto $[0, \infty)$ on $[k - 1, \infty)$.
- `Real.realQBinom_two_three_two`, `Real.exists_realQBinom_two_eq_five`: concrete witnesses at $q = 2$.

**Sources**: [Kac & Cheung 2002](https://doi.org/10.1007/978-1-4613-0071-7), *Quantum Calculus*; [Chowdhury & Patkós 2009](https://doi.org/10.1016/j.jcta.2009.10.010), *Shadows and intersections in vector spaces*


### Finite-Field Matrix Row-Space Fibers, Row-Extension Enumeration, and Vector Avoidance

`PaperLib.LinearAlgebra.FiniteDimensional.RowSpaceCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteDimensional/RowSpaceCount.lean) · 15 public theorems · 1 definitions · 744 lines

This module extends `PaperLib.LinearAlgebra.FiniteDimensional.MatrixRankCount` with closed-form enumeration theorems for matrices over finite fields with prescribed row space, vertical row-extension rank, prescribed row-subset rank, and nonzero-vector row-space incidence and avoidance. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `Matrix.finrank_range_vecMulLinear`: over any field $F$ and finite index types $m, n$, the dimension of the row space `LinearMap.range A.vecMulLinear` of $A \in F^{m \times n}$ equals `A.rank`.
- `Matrix.natCard_range_vecMulLinear_eq`, `Matrix.card_range_vecMulLinear_eq`: over a finite field $F$ of cardinality $q = |F|$, the fiber of $m \times n$ matrices with prescribed $r$-dimensional row space $U \le F^n$ has cardinality $\prod_{i=0}^{r-1} (q^{|m|} - q^i)$ for $r \le |m|$ and $0$ otherwise.
- `Matrix.range_vecMulLinear_fromRows`, `Matrix.rank_le_fromRows_rank`, `Matrix.rank_le_fromRows_rank_right`, `Matrix.natCard_fromRows_rank_eq`: row-space additivity, rank monotonicity, and fixed-top-block row-extension rank fiber enumeration for `Matrix.fromRows`.
- `Matrix.natCard_rank_eq_and_submatrix_inl_rank_eq`, `Matrix.natCard_rank_eq_and_submatrix_rank_eq`: enumeration of rank-$R$ matrices whose restriction to `Sum.inl` or an arbitrary row `Finset` $S$ has rank $r_1$.
- `Matrix.natCard_rank_eq_and_mem_range_vecMulLinear`, `Matrix.natCard_rank_eq_and_notMem_range_vecMulLinear`: fixed-rank row-space incidence and avoidance identities for any nonzero vector $v \in F^n \setminus \{0\}$.
- `Matrix.natCard_rank_one_and_notMem_range_vecMulLinear_fin_two_zmod_two`, `Matrix.natCard_rank_two_and_notMem_range_vecMulLinear_fin_two_fin_three_zmod_two`, `Matrix.nontrivial_rank_one_and_notMem_range_vecMulLinear_fin_two_zmod_two`, `Matrix.nontrivial_rank_two_and_notMem_range_vecMulLinear_fin_two_fin_three_zmod_two`: concrete vector-avoidance counts ($6$ and $24$) and nontriviality corollaries over `ZMod 2`.

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Landsberg 1893](https://doi.org/10.1515/crll.1893.111.87), *Ueber eine Anzahlbestimmung und eine damit zusammenhängende Reihe*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*


### Subspace Intersection Existence and Enumeration over Division Rings

`PaperLib.LinearAlgebra.FiniteDimensional.SubspaceCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteDimensional/SubspaceCount.lean) · 22 public theorems · 0 definitions · 712 lines

This module develops the existence, dimension-bound characterization, and enumeration of subspaces over arbitrary and finite division rings on top of the Gaussian $q$-binomial coefficients `qBinom`:

- Over any division ring $F$, adjoining a single vector outside $b \sqcup a$ leaves the intersection with $a$ unchanged (`Submodule.sup_span_singleton_inf_eq_of_notMem_sup`, `Submodule.notMem_sup_of_le_of_inf_le`, `Submodule.sup_span_singleton_eq_of_le_of_finrank_eq`).
- Over any division ring $F$ and finite-dimensional left vector space $V$, sharp dimension-bound characterizations govern the existence of subspaces contained in $a$, subspaces meeting $a$ in a prescribed subspace $w \le a$, and $k$-dimensional subspaces meeting $a$ in dimension $h$ (`Submodule.exists_le_and_finrank_eq`, `Submodule.exists_le_and_finrank_eq_iff`, `Submodule.exists_finrank_eq_add_and_inf_eq`, `Submodule.exists_finrank_eq_add_and_inf_eq_iff`, `Submodule.exists_finrank_eq_and_finrank_inf_eq`, `Submodule.exists_finrank_eq_and_finrank_inf_eq_iff`).
- Over a finite division ring $F$ of cardinality $q$, both `Finset`-filter and `Nat.card` formulas enumerate $k$-dimensional subspaces, $h$-dimensional subspaces of $a$, subspaces in an order interval $[u, a]$, subspaces of prescribed dimension and exact intersection $b \sqcap a = w$, and $k$-dimensional subspaces meeting $a$ in dimension $h$ (`Submodule.card_finrank_eq_add_and_inf_eq`, `Submodule.card_finrank_eq`, `Submodule.card_le_and_finrank_eq`, `Submodule.card_le_and_le_and_finrank_eq`, `Submodule.card_finrank_eq_and_finrank_inf_eq`, `Submodule.natCard_finrank_eq_add_and_inf_eq`, `Submodule.natCard_finrank_eq`, `Submodule.natCard_le_and_finrank_eq`, `Submodule.natCard_le_and_le_and_finrank_eq`, `Submodule.natCard_finrank_eq_and_finrank_inf_eq`).
- Double-counting $k$-dimensional subspaces of $V$ according to their intersection dimension with $a \le V$ yields the $q$-Vandermonde identity (`Submodule.qBinom_eq_sum_finrank_inf`), and specializing to $\mathbb{F}_2^3$ evaluates the counts of lines and planes to $7$ (`Submodule.natCard_finrank_one_zmod_two_fin_three`, `Submodule.natCard_finrank_two_zmod_two_fin_three`).

**Main declarations**

- `Submodule.sup_span_singleton_inf_eq_of_notMem_sup`, `Submodule.notMem_sup_of_le_of_inf_le`, `Submodule.sup_span_singleton_eq_of_le_of_finrank_eq`: intersection invariance and hyperplane complement lemmas for adjoining a single vector over a division ring.
- `Submodule.exists_le_and_finrank_eq`, `Submodule.exists_le_and_finrank_eq_iff`, `Submodule.exists_finrank_eq_add_and_inf_eq`, `Submodule.exists_finrank_eq_add_and_inf_eq_iff`, `Submodule.exists_finrank_eq_and_finrank_inf_eq`, `Submodule.exists_finrank_eq_and_finrank_inf_eq_iff`: existence and exact dimension-inequality characterizations of subspaces with prescribed containment, exact intersection, or intersection dimension over a division ring.
- `Submodule.card_finrank_eq_add_and_inf_eq`, `Submodule.card_finrank_eq`, `Submodule.card_le_and_finrank_eq`, `Submodule.card_le_and_le_and_finrank_eq`, `Submodule.card_finrank_eq_and_finrank_inf_eq`: `Finset`-filter subspace, interval, and prescribed-intersection counting formulas over a finite division ring.
- `Submodule.natCard_finrank_eq_add_and_inf_eq`, `Submodule.natCard_finrank_eq`, `Submodule.natCard_le_and_finrank_eq`, `Submodule.natCard_le_and_le_and_finrank_eq`, `Submodule.natCard_finrank_eq_and_finrank_inf_eq`: `Nat.card` subspace, interval, and prescribed-intersection counting formulas over a finite division ring.
- `Submodule.qBinom_eq_sum_finrank_inf`: $q$-Vandermonde convolution identity obtained by partitioning $k$-dimensional subspaces by intersection dimension with a fixed subspace.
- `Submodule.natCard_finrank_one_zmod_two_fin_three`, `Submodule.natCard_finrank_two_zmod_two_fin_three`: concrete evaluation of the $7$ lines and $7$ planes of the Fano geometry on $\mathbb{F}_2^3$.

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Landsberg 1893](https://doi.org/10.1515/crll.1893.111.87), *Ueber eine Anzahlbestimmung und eine damit zusammenhängende Reihe*


### Linear Coverings and Subspace Avoidance

`PaperLib.LinearAlgebra.FiniteDimensional.SubspaceCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteDimensional/SubspaceCovering.lean) · 31 public theorems · 1 definitions · 581 lines

Set-theoretic coverings of additive subgroups and submodules by families of substructures satisfy sharp algebraic and cardinal obstructions:

- **Binary union avoidance** (`PaperLib.AddSubgroup.subset_union`, `PaperLib.AddSubgroup.le_or_le_of_subset_union`, `PaperLib.Submodule.subset_union`, `PaperLib.Submodule.eq_top_or_eq_top_of_union_eq_univ`): an additive subgroup (not necessarily abelian) or left submodule over any ring is contained in the union of two substructures if and only if it is contained in one of them.
- **Vandermonde moment-curve spanning and Khare--Clark infinite-cardinal subspace avoidance** (`PaperLib.Submodule.span_range_le_of_injective_sum_pow_smul_mem`, `PaperLib.Submodule.exists_le_of_fg_of_subset_iUnion_of_card_lt`, `PaperLib.Submodule.exists_le_of_fg_of_subset_iUnion_of_card_lt'`, `PaperLib.Submodule.exists_mem_forall_notMem_of_fg_of_card_lt`, `PaperLib.Submodule.exists_eq_top_of_finite_of_iUnion_eq_univ_of_card_lt`, `PaperLib.Submodule.exists_eq_top_of_finite_of_iUnion_eq_univ_of_card_lt'`, `PaperLib.Submodule.exists_forall_notMem_of_finite_of_forall_ne_top_of_card_lt`, `PaperLib.Module.Dual.exists_forall_ne_zero_of_finite_of_card_lt`): a finitely generated subspace `V` over an infinite field `K` cannot be covered by fewer than `#K` subspaces without lying wholly inside one of them, with no cofinality restriction on `#K`.
- **Finite and countable specializations** (`PaperLib.Submodule.exists_le_of_subset_iUnion_of_finite`, `PaperLib.Cardinal.mk_nat_lt_mk_real`, `PaperLib.Cardinal.mk_nat_lt_mk_complex`, `PaperLib.Submodule.exists_le_of_fg_of_subset_iUnion_of_countable`, `PaperLib.Submodule.exists_eq_top_of_finite_of_iUnion_eq_univ_of_countable`, `PaperLib.Submodule.exists_le_of_fg_of_subset_iUnion_real`, `PaperLib.Submodule.exists_eq_top_of_finite_of_iUnion_eq_univ_real`, `PaperLib.Submodule.exists_le_of_fg_of_subset_iUnion_complex`, `PaperLib.Submodule.exists_eq_top_of_finite_of_iUnion_eq_univ_complex`): finite-index union avoidance over arbitrary infinite division rings (without finite generation) and countable subspace avoidance over uncountable fields, `ℝ`, and `ℂ`.
- **Sharpness witnesses** (`PaperLib.Finsupp.iUnion_supported_range_eq_univ`, `PaperLib.Finsupp.supported_range_ne_top`, `PaperLib.Submodule.iUnion_supported_range_complex_sharp`, `PaperLib.Submodule.planarLineCover`, `PaperLib.Submodule.iUnion_planarLineCover_eq_univ`, `PaperLib.Submodule.planarLineCover_ne_top`, `PaperLib.Submodule.planarLineCover_infinite_sharp`, `PaperLib.Submodule.planarLineCover_complex_sharp`): `ℕ →₀ ℂ` is covered by countably many proper coordinate subspaces despite `#ℕ < #ℂ` (showing `V.FG` / `Module.Finite` is essential), while `ℂ × ℂ` is covered by `#(Option ℂ) = #ℂ` proper lines (showing `#ι < #K` is sharp).

**Main declarations**

- `PaperLib.AddSubgroup.subset_union`, `PaperLib.AddSubgroup.le_or_le_of_subset_union`: binary subgroup union avoidance.
- `PaperLib.Submodule.subset_union`, `PaperLib.Submodule.eq_top_or_eq_top_of_union_eq_univ`: binary submodule union characterization and ambient union corollary.
- `PaperLib.Submodule.span_range_le_of_injective_sum_pow_smul_mem`: Vandermonde moment-curve spanning over an arbitrary field.
- `PaperLib.Submodule.exists_le_of_fg_of_subset_iUnion_of_card_lt`, `PaperLib.Submodule.exists_le_of_fg_of_subset_iUnion_of_card_lt'`, `PaperLib.Submodule.exists_mem_forall_notMem_of_fg_of_card_lt`, `PaperLib.Submodule.exists_eq_top_of_finite_of_iUnion_eq_univ_of_card_lt`, `PaperLib.Submodule.exists_eq_top_of_finite_of_iUnion_eq_univ_of_card_lt'`, `PaperLib.Submodule.exists_forall_notMem_of_finite_of_forall_ne_top_of_card_lt`, `PaperLib.Module.Dual.exists_forall_ne_zero_of_finite_of_card_lt`: Khare--Clark infinite-cardinal subspace covering, vector avoidance, and dual functional nonvanishing.
- `PaperLib.Submodule.exists_le_of_subset_iUnion_of_finite`, `PaperLib.Cardinal.mk_nat_lt_mk_real`, `PaperLib.Cardinal.mk_nat_lt_mk_complex`, `PaperLib.Submodule.exists_le_of_fg_of_subset_iUnion_of_countable`, `PaperLib.Submodule.exists_eq_top_of_finite_of_iUnion_eq_univ_of_countable`, `PaperLib.Submodule.exists_le_of_fg_of_subset_iUnion_real`, `PaperLib.Submodule.exists_eq_top_of_finite_of_iUnion_eq_univ_real`, `PaperLib.Submodule.exists_le_of_fg_of_subset_iUnion_complex`, `PaperLib.Submodule.exists_eq_top_of_finite_of_iUnion_eq_univ_complex`: finite-index and countable-index covering specializations.
- `PaperLib.Finsupp.iUnion_supported_range_eq_univ`, `PaperLib.Finsupp.supported_range_ne_top`, `PaperLib.Submodule.iUnion_supported_range_complex_sharp`, `PaperLib.Submodule.planarLineCover`, `PaperLib.Submodule.planarLineCover_def`, `PaperLib.Submodule.planarLineCover_none`, `PaperLib.Submodule.planarLineCover_some`, `PaperLib.Submodule.iUnion_planarLineCover_eq_univ`, `PaperLib.Submodule.planarLineCover_ne_top`, `PaperLib.Submodule.planarLineCover_infinite_sharp`, `PaperLib.Submodule.planarLineCover_complex_sharp`: infinite-dimensional and equal-cardinality sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves that an additive subgroup contained in a union of two subgroups lies in one of them, together with cardinal subspace avoidance via Vandermonde determinants. (3 declarations; Bourbaki 1989; Eisenbud 1995)

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Cauchy $q$-Binomial Product Identity, Subspace Lattice Möbius Function, and Hall Radical Vanishing

`PaperLib.LinearAlgebra.FiniteDimensional.SubspaceMobius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteDimensional/SubspaceMobius.lean) · 14 public theorems · 0 definitions · 465 lines

This module develops the Cauchy–Rothe $q$-binomial product identity, Philip Hall's closed formula for the Möbius function and Euler characteristic of the subspace lattice of a finite-dimensional vector space over a finite division ring, and Hall's atom-join, coatom-meet, and `Order.radical` Möbius vanishing theorems on locally finite complete lattices:

- **Cauchy–Rothe $q$-binomial product and alternating sum**: over any commutative ring $R$, the generating product $\prod_{j=0}^{n-1} (1 - q^j x) = \prod_{j=0}^{n-1} (1 - x q^j)$ expands as $\sum_{k=0}^n (-1)^k q^{\binom{k}{2}} \binom{n}{k}_q x^k$ (`Finset.prod_one_sub_pow_mul_eq_sum_qBinom`, `Finset.prod_one_sub_mul_pow_eq_sum_qBinom`); specializing the universal identity over $\mathbb{Z}[X]$ at $x = 1$ and pushing forward along $\mathbb{Z}[X] \to R$ yields $\sum_{k=0}^n (-1)^k q^{\binom{k}{2}} \binom{n}{k}_q = [n = 0]$ over any associative unital ring $R$ (`Finset.sum_alternating_pow_choose_two_qBinom`).
- **Hall's Möbius function on finite-dimensional subspace lattices**: every finitely generated module over a finite semiring has a locally finite submodule lattice (`Submodule.instLocallyFiniteOrderOfFinite`, scoped to `Submodule`), and for any finite division ring $F$ of cardinality $q = \mathrm{Nat.card}\, F$, finite-dimensional left $F$-vector space $V$, and associative unital ring $\mathbb{k}$, the Möbius function on `Submodule F V` is $\mu_{\mathbb{k}}(U, W) = (-1)^d q^{\binom{d}{2}}$ for $U \le W$ of codimension $d = \dim_F W - \dim_F U$ and $0$ otherwise (`IncidenceAlgebra.mu_submodule_apply`, `IncidenceAlgebra.mu_submodule_of_le`), with Euler characteristic $\chi_{\mathbb{k}}(\mathrm{Submodule}\, F\, V) = (-1)^{\dim_F V} q^{\binom{\dim_F V}{2}}$ (`IncidenceAlgebra.eulerChar_submodule`).
- **Hall's atom-join, coatom-meet, and `Order.radical` Möbius vanishing**: in any locally finite complete lattice $\alpha$ and associative unital ring $\mathbb{k}$, localizing Weisner's theorem to closed intervals shows $\mu_{\mathbb{k}}(\bot, x) = 0$ whenever $x$ is not the supremum of the atoms below it (`IncidenceAlgebra.mu_bot_eq_zero_of_sSup_atoms_ne`, and in particular whenever $x \not\le \bigsqcup \{a \mid \mathrm{IsAtom}\, a\}$, `IncidenceAlgebra.mu_bot_eq_zero_of_not_le_sSup_atoms`); order duality yields $\mu_{\mathbb{k}}(x, \top) = 0$ whenever $x$ is not the infimum of the coatoms above it (`IncidenceAlgebra.mu_top_eq_zero_of_sInf_coatoms_ne`), and in particular whenever $\mathrm{Order.radical}\, \alpha \not\le x$ (`IncidenceAlgebra.mu_top_eq_zero_of_not_radical_le`).
- **Concrete non-vacuity and sharpness witnesses**: exact evaluation $\chi_{\mathbb{Z}}(\mathrm{Submodule}\, \mathbb{F}_2\, \mathbb{F}_2^3) = -8$ (`IncidenceAlgebra.eulerChar_submodule_zmod_two_fin_three`) and radical-vanishing sharpness on `Fin 3`, where $\mathrm{Order.radical}\,(\mathrm{Fin}\, 3) = 1 \not\le 0$ forces $\mu_{\mathbb{Z}}(0, 2) = 0$ while $\mu_{\mathbb{Z}}(1, 2) = -1 \ne 0$ (`Order.radical_fin_three`, `IncidenceAlgebra.mu_fin_three_zero_two`, `IncidenceAlgebra.mu_fin_three_one_two`).

**Main declarations**

- `Finset.prod_one_sub_pow_mul_eq_sum_qBinom`, `Finset.prod_one_sub_mul_pow_eq_sum_qBinom`, `Finset.sum_alternating_pow_choose_two_qBinom`: Cauchy–Rothe $q$-binomial product identities over commutative rings and alternating Gaussian binomial vanishing over arbitrary rings.
- `Submodule.instLocallyFiniteOrderOfFinite`, `IncidenceAlgebra.mu_submodule_apply`, `IncidenceAlgebra.mu_submodule_of_le`, `IncidenceAlgebra.eulerChar_submodule`: scoped locally finite order instance and Hall's Möbius and Euler characteristic formulas on finite-dimensional subspace lattices over finite division rings.
- `IncidenceAlgebra.mu_bot_eq_zero_of_sSup_atoms_ne`, `IncidenceAlgebra.mu_bot_eq_zero_of_not_le_sSup_atoms`, `IncidenceAlgebra.mu_top_eq_zero_of_sInf_coatoms_ne`, `IncidenceAlgebra.mu_top_eq_zero_of_not_radical_le`: Hall's atom-join, coatom-meet, and `Order.radical` Möbius vanishing theorems on locally finite complete lattices.
- `IncidenceAlgebra.eulerChar_submodule_zmod_two_fin_three`, `Order.radical_fin_three`, `IncidenceAlgebra.mu_fin_three_zero_two`, `IncidenceAlgebra.mu_fin_three_one_two`: concrete subspace Euler characteristic and radical-vanishing sharpness witnesses.

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Hall 1936](https://doi.org/10.1093/qmath/os-7.1.134), *The Eulerian functions of a group*; [Rota 1964](https://doi.org/10.1007/bf00531932), *On the foundations of combinatorial theory I. Theory of Möbius Functions*


### Möbius Inversion on Finite-Dimensional Subspace Lattices

`PaperLib.LinearAlgebra.FiniteDimensional.SubspaceMobiusExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteDimensional/SubspaceMobiusExt.lean) · 15 public theorems · 1 definitions · 824 lines

This module establishes the explicit Möbius function and interval inversion formulas on the subspace lattice `Submodule F V` of a finite-dimensional left vector space $V$ over a finite division ring $F$ of cardinality $q = |F|$, together with counting applications, proved entirely under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- **Alternating Gaussian binomial vanishing**: specializing the $q$-binomial theorem `prod_one_sub_mul_pow_eq_sum_qBinom` at $z = 1$ yields $\sum_{k=0}^{n} (-1)^k q^{\binom{k}{2}} \binom{n}{k}_q = \delta_{n, 0}$.
- **Subspace lattice Möbius function & inversion**: for $U, W \le V$, the lattice Möbius coefficient `Submodule.mobiusCoeff` equals $(-1)^{\dim W - \dim U} q^{\binom{\dim W - \dim U}{2}}$ when $U \le W$ and $0$ otherwise. We prove both interval orthogonality identities, lower and upper Möbius inversion on `Submodule F V` (`Submodule.moebius_lower_inversion_iff`, `Submodule.moebius_upper_inversion_iff`), and the identification with `IncidenceAlgebra.mu ℤ U W` (`IncidenceAlgebra.mu_submodule_eq`).
- **Spanning tuples, matrix column spaces, and join complements**: inverting along containment gives the exact integer formula for the number of $\iota$-indexed tuples spanning a given subspace $U$ (`Submodule.natCard_span_range_eq`), the number of matrices `M : Matrix ρ ι F` with column space `U` (`Matrix.natCard_colSpan_eq`), and the number of $v$-dimensional subspaces $W \le V$ joining with $U$ to the whole space $V$ (`Submodule.natCard_sup_eq_top_and_finrank_eq`).

**Main definitions**

- `Submodule.mobiusCoeff`: explicit integer-valued subspace-lattice Möbius coefficient `(-1)^(dim W - dim U) * |F|^((dim W - dim U).choose 2)` for `U ≤ W` and `0` otherwise.

**Main results**

- `Submodule.sum_neg_one_pow_mul_pow_choose_two_mul_qBinom`, `Submodule.sum_neg_one_pow_sub_mul_pow_choose_two_mul_qBinom`: alternating $q$-binomial identities.
- `Submodule.mobiusCoeff_def`, `Submodule.mobiusCoeff_self`, `Submodule.mobiusCoeff_of_le`, `Submodule.mobiusCoeff_of_not_le`: defining characterization and evaluation lemmas for `Submodule.mobiusCoeff`.
- `Submodule.sum_mobiusCoeff_Icc_left`, `Submodule.sum_mobiusCoeff_Icc_right`: left and right interval orthogonality on `Submodule F V`.
- `Submodule.moebius_lower_inversion_iff`, `Submodule.moebius_upper_inversion_iff`: lower and upper Möbius inversion on `Submodule F V`.
- `IncidenceAlgebra.mu_submodule_eq`: equality of `IncidenceAlgebra.mu ℤ U W` and `Submodule.mobiusCoeff F U W`.
- `Submodule.natCard_span_range_eq`, `Matrix.natCard_colSpan_eq`, `Submodule.natCard_sup_eq_top_and_finrank_eq`: spanning tuple, column-space, and join-complement enumeration formulas.
- `Submodule.mobiusCoeff_zmod_two_fin_two_witness`: concrete non-vacuity witness on $\mathbb{F}_2^2$.

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Hall 1936](https://doi.org/10.1093/qmath/os-7.1.134), *The Eulerian functions of a group*; [Rota 1964](https://doi.org/10.1007/bf00531932), *On the foundations of combinatorial theory I. Theory of Möbius Functions*; [Stanley 1976](https://doi.org/10.1016/0097-3165(76)90028-5), *Binomial posets, Möbius inversion, and permutation enumeration*


### Zero-Padding Dimension Augmentation

`PaperLib.LinearAlgebra.FiniteDimensional.ZeroPadding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FiniteDimensional/ZeroPadding.lean) · 52 public theorems · 7 definitions · 563 lines

This module develops product-space, coordinate-space, and Euclidean $\ell_2$ zero-padding dimension augmentation and prefix-retraction maps embedding low-dimensional domains into higher-dimensional ambient spaces, establishing their bridges to `Function.ExtendByZero.linearMap` and `LinearIsometry.piLpExtendByZero`, left-inverse retraction identities, supremum-seminorm and Euclidean $\ell_2$-seminorm isometries, inner-product preservation, and augmented set characterizations.

**Main declarations**

- `Prod.zeroPad`, `Prod.zeroPadSet`: product-space zero-padding map $x \mapsto (x, 0)$ into $E \times F$ and augmented set $\{(x, z) \in E \times F \mid x \in D \wedge z = 0\}$, with component projections, injectivity, Cartesian-product and image characterizations (`Prod.zeroPadSet_eq_prod`, `Prod.zeroPadSet_eq_image_zeroPad`), and product supremum-seminorm preservation (`Prod.norm_zeroPad`).
- `Pi.IsZeroPaddedFrom`: tail-vanishing predicate on $\mathrm{Fin}\, n \to R$ asserting $y_j = 0$ for all $j \ge m$, with zero, additive (`AddZeroClass`), and scalar-multiplication (`SMulZeroClass`) closure rules.
- `Pi.zeroPadLinearMap`, `Pi.augSet`: bundled $R$-linear coordinate zero-padding and prefix-extraction map $(\mathrm{Fin}\, m \to R) \to_R (\mathrm{Fin}\, n \to R)$, bridge to `Function.ExtendByZero.linearMap` along `Fin.castLE` (`Pi.zeroPadLinearMap_eq_extendByZero`), retraction and fixed-point characterizations, bilinear dot-product, sum-of-squares, squared coordinate seminorm, and supremum-seminorm preservation, and augmented set image characterization (`Pi.augSet_eq_image_zeroPadLinearMap`).
- `EuclideanSpace.zeroPadLinearMap`, `EuclideanSpace.zeroPadIsometry`: bundled $\mathbb{K}$-linear coordinate zero-padding and prefix-extraction map and, for $m \le n$, linear isometric embedding $\mathrm{EuclideanSpace}\, \mathbb{K}\, (\mathrm{Fin}\, m) \to_{\ell_2} \mathrm{EuclideanSpace}\, \mathbb{K}\, (\mathrm{Fin}\, n)$, bridged to `LinearIsometry.piLpExtendByZero` along `Fin.castLEEmb` (`EuclideanSpace.zeroPadIsometry_eq_piLpExtendByZero`), with left-inverse retraction, injectivity, $\ell_2$-seminorm preservation, and inner-product preservation.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*


