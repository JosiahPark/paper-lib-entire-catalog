# Weighted Projective Line

Area `PaperLib.AlgebraicGeometry.WeightedProjectiveLine` of DeepMind's PaperLib: 16 modules, 630 public theorems, 173 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CanonicalAlgebra/Endomorphism` | 36 | Canonical Tilting Graded Module, Endomorphism Algebra, and Cartan Hom-Rank Bridge |
| `CanonicalAlgebra/Isomorphism` | 33 | Geigle–Lenzing Canonical Algebra Isomorphism, Explicit Bases, and Free Rank |
| `CanonicalAlgebra/Quiver` | 46 | Octopus Quiver and Ringel Canonical Algebra Presentation |
| `CartanMatrix/Coxeter` | 61 | Canonical Cartan Matrix, Euler Bilinear Form, and Coxeter Isometry |
| `CartanMatrix/Order` | 31 | Canonical Interval Poset and Order Isomorphism |
| `CoordinateAlgebra/Basic` | 48 | Geigle–Lenzing Coordinate Algebras: Quotient Presentation and Gradings |
| `CoordinateAlgebra/Basis` | 25 | Geigle–Lenzing Coordinate Algebras: Homogeneous Component Bases and Graded Ranks |
| `CoordinateAlgebra/Tower` | 17 | Geigle–Lenzing Coordinate Algebras: Monic Tower Presentation and Reduced Monomial Basis |
| `ProjectiveQuotient/GradedMod` | 30 | Abelian Category of $\mathbb{L}(\mathbf{p})$-Graded Modules and Line Bundles |
| `ProjectiveQuotient/SerreQuotient` | 23 | Artin–Zhang Serre Quotient Category and Torsion–Regular Separation |
| `StringGroup/Basic` | 60 | Geigle–Lenzing String Groups: Carrier, Universal Property, and Degrees |
| `StringGroup/NormalForm` | 57 | Geigle–Lenzing String Groups: Canonical Normal Form, Effective Order, and Canonical Interval |
| `StringGroup/Torsion` | 51 | Geigle–Lenzing String Groups: Torsion, Rank-One Splitting, and Weight-One Elimination |
| `Trichotomy/Basic` | 56 | Orbifold Euler Trichotomy: Predicates, Weight-One Normalization, and Star Cartan Bridge |
| `Trichotomy/Domestic` | 21 | Domestic Weight Sequences, Lagrange Sum-of-Squares, and ADE Classification |
| `Trichotomy/Tubular` | 35 | Tubular Weight Sequences, Affine Star Diagrams, and Exact Dualizing Torsion Order |

### Canonical Tilting Graded Module, Endomorphism Algebra, and Cartan Hom-Rank Bridge

`PaperLib.AlgebraicGeometry.WeightedProjectiveLine.CanonicalAlgebra.Endomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeightedProjectiveLine/CanonicalAlgebra/Endomorphism.lean) · 36 public theorems · 12 definitions · 505 lines

For a commutative ring `k`, weights `p : Fin (n + 2) → ℕ`, and parameters `lam : Fin n → k`, we construct Geigle and Lenzing's canonical tilting graded module $T(\mathbf{p}, \boldsymbol{\lambda}) = \bigoplus_{u \in I_{\mathrm{can}}(\mathbf{p})} S(\mathbf{p}, \boldsymbol{\lambda})(u)$ in $\mathrm{Gr}_{\mathbb{L}(\mathbf{p})}(S(\mathbf{p}, \boldsymbol{\lambda}))$, its poset-triangular endomorphism $k$-algebra $\Lambda_{\mathrm{end}}(\mathbf{p}, \boldsymbol{\lambda})$ with elementary matrix units, diagonal idempotents, and component extraction, and the Cartan Hom-rank bridge identifying homogeneous Hom-space ranks with `canonicalCartanMatrix p`.

**Main declarations**

- `AlgebraicGeometry.WeightedCoordAlg.canonicalSummand`, `AlgebraicGeometry.WeightedCoordAlg.canonicalTiltingObj`, `AlgebraicGeometry.WeightedCoordAlg.canonicalTiltingObjIsoInterval`
- `AlgebraicGeometry.WeightedCoordAlg.CanonicalEndAlg`, `AlgebraicGeometry.WeightedCoordAlg.canonicalEndElem`, `AlgebraicGeometry.WeightedCoordAlg.canonicalEndElemLinear`, `AlgebraicGeometry.WeightedCoordAlg.canonicalEndIdempotent`, `AlgebraicGeometry.WeightedCoordAlg.completeOrthogonalIdempotents_canonicalEndIdempotent`, `AlgebraicGeometry.WeightedCoordAlg.canonicalEndComponent`, `AlgebraicGeometry.WeightedCoordAlg.canonicalEndMatrixEquiv`, `AlgebraicGeometry.WeightedCoordAlg.coe_canonicalEndComponent_mul_of_pos`
- `AlgebraicGeometry.WeightedCoordAlg.cartanEntryNat`, `AlgebraicGeometry.WeightedCoordAlg.pieceSubBasis`, `AlgebraicGeometry.WeightedCoordAlg.finrank_piece_sub_eq_canonicalCartanMatrix`, `AlgebraicGeometry.WeightedCoordAlg.finrank_lineHom_eq_canonicalCartanMatrix`

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Simson & Skowroński 2007](https://doi.org/10.1017/cbo9780511619403), *Elements of the Representation Theory of Associative Algebras*; [Geigle & Lenzing 1987](https://doi.org/10.1007/bfb0078849), *A class of weighted projective curves arising in representation theory of finite dimensional algebras*; [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*


### Geigle–Lenzing Canonical Algebra Isomorphism, Explicit Bases, and Free Rank

`PaperLib.AlgebraicGeometry.WeightedProjectiveLine.CanonicalAlgebra.Isomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeightedProjectiveLine/CanonicalAlgebra/Isomorphism.lean) · 33 public theorems · 9 definitions · 640 lines

For a commutative ring `k`, positive weights `p : Fin (n + 2) → ℕ`, and parameters `lam : Fin n → k`, we construct the explicit finite free $k$-basis `canonicalEndBasis` of `WeightedCoordAlg.CanonicalEndAlg p lam` indexed by `CanonicalBasisIdx p`, lift the arrow assignment `arrowCanonicalEndElem` to the canonical $k$-algebra isomorphism `canonicalAlgEquiv : RingelCanonicalAlg k p lam ≃ₐ[k] WeightedCoordAlg.CanonicalEndAlg p lam`, transfer the basis to `RingelCanonicalAlg.basis`, establish the closed-form free rank formula `canonicalRank p = 4 + ∑ i, (p i - 1) * (p i + 4) / 2` together with the Cartan sum identity `sum_canonicalCartanMatrix`, and provide concrete `[Nontrivial]`, rank, and non-commutativity examples over `ℚ`.

**Main declarations**

