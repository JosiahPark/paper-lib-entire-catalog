# Minimal Model Program

Area `PaperLib.AlgebraicGeometry.MinimalModelProgram` of DeepMind's PaperLib: 13 modules, 582 public theorems, 91 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BCHM/ProjectiveLine` | 9 | Projective Line Base Cases and Sharpness Counterexamples for BCHM |
| `BirationalRoof` | 14 | Codimension-One Zariski Regularity, Big Pushforwards, and Common Modifications |
| `CrepantModification` | 6 | Canonical Divisors over Perfect Fields, Crepant Modifications, and Log Canonical Models |
| `LogPair/Divisors` | 96 | Canonical Divisors, Real Cartier Divisors, Pullbacks, and Positivity Cones |
| `LogPair/Models` | 57 | Log Pair Singularities, Birational Contractions, Minimal/Canonical Models, and Witnesses |
| `ModificationPullback` | 8 | Modification Pullback Injectivity, Rational Discretization, and Generic Birationality |
| `NegativityLemma` | 78 | Exceptional Intersection Forms, Kollár–Mori's Negativity Lemma, and Inverse Nonpositivity |
| `RelativePositivity` | 110 | Open Restriction, Relative Positivity, and Scheme-Theoretic Mori Fiber Spaces |
| `SectionRing` | 33 | Divisor Global Sections and Graded Section Rings |
| `SemiampleContraction` | 2 | Semiample-and-Big Contractions onto Normal Projective Models |
| `TwoRayGame` | 70 | The Two-Ray Game, Relative Nefness Criteria, and Well-Founded Factoring Chains |
| `ZariskiDecomposition/Basic` | 73 | Relative and Global Fujita–Zariski Decompositions, Extremality, and Fixed-Part Absorption |
| `ZariskiDecomposition/Existence` | 26 | Bădescu's Iterative Existence, Automatic `ℚ`-Rationality, and Blowup Witnesses |

### Projective Line Base Cases and Sharpness Counterexamples for BCHM

`PaperLib.AlgebraicGeometry.MinimalModelProgram.BCHM.ProjectiveLine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MinimalModelProgram/BCHM/ProjectiveLine.lean) · 9 public theorems · 2 definitions · 672 lines

Under standard Lean axioms, geometry of the projective line $\mathbb{P}^1_k$ supporting the Birkar–Cascini–Hacon–McKernan (BCHM) theorems: the canonical divisor $K_{\mathbb{P}^1_k} = -2[\infty]$, $\mathbb{Q}$-factoriality and modification rigidity of $\mathbb{P}^1_k$, $\varepsilon$-lc and klt criteria for boundaries on $\mathbb{P}^1_k$, finite generation of rational log canonical rings $R(\mathbb{P}^1_k, K_{\mathbb{P}^1_k} + (p/q)[\infty])$ across all three degree regimes, and hypothesis-sharpness counterexamples on $\mathbb{P}^1_{\mathbb{Q}}$ (irrational klt boundary failing finite generation, and non-nef canonical divisor failing existence of a log minimal model without $\mathbb{R}$-pseudo-effectivity).

**Main declarations**

- `TauCeti.AlgebraicGeometry.projectiveLineCanonicalDivisor`, `TauCeti.AlgebraicGeometry.projectiveLineCanonicalDivisor_def`, `TauCeti.AlgebraicGeometry.isQFactorial_projectiveLine`, `TauCeti.AlgebraicGeometry.isIso_of_isModification_projectiveLine`, `TauCeti.AlgebraicGeometry.isCanonicalDivisor_projectiveLineCanonicalDivisor`
- `TauCeti.AlgebraicGeometry.isEpsLogCanonical_projectiveLine_of_forall_le`, `TauCeti.AlgebraicGeometry.isKlt_projectiveLine_of_forall_lt`
- `TauCeti.AlgebraicGeometry.bchm_baseCase_projectiveLine_rat_canonicalRing`, `TauCeti.AlgebraicGeometry.bchm_sharpness_irrational_klt_canonicalRing_projectiveLine_rat`, `TauCeti.AlgebraicGeometry.bchm_sharpness_not_isRPseudoEffective_projectiveLine_rat`

**Literature-linked results**

- *theorem, close match* — Proves Q-factoriality, triviality of birational modifications, canonical-divisor compatibility, and coefficient characterizations of klt and epsilon-lc boundaries on the projective line. (6 declarations; Kollár & Mori 1998)
- *theorem, narrower than source* — Verifies the unconditional projective-line base case of finite generation of rational log canonical rings together with sharpness counterexamples for irrational boundaries and non-pseudo-effective pairs. (3 declarations; Birkar, Cascini, Hacon & McKernan 2009)

**Sources**: [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Birkar, Cascini, Hacon & McKernan 2009](https://doi.org/10.1090/s0894-0347-09-00649-3), *Existence of minimal models for varieties of log general type*


### Codimension-One Zariski Regularity, Big Pushforwards, and Common Modifications

`PaperLib.AlgebraicGeometry.MinimalModelProgram.BirationalRoof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MinimalModelProgram/BirationalRoof.lean) · 14 public theorems · 0 definitions · 1,367 lines

Under standard Lean axioms, this module develops the birational roof and divisor-pushforward foundations required to pass between log minimal models and log canonical models:

1. **Zariski's Main Theorem in codimension one (`mem_maxIsoOpen_of_coheight_eq_one`)**: for any modification $f \colon Y \to Z$ from an integral scheme $Y$ onto a normal Noetherian integral scheme $Z$, every codimension-one point $z \in Z^{(1)}$ lies in $f.\mathrm{maxIsoOpen}$. Hence $f$ induces a birational contraction $f.\mathrm{toRationalMap} \colon Y \dashrightarrow Z$ sending each $z \in Z^{(1)}$ to its unique preimage outside $\mathrm{Exc}(f)$, where dominant $\mathbb{R}$-Cartier pullbacks evaluate strictly to $D(z)$.
2. **Contraction composition and pushforward of bigness**: birational contractions and their $\mathbb{R}$-Weil divisor pushforwards compose functorially (`isBirationalContraction_comp`, `birationalPushforward_comp`), and pushing forward a big $\mathbb{R}$-Weil divisor onto a normal projective variety over $k$ preserves bigness (`birationalPushforward_isBigWeilDivisor`, `birationalPushforward_isRBig`).
3. **Common modifications over a normal base (`exists_common_modification_over`)**: any two $k$-modifications $f_1 \colon W_1 \to Z$ and $f_2 \colon W_2 \to Z$ between normal Noetherian integral varieties over $k$ admit a common normal Noetherian integral $k$-modification $g_1 \colon W' \to W_1$, $g_2 \colon W' \to W_2$ with $g_1 \circ f_1 = g_2 \circ f_2$.

**Main declarations**

- `AlgebraicGeometry.mem_maxIsoOpen_of_coheight_eq_one`, `AlgebraicGeometry.isBirationalContraction_toRationalMap_of_isModification`, `AlgebraicGeometry.codimOneMap_toRationalMap_of_isModification`, `AlgebraicGeometry.pullbackRCartier_apply_of_notMem_exceptionalLocus`, `AlgebraicGeometry.pullbackRCartier_codimOneMap_of_isModification`, `AlgebraicGeometry.pullbackRCartier_nonneg`, `AlgebraicGeometry.pullbackRCartier_le_iff_of_isModification`.
- `AlgebraicGeometry.isBirationalContraction_comp`, `AlgebraicGeometry.codimOneMap_comp`, `AlgebraicGeometry.birationalPushforward_comp`, `AlgebraicGeometry.birationalPushforward_isRLinearEquiv`, `AlgebraicGeometry.birationalPushforward_isBigWeilDivisor`, `AlgebraicGeometry.birationalPushforward_isRBig`.
- `AlgebraicGeometry.exists_common_modification_over`.

**Literature-linked results**

- *theorem, close match* — Proves composition laws for birational contractions and codimension-one maps, R-Cartier pullback properties away from exceptional loci, birational pushforward invariance of R-linear equivalence and bigness, and existence of common birational roofs. (14 declarations; Kollár & Mori 1998)

**Sources**: [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Kollár & Kovács 2013](https://doi.org/10.1017/cbo9781139547895), *Singularities of the Minimal Model Program*


### Canonical Divisors over Perfect Fields, Crepant Modifications, and Log Canonical Models

`PaperLib.AlgebraicGeometry.MinimalModelProgram.CrepantModification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MinimalModelProgram/CrepantModification.lean) · 6 public theorems · 7 definitions · 1,098 lines

Under standard Lean axioms, this module develops the canonical-divisor comparison and crepant modification foundations required to pass between log minimal models and log canonical models on normal Noetherian integral varieties over a perfect field:

1. **Open-immersion restriction of divisorial sheaves (`sheafRestrictIsoOfIsOpenImmersion`)**: for any open immersion $j \colon U \hookrightarrow X$ between normal locally Noetherian integral schemes and Weil divisors $D \in \mathrm{Div}(X)$, $D_U \in \mathrm{Div}(U)$ whose coefficients agree at codimension-one points along $j$, the restricted sheaf $\mathcal{O}_X(D)|_U$ is canonically isomorphic to $\mathcal{O}_U(D_U)$.
2. **Existence, pushforward, compatibility, and uniqueness of canonical divisors over perfect fields (`exists_isCanonicalDivisor_of_perfectField`, `isCanonicalDivisor_pushforward_of_isModification`, `exists_isCompatibleCanonicalDivisor_of_perfectField`, `eq_of_isCompatibleCanonicalDivisor`)**: over a perfect field $k$, the smooth locus of a normal Noetherian integral variety $X / k$ coincides with $X_{\mathrm{reg}}$ and contains $X^{(1)}$, yielding canonical divisors on $X$, preservation of canonicity under modification pushforwards, and existence and algebraic-Hartogs uniqueness of compatible canonical divisors on modifications.
3. **Crepant descent of klt singularities and passage to log canonical models (`isKlt_of_crepant_modification`, `isLogCanonicalModel_of_logMinimalModel_and_crepant_modification`)**: along a crepant $k$-modification $f \colon Y \to Z$ satisfying $f^*(K_Z + f_*\Delta_Y) = K_Y + \Delta_Y$, Kawamata log terminal singularities descend from $(Y, \Delta_Y)$ to $(Z, f_*\Delta_Y)$, and composing a log minimal model $\varphi \colon X \dashrightarrow Y$ with a crepant modification onto $Z$ whose adjoint divisor is $\mathbb{R}$-ample yields a log canonical model of $(X, \Delta)$.

**Main declarations**

- `AlgebraicGeometry.sheafRestrictIsoOfIsOpenImmersion`.
- `AlgebraicGeometry.exists_isCanonicalDivisor_of_perfectField`, `AlgebraicGeometry.isCanonicalDivisor_pushforward_of_isModification`, `AlgebraicGeometry.exists_isCompatibleCanonicalDivisor_of_perfectField`, `AlgebraicGeometry.eq_of_isCompatibleCanonicalDivisor`.
- `AlgebraicGeometry.isKlt_of_crepant_modification`, `AlgebraicGeometry.isLogCanonicalModel_of_logMinimalModel_and_crepant_modification`.

**Literature-linked results**

- *theorem, close match* — Proves existence and birational pushforward compatibility of canonical divisors over perfect fields, preservation of klt singularities under crepant modifications, and production of log canonical models from crepant contractions of log minimal models. (6 declarations; Kollár & Mori 1998)

**Sources**: [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Kollár & Kovács 2013](https://doi.org/10.1017/cbo9781139547895), *Singularities of the Minimal Model Program*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Canonical Divisors, Real Cartier Divisors, Pullbacks, and Positivity Cones

`PaperLib.AlgebraicGeometry.MinimalModelProgram.LogPair.Divisors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MinimalModelProgram/LogPair/Divisors.lean) · 96 public theorems · 18 definitions · 788 lines

