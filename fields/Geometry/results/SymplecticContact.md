# Symplectic Contact

Area `PaperLib.Geometry.SymplecticContact` of DeepMind's PaperLib: 10 modules, 304 public theorems, 81 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ContactReebLegendrian` | 17 | Contact Darboux Coordinates, Reeb Straightening, and Gray Stability |
| `GirouxOpenBook` | 37 | Open Book Decompositions and Giroux Compatibility |
| `GirouxThreeDim` | 20 | The Hopf Open Book, Empty-Binding Obstructions, and Giroux Existence in Dimension Three |
| `HoferRigidity` | 21 | Hofer Oscillation Pseudometric and Eliashberg–Gromov $C^0$-Symplectic Rigidity |
| `LagrangianCoisotropic` | 22 | Coisotropic Reduction and the Lagrangian Reduction Correspondence |
| `LiouvilleWeinstein` | 61 | Liouville Cobordisms, Weinstein Morse Index Bounds, and Lefschetz Connections |
| `MaslovClass` | 25 | Lagrangian Grassmannian and the Manifold Maslov Homomorphism |
| `MomentMapsReduction` | 16 | Moment Maps and Marsden–Weinstein–Meyer Symplectic Reduction |
| `SymplecticDarbouxHam` | 54 | Symplectic Moser Stability, Hamiltonian Subgroups, and Banyaga Flux Descent |
| `TorusConvexityDelzant` | 31 | Torus Moment Maps, Convexity Base Cases, and Delzant Polytopes |

### Contact Darboux Coordinates, Reeb Straightening, and Gray Stability

