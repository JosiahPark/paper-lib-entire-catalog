# CR Hypersurface

Area `PaperLib.Geometry.CRHypersurface` of DeepMind's PaperLib: 11 modules, 469 public theorems, 108 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 18 | Smooth Real-Analytic CR Hypersurfaces and Intrinsic CR Tangent Hyperplanes |
| `CartanChernMoser` | 14 | Cartan--Tresse--Hachtroudi--Chern--Moser Local Sphericity and Pseudosphericity Criteria |
| `DegenerateLocus` | 11 | Real-Analyticity and Codimension of the CR Levi-Degenerate Locus |
| `DirectionalDerivative` | 84 | Directional Derivatives, Coordinate Partials, and Recentered Graphing Functions |
| `GraphingChart` | 43 | Complexified Graphing Charts and the Intrinsic Reality Identity |
| `Heisenberg` | 67 | Model Heisenberg Pseudospheres and Local Pseudosphericity |
| `LeviForm` | 22 | Intrinsic CR Levi Nondegeneracy, Hadamard Division, and Local Biholomorphisms |
| `SegreCurvature` | 84 | Segre Cofactor Derivations, Hachtroudi's Operator, and Segre Curvatures |
| `SegreLevi` | 4 | Smoothness of Real Graphed Hypersurfaces and Segre--Levi Nondegeneracy Equivalence |
| `SegreMatrix` | 61 | Segre--Levi Matrices, Determinants, and Scalar-Bundled Equivalence |
| `Sharpness` | 61 | Hypothesis-Sharpness Counterexamples for Local CR Curvature Criteria |

### Smooth Real-Analytic CR Hypersurfaces and Intrinsic CR Tangent Hyperplanes

