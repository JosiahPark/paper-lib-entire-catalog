# Tensor

Area `PaperLib.RepresentationTheory.Tensor` of DeepMind's PaperLib: 11 modules, 314 public theorems, 133 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgebraicEnvelope` | 16 | Algebraic Envelopes and Characteristic-Zero Linear Reductivity |
| `BinarySquare` | 25 | Binary Tensor-Square Subrepresentations and Characteristic-`2` Non-Splitting |
| `CharZeroSemisimple` | 24 | Semisimplicity of Tensor Products in Characteristic Zero (Chevalley's Theorem) |
| `External` | 41 | External Tensor Bifunctors, Character Coproducts, and Projective Scalar Kernels |
| `ExternalKunneth` | 24 | Künneth Formulas and Induction for External Tensor Products of Representations |
| `ExternalPi` | 29 | Indexed External Tensor Products and Product-Group Irreducible Classification |
| `Induction` | 46 | Multiplicative Tensor Induction: Functoriality, Contragredient Duality, and Group Transfer |
| `InductionCharacter` | 25 | Cycle-Product Character Formulas for Wreath and Subgroup Tensor Induction |
| `Power` | 54 | Indexed Tensor Equivalences, Functorial Tensor Powers, and Product Character Formulas |
| `ProjectiveIdeal` | 10 | Alperin–Benson Projective and Higman Relatively Projective Tensor Ideals |
| `Semisimple` | 20 | Chevalley's Theorem: Semisimplicity of Base Changes, Tensor Products, and Exterior Powers |

### Algebraic Envelopes and Characteristic-Zero Linear Reductivity

`PaperLib.RepresentationTheory.Tensor.AlgebraicEnvelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tensor/AlgebraicEnvelope.lean) · 16 public theorems · 12 definitions · 761 lines

Given `τ : Representation k G (Fin N → k)` over a field `k`, this module constructs its algebraic envelope (Zariski closure inside `GL_N`), establishes the lattice isomorphism between comodule subobjects and `G`-subrepresentations, and proves under standard Lean axioms that any finite-type affine algebraic group over an algebraically closed field of characteristic zero admitting a faithful completely reducible representation is linearly reductive.

**Public declarations** (extracted from source; the module docstring lists none)

`matrixPoint`, `basePointsRepresentation_matrixPoint`, `vanishingHopfIdeal`, `mem_vanishingHopfIdeal_iff`, `algebraicEnvelope`, `algebraicEnvelopeMk`, `algebraicEnvelopeMk_surjective`, `algebraicEnvelopePoint`, `algebraicEnvelopePoint_mk`, `algebraicEnvelopePoint_comp_mk`, `eq_zero_of_forall_algebraicEnvelopePoint_eq_zero`, `ofAlgebraicEnvelopeComodule`, `ofAlgebraicEnvelopeComodule_apply`, `subcomoduleEquivSubrepresentation`, `subcomoduleEquivSubrepresentation_toSubmodule`, `subcomoduleEquivSubrepresentation_symm_toSubmodule`, `isCompletelyReducible_iff_isSemisimpleRepresentation_ofAlgebraicEnvelopeComodule`, `algebraicEnvelopeStandardComodule`, `isFaithful_algebraicEnvelopeStandardComodule`, `ofAlgebraicEnvelopeComodule_standard`, `ofAlgebraicEnvelopeComodule_tensor`, `isCompletelyReducible_identityComponent_of_isCompletelyReducible`, `isLinearlyReductive_of_faithful_isCompletelyReducible_of_charZero`, `isLinearlyReductive_algebraicEnvelope_of_isSemisimple_of_charZero`

**Sources**: [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*; [Deligne & Milne 1982](https://doi.org/10.1007/978-3-540-38955-2_4), *Tannakian Categories*; [Chevalley 1968](https://openalex.org/W428594298), *Théorie des groupes de Lie : groupes algébriques : théorèmes généraux sur les algèbres de Lie*


### Binary Tensor-Square Subrepresentations and Characteristic-`2` Non-Splitting

`PaperLib.RepresentationTheory.Tensor.BinarySquare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tensor/BinarySquare.lean) · 25 public theorems · 10 definitions · 630 lines

This module studies the binary tensor square `ρ.tprod ρ` on `M ⊗[R] M` through the equivariant flip involution `TensorProduct.comm R M M`:

1. **Characteristic-free flip eigenspace subrepresentations**: the symmetric tensor submodule `TauCeti.symmetricTensors R M` (`+1`-eigenspace of the flip, over any commutative semiring) and the antisymmetric tensor submodule `TauCeti.antisymmetricTensors R M` (`-1`-eigenspace of the flip, over any commutative ring) are `G`-invariant, giving subrepresentations `Representation.symmetricTensorsSubrep` and `Representation.antisymmetricTensorsSubrep` of `ρ.tprod ρ`.
2. **Splitting away from characteristic `2`**: when `Invertible (2 : R)`, the two flip eigenspaces are complementary in `Subrepresentation (ρ.tprod ρ)` (`Representation.isCompl_symmetricTensorsSubrep_antisymmetricTensorsSubrep`), are canonically equivalent as representations to `ρ.symmetricPower 2` and `ρ.exteriorPower 2` (`Representation.symmetricTensorsSubrepEquiv`, `Representation.antisymmetricTensorsSubrepEquiv`), and induce the direct-product decomposition `Representation.tprodSelfEquivSymmetricExterior` identifying `ρ.tprod ρ` with `(ρ.symmetricPower 2).prod (ρ.exteriorPower 2)`.
3. **Characteristic-`2` coincidence and modular non-splitting**: when `(2 : R) = 0` (in particular for `[CharP R 2]`), `symmetricTensorsSubrep` and `antisymmetricTensorsSubrep` coincide. Over `ZMod 2` for the cyclic group `Multiplicative (ZMod 2)` acting on `ZMod 2 × ZMod 2` by coordinate swap (`Representation.swapRepF2`), `(swapRepF2.tprod swapRepF2).invariants` has dimension `2` whereas `((swapRepF2.symmetricPower 2).prod (swapRepF2.exteriorPower 2)).invariants` has dimension `3`, proving `IsEmpty` of equivariant equivalences despite identical dimension `4` and identical characters (`Representation.char_swapRepF2_tprod_eq`).

**Main declarations**

- `Representation.symmetricTensorsSubrep`, `Representation.antisymmetricTensorsSubrep`
- `Representation.isCompl_symmetricTensorsSubrep_antisymmetricTensorsSubrep`
- `Representation.symmetricTensorsSubrepEquiv`, `Representation.antisymmetricTensorsSubrepEquiv`, `Representation.tprodSelfEquivTensorSquare`, `Representation.tprodSelfEquivSymmetricExterior`
- `Representation.symmetricTensorsSubrep_eq_antisymmetricTensorsSubrep_of_two_eq_zero`, `Representation.symmetricTensorsSubrep_eq_antisymmetricTensorsSubrep`
- `Representation.swapRepF2`, `Representation.finrank_invariants_swapRepF2_tprod`, `Representation.finrank_invariants_swapRepF2_symmetricExterior`, `Representation.char_swapRepF2_tprod_eq`, `Representation.isEmpty_equiv_swapRepF2_tprod_symmetricExterior`

