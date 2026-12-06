# Positivity

Area `PaperLib.AlgebraicGeometry.Positivity` of DeepMind's PaperLib: 21 modules, 926 public theorems, 190 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AmpleModulo` | 65 | Ample Modulo a Subset, General Type, and the Bombieri--Lang Conjecture |
| `AsymptoticCohomology` | 36 | Asymptotic Cohomology Functions, Asymptotic Riemann–Roch, and Projective Space |
| `AsymptoticMorse` | 54 | Asymptotic Holomorphic Morse Sums, Perturbation Invariance, and Serre Duality |
| `BaseLocus` | 82 | Base Loci, Noetherian Stabilization, and Augmented and Diminished Base Loci |
| `ComplexVanishing/BergmanKernelExpansion` | 53 | Bergman Kernel Asymptotic Expansion |
| `ComplexVanishing/KawamataViehweg` | 46 | Big & Nef `ℚ`-Divisors, Kodaira Decomposition, Perturbed Metrics, and `L²` Extension |
| `ComplexVanishing/LogJetExtension` | 25 | $L^2$-Norm-Controlled Holomorphic Jet Extension from Log-Canonical Centers |
| `ComplexVanishing/NadelMultiplierVanishing` | 10 | Poincaré–Lelong Green Inversion and Nadel Multiplier Vanishing |
| `ComplexVanishing/PshMultiplierIdeal` | 19 | Plurisubharmonic Multiplier Ideals, Skoda Lelong Criteria, and Non-Klt Divisors |
| `ComplexVanishing/TianCurvatureAsymptotic` | 42 | Tian–Zelditch Curvature Asymptotics and Uniform Fubini–Study Distortion |
| `Cones` | 61 | Cone Interiors, Positivity Cones in Néron–Severi Spaces, and Kleiman's Criterion |
| `FrobeniusAmple` | 51 | Cohomological $p$-Ampleness, Hartshorne $p$-Ampleness, and $(\varphi, D)$-Ampleness |
| `FrobeniusTwist` | 27 | Iterated Frobenius Twists, Minimum Quotient Degree on Curves, and Serre Twist Generation |
| `Fujita` | 23 | Fujita's Freeness and Ampleness Conjectures |
| `GreenGriffithsLang` | 58 | Logarithmic General Type, Entire Curves, and the Green--Griffiths--Lang Conjecture |
| `RealBaseLocus` | 60 | Frobenius Base-Locus Invariance and Birkar's Real Augmented Base Locus |
| `Seshadri` | 34 | Seshadri Constants, Blowup Nef Thresholds, and Seshadri's Positivity Criterion |
| `SnapperInterop/SnapperEulerBridge` | 25 | Snapper–Kleiman Intersection, Multivariate Finite Difference, and Hilbert Polynomial Bridges |
| `Volume` | 55 | Volumes of Line Bundles, Bigness, Kodaira's Lemma, and Projective Space |
| `VolumeLipschitz` | 45 | Divisor-Restriction Telescoping, Numerical Invariance, and Local Lipschitz Continuity of Volume |
| `WeakPositivity` | 55 | Global Generation on Opens, Viehweg Weak Positivity, and Nef Locally Free Sheaves |

### Ample Modulo a Subset, General Type, and the Bombieri--Lang Conjecture

`PaperLib.AlgebraicGeometry.Positivity.AmpleModulo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Positivity/AmpleModulo.lean) · 65 public theorems · 9 definitions · 1,300 lines

Flags: states conjecture(s)

This module develops three interconnected pieces of algebraic positivity and Diophantine geometry, all proved under standard Lean axioms:

1. **Ampleness modulo a subset (`PaperLib.AlgebraicGeometry.LineBundleClass.IsAmpleModulo`)**:
- Rational Picard pullback `PaperLib.AlgebraicGeometry.LineBundleClass.qPullback f` and pullback containment for `qStableBaseLocus` and `augmentedBaseLocus`.
- The predicate `IsAmpleModulo ξ E` ($\mathbf{B}_+(\xi) \subseteq E$), its monotonicity, positive scaling invariance, subadditivity, and pullback stability along closed immersions and finite morphisms.
- Noetherian stabilization of $\mathbf{B}_+(\xi) = \mathbf{B}(\xi - \varepsilon A)$ for sufficiently small $\varepsilon > 0$, yielding openness / small-twist stability of `IsAmpleModulo` under rational perturbations $\xi + t \eta$.
- Restriction bigness: if $L$ is ample modulo $E$ and $f : Y \to X$ is a morphism from an integral $k$-scheme not landing inside $E$ (with an ample class pulling back to an ample big class), then $f^* L$ is big on $Y$, and the same holds for small integral twists $f^*(L^m \cdot b^{\pm 1})$.
2. **General type and the canonical Bombieri--Lang Conjecture (`Prop`)**:
- `PaperLib.AlgebraicGeometry.Scheme.IsOfGeneralType k X d`: bigness of the canonical Picard class $[\omega_{X/k}] \in \mathrm{Pic}(X)$ in dimension $d$, with compatibility for canonical Weil divisors on smooth varieties.
- `PaperLib.AlgebraicGeometry.rationalPointSet`, `PaperLib.AlgebraicGeometry.NotZariskiDenseRationalPoints`, `PaperLib.AlgebraicGeometry.BombieriLangFor`, `PaperLib.AlgebraicGeometry.StrongBombieriLangFor`, `PaperLib.AlgebraicGeometry.BombieriLangConjecture`, and `PaperLib.AlgebraicGeometry.StrongBombieriLangConjecture`, together with `PaperLib.AlgebraicGeometry.StrongBombieriLangFor.bombieriLangFor`, `PaperLib.AlgebraicGeometry.StrongBombieriLangConjecture.bombieriLangConjecture`, and the exact curve ($d = 1$) equivalences `BombieriLangFor K X ↔ Finite (X(K))` and `StrongBombieriLangFor K X ↔ ∀ L / K finite, Finite (X(L))`.
3. **Domain-authentic `[Nontrivial]` witnesses on $\mathbb{P}^1_K$ and $\mathbb{P}^1_{\mathbb{Q}}$**:
- Positive and negative witnesses for `IsAmpleModulo` ($\mathcal{O}(1)$ ample modulo $\emptyset$, $\mathcal{O}(0)$ and $\mathcal{O}(-1)$ not ample modulo any proper subset).
- Sharpness of the general-type hypothesis in Bombieri--Lang: $\mathbb{P}^1_{\mathbb{Q}}$ is not of general type and fails both `BombieriLangFor` and `StrongBombieriLangFor`.

**Main declarations**

- Inside `namespace PaperLib.AlgebraicGeometry.LineBundleClass`:
- `PaperLib.AlgebraicGeometry.LineBundleClass.qPullback`, `PaperLib.AlgebraicGeometry.LineBundleClass.qPullback_tmul`, `PaperLib.AlgebraicGeometry.LineBundleClass.qStableBaseLocus_qPullback_subset`, `PaperLib.AlgebraicGeometry.LineBundleClass.augmentedBaseLocusWith_qPullback_subset`, `PaperLib.AlgebraicGeometry.LineBundleClass.augmentedBaseLocus_qPullback_subset`: rational Picard pullback and asymptotic base-locus functoriality.
- `PaperLib.AlgebraicGeometry.LineBundleClass.IsAmpleModulo`, `PaperLib.AlgebraicGeometry.LineBundleClass.isAmpleModulo_def`, `PaperLib.AlgebraicGeometry.LineBundleClass.isAmpleModulo_iff`, `PaperLib.AlgebraicGeometry.LineBundleClass.IsAmpleModulo.mono`, `PaperLib.AlgebraicGeometry.LineBundleClass.isAmpleModulo_empty_iff`, `PaperLib.AlgebraicGeometry.LineBundleClass.isAmpleModulo_tmul_of_isAmple`, `PaperLib.AlgebraicGeometry.LineBundleClass.isAmpleModulo_smul_of_pos_iff`, `PaperLib.AlgebraicGeometry.LineBundleClass.IsAmpleModulo.add`, `PaperLib.AlgebraicGeometry.LineBundleClass.IsAmpleModulo.pullback`, `exists_pos_qStableBaseLocus_sub_eq_augmentedBaseLocus`, `exists_pos_forall_abs_lt_augmentedBaseLocus_add_smul_subset`, `PaperLib.AlgebraicGeometry.LineBundleClass.IsAmpleModulo.exists_pos_forall_abs_lt_add_smul`: ampleness modulo a subset, Noetherian stabilization of $\mathbf{B}_+$, and small-twist openness.
- `PaperLib.AlgebraicGeometry.LineBundleClass.IsAmple.isBig_pow`, `PaperLib.AlgebraicGeometry.LineBundleClass.IsBig.mul_of_exists_ne_zero`, `PaperLib.AlgebraicGeometry.LineBundleClass.IsAmple.hasBoundedSectionGrowth_of_isBig`, `IsAmpleModulo.exists_pow_mul_inv_exists_ne_zero_pullback`, `PaperLib.AlgebraicGeometry.LineBundleClass.IsAmpleModulo.isBig_pullback`, `PaperLib.AlgebraicGeometry.LineBundleClass.IsAmpleModulo.isBig_pullback_closedImmersion`, `PaperLib.AlgebraicGeometry.LineBundleClass.IsAmpleModulo.isBig_pullback_of_isClosedImmersion`, `PaperLib.AlgebraicGeometry.LineBundleClass.IsAmpleModulo.isBig_pullback_of_isFinite`, `PaperLib.AlgebraicGeometry.LineBundleClass.IsAmpleModulo.exists_pos_isAmpleModulo_pow_mul`: restriction bigness and small-twist bigness from ampleness modulo $E$.
- `PaperLib.AlgebraicGeometry.Scheme.IsOfGeneralType`, `PaperLib.AlgebraicGeometry.Scheme.isOfGeneralType_def`, `PaperLib.AlgebraicGeometry.Scheme.isOfGeneralType_iff`, `PaperLib.AlgebraicGeometry.Scheme.isOfGeneralType_iff_of_isCanonicalDivisor`, `PaperLib.AlgebraicGeometry.rationalPointSet`, `PaperLib.AlgebraicGeometry.NotZariskiDenseRationalPoints`, `PaperLib.AlgebraicGeometry.BombieriLangFor`, `PaperLib.AlgebraicGeometry.StrongBombieriLangFor`, `PaperLib.AlgebraicGeometry.BombieriLangConjecture`, `PaperLib.AlgebraicGeometry.StrongBombieriLangConjecture`, `PaperLib.AlgebraicGeometry.StrongBombieriLangFor.bombieriLangFor`, `PaperLib.AlgebraicGeometry.StrongBombieriLangConjecture.bombieriLangConjecture`, `PaperLib.AlgebraicGeometry.Scheme.finite_of_isClosed_ne_univ_of_topologicalKrullDim_le_one`, `PaperLib.AlgebraicGeometry.bombieriLangFor_iff_finite_rationalPoint_of_isCurveOver`, `PaperLib.AlgebraicGeometry.strongBombieriLangFor_iff_forall_finite_rationalPoint_of_isCurveOver`: general-type predicate, canonical open Bombieri--Lang conjectures, and curve specialization.
- `PaperLib.AlgebraicGeometry.projectiveLine.isAmpleModulo_twistingSheaf_one`, `PaperLib.AlgebraicGeometry.projectiveLine.not_isAmpleModulo_zero_of_ne_univ`, `PaperLib.AlgebraicGeometry.projectiveLine.not_isAmpleModulo_twistingSheaf_neg_one_of_ne_univ`, `PaperLib.AlgebraicGeometry.not_isOfGeneralType_projectiveLine`, `PaperLib.AlgebraicGeometry.not_notZariskiDenseRationalPoints_projectiveLine`, `PaperLib.AlgebraicGeometry.not_bombieriLangFor_projectiveLine_rat`, `PaperLib.AlgebraicGeometry.not_strongBombieriLangFor_projectiveLine_rat`: `[Nontrivial]` witnesses and sharpness counterexamples on $\mathbb{P}^1_K$ and $\mathbb{P}^1_{\mathbb{Q}}$.

**Literature-linked results**

- *conjecture, exact match* — Open Bombieri-Lang conjecture asserting non-Zariski-density of K-rational points on smooth projective varieties of general type over number fields. (1 declaration; Vojta 1987; Lang 1983; Hindry & Silverman 2000)
- *conjecture, exact match* — Open Strong Bombieri-Lang conjecture asserting existence of a proper Zariski-closed exceptional subset outside which L-rational points are finite for every finite extension L/K. (1 declaration; Vojta 1987; Lang 1983; Hindry & Silverman 2000)
- *theorem, exact match* — Noetherian stabilization B_+(ξ) = B(ξ - εA), small-twist openness and finite/closed pullback stability of IsAmpleModulo, restriction bigness, Strong => Bombieri-Lang, and curve equivalences. (65 declarations; Lazarsfeld 2004; Ein, Lazarsfeld, Mustaţă et al. 2006; Vojta 1987; Hindry & Silverman 2000)

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18810-7), *Positivity in Algebraic Geometry II*; [Vojta 1987](https://doi.org/10.1007/bfb0072989), *Diophantine Approximations and Value Distribution Theory*; [Lang 1983](https://doi.org/10.1007/978-1-4757-1810-2), *Fundamentals of Diophantine Geometry*; [Ein, Lazarsfeld, Mustaţă et al. 2006](https://doi.org/10.5802/aif.2225), *Asymptotic invariants of base loci*; [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry*


### Asymptotic Cohomology Functions, Asymptotic Riemann–Roch, and Projective Space

`PaperLib.AlgebraicGeometry.Positivity.AsymptoticCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Positivity/AsymptoticCohomology.lean) · 36 public theorems · 4 definitions · 893 lines

