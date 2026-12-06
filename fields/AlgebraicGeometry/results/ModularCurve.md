# Modular Curve

Area `PaperLib.AlgebraicGeometry.ModularCurve` of DeepMind's PaperLib: 14 modules, 664 public theorems, 155 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnalyticGenus` | 67 | Analytic Genus Formulas and Prime-Level Classification of Modular Curves |
| `AtkinLehner` | 33 | Fricke and Atkin–Lehner Biholomorphic Involutions on Modular Curves |
| `CoarseModuli` | 72 | Classifying Families, Universal Coarse Moduli Schemes, and Rigidifier Quotients |
| `CongruenceIndex` | 88 | Subgroup Indices and Analytic Covering Degrees of Congruence Towers |
| `CuspWidth` | 37 | Cusp Translation Widths of `Γ₁(N)`, Level-3 `X₁(3)` Geometry, and Degree-1 Biholomorphisms |
| `CuspidalClassNumber` | 18 | Takagi–Yu Cuspidal Class Number Formula for $X_1(p)$ |
| `CuspidalGroup` | 27 | Cuspidal Groups of Modular Curves, Takagi Formula, and Level-3 and Level-5 Triviality |
| `DiamondDegeneracy/Degeneracy` | 39 | Level-Degeneracy Tower and Fine-Moduli `Y₁(N)` Tower |
| `DiamondDegeneracy/Diamond` | 36 | Diamond Automorphisms, Torsion-Scaling Embeddings, and `[Γ₀(1)]` Triviality |
| `MazurKenku` | 42 | Genus Evaluations and Explicit Rational Cyclic Isogenies at Mazur–Kenku Levels |
| `ProfiniteGL2` | 130 | Profinite $\mathrm{GL}_2(\widehat{\mathbb{Z}})$, Congruence Subgroups, and Agreeable Closures |
| `RationalIsogeny/Basic` | 22 | Endomorphism Degree Squares and Cyclic `N`-Isogeny Criteria |
| `RationalIsogeny/Explicit` | 46 | Explicit Short-Model Isogenies, `List ℤ` Polynomial Bridge, Vélu Degree-2/3, and Twists |
| `RationalIsogeny/Moduli` | 7 | Moduli of Rational Cyclic `N`-Isogenies and `Y₀(N)(ℚ)` |

### Analytic Genus Formulas and Prime-Level Classification of Modular Curves

`PaperLib.AlgebraicGeometry.ModularCurve.AnalyticGenus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ModularCurve/AnalyticGenus.lean) · 67 public theorems · 10 definitions · 991 lines

This module develops the topological and complex-analytic invariant theory of compactified modular curves $X(H) := (H.\mathrm{map}\;\mathrm{sl2zToPSL2R}).\mathrm{CompactifiedQuotient}$ for finite-index subgroups $H \le \mathrm{SL}_2(\mathbb{Z})$: finite-CW foundations via Morse theory, $\chi(X(H)) = 2 - b_1(X(H))$, Belyi monodromy parity and evenness of $b_1(X(H))$, the $12(g(X(H)) - 1)$ genus identity, Riemann–Hurwitz genus monotonicity, closed genus formulas for $X_0(N)$, $X_1(N)$, and $X(N)$, and sharp prime-level genus-$0$ and genus-$1$ classifications.

**Main declarations**

- `Subgroup.orderTwoEllipticCount`, `Subgroup.orderThreeEllipticCount`, `Subgroup.cuspCount`, `Subgroup.modularCurveBettiOne`, `Subgroup.modularCurveGenus`, `CongruenceSubgroup.gamma0Genus`, `CongruenceSubgroup.gamma1Genus`, `CongruenceSubgroup.gammaGenus`: analytic invariants and genera.
- `Subgroup.finsum_mem_ellipticOrbits_map_sl2zToPSL2R`, `Subgroup.finiteCWType_compactifiedQuotient_map_sl2zToPSL2R`, `TauCeti.ModularGroup.finiteCWType_freeLocusQuotient`, `Subgroup.even_eulerChar_compactifiedQuotient`, `Subgroup.even_modularCurveBettiOne`, `Subgroup.twelve_mul_modularCurveGenus_sub_one`, `Subgroup.modularCurveGenus_mono`: finite-CW foundations, parity/evenness, the $12(g - 1)$ genus identity, and genus monotonicity.
- `CongruenceSubgroup.twelve_mul_gamma0Genus_sub_one`, `CongruenceSubgroup.twentyFour_mul_gamma1Genus_sub_one`, `CongruenceSubgroup.twentyFour_mul_gamma1Genus_prime`, `CongruenceSubgroup.two_mul_cuspCount_Gamma`, `CongruenceSubgroup.twentyFour_mul_gammaGenus_sub_one`, `CongruenceSubgroup.gamma0Genus_prime_eq_ite`, `CongruenceSubgroup.gamma0Genus_prime_eq_zero_iff`, `CongruenceSubgroup.gamma0Genus_prime_eq_one_iff`: closed congruence genus formulas and prime genus-$0$/$1$ criteria.

**Literature-linked results**

- *theorem, close match* — Proves Euler-characteristic and Riemann-Hurwitz genus formulas for modular curves together with explicit elliptic-point, cusp, and genus evaluations for Gamma_0(N), Gamma_1(N), and Gamma(N) at low and prime levels. (67 declarations; Diamond & Shurman 2005)

**Sources**: [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*


### Fricke and Atkin–Lehner Biholomorphic Involutions on Modular Curves

`PaperLib.AlgebraicGeometry.ModularCurve.AtkinLehner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ModularCurve/AtkinLehner.lean) · 33 public theorems · 6 definitions · 522 lines

This module constructs and establishes the algebraic and geometric properties of the Fricke and Atkin–Lehner biholomorphic involutions on the compactified congruence modular curves $X_0(N) := ((\Gamma_0(N)).\mathrm{map}\;\mathrm{sl2zToPSL2R}).\mathrm{CompactifiedQuotient}$ and $X_1(N) := ((\Gamma_1(N)).\mathrm{map}\;\mathrm{sl2zToPSL2R}).\mathrm{CompactifiedQuotient}$.

