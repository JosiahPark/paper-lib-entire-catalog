# Monoidal Hom Hopf

Area `PaperLib.Algebra.MonoidalHomHopf` of DeepMind's PaperLib: 13 modules, 560 public theorems, 137 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BalancedCovariantBimodule` | 9 | Covariant and Bicovariant Structures on Balanced Tensor Products |
| `BalancedTensor` | 49 | Balanced Tensor Products over Monoidal Hom-Algebras |
| `Basic` | 84 | Monoidal Hom-Modules and Monoidal Hom-Algebras |
| `BicovariantYetterDrinfeld` | 1 | Right-Right Hom-Yetter–Drinfeld Compatibility on Left Coinvariants |
| `Coalgebra` | 18 | Monoidal Hom-Coalgebras and Hom-Linear Convolution |
| `CovariantBimodule` | 71 | Covariant and Bicovariant Hom-Bimodules over Monoidal Hom-Hopf Algebras |
| `FiniteDual` | 101 | Right Adjoint Hom-Action, Linear Duals, and the Finite Dual of Monoidal Hom-Hopf Algebras |
| `HomComodule` | 58 | Monoidal Hom-Comodules, Hom-Comodule Algebras, and Coinvariants |
| `HomModule` | 80 | Modules and Bimodules over Monoidal Hom-Algebras |
| `Hopf` | 26 | Monoidal Hom-Bialgebras and Monoidal Hom-Hopf Algebras |
| `WoronowiczBraiding` | 16 | Woronowicz Braiding on Bicovariant Balanced Tensor Products |
| `WoronowiczBraidingEquiv` | 9 | Inverse Woronowicz Braiding under Bijective Antipode |
| `YauTwist` | 38 | Yau Twisting and Group-Based Monoidal Hom-Hopf Algebras |

### Covariant and Bicovariant Structures on Balanced Tensor Products

`PaperLib.Algebra.MonoidalHomHopf.BalancedCovariantBimodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidalHomHopf/BalancedCovariantBimodule.lean) · 9 public theorems · 9 definitions · 723 lines

Covariant and bicovariant Hom-bimodule structures on `BalancedTensor R H M N` (`M ⊗_H N`) over a monoidal Hom-bialgebra `(H, γ)` over a commutative ring `R`, and left coinvariants of `BalancedTensor R H M N` over a monoidal Hom-Hopf algebra `(H, γ, S)`:

1. **Covariant and bicovariant balanced tensor products**: `coactLeftBalancedTensor` and `coactRightBalancedTensor` descend `m ⊗ n ↦ (m_{(-1)} n_{(-1)}) ⊗ (m_{(0)} ⊗_H n_{(0)})` and `m ⊗ n ↦ (m_{(0)} ⊗_H n_{(0)}) ⊗ (m_{(1)} n_{(1)})` to `BalancedTensor R H M N`, yielding `instLeftCovariantBimoduleBalancedTensor`, `instRightCovariantBimoduleBalancedTensor`, and `instBicovariantBimoduleBalancedTensor` without instance diamonds.
2. **Coinvariants of a balanced tensor product**: canonical Hom-linear isomorphism `leftCoinvariants R H (BalancedTensor R H M N) ≃ₗ[R] leftCoinvariants R H M ⊗[R] leftCoinvariants R H N` over a monoidal Hom-Hopf algebra.

**Main declarations**

- `MonoidalHom.coactLeftBalancedTensor`, `MonoidalHom.instLeftCovariantBimoduleBalancedTensor`, `MonoidalHom.coactLeft_balancedTensor_tmul`.
- `MonoidalHom.coactRightBalancedTensor`, `MonoidalHom.instRightCovariantBimoduleBalancedTensor`, `MonoidalHom.coactRight_balancedTensor_tmul`, `MonoidalHom.instBicovariantBimoduleBalancedTensor`.
- `MonoidalHom.tmul_mem_leftCoinvariants_balancedTensor`, `MonoidalHom.projLeftVal_balancedTensor_tmul_coe`, `MonoidalHom.leftCoinvariantsBalancedTensorEquiv`, `MonoidalHom.leftCoinvariantsBalancedTensorEquiv_symm_tmul`, `MonoidalHom.leftCoinvariantsBalancedTensorEquiv_apply_tmul`, `MonoidalHom.isHomMap_leftCoinvariantsBalancedTensorEquiv`, `MonoidalHom.isHomMap_leftCoinvariantsBalancedTensorEquiv_symm`.

**Literature-linked results**

- *theorem, close match* — Coaction compatibility and coinvariant isomorphism theorems for balanced tensor products of covariant Hom-bimodules. (9 declarations; Caenepeel & Goyvaerts 2011; Woronowicz 1989)

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Klimyk & Schmüdgen 1997](https://doi.org/10.1007/978-3-642-60896-4), *Quantum Groups and Their Representations*; [Caenepeel & Goyvaerts 2011](https://doi.org/10.1080/00927872.2010.490800), *Monoidal Hom–Hopf Algebras*; [Woronowicz 1989](https://doi.org/10.1007/bf01221411), *Differential calculus on compact matrix pseudogroups (quantum groups)*


### Balanced Tensor Products over Monoidal Hom-Algebras

`PaperLib.Algebra.MonoidalHomHopf.BalancedTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidalHomHopf/BalancedTensor.lean) · 49 public theorems · 15 definitions · 825 lines

