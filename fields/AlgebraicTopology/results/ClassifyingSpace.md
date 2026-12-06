# Classifying Space

Area `PaperLib.AlgebraicTopology.ClassifyingSpace` of DeepMind's PaperLib: 20 modules, 755 public theorems, 238 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AsphericalFactorization` | 9 | Aspherical Cohomology Factorization, Degree Vanishing, and Low-Dimensional Manifold Vanishing |
| `BalancedProduct` | 26 | Balanced-Product Fiber Bundles and Serre Fibrations |
| `BorelRealization` | 77 | Equivariant Fixed-Point Bisets, Borel Realization, and Orbit-Invariant Separation |
| `BorelSection` | 20 | Borel Equivariant Section Lifts, Pullback Factorization, and Mapping-Space Fixed Points |
| `CellPeelLoop` | 5 | Cell-Peeling Loop Compression for Finite Simplicial Sets |
| `Cohomology` | 48 | Low-Degree, Torsion, and Free-Group Singular Cohomology of Classifying Spaces |
| `CyclicTwoPower` | 46 | Cohomology, Cup Squares, Quotient Inflation, and Mod-2 Bocksteins of $C_{2^n}$ and $BC_{2^n}$ |
| `FiniteCyclic` | 15 | Two-Periodic Singular Cohomology of Classifying Spaces of Finite Cyclic Groups |
| `GroupoidHomology/MooreComplex` | 17 | Matui Simplicial Object, Moore Complex, and Étale Groupoid Homology |
| `GroupoidHomology/Pushforward` | 34 | Compactly Supported Fiber-Sum Pushforward and Étale Nerve Local Homeomorphisms |
| `HomotopyQuotient` | 96 | Borel Homotopy Quotients, Structural Identifications, and Homotopy Exact Sequences |
| `InnerConjugation` | 78 | Inner Conjugation and Free Homotopy Triviality on Milnor's Classifying Space |
| `MadsenTillmannSpectrum` | 2 | Zero-th Infinite Loop Spaces of Madsen–Tillmann Spectra |
| `MadsenTillmannThom` | 11 | Madsen–Tillmann Thom Spaces and Shifted Sequential Spectra |
| `MonoidFundamentalGroup` | 21 | Fundamental Group of the Classifying Space of a Monoid (McDuff's Lemma 1) |
| `Retract` | 36 | Group Retracts, Semidirect Products, and Split (Co)Homological Summands of Classifying Spaces |
| `SubgroupCover` | 52 | Intermediate Subgroup Classifying Covers and Geometric Singular Transfer |
| `TangentialStructure` | 15 | Orthogonal Tangential Structures and Stiefel–Borel Base Spaces |
| `TopologicalBorel` | 42 | Topological Borel Quotient Functoriality, Sections, and Cohomology Pullback |
| `TorusSubgroupIsotropy/TorusIsotropyLattice` | 105 | Closed Subgroups, Character-Lattice Duality, and Isotropy Families of Compact Tori |

### Aspherical Cohomology Factorization, Degree Vanishing, and Low-Dimensional Manifold Vanishing

`PaperLib.AlgebraicTopology.ClassifyingSpace.AsphericalFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ClassifyingSpace/AsphericalFactorization.lean) · 9 public theorems · 2 definitions · 680 lines

This module establishes the classifying-space cohomology factorization principle for continuous maps from quotients of simply connected regular covering spaces into manifolds with vanishing higher homotopy groups, deduces topological degree vanishing when the classifying space has trivial real cohomology in the target dimension, and proves real cohomology vanishing above the manifold dimension for classifying spaces of fundamental groups of closed aspherical manifolds. All results are proved unconditionally under standard Lean axioms.

**Main results**

- In `PaperLib.AlgebraicTopology.ClassifyingSpace`:
- `singularCohomologyMap_eq_zero_of_subsingleton_classifyingSpace`: if `p : X → M` is a quotient covering map with `X` connected, locally path-connected, and simply connected, `N` is a connected topological manifold without boundary with `π_k(N) = 0` for all `k ≥ 2`, and `H^n(BΓ; ℝ) = 0`, then `f^* : H^n(N; ℝ) → H^n(M; ℝ)` vanishes for every `f : C(M, N)`.
- `degree_eq_zero_of_subsingleton_classifyingSpace`: under the additional hypothesis that `M` and `N` are compact Hausdorff oriented `n`-manifolds, `oM.degree oN hF f = 0`.
- `subsingleton_classifyingSpace_singularCohomology_of_groupCohomology`, `subsingleton_classifyingSpace_singularCohomology_real_of_groupCohomology`: vanishing of group cohomology `H^n(G, M)` with trivial coefficients implies vanishing of `H^n(BG; M)`.
- `subsingleton_classifyingSpace_singularCohomology_of_gt`, `subsingleton_classifyingSpace_singularCohomology_of_contractible_of_gt`: for any compact Hausdorff `d`-manifold `Q` covered by a quotient covering map from a nonempty weakly contractible (or contractible) space `Y`, `H^m(BG; ℝ) = 0` for every `m > d`.
- `subsingleton_classifyingSpace_singularCohomology_int`, `subsingleton_classifyingSpace_singularCohomology_int_prod_int`, `subsingleton_classifyingSpace_singularCohomology_upperHalfSpace_quotient`: vanishing of `H^m(Bℤ; ℝ)` for `m ≥ 2`, `H^m(B(ℤ × ℤ); ℝ)` for `m ≥ 3`, and `H^m(BΛ₀; ℝ)` for `m ≥ 3` whenever `Λ₀ ≤ Isom(ℍ²)` is torsion-free, properly discontinuous, and cocompact.

**Literature-linked results**

- *theorem, related* — Factorization of real singular cohomology pullback through H^n(BGamma; R) via equivariant universal-cover lifting and the Borel construction, and consequent vanishing of the topological degree for closed oriented n-manifolds. (2 declarations; Hatcher 2002; tom Dieck 2008)
- *theorem, related* — Group-cohomology bridge to singular cohomology of BG, vanishing of H^m(BG; R) above the dimension d of a compact aspherical quotient d-manifold via compactly supported cohomology, and specializations to Z, Z x Z, and cocompact torsion-free hyperbolic surface lattices. (7 declarations; Brown 1982; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*


### Balanced-Product Fiber Bundles and Serre Fibrations

`PaperLib.AlgebraicTopology.ClassifyingSpace.BalancedProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ClassifyingSpace/BalancedProduct.lean) · 26 public theorems · 7 definitions · 621 lines

For a quotient covering map `hq : IsQuotientCoveringMap q G` (`q : E → B`) and a topological space `X` with continuous `G`-translations (`[ContinuousConstSMul G X]`), the balanced product `TauCeti.BalancedProduct G E X` ($E \times_G X$) projects continuously to $B$ via `TauCeti.BalancedProduct.proj X (fun g _ ↦ hq.map_smul g)` ($[e, x] \mapsto q(e)$). This module develops the associated fiber bundle and Serre fibration structure:

1. **Open quotient map and general local-section trivializations**: openness of the diagonal-orbit quotient map $\nu \colon E \times X \to E \times_G X$ (`IsQuotientCoveringMap.isOpenQuotientMap_balancedProductMk`), and for any open $U \subseteq B$ equipped with an arbitrary continuous local section $\sigma \colon U \to E$ of $q$, the explicit `Bundle.Trivialization` (`IsQuotientCoveringMap.balancedProductTrivializationOfSection`) and homeomorphism over $U$ (`IsQuotientCoveringMap.balancedProductSectionHomeomorph`, $U \times X \simeq_{\mathrm{t}} \pi_{q, X}^{-1}(U)$ sending $(u, x) \mapsto [\sigma(u), x]$).
2. **Canonical point-centered charts, Serre fibration property, and fiber homeomorphisms**: specialization to `(hq.isLocalHomeomorph.localInverseAt e₀).source` around $q(e_0)$ (`IsQuotientCoveringMap.balancedProductTrivialization`), local triviality around every base point (`IsQuotientCoveringMap.exists_balancedProductTrivialization`), cubical homotopy lifting (`IsQuotientCoveringMap.hasHomotopyLiftingProperty_balancedProductProj_cube`), membership in `TauCeti.TopCat.serreFibrations` (`IsQuotientCoveringMap.mem_serreFibrations_balancedProductProj`), and the fiber homeomorphism $X \simeq_{\mathrm{t}} \pi_{q, X}^{-1}(\{q(e_0)\})$ (`IsQuotientCoveringMap.balancedProductFiberHomeomorph`).
3. **Nontrivial witness**: integer translation `TauCeti.intTranslationMulAction` ($\mathrm{Multiplicative}\,\mathbb{Z} \curvearrowright \mathbb{R} \to \mathbb{R}/\mathbb{Z}$) yielding a `Nontrivial` balanced-product Serre fibration over `AddCircle (1 : ℝ)` (`IsQuotientCoveringMap.balancedProduct_intTranslation_addCircle_witness`).

**Main declarations**

- `IsQuotientCoveringMap.isOpenQuotientMap_balancedProductMk`
- `IsQuotientCoveringMap.balancedProductTrivializationOfSection`, `IsQuotientCoveringMap.balancedProductSectionHomeomorph`
- `IsQuotientCoveringMap.balancedProductTrivialization`, `IsQuotientCoveringMap.exists_balancedProductTrivialization`, `IsQuotientCoveringMap.hasHomotopyLiftingProperty_balancedProductProj_cube`, `IsQuotientCoveringMap.mem_serreFibrations_balancedProductProj`, `IsQuotientCoveringMap.balancedProductFiberHomeomorph`
- `TauCeti.intTranslationMulAction`, `TauCeti.isQuotientCoveringMap_intTranslation_addCircle`, `TauCeti.fixedPoints_intTranslation_real_eq_empty`, `IsQuotientCoveringMap.nontrivial_balancedProduct`, `IsQuotientCoveringMap.balancedProduct_intTranslation_addCircle_witness`

**Literature-linked results**

- *theorem, close match* — Local-section bundle trivializations and fiber homeomorphisms for balanced products E x_G X over quotient covering maps. (4 declarations; Milnor 1956; tom Dieck 1987; tom Dieck 2008)
- *theorem, close match* — Openness of balanced-product projections, local triviality, Serre fibration property of E x_G X -> B, and weak homotopy equivalence for Serre fibrations with contractible fibers. (5 declarations; Milnor 1956; tom Dieck 2008; Hatcher 2002)

