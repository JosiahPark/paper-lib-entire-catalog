# Compact Lie

Area `PaperLib.GroupTheory.CompactLie` of DeepMind's PaperLib: 9 modules, 390 public theorems, 136 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BinaryPolyhedralSU2` | 54 | Binary Polyhedral, Dihedral, and Cyclic Subgroups of $\mathrm{SU}(2)$ |
| `CircleSubgroups` | 39 | Closed and Finite Subgroups of the Circle Group |
| `ClassicalFamilies` | 60 | Classical Compact Matrix Groups, Maximal Tori, Weyl Actions, and Simultaneous Conjugacy |
| `CocharacterRegular` | 47 | Cocharacter Lattices, Central Tori, and Regular Torus Normalizers in Compact Lie Groups |
| `IsotropySubconjugacy` | 14 | Montgomery–Zippin Subgroup Neighborhoods and Tube Isotropy Subconjugacy |
| `PolyhedralSO3` | 63 | Polyhedral Normalizers in $\mathrm{SU}(2)$ and Polyhedral Subgroups of $\mathrm{SO}(3)$ |
| `SU2RepresentationNormalizers` | 32 | Normalizers of Irreducible `SU(2)` Representations and `V_4(SU(2))` in `Sp(2)` |
| `TorusNormalizers` | 50 | Torus Normalizers, Subgroup Extensions, and Component Epimorphisms in Compact Lie Groups |
| `UnitaryBlockNormalizers` | 31 | Stabilizer Normalizers and Unitary Block Normalizers |

### Binary Polyhedral, Dihedral, and Cyclic Subgroups of $\mathrm{SU}(2)$

`PaperLib.GroupTheory.CompactLie.BinaryPolyhedralSU2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/CompactLie/BinaryPolyhedralSU2.lean) · 54 public theorems · 17 definitions · 1,301 lines

Develops the closed cyclic, binary dihedral, torus-normalizer, and finite binary polyhedral subgroups inside $\mathrm{SU}(2)$ in Lean under standard Lean axioms, together with their topological closedness, central involution membership, exact cardinalities, perfectness of the binary icosahedral group, and normalizer and Weyl-group computations for the infinite and dihedral families:

1. **Torus normalizer, cyclic, and binary dihedral subgroups**: the maximal-torus normalizer $\mathrm{Pin}(2)$ (`Matrix.pin2Subgroup`), cyclic subgroups $C_n \le T_{\mathrm{SU}(2)}$ (`Matrix.su2CyclicSubgroup n`), and binary dihedral inclusions and intersections for `TauCeti.SU2.binaryDihedralSubgroup n`, including $Q_4 \le \mathrm{SU}(2)$ conjugacy to $C_4$.
2. **Binary tetrahedral, octahedral, and icosahedral subgroups**: the Hurwitz binary tetrahedral group $\widetilde{A}_4$ (`Matrix.binaryTetrahedralSU2`, order $24$), binary octahedral group $\widetilde{\Sigma}_4$ (`Matrix.binaryOctahedralSU2`, order $48$, normalizing $Q_8$ and $\widetilde{A}_4$), and binary icosahedral group $\widetilde{A}_5 = 2I$ (`Matrix.binaryIcosahedralSU2`, order $120$, perfect with trivial abelianization).
3. **Normalizers and Weyl groups in $\mathrm{SU}(2)$**: normalizer and `normalizerQuotient` identifications for $T_{\mathrm{SU}(2)}$ ($N = \mathrm{Pin}(2)$, $W \simeq C_2$), $\mathrm{Pin}(2)$ (self-normalizing, $W = 1$), $C_n$ for $n \ge 3$ ($N = \mathrm{Pin}(2)$), and $Q_{4n}$ for $n \ge 3$ ($N = Q_{8n}$, $W \simeq C_2$). The normalizers of $Q_8$, $\widetilde{A}_4$, $\widetilde{\Sigma}_4$, and $\widetilde{A}_5$ are established alongside their $\mathrm{SO}(3)$ images in `PaperLib.GroupTheory.CompactLie.PolyhedralSO3`.

**Main declarations**

- `Matrix.pin2Subgroup`, `Matrix.su2CyclicSubgroup`, `Matrix.su2CyclicSubgroupEquiv`, `Matrix.binaryTetrahedralSU2`, `Matrix.binaryOctahedralSU2`, `Matrix.binaryIcosahedralSU2`: closed subgroups of $\mathrm{SU}(2)$ and canonical group isomorphisms.
- `Matrix.isClosed_pin2Subgroup`, `Matrix.isClosed_su2CyclicSubgroup`, `Matrix.isClosed_binaryDihedralSubgroup`, `Matrix.isClosed_binaryTetrahedralSU2`, `Matrix.isClosed_binaryOctahedralSU2`, `Matrix.isClosed_binaryIcosahedralSU2`: topological closedness in $\mathrm{SU}(2)$.
- `Matrix.natCard_su2CyclicSubgroup`, `Matrix.natCard_binaryTetrahedralSU2`, `Matrix.natCard_binaryOctahedralSU2`, `Matrix.natCard_binaryIcosahedralSU2`, `Matrix.subsingleton_abelianization_binaryIcosahedralSU2`: exact subgroup orders and perfectness of $2I$.
- `Matrix.normalizer_su2Torus_eq_pin2Subgroup`, `Matrix.su2TorusNormalizerQuotientEquiv`, `Matrix.normalizer_pin2Subgroup`, `Matrix.subsingleton_pin2Subgroup_normalizerQuotient`, `Matrix.normalizer_su2CyclicSubgroup`, `Matrix.normalizer_binaryDihedralSubgroup`, `Matrix.binaryDihedralNormalizerQuotientEquiv`: normalizers and Weyl groups in $\mathrm{SU}(2)$.

**Literature-linked results**

- *theorem, close match* — Pin(2), cyclic C_n, and binary tetrahedral (2T), binary octahedral (2O), and binary icosahedral (2I) closed subgroups of SU(2), together with Weyl quotient equivalences. (7 declarations; Bröcker & tom Dieck 1985; Serre 1977)
- *theorem, close match* — Exact orders, closedness, perfectness of 2I (order 120), and normalizer identifications in SU(2). (8 declarations; Bröcker & tom Dieck 1985; Serre 1977)

**Sources**: [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; Bourbaki 2002, *Lie Groups and Lie Algebras, Chapters 4–6*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*


### Closed and Finite Subgroups of the Circle Group

`PaperLib.GroupTheory.CompactLie.CircleSubgroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/CompactLie/CircleSubgroups.lean) · 39 public theorems · 5 definitions · 641 lines