`PaperLib.Geometry.SymplecticContact.ContactReebLegendrian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SymplecticContact/ContactReebLegendrian.lean) · 17 public theorems · 1 definitions · 1,372 lines

This module develops strict and conformal manifold Contact Darboux coordinate charts with simultaneous Reeb vector field straightening, two-endpoint global Gray stability diffeotopies on compact manifolds, and strict-contactomorphism invariance of contact action, Reeb integral curves, and periodic Reeb orbits under standard Lean axioms:

1. **Strict and conformal manifold Contact Darboux charts and Reeb straightening**: around any interior point (and every point of a boundaryless manifold) of a smooth $(2n + 1)$-dimensional contact manifold $(Y, \alpha)$, existence of centered smooth partial diffeomorphisms into $\mathbb{R}^n \times \mathbb{R}^n \times \mathbb{R}$ pulling the standard contact form $dz - \langle p, dq \rangle$ back strictly to $\alpha$, straightening the Reeb vector field $R_\alpha$ to $(0, 0, 1)$, and identifying the contact hyperplane distribution $\ker \alpha$ with the standard contact distribution.
2. **Global Gray stability diffeotopies and two-endpoint stability**: packaging Gray's stability flow on a compact boundaryless Hausdorff finite-dimensional smooth manifold $Y$ into a smooth `Diffeotopy I ∞ Y`, together with smooth-transition reparametrization for families on $[0, 1]$ and straight-line convex-combination stability fixing points where $\ker \alpha_1 = \ker \alpha_0$.
3. **Strict contactomorphism invariance of Reeb dynamics**: preservation of path integrals $\int_a^b \gamma^* \alpha$, global Reeb integral curves, $T$-periodic Reeb orbits, and the prescribed-period Reeb orbit existence predicate along strict contactomorphisms.

**Main declarations**

- `PaperLib.Geometry.SymplecticContact.IsContactForm` Darboux charts: `exists_strictDarbouxChart_of_isInteriorPoint`, `exists_strictDarbouxChart`, `exists_conformalDarbouxChart_of_isInteriorPoint`, `exists_conformalDarbouxChart`.
- `Contact.grayDiffeotopy`, `Contact.preservesCoorientation_grayDiffeotopy_timeSlice`, `Contact.preservesCoorientation_grayDiffeotopy_final`, `Contact.grayDiffeotopy_timeSlice_eq_self`, `Contact.exists_diffeotopy_preservesCoorientation_of_family`, `Contact.exists_diffeotopy_preservesCoorientation_of_segment`.
- `Diffeomorph.IsStrictContactomorphism.pathIntegral_comp`, `Diffeomorph.IsStrictContactomorphism.isMIntegralCurve_reebVectorField_comp`, `Diffeomorph.IsStrictContactomorphism.isMIntegralCurve_reebVectorField_comp_iff`, `Diffeomorph.IsStrictContactomorphism.isMIntegralCurve_and_periodic_comp_iff`, `Diffeomorph.IsStrictContactomorphism.exists_periodic_reebIntegralCurve_iff`.

**Sources**: [Blair 2010](https://doi.org/10.1007/978-0-8176-4959-3), *Riemannian Geometry of Contact and Symplectic Manifolds*; [McDuff & Salamon 2017](https://doi.org/10.1093/oso/9780198794899.001.0001), *Introduction to Symplectic Topology*; [Gray 1959](https://doi.org/10.2307/1970192), *Some Global Properties of Contact Structures*; [Eliashberg 1992](https://doi.org/10.5802/aif.1288), *Contact 3-manifolds twenty years since J. Martinet's work*


### Open Book Decompositions and Giroux Compatibility

`PaperLib.Geometry.SymplecticContact.GirouxOpenBook` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SymplecticContact/GirouxOpenBook.lean) · 37 public theorems · 7 definitions · 854 lines

This module develops manifold-level open book decompositions and Giroux compatibility for contact forms on smooth odd-dimensional manifolds, proving page symplecticity, Reeb transversality, diffeomorphism/strict-contactomorphism/positive-rescaling invariance, and the restricted-contact Liouville boundary bridge to `PaperLib.ContactOpenBook.AbstractContactOpenBook` under standard Lean axioms (see `PaperLib.Geometry.SymplecticContact.GirouxThreeDim` for the Hopf open book on $S^3$, the closed-torus exact-page obstruction, and Giroux's three-dimensional open book existence theorem):

1. **Open book decompositions and Giroux compatibility (`Contact.IsOpenBookCollar`, `Contact.IsOpenBookDecomposition`, `Contact.IsGirouxCompatible`)**: codimension-two smooth binding embeddings $i_B \colon B \hookrightarrow Y$ with radial tubular collar $\psi \colon B \times D^2_r \to Y$, smooth submersion $\pi \colon Y \setminus i_B(B) \to S^1$, positive contact restriction $i_B^* \alpha$, angular Reeb positivity $d\theta(d\pi(R_\alpha)) > 0$ away from the binding, and normal-disk $d\alpha$-positivity ensuring page-boundary orientation compatibility across multi-component bindings.
2. **Page symplecticity, Reeb transversality, invariance, and Liouville bridge**: under standard Lean axioms, $\ker d\pi_y$ is $d\alpha_y$-symplectic with $T_y Y = \ker d\pi_y \oplus \mathbb{R} \cdot R_\alpha(y)$ away from $i_B(B)$; diffeomorphisms, strict contactomorphisms, and positive constant rescalings preserve these structures; and `PaperLib.ContactOpenBook.AbstractContactOpenBook` induces regular restricted-contact page boundaries.

**Main declarations**

- `Contact.IsOpenBookCollar`, `Contact.IsOpenBookDecomposition`, `Contact.pageTangentSpace`, `Contact.IsGirouxCompatible`.
- `Contact.isCompl_pageTangentSpace_span_reebVectorField`, `Contact.nondegenerate_restrict_mextDeriv_pageTangentSpace`, `Contact.pageSymplecticFormAtOfPos`, `Contact.IsGirouxCompatible.isCompl_pageTangentSpace_span_reebVectorField`, `Contact.IsGirouxCompatible.nondegenerate_restrict_pageTangentSpace`, `Contact.IsGirouxCompatible.pageSymplecticFormAt`.
- `Contact.IsOpenBookDecomposition.diffeomorph`, `Contact.isOpenBookDecomposition_diffeomorph_iff`, `Contact.IsGirouxCompatible.strictContactomorphism`, `Contact.isGirouxCompatible_strictContactomorphism_iff`, `Contact.IsGirouxCompatible.smul`, `Contact.abstractContactOpenBook_restrictedContactBoundary`.

**Sources**: [Blair 2010](https://doi.org/10.1007/978-0-8176-4959-3), *Riemannian Geometry of Contact and Symplectic Manifolds*; [Cieliebak & Eliashberg 2012](https://doi.org/10.1090/coll/059), *From Stein to Weinstein and Back*; [Thurston & Winkelnkemper 1975](https://doi.org/10.1090/s0002-9939-1975-0375366-7), *On the Existence of Contact Forms*; [Eliashberg 1992](https://doi.org/10.5802/aif.1288), *Contact 3-manifolds twenty years since J. Martinet's work*; [Gray 1959](https://doi.org/10.2307/1970192), *Some Global Properties of Contact Structures*


### The Hopf Open Book, Empty-Binding Obstructions, and Giroux Existence in Dimension Three

`PaperLib.Geometry.SymplecticContact.GirouxThreeDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SymplecticContact/GirouxThreeDim.lean) · 20 public theorems · 7 definitions · 1,271 lines

Flags: 2 formalization caveats