**Main declarations**

- `ModularCurve.AtkinLehner.frickePSL2R`, `ModularCurve.AtkinLehner.frickeBiholomorphGamma0`, and `ModularCurve.AtkinLehner.frickeBiholomorphGamma1`: projective Fricke involution $w_N \in \mathrm{PSL}_2(\mathbb{R})$ and the induced involutive biholomorphisms $W_N^{(0)} : X_0(N) \xrightarrow{\sim} X_0(N)$ and $W_N^{(1)} : X_1(N) \xrightarrow{\sim} X_1(N)$, together with covering compatibility `ModularCurve.AtkinLehner.compactifiedQuotientMap_frickeBiholomorphGamma1`, cusp exchange `ModularCurve.AtkinLehner.frickeBiholomorphGamma0_cusp_infty`, and non-triviality `ModularCurve.AtkinLehner.frickeBiholomorphGamma0_ne_refl` for $N \ge 2$.
- `ModularCurve.AtkinLehner.atkinLehnerPSL2R`, `ModularCurve.AtkinLehner.atkinLehnerBiholomorphOfMatrix`, and `ModularCurve.AtkinLehner.atkinLehnerBiholomorphGamma0`: projective Atkin–Lehner elements $w_Q \in \mathrm{PSL}_2(\mathbb{R})$, matrix-choice-independent biholomorphisms $W_Q^{(0)} : X_0(N) \xrightarrow{\sim} X_0(N)$ for exact divisors $Q \parallel N$, involutivity, specializations at $Q = 1$ and $Q = N$, and coprime multiplicativity `ModularCurve.AtkinLehner.atkinLehnerBiholomorphGamma0_trans_of_coprime` and `ModularCurve.AtkinLehner.atkinLehnerBiholomorphGamma0_comp_of_coprime`.

**Literature-linked results**

- *theorem, close match* — Proves normalizer conjugation of Gamma_0(N) and Gamma_1(N), involutivity of Fricke and Atkin-Lehner automorphisms, cusp exchange on X_0(N), and Hall-divisor composition W_Q o W_{Q'} = W_{QQ'} for coprime exact divisors. (33 declarations; Atkin & Lehner 1970)

