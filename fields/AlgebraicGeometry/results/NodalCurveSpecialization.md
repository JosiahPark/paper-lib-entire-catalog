# Nodal Curve Specialization

Area `PaperLib.AlgebraicGeometry.NodalCurveSpecialization` of DeepMind's PaperLib: 6 modules, 202 public theorems, 53 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DualGraphSmoothing/Clutching` | 34 | External Clutching Jacobians and Rank Upper Bounds |
| `DualGraphSmoothing/Smoothing` | 30 | Dual-Graph Chip-Firing Picard Groups and Smoothing Divisor Pushforward |
| `DualGraphSmoothing/TailContraction` | 50 | Valence-One Tail Contraction and Tree-Quotient Smoothing |
| `NodePicard` | 40 | Milnor Unit Patching, Mayer--Vietoris Picard Descent, and Pinched Nodal Tori |
| `SectionMultidegree` | 13 | Section Multidegrees, Generic-Fiber Specialization, and Cohomology Witnesses |
| `SpecialFiberType` | 35 | Special-Fiber Numerical Types and Vertical-Horizontal Multidegree Specialization |

### External Clutching Jacobians and Rank Upper Bounds

`PaperLib.AlgebraicGeometry.NodalCurveSpecialization.DualGraphSmoothing.Clutching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/NodalCurveSpecialization/DualGraphSmoothing/Clutching.lean) · 34 public theorems · 6 definitions · 578 lines

Develops divisor pushforward and degree-zero projection on externally clutched dual graphs `G₁.clutch G₂`, establishes the compact-type degree-zero Jacobian splitting $\mathrm{Pic}^0(G_1 \vee G_2) \simeq_{\mathbb{Z}} \mathrm{Pic}^0(G_1) \times \mathrm{Pic}^0(G_2)$, proves the Baker–Norine rank upper bound under external clutching, and exhibits a strict rank-drop witness on a single vertex clutched to `cycle 3`.

**Main declarations**

- `TauCeti.DualGraph.clutchDivisorSum`, `TauCeti.DualGraph.clutchDegZeroProj`, `TauCeti.DualGraph.halfEdgeLink_clutch_inl_inl`, `TauCeti.DualGraph.halfEdgeLink_clutch_inr_inr`, `TauCeti.DualGraph.halfEdgeLink_clutch_inl_inr`, `TauCeti.DualGraph.halfEdgeLink_clutch_inr_inl`, `TauCeti.DualGraph.prinDiv_clutch_comp_inl`, `TauCeti.DualGraph.prinDiv_clutch_comp_inr`, `TauCeti.DualGraph.map_clutchDegZeroProj_prinSubmodule`, `TauCeti.DualGraph.clutchPicZeroEquiv`, `TauCeti.DualGraph.bakerNorineRank_clutch_le`.
- `TauCeti.DualGraph.addMarking`, `TauCeti.DualGraph.nontrivial_vertex_clutch_singleVertex_cycle_three`, `TauCeti.DualGraph.bakerNorineRank_clutch_singleVertex_cycle_three_lt`.

**Literature-linked results**

- *theorem, close match* — Proves the compact-type degree-zero Jacobian isomorphism Pic^0(G_1 v G_2) = Pic^0(G_1) x Pic^0(G_2), the Baker–Norine rank upper bound under external clutching, and strict rank-drop witnesses. (34 declarations; Baker 2008; Baker & Norine 2007; Caporaso 2008)

**Sources**: [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Baker 2008](https://doi.org/10.2140/ant.2008.2.613), *Specialization of linear systems from curves to graphs*; [Baker & Norine 2007](https://doi.org/10.1016/j.aim.2007.04.012), *Riemann–Roch and Abel–Jacobi theory on a finite graph*; [Caporaso 2008](https://doi.org/10.1353/ajm.2008.0000), *Néron models and compactified Picard schemes over the moduli stack of stable curves*


### Dual-Graph Chip-Firing Picard Groups and Smoothing Divisor Pushforward

`PaperLib.AlgebraicGeometry.NodalCurveSpecialization.DualGraphSmoothing.Smoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/NodalCurveSpecialization/DualGraphSmoothing/Smoothing.lean) · 30 public theorems · 7 definitions · 434 lines

