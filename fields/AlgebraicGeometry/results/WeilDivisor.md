# Weil Divisor

Area `PaperLib.AlgebraicGeometry.WeilDivisor` of DeepMind's PaperLib: 10 modules, 344 public theorems, 100 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FinitePushforward` | 36 | Finite Norm Pushforward and the Finite Flat Push-Pull Formula for Weil Divisors |
| `PolynomialHomotopy` | 34 | Gauss–Nagata Polynomial Homotopy Invariance for Weil Divisor Class Groups |
| `ProjectiveSpace/Basic` | 28 | Weil Divisor Class Group and Picard Group of Projective Space |
| `ProjectiveSpace/Hypersurface` | 11 | Hypersurface Divisor Classes and Cyclic Torsion Class Groups on Projective Space |
| `QuadricCone` | 48 | The Normal Affine Quadric Cone and Its Non-Cartier Ruling Divisor |
| `RamifiedPullback` | 43 | Ramified Pullback and Residue-Weighted Pushforward of Weil Divisors |
| `ReflexivePower` | 50 | Reflexive Powers of $\mathcal{O}_X$-Modules and Invertibility Index |
| `ReflexiveSheaf` | 18 | Reflexive $\mathcal{O}_X$-Modules, Bidual Hulls, and Reflexive Tensor Products |
| `RegularPicard` | 44 | Regular Schemes, Smooth-Locus Picard Comparison, and the Klein–Nagata Criterion |
| `SheafHom` | 32 | Homomorphism Classification and Unconditional Sheaf Linear Equivalence on Normal Schemes |

### Finite Norm Pushforward and the Finite Flat Push-Pull Formula for Weil Divisors

`PaperLib.AlgebraicGeometry.WeilDivisor.FinitePushforward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeilDivisor/FinitePushforward.lean) · 36 public theorems · 8 definitions · 871 lines

Flags: 1 formalization caveat

Along finite surjective morphisms over a field and finite flat morphisms between normal Noetherian integral schemes, residue-weighted Weil divisor pushforward interacts compatibly with function-field norms, Chow pushforward, and ramified pullback:

1. **Finite norm pushforward and Chow compatibility**: for a finite surjective morphism $f : X \to Y$ over $\mathrm{Spec}(\kappa)$ between Noetherian integral schemes locally of finite type over a field $\kappa$, $f$ preserves specialization coheight (mapping $X^{(1)}$ into $Y^{(1)}$) with positive residue degrees $[\kappa(x) : \kappa(f(x))] > 0$, commutes with extension to algebraic cycles, and satisfies Fulton's norm identity $f_*(\mathrm{div}_X(r)) = \mathrm{div}_Y(\mathrm{N}_{K(X)/K(Y)}(r))$ for every $r \in K(X)^\times$. Consequently $f_*$ descends functorially to $\mathrm{Cl}(X) \to \mathrm{Cl}(Y)$ compatibly with $\mathrm{Cl} \cong \mathrm{CH}_{\dim - 1}$ and `ChowGroup.finitePushforward`.
2. **Finite flat push-pull formula**: any finite flat morphism $f : X \to Y$ between integral schemes is automatically dominant and surjective of constant positive flat rank $\deg(f) = [K(X) : f^* K(Y)] > 0$. When $X$ is Noetherian, summing $e_x(f)\,[\kappa(x) : \kappa(y)]$ over $f_{(1)}^{-1}(y)$ recovers $\deg(f)$ for every $y \in Y^{(1)}$, yielding $f_*(f^* D) = \deg(f) \cdot D$ on $\mathrm{Div}(Y)$, $f_*(f^* c) = \deg(f) \cdot c$ on $\mathrm{Cl}(Y)$, $\deg(f)$-torsion of $\ker(f^*)$, and split injectivity of $\mathbb{Q} \otimes_{\mathbb{Z}} f^* : \mathbb{Q} \otimes_{\mathbb{Z}} \mathrm{Cl}(Y) \to \mathbb{Q} \otimes_{\mathbb{Z}} \mathrm{Cl}(X)$.
3. **Concrete ramified `[Nontrivial]` witness**: the squaring morphism $\pi_{\mathrm{sq}} : \mathrm{Spec}\,\mathbb{Q}[X] \to \mathrm{Spec}\,\mathbb{Q}[X]$ ($X \mapsto X^2$) over $\mathrm{Spec}\,\mathbb{Q}$ is finite, flat, and surjective of degree $2$ with ramification index $e_{(X)}(\pi_{\mathrm{sq}}) = 2 > 1$, satisfying $\pi_{\mathrm{sq}}^*([(X)]) = 2\,[(X)]$ and $(\pi_{\mathrm{sq}})_*(\pi_{\mathrm{sq}}^*([(X)])) = 2\,[(X)]$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.coheight_map_eq_one`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.residueDegree_pos_of_isFinite`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.toAlgebraicCycle_pushforward`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.pushforward_principalDivisor`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.finiteClassGroupPushforward`, `SchemeWeilDivisor.classGroupEquivChowGroup_finiteClassGroupPushforward`.
- `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.functionFieldDegree`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.finrank_eq_functionFieldDegree_and_pos`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.instSurjectiveOfIsFiniteOfFlat`, `SchemeWeilDivisor.sum_ramificationIdxAt_mul_residueDegree_eq_functionFieldDegree`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.pushforward_ramifiedPullback`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.finiteClassGroupPushforward_flatClassGroupPullback`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.nsmul_eq_zero_of_mem_ker_flatClassGroupPullback`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.rationalClassGroupPushforwardRetraction`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.splitInjective_lTensor_flatClassGroupPullback`.
- `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.specPolySq`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.originCodimOneSpecPoly`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.ramificationIdxAt_specPolySq_origin`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.ramifiedPullback_specPolySq_origin`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.exists_nontrivial_ramified_push_pull_witness_rat`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*


### Gauss–Nagata Polynomial Homotopy Invariance for Weil Divisor Class Groups

`PaperLib.AlgebraicGeometry.WeilDivisor.PolynomialHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeilDivisor/PolynomialHomotopy.lean) · 34 public theorems · 10 definitions · 1,083 lines

