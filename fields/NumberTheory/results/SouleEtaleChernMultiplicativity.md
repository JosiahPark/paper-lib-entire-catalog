# Soule Etale Chern Multiplicativity

Area `PaperLib.NumberTheory.SouleEtaleChernMultiplicativity` of DeepMind's PaperLib: 8 modules, 278 public theorems, 95 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EvenTateCohomology` | 29 | Even-Degree Graded Commutative Tate Cohomology Rings and Splitting Chern Classes |
| `GaloisChernTransfer` | 24 | Galois Restriction, Norm Corestriction, and Projection Formulas on Mod-$m$ Tate Twists |
| `GeneralLinearChern` | 31 | $\mathrm{GL}_N$ Étale Chern Classes, $B\mathrm{GL}_N$ Pullbacks, and Projective Bundles |
| `PadicTateCohomology` | 33 | $p$-Adic Inverse-Limit Tate Cohomology and Splitting Chern Classes |
| `SouleChernCharacter` | 24 | Soulé's Rational and $p$-Adic Étale Chern Character, Adams Eigenweights, and $S$-Unit Bounds |
| `StableSouleMaps` | 47 | Stable Soulé Chern Maps on $K_0$, $K_1$, $K_2^{\mathrm{M}}$, and Unramified Kummer Cohomology |
| `TateTwistCohomology` | 47 | Mod-$m$ Tate Twists, Galois Cup Rings, and Kummer / $\mathrm{GL}_n$ First Chern Classes |
| `WhitneySumMultiplicativity` | 43 | Soulé Étale Chern Multiplicativity: Block-Diagonal Matrices and Integral Newton Identities |

### Even-Degree Graded Commutative Tate Cohomology Rings and Splitting Chern Classes

`PaperLib.NumberTheory.SouleEtaleChernMultiplicativity.EvenTateCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SouleEtaleChernMultiplicativity/EvenTateCohomology.lean) · 29 public theorems · 11 definitions · 1,059 lines

This module constructs the even-degree graded commutative cup-product rings on mod-$m$ Galois cohomology and $p$-adic inverse-limit Tate cohomology together with graded splitting-principle Chern classes and Whitney sum multiplicativity under standard Lean axioms, building on `PadicTateCohomology`:

1. **Even-degree graded commutativity via cyclic roots of unity**: `modMTateTwistMulPairing_swap` and `modMTateTwistMulPairing_cup_even_comm`, showing that because $\mu_m(F^{\mathrm{s}})$ is cyclic for $m \ne 0$, cup products in even degrees $2i$ with twist $i$ are strictly graded-commutative, endowing `EvenModMGaloisCohomologyRing F m` and `EvenPadicTateCohomologyRing F p` with `DirectSum.GCommRing` structures and level-$r$ graded ring projections `evenPadicTateProjRingHom`.
2. **Graded and $p$-adic splitting-principle Chern classes**: `gradedSplittingChernClass`, `modMGaloisSplittingChernClass`, `padicTateSplittingChernClass`, `padicTateSplittingChernClass_proj`, `modMGaloisSplittingChernClass_whitneySum`, and `padicTateSplittingChernClass_whitneySum`.
3. **Non-vacuity witness** over $\mathbb{Q}$.

**Public declarations** (extracted from source; the module docstring lists none)

`modMTateTwistMulPairing_swap`, `modMTateTwistMulPairing_cup_even_comm`, `EvenModMTateGrade`, `val_zero`, `val_add`, `val_neg`, `val_sub`, `val_nsmul`, `val_zsmul`, `EvenModMGaloisCohomologyRing`, `evenOneVal`, `evenMulVal`, `EvenPadicTateGrade`, `val_zero`, `val_add`, `val_neg`, `val_sub`, `val_nsmul`, `val_zsmul`, `EvenPadicTateCohomologyRing`, `evenPadicTateProjRingHom`, `evenPadicTateProjRingHom_of`, `gradedSplittingChernClass`, `directSum_of_gradedSplittingChernClass`, `gradedSplittingChernClass_zero`, `gradedSplittingChernClass_eq_zero_of_lt`, `gradedSplittingChernClass_whitneySum`, `modMGaloisSplittingChernClass`, `directSum_of_modMGaloisSplittingChernClass`, `modMGaloisSplittingChernClass_zero`, `modMGaloisSplittingChernClass_eq_zero_of_lt`, `modMGaloisSplittingChernClass_whitneySum`, `padicTateSplittingChernClass`, `directSum_of_padicTateSplittingChernClass`, `padicTateSplittingChernClass_zero`, `padicTateSplittingChernClass_eq_zero_of_lt`, `padicTateSplittingChernClass_proj`, `padicTateSplittingChernClass_whitneySum`, `evenPadicTateCohomologyRing_nontrivial`

**Literature-linked results**

- *theorem, close match* — Proves strict commutativity of even-degree Tate-twisted cup products and Whitney sum multiplicativity for splitting Chern classes. (29 declarations; Dwyer & Friedlander 1985; Friedlander 1980; Soulé 1982)

**Sources**: [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Dwyer & Friedlander 1985](https://doi.org/10.1090/s0002-9947-1985-0805962-2), *Algebraic and Etale K-Theory*; [Friedlander 1980](https://doi.org/10.1007/bf01405150), *Etale K-theory I: Connections with etale cohomology and algebraic vector bundles*; [Soulé 1982](https://doi.org/10.1007/bfb0062180), *Operations on etale K-theory. Applications*


### Galois Restriction, Norm Corestriction, and Projection Formulas on Mod-$m$ Tate Twists

`PaperLib.NumberTheory.SouleEtaleChernMultiplicativity.GaloisChernTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SouleEtaleChernMultiplicativity/GaloisChernTransfer.lean) · 24 public theorems · 13 definitions · 1,438 lines

