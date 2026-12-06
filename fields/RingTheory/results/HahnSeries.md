# Hahn Series

Area `PaperLib.RingTheory.HahnSeries` of DeepMind's PaperLib: 11 modules, 563 public theorems, 123 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Closure` | 22 | Power Extraction, Mac Lane's Algebraic Closure Theorem, and Real Closed Hahn Series Fields |
| `CoherentPowerSeries` | 13 | Spherical Completeness, Coherent Power Series, and Torsion-Free Projective Dimension |
| `ExpLog` | 55 | Formal Substitution, Strong Derivations, Exponential, and Logarithm on Hahn Series |
| `Henselian` | 27 | Transfinite Hensel's Lemma and Henselian Hahn Valuation Rings |
| `HyperseriesComp` | 70 | Right-Composition Shift Automorphisms and Hyperseries Composition Monoids |
| `LexTower` | 74 | Lexicographic Hahn Series Uncurrying, Twisted Derivations, and Directed Field Towers |
| `PClosed` | 50 | Spherical Completeness, Defectlessness, $p$-Closedness, and Tignol Hermitian Forms |
| `SlopeNormalization` | 37 | Divisible Value Groups, Slope Normalization, Quadratic Extensions, and Closure Descent |
| `TransseriesHField` | 64 | Transseries $H$-Fields and Logarithmic-Exponential $H$-Fields |
| `TransseriesTower` | 40 | Exponential and Logarithmic-Exponential Transseries Towers |
| `ValuationSubring` | 111 | Valuation Subrings, Maximal Ideals, and Residue Fields of Hahn Series |

### Power Extraction, Mac Lane's Algebraic Closure Theorem, and Real Closed Hahn Series Fields

`PaperLib.RingTheory.HahnSeries.Closure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HahnSeries/Closure.lean) · 22 public theorems · 1 definitions · 484 lines

Combining the Henselianity of `(nonnegSubring Γ K, posOrderIdeal Γ K)` (`Henselian.lean`), the leading-monomial principal-unit factorization (`ValuationSubring.lean`), and Newton slope normalization plus quadratic scalar extension (`SlopeNormalization.lean`), this module establishes the `n`-th power and square characterizations in `K⟦Γ⟧`, Mac Lane's algebraic closure theorem in characteristic zero, and the Artin--Schreier real-closedness characterization and quadratic algebraic closure of `R⟦Γ⟧`:

1. **Exact `n`-th power, square, and rootability characterizations in `K⟦Γ⟧` (`HahnSeries.exists_pow_eq_iff`, `HahnSeries.isSquare_iff`, `HahnSeries.isSquare_ofLex_iff_nonneg`, `HahnSeries.forall_exists_pow_eq_iff`)**: away from `char(K)`, a nonzero Hahn series `x : K⟦Γ⟧` is an `n`-th power iff `x.order ∈ n • Γ` and `x.leadingCoeff` is an `n`-th power in `K`; specialization to squares and equivalence with lexicographic non-negativity on `Lex K⟦Γ⟧`; and equivalence of full multiplicative rootability in characteristic zero with `ℕ`-rootability of `K` and `DivisibleBy Γ ℕ` (`HahnSeries.instRootableByHahnSeries`, `HahnSeries.instRootableByUnitsHahnSeries`).
2. **Mac Lane's algebraic closure theorem (`HahnSeries.instIsAlgClosedHahnSeries`, `HahnSeries.isAlgClosed_hahnSeries_iff`)**: for a field `K` of characteristic zero and a linearly ordered additive commutative group `Γ`, `K⟦Γ⟧` is algebraically closed if and only if `K` is algebraically closed and `Γ` is divisible by `ℕ`.
3. **Real closed Hahn series fields and quadratic algebraic closure (`HahnSeries.instIsRealClosedHahnSeries`, `HahnSeries.isRealClosed_hahnSeries_iff`, `HahnSeries.linearOrder_hahnSeries_eq_lex`, `HahnSeries.linearOrder_hahnSeries_le_iff_lex`, `HahnSeries.instIsAlgClosureQuadraticAlgebraHahnSeries`)**: `R⟦Γ⟧` is real closed if and only if `R` is real closed and `Γ` is divisible by `ℕ`; its unique intrinsic ordering `IsRealClosed.linearOrder R⟦Γ⟧` agrees with the lexicographic linear order on `Lex R⟦Γ⟧`; and `(QuadraticAlgebra R (-1) 0)⟦Γ⟧ ≃ₐ[R⟦Γ⟧] QuadraticAlgebra R⟦Γ⟧ (-1) 0` is a degree-`2` algebraic closure of `R⟦Γ⟧`.
4. **Canonical witnesses (`HahnSeries.isAlgClosed_hahnSeries_rat_complex`, `HahnSeries.puiseuxField_complex_lt_top`, `HahnSeries.isRealClosed_hahnSeries_rat_real`, `HahnSeries.quadraticAlgebraRealHahnSeriesEquivComplex`)**: concrete algebraically closed and real closed Hahn series fields `ℂ⟦ℚ⟧` (strictly containing `TauCeti.puiseuxField ℂ`) and `ℝ⟦ℚ⟧`, with the explicit `ℝ⟦ℚ⟧`-algebra isomorphism `QuadraticAlgebra ℝ⟦ℚ⟧ (-1) 0 ≃ₐ[ℝ⟦ℚ⟧] ℂ⟦ℚ⟧`.

**Main declarations**

- `HahnSeries.exists_pow_eq_iff`, `HahnSeries.isSquare_iff`, `HahnSeries.isSquare_ofLex_iff_nonneg`, `HahnSeries.forall_exists_pow_eq_iff`, `HahnSeries.instRootableByHahnSeries`, `HahnSeries.instRootableByUnitsHahnSeries`
- `HahnSeries.instIsAlgClosedHahnSeries`, `HahnSeries.isAlgClosed_hahnSeries_iff`
- `HahnSeries.instIsRealClosedHahnSeries`, `HahnSeries.isRealClosed_hahnSeries_iff`, `HahnSeries.linearOrder_hahnSeries_eq_lex`, `HahnSeries.linearOrder_hahnSeries_le_iff_lex`, `HahnSeries.instIsAlgClosureQuadraticAlgebraHahnSeries`
- `HahnSeries.instAlgebraRealComplexHahnSeries`, `HahnSeries.quadraticAlgebraRealHahnSeriesEquivComplex`, `HahnSeries.isAlgClosed_hahnSeries_rat_complex`, `HahnSeries.puiseuxField_complex_lt_top`, `HahnSeries.isRealClosed_hahnSeries_rat_real`, `HahnSeries.isAlgClosure_real_rat_complex_hahnSeries`

**Literature-linked results**

- *theorem, exact match* — Algebraic-closure and real-closure instances on Hahn series fields and quadratic extension isomorphism ℝ⟦Γ⟧(i) ≃ ℂ⟦Γ⟧. (4 declarations; Mac Lane 1939; Ribenboim 1992; Engler & Prestel 2005)
- *theorem, exact match* — Mac Lane's algebraic closure theorem, real-closed field characterization for Hahn series, and strict containment of Puiseux series inside ℂ⟦ℚ⟧. (6 declarations; Mac Lane 1939; Ribenboim 1992; Engler & Prestel 2005)

**Sources**: [Engler & Prestel 2005](https://doi.org/10.1007/3-540-30035-x), *Valued Fields*; [Aschenbrenner, van den Dries & van der Hoeven 2017](https://doi.org/10.23943/princeton/9780691175423.001.0001), *Asymptotic Differential Algebra and Model Theory of Transseries*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Mac Lane 1939](https://doi.org/10.1090/s0002-9904-1939-07110-3), *The universality of formal power series fields*; [Ribenboim 1992](https://doi.org/10.1007/bf02567077), *Fields: algebraically closed and others*


### Spherical Completeness, Coherent Power Series, and Torsion-Free Projective Dimension

`PaperLib.RingTheory.HahnSeries.CoherentPowerSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HahnSeries/CoherentPowerSeries.lean) · 13 public theorems · 5 definitions · 1,475 lines

