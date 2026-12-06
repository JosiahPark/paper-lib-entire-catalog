# Tensor Coalgebra

Area `PaperLib.LinearAlgebra.TensorCoalgebra` of DeepMind's PaperLib: 8 modules, 274 public theorems, 46 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `InfinitesimalCoderiv/Coderivation` | 14 | Sweedler Concatenation Lift and Classification of `(f, g)`-Coderivations |
| `InfinitesimalCoderiv/Infinitesimal` | 25 | Infinitesimal Bialgebra Rigidity and the Eulerian Idempotent on Tensor Words |
| `PrimitiveHopf/Bialgebra` | 21 | Cocommutative Primitive Bialgebra and Hopf Algebra on `TensorAlgebra` |
| `PrimitiveHopf/CauchySeries` | 23 | Graded Cauchy Series Algebra and Convolution Isomorphism |
| `PrimitiveHopf/DualPairing` | 20 | Tensor-Power Dual Pairing and Graded Dual Pairing `T_R(M^*) → (T^c_R(M))^*` |
| `ShuffleHopf` | 45 | The Commutative Shuffle Bialgebra and Shuffle Hopf Algebra |
| `Subcoalgebra` | 77 | Functorial Tensor-Coalgebra Maps, Primitives, Group-Like Rigidity, and Subcoalgebras |
| `ZinbielShuffle` | 49 | Free Zinbiel Half-Shuffles, Shuffle Multiplication, and Word-Reversal Antipode |

### Sweedler Concatenation Lift and Classification of `(f, g)`-Coderivations

`PaperLib.LinearAlgebra.TensorCoalgebra.InfinitesimalCoderiv.Coderivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorCoalgebra/InfinitesimalCoderiv/Coderivation.lean) · 14 public theorems · 4 definitions · 525 lines

This module constructs the universal Sweedler concatenation `(f, g)`-coderivation lift `TauCeti.TensorWords.coderivAlongLift` along coalgebra homomorphisms `f, g : C →ₗc[K] TauCeti.TensorWords K M`, proves unconditionally that it produces an `(f, g)`-coderivation whose single-letter projection recovers the input linear map, establishes the `K`-linear classification equivalence `TauCeti.TensorWords.coderivationAlongEquiv` over conilpotent coaugmented `K`-coalgebras `C`, and exhibits a nonzero example over `ℤ`.

**Main declarations**

- `TauCeti.TensorWords.coderivAlongLift`, `TauCeti.TensorWords.coderivAlongLift_def`, `TauCeti.TensorWords.toConv_coderivAlongLift`, `TauCeti.TensorWords.Repr.coderivAlongLift_apply`: Sweedler concatenation `(f, g)`-coderivation lift in the convolution ring and explicit Sweedler evaluation formula.
- `TauCeti.TensorWords.isCoderivationAlong_coderivAlongLift`, `TauCeti.TensorWords.counit_comp_coderivAlongLift`, `TauCeti.TensorWords.counit_coderivAlongLift_apply`, `TauCeti.TensorWords.letter_comp_reducedProjection_comp_coderivAlongLift`, `TauCeti.TensorWords.letter_reducedProjection_coderivAlongLift_apply`: unconditional `(f, g)`-coderivation property, counit vanishing, and single-letter projection section.
- `TauCeti.TensorWords.IsCoderivationAlong.eq_zero_of_letter_comp_reducedProjection_eq_zero`, `TauCeti.TensorWords.IsCoderivationAlong.eq_coderivAlongLift`, `TauCeti.TensorWords.coderivationAlongEquiv`, `TauCeti.TensorWords.coderivationAlongEquiv_def`, `TauCeti.TensorWords.coderivationAlongEquiv_apply`, `TauCeti.TensorWords.coderivationAlongEquiv_symm_apply`: rigidity and `K`-linear classification of `(f, g)`-coderivations over conilpotent coaugmented coalgebras.
- `TauCeti.TensorWords.exists_coderivAlongLift_ne_zero_int`: nonzero example on `C = ℤ`.

**Sources**: [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Loday & Ronco 2006](https://doi.org/10.1515/crelle.2006.025), *On the structure of cofree Hopf algebras*


### Infinitesimal Bialgebra Rigidity and the Eulerian Idempotent on Tensor Words

`PaperLib.LinearAlgebra.TensorCoalgebra.InfinitesimalCoderiv.Infinitesimal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorCoalgebra/InfinitesimalCoderiv/Infinitesimal.lean) · 25 public theorems · 4 definitions · 617 lines

