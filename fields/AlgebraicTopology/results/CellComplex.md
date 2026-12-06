# Cell Complex

Area `PaperLib.AlgebraicTopology.CellComplex` of DeepMind's PaperLib: 12 modules, 154 public theorems, 147 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CombinatorialComplex` | 21 | Combinatorial Two-Complexes and the Tower Theorem |
| `CombinatorialTower` | 6 | Combinatorial Twisted $H_2$-Nonvanishing via Finite Towers |
| `D2Complex/Basic` | 14 | Equivariant Cellular Chains, Cochains, and Wall's D2 Complexes |
| `D2Complex/Dyer` | 18 | Dyer's Single-3-Cell Attachment Construction |
| `D2Complex/MultiCell` | 15 | Multi-Cell 3-Cell Attachment Construction for Wall's D2 Complexes |
| `D2Complex/PresentationBridge` | 12 | Presentation 2-Complexes and Equivariant Cellular Chain Comparison with Relation Modules |
| `D2Complex/TwistedH2` | 11 | Rank-One Character Local Systems and Twisted $H_2$-Nonvanishing for Finite $2$-Complexes |
| `EssentialMap` | 27 | Projective Boundary Truncation, Cohomological Dimension Bounds, and Essential Maps |
| `PresentationModel` | 5 | Presentation-Complex Reduction for Twisted $H_2$-Nonvanishing on Finite $2$-Complexes |
| `PresentationTwistedH2` | 3 | Twisted Second Homology of Presentation Complexes and Fox Matrix Kernels |
| `TwistedFoxLoops` | 19 | Circle Homology and Fox Loop Chains on Presentation Complexes |
| `TwistedH2Nonvanishing` | 3 | Twisted $H_2$-Nonvanishing for Finite $2$-Complexes |

### Combinatorial Two-Complexes and the Tower Theorem

`PaperLib.AlgebraicTopology.CellComplex.CombinatorialComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CellComplex/CombinatorialComplex.lean) · 21 public theorems · 21 definitions · 1,299 lines

This module develops a finite combinatorial framework for $2$-complexes equipped with multiplicative $1$-cocycles, twisted Fox walk evaluations, and twisted cellular differentials over commutative rings, culminating in the combinatorial tower theorem `AlgebraicTopology.not_injective_twistedD2_of_tower`.

**Main declarations**

- `AlgebraicTopology.stepSrc`, `AlgebraicTopology.stepTgt`, `AlgebraicTopology.IsWalkFromTo`, `AlgebraicTopology.Comb2Complex`, `AlgebraicTopology.Comb2Complex.IsConnected`, `AlgebraicTopology.Comb2Complex.Hom`, `AlgebraicTopology.Comb2Complex.IsCohomologicallyTrivial`: oriented walks and morphisms of combinatorial $2$-complexes.
- `AlgebraicTopology.walkSum`, `AlgebraicTopology.walkProd`, `AlgebraicTopology.walkFox`, `AlgebraicTopology.twistedD1`, `AlgebraicTopology.twistedD2`, `AlgebraicTopology.twistedD1_twistedD2`: additive and multiplicative walk evaluations, twisted Fox walk vectors, twisted cellular differentials, and the chain identity $d_1 \circ d_2 = 0$.
- `AlgebraicTopology.not_injective_twistedD2_of_isCohomologicallyTrivial`, `AlgebraicTopology.not_injective_twistedD2_of_tower`: base case for finite connected cohomologically trivial $2$-complexes and the finite infinite-cyclic-cover tower induction.

**Literature-linked results**

- *theorem, close match* — Chain complex identity `∂₁^ρ ∘ ∂₂^ρ = 0` and combinatorial tower criterion forcing nontrivial kernel of `∂₂^ρ`. (3 declarations; Fox 1953; Davis & Kirk 2001)

**Sources**: [Fox 1953](https://doi.org/10.2307/1969736), *Free Differential Calculus. I: Derivation in the Free Group Ring*; Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*; [Johnson 2003](https://doi.org/10.1017/cbo9780511550256), *Stable Modules and the D(2)-Problem*


### Combinatorial Twisted $H_2$-Nonvanishing via Finite Towers

`PaperLib.AlgebraicTopology.CellComplex.CombinatorialTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CellComplex/CombinatorialTower.lean) · 6 public theorems · 33 definitions · 846 lines

Application of the finite combinatorial tower theorem (`AlgebraicTopology.CombinatorialComplex`) to presentation $2$-complexes via Cayley-tree quotients and Fox-matrix evaluation.

**Main declarations**

- `AlgebraicTopology.charEvalRingHom`, `AlgebraicTopology.charEvalRingHom_def`, `AlgebraicTopology.charEvalRingHom_single`, `AlgebraicTopology.charEvalRingHom_of`, `AlgebraicTopology.presentationComb2Complex`, `AlgebraicTopology.charCocycle`.
- `AlgebraicTopology.exists_ne_zero_foxEval_kernel_of_isOfFinOrder`.
- `AlgebraicTopology.exists_foxEval_kernel_unit_sq_sign`, `AlgebraicTopology.foxEval_kernel_trivial_unit`.