Over a field `k` and a linearly ordered additive commutative group `Γ`, the Hahn series field `k⟦Γ⟧` is spherically complete with respect to `V = HahnSeries.nonnegSubring Γ k`. Specializing to `Γ = ℝ`, we prove Y. Wang's coherence theorem for `V⟦X⟧`: every `X`-saturated submodule of `Fin n → k⟦ℝ⟧⟦X⟧` meets `Fin n → V⟦X⟧` in a free `V⟦X⟧`-module of rank `≤ n`, `V⟦X⟧` is coherent, finitely presented `V⟦X⟧`-modules have projective dimension `≤ 2`, kernels of maps between free `V⟦X⟧`-modules are flat, and torsion-free `V`-modules have projective dimension `≤ 1`.

**Main declarations**

- `HahnSeries.exists_mem_iInter_of_antitone_cosets`, `HahnSeries.exists_mem_iInter_affine_submodules`: spherical completeness of `k⟦Γ⟧` and `Fin r → k⟦Γ⟧`.
- `HahnSeries.exists_free_basis_of_eps_closed`, `HahnSeries.isFree_of_x_saturated_inter`, `HahnSeries.exists_basis_ker_linearMap_powerSeries_nonnegSubring`, `HahnSeries.free_ker_linearMap_powerSeries_nonnegSubring`: freeness of `ε → 0`-closed `V`-submodules and `X`-saturated `V⟦X⟧`-kernels.
- `HahnSeries.isCoherentRing_powerSeries_nonnegSubring`, `HahnSeries.hasProjectiveDimensionLE_two_of_finitePresentation_powerSeries_nonnegSubring`, `HahnSeries.flat_ker_of_free_powerSeries_nonnegSubring`: coherence of `V⟦X⟧`, projective dimension `≤ 2` for finitely presented modules, and flat kernels between free `V⟦X⟧`-modules.
- `HahnSeries.hasProjectiveDimensionLE_one_submodule_hahnSeries`, `HahnSeries.hasProjectiveDimensionLE_one_of_isTorsionFree_nonnegSubring`, `HahnSeries.isCoherentRing_powerSeries_nonnegSubring_real_rat`, `HahnSeries.not_isNoetherianRing_nonnegSubring_real_rat`: torsion-free `pd ≤ 1` over `V` and concrete non-Noetherian witnesses over `ℝ`, `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Spherical completeness, freeness of X-saturated intersections and linear-map kernels over V⟦X⟧, coherence of V⟦X⟧, and projective dimension ≤ 2 for finitely presented V⟦X⟧-modules. (7 declarations; Glaz 1989; Kuhlmann 2004; Aschenbrenner, van den Dries & van der Hoeven 2017)

**Sources**: [Glaz 1989](https://doi.org/10.1007/bfb0084570), *Commutative Coherent Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Aschenbrenner, van den Dries & van der Hoeven 2017](https://doi.org/10.23943/princeton/9780691175423.001.0001), *Asymptotic Differential Algebra and Model Theory of Transseries*; [Kuhlmann 2004](https://doi.org/10.1090/s0002-9947-04-03463-4), *Value groups, residue fields, and bad places of rational function fields*


### Formal Substitution, Strong Derivations, Exponential, and Logarithm on Hahn Series

`PaperLib.RingTheory.HahnSeries.ExpLog` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HahnSeries/ExpLog.lean) · 55 public theorems · 6 definitions · 916 lines

Flags: 2 formalization caveats

This module develops formal power series composition, the derivation chain rule along strongly additive operators, and the formal exponential--logarithm isomorphism on Hahn series rings over linearly ordered cancellative additive commutative monoids:

1. **Order bounds, naturality, and composition for `PowerSeries.heval`**: non-negative order of `f(x)`, characterization of `0 < ord(f(x))` by `f_0 = 0`, lower bound `k • ord(x) ≤ ord(f(x))`, naturality under `mapRingHom φ`, and associativity `f(g(x)) = (f ∘ g)(x)` for `ord(x) > 0` and `g_0 = 0` without archimedean or countable-cofinality hypotheses on `Γ`.
2. **Strongly additive maps and strong derivations**: universe-clean compatibility with `SummableFamily.hsum` (`IsStronglyAdditive`, `IsStrongDerivation`), transfer to arbitrary index types, closure properties, the chain rule `D(f(x)) = f'(x) * D(x)`, strongness of `weightDerivation w` and `TauCeti.ratHahnSeriesDerivation R`, and a non-strongly-additive separating witness on `ℚ⟦ℕ⟧`.
3. **Formal exponential, logarithm, principal units, and logarithmic differentiation**: `hexp` and `hlog` over commutative `ℚ`-algebras, functional equations and mutual inversion, the group isomorphism `hexpMulEquiv` between `Multiplicative (posOrderAddSubgroup Γ R)` and `orderTopSubOnePos Γ R`, differential equations `D(hexp x) = hexp x * D x` and `u * D(hlog u) = D u`, and concrete non-vacuity and sharpness witnesses on `ℚ⟦ℤ⟧`.

**Main declarations**

