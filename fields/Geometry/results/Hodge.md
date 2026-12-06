# Hodge

Area `PaperLib.Geometry.Hodge` of DeepMind's PaperLib: 13 modules, 655 public theorems, 144 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AeppliCurrent` | 55 | Real Bott–Chern and Aeppli Cohomologies, Pullback Positivity, and Positive Current Localization |
| `BottChern` | 65 | Bott–Chern and Aeppli Cohomologies and Cohomological Comparison Maps |
| `BottChernSymmetry` | 43 | Conjugation Symmetries, Functoriality, and Wedge Products in Bott–Chern and Aeppli Cohomology |
| `DelignePolynomial` | 52 | Short-Exact Additivity and Monoidal Multiplicativity of Hodge–Deligne Polynomials |
| `Harmonic` | 56 | Harmonic Forms, Hodge Star Duality, and Extreme-Degree Classifications |
| `HiggsDolbeault` | 34 | Holomorphic 1-Forms, Koszul–Dolbeault Exactness, and Cohomology Jump Loci |
| `HilbertDolbeault` | 44 | Hilbert-Space Harmonic Representatives, Weak Compactness, and Weighted $L^2$ Limits |
| `KahlerLefschetz` | 83 | Pointwise Kähler Lefschetz $\mathfrak{sl}_2$-Theory and Hermitian Metric Comparison |
| `MixedNumber` | 70 | Mixed Hodge Numbers, Bivariate Hodge–Deligne Laurent Polynomials, and Deligne Bigrading |
| `RealSplitting/Bigrading` | 36 | Deligne's Real Splitting: Bigrading, Conjugation Symmetry, and Functoriality |
| `RealSplitting/Bilinear` | 15 | Multiplicativity of Deligne's Real Splitting for Bilinear Maps and Lie Algebras |
| `RealSplitting/Operator` | 51 | Deligne's Real-Splitting Operator and Nilpotent Logarithm Calculus |
| `SelfDual` | 51 | Circle Harmonic Realizations and Middle-Degree Self-Dual Harmonic Splitting |

### Real Bott–Chern and Aeppli Cohomologies, Pullback Positivity, and Positive Current Localization

`PaperLib.Geometry.Hodge.AeppliCurrent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Hodge/AeppliCurrent.lean) · 55 public theorems · 10 definitions · 1,456 lines

This module develops complex-geometric infrastructure on Bott–Chern/Aeppli cohomology, $(p, p)$-form positivity, holomorphic pullback rank dichotomy, and compact-support positive current localization.

**Main declarations**

- `bottChernCohomology.realSubspace`, `aeppliCohomology.realSubspace`, `bottChernCohomology.toAeppliReal`: conjugation-fixed real cohomology and comparison map.
- `injective_restrict_span_iff_linearIndependent_comp`, `sum_smul_notMem_ker_of_sum_ne_zero`: span injectivity over semirings and kernel exclusion over rings.
- `integralTopForm_mpullback_eq_zero_of_mem_aeppliExactForms`: Stokes vanishing on Riemann surfaces.
- `IsStrictlyPosPPForm`, `SmoothForm.IsWeaklyPosPPForm`, `SmoothForm.IsStrictlyPosPPFormOn`, `SmoothForm.IsBalancedForm`, `SmoothForm.isBalancedForm_two_iff_isKahler`: $(p, p)$-positivity.
- `integralTopForm_mpullback_nonneg_of_isWeaklyPosPPForm`, `integralTopForm_mpullback_pos_of_isStrictlyPosPPFormOn`, `integralTopForm_mpullback_eq_zero_of_dense_finrank_range_lt`: pullback rank dichotomy.
- `Current`, `positiveCurrentCone`, `positiveCurrent_apply_eq_zero_of_tsupport_subset`, `exists_nontrivial_aeppliCurrent_witnesses`: positive current cones, localization, witnesses.

**Literature-linked results**

- *theorem, close match* — Proves cone convexity, wedge-product positivity, and duality/pairing properties between positive (p,p)-forms and Bott-Chern and Aeppli classes. (55 declarations; Demailly 1994)

**Sources**: [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Demailly 1994](https://doi.org/10.1007/978-3-663-14196-9_4), *Regularization of closed positive currents of type (1,1) by the flow of a Chern connection*


### Bott–Chern and Aeppli Cohomologies and Cohomological Comparison Maps

`PaperLib.Geometry.Hodge.BottChern` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Hodge/BottChern.lean) · 65 public theorems · 24 definitions · 951 lines

Let `M` be a smooth complex manifold modelled without boundary on a complex normed vector space `E`, regarded as a real $C^\infty$ manifold modelled on `𝓘(ℝ, E)` with canonical integrable almost complex structure `J = ofComplexManifold E M`, and let `F` be a complex normed coefficient space. Restricting the Dolbeault differentials $\partial$ and $\bar{\partial}$ to smooth $(p, q)$-forms defines the typed operators $\partial_{p, q} : \Omega^{p, q}(M; F) \to \Omega^{p+1, q}(M; F)$ and $(\partial\bar{\partial})_{p, q} : \Omega^{p, q}(M; F) \to \Omega^{p+1, q+1}(M; F)$, from which this module constructs:

1. **Bott–Chern and Aeppli cohomologies**: cocycle and coboundary submodules `TauCeti.BottChern.closedForms`, `TauCeti.BottChern.exactForms`, `TauCeti.Aeppli.closedForms`, and `TauCeti.Aeppli.exactForms`, quotient vector spaces `TauCeti.bottChernCohomology` and `TauCeti.aeppliCohomology`, and surjective class maps `mk` with exactness-kernel characterizations.
2. **Canonical comparison homomorphisms and bidegree `(0, 0)` behavior**: canonical $\mathbb{C}$-linear comparison maps among Bott–Chern, Dolbeault, Aeppli, and complex de Rham cohomologies, $(p, 0)$ injectivity, compact connected $(0, 0)$ constancy, and the explicit non-surjectivity witness $z \mapsto z$ on $\mathbb{C}$ in bidegree $(0, 0)$.

**Main declarations**

- `TauCeti.SmoothAlmostComplexStructure.delType`, `TauCeti.delDelBarType`: typed $\partial$ and $\partial\bar{\partial}$ operators on $(p, q)$-forms.
- `TauCeti.BottChern.closedForms`, `TauCeti.BottChern.exactForms`, `TauCeti.bottChernCohomology`, `TauCeti.bottChernCohomology.mk`: Bott–Chern cocycles, coboundaries, cohomology, and class map.
- `TauCeti.Aeppli.closedForms`, `TauCeti.Aeppli.delExactForms`, `TauCeti.Aeppli.delBarExactForms`, `TauCeti.Aeppli.exactForms`, `TauCeti.aeppliCohomology`, `TauCeti.aeppliCohomology.mk`: Aeppli cocycles, coboundaries, cohomology, and class map.
- `TauCeti.bottChernCohomology.toDolbeault`, `TauCeti.dolbeaultCohomology.toAeppli`, `TauCeti.bottChernCohomology.toAeppli`, `TauCeti.bottChernCohomology.toComplexDeRham`: cohomological comparison homomorphisms.
- `TauCeti.complexCoordDolbeaultClass`, `TauCeti.not_surjective_toDolbeault_complex_zero_zero`, `TauCeti.bottChernCohomology.zeroZeroEquivDolbeaultOfCompactSpace`: noncompact non-surjectivity witness on $\mathbb{C}$ and compact connected isomorphism in bidegree $(0, 0)$.

**Literature-linked results**

- *theorem, close match* — Proves functoriality under holomorphic maps, wedge-product algebra structure on Bott-Chern cohomology, module structure on Aeppli cohomology, and exactness relations with Dolbeault cohomology. (65 declarations; Bismut, Gillet & Soulé 1988)
- *theorem, close match* — Establishes structural exact sequences and comparison homomorphisms linking Bott-Chern, Dolbeault, de Rham, and Aeppli cohomology groups. (23 declarations; Angella & Tomassini 2012)

**Sources**: [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Bismut, Gillet & Soulé 1988](https://doi.org/10.1007/bf01238853), *Analytic torsion and holomorphic determinant bundles I. Bott-Chern forms and analytic torsion*; [Angella & Tomassini 2012](https://doi.org/10.1007/s00222-012-0406-3), *On the ∂∂̄-Lemma and Bott-Chern cohomology*


### Conjugation Symmetries, Functoriality, and Wedge Products in Bott–Chern and Aeppli Cohomology

`PaperLib.Geometry.Hodge.BottChernSymmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Hodge/BottChernSymmetry.lean) · 43 public theorems · 15 definitions · 970 lines