`PaperLib.Geometry.CRHypersurface.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CRHypersurface/Basic.lean) · 18 public theorems · 12 definitions · 624 lines

Flags: 1 formalization caveat

Foundational infrastructure for geometrically smooth real-analytic Cauchy–Riemann (CR) hypersurfaces $M \subseteq \mathbb{C}^n \times \mathbb{C}$, their $(2n + 1)$-dimensional manifold structure, and their real and CR tangent hyperplanes:

- Canonical real-linear coordinate equivalence `TauCeti.realCoordEquivCn1` and `n = 1` scalar equivalence `TauCeti.equivFinOneCn1`.
- `TauCeti.IsRealAnalyticCRHypersurface`, local real-analytic defining function characterization `TauCeti.isRealAnalyticCRHypersurface_iff_exists_definingFun`, local closedness, canonical $(2n + 1)$-manifold `ChartedSpace` structure `TauCeti.IsRealAnalyticCRHypersurface.chartedSpace`, and Lebesgue covering dimension `TauCeti.IsRealAnalyticCRHypersurface.coveringDim_eq`.
- Intrinsic real and CR tangent spaces `TauCeti.realTangentSpaceCn1` and `TauCeti.crHypersurfaceTangent`, kernel characterizations via local defining functions, and complex dimension $n$ (`TauCeti.IsRealAnalyticCRHypersurface.finrank_crHypersurfaceTangent`).

**Main declarations**

- `TauCeti.equivFinOneCn1`, `TauCeti.realCoordEquivCn1`, `TauCeti.IsRealAnalyticCRHypersurface`, `TauCeti.surjective_of_ne_zero_clm`, `TauCeti.isRealAnalyticCRHypersurface_iff_exists_definingFun`, `TauCeti.IsRealAnalyticCRHypersurface.isLocallyClosed`, `TauCeti.IsRealAnalyticCRHypersurface.chartedSpace`, `TauCeti.IsRealAnalyticCRHypersurface.coveringDim_eq`.
- `TauCeti.realTangentSpaceCn1`, `TauCeti.crHypersurfaceTangent`, `TauCeti.realTangentSpaceCn1_eq_ker_fderiv`, `TauCeti.crHypersurfaceTangent_eq_ker_extendRCLike`, `TauCeti.IsRealAnalyticCRHypersurface.finrank_crHypersurfaceTangent`.

**Literature-linked results**

- *theorem, exact match* — Real-analytic CR hypersurfaces in C^{n+1}, slice-chart atlas, real tangent space, and intrinsic CR tangent hyperplane T_p M cap i T_p M. (7 declarations; Baouendi, Ebenfelt & Rothschild 1999; Jacobowitz 1990)
- *theorem, exact match* — Real dimension 2n + 1 of CR hypersurfaces in C^{n+1} and complex dimension n of the CR tangent hyperplane. (5 declarations; Baouendi, Ebenfelt & Rothschild 1999; Jacobowitz 1990)

**Sources**: [Baouendi, Ebenfelt & Rothschild 1999](https://doi.org/10.1515/9781400883967), *Real Submanifolds in Complex Space and Their Mappings*; [Jacobowitz 1990](https://doi.org/10.1090/surv/032), *An Introduction to CR Structures*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Cartan--Tresse--Hachtroudi--Chern--Moser Local Sphericity and Pseudosphericity Criteria

`PaperLib.Geometry.CRHypersurface.CartanChernMoser` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CRHypersurface/CartanChernMoser.lean) · 14 public theorems · 0 definitions · 493 lines

Local biholomorphic equivalence criteria for smooth real-analytic Cauchy--Riemann (CR) hypersurfaces relative to model Heisenberg spheres and pseudospheres:

1. Isometric properties of the $n = 1$ coordinate identifications `TauCeti.equivFinOneCn1` and `TauCeti.equivFinOneGraphArg`, and open-domain Heisenberg base cases (`TauCeti.isSphericalAt_graphedHypersurface_heisenbergSphereGraphingFunC2_iff`, `TauCeti.isSomePseudoSphericalAt_graphedHypersurfaceTBar_heisenbergGraphingFunTBar_iff`).
2. **Cartan--Tresse--Chern--Moser--Merker local sphericity criterion in $\mathbb{C}^2$** (`TauCeti.isSphericalAt_graphedHypersurface_iff_isSegreSphericalAt`): at an analytic, intrinsically real, Segre--Levi nondegenerate point $p \in \Gamma_\Theta(U)$ ($U \subseteq \mathbb{C}^2$ open), local sphericity of $\Gamma_\Theta(U)$ at $p$ is equivalent to Segre sphericity $\mathcal{D}(\Theta)^4(\Theta_{zz}) =^{\mathcal{N}(\kappa_{(1)}(p))} 0$.
3. **Cartan--Hachtroudi--Tanaka--Chern--Moser--Merker local pseudosphericity criterion in $\mathbb{C}^{n+1}$ ($n \ge 2$)** (`TauCeti.isSomePseudoSphericalAt_graphedHypersurfaceTBar_iff_isSegreHachtroudiFlatAt`): for $n \ge 2$, at an analytic, intrinsically real, Segre--Levi nondegenerate point $p \in \Gamma_{n, \Theta}(U_0)$ ($U_0 \subseteq (\mathrm{Fin}\, n \to \mathbb{C}) \times \mathbb{C}$ open), local pseudosphericity of $\Gamma_{n, \Theta}(U_0)$ at $p$ is equivalent to Segre--Hachtroudi flatness $\mathcal{W}_n(\Theta) =^{\mathcal{N}(\kappa_n(p))} 0$.
4. Chart-level consequences for recentered graphing functions, bundled $n = 1$ graphed hypersurfaces, and intrinsic complex-affine graphing charts on arbitrary smooth real-analytic CR hypersurfaces $M \subseteq (\mathrm{Fin}\, n \to \mathbb{C}) \times \mathbb{C}$.

**Main results**

- `TauCeti.norm_equivFinOneCn1`, `TauCeti.norm_equivFinOneGraphArg`, `TauCeti.isSphericalAt_graphedHypersurface_heisenbergSphereGraphingFunC2_iff`, `TauCeti.isSomePseudoSphericalAt_graphedHypersurfaceTBar_heisenbergGraphingFunTBar_iff`.
- `TauCeti.isSphericalAt_graphedHypersurface_iff_isSegreSphericalAt`, `TauCeti.isSomePseudoSphericalAt_graphedHypersurfaceTBar_iff_isSegreHachtroudiFlatAt`.
- `TauCeti.isSphericalAt_graphedHypersurface_iff_recenter_zero`, `TauCeti.isSomePseudoSphericalAt_graphedHypersurfaceTBar_iff_recenter_zero`, `TauCeti.isSomePseudoSphericalAt_one_graphedHypersurfaceTBar_iff_isSegreSphericalAt`, `TauCeti.IsRealAnalyticCRHypersurface.exists_chart_isSphericalAt_iff`, `TauCeti.IsRealAnalyticCRHypersurface.isSomePseudoSphericalAt_iff_of_chart`, `TauCeti.IsRealAnalyticCRHypersurface.exists_chart_isSomePseudoSphericalAt_iff`.

**Literature-linked results**

- *theorem, exact match* — Stating the Cartan-Chern-Moser-Merker local sphericity equivalence for real-analytic Levi-nondegenerate graphed hypersurfaces in C^2. (1 declaration; Cartan 1932; Chern & Moser 1974; Merker 2010)
- *theorem, exact match* — Stating the Cartan-Hachtroudi-Tanaka-Chern-Moser-Merker local pseudosphericity criterion in C^{n+1} for n >= 2. (1 declaration; Cartan 1932; Tanaka 1962; Chern & Moser 1974; Merker 2010)
- *theorem, exact match* — Chart-independent local sphericity and pseudosphericity criteria on intrinsic real-analytic CR hypersurfaces and Heisenberg sphere base case. (4 declarations; Chern & Moser 1974; Baouendi, Ebenfelt & Rothschild 1999; Jacobowitz 1990)

**Sources**: [Baouendi, Ebenfelt & Rothschild 1999](https://doi.org/10.1515/9781400883967), *Real Submanifolds in Complex Space and Their Mappings*; [Jacobowitz 1990](https://doi.org/10.1090/surv/032), *An Introduction to CR Structures*; [Čap & Slovák 2009](https://doi.org/10.1090/surv/154), *Parabolic Geometries I*; [Cartan 1932](https://openalex.org/W2995330166), *Sur la géométrie pseudo-conforme des hypersurfaces de l'espace de deux variables complexes*; [Chern & Moser 1974](https://doi.org/10.1007/bf02392146), *Real hypersurfaces in complex manifolds*; [Merker 2010](https://doi.org/10.1080/17476931003728370), *Nonrigid spherical real analytic hypersurfaces in C^2*; [Tanaka 1962](https://doi.org/10.2969/jmsj/01440397), *On the pseudo-conformal geometry of hypersurfaces of the space of n complex variables*


### Real-Analyticity and Codimension of the CR Levi-Degenerate Locus

`PaperLib.Geometry.CRHypersurface.DegenerateLocus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CRHypersurface/DegenerateLocus.lean) · 11 public theorems · 0 definitions · 348 lines

Global structure of the CR Levi-degenerate locus `PaperLib.crLeviDegenerateLocus M` on a smooth real-analytic CR hypersurface $M \subseteq (\mathrm{Fin}\, n \to \mathbb{C}) \times \mathbb{C}$:

