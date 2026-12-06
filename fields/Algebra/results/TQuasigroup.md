# T Quasigroup

Area `PaperLib.Algebra.TQuasigroup` of DeepMind's PaperLib: 1 modules, 66 public theorems, 18 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 66 | Left/Right Quasigroups, Birkhoff Equational Quasigroups, Medial Magmas, and T-Quasigroups |

### Left/Right Quasigroups, Birkhoff Equational Quasigroups, Medial Magmas, and T-Quasigroups

`PaperLib.Algebra.TQuasigroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TQuasigroup/Basic.lean) · 66 public theorems · 18 definitions · 879 lines

Foundational theory of left and right quasigroups, Birkhoff's six equational quasigroup identities, medial and idempotent magmas/quasigroups, diagonal-division characterizations of left and right identity elements, affine operations and T-quasigroups over abelian groups, the Toyoda--Bruck mediality criterion, loop associativity of T-quasigroups, and `[Nontrivial]` separating witnesses.

**Main declarations**

- `AddEquiv.toAddEnd`, `AddEquiv.iterate_eq_end_pow`, `AddEquiv.toAddEnd_mul_symm`, `AddEquiv.symm_mul_toAddEnd`, `AddEquiv.iterate_comm_of_comm`, `AddEquiv.symm_comm_of_comm`: helper lemmas bridging additive automorphism iterations and `AddMonoid.End` powers.
- `Quasigroup.IsLeftQuasigroup`, `Quasigroup.IsRightQuasigroup`, `Quasigroup.isLeftQuasigroup`, `Quasigroup.isRightQuasigroup`, `Quasigroup.ofLeftRight`: left/right quasigroups and equivalence with `Quasigroup`.
- `Quasigroup.IsBirkhoffEquational`, `Quasigroup.isBirkhoffEquational`, `Quasigroup.ofBirkhoff`: Birkhoff's six equational quasigroup identities and equivalence with `Quasigroup`.
- `Quasigroup.IsMedial`, `Quasigroup.isMedial_prod`, `Quasigroup.IsIdempotent`, `Quasigroup.isIdempotent_prod`: mediality, idempotence, and preservation under direct products.
- `Quasigroup.hasLeftIdentity_iff_rdiv_diag_const`, `Quasigroup.hasRightIdentity_iff_ldiv_diag_const`, `Quasigroup.hasIdentity_iff_diag_const`: diagonal-division characterizations of left, right, and two-sided identity elements.
- `Quasigroup.IsAffineOp`, `Quasigroup.IsTQuasigroup`, `Quasigroup.ofIsAffineOp`, `Quasigroup.ofIsTQuasigroup`, `Quasigroup.isAffineOp_isMedial_iff`, `Quasigroup.isAffineOp_isIdempotent_iff`, `Quasigroup.isTQuasigroup_mul_assoc_of_hasIdentity`, `Quasigroup.isTQuasigroup_mul_assoc_of_loop`: affine operations, unbundled T-quasigroups, mediality, idempotence, and associativity of T-quasigroups with a two-sided identity.
- `TQuasigroup`, `TQuasigroup.of`, `TQuasigroup.equiv`, `TQuasigroup.card_tQuasigroup`, `TQuasigroup.instQuasigroup`, `TQuasigroup.isTQuasigroup_tQuasigroup`, `TQuasigroup.isMedial_tQuasigroup_iff`, `TQuasigroup.isMedial_tQuasigroup_iff_end`, `TQuasigroup.isIdempotent_tQuasigroup_iff`: bundled T-quasigroup carrier over an abelian group, its quasigroup structure, mediality criteria, and idempotence characterization.
- `TQuasigroup.exists_nontrivial_medial_tQuasigroup`, `TQuasigroup.exists_nontrivial_rightIdentity_not_leftIdentity`, `TQuasigroup.exists_nontrivial_nonMedial_tQuasigroup`, `TQuasigroup.exists_nontrivial_isIdempotent_tQuasigroup`, `Quasigroup.not_isTQuasigroup_commLoop6`: nontrivial separating witnesses.

**Sources**: [Pflugfelder 1990](https://openalex.org/W1574042277), *Quasigroups and Loops: Introduction*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Toyoda 1941](https://doi.org/10.3792/pia/1195578751), *On axioms of linear functions*