Continuing `PaperLib.Geometry.Hodge.BottChern`, this module establishes the involutive $(p, q) \leftrightarrow (q, p)$ conjugation equivalences on scalar Bott–Chern and Aeppli cohomologies together with their complex dimension symmetries, contravariant functoriality along holomorphic maps, and paired $\mathbb{C}$-bilinear wedge products on Bott–Chern cohomology.

**Main declarations**

- `TauCeti.SmoothAlmostComplexStructure.del_wedgeWithType`: graded Leibniz rule for $\partial$ on paired wedges of $(p, q)$-forms.
- `TauCeti.SmoothAlmostComplexStructure.conjTypeEquiv`, `TauCeti.bottChernCohomology.conjEquiv`, `TauCeti.aeppliCohomology.conjEquiv`, `TauCeti.bottChernCohomology.finrank_symm`, `TauCeti.aeppliCohomology.finrank_symm`: conjugate-linear $\mathbb{R}$-linear $(p, q) \leftrightarrow (q, p)$ equivalences and complex dimension symmetries.
- `TauCeti.bottChernCohomology.map`, `TauCeti.aeppliCohomology.map`: contravariant holomorphic pullback homomorphisms commuting with comparison maps.
- `TauCeti.BottChern.closedForms.wedgeWith`, `TauCeti.bottChernCohomology.wedgeWith`: paired $\mathbb{C}$-bilinear Bott–Chern wedge products.

**Literature-linked results**

- *theorem, exact match* — Proves involution identities, compatibility of conjugation with canonical comparison maps between Bott-Chern, Dolbeault, and Aeppli cohomologies, and real-form characterizations in equal bidegree. (43 declarations; Angella & Tomassini 2012)

**Sources**: [Wells 1980](https://doi.org/10.1007/978-1-4757-3946-6), *Differential Analysis on Complex Manifolds*; [Angella & Tomassini 2012](https://doi.org/10.1007/s00222-012-0406-3), *On the ∂∂̄-Lemma and Bott-Chern cohomology*


### Short-Exact Additivity and Monoidal Multiplicativity of Hodge–Deligne Polynomials

`PaperLib.Geometry.Hodge.DelignePolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Hodge/DelignePolynomial.lean) · 52 public theorems · 5 definitions · 891 lines

Building on `PaperLib.Geometry.Hodge.MixedNumber`, this module establishes the categorical, additive, and monoidal properties of mixed Hodge numbers and Hodge–Deligne $E$-polynomials:

1. **Strictness and exactness on Deligne bigrading pieces**: any morphism `f` of mixed Hodge structures restricts to `f.deligneSplittingMap p q` with strict kernel and image formulas; any short exact sequence in `MixedHodgeStructureCat` induces a short exact sequence of complex vector spaces on every Deligne piece $I^{p, q}$.
2. **Short-exact additivity and non-split mixed Tate witness**: for any short exact sequence $0 \to H_1 \to H_2 \to H_3 \to 0$ in `MixedHodgeStructureCat` with finite-dimensional rational carrier, `hodgeNumber`, `hodgePolynomial`, `ePolynomial`, `weightPolynomial`, `chiYPolynomial`, and `eulerChar` are additive, as are finite-dimensional direct sums `X.prod Y`. On the degenerating nodal elliptic curve `nodalCurveMHS τ`, the extension $0 \to \mathbb{Z}(0) \to H_\tau \to \mathbb{Z}(-1) \to 0$ is short exact in `MixedHodgeStructureCat` and satisfies $E(H_\tau; u, v) = 1 + u v$, including at $\tau = i$ where $H_i$ is not $\mathbb{R}$-split.
3. **Tate-twist scaling and pure tensor Künneth multiplicativity**: `mhs.tateTwist m` shifts mixed Hodge numbers by $(m, m)$ and scales `hodgePolynomial` and `ePolynomial` by $u^{-m} v^{-m}$, while pure tensor products satisfy the Künneth formula and multiplicative polynomial laws.

**Main declarations**

- `TauCeti.Hodge.MixedHodgeStructure.Hom.deligneSplittingMap`, `TauCeti.Hodge.MixedHodgeStructure.Hom.ker_deligneSplittingMap`, `TauCeti.Hodge.MixedHodgeStructure.Hom.range_deligneSplittingMap`, `TauCeti.Hodge.MixedHodgeStructure.Hom.deligneSplittingEquiv`: functoriality, strictness, and isomorphism invariance on Deligne bigrading pieces.
- `TauCeti.Hodge.MixedHodgeStructureCat.shortExact_map_rational`, `TauCeti.Hodge.MixedHodgeStructureCat.exact_deligneSplittingMap`, `TauCeti.Hodge.MixedHodgeStructureCat.hodgeNumber_eq_add_of_shortExact`, `TauCeti.Hodge.MixedHodgeStructureCat.ePolynomial_eq_add_of_shortExact`, `TauCeti.Hodge.MixedHodgeStructure.prod_ePolynomial`: short-exact and direct-sum additivity.
- `TauCeti.Hodge.nodalCurveShortComplex`, `TauCeti.Hodge.shortExact_nodalCurveShortComplex`, `TauCeti.Hodge.nodalCurveMHS_ePolynomial`, `TauCeti.Hodge.nodalCurveMHS_I_ePolynomial_and_non_split`: non-split mixed Tate extension witness.
- `TauCeti.Hodge.MixedHodgeStructure.tateTwist_ePolynomial`, `TauCeti.Hodge.HodgeStructureOn.tensorProduct_hodgeNumber`, `TauCeti.Hodge.MixedHodgeStructure.ofPure_tensorProduct_hodgePolynomial`, `TauCeti.Hodge.MixedHodgeStructure.ofPure_tensorProduct_ePolynomial`: Tate-twist monomial scaling and pure Künneth multiplicativity.

**Literature-linked results**

- *theorem, close match* — Proves functoriality and exactness of induced maps on Deligne-splitting bigraded pieces for short exact sequences of mixed Hodge structures. (23 declarations; Deligne 1971)
- *theorem, exact match* — Proves additivity in short exact sequences, multiplicativity under products and tensor products, Tate-twist formulas, and nodal-curve evaluations for mixed Hodge and E-polynomials. (52 declarations; Hausel & Rodriguez-Villegas 2008)

**Sources**: [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*; [Hausel & Rodriguez-Villegas 2008](https://doi.org/10.1007/s00222-008-0142-x), *Mixed Hodge polynomials of character varieties*; [Deligne 1971](https://doi.org/10.1007/bf02684692), *Théorie de Hodge : II*


### Harmonic Forms, Hodge Star Duality, and Extreme-Degree Classifications

`PaperLib.Geometry.Hodge.Harmonic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Hodge/Harmonic.lean) · 56 public theorems · 10 definitions · 915 lines

