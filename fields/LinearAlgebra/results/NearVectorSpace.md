# Near Vector Space

Area `PaperLib.LinearAlgebra.NearVectorSpace` of DeepMind's PaperLib: 7 modules, 476 public theorems, 80 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 96 | Left Near-Vector Spaces, Induced Near-Fields, and André's Subspace Theorem |
| `CoordinateSpace` | 37 | Coordinate Near-Vector Spaces and Distributive Coordinate Subgroups |
| `Decomposition` | 63 | Regularity, Compatibility Classes, and André's Decomposition Theorem |
| `Dickson` | 40 | Dickson Coupling Near-Fields |
| `Dimension` | 74 | Scalar Linear Independence, Scalar Bases, Dimension, and Element Dimension |
| `Homomorphism` | 72 | Morphisms and Isomorphisms of Left Near-Vector Spaces |
| `ScalarGroup` | 94 | Scalar Groups, Left Near-Fields, and Distributive Division Subrings |

### Left Near-Vector Spaces, Induced Near-Fields, and André's Subspace Theorem

`PaperLib.LinearAlgebra.NearVectorSpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NearVectorSpace/Basic.lean) · 96 public theorems · 9 definitions · 1,341 lines

Flags: 1 formalization caveat

Foundational theory of left near-vector spaces over a scalar group, André's induced near-field addition on quasi-kernel vectors, and near-subspaces under standard Lean axioms:

1. **Quasi-kernel and left near-vector spaces (`NearVectorSpace.quasiKernel`, `NearVectorSpace`)**: the quasi-kernel $Q(V) = \{v \in V \mid \forall \alpha, \beta \in F,\; \exists \gamma \in F,\; \alpha \cdot v + \beta \cdot v = \gamma \cdot v\}$, the `NearVectorSpace F V` typeclass over a `ScalarGroup F`, scalar-action laws (zero, negation, subtraction, finite sums, zero-product dichotomy, left/right cancellation, inversion laws), quasi-kernel invariance under scaling and negation, finite-sum generation by $Q(V)$, and canonical constructors `NearVectorSpace.ofModule` (from any `Module D V` over a `DivisionRing D`) and `NearVectorSpace.ofSubsingleton` / `NearVectorSpace.instSubsingleton`.
2. **Induced addition and André's induced near-field (`NearVectorSpace.addAt`, `NearVectorSpace.InducedNearField`)**: for $u \in Q(V) \setminus \{0\}$, the induced scalar addition $+_u$ characterized by $(\alpha +_u \beta) \cdot u = \alpha \cdot u + \beta \cdot u$, its associativity, commutativity, additive identity `0`, negation by `ScalarGroup.signConj`, left distributivity, and scaling formula $\alpha +_{\lambda \cdot u} \beta = ((\alpha \lambda) +_u (\beta \lambda)) \lambda^{-1}$; the bundled wrapper `NearVectorSpace.InducedNearField F u hu hu0` carrying canonical `GroupWithZero` and `LeftNearField` instances together with its multiplicative equivalence to `F`.
3. **Near-subspaces and André's Subspace Theorem (`NearSubspace`)**: additive subgroups closed under scalar multiplication, carrying `SetLike`, `AddSubgroupClass`, `SMulMemClass`, `CompleteLattice`, and `NearSubspace.span`; André's Subspace Theorem `NearSubspace.closure_inter_quasiKernel` showing $\langle W \cap Q(V) \rangle = W$, inducing `NearSubspace.instNearVectorSpace : NearVectorSpace F W` with `NearSubspace.quasiKernel_coe` and `NearSubspace.addAt_coe`.
4. **Nontrivial witness**: realization of `NearVectorSpace.ofModule` on `ℚ × ℚ` over `ℚ`, evaluation of induced addition, and a proper nontrivial near-subspace.

**Main declarations**

- `NearVectorSpace.quasiKernel`, `NearVectorSpace.quasiKernel_def`, `NearVectorSpace.mem_quasiKernel_iff`
- `NearVectorSpace`, `NearVectorSpace.smul_zero`, `NearVectorSpace.smul_neg`, `NearVectorSpace.smul_sub`, `NearVectorSpace.smul_finset_sum`, `NearVectorSpace.smul_eq_zero_iff`, `NearVectorSpace.smul_ne_zero`, `NearVectorSpace.smul_left_cancel`, `NearVectorSpace.smul_right_cancel`, `NearVectorSpace.inv_smul_smul`, `NearVectorSpace.smul_inv_smul`, `NearVectorSpace.inv_smul_eq_iff`, `NearVectorSpace.smul_eq_iff_eq_inv_smul`
- `NearVectorSpace.zero_mem_quasiKernel`, `NearVectorSpace.smul_mem_quasiKernel`, `NearVectorSpace.neg_mem_quasiKernel`, `NearVectorSpace.exists_list_sum_quasiKernel`, `NearVectorSpace.quasiKernel_eq_univ_of_module`, `NearVectorSpace.ofModule`, `NearVectorSpace.ofSubsingleton`, `NearVectorSpace.instSubsingleton`
- `NearVectorSpace.addAt`, `NearVectorSpace.addAt_spec`, `NearVectorSpace.addAt_eq_iff`, `NearVectorSpace.addAt_assoc`, `NearVectorSpace.addAt_comm`, `NearVectorSpace.zero_addAt`, `NearVectorSpace.addAt_zero`, `NearVectorSpace.signConj_addAt_self`, `NearVectorSpace.addAt_signConj_self`, `NearVectorSpace.mul_addAt`, `NearVectorSpace.addAt_smul`
- `NearVectorSpace.InducedNearField`, `NearVectorSpace.InducedNearField.equiv`, `NearVectorSpace.InducedNearField.mulEquiv`, `NearVectorSpace.InducedNearField.instGroupWithZero`, `NearVectorSpace.InducedNearField.instAddCommGroup`, `NearVectorSpace.InducedNearField.instLeftNearField`
- `NearSubspace`, `NearSubspace.span`, `NearSubspace.closure_inter_quasiKernel`, `NearSubspace.instNearVectorSpace`, `NearSubspace.quasiKernel_coe`, `NearSubspace.mem_quasiKernel_coe_iff`, `NearSubspace.addAt_coe`
- `NearVectorSpace.ratProd`, `NearVectorSpace.ratProd_addAt`

**Sources**: [Pilz 1977](https://doi.org/10.1016/s0304-0208(08)x7135-x), *Near-Rings: The Theory and its Applications*; [Meldrum 1985](https://openalex.org/W2048383653), *Near-rings and their links with groups*; [Howell 2015](https://doi.org/10.1080/00927872.2014.900689), *On Subspaces and Mappings of Near-vector Spaces*; [Howell & Meyer 2014](https://doi.org/10.1016/j.jalgebra.2013.09.019), *Near-vector spaces determined by finite fields*


### Coordinate Near-Vector Spaces and Distributive Coordinate Subgroups

`PaperLib.LinearAlgebra.NearVectorSpace.CoordinateSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NearVectorSpace/CoordinateSpace.lean) · 37 public theorems · 5 definitions · 780 lines

