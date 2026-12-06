# Rota Baxter Group

Area `PaperLib.Algebra.RotaBaxterGroup` of DeepMind's PaperLib: 1 modules, 132 public theorems, 41 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `GroupClass` | 132 | Typeclasses, Subgroups, Morphisms, and Quotients of Rota–Baxter Groups |

### Typeclasses, Subgroups, Morphisms, and Quotients of Rota–Baxter Groups

`PaperLib.Algebra.RotaBaxterGroup.GroupClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/RotaBaxterGroup/GroupClass.lean) · 132 public theorems · 41 definitions · 959 lines

This module develops the bundled typeclass, morphism, subgroup, quotient, and direct-product hierarchy for **Rota–Baxter groups of weight $1$** following Guo, Lang, and Sheng (*Adv. Math.* 387, 2021), building directly on `Group.IsRotaBaxterOp` and `RotaBaxterGroup`:

- **Abelian characterization** (`Group.isRotaBaxterOp_iff_isMulHom`, `Group.IsRotaBaxterOp.toMonoidHom`, `MonoidHom.isRotaBaxterOp`): on a commutative group, weight-$1$ Rota–Baxter operators coincide with group endomorphisms.
- **Typeclasses and wrappers** (`RotaBaxterGroup.GroupClass`, `RotaBaxterGroup.CommGroupClass`, `RotaBaxterGroup.ofGroupClass`, `RotaBaxterGroup.WithOp`, `RotaBaxterGroup.MultiplicativeOp`): typeclasses extending `Group` and `CommGroup`, canonical projection to `RotaBaxterGroup G`, a wrapper equipping any group with a verified Rota–Baxter operator, and an additive-to-multiplicative wrapper realizing any abelian group $(I, +)$ with an additive endomorphism $R_I : I \to+ I$ as a commutative Rota–Baxter group.
- **Subgroups, morphisms, isomorphisms, and automorphisms** (`RotaBaxterGroup.Subgroup`, `RotaBaxterGroup.Hom`, `RotaBaxterGroup.Equiv`, `RotaBaxterGroup.Aut`): complete lattice of Rota–Baxter subgroups, subtype and center constructions, morphisms and isomorphisms commuting with `rbOp`, kernels and ranges, `ofBijective`, and the automorphism group `RotaBaxterGroup.Aut G`.
- **Normal invariant quotients and products** (`Subgroup.IsRotaBaxterInvariant`, `QuotientGroup.instRotaBaxterGroupClass`, `QuotientGroup.mkRotaBaxterHom`, `QuotientGroup.liftRotaBaxterHom`, `Prod.instRotaBaxterGroupClass`, `Pi.instRotaBaxterGroupClass`): induced Rota–Baxter structures on coset quotients $G / N$ by normal $R$-invariant subgroups with universal factorization, and direct products.
- **Non-abelian endomorphism witness** (`RotaBaxterGroup.exists_mulHom_not_isRotaBaxterOp`): on `Equiv.Perm (Fin 3)`, the identity endomorphism is not a Rota–Baxter operator of weight $1$.

**Main declarations**

- `Group.isRotaBaxterOp_iff_isMulHom`, `Group.IsRotaBaxterOp.toMonoidHom`, `MonoidHom.isRotaBaxterOp`.
- `RotaBaxterGroup.GroupClass`, `RotaBaxterGroup.CommGroupClass`, `RotaBaxterGroup.rbOp`, `RotaBaxterGroup.ofGroupClass`, `RotaBaxterGroup.isRotaBaxterOp_rbOp`, `RotaBaxterGroup.rbOp_one`, `RotaBaxterGroup.rbOp_mul_rbOp`, `RotaBaxterGroup.rbOp_inv_conj`, `RotaBaxterGroup.rangeSubgroup`, `RotaBaxterGroup.rbOp_mul_of_commute`, `RotaBaxterGroup.rbOp_mul_of_mul_comm`, `RotaBaxterGroup.rbOpMonoidHom`, `RotaBaxterGroup.WithOp`, `RotaBaxterGroup.MultiplicativeOp`.
- `RotaBaxterGroup.Subgroup`, `RotaBaxterGroup.Subgroup.instCompleteLattice`, `RotaBaxterGroup.Subgroup.instGroupClassSubtype`, `RotaBaxterGroup.Subgroup.subtype`, `RotaBaxterGroup.Subgroup.center`, `RotaBaxterGroup.Hom`, `RotaBaxterGroup.Hom.ker`, `RotaBaxterGroup.Hom.range`, `RotaBaxterGroup.Equiv`, `RotaBaxterGroup.Equiv.ofBijective`, `RotaBaxterGroup.Aut`, `RotaBaxterGroup.Aut.toMulAut`.
- `Subgroup.IsRotaBaxterInvariant`, `QuotientGroup.instRotaBaxterGroupClass`, `QuotientGroup.mkRotaBaxterHom`, `QuotientGroup.liftRotaBaxterHom`, `Prod.instRotaBaxterGroupClass`, `Pi.instRotaBaxterGroupClass`, `RotaBaxterGroup.exists_mulHom_not_isRotaBaxterOp`.

**Literature-linked results**

- *theorem, exact match* — Bundled typeclasses GroupClass/CommGroupClass for weight-1 Rota–Baxter groups, abelian homomorphism characterization, Rota–Baxter subgroups, morphisms, quotients, and direct products. (132 declarations; Guo, Lang & Sheng 2021; Bardakov & Gubarev 2022; Guo 2012)

**Sources**: [Guo 2012](https://openalex.org/W584090173), *An Introduction to Rota-Baxter Algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Guo, Lang & Sheng 2021](https://doi.org/10.1016/j.aim.2021.107834), *Integration and geometrization of Rota–Baxter Lie algebras*; [Bardakov & Gubarev 2022](https://doi.org/10.1016/j.jalgebra.2021.12.036), *Rota–Baxter groups, skew left braces, and the Yang–Baxter equation*


