# Dialgebra

Area `PaperLib.Algebra.Dialgebra` of DeepMind's PaperLib: 16 modules, 1,170 public theorems, 348 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 109 | Dialgebras, Morphisms, Derivations, Ideals, Annihilators, and Nilpotency |
| `Centroids` | 70 | Centroids, Centralizers, and Central Derivations of Hom-Dialgebras |
| `Classification` | 23 | Skjelbred--Sund Classification of Finite-Dimensional Nilpotent LSDAs |
| `Cohomology` | 107 | Second Dialgebra Cohomology and Annihilator Extensions |
| `CrossedModule` | 61 | Dialgebra Actions, Semidirect Products, and Crossed Modules |
| `Derivation` | 66 | Tensor Product Dialgebras, Derivation Lifts, and Coordinate Decompositions |
| `Derivations` | 89 | Twisted Derivations, Triple Derivations, and Triple Systems of Hom-Dialgebras |
| `Diderivation` | 88 | Diassociative Derivations, Diderivations, Inner Operators, and Lie Actions |
| `Extension` | 24 | Annihilator Extension Realizations, Splitness, and Isomorphism Criteria |
| `GeneralizedDerivation` | 25 | Generalized $(\rho, \tau, \sigma)$-Derivations of Dialgebras |
| `HomDialgebra` | 134 | Associative Dialgebras, Hom-Dialgebras, Morphisms, and Structure Transport |
| `LeftSymmetric` | 29 | Left-Symmetric Dialgebras, Diassociative Algebras, and the Extended Loday Diagram |
| `Perm` | 56 | Left and Right Perm Algebras, Perm Derivations, and Perm-Commutative Tensor Products |
| `RelatedAlgebras` | 137 | Hom-Dendriform, Hom-Zinbiel, and Dipterous Algebras |
| `StructureVariety` | 109 | Affine Varieties of Hom-Dialgebra Structure Constants and Base-Change Orbits |
| `Tetramultiplier` | 43 | Tetramultipliers and Actor Characterization for Diassociative Algebras |

### Dialgebras, Morphisms, Derivations, Ideals, Annihilators, and Nilpotency

`PaperLib.Algebra.Dialgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Dialgebra/Basic.lean) · 109 public theorems · 32 definitions · 1,039 lines

Flags: 1 formalization caveat

Reusable Layer 3 theory of dialgebras over commutative rings `R`: `DialgebraRing`, `DialgebraModule`, `NullDialgebra`, `DialgebraHom`, `DialgebraEquiv`, `DialgebraAut`, `DialgebraDerivation`, subalgebras/ideals/quotients, `annihilator`, `power`, `IsNilpotent`, `nilpotencyIndex`, `IsSplit`, and separation witnesses over `ℚ`.

**Main declarations**

- `DialgebraRing`, `DialgebraModule`, `DialgebraModule.{dashvMap,vdashMap}`, `NullDialgebra`, `DialgebraHom`, `DialgebraEquiv`, `DialgebraAut`, `DialgebraDerivation`, `DialgebraDerivation.toLinearMapHom`, `LeftUnitVdash`
- `Submodule.{IsDialgebraSubalgebra,IsDialgebraIdeal,dialgebraMkQ}`, `Submodule.Quotient.{instDialgebraRing,instDialgebraModule}`
- `DialgebraModule.{annihilator,submoduleMulDashv,submoduleMulVdash,power,IsNilpotent, nilpotencyIndex,IsSplit}`

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*; [Loday & Pirashvili 1993](https://doi.org/10.1007/bf01445099), *Universal enveloping algebras of Leibniz algebras and (co)homology*


### Centroids, Centralizers, and Central Derivations of Hom-Dialgebras

`PaperLib.Algebra.Dialgebra.Centroids` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Dialgebra/Centroids.lean) · 70 public theorems · 10 definitions · 967 lines

This module develops linear $\alpha$-centroids, quadratic (idempotent-type) $\alpha$-centroids, twisted centralizers, twisted centers, and central derivations of Hom-associative dialgebras over commutative semirings and commutative rings, together with the associative-dialgebra ($\alpha = \mathrm{id}$) centroid--derivation identities, the general degree-shift theorem for composing an $\alpha$-centroid with an $\alpha^k$-derivation, isomorphism transport, finite-basis and `Fin`-coordinate matrix characterizations, and concrete witnesses on `Prod.projDialgebra`.

**Main declarations**

- `HomDialgebra.IsAlphaCentroid`, `HomDialgebra.alphaCentroidSubmodule`, `HomDialgebra.isAlphaCentroid_of_homMap_eq_id_iff`, `HomDialgebra.isAlphaCentroid_id_of_homMap_eq_id`, `HomDialgebra.IsMultiplicative.isAlphaCentroid_homMap`: linear $\alpha$-centroids and their submodule structure.
- `HomDialgebra.IsQuadraticAlphaCentroid`, `HomDialgebra.isQuadraticAlphaCentroid_zero`, `HomDialgebra.isQuadraticAlphaCentroid_homMap`, `HomDialgebra.IsAlphaCentroid.isQuadraticAlphaCentroid_of_idempotent_of_homMap_eq_id`: quadratic (idempotent-type) $\alpha$-centroids.
- `HomDialgebra.IsAlphaCentroid.comp_alphaPowDerivation`: general Hom-dialgebra degree-shift theorem showing that $\varphi \circ d$ is an $\alpha^{k+1}$-derivation whenever $\varphi$ is an $\alpha$-centroid and $d$ is an $\alpha^k$-derivation.
- `HomDialgebra.homCentralizer`, `HomDialgebra.homCenter`, `HomDialgebra.coe_homCenter_eq_homCentralizer_univ`: twisted centralizer of a subset and twisted center submodule.
- `HomDialgebra.IsCentralDerivation`, `HomDialgebra.centralDerivationSubmodule`: central derivations and their submodule structure.
- `HomDialgebra.IsAlphaCentroid.comp_derivation_of_homMap_eq_id`, `HomDialgebra.IsAlphaCentroid.commutator_derivation_of_homMap_eq_id`, `HomDialgebra.IsAlphaCentroid.commutator_mem_centralDerivation_of_homMap_eq_id`, `HomDialgebra.isCentralDerivation_iff_centroid_and_derivation_of_homMap_eq_id`, `HomDialgebra.isAlphaCentroid_comp_iff_isCentralDerivation_of_homMap_eq_id`, `HomDialgebra.isAlphaPowDerivation_comp_iff_commutator_central_of_homMap_eq_id`: classical centroid--derivation identities when $\alpha = \mathrm{id}$.
- `HomDialgebraEquiv.alphaCentroidEquiv`, `HomDialgebraEquiv.isQuadraticAlphaCentroid_conj_iff`, `HomDialgebraEquiv.homCenterEquiv`, `HomDialgebraEquiv.centralDerivationEquiv`: isomorphism transport for centroids, quadratic centroids, centers, and central derivations.
- `HomDialgebra.isAlphaCentroid_iff_basis_matrix`, `HomDialgebra.isQuadraticAlphaCentroid_iff_basis_matrix`, `HomDialgebra.isAlphaCentroid_iff_matrix`, `HomDialgebra.isQuadraticAlphaCentroid_iff_matrix`: finite-basis and `Fin`-coordinate matrix characterizations.
- `HomDialgebra.homCenter_projDialgebra`, `HomDialgebra.not_isAlphaCentroid_projShearDerivation`: concrete witnesses on `Prod.projDialgebra`.

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*; [Leger & Luks 2000](https://doi.org/10.1006/jabr.1999.8250), *Generalized Derivations of Lie Algebras*


### Skjelbred--Sund Classification of Finite-Dimensional Nilpotent LSDAs

`PaperLib.Algebra.Dialgebra.Classification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Dialgebra/Classification.lean) · 23 public theorems · 16 definitions · 965 lines

