# Projective Bundle

Area `PaperLib.AlgebraicGeometry.ProjectiveBundle` of DeepMind's PaperLib: 10 modules, 499 public theorems, 96 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 31 | Grothendieck Projective Bundles, Twisting Sheaves, and Quotient Functoriality |
| `ConicBundle` | 62 | Conic Bundles, Grothendieck Pushforwards, Fubini–Study Integrals, and Toroidal Quotients |
| `GammaFiltration/KarpenkoTorsion` | 25 | Split Codimension Filtrations, Karpenko Torsion Bounds, and Quillen Submodule Indices |
| `GammaFiltration/TruncatedRing` | 57 | Truncated Product Grothendieck Rings and Line-Bundle Chern Classes |
| `GrothendieckRing` | 67 | Grothendieck Projective Bundle Algebras, Leray–Hirsch Modules, and Segre Classes |
| `NeronSeveri` | 71 | Projective Bundle Néron–Severi Numerical Descent and Hyperbolic Plane Splittings |
| `Positivity` | 48 | Projective Bundle Positivity Cones, Kodaira's Lemma, and Höring–Liu–Shao Twists |
| `RuledLattice` | 54 | Ruled Surface Intersection Lattices, Integral Parity Classification, and Ruling Fibres |
| `RuledScheme` | 50 | Picard Splittings along Sections and the Untwisted Product Ruled Scheme $\mathbb{F}_{0, R}$ |
| `Tower` | 34 | Iterated $\mathbb{P}^1$-Bundles and Towers of Projective Lines |

### Grothendieck Projective Bundles, Twisting Sheaves, and Quotient Functoriality

`PaperLib.AlgebraicGeometry.ProjectiveBundle.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveBundle/Basic.lean) · 31 public theorems · 6 definitions · 603 lines

Building on the relative projective bundle construction `AlgebraicGeometry.Scheme.projectiveBundle` from `PaperLib.AlgebraicGeometry.Morphisms.ProjectiveBundle`, this module develops the invertible twisting-sheaf and Picard-class calculus on $\mathbb{P}_X(\mathcal{E})$, the symmetric-power pushforward comparison morphisms $\mathrm{Sym}^j_{\mathcal{O}_X}(\mathcal{E}) \to (\pi_{\mathcal{E}})_* \mathcal{O}_{\mathbb{P}_X(\mathcal{E})}(j)$, the general affine-base scheme isomorphism, finiteness and properness bridges for finite locally free sheaves, and degreewise epimorphism preservation together with contravariant functoriality of quotient closed immersions $\mathbb{P}_X(\varphi)$.

**Main declarations**

- `AlgebraicGeometry.Scheme.projectiveBundleTwistingInvertibleSheaf`, `AlgebraicGeometry.Scheme.projectiveBundleTwistingClass`: bundled invertible twisting sheaves $\mathcal{O}_{\mathbb{P}_X(\mathcal{E})}(n)$ and their Picard classes in $\mathrm{Pic}(\mathbb{P}_X(\mathcal{E}))$.
- `AlgebraicGeometry.Scheme.projectiveBundleTwistingSheafMul`, `AlgebraicGeometry.Scheme.projectiveBundleTwistingSheafTensorProductIso`, `AlgebraicGeometry.Scheme.projectiveBundleTwistingClass_eq_zpow`, `AlgebraicGeometry.Scheme.projectiveBundleTwistingClass_zero`, `AlgebraicGeometry.Scheme.projectiveBundleTwistingClass_add`: chartwise section multiplication, tensor-product isomorphisms $\mathcal{O}(m) \otimes \mathcal{O}(n) \cong \mathcal{O}(m + n)$, and integer power laws $[\mathcal{O}(n)] = [\mathcal{O}(1)]^n$.
- `AlgebraicGeometry.Scheme.projectiveBundleSymToTwistingSheaf`, `AlgebraicGeometry.Scheme.π_app_projectiveBundleSymToTwistingSheaf_app`, `AlgebraicGeometry.Scheme.projectiveBundleTwistingSheafMul_symToTwistingSheaf_app`: the symmetric-power pushforward comparison morphism $\mathrm{Sym}^j_{\mathcal{O}_X}(\mathcal{E}) \to (\pi_{\mathcal{E}})_* \mathcal{O}_{\mathbb{P}_X(\mathcal{E})}(j)$, its affine-chart fraction description $a \mapsto a / 1$, and its compatibility with symmetric-power multiplication.
- `AlgebraicGeometry.Scheme.projectiveBundleAffineIso`, `AlgebraicGeometry.Scheme.quasiCompact_projectiveBundleToBase`, `AlgebraicGeometry.Scheme.locallyOfFiniteType_projectiveBundleToBase`, `TauCeti.AlgebraicGeometry.FiniteLocallyFreeSheaf.isFiniteType_toQuasicoherent_obj`, `TauCeti.AlgebraicGeometry.QuasicoherentSheaf.isFiniteType_of_isFiniteLocallyFree`: general affine-base comparison with $\mathrm{Proj}$ and properness/projectivity bridges for finite locally free sheaves.
- `AlgebraicGeometry.Scheme.epi_symmetricPower_map_of_epi`, `AlgebraicGeometry.Scheme.epi_gradedSymmetricAlgebra_map_hom`, `AlgebraicGeometry.Scheme.projectiveBundleMapOfEpi_id`, `AlgebraicGeometry.Scheme.projectiveBundleMapOfEpi_comp`: epimorphism preservation in all symmetric degrees and contravariant functoriality of $\mathbb{P}_X(\varphi)$.

**Sources**: [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


### Conic Bundles, Grothendieck Pushforwards, Fubini–Study Integrals, and Toroidal Quotients

`PaperLib.AlgebraicGeometry.ProjectiveBundle.ConicBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveBundle/ConicBundle.lean) · 62 public theorems · 8 definitions · 986 lines

