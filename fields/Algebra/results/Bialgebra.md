# Bialgebra

Area `PaperLib.Algebra.Bialgebra` of DeepMind's PaperLib: 26 modules, 1,534 public theorems, 327 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BraidedSkewPrimitive` | 87 | Braided Skew-Primitive Generator Pairs and Quantum $\mathfrak{sl}_2$ Power Pairings |
| `Coendomorphism/Adjunction` | 23 | Universal Property and Left Adjunction $a(A, -) \dashv A \otimes -$ for Tambara's Algebra |
| `Coendomorphism/Basic` | 22 | Tambara's Coendomorphism Algebra $a(A, B)$ and Universal Unit |
| `Coendomorphism/BasisPresentation` | 13 | Generators-and-Relations Presentation of Tambara's Coendomorphism Algebra $a(A, B)$ |
| `Coendomorphism/UniversalBialgebra` | 28 | Universal Coacting Bialgebra Structure on $a(A)$ |
| `CommInfinitesimal` | 106 | Commutative Associative Matched Pairs and Commutative Infinitesimal Bialgebras |
| `ComoduleAlgebra` | 77 | Equivariant Comodule Algebra Morphisms, Regular Ergodicity, and Parity Coactions |
| `EulerianIdempotent` | 66 | The Loday–Ronco Eulerian Idempotent and Reduced Deconcatenation |
| `GroupGrading` | 36 | Monoid and Group Gradings on Algebras and Monoid-Algebra Comodule Algebras |
| `Infinitesimal` | 90 | Infinitesimal Bialgebras and Quillen's Primitive Filtration |
| `LaurentBorel` | 115 | Laurent Borel Hopf Algebra Realizations of Paired Braided Skew-Primitives |
| `LocallyFinite` | 40 | Locally Finite Monoids, Locally Finite Algebras, and Antipode Rigidity |
| `ModuleCoalgebra/Adjoint` | 27 | Right Adjoint Action of Hopf Algebras on Module Coalgebras |
| `ModuleCoalgebra/Basic` | 82 | Right Module Coalgebras, Comultiplication Maps, and Canonical Wrappers |
| `PrimitiveComoduleInterop/SkewPrimitiveInfinitesimalBridge` | 85 | Skew-Primitive Elements, Rank-One & Two-Step Comodules, and Infinitesimal Coderivation Bridges |
| `PrimitiveEmbedding` | 58 | Symmetric-Tensor Primitive Embeddings in Bialgebras over Characteristic Zero |
| `QuantumSl2Borel` | 73 | Graded Laurent Quantum $\mathfrak{sl}_2$ Borel Models and Paired Systems |
| `Quotient` | 65 | Coalgebra and Bialgebra Quotient Universal Properties and Bi-Ideal Generation |
| `SelfDistributive/Basic` | 53 | Self-Distributive Algebras, Non-Counital Coalgebras, and Bialgebras |
| `SelfDistributive/QuandleRing` | 30 | Right-Action Quandles and Self-Distributive Bialgebra Structure on Quandle Rings |
| `SkewPairing` | 47 | Noncommutative Gaussian $q$-Binomial Calculus and Skew Bialgebra Pairings |
| `Subbialgebra/Basic` | 45 | Tensor Intersections of Subspaces and Subbialgebras over Commutative Semirings |
| `Subbialgebra/Field` | 24 | Subbialgebras over a Field: Complete Lattice, Induced Bialgebra Structure, and Corestriction |
| `Subbialgebra/Hopf` | 29 | Hopf Subbialgebras, Intrinsic Antipodes, and Lattice Closure over a Field |
| `SweedlerFour` | 143 | The Quantum Plane, Sign-Twisted Bialgebras, and Sweedler's Four-Dimensional Hopf Algebra |
| `Unitization` | 70 | Coalgebra Unitization, Product-Counit Bialgebras, and Band Monoid Bialgebras |

### Braided Skew-Primitive Generator Pairs and Quantum $\mathfrak{sl}_2$ Power Pairings

`PaperLib.Algebra.Bialgebra.BraidedSkewPrimitive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/BraidedSkewPrimitive.lean) · 87 public theorems · 5 definitions · 860 lines

This module develops positive and negative $q$-braided skew-primitive generator pairs in bialgebras over a commutative semiring, paired quantum $\mathfrak{sl}_2$ skew-primitive generator tuples under a skew bialgebra pairing, bialgebra morphism pushforwards and equivalence invariance, the two-generator orthogonality criterion, Gaussian $q^2$-binomial power coproduct formulas, and diagonal Gaussian $q^2$-factorial power pairings together with linear independence and one-dimensional subspace spanning consequences.

**Main declarations**

- `Bialgebra.IsPosBraidedSkewPrimitive`, `Bialgebra.isPosBraidedSkewPrimitive_iff`, `Bialgebra.isPosBraidedSkewPrimitive_iff_isSkewPrimitiveElem`, `Bialgebra.isPosBraidedSkewPrimitive_one_left_iff`: positive $q$-braided skew-primitive generator pairs $(\kappa, b_+)$ and bridges to `IsGroupLikeElem` and `Coalgebra.IsSkewPrimitiveElem`.
- `Bialgebra.IsNegBraidedSkewPrimitive`, `Bialgebra.isNegBraidedSkewPrimitive_iff`, `Bialgebra.isNegBraidedSkewPrimitive_iff_isSkewPrimitiveElem`, `Bialgebra.isNegBraidedSkewPrimitive_one_left_iff`: negative $q$-braided skew-primitive generator pairs $(\lambda, b_-)$ and bridges to `IsGroupLikeElem` and `Coalgebra.IsSkewPrimitiveElem`.
- `Bialgebra.IsPairedQuantumSl2SkewPrimitive`, `Bialgebra.isPairedQuantumSl2SkewPrimitive_iff`, `Bialgebra.isPairedQuantumSl2SkewPrimitive_comp_iff`, `Bialgebra.isPairedQuantumSl2SkewPrimitive_iff_two_orth`: paired quantum $\mathfrak{sl}_2$ skew-primitive generator tuples, bialgebra equivalence invariance, and the two-generator orthogonality criterion $P(\kappa, b_-) = 0 \wedge P(b_+, \lambda) = 0$.
- `IsPosBraidedSkewPrimitive.pow_mul_pow`, `IsPosBraidedSkewPrimitive.comul_pow_right`, `IsPosBraidedSkewPrimitive.comul_pow_mul_pow`, `IsNegBraidedSkewPrimitive.pow_mul_pow`, `IsNegBraidedSkewPrimitive.comul_pow_right`, `IsNegBraidedSkewPrimitive.comul_pow_mul_pow`: $q^2$-commutation monomial rules and Gaussian $q^2$-binomial power coproduct formulas.
- `Bialgebra.IsPairedQuantumSl2SkewPrimitive.pair_bPos_pow_bNeg_pow`, `Bialgebra.IsPairedQuantumSl2SkewPrimitive.linearIndependent_bPos_pow`, `Bialgebra.IsPairedQuantumSl2SkewPrimitive.linearIndependent_bNeg_pow`, `Bialgebra.span_pow_left_eq_of_finrank_eq_one`, `Bialgebra.basisFinOneLeftOfPairNeZero`, `Bialgebra.span_pow_right_eq_of_finrank_eq_one`, `Bialgebra.basisFinOneRightOfPairNeZero`: quantum $\mathfrak{sl}_2$ power pairings, nonvanishing, linear independence, and $1$-dimensional subspace spanning and bases.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Majid 1995](https://doi.org/10.1017/cbo9780511613104), *Foundations of Quantum Group Theory*; [Lusztig 2010](https://doi.org/10.1007/978-0-8176-4717-9), *Introduction to Quantum Groups*; [Klimyk & Schmüdgen 1997](https://doi.org/10.1007/978-3-642-60896-4), *Quantum Groups and Their Representations*; [Andruskiewitsch & Schneider 1998](https://doi.org/10.1006/jabr.1998.7643), *Lifting of Quantum Linear Spaces and Pointed Hopf Algebras of Order p³*; [Kharchenko 2015](https://doi.org/10.1007/978-3-319-22704-7_4), *Algebra of Skew-Primitive Elements*; [Andruskiewitsch & Schneider 2010](https://doi.org/10.4007/annals.2010.171.375), *On the classification of finite-dimensional pointed Hopf algebras*


### Universal Property and Left Adjunction $a(A, -) \dashv A \otimes -$ for Tambara's Algebra

`PaperLib.Algebra.Bialgebra.Coendomorphism.Adjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/Coendomorphism/Adjunction.lean) · 23 public theorems · 9 definitions · 500 lines

For a finite-dimensional associative unital algebra $A$ over a field $k$, this module proves the universal property of Tambara's coendomorphism algebra `Algebra.CoendAlg k A B` ($a(A, B)$) and its unit `Algebra.CoendAlg.unit` ($\eta_B : B \to A \otimes a(A, B)$), establishes the natural adjunction bijection $\mathrm{Hom}_{\mathrm{Alg}_k}(a(A, B), C) \simeq \mathrm{Hom}_{\mathrm{Alg}_k}(B, A \otimes C)$, constructs the functoriality `Algebra.CoendAlg.map`, contravariant left functoriality `Algebra.CoendAlg.mapLeft`, equivalence congruence `Algebra.CoendAlg.congr`, categorical functor `Algebra.CoendAlg.functor`, and adjunction `Algebra.CoendAlg.adjunction` ($a(A, -) \dashv A \otimes -$ on `AlgCat k`), and proves the scalar specialization $\mathrm{Hom}_{\mathrm{Alg}_k}(a(A, B), k) \simeq \mathrm{Hom}_{\mathrm{Alg}_k}(B, A)$ together with a concrete non-vacuity witness over `ℚ`.

**Main declarations**

- `Algebra.CoendAlg.lift`, `Algebra.CoendAlg.lift_gen`, `Algebra.CoendAlg.lift_basisGen`, `Algebra.CoendAlg.map_lift_comp_unit`, `Algebra.CoendAlg.lift_unique`: universal factorization of $k$-algebra homomorphisms $f : B \to A \otimes C$ through $\eta_B$.
- `Algebra.CoendAlg.adjEquiv`, `Algebra.CoendAlg.existsUnique_algHom_comp_unit`: natural bijection $\gamma_{B, C} : (a(A, B) \to_{\mathrm{Alg}_k} C) \simeq (B \to_{\mathrm{Alg}_k} A \otimes C)$.
- `Algebra.CoendAlg.map`, `Algebra.CoendAlg.mapLeft`, `Algebra.CoendAlg.congr`: covariant functoriality in $B$, contravariant functoriality in $A$, and isomorphism invariance of $a(A, B)$.
- `Algebra.CoendAlg.functor`, `Algebra.CoendAlg.adjunction`: Tambara's functor $a(A, -) : \mathrm{Alg}_k \to \mathrm{Alg}_k$ and left adjunction $a(A, -) \dashv A \otimes -$.
- `Algebra.CoendAlg.homFieldEquiv`, `Algebra.CoendAlg.homFieldEquiv_basis_apply`: specialization to $C = k$ identifying characters $a(A, B) \to k$ with algebra homomorphisms $B \to A$.
- `Algebra.CoendAlg.homFieldEquiv_rat_witness`: concrete non-vacuity witness over `ℚ`.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Majid 1995](https://doi.org/10.1017/cbo9780511613104), *Foundations of Quantum Group Theory*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Tambara 1990](https://doi.org/10.15083/00039390), *The coendomorphism bialgebra of an algebra*; [Takeuchi 1971](https://doi.org/10.2969/jmsj/02340561), *Free Hopf algebras generated by coalgebras*


### Tambara's Coendomorphism Algebra $a(A, B)$ and Universal Unit

`PaperLib.Algebra.Bialgebra.Coendomorphism.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/Coendomorphism/Basic.lean) · 22 public theorems · 6 definitions · 404 lines

For a finite-dimensional associative unital algebra $A$ over a field $k$ and an arbitrary associative unital $k$-algebra $B$, this module constructs Tambara's universal coendomorphism algebra `Algebra.CoendAlg k A B` ($a(A, B)$) as a basis-independent generators-and-relations quotient of `FreeAlgebra k (Module.Dual k A × B)` (Manin 1988, Tambara 1990), and equips it with the canonical unit homomorphism `Algebra.CoendAlg.unit` ($\eta_B : B \to A \otimes a(A, B)$).

**Main declarations**

- `Algebra.CoendAlg.dualEvalEquiv`: canonical $k$-linear equivalence `A ⊗[k] C ≃ₗ[k] (Module.Dual k A →ₗ[k] C)` for a finite-dimensional $k$-vector space `A`, together with naturality (`Algebra.CoendAlg.dualEvalEquiv_lTensor`, `Algebra.CoendAlg.dualEvalEquiv_map_id_left`), basis expansion (`Algebra.CoendAlg.dualEvalEquiv_symm_eq_sum`), and multiplicative evaluation (`Algebra.CoendAlg.dualEvalEquiv_mul_apply`).
- `Algebra.CoendAlg.exists_dual_mul_decomp`: existence of a finite dual decomposition of $\varphi \circ \mu_A$ for any linear functional $\varphi : A^*$.
- `Algebra.CoendRel`, `Algebra.CoendAlg`: defining relations and universal algebra `a(A, B)`.
- `Algebra.CoendAlg.gen`, `Algebra.CoendAlg.basisGen`: canonical generators $x_{\varphi, b}$ and coordinate generators $x_{s, i}$ with respect to bases of `A` and `B`, together with defining relations and extensionality (`Algebra.CoendAlg.hom_ext`, `Algebra.CoendAlg.hom_ext_basis`).
- `Algebra.CoendAlg.unit`: universal algebra homomorphism $\eta_B : B \to A \otimes a(A, B)$ with evaluation and basis expansion formulas (`Algebra.CoendAlg.dualEvalEquiv_unit`, `Algebra.CoendAlg.unit_apply_eq_sum`, `Algebra.CoendAlg.unit_basis_apply`).

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Majid 1995](https://doi.org/10.1017/cbo9780511613104), *Foundations of Quantum Group Theory*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Tambara 1990](https://doi.org/10.15083/00039390), *The coendomorphism bialgebra of an algebra*; [Takeuchi 1971](https://doi.org/10.2969/jmsj/02340561), *Free Hopf algebras generated by coalgebras*


### Generators-and-Relations Presentation of Tambara's Coendomorphism Algebra $a(A, B)$

`PaperLib.Algebra.Bialgebra.Coendomorphism.BasisPresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/Coendomorphism/BasisPresentation.lean) · 13 public theorems · 9 definitions · 417 lines

