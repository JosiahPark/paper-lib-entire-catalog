# Equivariant

Area `PaperLib.AlgebraicTopology.Equivariant` of DeepMind's PaperLib: 35 modules, 2,090 public theorems, 608 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AugComplex/Basic` | 72 | Equivariant $\mathbb{F}_2$-Chain Complexes and the Chain-Level Borsuk--Ulam Obstruction |
| `Bordism/FormalGroupEuler` | 38 | Formal-Group Borel Euler Classes, Localization Injectivity, and Pole Cancellation |
| `Bordism/GysinProjectiveBorel` | 24 | Miščenko–Gysin Formal-Group Pushforwards and Projective Bundle Borel Series |
| `Bordism/NormalDataRing` | 39 | Normal-Data Laurent–Polynomial Algebras, Whitney Antipodes, and the Geometric Cone |
| `Bordism/PullbackCriterion` | 32 | Adjacent-Family Exactness, Fixed-Point Pullback Squares, and Mackey Transfer Obstructions |
| `Bordism/SubgroupFamily` | 43 | Isotropy Families, Proper Classifying Suspensions, and Representation Sphere Fixed Points |
| `BorelConstruction` | 94 | Borel Homotopy Quotients, Cartan--Borel Collapse, and Borel Equivariant Cohomology |
| `BredonCohomology/Basic` | 25 | Bredon Singular Chain Presheaves, Cohomology, Bifunctoriality, and Homotopy Invariance |
| `BredonCohomology/Coefficients` | 23 | Bredon Coefficient Systems and the Linear Orbit Yoneda Lemma |
| `BredonCohomology/DimensionAxiom` | 14 | Discrete G-Space Contraction, the Bredon Dimension Axiom, and Skyscraper Separation |
| `BurnsideTambara` | 6 | Burnside Tambara Functor of the Cyclic Group of Order Two |
| `CyclicMackey/Functors` | 61 | Parametrized Integer and Quotient Mackey Functors on Cyclic Prime-Power Groups |
| `CyclicMackey/Subgroups` | 29 | Subgroup Lattice of Cyclic Prime-Power Groups |
| `CyclicRep/PLocal` | 118 | The $p$-Local Virtual Representation Group `CyclicPLocalRep k` and Bridge from $RO(C_{p^k})$ |
| `CyclicRep/PlaneRep` | 36 | Real Cyclic Representations, Character Identities, and Fixed-Point Parity in $RO(C_N)$ |
| `CyclicRep/TwoLocal` | 54 | Real Sign Representations, $2^n$-Order Decompositions, and Equivariant Spheres |
| `CyclicSliceCategory` | 25 | Cyclic Mackey Pullbacks and $t$-Structure Slice Categories |
| `EquivariantMackeySpectra` | 8 | Dress–Green and Tambara Functors on Finite Groups |
| `EquivariantMorseBetti` | 70 | Equivariant Discrete Morse Theory and Simplicial Collapses |
| `GKMGraph/Basic` | 84 | Abstract GKM Graphs with Legs, Subgraph Lattices, and Connection Uniqueness |
| `GKMGraph/Cohomology` | 77 | Graph Equivariant Cohomology, Walk Congruence, and Homogeneous Graded Decomposition |
| `MackeyAbelian` | 4 | Abelian and Derived Category Structure on Dress–Green Mackey Functors |
| `MackeyFunctor` | 69 | Dress–Green Mackey Functors, Double-Coset Decomposition, and Orbit-Category Bridges |
| `MackeyOperations` | 66 | Restriction, Weyl-Trivial Induction, and Shift Kernels on Mackey Functors |
| `MackeyPullback` | 12 | Pullback of Dress–Green Mackey Functors Along Injective Group Homomorphisms |
| `SubgroupTransfer/Basic` | 117 | Categorical and Equivariant Subgroup Transfer Systems |
| `SubgroupTransfer/Compatibility` | 73 | Compatible Transfer Systems, Maximal Compatibility, and Quotient Inflation |
| `SubgroupTransfer/Properties` | 82 | Structural Properties of Transfer Systems: Saturation, Disklikeness, Tulip Systems, and Complexity |
| `SubgroupTransfer/SingleRestriction` | 124 | Restriction Posets, Compatibility Failures, and the Single-Restriction Conjecture |
| `TorusSubgroups` | 159 | Connected Subgroups, Virtual Representations, Euler Classes, and Rank-1 Divisors of a Torus |
| `TransferSystem` | 116 | Equivariant Transfer Systems, Saturated Hulls, Compatible Pairs, and Chain Enumeration |
| `TransferSystem/Basic` | 93 | Transfer and Cotransfer Subcategories, Lattice Squares, and Lifting Self-Duality |
| `TransferSystem/Bousfield` | 44 | Left and Right Bousfield Localizations and the Golden Arrows Theorem on Finite Lattices |
| `TransferSystem/ModelStructure` | 75 | Decomposability, Weak Equivalence Properties, and Model Structures on Finite Lattices |
| `TriangulatedSliceTower` | 84 | Triangulated Slice Filtrations, Slice Towers, and Finite Tower Recognition |

### Equivariant $\mathbb{F}_2$-Chain Complexes and the Chain-Level Borsuk--Ulam Obstruction

`PaperLib.AlgebraicTopology.Equivariant.AugComplex.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/AugComplex/Basic.lean) · 72 public theorems · 15 definitions · 1,295 lines

This module develops the homological algebra of $\mathbb{N}$-indexed augmented chain complexes over `ZMod 2` equipped with an augmentation-preserving chain involution (`AlgebraicTopology.ZModTwoAugComplex`), the associated norm operator `ν = id + T` (`AlgebraicTopology.ZModTwoAugComplex.normOp`), equivariant augmentation-preserving chain maps (`AlgebraicTopology.ZModTwoAugComplexHom`), and the algebraic chain-level Borsuk--Ulam obstruction (the $\mathbb{Z}/2\mathbb{Z}$-case of Dold's chain-level theorem), together with concrete `[Nontrivial]` cellular sphere witnesses and hypothesis-sharpness counterexamples.

**Main declarations**

- **Augmented $\mathbb{F}_2$-complexes with involution and norm operators**: `AlgebraicTopology.ZModTwoAugComplex`, `AlgebraicTopology.ZModTwoAugComplex.normOp`, `AlgebraicTopology.ZModTwoAugComplex.normOp_def`, `AlgebraicTopology.ZModTwoAugComplex.normOp_apply`, `AlgebraicTopology.ZModTwoAugComplex.normOp_comp_normOp`, `AlgebraicTopology.ZModTwoAugComplex.d_comp_normOp`, `AlgebraicTopology.ZModTwoAugComplex.aug_comp_normOp`, `AlgebraicTopology.ZModTwoAugComplex.range_normOp_le_ker_normOp`, `AlgebraicTopology.ZModTwoAugComplex.ker_normOp_eq_range_iff`.
- **Equivariant augmentation-preserving chain maps**: `AlgebraicTopology.ZModTwoAugComplexHom`, `AlgebraicTopology.ZModTwoAugComplexHom.id`, `AlgebraicTopology.ZModTwoAugComplexHom.comp`, `AlgebraicTopology.ZModTwoAugComplexHom.comm_normOp`.
- **Chain-level Borsuk--Ulam obstruction**: `AlgebraicTopology.no_equivariant_aug_chainMap` (unbundled chain map), `AlgebraicTopology.ZModTwoAugComplexHom.isEmpty_of_exact` (bundled `IsEmpty` theorem).
- **Cellular sphere and sharpness witnesses**: `AlgebraicTopology.sphereSubmodule`, `AlgebraicTopology.sphereCellularComplex`, `AlgebraicTopology.isEmpty_sphereCellularComplexHom`, `AlgebraicTopology.isEmpty_sphereCellularComplexHom_zero`, `AlgebraicTopology.isEmpty_sphereCellularComplexHom_one`, `AlgebraicTopology.pointSubmodule`, `AlgebraicTopology.pointCellularComplex`, `AlgebraicTopology.toPointCellularComplex`, `AlgebraicTopology.sharpness_normExact_fixedPoint_zero`, `AlgebraicTopology.intervalSubmodule`, `AlgebraicTopology.intervalCellularComplex`, `AlgebraicTopology.sphereTwoToIntervalHom`, `AlgebraicTopology.sharpness_normExact_fixedCell_one`, `AlgebraicTopology.sharpness_sourceExact_one`, `AlgebraicTopology.sharpness_augExact_zero`, `AlgebraicTopology.sharpness_vanish_zero`, `AlgebraicTopology.zeroAugSubmodule`, `AlgebraicTopology.zeroAugComplex`, `AlgebraicTopology.sharpness_augSurj_zero`.

**Literature-linked results**

- *theorem, close match* — Characteristic-2 identities τ ∘ τ = 0 and ∂ ∘ τ = τ ∘ ∂, Smith exactness criterion ker τ = im τ for free ℤ/2ℤ-cells, and failure of norm exactness on fixed cells. (4 declarations; Borel 1961; Dold 1983; Matoušek 2008)

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Bredon 1972](https://doi.org/10.1016/s0079-8169(08)x6007-6), *Introduction to Compact Transformation Groups*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Borel 1961](https://doi.org/10.1515/9781400882670), *Seminar on Transformation Groups*; [Dold 1983](https://doi.org/10.1090/conm/019/711043), *Simple proofs of some Borsuk-Ulam results*


### Formal-Group Borel Euler Classes, Localization Injectivity, and Pole Cancellation

`PaperLib.AlgebraicTopology.Equivariant.Bordism.FormalGroupEuler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/Bordism/FormalGroupEuler.lean) · 38 public theorems · 10 definitions · 671 lines

Unified Borel Euler-class localization theory for equivariant bordism of compact tori $G = (S^1)^r$ and finite elementary abelian $2$-groups $G = (\mathbb{Z}/2\mathbb{Z})^k$ over a commutative one-dimensional formal group law $F$:

1. Formal-group coordinate points (`PaperLib.AlgebraicTopology.borelCoordPoint`), torus Borel Euler power series $e_F(\mu) = [\mu_1]_F(C_1) +_F \dots +_F [\mu_r]_F(C_r)$ (`PaperLib.AlgebraicTopology.torusBorelEuler`), formal-group additivity and inversion, degree-$1$ coefficient formula $[C_i] e_F(\mu) = \mu_i$, nonvanishing for $\mu \neq 0$ over characteristic-zero rings, and injectivity of the torus Borel Euler localization (`PaperLib.AlgebraicTopology.injective_torusBorelLocalization`).
2. Elementary-abelian $2$-group Borel Euler power series $e_F^{(2)}(\alpha)$ (`PaperLib.AlgebraicTopology.elemTwoBorelEuler`) for formal group laws of exponent two ($[2]_F = 0$), $\mathbb{Z}/2\mathbb{Z}$-additivity under $+_F$, degree-$1$ coefficient formula, nonvanishing for $\alpha \neq 0$, and injectivity of the elementary-abelian Borel Euler localization (`PaperLib.AlgebraicTopology.injective_elemTwoBorelLocalization`).
3. Formal-group inverse pole cancellation (`PaperLib.AlgebraicTopology.poleCancelSeries`, `PaperLib.AlgebraicTopology.poleCancelSubst`, `PaperLib.AlgebraicTopology.mk_one_add_mk_one_subst_addInvX_eq_algebraMap`): for any substitutable $u$ with $u, i_F(u) \in S$, $u^{-1} + i_F(u)^{-1}$ lies in the image of $R\llbracket C \rrbracket$ with constant term $-[X^2] i_F(X)$, together with the universal localized normal-data homomorphism (`PaperLib.AlgebraicTopology.localizedNormalDataAlgHom`).

**Main definitions**

- `PaperLib.AlgebraicTopology.borelCoordPoint`, `PaperLib.AlgebraicTopology.torusBorelEulerPoint`, `PaperLib.AlgebraicTopology.torusBorelEuler`, `PaperLib.AlgebraicTopology.torusBorelEulerSubmonoid`.
- `PaperLib.AlgebraicTopology.elemTwoBorelEulerPoint`, `PaperLib.AlgebraicTopology.elemTwoBorelEuler`, `PaperLib.AlgebraicTopology.elemTwoBorelEulerSubmonoid`.
- `PaperLib.AlgebraicTopology.poleCancelSeries`, `PaperLib.AlgebraicTopology.poleCancelSubst`, `PaperLib.AlgebraicTopology.localizedNormalDataAlgHom`.

**Main results**

- `PaperLib.AlgebraicTopology.torusBorelEuler_add`, `PaperLib.AlgebraicTopology.torusBorelEuler_neg`, `PaperLib.AlgebraicTopology.coeff_single_one_torusBorelEuler`, `PaperLib.AlgebraicTopology.torusBorelEulerSubmonoid_le_nonZeroDivisors`, `PaperLib.AlgebraicTopology.injective_torusBorelLocalization`: formal-group additivity, linear-term formula, regularity, and localization injectivity for torus Borel Euler classes.
- `PaperLib.AlgebraicTopology.elemTwoBorelEuler_add`, `PaperLib.AlgebraicTopology.coeff_single_one_elemTwoBorelEuler`, `PaperLib.AlgebraicTopology.elemTwoBorelEulerSubmonoid_le_nonZeroDivisors`, `PaperLib.AlgebraicTopology.injective_elemTwoBorelLocalization`: $\mathbb{Z}/2\mathbb{Z}$- additivity, linear-term formula, regularity, and localization injectivity for elementary-abelian $2$-group Borel Euler classes.
- `PaperLib.AlgebraicTopology.X_add_addInvX_eq_mul_poleCancelSeries`, `PaperLib.AlgebraicTopology.add_subst_addInvX_eq_mul_poleCancelSubst`, `PaperLib.AlgebraicTopology.mk_one_add_mk_one_subst_addInvX_eq_algebraMap`: conjugate Euler pole cancellation in arbitrary localizations.

**Literature-linked results**

- *theorem, close match* — Regularity (non-zero-divisor property) of nontrivial formal-group Euler classes over integral domains, injectivity of Euler localization for tori and elementary abelian 2-groups, and formal-group pole cancellation. (4 declarations; Quillen 1971; tom Dieck 1970; Stong 1970; Sinha 2001)

**Sources**: [Conner & Floyd 1964](https://doi.org/10.1007/978-3-662-41633-4), *Differentiable Periodic Maps*; [tom Dieck 1979](https://doi.org/10.1007/bfb0085965), *Transformation Groups and Representation Theory*; [May, Cole, Comezana et al. 1996](https://doi.org/10.1090/cbms/091), *Equivariant Homotopy and Cohomology Theory*; [Quillen 1969](https://doi.org/10.1090/s0002-9904-1969-12401-8), *On the formal group laws of unoriented and complex cobordism theory*; [Quillen 1971](https://doi.org/10.1016/0001-8708(71)90041-7), *Elementary proofs of some results of cobordism theory using Steenrod operations*; [tom Dieck 1970](https://doi.org/10.1016/0040-9383(70)90058-3), *Bordism of G-manifolds and integrality theorems*; [Sinha 2001](https://doi.org/10.1353/ajm.2001.0028), *Computations of complex equivariant bordism rings*; [Stong 1970](https://doi.org/10.1215/s0012-7094-70-03793-2), *Equivariant bordism and (Z2)k actions*


### Miščenko–Gysin Formal-Group Pushforwards and Projective Bundle Borel Series

`PaperLib.AlgebraicTopology.Equivariant.Bordism.GysinProjectiveBorel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/Bordism/GysinProjectiveBorel.lean) · 24 public theorems · 12 definitions · 1,071 lines

Flags: 2 formalization caveats

For any commutative ring $R$ and commutative one-dimensional formal group law $F \in R\llbracket X, Y \rrbracket$, we construct the universal Miščenko–Gysin projective bundle series $H_{F, d}(U) \in R\llbracket U \rrbracket$ ($d \ge 1$) via Weierstrass division of $F(X, U)$ and $\omega_F(X) = F_X(0, X)^{-1}$ along the formal-inverse locus $X = i_F(U)$, proving the exact localization pole-cancellation identity in $(S^{-1} B)\llbracket X \rrbracket$: $$[X^{d - 1}]\bigl(\omega_F(X) \cdot \lambda(X +_F u)^{-1}\bigr) + \lambda(i_F(u))^{-d} = \lambda\bigl(H_{F, d}(u)\bigr).$$ Evaluating at $u = 0$ yields $H_{F, d}(0) = [X^d] \omega_F(X) = [\mathbb{C}P^d]_F$, while over `TauCeti.LazardRing.formalGroup` a first-order coordinate deformation over `DualNumber ℤ` proves $[U^3](H_{F, 2}(U) - H_{F, 2}(i_F(U))) \neq 0$, separating conjugate projective bundles $\mathbb{P}(\mathbb{C}^2 \oplus \rho_1)$ and $\mathbb{P}(\mathbb{C}^2 \oplus \rho_{-1})$.

**Main definitions**

- `PaperLib.AlgebraicTopology.bivarSliceX0`, `PaperLib.AlgebraicTopology.bivarToIteratedRingHom`, `PaperLib.AlgebraicTopology.shiftBivarX0`, `PaperLib.AlgebraicTopology.weierstrassDivAddInv`: iterated univariate slice homomorphism, $X_0$-shift operator, and Weierstrass division along $X_0 = i_F(X_1)$ in $R\llbracket X_0, X_1 \rrbracket$.
- `PaperLib.AlgebraicTopology.formalGroupWeierstrassQuot`, `PaperLib.AlgebraicTopology.gysinProjectiveUnivBivar`, `PaperLib.AlgebraicTopology.gysinProjectiveUnivSeries`: formal-group Weierstrass quotient $Q_F(X_0, X_1)$, universal Gysin series $H_F(X_0, X_1)$, and univariate slices $H_{F, m + 1}(U) \in R\llbracket U \rrbracket$.
- `PaperLib.AlgebraicTopology.gysinProjectiveBorelSeries`, `PaperLib.AlgebraicTopology.localizedFormalAddSeries`, `PaperLib.AlgebraicTopology.gysinNormalVarLocTarget`: projective bundle Borel series $H_{F, d}(u)$, localized addition series $\lambda(X +_F u)$, and localized Gysin pushforward $[X^{d - 1}](\omega_F(X) \cdot \lambda(X +_F u)^{-1})$.

**Main results**

- `PaperLib.AlgebraicTopology.mul_weierstrassDivAddInv`, `PaperLib.AlgebraicTopology.mul_formalGroupWeierstrassQuot`, `PaperLib.AlgebraicTopology.constantCoeff_formalGroupWeierstrassQuot`: Weierstrass division identity and normalization $Q_F(0, 0) = 1$.
- `PaperLib.AlgebraicTopology.invariantDifferential_eq_quot_add_mul_gysin`, `PaperLib.AlgebraicTopology.constantCoeff_gysinProjectiveUnivSeries`: Miščenko–Gysin decomposition $\omega_F(X_0) = Q_F(X_0, X_1) + F(X_0, X_1) H_F(X_0, X_1)$ and specialization $H_{F, m + 1}(0) = [X^{m + 1}] \omega_F(X)$.
- `PaperLib.AlgebraicTopology.gysinNormalVarLocTarget_one`, `PaperLib.AlgebraicTopology.gysinNormalVarLocTarget_add_inv_pow_eq_algebraMap`: exact formal-group Euler pole cancellation for all $d \ge 1$.
- `PaperLib.AlgebraicTopology.lazardGysinTwo_ne_subst_addInvX`: universal asymmetry $H_{F_{\mathrm{univ}}, 2}(U) \neq H_{F_{\mathrm{univ}}, 2}(i_F(U))$ over `TauCeti.LazardRing`.

**Literature-linked results**

- *theorem, close match* — Quillen's formal-group residue identity along ℂP^{d-1} and pole-cancelling integrality of Gysin pushforwards of projective bundles. (4 declarations; Quillen 1969; Quillen 1971; tom Dieck 1970)

**Sources**: [Conner & Floyd 1964](https://doi.org/10.1007/978-3-662-41633-4), *Differentiable Periodic Maps*; [tom Dieck 1979](https://doi.org/10.1007/bfb0085965), *Transformation Groups and Representation Theory*; [Quillen 1969](https://doi.org/10.1090/s0002-9904-1969-12401-8), *On the formal group laws of unoriented and complex cobordism theory*; [Quillen 1971](https://doi.org/10.1016/0001-8708(71)90041-7), *Elementary proofs of some results of cobordism theory using Steenrod operations*; [tom Dieck 1970](https://doi.org/10.1016/0040-9383(70)90058-3), *Bordism of G-manifolds and integrality theorems*


### Normal-Data Laurent–Polynomial Algebras, Whitney Antipodes, and the Geometric Cone

`PaperLib.AlgebraicTopology.Equivariant.Bordism.NormalDataRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/Bordism/NormalDataRing.lean) · 39 public theorems · 32 definitions · 1,072 lines

