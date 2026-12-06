# Deligne Lusztig

Area `PaperLib.RepresentationTheory.DeligneLusztig` of DeepMind's PaperLib: 2 modules, 127 public theorems, 7 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArtinIndMonomialInterop/ArtinMonomialBridge` | 52 | Artin Cyclic Character Sums, Frobenius–Mackey Adjunctions, and Monomial Induction |
| `ChevalleyFrobTorusInterop/ChevalleyFrobeniusRootSubgroupTorusBridge` | 75 | Chevalley Frobenius, Root-Subgroup, and Torus Bridge |

### Artin Cyclic Character Sums, Frobenius–Mackey Adjunctions, and Monomial Induction

`PaperLib.RepresentationTheory.DeligneLusztig.ArtinIndMonomialInterop.ArtinMonomialBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/DeligneLusztig/ArtinIndMonomialInterop/ArtinMonomialBridge.lean) · 52 public theorems · 4 definitions · 1,344 lines

This module bridges Artin's cyclic character-sum invariant `FDRep.subgroupCharacterSum` and Frobenius–Mackey adjunctions for finite-dimensional representations (`FDRep.resIndFDRepHomEquiv`, `FDRep.indResFDRepHomEquiv`) with the theory of monomial representations, kernel normal cores, and coinduced carriers (`FDRep.IsMonomial`, `FDRep.indFDRepEquivCoind`).

**Main declarations**

- `subgroupCharacterSum_indFDRep_invariants`: for `[Field k] [Group G] [Finite G]` with `[Invertible (Nat.card G : k)]`, `(TauCeti.indFDRep A).subgroupCharacterSum ⊤` equals `(Nat.card G : k) * Module.finrank k (Representation.invariants A.ρ)`.
- `subgroupCharacterSum_indFDRep_mackey_invariants` and `subgroupCharacterSum_indFDRep_ofLinearCharacter_mackey`: Mackey double-coset decompositions of character sums over finite subgroups `C ≤ G` (division-free for linear characters).
- `coindIntertwiningEquivOfResHom`, `coindIntertwiningEquivOfIndHom`, and `indFDRepEquivCoind_frobeniusHom_compat`: Frobenius–coinduction compatibility in `FDRep` via `FDRep.resIndFDRepHomEquiv` and `FDRep.indFDRepEquivCoind`, accompanied by exact pointwise `Rep`-level evaluation laws (`rep_indCoindIso_resIndAdjunction_homEquiv_apply` and friends).
- `ker_ind_normalCore_linearChar_simp`, `isNormal_map_of_isCyclic_of_normal`, and `simple_and_injective_indFDRep_ofLinearCharacter_of_isCyclic_normal_iff`: normal-core kernel formulas and faithfulness-plus-irreducibility criteria for monomial induced representations.
- `nonempty_iso_indFDRep_of_mackey_invariants_eq_cyclic`, `nonempty_iso_indFDRep_ofLinearCharacter_iff_cyclic_count`, and `isMonomial_congr_of_subgroupCharacterSum_eq_cyclic`: rational cyclic-character determination and transfer of monomiality and kernels over `ℚ`.
- `s3_rational_monomial_artin_witness` and `frobenius_coind_compat_dihedral_witness`: concrete non-vacuity and sharpness witnesses on `Equiv.Perm (Fin 3)` and `DihedralGroup 4`.

**Literature-linked results**

- *theorem, exact match* — Frobenius-reciprocity invariant equivalence for induced FDRep modules and coinduced intertwining bridges. (4 declarations; Serre 1977; Curtis & Reiner 1981)
- *theorem, exact match* — Mackey decomposition of subgroup character sums, Artin cyclic-subgroup determination of induced and monomial representations, and kernel normal-core identity. (5 declarations; Serre 1977; Curtis & Reiner 1981)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*; [Carter 1993](https://openalex.org/W1602350096), *Finite Groups of Lie Type: Conjugacy Classes and Complex Characters*


### Chevalley Frobenius, Root-Subgroup, and Torus Bridge

`PaperLib.RepresentationTheory.DeligneLusztig.ChevalleyFrobTorusInterop.ChevalleyFrobeniusRootSubgroupTorusBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/DeligneLusztig/ChevalleyFrobTorusInterop/ChevalleyFrobeniusRootSubgroupTorusBridge.lean) · 75 public theorems · 3 definitions · 1,385 lines

This module establishes the scheme-theoretic and point-level Frobenius bridge between a `TauCeti.DynkinType.ChevalleyDatum`, its all-root subgroup morphisms, its split torus, and the centralizer kernel of the root-to-toral parametrization, proved entirely under standard Lean axioms.

**Main results**

- **Root-toral & scheme-point equivariance**: `chevalleyFrobenius_rootToral_intertwine_simp`, `chevalleyFrobenius_torus_comp_powEnd`, scheme-valued equivariance for `D.rootSubgroup γ`, `chevalleyRootSubgroupToToral`, `D.torus`, `AdditiveGroup.frobeniusHom`, `SplitTorus.powEnd`, and `powRingHom`, and simple-root scheme extensionality (`chevalleyFrobenius_rootSubgroup_scheme_hom_ext`).
- **Frobenius fixed subgroups**: `chevalleyFrobeniusFixedSubgroup`, iterated fixed-locus, entrywise, and quotient-point (`iterateFrobeniusPoints`) characterizations, exact identification with `frobeniusFixedSubring A p k`-points, divisibility/gcd laws, and root-torus closure.
- **Chevalley structural compatibility**: coroots, Steinberg Weyl elements, `simpleReflectionTorusParameter`, `borelSubgroup`, `weylSubgroup`, and Gauss factorization.
- **Lang–Steinberg & Artin–Schreier**: cocycle coset equivalence, Artin–Schreier root formulas (including invertible-`2` cocycle rigidity), and torus Lang–Steinberg surjectivity via `D.isCharacterMap_frobenius`.
- **Root-to-toral character kernel & witnesses**: `chevalleyRootToToral_characterKernel_exact`, `t.scChevalleyDatum ht` specialization, scheme commutation detection, Frobenius stability, and non-degenerate positive/negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Frobenius-fixed rational points G^F and Lang-Steinberg quotient identification for Chevalley group tori. (2 declarations; Deligne & Lusztig 1976; Carter 1993)
- *theorem, exact match* — Frobenius equivariance on root subgroups and tori, Lang-Steinberg surjectivity t ↦ t^{-1} F(t) on algebraically closed tori, and exact characterization of the root-to-toral centralizer kernel. (5 declarations; Deligne & Lusztig 1976; Carter 1993)

**Sources**: [Carter 1993](https://openalex.org/W1602350096), *Finite Groups of Lie Type: Conjugacy Classes and Complex Characters*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Deligne & Lusztig 1976](https://doi.org/10.2307/1971021), *Representations of Reductive Groups Over Finite Fields*