- `AlgebraicGeometry.CanonicalBasisIdx`, `AlgebraicGeometry.WeightedCoordAlg.canonicalEndBasis`, `AlgebraicGeometry.WeightedCoordAlg.free_canonicalEndAlg`, `AlgebraicGeometry.WeightedCoordAlg.finite_canonicalEndAlg`, `AlgebraicGeometry.WeightedCoordAlg.nontrivial_canonicalEndAlg`
- `AlgebraicGeometry.arrow_gen_mem_piece`, `AlgebraicGeometry.arrowCanonicalEndElem`, `AlgebraicGeometry.pathCanonicalAlgHom`, `AlgebraicGeometry.canonicalAlgHom`, `AlgebraicGeometry.RingelCanonicalAlg.basisVec`, `AlgebraicGeometry.RingelCanonicalAlg.basis`, `AlgebraicGeometry.canonicalAlgHom_bijective`, `AlgebraicGeometry.canonicalAlgEquiv`
- `AlgebraicGeometry.canonicalRank`, `AlgebraicGeometry.card_canonicalBasisIdx`, `AlgebraicGeometry.sum_canonicalCartanMatrix`, `AlgebraicGeometry.RingelCanonicalAlg.finrank_eq`, `AlgebraicGeometry.RingelCanonicalAlg.nontrivial_of_pos`, `AlgebraicGeometry.WeightedCoordAlg.finrank_canonicalEndAlg`
- `AlgebraicGeometry.instNontrivialRingelOneOneRat`, `AlgebraicGeometry.instNontrivialRingelTwoTwoThreeRat`, `AlgebraicGeometry.finrank_ringelCanonicalAlg_one_one_rat`, `AlgebraicGeometry.finrank_ringelCanonicalAlg_two_two_three_rat`, `AlgebraicGeometry.exists_mul_ne_mul_ringelCanonicalAlg_one_one_rat`

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Simson & Skowroński 2007](https://doi.org/10.1017/cbo9780511619403), *Elements of the Representation Theory of Associative Algebras*; [Geigle & Lenzing 1987](https://doi.org/10.1007/bfb0078849), *A class of weighted projective curves arising in representation theory of finite dimensional algebras*; [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*


### Octopus Quiver and Ringel Canonical Algebra Presentation

`PaperLib.AlgebraicGeometry.WeightedProjectiveLine.CanonicalAlgebra.Quiver` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeightedProjectiveLine/CanonicalAlgebra/Quiver.lean) · 46 public theorems · 20 definitions · 568 lines

Flags: 1 formalization caveat

For a weight sequence `p : Fin t → ℕ`, we construct the acyclic octopus quiver $\Delta(\mathbf{p})$ (`OctopusQuiver p`) with unique source `zero`, unique sink `top`, and $t$ directed arms of lengths $p_i$, together with its bijection $\beta_{\mathbf{p}}$ onto the canonical interval $[0, \vec{c}] \subseteq \mathbb{L}(\mathbf{p})$, path classification, and Ringel's canonical bound-quiver $k$-algebra $\Lambda(\mathbf{p}, \boldsymbol{\lambda}) = k\Delta(\mathbf{p}) / J(\mathbf{p}, \boldsymbol{\lambda})$ (`RingelCanonicalAlg k p lam`) with its universal quotient property `RingelCanonicalAlg.lift`.

**Main declarations**