Under standard Lean axioms, scheme-theoretic API for canonical divisors, $\mathbb{Q}$- and $\mathbb{R}$-Cartier divisors, dominant $\mathbb{R}$-Cartier pullbacks, $\mathbb{Q}$- and $\mathbb{R}$-linear equivalence, positivity cones ($\mathbb{R}$-ample, $\mathbb{R}$-semiample, $\mathbb{R}$-nef, big, $\mathbb{R}$-big, $\mathbb{R}$-pseudo-effective), and $\mathbb{Q}$-factoriality on normal Noetherian integral schemes.

**Main declarations**

- `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.IsCanonicalDivisor`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.isCanonicalDivisor_iff_of_smooth`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.IsCompatibleCanonicalDivisor`
- `TauCeti.AlgebraicGeometry.Scheme.RatCartierDivisor.toSchemeRatWeilDivisor`, `TauCeti.AlgebraicGeometry.Scheme.RealCartierDivisor.toSchemeRealWeilDivisor`, `TauCeti.AlgebraicGeometry.SchemeRatWeilDivisor.IsQCartier`, `TauCeti.AlgebraicGeometry.SchemeRatWeilDivisor.IsQLinearEquiv`, `TauCeti.AlgebraicGeometry.SchemeRealWeilDivisor.IsRCartier`, `TauCeti.AlgebraicGeometry.SchemeRealWeilDivisor.IsRLinearEquiv`, `TauCeti.AlgebraicGeometry.SchemeRealWeilDivisor.pullbackRCartier`
- `TauCeti.AlgebraicGeometry.SchemeRealWeilDivisor.IsRAmple`, `TauCeti.AlgebraicGeometry.SchemeRealWeilDivisor.IsRSemiample`, `TauCeti.AlgebraicGeometry.SchemeRealWeilDivisor.IsRNef`, `TauCeti.AlgebraicGeometry.SchemeRealWeilDivisor.IsBigWeilDivisor`, `TauCeti.AlgebraicGeometry.SchemeRealWeilDivisor.IsRBig`, `TauCeti.AlgebraicGeometry.SchemeRealWeilDivisor.IsRPseudoEffective`
- `TauCeti.AlgebraicGeometry.Scheme.IsQFactorial`

**Literature-linked results**

- *theorem, close match* — Establishes linear-equivalence invariance of canonical divisors, injectivity of Q/R-Cartier to Weil embeddings, functoriality of R-Cartier pullbacks, and Q-factoriality of locally factorial schemes. (54 declarations; Kollár & Mori 1998)
- *theorem, close match* — Proves convex-cone closure, R-linear-equivalence invariance, and positivity implications among R-ample, R-semiample, R-nef, R-big, and R-pseudo-effective divisors. (42 declarations; Lazarsfeld 2004)

**Sources**: [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18810-7), *Positivity in Algebraic Geometry II*


### Log Pair Singularities, Birational Contractions, Minimal/Canonical Models, and Witnesses

`PaperLib.AlgebraicGeometry.MinimalModelProgram.LogPair.Models` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MinimalModelProgram/LogPair/Models.lean) · 57 public theorems · 18 definitions · 940 lines

Under standard Lean axioms, scheme-theoretic API for log pair singularities and birational models in the Minimal Model Program: log discrepancies and singularity classes ($\varepsilon$-lc, lc, klt), divisorial valuations, birational contractions and birational pushforward of $\mathbb{R}$-Weil divisors, nonpositivity and negativity on common resolutions, log minimal models and log canonical models, and domain-authentic `[Nontrivial]` witnesses on $\mathbb{A}^1_{\mathbb{Q}}$ and $\mathbb{P}^1_{\mathbb{Q}}$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.logDiscrepancy`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.ForallLogDiscrepancy`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.IsEpsLogCanonical`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.IsLogCanonical`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.IsKlt`
- `TauCeti.AlgebraicGeometry.CodimensionOnePoint.valuationSubring`, `TauCeti.AlgebraicGeometry.Scheme.RationalMap.functionFieldRingEquiv`, `TauCeti.AlgebraicGeometry.Scheme.RationalMap.IsBirationalContraction`, `TauCeti.AlgebraicGeometry.SchemeRealWeilDivisor.birationalPushforward`
- `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.IsNonpositivityOnCommonResolutions`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.IsNegativityOnCommonResolutions`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.IsLogMinimalModel`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.IsLogCanonicalModel`
- Positive and negative witnesses on `Spec (.of ℚ[X])` and `projectiveLine ℚ`: `TauCeti.AlgebraicGeometry.specRatPolyOrigin`, `TauCeti.AlgebraicGeometry.isEpsLogCanonical_zero_zero_spec_ratPoly`, `TauCeti.AlgebraicGeometry.isKlt_zero_zero_spec_ratPoly`, `TauCeti.AlgebraicGeometry.isLogCanonical_zero_origin_spec_ratPoly`, `TauCeti.AlgebraicGeometry.not_isKlt_zero_origin_spec_ratPoly`, `TauCeti.AlgebraicGeometry.projectiveLineRatHyperplane`, `TauCeti.AlgebraicGeometry.isRAmple_projectiveLineRatHyperplane`, `TauCeti.AlgebraicGeometry.not_isRPseudoEffective_neg_projectiveLineRatHyperplane`

**Literature-linked results**