1. Equipping `↥M` with its canonical `C^ω` manifold structure `hM.chartedSpace` modeled on `EuclideanSpace ℝ (Fin (2 * n + 1))`, the subspace Levi-degenerate locus `{y : ↥M | y.1 ∈ crLeviDegenerateLocus M}` is a global manifold real-analytic set (`TauCeti.IsRealAnalyticCRHypersurface.isMRealAnalyticSet_crLeviDegenerateLocus`), closed in `↥M` (`TauCeti.IsRealAnalyticCRHypersurface.isClosed_preimage_crLeviDegenerateLocus`), with open nondegenerate complement in `↥M` (`TauCeti.IsRealAnalyticCRHypersurface.isOpen_preimage_diff_crLeviDegenerateLocus`), and `crLeviDegenerateLocus M` is locally closed in $(\mathrm{Fin}\, n \to \mathbb{C}) \times \mathbb{C}$ (`TauCeti.IsRealAnalyticCRHypersurface.isLocallyClosed_crLeviDegenerateLocus`).
2. If $M$ is connected and admits at least one CR Levi-nondegenerate point $p_0$, then `crLeviDegenerateLocus M ⊂ M` (`TauCeti.crLeviDegenerateLocus_ssubset`), its preimage in `↥M` has empty interior (`TauCeti.IsRealAnalyticCRHypersurface.interior_preimage_crLeviDegenerateLocus_eq_empty`), its complement in $M$ is dense in $M$ (`TauCeti.IsRealAnalyticCRHypersurface.dense_preimage_compl_crLeviDegenerateLocus`, `TauCeti.IsRealAnalyticCRHypersurface.subset_closure_diff_crLeviDegenerateLocus`), and its Lebesgue covering dimension satisfies `HasCoveringDimLT ↥(crLeviDegenerateLocus M) (2 * n + 1)` and $\dim(\Sigma_{\mathrm{Levi}}(M)) \le 2n$ (`TauCeti.IsRealAnalyticCRHypersurface.hasCoveringDimLT_crLeviDegenerateLocus`, `TauCeti.IsRealAnalyticCRHypersurface.coveringDim_crLeviDegenerateLocus_le`, `TauCeti.IsRealAnalyticCRHypersurface.crLeviDegenerateLocus_structure`).

**Main declarations**

- `TauCeti.IsRealAnalyticCRHypersurface.isMRealAnalyticSet_crLeviDegenerateLocus`, `TauCeti.IsRealAnalyticCRHypersurface.isClosed_preimage_crLeviDegenerateLocus`, `TauCeti.IsRealAnalyticCRHypersurface.isOpen_preimage_diff_crLeviDegenerateLocus`, `TauCeti.IsRealAnalyticCRHypersurface.isLocallyClosed_crLeviDegenerateLocus`.
- `TauCeti.crLeviDegenerateLocus_ssubset`, `TauCeti.IsRealAnalyticCRHypersurface.interior_preimage_crLeviDegenerateLocus_eq_empty`, `TauCeti.IsRealAnalyticCRHypersurface.dense_preimage_compl_crLeviDegenerateLocus`, `TauCeti.IsRealAnalyticCRHypersurface.subset_closure_diff_crLeviDegenerateLocus`, `TauCeti.IsRealAnalyticCRHypersurface.hasCoveringDimLT_crLeviDegenerateLocus`, `TauCeti.IsRealAnalyticCRHypersurface.coveringDim_crLeviDegenerateLocus_le`, `TauCeti.IsRealAnalyticCRHypersurface.crLeviDegenerateLocus_structure`.

**Literature-linked results**

- *theorem, exact match* — Real-analyticity, closedness, empty interior, and covering-dimension upper bound &lt;= 2n for the CR Levi-degenerate locus. (5 declarations; Baouendi, Ebenfelt & Rothschild 1999; Fefferman, Kohn & Machedon 1990; Jacobowitz 1990)

**Sources**: [Baouendi, Ebenfelt & Rothschild 1999](https://doi.org/10.1515/9781400883967), *Real Submanifolds in Complex Space and Their Mappings*; [Jacobowitz 1990](https://doi.org/10.1090/surv/032), *An Introduction to CR Structures*; [Fefferman, Kohn & Machedon 1990](https://doi.org/10.1016/0001-8708(90)90036-m), *Hölder estimates on CR manifolds with a diagonalizable Levi form*


### Directional Derivatives, Coordinate Partials, and Recentered Graphing Functions

`PaperLib.Geometry.CRHypersurface.DirectionalDerivative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CRHypersurface/DirectionalDerivative.lean) · 84 public theorems · 14 definitions · 625 lines

Calculus infrastructure for complexified graphing functions in CR geometry:

1. Directional derivatives (`TauCeti.dirDeriv`) and iterated directional derivatives (`TauCeti.iteratedDirDeriv`) on normed spaces over a nontrivially normed field.
2. Recentered graphing functions $\Theta_{[p]}(x) = \Theta(x + p) - \Theta(p)$ (`TauCeti.recenterGraphingFun`) and translation invariance of positive-order directional derivatives.
3. Mixed coordinate partial derivatives $\Theta_{z^j \underline{z}^k \underline{w}^l}$ on $\mathbb{C} \times \mathbb{C} \times \mathbb{C}$ (`TauCeti.partialDerivC3`) and coordinate partial derivatives $\partial_{z_k}, \partial_{\underline{t}_\mu}$ on $(\mathrm{Fin}\, n \to \mathbb{C}) \times (\mathrm{Fin}\, (n + 1) \to \mathbb{C})$ (`TauCeti.partialDerivZCn1`, `TauCeti.partialDerivTBarCn1`).

**Main declarations**

- `TauCeti.dirDeriv`, `TauCeti.iteratedDirDeriv`, `TauCeti.recenterGraphingFun`, `TauCeti.iteratedDirDeriv_recenterGraphingFun`.
- `TauCeti.dirZ`, `TauCeti.dirZBar`, `TauCeti.dirWBar`, `TauCeti.partialDerivC3`, `TauCeti.partialDerivC3_recenterGraphingFun`.
- `TauCeti.dirZCn1`, `TauCeti.dirTBarCn1`, `TauCeti.partialDerivZCn1`, `TauCeti.partialDerivTBarCn1`, `TauCeti.partialDerivZCn1_partialDerivTBarCn1_comm`, `TauCeti.differentiableAt_fst_apply_cn1`, `TauCeti.differentiableAt_snd_apply_cn1`.

**Literature-linked results**

- *theorem, exact match* — Directional and iterated partial derivatives with respect to complexified Segre variables (z, t_bar) and recentering translations. (6 declarations; Baouendi, Ebenfelt & Rothschild 1999; Merker 2010)
- *theorem, exact match* — Analyticity, commutativity, and recentering covariance of complexified Segre partial derivatives. (4 declarations; Baouendi, Ebenfelt & Rothschild 1999; Merker 2010)

**Sources**: [Baouendi, Ebenfelt & Rothschild 1999](https://doi.org/10.1515/9781400883967), *Real Submanifolds in Complex Space and Their Mappings*; [Hörmander 1973](https://doi.org/10.1016/s0924-6509(08)x7016-3), *An Introduction to Complex Analysis in Several Variables*; [Krantz 2001](https://doi.org/10.1090/chel/340), *Function Theory of Several Complex Variables*; [Merker 2010](https://doi.org/10.1080/17476931003728370), *Nonrigid spherical real analytic hypersurfaces in C^2*


### Complexified Graphing Charts and the Intrinsic Reality Identity

`PaperLib.Geometry.CRHypersurface.GraphingChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CRHypersurface/GraphingChart.lean) · 43 public theorems · 15 definitions · 965 lines