Coequalizer construction of the relative tensor product `M ⊗_A N` (`BalancedTensor R A M N`) in the symmetric monoidal category of Hom-modules over a commutative ring `R`, following Caenepeel–Goyvaerts ("Monoidal Hom-Hopf algebras", 2011):

1. **Balanced tensor product (`BalancedTensor`)**: the quotient `(M ⊗[R] N) ⧸ balancedRel R A M N` modulo `(m · a) ⊗ n - μ(m) ⊗ (a · ν⁻¹(n))`, universal property `lift`, and functoriality `map`.
2. **Induced Hom-bimodule structures**: left `B`-Hom-module and right `C`-Hom-module actions on `BalancedTensor R A M N` via the twisted monoidal associator.
3. **Coherence equivalences**: Hom-bilinear left unitor `BalancedTensor.lid`, right unitor `BalancedTensor.rid`, and twisted associator `BalancedTensor.assoc`.

**Main declarations**

- `MonoidalHom.balancedRel`, `MonoidalHom.BalancedTensor`, `MonoidalHom.BalancedTensor.tmul`, `MonoidalHom.BalancedTensor.mkBilin`, `MonoidalHom.BalancedTensor.lift`, `MonoidalHom.BalancedTensor.map`.
- `MonoidalHom.instHomLeftModuleBalancedTensor`, `MonoidalHom.instHomRightModuleBalancedTensor`, `MonoidalHom.instHomBimoduleBalancedTensor`.
- `MonoidalHom.BalancedTensor.lid`, `MonoidalHom.BalancedTensor.rid`, `MonoidalHom.BalancedTensor.assoc`.

**Literature-linked results**