Flags: 1 formalization caveat

Three facets of projective conic bundles inside rank-three Grothendieck projective bundles:

1. **Rank-three Grothendieck conic pushforwards & rank-two flat vanishing**: $P_c(X) = X^3 - c_0 X^2 + c_1 X - c_2$, cubic relation, top-degree pushforwards, `conicDivisorClass`, `conicDiscriminantClass`, $\pi_*(\xi_c^2 [X]) = c_0 - K_S = -4 K_S - c_1(\Delta)$, $3\pi_*(\xi_c^2 [X]) = 4 c_0 + c_1(\Delta)$, and rank-two flat vanishing.
2. **Smooth conic Fubini–Study curvature integral**: integrability, total area $2$, and coordinate curvature integral $\frac{2}{3}\delta_{ij}$ on `standardConicParam` with `conicFubiniStudyWeight`.
3. **Toroidal $\mathbb{Q}$-conic bundle quotient**: `toroidalConicAction` of $\mathrm{ZMod}\, m$ on $\mathbb{P}^1(\mathbb{C}) \times \mathbb{C}^2$ over `baseCyclicAction`, $A_{m-1}$ invariants, isolated fixed points $([0:1], 0), ([1:0], 0)$ for $m \ge 2, \gcd(m, |b|) = 1$, triviality iff $m = 1$, and concrete witnesses.

**Main declarations**