This module classifies all finite and all closed subgroups of the complex unit circle `Circle`, together with their real linear spans inside `ℂ` and their complex power moments:

1. **`N`-th roots of unity (`Circle.rootsOfUnitySubgroup`)**: the subgroup `{z : Circle | z ^ N = 1}`, proved closed for all `N : ℕ` (`isClosed_rootsOfUnitySubgroup`), identified with `Multiplicative (ZMod N)` (`zmodMulEquivRootsOfUnitySubgroup`), cyclic of exact cardinality `N` (`isCyclic_rootsOfUnitySubgroup`, `finite_rootsOfUnitySubgroup`, `natCard_rootsOfUnitySubgroup`) and generated by `Circle.exp (2 * Real.pi / N)` for `0 < N` (`rootsOfUnitySubgroup_eq_closure_exp`), ordered by divisibility (`rootsOfUnitySubgroup_le_iff`, `rootsOfUnitySubgroup_inj`), and containing `-1` precisely when `Even N` (`neg_one_mem_rootsOfUnitySubgroup_iff`).
2. **Classification of finite and closed subgroups**: transporting `AddCircle.exists_eq_torsionBy` and `AddCircle.dense_addSubgroup_iff_ne_zmultiples` along `AddCircle.homeomorphCircle`, every finite subgroup of `Circle` is `rootsOfUnitySubgroup N` for a unique `0 < N` (`Circle.exists_eq_rootsOfUnitySubgroup_of_finite`), every closed subgroup of `Circle` is either `⊤` or `rootsOfUnitySubgroup N` for some `0 < N` (`Circle.eq_top_or_exists_eq_rootsOfUnitySubgroup`), and a closed subgroup of `Circle` is infinite if and only if it is `⊤` (`Circle.isClosed_and_infinite_iff_eq_top`).
3. **Real-span classification in `ℂ`**: for `0 < N`, the `ℝ`-linear span of `rootsOfUnitySubgroup N` inside `ℂ` equals `⊤` if and only if `3 ≤ N` (`Circle.span_real_rootsOfUnitySubgroup_eq_top_iff`), the full circle spans `ℂ` over `ℝ` (`Circle.span_real_top_eq_top`), and a closed subgroup of `Circle` spans `ℂ` over `ℝ` if and only if it is `⊤` or `rootsOfUnitySubgroup N` with `3 ≤ N` (`Circle.span_real_eq_top_iff_of_isClosed`), illustrated at `N = 1, 2, 3, 4`.
4. **Power moments on `rootsOfUnitySubgroup N`**: exact computation of `∑ z : rootsOfUnitySubgroup N, (z.1 : ℂ) ^ k` (`Circle.sum_pow_coe_rootsOfUnitySubgroup`), vanishing of the first moment for `2 ≤ N` (`Circle.sum_coe_rootsOfUnitySubgroup_eq_zero`) and of the second moment for `3 ≤ N` (`Circle.sum_sq_coe_rootsOfUnitySubgroup_eq_zero`), contrasted with `N = 1` and `N = 2` (`Circle.sum_coe_rootsOfUnitySubgroup_one`, `Circle.sum_sq_coe_rootsOfUnitySubgroup_two`).

**Main declarations**

- `AddCircle.continuousMulEquivCircle`, `AddCircle.eq_top_or_exists_eq_torsionBy_of_isClosed`, `AddCircle.isClosed_and_infinite_iff_eq_top`
- `Circle.rootsOfUnitySubgroup`, `Circle.rootsOfUnitySubgroup_def`, `Circle.mem_rootsOfUnitySubgroup_iff`, `Circle.isClosed_rootsOfUnitySubgroup`, `Circle.zmodMulEquivRootsOfUnitySubgroup`, `Circle.finite_rootsOfUnitySubgroup`, `Circle.natCard_rootsOfUnitySubgroup`, `Circle.rootsOfUnitySubgroup_le_iff`, `Circle.rootsOfUnitySubgroup_inj`, `Circle.rootsOfUnitySubgroup_injective`, `Circle.rootsOfUnitySubgroup_eq_closure_exp`, `Circle.isCyclic_rootsOfUnitySubgroup`, `Circle.neg_one_mem_rootsOfUnitySubgroup_iff`
- `Circle.exists_eq_rootsOfUnitySubgroup_of_finite`, `Circle.eq_top_or_exists_eq_rootsOfUnitySubgroup`, `Circle.isClosed_and_infinite_iff_eq_top`, `Circle.infinite_iff_eq_top_of_isClosed`
- `Circle.span_real_rootsOfUnitySubgroup_eq_top_iff`, `Circle.span_real_rootsOfUnitySubgroup_one_ne_top`, `Circle.span_real_rootsOfUnitySubgroup_two_ne_top`, `Circle.span_real_rootsOfUnitySubgroup_three_eq_top`, `Circle.span_real_rootsOfUnitySubgroup_four_eq_top`, `Circle.span_real_top_eq_top`, `Circle.span_real_eq_top_iff_of_isClosed`
- `Circle.sum_pow_coe_rootsOfUnitySubgroup`, `Circle.sum_coe_rootsOfUnitySubgroup_eq_zero`, `Circle.sum_coe_rootsOfUnitySubgroup_one`, `Circle.sum_sq_coe_rootsOfUnitySubgroup_eq_zero`, `Circle.sum_sq_coe_rootsOfUnitySubgroup_two`

