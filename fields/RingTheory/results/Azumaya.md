# Azumaya

Area `PaperLib.RingTheory.Azumaya` of DeepMind's PaperLib: 2 modules, 103 public theorems, 32 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Progenerator` | 37 | Progenerators, Trace Ideals, Endomorphism Azumaya Algebras, and Morita Equivalence |
| `Separable` | 66 | Associative Separable Algebras, Enveloping Idempotents, and Permanence |

### Progenerators, Trace Ideals, Endomorphism Azumaya Algebras, and Morita Equivalence

`PaperLib.RingTheory.Azumaya.Progenerator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Azumaya/Progenerator.lean) · 37 public theorems · 16 definitions · 930 lines

A left module `P` over a semiring `R` is a **progenerator** (`Module.IsProgenerator R P`) when it is finitely generated, projective, and a categorical generator (`TauCeti.Module.IsGenerator R P`). Over a commutative ring `R`, finitely generated projective modules are progenerators if and only if they are faithful, faithfully flat, or have nontrivial maximal-residue or prime-stalk fibers. For any progenerator `P` over a commutative semiring `R`, `Module.End R P` is a central Azumaya `R`-algebra, and over a commutative ring `R`, `P ⊗[R] ·` and `P →ₗ[Module.End R P] ·` establish an explicit `R`-linear Morita equivalence between `R` and `Module.End R P`.

**Main declarations**

- `Module.IsProgenerator`, `Module.isProgenerator_iff`, `Module.IsProgenerator.of_linearEquiv`, `LinearEquiv.isProgenerator_iff`, `Module.IsProgenerator.self`, `Module.IsProgenerator.of_free`, `Module.IsProgenerator.of_free_nontrivial`, `Module.IsProgenerator.pi_fin`, `Module.IsProgenerator.prod_left`, `Module.IsProgenerator.prod_right`, `Module.IsProgenerator.of_invertible`, `Module.IsProgenerator.tensorProduct`, `Module.IsProgenerator.dual`, `Module.IsProgenerator.baseChange`, `IsAzumaya.isProgenerator`, `IsAzumaya.faithfullyFlat`.
- `Module.traceIdeal`, `Module.traceIdeal_eq_range_contractLeft`, `Module.mem_traceIdeal_iff_exists_contractLeft`, `Module.isGenerator_iff_traceIdeal_eq_top`.
- `Module.isProgenerator_tfae`, `Module.isProgenerator_iff_faithfulSMul`, `Module.isProgenerator_iff_faithfullyFlat`.
- `Module.endTensorEndAlgEquiv`, `Module.mulLeftRight_end_bijective`, `Algebra.IsCentral.moduleEnd_of_isGenerator`, `Algebra.IsCentral.moduleEnd_of_isProgenerator`, `IsAzumaya.moduleEnd_of_isProgenerator`, `IsAzumaya.moduleEnd`.
- `Module.toHomTensor`, `Module.homTensorEquiv`, `MoritaEquivalence.moduleEnd`, `IsMoritaEquivalent.moduleEnd`.
- `Prod.instModuleProd`, `Module.exists_nontrivial_isProgenerator_not_free`, `Module.exists_nontrivial_finite_projective_not_isProgenerator`, `Module.traceIdeal_int_rat`, `Module.not_isGenerator_int_rat`.

**Literature-linked results**

- *theorem, exact match* — Proves equivalence of progenerator, faithful, and faithfully flat for finitely generated projective modules over commutative rings, proves the enveloping multiplication map for End_R(P) is bijective, and constructs non-free progenerator and non-progenerator projective witnesses. (8 declarations; DeMeyer & Ingraham 1971)

**Sources**: [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras Over Commutative Rings*; [Bass 1968](https://openalex.org/W582494080), *Algebraic K-theory*; [Auslander & Goldman 1960](https://doi.org/10.1090/s0002-9947-1960-0121392-6), *The Brauer Group of a Commutative Ring*


### Associative Separable Algebras, Enveloping Idempotents, and Permanence

`PaperLib.RingTheory.Azumaya.Separable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Azumaya/Separable.lean) · 66 public theorems · 16 definitions · 1,052 lines

Auslander--Goldman separability for associative algebras over commutative semirings and rings on top of `TauCeti.envelopingMul` and `TauCeti.RelativeOneForms`: enveloping separability idempotents, the five-way projective / relative-one-form / inner-derivation equivalence and degree-one Hochschild cocycle triviality, Casimir center retraction and Maschke relative projectivity, the commutative bridge, functorial permanence, matrix non-uniqueness, and non-separability witnesses.

**Main declarations**

- `Algebra.mulOpLinear`, `Algebra.IsEnvelopingSeparabilityIdempotent`, `Algebra.IsAssociativeSeparable`, `Algebra.envelopingSeparabilityIdempotent`, `Algebra.envelopingMulSection`, `Algebra.tfae_isAssociativeSeparable`, `Algebra.IsAssociativeSeparable.exists_inner_bimoduleDerivation`, `Algebra.IsAssociativeSeparable.hochschildBimoduleCoboundary_one_eq_zero_iff`
- `Algebra.IsEnvelopingSeparabilityIdempotent.centerRetraction`, `Algebra.centerRetraction`, `Algebra.tensorSMul`, `Algebra.tensorSMulSection`, `Algebra.IsAssociativeSeparable.projective_of_projective_base`
- `Algebra.isAssociativeSeparable_iff_isSeparableAlgebra`, `Algebra.IsAssociativeSeparable.matrix`, `Matrix.envelopingSeparabilityIdempotent`, `Matrix.envelopingSeparabilityIdempotent_zero_ne_one`, `Algebra.isAssociativeSeparable_mulOpposite_iff`, `AlgEquiv.isAssociativeSeparable_iff`, `Algebra.IsAssociativeSeparable.trans`, `Algebra.not_isEnvelopingSeparabilityIdempotent_zero`, `Algebra.not_isAssociativeSeparable_polynomial`, `Algebra.not_isAssociativeSeparable_trivSqZeroExt`

**Literature-linked results**

- *theorem, exact match* — Proves that every bimodule derivation of a separable algebra is inner (H¹ = 0), establishes the five-way TFAE characterization of associative separability, relative projectivity, compatibility with commutative separability, separability of matrix algebras, transitivity/quotient permanence, and non-separability of polynomial and dual-number rings. (10 declarations; DeMeyer & Ingraham 1971)

**Sources**: [Auslander & Goldman 1960](https://doi.org/10.1090/s0002-9947-1960-0121392-6), *The Brauer Group of a Commutative Ring*; [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras Over Commutative Rings*