Layer 3 complexification infrastructure for graphed CR hypersurfaces in $\mathbb{C}^2$ and $(\mathrm{Fin}\, n \to \mathbb{C}) \times \mathbb{C}$:

1. Scalar graphing equations (`TauCeti.graphedHypersurface`, `TauCeti.conjPtC2`) and the scalar intrinsic reality identity (`TauCeti.conjGraphingFunC2`, `TauCeti.IsRealGraphingFunC2At`).
2. Bundled $(z, \underline{t})$ graphing equations (`TauCeti.conjTBar`, `TauCeti.graphedHypersurfaceTBar`) and the bundled intrinsic reality identity (`TauCeti.conjGraphingFunCn1`, `TauCeti.IsRealGraphingFunCn1At`).
3. Existence of complexified holomorphic graphing charts at every point of a smooth real-analytic CR hypersurface (`TauCeti.IsRealAnalyticCRHypersurface.exists_complexifiedGraphingChart`).

**Main declarations**

- `TauCeti.graphedHypersurface`, `TauCeti.conjPtC2`, `TauCeti.conjGraphingFunC2`, `TauCeti.IsRealGraphingFunC2At`, `TauCeti.isRealGraphingFunC2At_heisenbergSphereGraphingFunC2`.
- `TauCeti.conjTBar`, `TauCeti.graphedHypersurfaceTBar`, `TauCeti.conjGraphingFunCn1`, `TauCeti.IsRealGraphingFunCn1At`, `TauCeti.isRealGraphingFunCn1At_heisenbergGraphingFunTBar`.
- `TauCeti.IsRealAnalyticCRHypersurface.exists_complexifiedGraphingChart`.

**Literature-linked results**

- *theorem, exact match* — Complexified graphed CR hypersurfaces in C^2 and C^{n+1} and the reality identity Theta(z, z_bar, Theta_bar(z_bar, z, w)) = w. (6 declarations; Baouendi, Ebenfelt & Rothschild 1999; Chern & Moser 1974; Merker 2010)
- *theorem, exact match* — Existence of local complexified graphing charts around every point of a real-analytic CR hypersurface and Heisenberg model identities. (4 declarations; Baouendi, Ebenfelt & Rothschild 1999; Merker 2010)