**Literature-linked results**

- *theorem, close match* — Existence of nontrivial Fox-matrix kernel vectors for multiplicative characters nontrivial on a finite-order group element. (2 declarations; Fox 1953; Lyndon & Schupp 1977)

**Sources**: [Fox 1953](https://doi.org/10.2307/1969736), *Free Differential Calculus. I: Derivation in the Free Group Ring*; Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*


### Equivariant Cellular Chains, Cochains, and Wall's D2 Complexes

`PaperLib.AlgebraicTopology.CellComplex.D2Complex.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CellComplex/D2Complex/Basic.lean) · 14 public theorems · 13 definitions · 1,211 lines

This module develops the equivariant cellular chain and cochain complexes of the universal cover of a path-connected finite-dimensional Hausdorff CW complex and formalizes Wall's D2 complex condition together with its split-injectivity characterization and concrete $3$-dimensional separating witnesses.

**Main declarations**

- `TauCeti.universalCoverCellularChainComplexRep`, `TauCeti.universalCoverCellularChainComplexRep_def`, `TauCeti.universalCoverCellularChainComplexRep_X`, `TauCeti.universalCoverCellularChainComplexRep_d`, `TauCeti.isZero_universalCoverCellularChainComplexRep_X_of_isEmpty`, `TauCeti.universalCoverCellularSingularHomologyIso`, `TauCeti.universalCoverCellularChainComplexRepBasepointIso`: equivariant cellular chains of the universal cover in `Rep R (FundamentalGroup X x₀)`, cellular–singular comparison, and basepoint-change isomorphism along a path.
- `TauCeti.equivariantCellularCochainComplex`, `TauCeti.equivariantCellularCochainComplex_def`, `TauCeti.equivariantCellularCohomology`, `TauCeti.equivariantCellularCohomology_def`: equivariant cellular cochains $\mathrm{Hom}_{R[\pi_1(X, x_0)]}(C_*(\widetilde X), M)$ and equivariant cellular cohomology $H^n(X; M)$.
- `TauCeti.IsD2Complex`, `TauCeti.isD2Complex_iff`, `TauCeti.universalCover_d_three_two_isSplitMono_iff`, `TauCeti.d2_vanishing_of_basepoint`, `TauCeti.isD2Complex_iff_isSplitMono`, `TauCeti.isD2Complex_of_isEmpty_cell_three`: Wall's D2 complex condition, basepoint independence, equivalence with split injectivity of $\partial_3 : C_3(\widetilde X; \mathbb{Z}) \to C_2(\widetilde X; \mathbb{Z})$ over $\mathbb{Z}[\pi_1(X)]$, and the fact that every finite path-connected $2$-complex is a D2 complex.
- `TauCeti.exists_nontrivial_threeDimensional_d2Complex`, `TauCeti.exists_nontrivial_threeComplex_not_isD2Complex`: concrete `[Nontrivial]` $3$-dimensional positive and negative witnesses for `TauCeti.IsD2Complex` via the cell attachments $S^2 \cup_{\mathrm{id}} D^3$ and $S^2 \cup_{\mathrm{const}} D^3$.

**Literature-linked results**

- *theorem, exact match* — Split-monomorphism characterization of Wall's `D(2)` condition for finite 3-dimensional CW complexes. (3 declarations; Wall 1965; Johnson 2003)

**Sources**: [Wall 1965](https://doi.org/10.2307/1970382), *Finiteness Conditions for CW-Complexes*; [Johnson 2003](https://doi.org/10.1017/cbo9780511550256), *Stable Modules and the D(2)-Problem*; [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*; Hatcher 2002, *Algebraic topology*


### Dyer's Single-3-Cell Attachment Construction

`PaperLib.AlgebraicTopology.CellComplex.D2Complex.Dyer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CellComplex/D2Complex/Dyer.lean) · 18 public theorems · 13 definitions · 1,465 lines

This module formalizes Dyer's single-$3$-cell attachment construction (`[Ha00, Theorem 3.5]`) and the Euler-characteristic obstruction to homotopy equivalence with a finite $2$-complex.

**Main declarations**