**Sources**: [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; [Atkin & Lehner 1970](https://doi.org/10.1007/bf01359701), *Hecke operators on Gamma_0(m)*


### Classifying Families, Universal Coarse Moduli Schemes, and Rigidifier Quotients

`PaperLib.AlgebraicGeometry.ModularCurve.CoarseModuli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ModularCurve/CoarseModuli.lean) · 72 public theorems · 30 definitions · 1,064 lines

For a moduli problem `P : ModuliProblem B` over `EllObj B`, this module formulates the categorical and coarse moduli universal properties in `Scheme / B`, proves that Katz and Mazur's rigidifier quotient `M(P, Q) / M(P, Q, Q)` is a coarse moduli scheme canonically independent of `Q` (and isomorphic to `U.base` when `P` is represented by `U`), and constructs the coarse moduli schemes `Y(N)_{B, M}` of `[Γ(N)]`-level structures (`3 ≤ N`) over an affine base `B` via `[Γ₁(M)]_naive`.

**Main declarations**

- `IsBaseIso`, `moduliClassSetoid`, `ModuliClass`, `ModuliClass.mk`, `ModuliClass.map`, `ModuliClass.toHom`: `S`-isomorphism relation, quotient, functoriality, and descent.
- `ClassifyingFamily`, `IsCategoricalModuli`, `IsCoarseModuli`: classifying families and categorical/coarse moduli universal properties, with `IsCategoricalModuli.desc` and `IsCategoricalModuli.isoOfIsCategoricalModuli`.
- `RelRepData.doubleQuotientClassifyingFamily`, `RelRepData.doubleQuotientDesc`, `RelRepData.isCategoricalModuli_doubleQuotient`, `RelRepData.doubleQuotientIso`, `RelRepData.bijective_moduliClass_toDoubleQuotient`, `RelRepData.isCoarseModuli_doubleQuotient`: universal coarse moduli theorem and rigidifier independence for `M(P, Q) / M(P, Q, Q)`.
- `representableClassifyingFamily`, `isCategoricalModuli_representable`, `moduliClassEquivOfRepresentableBy`, `isCoarseModuli_representable`, `RelRepData.representableIsoDoubleQuotient`: fine representable specialization and comparison.
- `coarseY`, `coarseYStructureMap`, `coarseYClassifyingFamily`, `isCoarseModuli_coarseY`, `coarseYIso`: coarse moduli schemes `Y(N)_{B, M}` (`3 ≤ N`, `4 ≤ M`) and canonical comparison.
- `isCoarseModuli_gammaOne_spec_rat_four`, `isCoarseModuli_coarseY_spec_rat_three_four`, `not_isRigid_tensorUnit_spec_rat`, `not_isCoarseModuli_structureMapFamily_tensorUnit`: witnesses.

**Literature-linked results**

- *theorem, close match* — Proves uniqueness of categorical and coarse moduli spaces, coarse moduli via finite locally free group-quotient descent of representable auxiliary level structures, and non-rigidity of [-1] on the bare elliptic moduli stack. (72 declarations; Katz & Mazur 1985)

**Sources**: [Katz & Mazur 1985](https://doi.org/10.1515/9781400881710), *Arithmetic Moduli of Elliptic Curves*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*


### Subgroup Indices and Analytic Covering Degrees of Congruence Towers

`PaperLib.AlgebraicGeometry.ModularCurve.CongruenceIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ModularCurve/CongruenceIndex.lean) · 88 public theorems · 5 definitions · 952 lines

Flags: 1 formalization caveat

This module formalizes the Dedekind $\psi$-function `Nat.dedekindPsi`, the subnormal quotient isomorphisms and closed index formulas along the congruence subgroup tower $\Gamma(N) \trianglelefteq \Gamma_1(N) \trianglelefteq \Gamma_0(N) \le \mathrm{SL}_2(\mathbb{Z})$, the orders of $\mathrm{SL}_2(\mathbb{Z} / N\mathbb{Z})$ and $\mathrm{GL}_2(\mathbb{Z} / N\mathbb{Z})$, the projective (`Subgroup.withCenter`) indices in $\mathrm{PSL}_2(\mathbb{Z})$, and the analytic covering degrees across vertical and horizontal towers of compactified modular curves $X(N) \to X_1(N) \to X_0(N) \to X(1)$.

**Main declarations**

- `Nat.dedekindPsi`: Dedekind's $\psi$-function $\psi(N) := [\mathrm{SL}_2(\mathbb{Z}) : \Gamma_0(N)]$, together with `Nat.dedekindPsi_prime`, `Nat.dedekindPsi_prime_pow`, `Nat.dedekindPsi_mul_of_coprime`, `Nat.dedekindPsi_eq_prod_factorization`, `Nat.dedekindPsi_mul_prod_primeFactors`, `Nat.le_dedekindPsi`, and `Nat.dvd_dedekindPsi_of_dvd`.
- `CongruenceSubgroup.quotientGammaMulEquiv`, `CongruenceSubgroup.gamma0QuotientGamma1MulEquiv`, `CongruenceSubgroup.gamma1UpperRightHom`, and `CongruenceSubgroup.gamma1QuotientGammaMulEquiv`: explicit multiplicative group isomorphisms $\mathrm{SL}_2(\mathbb{Z}) / \Gamma(N) \simeq \mathrm{SL}_2(\mathbb{Z} / N\mathbb{Z})$, $\Gamma_0(N) / \Gamma_1(N) \simeq (\mathbb{Z} / N\mathbb{Z})^\times$, and $\Gamma_1(N) / \Gamma(N) \simeq \mathrm{Multiplicative}(\mathbb{Z} / N\mathbb{Z})$.
- `CongruenceSubgroup.Gamma1_relIndex_Gamma0`, `CongruenceSubgroup.Gamma_relIndex_Gamma1`, `CongruenceSubgroup.Gamma_relIndex_Gamma0`, `CongruenceSubgroup.Gamma1_index_congruence_index`, and `CongruenceSubgroup.Gamma_index`: exact relative and full subgroup index formulas in terms of $N$, `Nat.totient`, and `Nat.dedekindPsi`, plus prime-power and coprime-multiplicativity laws.
- `CongruenceSubgroup.natCard_specialLinearGroup_fin_two_zmod`, `CongruenceSubgroup.natCard_specialLinearGroup_fin_two_zmod_mul_prod_primeFactors_sq`, and `CongruenceSubgroup.natCard_generalLinearGroup_fin_two_zmod`: exact cardinalities of $\mathrm{SL}_2(\mathbb{Z} / N\mathbb{Z})$ and $\mathrm{GL}_2(\mathbb{Z} / N\mathbb{Z})$.
- `CongruenceSubgroup.neg_one_mem_Gamma_iff_congruence_index`, `CongruenceSubgroup.Gamma0_withCenter_index`, `CongruenceSubgroup.Gamma1_withCenter_index`, and `CongruenceSubgroup.Gamma_withCenter_index`: center membership criteria and projective (`withCenter`) indices in $\mathrm{SL}_2(\mathbb{Z})$.
- `Subgroup.degree_compactifiedQuotientMap_mul_withCenter_index`, `CongruenceSubgroup.degree_compactifiedQuotientMap_Gamma1_to_Gamma0`, `CongruenceSubgroup.degree_compactifiedQuotientMap_Gamma_to_Gamma1`, `CongruenceSubgroup.degree_compactifiedQuotientMap_Gamma_to_Gamma0`, `CongruenceSubgroup.degree_compactifiedQuotientMap_Gamma`, `CongruenceSubgroup.degree_compactifiedQuotientMap_Gamma0_of_dvd`, `CongruenceSubgroup.degree_compactifiedQuotientMap_Gamma1_of_dvd`, and `CongruenceSubgroup.degree_compactifiedQuotientMap_Gamma_of_dvd`: analytic covering degrees across vertical and horizontal modular curve towers.

**Literature-linked results**

- *theorem, close match* — Proves multiplicativity and prime-power formulas for Dedekind psi, subgroup and projective indices of Gamma_0(N), Gamma_1(N), and Gamma(N), cardinalities of SL_2(Z/NZ) and GL_2(Z/NZ), and covering degrees between compactified modular curves. (88 declarations; Diamond & Shurman 2005)

**Sources**: [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*


### Cusp Translation Widths of `Γ₁(N)`, Level-3 `X₁(3)` Geometry, and Degree-1 Biholomorphisms

`PaperLib.AlgebraicGeometry.ModularCurve.CuspWidth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ModularCurve/CuspWidth.lean) · 37 public theorems · 6 definitions · 889 lines

This module develops cusp translation widths for the congruence subgroups $\Gamma_1(N)$ across all levels, the complete arithmetic and complex-analytic geometry of the genus-$0$ modular curve $X_1(3) := ((\Gamma_1(3)).\mathrm{map}\;\mathrm{sl2zToPSL2R}).\mathrm{CompactifiedQuotient}$, and a Riemann–Hurwitz degree-$1$ biholomorphism criterion specializing to $\widehat{\mathbb{C}} \simeq X_1(3)$.

**Main declarations**

- `TauCeti.conj_T_zpow_mem_Gamma1_iff`, `TauCeti.conj_T_zpow_mem_Gamma1_iff_width_dvd`, `TauCeti.ModularForm.cuspTranslationOrbitWidth_Gamma1`: exact translation-membership criteria and cusp translation orbit widths $N / \gcd(N, \lvert c \rvert)$ for $\Gamma_1(N)$.
- `CongruenceSubgroup.Gamma1_three_withCenter`, `CongruenceSubgroup.Gamma1_three_map_sl2zToPSL2R`, `CongruenceSubgroup.Gamma1_three_index`, `CongruenceSubgroup.Gamma1_three_withCenter_index`, `CongruenceSubgroup.orderTwoEllipticCount_Gamma1_three`, `CongruenceSubgroup.orderThreeEllipticCount_Gamma1_three`, `CongruenceSubgroup.cuspCount_Gamma1_three`, `CongruenceSubgroup.modularCurveGenus_Gamma1_three`, `CongruenceSubgroup.eulerChar_compactifiedQuotient_Gamma1_three`: exact level-3 invariants of $\Gamma_1(3)$ and $X_1(3)$.
- `CongruenceSubgroup.cuspInftyGamma1Three`, `CongruenceSubgroup.cuspZeroGamma1Three`, `CongruenceSubgroup.cuspInftyGamma1Three_ne_cuspZeroGamma1Three`, `CongruenceSubgroup.range_ofCusp_Gamma1_three`, `CongruenceSubgroup.localMultiplicity_compactifiedQuotientMap_cuspInftyGamma1Three`, `CongruenceSubgroup.localMultiplicity_compactifiedQuotientMap_cuspZeroGamma1Three`: the two cusps of $X_1(3)$ (widths $1$ and $3$) and their exhaustion of `range ofCusp`.
- `CongruenceSubgroup.ellipticPointThreeZ`, `CongruenceSubgroup.ellipticPointThreeMatrix`, `CongruenceSubgroup.ellipticPointThreeZ_eq_smul_ρ`, `CongruenceSubgroup.ellipticPointThreeGamma1Three`, `CongruenceSubgroup.card_stabilizer_Gamma1_three_ellipticPointThreeZ`, `CongruenceSubgroup.localMultiplicity_ofQuotient_comp_quotientMk_ellipticPointThreeZ`, `CongruenceSubgroup.elliptic_eq_ellipticPointThreeGamma1Three_of_one_lt_card_stabilizer`: the unique order-$3$ elliptic point of $X_1(3)$.
- `TauCeti.RiemannSurface.FiniteHolomorphicMap.localMultiplicity_eq_one_of_eulerChar_pair`, `CongruenceSubgroup.degree_eq_one_of_onePoint_to_Gamma1_three`, `CongruenceSubgroup.onePointBiholomorphGamma1Three`: Riemann–Hurwitz degree-$1$ criterion and specialization yielding $\widehat{\mathbb{C}} \simeq X_1(3)$.

**Literature-linked results**

- *theorem, close match* — Computes cusp translation widths for Gamma_1(N) and establishes the complete cusp, elliptic-point, ramification, genus-zero, and one-point uniformization structure of X_1(3). (37 declarations; Diamond & Shurman 2005)

**Sources**: [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*


### Takagi–Yu Cuspidal Class Number Formula for $X_1(p)$

`PaperLib.AlgebraicGeometry.ModularCurve.CuspidalClassNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ModularCurve/CuspidalClassNumber.lean) · 18 public theorems · 0 definitions · 266 lines

For every prime $p \ge 5$, Takagi (1992) and Yu (1980) proved that the order of the cuspidal group $\mathcal{C}(\Gamma_1(p))$ of the compactified modular curve $X_1(p)$ equals \[ h_1(p) = \Bigl( p \prod_{\substack{\chi \bmod p \\ \chi \ne 1,\, \chi(-1) = 1}} \frac{1}{4} B_{2,\chi} \Bigr)^2, \] formalized in `PaperLib.AlgebraicGeometry.ModularCurve.CuspidalGroup` as `CongruenceSubgroup.takagiCuspidalFormula p`.

**Main declarations**

- `CongruenceSubgroup.takagi_cuspidalClassNumber_Gamma1_prime`: unconditional theorem stating `(Nat.card (cuspidalGroup (Gamma1 p)) : ℂ) = takagiCuspidalFormula p` for every prime `p ≥ 5`.
- `CongruenceSubgroup.natCard_cuspidalGroup_Gamma1_prime_ne_zero`, `CongruenceSubgroup.natCard_cuspidalGroup_Gamma1_prime_pos`, `CongruenceSubgroup.finite_cuspidalGroup_Gamma1_prime`, `CongruenceSubgroup.natCard_cuspidalGroup_Gamma1_prime_eq`, `CongruenceSubgroup.natCard_cuspidalGroup_Gamma1_prime_eq_normSq`, `CongruenceSubgroup.natCard_cuspidalGroup_Gamma1_prime_eq_re`, `CongruenceSubgroup.finite_range_cuspidalGroupToPicZero_Gamma1_prime`, `CongruenceSubgroup.natCard_range_cuspidalGroupToPicZero_Gamma1_prime`, `CongruenceSubgroup.principalCuspidalDivisors_Gamma1_eq_range_of_det`, `CongruenceSubgroup.exists_pos_mul_takagiCuspidalFormula_eq_natAbs_det`: corollaries of the Takagi–Yu formula proved under standard Lean axioms.
- `CongruenceSubgroup.takagi_cuspidalClassNumber_Gamma1_five`, `CongruenceSubgroup.takagi_cuspidalClassNumber_Gamma1_five_pos`, `CongruenceSubgroup.finite_cuspidalGroup_Gamma1_five`, `CongruenceSubgroup.principalCuspidalDivisors_Gamma1_five_eq_top`: direct level-`5` base cases proved under standard Lean axioms.
- `CongruenceSubgroup.not_takagi_cuspidalClassNumber_Gamma1_three`, `CongruenceSubgroup.not_forall_prime_takagi_cuspidalClassNumber`, `CongruenceSubgroup.takagiCuspidalFormula_two`: level-`3` sharpness witnesses for `5 ≤ p` and exact level-`2` evaluation proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Proves Takagi's cuspidal class number formula for X_1(p) of prime level p >= 5, finiteness and exact order of the cuspidal subgroup in Pic^0(X_1(p)), triviality at p = 5, and sharpness at p = 3. (18 declarations; Takagi 1992)
- *theorem, close match* — Establishes the generalized Bernoulli determinant formula for the prime-level cuspidal class number of X_1(p). (3 declarations; Yu 1980)

**Sources**: [Kubert & Lang 1981](https://doi.org/10.1007/978-1-4757-1741-9), *Modular Units*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; [Takagi 1992](https://doi.org/10.1016/0021-8693(92)90119-7), *Cuspidal class number formula for the modular curves X1(p)*; [Yu 1980](https://doi.org/10.1007/bf01420083), *A cuspidal class number formula for the modular curvesX 1(N)*


### Cuspidal Groups of Modular Curves, Takagi Formula, and Level-3 and Level-5 Triviality

`PaperLib.AlgebraicGeometry.ModularCurve.CuspidalGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ModularCurve/CuspidalGroup.lean) · 27 public theorems · 14 definitions · 1,411 lines

For a finite-index subgroup $H \le \mathrm{SL}_2(\mathbb{Z})$ with compactified modular curve $X(H) := (H.\mathrm{map}\;\mathrm{sl2zToPSL2R}).\mathrm{CompactifiedQuotient}$, the cuspidal group $\mathcal{C}(H)$ is the quotient of the group of degree-zero cuspidal divisors by the subgroup of principal divisors of modular units. It injects into the degree-zero Picard group $\mathrm{Pic}^0(X(H))$, and any finite family of modular units indexed by all but one cusp determines a lattice index bound via the absolute value of the cusp-order determinant.

**Main declarations**

- `CongruenceSubgroup.principalCuspidalDivisors`, `CongruenceSubgroup.cuspidalGroup`, `CongruenceSubgroup.cuspidalGroupToPicZero`, `CongruenceSubgroup.cuspidalGroupToPicZero_injective`: the cuspidal group $\mathcal{C}(H)$ and its injective homomorphism into $\mathrm{Pic}^0(X(H))$.
- `CongruenceSubgroup.cuspDatum_width_Gamma1_eq`: exact cusp width and cusp orbit for $\Gamma_1(N)$ ($N = 3$ or $N \ge 5$).
- `CongruenceSubgroup.cuspidalDivisorsEquivFun`, `CongruenceSubgroup.cuspidalDivisorsBasis`, `CongruenceSubgroup.cuspidalDivisorsMap`, `CongruenceSubgroup.cuspidalDivisorsMap_injective_of_det_ne_zero`, `CongruenceSubgroup.index_range_cuspidalDivisorsMap_eq_natAbs_det`, `CongruenceSubgroup.finite_cuspidalGroup_of_det_ne_zero`, `CongruenceSubgroup.natCard_cuspidalGroup_dvd_natAbs_det`, `CongruenceSubgroup.subsingleton_cuspidalGroup_of_natAbs_det_eq_one`, `CongruenceSubgroup.range_cuspidalDivisorsMap_eq_of_natAbs_det_eq_natCard`: canonical $\mathbb{Z}$-basis of cuspidal divisors and lattice-index determinant bounds.
- `DirichletCharacter.generalizedBernoulli_two_ne_zero`, `DirichletCharacter.generalizedBernoulli_two_ne_zero_of_prime`: nonvanishing of $B_{2, \chi}$.
- `CongruenceSubgroup.takagiCuspidalFormula`, `CongruenceSubgroup.takagiCuspidalFormula_ne_zero_of_prime`, `CongruenceSubgroup.takagiCuspidalFormula_three`, `CongruenceSubgroup.takagiCuspidalFormula_five`: the Takagi cuspidal-order formula for $\Gamma_1(p)$.
- `CongruenceSubgroup.cuspidalGroup_Gamma1_three_trivial`, `CongruenceSubgroup.cuspidalGroup_Gamma1_five_trivial`: unconditional triviality of $\mathcal{C}(\Gamma_1(3))$ and $\mathcal{C}(\Gamma_1(5))$ via explicit Siegel products.

**Literature-linked results**

- *theorem, close match* — Proves injectivity of the cuspidal-group map into Pic^0, determinant bounds on cuspidal group orders from full-rank principal cuspidal sublattices, and nonvanishing of quadratic generalized Bernoulli numbers B_{2, chi}. (21 declarations; Kubert & Lang 1981)
- *theorem, close match* — Proves nonvanishing of Takagi's cuspidal formula for odd primes and computes explicit values and triviality of the cuspidal group for X_1(3) and X_1(5). (6 declarations; Takagi 1992)

**Sources**: [Kubert & Lang 1981](https://doi.org/10.1007/978-1-4757-1741-9), *Modular Units*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; [Takagi 1992](https://doi.org/10.1016/0021-8693(92)90119-7), *Cuspidal class number formula for the modular curves X1(p)*


### Level-Degeneracy Tower and Fine-Moduli `Y₁(N)` Tower

`PaperLib.AlgebraicGeometry.ModularCurve.DiamondDegeneracy.Degeneracy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ModularCurve/DiamondDegeneracy/Degeneracy.lean) · 39 public theorems · 9 definitions · 713 lines

Across divisible positive levels `M ∣ N` (`d = N / M`), precomposition with the torsion-scaling embedding `ι_{M, N} : ℤ/Mℤ ↪ ℤ/Nℤ` (`ZMod.scaleAddMonoidHom`) induces functorial naive level-degeneracy morphisms `[Γ₁(N)]_naive ⟶ [Γ₁(M)]_naive` and `[Γ(N)]_naive ⟶ [Γ(M)]_naive` (`P ↦ dP`, `(P, Q) ↦ (dP, dQ)`) over arbitrary bases `B`. Where `N` is invertible on `B` (so `M` is also invertible on `B`), naive-Drinfeld transport yields `[Γ(N)] ⟶ [Γ₁(N)]` (`ModuliProblem.gammaToGammaOne`) and the Drinfeld degeneracy tower `[Γ₁(N)] ⟶ [Γ₁(M)]` and `[Γ(N)] ⟶ [Γ(M)]`. For `4 ≤ M` and `M ∣ N` over arbitrary `B`, Yoneda transport across `Y₁(N)_B` (`EllObj.yOne`) produces cartesian degeneracy arrows `Y₁(N)_B ⟶ Y₁(M)_B` (`EllObj.yOneDegeneracy`) pulling `yOnePoint` back to `(N / M) • yOnePoint`, together with the right diamond action on `Y₁(N)_B` (`EllObj.yOneDiamondAction`).

**Main declarations**

- `AlgebraicGeometry.ModuliProblem.gammaOneNaiveDegeneracy`, `AlgebraicGeometry.ModuliProblem.gammaNaiveDegeneracy`, `AlgebraicGeometry.ModuliProblem.gammaToGammaOne`, `AlgebraicGeometry.ModuliProblem.gammaOneDegeneracy`, and `AlgebraicGeometry.ModuliProblem.gammaDegeneracy`: naive and Drinfeld degeneracy towers.
- `AlgebraicGeometry.EllObj.yOneDegeneracy` and `AlgebraicGeometry.EllObj.yOneDiamondAction`: fine-moduli degeneracy arrows and diamond automorphisms on `Y₁(N)_B` (`N ≥ 4`).
- `AlgebraicGeometry.curve37a1AlgClosureObj`, `AlgebraicGeometry.exists_nontrivial_gammaOneDiamondAction_five`, and `AlgebraicGeometry.nontrivial_yOneDiamondAction_and_degeneracy`: non-vacuity and non-tautology witnesses over `Spec (AlgebraicClosure ℚ)`.

**Literature-linked results**

- *theorem, close match* — Proves composition laws for degeneracy morphisms, compatibility between Gamma(N) and Gamma_1(N) projections, equivariance with diamond and GL_2(Z/NZ) actions, and nontriviality at level 5. (39 declarations; Katz & Mazur 1985)

**Sources**: [Katz & Mazur 1985](https://doi.org/10.1515/9781400881710), *Arithmetic Moduli of Elliptic Curves*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*


### Diamond Automorphisms, Torsion-Scaling Embeddings, and `[Γ₀(1)]` Triviality

`PaperLib.AlgebraicGeometry.ModularCurve.DiamondDegeneracy.Diamond` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ModularCurve/DiamondDegeneracy/Diamond.lean) · 36 public theorems · 6 definitions · 593 lines

Over the fibered category `Ell/B` of elliptic curves over `B`-schemes, the unit group `(ℤ/Nℤ)ˣ` acts on the right on both naive `[Γ₁(N)]_naive` (`ModuliProblem.gammaOneNaive`) and integral Drinfeld `[Γ₁(N)]` (`ModuliProblem.gammaOne`) structures by scaling `P ↦ u • P`. For any `S`-point `P` killed by `N`, scaling by `u ∈ (ℤ/Nℤ)ˣ` permutes residue classes modulo `N` and preserves the multiples divisor `D_N(u • P) = D_N(P)` (`EllipticCurveGeom.multiplesDivisor_pow_unit`), hence preserves and reflects Drinfeld exact order `N` (`EllipticCurveGeom.isOfExactOrder_pow_unit_iff`) and leaves `[Γ₁(N)] ⟶ [Γ₀(N)]` (`ModuliProblem.gammaOneToGammaZero`) invariant. Over nonempty bases the naive diamond action is free, and where `N` is invertible on `B` the comparison `[Γ₁(N)] ⟶ [Γ₁(N)]_naive` is `(ℤ/Nℤ)ˣ`-equivariant so the integral diamond action is likewise free. At level `1`, every elliptic curve has a unique cyclic subgroup scheme of rank `1` cut out by `E.zero.ker` (`EllipticCurveGeom.isCyclicSubgroup_one_iff`), giving `[Γ₀(1)] ≅ 𝟙_` (`ModuliProblem.gammaZeroOneIso`).

**Main declarations**

- `TauCeti.zmodUnitsMulAutEquiv`: `(ZMod N)ˣ ≃* MulAut (Multiplicative (ZMod N))`.
- `ZMod.scaleAddMonoidHom`: torsion-scaling embedding `ZMod M →+ ZMod N` across `M ∣ N`, with injectivity, functoriality, and unit/`GL₂` equivariance.
- `AlgebraicGeometry.Scheme.natCast_residueField_ne_zero_of_dvd`: descent of invertibility of `N` in residue fields of `B` along `M ∣ N`.
- `TauCeti.AlgebraicGeometry.EllipticCurveGeom.multiplesDivisor_pow_unit`, `TauCeti.AlgebraicGeometry.EllipticCurveGeom.IsOfExactOrder.pow_unit`, and `TauCeti.AlgebraicGeometry.EllipticCurveGeom.isOfExactOrder_pow_unit_iff`: divisor and exact-order invariance under `(ZMod N)ˣ`.
- `TauCeti.AlgebraicGeometry.ModuliProblem.gammaOneNaiveDiamondAction` and `TauCeti.AlgebraicGeometry.ModuliProblem.gammaOneDiamondAction`: right diamond actions on `[Γ₁(N)]_naive` and `[Γ₁(N)]`.
- `TauCeti.AlgebraicGeometry.EllipticCurveGeom.isCyclicSubgroup_one_iff` and `TauCeti.AlgebraicGeometry.ModuliProblem.gammaZeroOneIso`: triviality of `[Γ₀(1)]`.

**Literature-linked results**

- *theorem, close match* — Establishes faithfulness of the (Z/NZ)^x diamond action on points of exact order N, compatibility with upper-triangular GL_2(Z/NZ) matrices, and triviality after forgetting to Gamma_0(N). (36 declarations; Katz & Mazur 1985)

**Sources**: [Katz & Mazur 1985](https://doi.org/10.1515/9781400881710), *Arithmetic Moduli of Elliptic Curves*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*


### Genus Evaluations and Explicit Rational Cyclic Isogenies at Mazur–Kenku Levels

`PaperLib.AlgebraicGeometry.ModularCurve.MazurKenku` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ModularCurve/MazurKenku.lean) · 42 public theorems · 4 definitions · 370 lines

This module formalizes exact genus evaluations for $X_0(N)$ across all 15 genus-zero and 11 sporadic Mazur–Kenku levels together with explicit base-case and sharpness results under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Genus evaluations for $X_0(N)$**: exact evaluations of `CongruenceSubgroup.gamma0Genus N` for all `N` in the genus-`0` list `{1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 16, 18, 25}` and all `N` in the sporadic list `{11, 14, 15, 17, 19, 21, 27, 37, 43, 67, 163}` (`gamma0Genus_eq_zero_of_mem_mazurKenkuGenusZeroLevels` and `gamma0Genus_pos_of_mem_mazurKenkuSporadicLevels`).
2. **Base-case and sharpness theorems**: explicit rational cyclic `N`-isogeny witnesses at `N = 1, 2, 3`, non-cyclicity of `[11]` on `37a1` (`degree = 121 ∉ mazurKenkuAllLevels`), and existence of a cyclic `29`-isogeny over `AlgebraicClosure ℚ` (`29 ∉ mazurKenkuAllLevels`).

**Main declarations**

- `WeierstrassCurve.mazurKenkuGenusZeroLevels`, `WeierstrassCurve.mazurKenkuSporadicLevels`, `WeierstrassCurve.mazurKenkuAllLevels`, `WeierstrassCurve.mazurKenkuSporadicCount`
- `WeierstrassCurve.gamma0Genus_eq_zero_of_mem_mazurKenkuGenusZeroLevels`, `WeierstrassCurve.gamma0Genus_pos_of_mem_mazurKenkuSporadicLevels`
- `WeierstrassCurve.admitsCyclicIsogeny_curve37a1_one`, `WeierstrassCurve.admitsCyclicIsogeny_shortCurve_two`, `WeierstrassCurve.admitsCyclicIsogeny_shortCurve_three`, `WeierstrassCurve.not_isCyclicOfDegree_mulByInt_curve37a1_eleven`, `WeierstrassCurve.admitsCyclicIsogeny_curve37a1_algClosure_twentyNine`

**Literature-linked results**

- *theorem, close match* — Computes genera of prime-level modular curves X_0(p) appearing in Mazur's classification and verifies rational and geometric prime-degree isogeny witnesses. (12 declarations; Mazur 1978)
- *theorem, close match* — Verifies genera across composite Mazur-Kenku levels, exact sporadic non-cuspidal rational point counts, and low-degree cyclic isogeny witnesses over Q. (30 declarations; Kenku 1982)

**Sources**: [Silverman 2009](https://doi.org/10.1007/978-0-387-09494-6), *The Arithmetic of Elliptic Curves*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; [Kenku 1982](https://doi.org/10.1016/0022-314x(82)90025-7), *On the number of Q-isomorphism classes of elliptic curves in each Q-isogeny class*; [Mazur 1978](https://doi.org/10.1007/bf01390348), *Rational isogenies of prime degree*


### Profinite $\mathrm{GL}_2(\widehat{\mathbb{Z}})$, Congruence Subgroups, and Agreeable Closures

`PaperLib.AlgebraicGeometry.ModularCurve.ProfiniteGL2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ModularCurve/ProfiniteGL2.lean) · 130 public theorems · 28 definitions · 1,471 lines

Flags: 2 formalization caveats

Group theory of $\mathrm{GL}_2(\widehat{\mathbb{Z}})$ and $\mathrm{SL}_2(\widehat{\mathbb{Z}})$ over `Additive TauCeti.zHat`, building on `TauCeti.zHat.toZMod` and `TauCeti.zHat.ringEquivPiPadicInt`.

**Main declarations**

- `Matrix.GeneralLinearGroup.gcdPos`: greatest common divisor on `ℕ+`.
- `Matrix.GeneralLinearGroup.negIdGL2`, `withNegIdGL2`, `scalarSubgroupGL2`, `unipotentBorelGL2`: $-I_2$, $\langle H, -I_2 \rangle$, $R^\times I_2$, and $B_1(R)$ over any commutative ring $R$.
- `Matrix.GeneralLinearGroup.gl2ZHatProj`, `sl2ZHatProj`, `gl2ZHatEquivPiPadic`, `sl2ZHatEquivPiPadic`, `gl2ZHatProj_surjective`, `sl2ZHatProj_surjective`: modulo-$n$ reductions, divisibility compatibility, surjectivity, and Chinese remainder product isomorphisms.
- `Matrix.GeneralLinearGroup.ker_gl2ZHatProj_mul_ker_gl2ZHatProj`, `ker_gl2ZHatProj_sup_ker_gl2ZHatProj`, `ker_sl2ZHatProj_mul_ker_sl2ZHatProj`, `ker_sl2ZHatProj_sup_ker_sl2ZHatProj`: $(\ker \pi_n)(\ker \pi_m) = \ker \pi_{\gcd(m, n)}$.
- `Matrix.GeneralLinearGroup.IsCongruenceGL2ZHatSubgroup`, `gl2ZHatLevel`, `gl2ZHatLevel_dvd_of_ker_le`, `borelGL2Mod`, `borelGL2ZHat`, `unipotentBorelGL2Mod`, `unipotentBorelGL2ZHat`, `borelGL2ZHat_eq_ker_sup_of_dvd`: open congruence subgroups, minimal level with exact divisibility, and Borel subgroups $B_0(n), B_1(n)$.
- `Matrix.GeneralLinearGroup.sl2PrincipalCongruence`, `HasSL2ZHatLevel`, `sl2ZHatLevel`, `sl2PrincipalCongruence_sup_borelGL2ZHat`, `coprimeFactorsGL2ZHat`, `agreeableClosureAt`, `agreeableClosure`, `hasSL2ZHatLevel_commutator`, `prime_dvd_of_dvd_gl2ZHatLevel_agreeableClosure`: $\mathrm{SL}_2$-level, $(\ker \pi'_m) B_0(n) = B_0(\gcd(m, n))$, and Zywina's agreeable closure.

**Literature-linked results**

- *theorem, close match* — Proves surjectivity of mod-n reductions, Chinese-remainder kernel intersections, level divisibility for GL_2 and SL_2 congruence subgroups, commutator SL_2-level inheritance, and prime-divisor bounds for agreeable closures. (130 declarations; Zywina 2015)
- *theorem, close match* — Establishes explicit Borel, unipotent-Borel, and level computations for open subgroups of GL_2(Z-hat). (9 declarations; Rouse & Zureick-Brown 2015)

**Sources**: [Katz & Mazur 1985](https://doi.org/10.1515/9781400881710), *Arithmetic Moduli of Elliptic Curves*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; [Zywina 2015](https://doi.org/10.48550/arxiv.1508.07660), *On the possible images of the mod ell representations associated to elliptic curves over Q*; [Rouse & Zureick-Brown 2015](https://doi.org/10.1007/s40993-015-0013-7), *Elliptic curves over Q and 2-adic images of Galois*


### Endomorphism Degree Squares and Cyclic `N`-Isogeny Criteria

`PaperLib.AlgebraicGeometry.ModularCurve.RationalIsogeny.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ModularCurve/RationalIsogeny/Basic.lean) · 22 public theorems · 4 definitions · 824 lines

Structural theory of endomorphism degrees and cyclic `N`-isogenies over fields in Lean with standard axioms (`propext`, `Classical.choice`, `Quot.sound`):

**Main declarations**

- `WeierstrassCurve.endomorphism_exists_intCast_eq_of_ringHom_real` and `WeierstrassCurve.endomorphism_exists_sq_degree_of_ringHom_real`.
- `WeierstrassCurve.IsCyclicOfDegree` (prime, squarefree, degree-`1` composition, dual, quadratic-twist, coprime composition, and `p ^ 2` / `p ^ 3` non-backtracking composition).

**Literature-linked results**

- *theorem, close match* — Proves cyclicity criteria for prime, squarefree, and coprime-composite degrees, dual-isogeny and quadratic-twist invariance of cyclic isogenies, and absence of complex multiplication over subfields of R. (22 declarations; Silverman 2009)

**Sources**: [Silverman 2009](https://doi.org/10.1007/978-0-387-09494-6), *The Arithmetic of Elliptic Curves*


### Explicit Short-Model Isogenies, `List ℤ` Polynomial Bridge, Vélu Degree-2/3, and Twists

`PaperLib.AlgebraicGeometry.ModularCurve.RationalIsogeny.Explicit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ModularCurve/RationalIsogeny/Explicit.lean) · 46 public theorems · 20 definitions · 1,031 lines

Constructive tools for explicit rational and polynomial isogenies on Weierstrass elliptic curves:

**Main declarations**

- `WeierstrassCurve.pointAddEquivOfEq` and `WeierstrassCurve.pointAddEquivVariableChange`.
- `WeierstrassCurve.ofShortRat`, `WeierstrassCurve.ofShortPoly`, `WeierstrassCurve.ofShortPolyInt`, and structural `List ℤ` polynomial arithmetic (`polyAddFast`, `polySubFast`, `polyMulFast`, `polyPowFast`, `polyScaleFast`, `polyEvalToPolynomial`, `polyEqFast`, `shortPoly_rat_eq_of_polyEqFast`, `isCoprime_map_of_bezout`).
- Explicit Vélu degree-`2`/`3` isogenies: `WeierstrassCurve.veluDegTwo` and `WeierstrassCurve.veluDegThree`.
- Quadratic twists: `WeierstrassCurve.IsQuadraticTwistOf`, `WeierstrassCurve.shortTwistVariableChange`, `WeierstrassCurve.yRatFunc`, and `WeierstrassCurve.quadraticTwistShort`.

**Literature-linked results**

- *theorem, close match* — Proves group-law compatibility of coordinate changes, nonsingularity and degree of explicit Velu 2- and 3-isogenies, and c-invariant criteria and degree-1 isomorphism properties of quadratic twists. (46 declarations; Silverman 2009)

**Sources**: [Silverman 2009](https://doi.org/10.1007/978-0-387-09494-6), *The Arithmetic of Elliptic Curves*; [Silverman 1994](https://doi.org/10.1007/978-1-4612-0851-8), *Advanced Topics in the Arithmetic of Elliptic Curves*


### Moduli of Rational Cyclic `N`-Isogenies and `Y₀(N)(ℚ)`

`PaperLib.AlgebraicGeometry.ModularCurve.RationalIsogeny.Moduli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ModularCurve/RationalIsogeny/Moduli.lean) · 7 public theorems · 13 definitions · 376 lines

This module defines the moduli of `K`-rational cyclic `N`-isogenies, geometric isomorphism classes `WeierstrassCurve.CyclicIsogenyClassℚ`, geometric modular curve points `WeierstrassCurve.Y0GeomPoint`, Galois-invariant `ℚ`-rational points `WeierstrassCurve.Y0RatPoint`, the injective moduli embedding `WeierstrassCurve.CyclicIsogenyClassℚ.toY0RatPoint`, and the `(W₁.j, W₂.j)` separation lemma.

**Main declarations**

- `WeierstrassCurve.AdmitsCyclicIsogeny`, `WeierstrassCurve.CyclicIsogeny`, `WeierstrassCurve.GeomIsogenyRel`, `WeierstrassCurve.CyclicIsogenyClassℚ`
- `WeierstrassCurve.Y0GeomPoint`, `WeierstrassCurve.Y0RatPoint`
- `WeierstrassCurve.CyclicIsogenyClassℚ.toY0RatPoint`, `WeierstrassCurve.CyclicIsogenyClassℚ.toY0RatPoint_injective`, `WeierstrassCurve.CyclicIsogenyClassℚ.ne_of_j_pair_ne`

**Literature-linked results**

- *theorem, close match* — Proves equivalence-relation properties of geometric curve-subgroup pairs and injectivity of the map from Q-isomorphism classes of cyclic N-isogenies into geometric points of Y_0(N). (7 declarations; Mazur 1978)

**Sources**: [Silverman 2009](https://doi.org/10.1007/978-0-387-09494-6), *The Arithmetic of Elliptic Curves*; [Katz & Mazur 1985](https://doi.org/10.1515/9781400881710), *Arithmetic Moduli of Elliptic Curves*; [Mazur 1978](https://doi.org/10.1007/bf01390348), *Rational isogenies of prime degree*


