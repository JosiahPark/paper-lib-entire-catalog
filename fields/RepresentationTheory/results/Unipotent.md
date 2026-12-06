# Unipotent

Area `PaperLib.RepresentationTheory.Unipotent` of DeepMind's PaperLib: 2 modules, 89 public theorems, 12 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 43 | Unipotent Representations, Functorial Closure, and Spectral Invariants |
| `Trigonalizable` | 46 | Trigonalizable Representations and Unipotence of the Commutator Subgroup |

### Unipotent Representations, Functorial Closure, and Spectral Invariants

`PaperLib.RepresentationTheory.Unipotent.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Unipotent/Basic.lean) · 43 public theorems · 4 definitions · 892 lines

This module develops the domain-agnostic representation theory of unipotent monoid and group representations across semirings, rings, commutative rings, and fields:

1. **Core unipotency predicate (`Representation.IsUnipotent`)**: $\rho(g) - 1$ is nilpotent for every $g \in G$, matching `LinearMap.GeneralLinearGroup.IsUnipotent` on `ρ.asGroupHom g`.
2. **Restriction, transport, subrepresentations, quotients, and extensions**: pullback along monoid homomorphisms, transport across `IntertwiningMap`s and `Representation.Equiv`, and short-exact closure (`isUnipotent_iff_subrepresentation_and_quotient`).
3. **Monoidal, contragredient, `linHom`, and base-change closure**: products, finite external direct sums, tensor products, contragredients (with field reflection), conjugation `linHom`, and scalar extension with faithfully flat descent (`isUnipotent_baseChange_iff`).
4. **Spectral, character, `charpoly`, and rigidity**: maximal generalized $1$-eigenspace, eigenvalue-$1$ rigidity, reduced finite-free `charpoly` $(X - 1)^d$, determinant $1$, trace/character rank formulas, rank-one triviality, and Kolchin irreducible/semisimple rigidity.
5. **Non-vacuity and sharpness witnesses**: the infinite-order shear `intShearRep` on $R \times R$ and the coordinate swap `zmodTwoSwapRep` of `Multiplicative (ZMod 2)`.

**Main declarations**

- `Representation.IsUnipotent`, `Representation.isUnipotent_iff`, `Representation.IsUnipotent.isNilpotent_sub_one`, `Representation.isUnipotent_iff_forall_asGroupHom`.
- `Representation.IsUnipotent.comp`, `Representation.isUnipotent_comp_surjective_iff`, `Representation.IntertwiningMap.isUnipotent_of_injective`, `Representation.IntertwiningMap.isUnipotent_of_surjective`, `Representation.Equiv.isUnipotent_iff`, `Representation.IsUnipotent.subrepresentation`, `Representation.IsUnipotent.quotient`, `Representation.isUnipotent_of_subrepresentation_of_quotient`, `Representation.isUnipotent_iff_subrepresentation_and_quotient`.
- `Representation.isUnipotent_prod_iff`, `Representation.isUnipotent_directSum_iff`, `Representation.IsUnipotent.tprod`, `Representation.IsUnipotent.dual`, `Representation.isUnipotent_dual_iff`, `Representation.IsUnipotent.linHom`, `Representation.IsUnipotent.baseChange`, `Representation.isUnipotent_baseChange_iff`.
- `Representation.IsUnipotent.maxGenEigenspace_one_eq_top`, `Representation.IsUnipotent.eigenvalue_eq_one`, `Representation.isUnipotent_iff_forall_charpoly_eq`, `Representation.IsUnipotent.det_apply`, `Representation.IsUnipotent.trace_apply`, `Representation.IsUnipotent.character_apply`, `Representation.IsUnipotent.eq_trivial_of_finrank_eq_one`, `Representation.IsIrreducible.eq_trivial_of_isUnipotent`, `Representation.IsIrreducible.finrank_eq_one_of_isUnipotent`, `Representation.isSemisimpleRepresentation_iff_eq_trivial_of_isUnipotent`.
- `Representation.intShearRep`, `Representation.intShearRep_ne_trivial`, `Representation.trace_intShearRep_apply`, `Representation.not_isSemisimpleRepresentation_intShearRep`, `Representation.zmodTwoSwapRep`, `Representation.isUnipotent_zmodTwoSwapRep_iff`, `Representation.not_isUnipotent_zmodTwoSwapRep`, `Representation.exists_isUnipotent_and_ne_trivial`, `Representation.exists_not_isUnipotent`.

**Literature-linked results**

- *theorem, exact match* — Closure of unipotent representations under subrepresentations, quotients, direct sums, tensor products, duals, and extensions; characteristic-p p-group unipotency; and Kolchin's nonzero fixed-vector theorem. (59 declarations; Kolchin 1948; Borel 1991; Humphreys 1975; Waterhouse 1979)

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Kolchin 1948](https://doi.org/10.2307/1969111), *Algebraic Matric Groups and the Picard-Vessiot Theory of Homogeneous Linear Ordinary Differential Equations*


### Trigonalizable Representations and Unipotence of the Commutator Subgroup

`PaperLib.RepresentationTheory.Unipotent.Trigonalizable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Unipotent/Trigonalizable.lean) · 46 public theorems · 8 definitions · 702 lines