Specializes open book decompositions and Giroux compatibility (`PaperLib.Geometry.SymplecticContact.GirouxOpenBook`) to three-dimensional contact manifolds and proves Giroux's three-dimensional open book existence theorem unconditionally under standard Lean axioms:

1. **The Hopf open book on `(S³, α_std)` (`Contact.hopfStdForm`, `Contact.hopfBinding`, `Contact.hopfPageProj`, `Contact.hopfCollar`)**: explicit construction of the Hopf open book on `sphere (0 : EuclideanSpace ℂ (Fin 2)) 1` and unconditional verification of `Contact.isOpenBookDecomposition_hopf` and `Contact.isGirouxCompatible_hopf` under standard Lean axioms.
2. **Closed-torus exact-page obstructions (`Contact.not_isSymplectic_mextDeriv_addCircleProd`, `Contact.not_isSymplectic_mextDeriv_torus`, `Contact.not_isSymplectic_mextDeriv_circleProd`, `Contact.not_pageSymplectic_closed_fiber_prod`, `Contact.not_reeb_transverse_closed_fiber_torus`)**: exact two-forms on closed two-dimensional manifolds cannot be symplectic, obstructing empty-binding Giroux-compatible open books over the two-torus.
3. **Giroux three-dimensional open book existence (`Contact.giroux_exists_compatible_openBook_three_dim`)**: every closed connected cooriented contact three-manifold admits a conformally rescaled contact form `g • α` supported by a Giroux-compatible open book, yielding codimension-two contact bindings (`Contact.exists_contactSubmanifold_codim_two_of_three_dim`) and symplectic page foliations (`Contact.exists_conformal_openBook_symplectic_pages_three_dim`).

**Main declarations**

- `Contact.hopfStdForm`, `Contact.hopfBinding`, `Contact.hopfPageProj`, `Contact.hopfCollar`, `Contact.isSmoothEmbedding_hopfBinding`, `Contact.isContactForm_mpullback_hopfBinding`, `Contact.isOpenBookCollar_hopfCollar`, `Contact.isOpenBookDecomposition_hopf`, `Contact.isGirouxCompatible_hopf`.
- `Contact.not_isSymplectic_mextDeriv_addCircleProd`, `Contact.not_isSymplectic_mextDeriv_torus`, `Contact.not_isSymplectic_mextDeriv_circleProd`, `Contact.not_pageSymplectic_closed_fiber_prod`, `Contact.not_reeb_transverse_closed_fiber_torus`.
- `Contact.giroux_exists_compatible_openBook_three_dim`, `Contact.exists_contactSubmanifold_codim_two_of_three_dim`, `Contact.exists_conformal_openBook_symplectic_pages_three_dim`.

