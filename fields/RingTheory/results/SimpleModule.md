# Simple Module

Area `PaperLib.RingTheory.SimpleModule` of DeepMind's PaperLib: 6 modules, 187 public theorems, 8 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CountableEnd` | 17 | The Quillen–Dixmier Endomorphism Theorem for Simple Modules |
| `DuoModule` | 40 | Iterated Kernels and Ranges, Indecomposable Products, and Duo Modules |
| `ExactAlgebra` | 60 | Exact Algebras, the Coulembier–Stroiński–Zorman Theorem, and Indecomposable Rings |
| `GVRing` | 20 | Left Generalized V-Rings, Semisimple Projectivity, and the Socle Dichotomy |
| `Socle` | 29 | Functoriality, Submodule Traces, Direct Sums, and Essentiality of the Module Socle |
| `VonNeumann` | 21 | Kaplansky's Theorem, Singular Simple Modules, and Commutative Regularity |

### The Quillen–Dixmier Endomorphism Theorem for Simple Modules

`PaperLib.RingTheory.SimpleModule.CountableEnd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SimpleModule/CountableEnd.lean) · 17 public theorems · 0 definitions · 345 lines

Let $K$ be an algebraically closed field and $D$ a division algebra over $K$. If $\dim_K D < |K|$ (in particular, if $K$ is uncountable and $\dim_K D \le \aleph_0$), then the structure map $K \to D$ is bijective. Applying Schur's lemma, it follows that for any simple module $M$ over a $K$-algebra $A$ with $\dim_K A < |K|$ (or with $K$ uncountable and $\dim_K A \le \aleph_0$), the canonical $K$-algebra map $K \to \mathrm{End}_A(M)$ is bijective, so every $A$-linear endomorphism of $M$ is multiplication by a scalar in $K$.

**Main declarations**

- `DivisionRing.aeval_injective_of_notMem_range`: polynomial evaluation at an element of a division $K$-algebra outside the image of $K$ is injective when $K$ is algebraically closed.
- `DivisionRing.linearIndependent_inv_sub_algebraMap`: the family $c \mapsto (x - c)^{-1}$ indexed by $K$ is $K$-linearly independent whenever $x \in D$ lies outside the image of $K$.
- `DivisionRing.algebraMap_bijective_of_rank_lt`, `DivisionRing.algebraMap_bijective_of_rank_le_aleph0`: Quillen–Dixmier lemma for division algebras over algebraically closed fields.
- `IsSimpleModule.rank_le_of_isScalarTower`, `IsSimpleModule.rank_end_le_of_isScalarTower`, `IsSimpleModule.lift_rank_end_le_of_isScalarTower`: dimension bounds for a simple module and its endomorphism algebra via Schur's lemma.
- `IsSimpleModule.algebraMap_end_bijective_of_rank_lt`, `IsSimpleModule.algebraMap_end_bijective_of_rank_le_aleph0`, `IsSimpleModule.exists_smul_eq_of_rank_lt`, `IsSimpleModule.exists_smul_eq_of_rank_le_aleph0`: Quillen–Dixmier–Schur endomorphism theorem for simple modules over $K$-algebras.
- `DivisionRing.algebraMap_bijective_complex_end`, `IsSimpleModule.algebraMap_end_bijective_complex_polynomial`, `DivisionRing.rank_ratFunc_of_isAlgClosed`, `DivisionRing.rank_ratFunc_complex`, `DivisionRing.not_algebraMap_bijective_ratFunc_complex`, `DivisionRing.not_algebraMap_bijective_real_complex`: concrete base cases and sharpness witnesses showing necessity of both $\dim_K D < |K|$ and algebraic closure of $K$.

**Sources**: [Quillen 1969](https://doi.org/10.1090/s0002-9939-1969-0238892-4), *On the Endomorphism Ring of a Simple Module Over an Enveloping Algebra*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*


### Iterated Kernels and Ranges, Indecomposable Products, and Duo Modules

`PaperLib.RingTheory.SimpleModule.DuoModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SimpleModule/DuoModule.lean) · 40 public theorems · 1 definitions · 462 lines

This module develops endomorphism chain properties, direct-product decomposability for indecomposable modules, and the structure of duo modules over semirings and rings:

1. **Iterated kernels and ranges of endomorphisms** (`LinearMap.ker_pow_mono`, `LinearMap.range_pow_antitone`): monotonicity of $n \mapsto \ker(f^n)$, antitonicity of $n \mapsto \mathrm{im}(f^n)$, one-step stabilization criteria (`LinearMap.ker_pow_eq_of_ker_pow_eq_succ`, `LinearMap.range_pow_eq_of_range_pow_eq_succ` building on `LinearMap.range_pow_add_eq_of_range_pow_succ_eq`), compatibility with conjugation by linear equivalences (`LinearMap.conj_pow`), direct products (`LinearMap.prodMap_pow`), and surjectivity and injectivity of powers (via `Module.End.iterate_surjective` and `Module.End.iterate_injective`), together with disjointness, codisjointness, and direct-sum complement equivalences (`LinearMap.disjoint_ker_pow_range_pow_iff`, `LinearMap.codisjoint_ker_pow_range_pow_iff`, `LinearMap.isCompl_ker_pow_range_pow_iff`).
2. **Indecomposable modules and direct products** (`LinearEquiv.isIndecomposableModule_iff`, `TauCeti.not_isIndecomposableModule_prod`): linear-equivalence invariance and decomposability of products of nontrivial modules for `TauCeti.IsIndecomposableModule`, with concrete witnesses over $\mathbb{Z}$ (`TauCeti.isIndecomposableModule_zmod_two`, `TauCeti.not_isIndecomposableModule_zmod_two_prod`, `TauCeti.not_isIndecomposableModule_int_prod_int`).
3. **Duo modules and subsingleton semisimplicity** (`Module.IsDuo`, `Module.isSemisimpleModule_of_subsingleton`): modules in which every submodule is fully invariant (`Submodule.IsFullyInvariant`), basic invariance and non-duo product properties, commutative regular modules (`Module.isDuo_self_of_commSemiring`) and commutative ring quotients (`Module.isDuo_quotient_of_commRing`), centrality of idempotent endomorphisms (`Module.IsDuo.commute_of_isIdempotentElem`), simplicity of isotypic components in semisimple duo modules (`Module.IsDuo.isotypicComponent_eq_self`), semisimplicity of subsingleton modules, and non-semisimplicity witnesses over $\mathbb{Z}$ (`Module.not_isSemisimpleModule_int`, `not_isSemisimpleRing_int`).

**Main declarations**

- `LinearMap.ker_pow_le_succ`, `LinearMap.ker_pow_mono`, `LinearMap.ker_pow_add_eq_of_ker_pow_eq_succ`, `LinearMap.ker_pow_eq_of_ker_pow_eq_succ`
- `LinearMap.range_pow_succ_le`, `LinearMap.range_pow_antitone`, `LinearMap.range_pow_eq_of_range_pow_eq_succ`
- `LinearMap.conj_pow`, `LinearMap.prodMap_pow`
- `LinearMap.ker_inf_range_eq_bot_iff_ker_sq_eq_ker`, `LinearMap.disjoint_ker_range_iff_ker_sq_eq_ker`, `LinearMap.ker_pow_inf_range_pow_eq_bot_iff`, `LinearMap.disjoint_ker_pow_range_pow_iff`
- `LinearMap.ker_sup_range_eq_top_iff_range_sq_eq_range`, `LinearMap.codisjoint_ker_range_iff_range_sq_eq_range`, `LinearMap.ker_pow_sup_range_pow_eq_top_iff`, `LinearMap.codisjoint_ker_pow_range_pow_iff`, `LinearMap.isCompl_ker_range_iff`, `LinearMap.isCompl_ker_pow_range_pow_iff`
- `LinearEquiv.isIndecomposableModule_iff`, `TauCeti.not_isIndecomposableModule_prod`, `TauCeti.isIndecomposableModule_zmod_two`, `TauCeti.not_isIndecomposableModule_zmod_two_prod`, `TauCeti.not_isIndecomposableModule_int_prod_int`
- `Module.IsDuo`, `Module.isDuo_def`, `Module.isDuo_iff`, `Module.IsDuo.isFullyInvariant`, `Module.IsDuo.map_le`, `Module.IsDuo.of_subsingleton`, `Module.IsDuo.of_linearEquiv`, `LinearEquiv.isDuo_iff`, `Module.isDuo_self_of_commSemiring`, `Module.isDuo_quotient_of_commRing`, `Module.not_isDuo_prod_self`, `Module.isDuo_int`, `Module.not_isDuo_int_prod_int`, `Module.IsDuo.commute_of_isIdempotentElem`, `Module.IsDuo.isotypicComponent_eq_self`
- `Module.isSemisimpleModule_of_subsingleton`, `Module.not_isSemisimpleModule_int`, `not_isSemisimpleRing_int`