Upgrades chip-firing divisor theory on `TauCeti.DualGraph` to $\mathbb{Z}$-linear Picard and degree-zero Jacobian quotients and proves how half-edge link multiplicities, total degree, effectivity, canonical divisors, and principal divisors behave under `TauCeti.DualGraph.smoothing`, together with the Kodaira $I_3$ partial-smoothing counterexample.

**Main declarations**

- `TauCeti.DualGraph.divDegLinear`, `TauCeti.DualGraph.prinDivLinear`, `TauCeti.DualGraph.prinSubmodule`, `TauCeti.DualGraph.Pic`, `TauCeti.DualGraph.picDeg`, `TauCeti.DualGraph.picZeroSubmodule`: $\mathbb{Z}$-linear chip-firing Picard and Jacobian API.
- `TauCeti.DualGraph.smoothingPushforward`, `TauCeti.DualGraph.halfEdgeLink_smoothing_of_ne`, `TauCeti.DualGraph.halfEdgeLink_smoothing_self_add`, `TauCeti.DualGraph.divDeg_smoothingPushforward`, `TauCeti.DualGraph.smoothingPushforward_nonneg`, `TauCeti.DualGraph.smoothingPushforward_surjective`, `TauCeti.DualGraph.smoothingPushforward_canonicalDivisor`, `TauCeti.DualGraph.smoothingPushforward_prinDiv_comp`, `TauCeti.DualGraph.smoothingPushforward_prinDiv_notMem_prinSubmodule_cycle_three`.

**Literature-linked results**

- *theorem, close match* — Proves preservation of total degree, effectivity, and canonical divisors under dual-graph smoothing, compatibility on vertex-summed principal divisors, and failure of naive Picard descent on partial smoothing of the 3-cycle. (30 declarations; Baker 2008; Baker & Norine 2007; Caporaso 2008)

**Sources**: [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Baker 2008](https://doi.org/10.2140/ant.2008.2.613), *Specialization of linear systems from curves to graphs*; [Baker & Norine 2007](https://doi.org/10.1016/j.aim.2007.04.012), *Riemann–Roch and Abel–Jacobi theory on a finite graph*; [Lorenzini 1989](https://doi.org/10.1007/bf01455069), *Arithmetical graphs*; [Caporaso 2008](https://doi.org/10.1353/ajm.2008.0000), *Néron models and compactified Picard schemes over the moduli stack of stable curves*


### Valence-One Tail Contraction and Tree-Quotient Smoothing

`PaperLib.AlgebraicGeometry.NodalCurveSpecialization.DualGraphSmoothing.TailContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/NodalCurveSpecialization/DualGraphSmoothing/TailContraction.lean) · 50 public theorems · 8 definitions · 636 lines

Defines `contractTailPushforward` and `contractTailExtend` on a dual graph with a valence-one tail, proves Picard and degree-zero Jacobian isomorphisms together with unconditional Baker–Norine rank invariance under tail contraction, and deduces triviality of tree Jacobians ($b_1(G) = 0$) and smoothing rank monotonicity whenever `G.smoothing S` is a tree (in particular for full smoothing).

**Main declarations**

- `TauCeti.DualGraph.contractTailPushforward`, `TauCeti.DualGraph.contractTailExtend`, `TauCeti.DualGraph.halfEdgeLink_contractTail`, `TauCeti.DualGraph.contractTailPicEquiv`, `TauCeti.DualGraph.contractTailPicZeroEquiv`, `TauCeti.DualGraph.bakerNorineRank_contractTailPushforward`.
- `TauCeti.DualGraph.mem_prinSubmodule_iff_divDeg_eq_zero_of_firstBetti_eq_zero`, `TauCeti.DualGraph.picZeroSubmodule_eq_bot_of_firstBetti_eq_zero`, `TauCeti.DualGraph.picDegLinearEquivOfFirstBettiEqZero`, `TauCeti.DualGraph.bakerNorineRank_eq_max_divDeg_of_firstBetti_eq_zero`, `TauCeti.DualGraph.smoothingPicMapOfFirstBettiEqZero`, `TauCeti.DualGraph.bakerNorineRank_le_smoothing_of_firstBetti_eq_zero`, `TauCeti.DualGraph.smoothingUnivPicMap`, `TauCeti.DualGraph.bakerNorineRank_smoothingPushforward_univ`, `TauCeti.DualGraph.bakerNorineRank_le_smoothing_univ`.
- `TauCeti.DualGraph.singleEdgeTree`, `TauCeti.DualGraph.nontrivial_vertex_singleEdgeTree`, `TauCeti.DualGraph.valence_singleEdgeTree`, `TauCeti.DualGraph.firstBetti_singleEdgeTree`, `TauCeti.DualGraph.picZeroSubmodule_singleEdgeTree`, `TauCeti.DualGraph.bakerNorineRank_contractTailPushforward_singleEdgeTree`.

**Literature-linked results**

- *theorem, close match* — Proves Picard and Jacobian isomorphisms and exact Baker–Norine rank invariance under valence-one tail contraction, triviality of tree Jacobians (b_1 = 0), and Baker–Norine rank bounds under tree-quotient smoothing. (50 declarations; Baker 2008; Baker & Norine 2007)

**Sources**: [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Baker 2008](https://doi.org/10.2140/ant.2008.2.613), *Specialization of linear systems from curves to graphs*; [Baker & Norine 2007](https://doi.org/10.1016/j.aim.2007.04.012), *Riemann–Roch and Abel–Jacobi theory on a finite graph*


### Milnor Unit Patching, Mayer--Vietoris Picard Descent, and Pinched Nodal Tori

`PaperLib.AlgebraicGeometry.NodalCurveSpecialization.NodePicard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/NodalCurveSpecialization/NodePicard.lean) · 40 public theorems · 24 definitions · 977 lines

