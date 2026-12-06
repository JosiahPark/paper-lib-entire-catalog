# Local Field — SerreInvariant – WeilHilbertCocycle

Area `PaperLib.NumberTheory.LocalField` of DeepMind's PaperLib: 94 modules, 2,956 public theorems, 853 definitions. This file is part 2 of 2 (11 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SerreInvariant` | 11 | Serre's Invariant and Classification of Compact $p$-Adic Analytic Manifolds |
| `SymmetricHaar` | 46 | Symmetric Matrix Lattices, Congruence Jacobians, and Matrix Hensel Square Roots |
| `SymmetricJordan` | 8 | Non-Dyadic Local Jordan Splitting and Invariant Uniqueness |
| `TateIntegral` | 62 | Haar Measure Normalization, Modular Scaling, and Tate's Local Zeta Integral |
| `TeichmullerSeries` | 102 | Teichmüller Digit Expansions and Equal-Characteristic Laurent Series |
| `TernaryCompactSO` | 28 | Compact Special Orthogonal Groups and Ternary Form Uniqueness over Local Fields |
| `TitsEmbedding` | 14 | Tits's Local-Field Embedding Theorem for Finitely Generated Fields |
| `UltrametricLattice` | 55 | Ultrametric Dual Lattices, Lattice Determinants, and Successive Maxima |
| `UltrametricOrthogonal` | 21 | Ultrametric Orthogonal Bases and Constructive Orthogonalization |
| `WeilConstant` | 35 | Local Quadratic Gauss Integrals and the Weil Constant |
| `WeilHilbertCocycle` | 30 | Weil's Hilbert-Symbol Cocycle and Non-Dyadic Local Gauss–Weil Evaluations |

### Serre's Invariant and Classification of Compact $p$-Adic Analytic Manifolds

`PaperLib.NumberTheory.LocalField.SerreInvariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LocalField/SerreInvariant.lean) · 11 public theorems · 2 definitions · 716 lines

Let $K$ be a nonarchimedean local field with valuation ring $\mathcal{O}_K$ and finite residue field $\kappa_K$ of cardinality $q = \lvert \kappa_K \rvert$. Building on the polydisc decomposition and existence of nowhere vanishing analytic top-forms and volume measures in `PaperLib.NumberTheory.LocalField.PadicFormExistence`, this module establishes the ball-partition congruence, defines the canonical Serre invariant, and completes Serre's 1965 classification theorem under standard Lean axioms:

1. **Ball-partition congruence (`PaperLib.LocalField.card_modEq_one_of_coordBall_partition`)**: Any finite pairwise disjoint partition of a coordinate ball $B_m(a) \subseteq K^n$ into coordinate subballs has cardinality congruent to $1 \pmod{q - 1}$.
2. **Modular reduction of $q$-adic rationals (`PaperLib.LocalField.qAdicMod`)**: Well-definedness (`PaperLib.LocalField.qAdicMod_eq_of_eq`), evaluation at $0$ and $q^z$ (`PaperLib.LocalField.qAdicMod_zero`, `PaperLib.LocalField.qAdicMod_zpow`), and finite additivity (`PaperLib.LocalField.qAdicMod_finset_sum`).
3. **Canonical Serre invariant and classification (`PaperLib.LocalField.serreInvariant`)**: The invariant $i(X) \in \mathbb{Z}/(q - 1)\mathbb{Z}$ satisfies $\mu_\omega(X) = a / q^b$ with $a \equiv i(X) \pmod{q - 1}$ for every nowhere vanishing analytic $n$-form $\omega$ and every volume measure $\mu_\omega$ (`PaperLib.LocalField.qAdicMod_volumeMeasure_eq_serreInvariant`, `PaperLib.LocalField.exists_univ_eq_div_pow_and_modEq_serreInvariant`), evaluates to $r \bmod (q - 1)$ on `DisjointPolydisc K r n` (`PaperLib.LocalField.serreInvariant_disjointPolydisc`), is invariant under analytic isomorphisms (`PaperLib.LocalField.serreInvariant_eq_of_analyticIso`), and completes the classification $r \cdot \mathcal{O}_K^n \cong r' \cdot \mathcal{O}_K^n \iff r \equiv r' \pmod{q - 1}$ for $r, r' \ge 1$ and $n \ge 1$ (`PaperLib.LocalField.modEq_of_disjointPolydisc_analyticIso`, `PaperLib.LocalField.disjointPolydisc_analyticIso_iff`).

**Main definitions**

- `PaperLib.LocalField.qAdicMod`: modular reduction of $q$-adic rationals modulo `q - 1`.
- `PaperLib.LocalField.serreInvariant`: canonical Serre invariant $i(X) \in \mathbb{Z}/(q - 1)\mathbb{Z}$.

**Main results**

- `PaperLib.LocalField.card_modEq_one_of_coordBall_partition`: every finite coordinate-ball partition of a coordinate ball has size congruent to `1` modulo `q - 1`.
- `PaperLib.LocalField.qAdicMod_eq_of_eq`, `PaperLib.LocalField.qAdicMod_zero`, `PaperLib.LocalField.qAdicMod_zpow`, `PaperLib.LocalField.qAdicMod_finset_sum`: evaluation and additivity properties of `qAdicMod`.
- `PaperLib.LocalField.qAdicMod_volumeMeasure_eq_serreInvariant`, `PaperLib.LocalField.exists_univ_eq_div_pow_and_modEq_serreInvariant`: form-independence of total volume modulo `q - 1`.
- `PaperLib.LocalField.serreInvariant_disjointPolydisc`, `PaperLib.LocalField.serreInvariant_eq_of_analyticIso`, `PaperLib.LocalField.modEq_of_disjointPolydisc_analyticIso`, `PaperLib.LocalField.disjointPolydisc_analyticIso_iff`: classification of compact $p$-adic analytic manifolds modulo `q - 1`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Serre's Invariant and Classification of Compact $p$-Adic Analytic Manifolds. (11 declarations; Bosch, Güntzer & Remmert 1984; Cassels 1986)

**Sources**: Bosch, Güntzer & Remmert 1984, *Non-Archimedean Analysis : A Systematic Approach to Rigid Analytic Geometry*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*


### Symmetric Matrix Lattices, Congruence Jacobians, and Matrix Hensel Square Roots

`PaperLib.NumberTheory.LocalField.SymmetricHaar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LocalField/SymmetricHaar.lean) · 46 public theorems · 19 definitions · 1,280 lines