- `grothendieckChernPoly_fin_three`, `tautologicalClass_cube_fin_three`, `relPushforward_one_fin_three`, `relPushforward_tautologicalClass_fin_three`, `relPushforward_tautologicalClass_sq_fin_three`, `relPushforward_tautologicalClass_cube_fin_three`, `conicDivisorClass`, `conicDiscriminantClass`, `relPushforward_conicCanonical_sq`, `relPushforward_conicCanonical_sq_eq_discriminant`, `three_mul_relPushforward_conicCanonical_sq`, `relPushforward_conicCanonical_sq_eq_div_three`, `tautologicalClass_sq_eq_zero_of_chern_zero`, `neg_two_mul_tautologicalClass_sq_eq_zero`.
- `standardConicParam`, `standardConicParam_sq_sum_eq_zero`, `standardConicParam_normSq_sum`, `conicFubiniStudyWeight`, `integrable_conicFubiniStudyWeight`, `conicFubiniStudy_totalArea`, `integrable_conicFubiniStudy_coordKernel`, `conicFubiniStudy_coordIntegral_eq_two_thirds`.
- `toroidalRootOfUnity`, `baseCyclicAction`, `baseCyclicAction_fst_pow`, `baseCyclicAction_snd_pow`, `baseCyclicAction_mul`, `toroidalConicAction`, `toroidalConicAction_zero`, `toroidalConicAction_add`, `toroidalConicAction_fixed_mk_iff`, `toroidalConicAction_fixed_iff`, `toroidalConicAction_eq_id_iff`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Sarkisov 1983](https://doi.org/10.1070/im1983v020n02abeh001354), *On conic bundle structures*; [Beauville 1977](https://doi.org/10.24033/asens.1329), *Variétés de Prym et jacobiennes intermédiaires*


### Split Codimension Filtrations, Karpenko Torsion Bounds, and Quillen Submodule Indices

`PaperLib.AlgebraicGeometry.ProjectiveBundle.GammaFiltration.KarpenkoTorsion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveBundle/GammaFiltration/KarpenkoTorsion.lean) · 25 public theorems · 8 definitions · 749 lines

This module develops the split codimension ideal filtration on `TruncatedProdGrothendieckRing`, Karpenko's exact filtration-index torsion identity for compatible filtrations of abelian groups, the Quillen submodule index formula, and concrete positive and separation witnesses:

1. **Split codimension filtration** (`splitCodimIdeal`): the decreasing multiplicative ideal filtration by `totalDeg` with torsion-free graded quotients (`splitCodimGradedEquiv`, `splitCodimGraded_torsionFree`).
2. **Karpenko's torsion index formula** (`karpenko_torsion_prod_mul_index_eq`): for compatible decreasing filtrations `F k ≤ G k` with torsion-free graded quotients `G k / G (k + 1)` and finite relative indices `[G k : F k]`, the exact identity relating graded torsion orders, total index, and graded cokernel indices, together with upper-bound, trivial-torsion, order-two (`≃+ ZMod 2`), and filtration-comparison corollaries.
3. **Quillen submodule index formula** (`quillenSubgroup`, `index_quillenSubgroup`): for positive weights `w : MultiIndexBox d → ℕ`, the subgroup generated by `{w α • xMonomial d α}` has index $\prod_\alpha w(\alpha)$.
4. **Non-vacuity and separation witnesses**: an explicit index-$2$ torsion-free witness on `TruncatedProdGrothendieckRing (fun _ : Fin 1 ↦ 2)` and a filtered subgroup of $\mathbb{Z}$ with nontrivial $\mathbb{Z}/2\mathbb{Z}$ graded torsion.

**Main declarations**

- `splitCodimIdeal`, `splitCodimIdeal_antitone`, `splitCodimIdeal_mul_le`, `splitCodimGradedEquiv`, `splitCodimGraded_torsionFree`
- `gradedQuot`, `gradedRes`, `karpenko_torsion_prod_mul_index_eq`, `karpenko_torsion_prod_mul_index_le`, `karpenko_subsingleton_torsion_of_prod_eq`, `karpenko_torsion_prod_le_two`, `karpenkoTorsionEquivZModTwo`, `filtrationQuotientMap`, `subsingleton_torsion_of_le`, `torsionAddEquivOfEq`
- `quillenSubgroup`, `index_quillenSubgroup`
- `nontrivial_truncatedProd`, `index_quillenSubgroup_fin1_two`, `subsingleton_torsion_fin1_two`, `exists_nontrivial_torsion_witness`

**Sources**: [Fulton & Lang 1985](https://doi.org/10.1007/978-1-4757-1858-4), *Riemann-Roch Algebra*; [Elman, Karpenko & Merkurjev 2008](https://doi.org/10.1090/coll/056), *The Algebraic and Geometric Theory of Quadratic Forms*; [Berthelot, Grothendieck & Illusie 1971](https://doi.org/10.1007/bfb0066283), *Théorie des Intersections et Théorème de Riemann-Roch*; [Karpenko 1998](https://doi.org/10.1023/a:1007705720373), *Codimension 2 cycles on Severi-Brauer varieties*; [Grothendieck 1958](https://doi.org/10.24033/bsmf.1501), *La théorie des classes de Chern*


### Truncated Product Grothendieck Rings and Line-Bundle Chern Classes

`PaperLib.AlgebraicGeometry.ProjectiveBundle.GammaFiltration.TruncatedRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveBundle/GammaFiltration/TruncatedRing.lean) · 57 public theorems · 16 definitions · 760 lines

This module constructs the split Grothendieck ring of a product of projective spaces $\prod_{i=1}^n \mathbb{P}^{d_i - 1}$ together with exact $K_0$-Chern classes of multiples of line bundles:

1. **Truncated product Grothendieck ring** (`TruncatedProdGrothendieckRing`): for `d : Fin n → ℕ` with `[∀ i, NeZero (d i)]`, we construct $\mathbb{Z}[y_1, \dots, y_n] / (y_1^{d_1}, \dots, y_n^{d_n}) \simeq \mathbb{Z}[x_1, \dots, x_n] / ((x_1 - 1)^{d_1}, \dots, (x_n - 1)^{d_n})$ on `MultiIndexBox d := ∀ i : Fin n, Fin (d i)` with truncated Cauchy convolution, `yMonomial`, `yVar`, `xVar`, `xMonomial`, `rankHom`, and the free $\mathbb{Z}$-bases `yBasis` and `xBasis` (`xBasisEquiv`).
2. **Exact $K_0$-Chern classes** (`lineBundleChernClass`): $c_k(m \cdot L) := \binom{m}{k}(L-1)^k$ over any commutative ring, with boundary normalizations and the specializations $c_2(2L)$, $c_2(4L)$, $c_3(4L)$, and $c_4(4L)$.

**Main declarations**

