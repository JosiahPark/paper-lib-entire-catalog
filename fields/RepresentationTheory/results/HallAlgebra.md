# Hall Algebra

Area `PaperLib.RepresentationTheory.HallAlgebra` of DeepMind's PaperLib: 10 modules, 734 public theorems, 177 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BosonicVertex` | 67 | Multi-Color Bosonic Fock Space and Bernstein–Jing Schur Vertex Operators |
| `Defs` | 155 | Ringel–Hall Algebras, Riedtmann–Peng Rescaling, and Semilinear Specialization |
| `DegenerationOrder` | 51 | Riedtmann--Bongartz Hom-Degeneration Posets and Bongartz Exact Sequences |
| `EllipticHall` | 152 | Elliptic Hall Algebra, Positive-Slope Half-Algebras, and Floor-Step Exponents |
| `EulerForm` | 69 | Categorical Extension Dimensions, Hereditary Categories, and Grothendieck--Euler Descent |
| `F1VectorSpace` | 88 | Vector Spaces over $\mathbb{F}_1$, Structural Operations, and Scalar Extension |
| `FockHeisenberg` | 52 | Polynomial Bosonic Fock Space, Divided-Power Exponentials, and Normal-Ordered Vertex Modes |
| `FramedQuiver` | 41 | Framed Quiver Representations and Nakajima Quiver Variety Dimension Identities |
| `HallLittlewoodVertex` | 16 | Jing Hall–Littlewood Vertex and Half-Vertex Operators on Bosonic Fock Space |
| `ShuffleProduct` | 43 | Feigin–Odesskii Shuffle Product and Burban–Schiffmann Realizations |

### Multi-Color Bosonic Fock Space and Bernstein–Jing Schur Vertex Operators

`PaperLib.RepresentationTheory.HallAlgebra.BosonicVertex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/HallAlgebra/BosonicVertex.lean) · 67 public theorems · 16 definitions · 1,199 lines

Flags: 4 formalization caveats

Concrete multi-color bosonic Fock-space calculus on `MvPolynomial (ℕ+ × X) K` over a characteristic-zero field `K`: Weyl–Heisenberg operators, symmetric Fock inner product with exact adjointness, field-valued divided-power exponentials, normal-ordered vertex modes, and Bernstein–Jing Schur vertex operators.

**Main declarations**

- `BosonicVertex.bosonCreate`, `BosonicVertex.bosonDiff`, `BosonicVertex.bosonAnnihilate`, `BosonicVertex.lie_bosonDiff_bosonCreate`, `BosonicVertex.lie_bosonAnnihilate_bosonCreate`, `BosonicVertex.monomialWeight`, `BosonicVertex.bosonicFockInner`, `BosonicVertex.bosonicFockInner_bosonCreate_left`, `BosonicVertex.colorWeight`, `BosonicVertex.colorDeg`, `BosonicVertex.LowersColorWeight`.
- `BosonicVertex.lie_fockExp_of_scalar_field`, `BosonicVertex.fockExp_exchange_field`, `BosonicVertex.fockExp_one_sub_pow_neg`, `BosonicVertex.fockExp_neg_one`, `BosonicVertex.fockExp_alt_one`, `BosonicVertex.normalVertexMode`, `BosonicVertex.normalVertexMode_apply_eq_sum_of_le`, `BosonicVertex.normalVertexMode_mul_apply_of_exchange`.
- `BosonicVertex.schurMode`, `BosonicVertex.schurStarMode`, `BosonicVertex.schurModeProd`, `BosonicVertex.schurMode_anticomm`, `BosonicVertex.schurMode_ofFn_prod_vac`, `BosonicVertex.schurMode_one_sq_vac_ne_zero`.

**Sources**: [Kac 1990](https://doi.org/10.1017/cbo9780511626234), *Infinite-Dimensional Lie Algebras*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Frenkel & Ben-Zvi 2004](https://doi.org/10.1090/surv/088), *Vertex Algebras and Algebraic Curves*; [Jing 1991](https://doi.org/10.1016/0001-8708(91)90072-f), *Vertex operators and Hall-Littlewood symmetric functions*


### Ringel–Hall Algebras, Riedtmann–Peng Rescaling, and Semilinear Specialization

`PaperLib.RepresentationTheory.HallAlgebra.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/HallAlgebra/Defs.lean) · 155 public theorems · 25 definitions · 1,236 lines