Theory of canonical coordinate near-vector spaces over a left near-field `F` under standard Lean axioms:

1. **One-dimensional coordinate space (`NearVectorSpace.self`)**: every left near-field `F` is a near-vector space over itself with `quasiKernel F F = Set.univ`, induced addition `addAt F u α β = (α * u + β * u) * u⁻¹` (agreeing with addition in `F` at `u = 1`, and globally if and only if `u` is distributive).
2. **Ambient action on the induced near-field (`NearVectorSpace.inducedNearField`)**: for a nonzero quasi-kernel vector `u ∈ quasiKernel F V`, the scalar action `α • x = ⟨α * x.val⟩` makes `InducedNearField F u hu hu0` a left near-vector space over `F` with `quasiKernel = Set.univ` and `addAt F (1 : InducedNearField F u hu hu0) α β = addAt F u α β`.
3. **Finitely-supported coordinate space (`NearVectorSpace.finsupp`)**: the finitely-supported function space `ι →₀ F` is a near-vector space over `F` generated by singletons `Finsupp.single i c ∈ quasiKernel F (ι →₀ F)`, with `addAt F (Finsupp.single i 1) α β = α + β`.
4. **Distributive coordinate subgroup and quasi-kernel characterization (`NearVectorSpace.distributiveFinsupp`, `NearVectorSpace.mem_quasiKernel_finsupp_iff`)**: the additive subgroup of vectors `k : ι →₀ F` whose entries lie in the distributive locus `LeftNearField.DistributiveSubring F` forms a left `DistributiveSubring F`-module, and `x ∈ quasiKernel F (ι →₀ F)` if and only if `x = lam • k` for some `lam : F` and some `k ∈ distributiveFinsupp F ι` (with `addAt F (δ • k) α β = (α * δ + β * δ) * δ⁻¹` for nonzero `k` and `δ ≠ 0`). We also record the corresponding ambient `F`-near-vector space structure and quasi-kernel characterization on `ι →₀ InducedNearField F u hu hu0`.
5. **Non-trivial coordinate witness**: over the proper finite Dickson near-field of order `9`, `Fin 2 →₀ F` admits a nonzero distributive vector and a vector outside the quasi-kernel, whereas over any division ring `distributiveFinsupp D ι = ⊤`.

