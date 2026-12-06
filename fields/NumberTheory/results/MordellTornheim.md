# Mordell Tornheim

Area `PaperLib.NumberTheory.MordellTornheim` of DeepMind's PaperLib: 7 modules, 113 public theorems, 38 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BetaSeries` | 2 | Beta--Mellin Box Dirichlet Series Agreement and Global Swap Symmetry |
| `BradleyZhou` | 10 | Higher-Depth Mordell--Tornheim Multiple Zeta Values and Bradley--Zhou Theorem |
| `Continuation` | 11 | Desingularized Mellin--Barnes Gluing, Global Continuation, and Evaluation at `s₃ = 0` |
| `DirichletSeries` | 23 | Double Mordell--Tornheim Dirichlet Series |
| `FiniteOmega` | 29 | Integer-Exponent Finite Multiple Zeta Values and Finite Multiple Omega Values |
| `KanekoZagier` | 21 | Series Continuation Bridge, Symmetric Multiple Omega Values, and Kaneko--Zagier Conjectures |
| `MellinBarnes` | 17 | Matsumoto's Mellin--Barnes Integral, Decay, Joint Holomorphy, and Vertical Contour Shift |

### Beta--Mellin Box Dirichlet Series Agreement and Global Swap Symmetry

`PaperLib.NumberTheory.MordellTornheim.BetaSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MordellTornheim/BetaSeries.lean) · 2 public theorems · 0 definitions · 993 lines

Connects the global Mellin--Barnes continuation `MultipleZeta.mordellTornheimZeta` to the convergent double Dirichlet series on the nonempty open complex box `(3, 4) × (2, 9/4) × (4, 5) + iℝ³` via Euler's Beta integral and Mellin inversion of `(1 + x) ^ (-s₃)`, and deduces global `(s₁, s₂)`-swap symmetry across all of `ℂ³` by the several-complex-variables identity theorem on the preconnected regular locus `ℂ³ \ S_MT`.

**Main declarations**

- `MultipleZeta.mordellTornheimZeta_eq_tsum_box`: agreement of `mordellTornheimZeta` with the double Dirichlet series `∑' mn : ℕ × ℕ, (mn.1 + 1)^(-s₁) * (mn.2 + 1)^(-s₂) * (mn.1 + mn.2 + 2)^(-s₃)` on `3 < s₁.re < 4`, `2 < s₂.re < 9 / 4`, `4 < s₃.re < 5`.
- `MultipleZeta.mordellTornheimZeta_swap`: global swap symmetry `mordellTornheimZeta s₁ s₂ s₃ = mordellTornheimZeta s₂ s₁ s₃` for all `s₁, s₂, s₃ : ℂ`.

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Srivastava & Choi 2001](https://doi.org/10.1007/978-94-015-9672-5), *Series Associated with the Zeta and Related Functions*; [Matsumoto 2003](https://doi.org/10.1016/s0022-314x(03)00041-6), *The analytic continuation and the asymptotic behaviour of certain multiple zeta-functions I*; [Tsumura 2007](https://doi.org/10.1017/s0305004107000059), *On functional relations between the Mordell–Tornheim double zeta functions and the Riemann zeta function*; [Nakamura 2006](https://doi.org/10.4064/aa125-3-3), *A functional relation for the Tornheim double zeta function*


### Higher-Depth Mordell--Tornheim Multiple Zeta Values and Bradley--Zhou Theorem

`PaperLib.NumberTheory.MordellTornheim.BradleyZhou` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MordellTornheim/BradleyZhou.lean) · 10 public theorems · 12 definitions · 1,123 lines

Flags: 1 formalization caveat