- `MultiIndexBox`, `totalDeg`, `totalDim`, `zeroMultiIndex`, `TruncatedProdGrothendieckRing`, `yMonomial`, `yVar`, `xVar`, `xMonomial`, `rankHom`, `yBasis`, `xBasisEquiv`, `xBasis`
- `lineBundleChernClass`, `lineBundleChernClass_two_two`, `lineBundleChernClass_four_two`, `lineBundleChernClass_four_three`, `lineBundleChernClass_four_four`

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Berthelot, Grothendieck & Illusie 1971](https://doi.org/10.1007/bfb0066283), *Théorie des Intersections et Théorème de Riemann-Roch*; [Fulton & Lang 1985](https://doi.org/10.1007/978-1-4757-1858-4), *Riemann-Roch Algebra*; [Grothendieck 1958](https://doi.org/10.24033/bsmf.1501), *La théorie des classes de Chern*; [Karpenko 1998](https://doi.org/10.1023/a:1007705720373), *Codimension 2 cycles on Severi-Brauer varieties*


### Grothendieck Projective Bundle Algebras, Leray–Hirsch Modules, and Segre Classes

`PaperLib.AlgebraicGeometry.ProjectiveBundle.GrothendieckRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveBundle/GrothendieckRing.lean) · 67 public theorems · 15 definitions · 853 lines

This module develops Grothendieck's projective bundle algebra $A_c = R[X]/(P_c(X))$ associated to a Chern class family $c \in R^r$, its free $R$-basis $(1, \xi_c, \dots, \xi_c^{r-1})$ and Leray–Hirsch module isomorphism $M^r \simeq_R A_c \otimes_R M$, formal power series Segre classes $s_n(c)$ and Fulton's relative pushforward formula $\pi_*(\xi_c^{r - 1 + n}) = (-1)^n s_n(c)$, line-bundle twist identities $c \otimes 0 = c$ and $(c \otimes l_1) \otimes l_2 = c \otimes (l_1 + l_2)$ together with canonical $R$-algebra isomorphisms $A_{c \otimes l} \simeq_{\mathrm{Alg}} A_c$ preserving $\pi_*$, the rank-two specialization, and scheme-grounded Leray–Hirsch decompositions on `TauCeti.AlgebraicGeometry.Chow.ChowGroup` for locally Noetherian schemes and one-point bases such as $\mathrm{Spec}(K)$.

**Main declarations**

- `grothendieckChernPoly`, `tautologicalClass`, `grothendieckCoordEquiv`, `grothendieckBasis`, `lerayHirschEquiv`, `relPushforward`: Grothendieck's monic Chern polynomial $P_c(X)$, tautological class $\xi_c$, coordinate isomorphism $A_c \simeq_R R^r$, Leray–Hirsch module isomorphism $M^r \simeq_R A_c \otimes_R M$, and top-degree relative pushforward $\pi_*$.
- `dualChern`, `totalChernSeries`, `totalSegreSeries`, `segreClass`, `relPushforward_dualChern_pow_eq_segreClass`, `relPushforward_pow_eq_signed_segreClass`: dual Chern families, inverse power series Segre classes, recurrence relations, and Fulton's Segre pushforward identity.
- `twistChern`, `twistChern_zero`, `grothendieckChernPoly_twistChern`, `twistChern_twistChern`, `twistGrothendieckAlgEquiv`, `relPushforward_twistGrothendieckAlgEquiv`: twisted Chern families $c \otimes l$, shifted polynomial identity $P_{c \otimes l}(X) = P_c(X - l)$, additive action laws, canonical $R$-algebra isomorphism $A_{c \otimes l} \simeq_{\mathrm{Alg}} A_c$, and trace invariance of $\pi_*$.
- `chowLerayHirschEquiv`, `chowGrothendieckEquivOfUnique`, `specFieldChowGrothendieckEquiv`: canonical Leray–Hirsch isomorphism on `TauCeti.AlgebraicGeometry.Chow.ChowGroup` for any locally Noetherian scheme $X$ and explicit identification of $\mathrm{CH}_0(X)^r$ with $A_c$ over one-point locally Noetherian schemes and $\mathrm{Spec}(K)$.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Hirzebruch 1966](https://doi.org/10.1007/978-3-662-30697-0), *Topological Methods in Algebraic Geometry*; [Berthelot, Grothendieck & Illusie 1971](https://doi.org/10.1007/bfb0066283), *Théorie des Intersections et Théorème de Riemann-Roch*; [Fulton & Lang 1985](https://doi.org/10.1007/978-1-4757-1858-4), *Riemann-Roch Algebra*; [Grothendieck 1958](https://doi.org/10.24033/bsmf.1501), *La théorie des classes de Chern*


### Projective Bundle Néron–Severi Numerical Descent and Hyperbolic Plane Splittings

`PaperLib.AlgebraicGeometry.ProjectiveBundle.NeronSeveri` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveBundle/NeronSeveri.lean) · 71 public theorems · 13 definitions · 800 lines

This module develops the module-theoretic intersection theory of Néron–Severi numerical quotients and relative hyperplane–fibre pairs on projective bundles on top of `TauCeti.LeftNumericalQuotient`:

1. **Numerically invariant bilinear forms and descent (`def:neron-severi-lattice`, `thm:neron-severi-lattice-parity`)**: given a bilinear pairing `b : L →ₗ[R] M →ₗ[R] P` and a bilinear form `B : LinearMap.BilinForm R L`, we define two-sided numerical invariance `AlgebraicGeometry.ProjectiveBundle.IsNumericallyInvariantBilin` with respect to `TauCeti.leftRadical`, construct the descended bilinear form `AlgebraicGeometry.ProjectiveBundle.descendLeftNumericalBilin` on `TauCeti.LeftNumericalQuotient`, characterize its left-separation by `LinearMap.ker B ≤ TauCeti.leftRadical b`, specialize to the self-pairing `b = B` with canonical isometric identification `AlgebraicGeometry.ProjectiveBundle.descendLeftNumericalSelfIsometryEquiv` when `B.Nondegenerate`, and prove the unimodular Gram-determinant nondegeneracy criterion `AlgebraicGeometry.ProjectiveBundle.nondegenerate_of_isUnit_det_toMatrix`.
2. **Relative hyperplane–fibre pairs, hyperbolic plane orthogonal splitting, and Leray–Hirsch direct sum (`def:neron-severi-lattice`, `thm:neron-severi-lattice-parity`)**: for a pair $(\xi, F)$ satisfying $B(\xi, \xi) = d$, $B(\xi, F) = 1$, and $B(F, F) = 0$ (`AlgebraicGeometry.ProjectiveBundle.IsHyperbolicSectionFibrePair`), we compute its $2 \times 2$ Gram determinant $-1$, deduce linear independence and degree shifts $(\xi + l \cdot F, F)$ of degree $d + 2l$, construct the orthogonal complement splitting `AlgebraicGeometry.ProjectiveBundle.planeOrthogonalEquiv` with orthogonal intersection expansion, and establish the Leray–Hirsch direct-sum linear equivalences `AlgebraicGeometry.ProjectiveBundle.projBundleDirectSumEquiv` and `AlgebraicGeometry.ProjectiveBundle.projBundleNeronSeveriDirectSumEquiv`.
3. **Numerical-invariance witnesses (`rem:neron-severi-lattice-witnesses`)**: on the nontrivial module $\mathbb{Z} \times \mathbb{Z}$, we exhibit positive and negative witnesses for `AlgebraicGeometry.ProjectiveBundle.IsNumericallyInvariantBilin` with nontrivial left radical $\{0\} \times \mathbb{Z}$.

**Main declarations**

- `AlgebraicGeometry.ProjectiveBundle.IsNumericallyInvariantBilin`, `AlgebraicGeometry.ProjectiveBundle.descendLeftNumericalBilin`, `AlgebraicGeometry.ProjectiveBundle.descendLeftNumericalSelfIsometryEquiv`, `AlgebraicGeometry.ProjectiveBundle.nondegenerate_of_isUnit_det_toMatrix`: numerical invariance, quotient descent to `TauCeti.LeftNumericalQuotient`, self-pairing isometric identification, and unimodular Gram-determinant nondegeneracy.
- `AlgebraicGeometry.ProjectiveBundle.IsHyperbolicSectionFibrePair`, `AlgebraicGeometry.ProjectiveBundle.planeOrthogonal`, `AlgebraicGeometry.ProjectiveBundle.planeOrthogonalProj`, `AlgebraicGeometry.ProjectiveBundle.planeOrthogonalEquiv`, `AlgebraicGeometry.ProjectiveBundle.projBundleDirectSumMap`, `AlgebraicGeometry.ProjectiveBundle.projBundleDirectSumEquiv`, `AlgebraicGeometry.ProjectiveBundle.projBundleNeronSeveriDirectSumEquiv`: unimodular section–fibre pairs, hyperbolic plane orthogonal splitting, and Leray–Hirsch direct-sum equivalences.
- `AlgebraicGeometry.ProjectiveBundle.fstScalarPairing`, `AlgebraicGeometry.ProjectiveBundle.fstProjectionBilinForm`, `AlgebraicGeometry.ProjectiveBundle.sndProjectionBilinForm`: nontrivial radical pairings and bilinear forms witnessing satisfaction and failure of numerical invariance on $\mathbb{Z} \times \mathbb{Z}$.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Beauville 1996](https://doi.org/10.1017/cbo9780511623936), *Complex Algebraic Surfaces*; [Bădescu 2001](https://doi.org/10.1007/978-1-4757-3512-3), *Algebraic Surfaces*


### Projective Bundle Positivity Cones, Kodaira's Lemma, and Höring–Liu–Shao Twists

`PaperLib.AlgebraicGeometry.ProjectiveBundle.Positivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveBundle/Positivity.lean) · 48 public theorems · 7 definitions · 555 lines