This module develops the foundational algebraic structure of Ringel–Hall algebras on finitely supported functions `I →₀ R` over a commutative semiring or ring `R`, all proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Diagonal scaling, bilinear extension, and Riedtmann–Peng rescaling**: `HallAlgebra.diagScaleLinear`, `HallAlgebra.diagScaleLinearEquiv`, `HallAlgebra.bilinOfCoeff`, `HallAlgebra.ringelCoeffOf`, `HallAlgebra.hallCoeffOfRingel`, and `HallAlgebra.riedtmannPengEquiv`.
2. **Semilinear specialization and convention equivalence**: coefficientwise $\varphi$-semilinear pushforward `HallAlgebra.specializeSemilinearMap` and the Riedtmann–Peng equivalence between Bridgeland normalized structures `HallAlgebra.IsRingelHallStructure` and Ringel unnormalized structures `HallAlgebra.IsRingelUnnormalizedStructure`.
3. **Bundled Ringel–Hall algebras and functorial base change**: `@[ext]` `RingelHallAlgebra`, associative unital $R$-algebra instances on `RingelHallAlgebra.BridgelandAlg` and `RingelHallAlgebra.RingelAlg`, the Riedtmann–Peng algebra isomorphism `RingelHallAlgebra.bridgelandToRingelAlgEquiv`, the inverse constructor `RingelHallAlgebra.ofRingelCoeff`, the split-extension algebra `RingelHallAlgebra.ofAddCommMonoid` identifying with `AddMonoidAlgebra R M`, base change `RingelHallAlgebra.mapRingHom`, and non-vacuity witnesses.

**Main definitions**

- `HallAlgebra.hallBasisElem`, `HallAlgebra.lhom_ext_single_one`, `HallAlgebra.lhom₂_ext_single_one`: standard basis elements $\delta_M \in (I \to_0 R)$ and basis extensionality for linear and bilinear maps.
- `HallAlgebra.diagScaleLinear`, `HallAlgebra.diagScaleLinearEquiv`: diagonal $R$-linear scaling and automorphism operators on $I \to_0 R$.
- `HallAlgebra.bilinOfCoeff`: canonical $R$-bilinear extension of a structure-constant family.
- `HallAlgebra.ringelCoeffOf`, `HallAlgebra.hallCoeffOfRingel`, `HallAlgebra.riedtmannPengEquiv`: Riedtmann–Peng rescaling between Bridgeland and Ringel structure constants.
- `HallAlgebra.specializeSemilinearMap`: coefficientwise $\varphi$-semilinear specialization map along a ring homomorphism $\varphi : R_0 \to+* R$.
- `HallAlgebra.IsRingelUnnormalizedStructure`, `HallAlgebra.IsRingelHallStructure`: axiomatic predicates for Ringel's unnormalized and Bridgeland's normalized structure constants.
- `RingelHallAlgebra`, `RingelHallAlgebra.hallUnit`, `RingelHallAlgebra.hallMul`, `RingelHallAlgebra.ringelCoeff`, `RingelHallAlgebra.ringelMul`, `RingelHallAlgebra.hallToRingelLinearEquiv`, `RingelHallAlgebra.ofRingelCoeff`, `RingelHallAlgebra.BridgelandAlg`, `RingelHallAlgebra.RingelAlg`, `RingelHallAlgebra.bridgelandToRingelAlgEquiv`, `RingelHallAlgebra.ofAddCommMonoid`, `RingelHallAlgebra.ofAddCommMonoidBridgelandAlgEquiv`, `RingelHallAlgebra.mapRingHom`: bundled Ringel–Hall algebra carrier, induced $R$-algebra models, monoid-algebra realization, and base change.

**Main results**

- `HallAlgebra.diagScaleLinearEquiv_bilinOfCoeff`, `HallAlgebra.diagScaleLinearEquiv_symm_bilinOfCoeff`: diagonal scaling intertwines `bilinOfCoeff` across Riedtmann–Peng rescaling.
- `HallAlgebra.isRingelHallStructure_iff_isRingelUnnormalizedStructure`: equivalence between Bridgeland and Ringel structure-constant axioms when $a_0 = 1$.
- `RingelHallAlgebra.hallUnit_hallMul`, `RingelHallAlgebra.hallMul_hallUnit`, `RingelHallAlgebra.hallMul_assoc`, `RingelHallAlgebra.hallUnit_ringelMul`, `RingelHallAlgebra.ringelMul_hallUnit`, `RingelHallAlgebra.ringelMul_assoc`: unitality and associativity of Bridgeland and Ringel Hall multiplications.
- `RingelHallAlgebra.specializeSemilinearMap_hallMul`, `RingelHallAlgebra.specializeSemilinearMap_ringelMul`, `RingelHallAlgebra.mapRingHom_id`, `RingelHallAlgebra.mapRingHom_comp`, `RingelHallAlgebra.mapRingHom_ofRingelCoeff`: multiplicativity and functoriality of semilinear base change.