This module develops Loday–Ronco unital and connected non-unital infinitesimal bialgebra structures connecting concatenation and deconcatenation on `TauCeti.TensorWords` and `TauCeti.ReducedTensorWords`, identifies Quillen's primitive filtration on `TauCeti.ReducedTensorWords` with the bounded tensor-length filtration, and specializes the Loday–Ronco Eulerian idempotent onto single letters with a `[Nontrivial]` witness over `ℤ`.

**Main declarations**

- `TauCeti.TensorWords.bilinear_ext`, `TauCeti.TensorWords.counit_mul`, `TauCeti.TensorWords.reducedInclusion_ofLetter_mul`, `TauCeti.TensorWords.deconcatenation_reducedInclusion_ofLetter`, `TauCeti.TensorWords.letter_reducedProjection_mul_ofLetter_mul`, `TauCeti.TensorWords.eq_reducedInclusion_ofLetter_of_isSkewPrimitiveElem`: concatenation, counit, single-letter insertion, and `(1, 1)`-skew-primitive identities on `TauCeti.TensorWords`.
- `TauCeti.TensorWords.instGRingTensorPower`, `TauCeti.TensorWords.deconcatenation_mul`, `TauCeti.TensorWords.isUnitalInfinitesimalBialgebra_deconcatenation`: graded concatenation ring and Loday–Ronco unital infinitesimal bialgebra structure on `TauCeti.TensorWords`.
- `TauCeti.ReducedTensorWords.instMul`, `TauCeti.ReducedTensorWords.mul_def`, `TauCeti.ReducedTensorWords.instNonUnitalRing`, `TauCeti.ReducedTensorWords.instIsScalarTower`, `TauCeti.ReducedTensorWords.instSMulCommClass`, `TauCeti.ReducedTensorWords.reducedInclusion_mul`, `TauCeti.ReducedTensorWords.reducedConcatNonUnitalAlgHom`, `TauCeti.ReducedTensorWords.of_tprod_mul_of_tprod`, `TauCeti.ReducedTensorWords.deconcatenation_mul`, `TauCeti.ReducedTensorWords.isNonUnitalInfinitesimalBialgebra_deconcatenation`: reduced concatenation non-unital ring and Loday–Ronco non-unital infinitesimal bialgebra structure on `TauCeti.ReducedTensorWords`.
- `TauCeti.ReducedTensorWords.primFiltration_deconcatenation`, `TauCeti.ReducedTensorWords.isConnectedCoalgebra_deconcatenation`, `TauCeti.ReducedTensorWords.eulerianIdempotent`, `TauCeti.ReducedTensorWords.eulerianIdempotent_comp_self`, `TauCeti.ReducedTensorWords.isIdempotentElem_eulerianIdempotent`, `TauCeti.ReducedTensorWords.eulerianIdempotent_ofLetter`, `TauCeti.ReducedTensorWords.range_eulerianIdempotent_eq_range_ofLetter`, `TauCeti.ReducedTensorWords.eulerianIdempotent_mul_eq_zero`, `TauCeti.ReducedTensorWords.exists_eulerianIdempotent_witness_int`: Quillen's primitive filtration, connectedness, Eulerian primitive retraction, and product annihilation.

