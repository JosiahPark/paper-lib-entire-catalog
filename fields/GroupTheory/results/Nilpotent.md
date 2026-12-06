# Nilpotent

Area `PaperLib.GroupTheory.Nilpotent` of DeepMind's PaperLib: 34 modules, 1,185 public theorems, 332 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelsFormula` | 9 | Abels' Rational Matrix Index Formula for Generalized Twisted Conjugacy on Free Abelian Groups |
| `BaerGroup` | 89 | Baer Groups of Alternating Bilinear Maps, Central Squares, and Rigidity |
| `CentralSeries` | 25 | Hall's Nilpotency Criterion, Cross-Commutators, Self-Centralizing Normals, and Baer's Theorem |
| `Engel` | 43 | Engel Commutators, Bounded $n$-Engel Groups, and Levi's $2$-Engel Theorem |
| `FiniteSupersolvable` | 19 | Finite Supersolvable Groups, Huppert's Prime-Index Theorem, and Maximal-Subgroup Solvability |
| `FreeNilpotent/Basic` | 38 | Free Nilpotent Groups, Universal Property, and Finite Simple-Commutator Presentations |
| `FreeNilpotent/WordProblem` | 12 | Solvable Word Problem and Computable Structure of Free Nilpotent Groups |
| `Gruenberg` | 14 | Gruenberg's Theorem on Solvable Engel Groups and Periodic Torsion Finiteness |
| `HirschLength` | 35 | Hirsch Length of Polycyclic and Finitely Generated Nilpotent Groups |
| `Hypercenter` | 41 | Cyclic-Quotient Commutator Nakayama, the Hypercenter, and Hypercentral Subgroups |
| `Isoclinism` | 48 | Isoclinism and $n$-Isoclinism of Groups |
| `LocalizationConjecture` | 37 | Terminal Unique Orthogonal Reflections and Farjoun's Nilpotent Group Localization Conjecture |
| `LocallyNilpotent` | 38 | Locally Nilpotent Groups, Periodic Torsion Radicals, Isolators, and Mal'cev Root Uniqueness |
| `LowerCentralQuotient` | 60 | Lower Central Series Congruences, Quotient Factors, and Torsion Criteria |
| `LowerFittingSeries` | 70 | The Nilpotent Residual, the Lower Fitting Series, and Fitting Height |
| `MalcevBasis` | 53 | Mal'cev Bases and Hall's Polynomial Multiplication Theorem |
| `MalcevCompletion` | 20 | Mal'cev Completions of Torsion-Free Locally Nilpotent Groups |
| `MalcevOrder` | 27 | Bi-Order Extensions on Mal'cev Completions |
| `MalcevRat` | 31 | Rational Mal'cev Coordinates and Hall Polynomial Completion |
| `Nilspace/Basic` | 28 | Cubespaces, Subcubespaces, Pre-Nilspaces, Nilspaces, and $k$-Step Axioms |
| `Nilspace/DiscreteCube` | 113 | Discrete Cubes, Cube Morphisms, Faces, Gray Order, and Alternating Cube Products |
| `Nilspace/Parallelepiped` | 10 | Injective Morphism Decomposition and Host–Kra Parallelepiped Structures |
| `Nilspace/Simplicial` | 8 | Simplicial Completion, Cube Concatenation, and Pre-Nilspace Components |
| `PolynomialMap` | 63 | Commutator Spanning and Lazard–Leibman Polynomial Maps into Nilpotent Groups |
| `RelativeIsoclinism` | 33 | Relative $n$-Isoclinism of Groups and Subgroup Pairs |
| `ResidualFiniteness` | 17 | Noetherian Subgroup Lattices, Hirsch's Residual Finiteness Theorem, and Mal'cev Hopficity |
| `ResiduallyNilpotent` | 36 | Residually Nilpotent Groups, Residual Kernels, and Gruenberg's Free Product Theorem |
| `ResiduallyP` | 20 | Residually `p`-Finite Groups and Gruenberg's Theorem |
| `Supersolvable` | 29 | Supersolvable Groups, Zappa's Derived-Subgroup Theorem, and Hierarchy Separation |
| `SylowTower` | 4 | Largest-Prime Sylow Towers in Finite Supersolvable Groups |
| `TorsionQuotient` | 31 | Periodic Torsion Quotients, Claudon's Lemma, and Virtual Abelianity Descent |
| `TransfiniteCentral` | 20 | Transfinite Lower Central Series and Transfinitely Nilpotent Groups |
| `TwistedConjugacy` | 34 | Generalized Twisted Conjugacy, Reidemeister Numbers, and Exact-Sequence Bounds |
| `UnipotentZariskiDensity` | 30 | Unipotent Zariski Density and Base-Case Lattice Equivalences |

### Abels' Rational Matrix Index Formula for Generalized Twisted Conjugacy on Free Abelian Groups

`PaperLib.GroupTheory.Nilpotent.AbelsFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/AbelsFormula.lean) · 9 public theorems · 4 definitions · 570 lines

For a finite-index subgroup `L ≤ (Fin k → ℤ)` (`[L.FiniteIndex]`) and an additive group homomorphism `ψ : L →+ (Fin k → ℤ)`, there exists a unique rational matrix `M : Matrix (Fin k) (Fin k) ℚ` representing `ψ` over `ℚ`, and the generalized Reidemeister number satisfies Abels' index-determinant formula `(AddGroup.reidemeisterNumber ψ).toENNReal = (L.index : ℝ≥0∞) * Group.ennrealAbsInf (Matrix.det (1 - M.map (algebraMap ℚ ℝ)))`, together with a four-way equivalence characterizing `det (1 - M) = 0` via nontrivial fixed points in `L` and infinitude of the fixed-point locus, transported to any finite-rank free abelian group `[AddCommGroup A] [Module.Free ℤ A] [Module.Finite ℤ A]`. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `Group.existsUnique_matrix_of_finIntHom`: existence and uniqueness of the rational matrix `M` representing `ψ : L →+ (Fin k → ℤ)`.
- `Group.tfae_det_one_sub_eq_zero_finIntHom`, `Group.det_one_sub_eq_zero_iff_exists_fixedPoint`, `Group.det_one_sub_eq_zero_iff_infinite_eqLocus`: singularity equivalences for `det (1 - M) = 0`.
- `Group.reidemeisterNumber_finIntHom_eq`, `Group.reidemeisterNumber_finIntHom_eq_top_iff`: Abels' determinant formula and infinitude criterion on `Fin k → ℤ`.
- `Group.reidemeisterNumber_addSubgroupHom_eq`, `Group.exists_addEquiv_fin_int_and_matrix_of_addSubgroupHom`: coordinate-free Abels formula on finite-rank free abelian groups.
- `Group.reidemeisterNumber_fin2_diagonal_witness`: concrete rank-`2` non-integer rational matrix evaluation verifying Abels' formula.

**Sources**: [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Gonçalves & Wong 2009](https://doi.org/10.1515/crelle.2009.058), *Twisted conjugacy classes in nilpotent groups*; [Fel'shtyn & Lee 2014](https://doi.org/10.1016/j.topol.2014.12.003), *The Nielsen and Reidemeister numbers of maps on infra-solvmanifolds of type (R)*


### Baer Groups of Alternating Bilinear Maps, Central Squares, and Rigidity

`PaperLib.GroupTheory.Nilpotent.BaerGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/BaerGroup.lean) · 89 public theorems · 18 definitions · 1,387 lines

For a commutative ring $R$ in which $2$ is invertible, $R$-modules $V$ and $W$, and an alternating $R$-bilinear map $b : V \times V \to W$ ($b(u, u) = 0$ for all $u \in V$), the **Baer group** $G(b) = \mathrm{BaerGroup}(b)$ is the set $V \times W$ equipped with the multiplication $$ (u_1, w_1) \cdot (u_2, w_2) = (u_1 + u_2,\; w_1 + w_2 + \tfrac{1}{2} b(u_1, u_2)). $$ This module establishes the group structure, power and commutator laws, identification of the center and commutator subgroup with the $z$-axis $\{(0, w) \mid w \in W\}$, two-step nilpotency and exact nilpotency class $2$, $p$-group and prime-exponent properties over $\mathbb{Z}/p\mathbb{Z}$, identification of central products and central squares with orthogonal sums $b_1 \oplus b_2$, isomorphism descent via intertwining linear equivalences over $\mathbb{Z}/p\mathbb{Z}$, and the explicit equivalence with `TauCeti.HeisenbergGroup` under standard Lean axioms.

**Main declarations**

- `LinearMap.orthogonalSum`, `LinearMap.orthogonalSum_alt`, `LinearMap.separatingLeft_orthogonalSum_iff`, `LinearMap.span_range_orthogonalSum_eq_sup`: orthogonal direct sum of two $W$-valued bilinear maps on $V_1 \times V_2$.
- `Group.BaerGroup`, `Group.BaerGroup.equivProd`, `Group.BaerGroup.instGroup`, `Group.BaerGroup.pow_eq`, `Group.BaerGroup.zpow_eq`, `Group.BaerGroup.commutatorElement_eq`, `Group.BaerGroup.inv_mul_inv_mul_mul_eq`: carrier, group law, integral power laws, and commutator formulas for $\mathrm{BaerGroup}(b)$.
- `Group.BaerGroup.fstHom`, `Group.BaerGroup.zAxis`, `Group.BaerGroup.zAxisInclusion`, `Group.BaerGroup.zAxisMulEquiv`, `Group.BaerGroup.quotientZAxisMulEquiv`, `Group.BaerGroup.center_eq_zAxis`, `Group.BaerGroup.commutator_eq_zAxis`, `Group.BaerGroup.commutator_le_center`, `Group.BaerGroup.isNilpotent`, `Group.BaerGroup.nilpotencyClass_le_two`, `Group.BaerGroup.nilpotencyClass_eq_two`: central and commutator structure and two-step nilpotency.
- `Group.BaerGroup.invertibleTwoOfOdd`, `Group.BaerGroup.invertibleTwoOfPrimeNeTwo`, `Group.BaerGroup.pow_p_eq_one`, `Group.BaerGroup.isPGroup`, `Group.BaerGroup.exponent_dvd`, `Group.BaerGroup.exponent_eq`: $p$-group and exponent-$p$ theorems over $\mathbb{Z}/p\mathbb{Z}$.
- `Group.BaerGroup.centralProdZAxisDiag`, `Group.BaerGroup.centralProdZAxisMulEquiv`, `Group.BaerGroup.centralSquareZAxisMulEquiv`, `Group.BaerGroup.centralSquareMulEquiv`: central product and central square equivalences with orthogonal sums.
- `Group.BaerGroup.mulEquivOfLinearEquiv`, `Group.BaerGroup.exists_linearEquiv_intertwining`, `Group.BaerGroup.exists_linearEquiv_intertwining_of_span_eq_top`: isomorphism induction and descent to intertwining $(\mathbb{Z}/p\mathbb{Z})$-linear equivalences.
- `Group.BaerGroup.heisenbergBilin`, `Group.BaerGroup.heisenbergMulEquiv`, `Group.BaerGroup.exists_nontrivial_baerGroup_zmod_three`, `Group.BaerGroup.not_nilpotencyClass_eq_two_zero_witness`, `Group.BaerGroup.separatingLeft_not_commutator_eq_zAxis_witness`: Heisenberg comparison and positive/negative sharpness witnesses.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1--3*; [Baer 1938](https://doi.org/10.1090/s0002-9947-1938-1501973-3), *Groups with preassigned central and central quotient group*; [Mekler 1981](https://doi.org/10.2307/2273227), *Stability of nilpotent groups of class 2 and prime exponent*


### Hall's Nilpotency Criterion, Cross-Commutators, Self-Centralizing Normals, and Baer's Theorem

`PaperLib.GroupTheory.Nilpotent.CentralSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/CentralSeries.lean) · 25 public theorems · 4 definitions · 753 lines

Building on `TauCeti` (`Subgroup.normal_upperCentralSeriesStep`, `TauCeti.lt_upperCentralSeriesStep`, `TauCeti.commutator_normalClosure_singleton_le`, `TauCeti.commutator_closure_closure_le`, `Subgroup.pLowerCentralSeries`, `IsPGroup.exists_pLowerCentralSeries_eq_bot`) and `PaperLib` (`PaperLib.GroupTheory.Commutator.ThreeSubgroups`, `PaperLib.GroupTheory.Subgroup.ChiefSeries`, `PaperLib.GroupTheory.QuotientGroup.CentralQuotient`), this module establishes quantitative and qualitative central-series structure theorems for general groups:

1. **Philip Hall's nilpotency criterion (1958)**: derived-series vanishing when $\mathrm{cl}(G) \le 2^d - 1$, quantitative bound $\mathrm{cl}(G) \le \binom{c + 1}{2}(k - 1) + c$ from $\gamma_c(N) = \{1\}$ and $\gamma_k(G / [N, N]) = \{1\}$, and nilpotency of $G$ from nilpotency of $N \trianglelefteq G$ and $G / [N, N]$.
2. **Upper-central intersections, subnormality, and self-centralizing normals**: $H \cap Z(G) = \{1\} \implies H \cap Z_k(G) = \{1\}$, subnormality via $L \vee Z_i(G)$, and self-centralization $C_G(A) = A$ (plus Zorn existence) of maximal commutative normal subgroups.
3. **Baer's finiteness theorem (1945) and $H_3(\mathbb{Z})$ witnesses**: finiteness of $[K, G]$ from finite $K / (K \cap Z(G))$ and $G / C_G(K)$, finiteness of $\gamma_k(G)$ from finite $G / Z_k(G)$, and class-$2$ degree-$1$/$2$ separation on `TauCeti.HeisenbergGroup ℤ`.

**Main declarations**

- `Subgroup.derivedSeries_eq_bot_of_nilpotencyClass_le`, `Subgroup.lowerCentralSeries_eq_bot_of_normal_of_quotient_commutator`, `Group.nilpotencyClass_le_of_lowerCentralSeries_normal_of_quotient_commutator`, `Group.isNilpotent_of_normal_of_quotient_commutator`
- `Subgroup.inf_upperCentralSeries_eq_bot_of_inf_center_eq_bot`, `Subgroup.inf_center_eq_bot_iff`, `Subgroup.isSubnormal_of_isNilpotent`, `Subgroup.centralizer_eq_self_of_maximal_normal_isMulCommutative`, `Group.IsNilpotent.exists_normal_isMulCommutative_centralizer_eq_self`
- `Subgroup.finite_commutator_top_of_finite_quotient_center_centralizer`, `Subgroup.finite_lowerCentralSeries_of_finite_quotient_upperCentralSeries`, `Subgroup.finite_lowerCentralSeries_of_index_upperCentralSeries_ne_zero`, `TauCeti.HeisenbergGroup.zAxisMulEquivInt`, `TauCeti.HeisenbergGroup.quotientCenterIntMulEquiv`, `TauCeti.HeisenbergGroup.nilpotencyClass_int`

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [Hall 1958](https://doi.org/10.1215/ijm/1255448649), *Some sufficient conditions for a group to be nilpotent*; [Baer 1945](https://doi.org/10.1090/s0002-9947-1945-0015106-x), *Representations of groups as quotient groups. I*; [Stallings 1965](https://doi.org/10.1016/0021-8693(65)90017-7), *Homology and central series of groups*


### Engel Commutators, Bounded $n$-Engel Groups, and Levi's $2$-Engel Theorem

`PaperLib.GroupTheory.Nilpotent.Engel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/Engel.lean) · 43 public theorems · 3 definitions · 762 lines