**Sources**: [Kirillov 2016](https://doi.org/10.1090/gsm/174), *Quiver Representations and Quiver Varieties*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Ringel 1990](https://doi.org/10.1007/bf01231516), *Hall algebras and quantum groups*; [Riedtmann 1994](https://doi.org/10.1006/jabr.1994.1351), *Lie Algebras Generated by Indecomposables*


### Riedtmann--Bongartz Hom-Degeneration Posets and Bongartz Exact Sequences

`PaperLib.RepresentationTheory.HallAlgebra.DegenerationOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/HallAlgebra/DegenerationOrder.lean) · 51 public theorems · 8 definitions · 558 lines

This module develops Riedtmann's Hom-degeneration order on isomorphism classes of representations, its upgrade from a `Preorder` to a `PartialOrder` under Auslander--Bongartz Hom-separation, endomorphism-dimension and Euler--extension symmetry bridges, covariant Hom--extension exactness of Bongartz virtual short exact sequences $0 \to Z \to Z \oplus M \to N \to 0$, and the explicit Kostant-partition Hom-order and Bongartz cancelling-module realization for the $A_2$ quiver $1 \to 2$ on $\mathbb{N} \times \mathbb{N} \times \mathbb{N}$. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `HallAlgebra.HomDegenerates`, `HallAlgebra.StrictHomDegenerates`: Riedtmann's weak and strict Hom-degeneration relations $M \le_{\mathrm{hom}} N$ and $M <_{\mathrm{hom}} N$ with respect to a dimension-vector map `d : I → Γ` and morphism-dimension function `h₀ : I → I → ℕ`.
- `HallAlgebra.IsHomSeparated`: Auslander--Bongartz Hom-separation predicate on `(d, h₀)`.
- `HallAlgebra.homDegenerationPreorder`, `HallAlgebra.homDegenerationPartialOrder`: bundled `Preorder` and (under `IsHomSeparated`) `PartialOrder` structures on `I` for $\le_{\mathrm{hom}}$.
- `HallAlgebra.IsBongartzExactSeq`: covariant Hom--extension exactness predicate modeling a Bongartz virtual short exact sequence $0 \to Z \to Z \oplus M \to N \to 0$.
- `HallAlgebra.a2KostantDimVec`, `HallAlgebra.a2KostantExtDim`: explicit dimension-vector map and graded extension-dimension function on the $A_2$ Kostant-partition monoid $\mathbb{N} \times \mathbb{N} \times \mathbb{N}$.

**Main results**

- `HallAlgebra.homDegenerates_refl`, `HallAlgebra.homDegenerates_trans`, `HallAlgebra.homDegenerates_antisymm`, `HallAlgebra.strictHomDegenerates_iff_le_and_not_le`, `HallAlgebra.strictHomDegenerates_trans`: preorder and partial-order properties of $\le_{\mathrm{hom}}$ and $<_{\mathrm{hom}}$.
- `HallAlgebra.hom_self_le_of_homDegenerates`, `HallAlgebra.hom_self_lt_of_homDegenerates`, `HallAlgebra.hom_le_of_eulerChar_eq_of_ext1_le`, `HallAlgebra.hom_eq_of_eulerChar_eq_of_ext1_eq`, `HallAlgebra.hom_eq_of_eulerChar_eq_of_ext1_eq_zero`: endomorphism-dimension growth and Euler--extension comparison bridges.
- `HallAlgebra.IsBongartzExactSeq.hom_le_add_ext1`, `HallAlgebra.IsBongartzExactSeq.homDegenerates`: connecting-morphism extension bound and the Riedtmann--Bongartz Hom-order implication $M \le_{\mathrm{hom}} N$.
- `HallAlgebra.isHereditaryExtDim_a2KostantExtDim`, `HallAlgebra.isHomSeparated_a2Kostant`, `HallAlgebra.homDegenerates_a2Kostant_iff`, `HallAlgebra.strictHomDegenerates_a2_m12_s1_add_s2`, `HallAlgebra.isBongartzExactSeq_a2_s2`, `HallAlgebra.not_isBongartzExactSeq_a2_m12`: hereditariness, global Hom-separation, coordinate criterion, strict degeneration, and positive versus negative Bongartz cancelling-module realizations for $A_2$.

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Riedtmann 1986](https://doi.org/10.24033/asens.1508), *Degenerations for representations of quivers with relations*; [Bongartz 1996](https://doi.org/10.1006/aima.1996.0053), *On Degenerations and Extensions of Finite Dimensional Modules*


### Elliptic Hall Algebra, Positive-Slope Half-Algebras, and Floor-Step Exponents

`PaperLib.RepresentationTheory.HallAlgebra.EllipticHall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/HallAlgebra/EllipticHall.lean) · 152 public theorems · 26 definitions · 1,085 lines

Flags: 1 formalization caveat

This module formalizes planar lattice half-plane geometry and empty lattice triangles, floor-step exponent combinatorics and pole-at-zero regularity criteria, and the algebraic structure factors, ribbon and complete generator recursions, central specialization cancellations, and positive-slope half-subalgebra cones $\mathcal{A}^{(r)}$ of the Burban–Schiffmann elliptic Hall algebra.

**Main declarations**