**Sources**: [Özcan, Harmancı & Smith 2006](https://doi.org/10.1017/s0017089506003260), *Duo modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*


### Exact Algebras, the Coulembier–Stroiński–Zorman Theorem, and Indecomposable Rings

`PaperLib.RingTheory.SimpleModule.ExactAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SimpleModule/ExactAlgebra.lean) · 60 public theorems · 4 definitions · 737 lines

This module formalizes exact algebras (`IsExactAlgebra`), rings without nonzero nilpotent two-sided ideals (`HasNoNilpotentIdeals`), finite direct products of simple rings (`IsFiniteProductOfSimpleRings`), and indecomposable semirings via central idempotents (`IsIndecomposableRing`), bridging them with `TauCeti.centralIdempotents` and `TauCeti.IsIndecomposableModule`. We establish the four-way semisimplicity characterization over arbitrary rings (`isSemisimpleRing_exact_tfae`), the five-way Coulembier–Stroiński–Zorman characterization over left Artinian rings (`IsArtinianRing.exact_tfae`) together with the tensor-square criterion over a field, and the equivalence between indecomposable commutative semisimple (or exact) rings and simple commutative rings over which every nontrivial module is faithfully flat.

**Main declarations**

- `IsExactAlgebra`, `HasNoNilpotentIdeals`, `IsFiniteProductOfSimpleRings`: predicates for exact algebras, rings without nonzero nilpotent two-sided ideals, and finite direct products of simple rings.
- `isSemisimpleRing_iff_forall_isSimpleModule_projective`, `isSemisimpleRing_iff_forall_projective`, `isSemisimpleRing_iff_isExactAlgebra`, `isSemisimpleRing_exact_tfae`: equivalence between semisimplicity, projectivity of all simple left modules, projectivity of all left modules, and exactness (`IsExactAlgebra`).
- `IsArtinianRing.isSemisimpleRing_iff_hasNoNilpotentIdeals`, `IsArtinianRing.isSemisimpleRing_iff_isFiniteProductOfSimpleRings`, `IsArtinianRing.exact_tfae`, `hasNoNilpotentIdeals_of_tensorProduct`, `isSemisimpleRing_of_tensorProduct`, `isExactAlgebra_of_tensorProduct`: Coulembier–Stroiński–Zorman five-way equivalence for left Artinian rings and the tensor-square criterion over a field.
- `IsIndecomposableRing`, `isIndecomposableRing_iff_centralIdempotents`, `CommRing.isIndecomposableRing_iff_isIndecomposableModule_self`, `IsSimpleRing.isIndecomposableRing`, `Subalgebra.isSemisimpleRing_of_isSemisimpleRing`, `Ideal.exists_idempotent_of_isSemisimpleRing`, `CommRing.isIndecomposableRing_iff_isSimpleRing_of_isSemisimpleRing`, `CommRing.isIndecomposableRing_iff_isSimpleRing_of_isExactAlgebra`, `Module.faithfullyFlat_of_isSemisimpleRing_of_isIndecomposableRing`, `Module.faithfullyFlat_of_isExactAlgebra_of_isIndecomposableRing`: indecomposable semirings and rings, `TauCeti` bridges, idempotent generators of ideals in commutative semisimple rings, and faithful flatness of nontrivial modules over commutative indecomposable exact algebras.

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras Over Commutative Rings*


### Left Generalized V-Rings, Semisimple Projectivity, and the Socle Dichotomy

`PaperLib.RingTheory.SimpleModule.GVRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SimpleModule/GVRing.lean) · 20 public theorems · 1 definitions · 364 lines