Given a finite-dimensional associative unital $k$-algebra $A$ with basis $\{e_s\}_{s \in \iota}$ containing $e_{s_0} = 1_A$ and an arbitrary associative unital $k$-algebra $B$ with basis $\{f_i\}_{i \in \kappa}$ containing $f_{i_0} = 1_B$, this module constructs the explicit structure-constant presentation `Algebra.CoendBasisAlg` of Tambara's universal coendomorphism algebra $a(A, B)$ (Manin 1988, Tambara 1990) and `Algebra.SelfBasisAlg` of the quantum symmetry semigroup $a(A) = a(A, A)$, establishes the canonical $k$-algebra isomorphism `Algebra.CoendBasisAlg.equivCoendAlg` onto `Algebra.CoendAlg k A B`, proves compatibility with the universal unit homomorphism $\eta_B : B \to A \otimes_k a(A, B)$, and constructs a finite basis of $A$ whose initial vector is $1_A$ whenever $A$ is nontrivial.

**Main declarations**

- `Algebra.CoendBasisRel`, `Algebra.CoendBasisAlg`: explicit generators-and-relations presentation of $a(A, B)$ via the structure constants of $A$ and $B$.
- `Algebra.CoendBasisAlg.gen`, `Algebra.CoendBasisAlg.gen_mul_rel`, `Algebra.CoendBasisAlg.gen_one_index`, `Algebra.CoendBasisAlg.hom_ext`: coordinate generators, defining structure-constant and unit relations, and extensionality on `CoendBasisAlg`.
- `Algebra.CoendBasisAlg.unit`, `Algebra.CoendBasisAlg.unit_basis`: explicit unit homomorphism $\eta_B^{\mathrm{basis}} : B \to A \otimes_k \mathrm{CoendBasisAlg}$ on basis vectors.
- `Algebra.CoendBasisAlg.toCoendAlg`, `Algebra.CoendBasisAlg.ofCoendAlg`, `Algebra.CoendBasisAlg.equivCoendAlg`, `Algebra.CoendBasisAlg.map_equivCoendAlg_comp_unit`: canonical $k$-algebra isomorphism `CoendBasisAlg k bA bB s₀ i₀ ≃ₐ[k] CoendAlg k A B` and unit compatibility $(\mathrm{id}_A \otimes \Phi) \circ \eta_B^{\mathrm{basis}} = \eta_B$.
- `Algebra.SelfBasisAlg`, `Algebra.SelfBasisAlg.equivCoendAlg`, `Algebra.SelfBasisAlg.map_equivCoendAlg_comp_unit`: self-algebra specialization $a(A) = a(A, A)$.
- `Algebra.CoendAlg.exists_basis_one`: existence of a `Fin (Module.finrank k A)`-indexed basis of any nontrivial finite-dimensional $k$-algebra $A$ whose `0`-th vector is $1_A$.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Majid 1995](https://doi.org/10.1017/cbo9780511613104), *Foundations of Quantum Group Theory*; [Tambara 1990](https://doi.org/10.15083/00039390), *The coendomorphism bialgebra of an algebra*


### Universal Coacting Bialgebra Structure on $a(A)$

`PaperLib.Algebra.Bialgebra.Coendomorphism.UniversalBialgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/Coendomorphism/UniversalBialgebra.lean) · 28 public theorems · 6 definitions · 750 lines

For any finite-dimensional associative unital $k$-algebra $A$ over a field $k$, this module equips Tambara's coendomorphism algebra `Algebra.CoendAlg k A A` ($a(A)$) with its canonical bialgebra structure (`instBialgebra`), proves uniqueness of this bialgebra structure among those making `Algebra.CoendAlg.unit k A A` ($\eta_A : A \to A \otimes a(A)$) a right comodule coaction on $A$, establishes the explicit basis and generator formulas for $\Delta$ and $\varepsilon$, equips $A$ with its canonical right $a(A)$-comodule algebra structure (`instComoduleAlgebra`), proves the universal initial-object property of $(a(A), \eta_A)$ in the category of bialgebras coacting on $A$, and establishes bialgebra isomorphism invariance `selfCongrBialg` under $k$-algebra equivalences $A \simeq_{\mathrm{Alg}_k} B$.

**Main declarations**

- `Algebra.CoendAlg.comulAlgHom`, `Algebra.CoendAlg.counitAlgHom`: canonical comultiplication and counit algebra homomorphisms on `CoendAlg k A A`.
- `Algebra.CoendAlg.instCoalgebraStruct`, `Algebra.CoendAlg.instCoalgebra`, `Algebra.CoendAlg.instBialgebra`: canonical `Bialgebra k (CoendAlg k A A)` instance.
- `Algebra.CoendAlg.comul_def`, `Algebra.CoendAlg.counit_def`, `Algebra.CoendAlg.bialgebra_comulAlgHom_eq`, `Algebra.CoendAlg.bialgebra_counitAlgHom_eq`: definitional and `Bialgebra` homomorphism identifications for comultiplication and counit.
- `Algebra.CoendAlg.comul_basisGen`, `Algebra.CoendAlg.comul_gen`, `Algebra.CoendAlg.counit_basisGen`, `Algebra.CoendAlg.counit_gen`: coordinate and generator formulas for comultiplication and counit.
- `Algebra.CoendAlg.instComoduleAlgebra`: canonical right `CoendAlg k A A`-comodule algebra structure on `A` with coaction `unit k A A`.
- `Algebra.CoendAlg.eq_instCoalgebra_of_comodule`, `Algebra.CoendAlg.eq_instBialgebra_of_comodule`: uniqueness of the coalgebra and bialgebra structures making `(A, unit k A A)` a right comodule.
- `Algebra.CoendAlg.liftBialg`, `Algebra.CoendAlg.existsUnique_bialgHom_of_comodule`, `Algebra.CoendAlg.equivBialgHomOfComoduleAlgebra`: universal property of $(a(A), \eta_A)$.
- `Algebra.CoendAlg.selfCongrBialg`: bialgebra equivalence `CoendAlg k A A ≃ₐc[k] CoendAlg k B B` induced by a `k`-algebra equivalence `e : A ≃ₐ[k] B`.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Majid 1995](https://doi.org/10.1017/cbo9780511613104), *Foundations of Quantum Group Theory*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Tambara 1990](https://doi.org/10.15083/00039390), *The coendomorphism bialgebra of an algebra*; [Takeuchi 1971](https://doi.org/10.2969/jmsj/02340561), *Free Hopf algebras generated by coalgebras*


### Commutative Associative Matched Pairs and Commutative Infinitesimal Bialgebras

`PaperLib.Algebra.Bialgebra.CommInfinitesimal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/CommInfinitesimal.lean) · 106 public theorems · 17 definitions · 1,025 lines

Coordinate-free theory of commutative associative bilinear multiplications, representations, contragredient duals, semi-direct products, Bai matched pairs, cocommutative coassociative coalgebras, and commutative and cocommutative infinitesimal bialgebras over any commutative ring `R`:

1. **Commutative associative multiplications** (`LinearMap.IsCommAssocMul`, `LinearMap.prodCommAssocMul`, `LinearMap.tensorCommAssocMul`) and bridges to `NonUnitalCommRing`.
2. **Representations, duals, coadjoints & semi-direct products** (`LinearMap.IsCommAssocRep`, `LinearMap.commAssocDualMap`, `LinearMap.commAssocDualRep`, `LinearMap.commAssocAdjoint`, `LinearMap.commAssocCoadjoint`, `LinearMap.semidirectCommAssocMul`).
3. **Matched pairs & bicrossed sums** (`LinearMap.IsCommAssocMatchedPair`, `LinearMap.matchedPairCommAssocMul`, `LinearMap.isCommAssocMul_matchedPairCommAssocMul_iff`).
4. **Cocommutative coassociative coalgebras & commutative infinitesimal bialgebras** (`TensorProduct.evalPair₂`, `TensorProduct.ext_of_evalPair₂`, `LinearMap.IsCocommCoassocCoalgebra`, `LinearMap.dualCommAssocMul`, `LinearMap.IsCommInfinitesimalBialgebra`, `LinearMap.evalCommAssocCoadjoint`, `LinearMap.isCommInfinitesimalBialgebra_iff_isCommAssocMatchedPair`) and Joni–Rota bridge.

**Main declarations**

