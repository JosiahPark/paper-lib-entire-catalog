# Maschke

Area `PaperLib.RepresentationTheory.Maschke` of DeepMind's PaperLib: 4 modules, 176 public theorems, 31 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FiltrationDecomposition` | 20 | Filtration Splitting over Semisimple Rings and Regular Embeddings of Simple Modules |
| `InvariantSplitting` | 25 | Maschke Section Averaging and Invariant Splitting over Commutative Rings |
| `SemisimpleIsotypic/MaschkeIsotypicProjectors` | 67 | Maschke Averaging, Exact Converse, Central Character Idempotents, and Isotypic Projectors |
| `TopRepUqSl2DualInterop/ProductDualBridge` | 64 | Topological Products, Finite-Quotient Maschke Projectors, $U_q(\mathfrak{sl}_2)$ |

### Filtration Splitting over Semisimple Rings and Regular Embeddings of Simple Modules

`PaperLib.RepresentationTheory.Maschke.FiltrationDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Maschke/FiltrationDecomposition.lean) · 20 public theorems · 6 definitions · 713 lines

Over a semisimple ring (and in particular over a finite group algebra $\mathbf{k}[G]$ when $|G|$ is invertible in the field $\mathbf{k}$), every submodule is complemented and every finite filtration $0 = W_0 \le W_1 \le \dots \le W_n = M$ splits as a direct sum of its successive subquotients $W_{i+1} / W_i$. Independently of characteristic, over any field $\mathbf{k}$ and finite group $G$, every simple $\mathbf{k}[G]$-module (equivalently, every irreducible $G$-representation) embeds into the left regular module $\mathbf{k}[G]$ via $v \mapsto \sum_{g \in G} f(g v) g^{-1}$ for any nonzero $\mathbf{k}$-linear functional $f$. All declarations compile `sorry`-free under standard Lean axioms.

**Main definitions**

- `Representation.directSumAsModuleEquiv`: canonical $\mathbf{k}[G]$-linear equivalence between $(\bigoplus_i \rho_i).\mathrm{asModule}$ and $\bigoplus_i \rho_i.\mathrm{asModule}$.
- `MonoidAlgebra.regularEmbeddingOfLinearForm`: explicit $\mathbf{k}[G]$-linear map $v \mapsto \sum_{g \in G} f(g v) g^{-1}$ from a $\mathbf{k}[G]$-module into the left regular module $\mathbf{k}[G]$.
- `Representation.regularIntertwiningOfLinearForm`: explicit intertwining map $v \mapsto \sum_{g \in G} f(\rho(g) v) g^{-1}$ from a representation $\rho$ into `Representation.leftRegular k G`.

**Main results**

- `IsSemisimpleModule.nonempty_filtrationGraded_linearEquiv`: splitting of any well-ordered exhaustive filtration of a semisimple module into the direct sum of its associated graded pieces.
- `IsSemisimpleModule.nonempty_filtrationEquivDirectSum`: splitting of any finite filtration $0 = W_0 \le \dots \le W_n = M$ of a semisimple module into $\bigoplus_{i < n} W_{i+1} / W_i$.
- `MonoidAlgebra.nonempty_filtrationEquivDirectSum`: Maschke-type filtration splitting for modules over $\mathbf{k}[G]$ when $\mathbf{k}$ is a field and $|G| \in \mathbf{k}^\times$.
- `Representation.nonempty_filtrationEquivDirectSum` and `Representation.nonempty_filtrationEquivDirectSum_of_isUnit_card`: splitting of a finite subrepresentation filtration into the direct sum of its subquotient representations.
- `MonoidAlgebra.span_single_smul_eq_top_of_isSimpleModule` and `Representation.span_apply_eq_top_of_isIrreducible`: cyclic generation over $\mathbf{k}$ of any simple $\mathbf{k}[G]$-module or irreducible $G$-representation by the $G$-orbit of any nonzero vector.
- `MonoidAlgebra.regularEmbeddingOfLinearForm_injective` and `Representation.regularIntertwiningOfLinearForm_injective`: injectivity of the regular embedding whenever the module or representation is simple/irreducible and $f \ne 0$.
- `MonoidAlgebra.exists_injective_linearMap_regular_of_isSimpleModule`, `MonoidAlgebra.exists_linearEquiv_submodule_regular_of_isSimpleModule`, `Representation.exists_injective_intertwiningMap_leftRegular_of_isIrreducible`, and `Representation.exists_equiv_subrepresentation_leftRegular_of_isIrreducible`: every simple $\mathbf{k}[G]$-module (or irreducible $G$-representation) over an arbitrary field $\mathbf{k}$ is isomorphic to a submodule (or subrepresentation) of the left regular representation.

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, With Applications to Finite Groups and Orders, Vol. I*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Maschke Section Averaging and Invariant Splitting over Commutative Rings

`PaperLib.RepresentationTheory.Maschke.InvariantSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Maschke/InvariantSplitting.lean) · 25 public theorems · 5 definitions · 509 lines