**Sources**: [Baouendi, Ebenfelt & Rothschild 1999](https://doi.org/10.1515/9781400883967), *Real Submanifolds in Complex Space and Their Mappings*; [Jacobowitz 1990](https://doi.org/10.1090/surv/032), *An Introduction to CR Structures*; [Chern & Moser 1974](https://doi.org/10.1007/bf02392146), *Real hypersurfaces in complex manifolds*; [Merker 2010](https://doi.org/10.1080/17476931003728370), *Nonrigid spherical real analytic hypersurfaces in C^2*


### Model Heisenberg Pseudospheres and Local Pseudosphericity

`PaperLib.Geometry.CRHypersurface.Heisenberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CRHypersurface/Heisenberg.lean) · 67 public theorems · 15 definitions · 893 lines

Layer 3 theory of the model Heisenberg $(k, n-k)$-pseudospheres $\mathbb{H}_{n, k} \subseteq \mathbb{C}^n \times \mathbb{C}$ and the model Heisenberg sphere $\mathbb{S}_{\mathrm{H}}^3 \subseteq \mathbb{C}^2$, their complexified graphing functions, the signature-flip involution, local $(k, n-k)$-pseudosphericity and sphericity, and geometric regularity of $\mathbb{H}_{n, k}$ (smooth CR hypersurface structure, connectedness, Heisenberg left translations, everywhere CR Levi nondegeneracy, and automatic CR Levi nondegeneracy of every pseudospherical point).

**Main declarations**

- `TauCeti.heisenbergSign`, `TauCeti.heisenbergBilinearForm`, `TauCeti.heisenbergGraphingFun`, `TauCeti.heisenbergGraphingFunTBar`, `TauCeti.heisenbergPseudosphere`, `TauCeti.heisenbergSphereGraphingFunC2`, `TauCeti.heisenbergSphereC2`.
- `TauCeti.heisenbergSignatureFlipEquiv`, `TauCeti.IsPseudoSphericalAt`, `TauCeti.IsSomePseudoSphericalAt`, `TauCeti.isSomePseudoSphericalAt_iff_exists_le`, `TauCeti.IsSphericalAt`, `TauCeti.isSomePseudoSphericalAt_one_iff_isSphericalAt`.
- `TauCeti.isRealAnalyticCRHypersurface_heisenbergPseudosphere`, `TauCeti.isConnected_heisenbergPseudosphere`, `TauCeti.heisenbergTranslationBiholomorphism`, `TauCeti.isCRLeviNondegenerateAt_heisenbergPseudosphere`, `TauCeti.crLeviDegenerateLocus_heisenbergPseudosphere`, `TauCeti.IsPseudoSphericalAt.isCRLeviNondegenerateAt`, `TauCeti.IsSomePseudoSphericalAt.isCRLeviNondegenerateAt`.

**Literature-linked results**

- *theorem, exact match* — Model Heisenberg pseudospheres H_{n,l}, Heisenberg translations, and local sphericity/pseudosphericity predicates. (8 declarations; Chern & Moser 1974; Tanaka 1962; Baouendi, Ebenfelt & Rothschild 1999; Jacobowitz 1990)
- *theorem, exact match* — Connectedness and everywhere Levi nondegeneracy of Heisenberg pseudospheres and locally pseudospherical hypersurfaces. (4 declarations; Chern & Moser 1974; Baouendi, Ebenfelt & Rothschild 1999)

**Sources**: [Baouendi, Ebenfelt & Rothschild 1999](https://doi.org/10.1515/9781400883967), *Real Submanifolds in Complex Space and Their Mappings*; [Jacobowitz 1990](https://doi.org/10.1090/surv/032), *An Introduction to CR Structures*; [Rudin 1980](https://doi.org/10.1007/978-1-4613-8098-6), *Function Theory in the Unit Ball of C^n*; [Chern & Moser 1974](https://doi.org/10.1007/bf02392146), *Real hypersurfaces in complex manifolds*; [Tanaka 1962](https://doi.org/10.2969/jmsj/01440397), *On the pseudo-conformal geometry of hypersurfaces of the space of n complex variables*


### Intrinsic CR Levi Nondegeneracy, Hadamard Division, and Local Biholomorphisms

`PaperLib.Geometry.CRHypersurface.LeviForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CRHypersurface/LeviForm.lean) · 22 public theorems · 13 definitions · 742 lines

Intrinsic theory of real-analytic Hadamard division on regular level sets, Cauchy–Riemann (CR) Levi nondegeneracy, and local biholomorphisms on complex normed spaces, proved unconditionally under standard Lean axioms:

- Real-analytic Hadamard division on regular level sets in finite-dimensional real normed spaces (`PaperLib.exists_analyticAt_mul_eq_of_zero_on_levelSet`).
- Intrinsic CR Levi nondegeneracy `PaperLib.IsCRLeviNondegenerateAt`, the CR Levi degenerate locus `PaperLib.crLeviDegenerateLocus`, open-neighborhood invariance, and defining-function independence `PaperLib.isCRLeviNondegenerateAt_iff_of_definingFun` (together with its coordinate tangent-space specialization `PaperLib.isCRLeviNondegenerateAt_iff_crHypersurfaceTangent_of_definingFun`).
- Local biholomorphisms `PaperLib.LocalBiholomorphismAt` and `PaperLib.IsLocallyBiholomorphicAt`, groupoid functoriality (`refl`, `symm`, `trans`, `mapContinuousLinearEquiv`), complex-affine coordinate changes `PaperLib.localBiholomorphismAtAffine`, and biholomorphic invariance of CR Levi nondegeneracy `PaperLib.LocalBiholomorphismAt.isCRLeviNondegenerateAt_iff`.

**Main definitions**

- `PaperLib.IsCRLeviNondegenerateAt`, `PaperLib.crLeviDegenerateLocus`.
- `PaperLib.LocalBiholomorphismAt`, `PaperLib.IsLocallyBiholomorphicAt`, `PaperLib.localBiholomorphismAtAffine`.

**Main results**

- `PaperLib.exists_analyticAt_mul_eq_of_zero_on_levelSet`.
- `PaperLib.isCRLeviNondegenerateAt_iff_of_definingFun`, `PaperLib.isCRLeviNondegenerateAt_iff_crHypersurfaceTangent_of_definingFun`.
- `PaperLib.LocalBiholomorphismAt.isCRLeviNondegenerateAt_iff`, `PaperLib.IsLocallyBiholomorphicAt.isCRLeviNondegenerateAt_iff`, `PaperLib.isCRLeviNondegenerateAt_affine_image_iff`.

**Literature-linked results**

- *theorem, exact match* — Intrinsic CR Levi nondegeneracy, Levi-degenerate locus, and groupoid of germs of local biholomorphisms. (5 declarations; Baouendi, Ebenfelt & Rothschild 1999; Jacobowitz 1990; Webster 1978)
- *theorem, exact match* — Hadamard division along a real-analytic defining function, defining-function independence, and invariance of CR Levi nondegeneracy under local biholomorphisms. (4 declarations; Baouendi, Ebenfelt & Rothschild 1999; Jacobowitz 1990)