For an oriented smooth Riemannian manifold $(M, g, o)$ of dimension $m = k + l$, this module upgrades the smooth Hodge star to a linear isomorphism on smooth forms and on harmonic forms, establishes star duality between closed and coclosed forms and between exact and coexact subspaces, identifies the $L^2$-inner product of harmonic representatives on a compact Hausdorff boundaryless manifold with the Poincaré pairing against compactly supported dual classes, classifies harmonic $0$-forms and harmonic top-degree $m$-forms via locally constant real functions.

**Main declarations**

- `TauCeti.SmoothForm.hodgeStarEquiv`, `TauCeti.SmoothForm.hodgeStar_mem_harmonicForms_iff`, `TauCeti.harmonicForms.hodgeStarEquiv`, `TauCeti.harmonicForms.finrank_eq_of_add_eq`: bundled $\mathbb{R}$-linear Hodge star isomorphisms on $\Omega^k(M)$ and $\mathcal{H}^k(M)$, orientation-reversal negation, and equality of finite complementary harmonic dimensions.
- `TauCeti.SmoothForm.mextDerivₗ_eq_zero_iff_codifferential_hodgeStar_eq_zero`, `TauCeti.SmoothForm.codifferential_eq_zero_iff_mextDerivₗ_hodgeStar_eq_zero`, `TauCeti.SmoothForm.map_hodgeStar_exactForms`, `TauCeti.SmoothForm.map_hodgeStar_coexactForms`, `TauCeti.exactFormsHodgeStarEquivCoexactForms`, `TauCeti.coexactFormsHodgeStarEquivExactForms`: Hodge star duality between closed and coclosed forms and between exact and coexact subspaces.
- `TauCeti.harmonicForms.hodgeStarToCompactlySupportedClosedForms`, `TauCeti.harmonicForms.toCompactlySupportedDeRhamCohomologyDual`, `TauCeti.harmonicForms.poincarePairing_hodgeStar_eq_integralTopForm`, `TauCeti.harmonicForms.poincarePairing_hodgeStar_self_nonneg`, `TauCeti.harmonicForms.poincarePairing_hodgeStar_self_eq_zero_iff`, `TauCeti.harmonicForms.poincarePairing_hodgeStar_self_pos`: $L^2$-Poincaré pairing formula and nonnegativity / positive definiteness on compact Hausdorff boundaryless oriented Riemannian manifolds.
- `TauCeti.harmonicForms_zero_eq_closedForms_harmonic`, `TauCeti.harmonicForms.toDeRhamCohomologyZeroEquiv`, `TauCeti.harmonicFormsZeroEquivLocallyConstant`, `TauCeti.finrank_harmonicForms_zero`, `TauCeti.SmoothForm.riemannianVolumeForm`, `TauCeti.SmoothForm.riemannianVolumeForm_mem_harmonicForms`, `TauCeti.harmonicFormsTopEquivLocallyConstant`, `TauCeti.finrank_harmonicForms_top_harmonic`, `TauCeti.SmoothForm.riemannianVolumeForm_ne_zero`, `TauCeti.SmoothForm.deRhamCohomology_mk_riemannianVolumeForm_ne_zero`: degree-$0$ and top-degree $m$ harmonic classifications and nonvanishing of $[\mathrm{vol}_o]$.

**Literature-linked results**

- *theorem, close match* — Proves Hodge-star bijectivity, harmonicity preservation, L² positivity of the harmonic Poincaré pairing, injectivity into de Rham cohomology, and degree-0 / top-degree harmonic identifications. (56 declarations; Schwarz 1995)

**Sources**: [Warner 1983](https://doi.org/10.1007/978-1-4757-1799-0), *Foundations of Differentiable Manifolds and Lie Groups*; [Schwarz 1995](https://doi.org/10.1007/bfb0095978), *Hodge Decomposition—A Method for Solving Boundary Value Problems*


### Holomorphic 1-Forms, Koszul–Dolbeault Exactness, and Cohomology Jump Loci

`PaperLib.Geometry.Hodge.HiggsDolbeault` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Hodge/HiggsDolbeault.lean) · 34 public theorems · 9 definitions · 1,003 lines