Reusable Layer 3 theory for `\label{cor:dialgebra-skjelbred-sund}`:

1. Split nilpotent LSDAs factor as `B × NullDialgebra K` with cancellation (`equiv_of_prod_null_equiv`).
2. Every 1-dimensional nilpotent LSDA is isomorphic to `NullDialgebra K` and admits no proper splitting (`not_isProperSplit_of_finrank_eq_one`, `not_exists_nontrivial_prod_null_of_finrank_eq_one`); every non-split nilpotent LSDA of dimension `n ≥ 2` satisfies `1 ≤ dim Ann(S) < n`.
3. Isomorphism classes of non-split `n`-dimensional nilpotent LSDAs with `s`-dimensional annihilator are parameterized bijectively by `⨆ [A], admissibleSubspaces K A s / Aut(A)` (`skjelbredSundEquiv`), with fixed-quotient counterpart `extOfAdmissibleEquiv`.

**Main declarations**

- `DialgebraModule.isSplit_of_equiv_prod_null`, `DialgebraModule.isSplit_iff_exists_prod_null`, `DialgebraModule.isSplit_nilpotent_lsda_iff`, `DialgebraModule.equiv_of_prod_null_equiv`
- `DialgebraModule.equiv_nullDialgebra_of_finrank_eq_one`, `DialgebraModule.IsProperSplit`, `DialgebraModule.not_isProperSplit_of_finrank_eq_one`, `DialgebraModule.not_exists_nontrivial_prod_null_of_finrank_eq_one`, `DialgebraModule.isProperSplit_iff_isSplit_of_two_le_finrank`, `DialgebraModule.one_le_finrank_annihilator_lt_of_not_isSplit`
- `LeftSymmetricDialgebra`, `DialgebraModule.admissibleSubspaces`, `DialgebraModule.autOrbitSetoid`, `DialgebraModule.cocycleOfAdmissible`, `DialgebraModule.extOfAdmissibleEquiv`, `DialgebraModule.FiniteNilpotentLSDA`, `DialgebraModule.NonSplitNilpotentLSDA`, `DialgebraModule.skjelbredSundEquiv`

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*; [Kolesnikov 2008](https://doi.org/10.1007/s11202-008-0026-8), *Varieties of dialgebras and conformal algebras*


### Second Dialgebra Cohomology and Annihilator Extensions

`PaperLib.Algebra.Dialgebra.Cohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Dialgebra/Cohomology.lean) · 107 public theorems · 31 definitions · 958 lines

Reusable second cohomology of dialgebras and left-symmetric dialgebras (`BilinearPair`, `cocycleSubmodule`, `Cocycle2`, `coboundaryMap`, `coboundarySubmodule`, `H2`), cocycle and subspace annihilators (`cocycleAnnihilator`, `classAnnihilator`, `subspaceAnnihilator`), annihilator extensions (`AnnihilatorExt`, LSDA characterization, annihilator formula, and coboundary shear equivalences), and functorial actions on cochains and cohomology (`actBilinearPair`, `actH2`, `postcompBilinearPair`, `mapH2`, `equivH2OfLinearEquiv`, `actPairBilinearPair`, `actPairH2`).

**Main declarations**

- `DialgebraModule.BilinearPair`, `DialgebraModule.cocycleSubmodule`, `DialgebraModule.Cocycle2`, `DialgebraModule.coboundaryMap`, `DialgebraModule.coboundaryMap_mem_cocycleSubmodule`, `DialgebraModule.coboundarySubmodule`, `DialgebraModule.H2`, `DialgebraModule.H2.mk`
- `DialgebraModule.cocycleAnnihilator`, `DialgebraModule.cocycleAnnihilator_add_coboundary`, `DialgebraModule.classAnnihilator`, `DialgebraModule.subspaceAnnihilator`
- `AnnihilatorExt`, `AnnihilatorExt.fstHom`, `AnnihilatorExt.inrHom`, `AnnihilatorExt.leftSymmetric_annihilatorExt_iff`, `AnnihilatorExt.annihilatorExtLSDA`, `AnnihilatorExt.shearEquiv`, `AnnihilatorExt.annihilator_annihilatorExt`
- `DialgebraModule.actBilinearPair`, `DialgebraModule.actH2`, `DialgebraModule.postcompBilinearPair`, `DialgebraModule.mapH2`, `DialgebraModule.equivH2OfLinearEquiv`, `DialgebraModule.actPairBilinearPair`, `DialgebraModule.actPairH2`

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*; [Frabetti 1997](https://doi.org/10.1016/s0764-4442(97)84587-9), *Dialgebra homology of associative algebras*; [Frabetti 2001](https://doi.org/10.1007/3-540-45328-8_3), *Dialgebra (co)homology with coefficients*


### Dialgebra Actions, Semidirect Products, and Crossed Modules

`PaperLib.Algebra.Dialgebra.CrossedModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Dialgebra/CrossedModule.lean) · 61 public theorems · 21 definitions · 992 lines

Reusable theory of dialgebra actions, semidirect products, crossed modules, and crossed module morphisms and equivalences over commutative rings `R`, under standard Lean axioms.

**Main declarations**