**Sources**: [Baouendi, Ebenfelt & Rothschild 1999](https://doi.org/10.1515/9781400883967), *Real Submanifolds in Complex Space and Their Mappings*; [Jacobowitz 1990](https://doi.org/10.1090/surv/032), *An Introduction to CR Structures*; [Krantz 2001](https://doi.org/10.1090/chel/340), *Function Theory of Several Complex Variables*; [Webster 1978](https://doi.org/10.4310/jdg/1214434345), *Pseudo-Hermitian structures on a real hypersurface*


### Segre Cofactor Derivations, Hachtroudi's Operator, and Segre Curvatures

`PaperLib.Geometry.CRHypersurface.SegreCurvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CRHypersurface/SegreCurvature.lean) · 84 public theorems · 14 definitions · 1,070 lines

Differential-algebraic curvature infrastructure for complexified graphing functions of Cauchy--Riemann (CR) hypersurfaces in $\mathbb{C}^2$ and $(\mathrm{Fin}\, n \to \mathbb{C}) \times \mathbb{C}$:

1. Scalar Segre cofactor derivation (`PaperLib.Geometry.CRHypersurface.segreDerivC2`) and scalar Segre sphericity (`PaperLib.Geometry.CRHypersurface.IsSegreSphericalAt`), with analyticity, recentering invariance, vanishing when $\Theta_{zz} = 0$, Heisenberg sphere sphericity, and unconditional agreement with `TauCeti.IsSphericalAt` on `TauCeti.heisenbergSphereC2`.
2. Bundled Segre--Levi adjugate cofactors (`PaperLib.Geometry.CRHypersurface.leviCofactor`) and Segre cofactor derivations (`PaperLib.Geometry.CRHypersurface.segreCofactorDerivCn1`), Cramer's rule row-expansion identities, analyticity, recentering invariance, and $n = 1$ compatibility with `PaperLib.Geometry.CRHypersurface.segreDerivC2`.
3. Complex Kronecker delta (`PaperLib.Geometry.CRHypersurface.kroneckerDelta`), trace contractions (`PaperLib.Geometry.CRHypersurface.hachtroudiSingleTrace`, `PaperLib.Geometry.CRHypersurface.hachtroudiDoubleTrace`), Hachtroudi's $4$-tensor trace-elimination operator (`PaperLib.Geometry.CRHypersurface.hachtroudiOperator`), `PaperLib.Geometry.CRHypersurface.IsBiSymmetricTensor`, and `PaperLib.Geometry.CRHypersurface.projectiveTraceTensor`, with $\mathbb{C}$-linearity, symmetry preservation, trace annihilation, trace-freeness, idempotence, vanishing for $n = 1$, and nontriviality for $n \ge 2$.
4. Bundled Segre--Hachtroudi curvature $4$-tensor (`PaperLib.Geometry.CRHypersurface.segreHachtroudiCurvature`) and Segre--Hachtroudi flatness (`PaperLib.Geometry.CRHypersurface.IsSegreHachtroudiFlatAt`), with recentering invariance, Heisenberg pseudosphere flatness, and unconditional agreement with `TauCeti.IsSomePseudoSphericalAt` on `TauCeti.heisenbergPseudosphere`.

**Main declarations**

- `PaperLib.Geometry.CRHypersurface.segreDerivC2`, `PaperLib.Geometry.CRHypersurface.IsSegreSphericalAt`, `PaperLib.Geometry.CRHypersurface.isSphericalAt_heisenbergSphereC2_iff_isSegreSphericalAt`.
- `PaperLib.Geometry.CRHypersurface.leviCofactor`, `PaperLib.Geometry.CRHypersurface.segreCofactorDerivCn1`, `PaperLib.Geometry.CRHypersurface.sum_leviMatrixCn1_mul_leviCofactor`, `PaperLib.Geometry.CRHypersurface.sum_leviCofactor_mul_leviMatrixCn1`.
- `PaperLib.Geometry.CRHypersurface.kroneckerDelta`, `PaperLib.Geometry.CRHypersurface.hachtroudiOperator`, `PaperLib.Geometry.CRHypersurface.IsBiSymmetricTensor`, `PaperLib.Geometry.CRHypersurface.projectiveTraceTensor`, `PaperLib.Geometry.CRHypersurface.hachtroudiOperator_projectiveTraceTensor`, `PaperLib.Geometry.CRHypersurface.sum_hachtroudiOperator_left_eq_zero`, `PaperLib.Geometry.CRHypersurface.hachtroudiOperator_idempotent`, `PaperLib.Geometry.CRHypersurface.hachtroudiOperator_one_eq_zero`, `PaperLib.Geometry.CRHypersurface.exists_hachtroudiOperator_ne_zero`.
- `PaperLib.Geometry.CRHypersurface.segreHachtroudiCurvature`, `PaperLib.Geometry.CRHypersurface.IsSegreHachtroudiFlatAt`, `PaperLib.Geometry.CRHypersurface.segreHachtroudiCurvature_heisenbergGraphingFunTBar`, `PaperLib.Geometry.CRHypersurface.isSegreHachtroudiFlatAt_heisenbergGraphingFunTBar`.

**Literature-linked results**

- *theorem, exact match* — Vanishing of the Segre-Hachtroudi curvature tensor on all Heisenberg pseudosphere models. (4 declarations; Chern & Moser 1974; Merker 2010)

**Sources**: [Baouendi, Ebenfelt & Rothschild 1999](https://doi.org/10.1515/9781400883967), *Real Submanifolds in Complex Space and Their Mappings*; [Jacobowitz 1990](https://doi.org/10.1090/surv/032), *An Introduction to CR Structures*; [Čap & Slovák 2009](https://doi.org/10.1090/surv/154), *Parabolic Geometries I*; [Cartan 1932](https://openalex.org/W2995330166), *Sur la géométrie pseudo-conforme des hypersurfaces de l'espace de deux variables complexes*; [Tanaka 1962](https://doi.org/10.2969/jmsj/01440397), *On the pseudo-conformal geometry of hypersurfaces of the space of n complex variables*; [Chern & Moser 1974](https://doi.org/10.1007/bf02392146), *Real hypersurfaces in complex manifolds*; [Merker 2010](https://doi.org/10.1080/17476931003728370), *Nonrigid spherical real analytic hypersurfaces in C^2*


### Smoothness of Real Graphed Hypersurfaces and Segre--Levi Nondegeneracy Equivalence

`PaperLib.Geometry.CRHypersurface.SegreLevi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CRHypersurface/SegreLevi.lean) · 4 public theorems · 10 definitions · 985 lines