Let `R` be an associative unital ring. Generalizing both semisimple rings and left V-rings (rings over which every simple left module is injective), Ramamurthi and Rangaswamy introduced *left generalized V-rings* (*left GV-rings*): rings over which every simple left `R`-module is either projective or injective (`Ring.IsLeftGVRing`).

**Main declarations**

- `Submodule.exists_maximal_inf_eq_bot`: existence of a submodule maximal among those meeting a given submodule trivially.
- `Ring.IsLeftGVRing`, `Ring.isLeftGVRing_def`, `Ring.isLeftGVRing_iff`, `Ring.IsLeftGVRing.projective_or_injective_of_isSimpleModule`: left GV-rings and their defining dichotomy on simple modules.
- `RingEquiv.isLeftGVRing`, `RingEquiv.isLeftGVRing_iff`: universe-polymorphic ring-equivalence invariance of `Ring.IsLeftGVRing`.
- `Ring.IsLeftGVRing.of_forall_isSimpleModule_injective`, `Ring.IsLeftGVRing.of_isSemisimpleRing`, `Ring.IsLeftGVRing.of_divisionRing`, `Ring.isLeftGVRing_rat`: left V-rings, semisimple rings, division rings, and `ℚ` as left GV-rings.
- `Module.not_injective_zmod_two`, `Module.not_projective_and_not_injective_zmod_two`, `Ring.not_isLeftGVRing_int`: `ZMod 2` is neither projective nor injective over `ℤ`, witnessing `¬ Ring.IsLeftGVRing ℤ`.
- `Ring.map_linearCombination_eq_top_of_maximal_inf_ker_eq_bot`, `Module.exists_rightInverse_linearCombination_of_isSemisimpleModule`, `Module.projective_of_isSemisimpleModule_of_forall_isSimpleModule_projective`: splitting of the free presentation and projectivity of semisimple modules with projective simple submodules.
- `IsSimpleModule.exists_injective_linearMap_range_le_socle_of_projective`, `IsSimpleModule.exists_ne_zero_linearMap_of_projective`, `Ring.IsLeftGVRing.injective_of_forall_linearMap_eq_zero`, `Ring.IsLeftGVRing.injective_of_socle_eq_bot`: socle embedding of projective simple modules and injectivity criteria over left GV-rings.