- `EllipticHallAlgebra.InUpperHalfPlane`, `EllipticHallAlgebra.InLowerHalfPlane`, `EllipticHallAlgebra.latticeGcd`, `EllipticHallAlgebra.IsPrimitiveLatticePoint`, `EllipticHallAlgebra.primitiveRayDir`, `EllipticHallAlgebra.latticeCross`, `EllipticHallAlgebra.latticeCrossBilin`, `EllipticHallAlgebra.AreCollinearLatticePoints`, `EllipticHallAlgebra.InOpenLatticeTriangleInterior`, `EllipticHallAlgebra.HasAtLeastTwoPrimitiveEdges`, `EllipticHallAlgebra.IsEmptyLatticeTriangle`, `EllipticHallAlgebra.triangleGcdFactor`
- `EllipticHallAlgebra.floorStepExponent`, `EllipticHallAlgebra.floorStepSuffixSum`, `EllipticHallAlgebra.ellipticHallBoxFactor`, `EllipticHallAlgebra.reducedBoxFactor`, `EllipticHallAlgebra.emptyTriangleCentralMultiplier`, `EllipticHallAlgebra.reducedRibbonAux`, `EllipticHallAlgebra.reducedRibbonSeq`, `EllipticHallAlgebra.ribbonSeq`, `EllipticHallAlgebra.completeFromRibbonSum`, `EllipticHallAlgebra.collinearCentralQuotient`, `EllipticHallAlgebra.InPositiveHalfIndex`, `EllipticHallAlgebra.InZeroSlopeIndex`, `EllipticHallAlgebra.InNegativeHalfIndex`, `EllipticHallAlgebra.InSlopeHalfAlgebraIndex`

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Burban & Schiffmann 2012](https://doi.org/10.1215/00127094-1593263), *On the Hall algebra of an elliptic curve, I*; [Neguț 2013](https://doi.org/10.1093/imrn/rnt156), *The Shuffle Algebra Revisited*


### Categorical Extension Dimensions, Hereditary Categories, and Grothendieck--Euler Descent

`PaperLib.RepresentationTheory.HallAlgebra.EulerForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/HallAlgebra/EulerForm.lean) · 69 public theorems · 15 definitions · 773 lines

This module develops the homological extension-dimension and Grothendieck--Euler descent foundations for Ringel--Hall algebras directly on `Mathlib` and `TauCeti` carriers:

1. **Categorical Extension Dimensions and Hereditary Abelian Categories**: Defines `CategoryTheory.Abelian.extDim` ($\mathrm{rk}_k\,\mathrm{Ext}^n_{\mathcal{C}}(X, Y)$ via `Module.finrank` on `CategoryTheory.Abelian.Ext`), proves degree-$0$ identification with $\mathrm{rk}_k\,\mathrm{Hom}_{\mathcal{C}}(X, Y)$ and higher-degree vanishing above projective dimension bounds, introduces `CategoryTheory.Abelian.IsHereditary` (every object has projective dimension at most $1$), characterizes it via projectivity of subobjects of projectives (`isHereditary_iff_projective_of_mono`), bridges it to left hereditary rings (`isHereditary_moduleCat_iff`, `instIsHereditaryModuleCatOfRing`), instantiates it on `ModuleCat K` over any field `K`, and records concrete witnesses on `ModuleCat ℤ` and `ModuleCat (ZMod 4)`.
2. **Graded Extension-Dimension Functions and Truncated Euler Characteristics**: Defines `HallAlgebra.eulerChar`, `HallAlgebra.alternatingEulerSum`, `HallAlgebra.IsHereditaryExtDim`, `HallAlgebra.symmetricEulerChar`, `HallAlgebra.titsChar`, and `HallAlgebra.comapExtDim` on graded functions `h : ℕ → I → I → ℕ`, proves collapse of the alternating Euler sum to `eulerChar` under `IsHereditaryExtDim`, and bridges `CategoryTheory.Abelian.IsHereditary` to `HallAlgebra.IsHereditaryExtDim`.
3. **Symmetrized Bilinear Forms, Tits Quadratic Maps, and Grothendieck--Euler Descent**: Defines `HallAlgebra.symmetrizedBilinForm` and `HallAlgebra.titsQuadraticMap` on general $R$-bilinear maps together with polarization and homogeneity identities, defines `HallAlgebra.IsEulerDescent` along additive class homomorphisms `cls : I →+ K₀`, and proves exact-sequence additivity and universal factorization through `Algebra.GrothendieckAddGroup`.
4. **Finite Quiver Descent and Kronecker Non-Vacuity Witnesses**: Constructs `HallAlgebra.quiverExtDim` and `HallAlgebra.natCastDimVecHom` on any finite quiver `(Q : Type u) [Quiver.{v} Q] [Fintype Q] [∀ a b : Q, Fintype (a ⟶ b)]`, proves descent to `TauCeti.eulerForm Q` (`HallAlgebra.isEulerDescent_eulerForm`), identifies the symmetrized and quadratic forms with `TauCeti.titsPolarForm Q` and `TauCeti.titsForm Q`, bridges to `TauCeti.dimVector` on `TauCeti.QuiverRep k Q`, and establishes non-vacuity and non-tautology witnesses on `TauCeti.Quiver.Kronecker Bool`.

**Main declarations**

- `CategoryTheory.Abelian.extDim`, `CategoryTheory.Abelian.IsHereditary`, `CategoryTheory.Abelian.isHereditary_iff_projective_of_mono`, `CategoryTheory.Abelian.isHereditary_moduleCat_iff`, `CategoryTheory.Abelian.instIsHereditaryModuleCatOfRing`, `CategoryTheory.Abelian.instIsHereditaryModuleCat`, `CategoryTheory.Abelian.isHereditary_moduleCat_int`, `CategoryTheory.Abelian.not_isHereditary_moduleCat_zmod_four`
- `HallAlgebra.eulerChar`, `HallAlgebra.alternatingEulerSum`, `HallAlgebra.IsHereditaryExtDim`, `HallAlgebra.symmetricEulerChar`, `HallAlgebra.titsChar`, `HallAlgebra.comapExtDim`
- `HallAlgebra.symmetrizedBilinForm`, `HallAlgebra.titsQuadraticMap`, `HallAlgebra.IsEulerDescent`, `HallAlgebra.grothendieckLiftLinearMap`, `HallAlgebra.grothendieckPulledEulerForm`
- `HallAlgebra.quiverExtDim`, `HallAlgebra.natCastDimVecHom`, `HallAlgebra.isEulerDescent_eulerForm`, `HallAlgebra.eulerChar_quiverExtDim_dimVector`

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Kirillov 2016](https://doi.org/10.1090/gsm/174), *Quiver Representations and Quiver Varieties*; [Ringel 1990](https://doi.org/10.1007/bf01231516), *Hall algebras and quantum groups*


### Vector Spaces over $\mathbb{F}_1$, Structural Operations, and Scalar Extension

`PaperLib.RepresentationTheory.HallAlgebra.F1VectorSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/HallAlgebra/F1VectorSpace.lean) · 88 public theorems · 45 definitions · 1,099 lines