This module develops functorial Galois transfer operations and projection formulas for `ModMTateTwist` and Kummer / $\mathrm{GL}_n$ first Chern classes under standard Lean axioms, building on `PaperLib.NumberTheory.SouleEtaleChernMultiplicativity.TateTwistCohomology`:

1. **Tate-twist coefficient equivalence across field embeddings**: `modMTateTwistCoeffEquiv` identifying $\mu_m(F^{\mathrm{s}})^{\otimes n} \simeq_+ \mu_m(L^{\mathrm{s}})^{\otimes n}$ equivariantly along $G_L \simeq \mathrm{Gal}(F^{\mathrm{s}} / \sigma(L))$ and preserving `modMTateTwistMulPairing`.
2. **Degree-$1$ Kummer restriction, norm corestriction, and $\mathrm{GL}_n$ transfer**: `modMTateTwistH1AddEquiv`, `modMTateTwistKummerRes`, `modMTateTwistKummerCor`, `kummerFirstChern_res`, `glFirstChern_res`, `kummerFirstChern_cor_norm`, and `glFirstChern_cor_norm`.
3. **General-twist transfer, coefficient naturality, and $(a, b)$ projection formula**: `modMTateTwistRes1`, `modMTateTwistCor1`, `modMTateTwistCor2`, their naturality laws (`modMTateTwistRes1_coeffMap`, `modMTateTwistCor1_coeffMap`, `modMTateTwistCor2_coeffMap`), the $(a, b)$ projection formula `modMTateTwistCup_projection11`, and the $(1, 1)$ Kummer projection laws `kummerCup_projection11` and `kummerCup_projection11_kummerFirstChern`.
4. **Non-vacuity witnesses** over $\mathbb{Q}$ and the quadratic cyclotomic field $\mathbb{Q}(\zeta_4)$.

**Public declarations** (extracted from source; the module docstring lists none)

`modMTateTwistCoeffEquiv`, `modMTateTwistCoeffEquiv_smul_tprod`, `modMTateTwistCoeffEquiv_symm_smul_tprod`, `modMTateTwistCoeffEquiv_galois_smul`, `modMTateTwistCoeffEquiv_symm_galois_smul`, `modMTateTwistCoeffEquiv_mulPairing`, `modMTateTwistCoeffEquiv_symm_mulPairing`, `modMTateTwistCoeffEquiv_one_eq`, `modMTateTwistCoeffEquiv_symm_one_eq`, `modMTateTwistH1AddEquiv`, `modMTateTwistH1AddEquiv_kummerMap`, `modMTateTwistKummerRes`, `modMTateTwistKummerCor`, `modMTateTwistKummerRes_apply`, `modMTateTwistKummerCor_apply`, `kummerFirstChern_res`, `glFirstChern_res`, `kummerFirstChern_cor_norm`, `glFirstChern_cor_norm`, `modMTateTwistRes1`, `modMTateTwistCor1`, `modMTateTwistCor2`, `modMTateTwistRes1_one_eq`, `modMTateTwistCor1_one_eq`, `modMTateTwistRes1_coeffMap`, `modMTateTwistCor1_coeffMap`, `modMTateTwistCor2_coeffMap`, `modMTateTwistCup_projection11`, `kummerCup_projection11`, `kummerCup_projection11_kummerFirstChern`, `kummerFirstChern_transfer_cyclotomic4_witness`