**Sources**: [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Loday & Ronco 2006](https://doi.org/10.1515/crelle.2006.025), *On the structure of cofree Hopf algebras*


### Cocommutative Primitive Bialgebra and Hopf Algebra on `TensorAlgebra`

`PaperLib.LinearAlgebra.TensorCoalgebra.PrimitiveHopf.Bialgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorCoalgebra/PrimitiveHopf/Bialgebra.lean) · 21 public theorems · 2 definitions · 324 lines

Given a commutative semiring `R` and `R`-modules `M` and `N`, this module constructs the cocommutative primitive bialgebra and Hopf algebra structures on `TensorAlgebra R M`:

- Over `[CommSemiring R] [AddCommMonoid M] [Module R M]`, `TensorAlgebra.instBialgebra` equips `TensorAlgebra R M` with the cocommutative (`TensorAlgebra.instIsCocomm`) primitive bialgebra structure sending `ι R x` to `ι R x ⊗ₜ 1 + 1 ⊗ₜ ι R x` with counit `algebraMapInv`; every generator `ι R x` is primitive (`TensorAlgebra.isPrimitiveElem_ι`), and linear maps and equivalences lift functorially to `TensorAlgebra.mapBialgHom` and `TensorAlgebra.mapBialgEquiv`.
- Over `[CommRing R] [AddCommGroup M] [Module R M]`, `TensorAlgebra.instHopfAlgebra` upgrades `TensorAlgebra R M` to a cocommutative Hopf algebra with antipode `TensorAlgebra.antipode`. Concrete integer witnesses on `TensorAlgebra ℤ (Fin 2 → ℤ)` verify non-commutativity and nontriviality of `HopfAlgebra.antipode`.

**Main declarations**

- `TensorAlgebra.instBialgebra`, `TensorAlgebra.comul_ι`, `TensorAlgebra.counit_ι`, `TensorAlgebra.counitAlgHom_eq`, `TensorAlgebra.counit_eq_algebraMapInv`, `TensorAlgebra.isPrimitiveElem_ι`, `TensorAlgebra.instIsCocomm`: cocommutative primitive bialgebra structure on `TensorAlgebra R M`.
- `TensorAlgebra.mapBialgHom`, `TensorAlgebra.mapBialgEquiv`: functorial bialgebra homomorphisms and equivalences on tensor algebras.
- `TensorAlgebra.instHopfAlgebra`, `TensorAlgebra.hopfAlgebraAntipode_eq`, `TensorAlgebra.exists_mul_ne_comm_and_hopfAntipode_ne_self_int`: Hopf algebra structure on `TensorAlgebra R M` with signed word-reversal antipode and integer non-commutativity witness.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Milnor & Moore 1965](https://doi.org/10.2307/1970615), *On the Structure of Hopf Algebras*


### Graded Cauchy Series Algebra and Convolution Isomorphism

`PaperLib.LinearAlgebra.TensorCoalgebra.PrimitiveHopf.CauchySeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorCoalgebra/PrimitiveHopf/CauchySeries.lean) · 23 public theorems · 3 definitions · 412 lines

Given a commutative semiring `R`, an `R`-module `M`, and an `R`-algebra `A`, this module constructs the graded Cauchy series algebra `TensorWords.CauchySeries R M A` and identifies it canonically with the convolution algebra `WithConv (TauCeti.TensorWords R M →ₗ[R] A)` of the coaugmented deconcatenation tensor coalgebra:

- `TensorWords.CauchySeries R M A` bundles graded families `∀ n : ℕ, TauCeti.TensorPower R n M →ₗ[R] A` with graded Cauchy multiplication along `TauCeti.TensorPower.splitAt` and scalar unit in degree `0`.
- `TensorWords.convToCauchyLinearEquiv` and `TensorWords.convAlgEquivCauchySeries` establish the canonical `R`-algebra isomorphism `WithConv (TauCeti.TensorWords R M →ₗ[R] A) ≃ₐ[R] TensorWords.CauchySeries R M A`.

**Main declarations**

- `TensorWords.CauchySeries`, `TensorWords.CauchySeries.instSemiring`, `TensorWords.CauchySeries.instRing`, `TensorWords.CauchySeries.instAlgebra`: graded Cauchy series carrier and semiring/ring/algebra structures.
- `TensorWords.convToCauchyLinearEquiv`, `TensorWords.convAlgEquivCauchySeries`: canonical `R`-linear and `R`-algebra equivalences with the convolution algebra of `TauCeti.TensorWords R M`.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*


### Tensor-Power Dual Pairing and Graded Dual Pairing `T_R(M^*) → (T^c_R(M))^*`