For elements $x, y$ of a group $G$ and $n \in \mathbb{N}$, the left-normed Engel commutator $[x, {}_n y] \in G$ is defined recursively by $[x, {}_0 y] = x$ and $[x, {}_{n+1} y] = [[x, {}_n y], y]$. A group $G$ is an $n$-Engel group (`Group.IsBoundedEngel n G`) if $[x, {}_n y] = 1$ for all $x, y \in G$, and an Engel group (`Group.IsEngel G`) if for every $x, y \in G$ there exists $k \in \mathbb{N}$ with $[x, {}_k y] = 1$.

**Main declarations**

- `engelCommutator`, `Group.IsBoundedEngel`, `Group.IsEngel`, `map_engelCommutator`, `Group.IsBoundedEngel.of_injective`, `Group.IsBoundedEngel.of_surjective`, `MulEquiv.isBoundedEngel_iff`, `Group.isBoundedEngel_prod_iff`, `Group.IsEngel.of_injective`, `Group.IsEngel.of_surjective`, `MulEquiv.isEngel_iff`, `Group.isEngel_prod_iff`.
- `engelCommutator_mem_upperCentralSeries`, `engelCommutator_mem_lowerCentralSeries`, `Group.isBoundedEngel_of_upperCentralSeries_eq_top`, `Group.isBoundedEngel_of_nilpotencyClass_le`, `Group.instIsEngelOfIsNilpotent`, `Group.isBoundedEngel_zero_iff`, `Group.isBoundedEngel_one_iff`.
- `Group.IsBoundedEngel.commute_commutatorElement_right`, `Group.IsBoundedEngel.commute_commutatorElement_left`, `Group.IsBoundedEngel.isMulCommutative_normalClosure_singleton`, `Group.IsBoundedEngel.commutatorElement_commutatorElement_rotate`, `Group.IsBoundedEngel.commutatorElement_commutatorElement_rotate_right`, `Group.IsBoundedEngel.commutatorElement_commutatorElement_pow_three`, `Group.IsBoundedEngel.commutatorElement_commutatorElement_mem_center`, `Group.IsBoundedEngel.lowerCentralSeries_three_eq_bot`, `Group.IsBoundedEngel.isNilpotent_of_two`, `Group.IsBoundedEngel.nilpotencyClass_le_three`, `Group.IsBoundedEngel.lowerCentralSeries_two_eq_bot_of_pow_three_injective`, `Group.IsBoundedEngel.nilpotencyClass_le_two_of_pow_three_injective`, `Group.IsBoundedEngel.nilpotencyClass_le_two_of_isMulTorsionFree`.
- `TauCeti.HeisenbergGroup.instIsBoundedEngelTwo`, `TauCeti.HeisenbergGroup.not_isBoundedEngel_one`, `TauCeti.HeisenbergGroup.instIsMulTorsionFreeInt`, `Equiv.Perm.not_isEngel_fin_three`, `DihedralGroup.instIsBoundedEngelThreeEight`, `DihedralGroup.not_isBoundedEngel_two_eight`.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1--3*; [Zorn 1937](https://doi.org/10.1090/s0002-9904-1937-06565-7), *On a theorem of Engel*; [Gruenberg 1953](https://doi.org/10.1017/s0305004100028528), *Two theorems on Engel groups*


### Finite Supersolvable Groups, Huppert's Prime-Index Theorem, and Maximal-Subgroup Solvability

`PaperLib.GroupTheory.Nilpotent.FiniteSupersolvable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/FiniteSupersolvable.lean) · 19 public theorems · 0 definitions · 821 lines

This module develops the subgroup and maximal-subgroup structure of finite supersolvable groups, normal-maximal and index-two cyclic supersolvability criteria at arbitrary group generality, supersolvability of finite $Z$-groups, Wielandt's maximal-subgroup characterization of finite nilpotent groups, and the (under standard Lean axioms) maximal-subgroup solvability and supersolvability theorems of Miller–Moreno, Schmidt, and Iwasawa (proved via Frobenius's trivial-intersection kernel theorem, the Frattini argument, and Burnside's normal $p$-complement transfer theorem), together with `[Nontrivial]` separation and sharpness witnesses on `QuaternionGroup 2`, `alternatingGroup (Fin 4)`, and `alternatingGroup (Fin 5)`.

**Main declarations**

- `PaperLib.Subgroup.IsMinimalNormal.isCyclic_of_isSupersolvable`, `Group.IsSupersolvable.exists_normal_le_prime_card`, `PaperLib.Subgroup.IsMinimalNormal.prime_card_of_isSupersolvable`, `PaperLib.NormalSubgroup.prime_card_quotient_of_isChiefStep_of_isSupersolvable`: cyclicity and prime cardinality of minimal normal subgroups and chief factors of supersolvable groups.
- `IsCoatom.prime_index_of_isSupersolvable`, `Group.IsSupersolvable.of_isCoatom_of_normal_of_isCyclic`, `Group.IsSupersolvable.of_isCyclic_of_index_eq_two`, `IsZGroup.instIsSupersolvable`: Huppert's prime-index property for maximal subgroups, cyclic normal-coatom and index-two criteria without finiteness, and supersolvability of finite $Z$-groups.
- `Group.isNilpotent_iff_forall_isCoatom_normal`: characterization of finite nilpotent groups via normality of all maximal subgroups.
- `Group.isSolvable_of_forall_isCoatom_isMulCommutative`, `Group.isSupersolvable_of_forall_isCoatom_isCyclic`, `Group.isSolvable_of_forall_isCoatom_normal_or_isMulCommutative`: solvability from commutative maximal subgroups, supersolvability from cyclic maximal subgroups, and solvability from normal-or-commutative maximal subgroups.
- `QuaternionGroup.instIsSupersolvable`, `QuaternionGroup.isCyclic_of_isCoatom_two`, `QuaternionGroup.forall_isCoatom_isCyclic_and_not_isCyclic_two`, `alternatingGroup.normal_or_isCyclic_of_ne_top_fin_four`, `alternatingGroup.normal_or_isMulCommutative_of_isCoatom_fin_four`, `alternatingGroup.exists_isCoatom_not_prime_index_fin_four`, `alternatingGroup.isCoatom_normal_or_isCyclic_and_not_isSupersolvable_fin_four`, `alternatingGroup.exists_isCoatom_not_normal_and_not_isMulCommutative_fin_five`, `alternatingGroup.not_forall_isCoatom_and_not_isSolvable_fin_five`: `[Nontrivial]` witnesses on $Q_8$, $A_4$, and $A_5$.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; Gorenstein 2007, *Finite Groups*; [Huppert 1954](https://doi.org/10.1007/bf01187387), *Normalteiler und maximale Untergruppen endlicher Gruppen*; [Venzke 1979](https://doi.org/10.1016/0021-8693(79)90240-0), *A contribution to the theory of finite supersolvable groups*; [Wielandt 1964](https://doi.org/10.1016/c2013-0-11702-3), *Finite Permutation Groups*


### Free Nilpotent Groups, Universal Property, and Finite Simple-Commutator Presentations

`PaperLib.GroupTheory.Nilpotent.FreeNilpotent.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/FreeNilpotent/Basic.lean) · 38 public theorems · 11 definitions · 783 lines

Free nilpotent groups `PaperLib.Group.FreeNilpotent X c := FreeGroup X ⧸ γ_c(FreeGroup X)` of nilpotency class at most `c` over an arbitrary generator type `X`, their universal property among groups of nilpotency class at most `c`, nilpotency, finite generation, Hirsch residual finiteness, Mal'cev Hopficity, Noetherian subgroup lattices (`WellFoundedGT`), finite simple-commutator presentations via `PaperLib.FreeGroup.simpleNilpotentRelators`, exact nilpotency class computation in rank at least `2`, and the rank-two class-two surjection onto `TauCeti.HeisenbergGroup ℤ` versus abelian `PaperLib.Group.FreeNilpotent (Fin 1) 2`.

**Main definitions**

- `PaperLib.FreeGroup.simpleNilpotentRelators`: the `(c + 1)`-fold simple left-normed commutator relators on generators of `FreeGroup X`.
- `PaperLib.Group.FreeNilpotent`, `PaperLib.Group.FreeNilpotent.mk`, `PaperLib.Group.FreeNilpotent.of`, `PaperLib.Group.FreeNilpotent.lift`, `PaperLib.Group.FreeNilpotent.liftEquiv`: free nilpotent groups and their universal property.
- `PaperLib.Group.FreeNilpotent.equivPresentedGroup`: canonical isomorphism with `PresentedGroup (PaperLib.FreeGroup.simpleNilpotentRelators X c)`.
- `PaperLib.Group.FreeNilpotent.mulEquivFreeGroupOfSubsingleton`, `PaperLib.Group.FreeNilpotent.mulEquivIntOfUnique`, `PaperLib.Group.FreeNilpotent.heisenbergHom`: rank-one identifications and surjection onto `TauCeti.HeisenbergGroup ℤ`.

**Main results**

- `PaperLib.Group.lowerCentralSeries_eq_bot_of_closure_range_eq_top`, `PaperLib.FreeGroup.finite_simpleNilpotentRelators`, `PaperLib.FreeGroup.normalClosure_simpleNilpotentRelators`, `PaperLib.Group.verbalSubgroup_singleton_nilpotentWord_freeGroup`: finite simple-commutator generation of `γ_c(FreeGroup X)` and identification with the verbal subgroup of `FreeGroup.nilpotentWord c`.
- `PaperLib.Group.FreeNilpotent.lowerCentralSeries_top_eq_bot`, `PaperLib.Group.FreeNilpotent.instIsNilpotent`, `PaperLib.Group.FreeNilpotent.nilpotencyClass_le`, `PaperLib.Group.FreeNilpotent.instFG`, `PaperLib.Group.FreeNilpotent.instResiduallyFinite`, `PaperLib.Group.FreeNilpotent.instWellFoundedGT`, `PaperLib.Group.FreeNilpotent.instIsHopfian`, `PaperLib.Group.FreeNilpotent.satisfiesIdentity_nilpotentWord`: structural and finiteness properties of free nilpotent groups.
- `PaperLib.Group.FreeNilpotent.nilpotencyClass_eq`, `PaperLib.Group.FreeNilpotent.heisenbergHom_surjective`, `PaperLib.Group.FreeNilpotent.infinite_fin_two_two`, `PaperLib.Group.FreeNilpotent.not_isMulCommutative_fin_two_two`, `PaperLib.Group.FreeNilpotent.nilpotencyClass_fin_two_two`, `PaperLib.Group.FreeNilpotent.isMulCommutative_fin_one`, `PaperLib.Group.FreeNilpotent.nilpotencyClass_fin_one_two`: exact nilpotency class computation in rank at least `2` and rank-two versus rank-one contrasts.

**Literature-linked results**

- *theorem, close match* — Finite simple-commutator generation of gamma_c(FreeGroup X) and exact nilpotency class c of FreeNilpotent X c in rank >= 2. (5 declarations; Hirsch 1946)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [Hirsch 1946](https://doi.org/10.1112/plms/s2-49.3.184), *On Infinite Soluble Groups (III)*


### Solvable Word Problem and Computable Structure of Free Nilpotent Groups

`PaperLib.GroupTheory.Nilpotent.FreeNilpotent.WordProblem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/FreeNilpotent/WordProblem.lean) · 12 public theorems · 7 definitions · 617 lines

This module establishes **McKinsey's Theorem** for finitely presented residually finite groups and applies it to free nilpotent groups of finite rank:

1. **McKinsey's Theorem** (`PaperLib.PresentedGroup.hasSolvableWordProblem_of_finite_of_residuallyFinite`): every finitely presented residually finite group `PresentedGroup rels` over `[Primcodable α] [Finite α]` with `rels.Finite` has solvable word problem. By Post's theorem, the word problem is c.e. by finite-relator generation (`PresentedGroup.rePred_mk_eq_one_of_finite`), while its complement is c.e. by enumerating permutation-table homomorphisms `PresentedGroup rels →* Equiv.Perm (Fin m)` encoded in `ℕ × List (List ℕ)`.
2. **Free nilpotent word problem and Mal'cev computable group structure**: combining McKinsey's theorem with the finite presentation `PaperLib.FreeGroup.simpleNilpotentRelators` and Hirsch's residual finiteness theorem yields solvability of the word problem for `PresentedGroup (PaperLib.FreeGroup.simpleNilpotentRelators (Fin k) c)`, computability of membership in `(⊤ : Subgroup (FreeGroup (Fin k))).lowerCentralSeries c`, and a `Primcodable` and `IsComputableGroup` structure on `PaperLib.Group.FreeNilpotent (Fin k) c` with computable projection `PaperLib.Group.FreeNilpotent.mk (Fin k) c`.
3. **Obstruction for unsolvable c.e. presentations**: no presentation with unsolvable word problem admits an effective encoding making its quotient projection computable, realized by a $\Sigma^0_1$ one-one complete c.e. presentation on `FreeGroup ℕ`.

**Main definitions**

- `PaperLib.Group.FreeNilpotent.instPrimcodable`, `PaperLib.Group.FreeNilpotent.instIsComputableGroup`: Mal'cev effective `Primcodable` and `IsComputableGroup` instances on `PaperLib.Group.FreeNilpotent (Fin k) c`.

**Main results**

- `PaperLib.PresentedGroup.hasSolvableWordProblem_of_finite_of_residuallyFinite`: McKinsey's theorem for finitely presented residually finite groups.
- `PaperLib.PresentedGroup.exists_isComputableGroup_mulEquiv_of_finite_of_residuallyFinite`: computable group realization of every finitely presented residually finite group via `PresentedGroup.tfae_hasSolvableWordProblem`.
- `PaperLib.PresentedGroup.hasSolvableWordProblem_simpleNilpotentRelators_of_finite`, `PaperLib.PresentedGroup.hasSolvableWordProblem_simpleNilpotentRelators`: solvable word problem for the finite simple-commutator presentation of `PaperLib.Group.FreeNilpotent`.
- `PaperLib.Group.FreeNilpotent.computablePred_mem_lowerCentralSeries_of_finite`, `PaperLib.Group.FreeNilpotent.computablePred_mem_lowerCentralSeries`: decidability of membership in `(⊤ : Subgroup (FreeGroup (Fin k))).lowerCentralSeries c`.
- `PaperLib.Group.FreeNilpotent.computable_mk`, `PaperLib.Group.FreeNilpotent.computable_of`, `PaperLib.Group.FreeNilpotent.computable_lift`, `PaperLib.Group.FreeNilpotent.computablePred_mk_eq_mk`: computable projection, generators, universal lift, and decidable word equivalence on `PaperLib.Group.FreeNilpotent (Fin k) c`.
- `PaperLib.PresentedGroup.not_exists_computable_mk_of_not_hasSolvableWordProblem`, `PaperLib.PresentedGroup.exists_rePred_not_exists_computable_mk`: non-existence of computable quotient projections for presentations with unsolvable word problem.

**Literature-linked results**

- *theorem, close match* — McKinsey's theorem that every finitely presented residually finite group has solvable word problem, yielding computable group structure and decidable lower-central membership for finitely generated free nilpotent groups. (5 declarations; McKinsey 1943)
- *theorem, close match* — Unsolvable c.e.-presented word problems and non-existence of computable quotient projections. (2 declarations; Boone 1959)

**Sources**: [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [McKinsey 1943](https://doi.org/10.2307/2268172), *The decision problem for some classes of sentences without quantifiers*; [Boone 1959](https://doi.org/10.2307/1970103), *The Word Problem*


### Gruenberg's Theorem on Solvable Engel Groups and Periodic Torsion Finiteness

`PaperLib.GroupTheory.Nilpotent.Gruenberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/Gruenberg.lean) · 14 public theorems · 8 definitions · 649 lines