Extending the degree-$d$ volume normalization from $H^0$ to arbitrary sheaf cohomology degrees $H^q$ yields Küronya's asymptotic cohomology invariants $\widehat{h}^q(X, a)$ on Picard groups `LineBundleClass X` of schemes $X$ over a field $k$:

1. **Asymptotic cohomology invariants and truncated Euler characteristics**: the $[0, \infty]$-valued upper limit `LineBundleClass.ennrealAsymptoticCohomology`, the finiteness guard `LineBundleClass.HasBoundedCohomologyGrowth`, the real projection `LineBundleClass.asymptoticCohomology`, and the truncated Euler characteristic `LineBundleClass.eulerCharThrough` descending `Scheme.Modules.eulerCharBelow`.
2. **Rescaling bounds, vanishing criteria, Cartier subadditivity, and asymptotic Riemann–Roch**: agreement with volume at $q = 0$, the subsequence bound $\widehat{h}^{q,\infty}_{k,d}(X, a^p) \le p^d\, \widehat{h}^{q,\infty}_{k,d}(X, a)$, vanishing under eventual vanishing or sub-degree-$d$ growth, effective Cartier restriction finiteness and subadditivity in every degree $q$, asymptotic Riemann–Roch identifying $\mathrm{vol}_{k,d}(X, a) = I_d$, and the Morse-type upper bound $I_d \le \sum_{q \text{ even}} \widehat{h}^q_{k,d}(X, a)$.
3. **Complete asymptotic cohomology table on projective space and witnesses**: exact computation of $\widehat{h}^{q,\infty}_{k,d}(\mathbb{P}^d_k, [\mathcal{O}(n)])$ and $\widehat{h}^q_{k,d}(\mathbb{P}^d_k, [\mathcal{O}(n)])$ for all $n \in \mathbb{Z}$ and $q \in \mathbb{N}$ on $\mathbb{P}^d_k = \mathrm{Proj}(\mathrm{Sym}_k(M))$ ($d \ge 1$), plus `[Nontrivial]` witnesses on $\mathbb{P}^1_{\mathbb{Q}}$.

**Main declarations**

- `LineBundleClass.ennrealAsymptoticCohomology`, `LineBundleClass.HasBoundedCohomologyGrowth`
- `LineBundleClass.asymptoticCohomology`, `LineBundleClass.eulerCharThrough`
- `LineBundleClass.ennrealAsymptoticCohomology_pow_le`, `LineBundleClass.asymptoticCohomology_pow_le`, `LineBundleClass.ennrealAsymptoticCohomology_eq_zero_of_eventually_eq_zero`, `LineBundleClass.ennrealAsymptoticCohomology_eq_zero_of_tendsto_zero`
- `LineBundleClass.cohomologyFinrank_le_add_pullback_of_isEffectiveCartier`, `LineBundleClass.cohomologyFinrank_mul_mk_toInvertibleSheaf_le_add_pullback_of_isEffectiveCartier`
- `LineBundleClass.asymptoticRiemannRoch_of_higher_tendsto_zero`, `LineBundleClass.le_sum_even_asymptoticCohomology_of_tendsto_eulerCharThrough`
- `LineBundleClass.finiteCohomology_projTwistingClass`, `LineBundleClass.ennrealAsymptoticCohomology_projTwistingClass`, `LineBundleClass.hasBoundedCohomologyGrowth_projTwistingClass`, `LineBundleClass.asymptoticCohomology_projTwistingClass`

**Literature-linked results**

- *theorem, exact match* — Degree-0 agreement with volume, tensor-power rescaling bounds, effective Cartier subadditivity in all degrees, asymptotic Riemann-Roch, even-degree Morse bound, and full table on P^d. (36 declarations; Küronya 2006; Lazarsfeld 2004)

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18810-7), *Positivity in Algebraic Geometry II*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Küronya 2006](https://doi.org/10.1353/ajm.2006.0044), *Asymptotic cohomological functions on projective varieties*


### Asymptotic Holomorphic Morse Sums, Perturbation Invariance, and Serre Duality

`PaperLib.AlgebraicGeometry.Positivity.AsymptoticMorse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Positivity/AsymptoticMorse.lean) · 54 public theorems · 5 definitions · 1,303 lines

Flags: 1 formalization caveat

Following Demailly's formulation of asymptotic cohomology and holomorphic Morse inequalities, this module develops sequence-level sub-top-degree perturbation invariance, alternating Morse-sum duality without limit-existence assumptions, the scheme-theoretic asymptotic holomorphic Morse sum $\widehat{m}^q_{k,d}(X, a)$ on `LineBundleClass X`, and exact evaluations on projective space:

1. **Normalized cohomology ratios, $O(m^{d-1})$ invariance, and real Morse duality**: the degree-$d$ normalized ratio `normalizedCohomologyRatio`, invariance of both limits and upper limits under $O(m^{d-1})$ perturbations, the exact algebraic identity `alternatingMorseSum_eq_eulerChar_add_dual`, its $\limsup$ consequence `limsup_alternatingMorseSum_eq_add_dual` under asymptotic Riemann–Roch, and asymptotic Serre-duality transfer without assuming cohomology limits exist.
2. **Asymptotic holomorphic Morse sums on `LineBundleClass X`**: the signed truncated Euler characteristic `morseTruncatedSum` and its degree-$d$ upper limit `asymptoticMorseSum`, degree-zero agreement with `volume`, exact evaluation under degreewise limit existence, rescaling bounds under tensor powers $a^p$, cross-scheme $O(m^{d-1})$ invariance (capturing Leray pullback invariance), and asymptotic Serre duality linking $\widehat{m}^q_{k,d}(X, a)$ to $(-1)^q I + \widehat{m}^{d-1-q}_{k,d}(X, a^{-1})$.
3. **Complete asymptotic Morse-sum table and witnesses on projective space $\mathbb{P}^d_k$**: degreewise cohomology limits `tendsto_normalizedCohomologyRatio_projTwistingClass`, asymptotic Riemann–Roch for $\chi_{\le d}(\mathbb{P}^d_k, [\mathcal{O}(n)]^m)$, the exact formula `asymptoticMorseSum_projTwistingClass` for all $d \ge 1$, $n \in \mathbb{Z}$, and $q \in \mathbb{N}$, and concrete `[Nontrivial]` witnesses attaining positive, zero, and negative Morse sums on $\mathbb{P}^1_{\mathbb{Q}}$ and $\mathbb{P}^2_{\mathbb{Q}}$.

**Main declarations**

- `LineBundleClass.normalizedCohomologyRatio`, `LineBundleClass.alternatingMorseSum`, `LineBundleClass.totalEulerChar`
- `LineBundleClass.tendsto_normalizedCohomologyRatio_iff_of_sub_le`, `LineBundleClass.limsup_normalizedCohomologyRatio_eq_of_isBigO`
- `LineBundleClass.alternatingMorseSum_eq_eulerChar_add_dual`, `LineBundleClass.limsup_alternatingMorseSum_eq_add_dual`, `LineBundleClass.limsup_alternatingMorseSum_eq_add_dual_of_serreDuality`
- `LineBundleClass.morseTruncatedSum`, `LineBundleClass.asymptoticMorseSum`
- `LineBundleClass.asymptoticMorseSum_zero`, `LineBundleClass.asymptoticMorseSum_eq_sum_of_tendsto`, `LineBundleClass.asymptoticMorseSum_pow_le`, `LineBundleClass.asymptoticMorseSum_pow_eq_of_tendsto`
- `LineBundleClass.asymptoticCohomology_eq_of_cohomologyFinrank_sub_le`, `LineBundleClass.asymptoticMorseSum_eq_of_cohomologyFinrank_sub_le`, `LineBundleClass.asymptoticMorseSum_eq_add_inv_of_serreDuality`
- `LineBundleClass.tendsto_normalizedCohomologyRatio_projTwistingClass`, `LineBundleClass.asymptoticMorseSum_projTwistingClass`

**Literature-linked results**

- *theorem, close match* — O(m^(d-1)) perturbation invariance of asymptotic cohomology and Morse sums, limsup duality identity without limit assumptions, asymptotic Serre duality, and exact formulas on P^d. (54 declarations; Demailly 1991; Demailly 2011; Ma & Marinescu 2007; Küronya 2006)

**Sources**: [Ma & Marinescu 2007](https://doi.org/10.1007/978-3-7643-8115-8), *Holomorphic Morse Inequalities and Bergman Kernels*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Demailly 1991](https://doi.org/10.1090/pspum/052.2/1128538), *Holomorphic Morse inequalities*; [Demailly 2011](https://doi.org/10.4310/pamq.2011.v7.n4.a6), *Holomorphic Morse Inequalities and the Green-Griffiths-Lang Conjecture*; [Küronya 2006](https://doi.org/10.1353/ajm.2006.0044), *Asymptotic cohomological functions on projective varieties*


### Base Loci, Noetherian Stabilization, and Augmented and Diminished Base Loci

`PaperLib.AlgebraicGeometry.Positivity.BaseLocus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Positivity/BaseLocus.lean) · 82 public theorems · 9 definitions · 1,032 lines

For an invertible sheaf $\mathcal{L}$ on a scheme $X$, the base locus $\mathrm{Bs}(\mathcal{L})$ is the complement of $\bigcup_{s \in \Gamma(X, \mathcal{L})} X_s$. Descending to `LineBundleClass X` yields scheme-theoretic base loci, stable base loci $\mathbf{B}(a)$ and semiampleness with Noetherian stabilization, polarization-independent rational stable/augmented/diminished base loci $(\mathbf{B}_-, \mathbf{B}, \mathbf{B}_+)$ on $\mathbb{Q} \otimes_{\mathbb{Z}} \mathrm{Pic}(X)$, and strict three-tier separation witnesses on $\mathbb{P}^1_K$ ($\mathbb{P}^1_{\mathbb{Q}}$).

**Main declarations**

- `InvertibleSheaf.baseLocus`, `InvertibleSheaf.baseLocus_eq_empty_iff`, `Scheme.CartierDivisor.baseLocus_toInvertibleSheaf`, `LineBundleClass.baseLocus`, `LineBundleClass.baseLocus_mul_subset`, `LineBundleClass.baseLocus_pullback_subset`.
- `LineBundleClass.stableBaseLocus`, `LineBundleClass.stableBaseLocus_pow_eq`, `LineBundleClass.IsSemiample`, `LineBundleClass.IsAmple.isSemiample`, `LineBundleClass.exists_pos_forall_pos_baseLocus_pow_mul_eq_stableBaseLocus`, `LineBundleClass.isSemiample_iff_stableBaseLocus_eq_empty`.
- `LineBundleClass.qStableBaseLocus`, `LineBundleClass.qStableBaseLocus_eq_of_nsmul_eq`, `LineBundleClass.augmentedBaseLocusWith`, `LineBundleClass.diminishedBaseLocusWith`, `LineBundleClass.augmentedBaseLocus`, `LineBundleClass.diminishedBaseLocus`, `LineBundleClass.augmentedBaseLocusWith_eq_of_isAmple`, `LineBundleClass.diminishedBaseLocusWith_eq_of_isAmple`.
- `projectiveLine.diminishedBaseLocus_twistingSheaf_one`, `projectiveLine.augmentedBaseLocus_zero`, `projectiveLine.diminishedBaseLocus_twistingSheaf_neg_one`, `projectiveLine.exists_isSemiample_projectiveLine_rat`, `projectiveLine.exists_not_isSemiample_projectiveLine_rat`.

**Literature-linked results**