- `LinearMap.IsCommAssocMul`, `LinearMap.isCommAssocMul_mul`, `LinearMap.prodCommAssocMul`, `LinearMap.isCommAssocMul_prodCommAssocMul_iff`, `LinearMap.tensorCommAssocMul`, `LinearMap.IsCommAssocMul.tensor`.
- `LinearMap.IsCommAssocRep`, `LinearMap.commAssocDualMap`, `LinearMap.IsCommAssocRep.neg_commAssocDualMap`, `LinearMap.commAssocDualRep`, `LinearMap.IsCommAssocRep.dual`, `LinearMap.commAssocAdjoint`, `LinearMap.commAssocCoadjoint`, `LinearMap.semidirectCommAssocMul`, `LinearMap.isCommAssocMul_semidirectCommAssocMul_iff`.
- `LinearMap.IsCommAssocMatchedPair`, `LinearMap.matchedPairCommAssocMul`, `LinearMap.isCommAssocMul_matchedPairCommAssocMul_iff`.
- `TensorProduct.evalPair₂`, `TensorProduct.evalPair₂_def`, `TensorProduct.ext_of_evalPair₂`, `LinearMap.IsCocommCoassocCoalgebra`, `LinearMap.dualCommAssocMul`, `LinearMap.isCocommCoassocCoalgebra_iff_dualCommAssocMul`, `LinearMap.isCocommCoassocCoalgebra_iff_of_dual`, `LinearMap.IsCommInfinitesimalBialgebra`, `LinearMap.isCommInfinitesimalBialgebra_mul_iff`, `LinearMap.evalCommAssocCoadjoint`, `LinearMap.isCommInfinitesimalBialgebra_iff_isCommAssocMatchedPair`, `LinearMap.not_isCommAssocRep_commAssocDualMap_mul`, `LinearMap.exists_nontrivial_isCommInfinitesimalBialgebra`.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Bai 2010](https://doi.org/10.4171/jncg/64), *Double constructions of Frobenius algebras, Connes cocycles and their duality*; [Aguiar 2000](https://doi.org/10.1090/conm/267/04262), *Infinitesimal Hopf algebras*; [Aguiar 2001](https://doi.org/10.1006/jabr.2001.8877), *On the Associative Analog of Lie Bialgebras*; [Takeuchi 1981](https://doi.org/10.1080/00927878108822621), *Matched pairs of groups and bismash products of hopf algebras*; [Molnar 1977](https://doi.org/10.1016/0021-8693(77)90208-3), *Semi-direct products of Hopf algebras*


### Equivariant Comodule Algebra Morphisms, Regular Ergodicity, and Parity Coactions

`PaperLib.Algebra.Bialgebra.ComoduleAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/ComoduleAlgebra.lean) · 77 public theorems · 16 definitions · 836 lines

Building directly on Layer 2's `TauCeti.Comodule` and `TauCeti.ComoduleAlgebra`, this module develops bundled equivariant algebra homomorphisms and isomorphisms between right comodule algebras over an `R`-bialgebra `H`, their functoriality on coinvariant subalgebras, injectivity of right coactions, scalar ergodicity of regular right coactions, and the `ℤ/2ℤ` polynomial parity coaction and reflection on `Polynomial ℤ`.

**Main declarations**

- `TauCeti.Comodule.injective_coact`, `TauCeti.ComoduleAlgebra.injective_coactAlgHom`: right counitality gives a left inverse `(rid ∘ (id ⊗ ε))` to any right coaction `Comodule.coact`, making both `Comodule.coact` and `ComoduleAlgebra.coactAlgHom` injective.
- `TauCeti.ComoduleAlgebra.Hom`, `TauCeti.ComoduleAlgebra.Hom.toComoduleHom`, `TauCeti.ComoduleAlgebra.Hom.id`, `TauCeti.ComoduleAlgebra.Hom.comp`, `TauCeti.ComoduleAlgebra.Hom.mapsTo_coinvariants`, `TauCeti.ComoduleAlgebra.Hom.coinvariantsMap`: bundled equivariant `R`-algebra homomorphisms between right `H`-comodule algebras, equipped with `FunLike`, `RingHomClass`, `AlgHomClass`, forgetful coercion to `TauCeti.Comodule.Hom`, identity and composition laws, and functorial restriction to `TauCeti.ComoduleAlgebra.coinvariants`.
- `TauCeti.ComoduleAlgebra.Equiv`, `TauCeti.ComoduleAlgebra.Equiv.toHom`, `TauCeti.ComoduleAlgebra.Equiv.symm`, `TauCeti.ComoduleAlgebra.Equiv.refl`, `TauCeti.ComoduleAlgebra.Equiv.trans`, `TauCeti.ComoduleAlgebra.Equiv.ofHomInv`, `TauCeti.ComoduleAlgebra.Equiv.coinvariantsEquiv`: bundled equivariant `R`-algebra equivalences between right `H`-comodule algebras, equipped with `EquivLike`, `RingEquivClass`, `AlgEquivClass`, inverse/reflexivity/transitivity combinators, and induced `R`-algebra equivalences on coinvariant subalgebras.
- `TauCeti.ComoduleAlgebra.one_mem_coinvariants`, `TauCeti.ComoduleAlgebra.trivial`, `TauCeti.ComoduleAlgebra.mem_coinvariants_trivial`, `TauCeti.ComoduleAlgebra.coinvariants_trivial_eq_top`, `TauCeti.Comodule.mem_fixedSubcomodule_self_iff`, `TauCeti.ComoduleAlgebra.mem_coinvariants_self_iff`, `TauCeti.ComoduleAlgebra.coinvariants_self_eq_bot`, `TauCeti.ComoduleAlgebra.single_notMem_coinvariants_instSelf`, `TauCeti.ComoduleAlgebra.single_one_notMem_coinvariants_addMonoidAlgebra_int`: unit coinvariance, trivial comodule algebra coinvariants, and regular coaction ergodicity characterizing fixed vectors of `(C, Δ)` and coinvariants of `(H, Δ)` as scalar multiples of `1`, together with `MonoidAlgebra R G` and `AddMonoidAlgebra ℤ ℤ` witnesses.
- `TauCeti.ComoduleAlgebra.zmod2PolyComoduleAlgebra`, `TauCeti.ComoduleAlgebra.X_sq_mem_coinvariants_zmod2Poly`, `TauCeti.ComoduleAlgebra.X_notMem_coinvariants_zmod2Poly`, `TauCeti.ComoduleAlgebra.zmod2PolyParityHom`, `TauCeti.ComoduleAlgebra.zmod2PolyParityEquiv`, `TauCeti.ComoduleAlgebra.zmod2PolyParityEquiv_ne_refl`: the `ℤ/2ℤ`-parity right comodule algebra structure on `Polynomial ℤ` sending `X ↦ X ⊗ₜ σ`, coinvariance of `X ^ 2` versus non-coinvariance of `X`, and the non-identity involutive equivariant reflection `X ↦ -X`.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Doi & Takeuchi 1986](https://doi.org/10.1080/00927878608823337), *Cleft comodule algebras for a bialgebra*; [Skryabin 2007](https://doi.org/10.1090/s0002-9947-07-03979-7), *Projectivity and freeness over comodule algebras*


### The Loday–Ronco Eulerian Idempotent and Reduced Deconcatenation

`PaperLib.Algebra.Bialgebra.EulerianIdempotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/EulerianIdempotent.lean) · 66 public theorems · 11 definitions · 996 lines

This module constructs the Loday–Ronco Eulerian idempotent on connected coalgebras over associative nonunital algebras, proves the antidiagonal product and coproduct recurrences of $\Psi_k = \mu^{(k)} \circ \Delta^{(k)}$, establishes primitive retraction, product annihilation, convolution-power decomposition, and primitive-power filtration generation on connected Loday–Ronco nonunital infinitesimal bialgebras, and equips $R[\mathbb{N}_+]$ with reduced deconcatenation.

**Main declarations**

- `InfinitesimalBialgebra.eulerianPartialSum`, `InfinitesimalBialgebra.eulerianIdempotent`, `InfinitesimalBialgebra.eulerianConvPow`, `InfinitesimalBialgebra.primPow`, `InfinitesimalBialgebra.eulerianIdempotentPrim`: partial Eulerian sums, the Eulerian idempotent, convolution powers, primitive-power submodules, and the primitive corestriction.
- `InfinitesimalBialgebra.iteratedMulComul_succ_mul`, `InfinitesimalBialgebra.comul_comp_iteratedMulComul_succ`, `InfinitesimalBialgebra.eulerianIdempotent_mul_eq_zero`, `InfinitesimalBialgebra.range_eulerianIdempotent`, `InfinitesimalBialgebra.primFiltration_eq_biSup_primPow`, `InfinitesimalBialgebra.iSup_primPow_eq_top`: rigidity, retraction, and filtration generation.
- `InfinitesimalBialgebra.PNatDeconcat`, `InfinitesimalBialgebra.basisElem`, `InfinitesimalBialgebra.deconcatComul`, `InfinitesimalBialgebra.isNonUnitalInfinitesimalBialgebra_deconcatComul`, `InfinitesimalBialgebra.isConnectedCoalgebra_deconcatComul`: $R[\mathbb{N}_+]$ with reduced deconcatenation.

**Sources**: [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Loday & Ronco 2006](https://doi.org/10.1515/crelle.2006.025), *On the structure of cofree Hopf algebras*; [Ronco 2002](https://doi.org/10.1016/s0021-8693(02)00097-2), *Eulerian idempotents and Milnor–Moore theorem for certain non-cocommutative Hopf algebras*; [Burgunder 2008](https://doi.org/10.5802/aif.2381), *Eulerian idempotent and Kashiwara-Vergne conjecture*; [Loday & Ronco 1998](https://doi.org/10.1006/aima.1998.1759), *Hopf Algebra of the Planar Binary Trees*


### Monoid and Group Gradings on Algebras and Monoid-Algebra Comodule Algebras

`PaperLib.Algebra.Bialgebra.GroupGrading` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/GroupGrading.lean) · 36 public theorems · 15 definitions · 962 lines

Develops internal monoid and group gradings `Algebra.GroupGrading R G A` on associative `R`-algebras, their characterization via homogeneous submodules (`GroupGrading.ofGroup` when `G` is a group), graded automorphisms and grading isomorphisms (`GroupGrading.Isomorphic`, `GroupGrading.isomorphic_iff_map_eq`), the Montgomery bijection with right `R[G]`-comodule algebra structures (`TauCeti.ComoduleAlgebra.groupGradingEquivComoduleAlgebra`), and concrete `[Nontrivial]` witnesses over `ℚ` including `DualNumber ℚ` and the nonabelian group algebra `ℚ[S₃]`.

**Main declarations**

- `Algebra.GroupGrading`: bundled internal `G`-grading on an `R`-algebra `A` indexed by a monoid `G`, equipped with `FunLike`, `@[ext]`, `Algebra.GroupGrading.ofGroup` (for groups `G`, where `1 ∈ A₁` follows automatically), `Algebra.GroupGrading.trivial`, `Algebra.GroupGrading.toGradedAlgebra`, and `Algebra.GroupGrading.ofGradedAlgebra`.
- `Algebra.GroupGrading.symm_map_mem`, `Algebra.GroupGrading.map_mem_iff`, `Algebra.GroupGrading.forall_map_mem_iff_map_eq`, `Algebra.GroupGrading.Isomorphic`, `Algebra.GroupGrading.isomorphic_iff_map_eq`, `Algebra.GroupGrading.isomorphicSetoid`: automatic inverse homogeneity and grading isomorphism equivalence relation.
- `TauCeti.ComoduleAlgebra.ext`, `Algebra.GroupGrading.toComoduleAlgebra`, `Algebra.GroupGrading.ofComoduleAlgebra`, `TauCeti.ComoduleAlgebra.groupGradingEquivComoduleAlgebra`, `Algebra.GroupGrading.isomorphic_iff_nonempty_comoduleEquiv`: Montgomery's bijection between `G`-gradings on `A` and right `R[G]`-comodule algebra structures on `A`.
- `Algebra.GroupGrading.monoidAlgebraSelf`, `Algebra.GroupGrading.toComoduleAlgebra_monoidAlgebraSelf`, `Algebra.GroupGrading.dualNumberParity`, `Algebra.GroupGrading.not_isomorphic_dualNumberParity_trivial`, `Algebra.GroupGrading.permThreeNonabelian_witness`: concrete positive, negative, and nonabelian `[Nontrivial]` witnesses over `ℚ`.

**Sources**: [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Cohen & Montgomery 1984](https://doi.org/10.1090/s0002-9947-1984-0728711-4), *Group-graded rings, smash products, and group actions*; [Dade 1980](https://doi.org/10.1007/bf01161413), *Group-graded rings and modules*


### Infinitesimal Bialgebras and Quillen's Primitive Filtration

`PaperLib.Algebra.Bialgebra.Infinitesimal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/Infinitesimal.lean) · 90 public theorems · 17 definitions · 868 lines

This module develops coassociative nonunital coalgebras, Quillen's primitive filtration and connected (conilpotent) coalgebras, iterated tensor power maps, iterated multiplications and convolution operators, Joni–Rota and Loday–Ronco infinitesimal bialgebras, principal square-zero derivations, unital-to-nonunital sign duality, and the multiplicativity of Quillen's primitive filtration.

**Main declarations**

- `InfinitesimalBialgebra.IsCoassociativeComul`, `InfinitesimalBialgebra.IteratedTensor`, `InfinitesimalBialgebra.iteratedComul`, `InfinitesimalBialgebra.prim`, `InfinitesimalBialgebra.primFiltration`, `InfinitesimalBialgebra.IsConnectedCoalgebra`: coassociativity, $(k+1)$-fold tensor powers, iterated coproducts, Quillen's primitive filtration, and connected coalgebras.
- `InfinitesimalBialgebra.iteratedTensorMap`, `InfinitesimalBialgebra.iteratedMul`, `InfinitesimalBialgebra.convMul`, `InfinitesimalBialgebra.convMulRight`, `InfinitesimalBialgebra.convMulLeft`, `InfinitesimalBialgebra.iteratedMulComul`: iterated tensor maps, iterated multiplications, and convolution operators.
- `InfinitesimalBialgebra.IsJoniRotaInfinitesimalBialgebra`, `InfinitesimalBialgebra.principalJoniRotaComul`, `InfinitesimalBialgebra.IsNonUnitalInfinitesimalBialgebra`, `InfinitesimalBialgebra.IsUnitalInfinitesimalBialgebra`: Joni–Rota and Loday–Ronco infinitesimal bialgebra predicates, sign duality, principal derivations, and filtration multiplicativity.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Joni & Rota 1979](https://doi.org/10.1002/sapm197961293), *Coalgebras and Bialgebras in Combinatorics*; [Aguiar 2000](https://doi.org/10.1090/conm/267/04262), *Infinitesimal Hopf algebras*; [Loday & Ronco 2006](https://doi.org/10.1515/crelle.2006.025), *On the structure of cofree Hopf algebras*; [Quillen 1969](https://doi.org/10.2307/1970725), *Rational Homotopy Theory*; [Aguiar 2001](https://doi.org/10.1006/jabr.2001.8877), *On the Associative Analog of Lie Bialgebras*


### Laurent Borel Hopf Algebra Realizations of Paired Braided Skew-Primitives

`PaperLib.Algebra.Bialgebra.LaurentBorel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/LaurentBorel.lean) · 115 public theorems · 31 definitions · 1,386 lines