This module completes the Engel/locally-nilpotent bridge, proves Gruenberg's theorem (1953) on solvable Engel groups together with the infinite dihedral separation witness, and establishes finiteness of the periodic torsion subgroup and quotient invariance of Hirsch length for finitely generated nilpotent groups:

1. **Local-nilpotency / Engel bridge**: Pullback of `Group.IsLocallyNilpotent` along injective monoid homomorphisms (`Group.IsLocallyNilpotent.of_injective`) and the implication from local nilpotency to the Engel condition (`Group.instIsEngelOfIsLocallyNilpotent`).
2. **Gruenberg's theorem on solvable Engel groups (1953)**: Every finitely generated solvable Engel group is nilpotent (`Group.isNilpotent_of_fg_of_isSolvable_of_isEngel`) and hence polycyclic (`Group.isPolycyclic_of_fg_of_isSolvable_of_isEngel`), characterizing nilpotency among finitely generated groups as solvability plus the Engel condition (`Group.isNilpotent_iff_isSolvable_and_isEngel_of_fg`). Consequently, every solvable Engel group is locally nilpotent (`Group.isLocallyNilpotent_of_isSolvable_of_isEngel`, `Group.isLocallyNilpotent_iff_isSolvable_and_isEngel_of_isSolvable`). By contrast, `DihedralGroup 0` has derived length at most `2` (`DihedralGroup.derivedSeries_two_zero`) yet satisfies $[r_i, {}_k s_j] = r_{2^k i}$ (`DihedralGroup.engelCommutator_r_sr_zero`), so it is neither Engel (`DihedralGroup.not_isEngel_zero`) nor locally nilpotent (`DihedralGroup.not_isLocallyNilpotent_zero`).
3. **Finiteness of periodic torsion and Hirsch length quotient invariance**: For any finitely generated nilpotent group `G`, `Group.periodicTorsion G` is finite (`Group.instFinitePeriodicTorsionOfFGOfIsNilpotent`) with Hirsch length `0` (`Group.hirschLength_periodicTorsion_eq_zero`), `G ⧸ Group.periodicTorsion G` preserves the Hirsch length of `G` (`Group.hirschLength_quotient_periodicTorsion`), and for any locally nilpotent group `G` and `n > 0`, `x ↦ x ^ n` is injective on `G ⧸ Group.periodicTorsion G` (`Group.pow_injective_quotient_periodicTorsion`).

**Main declarations**

- `Group.IsLocallyNilpotent.of_injective`, `Group.instIsEngelOfIsLocallyNilpotent`.
- `Group.isNilpotent_of_fg_of_isSolvable_of_isEngel`, `Group.isPolycyclic_of_fg_of_isSolvable_of_isEngel`, `Group.isNilpotent_iff_isSolvable_and_isEngel_of_fg`, `Group.isLocallyNilpotent_of_isSolvable_of_isEngel`, `Group.isLocallyNilpotent_iff_isSolvable_and_isEngel_of_isSolvable`.
- `DihedralGroup.derivedSeries_two_zero`, `DihedralGroup.engelCommutator_r_sr_zero`, `DihedralGroup.not_isEngel_zero`, `DihedralGroup.not_isLocallyNilpotent_zero`, `DihedralGroup.fg_isSolvable_and_not_isEngel_and_not_isLocallyNilpotent_zero`.
- `Group.instFinitePeriodicTorsionOfFGOfIsNilpotent`, `Group.hirschLength_periodicTorsion_eq_zero`, `Group.hirschLength_quotient_periodicTorsion`, `Group.pow_injective_quotient_periodicTorsion`.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [Gruenberg 1953](https://doi.org/10.1017/s0305004100028528), *Two theorems on Engel groups*; [Hirsch 1938](https://doi.org/10.1112/plms/s2-44.1.53), *On Infinite Soluble Groups-I*


### Hirsch Length of Polycyclic and Finitely Generated Nilpotent Groups

`PaperLib.GroupTheory.Nilpotent.HirschLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/HirschLength.lean) · 35 public theorems · 7 definitions · 835 lines

Flags: 1 formalization caveat

Kurt Hirsch proved in 1938 that the number of infinite cyclic factors of a polycyclic series of a polycyclic group `G` is an intrinsic invariant `Group.hirschLength G`. Using Schreier's subnormal refinement theorem (`Subgroup.SubnormalSeries.exists_common_refinement`), we establish refinement and series invariance of `Subgroup.SubnormalSeries.hirschLength`, extension and product additivity, finiteness and torsion criteria, subgroup monotonicity, finite-index invariance, and concrete evaluations on `Multiplicative ℤ`, `Fin d → Multiplicative ℤ`, `DihedralGroup 0`, and `TauCeti.HeisenbergGroup ℤ`.

**Main declarations**

- `Subgroup.SubnormalSeries.IsPolycyclic`, `Subgroup.IsPolycyclicSeries.toSubnormalSeries`, `Subgroup.SubnormalSeries.IsPolycyclic.isPolycyclicSeries`, `Group.isPolycyclic_iff_exists_subnormalSeries`: bridge between `SubnormalSeries` and `IsPolycyclicSeries` / `Group.IsPolycyclic`.
- `Subgroup.SubnormalSeries.hirschLength`, `Subgroup.SubnormalSeries.Equivalent.hirschLength_eq`, `Group.hirschLength`: infinite-factor count of a subnormal series and Hirsch length of a group.
- `Subgroup.finite_quotient_chain_of_finite`, `Subgroup.existsUnique_infinite_quotient_chain`, `Subgroup.finite_quotient_chain_of_ne`: cyclic subgroup chain dichotomy.
- `Subgroup.SubnormalSeries.IsPolycyclic.hirschLength_eq_of_isRefinement`, `Subgroup.SubnormalSeries.hirschLength_eq_of_isPolycyclic`, `Subgroup.SubnormalSeries.IsPolycyclic.hirschLength_eq`, `Subgroup.IsPolycyclicSeries.hirschLength_eq`, `MulEquiv.hirschLength_eq`: **Schreier refinement invariance and uniqueness** of Hirsch length.
- `Group.hirschLength_eq_add_quotient`, `Group.hirschLength_prod`, `Group.hirschLength_pi`, `Group.hirschLength_eq_zero_iff_finite`, `Group.finite_iff_isMulTorsion_of_isPolycyclic`, `Group.hirschLength_eq_zero_iff_isMulTorsion`, `Group.hirschLength_subgroup_le`, `Group.hirschLength_eq_of_finiteIndex`: additivity, finiteness, torsion, and subgroup bounds.
- `Group.hirschLength_multiplicative_int`, `Group.hirschLength_pi_fin_multiplicative_int`, `DihedralGroup.hirschLength_zero`, `TauCeti.HeisenbergGroup.instIsPolycyclicInt`, `TauCeti.HeisenbergGroup.hirschLength_int`: concrete evaluations and `[Nontrivial]` witnesses.

**Sources**: [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Hirsch 1938](https://doi.org/10.1112/plms/s2-44.1.53), *On Infinite Soluble Groups-I*; [Hirsch 1946](https://doi.org/10.1112/plms/s2-49.3.184), *On Infinite Soluble Groups (III)*


### Cyclic-Quotient Commutator Nakayama, the Hypercenter, and Hypercentral Subgroups

`PaperLib.GroupTheory.Nilpotent.Hypercenter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/Hypercenter.lean) · 41 public theorems · 2 definitions · 730 lines

This module develops the commutator collapse across cyclic quotients, commutator Nakayama and cyclic-abelianization criteria in nilpotent groups, and the structure of the hypercenter $Z_\infty(G)$ and hypercentral subgroups:

1. **Cyclic-quotient commutator identity, nilpotent commutator Nakayama, and cyclic abelianization**: For any normal subgroup $N \trianglelefteq G$ with cyclic quotient $G / N$, the derived subgroup collapses as $[G, G] = [G, N] = [N, G]$ (`commutator_eq_commutator_top_of_isCyclic_quotient`, `commutator_eq_commutator_top_right_of_isCyclic_quotient`), with subgroup version `Subgroup.commutator_self_eq_commutator_of_isCyclic_quotient`. When $G$ is nilpotent, `Subgroup.le_sup_commutator_top_iff` proves $M \le K \sqcup [G, M] \iff M \le K$ for any normal $K \trianglelefteq G$ and subgroup $M \le G$ (specializing to `Subgroup.le_commutator_top_iff_eq_bot`), complementing Hall's abelianization generation and surjectivity criteria (`Abelianization.closure_eq_top_iff_closure_image_of_eq_top`, `Abelianization.surjective_iff_map_surjective`, and `Subgroup.closure_eq_top_iff_closure_image_mk'_commutator_eq_top`). Combining both yields the equivalence of $N \le [G, G]$, $N = [G, G]$, $[G, G] = N$, and $N = \bot$ when $G / N$ is cyclic (`Subgroup.le_commutator_tfae_of_isCyclic_quotient`) and the nilpotent cyclicity test `Group.IsNilpotent.isCyclic_iff_isCyclic_abelianization`.
2. **The hypercenter and hypercentral subgroups**: `Subgroup.hypercenter G := ⨆ n : ℕ, Subgroup.upperCentralSeries G n` and the predicate `Subgroup.IsHypercentral P := P ≤ Subgroup.hypercenter G`, together with characteristicity, directed membership, isomorphism invariance, center-quotient correspondence, subgroup restriction `(Subgroup.hypercenter G).subgroupOf H ≤ Subgroup.hypercenter H`, finite-group stabilization `Subgroup.hypercenter_eq_upperCentralSeries_card`, nilpotency of finite hypercentral subgroups, and containment `Subgroup.hypercenter G ≤ Subgroup.fittingSubgroup G`.
3. **Nilpotency lifting, center intersection, Baer's $p$-automizer criterion, and witnesses**: Nilpotency lifting from $G / P$ (and from $H P / P$) when $P \le Z_m(G)$ or when $G$ is finite and $P$ is hypercentral, nontrivial center intersection `Subgroup.IsHypercentral.inf_center_ne_bot`, Baer's criterion `Subgroup.isHypercentral_of_isPGroup_quotient_centralizer` that a normal $p$-subgroup $P \trianglelefteq G$ of a finite group with $p$-group automizer $G / C_G(P)$ is hypercentral, and domain-authentic `[Nontrivial]` witnesses on `DihedralGroup 4` and `Equiv.Perm (Fin 3)`.

**Main declarations**

- `commutator_eq_commutator_top_of_isCyclic_quotient`, `commutator_eq_commutator_top_right_of_isCyclic_quotient`, `Subgroup.commutator_self_eq_commutator_of_isCyclic_quotient`
- `Subgroup.eq_bot_of_le_commutator_top`, `Subgroup.le_commutator_top_iff_eq_bot`, `Subgroup.le_sup_commutator_top_iff`, `Subgroup.closure_eq_top_iff_closure_image_mk'_commutator_eq_top`
- `Subgroup.le_commutator_tfae_of_isCyclic_quotient`, `Subgroup.commutator_eq_bot_of_le_commutator_of_isCyclic_quotient`, `Subgroup.isCyclic_of_le_commutator_of_isCyclic_quotient`, `Subgroup.isMulCommutative_of_le_commutator_of_isCyclic_quotient`, `Group.IsNilpotent.isCyclic_iff_isCyclic_quotient_commutator`, `Group.IsNilpotent.isCyclic_iff_isCyclic_abelianization`
- `Subgroup.hypercenter`, `Subgroup.IsHypercentral`, `Subgroup.instCharacteristicHypercenter`, `Subgroup.instNormalHypercenter`, `Subgroup.comap_hypercenter_quotient_center`, `Subgroup.map_hypercenter_quotient_center`, `Subgroup.subgroupOf_hypercenter_le`, `Subgroup.hypercenter_eq_upperCentralSeries_card`, `Subgroup.IsHypercentral.isNilpotent`, `Subgroup.instIsNilpotentHypercenter`, `Subgroup.hypercenter_le_fittingSubgroup`
- `Group.isNilpotent_of_isNilpotent_quotient_of_le_upperCentralSeries`, `Subgroup.isNilpotent_of_isNilpotent_map_quotient_of_le_upperCentralSeries`, `Group.isNilpotent_of_isNilpotent_quotient_of_isHypercentral`, `Subgroup.isNilpotent_of_isNilpotent_map_quotient_of_isHypercentral`
- `Subgroup.IsHypercentral.inf_center_ne_bot`, `Subgroup.isHypercentral_of_isPGroup_quotient_centralizer`, `Subgroup.isHypercentral_of_isPGroup_quotient_centralizer_of_prime`
- `DihedralGroup.hypercenter_four_eq_top`, `DihedralGroup.isHypercentral_top_four`, `Equiv.Perm.hypercenter_fin_three_eq_bot`, `Equiv.Perm.not_isHypercentral_top_fin_three`

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [McLain & Hall 1956](https://doi.org/10.1017/s0305004100030905), *On locally nilpotent groups*; [Hall 1958](https://doi.org/10.1215/ijm/1255448649), *Some sufficient conditions for a group to be nilpotent*


### Isoclinism and $n$-Isoclinism of Groups

`PaperLib.GroupTheory.Nilpotent.Isoclinism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/Isoclinism.lean) · 48 public theorems · 22 definitions · 1,298 lines

This module develops the central-series commutator congruences underlying Philip Hall's isoclinism and Bioch--Hekster's $n$-isoclinism of groups, together with the canonical equivalence relation API and the classical non-isomorphic isoclinic witness pair $Q_8$ and $D_8$.

**Main definitions**

- `QuotientGroup.iteratedCommMap`: the well-defined $n$-fold left-normed commutator map $(G / Z_n(G))^{n + 1} \to \gamma_n(G)$ induced by congruence modulo $Z_n(G)$.
- `Group.Isoclinism` and `Group.IsIsoclinic`: Hall's isoclinism between groups $G$ and $H$.
- `Group.NIsoclinism` and `Group.IsNIsoclinic`: Bioch--Hekster's $n$-isoclinism between $G$ and $H$ for any $n : \mathbb{N}$.
- `Group.isoclinismEquivNIsoclinismOne`: the canonical equivalence between `Group.Isoclinism G H` and `Group.NIsoclinism 1 G H`.

**Main results**

- `Subgroup.mem_upperCentralSeries_iff_leftIteratedComm`: characterization of membership in $Z_n(G)$ via vanishing of $n$-fold left-normed commutators.
- `Subgroup.inf_upperCentralSeries_le_upperCentralSeries`: monotonicity of the upper central series under passage to subgroups.
- `Group.leftIteratedComm_congr_upperCentralSeries` and `Group.iteratedElemCommutator_congr_upperCentralSeries`: invariance of $n$-fold iterated commutators modulo $Z_n(G)$.
- `Subgroup.lowerCentralSeries_eq_closure_leftIteratedComm`, `Subgroup.iteratedCommutator_const_top_eq_closure`, and `Subgroup.iteratedCommutator_const_self_eq_lowerCentralSeries`: closure characterizations of lower central and iterated commutator subgroups.
- `Group.isIsoclinic_iff_isNIsoclinic_one`, `Group.isIsoclinic_of_isMulCommutative`, and `Group.isNIsoclinic_of_nilpotencyClass_le`.
- `Group.isIsoclinic_quaternionTwo_dihedralFour` and `Group.not_nonempty_mulEquiv_quaternionTwo_dihedralFour`: the classical non-isomorphic isoclinic witness `QuaternionGroup 2` and `DihedralGroup 4`.
- All proofs use only standard Lean axioms.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; Gorenstein 2007, *Finite Groups*; [Hall 1940](https://doi.org/10.1515/crll.1940.182.130), *The classification of prime-power groups*; [Bioch 1976](https://doi.org/10.1016/s1385-7258(76)80003-0), *On n-isoclinic Groups*


### Terminal Unique Orthogonal Reflections and Farjoun's Nilpotent Group Localization Conjecture

`PaperLib.GroupTheory.Nilpotent.LocalizationConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/LocalizationConjecture.lean) · 37 public theorems · 20 definitions · 1,133 lines