Finite-dimensional vector spaces over $\mathbb{F}_1$ (`F1Vect`), modeled as finite pointed sets `(V, 0_V)` with morphisms injective on the complement of their kernel (Szczesny, Jun–Sistko, Kleinau): dimension formulas, subspaces, quotients, kernels, images, cokernels, mono-epi isomorphism factorization, direct sums, lack of categorical binary products/coproducts, smash-product tensor products, dual maps, and exact faithful scalar extension to `ModuleCat K`.

**Main declarations**

- `PaperLib.F1Quiver.F1Vect`, `PaperLib.F1Quiver.F1Vect.of`, `PaperLib.F1Quiver.F1Vect.toPointed`, `PaperLib.F1Quiver.F1Vect.BasisElem`, `PaperLib.F1Quiver.F1Vect.dim`, `PaperLib.F1Quiver.F1Vect.dim_def`, `PaperLib.F1Quiver.F1Vect.dim_add_one_eq_card`, `PaperLib.F1Quiver.F1Vect.zeroSpace`, `PaperLib.F1Quiver.F1Vect.oneSpace`: $\mathbb{F}_1$-vector spaces, basis elements, and dimension.
- `PaperLib.F1Quiver.F1LinearMap`, `PaperLib.F1Quiver.F1LinearMap.id`, `PaperLib.F1Quiver.F1LinearMap.comp`, `PaperLib.F1Quiver.F1LinearMap.zero`: $\mathbb{F}_1$-linear maps and categorical instances on `F1Vect`.
- `PaperLib.F1Quiver.F1Subspace`, `PaperLib.F1Quiver.F1Subspace.toF1Vect`, `PaperLib.F1Quiver.F1Subspace.subtype`, `PaperLib.F1Quiver.F1Subspace.quotient`, `PaperLib.F1Quiver.F1Subspace.mkQ`, `PaperLib.F1Quiver.F1LinearMap.ker`, `PaperLib.F1Quiver.F1LinearMap.range`, `PaperLib.F1Quiver.F1LinearMap.coker`, `PaperLib.F1Quiver.F1LinearMap.factorIso`, `PaperLib.F1Quiver.F1LinearMap.mkQ_comp_factorIso_comp_subtype`: subspaces, quotients, and factorization.
- `PaperLib.F1Quiver.F1Vect.directSum`, `PaperLib.F1Quiver.F1Vect.inl`, `PaperLib.F1Quiver.F1Vect.inr`, `PaperLib.F1Quiver.F1Vect.fst`, `PaperLib.F1Quiver.F1Vect.snd`, `PaperLib.F1Quiver.F1Vect.dim_directSum`, `PaperLib.F1Quiver.not_hasBinaryProducts_F1Vect`, `PaperLib.F1Quiver.not_hasBinaryCoproducts_F1Vect`, `PaperLib.F1Quiver.F1Vect.tensor`, `PaperLib.F1Quiver.F1Vect.tmul`, `PaperLib.F1Quiver.F1Vect.tensorMap`, `PaperLib.F1Quiver.F1Vect.braiding`, `PaperLib.F1Quiver.F1Vect.dim_tensor`, `PaperLib.F1Quiver.F1Vect.tensorEquivSmash`: direct sums, lack of binary (co)products, and tensor/smash.
- `PaperLib.F1Quiver.F1LinearMap.dualMap`, `PaperLib.F1Quiver.F1LinearMap.dualMap_dualMap`, `PaperLib.F1Quiver.F1LinearMap.dualMap_id`, `PaperLib.F1Quiver.F1LinearMap.dualMap_comp`, `PaperLib.F1Quiver.F1Vect.dualEquiv`: dual maps and contravariant self-equivalence.
- `PaperLib.F1Quiver.scalarExtSpace`, `PaperLib.F1Quiver.scalarExtBasis`, `PaperLib.F1Quiver.finrank_scalarExtSpace`, `PaperLib.F1Quiver.scalarExtMap`, `PaperLib.F1Quiver.scalarExtFunctor`, `PaperLib.F1Quiver.scalarExtFunctor_faithful`, `PaperLib.F1Quiver.ker_scalarExtMap`, `PaperLib.F1Quiver.range_scalarExtMap`, `PaperLib.F1Quiver.F1ShortExact`, `PaperLib.F1Quiver.F1ShortExact.shortExact_scalarExt`: exact faithful scalar extension to `ModuleCat K`.