**Sources**: [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*


### Semisimplicity of Tensor Products in Characteristic Zero (Chevalley's Theorem)

`PaperLib.RepresentationTheory.Tensor.CharZeroSemisimple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tensor/CharZeroSemisimple.lean) · 24 public theorems · 13 definitions · 1,402 lines

This module proves Chevalley's theorem that the tensor product of finite-dimensional semisimple representations of an arbitrary group over a field of characteristic zero is again semisimple, together with base-change ascent/descent criteria, tensor-power and exterior-power corollaries, and a characteristic-two counterexample demonstrating sharpness of the characteristic-zero hypothesis. All results are proved under standard Lean axioms.

**Main Results**

- `Representation.isSemisimpleRepresentation_iff_isSemisimpleRing_range_asAlgebraHom`: a finite-dimensional representation `ρ` over a field `k` is semisimple if and only if the enveloping image algebra `AlgHom.range ρ.asAlgebraHom ⊆ End_k(V)` is a semisimple ring.
- `Representation.rangeAsAlgebraHomBaseChangeEquiv`: canonical `K`-algebra isomorphism `K ⊗[k] AlgHom.range ρ.asAlgebraHom ≃ₐ[K] AlgHom.range (ρ.baseChange K).asAlgebraHom`.
- `Representation.isSemisimpleRepresentation_of_baseChange`: semisimplicity descends along any field extension `K / k` in arbitrary characteristic.
- `Representation.isSemisimpleRepresentation_baseChange_of_perfectField`: semisimplicity ascends along any field extension `K / k` when `k` is a perfect field.
- `Representation.isSemisimpleRepresentation_tprod_of_isAlgClosed_of_charZero`: Chevalley's theorem over an algebraically closed field of characteristic zero, proved via the linearly reductive algebraic envelope of `ρ₁ ⊕ ρ₂`.
- `Representation.isSemisimpleRepresentation_tprod_of_charZero`: Chevalley's theorem over an arbitrary field of characteristic zero, obtained by base-changing to `AlgebraicClosure k` and descending.
- `Representation.isSemisimpleRepresentation_piTensorProduct_of_charZero`, `Representation.isSemisimpleRepresentation_tensorPower_of_charZero`, and `Representation.isSemisimpleRepresentation_exteriorPower_of_charZero`: semisimplicity of finite tensor products, tensor powers, and exterior powers in characteristic zero.
- `Representation.not_isSemisimpleRepresentation_tprod_standardGL2ZMod2`: sharpness witness in characteristic two showing that the tensor square of the irreducible standard representation of `GL₂(𝔽₂)` is not semisimple.

**Sources**: [Chevalley 1968](https://openalex.org/W428594298), *Théorie des groupes de Lie : groupes algébriques : théorèmes généraux sur les algèbres de Lie*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*; [Serre 2000](https://doi.org/10.1007/978-3-642-41978-2_32), *Sur la semi-simplicité des produits tensoriels de représentations de groupes*


### External Tensor Bifunctors, Character Coproducts, and Projective Scalar Kernels

`PaperLib.RepresentationTheory.Tensor.External` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tensor/External.lean) · 41 public theorems · 10 definitions · 589 lines

For a commutative semiring $k$, monoids $G$ and $H$, and $k$-linear representations $\rho : G \to \mathrm{End}_k(V)$ and $\sigma : H \to \mathrm{End}_k(W)$, the external tensor product $\rho \boxtimes \sigma : G \times H \to \mathrm{End}_k(V \otimes_k W)$ acts on pure tensors by $(\rho \boxtimes \sigma)(g, h)(v \otimes w) = \rho(g)(v) \otimes \sigma(h)(w)$.

**Main declarations**

- `Representation.externalTensor_comp_prodMap`: pullback identity $(\rho \boxtimes \sigma) \circ (\varphi \times \psi) = (\rho \circ \varphi) \boxtimes (\sigma \circ \psi)$.
- `Representation.externalTensorOfLinearCharacterEquiv`: $(G \times H)$-equivariant isomorphism $k_\chi \boxtimes k_\psi \simeq k_{\chi \cdot \psi}$ for linear characters $\chi : G \to k^\times$ and $\psi : H \to k^\times$.
- `Rep.externalTensor`, `Rep.externalTensorMap`, `Rep.externalTensorFunctor`, `Rep.resDiagExternalTensorIso`: categorical external tensor product, morphism action, curried bifunctor, and diagonal restriction isomorphism on `Rep`.
- `FDRep.externalTensor`, `FDRep.externalTensorMap`, `FDRep.externalTensorFunctor`, `FDRep.actionResDiagExternalTensorIso`, `FDRep.finrank_externalTensor`, `FDRep.char_externalTensor`: external tensor bifunctor, diagonal restriction isomorphism, rank multiplicativity, and character product formula on `FDRep`.
- `Representation.prod_ker_le_ker_externalTensor`, `Representation.mem_ker_externalTensor_iff`, `Representation.comap_inl_ker_externalTensor`, `Representation.comap_inr_ker_externalTensor`: projective scalar kernel characterization and coordinate kernel recovery.
- `Representation.zmodTwoSignCharacterRat`, `Representation.mem_ker_externalTensor_zmodTwoSignCharacterRat`, `Representation.not_mem_prod_ker_zmodTwoSignCharacterRat`, `Representation.prod_ker_lt_ker_externalTensor_zmodTwoSignCharacterRat`: sign linear character on $C_2 = \mathrm{Multiplicative}(\mathbb{Z}/2\mathbb{Z})$ over $\mathbb{Q}$ witnessing strict subgroup inclusion $\ker \rho \times \ker \sigma < \ker(\rho \boxtimes \sigma)$.

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*


### Künneth Formulas and Induction for External Tensor Products of Representations

`PaperLib.RepresentationTheory.Tensor.ExternalKunneth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tensor/ExternalKunneth.lean) · 24 public theorems · 17 definitions · 744 lines

Building on `TauCeti.RepresentationTheory.Tensor.External`, this module establishes the Künneth isomorphisms for coinvariants, invariants, intertwining spaces, and endomorphism algebras of external tensor products $\rho \boxtimes \sigma$, together with commutation of induction along product group homomorphisms $\varphi \times \psi$:

1. **Coinvariant and invariant Künneth isomorphisms**:
- $(V \otimes_k W)_{G \times H} \simeq_k V_G \otimes_k W_H$ over arbitrary commutative rings for monoid representations, natural in equivariant linear maps.
- $V^G \otimes_k W^H \simeq_k (V \otimes_k W)^{G \times H}$ over arbitrary fields (with no finiteness assumptions on $G$, $H$, $V$, or $W$), formulated both for monoid fixed submodules $\bigcap_{g \in G} \mathrm{Fix}(\rho(g))$ and for group invariant submodules `Representation.invariants`, with guarded dimension multiplicativity.
2. **External Hom Künneth factorization and endomorphism algebra isomorphism**:
- $\mathrm{Hom}_G(\rho_1, \rho_2) \otimes_k \mathrm{Hom}_H(\sigma_1, \sigma_2) \simeq_k \mathrm{Hom}_{G \times H}(\rho_1 \boxtimes \sigma_1, \rho_2 \boxtimes \sigma_2)$ over fields when $V_1$ and $W_1$ are finite-dimensional and $V_2$ and $W_2$ are arbitrary vector spaces, together with dimension multiplicativity when $V_2$ and $W_2$ are also finite-dimensional.
- Unital $k$-algebra isomorphism $\mathrm{End}_G(\rho) \otimes_k \mathrm{End}_H(\sigma) \simeq_k \mathrm{End}_{G \times H}(\rho \boxtimes \sigma)$ for finite-dimensional group representations.
3. **Commutation of induction with external tensor products**:
- Canonical $(G_2 \times H_2)$-equivariant $k$-linear isomorphism $\mathrm{Ind}_{\varphi \times \psi}(\rho \boxtimes \sigma) \simeq \mathrm{Ind}_\varphi(\rho) \boxtimes \mathrm{Ind}_\psi(\sigma)$ over arbitrary commutative rings, with explicit forward and inverse action on `IndV.mk` generators, naturality in both representations, and the bundled `Rep` isomorphism `Rep.indProdMapExternalTensorIso`.

**Main declarations**

- `Representation.externalTensorCoinvariantsEquiv`, `Representation.externalTensorCoinvariantsEquiv_unique`, `Representation.externalTensorCoinvariantsEquiv_comp_map`, `Representation.externalTensorCoinvariantsEquiv_map_apply`: coinvariant Künneth isomorphism, uniqueness on classes of pure tensors, and naturality over commutative rings.
- `Representation.externalTensorFixedSubmoduleEquiv`, `Representation.finrank_fixedSubmodule_externalTensor`, `Representation.externalTensorInvariantsEquiv`, `Representation.finrank_invariants_externalTensor`: invariant Künneth isomorphisms and dimension formulas over fields for monoids and groups.
- `Representation.externalTensorIntertwiningEquiv`, `Representation.finrank_intertwiningMap_externalTensor`, `Representation.externalTensorEndAlgEquiv`: external Hom Künneth linear isomorphism, dimension formula, and endomorphism algebra isomorphism.
- `Representation.indProdMapExternalTensorEquiv`, `Representation.indProdMapExternalTensorEquiv_apply_mk`, `Representation.indProdMapExternalTensorEquiv_symm_apply_mk`, `Representation.indMapIntertwining`, `Representation.indProdMapExternalTensorEquiv_naturality`, `Rep.indProdMapExternalTensorIso`, `Rep.indProdMapExternalTensorIso_hom_hom_apply`, `Rep.indProdMapExternalTensorIso_inv_hom_apply`, `Rep.indProdMapExternalTensorIso_hom_naturality`: commutation of induction with external tensor products, generator evaluations, and naturality.

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*


### Indexed External Tensor Products and Product-Group Irreducible Classification

`PaperLib.RepresentationTheory.Tensor.ExternalPi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tensor/ExternalPi.lean) · 29 public theorems · 15 definitions · 685 lines

For a family of monoids $(G_i)_{i \in \iota}$ and representations $\rho_i : G_i \to \mathrm{End}_R(M_i)$ over a commutative semiring $R$, the **indexed external tensor product** `Representation.externalPiTensor ρ` is the representation of $\prod_{i \in \iota} G_i$ on $\bigotimes_{i \in \iota} M_i$ acting factorwise on pure tensors by $(g_i)_i \cdot \bigotimes_i m_i = \bigotimes_i \rho_i(g_i)(m_i)$.

**Main declarations**

- `Pi.isConj_iff`, `ConjClasses.piEquiv`, `ConjClasses.natCard_pi`: componentwise conjugacy and multiplicativity of conjugacy-class cardinality over finite indexed products.
- `Representation.externalPiTensor`, `Representation.externalPiTensor_comp_diag`, `Representation.IntertwiningMap.externalPiTensor`, `Representation.Equiv.externalPiTensor`: indexed external tensor products, diagonal restriction comparison, and functoriality.
- `Representation.externalPiTensorIsEmptyEquiv`, `Representation.externalPiTensorSubsingletonEquiv`, `Representation.externalPiTensorReindexEquiv`, `Representation.externalPiTensorFinTwoEquiv`, `Representation.externalPiTensorFinConsEquiv`: canonical structural equivalences.
- `Representation.char_externalPiTensor`, `Representation.characterPairing_externalPiTensor`, `Representation.isIrreducible_externalPiTensor`, `Representation.nonempty_equiv_externalPiTensor_iff`, `Representation.existsUnique_nonempty_equiv_externalPiTensor`, `FDRep.externalPiTensor`, `FDRep.externalPiTensorEquiv`, `FDRep.externalPiTensorIsoOf`, `FDRep.externalPiTensor_classification`: character multiplicativity, irreducibility preservation, and product-group irreducible classification.

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*


### Multiplicative Tensor Induction: Functoriality, Contragredient Duality, and Group Transfer

`PaperLib.RepresentationTheory.Tensor.Induction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tensor/Induction.lean) · 46 public theorems · 20 definitions · 956 lines