- *theorem, close match* — Universal Hom-balanced bilinearity, associator/unitor compatibility, and functoriality of balanced tensor products over monoidal Hom-algebras. (49 declarations; Caenepeel & Goyvaerts 2011; Makhlouf & Silvestrov 2010)

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Caenepeel & Goyvaerts 2011](https://doi.org/10.1080/00927872.2010.490800), *Monoidal Hom–Hopf Algebras*; [Makhlouf & Silvestrov 2010](https://doi.org/10.1142/s0219498810004117), *Hom-Algebras and Hom-Coalgebras*


### Monoidal Hom-Modules and Monoidal Hom-Algebras

`PaperLib.Algebra.MonoidalHomHopf.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidalHomHopf/Basic.lean) · 84 public theorems · 14 definitions · 896 lines

Foundational theory of the symmetric monoidal category of Hom-modules and monoidal Hom-algebras over a commutative ring `R`, following Caenepeel–Goyvaerts ("Monoidal Hom-Hopf algebras", 2011):

1. **The monoidal category of Hom-modules (`HomModule`, `IsHomMap`, `assoc`, `IsHomSubmodule`)**: objects `(M, α)` with an `R`-linear automorphism `twist : M ≃ₗ[R] M` and inverse `twistInv`, tensor products `(M ⊗[R] N, twist ⊗ twist)` and base unit `(R, id)`, Hom-linear maps `IsHomMap f`, the twisted associator `assoc`, and Hom-submodules `IsHomSubmodule` with closure operations and induced `HomModule` structures on subtypes and quotients.
2. **Monoidal Hom-algebras (`MonoidalHomAlgebra`, `hmul`, `IsRightHomIdeal`, `IsLeftHomIdeal`, `IsTwoSidedHomIdeal`)**: unital Hom-associative algebras in the monoidal category of Hom-modules, tensor products `A ⊗[R] B`, right/left/two-sided Hom-ideals, and quotient monoidal Hom-algebras `A ⧸ I`.

**Main declarations**

- `MonoidalHom.HomModule`, `MonoidalHom.twist`, `MonoidalHom.twistInv`, `MonoidalHom.instHomModuleBase`, `MonoidalHom.instHomModuleTensorProduct`, `MonoidalHom.IsHomMap`, `MonoidalHom.assoc`, `MonoidalHom.IsHomSubmodule`, `MonoidalHom.HomModule.subtypeTwist`, `MonoidalHom.HomModule.quotientTwist`, `MonoidalHom.instHomModuleSubtype`, `MonoidalHom.instHomModuleQuotient`.
- `MonoidalHom.MonoidalHomAlgebra`, `MonoidalHom.hmul`, `MonoidalHom.instMonoidalHomAlgebraBase`, `MonoidalHom.instMonoidalHomAlgebraTensorProduct`, `MonoidalHom.IsRightHomIdeal`, `MonoidalHom.IsLeftHomIdeal`, `MonoidalHom.IsTwoSidedHomIdeal`, `MonoidalHom.isTwoSidedHomIdeal_ker`, `MonoidalHom.instMonoidalHomAlgebraQuotient`.

**Literature-linked results**

- *theorem, close match* — Coherence, twist-commutation, and quotient/submodule permanence theorems for Hom-modules and monoidal Hom-algebras. (84 declarations; Caenepeel & Goyvaerts 2011; Makhlouf & Silvestrov 2010; Liu & Shen 2014)

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Caenepeel & Goyvaerts 2011](https://doi.org/10.1080/00927872.2010.490800), *Monoidal Hom–Hopf Algebras*; [Makhlouf & Silvestrov 2010](https://doi.org/10.1142/s0219498810004117), *Hom-Algebras and Hom-Coalgebras*; [Liu & Shen 2014](https://doi.org/10.1063/1.4866760), *Radford's biproducts and Yetter-Drinfeld modules for monoidal Hom-Hopf algebras*


### Right-Right Hom-Yetter–Drinfeld Compatibility on Left Coinvariants

`PaperLib.Algebra.MonoidalHomHopf.BicovariantYetterDrinfeld` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidalHomHopf/BicovariantYetterDrinfeld.lean) · 1 public theorems · 9 definitions · 468 lines

Proof that the submodule of left coinvariants `leftCoinvariants R H M` of a bicovariant `(H, γ)`-Hom-bimodule `M` over a monoidal Hom-Hopf algebra `(H, γ, S)` satisfies the right-right Hom-Yetter–Drinfeld compatibility condition with respect to the induced right `H`-Hom-action and induced right `H`-Hom-coaction.

**Main declarations**

- `MonoidalHom.yetterDrinfeld_leftCoinvariants`.

**Literature-linked results**

- *theorem, close match* — Right-right Hom-Yetter–Drinfeld compatibility on the submodule of left coinvariants of a bicovariant Hom-bimodule. (1 declaration; Caenepeel & Goyvaerts 2011; Liu & Shen 2014; Chen & Zhang 2014)

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Caenepeel & Goyvaerts 2011](https://doi.org/10.1080/00927872.2010.490800), *Monoidal Hom–Hopf Algebras*; [Liu & Shen 2014](https://doi.org/10.1063/1.4866760), *Radford's biproducts and Yetter-Drinfeld modules for monoidal Hom-Hopf algebras*; [Chen & Zhang 2014](https://doi.org/10.1063/1.4868964), *The category of Yetter-Drinfel'd Hom-modules and the quantum Hom-Yang-Baxter equation*


### Monoidal Hom-Coalgebras and Hom-Linear Convolution

`PaperLib.Algebra.MonoidalHomHopf.Coalgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidalHomHopf/Coalgebra.lean) · 18 public theorems · 4 definitions · 550 lines

Foundational theory of monoidal Hom-coalgebras and convolution of Hom-linear maps over a commutative ring `R`, following Caenepeel–Goyvaerts ("Monoidal Hom-Hopf algebras", 2011):

1. **Monoidal Hom-coalgebras (`MonoidalHomCoalgebra`)**: Hom-modules `(C, γ)` equipped with Hom-linear comultiplication `comul` and counit `counit` satisfying shifted Hom-coassociativity `(twistInv ⊗ comul) ∘ comul = assoc ∘ (comul ⊗ twistInv) ∘ comul` and shifted counitality `(ε ⊗ id) ∘ comul = twistInv = (id ⊗ ε) ∘ comul`, the kernel Hom-submodule `LinearMap.ker counit`, base Hom-coalgebra `R`, and tensor product `C ⊗[R] D`.
2. **Convolution (`convMul`, `convOne`, `convMul_assoc_hom`)**: the convolution Hom-algebra on `C →ₗ[R] A` for a Hom-coalgebra `C` and Hom-algebra `A`, including associativity and uniqueness of two-sided convolution inverses for Hom-linear maps (`eq_of_convMul_eq_convOne`).

**Main declarations**

- `MonoidalHom.MonoidalHomCoalgebra`, `MonoidalHom.comul`, `MonoidalHom.counit`, `MonoidalHom.isHomMap_comul`, `MonoidalHom.isHomMap_counit`, `MonoidalHom.isHomSubmodule_kerCounit`, `MonoidalHom.instMonoidalHomCoalgebraBase`, `MonoidalHom.instMonoidalHomCoalgebraTensorProduct`.
- `MonoidalHom.convMul`, `MonoidalHom.convOne`, `MonoidalHom.convTwist`, `MonoidalHom.convMul_convOne_left`, `MonoidalHom.convMul_convOne_right`, `MonoidalHom.convMul_assoc_hom`, `MonoidalHom.eq_of_convMul_eq_convOne`.

**Literature-linked results**