This module develops positivity cone theory, the topological Kodaira lemma, finite-dimensional full-rank subcone interiority, relative ampleness, and the Höring–Liu–Shao and Hsiao bigness criteria for Grothendieck projectivized vector bundles $\Pi : \mathbb{P}(E) \to X$ directly on canonical `ConvexCone`, `PointedCone`, and `LinearMap` carriers:

- **Topological convex-cone positivity and Kodaira's lemma**: positive-scalar interior stability, interior and open-cone closure absorption, and the two-way topological Kodaira characterization `mem_interior_closure_iff_exists_add_mem_ample`.
- **Finite-dimensional full-rank subcones**: interiority of positive linear combinations over spanning families via `LinearMap.isOpenMap_of_finiteDimensional` (`sum_mem_interior_convexCone_of_span_eq_top`, `sum_mem_interior_hull_of_span_eq_top`, `mem_interior_closure_of_pos_smul_eq_sum_add`).
- **Relative ampleness, Höring–Liu–Shao twist criterion, and Hsiao's toric criterion**: tautological twists `twistedTautological`, relative ampleness `IsRelativelyAmple`, integer ample twists (`IsRelativelyAmple.exists_nat_ample_twist_of_add_smul_mem`, `IsRelativelyAmple.exists_nat_ample_twist`), the Höring–Liu–Shao bigness criterion (`mem_interior_closure_of_isRelativelyAmple_of_twist_neg`, `mem_interior_closure_of_pos_smul_sub_pullback`), and Hsiao's toric ray criterion (`mem_interior_closure_of_ray_divisors`).
- **Quadrant and $\mathbb{P}^1$-bundle positivity witnesses**: concrete cones on $\mathbb{R}$ and $\mathbb{R} \times \mathbb{R}$, split tautological classes `splitZeta`, and relative-ampleness, bigness, boundary, and non-pseudo-effective witnesses.