**Sources**: [McDuff & Salamon 2017](https://doi.org/10.1093/oso/9780198794899.001.0001), *Introduction to Symplectic Topology*; [Cannas da Silva 2008](https://doi.org/10.1007/978-3-540-45330-7), *Lectures on Symplectic Geometry*; [Blair 2010](https://doi.org/10.1007/978-0-8176-4959-3), *Riemannian Geometry of Contact and Symplectic Manifolds*; [Thurston & Winkelnkemper 1975](https://doi.org/10.1090/s0002-9939-1975-0375366-7), *On the Existence of Contact Forms*; [Eliashberg 1992](https://doi.org/10.5802/aif.1288), *Contact 3-manifolds twenty years since J. Martinet's work*; [Gray 1959](https://doi.org/10.2307/1970192), *Some Global Properties of Contact Structures*


### Hofer Oscillation Pseudometric and Eliashberg–Gromov $C^0$-Symplectic Rigidity

`PaperLib.Geometry.SymplecticContact.HoferRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SymplecticContact/HoferRigidity.lean) · 21 public theorems · 8 definitions · 1,476 lines

This module develops the Hofer oscillation pseudonorm and bi-invariant pseudometric on compactly supported Hamiltonian diffeomorphisms together with the $C^0$-symplectomorphism closure and the Eliashberg–Gromov $C^0$-symplectic rigidity theorem under standard Lean axioms:

1. **Hofer oscillation pseudonorm and bi-invariant pseudometric**: the generating oscillation set `TauCeti.SmoothTwoForm.GeneratingOscillationSet`, the Hofer pseudonorm `TauCeti.SmoothTwoForm.hoferNorm` and Hofer distance `TauCeti.SmoothTwoForm.hoferDist` on $\mathrm{Ham}_c(M, \sigma)$, nonnegativity, identity vanishing, inversion symmetry, triangle inequality, $\mathrm{Symp}(M, \sigma)$-conjugation invariance, left and right multiplication invariance on $\mathrm{Ham}_c(M, \sigma)$, and a concrete non-identity displacement witness in $\mathrm{Ham}_c(\mathbb{R}^2, \omega_{\mathrm{std}})$.
2. **$C^0$-symplectomorphism subgroup**: the topological closure `TauCeti.SmoothTwoForm.cZeroSymplecticSubgroup` of the image of $\mathrm{Symp}(M, \sigma)$ inside $\mathrm{Homeo}(M)$ equipped with the symmetric compact-open topology `Homeomorph.cZeroTopology M`.
3. **Eliashberg–Gromov $C^0$-symplectic rigidity**: every smooth self-diffeomorphism of a boundaryless finite-dimensional symplectic manifold $(M, \sigma)$ belonging to the $C^0$-closure $\overline{\mathrm{Symp}}(M, \sigma)$ preserves $\sigma$, proved via Euclidean stabilization by $(\mathbb{R}^2, \omega_{\mathrm{std}})$, Darboux blow-up preserving Gromov width on bounded open sets, Witt extension on isotropic planes, and uniform Lagrangian scaling.

**Main declarations**

- `TauCeti.SmoothTwoForm.GeneratingOscillationSet`, `TauCeti.SmoothTwoForm.hoferNorm`, `TauCeti.SmoothTwoForm.hoferDist`, `TauCeti.SmoothTwoForm.hoferNorm_diffCongr`, `TauCeti.SmoothTwoForm.hoferDist_triangle`, `TauCeti.SmoothTwoForm.hoferDist_mul_left`, `TauCeti.SmoothTwoForm.hoferDist_mul_right`, `Symplectic.exists_nontrivial_compactlySupportedHamiltonianSubgroup_plane`.
- `TauCeti.SmoothTwoForm.cZeroSymplecticSubgroup`, `TauCeti.SmoothTwoForm.map_diffeomorphStabilizer_le_cZeroSymplecticSubgroup`.
- `TauCeti.SmoothTwoForm.mem_diffeomorphStabilizer_of_mem_cZeroSymplecticSubgroup`, `TauCeti.SmoothTwoForm.mem_cZeroSymplecticSubgroup_toHomeomorphHom_iff`.

**Sources**: [Gromov 1986](https://doi.org/10.1007/978-3-662-02267-2), *Partial Differential Relations*; [Hofer & Zehnder 1994](https://doi.org/10.1007/978-3-0348-8540-9), *Symplectic Invariants and Hamiltonian Dynamics*; [McDuff & Salamon 2017](https://doi.org/10.1093/oso/9780198794899.001.0001), *Introduction to Symplectic Topology*; [Hofer 1990](https://doi.org/10.1017/s0308210500024549), *On the topological properties of symplectic maps*; [Lalonde & McDuff 1995](https://doi.org/10.2307/2118524), *The Geometry of Symplectic Energy*; [Gromov 1985](https://doi.org/10.1007/bf01388806), *Pseudo holomorphic curves in symplectic manifolds*


### Coisotropic Reduction and the Lagrangian Reduction Correspondence

`PaperLib.Geometry.SymplecticContact.LagrangianCoisotropic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SymplecticContact/LagrangianCoisotropic.lean) · 22 public theorems · 4 definitions · 1,066 lines

Global symplectic reduction for coisotropic immersions and embeddings, isotropic/Lagrangian/exact Lagrangian submanifold characterizations, and explicit $\mathbb{R}^4 \to \mathbb{R}^2$ coisotropic hyperplane reduction witnesses under standard Lean axioms.

**Main declarations**