- *theorem, close match* — Shifted Hom-coassociativity, counit identities, and monoidal Hom-algebra laws for the convolution product. (18 declarations; Caenepeel & Goyvaerts 2011; Makhlouf & Silvestrov 2010)

**Sources**: [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Caenepeel & Goyvaerts 2011](https://doi.org/10.1080/00927872.2010.490800), *Monoidal Hom–Hopf Algebras*; [Makhlouf & Silvestrov 2010](https://doi.org/10.1142/s0219498810004117), *Hom-Algebras and Hom-Coalgebras*


### Covariant and Bicovariant Hom-Bimodules over Monoidal Hom-Hopf Algebras

`PaperLib.Algebra.MonoidalHomHopf.CovariantBimodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidalHomHopf/CovariantBimodule.lean) · 71 public theorems · 17 definitions · 1,030 lines

Theory of left covariant, right covariant, and bicovariant Hom-bimodules over monoidal Hom-bialgebras and structure theorems over monoidal Hom-Hopf algebras (Caenepeel–Goyvaerts 2011).

**Public declarations** (extracted from source; the module docstring lists none)

`coactLeft_bimodule_compat_iff`, `comul_bimodule_compat_left_iff`, `coactRight_bimodule_compat_iff`, `comul_bimodule_compat_right_iff`, `LeftCovariantBimodule`, `RightCovariantBimodule`, `BicovariantBimodule`, `coactLeft_hsmulLeft`, `coactLeft_hsmulRight`, `coactRight_hsmulLeft`, `coactRight_hsmulRight`, `coactLeft_coactRight_apply`, `coactLeft_coactRight_comp`, `coactLeft_map_coactRight_of_mem_leftCoinvariants`, `coactRight_map_coactLeft_of_mem_rightCoinvariants`, `projLeftVal`, `projLeftVal_def`, `isHomMap_projLeftVal`, `projLeftVal_twist`, `projLeftVal_twistInv`, `projLeftVal_eq_self`, `projLeftVal_hsmulLeft`, `reconstruct_left`, `projLeftVal_mem_leftCoinvariants`, `projLeft`, `coe_projLeft`, `projLeft_coe`, `isHomMap_projLeft`, `projLeft_twist`, `projLeft_twistInv`, `projLeft_hsmulLeft`, `projLeftVal_projLeftVal_hsmulRight`, `coe_hsmulRight_leftCoinvariants`, `coe_leftCoinvariants_hsmulRight`, `hsmulRight_hsmulLeft_coe_leftCoinvariants`, `hsmulLeft_tensor_leftCoinvariants_tmul`, `equivLeftCoinvariants`, `equivLeftCoinvariants_tmul`, `equivLeftCoinvariants_symm_apply`, `isHomMap_equivLeftCoinvariants` …

**Literature-linked results**

- *theorem, close match* — Structure theorems decomposing left and bicovariant Hom-bimodules via balanced/tensor products with coinvariants. (71 declarations; Caenepeel & Goyvaerts 2011; Woronowicz 1989)

**Sources**: [Klimyk & Schmüdgen 1997](https://doi.org/10.1007/978-3-642-60896-4), *Quantum Groups and Their Representations*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Caenepeel & Goyvaerts 2011](https://doi.org/10.1080/00927872.2010.490800), *Monoidal Hom–Hopf Algebras*; [Woronowicz 1989](https://doi.org/10.1007/bf01221411), *Differential calculus on compact matrix pseudogroups (quantum groups)*


### Right Adjoint Hom-Action, Linear Duals, and the Finite Dual of Monoidal Hom-Hopf Algebras

`PaperLib.Algebra.MonoidalHomHopf.FiniteDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidalHomHopf/FiniteDual.lean) · 101 public theorems · 22 definitions · 1,077 lines

Dual algebraic structures and adjoint/hit actions for monoidal Hom-Hopf algebras, following Caenepeel–Goyvaerts (2011), Sweedler (1969), and Montgomery (1993).

**Main declarations**

- `MonoidalHom.adRightStep`, `MonoidalHom.adRightMap`, `MonoidalHom.adRight`, `MonoidalHom.twist_adRight_hmul`, `MonoidalHom.adRight_hmul`, `MonoidalHom.adRight_adRight`.
- `MonoidalHom.HomDual`, `MonoidalHom.bullet`, `MonoidalHom.bulletMap`, `MonoidalHom.instMonoidalHomAlgebraHomDual`, `MonoidalHom.instHomLeftModuleHomDual`.
- `MonoidalHom.dualTensorMap`, `MonoidalHom.FiniteDual`, `MonoidalHom.FiniteDual.comul_eq_iff`, `MonoidalHom.instMonoidalHomCoalgebraFiniteDual`, `MonoidalHom.instMonoidalHomBialgebraFiniteDual`, `MonoidalHom.instMonoidalHomHopfAlgebraFiniteDual`.

**Literature-linked results**