- *theorem, exact match* — Zariski closedness and Noetherian stabilization of B(a), equivalence of semiampleness with empty stable base locus, polarization independence of B_+(ξ) and B_-(ξ), and B_- ⊆ B ⊆ B_+. (82 declarations; Ein, Lazarsfeld, Mustaţă et al. 2006; Lazarsfeld 2004; Lazarsfeld 2004)

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18810-7), *Positivity in Algebraic Geometry II*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Ein, Lazarsfeld, Mustaţă et al. 2006](https://doi.org/10.5802/aif.2225), *Asymptotic invariants of base loci*


### Bergman Kernel Asymptotic Expansion

`PaperLib.AlgebraicGeometry.Positivity.ComplexVanishing.BergmanKernelExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Positivity/ComplexVanishing/BergmanKernelExpansion.lean) · 53 public theorems · 13 definitions · 1,358 lines

This module formalizes orthonormal $L^2$-bases of finite-dimensional spaces of holomorphic sections $H^0(X, L^{\otimes k})$, the diagonal and off-diagonal Bergman kernels $B_k(x)$, their unitary basis-independence and extremal characterization $B_k(x) = \sup_{\|s\|_{L^2} = 1} |s(x)|_{h^k}^2$, exact Bargmann–Fock ($\mathbb{C}^d$) and projective space ($\mathbb{P}^d(\mathbb{C})$) Bergman kernels, the weighted polydisc sub-mean-value inequality, and the Tian–Zelditch expansion $B_k(x) = k^d / \pi^d + O(k^{d - 1})$ with explicit leading constant and remainder control (under the Kähler volume normalization $\omega = \frac{i}{2}\partial\bar\partial\varphi = \pi c_1(L, h)$).

**Public declarations** (extracted from source; the module docstring lists none)

`sectionPointwiseNormSq`, `sectionPointwiseNormSq_nonneg`, `sectionPointwiseNormSq_smul`, `bergmanKernelOnBasis`, `bergmanOffDiagOnBasis`, `integral_bergmanKernelOnBasis_eq_card`, `bergmanRieszRep`, `inner_bergmanRieszRep`, `bergmanRieszRep_eq_zero_iff`, `bergmanKernel`, `bergmanKernelOnBasis_eq_bergmanKernel`, `bergmanKernel_eq_sum_mul`, `bergmanKernelOnBasis_eq_of_orthonormalBasis`, `bergmanOffDiagOnBasis_eq_inner_riesz`, `bergmanOffDiagOnBasis_conj_symm`, `norm_sq_bergmanOffDiagOnBasis_le`, `bergmanKernel_nonneg`, `bergmanKernel_pos_iff`, `sectionPointwiseNormSq_le_bergmanKernel_mul`, `exists_unit_peakSection`, `bergmanKernel_eq_sSup_unitSphere`, `bergmanKernel_eq_sSup_unitBall`, `bergmanKernel_mono_submodule`, `bergmanKernel_le_of_norm_sq_comparison`, `euclidNormSq`, `euclidNormSq_nonneg`, `euclidNormSq_zero`, `euclidNormSq_cons`, `euclidNormSq_smul`, `integrable_complex_pow_mul_exp_neg_sq`, `integral_complex_pow_mul_exp_neg_sq`, `integral_ball_exp_neg_sq`, `integral_fock_monomial_orth`, `integral_fock_monomial_norm_sq`, `fockTruncatedBergmanKernel`, `fockTruncatedBergmanKernel_zero`, `fockTruncatedBergmanKernel_le`, `tendsto_fockTruncatedBergmanKernel`, `fockOffDiagKernel`, `fockOffDiagKernel_diag` …

**Literature-linked results**

- *theorem, close match* — Definitions of pointwise section norms, orthonormal-basis diagonal and off-diagonal Bergman kernels, Riesz peak vectors, Bargmann-Fock and projective-space Bergman kernels, and open polydiscs. (12 declarations; Ma & Marinescu 2007; Bergman 1950)
- *theorem, close match* — Reproducing and extremal characterization of Bergman kernels, exact Bargmann-Fock and projective-space evaluations, weighted polydisc sub-mean-value inequality, Tian-Zelditch asymptotic expansion, and sharpness checks. (53 declarations; Ma & Marinescu 2007; Bergman 1950; Krantz 2001)

**Sources**: [Ma & Marinescu 2007](https://doi.org/10.1007/978-3-7643-8115-8), *Holomorphic Morse Inequalities and Bergman Kernels*; [Bergman 1950](https://doi.org/10.1090/surv/005), *The Kernel Function and Conformal Mapping*; [Krantz 2001](https://doi.org/10.1090/chel/340), *Function Theory of Several Complex Variables*


### Big & Nef `ℚ`-Divisors, Kodaira Decomposition, Perturbed Metrics, and `L²` Extension

`PaperLib.AlgebraicGeometry.Positivity.ComplexVanishing.KawamataViehweg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Positivity/ComplexVanishing/KawamataViehweg.lean) · 46 public theorems · 21 definitions · 1,200 lines

Standalone core for Kawamata–Viehweg vanishing:

1. `ℚ`-divisors, rounding (`⌊L⌋`, `⌈L⌉`, `{L}`, `⌈L⌉ - L`), and exact SNC threshold.
2. Nefness, bigness, Kodaira's lemma (section growth & cones), and rational perturbation.
3. Perturbed singular metrics `φ_δ = (1 - δ) φ_nef + δ φ_A + δ φ_E`, strict Levi positivity `≥ δ ε ω`, sub-unit Lelong numbers `< 1`, polydisc `L²`-integrability, and sharpness.
4. Log-canonical `L²`-extension compatibility (`SharpExtension`, `BlockiWeight`, `TwistedHormander`).
5. Concrete closed examples (`Bl_p ℙ²`, `𝔽₂`, unit bidisc) and sharpness counterexamples.

**Public declarations** (extracted from source; the module docstring lists none)

`intToQDiv`, `intToQDiv_apply`, `qDivRoundDown`, `qDivRoundDown_apply`, `qDivRoundUp`, `qDivRoundUp_apply`, `qDivFract`, `qDivFract_apply`, `qDivRoundUpDeficit`, `qDivRoundUpDeficit_apply`, `intToQDiv_roundDown_add_fract`, `qDivRoundUp_eq_neg_roundDown_neg`, `qDivRoundUpDeficit_eq_fract_neg`, `qDivFract_coeff_mem_Ico`, `qDivRoundUpDeficit_coeff_mem_Ico`, `qDivFract_support_subset`, `qDivRoundUpDeficit_support_subset`, `IsEffectiveQDiv`, `IsSubUnitQDiv`, `HasSNCSupportIn`, `qDivRoundDown_eq_zero_iff_of_effective`, `sncPerturbThreshold`, `sncPerturbThreshold_le_one`, `sncPerturbThreshold_pos`, `isSubUnitQDiv_add_smul_of_lt_threshold`, `hasSNCSupportIn_add_smul`, `exists_coeff_eq_one_at_sncPerturbThreshold`, `IsQNumEquiv`, `IsNefQDiv`, `IsStrictlyPositiveQDiv`, `HasKodairaDecomposition`, `kodaira_lemma_section_growth`, `kodaira_lemma_cone_decomposition`, `perturbed_nef_add_ample_mem_interior_nefCone`, `kawamata_viehweg_qDiv_perturbation`, `exists_kawamata_viehweg_qDiv_perturbation`, `perturbedMetric`, `singularPerturbedMetric`, `erealLogNorm`, `sncSingularPotential` …

**Literature-linked results**

- *theorem, close match* — Coefficient identities, range/support inclusions, round-down vanishing criterion, positivity, sub-unit preservation, and exact attainment sharpness for the finitely supported Q-divisor SNC perturbation threshold. (18 declarations; Esnault & Viehweg 1992; Lazarsfeld 2004)
- *theorem, close match* — Abstract finite-dimensional section-growth proof of Kodaira's lemma, positivity-cone Kodaira decomposition on TauCeti.bigCone, interior nef-ample perturbation on TauCeti.nefCone, and rational Kawamata-Viehweg SNC perturbation decompositions. (5 declarations; Lazarsfeld 2004; Kawamata 1982; Esnault & Viehweg 1992)
- *theorem, close match* — Strict Levi positivity under Demailly eta-almost semipositivity, strict singular plurisubharmonicity of psi_delta - delta*eps*||z||^2, bounded-perturbation invariance and sub-unit Lelong bounds, depth-d SNC intersection Lelong formula at 0, polydisc L^2-integrability for sub-unit weights, and sharpness at exponent 1. (14 declarations; Demailly 1992; Lazarsfeld 2004)
- *theorem, close match* — Plurisubharmonic cone closure for phi_delta, sharp Ohsawa-Takegoshi-Blocki L^2 extension along {0} x E on pseudoconvex domains with weight phi_delta, and twisted Hormander dbar-solvability on smoothly exhausted domains with Blocki-perturbed weight. (3 declarations; Ohsawa & Takegoshi 1987; Błocki 2012; Demailly 1992)

**Sources**: [Kawamata 1982](https://doi.org/10.1007/bf01456407), *A generalization of Kodaira-Ramanujam's vanishing theorem*; [Esnault & Viehweg 1992](https://doi.org/10.1007/978-3-0348-8600-0), *Lectures on Vanishing Theorems*; [Demailly 1992](https://doi.org/10.1007/bfb0094512), *Singular hermitian metrics on positive line bundles*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18810-7), *Positivity in Algebraic Geometry II*; [Ohsawa & Takegoshi 1987](https://doi.org/10.1007/bf01166457), *On the extension of L^2 holomorphic functions*; [Błocki 2012](https://doi.org/10.1007/s00222-012-0423-2), *Suita conjecture and the Ohsawa-Takegoshi extension theorem*


### $L^2$-Norm-Controlled Holomorphic Jet Extension from Log-Canonical Centers

`PaperLib.AlgebraicGeometry.Positivity.ComplexVanishing.LogJetExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Positivity/ComplexVanishing/LogJetExtension.lean) · 25 public theorems · 9 definitions · 1,407 lines

Establishes $L^2$- and Bergman sup-norm-controlled holomorphic jet extension from smooth log-canonical centers $Z \subset \Omega \subseteq \mathbb{C}^d$ under positive curvature $i\Theta(L) + i\partial\bar\partial\varphi \ge \varepsilon\omega$ (Ohsawa–Takegoshi 1987; Błocki 2013; Demailly 1992, 1993; Kawamata 1982; Esnault–Viehweg 1992; Kollár 1997, 2007).

**Public declarations** (extracted from source; the module docstring lists none)

`LogCanonicalJetEstimate`, `LogCanonicalJetDatum`, `demaillyL2Const`, `bergmanSupConst`, `mkLogCanonicalJetDatum`, `demaillyL2Const_pos`, `bergmanSupConst_pos`, `demaillyL2Const_antitone_curvPos`, `cSup_antitone_curvPos`, `demaillyL2Const_mono_ord`, `demaillyL2Const_mono_dim`, `demaillyL2Const_add_ord_le`, `logCanonicalJetDatum_comp_ord_bound`, `HasNadelKawamataVanishing`, `HasNadelKawamataVanishing.mono_curvPos`, `re_leviForm_log_partialNormSq_add_nonneg`, `hasNadelKawamataVanishing_of_isPseudoconvex`, `exists_twisted_l2_dbar_logCanonical_center`, `kodaira_vanishing_of_smooth_proper_complex`, `norm_sq_le_bergmanSupConst_mul_l2`, `mixedPartialDeriv_eq_zero_of_singular_l2_bound`, `logCanonical_l2_jet_extension_of_hasNadelKawamataVanishing`, `logCanonical_l2_jet_extension_norm_bound`, `ohsawaTakegoshi_monomial_jet_extension`, `logCanonical_l2_jet_extension_point_complex_one`, `logCanonical_l2_jet_extension_hyperplane_complex_two`, `kodaira_vanishing_projectiveLine_complex`, `not_hasNadelKawamataVanishing_hartogsShell_complex_two`, `not_hasNadelKawamataVanishing_flat_weight_complex_one`, `ohsawaTakegoshi_constant_sharp_unit_disc`, `not_vanishing_canonical_trivial_projectiveLine_complex`

**Literature-linked results**

- *theorem, related* — Positivity, antitone curvature-margin monotonicity, jet-order and dimension monotonicity, and multiplicative jet-order composition bounds for the explicit analytic extension constants and HasNadelKawamataVanishing. (9 declarations; Ohsawa & Takegoshi 1987; Demailly 1996)
- *theorem, close match* — Analytic model theorems on pseudoconvex domains in C^d (and C x E): regularized codimension-r log-canonical Levi positivity, unconditional analytic Nadel-Kawamata-Viehweg vanishing, curvature-enhanced Blocki twisted Hormander solvability, polydisc Bergman L2-to-Linfty estimate, higher-order pole forcing, L2- and sup-norm-controlled holomorphic jet extension from smooth coordinate centers, and curvature-twisted monomial Ohsawa-Takegoshi jet extension. (8 declarations; Ohsawa & Takegoshi 1987; Błocki 2012; Demailly 1992; Hörmander 1973)
- *theorem, exact match* — Scheme-theoretic algebraic Kodaira vanishing and uniform twist vanishing for smooth proper complex schemes, instantiated on P^1_C together with the ampleness sharpness witness H^1(P^1_C, omega_{P^1_C}) != 0. (3 declarations; Kawamata 1982; Esnault & Viehweg 1992; Kollár & Mori 1998)
- *theorem, related* — Concrete 0-binder point (C^1) and hyperplane (C^2) 1-jet extension witnesses, pseudoconvexity (Hartogs shell) and curvature-positivity (flat weight) counterexamples at r = m = 0, and unit-disc optimality of the Ohsawa-Takegoshi constant pi. (5 declarations; Ohsawa & Takegoshi 1987; Błocki 2012; Hörmander 1973)

**Sources**: [Ohsawa & Takegoshi 1987](https://doi.org/10.1007/bf01166457), *On the extension of L^2 holomorphic functions*; [Błocki 2012](https://doi.org/10.1007/s00222-012-0423-2), *Suita conjecture and the Ohsawa-Takegoshi extension theorem*; [Demailly 1992](https://doi.org/10.1007/bfb0094512), *Singular hermitian metrics on positive line bundles*; [Demailly 1996](https://doi.org/10.1007/bfb0094302), *L2 vanishing theorems for positive line bundles and adjunction theory*; [Kawamata 1982](https://doi.org/10.1007/bf01456407), *A generalization of Kodaira-Ramanujam's vanishing theorem*; [Kollár 1997](https://doi.org/10.1090/pspum/062.1/1492525), *Singularities of pairs*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18810-7), *Positivity in Algebraic Geometry II*; [Hörmander 1973](https://doi.org/10.1016/s0924-6509(08)x7016-3), *An Introduction to Complex Analysis in Several Variables*; [Esnault & Viehweg 1992](https://doi.org/10.1007/978-3-0348-8600-0), *Lectures on Vanishing Theorems*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*


### Poincaré–Lelong Green Inversion and Nadel Multiplier Vanishing

`PaperLib.AlgebraicGeometry.Positivity.ComplexVanishing.NadelMultiplierVanishing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Positivity/ComplexVanishing/NadelMultiplierVanishing.lean) · 10 public theorems · 8 definitions · 1,348 lines