**Literature-linked results**

- *theorem, exact match* — Szczesny's category Vect(F_1) of finite-dimensional F_1-vector spaces, dimension |V \ {0}|, kernel/image/cokernel, exact sequences, and scalar extension functor - ⊗_{F_1} k. (7 declarations; Szczesny 2011)
- *theorem, exact match* — Cardinality-dimension formula, faithfulness of scalar extension to k-vector spaces, preservation of kernels and images, and exactness of scalar extension on short exact sequences over F_1. (5 declarations; Szczesny 2011)

**Sources**: Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Szczesny 2011](https://doi.org/10.1093/imrn/rnr113), *Representations of Quivers Over F1 and Hall Algebras*


### Polynomial Bosonic Fock Space, Divided-Power Exponentials, and Normal-Ordered Vertex Modes

`PaperLib.RepresentationTheory.HallAlgebra.FockHeisenberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/HallAlgebra/FockHeisenberg.lean) · 52 public theorems · 9 definitions · 876 lines

This module constructs the polynomial bosonic Fock-space Weyl–Heisenberg algebra over $\mathbb{Q}$, divided-power Heisenberg exponential sequences together with their Cauchy convolution, scalar derivation, and bosonic exchange identities in any unital associative $\mathbb{Q}$-algebra, and degree-filtered normal-ordered vertex-operator modes in $\mathrm{End}_{\mathbb{Q}}(\mathcal{F})$.

**Main declarations**

- `FockSpaceHeisenberg.FockSpace`, `FockSpaceHeisenberg.fockLowerEnd`, `FockSpaceHeisenberg.fockRaiseEnd`, `FockSpaceHeisenberg.fockWeight`, `FockSpaceHeisenberg.HasFockShift`: polynomial Fock space $(\mathbb{N} \to_0 \mathbb{N}) \to \mathbb{Q}$, lowering and raising Weyl–Heisenberg endomorphisms, multi-index weighted degree, and degree-shift locality.
- `FockSpaceHeisenberg.fockLowerEnd_comm`, `FockSpaceHeisenberg.fockRaiseEnd_comm`, `FockSpaceHeisenberg.fockLowerEnd_fockRaiseEnd_comm`: canonical Weyl–Heisenberg commutation relations on the polynomial Fock space.
- `FockSpaceHeisenberg.fockExpAux`, `FockSpaceHeisenberg.fockExp`, `FockSpaceHeisenberg.fockExp_zero_seq`, `FockSpaceHeisenberg.fockExp_scale`, `FockSpaceHeisenberg.fockExp_mul_add`, `FockSpaceHeisenberg.lie_fockExp_of_scalar`, `FockSpaceHeisenberg.lie_fockExp_right_of_scalar`, `FockSpaceHeisenberg.fockExp_exchange`, `FockSpaceHeisenberg.fockExp_sq_one_sub_pow`: divided-power Heisenberg exponential sequences in a $\mathbb{Q}$-algebra, scaling, Cauchy convolution, scalar derivations, bosonic exchange, and closed-form rational evaluation of $\exp\bigl(\sum_{m \ge 1} (1 - x^m)^2 z^m / m\bigr)$.
- `FockSpaceHeisenberg.fockVertexTrunc`, `FockSpaceHeisenberg.fockVertexMode`, `FockSpaceHeisenberg.lie_fockVertexMode_of_commute_left`, `FockSpaceHeisenberg.lie_fockVertexMode_of_commute_right`: truncated and degree-stabilized normal-ordered vertex-operator modes and their Lie brackets with finite-shift operators.

**Sources**: [Frenkel & Ben-Zvi 2004](https://doi.org/10.1090/surv/088), *Vertex Algebras and Algebraic Curves*; [Kac 1990](https://doi.org/10.1017/cbo9780511626234), *Infinite-Dimensional Lie Algebras*; [Nakajima 1999](https://doi.org/10.1090/ulect/018), *Lectures on Hilbert Schemes of Points on Surfaces*


### Framed Quiver Representations and Nakajima Quiver Variety Dimension Identities

`PaperLib.RepresentationTheory.HallAlgebra.FramedQuiver` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/HallAlgebra/FramedQuiver.lean) · 41 public theorems · 12 definitions · 528 lines

This module develops doubled framed quiver representations on `TauCeti.QuiverRep` together with the representation, framing, gauge, cotangent doubled, weight-defect, and expected complex and real dimension invariants of Nakajima quiver varieties directly on `(Q : Type u) [Quiver.{v} Q]`, proves Hamiltonian symplectic-reduction, Cartan self-pairing, framing biadditivity, quadratic gauge-shift, and `Qᵒᵖ` orientation-invariance identities, establishes `Module.finrank` vector-space dimension bridges over fields, and evaluates the Kronecker quiver invariants on `TauCeti.Quiver.Kronecker Bool`.

**Main declarations**

- `Quiver.FramedQuiverRep`, `Quiver.FramedQuiverRep.zero`, `Quiver.FramedQuiverRep.gaugeDimVec`, `Quiver.FramedQuiverRep.framingDimVec`: doubled framed quiver representations built on `TauCeti.QuiverRep` and their integer gauge and framing dimension vectors.
- `Quiver.repSpaceDim`, `Quiver.framingPairing`, `Quiver.framingBilinMap`, `Quiver.gaugeDim`, `Quiver.doubledRepDim`, `Quiver.nakajimaDefect`, `Quiver.nakajimaExpectedDim`, `Quiver.nakajimaRealDim`: Nakajima quiver variety dimension invariants.
- `Quiver.titsForm_eq_gaugeDim_sub_repSpaceDim`, `Quiver.titsPolarForm_self_eq_two_mul_gaugeDim_sub_repSpaceDim`, `Quiver.nakajimaExpectedDim_eq_doubledRepDim_sub_two_gaugeDim`, `Quiver.nakajimaExpectedDim_eq_two_framingPairing_sub_titsPolarForm`, `Quiver.nakajimaRealDim_eq_two_doubledRepDim_sub_four_gaugeDim`: symplectic-reduction and Cartan self-pairing dimension identities.
- `Quiver.framingPairing_add_right`, `Quiver.framingPairing_add_left`, `Quiver.nakajimaDefect_add_right`, `Quiver.nakajimaDefect_add_left`, `Quiver.nakajimaExpectedDim_add_left`: framing biadditivity and quadratic gauge-shift expansions.
- `Quiver.repSpaceDim_opposite`, `Quiver.titsForm_opposite`, `Quiver.doubledRepDim_opposite`, `Quiver.nakajimaDefect_opposite`, `Quiver.nakajimaExpectedDim_opposite`: orientation invariance under arrow reversal `Qᵒᵖ`.
- `Quiver.repSpaceDim_dimVector_eq_finrank`, `Quiver.framingPairing_dimVec_eq_finrank`, `Quiver.gaugeDim_dimVector_eq_finrank`: vector-space `Module.finrank` bridges over fields.

**Sources**: [Kirillov 2016](https://doi.org/10.1090/gsm/174), *Quiver Representations and Quiver Varieties*; [Nakajima 1999](https://doi.org/10.1090/ulect/018), *Lectures on Hilbert Schemes of Points on Surfaces*; [Nakajima 1994](https://doi.org/10.1215/s0012-7094-94-07613-8), *Instantons on ALE spaces, quiver varieties, and Kac-Moody algebras*; [Nakajima 1998](https://doi.org/10.1215/s0012-7094-98-09120-7), *Quiver varieties and Kac-Moody algebras*


### Jing Hall–Littlewood Vertex and Half-Vertex Operators on Bosonic Fock Space

`PaperLib.RepresentationTheory.HallAlgebra.HallLittlewoodVertex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/HallAlgebra/HallLittlewoodVertex.lean) · 16 public theorems · 9 definitions · 745 lines