This module defines higher-depth positive-integer Mordell--Tornheim multiple zeta values $\zeta_{\mathrm{MT}}(k_1, \dots, k_{r-1}; k_r)$ for $r \ge 2$ and proves their unconditional absolute summability, depth-$2$ and depth-$3$ evaluations (including Tornheim's explicit double-zeta expansion), and the Bradley--Zhou theorem that every positive-integer Mordell--Tornheim multiple zeta value is an explicit $\mathbb{Z}_{\ge 0}$-linear combination of convergent Euler--Zagier multiple zeta values of weight $k_1 + \cdots + k_r$ and hence belongs to `MultipleZeta.mzvSubalgebra` $\mathcal{Z} \subseteq \mathbb{R}$.

**Main declarations**

- `MultipleZeta.mordellTornheimMZV`, `MultipleZeta.mordellTornheimMZV_def`, `MultipleZeta.mordellTornheimMZV_eq_tsum`, `MultipleZeta.mordellTornheimMZV_of_length_lt_two`, `MultipleZeta.mordellTornheimMZV_of_exists_zero`, `MultipleZeta.summable_mordellTornheimMZV`: higher-depth positive-integer Mordell--Tornheim multiple zeta values and unconditional summability.
- `MultipleZeta.mordellTornheimMZV_pair`, `MultipleZeta.ofReal_mordellTornheimMZV_triple`, `MultipleZeta.mordellTornheimMZV_triple_eq_sum_mzv`, `MultipleZeta.mordellTornheimMZV_eq_sum_mzv_of_admissible`, `MultipleZeta.mordellTornheimMZV_mem_mzvSubalgebra`: depth-$2$ and depth-$3$ evaluations, Tornheim's double-zeta expansion, and the Bradley--Zhou theorem $\zeta_{\mathrm{MT}}(k_1, \dots, k_{r-1}; k_r) \in \mathcal{Z}$.

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Srivastava & Choi 2001](https://doi.org/10.1007/978-94-015-9672-5), *Series Associated with the Zeta and Related Functions*; [Tsumura 2005](https://doi.org/10.1090/s0002-9939-05-08132-3), *On Mordell-Tornheim zeta values*; [Tornheim 1950](https://doi.org/10.2307/2372034), *Harmonic Double Series*; [Mordell 1958](https://doi.org/10.1112/jlms/s1-33.3.368), *On the Evaluation of Some Multiple Series*; [Matsumoto, Nakamura, Ochiai & Tsumura 2008](https://doi.org/10.4064/aa132-2-1), *On value-relations, functional relations and singularities of Mordell–Tornheim and related triple zeta-functions*; [Tsumura 2002](https://doi.org/10.4064/aa105-3-3), *On some combinatorial relations for Tornheim's double series*


### Desingularized Mellin--Barnes Gluing, Global Continuation, and Evaluation at `s₃ = 0`

`PaperLib.NumberTheory.MordellTornheim.Continuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MordellTornheim/Continuation.lean) · 11 public theorems · 4 definitions · 1,033 lines

Flags: 1 formalization caveat

Establishes the cancellation of apparent poles along `s₂ = 1, ..., M` via `dslope` desingularization, contour-shift gluing across `(M, η)`, global holomorphy of `MultipleZeta.mordellTornheimZeta` on `ℂ³ \ S_MT`, and evaluation at `s₃ = 0` (with sharpness witness at `(0, 2, 0)`).

**Main declarations**

- `MultipleZeta.mordellTornheimMBRaw`, `MultipleZeta.mordellTornheimMB`: raw and `dslope`-desingularized Mellin--Barnes continuation pieces on `D_{M, η} \ S_MT`.
- `MultipleZeta.differentiableOn_mordellTornheimMB`: joint holomorphy of `mordellTornheimMB M η` on `D_{M, η} \ S_MT`.
- `MultipleZeta.mordellTornheimZeta`: global continuation `ζ_MT : ℂ³ → ℂ`.
- `MultipleZeta.mordellTornheimZeta_of_mem_singularSet`, `MultipleZeta.mordellTornheimZeta_eq_mb`, `MultipleZeta.differentiableOn_mordellTornheimZeta`, `MultipleZeta.mordellTornheimZeta_eq_mellinBarnes`, `MultipleZeta.mordellTornheimZeta_zero_right`, `MultipleZeta.mordellTornheimZeta_zero_right_counterexample`: singular vanishing, local MB agreement, global holomorphy on `ℂ³ \ S_MT`, Mellin--Barnes representation, and evaluation at `s₃ = 0` (with sharpness witness at `(0, 2, 0)`).

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Matsumoto 2003](https://doi.org/10.1016/s0022-314x(03)00041-6), *The analytic continuation and the asymptotic behaviour of certain multiple zeta-functions I*; [Akiyama, Egami & Tanigawa 2001](https://doi.org/10.4064/aa98-2-1), *Analytic continuation of multiple zeta-functions and their values at non-positive integers*; [Furusho, Komori, Matsumoto & Tsumura 2017](https://doi.org/10.1353/ajm.2017.0002), *Desingularization of complex multiple zeta-functions*; [Matsumoto, Nakamura, Ochiai & Tsumura 2008](https://doi.org/10.4064/aa132-2-1), *On value-relations, functional relations and singularities of Mordell–Tornheim and related triple zeta-functions*


### Double Mordell--Tornheim Dirichlet Series

`PaperLib.NumberTheory.MordellTornheim.DirichletSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MordellTornheim/DirichletSeries.lean) · 23 public theorems · 3 definitions · 684 lines

