# Reflection

Area `PaperLib.LinearAlgebra.Reflection` of DeepMind's PaperLib: 3 modules, 215 public theorems, 38 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ADERootWeightLatticeInterop/RootWeightDiscriminant` | 38 | Type `A` and Type `D` Root, Weight, and Discriminant Lattice Bridges |
| `AffineWeylChevalleyInterop/AffineWeylTypeACartanChevalleyWeightBridge` | 64 | Type-A Affine Weyl Reflection, Cartan Pairing, and Chevalley Weight Bridges |
| `HyperplaneChambers/ReflectionRootChambers` | 113 | Finite Euclidean Reflection Systems, Weyl Chambers, and Word Length |

### Type `A` and Type `D` Root, Weight, and Discriminant Lattice Bridges

`PaperLib.LinearAlgebra.Reflection.ADERootWeightLatticeInterop.RootWeightDiscriminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Reflection/ADERootWeightLatticeInterop/RootWeightDiscriminant.lean) · 38 public theorems · 10 definitions · 1,130 lines

This module unifies three classical realizations of simply-laced root and weight lattices across `TauCeti` and `PaperLib`:

1. **Type `Aₙ` Gram-matrix and Euclidean zero-sum models**: embeds the rational Gram-matrix root lattice `TauCeti.IntegralLattice.typeARootLattice n` isometrically into `EuclideanSpace.zeroSumHyperplane (n + 1)` onto the canonical Euclidean root lattice `Euclidean.rootLatticeA n` via `Euclidean.rootLatticeASimpleRoot`, proves `Submodule.IsEvenRootLattice` for every rank `n : ℕ`, and constructs the explicit `ℤ`-linear isometry `typeATwoCarrierEquiv` identifying `typeARootLattice 2` with `Submodule.typeATwoRootLattice`.
2. **Type `Dₙ` checkerboard lattice, norm-`2` root count, and `D₃ ≅ A₃`**: embeds the rational checkerboard lattice `TauCeti.IntegralLattice.checkerboardLattice n` isometrically into `EuclideanSpace ℝ (Fin n)`, proves `Submodule.IsEvenRootLattice` for every `n ≥ 2` alongside a sharp rank-`1` negative witness, bridges the Conway–Sloane vector representative pairing to the Euclidean embedding, constructs the accidental root-lattice isometry `D₃ ≅ A₃` and its induced discriminant quadratic-module isometry, and establishes the universal norm-`2` representation number formula `2 n (n - 1)` for all `n : ℕ`.
3. **Root-pairing weight lattices, Kronecker duality, and connection indices**: bridges the abstract root-system connection index `[Λ_W : Λ_R] = |det C(b)|` to the quotient-group cardinality, couples fundamental-weight / simple-coroot Kronecker duality with the integral weight-lattice basis expansion, constructs all `n` explicit dual-lattice fundamental weight vectors in `typeARootLattice n`, and identifies the rational root-system connection indices of types `Aₙ` (`n ≥ 1`) and `Dₙ` (`n ≥ 4`) with the discriminant-group cardinalities `n + 1` and `4`.

**Main declarations**

- `LinearAlgebra.ADERootWeightLatticeInterop.inner_rootLatticeASimpleRoot`, `LinearAlgebra.ADERootWeightLatticeInterop.norm_sq_rootLatticeASimpleRoot`: Cartan-matrix Gram identities for `Euclidean.rootLatticeASimpleRoot`.
- `LinearAlgebra.ADERootWeightLatticeInterop.typeARealEmbed`, `LinearAlgebra.ADERootWeightLatticeInterop.map_typeARealEmbed_typeARootLattice`, `LinearAlgebra.ADERootWeightLatticeInterop.typeARootLattice_isEvenRootLattice`: isometric embedding of `typeARootLattice n` onto `Euclidean.rootLatticeA n` and its even root lattice structure.
- `LinearAlgebra.ADERootWeightLatticeInterop.typeATwoCarrierEquiv`, `LinearAlgebra.ADERootWeightLatticeInterop.typeATwo_carrierEquiv_isometry`, `LinearAlgebra.ADERootWeightLatticeInterop.typeATwo_carrierEquiv_norm_sq`: `ℤ`-linear isometry identifying `typeARootLattice 2` with `Submodule.typeATwoRootLattice`.
- `LinearAlgebra.ADERootWeightLatticeInterop.checkerboardRealEmbed`, `LinearAlgebra.ADERootWeightLatticeInterop.checkerboardRealSubmodule`, `LinearAlgebra.ADERootWeightLatticeInterop.checkerboardRealSubmodule_isEvenRootLattice`, `LinearAlgebra.ADERootWeightLatticeInterop.not_isEvenRootLattice_checkerboardRealSubmodule_one`, `LinearAlgebra.ADERootWeightLatticeInterop.inner_checkerboardRealEmbed_checkerboardVector`: Euclidean embedding of `checkerboardLattice n`, sharp even root lattice threshold `n ≥ 2`, and Euclidean pairing with the Conway–Sloane vector representative.
- `LinearAlgebra.ADERootWeightLatticeInterop.typeDThreeToTypeAThreeEquiv`, `LinearAlgebra.ADERootWeightLatticeInterop.typeDThreeIsometryTypeAThree`, `LinearAlgebra.ADERootWeightLatticeInterop.typeDThree_isometric_typeAThree`, `LinearAlgebra.ADERootWeightLatticeInterop.typeDThreeDiscriminantQuadraticIsometry`, `LinearAlgebra.ADERootWeightLatticeInterop.checkerboardLattice_representationNumber_two`, `LinearAlgebra.ADERootWeightLatticeInterop.checkerboardLattice_isEven_normTwoRoots`: accidental isometry `D₃ ≅ A₃`, induced discriminant quadratic-module isometry, and norm-`2` root count `2 n (n - 1)` for all `n : ℕ`.
- `LinearAlgebra.ADERootWeightLatticeInterop.rootSublattice_le_weightLattice_cartanIndex`, `LinearAlgebra.ADERootWeightLatticeInterop.fundamentalWeight_simpleRoot_kronecker`, `LinearAlgebra.ADERootWeightLatticeInterop.typeAFundamentalWeightBasisVec`, `LinearAlgebra.ADERootWeightLatticeInterop.typeA_connectionIndex_eq_discriminantCard`, `LinearAlgebra.ADERootWeightLatticeInterop.typeD_connectionIndex_eq_discriminantCard`: weight-lattice quotient-cardinality connection index, Kronecker duality with integral weight expansion, explicit type `Aₙ` fundamental weight basis vectors, and connection-index / discriminant-group identifications.

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*


### Type-A Affine Weyl Reflection, Cartan Pairing, and Chevalley Weight Bridges

`PaperLib.LinearAlgebra.Reflection.AffineWeylChevalleyInterop.AffineWeylTypeACartanChevalleyWeightBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Reflection/AffineWeylChevalleyInterop/AffineWeylTypeACartanChevalleyWeightBridge.lean) · 64 public theorems · 5 definitions · 1,399 lines