Flags: 2 formalization caveats

Concrete Jing Hall–Littlewood vertex operators $Q_n(x; q)$ and elementary half-vertex operators $E_n(x), E_r^*(x; q)$ on the multi-color bosonic Fock space `MvPolynomial (ℕ+ × X) K` over a characteristic-zero field `K`: quadratic and adjacent $q$-commutation relations, exact Fock-space adjointness, rectangular power action, and the dual vertical-strip Pieri action indexed by Young diagrams.

**Main declarations**

- `BosonicVertex.hlRaiseSeq`, `BosonicVertex.hlLowerSeq`, `BosonicVertex.hlVertexMode`, `BosonicVertex.hlHalfE`, `BosonicVertex.hlHalfEStar`, `BosonicVertex.hlVertexMode_vac`.
- `BosonicVertex.hlVertexMode_quad_comm`, `BosonicVertex.hlVertexMode_adj_comm`, `BosonicVertex.bosonicFockInner_hlHalfE_left`, `BosonicVertex.hlHalfEStar_mul_hlVertexMode`, `BosonicVertex.hlHalfEStar_hlVertexModeProd_vac`, `BosonicVertex.hlHalfEStar_hlVertexMode_pow_vac`.
- `BosonicVertex.hlVertexModeDiagram`, `BosonicVertex.decIsVerticalStrip`, `BosonicVertex.verticalStripSubdiagrams`, `BosonicVertex.mem_verticalStripSubdiagrams`, `BosonicVertex.hlHalfEStar_hlVertexModeDiagram_vac`, `BosonicVertex.hlVertexMode_zero_mul_one_ne_comm`.

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Kac 1990](https://doi.org/10.1017/cbo9780511626234), *Infinite-Dimensional Lie Algebras*; [Jing 1991](https://doi.org/10.1016/0001-8708(91)90072-f), *Vertex operators and Hall-Littlewood symmetric functions*


### Feigin–Odesskii Shuffle Product and Burban–Schiffmann Realizations

`PaperLib.RepresentationTheory.HallAlgebra.ShuffleProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/HallAlgebra/ShuffleProduct.lean) · 43 public theorems · 12 definitions · 835 lines

This module formalizes:

1. **Symmetrization, rational shuffle seeds, and the Feigin–Odesskii shuffle product**: symmetric functions `IsSymmetricFn`, unnormalized symmetrization `symmetrize`, rational seed numerators `rationalShuffleSeed` and their symmetrizations `symmetrizedShuffleSeed` built on `EllipticHallAlgebra.floorStepExponent`, slope-shift equivariance, block-permutation invariance via `Equiv.Perm.finSumPerm`, pre-shuffle associativity along `finAddAssocEquiv`, left and right symmetrization absorption, full Feigin–Odesskii shuffle associativity, and a non-commutativity witness for an asymmetric mixing kernel.
2. **Burban–Schiffmann elliptic Hall realizations and positive-slope half-subalgebras**: the predicate `IsEllipticHallRealization` encoding the central-charge, collinear, empty-triangle, and primitive-ray Newton relations in an arbitrary associative ring, functorial pushforward along ring homomorphisms, denominator cancellation under the framed-sheaf $(q^r, 1)$ and Fock $(1, q^{-1})$ central specializations, the positive-slope half-subalgebra `slopeHalfSubalgebra`, intertwining propagation from generators, and explicit existence and non-existence examples over $\mathbb{Q}$.

**Main declarations**

- `EllipticHallAlgebra.IsSymmetricFn`, `EllipticHallAlgebra.symmetrize`, `EllipticHallAlgebra.isSymmetricFn_symmetrize`, `EllipticHallAlgebra.symmetrize_mul_of_isSymmetricFn`, `EllipticHallAlgebra.symmetrize_of_isSymmetricFn`, `EllipticHallAlgebra.symmetrize_symmetrize`
- `EllipticHallAlgebra.rationalShuffleSeed`, `EllipticHallAlgebra.symmetrizedShuffleSeed`, `EllipticHallAlgebra.symmetrizedShuffleSeed_add_mul`
- `EllipticHallAlgebra.finBlockLeft`, `EllipticHallAlgebra.finBlockRight`, `EllipticHallAlgebra.finAddAssocEquiv`, `EllipticHallAlgebra.shuffleCrossFactor`, `EllipticHallAlgebra.preShuffle`, `EllipticHallAlgebra.shuffleProd`, `EllipticHallAlgebra.preShuffle_assoc`, `EllipticHallAlgebra.shuffleProd_symmetrize_left`, `EllipticHallAlgebra.shuffleProd_symmetrize_right`, `EllipticHallAlgebra.shuffleProd_assoc`, `EllipticHallAlgebra.exists_shuffleProd_ne_comm`
- `EllipticHallAlgebra.IsEllipticHallRealization`, `EllipticHallAlgebra.IsEllipticHallRealization.map`, `EllipticHallAlgebra.IsEllipticHallRealization.collinear_framed_cancel`, `EllipticHallAlgebra.IsEllipticHallRealization.collinear_fock_cancel`, `EllipticHallAlgebra.slopeHalfSubalgebra`, `EllipticHallAlgebra.intertwines_slopeHalfSubalgebra_of_generators`, `EllipticHallAlgebra.exists_isEllipticHallRealization`, `EllipticHallAlgebra.exists_not_isEllipticHallRealization`

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Feigin & Odesskii 1998](https://doi.org/10.1090/trans2/185/04), *Vector bundles on an elliptic curve and Sklyanin algebras*; [Schiffmann & Vasserot 2010](https://doi.org/10.1112/s0010437x10004872), *The elliptic Hall algebra, Cherednik Hecke algebras and Macdonald polynomials*; [Feigin & Tsymbaliuk 2011](https://doi.org/10.1215/21562261-1424875), *Equivariant K-theory of Hilbert schemes via shuffle algebra*