Layer 3 bridge between the intrinsic CR geometry of a real graphed hypersurface $\Gamma_{n, \Theta}(U_0) \subseteq (\mathrm{Fin}\, n \to \mathbb{C}) \times \mathbb{C}$ (under the intrinsic reality identity `TauCeti.IsRealGraphingFunCn1At`) and the holomorphic differential algebra of its $(n + 1) \times (n + 1)$ Segre--Levi matrix:

1. Unit-modulus identity $|\partial_{\underline{t}_{n+1}} \Theta(\kappa_n(p))| = 1$ (`TauCeti.norm_partialDerivTBarCn1_last_eq_one`) and local smooth real-analytic CR hypersurface regularity (`TauCeti.exists_isRealAnalyticCRHypersurface_graphedHypersurfaceTBar_nhd`).
2. Equivalence between intrinsic CR Levi nondegeneracy `PaperLib.IsCRLeviNondegenerateAt` at $p \in \Gamma_{n, \Theta}(U_0)$ and Segre--Levi nondegeneracy `TauCeti.IsLeviNondegenerateCn1At` at $\kappa_n(p)$ (`TauCeti.isCRLeviNondegenerateAt_graphedHypersurfaceTBar_iff_isLeviNondegenerateCn1At`), together with its scalar $n = 1$ specialization on $\mathbb{C}^2$ (`TauCeti.isCRLeviNondegenerateAt_graphedHypersurface_iff_isLeviNondegenerateC2At`).

**Main declarations**

- `TauCeti.norm_partialDerivTBarCn1_last_eq_one`, `TauCeti.exists_isRealAnalyticCRHypersurface_graphedHypersurfaceTBar_nhd`.
- `TauCeti.isCRLeviNondegenerateAt_graphedHypersurfaceTBar_iff_isLeviNondegenerateCn1At`, `TauCeti.isCRLeviNondegenerateAt_graphedHypersurface_iff_isLeviNondegenerateC2At`.

**Literature-linked results**

- *theorem, exact match* — Local real-analytic CR manifold structure of graphed hypersurfaces and equivalence of intrinsic and Segre-Levi nondegeneracy in C^2 and C^{n+1}. (3 declarations; Baouendi, Ebenfelt & Rothschild 1999; Merker 2010; Chern & Moser 1974)

**Sources**: [Baouendi, Ebenfelt & Rothschild 1999](https://doi.org/10.1515/9781400883967), *Real Submanifolds in Complex Space and Their Mappings*; [Jacobowitz 1990](https://doi.org/10.1090/surv/032), *An Introduction to CR Structures*; [Merker 2010](https://doi.org/10.1080/17476931003728370), *Nonrigid spherical real analytic hypersurfaces in C^2*; [Chern & Moser 1974](https://doi.org/10.1007/bf02392146), *Real hypersurfaces in complex manifolds*


### Segre--Levi Matrices, Determinants, and Scalar-Bundled Equivalence

`PaperLib.Geometry.CRHypersurface.SegreMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CRHypersurface/SegreMatrix.lean) · 61 public theorems · 8 definitions · 689 lines

Segre--Levi matrix and determinant theory for complexified graphing functions of real-analytic Cauchy--Riemann (CR) hypersurfaces in $\mathbb{C}^2$ and $(\mathrm{Fin}\, n \to \mathbb{C}) \times \mathbb{C}$:

1. Scalar Segre map (`TauCeti.segreMapC2`), $2 \times 2$ Segre--Levi matrix (`TauCeti.leviMatrixC2`), Segre--Levi determinant (`TauCeti.leviDetC2`), and Segre--Levi nondegeneracy (`TauCeti.IsLeviNondegenerateC2At`), with analyticity, recentering invariance, and Heisenberg sphere evaluation ($-2i$).
2. Bundled $(n + 1) \times (n + 1)$ Segre--Levi matrix (`TauCeti.leviMatrixCn1`), Segre--Levi determinant (`TauCeti.leviDetCn1`), and Segre--Levi nondegeneracy (`TauCeti.IsLeviNondegenerateCn1At`), with analyticity, recentering invariance, and Heisenberg pseudosphere evaluation ($(-1)^n \prod_j (2i \epsilon_{k, j})$).
3. Canonical $\mathbb{C}$-linear equivalence `TauCeti.equivFinOneGraphArg` identifying bundled $n = 1$ complexified graphing coordinates with scalar $\mathbb{C} \times \mathbb{C} \times \mathbb{C}$ coordinates, transporting `conjTBar 1`, `graphedHypersurfaceTBar 1`, `IsRealGraphingFunCn1At 1`, `leviMatrixCn1 1`, `leviDetCn1 1`, and `IsLeviNondegenerateCn1At 1` to their scalar counterparts.

**Main declarations**

- `TauCeti.segreMapC2`, `TauCeti.leviMatrixC2`, `TauCeti.leviDetC2`, `TauCeti.IsLeviNondegenerateC2At`, `TauCeti.leviDetC2_heisenbergSphereGraphingFunC2`.
- `TauCeti.leviMatrixCn1`, `TauCeti.leviDetCn1`, `TauCeti.IsLeviNondegenerateCn1At`, `TauCeti.leviDetCn1_heisenbergGraphingFunTBar`.
- `TauCeti.equivFinOneGraphArg`, `TauCeti.leviMatrixCn1_one_comp_equivFinOneGraphArg`, `TauCeti.leviDetCn1_one_comp_equivFinOneGraphArg`, `TauCeti.isRealGraphingFunCn1At_one_comp_equivFinOneGraphArg_iff`.

**Literature-linked results**

- *theorem, exact match* — Segre map and (n+1) x (n+1) bordered Segre-Levi matrices and determinants in C^2 and C^{n+1}. (7 declarations; Baouendi, Ebenfelt & Rothschild 1999; Merker 2010)
- *theorem, exact match* — Compatibility identifying the n = 1 case of the general Segre-Levi determinant with the scalar C^2 formula. (4 declarations; Baouendi, Ebenfelt & Rothschild 1999; Merker 2010)

**Sources**: [Baouendi, Ebenfelt & Rothschild 1999](https://doi.org/10.1515/9781400883967), *Real Submanifolds in Complex Space and Their Mappings*; [Jacobowitz 1990](https://doi.org/10.1090/surv/032), *An Introduction to CR Structures*; [Merker 2010](https://doi.org/10.1080/17476931003728370), *Nonrigid spherical real analytic hypersurfaces in C^2*


### Hypothesis-Sharpness Counterexamples for Local CR Curvature Criteria

`PaperLib.Geometry.CRHypersurface.Sharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CRHypersurface/Sharpness.lean) · 61 public theorems · 7 definitions · 997 lines

