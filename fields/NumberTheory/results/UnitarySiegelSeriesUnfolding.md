# Unitary Siegel Series Unfolding

Area `PaperLib.NumberTheory.UnitarySiegelSeriesUnfolding` of DeepMind's PaperLib: 13 modules, 299 public theorems, 110 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BinaryNormCount` | 17 | DVR `2 × 2` Hermite Normal Form and Inert Norm Congruence Counting |
| `BinarySiegelPoly` | 1 | Exact Inert Rank-Two Local Hermitian Siegel Polynomials |
| `HermitianLocalAlgebra` | 78 | Local Unramified Quadratic Étale Algebras, Hermitian Dual Lattices, and Denominator Norms |
| `HermitianSiegelSeries` | 42 | Local Hermitian Siegel Series, Norm Gauss Sums, and Kitaoka–Shimura Representation Densities |
| `InertFrameCount` | 5 | Inert Residue-Field Primitive Hermitian Frame Counting |
| `LocalSiegelSeries` | 28 | Local Unitary Siegel Series: Valuations, Hermitian Determinants, and Diagonalization |
| `PadicUnramifiedInstances` | 18 | Concrete $p$-Adic Unramified Quadratic Étale Instances and Additive Character |
| `PrimitiveFrameCount` | 23 | Primitive Hermitian Frame Counting and Hensel Lifting |
| `ShimuraAnalyticFactor` | 24 | Shimura Analytic Factorization and Normalized Whittaker Functional Equation |
| `SiegelFactorization` | 6 | Primitive Representation Decomposition for Local Hermitian Siegel Series |
| `SiegelPolyCombinatorics` | 46 | Shimura–Ikeda Local Hermitian Siegel Polynomials and Intertwining Functional Equation |
| `SplitBinarySiegel` | 1 | Split Rank-Two Local Hermitian Siegel Polynomials |
| `UnimodularBlockReduction` | 10 | General-Rank Unimodular Block Direct Sum and Dimension Reduction |

### DVR `2 × 2` Hermite Normal Form and Inert Norm Congruence Counting

`PaperLib.NumberTheory.UnitarySiegelSeriesUnfolding.BinaryNormCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitarySiegelSeriesUnfolding/BinaryNormCount.lean) · 17 public theorems · 1 definitions · 810 lines

This module establishes the `2 × 2` Hermite normal form classification over a discrete valuation ring, rank-two diagonal and residue-rank helper identities for unramified quadratic étale data, divisibility subgroup cardinalities in quotient rings `O / (ϖ^m)` and `O_E / (ϖ^m)`, and the Hensel-lifted exact count of solutions to the inert quadratic norm congruence `Nm(a) ≡ u₀ (mod ϖ^k)` in `O_E / (ϖ^m)`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_unit_mul_pow_dvr`, `hnf2`, `hnf2_det`, `exists_gl_mul_hnf2`, `gl_mul_hnf2_eq_iff`, `range_mul_gl_eq`, `mul_pow_varpi_cancel_OE`, `diag2_eq_fun`, `diag2_isHermitian`, `diag2_hermDetVal`, `diag2_hermDetInt_ne`, `denomExpQuot_two_cases`, `eulerFactor_two`, `card_quotO_dvd`, `card_quotOE_dvd`, `card_inert_norm_mod_pow_eq`, `card_inert_norm_mod_pow`, `hermDetInt_mul_factor`

**Literature-linked results**

- *theorem, close match* — DVR 2x2 Hermite normal form classification and inert norm congruence counting (17 declarations; Katsurada 1999; Shimura 1997)