- `TauCeti.dyerAttachingMapLift`, `TauCeti.dyerAttachingMap`, `TauCeti.dyerThreeComplex`, `TauCeti.dyerThreeComplex_def`, `TauCeti.dyerIncl`: the lifted sphere map $\widetilde\varphi : S^2 \to \widetilde Y$, its projection $\varphi : S^2 \to Y$, the single-$3$-cell attachment $Y \cup_\varphi D^3$, and the canonical inclusion $Y \hookrightarrow X$.
- `TauCeti.cwComplexDyerThreeComplex`, `TauCeti.finite_cwComplexDyerThreeComplex`, `TauCeti.pathConnectedSpace_dyerThreeComplex`, `TauCeti.isEmpty_cell_dyerThreeComplex_of_four_le`, `TauCeti.card_cell_dyerThreeComplex_of_lt_three`, `TauCeti.card_cell_dyerThreeComplex_three`: CW structure, finiteness, path-connectedness, dimension bound $\le 3$, and exact cell counts of `TauCeti.dyerThreeComplex`.
- `TauCeti.dyerFundamentalGroupMulEquiv`, `TauCeti.cwEulerChar_dyerThreeComplex`, `TauCeti.isD2Complex_dyerThreeComplex`: fundamental group isomorphism, Euler characteristic drop $\chi(X) = \chi(Y) - 1$, and Wall D2 complex property.
- `TauCeti.freePUnitIsoLeftRegular`, `TauCeti.dyerFreePUnitHom`, `TauCeti.dyerFreePUnitHom_def`, `TauCeti.dyerFreePUnitHom_apply_single`, `TauCeti.dyerFreePUnitHom_comp_d_eq_zero`, `TauCeti.isSplitMono_dyerFreePUnitHom`, `TauCeti.exists_dyerThreeComplex_of_splitTwoCycle`, `TauCeti.exists_dyerThreeComplex_of_leftRegular`: convenience bridges from a cellular $2$-cycle with a splitting functional $s : C_2(\widetilde Y) \to \mathbb{Z}[\pi_1(Y, y_0)]$ or a split monomorphism $\mathbb{Z}[\pi_1(Y, y_0)] \to C_2(\widetilde Y)$ to Dyer's D2 $3$-complex.
- `TauCeti.isEmpty_homotopyEquiv_twoComplex_of_cwEulerChar_lt`: Euler-characteristic obstruction to homotopy equivalence with any finite Hausdorff $2$-complex.

**Literature-linked results**

- *theorem, exact match* — Euler characteristic shift and Wall `D(2)`-complex property of Dyer's 3-cell attachment. (3 declarations; Dyer 1976; Johnson 2003)

**Sources**: [Dyer 1976](https://doi.org/10.1016/0022-4049(76)90053-0), *Homotopy classification of (π,m)-complexes*; [Wall 1965](https://doi.org/10.2307/1970382), *Finiteness Conditions for CW-Complexes*; [Johnson 2003](https://doi.org/10.1017/cbo9780511550256), *Stable Modules and the D(2)-Problem*


### Multi-Cell 3-Cell Attachment Construction for Wall's D2 Complexes

`PaperLib.AlgebraicTopology.CellComplex.D2Complex.MultiCell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CellComplex/D2Complex/MultiCell.lean) · 15 public theorems · 12 definitions · 1,354 lines

This module generalizes Dyer's single-$3$-cell attachment (`PaperLib.AlgebraicTopology. CellComplex.D2Complex.Dyer`) to simultaneously attaching an arbitrary finite family of $3$-cells indexed by a type $\iota$ to a finite path-connected Hausdorff $2$-dimensional CW complex $Y$.

**Main declarations**

- `AlgebraicTopology.multiDyerAttachingMapLift`, `AlgebraicTopology.multiDyerAttachingMap`, `AlgebraicTopology.multiDyerThreeComplex`, `AlgebraicTopology.multiDyerThreeComplex_def`, `AlgebraicTopology.multiDyerIncl`: the lifted sphere maps $\widetilde\varphi_i : S^2 \to \widetilde Y$, their projections $\varphi_i : S^2 \to Y$, the simultaneous $3$-cell attachment, and the canonical inclusion $Y \hookrightarrow X$.
- `AlgebraicTopology.cwComplexMultiDyerThreeComplex`, `AlgebraicTopology.finite_cwComplexMultiDyerThreeComplex`, `AlgebraicTopology.pathConnectedSpace_multiDyerThreeComplex`, `AlgebraicTopology.isEmpty_cell_multiDyerThreeComplex_of_four_le`, `AlgebraicTopology.card_cell_multiDyerThreeComplex_of_lt_three`, `AlgebraicTopology.card_cell_multiDyerThreeComplex_three`: CW structure, finiteness, path-connectedness, dimension bound $\le 3$, and exact cell counts.
- `AlgebraicTopology.multiDyerFundamentalGroupMulEquiv`, `AlgebraicTopology.cwEulerChar_multiDyerThreeComplex`, `AlgebraicTopology.isD2Complex_multiDyerThreeComplex`: fundamental group isomorphism, Euler characteristic $\chi(X) = \chi(Y) - |\iota|$, and Wall D2 complex property.
- `AlgebraicTopology.multiDyerFreeHom`, `AlgebraicTopology.multiDyerFreeHom_def`, `AlgebraicTopology.multiDyerFreeHom_apply_single`, `AlgebraicTopology.multiDyerFreeHom_comp_d_eq_zero`, `AlgebraicTopology.isSplitMono_multiDyerFreeHom`, `AlgebraicTopology.exists_multiDyerThreeComplex_of_splitTwoCycles`: convenience bridges from a family of cellular $2$-cycles with a $\mathbb{Z}[\pi_1(Y, y_0)]$-linear splitting retraction $s : C_2(\widetilde Y) \to \mathbb{Z}[\pi_1(Y, y_0)]^{\oplus \iota}$.
- `AlgebraicTopology.exists_nontrivial_multiDyerThreeComplex_empty`: concrete `[Nontrivial]` witness attaching an empty family of $3$-cells to $S^1$.

**Literature-linked results**

- *theorem, close match* — Multi-cell generalization of Dyer's 3-cell attachment producing finite 3-dimensional `D(2)`-complexes realizing split free submodules of `π₂`. (3 declarations; Dyer 1976; Johnson 2003)

**Sources**: [Dyer 1976](https://doi.org/10.1016/0022-4049(76)90053-0), *Homotopy classification of (π,m)-complexes*; [Johnson 2003](https://doi.org/10.1017/cbo9780511550256), *Stable Modules and the D(2)-Problem*; [Wall 1965](https://doi.org/10.2307/1970382), *Finiteness Conditions for CW-Complexes*


### Presentation 2-Complexes and Equivariant Cellular Chain Comparison with Relation Modules

`PaperLib.AlgebraicTopology.CellComplex.D2Complex.PresentationBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CellComplex/D2Complex/PresentationBridge.lean) · 12 public theorems · 15 definitions · 1,315 lines