- `HahnSeries.zero_le_orderTop_heval`, `HahnSeries.orderTop_heval_pos_iff`, `HahnSeries.nsmul_orderTop_le_orderTop_heval`, `HahnSeries.mapRingHom_heval`, `HahnSeries.heval_heval_eq_heval_subst`: order bounds, naturality, and composition for `heval`.
- `HahnSeries.IsStronglyAdditive`, `HahnSeries.IsStrongDerivation`, `HahnSeries.IsStrongDerivation.heval_chain_rule`, `HahnSeries.weightDerivation_heval`, `HahnSeries.ratHahnSeriesDerivation_heval`: strongly additive maps and formal chain rules.
- `HahnSeries.hexp`, `HahnSeries.hlog`, `HahnSeries.posOrderAddSubgroup`, `HahnSeries.hexpMulEquiv`: formal exponential, logarithm, and principal unit group isomorphism.
- `HahnSeries.IsStrongDerivation.apply_hexp`, `HahnSeries.IsStrongDerivation.mul_apply_hlog`: exponential differential equation and logarithmic differentiation.

**Literature-linked results**

- *theorem, exact match* — Strongly additive operators, strong derivations, formal Hahn exponential/logarithm, and multiplicative-additive isomorphism. (6 declarations; Aschenbrenner, van den Dries & van der Hoeven 2017; van der Hoeven 2006)
- *theorem, exact match* — Associativity of formal composition, strong-derivation chain rule, functional equations and mutual inverses of hexp/hlog, and differential laws. (7 declarations; Aschenbrenner, van den Dries & van der Hoeven 2017; van der Hoeven 2006)

**Sources**: [Aschenbrenner, van den Dries & van der Hoeven 2017](https://doi.org/10.23943/princeton/9780691175423.001.0001), *Asymptotic Differential Algebra and Model Theory of Transseries*; [van der Hoeven 2006](https://doi.org/10.1007/3-540-35590-1), *Transseries and Real Differential Algebra*


### Transfinite Hensel's Lemma and Henselian Hahn Valuation Rings

`PaperLib.RingTheory.HahnSeries.Henselian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HahnSeries/Henselian.lean) · 27 public theorems · 2 definitions · 877 lines

For any linearly ordered cancellative additive commutative monoid `Γ` and any commutative ring `R`, this module establishes Hensel's lemma for the pair `(nonnegSubring Γ R, posOrderIdeal Γ R)` via transfinite cut-indexed Newton approximation without archimedean, Noetherian, or countable-cofinality hypotheses on `Γ`, deduces the Henselian local ring characterization for `nonnegSubring Γ R`, lifts coprime monic factorizations and `n`-th roots of principal units, and constructs non-archimedean and non-Hausdorff separating witnesses:

- **Taylor perturbation and single-monomial Newton step** (`\label{lem:hahn_newton_step}`): `HahnSeries.eval_sub_mem_posOrderIdeal_of_mem_posOrderIdeal`, `HahnSeries.constantCoeffRingHom_eval_add_of_mem_posOrderIdeal`, `HahnSeries.isUnit_eval_derivative_add_of_mem_posOrderIdeal`, `HahnSeries.newtonStep`, and `HahnSeries.orderTop_eval_add_newtonStep_gt`.
- **Transfinite Hensel's lemma for `(nonnegSubring Γ R, posOrderIdeal Γ R)`** (`\label{thm:hahn_henselian_pair}`(a)): `HahnSeries.isUnit_quotientMk_posOrderIdeal_iff`, `HahnSeries.existsUnique_isRoot_and_sub_mem_posOrderIdeal`, and `HahnSeries.instHenselianRingNonnegSubring`.
- **Henselian local ring criterion** (`\label{thm:hahn_henselian_pair}`(b)): `HahnSeries.henselianLocalRing_nonnegSubring_iff`, `HahnSeries.instHenselianLocalRingNonnegSubring`, and `HahnSeries.henselianLocalRing_nonnegSubring_of_field`.
- **Coprime monic factorizations and `n`-th roots of principal units** (`\label{thm:hahn_henselian_pair}`(c)): `HahnSeries.existsUnique_monic_mul_eq_of_map_constantCoeffRingHom`, `HahnSeries.exists_monic_mul_eq_of_map_constantCoeffRingHom`, `HahnSeries.existsUnique_pow_eq_and_sub_one_mem_posOrderIdeal`, and `HahnSeries.existsUnique_pow_eq_of_orderTop_sub_one_pos`.
- **Non-archimedean and non-adic-separation witnesses** (`\label{rem:hahn_witnesses}`(b)): rank-2 lexicographic powers on `Lex (ℤ × ℤ)` (`HahnSeries.henselianLocalRing_nonnegSubring_lex_int_rat`, `HahnSeries.orderTop_single_lex_zero_one_pow_lt`) and idempotence / failure of `IsHausdorff` for `posOrderIdeal ℚ ℚ` (`HahnSeries.posOrderIdeal_rat_rat_sq`, `HahnSeries.iInf_posOrderIdeal_rat_rat_pow`, `HahnSeries.not_isHausdorff_posOrderIdeal_rat_rat`).

**Main declarations**

- `HahnSeries.eval_sub_mem_posOrderIdeal_of_mem_posOrderIdeal`, `HahnSeries.isUnit_eval_derivative_add_of_mem_posOrderIdeal`, `HahnSeries.newtonStep`, `HahnSeries.orderTop_eval_add_newtonStep_gt`
- `HahnSeries.isUnit_quotientMk_posOrderIdeal_iff`, `HahnSeries.existsUnique_isRoot_and_sub_mem_posOrderIdeal`, `HahnSeries.instHenselianRingNonnegSubring`
- `HahnSeries.henselianLocalRing_nonnegSubring_iff`, `HahnSeries.instHenselianLocalRingNonnegSubring`, `HahnSeries.henselianLocalRing_nonnegSubring_of_field`
- `HahnSeries.existsUnique_monic_mul_eq_of_map_constantCoeffRingHom`, `HahnSeries.exists_monic_mul_eq_of_map_constantCoeffRingHom`, `HahnSeries.existsUnique_pow_eq_and_sub_one_mem_posOrderIdeal`, `HahnSeries.existsUnique_pow_eq_of_orderTop_sub_one_pos`
- `HahnSeries.henselianLocalRing_nonnegSubring_lex_int_rat`, `HahnSeries.orderTop_single_lex_zero_one_pow_lt`, `HahnSeries.posOrderIdeal_rat_rat_sq`, `HahnSeries.iInf_posOrderIdeal_rat_rat_pow`, `HahnSeries.not_isHausdorff_posOrderIdeal_rat_rat`

**Literature-linked results**

- *theorem, exact match* — Newton root-refinement step and Henselian (local) ring instances for R⟦Γ≥0⟧. (3 declarations; Ribenboim 1992; Engler & Prestel 2005; Aschenbrenner, van den Dries & van der Hoeven 2017)
- *theorem, exact match* — Transfinite Hensel root lifting, monic factorization lifting, principal-unit n-th root extraction, and non-Hausdorff 𝔪-adic topology witness for Γ = ℚ. (5 declarations; Ribenboim 1992; Engler & Prestel 2005)

**Sources**: [Engler & Prestel 2005](https://doi.org/10.1007/3-540-30035-x), *Valued Fields*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Aschenbrenner, van den Dries & van der Hoeven 2017](https://doi.org/10.23943/princeton/9780691175423.001.0001), *Asymptotic Differential Algebra and Model Theory of Transseries*; [Ribenboim 1992](https://doi.org/10.1007/bf02567077), *Fields: algebraically closed and others*


### Right-Composition Shift Automorphisms and Hyperseries Composition Monoids

`PaperLib.RingTheory.HahnSeries.HyperseriesComp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HahnSeries/HyperseriesComp.lean) · 70 public theorems · 10 definitions · 992 lines