Flags: 1 formalization caveat

This module develops the double Mordell--Tornheim Dirichlet series $\zeta_{\mathrm{MT}}^{\mathrm{ser}}(s_1, s_2; s_3) = \sum_{m, n \ge 1} m^{-s_1} n^{-s_2} (m + n)^{-s_3}$ on its exact Okamoto--Onozuka domain of absolute convergence $\Omega_{\mathrm{MT}} \subseteq \mathbb{C}^3$, establishes joint holomorphy on $\Omega_{\mathrm{MT}}$, swap symmetry, Tornheim's partial-fraction recurrence, boundary evaluations at $s_1 = 0$ and $s_2 = 0$, and Tornheim's identity $\zeta_{\mathrm{MT}}^{\mathrm{ser}}(1, 1; 1) = 2\zeta(3)$.

**Main declarations**

- `MultipleZeta.mordellTornheimConvDomain`, `MultipleZeta.mordellTornheimConvDomain_def`, `MultipleZeta.mem_mordellTornheimConvDomain_iff`, `MultipleZeta.isOpen_mordellTornheimConvDomain`, `MultipleZeta.convex_mordellTornheimConvDomain`, `MultipleZeta.isPreconnected_mordellTornheimConvDomain`, `MultipleZeta.mem_mordellTornheimConvDomain_swap_iff`: the open convex domain $\Omega_{\mathrm{MT}}$ of absolute convergence.
- `MultipleZeta.mordellTornheimTerm`, `MultipleZeta.mordellTornheimTerm_def`, `MultipleZeta.mordellTornheimTerm_apply`, `MultipleZeta.norm_mordellTornheimTerm`, `MultipleZeta.mordellTornheimSeries`, `MultipleZeta.mordellTornheimSeries_def`, `MultipleZeta.mordellTornheimSeries_eq_tsum_pnat`, `MultipleZeta.mordellTornheimSeries_eq_tsum_tsum`: the double Mordell--Tornheim Dirichlet series and reindexing identities.
- `MultipleZeta.summable_norm_mordellTornheimTerm_iff`, `MultipleZeta.summable_mordellTornheimTerm_of_mem_convDomain`: Okamoto--Onozuka exact absolute convergence criterion.
- `MultipleZeta.differentiableOn_mordellTornheimSeries`, `MultipleZeta.mordellTornheimSeries_swap`, `MultipleZeta.mem_mordellTornheimConvDomain_of_shift`, `MultipleZeta.mordellTornheimSeries_eq_add_shift`, `MultipleZeta.mem_mordellTornheimConvDomain_zero_left`, `MultipleZeta.mordellTornheimSeries_zero_left`, `MultipleZeta.mordellTornheimSeries_zero_nat`, `MultipleZeta.mordellTornheimSeries_nat_zero`, `MultipleZeta.mordellTornheimSeries_one_one_one`: joint holomorphy on $\Omega_{\mathrm{MT}}$, swap symmetry, Tornheim recurrence, MZV boundary values, and Tornheim's evaluation $\zeta_{\mathrm{MT}}^{\mathrm{ser}}(1, 1; 1) = 2\zeta(3)$.

**Sources**: [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Tornheim 1950](https://doi.org/10.2307/2372034), *Harmonic Double Series*; [Matsumoto 2003](https://doi.org/10.1016/s0022-314x(03)00041-6), *The analytic continuation and the asymptotic behaviour of certain multiple zeta-functions I*; [Nakamura 2006](https://doi.org/10.4064/aa125-3-3), *A functional relation for the Tornheim double zeta function*; [Tsumura 2007](https://doi.org/10.1017/s0305004107000059), *On functional relations between the Mordell–Tornheim double zeta functions and the Riemann zeta function*


### Integer-Exponent Finite Multiple Zeta Values and Finite Multiple Omega Values

`PaperLib.NumberTheory.MordellTornheim.FiniteOmega` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MordellTornheim/FiniteOmega.lean) · 29 public theorems · 7 definitions · 1,128 lines