Over a nonarchimedean local field $F$ with valuation ring $\mathcal{O}_F$, maximal ideal $\mathfrak{m}_F$, finite residue field $\kappa_F$ of cardinality $q = |\kappa_F|$, and normalized additive Haar measure $\mu_F$, this module develops the measure-theoretic and $\mathfrak{m}_F$-adic Hensel foundation of the symmetric matrix space $\mathrm{Sym}_n(F)$:

1. **Symmetric matrix space, fractional lattices, and normalized Haar measures**: $\mathrm{Sym}_n(F)$ as an $F$-submodule of $M_n(F)$, upper-triangular coordinate topological linear isomorphism $\mathrm{Sym}_n(F) \simeq_L F^{n(n+1)/2}$, open nondegenerate symmetric locus $S_n(F) = \{X \in \mathrm{Sym}_n(F) \mid \det X \neq 0\}$, compact open fractional lattices $M_n(\mathfrak{m}_F^k)$ and $\mathrm{Sym}_n(\mathfrak{m}_F^k)$, and canonical regular additive Haar measures normalized on $M_n(\mathcal{O}_F)$ and $\mathrm{Sym}_n(\mathcal{O}_F)$.
2. **Congruence Jacobian and nullity of the singular locus**: for every $g \in \mathrm{GL}_n(F)$ and $E \subseteq \mathrm{Sym}_n(F)$, the congruence actions $X \mapsto g X g^{\mathrm{T}}$ and $X \mapsto g^{\mathrm{T}} X g$ scale $\mu_{\mathrm{Sym}_n}$ by $|\det g|_F^{n+1}$, and the singular locus $\{X \in \mathrm{Sym}_n(F) \mid \det X = 0\}$ has measure zero.
3. **Non-dyadic matrix Hensel square root**: when $2 \in \mathcal{O}_F^\times$ and $Z \in M_m(\mathfrak{m}_F^r)$ ($r \ge 1$), the polynomial Newton iteration converges in $M_m(\mathcal{O}_F)$ to $R \in \mathrm{GL}_m(\mathcal{O}_F)$ with $R - I_m \in M_m(\mathfrak{m}_F^r)$, $R^2 = I_m + Z$, $R Z = Z R$, and $R S = S R^{\mathrm{T}}$ whenever $Z S = S Z^{\mathrm{T}}$.

**Main declarations**

- `IsNonarchimedeanLocalField.symSubmodule`, `IsNonarchimedeanLocalField.symCongr`, `IsNonarchimedeanLocalField.symCongrTranspose`, `IsNonarchimedeanLocalField.symUpperEquiv`, `IsNonarchimedeanLocalField.nondegSymSet`: symmetric matrix space, congruence actions, upper-triangular coordinate equivalence, and nondegenerate symmetric locus.
- `IsNonarchimedeanLocalField.matrixLattice`, `IsNonarchimedeanLocalField.symLattice`, `IsNonarchimedeanLocalField.matrixAddHaar`, `IsNonarchimedeanLocalField.symAddHaar`: fractional lattices and normalized additive Haar measures on $M_n(F)$ and $\mathrm{Sym}_n(F)$.
- `IsNonarchimedeanLocalField.symAddHaar_image_symCongr`, `IsNonarchimedeanLocalField.symAddHaar_image_symCongrTranspose`, `IsNonarchimedeanLocalField.symAddHaar_compl_nondegSymSet`: congruence Jacobian $|\det g|_F^{n+1}$ and measure-zero singular locus.
- `IsNonarchimedeanLocalField.exists_integral_matrix_sq_eq_one_add`, `IsNonarchimedeanLocalField.exists_matrix_sq_eq_one_add`: non-dyadic matrix Hensel square roots.
- O. T. O'Meara, *Introduction to Quadratic Forms*, Springer, 1963, §§91C–92:1; J. W. S. Cassels, *Rational Quadratic Forms*, Academic Press, 1978, Chapter 8; A. Weil, *Basic Number Theory*, Springer, 1967, Chapter II; (`\label{sec:lf_sh_main}`):
- `\label{def:lf_sh_sym_matrix_haar}`: `IsNonarchimedeanLocalField.symSubmodule`, `IsNonarchimedeanLocalField.mkSym`, `IsNonarchimedeanLocalField.symCongr`, `IsNonarchimedeanLocalField.symCongrTranspose`, `IsNonarchimedeanLocalField.symDiagonal`, `IsNonarchimedeanLocalField.UpperIdx`, `IsNonarchimedeanLocalField.card_upperIdx`, `IsNonarchimedeanLocalField.symUpperEquiv`, `IsNonarchimedeanLocalField.nondegSymSet`, `IsNonarchimedeanLocalField.isOpen_nondegSymSet`, `IsNonarchimedeanLocalField.matrixLattice`, `IsNonarchimedeanLocalField.isOpen_matrixLattice`, `IsNonarchimedeanLocalField.isCompact_matrixLattice`, `IsNonarchimedeanLocalField.symLattice`, `IsNonarchimedeanLocalField.symUpperEquiv_image_symLattice`, `IsNonarchimedeanLocalField.isOpen_symLattice`, `IsNonarchimedeanLocalField.isCompact_symLattice`, `IsNonarchimedeanLocalField.matrixPositiveCompacts`, `IsNonarchimedeanLocalField.symPositiveCompacts`, `IsNonarchimedeanLocalField.matrixAddHaar`, `IsNonarchimedeanLocalField.matrixAddHaar_eq_pi`, `IsNonarchimedeanLocalField.matrixAddHaar_matrixLattice`, `IsNonarchimedeanLocalField.symAddHaar`, `IsNonarchimedeanLocalField.symAddHaar_eq_map_pi`, `IsNonarchimedeanLocalField.measurePreserving_symUpperEquiv`, `IsNonarchimedeanLocalField.symAddHaar_symLattice`.
- `\label{thm:lf_sh_congruence_jacobian_singular}`: `IsNonarchimedeanLocalField.symAddHaar_image_symCongr`, `IsNonarchimedeanLocalField.symAddHaar_image_symCongrTranspose`, `IsNonarchimedeanLocalField.symAddHaar_compl_nondegSymSet`.
- `\label{lem:lf_sh_matrix_hensel_sqrt}`: `IsNonarchimedeanLocalField.exists_integral_matrix_sq_eq_one_add`, `IsNonarchimedeanLocalField.exists_matrix_sq_eq_one_add`.