**Sources**: [Katsurada 1999](https://doi.org/10.1353/ajm.1999.0013), *An explicit formula for Siegel series*; [Shimura 1997](https://doi.org/10.1090/cbms/093), *Euler Products and Eisenstein Series*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Shimura 2010](https://doi.org/10.1007/978-1-4419-1732-4), *Arithmetic of Quadratic Forms*


### Exact Inert Rank-Two Local Hermitian Siegel Polynomials

`PaperLib.NumberTheory.UnitarySiegelSeriesUnfolding.BinarySiegelPoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitarySiegelSeriesUnfolding/BinarySiegelPoly.lean) · 1 public theorems · 3 definitions · 1,200 lines

This module proves the exact closed-form bridge theorem identifying the canonical Shimura–Ikeda local Hermitian Siegel polynomial `UnitarySiegel.siegelPoly` for rank `n = 2` on diagonal uniformizer-power matrices `diag(ϖ^a, ϖ^b)` (`a ≤ b`) with `UnitarySiegel.siegelPolyTwo` in the inert (`U.quadSign = -1`) unramified quadratic case, using the `2 × 2` Hermite normal form and inert norm congruence counts from `BinaryNormCount`.

**Public declarations** (extracted from source; the module docstring lists none)

`siegelPoly_two_diag_pow_inert`

**Literature-linked results**

- *theorem, exact match* — Exact closed form of inert rank-two local Hermitian Siegel polynomials (1 declaration; Ikeda 2008; Ikeda 2017; Cho & Yamauchi 2020)

**Sources**: [Ikeda 2008](https://doi.org/10.1112/s0010437x08003643), *On the lifting of hermitian modular forms*; [Ikeda 2017](https://doi.org/10.1016/j.jnt.2016.08.002), *On the functional equation of the Siegel series*; [Cho & Yamauchi 2020](https://doi.org/10.1007/s00208-020-01999-2), *A reformulation of the Siegel series and intersection numbers*; [Shimura 1997](https://doi.org/10.1090/cbms/093), *Euler Products and Eisenstein Series*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*


### Local Unramified Quadratic Étale Algebras, Hermitian Dual Lattices, and Denominator Norms

`PaperLib.NumberTheory.UnitarySiegelSeriesUnfolding.HermitianLocalAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitarySiegelSeriesUnfolding/HermitianLocalAlgebra.lean) · 78 public theorems · 28 definitions · 1,472 lines

Flags: 1 formalization caveat

This module develops the foundational local non-archimedean algebra for Hermitian Siegel series over an unramified quadratic étale algebra $E/F$ (both split and inert) over a local discrete valuation ring $\mathcal{O}_F$ with uniformizer $\varpi$ and finite residue field of cardinality $q$.

**Main Definitions and Results**