Interoperability between `AffineWeyl` type-$\mathbf{A}_n^{(1)}$ reflection actions on $\mathbb{R}^{n+1}$ (`AffineWeyl.reflA`, `AffineWeyl.AffineWeylGroupA`, `AffineWeyl.affineCartanA`), exact rational Cartan inverses (`AlgebraicGeometry.invCartanA`), `TauCeti`'s pinned type-$A_n$ Chevalley data (`TauCeti.DynkinType.ChevalleyDatum`), simply connected root data, rational alcove geometry, and the type-$A_n$ root lattice (`TauCeti.IntegralLattice.typeARootLattice`).

**Public declarations** (extracted from source; the module docstring lists none)

`affineVecRotate`, `affineVecRotate_def`, `affineVecRotate_apply`, `affineVecRotate_symm_apply`, `affineVecRotate_inv_apply`, `affineVecRotate_iterate_succ`, `affineVecRotate_pow_succ`, `affineVecRotate_orderOf_dvd`, `affineWeyl_reflA_cycNext_conj`, `affineWeyl_reflA_cycNext_conj_apply`, `affineWeyl_reflA_comp_cycPrev`, `affineWeyl_reflA_comp_cycNext`, `affineWeyl_reflA_cycNext_conj_const`, `affineWeyl_reflA_cycNext_conj_const_apply`, `affineWeylRotateA`, `affineWeylRotateA_genA`, `affineWeylRotateA_symm_genA`, `affineWeylRotateA_actionA`, `affineWeylRotateA_actionA_apply`, `affineWeylRotateA_actionA_const`, `affineWeylRotateA_iterate_succ`, `affineWeylRotateA_pow_succ`, `affineWeylRotateA_orderOf_dvd`, `affineWeyl_reflA_cycNext_braid_compat`, `affineWeyl_reflA_cycNext_comm_compat`, `affineCartanPairingA`, `affineCartanPairingA_def`, `affineCartanPairingA_apply`, `affineCartanPairingA_cycNext`, `affineCartanPairingA_reflA_eq_self_iff`, `affineCartanPairingA_reflA_apply`, `affineCartanPairingA_reflA_self`, `affineCartanPairingA_sum_zero`, `affineCartanPairingA_last_eq_neg_sum`, `chevalleyWeightToAffineVec`, `chevalleyWeightToAffineVec_def`, `chevalleyWeightToAffineVec_apply_castSucc`, `chevalleyWeightToAffineVec_apply_last`, `chevalleyWeightToAffineVec_affineCartanPairingA_castSucc`, `affineWeyl_reflA_castSucc_pairing_chevalleyWeight` …