For every Noetherian integrally closed domain $R$, extending height-one prime ideals along $\pi : \mathrm{Spec}(R[X]) \to \mathrm{Spec}(R)$ commutes with principal divisors and induces a canonical group isomorphism $\mathrm{Cl}(\mathrm{Spec}\,R) \simeq_+ \mathrm{Cl}(\mathrm{Spec}\,R[X])$, iterating to $\mathrm{Cl}(\mathrm{Spec}\,R) \simeq_+ \mathrm{Cl}(\mathrm{Spec}\,R[T_1, \dots, T_n])$ and giving $\mathrm{Cl}(\mathbb{A}^n_K) = 0$ over any field $K$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.polynomialCodimOneMap`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.polynomialWeilPullback`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.polynomialWeilClassGroupEquiv`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.mvPolynomialWeilClassGroupEquiv`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.subsingleton_weilClassGroup_spec_mvPolynomial`

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Nagata 1957](https://doi.org/10.2969/jmsj/00910143), *A remark on the unique factorization theorem*


### Weil Divisor Class Group and Picard Group of Projective Space

`PaperLib.AlgebraicGeometry.WeilDivisor.ProjectiveSpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeilDivisor/ProjectiveSpace/Basic.lean) · 28 public theorems · 13 definitions · 667 lines

Over any field $K$ and integer $n \ge 1$, gluing along the standard affine chart $D_+(Z_0) \cong \mathbb{A}^n_K$ of projective $n$-space $\mathbb{P}^n_K$ identifies $H_0 = V_+(Z_0)$ as the unique codimension-one point outside $D_+(Z_0)$ and establishes the canonical degree isomorphisms $\mathbb{Z} \simeq_+ \mathrm{Cl}(\mathbb{P}^n_K)$, $\mathrm{Cl}(\mathbb{P}^n_K) \simeq_+ \mathbb{Z}$, and $\mathrm{Pic}(\mathbb{P}^n_K) \simeq_+ \mathbb{Z}$. This module also provides the standard affine chart dehomogenization helpers and the hypersurface point / open complement constructions $H_F = V_+(F)$ and $D_+(F) = \mathbb{P}^n_K \setminus V_+(F)$.

**Main declarations**

- `AlgebraicGeometry.instNonemptyProjectiveSpaceBasicOpen`, `AlgebraicGeometry.projectiveSpaceChartAwayEquiv`, `AlgebraicGeometry.projectiveSpaceChartFromSpec`, `AlgebraicGeometry.exists_projectiveSpaceChartFromSpec_eq`, `AlgebraicGeometry.mem_asHomogeneousIdeal_projectiveSpaceChartFromSpec`
- `AlgebraicGeometry.projectiveSpaceHypersurfacePoint`, `AlgebraicGeometry.projectiveSpaceChartFromSpec_span_dehomogenize`, `AlgebraicGeometry.asHomogeneousIdeal_projectiveSpaceHypersurfacePoint`, `AlgebraicGeometry.projectiveSpaceHypersurfaceCompl`, `AlgebraicGeometry.nonempty_projectiveSpaceHypersurfaceCompl`, `AlgebraicGeometry.codimensionOnePoint_notMem_hypersurfaceCompl_eq_singleton`
- `AlgebraicGeometry.projectiveSpaceHyperplane`, `AlgebraicGeometry.codimensionOnePoint_notMem_basicOpen_zero_eq_singleton`, `AlgebraicGeometry.projectiveSpaceHyperplaneClass`, `AlgebraicGeometry.zsmul_projectiveSpaceHyperplaneClass_eq_zero_iff`, `AlgebraicGeometry.zsmul_projectiveSpaceHyperplaneClass_surjective`, `AlgebraicGeometry.projectiveSpaceIntToWeilClassGroupHom`, `AlgebraicGeometry.projectiveSpaceIntEquivWeilClassGroup`, `AlgebraicGeometry.projectiveSpaceWeilDegreeEquiv`, `AlgebraicGeometry.instUniqueFactorizationMonoidStalkProjectiveSpace`, `AlgebraicGeometry.projectiveSpacePicardEquivInt`, `AlgebraicGeometry.instNontrivialWeilClassGroupProjectiveSpace`, `AlgebraicGeometry.instNontrivialPicardProjectiveSpace`