**Literature-linked results**

- *theorem, close match* — Proves restriction-corestriction functoriality, cup-product projection formulas, and compatibility with Kummer and GL_n first Chern classes. (24 declarations; Dwyer & Friedlander 1985; Soulé 1982)

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Dwyer & Friedlander 1985](https://doi.org/10.1090/s0002-9947-1985-0805962-2), *Algebraic and Etale K-Theory*; [Soulé 1982](https://doi.org/10.1007/bfb0062180), *Operations on etale K-theory. Applications*


### $\mathrm{GL}_N$ Étale Chern Classes, $B\mathrm{GL}_N$ Pullbacks, and Projective Bundles

`PaperLib.NumberTheory.SouleEtaleChernMultiplicativity.GeneralLinearChern` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SouleEtaleChernMultiplicativity/GeneralLinearChern.lean) · 31 public theorems · 15 definitions · 642 lines

This module develops classifying-space pullbacks, projective-bundle Grothendieck relations, $p$-adic $\mathrm{GL}_N$ étale Chern class compatibilities, and small-étale scheme Kummer Chern classes under standard Lean axioms, building on `EvenTateCohomology` and `PaperLib.AlgebraicGeometry.Sites.Kummer`:

1. **Projective-bundle Grothendieck Chern polynomial and relations**: `grothendieckChernRelPoly`, `grothendieckChernRelPoly_monic`, `grothendieckBundleRing`, `grothendieckBundleGenerator`, `grothendieckBundleRelation`, the splitting factorization `grothendieckChernRelPoly_eq_prod_X_sub_C`, and specializations `evenModMGrothendieckPoly` / `evenPadicGrothendieckPoly` compatible with `evenPadicTateProjRingHom`.
2. **$B\mathrm{GL}_N$ classifying spaces, diagonal tori, and group cohomology pullbacks**: `bglClassifyingSpace`, `bTorusClassifyingSpace`, `diagTorGLHom`, `stabilizeGLHom`, `blockDiagGLHom`, `glConjHom`, `bglSingularCohomologyPullback`, naturality with `groupCohomology.map`, stabilization composition laws, and block-diagonal vs diagonal torus compatibility.
3. **Split / diagonal-representation Chern classes and $p$-adic projective compatibility**: stabilization (`glPadicFirstChern_stabilizeGL`), block-diagonal multiplicativity, conjugation invariance, trivial-line stabilization (`padicTateSplittingChernClass_snoc_zero`), and `padicTateCohomologyProj` compatibility for higher splitting classes.
4. **Scheme small-étale Kummer first Chern classes**: `schemeDetToAdditive`, `schemeKummerFirstChern`, and `schemePicFirstChern` ($H_{\mathrm{ét}}^1(S, \mathbb{G}_m) \to H_{\mathrm{ét}}^2(S, \mu_m)$).
5. **Non-vacuity and sharpness witnesses** over $\mathbb{Z}$, $\mathbb{Q}$, $\mathrm{Spec}\,\mathbb{Q}$, and $\mathbb{F}_p(t)$.

**Public declarations** (extracted from source; the module docstring lists none)

`grothendieckChernRelPoly`, `grothendieckChernRelPoly_def`, `grothendieckChernRelPoly_monic`, `natDegree_grothendieckChernRelPoly`, `map_grothendieckChernRelPoly`, `grothendieckChernRelPoly_eq_prod_X_sub_C`, `grothendieckChernRelPoly_eval_root`, `grothendieckBundleRing`, `grothendieckBundleGenerator`, `grothendieckBundleRelation`, `evenModMGrothendieckPoly`, `evenPadicGrothendieckPoly`, `evenPadicGrothendieckPoly_map_proj`, `evenPadicGrothendieckPoly_eval_root`, `bglClassifyingSpace`, `bTorusClassifyingSpace`, `diagTorGLHom`, `diagTorGLHom_apply`, `stabilizeGLHom`, `blockDiagGLHom`, `blockDiagGLHom_apply`, `glConjHom`, `glConjHom_apply`, `bglSingularCohomologyPullback`, `bglSingularPullback_iso_groupCohomology`, `bgl_stabilizeGL_classifyingSpaceMap_comp`, `bgl_stabilizeGL_pullback_comp`, `bgl_diagGL_blockDiag_classifyingSpaceMap`, `glPadicFirstChern_stabilizeGL`, `glPadicFirstChern_blockDiag`, `glPadicFirstChern_diagGL`, `glPadicFirstChern_conj`, `padicTateSplittingChernClass_snoc_zero`, `padicTateSplittingChernClass_proj_compat`, `schemeDetToAdditive`, `schemeDetToAdditive_apply`, `schemeKummerFirstChern`, `schemeKummerFirstChern_def`, `schemeKummerFirstChern_stabilizeGL`, `schemeKummerFirstChern_eq_one_iff` …

