# Signed Matroid

Area `PaperLib.Combinatorics.SignedMatroid` of DeepMind's PaperLib: 4 modules, 232 public theorems, 32 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Binary` | 3 | Binary Oriented Matroids and Orthogonality Inner-Sum Characterization |
| `MatroidLemmas` | 18 | Minor Circuit Duality, Minty Tripartition, and Finitary Binary Matroids |
| `Orientation` | 53 | Matroid Orientations, Orthogonal Dual Signatures, Minty's Colored Lemma, and Minors |
| `SignedSet` | 158 | Signed Sets, Sign Algebra, Orthogonality, Inner Products, and Signatures |

### Binary Oriented Matroids and Orthogonality Inner-Sum Characterization

`PaperLib.Combinatorics.SignedMatroid.Binary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedMatroid/Binary.lean) · 3 public theorems · 3 definitions · 706 lines

This module proves the binary inner-product orthogonality characterization for finitary oriented matroids: a finitary oriented matroid `(M, O)` is binary if and only if `C.innerSum D = 0` for every signed circuit `C ∈ O.circuits` and every signed cocircuit `D ∈ O.cocircuits`. It also provides positive and negative concrete witnesses on `unif 2 3` (`U_{2,3}`) and `unif 2 4` (`U_{2,4}`), exhibiting orthogonal pairs on `unif 2 4` with nonzero inner sum.

**Main declarations**

- `Matroid.Orientation.innerSum_eq_zero_of_isBinary`: in any binary oriented matroid `(M, O)`, every `C ∈ O.circuits` and `D ∈ O.cocircuits` satisfy `C.innerSum D = 0`.
- `Matroid.Orientation.isBinary_iff_forall_innerSum_eq_zero`: `M.IsBinary` holds if and only if `C.innerSum D = 0` for all `C ∈ O.circuits` and `D ∈ O.cocircuits`.
- `Matroid.unifTwoFourOrientation`: explicit alternating orientation of `unif 2 4` ($U_{2,4}$).
- `Matroid.Orientation.exists_benchmark_isBinary_and_not_isBinary_innerSum`: combined concrete witness separating `unif 2 3` (all circuit–cocircuit inner sums vanish) from `unif 2 4` (orthogonal circuit–cocircuit pair with nonzero inner sum).

**Sources**: [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Bland & Las Vergnas 1978](https://doi.org/10.1016/0095-8956(78)90080-1), *Orientability of matroids*; [Folkman & Lawrence 1978](https://doi.org/10.1016/0095-8956(78)90039-4), *Oriented matroids*


### Minor Circuit Duality, Minty Tripartition, and Finitary Binary Matroids

`PaperLib.Combinatorics.SignedMatroid.MatroidLemmas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedMatroid/MatroidLemmas.lean) · 18 public theorems · 0 definitions · 690 lines

This module establishes foundational circuit–cocircuit duality results for arbitrary (possibly infinite) matroids `M : Matroid α`, together with Duchamp's intersection-parity characterization and symmetric-difference decomposition of finitary binary matroids:

**Main declarations**