**Main declarations**

- `smul_mem_interior_convexCone`, `add_mem_interior_of_mem_convexCone`, `add_mem_interior_closure_convexCone`, `add_mem_of_isOpen_convexCone_of_mem_closure`, `mem_closure_of_pos_smul_mem_closure`, `exists_add_mem_ample_of_mem_interior_closure`, `mem_interior_closure_iff_exists_add_mem_ample`, `convexCone_sum_smul_mem_of_nonempty`, `sum_mem_interior_convexCone_of_span_eq_top`, `sum_mem_interior_hull_of_span_eq_top`, `mem_interior_closure_of_pos_smul_eq_sum_add`.
- `twistedTautological`, `IsRelativelyAmple`, `pullback_mem_closure_of_mapsTo`, `IsRelativelyAmple.exists_nat_ample_twist_of_add_smul_mem`, `IsRelativelyAmple.exists_nat_ample_twist`, `mem_interior_closure_of_isRelativelyAmple_of_twist_neg`, `mem_interior_closure_of_pos_smul_sub_pullback`, `mem_interior_closure_of_ray_divisors`.
- `posHalfLineCone`, `nonnegHalfLineCone`, `quadrantAmpleCone`, `quadrantEffectiveCone`, `interior_closure_quadrantEffectiveCone`, `splitZeta`, `isRelativelyAmple_splitZeta`, `not_isRelativelyAmple_one_neg_one`, `not_isRelativelyAmple_zero`, `splitZeta_one_mem_interior_closure`, `splitZeta_zero_mem_closure`, `splitZeta_zero_not_mem_interior_closure`, `splitZeta_neg_one_not_mem_closure`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18810-7), *Positivity in Algebraic Geometry II*; [Liu, Sun & Yang 2012](https://doi.org/10.1090/s1056-3911-2012-00588-8), *Positivity and vanishing theorems for ample vector bundles*


### Ruled Surface Intersection Lattices, Integral Parity Classification, and Ruling Fibres

`PaperLib.AlgebraicGeometry.ProjectiveBundle.RuledLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveBundle/RuledLattice.lean) · 54 public theorems · 11 definitions · 480 lines

This module develops the intersection lattice theory of rank-two ruled surfaces, its complete integral parity classification, and set-theoretic projective-line ruling fibres on top of `PaperLib.AlgebraicGeometry.ProjectiveBundle.NeronSeveri`:

1. **Ruled surface intersection lattice $I_e$ (`def:neron-severi-lattice`, `thm:neron-severi-lattice-parity`)**: on $R \times R$ over any commutative ring $R$, we define the minimal section class $C_0 = (1, 0)$, the fibre class $F = (0, 1)$, the positive section class $C_{+, e} = (1, e)$, and the bundled $R$-bilinear ruled intersection form `AlgebraicGeometry.ProjectiveBundle.ruledIntersectBilinForm` ($I_e(p, q) = -e p_1 q_1 + p_1 q_2 + p_2 q_1$), prove unconditional nondegeneracy and trivial left radical over every commutative ring $R$, identify $I_e$ isometrically with its descended self-numerical form on `TauCeti.LeftNumericalQuotient`, and construct the explicit shift automorphism `AlgebraicGeometry.ProjectiveBundle.ruledShiftLinearEquiv` and isometry `AlgebraicGeometry.ProjectiveBundle.ruledShiftIsometryEquiv` whenever $m - n = 2c$.
2. **Complete integral parity classification (`thm:neron-severi-lattice-parity`)**: over $\mathbb{Z}$, we construct the Hirzebruch isometry `AlgebraicGeometry.ProjectiveBundle.hirzebruchZeroTwoIsometryEquiv` ($I_0 \simeq_{\mathbb{Z}} I_2$), prove the complete equivalence criterion `AlgebraicGeometry.ProjectiveBundle.ruledIntersectBilinForm_equivalent_iff_even` and `AlgebraicGeometry.ProjectiveBundle.ruledIntersectBilinForm_equivalent_iff_two_dvd` ($I_n \simeq_{\mathbb{Z}} I_m \iff 2 \mid (n - m)$), and deduce $I_0 \not\simeq_{\mathbb{Z}} I_1$.
3. **Projective-line ruling fibres and section–fibre witnesses (`def:neron-severi-lattice`, `thm:neron-severi-lattice-parity`, `rem:neron-severi-lattice-witnesses`)**: over any field $k$, we formalize vertical ruling fibres and horizontal sections on $\mathbb{P}^1(k) \times \mathbb{P}^1(k)$ with fibre bijections, pairwise disjointness, and singleton section–fibre intersections, together with positive and negative witnesses for `AlgebraicGeometry.ProjectiveBundle.IsHyperbolicSectionFibrePair` on $\mathbb{Z} \times \mathbb{Z}$.

**Main declarations**

- `AlgebraicGeometry.ProjectiveBundle.ruledSectionClass`, `AlgebraicGeometry.ProjectiveBundle.ruledFibreClass`, `AlgebraicGeometry.ProjectiveBundle.ruledPosSectionClass`, `AlgebraicGeometry.ProjectiveBundle.ruledIntersectBilinForm`, `AlgebraicGeometry.ProjectiveBundle.ruledLeftNumericalIsometryEquiv`, `AlgebraicGeometry.ProjectiveBundle.ruledShiftLinearEquiv`, `AlgebraicGeometry.ProjectiveBundle.ruledShiftIsometryEquiv`: ruled surface intersection lattice $I_e$, numerical quotient identification, and shift isometries over commutative rings.
- `AlgebraicGeometry.ProjectiveBundle.hirzebruchZeroTwoIsometryEquiv`, `AlgebraicGeometry.ProjectiveBundle.ruledIntersectBilinForm_equivalent_iff_even`, `AlgebraicGeometry.ProjectiveBundle.ruledIntersectBilinForm_equivalent_iff_two_dvd`: Hirzebruch $\mathbb{F}_0 / \mathbb{F}_2$ lattice isometry and complete integral parity classification.
- `AlgebraicGeometry.ProjectiveBundle.productRulingFibre`, `AlgebraicGeometry.ProjectiveBundle.productRulingFibreEquiv`, `AlgebraicGeometry.ProjectiveBundle.productHorizontalSection`: projective-line ruling fibres, fibre disjointness, and singleton section–fibre intersections on $\mathbb{P}^1(k) \times \mathbb{P}^1(k)$.

**Sources**: [Bădescu 2001](https://doi.org/10.1007/978-1-4757-3512-3), *Algebraic Surfaces*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Beauville 1996](https://doi.org/10.1017/cbo9780511623936), *Complex Algebraic Surfaces*


### Picard Splittings along Sections and the Untwisted Product Ruled Scheme $\mathbb{F}_{0, R}$

`PaperLib.AlgebraicGeometry.ProjectiveBundle.RuledScheme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveBundle/RuledScheme.lean) · 50 public theorems · 9 definitions · 597 lines