**Literature-linked results**

- *theorem, exact match* — Closed N-th roots-of-unity subgroup μ_N ≤ S¹, cyclic ZMod N isomorphism, and topological group isomorphism ℝ/ℤ ≃ₜ* S¹. (3 declarations; Bröcker & tom Dieck 1985)
- *theorem, close match* — Dichotomy classifying closed subgroups of S¹ into S¹ and μ_N (N ≥ 1), real-span criterion N ≥ 3, and root-of-unity power-sum orthogonality. (7 declarations; Bröcker & tom Dieck 1985)

**Sources**: [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1--3*


### Classical Compact Matrix Groups, Maximal Tori, Weyl Actions, and Simultaneous Conjugacy

`PaperLib.GroupTheory.CompactLie.ClassicalFamilies` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/CompactLie/ClassicalFamilies.lean) · 60 public theorems · 22 definitions · 1,389 lines

This module develops the (under standard Lean axioms) algebraic theory of the classical compact matrix families $\mathrm{U}(n)$, $\mathrm{SU}(n)$, and $\mathrm{Sp}(n) = \mathrm{U}(M_n(\mathbb{H}))$ on their canonical Mathlib carriers `Matrix.unitaryGroup (Fin n) ℂ`, `Matrix.specialUnitaryGroup (Fin n) ℂ`, and `unitary (Matrix (Fin n) (Fin n) ℍ[ℝ])`:

1. **Inductive block inclusions, determinant map, and rank-one isomorphisms**: injective upper-left block embeddings `unitarySuccEmb`, `specialUnitarySuccEmb`, and `compactSymplecticSuccEmb` via `Matrix.blockSucc`; the determinant homomorphism `unitaryDetHom : Matrix.unitaryGroup (Fin n) ℂ →* Circle` (and its `U(1)`-valued companion `unitaryDetToUnitaryOne`), its compatibility with block inclusion, exact kernel identification with `SU(n)`, and surjectivity for $n \ge 1$; and the base-case equivalences `specialUnitaryOneUnique` ($\mathrm{SU}(1) \cong 1$), `unitaryOneMulEquivCircle` ($\mathrm{U}(1) \simeq^* S^1$), and `compactSymplecticOneMulEquivSU2` ($\mathrm{Sp}(1) \simeq^* \mathrm{SU}(2)$).
2. **Maximal tori and Weyl actions**: the canonical diagonal tori `unitaryMaximalTorus`, `specialUnitaryMaximalTorus`, and `compactSymplecticMaximalTorus`, with explicit `MulEquiv` parametrizations by `Fin n → Circle` (for $\mathrm{U}(n)$ and $\mathrm{Sp}(n)$) and determinant-one diagonal tuples (for $\mathrm{SU}(n)$), together with explicit permutation conjugation actions of `Equiv.Perm (Fin n)` in $\mathrm{U}(n)$, $\mathrm{SU}(n)$, and $\mathrm{Sp}(n)$ and coordinatewise sign-inversion conjugation via $j \in \mathbb{H}$ in $\mathrm{Sp}(n)$.
3. **Simultaneous conjugacy into a torus (Borel torus-applicability)**: the group-theoretic predicate `Group.IsSimultaneouslyConjugateToTorus T`, asserting that every commutative subgroup $H \le G$ is conjugate into $T$; transport along group isomorphisms and closure under binary direct products; simultaneous conjugacy into the maximal torus for $\mathrm{U}(n)$, $\mathrm{SU}(n)$, $\mathrm{Sp}(1)$, and $\mathrm{Sp}(n)$ for all $n \in \mathbb{N}$ (proved under standard Lean axioms via right-$\mathbb{H}$-linear spectral induction); and a sharp negative witness refuting simultaneous conjugacy for $\mathrm{SO}(3)$ relative to the block $\mathrm{SO}(2)$ torus via the Klein four-subgroup.

**Main declarations**