- `UnitarySiegel.SwapProd`, `UnitarySiegel.UnramifiedQuadEtale`: Canonical unramified quadratic étale algebra structure over a DVR with finite residue field, with split (`SwapProd`) and inert (`QuadraticAlgebra`) constructors.
- `UnitarySiegel.isDualIntegralHerm_iff_isIntegralHerm`: Self-duality $\mathrm{Herm}_n^*(\mathcal{O}_E) = \mathrm{Herm}_n(\mathcal{O}_E)$.
- `UnitarySiegel.QuotO`, `UnitarySiegel.QuotOE`, `UnitarySiegel.HermQuot`, `UnitarySiegel.denomExpQuot`, `UnitarySiegel.denomExp`, `UnitarySiegel.denomNorm`: Finite Hermitian quotients with exact cardinality $q^{n^2 e}$, and canonical elementary-divisor denominator exponent and norm with $\mathrm{GL}_n(\mathcal{O}_E)$- and integral-shift invariance.
- All theorems are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Product-ring presentation of split unramified quadratic etale algebras (25 declarations; Neukirch 1999; Knus 1991)
- *theorem, close match* — Local unramified quadratic etale algebras, Hermitian dual lattices, and denominator norms (53 declarations; Jacobowitz 1962; O’Meara 1973)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*; [Jacobowitz 1962](https://doi.org/10.2307/2372982), *Hermitian Forms Over Local Fields*; [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Shimura 2010](https://doi.org/10.1007/978-1-4419-1732-4), *Arithmetic of Quadratic Forms*


### Local Hermitian Siegel Series, Norm Gauss Sums, and Kitaoka–Shimura Representation Densities

`PaperLib.NumberTheory.UnitarySiegelSeriesUnfolding.HermitianSiegelSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitarySiegelSeriesUnfolding/HermitianSiegelSeries.lean) · 42 public theorems · 15 definitions · 1,498 lines

Flags: 1 formalization caveat

This module develops the local non-archimedean Hermitian Siegel series $b_v(B; T)$ over an unramified quadratic étale algebra $E/F$ (both split and inert) over a local discrete valuation ring $\mathcal{O}_F$ with uniformizer $\varpi$ and finite residue field of cardinality $q$:

- **Unramified additive characters** (`UnramifiedAddChar`, `UnramifiedAddChar.quotChar`, `UnramifiedAddChar.sum_quotO_eq_ite`, `UnramifiedAddChar.sum_quotO_units_eq`).
- **Quotient norm, Hermitian trace pairing, and dual-lattice indicator** (`QuotOE.normQuot`, `hermQuotTrace`, `UnramifiedAddChar.hermQuotPair`, `UnramifiedAddChar.hermQuotPairNeg`, `sum_hermQuotPair_eq_ite`, `dualLatticeIndicator`, `dualLatticeIndicator_eq_ite`).
- **Local Hermitian Siegel series** (`denomExp_le_implies_pow_smul_integral`, `truncSiegelSeries`, `siegelCoeffInt`, `localSiegelSeries`, `localSiegelSeries_eq_zero_of_not_dualIntegral`, `localSiegelSeries_conj_gl`, `summable_siegelCoeffInt`, `tendsto_truncSiegelSeries`).
- **Exact norm Gauss sums** (`normGaussSum_quotOE`, `hermMatrixGaussSum`) in both split and inert cases, valid in all residue characteristics including `2`.
- **Exact Kitaoka–Shimura representation-density identity** (`repCount`, `repDensity`, `repDensity_eq_truncSiegelSeries`, `tendsto_repDensity_localSiegelSeries`).

**Public declarations** (extracted from source; the module docstring lists none)

`UnramifiedAddChar`, `toAddChar_algebraMap`, `toAddChar_add_algebraMap`, `toAddChar_sub_algebraMap`, `isRootOfUnity_toAddChar`, `norm_toAddChar`, `toAddChar_neg_eq_star`, `quotChar`, `quotChar_mk`, `norm_quotChar`, `exists_quotChar_mul_ne_one`, `sum_quotO_eq_ite`, `sum_quotO_units_eq`, `QuotOE.normQuot`, `QuotOE.normQuot_mk`, `QuotOE.ofQuotO_normQuot`, `QuotOE.normQuot_star`, `hermQuotTrace`, `ofQuotO_hermQuotTrace`, `hermQuotTrace_comm`, `hermQuotTrace_conj_gl`, `UnramifiedAddChar.hermQuotPair`, `UnramifiedAddChar.hermQuotPairNeg`, `UnramifiedAddChar.norm_hermQuotPair`, `UnramifiedAddChar.norm_hermQuotPairNeg`, `sum_hermQuotPair_eq_ite`, `dualLatticeIndicator`, `dualLatticeIndicator_eq_ite`, `dualLatticeIndicator_eq_ite_isIntegralHerm`, `denomExpQuot_le_mul`, `denomExp_le_implies_pow_smul_integral`, `truncSiegelSeries`, `siegelCoeffInt`, `localSiegelSeries`, `siegelCoeffInt_eq_level`, `truncSiegelSeries_conj_gl`, `siegelCoeffInt_conj_gl`, `localSiegelSeries_eq_zero_of_not_dualIntegral`, `localSiegelSeries_of_integral`, `localSiegelSeries_conj_gl` …

**Literature-linked results**

- *theorem, close match* — Unramified additive characters, dual-lattice indicators, and quotient Hermitian trace pairings (19 declarations; Shimura 1997; Kitaoka 1993)
- *theorem, close match* — Local Hermitian Siegel series, exponential sums, and Kitaoka-Shimura representation densities (23 declarations; Ikeda 2008; Hironaka 1999; Katsurada 1999)

**Sources**: [Shimura 1997](https://doi.org/10.1090/cbms/093), *Euler Products and Eisenstein Series*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Ikeda 2008](https://doi.org/10.1112/s0010437x08003643), *On the lifting of hermitian modular forms*; [Hironaka 1999](https://doi.org/10.2969/jmsj/05130553), *Spherical functions and local densities on hermitian forms*; [Katsurada 1999](https://doi.org/10.1353/ajm.1999.0013), *An explicit formula for Siegel series*; [Shimura 2010](https://doi.org/10.1090/surv/082), *Arithmeticity in the Theory of Automorphic Forms*; [Freitag 1991](https://doi.org/10.1007/bfb0093829), *Singular Modular Forms and Theta Relations*


### Inert Residue-Field Primitive Hermitian Frame Counting

`PaperLib.NumberTheory.UnitarySiegelSeriesUnfolding.InertFrameCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitarySiegelSeriesUnfolding/InertFrameCount.lean) · 5 public theorems · 1 definitions · 1,301 lines