For a fiber-product ring $A = A_1 \times_C A_2$ (`RingHom.pullback f g`) along commutative ring homomorphisms $f : A_1 \to C$ and $g : A_2 \to C$ with $g$ surjective, this module develops Milnor unit patching of invertible modules, the Mayer--Vietoris Picard connecting homomorphism, and the contrast between the local Picard triviality of a split node and the multiplicative $\mathbb{G}_m$ Picard torus of a self-pinched nodal curve.

**Main declarations**

- `CommRing.Pic.mapRingEquiv`, `CommRing.Pic.subsingleton_prod`: Picard equivalences and products.
- `RingHom.milnorPatchedModule`, `RingHom.milnorPatchedModuleOneEquiv`, `RingHom.milnorPatchedMul`, `RingHom.milnorPatchedMulEquiv`, `RingHom.milnorPatchedModule_invertible`, `RingHom.milnorPicConnectingHom`: Milnor unit patching modules and connecting homomorphism.
- `RingHom.milnorPatchedFstEquiv`, `RingHom.milnorPatchedSndEquiv`, `RingHom.milnorPicConnectingHom_eq_one_iff`, `RingHom.ker_milnorPicConnectingHom`, `RingHom.exists_milnorPatchedModule_equiv_of_free_baseChange`, `RingHom.range_milnorPicConnectingHom`, `RingHom.milnorPicQuotEquivKer`, `RingHom.milnorPicQuotEquivOfSubsingleton`: base-change trivializations and Mayer--Vietoris exactness.
- `NodeAlgebra.pullbackAlgEquiv`, `NodeAlgebra.units_map_branchValues_surjective`, `NodeAlgebra.milnorPicConnectingHom_eq_one`, `NodeAlgebra.subsingleton_pic`, `NodeAlgebra.subsingleton_pic_rat`: split-node Milnor presentation and Picard triviality.
- `Polynomial.evalZeroOne`, `Polynomial.evalZeroOne_surjective`, `Polynomial.pinchedNodalPullbackAlgEquiv`, `Polynomial.pinchedNodalTorusHom`, `Polynomial.pinchedNodalTorusHom_injective`, `Polynomial.range_pinchedNodalTorusHom`, `Polynomial.pinchedNodalPicEquivUnits`, `Polynomial.pinchedNodalTorusHom_rat_two_ne_one`, `Polynomial.nontrivial_pic_pinchedNodalSubalgebra_rat`: self-pinched nodal Milnor presentation, multiplicative Picard torus, and $\mathbb{Q}$-separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves invertibility and tensor multiplicativity of Milnor-patched modules, Mayer–Vietoris exactness for Picard groups, Picard triviality of split nodes, and the G_m Picard torus isomorphism for pinched nodal curves. (40 declarations; Milnor 1972; Bosch, Lütkebohmert & Raynaud 1990; Caporaso 2008)