This module develops right-composition shift automorphisms on the logarithmic-exponential transseries field $\mathbb{T} = \mathrm{LETransseries}$ and an abstract differential-algebraic framework for right-composition monoid actions on ordered differential fields:

1. **Right-composition shift automorphisms `upShift` and `downShift` on `HahnSeries.LETransseries`**:
- Lifting `HahnSeries.ExpTransseries.upShift : ExpTransseries →ₐ[ℝ] ExpTransseries` across `HahnSeries.leChain` (`NatOrderedFieldChain.constEndo ExpTransseries.upShift ExpTransseries.upShift_strictMono`) yields mutually inverse strictly monotone `ℝ`-algebra endomorphisms `upShiftAlgHom` ($f \mapsto f \circ \exp(x)$) and `downShiftAlgHom` ($f \mapsto f \circ \log(x)$), bundled as `ℝ`-algebra automorphisms `HahnSeries.LETransseries.upShift` and `HahnSeries.LETransseries.downShift`.
- Complete `@[simp, grind =]` API (`upShift_of`, `downShift_of`, `upShift_downShift`, `downShift_upShift`, `upShift_symm`, `downShift_symm`, `upShift_strictMono`, `downShift_strictMono`, `upShift_lt_upShift_iff`, `downShift_lt_downShift_iff`, `upShift_iterLog_succ`, `downShift_iterLog`, `x_lt_upShift_of_gt_real`, `downShift_lt_of_gt_real`) together with differential chain rules `deriv_upShift`, `deriv_downShift`, `logDeriv_upShift`, and `logDeriv_downShift`.
2. **Hyperseries right-composition monoid (`HahnSeries.Hyperseries.CompMonoid`)**:
- `HahnSeries.Hyperseries.CompMonoid G K` equips a monoid `G` and a linearly ordered differential field `K` with a monoid action `comp : G → (K →+*o K)` by order-preserving ring endomorphisms and a distinguished identity coordinate `idElem : K` satisfying `comp_one`, `comp_mul`, and the chain rule `(comp g f)′ = (comp g idElem)′ * comp g (f′)`.
- Algebraic, order, logarithmic-derivative, constant-subfield invariance (`mem_constantSubfield_comp`), and asymptotic dominance invariance (`asympDom_comp_iff`, `asympStrictDom_comp_iff`) APIs on `Differential.convexValuationSubring K`.
3. **Integer-iterate shift action and witness on $\mathbb{T}$**:
- `HahnSeries.LETransseries.zpowShift (z : ℤ) : LETransseries ≃ₐ[ℝ] LETransseries`, instantiating `HahnSeries.LETransseries.compMonoid : Hyperseries.CompMonoid (Multiplicative ℤ) LETransseries` with `idElem := LETransseries.x`, and the unconditional `0`-axiom witness `HahnSeries.LETransseries.exists_hyperseries_comp_witness`.

**Main declarations**

- `HahnSeries.LETransseries.upShiftAlgHom`, `HahnSeries.LETransseries.downShiftAlgHom`, `HahnSeries.LETransseries.upShift`, `HahnSeries.LETransseries.downShift`
- `HahnSeries.LETransseries.deriv_upShift`, `HahnSeries.LETransseries.deriv_downShift`, `HahnSeries.LETransseries.logDeriv_upShift`, `HahnSeries.LETransseries.logDeriv_downShift`
- `HahnSeries.Hyperseries.CompMonoid`, `HahnSeries.Hyperseries.CompMonoid.comp_logDeriv`, `HahnSeries.Hyperseries.CompMonoid.mem_constantSubfield_comp`, `HahnSeries.Hyperseries.CompMonoid.asympDom_comp_iff`, `HahnSeries.Hyperseries.CompMonoid.asympStrictDom_comp_iff`
- `HahnSeries.LETransseries.zpowShift`, `HahnSeries.LETransseries.compMonoid`, `HahnSeries.LETransseries.exists_hyperseries_comp_witness`

**Literature-linked results**

- *theorem, exact match* — Exponential/logarithmic right-composition shift automorphisms, abstract hyperseries composition monoid, and integer shift action on 𝕋. (5 declarations; Aschenbrenner, van den Dries & van der Hoeven 2017; van der Hoeven 2006)
- *theorem, exact match* — Order-preservation and chain-rule differential formulas for exponential and logarithmic right-composition shifts. (4 declarations; Aschenbrenner, van den Dries & van der Hoeven 2017; van der Hoeven 2006)