**Sources**: [Igusa 2007](https://doi.org/10.1090/amsip/014), *An Introduction to the Theory of Local Zeta Functions*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*; [Sato & Hironaka 2000](https://doi.org/10.1006/jnth.1999.2505), *Local Densities of Representations of Quadratic Forms over p-Adic Integers (The Non-Dyadic Case)*; [Katsurada 1999](https://doi.org/10.1353/ajm.1999.0013), *An explicit formula for Siegel series*


### Non-Dyadic Local Jordan Splitting and Invariant Uniqueness

`PaperLib.NumberTheory.LocalField.SymmetricJordan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LocalField/SymmetricJordan.lean) · 8 public theorems · 0 definitions · 1,351 lines

Over a non-dyadic nonarchimedean local field $F$ ($2 \in \mathcal{O}_F^\times$) with valuation ring $\mathcal{O}_F$, maximal ideal $\mathfrak{m}_F$, uniformizer $\varpi \in F^\times$, and finite residue field $\kappa_F$, this module establishes the local Jordan splitting of nondegenerate symmetric matrices $X \in S_n(F)$ and the uniqueness of Jordan invariants under $\mathrm{GL}_n(\mathcal{O}_F)$-congruence:

1. **Non-dyadic local Jordan splitting**: every $X \in S_n(F)$ admits $U \in \mathrm{GL}_n(\mathcal{O}_F)$, units $\alpha_1, \dots, \alpha_n \in \mathcal{O}_F^\times$, and integers $\nu_1 \le \cdots \le \nu_n$ (with $\nu_i \ge 0$ when $X \in \mathrm{Sym}_n(\mathcal{O}_F)$) such that $U^{\mathrm{T}} X U = \mathrm{diag}(\alpha_1 \varpi^{\nu_1}, \dots, \alpha_n \varpi^{\nu_n})$.
2. **Uniqueness of Jordan invariants and $\mathbb{Q}_3$ sharpness**: for every $m \in \mathbb{Z}$, both the scale multiplicity $\#\{i \mid \nu_i = m\}$ and the unit square class $\prod_{\nu_i = m} \alpha_i \in \mathcal{O}_F^\times / (\mathcal{O}_F^\times)^2$ are uniquely determined by $\mathrm{GL}_n(\mathcal{O}_F)$-congruence, whereas neither raw unit products nor individual diagonal square classes are unique over $\mathbb{Q}_3$.

**Main declarations**

- `IsNonarchimedeanLocalField.exists_jordan_splitting`, `IsNonarchimedeanLocalField.exists_integral_jordan_splitting`, `IsNonarchimedeanLocalField.exists_jordan_splitting_eq_congr`: non-dyadic local Jordan splitting in direct, integral, and inverse congruence forms.
- `IsNonarchimedeanLocalField.jordan_splitting_multiplicity_and_squareClass_unique`, `IsNonarchimedeanLocalField.jordan_splitting_exponents_eq`, `IsNonarchimedeanLocalField.jordan_splitting_quotientSquare_eq`: uniqueness of Jordan scale multiplicities, ordered exponent tuples, and unit square-class products.
- `IsNonarchimedeanLocalField.jordan_splitting_sharpness_raw_unit_padicThree`, `IsNonarchimedeanLocalField.jordan_splitting_sharpness_individual_squareClass_padicThree`: explicit sharpness counterexamples over $\mathbb{Q}_3$.
- O. T. O'Meara, *Introduction to Quadratic Forms*, Springer, 1963, §§91C–92:1; J. W. S. Cassels, *Rational Quadratic Forms*, Academic Press, 1978, Chapter 8;:
- `\label{thm:lf_sj_non_dyadic_jordan_splitting}`: `IsNonarchimedeanLocalField.exists_jordan_splitting`, `IsNonarchimedeanLocalField.exists_integral_jordan_splitting`, `IsNonarchimedeanLocalField.exists_jordan_splitting_eq_congr`, `IsNonarchimedeanLocalField.jordan_splitting_multiplicity_and_squareClass_unique`, `IsNonarchimedeanLocalField.jordan_splitting_exponents_eq`, `IsNonarchimedeanLocalField.jordan_splitting_quotientSquare_eq`, `IsNonarchimedeanLocalField.jordan_splitting_sharpness_raw_unit_padicThree`, `IsNonarchimedeanLocalField.jordan_splitting_sharpness_individual_squareClass_padicThree`.

**Sources**: [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [O'Meara 1958](https://doi.org/10.2307/2372837), *The Integral Representations of Quadratic Forms Over Local Fields*; [Riehm 1964](https://doi.org/10.2307/2373034), *On the Integral Representations of Quadratic Forms Over Local Fields*; [Sato & Hironaka 2000](https://doi.org/10.1006/jnth.1999.2505), *Local Densities of Representations of Quadratic Forms over p-Adic Integers (The Non-Dyadic Case)*


### Haar Measure Normalization, Modular Scaling, and Tate's Local Zeta Integral

`PaperLib.NumberTheory.LocalField.TateIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LocalField/TateIntegral.lean) · 62 public theorems · 8 definitions · 1,040 lines

Flags: 1 formalization caveat