- `Matroid.IsCircuit.exists_isCircuit_sdiff_eq_of_contract`, `Matroid.IsCircuit.exists_subset_contract_isCircuit`, `Matroid.contract_isCircuit_iff_minimal`, `Matroid.delete_isCocircuit_iff_minimal`, `Matroid.IsCocircuit.exists_isCocircuit_sdiff_eq_of_delete`, `Matroid.IsCocircuit.exists_subset_delete_isCocircuit`, `Matroid.restrict_isCocircuit_iff_minimal`, `Matroid.restrict_inter_ground_isCocircuit_iff_minimal`, `Matroid.IsCocircuit.exists_isCocircuit_inter_eq_of_restrict`, `Matroid.IsCocircuit.exists_subset_restrict_isCocircuit`: minor circuit and cocircuit characterizations under contraction, deletion, and restriction.
- `Matroid.exists_isCircuit_or_exists_isCocircuit_of_partition`, `Matroid.not_exists_isCircuit_and_isCocircuit_of_disjoint`: Minty's painting / football-field tripartition theorem and disjoint exclusivity.
- `Matroid.isCocircuit_iff_minimal_inter_ne_singleton`, `Matroid.IsCocircuit.exists_isCircuit_inter_eq_pair`: circuit-intersection characterization of cocircuits and two-point circuit–cocircuit meeting.
- `Matroid.isBinary_iff_forall_isCircuit_isCocircuit_even_of_finitary`, `Matroid.IsBinary.exists_disjoint_isCircuit_union_eq_symmDiff`: Duchamp's parity characterization of finitary binary matroids and finite disjoint circuit decompositions of symmetric differences of circuits.
- `Matroid.isBinary_unif_two_three`, `Matroid.exists_isBinary_and_not_isBinary_unif`: concrete uniform-matroid examples (`unif 2 3` is binary while `unif 2 4` is not).

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; [Bland & Las Vergnas 1978](https://doi.org/10.1016/0095-8956(78)90080-1), *Orientability of matroids*; [Folkman & Lawrence 1978](https://doi.org/10.1016/0095-8956(78)90039-4), *Oriented matroids*


### Matroid Orientations, Orthogonal Dual Signatures, Minty's Colored Lemma, and Minors

`PaperLib.Combinatorics.SignedMatroid.Orientation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedMatroid/Orientation.lean) · 53 public theorems · 11 definitions · 1,431 lines

This module formalizes circuit-elimination orientations (`Matroid.Orientation`) of matroids in the sense of Bland–Las Vergnas and Hochstättler–Kaspar, establishes uniqueness and existence of the orthogonal cocircuit signature `O.cocircuits` for finitary matroids, proves Minty's colored painting lemma and the finite Farkas lemma, derives the converse constructor `Matroid.Orientation.ofOrthogonalSignatures` and duality `Matroid.Orientation.dual`, and defines oriented deletion, contraction, and restriction minors.

**Main declarations**

- `Matroid.SatisfiesCircuitElimination`, `Matroid.Orientation`, `Matroid.Orientation.reorient`: signed circuit elimination and circuit-signature orientations of `M : Matroid α`, together with reorientation invariance.
- `Matroid.eq_or_eq_neg_of_forall_orthogonal_isSignature`, `Matroid.signature_cocircuits_unique`, `Matroid.Orientation.cocircuits`, `Matroid.Orientation.isSignature_cocircuits`: uniqueness and finitary existence of the orthogonal cocircuit signature `O.cocircuits`.
- `Matroid.exists_isCircuit_or_isCocircuit_colored_of_orthogonal`, `Matroid.not_exists_isCircuit_and_isCocircuit_colored_of_orthogonal`, `Matroid.satisfiesCircuitElimination_of_orthogonal`, `Matroid.Orientation.ofOrthogonalSignatures`, `Matroid.Orientation.dual`: Minty's colored painting lemma for orthogonal signatures, the converse orientation constructor, and dual orientations.
- `Matroid.Orientation.not_exists_isPositive_circuit_and_cocircuit`, `Matroid.Orientation.exists_isPositive_circuit_iff_not_exists_isPositive_cocircuit_of_finite`, `Matroid.Orientation.exists_isPositive_circuit_xor_cocircuit_of_finite`: exclusivity and the finite oriented-matroid Farkas lemma.
- `Matroid.Orientation.delete`, `Matroid.Orientation.contract`, `Matroid.Orientation.restrict`: oriented minors under deletion, contraction, and restriction with exact circuit and cocircuit characterizations.
- `Matroid.Orientation.freeOn`, `Matroid.unifTwoThreeOrientation`: concrete orientation and Farkas witnesses on `freeOn` and `unif 2 3`.

**Sources**: [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Bland & Las Vergnas 1978](https://doi.org/10.1016/0095-8956(78)90080-1), *Orientability of matroids*; [Folkman & Lawrence 1978](https://doi.org/10.1016/0095-8956(78)90039-4), *Oriented matroids*; [Zaslavsky 1991](https://doi.org/10.1016/0095-8956(91)90005-5), *Biased graphs. II. The three matroids*


### Signed Sets, Sign Algebra, Orthogonality, Inner Products, and Signatures

`PaperLib.Combinatorics.SignedMatroid.SignedSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedMatroid/SignedSet.lean) · 158 public theorems · 18 definitions · 1,192 lines

This module defines signed sets `Matroid.SignedSet α` as disjoint pairs of positive and negative subsets of a ground type `α` (equivalent to `{-1, 0, 1}`-valued functions on `α`), together with their negation, restriction, difference, disjoint union, reorientation, sign predicates (`IsPositive`, `IsNegative`, `IsDirected`, `IsBalanced`), orthogonality, integer inner product, and set-family signatures (`IsSignature`).

**Main declarations**

- `Matroid.SignedSet`: structure of disjoint positive and negative subsets `pos`, `neg : Set α`.
- `Matroid.SignedSet.supp`, `Matroid.SignedSet.instZero`, `Matroid.SignedSet.instNeg`, `Matroid.SignedSet.instInvolutiveNeg`, `Matroid.SignedSet.apply`, `Matroid.SignedSet.instCoeFun`: support, zero/negation algebra, and `ℤ`-valued evaluation.
- `Matroid.SignedSet.posOf`, `Matroid.SignedSet.negOf`, `Matroid.SignedSet.restrict`, `Matroid.SignedSet.sdiff`, `Matroid.SignedSet.disjUnion`, `Matroid.SignedSet.reorient`: constructors and operations on signed sets.
- `Matroid.SignedSet.IsPositive`, `Matroid.SignedSet.IsNegative`, `Matroid.SignedSet.IsDirected`, `Matroid.SignedSet.IsBalanced`: sign-pattern predicates and cardinal balance (`#X.pos = #X.neg`).
- `Matroid.SignedSet.Orthogonal`, `Matroid.SignedSet.orthogonal_iff_exists_same_and_opp`, `Matroid.SignedSet.orthogonal_pair_iff`: oriented-matroid orthogonality and its sign-agreement / two-point characterizations.
- `Matroid.SignedSet.innerSum`, `Matroid.SignedSet.innerSum_eq_sum_toFinset`, `Matroid.SignedSet.even_ncard_inter_of_innerSum_eq_zero`, `Matroid.SignedSet.orthogonal_of_innerSum_eq_zero`, `Matroid.SignedSet.innerSum_eq_zero_iff_ncard_eq_of_isPositive`: finitely supported integer inner product and parity/orthogonality consequences.
- `Matroid.SignedSet.IsSignature`, `Matroid.SignedSet.IsSignature.reorient`, `Matroid.SignedSet.isSignature_reorient_iff`: signatures of families of nonempty sets and reorientation invariance.

**Sources**: [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Folkman & Lawrence 1978](https://doi.org/10.1016/0095-8956(78)90039-4), *Oriented matroids*; [Bland & Las Vergnas 1978](https://doi.org/10.1016/0095-8956(78)90080-1), *Orientability of matroids*