- `DialgebraAction`, `DialgebraAction.{ext,trivial,self,comap}`
- `Submodule.{instDiassociativeRing,IsDialgebraIdeal.dialgebraAction}`
- `DialgebraSemidirectProduct`, `DialgebraSemidirectProduct.{of,toProd,ext,inl,inr,snd, snd_comp_inl,snd_comp_inr}`
- `DialgebraCrossedModule`, `DialgebraCrossedModule.{ext,ker_le_annihilator, range_isDialgebraIdeal,id}`, `Submodule.IsDialgebraIdeal.crossedModule`, `NullDialgebra.crossedModule`
- `DialgebraCrossedModuleHom`, `DialgebraCrossedModuleHom.{ext,id,comp}`
- `DialgebraCrossedModuleEquiv`, `DialgebraCrossedModuleEquiv.{toDialgebraCrossedModuleHom,ext, refl,symm,trans}`

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Casas, Casado, Khmaladze & Ladra 2016](https://doi.org/10.1142/s0219498817501079), *More on crossed modules in Lie, Leibniz, associative and diassociative algebras*; [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*


### Tensor Product Dialgebras, Derivation Lifts, and Coordinate Decompositions

`PaperLib.Algebra.Dialgebra.Derivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Dialgebra/Derivation.lean) · 66 public theorems · 16 definitions · 1,306 lines

Reusable theory of the Kolesnikov--Pozhidaev (KP) tensor product dialgebra `Dialgebra.TensorDialgebra R P A` on `P ⊗[R] A` for a left perm algebra `P` and an associative algebra `A` over a commutative ring `R`, functorial dialgebra morphisms, tensor lifts of derivations and left derivations, left-unit identities, basis coordinate decompositions of derivations and diderivations, and uniform operator-level finiteness.

**Main declarations**

- `Dialgebra.TensorDialgebra`, `Dialgebra.TensorDialgebra.ofTensor`, `Dialgebra.TensorDialgebra.tmul`, `Dialgebra.TensorDialgebra.ofTensor_tmul`, `Dialgebra.TensorDialgebra.symm_ofTensor_tmul`, `Dialgebra.TensorDialgebra.zero_tmul`, `Dialgebra.TensorDialgebra.tmul_zero`, `Dialgebra.TensorDialgebra.add_tmul`, `Dialgebra.TensorDialgebra.tmul_add`, `Dialgebra.TensorDialgebra.neg_tmul`, `Dialgebra.TensorDialgebra.tmul_neg`, `Dialgebra.TensorDialgebra.smul_tmul`, `Dialgebra.TensorDialgebra.tmul_smul`, `Dialgebra.TensorDialgebra.induction_on`, `Dialgebra.TensorDialgebra.ext`, `Dialgebra.TensorDialgebra.ext_bilin`, `Dialgebra.TensorDialgebra.lift`, `Dialgebra.TensorDialgebra.lift_tmul`, `Dialgebra.TensorDialgebra.map`, `Dialgebra.TensorDialgebra.map_tmul`, `Dialgebra.TensorDialgebra.basis`, `Dialgebra.TensorDialgebra.basis_apply`, `Dialgebra.TensorDialgebra.basis_repr_tmul`: the tensor carrier `P ⊗[R] A` with pure-tensor API, universal lifting, functorial maps, and product bases.
- `Dialgebra.TensorDialgebra.instDialgebraRing`, `Dialgebra.TensorDialgebra.instDiassociativeRing`, `Dialgebra.TensorDialgebra.instDialgebraModule`, `Dialgebra.TensorDialgebra.tmul_vdash_tmul`, `Dialgebra.TensorDialgebra.tmul_dashv_tmul`, `Dialgebra.TensorDialgebra.map_vdash`, `Dialgebra.TensorDialgebra.map_dashv`: the KP dialgebra structure `(p ⊗ a) ⊢ (q ⊗ b) = (p * q) ⊗ (a * b)` and `(p ⊗ a) ⊣ (q ⊗ b) = (q * p) ⊗ (a * b)` and functoriality.
- `Dialgebra.TensorDialgebra.mapMulLeftDeriv`, `Dialgebra.TensorDialgebra.mapMulLeftDeriv_tmul`, `Dialgebra.TensorDialgebra.mapLeftMulRightDeriv`, `Dialgebra.TensorDialgebra.mapLeftMulRightDeriv_tmul`, `Dialgebra.TensorDialgebra.mapMulRightDideriv`, `Dialgebra.TensorDialgebra.mapMulRightDideriv_tmul`, `Dialgebra.TensorDialgebra.mapLeftDerivMulRight`, `Dialgebra.TensorDialgebra.mapLeftDerivMulRight_tmul`: tensor lifts `L_q ⊗ D` (dialgebra derivations), `d ⊗ R_u` (endomorphisms), `R_q ⊗ D` (diderivations), and `δ ⊗ R_u` (endomorphisms).
- `Dialgebra.TensorDialgebra.tmul_eq_tmul_vdash_tmul`, `Dialgebra.TensorDialgebra.derivation_apply_tmul`, `Dialgebra.TensorDialgebra.diderivation_apply_tmul`, `Dialgebra.TensorDialgebra.coordRight`, `Dialgebra.TensorDialgebra.coordRight_tmul`, `Dialgebra.TensorDialgebra.coordRight_support_finite`, `Dialgebra.TensorDialgebra.finsum_tmul_coordRight`, `Dialgebra.TensorDialgebra.coordRight_finsum_tmul`, `Dialgebra.TensorDialgebra.coordLeft`, `Dialgebra.TensorDialgebra.coordLeft_tmul`, `Dialgebra.TensorDialgebra.coordLeft_support_finite`, `Dialgebra.TensorDialgebra.finsum_tmul_coordLeft`, `Dialgebra.TensorDialgebra.coordLeft_finsum_tmul`: left-unit product factorization, Leibniz expansions, and basis coordinate extraction maps.
- `Dialgebra.TensorDialgebra.permDerivCoord`, `Dialgebra.TensorDialgebra.permDerivCoord_support_finite`, `Dialgebra.TensorDialgebra.finsum_tmul_permDerivCoord`, `Dialgebra.TensorDialgebra.permDerivCoord_mem`, `Dialgebra.TensorDialgebra.permLeftDerivCoord`, `Dialgebra.TensorDialgebra.permLeftDerivCoord_support_finite`, `Dialgebra.TensorDialgebra.finsum_tmul_permLeftDerivCoord`, `Dialgebra.TensorDialgebra.permLeftDerivCoord_mem`, `Dialgebra.TensorDialgebra.algDiderivCoord`, `Dialgebra.TensorDialgebra.algDiderivCoord_support_finite`, `Dialgebra.TensorDialgebra.finsum_tmul_algDiderivCoord`, `Dialgebra.TensorDialgebra.algDiderivCoord_mem`, `Dialgebra.TensorDialgebra.algDerivCoord`, `Dialgebra.TensorDialgebra.algDerivCoord_support_finite`, `Dialgebra.TensorDialgebra.finsum_tmul_algDerivCoord`, `Dialgebra.TensorDialgebra.algDerivCoord_mem_of_coord_mul_leftUnit`, `Dialgebra.TensorDialgebra.diderivation_tmul_eq_finsum`, `Dialgebra.TensorDialgebra.exists_finset_eq_zero_of_finite_basis`, `Dialgebra.TensorDialgebra.exists_finset_eq_zero_of_module_finite`, `Dialgebra.TensorDialgebra.hasFiniteSupport_coordRight_of_finite`, `Dialgebra.TensorDialgebra.hasFiniteSupport_coordRight_of_module_finite`, `Dialgebra.TensorDialgebra.hasFiniteSupport_permDerivCoord_of_finite`, `Dialgebra.TensorDialgebra.hasFiniteSupport_permDerivCoord_of_module_finite`, `Dialgebra.TensorDialgebra.hasFiniteSupport_permLeftDerivCoord_of_finite`, `Dialgebra.TensorDialgebra.hasFiniteSupport_permLeftDerivCoord_of_module_finite`, `Dialgebra.TensorDialgebra.exists_finset_algDiderivCoord_eq_zero`, `Dialgebra.TensorDialgebra.diderivation_eq_finsum_of_module_finite`: coordinate derivation and left-derivation theorems, diderivation basis decomposition, and uniform finite-support upgrades.

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*; [Loday & Pirashvili 1993](https://doi.org/10.1007/bf01445099), *Universal enveloping algebras of Leibniz algebras and (co)homology*


### Twisted Derivations, Triple Derivations, and Triple Systems of Hom-Dialgebras

`PaperLib.Algebra.Dialgebra.Derivations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Dialgebra/Derivations.lean) · 89 public theorems · 22 definitions · 1,027 lines

