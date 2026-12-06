# Loop Space

Area `PaperLib.AlgebraicTopology.LoopSpace` of DeepMind's PaperLib: 10 modules, 395 public theorems, 171 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BasedLoopSphere` | 5 | Integral and Mod-2 Cohomology Ring of the Based Loop Space $\Omega S^2$ |
| `DoubleLoopSpace` | 34 | Iterated Topological Double Loop Spaces and Cube Middle-Four Interchange |
| `FreeLoopSphere` | 9 | Infinite Mod-Two Cup Length and Compact Category of $\Lambda S^2$ |
| `ModTwoReduction` | 5 | Mod-Two Reduction of the Integral Singular Cohomology Ring |
| `NervePiZero` | 72 | Simplicial Nerves of 2-Fold Monoidal Categories and Eckmann--Hilton Commutativity |
| `PathSpaceTriv` | 41 | Path-Space Trivializations and Hemisphere Clutching on Spheres |
| `PointedCurrying` | 78 | Pointed Loop-Suspension Currying Across Universe Levels |
| `SphereFrame` | 39 | Explicit $\mathrm{SO}(3)$ Frames on $S^2$ and Degree-$-2$ Equatorial Clutching |
| `TwoFoldMonoidal` | 82 | 2-Fold Monoidal Categories and Unit Endomorphism Commutativity |
| `TwoMonoidal` | 30 | Coinciding-Unit Aguiar--Mahajan 2-Monoidal Categories |

### Integral and Mod-2 Cohomology Ring of the Based Loop Space $\Omega S^2$

`PaperLib.AlgebraicTopology.LoopSpace.BasedLoopSphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LoopSpace/BasedLoopSphere.lean) · 5 public theorems · 22 definitions · 944 lines

This module computes the divided-power cup-product relations in the integral and mod-$2$ singular cohomology rings of the based loop space $\Omega_N S^2 = \mathrm{Path}(\mathrm{northPt}, \mathrm{northPt})$ of `TopCat.sphere.{0} 2`:

1. **Mayer–Vietoris transgression derivation**: for any commutative ring $K$, covering the contractible path space $P_N S^2$ by $W_+$ and $W_-$ (`PathSpaceTriv`) yields a graded transgression derivation $\tau$ of step $1$ on $H^*(\Omega_N S^2; K)$ that is bijective in every positive degree.
2. **Integral divided-power law**: specializing to $K = \mathbb{Z}$ and applying `DividedPowerAlgebra.oddTransgression_even_mul_even_eq_choose_nsmul` produces basis elements $e_r \in H^r(\Omega_N S^2; \mathbb{Z})$ satisfying $e_{2k} \smile e_{2l} = \binom{k+l}{k} e_{2(k+l)}$.
3. **Mod-2 dyadic cup products**: reducing modulo $2$ via `singularCohomologyModTwoRingHom` and applying Lucas parity $\binom{2^n - 1}{m} \equiv 1 \pmod 2$ shows that the $k$-fold dyadic cup product $\prod_{i=0}^{k-1} \bar e_{2\cdot 2^i} = \bar e_{2(2^k - 1)}$ is nonzero in $H^*(\Omega_N S^2; \mathbb{Z}/2\mathbb{Z})$ for every $k \in \mathbb{N}$.

**Main declarations**

- `TauCeti.FreeLoopSphere.basedLoopModTwoClass`: canonical mod-$2$ cohomology generators $\bar e_r \in H^r(\Omega_N S^2; \mathbb{Z}/2\mathbb{Z})$.
- `TauCeti.FreeLoopSphere.basedLoopModTwoClass_ne_zero`: nonvanishing $\bar e_r \neq 0$.
- `TauCeti.FreeLoopSphere.basedLoopModTwoClass_even_cup`: divided-power cup law modulo $2$, $\bar e_{2a} \smile \bar e_{2b} = \binom{a+b}{a} \bar e_{2(a+b)}$.
- `TauCeti.FreeLoopSphere.basedLoop_modTwo_powTwo_prod_ne_zero`: nonvanishing of the $k$-fold dyadic cup product in $H^*(\Omega_N S^2; \mathbb{Z}/2\mathbb{Z})$.

**Literature-linked results**

- *theorem, close match* — Divided-power cup-product structure on H*(ΩS²; ℤ) and nonvanishing of arbitrary dyadic cup products in H*(ΩS²; ℤ/2ℤ). (4 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; [Serre 1951](https://doi.org/10.2307/1969485), *Homologie Singuliere Des Espaces Fibres*


### Iterated Topological Double Loop Spaces and Cube Middle-Four Interchange

`PaperLib.AlgebraicTopology.LoopSpace.DoubleLoopSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LoopSpace/DoubleLoopSpace.lean) · 34 public theorems · 2 definitions · 480 lines

For a pointed topological space `(X, x₀)`, Mathlib models `N`-dimensional cube loops as `GenLoop N X x₀` (`Ω^ N X x₀`) and based path loops as `LoopSpace X x₀` (`Path x₀ x₀`), while `TauCeti` upgrades Mathlib's singleton-index bijection `genLoopEquivOfUnique` to the compact-open homeomorphism `GenLoop.homeomorphOfUnique`, provides continuous loop postcomposition `ContinuousMap.loopMap`, and constructs the iterated loop-space homeomorphism `TauCeti.BasedTopologicalSpace.iteratedLoopSpaceHomeomorph`.