**Sources**: [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*; Hatcher 2002, *Algebraic topology*; [Milnor 1956](https://doi.org/10.2307/1970012), *Construction of Universal Bundles, II*


### Equivariant Fixed-Point Bisets, Borel Realization, and Orbit-Invariant Separation

`PaperLib.AlgebraicTopology.ClassifyingSpace.BorelRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ClassifyingSpace/BorelRealization.lean) · 77 public theorems · 24 definitions · 1,059 lines

For groups $V$ and $G$ and a topological $G$-space $X$, the **Borel fixed-point pair set** $\mathcal{Y}(V, G, X) := \coprod_{\alpha : V \to^* G} \pi_0(X^{\mathrm{im}(\alpha)})$ carries a left $G$-action by conjugation $g \cdot (\alpha, [x]) = (\mathrm{conj}_g \circ \alpha, [g \cdot x])$ commuting with contravariant precomposition along homomorphisms $\varphi : W \to^* V$ (in particular, the right $\mathrm{Aut}(V)$-action). Each pair $(\alpha, [x])$ realizes geometrically as the free homotopy class of $f_{\alpha, x} : BV \to X_{hG}$, $[e]_V \mapsto [E\alpha(e), x]_G$, which is invariant under $G$-conjugation and descends to $G \backslash \mathcal{Y}(V, G, X) \to [BV, X_{hG}]$.

**Main declarations**

- `TauCeti.fixedPointsRangeConjHomeomorph`, `TauCeti.fixedPointsRangePrecompMap`, `TauCeti.BorelFixedPair`, `TauCeti.BorelFixedPair.ofPoint`, `TauCeti.BorelFixedPair.precomp`, `TauCeti.BorelFixedPair.precompHom`, `TauCeti.BorelFixedPair.precompEquiv`, `TauCeti.BorelFixedPairOrbit`, `TauCeti.BorelFixedPairOrbit.precomp`
- `TauCeti.borelFixedPointMap`, `TauCeti.borelFixedPointMapPathHomotopy`, `TauCeti.borelFixedPointMap_homotopic_of_joined`, `TauCeti.borelRealization`, `TauCeti.compRight_homotopyQuotientProj_borelRealization`, `TauCeti.borelRealization_precomp`, `TauCeti.borelFixedPointMapConjEvenShiftHomotopy`, `TauCeti.borelFixedPointMap_conj_homotopic`, `TauCeti.borelRealization_smul`, `TauCeti.borelRealizationOrbit`, `TauCeti.compRight_homotopyQuotientProj_borelRealizationOrbit`, `TauCeti.borelRealizationOrbit_precomp`
- `TauCeti.hkrFixSpace`, `TauCeti.hkrFixSpaceProj`, `TauCeti.isQuotientMap_hkrFixSpaceProj`, `TauCeti.hkrFixSpaceProj_surjective`, `TauCeti.hkrFixSpaceProj_smul`, `TauCeti.hkrFixSpaceZerothHomotopyEquiv`
- `MulAction.invariantFunSubalgebra`, `MulAction.orbitFunAlgEquivInvariantFun`, `MulAction.orbitEvalLinearMap`, `MulAction.orbitEvalLinearMap_injective`, `MulAction.invariantFunEvalLinearMap`, `MulAction.invariantFunEvalLinearMap_injective`
- `TauCeti.instContractibleSpaceClassifyingSpaceOfSubsingleton`, `MonoidHom.one_classifyingSpaceMap_homotopic_const`, `TauCeti.zmod2SwapAction`, `TauCeti.zmod2TrivialAction`, `TauCeti.borelFixedPair_zmod2Swap_witness`, `TauCeti.borelRealizationOrbit_zmod2Trivial_witness`, `MulAction.not_injective_orbitEvalLinearMap_empty`

**Literature-linked results**

- *theorem, close match* — Definitions of Borel fixed-point pairs (alpha : V -> G, [x] in pi_0(X^{im(alpha)})), conjugation orbits, Borel realization maps BV -> X_{hG}, and G-invariant function subalgebras. (7 declarations; Lannes 1992; Quillen 1971; tom Dieck 1987)
- *theorem, close match* — Path-component and G-conjugation homotopy invariance of Borel fixed-point maps BV -> X_{hG}, contravariant naturality on conjugation orbits, and point-separation of G-orbits by invariant functions. (6 declarations; Lannes 1992; Quillen 1971; tom Dieck 1987)

**Sources**: [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*; [May 1999](https://openalex.org/W2129539457), *A Concise Course in Algebraic Topology*; [Lannes 1992](https://doi.org/10.1007/bf02699494), *Sur les espaces fonctionnels dont la source est le classifiant d'un p-groupe abélien élémentaire*; [Quillen 1971](https://doi.org/10.2307/1970770), *The Spectrum of an Equivariant Cohomology Ring: I*


### Borel Equivariant Section Lifts, Pullback Factorization, and Mapping-Space Fixed Points

`PaperLib.AlgebraicTopology.ClassifyingSpace.BorelSection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ClassifyingSpace/BorelSection.lean) · 20 public theorems · 2 definitions · 577 lines

For a group homomorphism $\varphi : G \to^* H$, a $\varphi$-equivariant continuous map $f : C(X, Y)$, and a $G$-fixed point $x_0 \in X^G$, composing the induced Borel map $f_{h\varphi} : X_{hG} \to Y_{hH}$ with the fixed-point section $s_{x_0} : BG \to X_{hG}$ produces a continuous lift `PaperLib.AlgebraicTopology.ClassifyingSpace.homotopyQuotientFixedLift` of $B\varphi : BG \to BH$ along $p_{H, Y} : Y_{hH} \to BH$.

**Main definitions**

- `PaperLib.AlgebraicTopology.ClassifyingSpace.homotopyQuotientFixedLift`: the Borel equivariant section lift $f_{h\varphi} \circ s_{x_0} \colon BG \to Y_{hH}$.

**Main results**

- `PaperLib.AlgebraicTopology.ClassifyingSpace.homotopyQuotientFixedLift_def`, `PaperLib.AlgebraicTopology.ClassifyingSpace.homotopyQuotientFixedLift_apply`, `PaperLib.AlgebraicTopology.ClassifyingSpace.homotopyQuotientFixedLift_proj`, `PaperLib.AlgebraicTopology.ClassifyingSpace.homotopyQuotientFixedLift_basepoint`, `PaperLib.AlgebraicTopology.ClassifyingSpace.homotopyQuotientProj_fixedLift`, `PaperLib.AlgebraicTopology.ClassifyingSpace.homotopyQuotientProj_comp_fixedLift`
- `PaperLib.AlgebraicTopology.ClassifyingSpace.singularCohomologyRingMap_injective_of_degreewise`, `PaperLib.AlgebraicTopology.ClassifyingSpace.singularCohomologyRingMap_surjective_of_degreewise`, `PaperLib.AlgebraicTopology.ClassifyingSpace.singularCohomologyRingMap_bijective_of_degreewise`
- `PaperLib.AlgebraicTopology.ClassifyingSpace.singularCohomologyMap_homotopicLift_comp_proj`, `PaperLib.AlgebraicTopology.ClassifyingSpace.singularCohomologyMap_fixedLift_comp_proj`, `PaperLib.AlgebraicTopology.ClassifyingSpace.singularCohomologyRingMap_homotopicLift_comp_proj`, `PaperLib.AlgebraicTopology.ClassifyingSpace.singularCohomologyRingMap_fixedLift_comp_proj`
- `PaperLib.AlgebraicTopology.ClassifyingSpace.singularCohomologyMap_eq_comp_of_homotopic`, `PaperLib.AlgebraicTopology.ClassifyingSpace.singularCohomologyRingMap_eq_comp_of_homotopic`, `PaperLib.AlgebraicTopology.ClassifyingSpace.singularCohomologyMap_ne_zero_of_homotopicLift`, `PaperLib.AlgebraicTopology.ClassifyingSpace.singularCohomologyMap_ne_zero_of_fixedLift`, `PaperLib.AlgebraicTopology.ClassifyingSpace.singularCohomologyRingMap_ne_zero_of_homotopicLift`, `PaperLib.AlgebraicTopology.ClassifyingSpace.singularCohomologyRingMap_ne_zero_of_fixedLift`
- `PaperLib.AlgebraicTopology.ClassifyingSpace.const_mem_fixedPoints_of_precomp`

**Sources**: Hatcher 2002, *Algebraic topology*


### Cell-Peeling Loop Compression for Finite Simplicial Sets

`PaperLib.AlgebraicTopology.ClassifyingSpace.CellPeelLoop` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ClassifyingSpace/CellPeelLoop.lean) · 5 public theorems · 2 definitions · 380 lines

This module proves that peeling a maximal nondegenerate cell of dimension $d \ge 2$ from a finite simplicial set $B$ (`SSet.MaxCellPeel B (k + 2)`) induces a surjection on $\pi_1$: every loop in $|B|$ based at a point in the subcomplex $|P.\mathrm{sub}|$ is homotopic rel endpoints to a loop entirely contained in $|P.\mathrm{sub}|$.

**Main declarations**

- `SSet.simplexInt`: open interior of `StdSimplex ℝ (Fin (m + 2))`.
- `SSet.mem_simplexInt_iff`: characterization via nonvanishing barycentric coordinates.
- `SSet.isSimplyConnected_simplexInt`, `SSet.isPathConnected_simplexInt_sdiff`.
- `SSet.MaxCellPeel.exists_loop_in_sub`: loop compression into `|P.sub|` for `d = k + 2 ≥ 2`.

**Literature-linked results**

- *theorem, close match* — Open interior of the geometric standard d-simplex. (1 declaration; Goerss & Jardine 2009; Hatcher 2002)
- *theorem, close match* — Cellular pi_1 surjectivity under attaching/peeling d-cells of dimension d >= 2 via barycenter avoidance and radial simplex retraction. (3 declarations; Hatcher 2002; McDuff 1979; Goerss & Jardine 2009)