- *theorem, close match* — Bialgebra and Hopf-algebra duality theorems, hit-action identities, and finite-dual structure for monoidal Hom-Hopf algebras. (101 declarations; Caenepeel & Goyvaerts 2011; Montgomery 1993)

**Sources**: [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Caenepeel & Goyvaerts 2011](https://doi.org/10.1080/00927872.2010.490800), *Monoidal Hom–Hopf Algebras*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*


### Monoidal Hom-Comodules, Hom-Comodule Algebras, and Coinvariants

`PaperLib.Algebra.MonoidalHomHopf.HomComodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidalHomHopf/HomComodule.lean) · 58 public theorems · 10 definitions · 1,254 lines

Theory of left and right Hom-comodules over a monoidal Hom-coalgebra, Hom-colinear maps, quotient Hom-comodules, left and right Hom-comodule algebras over a monoidal Hom-bialgebra, and their Hom-submodules of coinvariants over a commutative ring `R`, following Caenepeel–Goyvaerts ("Monoidal Hom-Hopf algebras", 2011):

1. **Left and right Hom-comodules (`HomLeftComodule`, `HomRightComodule`)**: Hom-modules `(M, α)` equipped with Hom-linear coactions `coactLeft : M →ₗ[R] C ⊗[R] M` (resp. `coactRight : M →ₗ[R] M ⊗[R] C`) satisfying shifted Hom-coassociativity and shifted Hom-counitality, together with their categorical forms formulated via `MonoidalHom.assoc`, `HomModule.lid`, and `HomModule.rid`.
2. **Hom-colinear maps, self-comodules, and quotient Hom-comodules (`IsHomLeftColinear`, `IsHomRightColinear`, `IsHomLeftSubcomodule`, `IsHomRightSubcomodule`)**: morphisms of Hom-comodules, regular self-comodule structures on `C`, kernel-form Hom-subcomodules valid without flatness assumptions on `C`, and induced quotient Hom-comodules `M ⧸ p`.
3. **Hom-comodule algebras and coinvariants (`LeftHomComoduleAlgebra`, `RightHomComoduleAlgebra`, `leftCoinvariants`, `rightCoinvariants`)**: monoid objects in the categories of left and right `H`-Hom-comodules over a monoidal Hom-bialgebra `H`, the Hom-submodules of coinvariants `{m : M | coactLeft m = one ⊗ₜ twistInv m}` and `{m : M | coactRight m = twistInv m ⊗ₜ one}`, their multiplicative closure on Hom-comodule algebras, and identification of the coinvariants of `H` itself with `R · one`.

**Main declarations**

- `MonoidalHom.HomLeftComodule`, `MonoidalHom.coactLeft`, `MonoidalHom.isHomMap_coactLeft`, `MonoidalHom.hom_coassoc_left_assoc`, `MonoidalHom.lid_counit_coactLeft`.
- `MonoidalHom.HomRightComodule`, `MonoidalHom.coactRight`, `MonoidalHom.isHomMap_coactRight`, `MonoidalHom.hom_coassoc_right_assoc`, `MonoidalHom.rid_coactRight_counit`.
- `MonoidalHom.IsHomLeftColinear`, `MonoidalHom.IsHomRightColinear`, `MonoidalHom.instHomLeftComoduleSelf`, `MonoidalHom.instHomRightComoduleSelf`, `MonoidalHom.IsHomLeftSubcomodule`, `MonoidalHom.IsHomRightSubcomodule`, `MonoidalHom.instHomLeftComoduleQuotient`, `MonoidalHom.instHomRightComoduleQuotient`.
- `MonoidalHom.LeftHomComoduleAlgebra`, `MonoidalHom.RightHomComoduleAlgebra`, `MonoidalHom.instLeftHomComoduleAlgebraSelf`, `MonoidalHom.instRightHomComoduleAlgebraSelf`.
- `MonoidalHom.leftCoinvariants`, `MonoidalHom.rightCoinvariants`, `MonoidalHom.instIsHomSubmoduleLeftCoinvariants`, `MonoidalHom.instIsHomSubmoduleRightCoinvariants`, `MonoidalHom.one_mem_leftCoinvariants`, `MonoidalHom.hmul_mem_leftCoinvariants`, `MonoidalHom.one_mem_rightCoinvariants`, `MonoidalHom.hmul_mem_rightCoinvariants`, `MonoidalHom.leftCoinvariants_self_eq_span_one`, `MonoidalHom.rightCoinvariants_self_eq_span_one`.

**Literature-linked results**

- *theorem, close match* — Coassociativity, counit laws, quotient Hom-comodule properties, and subalgebra closure of coinvariants. (58 declarations; Caenepeel & Goyvaerts 2011; Makhlouf & Silvestrov 2010; Liu & Shen 2014)

**Sources**: [Dăscălescu, Năstăsescu & Raianu 2001](https://openalex.org/W1553554435), *Hopf Algebras: An Introduction*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Caenepeel & Goyvaerts 2011](https://doi.org/10.1080/00927872.2010.490800), *Monoidal Hom–Hopf Algebras*; [Makhlouf & Silvestrov 2010](https://doi.org/10.1142/s0219498810004117), *Hom-Algebras and Hom-Coalgebras*; [Liu & Shen 2014](https://doi.org/10.1063/1.4866760), *Radford's biproducts and Yetter-Drinfeld modules for monoidal Hom-Hopf algebras*


### Modules and Bimodules over Monoidal Hom-Algebras

`PaperLib.Algebra.MonoidalHomHopf.HomModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidalHomHopf/HomModule.lean) · 80 public theorems · 11 definitions · 830 lines