Flags: states conjecture(s)

This module develops the idempotent localization monad induced by terminal unique orthogonal reflections in any category with a zero object, specializes to $f$-local groups in `GrpCat`, and formulates Farjoun's Nilpotent Group Localization Conjecture, accompanied by unconditional epimorphic localization results for nilpotent groups, a concrete counterexample showing that epimorphic idempotent (and even terminal unique reflection) monads on `GrpCat` need not preserve transfinite nilpotency, and the concrete abelianization reflection on the free group of rank $2$. All theorems and instances are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.CategoryTheory.MorphismProperty.HasTerminalUniqueReflection`: existence of a `(W.urlp.ullp, W.urlp)`-reflection `X ⟶ LX ⟶ 0` for every object `X` in a category with a zero object.
- `PaperLib.CategoryTheory.MorphismProperty.terminalReflectionMonad`: the idempotent localization monad on `C` induced by `[W.HasTerminalUniqueReflection]`.
- `PaperLib.CategoryTheory.MorphismProperty.terminalReflectionMonadObjIso`: canonical comparison isomorphism `W.terminalReflectionMonad.obj X ≅ Y` for any `(W.urlp.ullp, W.urlp)`-reflection `X ⟶ Y`.
- `PaperLib.GrpCat.IsFLocal`: predicate expressing that a group `A : GrpCat.{u}` is `f`-local (its terminal map `A ⟶ 0` has the unique right lifting property against `f`).
- `PaperLib.GrpCat.freeTwoAbelianizationHom`: canonical abelianization homomorphism `FreeGroup (ULift.{u} (Fin 2)) ⟶ ULift.{u} (Multiplicative ℤ) × ULift.{u} (Multiplicative ℤ)`.
- `PaperLib.GrpCat.freeTwoReflectionObjIsoAbelianization`, `PaperLib.GrpCat.freeTwoReflectionObjFreeTwoIso`: canonical comparison isomorphisms identifying the `{freeTwoAbelianizationHom}`-reflection of `G` with `Abelianization G` and of `F_2` with `ℤ × ℤ`.
- `PaperLib.Group.FarjounNilpotentLocalizationConjecture`: canonical open-conjecture predicate asserting that every idempotent monad on `GrpCat.{u}` preserves nilpotent groups.

**Main results**

- `PaperLib.CategoryTheory.Monad.IsIdempotent.of_epi_eta_app`: every monad whose unit components are epimorphisms is idempotent.
- `PaperLib.CategoryTheory.hasUniqueLiftingProperty_toZero_iff_bijective`: bijectivity criterion for unique diagonal lifting against `A ⟶ 0`.
- `PaperLib.CategoryTheory.MorphismProperty.mem_ullp_single_iff`, `PaperLib.CategoryTheory.MorphismProperty.mem_urlp_single_iff`: singleton unique-lifting characterizations.
- `PaperLib.CategoryTheory.MorphismProperty.instIsIdempotentTerminalReflectionMonad`, `PaperLib.CategoryTheory.MorphismProperty.isLocalObj_terminalReflectionMonad_iff`: idempotence of `W.terminalReflectionMonad` and characterization of its local objects.
- `PaperLib.GrpCat.isFLocal_iff_bijective_precomp`, `PaperLib.GrpCat.isFLocal_freeTwoAbelianizationHom_iff`, `PaperLib.GrpCat.instHasTerminalUniqueReflectionFreeTwoAbelianizationHom`: bijectivity and commutativity characterizations of `f`-local groups and realization of the `{freeTwoAbelianizationHom}`-reflection by abelianization.
- `PaperLib.Group.isNilpotent_terminalReflectionMonad_of_conjecture`: conditional specialization of Farjoun's Nilpotent Group Localization Conjecture to `W.terminalReflectionMonad`.
- `PaperLib.Group.isNilpotent_monad_obj_of_epi_eta`, `PaperLib.Group.nilpotencyClass_monad_obj_le_of_epi_eta`, `PaperLib.Group.isNilpotent_monad_obj_of_forall_epi_eta`: unconditional preservation of nilpotency and bound on nilpotency class for epimorphic localizations in `GrpCat.{u}`.
- `PaperLib.Group.isNilpotent_of_finite_of_isTransfinitelyNilpotent`, `PaperLib.Group.exists_terminalReflectionMonad_not_isTransfinitelyNilpotent`, `PaperLib.Group.exists_idempotentMonad_epi_not_isTransfinitelyNilpotent`: finite transfinitely nilpotent groups are nilpotent, and epimorphic idempotent (or terminal unique reflection) monads on `GrpCat.{u}` need not preserve transfinite nilpotency.
- `PaperLib.Group.instIsMulCommutativeFreeTwoReflectionObj`, `PaperLib.Group.instIsNilpotentFreeTwoReflectionObj`, `PaperLib.Group.instIsTransfinitelyNilpotentFreeTwoReflectionObj`, `PaperLib.Group.instNontrivialFreeTwoReflectionObjFreeTwo`: structural and nontriviality properties of the abelianization reflection on `F_2`.

**Literature-linked results**

- *conjecture, exact match* — Open conjecture of Dror Farjoun asserting that every homological or orthogonal localization functor on groups preserves nilpotency. (1 declaration; Farjoun 1996; Casacuberta 2000)

**Sources**: [Farjoun 1996](https://doi.org/10.1007/bfb0094429), *Cellular Spaces, Null Spaces and Homotopy Localization*; Riehl 2017, *Category Theory in Context*; [Casacuberta 2000](https://doi.org/10.1090/conm/262/04167), *On structures preserved by idempotent transformations of groups and homotopy types*; [Bousfield 1977](https://doi.org/10.1090/memo/0186), *Homological localization towers for groups and Π-modules*


### Locally Nilpotent Groups, Periodic Torsion Radicals, Isolators, and Mal'cev Root Uniqueness

`PaperLib.GroupTheory.Nilpotent.LocallyNilpotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/LocallyNilpotent.lean) · 38 public theorems · 9 definitions · 919 lines

A group $G$ is *locally nilpotent* (`Group.IsLocallyNilpotent G`) when every finite subset $S \subseteq G$ generates a nilpotent subgroup $\langle S \rangle \le G$. We develop permanence and restricted-product separation, bounded-power finite-index generation, the periodic torsion radical and its Sylow primary decomposition, subgroup isolators, and Mal'cev root uniqueness.

**Main declarations**

- `Group.IsLocallyNilpotent`, `Group.isLocallyNilpotent_iff_forall_fg`, `Group.isLocallyNilpotent_of_directed_iSup_eq_top`, `Subgroup.finitelySupportedPi`
- `Subgroup.finiteIndex_of_closure_eq_top_of_pow_mem`, `Group.periodicTorsion`, `Group.pPrimaryTorsion`, `Group.periodicTorsion_eq_iSup_pPrimaryTorsion`
- `Subgroup.mem_isolator_iff_exists_pow_mem`, `Subgroup.powSaturated_centralizer_singleton`, `Group.pow_injective_of_isLocallyNilpotent_of_isMulTorsionFree`

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [McLain & Hall 1956](https://doi.org/10.1017/s0305004100030905), *On locally nilpotent groups*


### Lower Central Series Congruences, Quotient Factors, and Torsion Criteria

`PaperLib.GroupTheory.Nilpotent.LowerCentralQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/LowerCentralQuotient.lean) · 60 public theorems · 4 definitions · 1,220 lines

This module develops Mikhailov–Passi / Hall commutator congruences modulo terms of the zero-based lower central series `(⊤ : Subgroup G).lowerCentralSeries n` (where `L 0 = ⊤` and `L (n + 1) = ⁅L n, ⊤⁆`, corresponding to the one-based series $\Gamma_{n+1}(G)$), quotient isomorphisms for lower central factors, Magnus–Karrass–Solitar Theorem 5.4 on simple commutator generators of lower central quotients, a nilpotent finite-factor torsion criterion forcing $[G, G] \le \tau(G)$, and concrete positive and sharpness witnesses on `DihedralGroup 4`, `DihedralGroup 4 × Multiplicative ℤ`, and `TauCeti.HeisenbergGroup ℤ`.

**Main declarations**

- **Commutator congruences modulo lower central terms**: `Commute.commutatorElement_zpow_left`, `Commute.commutatorElement_zpow_right`, `Subgroup.commutatorElement_mem_lowerCentralSeries`, `QuotientGroup.commute_mk_lowerCentralSeries_of_le`, `QuotientGroup.commute_mk_lowerCentralSeries`, `QuotientGroup.mk_mul_comm_lowerCentralSeries`, `QuotientGroup.mk_commutatorElement_mul_right_lowerCentralSeries`, `Subgroup.commutatorElement_mul_right_mul_inv_mem_lowerCentralSeries`, `QuotientGroup.mk_commutatorElement_mul_left_lowerCentralSeries`, `Subgroup.commutatorElement_mul_left_mul_inv_mem_lowerCentralSeries`, `QuotientGroup.mk_commutatorElement_zpow_left_lowerCentralSeries`, `QuotientGroup.mk_commutatorElement_zpow_left_lowerCentralSeries_top`, `Subgroup.commutatorElement_zpow_left_mul_inv_mem_lowerCentralSeries`, `QuotientGroup.mk_commutatorElement_zpow_right_lowerCentralSeries`, `QuotientGroup.mk_commutatorElement_zpow_right_lowerCentralSeries_top`, `Subgroup.commutatorElement_zpow_right_mul_inv_mem_lowerCentralSeries`.
- **Quotient compatibility and isomorphism for lower central factors**: `Subgroup.map_top_lowerCentralSeries_le`, `Subgroup.map_top_lowerCentralSeries_of_surjective`, `Subgroup.map_top_lowerCentralSeries_mk'`, `QuotientGroup.lowerCentralFactorMap`, `QuotientGroup.lowerCentralFactorEquivOfSurjective`, `QuotientGroup.lowerCentralFactorQuotientEquiv`.
- **Magnus–Karrass–Solitar Theorem 5.4**: `Subgroup.leftIteratedComm_const_eq_lowerCentralSeries`, `Group.leftIteratedComm_mem_lowerCentralSeries`, `QuotientGroup.instIsMulCommutativeLowerCentralFactor`, `QuotientGroup.isMulCommutative_lowerCentralSeries_quotient`, `Subgroup.lowerCentralSeries_eq_closure_leftIteratedComm_sup`, `QuotientGroup.closure_mk_leftIteratedComm_eq_top`, `Group.fg_quotient_lowerCentralSeries_of_finite`, `Group.instFGQuotientLowerCentralSeries`.
- **Nilpotent finite-factor torsion criterion**: `Subgroup.finite_lowerCentralSeries_of_finite_quotients`, `Subgroup.finite_lowerCentralSeries_one_of_finite_quotients`, `Subgroup.isMulTorsion_lowerCentralSeries_one_of_finite_quotients`, `Subgroup.isOfFinOrder_of_mem_lowerCentralSeries_one`, `Subgroup.lowerCentralSeries_one_le_periodicTorsion_of_finite_quotients`, `Subgroup.lowerCentralSeries_one_le_periodicTorsion`.
- **Concrete positive and sharpness witnesses**: `DihedralGroup.lowerCentralSeries_one_four_eq_zpowers_r_two`, `DihedralGroup.card_lowerCentralSeries_one_four`, `DihedralGroup.finite_quotient_lowerCentralSeries_four`, `DihedralGroup.nontrivial_quotient_lowerCentralSeries_one_four`, `DihedralGroup.lowerCentralSeries_one_le_periodicTorsion_four`, `DihedralGroup.lowerCentralQuotient_torsion_witness_four`, `Group.dihedralFour_prod_int_lowerCentralQuotient_witness`, `TauCeti.HeisenbergGroup.lowerCentralSeries_one_int_ne_bot`, `TauCeti.HeisenbergGroup.quotientLowerCentralSeriesOneMulEquivInt`, `TauCeti.HeisenbergGroup.instInfiniteQuotientLowerCentralSeriesOneInt`, `TauCeti.HeisenbergGroup.isMulTorsionFree_lowerCentralSeries_one_int`, `TauCeti.HeisenbergGroup.not_lowerCentralSeries_one_le_periodicTorsion_int`, `TauCeti.HeisenbergGroup.lowerCentralQuotient_sharpness_witness_int`.

**Sources**: [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Chen, Fox & Lyndon 1958](https://doi.org/10.2307/1970044), *Free Differential Calculus, IV. The Quotient Groups of the Lower Central Series*; [Stallings 1965](https://doi.org/10.1016/0021-8693(65)90017-7), *Homology and central series of groups*


### The Nilpotent Residual, the Lower Fitting Series, and Fitting Height

`PaperLib.GroupTheory.Nilpotent.LowerFittingSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/LowerFittingSeries.lean) · 70 public theorems · 6 definitions · 927 lines

Flags: 1 formalization caveat

This module develops the nilpotent residual $\gamma_\infty(G)$, the lower Fitting series $\gamma_\infty^{(k)}(G)$, `Group.HasFittingHeightLe`, `Group.fittingHeight`, Shumyatsky's theorem characterizing `Group.HasFittingHeightLe G k` in finite groups by `Subgroup.lowerFittingSeries G k = ⊥`, and concrete `[Nontrivial]` separation witnesses on $\mathrm{Multiplicative}(\mathbb{Z}/4\mathbb{Z})$, $\mathrm{Sym}(3)$, $\mathrm{Sym}(4)$, and $A_5$. All results are proved under standard Lean axioms.

**Main declarations**

- `Subgroup.nilpotentResidual`, `Subgroup.isNilpotent_quotient_nilpotentResidual`, `Subgroup.nilpotentResidual_le_iff`, `Subgroup.nilpotentResidual_eq_bot_iff`, `Subgroup.nilpotentResidual_eq_iInf_lowerCentralSeries`, `Subgroup.lowerCentralSeries_nilpotentResidual_eq`, `Subgroup.map_nilpotentResidual_le`, `Subgroup.map_nilpotentResidual_of_surjective`, `MulEquiv.map_nilpotentResidual`.
- `Subgroup.lowerFittingSeries`, `Subgroup.lowerFittingSeries_antitone`, `Subgroup.lowerFittingSeries_add`, `Subgroup.lowerFittingSeries_mono_subgroup`, `Subgroup.map_lowerFittingSeries_le`, `Subgroup.map_lowerFittingSeries_of_surjective`, `MulEquiv.map_lowerFittingSeries`, `Subgroup.lowerFittingSeries_quotient_eq`.
- `Group.HasFittingHeightLe`, `Group.fittingHeight`, `Group.HasFittingHeightLe.mono`, `Group.HasFittingHeightLe.isSolvable`, `Group.hasFittingHeightLe_zero_iff`, `Group.hasFittingHeightLe_one_iff`, `Group.hasFittingHeightLe_two_iff`, `Group.HasFittingHeightLe.subgroup`, `Group.HasFittingHeightLe.quotient`, `Group.fittingHeight_le_iff`, `Subgroup.lowerFittingSeries_eq_bot_iff`, `Subgroup.lowerFittingSeries_eq_bot_iff_hasFittingHeightLe`, and separation witnesses on $\mathrm{Multiplicative}(\mathbb{Z}/4\mathbb{Z})$, $\mathrm{Sym}(3)$, $\mathrm{Sym}(4)$, $A_5$.

**Sources**: Gorenstein 2007, *Finite Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Turull 1984](https://doi.org/10.1016/0021-8693(84)90048-6), *Fitting height of groups and of fixed points*


### Mal'cev Bases and Hall's Polynomial Multiplication Theorem

`PaperLib.GroupTheory.Nilpotent.MalcevBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/MalcevBasis.lean) · 53 public theorems · 9 definitions · 1,457 lines