- *theorem, close match* — Establishes coefficient bounds and hierarchy implications for epsilon-lc, klt, and lc pairs, properties of birational contractions and log minimal/canonical models, and explicit singularity/positivity witnesses on affine and projective lines. (57 declarations; Kollár & Mori 1998)

**Sources**: [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Kollár & Kovács 2013](https://doi.org/10.1017/cbo9781139547895), *Singularities of the Minimal Model Program*


### Modification Pullback Injectivity, Rational Discretization, and Generic Birationality

`PaperLib.AlgebraicGeometry.MinimalModelProgram.ModificationPullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MinimalModelProgram/ModificationPullback.lean) · 8 public theorems · 0 definitions · 1,086 lines

Under standard Lean axioms, this module develops the birational and linear-system prerequisites used to construct semiample-and-big contractions onto normal projective models:

1. **Injectivity of Cartier and Picard pullbacks along modifications (`cartierDivisor_pullback_injective_of_isModification`, `lineBundleClass_pullback_injective_of_isModification`)**: for any proper birational modification $f \colon Y \to Z$ between normal Noetherian integral schemes with $Y$ separated, both $f^* \colon \mathrm{CaDiv}(Z) \to \mathrm{CaDiv}(Y)$ and $f^* \colon \mathrm{Pic}(Z) \to \mathrm{Pic}(Y)$ are injective.
2. **Rational discretization of $\mathbb{R}$-linear relations (`exists_principalSpan_fin_sum`, `exists_nat_mul_add_principal_ge_of_isRLinearEquiv`)**: any $\mathbb{R}$-linear equivalence $c_B \mathrm{div}_{\mathbb{R}}(B) \sim_{\mathbb{R}} \alpha \mathrm{div}_{\mathbb{R}}(H) + E$ with $c_B \ge 0$, $\alpha > 0$, and $E \ge 0$ discretizes over $\mathbb{Q}$ to positive integer multiples and a rational unit $u \in K(Y)^\times$ satisfying $m_H \mathrm{div}(H) \le m_B \mathrm{div}(B) + \mathrm{div}(u)$.
3. **Zero-divisor bigness collapse (`exists_ample_effective_at_point`, `isEmpty_codimensionOnePoint_of_isBigWeilDivisor_zero`)**: on a normal projective variety $Y$ over a field $k$, if $0 \in \mathrm{Div}_{\mathbb{R}}(Y)$ is a big $\mathbb{R}$-Weil divisor, then $Y^{(1)}$ is empty.
4. **Generic birationality of twisted projective morphisms and function-field birationality (`exists_twisted_toProjectiveSpace_generic_birational`, `isBirational_of_isIso_functionFieldMap`)**: twisting a very ample invertible sheaf $\mathcal{L}_H$ by an effective invertible sheaf $\mathcal{L}_E$ whose global section is nonvanishing at $\eta_Y$ and completing to a generating section tuple yields a $k$-morphism $\psi_0 \colon Y \to \mathbb{P}^N_k$ through which any dominant integral factorization induces an isomorphism on function fields and hence (under finite type and separatedness) a birational morphism.

**Main declarations**

- `AlgebraicGeometry.cartierDivisor_pullback_injective_of_isModification`, `AlgebraicGeometry.lineBundleClass_pullback_injective_of_isModification`.
- `AlgebraicGeometry.exists_principalSpan_fin_sum`, `AlgebraicGeometry.exists_nat_mul_add_principal_ge_of_isRLinearEquiv`.
- `AlgebraicGeometry.exists_ample_effective_at_point`, `AlgebraicGeometry.isEmpty_codimensionOnePoint_of_isBigWeilDivisor_zero`.
- `AlgebraicGeometry.exists_twisted_toProjectiveSpace_generic_birational`, `AlgebraicGeometry.isBirational_of_isIso_functionFieldMap`.

**Literature-linked results**

- *theorem, close match* — Proves injectivity of Cartier-divisor and line-bundle pullbacks along birational modifications, principal-divisor clearing for R-linear equivalence, and birationality criteria via function-field isomorphisms and big divisors. (8 declarations; Kollár & Mori 1998)

**Sources**: [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Exceptional Intersection Forms, Kollár–Mori's Negativity Lemma, and Inverse Nonpositivity

`PaperLib.AlgebraicGeometry.MinimalModelProgram.NegativityLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MinimalModelProgram/NegativityLemma.lean) · 78 public theorems · 6 definitions · 976 lines

In birational algebraic geometry, the intersection pairing on the exceptional prime divisors of a proper birational contraction (after slicing by general base-ample hyperplanes in dimension greater than two) is symmetric, has nonnegative off-diagonal entries because distinct prime divisors meet properly, and is negative definite on the exceptional subspace. Consequently, any divisor whose pushforward is effective and whose negative is relatively nef along the exceptional locus must already be effective upstairs, and over any linearly ordered field the negated exceptional intersection matrix is invertible with an entrywise nonpositive inverse.

**Main declarations**