**Literature-linked results**

- *theorem, close match* — Establishes projective-bundle Grothendieck relations, splitting factorizations, and p-adic compatibility of GL_N étale Chern classes. (31 declarations; Friedlander 1980; Dwyer & Friedlander 1985; Soulé 1982)

**Sources**: [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Hirzebruch 1966](https://doi.org/10.1007/978-3-662-30697-0), *Topological Methods in Algebraic Geometry*; [Friedlander 1980](https://doi.org/10.1007/bf01405150), *Etale K-theory I: Connections with etale cohomology and algebraic vector bundles*; [Dwyer & Friedlander 1985](https://doi.org/10.1090/s0002-9947-1985-0805962-2), *Algebraic and Etale K-Theory*; [Soulé 1982](https://doi.org/10.1007/bfb0062180), *Operations on etale K-theory. Applications*


### $p$-Adic Inverse-Limit Tate Cohomology and Splitting Chern Classes

`PaperLib.NumberTheory.SouleEtaleChernMultiplicativity.PadicTateCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SouleEtaleChernMultiplicativity/PadicTateCohomology.lean) · 33 public theorems · 13 definitions · 963 lines

This module develops $p$-adic continuous Tate cohomology projective systems, projective-system Chern-class compatibility over commutative semirings, degree-$0$ cohomology ring projections, and $p$-adic Kummer / $\mathrm{GL}_N$ first Chern classes under standard Lean axioms, building on `TateTwistCohomology` and `WhitneySumMultiplicativity`:

1. **$p$-adic inverse-limit Tate cohomology systems**: `modMTateTwistPowTransition` ($\mu_{p^s}^{\otimes n} \to_{[G_F]} \mu_{p^r}^{\otimes n}$ for $r \le s$), `padicTateCohomologyProj`, `PadicTateCohomologyClass F p n k`, `projHom`, and levelwise cup product `padicTateCohomologyCup`.
2. **Projective-system compatibility and degree-$0$ ring structure**: `chernClass_projectiveSystem_compat`, `chernClass_zmodPow_compat`, `modMTateTwistH0EquivZMod`, `instCommRingPadicTateCohomologyClassDegZero`, the degree-$0$ ring projection `PadicTateCohomologyClass.projRingHom`, and `chernClass_padicTate_proj`.
3. **$p$-adic Kummer and $\mathrm{GL}_N$ first Chern classes**: `kummerPadicFirstChern`, `glPadicFirstChern`, `glPadicFirstChern_proj_compat`, `kummerPadicFirstChern_eq_one_iff`, `kummerPadicFirstChern_proj_surjective`, and `padicTateH1_existsUnique_powerClassLimit`.
4. **Non-vacuity witnesses** over $\mathbb{Q}$.

**Public declarations** (extracted from source; the module docstring lists none)

`modMTateTwistPowTransition`, `modMTateTwistPowTransition_hom_smul_tprod`, `padicTateCohomologyProj`, `padicTateCohomologyProj_def`, `modMTateTwistPowTransition_refl`, `modMTateTwistPowTransition_comp`, `padicTateCohomologyProj_refl`, `padicTateCohomologyProj_comp`, `modMTateTwistPowTransition_mulPairing`, `padicTateCohomologyProj_mulPairing`, `PadicTateCohomologyClass`, `ext`, `projHom`, `projHom_apply`, `proj_zero`, `proj_add`, `proj_neg`, `proj_sub`, `proj_nsmul`, `proj_zsmul`, `padicTateCohomologyCup`, `padicTateCohomologyCup_proj`, `chernClass_projectiveSystem_compat`, `chernClass_zmodPow_compat`, `modMTateTwistH0EquivZMod`, `modMTateTwistH0EquivZMod_degreeZeroClass`, `modMTateTwistH0EquivZMod_cup`, `PadicTateCohomologyClass.projRingHom`, `PadicTateCohomologyClass.projRingHom_compat`, `chernClass_padicTate_proj`, `kummerPadicFirstChern`, `kummerPadicFirstChern_proj`, `kummerPadicFirstChern_eq_one_iff`, `kummerPadicFirstChern_proj_surjective`, `padicTateH1_existsUnique_powerClassLimit`, `glPadicFirstChern`, `glPadicFirstChern_def`, `glPadicFirstChern_proj`, `glPadicFirstChern_proj_compat`, `glPadicFirstChern_stabilizeGL_eq` …

**Literature-linked results**

- *theorem, close match* — Proves projective-system functoriality, cup-product compatibility, and determinant compatibility of p-adic Tate-cohomology Chern classes. (33 declarations; Dwyer & Friedlander 1985; Soulé 1982; Friedlander 1980)

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Dwyer & Friedlander 1985](https://doi.org/10.1090/s0002-9947-1985-0805962-2), *Algebraic and Etale K-Theory*; [Soulé 1982](https://doi.org/10.1007/bfb0062180), *Operations on etale K-theory. Applications*; [Friedlander 1980](https://doi.org/10.1007/bf01405150), *Etale K-theory I: Connections with etale cohomology and algebraic vector bundles*


### Soulé's Rational and $p$-Adic Étale Chern Character, Adams Eigenweights, and $S$-Unit Bounds

`PaperLib.NumberTheory.SouleEtaleChernMultiplicativity.SouleChernCharacter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SouleEtaleChernMultiplicativity/SouleChernCharacter.lean) · 24 public theorems · 6 definitions · 747 lines