- `Matrix.unitarySuccEmb`, `Matrix.unitarySuccEmb_injective`, `Matrix.specialUnitarySuccEmb`, `Matrix.specialUnitarySuccEmb_injective`, `Matrix.compactSymplecticSuccEmb`, `Matrix.compactSymplecticSuccEmb_injective`: inductive block-diagonal inclusions for $\mathrm{U}(n)$, $\mathrm{SU}(n)$, and $\mathrm{Sp}(n)$.
- `Matrix.unitaryDetHom`, `Matrix.unitaryDetToUnitaryOne`, `Matrix.unitaryDetHom_comp_unitarySuccEmb`, `Matrix.ker_unitaryDetHom`, `Matrix.unitaryDetHom_surjective`: determinant homomorphism on $\mathrm{U}(n)$ with exact kernel $\mathrm{SU}(n)$.
- `Matrix.specialUnitaryOneUnique`, `Matrix.unitaryOneMulEquivCircle`, `Matrix.compactSymplecticOneMulEquivSU2`: rank-one structural isomorphisms.
- `Matrix.unitaryMaximalTorus`, `Matrix.unitaryMaximalTorusMulEquiv`, `Matrix.specialUnitaryMaximalTorus`, `Matrix.mem_specialUnitaryMaximalTorus_iff`, `Matrix.compactSymplecticMaximalTorus`, `Matrix.compactSymplecticMaximalTorusMulEquiv`: maximal tori and explicit circle-tuple parametrizations.
- `Matrix.unitaryPermConj_torus`, `Matrix.specialUnitaryPermConj_torus`, `Matrix.compactSymplecticPermConj_torus`, `Matrix.compactSymplecticSignConj_torus`: explicit Weyl group actions on the maximal tori of $\mathrm{U}(n)$, $\mathrm{SU}(n)$, and $\mathrm{Sp}(n)$.
- `Group.IsSimultaneouslyConjugateToTorus`, `Group.isSimultaneouslyConjugateToTorus_iff`, `Group.isSimultaneouslyConjugateToTorus_prod`, `Matrix.isSimultaneouslyConjugateToTorus_unitaryGroup`, `Matrix.isSimultaneouslyConjugateToTorus_specialUnitaryGroup`, `Matrix.isSimultaneouslyConjugateToTorus_compactSymplecticOne`, `Matrix.isSimultaneouslyConjugateToTorus_compactSymplectic`, `Matrix.not_isSimultaneouslyConjugateToTorus_specialOrthogonalThree`: Borel simultaneous-conjugacy theory for classical compact matrix families and a sharp counterexample in $\mathrm{SO}(3)$.

**Literature-linked results**

- *theorem, exact match* — Simultaneous torus-conjugacy predicate, rank-one identifications U(1) ≃* S¹ and Sp(1) ≃* SU(2), and canonical maximal tori in U(n), SU(n), Sp(n), and SO(3). (8 declarations; Bröcker & tom Dieck 1985; Bourbaki 2002)
- *theorem, exact match* — Simultaneous diagonalizability of commuting families into the maximal torus in U(n), SU(n), and Sp(n), contrasted with the Klein-four obstruction in SO(3). (8 declarations; Bröcker & tom Dieck 1985; Bourbaki 2002)

**Sources**: [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; Bourbaki 2002, *Lie Groups and Lie Algebras, Chapters 4–6*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*


### Cocharacter Lattices, Central Tori, and Regular Torus Normalizers in Compact Lie Groups

`PaperLib.GroupTheory.CompactLie.CocharacterRegular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/CompactLie/CocharacterRegular.lean) · 47 public theorems · 10 definitions · 886 lines

Building on `PaperLib.GroupTheory.CompactLie.TorusNormalizers`, this module develops cocharacter lattices, central-torus equivariance, maximal-rank Weyl subquotient finiteness, and regular torus normalizer reductions for compact finite-dimensional real Lie groups under standard Lean axioms:

1. **Cocharacter lattices and central-torus equivariance**: the cocharacter abelian group $\Lambda(T) = \mathrm{Hom}_{\mathrm{cts}}(S^1, T)$ (with $\Lambda(S^1) \cong \mathbb{Z}$), functoriality along continuous homomorphisms, the central torus $T_z(H) = (Z(H_e))_e \le T_H$, and the injective $W_H(T_H)$-equivariant embedding $\Lambda(T_z(H)) \hookrightarrow \Lambda(T_H)$ whose $W_H(T_H)$-action factors through $\lambda \colon W_H(T_H) \to H / H_e$ and vanishes on $W_{H_e}(T_H)$.
2. **Maximal-rank subquotient finiteness and regular torus normalizer reduction**: subquotient realization and finiteness of $W_G(H)$ when a closed subgroup $H$ contains a maximal torus $T_G$ of $G$, existence of regular torus elements on compact connected Lie groups, and the regular normalizer reductions $N_G(T_H) \le N_G(T_G)$ and $N_G(H) \subseteq H N_G(T_G)$.

**Main declarations**

- `LieGroup.CocharLattice`, `LieGroup.CocharLattice.map`, `LieGroup.CocharLattice.map_injective`, `LieGroup.CocharLattice.congr`, `LieGroup.cocharLatticeCircleAddEquivInt`.
- `Subgroup.weylCocharRep`, `Subgroup.centralTorus`, `Subgroup.isTorus_centralTorus`, `Subgroup.centralTorus_le_of_isMaximalTorus`, `Subgroup.componentCocharRep`, `Subgroup.centralTorusCocharIncl`, `Subgroup.centralTorusCocharIncl_injective`, `Subgroup.weylCentralTorusCocharRep`, `Subgroup.centralTorusCocharIncl_weylCocharRep`.
- `Subgroup.isMaximalTorus_identityComponent_of_le`, `Subgroup.exists_surjective_normalizerQuotient_of_isMaximalTorus_le`, `Subgroup.finite_normalizerQuotient_of_isMaximalTorus_le`.
- `Subgroup.IsRegularTorusElement`, `Subgroup.exists_isRegularTorusElement_of_isMaximalTorus`, `Subgroup.normalizer_le_normalizer_of_centralizer_identityComponent_eq`, `Subgroup.centralizer_identityComponent_eq_of_mem_isRegularTorusElement`, `Subgroup.normalizer_le_normalizer_of_mem_isRegularTorusElement`, `Subgroup.exists_mem_mul_mem_normalizer_of_centralizer_identityComponent_eq`, `Subgroup.exists_mem_mul_mem_normalizer_of_isRegularTorusElement_mem`, `Subgroup.exists_mem_mul_mem_normalizer_of_isRegularTorusElement_mem_connected`.

**Literature-linked results**

- *theorem, exact match* — One-parameter subgroup cocharacter lattice Λ(T), Weyl cocharacter representation, central torus, and regular torus elements. (6 declarations; Bröcker & tom Dieck 1985)
- *theorem, close match* — Finiteness of N_G(H)/H for maximal-rank closed subgroups, existence of regular elements in maximal tori, and normalizer reduction N_G(H) ⊆ H · N_G(T_G). (5 declarations; Bröcker & tom Dieck 1985)

**Sources**: [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1--3*


### Montgomery–Zippin Subgroup Neighborhoods and Tube Isotropy Subconjugacy

`PaperLib.GroupTheory.CompactLie.IsotropySubconjugacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/CompactLie/IsotropySubconjugacy.lean) · 14 public theorems · 2 definitions · 1,426 lines