**Main declarations**

- `NearVectorSpace.self`, `NearVectorSpace.instSelf`, `NearVectorSpace.quasiKernel_self`, `NearVectorSpace.addAt_self_eq`, `NearVectorSpace.addAt_self_one`, `NearVectorSpace.addAt_self_eq_add_iff`
- `NearVectorSpace.instSMulInducedNearField`, `NearVectorSpace.instSMulWithZeroInducedNearField`, `NearVectorSpace.smul_inducedNearField_val`, `NearVectorSpace.inducedNearField`, `NearVectorSpace.instInducedNearField`, `NearVectorSpace.quasiKernel_inducedNearField`, `NearVectorSpace.addAt_inducedNearField_eq`, `NearVectorSpace.addAt_inducedNearField_one`
- `NearVectorSpace.finsupp_smul_add`, `NearVectorSpace.finsupp_mul_smul`, `NearVectorSpace.finsupp_one_smul`, `NearVectorSpace.finsupp_signElem_smul`, `NearVectorSpace.single_mem_quasiKernel`, `NearVectorSpace.finsupp`, `NearVectorSpace.instFinsupp`, `NearVectorSpace.addAt_single_one`
- `NearVectorSpace.distributiveFinsupp`, `NearVectorSpace.distributiveFinsupp_def`, `NearVectorSpace.mem_distributiveFinsupp_iff`, `NearVectorSpace.instModuleDistributiveFinsupp`, `NearVectorSpace.distributiveFinsupp_coe_smul`, `NearVectorSpace.distributiveFinsupp_smul_apply`, `NearVectorSpace.smul_mem_quasiKernel_of_mem_distributiveFinsupp`, `NearVectorSpace.mem_quasiKernel_finsupp_iff`, `NearVectorSpace.addAt_finsupp_distributive`, `NearVectorSpace.addAt_finsupp_smul_distributive`, `NearVectorSpace.distributiveFinsupp_eq_top_of_divisionRing`
- `NearVectorSpace.smul_finsuppInducedNearField_eq`, `NearVectorSpace.finsuppInducedNearField`, `NearVectorSpace.instFinsuppInducedNearField`, `NearVectorSpace.quasiKernel_finsuppInducedNearField`, `NearVectorSpace.mem_quasiKernel_finsuppInducedNearField_iff`, `NearVectorSpace.addAt_finsuppInducedNearField_distributive`, `NearVectorSpace.addAt_finsuppInducedNearField_smul_distributive`
- `NearVectorSpace.exists_proper_leftNearField_finsupp_witness`