Flags: 1 formalization caveat

This module extends finite multiple harmonic sums and classical finite multiple zeta values in the Kontsevich--Kaneko--Zagier $\mathbb{Q}$-algebra $\mathcal{A}$ to arbitrary integer exponents $\bm{k} \in \mathbb{Z}^r$, proves Komori's depth-two non-positive evaluation via cyclic-group power-sum cancellation and Faulhaber--Bernoulli congruences, and develops finite multiple omega sums $\omega_n^{(K)}(\bm{k})$ and finite multiple omega values $\omega_{\mathcal{A}}(\bm{k}) \in \mathcal{A}$ (depths $0, 1, 2, 3$ and non-positive triples).

**Main declarations**

- `MultipleZeta.truncatedMultipleHarmonicIntSum`: integer-exponent truncated multiple harmonic sum $H_M^{(K)}(k_1, \dots, k_r) = \sum_{1 \le n_1 < \dots < n_r \le M} \prod_{j=1}^r (n_j : K)^{-k_j}$ over any field $K$.
- `MultipleZeta.finiteMultipleZetaInt`: integer-exponent finite multiple zeta value $\zeta_{\mathcal{A}}(k_1, \dots, k_r) \in \mathcal{A}$.
- `MultipleZeta.sum_Icc_zmod_zpow_eq_zero`: cyclic-group power-sum vanishing $\sum_{x=1}^{p-1} x^d = 0$ in $\mathbb{Z}/p\mathbb{Z}$ for $(p - 1) \nmid d$.
- `MultipleZeta.finiteMultipleZetaInt_neg_pair`: Komori's depth-two non-positive FMZV evaluation $\zeta_{\mathcal{A}}(-a, -b) = \delta_{a,0}\delta_{b,0}$.
- `MultipleZeta.finiteOmegaSum`: finite multiple omega sum $\omega_n^{(K)}(k_1, \dots, k_r) = \sum_{n_1+\dots+n_r=n,\, n_j \ge 1} \prod_{j=1}^r (n_j : K)^{-k_j}$ over any field $K$.
- `MultipleZeta.finiteMultipleOmega`: finite multiple omega value $\omega_{\mathcal{A}}(k_1, \dots, k_r) \in \mathcal{A}$ (totalized to $0$ at depth $1$).
- `MultipleZeta.finiteMultipleOmega_pair_of_add_ne_zero`: depth-two vanishing $\omega_{\mathcal{A}}(k_1, k_2) = 0$ whenever $k_1 + k_2 \ne 0$.
- `MultipleZeta.finiteMultipleOmega_zero_mid`: middle-zero specialization $\omega_{\mathcal{A}}(k_1, 0, k_3) = (-1)^{k_3} \cdot \zeta_{\mathcal{A}}(k_1, k_3)$.
- `MultipleZeta.finiteMultipleOmega_neg_triple_eq_sum`, `MultipleZeta.finiteMultipleOmega_neg_triple`: binomial reduction of $\omega_{\mathcal{A}}(-m_1, -m_2, -m_3)$ to depth-two FMZVs and its evaluation $\omega_{\mathcal{A}}(-m_1, -m_2, -m_3) = \delta_{m_1,0}\delta_{m_2,0}\delta_{m_3,0}$.

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Srivastava & Choi 2001](https://doi.org/10.1007/978-94-015-9672-5), *Series Associated with the Zeta and Related Functions*; [Bachmann, Takeyama & Tasaka 2020](https://doi.org/10.2969/jmsj/84348434), *Finite and symmetric Mordell–Tornheim multiple zeta values*; [Bachmann, Takeyama & Tasaka 2018](https://doi.org/10.1112/s0010437x18007583), *Cyclotomic analogues of finite multiple zeta values*; [Kaneko 2019](https://doi.org/10.5802/pmb.31), *An introduction to classical and finite multiple zeta values*; [Akiyama, Egami & Tanigawa 2001](https://doi.org/10.4064/aa98-2-1), *Analytic continuation of multiple zeta-functions and their values at non-positive integers*


### Series Continuation Bridge, Symmetric Multiple Omega Values, and Kaneko--Zagier Conjectures

`PaperLib.NumberTheory.MordellTornheim.KanekoZagier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MordellTornheim/KanekoZagier.lean) · 21 public theorems · 8 definitions · 420 lines

Flags: 2 formalization caveats · states conjecture(s)

This module proves the global agreement of Matsumoto's meromorphic continuation `MultipleZeta.mordellTornheimZeta` with the double Dirichlet series `MultipleZeta.mordellTornheimSeries` on the entire Okamoto--Onozuka convergence domain $\Omega_{\mathrm{MT}}$, defines the symmetric multiple omega values $\omega_{\mathcal{S}}(k_1, \dots, k_r) \in \mathcal{Z} / \pi^2 \mathcal{Z}$ of Bachmann--Takeyama--Tasaka for positive integer indices (`depth ≠ 1`), evaluates them at depths $0$ and $2$, defines the canonical open-conjecture `Prop` predicates for the Kaneko--Zagier conjecture (`MultipleZeta.KanekoZagierConjecture`) and the Bachmann--Takeyama--Tasaka Mordell--Tornheim analogue (`MultipleZeta.BachmannTakeyamaTasakaConjecture`), proves equivalence between the harmonic and shuffle formulations of the Kaneko--Zagier conjecture, and proves that the Bachmann--Takeyama--Tasaka equivalence holds unconditionally on combinations supported in depths $0$ and $2$.

**Main declarations**

- `MultipleZeta.notMem_mordellTornheimSingularSet_of_mem_convDomain`, `MultipleZeta.mordellTornheimZeta_eq_mordellTornheimSeries`, `MultipleZeta.mordellTornheimZeta_nat`: global agreement $\zeta_{\mathrm{MT}}(s_1, s_2; s_3) = \zeta_{\mathrm{MT}}^{\mathrm{ser}}(s_1, s_2; s_3)$ on all of $\Omega_{\mathrm{MT}}$ and positive-integer bridge to `mordellTornheimMZV`.
- `MultipleZeta.symmetricMultipleOmega`: symmetric multiple omega value $\omega_{\mathcal{S}}(k_1, \dots, k_r) \in \mathcal{Z}_{\mathcal{S}}$ for positive integer tuples (`totalized to 0` at length `1` or if any entry is `0`).
- `MultipleZeta.symmetricMultipleOmega_nil`, `MultipleZeta.symmetricMultipleOmega_singleton`, `MultipleZeta.symmetricMultipleOmega_pair`: depth-$0$, totalized depth-$1$, and vanishing depth-$2$ evaluations of $\omega_{\mathcal{S}}$.
- `MultipleZeta.omega_finite_vs_symmetric_depth_two`: exact matching $\omega_{\mathcal{S}}(k_1, k_2) = 0$ and $\omega_{\mathcal{A}}(k_1, k_2) = 0$ for all $k_1, k_2 \ge 1$.
- `MultipleZeta.IsAdmissibleMZVIndex`, `MultipleZeta.IsPositiveOmegaIndex`, `MultipleZeta.KanekoZagierConjecture`, `MultipleZeta.KanekoZagierShuffleConjecture`, `MultipleZeta.kanekoZagierConjecture_iff_shuffle`, `MultipleZeta.BachmannTakeyamaTasakaConjecture`: canonical open-conjecture predicates and regularization equivalence.
- `MultipleZeta.bachmannTakeyamaTasaka_of_depth_zero_or_two`: unconditional validity of the Bachmann--Takeyama--Tasaka relation on linear combinations supported in depths $0$ and $2$.

**Literature-linked results**

- *conjecture, exact match* — Open Kaneko–Zagier conjecture asserting that the Q-linear relations among symmetric multiple zeta values in Z / pi^2 Z coincide exactly with those among finite multiple zeta values in the reduced product ring A. (1 declaration; Bachmann, Takeyama & Tasaka 2018; Kaneko 2019)
- *conjecture, exact match* — Open shuffle-regularized formulation of the Kaneko–Zagier conjecture equating Q-linear relations among shuffle-regularized symmetric multiple zeta values and finite multiple zeta values. (1 declaration; Bachmann, Takeyama & Tasaka 2018; Ihara, Kaneko & Zagier 2006)
- *conjecture, exact match* — Open Bachmann–Takeyama–Tasaka Mordell–Tornheim analogue of the Kaneko–Zagier conjecture equating Q-linear relations among symmetric multiple omega values and finite multiple omega values. (1 declaration; Bachmann, Takeyama & Tasaka 2020; Bachmann, Takeyama & Tasaka 2018)

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Srivastava & Choi 2001](https://doi.org/10.1007/978-94-015-9672-5), *Series Associated with the Zeta and Related Functions*; [Bachmann, Takeyama & Tasaka 2018](https://doi.org/10.1112/s0010437x18007583), *Cyclotomic analogues of finite multiple zeta values*; [Kaneko 2019](https://doi.org/10.5802/pmb.31), *An introduction to classical and finite multiple zeta values*; [Ihara, Kaneko & Zagier 2006](https://doi.org/10.1112/s0010437x0500182x), *Derivation and double shuffle relations for multiple zeta values*; [Bachmann, Takeyama & Tasaka 2020](https://doi.org/10.2969/jmsj/84348434), *Finite and symmetric Mordell–Tornheim multiple zeta values*; [Matsumoto 2003](https://doi.org/10.1016/s0022-314x(03)00041-6), *The analytic continuation and the asymptotic behaviour of certain multiple zeta-functions I*


### Matsumoto's Mellin--Barnes Integral, Decay, Joint Holomorphy, and Vertical Contour Shift

`PaperLib.NumberTheory.MordellTornheim.MellinBarnes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/MordellTornheim/MellinBarnes.lean) · 17 public theorems · 4 definitions · 1,073 lines