- `Symplectic.isIsotropicEmbedding_iff_mpullback_eq_zero`, `Symplectic.isLagrangianEmbedding_iff_mpullback_eq_zero_and_finrank`: pullback and dimension characterizations of smooth isotropic and Lagrangian embeddings.
- `Symplectic.IsExactLagrangianEmbedding`, `Symplectic.isExactLagrangianEmbedding_iff`, `Symplectic.isExactLagrangianEmbedding_iff_of_finrank`: smooth exact Lagrangian embeddings with a chosen primitive $h \in C^\infty(N)$ satisfying $f^* \theta = dh$.
- `Symplectic.coisotropicCorrespondence`: the correspondence map $c \mapsto (\iota(c), p(c))$.
- `Symplectic.isBasic_of_isClosed_of_isPreconnected_fiber`: closed vertical-annihilating two-forms on the boundaryless source of a smooth submersion with preconnected fibers are basic.
- `TauCeti.SmoothTwoForm.IsSymplectic.existsUnique_coisotropic_reduction`, `TauCeti.SmoothTwoForm.IsSymplectic.existsUnique_coisotropic_reduction_of_isPreconnected_fiber`: unique symplectic reduction $\sigma_{\mathrm{red}}$ and $\dim M + \dim M_{\mathrm{red}} = 2 \dim C$.
- `TauCeti.SmoothTwoForm.IsSymplectic.isLagrangianMap_coisotropicCorrespondence`, `TauCeti.SmoothTwoForm.IsSymplectic.isLagrangianImmersion_coisotropicCorrespondence`, `TauCeti.SmoothTwoForm.IsSymplectic.isLagrangianEmbedding_coisotropicCorrespondence`: $(\iota, p)$ is a Lagrangian immersion / embedding for $(-\sigma) \oplus \sigma_{\mathrm{red}}$ and $\sigma \ominus \sigma_{\mathrm{red}}$.
- `Symplectic.realAxisR2`, `Symplectic.isExactLagrangianEmbedding_realAxisR2`, `Symplectic.coisotropicHyperplaneR4`, `Symplectic.isCoisotropicEmbedding_coisotropicHyperplaneR4`, `Symplectic.not_isLagrangianEmbedding_coisotropicHyperplaneR4`, `Symplectic.coisotropicReduction_coisotropicHyperplaneR4`: concrete exact-Lagrangian and non-Lagrangian coisotropic hyperplane reduction witnesses in $\mathbb{R}^4 \to \mathbb{R}^2$.

**Sources**: [Cannas da Silva 2008](https://doi.org/10.1007/978-3-540-45330-7), *Lectures on Symplectic Geometry*; [McDuff & Salamon 2017](https://doi.org/10.1093/oso/9780198794899.001.0001), *Introduction to Symplectic Topology*; [Weinstein 1971](https://doi.org/10.1016/0001-8708(71)90020-x), *Symplectic Manifolds and Their Lagrangian Submanifolds*; [Weinstein 1988](https://doi.org/10.2969/jmsj/04040705), *Coisotropic calculus and Poisson groupoids*; [Marsden & Weinstein 1974](https://doi.org/10.1016/0034-4877(74)90021-4), *Reduction of symplectic manifolds with symmetry*


### Liouville Cobordisms, Weinstein Morse Index Bounds, and Lefschetz Connections

`PaperLib.Geometry.SymplecticContact.LiouvilleWeinstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SymplecticContact/LiouvilleWeinstein.lean) · 61 public theorems · 18 definitions · 1,469 lines

This module develops exact Liouville cobordisms, Weinstein domains and cobordisms together with Weinstein's middle-dimensional Morse index bound, and symplectic horizontal connections on symplectic Lefschetz fibrations under standard Lean axioms:

1. **Liouville cobordisms and symplectization collars**: `Symplectic.IsLiouvilleCobordism` models compact exact cobordisms $(W, \sigma, \alpha)$ between disjoint closed boundary components $\partial_- W, \partial_+ W$, proving the two-way equivalence with `TauCeti.IsLiouvilleDomain` at $\partial_- W = \emptyset$ and instantiating symplectization collars $[a, b] \times Y$.
2. **Weinstein's isotropic stable subspace theorem and Morse index bound**: for a linear Liouville operator $A$ satisfying $\omega_0(Au, v) + \omega_0(u, Av) = \omega_0(u, v)$, `A.stableSubspace` is $\omega_0$-isotropic of dimension at most $\frac{1}{2}\dim V$; combined with Lyapunov inertia this yields $\mathrm{ind}_p(\varphi) = \dim W^s(A_p) \le n$ on $2n$-dimensional Weinstein cobordisms and domains, instantiated on the $2n$-dimensional Weinstein $k$-handle ($0 \le k \le n$) and compact unit ball.
3. **Symplectic Lefschetz fibrations**: `Symplectic.IsSymplecticLefschetzFibrationOn` equips regular points of $p \colon M \to \mathbb{C}$ with the symplectic horizontal complement $(\ker dp_x)^{\sigma_x}$ and lift $\mathbb{C} \simeq_{\mathbb{R}} (\ker dp_x)^{\sigma_x}$, instantiated on `TauCeti.productFibration` on $\mathbb{C}^n$ (and $\mathbb{C}^2$).

**Main declarations**

- `Symplectic.IsLiouvilleCobordism`, `Symplectic.IsLiouvilleCobordism.isLiouvilleDomain`, `Symplectic.isLiouvilleCobordism_empty_iff`, `Symplectic.isLiouvilleCobordism_symplectization_Icc`.
- `Symplectic.symplecticForm_exp_smul_eq`, `Symplectic.isIsotropic_stableSubspace_of_liouville`, `Symplectic.IsGradientLikeLiouville`, `Symplectic.IsWeinsteinCobordism`, `Symplectic.IsWeinsteinDomain`, `Symplectic.IsWeinsteinCobordism.manifoldMorseIndex_le_half_dim`, `Symplectic.IsWeinsteinDomain.manifoldMorseIndex_le_half_dim`.
- `Symplectic.weinsteinHandleField`, `Symplectic.weinsteinHandleLyapunov`, `Symplectic.weinsteinHandleCore`, `Symplectic.weinsteinHandleCocore`, `Symplectic.morseIndex_weinsteinHandleLyapunov_zero`, `Symplectic.isWeinsteinDomain_weinsteinUnitBall`.
- `Symplectic.verticalSubspace`, `Symplectic.horizontalSubspace`, `Symplectic.IsSymplecticLefschetzFibrationOn`, `Symplectic.IsSymplecticLefschetzFibrationOn.horizontalLiftEquiv`, `Symplectic.isSymplecticLefschetzFibrationOn_productFibration`, `Symplectic.horizontalLiftEquiv_productFibration_eq`.

**Sources**: [Cieliebak & Eliashberg 2012](https://doi.org/10.1090/coll/059), *From Stein to Weinstein and Back*; [McDuff & Salamon 2017](https://doi.org/10.1093/oso/9780198794899.001.0001), *Introduction to Symplectic Topology*; [Weinstein 1991](https://doi.org/10.14492/hokmj/1381413841), *Contact surgery and symplectic handlebodies*; [Donaldson 1999](https://doi.org/10.4310/jdg/1214425535), *Lefschetz pencils on symplectic manifolds*; [Viterbo 1999](https://doi.org/10.1007/s000390050106), *Functors and Computations in Floer Homology with Applications, I*


### Lagrangian Grassmannian and the Manifold Maslov Homomorphism

`PaperLib.Geometry.SymplecticContact.MaslovClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SymplecticContact/MaslovClass.lean) · 25 public theorems · 7 definitions · 844 lines

