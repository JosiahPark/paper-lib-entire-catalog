# Algebra Variety

Area `PaperLib.Algebra.AlgebraVariety` of DeepMind's PaperLib: 10 modules, 469 public theorems, 167 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgebraVariety` | 2 | Affine Varieties of Algebras, Degenerations, Rigidity, and Derivation Bounds |
| `Basic` | 71 | Finite-Dimensional Algebra Varieties, Structure Constants, and Polynomial Identities |
| `BorelOrbit` | 33 | Borel Saturation, Non-Degeneration Criteria, and Twisted Centers in Algebra Varieties |
| `BorelStability` | 32 | Borel Subgroups of `GL_n`, Closed Orbit Sweeps, and Grunewald–O'Halloran Stability |
| `Centroid` | 81 | Associativity, Centroid Linear Systems, and Non-Unital Inner Derivations |
| `Degeneration` | 55 | Degenerations, Irreducible Components, Rigidity, and Parametrized Bases |
| `DerivationBound` | 15 | Derivation-Dimension Bounds and Locally Closed Orbits in Algebra Varieties |
| `FamilyDegeneration` | 67 | Parametrized Algebra Families, Family Degenerations, and Polynomial Orbit Irreducibility |
| `KrullDimension` | 22 | Krull Dimension of Algebra Varieties, Orbit Closures, and Rational Parametrizations |
| `Multilinear` | 91 | Multilinear Algebra Varieties, Matrix Congruence Orbits, and Filippov Cofactor Duality |

### Affine Varieties of Algebras, Degenerations, Rigidity, and Derivation Bounds

`PaperLib.Algebra.AlgebraVariety` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AlgebraVariety.lean) · 2 public theorems · 0 definitions · 85 lines

Curated Layer 3 umbrella for `PaperLib.Algebra.AlgebraVariety`, re-exporting:

- Structure constant tensors `AlgStruct R n`, canonical tensor-homomorphism and dual-tensor equivalences of rank $n^3$, `GL_n` conjugation actions and orbits, Zariski topology and Noetherianity, and Zariski-closed polynomial-identity varieties (`PaperLib.Algebra.AlgebraVariety.Basic`).
- Orbit degenerations, proper degenerations, Zariski rigidity, finite unique irreducible-component decompositions, orbit irreducibility over infinite fields, rigidity–component equivalence for locally closed orbits, algebraic polynomial-family degenerations, and the complex $\mathbb{C}^*$-parametrized basis limit criterion (`PaperLib.Algebra.AlgebraVariety.Degeneration`).
- Derivation linear systems, upper semicontinuity of derivation dimension, local closedness of `GL_n`-orbits over algebraically closed fields, and Grunewald–O'Halloran's strict derivation-dimension jump under proper degeneration in characteristic zero (`PaperLib.Algebra.AlgebraVariety.DerivationBound`).

**Main declarations**

- `AlgebraVariety.AlgStruct`, `AlgebraVariety.AlgStruct.toBilinMap`, `AlgebraVariety.AlgStruct.toTensorHom`, `AlgebraVariety.algStructEquivTensorHom`, `AlgebraVariety.tensorHomEquivDualTensor`, `AlgebraVariety.finrank_algStruct`, `AlgebraVariety.finrank_tensorHom`, `AlgebraVariety.AlgStruct.Alg`, `AlgebraVariety.conjAction`, `AlgebraVariety.orbit`, `AlgebraVariety.Isomorphic`, `AlgebraVariety.zariskiTopology`, `AlgebraVariety.noetherianSpace_zariskiTopology`, `AlgebraVariety.AlgIdentity`, `AlgebraVariety.SatisfiesIdentity`, `AlgebraVariety.varietyOfIdentities`, `AlgebraVariety.isZariskiClosed_varietyOfIdentities` (`PaperLib.Algebra.AlgebraVariety.Basic`).
- `AlgebraVariety.DegeneratesTo`, `AlgebraVariety.ProperlyDegeneratesTo`, `AlgebraVariety.IsRigidIn`, `AlgebraVariety.irreducibleComponentsIn`, `AlgebraVariety.finite_irreducibleComponentsIn`, `AlgebraVariety.eq_irreducibleComponentsIn_of_finite_cover`, `AlgebraVariety.isIrreducible_zariskiClosure_orbit`, `AlgebraVariety.isRigidIn_iff_zariskiClosure_orbit_mem_irreducibleComponentsIn`, `AlgebraVariety.paramBasisStruct`, `AlgebraVariety.IsParametrizedBasis`, `AlgebraVariety.IsParametrizedBasis.degeneratesTo` (`PaperLib.Algebra.AlgebraVariety.Degeneration`).
- `AlgebraVariety.derivationSystemMatrix`, `AlgebraVariety.finrank_derivationLieAlgebra_eq_sub_rank`, `AlgebraVariety.finrank_derivationLieAlgebra_le_of_mem_zariskiClosure_orbit`, `AlgebraVariety.isLocallyClosed_orbit`, `AlgebraVariety.finrank_derivationLieAlgebra_lt_of_mem_zariskiClosure_orbit`, `AlgebraVariety.isomorphic_of_mem_zariskiClosure_orbit_of_min_derivation` (`PaperLib.Algebra.AlgebraVariety.DerivationBound`).

**Literature-linked results**