Representation and bimodule theory over monoidal Hom-algebras in the symmetric monoidal category of Hom-modules over a commutative ring `R`, following Caenepeel–Goyvaerts ("Monoidal Hom-Hopf algebras", 2011):

1. **Left and right Hom-modules and Hom-bimodules (`HomLeftModule`, `HomRightModule`, `HomBimodule`)**: module and bimodule objects `(M, μ)` over monoidal Hom-algebras `(A, α)` and `(B, β)`, with twisted associativity `(a b) · μ(m) = α(a) · (b · m)`, unitality `1_A · m = μ(m)`, and bimodule compatibility `α(a) · (m · b) = (a · m) · β(b)`.
2. **Morphisms, Hom-submodules, quotients, regular and tensor actions (`IsHomLeftLinear`, `IsHomRightLinear`, `IsHomBilinear`, `IsHomLeftSubmodule`, `IsHomRightSubmodule`, `IsHomSubbimodule`)**: Hom-linear equivariant maps, invariant submodules, quotient Hom-modules `M ⧸ p`, regular actions on `A`, and external tensor product actions on `M₁ ⊗[R] M₂`.

**Main declarations**

- `MonoidalHom.HomLeftModule`, `MonoidalHom.hsmulLeft`, `MonoidalHom.HomRightModule`, `MonoidalHom.hsmulRight`, `MonoidalHom.HomBimodule`.
- `MonoidalHom.IsHomLeftLinear`, `MonoidalHom.IsHomRightLinear`, `MonoidalHom.IsHomBilinear`, `MonoidalHom.IsHomLeftSubmodule`, `MonoidalHom.IsHomRightSubmodule`, `MonoidalHom.IsHomSubbimodule`, `MonoidalHom.instHomLeftModuleQuotient`, `MonoidalHom.instHomRightModuleQuotient`, `MonoidalHom.instHomBimoduleQuotient`, `MonoidalHom.instHomLeftModuleSelf`, `MonoidalHom.instHomRightModuleSelf`, `MonoidalHom.instHomBimoduleSelf`, `MonoidalHom.instHomLeftModuleTensorProduct`, `MonoidalHom.instHomRightModuleTensorProduct`, `MonoidalHom.instHomBimoduleTensorProduct`.

**Literature-linked results**

- *theorem, close match* — Shifted action associativity, unit laws, and submodule/quotient permanence for modules and bimodules over monoidal Hom-algebras. (80 declarations; Caenepeel & Goyvaerts 2011; Makhlouf & Silvestrov 2010)

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Caenepeel & Goyvaerts 2011](https://doi.org/10.1080/00927872.2010.490800), *Monoidal Hom–Hopf Algebras*; [Makhlouf & Silvestrov 2010](https://doi.org/10.1142/s0219498810004117), *Hom-Algebras and Hom-Coalgebras*


### Monoidal Hom-Bialgebras and Monoidal Hom-Hopf Algebras

`PaperLib.Algebra.MonoidalHomHopf.Hopf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidalHomHopf/Hopf.lean) · 26 public theorems · 5 definitions · 768 lines

Monoidal Hom-bialgebras, the augmentation projection `bar`, and monoidal Hom-Hopf algebras over a commutative ring `R`, following Caenepeel–Goyvaerts ("Monoidal Hom-Hopf algebras", 2011).

**Main declarations**

- `MonoidalHom.MonoidalHomBialgebra`, `MonoidalHom.comul_hmul`, `MonoidalHom.counit_hmul_apply`, `MonoidalHom.bar`, `MonoidalHom.barLinearMap`, `MonoidalHom.isHomMap_barLinearMap`, `MonoidalHom.instMonoidalHomBialgebraBase`.
- `MonoidalHom.MonoidalHomHopfAlgebra`, `MonoidalHom.antipode`, `MonoidalHom.isHomMap_antipode`, `MonoidalHom.antipode_one`, `MonoidalHom.counit_antipode`, `MonoidalHom.antipode_hmul`, `MonoidalHom.comul_antipode`, `MonoidalHom.instMonoidalHomHopfAlgebraBase`.

**Literature-linked results**

- *theorem, close match* — Antipode anti-multiplicativity, anti-comultiplicativity, twist commutation, and convolution-inverse identities in monoidal Hom-Hopf algebras. (26 declarations; Caenepeel & Goyvaerts 2011; Makhlouf & Silvestrov 2010)

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Caenepeel & Goyvaerts 2011](https://doi.org/10.1080/00927872.2010.490800), *Monoidal Hom–Hopf Algebras*; [Makhlouf & Silvestrov 2010](https://doi.org/10.1142/s0219498810004117), *Hom-Algebras and Hom-Coalgebras*


### Woronowicz Braiding on Bicovariant Balanced Tensor Products

`PaperLib.Algebra.MonoidalHomHopf.WoronowiczBraiding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidalHomHopf/WoronowiczBraiding.lean) · 16 public theorems · 4 definitions · 854 lines