This module proves that integer powers of group-like units in any bialgebra remain group-like, constructs the positive and negative commutative Laurent Borel $\mathbb{Q}$-Hopf algebras on the monoid algebra $\mathbb{Q}[\mathbb{N} \times \mathbb{Z}]$ together with their factorial skew bialgebra pairing at $q = 1$, and establishes specialization comparisons from Manin's $2 \times 2$ quantum matrix algebra `QuantumMatrixTwo ℚ (1 : ℚˣ)` (`QuantumMatrixTwo.comulAlgHom`).

**Main declarations**

- `IsGroupLikeElem.units_zpow`, `IsGroupLikeElem.comul_units_zpow`, `IsGroupLikeElem.counit_units_zpow`: integer powers of group-like units are group-like.
- `Bialgebra.RatLaurentBorel.evAlgHom`, `Bialgebra.RatLaurentBorel.algHom_ext`, `Bialgebra.RatLaurentBorel.evAlgHom_unique`: universal evaluation $\mathbb{Q}$-algebra homomorphism out of $\mathbb{Q}[\mathbb{N} \times \mathbb{Z}]$ and generator extensionality.
- `Bialgebra.PosRatLaurentBorel`, `Bialgebra.PosRatLaurentBorel.basis`, `Bialgebra.PosRatLaurentBorel.kappaUnit`, `Bialgebra.PosRatLaurentBorel.bPos`, `Bialgebra.PosRatLaurentBorel.posBorelComulAlgHom`, `Bialgebra.PosRatLaurentBorel.comulAlgHom`, `Bialgebra.PosRatLaurentBorel.instHopfAlgebra`, `Bialgebra.PosRatLaurentBorel.isPosBraidedSkewPrimitive`: positive Laurent Borel $\mathbb{Q}$-Hopf algebra realization at $q = 1$ (with backward-compatible alias `comulAlgHom`).
- `Bialgebra.NegRatLaurentBorel`, `Bialgebra.NegRatLaurentBorel.basis`, `Bialgebra.NegRatLaurentBorel.lamUnit`, `Bialgebra.NegRatLaurentBorel.bNeg`, `Bialgebra.NegRatLaurentBorel.negBorelComulAlgHom`, `Bialgebra.NegRatLaurentBorel.comulAlgHom`, `Bialgebra.NegRatLaurentBorel.instHopfAlgebra`, `Bialgebra.NegRatLaurentBorel.isNegBraidedSkewPrimitive`: negative Laurent Borel $\mathbb{Q}$-Hopf algebra realization at $q = 1$ (with backward-compatible alias `comulAlgHom`).
- `Bialgebra.ratLaurentBorelPairing`, `Bialgebra.isSkewPairing_ratLaurentBorelPairing`, `Bialgebra.isPairedQuantumSl2SkewPrimitive_ratLaurentBorel`: factorial skew bialgebra pairing and paired quantum $\mathfrak{sl}_2$ skew-primitive generator tuple at $q = 1$.
- `Bialgebra.PosRatLaurentBorel.fromQuantumMatrixOne`, `Bialgebra.PosRatLaurentBorel.comul_comp_fromQuantumMatrixOne`, `Bialgebra.NegRatLaurentBorel.fromQuantumMatrixOne`, `Bialgebra.NegRatLaurentBorel.comul_comp_fromQuantumMatrixOne`: canonical $\mathbb{Q}$-bialgebra specializations from `QuantumMatrixTwo ℚ (1 : ℚˣ)` intertwining `QuantumMatrixTwo.comulAlgHom` with `posBorelComulAlgHom` and `negBorelComulAlgHom`, plus non-injectivity and non-surjectivity witnesses distinguishing the $2$-generator Laurent Borel Hopf algebras from $M_1(2; \mathbb{Q})$.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Lusztig 2010](https://doi.org/10.1007/978-0-8176-4717-9), *Introduction to Quantum Groups*; [Jantzen 1995](https://doi.org/10.1090/gsm/006), *Lectures on Quantum Groups*; [Klimyk & Schmüdgen 1997](https://doi.org/10.1007/978-3-642-60896-4), *Quantum Groups and Their Representations*; [Andruskiewitsch & Schneider 1998](https://doi.org/10.1006/jabr.1998.7643), *Lifting of Quantum Linear Spaces and Pointed Hopf Algebras of Order p³*


### Locally Finite Monoids, Locally Finite Algebras, and Antipode Rigidity

`PaperLib.Algebra.Bialgebra.LocallyFinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/LocallyFinite.lean) · 40 public theorems · 4 definitions · 855 lines

This module introduces locally finite monoids (`Monoid.IsLocallyFinite`) and locally finite algebras (`Algebra.IsLocallyFinite`), proves equivalence invariance and the bridge to `Algebra.IsIntegral`, proves the Kegel–Wehrfritz directed-union theorem and Ikeda's monoid-algebra local finiteness theorem, establishes the Sweedler–Porst finitely generated subbialgebra exhaustion of bialgebras over a field, and proves antipode rigidity for finite-dimensional and locally finite subbialgebras of arbitrary Hopf algebras over a field:

1. **Locally finite monoids (`Monoid.IsLocallyFinite`)**: every finitely generated submonoid is finite; equivalence invariance (`Monoid.IsLocallyFinite.of_mulEquiv`, `MulEquiv.isLocallyFinite_iff`); equivalence with Layer 2's `TauCeti.Group.IsLocallyFinite` on groups; finite positive witness `Multiplicative (ZMod 2)` and infinite cyclic negative witness `Multiplicative ℕ`.
2. **Locally finite algebras (`Algebra.IsLocallyFinite`)**: every finitely generated `R`-subalgebra is module-finite over `R`; equivalence invariance (`Algebra.IsLocallyFinite.of_algEquiv`, `AlgEquiv.isLocallyFinite_iff`), canonical integrality bridge (`Algebra.IsLocallyFinite.isIntegral`, `Algebra.IsLocallyFinite.toIsIntegral`, `Algebra.IsLocallyFinite.of_isIntegral`, `Algebra.isLocallyFinite_iff_isIntegral`), Noetherian sufficient conditions, Kegel–Wehrfritz directed-union characterization over Noetherian commutative rings, and Ikeda's theorem `R[M]` is locally finite iff `M` is locally finite (with `ℚ[C₂]` and `ℚ[ℕ]` witnesses).
3. **Sweedler–Porst finitely generated subbialgebra exhaustion (`TauCeti.Subbialgebra.fgClosure`)**: smallest subcoalgebra `TauCeti.Subcoalgebra.closureFinset K T` containing `T : Finset B` over a field `K`, generated finitely generated subbialgebra `fgClosure K T`, monotonicity, directedness, exhaustion `⨆ T, fgClosure K T = ⊤`, and finite-dimensionality when `B` is locally finite.
4. **Antipode rigidity (`TauCeti.Subbialgebra.IsHopfSubbialgebra.of_finiteDimensional`, `of_isLocallyFinite`, `of_ambient_isLocallyFinite`)**: every finite-dimensional or locally finite subbialgebra of a `K`-Hopf algebra `H` is closed under `HopfAlgebra.antipode K` and admits an intrinsic two-sided antipode.

**Main declarations**

- `Monoid.IsLocallyFinite`, `Monoid.IsLocallyFinite.of_finite`, `Monoid.IsLocallyFinite.of_mulEquiv`, `MulEquiv.isLocallyFinite_iff`, `Monoid.isLocallyFinite_iff_groupIsLocallyFinite`, `Monoid.IsLocallyFinite.of_group`, `Monoid.IsLocallyFinite.toGroupIsLocallyFinite`, `Monoid.isLocallyFinite_multiplicative_zmod2`, `Monoid.not_isLocallyFinite_multiplicative_nat`: locally finite monoids, equivalence transfer, group bridge, and witnesses.
- `Algebra.IsLocallyFinite`, `Algebra.IsLocallyFinite.of_algEquiv`, `AlgEquiv.isLocallyFinite_iff`, `Algebra.IsLocallyFinite.isIntegral`, `Algebra.IsLocallyFinite.toIsIntegral`, `Algebra.IsLocallyFinite.of_isIntegral`, `Algebra.isLocallyFinite_iff_isIntegral`, `Algebra.IsLocallyFinite.of_isNoetherian`, `Algebra.IsLocallyFinite.of_finite`, `Algebra.IsLocallyFinite.exists_directed_iSup_eq_top`, `Subalgebra.adjoin_le_of_directed_iSup_eq_top`, `Algebra.isLocallyFinite_iff_exists_directed_iSup_finite`: locally finite algebras, equivalence transfer, `Algebra.IsIntegral` bridge, and the Kegel–Wehrfritz directed-union characterization.
- `Monoid.isLocallyFinite_of_monoidAlgebra`, `MonoidAlgebra.instIsLocallyFinite`, `MonoidAlgebra.isLocallyFinite_iff`, `MonoidAlgebra.isLocallyFinite_rat_zmod2`, `MonoidAlgebra.not_isLocallyFinite_rat_nat`: Ikeda's monoid-algebra theorem and witnesses.
- `TauCeti.Subcoalgebra.closureFinset`, `TauCeti.Subbialgebra.fgClosure`, `TauCeti.Subbialgebra.fg_toSubalgebra_fgClosure`, `TauCeti.Subbialgebra.iSup_fgClosure_eq_top`, `TauCeti.Subbialgebra.instFiniteDimensionalFgClosure`, `TauCeti.Subbialgebra.exists_finiteDimensional_subbialgebra_mem`: Sweedler–Porst exhaustion.
- `TauCeti.Subbialgebra.IsHopfSubbialgebra.of_finiteDimensional`, `TauCeti.Subbialgebra.AdmitsAntipode.of_finiteDimensional`, `TauCeti.Subbialgebra.IsHopfSubbialgebra.of_isLocallyFinite`, `TauCeti.Subbialgebra.IsHopfSubbialgebra.of_ambient_isLocallyFinite`: antipode rigidity.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Balachandran, Jo & Marmo 2010](https://doi.org/10.1142/7872), *Group Theory and Hopf Algebras*; [Jacobson 1956](https://doi.org/10.1090/coll/037), *Structure of Rings*; [Hall 1959](https://doi.org/10.1112/jlms/s1-34.3.305), *Some Constructions for Locally Finite Groups*; [Liu 2000](https://doi.org/10.1080/00927870008827120), *Group identities on units of locally finite algebras and twisted group algebras*; [Heckenberger & Kolb 2004](https://doi.org/10.1112/s0024611504014777), *The locally finite part of the dual coalgebra of quantized irreducible flag manifolds*


### Right Adjoint Action of Hopf Algebras on Module Coalgebras

`PaperLib.Algebra.Bialgebra.ModuleCoalgebra.Adjoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/ModuleCoalgebra/Adjoint.lean) · 27 public theorems · 8 definitions · 717 lines

This module develops the right adjoint action `ad_y(x) = ∑ y_{(1)}, S(y_{(1)}) * x * y_{(2)}` of a Hopf algebra `H` over a commutative semiring `R` on itself, the dedicated carrier wrapper `PaperLib.HopfAlgebra.RightAdjoint R H`, its unconditional right `H`-module and counit compatibility laws, its right `H`-module coalgebra structure when `H` is cocommutative, and non-trivial positive and sharpness witnesses.

**Main definitions**