- *theorem, close match* — Proves that an algebra structure is Zariski rigid iff its orbit closure is an irreducible component, and that proper GL_n-orbit degeneration strictly increases the dimension of the derivation Lie algebra. (2 declarations; Gerstenhaber 1964; Gabriel 1975; Gerstenhaber & Schack 1986; Grunewald & O'Halloran 1988)

**Sources**: [Kraft 1984](https://doi.org/10.1007/978-3-322-83813-1), *Geometrische Methoden in der Invariantentheorie*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Rowen 1980](https://doi.org/10.1016/s0079-8169(08)x6032-5), *Polynomial Identities in Ring Theory*; [Giambruno & Zaicev 2005](https://doi.org/10.1090/surv/122), *Polynomial Identities and Asymptotic Methods*; [Gerstenhaber 1964](https://doi.org/10.2307/1970484), *On the Deformation of Rings and Algebras*; [Gabriel 1975](https://doi.org/10.1007/bfb0081219), *Finite representation type is open*; [Gerstenhaber & Schack 1986](https://doi.org/10.1016/0022-4049(86)90004-6), *Relative Hochschild cohomology, rigid algebras, and the Bockstein*; [Grunewald & O'Halloran 1988](https://doi.org/10.1016/0021-8693(88)90093-2), *Varieties of nilpotent Lie algebras of dimension less than six*; [Calderón, Ouaridi & Kaygorodov 2018](https://doi.org/10.1080/03081087.2018.1519009), *The classification of 2-dimensional rigid algebras*


### Finite-Dimensional Algebra Varieties, Structure Constants, and Polynomial Identities

`PaperLib.Algebra.AlgebraVariety.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AlgebraVariety/Basic.lean) · 71 public theorems · 31 definitions · 1,050 lines

Foundational Layer 3 theory of varieties of finite-dimensional (non-unital, non-associative) algebras parameterized by structure constant tensors:

1. Structure constant tensors `AlgStruct R n` (`R^{n^3}`), bilinear maps, tensor homomorphisms, canonical linear equivalences, `AlgStruct.Alg` (`LinearMap.BilinAlg`), and `mkSkewSymmetric`.
2. Left `GL_n(R)` conjugation action `conjAction`, orbits, `Isomorphic`, and `NonUnitalAlgEquiv`.
3. Non-instance Zariski topology `zariskiTopology K n` via `MvPolynomial.zariskiClosure K`, Noetherianity (`noetherianSpace_zariskiTopology`), and `GL_n(K)` homeomorphisms.
4. Polynomial identities (`FreeNonUnitalNonAssocAlgebra`), `GL_n`-invariance and Zariski-closedness of `varietyOfIdentities n T`, standard identities (`anticommIdentity`, `lieIdentity`, `malcevIdentity`, `tortkaraIdentity`, `metabelianIdentity`, `nilpotentIdentities`), and concrete non-vacuity/separation witnesses (`heisenbergStruct`, `zariskiClosed_witness_one`).

**Main declarations**

- `AlgebraVariety.AlgStruct`, `AlgebraVariety.AlgStruct.toBilinMap`, `AlgebraVariety.AlgStruct.toTensorHom`, `AlgebraVariety.algStructEquivBilinMap`, `AlgebraVariety.algStructEquivTensorHom`, `AlgebraVariety.tensorHomEquivDualTensor`, `AlgebraVariety.finrank_algStruct`, `AlgebraVariety.finrank_tensorHom`, `AlgebraVariety.AlgStruct.Alg`, `AlgebraVariety.AlgStruct.basis`, `AlgebraVariety.exists_algStruct_algEquiv`, `AlgebraVariety.AlgStruct.mkSkewSymmetric`
- `AlgebraVariety.conjAction`, `AlgebraVariety.conjActionLinearEquiv`, `AlgebraVariety.conjActionAlgEquiv`, `AlgebraVariety.orbit`, `AlgebraVariety.Isomorphic`, `AlgebraVariety.isomorphic_iff_nonempty_algEquiv`
- `AlgebraVariety.IsZariskiClosed`, `AlgebraVariety.zariskiTopology`, `AlgebraVariety.noetherianSpace_zariskiTopology`, `AlgebraVariety.conjActionHomeomorph`
- `AlgebraVariety.AlgIdentity`, `AlgebraVariety.SatisfiesIdentity`, `AlgebraVariety.varietyOfIdentities`, `AlgebraVariety.isZariskiClosed_varietyOfIdentities`, `AlgebraVariety.anticommIdentity`, `AlgebraVariety.lieIdentity`, `AlgebraVariety.malcevIdentity`, `AlgebraVariety.tortkaraIdentity`, `AlgebraVariety.metabelianIdentity`, `AlgebraVariety.nilpotentIdentities`

**Literature-linked results**

- *theorem, exact match* — Structure-constant tensor space R^{n³}, GL_n conjugation action and isomorphism orbits, Zariski topology, and polynomial-identity varieties (Lie, Malcev, metabelian, nilpotent). (12 declarations; Gabriel 1975; Mazzola 1979; Giambruno & Zaicev 2005)
- *theorem, exact match* — Dimension n³, orbit characterization of algebra isomorphism, Zariski-closedness of identity varieties, and Lie ⇒ Malcev inclusion. (6 declarations; Gabriel 1975; Mazzola 1979; Giambruno & Zaicev 2005)

**Sources**: [Kraft 1984](https://doi.org/10.1007/978-3-322-83813-1), *Geometrische Methoden in der Invariantentheorie*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Giambruno & Zaicev 2005](https://doi.org/10.1090/surv/122), *Polynomial Identities and Asymptotic Methods*; [Gabriel 1975](https://doi.org/10.1007/bfb0081219), *Finite representation type is open*; [Mazzola 1979](https://doi.org/10.1007/bf01297739), *The algebraic and geometric classification of associative algebras of dimension five*


### Borel Saturation, Non-Degeneration Criteria, and Twisted Centers in Algebra Varieties

`PaperLib.Algebra.AlgebraVariety.BorelOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AlgebraVariety/BorelOrbit.lean) · 33 public theorems · 20 definitions · 980 lines

Theory of Borel subgroup saturations, Grunewald–O'Halloran non-degeneration criteria, and twisted-center dimension semicontinuity on finite-dimensional algebra varieties `AlgStruct K n`:

1. **Borel subgroups**: `lowerBorelGL R n` in `GL (Fin n) R` (closed under multiplication and inversion via `Matrix.BlockTriangular`) alongside canonical `TauCeti.upperTriangularGroup`.
2. **Bott–Samelson `GL_n` Borel saturation & Grunewald–O'Halloran's Borel lemma**: Over `[IsAlgClosed K]`, rational `GL (Fin n) K`-saturations of Zariski-closed Borel-stable sets are Zariski-closed via Bott–Samelson induction along minimal lower-parabolic subgroups, giving non-degeneration criteria for `lowerBorelGL`, `TauCeti.upperTriangularGroup`, and `IsBorelOverAlgClosed`.
3. **Twisted center `Z_ξ(A)` and semicontinuity**: `twistedCenter R ξ A`, `twistedCenterEquivKer`, Zariski-closedness of upper level sets, degeneration semicontinuity, and comm/anticomm loci.
4. **Concrete witnesses**: Separation on `heisenbergStruct K` and `rankOneProdStruct K`.

**Main declarations**

- `lowerBorelGL`, `mem_lowerBorelGL_iff`, `isClosed_affineZariski_glAction_of_lowerBorelStable`, `isClosed_affineZariski_glAction_of_upperBorelStable`, `isZariskiClosed_glSaturation_of_lowerBorelStable`, `isZariskiClosed_glSaturation_of_upperBorelStable`, `exists_isomorphic_mem_of_degeneratesTo_of_lowerBorelStable`, `not_degeneratesTo_of_lowerBorelStable`, `exists_isomorphic_mem_of_degeneratesTo_of_upperBorelStable`, `not_degeneratesTo_of_upperBorelStable`, `exists_isomorphic_mem_of_degeneratesTo_of_isBorelOverAlgClosed`
- `twistedCenter`, `mem_twistedCenter_iff`, `twistedCenterLinearEquivOfAlgEquiv`, `finrank_twistedCenter_eq_of_isomorphic`, `twistedCenterSystemMatrix`, `twistedCenterEquivKer`, `finrank_twistedCenter_eq_sub_rank`, `isZariskiClosed_finrank_twistedCenter_ge`, `finrank_twistedCenter_le_of_degeneratesTo`, `isZariskiClosed_isCommutative`, `DegeneratesTo.comm_of_comm`, `isZariskiClosed_isAnticommutative`, `DegeneratesTo.anticomm_of_anticomm`, `heisenbergStruct_anticomm_and_twistedCenter_witness`, `rankOneProdStruct`, `rankTwoProdStruct`, `not_degeneratesTo_rankOneProdStruct_rankTwoProdStruct`

**Literature-linked results**

- *theorem, exact match* — Lower-triangular Borel subgroup of GL_n and twisted-center submodules with their defining linear systems. (4 declarations; Grunewald & O'Halloran 1988; Burde & Steinhoff 1999)
- *theorem, exact match* — Grunewald-O'Halloran Borel-saturation non-degeneration criteria and upper semicontinuity of twisted-center dimension under degeneration. (6 declarations; Grunewald & O'Halloran 1988; Burde & Steinhoff 1999)

**Sources**: [Kraft 1984](https://doi.org/10.1007/978-3-322-83813-1), *Geometrische Methoden in der Invariantentheorie*; [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Grunewald & O'Halloran 1988](https://doi.org/10.1016/0021-8693(88)90093-2), *Varieties of nilpotent Lie algebras of dimension less than six*; [Burde & Steinhoff 1999](https://doi.org/10.1006/jabr.1998.7714), *Classification of Orbit Closures of 4-Dimensional Complex Lie Algebras*


### Borel Subgroups of `GL_n`, Closed Orbit Sweeps, and Grunewald–O'Halloran Stability

`PaperLib.Algebra.AlgebraVariety.BorelStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AlgebraVariety/BorelStability.lean) · 32 public theorems · 17 definitions · 1,027 lines

Theory of Borel subgroups of `GL_n(K)` and Grunewald–O'Halloran Borel stability for degenerations and family degenerations of finite-dimensional algebras `AlgStruct K n`:

1. Borel subgroups `IsBorelSubgroup` of `GL (Fin n) K` over any field `K` via `TauCeti.HopfIdeal`, conjugation invariance, `TauCeti.upperTriangularGroup` and `lowerTriangularGroup`, and classification over `[IsAlgClosed K]` as conjugates of `TauCeti.upperTriangularGroup (Fin n) K`.
2. Projective elimination (`isZariskiClosed_iUnion_conjAction_of_isBorelSubgroup`): over any algebraically closed field `K`, if `ℛ ⊆ AlgStruct K n` is Zariski-closed and `B`-stable for a Borel subgroup `B`, then `⋃ g, conjAction g '' ℛ` is Zariski-closed via `Proj.toSpecZero`.
3. Grunewald–O'Halloran stability (`exists_mem_of_degeneratesTo_of_borelStable` and `exists_mem_of_familyDegeneratesTo_of_borelStable`) and `tailFlagVariety`.
4. Concrete `[IsAlgClosed K]` non-vacuity and obstruction witnesses on `AlgStruct K 3`.

**Main declarations**

- `AlgebraVariety.IsBorelSubgroup`, `AlgebraVariety.isBorelSubgroup_upperTriangularGroup`, `AlgebraVariety.isBorelSubgroup_conjugate_iff`, `AlgebraVariety.isBorelSubgroup_iff_exists_conj_upperTriangularGroup`, `AlgebraVariety.exists_conj_eq_of_isBorelSubgroup`, `AlgebraVariety.lowerTriangularGroup`, `AlgebraVariety.revPermGL`, `AlgebraVariety.lowerTriangularGroup_eq_conj_upperTriangularGroup`, `AlgebraVariety.isBorelSubgroup_lowerTriangularGroup`
- `AlgebraVariety.iUnion_conjAction_image_eq_setOf_isomorphic`, `AlgebraVariety.isZariskiClosed_iUnion_conjAction_of_isBorelSubgroup`, `AlgebraVariety.isZariskiClosed_setOf_exists_isomorphic_of_isBorelSubgroup`
- `AlgebraVariety.exists_mem_of_degeneratesTo_of_borelStable`, `AlgebraVariety.exists_mem_of_familyDegeneratesTo_of_borelStable`, `AlgebraVariety.FamilyDegeneratesTo.exists_mem_of_borelStable`, `AlgebraVariety.tailFlagVariety`, `AlgebraVariety.isZariskiClosed_tailFlagVariety`, `AlgebraVariety.conjAction_mem_tailFlagVariety_of_mem_lowerTriangularGroup`
- `AlgebraVariety.strictUpperThreeStruct`, `AlgebraVariety.coordProdStruct`, `AlgebraVariety.borelStability_witness_three`, `AlgebraVariety.not_degeneratesTo_strictUpperThreeStruct_coordProdStruct`

**Literature-linked results**

- *theorem, exact match* — Borel subgroup predicate in GL_n(K), lower-triangular Borel subgroup, reversal permutation conjugation, and tail-flag variety. (4 declarations; Grunewald & O'Halloran 1988; Borel 1991)
- *theorem, exact match* — Conjugacy characterization of Borel subgroups of GL_n, Zariski closedness of GL_n-sweeps of Borel-stable closed sets, and Grunewald-O'Halloran non-degeneration witness. (6 declarations; Grunewald & O'Halloran 1988; Borel 1991)

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*; [Kraft 1984](https://doi.org/10.1007/978-3-322-83813-1), *Geometrische Methoden in der Invariantentheorie*; [Grunewald & O'Halloran 1988](https://doi.org/10.1016/0021-8693(88)90093-2), *Varieties of nilpotent Lie algebras of dimension less than six*


### Associativity, Centroid Linear Systems, and Non-Unital Inner Derivations

`PaperLib.Algebra.AlgebraVariety.Centroid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AlgebraVariety/Centroid.lean) · 81 public theorems · 20 definitions · 1,131 lines

Coordinate and invariant theory of associativity, commutativity, commutative centers, centroids, and non-unital inner derivations on finite-dimensional algebra varieties:

1. **Non-unital associative inner derivations (`NonAssocRing`)**: `adEnd`, `innerDerivation` (with bridge to `TauCeti.innerDerivation`), `innerDerivationSubmodule`, `innerDerivationIdeal`, `(A ⧸ commCenter R A) ≃ₗ[R] innerDerivationSubmodule R A`, dimension formulas, and invariance.
2. **Associativity, commutativity & matrix-endomorphism API (`AlgebraVariety`)**: `assocIdentity`, `commIdentity`, `AlgStruct.mul_assoc_iff`, `AlgStruct.nonUnitalRingOfAssoc`, `AlgStruct.mul_comm_iff`, `AlgStruct.mem_commCenter_iff`, `AlgStruct.endOfMatrix`, `AlgStruct.matrixOfEnd`, and `AlgStruct.rightAdMatrix`.
3. **Centroid linear system & linear parameterization helpers (`AlgebraVariety`)**: `centroidSystemMatrix`, `centroidSubmoduleEquivKer`, rank-nullity dimension formulas, Zariski-closedness of high-centroid loci, weak upper semicontinuity, and parameterized submodule dimension lemmas.
4. **Concrete separation witness**: `strictUpperTriStruct K` realizing dimensions `(1, 2, 3, 4)` for `(commCenter, innerDerivationSubmodule, centroidSubmodule, derivationLieAlgebra)`.

**Main declarations**

- `NonAssocRing.commCenterEquivOfAlgEquiv`, `NonAssocRing.adEnd`, `NonAssocRing.innerDerivation`, `NonAssocRing.innerDerivation_eq_tauCeti`, `NonAssocRing.lie_derivation_innerDerivation`, `NonAssocRing.lie_innerDerivation_innerDerivation`, `NonAssocRing.innerDerivationSubmodule`, `NonAssocRing.innerDerivationIdeal`, `NonAssocRing.innerDerivationIdealEquivSubmodule`, `NonAssocRing.ker_adEnd_eq_commCenter`, `NonAssocRing.ker_innerDerivation_eq_commCenter`, `NonAssocRing.quotientCommCenterEquivInnerDerivationSubmodule`, `NonAssocRing.finrank_commCenter_add_finrank_innerDerivationSubmodule`, `NonAssocRing.finrank_innerDerivationSubmodule_le_derivationLieAlgebra`, `NonAssocRing.innerDerivationSubmoduleEquivOfAlgEquiv`
- `AlgebraVariety.assocIdentity`, `AlgebraVariety.satisfiesIdentity_assocIdentity_iff`, `AlgebraVariety.commIdentity`, `AlgebraVariety.satisfiesIdentity_commIdentity_iff`, `AlgebraVariety.AlgStruct.mul_assoc_iff`, `AlgebraVariety.AlgStruct.nonUnitalRingOfAssoc`, `AlgebraVariety.AlgStruct.mul_comm_iff`, `AlgebraVariety.AlgStruct.mem_commCenter_iff`, `AlgebraVariety.finrank_commCenter_eq_of_isomorphic`, `AlgebraVariety.AlgStruct.endOfMatrix`, `AlgebraVariety.AlgStruct.matrixOfEnd`, `AlgebraVariety.AlgStruct.rightAdMatrix`, `AlgebraVariety.AlgStruct.endOfMatrix_mem_derivationLieAlgebra_iff`, `AlgebraVariety.AlgStruct.endOfMatrix_mem_innerDerivationSubmodule_iff`
- `AlgebraVariety.centroidSystemMatrix`, `AlgebraVariety.toLin'_mem_centroidSubmodule_iff`, `AlgebraVariety.AlgStruct.endOfMatrix_mem_centroidSubmodule_iff`, `AlgebraVariety.centroidSubmoduleEquivKer`, `AlgebraVariety.finrank_centroidSubmodule_eq_sub_rank`, `AlgebraVariety.isZariskiClosed_finrank_centroidSubmodule_ge`, `AlgebraVariety.finrank_centroidSubmodule_le_of_mem_zariskiClosure_orbit`, `AlgebraVariety.centroidSubmoduleEquivOfAlgEquiv`, `AlgebraVariety.finrank_centroidSubmodule_eq_of_isomorphic`
- `AlgebraVariety.equivFinFunOfRangeEq`, `AlgebraVariety.finrank_eq_of_linear_param`, `AlgebraVariety.AlgStruct.finrank_submodule_eq_of_coord_param`, `AlgebraVariety.AlgStruct.finrank_endSubmodule_eq_of_matrix_param`, `AlgebraVariety.AlgStruct.finrank_derivationLieAlgebra_eq_of_matrix_param`, `AlgebraVariety.AlgStruct.finrank_centroidSubmodule_eq_of_matrix_param`, `AlgebraVariety.strictUpperTriStruct`, `AlgebraVariety.strictUpperTriStruct_invariants`

**Literature-linked results**

- *theorem, exact match* — Non-unital inner derivations, associativity/commutativity polynomial identities, and centroid linear-system matrix. (8 declarations; Grunewald & O'Halloran 1988; Mazzola 1979)
- *theorem, exact match* — Kernel/center characterization of inner derivations and upper semicontinuity of centroid dimension along Zariski orbit closures. (5 declarations; Grunewald & O'Halloran 1988; Mazzola 1979)

**Sources**: [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Kraft 1984](https://doi.org/10.1007/978-3-322-83813-1), *Geometrische Methoden in der Invariantentheorie*; [Jacobson 1968](https://doi.org/10.1090/coll/039), *Structure and Representations of Jordan Algebras*; [Grunewald & O'Halloran 1988](https://doi.org/10.1016/0021-8693(88)90093-2), *Varieties of nilpotent Lie algebras of dimension less than six*; [Mazzola 1979](https://doi.org/10.1007/bf01297739), *The algebraic and geometric classification of associative algebras of dimension five*


### Degenerations, Irreducible Components, Rigidity, and Parametrized Bases

`PaperLib.Algebra.AlgebraVariety.Degeneration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AlgebraVariety/Degeneration.lean) · 55 public theorems · 9 definitions · 827 lines

Foundational Layer 3 theory of geometric degenerations, irreducible-component decompositions, rigid algebras, and parametrized-basis limit criteria on finite-dimensional algebra varieties `AlgStruct K n`:

1. Degenerations `DegeneratesTo` (`c₂ ∈ MvPolynomial.zariskiClosure K (orbit c₁)`), proper degenerations `ProperlyDegeneratesTo`, preorder and `GL_n`-invariance properties, closure under `GL_n`-invariant Zariski-closed varieties, and universal degeneration to the abelian algebra `0`.
2. Rigidity `IsRigidIn` (openness of `orbit c` in `V`), finite unique irredundant decomposition `irreducibleComponentsIn V`, irreducibility of orbits and orbit closures over infinite fields, `GL_n`-invariance of irreducible components, and the rigidity-component equivalence for locally closed orbits.
3. Algebraic polynomial-family degeneration criterion over any infinite field and the complex parametrized-basis limit criterion `paramBasisStruct` / `IsParametrizedBasis`, with direct basis-multiplication verification lemma `isParametrizedBasis_of_basisMul_tendsto`.
4. Concrete non-vacuity and separation witnesses on `heisenbergStruct` and `AlgStruct K 1`.

**Main declarations**

- `AlgebraVariety.DegeneratesTo`, `AlgebraVariety.degeneratesTo_iff_zariskiClosure_orbit_subset`, `AlgebraVariety.DegeneratesTo.mem_of_isZariskiClosed`, `AlgebraVariety.degeneratesTo_zero`, `AlgebraVariety.ProperlyDegeneratesTo`
- `AlgebraVariety.IsRigidIn`, `AlgebraVariety.isRigidIn_iff_isOpen_subtype`, `AlgebraVariety.not_isRigidIn_of_properlyDegeneratesTo`, `AlgebraVariety.irreducibleComponentsIn`, `AlgebraVariety.finite_irreducibleComponentsIn`, `AlgebraVariety.sUnion_irreducibleComponentsIn_eq`, `AlgebraVariety.eq_irreducibleComponentsIn_of_finite_cover`, `AlgebraVariety.isIrreducible_orbit`, `AlgebraVariety.isIrreducible_zariskiClosure_orbit`, `AlgebraVariety.isInvariant_of_mem_irreducibleComponentsIn`, `AlgebraVariety.IsRigidIn.zariskiClosure_orbit_mem_irreducibleComponentsIn`, `AlgebraVariety.isRigidIn_iff_zariskiClosure_orbit_mem_irreducibleComponentsIn_of_isLocallyClosed`
- `AlgebraVariety.degeneratesTo_of_polynomial_family`, `AlgebraVariety.paramBasisStruct`, `AlgebraVariety.IsParametrizedBasis`, `AlgebraVariety.IsParametrizedBasis.degeneratesTo`, `AlgebraVariety.isParametrizedBasis_of_basisMul_tendsto`
- `AlgebraVariety.heisenbergStruct_properlyDegeneratesTo_zero`, `AlgebraVariety.not_degeneratesTo_zero_heisenbergStruct`, `AlgebraVariety.isRigidIn_witness_one`, `AlgebraVariety.isParametrizedBasis_heisenberg_zero`

**Literature-linked results**

- *theorem, exact match* — Geometric degeneration preorder, proper degeneration, rigidity (open orbit), irreducible components, and parametrized-basis contractions. (6 declarations; Grunewald & O'Halloran 1988; Burde & Steinhoff 1999; Richardson 1967; Gerstenhaber & Schack 1986)
- *theorem, exact match* — Orbit-closure preorder characterization, finiteness of irreducible components, polynomial/parametrized-basis degeneration criteria, and Heisenberg contraction to abelian algebra. (5 declarations; Grunewald & O'Halloran 1988; Burde & Steinhoff 1999; Calderón, Ouaridi & Kaygorodov 2018)

**Sources**: [Kraft 1984](https://doi.org/10.1007/978-3-322-83813-1), *Geometrische Methoden in der Invariantentheorie*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Grunewald & O'Halloran 1988](https://doi.org/10.1016/0021-8693(88)90093-2), *Varieties of nilpotent Lie algebras of dimension less than six*; [Burde & Steinhoff 1999](https://doi.org/10.1006/jabr.1998.7714), *Classification of Orbit Closures of 4-Dimensional Complex Lie Algebras*; [Richardson 1967](https://doi.org/10.2140/pjm.1967.22.339), *On the rigidity of semi-direct products of Lie algebras*; [Gerstenhaber & Schack 1986](https://doi.org/10.1016/0022-4049(86)90004-6), *Relative Hochschild cohomology, rigid algebras, and the Bockstein*; [Calderón, Ouaridi & Kaygorodov 2018](https://doi.org/10.1080/03081087.2018.1519009), *The classification of 2-dimensional rigid algebras*


### Derivation-Dimension Bounds and Locally Closed Orbits in Algebra Varieties

`PaperLib.Algebra.AlgebraVariety.DerivationBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AlgebraVariety/DerivationBound.lean) · 15 public theorems · 12 definitions · 782 lines

Upper semicontinuity and strict degeneration jumps of derivation Lie algebra dimensions on the variety `AlgStruct K n` of `n`-dimensional non-unital non-associative algebras:

1. **Linear system & isomorphism invariance**: The derivation condition on `c.Alg` is cut out by the `n³ × n²` homogeneous linear system `derivationSystemMatrix c`, yielding `TauCeti.derivationLieAlgebra R c.Alg ≃ₗ[R] LinearMap.ker (derivationSystemMatrix c).mulVecLin`, `finrank_derivationLieAlgebra_eq_sub_rank`, and isomorphism invariance of derivation Lie algebras and their dimensions.
2. **Upper semicontinuity over arbitrary fields**: High-derivation loci `{c | d ≤ Module.finrank K (TauCeti.derivationLieAlgebra K c.Alg)}` are Zariski-closed via vanishing minors (`isZariskiClosed_finrank_derivationLieAlgebra_ge`), giving weak upper semicontinuity along orbit closures (`finrank_derivationLieAlgebra_le_of_mem_zariskiClosure_orbit`).
3. **Locally closed `GL_n`-orbits**: Realizing `Hom((Kⁿ ⊗ Kⁿ), Kⁿ)` as a `GL_n`-comodule via `TauCeti.GeneralLinear.standardComodule`, `TauCeti.Comodule.tensor`, and `TauCeti.Comodule.linearHom`, the projective embedding into `Proj (Sym ((M × K)∨))` is Zariski-continuous and pulls back the projective orbit to `orbit c`, proving `isLocallyClosed_orbit` over any algebraically closed field.
4. **Grunewald–O'Halloran strict derivation-dimension jump**: Over an algebraically closed field of characteristic zero, identifying the kernel of the differentiated `𝔤𝔩_n`-action with `TauCeti.derivationLieAlgebra K c.Alg` and combining `TauCeti.Comodule.topologicalKrullDim_range_projectiveOrbitMap_lt` with `TauCeti.Comodule.topologicalKrullDim_range_projectiveOrbitMap_mk_one_eq_finrank_range` yields strictly larger derivation dimension for every proper degeneration (`finrank_derivationLieAlgebra_lt_of_mem_zariskiClosure_orbit`).

**Main declarations**

- `AlgebraVariety.derivationSystemMatrix`, `AlgebraVariety.derivationLieAlgebraEquivKer`, `AlgebraVariety.finrank_derivationLieAlgebra_eq_sub_rank`, `AlgebraVariety.finrank_derivationLieAlgebra_le_sq`, `AlgebraVariety.finrank_derivationLieAlgebra_zero`, `AlgebraVariety.derivationLieAlgebraEquivOfAlgEquiv`, `AlgebraVariety.finrank_derivationLieAlgebra_eq_of_isomorphic`
- `AlgebraVariety.isZariskiClosed_finrank_derivationLieAlgebra_ge`, `AlgebraVariety.finrank_derivationLieAlgebra_le_of_mem_zariskiClosure_orbit`
- `AlgebraVariety.isLocallyClosed_orbit`
- `AlgebraVariety.finrank_derivationLieAlgebra_lt_of_mem_zariskiClosure_orbit`, `AlgebraVariety.isomorphic_of_mem_zariskiClosure_orbit_of_min_derivation`
- `AlgebraVariety.zero_mem_zariskiClosure_orbit`, `AlgebraVariety.finrank_derivationLieAlgebra_heisenbergStruct_lt_zero`

**Literature-linked results**

- *theorem, exact match* — Homogeneous linear system cutting out Der(c.Alg) and isomorphism equivariance of derivation Lie algebras. (3 declarations; Grunewald & O'Halloran 1988; Burde & Steinhoff 1999)
- *theorem, exact match* — Local closedness of GL_n orbits, upper semicontinuity of dim Der(A), and strict dimension jump dim Der(A) &lt; dim Der(B) under proper degeneration. (6 declarations; Grunewald & O'Halloran 1988; Burde & Steinhoff 1999)

**Sources**: [Kraft 1984](https://doi.org/10.1007/978-3-322-83813-1), *Geometrische Methoden in der Invariantentheorie*; [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*; [Grunewald & O'Halloran 1988](https://doi.org/10.1016/0021-8693(88)90093-2), *Varieties of nilpotent Lie algebras of dimension less than six*; [Burde & Steinhoff 1999](https://doi.org/10.1006/jabr.1998.7714), *Classification of Orbit Closures of 4-Dimensional Complex Lie Algebras*


### Parametrized Algebra Families, Family Degenerations, and Polynomial Orbit Irreducibility

`PaperLib.Algebra.AlgebraVariety.FamilyDegeneration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AlgebraVariety/FamilyDegeneration.lean) · 67 public theorems · 20 definitions · 884 lines

Foundational theory of left-symmetric and Novikov varieties, parametrized families, family degenerations, complex parametrized basis/index criteria, and Zariski irreducibility of polynomial orbit families on finite-dimensional algebra varieties `AlgStruct K n`:

1. **Left-symmetric and Novikov identities and varieties**: Polynomial identities `leftSymmIdentity` and `rightCommIdentity`, bridges to `LinearMap.IsLeftSymmetric`, `LeftPreLieRing`, and `LeftNovikovRing`, nilpotent identity sets `nilpotentLeftSymmIdentities` and `nilpotentNovikovIdentities`, and Zariski-closed `GL_n`-invariant varieties `nilpotentLeftSymmVariety` and `nilpotentNovikovVariety`.
2. **Family degenerations and parametrized basis/index criteria**: Orbit unions `orbitUnion`, family degenerations `FamilyDegeneratesTo`, preorder and Zariski-closedness properties, derivation-dimension obstructions for families, and complex analytic parametrized basis/index criteria `IsFamilyParametrizedBasis` and `EventuallyIsFamilyParametrizedBasis`.
3. **Polynomial orbit families**: Open-parameter Zariski density and Zariski irreducibility of `orbitUnion (polyFamily P) {x | MvPolynomial.aeval x δ ≠ 0}` over infinite fields.
4. **Null-filiform Novikov witness**: The 3-dimensional null-filiform Novikov algebra `nullFiliformNovikovStruct R` (`e₀ * e₀ = e₁`, `e₀ * e₁ = e₁ * e₀ = e₂`) and its membership in `nilpotentNovikovVariety K 3`.

**Main declarations**

- `AlgebraVariety.leftSymmIdentity`, `AlgebraVariety.rightCommIdentity`, `AlgebraVariety.nilpotentLeftSymmIdentities`, `AlgebraVariety.nilpotentNovikovIdentities`, `AlgebraVariety.nilpotentLeftSymmVariety`, `AlgebraVariety.nilpotentNovikovVariety`
- `AlgebraVariety.orbitUnion`, `AlgebraVariety.FamilyDegeneratesTo`, `AlgebraVariety.finrank_derivationLieAlgebra_ge_of_familyDegeneratesTo`, `AlgebraVariety.not_familyDegeneratesTo_of_finrank_derivationLieAlgebra_lt`, `AlgebraVariety.IsFamilyParametrizedBasis`, `AlgebraVariety.EventuallyIsFamilyParametrizedBasis`, `AlgebraVariety.eventuallyIsFamilyParametrizedBasis_of_basisMul_tendsto`
- `AlgebraVariety.polyFamily`, `AlgebraVariety.zariskiClosure_orbitUnion_polyFamily_aeval_ne_zero`, `AlgebraVariety.isIrreducible_orbitUnion_polyFamily_aeval_ne_zero`, `AlgebraVariety.isIrreducible_zariskiClosure_orbitUnion_polyFamily_aeval_ne_zero`
- `AlgebraVariety.nullFiliformNovikovStruct`, `AlgebraVariety.nullFiliformNovikovStruct_mem_nilpotentNovikovVariety`

**Literature-linked results**

- *theorem, exact match* — Left-symmetric (pre-Lie) and Novikov polynomial identities and nilpotent varieties, orbit unions, family degenerations, and polynomial algebra families. (8 declarations; Burde 2006; Burde & Steinhoff 1999; Calderón, Ouaridi & Kaygorodov 2018)
- *theorem, exact match* — Characterization of pre-Lie and Novikov identities and Zariski irreducibility of polynomial orbit families and their closures. (5 declarations; Burde 2006; Burde & Steinhoff 1999; Calderón, Ouaridi & Kaygorodov 2018)

**Sources**: [Kraft 1984](https://doi.org/10.1007/978-3-322-83813-1), *Geometrische Methoden in der Invariantentheorie*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Burde 2006](https://doi.org/10.2478/s11533-006-0014-9), *Left-symmetric algebras, or pre-Lie algebras in geometry and physics*; [Burde & Steinhoff 1999](https://doi.org/10.1006/jabr.1998.7714), *Classification of Orbit Closures of 4-Dimensional Complex Lie Algebras*; [Calderón, Ouaridi & Kaygorodov 2018](https://doi.org/10.1080/03081087.2018.1519009), *The classification of 2-dimensional rigid algebras*


### Krull Dimension of Algebra Varieties, Orbit Closures, and Rational Parametrizations

`PaperLib.Algebra.AlgebraVariety.KrullDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AlgebraVariety/KrullDimension.lean) · 22 public theorems · 10 definitions · 1,092 lines

Krull dimension foundations on finite-dimensional algebra varieties `AlgStruct K n`:

1. **Nullstellensatz spectrum bridge and coordinate-ring Krull dimension**: Componentwise supremum `topologicalKrullDim_eq_iSup_irreducibleComponentsIn`, canonical evaluation map `toPrimeSpectrumQuot`, order isomorphisms `closedsOrderIsoPrimeSpectrum` and `irreducibleClosedsOrderIsoPrimeSpectrum`, and equality `topologicalKrullDim_eq_ringKrullDim`.
2. **Exact Krull dimension of single orbit closures in characteristic zero**: Via the affine chart `D₊(snd) ≅ Spec K[X_{i,j,k}]` of the projective completion `ℙ(Hom(V ⊗ V, V) × K)` and the differentiated `GL_n`-action whose kernel is `derivationLieAlgebra K c.Alg`, every orbit closure has dimension `n ^ 2 - dim_K Der(c.Alg)` (`topologicalKrullDim_zariskiClosure_orbit`), yielding the non-rigidity criterion `not_isRigidIn_of_lt_topologicalKrullDim` and strict orbit-union growth `topologicalKrullDim_zariskiClosure_orbitUnion_ge_of_not_degeneratesTo`.
3. **Rational-parametrization dimension upper bound**: Any subset `Z ⊆ AlgStruct K n` contained in the Zariski closure of a `d`-parameter rational family `rationalFamily num D` (`D ≠ 0`) has topological Krull dimension at most `d` (`topologicalKrullDim_le_of_subset_zariskiClosure_rationalFamily`).
4. **Concrete non-vacuity witnesses**: Exact derivation and orbit-closure Krull dimensions for the 3-dimensional Lie algebra `heisenbergLieStruct K` (`dim Der = 6`, `dim Ō = 3`) and the 3-dimensional Novikov algebra `nullFiliformNovikovStruct K` (`dim Der = 3`, `dim Ō = 6`).

**Main declarations**

- `AlgebraVariety.topologicalKrullDim_eq_iSup_irreducibleComponentsIn`, `AlgebraVariety.toPrimeSpectrumQuot`, `AlgebraVariety.closedsOrderIsoPrimeSpectrum`, `AlgebraVariety.irreducibleClosedsOrderIsoPrimeSpectrum`, `AlgebraVariety.topologicalKrullDim_eq_ringKrullDim`
- `AlgebraVariety.topologicalKrullDim_zariskiClosure_orbit`, `AlgebraVariety.topologicalKrullDim_zariskiClosure_orbit_add_finrank`, `AlgebraVariety.not_isRigidIn_of_lt_topologicalKrullDim`, `AlgebraVariety.topologicalKrullDim_zariskiClosure_orbitUnion_ge_of_not_degeneratesTo`
- `AlgebraVariety.rationalFamily`, `AlgebraVariety.topologicalKrullDim_zariskiClosure_rationalFamily_le`, `AlgebraVariety.topologicalKrullDim_le_of_subset_zariskiClosure_rationalFamily`, `AlgebraVariety.topologicalKrullDim_le_of_zariskiClosure_rationalFamily_eq`
- `AlgebraVariety.heisenbergLieStruct`, `AlgebraVariety.finrank_derivationLieAlgebra_heisenbergLieStruct`, `AlgebraVariety.topologicalKrullDim_zariskiClosure_orbit_heisenbergLieStruct`, `AlgebraVariety.finrank_derivationLieAlgebra_nullFiliformNovikovStruct`, `AlgebraVariety.topologicalKrullDim_zariskiClosure_orbit_nullFiliformNovikovStruct`

**Literature-linked results**

- *theorem, exact match* — Nullstellensatz order isomorphisms between Zariski closed/irreducible sets and PrimeSpectrum, plus rational algebra families. (5 declarations; Kraft 1984; Burde & Steinhoff 1999)
- *theorem, exact match* — Equality of topological and coordinate-ring Krull dimensions, dim O(A) + dim Der(A) = n², non-rigidity criterion, and dimension bound for rational families. (6 declarations; Kraft 1984; Burde & Steinhoff 1999)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*; [Kraft 1984](https://doi.org/10.1007/978-3-322-83813-1), *Geometrische Methoden in der Invariantentheorie*; [Burde & Steinhoff 1999](https://doi.org/10.1006/jabr.1998.7714), *Classification of Orbit Closures of 4-Dimensional Complex Lie Algebras*


### Multilinear Algebra Varieties, Matrix Congruence Orbits, and Filippov Cofactor Duality

`PaperLib.Algebra.AlgebraVariety.Multilinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AlgebraVariety/Multilinear.lean) · 91 public theorems · 28 definitions · 1,233 lines

Theory of finite-dimensional `m`-ary multilinear algebra varieties, matrix congruence degenerations, and Filippov cofactor duality between `n`-ary alternating algebras on `K^{n+1}` and `(n+1) × (n+1)` matrices:

1. **Matrix congruence orbits and Zariski degenerations (`namespace Matrix`)**: Square matrix congruence `Matrix.IsCongruent`, `Matrix.congruenceOrbit`, coordinate flattening `Matrix.uncurryLinearEquiv`, and Zariski orbit-closure degeneration `Matrix.CongruenceDegeneratesTo` with preorder properties, scalar-cone invariance over algebraically closed fields, degeneration to `0` over infinite fields, and the complex analytic limit criterion `Matrix.congruenceDegeneratesTo_of_tendsto`.
2. **`m`-ary multilinear algebra structures and varieties (`namespace AlgebraVariety`)**: Bundled `m`-ary algebra equivalences `MultilinearAlgEquiv`, structure constant tensors `MultilinearAlgStruct R m n`, canonical linear equivalence `multilinearAlgStructEquiv`, `GL_n(R)` conjugation action `multilinearConjAction`, orbit-isomorphism correspondence `multilinearIsomorphic_iff_nonempty_equiv`, Zariski degenerations `MultilinearDegeneratesTo`, and the `GL_n`-invariant Zariski-closed alternating subvariety `alternatingMultilinearVariety`.
3. **Filippov cofactor duality**: Canonical `R`-linear isomorphism `filippovMatrixEquiv` (`filippovMatrix` and `filippovFromMatrix`) identifying `n`-ary alternating algebra laws on `R^{n+1}` with `Matrix (Fin (n + 1)) (Fin (n + 1)) R`, twisted congruence equivariance `filippovMatrix_multilinearConjAction`, and equivalences between `n`-ary algebra isomorphism/degeneration and matrix congruence/congruence-degeneration over algebraically closed fields for `n ≠ 1`, together with `n = 3` witnesses and `n = 1` sharpness counterexamples.

**Main declarations**

- `Matrix.IsCongruent`, `Matrix.congruenceOrbit`, `Matrix.uncurryLinearEquiv`, `Matrix.CongruenceDegeneratesTo`, `Matrix.CongruenceDegeneratesTo.smul`, `Matrix.congruenceDegeneratesTo_zero`, `Matrix.congruenceDegeneratesTo_of_tendsto`
- `AlgebraVariety.MultilinearAlgEquiv`, `AlgebraVariety.MultilinearAlgStruct`, `AlgebraVariety.MultilinearAlgStruct.toMultilinearMap`, `AlgebraVariety.multilinearAlgStructEquiv`
- `AlgebraVariety.multilinearConjAction`, `AlgebraVariety.multilinearConjActionLinearEquiv`, `AlgebraVariety.multilinearOrbit`, `AlgebraVariety.MultilinearIsomorphic`, `AlgebraVariety.multilinearIsomorphic_iff_nonempty_equiv`, `AlgebraVariety.MultilinearDegeneratesTo`, `AlgebraVariety.multilinearDegeneratesTo_zero`
- `AlgebraVariety.alternatingMultilinearSubmodule`, `AlgebraVariety.alternatingMultilinearSubmoduleEquiv`, `AlgebraVariety.alternatingMultilinearVariety`, `AlgebraVariety.isZariskiClosed_alternatingMultilinearVariety`
- `AlgebraVariety.filippovMatrix`, `AlgebraVariety.filippovFromMatrix`, `AlgebraVariety.filippovMatrixEquiv`, `AlgebraVariety.filippovMatrix_multilinearConjAction`, `AlgebraVariety.multilinearIsomorphic_iff_isCongruent_filippovMatrix`, `AlgebraVariety.multilinearDegeneratesTo_iff_congruenceDegeneratesTo_filippovMatrix`

**Literature-linked results**

- *theorem, exact match* — Square matrix congruence orbits/degenerations, m-ary multilinear algebra varieties, and Filippov cofactor duality between n-ary alternating algebras on K^{n+1} and (n+1)×(n+1) matrices. (11 declarations; Filippov 1985; Bai, Guo & Sheng 2019)
- *theorem, exact match* — GL_{n+1} equivariance of Filippov's cofactor correspondence and exact equivalence between n-ary alternating algebra isomorphisms/degenerations and matrix congruence. (4 declarations; Filippov 1985; Bai, Guo & Sheng 2019)

**Sources**: [Kraft 1984](https://doi.org/10.1007/978-3-322-83813-1), *Geometrische Methoden in der Invariantentheorie*; [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Filippov 1985](https://doi.org/10.1007/bf00969110), *n-Lie algebras*; [Bai, Guo & Sheng 2019](https://doi.org/10.4310/atmp.2019.v23.n1.a2), *Bialgebras, the classical Yang–Baxter equation and Manin triples for 3-Lie algebras*


