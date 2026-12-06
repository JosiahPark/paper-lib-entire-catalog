# Fermionic Fock

Area `PaperLib.LinearAlgebra.FermionicFock` of DeepMind's PaperLib: 1 modules, 63 public theorems, 16 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 63 | Finite-Mode Fermionic Fock Space on the Exterior Algebra |

### Finite-Mode Fermionic Fock Space on the Exterior Algebra

`PaperLib.LinearAlgebra.FermionicFock.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/FermionicFock/Basic.lean) · 63 public theorems · 16 definitions · 996 lines

This module formalizes finite-mode fermionic Fock space canonically as `ExteriorAlgebra R (I → R)` (algebraically over any `[CommRing R]`) and `ExteriorAlgebra ℂ (I → ℂ)` (as a complex Hilbert space in `scoped[FermionicFock]`).

**Main declarations**

- **Fock vacuum, creation, annihilation, transfer, and number operators**: `ExteriorAlgebra.fockVacuum`, `ExteriorAlgebra.createOp`, `ExteriorAlgebra.annihOp`, `ExteriorAlgebra.transferOp`, `ExteriorAlgebra.numberOp`, `ExteriorAlgebra.totalNumberOp`.
- **Canonical anticommutation relations (CAR) and quadratic commutators**: `ExteriorAlgebra.createOp_mul_createOp_add`, `ExteriorAlgebra.createOp_sq`, `ExteriorAlgebra.annihOp_mul_annihOp_add`, `ExteriorAlgebra.annihOp_sq`, `ExteriorAlgebra.createOp_mul_annihOp_add`, `ExteriorAlgebra.annihOp_mul_createOp_add`, `ExteriorAlgebra.annihOp_fockVacuum`, `ExteriorAlgebra.numberOp_basis`, `ExteriorAlgebra.totalNumberOp_basis`, `ExteriorAlgebra.createOp_basis_of_mem`, `ExteriorAlgebra.annihOp_basis_of_notMem`, `ExteriorAlgebra.createOp_basis_of_notMem`, `ExteriorAlgebra.annihOp_basis_of_mem`, `ExteriorAlgebra.commutator_transferOp`, `ExteriorAlgebra.commutator_numberOp_transferOp`, `ExteriorAlgebra.commute_numberOp`, `ExteriorAlgebra.numberOp_mul_self`, `ExteriorAlgebra.commute_totalNumberOp_transferOp`, `ExteriorAlgebra.commutator_apply_eq_zero_of_eigenvector`.
- **Complex Hilbert space structure and adjointness (`scoped[FermionicFock]`)**: `ExteriorAlgebra.fockInnerCore`, `ExteriorAlgebra.fockOrthonormalBasis`, `ExteriorAlgebra.finiteDimensional_exteriorAlgebra_pi`, `ExteriorAlgebra.finrank_exteriorAlgebra_pi`, `ExteriorAlgebra.inner_createOp_left`, `ExteriorAlgebra.inner_annihOp_left`, `ExteriorAlgebra.adjoint_createOp`, `ExteriorAlgebra.adjoint_annihOp`, `ExteriorAlgebra.adjoint_transferOp`, `ExteriorAlgebra.isSymmetric_numberOp`, `ExteriorAlgebra.isSelfAdjoint_numberOp`, `ExteriorAlgebra.isSymmetric_totalNumberOp`, `ExteriorAlgebra.isSelfAdjoint_totalNumberOp`, `ExteriorAlgebra.inner_adjoint_mul_self_eq_norm_sq`, `ExteriorAlgebra.inner_eq_zero_of_eigenvector_ne`.
- **Second quantization of linear and unitary mode transformations**: `ExteriorAlgebra.secondQuantAlgHom`, `ExteriorAlgebra.secondQuantAlgHom_createOp`, `ExteriorAlgebra.secondQuantGLRep`, `ExteriorAlgebra.secondQuantGLRep_mul_createOp_mul_inv`, `ExteriorAlgebra.secondQuantGLRep_mul_annihOp_mul_inv`, `ExteriorAlgebra.secondQuantUnitaryRep`, `ExteriorAlgebra.blockGL`, `ExteriorAlgebra.blockUnitary`, `ExteriorAlgebra.commute_secondQuantGLRep_blockGL_sum_transferOp`, `ExteriorAlgebra.commute_secondQuantUnitaryRep_blockGL_sum_transferOp`.
- **Concrete non-vacuity witness on `Fin 2`**: `ExteriorAlgebra.fockWitnessFinTwo`.

**Sources**: [Bratteli & Robinson 1997](https://doi.org/10.1007/978-3-662-03444-6), *Operator Algebras and Quantum Statistical Mechanics*; [Sárosi & Lévay 2014](https://doi.org/10.1088/1751-8113/47/11/115304), *Entanglement in fermionic Fock space*