**Sources**: [Aschenbrenner, van den Dries & van der Hoeven 2017](https://doi.org/10.23943/princeton/9780691175423.001.0001), *Asymptotic Differential Algebra and Model Theory of Transseries*; [van der Hoeven 2006](https://doi.org/10.1007/3-540-35590-1), *Transseries and Real Differential Algebra*


### Lexicographic Hahn Series Uncurrying, Twisted Derivations, and Directed Field Towers

`PaperLib.RingTheory.HahnSeries.LexTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HahnSeries/LexTower.lean) · 74 public theorems · 32 definitions · 1,470 lines

Flags: 1 formalization caveat

This module develops the general algebraic, order-theoretic, and differential infrastructure for iterated lexicographic Hahn series extensions and directed `ℕ`-indexed towers of linearly ordered differential fields:

1. **Lexicographic ordered abelian group product (`HahnSeries.LexAddPair`)**: a self-contained ordered additive commutative group `LexAddPair Γ₁ Γ₂` carrying componentwise group operations and lexicographic linear order, canonical left/right ordered embeddings, a characterization of strict upper bounds by the right factor (`forall_lt_inr_iff`), and a fiberwise `Set.IsPWO` criterion (`isPWO_of_fst_and_fiber`).
2. **Ordered Hahn series (`LexHahnSeries`), uncurrying, and twisted derivations**:
- `LexHahnSeries Γ R` bundling `R⟦Γ⟧` with its lexicographic linear order so `Field`, `LinearOrder`, `IsStrictOrderedRing`, `Algebra R`, and `Derivation R` coexist on one carrier;
- `lexUncurryAlgEquiv : R⟦LexAddPair Γ₁ Γ₂⟧ ≃ₐ[R] (R⟦Γ₂⟧)⟦Γ₁⟧` identifying Hahn series over a lexicographic product with iterated Hahn series, together with leading-term and positivity formulas;
- `coeffwiseDerivation`, `twistedSeriesDerivation`, and `lexExtDerivation`, extending a base derivation `d` and an additive weight `w : Γ₁ →+ S` to `S⟦Γ₁⟧` and `R⟦LexAddPair Γ₁ Γ₂⟧`, together with the universal logarithmic-derivative valuation bound `0 ≤ (twistedSeriesDerivation d w F / F).orderTop` over any coefficient field `S`.
3. **Directed `ℕ`-towers of ordered `R`-algebra fields (`HahnSeries.NatOrderedFieldChain`)**: parameterized by the stage family `obj : ℕ → Type*`, providing the colimit ordered `R`-algebra field `C.Colimit`, canonical strictly monotone embeddings `C.of n`, untwisted derivation lifts (`liftDerivation`), and multiplier-twisted derivation lifts (`constEndo`, `liftTwistedDerivation`).

**Main declarations**

- `HahnSeries.LexAddPair`, `HahnSeries.LexAddPair.inrOrderAddMonoidHom`, `HahnSeries.LexAddPair.forall_lt_inr_iff`, `HahnSeries.LexAddPair.isPWO_of_fst_and_fiber`
- `HahnSeries.LexHahnSeries`, `HahnSeries.LexHahnSeries.embDomainAlgHom`, `HahnSeries.lexUncurryAlgEquiv`, `HahnSeries.coeffwiseDerivation`, `HahnSeries.twistedSeriesDerivation`, `HahnSeries.zero_le_orderTop_twistedSeriesDerivation_div`, `HahnSeries.lexExtDerivation`
- `HahnSeries.NatOrderedFieldChain`, `HahnSeries.NatOrderedFieldChain.Colimit`, `HahnSeries.NatOrderedFieldChain.liftDerivation`, `HahnSeries.NatOrderedFieldChain.constEndo`, `HahnSeries.NatOrderedFieldChain.liftTwistedDerivation`

**Literature-linked results**

- *theorem, exact match* — Lexicographic group product, Hahn series uncurrying isomorphism, twisted lexicographic derivations, and directed ordered differential field colimits. (8 declarations; Aschenbrenner, van den Dries & van der Hoeven 2017; van der Hoeven 2006)
- *theorem, exact match* — Well-orderedness criterion for lexicographic supports and monotonicity/compatibility of colimit embeddings and twisted derivations. (3 declarations; Aschenbrenner, van den Dries & van der Hoeven 2017; van der Hoeven 2006)

**Sources**: [Aschenbrenner, van den Dries & van der Hoeven 2017](https://doi.org/10.23943/princeton/9780691175423.001.0001), *Asymptotic Differential Algebra and Model Theory of Transseries*; [van der Hoeven 2006](https://doi.org/10.1007/3-540-35590-1), *Transseries and Real Differential Algebra*


### Spherical Completeness, Defectlessness, $p$-Closedness, and Tignol Hermitian Forms

`PaperLib.RingTheory.HahnSeries.PClosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HahnSeries/PClosed.lean) · 50 public theorems · 11 definitions · 1,284 lines

For a linearly ordered additive commutative group `Γ` and a field `K` (or star ring `D`), this module establishes:

1. **Spherical completeness**: any pairwise compatible family of order balls in `R⟦Γ⟧` has a common point (`HahnSeries.exists_mem_nested_balls`, `HahnSeries.isSphericallyComplete`), yielding valuation-theoretic spherical completeness (`HahnSeries.exists_mem_nested_balls_valuation`).
2. **Valuation-orthogonal bases, defectlessness, and $p$-closedness**: every finite field extension `L / K⟦Γ⟧` admits a valuation-orthogonal basis for the unique Henselian valuation extension `O_L`, yielding `[L : K⟦Γ⟧] = [k_L : K] · e` in all characteristics (`HahnSeries.finrank_eq_residue_mul_ramification`) and permanence of $p$-closedness for prime-to-$p$ divisible `Γ` (`HahnSeries.isPClosed_hahnSeries`).
3. **Prime-localized lexicographic value groups**: `PrimeLocalizedRat p` (`ℤ_{(p)} ⊆ ℚ`) and `LexLocalizedGroup p n` (`Lex (Fin n → ℤ_{(p)})`), their prime-to-$p$ divisibility, distinct cosets modulo `p • Γ_{p, n}` of standard basis vectors, and $p$-closedness of `K⟦Γ_{p, n}⟧`.
4. **Involution-invariant valuation, base-change isomorphism, and Tignol anisotropy**: coefficientwise `StarRing` on `D⟦Γ⟧` preserving `orderTop`, canonical `K⟦Γ⟧`-algebra isomorphism `K⟦Γ⟧ ⊗[K] D ≃ₐ[K⟦Γ⟧] D⟦Γ⟧` (giving a `DivisionRing` structure when `D` is a finite-dimensional division algebra), and Tignol's exact order formula and anisotropy theorem for diagonal Hermitian forms with exponents in pairwise distinct cosets modulo `2 • Γ`.

**Main declarations**

- `HahnSeries.exists_mem_nested_balls`, `HahnSeries.isSphericallyComplete`, `HahnSeries.exists_mem_nested_balls_valuation`
- `HahnSeries.instHenselianLocalRingValuationSubring`, `HahnSeries.IsValuationOrthogonal`, `HahnSeries.exists_valuationOrthogonal_basis`, `HahnSeries.valueGroupHom`, `HahnSeries.residueFieldHom`, `HahnSeries.finrank_eq_residue_mul_ramification`, `HahnSeries.exists_ramification_eq_pow`, `HahnSeries.isPClosed_hahnSeries`
- `HahnSeries.PrimeLocalizedRat`, `HahnSeries.exists_nsmul_eq_primeLocalizedRat`, `HahnSeries.not_exists_nsmul_eq_one_primeLocalizedRat`, `HahnSeries.LexLocalizedGroup`, `HahnSeries.lexLocalizedBasis`, `HahnSeries.exists_nsmul_eq_lexLocalizedGroup`, `HahnSeries.not_exists_sub_eq_nsmul_lexLocalizedBasis`, `HahnSeries.isPClosed_hahnSeries_lexLocalizedGroup`
- `HahnSeries.instStarRingHahnSeries`, `HahnSeries.orderTop_star`, `HahnSeries.BaseChange.instAlgebra`, `HahnSeries.tensorProductAlgEquiv`, `HahnSeries.tensorProductAlgEquiv_star`, `HahnSeries.tensorProductAlgEquiv_lTensor_star`, `HahnSeries.noZeroDivisors_tensorProduct`, `HahnSeries.divisionRingTensorProduct`, `HahnSeries.divisionRingOfFinite`, `HahnSeries.orderTop_tignolHermitian`, `HahnSeries.tignolHermitian_anisotropic`, `HahnSeries.tignolHermitian_anisotropic_lexLocalizedGroup`, `HahnSeries.tignolHermitian_anisotropic_tensorProduct`
- Witnesses: `HahnSeries.isPClosed_two_real_lexLocalizedGroup`, `HahnSeries.not_isPClosed_two_real_int`, `HahnSeries.tignolHermitian_anisotropic_real_fin2`, `HahnSeries.exists_isotropic_tignolHermitian_zmod5_fin2`, `HahnSeries.isValuationOrthogonal_single_witness`, `HahnSeries.not_isValuationOrthogonal_witness`