Poincaré–Lelong curvature-current identity and Green-current inversion, strict-curvature Demailly regularization, Hörmander–Demailly `L²` Nadel vanishing and non-klt cosupport/divisor extraction, and closed `0`-binder ground realizations and sharpness counterexamples (Nadel 1990; Demailly 1993).

**Public declarations** (extracted from source; the module docstring lists none)

`realLaplacianC`, `ddbarPairingC`, `realLaplacianCn`, `ddbarPairingCn`, `ddbarPairingC_zero`, `ddbarPairingCn_zero`, `poincareLelong_log_norm_sub`, `poincareLelong_green_inversion`, `HilbertComplexStep`, `l2CocycleSubmodule`, `l2CoboundarySubmodule`, `L2DolbeaultCohomology`, `analyticSingularity_strictCurvature_regularization`, `hormanderDemailly_l2_solvability`, `nadel_vanishing_and_nonKlt_divisor`, `projectiveSpace_logPole_nadel_realization`, `poincareLelong_dirac_and_green_realization`, `hilbertComplexStep_nadel_vanishing_and_flat_sharpness`

**Literature-linked results**

- *theorem, exact match* — Proves the distributional fundamental solution (i/pi) ddbar log ||z - a|| = delta_a on C, the 1D analytic Poincare-Lelong identity (i/pi) ddbar log ||f|| = [Z_f] via meromorphic divisor factorization, the divisor Green potential identity, multivariate C^n harmonicity Delta(g_1 - g_2) = 0 from equal Euclidean-trace pairings, and 1D Green-inversion uniqueness on C directly from Delta(g_1 - g_2) = 0 via the harmonic maximum principle (HarmonicOnNhd). (2 declarations; Hörmander 1973; Demailly 1993)
- *theorem, exact match* — Proves C^2 monotone regularization of analytic-singularity weights preserving uniform strict Levi curvature lower bounds, and Hormander-Demailly L2 solvability (||u||^2 &lt;= eps^{-1} ||f||^2) and cohomology vanishing for strictly coercive Hilbert complex steps. (2 declarations; Demailly 1993; Hörmander 1965; Demailly 1982)
- *theorem, close match* — Formalizes positive-degree L2 Nadel vanishing and exactness (im T_q = ker S_q, im S_q = ker S_{q+1}) for compatible N-graded Hilbert cochain complexes (C_q)_{q >= 0} under uniform strict coercivity eps > 0, paired with the monotone Demailly regularization L2(e^{-phi_k}) -> L2(e^{-phi}) bridge into PshMultiplierIdeal, closedness of V(I(phi)) on C^n, Lelong non-klt extraction for nu >= n, and the normal-crossings non-klt divisor component criterion. (1 declaration; Nadel 1990; Demailly 1993)
- *theorem, related* — Closed 0-binder realizations on CP^1 (analytic weight cover, manifold Lelong numbers, and cosupport threshold), 1D Dirac mass and harmonic Re(z) non-constancy sharpness on C, and the alternating compatible 1-coercive graded Hilbert cochain complex Cpos versus the flat (eps = 0) nontrivial-cohomology zero complex. (3 declarations; Nadel 1990; Demailly 1993)

**Sources**: [Nadel 1990](https://doi.org/10.2307/1971429), *Multiplier ideal sheaves and Kähler-Einstein metrics of positive scalar curvature*; [Demailly 1993](https://doi.org/10.4310/jdg/1214453680), *A numerical criterion for very ample line bundles*; [Demailly 1982](https://doi.org/10.24033/asens.1434), *Estimations L2 pour l'operateur d-bar d'un fibre vectoriel holomorphe semi-positif au-dessus d'une variete kahlerienne complete*; [Hörmander 1973](https://doi.org/10.1016/s0924-6509(08)x7016-3), *An Introduction to Complex Analysis in Several Variables*; [Hörmander 1965](https://doi.org/10.1007/bf02391775), *L2 estimates and existence theorems for the d-bar operator*


### Plurisubharmonic Multiplier Ideals, Skoda Lelong Criteria, and Non-Klt Divisors

`PaperLib.AlgebraicGeometry.Positivity.ComplexVanishing.PshMultiplierIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Positivity/ComplexVanishing/PshMultiplierIdeal.lean) · 19 public theorems · 10 definitions · 1,269 lines

Singular plurisubharmonic weights with analytic singularities, the multiplier ideal sheaf `PshMultiplierIdeal` ($\mathcal{I}(\varphi)$), ideal subsheaf closure, weight monotonicity, triviality on locally bounded weights, Hadamard's radial upper bound, Skoda Lelong-number containment criteria, and the non-klt divisor component criterion (Nadel 1990; Demailly 1993).

**Public declarations** (extracted from source; the module docstring lists none)

`erealExpNeg`, `erealExpNeg_coe`, `erealExpNeg_bot`, `erealExpNeg_anti`, `erealExpNeg_add_coe`, `pshLelongNumber`, `manifoldLelongNumber`, `manifoldLelongNumber_eq_of_tendsto`, `pshLelongNumber_anti_of_eventually_le`, `pshLelongNumber_const_mul_log_normSq`, `AnalyticWeightCover`, `HasAnalyticSingularities`, `IsLocallyBoundedWeight`, `IsLocallyWeightedL2At`, `IsManifoldWeightedL2At`, `isManifoldWeightedL2At_model_iff`, `isManifoldWeightedL2At_of_chart_eq`, `PshMultiplierIdeal`, `pshMultiplierIdeal`, `pshMultiplierIdeal_ideal_sheaf_props`, `pshMultiplierIdeal_mono_of_le_add`, `pshMultiplierIdeal_eq_top_of_isLocallyBoundedWeight`, `psh_upper_bound_of_lelongNumber`, `skoda_lelong_nonintegrable_mem_maxIdeal`, `skoda_lelong_integrable_eq_top`, `nonKltDivisorComponent_criterion`, `isPlurisubharmonicOn_const_mul_log_normSq`, `logNormSq_skoda_threshold_realization`, `sncDivisor_nonKlt_threshold_realization`

**Literature-linked results**

- *theorem, close match* — Proves ideal subsheaf closure (zero, addition, holomorphic-multiplier closure, restriction, and open-cover gluing), weight monotonicity under phi_1 &lt;= phi_2 + C, triviality on locally bounded weights, and Lelong/plurisubharmonicity properties of radial logarithmic poles. (6 declarations; Nadel 1990; Demailly 1993)
- *theorem, exact match* — Proves Hadamard's radial Lelong upper bound phi(z) &lt;= 2 nu log ||z - x_0|| + C for plurisubharmonic weights on balls in C^n and Skoda's upper-threshold criterion nu(phi, x_0) >= n => I(phi)_{x_0} &lt;= m_{x_0}. (2 declarations; Skoda 1972; Demailly 1993)
- *theorem, close match* — Proves Skoda-type lower-threshold stalk triviality I(phi)_{x_0} = O_{C^n, x_0} in radial (c &lt; n), 1D analytic (c k &lt; 1), and normal-crossings (c_j &lt; 1) regimes, together with the exact non-klt divisor component criterion for normal-crossings divisor weights on C^n. (2 declarations; Skoda 1972; Demailly 1993; Lazarsfeld 2004)
- *theorem, related* — Closed 0-binder realizations on C^2 demonstrating the exact Skoda radial thresholds c = 1/2, 3/2 (sharpness of nu &lt; 1 in dimension 2) versus c = 2, and the snc divisor component threshold c = 1/2 versus c = 1. (2 declarations; Skoda 1972; Demailly 1993)

**Sources**: [Nadel 1990](https://doi.org/10.2307/1971429), *Multiplier ideal sheaves and Kähler-Einstein metrics of positive scalar curvature*; [Demailly 1993](https://doi.org/10.4310/jdg/1214453680), *A numerical criterion for very ample line bundles*; [Skoda 1972](https://doi.org/10.24033/bsmf.1743), *Sous-ensembles analytiques d'ordre fini ou infini dans C^n*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*


### Tian–Zelditch Curvature Asymptotics and Uniform Fubini–Study Distortion

`PaperLib.AlgebraicGeometry.Positivity.ComplexVanishing.TianCurvatureAsymptotic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Positivity/ComplexVanishing/TianCurvatureAsymptotic.lean) · 42 public theorems · 5 definitions · 1,203 lines

This module formalizes Tian's theorem on the $C^2$ convergence of rescaled pulled-back Fubini–Study metrics $k^{-1} \Phi_k^* \omega_{\mathrm{FS}} = c_1(L, h) + (2\pi k)^{-1} i \partial\bar\partial \log B_k \to c_1(L, h)$ with explicit $O(1 / k)$ error bounds, refined Zelditch $O(1 / k^2)$ convergence, uniform ellipticity and multiplicative quasi-isometry distortion bounds between Fubini–Study and smooth positive Hermitian metrics, $1$-Lipschitz stability of Bergman potentials under smooth metric perturbations, exact projective-space and Bargmann–Fock curvature evaluations, and sharpness counterexamples.

**Public declarations** (extracted from source; the module docstring lists none)

`chernCurvatureForm`, `re_chernCurvatureForm_apply`, `isSymm_chernCurvatureForm`, `chernCurvatureForm_congr_of_eventuallyEq`, `chernCurvatureForm_add`, `chernCurvatureForm_smul`, `chernCurvatureForm_neg`, `chernCurvatureForm_const`, `chernCurvatureForm_const_add`, `chernCurvatureForm_re_eq_zero`, `chernCurvatureForm_comp_apply`, `sectionNormSqSum`, `sectionNormSqSum_nonneg`, `fubiniStudyPullbackPotential`, `fubiniStudyPullbackForm`, `scaledFubiniStudyForm`, `leviForm_norm_sq_holo`, `fubiniStudyPullbackForm_apply`, `re_fubiniStudyPullbackForm_self_eq_wedge_sum`, `re_fubiniStudyPullbackForm_self_nonneg`, `re_fubiniStudyPullbackForm_self_pos_iff`, `fubiniStudyPullbackForm_mul_holo`, `scaledFubiniStudyForm_eq_chernCurvatureForm_add`, `scaledFubiniStudyForm_eq_of_orthonormalBasis`, `chernCurvatureForm_log_const_mul`, `fderiv_log_comp`, `norm_fderiv_log_comp_le`, `fderiv_fderiv_log_comp_apply`, `norm_fderiv_fderiv_log_comp_le`, `abs_re_chernCurvatureForm_log_comp_le`, `tian_curvature_error_bound_at`, `tian_curvature_uniform_bound`, `tian_curvature_isBigO_and_tendsto`, `zelditch_curvature_refined_bound`, `exists_uniform_ellipticity_on_compact`, `fubiniStudy_metric_distortion_bounds`, `re_scaledFubiniStudyForm_pos_of_large_k`, `fubiniStudy_potential_uniform_distortion`, `scaled_log_bergmanKernel_lipschitz_of_metric_distortion`, `chernCurvatureForm_log_one_add_norm_sq_euclid` …

**Literature-linked results**