Unified algebraic infrastructure for the tom Dieck–Sinha–Hanke–Firsching fixed-point normal-data rings in both complex unitary bordism ($R = \mathrm{MU}_*$) and real unoriented bordism ($R = \mathrm{MO}_*$):

1. The representation Laurent group ring $A(J) = \mathbb{Z}[\mathbb{Z}^{(J)}]$ (`PaperLib.AlgebraicTopology.RepLaurentRing`) with mutually inverse Euler generators $e_V$ and $e_V^{-1}$, the classifying polynomial algebra $B_R(J) = R[X_{V, m}]_{V \in J, m \ge 1}$ (`PaperLib.AlgebraicTopology.ClassifyingPolyRing`), the fixed-point tensor algebra $T_R(J)$ (`PaperLib.AlgebraicTopology.FixedPointTensorRing`), and its canonical isomorphism with $B_R(J) \otimes_{\mathbb{Z}} A(J)$ (`PaperLib.AlgebraicTopology.tensorRepLaurentAlgEquiv`).
2. The normal-data Laurent–polynomial algebra $\Lambda_R(\rho) = R[e_V, e_V^{-1}, Y_{V, d}]$ (`PaperLib.AlgebraicTopology.NormalDataRing`, $d \ge \rho(V) + 1$) and the Kochman–Sinha–Hanke–Firsching $R$-algebra isomorphism $\Xi_\rho : T_R(J) \simeq_R \Lambda_R(\rho)$ (`PaperLib.AlgebraicTopology.kochmanNormalDataAlgEquiv`) sending $X_{V, m} \mapsto Y_{V, \rho(V) + m} e_V$ and $Y_{V, d} \leftrightarrow X_{V, d - \rho(V)} e_V^{-1}$, preserving weighted degrees.
3. The Whitney-sum $H$-space antipode $\nu : B_R(J) \simeq_R B_R(J)$ (`PaperLib.AlgebraicTopology.whitneyAntipodeAlgEquiv`) and transported normal-data involution $\iota : \Lambda_R(\rho) \simeq_R \Lambda_R(\rho)$ (`PaperLib.AlgebraicTopology.normalDataInvolution`), proving $\nu^2 = \mathrm{id}$, $\iota^2 = \mathrm{id}$, $\iota(e_V^{\pm 1}) = e_V^{\pm 1}$, $\iota(Y_{V, \rho(V)+1}) = -Y_{V, \rho(V)+1}$, and $\iota(Y_{V, \rho(V)+2}) = Y_{V, \rho(V)+1}^2 e_V - Y_{V, \rho(V)+2}$ (showing $\iota \neq \mathrm{id}$ over every nontrivial coefficient ring $R$, including characteristic $2$).
4. The geometric cone $\Gamma_R(\rho) = R[e_V^{-1}, Y_{V, d}]$ (`PaperLib.AlgebraicTopology.GeometricConeRing`), injectivity and support characterization of $\mathrm{incl} : \Gamma_R(\rho) \to \Lambda_R(\rho)$, and the exact Grassmannian factor-degree criterion (`PaperLib.AlgebraicTopology.kochman_mem_range_geometricConeIncl_iff`).

**Main definitions**

- `PaperLib.AlgebraicTopology.RepLaurentRing`, `PaperLib.AlgebraicTopology.repEuler`, `PaperLib.AlgebraicTopology.repEulerInv`, `PaperLib.AlgebraicTopology.ClassifyingPolyRing`, `PaperLib.AlgebraicTopology.classifyingGen`, `PaperLib.AlgebraicTopology.FixedPointTensorRing`, `PaperLib.AlgebraicTopology.tensorRepLaurentAlgEquiv`.
- `PaperLib.AlgebraicTopology.NormalDataVar`, `PaperLib.AlgebraicTopology.NormalDataRing`, `PaperLib.AlgebraicTopology.normalEuler`, `PaperLib.AlgebraicTopology.normalEulerInv`, `PaperLib.AlgebraicTopology.normalVar`, `PaperLib.AlgebraicTopology.kochmanNormalDataAlgEquiv`.
- `PaperLib.AlgebraicTopology.whitneyAntipodeSeq`, `PaperLib.AlgebraicTopology.whitneyAntipode`, `PaperLib.AlgebraicTopology.whitneyAntipodeAlgEquiv`, `PaperLib.AlgebraicTopology.normalDataInvolution`.
- `PaperLib.AlgebraicTopology.GeometricConeRing`, `PaperLib.AlgebraicTopology.geometricConeIncl`, `PaperLib.AlgebraicTopology.HasFactorDegreeLE`, `PaperLib.AlgebraicTopology.projectiveBundleConeElem`.

**Main results**

- `PaperLib.AlgebraicTopology.normalDataMonomialDeg_kochman_step`: degree preservation of the Kochman–Sinha–Hanke–Firsching substitution.
- `PaperLib.AlgebraicTopology.whitneyAntipode_involutive`, `PaperLib.AlgebraicTopology.normalDataInvolution_involutive`, `PaperLib.AlgebraicTopology.normalDataInvolution_ne_refl`: order-two involutivity and nontriviality of the Whitney antipode and normal-data involution.
- `PaperLib.AlgebraicTopology.injective_geometricConeIncl`, `PaperLib.AlgebraicTopology.mem_range_geometricConeIncl_iff`, `PaperLib.AlgebraicTopology.kochman_mem_range_geometricConeIncl_iff`, `PaperLib.AlgebraicTopology.geometricConeIncl_projectiveBundleConeElem_of_two_le`: injectivity of the geometric cone inclusion, exact Grassmannian factor-degree characterization, and projective-bundle realizations.

**Literature-linked results**

- *theorem, close match* — Involutivity of the Whitney formal-power-series antipode and normal-data dualization involution, injectivity of the geometric normal-bundle cone inclusion, and realization of projective-bundle fixed-point classes. (4 declarations; tom Dieck 1970; Conner & Floyd 1964; Sinha 2001)

**Sources**: [Conner & Floyd 1964](https://doi.org/10.1007/978-3-662-41633-4), *Differentiable Periodic Maps*; [tom Dieck 1979](https://doi.org/10.1007/bfb0085965), *Transformation Groups and Representation Theory*; [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [tom Dieck 1970](https://doi.org/10.1016/0040-9383(70)90058-3), *Bordism of G-manifolds and integrality theorems*; [Sinha 2001](https://doi.org/10.1353/ajm.2001.0028), *Computations of complex equivariant bordism rings*


### Adjacent-Family Exactness, Fixed-Point Pullback Squares, and Mackey Transfer Obstructions

`PaperLib.AlgebraicTopology.Equivariant.Bordism.PullbackCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/Bordism/PullbackCriterion.lean) · 32 public theorems · 15 definitions · 913 lines

Domain-general homological and categorical criteria underlying geometric versus homotopy-theoretic equivariant bordism:

1. Adjacent-family Conner–Floyd / tom Dieck exactness criteria (`PaperLib.AlgebraicTopology.injective_relMap_iff_eq_zero`, `PaperLib.AlgebraicTopology.injective_comp_relMap_iff_eq_zero`, `PaperLib.AlgebraicTopology.surjective_boundary_iff_eq_zero`, `PaperLib.AlgebraicTopology.geomPush_eq_zero_of_homPush_eq_zero`).
2. Categorical pullback bridge `PaperLib.AlgebraicTopology.isPullback_commRingCat_of_existsUnique` in `CommRingCat`, the two-row exact-ladder fixed-point pullback theorem (`PaperLib.AlgebraicTopology.fixedPointLadder_comm`, `PaperLib.AlgebraicTopology.injective_geomFixedPoint_of_ladder`, `PaperLib.AlgebraicTopology.fixedPointLadder_existsUnique`, `PaperLib.AlgebraicTopology.isPullback_fixedPointSquare_commRingCat`), and the optimal image-intersection $R$-algebra isomorphism `PaperLib.AlgebraicTopology.fixedPointIntersectionAlgEquiv`.
3. Universal Euler-class localization factorization (`PaperLib.AlgebraicTopology.eulerLocalizationLiftAlgHom`, `PaperLib.AlgebraicTopology.eulerLocalizationLiftAlgHom_unique`, `PaperLib.AlgebraicTopology.injective_of_eulerLocalizationLift_injective`).
4. Bundling–integrality pasted pullback theorem (`PaperLib.AlgebraicTopology.bundlingIntegrality_existsUnique`, `PaperLib.AlgebraicTopology.isPullback_bundlingIntegrality_commRingCat`).
5. Dress–Green Mackey double-coset transfer obstruction to fixed-point injectivity on finite groups (`PaperLib.AlgebraicTopology.mackey_res_tr_top_eq_index_smul`, `PaperLib.AlgebraicTopology.mackey_transfer_ne_zero_mem_ker_of_proper_index`).
6. Relative disk-bundle polynomial algebra, relative Pontryagin–Thom transformation, Whitney-antipode square commutativity, and fiber-product exact-sequence realizations.

**Main definitions**

- `PaperLib.AlgebraicTopology.fixedPointIntersectionAlgEquiv`: canonical $R$-algebra isomorphism $\Omega \simeq_R \mathrm{im}(\phi_{\mathrm{hom}}') \cap \mathrm{im}(\mathrm{incl})$.
- `PaperLib.AlgebraicTopology.eulerLocalizationLiftAlgHom`: universal $R$-algebra lift to an Euler-class localization.
- `PaperLib.AlgebraicTopology.fixedPointComponentTensor`, `PaperLib.AlgebraicTopology.DiskBundleGen`, `PaperLib.AlgebraicTopology.RelGeomBordism`, `PaperLib.AlgebraicTopology.kappaGeomAlgEquiv`, `PaperLib.AlgebraicTopology.kappaHomAlgEquiv`, `PaperLib.AlgebraicTopology.relPontryaginThom`: relative disk-bundle bordism model and fixed-point comparison maps.
- `PaperLib.AlgebraicTopology.fiberProdSubalgebra`, `PaperLib.AlgebraicTopology.fiberProdFst`, `PaperLib.AlgebraicTopology.fiberProdSnd`, `PaperLib.AlgebraicTopology.fiberProdMapRight`, `PaperLib.AlgebraicTopology.fiberProdBdryHom`: fiber-product $R$-subalgebra and boundary homomorphism.

**Main results**

- `PaperLib.AlgebraicTopology.injective_relMap_iff_eq_zero`, `PaperLib.AlgebraicTopology.injective_comp_relMap_iff_eq_zero`, `PaperLib.AlgebraicTopology.surjective_boundary_iff_eq_zero`, `PaperLib.AlgebraicTopology.geomPush_eq_zero_of_homPush_eq_zero`: adjacent-family exactness criteria.
- `PaperLib.AlgebraicTopology.isPullback_commRingCat_of_existsUnique`, `PaperLib.AlgebraicTopology.fixedPointLadder_existsUnique`, `PaperLib.AlgebraicTopology.isPullback_fixedPointSquare_commRingCat`: exact-ladder fixed-point pullback criterion in `CommRingCat`.
- `PaperLib.AlgebraicTopology.eulerLocalizationLiftAlgHom_unique`, `PaperLib.AlgebraicTopology.injective_of_eulerLocalizationLift_injective`: localization factorization uniqueness and injectivity criterion.
- `PaperLib.AlgebraicTopology.bundlingIntegrality_existsUnique`, `PaperLib.AlgebraicTopology.isPullback_bundlingIntegrality_commRingCat`: pasted bundling–integrality pullback theorem.
- `PaperLib.AlgebraicTopology.mackey_res_tr_top_eq_index_smul`, `PaperLib.AlgebraicTopology.mackey_transfer_ne_zero_mem_ker_of_proper_index`: Mackey transfer obstruction to fixed-point injectivity.
- `PaperLib.AlgebraicTopology.fixedPointSum_mem_geometricConeRange`, `PaperLib.AlgebraicTopology.kappaSquare_comm`, `PaperLib.AlgebraicTopology.injective_relPontryaginThom`, `PaperLib.AlgebraicTopology.tomDieck_fixedPointSquare_comm_of_rank`, `PaperLib.AlgebraicTopology.exact_zero_fiberProdSnd`, `PaperLib.AlgebraicTopology.exact_fiberProdSnd_fiberProdBdryHom`: relative disk-bundle square commutativity and fiber-product exactness.

**Literature-linked results**

- *theorem, close match* — Pullback square criteria for injectivity of the Pontryagin–Thom map from geometric to homotopical equivariant bordism via fixed-point localization ladders and non-injectivity obstruction from odd-index Mackey transfers. (5 declarations; tom Dieck 1970; Bröcker & Hook 1972; Stong 1970; Sinha 2001)

**Sources**: [tom Dieck 1979](https://doi.org/10.1007/bfb0085965), *Transformation Groups and Representation Theory*; [Conner & Floyd 1964](https://doi.org/10.1007/978-3-662-41633-4), *Differentiable Periodic Maps*; [May, Cole, Comezana et al. 1996](https://doi.org/10.1090/cbms/091), *Equivariant Homotopy and Cohomology Theory*; [tom Dieck 1970](https://doi.org/10.1016/0040-9383(70)90058-3), *Bordism of G-manifolds and integrality theorems*; [Bröcker & Hook 1972](https://doi.org/10.1007/bf01187353), *Stable equivariant bordism*; [Stong 1970](https://doi.org/10.1215/s0012-7094-70-03793-2), *Equivariant bordism and (Z2)k actions*; [Sinha 2001](https://doi.org/10.1353/ajm.2001.0028), *Computations of complex equivariant bordism rings*


### Isotropy Families, Proper Classifying Suspensions, and Representation Sphere Fixed Points

`PaperLib.AlgebraicTopology.Equivariant.Bordism.SubgroupFamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/Bordism/SubgroupFamily.lean) · 43 public theorems · 13 definitions · 1,018 lines

Domain-general topological and group-theoretic foundations for equivariant bordism with restricted isotropy:

1. Possibly-empty closed isotropy subgroup families (`IsIsotropyFamily`), the all-closed-subgroups family $\mathcal{A}(G)$ (`allClosedSubgroups`) and proper-closed-subgroups family $\mathcal{P}(G)$ (`properClosedSubgroups`), bridges to `TauCeti.IsClosedSubgroupFamily` and `TauCeti.IsClosedClassifyingGSpace`, and boundary fixed-point disjointness for $(\mathcal{A}, \mathcal{P})$-manifolds (`hasIsotropyIn_properClosedSubgroups_iff_disjoint`).
2. Induced continuous $G$-actions on `TauCeti.UnreducedSuspension E`, characterization of $H$-fixed loci, the $S^0$ homeomorphism $(\overline{\Sigma} E)^G \simeq_t \mathrm{Bool}$ when $E^G = \emptyset$ (in particular for $E = E\mathcal{P}(G)$), and contractibility of $\overline{\Sigma}(E^H)$ and $(\overline{\Sigma} E)^H$ when $E^H$ is contractible.
3. Pointed $G$-actions on Alexandroff representation spheres `OnePoint W`, the fixed-point homeomorphism $S^{W^G} \simeq_t (S^W)^G$ on finite-dimensional normed representations, and the topological Euler-class nullhomotopy dichotomy ($e_W$ is pointed-nullhomotopic in $(S^W)^G$ if and only if $W^G \neq 0$).
4. Characterization of finite elementary abelian $2$-groups $G \cong (\mathbb{Z}/2\mathbb{Z})^k$ by exponent $2$ (`exists_mulEquiv_elementaryAbelianTwo_iff`) and existence of odd-index proper Sylow $2$-subgroups when $|G|$ is not a power of $2$.

**Main definitions**

- `PaperLib.AlgebraicTopology.IsIsotropyFamily`: possibly-empty closed isotropy subgroup families.
- `PaperLib.AlgebraicTopology.allClosedSubgroups`, `PaperLib.AlgebraicTopology.properClosedSubgroups`: the families $\mathcal{A}(G)$ and $\mathcal{P}(G)$ of all and proper closed subgroups.
- `PaperLib.AlgebraicTopology.HasIsotropyIn`: isotropy containment predicate on subsets of a $G$-set.
- `PaperLib.AlgebraicTopology.instMulActionUnreducedSuspension`, `PaperLib.AlgebraicTopology.instContinuousConstSMulUnreducedSuspension`: scoped continuous $G$-action on `TauCeti.UnreducedSuspension E`.
- `PaperLib.AlgebraicTopology.unreducedSuspensionFixedHomeomorphBool`, `PaperLib.AlgebraicTopology.unreducedSuspensionClassifyingProperFixedHomeomorphBool`, `PaperLib.AlgebraicTopology.unreducedSuspensionPUnitHomeomorphI`, `PaperLib.AlgebraicTopology.unreducedSuspensionFixedSubspaceHomeomorph`: fixed-point and model homeomorphisms for unreduced suspensions.
- `PaperLib.AlgebraicTopology.fixedPointSubmodule`, `PaperLib.AlgebraicTopology.instMulActionOnePoint`, `PaperLib.AlgebraicTopology.onePointFixedEquiv`, `PaperLib.AlgebraicTopology.onePointFixedHomeomorph`, `PaperLib.AlgebraicTopology.onePointEulerMap`, `PaperLib.AlgebraicTopology.onePointBaseMap`: fixed-point submodule, scoped pointed $G$-action on representation spheres `OnePoint W`, fixed-point homeomorphism, and Euler inclusion.

**Main results**

- `PaperLib.AlgebraicTopology.isIsotropyFamily_allClosedSubgroups`, `PaperLib.AlgebraicTopology.isIsotropyFamily_properClosedSubgroups`, `PaperLib.AlgebraicTopology.hasIsotropyIn_properClosedSubgroups_iff_disjoint`: calculus of closed isotropy families and fixed-point disjointness.
- `PaperLib.AlgebraicTopology.mem_fixedPoints_unreducedSuspension_iff`, `PaperLib.AlgebraicTopology.contractibleSpace_unreducedSuspension_of_contractibleSpace`, `PaperLib.AlgebraicTopology.contractibleSpace_fixedPoints_unreducedSuspension`: fixed loci and contractibility of unreduced suspensions.
- `PaperLib.AlgebraicTopology.homotopicRel_onePointEulerMap_iff_nontrivial`, `PaperLib.AlgebraicTopology.homotopicRel_fixedOnePointEulerMap_iff_nontrivial`: topological Euler-class nullhomotopy dichotomy.
- `PaperLib.AlgebraicTopology.exists_mulEquiv_elementaryAbelianTwo_iff`, `PaperLib.AlgebraicTopology.exists_proper_subgroup_odd_index_of_not_isPrimePow_two`: exponent-two characterization of $(\mathbb{Z}/2\mathbb{Z})^k$ and odd-index proper Sylow $2$-subgroups.

**Literature-linked results**