Construction and equivariance properties of the Woronowicz braiding `σ_{M,N} : M ⊗_H N →ₗ[R] N ⊗_H M` for bicovariant `(H, γ)`-Hom-bimodules `M` and `N` over a monoidal Hom-Hopf algebra `(H, γ, S)` over a commutative ring `R`:

1. **Braiding on left coinvariants**: `woronowiczBraidingCoinv` on `leftCoinvariants R H M ⊗[R] leftCoinvariants R H N` and its transport `woronowiczBraidingLeftCoinvariants` along `leftCoinvariantsBalancedTensorEquiv`.
2. **Woronowicz braiding on `M ⊗_H N`**: `woronowiczBraiding` and its explicit formulas on coinvariant pure tensors (`woronowiczBraiding_tmul_coinv`, `woronowiczBraiding_tmul`, `woronowiczBraiding_hsmulLeft_tmul`).
3. **Equivariance**: `(H, H)`-Hom-bilinearity (`isHomBilinear_woronowiczBraiding`), left `H`-Hom-colinearity (`isHomLeftColinear_woronowiczBraiding`), and right `H`-Hom-colinearity (`isHomRightColinear_woronowiczBraiding`).

**Main declarations**

- `MonoidalHom.woronowiczBraidingCoinv`, `MonoidalHom.woronowiczBraidingLeftCoinvariants`, `MonoidalHom.woronowiczBraiding`.
- `MonoidalHom.woronowiczBraiding_tmul_coinv`, `MonoidalHom.woronowiczBraiding_tmul`, `MonoidalHom.woronowiczBraiding_hsmulLeft_tmul`.
- `MonoidalHom.isHomMap_woronowiczBraiding`, `MonoidalHom.isHomLeftLinear_woronowiczBraiding`, `MonoidalHom.isHomRightLinear_woronowiczBraiding`, `MonoidalHom.isHomBilinear_woronowiczBraiding`, `MonoidalHom.isHomLeftColinear_woronowiczBraiding`, `MonoidalHom.isHomRightColinear_woronowiczBraiding`.

**Literature-linked results**

- *theorem, close match* — Hom-bilinearity, bicolinearity, and braid-equation properties of the Woronowicz braiding over monoidal Hom-Hopf algebras. (16 declarations; Woronowicz 1989; Caenepeel & Goyvaerts 2011; Chen & Zhang 2014)

**Sources**: [Klimyk & Schmüdgen 1997](https://doi.org/10.1007/978-3-642-60896-4), *Quantum Groups and Their Representations*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Woronowicz 1989](https://doi.org/10.1007/bf01221411), *Differential calculus on compact matrix pseudogroups (quantum groups)*; [Caenepeel & Goyvaerts 2011](https://doi.org/10.1080/00927872.2010.490800), *Monoidal Hom–Hopf Algebras*; [Chen & Zhang 2014](https://doi.org/10.1063/1.4868964), *The category of Yetter-Drinfel'd Hom-modules and the quantum Hom-Yang-Baxter equation*


### Inverse Woronowicz Braiding under Bijective Antipode

`PaperLib.Algebra.MonoidalHomHopf.WoronowiczBraidingEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidalHomHopf/WoronowiczBraidingEquiv.lean) · 9 public theorems · 5 definitions · 460 lines

Explicit inverse `σ_{M,N}⁻¹ : N ⊗_H M →ₗ[R] M ⊗_H N` of the Woronowicz braiding on balanced tensor products of bicovariant `(H, γ)`-Hom-bimodules over a monoidal Hom-Hopf algebra `(H, γ, S)` when the antipode `S` is bijective:

1. **Compositional inverse of the antipode**: `inverseAntipode`, Hom-linearity (`isHomMap_inverseAntipode`), anti-coalgebra compatibility (`comul_inverseAntipode`), and skew-convolution identities.
2. **Inverse Woronowicz braiding**: `woronowiczBraidingCoinvInv`, `woronowiczBraidingLeftCoinvariantsInv`, `woronowiczBraidingInv`, and the linear equivalence `woronowiczBraidingEquiv : BalancedTensor R H M N ≃ₗ[R] BalancedTensor R H N M`.

**Main declarations**

- `MonoidalHom.inverseAntipode`, `MonoidalHom.antipode_inverseAntipode`, `MonoidalHom.inverseAntipode_antipode`, `MonoidalHom.isHomMap_inverseAntipode`, `MonoidalHom.comul_inverseAntipode`.
- `MonoidalHom.woronowiczBraidingCoinvInv`, `MonoidalHom.woronowiczBraidingLeftCoinvariantsInv`, `MonoidalHom.woronowiczBraidingInv`, `MonoidalHom.woronowiczBraidingEquiv`.

**Literature-linked results**

- *theorem, close match* — Anti-coalgebra/anti-algebra laws for the inverse antipode and two-sided inverse identities for the Woronowicz braiding. (9 declarations; Woronowicz 1989; Caenepeel & Goyvaerts 2011)

**Sources**: [Klimyk & Schmüdgen 1997](https://doi.org/10.1007/978-3-642-60896-4), *Quantum Groups and Their Representations*; [Radford 2011](https://doi.org/10.1142/8055), *Hopf Algebras*; [Woronowicz 1989](https://doi.org/10.1007/bf01221411), *Differential calculus on compact matrix pseudogroups (quantum groups)*; [Caenepeel & Goyvaerts 2011](https://doi.org/10.1080/00927872.2010.490800), *Monoidal Hom–Hopf Algebras*


### Yau Twisting and Group-Based Monoidal Hom-Hopf Algebras

`PaperLib.Algebra.MonoidalHomHopf.YauTwist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MonoidalHomHopf/YauTwist.lean) · 38 public theorems · 12 definitions · 937 lines