`PaperLib.LinearAlgebra.TensorCoalgebra.PrimitiveHopf.DualPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorCoalgebra/PrimitiveHopf/DualPairing.lean) · 20 public theorems · 2 definitions · 576 lines

Given a commutative semiring `R` and an `R`-module `M`, this module establishes bijectivity and field injectivity of the degree-`n` tensor-power dual pairing `TensorPower.pairingDual`, and assembles it across all tensor degrees into the canonical graded dual pairing `R`-algebra homomorphism from `TensorAlgebra R (Module.Dual R M)` into the convolution dual `WithConv (Module.Dual R (TauCeti.TensorWords R M))`:

- `TensorPower.pairingDual_bijective` proves bijectivity of `TensorPower.pairingDual R M n` for finite projective `R`-modules via `PiTensorProduct.piTensorHomMap_bijective`.
- Over any field `K`, `TensorPower.pairingDual_injective_of_field` establishes injectivity on arbitrary vector spaces without finiteness hypotheses via finite-codimension coannihilator quotients.
- `TauCeti.TensorWords.dualPairingLinearMap` and `TauCeti.TensorWords.dualPairingAlgHom` assemble `TensorPower.pairingDual` across all tensor degrees into an `R`-algebra homomorphism intertwining concatenation with deconcatenation convolution and evaluating at `1` via the primitive counit, with injectivity for finite projective modules (`TauCeti.TensorWords.dualPairingAlgHom_injective_of_projective_of_finite`) and over arbitrary fields (`TauCeti.TensorWords.dualPairingAlgHom_injective_of_field`).

**Main declarations**

- `TensorPower.pairingDual_map_dualMap`, `TensorPower.pairingDual_bijective`, `TensorPower.pairingDual_injective_of_field`: naturality, finite-projective bijectivity, and arbitrary-dimension field injectivity of `TensorPower.pairingDual`.
- `TauCeti.TensorWords.dualPairingLinearMap`, `TauCeti.TensorWords.dualPairingAlgHom`, `TauCeti.TensorWords.dualPairingLinearMap_apply_one`, `TauCeti.TensorWords.dualPairingAlgHom_apply_one`: graded dual pairing linear map and `R`-algebra homomorphism into the convolution dual of `TensorWords R M`.
- `TauCeti.TensorWords.dualPairingAlgHom_injective_of_projective_of_finite`, `TauCeti.TensorWords.dualPairingAlgHom_injective_of_field`, `TauCeti.TensorWords.exists_dualPairingAlgHom_mul_ne_comm`, `TauCeti.TensorWords.exists_dualPairingAlgHom_mul_ne_comm_int`: injectivity and non-commutativity theorems.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*


### The Commutative Shuffle Bialgebra and Shuffle Hopf Algebra

`PaperLib.LinearAlgebra.TensorCoalgebra.ShuffleHopf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorCoalgebra/ShuffleHopf.lean) · 45 public theorems · 6 definitions · 957 lines

This module introduces the type synonym `TauCeti.ShuffleTensorWords R M` ($T^{\mathrm{sh}}_R(M)$) for `TauCeti.TensorWords R M` equipped with the unital shuffle product `TensorWords.shuffleMul`, establishes its commutative $R$-semiring, $R$-algebra, deconcatenation $R$-coalgebra, and commutative $R$-bialgebra structures together with functorial bialgebra morphisms over any commutative semiring $R$, and over any commutative ring $R$ proves shuffle multiplicativity and two-sided convolution cancellation of the signed word-reversal antipode, registering the commutative $R$-Hopf algebra instance and involutive $R$-algebra automorphism on `ShuffleTensorWords R M`.

**Main declarations**

- `TauCeti.ShuffleTensorWords`, `TauCeti.ShuffleTensorWords.toShuffle`: the shuffle tensor-word carrier $T^{\mathrm{sh}}_R(M)$ and its canonical $R$-linear isomorphism from `TensorWords R M`.
- `TauCeti.ShuffleTensorWords.instCommSemiring`, `TauCeti.ShuffleTensorWords.instCommRing`, `TauCeti.ShuffleTensorWords.instAlgebra`, `TauCeti.ShuffleTensorWords.instCoalgebra`, `TauCeti.ShuffleTensorWords.instBialgebra`, `TauCeti.ShuffleTensorWords.mapBialgHom`: commutative shuffle $R$-bialgebra structure and functorial bialgebra homomorphisms $T^{\mathrm{sh}}_R(f)$.
- `TauCeti.ShuffleTensorWords.antipode`, `TauCeti.ShuffleTensorWords.antipode_mul`, `TauCeti.TensorWords.antipode_shuffleMul`, `TauCeti.TensorWords.sum_antipode_shuffleMul_deconcatenation`, `TauCeti.TensorWords.sum_shuffleMul_antipode_deconcatenation`: transported signed word-reversal antipode, shuffle multiplicativity, and two-sided convolution cancellation laws.
- `TauCeti.ShuffleTensorWords.instHopfAlgebra`, `TauCeti.ShuffleTensorWords.hopfAlgebra_antipode_eq`, `TauCeti.ShuffleTensorWords.antipodeAlgEquiv`: commutative $R$-Hopf algebra instance on `ShuffleTensorWords R M` and its involutive $R$-algebra automorphism.