- `PaperLib.HopfAlgebra.rightAdjointAux`, `PaperLib.HopfAlgebra.rightAdjointMap`: basis-free construction of the right adjoint action `ad_y(x) = ∑ y_{(1)}, S(y_{(1)}) * x * y_{(2)}` via `TensorProduct.lift` and `CoalgebraStruct.comul`.
- `PaperLib.HopfAlgebra.RightAdjoint`, `PaperLib.HopfAlgebra.RightAdjoint.equiv`, `PaperLib.HopfAlgebra.RightAdjoint.linearEquiv`, `PaperLib.HopfAlgebra.RightAdjoint.coalgEquiv`: dedicated carrier wrapper carrying the transferred `R`-coalgebra structure and right adjoint `H`-module action.
- `PaperLib.HopfAlgebra.RightAdjoint.instModuleOp`, `PaperLib.HopfAlgebra.RightAdjoint.instIsScalarTowerOp`: right `H`-module structure and scalar tower compatibility on `PaperLib.HopfAlgebra.RightAdjoint R H`.

**Main results**

- `PaperLib.HopfAlgebra.rightAdjointMap_apply_sum`, `PaperLib.HopfAlgebra.rightAdjointMap_one`, `PaperLib.HopfAlgebra.rightAdjointMap_apply_one`, `PaperLib.HopfAlgebra.rightAdjointMap_mul`: Sweedler sum expansion and right-action laws for `PaperLib.HopfAlgebra.rightAdjointMap`.
- `PaperLib.HopfAlgebra.rightAdjointMap_groupLike`, `PaperLib.HopfAlgebra.rightAdjointMap_primitive`: specializations to group-like elements (conjugation) and primitive elements (commutator).
- `PaperLib.HopfAlgebra.counit_rightAdjointMap`, `PaperLib.HopfAlgebra.RightAdjoint.counit_op_smul`: unconditional counit compatibility.
- `PaperLib.HopfAlgebra.RightAdjoint.instIsActionComulCompatible`, `PaperLib.HopfAlgebra.RightAdjoint.instIsRightModuleCoalgebra`, `PaperLib.HopfAlgebra.comul_rightAdjointMap`: right `H`-module coalgebra structure and Sweedler coproduct expansion when `H` is cocommutative.
- `PaperLib.HopfAlgebra.RightAdjoint.isRightModuleCoalgebra_permFinThree`, `PaperLib.HopfAlgebra.RightAdjoint.not_isActionComulCompatible_sweedlerFour`: positive witness over `ℚ[S₃]` and sharpness witness over `_root_.HopfAlgebra.SweedlerFour ℚ`.

**Literature-linked results**

- *theorem, close match* — Right H-module laws, counit compatibility, and right module-coalgebra compatibility of the Hopf adjoint action. (27 declarations; Montgomery 1993; Milnor & Moore 1965; Schneider 1990)

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Milnor & Moore 1965](https://doi.org/10.2307/1970615), *On the Structure of Hopf Algebras*; [Schneider 1990](https://doi.org/10.1007/bf02764619), *Principal homogeneous spaces for arbitrary Hopf algebras*


### Right Module Coalgebras, Comultiplication Maps, and Canonical Wrappers

`PaperLib.Algebra.Bialgebra.ModuleCoalgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/ModuleCoalgebra/Basic.lean) · 82 public theorems · 28 definitions · 1,484 lines

This module develops comultiplication-compatible linear maps (`PaperLib.Coalgebra.IsComulMap`), right module coalgebras over a bialgebra (`PaperLib.Bialgebra.IsActionComulCompatible`, `PaperLib.Bialgebra.IsRightModuleCoalgebra`), equivariant morphisms and equivalences (`PaperLib.Bialgebra.RightModCoalgHom`, `PaperLib.Bialgebra.RightModCoalgEquiv`), and the three canonical carrier wrappers (`PaperLib.Bialgebra.TrivialRightModule`, `PaperLib.Bialgebra.RightReg`, `PaperLib.Bialgebra.TensorRightModule`).

**Main definitions**

- `PaperLib.Coalgebra.IsComulMap`, `PaperLib.CoalgEquiv.ofBijectiveIsComulMap`: comultiplication-compatible linear maps and promotion of bijective comultiplication maps to coalgebra equivalences.
- `PaperLib.Bialgebra.rightActMap`, `PaperLib.Bialgebra.pairRightAction`, `PaperLib.Bialgebra.IsActionComulCompatible`, `PaperLib.Bialgebra.IsRightModuleCoalgebra`, `PaperLib.Bialgebra.rightActCoalgHom`: right module coalgebras over an `R`-bialgebra.
- `PaperLib.Bialgebra.RightModCoalgHom`, `PaperLib.Bialgebra.RightModCoalgEquiv`: equivariant morphisms and equivalences of right module coalgebras.
- `PaperLib.Bialgebra.TrivialRightModule`, `PaperLib.Bialgebra.RightReg`, `PaperLib.Bialgebra.TensorRightModule`: trivial, regular, and diagonal tensor-product right module coalgebra carriers.

**Main results**

- `PaperLib.Coalgebra.IsComulMap.counit_comp_of_bijective`: every bijective linear comultiplication map between coalgebras preserves the counit automatically.
- `PaperLib.Bialgebra.TrivialRightModule.instIsRightModuleCoalgebra`, `PaperLib.Bialgebra.RightReg.instIsRightModuleCoalgebra`: unconditional right module-coalgebra structures on the trivial and regular carriers.
- `PaperLib.Bialgebra.TensorRightModule.counit_op_smul`, `PaperLib.Bialgebra.TensorRightModule.instIsActionComulCompatible`, `PaperLib.Bialgebra.TensorRightModule.instIsRightModuleCoalgebra`: unconditional counit compatibility and cocommutative diagonal tensor-product closure.

**Literature-linked results**

- *theorem, close match* — Closure properties, isomorphism criteria, and comultiplication compatibility theorems for right module coalgebras. (82 declarations; Doi 1992; Brzeziński 1999; Dăscălescu, Năstăsescu & Raianu 2001)

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Doi 1992](https://doi.org/10.1016/0021-8693(92)90160-n), *Unifying Hopf modules*; [Brzeziński 1999](https://doi.org/10.1006/jabr.1998.7738), *On Modules Associated to Coalgebra Galois Extensions*; [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*


### Skew-Primitive Elements, Rank-One & Two-Step Comodules, and Infinitesimal Coderivation Bridges

`PaperLib.Algebra.Bialgebra.PrimitiveComoduleInterop.SkewPrimitiveInfinitesimalBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/PrimitiveComoduleInterop/SkewPrimitiveInfinitesimalBridge.lean) · 85 public theorems · 25 definitions · 1,399 lines

Bridges between group-like elements, skew-primitive and braided skew-primitive elements, right comodules, Lie and braided commutators, coderivations, and infinitesimal bialgebras:

1. **Group-Like Elements and Invertible Rank-One Comodules**: `grouplike_gives_oneDimComodule`, `oneDimComoduleEquivGroupLike`, `oneDimComoduleTensorIsoMul`, `oneDimComoduleTensorInvIsoTrivial`, `hopfAlgebraGrouplikeOneDimComoduleInvertible`, `posBraidedSkewPrimitiveOneDimComodule`, `negBraidedSkewPrimitiveOneDimComodule`.
2. **Skew-Primitive Elements and Two-Dimensional Triangular Comodule Extensions**: `twoStepComoduleCoact`, `skewPrimitive_gives_twoStepComoduleExtension`, `twoStepExtensionInlHom`, `twoStepExtensionSndHom`, `twoStepExtension_range_inl_eq_ker_snd`, `twoStepExtension_coefficientMatrix`, `twoStepTriangularCoact_isComodule_iff`, `twoStepComoduleExtension_splits_iff`, `posBraidedSkewPrimitiveTwoStepComoduleExtension`, `negBraidedSkewPrimitiveTwoStepComoduleExtension`.
3. **Closedness of Primitives under Lie and Braided Commutators**: `primitiveSubmodule`, `primitiveLieSubalgebra`, `braidedCommutator`, `braidedCommutator_isSkewPrimitiveElem`, `mixedSkewPrimitive_commutator_isSkewPrimitiveElem`, `posBraidedSkewPrimitive_braidedCommutator_isSkewPrimitiveElem`, `posNegBraidedSkewPrimitive_commutator_isSkewPrimitiveElem`.
4. **Unital/Counital Compatibility of Infinitesimal Coderivation Bialgebras**: `IsTensorBimoduleDerivation`, `infinitesimalComul_coderivation_bridge`, `not_exists_counit_of_isJoniRotaInfinitesimalBialgebra`, `coalgOfUnitalInfinitesimal`, `isGroupLikeElem_one_coalgOfUnitalInfinitesimal`, `coderivation_map_one_isPrimitive_coalgOfUnitalInfinitesimal`, `reducedInfinitesimalComul_mul_of_mem_ker`, `polyDeconcatComul`, `polyDeconcatCoalg`, and positive/negative separation witnesses over `ℚ`.

**Public declarations** (extracted from source; the module docstring lists none)

`grouplike_gives_oneDimComodule`, `grouplike_gives_oneDimComodule_def`, `grouplike_gives_oneDimComodule_coact_apply`, `grouplike_gives_oneDimComodule_coact_one`, `grouplike_gives_oneDimComodule_coact`, `grouplike_gives_oneDimComodule_one`, `oneDimComoduleEquivGroupLike`, `oneDimComoduleEquivGroupLike_apply`, `oneDimComoduleEquivGroupLike_symm_apply`, `oneDimComoduleTensorIsoMul`, `oneDimComoduleTensorIsoMul_hom_apply`, `oneDimComoduleTensorIsoMul_inv_apply`, `oneDimComoduleTensorInvIsoTrivial`, `oneDimComoduleTensorInvIsoTrivial_hom_apply`, `oneDimComoduleTensorInvIsoTrivial_inv_apply`, `posBraidedSkewPrimitiveOneDimComodule`, `posBraidedSkewPrimitiveOneDimComodule_coact_apply`, `posBraidedSkewPrimitivePowOneDimComodule`, `posBraidedSkewPrimitivePowOneDimComodule_coact_apply`, `negBraidedSkewPrimitiveOneDimComodule`, `negBraidedSkewPrimitiveOneDimComodule_coact_apply`, `hopfAlgebraGrouplikeOneDimComoduleInvertible`, `hopfAlgebraGrouplikeOneDimComoduleInvertible_hom_apply`, `hopfAlgebraGrouplikeOneDimComoduleInvertible_inv_apply`, `twoStepComoduleCoact`, `twoStepComoduleCoact_apply`, `twoStepComoduleCoact_one_zero`, `twoStepComoduleCoact_zero_one`, `skewPrimitive_gives_twoStepComoduleExtension`, `skewPrimitive_gives_twoStepComoduleExtension_coact`, `skewPrimitive_gives_twoStepComoduleExtension_coact_apply`, `twoStepExtensionInlHom`, `twoStepExtensionInlHom_apply`, `twoStepExtensionInlHom_injective`, `twoStepExtensionSndHom`, `twoStepExtensionSndHom_apply`, `twoStepExtensionSndHom_surjective`, `twoStepExtension_range_inl_eq_ker_snd`, `twoStepExtension_coefficientMatrix`, `twoStepTriangularCoact_isComodule_iff` …

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Kharchenko 2015](https://doi.org/10.1007/978-3-319-22704-7_4), *Algebra of Skew-Primitive Elements*; [Aguiar 2000](https://doi.org/10.1090/conm/267/04262), *Infinitesimal Hopf algebras*; [Milnor & Moore 1965](https://doi.org/10.2307/1970615), *On the Structure of Hopf Algebras*; [Andruskiewitsch & Graña 2003](https://doi.org/10.1016/s0001-8708(02)00071-3), *From racks to pointed Hopf algebras*; [Kharchenko 2006](https://doi.org/10.1016/j.jalgebra.2006.02.037), *Connected braided Hopf algebras*


### Symmetric-Tensor Primitive Embeddings in Bialgebras over Characteristic Zero

`PaperLib.Algebra.Bialgebra.PrimitiveEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/PrimitiveEmbedding.lean) · 58 public theorems · 10 definitions · 1,051 lines

This module develops the primitive submodule and counit-kernel projection of a bialgebra, pure iterated tensors and iterated dual functionals on `InfinitesimalBialgebra.IteratedTensor`, the iterated reduced coproduct and its tensor-shuffle formula on products of primitive elements, the symmetrization linear map `Bialgebra.symmPrimMap` (and algebra homomorphism `Bialgebra.symmPrimAlgHom` for pairwise commuting generators), unconditional injectivity of `symmPrimMap` and surjectivity of its dual map for linearly independent primitive families over fields of characteristic zero, together with positive and sharpness witnesses.

**Main declarations**

- `Bialgebra.primitiveSubmodule`, `Bialgebra.counitKerProj`: primitive submodule $\mathrm{Prim}(H)$ and counit-kernel idempotent projection $\pi = \mathrm{id}_H - \eta \circ \varepsilon$.
- `Bialgebra.pureIteratedTensor`, `Bialgebra.iteratedTensorFunctional`, `Bialgebra.reducedIteratedComul`: pure $(r+1)$-fold tensors, evaluation of tuples of linear functionals, and iterated reduced coproduct $\bar{\Delta}^{(r)} = \pi^{\otimes (r+1)} \circ \Delta^{(r)}$.
- `Bialgebra.iteratedComul_listOfFn_prod`, `Bialgebra.reducedIteratedComul_listOfFn_prod_eq_zero`, `Bialgebra.reducedIteratedComul_listOfFn_prod_eq_sum_perm`: slot-partition formula, vanishing below degree $r + 1$, and permutation shuffle sum in degree $r + 1$.
- `Bialgebra.symmListProd`, `Bialgebra.symmMultisetProd`, `Bialgebra.symmPrimMap`, `Bialgebra.symmPrimAlgHom`: symmetrized monomial map $K[X_i : i \in \iota] \to_K H$ and its algebra-homomorphism refinement for pairwise commuting families.
- `Bialgebra.injective_symmPrimMap`, `Bialgebra.surjective_dual_symmPrimMap`, `Bialgebra.injective_symmPrimAlgHom`, `Bialgebra.injective_aeval_of_isPrimitiveElem`: unconditional injectivity and dual surjectivity over fields of characteristic zero.

**Sources**: [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Milnor & Moore 1965](https://doi.org/10.2307/1970615), *On the Structure of Hopf Algebras*; [Quillen 1969](https://doi.org/10.2307/1970725), *Rational Homotopy Theory*; [Loday & Ronco 2006](https://doi.org/10.1515/crelle.2006.025), *On the structure of cofree Hopf algebras*


### Graded Laurent Quantum $\mathfrak{sl}_2$ Borel Models and Paired Systems

`PaperLib.Algebra.Bialgebra.QuantumSl2Borel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/QuantumSl2Borel.lean) · 73 public theorems · 8 definitions · 1,010 lines