This module develops reusable infrastructure connecting the cellular $2$-complex `TauCeti.PresentationComplex R` of a group presentation $\langle S \mid R \rangle$ and the equivariant cellular chain complex $C_*(\widetilde Y; \mathbb{Z})$ of its universal cover to the algebraic relation module `PresentedGroup.RelationAbelianization R`:

1. **Cell counts, finiteness, and Euler characteristic**: for any finite generating alphabet `S` and finite relator set `R : Set (FreeGroup S)`, `TauCeti.PresentationComplex R` is a finite $2$-dimensional CW complex with $1$ $0$-cell, `Nat.card S` $1$-cells, `R.ncard` $2$-cells, and CW Euler characteristic $1 - |S| + |R|$.
2. **Canonical lifted $2$-cells and equivariant free basis of $C_2(\widetilde Y; \mathbb{Z})$**: each relator $r \in R$ lifts canonically to a $2$-cell in the universal cover, yielding an equivariant free basis `AlgebraicTopology.presentationTwoCellBasisElem R r` of `(TauCeti.universalCoverCellularChainComplexRep (TauCeti.PresentationComplex R) (TauCeti.PresentationComplex.basepoint R) ℤ).X 2` over $\mathbb{Z}[\pi_1(Y, y_0)]$, and a canonical `Rep` isomorphism `AlgebraicTopology.presentationC2IsoFree R` onto `Rep.free ℤ (FundamentalGroup (PresentationComplex R) (basepoint R)) R`.
3. **Equivariant comparison from $R_{\mathrm{ab}}$ to $C_1(\widetilde Y; \mathbb{Z})$**: lifting nullhomotopic relator loops from the $1$-skeleton into the universal cover induces a $\mathbb{Z}[G]$-equivariant additive homomorphism `AlgebraicTopology.presentationRelAbToC1 R` and a universal sign $\varepsilon_0 \in \{\pm 1\}$ (`AlgebraicTopology.exists_presentationBoundarySign`) such that for every presentation $(S, R)$ and every $r \in R$, $$\partial_2(\hat e_r) = \varepsilon_0 \cdot \iota_R([r]).$$ In particular, any $\mathbb{Z}[G]$-linear relation among relator classes $[r]$ in `PresentedGroup.RelationAbelianization R` lifts directly to a cellular $2$-cycle in $\ker(\partial_2) \subseteq C_2(\widetilde Y; \mathbb{Z})$.

**Main declarations**

- `AlgebraicTopology.card_cell_presentationComplex_zero`, `AlgebraicTopology.card_cell_presentationComplex_one`, `AlgebraicTopology.card_cell_presentationComplex_two`, `AlgebraicTopology.finite_cwComplex_presentationComplex`, `AlgebraicTopology.cwEulerChar_presentationComplex`: cell counts, finiteness, and Euler characteristic formula $1 - |S| + |R|$ for finite presentation $2$-complexes.
- `AlgebraicTopology.presentationC2IsoFree`, `AlgebraicTopology.presentationTwoCellBasisElem`, `AlgebraicTopology.presentationTwoCellBasisElem_def`, `AlgebraicTopology.presentationC2IsoFree_hom_presentationTwoCellBasisElem`, `AlgebraicTopology.presentationC2IsoFree_inv_single`: equivariant isomorphism between $C_2(\widetilde Y; \mathbb{Z})$ and `Rep.free ℤ (π₁(Y, y₀)) R`, and the canonical basis element for each relator $r \in R$.
- `AlgebraicTopology.presentationRelAbToC1`, `AlgebraicTopology.presentationRelAbToC1_smul_alg`, `AlgebraicTopology.exists_presentationBoundarySign`, `AlgebraicTopology.presentationBoundary_linearCombination_eq_zero`: equivariant homomorphism $R_{\mathrm{ab}} \to C_1(\widetilde Y; \mathbb{Z})$, universal orientation sign comparing $\partial_2$ with $\iota_R$, and the cellular $2$-cycle criterion from relation-module identities.
- `AlgebraicTopology.exists_nontrivial_presentationComplex_cwEulerChar`: concrete `[Nontrivial]` witness on the torus presentation $\langle a, b \mid [a, b] \rangle$ ($\chi = 0$).