On a nonarchimedean local field $K$ with its Borel $\sigma$-algebra, normalizing on $\mathcal{O}_K \subseteq K$ and $\mathcal{O}_K^\times \subseteq K^\times$ fixes unique regular Haar measures $\mu_K$ (`TauCeti.localAddHaar`) and $\mu_K^\times$ (`TauCeti.localMulHaar`). Multiplication by $u \in K^\times$ scales additive Haar measures by $\lvert u \rvert_K$ ($q = \lvert \kappa_K \rvert$), yielding exact volumes for valuation balls, spheres, ideal powers, and shells in $K^\times$, plus the $(1 - q^{-1})$ measure comparison on $\mathcal{O}_K^\times$. Summing over shells gives Tate's $\mathrm{Re}(s) > 0$ convergence criterion and closed-form evaluations of the multiplicative zeta and additive Igusa--Tate integrals via $\zeta_K(s) = (1 - q^{-s})^{-1}$ (`TauCeti.localEulerFactor`), instantiated on $\mathbb{Q}_p$ and $(\mathbb{Z}/p\mathbb{Z})(\!(X)\!)$.

**Main declarations**

- `TauCeti.localAddHaar`, `TauCeti.localMulHaar`, `TauCeti.localEulerFactor`: normalized regular Haar measures on $K$ and $K^\times$ and unramified local Euler factor $(1 - q^{-s})^{-1}$.
- `TauCeti.distribHaarChar_eq_normalizedAbsoluteValue`, `TauCeti.addHaar_smul_units`, `TauCeti.addHaar_smul_of_isNonarchimedeanLocalField`: modular scaling law on $K$.
- `TauCeti.valuationBall`, `TauCeti.valuationSphere`, `TauCeti.localAddHaar_valuationBall`, `TauCeti.localAddHaar_valuationSphere`, `TauCeti.localMulHaar_setOf_toAdd_eq`, `TauCeti.localAddHaar_image_eq_mul_localMulHaar`: ball/sphere/shell volumes and $(1 - q^{-1})$ comparison on $\mathcal{O}_K^\times$.
- `TauCeti.integralUnitsLocus`, `TauCeti.integrableOn_cpow_normalizedAbsoluteValue_iff`, `TauCeti.setIntegral_cpow_normalizedAbsoluteValue`, `TauCeti.integrableOn_cpow_sub_one_normalizedAbsoluteValue`, `TauCeti.setIntegral_cpow_sub_one_normalizedAbsoluteValue`: Tate's local zeta and Igusa--Tate integrals, with $\mathbb{Q}_p$ and $(\mathbb{Z}/p\mathbb{Z})(\!(X)\!)$ evaluations.

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Igusa 2007](https://doi.org/10.1090/amsip/014), *An Introduction to the Theory of Local Zeta Functions*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*; [Gan & Gross 1999](https://doi.org/10.1090/s0002-9947-99-02095-4), *Haar Measure and the Artin Conductor*; [Katsurada 1999](https://doi.org/10.1353/ajm.1999.0013), *An explicit formula for Siegel series*


### Teichmüller Digit Expansions and Equal-Characteristic Laurent Series

`PaperLib.NumberTheory.LocalField.TeichmullerSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LocalField/TeichmullerSeries.lean) · 102 public theorems · 15 definitions · 1,050 lines

For a nonarchimedean local field `K` and a uniformizer `ϖ ∈ 𝒪[K]` (`Irreducible ϖ`), subtracting the zero-preserving Teichmüller lift `TauCeti.teichmullerLift K : 𝓀[K] →*₀ 𝒪[K]` of the residue class of `x ∈ 𝒪[K]` and dividing by `ϖ` generates canonical remainder and digit sequences `teichmullerRem` and `teichmullerDigit`. Every sequence of residue digits defines an unconditionally convergent Teichmüller power series in `𝒪[K]` (and in `K`), every `x ∈ 𝒪[K]` is uniquely represented as the sum of its Teichmüller series, and this series establishes a homeomorphism `(ℕ → 𝓀[K]) ≃ₜ 𝒪[K]` when `𝓀[K]` carries the discrete topology.

**Main declarations**

- `TauCeti.existsUnique_mul_eq_sub_teichmullerLift`, `TauCeti.teichmullerStep`, `TauCeti.teichmullerRem`, `TauCeti.teichmullerDigit`: one-step Teichmüller quotient, iterated remainders, and `ϖ`-adic Teichmüller digits on `𝒪[K]`.
- `TauCeti.eq_sum_teichmullerLift_mul_pow_add_pow_mul_rem`, `TauCeti.sub_sum_teichmullerLift_mul_pow_mem_maximalIdeal_pow`, `TauCeti.summable_teichmullerLift_mul_pow`, `TauCeti.hasSum_teichmullerDigit`, `TauCeti.tsum_teichmullerDigit`, `TauCeti.eq_teichmullerDigit_of_hasSum`, `TauCeti.teichmullerSeriesEquiv`, `TauCeti.teichmullerSeriesHomeomorph`: finite truncation identities, unconditional convergence, unique Teichmüller series representation, and topological coordinate homeomorphism `(ℕ → 𝓀[K]) ≃ₜ 𝒪[K]`.
- `TauCeti.charP_residueField_of_charP`, `TauCeti.teichmullerLift_add`, `TauCeti.teichmullerRingHom`, `TauCeti.teichmullerFieldHom`: equal-characteristic residue characteristic, additivity of the Teichmüller lift, and bundled ring/field homomorphisms.
- `ContinuousRingEquiv` (`≃ₜ+*`), `TauCeti.powerSeriesEquivIntegerRing`, `TauCeti.powerSeriesContinuousRingEquiv`, `TauCeti.laurentSeriesRingEquiv`, `TauCeti.laurentSeriesContinuousRingEquiv`, `TauCeti.vle_iff_laurentSeriesRingEquiv_vle`: bundled topological ring equivalences and the equal-characteristic power-series and Laurent-series topological ring isomorphisms.

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Fesenko & Vostokov 1993](https://doi.org/10.1090/mmono/121), *Local Fields and Their Extensions*; [Wintenberger 1983](https://doi.org/10.24033/asens.1440), *Le corps des normes de certaines extensions infinies de corps locaux; applications*; [Serre 1961](https://doi.org/10.24033/bsmf.1562), *Sur les corps locaux à corps résiduel algébriquement clos*; [Lubin & Tate 1965](https://doi.org/10.2307/1970622), *Formal complex multiplication in local fields*


### Compact Special Orthogonal Groups and Ternary Form Uniqueness over Local Fields

`PaperLib.NumberTheory.LocalField.TernaryCompactSO` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LocalField/TernaryCompactSO.lean) · 28 public theorems · 2 definitions · 684 lines

This module develops the general local-field theory of compact special orthogonal groups `SO(Q)` and the uniqueness up to scaling of anisotropic ternary quadratic forms over nonarchimedean local fields:

- **Radical obstruction to compactness**: over any nontrivially normed field `K`, if `2 ≤ dim V` and `Q.radical ≠ ⊥`, transvections along a nonzero radical vector produce an unbounded family in `SO(Q)`, so `SO(Q)` is not compact. Combined with `TauCeti`'s compactness criterion when `Q.radical = ⊥`, for a finite-dimensional quadratic space of dimension at least two over a locally compact nontrivially normed field (with `2` invertible), `SO(Q)` is compact if and only if `Q` is both nondegenerate and anisotropic. In dimension one, compactness holds even for the zero form (`SO(0) = {1}`).
- **Scaling invariance and isometric topological transport**: scaling `Q` by a unit `c : Rˣ` preserves `O(Q)`, `SO(Q)`, anisotropy, and nondegeneracy, and induces a topological group isomorphism `SO(c • Q) ≃ₜ* SO(Q)`. Every isometric equivalence `Q₁ ≃ Q₂` induces a topological group isomorphism `SO(Q₁) ≃ₜ* SO(Q₂)`.
- **Ternary uniqueness over nonarchimedean local fields**: over `[IsNonarchimedeanLocalField K]` with `[Invertible (2 : K)]`, any two anisotropic ternary forms are isometric after scaling by a unit `c : Kˣ`, and consequently any two three-dimensional quadratic spaces over `K` with compact `SO` have topologically isomorphic special orthogonal groups `SO(Q₁) ≃ₜ* SO(Q₂)`.
- **Concrete `p`-adic witnesses**: `⟨1, 1, 1⟩` over `ℚ_[2]` and `⟨1, -v, p⟩` over `ℚ_[p]` (`p ≠ 2`, `v ∈ ℤ_[p]ˣ` nonsquare modulo `p`) are anisotropic with compact `SO`, whereas isotropic `⟨1, -1, 1⟩` over `ℚ_[p]` has non-compact `SO`.

**Main definitions**

- `QuadraticMap.IsometryEquiv.specialOrthogonalGroupContinuousMulEquiv`: topological group isomorphism `SO(Q₁) ≃ₜ* SO(Q₂)` induced by an isometric equivalence.
- `QuadraticMap.specialOrthogonalGroupSmul`: topological group isomorphism identifying `SO(c • Q)` with `SO(Q)` for a unit `c`.

**Main results**

- `QuadraticMap.anisotropic_smul_iff`, `QuadraticMap.nondegenerate_units_smul_iff`, `QuadraticMap.orthogonalGroup_smul`, `QuadraticMap.specialOrthogonalGroup_smul`: unit-scaling invariance of anisotropy, nondegeneracy, `O(Q)`, and `SO(Q)`.
- `QuadraticMap.not_isCompact_specialOrthogonalGroup_of_radical_ne_bot`, `QuadraticMap.isCompact_specialOrthogonalGroup_iff_radical_eq_bot_and_anisotropic`, `QuadraticMap.isCompact_specialOrthogonalGroup_iff_nondegenerate_and_anisotropic`, `QuadraticMap.isCompact_specialOrthogonalGroup_iff_of_localField`: compactness characterization of `SO(Q)` in dimension `≥ 2`.
- `QuadraticForm.exists_nondegenerate_and_anisotropic_fin_three`, `QuadraticForm.exists_unit_smul_isometryEquiv_of_anisotropic_of_finrank_eq_three`, and (in `QuadraticMap`) `nonempty_continuousMulEquiv_specialOrthogonalGroup_of_isCompact_of_finrank_eq_three`: existence and uniqueness up to scaling of anisotropic ternary forms and uniqueness of compact `SO(Q)` in dimension `3` over nonarchimedean local fields.
- `QuadraticMap.anisotropic_weightedSumSquares_one_one_one_padicTwo`, `QuadraticMap.isCompact_specialOrthogonalGroup_weightedSumSquares_one_one_one_padicTwo`, `QuadraticMap.anisotropic_weightedSumSquares_odd_padic`, `QuadraticMap.isCompact_specialOrthogonalGroup_weightedSumSquares_odd_padic`, `QuadraticMap.anisotropic_weightedSumSquares_one_one_self_of_mod_four_eq_three`, `PadicInt.exists_unit_not_isSquare_toZMod`, `QuadraticMap.nonempty_continuousMulEquiv_specialOrthogonalGroup_padic_two`, `QuadraticMap.nonempty_continuousMulEquiv_specialOrthogonalGroup_padic_odd`, `QuadraticMap.isCompact_specialOrthogonalGroup_zero_fin_one_padicThree`, and `QuadraticMap.not_isCompact_specialOrthogonalGroup_weightedSumSquares_one_neg_one_one_padic`: concrete `p`-adic ternary witnesses, uniqueness specializations, and sharpness counterexamples.

**Sources**: [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [O'Meara 1958](https://doi.org/10.2307/2372837), *The Integral Representations of Quadratic Forms Over Local Fields*; [Riehm 1964](https://doi.org/10.2307/2373034), *On the Integral Representations of Quadratic Forms Over Local Fields*; [Bruhat & Tits 1972](https://doi.org/10.1007/bf02715544), *Groupes réductifs sur un corps local : I. Données radicielles valuées*


### Tits's Local-Field Embedding Theorem for Finitely Generated Fields

`PaperLib.NumberTheory.LocalField.TitsEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LocalField/TitsEmbedding.lean) · 14 public theorems · 0 definitions · 954 lines