**Sources**: [Pilz 1977](https://doi.org/10.1016/s0304-0208(08)x7135-x), *Near-Rings: The Theory and its Applications*; [Meldrum 1985](https://openalex.org/W2048383653), *Near-rings and their links with groups*; [Howell & Meyer 2014](https://doi.org/10.1016/j.jalgebra.2013.09.019), *Near-vector spaces determined by finite fields*; [Howell 2015](https://doi.org/10.1080/00927872.2014.900689), *On Subspaces and Mappings of Near-vector Spaces*


### Regularity, Compatibility Classes, and André's Decomposition Theorem

`PaperLib.LinearAlgebra.NearVectorSpace.Decomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NearVectorSpace/Decomposition.lean) · 63 public theorems · 15 definitions · 1,302 lines

Structure theory of left near-vector spaces via quasi-kernel addition fibers, compatibility, regularity, and André's Regular Decomposition Theorem under standard Lean axioms:

1. **Quasi-kernel addition fibers (`NearVectorSpace.quasiKernelAt`)**: the additive subgroup $Q_u(V) = \{0\} \cup \{v \in Q(V) \setminus \{0\} \mid +_v = +_u\}$, left-coset criterion $+_ {\lambda u} = +_{\gamma u} \iff \gamma^{-1} \lambda \in (F_u)_{\mathfrak{d}}$, conjugation $(F_{\lambda u})_{\mathfrak{d}} \simeq+* (F_u)_{\mathfrak{d}}$, left $(F_u)_{\mathfrak{d}}$-module structure on $Q_u(V)$, and subspace/morphism transport.
2. **Compatibility and regularity (`NearVectorSpace.Compatible`, `NearVectorSpace.IsRegular`)**: compatibility on $Q(V) \setminus \{0\}$ characterized by $+_u = +_{\mu v}$, the quotient `NearVectorSpace.CompatClass F V`, and regularity with coordinate-space and equivalence results.
3. **André's Regular Decomposition Theorem (`NearVectorSpace.IsMaximalRegular`, `NearVectorSpace.IsRegularDecompFamily`)**: existence and uniqueness of the canonical internal direct sum decomposition into maximal regular near-subspaces indexed by `NearVectorSpace.CompatClass F V`.
4. **Concrete non-regular witness (`NearVectorSpace.CubicTwistZMod5`)**: the cubic-twisted action $\alpha \cdot (x, y) = (\alpha x, \alpha^3 y)$ on $\mathbb{Z}/5\mathbb{Z} \times \mathbb{Z}/5\mathbb{Z}$ over $\mathbb{Z}/5\mathbb{Z}$, failing regularity and admitting a two-component regular decomposition family.

**Main declarations**

- `NearVectorSpace.quasiKernelAt`, `NearVectorSpace.mem_quasiKernelAt_iff_forall_addAt`, `NearVectorSpace.addAt_smul_eq_addAt_smul_iff`, `NearVectorSpace.addAt_smul_eq_iff_isDistributiveElem`, `NearVectorSpace.inducedNearFieldDistributiveRingEquiv`, `NearVectorSpace.instModuleDistributiveSubringQuasiKernelAt`, `NearVectorSpace.quasiKernelAtSmulEquiv`, `NearSubspace.coe_quasiKernelAt`, `NearVectorSpaceEquiv.map_mem_quasiKernelAt_iff`
- `NearVectorSpace.Compatible`, `NearVectorSpace.compatible_iff_exists_addAt_eq`, `NearVectorSpace.QuasiKernelNZ`, `NearVectorSpace.compatibleSetoid`, `NearVectorSpace.CompatClass`, `NearVectorSpace.IsRegular`, `NearVectorSpace.isRegular_iff_forall_exists_addAt_eq`, `NearVectorSpace.isRegular_finsupp`, `NearVectorSpace.isRegular_iff_quasiKernel_eq_smul_quasiKernelAt`
- `NearVectorSpace.IsMaximalRegular`, `NearVectorSpace.IsRegularDecompFamily`, `NearVectorSpace.compatClassSubspace`, `NearVectorSpace.directSum_isInternal_compatClassSubspace`, `NearVectorSpace.quasiKernel_compatClassSubspace`, `NearVectorSpace.isMaximalRegular_compatClassSubspace`, `NearVectorSpace.exists_isRegularDecompFamily`, `NearVectorSpace.eq_compatClassSubspace_of_isMaximalRegular`, `NearVectorSpace.isRegularDecompFamily_equiv_compatClass`
- `NearVectorSpace.CubicTwistZMod5`, `NearVectorSpace.not_isRegular_cubicTwistZMod5`, `NearVectorSpace.cubicTwistZMod5Subspace`, `NearVectorSpace.isRegularDecompFamily_cubicTwistZMod5`, `NearVectorSpace.exists_nonRegular_nearVectorSpace`

**Sources**: [Pilz 1977](https://doi.org/10.1016/s0304-0208(08)x7135-x), *Near-Rings: The Theory and its Applications*; [Meldrum 1985](https://openalex.org/W2048383653), *Near-rings and their links with groups*; [Howell & Meyer 2014](https://doi.org/10.1016/j.jalgebra.2013.09.019), *Near-vector spaces determined by finite fields*; [Howell 2015](https://doi.org/10.1080/00927872.2014.900689), *On Subspaces and Mappings of Near-vector Spaces*


### Dickson Coupling Near-Fields

`PaperLib.LinearAlgebra.NearVectorSpace.Dickson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NearVectorSpace/Dickson.lean) · 40 public theorems · 10 definitions · 740 lines

Construction of Dickson left near-fields by twisting multiplication on a division ring via a Dickson coupling, the subgroup-parity construction of Dickson couplings, characterization of their distributive locus, and the classical proper finite Dickson near-field of order `9`:

1. **Dickson couplings (`DicksonCoupling`)**: maps `φ : D → D ≃+* D` on a division ring `D` satisfying `φ 0 = RingEquiv.refl D` and the cocycle law `φ (x * φ x y) z = φ x (φ y z)` for `x ≠ 0`, `y ≠ 0` (which forces `φ 1 = RingEquiv.refl D`).
2. **Subgroup-parity couplings (`DicksonCoupling.ofSubgroup`)**: given an involutive ring automorphism `ψ : D ≃+* D` and a subgroup `H ≤ Dˣ` preserved by `ψ` such that any product of two elements outside `H` lies in `H`, the parity map sending `0` and elements of `H` to `RingEquiv.refl D` and elements outside `H` to `ψ` forms a `DicksonCoupling`.
3. **Dickson near-fields (`DicksonNearField`)**: the carrier wrapper `DicksonNearField φ` equipped with addition from `D`, twisted multiplication `a * b = ⟨a.val * φ a.val b.val⟩`, and twisted inversion `a⁻¹ = ⟨(φ a.val).symm a.val⁻¹⟩`, forming a `LeftNearField` whenever `DicksonCoupling φ` holds, together with a characterization of its distributive elements.
4. **Order-9 witness (`DicksonNearField.F9NearField`)**: over `F9 := QuadraticAlgebra (ZMod 3) (-1) 0` with conjugation `ψ(z) = z ^ 3` and the index-`2` subgroup of squares `H ≤ F9ˣ`, the resulting Dickson near-field of cardinality `9` is a genuine left near-field that fails right distributivity and whose distributive locus equals the prime subfield `ZMod 3`.