This module establishes contravariant Picard group splittings along scheme sections, vanishing of iterated Picard pullbacks along morphisms factoring through schemes with trivial Picard group, and the geometric and Picard-group structure of the untwisted product ruled scheme $\mathbb{F}_{0, R} = \mathbb{P}^1_R \times_{\mathrm{Spec}\,R} \mathbb{P}^1_R$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.LineBundleClass.pullback_pullback_of_comp_eq_id`, `TauCeti.AlgebraicGeometry.LineBundleClass.leftInverse_pullbackHom_of_comp_eq_id`, `TauCeti.AlgebraicGeometry.LineBundleClass.injective_pullbackHom_of_comp_eq_id`: section splitting of Picard pullback homomorphisms.
- `TauCeti.AlgebraicGeometry.LineBundleClass.subsingleton_of_subsingleton`, `TauCeti.AlgebraicGeometry.LineBundleClass.pullback_pullback_eq_one_of_comp_eq_comp`: triviality of iterated Picard pullbacks factoring through a Picard-trivial scheme $S$ (including subsingleton schemes and spectra of local rings, GCD domains, normalized GCD domains, and fields).
- `AlgebraicGeometry.projectiveLineOriginSection`, `AlgebraicGeometry.disjoint_range_projectiveLineOriginSection_infinitySection`: the origin section $q_0 \colon \mathrm{Spec}\,R \to \mathbb{P}^1_R$ (`[1 : 0]`) and its disjointness from the infinity section `[0 : 1]`.
- `AlgebraicGeometry.hirzebruchZero`, `AlgebraicGeometry.hirzebruchZeroFst`, `AlgebraicGeometry.hirzebruchZeroSnd`, `AlgebraicGeometry.hirzebruchZeroDiag`, `AlgebraicGeometry.hirzebruchZeroSection`, `AlgebraicGeometry.hirzebruchZeroFibre`, `AlgebraicGeometry.disjoint_range_hirzebruchZeroFibre`: the untwisted product ruled scheme $\mathbb{F}_{0, R}$, its projections, diagonal section, horizontal sections $\sigma_q$, and vertical ruling fibres $\iota_q$.
- `AlgebraicGeometry.hirzebruchZeroExtPicHom`, `AlgebraicGeometry.hirzebruchZeroPicRetractHom`, `AlgebraicGeometry.injective_hirzebruchZeroExtPicHom`, `AlgebraicGeometry.instNontrivialLineBundleClassHirzebruchZero`: the external Picard product homomorphism $(M, L) \mapsto \pi_1^* M \cdot \pi_2^* L$, its left-inverse retraction over Picard-trivial affine bases, and nontriviality of $\mathrm{Pic}(\mathbb{F}_{0, K})$ over fields.

**Sources**: [Beauville 1996](https://doi.org/10.1017/cbo9780511623936), *Complex Algebraic Surfaces*; [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Bădescu 2001](https://doi.org/10.1007/978-1-4757-3512-3), *Algebraic Surfaces*


### Iterated $\mathbb{P}^1$-Bundles and Towers of Projective Lines

`PaperLib.AlgebraicGeometry.ProjectiveBundle.Tower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ProjectiveBundle/Tower.lean) · 34 public theorems · 3 definitions · 509 lines