**Literature-linked results**

- *theorem, close match* — Identification of equivariant cellular 2-chains of a presentation 2-complex with the free `ℤ[G]`-module on relators and its `ℤ[G]`-equivariant boundary map from the relation module. (4 declarations; Gruenberg 1976; Lyndon 1950; Johnson 2003)

**Sources**: [Gruenberg 1976](https://doi.org/10.1090/cbms/025), *Relation Modules of Finite Groups*; [Lyndon 1950](https://doi.org/10.2307/1969440), *Cohomology Theory of Groups with a Single Defining Relation*; Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Johnson 2003](https://doi.org/10.1017/cbo9780511550256), *Stable Modules and the D(2)-Problem*


### Rank-One Character Local Systems and Twisted $H_2$-Nonvanishing for Finite $2$-Complexes

`PaperLib.AlgebraicTopology.CellComplex.D2Complex.TwistedH2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CellComplex/D2Complex/TwistedH2.lean) · 11 public theorems · 3 definitions · 367 lines

This module defines the canonical rank-one representation `PaperLib.characterRep` associated to a multiplicative character $\rho : G \to R^\times$, the object-wise twisted $H_2$-nonvanishing predicate `PaperLib.HasTwistedH2Nonvanishing`, and proves unconditionally under standard Lean axioms that for every finite path-connected Hausdorff $2$-dimensional CW complex $Z$ with basepoint $z_0$ and every complex character $\rho : \pi_1(Z, z_0) \to \mathbb{C}^\times$ nontrivial on a finite-order element of $\pi_1(Z, z_0)$, the second twisted singular homology $H_2(Z; \mathbb{C}_\rho)$ is nonzero (`PaperLib.hasTwistedH2Nonvanishing_of_finite_twoComplex` and `PaperLib.not_isZero_twistedHomology_two_of_finite_twoComplex`).

**Main declarations**

- `PaperLib.characterRep`, `PaperLib.characterRep_def`, `PaperLib.characterRep_apply`, `PaperLib.characterRep_one`, `PaperLib.characterRep_comp`: rank-one representation on $R$ associated to a character $\rho : G \to R^\times$.
- `PaperLib.HasTwistedH2Nonvanishing`, `PaperLib.hasTwistedH2Nonvanishing_def`, `PaperLib.hasTwistedH2Nonvanishing_of_torsionFree`, `PaperLib.hasTwistedH2Nonvanishing_of_simplyConnected`: object-wise twisted $H_2$-nonvanishing predicate and unconditional sufficiency for torsion-free and simply connected spaces.
- `PaperLib.hasTwistedH2Nonvanishing_of_finite_twoComplex`, `PaperLib.not_isZero_twistedHomology_two_of_finite_twoComplex`: unconditional twisted $H_2$-nonvanishing theorems for finite path-connected Hausdorff $2$-complexes.
- `PaperLib.exists_nontrivial_hasTwistedH2Nonvanishing`, `PaperLib.exists_nontrivial_not_hasTwistedH2Nonvanishing`: separating `[Nontrivial]` positive and negative witnesses ($S^2$ and $B(\mathbb{Z}/2)$).

**Literature-linked results**

- *theorem, close match* — Unconditional nonvanishing of twisted `H₂(Z; ℂ_ρ)` for finite path-connected Hausdorff 2-complexes at characters nontrivial on a finite-order element of `π₁(Z)`. (2 declarations; Davis & Kirk 2001; Fox 1953)

**Sources**: [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*; [Johnson 2003](https://doi.org/10.1017/cbo9780511550256), *Stable Modules and the D(2)-Problem*; [Wall 1965](https://doi.org/10.2307/1970382), *Finiteness Conditions for CW-Complexes*; [Fox 1953](https://doi.org/10.2307/1969736), *Free Differential Calculus. I: Derivation in the Free Group Ring*


### Projective Boundary Truncation, Cohomological Dimension Bounds, and Essential Maps

`PaperLib.AlgebraicTopology.CellComplex.EssentialMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CellComplex/EssentialMap.lean) · 27 public theorems · 9 definitions · 1,430 lines

This module develops chain-homotopy truncation along projective boundary subobjects and its homological and geometric consequences for discrete cohomological dimension, aspherical cell decompositions, few-relator groups, essential maps into classifying spaces, and Morse critical point counts on closed manifolds.

**Main declarations**