**Sources**: Hatcher 2002, *Algebraic topology*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [McDuff 1979](https://doi.org/10.1016/0040-9383(79)90022-3), *On the classifying spaces of discrete monoids*


### Low-Degree, Torsion, and Free-Group Singular Cohomology of Classifying Spaces

`PaperLib.AlgebraicTopology.ClassifyingSpace.Cohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ClassifyingSpace/Cohomology.lean) · 48 public theorems · 10 definitions · 960 lines

Building on the universal-covering comparison `H^n(BG; M) ≅ H^n(G, M)` (`TauCeti.classifyingSpaceSingularCohomologyIsoGroupCohomology`) and its local-coefficient extension `H^n(BG; A, N) ≅ H^n(G, \mathrm{Hom}_k(A, N))` (`TauCeti.classifyingSpaceTwistedCohomologyIsoGroupCohomology`), this module establishes explicit low-degree computations, functoriality formulas, finite-group annihilation bounds, and higher-degree free-group vanishing theorems for Milnor's classifying space `classifyingSpace G`:

1. **Degrees zero and one (`H^0(BG; M)` and `H^1(BG; M)`)**:
- In degree zero, `TauCeti.classifyingSpaceSingularCohomologyZeroLinearEquiv` identifies `H^0(BG; M) ≃ₗ[k] M`, natural in group homomorphisms `φ : G →* H` (where `(Bφ)^*` acts as the identity on `M`) and in `k`-linear coefficient homomorphisms `f : M →ₗ[k] N`.
- In degree one, `TauCeti.classifyingSpaceSingularCohomologyOneLinearEquiv` and `TauCeti.classifyingSpaceSingularCohomologyOneAddEquiv` identify `H^1(BG; M)` with the homomorphism module `Additive G →+ M`, while `TauCeti.classifyingSpaceSingularCohomologyOneAbelianizationLinearEquiv` and `TauCeti.classifyingSpaceSingularCohomologyOneAbelianizationAddEquiv` factor this identification through the abelianization `Additive (Abelianization G) →+ M`, natural in both `φ : G →* H` (precomposition with `φ.toAdditive` / `(Abelianization.map φ).toAdditive`) and `f : M →ₗ[k] N` (postcomposition with `f.toAddMonoidHom`).
- Consequently, `H^1(BG; M)` vanishes whenever `Abelianization G` is trivial (perfect groups) or whenever every element of `G` has finite order (in particular when `G` is finite) and `M` has no additive torsion (`[IsAddTorsionFree M]`).
2. **Finite-group annihilation, invertible-order vanishing, and free groups**:
- For a finite group `G`, multiplication by `Nat.card G` annihilates every positive-degree class both in untwisted singular cohomology `H^{n+1}(BG; M)` and in local-coefficient cohomology `H^{n+1}(BG; A, N)`. When scalar multiplication by `Nat.card G` is bijective on the target module (in particular when `(Nat.card G : k)` is a unit in `k`), these positive-degree cohomology groups vanish.
- For a free group `FreeGroup S` on any generating type `S : Type u`, evaluation on generators identifies `H^1(B(FreeGroup S); M) ≃ₗ[k] (S → M)` (`TauCeti.classifyingSpaceFreeGroupSingularCohomologyOneLinearEquiv`), while for every degree `n ≥ 2` and every representation `A : Rep.{u} k (FreeGroup S)`, `H^n(FreeGroup S, A)` vanishes (`TauCeti.isZero_groupCohomology_freeGroup`) via semidirect splitting of `Rep.splittingModule` in degree `2` and upward dimension shifting (`TauCeti.groupCohomology.dimensionShiftUpIso`). Consequently, both `H^n(B(FreeGroup S); A, N)` (`TauCeti.isZero_classifyingSpace_twistedCohomology_freeGroup`) and `H^n(B(FreeGroup S); M)` (`TauCeti.isZero_classifyingSpace_singularCohomology_freeGroup`) vanish for all `n ≥ 2` in full universe generality `u`.

**Main declarations**

- `TauCeti.classifyingSpaceSingularCohomologyZeroLinearEquiv`: `H^0(BG; M) ≃ₗ[k] M`, with `MonoidHom.classifyingSpaceSingularCohomologyZeroLinearEquiv_map` and `TauCeti.classifyingSpaceSingularCohomologyZeroLinearEquiv_naturality`.
- `TauCeti.classifyingSpaceSingularCohomologyOneLinearEquiv`, `TauCeti.classifyingSpaceSingularCohomologyOneAddEquiv`, `TauCeti.classifyingSpaceSingularCohomologyOneAbelianizationLinearEquiv`, `TauCeti.classifyingSpaceSingularCohomologyOneAbelianizationAddEquiv`: degree-one identifications `H^1(BG; M) ≃ₗ[k] (Additive G →+ M) ≃ₗ[k] (Additive (Abelianization G) →+ M)` and their group/coefficient naturality laws.
- `TauCeti.isZero_classifyingSpace_singularCohomology_one_of_perfect`, `TauCeti.isZero_classifyingSpace_singularCohomology_one_of_isOfFinOrder`, `TauCeti.isZero_classifyingSpace_singularCohomology_one_of_finite`: degree-one vanishing for perfect, torsion, and finite groups.
- `TauCeti.natCard_nsmul_classifyingSpace_singularCohomology_eq_zero`, `TauCeti.natCard_nsmul_classifyingSpace_twistedCohomology_eq_zero`, `TauCeti.subsingleton_classifyingSpace_singularCohomology_of_bijective_nsmul`, `TauCeti.subsingleton_classifyingSpace_singularCohomology_of_isUnit_natCard`, `TauCeti.subsingleton_classifyingSpace_twistedCohomology_of_bijective_nsmul`, `TauCeti.subsingleton_classifyingSpace_twistedCohomology_of_isUnit_natCard`: finite-group annihilation and invertible-order vanishing in untwisted and local-coefficient cohomology.
- `TauCeti.classifyingSpaceFreeGroupSingularCohomologyOneLinearEquiv`, `TauCeti.isZero_groupCohomology_freeGroup`, `TauCeti.subsingleton_groupCohomology_freeGroup`, `TauCeti.isZero_classifyingSpace_twistedCohomology_freeGroup`, `TauCeti.subsingleton_classifyingSpace_twistedCohomology_freeGroup`, `TauCeti.isZero_classifyingSpace_singularCohomology_freeGroup`, `TauCeti.subsingleton_classifyingSpace_singularCohomology_freeGroup`, `TauCeti.isZero_groupCohomology_freeGroup_trivial`, `TauCeti.subsingleton_groupCohomology_freeGroup_trivial`: cohomology of `FreeGroup S` and `B(FreeGroup S)` in degree `1` and degrees `n ≥ 2`.
- `TauCeti.nontrivial_classifyingSpace_singularCohomology_one_freeGroup_fin_two`, `TauCeti.isZero_classifyingSpace_singularCohomology_two_freeGroup_fin_two`: concrete separation and non-vacuity witnesses on `FreeGroup (Fin 2)`.

**Literature-linked results**

- *theorem, exact match* — Canonical k-linear identifications of H^0(BG; M) with M, H^1(BG; M) with Hom(G^{ab}, M), and H^1(BF_S; M) with functions S -> M. (4 declarations; Brown 1982; Hatcher 2002)
- *theorem, exact match* — Vanishing of H^1(BG; M) for perfect groups, annihilation of positive-degree (twisted) cohomology of BG by |G| for finite G, and vanishing of H^n(BF; M) for n >= 2 on free groups. (5 declarations; Brown 1982; Weibel 1994; Hatcher 2002)

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; Hatcher 2002, *Algebraic topology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Cohomology, Cup Squares, Quotient Inflation, and Mod-2 Bocksteins of $C_{2^n}$ and $BC_{2^n}$

`PaperLib.AlgebraicTopology.ClassifyingSpace.CyclicTwoPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ClassifyingSpace/CyclicTwoPower.lean) · 46 public theorems · 13 definitions · 1,013 lines

This module specializes the two-periodic cohomology of finite cyclic groups, the group-cohomology cup product, and the singular Bockstein long exact sequence to cyclic $2$-power groups `C_{2^n} = Multiplicative (ZMod (2 ^ n))` and their Milnor classifying spaces `BC_{2^n}` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Canonical generators (`Section 1`)**: `cyclicTwoPowGen n = Multiplicative.ofAdd 1` generates `Multiplicative (ZMod (2 ^ n))`, giving explicit nonzero generators `PaperLib.AlgebraicTopology.cyclicTwoPowGenOne n hn` in `H^1(C_{2^n}, ZMod 2)` and `PaperLib.AlgebraicTopology.cyclicTwoPowGenTwo n hn` in `H^2(C_{2^n}, ZMod 2)` for `1 ≤ n`, together with their classifying-space counterparts `PaperLib.AlgebraicTopology.classifyingSpaceTwoPowGenOne n hn` and `PaperLib.AlgebraicTopology.classifyingSpaceTwoPowGenTwo n hn` in `H^1(BC_{2^n}; ZMod 2)` and `H^2(BC_{2^n}; ZMod 2)`.
2. **Mod-2 cup-square dichotomy (`Section 2`)**: Expressing `cyclicTwoPowGenOne` via the partial norm `1`-cocycle `x ↦ ((Multiplicative.toAdd x).val : ZMod 2)` and its cup square via `PaperLib.AlgebraicTopology.cyclicTwoPowCupSquareCocycle`, we show `u ⌣ u = 0` for `n ≥ 2` (cobounded by the halving `1`-cochain `x ↦ ((cyclicLog _ _ x / 2 : ℕ) : ZMod 2)`) while `u ⌣ u = cyclicTwoPowGenTwo 1` (and hence `u ⌣ u ≠ 0`) at `n = 1`, yielding the equivalence `PaperLib.AlgebraicTopology.trivialCup_cyclicTwoPowGenOne_self_eq_zero_iff`.
3. **Quotient inflation maps (`Section 3`)**: For `k ≤ n`, the quotient surjection `PaperLib.AlgebraicTopology.cyclicTwoPowQuotHom hkn : C_{2^n} ↠ C_{2^k}` preserves `cyclicTwoPowGenOne` in degree `1`, while for `k < n` the degree-`2` pullback map vanishes identically on `H^2(C_{2^k}, ZMod 2)` and on `H^2(BC_{2^k}; ZMod 2)`.
4. **Mod-2 Bockstein sequence (`Section 4`)**: Constructing the short exact sequence `PaperLib.AlgebraicTopology.zmodTwoFourShortComplex` (`0 → ZMod 2 → ZMod 4 → ZMod 2 → 0`) in `ModuleCat.{0} ℤ` (`PaperLib.AlgebraicTopology.shortExact_zmodTwoFourShortComplex`), we identify `H^2(C_{2^n}, ZMod 4) ≃ₗ[ℤ] ZMod 4` and `H^2(BC_{2^n}; ZMod 4) ≃ₗ[ℤ] ZMod 4` for `n ≥ 2` (contrasting with `≃ₗ[ℤ] ZMod 2` at `n = 1`), prove that `β : H^1(BC_{2^n}; ZMod 2) → H^2(BC_{2^n}; ZMod 2)` vanishes for `n ≥ 2` while being nonzero at `n = 1`, and prove surjectivity (`Epi`) of `g_* : H^2(BC_{2^n}; ZMod 4) → H^2(BC_{2^n}; ZMod 2)` and consequent vanishing of `β : H^2(BC_{2^n}; ZMod 2) → H^3(BC_{2^n}; ZMod 2)` for all `n ≥ 0`.

**Main definitions**

- `PaperLib.AlgebraicTopology.cyclicTwoPowGen`, `PaperLib.AlgebraicTopology.cyclicTwoPowGenOne`, `PaperLib.AlgebraicTopology.cyclicTwoPowGenTwo`, `PaperLib.AlgebraicTopology.classifyingSpaceTwoPowGenOne`, `PaperLib.AlgebraicTopology.classifyingSpaceTwoPowGenTwo`.
- `PaperLib.AlgebraicTopology.cyclicTwoPowGenOneCocycle`, `PaperLib.AlgebraicTopology.cyclicTwoPowCupSquareCocycle`.
- `PaperLib.AlgebraicTopology.cyclicTwoPowQuotHom`.
- `PaperLib.AlgebraicTopology.zmodTwoFourShortComplex`, `PaperLib.AlgebraicTopology.groupCohomologyCyclicTwoPowZMod4Two`, `PaperLib.AlgebraicTopology.classifyingSpaceSingularCohomologyCyclicTwoPowZMod4Two`, `PaperLib.AlgebraicTopology.groupCohomologyCyclicTwoZMod4Two`.

**Main results**

- `PaperLib.AlgebraicTopology.forall_mem_zpowers_cyclicTwoPowGen`, `PaperLib.AlgebraicTopology.cyclicTwoPowGenOne_ne_zero`, `PaperLib.AlgebraicTopology.cyclicTwoPowGenTwo_ne_zero`, `PaperLib.AlgebraicTopology.classifyingSpaceTwoPowGenOne_ne_zero`, `PaperLib.AlgebraicTopology.classifyingSpaceTwoPowGenTwo_ne_zero`.
- `PaperLib.AlgebraicTopology.trivialCup_cyclicTwoPowGenOne_self_eq_H2Pi`, `PaperLib.AlgebraicTopology.trivialCup_cyclicTwoPowGenOne_self_eq_zero_of_two_le`, `PaperLib.AlgebraicTopology.trivialCup_cyclicTwoPowGenOne_self_eq_genTwo_of_eq_one`, `PaperLib.AlgebraicTopology.trivialCup_cyclicTwoPowGenOne_self_eq_zero_iff`.
- `PaperLib.AlgebraicTopology.map_cyclicTwoPowQuotHom_genOne`, `PaperLib.AlgebraicTopology.map_cyclicTwoPowQuotHom_two_eq_zero`, `PaperLib.AlgebraicTopology.singularCohomologyMap_cyclicTwoPowQuotHom_genOne`, `PaperLib.AlgebraicTopology.singularCohomologyMap_cyclicTwoPowQuotHom_two_eq_zero`.
- `PaperLib.AlgebraicTopology.shortExact_zmodTwoFourShortComplex`, `PaperLib.AlgebraicTopology.epi_singularCohomology_zmodTwoFourShortComplex_g_two`, `PaperLib.AlgebraicTopology.singularCohomologyBockstein_cyclicTwoPow_one_two_eq_zero`, `PaperLib.AlgebraicTopology.singularCohomologyBockstein_cyclicTwo_one_two_ne_zero`, `PaperLib.AlgebraicTopology.singularCohomologyBockstein_cyclicTwoPow_two_three_eq_zero`.