General Yau twisting construction (`YauTwist`) turning any ordinary Hopf algebra `(H, *, 1, Δ, ε, S)` equipped with a bialgebra automorphism `α : H ≃ₐc[R] H` (which automatically commutes with the antipode) into a monoidal Hom-Hopf algebra `(H, α, ·_α, 1, Δ_α, ε, S)` with `x ·_α y = α (x * y)` and `Δ_α = (α⁻¹ ⊗ α⁻¹) ∘ Δ` (`Caenepeel–Goyvaerts 2011`), together with two concrete non-associative families:

1. **Yau-twisted group monoidal Hom-Hopf algebras (`TwistedGroupAlgebra`)**: `YauTwist R R[G]` for the bialgebra automorphism induced by a group automorphism `φ : G ≃* G`, proving involutive (hence bijective) antipode and non-associativity on `Equiv.Perm (Fin 3)`.
2. **Yau-twisted finite group function Hom-Hopf algebras (`TwistedGroupDual`)**: `YauTwist R (TauCeti.ConstantGroup.coordinateRing R G)` induced by `φ⁻¹ : G ≃* G`, identifying its carrier linearly with `G → R`. Over `Equiv.Perm (Fin 3)` with `φ = MulAut.conj (Equiv.swap 0 1)`, this yields a commutative, genuinely non-cocommutative, non-associative monoidal Hom-Hopf algebra with bijective antipode.

**Main declarations**

- `MonoidalHom.YauTwist`, `MonoidalHom.YauTwist.instMonoidalHomHopfAlgebra`, `MonoidalHom.YauTwist.map_antipode_of_bialgEquiv`, `MonoidalHom.YauTwist.hmul_of`, `MonoidalHom.YauTwist.comul_of`, `MonoidalHom.YauTwist.counit_of`, `MonoidalHom.YauTwist.antipode_of`.
- `MonoidalHom.TwistedGroupAlgebra`, `MonoidalHom.TwistedGroupAlgebra.bialgEquivOfMulEquiv`, `MonoidalHom.TwistedGroupAlgebra.antipode_bijective`, `MonoidalHom.TwistedGroupAlgebra.exists_hmul_hmul_ne_permFinThree`.
- `MonoidalHom.TwistedGroupDual`, `MonoidalHom.TwistedGroupDual.bialgEquivOfMulEquiv`, `MonoidalHom.TwistedGroupDual.funEquiv`, `MonoidalHom.TwistedGroupDual.delta`, `MonoidalHom.TwistedGroupDual.antipode_bijective`, `MonoidalHom.TwistedGroupDual.exists_hmul_hmul_ne_permFinThree`, `MonoidalHom.TwistedGroupDual.not_cocomm_permFinThree`.

**Literature-linked results**

- *theorem, close match* — Verification that Yau twisting produces a monoidal Hom-Hopf algebra and explicit twisted group-algebra constructions. (38 declarations; Caenepeel & Goyvaerts 2011; Makhlouf & Silvestrov 2010; Liu & Shen 2014)

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Caenepeel & Goyvaerts 2011](https://doi.org/10.1080/00927872.2010.490800), *Monoidal Hom–Hopf Algebras*; [Makhlouf & Silvestrov 2010](https://doi.org/10.1142/s0219498810004117), *Hom-Algebras and Hom-Coalgebras*; [Liu & Shen 2014](https://doi.org/10.1063/1.4866760), *Radford's biproducts and Yetter-Drinfeld modules for monoidal Hom-Hopf algebras*