- *theorem, close match* — Characterization of fixed-point-free actions via the proper subgroup family, contractibility of H-fixed loci of unreduced suspensions when X^H ≠ ∅, fixed-point Euler-map nullhomotopy criterion, and characterization of elementary abelian 2-groups among finite groups. (5 declarations; tom Dieck 1987; Bröcker & Hook 1972; Stong 1970)

**Sources**: [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [tom Dieck 1979](https://doi.org/10.1007/bfb0085965), *Transformation Groups and Representation Theory*; [Conner & Floyd 1964](https://doi.org/10.1007/978-3-662-41633-4), *Differentiable Periodic Maps*; [Bröcker & Hook 1972](https://doi.org/10.1007/bf01187353), *Stable equivariant bordism*; [Stong 1970](https://doi.org/10.1215/s0012-7094-70-03793-2), *Equivariant bordism and (Z2)k actions*


### Borel Homotopy Quotients, Cartan--Borel Collapse, and Borel Equivariant Cohomology

`PaperLib.AlgebraicTopology.Equivariant.BorelConstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/BorelConstruction.lean) · 94 public theorems · 41 definitions · 1,151 lines

Functoriality, homotopy descent, trivial-action product decompositions, and quotient-covering Serre fibrations for balanced products $E \times_G X$, specialized to Milnor's universal $G$-space $EG$ over $BG$ to build the Borel homotopy quotient $X_G = EG \times_G X$, Borel equivariant homology $H_*^G(X; M)$ and cohomology $H^*_G(X; R, M)$ with its $H^*(BG; k)$ cup action, fixed-point section splittings, discrete regular collapse, the Cartan--Borel theorem, and `[Nontrivial]` witnesses.

**Main declarations**

- `TauCeti.BalancedProduct`: `mapEquivariant`, `homeomorphOfEquivariantHomeomorph`, `homotopyOfEquivariantHomotopy`, `homotopyEquivOfEquivariantHomotopyEquiv`, `trivialHomeomorphProd`, `quotientProj`, `quotientTrivialization`, `quotientFiberHomeomorph`, `mem_serreFibrations_quotientProj`.
- `AlgebraicTopology`: `borelSpace`, `borelMk`, `borelBaseProj`, `borelFiberIncl`, `borelMap`, `borelHomeomorph`, `borelChangeOfGroup`, `borelFixedSection`, `borelFixedLocusMap`, `borelHomology`, `borelHomologyMap`, `borelCohomology`, `borelCohomologyMap`, `borelBaseCohomologyPullback`, `borelCupAction`, `borelHomologyIsoOfEquivariantHomotopyEquiv`, `borelCohomologyIsoOfEquivariantHomotopyEquiv`, `borelCohomologyUniqueIsoGroupCohomology`, `borelHomologyUniqueIsoGroupHomology`, `borelSelfHomeomorph`, `instContractibleSpaceBorelSelf`, `borelQuotientProj`, `isWeakHomotopyEquivalence_borelQuotientProj`, `borelHomologyIsoOfQuotientCovering`, `borelCohomologyFieldEquivOfQuotientCovering`, `not_exists_borelSection_self`.

**Literature-linked results**

- *theorem, exact match* — Serre fibration property of EG ×_G X → BG, injectivity of H^*(BG) → H^*_G(X) when X^G ≠ ∅, acyclicity of EG ×_G G ≃ pt, and weak homotopy equivalence EG ×_G X → X/G for free covering actions. (5 declarations; Borel 1961; Milnor 1956; tom Dieck 1987)

**Sources**: [Borel 1961](https://doi.org/10.1515/9781400882670), *Seminar on Transformation Groups*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Bredon 1972](https://doi.org/10.1016/s0079-8169(08)x6007-6), *Introduction to Compact Transformation Groups*; [Milnor 1956](https://doi.org/10.2307/1970012), *Construction of Universal Bundles, II*; [Milnor 1956](https://doi.org/10.2307/1969609), *Construction of Universal Bundles, I*


### Bredon Singular Chain Presheaves, Cohomology, Bifunctoriality, and Homotopy Invariance

`PaperLib.AlgebraicTopology.Equivariant.BredonCohomology.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/BredonCohomology/Basic.lean) · 25 public theorems · 12 definitions · 405 lines

This module constructs Elmendorf's Bredon singular chain presheaf complex $C_*^{\mathrm{Orb}}(X; R)$ on `MulAction.OrbitCat G`, the Bredon cochain complex $C^*_G(X; M) = \mathrm{Hom}(C_*^{\mathrm{Orb}}(X; R), M)$, and Bredon equivariant cohomology $H^n_G(X; M)$ for a topological $G$-space $X$ and a contravariant Bredon coefficient system $M$. It establishes contravariant functoriality in equivariant maps, covariant functoriality in coefficient morphisms, bifunctorial commutativity, and $G$-equivariant homotopy invariance. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) with zero `sorry`.

**Main declarations**

- `AlgebraicTopology.bredonChainPresheafTerm`, `AlgebraicTopology.bredonChainPresheafComplex`, `AlgebraicTopology.bredonCochainComplex`, `AlgebraicTopology.bredonCohomology`: Bredon singular chain presheaf complex, cochain complex, and equivariant cohomology modules.
- `AlgebraicTopology.bredonCochainCoeffMap`, `AlgebraicTopology.bredonCohomologyCoeffMap`, `AlgebraicTopology.bredonChainPresheafMap`, `AlgebraicTopology.bredonCochainMap`, `AlgebraicTopology.bredonCohomologyMap`, `AlgebraicTopology.bredonCohomologyCoeffMap_comp_bredonCohomologyMap`: functoriality in coefficients and equivariant maps and bifunctoriality.
- `AlgebraicTopology.bredonChainPresheafHomotopy`, `AlgebraicTopology.bredonCochainHomotopy`, `AlgebraicTopology.bredonCohomologyMap_eq_of_equivariantHomotopic`, `AlgebraicTopology.bredonCohomologyIsoOfEquivariantHomotopyEquiv`: $G$-equivariant chain/cochain homotopies and homotopy invariance of Bredon cohomology.

**Literature-linked results**

- *theorem, exact match* — Bifunctoriality of singular Bredon cohomology in equivariant maps and coefficient morphisms and G-homotopy invariance. (3 declarations; Bredon 1967; May, Cole, Comezana et al. 1996)

**Sources**: [Bredon 1967](https://doi.org/10.1007/bfb0082690), *Equivariant Cohomology Theories*; [May, Cole, Comezana et al. 1996](https://doi.org/10.1090/cbms/091), *Equivariant Homotopy and Cohomology Theory*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*


### Bredon Coefficient Systems and the Linear Orbit Yoneda Lemma

`PaperLib.AlgebraicTopology.Equivariant.BredonCohomology.Coefficients` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/BredonCohomology/Coefficients.lean) · 23 public theorems · 10 definitions · 387 lines

This module defines contravariant and covariant Bredon coefficient systems on `MulAction.OrbitCat G`, together with constant, representation-hom, and free representable orbit presheaves. It establishes the representation fixed-point evaluation isomorphism $\mathrm{Hom}_G(G / H, V) \simeq_R V^H$ intertwining orbit morphisms with group action, and proves the $R$-linear orbit Yoneda isomorphism $\mathrm{Hom}_{\mathrm{Orb}_G^{\mathrm{op}}}(R[\mathrm{Hom}_{\mathrm{Orb}_G}(-, H)], M) \simeq_R M(H)$ with its bifunctorial naturality in both the coefficient presheaf $M$ and the orbit object $H$.

**Main declarations**

- `Representation.instDistribMulActionAsModule`, `Representation.instSMulCommClassAsModule`, `Representation.equivariantCosetHomLinearEquivFixed`, `Representation.equivariantCosetHomLinearEquivFixed_comp_eq`: $G$-action on `ρ.asModule` and representation fixed-point evaluation $\mathrm{Hom}_G(G / H, V) \simeq_R V^H$.
- `AlgebraicTopology.BredonContravariantCoeff`, `AlgebraicTopology.BredonCovariantCoeff`, `AlgebraicTopology.constBredonContravariantCoeff`, `AlgebraicTopology.constBredonCovariantCoeff`, `AlgebraicTopology.repEquivariantHomCoeff`: Bredon coefficient systems, constant coefficient systems, and representation-hom coefficient systems.
- `AlgebraicTopology.freeOrbitPresheaf`, `AlgebraicTopology.freeOrbitPresheafι`, `AlgebraicTopology.freeOrbitPresheafMap`, `AlgebraicTopology.orbitLinearYonedaEquiv`, `AlgebraicTopology.orbitLinearYonedaEquiv_naturality_coeff`, `AlgebraicTopology.orbitLinearYonedaEquiv_naturality_orbit`: free representable orbit presheaves and the $R$-linear orbit Yoneda isomorphism with covariant and contravariant naturality.

**Literature-linked results**

- *theorem, exact match* — Naturality of Hom_{O_G}(R[Hom_G(-, G/H)], M) ≃ₗ[R] M(G/H) in both the coefficient system M and the orbit G/H. (4 declarations; Bredon 1967; Elmendorf 1983)

**Sources**: [Bredon 1967](https://doi.org/10.1007/bfb0082690), *Equivariant Cohomology Theories*; [May, Cole, Comezana et al. 1996](https://doi.org/10.1090/cbms/091), *Equivariant Homotopy and Cohomology Theory*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Elmendorf 1983](https://doi.org/10.1090/s0002-9947-1983-0690052-0), *Systems of Fixed Point Sets*


### Discrete G-Space Contraction, the Bredon Dimension Axiom, and Skyscraper Separation

`PaperLib.AlgebraicTopology.Equivariant.BredonCohomology.DimensionAxiom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/BredonCohomology/DimensionAxiom.lean) · 14 public theorems · 12 definitions · 524 lines

This module proves cochain contraction of Bredon singular cochains on discrete $G$-spaces, derives the Bredon dimension axiom $H^0_G(G / H; M) \simeq_R M(H)$ and $H^{n+1}_G(G / H; M) = 0$ for every discrete orbit `MulAction.DiscreteOrbit G H`, and constructs the top-skyscraper coefficient system $M_\top$ separating underlying-homeomorphic discrete $G$-spaces by their degree-zero Bredon cohomology. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) with zero `sorry`.

**Main declarations**

- `MulAction.DiscreteOrbit`, `MulAction.DiscreteOrbit.fixedPointsEquiv`, `MulAction.isEmpty_fixedPoints_top_quotient_of_ne_top`, `MulAction.OrbitCat.isEmpty_hom_of_top_of_ne_top`: discrete left-coset $G$-space $G / H$ and emptiness of fixed points / orbit morphisms from the improper orbit $\langle \top \rangle$.
- `AlgebraicTopology.discreteFixedPointPresheaf`, `AlgebraicTopology.bredonChainPresheafIsoAlternatingConst`, `AlgebraicTopology.bredonDiscreteChainHomotopyEquiv`, `AlgebraicTopology.bredonDiscreteCochainHomotopyEquiv`, `AlgebraicTopology.bredonCohomologyZeroDiscreteIso`, `AlgebraicTopology.bredonCohomologyZeroDiscreteEquiv`, `AlgebraicTopology.isZero_bredonCohomology_succ_discrete`: contraction of Bredon singular chains and cochains on discrete $G$-spaces.
- `AlgebraicTopology.freeOrbitPresheafIsoDiscreteOrbit`, `AlgebraicTopology.bredonCohomologyZeroOrbitIso`, `AlgebraicTopology.bredonCohomologyZeroOrbitEquiv`, `AlgebraicTopology.isZero_bredonCohomology_succ_orbit`: the Bredon dimension axiom on discrete orbits $G / H$.
- `AlgebraicTopology.topSkyscraperBredonCoeff`, `AlgebraicTopology.topSkyscraperBredonCoeff_obj_top`, `AlgebraicTopology.isZero_topSkyscraperBredonCoeff_obj_of_ne_top`, `AlgebraicTopology.nontrivial_bredonCohomology_zero_orbit_top`, `AlgebraicTopology.isZero_bredonCohomology_zero_orbit_bot`, `AlgebraicTopology.exists_homeomorph_nontrivial_and_isZero_bredonCohomology`: top-skyscraper coefficient system and concrete separation of homeomorphic discrete $G$-spaces.

**Literature-linked results**

- *theorem, exact match* — Bredon's dimension axiom: vanishing of H^{n+1}_G(X; M) on discrete G-spaces and orbits G/H, evaluation H^0_G(G/H; M) ≅ M(G/H), and sensitivity of Bredon cohomology to isotropy on underlying-homeomorphic G-spaces. (4 declarations; Bredon 1967; May, Cole, Comezana et al. 1996)

**Sources**: [Bredon 1967](https://doi.org/10.1007/bfb0082690), *Equivariant Cohomology Theories*; [May, Cole, Comezana et al. 1996](https://doi.org/10.1090/cbms/091), *Equivariant Homotopy and Cohomology Theory*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*


### Burnside Tambara Functor of the Cyclic Group of Order Two

`PaperLib.AlgebraicTopology.Equivariant.BurnsideTambara` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/BurnsideTambara.lean) · 6 public theorems · 14 definitions · 805 lines

This module constructs the Burnside commutative Green functor and Burnside Tambara functor $\underline{A}(C_2)$ on the cyclic group $C_2 = \mathbb{Z}/2\mathbb{Z}$ in table-of-marks coordinates under standard Lean axioms, and proves the fundamental ring, restriction, transfer, and multiplicative norm identities:

- $[C_2]^2 = 2[C_2]$ and $[C_2] \ne 0$ in $\underline{A}(C_2)(C_2)$,
- $\mathrm{res}_e^{C_2}([C_2]) = 2 \cdot 1_e$, $\mathrm{tr}_e^{C_2}(1_e) = [C_2]$, and $\mathrm{res}_e^{C_2} \circ \mathrm{tr}_e^{C_2} = 2 \cdot \mathrm{id}$,
- $N_e^{C_2}(n \cdot 1_e) = n \cdot 1_{C_2} + \frac{n(n - 1)}{2}[C_2]$ for all $n \in \mathbb{Z}$.

**Main definitions**

- `PaperLib.AlgebraicTopology.Equivariant.burnsideC2Submodule`
- `PaperLib.AlgebraicTopology.Equivariant.burnsideCommGreenC2`
- `PaperLib.AlgebraicTopology.Equivariant.burnsideTambaraC2`
- `PaperLib.AlgebraicTopology.Equivariant.burnsideC2TopOne`
- `PaperLib.AlgebraicTopology.Equivariant.burnsideC2TopFree`
- `PaperLib.AlgebraicTopology.Equivariant.burnsideC2BotOne`

**Main results**

- `PaperLib.AlgebraicTopology.Equivariant.burnsideTambaraC2_mul_topFree`
- `PaperLib.AlgebraicTopology.Equivariant.burnsideTambaraC2_topFree_ne_zero`
- `PaperLib.AlgebraicTopology.Equivariant.burnsideTambaraC2_res_topFree`
- `PaperLib.AlgebraicTopology.Equivariant.burnsideTambaraC2_tr_botOne`
- `PaperLib.AlgebraicTopology.Equivariant.burnsideTambaraC2_res_tr`
- `PaperLib.AlgebraicTopology.Equivariant.burnsideTambaraC2_norm_botOne`

**Literature-linked results**

- *theorem, exact match* — Ring, restriction, transfer, and multiplicative Tambara norm identities on the C_2 Burnside Tambara functor. (5 declarations; Tambara 1993)

**Sources**: [May, Cole, Comezana et al. 1996](https://doi.org/10.1090/cbms/091), *Equivariant Homotopy and Cohomology Theory*; [Tambara 1993](https://doi.org/10.1080/00927879308824627), *On multiplicative transfer*


### Parametrized Integer and Quotient Mackey Functors on Cyclic Prime-Power Groups

`PaperLib.AlgebraicTopology.Equivariant.CyclicMackey.Functors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/CyclicMackey/Functors.lean) · 61 public theorems · 13 definitions · 922 lines

Dual constant Mackey functors `MackeyFunctor.constDual` on finite commutative groups, parametrized constant-value integer Mackey functors $\underline{\mathbb{Z}}(i, j)$, canonical inclusions $\underline{\mathbb{Z}}(i + j, j) \hookrightarrow \underline{\mathbb{Z}}$, and quotient Mackey functors $\underline{B}_{i, j}$ on cyclic prime-power groups `Multiplicative (ZMod (p ^ k))` for prime `p` and arbitrary `i, j : ℕ`.

**Main declarations**

- `AlgebraicTopology.MackeyFunctor.constDual`, `AlgebraicTopology.MackeyFunctor.isCohomological_constDual`: dual constant Mackey functor $\underline{A}^*$ on a finite commutative group.
- `AlgebraicTopology.cyclicIntResExp`, `AlgebraicTopology.cyclicIntTrExp`, `AlgebraicTopology.cyclicIntMackey`: parametrized integer Mackey functors $\underline{\mathbb{Z}}(i, j)$ for all `i, j : ℕ`, cohomologicality, step/multi-step formulas, and diagonal/dual identifications.
- `AlgebraicTopology.cyclicIntMackeyIncl`, `AlgebraicTopology.cyclicQuotExp`, `AlgebraicTopology.cyclicQuotMackey`, `AlgebraicTopology.cyclicQuotMackeyProj`, `AlgebraicTopology.cyclicQuotMackeyResEquiv`: canonical injection $\underline{\mathbb{Z}}(i + j, j) \hookrightarrow \underline{\mathbb{Z}}$, quotient Mackey functor $\underline{B}_{i, j}$, levelwise short exactness $0 \to \underline{\mathbb{Z}}(i + j, j) \to \underline{\mathbb{Z}} \to \underline{B}_{i, j} \to 0$, cohomologicality, cardinality, vanishing below `j`, restriction equivalences above `i + j`, and `[Nontrivial]` witnesses at `p = 3, k = 2`.

**Literature-linked results**

- *theorem, close match* — Cohomological property tr ∘ res = [K : H] of Z̲*, Z̲_{k,d}, and B_{k,d}, short exactness of 0 → Z̲_{k,d} → Z̲_{k,0} → B_{k,d} → 0, and bijective/injective restriction regimes on B_{k,d}. (5 declarations; Hill, Hopkins & Ravenel 2016; Thévenaz & Webb 1995)

**Sources**: [May, Cole, Comezana et al. 1996](https://doi.org/10.1090/cbms/091), *Equivariant Homotopy and Cohomology Theory*; [tom Dieck 1979](https://doi.org/10.1007/bfb0085965), *Transformation Groups and Representation Theory*; [Hill, Hopkins & Ravenel 2016](https://doi.org/10.4007/annals.2016.184.1.1), *On the nonexistence of elements of Kervaire invariant one*; [Thévenaz & Webb 1995](https://doi.org/10.1090/s0002-9947-1995-1261590-5), *The Structure of Mackey Functors*


### Subgroup Lattice of Cyclic Prime-Power Groups

`PaperLib.AlgebraicTopology.Equivariant.CyclicMackey.Subgroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/CyclicMackey/Subgroups.lean) · 29 public theorems · 3 definitions · 298 lines

Flags: 1 formalization caveat

Complete linear subgroup lattice for cyclic prime-power groups `Multiplicative (ZMod (p ^ k))` with prime `p`: canonical subgroups `cyclicPGroupSubgroup p k m`, order isomorphism `Fin (k + 1) ≃o Subgroup (Multiplicative (ZMod (p ^ k)))`, subgroup level function, meet/join formulas, and cardinality/index/relative-index identities.

**Main declarations**

- `AlgebraicTopology.cyclicPGroupSubgroup`: canonical subgroup $C_{p^m} \le C_{p^k}$ generated by `p ^ (k - m)` modulo `p ^ k` (clamping to `⊤` for `k ≤ m`).
- `AlgebraicTopology.cyclicPGroupSubgroup_inf`, `AlgebraicTopology.cyclicPGroupSubgroup_sup`, `AlgebraicTopology.index_cyclicPGroupSubgroup`: meet, join, and index formulas valid for all `p`.
- `AlgebraicTopology.cyclicPGroupSubgroupOrderIso`: order isomorphism `Fin (k + 1) ≃o Subgroup (Multiplicative (ZMod (p ^ k)))` for prime `p`.
- `AlgebraicTopology.cyclicPGroupSubgroupLevel`, `AlgebraicTopology.le_total_subgroup_cyclicPGroup`: unique level `m ≤ k` of any subgroup and linearity of the subgroup lattice.
- `AlgebraicTopology.natCard_cyclicPGroupSubgroup`, `AlgebraicTopology.relIndex_cyclicPGroupSubgroup`, `AlgebraicTopology.relIndex_eq_pow_level_sub`: cardinality and relative-index identities.

**Literature-linked results**

- *theorem, close match* — Linearity of the subgroup lattice of C_{p^k} for prime p, cardinality |C_{p^m}| = p^m, and relative subgroup index [K : H] = p^{level(K) - level(H)}. (5 declarations; Thévenaz & Webb 1995; Serre 1977)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Thévenaz & Webb 1995](https://doi.org/10.1090/s0002-9947-1995-1261590-5), *The Structure of Mackey Functors*; [Hill, Hopkins & Ravenel 2016](https://doi.org/10.4007/annals.2016.184.1.1), *On the nonexistence of elements of Kervaire invariant one*


### The $p$-Local Virtual Representation Group `CyclicPLocalRep k` and Bridge from $RO(C_{p^k})$

`PaperLib.AlgebraicTopology.Equivariant.CyclicRep.PLocal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/CyclicRep/PLocal.lean) · 118 public theorems · 15 definitions · 1,013 lines

Flags: 2 formalization caveats

This module constructs the canonical $p$-local virtual representation group `CyclicPLocalRep k` of $C_{p^k}$ ($p$ odd prime), equipped with generators `one`, `lam`, `lamNat`, regular and reduced regular classes `reg` and `redReg`, partial sums `sumLam`, fixed-point and total dimensions `fixedDim` and `dim`, effectiveness `IsEffective`, subrepresentation partial order, and subgroup restriction `res`. It establishes the canonical surjective additive homomorphism `toCyclicPLocalRep : repRing ℝ (Multiplicative (ZMod (p ^ k))) →+ CyclicPLocalRep k` with section `fromCyclicPLocalRep`, proves the $p$-adic valuation criterion for rotation representations and periodicity/bounds for `sumLam`, and provides concrete `[Nontrivial]` witnesses on $C_9$.

**Main declarations**

- **Algebraic structure and generators**: `AlgebraicTopology.CyclicPLocalRep`, `AlgebraicTopology.CyclicPLocalRep.one`, `AlgebraicTopology.CyclicPLocalRep.lam`, `AlgebraicTopology.CyclicPLocalRep.lamNat`, `AlgebraicTopology.CyclicPLocalRep.reg`, `AlgebraicTopology.CyclicPLocalRep.redReg`, and `AlgebraicTopology.CyclicPLocalRep.sumLam`.
- **Dimensions, effectiveness, order, and restriction**: `AlgebraicTopology.CyclicPLocalRep.fixedDim`, `AlgebraicTopology.CyclicPLocalRep.dim`, `AlgebraicTopology.CyclicPLocalRep.IsEffective`, `AlgebraicTopology.CyclicPLocalRep.res`, and `AlgebraicTopology.CyclicPLocalRep.res_reg`.
- **Bridge from $RO(C_{p^k})$ and periodicity**: `AlgebraicTopology.toCyclicPLocalRep`, `AlgebraicTopology.fromCyclicPLocalRep`, `AlgebraicTopology.toCyclicPLocalRep_surjective`, `AlgebraicTopology.toCyclicPLocalRep_cyclicPlaneRep_eq_iff`, `AlgebraicTopology.toCyclicPLocalRep_repRingRes`, `AlgebraicTopology.CyclicPLocalRep.sumLam_pow`, `AlgebraicTopology.CyclicPLocalRep.sumLam_add_pow`, `AlgebraicTopology.CyclicPLocalRep.sumLam_half_pred`, `AlgebraicTopology.CyclicPLocalRep.sumLam_pow_sub_one`, `AlgebraicTopology.CyclicPLocalRep.sumLam_le_two_smul_redReg`, `AlgebraicTopology.CyclicPLocalRep.sumLam_add_mul_pow`, `AlgebraicTopology.CyclicPLocalRep.sumLam_lt_p`, `AlgebraicTopology.CyclicPLocalRep.IsSupportedBelow`, and `AlgebraicTopology.CyclicPLocalRep.rotWeight`.
- **Concrete `[Nontrivial]` $C_9$ witnesses**: `AlgebraicTopology.reg_three_two_eq`, `AlgebraicTopology.dim_reg_three_two`, `AlgebraicTopology.fixedDim_reg_three_two`, and `AlgebraicTopology.exists_nontrivial_cyclicPLocalRep_witness`.

**Literature-linked results**

- *theorem, close match* — Basis decomposition in RO_p(C_{p^k}), inductive relation ∑_{r &lt; k} p^{k-1-r}(p-1)/2 · λ_r, support bounds for ρ̄_{p^k}, and inductive rotation-summand peeling. (4 declarations; Hill, Hopkins & Ravenel 2016; Serre 1977)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Hill, Hopkins & Ravenel 2016](https://doi.org/10.4007/annals.2016.184.1.1), *On the nonexistence of elements of Kervaire invariant one*


### Real Cyclic Representations, Character Identities, and Fixed-Point Parity in $RO(C_N)$

`PaperLib.AlgebraicTopology.Equivariant.CyclicRep.PlaneRep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/CyclicRep/PlaneRep.lean) · 36 public theorems · 8 definitions · 748 lines

Flags: 1 formalization caveat

This module constructs genuine finite-dimensional real representations of cyclic groups $C_N = \mathrm{Multiplicative}(\mathbb{Z}/N\mathbb{Z})$ in `FDRep ℝ (Multiplicative (ZMod N))` together with their classes in the real representation ring $RO(C_N) = \mathrm{TauCeti.repRing}\ \mathbb{R}\ (\mathrm{Multiplicative}(\mathrm{ZMod}\ N))$, proves periodicity, reflection symmetry, and the odd-order and prime-power regular-representation decompositions in $RO(C_N)$, and establishes integer subgroup fixed-point dimension homomorphisms and the odd-prime fixed-point parity theorem on $RO(C_{p^k})$.

**Main declarations**

- **Real cyclic representations**: `AlgebraicTopology.planeRotation`, `AlgebraicTopology.cyclicTrivRep`, `AlgebraicTopology.cyclicPlaneRepresentation`, `AlgebraicTopology.cyclicPlaneRep`, `AlgebraicTopology.cyclicRegRepresentation`, `AlgebraicTopology.cyclicRegRep`, and their character formulas.
- **Identities in $RO(C_N)$**: `AlgebraicTopology.of_cyclicTrivRep_eq_one`, `AlgebraicTopology.of_cyclicPlaneRep_zero`, `AlgebraicTopology.of_cyclicPlaneRep_add_period`, `AlgebraicTopology.of_cyclicPlaneRep_sub`, `AlgebraicTopology.sum_Icc_of_cyclicPlaneRep_eq_two_smul_regRep`, `AlgebraicTopology.of_cyclicRegRep_eq_triv_add_sum_planeRep_of_odd`, and `AlgebraicTopology.of_cyclicRegRep_prime_pow`.
- **Subgroup inclusions and fixed-point dimensions on $RO(C_{p^k})$**: `AlgebraicTopology.cyclicSubgroupHom`, `AlgebraicTopology.cyclicSubgroupHom_injective`, `AlgebraicTopology.repRingFixedDim`, `AlgebraicTopology.repRingFixedDim_of`, `AlgebraicTopology.repRingFixedDim_cyclicPlaneRep`, `AlgebraicTopology.repRingFixedDim_cyclicRegRep`, and the odd-prime parity theorem `AlgebraicTopology.two_dvd_repRingFixedDim_sub_succ`.

**Literature-linked results**

- *theorem, exact match* — Character formula tr R(θ) = 2 cos θ, decomposition [ρ_N] = 1 + ∑_{j=1}^{(N-1)/2} [λ(j)] in RO(C_N) for odd N, fixed-point dimension formula for λ(j), and evenness of dim V^H - dim V^K for odd-prime powers. (5 declarations; Serre 1977; Bröcker & tom Dieck 1985)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*


### Real Sign Representations, $2^n$-Order Decompositions, and Equivariant Spheres

`PaperLib.AlgebraicTopology.Equivariant.CyclicRep.TwoLocal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/CyclicRep/TwoLocal.lean) · 54 public theorems · 9 definitions · 997 lines