This module provides reusable foundations for holomorphic 1-forms on complex manifolds, pointwise Koszul–Dolbeault exactness, support of torsion-free modules over polynomial rings, linear translates in Dolbeault moduli spaces, and constancy of jump loci on generic slices.

**Main declarations**

- `TauCeti.HolomorphicOneForm`, `TauCeti.HolomorphicOneForm.zeroLocus`, `TauCeti.HolomorphicOneForm.zeroLocus_def`, `TauCeti.HolomorphicOneForm.mem_zeroLocus_iff`, `TauCeti.HolomorphicOneForm.zeroLocus_zero`, `TauCeti.HolomorphicOneForm.zeroLocus_smul_of_ne_zero`, `TauCeti.HolomorphicOneForm.preimage_zeroLocus_subset_zeroLocus_mpullback`, `TauCeti.HolomorphicOneForm.zeroLocus_mpullback_eq_preimage_of_isLocalDiffeomorph`, `TauCeti.HolomorphicOneForm.nonempty_zeroLocus_of_mpullback`, `TauCeti.HolomorphicOneForm.nonempty_zeroLocus_mpullback_iff`, `TauCeti.HolomorphicOneForm.EverywhereLinearlyIndependent`, `TauCeti.HolomorphicOneForm.everywhereLinearlyIndependent_iff_forall_zeroLocus_eq_empty`, `TauCeti.HolomorphicOneForm.finrank_quotient_ge_of_everywhereLinearlyIndependent`, `TauCeti.HolomorphicOneForm.finrank_quotient_ge`: holomorphic 1-forms, zero loci, everywhere linearly independent tuples, codimension lower bounds, and descent along holomorphic local diffeomorphisms.
- `TauCeti.altWedgeLeft`, `TauCeti.altWedgeLeft_def`, `TauCeti.altContract`, `TauCeti.altContract_def`, `TauCeti.altWedgeLeft_comp_altWedgeLeft`, `TauCeti.altContract_zero_altWedgeLeft_zero`, `TauCeti.altContract_altWedgeLeft_add_altWedgeLeft_altContract`, `TauCeti.ker_altWedgeLeft_zero_eq_bot_of_ne_zero`, `TauCeti.ker_altWedgeLeft_eq_range_of_ne_zero`: Koszul–Dolbeault exterior multiplication, interior contraction, Cartan's homotopy identity, and pointwise exactness for nonzero covectors.
- `TauCeti.eq_univ_of_notMem_support_mvPolynomial`, `TauCeti.eq_univ_of_annihilator_notMem_eval_mvPolynomial`: torsion-free support theorems over polynomial rings.
- `TauCeti.IsLinearTranslate`, `TauCeti.isLinearTranslate_iff`, `TauCeti.isLinearTranslate_def`, `TauCeti.isConnectedComponent_iff_fst_image_eq`, `TauCeti.AddSubgroup.interior_eq_empty_of_ne_top`, `TauCeti.IsClosed.interior_biUnion_eq_empty`, `TauCeti.exists_notMem_biUnion_proper_closed_cosets`, `TauCeti.exists_forall_const_on_slice_of_finite_linear_translates`: linear translates, non-covering of connected topological groups by finite unions of proper closed cosets, and slice constancy for cohomology jump loci.
- `TauCeti.gaussianTorusHolomorphicOneForm`, `TauCeti.zeroLocus_gaussianTorusHolomorphicOneForm`, `TauCeti.everywhereLinearlyIndependent_gaussianTorusHolomorphicOneForm`, `TauCeti.eq_zero_of_mem_holomorphicOneForm_onePoint`, `TauCeti.not_exists_everywhereLinearlyIndependent_onePoint`: concrete `[Nontrivial]` witnesses on `GaussianComplexTorus` and `OnePoint ℂ`.

**Literature-linked results**

- *theorem, close match* — Proves exactness of the exterior wedge Koszul complex, Baire/coset linear-translate slice constancy lemmas, pullback zero-locus formulas, and witnesses on the Gaussian complex torus. (34 declarations; Green & Lazarsfeld 1987)
- *theorem, close match* — Establishes linear-subtorus structure properties for jump loci and holomorphic one-form wedge complexes in Higgs/Dolbeault cohomology. (9 declarations; Simpson 1992)

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Green & Lazarsfeld 1987](https://doi.org/10.1007/bf01388711), *Deformation theory, generic vanishing theorems, and some conjectures of Enriques, Catanese and Beauville*; [Simpson 1992](https://doi.org/10.1007/bf02699491), *Higgs bundles and local systems*


### Hilbert-Space Harmonic Representatives, Weak Compactness, and Weighted $L^2$ Limits

`PaperLib.Geometry.Hodge.HilbertDolbeault` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Hodge/HilbertDolbeault.lean) · 44 public theorems · 2 definitions · 798 lines

Functional-analytic and measure-theoretic foundations for Hilbert-space Dolbeault and $L^2$ Hodge theory, formalizing (`\label{subsec:geom-hodge-hilbert-dolbeault}`):

1. **Hilbert-space Hodge harmonic representatives (`harmonicRep`)**: orthogonal projection onto the orthogonal complement of a closed coboundary subspace $B \subseteq H$, Pythagorean norm decomposition, minimal-norm property within a cohomology class $\beta + B$, uniqueness of harmonic representatives, and invariance of continuous cohomology quotient maps $T : H \to_L Q$ on kernels.
2. **Weak sequential compactness in arbitrary complex Hilbert spaces (`TendstoWeak`)**: sequential weak convergence, uniqueness, linearity, weak lower semicontinuity of the norm and squared norm, Eberlein–Šmulian weak sequential compactness (`exists_tendstoWeak_subseq`, without separability), weak continuity of continuous linear maps (and norm convergence into finite-dimensional targets), and distributional $\bar{\partial}$-closedness under weak limits.
3. **Weighted $L^2$ dominated and monotone convergence**: small-parameter limit $\lim_{\rho \to 0^+} \int e^{-\rho \psi} f\,d\mu = \int f\,d\mu$ for nonpositive measurable weights $\psi \le 0$, factor-$2$ parameter selection, and monotone weight supremum identities.
4. **Nontrivial witnesses**: strict norm decrease of `harmonicRep` on $\mathbb{C}^2$ and the canonical orthonormal basis in $\ell^2(\mathbb{N}, \mathbb{C})$ converging weakly to $0$ while maintaining unit norm.

**Main declarations**