This module develops $\alpha^k$-derivations, twisted inner adjoint maps, Hom-associative triple systems, and associative, Jordan, and generalized triple $\alpha^k$-derivations of Hom-associative dialgebras over commutative semirings and commutative rings, establishing graded commutator closure, submodule chains, outer defect skew-symmetry, characterizations when $2 \in R^\times$, isomorphism invariance, and concrete `[Nontrivial R]` witnesses on `Prod.projDialgebra`.

**Main declarations**

- `HomDialgebra.commute_homMap_pow`, `HomDialgebra.commute_homMap_pow_apply`: endomorphisms commuting with $\alpha$ commute with all iterates $\alpha^m$.
- `HomDialgebra.IsAlphaPowDerivation`, `HomDialgebra.derivationSubmodule`, `HomDialgebra.IsAlphaPowDerivation.commutator`, `HomDialgebra.derivationLieSubalgebra`: $\alpha^k$-derivations, graded commutators, and Lie subalgebra $\mathrm{Der}_{\alpha^0}(H)$.
- `HomDialgebra.twistedAdjoint`, `HomDialgebra.IsMultiplicative.isAlphaPowDerivation_twistedAdjoint`: $k$-twisted adjoint map $\mathrm{ad}_f^{(k)}(g) = \alpha^k(g) \dashv f - f \vdash \alpha^k(g)$ and inner $\alpha^{k+1}$-derivations for $\alpha(f) = f$.
- `IsHomAssocTripleSystem`, `HomDialgebra.leftTripleMul`, `HomDialgebra.rightTripleMul`, `HomDialgebra.leftMul_fivefold_homAssoc`, `HomDialgebra.rightMul_fivefold_homAssoc`: Hom-associative triple systems and five-fold Hom-associative identities.
- `HomDialgebra.leftTripleDefect`, `HomDialgebra.rightTripleDefect`, `HomDialgebra.IsAssocTripleDerivation`, `HomDialgebra.assocTripleDerivationSubmodule`, `HomDialgebra.IsJordanTripleDerivation`, `HomDialgebra.jordanTripleDerivationSubmodule`, `HomDialgebra.IsGenAssocTripleDerivation`, `HomDialgebra.IsGenJordanTripleDerivation`: triple $\alpha^k$-derivation defects and associative, Jordan, and generalized triple $\alpha^k$-derivations, including $2 \in R^\times$ symmetry characterizations.
- `HomDialgebraEquiv.derivationLinearEquiv`, `HomDialgebraEquiv.assocTripleDerivationLinearEquiv`, `HomDialgebraEquiv.jordanTripleDerivationLinearEquiv`, `HomDialgebraEquiv.finrank_derivationSubmodule_eq`: isomorphism transport and `finrank` equality.
- `Prod.projShearDerivation`, `Prod.isAlphaPowDerivation_projShearDerivation`, `Prod.not_isAlphaPowDerivation_id_projDialgebra`: `[Nontrivial R]` witnesses on $R \times R$.

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*; [Leger & Luks 2000](https://doi.org/10.1006/jabr.1999.8250), *Generalized Derivations of Lie Algebras*


### Diassociative Derivations, Diderivations, Inner Operators, and Lie Actions

`PaperLib.Algebra.Dialgebra.Diderivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Dialgebra/Diderivation.lean) · 88 public theorems · 21 definitions · 1,088 lines

Reusable theory of derivations and diderivations of diassociative algebras (Loday's associative dialgebras) over arbitrary commutative rings: left and right multiplication operators into `Module.End R D`, the derivation Lie subalgebra `Dialgebra.derivationLieAlgebra`, the diderivation submodule `Dialgebra.diderivationSubmodule`, inner operators `Dialgebra.ad` and `Dialgebra.Ad`, the Lie module action of derivations on diderivations, the coincidence theorem on `AssocAsDialgebra A`, and concrete two-dimensional separation witnesses.

**Main declarations**

- `DialgebraRing.{sub_vdash,vdash_sub,nsmul_vdash,vdash_nsmul,sub_dashv,dashv_sub,nsmul_dashv, dashv_nsmul}`: subtraction and natural-number scalar lemmas for dialgebra products.
- `DialgebraModule.{vdashLeft,vdashRight,dashvLeft,dashvRight}` and bridge lemmas `{vdashLeft_eq_vdashMap,vdashRight_eq_flip_vdashMap,dashvLeft_eq_dashvMap, dashvRight_eq_flip_dashvMap}`: left and right multiplication endomorphisms into `Module.End R D` defined via `DialgebraModule.{vdashMap,dashvMap}`.
- `AssocAsDialgebra.{ofLinearEquiv,vdash_eq_dashv}`: `R`-linear equivalence with `A` and equality of `vdash` and `dashv` on `AssocAsDialgebra A`.
- `Dialgebra.derivationLieAlgebra`, `Dialgebra.ad`, `Dialgebra.lie_ad`: the Lie subalgebra of dialgebra derivations and inner derivations `ad R a b = dashv b a - vdash a b`.
- `DialgebraDerivation.equivDerivationLieAlgebra`, `DialgebraDerivation.toLinearMapHom_eq_coe_comp`: canonical `R`-linear isomorphism between bundled `DialgebraDerivation R D` and `Dialgebra.derivationLieAlgebra R D`.
- `Dialgebra.diderivationSubmodule`, `Dialgebra.Ad`, `Dialgebra.lie_Ad`: the `R`-submodule of diderivations and inner diderivations `Ad R a b = vdash b a - dashv a b`.
- `Dialgebra.lie_mem_diderivationSubmodule`, `Dialgebra.instBracketDiderivation`, `Dialgebra.instLieRingModuleDiderivation`, `Dialgebra.instLieModuleDiderivation`: the Lie module action `⁅d, δ⁆` of derivations on diderivations.
- `Dialgebra.derivationLieAlgebra_toSubmodule_eq_diderivationSubmodule`, `Dialgebra.derivationLieAlgebraAssocEquiv`, `Dialgebra.diderivationSubmoduleAssocEquiv`: coincidence of derivations and diderivations when `⊢ = ⊣` and explicit equivalences with `TauCeti.derivationLieAlgebra R A` for `AssocAsDialgebra A`.
- `DiassocWitness.{e₀,e₁,scaleSnd,scaleSnd_mem_derivationLieAlgebra,ad_eq_zero,Ad_eq_zero, diderivationSubmodule_eq_bot,derivationLieAlgebra_ne_diderivationSubmodule}`: derivation and diderivation separation witnesses on `DiassocWitness K` over arbitrary commutative rings (and nontrivial commutative rings `K`).
- `Dialgebra.AsymTwoDimDialgebra`, `Dialgebra.AsymTwoDimDialgebra.{vdash_ne_dashv,ad_ne_zero, Ad_ne_zero,lie_ad_Ad_ne_zero,derivationLieAlgebra_ne_diderivationSubmodule}`: an asymmetric two-dimensional diassociative algebra over any nontrivial commutative ring `R`, separating `vdash ≠ dashv` and `derivationLieAlgebra ≠ diderivationSubmodule` in both directions while witnessing nonzero `ad`, `Ad`, and Lie action.

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*; [Frabetti 2001](https://doi.org/10.1007/3-540-45328-8_3), *Dialgebra (co)homology with coefficients*


### Annihilator Extension Realizations, Splitness, and Isomorphism Criteria

`PaperLib.Algebra.Dialgebra.Extension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Dialgebra/Extension.lean) · 24 public theorems · 15 definitions · 1,252 lines