- `Matrix.finsuppBilin`, `Matrix.finsuppBilin_single_single`, `Matrix.finsuppBilin_single_right`, `Matrix.finsuppBilin_comm_of_symmOn`, `Matrix.map_finsuppBilin`, `Matrix.finsuppBilin_equivFunOnFinite_symm_eq_dotProduct_mulVec`.
- `Matrix.IsOffDiagNonneg`, `Matrix.IsNegDefOn`, `Matrix.isNegDefOn_univ_iff_neg_posDef`, `Matrix.IntersectionConnectedIn`.
- `Matrix.mem_support_posPart_iff`, `Matrix.mem_support_negPart_iff`, `Matrix.disjoint_support_posPart_negPart`, `Matrix.finsuppBilin_nonneg_of_disjoint_support`, `Matrix.IsOffDiagNonneg.finsuppBilin_posPart_negPart_nonneg`.
- `Matrix.IsNegDefOn.nonneg_of_finsuppBilin_single_nonpos`, `Matrix.IsNegDefOn.nonpos_of_finsuppBilin_single_nonneg`, `Matrix.IsNegDefOn.apply_eq_zero_of_intersectionConnectedIn`, `Matrix.IsNegDefOn.forall_eq_zero_or_forall_pos_on`.
- `Matrix.IsNegDefOn.mulVec_injective`, `Matrix.IsNegDefOn.det_ne_zero`, `Matrix.IsNegDefOn.isUnit`, `Matrix.IsNegDefOn.inv_apply_nonpos`, `Matrix.IsNegDefOn.inv_diag_neg`, `Matrix.IsNegDefOn.inv_apply_neg_of_intersectionConnectedIn`, `Matrix.IsNegDefOn.mulVec_inv_nonneg_of_nonpos`, `Matrix.IsNegDefOn.existsUnique_supported_finsuppBilin_eq`.
- `Matrix.duValA2Matrix`, `Matrix.inv_duValA2Matrix`, `Matrix.blowupHyperbolicMatrix`, `Matrix.not_nonneg_blowupHyperbolic_counterexample`.

**Literature-linked results**

- *theorem, close match* — Proves the algebraic negativity lemma (sign-definiteness of vectors with nonpositive intersection against negative-definite off-diagonal-nonnegative components), nonpositivity of inverse matrix entries, and Du Val A_2 / hyperbolic blowup witnesses. (78 declarations; Kollár & Mori 1998)