A **Mal'cev basis** of `G` is a tuple `a : Fin m → G` such that `Group.malcevProd a` (`x ↦ ∏ i, a i ^ x i`) is bijective, every trailing subgroup `H_i = ⟨a_j | i ≤ j⟩` (`Group.malcevSubgroup a i`) is normal, and `[G, H_i] ≤ H_{i+1}` for all `i : Fin m`.

**Main declarations**

- `Group.malcevProd`, `Group.malcevSubgroup`, `Group.IsMalcevBasis`, `Group.IsMalcevBasis.coords`: Mal'cev canonical product, trailing filtration, predicate, and coordinate inverse.
- `Group.IsMalcevBasis.isNilpotent`, `Group.IsMalcevBasis.fg`, `Group.IsMalcevBasis.isMulTorsionFree`, `Group.IsMalcevBasis.hirschLength_eq`, `Group.IsMalcevBasis.canonicalHom`, `Group.IsMalcevBasis.quotientLast`, `Group.IsMalcevBasis.quotientLast_canonicalHom`, `Group.IsMalcevBasis.centralExtensionLift`: structural properties, Hirsch length identification, quotients, and central `ℤ`-lifts.
- `Group.exists_isMalcevBasis_of_fg_isNilpotent_isMulTorsionFree`, `Group.exists_isMalcevBasis_hirschLength_of_fg_isNilpotent_isMulTorsionFree`: existence for finitely generated torsion-free nilpotent groups.
- `Group.IsMalcevBasis.exists_mvPolynomial_mul`, `Group.IsMalcevBasis.exists_mvPolynomial_zpow`: Hall's polynomial multiplication and powering theorem.
- `Group.isMalcevBasis_fin_two_multiplicative_int`, `TauCeti.HeisenbergGroup.isMalcevBasis_int`, `Group.not_isMalcevBasis_dihedralGroup_zero`: `[Nontrivial]` witnesses.