This module computes exact Hermitian unit-sphere, isotropic-cone, and arbitrary-rank primitive Hermitian frame cardinalities and densities over the residue field of an inert unramified quadratic extension $E/F$.

**Public declarations** (extracted from source; the module docstring lists none)

`inert_card_herm_unit_sphere_zero`, `inert_card_herm_unit_sphere`, `inert_card_herm_isotropic_nonzero`, `inert_primRepDensity_diag`, `primRepDensity_diag`

**Literature-linked results**

- *theorem, exact match* — Inert residue-field Hermitian unit spheres, isotropic cones, and primitive frame counts (5 declarations; Hironaka 1999; Hironaka 2011; Ikeda 2008)

**Sources**: [Hironaka 1999](https://doi.org/10.2969/jmsj/05130553), *Spherical functions and local densities on hermitian forms*; [Hironaka 2011](https://doi.org/10.1142/9789814355605_0006), *Spherical functions on U(2n)/ (U(n) × U(n)) and hermitian Siegel series*; [Ikeda 2008](https://doi.org/10.1112/s0010437x08003643), *On the lifting of hermitian modular forms*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Shimura 2010](https://doi.org/10.1007/978-1-4419-1732-4), *Arithmetic of Quadratic Forms*


### Local Unitary Siegel Series: Valuations, Hermitian Determinants, and Diagonalization

`PaperLib.NumberTheory.UnitarySiegelSeriesUnfolding.LocalSiegelSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitarySiegelSeriesUnfolding/LocalSiegelSeries.lean) · 28 public theorems · 11 definitions · 1,049 lines

Flags: 1 formalization caveat

This module develops the valuation, Hermitian determinant, and integral diagonalization theory over an unramified quadratic étale algebra $E/F$ (both split and inert) over a local discrete valuation ring $\mathcal{O}_F$ with uniformizer $\varpi$ and finite residue field of cardinality $q$.

**Main Definitions and Results**

- `UnitarySiegel.valO`, `UnitarySiegel.hermDetInt`, `UnitarySiegel.hermDetVal`: $\varpi$-adic valuation on $\mathcal{O}_F$, integral Hermitian determinant, and its $\mathrm{GL}_n(\mathcal{O}_E)$-invariant valuation.
- `UnitarySiegel.jacobowitz_diag_integral`, `UnitarySiegel.jacobowitz_diag_varpi_pow`, `UnitarySiegel.exists_herm_lift_quot`, `UnitarySiegel.jacobowitz_diag_quot`, `UnitarySiegel.denomExpQuot_diagonal`, `UnitarySiegel.denomExpQuot_eq_zero_iff`: Integral diagonalization of Hermitian matrices over $\mathcal{O}_E$ (for both split and inert $E/F$, in all residue characteristics including $2$) and explicit denominator exponent formula on diagonal and quotient Hermitian matrices.
- All theorems are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Discrete valuations, Hermitian determinants, and Jacobowitz diagonalization over unramified DVRs (24 declarations; Jacobowitz 1962; O’Meara 1973)
- *theorem, close match* — Denominator-exponent bounds and integral reductions for local unitary Siegel series (4 declarations; Shimura 1997; Katsurada 1999)

**Sources**: [Jacobowitz 1962](https://doi.org/10.2307/2372982), *Hermitian Forms Over Local Fields*; [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*; [Shimura 1997](https://doi.org/10.1090/cbms/093), *Euler Products and Eisenstein Series*; [Katsurada 1999](https://doi.org/10.1353/ajm.1999.0013), *An explicit formula for Siegel series*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*


### Concrete $p$-Adic Unramified Quadratic Étale Instances and Additive Character

`PaperLib.NumberTheory.UnitarySiegelSeriesUnfolding.PadicUnramifiedInstances` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitarySiegelSeriesUnfolding/PadicUnramifiedInstances.lean) · 18 public theorems · 4 definitions · 523 lines

This module constructs concrete $p$-adic local field instantiations of `UnitarySiegel.UnramifiedQuadEtale` in both the split and inert regimes, together with the canonical unramified $p$-adic additive character $\psi_p : \mathbb{Q}_p \to \mathbb{C}^\times$ of conductor $\mathbb{Z}_p$.

**Main Definitions and Results**

- `UnitarySiegel.padicIntQuotSpanEquiv`: Canonical ring isomorphism $\mathbb{Z}_p / (p) \simeq \mathbb{Z}/p\mathbb{Z}$.
- `UnitarySiegel.padicSplitUnramified`: Concrete split unramified quadratic étale datum $(\mathbb{Q}_p \times \mathbb{Q}_p)/\mathbb{Q}_p$ for every prime $p$.
- `UnitarySiegel.padicIntThree_exists_sq_eq`: Hensel square-root lifting in $\mathbb{Z}_3$ for principal units $u \equiv 1 \pmod 3$.
- `UnitarySiegel.padicInertThreeUnramified`: Concrete inert unramified quadratic étale datum $\mathbb{Q}_3(\sqrt{-1})/\mathbb{Q}_3$.
- `UnitarySiegel.padicAddChar`: Canonical unramified $p$-adic additive character $\psi_p : \mathbb{Q}_p \to \mathbb{C}^\times$ trivial on $\mathbb{Z}_p$ with $\psi_p(p^{-1}) = \exp(2\pi i / p) \neq 1$.
- All theorems are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Concrete p-adic split and inert unramified quadratic etale algebra instances and additive characters (18 declarations; Neukirch 1999; Koblitz 1977)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Koblitz 1977](https://doi.org/10.1007/978-1-4684-0047-2), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*; [Lang 1994](https://doi.org/10.1007/978-1-4612-0853-2), *Algebraic Number Theory*; [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*


### Primitive Hermitian Frame Counting and Hensel Lifting

`PaperLib.NumberTheory.UnitarySiegelSeriesUnfolding.PrimitiveFrameCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitarySiegelSeriesUnfolding/PrimitiveFrameCount.lean) · 23 public theorems · 6 definitions · 1,265 lines