This module develops the Montgomery–Zippin subgroup neighborhood theorem for closed subgroups of compact finite-dimensional real Lie groups and deduces the tube isotropy subconjugacy theorem for continuous actions of compact Lie groups on Hausdorff spaces, together with concrete positive and sharpness witnesses:

1. **Strictly convex perturbation and Haar center-of-mass calculus**: Second-derivative strict convexity bounds for $C^2$ perturbations of the Euclidean squared-norm energy $\frac{1}{2}\|w\|^2$, and a Haar-averaged center-of-mass fixed-point lemma for local actions of compact Hausdorff groups on closed Euclidean balls.
2. **Exponential slice tubular neighborhoods and Montgomery–Zippin subgroup neighborhoods**: Using an $\mathrm{Ad}(G)$-invariant inner product on the Lie algebra $\mathfrak{g}$, its orthogonal complement $\mathfrak{q} = \mathfrak{h}^\perp$ to $\mathrm{Lie}(H)$, the product exponential chart $\mathfrak{q} \times \mathfrak{h} \to G$, and local separation of $\exp(\mathfrak{q})$ from the closed subgroup $H$, we construct a smooth $H$-invariant left-slice projection $\pi : T_\delta \to V$ on an open tube $T_\delta$ around $H$ and prove `LieGroup.exists_isOpen_subconjugate_of_isClosed`, `LieGroup.exists_isOpen_isSubconjugate_of_isClosed`, `TopologicalGroup.IsFiniteDimRealLieGroup.exists_isOpen_subconjugate_of_isClosed`, and `TopologicalGroup.IsFiniteDimRealLieGroup.exists_isOpen_isSubconjugate_of_isClosed`.
3. **Tube isotropy subconjugacy and sharpness witnesses**: Combining Montgomery–Zippin subgroup neighborhoods with upper semicontinuity of stabilizers for proper actions on Hausdorff spaces yields `MulAction.exists_isOpen_invariant_isotropy_subconjugate`, `MulAction.exists_isOpen_invariant_isotropy_isSubconjugate`, and `MulAction.exists_isOpen_invariant_isotropy_subconjugate_of_lieGroup`, instantiated on `Circle` (`MulAction.exists_isOpen_invariant_isotropy_subconjugate_circle`) and complemented by sharp counterexamples showing necessity of the Lie hypothesis (`TopologicalGroup.not_exists_isOpen_subconjugate_bot_cantorGroup`) and necessity of compactness (`TopologicalGroup.not_exists_isOpen_isotropy_subconjugate_cylinderShear`).

**Main declarations**

- `Subgroup.le_toConjAct_smul_iff`, `Subgroup.isSubconjugate_iff_exists_le_toConjAct_smul`: bridge characterizations between `ConjAct.toConjAct g • H`, elementwise conjugation, and `Subgroup.IsSubconjugate`.
- `LieGroup.exists_isOpen_subconjugate_of_isClosed`, `LieGroup.exists_isOpen_isSubconjugate_of_isClosed`: Montgomery–Zippin subgroup neighborhood theorem for closed subgroups of compact smooth finite-dimensional real Lie groups.
- `TopologicalGroup.IsFiniteDimRealLieGroup.exists_isOpen_subconjugate_of_isClosed`, `TopologicalGroup.IsFiniteDimRealLieGroup.exists_isOpen_isSubconjugate_of_isClosed`: intrinsic `TopologicalGroup.IsFiniteDimRealLieGroup` formulation of Montgomery–Zippin.
- `MulAction.exists_isOpen_invariant_isotropy_subconjugate`, `MulAction.exists_isOpen_invariant_isotropy_isSubconjugate`, `MulAction.exists_isOpen_invariant_isotropy_subconjugate_of_lieGroup`, `MulAction.exists_isOpen_invariant_isotropy_subconjugate_circle`: tube isotropy subconjugacy around orbits of continuous compact Lie group actions on Hausdorff spaces and concrete `Circle` instantiation.
- `TopologicalGroup.not_exists_isOpen_subconjugate_bot_cantorGroup`, `TopologicalGroup.cylinderShearMulAction`, `TopologicalGroup.continuousSMul_cylinderShearMulAction`, `TopologicalGroup.not_exists_isOpen_isotropy_subconjugate_cylinderShear`: sharpness counterexamples on `CantorGroup` (non-Lie) and the discrete shear action of `Multiplicative ℤ` on `ℝ × AddCircle (1 : ℝ)` (non-compact).