Let $R$ be a commutative ring, let $G$ be a finite group with $|G| \in R^\times$, and let $\rho : G \to \mathrm{Aut}_R(V)$ and $\sigma : G \to \mathrm{Aut}_R(W)$ be $R$-linear representations of $G$. Whenever a $G$-equivariant $R$-linear map $f : V \to_{R[G]} W$ admits an $R$-linear (not necessarily $G$-equivariant) right inverse $s_0 : W \to_R V$, Maschke averaging produces a $G$-equivariant right inverse $\overline{s}_0 : W \to_{R[G]} V$. Restricting to $G$-invariant submodules $V^G$ and $W^G$ yields an $R$-linear split surjection $f^G : V^G \to_R W^G$, direct-sum splitting $W^G \times \ker(f^G) \simeq_R V^G$, finite cardinality factorization, and base-change preservation under $A \otimes_R (-)$. All results compile `sorry`-free under standard Lean axioms.

**Main definitions**

- `PaperLib.RepresentationTheory.invariantsHom`: functorial restriction of a $G$-equivariant intertwining map to $G$-invariant submodules $\rho.\mathrm{invariants} \to_R \sigma.\mathrm{invariants}$.
- `PaperLib.RepresentationTheory.equivProdKerOfLinearSection`: $G$-equivariant direct-sum equivalence $(\ker f) \times \sigma \simeq_G \rho$ induced by Maschke averaging an $R$-linear section.
- `PaperLib.RepresentationTheory.invariantsSplitEquiv`: canonical $R$-linear direct-sum splitting $\sigma.\mathrm{invariants} \times \ker(f^G) \simeq_R \rho.\mathrm{invariants}$.
- `PaperLib.RepresentationTheory.leftRegularAugmentation`: $G$-equivariant augmentation map from the left regular representation to the trivial representation on $R$.

**Main results**

- `PaperLib.RepresentationTheory.comp_maschkeAverage_eq_id`, `PaperLib.RepresentationTheory.maschkeAverage_comp_eq_id`, `PaperLib.RepresentationTheory.exists_equivariant_section_of_linear_section`, `PaperLib.RepresentationTheory.exists_equivariant_retraction_of_linear_retraction`: Maschke averaging of arbitrary $R$-linear right and left inverses into $G$-equivariant ones.
- `PaperLib.RepresentationTheory.invariantsHom_comp_maschkeAverage_eq_id`, `PaperLib.RepresentationTheory.surjective_invariantsHom_of_linear_section`, `PaperLib.RepresentationTheory.ker_invariantsHom_eq_bot_iff`, `PaperLib.RepresentationTheory.natCard_invariants_eq_mul_ker`, `PaperLib.RepresentationTheory.baseChange_invariantsHom_splitting`: descent of split surjections onto $G$-invariants, kernel-triviality characterization, finite-module cardinality factorization, and base-change stability.
- `PaperLib.RepresentationTheory.split_zmodThree_leftRegular_prod_trivial`, `PaperLib.RepresentationTheory.invariantsHom_leftRegularAugmentation_zmodTwo`, `PaperLib.RepresentationTheory.not_surjective_invariantsHom_leftRegularAugmentation_zmodTwo`, `PaperLib.RepresentationTheory.not_exists_equivariant_section_leftRegularAugmentation_zmodTwo`: non-modular splitting realization over $\mathbb{Z}/3\mathbb{Z}$ and modular sharpness failure over $\mathbb{Z}/2\mathbb{Z}$.