This module develops the $2$-local real representation theory of cyclic groups $C_N = \mathrm{Multiplicative}(\mathbb{Z}/N\mathbb{Z})$ in `FDRep ℝ (Multiplicative (ZMod N))` and $RO(C_N) = \mathrm{TauCeti.repRing}\ \mathbb{R}\ (\mathrm{Multiplicative}(\mathrm{ZMod}\ N))$, together with the corresponding equivariant representation spheres $S(\lambda(j))$, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `AlgebraicTopology.cyclicSignRepresentation`, `AlgebraicTopology.cyclicSignRep`: unbundled and bundled 1-dimensional real sign representation $\sigma_N$ of $C_N$ for even $N$.
- `AlgebraicTopology.CyclicPlaneSphere`, `AlgebraicTopology.CyclicPlaneSphere.toComplex`, `AlgebraicTopology.CyclicPlaneSphere.powerFun`: the unit circle $S(\lambda(j)) \subset \mathbb{R}^2$ as a compact Hausdorff $C_N$-space via planar rotation by $2\pi j x / N$, its complex coordinate $z(u) = u_0 + i u_1$, and its pointwise $s$-power map $z \mapsto z^s$.
- `AlgebraicTopology.spherePowerEquivariantMap`: the $C_N$-equivariant continuous map $S(\lambda(j)) \to S(\lambda(s j))$ given by $z \mapsto z^s$.
- `AlgebraicTopology.sphereConjEquivariantHomeomorph`: complex conjugation $S(\lambda(j)) \simeq_{C_N} S(\lambda(N - j))$ for $j \le N$ ($N \neq 0$).
- `AlgebraicTopology.fixedPointsHomeomorphCyclicPlaneSphereTwoPowOddMul`: coordinate-identity homeomorphism $S(\lambda(j))^H \simeq S(\lambda(s j))^H$ for any odd $s$ and subgroup $H \le C_{2^n}$.

**Main results**

- `AlgebraicTopology.cyclicSignRep_character`, `AlgebraicTopology.repRingCharacter_cyclicSignRep`, `AlgebraicTopology.of_cyclicSignRep_sq`, `AlgebraicTopology.of_cyclicSignRep_ne_one`: character formulas, $[\sigma_N]^2 = 1$ for arbitrary even $N$, and $[\sigma_N] \neq 1$ for nonzero even $N$.
- `AlgebraicTopology.of_cyclicPlaneRep_half`, `AlgebraicTopology.of_cyclicRegRep_eq_triv_add_sign_add_sum_planeRep_of_even`, `AlgebraicTopology.of_cyclicPlaneRep_two_pow_half`, `AlgebraicTopology.of_cyclicPlaneRep_two_pow_full`, `AlgebraicTopology.of_cyclicRegRep_two_pow`: even-order and $2^n$-order regular-representation and half-period decompositions in $RO(C_N)$.
- `AlgebraicTopology.repRingRes_cyclicSignRep`, `AlgebraicTopology.repRingFixedDim_cyclicSignRep`, `AlgebraicTopology.repRingFixedDim_cyclicPlaneRep_odd_mul`: $C_{2^m}$-restriction, fixed-point dimension of $\sigma_{2^n}$, and odd-scaling invariance of $\dim(\lambda(j))^{C_{2^m}}$.
- `AlgebraicTopology.fixedPoints_cyclicPlaneSphere_two_pow_eq_univ`, `AlgebraicTopology.fixedPoints_cyclicPlaneSphere_two_pow_eq_empty`, `AlgebraicTopology.mem_fixedPoints_cyclicPlaneSphere_odd_mul_iff`, `AlgebraicTopology.subtype_val_image_fixedPoints_cyclicPlaneSphere_two_pow_odd_mul`, `AlgebraicTopology.fixedPoints_cyclicPlaneSphere_two_pow_odd_mul_eq_univ_iff`, `AlgebraicTopology.fixedPoints_cyclicPlaneSphere_two_pow_odd_mul_eq_empty_iff`: $C_{2^m}$- and $H$-fixed-point characterizations for $S(\lambda(j))$ and odd-scaled spheres.
- `AlgebraicTopology.of_cyclicRegRep_four`, `AlgebraicTopology.of_cyclicSignRep_four_ne_one`, `AlgebraicTopology.repRingFixedDim_c4_c8_witness`, `AlgebraicTopology.spherePowerEquivariantMap_eight_one_three_witness`: concrete non-vacuity and separation witnesses on $C_4$ and $C_8$.

**Literature-linked results**