**Literature-linked results**

- *theorem, exact match* — Valuation-orthogonal families, prime-localized value groups, and finite-extension / division-ring Hahn tensor product. (5 declarations; Kuhlmann 2004; Scharlau 1985; Lam 2005)
- *theorem, exact match* — Spherical completeness, valuation-orthogonal bases, defectlessness [L:K] = e·f, p-closedness criterion, and anisotropy of Tignol Hermitian forms. (6 declarations; Kuhlmann 2004; Scharlau 1985; Lam 2005)

**Sources**: [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Aschenbrenner, van den Dries & van der Hoeven 2017](https://doi.org/10.23943/princeton/9780691175423.001.0001), *Asymptotic Differential Algebra and Model Theory of Transseries*; [Kuhlmann 2004](https://doi.org/10.1090/s0002-9947-04-03463-4), *Value groups, residue fields, and bad places of rational function fields*


### Divisible Value Groups, Slope Normalization, Quadratic Extensions, and Closure Descent

`PaperLib.RingTheory.HahnSeries.SlopeNormalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HahnSeries/SlopeNormalization.lean) · 37 public theorems · 2 definitions · 734 lines

This module develops the divisible-value-group normalization, quadratic scalar-extension isomorphism, and polynomial/power descent machinery for Hahn series fields:

1. **Divisible ordered abelian groups (`HahnSeries.nonempty_divisibleBy_nat_iff`, `HahnSeries.nsmul_strictMono_of_pos`, `HahnSeries.eq_div_iff_nsmul_eq`, `HahnSeries.div_le_div_iff_of_pos`, `HahnSeries.nsmul_div_le_iff`)**: torsion-freeness and strict monotonicity of `n • ·` (`n ≠ 0` / `0 < n`) on linearly ordered additive commutative groups, equivalence between `Nonempty (DivisibleBy Γ ℕ)` and existential divisibility via `divisibleByOfSMulRightSurj`, and uniqueness and order-comparison laws for `DivisibleBy.div`.
2. **Newton slope normalization over divisible value groups (`HahnSeries.exists_monic_nonnegSubring_scaleRoots`, `HahnSeries.exists_monic_nonnegSubring_scaleRoots_of_nextCoeff_eq_zero`, `HahnSeries.isRoot_scaleRoots_single_mul`)**: every monic polynomial `P ∈ K⟦Γ⟧[X]` other than `X ^ P.natDegree` over a field `K` and a divisible linearly ordered abelian group `Γ` rescales via `Polynomial.scaleRoots` at a monomial `single s 1` to a monic polynomial `Q ∈ (nonnegSubring Γ K)[X]` of equal degree whose residue modulo `posOrderIdeal Γ K` is not `X ^ Q.natDegree` and preserves vanishing subleading coefficient (`nextCoeff = 0`).
3. **Quadratic extension algebra isomorphism (`HahnSeries.quadraticAlgebraAlgEquiv`, `HahnSeries.quadraticAlgebraNegOneZeroAlgEquiv`, `HahnSeries.instIsQuadraticExtensionQuadraticAlgebra`)**: canonical `R⟦Γ⟧`-algebra isomorphism `QuadraticAlgebra R⟦Γ⟧ (C a) (C b) ≃ₐ[R⟦Γ⟧] HahnSeries Γ (QuadraticAlgebra R a b)` over any linearly ordered cancellative additive commutative monoid `Γ` and commutative ring `R`, its `a = -1, b = 0` specialization, and its `Algebra.IsQuadraticExtension` instance.
4. **Integral-root bound, `n`-th power necessity, and descent of `IsAlgClosed` / `IsRealClosed` (`HahnSeries.mem_nonnegSubring_and_isRoot_coeff_zero_of_monic_isRoot`, `HahnSeries.exists_nsmul_eq_and_pow_eq_of_pow_eq`, `HahnSeries.isSquare_C_iff`, `HahnSeries.isAlgClosed_of_isAlgClosed_hahnSeries`, `HahnSeries.nonempty_divisibleBy_of_isAlgClosed_hahnSeries`, `HahnSeries.isRealClosed_of_isRealClosed_hahnSeries`, `HahnSeries.nonempty_divisibleBy_of_isRealClosed_hahnSeries`)**, together with concrete separating witnesses on `ℝ⟦ℤ⟧`, `ℂ⟦ℤ⟧`, and `ℚ⟦ℚ⟧`.

**Main declarations**

- `HahnSeries.nonempty_divisibleBy_nat_iff`, `HahnSeries.nsmul_strictMono_of_pos`, `HahnSeries.nsmul_injective_of_ne_zero`, `HahnSeries.eq_div_iff_nsmul_eq`, `HahnSeries.div_le_div_iff_of_pos`, `HahnSeries.nsmul_div_le_iff`
- `HahnSeries.isRoot_scaleRoots_single_mul`, `HahnSeries.exists_monic_nonnegSubring_scaleRoots`, `HahnSeries.exists_monic_nonnegSubring_scaleRoots_of_nextCoeff_eq_zero`
- `HahnSeries.instAlgebraQuadraticAlgebra`, `HahnSeries.quadraticAlgebraAlgEquiv`, `HahnSeries.quadraticAlgebraNegOneZeroAlgEquiv`, `HahnSeries.instIsQuadraticExtensionQuadraticAlgebra`
- `HahnSeries.nsmul_order_and_leadingCoeff_pow_of_pow_eq`, `HahnSeries.exists_nsmul_eq_and_pow_eq_of_pow_eq`, `HahnSeries.isSquare_C_iff`, `HahnSeries.not_isSquare_neg_one_hahnSeries_iff`, `HahnSeries.mem_nonnegSubring_and_isRoot_coeff_zero_of_monic_isRoot`
- `HahnSeries.rootableBy_and_divisibleBy_of_forall_exists_pow_eq`, `HahnSeries.isAlgClosed_of_isAlgClosed_hahnSeries`, `HahnSeries.nonempty_divisibleBy_of_isAlgClosed_hahnSeries`, `HahnSeries.isRealClosed_of_isRealClosed_hahnSeries`, `HahnSeries.nonempty_divisibleBy_of_isRealClosed_hahnSeries`
- `HahnSeries.not_isSquare_single_one_int_real`, `HahnSeries.not_isRealClosed_hahnSeries_int_real`, `HahnSeries.not_isAlgClosed_hahnSeries_int_complex`, `HahnSeries.not_isRealClosed_hahnSeries_rat_rat`

**Literature-linked results**

- *theorem, exact match* — Quadratic scalar-extension algebra equivalence for Hahn series fields. (2 declarations; Mac Lane 1939; Ribenboim 1992; Engler & Prestel 2005)
- *theorem, exact match* — Slope normalization of polynomials over Hahn series fields and necessity of K algebraically/real closed and Γ divisible. (5 declarations; Mac Lane 1939; Ribenboim 1992; Engler & Prestel 2005)

**Sources**: [Engler & Prestel 2005](https://doi.org/10.1007/3-540-30035-x), *Valued Fields*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Mac Lane 1939](https://doi.org/10.1090/s0002-9904-1939-07110-3), *The universality of formal power series fields*; [Ribenboim 1992](https://doi.org/10.1007/bf02567077), *Fields: algebraically closed and others*


### Transseries $H$-Fields and Logarithmic-Exponential $H$-Fields

`PaperLib.RingTheory.HahnSeries.TransseriesHField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HahnSeries/TransseriesHField.lean) · 64 public theorems · 6 definitions · 1,228 lines