**Sources**: [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [Hilgert & Neeb 2012](https://doi.org/10.1007/978-0-387-84794-8), *Structure and Geometry of Lie Groups*; Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1--3*


### Mal'cev Completions of Torsion-Free Locally Nilpotent Groups

`PaperLib.GroupTheory.Nilpotent.MalcevCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/MalcevCompletion.lean) · 20 public theorems · 24 definitions · 772 lines

This module constructs the Mal'cev rational completion (divisible hull) `Group.MalcevCompletion G` of any torsion-free locally nilpotent group `G : Type u` as the directed colimit of the rational Mal'cev coordinate completions `Group.MalcevRat` (from `PaperLib.GroupTheory.Nilpotent.MalcevRat`) over all finitely generated subgroups of `G`. It establishes that `Group.MalcevCompletion G` is torsion-free, divisible, and locally nilpotent, embeds `G` via `Group.toMalcevCompletion G` with full isolator `⊤`, and satisfies the universal property and uniqueness up to isomorphism.

**Main declarations**

- `Group.MalcevCompletion`, `Group.instGroupMalcevCompletion`, `Group.instIsLocallyNilpotentMalcevCompletion`, `Group.instIsDivisibleMalcevCompletion`, `Group.instIsMulTorsionFreeMalcevCompletion`, `Group.toMalcevCompletion`, `Group.toMalcevCompletion_injective`, `Group.isolator_range_toMalcevCompletion_eq_top`
- `Group.MalcevCompletion.powℚ`, `Group.MalcevCompletion.map`, `Group.toMalcevCompletionEquiv`, `Group.MalcevCompletion.lift`, `Group.MalcevCompletion.lift_unique`, `Group.MalcevCompletion.liftMulEquiv`
- `Group.not_isDivisible_multiplicative_int`, `Group.malcevCompletionMultiplicativeIntEquiv`, `Group.malcevCompletion_multiplicative_int_witness`, `Group.malcevCompletion_heisenberg_int_witness`

**Sources**: [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Bousfield 1977](https://doi.org/10.1090/memo/0186), *Homological localization towers for groups and Π-modules*


### Bi-Order Extensions on Mal'cev Completions

`PaperLib.GroupTheory.Nilpotent.MalcevOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/MalcevOrder.lean) · 27 public theorems · 9 definitions · 1,248 lines

This module proves Mal'cev's theorem that every bi-order on a group `G` extends uniquely to any torsion-free locally nilpotent overgroup `D` in which `G` embeds with full isolator `(ι.range).isolator = ⊤`, and in particular every bi-orderable group whose Mal'cev completion is defined admits a canonical bi-order on `Group.MalcevCompletion G` extending the order on `G`.

**Main declarations**

- `Group.extensionPositiveCone`, `Group.mem_extensionPositiveCone_iff`, `Group.mem_extensionPositiveCone_iff_forall`, `Group.isBiPositiveCone_extensionPositiveCone`, `Group.isBiOrderable_of_isolator_eq_top`: root-extension positive cone and bi-orderability theorem for torsion-free locally nilpotent groups with full-isolator subgroup.
- `Group.extensionLinearOrder`, `Group.extensionLinearOrder_mulLeftMono`, `Group.extensionLinearOrder_mulRightMono`, `Group.extensionLinearOrder_lt_iff`, `Group.extensionLinearOrder_le_iff`, `Group.extensionOrderMonoidHom`, `Group.eq_extensionLinearOrder_of_monotone`: induced bi-order, ordered embedding `G →*o D`, and uniqueness of the extended bi-order.
- `Group.MalcevCompletion.biPositiveCone`, `Group.isBiOrderable_malcevCompletion`, `Group.MalcevCompletion.linearOrder`, `Group.MalcevCompletion.mulLeftMono`, `Group.MalcevCompletion.mulRightMono`, `Group.MalcevCompletion.lt_iff`, `Group.MalcevCompletion.le_iff`, `Group.toMalcevCompletionOrderMonoidHom`, `Group.MalcevCompletion.eq_linearOrder_of_monotone`: specialization to `Group.MalcevCompletion G`.
- `AddGroup.exists_biOrdered_divisible_locallyNilpotent_embedding`: additive linearly bi-ordered divisible locally nilpotent embedding theorem.
- `Group.malcevCompletion_heisenberg_int_biOrderable_witness`, `Group.not_isBiOrderable_zmod_two_witness`: non-abelian positive and torsion negative witnesses.

**Sources**: [Clay & Rolfsen 2016](https://doi.org/10.1090/gsm/176), *Ordered Groups and Topology*; [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*


### Rational Mal'cev Coordinates and Hall Polynomial Completion

`PaperLib.GroupTheory.Nilpotent.MalcevRat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/MalcevRat.lean) · 31 public theorems · 13 definitions · 1,018 lines

Given a Mal'cev basis `a : Fin m → G` (`ha : Group.IsMalcevBasis a`) of a finitely generated torsion-free nilpotent group `G`, Hall's polynomial multiplication and powering theorems allow extending group multiplication and rational powering `MalcevRat.powℚ` to rational coordinate vectors `Fin m → ℚ`. By Zariski density of `ℤ^k` inside `ℚ^k`, `Group.MalcevRat ha` is a torsion-free divisible nilpotent group of class at most `m` containing `G` as a subgroup with full isolator, and any homomorphism `G₁ →* G₂` extends uniquely to `Group.MalcevRat.liftHom`.

**Main declarations**

- `Group.MalcevRat`, `Group.MalcevRat.one`, `Group.MalcevRat.mul`, `Group.MalcevRat.inv`, `Group.MalcevRat.powℚ`, `Group.MalcevRat.instGroup`, `Group.instIsDivisibleMalcevRat`, `Group.instIsMulTorsionFreeMalcevRat`, `Group.instIsNilpotentMalcevRat`, `Group.MalcevRat.nilpotencyClass_le`
- `Group.MalcevRat.incl`, `Group.MalcevRat.incl_injective`, `Group.MalcevRat.isolator_range_incl_eq_top`, `Group.MalcevRat.liftHom`, `Group.MalcevRat.liftHom_comp_incl`, `Group.MalcevRat.liftHom_eq_of_comp_incl`, `Group.MalcevRat.liftHom_id`, `Group.MalcevRat.liftHom_comp`, `Group.MalcevRat.liftHom_injective`, `Group.MalcevRat.liftHom_powℚ`
- `Group.not_isDivisible_heisenberg_int`, `Group.malcevRat_heisenberg_int_witness`

**Sources**: [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1--3*


### Cubespaces, Subcubespaces, Pre-Nilspaces, Nilspaces, and $k$-Step Axioms

`PaperLib.GroupTheory.Nilpotent.Nilspace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/Nilspace/Basic.lean) · 28 public theorems · 33 definitions · 614 lines

Defines the abstract cube-combinatorial structures of Host–Kra and Antolín Camarena–Szegedy following Candela (*Notes on nilspaces: algebraic aspects*, Sections 1.2 and 3.1.1): cubespaces, cubespace morphisms and isomorphisms, product, quotient, point, and induced cubespaces, subcubespaces and the (relative) extension property, corner maps, pre-nilspaces, nilspaces, $k$-fold ergodicity, and $k$-step uniqueness.

**Main definitions**

- `PaperLib.Nilspace.Cubespace`, `PaperLib.Nilspace.Cubespace.Hom`, `PaperLib.Nilspace.Cubespace.Equiv`: abstract cubespace structures, cube-preserving morphisms, and cubespace isomorphisms (scoped `≃ᶜ`).
- `PaperLib.Nilspace.Cubespace.prod`, `PaperLib.Nilspace.Cubespace.quotient`, `PaperLib.Nilspace.Cubespace.quotientSetoid`, `PaperLib.Nilspace.Cubespace.unit`, `PaperLib.Nilspace.Cubespace.induced`: product, quotient, one-point, and subtype-induced cubespaces.
- `PaperLib.Nilspace.Subcubespace`, `PaperLib.Nilspace.Subcubespace.subtypeHom`, `PaperLib.Nilspace.Subcubespace.induced`, `PaperLib.Nilspace.Subcubespace.top`, `PaperLib.Nilspace.Subcubespace.bot`, `PaperLib.Nilspace.Subcubespace.HasExtensionProperty`, `PaperLib.Nilspace.Subcubespace.HasRelExtensionProperty`: subcubespaces and (relative) nilspace extension properties.
- `PaperLib.Nilspace.Cubespace.IsCorner`, `PaperLib.Nilspace.Cubespace.IsPreNilspace`, `PaperLib.Nilspace.Cubespace.IsNilspace`, `PaperLib.Nilspace.Cubespace.IsFoldErgodic`, `PaperLib.Nilspace.Cubespace.IsStep`, `PaperLib.Nilspace.Cubespace.IsFactor`: nilspace axioms, $k$-fold ergodicity, $k$-step uniqueness, and factor predicate.

**Main results**

- `PaperLib.Nilspace.Cubespace.isFoldErgodic_of_le`: downward monotonicity of $k$-fold ergodicity.
- `PaperLib.Nilspace.Cubespace.IsNilspace.subsingleton_of_isStep_zero`: $0$-step nilspace rigidity.
- `PaperLib.Nilspace.Cubespace.Equiv.isStep`, `PaperLib.Nilspace.Cubespace.Equiv.isPreNilspace`, `PaperLib.Nilspace.Cubespace.Equiv.isNilspace`: transfer of $k$-step, pre-nilspace, and nilspace axioms along cubespace isomorphisms.
- `PaperLib.Nilspace.Subcubespace.hasRelExtensionProperty_bot`, `PaperLib.Nilspace.Subcubespace.HasExtensionProperty.hasRelExtensionProperty`: relative extension property for the empty subcubespace and downward closure from global extension.

**Sources**: [Host & Kra 2018](https://doi.org/10.1090/surv/236), *Nilpotent Structures in Ergodic Theory*; [Tao 2012](https://doi.org/10.1090/gsm/142), *Higher Order Fourier Analysis*; [Antolín Camarena & Szegedy 2010](https://doi.org/10.48550/arxiv.1009.3825), *Nilspaces, nilmanifolds and their morphisms*; [Host & Kra 2008](https://doi.org/10.24033/bsmf.2561), *Parallelepipeds, nilpotent groups and Gowers norms*


### Discrete Cubes, Cube Morphisms, Faces, Gray Order, and Alternating Cube Products

`PaperLib.GroupTheory.Nilpotent.Nilspace.DiscreteCube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/Nilspace/DiscreteCube.lean) · 113 public theorems · 34 definitions · 1,281 lines

Flags: 1 formalization caveat

Develops the combinatorial foundation for discrete $n$-cubes $\{0, 1\}^n$ (`Fin n → Bool`), bridging with `PaperLib.Combinatorics.SimpleGraph.SubcubeIsoperimetry.BinaryCube` and `PaperLib.Combinatorics.CubicalComplex.Subcube`.

**Main definitions**

- `PaperLib.DiscreteCube.zero`, `PaperLib.DiscreteCube.one`, `PaperLib.DiscreteCube.basis`, `PaperLib.DiscreteCube.support`, `PaperLib.DiscreteCube.weight`: distinguished vertices $0^n, 1^n$, standard basis vectors, support, and Hamming weight on `Fin n → Bool`.
- `PaperLib.DiscreteCube.IsMorph`, `PaperLib.DiscreteCube.Hom`, `PaperLib.DiscreteCube.Hom.coordSet`, `PaperLib.DiscreteCube.Hom.activeCoords`: discrete-cube morphisms as restrictions of affine homomorphisms $\mathbb{Z}^m \to \mathbb{Z}^n$ and active output coordinate sets.
- `PaperLib.DiscreteCube.CubeEquiv`, `PaperLib.DiscreteCube.CubeEquiv.reflectionCount`: the automorphism group of $\{0, 1\}^n$ and reflection count.
- `PaperLib.DiscreteCube.Hom.IsFaceMap`, `PaperLib.DiscreteCube.faceMap`, `PaperLib.DiscreteCube.upperFace`, `PaperLib.DiscreteCube.lowerFacet`: $m$-face maps, canonical order-preserving face maps $\phi_F$, upper faces $F(v)$, and lower facets.
- `PaperLib.DiscreteCube.slice`, `PaperLib.DiscreteCube.Adjacent`, `PaperLib.DiscreteCube.concat`, `PaperLib.DiscreteCube.arrow`, `PaperLib.DiscreteCube.grayOrder`, `PaperLib.DiscreteCube.grayEquiv`, `PaperLib.DiscreteCube.grayTerm`, `PaperLib.DiscreteCube.cubeSign`, `PaperLib.DiscreteCube.addCubeSign`: slices, concatenation, $k$-arrows, reflected Gray code, and the alternating cube product $\sigma_n$.

**Main results**

- `PaperLib.DiscreteCube.isMorph_iff`, `PaperLib.DiscreteCube.Hom.injective_iff`: coordinatewise characterization and injectivity of discrete-cube morphisms.
- `PaperLib.DiscreteCube.CubeEquiv.exists_perm_xor`, `PaperLib.DiscreteCube.CubeEquiv.negOnePow_weight`: structure and parity law for discrete-cube automorphisms.
- `PaperLib.DiscreteCube.Hom.isFaceMap_iff_card_coordSet_eq_one`, `PaperLib.DiscreteCube.isFaceMap_faceMap`: characterization and realization of $m$-face maps.
- `PaperLib.DiscreteCube.cubeSign_concat`, `PaperLib.DiscreteCube.cubeSign_ofAdd_eq_addCubeSign`, `PaperLib.DiscreteCube.addCubeSign_comp_cubeEquiv`, `PaperLib.DiscreteCube.cubeSign_eq_gray_prod`: telescoping, additive sign, equivariance, and Gray-order expansion of alternating cube products.

**Sources**: [Host & Kra 2018](https://doi.org/10.1090/surv/236), *Nilpotent Structures in Ergodic Theory*; [Tao 2012](https://doi.org/10.1090/gsm/142), *Higher Order Fourier Analysis*; [Candela 2016](https://doi.org/10.48550/arxiv.1601.03693), *Notes on nilspaces: algebraic aspects*; [Antolín Camarena & Szegedy 2010](https://doi.org/10.48550/arxiv.1009.3825), *Nilspaces, nilmanifolds and their morphisms*; [Host & Kra 2008](https://doi.org/10.24033/bsmf.2561), *Parallelepipeds, nilpotent groups and Gowers norms*


### Injective Morphism Decomposition and Host–Kra Parallelepiped Structures

`PaperLib.GroupTheory.Nilpotent.Nilspace.Parallelepiped` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/Nilspace/Parallelepiped.lean) · 10 public theorems · 9 definitions · 1,392 lines

Develops the decomposition of injective discrete-cube morphisms into concatenations of at most four strictly simpler injective morphisms (`PaperLib.DiscreteCube.Hom.exists_concat_decomp`), finite $n$-parallelepiped structures (`PaperLib.Nilspace.Cubespace.IsNParallelepiped`, `PaperLib.Nilspace.Cubespace.IsStrongNParallelepiped`), and infinite sequences of parallelepiped structures (`PaperLib.Nilspace.Cubespace.ParallelepipedSeq`), proving equivalence with the nilspace axioms (`PaperLib.Nilspace.Cubespace.isNilspace_iff_parallelepipedSeq`).

**Main definitions**

- `PaperLib.DiscreteCube.Hom.ConcatDecomp2`, `PaperLib.DiscreteCube.Hom.ConcatDecomp`: decomposition predicates for an injective discrete-cube morphism into a concatenation of at most four smaller injective morphisms.
- `PaperLib.Nilspace.Cubespace.IsNParallelepiped`, `PaperLib.Nilspace.Cubespace.IsStrongNParallelepiped`: finite Host–Kra $n$-parallelepiped structures (weak and strong).
- `PaperLib.Nilspace.Cubespace.ParallelepipedSeq`, `PaperLib.Nilspace.Cubespace.toParallelepipedSeq`, `PaperLib.Nilspace.Cubespace.ParallelepipedSeq.toCubespace`, `PaperLib.Nilspace.Cubespace.ParallelepipedSeq.ofForallIsNParallelepiped`: infinite sequences of parallelepiped structures and translations to and from cubespaces.

**Main results**

- `PaperLib.DiscreteCube.Hom.exists_concat_decomp`: decomposition of an injective discrete-cube morphism with `|J_φ| > m` into a concatenation of at most four strictly simpler injective morphisms.
- `PaperLib.Nilspace.Cubespace.ParallelepipedSeq.isNilspace_toCubespace`, `PaperLib.Nilspace.Cubespace.isNilspace_iff_parallelepipedSeq`: equivalence between nilspaces and infinite parallelepiped sequences.
- `PaperLib.Nilspace.Cubespace.IsNilspace.isNParallelepiped`, `PaperLib.Nilspace.Cubespace.isNilspace_of_forall_isNParallelepiped`, `PaperLib.Nilspace.Cubespace.isNilspace_iff_forall_isNParallelepiped`, `PaperLib.Nilspace.Cubespace.isStrongNParallelepiped_of_isStep_one`: finite $N$-parallelepiped equivalence and strong $N$-parallelepiped uniqueness for $1$-step nilspaces.

**Sources**: [Host & Kra 2018](https://doi.org/10.1090/surv/236), *Nilpotent Structures in Ergodic Theory*; [Tao 2012](https://doi.org/10.1090/gsm/142), *Higher Order Fourier Analysis*; [Host & Kra 2008](https://doi.org/10.24033/bsmf.2561), *Parallelepipeds, nilpotent groups and Gowers norms*; [Antolín Camarena & Szegedy 2010](https://doi.org/10.48550/arxiv.1009.3825), *Nilspaces, nilmanifolds and their morphisms*; [Candela 2016](https://doi.org/10.48550/arxiv.1601.03693), *Notes on nilspaces: algebraic aspects*


### Simplicial Completion, Cube Concatenation, and Pre-Nilspace Components

`PaperLib.GroupTheory.Nilpotent.Nilspace.Simplicial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/Nilspace/Simplicial.lean) · 8 public theorems · 7 definitions · 615 lines

Develops simplicial subcubespaces of discrete cubes `{0, 1}^ι`, the simplicial completion theorem (`PaperLib.Nilspace.Cubespace.hasExtensionProperty_simplicialSubcubespace`), concatenation of adjacent cubes in pre-nilspaces (`PaperLib.Nilspace.Cubespace.IsPreNilspace.concat_mem`), and the decomposition of any pre-nilspace into ergodic nilspace components (`PaperLib.Nilspace.Cubespace.componentSetoid`, `PaperLib.Nilspace.Cubespace.isNilspace_induced_component`).

**Main definitions**

- `PaperLib.Nilspace.Cubespace.IsBoolCubeMorph`, `PaperLib.Nilspace.Cubespace.boolCube`, `PaperLib.Nilspace.Cubespace.supportedCube`, `PaperLib.Nilspace.Cubespace.simplicialSubcubespace`, `PaperLib.Nilspace.Cubespace.downset`: $\{0, 1\}^\iota$ cubespace and simplicial subcubespaces.
- `PaperLib.Nilspace.Cubespace.edgeRel`, `PaperLib.Nilspace.Cubespace.componentSetoid`: $1$-cube connectivity relation and component setoid of a pre-nilspace.

**Main results**

- `PaperLib.Nilspace.Cubespace.simplicial_extend_preNilspace`, `PaperLib.Nilspace.Cubespace.hasExtensionProperty_simplicialSubcubespace`: every simplicial subcubespace of a finite discrete cube has the extension property.
- `PaperLib.Nilspace.Cubespace.IsPreNilspace.concat_mem`: concatenation of adjacent cubes in a pre-nilspace.
- `PaperLib.Nilspace.Cubespace.equivalence_edgeRel`, `PaperLib.Nilspace.Cubespace.isNilspace_induced_component`: partition of a pre-nilspace into ergodic nilspace components.

**Sources**: [Host & Kra 2018](https://doi.org/10.1090/surv/236), *Nilpotent Structures in Ergodic Theory*; [Tao 2012](https://doi.org/10.1090/gsm/142), *Higher Order Fourier Analysis*; [Antolín Camarena & Szegedy 2010](https://doi.org/10.48550/arxiv.1009.3825), *Nilspaces, nilmanifolds and their morphisms*; [Candela 2016](https://doi.org/10.48550/arxiv.1601.03693), *Notes on nilspaces: algebraic aspects*


### Commutator Spanning and Lazard–Leibman Polynomial Maps into Nilpotent Groups

`PaperLib.GroupTheory.Nilpotent.PolynomialMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/PolynomialMap.lean) · 63 public theorems · 21 definitions · 1,474 lines

Generator commutator tests for nilpotency class bounds, ordered simple-commutator `ℤ`-linear spanning on nilpotent groups, and the Lazard–Leibman difference calculus of polynomial maps from abelian groups into (not necessarily abelian) nilpotent groups.

**Main declarations**

- `PaperLib.Group.leftNormedComm`, `PaperLib.AddGroup.leftNormedComm`, `PaperLib.Group.lowerCentralSeries_eq_bot_iff_forall_leftNormedComm_eq_one`, `PaperLib.AddGroup.lowerCentralSeries_eq_bot_iff_forall_leftNormedComm_eq_zero`: left-normed iterated commutators and the generator criterion for `(⊤ : Subgroup G).lowerCentralSeries c = ⊥`.
- `PaperLib.AddGroup.simpleCommutatorsOfWeight`, `PaperLib.AddGroup.simpleCommutatorList`, `PaperLib.AddGroup.orderedZLinearComb`, `PaperLib.AddGroup.surjective_orderedZLinearComb_simpleCommutatorList`: ordered simple-commutator lists and surjectivity of ordered `ℤ`-linear combinations.
- `PaperLib.AddGroup.leftFwdDiff`, `PaperLib.AddGroup.iterLeftFwdDiff`, `PaperLib.AddGroup.IsPolyMapOfDeg`, `PaperLib.AddGroup.IsPolyMapOfDeg.eq_zero_of_sum_le`, `PaperLib.IntVec.stepGen`, `PaperLib.IntVec.decodeWord`, `PaperLib.AddGroup.IsPolyMapOfDeg.eq_zero_of_forall_decodeWord`: Lazard–Leibman polynomial maps, submonoid-generator vanishing, and bounded-`ℓ¹` testing on `Fin K → ℤ`.
- `PaperLib.AddGroup.isPolyMapOfDeg_sum_addMonoidHom`, `PaperLib.AddGroup.isPolyMapOfDeg_orderedZLinearComb`, `PaperLib.AddGroup.IsPolyMapOfDeg.neg`, `PaperLib.AddGroup.IsPolyMapOfDeg.add`, `PaperLib.AddGroup.IsPolyMapOfDeg.commutatorElement`, `PaperLib.AddGroup.multiAdditiveDegBound`, `PaperLib.AddGroup.IsPolyMapOfDeg.comp_multiAdditive`: Lazard step-polynomial closure theorems.
- `PaperLib.AddGroup.heisenbergQuadPolyMap`, `PaperLib.AddGroup.isPolyMapOfDeg_two_heisenbergQuadPolyMap`, `PaperLib.AddGroup.not_isPolyMapOfDeg_one_heisenbergQuadPolyMap`: non-abelian degree-`2` separation.

**Literature-linked results**

- *theorem, exact match* — Proves Lazard-Leibman closure of polynomial maps into nilpotent groups under group operations, commutators, and multi-additive composition, vanishing from bounded generator-ball vanishing, and exact quadratic degree 2 of the discrete Heisenberg map. (9 declarations; Lazard 1954; Leibman 2002; Leibman 1998; Tao 2012)

**Sources**: [Tao 2012](https://doi.org/10.1090/gsm/142), *Higher Order Fourier Analysis*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lazard 1954](https://doi.org/10.24033/asens.1021), *Sur les groupes nilpotents et les anneaux de Lie*; [Leibman 2002](https://doi.org/10.1007/bf02773152), *Polynomial mappings of groups*; [Leibman 1998](https://doi.org/10.1006/jabr.1997.7269), *Polynomial Sequences in Groups*


### Relative $n$-Isoclinism of Groups and Subgroup Pairs

`PaperLib.GroupTheory.Nilpotent.RelativeIsoclinism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/RelativeIsoclinism.lean) · 33 public theorems · 14 definitions · 1,102 lines

This module develops relative $n$-isoclinism of subgroup pairs $(H_1, G_1)$ and $(H_2, G_2)$, generalizing Bioch--Hekster's $n$-isoclinism of groups by restricting the first $n$ commutator slots to the distinguished subgroups $H_1 \le G_1$ and $H_2 \le G_2$.

**Main definitions**

- `QuotientGroup.subgroupQuotUpperToQuot`: the canonical embedding $H / (H \cap Z_n(G)) \hookrightarrow G / Z_n(G)$ with range $H Z_n(G) / Z_n(G)$.
- `QuotientGroup.relIteratedCommMap`: the well-defined relative $n$-fold commutator map $(H / (H \cap Z_n(G)))^n \times (G / Z_n(G)) \to [H, \dots, H, G]$.
- `Group.RelNIsoclinism` and `Group.IsRelNIsoclinic`: relative $n$-isoclinism between subgroup pairs $(H_1, G_1)$ and $(H_2, G_2)$.
- `Group.RelNIsoclinism.subgroupQuotEquiv`: the induced isomorphism $H_1 / (H_1 \cap Z_n(G_1)) \xrightarrow{\sim} H_2 / (H_2 \cap Z_n(G_2))$.
- `Group.RelNIsoclinism.ofDiagram`: diagram constructor from isomorphisms on $G_i / Z_n(G_i)$, $H_i / (H_i \cap Z_n(G_i))$, and $[H_i, \dots, H_i, G_i]$.
- `Group.relNIsoclinismTopEquivNIsoclinism`: canonical identification of relative $n$-isoclinism for $(\top, G_1)$ and $(\top, G_2)$ with `Group.NIsoclinism n G₁ G₂`.

**Main results**

- `Group.IsRelNIsoclinic.{refl, symm, trans, of_mulEquiv}`: equivalence relation and isomorphism invariance of relative $n$-isoclinism.
- `Group.isRelNIsoclinic_top_iff_isNIsoclinic`: specialization at $H_1 = \top, H_2 = \top$.
- `Group.RelNIsoclinism.normal_sup_upperCentralSeries_iff` and `Group.IsRelNIsoclinic.normal_sup_center_of_normal`: normality-invariance criteria.
- `Group.RelNIsoclinism.supUpperCentralSeriesLeft` and `Group.RelNIsoclinism.ofLeUpperCentralSeries`: absorption of $Z_n(G)$ and central-subgroup relative $n$-isoclinisms.
- `Group.exists_isRelNIsoclinic_one_not_isIsoclinic`: finite non-degenerate witness of relatively $1$-isoclinic subgroup pairs in non-isoclinic groups.
- All proofs use only standard Lean axioms.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; Gorenstein 2007, *Finite Groups*; [Bioch 1976](https://doi.org/10.1016/s1385-7258(76)80003-0), *On n-isoclinic Groups*; [Van der Waall 1988](https://doi.org/10.1016/0022-4049(88)90144-2), *On n-isoclinic embedding of groups*; [Hall 1940](https://doi.org/10.1515/crll.1940.182.130), *The classification of prime-power groups*


### Noetherian Subgroup Lattices, Hirsch's Residual Finiteness Theorem, and Mal'cev Hopficity

`PaperLib.GroupTheory.Nilpotent.ResidualFiniteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/ResidualFiniteness.lean) · 17 public theorems · 0 definitions · 462 lines

Ascending chain condition (`WellFoundedGT (Subgroup G)`) on the subgroup lattice of a group `G`, its equivalence with finite generation of every subgroup, stabilization of monotone subgroup sequences, existence of maximal elements in nonempty subgroup collections, and Noetherian subgroup lattice instances for polycyclic, finitely generated nilpotent, and virtually polycyclic groups; together with Hirsch's residual finiteness theorem for cyclic-quotient normal extensions of finitely generated residually finite groups, two-way finite-index permanence of residual finiteness, and residual finiteness and Mal'cev Hopficity for cyclic, polycyclic, virtually polycyclic, finitely generated nilpotent, and finitely generated virtually nilpotent groups, paired with `[Nontrivial]` infinite separation witnesses on `DihedralGroup 0` and `Multiplicative ℚ`.

**Main declarations**

- `Subgroup.wellFoundedGT_iff_forall_fg`, `Subgroup.wellFoundedGT_of_forall_fg`, `Subgroup.exists_forall_ge_eq_of_monotone`, `Subgroup.exists_maximal_of_nonempty`, `Group.IsPolycyclic.instWellFoundedGTSubgroup`, `Subgroup.wellFoundedGT_of_fg_of_isNilpotent`, `Group.IsVirtuallyPolycyclic.instWellFoundedGTSubgroup`: Noetherian subgroup lattice characterization, ascending chain stabilization, maximal-element principle, and polycyclic / nilpotent / virtually polycyclic instances.
- `Group.instResiduallyFiniteOfIsCyclic`, `Group.residuallyFinite_of_fg_normal_of_isCyclic_quotient`, `Group.IsPolycyclic.instResiduallyFinite`, `Group.IsPolycyclic.isHopfian`: cyclic residual finiteness, cyclic-quotient normal extension theorem, and polycyclic residual finiteness and Hopficity.
- `Group.residuallyFinite_of_finiteIndex`, `Group.residuallyFinite_iff_of_finiteIndex`, `Group.IsVirtuallyPolycyclic.instResiduallyFinite`, `Group.IsVirtuallyPolycyclic.isHopfian`, `Group.residuallyFinite_of_fg_of_isNilpotent`, `Group.isHopfian_of_fg_of_isNilpotent`, `Group.residuallyFinite_of_fg_of_isVirtuallyNilpotent`, `Group.isHopfian_of_fg_of_isVirtuallyNilpotent`: finite-index transfer and virtually polycyclic / finitely generated (virtually) nilpotent residual finiteness and Hopficity.
- `DihedralGroup.residuallyFinite_isHopfian_wellFoundedGT_zero`, `Group.not_wellFoundedGT_subgroup_multiplicative_rat`, `Group.nilpotent_not_residuallyFinite_not_wellFoundedGT_multiplicative_rat`: `[Nontrivial]` infinite positive and negative separation witnesses.

**Sources**: [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Hirsch 1946](https://doi.org/10.1112/plms/s2-49.3.184), *On Infinite Soluble Groups (III)*; [Baumslag 1963](https://doi.org/10.1090/s0002-9947-1963-0144949-8), *On the residual finiteness of generalised free products of nilpotent groups*


### Residually Nilpotent Groups, Residual Kernels, and Gruenberg's Free Product Theorem

`PaperLib.GroupTheory.Nilpotent.ResiduallyNilpotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/ResiduallyNilpotent.lean) · 36 public theorems · 3 definitions · 1,057 lines

This file develops the theory of residually nilpotent groups (`Group.IsResiduallyNilpotent`), residual kernels and Mal'cev–Gruenberg inclusion theorems, and Gruenberg's theorem (1957) on residual `p`-finiteness and residual nilpotence of free products under standard Lean axioms.

**Main definitions**

- `Group.IsResiduallyNilpotent`: a group `G` in which every `g ≠ 1` avoids some normal subgroup `N ⊴ G` with nilpotent quotient `G ⧸ N`.
- `Group.finiteIndexSubgroupInf`: the finite-index residual `⨅ (N : Subgroup G) [N.FiniteIndex], N`.
- `Group.pGroupIndexSubgroupInf`: the `p`-finite residual of a group `G`.

**Main results**

- `Group.isResiduallyNilpotent_iff_iInf_lowerCentralSeries`, `Group.isResiduallyNilpotent_iff_transfiniteLowerCentral_omega0`: equivalence of residual nilpotence with vanishing of `⨅ n : ℕ, (⊤ : Subgroup G).lowerCentralSeries n` and of the `ω₀`-th transfinite lower central term.
- `Group.IsResiduallyNilpotent.isTransfinitelyNilpotent`, `Group.IsResiduallyNilpotent.commutator_ne_top_of_nontrivial`, `Group.IsResiduallyPFinite.isResiduallyNilpotent`, `Group.IsResiduallyNilpotent.residuallyFinite`: links to transfinite nilpotence, non-perfectness, residual `p`-finiteness, and residual finiteness for finitely generated groups.
- `Group.IsResiduallyNilpotent.of_injective`, `Group.IsResiduallyNilpotent.instSubgroup`, `MulEquiv.isResiduallyNilpotent_iff`, `Group.IsResiduallyNilpotent.prod`, `Group.IsResiduallyNilpotent.pi`, `FreeGroup.instIsResiduallyNilpotent`: permanence properties and residual nilpotence of free groups.
- `Group.finiteIndexSubgroupInf_le_iInf_lowerCentralSeries`, `Group.iInf_lowerCentralSeries_le_pGroupIndexSubgroupInf`, `Group.iInf_pGroupIndexSubgroupInf_le_iInf_lowerCentralSeries`, `Group.iInf_lowerCentralSeries_eq_iInf_pGroupIndexSubgroupInf`: Mal'cev–Hirsch and Gruenberg–Mal'cev residual kernel inclusions and equality for finitely generated groups.
- `Group.IsResiduallyPFinite.of_normal_isPGroup_finiteIndex`, `Monoid.Coprod.isFreeGroup_ker_toProd`, `Monoid.Coprod.residuallyFinite_of_finite`, `Monoid.Coprod.isResiduallyPFinite_of_finite`, `Monoid.Coprod.isResiduallyNilpotent_multiplicative_int_left`, `Monoid.Coprod.isResiduallyNilpotent_multiplicative_int_right`: Bass–Serre free-kernel theorem and Gruenberg's free product theorem for `Multiplicative ℤ ∗ P` and `P ∗ Multiplicative ℤ`.
- `FreeGroup.isResiduallyNilpotent_finTwo_and_not_isNilpotent`, `Multiplicative.isResiduallyPFinite_coprod_int_zmod_witness`, `AlternatingGroup.not_isResiduallyNilpotent_finFive`: separation and sharpness witnesses.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Gruenberg 1957](https://doi.org/10.1112/plms/s3-7.1.29), *Residual Properties of Infinite Soluble Groups*; [Magnus 1935](https://doi.org/10.1007/bf01472217), *Beziehungen zwischen Gruppen und Idealen in einem speziellen Ring*


### Residually `p`-Finite Groups and Gruenberg's Theorem

`PaperLib.GroupTheory.Nilpotent.ResiduallyP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/ResiduallyP.lean) · 20 public theorems · 1 definitions · 608 lines

A group `G` is *residually `p`-finite* (`Group.IsResiduallyPFinite G p`) if every non-identity element `g ≠ 1` avoids a finite-index normal subgroup `N ⊴ G` whose quotient `G ⧸ N` is a `p`-group (`IsPGroup p (G ⧸ N)`).

**Main declarations**

- `Group.IsResiduallyPFinite`, `Group.isResiduallyPFinite_def`, `Group.isResiduallyPFinite_iff`, `Group.isResiduallyPFinite_iff_finite_quotient`, `Group.isResiduallyPFinite_of_forall_exists_finite_monoidHom`.
- `Group.IsResiduallyPFinite.residuallyFinite`, `Group.IsResiduallyPFinite.of_injective`, `Group.IsResiduallyPFinite.instSubgroup`, `MulEquiv.isResiduallyPFinite_iff`, `Group.IsResiduallyPFinite.prod`, `Group.IsResiduallyPFinite.pi`, `Group.IsResiduallyPFinite.exists_normal_finiteIndex_isPGroup_notMem_finset`, `Group.IsResiduallyPFinite.exists_normal_finiteIndex_isPGroup_index_gt_notMem_finset`, `Group.IsResiduallyPFinite.infinite_of_nontrivial_of_infinite_primes`.
- `FreeGroup.isResiduallyPFinite`, `Multiplicative.isResiduallyPFinite_int`, `Group.isResiduallyPFinite_pi_fin_multiplicative_int`, `Group.isResiduallyPFinite_of_fg_isMulTorsionFree_isMulCommutative`.
- `Group.isResiduallyPFinite_of_fg_isMulTorsionFree_isNilpotent`: **Gruenberg's theorem**.
- `Multiplicative.isResiduallyPFinite_zmod_two`, `Multiplicative.not_isResiduallyPFinite_zmod_two_three`, `Group.not_isResiduallyPFinite_multiplicative_rat`, `TauCeti.HeisenbergGroup.isResiduallyPFinite_int`, `Group.exists_nontrivial_isResiduallyPFinite_witnesses`, `Group.gruenberg_sharpness_witnesses`.

**Sources**: [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Gruenberg 1957](https://doi.org/10.1112/plms/s3-7.1.29), *Residual Properties of Infinite Soluble Groups*; [Hirsch 1946](https://doi.org/10.1112/plms/s2-49.3.184), *On Infinite Soluble Groups (III)*


### Supersolvable Groups, Zappa's Derived-Subgroup Theorem, and Hierarchy Separation

`PaperLib.GroupTheory.Nilpotent.Supersolvable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/Supersolvable.lean) · 29 public theorems · 6 definitions · 815 lines