Reusable Layer 3 theory for annihilator extensions of nilpotent left-symmetric dialgebras (LSDAs) over a field `K`: every nilpotent LSDA is an annihilator extension of `S ⧸ annihilator K S`, and splitness and isomorphism of non-split annihilator extensions by `Fin s → K` reduce to linear independence and `DialgebraAut K A`-orbits of coordinate cohomology spans `coordSpan θ ≤ H2 K A K`.

**Main declarations**

- `Submodule.instDialgebraRing`, `Submodule.instDialgebraModule`, `Submodule.instLeftSymmetricDialgebraRing`, `DialgebraHom.quotKerEquivOfSurjective`, `DialgebraHom.quotEquivOfEqKer`
- `DialgebraModule.comapBilinearPair`, `AnnihilatorExt.castEquiv`, `AnnihilatorExt.postcompEquiv`, `AnnihilatorExt.equivOfEquiv`
- `AnnihilatorExt.exists_equiv_of_isNilpotent`, `AnnihilatorExt.exists_equiv_fin_of_isNilpotent`
- `DialgebraModule.coordCocycle`, `DialgebraModule.piBilinearPair`, `DialgebraModule.piCocycle`, `DialgebraModule.coordSpan`, `DialgebraModule.annihilator_inf_cocycleAnnihilator_eq_subspaceAnnihilator`
- `AnnihilatorExt.isSplit_iff_not_linearIndependent`, `AnnihilatorExt.equiv_iff_exists_aut_map_coordSpan`
- `AnnihilatorExt.isNilpotent_of_isNilpotent`, `AnnihilatorExt.finrank_annihilator_eq`, `AnnihilatorExt.finrank_eq`, `AnnihilatorExt.quotientAnnihilatorEquiv`, `AnnihilatorExt.quotient_annihilator_equiv`

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Cartan & Eilenberg 1956](https://zbmath.org/?q=an%3A0075.24305), *Homological Algebra*; [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*; [Frabetti 2001](https://doi.org/10.1007/3-540-45328-8_3), *Dialgebra (co)homology with coefficients*


### Generalized $(\rho, \tau, \sigma)$-Derivations of Dialgebras

`PaperLib.Algebra.Dialgebra.GeneralizedDerivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Dialgebra/GeneralizedDerivation.lean) · 25 public theorems · 4 definitions · 626 lines

General theory of $(\rho, \tau, \sigma)$-derivations of dialgebras over a commutative ring `R`, extending `DialgebraModule` and `DialgebraDerivation` from `PaperLib.Algebra.Dialgebra.Basic`.

**Main declarations**

- `DialgebraModule.IsRhoTauSigmaDerivation`, `DialgebraModule.isRhoTauSigmaDerivation_iff`
- `DialgebraModule.rhoTauSigmaDerivationSubmodule`, `DialgebraModule.mem_rhoTauSigmaDerivationSubmodule_iff`
- `DialgebraModule.isRhoTauSigmaDerivation_one_one_one_iff_exists_dialgebraDerivation`, `DialgebraModule.rhoTauSigmaDerivationSubmodule_one_one_one_eq_range`, `DialgebraModule.rhoTauSigmaDerivationSubmodule_zero_zero_zero_eq_top`
- `DialgebraModule.rhoTauSigmaDerivationSubmodule_smul_unit`, `DialgebraModule.rhoTauSigmaDerivationSubmodule_eq_one_div_of_ne_zero`, `DialgebraModule.rhoTauSigmaDerivationSubmodule_zero_eq_zero_one_div`, `DialgebraModule.rhoTauSigmaDerivationSubmodule_zero_zero_eq_zero_zero_one`
- `DialgebraModule.commutator_mem_rhoTauSigmaDerivationSubmodule`, `DialgebraDerivation.instBracket`, `DialgebraDerivation.instLieRing`, `DialgebraDerivation.instLieAlgebra`, `DialgebraModule.IsCharacteristicallyNilpotent`
- `DialgebraModule.rhoTauSigmaDerivationEquiv`, `DialgebraModule.finrank_rhoTauSigmaDerivationSubmodule_eq_of_equiv`
- `DialgebraModule.mem_rhoTauSigmaDerivationSubmodule_iff_basis`

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Leger & Luks 2000](https://doi.org/10.1006/jabr.1999.8250), *Generalized Derivations of Lie Algebras*; [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*


### Associative Dialgebras, Hom-Dialgebras, Morphisms, and Structure Transport

`PaperLib.Algebra.Dialgebra.HomDialgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Dialgebra/HomDialgebra.lean) · 134 public theorems · 37 definitions · 1,065 lines