**Main definitions**

- `PaperLib.AlgebraicTopology.LoopSpace.loopSpaceCongr`: functorial loop-space homeomorphism congruence `LoopSpace Y y₀ ≃ₜ LoopSpace Z z₀` induced by `e : Y ≃ₜ Z` with `e y₀ = z₀`.
- `PaperLib.AlgebraicTopology.LoopSpace.instUniqueFinTwoNeZero`: canonical unique nonzero coordinate in `{ j : Fin 2 // j ≠ 0 }`.
- `PaperLib.AlgebraicTopology.LoopSpace.finTwoHomeoIteratedLoop`: canonical double-loop currying homeomorphism `GenLoop (Fin 2) X x₀ ≃ₜ LoopSpace (LoopSpace X x₀) (Path.refl x₀)`.

**Main results**

- `PaperLib.AlgebraicTopology.LoopSpace.homeomorphOfUnique_eq_genLoopEquivOfUnique`, `PaperLib.AlgebraicTopology.LoopSpace.homeomorphOfUnique_transAt`, `PaperLib.AlgebraicTopology.LoopSpace.homeomorphOfUnique_symm_refl`, `PaperLib.AlgebraicTopology.LoopSpace.homeomorphOfUnique_symm_trans`: singleton cube homeomorphism compatibility with `GenLoop.transAt default` and `Path.trans`.
- `PaperLib.AlgebraicTopology.LoopSpace.loopSpaceCongr_def`, `PaperLib.AlgebraicTopology.LoopSpace.loopSpaceCongr_apply`, `PaperLib.AlgebraicTopology.LoopSpace.loopSpaceCongr_symm_apply`, `PaperLib.AlgebraicTopology.LoopSpace.loopSpaceCongr_refl_path`, `PaperLib.AlgebraicTopology.LoopSpace.loopSpaceCongr_symm_refl_path`, `PaperLib.AlgebraicTopology.LoopSpace.loopSpaceCongr_trans`, `PaperLib.AlgebraicTopology.LoopSpace.loopSpaceCongr_symm_trans`, `PaperLib.AlgebraicTopology.LoopSpace.loopSpaceCongr_refl`, `PaperLib.AlgebraicTopology.LoopSpace.loopSpaceCongr_symm`, `PaperLib.AlgebraicTopology.LoopSpace.loopSpaceCongr_trans_homeomorph`: evaluation, algebraic, and functorial laws for `loopSpaceCongr`.
- `PaperLib.AlgebraicTopology.LoopSpace.coe_default_finTwoNeZero`, `PaperLib.AlgebraicTopology.LoopSpace.toLoop_const`, `PaperLib.AlgebraicTopology.LoopSpace.loopHomeo_const`, `PaperLib.AlgebraicTopology.LoopSpace.toLoop_transAt`, `PaperLib.AlgebraicTopology.LoopSpace.loopHomeo_transAt`, `PaperLib.AlgebraicTopology.LoopSpace.loopHomeo_transAt_ne`: transport of `GenLoop.const` and `GenLoop.transAt` under cube currying.
- `PaperLib.AlgebraicTopology.LoopSpace.finTwoHomeoIteratedLoop_def`, `PaperLib.AlgebraicTopology.LoopSpace.finTwoHomeoIteratedLoop_apply`, `PaperLib.AlgebraicTopology.LoopSpace.finTwoHomeoIteratedLoop_symm_apply`, `PaperLib.AlgebraicTopology.LoopSpace.finTwoHomeoIteratedLoop_const`, `PaperLib.AlgebraicTopology.LoopSpace.finTwoHomeoIteratedLoop_symm_refl`, `PaperLib.AlgebraicTopology.LoopSpace.finTwoHomeoIteratedLoop_transAt_zero`, `PaperLib.AlgebraicTopology.LoopSpace.finTwoHomeoIteratedLoop_transAt_one`: evaluation and outer/inner concatenation laws for `finTwoHomeoIteratedLoop`.
- Strict bridge to `TauCeti.BasedTopologicalSpace.iteratedLoopSpaceHomeomorph 2` (in `PaperLib.AlgebraicTopology.LoopSpace`): `iteratedLoopSpaceHomeomorph_two_eq_finTwoHomeoIteratedLoop_symm` and `iteratedLoopSpaceHomeomorph_two_symm_eq_finTwoHomeoIteratedLoop`.
- `PaperLib.AlgebraicTopology.LoopSpace.finTwo_transAt_interchange`, `PaperLib.AlgebraicTopology.LoopSpace.mul_mk_of_nontrivial`, `PaperLib.AlgebraicTopology.LoopSpace.piTwo_mul_mk`, `PaperLib.AlgebraicTopology.LoopSpace.piTwo_transAt_zero_eq_transAt_one`, `PaperLib.AlgebraicTopology.LoopSpace.exists_ne_const_finTwo_real`: strict middle-four interchange, unreversed multiplication in `π_2(X, x₀)`, and nontriviality on `ℝ`.

**Sources**: Hatcher 2002, *Algebraic topology*


### Infinite Mod-Two Cup Length and Compact Category of $\Lambda S^2$