This module develops Zariski-locally trivial $\mathbb{P}^1$-bundles and finite-height iterated $\mathbb{P}^1$-bundles (Bott towers / towers of $\mathbb{P}^1$'s) over an arbitrary base scheme $S$, built directly on `AlgebraicGeometry.Scheme`, `TauCeti.AlgebraicGeometry.projectiveLine`, and `AlgebraicGeometry.hirzebruchZero`.

**Main declarations**

- `AlgebraicGeometry.Scheme.IsProjectiveLineBundle`: a scheme morphism `f : X ⟶ Y` is a Zariski-locally trivial $\mathbb{P}^1$-bundle if every point of `Y` admits an open neighborhood `U` over which `f ∣_ U` is isomorphic to the base change of $\mathbb{P}^1_{\mathbb{Z}} \to \mathrm{Spec}\,\mathbb{Z}$ along `U ⟶ Spec (ULift ℤ)`.
- `AlgebraicGeometry.Scheme.isProjectiveLineBundle_iff_exists_isPullback`, `AlgebraicGeometry.Scheme.isProjectiveLineBundle_of_isPullback`, `AlgebraicGeometry.Scheme.isProjectiveLineBundle_pullback`, `AlgebraicGeometry.Scheme.isProjectiveLineBundle_of_iso`: pullback characterization, arbitrary base-change permanence, and isomorphism invariance of $\mathbb{P}^1$-bundles.
- `AlgebraicGeometry.Scheme.IsProjectiveLineBundle.isProper`, `AlgebraicGeometry.Scheme.IsProjectiveLineBundle.isSeparated`: every Zariski-locally trivial $\mathbb{P}^1$-bundle is proper and separated.
- `AlgebraicGeometry.Scheme.isProjectiveLineBundle_projectiveLineToSpec`, `AlgebraicGeometry.Scheme.isProjectiveLineBundle_hirzebruchZeroFst`, `AlgebraicGeometry.Scheme.isProjectiveLineBundle_hirzebruchZeroSnd`: the structure morphism $\mathbb{P}^1_R \to \mathrm{Spec}\,R$ and the ruling projections of $\mathbb{F}_{0, R}$ are $\mathbb{P}^1$-bundles for every commutative ring `R`.
- `AlgebraicGeometry.Scheme.IsProjectiveLineTowerOver`, `AlgebraicGeometry.Scheme.IsTowerOfProjectiveLines`: inductive height-$d$ iterated $\mathbb{P}^1$-bundles over a base scheme `S`, with zero/successor characterizations, isomorphism invariance, arbitrary base change, tower composition, and properness/separatedness.
- `AlgebraicGeometry.Scheme.isProjectiveLineTowerOver_spec`, `AlgebraicGeometry.Scheme.isProjectiveLineTowerOver_projectiveLine`, `AlgebraicGeometry.Scheme.isProjectiveLineTowerOver_hirzebruchZero`, `AlgebraicGeometry.Scheme.not_isProjectiveLineBundle_affineLine_rat`, `AlgebraicGeometry.Scheme.not_isTowerOfProjectiveLines_affineLine_rat`: concrete witnesses for heights `0`, `1`, and `2` over any commutative ring `R`, together with nontrivial separation on $\mathbb{A}^1_{\mathbb{Q}} = \mathrm{Spec}\,\mathbb{Q}[X]$ over $\mathrm{Spec}\,\mathbb{Q}$.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Grossberg & Karshon 1994](https://doi.org/10.1215/s0012-7094-94-07602-3), *Bott towers, complete integrability, and the extended character of representations*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Choi, Masuda & Suh 2009](https://doi.org/10.1090/s0002-9947-09-04970-8), *Topological classification of generalized Bott towers*; [Bott & Samelson 1958](https://doi.org/10.2307/2372843), *Applications of the Theory of Morse to Symmetric Spaces*