**Sources**: [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Bădescu 2001](https://doi.org/10.1007/978-1-4757-3512-3), *Algebraic Surfaces*


### Open Restriction, Relative Positivity, and Scheme-Theoretic Mori Fiber Spaces

`PaperLib.AlgebraicGeometry.MinimalModelProgram.RelativePositivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MinimalModelProgram/RelativePositivity.lean) · 110 public theorems · 14 definitions · 1,262 lines

Under standard Lean axioms, scheme-theoretic infrastructure for relative divisor positivity over an arbitrary base morphism $\pi : X \to S$ and for Mori fiber spaces in the Minimal Model Program:

- Open restriction of Cartier and $\mathbb{R}$-Weil divisors (`Scheme.CartierDivisor.restrict`, `SchemeRealWeilDivisor.restrict`), compatibility with `pullbackRCartier`, and positivity on `⊤`.
- Canonical affine-base-local relative positivity (`IsRelAmple`, `IsRelBasePointFree`, `IsRelSemiample`, `IsRelRAmple`, `IsRelRSemiample`, `IsRelRBig`, `IsRelRNef`, `IsRelRPseudoEffective`, `IsRelRNumericallyTrivial`), exact equivalence over $\mathrm{Spec}\,k$, and cone hierarchy / convex-cone closure laws.
- Canonical scheme-theoretic Mori fiber space predicate `SchemeWeilDivisor.IsMoriFiberSpace` with witnesses under standard Lean axioms on $\mathbb{P}^1_k \to \mathrm{Spec}\,k$ and $\mathrm{id}_{\mathrm{Spec}\,k}$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.restrict`, `TauCeti.AlgebraicGeometry.SchemeRealWeilDivisor.restrict`: open restrictions of Cartier and $\mathbb{R}$-Weil divisors.
- `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.IsRelAmple`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.IsRelBasePointFree`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.IsRelSemiample`, `TauCeti.AlgebraicGeometry.SchemeRealWeilDivisor.IsRelRAmple`, `TauCeti.AlgebraicGeometry.SchemeRealWeilDivisor.IsRelRSemiample`, `TauCeti.AlgebraicGeometry.SchemeRealWeilDivisor.IsRelRBig`, `TauCeti.AlgebraicGeometry.SchemeRealWeilDivisor.IsRelRNef`, `TauCeti.AlgebraicGeometry.SchemeRealWeilDivisor.IsRelRPseudoEffective`, `TauCeti.AlgebraicGeometry.SchemeRealWeilDivisor.IsRelRNumericallyTrivial`.
- `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.IsMoriFiberSpace`, `TauCeti.AlgebraicGeometry.isMoriFiberSpace_projectiveLine`, `TauCeti.AlgebraicGeometry.not_isMoriFiberSpace_id_spec`.

**Literature-linked results**

- *theorem, close match* — Establishes convex-cone closure, affine-local characterizations, compatibility over Spec k, and Mori fiber space properties including projective-line witnesses. (110 declarations; Kollár & Mori 1998)

**Sources**: [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*


### Divisor Global Sections and Graded Section Rings

`PaperLib.AlgebraicGeometry.MinimalModelProgram.SectionRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MinimalModelProgram/SectionRing.lean) · 33 public theorems · 9 definitions · 990 lines

For a normal, integral, locally Noetherian scheme $X$ over a field $k$, a Weil divisor $D \in \mathrm{Div}(X)$ determines the $k$-vector space of global sections $H^0(X, \mathcal{O}_X(D)) \subseteq K(X)$ consisting of zero together with all rational functions $f \in K(X)^\times$ satisfying $\mathrm{ord}_x(f) \ge -D(x)$ at every codimension-one point $x \in X^{(1)}$. For an $\mathbb{R}$-Weil divisor $D \in \mathrm{Div}_{\mathbb{R}}(X)$, superadditivity of the coefficientwise floor $\lfloor m D \rfloor + \lfloor n D \rfloor \le \lfloor (m + n) D \rfloor$ makes the graded section ring $$ R(X, D) = \bigoplus_{m \ge 0} H^0\bigl(X, \mathcal{O}_X(\lfloor m D \rfloor)\bigr) $$ a $k$-subalgebra of the polynomial ring $K(X)[T]$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.divisorGlobalSections`, `TauCeti.AlgebraicGeometry.mem_divisorGlobalSections_iff`, `TauCeti.AlgebraicGeometry.divisorGlobalSections_mono`, `TauCeti.AlgebraicGeometry.one_mem_divisorGlobalSections_of_nonneg`, `TauCeti.AlgebraicGeometry.mul_mem_divisorGlobalSections`, `TauCeti.AlgebraicGeometry.divisorGlobalSectionsEquivSections`: global sections $H^0(X, \mathcal{O}_X(D)) \subseteq K(X)$ and their $k$-linear identification with global sections of `SchemeWeilDivisor.sheaf D`.
- `TauCeti.AlgebraicGeometry.divisorSectionRing`, `TauCeti.AlgebraicGeometry.mem_divisorSectionRing_iff`, `TauCeti.AlgebraicGeometry.monomial_mem_divisorSectionRing_iff`, `TauCeti.AlgebraicGeometry.divisorSectionRing_mono`, `TauCeti.AlgebraicGeometry.divisorSectionRingZeroAlgEquivPolynomial`, `TauCeti.AlgebraicGeometry.finiteType_divisorSectionRing_of_forall_pos_eq_bot`: the graded section ring $R(X, D) \subseteq K(X)[T]$ of an $\mathbb{R}$-Weil divisor and its basic finiteness criteria.
- `TauCeti.AlgebraicGeometry.projectiveLineInfinityCodimOne`, `TauCeti.AlgebraicGeometry.divisorGlobalSections_zsmul_ofPoint_infinity_eq_bot_of_neg`, `TauCeti.AlgebraicGeometry.mem_divisorGlobalSections_zsmul_ofPoint_infinity_iff_of_nonneg`, `TauCeti.AlgebraicGeometry.finiteType_divisorSectionRing_neg_projectiveLine`, `TauCeti.AlgebraicGeometry.divisorSectionRingZeroProjectiveLineAlgEquivPolynomial`, `TauCeti.AlgebraicGeometry.finiteType_divisorSectionRing_zero_projectiveLine`, `TauCeti.AlgebraicGeometry.finiteType_divisorSectionRing_rat_projectiveLine`: exact section spaces and finite-generation base cases on $\mathbb{P}^1_k$.
- `TauCeti.AlgebraicGeometry.not_finiteType_divisorSectionRing_of_irrational_slope`, `TauCeti.AlgebraicGeometry.exists_ne_zero_ord_eq_of_relativeDegree_nonneg`, `TauCeti.AlgebraicGeometry.not_finiteType_divisorSectionRing_of_irrational_deg_nonneg`, `TauCeti.AlgebraicGeometry.not_finiteType_divisorSectionRing_irrational_projectiveLine`, `TauCeti.AlgebraicGeometry.not_finiteType_divisorSectionRing_sqrtTwo_projectiveLine_rat`: valuation-slope obstruction and irrational sharpness counterexamples on $\mathbb{P}^1_k$.

**Literature-linked results**

- *theorem, close match* — Proves multiplicative grading of divisorial section rings, finite generation for rational divisors on the projective line, and non-finite generation for positive-degree boundaries with irrational coefficients. (33 declarations; Lazarsfeld 2004)

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*


### Semiample-and-Big Contractions onto Normal Projective Models

`PaperLib.AlgebraicGeometry.MinimalModelProgram.SemiampleContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MinimalModelProgram/SemiampleContraction.lean) · 2 public theorems · 0 definitions · 884 lines

Under standard Lean axioms, this module constructs the birational contraction morphism associated to an $\mathbb{R}$-semiample and $\mathbb{R}$-big $\mathbb{R}$-Weil divisor on a normal projective variety over an arbitrary field $k$, descending the divisor crepantly to an $\mathbb{R}$-ample $\mathbb{R}$-Cartier divisor on a normal projective $k$-modification target:

- **Semiample-and-big contraction (`exists_crepant_modification_isRAmple_of_isRSemiample_of_isRBig`, `exists_nontrivial_crepant_modification_isRAmple_projectiveLine_rat`)**: if $Y$ is a normal projective variety over $k$ and $D_Y \in \mathrm{Div}_{\mathbb{R}}(Y)$ is both $\mathbb{R}$-semiample and $\mathbb{R}$-big, there exist a normal projective variety $Z$ over $k$, a $k$-modification $f \colon Y \to Z$, and an $\mathbb{R}$-ample $\mathbb{R}$-Cartier divisor $D_Z \in \mathrm{Div}_{\mathbb{R}}(Z)$ satisfying $f^* D_Z = D_Y$, with a nontrivial joint realization on $\mathbb{P}^1_{\mathbb{Q}}$.

**Main declarations**

- `AlgebraicGeometry.exists_crepant_modification_isRAmple_of_isRSemiample_of_isRBig`, `AlgebraicGeometry.exists_nontrivial_crepant_modification_isRAmple_projectiveLine_rat`.

**Literature-linked results**

- *theorem, close match* — Proves existence of a crepant birational modification descending a semiample and big R-divisor to an R-ample divisor, together with a projective-line witness. (2 declarations; Lazarsfeld 2004)

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*


### The Two-Ray Game, Relative Nefness Criteria, and Well-Founded Factoring Chains

`PaperLib.AlgebraicGeometry.MinimalModelProgram.TwoRayGame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MinimalModelProgram/TwoRayGame.lean) · 70 public theorems · 11 definitions · 987 lines

Under standard Lean axioms, algebraic and combinatorial infrastructure for the two-ray game of a sequence of two divisorial contractions $Z \xrightarrow{g} Y \xrightarrow{f} X$, together with well-founded induction for chains of elementary birational transformations:

- **Two-ray test quantities** (`twoRayTestD0`, `twoRayTest`): exact rational test quantities governing the intersection number of the canonical class $K_Z$ with the strict transform $l_{0,Z}$ of an irreducible curve $l_0 = D_0 \cdot E$, with cleared-denominator sign equivalences and monotonicity laws.
- **Bilinear-pairing derivation of two-ray intersection formulas and relative nefness**: working directly over $\mathbb{Q}$-vector spaces of divisor and curve classes equipped with bilinear pairings and linear pullback/pushforward maps satisfying the projection formula, we derive the intersection numbers on $l_0$, $l_F$, $l_{0,Z}$, and strict transforms $l_Z \subset E_Z$, the relative nefness criterion for $-K_{Z/X}$ (`neg_K_nef_on_twoRayGame` and its discrepancy-one and general-elephant specializations), composite canonical pullback discrepancies, and the ampleness sign transfer on the surviving exceptional divisor $F_{Y^\sharp}$.
- **Well-founded elementary factoring chains** (`ElementaryStepKind`, `FactorChain`): typed chains of divisorial contractions, flips, and flops with length, step-list, concatenation, and functoriality APIs, plus strong-induction termination theorems for arbitrary well-founded relations, $\mathbb{N}$-valued measures, and lexicographic $\mathbb{N} \times \mathbb{N}$ measures.
- **Non-vacuity and sharpness witnesses**: concrete realizations on $\mathbb{Q}^3$ with an explicit projection-formula pair exhibiting both relative nefness of $-K_{Z/X}$ and strict failure when the test quantity is positive, together with a concrete `FactorChain` witness on $\mathbb{N}$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.twoRayTestD0`, `TauCeti.AlgebraicGeometry.twoRayTest`: two-ray test quantities with `twoRayTestD0_le_zero_iff`, `twoRayTestD0_le_zero_iff_mul`, `twoRayTest_le_zero_iff`, and `twoRayTest_le_zero_iff_mul`.
- `TauCeti.AlgebraicGeometry.pairY_K_l₀`, `TauCeti.AlgebraicGeometry.pairY_K_l₀_neg`, `TauCeti.AlgebraicGeometry.pairY_D₀_l₀`, `TauCeti.AlgebraicGeometry.pairZ_E_l₀`, `TauCeti.AlgebraicGeometry.pairZ_K_l₀`, `TauCeti.AlgebraicGeometry.pairZ_K_l`, `TauCeti.AlgebraicGeometry.pairZ_D₀_l`, `TauCeti.AlgebraicGeometry.pairZ_K_D₀_linear_comb`, and `TauCeti.AlgebraicGeometry.pairZ_K_l_bound_of_D₀_nonneg`: bilinear-pairing derivation of the two-ray intersection identities and inequalities.
- `TauCeti.AlgebraicGeometry.neg_K_nef_on_twoRayGame`, `TauCeti.AlgebraicGeometry.neg_K_nef_on_twoRayGame_discrepancy_one`, `TauCeti.AlgebraicGeometry.neg_K_nef_on_twoRayGame_elephant`, and `TauCeti.AlgebraicGeometry.neg_K_nef_on_twoRayGame_elephant_iff`: relative nefness criteria for $-K_{Z/X}$.
- `TauCeti.AlgebraicGeometry.comp_canonical_pullback`, `TauCeti.AlgebraicGeometry.pair_K_neg_iff_pair_F_neg`, `TauCeti.AlgebraicGeometry.pair_neg_F_pos_iff_pair_K_neg`, `TauCeti.AlgebraicGeometry.pair_F_neg_of_pullback_ample`, and `TauCeti.AlgebraicGeometry.pair_K_neg_of_pullback_ample`: composite discrepancy formula and ampleness sign transfer on the surviving exceptional divisor.
- `TauCeti.AlgebraicGeometry.ElementaryStepKind`, `TauCeti.AlgebraicGeometry.FactorChain`, `TauCeti.AlgebraicGeometry.exists_factorChain_of_wellFounded`, `TauCeti.AlgebraicGeometry.exists_factorChain_of_natMeasure`, `TauCeti.AlgebraicGeometry.exists_factorChain_of_lexMeasure`, and `TauCeti.AlgebraicGeometry.exists_factorChain_of_pairMeasure`: well-founded factorization framework for elementary birational steps.
- `TauCeti.AlgebraicGeometry.exists_twoRayGame_nef_witness`, `TauCeti.AlgebraicGeometry.exists_twoRayGame_non_nef_witness`, and `TauCeti.AlgebraicGeometry.exists_nat_factorChain_witness`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Establishes two-ray canonical and elephant intersection inequalities across Fano blowup roofs together with well-founded termination of elementary FactorChain step sequences. (70 declarations; Kollár & Mori 1998)

**Sources**: [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*


### Relative and Global Fujita–Zariski Decompositions, Extremality, and Fixed-Part Absorption

`PaperLib.AlgebraicGeometry.MinimalModelProgram.ZariskiDecomposition.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MinimalModelProgram/ZariskiDecomposition/Basic.lean) · 73 public theorems · 4 definitions · 606 lines