**Main declarations**

- `DicksonCoupling`, `DicksonCoupling.map_zero_apply`, `DicksonCoupling.map_one`, `DicksonCoupling.map_one_apply`
- `DicksonCoupling.couplingOfSubgroup`, `DicksonCoupling.couplingOfSubgroup_zero`, `DicksonCoupling.couplingOfSubgroup_of_mem`, `DicksonCoupling.couplingOfSubgroup_of_notMem`, `DicksonCoupling.couplingOfSubgroup_unit_of_mem`, `DicksonCoupling.couplingOfSubgroup_unit_of_notMem`, `DicksonCoupling.ofSubgroup`
- `DicksonNearField`, `DicksonNearField.ext`, `DicksonNearField.equiv`, `DicksonNearField.addEquiv`, `DicksonNearField.map_inv_val`, `DicksonNearField.instLeftNearField`
- `DicksonNearField.isDistributiveElem_of_forall_apply`, `DicksonNearField.apply_eq_of_isDistributiveElem`, `DicksonNearField.apply_eq_of_exists_add_refl`, `DicksonNearField.isDistributiveElem_couplingOfSubgroup_iff`
- `DicksonNearField.F9`, `DicksonNearField.f9Squares`, `DicksonNearField.f9Coupling`, `DicksonNearField.F9NearField`, `DicksonNearField.f9NearFieldLeftNearField`, `DicksonNearField.f9NearField_card`, `DicksonNearField.f9NearField_not_right_distrib`, `DicksonNearField.f9NearField_isDistributiveElem_iff`

**Sources**: [Pilz 1977](https://doi.org/10.1016/s0304-0208(08)x7135-x), *Near-Rings: The Theory and its Applications*; [Meldrum 1985](https://openalex.org/W2048383653), *Near-rings and their links with groups*; [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields*; [Dickson 1905](https://doi.org/10.1090/s0002-9947-1905-1500706-2), *Definitions of a Group and a Field by Independent Postulates*; [Howell & Meyer 2014](https://doi.org/10.1016/j.jalgebra.2013.09.019), *Near-vector spaces determined by finite fields*


### Scalar Linear Independence, Scalar Bases, Dimension, and Element Dimension

`PaperLib.LinearAlgebra.NearVectorSpace.Dimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NearVectorSpace/Dimension.lean) · 74 public theorems · 7 definitions · 1,451 lines

Dimension theory for left near-vector spaces over a scalar group under standard Lean axioms:

1. **Quasi-kernel spans and scalar linear independence**: finitely-supported `F`-combinations via `addAt`, singleton spans, `ScalarLinearIndependent`, `ScalarLinearIndepOn`, `IsScalarBasis`, unique coordinates `repr`, `directSum_isInternal_span`, and `isScalarBasis_finsupp_single`.
2. **Artin lifting and Zorn existence**: `ScalarLinearIndepOn.insert`, `ScalarLinearIndepOn.exists_maximal_extension`, and `exists_scalarBasis`.
3. **Steinitz exchange and cardinal invariance**: finite exchange, cardinal invariance (`IsScalarBasis.card_eq_of_isScalarBasis`), `nearDim`, equivalence invariance, monotonicity, `Subsingleton` characterization, coordinate dimensions, and `Module.rank` match.
4. **Element dimension and regular-decomposition additivity**: `elemDim`, single-element minimal decomposition (`exists_finset_quasiKernel_sum_span_directSum`), `elemDim_eq_nearDim_span`, `elemDim_coe`, and `elemDim_directSum_of_isRegularDecompFamily`.
5. **Nontrivial non-regular witness**: `nearDim = 2` and `elemDim ⟨1, 1⟩ = 2` on `CubicTwistZMod5`.

**Main declarations**

- `NearSubspace.comap`, `NearVectorSpace.mem_span_iff_finsupp`, `NearVectorSpace.mem_span_singleton_iff`, `NearSubspace.comap_subtypeHom_span_singleton`
- `NearVectorSpace.ScalarLinearIndependent`, `NearVectorSpace.ScalarLinearIndepOn`, `NearVectorSpace.IsScalarBasis`, `NearVectorSpace.IsScalarBasis.repr`, `NearVectorSpace.IsScalarBasis.directSum_isInternal_span`, `NearVectorSpace.exists_scalarBasis`, `NearVectorSpace.IsScalarBasis.card_eq_of_isScalarBasis`
- `NearVectorSpace.nearDim`, `NearVectorSpace.nearDim_eq_of_equiv`, `NearVectorSpace.nearDim_finsupp`, `NearVectorSpace.nearDim_eq_rank_of_divisionRing`
- `NearVectorSpace.elemDim`, `NearVectorSpace.exists_finset_quasiKernel_sum_span_directSum`, `NearVectorSpace.elemDim_eq_nearDim_span`, `NearVectorSpace.elemDim_coe`, `NearVectorSpace.elemDim_directSum_of_isRegularDecompFamily`

**Sources**: [Pilz 1977](https://doi.org/10.1016/s0304-0208(08)x7135-x), *Near-Rings: The Theory and its Applications*; [Meldrum 1985](https://openalex.org/W2048383653), *Near-rings and their links with groups*; [Howell 2015](https://doi.org/10.1080/00927872.2014.900689), *On Subspaces and Mappings of Near-vector Spaces*; [Howell & Meyer 2014](https://doi.org/10.1016/j.jalgebra.2013.09.019), *Near-vector spaces determined by finite fields*


### Morphisms and Isomorphisms of Left Near-Vector Spaces

`PaperLib.LinearAlgebra.NearVectorSpace.Homomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NearVectorSpace/Homomorphism.lean) · 72 public theorems · 23 definitions · 858 lines