**Literature-linked results**

- *theorem, close match* — Non-compact ℝ shear action on S¹ × ℝ witnessing failure of tube isotropy subconjugacy without compactness. (1 declaration; Palais 1961; Montgomery & Zippin 1964)
- *theorem, exact match* — Montgomery–Zippin theorem that nearby closed subgroups in a compact Lie group are subconjugate, induced tube isotropy subconjugacy, and failure on profinite Cantor groups and non-compact ℝ-actions. (6 declarations; Montgomery & Zippin 1964; Palais 1961; Bröcker & tom Dieck 1985)

**Sources**: [Montgomery & Zippin 1964](https://openalex.org/W2012588304), *Topological Transformation Groups*; [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Palais 1961](https://doi.org/10.2307/1970335), *On the Existence of Slices for Actions of Non-Compact Lie Groups*


### Polyhedral Normalizers in $\mathrm{SU}(2)$ and Polyhedral Subgroups of $\mathrm{SO}(3)$

`PaperLib.GroupTheory.CompactLie.PolyhedralSO3` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/CompactLie/PolyhedralSO3.lean) · 63 public theorems · 25 definitions · 1,427 lines

Computes the remaining polyhedral normalizers and Weyl quotients in $\mathrm{SU}(2)$ and descends the classification along `TauCeti.SU2.toSO3 : SU(2) →* SO(3)` under standard Lean axioms:

- Normalizers and Weyl quotients of $Q_8$, $\widetilde{A}_4$, $\widetilde{\Sigma}_4$, and $\widetilde{A}_5$ in $\mathrm{SU}(2)$.
- General `TauCeti.SU2.toSO3` correspondence theorems for subgroups containing $-I_2$.
- Closed subgroups of $\mathrm{SO}(3)$: $T_{\mathrm{SO}(3)}$, $\mathrm{O}(2)$, $C_n$, $D_n$, $A_4$, $\Sigma_4$, and perfect $A_5$.

**Main declarations**

- `Matrix.ker_toSO3_le_iff_neg_one_mem`, `Matrix.comap_map_toSO3_eq_self`, `Matrix.natCard_map_toSO3`, `Matrix.normalizer_map_toSO3`, `Matrix.normalizerQuotientMapToSO3Equiv`.
- `Matrix.normalizer_binaryDihedralSubgroup_two`, `Matrix.binaryDihedralTwoNormalizerQuotientEquiv`, `Matrix.normalizer_binaryTetrahedralSU2`, `Matrix.binaryTetrahedralNormalizerQuotientEquiv`, `Matrix.normalizer_binaryOctahedralSU2`, `Matrix.normalizer_binaryIcosahedralSU2`.
- `Matrix.so3TorusHom`, `Matrix.so3TorusEquiv`, `Matrix.so3TorusNormalizer`, `Matrix.so3CyclicSubgroup`, `Matrix.so3DihedralSubgroup`, `Matrix.tetrahedralSO3`, `Matrix.octahedralSO3`, `Matrix.icosahedralSO3`, `Matrix.subsingleton_abelianization_icosahedralSO3`.

**Literature-linked results**

- *theorem, close match* — Double-cover Weyl-quotient descent equivalence and closed SO(3) subgroups S¹, O(2), C_n, D_n, A₄, S₄, and A₅. (8 declarations; Bröcker & tom Dieck 1985; Serre 1977)
- *theorem, close match* — Exact normalizers and Weyl quotients of binary polyhedral subgroups in SU(2) and polyhedral subgroups in SO(3). (8 declarations; Bröcker & tom Dieck 1985; Serre 1977)