**Sources**: [Reutenauer 1993](https://doi.org/10.1093/oso/9780198536796.001.0001), *Free Lie Algebras*; [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Ree 1958](https://doi.org/10.2307/1970243), *Lie Elements and an Algebra Associated With Shuffles*


### Functorial Tensor-Coalgebra Maps, Primitives, Group-Like Rigidity, and Subcoalgebras

`PaperLib.LinearAlgebra.TensorCoalgebra.Subcoalgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorCoalgebra/Subcoalgebra.lean) · 77 public theorems · 14 definitions · 976 lines

This module develops functoriality, `(1, 1)`-skew-primitive and group-like classifications, and bounded-length and cocommutative symmetric tensor subcoalgebras for `TauCeti.ReducedTensorWords` and `TauCeti.TensorWords`.

**Main declarations**

- `TauCeti.TensorWords.instCoaugmented`, `TauCeti.TensorWords.mapCoalgHom`, `TauCeti.ReducedTensorWords.mapEquiv`, `TauCeti.TensorWords.mapCoalgEquiv`, `TauCeti.TensorWords.ofLetter`, `TauCeti.TensorWords.letter`, `TauCeti.TensorWords.skewPrimitive_one_eq_range_ofLetter`, `TauCeti.TensorWords.primitiveEquiv`.
- `TensorPower.projective`, `TauCeti.TensorWords.isGroupLikeElem_iff_eq_one`, `TauCeti.TensorWords.dualNumberEpsGroupLikeWitness`.
- `TauCeti.TensorWords.filtration`, `TauCeti.TensorWords.filtrationSubcoalgebra`, `TauCeti.TensorWords.symmetricSubmodule`, `TauCeti.TensorWords.comm_comul_of_mem_symmetricSubmodule`, `TauCeti.TensorWords.symmetricSubcoalgebra`, `TauCeti.TensorWords.nonSymmetricFinTwoWitness`.

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Milnor & Moore 1965](https://doi.org/10.2307/1970615), *On the Structure of Hopf Algebras*


### Free Zinbiel Half-Shuffles, Shuffle Multiplication, and Word-Reversal Antipode

`PaperLib.LinearAlgebra.TensorCoalgebra.ZinbielShuffle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TensorCoalgebra/ZinbielShuffle.lean) · 49 public theorems · 11 definitions · 1,003 lines

This module constructs Loday's recursive left half-shuffle Zinbiel operation on reduced tensor words `TauCeti.ReducedTensorWords R M` and the unital shuffle multiplication on full tensor words `TauCeti.TensorWords R M`, proves the universal property of `ReducedTensorWords R M` as the free Zinbiel $R$-algebra on $M$, establishes commutativity, associativity, counit compatibility, and letterwise functoriality of `shuffleMul`, and defines the unsigned word-reversal involution and signed word-reversal linear antipode on `TensorWords R M` together with its involution, counit, functoriality, and coalgebra anti-endomorphism laws.

**Main declarations**

- `TauCeti.ReducedTensorWords.halfShuffle`, `TauCeti.TensorWords.shuffleMul`, `TauCeti.TensorWords.shuffleMul_ofLetter_fin_two_ne_mul`: $R$-bilinear left half-shuffle ($\prec$) on `ReducedTensorWords R M`, unital shuffle product ($\mathbin{\sqcup}$) on `TensorWords R M`, and separation from concatenation on $\mathbb{Z}^2$.
- `TauCeti.ReducedTensorWords.isZinbielOp_halfShuffle`, `TauCeti.ReducedTensorWords.freeZinbielAlgebra`, `TauCeti.ReducedTensorWords.zinbielLift`, `TauCeti.ReducedTensorWords.zinbielLift_unique`, `TauCeti.ReducedTensorWords.zinbielLiftEquiv`: Zinbiel identity, free Zinbiel $R$-algebra $\mathcal{Z}_{\mathrm{free}}(M)$, universal lifting morphism, uniqueness, and $\mathrm{Hom}_{\mathrm{Zinb}}(\mathcal{Z}_{\mathrm{free}}(M), A) \simeq \mathrm{Hom}_R(M, A)$.
- `TauCeti.TensorWords.reverse`, `TauCeti.TensorWords.antipode`, `TauCeti.TensorWords.antipode_comp_antipode`, `TauCeti.TensorWords.counit_comp_antipode`, `TauCeti.TensorWords.deconcatenation_comp_antipode`, `TauCeti.TensorWords.map_comp_antipode`: unsigned word-reversal involution and signed word-reversal linear antipode $S^c$ on `TensorWords R M`.

**Sources**: [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Aguiar & Mahajan 2010](https://doi.org/10.1090/crmm/029), *Monoidal Functors, Species and Hopf Algebras*; [Loday 1995](https://doi.org/10.7146/math.scand.a-12560), *Cup-Product for Leibnitz Cohomology and Dual Leibniz Algebras*