**Sources**: [Michler & Villamayor 1973](https://doi.org/10.1016/0021-8693(73)90088-4), *On rings whose simple modules are injective*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Faith 1967](https://doi.org/10.1007/bfb0074319), *Lectures on Injective Modules and Quotient Rings*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*


### Functoriality, Submodule Traces, Direct Sums, and Essentiality of the Module Socle

`PaperLib.RingTheory.SimpleModule.Socle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SimpleModule/Socle.lean) · 29 public theorems · 1 definitions · 302 lines

Let `R` be a ring and `M` be a left `R`-module. Building on `TauCeti.socle R M` from `TauCeti.RingTheory.SimpleModule.Socle` and `TauCeti.IsEssential` from `TauCeti.Algebra.Module.Submodule.Essential`, we establish the lattice, functorial, product, direct-sum, and essentiality properties of the module socle:

- **Order and zero characterizations**: explicit supremum formula (`TauCeti.socle_eq_sSup`), least-upper-bound equivalence (`TauCeti.socle_le_iff`), and vanishing criteria (`TauCeti.socle_eq_bot_iff`, `TauCeti.socle_eq_bot_of_subsingleton`).
- **Submodule traces and idempotence**: compatibility with submodule inclusion and restriction (`TauCeti.comap_subtype_socle`, `TauCeti.map_subtype_socle`) and idempotence of the socle operator (`TauCeti.map_subtype_socle_socle`).
- **Essentiality**: every essential submodule contains the socle (`TauCeti.IsEssential.socle_le`), and over an atomic submodule lattice essentiality is equivalent to containing the socle (`TauCeti.isEssential_iff_socle_le`), making the socle itself essential (`TauCeti.isEssential_socle`).
- **Functoriality and full invariance**: images of simple modules lie in the socle (`TauCeti.range_le_socle_of_isSimpleModule`), linear maps preserve socles (`TauCeti.map_socle_le`, `TauCeti.socle_le_comap`), the socle is fully invariant (`TauCeti.isFullyInvariant_socle`), and linear equivalences induce canonical socle equivalences (`TauCeti.socle_map_equiv`, `TauCeti.map_socle_linearEquiv`, `TauCeti.socleEquiv`, `TauCeti.socleEquiv_def`, `TauCeti.coe_socleEquiv_apply`, `TauCeti.coe_socleEquiv_symm_apply`, `TauCeti.socleEquiv_refl`, `TauCeti.socleEquiv_trans`, `TauCeti.socleEquiv_symm`).
- **Products, direct sums, and concrete witnesses**: commutation with binary products and coordinatewise direct-sum membership (`TauCeti.socle_prod`, `TauCeti.mem_socle_prod_iff`, `TauCeti.mem_socle_dfinsupp_iff`, `TauCeti.mem_socle_finsupp_iff`), together with division-ring and integer witnesses (`TauCeti.socle_self_of_divisionRing`, `TauCeti.socle_rat`, `TauCeti.socle_int`).

**Main declarations**

- `TauCeti.socle_eq_sSup`, `TauCeti.socle_le_iff`, `TauCeti.socle_eq_bot_iff`: lattice supremum and vanishing characterizations of `TauCeti.socle R M`.
- `TauCeti.comap_subtype_socle`, `TauCeti.map_subtype_socle`, `TauCeti.map_subtype_socle_socle`: submodule trace formulas and idempotence of the socle.
- `TauCeti.IsEssential.socle_le`, `TauCeti.isEssential_iff_socle_le`, `TauCeti.isEssential_socle`: comparison between essential submodules and the socle.
- `TauCeti.map_socle_le`, `TauCeti.isFullyInvariant_socle`, `TauCeti.socleEquiv`: functoriality, full invariance, and induced linear equivalence on socles.
- `TauCeti.socle_prod`, `TauCeti.mem_socle_dfinsupp_iff`, `TauCeti.mem_socle_finsupp_iff`: binary product and direct-sum characterizations of the socle.
- `TauCeti.socle_self_of_divisionRing`, `TauCeti.socle_rat`, `TauCeti.socle_int`: concrete nontrivial witnesses with top and bottom socles.

**Sources**: [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Kaplansky's Theorem, Singular Simple Modules, and Commutative Regularity

`PaperLib.RingTheory.SimpleModule.VonNeumann` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/SimpleModule/VonNeumann.lean) · 21 public theorems · 1 definitions · 690 lines

Let `R` be a commutative ring. Building on singular submodules and essential quotient criteria (`PaperLib.RingTheory.Submodule.EssentialSocle`), left GV-rings (`PaperLib.RingTheory.SimpleModule.GVRing`), and von Neumann regular rings (`PaperLib.Topology.Separation.PSpace`, `PaperLib.RingTheory.Semisimple.Homological`), this module establishes the ideal-idempotence, essential-ideal-idempotence, homological, singular-simple, GV-ring, and essential-quotient Jacobson-radical characterizations of commutative von Neumann regular rings, together with nonsingularity of projective simple ideals, vanishing of square-zero Jacobson radicals in commutative hereditary rings, and concrete finite-ring witnesses:

- **Ideal-square and essential-ideal-square idempotence, quotients, and nonsingularity**: a commutative ring `R` is von Neumann regular if and only if `I ^ 2 = I` for every ideal `I` (`Ring.isVonNeumannRegular_iff_forall_ideal_sq_eq`), if and only if `E ^ 2 = E` for every essential ideal `E` (`Ring.isVonNeumannRegular_iff_forall_isEssential_ideal_sq_eq`); every quotient `R ⧸ I` is von Neumann regular (`Ring.isVonNeumannRegular_quotient`); and `R` is nonsingular (`Ring.isLeftNonsingular_of_isVonNeumannRegular`).
- **Kaplansky's V-ring theorem**: over a commutative von Neumann regular ring `R`, every simple `R`-module is injective (`Ring.IsVonNeumannRegular.injective_of_isSimpleModule`), and injectivity of all simple quotients `R ⧸ m` at maximal ideals `m`—equivalently injectivity of all simple `R`-modules in `Type u`—characterizes commutative von Neumann regularity (`Ring.isVonNeumannRegular_iff_forall_quotient_isMaximal_injective`, `Ring.isVonNeumannRegular_iff_forall_isSimpleModule_injective`).
- **Projective-singular dichotomy, commutative GV-rings, and essential quotient radicals**: every simple module `S` over a commutative ring `R` satisfies `Module.Projective R S ∨ Module.singularSubmodule R S = ⊤` (`IsSimpleModule.projective_or_singularSubmodule_eq_top_of_commRing`), and every projective simple `R`-module is injective (`IsSimpleModule.injective_of_projective_of_commRing`). Hence `R` is von Neumann regular iff every simple `R`-module `S` with `Module.singularSubmodule R S = ⊤` is injective (`Ring.isVonNeumannRegular_iff_forall_singular_isSimpleModule_injective`), iff `R` is a left GV-ring (`Ring.isVonNeumannRegular_iff_isLeftGVRing`), iff `R` is nonsingular and `Module.jacobson R (R ⧸ K) = ⊥` for every essential ideal `K` (`Ring.isVonNeumannRegular_iff_isLeftNonsingular_and_forall_isEssential_jacobson`).
- **Projective simple ideals, hereditary Jacobson radicals, and `ZMod` witnesses**: over a commutative ring `R`, no projective simple ideal `I` satisfies `Module.singularSubmodule R I = ⊤` (`Ideal.singularSubmodule_ne_top_of_isSimpleModule_of_projective`, `Ideal.singularSubmodule_ne_top_of_isSimpleModule_of_forall_projective`), and if every ideal of `R` is projective and `Ring.jacobson R ^ 2 = ⊥` then `Ring.jacobson R = ⊥` (`Ring.jacobson_eq_bot_of_forall_ideal_projective_of_sq_eq_bot`); concrete witnesses are verified on `ZMod 6` and `(ZMod 4) ⧸ Ideal.span {2}`.

**Main declarations**

- `Ring.isVonNeumannRegular_iff_forall_ideal_sq_eq`, `Ring.isVonNeumannRegular_iff_forall_isEssential_ideal_sq_eq`, `Ring.isVonNeumannRegular_quotient`, `Ring.isLeftNonsingular_of_isVonNeumannRegular`.
- `Ring.IsVonNeumannRegular.injective_of_isSimpleModule`, `Ring.isVonNeumannRegular_iff_forall_quotient_isMaximal_injective`, `Ring.isVonNeumannRegular_iff_forall_isSimpleModule_injective`.
- `IsSimpleModule.projective_or_singularSubmodule_eq_top_of_commRing`, `IsSimpleModule.injective_of_projective_of_commRing`, `Ring.isVonNeumannRegular_iff_forall_singular_isSimpleModule_injective`, `Ring.isVonNeumannRegular_iff_isLeftGVRing`, `Ring.isVonNeumannRegular_iff_isLeftNonsingular_and_forall_isEssential_jacobson`.
- `Ideal.singularSubmodule_ne_top_of_isSimpleModule_of_projective`, `Ideal.singularSubmodule_ne_top_of_isSimpleModule_of_forall_projective`, `Ring.jacobson_eq_bot_of_forall_ideal_projective_of_sq_eq_bot`.
- `Ring.isVonNeumannRegular_zmod_six`, `Ring.not_isLeftGVRing_zmod_four`, `Ideal.isMaximal_span_two_zmod_four`, `Module.isSimpleModule_quotient_span_two_zmod_four`, `Module.singularSubmodule_quotient_span_two_zmod_four_eq_top`, `Module.not_injective_quotient_span_two_zmod_four`.

**Sources**: [Michler & Villamayor 1973](https://doi.org/10.1016/0021-8693(73)90088-4), *On rings whose simple modules are injective*; [Goodearl 1979](https://openalex.org/W1603686988), *Von Neumann Regular Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Faith 1967](https://doi.org/10.1007/bfb0074319), *Lectures on Injective Modules and Quotient Rings*