This module develops local primitive representation counts and densities for Hermitian forms over an unramified quadratic étale algebra $E/F$ (both split and inert) over a local discrete valuation ring $\mathcal{O}_F$ with finite residue field of cardinality $q$, proves smooth Hensel lifting in all residue characteristics (including $2$), and evaluates exact residue-field primitive representation densities in the split case for both unimodular and general-rank diagonal matrices.

**Main Definitions and Results**

- `UnitarySiegel.QuotOE.projLe`, `UnitarySiegel.IsPrimitiveMat`, `UnitarySiegel.primRepCount`, `UnitarySiegel.primRepDensity`: Primitive matrices over $\mathcal{O}_E/(\varpi^e)$ and their local representation counts and densities.
- `UnitarySiegel.primRepCount_lift_succ`, `UnitarySiegel.primRepDensity_lift_succ`, `UnitarySiegel.primRepDensity_eq_one`: Smooth Hensel lifting for primitive Hermitian representations in all residue characteristics (including $2$), showing stability of `primRepDensity` for all $e \ge 1$.
- `UnitarySiegel.exists_leftInv_iff_linearIndependent_cols`, `UnitarySiegel.card_leftInv_mat_field`, `UnitarySiegel.split_fullRank_fiber_count`: Exact residue-field primitive frame and fiber counts over finite fields.
- `UnitarySiegel.split_primRepDensity_unimodular`, `UnitarySiegel.split_primRepDensity_diag`: Exact residue-field primitive representation densities in the split case for unimodular Hermitian matrices and general-rank diagonal matrices ($0 \le r \le n \le k$).
- All theorems are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Primitive Hermitian frame counting over finite quotients and Hensel lifting (23 declarations; Hironaka 1999; Kitaoka 1993)