- *theorem, close match* — Local vector-space definitions of the first Chern curvature Hermitian form, section squared-modulus sum, Fubini-Study pullback potential, and rescaled Fubini-Study curvature form. (5 declarations; Ma & Marinescu 2007)
- *theorem, close match* — Formal proofs of the closed Fubini-Study curvature formula, Lagrange semipositivity and immersion positivity criterion, holomorphic gauge invariance, Tian-Bergman curvature identity, explicit O(1/k) and refined Zelditch O(1/k^2) C^2 curvature convergence bounds, uniform ellipticity and quasi-isometry distortion bounds, 1-Lipschitz Bergman potential stability, exact projective-space and Bargmann-Fock evaluations, and sharpness counterexamples. (42 declarations; Ma & Marinescu 2007; Krantz 2001)

**Sources**: [Ma & Marinescu 2007](https://doi.org/10.1007/978-3-7643-8115-8), *Holomorphic Morse Inequalities and Bergman Kernels*; [Krantz 2001](https://doi.org/10.1090/chel/340), *Function Theory of Several Complex Variables*


### Cone Interiors, Positivity Cones in Néron–Severi Spaces, and Kleiman's Criterion

`PaperLib.AlgebraicGeometry.Positivity.Cones` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Positivity/Cones.lean) · 61 public theorems · 9 definitions · 941 lines

This module develops the convex-geometric and algebro-geometric foundations of positivity cones in real numerical quotients (Néron–Severi spaces) and on Picard groups of schemes:

1. **Interior convex cones and closure-interior absorption**: topological interiors of convex and pointed cones (`ConvexCone.interior`, `PointedCone.interior`), absorption of closure elements into the interior (`ConvexCone.add_mem_interior_of_mem_closure`), and open linear perturbations in topological `ℝ`-vector spaces (`PointedCone.exists_abs_lt_add_smul_mem_interior`, `PointedCone.exists_nat_pos_smul_sub_mem_interior`).
2. **Positivity cones on numerical quotients**: effective, pseudoeffective, big, and ample cones (`TauCeti.effectiveCone`, `TauCeti.pseudoeffectiveCone`, `TauCeti.bigCone`, `TauCeti.ampleCone`) in `ℝ ⊗[ℤ] LeftNumericalQuotient b`, together with nef-cone inclusions and big-plus-pseudoeffective absorption.
3. **Line-bundle classes with nonzero global sections**: `LineBundleClass.HasNonzeroSection`, generic-point nonvanishing of nonzero global sections on integral schemes (`AlgebraicGeometry.Scheme.Modules.genericPoint_mem_nonvanishingLocus_of_ne_zero`), and multiplicative closure on `LineBundleClass X`.
4. **Kleiman's positivity criterion**: characterization of the interior of a dual cone with a compact radial cross-section (`PointedCone.mem_interior_dual_flip_iff`) and its specializations to `TauCeti.nefCone`, plus `[Nontrivial]` witnesses on `Fin 2 → ℝ` and `projectiveLine K`.

**Main declarations**

- `ConvexCone.interior`, `PointedCone.interior`, `ConvexCone.add_mem_interior_of_mem_closure`, `PointedCone.add_mem_interior_of_mem_closure`, `PointedCone.exists_abs_lt_add_smul_mem_interior`, `PointedCone.exists_nat_pos_smul_sub_mem_interior`: interior convex cones, closure-interior absorption, and Archimedean interior absorption.
- `TauCeti.effectiveCone`, `TauCeti.pseudoeffectiveCone`, `TauCeti.bigCone`, `TauCeti.ampleCone`, `TauCeti.ampleCone_subset_nefCone`, `TauCeti.isClosed_nefCone`, `TauCeti.closure_ampleCone_subset_nefCone`, `TauCeti.add_mem_bigCone_of_mem_pseudoeffectiveCone`: positivity cones in real numerical quotients and their inclusion and absorption laws.
- `TauCeti.AlgebraicGeometry.LineBundleClass.HasNonzeroSection`, `AlgebraicGeometry.Scheme.Modules.genericPoint_mem_nonvanishingLocus_of_ne_zero`, `TauCeti.AlgebraicGeometry.LineBundleClass.hasNonzeroSection_one`, `TauCeti.AlgebraicGeometry.LineBundleClass.HasNonzeroSection.mul`, `TauCeti.AlgebraicGeometry.LineBundleClass.HasNonzeroSection.pow`: nonzero global sections of Picard classes and generic-point nonvanishing on integral schemes.
- `PointedCone.mem_interior_dual_flip_iff`, `TauCeti.mem_interior_nefCone_iff_of_eq_dual`, `TauCeti.mem_interior_nefCone_iff`: Kleiman's interior positivity criterion for dual cones with a compact radial cross-section.
- `PointedCone.finTwoDotPairing`, `PointedCone.finTwoSimplexSlice`, `TauCeti.AlgebraicGeometry.hasNonzeroSection_twistingSheaf_one_projectiveLine`, `TauCeti.AlgebraicGeometry.not_hasNonzeroSection_twistingSheaf_neg_one_projectiveLine`: domain-authentic `[Nontrivial]` witnesses on `Fin 2 → ℝ` and `projectiveLine K`.

**Literature-linked results**

- *theorem, exact match* — Closure-interior absorption in convex cones, inclusions among effective/ample/pseudoeffective/big/nef cones, generic nonvanishing on integral schemes, and Kleiman's interior criterion. (61 declarations; Lazarsfeld 2004; Hartshorne 1977)

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Cohomological $p$-Ampleness, Hartshorne $p$-Ampleness, and $(\varphi, D)$-Ampleness

`PaperLib.AlgebraicGeometry.Positivity.FrobeniusAmple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Positivity/FrobeniusAmple.lean) · 51 public theorems · 9 definitions · 1,459 lines

Building on the iterated Frobenius twist $\mathcal{E}^{(p^r)} := (F_X^r)^* \mathcal{E}$ from `PaperLib.AlgebraicGeometry.Positivity.FrobeniusTwist`, this module formalizes three positive-characteristic positivity notions for finite locally free sheaves:

1. **Cohomological $p$-ampleness** (`FiniteLocallyFreeSheaf.IsCohomologicallyPAmple`): for every test bundle $\mathcal{F}$ and $i > 0$, $H^i(X, \mathcal{E}^{(p^r)} \otimes \mathcal{F}) = 0$ for all sufficiently large $r$.
2. **Global-generation $p$-ampleness** (`FiniteLocallyFreeSheaf.IsPAmple`): for every test bundle $\mathcal{F}$, $\mathcal{E}^{(p^r)} \otimes \mathcal{F}$ is globally generated over $X$ for all sufficiently large $r$ (implying nefness, closure under direct sums, quotients, tensor products, tensor powers, and symmetric powers, and including every ample invertible sheaf).
3. **$(\varphi, D)$-ampleness** (`FiniteLocallyFreeSheaf.IsFrobeniusDivisorAmple`): relative to an effective Cartier divisor $D$ cut out by $\mathcal{I}$, for every $\mathcal{F}$ and all sufficiently large $r$ there exists $n \ge 1$ such that $\mathcal{E}^{(p^r)} \otimes \mathcal{F} \otimes \mathcal{O}_X(-nD)$ is globally generated over $X \setminus \mathrm{supp}(D)$. This reduces to $p$-ampleness when $D = 0$, is invariant under replacing $D$ by $m D$ ($m \ge 1$), and is closed under direct sums, quotients, tensor products, tensor powers, symmetric powers, affine pullback, and nonnegativity on curves meeting $X \setminus D$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.IsCohomologicallyPAmple`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.IsPAmple`: cohomological and global-generation $p$-ampleness, nefness, permanence, twist reduction, and ample invertible sheaf criterion (`InvertibleSheaf.IsAmple.isPAmple`).
- `AlgebraicGeometry.Scheme.IdealSheafData.divisorComplOpen`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.IsFrobeniusDivisorAmple`: $(\varphi, D)$-ampleness, $D = 0$ and $m D$ invariance, permanence, pullback, ample-twist criterion, and curve quotient nonnegativity.
- `TauCeti.AlgebraicGeometry.projectiveLine`: positive and negative witnesses on $\mathbb{P}^1_K$ ($\mathrm{char}(K) = p$) and $\mathbb{P}^1_{\mathbb{F}_p}$.

**Literature-linked results**

- *theorem, close match* — Nefness and direct-sum/quotient/tensor/symmetric-power permanence of p-ample and (φ, D)-ample bundles, invariance under Frobenius twists and divisor multiples, and ample line-bundle sufficiency. (51 declarations; Barton 1971; Gieseker 1971; Keeler 2003; Hartshorne 1966)

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18810-7), *Positivity in Algebraic Geometry II*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Barton 1971](https://doi.org/10.2307/2373385), *Tensor Products of Ample Vector Bundles in Characteristic p*; [Gieseker 1971](https://doi.org/10.1017/s0027763000014380), *P-Ample Bundles and Their Chern Classes*; [Keeler 2003](https://doi.org/10.1016/s0021-8693(02)00557-4), *Ample filters of invertible sheaves*; [Hartshorne 1966](https://doi.org/10.1007/bf02684806), *Ample vector bundles*


### Iterated Frobenius Twists, Minimum Quotient Degree on Curves, and Serre Twist Generation

`PaperLib.AlgebraicGeometry.Positivity.FrobeniusTwist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Positivity/FrobeniusTwist.lean) · 27 public theorems · 26 definitions · 1,303 lines

Flags: 1 formalization caveat

In positive characteristic $p$, pulling back a finite locally free sheaf $\mathcal{E}$ along the $r$-fold absolute Frobenius endomorphism $F_X^r : X \to X$ yields its **iterated Frobenius twist** $\mathcal{E}^{(p^r)} := (F_X^r)^* \mathcal{E}$ (`FiniteLocallyFreeSheaf.frobeniusTwist`). For an invertible sheaf $\mathcal{L}$, $\mathcal{L}^{(p^r)} \cong \mathcal{L}^{\otimes p^r}$, while on a smooth proper $k$-curve $C$ the minimum degree $\delta_k(\mathcal{E})$ of invertible quotients (`FiniteLocallyFreeSheaf.curveMinQuotientDegree`) shifts additively under line-bundle twists and scales submultiplicatively under finite flat curve morphisms. We also record domain-agnostic global-generation permanence (biproducts, finite free stalk-surjective covers on quasi-compact opens, symmetric power epimorphisms, and Serre's asymptotic global generation under ample twists) used in `PaperLib.AlgebraicGeometry.Positivity.FrobeniusAmple`.

**Main declarations**

- `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.frobeniusTwist`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.frobeniusTwistMap`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.frobeniusTwistFunctor`: iterated Frobenius twist $\mathcal{E}^{(p^r)}$ and compatibility isomorphisms (`frobeniusTwistZeroIso`, `frobeniusTwistSuccIso`, `frobeniusTwistAddIso`, `frobeniusTwistBiprodIso`, `frobeniusTwistTensorIso`, `frobeniusTwistUnitIso`, `frobeniusTwistSymmetricPowerIso`, `frobeniusTwistExteriorPowerIso`, `frobeniusTwistDualIso`, `frobeniusTwistPullbackIso`, `frobeniusTwistRelativeFrobeniusIso`, `frobeniusTwistInvertibleIso`).
- `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.InvertibleQuotientDegrees`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.HasCurveQuotientDegreeAtLeast`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.curveMinQuotientDegree`: minimum quotient degree $\delta_k(\mathcal{E})$ on smooth proper curves, line-bundle twist shift, finite flat pullback inequality, and nef nonnegativity.
- `AlgebraicGeometry.Scheme.Modules.IsGloballyGeneratedOn.biprod`, `AlgebraicGeometry.Scheme.Modules.exists_fin_free_stalkMap_surjective_on`, `InvertibleSheaf.IsAmple.exists_forall_ge_isGloballyGeneratedOn_tensor_npow`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.exists_epi_tensorPow_to_symmetricPower`: global generation of biproducts, finite free stalk-surjective covers over quasi-compact opens, asymptotic global generation under ample twists, and epimorphisms $\mathcal{E}^{\otimes k} \twoheadrightarrow \mathrm{Sym}^k(\mathcal{E})$.

**Literature-linked results**

- *theorem, exact match* — Identification L^(p^r) ≅ L^{⊗ p^r} on invertible sheaves, additive line-bundle twist and finite-flat pullback scaling of curveMinQuotientDegree, nef nonnegativity, and Serre global generation. (27 declarations; Barton 1971; Gieseker 1971; Hartshorne 1977)

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18810-7), *Positivity in Algebraic Geometry II*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Barton 1971](https://doi.org/10.2307/2373385), *Tensor Products of Ample Vector Bundles in Characteristic p*; [Gieseker 1971](https://doi.org/10.1017/s0027763000014380), *P-Ample Bundles and Their Chern Classes*; [Hartshorne 1966](https://doi.org/10.1007/bf02684806), *Ample vector bundles*


### Fujita's Freeness and Ampleness Conjectures

`PaperLib.AlgebraicGeometry.Positivity.Fujita` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Positivity/Fujita.lean) · 23 public theorems · 6 definitions · 482 lines