The Lagrangian Grassmannian $\Lambda(E)$ of a finite-dimensional complex inner product space $E$ with symplectic form $\sigma = \mathrm{Im}\langle \cdot, \cdot \rangle$, the squared-determinant Gauss–Maslov phase map $x \mapsto \det^2_{\mathbb{C}}(\mathrm{im}\, df_x) \in \mathbb{S}^1$ for smooth Lagrangian immersions $f \colon L \to E$, and the induced Maslov homomorphism $\mu_f \colon \pi_1(L, x) \to \mathbb{Z}$, together with its homotopy invariance, additivity, special-Lagrangian and exact-graph vanishing, and the $\mu_{\mathbb{S}^1} = 2$ circle witness, proved under standard Lean axioms.

**Main declarations**

- `TauCeti.SymplecticForm.IsLagrangian.isMaximalTotallyReal_ofComplexInner`: every Lagrangian subspace of $(E, \mathrm{Im}\langle \cdot, \cdot \rangle)$ satisfies $E = \Lambda \oplus i\Lambda$.
- `Symplectic.ComplexLagrangianGrassmannian`, `Symplectic.lagrangianMaslovPhaseCircle`: the Lagrangian Grassmannian $\Lambda(E)$ and its $\mathbb{S}^1$-valued squared-determinant phase.
- `Symplectic.lagrangianGaussPhaseMap`, `Symplectic.lagrangianMaslovIndex`, `Symplectic.lagrangianMaslovHom`: the continuous Gauss–Maslov map, loop index, and group homomorphism $\pi_1(L, x) \to \mathbb{Z}$.
- `Symplectic.lagrangianMaslovIndex_eq_of_homotopy`, `Symplectic.lagrangianMaslovIndex_trans`, `Symplectic.lagrangianMaslovIndex_eq_zero_of_const_phase`, `Symplectic.gradientLagrangianGraph`, `Symplectic.isLagrangianEmbedding_gradientLagrangianGraph`, `Symplectic.lagrangianMaslovIndex_gradientLagrangianGraph_eq_zero`, `Symplectic.unitCircleComplex`, `Symplectic.isLagrangianEmbedding_unitCircleComplex`, `Symplectic.lagrangianMaslovIndex_unitCircleComplex_expLoop`.