**Sources**: [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1: Varieties in Projective Space*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*


### Hypersurface Divisor Classes and Cyclic Torsion Class Groups on Projective Space

`PaperLib.AlgebraicGeometry.WeilDivisor.ProjectiveSpace.Hypersurface` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeilDivisor/ProjectiveSpace/Hypersurface.lean) · 11 public theorems · 3 definitions · 876 lines

For any field $K$, $n \ge 1$, and irreducible homogeneous polynomial $F \in K[Z_0, \dots, Z_n]$ of total degree $d \ge 1$, this module computes the order of vanishing of the rational function $F / Z_0^d$ along every codimension-one point of $\mathbb{P}^n_K$, proving the hypersurface class formula $[H_F] = d \cdot [H_0]$ in $\mathrm{Cl}(\mathbb{P}^n_K)$ and the cyclic torsion isomorphism $\mathrm{Cl}(\mathbb{P}^n_K \setminus V_+(F)) \simeq_+ \mathbb{Z} / d\mathbb{Z}$. Concrete witnesses over $\mathbb{Q}$ exhibit both nontrivial $2$-torsion on the complement of the smooth plane conic $Z_0 Z_1 - Z_2^2 = 0$ and trivial class group on the complement of a hyperplane.

**Main declarations**

- `AlgebraicGeometry.divisorClass_projectiveSpaceHypersurfacePoint`
- `AlgebraicGeometry.zmodEquivOfIntEquiv`, `AlgebraicGeometry.projectiveSpaceHypersurfaceComplClassGroupEquiv`, `AlgebraicGeometry.projectiveSpaceHypersurfaceComplClassGroupEquiv_restrict_hyperplaneClass`
- `AlgebraicGeometry.rationalConicPoly`, `AlgebraicGeometry.isHomogeneous_rationalConicPoly`, `AlgebraicGeometry.irreducible_rationalConicPoly`, `AlgebraicGeometry.instNontrivialWeilClassGroupRationalConicCompl`, `AlgebraicGeometry.instSubsingletonWeilClassGroupHyperplaneComplRat`

**Sources**: [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1: Varieties in Projective Space*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*


### The Normal Affine Quadric Cone and Its Non-Cartier Ruling Divisor

`PaperLib.AlgebraicGeometry.WeilDivisor.QuadricCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeilDivisor/QuadricCone.lean) · 48 public theorems · 23 definitions · 1,109 lines

Over any field `K` (`char(K) ≠ 2`), the affine quadric cone coordinate ring `R_cone(K) = K[X₀, X₁, X₂] / (X₀ X₁ - X₂²)` embeds into `K[U, V]` as the `{±1}`-invariant subring `K[U², V², U V]`, making `X_cone(K) = Spec(R_cone(K))` a two-dimensional normal Noetherian integral scheme. Inverting `x₀` yields an explicit `K`-algebra isomorphism with `(K[T; T⁻¹])[X]` (which is factorial), while the ruling prime `p_rul = (x₀, x₂)` is the unique height-one prime containing `x₀`, satisfies `div(x₀) = 2 [p_rul]`, fails to be locally principal at the vertex `(x₀, x₁, x₂)`, and generates `Cl(X_cone(K)) ≃+ ZMod 2`.

**Main declarations**

- `TauCeti.AlgebraicGeometry.quadricConePoly`, `TauCeti.AlgebraicGeometry.QuadricConeRing`, `TauCeti.AlgebraicGeometry.quadricConeScheme`, `TauCeti.AlgebraicGeometry.rulingPrimeIdeal`, `TauCeti.AlgebraicGeometry.quadricConeAug`, `TauCeti.AlgebraicGeometry.vertexPrimeIdeal`, `TauCeti.AlgebraicGeometry.rulingCodimOnePoint`
- `TauCeti.AlgebraicGeometry.quadricConeToPoly`, `TauCeti.AlgebraicGeometry.quadricConeToBivar`, `TauCeti.AlgebraicGeometry.quadricConeAwayAlgEquivLaurentPoly`, `TauCeti.AlgebraicGeometry.ringKrullDim_quadricConeRing`, `TauCeti.AlgebraicGeometry.height_rulingPrimeIdeal`, `TauCeti.AlgebraicGeometry.principalDivisor_quadricConeX0`
- `TauCeti.AlgebraicGeometry.not_isPrincipal_rulingPrimeIdeal`, `TauCeti.AlgebraicGeometry.not_isLocallyPrincipal_rulingDivisor`, `TauCeti.AlgebraicGeometry.locallyPrincipalSubgroup_quadricCone_lt_top`, `TauCeti.AlgebraicGeometry.quadricConeClassGroupEquivZModTwo`, `TauCeti.AlgebraicGeometry.exists_quadricCone_rat_witness`

**Sources**: [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1: Varieties in Projective Space*


### Ramified Pullback and Residue-Weighted Pushforward of Weil Divisors

`PaperLib.AlgebraicGeometry.WeilDivisor.RamifiedPullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeilDivisor/RamifiedPullback.lean) · 43 public theorems · 5 definitions · 853 lines