**Literature-linked results**

- *theorem, exact match* — Canonical degree-1 and degree-2 mod-2 cohomology generators of C_{2^n} and BC_{2^n}, 2-power quotient homomorphisms, and the short exact coefficient sequence 0 -> Z/2 -> Z/4 -> Z/2 -> 0. (7 declarations; Adem & Milgram 1994; Brown 1982)
- *theorem, exact match* — Mod-2 cup-square dichotomy on H^1(C_{2^n}; F_2) (vanishing iff n >= 2), degree-2 annihilation under proper 2-power quotient inflation, and degree-1->2 mod-2 Bockstein dichotomy between BC_2 and BC_{2^n} (n >= 2). (7 declarations; Adem & Milgram 1994; Brown 1982; Hatcher 2002)

**Sources**: [Adem & Milgram 1994](https://doi.org/10.1007/978-3-662-06282-1), *Cohomology of Finite Groups*; [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; Hatcher 2002, *Algebraic topology*


### Two-Periodic Singular Cohomology of Classifying Spaces of Finite Cyclic Groups

`PaperLib.AlgebraicTopology.ClassifyingSpace.FiniteCyclic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ClassifyingSpace/FiniteCyclic.lean) · 15 public theorems · 7 definitions · 408 lines

Mirroring `TauCeti.RepresentationTheory.Homological.GroupHomology.FiniteCyclic` and `TauCeti.AlgebraicTopology.ClassifyingSpace.FiniteCyclic` with reversed degree parity, this module computes the two-periodic group cohomology and singular classifying-space cohomology of finite cyclic groups with trivial coefficients:

1. **Two-periodic group cohomology (`Rep.FiniteCyclicGroup`)**: For a finite cyclic group `G` generated by `g` and trivial coefficients `M` over a commutative ring `k`:
- `Rep.FiniteCyclicGroup.groupCohomologyTrivialLinearEquivOdd`: `H^i(G, M) ≃ₗ[k] M[|G|]` (`Submodule.torsionBy k M (Nat.card G : k)`) for odd `i`.
- `Rep.FiniteCyclicGroup.groupCohomologyTrivialLinearEquivEven`: `H^i(G, M) ≃ₗ[k] M / |G| M` (`QuotSMulTop (Nat.card G : k) M`) for positive even `i`.
- `Rep.FiniteCyclicGroup.groupCohomologyTrivialIntLinearEquivEven`: `H^i(G, ℤ) ≃ₗ[ℤ] ZMod |G|` for positive even `i`, while `Rep.FiniteCyclicGroup.subsingleton_groupCohomology_trivial_of_odd` and `Rep.FiniteCyclicGroup.subsingleton_groupCohomology_trivial_int_of_odd` give generator-free odd-degree vanishing when `(Nat.card G : k)` is regular on `M` (in particular for `M = ℤ`).
2. **Classifying-space singular cohomology (`TauCeti`)**: Transporting along `TauCeti.classifyingSpaceSingularCohomologyIsoGroupCohomology` gives `TauCeti.classifyingSpaceSingularCohomologyLinearEquivOdd`, `TauCeti.classifyingSpaceSingularCohomologyLinearEquivEven`, `TauCeti.classifyingSpaceSingularCohomologyIntLinearEquivEven`, odd-degree vanishing (`TauCeti.subsingleton_classifyingSpace_singularCohomology_of_odd`, `TauCeti.subsingleton_classifyingSpace_singularCohomology_int_of_odd`), and `[Nontrivial]` parity-separation witnesses on `classifyingSpace ℤˣ` ($\mathbb{R}\mathrm{P}^\infty$).

**Main declarations**

- `Rep.FiniteCyclicGroup.groupCohomologyTrivialLinearEquivOdd`, `Rep.FiniteCyclicGroup.groupCohomologyTrivialLinearEquivEven`, `Rep.FiniteCyclicGroup.groupCohomologyTrivialIntLinearEquivEven`, `Rep.FiniteCyclicGroup.subsingleton_groupCohomology_trivial_of_odd`, `Rep.FiniteCyclicGroup.subsingleton_groupCohomology_trivial_int_of_odd`.
- `TauCeti.classifyingSpaceSingularCohomologyLinearEquivOdd`, `TauCeti.classifyingSpaceSingularCohomologyLinearEquivEven`, `TauCeti.classifyingSpaceSingularCohomologyIntLinearEquivEven`, `TauCeti.subsingleton_classifyingSpace_singularCohomology_of_odd`, `TauCeti.subsingleton_classifyingSpace_singularCohomology_int_of_odd`.
- `TauCeti.nontrivial_classifyingSpace_singularCohomology_two_units_int`, `TauCeti.subsingleton_classifyingSpace_singularCohomology_one_units_int`.

**Literature-linked results**

- *theorem, exact match* — Two-periodic k-linear isomorphisms identifying odd-degree cohomology of a finite cyclic group G (and BG) with M[|G|] and positive even-degree cohomology with M / |G|M (in particular Z/|G|Z for M = Z). (6 declarations; Brown 1982; Weibel 1994; Cartan & Eilenberg 1956)
- *theorem, exact match* — Odd-degree integral cohomology vanishing H^{2m+1}(BG; Z) = 0 for finite cyclic groups G and nontriviality of H^2(B(Z^x); Z) ≅ Z/2Z. (5 declarations; Brown 1982; Weibel 1994)

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; Hatcher 2002, *Algebraic topology*; [Cartan & Eilenberg 1956](https://doi.org/10.1515/9781400883844), *Homological Algebra*


### Matui Simplicial Object, Moore Complex, and Étale Groupoid Homology

`PaperLib.AlgebraicTopology.ClassifyingSpace.GroupoidHomology.MooreComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ClassifyingSpace/GroupoidHomology/MooreComplex.lean) · 17 public theorems · 8 definitions · 681 lines

Covariant Matui simplicial abelian groups, alternating face-map (Moore) chain complexes, and Matui groupoid homology for Hausdorff étale topological categories and groupoids, together with unit groupoid computations and explicit nontrivial witnesses:

1. **Matui simplicial object, Moore complex, and homology**: for any étale topological category `C` with Hausdorff total-arrow space `Quiver.Total C` and any discrete topological abelian group `M`, `PaperLib.AlgebraicTopology.matuiSimplicialObj C M` is the covariant simplicial object in `AddCommGrpCat` sending `[n]` to `C_c((TauCeti.topologicalNerve C) _⦋n⦌, M)` and simplicial operators to `PaperLib.CompactlySupportedContinuousMap.pushforwardHom`. Its alternating face-map complex is `PaperLib.AlgebraicTopology.matuiMooreComplex C M`, and its `n`-th homology is `PaperLib.AlgebraicTopology.matuiHomology C M n`.
2. **Unit groupoid vanishing and degree-zero computation**: for any Hausdorff space `X`, `PaperLib.UnitGroupoid.topologicalNerveIsoConst X` identifies `TauCeti.topologicalNerve (Discrete X)` with the constant simplicial space on `X`, inducing isomorphisms `PaperLib.AlgebraicTopology.matuiSimplicialObjUnitGroupoidIsoConst` and `PaperLib.AlgebraicTopology.matuiMooreComplexUnitGroupoidIsoAlternatingConst`. Consequently, `PaperLib.AlgebraicTopology.matuiHomology (Discrete X) M 0` is isomorphic to `C_c(X, M)` (and `C(X, M)` when `X` is compact), while `PaperLib.AlgebraicTopology.isZero_matuiHomology_unitGroupoid` shows `H_n(\mathrm{Discrete}\;X; M) = 0` for all `n ≠ 0`.
3. **Positive and negative witnesses**: `PaperLib.AlgebraicTopology.exists_nontrivial_matuiHomology_discrete_bool` certifies `Nontrivial (matuiHomology (Discrete Bool) ℤ 0)` alongside higher-degree vanishing, whereas `PaperLib.AlgebraicTopology.nontrivial_matuiHomology_one_singleObj_zmod_two` proves that `matuiHomology (SingleObj (Multiplicative (ZMod 2))) ℤ 1` is nonzero via the parity functional on the indicator `1`-cycle at `1 ∈ ℤ/2ℤ`.

**Main declarations**

- `PaperLib.AlgebraicTopology.matuiSimplicialObj`, `PaperLib.AlgebraicTopology.matuiSimplicialObj_obj`, `PaperLib.AlgebraicTopology.matuiSimplicialObj_map`, `PaperLib.AlgebraicTopology.matuiSimplicialObj_map_apply`, `PaperLib.AlgebraicTopology.matuiSimplicialObj_δ`.
- `PaperLib.AlgebraicTopology.matuiMooreComplex`, `PaperLib.AlgebraicTopology.matuiMooreComplex_def`, `PaperLib.AlgebraicTopology.matuiHomology`, `PaperLib.AlgebraicTopology.matuiHomology_def`.
- `PaperLib.UnitGroupoid.instT2SpaceTotal`, `PaperLib.UnitGroupoid.topologicalNerveIsoConst`, `PaperLib.UnitGroupoid.topologicalNerveIsoConst_def`, `PaperLib.UnitGroupoid.topologicalNerveIsoConst_hom_app_apply`, `PaperLib.UnitGroupoid.topologicalNerveIsoConst_inv_app_apply`.
- `PaperLib.OneObjectGroupoid.instT2SpaceTotal`.
- `PaperLib.AlgebraicTopology.matuiSimplicialObjUnitGroupoidIsoConst`, `PaperLib.AlgebraicTopology.matuiSimplicialObjUnitGroupoidIsoConst_hom_app_apply`, `PaperLib.AlgebraicTopology.matuiSimplicialObjUnitGroupoidIsoConst_inv_app_apply`, `PaperLib.AlgebraicTopology.matuiMooreComplexUnitGroupoidIsoAlternatingConst`, `PaperLib.AlgebraicTopology.matuiMooreComplexUnitGroupoidIsoAlternatingConst_def`, `PaperLib.AlgebraicTopology.matuiHomologyZeroIsoUnitGroupoid`, `PaperLib.AlgebraicTopology.matuiHomologyZeroIsoUnitGroupoid_def`, `PaperLib.AlgebraicTopology.matuiHomologyZeroIsoUnitGroupoidCompact`, `PaperLib.AlgebraicTopology.matuiHomologyZeroIsoUnitGroupoidCompact_def`, `PaperLib.AlgebraicTopology.isZero_matuiHomology_unitGroupoid`.
- `PaperLib.AlgebraicTopology.exists_nontrivial_matuiHomology_discrete_bool`, `PaperLib.AlgebraicTopology.nontrivial_matuiHomology_one_singleObj_zmod_two`.

**Literature-linked results**