This module develops trigonalizable linear representations over commutative rings and algebraically closed fields, relating simultaneous upper-triangularization to diagonal character projections and the unipotency, nilpotency, and solvability of the commutator subgroup:

1. **Trigonalizable representations**: `Representation.IsTrigonalizable` characterizes `K`-linear representations admitting a `Fin n`-indexed `K`-basis in which every `ρ g` is upper triangular, with functoriality, `Equiv` invariance, and the bridge from unipotent representations.
2. **Diagonal characters and derived unipotency**: in an upper-triangular basis `b`, diagonal entries form characters `Representation.trigonalDiagChar` and `Representation.trigonalDiagHom` whose kernel acts upper-unitriangularly (`(ρ g - 1) ^ n = 0`) and contains `commutator G`.
3. **Faithful solvability and derived nilpotency**: restricting to `(trigonalDiagHom ρ b hb).ker` into `TauCeti.upperUnitriangularGroup (Fin n) K` shows that faithful trigonalizable groups are solvable with `Group.nilpotencyClass (commutator G) ≤ n - 1`.
4. **Derived-subgroup equivalence over algebraically closed fields**: over `[IsAlgClosed K]`, a finite-dimensional group representation is trigonalizable iff `commutator G` acts unipotently.
5. **Sharpness witnesses**: `Representation.zmodTwoSignRat` (trigonalizable, non-unipotent), `Representation.zmodFourQuarterTurn` (abelian, non-trigonalizable over `ℚ`), and `Representation.standardGL (Fin 2) K` (non-trigonalizable over every field `K`).

**Main declarations**

- `Representation.IsTrigonalizable`: simultaneous upper-triangularizability in a `Fin n`-basis, with `isTrigonalizable_trivial`, `IsTrigonalizable.comp`, `isTrigonalizable_comp_surjective_iff`, `Equiv.isTrigonalizable_iff`, and `isTrigonalizable_of_forall_isNilpotent_sub_one`.
- `Representation.trigonalDiagChar`, `Representation.trigonalDiagHom`, `Representation.kerTrigonalDiagToUpperUnitriangular`: diagonal characters, unitriangular kernel, commutator unipotency (`IsTrigonalizable.isNilpotent_sub_one_commutator`), derived nilpotency (`isNilpotent_commutator_of_injective_of_isTrigonalizable`), and solvability (`isSolvable_of_injective_of_isTrigonalizable`).
- `Representation.isTrigonalizable_iff_commutator_isUnipotent`, `Representation.isTrigonalizable_tfae`, `Representation.isTrigonalizable_of_isMulCommutative`: derived-subgroup characterization and abelian Lie--Kolchin theorem over `[IsAlgClosed K]`.
- `Representation.zmodTwoSignRat`, `Representation.zmodFourQuarterTurn`, `Representation.standardGL`: sharpness and separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Simultaneous upper-triangularization characterization, unipotency of the commutator subgroup image on trigonalizable representations, faithful nilpotency/solvability corollaries, and Kolchin trigonalizability of unipotent representations. (46 declarations; Kolchin 1948; Borel 1991; Humphreys 1975; Bourbaki 1998)

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1–3*; [Kolchin 1948](https://doi.org/10.2307/1969111), *Algebraic Matric Groups and the Picard-Vessiot Theory of Homogeneous Linear Ordinary Differential Equations*