This module develops structural equivalences, contragredient duality commutation, and the Evens–Schur linear-character transfer theorem for multiplicative tensor induction of group representations:

1. Equivalence functoriality (`Representation.Equiv.wreathTensor` and `Representation.Equiv.tensorInduced`), trivial-coefficient Collapse (`Representation.wreathTensorTrivialEquiv` and `Subgroup.tensorInducedTrivialEquiv`), improper-subgroup identity (`Subgroup.tensorInducedTopEquiv`), finite free rank formula (`Subgroup.finrank_tensorInducedRepresentation`), and universe-shrunk finite-dimensional packaging in `FDRep k G` (`Subgroup.tensorIndFDRep`, `Subgroup.tensorIndFDRepChangeTransversalIso`, and `Subgroup.tensorIndFDRepIsoOfIso`).
2. Contragredient duality commutation (`Representation.wreathTensorDualEquiv`, `Subgroup.tensorInducedDualEquiv`, and `Subgroup.tensorIndFDRepDualIso`), compatibility with change of left transversal, and preservation of self-duality under tensor induction.
3. The Evens–Schur identification of tensor induction of a multiplicative linear character `χ` with the representation attached to Schur's group-theoretic transfer `MonoidHom.transfer χ` (`Subgroup.tensorInducedOfLinearCharacterEquiv` and `Subgroup.tensorIndFDRepOfLinearCharacterIso`), the power identity `MonoidHom.transfer_comp_subtype` (`V_{G → U}(ψ|_U) = ψ^[G : U]`), and explicit nontriviality and kernel-separation witnesses on `Multiplicative (ZMod 4)` over `ℚ`.

**Main declarations**

- `Representation.Equiv.wreathTensor`, `Representation.Equiv.tensorInduced`: factorwise equivalences of wreath-product and subgroup tensor-induced representations.
- `Representation.wreathTensorTrivialEquiv`, `Subgroup.tensorInducedTrivialEquiv`: factorwise multiplication equivalences on trivial representations over arbitrary commutative semirings.
- `Subgroup.tensorInducedTopEquiv`: canonical equivalence `Ind_⊤^{⊗ G, s}(ρ|_⊤) ≃ ρ`.
- `Subgroup.finrank_tensorInducedRepresentation`, `Subgroup.tensorIndFDRep`, `Subgroup.tensorIndFDRepEquiv`, `Subgroup.finrank_tensorIndFDRep`, `Subgroup.tensorIndFDRepChangeTransversalIso`, `Subgroup.tensorIndFDRepIsoOfIso`: rank formula and bundled `FDRep` API for tensor induction.
- `Representation.wreathTensorDualEquiv`, `Subgroup.tensorInducedDualEquiv`, `Subgroup.tensorIndFDRepDualIso`: contragredient duality commutation for wreath and subgroup tensor induction, transversal-change compatibility, and self-duality preservation.
- `Subgroup.tensorInducedOfLinearCharacterEquiv`, `Subgroup.tensorIndFDRepOfLinearCharacterIso`, `MonoidHom.transfer_comp_subtype`, `Subgroup.tensorInducedCompOfLinearCharacterEquiv`: Evens–Schur linear-character tensor induction via group transfer and global restriction power law.
- `Subgroup.zmodFourIndexTwoSubgroup`, `Subgroup.zmodFourSubgroupMinusChar`, `Subgroup.transfer_zmodFourSubgroupMinusChar_ofAdd_one`, `Subgroup.exists_tensorInduced_zmodFourSubgroupMinusChar_apply_ne`, `Subgroup.zmodFourGlobalSignChar`, `Subgroup.zmodFourGlobalSignChar_ne_one`, `Subgroup.tensorInducedZmodFourGlobalSignCharEquivTrivial`: separation witnesses on `C_4` over `ℚ`.