Unconditional counterexamples (under standard Lean axioms) establishing that none of the three hypotheses in the Cartan--Tresse--Chern--Moser--Merker local sphericity criterion in $\mathbb{C}^2$ or the Cartan--Hachtroudi--Tanaka--Chern--Moser--Merker local pseudosphericity criterion in $\mathbb{C}^{n+1}$ can be omitted:

1. **Necessity of openness of the graphing domain** (`sharpness_isOpen_c2`, `sharpness_isOpen_cn1`): over the non-open singleton $U = \{0\}$ (or $U_0 = \{0\}$), the model Heisenberg graphing function is analytic, intrinsically real, Segre--Levi nondegenerate, and Segre spherical / Segre--Hachtroudi flat at $0$, yet its graph $\{0\}$ is not locally biholomorphic at $0$ to $\mathbb{S}_{\mathrm{H}}^3$ or $\mathbb{H}_{n, l}$.
2. **Necessity of Segre--Levi nondegeneracy** (`flatGraphingFunC2`, `flatGraphingFunCn1`, `sharpness_isLeviNondegenerate_c2`, `sharpness_isLeviNondegenerate_cn1`): the flat hyperplane graphing function $\Theta_{\mathrm{flat}}(z, \underline{z}, \underline{w}) = \underline{w}$ (and $\Theta_{n, \mathrm{flat}}(z, \underline{t}) = \underline{t}_{n+1}$ for $n \ge 1$) is entire and intrinsically real over the open domain `Set.univ` with vanishing $\Theta_{zz}$ and Segre--Hachtroudi curvature tensor everywhere, yet has vanishing Segre--Levi determinant (hence fails `IsSegreSphericalAt` / `IsSegreHachtroudiFlatAt`) and Levi-flat graph $\{\mathrm{Im}\, w = 0\}$, hence is neither CR Levi nondegenerate nor (pseudo-)spherical at $0$.
3. **Necessity of the intrinsic reality condition** (`nonRealGraphingFunC2`, `nonRealGraphingFunCn1`, `sharpness_isRealGraphingFun_c2`, `sharpness_isRealGraphingFun_cn1`): the non-real graphing function $\Theta_{\mathrm{nr}}(z, \underline{z}, \underline{w}) = i \underline{w} + 2 i z \underline{z}$ (and $\Theta_{n, \mathrm{nr}}(z, \underline{t}) = i \underline{t}_{n+1} + 2 i \sum_j z_j \underline{t}_j$ for $n \ge 1$) is entire, Segre--Levi nondegenerate ($\Delta_{(1)} = 2$, $\Delta_n = i (-2i)^n$), and Segre spherical / Segre--Hachtroudi flat everywhere, yet fails intrinsic reality at $0$ and has global graph equal to the real line $\{(0, t(1 + i)) \mid t \in \mathbb{R}\}$ of Lebesgue covering dimension $1 < 2n + 1$, hence is neither spherical nor pseudospherical at $0$.

**Main declarations**

- `TauCeti.sharpness_isOpen_c2`, `TauCeti.sharpness_isOpen_cn1`.
- `TauCeti.flatGraphingFunC2`, `TauCeti.flatGraphingFunCn1`, `TauCeti.not_isCRLeviNondegenerateAt_graphedHypersurfaceTBar_flatGraphingFunCn1`, `TauCeti.sharpness_isLeviNondegenerate_c2`, `TauCeti.sharpness_isLeviNondegenerate_cn1`.
- `TauCeti.nonRealGraphingFunC2`, `TauCeti.nonRealGraphingFunCn1`, `TauCeti.leviDetC2_nonRealGraphingFunC2`, `TauCeti.leviDetCn1_nonRealGraphingFunCn1`, `TauCeti.graphedHypersurface_nonRealGraphingFunC2_univ`, `TauCeti.graphedHypersurfaceTBar_nonRealGraphingFunCn1_univ`, `TauCeti.coveringDim_graphedHypersurface_nonRealGraphingFunC2_univ`, `TauCeti.coveringDim_graphedHypersurfaceTBar_nonRealGraphingFunCn1_univ`, `TauCeti.sharpness_isRealGraphingFun_c2`, `TauCeti.sharpness_isRealGraphingFun_cn1`.

**Literature-linked results**

- *theorem, exact match* — Levi-flat hyperplane and non-real graphing function counterexamples in C^2 and C^{n+1}. (4 declarations; Baouendi, Ebenfelt & Rothschild 1999; Merker 2010)
- *theorem, exact match* — Sharpness witnesses showing failure of local sphericity/pseudosphericity when openness or the reality identity is dropped. (4 declarations; Baouendi, Ebenfelt & Rothschild 1999; Merker 2010)

**Sources**: [Baouendi, Ebenfelt & Rothschild 1999](https://doi.org/10.1515/9781400883967), *Real Submanifolds in Complex Space and Their Mappings*; [Jacobowitz 1990](https://doi.org/10.1090/surv/032), *An Introduction to CR Structures*; [Merker 2010](https://doi.org/10.1080/17476931003728370), *Nonrigid spherical real analytic hypersurfaces in C^2*