- `AlgebraicGeometry.OctopusQuiver`, `AlgebraicGeometry.OctopusQuiver.zero`, `AlgebraicGeometry.OctopusQuiver.arm`, `AlgebraicGeometry.OctopusQuiver.top`, `AlgebraicGeometry.OctopusQuiver.canonicalIndexEquiv`, `AlgebraicGeometry.OctopusQuiver.instNontrivial`, `AlgebraicGeometry.OctopusQuiver.vertexToStringGroup`, `AlgebraicGeometry.OctopusQuiver.vertexIntervalEquiv`, `AlgebraicGeometry.OctopusQuiver.armVertex`, `AlgebraicGeometry.OctopusQuiver.Arrow`, `AlgebraicGeometry.OctopusQuiver.instQuiver`, `AlgebraicGeometry.OctopusQuiver.arrowSigmaEquiv`, `AlgebraicGeometry.OctopusQuiver.armArrow`, `AlgebraicGeometry.OctopusQuiver.isAcyclic`, `AlgebraicGeometry.OctopusQuiver.armSubpath`, `AlgebraicGeometry.OctopusQuiver.fullArmPath`, `AlgebraicGeometry.OctopusQuiver.totalPath_eq_nil_or_armSubpath`
- `AlgebraicGeometry.ringelArmElem`, `AlgebraicGeometry.ringelRelator`, `AlgebraicGeometry.ringelRelTwoSidedIdeal`, `AlgebraicGeometry.ringelRelIdeal`, `AlgebraicGeometry.restrictScalars_ringelRelIdeal_eq_span`, `AlgebraicGeometry.RingelCanonicalAlg`, `AlgebraicGeometry.RingelCanonicalAlg.mk`, `AlgebraicGeometry.RingelCanonicalAlg.lift`

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Simson & Skowroński 2007](https://doi.org/10.1017/cbo9780511619403), *Elements of the Representation Theory of Associative Algebras*; [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*; [Geigle & Lenzing 1987](https://doi.org/10.1007/bfb0078849), *A class of weighted projective curves arising in representation theory of finite dimensional algebras*


### Canonical Cartan Matrix, Euler Bilinear Form, and Coxeter Isometry

`PaperLib.AlgebraicGeometry.WeightedProjectiveLine.CartanMatrix.Coxeter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeightedProjectiveLine/CartanMatrix/Coxeter.lean) · 61 public theorems · 10 definitions · 700 lines

Given a finite weight sequence `p : Fin t → ℕ`, this module constructs the canonical Hom/Cartan matrix, the unimodular Euler bilinear form, and the Coxeter transformation on the Grothendieck lattice `StringGroup.CanonicalIndex p → ℤ`:

1. **Canonical Hom/Cartan matrix, explicit integer inverse, and unimodularity**: the upper unitriangular matrix `canonicalCartanMatrix p` ($H_p$), its explicit integer inverse `canonicalCartanInv p` ($E_p$), `(canonicalCartanMatrix p).det = 1`, two-sided inverse identities, bundled unit `canonicalCartanGL p`, and `isUnit_canonicalCartanMatrix`.
2. **Euler bilinear form and perfect integral pairing**: `canonicalEulerForm p` ($\langle u, v \rangle_p = u^{\mathsf{T}} H_p v$), explicit left and right dual isomorphisms `canonicalEulerToDualLeft` and `canonicalEulerToDualRight`, `instIsPerfPairCanonicalEulerForm`, and nondegeneracy of both the Euler form and the Cartan matrix.
3. **Coxeter transformation, Serre duality, and $\mathbb{Z}$-power Coxeter isometry**: the Coxeter matrix `canonicalCoxeterMatrix p` ($\Phi_p = -E_p H_p^{\mathsf{T}}$), explicit inverse `canonicalCoxeterInv p`, bundled unit `canonicalCoxeterGL p`, determinant formula `det_canonicalCoxeterMatrix`, Serre duality `canonicalEulerForm_coxeter_right` and `canonicalEulerForm_coxeterInv_left`, and Coxeter isometry $\langle \Phi_p^m u, \Phi_p^m v \rangle_p = \langle u, v \rangle_p$ for all $m \in \mathbb{Z}$.

**Main declarations**

- `AlgebraicGeometry.canonicalCartanMatrix`, `AlgebraicGeometry.canonicalCartanInv`, `AlgebraicGeometry.canonicalCartanGL`, `AlgebraicGeometry.det_canonicalCartanMatrix`, `AlgebraicGeometry.isUnit_canonicalCartanMatrix`
- `AlgebraicGeometry.canonicalEulerForm`, `AlgebraicGeometry.canonicalEulerToDualLeft`, `AlgebraicGeometry.canonicalEulerToDualRight`, `AlgebraicGeometry.instIsPerfPairCanonicalEulerForm`, `AlgebraicGeometry.nondegenerate_canonicalEulerForm`, `AlgebraicGeometry.nondegenerate_canonicalCartanMatrix`
- `AlgebraicGeometry.canonicalCoxeterMatrix`, `AlgebraicGeometry.canonicalCoxeterInv`, `AlgebraicGeometry.canonicalCoxeterGL`, `AlgebraicGeometry.det_canonicalCoxeterMatrix`, `AlgebraicGeometry.canonicalEulerForm_coxeter_right`, `AlgebraicGeometry.canonicalEulerForm_coxeterInv_left`, `AlgebraicGeometry.canonicalEulerForm_coxeter`, `AlgebraicGeometry.canonicalEulerForm_coxeter_zpow`

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Simson & Skowroński 2007](https://doi.org/10.1017/cbo9780511619403), *Elements of the Representation Theory of Associative Algebras*; [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*; [Geigle & Lenzing 1987](https://doi.org/10.1007/bfb0078849), *A class of weighted projective curves arising in representation theory of finite dimensional algebras*; [Lenzing & Meltzer 2000](https://doi.org/10.1080/00927870008826922), *The automorphism group of the derived category for a weighted projective line*


### Canonical Interval Poset and Order Isomorphism

`PaperLib.AlgebraicGeometry.WeightedProjectiveLine.CartanMatrix.Order` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeightedProjectiveLine/CartanMatrix/Order.lean) · 31 public theorems · 3 definitions · 383 lines

Given a finite weight sequence `p : Fin t → ℕ`, the canonical interval vertex set `StringGroup.CanonicalIndex p` (of cardinality $2 + \sum_{i=0}^{t-1} (p_i - 1)$) carries a bounded partial order modeling $[0, \vec{c}] \subseteq \mathbb{L}(\mathbf{p})$. This module establishes:

1. **Decidable bounded partial order**: syntactic boolean order `CanonicalIndex.leRel`, partial order `CanonicalIndex.instPartialOrder`, computable `CanonicalIndex.instDecidableLE`, bounded order `CanonicalIndex.instBoundedOrder` with `⊥ = .zero` and `⊤ = .top`, and explicit upper/lower bound characterizations `CanonicalIndex.arm_le_iff` and `CanonicalIndex.le_arm_iff`.
2. **Arm-successor steps and sum decomposition**: `CanonicalIndex.armSucc` stepping along each arm towards `.top`, principal-filter splitting `CanonicalIndex.arm_le_iff_eq_or_armSucc_le`, and the finite sum decomposition `CanonicalIndex.sum_univ`.
3. **Order isomorphism with $[0, \vec{c}]$**: for positive weights `0 < p i`, the order-reflecting and order-preserving embedding `CanonicalIndex.toStringGroup_le_iff` and the bundled order isomorphism `StringGroup.canonicalIndexOrderIso`.

**Main declarations**

- `AlgebraicGeometry.StringGroup.CanonicalIndex.leRel`, `AlgebraicGeometry.StringGroup.CanonicalIndex.instPartialOrder`, `AlgebraicGeometry.StringGroup.CanonicalIndex.instDecidableLE`, `AlgebraicGeometry.StringGroup.CanonicalIndex.instBoundedOrder`
- `AlgebraicGeometry.StringGroup.CanonicalIndex.arm_le_iff`, `AlgebraicGeometry.StringGroup.CanonicalIndex.le_arm_iff`, `AlgebraicGeometry.StringGroup.CanonicalIndex.armSucc`, `AlgebraicGeometry.StringGroup.CanonicalIndex.arm_le_iff_eq_or_armSucc_le`, `AlgebraicGeometry.StringGroup.CanonicalIndex.sum_univ`
- `AlgebraicGeometry.StringGroup.CanonicalIndex.toStringGroup_le_iff`, `AlgebraicGeometry.StringGroup.canonicalIndexOrderIso`

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Simson & Skowroński 2007](https://doi.org/10.1017/cbo9780511619403), *Elements of the Representation Theory of Associative Algebras*; [Geigle & Lenzing 1987](https://doi.org/10.1007/bfb0078849), *A class of weighted projective curves arising in representation theory of finite dimensional algebras*; [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*


### Geigle–Lenzing Coordinate Algebras: Quotient Presentation and Gradings

`PaperLib.AlgebraicGeometry.WeightedProjectiveLine.CoordinateAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeightedProjectiveLine/CoordinateAlgebra/Basic.lean) · 48 public theorems · 11 definitions · 474 lines

Given a commutative base ring `k`, an integer `n : ℕ` (`n + 2 ≥ 2`), a weight sequence `p : Fin (n + 2) → ℕ`, and parameters `lam : Fin n → k`, this module establishes the quotient presentation and graded structure of the Geigle–Lenzing homogeneous coordinate algebra `WeightedCoordAlg p lam` ($S(\mathbf{p}, \boldsymbol{\lambda})$):

1. **Decidable equality on `StringGroup`**: divisibility characterization `mem_stringRelSubgroup_iff_dvd` and computable `DecidableEq (StringGroup p)` instance `instDecidableEqStringGroup`.
2. **Weighted polynomial grading and canonical relations**: the `StringGroup p`-grading `polyPiece` / `polyGradedAlgebra` on `MvPolynomial (Fin t) k`, canonical trinomials `coordRelPoly` ($X_{j+2}^{p_{j+2}} - X_1^{p_1} + \lambda_j X_0^{p_0}$), and homogeneous ideal `coordRelIdeal`.
3. **Quotient coordinate algebra and internal gradings**: `WeightedCoordAlg p lam` with quotient projection `mk`, generators `gen`, universal `lift`, internal `StringGroup p`-grading `piece` and linear isomorphism `pieceQuotientLinearEquiv`, and coarsened `ℤ`-grading `intPiece` vanishing in negative degrees.

**Main declarations**