Contravariant pullback and covariant pushforward of Weil divisors on schemes operate at the level of codimension-one points:

1. **Codimension-one fiber finiteness and ramified pullback**: on a Noetherian integral scheme $X$, every proper closed subset $Z \subsetneq X$ contains only finitely many codimension-one points; hence for any dominant morphism $f : X \to Y$ of integral schemes with $X$ Noetherian, every codimension-one fiber $f_{(1)}^{-1}(y) = \{x \in X^{(1)} \mid f(x) = y\}$ is finite. Weighting each preimage point $x$ by its local stalk ramification index $e_x(f) = e(\mathcal{O}_{X,x} / \mathcal{O}_{Y,f(x)})$ defines the ramified pullback homomorphism $f^* : \mathrm{Div}(Y) \to \mathrm{Div}(X)$.
2. **Residue-weighted Weil pushforward**: along any morphism $f : X \to Y$ preserving codimension-one points, weighting each prime divisor $[x]$ by its residue-field extension degree $[\kappa(x) : \kappa(f(x))]$ defines the functorial pushforward homomorphism $f_* : \mathrm{Div}(X) \to \mathrm{Div}(Y)$.
3. **Flat pullback compatibility, class-group descent, and Cartier comparison**: any flat morphism $f : X \to Y$ between integral schemes is automatically dominant by going-down; when $X$ and $Y$ are Noetherian and normal, every $x \in X^{(1)}$ maps either to $\eta_Y$ or into $Y^{(1)}$ with flat injective local DVR homomorphism $\mathcal{O}_{Y,f(x)} \to \mathcal{O}_{X,x}$ satisfying $\mathfrak{m}_{f(x)} \mathcal{O}_{X,x} = \mathfrak{m}_x^{e_x(f)}$ and $e_x(f) > 0$. Consequently $f^*(\mathrm{div}_Y(g)) = \mathrm{div}_X(f^* g)$, so $f^*$ descends functorially to $\mathrm{Cl}(Y) \to \mathrm{Cl}(X)$, agrees with open restriction on open immersions, and commutes with Cartier divisor pullback.

**Main declarations**

- `AlgebraicGeometry.instIsDominantOfFlat`: automatic dominance of flat morphisms between integral schemes.
- `AlgebraicGeometry.Scheme.Hom.ramificationIdxAt_eq_toNat_length_fiberMaximalIdeal`, `AlgebraicGeometry.Scheme.Hom.fiberMultiplicity_eq_ramificationIdxAt_of_maximal`, `AlgebraicGeometry.Scheme.Hom.ramificationIdxAt_of_isOpenImmersion`, `AlgebraicGeometry.Scheme.Hom.ramificationIdxAt_id`: fiber-length comparison and open-immersion normalization for `AlgebraicGeometry.Scheme.Hom.ramificationIdxAt`.
- `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.finite_codimensionOnePoint_of_isClosed_of_ne_univ`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.codimOneFiber`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.finite_codimOneFiber`: finiteness of codimension-one points in proper closed subsets and of codimension-one fibers.
- `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.ramifiedPullback`: ramified Weil pullback $\mathrm{Div}(Y) \to \mathrm{Div}(X)$ with `coeff_ramifiedPullback`, `ramifiedPullback_ofPoint`, `ramifiedPullback_mono`, `ramifiedPullback_id`, `ramifiedPullback_comp_of_flat`, and `ramifiedPullback_opens_ι`.
- `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.pushforward`: residue-weighted Weil pushforward $\mathrm{Div}(X) \to \mathrm{Div}(Y)$ with `pushforward_ofPoint`, `coeff_pushforward`, `pushforward_mono`, `pushforward_id`, and `pushforward_comp`.
- `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.apply_eq_genericPoint_or_coheight_eq_one_of_flat`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.ramificationIdxAt_pos_of_coheight_eq_one`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.flat_stalkMap_dvr_and_maximalIdeal_pow`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.ramifiedPullback_principalDivisor`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.flatClassGroupPullback`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.toWeilDivisor_pullback_eq_ramifiedPullback`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Quatrième partie*


### Reflexive Powers of $\mathcal{O}_X$-Modules and Invertibility Index

`PaperLib.AlgebraicGeometry.WeilDivisor.ReflexivePower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeilDivisor/ReflexivePower.lean) · 50 public theorems · 15 definitions · 652 lines