- *theorem, exact match* — Involution [σ]^2 = 1 and nontriviality [σ] ≠ 1 in RO(C_{2n}), even-order regular representation decomposition [ρ_{2n}] = 1 + [σ] + ∑_{j=1}^{n-1} [λ(j)], 2-primary induction relation, and fixed-point dichotomy S(λ(2^r q))^{C_{2^m}} ∈ {∅, S^1}. (5 declarations; Serre 1977; tom Dieck 1987; Hill, Hopkins & Ravenel 2016)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Hill, Hopkins & Ravenel 2016](https://doi.org/10.4007/annals.2016.184.1.1), *On the nonexistence of elements of Kervaire invariant one*


### Cyclic Mackey Pullbacks and $t$-Structure Slice Categories

`PaperLib.AlgebraicTopology.Equivariant.CyclicSliceCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/CyclicSliceCategory.lean) · 25 public theorems · 15 definitions · 589 lines

Functorial pullbacks of Mackey functors along cyclic prime-power subgroup inclusions $C_{p^{h_1}} \hookrightarrow C_{p^{h_2}}$, homological slice filtrations induced by `CategoryTheory.Triangulated.TStructure` on arbitrary pretriangulated and derived categories, and concrete equivariant slice categories on `DerivedCategory (MackeyFunctor R G)` and `DerivedCategory (ModuleCat ℤ)` under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicTopology.Equivariant.cyclicMackeyPullback`
- `PaperLib.AlgebraicTopology.Equivariant.cyclicMackeyPullbackFunctor`
- `PaperLib.AlgebraicTopology.Equivariant.cyclicMackeyPullbackIdIso`
- `PaperLib.AlgebraicTopology.Equivariant.cyclicMackeyPullbackCompIso`
- `PaperLib.AlgebraicTopology.Equivariant.pullbackCyclicQuotMackeyObjEquiv`
- `PaperLib.AlgebraicTopology.Equivariant.pullbackCyclicQuotMackeyIso`
- `PaperLib.AlgebraicTopology.Equivariant.pullbackCyclicIntMackeyIso`
- `PaperLib.AlgebraicTopology.Equivariant.tStructureSliceFiltration`
- `PaperLib.AlgebraicTopology.Equivariant.instIsSliceFiltrationTStructure`
- `PaperLib.AlgebraicTopology.Equivariant.tStructureSliceLocalization`
- `PaperLib.AlgebraicTopology.Equivariant.derivedSliceFiltration`
- `PaperLib.AlgebraicTopology.Equivariant.instIsSliceFiltrationDerived`
- `PaperLib.AlgebraicTopology.Equivariant.derivedSliceLocalization`
- `PaperLib.AlgebraicTopology.Equivariant.instHasDerivedCategoryIntModule`
- `PaperLib.AlgebraicTopology.Equivariant.derivedIntSliceFiltration`
- `PaperLib.AlgebraicTopology.Equivariant.instIsSliceFiltrationDerivedInt`
- `PaperLib.AlgebraicTopology.Equivariant.derivedIntSliceLocalization`
- `PaperLib.AlgebraicTopology.Equivariant.derivedMackeySliceFiltration`
- `PaperLib.AlgebraicTopology.Equivariant.instIsSliceFiltrationDerivedMackey`
- `PaperLib.AlgebraicTopology.Equivariant.derivedMackeySliceLocalization`

**Main results**

- `PaperLib.AlgebraicTopology.Equivariant.cyclicPGroupSubgroupLevel_map_cyclicSubgroupHom`
- `PaperLib.AlgebraicTopology.Equivariant.cyclicMackeyPullback_def`
- `PaperLib.AlgebraicTopology.Equivariant.isCohomological_cyclicMackeyPullback`
- `PaperLib.AlgebraicTopology.Equivariant.pullbackCyclicQuotMackeyObjEquiv_intCast`
- `PaperLib.AlgebraicTopology.Equivariant.tStructureSliceFiltration_def`
- `PaperLib.AlgebraicTopology.Equivariant.tStructureSliceFiltration_antitone`
- `PaperLib.AlgebraicTopology.Equivariant.tStructureSlice_rightOrthogonal`
- `PaperLib.AlgebraicTopology.Equivariant.isSlice_tStructure_of_isLE_isGE`
- `PaperLib.AlgebraicTopology.Equivariant.derivedSliceFiltration_def`
- `PaperLib.AlgebraicTopology.Equivariant.isSlice_derived_single`
- `PaperLib.AlgebraicTopology.Equivariant.isZero_derived_single_iff`
- `PaperLib.AlgebraicTopology.Equivariant.not_isZero_derived_single`
- `PaperLib.AlgebraicTopology.Equivariant.not_isSlice_derived_single_of_ne`
- `PaperLib.AlgebraicTopology.Equivariant.derivedIntSliceFiltration_def`
- `PaperLib.AlgebraicTopology.Equivariant.isSlice_derivedInt_single`
- `PaperLib.AlgebraicTopology.Equivariant.isZero_derivedInt_single_iff`
- `PaperLib.AlgebraicTopology.Equivariant.derivedMackeySliceFiltration_def`
- `PaperLib.AlgebraicTopology.Equivariant.isSlice_derivedMackey_single`
- `PaperLib.AlgebraicTopology.Equivariant.isZero_derivedMackey_single_iff`
- `PaperLib.AlgebraicTopology.Equivariant.not_isZero_constIntMackey`
- `PaperLib.AlgebraicTopology.Equivariant.not_isZero_derivedMackey_single_constInt`
- `PaperLib.AlgebraicTopology.Equivariant.not_isSlice_derivedMackey_single_constInt_of_ne`
- `PaperLib.AlgebraicTopology.Equivariant.not_isZero_cyclicQuotMackey`
- `PaperLib.AlgebraicTopology.Equivariant.not_isZero_derivedCyclicMackey_single_cyclicQuot`
- `PaperLib.AlgebraicTopology.Equivariant.not_isSlice_derivedCyclicMackey_single_cyclicQuot_of_ne`

**Literature-linked results**

- *theorem, close match* — Bousfield slice localizations and single-degree slice characterizations induced by t-structures on pretriangulated and derived categories. (2 declarations; Neeman 2001)
- *theorem, close match* — Pullback isomorphisms for cyclic quotient Mackey functors and nontrivial derived Mackey slice witnesses over cyclic prime-power groups. (2 declarations; Hill, Hopkins & Ravenel 2016; May, Cole, Comezana et al. 1996)

**Sources**: [May, Cole, Comezana et al. 1996](https://doi.org/10.1090/cbms/091), *Equivariant Homotopy and Cohomology Theory*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Hill, Hopkins & Ravenel 2016](https://doi.org/10.4007/annals.2016.184.1.1), *On the nonexistence of elements of Kervaire invariant one*


### Dress–Green and Tambara Functors on Finite Groups

`PaperLib.AlgebraicTopology.Equivariant.EquivariantMackeySpectra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/EquivariantMackeySpectra.lean) · 8 public theorems · 19 definitions · 788 lines

Under standard Lean axioms, this module develops multiplicative equivariant Mackey algebra extending `PaperLib.AlgebraicTopology.Equivariant.MackeyFunctor`:

1. **Dress–Green functors and Frobenius reciprocity**: `PaperLib.AlgebraicTopology.EquivariantMackey.GreenFunctor` and `PaperLib.AlgebraicTopology.EquivariantMackey.CommGreenFunctor` over a commutative semiring `R` and finite group `G`, ring structures on subgroup evaluations, left and right Frobenius projection formulas, index elements `tr(1)`, and constant Green functor instantiations.
2. **Tambara functors and multiplicative norms**: `PaperLib.AlgebraicTopology.EquivariantMackey.TambaraFunctor` with covariant multiplicative norm maps `norm` preserving `0`, `1`, and multiplication, compatible with conjugation, satisfying the multiplicative double-coset Mackey decomposition for `res ∘ norm` and Tambara's exponential norm-of-sum distributivity law `norm_add`, bundled `MonoidHom` norms on `TambaraObj`, and explicit strict separation between additive transfer and multiplicative Tambara norm on `C₂`.

**Main declarations**

- `PaperLib.AlgebraicTopology.EquivariantMackey.GreenFunctor`, `PaperLib.AlgebraicTopology.EquivariantMackey.GreenFunctor.Hom`, `PaperLib.AlgebraicTopology.EquivariantMackey.CommGreenFunctor`, `PaperLib.AlgebraicTopology.EquivariantMackey.GreenFunctor.semiringOfObj`, `PaperLib.AlgebraicTopology.EquivariantMackey.GreenFunctor.const`: Dress–Green functors and Frobenius reciprocity.
- `PaperLib.AlgebraicTopology.EquivariantMackey.TambaraFunctor`, `PaperLib.AlgebraicTopology.EquivariantMackey.TambaraFunctor.Hom`, `PaperLib.AlgebraicTopology.EquivariantMackey.TambaraFunctor.TambaraObj`, `PaperLib.AlgebraicTopology.EquivariantMackey.TambaraFunctor.normMonoidHom`, `PaperLib.AlgebraicTopology.EquivariantMackey.TambaraFunctor.const`, `PaperLib.AlgebraicTopology.EquivariantMackey.TambaraFunctor.const_norm_ne_tr_zmod2`: Tambara functors and separation.

**Sources**: [Lewis, May & Steinberger 1986](https://doi.org/10.1007/bfb0075778), *Equivariant Stable Homotopy Theory*; [Schwede 2018](https://doi.org/10.1017/9781108349161), *Global Homotopy Theory*; [Green 1971](https://doi.org/10.1016/0022-4049(71)90011-9), *Axiomatic representation theory for finite groups*; [Dress 1973](https://doi.org/10.1007/bfb0073727), *Contributions to the theory of induced representations*; [Tambara 1993](https://doi.org/10.1080/00927879308824627), *On multiplicative transfer*


### Equivariant Discrete Morse Theory and Simplicial Collapses

`PaperLib.AlgebraicTopology.Equivariant.EquivariantMorseBetti` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/EquivariantMorseBetti.lean) · 70 public theorems · 23 definitions · 1,240 lines

Develops $G$-equivariant discrete Morse theory on abstract simplicial complexes under standard Lean axioms only (building on `DiscreteMorseCW` and `MorseBettiInequalities`):

1. **Equivariant simplicial actions and Bredon/Freij admissibility**: group actions on faces and primitive vector-field pairs, pointwise $G$-fixed subcomplexes $K^G$, equivariant discrete gradient fields, and restriction of an equivariant gradient field to $K^G$ with preservation of acyclicity and critical cells.
2. **Equivariant discrete Morse collapse**: $G$-equivariant elementary collapses deleting entire $G$-orbits of free pairs, the main $G$-equivariant discrete Morse collapse theorem for finite simplicial complexes with admissible $G$-actions, and induced collapses and homotopy equivalences on both ambient realizations $|K|$ and fixed-point realizations $|K^G|$.
3. **Concrete witnesses**: a $\mathbb{Z}/2\mathbb{Z}$-equivariant collapse of a subdivided suspension onto its fixed center vertex (preserving its fixed equator subcomplex and verifying critical counts), together with a negative sharpness witness showing that Bredon/Freij admissibility is necessary.

**Main definitions**

- `PaperLib.AlgebraicTopology.EquivariantMorseBetti.smulFinset`, `PaperLib.AlgebraicTopology.EquivariantMorseBetti.IsSimplicialAction`, `PaperLib.AlgebraicTopology.EquivariantMorseBetti.IsAdmissibleAction`: simplicial and Bredon--Freij admissible $G$-actions on abstract simplicial complexes.
- `PaperLib.AlgebraicTopology.EquivariantMorseBetti.fixedSubcomplex`, `PaperLib.AlgebraicTopology.EquivariantMorseBetti.IsEquivariantGradientField`, `PaperLib.AlgebraicTopology.EquivariantMorseBetti.fixedVectorField`: pointwise $G$-fixed subcomplex $K^G$, equivariant discrete gradient fields, and restriction to $K^G$.
- `PaperLib.AlgebraicTopology.EquivariantMorseBetti.EquivariantElementaryCollapse`, `PaperLib.AlgebraicTopology.EquivariantMorseBetti.EquivariantCollapsesTo`: $G$-equivariant elementary collapses and equivariant collapse relation.
- `PaperLib.AlgebraicTopology.EquivariantMorseBetti.subdividedSuspension`, `PaperLib.AlgebraicTopology.EquivariantMorseBetti.suspFullGradientField`: concrete $\mathbb{Z}/2\mathbb{Z}$-equivariant subdivided suspension witness.

**Main results**

- `PaperLib.AlgebraicTopology.EquivariantMorseBetti.mem_fixedSubcomplex_iff_of_mem_pairs`, `PaperLib.AlgebraicTopology.EquivariantMorseBetti.fixedVectorField_isGradient`, `PaperLib.AlgebraicTopology.EquivariantMorseBetti.isCritical_fixedVectorField_iff`: non-straddling and restriction of equivariant discrete gradient fields to $K^G$.
- `PaperLib.AlgebraicTopology.EquivariantMorseBetti.EquivariantCollapsesTo.collapsesTo`, `PaperLib.AlgebraicTopology.EquivariantMorseBetti.EquivariantCollapsesTo.fixed_collapsesTo`: ordinary ambient and fixed-point collapses induced by an equivariant collapse.
- `PaperLib.AlgebraicTopology.EquivariantMorseBetti.equivariantCollapsesTo_of_gradientField`: main $G$-equivariant discrete Morse collapse theorem.
- `PaperLib.AlgebraicTopology.EquivariantMorseBetti` ambient and fixed-point corollaries `collapsesTo_of_equivariantGradientField`, `fixedSubcomplex_collapsesTo_of_equivariantGradientField`, and `fixedSubcomplex_preRealization_homotopyEquiv_of_equivariantGradientField`.
- `PaperLib.AlgebraicTopology.EquivariantMorseBetti` concrete witnesses: `subdividedSuspension_equivariantCollapsesTo_center` (positive $\mathbb{Z}/2\mathbb{Z}$-collapse) and `simplicial_not_admissible_edgeSwap` (negative admissibility witness).

**Literature-linked results**

- *theorem, close match* — Equivariant collapse and homotopy equivalence on fixed-point subcomplexes induced by equivariant discrete gradient fields, plus admissibility counterexample (edge swap). (4 declarations; Freij 2009)

**Sources**: [Freij 2009](https://doi.org/10.1016/j.disc.2008.10.029), *Equivariant discrete Morse theory*; [Forman 1998](https://doi.org/10.1006/aima.1997.1650), *Morse Theory for Cell Complexes*; [Kozlov 2008](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*


### Abstract GKM Graphs with Legs, Subgraph Lattices, and Connection Uniqueness

`PaperLib.AlgebraicTopology.Equivariant.GKMGraph.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/GKMGraph/Basic.lean) · 84 public theorems · 23 definitions · 949 lines

Flags: 1 formalization caveat

This module develops the combinatorial and linear-algebraic foundation of abstract Goresky–Kottwitz–MacPherson (GKM) graphs allowing semi-edges (legs), extending the Guillemin–Zara connection/axial-function formalism to graphs with outgoing half-lines following Kuroki and Uma:

1. **Terminal vertices and generalized graph connectivity (`PaperLib.SemiEdgeGraph.term`, `PaperLib.SemiEdgeGraph.Connected`)**: terminal endpoint `G.term d = G.inc (G.mate d)` of a dart, underlying simple-graph connectivity, and edge-walk induction along non-semi-edge darts.
2. **Subgraphs with legs (`PaperLib.SemiEdgeGraph.LegSubgraph`)**: vertex-dart subgraphs closed under initial incidence (allowing ordinary darts whose mates are omitted to become legs in the subgraph), complete lattice structure under componentwise inclusion, vertex dart neighborhoods `PaperLib.SemiEdgeGraph.LegSubgraph.dartSetAt`, internal edges `PaperLib.SemiEdgeGraph.LegSubgraph.IsEdge` versus legs `PaperLib.SemiEdgeGraph.LegSubgraph.IsLeg`, canonical realization `PaperLib.SemiEdgeGraph.LegSubgraph.toSemiEdgeGraph`, subgraph regularity, and subgraph connectivity with edge induction.
3. **Connections, axial functions, and GKM graphs (`PaperLib.SemiEdgeGraph.Connection`, `PaperLib.SemiEdgeGraph.IsPairwiseIndependent`, `PaperLib.SemiEdgeGraph.IsThreeIndependent`, `PaperLib.SemiEdgeGraph.IsAxialFunction`, `PaperLib.SemiEdgeGraph.GKMGraph`)**: parallel transport equivalences along non-semi-edge darts, connection-closed subgraphs and connection restriction, pairwise and triple linear independence of incident dart weights, looplessness of graphs carrying an axial function over a nontrivial commutative ring, uniqueness of connections under `3`-independence, and an explicit connected `2`-valent GKM graph witness with two legs over `ℤ`.

**Main definitions**

- `PaperLib.SemiEdgeGraph.term`, `PaperLib.SemiEdgeGraph.Connected`
- `PaperLib.SemiEdgeGraph.LegSubgraph`, `PaperLib.SemiEdgeGraph.LegSubgraph.instCompleteLattice`, `PaperLib.SemiEdgeGraph.LegSubgraph.dartSetAt`, `PaperLib.SemiEdgeGraph.LegSubgraph.IsEdge`, `PaperLib.SemiEdgeGraph.LegSubgraph.IsLeg`, `PaperLib.SemiEdgeGraph.LegSubgraph.toSemiEdgeGraph`, `PaperLib.SemiEdgeGraph.LegSubgraph.IsRegularOfDegree`, `PaperLib.SemiEdgeGraph.LegSubgraph.Connected`
- `PaperLib.SemiEdgeGraph.Connection`, `PaperLib.SemiEdgeGraph.LegSubgraph.IsConnClosed`, `PaperLib.SemiEdgeGraph.LegSubgraph.restrictConnection`
- `PaperLib.SemiEdgeGraph.IsPairwiseIndependent`, `PaperLib.SemiEdgeGraph.IsThreeIndependent`, `PaperLib.SemiEdgeGraph.IsAxialFunction`, `PaperLib.SemiEdgeGraph.GKMGraph`, `PaperLib.SemiEdgeGraph.LegSubgraph.toGKMGraph`, `PaperLib.SemiEdgeGraph.twoValentLegWitness`

**Main results**

- `PaperLib.SemiEdgeGraph.Connected.induction_on_edges`, `PaperLib.SemiEdgeGraph.LegSubgraph.Connected.induction_on_edges`
- `PaperLib.SemiEdgeGraph.LegSubgraph.eq_bot_iff_verts_eq_empty`, `PaperLib.SemiEdgeGraph.LegSubgraph.ne_bot_iff_verts_nonempty`, `PaperLib.SemiEdgeGraph.LegSubgraph.iInf_eq_bot_iff`, `PaperLib.SemiEdgeGraph.LegSubgraph.biInf_eq_bot_iff`
- `PaperLib.SemiEdgeGraph.LegSubgraph.restrictIsAxialFunction`
- `PaperLib.SemiEdgeGraph.IsAxialFunction.loopless`, `PaperLib.SemiEdgeGraph.Connection.eq_of_isThreeIndependent`
- `PaperLib.SemiEdgeGraph.connected_twoValentLegWitness`, `PaperLib.SemiEdgeGraph.isRegularOfDegree_twoValentLegWitness`, `PaperLib.SemiEdgeGraph.isThreeIndependent_twoValentLegWitness`, `PaperLib.SemiEdgeGraph.not_noSemiEdges_twoValentLegWitness`

**Literature-linked results**

- *theorem, close match* — Complete-lattice structure on leg subgraphs, uniqueness of Guillemin–Zara connections under 3-independent axial weights, restriction to connection-closed leg subgraphs, and 2-valent non-compact leg witnesses. (84 declarations; Goresky, Kottwitz & MacPherson 1998; Guillemin & Zara 2001; Kuroki & Uma 2024)

**Sources**: [Guillemin & Sternberg 1999](https://doi.org/10.1007/978-3-662-03992-2), *Supersymmetry and Equivariant de Rham Theory*; [Goresky, Kottwitz & MacPherson 1998](https://doi.org/10.1007/s002220050197), *Equivariant cohomology, Koszul duality, and the localization theorem*; [Guillemin & Zara 2001](https://doi.org/10.1215/s0012-7094-01-10724-2), *1-skeleta, Betti numbers, and equivariant cohomology*; [Kuroki & Uma 2024](https://doi.org/10.1007/978-3-031-57204-3_11), *GKM Graph Locally Modeled by $$T^{n}\times S^{1}$$-Action on $$T^{*}\mathbb {C}^{n}$$ and Its Graph Equivariant Cohomology*


### Graph Equivariant Cohomology, Walk Congruence, and Homogeneous Graded Decomposition

`PaperLib.AlgebraicTopology.Equivariant.GKMGraph.Cohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/GKMGraph/Cohomology.lean) · 77 public theorems · 18 definitions · 905 lines

This module develops graph equivariant cohomology on generalized graphs (allowing legs / semi-edges) for arbitrary dart labelings without imposing axial or pairwise linear independence hypotheses, together with walk congruence, ring-change functoriality, homogeneous polynomial component decomposition, and concrete equivariant cohomology examples:

1. **Edge congruence and graph equivariant cohomology (`PaperLib.SemiEdgeGraph.IsCongruentOn`, `PaperLib.SemiEdgeGraph.graphCohomology`)**: edge divisibility `α e ∣ f (G.inc e) - f (G.term e)` along non-semi-edge darts, `S`-subalgebra structure inside `V → A`, vertex evaluation `evalAlgHom`, injective localization `locAlgHom`, constant class embedding `constAlgHom`, invariance under associate / principal-ideal-equivalent edge weights, and restriction to leg subgraphs `PaperLib.SemiEdgeGraph.LegSubgraph.restrictGraphCohomology`.
2. **Walk congruence, constancy modulo edge ideals, and covariant functoriality**: congruence `f p - f q ∈ Ideal.span (α '' {e | H.IsEdge e}) ⊆ Ideal.span (α '' H.darts)` across connected leg subgraphs, non-membership propagation, constancy in `A ⧸ I` when non-semi-edge weights lie in `I` (yielding `G.graphCohomology S 0 ≃ₐ[S] A` on connected graphs), and post-composition functoriality `PaperLib.SemiEdgeGraph.graphCohomologyMapRingHom` / `PaperLib.SemiEdgeGraph.graphCohomologyMapAlgHom`.
3. **Linear weight forms and homogeneous component decomposition (`PaperLib.MvPolynomial.linearWeightForm`, `PaperLib.SemiEdgeGraph.IsCongruentOn.homogeneousComponent`, `PaperLib.SemiEdgeGraph.homogeneousGraphClass`)**: injective `R`-linear embedding of weight tuples `ι → R` into degree-`1` homogeneous polynomials, closure of `IsCongruentOn` under `MvPolynomial.homogeneousComponent d` when non-semi-edge weights are homogeneous of degree `1`, constant-term constancy on connected graphs, and finite homogeneous sum decomposition when `V` is finite.
4. **Concrete equivariant cohomology examples on `PaperLib.SemiEdgeGraph.twoValentLegWitness`**: explicit single-vertex Thom-type classes, constant residual class, pre-halfspace / leg-weight class, free module decomposition, residual-forgetting functoriality, and a non-congruent single-vertex leg counterexample.

**Main definitions**

- `PaperLib.SemiEdgeGraph.IsCongruentOn`, `PaperLib.SemiEdgeGraph.graphCohomology`, `PaperLib.SemiEdgeGraph.evalAlgHom`, `PaperLib.SemiEdgeGraph.locAlgHom`, `PaperLib.SemiEdgeGraph.constAlgHom`, `PaperLib.SemiEdgeGraph.LegSubgraph.restrictGraphCohomology`
- `PaperLib.SemiEdgeGraph.Connected.graphCohomologyZeroAlgEquiv`, `PaperLib.SemiEdgeGraph.graphCohomologyMapRingHom`, `PaperLib.SemiEdgeGraph.graphCohomologyMapAlgHom`
- `PaperLib.MvPolynomial.linearWeightForm`, `PaperLib.SemiEdgeGraph.homogeneousGraphClass`
- `PaperLib.SemiEdgeGraph.twoValentPolyAxial`, `PaperLib.SemiEdgeGraph.twoValentThomFalse`, `PaperLib.SemiEdgeGraph.twoValentThomTrue`, `PaperLib.SemiEdgeGraph.twoValentResidualClass`, `PaperLib.SemiEdgeGraph.twoValentCotangentClassFalse`, `PaperLib.SemiEdgeGraph.twoValentHalfspaceClass`, `PaperLib.SemiEdgeGraph.twoValentForgetResidualHom`

**Main results**

- `PaperLib.SemiEdgeGraph.LegSubgraph.sub_mem_ideal_span_edges_of_connected`, `PaperLib.SemiEdgeGraph.LegSubgraph.sub_mem_ideal_span_darts_of_connected`, `PaperLib.SemiEdgeGraph.LegSubgraph.notMem_ideal_span_darts_of_connected`, `PaperLib.SemiEdgeGraph.Connected.quotient_mk_eq_of_mem_ideal`
- `PaperLib.MvPolynomial.linearWeightForm_injective`, `PaperLib.MvPolynomial.isHomogeneous_linearWeightForm`, `PaperLib.MvPolynomial.range_linearWeightForm`, `PaperLib.SemiEdgeGraph.IsCongruentOn.homogeneousComponent`, `PaperLib.SemiEdgeGraph.exists_finset_sum_homogeneousGraphClass`, `PaperLib.SemiEdgeGraph.Connected.constantCoeff_eq_of_constantCoeff_eq_zero`
- `PaperLib.SemiEdgeGraph.not_isCongruentOn_twoValentSingleLegFalse`

**Literature-linked results**

- *theorem, close match* — Well-definedness of `H*_α(Γ)` up to weight span/associates, degree-0 identification `H⁰_α(Γ) ≃ₐ[R] R` on connected graphs, homogeneous decomposition over polynomial weight rings, and explicit generators on the 2-valent GKM graph with legs. (77 declarations; Goresky, Kottwitz & MacPherson 1998; Guillemin & Zara 2001; Kuroki & Uma 2024)

**Sources**: [Guillemin & Sternberg 1999](https://doi.org/10.1007/978-3-662-03992-2), *Supersymmetry and Equivariant de Rham Theory*; [Goresky, Kottwitz & MacPherson 1998](https://doi.org/10.1007/s002220050197), *Equivariant cohomology, Koszul duality, and the localization theorem*; [Guillemin & Zara 2001](https://doi.org/10.1215/s0012-7094-01-10724-2), *1-skeleta, Betti numbers, and equivariant cohomology*; [Kuroki & Uma 2024](https://doi.org/10.1007/978-3-031-57204-3_11), *GKM Graph Locally Modeled by $$T^{n}\times S^{1}$$-Action on $$T^{*}\mathbb {C}^{n}$$ and Its Graph Equivariant Cohomology*


### Abelian and Derived Category Structure on Dress–Green Mackey Functors

`PaperLib.AlgebraicTopology.Equivariant.MackeyAbelian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/MackeyAbelian.lean) · 4 public theorems · 10 definitions · 676 lines

Under standard Lean axioms, this module equips the category of Dress–Green Mackey functors `AlgebraicTopology.MackeyFunctor R G` over any ring `R` and finite group `G` with scoped preadditive, finite-product, kernel, cokernel, normal-mono, normal-epi, abelian, and standard derived category structures computed subgroup-wise in `R`-modules.

**Main definitions**

- `PaperLib.AlgebraicTopology.Equivariant.kerMackey`
- `PaperLib.AlgebraicTopology.Equivariant.kerMackeyι`
- `PaperLib.AlgebraicTopology.Equivariant.isLimitKerMackey`
- `PaperLib.AlgebraicTopology.Equivariant.cokerMackey`
- `PaperLib.AlgebraicTopology.Equivariant.cokerMackeyπ`
- `PaperLib.AlgebraicTopology.Equivariant.isColimitCokerMackey`
- `PaperLib.AlgebraicTopology.Equivariant.instPreadditiveMackeyFunctor`
- `PaperLib.AlgebraicTopology.Equivariant.instHasZeroObjectMackeyFunctor`
- `PaperLib.AlgebraicTopology.Equivariant.instHasFiniteProductsMackeyFunctor`
- `PaperLib.AlgebraicTopology.Equivariant.instHasKernelsMackeyFunctor`
- `PaperLib.AlgebraicTopology.Equivariant.instHasCokernelsMackeyFunctor`
- `PaperLib.AlgebraicTopology.Equivariant.instIsNormalMonoCategoryMackeyFunctor`
- `PaperLib.AlgebraicTopology.Equivariant.instIsNormalEpiCategoryMackeyFunctor`
- `PaperLib.AlgebraicTopology.Equivariant.instAbelianMackeyFunctor`
- `PaperLib.AlgebraicTopology.Equivariant.instHasDerivedCategoryMackeyFunctor`

**Literature-linked results**

- *theorem, exact match* — Subgroup-wise abelian category structure on Dress-Green Mackey functors over any ring and finite group. (3 declarations; Thévenaz & Webb 1995)

**Sources**: [Dress 1973](https://doi.org/10.1007/bfb0073727), *Contributions to the theory of induced representations*; [Thévenaz & Webb 1995](https://doi.org/10.1090/s0002-9947-1995-1261590-5), *The Structure of Mackey Functors*


### Dress–Green Mackey Functors, Double-Coset Decomposition, and Orbit-Category Bridges

`PaperLib.AlgebraicTopology.Equivariant.MackeyFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/MackeyFunctor.lean) · 69 public theorems · 31 definitions · 1,105 lines

Dress–Green Mackey functors `AlgebraicTopology.MackeyFunctor R G` for a finite group `G` over a semiring `R` without `Eq.rec` casts, with Weyl-group actions, representative-independent Mackey formulas, Bredon orbit-category bridges, Higman–Maschke splittings, and canonical examples.

**Main declarations**

- `AlgebraicTopology.MackeyFunctor`, `MackeyFunctor.Hom`, `MackeyFunctor.prod`, `MackeyFunctor.IsCohomological`: Dress–Green Mackey functors, morphisms, category, direct sums.
- `MackeyFunctor.conjEquiv`, `MackeyFunctor.weylRepresentation`, `MackeyFunctor.mackeySummand`: Weyl-group actions and representative-independent double-coset Mackey sums.
- `MackeyFunctor.toContravariantOrbitFunctor`, `MackeyFunctor.toCovariantOrbitFunctor`, `MackeyFunctor.transferSection`: `MulAction.OrbitCat G` bridges and Higman–Maschke splittings.
- `Representation.fixedPointMackeyFunctor`, `MackeyFunctor.const`, `MackeyFunctor.topSkyscraper`: fixed-point, constant, and top-skyscraper Mackey functors and `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, exact match* — Cohomological property of constant Mackey functors and of fixed-point Mackey functors H ↦ V^H of R-linear G-representations via trace/averaging transfers. (3 declarations; Green 1971; Dress 1973; Thévenaz & Webb 1995)

**Sources**: [tom Dieck 1979](https://doi.org/10.1007/bfb0085965), *Transformation Groups and Representation Theory*; [May, Cole, Comezana et al. 1996](https://doi.org/10.1090/cbms/091), *Equivariant Homotopy and Cohomology Theory*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Green 1971](https://doi.org/10.1016/0022-4049(71)90011-9), *Axiomatic representation theory for finite groups*; [Dress 1973](https://doi.org/10.1007/bfb0073727), *Contributions to the theory of induced representations*; [Thévenaz & Webb 1995](https://doi.org/10.1090/s0002-9947-1995-1261590-5), *The Structure of Mackey Functors*


### Restriction, Weyl-Trivial Induction, and Shift Kernels on Mackey Functors

`PaperLib.AlgebraicTopology.Equivariant.MackeyOperations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/MackeyOperations.lean) · 66 public theorems · 24 definitions · 1,149 lines

Subgroup restriction `MackeyFunctor.restrict`, Weyl-triviality `MackeyFunctor.IsWeylTrivial`, conjugation endomorphisms `MackeyFunctor.conjEndHom`, subgroup induction `MackeyFunctor.ind` on finite commutative groups, adjunction unit `MackeyFunctor.toIndRestrict`, comparable-subgroup object equivalences, and cyclic `1 - γ` shift-kernel identifications.

**Main declarations**

- `restrict`, `restrictHom`, `restrictTopEquiv`, `IsCohomological.restrict`: restriction to `H ≤ G`, functoriality, top value, and cohomologicality.
- `IsWeylTrivial`, `IsWeylTrivial.conj_eq_congrObj`, `IsWeylTrivial.restrict`, `isWeylTrivial_const`, `isWeylTrivial_topSkyscraper`, `conjEndHom`: Weyl-trivial Mackey functors and conjugation endomorphisms.
- `projCoset`, `ind`, `indHom`, `toIndRestrict`, `indObjEquivOfLe`, `indObjEquivOfGe`, `indObjTopEquiv`, `indRestrictObjEquivOfLe`, `indRestrictObjEquivOfGe`, `indRestrictObjTopEquiv`: induction on finite commutative groups, adjunction unit, and object equivalences.
- `indShiftEnd`, `kerIdSubIndShiftEndEquiv`, `kerIdSubIndShiftEndTopEquiv`, `kerIdSubIndShiftEndEquivTop`, `exists_nontrivial_isWeylTrivial`, `exists_nontrivial_not_isWeylTrivial`, `exists_nontrivial_kerIdSubIndShiftEndEquiv`: shift endomorphisms, kernel identifications for `Subgroup.zpowers g = ⊤`, and `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, close match* — Preservation of cohomological Mackey functors under restriction and exact identification of M with ker(1 - γ) on ↑_{C_{p^{k-1}}}^{C_{p^k}} ↓_{C_{p^{k-1}}}^{C_{p^k}} M for Weyl-trivial Mackey functors. (4 declarations; Dress 1973; Thévenaz & Webb 1995; Hill, Hopkins & Ravenel 2016)

**Sources**: [tom Dieck 1979](https://doi.org/10.1007/bfb0085965), *Transformation Groups and Representation Theory*; [May, Cole, Comezana et al. 1996](https://doi.org/10.1090/cbms/091), *Equivariant Homotopy and Cohomology Theory*; [Dress 1973](https://doi.org/10.1007/bfb0073727), *Contributions to the theory of induced representations*; [Thévenaz & Webb 1995](https://doi.org/10.1090/s0002-9947-1995-1261590-5), *The Structure of Mackey Functors*; [Hill, Hopkins & Ravenel 2016](https://doi.org/10.4007/annals.2016.184.1.1), *On the nonexistence of elements of Kervaire invariant one*


### Pullback of Dress–Green Mackey Functors Along Injective Group Homomorphisms

`PaperLib.AlgebraicTopology.Equivariant.MackeyPullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/MackeyPullback.lean) · 12 public theorems · 9 definitions · 373 lines

Functorial pullback of Dress–Green Mackey functors along any injective group homomorphism `φ : H →* G` between finite groups over a semiring `R`, together with naturality isomorphisms, levelwise isomorphism construction, preservation of constant and cohomological Mackey functors, and unit/composition coherence isomorphisms.

**Main definitions**

- `PaperLib.AlgebraicTopology.Equivariant.mackeyPullback`
- `PaperLib.AlgebraicTopology.Equivariant.mackeyPullbackHom`
- `PaperLib.AlgebraicTopology.Equivariant.mackeyPullbackFunctor`
- `PaperLib.AlgebraicTopology.Equivariant.mackeyPullbackCongr`
- `PaperLib.AlgebraicTopology.Equivariant.mackeyMkIsoOfCongr`
- `PaperLib.AlgebraicTopology.Equivariant.mackeyPullbackIdIso`
- `PaperLib.AlgebraicTopology.Equivariant.mackeyPullbackCompIso`
- `PaperLib.AlgebraicTopology.Equivariant.mackeyPullbackConstIso`

**Main results**

- `PaperLib.AlgebraicTopology.Equivariant.mackeyConj_congr_elem`
- `PaperLib.AlgebraicTopology.Equivariant.mackeyPullback_mackey`
- `PaperLib.AlgebraicTopology.Equivariant.mackeyPullback_obj`
- `PaperLib.AlgebraicTopology.Equivariant.mackeyPullback_res_apply`
- `PaperLib.AlgebraicTopology.Equivariant.mackeyPullback_tr_apply`
- `PaperLib.AlgebraicTopology.Equivariant.mackeyPullback_conj_apply`
- `PaperLib.AlgebraicTopology.Equivariant.mackeyPullbackHom_app`
- `PaperLib.AlgebraicTopology.Equivariant.mackeyPullbackHom_id`
- `PaperLib.AlgebraicTopology.Equivariant.mackeyPullbackHom_comp`
- `PaperLib.AlgebraicTopology.Equivariant.mackeyPullbackConstIso_hom_app`
- `PaperLib.AlgebraicTopology.Equivariant.mackeyPullbackConstIso_inv_app`
- `PaperLib.AlgebraicTopology.Equivariant.isCohomological_mackeyPullback`

**Literature-linked results**

- *theorem, close match* — Double-coset Mackey decomposition along pushed-forward subgroups and preservation of cohomologicality under injective pullback. (2 declarations; Dress 1973)

**Sources**: [Dress 1973](https://doi.org/10.1007/bfb0073727), *Contributions to the theory of induced representations*; [May, Cole, Comezana et al. 1996](https://doi.org/10.1090/cbms/091), *Equivariant Homotopy and Cohomology Theory*; [Thévenaz & Webb 1995](https://doi.org/10.1090/s0002-9947-1995-1261590-5), *The Structure of Mackey Functors*


### Categorical and Equivariant Subgroup Transfer Systems

`PaperLib.AlgebraicTopology.Equivariant.SubgroupTransfer.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/SubgroupTransfer/Basic.lean) · 117 public theorems · 16 definitions · 1,191 lines

This module develops categorical transfer systems `PaperLib.AlgebraicTopology.LatticeTransfer P` on a meet-semilattice `P` and equivariant subgroup transfer systems `PaperLib.AlgebraicTopology.SubgroupTransfer G` on the subgroup lattice of a group `G`, following Rubin (*Combinatorial $N_\infty$ operads*) and Balchin–Barnes–Roitzheim.

**Main declarations**

- `PaperLib.Subgroup.conjMap`: inner conjugation `H ↦ g H g⁻¹` on `Subgroup G`, with preservation of lattice operations and cardinality.
- `PaperLib.AlgebraicTopology.LatticeTransfer`: categorical transfer systems on a meet-semilattice `P`, equipped with `CoeFun`, `CompleteLattice`, `LatticeTransfer.reflClosure`, `LatticeTransfer.resClosure`, `LatticeTransfer.compClosure`, `LatticeTransfer.generate`, and `LatticeTransfer.generate_apply_iff`.
- `PaperLib.AlgebraicTopology.SubgroupTransfer`: equivariant `G`-transfer systems on `Subgroup G`, equipped with `CoeFun`, `SubgroupTransfer.toLatticeTransfer`, `CompleteLattice`, `Finite` (for `[Finite G]`), `SubgroupTransfer.reflClosure`, `SubgroupTransfer.conjClosure`, `SubgroupTransfer.resClosure`, `SubgroupTransfer.compClosure`, and `SubgroupTransfer.generate`.
- `PaperLib.AlgebraicTopology.SubgroupTransfer.conjClosure_resClosure`, `PaperLib.AlgebraicTopology.SubgroupTransfer.generate_eq_comp_res_conj_refl`, `PaperLib.AlgebraicTopology.SubgroupTransfer.generate_eq_comp_conj_res_refl`: Rubin's closure commutation and explicit generation theorems.
- `PaperLib.AlgebraicTopology.sigma3SwapSubgroup`, `PaperLib.AlgebraicTopology.sigma3TranspositionTransfer`, `PaperLib.AlgebraicTopology.sigma3TranspositionTransfer_apply_iff`, `PaperLib.AlgebraicTopology.sigma3TranspositionTransfer_bot_top`, `PaperLib.AlgebraicTopology.not_sigma3TranspositionTransfer_alternating_top`: concrete $\Sigma_3$ transposition-transfer benchmark characterization.

**Literature-linked results**

- *theorem, exact match* — Rubin's explicit decomposition of generated transfer systems into composition of restriction of conjugation of reflexive closure. (3 declarations; Rubin 2021)

**Sources**: [Rubin 2021](https://doi.org/10.2140/agt.2021.21.3513), *Combinatorial N∞ operads*; [Balchin, Barnes & Roitzheim 2021](https://doi.org/10.2140/pjm.2021.315.285), *N∞-operads and associahedra*


### Compatible Transfer Systems, Maximal Compatibility, and Quotient Inflation

`PaperLib.AlgebraicTopology.Equivariant.SubgroupTransfer.Compatibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/SubgroupTransfer/Compatibility.lean) · 73 public theorems · 11 definitions · 823 lines

This module develops compatible pairs of additive and multiplicative transfer systems, constructs the maximal compatible transfer system $\mathrm{M}(\mathcal{O})$ on both meet-semilattices and subgroup lattices, and establishes Rubin's quotient inflation formula together with the Galois coinsertion between quotient inflation $p^*\mathcal{O}'$ and $N$-fixed-point restriction $\mathcal{O}^N$ along a normal subgroup $N \trianglelefteq G$, following Blumberg–Hill, Chan, and Rubin.

**Main declarations**

- `PaperLib.AlgebraicTopology.LatticeTransfer.IsEdgeCompatible`, `PaperLib.AlgebraicTopology.LatticeTransfer.IsCompatible`: single-edge compatibility and compatible pairs of categorical transfer systems on a meet-semilattice `P`, with reduction to `LatticeTransfer.resClosure` and closure under binary joins and arbitrary suprema.
- `PaperLib.AlgebraicTopology.LatticeTransfer.maxCompatible`: the maximal categorical transfer system compatible with a given `O : LatticeTransfer P`, together with its universal property, singleton generator characterization, explicit elementwise formula, and upward domain saturation.
- `PaperLib.AlgebraicTopology.SubgroupTransfer.IsEdgeCompatible`, `PaperLib.AlgebraicTopology.SubgroupTransfer.IsCompatible`, `PaperLib.AlgebraicTopology.SubgroupTransfer.maxCompatible`, `PaperLib.AlgebraicTopology.SubgroupTransfer.IsMaximallyCompatible`: equivariant single-edge compatibility, compatible `G`-transfer system pairs, the maximal compatible `G`-transfer system `O.maxCompatible`, uniqueness of maximally compatible partners, explicit elementwise formula, and agreement with `LatticeTransfer.maxCompatible` under `SubgroupTransfer.toLatticeTransfer`.
- `PaperLib.AlgebraicTopology.SubgroupTransfer.preimageRel`, `PaperLib.AlgebraicTopology.SubgroupTransfer.inflate`, `PaperLib.AlgebraicTopology.SubgroupTransfer.fixedPoints`: preimage transfer relation, quotient inflation $p^*\mathcal{O}'$, and $N$-fixed-point restriction $\mathcal{O}^N$ along `QuotientGroup.mk' N : G →* G ⧸ N`.
- `PaperLib.AlgebraicTopology.SubgroupTransfer.inflate_eq_comp_res`, `PaperLib.AlgebraicTopology.SubgroupTransfer.inflate_eq_res`, `PaperLib.AlgebraicTopology.SubgroupTransfer.inflate_apply_iff`, `PaperLib.AlgebraicTopology.SubgroupTransfer.gciInflateFixedPoints`: Rubin's inflation closure formulas, explicit subgroup characterization of inflated transfers, and the Galois coinsertion `inflate N ⊣ fixedPoints N` with left inverse `fixedPoints N (inflate N O') = O'`.

**Literature-linked results**

- *theorem, exact match* — Universality of M(O) and injectivity/Galois-connection properties of normal-quotient inflation. (5 declarations; Rubin 2021)

**Sources**: [Rubin 2021](https://doi.org/10.2140/agt.2021.21.3513), *Combinatorial N∞ operads*; [Balchin, Barnes & Roitzheim 2021](https://doi.org/10.2140/pjm.2021.315.285), *N∞-operads and associahedra*


### Structural Properties of Transfer Systems: Saturation, Disklikeness, Tulip Systems, and Complexity

`PaperLib.AlgebraicTopology.Equivariant.SubgroupTransfer.Properties` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/SubgroupTransfer/Properties.lean) · 82 public theorems · 16 definitions · 1,247 lines

Flags: 1 formalization caveat

This module develops structural invariants and subclasses of categorical and equivariant subgroup transfer systems, following Rubin (*Combinatorial $N_\infty$ operads*), Balchin–Barnes–Roitzheim, and Adamyk–Balchin–Barrero–Scheirer–Wisdom–Zapata Castro:

1. **Saturation and saturated hulls**: upward domain-closure predicate `IsSaturated` and saturated closure operator `hull` on `LatticeTransfer P` and `SubgroupTransfer G`, with the explicit one-step formula `O.hull K H ↔ K ≤ H ∧ ∃ L ≤ K, O L H`.
2. **Disklike systems and normal top-transfer core**: disklike generation predicate `IsDisklike`, closure of top transfers under binary meets, Rubin's pullback characterization `isDisklike_iff_forall_exists_top`, the normal top-transfer core `SubgroupTransfer.minTopSource` ($N_{\mathcal{O}}$), finite-group realization `rel_minTopSource_top`, and the infinite-group sharpness counterexample `intNontrivialTransfer` on `Multiplicative ℤ`.
3. **Tulip transfer systems and generating complexity**: the tulip `G`-transfer system `SubgroupTransfer.tulip G`, characterization of when `tulip G` is disklike (no proper nontrivial subgroups, or prime group order for finite nontrivial `G`), generating sets and minimal generating bases, transfer system complexity `SubgroupTransfer.complexity`, and group complexity `SubgroupTransfer.groupComplexity`.
4. **Separation witnesses**: disklikeness without saturation for `sigma3TranspositionTransfer` on $\Sigma_3 = \mathrm{Perm}(\mathrm{Fin}\;3)$, and saturation without disklikeness on $C_6 = \mathrm{Multiplicative}(\mathrm{ZMod}\;6)$ via both `zmod6TwoTransfer` and `SubgroupTransfer.tulip (Multiplicative (ZMod 6))`.

**Main declarations**

- `PaperLib.AlgebraicTopology.LatticeTransfer.IsSaturated`, `PaperLib.AlgebraicTopology.LatticeTransfer.hull`, `PaperLib.AlgebraicTopology.LatticeTransfer.hull_apply_iff`, `PaperLib.AlgebraicTopology.SubgroupTransfer.IsSaturated`, `PaperLib.AlgebraicTopology.SubgroupTransfer.hull`, `PaperLib.AlgebraicTopology.SubgroupTransfer.hull_apply_iff`, `PaperLib.AlgebraicTopology.SubgroupTransfer.hullClosureOperator`: saturation predicates, saturated hull closure operators, and explicit one-step hull formulas.
- `PaperLib.AlgebraicTopology.LatticeTransfer.IsDisklike`, `PaperLib.AlgebraicTopology.LatticeTransfer.isDisklike_iff_forall_exists_top`, `PaperLib.AlgebraicTopology.SubgroupTransfer.IsDisklike`, `PaperLib.AlgebraicTopology.SubgroupTransfer.isDisklike_iff_forall_exists_top`: disklike transfer systems and Rubin's pullback characterization.
- `PaperLib.AlgebraicTopology.SubgroupTransfer.minTopSource`, `PaperLib.AlgebraicTopology.SubgroupTransfer.instNormalMinTopSource`, `PaperLib.AlgebraicTopology.SubgroupTransfer.rel_minTopSource_top`, `PaperLib.AlgebraicTopology.intNontrivialTransfer`, `PaperLib.AlgebraicTopology.minTopSource_intNontrivialTransfer`, `PaperLib.AlgebraicTopology.not_intNontrivialTransfer_minTopSource_top`: normal top-transfer core $N_{\mathcal{O}}$, finite realization, and infinite-group sharpness counterexample.
- `PaperLib.AlgebraicTopology.SubgroupTransfer.tulip`, `PaperLib.AlgebraicTopology.SubgroupTransfer.isDisklike_tulip_iff`, `PaperLib.AlgebraicTopology.SubgroupTransfer.isDisklike_tulip_iff_prime_card`, `PaperLib.AlgebraicTopology.SubgroupTransfer.IsGeneratingSet`, `PaperLib.AlgebraicTopology.SubgroupTransfer.IsMinimalGeneratingSet`, `PaperLib.AlgebraicTopology.SubgroupTransfer.complexity`, `PaperLib.AlgebraicTopology.SubgroupTransfer.groupComplexity`: tulip transfer system, generating bases, and complexity invariants.
- `PaperLib.AlgebraicTopology.isDisklike_sigma3TranspositionTransfer`, `PaperLib.AlgebraicTopology.not_isSaturated_sigma3TranspositionTransfer`, `PaperLib.AlgebraicTopology.zmod6TwoTransfer`, `PaperLib.AlgebraicTopology.isSaturated_zmod6TwoTransfer`, `PaperLib.AlgebraicTopology.not_isDisklike_zmod6TwoTransfer`, `PaperLib.AlgebraicTopology.not_isDisklike_tulip_zmod6`, `PaperLib.AlgebraicTopology.tulip_zmod6_apply_iff`, `PaperLib.AlgebraicTopology.complexity_tulip_zmod6`: bidirectional separation of saturation and disklikeness, and explicit characterization and complexity of `tulip` on $C_6$.

**Literature-linked results**

- *theorem, exact match* — Hull idempotence, existence of minimal generating sets, complexity bounds, Sigma_3 separating disklike from saturated systems, and tulip transfer system characterization and complexity on C_6. (8 declarations; Rubin 2021; Balchin, Barnes & Roitzheim 2021)

**Sources**: [Rubin 2021](https://doi.org/10.2140/agt.2021.21.3513), *Combinatorial N∞ operads*; [Balchin, Barnes & Roitzheim 2021](https://doi.org/10.2140/pjm.2021.315.285), *N∞-operads and associahedra*


### Restriction Posets, Compatibility Failures, and the Single-Restriction Conjecture

`PaperLib.AlgebraicTopology.Equivariant.SubgroupTransfer.SingleRestriction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/SubgroupTransfer/SingleRestriction.lean) · 124 public theorems · 24 definitions · 1,103 lines

Flags: states conjecture(s)

This module develops the restriction partial order, strict non-reflexive restrictions, covering relations, and compatibility success and failure predicates on transfers of categorical transfer systems `PaperLib.AlgebraicTopology.LatticeTransfer P` and equivariant subgroup transfer systems `PaperLib.AlgebraicTopology.SubgroupTransfer G`, together with the non-reflexive transfer poset carrier `NonreflTransfer` and the open single-restriction conjecture of DeMark, Hill, Kamel, Niu, Stoeckl, Van Niel, and Yan (2026, Conjecture 3.22).

**Main declarations**

- `PaperLib.AlgebraicTopology.LatticeTransfer.IsRestriction`, `PaperLib.AlgebraicTopology.LatticeTransfer.IsStrictNonreflRestriction`, `PaperLib.AlgebraicTopology.LatticeTransfer.IsCoverRestriction`: restriction partial order, strict non-reflexive restriction (`r.2 < e.2` and `r.1 < r.2`), and covering relations in `LatticeTransfer P`, with well-foundedness when `[Finite P]`.
- `PaperLib.AlgebraicTopology.LatticeTransfer.IsCompatSuccess`, `PaperLib.AlgebraicTopology.LatticeTransfer.IsCompatFailure`, `PaperLib.AlgebraicTopology.LatticeTransfer.IsStrictCompatSuccess`, `PaperLib.AlgebraicTopology.LatticeTransfer.IsStrictCompatFailure`, `PaperLib.AlgebraicTopology.LatticeTransfer.IsCoveredCompatSuccess`, `PaperLib.AlgebraicTopology.LatticeTransfer.IsCoveredCompatFailure`: compatibility success and failure predicates along general, strict non-reflexive, and covering restrictions.
- `PaperLib.AlgebraicTopology.LatticeTransfer.NonreflTransfer`: the poset of non-reflexive transfers in `O : LatticeTransfer P`, equipped with `PartialOrder`, `Finite` (for `[Finite P]`), and bridge equivalences `le_iff_isRestriction`, `lt_iff_isStrictNonreflRestriction`, and `covBy_iff_isCoverRestriction`.
- `PaperLib.AlgebraicTopology.SubgroupTransfer.IsRestriction`, `PaperLib.AlgebraicTopology.SubgroupTransfer.IsStrictNonreflRestriction`, `PaperLib.AlgebraicTopology.SubgroupTransfer.IsCoverRestriction`, `PaperLib.AlgebraicTopology.SubgroupTransfer.IsCompatSuccess`, `PaperLib.AlgebraicTopology.SubgroupTransfer.IsCompatFailure`, `PaperLib.AlgebraicTopology.SubgroupTransfer.IsStrictCompatSuccess`, `PaperLib.AlgebraicTopology.SubgroupTransfer.IsStrictCompatFailure`, `PaperLib.AlgebraicTopology.SubgroupTransfer.IsCoveredCompatSuccess`, `PaperLib.AlgebraicTopology.SubgroupTransfer.IsCoveredCompatFailure`, `PaperLib.AlgebraicTopology.SubgroupTransfer.NonreflTransfer`: equivariant subgroup counterparts, `toLatticeTransfer` equivalences, `PaperLib.Subgroup.conjMap` invariance, `OrderIso` with the underlying lattice non-reflexive transfer poset, and well-foundedness when `[Finite G]`.
- `PaperLib.AlgebraicTopology.LatticeTransfer.SingleRestrictionMaxCompat`, `PaperLib.AlgebraicTopology.SubgroupTransfer.SingleRestrictionMaxCompat`, `PaperLib.AlgebraicTopology.SubgroupTransfer.DisklikeSingleRestrictionConjecture`, `PaperLib.AlgebraicTopology.SubgroupTransfer.singleRestrictionMaxCompat_bot`, `PaperLib.AlgebraicTopology.SubgroupTransfer.singleRestrictionMaxCompat_top`: the single-restriction characterization of `maxCompatible`, the canonical open single-restriction conjecture for finite disklike `G`-transfer systems, its complement formulation, and unconditional verification on saturated transfer systems including `⊥`, `⊤`, and `SubgroupTransfer.tulip G`.

**Literature-linked results**

- *conjecture, narrower than source* — Conjecture asserting that every disklike subgroup transfer system satisfies the single-restriction criterion for maximal compatibility. (1 declaration; Rubin 2021)
- *theorem, narrower than source* — Well-foundedness of strict non-reflexive restrictions, saturated and tulip satisfaction of single-restriction compatibility, and equivalence with edge compatibility. (5 declarations; Rubin 2021; Balchin, Barnes & Roitzheim 2021)

**Sources**: [Rubin 2021](https://doi.org/10.2140/agt.2021.21.3513), *Combinatorial N∞ operads*; [Balchin, Barnes & Roitzheim 2021](https://doi.org/10.2140/pjm.2021.315.285), *N∞-operads and associahedra*


### Connected Subgroups, Virtual Representations, Euler Classes, and Rank-1 Divisors of a Torus

`PaperLib.AlgebraicTopology.Equivariant.TorusSubgroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/TorusSubgroups.lean) · 159 public theorems · 32 definitions · 1,415 lines

Layer 3 equivariant infrastructure for a compact $r$-torus $\mathbb{T}^r = \mathrm{UnitAddTorus} (\mathrm{Fin}\, r) = (\mathbb{R} / \mathbb{Z})^r$: characters and connected closed subgroups via rational character subspaces, codimension and cotoral inclusions, rational dot-product duality, complex virtual representations and fixed-point dimension functions, Euler-class multiplicative sets $\mathcal{E}_H$ with infinite-field subspace avoidance, and rank-$1$ cyclic subgroups together with Greenlees's divisor-effectiveness correspondence.

**Main declarations**

- `AlgebraicTopology.torusCharHom`, `AlgebraicTopology.torusCharKer`, `AlgebraicTopology.saturatedCharLattice`, `AlgebraicTopology.dualTorusSubgroup`, `AlgebraicTopology.dualTorusSubgroup_le_iff`, `AlgebraicTopology.dualTorusSubgroup_injective`: characters, saturated character lattices, and order-reversing duality with connected closed subgroups of $\mathbb{T}^r$.
- `AlgebraicTopology.torusCodim`, `AlgebraicTopology.torusDim`, `AlgebraicTopology.IsCotoralOne`, `AlgebraicTopology.exists_cotoralOne_between_of_lt`, `AlgebraicTopology.torusDualSubspace`, `AlgebraicTopology.torusDualSubspaceEquiv`, `AlgebraicTopology.torusCodim_torusDualSubspace`: codimension, dimension, cotoral steps, and involutive dot-product duality.
- `AlgebraicTopology.TorusVirtualRep`, `AlgebraicTopology.TorusVirtualRep.IsActual`, `AlgebraicTopology.TorusVirtualRep.posPart`, `AlgebraicTopology.TorusVirtualRep.negPart`, `AlgebraicTopology.TorusVirtualRep.HasNoTrivialSummand`, `AlgebraicTopology.TorusVirtualRep.complexFixedDim`, `AlgebraicTopology.TorusVirtualRep.realFixedDim`, `AlgebraicTopology.TorusVirtualRep.complexFixedDimSubgroup`, `AlgebraicTopology.TorusVirtualRep.realFixedDimSubgroup`, `AlgebraicTopology.TorusVirtualRep.IsEffectiveDim`, `AlgebraicTopology.TorusVirtualRep.IsEffectiveSubgroupDim`: complex virtual representations and connected/subgroup fixed-point dimension functions.
- `AlgebraicTopology.charEulerClass`, `AlgebraicTopology.exists_mem_notMem_biUnion_submodule`, `AlgebraicTopology.eulerSubmonoid`, `AlgebraicTopology.zero_notMem_eulerSubmonoid`, `AlgebraicTopology.charEulerClass_mem_eulerSubmonoid_iff`, `AlgebraicTopology.jointCharSubspace`, `AlgebraicTopology.prod_charEulerClass_mem_eulerSubmonoid_iff`: character Euler classes, multiplicative sets $\mathcal{E}_H$, infinite-field subspace avoidance, and joint kernel support criteria.
- `AlgebraicTopology.cyclicSubgroup`, `AlgebraicTopology.cyclicSubgroup_le_iff`, `AlgebraicTopology.cyclicSubgroup_injective`, `AlgebraicTopology.rankOneTorusCyclicSubgroup`, `AlgebraicTopology.rankOneFixedDim`, `AlgebraicTopology.rankOnePrincipalDivisor`, `AlgebraicTopology.rankOneDivisor`, `AlgebraicTopology.rankOneDivisor_apply`, `AlgebraicTopology.rankOneDivisor_effective_iff`: finite cyclic subgroups of $\mathbb{T}^1$ and the rank-$1$ divisor-effectiveness correspondence.

**Literature-linked results**

- *theorem, close match* — Order-reversing Galois correspondence between saturated sublattices of ℤ^ι and closed connected subgroups of T, dimension-codimension additivity, and rank-1 divisor characterization of effective virtual S^1-representations. (5 declarations; Bröcker & tom Dieck 1985; tom Dieck 1987; Greenlees & May 1995; Shipley 2002)

**Sources**: [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Greenlees & May 1995](https://doi.org/10.1090/memo/0543), *Generalized Tate cohomology*; [Shipley 2002](https://doi.org/10.1093/qjmath/53.1.87), *An Algebraic Model for Rational S1-Equivariant Stable Homotopy Theory*


### Equivariant Transfer Systems, Saturated Hulls, Compatible Pairs, and Chain Enumeration

`PaperLib.AlgebraicTopology.Equivariant.TransferSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/TransferSystem.lean) · 116 public theorems · 32 definitions · 1,231 lines

Combinatorial theory of equivariant transfer systems on subgroup lattices of groups and on meet-semilattices, Rubin's one-step saturated hull formula, compatible pairs for bi-incomplete Tambara functors, commutative-group lattice bridges, and Catalan enumeration on finite chains.

**Main declarations**

- `AlgebraicTopology.IsTransferSystem`, `AlgebraicTopology.TransferSystem`, `AlgebraicTopology.TransferSystem.instCompleteLattice`, `AlgebraicTopology.TransferSystem.orderIsoOfMulEquiv`.
- `AlgebraicTopology.TransferSystem.IsSaturated`, `AlgebraicTopology.TransferSystem.saturatedHull`, `AlgebraicTopology.TransferSystem.saturatedHull_rel_iff`, `AlgebraicTopology.TransferSystem.saturatedHullClosure`, `AlgebraicTopology.TransferSystem.IsCompatiblePair`.
- `AlgebraicTopology.IsLatticeTransferSystem`, `AlgebraicTopology.LatticeTransferSystem`, `AlgebraicTopology.LatticeTransferSystem.orderIsoOfOrderIso`, `AlgebraicTopology.TransferSystem.orderIsoLatticeTransferSystem`, `AlgebraicTopology.TransferSystem.orderIsoOfSubgroupOrderIso`, `AlgebraicTopology.LatticeTransferSystem.isCompatiblePair_iff_saturatedHull_le`.
- `AlgebraicTopology.LatticeTransferSystem.finPivotEquiv`, `AlgebraicTopology.LatticeTransferSystem.finDecompEquiv`, `AlgebraicTopology.LatticeTransferSystem.natCard_fin`, `AlgebraicTopology.LatticeTransferSystem.finThreeNonSaturated`.

**Literature-linked results**

- *theorem, exact match* — Complete lattice structure and subgroup-lattice invariance of TransferSystem G, Catalan-number enumeration |LatticeTransferSystem (Fin (n+1))| = C_{n+1} on finite chains, and existence of non-saturated transfer systems on chains of length ≥ 3. (4 declarations; Rubin 2021; Balchin, Barnes & Roitzheim 2021; Blumberg & Hill 2021)

**Sources**: [May, Cole, Comezana et al. 1996](https://doi.org/10.1090/cbms/091), *Equivariant Homotopy and Cohomology Theory*; [tom Dieck 1979](https://doi.org/10.1007/bfb0085965), *Transformation Groups and Representation Theory*; [Rubin 2021](https://doi.org/10.2140/agt.2021.21.3513), *Combinatorial N∞ operads*; [Balchin, Barnes & Roitzheim 2021](https://doi.org/10.2140/pjm.2021.315.285), *N∞-operads and associahedra*; [Blumberg & Hill 2021](https://doi.org/10.48550/arxiv.2104.10521), *Bi-incomplete Tambara functors*; [Franchere, Ormsby, Osorno et al. 2022](https://doi.org/10.4310/hha.2022.v24.n2.a6), *Self-duality of the lattice of transfer systems via weak factorization systems*


### Transfer and Cotransfer Subcategories, Lattice Squares, and Lifting Self-Duality

`PaperLib.AlgebraicTopology.Equivariant.TransferSystem.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/TransferSystem/Basic.lean) · 93 public theorems · 13 definitions · 1,464 lines

This module develops the categorical and order-theoretic foundations of transfer and cotransfer subcategories (`PaperLib.CategoryTheory.TransferSubcategory` and `PaperLib.CategoryTheory.CotransferSubcategory`) on general categories and on lattices viewed as thin categories:

1. **Preorder lifting, partial-order retracts, lattice squares, and short arrows**:
- Retract stability `PaperLib.CategoryTheory.TransferSystem.isStableUnderRetracts_of_partialOrder` on partial orders, preorder lifting `PaperLib.CategoryTheory.hasLiftingProperty_iff_le`, join/meet characterizations of pushouts and pullbacks on lattices, categorical short arrows `PaperLib.CategoryTheory.IsShortArrow` (`PaperLib.CategoryTheory.isShortArrow_homOfLE_iff`), and short-arrow criteria for upper, lower, and finite-lattice modularity.
2. **Transfer and cotransfer subcategories, complete lattices, and Rubin's generation formula**:
- Mixin classes `PaperLib.CategoryTheory.MorphismProperty.IsTransfer` and `PaperLib.CategoryTheory.MorphismProperty.IsCotransfer`, bundled complete lattices `PaperLib.CategoryTheory.TransferSubcategory` and `PaperLib.CategoryTheory.CotransferSubcategory`, closures `PaperLib.CategoryTheory.MorphismProperty.transferClosure` and `PaperLib.CategoryTheory.MorphismProperty.cotransferClosure`, Rubin's explicit pullback/pushout multiplicative-closure formulas, and `Finite`, `Fintype`, and `DecidableEq` instances.
3. **Lifting Galois connection, weak factorization systems, and self-duality on finite lattices**:
- Lifting instances `instIsCotransferLlp` and `instIsTransferRlp`, bundled maps `TransferSubcategory.llpCotransfer` and `CotransferSubcategory.rlpTransfer`, canonical weak factorization systems `(T.llp, T)` and `(K, K.rlp)` on finite lattices, saturation characterizations `rlp_llp_of_isTransfer` and `llp_rlp_of_isCotransfer`, dual order isomorphisms `TransferSubcategory.llpOrderIso` and `CotransferSubcategory.rlpOrderIso`, and `TransferSubcategory.card_eq_card_cotransferSubcategory`.
4. **Luo–Rognerud chain nonmodularity and concrete benchmarks**:
- Strict three-element chain nonmodularity `TransferSubcategory.not_isModularLattice_of_lt_lt`, together with benchmarks on `Bool` (`TransferSubcategory.orderIsoBool`, `TransferSubcategory.card_bool`, `TransferSubcategory.instIsModularLatticeBool`) and `Fin 3` (`TransferSubcategory.not_isModularLattice_fin_three`).

**Main declarations (inside `namespace PaperLib.CategoryTheory`)**

- `TransferSystem.isStableUnderRetracts_of_partialOrder`, `hasLiftingProperty_iff_le`, `Limits.isPushout_sup`, `Limits.isPushout_iff_eq_sup`, `Limits.isPullback_inf`, `Limits.isPullback_iff_eq_inf`, `MorphismProperty.pushouts_homOfLE_iff`, `MorphismProperty.pullbacks_homOfLE_iff`.
- `IsShortArrow`, `isShortArrow_homOfLE_iff`, `isUpperModularLattice_iff_pushout_isShortArrow`, `isLowerModularLattice_iff_pullback_isShortArrow`, `isModularLattice_iff_isUpperModularLattice_and_isLowerModularLattice`, `isModularLattice_iff_pushout_and_pullback_isShortArrow`.
- `MorphismProperty.IsTransfer`, `MorphismProperty.IsCotransfer`, `TransferSubcategory`, `CotransferSubcategory`, `MorphismProperty.transferClosure`, `MorphismProperty.cotransferClosure`, `MorphismProperty.transferClosure_toMorphismProperty`, `MorphismProperty.cotransferClosure_toMorphismProperty`.
- `TransferSubcategory.llpCotransfer`, `CotransferSubcategory.rlpTransfer`, `MorphismProperty.rlp_llp_of_isTransfer`, `MorphismProperty.llp_rlp_of_isCotransfer`, `MorphismProperty.isTransfer_iff_rlp_llp_eq`, `MorphismProperty.isCotransfer_iff_llp_rlp_eq`, `TransferSubcategory.llpOrderIso`, `CotransferSubcategory.rlpOrderIso`, `TransferSubcategory.card_eq_card_cotransferSubcategory`.
- `TransferSubcategory.not_isModularLattice_of_lt_lt`, `TransferSubcategory.orderIsoBool`, `TransferSubcategory.card_bool`, `TransferSubcategory.instIsModularLatticeBool`, `TransferSubcategory.not_isModularLattice_fin_three`.

**Literature-linked results**

- *theorem, exact match* — Franchere–Ormsby–Osorno–Qin–Waugh bijection between transfer systems and weak factorization systems (cotransfer, transfer) on a finite lattice, modular-lattice covering preservation, and self-duality |Transfer(P)| = |Cotransfer(P)|. (5 declarations; Franchere, Ormsby, Osorno et al. 2022; Balchin, Ormsby, Osorno & Roitzheim 2023)

**Sources**: [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical algebra*; [Franchere, Ormsby, Osorno et al. 2022](https://doi.org/10.4310/hha.2022.v24.n2.a6), *Self-duality of the lattice of transfer systems via weak factorization systems*; [Balchin, Ormsby, Osorno & Roitzheim 2023](https://doi.org/10.1007/s00209-023-03287-6), *Model structures on finite total orders*; [Rubin 2021](https://doi.org/10.2140/agt.2021.21.3513), *Combinatorial N∞ operads*


### Left and Right Bousfield Localizations and the Golden Arrows Theorem on Finite Lattices

`PaperLib.AlgebraicTopology.Equivariant.TransferSystem.Bousfield` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/TransferSystem/Bousfield.lean) · 44 public theorems · 16 definitions · 1,499 lines

This module develops the general theory of left and right Bousfield localizations (`PaperLib.HomotopicalAlgebra.leftLocalization` and `PaperLib.HomotopicalAlgebra.rightLocalization`) on finite bounded lattices (`[Lattice L] [BoundedOrder L] [Finite L]`):

1. **Wide decomposable closures and cotransfer trivial cofibrations**:
- `PaperLib.CategoryTheory.MorphismProperty.wideDecomposableClosure` with its Galois adjunction `wideDecomposableClosure_le_iff`, idempotence, and monotonicity, together with bundled `PaperLib.HomotopicalAlgebra.ModelCategory.trivialCofibrationCotransfer`.
2. **Fibration- and cofibration-filtered iterative closures, existence, and universal properties**:
- Iterative sequences `rightLocalizationIterAF`, `rightLocalizationIterW`, `leftLocalizationIterAC`, and `leftLocalizationIterW`, finite stabilization, unconditional closed model structures `rightLocalization` and `leftLocalization`, uniqueness, Quillen universal properties on finite lattices, and preservation under left and right Quillen functors to preorder model categories.
3. **Union and short-arrow decompositions and Bousfield reachability**:
- Decomposition of localizations at unions (`leftLocalization_sup`, `rightLocalization_sup`) and composites (`leftLocalization_comp`, `rightLocalization_comp`), together with the equivalence between Bousfield reachability from `ModelCategory.discrete L` via arbitrary morphism sets, single morphisms, and single short arrows (`IsBousfieldReachable`, `IsBousfieldReachableSingle`, `IsBousfieldReachableShort`, `isBousfieldReachable_iff_short`).
4. **The Carnero Bravo–Goyal–Martínez Alberga–Ng–Roitzheim–Tolosa Golden Arrows theorem**:
- Maximal source and target sets `goldenTargetSet` and `goldenSourceSet`, the Golden Arrows morphism property `goldenArrows`, and the exact formula `trivialFibrationTransfer_eq_transferClosure_sup_goldenArrows` (`rightLocalization_trivialFibrationTransfer`).

**Main definitions**

- `PaperLib.CategoryTheory.MorphismProperty.wideDecomposableClosure`: smallest wide decomposable morphism property containing a given class `S`.
- `PaperLib.HomotopicalAlgebra.ModelCategory.trivialCofibrationCotransfer`: bundled cotransfer subcategory of trivial cofibrations of a model category.
- `PaperLib.HomotopicalAlgebra.rightLocalizationIterAF`, `PaperLib.HomotopicalAlgebra.rightLocalizationIterW`, `PaperLib.HomotopicalAlgebra.leftLocalizationIterAC`, `PaperLib.HomotopicalAlgebra.leftLocalizationIterW`: iterative closures for Bousfield localizations on a finite bounded lattice.
- `PaperLib.HomotopicalAlgebra.rightLocalization`, `PaperLib.HomotopicalAlgebra.leftLocalization`: unconditional right and left Bousfield localizations on a finite bounded lattice.
- `PaperLib.HomotopicalAlgebra.IsBousfieldReachable`, `PaperLib.HomotopicalAlgebra.IsBousfieldReachableSingle`, `PaperLib.HomotopicalAlgebra.IsBousfieldReachableShort`: Bousfield reachability predicates.
- `PaperLib.HomotopicalAlgebra.goldenTargetSet`, `PaperLib.HomotopicalAlgebra.goldenSourceSet`, `PaperLib.HomotopicalAlgebra.goldenArrows`: maximal source/target sets and Golden Arrows.

**Main results**

- `PaperLib.CategoryTheory.MorphismProperty.wideDecomposableClosure_le_iff`, `PaperLib.CategoryTheory.MorphismProperty.wideDecomposableClosure_mono`, `PaperLib.CategoryTheory.MorphismProperty.wideDecomposableClosure_eq_self`.
- `PaperLib.HomotopicalAlgebra.exists_rightLocalizationIter_stabilizes`, `PaperLib.HomotopicalAlgebra.exists_leftLocalizationIter_stabilizes`, `PaperLib.HomotopicalAlgebra.rightLocalization_weakEquivalences_le`, `PaperLib.HomotopicalAlgebra.rightLocalization_eq_of_universal`, `PaperLib.HomotopicalAlgebra.leftLocalization_weakEquivalences_le`, `PaperLib.HomotopicalAlgebra.leftLocalization_eq_of_universal`, `PaperLib.HomotopicalAlgebra.isLeftQuillen_leftLocalization_of_preorder`, `PaperLib.HomotopicalAlgebra.isRightQuillen_rightLocalization_of_preorder`.
- `PaperLib.HomotopicalAlgebra.leftLocalization_sup`, `PaperLib.HomotopicalAlgebra.rightLocalization_sup`, `PaperLib.HomotopicalAlgebra.leftLocalization_comp`, `PaperLib.HomotopicalAlgebra.rightLocalization_comp`, `PaperLib.HomotopicalAlgebra.isBousfieldReachable_iff_short`.
- `PaperLib.HomotopicalAlgebra.goldenArrows_le_trivialFibrations`, `PaperLib.HomotopicalAlgebra.trivialFibrationTransfer_eq_transferClosure_sup_goldenArrows`, `PaperLib.HomotopicalAlgebra.rightLocalization_trivialFibrationTransfer`.

**Literature-linked results**

- *theorem, close match* — Existence and universal Quillen-adjunction properties of left and right Bousfield localizations on finite lattices, collapse of iterated Bousfield reachability to a single left followed by a single right localization along short arrows, and the golden-arrows formula for right-localized trivial fibrations. (6 declarations; Balchin, Ormsby, Osorno & Roitzheim 2023; Barwick 2010; Hirschhorn 2009)

**Sources**: [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical algebra*; [Barwick 2010](https://doi.org/10.4310/hha.2010.v12.n2.a9), *On left and right model categories and left and right Bousfield localizations*; [Balchin, Ormsby, Osorno & Roitzheim 2023](https://doi.org/10.1007/s00209-023-03287-6), *Model structures on finite total orders*


### Decomposability, Weak Equivalence Properties, and Model Structures on Finite Lattices

`PaperLib.AlgebraicTopology.Equivariant.TransferSystem.ModelStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/TransferSystem/ModelStructure.lean) · 75 public theorems · 14 definitions · 1,390 lines

This module develops the homotopy-theoretic classification of closed model category structures (`HomotopicalAlgebra.ModelCategory`) on preorders and finite bounded lattices via transfer and cotransfer subcategories:

1. **Object equivalence, thin homotopy categories, and component comparison on preorders**: zig-zag object equivalence `PaperLib.CategoryTheory.MorphismProperty.ObjEqv` (`PaperLib.HomotopicalAlgebra.WeakEqvRel`), thinness of localizations (`PaperLib.HomotopicalAlgebra.subsingleton_hom_of_isLocalization`), cofibrant-to-fibrant order comparison, and connected-component criteria for weak equivalences.
2. **Decomposable morphism properties and Droz–Zakharevich decomposability**: `PaperLib.CategoryTheory.MorphismProperty.IsDecomposable`, automatic two-out-of-three closure (`PaperLib.CategoryTheory.MorphismProperty.instHasTwoOutOfThreePropertyOfIsDecomposable`), and Droz–Zakharevich decomposability `PaperLib.HomotopicalAlgebra.instIsDecomposableWeakEquivalences` on preorder (hence lattice) model categories.
3. **Extremal contained (co)transfer subcategories and weak equivalence characterizations**: `PaperLib.CategoryTheory.MorphismProperty.maxTransferSubcategory`, `PaperLib.CategoryTheory.MorphismProperty.maxCotransferSubcategory`, `PaperLib.CategoryTheory.MorphismProperty.minAcyclicFibrations`, short-arrow chain factorizations, and the Mazur–Osorno–Roitzheim–Santhanam–Van Niel–Zapata Castro theorems `PaperLib.HomotopicalAlgebra.isWeakEquivalenceProperty_iff_comp_eq` and `PaperLib.HomotopicalAlgebra.isWeakEquivalenceProperty_iff_shortArrow_factorization`.
4. **Acyclic-fibration interval theorem, classification, finiteness, and `Bool` benchmark**: `PaperLib.HomotopicalAlgebra.minTransferSubcategory`, explicit model-structure constructor `PaperLib.HomotopicalAlgebra.ModelCategory.ofWeakEquivalenceAndTransfer`, interval characterizations `PaperLib.HomotopicalAlgebra.exists_modelCategory_with_trivialFibrations_iff` and `PaperLib.HomotopicalAlgebra.exists_modelCategory_with_trivialFibrations_iff_le`, sigma-interval equivalence `PaperLib.HomotopicalAlgebra.ModelCategory.equivSigmaTransferInterval`, `Finite` / `Fintype` / `DecidableEq` instances on `ModelCategory L`, and `PaperLib.HomotopicalAlgebra.ModelCategory.card_bool`.

**Main definitions**

- `PaperLib.CategoryTheory.MorphismProperty.ObjEqv`, `PaperLib.HomotopicalAlgebra.WeakEqvRel`: zig-zag connected-component equivalence relation of a morphism property and of weak equivalences.
- `PaperLib.CategoryTheory.MorphismProperty.IsDecomposable`: morphism properties closed under factoring compositions.
- `PaperLib.HomotopicalAlgebra.IsWeakEquivalenceProperty`: predicate asserting that a morphism property is the class of weak equivalences of some closed model category structure.
- `PaperLib.CategoryTheory.MorphismProperty.maxTransferSubcategory`, `PaperLib.CategoryTheory.MorphismProperty.maxCotransferSubcategory`, `PaperLib.CategoryTheory.MorphismProperty.minAcyclicFibrations`, `PaperLib.HomotopicalAlgebra.minTransferSubcategory`: extremal transfer and cotransfer subcategories contained in or generated from a morphism property.
- `PaperLib.CategoryTheory.MorphismProperty.HasShortArrowFactorization`: short-arrow pushout/pullback factorization property on a lattice.
- `PaperLib.HomotopicalAlgebra.ModelCategory.trivialFibrationTransfer`, `PaperLib.HomotopicalAlgebra.ModelCategory.ofWeakEquivalenceAndTransfer`, `PaperLib.HomotopicalAlgebra.ModelCategory.equivSigmaTransferInterval`, `PaperLib.HomotopicalAlgebra.ModelCategory.equivFinThreeBool`: bundled trivial-fibration transfer subcategories, interval model-structure constructor, and `Bool` classification equivalence.

**Main results**

- `PaperLib.HomotopicalAlgebra.subsingleton_hom_of_isLocalization`, `PaperLib.HomotopicalAlgebra.nonempty_hom_of_objEqv_of_isCofibrant_of_isFibrant`, `PaperLib.HomotopicalAlgebra.le_of_objEqv_of_isCofibrant_of_isFibrant`, `PaperLib.HomotopicalAlgebra.weakEquivalence_of_objEqv`, `PaperLib.HomotopicalAlgebra.weakEquivalence_iff_objEqv`.
- `PaperLib.CategoryTheory.MorphismProperty.instHasTwoOutOfThreePropertyOfIsDecomposable`, `PaperLib.HomotopicalAlgebra.instIsDecomposableWeakEquivalences`.
- `PaperLib.CategoryTheory.exists_shortArrow_chain`, `PaperLib.HomotopicalAlgebra.isWeakEquivalenceProperty_iff_comp_eq`, `PaperLib.HomotopicalAlgebra.isWeakEquivalenceProperty_iff_shortArrow_factorization`, `PaperLib.HomotopicalAlgebra.isWeakEquivalenceProperty_tfae`.
- `PaperLib.HomotopicalAlgebra.minTransferSubcategory_le_maxTransferSubcategory`, `PaperLib.HomotopicalAlgebra.exists_modelCategory_with_trivialFibrations_iff`, `PaperLib.HomotopicalAlgebra.exists_modelCategory_with_trivialFibrations_iff_le`, `PaperLib.HomotopicalAlgebra.ModelCategory.card_bool`, `PaperLib.HomotopicalAlgebra.ModelCategory.fintypeCard_bool`.

**Literature-linked results**

- *theorem, exact match* — Classification of Quillen model structures on a finite lattice P by pairs (W, R) of a decomposable weak-equivalence class W and a transfer system R in the interval [min_T(W), max_T(W)] (giving 3 model structures on Bool). (5 declarations; Droz & Zakharevich 2015; Balchin, Ormsby, Osorno & Roitzheim 2023)

**Sources**: [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical algebra*; [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Droz & Zakharevich 2015](https://doi.org/10.70930/tac/edjvflmi), *Model categories with simple homotopy categories*; [Balchin, Ormsby, Osorno & Roitzheim 2023](https://doi.org/10.1007/s00209-023-03287-6), *Model structures on finite total orders*; [Franchere, Ormsby, Osorno et al. 2022](https://doi.org/10.4310/hha.2022.v24.n2.a6), *Self-duality of the lattice of transfer systems via weak factorization systems*


### Triangulated Slice Filtrations, Slice Towers, and Finite Tower Recognition

`PaperLib.AlgebraicTopology.Equivariant.TriangulatedSliceTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Equivariant/TriangulatedSliceTower.lean) · 84 public theorems · 28 definitions · 1,080 lines

Domain-agnostic `ℤ`-indexed slice filtrations, functorial slice localization towers, single-slice collapses, and finite slice tower recognition on pretriangulated categories:

1. Antitone `ℤ`-indexed slice filtrations `IsSliceFiltration τ`, slice predicates `IsSliceGE`, `IsSliceLE`, and `IsSlice`, slice functors `sliceFunctor`, and distinguished triangles `sliceFiberTriangle` under positive suspension stability `IsStableUnderShiftBy (1 : ℤ)`.
2. Localization and vanishing criteria (`isSliceLE_iff_isIso_η`, `isSliceGE_iff_isZero_loc`, `isSlice_sliceFunctor`, `isSlice_iff_iso_sliceFunctor`), single-slice tower collapse, and asymmetric Hom-orthogonality of slice layers.
3. Hill–Hopkins–Ravenel finite slice tower recognition (`FiniteSliceTower`, `locIsoTop`, `locIsoSection`, `locIsoSectionAt`, `locIsoSectionSucc`, `isZero_loc_of_lt_bottom`, `sliceIsoFiber`, `sliceIsoBottom`, `isZero_slice_of_forall_ne`) and `[Nontrivial]` three-stage witnesses on `PeriodicVectorCat ℚ × PeriodicVectorCat ℚ × PeriodicVectorCat ℚ`.

**Main declarations**

- `CategoryTheory.IsSliceFiltration`, `CategoryTheory.IsSliceGE`, `CategoryTheory.IsSliceLE`, `CategoryTheory.IsSlice`, `CategoryTheory.isSliceLE_iff_isIso_η`, `CategoryTheory.isSliceGE_iff_isZero_loc`.
- `CategoryTheory.sliceFunctor`, `CategoryTheory.sliceTransition`, `CategoryTheory.sliceFiberTriangle`, `CategoryTheory.isSlice_sliceFunctor`, `CategoryTheory.isSlice_iff_iso_sliceFunctor`.
- `CategoryTheory.FiniteSliceTower` and its recognition API (`locIsoTop`, `locIsoSection`, `locIsoSectionAt`, `locIsoSectionSucc`, `isZero_loc_of_lt_bottom`, `sliceIsoFiber`, `sliceIsoBottom`, `isZero_slice_of_forall_ne`).
- `CategoryTheory.tripleFiltrationProp`, `CategoryTheory.instIsSliceFiltrationTripleFiltrationProp`, `CategoryTheory.tripleSliceLocalization`, `CategoryTheory.tripleFiniteSliceTower`, `CategoryTheory.periodicTripleFiniteSliceTower_slices_not_isZero`, `CategoryTheory.periodicTriple_unit_not_isSlice`, `CategoryTheory.periodicTriple_isSliceGE_and_not_isSliceLE`.

**Literature-linked results**

- *theorem, exact match* — Slice orthogonality Hom(≥ n, ≤ n - 1) = 0, vanishing of pure m-slices in distinct degrees, extension closure of n-slices in distinguished triangles, and exactness/vanishing properties of finite slice towers. (5 declarations; Hill, Hopkins & Ravenel 2016; Hill, Hopkins & Ravenel 2016; Neeman 2001)

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [May, Cole, Comezana et al. 1996](https://doi.org/10.1090/cbms/091), *Equivariant Homotopy and Cohomology Theory*; [Hill, Hopkins & Ravenel 2016](https://doi.org/10.4007/annals.2016.184.1.1), *On the nonexistence of elements of Kervaire invariant one*; [Hill, Hopkins & Ravenel 2016](https://doi.org/10.1007/s40590-016-0129-3), *The slice spectral sequence for certain RO(C_{p^n})-graded suspensions of H Z*