`PaperLib.AlgebraicTopology.LoopSpace.FreeLoopSphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LoopSpace/FreeLoopSphere.lean) · 9 public theorems · 25 definitions · 954 lines

This module proves under standard Lean axioms that the free loop space $\Lambda S^2 = C(\mathrm{Circle}, \mathrm{TopCat.sphere}\ 2)$ has infinite mod-$2$ cup length and admits compact subsets of arbitrarily large Lusternik–Schnirelmann category:

1. **Fiberwise lifting from $\Omega_N S^2$ to $\Lambda S^2$**: covering $\Lambda S^2$ by $V_+ = \mathrm{ev}_1^{-1}(U_+)$ and $V_- = \mathrm{ev}_1^{-1}(U_-)$ (`SphereFrame`), trivializing both pieces over $U_\pm \times \Lambda_N S^2$ via `rodriguesPlusSphere` and `rodriguesMinusSphere`, and using $\deg_{\mathbb{Z}/2\mathbb{Z}}(\mathrm{transCircleSelf}) = 0$ in Mayer–Vietoris shows that the fiber inclusion $\Lambda_N S^2 \hookrightarrow \Lambda S^2$ induces a surjection on positive-degree mod-$2$ singular cohomology.
2. **Infinite mod-2 cup length**: lifting the dyadic cup products `FreeLoopSphere.basedLoop_modTwo_powTwo_prod_ne_zero` along the fiber surjection gives nonzero $k$-fold cup products in $H^*(\Lambda S^2; \mathbb{Z}/2\mathbb{Z})$ for every $k$, proving `TauCeti.lsCupLength_freeLoop_sphere_two_zmod2`.
3. **Compact subsets of arbitrarily large LS category**: pairing nonzero $n$-fold cup products over any field `K` against singular homology classes supported on compact subsets yields `TauCeti.exists_isCompact_lsCategoryCount_ge_of_isPositiveDegreeCupProduct` and specializes to `TauCeti.exists_isCompact_lsCategoryCount_ge_freeLoop_sphere_two`.
4. **Retract of an open set in $C(S^1, \mathbb{R}^3)$, ANR, closed LS category, and separation**: normalizing nowhere-zero loops yields `TauCeti.freeLoopSphereTwoRetractOfOpen`, `TauCeti.isAbsoluteNeighborhoodRetractForMetrizable_freeLoop_sphere_two`, `TauCeti.exists_isCompact_closedLsCategoryCount_ge_freeLoop_sphere_two`, and `TauCeti.freeLoopSphereTwo_cupLength_separation_witness`.

**Main declarations**

- `TauCeti.lsCupLength_freeLoop_sphere_two_zmod2`: `TauCeti.lsCupLength C(Circle, TopCat.sphere 2) (ZMod 2) = ⊤`.
- `TauCeti.exists_isCompact_lsCategoryCount_ge_of_isPositiveDegreeCupProduct`: general compact-support lower bound over any field `K`.
- `TauCeti.exists_isCompact_lsCategoryCount_ge_freeLoop_sphere_two`: every `n : ℕ` is bounded above by `lsCategoryCount C(Circle, TopCat.sphere 2) K` for a compact subset `K`.
- `TauCeti.freeLoopSphereTwoRetractOfOpen`: continuous retraction of the open set of nowhere-zero maps in $C(\mathrm{Circle}, \mathbb{R}^3)$ onto $C(\mathrm{Circle}, \mathrm{TopCat.sphere}\ 2)$.
- `TauCeti.isAbsoluteNeighborhoodRetractForMetrizable_freeLoop_sphere_two` and `TauCeti.exists_isCompact_closedLsCategoryCount_ge_freeLoop_sphere_two`: ANR property and closed LS category lower bound on compact subsets.
- `TauCeti.freeLoopSphereTwo_cupLength_separation_witness`: `[Nontrivial]` separation witness between `Circle`, `TopCat.sphere 2`, and `C(Circle, TopCat.sphere 2)`.

**Literature-linked results**

- *theorem, close match* — Infinite mod-2 cup length of the free loop space ΛS², ANR property, and compact subsets of arbitrarily large Lusternik–Schnirelmann category. (5 declarations; Cornea, Lupton, Oprea & Tanré 2003)

**Sources**: [Cornea, Lupton, Oprea & Tanré 2003](https://doi.org/10.1090/surv/103), *Lusternik-Schnirelmann Category*; [James 1978](https://doi.org/10.1016/0040-9383(78)90002-2), *On category, in the sense of Lusternik-Schnirelmann*; [Smith 1981](https://doi.org/10.2307/2374251), *On the Characteristic Zero Cohomology of the Free Loop Space*


### Mod-Two Reduction of the Integral Singular Cohomology Ring

`PaperLib.AlgebraicTopology.LoopSpace.ModTwoReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LoopSpace/ModTwoReduction.lean) · 5 public theorems · 4 definitions · 454 lines

This module constructs the degreewise mod-$2$ reduction homomorphism $H^n(X; \mathbb{Z}) \longrightarrow H^n(X; \mathbb{Z}/2\mathbb{Z})$ induced on singular cochains by the canonical ring homomorphism $\mathbb{Z} \to \mathbb{Z}/2\mathbb{Z}$, upgrades it to a graded ring homomorphism $H^*(X; \mathbb{Z}) \longrightarrow H^*(X; \mathbb{Z}/2\mathbb{Z})$, and provides a Kronecker-pairing criterion guaranteeing nonvanishing of mod-$2$ reductions.

**Main declarations**