Homomorphisms $(\theta, \eta)$, $F$-linear maps, isomorphisms, and $F$-isomorphisms of left near-vector spaces over scalar groups, together with preservation of quasi-kernels and induced additions, kernel and range near-subspaces, canonical subspace embeddings, bridges with standard linear maps over division rings, and concrete realizations on $\mathbb{Q} \times \mathbb{Q}$ under standard Lean axioms:

1. **Homomorphisms and $F$-linear maps (`NearVectorSpaceHom`, `NearVectorSpaceLinearMap`)**: bundled additive homomorphisms $\theta \colon V_1 \to^+ V_2$ intertwined with a multiplicative isomorphism of scalar groups $\eta \colon F_1 \simeq^* F_2$ via $\theta(\alpha \cdot v) = \eta(\alpha) \cdot \theta(v)$, specializing at $\eta = \mathrm{id}_F$ to $F$-linear maps (`NearVectorSpaceLinearMap F V₁ V₂`). Includes `FunLike` and `AddMonoidHomClass` instances, identity `NearVectorSpaceHom.id`, composition `NearVectorSpaceHom.comp`, and unit-group extension `NearVectorSpaceHom.ofUnitsMulEquiv`.
2. **Isomorphisms and $F$-isomorphisms (`NearVectorSpaceEquiv`, `NearVectorSpaceLinearEquiv`)**: bundled additive equivalences $\theta \colon V_1 \simeq^+ V_2$ satisfying $\theta(\alpha \cdot v) = \eta(\alpha) \cdot \theta(v)$, specializing at $\eta = \mathrm{id}_F$ to $F$-isomorphisms (`NearVectorSpaceLinearEquiv F V₁ V₂`). Includes `EquivLike` and `AddEquivClass` instances, `toNearVectorSpaceHom`, reflexivity, symmetry, transitivity, bijective promotion `NearVectorSpaceEquiv.ofBijective`, and unit-group extension `NearVectorSpaceEquiv.ofUnitsMulEquiv`.
3. **Quasi-kernel and induced-addition transport**: invariance of `NearVectorSpace.quasiKernel` under homomorphisms (`NearVectorSpaceHom.map_mem_quasiKernel`) and equivalences (`NearVectorSpaceEquiv.mem_quasiKernel_iff`), and transport of André's induced addition `NearVectorSpace.addAt` (`NearVectorSpaceHom.addAt_map`, `NearVectorSpaceEquiv.addAt_map`, `NearVectorSpaceLinearEquiv.addAt_map`).
4. **Kernels, ranges, subspace maps, and division-ring module bridges**: kernel near-subspaces `NearVectorSpaceHom.ker` (`ker_eq_bot_iff_injective`), range near-subspaces `NearVectorSpaceHom.range` (`range_eq_top_iff_surjective`), canonical inclusion `NearSubspace.subtypeHom`, top isomorphism `NearSubspace.topEquiv`, and canonical correspondences with `LinearMap` and `LinearEquiv` over division rings.
5. **Nontrivial witnesses**: the coordinate-swap $F$-automorphism on $\mathbb{Q} \times \mathbb{Q}$ transporting the quasi-kernel and induced addition, together with the first coordinate projection showing a strictly intermediate kernel and sharpness of the non-vanishing hypothesis $\theta(u) \ne 0$ in `NearVectorSpaceHom.addAt_map`.

