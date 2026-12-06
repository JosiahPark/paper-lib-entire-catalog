# Modular Maass L

Area `PaperLib.NumberTheory.ModularMaassL` of DeepMind's PaperLib: 7 modules, 289 public theorems, 110 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnalyticLFunctions` | 35 | Rankin–Selberg Convolutions, Smooth AFEs, Convexity, Zero-Free Regions, and $\delta$-Symbols |
| `HolomorphicNewformsHecke` | 37 | Holomorphic Modular Forms, Full Hecke Algebras, Petersson Pairings, and Eichler--Selberg Traces |
| `MaassFormsKuznetsov` | 25 | Petersson Kloosterman–Bessel Series, Kuznetsov Transforms, and Holomorphic Voronoï Summation |
| `ModularEllipticCurves` | 46 | Modular Curves, Rational Tate Endomorphism Actions, and Elliptic Curve Isogenies |
| `SiegelJacobiHilbertBianchi/Jacobi` | 49 | Holomorphic Jacobi Forms and Fourier–Jacobi Restriction |
| `SiegelJacobiHilbertBianchi/Siegel` | 47 | Siegel Modular Forms, Slash Operators, and Fourier Expansions |
| `SiegelJacobiHilbertBianchi/SiegelPhi` | 50 | Siegel $\Phi$-Operator and Genus-`1` Equivalence |

### Rankin–Selberg Convolutions, Smooth AFEs, Convexity, Zero-Free Regions, and $\delta$-Symbols

`PaperLib.NumberTheory.ModularMaassL.AnalyticLFunctions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularMaassL/AnalyticLFunctions.lean) · 35 public theorems · 10 definitions · 1,483 lines

Flags: 5 results depend on megatheorems · 2 formalization caveats

Analytic $L$-function theory across four interfaces: Rankin–Selberg convolutions of holomorphic newforms (`HeckeRing.GL2.Newform`), archimedean AFE weights and vertical-strip convexity on `TauCeti.LFunctions.AnalyticLFunctionData`, symmetric Mellin contour shifts, critical-line growth and subconvexity families, and zero-free regions (`AnalyticLFunction`), and smooth Ramanujan–Kloosterman $\delta$-symbol identities (`CircleMethod`). All unmarked declarations are proved under standard Lean axioms, while the `@[megatheorem_corollary]` Rankin–Selberg Satake and divisor-bound theorems derive from `HeckeRing.GL2.Newform.hasPureSatakeParameters`.

**Main declarations**

- `HeckeRing.GL2.Newform.unitaryCoeff`, `HeckeRing.GL2.Newform.rankinSelbergEulerPoly`, `HeckeRing.GL2.Newform.naiveRankinSelbergCoeff`, `HeckeRing.GL2.Newform.LSeriesSummable_naiveRankinSelbergCoeff`
- `TauCeti.LFunctions.AnalyticLFunctionData.afeWeight`, `TauCeti.LFunctions.AnalyticLFunctionData.lFunction_eq_afe`, `TauCeti.LFunctions.AnalyticLFunctionData.norm_lFunction_half_add_mul_I_le_convexity`
- `AnalyticLFunction.symmetric_mellin_contour_shift`, `AnalyticLFunction.HasCriticalLineExponent`, `AnalyticLFunction.IsSubconvexFamily`, `AnalyticLFunction.phragmen_lindelof_convexity_strip`, `AnalyticLFunction.hasCriticalLineExponent_even_dirichlet_one_fourth`
- `CircleMethod.smoothDeltaWeight`, `CircleMethod.tsum_ramanujanSum_mul_smoothDeltaWeight`, `CircleMethod.tsum_kloostermanSum_mul_smoothDeltaWeight`

**Literature-linked results**

- *theorem, exact match* — Proves unit-circle root bounds for Rankin-Selberg local polynomials, symmetric approximate functional equations, Phragmén-Lindelöf strip convexity, classical zero-free regions, and delta-method Ramanujan/Kloosterman identities. (35 declarations; Duke, Friedlander & Iwaniec 2002; Rankin 1939; Hoffstein & Lockhart 1994)

**Sources**: [Iwaniec 1997](https://doi.org/10.1090/gsm/017), *Topics in Classical Automorphic Forms*; [Goldfeld 2006](https://doi.org/10.1017/cbo9780511542923), *Automorphic Forms and L-Functions for the Group GL(n, R)*; [Motohashi 1997](https://doi.org/10.1017/cbo9780511983399), *Spectral Theory of the Riemann Zeta-Function*; [Duke, Friedlander & Iwaniec 2002](https://doi.org/10.1007/s002220200223), *The subconvexity problem for Artin L -functions*; [Rankin 1939](https://doi.org/10.1017/s0305004100021101), *Contributions to the theory of Ramanujan's function tau(n) and similar arithmetical functions. II. The order of the Fourier coefficients of integral modular forms*; [Shahidi 1981](https://doi.org/10.2307/2374219), *On Certain L-Functions*; [Hoffstein & Lockhart 1994](https://doi.org/10.2307/2118543), *Coefficients of Maass Forms and the Siegel Zero*


### Holomorphic Modular Forms, Full Hecke Algebras, Petersson Pairings, and Eichler--Selberg Traces

`PaperLib.NumberTheory.ModularMaassL.HolomorphicNewformsHecke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularMaassL/HolomorphicNewformsHecke.lean) · 37 public theorems · 19 definitions · 974 lines