This module formalizes one-dimensional graded Laurent quantum $\mathfrak{sl}_2$ Borel models and paired systems over commutative semirings, proves their transport invariance and PBW structure formulas, constructs canonical positive and negative Borel bialgebra isomorphisms, establishes closed-form PBW basis pairings and Drinfeld double commutation equivariance, and realizes scaled rational Laurent Borel Hopf models over $\mathbb{Q}$.

**Main declarations**

- `IsPosQuantumSl2BorelModel`, `IsNegQuantumSl2BorelModel`, `IsPairedQuantumSl2BorelSystem`: graded Laurent quantum $\mathfrak{sl}_2$ Borel models and paired systems.
- `IsPosBraidedSkewPrimitive.units_zpow_mul_pow`, `IsPosQuantumSl2BorelModel.basis_mul_basis`, `IsPosQuantumSl2BorelModel.comul_basis`, `IsNegBraidedSkewPrimitive.pow_mul_units_zpow`, `IsNegQuantumSl2BorelModel.basis_mul_basis`, `IsNegQuantumSl2BorelModel.comul_basis`: integer-exponent $q^2$-commutation and PBW basis product, coproduct, and counit formulas.
- `posQuantumSl2BorelBialgEquiv`, `posQuantumSl2BorelBialgEquiv_unique`, `negQuantumSl2BorelBialgEquiv`, `negQuantumSl2BorelBialgEquiv_unique`: canonical positive and negative Laurent Borel $k$-bialgebra isomorphisms and PBW-basis uniqueness.
- `IsPairedQuantumSl2BorelSystem.cartanPairUnit`, `IsPairedQuantumSl2BorelSystem.pair_basis`, `IsPairedQuantumSl2BorelSystem.forall_pair_basis_eq_iff`, `congr_drinfeldCommTerm_of_forall_pair_basis_eq`: Cartan pairing unit, closed-form PBW basis pairings, generator-agreement criterion, and Drinfeld double commutation equivariance.
- `scaledPosRatLaurentBorelBasis`, `scaledNegRatLaurentBorelBasis`, `isPairedQuantumSl2BorelSystem_scaledRatLaurentBorel`, `congr_drinfeldCommTerm_scaledRatLaurentBorel`: scaled rational Laurent Borel realizations.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Lusztig 2010](https://doi.org/10.1007/978-0-8176-4717-9), *Introduction to Quantum Groups*; [Jantzen 1995](https://doi.org/10.1090/gsm/006), *Lectures on Quantum Groups*; [Joseph 1995](https://doi.org/10.1007/978-3-642-78400-2), *Quantum Groups and Their Primitive Ideals*; [Andruskiewitsch & Schneider 1998](https://doi.org/10.1006/jabr.1998.7643), *Lifting of Quantum Linear Spaces and Pointed Hopf Algebras of Order p³*; [Chen 1999](https://doi.org/10.1007/bf02650666), *Skew pairing, Cocycle deformations and double crossproducts*


### Coalgebra and Bialgebra Quotient Universal Properties and Bi-Ideal Generation

`PaperLib.Algebra.Bialgebra.Quotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/Quotient.lean) · 65 public theorems · 17 definitions · 1,230 lines

This module develops universal quotient factorizations and first isomorphism theorems for coalgebras and bialgebras, proves one-sided and two-sided bi-ideal generation from coideals in bialgebras, and establishes the sign-twisted quantum plane quotient bialgebra presentation of Sweedler's four-dimensional Hopf algebra `HopfAlgebra.SweedlerFour R` under standard Lean axioms:

1. **Coalgebra quotients and first isomorphism theorems (`PaperLib.Coalgebra.Quotient`, `PaperLib.CoalgHom`, `PaperLib.Subcoalgebra`)**: universal factorization `PaperLib.Coalgebra.Quotient.liftCoalgHom`, kernel coideal theorem and first isomorphism `PaperLib.CoalgHom.quotientKerEquivOfSurjective` over a commutative ring, and unconditional kernel coideals, subcoalgebra coalgebra instances, corestriction `PaperLib.CoalgHom.rangeRestrict`, and image isomorphism `PaperLib.CoalgHom.quotientKerEquivRange` over a field.
2. **One-sided and two-sided bi-ideal generation**: left-ideal coideal generation `PaperLib.Submodule.IsCoideal.idealSpan`, two-sided bi-ideal generation `PaperLib.Submodule.IsCoideal.twoSidedIdealSpan` and `PaperLib.Submodule.IsCoideal.twoSidedIdealFromIdeal`, the right-span formula `PaperLib.Ideal.twoSidedSpan_restrictScalars_of_leftIdeal` over any commutative semiring, and the negative coideal witness `PaperLib.QuantumPlane.not_isCoideal_span_y_cube`.
3. **Bialgebra quotients and first isomorphism theorems (`PaperLib.Bialgebra.Quotient`, `PaperLib.BialgHom`)**: surjectivity of `TauCeti`'s `Bialgebra.Quotient.liftBialgHom`, coideal-killing quotient lift `PaperLib.Bialgebra.Quotient.liftOfCoideal`, surjective first isomorphism `PaperLib.BialgHom.quotientKerEquivOfSurjective`, and field image isomorphism `PaperLib.BialgHom.quotientKerEquivRange` onto `BialgHom.rangeBialg`.
4. **Sign-twisted quantum plane presentation of `HopfAlgebra.SweedlerFour R`**: coideal `PaperLib.HopfAlgebra.SweedlerFour.quantumPlaneCoideal R = span_R {x² - 1, y²}` and two-sided bi-ideal `PaperLib.HopfAlgebra.SweedlerFour.quantumPlaneIdeal R` in `TauCeti.QuantumPlane (-1 : R)`, unique surjective bialgebra morphism `PaperLib.HopfAlgebra.SweedlerFour.fromQuantumPlane`, and canonical bialgebra equivalence `PaperLib.HopfAlgebra.SweedlerFour.quantumPlaneQuotientBialgEquiv`.

**Main declarations**

- `PaperLib.Coalgebra.Quotient.liftCoalgHom`, `PaperLib.CoalgHom.isCoideal_ker_of_surjective`, `PaperLib.CoalgHom.quotientKerEquivOfSurjective`, `PaperLib.CoalgHom.rangeCoalg`, `PaperLib.Subcoalgebra.instCoalgebra`, `PaperLib.Subcoalgebra.subtypeCoalgHom`, `PaperLib.CoalgHom.isCoideal_ker`, `PaperLib.CoalgHom.codRestrict`, `PaperLib.CoalgHom.rangeRestrict`, `PaperLib.CoalgHom.quotientKerEquivRange`: coalgebra quotient universal property, kernel coideals, and first isomorphism theorems.
- `PaperLib.Ideal.twoSidedSpan`, `PaperLib.Ideal.twoSidedSpan_restrictScalars_of_leftIdeal`, `PaperLib.TwoSidedIdeal.asIdeal_span_eq_twoSidedSpan`, `PaperLib.TwoSidedIdeal.asIdeal_fromIdeal_restrictScalars`, `PaperLib.Submodule.IsCoideal.idealSpan`, `PaperLib.Submodule.IsCoideal.twoSidedIdealSpan`, `PaperLib.Submodule.IsCoideal.twoSidedIdealFromIdeal`, `PaperLib.QuantumPlane.not_isCoideal_span_y_cube`: bi-ideal generation and coideal witnesses.
- `PaperLib.Bialgebra.Quotient.liftBialgHom_surjective`, `PaperLib.Bialgebra.Quotient.liftOfCoideal`, `PaperLib.BialgHom.isCoideal_ker_of_surjective`, `PaperLib.BialgHom.quotientKerEquivOfSurjective`, `PaperLib.BialgHom.isCoideal_ker`, `PaperLib.BialgHom.quotientKerEquivRange`: bialgebra quotient factorizations and first isomorphism theorems.
- `PaperLib.HopfAlgebra.SweedlerFour.quantumPlaneCoideal`, `PaperLib.HopfAlgebra.SweedlerFour.quantumPlaneIdeal`, `PaperLib.HopfAlgebra.SweedlerFour.fromQuantumPlane`, `PaperLib.HopfAlgebra.SweedlerFour.toQuantumPlaneQuotient`, `PaperLib.HopfAlgebra.SweedlerFour.quantumPlaneQuotientBialgEquiv`: sign-twisted quantum plane quotient bialgebra presentation of `H₄(R)`.

**Literature-linked results**

- *theorem, exact match* — Universal quotient factorization, first isomorphism theorems for coalgebras and bialgebras, and bi-ideal generation from coideals. (65 declarations; Montgomery 1993; Radford 2011; Kassel 1995; Takeuchi 1971)

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Takeuchi 1971](https://doi.org/10.2969/jmsj/02340561), *Free Hopf algebras generated by coalgebras*


### Self-Distributive Algebras, Non-Counital Coalgebras, and Bialgebras

`PaperLib.Algebra.Bialgebra.SelfDistributive.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/SelfDistributive/Basic.lean) · 53 public theorems · 11 definitions · 986 lines

This module develops general algebraic foundations for right self-distributive algebras, non-counital coassociative coalgebras, finite-dimensional algebra--coalgebra duality without unit or counit assumptions, and non-counital self-distributive bialgebras over commutative rings and fields.

**Main definitions**

- `PaperLib.NonAssocAlgebra.IsSelfDistributive`: right self-distributive algebras and magmas.
- `PaperLib.Coalgebra.IsCounit`, `PaperLib.Coalgebra.HasCounit`, `PaperLib.Coalgebra.IsCocommComul`: counit and cocommutativity predicates for coassociative non-counital comultiplications `Δ : C →ₗ[R] C ⊗[R] C`.
- `PaperLib.Coalgebra.DualAlg`, `PaperLib.Coalgebra.DualAlg.equiv`, `PaperLib.Coalgebra.dualComul`: dual algebra of a non-counital coalgebra and dual comultiplication of a finite projective algebra.
- `PaperLib.Bialgebra.IsNonCounitalBialgebra`, `PaperLib.Bialgebra.IsNonCounitalBialgebra.toNonUnitalAlgHom`, `PaperLib.Bialgebra.sdMulMap`, `PaperLib.Bialgebra.IsSelfDistributiveBialgebra`: non-counital and self-distributive bialgebras.