Flags: 1 formalization caveat

For a scheme $X$ and an $\mathcal{O}_X$-module $\mathcal{M}$, the $m$-th reflexive power is the bidual hull $\mathcal{M}^{[m]} := (\mathcal{M}^{\otimes m})^{\vee\vee}$ of the $m$-fold tensor power $\mathcal{M}^{\otimes m}$. This module develops the monoidal power functor, reflexive powers, preservation of invertibility, and the Cartier / Gorenstein invertibility index predicates:

1. **Tensor powers and invertibility preservation** (`tensorPower`, `tensorPowerMap`, `tensorPowerIso`, `tensorPowerOneIso`, `tensorPowerAddIso`, `isInvertible_tensorObj`, `isInvertible_tensorPower`): iterated monoidal tensor powers in `X.Modules` preserve invertibility (`TauCeti.AlgebraicGeometry.SheafOfModules.isInvertible X`).
2. **Reflexive powers** (`reflexivePower`, `reflexivePowerMap`, `reflexivePowerIso`, `reflexivePowerZeroIso`, `reflexivePowerOneIso`, `reflexivePowerOneIsoOfIsReflexive`, `reflexivePowerIsoTensorPowerOfIsLocallyFree`, `isInvertible_reflexivePower_of_isInvertible`): functorial bidual hulls of tensor powers agree with ordinary tensor powers for finite locally free sheaves and preserve invertibility.
3. **Cartier / Gorenstein invertibility index predicates** (`IsInvertiblePower`, `invertiblePowerSet`, `gorensteinIndex`, `pos_gorensteinIndex`, `isInvertiblePower_gorensteinIndex`, `gorensteinIndex_le_of_isInvertiblePower`, `gorensteinIndex_eq_one_iff`): `IsInvertiblePower M m` requires $m > 0$ so that the trivial zeroth power does not collapse `gorensteinIndex M := sInf (invertiblePowerSet M)` to `0`, and the minimum-index lemmas guard `sInf ∅ = 0` with `(invertiblePowerSet M).Nonempty`.
4. **Concrete `[Nontrivial]` witnesses on $\mathrm{Spec}\,\mathbb{Z}$** (`isInvertiblePower_tilde_int_one`, `gorensteinIndex_tilde_int`, `not_isInvertiblePower_tilde_zmod_two`, `exists_nontrivial_isInvertiblePower_and_not_isInvertiblePower`): $\widetilde{\mathbb{Z}}$ has invertible first power and Gorenstein index $1$, whereas the $2$-torsion sheaf $\widetilde{\mathbb{Z}/2\mathbb{Z}}$ has no positive invertible reflexive power.

**Main declarations**