On a smooth projective surface, a pseudoeffective $\mathbb{R}$-divisor $D$ splits canonically as $D = P + N$ into a nef positive part $P$ and an effective negative part $N$ whose support has a negative-definite intersection matrix orthogonal to $P$. Through Kollár–Mori's negativity lemma, $(P, N)$ satisfies Fujita's extremality property: $N$ is the unique minimal effective divisor whose subtraction from $D$ leaves a nef divisor, and $P$ is the unique maximal nef minorant of $D$ up to effectivity.

**Main declarations**

- `Matrix.IsBilinNefOn`, `Matrix.isBilinNefOn_iff_forall_nonneg_supported`, `Matrix.IsBilinNef`, `Matrix.isBilinNef_iff_forall_nonneg`, `Matrix.IsRelZariskiDecomp`, `Matrix.IsZariskiDecomp`, `Matrix.isRelZariskiDecomp_univ_iff`: relative and global $A$-nefness and Zariski decompositions.
- `Matrix.IsRelZariskiDecomp.le_and_le_of_add`, `Matrix.IsZariskiDecomp.le_and_le_of_add`, `Matrix.IsRelZariskiDecomp.unique`, `Matrix.IsZariskiDecomp.unique`, `Matrix.IsRelZariskiDecomp.nonneg_and_le_of_nonneg`, `Matrix.IsZariskiDecomp.nonneg_and_le_of_nonneg`, `Matrix.isRelZariskiDecomp_zero_right_iff`, `Matrix.isZariskiDecomp_zero_right_iff`, `Matrix.IsRelZariskiDecomp.smul`, `Matrix.IsZariskiDecomp.smul`: Fujita's extremality, uniqueness, effective sandwich, and scaling.
- `Matrix.IsRelZariskiDecomp.finsuppBilin_eq_zero`, `Matrix.IsZariskiDecomp.finsuppBilin_eq_zero`, `Matrix.IsRelZariskiDecomp.finsuppBilin_self_eq`, `Matrix.IsZariskiDecomp.finsuppBilin_self_eq`, `Matrix.IsRelZariskiDecomp.finsuppBilin_self_le`, `Matrix.IsZariskiDecomp.finsuppBilin_self_le`, `Matrix.IsRelZariskiDecomp.finsuppBilin_self_eq_iff`, `Matrix.IsZariskiDecomp.finsuppBilin_self_eq_iff`: orthogonality and Pythagorean self-intersection splitting.
- `TauCeti.AlgebraicGeometry.roundUp_smul_le_of_isBilinNef_sub`, `TauCeti.AlgebraicGeometry.roundUp_smul_le_of_finsuppBilin_eq`, `TauCeti.AlgebraicGeometry.floor_smul_eq_sub_roundUp`, `TauCeti.AlgebraicGeometry.sub_roundUp_nonneg_and_le_floor`: fixed-part ceiling absorption and floor–ceiling Zariski duality on `RealWeilDivisor` and `WeilDivisor`.