This module develops Loday's associative dialgebras and Hom-associative dialgebras over commutative semirings and commutative rings, including opposite involutions, bar-units, Loday's right Leibniz commutator bracket, Yau twisting and untwisting bridges, bundled homomorphisms and linear equivalences, automorphism groups, structure transport, and concrete product realizations.

**Main declarations**

- `IsDialgebraPair`, `Dialgebra`, `Dialgebra.zero`, `Dialgebra.op`, `Dialgebra.ofAssoc`, `Dialgebra.IsBarUnit`: associative dialgebras, constructions, and bar-units.
- `Dialgebra.diCommutator`, `Dialgebra.diCommutator_right_leibniz`: dialgebra commutator $[x, y]_D = x \dashv y - y \vdash x$ and Loday's right Leibniz identity.
- `IsDialgebraHom`, `Dialgebra.Hom`: unbundled and bundled $R$-linear dialgebra homomorphisms.
- `IsHomDialgebra`, `HomDialgebra`, `HomDialgebra.IsMultiplicative`: Hom-associative dialgebras, multiplicativity of $\alpha$, and power preservation $\alpha^k$.
- `Dialgebra.toHomDialgebra`, `Dialgebra.yauTwist`, `HomDialgebra.IsUntwist`, `HomDialgebra.IsHomBarUnit`, `HomDialgebra.IsStrictBarUnit`: untwisted embedding, Yau's twist, untwisting relation, and Hom/strict bar-units.
- `IsHomDialgebraHom`, `HomDialgebraHom`, `HomDialgebraEquiv`, `HomDialgebra.Aut`: Hom-dialgebra morphisms, linear equivalences, and automorphism group structure.
- `HomDialgebra.transport`, `HomDialgebra.transportEquiv`, `HomDialgebraEquiv.conjTransport`, `HomDialgebra.autConjMulEquiv`: structure transport and automorphism conjugation isomorphism.
- `Prod.projDialgebra`, `not_isDialgebraPair_swap_mul`: positive and negative product witnesses.

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Makhlouf & Silvestrov 2008](https://doi.org/10.4303/jglta/s070206), *Hom-algebra structures*; [Makhlouf & Silvestrov 2010](https://doi.org/10.1515/forum.2010.040), *Notes on 1-parameter formal deformations of Hom-associative and Hom-Lie algebras*; [Makhlouf 2012](https://doi.org/10.1142/9789814365123_0008), *Hom-dendriform Algebras and Rota-Baxter Hom-algebras*; [Yau 2012](https://doi.org/10.4172/1736-4337.1000118), *Enveloping algebras of Hom-Lie algebras*


### Left-Symmetric Dialgebras, Diassociative Algebras, and the Extended Loday Diagram

`PaperLib.Algebra.Dialgebra.LeftSymmetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Dialgebra/LeftSymmetric.lean) · 29 public theorems · 23 definitions · 732 lines

Theory of left-symmetric dialgebras (`LeftSymmetricDialgebraRing`), Loday's diassociative algebras (`DiassociativeRing`), and the extended Loday diagram: every diassociative algebra is a left-symmetric dialgebra, diagonal restriction (`dashv = vdash`) recovers left pre-Lie and associative rings, the dialgebra commutator bracket `x ⊣ y - y ⊢ x` yields a right Leibniz algebra, nilpotent dialgebras of index `≤ 3` are diassociative, and both classes are closed under products, null dialgebras, quotients by dialgebra ideals, and dialgebra equivalences.

**Main declarations**

- `LeftSymmetricDialgebraRing`, `Prod.instLeftSymmetricDialgebraRing`, `NullDialgebra.instLeftSymmetricDialgebraRing`, `Submodule.Quotient.instLeftSymmetricDialgebraRing`
- `DiassociativeRing`, `DiassociativeRing.toLeftSymmetricDialgebraRing`, `Prod.instDiassociativeRing`, `NullDialgebra.instDiassociativeRing`, `Submodule.Quotient.instDiassociativeRing`
- `PreLieAsDialgebra`, `LeftPreLieRing.toLeftSymmetricDialgebraRing`, `LeftSymmetricDialgebraRing.toLeftPreLieRing`, `LeftSymmetricDialgebraRing.toLeftPreLieAlgebra`
- `AssocAsDialgebra`, `NonUnitalRing.toDiassociativeRing`, `DiassociativeRing.toNonUnitalRing`
- `DialgebraCommutator`, `DialgebraCommutator.instRightLeibnizRing`, `DialgebraCommutator.instRightLeibnizAlgebra`
- `LeftSymmetricDialgebraRing.diassociativeRingOfTripleZero`, `LeftSymmetricDialgebraRing.diassociativeRingOfPowerThree`, `LeftSymmetricDialgebraRing.leftSymmetricDialgebraRingOfEquiv`, `DiassociativeRing.diassociativeRingOfEquiv`, `DiassociativeRing.diassociative_iff_of_equiv`
- `DiassocWitness`, `LeftUnitVdash.not_leftSymmetricDialgebraRing`

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Burde 2006](https://doi.org/10.2478/s11533-006-0014-9), *Left-symmetric algebras, or pre-Lie algebras in geometry and physics*; [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*


### Left and Right Perm Algebras, Perm Derivations, and Perm-Commutative Tensor Products

`PaperLib.Algebra.Dialgebra.Perm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Dialgebra/Perm.lean) · 56 public theorems · 13 definitions · 899 lines

Reusable theory of left and right permutative (perm) magmas and algebras over arbitrary commutative rings, their left and right derivation submodules, the univariate polynomial perm algebra `PermAlgebra.PermPolynomial R`, perm-commutative tensor products `P ⊗[R] B`, and nontrivial characteristic-zero separation witnesses over `ℚ`.

**Main declarations**