This module formalizes Tits's (1972) / Breuillard's (2007) local-field embedding theorem for finitely generated fields (`Field.FG`) under standard Lean axioms: for every finitely generated field `K` and every nonzero element `α ∈ K` not of finite multiplicative order, there exists an embedding of `K` into a local field `k` (either `ℂ` or a nonarchimedean local field) sending `α` to an element of absolute value different from `1`.

**Main results**

- `PaperLib.Field.isIntegral_int_iff_isIntegral_zmod`, `PaperLib.Field.isOfFinOrder_of_isIntegral_int_of_charP`: characteristic-uniform integrality transfer to `ZMod p` and finite-order criterion in prime characteristic.
- `PaperLib.Field.uncountable_of_isNonarchimedeanLocalField`: uncountability of every nonarchimedean local field.
- `PaperLib.Field.exists_finiteExtension_ringHom_of_fg_of_uncountable`, `PaperLib.Field.exists_complex_ringHom_of_fg`: transcendence/algebraic finite-extension embedding theorem over uncountable fields and its specialization to `ℂ`.
- `PaperLib.Field.exists_nonarchimedeanLocalField_embedding_norm_lt_one`, `PaperLib.Field.exists_nonarchimedeanLocalField_embedding_norm_ne_one`: nonarchimedean branch of Tits's embedding theorem.
- `PaperLib.Field.exists_archimedeanLocalField_embedding_norm_ne_one`: archimedean branch of Tits's embedding theorem.
- `PaperLib.Field.exists_localField_embedding_norm_ne_one`, `PaperLib.Field.exists_normedField_embedding_norm_ne_one`: unified local-field and normed-field embedding corollaries.
- `PaperLib.Field.tits_witness_rat_two`, `PaperLib.Field.tits_witness_adjoinRoot_one_add_sqrt_two`, `PaperLib.Field.tits_witness_ratFunc_zmod_two`, `PaperLib.Field.tits_sharpness_rat_neg_one`: concrete nontrivial witnesses separating all branches and sharpness of `¬ IsOfFinOrder α`.

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Tits 1972](https://doi.org/10.1016/0021-8693(72)90058-0), *Free subgroups in linear groups*; [Bruhat & Tits 1972](https://doi.org/10.1007/bf02715544), *Groupes réductifs sur un corps local : I. Données radicielles valuées*


### Ultrametric Dual Lattices, Lattice Determinants, and Successive Maxima

`PaperLib.NumberTheory.LocalField.UltrametricLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LocalField/UltrametricLattice.lean) · 55 public theorems · 9 definitions · 1,439 lines

Flags: 3 formalization caveats

Foundations (Lean with standard axioms) for dot-product dual lattices in coordinate spaces `ι → K`, ultrametric lattice determinants over unit-ball subrings, and non-Archimedean successive maxima with respect to an ultrametric seminorm `N`:

- **Dot-product dual lattices**: `Submodule.dotDualLattice` of an `R`-submodule `Λ ⊆ ι → K`, identifying vectors whose dot product with every element of `Λ` lies in the image of `R`; linear equivalence with `TauCeti`'s `Submodule.dualLattice` via `dotProductEquiv`, full-lattice and double-dual closure (`Submodule.dotDualLattice_dotDualLattice`), and explicit dual basis matrix representation via `(B⁻¹)ᵀ` (`Submodule.dotDualLattice_span_eq_transpose_inv`).
- **Ultrametric lattice determinant**: unit-norm characterization of units and invertible matrices over unit-ball rings, the basis-independent determinant `Submodule.ultrametricLatticeDet`, positivity, and determinant inversion under duality (`Submodule.ultrametricLatticeDet_dotDualLattice`).
- **Successive maxima**: `Seminorm.padicSuccessiveMax` (and `Submodule.padicSuccessiveMax`) defined as the minimax over sorted `R`-bases, monotonicity (`Seminorm.antitone_padicSuccessiveMax`), basis upper bounds and first-maximum characterization, exact attainment on `N`-orthogonal bases via a determinant-pigeonhole argument, constructive realization via `Seminorm.orthogAlgorithm`, Hadamard determinant equality, and exact duality for the coordinate maximum norm.

**Main declarations**

- `Matrix.dotProduct_col_transpose_inv`, `Matrix.det_transpose_inv`: column biorthogonality and determinant inversion for `(B⁻¹)ᵀ`.
- `Submodule.dotDualLattice`, `Submodule.mem_dotDualLattice`, `Submodule.mem_dotDualLattice_span_iff`, `Submodule.dotDualLattice_antitone`, `Submodule.dotDualLattice_eq_comap_dualLattice`, `Submodule.dotDualLatticeEquivDualLattice`, `Submodule.isLattice_dotDualLattice`, `Submodule.dotDualLattice_span_eq_transpose_inv`, `Submodule.dotDualLattice_dotDualLattice`: dot-product dual lattice API.
- `Submodule.isFractionRing_of_unitBall`, `Submodule.norm_unit_eq_one_of_unitBall`, `Submodule.norm_det_eq_one_of_isUnit_of_unitBall`, `Submodule.ultrametricLatticeDet`, `Submodule.ultrametricLatticeDet_eq_norm_det`, `Submodule.ultrametricLatticeDet_pos`, `Submodule.ultrametricLatticeDet_dotDualLattice`: unit-ball determinant invariance and duality.
- `Seminorm.padicSuccessiveMax`, `Submodule.padicSuccessiveMax`, `Seminorm.antitone_padicSuccessiveMax`, `Seminorm.padicSuccessiveMax_le_of_span`, `Seminorm.padicSuccessiveMax_zero_eq_of_span`, `Seminorm.padicSuccessiveMax_eq_of_isUltrametricOrthogonal`, `Seminorm.padicSuccessiveMax_orthogAlgorithm`, `Seminorm.ultrametricLatticeDet_eq_prod_padicSuccessiveMax`, `Seminorm.padicSuccessiveMax_dotDualLattice`: ultrametric successive maxima theory.

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Schikhof 1985](https://doi.org/10.1017/cbo9780511623844), *Ultrametric Calculus*; [Serre 1962](https://doi.org/10.1007/bf02684276), *Endomorphismes complètement continus des espaces de Banach p-adiques*; [Kaplansky 1949](https://doi.org/10.1090/s0002-9947-1949-0031470-3), *Elementary Divisors and Modules*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*


### Ultrametric Orthogonal Bases and Constructive Orthogonalization

`PaperLib.NumberTheory.LocalField.UltrametricOrthogonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LocalField/UltrametricOrthogonal.lean) · 21 public theorems · 10 definitions · 1,409 lines