- `TauCeti.singularCohomologyModTwo`: additive homomorphism `Hⁿ(X; ℤ) →+ Hⁿ(X; ℤ/2ℤ)` induced by reducing cochain values modulo `2`, with `singularCohomologyModTwo_one` and `singularCohomologyModTwo_cup`.
- `TauCeti.singularCohomologyModTwoRingHom`: graded ring homomorphism `X.SingularCohomologyRing ℤ →+* X.ModTwoCohomologyRing`, with `singularCohomologyModTwoRingHom_def` and `singularCohomologyModTwoRingHom_of`.
- `TauCeti.singularKronecker_modTwoReduction_ne_zero`: any integral cohomology class pairing to `1` with an integral singular homology class has nonzero mod-`2` reduction.

**Literature-linked results**

- *theorem, close match* — Multiplicativity with respect to cup products and Kronecker-pairing nonvanishing criterion for mod-2 cohomology reduction. (3 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*


### Simplicial Nerves of 2-Fold Monoidal Categories and Eckmann--Hilton Commutativity

`PaperLib.AlgebraicTopology.LoopSpace.NervePiZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LoopSpace/NervePiZero.lean) · 72 public theorems · 22 definitions · 978 lines

This module develops the binary product isomorphism for nerves of categories in `SSet`, the comparison bijection $\pi_0(N\mathbf{C}) \simeq \pi_0(\mathbf{C})$ between simplicial and categorical connected components, the Eckmann--Hilton commutativity theorem on $\pi_0(\mathbf{C})$ and $\pi_0(N\mathbf{C})$ for categories equipped with shared-unit $2$-fold monoidal operations, the external and internal simplicial multiplications and middle-four interchange transformation on $N\mathbf{C}$, and the discrete $2$-fold monoidal recovery of commutative monoids and the second homotopy group $\pi_2(X, x_0)$. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `CategoryTheory.nerveProdSimplex`, `CategoryTheory.nerveProdCone`, `CategoryTheory.nerveProdIsLimit`, `CategoryTheory.nerveProdIso`: binary product pairing of composable arrow chains, limiting binary product fan, and canonical isomorphism $N(\mathbf{C} \times \mathbf{C}') \cong N\mathbf{C} \times N\mathbf{C}'$ in `SSet`.
- `CategoryTheory.nervePiZeroEquivConnectedComponents`: canonical bijection $\pi_0(N\mathbf{C}) \simeq \pi_0(\mathbf{C})$ between simplicial connected components of the nerve and zigzag connected components of $\mathbf{C}$.
- `CategoryTheory.connectedComponentsUnit`, `CategoryTheory.connectedComponentsBoxMul`, `CategoryTheory.connectedComponentsCircMul`, `CategoryTheory.connectedComponentsCommMonoid`, `CategoryTheory.connectedComponentsCommGroup`, `CategoryTheory.nervePiZeroCommMonoid`, `CategoryTheory.nervePiZeroMulEquivConnectedComponents`: induced operations and commutative monoid (and group) structures on $\pi_0(\mathbf{C})$ and $\pi_0(N\mathbf{C})$.
- `CategoryTheory.nerveBoxHom`, `CategoryTheory.nerveBoxSimplex`, `CategoryTheory.nerveUnitSimplex`, `CategoryTheory.nerveCircHom`, `CategoryTheory.nerveCircSimplex`, `CategoryTheory.nerveSimplexInterchange`: bundled and levelwise external and internal simplicial multiplications on $N\mathbf{C}$ and simplicial middle-four interchange.
- `CategoryTheory.discreteConnectedComponentsEquiv`, `CategoryTheory.commMonoidConnectedComponentsMulEquiv`, `CategoryTheory.homotopyGroupPiTwoTwoFoldMonoidalCategoryStruct`, `CategoryTheory.homotopyGroupPiTwoConnectedComponentsMulEquiv`: recovery of commutative monoids as $\pi_0(\mathbf{D}(M)) \simeq^* M$ and discrete $2$-fold monoidal instantiation on $\pi_2(X, x_0)$.

**Main results**

- `CategoryTheory.nerveProdIso_hom_fst`, `CategoryTheory.nerveProdIso_hom_snd`: compatibility of the nerve binary product isomorphism with product projections.
- `CategoryTheory.isUnital_connectedComponentsBoxMul`, `CategoryTheory.isUnital_connectedComponentsCircMul`, `CategoryTheory.connectedComponents_interchange`, `CategoryTheory.connectedComponentsBoxMul_eq_connectedComponentsCircMul`, `CategoryTheory.connectedComponentsCircMul_comm`: Eckmann--Hilton coincidence and commutativity on $\pi_0(\mathbf{C})$.
- `CategoryTheory.nerveBoxSimplex_δ`, `CategoryTheory.nerveBoxSimplex_σ`, `CategoryTheory.nerveCircSimplex_δ`, `CategoryTheory.nerveCircSimplex_σ`, `CategoryTheory.nerveSimplexInterchange_box_assoc`, `CategoryTheory.nerveSimplexInterchange_circ_assoc`, `CategoryTheory.nerveSimplexInterchange_box_left_unit`, `CategoryTheory.nerveSimplexInterchange_box_right_unit`, `CategoryTheory.nerveSimplexInterchange_circ_left_unit`, `CategoryTheory.nerveSimplexInterchange_circ_right_unit`: simplicial face/degeneracy compatibility and all six vertexwise Balteanu--Fiedorowicz--Schwänzl--Vogt coherence laws.
- `CategoryTheory.exists_ne_nervePiZero_discrete_int`, `CategoryTheory.isTwoFoldMonoidal_homotopyGroupPiTwo`: nontriviality witness on $\mathbf{D}(\mathbb{Z})$ and coherence of the discrete $2$-fold monoidal structure on $\pi_2(X, x_0)$.

**Literature-linked results**

- *theorem, close match* — Eckmann–Hilton coincidence and commutativity of the two induced multiplications on connected components and recovery of commutativity of π₂(X, x₀). (4 declarations; Eckmann & Hilton 1962)

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Balteanu, Fiedorowicz, Schwänzl & Vogt 2003](https://doi.org/10.1016/s0001-8708(03)00065-3), *Iterated monoidal categories*; [Eckmann & Hilton 1962](https://doi.org/10.1007/bf01451367), *Group-like structures in general categories I multiplications and comultiplications*; [Kock 2006](https://arxiv.org/abs/math/0608452), *Note on commutativity in double semigroups and two-fold monoidal categories*


### Path-Space Trivializations and Hemisphere Clutching on Spheres

`PaperLib.AlgebraicTopology.LoopSpace.PathSpaceTriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LoopSpace/PathSpaceTriv.lean) · 41 public theorems · 29 definitions · 1,195 lines