**Main results**

- `PaperLib.NonAssocAlgebra.IsSelfDistributive.mul_mul_mul_eq_zero_of_exists_sq_ne`, `PaperLib.NonAssocAlgebra.IsSelfDistributive.mul_mul_mul_eq_zero_of_card_gt_two`, `PaperLib.NonAssocAlgebra.IsSelfDistributive.eq_zero_of_isIdempotentElem`, `PaperLib.NonAssocAlgebra.IsSelfDistributive.not_surjective_mulRight_of_nontrivial`, `PaperLib.NonAssocAlgebra.isSelfDistributive_zmod_two`: right-nilpotency of index `3` over fields other than $\mathbb{F}_2$, vanishing of idempotents, rack obstruction, and $\mathbb{F}_2$ sharpness witness.
- `PaperLib.Coalgebra.DualAlg.mul_assoc_of_isCoassociative`, `PaperLib.Coalgebra.DualAlg.isCoassociative_iff_mul_assoc`, `PaperLib.Coalgebra.DualAlg.hasUnit_iff_hasCounit`, `PaperLib.Coalgebra.dualDistrib_dualComul_apply`, `PaperLib.Coalgebra.isCoassociativeComul_dualComul_iff`, `PaperLib.Coalgebra.hasCounit_dualComul_iff`: finite-dimensional algebra--coalgebra duality.
- `PaperLib.Bialgebra.isNonCounitalBialgebra_iff_basis`, `PaperLib.Bialgebra.isSelfDistributiveBialgebra_iff_basis`, `PaperLib.Bialgebra.isSelfDistributiveBialgebra_congr`, `PaperLib.Bialgebra.isSelfDistributiveBialgebra_zero_iff`: basis criteria and isomorphism invariance for self-distributive bialgebras.

**Literature-linked results**

- *theorem, exact match* — Right self-distributive non-associative algebras, nilpotency of triple products over rings with |R| > 2, non-counital coassociative coalgebras, finite-dimensional duality, and self-distributive bialgebras. (53 declarations; Dehornoy 2000; Montgomery 1993; Andruskiewitsch & Graña 2003)

**Sources**: [Dehornoy 2000](https://doi.org/10.1007/978-3-0348-8442-6), *Braids and Self-Distributivity*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Andruskiewitsch & Graña 2003](https://doi.org/10.1016/s0001-8708(02)00071-3), *From racks to pointed Hopf algebras*


### Right-Action Quandles and Self-Distributive Bialgebra Structure on Quandle Rings

`PaperLib.Algebra.Bialgebra.SelfDistributive.QuandleRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/SelfDistributive/QuandleRing.lean) · 30 public theorems · 6 definitions · 421 lines

This module connects right-action shelves, racks, and quandles to `Mathlib`'s left-action `Shelf`, `Rack`, and `Quandle` typeclasses via `PaperLib.Shelf.RightMagma` and `PaperLib.Shelf.OfRight`, and proves that every shelf or quandle algebra `PaperLib.QuandleRing k S` equipped with `Mathlib`'s canonical group-like coalgebra structure (`Coalgebra.comul`, with counit `PaperLib.QuandleRing.augmentationLinearMap`) is a counital, cocommutative self-distributive bialgebra. It also proves that over any field `k` distinct from $\mathbb{F}_2$, the quandle ring of any nonempty quandle fails to be a self-distributive algebra.

**Main definitions**

- `PaperLib.NonAssocAlgebra.IsRightRack`, `PaperLib.NonAssocAlgebra.IsRightQuandle`, `PaperLib.Shelf.OfRight`, `PaperLib.Shelf.OfRight.equiv`, `PaperLib.Shelf.ofRightRightMagmaEquiv`, `PaperLib.Shelf.rightMagmaOfRightEquiv`: right-action rack and quandle predicates alongside the equivalence transferring between left-action (`Shelf`, `Rack`, `Quandle`) and right-action conventions.

**Main results**

- `PaperLib.QuandleRing.comul_single`, `PaperLib.QuandleRing.comul_of`, `PaperLib.QuandleRing.counit_eq_augmentationLinearMap`: group-like comultiplication `Δ(e_x) = e_x ⊗ e_x` and augmentation counit formulas reusing `Mathlib`'s `MonoidAlgebra.instCoalgebra`.
- `PaperLib.QuandleRing.isCoassociativeComul_comul`, `PaperLib.QuandleRing.isCocommComul_comul`, `PaperLib.QuandleRing.isCounit_comul_augmentationLinearMap`, `PaperLib.QuandleRing.hasCounit_comul`, `PaperLib.QuandleRing.isNonCounitalBialgebra_comul`, `PaperLib.QuandleRing.isSelfDistributiveBialgebra_comul`: counital, cocommutative self-distributive bialgebra theorem for arbitrary shelf, rack, and quandle algebras `PaperLib.QuandleRing k S`.
- `PaperLib.QuandleRing.not_isSelfDistributive_of_exists_sq_ne`, `PaperLib.NonAssocAlgebra.not_isRightRack_of_nil`: failure of algebra self-distributivity for nonempty quandle rings over fields `k ≠ 𝔽₂` and rack obstruction under right-nilpotency.

**Literature-linked results**

- *theorem, exact match* — Bridge between right-action and left-action shelves/racks/quandles and the canonical group-like cocommutative self-distributive bialgebra structure on quandle rings k[S]. (30 declarations; Bardakov, Passi & Singh 2018; Andruskiewitsch & Graña 2003; Joyce 1982; Carter, Jelsovsky, Kamada et al. 2003)

**Sources**: [Dehornoy 2000](https://doi.org/10.1007/978-3-0348-8442-6), *Braids and Self-Distributivity*; [Cohn 1981](https://doi.org/10.1007/978-94-009-8399-1), *Universal Algebra*; [Bardakov, Passi & Singh 2018](https://doi.org/10.1142/s0219498819501573), *Quandle rings*; [Andruskiewitsch & Graña 2003](https://doi.org/10.1016/s0001-8708(02)00071-3), *From racks to pointed Hopf algebras*; [Joyce 1982](https://doi.org/10.1016/0022-4049(82)90077-9), *A classifying invariant of knots, the knot quandle*; [Carter, Jelsovsky, Kamada et al. 2003](https://doi.org/10.1090/s0002-9947-03-03046-0), *Quandle cohomology and state-sum invariants of knotted curves and surfaces*


### Noncommutative Gaussian $q$-Binomial Calculus and Skew Bialgebra Pairings

`PaperLib.Algebra.Bialgebra.SkewPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/SkewPairing.lean) · 47 public theorems · 8 definitions · 762 lines

This module bridges Gaussian $q$-binomials (`qBinom`) with `QAnalogue.qFactorial` and develops the noncommutative $q$-binomial expansion over arbitrary algebras, tensor-product coalgebra equivalences, automatic antipode preservation for bialgebra equivalences, skew (Drinfeld) bialgebra pairings, the triple Drinfeld contraction and double commutation operators with their morphism equivariance, and linear independence of families paired orthogonally with right-regular diagonal entries.

**Main declarations**

- `qBinom_eq_qAnalogueQBinom`, `qBinom_one_right_eq_qInt`, `commute_qFactorial`, `QAnalogue.qFactorial`, `QAnalogue.qFactorial_zero`, `QAnalogue.qFactorial_one_right`, `QAnalogue.qFactorial_one_left`, `QAnalogue.map_qFactorial`, `QAnalogue.qFactorial_succ_eq_qBinom_mul`, `QAnalogue.qFactorial_eq_prod_Icc_qBinom`, `qBinom_mul_qFactorial_mul_qFactorial`, `Nat.qFactorial_pos`: bridges between `qBinom` and `QAnalogue`, noncommutative semiring $q$-factorial recurrence and factorial product identity, and positivity on $\mathbb{N}$.
- `y_mul_pow_of_qCommute`, `pow_mul_pow_of_qCommute`, `add_pow_of_qCommute`: $q$-commutation power identities and the noncommutative Gaussian $q$-binomial theorem over any $k$-algebra.
- `Coalgebra.TensorProduct.congr`, `BialgEquiv.map_antipode`, `Coalgebra.comulOp`, `Coalgebra.comulTwo`, `CoalgHom.map_comulTwo`: tensor-product coalgebra equivalences, antipode intertwining for bialgebra equivalences, opposite comultiplication, and second iterated coproducts.
- `Bialgebra.tensorPairing`, `Bialgebra.IsSkewPairing`, `Bialgebra.isSkewPairing_iff`, `Bialgebra.IsSkewPairing.pair_pow_left_of_isGroupLikeElem`, `Bialgebra.IsSkewPairing.pair_pow_right_of_isGroupLikeElem`, `Bialgebra.IsSkewPairing.pairUnits`, `Bialgebra.IsSkewPairing.comp_bialgHom`, `Bialgebra.isSkewPairing_comp_iff`: skew (Drinfeld) bialgebra pairings, group-like power and unit pairings, and pullback invariance along bialgebra morphisms and equivalences.
- `Bialgebra.tripleDrinfeldMap`, `Bialgebra.drinfeldCommTerm`, `Bialgebra.map_drinfeldCommTerm_of_pair_eq`, `Bialgebra.map_drinfeldCommTerm_of_bialgHom`: triple Drinfeld contraction, Drinfeld double commutation term, and coalgebra/Hopf equivariance.
- `Bialgebra.linearIndependent_left_of_pair_eq_zero`, `Bialgebra.linearIndependent_right_of_pair_eq_zero`: linear independence from pairwise orthogonal pairings with right-regular diagonal values.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Majid 1995](https://doi.org/10.1017/cbo9780511613104), *Foundations of Quantum Group Theory*; [Klimyk & Schmüdgen 1997](https://doi.org/10.1007/978-3-642-60896-4), *Quantum Groups and Their Representations*; [Lusztig 2010](https://doi.org/10.1007/978-0-8176-4717-9), *Introduction to Quantum Groups*; [Drabant & Van Daele 2001](https://doi.org/10.1023/a:1011470032416), *Pairing and Quantum Double of Multiplier Hopf Algebras*; [Andruskiewitsch & Schneider 1998](https://doi.org/10.1006/jabr.1998.7643), *Lifting of Quantum Linear Spaces and Pointed Hopf Algebras of Order p³*


### Tensor Intersections of Subspaces and Subbialgebras over Commutative Semirings

`PaperLib.Algebra.Bialgebra.Subbialgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/Subbialgebra/Basic.lean) · 45 public theorems · 9 definitions · 630 lines

This module proves the two-index and diagonal intersection formulas for tensor products of subspaces over a field, completes the complete-lattice structure on `TauCeti.Subcoalgebra` over a field, and introduces unbundled (`Subalgebra.IsSubbialgebra`) and bundled (`TauCeti.Subbialgebra`) subbialgebras over a commutative semiring, together with Porst's subalgebra-generation theorem, join-semilattice and `SupSet` structures, and functoriality along bialgebra morphisms and equivalences.

**Main declarations**

- `Submodule.iInf_iInf_map₂_mk_of_antitone`, `Submodule.mem_range_mapIncl_iff_forall_dual`, `Submodule.range_mapIncl_iInf_iInf`, `Submodule.map₂_mk_iInf`, `Submodule.iInf_range_mapIncl`, `Submodule.map₂_mk_iInf_same`, `Submodule.map₂_mk_iInf_nat`, `TauCeti.Subcoalgebra.instCompleteLattice`: antitone double-infimum collapse over a commutative semiring, dual-functional characterization and arbitrary two-index and diagonal intersection identities for subspace tensor products over a field, and the complete lattice of subcoalgebras.
- `Subalgebra.IsSubbialgebra`, `Subalgebra.IsSubbialgebra.adjoin_of_subset`, `Subalgebra.IsSubbialgebra.adjoin_subcoalgebra`, `TauCeti.Subbialgebra`, `TauCeti.Subbialgebra.toSubcoalgebra`, `TauCeti.Subbialgebra.adjoin`, `TauCeti.Subbialgebra.map`, `TauCeti.Subbialgebra.mapEquiv`, `BialgHom.rangeBialg`: unbundled and bundled subbialgebras over a commutative semiring, Porst's generation theorem, join semilattice and `SupSet` structures, and functoriality along bialgebra morphisms and equivalences.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Milnor & Moore 1965](https://doi.org/10.2307/1970615), *On the Structure of Hopf Algebras*


### Subbialgebras over a Field: Complete Lattice, Induced Bialgebra Structure, and Corestriction

`PaperLib.Algebra.Bialgebra.Subbialgebra.Field` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/Subbialgebra/Field.lean) · 24 public theorems · 5 definitions · 399 lines

This module develops subbialgebras over a field `K`, proving intersection closure and the complete lattice structure on `TauCeti.Subbialgebra K B`, constructing the unique induced `Coalgebra K S` and `Bialgebra K S` structures on every bundled subbialgebra `S`, defining the canonical inclusion and codomain/range restriction bialgebra homomorphisms, and supplying positive and negative `ℚ[C_3]` subbialgebra witnesses.

**Main declarations**

- `Subalgebra.IsSubbialgebra.inf`, `Subalgebra.IsSubbialgebra.iInf`, `TauCeti.Subbialgebra.instCompleteLattice`: intersection closure and complete lattice structure on bundled subbialgebras over a field.
- `TauCeti.Subbialgebra.instCoalgebra`, `TauCeti.Subbialgebra.instBialgebra`, `TauCeti.Subbialgebra.eq_instCoalgebra`, `TauCeti.Subbialgebra.eq_instBialgebra`: unique induced coalgebra and bialgebra structures on `S : TauCeti.Subbialgebra K B`.
- `TauCeti.Subbialgebra.subtypeBialgHom`, `BialgHom.codRestrict`, `BialgHom.rangeRestrict`, `Subalgebra.zmod3InvFixedSubalgebra`, `Subalgebra.not_isSubbialgebra_zmod3InvFixedSubalgebra`: inclusion and codomain-restriction morphisms over a field and `ℚ[C_3]` witnesses.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Milnor & Moore 1965](https://doi.org/10.2307/1970615), *On the Structure of Hopf Algebras*


### Hopf Subbialgebras, Intrinsic Antipodes, and Lattice Closure over a Field

`PaperLib.Algebra.Bialgebra.Subbialgebra.Hopf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/Subbialgebra/Hopf.lean) · 29 public theorems · 10 definitions · 401 lines