- `AlgebraicGeometry.mem_stringRelSubgroup_iff_dvd`, `AlgebraicGeometry.instDecidableEqStringGroup`
- `AlgebraicGeometry.polyPiece`, `AlgebraicGeometry.polyGradedAlgebra`, `AlgebraicGeometry.coordRelPoly`, `AlgebraicGeometry.coordRelIdeal`, `AlgebraicGeometry.isHomogeneous_coordRelIdeal`, `AlgebraicGeometry.WeightedCoordAlg`
- `AlgebraicGeometry.WeightedCoordAlg.mk`, `AlgebraicGeometry.WeightedCoordAlg.gen`, `AlgebraicGeometry.WeightedCoordAlg.lift`, `AlgebraicGeometry.WeightedCoordAlg.piece`, `AlgebraicGeometry.WeightedCoordAlg.instGradedAlgebraPiece`, `AlgebraicGeometry.WeightedCoordAlg.pieceQuotientLinearEquiv`
- `AlgebraicGeometry.WeightedCoordAlg.intPiece`, `AlgebraicGeometry.WeightedCoordAlg.instGradedAlgebraIntPiece`, `AlgebraicGeometry.WeightedCoordAlg.intPiece_eq_bot_of_neg`

**Sources**: [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*; [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Geigle & Lenzing 1987](https://doi.org/10.1007/bfb0078849), *A class of weighted projective curves arising in representation theory of finite dimensional algebras*; [Geigle & Lenzing 1991](https://doi.org/10.1016/0021-8693(91)90107-j), *Perpendicular categories with applications to representations and sheaves*


### Geigle–Lenzing Coordinate Algebras: Homogeneous Component Bases and Graded Ranks

`PaperLib.AlgebraicGeometry.WeightedProjectiveLine.CoordinateAlgebra.Basis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeightedProjectiveLine/CoordinateAlgebra/Basis.lean) · 25 public theorems · 10 definitions · 491 lines

Derives explicit normal-form $k$-bases and exact graded rank formulas for every homogeneous component `WeightedCoordAlg.piece p lam y` ($S(\mathbf{p}, \boldsymbol{\lambda})_{\vec{y}}$) of a Geigle–Lenzing homogeneous coordinate algebra with positive weights `0 < p i`:

1. **Normal-form degree decomposition and vanishing**: `reducedMonomialDegree`, `reducedMonomial_mem_piece`, normal-form coefficient formulas `coeffGen_reducedMonomialDegree` and `coeffCanonical_reducedMonomialDegree`, and negative-degree vanishing `piece_eq_bot_of_coeffCanonical_neg`.
2. **Homogeneous component $k$-bases and graded rank formulas**: normal-form basis vectors `pieceBasisVec`, indexed $k$-bases `pieceBasisOfCoeff` and `pieceBasis`, freeness and finiteness (`free_piece`, `finite_piece`, `instModuleFreePieceOfFactPos`, `instModuleFinitePieceOfFactPos`), the graded rank formulas `finrank_piece` and `finrank_piece_intCast` ($\mathrm{rank}_k S(\mathbf{p}, \boldsymbol{\lambda})_{\vec{y}} = \max(\ell + 1, 0)$), special bases `pieceZeroBasis`, `pieceCanonicalBasis`, and `pieceNsmulGenBasis`, and canonical-interval Hom rank `finrank_piece_sub_eq_one_of_mem_canonicalInterval`.
3. **Concrete `[Nontrivial]` witnesses over `ℚ`**: `instNontrivialTwoTwoThreeRat`, `finrank_piece_canonical_two_two_three_rat`, and `piece_neg_canonical_two_two_three_rat_eq_bot` for $\mathbf{p} = (2, 2, 3)$.

**Main declarations**

- `AlgebraicGeometry.WeightedCoordAlg.reducedMonomialDegree`, `AlgebraicGeometry.WeightedCoordAlg.pieceBasisVec`, `AlgebraicGeometry.WeightedCoordAlg.pieceBasisOfCoeff`, `AlgebraicGeometry.WeightedCoordAlg.pieceBasis`, `AlgebraicGeometry.WeightedCoordAlg.free_piece`, `AlgebraicGeometry.WeightedCoordAlg.finite_piece`, `AlgebraicGeometry.WeightedCoordAlg.instModuleFreePieceOfFactPos`, `AlgebraicGeometry.WeightedCoordAlg.instModuleFinitePieceOfFactPos`
- `AlgebraicGeometry.WeightedCoordAlg.finrank_piece`, `AlgebraicGeometry.WeightedCoordAlg.finrank_piece_intCast`, `AlgebraicGeometry.WeightedCoordAlg.pieceZeroBasis`, `AlgebraicGeometry.WeightedCoordAlg.pieceCanonicalBasis`, `AlgebraicGeometry.WeightedCoordAlg.pieceNsmulGenBasis`, `AlgebraicGeometry.WeightedCoordAlg.finrank_piece_sub_eq_one_of_mem_canonicalInterval`
- `AlgebraicGeometry.WeightedCoordAlg.instNontrivialTwoTwoThreeRat`, `AlgebraicGeometry.WeightedCoordAlg.finrank_piece_canonical_two_two_three_rat`, `AlgebraicGeometry.WeightedCoordAlg.piece_neg_canonical_two_two_three_rat_eq_bot`

**Sources**: [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*; [Simson & Skowroński 2007](https://doi.org/10.1017/cbo9780511619403), *Elements of the Representation Theory of Associative Algebras*; [Geigle & Lenzing 1987](https://doi.org/10.1007/bfb0078849), *A class of weighted projective curves arising in representation theory of finite dimensional algebras*


### Geigle–Lenzing Coordinate Algebras: Monic Tower Presentation and Reduced Monomial Basis

`PaperLib.AlgebraicGeometry.WeightedProjectiveLine.CoordinateAlgebra.Tower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeightedProjectiveLine/CoordinateAlgebra/Tower.lean) · 17 public theorems · 14 definitions · 413 lines

Constructs the iterated monic `AdjoinRoot` tower presentation and the global reduced monomial $k$-basis of `WeightedCoordAlg p lam` ($S(\mathbf{p}, \boldsymbol{\lambda})$):

1. **Iterated monic `AdjoinRoot` tower**: base isomorphism `zeroAlgEquiv` with `MvPolynomial (Fin 2) k`, natural tower embedding `castSuccAlgHom`, binomial `stepPoly` ($T^{p_{n+2}} - (x_1^{p_1} - \lambda_n x_0^{p_0})$, monic when `0 < p (Fin.last (n + 2))`), and inductive isomorphism `succAlgEquiv` with `AdjoinRoot (stepPoly p lam)`.
2. **Global reduced monomial basis**: index set `ReducedMonomialIdx p`, reduced monomial evaluator `reducedMonomial`, standard `MvPolynomial (Fin 2) k` monomial basis `mvPolyFinTwoBasis`, global $k$-basis `reducedMonomialBasis` for positive weights `0 < p i`, freeness `free_of_pos`, and nontriviality `nontrivial_of_pos` / `instNontrivialOfFactPos`.

**Main declarations**

- `AlgebraicGeometry.WeightedCoordAlg.zeroAlgEquiv`, `AlgebraicGeometry.WeightedCoordAlg.castSuccAlgHom`, `AlgebraicGeometry.WeightedCoordAlg.stepBaseElem`, `AlgebraicGeometry.WeightedCoordAlg.stepPoly`, `AlgebraicGeometry.WeightedCoordAlg.succAlgEquiv`
- `AlgebraicGeometry.ReducedMonomialIdx`, `AlgebraicGeometry.WeightedCoordAlg.reducedMonomial`, `AlgebraicGeometry.WeightedCoordAlg.mvPolyFinTwoBasis`, `AlgebraicGeometry.WeightedCoordAlg.reducedMonomialBasis`, `AlgebraicGeometry.WeightedCoordAlg.free_of_pos`, `AlgebraicGeometry.WeightedCoordAlg.nontrivial_of_pos`, `AlgebraicGeometry.WeightedCoordAlg.instNontrivialOfFactPos`

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*; [Geigle & Lenzing 1987](https://doi.org/10.1007/bfb0078849), *A class of weighted projective curves arising in representation theory of finite dimensional algebras*


### Abelian Category of $\mathbb{L}(\mathbf{p})$-Graded Modules and Line Bundles

`PaperLib.AlgebraicGeometry.WeightedProjectiveLine.ProjectiveQuotient.GradedMod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeightedProjectiveLine/ProjectiveQuotient/GradedMod.lean) · 30 public theorems · 20 definitions · 598 lines

Given a Geigle–Lenzing homogeneous coordinate algebra `WeightedCoordAlg p lam` ($S(\mathbf{p}, \boldsymbol{\lambda})$) over a commutative ring `k`, this module constructs the $k$-linear abelian category $\mathrm{Gr}_{\mathbb{L}(\mathbf{p})}(S(\mathbf{p}, \boldsymbol{\lambda}))$ and its shifted rank-one free line bundles:

1. **Graded module category `GradedMod p lam`**: internally `StringGroup p`-graded `WeightedCoordAlg p lam`-modules with degree-zero morphisms `GradedMod.Hom`, $k$-linear preadditive structure, forgetful functor `GradedMod.toModuleCat`, explicit kernels, cokernels, finite direct sums `GradedMod.directSumObj` with projections `GradedMod.directSumπ` and inclusions `GradedMod.directSumι`, and the `Abelian` instance `GradedMod.instAbelian`.
2. **Shifted line bundles and Hom isomorphism**: shifted homogeneous pieces `shiftedPiece`, internal grading `shiftedInternalGrading`, rank-one free line bundles `lineObj` ($S(\mathbf{p}, \boldsymbol{\lambda})(\vec{y})_{\vec{w}} = S(\mathbf{p}, \boldsymbol{\lambda})_{\vec{y} + \vec{w}}$), multiplication morphisms `mulLineHom` satisfying `mulLineHom x y s ≫ mulLineHom y z t = mulLineHom x z (t * s)`, and the evaluation $k$-linear isomorphism `lineHomLinearEquiv` ($f \mapsto f(1)$).

**Main declarations**

- `AlgebraicGeometry.WeightedCoordAlg.GradedMod`, `AlgebraicGeometry.WeightedCoordAlg.GradedMod.Hom`, `AlgebraicGeometry.WeightedCoordAlg.GradedMod.toModuleCat`, `AlgebraicGeometry.WeightedCoordAlg.GradedMod.directSumObj`, `AlgebraicGeometry.WeightedCoordAlg.GradedMod.directSumπ`, `AlgebraicGeometry.WeightedCoordAlg.GradedMod.directSumι`, `AlgebraicGeometry.WeightedCoordAlg.GradedMod.instAbelian`
- `AlgebraicGeometry.WeightedCoordAlg.shiftedPiece`, `AlgebraicGeometry.WeightedCoordAlg.shiftedInternalGrading`, `AlgebraicGeometry.WeightedCoordAlg.lineObj`, `AlgebraicGeometry.WeightedCoordAlg.mulLineHom`, `AlgebraicGeometry.WeightedCoordAlg.mulLineHom_comp`, `AlgebraicGeometry.WeightedCoordAlg.lineHomLinearEquiv`, `AlgebraicGeometry.WeightedCoordAlg.nontrivial_lineHom_self`

**Sources**: [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*; [Geigle & Lenzing 1987](https://doi.org/10.1007/bfb0078849), *A class of weighted projective curves arising in representation theory of finite dimensional algebras*; [Geigle & Lenzing 1991](https://doi.org/10.1016/0021-8693(91)90107-j), *Perpendicular categories with applications to representations and sheaves*


### Artin–Zhang Serre Quotient Category and Torsion–Regular Separation

`PaperLib.AlgebraicGeometry.WeightedProjectiveLine.ProjectiveQuotient.SerreQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeightedProjectiveLine/ProjectiveQuotient/SerreQuotient.lean) · 23 public theorems · 7 definitions · 416 lines

Given a Geigle–Lenzing homogeneous coordinate algebra `WeightedCoordAlg p lam` ($S(\mathbf{p}, \boldsymbol{\lambda})$) with coarsened $\mathbb{Z}$-grading `intPiece p lam`, this module constructs the coarsened line bundles, twisting autoequivalences on the Artin–Zhang Serre quotient category `Tail (intPiece p lam)`, the augmentation module $k_0$, and torsion vs regular separation results:

1. **Coarsened shifted line bundles and Serre quotient shifts**: `coarsenedLineObj` in `TauCeti.GradedModuleCat (intPiece p lam)` with `coarsenedLineObjZeroIso` identifying the degree-zero bundle with `regular`, and descended twisting autoequivalences `coarsenedTailShift` with shift-commutation isomorphism `coarsenedTailShiftCommIso`.
2. **Augmentation module and torsion–regular separation**: the homogeneous augmentation ideal `augIdeal`, induced grading `augGrading`, and augmentation module `augModule` ($k_0 = S_{\mathbb{Z}}(\mathbf{p}, \boldsymbol{\lambda}) / S_{\mathbb{Z}}(\mathbf{p}, \boldsymbol{\lambda})_{\ge 1}$), together with separation of `augModule` (nonzero, right-bounded, zero in `Tail`) from `coarsenedLineObj` and `regular` (non-right-bounded, nonzero in `Tail`), packaged in the general separation theorem `serre_quotient_separation`.

**Main declarations**

- `AlgebraicGeometry.WeightedCoordAlg.coarsenedLineObj`, `AlgebraicGeometry.WeightedCoordAlg.coarsenedLineObjZeroIso`, `AlgebraicGeometry.WeightedCoordAlg.coarsenedTailShift`, `AlgebraicGeometry.WeightedCoordAlg.coarsenedTailShiftCommIso`
- `AlgebraicGeometry.WeightedCoordAlg.augIdeal`, `AlgebraicGeometry.WeightedCoordAlg.augGrading`, `AlgebraicGeometry.WeightedCoordAlg.augModule`, `AlgebraicGeometry.WeightedCoordAlg.isRightBounded_augModule`, `AlgebraicGeometry.WeightedCoordAlg.isTailTorsion_augModule`, `AlgebraicGeometry.WeightedCoordAlg.isZero_tailQ_augModule`, `AlgebraicGeometry.WeightedCoordAlg.nontrivial_augModule`, `AlgebraicGeometry.WeightedCoordAlg.not_isZero_augModule`
- `AlgebraicGeometry.WeightedCoordAlg.not_isRightBounded_coarsenedLineObj`, `AlgebraicGeometry.WeightedCoordAlg.not_isZero_tailQ_coarsenedLineObj`, `AlgebraicGeometry.WeightedCoordAlg.not_isRightBounded_regular`, `AlgebraicGeometry.WeightedCoordAlg.not_isTailTorsion_regular`, `AlgebraicGeometry.WeightedCoordAlg.not_isZero_tailQ_regular`, `AlgebraicGeometry.WeightedCoordAlg.serre_quotient_separation`, `AlgebraicGeometry.WeightedCoordAlg.serre_quotient_separation_two_two_three_rat`

**Sources**: [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*; [Artin & Zhang 1994](https://doi.org/10.1006/aima.1994.1087), *Noncommutative Projective Schemes*; [Geigle & Lenzing 1987](https://doi.org/10.1007/bfb0078849), *A class of weighted projective curves arising in representation theory of finite dimensional algebras*


### Geigle–Lenzing String Groups: Carrier, Universal Property, and Degrees

`PaperLib.AlgebraicGeometry.WeightedProjectiveLine.StringGroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeightedProjectiveLine/StringGroup/Basic.lean) · 60 public theorems · 15 definitions · 525 lines

Flags: 2 formalization caveats

Foundational theory of the Geigle–Lenzing string group `StringGroup p` (classically denoted $\mathbb{L}(\mathbf{p})$) associated to a finite weight sequence `p : Fin t → ℕ`:

1. **Carrier, generators, and universal property**: quotient presentation of `((Fin t → ℤ) × ℤ)` by `stringRelSubgroup p`, generators `gen` ($\vec{x}_i$) and `canonical` ($\vec{c}$), defining relations $p_i \vec{x}_i = \vec{c}$ (`nsmul_gen` and `zsmul_gen`), homomorphic extensionality, and the universal property `lift` / `liftAddEquiv`.
2. **Least common weight and orbifold Euler characteristic**: `lcmWeight` ($\mathrm{lcm}(p_0, \dots, p_{t-1})$) and `orbifoldEulerChar` ($\chi_{\mathrm{orb}}(\mathbf{p}) = 2 - \sum_i (1 - 1/p_i)$), with divisibility, positivity, permutation invariance, and low-arity expansions.
3. **Weighted degrees and dualizing element**: `degree` ($\delta_p$), `ratDegree` ($\deg_{\mathbb{Q}}$), `dualizing` ($\vec{\omega}$), the universal scalar identity `lcmWeight_nsmul_eq_degree_zsmul_canonical`, the dualizing degree identity `(degree p (dualizing p) : ℚ) = -(lcmWeight p : ℚ) * orbifoldEulerChar p`, and sign equivalences.

**Main declarations**

- `AlgebraicGeometry.stringRelElem`, `AlgebraicGeometry.stringRelSubgroup`, `AlgebraicGeometry.StringGroup`, `AlgebraicGeometry.instAddCommGroupStringGroup`
- `AlgebraicGeometry.StringGroup.mk`, `AlgebraicGeometry.StringGroup.gen`, `AlgebraicGeometry.StringGroup.canonical`, `AlgebraicGeometry.StringGroup.lift`, `AlgebraicGeometry.StringGroup.lift_id`, `AlgebraicGeometry.StringGroup.lift_comp`, `AlgebraicGeometry.StringGroup.liftTargetSubgroup`, `AlgebraicGeometry.StringGroup.liftAddEquiv`
- `AlgebraicGeometry.lcmWeight`, `AlgebraicGeometry.orbifoldEulerChar`
- `AlgebraicGeometry.StringGroup.degree`, `AlgebraicGeometry.StringGroup.ratDegree`, `AlgebraicGeometry.StringGroup.dualizing`, `AlgebraicGeometry.StringGroup.degree_dualizing_cast`

**Sources**: [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*; [Simson & Skowroński 2007](https://doi.org/10.1017/cbo9780511619403), *Elements of the Representation Theory of Associative Algebras*; [Geigle & Lenzing 1987](https://doi.org/10.1007/bfb0078849), *A class of weighted projective curves arising in representation theory of finite dimensional algebras*; [Kussin, Lenzing & Meltzer 2013](https://doi.org/10.1016/j.aim.2013.01.006), *Triangle singularities, ADE-chains, and weighted projective lines*


### Geigle–Lenzing String Groups: Canonical Normal Form, Effective Order, and Canonical Interval

`PaperLib.AlgebraicGeometry.WeightedProjectiveLine.StringGroup.NormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeightedProjectiveLine/StringGroup/NormalForm.lean) · 57 public theorems · 13 definitions · 663 lines

Canonical normal-form theory, effective cone partial order, and canonical interval structure on `StringGroup p` for positive weight sequences `p : Fin t → ℕ`:

1. **Canonical normal form**: Euclidean normal-form bijection `normalFormEquiv : StringGroup p ≃ NormalForm p`, unique arm and canonical coefficients `coeffGen` and `coeffCanonical`, decidable equality `decidableEqOfPos`, and nontriviality of the canonical element (`canonical_ne_zero`).
2. **Effective cone and translation-invariant order**: `effectiveSubmonoid`, `Preorder` and `IsOrderedAddMonoid` instances, normal-form characterization `mem_effectiveSubmonoid_iff : y ∈ effectiveSubmonoid p ↔ 0 ≤ coeffCanonical hp y`, antisymmetry `le_antisymm_of_pos`, and strict monotonicity of weighted degree (`degree_lt_degree_of_lt`).
3. **Canonical interval**: complete classification `zero_le_and_le_canonical_iff` of $[0, \vec{c}] \subseteq \mathbb{L}(\mathbf{p})$, vertex index type `CanonicalIndex` with `Fintype` instance of cardinality $2 + \sum_i (p_i - 1)$ (`card_canonicalIndex`), and explicit bijection `canonicalIndexEquiv`.

**Main declarations**

- `AlgebraicGeometry.StringGroup.NormalForm`, `AlgebraicGeometry.StringGroup.ofNormalForm`, `AlgebraicGeometry.StringGroup.normalFormEquiv`, `AlgebraicGeometry.StringGroup.coeffGen`, `AlgebraicGeometry.StringGroup.coeffCanonical`, `AlgebraicGeometry.StringGroup.decidableEqOfPos`, `AlgebraicGeometry.StringGroup.canonical_ne_zero`
- `AlgebraicGeometry.StringGroup.effectiveSubmonoid`, `AlgebraicGeometry.StringGroup.instPreorder`, `AlgebraicGeometry.StringGroup.instIsOrderedAddMonoid`, `AlgebraicGeometry.StringGroup.mem_effectiveSubmonoid_iff`, `AlgebraicGeometry.StringGroup.neg_canonical_notMem_effectiveSubmonoid`, `AlgebraicGeometry.StringGroup.le_antisymm_of_pos`, `AlgebraicGeometry.StringGroup.degree_lt_degree_of_lt`
- `AlgebraicGeometry.StringGroup.zero_le_and_le_canonical_iff`, `AlgebraicGeometry.StringGroup.CanonicalIndex`, `AlgebraicGeometry.StringGroup.CanonicalIndex.optionSigmaEquiv`, `AlgebraicGeometry.StringGroup.instFintypeCanonicalIndex`, `AlgebraicGeometry.StringGroup.card_canonicalIndex`, `AlgebraicGeometry.StringGroup.CanonicalIndex.toStringGroup`, `AlgebraicGeometry.StringGroup.canonicalIndexEquiv`

**Sources**: [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*; [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Geigle & Lenzing 1987](https://doi.org/10.1007/bfb0078849), *A class of weighted projective curves arising in representation theory of finite dimensional algebras*


### Geigle–Lenzing String Groups: Torsion, Rank-One Splitting, and Weight-One Elimination

`PaperLib.AlgebraicGeometry.WeightedProjectiveLine.StringGroup.Torsion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeightedProjectiveLine/StringGroup/Torsion.lean) · 51 public theorems · 8 definitions · 651 lines

Torsion structure, rank-one splitting, pairwise-coprimality criterion, weight-one elimination, and concrete witnesses for the Geigle–Lenzing string group `StringGroup p`:

1. **Degree surjectivity, modular projection, and torsion kernel**: surjectivity of `degree p`, coordinatewise modular residue map `modProj`, weighted modular sum `weightModHom`, canonical isomorphism `kerDegreeAddEquiv : (degree p).ker ≃+ (weightModHom p).ker`, coincidence of `(degree p).ker` with torsion elements (`mem_ker_degree_iff_isOfFinAddOrder`), finiteness, and exact order formula `Nat.card (degree p).ker = (∏ i, p i) / lcmWeight p`.
2. **Rank-one splitting and coprimality criterion**: explicit splitting `splittingAddEquiv : StringGroup p ≃+ ℤ × (degree p).ker` from any degree-one section, `exists_splitting_addEquiv`, and the pairwise-coprimality characterizations of trivial kernel, bijectivity of `degree p`, and torsion-freeness (`isAddTorsionFree_iff_pairwise_coprime`).
3. **Weight-one elimination**: invariance of `lcmWeight` and `orbifoldEulerChar` under dropping a weight-one entry, order-preserving additive isomorphism `elimWeightOneAddEquiv : StringGroup p ≃+ StringGroup (p ∘ k.succAbove)` preserving the canonical element, dualizing element, degree, and effective order.
4. **Concrete witnesses**: nontriviality instances and explicit computations for `![2, 2]` (nontrivial $2$-torsion), `![2, 3]`, and `![2, 3, 5]` (torsion-free domestic).

**Main declarations**

- `AlgebraicGeometry.StringGroup.exists_degree_eq_one`, `AlgebraicGeometry.StringGroup.degree_surjective`
- `AlgebraicGeometry.StringGroup.modProj`, `AlgebraicGeometry.StringGroup.weightModHom`, `AlgebraicGeometry.StringGroup.kerDegreeAddEquiv`, `AlgebraicGeometry.StringGroup.mem_ker_degree_iff_isOfFinAddOrder`, `AlgebraicGeometry.StringGroup.finite_ker_degree`, `AlgebraicGeometry.StringGroup.natCard_ker_degree`
- `AlgebraicGeometry.StringGroup.splittingAddEquiv`, `AlgebraicGeometry.StringGroup.exists_splitting_addEquiv`, `AlgebraicGeometry.StringGroup.ker_degree_eq_bot_iff_pairwise_coprime`, `AlgebraicGeometry.StringGroup.bijective_degree_iff_pairwise_coprime`, `AlgebraicGeometry.StringGroup.isAddTorsionFree_iff_pairwise_coprime`
- `AlgebraicGeometry.StringGroup.elimWeightOneAddEquiv`, `AlgebraicGeometry.StringGroup.elimWeightOneAddEquiv_dualizing`, `AlgebraicGeometry.StringGroup.degree_elimWeightOneAddEquiv`, `AlgebraicGeometry.StringGroup.elimWeightOneAddEquiv_le_iff`
- `AlgebraicGeometry.StringGroup.instNontrivialOfPos`, `AlgebraicGeometry.StringGroup.instNontrivialTwoTwo`

**Sources**: [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Geigle & Lenzing 1987](https://doi.org/10.1007/bfb0078849), *A class of weighted projective curves arising in representation theory of finite dimensional algebras*; [Lenzing & Meltzer 2000](https://doi.org/10.1080/00927870008826922), *The automorphism group of the derived category for a weighted projective line*


### Orbifold Euler Trichotomy: Predicates, Weight-One Normalization, and Star Cartan Bridge

`PaperLib.AlgebraicGeometry.WeightedProjectiveLine.Trichotomy.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeightedProjectiveLine/Trichotomy/Basic.lean) · 56 public theorems · 13 definitions · 494 lines

Foundational layer of `PaperLib.AlgebraicGeometry.WeightedProjectiveLine.Trichotomy` introducing the weight-sequence predicates (`IsNormalizedWeight`, `IsDomesticWeight`, `IsTubularWeight`, `IsWildWeight`), the exhaustive representation trichotomy and its sign equivalences with `StringGroup.degree p (StringGroup.dualizing p)`, full weight-one normalization (`normalizedLen`, `normalizedIndexEquiv`, `normalizedWeight`, `StringGroup.normalizedAddEquiv`), and the arm-excess bridge (`armExcess`, `starArmPrev`, `starIndexNormalizedEquiv`) to `TauCeti.starCartanMatrix`.

**Main declarations**

- `AlgebraicGeometry.IsNormalizedWeight`, `AlgebraicGeometry.IsDomesticWeight`, `AlgebraicGeometry.IsTubularWeight`, `AlgebraicGeometry.IsWildWeight`, `AlgebraicGeometry.trichotomy_of_weight`
- `AlgebraicGeometry.isDomesticWeight_iff_degree_dualizing_neg`, `AlgebraicGeometry.isTubularWeight_iff_degree_dualizing_eq_zero`, `AlgebraicGeometry.isWildWeight_iff_degree_dualizing_pos`
- `AlgebraicGeometry.normalizedLen`, `AlgebraicGeometry.normalizedIndexEquiv`, `AlgebraicGeometry.normalizedWeight`, `AlgebraicGeometry.orbifoldEulerChar_normalizedWeight`, `AlgebraicGeometry.lcmWeight_normalizedWeight`, `AlgebraicGeometry.StringGroup.normalizedAddEquiv`, `AlgebraicGeometry.StringGroup.degree_normalizedAddEquiv`
- `AlgebraicGeometry.armExcess`, `AlgebraicGeometry.card_starIndex_armExcess`, `AlgebraicGeometry.starArmPrev`, `AlgebraicGeometry.starIndexNormalizedEquiv`, `AlgebraicGeometry.starCartanMatrix_normalizedWeight`, `AlgebraicGeometry.isFiniteType_starCartanMatrix_normalizedWeight_iff`

**Sources**: [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*; [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Geigle & Lenzing 1987](https://doi.org/10.1007/bfb0078849), *A class of weighted projective curves arising in representation theory of finite dimensional algebras*; [Kussin, Lenzing & Meltzer 2013](https://doi.org/10.1016/j.aim.2013.01.006), *Triangle singularities, ADE-chains, and weighted projective lines*


### Domestic Weight Sequences, Lagrange Sum-of-Squares, and ADE Classification

`PaperLib.AlgebraicGeometry.WeightedProjectiveLine.Trichotomy.Domestic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeightedProjectiveLine/Trichotomy/Domestic.lean) · 21 public theorems · 6 definitions · 677 lines

Domestic-branch theory for `PaperLib.AlgebraicGeometry.WeightedProjectiveLine.Trichotomy`: exact Lagrange sum-of-squares diagonalization of the star Cartan quadratic form over characteristic-zero fields (`ℚ`, `ℝ`), exact determinant formula $\det A_{\mathrm{star}}(\mathbf{p}) = \chi_{\mathrm{orb}}(\mathbf{p}) \prod_{i=0}^{t-1} p_i$, positive-definiteness criteria over `ℚ` and `ℝ`, unconditional equivalence `IsDomesticWeight p ↔ TauCeti.IsFiniteType (TauCeti.starCartanMatrix (armExcess p))`, complete normalized domestic classification, explicit ADE realizations, and unique valid `TauCeti.DynkinType` (`A`, `D`, `E₆`, `E₇`, `E₈`) for every positive domestic weight sequence.

**Main declarations**

- `AlgebraicGeometry.starCartanMatrix_quadratic_eq_lagrange`, `AlgebraicGeometry.starCartanMatrix_quadratic_rat_eq_lagrange`, `AlgebraicGeometry.starCartanMatrix_quadratic_real_eq_lagrange`
- `AlgebraicGeometry.det_starCartanMatrix_armExcess`, `AlgebraicGeometry.posDef_starCartanMatrix_rat_iff`, `AlgebraicGeometry.posDef_starCartanMatrix_real_iff`
- `AlgebraicGeometry.isDomesticWeight_iff_isFiniteType_starCartanMatrix`, `AlgebraicGeometry.degree_dualizing_neg_iff_isFiniteType_starCartanMatrix`
- `AlgebraicGeometry.orbifoldEulerChar_le_two_sub_half_of_isNormalizedWeight`, `AlgebraicGeometry.isDomesticWeight_of_le_two`, `AlgebraicGeometry.le_three_of_isNormalizedWeight_of_isDomesticWeight`, `AlgebraicGeometry.isDomesticWeight_fin_three_iff`, `AlgebraicGeometry.isDomesticWeight_iff_of_isNormalizedWeight`
- `AlgebraicGeometry.starHasCartanType_fin_zero`, `AlgebraicGeometry.starHasCartanType_fin_one`, `AlgebraicGeometry.starHasCartanType_fin_two`, `AlgebraicGeometry.starHasCartanType_two_two_r`, `AlgebraicGeometry.starHasCartanType_two_three_three`, `AlgebraicGeometry.starHasCartanType_two_three_four`, `AlgebraicGeometry.starHasCartanType_two_three_five`, `AlgebraicGeometry.existsUnique_dynkinType_of_isDomesticWeight`

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Simson & Skowroński 2007](https://doi.org/10.1017/cbo9780511619403), *Elements of the Representation Theory of Associative Algebras*; [Geigle & Lenzing 1987](https://doi.org/10.1007/bfb0078849), *A class of weighted projective curves arising in representation theory of finite dimensional algebras*; [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*; [Kussin, Lenzing & Meltzer 2013](https://doi.org/10.1016/j.aim.2013.01.006), *Triangle singularities, ADE-chains, and weighted projective lines*


### Tubular Weight Sequences, Affine Star Diagrams, and Exact Dualizing Torsion Order

`PaperLib.AlgebraicGeometry.WeightedProjectiveLine.Trichotomy.Tubular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/WeightedProjectiveLine/Trichotomy/Tubular.lean) · 35 public theorems · 2 definitions · 413 lines

Tubular-branch theory for `PaperLib.AlgebraicGeometry.WeightedProjectiveLine.Trichotomy`: torsion characterization `IsTubularWeight p ↔ IsOfFinAddOrder (StringGroup.dualizing p)`, singularity and non-finite-type of the associated star Cartan matrix, complete normalized tubular classification into $(2, 2, 2, 2)$, $(3, 3, 3)$, $(2, 4, 4)$, and $(2, 3, 6)$, bridges to `TauCeti.AffineDynkinType` ($\tilde{D}_4$, $\tilde{E}_6$, $\tilde{E}_7$, $\tilde{E}_8$), and the exact dualizing torsion order `addOrderOf (StringGroup.dualizing p) = lcmWeight p` with concrete tubular witnesses.

**Main declarations**

- `AlgebraicGeometry.isTubularWeight_iff_isOfFinAddOrder_dualizing`, `AlgebraicGeometry.det_starCartanMatrix_eq_zero_of_isTubularWeight`, `AlgebraicGeometry.not_isFiniteType_starCartanMatrix_of_isTubularWeight`
- `AlgebraicGeometry.isTubularWeight_fin_four_iff`, `AlgebraicGeometry.isTubularWeight_fin_three_iff`, `AlgebraicGeometry.isTubularWeight_iff_of_isNormalizedWeight`
- `AlgebraicGeometry.StarHasAffineCartanType`, `AlgebraicGeometry.starIndexEquivAffineD4`, `AlgebraicGeometry.starHasAffineCartanType_two_two_two_two`, `AlgebraicGeometry.starHasAffineCartanType_three_three_three`, `AlgebraicGeometry.starHasAffineCartanType_two_four_four`, `AlgebraicGeometry.starHasAffineCartanType_two_three_six`, `AlgebraicGeometry.exists_affineDynkinType_of_isTubularWeight`
- `AlgebraicGeometry.StringGroup.modProj_dualizing`, `AlgebraicGeometry.StringGroup.zsmul_dualizing_eq_zero_iff`, `AlgebraicGeometry.StringGroup.nsmul_dualizing_eq_zero_iff`, `AlgebraicGeometry.StringGroup.addOrderOf_dualizing_of_isTubularWeight`, `AlgebraicGeometry.addOrderOf_dualizing_two_two_two_two`, `AlgebraicGeometry.addOrderOf_dualizing_three_three_three`, `AlgebraicGeometry.addOrderOf_dualizing_two_four_four`, `AlgebraicGeometry.isTubularWeight_two_three_six`, `AlgebraicGeometry.addOrderOf_dualizing_two_three_six`

**Sources**: [Simson & Skowroński 2007](https://doi.org/10.1017/cbo9780511619403), *Elements of the Representation Theory of Associative Algebras*; [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*; [Geigle & Lenzing 1987](https://doi.org/10.1007/bfb0078849), *A class of weighted projective curves arising in representation theory of finite dimensional algebras*; [Lenzing & Meltzer 2000](https://doi.org/10.1080/00927870008826922), *The automorphism group of the derived category for a weighted projective line*