**Sources**: [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*


### Normalizers of Irreducible `SU(2)` Representations and `V_4(SU(2))` in `Sp(2)`

`PaperLib.GroupTheory.CompactLie.SU2RepresentationNormalizers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/CompactLie/SU2RepresentationNormalizers.lean) · 32 public theorems · 16 definitions · 1,489 lines

This module establishes (under standard Lean axioms):

1. **Schur normalizer principle** for unitary subgroups acting irreducibly on $\mathbb{C}^\iota$, identifying the centralizer with $Z(\mathrm{U}(\iota)) \cong S^1$ and showing that normalizer elements inducing inner automorphisms on $K$, as well as the identity component of $N_{\mathrm{U}(\iota)}(K)$ whenever $\mathrm{Out}_{\mathrm{cts}}(K)$ is totally disconnected, lie in $K \cdot Z(\mathrm{U}(\iota))$.
2. **Triviality of continuous outer automorphisms** of $\mathrm{SU}(2)$ and $\mathrm{SO}(3)$, yielding exact normalizer decompositions $N_{\mathrm{U}(n)}(\rho(\mathrm{SU}(2))) = \rho(\mathrm{SU}(2)) \cdot Z(\mathrm{U}(n))$ for every continuous irreducible unitary representation $\rho$ of $\mathrm{SU}(2)$.
3. **Self-normalization of the $4$-dimensional principal $\mathrm{SU}(2)$ inside $\mathrm{Sp}(2)$**: constructing the symplectic realization $V_4(\mathrm{SU}(2)) \hookrightarrow \mathrm{Sp}(2) \hookrightarrow \mathrm{U}(4)$ on $\mathrm{Sym}^3(\mathbb{C}^2)$ and proving $N_{\mathrm{Sp}(2)}(V_4(\mathrm{SU}(2))) = V_4(\mathrm{SU}(2))$.

**Public declarations** (extracted from source; the module docstring lists none)

`unitaryGroupRep`, `unitaryGroupRep_def`, `unitaryGroupRep_apply`, `unitaryInclusionRep`, `unitaryInclusionRep_def`, `unitaryInclusionRep_apply`, `isIrreducible_unitaryInclusionRep_range_iff`, `centralizer_subgroup_of_isIrreducible_unitary`, `centralizer_subgroup_of_isIrreducible_unitary_eq_range`, `mem_sup_center_of_mem_normalizer_of_isIrreducible`, `normalizer_unitary_eq_of_isIrreducible_of_subsingleton`, `normalizer_unitary_le_of_isIrreducible`, `exists_eq_conj_of_continuousAut`, `subsingleton_continuousOut`, `exists_eq_conj_of_continuousAut_so3`, `subsingleton_continuousOut_so3`, `normalizer_range_unitary_su2_of_isIrreducible_fintype`, `normalizer_range_unitary_su2_of_isIrreducible`, `sp2ToUnitary4Hom`, `sp2ToUnitary4Hom_apply`, `sp2ToUnitary4Hom_injective`, `continuous_sp2ToUnitary4Hom`, `mem_range_sp2ToUnitary4Hom_center`, `su2PrincipalSp2Hom`, `su2PrincipalSp2Hom_apply_zero_zero`, `su2PrincipalSp2Hom_apply_zero_one`, `su2PrincipalSp2Hom_apply_one_zero`, `su2PrincipalSp2Hom_apply_one_one`, `su2PrincipalSp2`, `su2PrincipalSp2_def`, `mem_su2PrincipalSp2_iff`, `su2PrincipalSp2Hom_injective`, `su2PrincipalSp2Hom_neg_one`, `continuous_su2PrincipalSp2Hom`, `isClosed_su2PrincipalSp2`, `normalizer_su2PrincipalSp2`, `subsingleton_su2PrincipalSp2_normalizerQuotient`

**Literature-linked results**

- *theorem, close match* — Tautological unitary representations, symplectic-to-unitary embedding Sp(2) →* U(4), and the 4-dimensional principal SU(2) subgroup of Sp(2). (5 declarations; Bröcker & tom Dieck 1985)
- *theorem, close match* — Schur's lemma normalizer decomposition, innerness of continuous automorphisms of SU(2) and SO(3), and self-normalization N_{Sp(2)}(V₄(SU(2))) = V₄(SU(2)). (6 declarations; Bröcker & tom Dieck 1985)

**Sources**: [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*


### Torus Normalizers, Subgroup Extensions, and Component Epimorphisms in Compact Lie Groups

`PaperLib.GroupTheory.CompactLie.TorusNormalizers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/CompactLie/TorusNormalizers.lean) · 50 public theorems · 14 definitions · 989 lines

This module develops general normalizer, subgroup-extension, circle-automorphism, Frattini, and component-group reductions for subgroups of topological groups and compact finite-dimensional real Lie groups under standard Lean axioms:

1. **Centralizer conjugation and characteristicity of the identity component**: conjugation equivariance of centralizers, the identity component $H_e$ and component group $\pi_0(H) = H / H_e$ of $H \le G$, invariance under topological group isomorphisms, and the normalizer inclusion $N_G(H) \le N_G(H_e)$.
2. **Subgroup-extension correspondence in $W_G(H_0)$**: the lattice order isomorphism between intermediate subgroups $H_0 \le H \le N_G(H_0)$ and subgroups of $W_G(H_0) = N_G(H_0)/H_0$, finiteness correspondence for $H / (H_0 \cap H)$, and the Weyl-group isomorphism $W_G(H) \cong W_{W_G(H_0)}(I(H_0, H))$ whenever $N_G(H) \le N_G(H_0)$ (in particular when $H_0$ is closed and connected of finite index in $H$, forcing $H_e = H_0$).
3. **Maximal-torus Frattini, rank-one centralizer, and component epimorphism reductions**: classification of continuous circle automorphisms, the Frattini factorization $N_G(H) \subseteq N_G(T_H) H_e$, the rank-one non-central reduction $N_G(H) \subseteq Z_G(T_H) H$, and the Weyl-to-component short exact sequence $1 \to W_{H_e}(T_H) \to W_H(T_H) \to H / H_e \to 1$ for closed compact subgroups of Lie groups.

**Main declarations**

- `Subgroup.centralizer_image_conj`, `Subgroup.centralizer_conj_singleton`, `Subgroup.conjSubgroupContinuousMulEquiv`, `Subgroup.identityComponent`, `Subgroup.componentGroup`, `Subgroup.normalizer_le_normalizer_identityComponent`, `Subgroup.normal_identityComponent_of_le_normalizer`.
- `Subgroup.normalizerExtension`, `Subgroup.normalizerExtensionImage`, `Subgroup.normalizerExtensionOrderIso`, `Subgroup.quotientEquivNormalizerExtensionImage`, `Subgroup.normalizerQuotientEquivNormalizerExtensionImage`, `Subgroup.normalizerQuotientEquivOfClosedConnectedFiniteQuotient`, `Subgroup.normalizerQuotientNormalizerExtensionEquiv`.
- `Circle.invContinuousAut`, `Circle.continuousAut_eq_one_or_forall_inv`, `Subgroup.exists_mem_normalizer_mul_mem_of_forall_exists_map_conj_eq`, `Subgroup.exists_mem_centralizer_mul_mem_of_equiv_circle`, `Subgroup.exists_mem_normalizer_mul_mem_identityComponent_of_isMaximalTorus`, `Subgroup.exists_mem_centralizer_mul_mem_of_isMaximalTorus_circle`, `Subgroup.weylToComponentGroup`, `Subgroup.weylIdentityComponentToWeyl`, `Subgroup.ker_weylToComponentGroup`, `Subgroup.weylToComponentGroup_surjective_of_isMaximalTorus`.