Flags: states conjecture(s)

This module formalizes **Fujita's Freeness Conjecture** and **Fujita's Ampleness Conjecture** as `Prop` predicates (following the `Mathlib` `RiemannHypothesis` pattern), together with conditional reductions proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), unconditional proofs on $\mathbb{P}^1_k$ ($d = 1$), and `[Nontrivial]` boundary-sharpness witnesses on $\mathbb{P}^1_{\mathbb{Q}}$.

**Main definitions**

- `PaperLib.AlgebraicGeometry.Scheme.FujitaFreenessConjectureAt`, `PaperLib.AlgebraicGeometry.Scheme.FujitaFreenessConjectureFor`, `PaperLib.AlgebraicGeometry.Scheme.FujitaFreenessConjecture`: scheme-level, fixed-dimension smooth projective variety, and global statements of Fujita's Freeness Conjecture.
- `PaperLib.AlgebraicGeometry.Scheme.FujitaAmplenessConjectureAt`, `PaperLib.AlgebraicGeometry.Scheme.FujitaAmplenessConjectureFor`, `PaperLib.AlgebraicGeometry.Scheme.FujitaAmplenessConjecture`: scheme-level, fixed-dimension smooth projective variety, and global statements of Fujita's Ampleness Conjecture.

**Main results**

- `PaperLib.AlgebraicGeometry.Scheme.fujitaFreenessConjectureAt_def`, `PaperLib.AlgebraicGeometry.Scheme.fujitaFreenessConjectureAt_iff`, `PaperLib.AlgebraicGeometry.Scheme.fujitaFreenessConjectureAt_iff_forall_isGloballyGenerated`, `PaperLib.AlgebraicGeometry.Scheme.fujitaFreenessConjectureFor_def`, `PaperLib.AlgebraicGeometry.Scheme.fujitaFreenessConjectureFor_iff`, `PaperLib.AlgebraicGeometry.Scheme.fujitaFreenessConjecture_def`, `PaperLib.AlgebraicGeometry.Scheme.fujitaFreenessConjecture_iff`, `PaperLib.AlgebraicGeometry.Scheme.fujitaAmplenessConjectureAt_def`, `PaperLib.AlgebraicGeometry.Scheme.fujitaAmplenessConjectureAt_iff`, `PaperLib.AlgebraicGeometry.Scheme.fujitaAmplenessConjectureAt_iff_forall_isVeryAmpleOver`, `PaperLib.AlgebraicGeometry.Scheme.fujitaAmplenessConjectureFor_def`, `PaperLib.AlgebraicGeometry.Scheme.fujitaAmplenessConjectureFor_iff`, `PaperLib.AlgebraicGeometry.Scheme.fujitaAmplenessConjecture_def`, `PaperLib.AlgebraicGeometry.Scheme.fujitaAmplenessConjecture_iff`: definitional and sheaf-level characterizations of Fujita's conjectures.
- `PaperLib.AlgebraicGeometry.Scheme.fujitaFreenessConjectureAt_of_forall_nef_baseLocus_eq_empty`, `PaperLib.AlgebraicGeometry.Scheme.fujitaFreenessConjectureAt_of_forall_baseLocus_eq_empty`, `PaperLib.AlgebraicGeometry.Scheme.fujitaAmplenessConjectureAt_of_forall_isAmple_isVeryAmpleOver`, `PaperLib.AlgebraicGeometry.Scheme.FujitaAmplenessConjectureAt.baseLocus_eq_empty`, `PaperLib.AlgebraicGeometry.Scheme.FujitaAmplenessConjectureAt.isGloballyGenerated`: conditional reductions (nef implies basepoint-free, ample implies very ample) and global-generation consequences for $m \ge d + 2$, proved unconditionally under standard Lean axioms.
- `PaperLib.AlgebraicGeometry.Scheme.fujitaFreenessConjectureAt_projectiveLine`, `PaperLib.AlgebraicGeometry.Scheme.fujitaAmplenessConjectureAt_projectiveLine`: unconditional proofs of both conjectures on $\mathbb{P}^1_k$ ($d = 1$) over any field $k$.
- `PaperLib.AlgebraicGeometry.Scheme.fujitaFreeness_sharpness_projectiveLine_rat`, `PaperLib.AlgebraicGeometry.Scheme.fujitaAmpleness_sharpness_projectiveLine_rat`: `[Nontrivial]` boundary-sharpness witnesses on $\mathbb{P}^1_{\mathbb{Q}}$ at $m = d = 1$ and $m = d + 1 = 2$.

**Literature-linked results**

- *conjecture, exact match* — Open global Fujita Freeness conjecture asserting empty base locus (global generation) of K_X + m L for m >= dim(X) + 1 and ample L on smooth projective varieties. (1 declaration; Fujita 2018; Lazarsfeld 2004)
- *conjecture, exact match* — Open global Fujita Ampleness conjecture asserting very ampleness of K_X + m L for m >= dim(X) + 2 and ample L on smooth projective varieties. (1 declaration; Fujita 2018; Lazarsfeld 2004)
- *theorem, exact match* — Global-generation and very-ampleness equivalences, conditional reductions, unconditional proof of Fujita freeness (m >= 2) and ampleness (m >= 3) on P^1_k, and m = 1, 2 sharpness on P^1_Q. (23 declarations; Fujita 2018; Lazarsfeld 2004)

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18810-7), *Positivity in Algebraic Geometry II*; [Hacon & Kovács 2010](https://doi.org/10.1007/978-3-0346-0290-7), *Classification of Higher Dimensional Algebraic Varieties*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fujita 2018](https://doi.org/10.2969/aspm/01010167), *On Polarized Manifolds Whose Adjoint Bundles Are Not Semipositive*


### Logarithmic General Type, Entire Curves, and the Green--Griffiths--Lang Conjecture

`PaperLib.AlgebraicGeometry.Positivity.GreenGriffithsLang` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Positivity/GreenGriffithsLang.lean) · 58 public theorems · 13 definitions · 836 lines

Flags: states conjecture(s)

This module develops three related topics in algebraic positivity and complex hyperbolicity, all proved under standard Lean axioms:

1. **Logarithmic canonical classes and varieties of log general type (`Scheme.logCanonicalClass`, `Scheme.IsLogGeneralType`)**:
- For a smooth scheme $X$ over a ring $R$ and an effective Cartier boundary divisor $D$ cut out by $I \subseteq \mathcal{O}_X$, `Scheme.logCanonicalClass R X hD` is the Picard class $[\omega_{X/R} \otimes \mathcal{O}_X(D)] \in \mathrm{Pic}(X)$, specializing to the canonical class when $I = \top$ ($D = 0$).
- Over a field $k$, `Scheme.IsLogGeneralType k X d hD` asserts that `X.logCanonicalClass k hD` is big of dimension $d$ over $k$, specializing to `Scheme.IsOfGeneralType k X d` at the trivial boundary $I = \top$.
- Bridge to `LineBundleClass.IsAmpleModulo`: if $(K_X + D)^m = A + E$ ($m \ge 1$) with $A$ ample and $E$ an effective Cartier divisor supported in $Z$, then `logCanonicalClass` is ample modulo $Z$; on an integral $k$-scheme with an ample big class and $Z \ne X$, ampleness modulo $Z$ implies log general type; and for any closed immersion $\iota : V \hookrightarrow X$ of an integral $k$-scheme not landing inside $Z$, $\iota^*(K_X + D)$ is big on $V$.
2. **Holomorphic entire curves, exceptional locus, and Brody hyperbolicity**:
- `EntireCurve X`: morphisms $\gamma : \mathbb{C}^{\mathrm{an}} \to X$ in `LocallyRingedSpace` commuting with the structure morphisms to $\mathrm{Spec}\,\mathbb{C}$, with extensionality and covariant pushforward `EntireCurve.comp` along $\mathbb{C}$-morphisms.
- `EntireCurve.IsNonconstant`, `entireCurveUnion`, the Zariski-closed exceptional locus `entireCurveLocus X := closure (entireCurveUnion X)`, and `IsBrodyHyperbolic X` (absence of non-constant entire curves, equivalently `entireCurveLocus X = \emptyset`), together with functoriality along $\mathbb{C}$-morphisms injective on underlying points.
3. **Canonical open Green--Griffiths--Lang Conjecture (`Prop`) and unconditional witnesses**:
- `GreenGriffithsLangFor X d` ($X$ is of general type of dimension $d$ iff `entireCurveLocus X ≠ Set.univ`), directional predicates `StrongGreenGriffithsFor` and `ConverseGreenGriffithsLangFor`, and the global `GreenGriffithsLangConjecture : Prop` over all smooth proper geometrically integral complex varieties of dimension $d \ge 1$, together with (under standard Lean axioms) conditional corollaries.
- Unconditional `[Nontrivial]` witnesses: `Spec ℂ` is Brody hyperbolic with empty `entireCurveLocus`, whereas an explicit non-constant entire curve $\mathbb{C} \to \mathbb{P}^1_{\mathbb{C}}$ built from `complexAffineSpaceComparison 1` and the standard affine chart hits infinitely many points, showing $\neg \mathrm{IsBrodyHyperbolic}(\mathbb{P}^1_{\mathbb{C}})$, `entireCurveLocus (projectiveLine ℂ) = Set.univ`, and unconditionally `GreenGriffithsLangFor (projectiveLine ℂ) 1`.

**Main declarations**

- `AlgebraicGeometry.Scheme.logCanonicalClass`, `AlgebraicGeometry.Scheme.logCanonicalClass_top`, `AlgebraicGeometry.Scheme.IsLogGeneralType`, `AlgebraicGeometry.Scheme.isLogGeneralType_top_iff`.
- `AlgebraicGeometry.Scheme.isAmpleModulo_logCanonicalClass_of_pow_eq_mul`, `AlgebraicGeometry.Scheme.isLogGeneralType_of_isAmpleModulo`, `AlgebraicGeometry.Scheme.isBig_pullback_logCanonicalClass_of_isClosedImmersion`.
- `AlgebraicGeometry.EntireCurve`, `AlgebraicGeometry.EntireCurve.comp`, `AlgebraicGeometry.EntireCurve.IsNonconstant`, `AlgebraicGeometry.entireCurveUnion`, `AlgebraicGeometry.entireCurveLocus`, `AlgebraicGeometry.IsBrodyHyperbolic`, `AlgebraicGeometry.image_entireCurveLocus_subset`.
- `AlgebraicGeometry.GreenGriffithsLangFor`, `AlgebraicGeometry.StrongGreenGriffithsFor`, `AlgebraicGeometry.ConverseGreenGriffithsLangFor`, `AlgebraicGeometry.GreenGriffithsLangConjecture`, `AlgebraicGeometry.GreenGriffithsLangConjecture.entireCurveLocus_ne_univ_of_isOfGeneralType`, `AlgebraicGeometry.GreenGriffithsLangConjecture.isOfGeneralType_of_isBrodyHyperbolic`.
- `AlgebraicGeometry.isBrodyHyperbolic_spec_complex`, `AlgebraicGeometry.entireCurveLocus_spec_complex`, `AlgebraicGeometry.projectiveLineEntireCurve`, `AlgebraicGeometry.not_isBrodyHyperbolic_projectiveLine_complex`, `AlgebraicGeometry.entireCurveLocus_projectiveLine_complex`, `AlgebraicGeometry.greenGriffithsLangFor_projectiveLine_complex`.

**Literature-linked results**

- *conjecture, exact match* — Open Green-Griffiths-Lang conjecture characterizing complex smooth proper varieties of general type via Zariski degeneracy of entire holomorphic curves. (1 declaration; Green & Griffiths 1980; Vojta 1987; Demailly 2011)
- *theorem, exact match* — Bridge between log general type and IsAmpleModulo, Zariski closedness and functoriality of entireCurveLocus, Brody hyperbolicity implications, and unconditional verification on P^1_C. (58 declarations; Green & Griffiths 1980; Vojta 1987; Demailly 2011)