**Literature-linked results**

- *theorem, exact match* — Maschke averaging of R-linear sections and retractions into G-equivariant inverses when |G| is invertible in R, descent of split surjections onto G-invariants with base-change stability, and modular sharpness on F₂[C₂]. (12 declarations; Serre 1977; Curtis & Reiner 1981; Lam 1999)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Curtis & Reiner 1981, *Methods of Representation Theory, With Applications to Finite Groups and Orders, Vol. I*


### Maschke Averaging, Exact Converse, Central Character Idempotents, and Isotypic Projectors

`PaperLib.RepresentationTheory.Maschke.SemisimpleIsotypic.MaschkeIsotypicProjectors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Maschke/SemisimpleIsotypic/MaschkeIsotypicProjectors.lean) · 67 public theorems · 10 definitions · 1,299 lines

Flags: 1 formalization caveat

This file develops modular-versus-nonmodular Maschke theory and canonical character-theoretic isotypic decomposition for finite-group representations:

1. **Maschke's averaging operator and equivariant complements**: For a finite group `G` over a commutative ring `k` with `hG : IsUnit (Fintype.card G : k)`, `maschkeAverage` sends any `k`-linear map `f : V →ₗ[k] W` to the intertwining map `v ↦ ((hG.unit⁻¹ : kˣ) : k) • ∑ g : G, σ g (f (ρ g⁻¹ v))`. When `π` is a `k`-linear projection onto a subrepresentation `W`, `maschkeAverage hG ρ ρ π` is a `G`-equivariant idempotent onto `W`, yielding `maschke_equivariantComplement_exists`, `maschke_equivariantProjection_exists`, semisimplicity of representations, and semisimplicity of `MonoidAlgebra k G`.
2. **Augmentation ideal and exact converse of Maschke's theorem**: Using `groupNormElement k G := ∑ g : G, MonoidAlgebra.single g 1` and `augmentationLeftIdeal`, a complement to the augmentation left ideal forces a `G`-invariant idempotent element projecting onto `1`, which is a scalar multiple of `groupNormElement k G` and hence forces `|G|` to be a unit in `k`. This yields the exact biconditional `maschke_converse_coprimeOrder`, together with the non-vanishing characterization `isSemisimpleRing_monoidAlgebra_iff_ne_zero` and characteristic-divisibility obstruction `not_isSemisimpleRing_monoidAlgebra_of_char_dvd`.
3. **Central character idempotents and Schur orthogonality**: For any class function `χ : G → k`, `centralIdempotentOfCharacter χ` is the group-algebra element `(χ 1 * (Fintype.card G : k)⁻¹) • ∑ g : G, MonoidAlgebra.single g (χ g⁻¹)`. It is directly central for every class function without algebraic closure, agrees with `TauCeti.Representation.primitiveCentralIdempotent` for irreducibles over algebraically closed fields of coprime characteristic, and satisfies the complete orthogonal idempotent decomposition `centralIdempotents_orthogonal_sum_one`, alongside row and column Schur orthogonality.
4. **Canonical isotypic projectors and internal direct-sum decomposition**: `isotypicProjector σ χ := σ.asAlgebraHom (centralIdempotentOfCharacter χ)` is a `G`-equivariant linear endomorphism whose range on an arbitrary representation `σ` equals the isotypic component of `ρ` in `σ.asModule`, giving an internal direct-sum decomposition (`isotypic_decomposition_iSupIndep` and `isotypic_decomposition_iSup_eq_top`).
5. **Concrete non-vacuity and sharpness witnesses**: Semisimplicity of `ℚ[C₂]`, failure of semisimplicity for `(ZMod 2)[C₂]`, and explicit central character idempotents for the trivial and sign characters of `C₂` over `ℂ`.

**Public declarations** (extracted from source; the module docstring lists none)

`maschkeAverage`, `maschkeAverage_apply`, `maschkeAverage_comm`, `maschkeAverage_of_isIntertwiningMap`, `maschkeAverage_id`, `maschkeAverage_zero`, `maschkeAverage_add`, `maschkeAverage_smul`, `maschkeAverage_comp_left`, `maschkeAverage_comp_right`, `maschkeAverage_mem_subrepresentation`, `maschkeAverage_apply_eq_self`, `maschkeAverage_proj_idempotent`, `maschkeAverage_proj_range`, `maschkeAverage_proj_isCompl`, `maschke_equivariantProjection_exists`, `maschke_equivariantComplement_exists`, `isSemisimpleRepresentation_of_isUnit_card`, `isSemisimpleRing_monoidAlgebra_of_isUnit_card`, `groupNormElement`, `groupNormElement_def`, `groupNormElement_coeff`, `single_mul_groupNormElement`, `groupNormElement_mul_single`, `groupNormElement_mem_center`, `groupNormElement_mul_self`, `augmentation_groupNormElement`, `groupNormElement_ne_zero`, `augmentationLeftIdeal`, `mem_augmentationLeftIdeal_iff`, `single_sub_one_mem_augmentationLeftIdeal`, `groupNormElement_mem_augmentationLeftIdeal_iff`, `eq_smul_groupNormElement_of_forall_single_mul`, `isUnit_card_of_isCompl_augmentationLeftIdeal`, `maschke_converse_coprimeOrder`, `isSemisimpleRing_monoidAlgebra_iff_ne_zero`, `not_isSemisimpleRing_monoidAlgebra_of_char_dvd`, `centralIdempotentOfCharacter`, `centralIdempotentOfCharacter_def`, `centralIdempotentOfCharacter_coeff` …

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Curtis & Reiner 1981, *Methods of Representation Theory, With Applications to Finite Groups and Orders, Vol. I*


### Topological Products, Finite-Quotient Maschke Projectors, $U_q(\mathfrak{sl}_2)$

`PaperLib.RepresentationTheory.Maschke.TopRepUqSl2DualInterop.ProductDualBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Maschke/TopRepUqSl2DualInterop/ProductDualBridge.lean) · 64 public theorems · 10 definitions · 1,392 lines

Biduality, and Dihedral Monomial Witness Bridge

**Main declarations**

- `topRep_pi_stabilizer_openInter`, `isSmoothDiscrete_topRep_pi_iff`, `topRepPiInvariantsEquiv`, `topRep_piIsoPi_invariantsFunctor_compat`, `topRepMaschkeAverage`, `topRep_maschke_projection_exists`, `finiteQuotientInvariantsProjector`, `piFiniteQuotientInvariantsProjector`, `discreteTopRep_finiteQuotient_maschke_compat`.
- `uqSl2_doubleDualEquiv_intertwiner_simp`, `uqSl2_doubleDualEquiv_idempotent_proj_compat`, `uqSl2_doubleDualEquiv_eq_unitEvalEquiv`, `uqSl2_ladderModule_doubleDual_contragredient_intertwiner`, `dihedralMonomial_artinSum_witness`, `dihedralRatMonomial_artinDetermination_witness`, `topRep_pi_finiteQuotient_witness`, `uqSl2_doubleDualEquiv_ladder_witness`.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Bourbaki 1987](https://doi.org/10.1007/978-3-642-61715-7), *Topological vector spaces. Chapters 1–5*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*