**Sources**: [McDuff & Salamon 2017](https://doi.org/10.1093/oso/9780198794899.001.0001), *Introduction to Symplectic Topology*; [Lion & Vergne 1980](https://doi.org/10.1007/978-1-4684-9154-8), *The Weil representation, Maslov index and Theta series*; [Arnold 1967](https://doi.org/10.1007/bf01075861), *Characteristic class entering in quantization conditions*; [Robbin & Salamon 1993](https://doi.org/10.1016/0040-9383(93)90052-w), *The Maslov index for paths*; [Cappell, Lee & Miller 1994](https://doi.org/10.1002/cpa.3160470202), *On the Maslov Index*


### Moment Maps and Marsden–Weinstein–Meyer Symplectic Reduction

`PaperLib.Geometry.SymplecticContact.MomentMapsReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SymplecticContact/MomentMapsReduction.lean) · 16 public theorems · 2 definitions · 764 lines

Symplectic reduction, dimension counts, and Hamiltonian/Poisson descent for infinitesimal Lie algebra moment maps and equivariant Lie group moment maps, together with a concrete non-degenerate cotangent momentum-shift reduction witness $\mathbb{R}^4 \to \mathbb{R}^2$, proved unconditionally under standard Lean axioms.

**Main declarations**

- `TauCeti.SmoothTwoForm.IsMomentMap.range_mfderiv_le_ker_differential_of_comp_eq_const`, `TauCeti.SmoothTwoForm.IsMomentMap.isCoisotropicMap_of_range_mfderiv_eq_ker_differential`, `TauCeti.SmoothTwoForm.IsMomentMap.ker_bilinFormAt_mpullback_eq_ker_mfderiv`.
- `TauCeti.SmoothTwoForm.IsMomentMap`: `existsUnique_marsdenWeinstein_reduction`, `existsUnique_marsdenWeinstein_reduction_of_level`, `existsUnique_marsdenWeinstein_reduction_of_isPreconnected_fiber`, `finrank_marsdenWeinstein_reduction`, `marsdenWeinstein_hamiltonian_descent`, `marsdenWeinstein_poissonBracket_descent`.
- `TauCeti.SmoothTwoForm.IsEquivariantMomentMap`: `mem_preimage_smul_of_coadjointFixed`, `orbitTangent_le_ker_differential_of_coadjointFixed`, `existsUnique_marsdenWeinstein_reduction_of_isPreconnected_fiber`.
- `Symplectic.cotangentShiftGenerator`, `Symplectic.cotangentShiftLevelIncl`, `Symplectic.marsdenWeinstein_cotangentShift_witness`.

**Sources**: [Ortega & Ratiu 2004](https://doi.org/10.1007/978-1-4757-3811-7), *Momentum Maps and Hamiltonian Reduction*; [Abraham & Marsden 2008](https://doi.org/10.1090/chel/364), *Foundations of Mechanics*; [Cannas da Silva 2008](https://doi.org/10.1007/978-3-540-45330-7), *Lectures on Symplectic Geometry*; [Marsden & Weinstein 1974](https://doi.org/10.1016/0034-4877(74)90021-4), *Reduction of symplectic manifolds with symmetry*; [Sjamaar & Lerman 1991](https://doi.org/10.2307/2944350), *Stratified Symplectic Spaces and Reduction*


### Symplectic Moser Stability, Hamiltonian Subgroups, and Banyaga Flux Descent

`PaperLib.Geometry.SymplecticContact.SymplecticDarbouxHam` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SymplecticContact/SymplecticDarbouxHam.lean) · 54 public theorems · 12 definitions · 1,495 lines

This module develops global symplectic stability, the group and normality structure of Hamiltonian diffeomorphisms, and the flux group and descended flux homomorphism under standard Lean axioms:

1. **Global Moser stability and two-dimensional area preservation**: Moser vector fields solving $\iota_{X_t} \sigma_t = -\beta_t$, completeness and flow diffeomorphisms pulling $\sigma_t$ back to $\sigma_s$ on compact manifolds, straight-line stability, and $\mathrm{vol}_{\sigma, 1} = \sigma$.
2. **Hamiltonian diffeomorphism subgroups and normality**: $\mathrm{Ham}(M, \sigma), \mathrm{Ham}_c(M, \sigma) \le \mathrm{Symp}(M, \sigma)$, equality $\mathrm{Ham}_c = \mathrm{Ham}$ on compact manifolds, and normality in $\mathrm{Symp}(M, \sigma)$.
3. **Hamiltonian flux vanishing, the flux group $\Gamma_\sigma$, and descended flux**: exactness of Hamiltonian flux one-forms, $\mathrm{Symp}_{\mathrm{iso}}(M, \sigma)$, $\Gamma_\sigma \le H^1_{\mathrm{dR}}(M)$, $\widetilde{\mathrm{Flux}}_\sigma$ vanishing on $\mathrm{Ham}(M, \sigma)$, and non-Hamiltonian cylinder momentum shifts.

**Main declarations**

- `TauCeti.SmoothTwoForm.volumeForm_one`, `Symplectic.moserVectorField`, `Symplectic.moserDiffeomorph`, `Symplectic.mpullback_moserDiffeomorph`, `Symplectic.exists_diffeotopy_mpullback_eq_of_sub_eq_mextDerivₗ`.
- `TauCeti.SmoothTwoForm.hamiltonianSubgroup`, `TauCeti.SmoothTwoForm.compactlySupportedHamiltonianSubgroup`, `TauCeti.SmoothTwoForm.instNormalComapHamiltonianSubgroup`, `TauCeti.SmoothTwoForm.instNormalComapCompactlySupportedHamiltonianSubgroup`.
- `TauCeti.Diffeotopy.IsSymplectic`, `TauCeti.SmoothTwoForm.symplecticIsotopySubgroup`, `TauCeti.SmoothTwoForm.fluxGroup`, `TauCeti.SmoothTwoForm.descendedFluxHom`, `TauCeti.SmoothTwoForm.hamiltonianDiffeotopy`, `TauCeti.SmoothTwoForm.flux_hamiltonianDiffeotopy`, `Symplectic.cylinderMomentumShift_notMem_hamiltonianSubgroup`.

**Sources**: [McDuff & Salamon 2017](https://doi.org/10.1093/oso/9780198794899.001.0001), *Introduction to Symplectic Topology*; [Hofer & Zehnder 1994](https://doi.org/10.1007/978-3-0348-8540-9), *Symplectic Invariants and Hamiltonian Dynamics*; [Moser 1965](https://doi.org/10.1090/s0002-9947-1965-0182927-5), *On the Volume Elements on a Manifold*; [Banyaga 1978](https://doi.org/10.1007/bf02566074), *Sur la structure du groupe des difféomorphismes qui préservent une forme symplectique*


### Torus Moment Maps, Convexity Base Cases, and Delzant Polytopes

`PaperLib.Geometry.SymplecticContact.TorusConvexityDelzant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SymplecticContact/TorusConvexityDelzant.lean) · 31 public theorems · 15 definitions · 1,160 lines