**Sources**: [Hironaka 1999](https://doi.org/10.2969/jmsj/05130553), *Spherical functions and local densities on hermitian forms*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Shimura 2010](https://doi.org/10.1007/978-1-4419-1732-4), *Arithmetic of Quadratic Forms*; [O’Meara 1973](https://doi.org/10.1007/978-3-662-41922-9), *Introduction to Quadratic Forms*


### Shimura Analytic Factorization and Normalized Whittaker Functional Equation

`PaperLib.NumberTheory.UnitarySiegelSeriesUnfolding.ShimuraAnalyticFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitarySiegelSeriesUnfolding/ShimuraAnalyticFactor.lean) · 24 public theorems · 3 definitions · 556 lines

This module establishes Shimura's analytic factorization theorem for the local non-archimedean Hermitian Siegel series over an unramified quadratic étale algebra $E/F$ (both split and inert cases, all residue characteristics, and all ranks $n \in \mathbb{N}$), develops the complex $s$-variable local Hermitian Siegel series and local Euler factor, and deduces Ikeda's functional equation, palindromic symmetry, and integer-weight integrality and reciprocity from the normalized $\psi_\beta$-Whittaker intertwining identity.

**Main Results**

- `UnitarySiegel.siegelCoeffInt_eq_poly_coeff`: Exact identification of every power-series coefficient `siegelCoeffInt ψ B m` with the `m`-th coefficient of `siegelEulerPoly U n * siegelPoly U B`.
- `UnitarySiegel.siegelCoeffInt_eq_zero_of_gt_natDegree`: Finiteness of the local Hermitian Siegel series for every nondegenerate integral Hermitian matrix `B`.
- `UnitarySiegel.localSiegelSeries_eq_siegelPoly_eval`: Shimura's analytic factorization `b_v(B; z) = (E_n · F_B)(z)` valid for all `z : ℂ`.
- `UnitarySiegel.localSiegelSeries_unimodular`: Unimodular evaluation `b_v(B; z) = E_n(z)`.
- `UnitarySiegel.localSiegelSeriesS`, `UnitarySiegel.siegelEulerFactorS`, `UnitarySiegel.siegelNormFactorS`, and `UnitarySiegel.localSiegelSeriesS_eq_mul_siegelPoly`: Complex `s`-variable local Hermitian Siegel series and local Euler factor factorization.
- `UnitarySiegel.ikeda_funcEq_of_normalized_whittaker`: Deduction of Ikeda's polynomial functional equation, exact degree, leading coefficient, palindromic coefficient symmetry, and integer-weight integrality and reciprocity from the normalized Siegel intertwining identity.
- All theorems are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Shimura analytic factorization of local Siegel series and normalized Whittaker functional equations (24 declarations; Shimura 1997; Ikeda 2008; Ikeda 2017)

**Sources**: [Shimura 1997](https://doi.org/10.1090/cbms/093), *Euler Products and Eisenstein Series*; [Ikeda 2008](https://doi.org/10.1112/s0010437x08003643), *On the lifting of hermitian modular forms*; [Ikeda 2017](https://doi.org/10.1016/j.jnt.2016.08.002), *On the functional equation of the Siegel series*; [Shimura 2010](https://doi.org/10.1090/surv/082), *Arithmeticity in the Theory of Automorphic Forms*; [Moeglin & Waldspurger 1995](https://doi.org/10.1017/cbo9780511470905), *Spectral Decomposition and Eisenstein Series*


### Primitive Representation Decomposition for Local Hermitian Siegel Series

`PaperLib.NumberTheory.UnitarySiegelSeriesUnfolding.SiegelFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitarySiegelSeriesUnfolding/SiegelFactorization.lean) · 6 public theorems · 7 definitions · 1,446 lines

This module proves the exact primitive representation decomposition for local Hermitian representation densities over an unramified quadratic étale algebra $E/F$ (both split and inert cases, all residue characteristics, and all ranks $0 \le n \le k$), bridging representation densities to the canonical Shimura--Ikeda local Hermitian Siegel polynomial.

**Main Results**