This module develops general continuous path-family contractions and mapping-path fiber trivializations, constructs punctured-hemisphere covers and equatorial homotopy equivalences for `TopCat.sphere.{u} n` for arbitrary `n : ℕ` and universe `u`, and establishes explicit hemisphere trivializations and equatorial clutching homotopies for the fixed-endpoint path space `TauCeti.MappingPathFiber (ContinuousMap.id (TopCat.sphere.{u} n)) p` over any basepoint `p : TopCat.sphere.{u} n`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicTopology.LoopSpace.transFamily`: continuous concatenation of compatible path families `p, q : C(Y × I, K)`.
- `PaperLib.AlgebraicTopology.LoopSpace.mappingPathFiberTriv`: homotopy equivalence `B × Path b₀ k ≃ₕ TauCeti.MappingPathFiber f k` induced by a continuous path family from `f b` to `b₀`.
- `PaperLib.AlgebraicTopology.LoopSpace.preimageHomeoMappingPathFiber`: canonical homeomorphism identifying `proj ⁻¹' U` with `TauCeti.MappingPathFiber (ContinuousMap.subtypeVal U) x₀`.
- `PaperLib.AlgebraicTopology.LoopSpace.prodContractibleHomotopyEquiv`: projection homotopy equivalence `U × Y ≃ₕ Y` for a contractible space `U`.
- `PaperLib.AlgebraicTopology.LoopSpace.sphereAntipode`, `sphereNorthPt`, `sphereSouthPt`, `sphereUPlus`, `sphereUMinus`, `αToPole`, `sphereEquatorMap`, `sphereEquatorMapToInter`, `sphereEquatorHomotopyEquiv`: general `n`-sphere antipode, poles, punctured hemispheres, normalized linear contraction to a pole, and equatorial homotopy equivalence.
- `PaperLib.AlgebraicTopology.LoopSpace.spherePathSpace`, `sphereWPlus`, `sphereWMinus`, `spherePathEquivPlus`, `spherePathEquivMinus`, `spherePathEquivInter`, `spherePathClutchMap`: hemisphere open cover, homotopy trivializations, and equatorial clutching map on `P_p S^n`.

**Main results**

- `PaperLib.AlgebraicTopology.LoopSpace.exists_homotopy_symm_trans_trans`: endpoint-preserving continuous homotopy contracting `α_y.symm.trans (α_y.trans γ_y)` to `γ_y`.
- `PaperLib.AlgebraicTopology.LoopSpace.contractibleSpace_sphereUPlus`, `PaperLib.AlgebraicTopology.LoopSpace.contractibleSpace_sphereUMinus`: contractibility of punctured hemispheres of `TopCat.sphere.{u} n`.
- `PaperLib.AlgebraicTopology.LoopSpace.sphereEquatorHomotopyEquiv_symm`: the homotopy inverse of `sphereEquatorHomotopyEquiv n` equals `sphereEquatorMapToInter n`.
- `PaperLib.AlgebraicTopology.LoopSpace.spherePathEquivPlus_comp_inter_homotopic_snd`: the northern trivialization composed with the equatorial trivialization is homotopic to `snd`.
- `PaperLib.AlgebraicTopology.LoopSpace.spherePathClutchMap_basepoint_homotopic_id`: restricting the clutching map to the basepoint fiber `{z₀} × Path p p` is homotopic to `id`.

**Literature-linked results**