Foundations (Lean with standard axioms) for non-Archimedean orthogonality of vectors with respect to an ultrametric seminorm `N` over a non-Archimedean normed field `K`, explicit norm-equivalence constants via basis coordinate bounds, ultrametric Hadamard and triangular dual-matrix bounds, and the constructive orthogonalization algorithm for lattices.

**Main declarations**

- `Seminorm.IsUltrametricOrthogonal`, `Seminorm.isUltrametricOrthogonal_def`, `Seminorm.isUltrametricOrthogonal_iff_univ`, `Seminorm.isUltrametricOrthogonal_iff_le`: ultrametric orthogonality of vector families with respect to a `Seminorm K V`.
- `Seminorm.isNonarchimedean_normSeminorm_pi`, `Seminorm.isUltrametricOrthogonal_piBasisFun`, `Seminorm.le_max_norm_of_isNonarchimedean`, `Seminorm.equiv_maxNorm_of_isPosDef`: properties of the maximum norm on `ι → K`, explicit `max_i N(e_i)` upper bound, and norm equivalence over complete nontrivially valued fields.
- `Seminorm.norm_det_le_prod_col_norm`, `Seminorm.isUltrametricOrthogonal_of_lowerTriangular`, `Seminorm.isUltrametricOrthogonal_of_upperTriangular`, `Seminorm.dual_upperTriangular_of_lowerTriangular`: ultrametric Hadamard bound and orthogonal triangular dual-basis matrix bounds.
- `Seminorm.orthogAlgorithm`, `Seminorm.orthogAlgorithm_correct`: constructive orthogonalization algorithm producing an ordered `N`-orthogonal `R`-basis and triangular permuted matrix form.

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Schikhof 1985](https://doi.org/10.1017/cbo9780511623844), *Ultrametric Calculus*; [Serre 1962](https://doi.org/10.1007/bf02684276), *Endomorphismes complètement continus des espaces de Banach p-adiques*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*; [Kaplansky 1949](https://doi.org/10.1090/s0002-9947-1949-0031470-3), *Elementary Divisors and Modules*


### Local Quadratic Gauss Integrals and the Weil Constant

`PaperLib.NumberTheory.LocalField.WeilConstant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LocalField/WeilConstant.lean) · 35 public theorems · 10 definitions · 1,015 lines

This module develops smooth additive character dilations and conductors, self-dual additive Haar measures, scalar Schwartz–Bruhat Fourier transforms, local quadratic Gauss integrals, and Weil's second-degree character constant $\alpha_\psi(a)$ over a nonarchimedean local field $F$ under standard Lean axioms, following A. Weil (*Acta Math.* **111** (1964), 143–211; *Basic Number Theory*, Springer-Verlag, 1967) and J.-P. Serre (*A Course in Arithmetic*, Springer-Verlag, 1973).

**Main declarations**

- `IsNonarchimedeanLocalField.dilateAddChar`, `TauCeti.IsSmoothUnitaryAddChar.dilate`, `IsNonarchimedeanLocalField.addCharConductor`, `IsNonarchimedeanLocalField.IsOrderZeroAddChar`: character dilation, exact integer conductor $c(\psi)$, and unramified (order-zero) characters.
- `IsNonarchimedeanLocalField.selfDualAddHaar`, `IsNonarchimedeanLocalField.scalarFourierTransform`: the $\psi$-self-dual additive Haar measure $\mu_\psi = q^{c(\psi)/2}\,\mu_F$ and scalar Fourier transform on $F$.
- `IsNonarchimedeanLocalField.localQuadGaussIntegral`, `IsNonarchimedeanLocalField.unitQuadGaussIntegral`, `IsNonarchimedeanLocalField.unitQuadGaussIntegral_eq_sub`: integral and unit local quadratic Gauss integrals $I_\psi(a)$, $I_\psi^*(a)$ and their shell decomposition.
- `IsNonarchimedeanLocalField.IsWeilConstant`, `IsNonarchimedeanLocalField.truncatedWeilIntegral`, `IsNonarchimedeanLocalField.weilConstant`, `IsNonarchimedeanLocalField.isWeilConstant_weilConstant`, `IsNonarchimedeanLocalField.isWeilConstant_iff`, `IsNonarchimedeanLocalField.norm_weilConstant`: stationary-phase stabilization, existence, uniqueness, unitarity, and scaling laws of the Weil constant $\alpha_\psi(a)$.
- A. Weil, *Acta Math.* **111** (1964), 143–211; A. Weil, *Basic Number Theory*, Springer-Verlag, 1967; (`\label{sec:lf_wc_weil_constant}`):
- `\label{def:lf_wc_order_zero_gauss_weil}`: `IsNonarchimedeanLocalField.dilateAddChar`, `TauCeti.IsSmoothUnitaryAddChar.dilate`, `IsNonarchimedeanLocalField.addCharConductor`, `IsNonarchimedeanLocalField.IsOrderZeroAddChar`, `IsNonarchimedeanLocalField.selfDualAddHaar`, `IsNonarchimedeanLocalField.scalarFourierTransform`, `IsNonarchimedeanLocalField.localQuadGaussIntegral`, `IsNonarchimedeanLocalField.unitQuadGaussIntegral`, `IsNonarchimedeanLocalField.unitQuadGaussIntegral_eq_sub`, `IsNonarchimedeanLocalField.IsWeilConstant`.
- `\label{thm:lf_wc_weil_constant_existence}`: `IsNonarchimedeanLocalField.truncatedWeilIntegral`, `IsNonarchimedeanLocalField.truncatedWeilIntegral_eq_of_le`, `IsNonarchimedeanLocalField.weilConstant`, `IsNonarchimedeanLocalField.isWeilConstant_weilConstant`, `IsNonarchimedeanLocalField.isWeilConstant_iff`, `IsNonarchimedeanLocalField.norm_weilConstant`, `IsNonarchimedeanLocalField.weilConstant_mul_sq`, `IsNonarchimedeanLocalField.weilConstant_neg`, `IsNonarchimedeanLocalField.weilConstant_inv`, `IsNonarchimedeanLocalField.weilConstant_dilate`.

**Sources**: [Igusa 2007](https://doi.org/10.1090/amsip/014), *An Introduction to the Theory of Local Zeta Functions*; [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*; [Gan & Gross 1999](https://doi.org/10.1090/s0002-9947-99-02095-4), *Haar Measure and the Artin Conductor*; [Sato & Hironaka 2000](https://doi.org/10.1006/jnth.1999.2505), *Local Densities of Representations of Quadratic Forms over p-Adic Integers (The Non-Dyadic Case)*


### Weil's Hilbert-Symbol Cocycle and Non-Dyadic Local Gauss–Weil Evaluations

`PaperLib.NumberTheory.LocalField.WeilHilbertCocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/LocalField/WeilHilbertCocycle.lean) · 30 public theorems · 1 definitions · 1,154 lines