- `ChainComplex.exists_homotopy_zero_gt_of_projective_image`, `ChainComplex.homologyMap_linearYonedaFunctor_eq_zero_of_projective_image`: if $f : C \to D$ is a chain map in an abelian category with $C_i$ projective and $D$ exact in degrees $\ge k$ ($k \ge 1$) and the boundary object $\mathrm{im}(\partial_k^C)$ is projective, then $f$ is chain homotopic to a chain map vanishing above degree $k$ and therefore induces zero on $H^d(\mathrm{Hom}(-, V))$ for all $d > k$.
- `Rep.hasCohomologicalDimensionLE_of_projective_image`, `Rep.cohomologicalDimension_le_of_projective_image`: a projective resolution $P_* \to k$ of the trivial $G$-representation with $\mathrm{im}(\partial_k^P)$ projective ($k \ge 1$) bounds $\mathrm{cd}_k(G) \le k$.
- `Rep.HasBoundedSubmoduleProjectivity`, `Rep.hasBoundedSubmoduleProjectivity_def`, `Rep.hasBoundedSubmoduleProjectivity_iff`, `Rep.hasBoundedSubmoduleProjectivity_of_field_iff`, `Rep.exists_nontrivial_hasBoundedSubmoduleProjectivity`, `Rep.exists_nontrivial_not_hasBoundedSubmoduleProjectivity`: bounded-generator projectivity predicate under the $R$-torsion-free quotient condition $(\star)$, field specialization, and separating `[Nontrivial]` positive and negative witnesses.
- `Rep.noZeroSMulDivisors_cokernel_resolution_d`, `Rep.noZeroSMulDivisors_free_V`, `Rep.cohomologicalDimension_le_of_resolution_free_card_le`, `Rep.lt_card_resolution_basis_of_lt_cohomologicalDimension`, `TauCeti.cellularChainComplexRepXIsoFree`, `TauCeti.cohomologicalDimension_le_of_isAspherical_card_cell_le`, `TauCeti.lt_card_cell_of_isAspherical_of_lt_cohomologicalDimension`, `TauCeti.lt_natCard_cell_of_isAspherical_of_lt_cohomologicalDimension`, `TauCeti.cohomologicalDimension_presentedGroup_le_two`: cohomological dimension upper bounds, aspherical CW cell-count lower bounds in degrees $0 < k < \mathrm{cd}_R(G)$, and the $\le 2$ cohomological dimension bound for $n$-relator presented groups.
- `TauCeti.pullbackMulAction`, `TauCeti.isQuotientCoveringMap_pullback_fst`, `TauCeti.baseMapOfUnivHom`, `TauCeti.isCellular_pullback_snd`, `TauCeti.pullbackCellularChainMapRep`, `TauCeti.IsDEssentialCellularMap`, `TauCeti.isDEssentialCellularMap_def`, `TauCeti.isDEssentialCellularMap_iff`, `TauCeti.lt_card_cell_of_isDEssentialCellularMap`, `TauCeti.cellularCochainComplexIsoLinearYonedaTrivial`, `TauCeti.cellularCochainComplexMap_comp_isoLinearYonedaTrivial`, `TauCeti.lt_card_cell_of_singularCohomologyMap_ne_zero`, `TauCeti.lt_card_cell_of_singularHomologyMap_ne_zero`, `TauCeti.lt_card_cell_of_classifyingSpace_singularHomologyMap_ne_zero`, `TauCeti.IsMorse.lt_criticalCount_of_singularHomologyMap_ne_zero`: equivariant pullback cellular chain maps, $d$-essential maps with local coefficients, cell-count lower bounds in degrees $0 < k < d$, Kronecker duality from nonzero homology pushforward over a field, and Morse critical point lower bounds on compact boundaryless manifolds.

**Literature-linked results**

- *theorem, close match* — Cohomological-dimension truncation along projective boundary images and lower bounds on cell counts of aspherical complexes and spaces admitting essential maps to classifying spaces. (5 declarations; Wall 1965; Weibel 1994; Davis & Kirk 2001)
- *theorem, close match* — Morse critical-point lower bound induced by nonvanishing singular homology pushforward. (1 declaration; Milnor 1963)