- *theorem, close match* — Endpoint-preserving path-family contraction, contractibility of punctured n-sphere hemispheres, equatorial inverse identification, and homotopy properties of sphere path-space trivializations and clutching maps. (6 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; [Serre 1951](https://doi.org/10.2307/1969485), *Homologie Singuliere Des Espaces Fibres*


### Pointed Loop-Suspension Currying Across Universe Levels

`PaperLib.AlgebraicTopology.LoopSpace.PointedCurrying` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LoopSpace/PointedCurrying.lean) · 78 public theorems · 21 definitions · 1,056 lines

This module develops universe-polymorphic pointed maps, indexed pointed loop spaces, and smash-bipointed maps on Mathlib's `Pointed` carrier, establishing the three-variable natural loop-suspension currying bijection across independent universe levels, bridging its single-universe specialization directly to `TauCeti`'s closed symmetric monoidal smash-product adjunction on `Pointed`, and recording the forgetful comparison and separation with `TauCeti.PointedHomotopySet.loopMapRight`:

- **Pointed maps (`PaperLib.AlgebraicTopology.LoopSpace.IsPointedMap`, `PaperLib.AlgebraicTopology.LoopSpace.PointedMap`)**: basepoint-preserving functions $f : X \to Y$ ($f(x_0) = y_0$) between pointed sets in independent universes `u` and `v`, equipped with `FunLike`, identity, constant basepoint maps, composition, precomposition pullback, nontrivial positive and negative witnesses on $(\mathbb{N}, 0)$, and the single-universe hom-set bijection `PointedMap.equivHom : PointedMap X Y ≃ (X ⟶ Y)`;
- **Indexed pointed loop spaces (`PaperLib.AlgebraicTopology.LoopSpace.PointedMap.loopSpace`)**: the pointed set $\Omega_I Y = (\mathrm{Hom}_*(I, Y), \mathrm{const}_{I, Y})$, its contravariant precomposition action `PointedMap.loopMapLeft` ($\Omega_k Y$), its covariant postcomposition action `PointedMap.pointedLoopMapRight` ($\Omega_I g$), and the single-universe isomorphism `PointedMap.loopSpaceIsoIhom : PointedMap.loopSpace I Y ≅ (Pointed.ihom I).obj Y`;
- **Smash-bipointed maps (`PaperLib.AlgebraicTopology.LoopSpace.IsSmashBipointedMap`, `PaperLib.AlgebraicTopology.LoopSpace.SmashBipointedMap`)**: two-variable maps $F : X \times I \to Y$ vanishing along the wedge $(\{x_0\} \times I) \cup (X \times \{i_0\})$ across independent universes `u`, `v`, `w`, nontrivial positive and negative witnesses on $(\mathbb{N}, 0)$, and the single-universe universal descent bijection `SmashBipointedMap.equivSmashHom : SmashBipointedMap X I Y ≃ (Pointed.smash X I ⟶ Y)`;
- **Loop-suspension currying (`PaperLib.AlgebraicTopology.LoopSpace.PointedMap.loopSuspensionAdjunctionEquiv`)**: the canonical evaluation bijection $\mathrm{Hom}_*(X, \Omega_I Y) \simeq \mathrm{Hom}_{\wedge}(X \times I, Y)$ natural in all three variables across independent universe levels, together with its single-universe coherence bridge `PointedMap.loopSuspensionAdjunctionEquiv_eq_tensorHomEquiv` to `Pointed.tensorHomEquiv` along smash braiding;
- **Comparison with topological loop-homotopy sets (`PaperLib.AlgebraicTopology.LoopSpace.PointedMap.homotopySetLoopMapRight`)**: whereas `TauCeti.PointedHomotopySet.loopMapRight` acts on pointed homotopy classes $[W, \Omega X]_*$ of continuous based maps into the topological loop space $\mathrm{Path}(x_0, x_0)$, `PointedMap.pointedLoopMapRight` acts on unquotiented pointed-set maps $\mathrm{Hom}_*(I, Y)$ for an arbitrary pointed set `I` without topology. Forgetting continuity intertwines `TauCeti.BasedMap.map` along `f.loopMap hf` with `PointedMap.pointedLoopMapRight`, while on `(Bool, false)` the pointed-set loop space is nontrivial and the topological loop homotopy set is subsingleton.

**Main definitions**

- `PaperLib.AlgebraicTopology.LoopSpace.IsPointedMap`: basepoint-preservation predicate $f(x_0) = y_0$ for maps between pointed sets across independent universe levels.
- `PaperLib.AlgebraicTopology.LoopSpace.PointedMap`, `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.id`, `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.const`, `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.comp`, `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.pullback`, `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.equivHom`: bundled universe-polymorphic pointed maps and single-universe categorical hom-set equivalence.
- `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.loopSpace`, `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.loopMapLeft`, `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.pointedLoopMapRight`, `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.loopSpaceIsoIhom`: $I$-indexed pointed loop space $\Omega_I Y$, its contravariant and covariant actions, and its isomorphism with `(Pointed.ihom I).obj Y`.
- `PaperLib.AlgebraicTopology.LoopSpace.IsSmashBipointedMap`, `PaperLib.AlgebraicTopology.LoopSpace.SmashBipointedMap`, `PaperLib.AlgebraicTopology.LoopSpace.SmashBipointedMap.const`, `PaperLib.AlgebraicTopology.LoopSpace.SmashBipointedMap.equivSmashHom`: wedge-vanishing predicate, bundled smash-bipointed maps, and universal descent equivalence to `Pointed.smash X I ⟶ Y`.
- `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.loopSuspensionAdjunctionEquiv`: three-variable loop-suspension currying equivalence across independent universe levels.
- `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.basedMapToLoopSpace`, `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.continuousLoopToPointedMap`, `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.homotopySetLoopMapRight`: forgetful maps from continuous based loop spaces and pointed homotopy sets to pointed-set loop spaces.

**Main results**

- `PaperLib.AlgebraicTopology.LoopSpace.exists_isPointedMap`, `PaperLib.AlgebraicTopology.LoopSpace.exists_not_isPointedMap`, `PaperLib.AlgebraicTopology.LoopSpace.exists_isSmashBipointedMap`, `PaperLib.AlgebraicTopology.LoopSpace.exists_not_isSmashBipointedMap`: non-vacuity and non-tautology witnesses on $(\mathbb{N}, 0)$.
- `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.loopMapLeft_id`, `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.loopMapLeft_comp`, `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.pointedLoopMapRight_id`, `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.pointedLoopMapRight_comp`: functoriality laws of the indexed pointed-set loop space.
- `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.loopSuspensionAdjunctionEquiv_naturality_left`, `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.loopSuspensionAdjunctionEquiv_naturality_mid`, `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.loopSuspensionAdjunctionEquiv_naturality_right`, `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.loopSuspensionAdjunctionEquiv_eq_tensorHomEquiv`, `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.tensorHomEquiv_eq_loopSuspensionAdjunctionEquiv`: three-variable naturality of currying and single-universe coherence with `Pointed.tensorHomEquiv`.
- `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.basedMapToLoopSpace_map_loopMap`, `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.homotopySetLoopMapRight_mk`, `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.bool_loopSpace_nontrivial`, `PaperLib.AlgebraicTopology.LoopSpace.PointedMap.bool_homotopySet_loop_subsingleton`: forgetful commutation and separation witnesses distinguishing `PointedMap.pointedLoopMapRight` from `TauCeti.PointedHomotopySet.loopMapRight`.

**Sources**: Hatcher 2002, *Algebraic topology*; [Mac Lane 1978](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*


### Explicit $\mathrm{SO}(3)$ Frames on $S^2$ and Degree-$-2$ Equatorial Clutching

`PaperLib.AlgebraicTopology.LoopSpace.SphereFrame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LoopSpace/SphereFrame.lean) · 39 public theorems · 18 definitions · 974 lines

This module constructs explicit stereographic/Rodrigues orthogonal frames on the two punctured charts $U_+ = S^2 \setminus \{S\}$ and $U_- = S^2 \setminus \{N\}$ of `TopCat.sphere.{0} 2` sending the north pole $e_3 = (0, 0, 1)$ to each point $x$, computes their equatorial transition rotation $R_z(-\bar z^2)$ along $U_+ \cap U_- \simeq S^1$, and proves that its integral mapping degree is $-2$ (hence $0$ in `ZMod 2`).

**Main declarations**

- `TauCeti.FreeLoopSphere.northPt`, `southPt`, `UPlus`, `UMinus`: poles and open charts on `TopCat.sphere.{0} 2`, with contractibility (`contractibleSpace_uPlus`, `contractibleSpace_uMinus`) and equatorial homotopy equivalence (`equatorMap`, `equatorMapToInter`, `equatorHomotopyEquivSphereOne`).
- `TauCeti.FreeLoopSphere.rodriguesPlus`, `rodriguesMinus`, `rotXPi`, `rotZ`: explicit linear isometries of `EuclideanSpace ℝ (Fin 3)` with joint continuity (`continuous_rodriguesPlus`, `continuous_rodriguesPlus_symm`, `continuous_rodriguesMinus`, `continuous_rodriguesMinus_symm`, `continuous_rotZ`) and induced sphere homeomorphisms (`rodriguesPlusSphere`, `rodriguesMinusSphere`, `rotZSphere`).
- `TauCeti.FreeLoopSphere.transCircleSelf`, `transCircle_eq_rotZ`, `transCircleSphere_eq_rotZSphere`: equatorial clutching map $z \mapsto -\bar z^2$ of `TopCat.sphere.{0} 1`.
- `TauCeti.FreeLoopSphere.sphereIntDegree_transCircleSelf`, `sphereDegree_zmod2_transCircleSelf`: integral degree $-2$ and mod-$2$ degree $0$ of `transCircleSelf`.

**Literature-linked results**

- *theorem, close match* — Contractibility of punctured hemispheres and integral degree -2 (hence 0 mod 2) of the SO(3) tangent/frame clutching map on S². (4 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*


### 2-Fold Monoidal Categories and Unit Endomorphism Commutativity

`PaperLib.AlgebraicTopology.LoopSpace.TwoFoldMonoidal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LoopSpace/TwoFoldMonoidal.lean) · 82 public theorems · 22 definitions · 1,030 lines

This module formalizes Balteanu--Fiedorowicz--Schwänzl--Vogt $2$-fold monoidal categories, Kelly's unit unitor identity, Joyal--Street braided, Cartesian, discrete, and delooping instantiations, nontrivial coherence counterexamples, and Eckmann--Hilton commutativity and unit interchange invertibility on `CategoryTheory.Category` and `CategoryTheory.MonoidalCategory`.

**Main declarations**

- `CategoryTheory.InternalMonoidal`, `CategoryTheory.InternalMonoidal.equivalence`, `CategoryTheory.TwoFoldMonoidalCategoryStruct`, `CategoryTheory.IsInternalMonoidal`, `CategoryTheory.circBifunctor`, `CategoryTheory.IsTwoFoldMonoidal`: internal monoidal wrapper category, shared-unit $2$-fold monoidal operations, internal monoidal bifunctor, and Balteanu--Fiedorowicz--Schwänzl--Vogt coherence mixin.
- `CategoryTheory.MonoidalCategory.leftUnitor_tensorUnit_eq_rightUnitor`, `CategoryTheory.circLeftUnitor_tensorUnit_eq_circRightUnitor`: Kelly's unit unitor isomorphism identities for external and internal monoidal structures.
- `CategoryTheory.BraidedCategory.twoFoldMonoidalCategoryStruct`, `CategoryTheory.BraidedCategory.isTwoFoldMonoidal`, `CategoryTheory.Discrete.twoFoldMonoidalCategoryStruct`, `CategoryTheory.Discrete.isTwoFoldMonoidal`, `CategoryTheory.SingleObj.monoidalCategory`: Joyal--Street braided, discrete commutative-monoid, and delooping instantiations.
- `CategoryTheory.MonoidalCategory.tensorUnitEndMul`, `TauCeti.scalar_comm`, `CategoryTheory.instCommMonoidEndTensorUnit`, `CategoryTheory.instCommGroupAutTensorUnit`, `CategoryTheory.tensorUnitEndMul_eq_circUnitEndMul`, `CategoryTheory.interchangeTensorUnitIso`: Eckmann--Hilton commutativity on $\mathrm{End}_{\mathbf{C}}(\mathbb{1}_{\mathbf{C}})$ and invertibility of the unit interchange.

**Literature-linked results**

- *theorem, close match* — Braided instantiation, unit unitor identities, Eckmann–Hilton commutativity on End(𝟙), and coherence counterexamples for 2-fold monoidal categories. (5 declarations; Kock 2006)

**Sources**: [Balteanu, Fiedorowicz, Schwänzl & Vogt 2003](https://doi.org/10.1016/s0001-8708(03)00065-3), *Iterated monoidal categories*; [Kock 2006](https://arxiv.org/abs/math/0608452), *Note on commutativity in double semigroups and two-fold monoidal categories*; Joyal & Street 1986, *Braided monoidal categories*; [Batanin 2007](https://doi.org/10.1016/j.aim.2007.06.014), *The Eckmann–Hilton argument and higher operads*


### Coinciding-Unit Aguiar--Mahajan 2-Monoidal Categories

`PaperLib.AlgebraicTopology.LoopSpace.TwoMonoidal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/LoopSpace/TwoMonoidal.lean) · 30 public theorems · 6 definitions · 551 lines

This module formalizes Aguiar--Mahajan $2$-monoidal categories whose external and internal monoidal units coincide on $\mathbb{1}_{\mathbf{C}}$, proves their bidirectional equivalence with Balteanu--Fiedorowicz--Schwänzl--Vogt $2$-fold monoidal categories, and provides Cartesian instantiations and nontrivial coherence counterexamples on `CategoryTheory.Category` and `CategoryTheory.MonoidalCategory`.

**Main declarations**

- `CategoryTheory.TwoMonoidalCategoryStruct`, `CategoryTheory.IsCoincidingUnitTwoMonoidal`, `CategoryTheory.isCoincidingUnitTwoMonoidal_iff`: unit comparison morphisms $\iota, \epsilon, \Delta, \mu$ on $\mathbb{1}_{\mathbf{C}}$ and the coinciding-unit Aguiar--Mahajan $2$-monoidal coherence mixin.
- `CategoryTheory.deltaUnitIso`, `CategoryTheory.deltaUnit_comp_circRightUnitor`, `CategoryTheory.circRightUnitor_comp_deltaUnit`, `CategoryTheory.IsCoincidingUnitTwoMonoidal.toIsTwoFoldMonoidal`, `CategoryTheory.TwoFoldMonoidalCategoryStruct.toTwoMonoidalCategoryStruct`, `CategoryTheory.IsTwoFoldMonoidal.toIsCoincidingUnitTwoMonoidal`, `CategoryTheory.isTwoFoldMonoidal_iff_isCoincidingUnitTwoMonoidal`: invertibility of $\Delta$ and bidirectional equivalence between $2$-fold monoidal and coinciding-unit $2$-monoidal categories.
- `CategoryTheory.typesTwoMonoidalCategoryStruct`, `CategoryTheory.isCoincidingUnitTwoMonoidal_types`, `CategoryTheory.exists_isCoincidingUnitTwoMonoidal`, `CategoryTheory.modTwoMulTwistedDeltaStruct`, `CategoryTheory.isTwoFoldMonoidal_modTwoMulTwistedDelta`, `CategoryTheory.not_isCoincidingUnitTwoMonoidal_modTwoMulTwistedDelta`, `CategoryTheory.exists_not_isCoincidingUnitTwoMonoidal`: Cartesian `Type u` instantiation and nontrivial unit-coproduct counterexample witness on `CategoryTheory.ModTwoMulCat`.

**Literature-linked results**

- *theorem, close match* — Bidirectional equivalence between Balteanu–Fiedorowicz–Schwänzl–Vogt 2-fold monoidal categories and coinciding-unit Aguiar–Mahajan 2-monoidal categories. (4 declarations; Aguiar & Mahajan 2010)

**Sources**: [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Balteanu, Fiedorowicz, Schwänzl & Vogt 2003](https://doi.org/10.1016/s0001-8708(03)00065-3), *Iterated monoidal categories*