**Literature-linked results**

- *theorem, close match* — Connected identity component H_e, component group H/H_e, Weyl subgroup-extension lattice correspondence, and Weyl-to-component homomorphism. (8 declarations; Bröcker & tom Dieck 1985)
- *theorem, close match* — Maximal-torus Frattini argument N_G(H) ⊆ N_G(T_H) H_e and exactness of 1 → W_{H_e}(T_H) → W_H(T_H) → H/H_e → 1. (5 declarations; Bröcker & tom Dieck 1985)

**Sources**: [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1--3*


### Stabilizer Normalizers and Unitary Block Normalizers

`PaperLib.GroupTheory.CompactLie.UnitaryBlockNormalizers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/CompactLie/UnitaryBlockNormalizers.lean) · 31 public theorems · 25 definitions · 1,490 lines

This module develops the group-theoretic theory of subgroup normalizers and Weyl quotients $N_G(H)/H$ arising from group actions and block decompositions of the complex unitary group $\mathrm{U}(n)$ (under standard Lean axioms):

1. **Stabilizer normalizers from group actions**: for any action of a group $G$ on a type $X$ and any point $x \in X$, membership in $N_G(G_x)$ is equivalent to $G_{g \cdot x} = G_x$, inducing a canonical injection from $N_G(G_x)/G_x$ into the same-stabilizer locus $\{y \in X \mid G_y = G_x\}$ (a bijection when $G$ acts pretransitively on $X$) together with exact self-normalizing criteria, plus transport of Weyl quotients along group isomorphisms.
2. **Center, two-block, line, vector, multi-block, and maximal-torus normalizers in $\mathrm{U}(n)$**: characterization of the center $Z(\mathrm{U}(\iota)) \cong S^1$ for any finite index type $\iota$; self-normalizing behavior of $\mathrm{U}(d) \times \mathrm{U}(m) \le \mathrm{U}(d \oplus m)$ whenever $d \neq m$ and $\mathbb{Z}/2\mathbb{Z}$ Weyl quotient when $d = m > 0$; normalizers of coordinate-line and unit-vector stabilizers in $\mathrm{U}(1 \oplus n)$ (with Weyl quotient $S^1$ for the vector stabilizer); identification of the Weyl quotient of $\prod_{i=1}^k \mathrm{U}(d_i)$ for $d_i > 0$ with the subgroup of block permutations preserving dimensions $d \circ \sigma = d$; and specialization at $d_i = 1$ recovering the symmetric group $S_n$ as the Weyl quotient of the diagonal maximal torus of $\mathrm{U}(n)$.

**Main declarations**

- `MulAction.mem_normalizer_stabilizer_iff`, `MulAction.normalizerQuotientToSameStabilizer`, `MulAction.normalizerQuotientToSameStabilizer_injective`, `MulAction.normalizerQuotientEquivSameStabilizer`, `MulAction.normalizer_stabilizer_eq_self_iff`, `MulAction.subsingleton_normalizerQuotient_stabilizer_of_unique`, `Subgroup.normalizerQuotientMapMulEquiv`.
- `Matrix.unitaryCenterHom`, `Matrix.mem_center_unitaryGroup_iff`, `Matrix.range_unitaryCenterHom`, `Matrix.unitaryBlockDiag`, `Matrix.unitaryBlockDiagMulEquiv`, `Matrix.normalizer_unitaryBlockDiag_of_ne`, `Matrix.normalizer_unitaryBlockDiag_self`, `Matrix.unitaryBlockDiagSelfNormalizerQuotientMulEquiv`, `Matrix.normalizer_unitaryBlockDiag_one_eq_self_iff`, `Matrix.unitaryVecStab`, `Matrix.normalizer_unitaryVecStab`, `Matrix.unitaryVecStabNormalizerQuotientMulEquivCircle`, `Matrix.unitaryMultiBlock`, `Matrix.blockDimPermSubgroup`, `Matrix.unitaryMultiBlockNormalizerQuotientMulEquiv`, `Matrix.unitaryMultiBlockOnesNormalizerQuotientMulEquiv`, `Matrix.diagonalUnitaryTorusNormalizerQuotientMulEquiv`.

**Literature-linked results**

- *theorem, close match* — Stabilizer Weyl-quotient bijection, two-block and multi-block diagonal unitary subgroups, dimension-preserving block permutations, and the symmetric Weyl group of U(n). (9 declarations; Bröcker & tom Dieck 1985)
- *theorem, close match* — Scalar characterization of Z(U(n)), ℤ/2ℤ vs trivial Weyl quotient of U(d) × U(m) ≤ U(d + m), and normalizer of a unit-vector stabilizer. (5 declarations; Bröcker & tom Dieck 1985)

**Sources**: [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; Bourbaki 2002, *Lie Groups and Lie Algebras, Chapters 4–6*