- *theorem, close match* — Simplicial face pushforward compatibility, collapse of `H_n(UnitGroupoid X; M)` to `C_c(X, M)` in degree `0` and `0` in degrees `n ≥ 1`, and connection to group homology `H_1(ℤ/2ℤ; ℤ/2ℤ) ≠ 0`. (19 declarations; Matui 2011; Crainic & Moerdijk 2000)

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in geometry and logic: A first introduction to topos theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Matui 2011](https://doi.org/10.1112/plms/pdr029), *Homology and topological full groups of étale groupoids on totally disconnected spaces*; [Crainic & Moerdijk 2000](https://doi.org/10.1515/crll.2000.029), *A homology theory for étale groupoids*


### Compactly Supported Fiber-Sum Pushforward and Étale Nerve Local Homeomorphisms

`PaperLib.AlgebraicTopology.ClassifyingSpace.GroupoidHomology.Pushforward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ClassifyingSpace/GroupoidHomology/Pushforward.lean) · 34 public theorems · 4 definitions · 888 lines

Foundations of covariant fiber-sum pushforwards on compactly supported discrete-valued functions and local-homeomorphism permanence on topological nerves of étale categories:

1. **Pullback local-homeomorphism permanence**: `PaperLib.IsLocalHomeomorph.pullback_fst` and `PaperLib.IsLocalHomeomorph.pullback_map_snd` show that fiber-product projections and base-changed maps along local homeomorphisms remain local homeomorphisms without separation hypotheses.
2. **Discrete-target compactly supported functions and pushforward**: for a discrete topological additive commutative monoid `M`, every `f : C_c(Y, M)` is locally constant with closed compact support (`PaperLib.CompactlySupportedContinuousMap.isLocallyConstant`, `tsupport_eq_support`, `isCompact_support`, `locallyConstantEquiv`). For any local homeomorphism `p : Y → Z` between Hausdorff spaces, `PaperLib.CompactlySupportedContinuousMap.pushforward hp f : C_c(Z, M)` and `PaperLib.CompactlySupportedContinuousMap.pushforwardHom hp : C_c(Y, M) →+ C_c(Z, M)` sum over fibers without local compactness assumptions on `Y` or `Z`, satisfying `pushforward_id`, `pushforward_comp`, `pushforward_homeomorph`, and linearity laws.
3. **Hausdorffness and local homeomorphisms of étale topological nerves**: `PaperLib.CategoryTheory.ComposableArrows.instT2Space` transfers `T2Space` from `Quiver.Total C` to every simplex space `ComposableArrows C n` of `TauCeti.topologicalNerve C`. For any étale topological category `C`, every vertex evaluation `F ↦ F.obj k` and every simplicial operator `(TauCeti.topologicalNerve C).map f.op` (including all faces `δ i` and degeneracies `σ i`, the latter being open embeddings) is a local homeomorphism.
4. **Nontrivial witnesses**: explicit positive and sharpness witnesses for `pullback_map_snd`, `pushforwardHom`, the étale `ℤˣ`-action groupoid on `ℝ`, and the non-étale pair groupoid `Codiscrete ℝ`.

**Main declarations**

- `PaperLib.IsLocalHomeomorph.pullback_fst`, `PaperLib.IsLocalHomeomorph.pullback_map_snd`.
- `PaperLib.CompactlySupportedContinuousMap.isLocallyConstant`, `PaperLib.CompactlySupportedContinuousMap.tsupport_eq_support`, `PaperLib.CompactlySupportedContinuousMap.isCompact_support`, `PaperLib.CompactlySupportedContinuousMap.locallyConstantEquiv`, `PaperLib.CompactlySupportedContinuousMap.pushforward`, `PaperLib.CompactlySupportedContinuousMap.pushforward_id`, `PaperLib.CompactlySupportedContinuousMap.pushforward_comp`, `PaperLib.CompactlySupportedContinuousMap.pushforwardHom`.
- `PaperLib.CategoryTheory.ComposableArrows.instT2Space`, `PaperLib.CategoryTheory.ComposableArrows.isLocalHomeomorph_obj`, `PaperLib.CategoryTheory.SimplicialObject.instT2SpaceTopologicalNerve`, `PaperLib.CategoryTheory.SimplicialObject.isLocalHomeomorph_topologicalNerve_map`, `PaperLib.CategoryTheory.SimplicialObject.isLocalHomeomorph_topologicalNerve_δ`, `PaperLib.CategoryTheory.SimplicialObject.isLocalHomeomorph_topologicalNerve_σ`, `PaperLib.CategoryTheory.SimplicialObject.isOpenEmbedding_topologicalNerve_σ`.
- `PaperLib.AlgebraicTopology.exists_pullback_map_snd_not_injective`, `PaperLib.AlgebraicTopology.exists_nontrivial_pushforwardHom_Icc`, `PaperLib.AlgebraicTopology.exists_nontrivial_etale_actionGroupoid_nerve`, `PaperLib.AlgebraicTopology.not_isLocalHomeomorph_topologicalNerve_codiscrete_real_δ_zero`.

**Literature-linked results**

- *theorem, close match* — Finiteness of compactly supported fibers of Hausdorff local homeomorphisms, functoriality `(π' ∘ π)_! = π'_! ∘ π_!`, and local-homeomorphism property of all simplicial nerve maps `B_q C → B_p C` for Hausdorff étale categories. (36 declarations; Crainic & Moerdijk 2000; Matui 2011)

**Sources**: [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in geometry and logic: A first introduction to topos theory*; [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Crainic & Moerdijk 2000](https://doi.org/10.1515/crll.2000.029), *A homology theory for étale groupoids*; [Matui 2011](https://doi.org/10.1112/plms/pdr029), *Homology and topological full groups of étale groupoids on totally disconnected spaces*


### Borel Homotopy Quotients, Structural Identifications, and Homotopy Exact Sequences

`PaperLib.AlgebraicTopology.ClassifyingSpace.HomotopyQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ClassifyingSpace/HomotopyQuotient.lean) · 96 public theorems · 18 definitions · 1,147 lines

For a group $G$ and a $G$-space $X$, the Borel homotopy quotient $X_{hG} := EG \times_G X$ is the balanced product of `TauCeti.universalGSpace G` with $X$. Building on `PaperLib.AlgebraicTopology.ClassifyingSpace.BalancedProduct`, this module develops:

1. **Borel homotopy quotients, functoriality, sections, and structural identifications**: `TauCeti.homotopyQuotient G X`, `homotopyQuotientProj`, `homotopyQuotientFiberIncl`, `homotopyQuotientMap`, `homotopyQuotientSection`, local trivializations, fiber homeomorphisms, and canonical homeomorphisms $*_{hG} \simeq BG$, $X_{hG} \simeq BG \times X$ over $BG$ (trivial action), and $(G_{\mathrm{disc}})_{hG} \simeq EG$ over $BG$ (hence `ContractibleSpace`).
2. **Fiberwise homotopy invariance, weak equivalence invariance, and free-quotient comparison**: equivariant homotopy descent over $B\varphi$ (`TauCeti.homotopyQuotientHomotopy`), homotopy equivalences over $BG$ (`TauCeti.homotopyQuotientHomotopyEquiv`), weak equivalence invariance, weak contractibility of fibers (`isWeakHomotopyEquivalence_homotopyQuotientProj_of_const`), and free quotient-covering weak equivalence (`isWeakHomotopyEquivalence_homotopyQuotientToOrbit`).
3. **Homotopy exact sequence, fixed-point splitting, and witnesses**: `homotopyQuotientBoundary`, higher homotopy isomorphisms $\pi_{m+2}(X, x_0) \simeq^* \pi_{m+2}(X_{hG}, u_0)$, full low-degree exactness at $\pi_1(X, x_0)$, $\pi_1(X_{hG}, u_0)$, $\pi_1(BG, *_G)$, $\pi_0(X)$, and $\pi_0(X_{hG})$ (yielding short exactness on $\pi_1$ when $X$ is path-connected), explicit right-inverse splitting at $x_0 \in X^G$, and `Nontrivial` contrast witnesses.

**Main declarations**

- `TauCeti.homotopyQuotient`, `TauCeti.homotopyQuotientMk`, `TauCeti.homotopyQuotientProj`, `TauCeti.homotopyQuotientFiberIncl`, `TauCeti.homotopyQuotientMap`, `TauCeti.homotopyQuotientSection`, `TauCeti.homotopyQuotientTrivialization`, `TauCeti.mem_serreFibrations_homotopyQuotientProj`, `TauCeti.homotopyQuotientFiberHomeomorph`, `TauCeti.homotopyQuotientUniqueHomeomorph`, `TauCeti.homotopyQuotientOfTrivialActionHomeomorph`, `TauCeti.homotopyQuotientSelfHomeomorph`, `TauCeti.instContractibleSpaceHomotopyQuotientSelf`
- `TauCeti.homotopyQuotientHomotopy`, `TauCeti.homotopyQuotientHomotopyEquiv`, `TauCeti.isWeakHomotopyEquivalence_homotopyQuotientMap`, `TauCeti.isWeakHomotopyEquivalence_homotopyQuotientProj_of_const`, `TauCeti.isWeakHomotopyEquivalence_homotopyQuotientProj_of_subsingleton_homotopyGroup`, `TauCeti.isWeakHomotopyEquivalence_homotopyQuotientProj`, `TauCeti.homotopyQuotientToOrbit`, `TauCeti.isWeakHomotopyEquivalence_homotopyQuotientToOrbit`
- `TauCeti.homotopyQuotientBoundary`, `TauCeti.homotopyQuotientFiberInclHomotopyGroupMulEquiv`, `TauCeti.injective_fundamentalGroupMap_homotopyQuotientFiberIncl`, `TauCeti.mem_range_fundamentalGroupMap_homotopyQuotientFiberIncl_iff`, `TauCeti.mem_range_homotopyGroupMap_homotopyQuotientProj_iff`, `TauCeti.joined_homotopyQuotientFiberIncl_iff_mem_range_boundary`, `TauCeti.exists_joined_homotopyQuotientFiberIncl`, `TauCeti.surjective_fundamentalGroupMap_homotopyQuotientProj`, `TauCeti.homotopyGroupMap_homotopyQuotientProj_section`, `TauCeti.fundamentalGroupMap_homotopyQuotientProj_comp_section`, `TauCeti.borel_fixed_point_and_free_quotient_witness`

**Literature-linked results**

- *theorem, exact match* — Definitions of the Borel construction X_{hG} = EG x_G X, projection to BG, fiber inclusion, fixed-point sections, comparison map to X/G, and homotopy connecting map. (7 declarations; tom Dieck 1987; Segal 1968; May 1999)
- *theorem, exact match* — Serre fibration property of X_{hG} -> BG, weak equivalence X_{hG} -> X/G for free quotient-covering actions, higher homotopy isomorphisms pi_k(X) ≅ pi_k(X_{hG}) (k >= 2), and low-degree exactness of the Borel fibration. (6 declarations; tom Dieck 1987; Segal 1968; Milnor 1956; Hatcher 2002)

**Sources**: [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*; [May 1999](https://openalex.org/W2129539457), *A Concise Course in Algebraic Topology*; Hatcher 2002, *Algebraic topology*; [Segal 1968](https://doi.org/10.1007/bf02684591), *Classifying spaces and spectral sequences*; [Milnor 1956](https://doi.org/10.2307/1970012), *Construction of Universal Bundles, II*


### Inner Conjugation and Free Homotopy Triviality on Milnor's Classifying Space

`PaperLib.AlgebraicTopology.ClassifyingSpace.InnerConjugation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ClassifyingSpace/InnerConjugation.lean) · 78 public theorems · 11 definitions · 1,061 lines

For every group $G$ and $g \in G$, inner conjugation $\mathrm{conj}(g) : x \mapsto g x g^{-1}$ induces a continuous self-map of `TauCeti.classifyingSpace G` freely homotopic to `id`, while pointed homotopic to `id` relative to `{classifyingSpaceBasepoint G}` iff $g \in Z(G)$.

**Main declarations**

- `PreAbstractSimplicialComplex.SimplicialMap.AreContiguous`, `PreAbstractSimplicialComplex.SimplicialMap.contiguousHomotopy`, `TauCeti.areContiguous_indexedJoinMap_of_forall_ne`, `TauCeti.contiguousHomotopy_smul`, `TauCeti.contiguousHomotopy_indexedJoinMap_smul`
- `TauCeti.universalGSpaceEvenShift`, `TauCeti.universalGSpaceOddShift`, `TauCeti.universalGSpaceRightMul`, `TauCeti.classifyingSpaceEvenShift`, `TauCeti.classifyingSpaceOddShift`, `TauCeti.isWeakHomotopyEquivalence_classifyingSpaceEvenShift`, `TauCeti.classifyingSpaceEvenShiftHomotopyEquiv`, `TauCeti.universalGSpaceEvenShiftRightMulHomotopy`, `TauCeti.classifyingSpaceEvenShiftConjHomotopy`
- `MonoidHom.homotopic_conj_classifyingSpaceMap_id`, `MonoidHom.homotopic_classifyingSpaceMap_of_forall_conj`, `MonoidHom.homotopic_classifyingSpaceMap_of_exists_conj`, `MonoidHom.homotopicRel_classifyingSpaceMap_iff`, `MonoidHom.homotopicRel_conj_classifyingSpaceMap_id_iff`, `MonoidHom.homologyMap_singularChains_conj_classifyingSpaceMap`, `MonoidHom.singularCohomologyMap_conj_classifyingSpaceMap`
- `groupHomology.map_conj_trivial_eq_id`, `groupHomology.map_trivial_eq_of_conj`, `groupCohomology.map_conj_trivial_eq_id`, `groupCohomology.map_trivial_eq_of_conj`
- `TauCeti.instNontrivialClassifyingSpace`, `TauCeti.not_contractibleSpace_classifyingSpace`, `Equiv.Perm.swap_zero_one_notMem_center_fin_three`, `TauCeti.homotopicRel_conj_classifyingSpaceMap_perm_fin_three_iff`, `TauCeti.homotopic_and_not_homotopicRel_conj_perm_fin_three_of_ne_one`, `TauCeti.homotopic_and_not_homotopicRel_conj_swap_perm_fin_three`

**Literature-linked results**

- *theorem, exact match* — Contiguous simplicial maps and straight-line homotopies, together with even/odd coordinate shifts and equivariant right-multiplication maps on Milnor's universal G-space EG. (6 declarations; Spanier 1981; Milnor 1956; Brown 1982)
- *theorem, exact match* — Free homotopy B(conj_g) ≃ id_BG, characterization of pointed homotopy rel basepoint via g in Z(G), identity action of inner automorphisms on singular and group (co)homology, and non-contractibility of BG for nontrivial G. (8 declarations; Brown 1982; Segal 1968; Hatcher 2002)

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; Hatcher 2002, *Algebraic topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [Milnor 1956](https://doi.org/10.2307/1970012), *Construction of Universal Bundles, II*; [Segal 1968](https://doi.org/10.1007/bf02684591), *Classifying spaces and spectral sequences*


### Zero-th Infinite Loop Spaces of Madsen–Tillmann Spectra

`PaperLib.AlgebraicTopology.ClassifyingSpace.MadsenTillmannSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ClassifyingSpace/MadsenTillmannSpectrum.lean) · 2 public theorems · 4 definitions · 157 lines

Defines the infinite loop space `omegaInftyMinusOneMt d Θ` representing $\Omega^{\infty - 1}\mathrm{MT}\theta = \Omega^\infty(\Sigma\mathrm{MT}\theta)$ in `TopCat`, together with its canonical stage-$0$ basepoint `omegaInftyMinusOneMtBasepoint d Θ` and its covariant functorial action `omegaInftyMinusOneMtMap` on equivariant tangential structure morphisms `TangentialStructureHom`, proving compatibility with identities and composition.

**Main definitions**

- `PaperLib.AlgebraicTopology.ClassifyingSpace.omegaInftyMinusOneMt`: the infinite loop space $\Omega^{\infty - 1}\mathrm{MT}\theta = \Omega^\infty(\Sigma\mathrm{MT}\theta)$ in `TopCat.{u}`.
- `PaperLib.AlgebraicTopology.ClassifyingSpace.omegaInftyMinusOneMtBasepoint`: the canonical basepoint of $\Omega^{\infty - 1}\mathrm{MT}\theta$ induced from spectrum stage $0$.
- `PaperLib.AlgebraicTopology.ClassifyingSpace.omegaInftyMinusOneMtMap`: covariant induced morphism $\Omega^{\infty - 1}\mathrm{MT}\theta_1 \to \Omega^{\infty - 1}\mathrm{MT}\theta_2$ for a tangential structure morphism `φ : TangentialStructureHom Θ₁ Θ₂`.

**Main results**

- `PaperLib.AlgebraicTopology.ClassifyingSpace.omegaInftyMinusOneMtMap_id`: `omegaInftyMinusOneMtMap` sends identity tangential morphisms to identity morphisms in `TopCat`.
- `PaperLib.AlgebraicTopology.ClassifyingSpace.omegaInftyMinusOneMtMap_comp`: `omegaInftyMinusOneMtMap` preserves composition of tangential structure morphisms.

**Literature-linked results**

- *theorem, exact match* — Definitions of the infinite loop space Omega^{infty - 1} MT theta, its canonical basepoint, and induced maps along tangential structure morphisms. (3 declarations; Galatius, Madsen, Tillmann & Weiss 2009)
- *theorem, exact match* — Covariant functoriality of Omega^{infty - 1} MT theta with respect to identity and composition of tangential structure morphisms. (2 declarations; Galatius, Madsen, Tillmann & Weiss 2009)

**Sources**: [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*; [Switzer 1975](https://doi.org/10.1007/978-3-642-61923-6), *Algebraic Topology — Homotopy and Homology*; [Galatius, Madsen, Tillmann & Weiss 2009](https://doi.org/10.1007/s11511-009-0036-9), *The homotopy type of the cobordism category*


### Madsen–Tillmann Thom Spaces and Shifted Sequential Spectra

`PaperLib.AlgebraicTopology.ClassifyingSpace.MadsenTillmannThom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ClassifyingSpace/MadsenTillmannThom.lean) · 11 public theorems · 19 definitions · 590 lines

Develops the orthonormal normal disk bundles $D(\gamma_{d, n}^\perp) \to V_d(\mathbb{R}^{d+n})$, pointed Madsen–Tillmann Thom spaces $\mathrm{Th}(\gamma_{d, n}^\perp \to B_n(\Theta)) =$ $D(\gamma_{d, n}^\perp) / S(\gamma_{d, n}^\perp)$, radial norm separation of the zero section from $\infty$ in dimension $d = 1$ at level $n = 0$, adjoint suspension bonding maps $\mathrm{Th}(\gamma_{d, n}^\perp) \to \Omega \mathrm{Th}(\gamma_{d, n+1}^\perp)$, unshifted sequential Thom spectra $\mathrm{MT}\theta$, and shifted sequential spectra $\Sigma \mathrm{MT}\theta$ with functorial morphisms induced by $\mathrm{O}(d)$-equivariant tangential structure maps.

**Main definitions**

- `PaperLib.AlgebraicTopology.ClassifyingSpace.OrthonormalNormalDisk`: orthogonal-complement unit normal disk bundle over the orthonormal Stiefel manifold $V_d(\mathbb{R}^{d+n})$.
- `PaperLib.AlgebraicTopology.ClassifyingSpace.IsThomBoundary`, `PaperLib.AlgebraicTopology.ClassifyingSpace.thomPreSmul`, `PaperLib.AlgebraicTopology.ClassifyingSpace.MadsenTillmannThomRel`, `PaperLib.AlgebraicTopology.ClassifyingSpace.madsenTillmannThomSetoid`, `PaperLib.AlgebraicTopology.ClassifyingSpace.MadsenTillmannThomSpace`: quotient presentation of the pointed Madsen–Tillmann Thom space $\mathrm{Th}(\gamma_{d, n}^\perp \to B_n(\Theta))$.
- `PaperLib.AlgebraicTopology.ClassifyingSpace.thomZeroSectionPoint`, `PaperLib.AlgebraicTopology.ClassifyingSpace.thomRadialNorm`: zero-section inclusion and continuous radial norm functional on $\mathrm{Th}(\gamma_{d, n}^\perp \to B_n(\Theta))$.
- `PaperLib.AlgebraicTopology.ClassifyingSpace.madsenTillmannAdjointBond`, `PaperLib.AlgebraicTopology.ClassifyingSpace.madsenTillmannMapLevel`, `PaperLib.AlgebraicTopology.ClassifyingSpace.pointedSingletonSpace`, `PaperLib.AlgebraicTopology.ClassifyingSpace.baseMadsenTillmannSpectrum`, `PaperLib.AlgebraicTopology.ClassifyingSpace.prependPointLevels`, `PaperLib.AlgebraicTopology.ClassifyingSpace.shiftedMadsenTillmannSpectrum`, `PaperLib.AlgebraicTopology.ClassifyingSpace.shiftedMadsenTillmannMap`: unshifted and shifted Madsen–Tillmann sequential spectra in `PaperLib.TopSequentialSpectrum.{u}` and their induced functorial morphisms.

**Main results**

- `PaperLib.AlgebraicTopology.ClassifyingSpace.not_joined_thomZeroSectionPoint_basepoint_of_eq_zero` and `PaperLib.AlgebraicTopology.ClassifyingSpace.not_joined_thomZeroSectionPoint_one_zero`: path-component separation between the zero section and the collapsed boundary basepoint at level $n = 0$.
- `PaperLib.AlgebraicTopology.ClassifyingSpace.shiftedMadsenTillmannMap_id`, `PaperLib.AlgebraicTopology.ClassifyingSpace.shiftedMadsenTillmannMap_comp`: levelwise identity and composition laws for `shiftedMadsenTillmannMap`.

**Literature-linked results**

- *theorem, exact match* — Definitions of orthogonal-complement normal disk bundles, finite-level Madsen-Tillmann Thom spaces, adjoint suspension bonding maps, and sequential Thom spectra MT theta and Sigma MT theta. (6 declarations; Galatius, Madsen, Tillmann & Weiss 2009; Madsen & Weiss 2007)
- *theorem, close match* — Zero-section path-component separation at level 0 and covariant functoriality of shifted Madsen-Tillmann sequential spectra. (3 declarations; Galatius, Madsen, Tillmann & Weiss 2009)

**Sources**: [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Stong 1969](https://doi.org/10.1515/9781400879977), *Notes on Cobordism Theory*; [Switzer 1975](https://doi.org/10.1007/978-3-642-61923-6), *Algebraic Topology — Homotopy and Homology*; [Galatius, Madsen, Tillmann & Weiss 2009](https://doi.org/10.1007/s11511-009-0036-9), *The homotopy type of the cobordism category*; [Madsen & Weiss 2007](https://doi.org/10.4007/annals.2007.165.843), *The stable moduli space of Riemann surfaces: Mumford's conjecture*


### Fundamental Group of the Classifying Space of a Monoid (McDuff's Lemma 1)

`PaperLib.AlgebraicTopology.ClassifyingSpace.MonoidFundamentalGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ClassifyingSpace/MonoidFundamentalGroup.lean) · 21 public theorems · 9 definitions · 835 lines

This module proves **McDuff's Lemma 1**: for every monoid $M$, the geometric realization $|N(\mathrm{SingleObj}\,M)|$ of the nerve of $M$ is path-connected and its fundamental group at the canonical basepoint is canonically isomorphic to the universal enveloping group $\mathcal{G}(M)$ (`Semigroup.EnvelopingGroup M`): \[ \pi_1\bigl(|N(\mathrm{SingleObj}\,M)|, x_0\bigr) \simeq^* \mathcal{G}(M). \] As consequences, we prove:

- For aperiodic monoids (`Monoid.IsAperiodic`), $\mathcal{G}(M)$ is trivial and $|N(\mathrm{SingleObj}\,M)|$ is simply connected.
- For finite monoids $M$, $\eta_M : M \to \mathcal{G}(M)$ is surjective, so $\mathcal{G}(M)$ and every $\pi_1(|N(\mathrm{SingleObj}\,M)|, x)$ are finite.
- Nontrivial witnesses: `Multiplicative (ZMod 2)` (nontrivial $\pi_1$) and `Fin 2 →o Fin 2` (nontrivial finite aperiodic monoid with simply connected classifying space).

**Main declarations**

- `monoidClassifyingSpaceBasepoint`, `instPathConnectedSpaceNerveSingleObj`, `monoidClassifyingSpaceLoop`, `monoidClassifyingSpaceLoopClass`.
- `envelopingGroupToFundamentalGroup`, `monoidClassifyingSpaceFundamentalGroupMulEquiv`.
- `Monoid.IsAperiodic`, `Monoid.IsAperiodic.subsingleton_envelopingGroup`, `Monoid.IsAperiodic.simplyConnectedSpace_nerve`.
- `Semigroup.EnvelopingGroup.surjective_ofMonoidHom_of_finite`, `Semigroup.EnvelopingGroup.instFiniteOfFinite`, `instFiniteFundamentalGroupNerveSingleObj`.

**Literature-linked results**

- *theorem, exact match* — Generator loops in the classifying space |BM| of a monoid M, universal homomorphism from EnvelopingGroup M to pi_1(|BM|), and aperiodic monoid predicate. (5 declarations; McDuff 1979; Segal 1968; Goerss & Jardine 2009)
- *theorem, exact match* — McDuff's isomorphism pi_1(|BM|, x_0) ≅ G(M), simple connectedness of classifying spaces of aperiodic monoids, and finiteness of pi_1(|BM|) for finite monoids. (5 declarations; McDuff 1979; Goerss & Jardine 2009)

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; Hatcher 2002, *Algebraic topology*; [McDuff 1979](https://doi.org/10.1016/0040-9383(79)90022-3), *On the classifying spaces of discrete monoids*; [Segal 1968](https://doi.org/10.1007/bf02684591), *Classifying spaces and spectral sequences*


### Group Retracts, Semidirect Products, and Split (Co)Homological Summands of Classifying Spaces

`PaperLib.AlgebraicTopology.ClassifyingSpace.Retract` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ClassifyingSpace/Retract.lean) · 36 public theorems · 15 definitions · 717 lines

For any group homomorphisms `ι : Q →* G` and `ρ : G →* Q` satisfying `ρ.comp ι = MonoidHom.id Q` (in particular, the canonical section `SemidirectProduct.inr` and projection `SemidirectProduct.rightHom` of a semidirect product `N ⋊[φ] Q`), strict functoriality of Milnor's countable join `universalGSpace` and classifying space `classifyingSpace` yields, unconditionally under standard Lean axioms:

1. **Strict retracts and closed topological embeddings**: `ρ.universalGSpaceMap` retracts `ι.universalGSpaceMap` strictly on `universalGSpace Q`, `ρ.classifyingSpaceMap` retracts `ι.classifyingSpaceMap` strictly as pointed maps on `classifyingSpace Q` (giving categorical retracts in `GrpCat`, `TopCat`, `BasedTopologicalSpace`, and `PointedHomotopyCat`), and `ι.classifyingSpaceMap` is a closed topological embedding into the Hausdorff space `classifyingSpace G`.
2. **Split exactness on fundamental groups and direct-sum decompositions in homology and cohomology**: on `π₁`, `(Bρ)_* ∘ (Bι)_* = id`, so `(Bι)_*` is injective and `(Bρ)_*` is surjective; in every degree `n ≥ 0`, singular homology and singular cohomology split as `k`-linear direct sums `H_n(BG; k) ≃ₗ[k] H_n(BQ; k) × ker((Bρ)_*)` and `H^n(BG; M) ≃ₗ[k] H^n(BQ; M) × ker((Bι)^*)`.

**Main definitions**

- `PaperLib.LinearMap.prodKerEquivOfCompEqId`: direct-sum splitting `B ≃ₗ[k] A × ker r` for a linear section-retraction pair `r.comp i = LinearMap.id`.
- `PaperLib.MonoidHom.grpCatRetract`, `PaperLib.MonoidHom.classifyingSpaceTopCatRetract`, `PaperLib.MonoidHom.classifyingSpaceBasedRetract`, `PaperLib.MonoidHom.classifyingSpacePointedHomotopyRetract`, `PaperLib.MonoidHom.classifyingSpaceSingularHomologyRetract`, `PaperLib.MonoidHom.classifyingSpaceSingularCohomologyRetract`: categorical retracts induced by a group retract.
- `PaperLib.MonoidHom.classifyingSpaceSingularHomologyLinearEquivOfRetract`, `PaperLib.MonoidHom.classifyingSpaceSingularCohomologyLinearEquivOfRetract`: direct-sum linear equivalences on singular homology and singular cohomology of classifying spaces.
- `PaperLib.SemidirectProduct.classifyingSpaceTopCatRetract`, `PaperLib.SemidirectProduct.classifyingSpaceBasedRetract`, `PaperLib.SemidirectProduct.classifyingSpacePointedHomotopyRetract`, `PaperLib.SemidirectProduct.classifyingSpaceSingularHomologyLinearEquiv`, `PaperLib.SemidirectProduct.classifyingSpaceSingularCohomologyLinearEquiv`: specializations to semidirect products `N ⋊[φ] Q`.

**Main results**

- `PaperLib.MonoidHom.universalGSpaceMap_comp_eq_id`, `PaperLib.MonoidHom.classifyingSpaceMap_comp_eq_id`, `PaperLib.MonoidHom.isClosedEmbedding_classifyingSpaceMap_of_retract`
- `PaperLib.MonoidHom.fundamentalGroup_mapOfEq_comp_eq_id_of_retract`, `PaperLib.MonoidHom.injective_fundamentalGroup_mapOfEq_of_retract`, `PaperLib.MonoidHom.surjective_fundamentalGroup_mapOfEq_of_retract`
- `PaperLib.MonoidHom.isSplitMono_singularHomologyMap_of_retract`, `PaperLib.MonoidHom.isSplitEpi_singularHomologyMap_of_retract`, `PaperLib.MonoidHom.injective_singularHomologyMap_of_retract`, `PaperLib.MonoidHom.surjective_singularHomologyMap_of_retract`
- `PaperLib.MonoidHom.isSplitEpi_singularCohomologyMap_of_retract`, `PaperLib.MonoidHom.isSplitMono_singularCohomologyMap_of_retract`, `PaperLib.MonoidHom.surjective_singularCohomologyMap_of_retract`, `PaperLib.MonoidHom.injective_singularCohomologyMap_of_retract`
- `PaperLib.SemidirectProduct.rightHom_universalGSpaceMap_comp_inr_universalGSpaceMap`, `PaperLib.SemidirectProduct.rightHom_classifyingSpaceMap_comp_inr_classifyingSpaceMap`, `PaperLib.SemidirectProduct.isClosedEmbedding_inr_classifyingSpaceMap`, `PaperLib.SemidirectProduct.rightHom_fundamentalGroup_mapOfEq_comp_inr_fundamentalGroup_mapOfEq`, `PaperLib.SemidirectProduct.injective_fundamentalGroup_mapOfEq_inr`, `PaperLib.SemidirectProduct.surjective_fundamentalGroup_mapOfEq_rightHom`, `PaperLib.SemidirectProduct.isSplitMono_singularHomologyMap_inr`, `PaperLib.SemidirectProduct.isSplitEpi_singularHomologyMap_rightHom`, `PaperLib.SemidirectProduct.isSplitEpi_singularCohomologyMap_inr`, `PaperLib.SemidirectProduct.isSplitMono_singularCohomologyMap_rightHom`

**Literature-linked results**

- *theorem, close match* — Pointed classifying-space retracts and induced direct-sum decompositions in singular homology and cohomology for group retracts and semidirect products. (6 declarations; Brown 1982; Milnor 1956)
- *theorem, close match* — Closed topological embedding of BQ -> BG for group retracts/semidirect products and split monomorphism/epimorphism properties on singular homology and cohomology. (6 declarations; Brown 1982; Hatcher 2002)

**Sources**: [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; Hatcher 2002, *Algebraic topology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Milnor 1956](https://doi.org/10.2307/1970012), *Construction of Universal Bundles, II*


### Intermediate Subgroup Classifying Covers and Geometric Singular Transfer

`PaperLib.AlgebraicTopology.ClassifyingSpace.SubgroupCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ClassifyingSpace/SubgroupCover.lean) · 52 public theorems · 17 definitions · 1,074 lines

For a group `G` and subgroup `S ≤ G`, the orbit space `TauCeti.subgroupClassifyingSpace S` of `universalGSpace G` under `S` factors `universalGSpace G → subgroupClassifyingSpace S → classifyingSpace G`, developing the CW, `K(S, 1)`, covering, coset-fiber, normalizer-quotient deck, normal quotient-covering, Whitehead homotopy-equivalence, and finite-index homology transfer API.

**Main declarations**

- `subgroupClassifyingSpace`, `subgroupClassifyingSpaceProj`, `subgroupClassifyingSpaceBasepoint`, `subgroupClassifyingSpaceLift`, `subgroupClassifyingSpaceToClassifyingSpace`, `classifyingSpaceToSubgroupClassifyingSpace`
- `isQuotientCoveringMap_subgroupClassifyingSpaceProj`, `instCWComplexSubgroupClassifyingSpace`, `instT2SpaceSubgroupClassifyingSpace`, `subgroupClassifyingSpaceCellEquiv`, `subgroupClassifyingSpaceFundamentalGroupMulEquiv`, `subgroupClassifyingSpaceBaseFiberEquiv`, `isEilenbergMacLaneSpaceOne_subgroupClassifyingSpace`, `subgroupClassifyingSpaceDeckMulEquiv`, `isCoveringMap_subgroupClassifyingSpaceToClassifyingSpace`, `classifyingSpaceFundamentalGroupMulEquiv_subgroupToClassifyingSpace`, `natCard_fiber_subgroupClassifyingSpaceToClassifyingSpace`, `subgroupClassifyingSpaceDeckMulEquivOfNormal`, `instMulActionQuotientSubgroupClassifyingSpace`, `isQuotientCoveringMap_subgroupClassifyingSpaceToClassifyingSpace`
- `classifyingSpaceHomotopyEquivSubgroupClassifyingSpace`, `classifyingSpaceTransfer`, `classifyingSpaceTransfer_comp_homologyMap`, `classifyingSpaceTransfer_comp_singularHomologyIsoGroupHomology_hom`

**Literature-linked results**

- *theorem, exact match* — Definitions of the intermediate subgroup classifying cover EG / S -> BG, homotopy equivalence BS ≃ EG / S, deck transformation group isomorphisms with N_G(S)/S and G/S, and finite-index homology transfer. (6 declarations; Hatcher 2002; Brown 1982; Milnor 1956)
- *theorem, exact match* — Covering-space and K(S, 1) properties of EG / S -> BG, index-[G : S] fiber cardinality, compatibility of geometric chain transfer with algebraic group-homology transfer, and res o tr = [G : S] multiplication. (6 declarations; Hatcher 2002; Brown 1982)

**Sources**: Hatcher 2002, *Algebraic topology*; [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*; [Milnor 1956](https://doi.org/10.2307/1970012), *Construction of Universal Bundles, II*


### Orthogonal Tangential Structures and Stiefel–Borel Base Spaces

`PaperLib.AlgebraicTopology.ClassifyingSpace.TangentialStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ClassifyingSpace/TangentialStructure.lean) · 15 public theorems · 22 definitions · 389 lines

Develops orthogonal tangential structures in Euclidean dimension $d$, including `TangentialStructure`, the standard unoriented, framed, and oriented examples (the latter modeled via the two-sheeted `OrientationSignCarrier`), equivariant continuous morphisms `TangentialStructureHom`, orthonormal $d$-frames `OrthonormalStiefel` with their ambient row-padding stabilization, and the finite-level Stiefel–Borel base spaces `StiefelBorelBase` with stabilization and tangential pushforward maps.

**Main definitions**

- `PaperLib.AlgebraicTopology.ClassifyingSpace.OrthogonalGroup`: the real orthogonal group $\mathrm{O}(d)$.
- `PaperLib.AlgebraicTopology.ClassifyingSpace.TangentialStructure`, `PaperLib.AlgebraicTopology.ClassifyingSpace.unorientedTangentialStructure`, `PaperLib.AlgebraicTopology.ClassifyingSpace.framedTangentialStructure`, `PaperLib.AlgebraicTopology.ClassifyingSpace.OrientationSignCarrier`, `PaperLib.AlgebraicTopology.ClassifyingSpace.orientedTangentialStructure`: orthogonal tangential structures in dimension $d$ together with the unoriented, framed, and oriented structures.
- `PaperLib.AlgebraicTopology.ClassifyingSpace.TangentialStructureHom`, `PaperLib.AlgebraicTopology.ClassifyingSpace.TangentialStructureHom.id`, `PaperLib.AlgebraicTopology.ClassifyingSpace.TangentialStructureHom.comp`, `PaperLib.AlgebraicTopology.ClassifyingSpace.TangentialStructureHom.toUnoriented`: $\mathrm{O}(d)$-equivariant continuous morphisms between tangential structures.
- `PaperLib.AlgebraicTopology.ClassifyingSpace.OrthonormalStiefel`, `PaperLib.AlgebraicTopology.ClassifyingSpace.standardOrthonormalStiefel`, `PaperLib.AlgebraicTopology.ClassifyingSpace.padStiefelRow`, `PaperLib.AlgebraicTopology.ClassifyingSpace.OrthonormalStiefel.stabilize`: orthonormal Stiefel manifolds $V_d(\mathbb{R}^{d+n})$ and their ambient stabilization maps.
- `PaperLib.AlgebraicTopology.ClassifyingSpace.StiefelBorelBase`, `PaperLib.AlgebraicTopology.ClassifyingSpace.StiefelBorelBase.mk`, `PaperLib.AlgebraicTopology.ClassifyingSpace.StiefelBorelBase.stabilize`, `PaperLib.AlgebraicTopology.ClassifyingSpace.StiefelBorelBase.mapTangential`: finite-level Stiefel–Borel tangential base spaces $B_n(\Theta) = V_d(\mathbb{R}^{d+n}) \times_{\mathrm{O}(d)} \Theta$, ambient stabilization, and covariant tangential pushforward.

**Main results**

- `PaperLib.AlgebraicTopology.ClassifyingSpace.orthogonal_det_sq_eq_one`: determinant-square identity $(\det g)^2 = 1$ for $g \in \mathrm{O}(d)$.
- `PaperLib.AlgebraicTopology.ClassifyingSpace.OrientationSignCarrier.pos_ne_neg`: distinctness of the positive and negative orientation signs in $\{u \in \mathbb{R} \mid u^2 = 1\}$.
- `PaperLib.AlgebraicTopology.ClassifyingSpace.OrthonormalStiefel.stabilize_smul`, `PaperLib.AlgebraicTopology.ClassifyingSpace.OrthonormalStiefel.continuous_stabilize`: equivariance and continuity of ambient Stiefel stabilization.
- `PaperLib.AlgebraicTopology.ClassifyingSpace.StiefelBorelBase.mk_smul`, `PaperLib.AlgebraicTopology.ClassifyingSpace.StiefelBorelBase.stabilize_mk`, `PaperLib.AlgebraicTopology.ClassifyingSpace.StiefelBorelBase.mapTangential_mk`: quotient invariance and pointwise formulas for Borel stabilization and tangential pushforward.

**Literature-linked results**

- *theorem, exact match* — Definitions of O(d)-spaces of tangential structures, unoriented/framed/oriented tangential structures, orthonormal Stiefel manifolds V_d(R^{d+n}), and finite-level Stiefel-Borel approximations B_n(Theta). (8 declarations; Galatius, Madsen, Tillmann & Weiss 2009; Milnor & Stasheff 1974)
- *theorem, close match* — O(d)-equivariance and continuity of ambient Stiefel frame stabilization and induced stabilization/pushforward maps on Stiefel-Borel base spaces. (5 declarations; Galatius, Madsen, Tillmann & Weiss 2009)

**Sources**: [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [Stong 1969](https://doi.org/10.1515/9781400879977), *Notes on Cobordism Theory*; [Galatius, Madsen, Tillmann & Weiss 2009](https://doi.org/10.1007/s11511-009-0036-9), *The homotopy type of the cobordism category*


### Topological Borel Quotient Functoriality, Sections, and Cohomology Pullback

`PaperLib.AlgebraicTopology.ClassifyingSpace.TopologicalBorel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ClassifyingSpace/TopologicalBorel.lean) · 42 public theorems · 12 definitions · 518 lines

For a topological monoid or group $G$ acting continuously on $X$, `TauCeti.fatClassifyingSpace (ActionCategory G X)` models $B(G \ltimes X)$ over $B(\mathrm{SingleObj}\,G)$.

**Main declarations**

- `TauCeti.OneObjectGroupoid.continuous_mapTotal_toFunctor`, `TauCeti.topClassifyingSpaceMap` (`_id`, `_comp`)
- `CategoryTheory.ActionCategory.projFunctor`, `TauCeti.ActionGroupoid.projMap`, `TauCeti.ActionGroupoid.continuous_mapTotal_projFunctor`, `TauCeti.ActionGroupoid.mapFatMap` (`_id`, `_comp`, `_comp_projMap`), `TauCeti.ActionGroupoid.restrictMap` (`_comp_projMap`)
- `TauCeti.ActionGroupoid.continuous_mapTotal_singleObjFunctor`, `TauCeti.ActionGroupoid.fixedPointSection` (`_comp_projMap`), `TauCeti.ActionGroupoid.fixedLift` (`_comp_projMap`)
- `TauCeti.ActionGroupoid.punitHomeomorph`, `TauCeti.ActionGroupoid.punitHomotopyEquiv`, `TauCeti.ActionGroupoid.fatClassifyingSpaceHomotopyEquivOfEquivariant`
- `TauCeti.ActionGroupoid.singularCohomologyMap_*`, `TauCeti.ActionGroupoid.singularCohomologyRingMap_*`

**Literature-linked results**

- *theorem, exact match* — Segal's fat classifying-space functoriality on topological monoids and action groupoids G ⋉ X, projection to BG, fixed-point sections, and induced homotopy equivalences. (7 declarations; Segal 1968; tom Dieck 1987)
- *theorem, exact match* — Functoriality over BG, section identity for G-fixed points on fat classifying spaces of action groupoids, and split injectivity of singular cohomology pullback from BG. (5 declarations; Segal 1968; tom Dieck 1987)

**Sources**: [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Segal 1968](https://doi.org/10.1007/bf02684591), *Classifying spaces and spectral sequences*


### Closed Subgroups, Character-Lattice Duality, and Isotropy Families of Compact Tori

`PaperLib.AlgebraicTopology.ClassifyingSpace.TorusSubgroupIsotropy.TorusIsotropyLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ClassifyingSpace/TorusSubgroupIsotropy/TorusIsotropyLattice.lean) · 105 public theorems · 32 definitions · 1,410 lines

This module develops the closed-subgroup lattice and isotropy-family foundations for a compact torus `T^r = (ℝ / ℤ)^r` of arbitrary rank `r : ℕ`, as used in rational torus-equivariant algebraic topology and Greenlees's algebraic models.

**Main definitions**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.CompactTorus`: the compact torus `T^r = (ℝ / ℤ)^r` realized via Mathlib's `UnitAddTorus (Fin r)`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.CharacterLattice`: the character lattice `X^*(T^r) = (Fin r → ℤ)`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.ClosedTorusSubgroup`: the complete lattice of closed additive subgroups `K ≤ T^r`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.latticeSaturation` and `PaperLib.AlgebraicTopology.GreenleesRationalTorus.ClosedTorusSubgroup.identityComponent`: saturation `L^{sat}` of a character sublattice and the corresponding identity component `K⁰ ≤ K`, with finite component-group dual `L^{sat} / L`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.IsotropyFamily`, `PaperLib.AlgebraicTopology.GreenleesRationalTorus.dimFiltration`, and `PaperLib.AlgebraicTopology.GreenleesRationalTorus.IsAdjacentIsotropyPair`: downward-closed isotropy families `ℱ`, the dimension filtration `ℱ_{≤ d}`, and adjacent pairs `ℱ' ⊂ ℱ` differing by a singleton `{K}`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.ConnectedTorusSubgroup` and `PaperLib.AlgebraicTopology.GreenleesRationalTorus.ZariskiSpecializes`: connected closed subgroups with their Zariski-type specialization preorder.

**Main results**

- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.torusSubgroup_characterLattice_duality`: Pontryagin order-reversing duality between closed subgroups `K ≤ T^r` and character sublattices `L ≤ X^*(T^r)`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.adjacentIsotropyPair_geometricSlice_isolate`: characterization of adjacent isotropy pairs `ℱ' ⊂ ℱ` isolating a single maximal subgroup `K` in `ℱ` with geometric-slice support `ℱ \ ℱ' = {K}`.
- `PaperLib.AlgebraicTopology.GreenleesRationalTorus.zariskiSpecialization_chain_length_le_rank`: every strict Zariski specialization chain of connected closed subgroups of `T^r` has length at most `r`, with sharpness witnessed by the standard coordinate flag.

**Literature-linked results**

- *theorem, exact match* — Definitions of compact r-tori, character lattices, closed torus subgroups, character-annihilator order anti-isomorphism, lattice saturation, identity components, isotropy families, and Zariski specialization. (9 declarations; tom Dieck 1987; Greenlees 1999; Greenlees 2007)
- *theorem, close match* — Galois/Pontryagin anti-isomorphism between closed subgroups of T^r and sublattices of Z^r, characterization of connected subtori via saturated character sublattices, finite-subgroup dimension-0 criterion, and rank bound on Zariski specialization chains. (7 declarations; tom Dieck 1987; Greenlees 1999; Greenlees 2007)

**Sources**: [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Greenlees 1999](https://doi.org/10.1090/memo/0661), *Rational S1-equivariant stable homotopy theory*; [Greenlees 2007](https://doi.org/10.1016/j.jpaa.2007.05.010), *Rational torus-equivariant stable homotopy I: Calculating groups of stable maps*


