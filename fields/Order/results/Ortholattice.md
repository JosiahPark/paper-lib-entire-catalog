# Ortholattice

Area `PaperLib.Order.Ortholattice` of DeepMind's PaperLib: 7 modules, 492 public theorems, 105 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Amalgamation` | 37 | Super-Amalgamation Property for Ortholattices (Miyazaki's Theorem) |
| `Basic` | 49 | Complete Ortholattices, Morphisms, Subortholattices, and MacNeille Completions |
| `DirectLimit` | 20 | Direct Limits of Ortholattices |
| `Hom` | 93 | Ortholattice Morphisms, Sasaki Word Orbits, and Hilbert Subspace Projections |
| `ReducedProduct` | 66 | Indexed Direct Products and Filter Reduced Products of Ortholattices |
| `SigmaComplete` | 79 | $\sigma$-Complete Ortholattices and Pairwise-Orthogonal Suprema |
| `Subalgebra` | 148 | Ortholattice Subalgebras, Iterative Closure, and Commutants |

### Super-Amalgamation Property for Ortholattices (Miyazaki's Theorem)

`PaperLib.Order.Ortholattice.Amalgamation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Ortholattice/Amalgamation.lean) · 37 public theorems · 13 definitions · 572 lines

A V-formation in the variety of ortholattices consists of ortholattices $A, A_1, A_2$ together with injective ortholattice homomorphisms $\phi_1 : A \to_{\mathrm{OL}} A_1$ and $\phi_2 : A \to_{\mathrm{OL}} A_2$. An amalgamation is an ortholattice $B$ with embeddings $\psi_i : A_i \to_{\mathrm{OL}} B$ making $\psi_1 \circ \phi_1 = \psi_2 \circ \phi_2$; it is a super-amalgamation if whenever $\psi_i(x_i) \le \psi_k(x_k)$ ($i \ne k$), some element $a \in A$ interpolates between them via $\psi_i(x_i) \le \psi_i(\phi_i(a)) = \psi_k(\phi_k(a)) \le \psi_k(x_k)$.

**Main declarations**

- `Ortholattice.VFormation`, `Ortholattice.Amalgamation`, `Ortholattice.Amalgamation.IsSuper`: V-formations, amalgamations, and super-amalgamations in the variety of ortholattices.
- `Ortholattice.AmalgOrthoposet`: Miyazaki's quotient orthoposet on `A₁ ⊕ A₂` carrying the canonical interpolating preorder across `V.φ₁` and `V.φ₂`.
- `Ortholattice.VFormation.superAmalgamLeft`, `Ortholattice.VFormation.superAmalgamRight`, `Ortholattice.VFormation.superAmalgamation`, `Ortholattice.VFormation.isSuper_superAmalgamation`: canonical super-amalgamation of any V-formation in the complete ortholattice `DedekindCut (AmalgOrthoposet V)`.
- `Ortholattice.exists_superAmalgamation`, `Ortholattice.exists_superAmalgamation_sameUniv`: Miyazaki's theorem in existential form (both general and same-universe).
- `Ortholattice.exists_nonDistrib_superAmalgamation`, `Ortholattice.not_exists_amalgamation_of_not_inj`: concrete non-Boolean witness on `Bool →ₒ BenzeneO6` and sharpness witness showing injectivity of the V-formation legs is necessary.

**Literature-linked results**

- *theorem, exact match* — Miyazaki's canonical interpolating quotient orthoposet and MacNeille super-amalgamation. (13 declarations; Miyazaki 1999)
- *theorem, exact match* — Miyazaki's theorem: the variety of ortholattices satisfies the super-amalgamation property. (3 declarations; Miyazaki 1999)

**Sources**: [Kalmbach 1984](https://doi.org/10.1016/s0304-0208(08)73817-9), *Orthomodular Lattices*; [Beran 1985](https://doi.org/10.1007/978-94-009-5215-7), *Orthomodular Lattices*; [Miyazaki 1999](https://openalex.org/W1540561194), *The super-amalgamation property of the variety of ortholattices*; [Bruns & Harding 1997](https://doi.org/10.1023/a:1006090004568), *Amalgamation of Ortholattices*


### Complete Ortholattices, Morphisms, Subortholattices, and MacNeille Completions

`PaperLib.Order.Ortholattice.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Ortholattice/Basic.lean) · 49 public theorems · 20 definitions · 671 lines