Defines the Mellin--Barnes integrand, vertical-line integral, convergence domains $D_{M, \eta}$, and singular hyperplane locus $\mathcal{S}_{\mathrm{MT}}$ for the double Mordell--Tornheim zeta function, and establishes topology of $\mathbb{C}^3 \setminus \mathcal{S}_{\mathrm{MT}}$, exponential vertical-line decay, Lebesgue integrability, joint holomorphy on $D_{M, \eta}$, and the single-pole vertical contour shift lemma.

**Main declarations**

- `MultipleZeta.mordellTornheimMBIntegrand`, `MultipleZeta.mordellTornheimMBIntegral`, `MultipleZeta.mordellTornheimMBDomain`, `MultipleZeta.mordellTornheimSingularSet`: integrand, vertical-line integral $I(s_1, s_2, s_3; c)$, domains $D_{M, \eta}$, and singular locus $\mathcal{S}_{\mathrm{MT}}$.
- `MultipleZeta.isOpen_compl_mordellTornheimSingularSet`, `MultipleZeta.isPreconnected_compl_mordellTornheimSingularSet`: openness and path-connectedness of $\mathbb{C}^3 \setminus \mathcal{S}_{\mathrm{MT}}$.
- `MultipleZeta.integrable_mordellTornheimMBIntegrand`, `MultipleZeta.integrable_mordellTornheimMBIntegrand_of_poleFree`, `MultipleZeta.tendstoUniformlyOn_mordellTornheimMBIntegrand`, `MultipleZeta.differentiableOn_mordellTornheimMBIntegral`: vertical-line decay, integrability, and joint holomorphy of $I(s_1, s_2, s_3; M - \eta)$ on $D_{M, \eta}$.
- `MultipleZeta.integral_vertical_shift_simple_pole`: single-pole vertical contour shift lemma.

**Sources**: [Zhao 2015](https://doi.org/10.1142/9634), *Multiple Zeta Functions, Multiple Polylogarithms and Their Special Values*; [Andrews, Askey & Roy 1999](https://doi.org/10.1017/cbo9781107325937), *Special Functions*; [Matsumoto 2003](https://doi.org/10.1016/s0022-314x(03)00041-6), *The analytic continuation and the asymptotic behaviour of certain multiple zeta-functions I*; [Matsumoto, Nakamura, Ochiai & Tsumura 2008](https://doi.org/10.4064/aa132-2-1), *On value-relations, functional relations and singularities of Mordell–Tornheim and related triple zeta-functions*; [Furusho, Komori, Matsumoto & Tsumura 2017](https://doi.org/10.1353/ajm.2017.0002), *Desingularization of complex multiple zeta-functions*