Theory of supersolvable series (`Subgroup.IsSupersolvableSeries`) and supersolvable groups (`Group.IsSupersolvable`), closure properties across cyclic-kernel homomorphisms, subgroups, quotients, isomorphisms, and finite direct products, the nontrivial cyclic normal subgroup characterization, prime-order normal series for finite supersolvable groups, supersolvability of finite nilpotent groups, polycyclicity of supersolvable groups, Zappa's theorem that the derived subgroup `_root_.commutator G` of every supersolvable group is nilpotent, and `[Nontrivial]` hierarchy separation witnesses on `Equiv.Perm (Fin 3)`, `DihedralGroup 0`, and `alternatingGroup (Fin 4)`.

**Main declarations**

- `Subgroup.IsSupersolvableSeries`, `Subgroup.isSupersolvableSeries_def`, `Subgroup.isSupersolvableSeries_iff`, `Subgroup.IsSupersolvableSeries.isPolycyclicSeries`.
- `Group.IsSupersolvable`, `Group.isSupersolvable_iff`, `Group.instIsSupersolvableOfSubsingleton`, `Group.instIsSupersolvableOfIsCyclic`, `Group.IsSupersolvable.of_isCyclic_ker`, `Group.IsSupersolvable.of_injective`, `Group.IsSupersolvable.subgroup`, `Group.IsSupersolvable.of_surjective`, `Group.instIsSupersolvableQuotient`, `MulEquiv.isSupersolvable_iff`, `Group.instIsSupersolvableProd`, `Group.isSupersolvable_prod_iff`, `Group.instIsSupersolvablePi`.
- `Group.isSupersolvable_iff_subsingleton_or_exists_cyclic_normal`, `Group.IsSupersolvable.of_normal_series_prime_card`, `Group.IsSupersolvable.exists_normal_series_prime_card`, `Group.isSupersolvable_iff_exists_normal_series_prime_card`, `Group.IsSupersolvable.of_finite_of_isNilpotent`.
- `Group.IsSupersolvable.toIsPolycyclic`, `IsCyclic.isMulCommutative_mulAut`, `Subgroup.commutator_commutator_le_of_isCyclic_quotient`, `Group.IsSupersolvable.isNilpotent_commutator`.
- `Equiv.Perm.instIsSupersolvableFinThree`, `Equiv.Perm.isSupersolvable_and_not_isNilpotent_fin_three`, `DihedralGroup.instIsSupersolvableZero`, `DihedralGroup.isSupersolvable_and_not_isNilpotent_zero`, `alternatingGroup.isSolvable_fin_four`, `alternatingGroup.instIsPolycyclicFinFour`, `alternatingGroup.not_exists_normal_nontrivial_isCyclic_fin_four`, `alternatingGroup.not_isSupersolvable_fin_four`, `alternatingGroup.isPolycyclic_and_not_isSupersolvable_fin_four`.