This module develops complete ortholattices (`CompleteOrtholattice`), bundled ortholattice homomorphisms (`OrtholatticeHom`, infix `→ₒ`) and isomorphisms (`OrtholatticeEquiv`, infix `≃ₒ`), bundled ortholattice subalgebras (`Subortholattice`), and MacLaren's theorem that the Dedekind–MacNeille completion `DedekindCut P` of any orthoposet `P` (in particular any ortholattice `L`) is a complete ortholattice whose principal embedding preserves all existing suprema and infima (Day's regular completion property).

**Main declarations**

- `CompleteOrtholattice`, `CompleteBooleanAlgebra.toCompleteOrtholattice`, `ClosedSubmodule.instCompleteOrtholattice`: complete ortholattices extending `CompleteLattice` and `Ortholattice` without lattice diamonds.
- `OrtholatticeHom`, `OrtholatticeEquiv`, `OrtholatticeHom.range`, `OrtholatticeHom.rangeRestrict`, `OrtholatticeHom.equivRange`: bundled morphisms, isomorphisms, range subortholattices, and corestriction equivalences.
- `Subortholattice`, `Subortholattice.instOrtholattice`, `Subortholattice.subtype`: `SetLike` ortholattice subalgebras inheriting `Ortholattice` and injective inclusion morphisms.
- `DedekindCut.instCompl`, `DedekindCut.instCompleteOrtholattice`, `DedekindCut.instOrtholattice`, `DedekindCut.principal_compl`, `DedekindCut.principalOrtholatticeHom`, `DedekindCut.isRegularCompletion_principal`: MacLaren–Day regular completion of orthoposets and ortholattices.

**Literature-linked results**

- *theorem, exact match* — MacLaren's theorem: Dedekind–MacNeille completion of an orthoposet or ortholattice. (5 declarations; MacLaren 1964; Kalmbach 1984)

**Sources**: [Kalmbach 1984](https://doi.org/10.1016/s0304-0208(08)73817-9), *Orthomodular Lattices*; [Beran 1985](https://doi.org/10.1007/978-94-009-5215-7), *Orthomodular Lattices*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [MacLaren 1964](https://doi.org/10.2140/pjm.1964.14.597), *Atomic orthocomplemented lattices*


### Direct Limits of Ortholattices

`PaperLib.Order.Ortholattice.DirectLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Ortholattice/DirectLimit.lean) · 20 public theorems · 10 definitions · 586 lines

Given a directed preorder `ι` (`[Preorder ι] [IsDirectedOrder ι] [Nonempty ι]`), an indexed family of ortholattices `A : ι → Type*`, and a directed system of ortholattice homomorphisms `f : ∀ i j, i ≤ j → A i →ₒ A j`, the set-theoretic directed limit inherits a canonical `Ortholattice` structure together with canonical morphisms `Ortholattice.DirectLimit.of f i : A i →ₒ DirectLimit f`, universal morphisms `Ortholattice.DirectLimit.lift`, order and equality characterizations (`of_le_of_iff`, `of_eq_of_iff`), and preservation of injectivity (`of_injective`).

**Main declarations**

- `Ortholattice.DirectLimit`, `Ortholattice.DirectLimit.instOrtholattice`: the direct limit type and its `Ortholattice` instance.
- `Ortholattice.DirectLimit.of`, `Ortholattice.DirectLimit.of_f`, `Ortholattice.DirectLimit.of_comp_hom`: canonical maps from each component into `DirectLimit f`.
- `Ortholattice.DirectLimit.induction_on`, `Ortholattice.DirectLimit.induction_on₂`, `Ortholattice.DirectLimit.exists_eq_of`, `Ortholattice.DirectLimit.exists_eq_of₂`: elimination and representation principles for elements and pairs in `DirectLimit f`.
- `Ortholattice.DirectLimit.of_eq_of_iff`, `Ortholattice.DirectLimit.of_le_of_iff`, `Ortholattice.DirectLimit.of_injective`, `Ortholattice.DirectLimit.of_le_of_iff_of_injective`: exact equality, order, and embedding criteria.
- `Ortholattice.DirectLimit.lift`, `Ortholattice.DirectLimit.lift_of`, `Ortholattice.DirectLimit.hom_ext`, `Ortholattice.DirectLimit.lift_injective`, `Ortholattice.DirectLimit.equivOfIsTop`: universal property of `DirectLimit f`.
- `Ortholattice.seqHom`, `Ortholattice.instDirectedSystemSeqHom`, `Ortholattice.seqHom_injective`: promotion of sequential chains `A n →ₒ A (n + 1)` to directed systems over `ℕ`.
- `Ortholattice.exists_nonDistrib_directLimit`, `Ortholattice.not_of_injective_directLimit_collapse`: nontrivial non-Boolean direct limit witness and sharpness counterexample for non-injective transition maps.

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Kalmbach 1984](https://doi.org/10.1016/s0304-0208(08)73817-9), *Orthomodular Lattices*


### Ortholattice Morphisms, Sasaki Word Orbits, and Hilbert Subspace Projections

`PaperLib.Order.Ortholattice.Hom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Ortholattice/Hom.lean) · 93 public theorems · 20 definitions · 876 lines