**Main declarations**

- `NearVectorSpaceHom`, `NearVectorSpaceLinearMap`, `NearVectorSpaceHom.ext`, `NearVectorSpaceHom.coe_mk`, `NearVectorSpaceHom.toAddMonoidHom_eq_coe`, `NearVectorSpaceHom.map_add`, `NearVectorSpaceHom.map_zero`, `NearVectorSpaceHom.map_neg`, `NearVectorSpaceHom.map_sub`, `NearVectorSpaceHom.map_smul`, `NearVectorSpaceHom.map_sum`, `NearVectorSpaceHom.ofUnitsMulEquiv`, `NearVectorSpaceHom.id`, `NearVectorSpaceHom.comp`
- `NearVectorSpaceEquiv`, `NearVectorSpaceLinearEquiv`, `NearVectorSpaceEquiv.ext`, `NearVectorSpaceEquiv.toNearVectorSpaceHom`, `NearVectorSpaceEquiv.toNearVectorSpaceHom_injective`, `NearVectorSpaceEquiv.coe_toNearVectorSpaceHom`, `NearVectorSpaceEquiv.coe_mk`, `NearVectorSpaceEquiv.map_smul`, `NearVectorSpaceEquiv.refl`, `NearVectorSpaceEquiv.symm`, `NearVectorSpaceEquiv.trans`, `NearVectorSpaceEquiv.ofBijective`, `NearVectorSpaceEquiv.ofUnitsMulEquiv`
- `NearVectorSpaceHom.map_mem_quasiKernel`, `NearVectorSpaceEquiv.mem_quasiKernel_iff`, `NearVectorSpaceHom.addAt_map`, `NearVectorSpaceLinearMap.addAt_map`, `NearVectorSpaceEquiv.addAt_map`, `NearVectorSpaceLinearEquiv.addAt_map`
- `NearVectorSpaceHom.ker`, `NearVectorSpaceHom.mem_ker`, `NearVectorSpaceHom.ker_eq_bot_iff_injective`, `NearVectorSpaceHom.range`, `NearVectorSpaceHom.mem_range`, `NearVectorSpaceHom.range_eq_top_iff_surjective`
- `NearSubspace.subtypeHom`, `NearSubspace.ker_subtypeHom`, `NearSubspace.range_subtypeHom`, `NearSubspace.topEquiv`
- `LinearMap.toNearVectorSpaceLinearMap`, `NearVectorSpaceLinearMap.toLinearMap`, `LinearEquiv.toNearVectorSpaceLinearEquiv`, `NearVectorSpaceLinearEquiv.toLinearEquiv`
- `NearVectorSpace.ratProdSwap`, `NearVectorSpace.ratProdSwap_addAt`, `NearVectorSpace.ratProdFst`, `NearVectorSpace.ratProdFst_addAt_at_zero_one`