This module develops valued, order-convex, and logarithmic-exponential $H$-field foundations for exponential and logarithmic-exponential transseries over `HFieldTheory` and `TransseriesTower`:

1. **Order-convexity, $H$-asymptotic laws, and Liouville-closure bridges**: order-convexity of `Differential.convexValuationSubring K`, unit valuation of nonzero constants, $H$-asymptotic logarithmic-derivative monotonicity `Differential.IsHField.asympDom_logDeriv` and well-definedness `Differential.IsHField.asympEquiv_logDeriv`, non-vanishing derivative off the valuation unit sphere, real-closedness `Differential.IsLiouvilleClosedHField.isRealClosed`, Liouville closure via first-order linear equations `y′ + f * y = g`, logarithmic-derivative uniqueness `Differential.logDeriv_eq_logDeriv_iff_deriv_div`, and groundedness predicate `Differential.IsGroundedHField`.
2. **$H$-field structure, non-groundedness, and logarithmic derivatives on transseries**: instantiations of `Differential.IsHField` on `HahnSeries.ExpTransseries` and `HahnSeries.LETransseries`, non-groundedness `HahnSeries.LETransseries.not_isGroundedHField` via the coinitial tower of iterated logarithms `iterLog k`, and logarithmic-derivative properties on `HahnSeries.LETransseries` (`logDeriv_iterLog_succ`, `logDeriv_iterLog_asympStrictDom`, `logDeriv_eq_zero_iff`, `logDeriv_eq_logDeriv_iff`, `logDeriv_inv_iterLog_prod`).
3. **Logarithmic-exponential $H$-fields (`Differential.IsLogExpHField`)**: axiomatization of global `exp` and `log` on an $H$-field, algebraic/order/differential API (`exp_pos`, `log_one`, `log_mul`, `log_inv`, `log_div`, `log_strictMonoOn`), logarithmic-derivative identity `logDeriv_exp`, iterated `iterExp` and `iterLog` with chain-rule derivatives, super-polynomial exponential growth `exp_gt_pow_of_gt_const`, general non-groundedness `not_isGroundedHField_of_isLogExpHField`, Liouville-closure criterion `IsLogExpHField.toIsLiouvilleClosedHField`, and the trivial-derivation real example `Differential.IsLogExpHField.realTrivial`.

**Main declarations**

- `Differential.mem_convexValuationSubring_of_abs_le`, `Differential.mem_convexValuationSubring_of_between`, `Differential.valuation_le_of_abs_le_convexValuationSubring`, `Differential.IsHField.valuation_constant_eq_one`, `Differential.IsHField.asympDom_logDeriv`, `Differential.IsHField.asympEquiv_logDeriv`, `Differential.IsHField.deriv_ne_zero_of_not_asympEquiv_one`, `Differential.IsLiouvilleClosedHField.isRealClosed`, `Differential.isLiouvilleClosedHField_iff_forall_linear_eq`, `Differential.logDeriv_eq_logDeriv_iff_deriv_div`, `Differential.IsGroundedHField`
- `Differential.isHField_expTransseries`, `Differential.isHField_leTransseries`, `HahnSeries.LETransseries.logDeriv_iterLog_succ`, `HahnSeries.LETransseries.logDeriv_iterLog_asympStrictDom`, `HahnSeries.LETransseries.not_isGroundedHField`, `HahnSeries.LETransseries.logDeriv_eq_zero_iff`, `HahnSeries.LETransseries.logDeriv_eq_logDeriv_iff`, `HahnSeries.LETransseries.not_isGroundedHField_and_nontrivial`
- `Differential.IsLogExpHField`, `Differential.IsLogExpHField.exp_pos`, `Differential.IsLogExpHField.log_one`, `Differential.IsLogExpHField.log_mul`, `Differential.IsLogExpHField.log_inv`, `Differential.IsLogExpHField.log_strictMonoOn`, `Differential.IsLogExpHField.logDeriv_exp`, `Differential.IsLogExpHField.iterExp`, `Differential.IsLogExpHField.iterLog`, `Differential.IsLogExpHField.exp_gt_pow_of_gt_const`, `Differential.IsLogExpHField.not_isGroundedHField_of_isLogExpHField`, `Differential.IsLogExpHField.toIsLiouvilleClosedHField`, `Differential.IsLogExpHField.realTrivial`

**Literature-linked results**

- *theorem, exact match* — Grounded H-field predicate, logarithmic-exponential H-field structure, and iterated exp/log functions. (4 declarations; Aschenbrenner, van den Dries & van der Hoeven 2017; van der Hoeven 2006)
- *theorem, exact match* — H-field axiom verification for exponential and logarithmic-exponential transseries, ungroundedness of 𝕋, and Liouville closure of log-exp H-fields. (6 declarations; Aschenbrenner, van den Dries & van der Hoeven 2017; van der Hoeven 2006)