- `TauCeti.harmonicRep`, `TauCeti.harmonicRep_def`, `TauCeti.harmonicRep_eq_starProjection_orthogonal`, `TauCeti.harmonicRep_mem_orthogonal`, `TauCeti.sub_harmonicRep_mem`, `TauCeti.harmonicRep_sub_mem`, `TauCeti.norm_sq_harmonicRep_add_norm_sq_starProjection`, `TauCeti.norm_harmonicRep_le`, `TauCeti.norm_sq_harmonicRep_le`, `TauCeti.harmonicRep_eq_of_sub_mem`, `TauCeti.norm_harmonicRep_le_of_sub_mem`, `TauCeti.eq_harmonicRep_iff_sub_mem_and_mem_orthogonal`, `TauCeti.eq_harmonicRep_of_sub_mem_of_mem_orthogonal`, `TauCeti.isClosed_ker_clm`, `TauCeti.map_harmonicRep_ker`.
- `TauCeti.TendstoWeak`, `TauCeti.tendstoWeak_def`, `TauCeti.tendstoWeak_iff`, `TauCeti.tendstoWeak_of_tendsto_norm`, `TauCeti.TendstoWeak.unique`, `TauCeti.TendstoWeak.add`, `TauCeti.TendstoWeak.smul`, `TauCeti.TendstoWeak.comp_strictMono`, `TauCeti.norm_le_of_tendstoWeak`, `TauCeti.norm_sq_le_of_tendstoWeak`, `TauCeti.exists_tendstoWeak_subseq`, `TauCeti.tendsto_strongDual_comp_of_tendstoWeak`, `TauCeti.map_eq_of_tendstoWeak`, `TauCeti.tendsto_of_tendstoWeak_finiteDimensional`, `TauCeti.inner_eq_zero_of_tendstoWeak_of_tendsto_zero`, `TauCeti.weak_dbar_eq_zero_of_norm_le_tendsto_zero`, `TauCeti.weak_dbar_eq_zero_of_tendsto_norm_zero`.
- `TauCeti.tendsto_lintegral_exp_neg_mul_zero`, `TauCeti.exists_rho_lintegral_exp_neg_mul_le_two_mul`, `TauCeti.lintegral_monotone_weight_le`, `TauCeti.iSup_lintegral_weight_eq`.
- `TauCeti.exists_nontrivial_harmonicRep_witness`, `TauCeti.exists_nontrivial_tendstoWeak_witness`.

**Literature-linked results**

- *theorem, close match* — Proves minimal-norm characterization of orthogonal harmonic representatives, weak sequential compactness and lower semicontinuity of norms, weak ∂̄ closedness, and monotone/convex weight L² integral bounds. (44 declarations; Hörmander 1965)
- *theorem, close match* — Establishes weak convergence uniqueness, Banach-Alaoglu/Eberlein-Šmulian subsequence extraction, and continuous linear operator preservation in Hilbert spaces. (15 declarations; Bartle, Dunford & Schwartz 1955)

**Sources**: [Hörmander 2003](https://doi.org/10.1007/978-3-642-61497-2), *The Analysis of Linear Partial Differential Operators. I: Distribution Theory and Fourier Analysis*; [Hörmander 1965](https://doi.org/10.1007/bf02391775), *L2 estimates and existence theorems for the ∂̄ operator*; [Bartle, Dunford & Schwartz 1955](https://doi.org/10.4153/cjm-1955-032-1), *Weak Compactness and Vector Measures*


### Pointwise Kähler Lefschetz $\mathfrak{sl}_2$-Theory and Hermitian Metric Comparison

`PaperLib.Geometry.Hodge.KahlerLefschetz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Hodge/KahlerLefschetz.lean) · 83 public theorems · 20 definitions · 1,288 lines

Pointwise algebraic Kähler geometry on $(p, q)$-forms on $\mathbb{C}^n$, formalizing: Hermitian $(p, q)$-forms, Lefschetz operators $L_\omega, \Lambda_\omega$, the Kähler $\mathfrak{sl}_2$ commutator, Hard Lefschetz, exact $(n, q)$-form curvature identities with sharpness counterexamples, compound pullbacks (Cauchy–Binet), simultaneous congruence diagonalization, volume-weighted Loewner monotonicity, the `TauCeti.hermMat` bridge, and $\mathbb{C}^2$ witnesses.

**Main declarations**

- `TauCeti.BidegreeIdx`, `TauCeti.BidegreeForm`, `TauCeti.bidegreeBasis`, `TauCeti.bidegreeCast`, `TauCeti.card_bidegreeIdx`, `TauCeti.finrank_bidegreeForm`, `TauCeti.insertSign`, `TauCeti.lefschetzElem`, `TauCeti.lefschetzElemAdjoint`, `TauCeti.lefschetzWedge`, `TauCeti.lefschetzAdjoint`, `TauCeti.lefschetzWedgePow`, `TauCeti.lefschetzAdjointPow`, `TauCeti.diagCurvatureWedge`, `TauCeti.diagAntiholWeight`.
- `TauCeti.lefschetz_sl2_commutator`, `TauCeti.lefschetzAdjoint_lefschetzWedge_of_zero`, `TauCeti.lefschetzAdjoint_lefschetzWedgePow_of_zero`, `TauCeti.lefschetzAdjoint_lefschetzWedgePow_top`, `TauCeti.not_lefschetzAdjoint_eq_mul_succ`, `TauCeti.inner_lefschetzWedgePow_top`, `TauCeti.norm_sq_lefschetzWedgePow_top`, `TauCeti.lefschetzTopEquiv`, `TauCeti.diagCurvatureWedge_lefschetzWedgePow_top`, `TauCeti.re_inner_diagCurvatureWedge_top`, `TauCeti.re_inner_diagCurvatureWedge_top_counterexample`.
- `TauCeti.bidegreePullback`, `TauCeti.bidegreeMetricNormSq`, `TauCeti.bidegreeVolumeNormSq`, `TauCeti.exists_simultaneous_congruence_of_posDef`, `TauCeti.bidegreeVolumeNormSq_top_zero_eq`, `TauCeti.bidegreeVolumeNormSq_top_le`, `TauCeti.bidegreeVolumeNormSq_zero_ge`, `TauCeti.hermMat_sub_posSemidef_iff`, `TauCeti.bidegreeVolumeNormSq_hermMat_top_zero_eq`, `TauCeti.bidegreeVolumeNormSq_hermMat_top_le`, `TauCeti.bidegreeVolumeNormSq_hermMat_zero_ge`, `TauCeti.bidegreeVolumeNormSq_diag_witness`.

**Literature-linked results**

- *theorem, close match* — Proves the sl₂(C) commutation relations [L, Λ] = H, [H, L] = 2L, [H, Λ] = -2Λ together with pointwise Hard Lefschetz bijectivity, Lefschetz primitive decomposition, and pointwise Hodge-Riemann positivity. (83 declarations; Deligne, Griffiths, Morgan & Sullivan 1975)

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Deligne, Griffiths, Morgan & Sullivan 1975](https://doi.org/10.1007/bf01389853), *Real homotopy theory of Kähler manifolds*


### Mixed Hodge Numbers, Bivariate Hodge–Deligne Laurent Polynomials, and Deligne Bigrading

`PaperLib.Geometry.Hodge.MixedNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Hodge/MixedNumber.lean) · 70 public theorems · 19 definitions · 927 lines