Morphisms of ortholattices preserve the bounded lattice operations together with orthocomplementation, and consequently preserve all derived quantum-logical operations including compatibility (`Ortholattice.Commutes`), the Sasaki projection (`Ortholattice.sasakiProj`), the Sasaki hook (`Ortholattice.sasakiHook`), iterated right-to-left Sasaki words (`Ortholattice.sasakiWord`), and Sasaki word orbits (`Ortholattice.sasakiOrbit`).

**Main declarations**

- `Ortholattice.Hom`, `Ortholattice.HomClass`, `Ortholattice.Hom.id`, `Ortholattice.Hom.comp`, `Ortholattice.Hom.copy`, `BooleanAlgebra.toOrtholatticeHom`: bundled ortholattice homomorphisms, their morphism typeclass, identity/composition API, and embedding of Boolean algebra bounded-lattice homomorphisms.
- `Ortholattice.Iso`, `Ortholattice.IsoClass`, `Ortholattice.IsoClass.toHomClass`, `Ortholattice.Iso.refl`, `Ortholattice.Iso.symm`, `Ortholattice.Iso.trans`, `Ortholattice.Iso.toHom`, `Ortholattice.Iso.ofBijective`: bundled ortholattice isomorphisms and their bijection characterization.
- `Ortholattice.map_sasakiProj`, `Ortholattice.map_sasakiHook`, `Ortholattice.Commutes.map`, `Ortholattice.map_le_compl`, `Ortholattice.sasakiWord`, `Ortholattice.map_sasakiWord`, `Ortholattice.sasakiOrbit`, `Ortholattice.countable_sasakiOrbit`, `Ortholattice.image_sasakiOrbit`: preservation of Sasaki operations, iterated Sasaki words, and word orbits (including countability from countable generator sets).
- `Ortholattice.sasakiProj_eq_self_of_le`, `Ortholattice.compl_sup_sasakiProj`, `Ortholattice.isLUB_sasakiProj_image`, `Ortholattice.commutes_of_sasakiProj_le`, `Ortholattice.commutes_iff_sasakiProj_le`: Sasaki projection and existing-supremum compatibility calculus in orthomodular lattices.
- `ClosedSubmodule.ofSubmodule`, `ClosedSubmodule.equivSubmodule`, `ClosedSubmodule.toSubmodule_sup_of_finiteDimensional`, `ClosedSubmodule.toSubmodule_sasakiProj_of_finiteDimensional`, `ClosedSubmodule.mem_sasakiProj_iff_of_finiteDimensional`, `ClosedSubmodule.sasakiProj_ofSubmodule_span_singleton`: finite-dimensional Hilbert subspace bridge identifying lattice-theoretic Sasaki projections with orthogonal projections onto closed subspaces.