**Sources**: [Aschenbrenner, van den Dries & van der Hoeven 2017](https://doi.org/10.23943/princeton/9780691175423.001.0001), *Asymptotic Differential Algebra and Model Theory of Transseries*; [van der Hoeven 2006](https://doi.org/10.1007/3-540-35590-1), *Transseries and Real Differential Algebra*


### Exponential and Logarithmic-Exponential Transseries Towers

`PaperLib.RingTheory.HahnSeries.TransseriesTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HahnSeries/TransseriesTower.lean) · 40 public theorems · 33 definitions · 1,460 lines

This module constructs the linearly ordered differential fields `ExpTransseries` ($\mathbb{R}\llbracket x^{\mathbb{R}}\rrbracket^{\mathrm{E}}$) of exponential transseries and `LETransseries` ($\mathbb{T} = \mathbb{R}\llbracket x^{\mathbb{R}}\rrbracket^{\mathrm{LE}}$) of logarithmic-exponential transseries over $\mathbb{R}$, proving their $H$-field axioms (`ker ∂ = ℝ`, `f > ℝ → ∂ f > 0`, `𝒪 = ℝ + 𝔬`), chain-rule upward shift `upShift` ($x \mapsto e^x$), and coinitiality of the iterated logarithms $(\ell_k)_{k \in \mathbb{N}}$ in $\mathbb{T}^{>\mathbb{R}}$.

**Main declarations**

- `HahnSeries.BaseRealGroup`, `HahnSeries.ExpNewDual`, `HahnSeries.StageBundleTail`, `HahnSeries.stepExpStageTuple`, `HahnSeries.expStageTuple`, `HahnSeries.ExpStageGamma`, `HahnSeries.IsNewExpStage`, `HahnSeries.ExpStageDelta`, `HahnSeries.expChain`
- `HahnSeries.ExpTransseries`, `HahnSeries.ExpTransseries.deriv`, `HahnSeries.ExpTransseries.x`, `HahnSeries.ExpTransseries.upShift`, `HahnSeries.ExpTransseries.deriv_upShift`
- `HahnSeries.LETransseries`, `HahnSeries.LETransseries.deriv`, `HahnSeries.LETransseries.x`, `HahnSeries.LETransseries.iterLog`, `HahnSeries.LETransseries.deriv_eq_zero_iff`, `HahnSeries.LETransseries.deriv_pos_of_gt_real`, `HahnSeries.LETransseries.exists_const_add_infinitesimal_of_bounded`, `HahnSeries.LETransseries.exists_iterLog_lt_of_gt_real`

**Literature-linked results**

- *theorem, exact match* — Inductive exponential and logarithmic-exponential transseries towers, derivations, and iterated logarithms. (7 declarations; Aschenbrenner, van den Dries & van der Hoeven 2017; van der Hoeven 2006)
- *theorem, exact match* — Constant field ℝ, positivity of derivatives of infinite elements, and bounded-element decomposition in 𝕋. (4 declarations; Aschenbrenner, van den Dries & van der Hoeven 2017; van der Hoeven 2006)

**Sources**: [Aschenbrenner, van den Dries & van der Hoeven 2017](https://doi.org/10.23943/princeton/9780691175423.001.0001), *Asymptotic Differential Algebra and Model Theory of Transseries*; [van der Hoeven 2006](https://doi.org/10.1007/3-540-35590-1), *Transseries and Real Differential Algebra*


### Valuation Subrings, Maximal Ideals, and Residue Fields of Hahn Series

`PaperLib.RingTheory.HahnSeries.ValuationSubring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HahnSeries/ValuationSubring.lean) · 111 public theorems · 15 definitions · 994 lines

Flags: 1 formalization caveat

For a linearly ordered cancellative additive commutative monoid `Γ` and a coefficient semiring, ring, or field `R`, this module develops the non-negative-exponent Hahn series subobjects `R⟦Γ≥0⟧`, the strictly-positive-order ideal `𝔪_{Γ, R}`, the constant-term splitting, units, the Jacobson radical, local ring permanence, residue field isomorphisms, and valuation subrings over fields (`HahnSeries.nonnegSubsemiring`, `HahnSeries.nonnegSubring`, `HahnSeries.nonnegSubalgebra`, `HahnSeries.constantCoeffRingHom`, `HahnSeries.posOrderIdeal`, `HahnSeries.quotientPosOrderIdealRingEquiv`, `HahnSeries.isUnit_nonnegSubring_iff`, `HahnSeries.mem_jacobson_nonnegSubring_iff`, `HahnSeries.isLocalRing_nonnegSubring_iff`, `HahnSeries.residueFieldNonnegSubringRingEquiv`, `HahnSeries.valuationSubring_toSubring_eq_nonnegSubring`, `HahnSeries.unitPart`, `HahnSeries.existsUnique_mem_posOrderIdeal_principal_decomp`, `HahnSeries.isField_nonnegSubring_iff`).

**Main declarations**

- `HahnSeries.nonnegSubsemiring`, `HahnSeries.nonnegSubring`, `HahnSeries.nonnegSubalgebra`, `HahnSeries.constantCoeffSubsemiringHom`, `HahnSeries.constantCoeffRingHom`, `HahnSeries.constantCoeffAlgHom`, `HahnSeries.nonnegC`, `HahnSeries.posOrderIdeal`, `HahnSeries.quotientPosOrderIdealRingEquiv`
- `HahnSeries.isUnit_nonnegSubring_iff`, `HahnSeries.mem_jacobson_nonnegSubring_iff`, `HahnSeries.isLocalRing_nonnegSubring_iff`, `HahnSeries.maximalIdeal_nonnegSubring`, `HahnSeries.residueFieldNonnegSubringRingEquiv`, `HahnSeries.residueFieldNonnegSubringEquivField`
- `HahnSeries.valuationSubring_toSubring_eq_nonnegSubring`, `HahnSeries.nonnegSubringRingEquivValuationSubring`, `HahnSeries.unitPart`, `HahnSeries.single_order_mul_unitPart`, `HahnSeries.existsUnique_mem_posOrderIdeal_principal_decomp`, `HahnSeries.nonnegSubring_eq_top_iff`, `HahnSeries.isField_nonnegSubring_iff`

**Literature-linked results**

- *theorem, exact match* — Nonnegative-order valuation ring, constant-coefficient map, positive-order ideal, residue-ring isomorphism, valuation-ring instance, and unit-part extraction. (7 declarations; Ribenboim 1992; Engler & Prestel 2005; Aschenbrenner, van den Dries & van der Hoeven 2017)
- *theorem, exact match* — Unique leading-monomial times unit-part factorization, principal-unit decomposition, and surjectivity of the Hahn valuation. (4 declarations; Ribenboim 1992; Engler & Prestel 2005)

**Sources**: [Engler & Prestel 2005](https://doi.org/10.1007/3-540-30035-x), *Valued Fields*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Aschenbrenner, van den Dries & van der Hoeven 2017](https://doi.org/10.23943/princeton/9780691175423.001.0001), *Asymptotic Differential Algebra and Model Theory of Transseries*; [Ribenboim 1992](https://doi.org/10.1007/bf02567077), *Fields: algebraically closed and others*