This module establishes Weil's Hilbert-symbol cocycle theorem, explicit order-zero local quadratic Gauss integral and Weil constant evaluations on non-dyadic nonarchimedean local fields, and the canonical unramified additive character and prime Weil constant on $\mathbb{Q}_p$ under standard Lean axioms, following A. Weil (*Acta Math.* **111** (1964), 143–211; *Basic Number Theory*, Springer-Verlag, 1967) and J.-P. Serre (*A Course in Arithmetic*, Springer-Verlag, 1973).

**Main declarations**

- `IsNonarchimedeanLocalField.weilConstant_unit_of_conductor_zero`, `IsNonarchimedeanLocalField.weilConstant_unit_mul_odd_pow`, `IsNonarchimedeanLocalField.weilConstant_sq_uniformizer`, `IsNonarchimedeanLocalField.weilConstant_cocycle_eq_hilbertSymbol`: order-zero unit and uniformizer Weil constants and Weil's Hilbert-symbol cocycle theorem.
- `IsNonarchimedeanLocalField.localQuadGaussIntegral_of_nonneg`, `IsNonarchimedeanLocalField.localQuadGaussIntegral_of_neg`, `IsNonarchimedeanLocalField.unitQuadGaussIntegral_of_eq_neg_one`, `IsNonarchimedeanLocalField.unitQuadGaussIntegral_of_le_neg_two`: order-zero integral and unit local quadratic Gauss integral evaluations across all valuation shells.
- `IsNonarchimedeanLocalField.weilConstant_nonsquare_unit_mul`, `IsNonarchimedeanLocalField.weilConstant_mul_of_odd_valuation`, `IsNonarchimedeanLocalField.padicNegStdAddChar`, `IsNonarchimedeanLocalField.weilConstant_padicNegStdAddChar_prime`: non-square unit twist, odd-valuation product formula, canonical unramified $\mathbb{Q}_p$ additive character, and explicit odd-prime Weil constant $\alpha_\psi(p) \in \{1, -i\}$.
- A. Weil, *Acta Math.* **111** (1964), 143–211; J.-P. Serre, *A Course in Arithmetic*, Springer-Verlag, 1973; (`\label{sec:lf_whc_weil_hilbert_cocycle}`):
- `\label{thm:lf_whc_weil_hilbert_cocycle}`: `IsNonarchimedeanLocalField.odd_card_residueField_of_isUnit_two`, `IsNonarchimedeanLocalField.hilbertSymbol_mul_left`, `IsNonarchimedeanLocalField.hilbertSymbol_mul_right`, `IsNonarchimedeanLocalField.weilConstant_unit_of_conductor_zero`, `IsNonarchimedeanLocalField.weilConstant_one_of_conductor_zero`, `IsNonarchimedeanLocalField.weilConstant_of_even_valuation`, `IsNonarchimedeanLocalField.weilConstant_unit_mul_odd_pow`, `IsNonarchimedeanLocalField.weilConstant_sq_uniformizer`, `IsNonarchimedeanLocalField.weilConstant_cocycle_eq_hilbertSymbol`.
- `\label{prop:lf_whc_nondyadic_gauss_weil}`: `IsNonarchimedeanLocalField.localQuadGaussIntegral_zero`, `IsNonarchimedeanLocalField.localQuadGaussIntegral_of_nonneg`, `IsNonarchimedeanLocalField.localQuadGaussIntegral_of_neg`, `IsNonarchimedeanLocalField.localQuadGaussIntegral_of_neg_cpow`, `IsNonarchimedeanLocalField.unitQuadGaussIntegral_zero`, `IsNonarchimedeanLocalField.unitQuadGaussIntegral_of_nonneg`, `IsNonarchimedeanLocalField.unitQuadGaussIntegral_of_eq_neg_one`, `IsNonarchimedeanLocalField.unitQuadGaussIntegral_of_le_neg_two`, `IsNonarchimedeanLocalField.exists_nonsquare_unit`, `IsNonarchimedeanLocalField.hilbertSymbol_nonsquare_unit_uniformizer`, `IsNonarchimedeanLocalField.weilConstant_nonsquare_unit_mul`, `IsNonarchimedeanLocalField.weilConstant_mul_of_odd_valuation`, `IsNonarchimedeanLocalField.weilConstant_mul_even_valuation_sharpness_padic_three`, `IsNonarchimedeanLocalField.padicNegStdAddChar`, `IsNonarchimedeanLocalField.eq_padicNegStdAddChar_of_apply_intCast_div_pow`, `IsNonarchimedeanLocalField.isSmoothUnitaryAddChar_padicNegStdAddChar`, `IsNonarchimedeanLocalField.isOrderZeroAddChar_padicNegStdAddChar`, `IsNonarchimedeanLocalField.addCharConductor_padicNegStdAddChar`, `IsNonarchimedeanLocalField.weilConstant_padicNegStdAddChar_prime`.

**Sources**: [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Igusa 2007](https://doi.org/10.1090/amsip/014), *An Introduction to the Theory of Local Zeta Functions*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*; [Sato & Hironaka 2000](https://doi.org/10.1006/jnth.1999.2505), *Local Densities of Representations of Quadratic Forms over p-Adic Integers (The Non-Dyadic Case)*; [O'Meara 1958](https://doi.org/10.2307/2372837), *The Integral Representations of Quadratic Forms Over Local Fields*