**Sources**: [Kalmbach 1984](https://doi.org/10.1016/s0304-0208(08)73817-9), *Orthomodular Lattices*; [Beran 1985](https://doi.org/10.1007/978-94-009-5215-7), *Orthomodular Lattices*; [Pták & Pulmannová 1991](https://openalex.org/W1765802909), *Orthomodular structures as quantum logics*


### Indexed Direct Products and Filter Reduced Products of Ortholattices

`PaperLib.Order.Ortholattice.ReducedProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Ortholattice/ReducedProduct.lean) · 66 public theorems · 14 definitions · 819 lines

This module constructs indexed direct products and filter reduced products (including cofinite reduced products and ultraproducts) of ortholattices and orthomodular lattices:

1. **Indexed direct products (`Pi.instOrtholattice`, `Pi.instComplOrthomodularLattice`)**: Coordinatewise ortholattice and orthomodular structures on `∀ i, M i` extending Mathlib's `Pi.instLattice`, `Pi.instBoundedOrder`, and `Pi.instCompl`, together with Sasaki evaluation (`Pi.sasakiProj_apply`, `Pi.sasakiHook_apply`, `Pi.sasakiWord_apply`), compatibility (`Pi.commutes_iff`), projections `Ortholattice.Pi.evalHom`, and pairing `Ortholattice.Pi.hom`.
2. **Filter reduced products (`Ortholattice.FilterProduct`)**: Wrapped quotient `Ortholattice.FilterProduct F M` over `Filter.Product F M` carrying constructive `Ortholattice` structure without orphan instances on `Filter.Product`, quotient homomorphism `mk`, induction/descent principles, eventual characterizations, orthomodularity transfer (`orthomodular_of_eventually`, `instComplOrthomodularLattice`), nontriviality criteria, refinement morphisms (`mapFilter`), and principal collapse (`pureIso`).
3. **Cofinite, ultrafilter, and separation witnesses**: Specializations to `Filter.cofinite`, `natCofiniteIsoAtTop`, nonprincipal ultrafilters (`ultrafilterMap`, `ultrafilter_bool_eq_bot_or_top`), and separation witnesses for principal collapse, eventual orthomodularity on Hilbert subspaces vs. `BenzeneO6`, and cofinite vs. Boolean ultraproducts.

**Main declarations**

- `Pi.instOrtholattice`, `Pi.instComplOrthomodularLattice`, `Pi.sasakiProj_apply`, `Pi.sasakiHook_apply`, `Pi.sasakiWord_apply`, `Pi.commutes_iff`, `Ortholattice.Pi.evalHom`, `Ortholattice.Pi.hom`: indexed direct products, Sasaki evaluation, and universal pairing.
- `Ortholattice.FilterProduct`, `Ortholattice.FilterProduct.equivFilterProduct`, `Ortholattice.FilterProduct.instOrtholattice`, `Ortholattice.FilterProduct.mk`, `Ortholattice.FilterProduct.ind`, `Ortholattice.FilterProduct.mk_le_mk_iff`: wrapped filter reduced product ortholattices and quotient API.
- `Ortholattice.FilterProduct.orthomodular_of_eventually`, `Ortholattice.FilterProduct.complOrthomodularLatticeOfEventually`, `Ortholattice.FilterProduct.instComplOrthomodularLattice`, `Ortholattice.FilterProduct.bot_eq_top_iff`, `Ortholattice.FilterProduct.nontrivial_iff`, `Ortholattice.FilterProduct.nontrivial_of_neBot`, `Ortholattice.FilterProduct.mapFilter`, `Ortholattice.FilterProduct.pureIso`: orthomodularity transfer, nontriviality, refinement, and principal collapse.
- `Ortholattice.FilterProduct.natCofiniteIsoAtTop`, `Ortholattice.FilterProduct.ultrafilterMap`, `Ortholattice.FilterProduct.ultrafilter_bool_eq_bot_or_top`, `Ortholattice.FilterProduct.exists_cofinite_nontrivial_pure_subsingleton`, `Ortholattice.FilterProduct.exists_cofinite_orthomodular_not_distrib_pure_not_orthomodular`, `Ortholattice.FilterProduct.exists_cofinite_not_bot_not_top_ultrafilterMap_bool`: cofinite/ultrafilter specializations and separation witnesses.

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Kalmbach 1984](https://doi.org/10.1016/s0304-0208(08)73817-9), *Orthomodular Lattices*; [Frayne, Morel & Scott 1962](https://doi.org/10.4064/fm-51-3-195-228), *Reduced direct products*


### $\sigma$-Complete Ortholattices and Pairwise-Orthogonal Suprema

`PaperLib.Order.Ortholattice.SigmaComplete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Ortholattice/SigmaComplete.lean) · 79 public theorems · 13 definitions · 1,056 lines