**Sources**: [Pilz 1977](https://doi.org/10.1016/s0304-0208(08)x7135-x), *Near-Rings: The Theory and its Applications*; [Meldrum 1985](https://openalex.org/W2048383653), *Near-rings and their links with groups*; [Howell 2015](https://doi.org/10.1080/00927872.2014.900689), *On Subspaces and Mappings of Near-vector Spaces*


### Scalar Groups, Left Near-Fields, and Distributive Division Subrings

`PaperLib.LinearAlgebra.NearVectorSpace.ScalarGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/NearVectorSpace/ScalarGroup.lean) · 94 public theorems · 11 definitions · 1,019 lines

Foundational multiplicative and near-field theory of scalar groups, left near-fields, and their distributive division subrings:

1. **Scalar groups (`ScalarGroup`)**: a group with zero `(F, *, 1, 0)` equipped with a distinguished sign involution `signElem : F` such that the solution set of `x ^ 2 = 1` in `F` is `{1, signElem}` (allowing `signElem = 1` in characteristic `2`), together with the sign conjugation operator `ScalarGroup.signConj α = signElem * α`. We establish non-vanishing, involutivity, uniqueness of `signElem`, centrality `signElem * α = α * signElem`, product cancellation, preservation under multiplicative equivalences `F₁ ≃* F₂`, and the canonical zero-preserving equivalence `ScalarGroup.unitsMulEquivEquiv : (F₁ˣ ≃* F₂ˣ) ≃ (F₁ ≃* F₂)` induced by `Units.extendZeroMulEquiv`.
2. **Left near-fields (`LeftNearField`)**: types carrying an abelian group `(F, +, 0, -)`, a group with zero `(F, *, 1, 0)`, and left distributivity `α * (β + γ) = α * β + α * γ`, including the canonical instance `DivisionRing.toLeftNearField` on any division ring. We derive the unconditional sign laws, show that `(F, *, 1, 0, -1)` is a `ScalarGroup` with central `-1`, and deduce `HasDistribNeg F`.
3. **Distributive locus and right vector space structure**: we define the distributive predicate `LeftNearField.IsDistributiveElem`, the distributive set `LeftNearField.distributiveSet`, and the bundled subtype `LeftNearField.DistributiveSubring F` equipped with a canonical `DivisionRing` structure, prove its unit group embeds multiplicatively as `LeftNearField.distributiveUnitsSubgroup F`, show `distributiveSet D = Set.univ` with a ring equivalence `LeftNearField.distributiveSubringRingEquiv` for any division ring `D`, and equip `F` with a right `DistributiveSubring F`-vector space structure `Module (DistributiveSubring F)ᵐᵒᵖ F`.
4. **Benchmark checks and sharpness witnesses**: concrete nontrivial realizations on `ZMod 2` (`signElem = 1`), `ℚ` (`signElem = -1 ≠ 1`), the non-ring scalar group `WithZero (Multiplicative ℤ)`, and the non-scalar group with zero `WithZero (Multiplicative (ZMod 2 × ZMod 2))` where `x ^ 2 = 1` has four solutions.

**Main declarations**

- `ScalarGroup`, `ScalarGroup.signConj`, `ScalarGroup.signConj_def`
- `ScalarGroup.sq_eq_one_iff'`, `ScalarGroup.signElem_sq`, `ScalarGroup.signElem_mul_self`, `ScalarGroup.signElem_ne_zero`, `ScalarGroup.signElem_inv`, `ScalarGroup.isUnit_signElem`, `ScalarGroup.eq_signElem_of_sq_eq_one_iff`, `ScalarGroup.signElem_mul_comm`, `ScalarGroup.signConj_signConj`, `ScalarGroup.signConj_zero`, `ScalarGroup.signConj_one`, `ScalarGroup.signConj_signElem`, `ScalarGroup.signConj_mul_signConj`, `ScalarGroup.signConj_mul`, `ScalarGroup.mul_signConj`, `ScalarGroup.signConj_eq_zero_iff`, `ScalarGroup.signConj_injective`, `ScalarGroup.signConj_bijective`
- `MulEquiv.map_zero_of_groupWithZero`, `MulEquiv.map_signElem`, `MulEquiv.map_signConj`, `Units.extendZeroMulEquiv`, `ScalarGroup.unitsMulEquivEquiv`
- `LeftNearField`, `DivisionRing.toLeftNearField`, `LeftNearField.toScalarGroup`, `LeftNearField.toHasDistribNeg`
- `LeftNearField.IsDistributiveElem`, `LeftNearField.distributiveSet`, `LeftNearField.DistributiveSubring`, `LeftNearField.DistributiveSubring.instDivisionRing`, `LeftNearField.distributiveUnitsSubgroup`, `LeftNearField.distributiveUnitsMulEquiv`, `LeftNearField.distributiveSubringRingEquiv`, `LeftNearField.instRightModuleDistributiveSubring`
- `ScalarGroup.zmodTwo_signElem_eq_one`, `ScalarGroup.zmodTwo_signConj_eq_id`, `ScalarGroup.rat_signElem_eq_neg_one`, `ScalarGroup.rat_signElem_ne_one`, `ScalarGroup.instWithZeroMultiplicativeInt`, `ScalarGroup.not_exists_signElem_withZero_zmodTwo_prod`, `ScalarGroup.not_exists_scalarGroup_withZero_zmodTwo_prod`

**Sources**: [Pilz 1977](https://doi.org/10.1016/s0304-0208(08)x7135-x), *Near-Rings: The Theory and its Applications*; [Meldrum 1985](https://openalex.org/W2048383653), *Near-rings and their links with groups*; [Cohn 1995](https://doi.org/10.1017/cbo9781139087193), *Skew Fields*; [Howell & Meyer 2014](https://doi.org/10.1016/j.jalgebra.2013.09.019), *Near-vector spaces determined by finite fields*; [Dickson 1905](https://doi.org/10.1090/s0002-9947-1905-1500706-2), *Definitions of a Group and a Field by Independent Postulates*