Flags: 1 result depend on megatheorems · 1 formalization caveat

Develops the reusable theory of holomorphic modular and cusp forms for $\Gamma_1(N)$ and $\Gamma_0(N)$: full complex and rational cuspidal Hecke algebras, eigenform algebra characters, general-index commutation of `heckeTCuspNat`, the index-normalized Petersson pairing (Nebentypus orthogonality and level-change invariance), Atkin--Lehner--Li newform decomposition, Deligne's $O_{g,\varepsilon}(n^{(k-1)/2+\varepsilon})$ bound for arbitrary weight-$k \ge 2$ cusp forms, and the Hijikata--Cohen--Oesterlé Eichler--Selberg orbital weights with level-one trace specialization and general-level odd-parity vanishing. All unmarked declarations are proved under standard Lean axioms, while the `@[megatheorem_corollary]` `CuspForm.exists_norm_qExpansion_coeff_le_rpow` deduces the general cusp-form bound from `HeckeRing.GL2.Newform.hasPureSatakeParameters`.

**Main declarations**

- `ModularForm.fullHeckeAlgebraComplex`, `ModularForm.fullHeckeAlgebraRat`, `ModularForm.newspaceHeckeAlgebra`, `ModularForm.cuspidalEigenformAlgHom`, `ModularForm.cuspidalEigenformRatAlgHom`, `ModularForm.commute_heckeTCuspNat`
- `ModularForm.centerAdjoinedIndex`, `ModularForm.indexNormPeterssonInner`, `ModularForm.indexNormPeterssonInner_eq_zero_of_ne_char`, `ModularForm.indexNormPeterssonInner_restrict`
- `CuspForm.exists_norm_qExpansion_coeff_le_rpow`
- `ModularForm.dedekindPsi`, `ModularForm.extendDirichletChar`, `ModularForm.eichlerSelbergScalarTerm`, `ModularForm.eichlerSelbergWeightedClassNum`, `ModularForm.eichlerSelbergMu`, `ModularForm.eichlerSelbergEllipticTerm`, `ModularForm.eichlerSelbergHyperbolicTerm`, `ModularForm.eichlerSelbergWeightTwoCorr`, `ModularForm.eichlerSelbergTraceRHS`
- `ModularForm.eichlerSelbergTraceRHS_levelOne`, `ModularForm.trace_heckeTCuspLevelOne_eq_eichlerSelbergTraceRHS`, `ModularForm.cuspFormCharSpace_eq_bot_of_chi_neg_one_ne`, `ModularForm.trace_cuspFormCharSpace_eq_zero_of_chi_neg_one_ne`