This module develops $\sigma$-completeness (`Ortholattice.IsSigmaComplete`) and pairwise-orthogonal $\sigma$-completeness (`Ortholattice.IsOrthogonalSigmaComplete`, `Ortholattice.IsNonzeroOrthogonalSigmaComplete`) for ortholattices and orthomodular lattices:

1. **Definitions and nonzero reduction**: Every ortholattice satisfies `IsOrthogonalSigmaComplete L ↔ IsNonzeroOrthogonalSigmaComplete L` by dropping `⊥` from any pairwise-orthogonal countable subset without changing its upper bounds.
2. **Duality, sequence criteria, and canonical bridges**: Order-reversing orthocomplementation transfers countable least upper bounds to countable greatest lower bounds and yields a chosen countable join/meet calculus (`Ortholattice.cSup`, `Ortholattice.cInf`), sequence (`ℕ → L`) characterizations, finite ortholattice $\sigma$-completeness, compatibility with `CompleteLattice`, `BooleanAlgebra.IsSigmaComplete`, `OrderIso`, and binary products `L₁ × L₂`.
3. **Orthomodular orthogonalization equivalence**: In any `ComplOrthomodularLattice L`, cumulative joins `Ortholattice.partialSupSeq` and Husimi orthomodular increments `Ortholattice.orthDisjointSeq` replace an arbitrary sequence `x : ℕ → L` by a pairwise-orthogonal sequence with identical upper bounds, proving `IsSigmaComplete L ↔ IsOrthogonalSigmaComplete L ↔ IsNonzeroOrthogonalSigmaComplete L`.
4. **Positive and sharpness witnesses**: `ClosedSubmodule ℝ (EuclideanSpace ℝ (Fin 2))` gives a nontrivial non-distributive $\sigma$-complete orthomodular lattice, `BooleanAlgebra.FiniteCofiniteNat` witnesses failure of both `IsSigmaComplete` and `IsOrthogonalSigmaComplete`, and the horizontal sum `Ortholattice.SplitLex` of two copies of `Bool ×ₗ ℤ` gives a nontrivial non-orthomodular ortholattice satisfying `IsOrthogonalSigmaComplete` while failing `IsSigmaComplete`.

**Main declarations**