This module develops Hopf subbialgebras over a field `K`: intrinsic antipode existence (`TauCeti.Subbialgebra.AdmitsAntipode`), ambient antipode invariance (`TauCeti.Subbialgebra.IsHopfSubbialgebra`) bridged directly to `Subalgebra.IsHopfSubalgebra`, agreement of induced and ambient antipodes, closure under joins, intersections, and images of bialgebra morphisms from Hopf algebras, and positive/negative Laurent algebra witnesses inside `AddMonoidAlgebra ℚ ℤ`.

**Main declarations**

- `TauCeti.Subbialgebra.AdmitsAntipode`, `TauCeti.Subbialgebra.IsHopfSubbialgebra`, `TauCeti.Subbialgebra.isHopfSubbialgebra_iff_isHopfSubalgebra`, `TauCeti.Subbialgebra.admitsAntipode_iff_isHopfSubbialgebra`, `TauCeti.Subbialgebra.IsHopfSubbialgebra.hopfAlgebra`, `TauCeti.Subbialgebra.coe_antipode`: intrinsic and ambient Hopf subbialgebra predicates and induced Hopf algebra structures.
- `TauCeti.Subbialgebra.IsHopfSubbialgebra.sSup`, `TauCeti.Subbialgebra.IsHopfSubbialgebra.sInf`, `BialgHom.isHopfSubbialgebra_rangeBialg`, `BialgHom.isHopfSubbialgebra_iSup_rangeBialg`: complete-lattice and morphism-image closure of Hopf subbialgebras.
- `TauCeti.Subbialgebra.evenLaurentSubbialgebra_lt_top`, `TauCeti.Subbialgebra.isHopfSubbialgebra_evenLaurentSubbialgebra`, `TauCeti.Subbialgebra.not_isHopfSubbialgebra_natLaurentSubbialgebra`: positive and negative Laurent algebra witnesses inside `AddMonoidAlgebra ℚ ℤ`.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Milnor & Moore 1965](https://doi.org/10.2307/1970615), *On the Structure of Hopf Algebras*; [Takeuchi 1971](https://doi.org/10.2969/jmsj/02340561), *Free Hopf algebras generated by coalgebras*


### The Quantum Plane, Sign-Twisted Bialgebras, and Sweedler's Four-Dimensional Hopf Algebra

`PaperLib.Algebra.Bialgebra.SweedlerFour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/SweedlerFour.lean) · 143 public theorems · 21 definitions · 1,094 lines

This module extends `TauCeti.QuantumPlane` with its free-algebra quotient presentation and non-commutativity criterion, equips the sign-twisted specialization `TauCeti.QuantumPlane (-1 : R)` over a commutative ring `R` with its canonical non-commutative, non-cocommutative `R`-bialgebra structure, and constructs Sweedler's four-dimensional `R`-Hopf algebra `HopfAlgebra.SweedlerFour R` with its free rank-`4` basis, order-`4` antipode, universal algebra lift, and `RingQuot` presentation:

1. **Presentation and non-commutativity of `TauCeti.QuantumPlane`**: over any commutative semiring `R`, uniqueness `TauCeti.QuantumPlane.lift_unique`, non-commutativity `TauCeti.QuantumPlane.x_mul_y_ne_y_mul_x` when `q ≠ 1`, and `R`-algebra equivalence `TauCeti.QuantumPlane.presentedAlgEquiv` with `RingQuot (TauCeti.QuantumPlane.Rel R q)`.
2. **Sign-twisted quantum plane bialgebra (`TauCeti.QuantumPlane (-1 : R)`)**: `R`-bialgebra structure with `Δ(x) = x ⊗ x`, `ε(x) = 1`, `Δ(y) = x ⊗ y + y ⊗ 1`, `ε(y) = 0`, uniqueness of `comulAlgHom` and `counitAlgHom`, and non-cocommutativity `comm_comul_y_ne_comul_y`.
3. **Sweedler's four-dimensional Hopf algebra (`HopfAlgebra.SweedlerFour R`)**: coordinate carrier `c₁ · 1 + c_g · g + c_x · x + c_{gx} · gx`, ordered `Fin 4` basis `basis`, `Bialgebra` and `HopfAlgebra` instances with antipode `S(1) = 1`, `S(g) = g`, `S(x) = -gx`, `S(gx) = x` (`S(S(x)) = -x`), rank-`4` formulas, `liftAlgHom`, and `presentedAlgEquiv`.

**Main declarations**

- `TauCeti.QuantumPlane.x_mul_y_ne_y_mul_x`, `TauCeti.QuantumPlane.lift_unique`, `TauCeti.QuantumPlane.Rel`, `TauCeti.QuantumPlane.presentedAlgEquiv`: non-commutativity, uniqueness of universal lifts, and `RingQuot` presentation of `TauCeti.QuantumPlane q`.
- `TauCeti.QuantumPlane.comulAlgHom`, `TauCeti.QuantumPlane.counitAlgHom`, `TauCeti.QuantumPlane.instBialgebraNegOne`, `TauCeti.QuantumPlane.isGroupLikeElem_x_neg_one`, `TauCeti.QuantumPlane.isSkewPrimitiveElem_y_neg_one`, `TauCeti.QuantumPlane.comm_comul_y_ne_comul_y`: `R`-bialgebra structure and non-cocommutativity on `TauCeti.QuantumPlane (-1 : R)`.
- `HopfAlgebra.SweedlerFour`, `HopfAlgebra.SweedlerFour.g`, `HopfAlgebra.SweedlerFour.x`, `HopfAlgebra.SweedlerFour.gx`, `HopfAlgebra.SweedlerFour.basis`, `HopfAlgebra.SweedlerFour.instBialgebra`, `HopfAlgebra.SweedlerFour.instHopfAlgebra`, `HopfAlgebra.SweedlerFour.antipode_sq_x`, `HopfAlgebra.SweedlerFour.antipode_comp_antipode_ne_id`, `HopfAlgebra.SweedlerFour.comm_comul_x_ne_comul_x`: Sweedler's four-dimensional Hopf algebra.
- `HopfAlgebra.SweedlerFour.rank_eq_four`, `HopfAlgebra.SweedlerFour.finrank_eq_four`, `HopfAlgebra.SweedlerFour.liftAlgHom`, `HopfAlgebra.SweedlerFour.algHom_ext`, `HopfAlgebra.SweedlerFour.liftAlgHom_unique`, `HopfAlgebra.SweedlerFour.Rel`, `HopfAlgebra.SweedlerFour.presentedAlgEquiv`: rank-`4` theorems, universal algebra lift, and generators-and-relations presentation of `HopfAlgebra.SweedlerFour R`.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Van Oystaeyen & Zhang 2000](https://doi.org/10.1090/s0002-9939-00-05628-8), *The Brauer group of Sweedler’s Hopf algebra 𝐻₄*


### Coalgebra Unitization, Product-Counit Bialgebras, and Band Monoid Bialgebras

`PaperLib.Algebra.Bialgebra.Unitization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Bialgebra/Unitization.lean) · 70 public theorems · 15 definitions · 1,078 lines

This module constructs three canonical families of bialgebras whose identity linear map is convolution-idempotent (`id * id = id` in `WithConv`) and therefore admits neither a left nor a right convolution inverse whenever the underlying data are nontrivial:

1. **Coalgebra unitization (`Coalgebra.Unitization`)**: adjoining a group-like algebra identity `(1, 0)` to `C` on `R ⊕ C` with `(r, c) * (s, d) = (r * s, (r + ε(c)) • d + s • c)`.
2. **Product-counit bialgebra (`Bialgebra.ProdCounit`)**: equipping `A × R` with `ε(a, r) = r` and `Δ(a, r) = (1, 1) ⊗ₜ (a, 0) + (a, r) ⊗ₜ (0, 1)`, yielding left Artinian non-Hopf bialgebras whenever `R` and `A` are left Artinian rings.
3. **Band monoid bialgebras**: `MonoidAlgebra R M` for any idempotent monoid (`∀ m : M, m * m = m`), together with `MonoidAlgebra R (ZMod 2) ≃ₐ[R] R × R` for multiplicative `(ZMod 2, *)`.

**Main declarations**

- `IsIdempotentElem.eq_one_of_left_inv`, `IsIdempotentElem.eq_one_of_right_inv`: in any monoid, an idempotent element admitting a left or right inverse equals `1`.
- `Coalgebra.Unitization`, `Coalgebra.Unitization.equivProd`, `Coalgebra.Unitization.toProdLinearEquiv`, `Coalgebra.Unitization.instBialgebra`, `Coalgebra.Unitization.inrCoalgHom`, `Coalgebra.Unitization.convMul_id_self`, `Coalgebra.Unitization.not_exists_left_conv_inv_id`, `Coalgebra.Unitization.not_exists_right_conv_inv_id`, `Coalgebra.Unitization.not_exists_left_conv_inv_id_of_nontrivial`, `Coalgebra.Unitization.not_exists_right_conv_inv_id_of_nontrivial`: Radford's coalgebra unitization bialgebra and non-existence of one-sided convolution inverses of `LinearMap.id`.
- `Bialgebra.ProdCounit`, `Bialgebra.ProdCounit.toProdAlgEquiv`, `Bialgebra.ProdCounit.instBialgebra`, `Bialgebra.ProdCounit.isGroupLikeElem_zero_one`, `Bialgebra.ProdCounit.convMul_id_self`, `Bialgebra.ProdCounit.not_exists_left_conv_inv_id`, `Bialgebra.ProdCounit.not_exists_right_conv_inv_id`, `Bialgebra.ProdCounit.instIsArtinianRing`: dual product-counit bialgebra on `A × R` and transfer of left Artinianity.
- `MonoidAlgebra.convMul_id_self_of_mul_self`, `MonoidAlgebra.not_exists_left_conv_inv_id_of_mul_self`, `MonoidAlgebra.not_exists_right_conv_inv_id_of_mul_self`, `MonoidAlgebra.zmod2AlgEquivProd`, `MonoidAlgebra.not_exists_left_conv_inv_id_zmod2`, `MonoidAlgebra.not_exists_right_conv_inv_id_zmod2`: band monoid bialgebras and the `ZMod 2` witness.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Joni & Rota 1979](https://doi.org/10.1002/sapm197961293), *Coalgebras and Bialgebras in Combinatorics*; [Takeuchi 1971](https://doi.org/10.2969/jmsj/02340561), *Free Hopf algebras generated by coalgebras*