**Sources**: [Vojta 1987](https://doi.org/10.1007/bfb0072989), *Diophantine Approximations and Value Distribution Theory*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18810-7), *Positivity in Algebraic Geometry II*; [Hacon & Kovács 2010](https://doi.org/10.1007/978-3-0346-0290-7), *Classification of Higher Dimensional Algebraic Varieties*; [Green & Griffiths 1980](https://doi.org/10.1007/978-1-4613-8109-9_4), *Two Applications of Algebraic Geometry to Entire Holomorphic Mappings*; [Demailly 2011](https://doi.org/10.4310/pamq.2011.v7.n4.a6), *Holomorphic Morse Inequalities and the Green-Griffiths-Lang Conjecture*


### Frobenius Base-Locus Invariance and Birkar's Real Augmented Base Locus

`PaperLib.AlgebraicGeometry.Positivity.RealBaseLocus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Positivity/RealBaseLocus.lean) · 60 public theorems · 8 definitions · 998 lines

Frobenius invariance and squeeze reduction for stable and rational base loci, Birkar's real augmented base locus $\mathbf{B}_+(\xi)$ on $\mathbb{R} \otimes_{\mathbb{Z}} \mathrm{Pic}(X)$ with floor-rounding characterization, Cartier/real-Cartier Picard bridges, finite-pullback reduction, and `[Nontrivial]` separation witnesses on $\mathbb{P}^1_K$.

**Main declarations**

- `AlgebraicGeometry.Scheme.Hom.epi_of_surjective_of_isReduced`
- `TauCeti.AlgebraicGeometry.LineBundleClass.stableBaseLocus_pullback_frobenius`, `qStableBaseLocus_qPullback_frobenius`, `augmentedBaseLocus_qPullback_frobenius`, `stableBaseLocus_pullback_eq_of_comp`, `stableBaseLocus_pullback_eq_of_comp_eq_frobenius`
- `TauCeti.AlgebraicGeometry.LineBundleClass.toRealPicard`, `rPullback`, `IsRAmple`, `rAugmentedBaseLocus`, `rAugmentedBaseLocus_toRealPicard`, `exists_sum_smul_isAmple`, `rAugmentedBaseLocus_eq_iInter_floor`, `rAugmentedBaseLocus_rPullback_eq_of_isFinite`
- `TauCeti.AlgebraicGeometry.Scheme.RatCartierDivisor.toQPicard`, `TauCeti.AlgebraicGeometry.Scheme.RealCartierDivisor.toRealPicard`, `TauCeti.AlgebraicGeometry.Scheme.RealCartierDivisor.rAugmentedBaseLocus_pullback_eq_of_isFinite`

**Literature-linked results**

- *theorem, exact match* — Frobenius pullback invariance of stable/augmented base loci, floor-rounding characterization of rAugmentedBaseLocus, finite-morphism pullback invariance, and separation witnesses on P^1. (60 declarations; Birkar 2016; Cascini, McKernan & Mustaţă 2013; Ein, Lazarsfeld, Mustaţă et al. 2006)

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18810-7), *Positivity in Algebraic Geometry II*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Birkar 2016](https://doi.org/10.1007/s00208-016-1441-y), *The augmented base locus of real divisors over arbitrary fields*; [Cascini, McKernan & Mustaţă 2013](https://doi.org/10.1017/s0013091513000916), *The Augmented Base Locus in Positive Characteristic*; [Ein, Lazarsfeld, Mustaţă et al. 2006](https://doi.org/10.5802/aif.2225), *Asymptotic invariants of base loci*


### Seshadri Constants, Blowup Nef Thresholds, and Seshadri's Positivity Criterion

`PaperLib.AlgebraicGeometry.Positivity.Seshadri` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Positivity/Seshadri.lean) · 34 public theorems · 4 definitions · 805 lines

Flags: 1 formalization caveat

This module develops the real-analytic, convex-geometric, and scheme-theoretic theory of Seshadri constants on real numerical quotients (Néron–Severi spaces) and Picard groups of schemes:

1. **Admissible Seshadri thresholds and Seshadri constants**: the threshold set `TauCeti.seshadriThresholdSet`, the extended Seshadri constant `TauCeti.ennrealSeshadriConstant` in `ℝ≥0∞`, and the real Seshadri constant `TauCeti.seshadriConstant` in `ℝ` with respect to a curve family `S ⊆ M` and multiplicity function `μ : M → ℝ`.
2. **Threshold attainment, curve-ratio duality, superadditivity, concavity, and degree bounds**: closed-interval structure `seshadriThresholdSet b S μ z = Set.Icc 0 (seshadriConstant b S μ z)`, the curve-ratio infimum formula `seshadriConstant_eq_sInf` over `TauCeti.seshadriRatioSet`, agreement with `TauCeti.ennrealSeshadriConstant`, nonnegative homogeneity, superadditivity, concavity, and self-intersection upper bounds `(Iz / ex) ^ (1 / (d : ℝ))`.
3. **Seshadri's criterion for the interior of the nef cone and blowup intersection laws**: characterization of `interior (nefCone b S)` via positivity of `seshadriConstant` against a continuous strictly positive functional slicing `(moriCone b S).closure`, the scheme blowup exceptional intersection formula on `AlgebraicGeometry.Scheme.IdealSheafData.blowup`, and exact Seshadri evaluations on `TauCeti.AlgebraicGeometry.projectiveLine` providing `[Nontrivial]` witnesses over `ℚ`.

**Main declarations**

- `TauCeti.seshadriThresholdSet`, `TauCeti.ennrealSeshadriConstant`, `TauCeti.seshadriConstant`, `TauCeti.seshadriRatioSet`: admissible Seshadri thresholds, extended and real Seshadri constants, and curve-multiplicity ratio sets.
- `TauCeti.nonempty_seshadriThresholdSet`, `TauCeti.bddAbove_seshadriThresholdSet`, `TauCeti.seshadriConstant_nonneg`, `TauCeti.seshadriConstant_mem_seshadriThresholdSet`, `TauCeti.seshadriThresholdSet_eq_Icc`, `TauCeti.seshadriConstant_eq_sInf`, `TauCeti.ennrealSeshadriConstant_eq_ofReal`: threshold attainment and curve-quotient duality.
- `TauCeti.seshadriConstant_smul`, `TauCeti.seshadriConstant_add_ge`, `TauCeti.seshadriConstant_combo_ge`, `TauCeti.seshadriConstant_pow_mul_le`, `TauCeti.seshadriConstant_le_rpow`: homogeneity, superadditivity, concavity, and self-intersection upper bounds.
- `TauCeti.mem_interior_nefCone_iff_seshadriConstant_pos`: Seshadri's positivity criterion for the interior of `TauCeti.nefCone`.
- `TauCeti.AlgebraicGeometry.LineBundleClass.intersectionNumber_blowup_exceptional`, `TauCeti.AlgebraicGeometry.LineBundleClass.intersectionNumber_blowup_exceptional_nonneg_iff`: scheme blowup exceptional intersection identity and nef-threshold ratio inequality.
- `TauCeti.AlgebraicGeometry.projectiveLine.seshadriConstant_twistingSheaf`, `TauCeti.AlgebraicGeometry.projectiveLine.seshadriConstant_twistingSheaf_one_pos`, `TauCeti.AlgebraicGeometry.projectiveLine.seshadriConstant_twistingSheaf_zero`, `TauCeti.AlgebraicGeometry.projectiveLine.exists_seshadriConstant_pos_rat`, `TauCeti.AlgebraicGeometry.projectiveLine.exists_seshadriConstant_eq_zero_rat`: projective-line Seshadri evaluations and `[Nontrivial]` witnesses over `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Closed-interval attainment, infimum-over-curves duality, superadditivity, concavity, degree-(1/d) upper bound, Seshadri's criterion for interior(nefCone), and blowup/P^1 evaluations. (34 declarations; Lazarsfeld 2004; Bauer, Di Rocco, Harbourne et al. 2009)

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Bauer, Di Rocco, Harbourne et al. 2009](https://doi.org/10.1090/conm/496/09718), *A primer on Seshadri constants*


### Snapper–Kleiman Intersection, Multivariate Finite Difference, and Hilbert Polynomial Bridges

`PaperLib.AlgebraicGeometry.Positivity.SnapperInterop.SnapperEulerBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Positivity/SnapperInterop/SnapperEulerBridge.lean) · 25 public theorems · 4 definitions · 803 lines

This module bridges the two parallel Kleiman–Snapper intersection stacks (`snapperDiff` / `hilbertPoly` in `TangentPositivity.SnapperIntersection` and `snapperIntersection` / `snapperSheaf` in `NonarchimedeanMongeAmpere.GP.SnapperInvariant`), together with Kleiman nef nonnegativity (`TangentPositivity.KleimanAmpleness`) and asymptotic Euler-characteristic normalization, proved completely under standard Lean axioms:

1. **Sheaf-level and top-intersection identification**: Descends `sheafChi k (F ⊗ L.obj)` to `sheafChiTensorClass` on `LineBundleClass X`, proves agreement with `eulerCharTensorClass` above `topologicalKrullDim X`, and proves `snapperSheaf k m n F Ls = snapperDiff k (List.ofFn Ls) F` and `snapperIntersection k n Ls = snapperDiff k (List.ofFn Ls) (𝟙_ X.Modules)`.
2. **Multivariate Euler-characteristic finite differences**: Defines single-coordinate backward differences `backwardDiff` and iterated multivariate finite differences `iteratedFiniteDiff`, proves commutativity of `backwardDiff`, links `backwardDiff` to `iteratedFiniteDiff`, proves the inclusion–exclusion alternating-sum formula, and establishes `Δ_1 ⋯ Δ_n χ(X, F ⊗ L_1^{⊗ m_1} ⊗ ⋯ ⊗ L_n^{⊗ m_n}) = snapperDiff k (List.ofFn Ls) F` for every shift `m : Fin n → ℤ` (and `= snapperIntersection k n Ls` for `F = 𝒪_X`).
3. **Hilbert-polynomial leading coefficient and asymptotics**: Identifies `(hilbertPoly k d (𝟙_ X.Modules) L).coeff d = (L^d) / d!`, proves the explicit $O(m^{d-1})$ polynomial remainder bound on $\chi(X, L^{\otimes m}) - (L^d / d!) m^d$, and proves the $d!$-normalized asymptotic limit $d! \, \chi_{\le d}(X, L^{\otimes m}) / m^d \to \mathrm{snapperIntersection}_k(L, \dots, L)$.
4. **Multilinearity, symmetry, projection-formula, and Kleiman nef nonnegativity transfers**: Transfers coordinate tensor-product additivity, dual negation, integer-power scaling, trivial vanishing, and permutation symmetry to `snapperIntersection`; transfers closed-immersion pushforward and proper-morphism Leray formulas between `snapperDiff` and `snapperSheaf` / `snapperIntersection`; transfers Kleiman's nef and ample intersection nonnegativity to `snapperIntersection`; and supplies concrete witnesses on `Spec k` and `ℙ¹_k`.

**Main declarations**

- `AlgebraicGeometry.SnapperInterop.sheafChiTensorClass`
- `AlgebraicGeometry.SnapperInterop.sheafChiTensorClass_def`
- `AlgebraicGeometry.SnapperInterop.sheafChiTensorClass_mk`
- `AlgebraicGeometry.SnapperInterop.sheafChiTensorClass_eq_eulerCharTensorClass`
- `AlgebraicGeometry.SnapperInterop.backwardDiff`
- `AlgebraicGeometry.SnapperInterop.backwardDiff_comm`
- `AlgebraicGeometry.SnapperInterop.iteratedFiniteDiff`
- `AlgebraicGeometry.SnapperInterop.iteratedFiniteDiff_succ_eq_backwardDiff`
- `AlgebraicGeometry.SnapperInterop.iteratedFiniteDiff_one_eq_backwardDiff`
- `AlgebraicGeometry.SnapperInterop.iteratedFiniteDiff_eq_alternating_sum`
- `AlgebraicGeometry.SnapperInterop.snapperSheaf_eq_snapperDiff`
- `AlgebraicGeometry.SnapperInterop.snapperInvariant_eq_snapperIntersection_bridge`
- `AlgebraicGeometry.SnapperInterop.eulerChar_finiteDifference_eq_intersection`
- `AlgebraicGeometry.SnapperInterop.eulerChar_finiteDifference_unit_eq_snapperIntersection`
- `AlgebraicGeometry.SnapperInterop.snapperPoly_leadingCoeff_eq_intersection`
- `AlgebraicGeometry.SnapperInterop.hilbertPoly_asymptotic_remainder_bound`
- `AlgebraicGeometry.SnapperInterop.tendsto_normalized_eulerCharThrough_eq_snapperIntersection`
- `AlgebraicGeometry.SnapperInterop.snapperIntersection_multilinear_symm_transfer`
- `AlgebraicGeometry.SnapperInterop.snapperDiff_pullback_eq_sum_higherDirectImage`
- `AlgebraicGeometry.SnapperInterop.snapperIntersection_pushforward_closedImmersion`
- `AlgebraicGeometry.SnapperInterop.nef_snapperDegree_nonneg_transfer`
- `AlgebraicGeometry.SnapperInterop.ample_snapperIntersection_nonneg_transfer`
- `AlgebraicGeometry.SnapperInterop.nef_ample_snapperIntersection_nonneg_transfer`
- `AlgebraicGeometry.SnapperInterop.spec_field_snapper_bridge_witness`
- `AlgebraicGeometry.SnapperInterop.projectiveLine_snapper_bridge_witness`

**Literature-linked results**

- *theorem, exact match* — Agreement of snapperSheaf and snapperDiff, alternating-sum finite-difference formula Δ_1...Δ_n χ = (L_1 · ... · L_n), d!-normalized Hilbert-polynomial asymptotics, and Kleiman nef nonnegativity. (25 declarations; Lazarsfeld 2004; Berthelot, Grothendieck & Illusie 1971; Hartshorne 1977)

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Berthelot, Grothendieck & Illusie 1971](https://doi.org/10.1007/bfb0066283), *Théorie des Intersections et Théorème de Riemann-Roch*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Volumes of Line Bundles, Bigness, Kodaira's Lemma, and Projective Space

`PaperLib.AlgebraicGeometry.Positivity.Volume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Positivity/Volume.lean) · 55 public theorems · 8 definitions · 1,097 lines