- `Ortholattice.IsSigmaComplete`, `Ortholattice.isSigmaComplete_iff`, `Ortholattice.IsOrthogonalSigmaComplete`, `Ortholattice.IsNonzeroOrthogonalSigmaComplete`, `Ortholattice.isOrthogonalSigmaComplete_iff_isNonzeroOrthogonalSigmaComplete`: $\sigma$-completeness and pairwise-orthogonal $\sigma$-completeness predicates.
- `Ortholattice.isSigmaComplete_iff_forall_seq`, `Ortholattice.isLUB_compl_image_iff`, `Ortholattice.isGLB_compl_image_iff`, `Ortholattice.exists_isGLB_of_countable`, `Ortholattice.isSigmaComplete_iff_forall_isGLB`, `Ortholattice.isSigmaComplete_iff_forall_seq_isGLB`: sequence and De Morgan dual characterizations.
- `Ortholattice.cSup`, `Ortholattice.cInf`, `Ortholattice.compl_cSup`, `Ortholattice.compl_cInf`: chosen countable supremum and infimum calculus.
- `CompleteLattice.toOrtholatticeIsSigmaComplete`, `BooleanAlgebra.ortholatticeIsSigmaComplete_iff`, `BooleanAlgebra.toOrtholatticeIsSigmaComplete`, `OrderIso.ortholatticeIsSigmaComplete`, `OrderIso.ortholatticeIsSigmaComplete_iff`, `Prod.instOrtholattice`, `Prod.instComplOrthomodularLattice`, `Prod.instOrtholatticeIsSigmaComplete`, `Ortholattice.isSigmaComplete_prod_iff`, `Ortholattice.IsSigmaComplete.of_finite`: canonical instances and structural transfers.
- `Ortholattice.partialSupSeq`, `Ortholattice.orthDisjointSeq`, `Ortholattice.isSigmaComplete_of_isOrthogonalSigmaComplete`, `Ortholattice.isSigmaComplete_iff_isOrthogonalSigmaComplete`, `Ortholattice.isSigmaComplete_iff_isNonzeroOrthogonalSigmaComplete`, `Ortholattice.isSigmaComplete_tfae`: orthomodular orthogonalization and equivalence theorem.
- `ClosedSubmodule.instOrtholatticeIsSigmaComplete`, `ClosedSubmodule.isSigmaComplete_euclideanFin2`, `Ortholattice.not_isSigmaComplete_finiteCofiniteNat`, `Ortholattice.not_isOrthogonalSigmaComplete_finiteCofiniteNat`, `Ortholattice.SplitLex`, `Ortholattice.SplitLex.isOrthogonalSigmaComplete`, `Ortholattice.SplitLex.not_isSigmaComplete`: Hilbert-subspace positive witness, finite–cofinite negative witness, and non-orthomodular sharpness counterexample.

**Sources**: [Kalmbach 1984](https://doi.org/10.1016/s0304-0208(08)73817-9), *Orthomodular Lattices*; [Pták & Pulmannová 1991](https://openalex.org/W1765802909), *Orthomodular structures as quantum logics*


### Ortholattice Subalgebras, Iterative Closure, and Commutants

`PaperLib.Order.Ortholattice.Subalgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Ortholattice/Subalgebra.lean) · 148 public theorems · 15 definitions · 994 lines

This module develops subalgebras of ortholattices (`Ortholattice.IsSubalgebra`, `Ortholattice.Subalgebra`), extending `Sublattice` with `⊥`, `⊤`, and closure under `ᶜ`. Every subalgebra inherits `Ortholattice` (and `ComplOrthomodularLattice` when ambiently orthomodular) with canonical embeddings `Subalgebra.subtype` and `Subalgebra.inclusion`.

**Main declarations**

- `IsSubalgebra`, `Subalgebra`, `Subalgebra.ofSet`, `Subalgebra.copy`, `Subalgebra.subtype`, `Subalgebra.inclusion`: unbundled/bundled ortholattice subalgebras and canonical embeddings.
- `Subalgebra.instCompleteLattice`, `Subalgebra.closure`, `Subalgebra.gi`, `Subalgebra.closure_induction`, `Subalgebra.comap`, `Subalgebra.map`, `Subalgebra.gc_map_comap`, `Subalgebra.map_closure`, `Hom.image_closure`, `Hom.range`, `Hom.rangeRestrict`: complete lattice, closure, and homomorphism adjunction.
- `Subalgebra.stage`, `Subalgebra.closure_eq_iUnion_stage`, `Subalgebra.countable_closure`, `Subalgebra.countable_closure_subtype`: finitary generation stages and countability.
- `commutant`, `mem_commutant_iff_exists_le`, `centralizer`, `centralizer_closure`: commutant subalgebras, corner decompositions, and centralizers in orthomodular lattices.
- `isSubalgebra_benzeneO6_four`, `not_isSubalgebra_benzeneO6_chain`, `closure_singleton_a_benzeneO6`, `mem_commutant_ortho_closedSubmodule_euclideanFin2`, `not_mem_commutant_diag_closedSubmodule_euclideanFin2`: concrete non-degenerate witnesses.

**Sources**: [Kalmbach 1984](https://doi.org/10.1016/s0304-0208(08)73817-9), *Orthomodular Lattices*; [Beran 1985](https://doi.org/10.1007/978-94-009-5215-7), *Orthomodular Lattices*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