This module establishes the Soulé étale Chern character theory, fraction-field low-degree rigidity, Soulé Serre-$\mathcal{S}_d$ base-change isomorphisms, Adams eigenweight scaling, $p$-adic cyclotomic twist equivariance, and number-field $S$-unit Kummer rank bounds under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.NumberTheory.SouleEtaleChernMultiplicativity.souleChernCharacter`: universal $k$-th Soulé Chern character $(k!)^{-1} s_k(c_1, \dots, c_n)$ when $k!$ is invertible.
- `PaperLib.NumberTheory.SouleEtaleChernMultiplicativity.souleModSerreRationalEquiv`: rational $\mathbb{Q}$-algebra base-change isomorphism for Soulé Serre-$\mathcal{S}_d$ maps.
- `PaperLib.NumberTheory.SouleEtaleChernMultiplicativity.adamsEigenweightSpace`: weight-$i$ Adams eigenspace $\{y \in R \mid \forall k \ge 1,\ \psi^k(y) = k^i y\}$ in a pre-$\lambda$-ring.
- `PaperLib.NumberTheory.SouleEtaleChernMultiplicativity.modMTateTwistPowerEndo`: $G_F$-equivariant $k$-th power endomorphism on $\mu_m^{\otimes n}$.
- `PaperLib.NumberTheory.SouleEtaleChernMultiplicativity.cyclotomicTwistRep`: $p$-adic cyclotomic twist representation $A(i)$ via $\chi_{\mathrm{cyc}, p}^i$.

**Main results**

- `souleChernCharacter_eq_chernChar`, `souleChernCharacter_snoc_zero`, `souleChernCharacter_blockDiag`: rational comparison, stabilization invariance, and block additivity.
- `souleLowDegreeSystemCompat`, `souleLowDegreeSystem_unique`: fraction-field compatibility and rigidity of the low-degree Soulé Chern maps on $K_0(R)$, $K_1(F)$, and $K_2^{\mathrm{M}}(F)$ for an integral principal ideal domain $R$ with fraction field $F = \mathrm{Frac}(R)$.
- `isUnit_two_mul_factorial_padicInt`, `souleModSerreEquiv_of_chernClassEquiv`, `souleModSerreTorsionEquiv`: $p$-adic bounded-torsion Serre-$\mathcal{S}_d$ isomorphisms for $p > 2d$.
- `adamsEigenweightChernClass`, `souleChernCharacter_adamsScale`, `mul_mem_adamsEigenweightSpace`, `souleAdamsEigenweightEquivariance`: Adams eigenweight and cyclotomic twist equivariance.
- `souleSUnitKummerKer`, `souleSUnitKummerSurjective`, `souleSUnitRankBound`: exact $S$-unit Kummer kernel, class-group surjectivity, and finiteness bounds.

**Sources**: [Soulé 1979](https://zbmath.org/?q=an%3A0437.12008), *K-theorie des anneaux d'entiers de corps de nombres et cohomologie etale*; [Grothendieck 1958](https://doi.org/10.24033/bsmf.1501), *La théorie des classes de Chern*; [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*


### Stable Soulé Chern Maps on $K_0$, $K_1$, $K_2^{\mathrm{M}}$, and Unramified Kummer Cohomology

`PaperLib.NumberTheory.SouleEtaleChernMultiplicativity.StableSouleMaps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SouleEtaleChernMultiplicativity/StableSouleMaps.lean) · 47 public theorems · 19 definitions · 1,095 lines