- `AlgebraicGeometry.Scheme.Modules.tensorPower`, `AlgebraicGeometry.Scheme.Modules.tensorPower_zero`, `AlgebraicGeometry.Scheme.Modules.tensorPower_succ`, `AlgebraicGeometry.Scheme.Modules.tensorPowerMap`, `AlgebraicGeometry.Scheme.Modules.tensorPowerIso`, `AlgebraicGeometry.Scheme.Modules.tensorPowerOneIso`, `AlgebraicGeometry.Scheme.Modules.tensorPowerAddIso`, `AlgebraicGeometry.Scheme.Modules.isInvertible_tensorPower`
- `AlgebraicGeometry.Scheme.Modules.reflexivePower`, `AlgebraicGeometry.Scheme.Modules.reflexivePowerMap`, `AlgebraicGeometry.Scheme.Modules.reflexivePowerIso`, `AlgebraicGeometry.Scheme.Modules.reflexivePowerZeroIso`, `AlgebraicGeometry.Scheme.Modules.reflexivePowerOneIso`, `AlgebraicGeometry.Scheme.Modules.reflexivePowerOneIsoOfIsReflexive`, `AlgebraicGeometry.Scheme.Modules.reflexivePowerIsoTensorPowerOfIsLocallyFree`, `AlgebraicGeometry.Scheme.Modules.isInvertible_reflexivePower_of_isInvertible`
- `AlgebraicGeometry.Scheme.Modules.IsInvertiblePower`, `AlgebraicGeometry.Scheme.Modules.isInvertiblePower_iff`, `AlgebraicGeometry.Scheme.Modules.IsInvertiblePower.of_iso`, `AlgebraicGeometry.Scheme.Modules.isInvertiblePower_congr`, `AlgebraicGeometry.Scheme.Modules.IsInvertiblePower.one`, `AlgebraicGeometry.Scheme.Modules.invertiblePowerSet`, `AlgebraicGeometry.Scheme.Modules.gorensteinIndex`, `AlgebraicGeometry.Scheme.Modules.pos_gorensteinIndex`, `AlgebraicGeometry.Scheme.Modules.isInvertiblePower_gorensteinIndex`, `AlgebraicGeometry.Scheme.Modules.gorensteinIndex_le_of_isInvertiblePower`, `AlgebraicGeometry.Scheme.Modules.gorensteinIndex_eq_one_iff`
- `AlgebraicGeometry.Scheme.Modules.isInvertiblePower_tilde_int_one`, `AlgebraicGeometry.Scheme.Modules.gorensteinIndex_tilde_int`, `AlgebraicGeometry.Scheme.Modules.not_isInvertiblePower_tilde_zmod_two`, `AlgebraicGeometry.Scheme.Modules.exists_nontrivial_isInvertiblePower_and_not_isInvertiblePower`

**Sources**: [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Hartshorne 1980](https://doi.org/10.1007/bf01467074), *Stable reflexive sheaves*; [Reid 1987](https://doi.org/10.1090/pspum/046.1/927963), *Young person's guide to canonical singularities*


### Reflexive $\mathcal{O}_X$-Modules, Bidual Hulls, and Reflexive Tensor Products

`PaperLib.AlgebraicGeometry.WeilDivisor.ReflexiveSheaf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeilDivisor/ReflexiveSheaf.lean) · 18 public theorems · 7 definitions · 450 lines

For a scheme $X$ and an $\mathcal{O}_X$-module $\mathcal{M}$, write $\mathcal{M}^\vee := \mathcal{H}\!\mathit{om}_{\mathcal{O}_X}(\mathcal{M}, \mathcal{O}_X)$ for the internal dual and $\mathcal{M}^{\vee\vee} := (\mathcal{M}^\vee)^\vee$ for the bidual (reflexive hull). This module develops the canonical categorical infrastructure for reflexive $\mathcal{O}_X$-modules on an arbitrary scheme $X$, built directly on `TauCeti.doubleDualMap` and bridged on affine Noetherian schemes to Mathlib's `Module.IsReflexive`:

1. **Reflexivity and functorial bidual hulls** (`IsReflexive`, `reflexiveHull`, `reflexiveHullMap`, `reflexiveHullIso`, `instIsReflexiveOfIsLocallyFree`, `IsReflexive.of_iso`, `isReflexive_congr`): an $\mathcal{O}_X$-module $\mathcal{M}$ is reflexive iff the canonical evaluation morphism `TauCeti.doubleDualMap M : M ⟶ reflexiveHull M` is an isomorphism; every finite locally free $\mathcal{O}_X$-module is reflexive, and reflexivity is invariant under isomorphism.
2. **Reflexive tensor products** (`reflexiveTensor`, `reflexiveTensorComm`, `reflexiveTensorAssocRaw`): the bidualized tensor product $(\mathcal{M} \otimes_{\mathcal{O}_X} \mathcal{N})^{\vee\vee}$ with canonical symmetry and triple-tensor associativity isomorphisms.
3. **Affine bridge to `Module.IsReflexive`** (`isReflexive_tilde_iff`): for a Noetherian commutative ring $R$ and a finite $R$-module $M$, the associated sheaf $\widetilde{M}$ on $\mathrm{Spec}\,R$ is reflexive in `(Spec R).Modules` if and only if $M$ is a reflexive $R$-module (`Module.IsReflexive R M`).
4. **Concrete `[Nontrivial]` witnesses on $\mathrm{Spec}\,\mathbb{Z}$** (`isReflexive_tilde_int`, `not_isReflexive_tilde_zmod_two`, `exists_nontrivial_isReflexive_and_not_isReflexive`): $\mathrm{Spec}\,\mathbb{Z}$ is a nontrivial scheme carrying both a reflexive coherent $\mathcal{O}_{\mathrm{Spec}\,\mathbb{Z}}$-module ($\widetilde{\mathbb{Z}}$) and a non-reflexive coherent $\mathcal{O}_{\mathrm{Spec}\,\mathbb{Z}}$-module ($\widetilde{\mathbb{Z}/2\mathbb{Z}}$).

**Main declarations**

- `AlgebraicGeometry.Scheme.Modules.IsReflexive`, `AlgebraicGeometry.Scheme.Modules.isReflexive_iff`, `AlgebraicGeometry.Scheme.Modules.instIsReflexiveOfIsLocallyFree`, `AlgebraicGeometry.Scheme.Modules.IsReflexive.of_iso`, `AlgebraicGeometry.Scheme.Modules.isReflexive_congr`
- `AlgebraicGeometry.Scheme.Modules.reflexiveHull`, `AlgebraicGeometry.Scheme.Modules.reflexiveHullMap`, `AlgebraicGeometry.Scheme.Modules.reflexiveHullIso`
- `AlgebraicGeometry.Scheme.Modules.reflexiveTensor`, `AlgebraicGeometry.Scheme.Modules.reflexiveTensorComm`, `AlgebraicGeometry.Scheme.Modules.reflexiveTensorAssocRaw`
- `AlgebraicGeometry.Scheme.Modules.isReflexive_tilde_iff`
- `AlgebraicGeometry.Scheme.Modules.isReflexive_tilde_int`, `AlgebraicGeometry.Scheme.Modules.not_isReflexive_tilde_zmod_two`, `AlgebraicGeometry.Scheme.Modules.exists_nontrivial_isReflexive_and_not_isReflexive`

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Hartshorne 1980](https://doi.org/10.1007/bf01467074), *Stable reflexive sheaves*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*


### Regular Schemes, Smooth-Locus Picard Comparison, and the Klein–Nagata Criterion

`PaperLib.AlgebraicGeometry.WeilDivisor.RegularPicard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeilDivisor/RegularPicard.lean) · 44 public theorems · 9 definitions · 747 lines