**Sources**: [Kac 1990](https://doi.org/10.1017/cbo9780511626234), *Infinite-Dimensional Lie Algebras*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*


### Finite Euclidean Reflection Systems, Weyl Chambers, and Word Length

`PaperLib.LinearAlgebra.Reflection.HyperplaneChambers.ReflectionRootChambers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Reflection/HyperplaneChambers/ReflectionRootChambers.lean) · 113 public theorems · 23 definitions · 1,399 lines

Flags: 1 formalization caveat

This module develops the general theory of finite Euclidean reflection systems in a real inner product space `E` under standard Lean axioms, covering both crystallographic root systems and non-crystallographic finite reflection groups such as the dihedral systems `I_2(m)`.

**Main Declarations**

- `LinearAlgebra.JordanIBNReflection.rootReflection`: orthogonal reflection across `(ℝ ∙ α)ᗮ`.
- `LinearAlgebra.JordanIBNReflection.IsFiniteReflectionSystem` and `LinearAlgebra.JordanIBNReflection.FiniteReflectionSystem`: finite reduced reflection systems as subtypes of `Finset E`, with reflection group `reflectionGroup`.
- `LinearAlgebra.JordanIBNReflection.FiniteReflectionSystem.IsRegular`, `exists_isRegular`, `posRoots`, `weylChamber`, `simpleRoots`: regular vectors, positive root systems, open convex Weyl chambers, and indecomposable simple roots (obtuse angles, linear independence, uniqueness, and equivariance).
- `LinearAlgebra.JordanIBNReflection.simpleRoots_generate_reflectionGroup`: transitivity of the simple reflection group on positive systems and generation of `reflectionGroup`.
- `LinearAlgebra.JordanIBNReflection.FiniteReflectionSystem.separatedPositiveRoots`, `reflectionLength`, `deletion_condition`, `LinearAlgebra.JordanIBNReflection.length_eq_separatedPositiveRoots_card`, `existsUnique_reflectionGroup_posRoots_eq`, `longestElement`: inversion sets, deletion condition, word-length identity, simple transitivity on Weyl chambers, and longest element `w_0`.
- `LinearAlgebra.JordanIBNReflection.dihedralSystem`, `typeASystem`, `typeBSystem`: explicit families and concrete rank-two witnesses `I_2(5)`, `A_2`, and `B_2`.

**Sources**: [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Kane 2001](https://doi.org/10.1007/978-1-4757-3542-0), *Reflection Groups and Invariant Theory*; [Grove & Benson 1985](https://doi.org/10.1007/978-1-4757-1869-0), *Finite Reflection Groups*