**Sources**: [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [Huppert 1954](https://doi.org/10.1007/bf01187387), *Normalteiler und maximale Untergruppen endlicher Gruppen*; [Venzke 1979](https://doi.org/10.1016/0021-8693(79)90240-0), *A contribution to the theory of finite supersolvable groups*


### Largest-Prime Sylow Towers in Finite Supersolvable Groups

`PaperLib.GroupTheory.Nilpotent.SylowTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/SylowTower.lean) · 4 public theorems · 0 definitions · 146 lines

This module establishes the largest-prime Sylow tower property of finite supersolvable groups under standard Lean axioms: if $G$ is finite and supersolvable and $p$ is a prime at least as large as every prime divisor of $|G|$, then $G$ is $p$-closed (`Group.IsPClosed p G`), its $p$-core $O_p(G)$ is a Hall $\{p\}$-subgroup of $G$, and every Sylow $p$-subgroup of $G$ is normal in $G$, together with a nontrivial separation witness on $\mathrm{Sym}(3)$ at $p = 3$ vs. $p = 2$.

**Main declarations**

- `Group.IsSupersolvable.isPClosed_of_forall_prime_dvd_le`: largest-prime $p$-closure of finite supersolvable groups.
- `Group.IsSupersolvable.isHallPiSubgroup_pCore_of_max_prime`: in a finite supersolvable group, the $p$-core at a largest prime $p$ is a Hall $\{p\}$-subgroup.
- `Group.IsSupersolvable.normal_sylow_of_max_prime`: normality of every Sylow $p$-subgroup at a largest prime $p$ in a finite supersolvable group.
- `Equiv.Perm.normal_sylow_three_of_isSupersolvable_fin_three`: `[Nontrivial]` witness on $\mathrm{Sym}(3)$ showing $3$-closure and normal Sylow $3$-subgroups while $2$-closure fails.

**Sources**: Gorenstein 2007, *Finite Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Huppert 1954](https://doi.org/10.1007/bf01187387), *Normalteiler und maximale Untergruppen endlicher Gruppen*; [Venzke 1979](https://doi.org/10.1016/0021-8693(79)90240-0), *A contribution to the theory of finite supersolvable groups*


### Periodic Torsion Quotients, Claudon's Lemma, and Virtual Abelianity Descent

`PaperLib.GroupTheory.Nilpotent.TorsionQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/TorsionQuotient.lean) · 31 public theorems · 3 definitions · 544 lines

Isomorphisms between periodic-torsion quotients $G / \tau(G) \simeq Q / \tau(Q)$ induced by surjective homomorphisms of locally nilpotent groups whose kernels lie in $\tau(G)$ (in particular, kernels generated by finite-order elements), Claudon's residual-finiteness separation lemma for finite subgroups (`Group.exists_finiteIndex_inf_eq_bot_of_isResiduallyFinite_of_finite`) and virtual abelianity criterion for finitely generated nilpotent groups with virtually abelian (or commutative) torsion-free quotient, upward and two-way finite-index permanence and pullback closure for `Group.IsVirtuallyAbelian`, finite-index torsion-kernel virtual-abelianity descent, and `[Nontrivial]` positive and negative witnesses on `DihedralGroup 4 × Multiplicative ℤ` and `TauCeti.HeisenbergGroup ℤ`.

**Main declarations**

- **Torsion-generated kernels and quotient isomorphisms**: `Group.closure_le_periodicTorsion`, `Group.normalClosure_le_periodicTorsion`, `MonoidHom.ker_le_periodicTorsion_of_closure`, `MonoidHom.ker_le_periodicTorsion_of_normalClosure`, `MonoidHom.periodicTorsion_comap_eq_of_le_periodicTorsion`, `MonoidHom.map_periodicTorsion_eq_of_le_periodicTorsion`, `MonoidHom.quotientPeriodicTorsionMulEquiv`, `MonoidHom.quotientPeriodicTorsionMulEquivOfTorsionGen`.
- **Finite-index permanence and homomorphic closure of virtual abelianity**: `Group.IsVirtuallyAbelian.of_injective`, `Group.IsVirtuallyAbelian.of_finiteIndex_subgroup`, `Group.isVirtuallyAbelian_iff_of_finiteIndex`, `Group.IsVirtuallyAbelian.of_surjective`.
- **Claudon's lemma and finite-index torsion-kernel descent**: `Group.exists_finiteIndex_inf_eq_bot_of_isResiduallyFinite_of_finite`, `Group.isVirtuallyAbelian_of_isVirtuallyAbelian_quotientPeriodicTorsion`, `Group.isVirtuallyAbelian_of_isMulCommutative_quotientPeriodicTorsion`, `Group.isVirtuallyAbelian_of_finiteIndex_of_surjective_torsionGen`, `Group.isVirtuallyAbelian_of_finiteIndex_of_surjective_torsionGen_comm`.
- **Positive and negative `[Nontrivial]` witnesses**: `DihedralGroup.instIsNilpotentFour`, `Group.periodicTorsion_dihedralFour_prod_int_eq_ker`, `Group.quotientPeriodicTorsionDihedralFourProdIntMulEquiv`, `Group.dihedralFour_prod_multiplicative_int_witness`, `TauCeti.HeisenbergGroup.not_isVirtuallyAbelian_int`, `TauCeti.HeisenbergGroup.nilpotent_fg_torsionFree_not_isVirtuallyAbelian_int`.

**Sources**: [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Hirsch 1946](https://doi.org/10.1112/plms/s2-49.3.184), *On Infinite Soluble Groups (III)*


### Transfinite Lower Central Series and Transfinitely Nilpotent Groups

`PaperLib.GroupTheory.Nilpotent.TransfiniteCentral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/TransfiniteCentral.lean) · 20 public theorems · 4 definitions · 576 lines

This module develops the `Ordinal`-indexed transfinite lower central series `Subgroup.transfiniteLowerCentral` of a subgroup (and of a group via `⊤`), defines transfinite nilpotence (`Group.IsTransfinitelyNilpotent`), proves that every free group `FreeGroup X` is transfinitely nilpotent at ordinal `ω` via the Magnus homomorphism (`FreeGroup.magnusHom`), and exhibits non-nilpotent transfinitely nilpotent and non-transfinitely-nilpotent witnesses.

**Main declarations**

- `Subgroup.transfiniteLowerCentral`, `Subgroup.transfiniteLowerCentral_zero`, `Subgroup.transfiniteLowerCentral_add_one`, `Subgroup.transfiniteLowerCentral_succ`, `Subgroup.transfiniteLowerCentral_limit`, `Subgroup.transfiniteLowerCentral_natCast`, `Subgroup.transfiniteLowerCentral_omega0`, `Subgroup.transfiniteLowerCentral_antitone`, `Subgroup.transfiniteLowerCentral_normal`, `Subgroup.transfiniteLowerCentral_characteristic`, `Subgroup.map_transfiniteLowerCentral_le`, `Subgroup.comap_transfiniteLowerCentral_mulEquiv`.
- `Group.IsTransfinitelyNilpotent`, `Group.isTransfinitelyNilpotent_iff`, `Group.isTransfinitelyNilpotent_congr`, `Group.isTransfinitelyNilpotent_of_isNilpotent`, `Subgroup.isTransfinitelyNilpotent_of_le`, `Group.IsTransfinitelyNilpotent.commutator_ne_top_of_nontrivial`.
- `FreeGroup.transfiniteLowerCentral_omega0`, `FreeGroup.instIsTransfinitelyNilpotent`.
- `FreeGroup.isTransfinitelyNilpotent_finTwo_and_not_isNilpotent`, `AlternatingGroup.not_isTransfinitelyNilpotent_finFive`.

**Sources**: [Magnus, Karrass & Solitar 1966](https://openalex.org/W1510024482), *Combinatorial Group Theory: Presentations of Groups in Terms of Generators and Relations*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Magnus 1935](https://doi.org/10.1007/bf01472217), *Beziehungen zwischen Gruppen und Idealen in einem speziellen Ring*; [Gruenberg 1957](https://doi.org/10.1112/plms/s3-7.1.29), *Residual Properties of Infinite Soluble Groups*


### Generalized Twisted Conjugacy, Reidemeister Numbers, and Exact-Sequence Bounds

`PaperLib.GroupTheory.Nilpotent.TwistedConjugacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/TwistedConjugacy.lean) · 34 public theorems · 12 definitions · 994 lines

Flags: 1 formalization caveat

For a subgroup `H ≤ G` and a group homomorphism `φ : H →* G`, generalized `φ`-twisted conjugacy on `G` identifies `α, β : G` whenever `α = (γ : G) * β * φ γ⁻¹` for some `γ : H`, with Reidemeister number `Group.reidemeisterNumber φ : ℕ∞` equal to the cardinality of the quotient `Group.TwistedConj.Quotient φ`.

**Main declarations**

- `Group.TwistedConj.Rel`, `AddGroup.TwistedConj.Rel`, `Group.TwistedConj.setoid`, `Group.TwistedConj.Quotient`, `Group.reidemeisterNumber`, `AddGroup.reidemeisterNumber`, `Group.one_le_reidemeisterNumber`, `Group.reidemeisterNumber_congr_mulEquiv`, `Group.reidemeisterNumber_congr_eq_top`, `Group.reidemeisterNumber_congr_multiplicative`, `AddGroup.TwistedConj.quotientEquivQuotientRange`, `AddGroup.reidemeisterNumber_eq_card_quotient_range`, `Group.ennrealAbsInf`.
- `Group.kerRestrictedHom`, `Group.quotientInducedHom`, `Group.reidemeisterNumber_le_of_quotient`, `Group.reidemeisterNumber_eq_top_of_quotient`, `Group.reidemeisterNumber_le_mul_fixedPoints_of_ker`, `Group.reidemeisterNumber_eq_top_of_ker_of_finite_fixedPoints`, `Group.reidemeisterNumber_le_mul_of_le_center`, `Group.reidemeisterNumber_eq_mul_of_le_center_of_trivial_stab`.
- `Group.reidemeisterNumber_int_zmultiples_div`, `Group.heisenberg_central_extension_reidemeisterNumber_eq_top`.

**Sources**: [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Gonçalves & Wong 2009](https://doi.org/10.1515/crelle.2009.058), *Twisted conjugacy classes in nilpotent groups*; [Gonçalves & Wong 2003](https://doi.org/10.1112/s0024609302001832), *Twisted conjugacy classes in exponential growth groups*; [Fel'shtyn & Lee 2014](https://doi.org/10.1016/j.topol.2014.12.003), *The Nielsen and Reidemeister numbers of maps on infra-solvmanifolds of type (R)*


### Unipotent Zariski Density and Base-Case Lattice Equivalences

`PaperLib.GroupTheory.Nilpotent.UnipotentZariskiDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Nilpotent/UnipotentZariskiDensity.lean) · 30 public theorems · 5 definitions · 1,058 lines

This module defines polynomial coordinate evaluation `PaperLib.UpperUnitriangularGroup.evalCoord` on the upper-unitriangular matrix group `U_n(R)` and unipotent Zariski density `PaperLib.GroupTheory.Nilpotent.IsUnipotentZariskiDense` for subgroups of topological groups, then establishes unconditional base cases and hypothesis-sharpness counterexamples under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) for Raghunathan's equivalence in simply connected nilpotent Lie groups:

1. **Coordinate evaluation and unipotent Zariski density**: `PaperLib.UpperUnitriangularGroup.evalCoord` and `PaperLib.GroupTheory.Nilpotent.IsUnipotentZariskiDense`, with evaluation and continuity APIs, equivalence transport along `ContinuousMulEquiv`, density inheritance, and the whole-group case `⊤`.
2. **Trivial-group base case (`PUnit`)**: `PaperLib.GroupTheory.Nilpotent.raghunathan_tfae_punit` establishes the four-way equivalence unconditionally on `PUnit` for any Haar measure `μ` and subgroup `Γ ≤ PUnit`.
3. **Abelian Euclidean base cases (`Multiplicative (Fin d → ℝ)` and `Multiplicative ℝ`)**: for `PaperLib.GroupTheory.Nilpotent.intSubgroupPi d ≅ ℤ^d` inside `Multiplicative (Fin d → ℝ)` (and `ℤ` inside `Multiplicative ℝ`), we establish `PaperLib.GroupTheory.Nilpotent.instIsFiniteDimRealLieGroupMultiplicativePi`, latticehood, cocompactness, unipotent Zariski density (via continuous one-parameter subgroup classification into `U_n(ℝ)` and `MvPolynomial.funext_set`), absence of proper closed connected supergroups (via unit-sphere compactness and closedness of finite-dimensional subspaces), and the full `List.TFAE` theorems `PaperLib.GroupTheory.Nilpotent.raghunathan_tfae_multiplicative_pi` and `PaperLib.GroupTheory.Nilpotent.raghunathan_witness_multiplicative_real`.
4. **Sharpness counterexamples**:
- `PaperLib.GroupTheory.Nilpotent.circle_bot_isLattice_and_not_noProperConnected`: in the compact connected abelian Lie group `Circle` (which fails only `SimplyConnectedSpace`), `⊥` is a discrete uniform lattice and unipotent Zariski dense (as torsion is dense in `Circle` while `U_n(ℝ)` is torsion-free), yet `H = ⊥` is a proper closed connected subgroup containing `⊥`.
- `PaperLib.GroupTheory.Nilpotent.rat_multiplicativeReal_isCocompact_and_not_isLattice`: in `Multiplicative ℝ` (a simply connected nilpotent real Lie group), the rational subgroup `Γ_ℚ` (which fails only discreteness) is unipotent Zariski dense, cocompact, and lies in no proper closed connected subgroup, yet is neither a lattice nor a uniform lattice.

**Main definitions**

- `PaperLib.UpperUnitriangularGroup.evalCoord`: polynomial coordinate evaluation `R[U_n] → R` at a matrix `g : TauCeti.upperUnitriangularGroup (Fin n) R`.
- `PaperLib.GroupTheory.Nilpotent.IsUnipotentZariskiDense`: unipotent Zariski density predicate for subgroups of topological groups.
- `PaperLib.GroupTheory.Nilpotent.intSubgroupPi`: standard integer lattice `ℤ^d` inside `Multiplicative (Fin d → ℝ)`.

**Main results**

- `PaperLib.UpperUnitriangularGroup.evalCoord_def`, `PaperLib.UpperUnitriangularGroup.evalCoord_C`, `PaperLib.UpperUnitriangularGroup.evalCoord_X`, `PaperLib.UpperUnitriangularGroup.evalCoord_add`, `PaperLib.UpperUnitriangularGroup.evalCoord_mul`, `PaperLib.UpperUnitriangularGroup.evalCoord_zero`, `PaperLib.UpperUnitriangularGroup.evalCoord_one`, `PaperLib.UpperUnitriangularGroup.evalCoord_sub`, `PaperLib.UpperUnitriangularGroup.evalCoord_neg`, `PaperLib.UpperUnitriangularGroup.evalCoord_pow`, `PaperLib.UpperUnitriangularGroup.continuous_evalCoord`: ring-homomorphism and continuity API for coordinate evaluation on `U_n(R)`.
- `PaperLib.GroupTheory.Nilpotent.isUnipotentZariskiDense_def`, `PaperLib.GroupTheory.Nilpotent.isUnipotentZariskiDense_iff`, `PaperLib.GroupTheory.Nilpotent.IsUnipotentZariskiDense.of_continuousMulEquiv`, `PaperLib.GroupTheory.Nilpotent.isUnipotentZariskiDense_congr`, `PaperLib.GroupTheory.Nilpotent.IsUnipotentZariskiDense.mono`, `PaperLib.GroupTheory.Nilpotent.IsUnipotentZariskiDense.top`, `PaperLib.GroupTheory.Nilpotent.IsUnipotentZariskiDense.of_dense`: permanence properties of unipotent Zariski density.
- `PaperLib.GroupTheory.Nilpotent.raghunathan_tfae_punit`: Raghunathan's equivalence on `PUnit`.
- `PaperLib.GroupTheory.Nilpotent.instIsFiniteDimRealLieGroupMultiplicativePi`, `PaperLib.GroupTheory.Nilpotent.intSubgroupPi_def`, `PaperLib.GroupTheory.Nilpotent.mem_intSubgroupPi_iff`, `PaperLib.GroupTheory.Nilpotent.isUniformLattice_intSubgroupPi`, `PaperLib.GroupTheory.Nilpotent.isLattice_intSubgroupPi`, `PaperLib.GroupTheory.Nilpotent.isUnipotentZariskiDense_intSubgroupPi`, `PaperLib.GroupTheory.Nilpotent.noProperConnected_intSubgroupPi`, `PaperLib.GroupTheory.Nilpotent.raghunathan_tfae_multiplicative_pi`, `PaperLib.GroupTheory.Nilpotent.raghunathan_witness_multiplicative_real`: Euclidean Lie-group structure, integer-lattice properties, and base-case equivalences.
- `PaperLib.GroupTheory.Nilpotent.circle_bot_isLattice_and_not_noProperConnected`, `PaperLib.GroupTheory.Nilpotent.rat_multiplicativeReal_isCocompact_and_not_isLattice`: hypothesis-sharpness counterexamples on `Circle` and `ℚ ≤ Multiplicative ℝ`.

**Sources**: Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1--3*; [Bourbaki 2007](https://doi.org/10.1007/978-3-540-34486-5), *Topologie Générale. Chapitres 5 à 10*; [Hilgert & Neeb 2012](https://doi.org/10.1007/978-0-387-84794-8), *Structure and Geometry of Lie Groups*