This module develops three foundational comparison theorems in higher-dimensional Weil divisor theory:

1. **Regular schemes of arbitrary dimension**: Auslander–Buchsbaum stalk factoriality yields unconditional group isomorphisms `CartierDivisor X ≃+ SchemeWeilDivisor X` (preserving and reflecting effectivity) and `Cl(X) ≃+ CaCl(X) ≃+ Pic(X)` with zero dimension bound.
2. **Codimension-one regularity and smooth-locus Picard identification**: on a normal Noetherian integral scheme `X`, every point of codimension at most one belongs to `X.regularLocus`, and any nonempty open subscheme `U ⊆ X.regularLocus` containing `X^{(1)}` induces a canonical isomorphism `Cl(X) ≃+ Pic(U)` (`Cl(X) ≃+ Pic(X_{reg})` whenever `X.regularLocus` is open).
3. **Klein–Nagata factoriality criterion**: for a Noetherian integral domain `R`, unique factorization holds if and only if `R` is integrally closed and `Cl(Spec R)` is trivial, backed by non-degenerate arithmetic regularity and divisor witnesses on `Spec ℤ`.

**Main declarations**

- `TauCeti.AlgebraicGeometry.IsRegular.uniqueFactorizationMonoid_stalk_of_isRegular`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.isLocallyPrincipal_of_isRegular`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.locallyPrincipalSubgroup_eq_top_of_isRegular`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.equivWeilDivisorOfRegular`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.weilClassGroupEquivOfRegular`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.weilClassGroupEquivPicardOfRegular`
- `TauCeti.AlgebraicGeometry.mem_regularLocus_of_coheight_le_one`, `TauCeti.AlgebraicGeometry.CodimensionOnePoint.mem_regularLocus_of_isNormalScheme`, `TauCeti.AlgebraicGeometry.genericPoint_mem_regularLocus_of_isNormalScheme`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.classGroupEquivLineBundleClassOfSubsetRegularLocus`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.regularLocusOpens`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.classGroupEquivRegularLocusPicard`
- `TauCeti.AlgebraicGeometry.Spec.codimensionOneEquivHeightOne`, `TauCeti.AlgebraicGeometry.Spec.toFunctionField`, `TauCeti.AlgebraicGeometry.Spec.ord_toFunctionField_eq_zero_iff`, `TauCeti.AlgebraicGeometry.Spec.isPrincipal_asIdeal_iff_ofPoint_mem_principalSubgroup`, `TauCeti.AlgebraicGeometry.Spec.isPrincipal_map_localization_of_isLocallyPrincipal_ofPoint`, `Spec.uniqueFactorizationMonoid_iff_isIntegrallyClosed_and_subsingleton_classGroup`, `Spec.uniqueFactorizationMonoid_iff_isNormalScheme_and_subsingleton_classGroup`, `TauCeti.AlgebraicGeometry.Spec.instIsRegularSpecOfIsPrincipalIdealRing`, `TauCeti.AlgebraicGeometry.Spec.exists_spec_int_regular_ufd_witness`

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Auslander & Buchsbaum 1959](https://doi.org/10.1073/pnas.45.5.733), *Unique factorization in regular local rings*; [Nagata 1957](https://doi.org/10.2969/jmsj/00910143), *A remark on the unique factorization theorem*


### Homomorphism Classification and Unconditional Sheaf Linear Equivalence on Normal Schemes

`PaperLib.AlgebraicGeometry.WeilDivisor.SheafHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeilDivisor/SheafHom.lean) · 32 public theorems · 7 definitions · 780 lines

On a normal Noetherian integral scheme $X$ of arbitrary Krull dimension, a Weil divisor $D \in \mathrm{Div}(X)$ need not be locally principal and its associated $\mathcal{O}_X$-module $\mathcal{O}_X(D) \subseteq \mathcal{K}_X$ need not be invertible. Nevertheless, because the support of $D$ is a finite set of codimension-one points whose closures miss the generic point of $X$, its complement $U_0 = X \setminus \bigcup_{y \in \mathrm{supp}(D)} \overline{\{y\}}$ is a dense open subset over which $1 \in K(X)$ defines a generating section of $\mathcal{O}_X(D)$. Evaluating on $1 \in \Gamma(U_0, \mathcal{O}_X(D))$ determines every $\mathcal{O}_X$-linear map $\mathcal{O}_X(D) \to \mathcal{K}_X$ by a unique rational multiplier $g \in K(X)$, identifies $\mathrm{Hom}_{\mathcal{O}_X}(\mathcal{O}_X(D), \mathcal{O}_X(E))$ $\Gamma(X, \top)$-linearly with $\Gamma(X, \mathcal{O}_X(E - D))$, and proves that $\mathcal{O}_X(D) \cong \mathcal{O}_X(E)$ in `X.Modules` if and only if $D$ and $E$ are linearly equivalent (with zero local-principality assumption).

**Main declarations**

- `TauCeti.AlgebraicGeometry.Scheme.Modules.instLinearGlobalSections`, `TauCeti.AlgebraicGeometry.Scheme.Modules.hom_smul_def`: canonical $\Gamma(X, \top)$-linear category structure on `X.Modules` via `Scheme.Modules.globalSectionsSmul` and its scalar action.
- `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.complementSupportOpen`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.complementSupportUnitSection`: the dense open complement of the support closures of $D$ and its canonical rational unit section $1$.
- `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.rationalFunctionsMultiplier`, `existsUnique_rationalFunctionsMul_eq_of_isNormalScheme`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.rationalFunctionsHomLinearEquiv`: unique rational multiplier classification $\mathrm{Hom}_{\mathcal{O}_X}(\mathcal{O}_X(D), \mathcal{K}_X) \simeq_{\Gamma(X, \top)} K(X)$.
- `forall_rationalFunctionsMul_mem_sections_le_iff_mem_sections`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.forall_rationalFunctionsMul_mem_sections_iff`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.sheafHomLinearEquivSections`: order-bound criterion and canonical $\Gamma(X, \top)$-linear isomorphism $\Gamma(X, \mathcal{O}_X(E - D)) \simeq_{\Gamma(X, \top)} \mathrm{Hom}_{\mathcal{O}_X}(\mathcal{O}_X(D), \mathcal{O}_X(E))$ compatible with units and section multiplication.
- `linearlyEquivalent_of_nonempty_iso_sheaf_of_isNormalScheme`, `nonempty_iso_sheaf_iff_linearlyEquivalent_of_isNormalScheme`: unconditional equivalence $\mathcal{O}_X(D) \cong \mathcal{O}_X(E) \iff D \sim E$ on arbitrary normal Noetherian integral schemes.
- `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.exists_nontrivial_nonCartier_sheaf_iso_and_not_iso`: concrete `[Nontrivial]` non-vacuity witness on the rational affine quadric cone carrying a non-Cartier ruling divisor $D$ with $\mathcal{O}_X(0) \not\cong \mathcal{O}_X(D)$, $\mathcal{O}_X(0) \cong \mathcal{O}_X(2D)$, and nontrivial $\mathrm{End}_{\mathcal{O}_X}(\mathcal{O}_X(D))$.

**Sources**: [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Hartshorne 1980](https://doi.org/10.1007/bf01467074), *Stable reflexive sheaves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