For a scheme $X$ over a field $k$ and $d \in \mathbb{N}$, this module develops the asymptotic volume invariants of Picard line-bundle classes $a \in \mathrm{Pic}(X)$ (`LineBundleClass X`) inside `namespace PaperLib.AlgebraicGeometry.LineBundleClass`:

1. **Cohomology ranks, section-growth guards, volume, and bigness**: isomorphism-invariant cohomology dimensions `PaperLib.AlgebraicGeometry.LineBundleClass.cohomologyFinrank` and finiteness predicates `PaperLib.AlgebraicGeometry.LineBundleClass.FiniteCohomology`, the $[0, \infty]$-valued asymptotic upper limit `PaperLib.AlgebraicGeometry.LineBundleClass.ennrealVolume`, the finiteness guard `PaperLib.AlgebraicGeometry.LineBundleClass.HasBoundedSectionGrowth`, the real volume `PaperLib.AlgebraicGeometry.LineBundleClass.volume`, and bigness `PaperLib.AlgebraicGeometry.LineBundleClass.IsBig`.
2. **Rescaling homogeneity, effective monotonicity, Cartier restriction, and Kodaira's Lemma**: the subsequence upper bound $\mathrm{vol}^{\infty}_{k,d}(X, a^p) \le p^d\, \mathrm{vol}^{\infty}_{k,d}(X, a)$, exact homogeneity on integral schemes under eventual nonzero sections, monotonicity under twisting by classes with nonzero global sections, the effective Cartier restriction inequality `cohomologyFinrank_zero_le_add_pullback_of_isEffectiveCartier`, and Kodaira's Lemma `PaperLib.AlgebraicGeometry.LineBundleClass.exists_ge_exists_section_ne_zero_of_ennrealVolume_pos`.
3. **Projective space computation and witnesses**: exact volume $\mathrm{vol}_{k,d}(\mathbb{P}^d_k, [\mathcal{O}(n)]) = (\max(n, 0))^d$ and bigness characterization $n > 0$ on $\mathbb{P}^d_k = \mathrm{Proj}(\mathrm{Sym}_k(M))$ for a basis of cardinality $d + 1$ ($d \ge 1$), plus witnesses on $\mathbb{P}^1_{\mathbb{Q}}$.

**Main definitions**

- `PaperLib.AlgebraicGeometry.LineBundleClass.cohomologyFinrank`, `PaperLib.AlgebraicGeometry.LineBundleClass.FiniteCohomology`
- `PaperLib.AlgebraicGeometry.LineBundleClass.ennrealVolume`, `PaperLib.AlgebraicGeometry.LineBundleClass.HasBoundedSectionGrowth`
- `PaperLib.AlgebraicGeometry.LineBundleClass.volume`, `PaperLib.AlgebraicGeometry.LineBundleClass.IsBig`
- `PaperLib.AlgebraicGeometry.LineBundleClass.projTwistingClass`

**Main results**

- Inside `namespace PaperLib.AlgebraicGeometry.LineBundleClass`:
- `PaperLib.AlgebraicGeometry.LineBundleClass.ennrealVolume_pow`, `PaperLib.AlgebraicGeometry.LineBundleClass.volume_pow`
- `PaperLib.AlgebraicGeometry.LineBundleClass.ennrealVolume_le_of_mul_exists_ne_zero`
- `cohomologyFinrank_zero_le_add_pullback_of_isEffectiveCartier`
- `PaperLib.AlgebraicGeometry.LineBundleClass.exists_ge_exists_section_ne_zero_of_ennrealVolume_pos`
- `PaperLib.AlgebraicGeometry.LineBundleClass.ennrealVolume_projTwistingClass`, `PaperLib.AlgebraicGeometry.LineBundleClass.volume_projTwistingClass`, `PaperLib.AlgebraicGeometry.LineBundleClass.isBig_projTwistingClass_iff`

**Literature-linked results**

- *theorem, exact match* — Degree-d homogeneity vol(a^p) = p^d vol(a) on integral schemes, effective twist monotonicity, Cartier restriction inequality, Kodaira's lemma, and vol_P^d(O(n)) = max(n, 0)^d. (55 declarations; Lazarsfeld 2004; Hartshorne 1977)

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Divisor-Restriction Telescoping, Numerical Invariance, and Local Lipschitz Continuity of Volume

`PaperLib.AlgebraicGeometry.Positivity.VolumeLipschitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Positivity/VolumeLipschitz.lean) · 45 public theorems · 2 definitions · 1,028 lines

This module establishes quantitative variation and local Lipschitz continuity for asymptotic section volumes of Picard line-bundle classes and cone-monotone homogeneous functionals, proved unconditionally under standard Lean axioms:

1. **Effective Cartier restriction telescoping**: upward cohomology-rank bounds and iterated restriction sums along an effective Cartier divisor $D = V(\mathcal{I}) \hookrightarrow X$ for $e = [\mathcal{I}]^{-1}$, plus asymptotic volume difference bounds.
2. **Numerical invariance of volume**: equality $\mathrm{vol}^{\infty}_{k,d}(X, a \cdot \eta) = \mathrm{vol}^{\infty}_{k,d}(X, a)$ (together with `HasBoundedSectionGrowth`, `volume`, and `IsBig`) on integral $k$-schemes when $H \cdot \eta^s$ and $a^p \cdot H^{-1}$ admit nonzero global sections.
3. **Cone-monotone local Lipschitz continuity**: interior ball sandwich and local Lipschitz bounds, global polynomial Lipschitz bounds and frontier vanishing under directional slice bounds, unique locally Lipschitz extension from dense additive subgroups (`Dense.extend`), and `[Nontrivial]` models on `Fin 2 → ℝ` (`PaperLib.PointedCone.quadAlgVolume`, `PaperLib.PointedCone.interiorJumpVolume`).

**Main definitions**

- `PaperLib.PointedCone.quadAlgVolume`: quadratic volume model `(x₀, x₁) ↦ (max x₀ 0) ^ 2` on `Fin 2 → ℝ`.
- `PaperLib.PointedCone.interiorJumpVolume`: cone-monotone degree-`2` homogeneous model equal to `x₀ ^ 2 + x₁ ^ 2` on the open first quadrant and `0` elsewhere.

**Main results**

- Inside `namespace PaperLib.AlgebraicGeometry.LineBundleClass`:
- `finiteCohomology_zero_of_mul_inv_of_isEffectiveCartier`, `cohomologyFinrank_zero_mul_inv_le_add_pullback_of_isEffectiveCartier`, `finiteCohomology_zero_of_forall_lt_pow_succ_of_isEffectiveCartier`, `cohomologyFinrank_zero_mul_inv_pow_le_sum_of_isEffectiveCartier`, `ennrealVolume_pow_le_add_of_isEffectiveCartier`, `volume_pow_le_add_of_isEffectiveCartier`: effective Cartier restriction telescoping and volume difference bounds.
- `finiteCohomology_mul_pow_iff_of_forall_zpow_hasNonzeroSection`, `ennrealVolume_le_mul_of_forall_zpow_hasNonzeroSection`, `ennrealVolume_mul_eq_of_forall_zpow_hasNonzeroSection`, `hasBoundedSectionGrowth_mul_iff_of_forall_zpow_hasNonzeroSection`, `volume_mul_eq_of_forall_zpow_hasNonzeroSection`, `isBig_mul_iff_of_forall_zpow_hasNonzeroSection`: numerical invariance of volume and bigness.
- Inside `namespace PaperLib.PointedCone`:
- `le_and_le_of_closedBall_subset`, `abs_sub_le_pow_sub_one_of_closedBall_subset`, `abs_sub_le_mul_norm_of_closedBall_subset`, `locallyLipschitzOn_interior`: interior ball sandwich and local Lipschitz regularity on cone interiors.
- `eq_zero_of_mem_frontier`, `abs_sub_le_of_add_smul_sub_le`, `lipschitzOnWith_closedBall_of_add_smul_sub_le`, `locallyLipschitz_of_add_smul_sub_le`, `continuous_of_add_smul_sub_le`, `eq_zero_of_mem_frontier_of_add_smul_sub_le`: global polynomial Lipschitz bounds and frontier vanishing.
- `lipschitzOnWith_ball_extend`, `locallyLipschitz_extend`, `continuous_extend_of_bounded_lipschitz`, `extend_coe_eq_of_bounded_lipschitz`, `extend_nonneg_of_bounded_lipschitz`, `existsUnique_continuous_eq_of_bounded_lipschitz`: unique locally Lipschitz extension from dense additive subgroups.
- `quadAlgVolume_nonneg`, `quadAlgVolume_mono`, `quadAlgVolume_smul`, `closedBall_one_one_subset_positive`, `quadAlgVolume_add_smul_one_one_sub_le`, `locallyLipschitz_quadAlgVolume`, `continuous_quadAlgVolume`: properties of `quadAlgVolume`.
- `interiorJumpVolume_nonneg`, `interiorJumpVolume_mono`, `interiorJumpVolume_smul`, `locallyLipschitzOn_interior_interiorJumpVolume`, `zero_one_mem_frontier_positive`, `not_continuousAt_interiorJumpVolume_zero_one`: sharpness witness showing boundary discontinuity.

**Sources**: Lazarsfeld 2004, *Positivity in Algebraic Geometry. I. Classical Setting: Line Bundles and Linear Series*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Simon 2011](https://doi.org/10.1017/cbo9780511910135), *Convexity: An Analytic Viewpoint*


### Global Generation on Opens, Viehweg Weak Positivity, and Nef Locally Free Sheaves

`PaperLib.AlgebraicGeometry.Positivity.WeakPositivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Positivity/WeakPositivity.lean) · 55 public theorems · 8 definitions · 1,425 lines

Let $X$ be a scheme and $U \subseteq X$ an open subset. An $\mathcal{O}_X$-module $\mathcal{F}$ is **globally generated over $U$** (`AlgebraicGeometry.Scheme.Modules.IsGloballyGeneratedOn`) if at every $x \in U$, $\mathcal{F}_x$ is generated over $\mathcal{O}_{X,x}$ by germs of global sections. A finite locally free sheaf $\mathcal{E}$ on $X$ is **weakly positive over $U$** (`FiniteLocallyFreeSheaf.IsWeaklyPositiveOn`) in Viehweg's sense if for some ample invertible sheaf $\mathcal{H}$ and every $\alpha > 0$ there exists $\beta > 0$ with $\mathrm{Sym}^{\alpha k}(\mathcal{E}) \otimes \mathcal{H}^{\otimes k}$ globally generated over $U$ for all $k > 0$ divisible by $\beta$. On a $k$-scheme $X$, $\mathcal{E}$ is **nef** (`FiniteLocallyFreeSheaf.IsNef`) if every invertible quotient of $\gamma^* \mathcal{E}$ on a smooth proper $k$-curve $\gamma : C \to X$ has nonnegative Euler-characteristic degree.

**Main declarations**

- `AlgebraicGeometry.Scheme.Modules.IsGloballyGeneratedOn`: global generation over an open subset, permanence under quotients/tensors/symmetric powers/pullbacks, equivalence with `InvertibleSheaf.IsGloballyGenerated` at `⊤`, twisted global generation of `σ_* 𝒪_Y` for finite morphisms, and affine twisted-pushforward transfer.
- `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.IsWeaklyPositiveOnWith`, `IsWeaklyPositiveOn`, `IsWeaklyNegativeOn`: Viehweg weak positivity and weak negativity, ample-bundle independence, ampleness of ample $\otimes$ weakly positive line bundles, quotient permanence, and trace-splitting ascent and descent along finite morphisms.
- `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.IsNef`: nefness of finite locally free sheaves, pullback/quotient permanence, curve-lift descent, weak positivity implies nefness, and $\mathbb{P}^1_K$ witnesses.

**Literature-linked results**

- *theorem, exact match* — Polarization independence of weak positivity, quotient/symmetric-power permanence, finite trace-splitting ascent and descent, ampleness of ample ⊗ weakly positive, and weak positivity => nef. (55 declarations; Viehweg 1995; Viehweg 2018; Lazarsfeld 2004)

**Sources**: [Viehweg 1995](https://doi.org/10.1007/978-3-642-79745-3), *Quasi-projective Moduli for Polarized Manifolds*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18810-7), *Positivity in Algebraic Geometry II*; [Viehweg 2018](https://doi.org/10.2969/aspm/00110329), *Weak Positivity and the Additivity of the Kodaira Dimension for Certain Fibre Spaces*