- `UnitarySiegel.exists_prim_mul_factor`: Primitive-right-divisor factorization $X = Y G$ over $\mathcal{O}_E$ with left-invertible $Y$ for every $k \times n$ matrix ($n \le k$).
- `UnitarySiegel.smith_square_OE`: Diagonal Smith normal form $P G Q = \mathrm{diag}(d)$ over $\mathcal{O}_E$ (both split and inert cases).
- `UnitarySiegel.card_ker_mul_right_mat_quotOE` and `UnitarySiegel.card_ker_conj_hermQuot`: Exact kernel cardinalities for right matrix multiplication and Hermitian congruence on $\mathcal{O}_{E, e}$.
- `UnitarySiegel.exists_leftInv_of_isPrimitiveMat`: Hensel-type lifting of a modulo-$\varpi$ left inverse for a primitive matrix over $\mathcal{O}_{E, e}$.
- `UnitarySiegel.repDensity_eq_siegelPoly_eval`: Exact primitive representation decomposition relating local representation densities $\alpha_e(I_k, B)$ to $(E_n \cdot F_B)((\epsilon q^{-1})^k)$ for all $k \ge n$ and $e \ge 2 v(\det B) + 1$.
- All theorems are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Smith normal form over O_E and primitive-representation decomposition of local Siegel series (6 declarations; Shimura 1997; Hironaka 1999)

**Sources**: [Shimura 1997](https://doi.org/10.1090/cbms/093), *Euler Products and Eisenstein Series*; [Hironaka 1999](https://doi.org/10.2969/jmsj/05130553), *Spherical functions and local densities on hermitian forms*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Knus 1991](https://doi.org/10.1007/978-3-642-75401-2), *Quadratic and Hermitian Forms over Rings*


### Shimura–Ikeda Local Hermitian Siegel Polynomials and Intertwining Functional Equation

`PaperLib.NumberTheory.UnitarySiegelSeriesUnfolding.SiegelPolyCombinatorics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitarySiegelSeriesUnfolding/SiegelPolyCombinatorics.lean) · 46 public theorems · 11 definitions · 1,497 lines

This module constructs the canonical Shimura–Ikeda local Hermitian Siegel polynomial `UnitarySiegel.siegelPoly` for all ranks `n` over an unramified quadratic étale algebra `E/F` (both split and inert), proves its universal structural properties, closed forms for `n = 1` and `n = 2`, and deduces palindromic coefficient symmetry and integer-weight integrality/reciprocity from the intertwining-operator functional equation.

**Public declarations** (extracted from source; the module docstring lists none)

`IsDivisorSublattice`, `isDivisorSublattice_iff`, `DivisorSublattice`, `finite_divisorSublattice`, `divisorSublattice_coset_unique`, `divisorSublatticeMat`, `divisorSublatticeHerm`, `divisorSublattice_witness_spec`, `divisorExp`, `divisorResRank`, `divisorExp_eq`, `divisorResRank_eq`, `hermDetVal_eq_divisorExp_add`, `divisorExp_le_hermDetVal`, `top_isDivisorSublattice`, `divisorExp_eq_zero_iff`, `even_valO_quadNormInt_of_inert`, `even_divisorExp_of_inert`, `denomExpQuot_one_bounds`, `primRepDensity_eq_prod_denomExpQuot`, `divisorResRank_le`, `sub_divisorResRank_le`, `divisorResRank_eq_iff_isUnit`, `primRepDensity_divisorSublatticeHerm`, `siegelEulerPoly`, `siegelEulerPoly_zero`, `siegelEulerPoly_succ`, `siegelEulerPoly_eval_zero`, `siegelPoly`, `siegelPoly_eq_sum`, `siegelPoly_eval_zero`, `siegelPoly_unimodular`, `siegelPoly_conj_gl`, `siegelPoly_natDegree_le`, `siegelPoly_eval_primRep_sum`, `siegelPolyOne`, `siegelPolyOne_eval_zero`, `siegelPolyOne_coeff`, `siegelPolyOne_natDegree`, `siegelPolyOne_leadingCoeff` …

**Literature-linked results**

- *theorem, exact match* — Divisor sublattices and residue-rank combinatorics for Hermitian Siegel polynomials (15 declarations; Hironaka 1999; Ikeda 2008)
- *theorem, exact match* — Shimura-Ikeda local Hermitian Siegel polynomials and intertwining functional equation (31 declarations; Ikeda 2017; Katsurada 1999; Cho & Yamauchi 2020)

**Sources**: [Hironaka 1999](https://doi.org/10.2969/jmsj/05130553), *Spherical functions and local densities on hermitian forms*; [Ikeda 2008](https://doi.org/10.1112/s0010437x08003643), *On the lifting of hermitian modular forms*; [Ikeda 2017](https://doi.org/10.1016/j.jnt.2016.08.002), *On the functional equation of the Siegel series*; [Katsurada 1999](https://doi.org/10.1353/ajm.1999.0013), *An explicit formula for Siegel series*; [Cho & Yamauchi 2020](https://doi.org/10.1007/s00208-020-01999-2), *A reformulation of the Siegel series and intersection numbers*; [Shimura 1997](https://doi.org/10.1090/cbms/093), *Euler Products and Eisenstein Series*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*


### Split Rank-Two Local Hermitian Siegel Polynomials

`PaperLib.NumberTheory.UnitarySiegelSeriesUnfolding.SplitBinarySiegel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitarySiegelSeriesUnfolding/SplitBinarySiegel.lean) · 1 public theorems · 19 definitions · 1,171 lines