Smooth Hamiltonian torus actions $(S^1)^k$, automatic global torus invariance on boundaryless manifolds, standard-Lean-axiom convexity base cases ($k = 0$ and $k = 1$ on $S^2$), the Delzant symplectic quotient moment-polytope bridge and standard simplex specialization, and the noncompact harmonic-oscillator sharpness counterexample on $(\mathbb{R}^2, dq \wedge dp)$.

**Main declarations**

- `Symplectic.coordCircleIncl`, `Symplectic.coordCircleAction`, `Symplectic.mem_fixedPoints_torus_iff_forall_coordCircle`, `Symplectic.IsTorusMomentMap`, `Symplectic.IsTorusMomentMap.of_coord_isCircleMomentMap`.
- `Symplectic.atiyah_guillemin_sternberg_convexity_zero`, `Symplectic.SymplecticSphere2`, `Symplectic.symplecticSphere2Form`, `Symplectic.symplecticSphere2MomentMap`, `Symplectic.atiyah_guillemin_sternberg_convexity_symplecticSphere2`.
- `Symplectic.finite_extremePoints_facetPolyhedron`, `Symplectic.facetPolyhedron_eq_convexHull_extremePoints`, `Symplectic.delzantQuotient_momentPolytope_bridge`, `Symplectic.isDelzant_momentPolytope_bridge`, `Symplectic.isIntegralLattice_intCast_compLeft`, `Symplectic.delzantQuotient_simplex_momentPolytope`.
- `Symplectic.HarmonicOscillatorPlane`, `Symplectic.harmonicOscillatorForm`, `Symplectic.harmonicOscillatorCircleMomentMap`, `Symplectic.harmonicOscillatorTorusMomentMap`, `Symplectic.harmonicOscillator_noncompact_sharpness`.

**Sources**: [Cannas da Silva 2008](https://doi.org/10.1007/978-3-540-45330-7), *Lectures on Symplectic Geometry*; [McDuff & Salamon 2017](https://doi.org/10.1093/oso/9780198794899.001.0001), *Introduction to Symplectic Topology*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Atiyah 1982](https://doi.org/10.1112/blms/14.1.1), *Convexity and Commuting Hamiltonians*; [Guillemin & Sternberg 1982](https://doi.org/10.1007/bf01398933), *Convexity properties of the moment mapping*; [Delzant 1988](https://doi.org/10.24033/bsmf.2100), *Hamiltoniens périodiques et images convexes de l'application moment*