This module develops the foundational numerical and bivariate Laurent polynomial invariants of mixed Hodge structures (`TauCeti.Hodge.MixedHodgeStructure`):

1. **Mixed Hodge numbers, finite support, and bivariate Hodge–Deligne Laurent polynomials**: for each bidegree `(p, q) : ℤ × ℤ`, `mhs.hodgeNumber p q` is the `p`-th Hodge number of the weight-`(p + q)` graded pure Hodge structure `mhs.gradedHodgeStructure (p + q)`. Boundedness of the weight and Hodge filtrations confines `{pq | mhs.hodgeNumber pq.1 pq.2 ≠ 0}` to a finite set `mhs.hodgeSupport : Finset (ℤ × ℤ)`. Summing over `mhs.hodgeSupport` inside the group algebra `AddMonoidAlgebra ℤ (ℤ × ℤ)` ($\mathbb{Z}[u^{\pm 1}, v^{\pm 1}]$) defines `mhs.hodgePolynomial` and `mhs.ePolynomial`, interrelated by the sign-scaling ring equivalence `hodgeSignRingEquiv` sending $(u, v) \mapsto (-u, -v)$, together with canonical ring-homomorphism specializations to the weight Laurent polynomial `mhs.weightPolynomial`, the Hodge $\chi_y$-Laurent polynomial `mhs.chiYPolynomial`, the signed Euler evaluation `mhs.eulerChar`, and the total Hodge rank `mhs.totalHodgeRank`.
2. **Deligne-piece identification, conjugation symmetry, pure/Tate specializations, and dimension partition**: restricting the quotient map $W_{p+q, \mathbb{C}} \twoheadrightarrow W_{p+q, \mathbb{C}} / W_{p+q-1, \mathbb{C}}$ to Deligne's canonical bigrading piece $I^{p, q}$ produces $\mathbb{C}$-linear equivalences `mhs.deligneSplittingComplexGradedEquiv p q` and `mhs.deligneSplittingGradedEquiv p q`, identifying `Module.finrank ℂ (mhs.deligneSplitting p q)` with `mhs.hodgeNumber p q` unconditionally. Pure Hodge symmetry on `gr^W_{p+q}` yields `mhs.hodgeNumber p q = mhs.hodgeNumber q p` and swap invariance of both `hodgePolynomial` and `ePolynomial`. Pure structures `MixedHodgeStructure.ofPure` and Tate structures `tateMixed m` specialize cleanly, and on `[FiniteDimensional ℚ Vℚ]` the mixed Hodge numbers partition `Module.finrank ℚ Vℚ = Module.finrank ℂ Vℂ`.

**Main declarations**

- `TauCeti.Hodge.hodgeSignRingEquiv`, `TauCeti.Hodge.hodgeSwapAlgEquiv`, `TauCeti.Hodge.weightEvalRingHom`, `TauCeti.Hodge.chiYEvalRingHom`, `TauCeti.Hodge.totalEvalRingHom`, `TauCeti.Hodge.laurentEvalRingHom`: canonical ring homomorphisms and involutive equivalences on `AddMonoidAlgebra ℤ (ℤ × ℤ)` and `LaurentPolynomial ℤ`.
- `TauCeti.Hodge.MixedHodgeStructure.hodgeNumber`, `TauCeti.Hodge.MixedHodgeStructure.hodgeSupport`, `TauCeti.Hodge.MixedHodgeStructure.hodgePolynomial`, `TauCeti.Hodge.MixedHodgeStructure.ePolynomial`: mixed Hodge numbers, finite support, and bivariate Hodge and Hodge–Deligne $E$-polynomials in `AddMonoidAlgebra ℤ (ℤ × ℤ)`.
- `TauCeti.Hodge.MixedHodgeStructure.weightPolynomial`, `TauCeti.Hodge.MixedHodgeStructure.chiYPolynomial`, `TauCeti.Hodge.MixedHodgeStructure.eulerChar`, `TauCeti.Hodge.MixedHodgeStructure.totalHodgeRank`: univariate Laurent and integer evaluations.
- `TauCeti.Hodge.MixedHodgeStructure.deligneSplittingComplexGradedEquiv`, `TauCeti.Hodge.MixedHodgeStructure.deligneSplittingGradedEquiv`, `TauCeti.Hodge.MixedHodgeStructure.finrank_deligneSplitting`: canonical $\mathbb{C}$-linear isomorphisms $I^{p, q}(H) \simeq \mathrm{gr}^W_{p+q}(H)^{p, q}$ and unconditional dimension identification.
- `TauCeti.Hodge.MixedHodgeStructure.hodgeNumber_symm`, `TauCeti.Hodge.MixedHodgeStructure.hodgeSwapAlgEquiv_hodgePolynomial`, `TauCeti.Hodge.MixedHodgeStructure.hodgeSwapAlgEquiv_ePolynomial`, `TauCeti.Hodge.MixedHodgeStructure.sum_hodgeSupport_hodgeNumber_eq_finrank_rat`: conjugation symmetry and rational/complex dimension partition.

**Literature-linked results**

- *theorem, exact match* — Proves conjugation symmetry h^{p,q} = h^{q,p}, dimension summation formulas for weight and Hodge filtrations, and behavior of mixed Hodge numbers under direct sums, duals, tensor products, and Tate twists. (70 declarations; Deligne 1971)