**Sources**: [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*; [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [Evens 1961](https://doi.org/10.1090/s0002-9947-1961-0137742-1), *The cohomology ring of a finite group*


### Cycle-Product Character Formulas for Wreath and Subgroup Tensor Induction

`PaperLib.RepresentationTheory.Tensor.InductionCharacter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tensor/InductionCharacter.lean) · 25 public theorems · 10 definitions · 900 lines

This module proves the trace character formulas for finite indexed tensor maps, permutation wreath-product tensor representations, and Evens–Dress–Yoshida subgroup tensor induction over an arbitrary field `k`:

1. Finite indexed tensor trace multiplicativity (`PiTensorProduct.trace_map`) and the single-cycle tensor-power trace formula (`PiTensorProduct.trace_map_comp_reindex_finRotate`) via monomial bases and cyclic matrix products.
2. The ordered cycle word `TauCeti.WreathProduct.cycleWord`, its conjugation law along the top permutation (`TauCeti.WreathProduct.cycleWord_apply_right`), orbit invariance of its trace character (`TauCeti.WreathProduct.char_cycleWord_eq_of_mem_orbit`), the orbit-level character functional `TauCeti.WreathProduct.orbitChar`, and the wreath-product cycle-product character formula (`Representation.char_wreathTensor` and `Representation.char_wreathTensor_eq_prod`).
3. The Evens–Dress–Yoshida character formula for subgroup tensor induction: the subgroup-valued coset orbit-power conjugate `Subgroup.cosetOrbitPower`, independence of its trace character from both the left transversal and the chosen coset in each `⟨g⟩`-orbit (`Subgroup.cosetOrbitChar`), the orbit-product trace formulas for `Subgroup.tensorInducedRepresentation` and `Subgroup.ofShrink` tensor induction, and the identity, normal-subgroup, and transitive single-cycle specializations.

**Main declarations**

- `PiTensorProduct.trace_map`: `LinearMap.trace` of `PiTensorProduct.map f` equals the product of the factor traces.
- `TauCeti.WreathProduct.cycleWord`, `TauCeti.WreathProduct.orbitChar`, `Representation.char_wreathTensor`, `Representation.char_wreathTensor_eq_prod`: ordered cycle word and cycle-product character formula for `ρ.wreathTensor ι`.
- `Subgroup.cosetOrbitPower`, `Subgroup.cosetOrbitChar`, `Subgroup.char_tensorInducedRepresentation`, `Subgroup.char_tensorInducedRepresentation_eq_prod`, `Subgroup.char_ofShrink_tensorInducedRepresentation`: Evens–Dress–Yoshida cycle-product character formula for subgroup tensor induction.
- `Subgroup.char_tensorInducedRepresentation_one`, `Subgroup.char_tensorInducedRepresentation_of_mem_of_normal`, `Subgroup.char_tensorInducedRepresentation_of_orbit_eq_univ`: identity, normal-subgroup, and transitive single-cycle specializations.

**Sources**: [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*; [James 1984](https://doi.org/10.1017/cbo9781107340732), *The Representation Theory of the Symmetric Group*; [Evens 1961](https://doi.org/10.1090/s0002-9947-1961-0137742-1), *The cohomology ring of a finite group*


### Indexed Tensor Equivalences, Functorial Tensor Powers, and Product Character Formulas

`PaperLib.RepresentationTheory.Tensor.Power` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tensor/Power.lean) · 54 public theorems · 14 definitions · 672 lines

This module develops functorial indexed tensor products and tensor powers of linear representations, together with their rank and character product formulas:

1. **Indexed tensor equivalences**: factorwise equivalences `Representation.Equiv.piTensorProduct` preserving identities, inverses, and compositions, together with canonical empty, subsingleton, reindexing, binary `Fin 2`, and initial-slot `Fin.cons` equivalences.
2. **Functorial tensor powers**: factorwise tensor-power maps and equivalences (`Representation.IntertwiningMap.tensorPower`, `Representation.Equiv.tensorPower`), bundled functors (`Rep.tensorPowerFunctor`, `FDRep.tensorPowerFunctor`), and canonical degree-`0`, degree-`1`, degree-`2`, and multiplicative-exponent (`d * e`) equivalences.
3. **Rank and character product formulas**: finite free rank multiplication `Representation.finrank_piTensorProduct_asModule`, finite-dimensional power dimension `FDRep.finrank_tensorPower`, and the indexed character product formula `Representation.char_piTensorProduct`.

**Main declarations**

- `Representation.Equiv.piTensorProduct`, `Representation.piTensorProductIsEmptyEquiv`, `Representation.piTensorProductSubsingletonEquiv`, `Representation.piTensorProductReindexEquiv`, `Representation.piTensorProductFinTwoEquiv`, `Representation.piTensorProductFinConsEquiv`
- `Representation.IntertwiningMap.tensorPower`, `Representation.Equiv.tensorPower`, `Rep.tensorPowerFunctor`, `FDRep.tensorPowerFunctor`
- `Representation.tensorPowerZeroEquiv`, `Representation.tensorPowerOneEquiv`, `Representation.tensorPowerTwoEquiv`, `Representation.tensorPowerMulEquiv`
- `Representation.finrank_piTensorProduct_asModule`, `FDRep.finrank_tensorPower`, `Representation.char_piTensorProduct`

**Sources**: [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Alperin–Benson Projective and Higman Relatively Projective Tensor Ideals

`PaperLib.RepresentationTheory.Tensor.ProjectiveIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tensor/ProjectiveIdeal.lean) · 10 public theorems · 2 definitions · 295 lines

This module establishes the two-sided tensor-ideal closure theorems of modular representation theory for arbitrary (possibly infinite) groups:

1. **Alperin–Benson projective group-algebra tensor ideal**: Hopf untwisting produces an explicit `k[G]`-linear equivalence `Representation.leftRegularTprodEquiv` between `((leftRegular k G).tprod σ).asModule` and the base change `k[G] ⊗[k] W`. Passing to direct summands of free `k[G]`-modules yields the typeclass instances `Representation.instProjectiveAsModuleTprodLeft` and `Representation.instProjectiveAsModuleTprodRight`: over any commutative semiring `k` and arbitrary group `G` (with no finiteness assumptions on `G`, `V`, or `W`), tensoring a `k[G]`-projective representation with any `k`-projective representation produces a `k[G]`-projective representation on both sides.
2. **Higman relatively projective two-sided tensor ideal**: using the Frobenius projection formula `TauCeti.indProjection`, `Rep.IsRelProjective.tensorRight`, `Rep.IsRelProjective.tensorLeft`, and `Rep.IsRelProjective.tensor_and` show that for any commutative ring `k`, arbitrary group `G`, subgroup `H ≤ G`, and companion object `N : Rep k G` (with no projectivity or finiteness assumptions on `N` or `H`), tensoring with a relatively `H`-projective object remains relatively `H`-projective on both sides.
3. **Modular tensor separation over `ZMod 2`**: on `G = Multiplicative (ZMod 2)` at `H = ⊥`, `Rep.leftRegular ⊗ Rep.trivial` is relatively `⊥`-projective of dimension `2` (`Rep.isRelProjective_bot_leftRegular_tensor_trivial_zmod_two`, `Rep.finrank_leftRegular_tensor_trivial_zmod_two`), whereas `Rep.trivial ⊗ Rep.trivial` is nontrivial and not relatively `⊥`-projective (`Rep.nontrivial_leftRegular_tensor_trivial_zmod_two`, `Rep.trivialTensorTrivialIsoZModTwo`, `Rep.not_isRelProjective_bot_trivial_tensor_trivial_zmod_two`, `Rep.nontrivial_trivial_tensor_trivial_zmod_two`).

**Main declarations**

- `Representation.leftRegularTprodEquiv`, `Representation.instProjectiveAsModuleTprodLeft`, `Representation.instProjectiveAsModuleTprodRight`
- `Rep.IsRelProjective.tensorRight`, `Rep.IsRelProjective.tensorLeft`, `Rep.IsRelProjective.tensor_and`
- `Rep.isRelProjective_bot_leftRegular_tensor_trivial_zmod_two`, `Rep.finrank_leftRegular_tensor_trivial_zmod_two`, `Rep.nontrivial_leftRegular_tensor_trivial_zmod_two`, `Rep.trivialTensorTrivialIsoZModTwo`, `Rep.not_isRelProjective_bot_trivial_tensor_trivial_zmod_two`, `Rep.nontrivial_trivial_tensor_trivial_zmod_two`

**Sources**: [Alperin 1986](https://doi.org/10.1017/cbo9780511623592), *Local Representation Theory*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*; [Higman 1954](https://doi.org/10.1215/s0012-7094-54-02137-7), *Modules with a group of operators*


### Chevalley's Theorem: Semisimplicity of Base Changes, Tensor Products, and Exterior Powers

`PaperLib.RepresentationTheory.Tensor.Semisimple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Tensor/Semisimple.lean) · 20 public theorems · 10 definitions · 1,196 lines

This module establishes base-change transfer of semisimplicity for linear representations and Chevalley's theorem on semisimplicity of tensor products, finite indexed tensor products, tensor powers, and exterior powers of finite-dimensional semisimple group representations over fields of characteristic zero:

1. **Functorial preservation of semisimplicity**: semisimplicity of representations is preserved under surjective intertwining maps (`Representation.IsSemisimpleRepresentation.of_surjective`), representation equivalences (`Representation.Equiv.isSemisimpleRepresentation_iff`), direct products (`Representation.IsSemisimpleRepresentation.prod`), and holds for every irreducible representation (`Representation.IsIrreducible.isSemisimpleRepresentation`).
2. **Base change and descent of semisimplicity**:
- **Faithful-retraction descent** (`Representation.isSemisimpleRepresentation_of_baseChange`): over any field extension `K / k` and any monoid `G` on an arbitrary (possibly infinite-dimensional) `k`-vector space `V`, if `ρ.baseChange K` is semisimple then `ρ` is semisimple, proved by contracting a `G`-equivariant projection on `K ⊗[k] V` against a `k`-linear functional `r : K →ₗ[k] k` with `r 1 = 1`.
- **Perfect-field ascent** (`Representation.IsSemisimpleRepresentation.baseChange`): over a perfect field `k` (in particular any characteristic-zero field), any monoid `G`, and any finite-dimensional `V`, if `ρ` is semisimple then `ρ.baseChange K` is semisimple, proved via Artinian faithfulness of `A := ρ.asAlgebraHom.range ≤ Module.End k V` and associative separability (`IsSemisimpleRing.tensorProduct_of_perfectField`).
3. **Chevalley's theorem in characteristic zero**:
- For any characteristic-zero field `k`, arbitrary group `G`, and finite-dimensional semisimple representations `ρ` and `σ`, the tensor product `ρ.tprod σ` is semisimple (`Representation.IsSemisimpleRepresentation.tprod`). Over an algebraically closed field on `Fin n → k`, the proof passes to the reduced Zariski closure `Q` of the image of `G` in `GL_n`, shows that the identity component `Q⁰` has trivial unipotent radical via faithfulness and complete reducibility of the standard representation, applies complete reducibility for reductive groups (`TauCeti.Comodule.isCompletelyReducible_of_reductive`) to `(Fin n → k) ⊗ (Fin n → k)`, lifts across the finite component group `Q(k) / Q⁰(k)` via coset averaging, and uses point separation of the vanishing ideal to recover `G`-invariant complements; general carriers, general pairs `(ρ, σ)`, and arbitrary characteristic-zero base fields then follow via coordinate transport, direct-sum projection, and base-change descent.
- Consequently, finite indexed tensor products (`IsSemisimpleRepresentation.piTensorProduct`), tensor powers (`IsSemisimpleRepresentation.tensorPower`), and exterior powers (`IsSemisimpleRepresentation.exteriorPower`, `IsIrreducible.isSemisimpleRepresentation_exteriorPower`) of finite-dimensional semisimple (or irreducible) representations over characteristic-zero fields are semisimple.
4. **Concrete witnesses and characteristic-`2` sharpness**:
- A nontrivial `3`-dimensional cyclic-shift representation of the infinite group `Multiplicative ℤ` over `ℚ` whose exterior square is semisimple.
- The `2`-dimensional standard irreducible representation of `Equiv.Perm (Fin 3)` over `ZMod 2`, which is irreducible (hence semisimple) while its tensor square is not semisimple, witnessing sharpness of the characteristic-zero hypothesis.

**Main declarations**

- `Representation.IsSemisimpleRepresentation.of_surjective`, `Representation.Equiv.isSemisimpleRepresentation_iff`, `Representation.IsSemisimpleRepresentation.prod`, `Representation.IsIrreducible.isSemisimpleRepresentation`
- `Representation.isSemisimpleRepresentation_of_baseChange`, `Representation.IsSemisimpleRepresentation.baseChange`
- `Representation.IsSemisimpleRepresentation.tprod`, `Representation.IsSemisimpleRepresentation.piTensorProduct`, `Representation.IsSemisimpleRepresentation.tensorPower`, `Representation.IsSemisimpleRepresentation.exteriorPower`, `Representation.IsIrreducible.isSemisimpleRepresentation_exteriorPower`
- `Representation.cyclicShiftRatRep`, `Representation.cyclicShiftRatRep_ne_trivial`, `Representation.isSemisimpleRepresentation_cyclicShiftRatRep`, `Representation.isSemisimpleRepresentation_cyclicShiftRatRep_exteriorPower_two`
- `Representation.stdS3Mod2Space`, `Representation.stdS3Mod2Rep`, `Representation.isIrreducible_stdS3Mod2Rep`, `Representation.isSemisimpleRepresentation_stdS3Mod2Rep`, `Representation.not_isSemisimpleRepresentation_stdS3Mod2Rep_tprod`

**Sources**: [Chevalley 1968](https://openalex.org/W428594298), *Théorie des groupes de Lie : groupes algébriques : théorèmes généraux sur les algèbres de Lie*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Serre 2000](https://doi.org/10.1007/978-3-642-41978-2_32), *Sur la semi-simplicité des produits tensoriels de représentations de groupes*