- `PermAlgebra.IsLeftPerm`, `PermAlgebra.IsRightPerm`, `PermAlgebra.isLeftPerm_iff`, `PermAlgebra.isRightPerm_iff`, `PermAlgebra.mul_left_perm`, `PermAlgebra.mul_right_perm`, `PermAlgebra.IsLeftPerm.mul_left_comm`, `PermAlgebra.IsRightPerm.mul_right_comm`, `CommMagma.toIsLeftPerm`, `CommMagma.toIsRightPerm`, `MulOpposite.instIsRightPerm`, `MulOpposite.instIsLeftPerm`, `MulOpposite.isRightPerm_iff`, `MulOpposite.isLeftPerm_iff`: left and right permutative identities `(x * y) * z = (y * x) * z` and `x * (y * z) = x * (z * y)`, commutative magma instances, and opposite-algebra duality.
- `PermAlgebra.leftDerivationSubmodule`, `PermAlgebra.rightDerivationSubmodule`, `PermAlgebra.leftDerivationSubmodule_def`, `PermAlgebra.rightDerivationSubmodule_def`, `PermAlgebra.mem_leftDerivationSubmodule`, `PermAlgebra.mem_rightDerivationSubmodule`, `PermAlgebra.leftDerivationSubmodule_eq_derivationLieAlgebra`, `PermAlgebra.rightDerivationSubmodule_eq_derivationLieAlgebra`: `R`-submodules of left derivations `D (x * y) = x * D y + y * D x` and right derivations `D (x * y) = D x * y + D y * x`, bridged to `TauCeti.derivationLieAlgebra` in the commutative case.
- `PermAlgebra.PermPolynomial`, `PermAlgebra.PermPolynomial.ofPoly`, `PermAlgebra.PermPolynomial.ofPoly_mul_ofPoly`, `PermAlgebra.PermPolynomial.toPoly_mul`, `PermAlgebra.PermPolynomial.isLeftUnit_iff`, `PermAlgebra.PermPolynomial.basisMonomials`, `PermAlgebra.PermPolynomial.basisMonomials_apply`, `PermAlgebra.PermPolynomial.mem_derivationLieAlgebra_iff`, `PermAlgebra.PermPolynomial.leftMulX`, `PermAlgebra.PermPolynomial.coeffDeriv`: the left perm algebra on `R[X]` with multiplication `p * q = p(0) • q`, left-unit characterization, monomial basis, and derivations.
- `PermAlgebra.instIsLeftPermTensorProduct`, `PermAlgebra.tensor_mem_derivationLieAlgebra_iff_tmul`, `PermAlgebra.tensor_mem_leftDerivationSubmodule_iff_tmul`, `PermAlgebra.tensor_mem_rightDerivationSubmodule_iff_tmul`, `PermAlgebra.tensor_map_id_mem_derivationLieAlgebra`, `PermAlgebra.tensor_map_id_mem_derivationLieAlgebra_left`, `PermAlgebra.tensor_map_mulRight_mem_derivationLieAlgebra`, `PermAlgebra.tensor_map_id_mem_leftDerivationSubmodule`, `PermAlgebra.tensor_map_id_mem_rightDerivationSubmodule`, `PermAlgebra.tensor_map_mulRight_deriv_mem_leftDerivationSubmodule`, `PermAlgebra.tensor_isLeftUnit_tmul_one`: the tensor product `P ⊗[R] B` as an `IsLeftPerm` algebra for commutative `B`, with left units and derivation/left-derivation lifts, including `R_e ⊗ D ∈ leftDerivationSubmodule R (P ⊗[R] B)` for arbitrary `e : P`.
- `PermAlgebra.PermPolynomial.not_comm`, `PermAlgebra.PermPolynomial.not_isRightPerm`, `PermAlgebra.PermPolynomial.ratTensorDeriv`, `PermAlgebra.PermPolynomial.ratTensorDeriv_mem_derivationLieAlgebra`, `PermAlgebra.PermPolynomial.ratTensorDeriv_ne_zero`, `PermAlgebra.PermPolynomial.ratTensorLeftMulXDeriv`, `PermAlgebra.PermPolynomial.ratTensorLeftMulXDeriv_mem_derivationLieAlgebra`, `PermAlgebra.PermPolynomial.ratTensorLeftMulXDeriv_ne_zero`, `PermAlgebra.PermPolynomial.ratTensorCoeffDeriv`, `PermAlgebra.PermPolynomial.ratTensorCoeffDeriv_mem_derivationLieAlgebra`, `PermAlgebra.PermPolynomial.ratTensorCoeffDeriv_ne_zero`, `PermAlgebra.PermPolynomial.ratTensorEvalLeftDeriv`, `PermAlgebra.PermPolynomial.ratTensorEvalLeftDeriv_mem_leftDerivationSubmodule`, `PermAlgebra.PermPolynomial.ratTensorEvalLeftDeriv_ne_zero`, `PermAlgebra.PermPolynomial.ratTensorEvalLeftDeriv_not_mem_rightDerivationSubmodule`: concrete witnesses over `ℚ` on `PermPolynomial ℚ ⊗[ℚ] ℚ[X]` separating commutativity, right perm, derivations, left derivations, and right derivations.

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*; [Kolesnikov 2008](https://doi.org/10.1007/s11202-008-0026-8), *Varieties of dialgebras and conformal algebras*


### Hom-Dendriform, Hom-Zinbiel, and Dipterous Algebras

`PaperLib.Algebra.Dialgebra.RelatedAlgebras` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Dialgebra/RelatedAlgebras.lean) · 137 public theorems · 37 definitions · 1,038 lines

This module develops Hom-dendriform algebras, Hom-Zinbiel algebras, left and right dipterous algebras, and left and right Hom-dipterous algebras over commutative semirings, establishing total Hom-associativity, the canonical bijection between Hom-Zinbiel and symmetric Hom-dendriform algebras, Donald Yau's endomorphism twists, and `[Nontrivial]` witnesses on $R \times R$ and $\mathbb{Z}$.

**Main declarations**