**Literature-linked results**

- *theorem, close match* — Proves uniqueness, nef-part maximality, negative-part minimality, orthogonality, scaling, and round-up/floor properties of Zariski decompositions. (73 declarations; Zariski 1962)

**Sources**: [Bădescu 2001](https://doi.org/10.1007/978-1-4757-3512-3), *Algebraic Surfaces*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Zariski 1962](https://doi.org/10.2307/1970376), *The Theorem of Riemann-Roch for High Multiples of an Effective Divisor on an Algebraic Surface*


### Bădescu's Iterative Existence, Automatic `ℚ`-Rationality, and Blowup Witnesses

`PaperLib.AlgebraicGeometry.MinimalModelProgram.ZariskiDecomposition.Existence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/MinimalModelProgram/ZariskiDecomposition/Existence.lean) · 26 public theorems · 2 definitions · 667 lines

This module proves existence and uniqueness of relative and orthogonal global Fujita–Zariski decompositions on finite negative-definite subsets via Bădescu's upward iteration, establishes scalar-extension invariance and automatic `ℚ`-rationality of real Zariski decompositions for `RatWeilDivisor`s via Schur-complement transfer of negative definiteness and principal-submatrix uniqueness, and exhibits explicit blowup separation and `[Nontrivial]` witnesses on `Fin 2`.

**Main declarations**

- `Matrix.existsUnique_isRelZariskiDecomp_finset`, `Matrix.existsUnique_isZariskiDecomp_of_orthogonal`, `Matrix.existsUnique_isZariskiDecomp_of_finite`: Bădescu's upward iterative existence and uniqueness of relative and global Zariski decompositions.
- `Matrix.isBilinNefOn_mapRange_iff`, `Matrix.isBilinNef_mapRange_iff`, `Matrix.isNegDefOn_map_iff`, `Matrix.isZariskiDecomp_mapRange_iff`, `Matrix.exists_isZariskiDecomp_mapRange_iff`, `Matrix.eq_mapRange_of_isZariskiDecomp`: scalar-extension invariance and descent of Zariski decompositions along strictly monotone ordered-field homomorphisms.
- `AlgebraicGeometry.isZariskiDecomp_toRealWeilDivisor_iff`, `AlgebraicGeometry.exists_isZariskiDecomp_toReal_iff`, `AlgebraicGeometry.eq_toRealWeilDivisor_of_isZariskiDecomp`: automatic `ℚ`-rationality of real Zariski decompositions on `RatWeilDivisor` and `RealWeilDivisor`.
- `Matrix.blowupZariskiDivisor`, `Matrix.blowupNoZariskiDivisor`, `Matrix.isZariskiDecomp_blowupHyperbolic`, `Matrix.unique_isZariskiDecomp_blowupHyperbolic`, `Matrix.not_exists_isZariskiDecomp_blowupHyperbolic`, `Matrix.exists_isBilinNef_and_not_isBilinNef_rat`, `Matrix.exists_isBilinNef_and_not_isBilinNef_real`, `Matrix.exists_isZariskiDecomp_and_not_exists_rat`, `Matrix.exists_isZariskiDecomp_and_not_exists_real`, `Matrix.exists_isRelZariskiDecomp_and_not_rat`: explicit blowup separation and `[Nontrivial]` witnesses on `Fin 2`.

**Literature-linked results**

- *theorem, close match* — Establishes existence and uniqueness of Zariski decompositions on finite negative-definite curve sets, equivalence between Q- and R-Zariski decompositions, and hyperbolic blowup existence/non-existence witnesses. (26 declarations; Zariski 1962)

**Sources**: [Bădescu 2001](https://doi.org/10.1007/978-1-4757-3512-3), *Algebraic Surfaces*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Zariski 1962](https://doi.org/10.2307/1970376), *The Theorem of Riemann-Roch for High Multiples of an Effective Divisor on an Algebraic Surface*