This module constructs the stabilized algebraic $K$-theory Soulé Chern maps (both at finite level $m$ and in the $p$-adic inverse limit) together with factorial-cleared integral Newton Chern characters, Soulé Serre-class base-change isomorphisms, DVR tame-residue compatibilities, and unramified $S$-unit Kummer cohomology classes under standard Lean axioms:

1. **Degree-$0$ Soulé Chern / rank map on $K_0(R)$**: `souleK0RankHom`, `souleK0FinrankEquiv`, and `souleK0RankClass` on `TauCeti.ExactK0 (TauCeti.finiteProjectiveModulesExactStructure R)`.
2. **Stabilized degree-$1$ and degree-$2$ Soulé Chern maps on $K_1(F)$ and $K_2^{\mathrm{M}}(F)$**:
- Field determinant isomorphism `souleK1FieldDetEquiv : K₁(F) ≃* Fˣ`, Kummer isomorphism `souleK1ChernEquiv : K₁(F)/K₁(F)^m ≃* H¹_cont(G_F, μ_m^{⊗ 1})`, mod-$m$ classes `souleK1ChernClass`, `souleK1ChernAddHom`, `souleK1ChernClass_surjective`, `souleK1ChernClass_eq_one_iff_det_pow`, `souleK1DetEquiv`, `souleK1CupPairing`, and `souleMilnorK2ChernClass` (factoring through Tate's Steinberg vanishing).
- Compatible $p$-adic inverse-limit lifts `soulePadicK1ChernClass`, `soulePadicMilnorK2ChernClass`, and uniqueness `soulePadicMilnorK2ChernClass_unique`.
- DVR tame-residue compatibility (`souleTameResidueChern`, `souleMilnorK2_tameHom_map_eq_one`, `souleMilnorK2_tameHom_sUnit_eq_one`).
3. **Factorial clearing, Soulé Serre-class base change, and unramified $S$-unit Kummer classes**:
- `souleFactorialNewtonPoly` and `souleFactorialClearedChernChar` computing $k!\,\mathrm{ch}_k(x)$ integrally without denominators.
- `souleModSerreBaseChangeEquiv` and `isUnit_toddDenominator_and_factorial_of_soule`.
- `souleUnramifiedKummerClass`, `souleUnramifiedSUnitChern`, and `souleUnramifiedSUnitChern_finite_range`.
4. **Non-vacuity and sharpness witnesses** over $\mathbb{Z}$, $\mathbb{Q}$, $\mathbb{F}_7$, $\mathbb{F}_p$, and $\mathbb{F}_p(t)$.

**Public declarations** (extracted from source; the module docstring lists none)

`souleK0RankHom`, `souleK0RankHom_of`, `souleK0RankHom_regular`, `souleK0_eq_rank_smul_regular`, `souleK0FinrankEquiv`, `souleK0RankClass`, `souleK0RankClass_of`, `souleK0RankClass_regular`, `souleK1ChernClass`, `souleK1ChernAddHom`, `souleK1ChernAddHom_apply`, `souleK1ChernClass_mk`, `souleK1ChernClass_ofUnits`, `souleK1DetEquiv`, `souleK1ChernClass_blockDiag`, `souleK1ChernClass_perm`, `souleK1_specialAlgebraicK1_eq_bot`, `souleK1_det_injective`, `souleK1FieldDetEquiv`, `souleK1FieldDetEquiv_apply`, `souleK1FieldDetEquiv_symm_apply`, `souleK1ChernClass_surjective`, `souleK1ChernClass_eq_one_iff_det_pow`, `souleK1ChernClass_eq_one_iff`, `souleK1ChernEquiv`, `souleK1ChernEquiv_mk`, `souleK1CupPairing`, `souleK1CupPairing_apply`, `souleMilnorK2ChernClass`, `souleMilnorK2ChernClass_symbol₂`, `souleK1CupPairing_ofUnits`, `soulePadicK1ChernClass`, `soulePadicK1ChernClass_proj`, `soulePadicK1DetEquiv`, `soulePadicMilnorK2ChernClass`, `soulePadicMilnorK2ChernClass_symbol₂`, `soulePadicMilnorK2ChernClass_proj`, `soulePadicMilnorK2ChernClass_unique`, `soulePadicMilnorK2ChernClass_unique_of_proj`, `souleFactorialNewtonPoly` …

**Literature-linked results**

- *theorem, close match* — Proves rank, determinant, and Steinberg symbol compatibilities, DVR tame-residue exactness, and p-adic inverse-limit coherence of stable Soulé Chern maps. (47 declarations; Dwyer & Friedlander 1985; Soulé 1982; Friedlander 1980)

**Sources**: [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Milnor 1972](https://doi.org/10.1515/9781400881796), *Introduction to Algebraic K-Theory*; [Dwyer & Friedlander 1985](https://doi.org/10.1090/s0002-9947-1985-0805962-2), *Algebraic and Etale K-Theory*; [Soulé 1982](https://doi.org/10.1007/bfb0062180), *Operations on etale K-theory. Applications*; [Friedlander 1980](https://doi.org/10.1007/bf01405150), *Etale K-theory I: Connections with etale cohomology and algebraic vector bundles*


### Mod-$m$ Tate Twists, Galois Cup Rings, and Kummer / $\mathrm{GL}_n$ First Chern Classes

`PaperLib.NumberTheory.SouleEtaleChernMultiplicativity.TateTwistCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SouleEtaleChernMultiplicativity/TateTwistCohomology.lean) · 47 public theorems · 16 definitions · 849 lines

This module develops the mod-$m$ Galois and $\mathrm{GL}_n$ first Chern class foundations for Soulé's étale Chern character under standard Lean axioms, building on `Mathlib` and `TauCeti`:

1. **Nominal mod-$m$ Tate twists and graded Galois cohomology ring**: `ModMTateTwist F m n` ($\mu_m^{\otimes n}$ over $\mathbb{Z}/m\mathbb{Z}$), `modMTateTwistRep`, `modMTateTwistZeroAddEquiv`, `modMTateTwistOneAddEquiv`, `modMTateTwistOneIso`, `modMTateTwistMulPairing`, and `ModMGaloisCohomologyRing F m` (`DirectSum.GRing`).
2. **Kummer and general-linear first Chern classes**: `kummerFirstChern`, exact Kummer isomorphism `kummerFirstChernEquiv` (`kummerFirstChern_eq_one_iff`, `kummerFirstChern_surjective`), Tate's Steinberg relation `kummerFirstChern_cup_steinberg_zero` and `kummerFirstChern_steinberg_one_sub`, and `glFirstChern` (`glFirstChern_scalar`, `glFirstChern_stabilizeGL`, `glFirstChern_diagGL`).
3. **Non-vacuity and characteristic-$p$ sharpness witnesses** over $\mathbb{Q}$ and $\mathbb{F}_p(t)$.

**Public declarations** (extracted from source; the module docstring lists none)

`locallyCompact_absoluteGaloisGroup`, `ModMTateTwist`, `toTensor_zero`, `toTensor_add`, `toTensor_neg`, `toTensor_sub`, `toTensor_nsmul`, `toTensor_zsmul`, `toTensor_smul`, `tprod`, `toTensor_tprod`, `induction_on`, `toTensorLinearEquiv`, `toTensorLinearEquiv_apply`, `toTensorLinearEquiv_symm_apply`, `modMTateTwist_smul_tprod`, `nsmul_modMTateTwist_eq_zero`, `modMTateTwistRep`, `modMTateTwist_zero_smul`, `modMTateTwistZeroAddEquiv`, `modMTateTwistZeroAddEquiv_tprod`, `modMTateTwistZeroAddEquiv_smul`, `modMTateTwistZeroAddEquiv_symm_apply`, `modMTateTwistOneAddEquiv`, `modMTateTwistOneAddEquiv_tprod`, `modMTateTwistOneAddEquiv_symm_apply`, `modMTateTwistOneAddEquiv_smul_zmod`, `modMTateTwistOneAddEquiv_symm_smul_zmod`, `modMTateTwistOneAddEquiv_smul`, `modMTateTwistOneIso`, `modMTateTwistOneIso_hom_hom_apply`, `modMTateTwistOneIso_inv_hom_apply`, `modMTateTwistMulBiadd`, `modMTateTwistMulBiadd_smul`, `modMTateTwistMulPairing`, `modMTateTwistMulPairing_eq`, `modMTateTwistMulBiadd_apply`, `modMTateTwistMulPairing_bil_toTensor`, `modMTateTwistMulPairing_bil_tprod`, `modMTateTwistMulPairing_bil_smul_tprod` …

**Literature-linked results**

- *theorem, close match* — Establishes graded ring laws on mod-m Tate-twisted Galois cohomology and determinant functoriality of GL_n Kummer first Chern classes. (47 declarations; Dwyer & Friedlander 1985; Friedlander 1980)

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Dwyer & Friedlander 1985](https://doi.org/10.1090/s0002-9947-1985-0805962-2), *Algebraic and Etale K-Theory*; [Friedlander 1980](https://doi.org/10.1007/bf01405150), *Etale K-theory I: Connections with etale cohomology and algebraic vector bundles*


### Soulé Étale Chern Multiplicativity: Block-Diagonal Matrices and Integral Newton Identities

`PaperLib.NumberTheory.SouleEtaleChernMultiplicativity.WhitneySumMultiplicativity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SouleEtaleChernMultiplicativity/WhitneySumMultiplicativity.lean) · 43 public theorems · 2 definitions · 883 lines

This module develops the block-diagonal and permutation matrix laws on `GL (Fin n) R` and `TauCeti.AlgebraicK1 R`, concatenated `Fin (m + n)` Whitney sum multiplicativity, universal integral Newton power-sum identities over arbitrary commutative rings `R` (with zero denominators), dual parity cancellation, and non-vacuity/sharpness witnesses under standard Lean axioms.

**Main declarations**

- **Block-diagonal and permutation matrices on `GL (Fin n) R` and `TauCeti.AlgebraicK1 R`**:
- `NumberTheory.SouleEtaleChernMultiplicativity.blockDiagGL`, `coe_blockDiagGL`, `blockDiagGL_one`, `blockDiagGL_mul`, `mk_blockDiagGL`, `det_blockDiagGL`
- `NumberTheory.SouleEtaleChernMultiplicativity.mk_permMatrixGL`, `det_permMatrixGL`
- **Concatenated `Fin (m + n)` Whitney sum & formal Chern polynomial**:
- `NumberTheory.SouleEtaleChernMultiplicativity.formalChernPoly`, `formalChernPoly_def`, `formalChernPoly_coeff_zero`, `formalChernPoly_coeff_succ`, `formalChernPoly_coeff_of_gt`, `formalChernPoly_chernClass`
- `totalChernPoly_blockDiag_fin`, `chernClass_blockDiag_fin`, `formalChernPoly_blockDiag_roots`, `chernCharPow_blockDiag_fin`, `chernChar_blockDiag_fin`
- **Integral Girard–Newton recurrence, additivity, binomial tensor law, and dual cancellation**:
- `girardNewtonRecurrence`, `girardNewtonRecurrence_sub_eq_zero`, `girardNewtonRecurrence_mvPolynomial`, `girardNewtonRecurrence_eval`
- `newtonEval_eq_chernCharPow`, `newtonEval_blockDiag_add`, `newtonEval_tensorRoots_eq`
- `chernCharPow_tensorRoots_of_concentrated`, `newtonEval_tensorRoots_of_concentrated`, `chernCharPow_tensorRoots_of_vanishing_lt`, `newtonEval_tensorRoots_of_vanishing_lt`, `chernCharPow_tensorRoots_of_pos_concentrated`, `newtonEval_tensorRoots_of_pos_concentrated`
- `totalChernPoly_mul_dual`, `chernClass_sumElim_neg_even`, `factorial_mul_chernChar_eq_newton`
- **Non-vacuity and sharpness witnesses**:
- `whitney_blockDiag_nontrivial_int`, `chernChar_tensorRoots_nontrivial_rat`, `newton_tensor_binomial_int_witness`, `concentrated_tensor_nontrivial_witness`, `vanishing_tail_factorial_sharp_rat`

**Literature-linked results**

- *theorem, close match* — Proves block-diagonal and permutation laws in GL_n and K_1, Whitney sum multiplicativity, and denominator-free integral Newton power-sum identities. (43 declarations; Weibel 2013; Soulé 1982)

**Sources**: [Hirzebruch 1966](https://doi.org/10.1007/978-3-662-30697-0), *Topological Methods in Algebraic Geometry*; [Milnor 1972](https://doi.org/10.1515/9781400881796), *Introduction to Algebraic K-Theory*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Soulé 1982](https://doi.org/10.1007/bfb0062180), *Operations on etale K-theory. Applications*