- `Dialgebra.IsHomDendriform`, `Dialgebra.HomDendriformAlgebra`, `Dialgebra.HomDendriformAlgebra.op`, `Dialgebra.HomDendriformAlgebra.opEquiv`, `Dialgebra.HomDendriformAlgebra.IsSymmetric`, `Dialgebra.HomDendriformAlgebra.IsMultiplicative`, `Dialgebra.HomDendriformAlgebra.totalMul`, `Dialgebra.HomDendriformAlgebra.totalMul_homAssoc`, `DendriformAlgebra.toHomDendriformAlgebra`, `DendriformAlgebra.yauTwist`: Hom-dendriform algebras, total Hom-associativity, and Yau twists.
- `Dialgebra.IsHomZinbiel`, `Dialgebra.HomZinbielAlgebra`, `ZinbielAlgebra.toHomZinbielAlgebra`, `ZinbielAlgebra.yauTwist`, `Dialgebra.HomZinbielAlgebra.prec_prec_homMap_comm`, `Dialgebra.HomZinbielAlgebra.toHomDendriformAlgebra`, `Dialgebra.HomDendriformAlgebra.IsSymmetric.toHomZinbielAlgebra`, `Dialgebra.HomZinbielAlgebra.equivSymmetricHomDendriform`, `Dialgebra.HomZinbielAlgebra.totalMul_comm`, `Dialgebra.HomZinbielAlgebra.totalMul_homAssoc`: Hom-Zinbiel and symmetric Hom-dendriform equivalence.
- `Dialgebra.IsLeftDipterous`, `Dialgebra.LeftDipterousAlgebra`, `Dialgebra.IsLeftDipterousHom`, `Dialgebra.IsRightDipterous`, `Dialgebra.RightDipterousAlgebra`, `Dialgebra.IsRightDipterousHom`, `Dialgebra.IsLeftHomDipterous`, `Dialgebra.LeftHomDipterousAlgebra`, `Dialgebra.IsRightHomDipterous`, `Dialgebra.RightHomDipterousAlgebra`, `Dialgebra.LeftDipterousAlgebra.yauTwist`, `Dialgebra.RightDipterousAlgebra.yauTwist`: dipterous and Hom-dipterous algebras and Yau twists.
- `Dialgebra.shearHomZinbielAlgebra`, `Dialgebra.exists_nontrivial_homZinbielAlgebra`, `Dialgebra.exists_nontrivial_homDendriformAlgebra`, `Dialgebra.not_isHomZinbiel_int_mul`, `Dialgebra.not_isHomDendriform_int_mul`: `[Nontrivial]` positive and negative witnesses.
- All results in this module are proved under standard Lean axioms.

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*; [Loday & Pirashvili 1993](https://doi.org/10.1007/bf01445099), *Universal enveloping algebras of Leibniz algebras and (co)homology*; [Kolesnikov 2008](https://doi.org/10.1007/s11202-008-0026-8), *Varieties of dialgebras and conformal algebras*


### Affine Varieties of Hom-Dialgebra Structure Constants and Base-Change Orbits

`PaperLib.Algebra.Dialgebra.StructureVariety` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Dialgebra/StructureVariety.lean) · 109 public theorems · 42 definitions · 1,334 lines

This module formalizes the affine algebraic sets of rank-$n$ Hom-associative dialgebras, multiplicative Hom-associative dialgebras, and Loday associative dialgebras on `Fin n → R`, their defining polynomial ideals, Zariski topology and Noetherianness over fields, the $\mathrm{GL}_n(R)$ base-change action, stabilizer-automorphism group isomorphisms, and orbit-isomorphism bijections.

**Main declarations**

- `HomDialgebra.bilinearOfStructConsts`, `HomDialgebra.bilinearEquivStructConsts`: $R$-linear equivalence between bilinear maps on `Fin n → R` and `Fin n → Fin n → Fin n → R`.
- `HomDialgebra.LawSpace`, `HomDialgebra.homDialgebraLocus`, `HomDialgebra.multHomDialgebraLocus`, `Dialgebra.dialgebraLocus`, `HomDialgebra.ofLawSpace`, `HomDialgebra.toLawSpace`, `Dialgebra.ofDialgebraLocus`: parameter space, loci, and realizations.
- `HomDialgebra.mem_homDialgebraLocus_iff_poly`, `HomDialgebra.mem_multHomDialgebraLocus_iff_poly`, `Dialgebra.mem_dialgebraLocus_iff_poly`: characterizations by cubic Hom-diassociativity and multiplicativity polynomial equations.
- `HomDialgebra.LawVar`, `HomDialgebra.evalLaw`, `HomDialgebra.homDialgebraIdeal`, `HomDialgebra.multHomDialgebraIdeal`, `HomDialgebra.homDialgebraLocus_eq_zeroLocus`, `HomDialgebra.multHomDialgebraLocus_eq_zeroLocus`, `HomDialgebra.zariskiTopology`, `HomDialgebra.noetherianSpace_zariskiTopology`: defining ideals, Zariski closedness, and Noetherianness via Hilbert's basis theorem.
- `HomDialgebra.actStructConsts`, `HomDialgebra.actLaw`, `HomDialgebra.mulActionLawSpace`, `HomDialgebra.glLinearEquiv`, `HomDialgebra.actLawLinearEquiv`, `HomDialgebra.actLawHomeomorph`, `HomDialgebra.stabilizerMulEquivAut`, `HomDialgebra.actLaw_orbit_iff_nonempty_equiv`, `HomDialgebra.orbitQuotientEquivIsoQuotient`, `HomDialgebra.multOrbitQuotientEquivIsoQuotient`, `Dialgebra.orbitQuotientEquivIsoQuotient`, `HomDialgebra.exists_mem_homDialgebraLocus_nonempty_equiv_of_finrank_eq`: $\mathrm{GL}_n$-action, Zariski homeomorphisms, stabilizer equivalence, orbit bijections, and rank-$n$ classification.
- `HomDialgebra.projLaw`, `HomDialgebra.nonMultNilLaw`, `HomDialgebra.swapLaw`: `[Nontrivial R]` positive and negative witnesses on `LawSpace R 2`.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*; [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*; [Makhlouf & Silvestrov 2010](https://doi.org/10.1515/forum.2010.040), *Notes on 1-parameter formal deformations of Hom-associative and Hom-Lie algebras*


### Tetramultipliers and Actor Characterization for Diassociative Algebras

`PaperLib.Algebra.Dialgebra.Tetramultiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Dialgebra/Tetramultiplier.lean) · 43 public theorems · 8 definitions · 786 lines

Reusable theory of tetramultipliers on dialgebras over a commutative ring `R`, the canonical dialgebra structure on `Tetramultiplier R L`, the inner tetramultiplier homomorphism `Tetramultiplier.inner`, its kernel-annihilator identification, and the recovery of all thirty Loday diassociative action identities from a dialgebra homomorphism into `Tetramultiplier R D`.

**Main declarations**

- `Tetramultiplier`, `Tetramultiplier.ext`, `Tetramultiplier.instAddCommGroup`, `Tetramultiplier.instModule`, `Tetramultiplier.instDialgebraRing`, `Tetramultiplier.instDialgebraModule`, `Tetramultiplier.instDiassociativeRing`, `Tetramultiplier.vdash_assoc`
- `Tetramultiplier.inner`, `Tetramultiplier.ker_inner_eq_annihilator`
- `IsDiassociativeAction`, `Tetramultiplier.leftDashvOfHom`, `Tetramultiplier.rightDashvOfHom`, `Tetramultiplier.leftVdashOfHom`, `Tetramultiplier.rightVdashOfHom`, `Tetramultiplier.isDiassociativeAction_of_hom`

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Casas, Casado, Khmaladze & Ladra 2016](https://doi.org/10.1142/s0219498817501079), *More on crossed modules in Lie, Leibniz, associative and diassociative algebras*; [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*