This module establishes the exact closed form of the canonical Shimura--Ikeda local Hermitian Siegel polynomial `UnitarySiegel.siegelPoly` for rank-two diagonal matrices $\mathrm{diag}(\varpi^a, \varpi^b)$ ($a \le b$) in the split case (`U.quadSign = 1`) over an unramified quadratic étale algebra $E/F$ (all residue characteristics).

**Main Results**

- `UnitarySiegel.siegelPoly_two_diag_pow_split`: In the split case (`U.quadSign = 1`), for every $a \le b$, the local Hermitian Siegel polynomial of $\mathrm{diag}(\varpi^a, \varpi^b)$ equals `UnitarySiegel.siegelPolyTwo 1 U.resCard a b`.
- All theorems are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Exact closed form of split rank-two local Hermitian Siegel polynomials (1 declaration; Ikeda 2008; Ikeda 2017; Cho & Yamauchi 2020)

**Sources**: [Ikeda 2008](https://doi.org/10.1112/s0010437x08003643), *On the lifting of hermitian modular forms*; [Ikeda 2017](https://doi.org/10.1016/j.jnt.2016.08.002), *On the functional equation of the Siegel series*; [Cho & Yamauchi 2020](https://doi.org/10.1007/s00208-020-01999-2), *A reformulation of the Siegel series and intersection numbers*; [Shimura 1997](https://doi.org/10.1090/cbms/093), *Euler Products and Eisenstein Series*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*


### General-Rank Unimodular Block Direct Sum and Dimension Reduction

`PaperLib.NumberTheory.UnitarySiegelSeriesUnfolding.UnimodularBlockReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/UnitarySiegelSeriesUnfolding/UnimodularBlockReduction.lean) · 10 public theorems · 1 definitions · 511 lines

This module establishes general-rank unimodular dimension reduction for the canonical Shimura--Ikeda local Hermitian Siegel polynomial `UnitarySiegel.siegelPoly` over an unramified quadratic étale algebra $E/F$ (both split and inert cases, all residue characteristics).

**Main Definitions and Results**

- `UnitarySiegel.blockOneHerm`: Adjoining a `1 × 1` unimodular unit block `1` to an `n × n` matrix `B`, producing the `(n + 1) × (n + 1)` block-diagonal matrix `1 ⊕ B`.
- `UnitarySiegel.siegelPoly_blockOneHerm`: For every rank $n \ge 0$ and every nondegenerate integral Hermitian matrix $B$ (split or inert), $F_{1 \oplus B}(X) = F_B(\epsilon q X)$.
- `UnitarySiegel.siegelPoly_blockOneHerm_funcEq`: Unimodular dimension reduction preserves Ikeda's functional equation of degree $d$, multiplying the sign by $\epsilon^d$.
- All theorems are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — General-rank unimodular block direct-sum dimension reduction for local Siegel polynomials (10 declarations; Ikeda 2008; Ikeda 2017)

**Sources**: [Ikeda 2008](https://doi.org/10.1112/s0010437x08003643), *On the lifting of hermitian modular forms*; [Ikeda 2017](https://doi.org/10.1016/j.jnt.2016.08.002), *On the functional equation of the Siegel series*; [Kitaoka 1993](https://doi.org/10.1017/cbo9780511666155), *Arithmetic of Quadratic Forms*; [Shimura 1997](https://doi.org/10.1090/cbms/093), *Euler Products and Eisenstein Series*