**Sources**: [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*; [Deligne 1971](https://doi.org/10.1007/bf02684692), *Théorie de Hodge : II*


### Deligne's Real Splitting: Bigrading, Conjugation Symmetry, and Functoriality

`PaperLib.Geometry.Hodge.RealSplitting.Bigrading` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Hodge/RealSplitting/Bigrading.lean) · 36 public theorems · 6 definitions · 714 lines

Building on `PaperLib.Geometry.Hodge.RealSplitting.Operator`, this module defines Deligne's real splitting subspaces `mhs.realSplitting p q` (transporting `mhs.deligneSplitting p q` along `mhs.realSplittingMod`) and establishes their fundamental structural properties:

- internal direct-sum decomposition `isInternal_realSplittingFamily`;
- exact conjugation symmetry `(mhs.realSplitting p q).map (latticeConj hℂ) = mhs.realSplitting q p`;
- weight filtration recovery `WC_eq_iSup_realSplitting` and weight-graded Hodge component identification `map_realSplitting_eq_piece`;
- vanishing bounds from `WC_bot`, `WC_top`, `WQ_top`, and `F_bot` (in both bidegrees);
- naturality of `deligneProj`, `swappedConj`, `realSplittingUnipotent`, `realSplittingLog`, `realSplittingFlow`, `realSplittingMod`, and `realSplitting` under morphisms of mixed Hodge structures;
- specialization to pure Hodge structures (`ofPure`) and rank-one Tate structures (`ofPure` of `tate m`), together with an explicit non-split extension of `ℤ(0)` by `ℤ(1)` witnessing `realSplitting ≠ deligneSplitting` and `realSplittingMod ≠ LinearEquiv.refl`.

**Main declarations**

- `TauCeti.Hodge.MixedHodgeStructure.realSplitting`, `TauCeti.Hodge.MixedHodgeStructure.realSplittingFamily`, `TauCeti.Hodge.MixedHodgeStructure.realSplittingEquivDeligne`: Deligne's conjugate-symmetric real splitting subspaces and canonical equivalence with Deligne's bigrading.
- `TauCeti.Hodge.MixedHodgeStructure.isInternal_realSplittingFamily`, `TauCeti.Hodge.MixedHodgeStructure.map_latticeConj_realSplitting`, `TauCeti.Hodge.MixedHodgeStructure.WC_eq_iSup_realSplitting`, `TauCeti.Hodge.MixedHodgeStructure.map_realSplitting_eq_piece`: internal direct sum, exact conjugation symmetry, weight filtration recovery, and graded piece identification.
- `TauCeti.Hodge.MixedHodgeStructure.Hom.commutes_realSplittingMod`, `TauCeti.Hodge.MixedHodgeStructure.Hom.map_realSplitting_le`: functoriality for morphisms.
- `TauCeti.Hodge.MixedHodgeStructure.ofPure_realSplitting_eq_deligneSplitting`, `TauCeti.Hodge.ofPure_tate_realSplitting`, `TauCeti.Hodge.exists_realSplitting_ne_deligneSplitting`: pure/Tate specialization and non-split mixed witness.

**Literature-linked results**

- *theorem, exact match* — Proves internal direct-sum decomposition, conjugation symmetry, recovery of the complexified weight filtration, functoriality under mixed Hodge morphisms, and pure/non-pure specializations of Deligne real splitting. (36 declarations; Cattani, Kaplan & Schmid 1986)
- *theorem, close match* — Establishes foundational comparison properties between Deligne bigradings and weight/Hodge filtrations on mixed Hodge structures. (11 declarations; Deligne 1974)

**Sources**: [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*; [Cattani, Kaplan & Schmid 1986](https://doi.org/10.2307/1971333), *Degeneration of Hodge Structures*; [Deligne 1974](https://doi.org/10.1007/bf02685881), *Théorie de Hodge : III*


### Multiplicativity of Deligne's Real Splitting for Bilinear Maps and Lie Algebras

`PaperLib.Geometry.Hodge.RealSplitting.Bilinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Hodge/RealSplitting/Bilinear.lean) · 15 public theorems · 3 definitions · 649 lines

This module proves that Deligne's real-splitting automorphism `mhs.realSplittingMod` and real splitting subspaces `mhs.realSplitting p q` are compatible with bilinear pairings respecting lattice conjugation, the weight filtration, and the Hodge filtration:

- `TauCeti.Hodge.IsCompatibleComplexBilinear`: predicate for a complex bilinear map `B : V₁ℂ →ₗ[ℂ] V₂ℂ →ₗ[ℂ] V₃ℂ` intertwining lattice conjugation and preserving `WC` and `F` additively;
- `TauCeti.Hodge.IsCompatibleComplexBilinear.map_deligneSplitting`: compatibility with Deligne's canonical bigrading;
- `TauCeti.Hodge.IsCompatibleComplexBilinear.commutes_swappedConj`, `commutes_realSplittingUnipotent`, `commutes_realSplittingFlow`, `commutes_realSplittingMod`, and `map_realSplitting`: compatibility with the swapped conjugation, unipotent operator, exponential flow, real-splitting automorphism, and real splitting subspaces (proved without any finite-dimensionality assumption via an elementary polynomial-vanishing induction on `ℕ`);
- `TauCeti.Hodge.rationalBilinearToComplex` and `TauCeti.Hodge.isCompatibleComplexBilinear_rationalBilinearToComplex`: canonical complexification of rational bilinear maps preserving `WQ` and `F`;
- `TauCeti.Hodge.complexLieBracket`, `TauCeti.Hodge.isCompatibleComplexBilinear_lieBracket`, `TauCeti.Hodge.MixedHodgeStructure.realSplittingMod_lie`, and `TauCeti.Hodge.MixedHodgeStructure.lie_mem_realSplitting`: specialization to a bracket-compatible mixed Hodge structure on a rational Lie algebra `𝔤` (with complexification `ℂ ⊗[ℚ] 𝔤`).

**Main declarations**

- `TauCeti.Hodge.IsCompatibleComplexBilinear`: compatibility predicate for complex bilinear maps.
- `TauCeti.Hodge.IsCompatibleComplexBilinear.map_deligneSplitting`, `TauCeti.Hodge.IsCompatibleComplexBilinear.commutes_realSplittingFlow`, `TauCeti.Hodge.IsCompatibleComplexBilinear.commutes_realSplittingMod`, `TauCeti.Hodge.IsCompatibleComplexBilinear.map_realSplitting`: multiplicativity of Deligne's bigrading, real-splitting flow, automorphism, and real splitting.
- `TauCeti.Hodge.rationalBilinearToComplex`, `TauCeti.Hodge.isCompatibleComplexBilinear_rationalBilinearToComplex`: complexification of compatible rational bilinear maps.
- `TauCeti.Hodge.complexLieBracket`, `TauCeti.Hodge.isCompatibleComplexBilinear_lieBracket`, `TauCeti.Hodge.MixedHodgeStructure.realSplittingMod_lie`, `TauCeti.Hodge.MixedHodgeStructure.lie_mem_realSplitting`: Lie automorphism and Lie bigrading compatibility on `ℂ ⊗[ℚ] 𝔤`.

**Literature-linked results**

- *theorem, exact match* — Proves bidegree orthogonality I^{p,q} ⊥ I^{r,s} when (p+r, q+s) ≠ (n, n) for bilinear forms compatible with a weight-n mixed Hodge morphism and Deligne real splitting. (15 declarations; Cattani, Kaplan & Schmid 1986)

**Sources**: [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*; [Cattani, Kaplan & Schmid 1986](https://doi.org/10.2307/1971333), *Degeneration of Hodge Structures*


### Deligne's Real-Splitting Operator and Nilpotent Logarithm Calculus

`PaperLib.Geometry.Hodge.RealSplitting.Operator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Hodge/RealSplitting/Operator.lean) · 51 public theorems · 15 definitions · 1,016 lines

This module constructs the canonical direct-sum projections `deligneProj`, the swapped conjugation involution `swappedConj`, the unipotent discrepancy operator `realSplittingUnipotent = latticeConj ∘ swappedConj`, its nilpotent logarithm `realSplittingLog = log u`, the one-parameter exponential flow `realSplittingFlow t = exp(t δ)`, and Deligne's real-splitting automorphism `realSplittingMod = exp(δ / 2)` for an arbitrary mixed Hodge structure (without any finite-dimensionality hypothesis).

**Main declarations**

- `TauCeti.Hodge.MixedHodgeStructure.deligneEquiv`, `TauCeti.Hodge.MixedHodgeStructure.deligneProj`: canonical direct-sum equivalence and bidegree projections for Deligne's bigrading.
- `TauCeti.Hodge.MixedHodgeStructure.swappedConj`, `TauCeti.Hodge.MixedHodgeStructure.realSplittingUnipotent`: the swapped conjugate-linear involution `c₀` and the unipotent automorphism `u = c ∘ c₀`.
- `TauCeti.Hodge.MixedHodgeStructure.realSplittingLog`, `TauCeti.Hodge.MixedHodgeStructure.realSplittingFlow`, `TauCeti.Hodge.MixedHodgeStructure.realSplittingMod`: the nilpotent logarithm `δ = log u`, the one-parameter flow `exp(t δ)`, and Deligne's real-splitting automorphism `g = exp(δ / 2)`.

**Literature-linked results**

- *theorem, exact match* — Proves nilpotency and (-1,-1)-weight-drop of δ, real-structure conjugation identities, and transformation of the opposite splitting into Deligne real splitting via exp(δ/2). (51 declarations; Cattani, Kaplan & Schmid 1986)

**Sources**: [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*; [Cattani, Kaplan & Schmid 1986](https://doi.org/10.2307/1971333), *Degeneration of Hodge Structures*


### Circle Harmonic Realizations and Middle-Degree Self-Dual Harmonic Splitting

`PaperLib.Geometry.Hodge.SelfDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Hodge/SelfDual.lean) · 51 public theorems · 6 definitions · 653 lines

This module completes the Riemannian geometric Hodge theory:

1. **Nontrivial circle realization (`S¹ ⊆ ℂ`, `m = 1`)**: on the round unit circle `Circle` with its counterclockwise orientation `TauCeti.circleOrientation`, the constant `0`-form `1` and the Riemannian volume `1`-form `vol_{o_{S¹}}` are nonzero harmonic forms with nonzero de Rham classes, providing `[Nontrivial]` instances on `harmonicForms` in degrees `0` and `1`, whereas the differential `d(Re|_{S¹})` of the real-part coordinate function is a nonzero exact `1`-form that is not harmonic.
2. **Middle-degree self-dual and anti-self-dual harmonic splitting (`m = k + k`, `k` even)**: both middle-degree projections `P_+` and `P_-` commute with the Hodge Laplacian `Δ`, preserve `harmonicForms`, swap under orientation reversal, and induce an internal complementation `ℋ^k(M) = ℋ^k_+(M, o) ⊕ ℋ^k_-(M, o)` and `ℝ`-linear isomorphism `TauCeti.harmonicSelfDualDecompEquiv`. On a compact Hausdorff boundaryless manifold, closed (anti-)self-dual `k`-forms are automatically harmonic, satisfy orthogonal and definite cup-wedge intersection identities, and inject into disjoint subspaces of `H^k_dR(M)`.

**Main declarations**

- `TauCeti.circleConstOneForm`, `TauCeti.circleExactOneForm`, `TauCeti.circleVolumeForm_mem_harmonicForms`, `TauCeti.circleExactOneForm_notMem_harmonicForms`, `TauCeti.exists_smoothForm_circle_one_mem_harmonicForms_and_notMem`: nontrivial harmonic `0`-form and `1`-form witnesses and exact non-harmonic `1`-form witness on `Circle`.
- `TauCeti.harmonicSelfDualForms`, `TauCeti.harmonicAntiSelfDualForms`, `TauCeti.isCompl_harmonicSelfDualForms_submoduleOf`, `TauCeti.harmonicSelfDualDecompEquiv`, `TauCeti.finrank_harmonicForms_eq_add_selfDual`: middle-degree self-dual and anti-self-dual harmonic subspaces, internal complementation, bundled product isomorphism, and finite-dimensional dimension decomposition.
- `TauCeti.harmonicSelfDualForms_eq_closedForms_inf_selfDualForms`, `TauCeti.harmonicAntiSelfDualForms_eq_closedForms_inf_antiSelfDualForms`, `TauCeti.integralTopForm_wedge_selfDual_antiSelfDual_eq_zero`, `TauCeti.integralTopForm_wedge_self_of_mem_harmonicSelfDualForms`, `TauCeti.integralTopForm_wedge_self_of_mem_harmonicAntiSelfDualForms`, `TauCeti.disjoint_map_toDeRhamCohomology_harmonicSelfDual_antiSelfDual`: automatic harmonicity of closed (anti-)self-dual forms on compact boundaryless manifolds, cup-wedge orthogonality and definiteness, and cohomological disjointness.

**Literature-linked results**

- *theorem, close match* — Proves that the middle-degree Hodge star is an involution in dimension 4m, decomposing smooth and harmonic 2m-forms into L²-orthogonal self-dual and anti-self-dual eigenspaces. (51 declarations; Schwarz 1995)

**Sources**: [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Warner 1983](https://doi.org/10.1007/978-1-4757-1799-0), *Foundations of Differentiable Manifolds and Lie Groups*; [Schwarz 1995](https://doi.org/10.1007/bfb0095978), *Hodge Decomposition—A Method for Solving Boundary Value Problems*