**Literature-linked results**

- *theorem, exact match* — Proves commutativity and Q-duality of newspace Hecke algebras, subgroup-independence of normalized Petersson inner products, parity vanishing, and the level-one Eichler-Selberg trace formula. (37 declarations; Atkin & Lehner 1970; Hijikata 1974; Atkin & Li 1978)

**Sources**: [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; [Miyake 1989](https://doi.org/10.1007/3-540-29593-3), *Modular Forms*; [Stein 2007](https://doi.org/10.1090/gsm/079), *Modular Forms, a Computational Approach*; [Atkin & Lehner 1970](https://doi.org/10.1007/bf01359701), *Hecke operators on Γ₀(m)*; [Hijikata 1974](https://doi.org/10.2969/jmsj/02610056), *Explicit formula of the traces of Hecke operators for Gamma0(N)*; [Atkin & Li 1978](https://doi.org/10.1007/bf01390245), *Twists of newforms and pseudo-eigenvalues of W-operators*


### Petersson Kloosterman–Bessel Series, Kuznetsov Transforms, and Holomorphic Voronoï Summation

`PaperLib.NumberTheory.ModularMaassL.MaassFormsKuznetsov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularMaassL/MaassFormsKuznetsov.lean) · 25 public theorems · 9 definitions · 868 lines

Flags: 1 formalization caveat

Develops the Kloosterman–Bessel harmonic-analysis and summation toolkit on $\Gamma_0(N)$ under standard Lean axioms:

1. **Nebentypus-twisted Kloosterman sums and Petersson orthonormal bases**: `nebentypusKloostermanSum`, specialization to `Int.kloostermanSum`, symmetry $S_\chi(m, n; c) = S_{\chi^{-1}}(n, m; c)$, modulus bound, `peterssonKloostermanTerm`, absolute convergence for $k \ge 3$, `IsPeterssonOrthonormalBasis` existence and basis invariance, and non-degeneracy on $S_{12}(\mathrm{SL}_2(\mathbb{Z}))$.
2. **Parity sharpness for the Petersson Kloosterman–Bessel identity**: the parity-sharpness counterexample `not_petersson_trace_without_parity` proved under standard Lean axioms.
3. **Kuznetsov spectral test functions and $J$/$K$-Bessel integral transforms**: `IsKuznetsovTestFunction`, Gaussian witness $e^{-s^2}$, `kuznetsovDeltaWeight` and its integrability, `kuznetsovPlusTransform`, and `kuznetsovMinusTransform` with integrability.
4. **Holomorphic Voronoï–Hankel transform and cusp-switching slash identity**: `voronoiBesselTransform`, arbitrary polynomial decay `voronoiBesselTransform_rapid_decay` via iterated Bessel integration by parts, `summable_norm_voronoiDualSeries` for all weights $k \in \mathbb{N}$ under standard Lean axioms, and `voronoiCuspMatrix` with `slash_voronoiCuspMatrix_apply`.

**Main declarations**

- `ModularForm.nebentypusKloostermanSum`, `ModularForm.peterssonKloostermanTerm`, `ModularForm.IsPeterssonOrthonormalBasis`, `ModularForm.exists_isPeterssonOrthonormalBasis`, `ModularForm.exists_isPeterssonOrthonormalBasis_levelOne_twelve_pos`, `ModularForm.sum_qExpansion_eq_of_isPeterssonOrthonormalBasis`
- `ModularForm.not_petersson_trace_without_parity`
- `ModularForm.IsKuznetsovTestFunction`, `ModularForm.kuznetsovDeltaWeight`, `ModularForm.kuznetsovPlusTransform`, `ModularForm.kuznetsovMinusTransform`
- `ModularForm.voronoiBesselTransform`, `ModularForm.voronoiBesselTransform_rapid_decay`, `ModularForm.summable_norm_voronoiDualSeries`, `ModularForm.voronoiCuspMatrix`, `ModularForm.slash_voronoiCuspMatrix_apply`

**Literature-linked results**

- *theorem, exact match* — Proves symmetry and Weil-type bounds for nebentypus Kloosterman sums, existence of Petersson orthonormal bases, rapid decay of Voronoï J-Bessel transforms, and absolute convergence of dual cusp series. (25 declarations; Kuznetsov 1981; Bruggeman 1978; Duke, Friedlander & Iwaniec 2002)

**Sources**: [Iwaniec 2002](https://doi.org/10.1090/gsm/053), *Spectral Methods of Automorphic Forms*; [Iwaniec 1997](https://doi.org/10.1090/gsm/017), *Topics in Classical Automorphic Forms*; [Motohashi 1997](https://doi.org/10.1017/cbo9780511983399), *Spectral Theory of the Riemann Zeta-Function*; [Kuznetsov 1981](https://doi.org/10.1070/sm1981v039n03abeh001518), *Petersson's conjecture for cusp forms of weight zero and Linnik's conjecture. Sums of Kloosterman sums*; [Bruggeman 1978](https://doi.org/10.1007/bf01406220), *Fourier coefficients of cusp forms*; [Duke, Friedlander & Iwaniec 2002](https://doi.org/10.1007/s002220200223), *The subconvexity problem for Artin L -functions*


### Modular Curves, Rational Tate Endomorphism Actions, and Elliptic Curve Isogenies

`PaperLib.NumberTheory.ModularMaassL.ModularEllipticCurves` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularMaassL/ModularEllipticCurves.lean) · 46 public theorems · 23 definitions · 1,256 lines

Connects algebraic moduli schemes of elliptic curves with rational $\ell$-adic Tate endomorphism actions, Eichler--Shimura Frobenius compatibility predicates, differential Manin scaling laws, and isogeny arithmetic of elliptic curves over `ℚ` under standard Lean axioms:

1. **Coarse moduli schemes $Y_1(N)_B$, diamond quotients $Y_0(N)_B$, the $j$-line $\mathbb{A}^1_B$, and level-$1$ compactification $\mathbb{P}^1_K$**.
2. **Rational $\ell$-adic Tate endomorphism action and Eichler--Shimura Frobenius compatibility**: covariant `ℚ`-algebra action `AbelianVariety.ratEndTateAlgHom`, elliptic rational endomorphism field `ℚ`, product non-simplicity, and the local Eichler--Shimura Frobenius compatibility predicate `IsShimuraFrobeniusCompatible`.
3. **Isogeny equivalences, Manin differential constants, strong multiplicity one, and good reduction**: affine/abelian-variety isogeny equivalence, pullback differential constants and Manin scaling, quadratic-twist non-isogeny at `j = 1728`, strong-multiplicity-one newform identification, and a non-degenerate good-reduction witness outside `2` over `ℚ`.

**Public declarations** (extracted from source; the module docstring lists none)

`yOneClassifyingFamily`, `yOneClassifyingFamily_def`, `yOneClassifyingFamily_toSchemeHom`, `isCoarseModuli_yOne`, `yOne_affine_smooth_coarseModuli`, `YOneCoordRing`, `YOneCoordRing.ext`, `yOneCoordEquiv`, `yOneCoordRingEquiv`, `yOneCoordRingEquiv_apply`, `yOneCoordRingEquiv_symm_val`, `coarseY0`, `coarseY0_def`, `yOneToCoarseY0`, `yOneToCoarseY0_def`, `yOneDiamond_comp_yOneToCoarseY0`, `surjective_yOneToCoarseY0`, `epi_yOneToCoarseY0`, `isFinite_yOneToCoarseY0`, `existsUnique_desc_coarseY0`, `coarseY0StructureMap`, `yOneToCoarseY0_coarseY0StructureMap`, `yOneToCoarseY0_comp_eq_iff`, `coarseY0Degeneracy`, `yOneToCoarseY0_coarseY0Degeneracy`, `not_isRigid_gammaZero_spec_rat`, `coarseY1`, `coarseY1_def`, `jLineClassifyingFamily`, `jLineClassifyingFamily_toSchemeHom`, `surjective_toHom_jLineClassifyingFamily`, `bijective_toHom_jLineClassifyingFamily`, `levelOneCompactified_properties`, `ratEndTateAlgHom`, `ratEndTateAlgHom_tmul`, `ratEndTateAlgHom_toRatEnd`, `hasFullEndomorphismField_toAbelianVariety_rat`, `not_isSimple_prod_elliptic_rat`, `localTateEndAction`, `localGaloisTateAction` …

**Literature-linked results**

- *theorem, exact match* — Proves affine smoothness of coarse Y_1(N) for N ≥ 4, bijectivity of j-line geometric points, multiplicativity of Manin scalars under isogeny composition, and L-function/newform invariance across Q-isogenies. (46 declarations; Breuil, Conrad, Diamond & Taylor 2001; Tate 1966; Wiles 1995)

**Sources**: [Katz & Mazur 1985](https://doi.org/10.1515/9781400881710), *Arithmetic moduli of elliptic curves*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; [Silverman 1986](https://doi.org/10.1007/978-1-4757-1920-8), *The Arithmetic of Elliptic Curves*; [Breuil, Conrad, Diamond & Taylor 2001](https://doi.org/10.1090/s0894-0347-01-00370-8), *On the modularity of elliptic curves over Q: Wild 3-adic exercises*; [Tate 1966](https://doi.org/10.1007/bf01404549), *Endomorphisms of abelian varieties over finite fields*; [Wiles 1995](https://doi.org/10.2307/2118559), *Modular Elliptic Curves and Fermat's Last Theorem*; [Ribet 1990](https://doi.org/10.1007/bf01231195), *On modular representations of Gal(Q-bar/Q) arising from modular forms*


### Holomorphic Jacobi Forms and Fourier–Jacobi Restriction

`PaperLib.NumberTheory.ModularMaassL.SiegelJacobiHilbertBianchi.Jacobi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularMaassL/SiegelJacobiHilbertBianchi/Jacobi.lean) · 49 public theorems · 13 definitions · 1,115 lines

Develops the reusable theory of holomorphic Jacobi forms `J_{k, m}(Γ)` under standard Lean axioms:

1. **Modular and Heisenberg slash actions (`jacobiSlash`, `heisenbergSlash`)**: Eichler–Zagier weight-`k`, index-`m` slash action of `SL(2, ℝ)` / `SL(2, ℤ)` and Heisenberg translation action of `ℝ × ℝ`, with the Heisenberg composition law (`heisenbergSlash_add`, exact cocycle factor `e^{4πi m μ₁ ν₂}` which equals `1` for integral shifts `μ₁, ν₁, μ₂, ν₂ ∈ ℤ`) and the semidirect Jacobi group intertwining identity (`jacobiSlash_heisenbergSlash_cocycle`, `jacobiSlash_heisenbergSlash_int`).
2. **Jacobi and Jacobi cusp forms (`JacobiForm`, `JacobiCuspForm`)**: biholomorphicity `IsJacobiHolomorphic`, cusp Fourier expansions `HasJacobiFourierExpansion` supported on `4 m n - h r² ≥ 0` (and `> 0` for cusp forms), `AddCommGroup` and `Module ℂ` structures via common cusp widths, index-zero cusp vanishing (`jacobiCuspForm_zero_eq_zero`), Liouville's reduction and `ℂ`-linear equivalence at index `m = 0` (`jacobiForm_zero_indep_z`, `jacobiFormZeroToModularForm`, `jacobiFormZeroEquivModularForm`), and the Ramanujan `Δ` witness `jacobiDeltaZero`.
3. **Klingen embedding (`klingenEmbed`)**: Klingen parabolic embedding `SL(2, R) →* Sp_4(R)`.

**Main declarations**

- `JacobiModular.jacobiSlash`, `JacobiModular.jacobiSlashInt`, `JacobiModular.heisenbergSlash`, `JacobiModular.heisenbergSlash_add_cocycle`, `JacobiModular.heisenbergSlash_add`, `JacobiModular.jacobiSlash_heisenbergSlash_cocycle`, `JacobiModular.jacobiSlash_heisenbergSlash_int`
- `JacobiModular.IsJacobiHolomorphic`, `JacobiModular.HasJacobiFourierExpansion`, `JacobiModular.JacobiForm`, `JacobiModular.JacobiCuspForm`, `JacobiModular.jacobiConst`
- `JacobiModular.jacobiCuspForm_zero_eq_zero`, `JacobiModular.jacobiForm_zero_indep_z`, `JacobiModular.jacobiFormZeroToModularForm`, `JacobiModular.jacobiFormZeroEquivModularForm`, `JacobiModular.jacobiDeltaZero`, `JacobiModular.klingenEmbed`

**Literature-linked results**

- *theorem, exact match* — Proves Heisenberg cocycle identities, semidirect Jacobi slash compatibility, isomorphism J_{k,0}(Γ) ≅ M_k(Γ), and injectivity of the Klingen symplectic embedding. (49 declarations; Kohnen 1980; Maass 1979)

**Sources**: [Eichler & Zagier 1985](https://doi.org/10.1007/978-1-4684-9162-3), *The Theory of Jacobi Forms*; [Bruinier, van der Geer, Harder & Zagier 2008](https://doi.org/10.1007/978-3-540-74119-0), *The 1-2-3 of Modular Forms*; [Freitag 1983](https://doi.org/10.1007/978-3-642-68649-8), *Siegelsche Modulfunktionen*; [Kohnen 1980](https://doi.org/10.1007/bf01420529), *Modular forms of half-integral weight on Gamma_0(4)*; [Maass 1979](https://doi.org/10.1007/bf01389857), *Über eine Spezialschar von Modulformen zweiten Grades*


### Siegel Modular Forms, Slash Operators, and Fourier Expansions

`PaperLib.NumberTheory.ModularMaassL.SiegelJacobiHilbertBianchi.Siegel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularMaassL/SiegelJacobiHilbertBianchi/Siegel.lean) · 47 public theorems · 22 definitions · 753 lines

Flags: 1 formalization caveat

Develops the reusable theory of vector-valued and scalar Siegel modular and cusp forms on `Matrix.SiegelUpperHalfSpace I` under standard Lean axioms:

1. **Slash operators (`siegelSlash`, `siegelScalarSlash`)**: vector-valued weight-`ρ` and scalar weight-`k` slash actions with identity, right group-action laws (`siegelSlash_mul`), additivity, scalar homogeneity, and weight-additivity of scalar slash.
2. **Half-integral matrices (`IsHalfIntegral`, `IsHalfIntegralPosSemidef`, `IsHalfIntegralPosDef`)**: closedness under addition and Cauchy–Schwarz off-diagonal vanishing `posSemidef_zero_corner_offDiag_eq_zero` for positive semidefinite matrices with a zero diagonal entry.
3. **Holomorphicity and modular form spaces (`SiegelModularForm`, `SiegelCuspForm`)**: holomorphic extension `siegelExtend`, `IsSiegelHolomorphic`, `IsBoundedOnSiegelStrip`, `HasSiegelFourierExpansion`, `AddCommGroup` and `Module ℂ` instances, pointwise multiplication `ScalarSiegelModularForm.mul`, and Cauchy convolution `hasSiegelFourierExpansion_mul_posDef`.

**Main declarations**

- `SiegelModular.siegelSlash`, `SiegelModular.siegelScalarSlash`, `SiegelModular.siegelSlash_mul`
- `SiegelModular.IsHalfIntegral`, `SiegelModular.IsHalfIntegralPosSemidef`, `SiegelModular.IsHalfIntegralPosDef`, `SiegelModular.posSemidef_zero_corner_offDiag_eq_zero`
- `SiegelModular.IsSiegelHolomorphic`, `SiegelModular.HasSiegelFourierExpansion`, `SiegelModular.SiegelModularForm`, `SiegelModular.SiegelCuspForm`, `SiegelModular.ScalarSiegelModularForm`, `SiegelModular.ScalarSiegelCuspForm`, `SiegelModular.hasSiegelFourierExpansion_mul_posDef`

**Literature-linked results**

- *theorem, exact match* — Proves Siegel slash cocycle identities, openness of ℍ_g inside symmetric complex matrices, module closure of Siegel modular and cusp forms, and Cauchy convolution of positive-definite Fourier expansions. (47 declarations; Andrianov 1974; Maass 1979; Taylor 1991)

**Sources**: [Freitag 1983](https://doi.org/10.1007/978-3-642-68649-8), *Siegelsche Modulfunktionen*; [Bruinier, van der Geer, Harder & Zagier 2008](https://doi.org/10.1007/978-3-540-74119-0), *The 1-2-3 of Modular Forms*; [Eichler & Zagier 1985](https://doi.org/10.1007/978-1-4684-9162-3), *The Theory of Jacobi Forms*; [Andrianov 1974](https://doi.org/10.1070/rm1974v029n03abeh001285), *Euler products corresponding to Siegel modular forms of genus 2*; [Maass 1979](https://doi.org/10.1007/bf01389857), *Über eine Spezialschar von Modulformen zweiten Grades*; [Taylor 1991](https://doi.org/10.1215/s0012-7094-91-06312-x), *Galois representations associated to Siegel modular forms of low weight*


### Siegel $\Phi$-Operator and Genus-`1` Equivalence

`PaperLib.NumberTheory.ModularMaassL.SiegelJacobiHilbertBianchi.SiegelPhi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularMaassL/SiegelJacobiHilbertBianchi/SiegelPhi.lean) · 50 public theorems · 14 definitions · 1,462 lines

Develops the Siegel $\Phi$-operator (`siegelPhi`, `HasSiegelPhiLimit`), its Fourier coefficient evaluation (`hasSiegelPhiLimit_of_hasSiegelFourierExpansion`), block symplectic lift `spLift`, slash equivariance (`siegelPhi_slash_eq`), vanishing on Siegel cusp forms (`siegelPhi_eq_zero_of_cusp`), and the genus-`1` linear equivalences `scalarSiegelFinOneEquivModularForm` and `scalarSiegelCuspFinOneEquivCuspForm` with the Ramanujan $\Delta$ cusp witness `cuspDeltaSiegelFinOne`, proved under standard Lean axioms.

**Main declarations**

- `SiegelModular.diagBlock`, `SiegelModular.siegelPhi`, `SiegelModular.HasSiegelPhiLimit`, `SiegelModular.hasSiegelPhiLimit_of_hasSiegelFourierExpansion`
- `SiegelModular.spLift`, `SiegelModular.siegelPhi_slash_eq`, `SiegelModular.siegelPhi_eq_zero_of_cusp`
- `SiegelModular.spFinOneEquivSL2`, `SiegelModular.siegelFinOneEquivUpperHalfPlane`, `SiegelModular.scalarSiegelFinOneEquivModularForm`, `SiegelModular.scalarSiegelCuspFinOneEquivCuspForm`, `SiegelModular.cuspDeltaSiegelFinOne`

**Literature-linked results**

- *theorem, exact match* — Proves Fourier-series evaluation of Siegel's Φ-operator via degenerate corner blocks, Sp_{2g}-slash equivariance, vanishing of Φ on Siegel cusp forms, and isomorphism of genus-1 Siegel forms with classical modular forms. (50 declarations; Andrianov 1974; Maass 1979)

**Sources**: [Freitag 1983](https://doi.org/10.1007/978-3-642-68649-8), *Siegelsche Modulfunktionen*; [Bruinier, van der Geer, Harder & Zagier 2008](https://doi.org/10.1007/978-3-540-74119-0), *The 1-2-3 of Modular Forms*; [Andrianov 1974](https://doi.org/10.1070/rm1974v029n03abeh001285), *Euler products corresponding to Siegel modular forms of genus 2*; [Maass 1979](https://doi.org/10.1007/bf01389857), *Über eine Spezialschar von Modulformen zweiten Grades*