**Sources**: [Wall 1965](https://doi.org/10.2307/1970382), *Finiteness Conditions for CW-Complexes*; [Johnson 2003](https://doi.org/10.1017/cbo9780511550256), *Stable Modules and the D(2)-Problem*; [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Milnor 1963](https://doi.org/10.1515/9781400881802), *Morse Theory*


### Presentation-Complex Reduction for Twisted $H_2$-Nonvanishing on Finite $2$-Complexes

`PaperLib.AlgebraicTopology.CellComplex.PresentationModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CellComplex/PresentationModel.lean) · 5 public theorems · 5 definitions · 1,199 lines

This module reduces twisted second singular homology nonvanishing over $\mathbb{C}$ on an arbitrary finite path-connected Hausdorff $2$-dimensional CW complex `Z` to a finite presentation $2$-complex `TauCeti.PresentationComplex R` without changing the fundamental group or rank-one character local systems:

1. **Finite connected $1$-complexes are homotopy equivalent to wedges of circles** (`AlgebraicTopology.exists_homotopyEquiv_wedgeCircles_of_finite_oneComplex`): iterating edge collapses along `1`-cells with distinct endpoints reduces any finite connected Hausdorff $1$-dimensional CW complex to a single-vertex finite $1$-complex, which is homeomorphic to a finite wedge of circles `WedgeSum fun _ : S ↦ (1 : Circle)`.
2. **Finite path-connected $2$-complexes are homotopy equivalent to loop-attached $2$-complexes** (`AlgebraicTopology.exists_homotopyEquiv_twoCellAttachment_of_finite_twoComplex`): replacing the $1$-skeleton `skeletonLT (@univ Z) 2` by a finite wedge of circles and homotoping each $2$-cell attaching map $\partial \mathbb{D}^2 \to W$ to a based loop representing an element $r_i$ of the free group `FreeGroup S` yields a homotopy equivalence $Z \simeq_h \mathrm{TwoCellAttachment}(\gamma_{r_i})$.
3. **Presentation-complex reduction for twisted $H_2$-nonvanishing** (`AlgebraicTopology.exists_finite_presentationComplex_twistedH2_reduction`): passing from the indexed $2$-cell attachment $Y$ to `Y₀ := TauCeti.PresentationComplex (Set.range r)` preserves $\pi_1$ (hence $H_0$ and $H_1$ with local coefficients) while removing only duplicate relator $2$-cells, giving $\chi(Y_0) \le \chi(Y)$ and hence $\dim_{\mathbb{C}} H_2(Y_0; \mathbb{C}_{\rho \circ e^{-1}}) \le \dim_{\mathbb{C}} H_2(Z; \mathbb{C}_\rho)$.

**Main declarations**

- `AlgebraicTopology.exists_homotopyEquiv_wedgeCircles_of_finite_oneComplex`: every finite connected Hausdorff $1$-dimensional CW complex is homotopy equivalent to a finite wedge of circles.
- `AlgebraicTopology.exists_homotopyEquiv_twoCellAttachment_of_finite_twoComplex`: every finite path-connected Hausdorff $2$-dimensional CW complex is homotopy equivalent to a `2`-cell attachment on a finite wedge of circles along `PresentationComplex.attachingLoop` words.
- `AlgebraicTopology.exists_finite_presentationComplex_twistedH2_reduction`: reduction of twisted $H_2$-nonvanishing over $\mathbb{C}$ from arbitrary finite path-connected Hausdorff $2$-complexes to finite presentation $2$-complexes.
- `AlgebraicTopology.exists_nontrivial_sphereOne_homotopyEquiv_wedgeCircles`, `AlgebraicTopology.exists_nontrivial_twoComplex_twistedH2_nonvanishing_witness`: concrete `[Nontrivial]` witnesses on the $1$-sphere and the $1$-vertex $2$-complex model of $S^2$.

**Literature-linked results**

- *theorem, exact match* — Spanning-tree collapse reducing any finite connected 1-complex to a wedge of circles and any finite connected 2-complex to a presentation 2-complex. (3 declarations; Hatcher 2002; Lyndon & Schupp 1977)

**Sources**: Hatcher 2002, *Algebraic topology*; Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*


### Twisted Second Homology of Presentation Complexes and Fox Matrix Kernels

`PaperLib.AlgebraicTopology.CellComplex.PresentationTwistedH2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CellComplex/PresentationTwistedH2.lean) · 3 public theorems · 9 definitions · 1,153 lines

This module connects the second twisted singular homology $H_2(\mathrm{PresentationComplex}\ R; \mathbb{C}_\rho)$ of a finite presentation $2$-complex `Y = TauCeti.PresentationComplex R` to the kernel of the evaluated Fox matrix from `PaperLib.GroupTheory.Quotient.BlanchfieldLyndon`, building on the circle homology and Fox loop chains constructed in `PaperLib.AlgebraicTopology.CellComplex.TwistedFoxLoops`.

**Main declarations**

- `AlgebraicTopology.not_isZero_twistedHomology_two_presentationComplex_of_exists_foxKernel`: nonvanishing of $H_2(\mathrm{PresentationComplex}\ R; \mathbb{C}_\rho)$ from a nonzero vector in the kernel of the evaluated Fox matrix.
- `AlgebraicTopology.not_isZero_twistedHomology_two_presentationComplex_zmodTwo`, `AlgebraicTopology.not_isZero_twistedHomology_two_presentationComplex_zmodThree`: concrete nonvanishing witnesses on $\langle x \mid x^2 \rangle$ and $\langle x \mid x^3 \rangle$.

**Literature-linked results**

- *theorem, close match* — Twisted `H₂`-nonvanishing criterion for presentation 2-complexes via the evaluated Fox matrix kernel, with `ℤ/2` and `ℤ/3` witnesses. (3 declarations; Fox 1953; Davis & Kirk 2001)

**Sources**: [Fox 1953](https://doi.org/10.2307/1969736), *Free Differential Calculus. I: Derivation in the Free Group Ring*; [Lyndon 1950](https://doi.org/10.2307/1969440), *Cohomology Theory of Groups with a Single Defining Relation*; [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*


### Circle Homology and Fox Loop Chains on Presentation Complexes

`PaperLib.AlgebraicTopology.CellComplex.TwistedFoxLoops` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CellComplex/TwistedFoxLoops.lean) · 19 public theorems · 14 definitions · 913 lines