**Sources**: [Milnor 1972](https://doi.org/10.1515/9781400881796), *Introduction to Algebraic K-Theory*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Caporaso 2008](https://doi.org/10.1353/ajm.2008.0000), *Néron models and compactified Picard schemes over the moduli stack of stable curves*


### Section Multidegrees, Generic-Fiber Specialization, and Cohomology Witnesses

`PaperLib.AlgebraicGeometry.NodalCurveSpecialization.SectionMultidegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/NodalCurveSpecialization/SectionMultidegree.lean) · 13 public theorems · 1 definitions · 742 lines

Proves section multidegree localization, unit weight, and numerical degree `1`; constructs `genericFiberSpecializeMultidegree` over a DVR; and exhibits `[Nontrivial]` witnesses.

**Main declarations**

- `weilSpecialFiberMultidegree_ofPoint_eq_single_of_section`, `genericFiberSpecializeMultidegree`, `degree_specialFiberNumericalType_of_section_closure`, `not_hasFiniteSpecialFiberCohomology_affineLine_powerSeries`.

**Literature-linked results**

- *theorem, exact match* — Proves unit-component localization and multiplicity/weight 1 for closures of DVR sections, effectivity preservation and principal-divisor verticality under specialization, and P1_{k[[t]]} / A1_{k[[t]]} witnesses. (13 declarations; Baker 2008; Liu 2002; Bosch, Lütkebohmert & Raynaud 1990)

**Sources**: [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Baker 2008](https://doi.org/10.2140/ant.2008.2.613), *Specialization of linear systems from curves to graphs*


### Special-Fiber Numerical Types and Vertical-Horizontal Multidegree Specialization

`PaperLib.AlgebraicGeometry.NodalCurveSpecialization.SpecialFiberType` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/NodalCurveSpecialization/SpecialFiberType.lean) · 35 public theorems · 7 definitions · 715 lines

Flags: 1 formalization caveat

On a proper, flat, regular, Noetherian integral scheme `toBase : X ⟶ Spec (.of R)` of coheight at most two over a one-dimensional local ring `(R, (π))` (`π` regular, `toBase η_X ≠ closedPoint R`), the special-fiber components `C_i = closure {i}` carry reduced `ResidueField R`-structures, multiplicities `m_i ≥ 1`, constant-field weights `w_i ≥ 1`, genera `g_i`, and intersection matrix `A`.

**Main declarations**

- `AlgebraicGeometry.Scheme.closureComponentGenus`, `AlgebraicGeometry.Scheme.Hom.specialFiberGenus_eq_closureComponentGenus`, and `AlgebraicGeometry.Scheme.Hom.HasFiniteSpecialFiberCohomology`.
- `picSpecialFiberMultidegree` and `picWeightedSpecialFiberMultidegree`.
- `weilSpecialFiberMultidegree`, `weilWeightedSpecialFiberMultidegree`, and `classGroupWeightedSpecialFiberMultidegree`.

**Literature-linked results**

- *theorem, exact match* — Proves constant-field weight divisibility, agreement of line-bundle and Weil multidegrees on regular models, principal-divisor annihilation into the intersection kernel, and nonnegativity on horizontal prime divisors. (35 declarations; Liu 2002; Bosch, Lütkebohmert & Raynaud 1990; Lorenzini 1989; Baker 2008)

**Sources**: [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Lorenzini 1989](https://doi.org/10.1007/bf01455069), *Arithmetical graphs*; [Baker 2008](https://doi.org/10.2140/ant.2008.2.613), *Specialization of linear systems from curves to graphs*