This module constructs the twisted presentation character, the fundamental generator of $H_1(S^1; \mathbb{C})$, and the relative cellular $1$-chains on the $1$-skeleton (`skeletonObj univ 2`) of `TauCeti.PresentationComplex R` representing loops and Fox derivatives.

**Main declarations**

- `AlgebraicTopology.presentationTwistedChar`, `AlgebraicTopology.presentationTwistedChar_apply`, `AlgebraicTopology.presentationTwistedChar_ne_one_iff`: dualized character `PresentedGroup R →* ℂˣ` paired with `ρ` under the Fox cocycle identity.
- `AlgebraicTopology.circleExpClass`, `AlgebraicTopology.circleExpClass_eq`, `AlgebraicTopology.circleExpClass_ne_zero`, `AlgebraicTopology.exists_eq_smul_circleExpClass`: nonvanishing generator of $H_1(S^1; \mathbb{C})$ represented by `Circle.expLoop`.
- `AlgebraicTopology.presLocalSystem`, `AlgebraicTopology.presLocalSystem_eq`, `AlgebraicTopology.presUnivLocalSystem`, `AlgebraicTopology.presUnivLocalSystem_eq`, `AlgebraicTopology.baseSkel`, `AlgebraicTopology.baseSkel_coe`, `AlgebraicTopology.skelLoop`, `AlgebraicTopology.coe_skelLoop_apply`, `AlgebraicTopology.skelTwoLocalSystem`, `AlgebraicTopology.skelTwoLocalSystem_eq`, `AlgebraicTopology.skelTwoLocalSystem_obj`, `AlgebraicTopology.skelTwoLocalSystem_map_skelLoop`: local coefficient system on `PresentationComplex R`, its restriction to the $1$-skeleton (`skeletonObj univ 2`), and monodromy along attaching word loops.
- `AlgebraicTopology.loopAbsChain`, `AlgebraicTopology.loopAbsChain_eq`, `AlgebraicTopology.loopChain`, `AlgebraicTopology.loopChain_eq`, `AlgebraicTopology.loopChain_d_eq_zero`, `AlgebraicTopology.relLoopClass`, `AlgebraicTopology.relLoopClass_eq`, `AlgebraicTopology.relLoopClass_add`, `AlgebraicTopology.relLoopClass_smul`, `AlgebraicTopology.sum_smul_relLoopClass_relator_eq_zero`: relative $1$-cycle classes of based loops in $H_1(Y_R^{(1)}, Y_R^{(0)}; L_1)$ (via `skeletonPair univ 1`, where $Y_R^{(0)} = \{y_0\}$ is `skeletonObj univ 1` and $L_1$ is the restriction of $L_\rho^{\mathrm{univ}}$ to $Y_R^{(1)}$) and the Fox kernel vanishing identity for relator sums.

**Sources**: [Fox 1953](https://doi.org/10.2307/1969736), *Free Differential Calculus. I: Derivation in the Free Group Ring*; [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*; Hatcher 2002, *Algebraic topology*


### Twisted $H_2$-Nonvanishing for Finite $2$-Complexes

`PaperLib.AlgebraicTopology.CellComplex.TwistedH2Nonvanishing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/CellComplex/TwistedH2Nonvanishing.lean) · 3 public theorems · 0 definitions · 205 lines

This module exports the unconditional twisted $H_2$-nonvanishing theorem (`PaperLib.hasTwistedH2Nonvanishing_of_finite_twoComplex`) for finite path-connected Hausdorff $2$-dimensional CW complexes under standard Lean axioms, together with concrete `[Nontrivial]` positive and sharpness witnesses on presentation $2$-complexes.

**Main declarations**

- `PaperLib.twistedH2NonvanishingForFiniteTwoComplexes`: unconditional twisted $H_2$-nonvanishing theorem for finite path-connected Hausdorff $2$-complexes.
- `PaperLib.exists_nontrivial_finite_twoComplex_hasTwistedH2Nonvanishing`: positive `[Nontrivial]` witness on the presentation $2$-complex of $\mathbb{Z}/2\mathbb{Z}$.
- `PaperLib.exists_nontrivial_finite_twoComplex_torsionFree_isZero_twistedH2`: sharpness witness on the $1$-complex presentation of $\mathbb{Z}$ (where $\pi_1(Z, z_0) \cong \mathbb{Z}$ is torsion-free) showing that removing the finite-order torsion hypothesis allows $H_2(Z; \mathbb{C}_\rho) = 0$ for a nontrivial character.

**Literature-linked results**

- *theorem, close match* — Nonvanishing of `H₂(Z; ℂ_ρ)` for finite 2-complexes at complex characters nontrivial on finite-order elements of `π₁(Z)`, with torsion-free sharpness witness. (3 declarations; Davis & Kirk 2001; Fox 1953)

**Sources**: [Fox 1953](https://doi.org/10.2307/1969736), *Free Differential Calculus. I: Derivation in the Free Group Ring*; [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*; Lyndon & Schupp 1977, *Combinatorial Group Theory*; [Johnson 2003](https://doi.org/10.1017/cbo9780511550256), *Stable Modules and the D(2)-Problem*


