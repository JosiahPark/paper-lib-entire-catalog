# Lie Rinehart Algebra

Area `PaperLib.Algebra.LieRinehartAlgebra` of DeepMind's PaperLib: 9 modules, 484 public theorems, 151 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic/Action` | 38 | Trivial-Anchor and Transformation Lie–Rinehart Algebras |
| `Basic/Equiv` | 59 | Left-Slot Leibniz Rule, Morphisms, and Equivalences of Lie–Rinehart Algebras |
| `Basic/Ideal` | 49 | Lie–Rinehart Subalgebra and Ideal Lattices, Isotropy, Quotients, and First Isomorphism |
| `Bott` | 78 | Bott Representations, Atiyah Derivations, and Lie–Rinehart Bott Connections |
| `Connection/Curvature` | 43 | `(A, L)`-Connections, Affine Torsors, Tensorial Curvature, and Flat Modules |
| `Connection/Module` | 32 | Lie–Rinehart Modules, Invariant Submodules, Quotients, and Module Homomorphisms |
| `Connection/Tensor` | 23 | Internal `Hom`, Dual, Endomorphism, and Tensor Product Connections and Bianchi Identity |
| `DeRham` | 73 | Chevalley–Eilenberg–de Rham Calculus, Cartan Identities, and Cohomology of Lie–Rinehart Algebras |
| `EnvelopingAlgebra` | 89 | Rinehart Universal Enveloping Algebras, Order Filtrations, and Ore Specializations |

### Trivial-Anchor and Transformation Lie–Rinehart Algebras

`PaperLib.Algebra.LieRinehartAlgebra.Basic.Action` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieRinehartAlgebra/Basic/Action.lean) · 38 public theorems · 19 definitions · 660 lines

Building on `PaperLib.Algebra.LieRinehartAlgebra.Basic.Ideal`, this module constructs the two canonical families of Lie–Rinehart algebras over arbitrary commutative rings `R` and `A` together with `[Nontrivial R]` separation witnesses:

1. **Trivial-anchor Lie–Rinehart algebras**: `LieRinehartAlgebra.Trivial R g` equipping any Lie `R`-algebra `g` with zero anchor on `R` and equivalence `Trivial.lieEquiv`.
2. **Semidirect transformation algebras**: `LieRinehartAlgebra.Action A α` (`A ⋊_α g`) on `A ⊗[R] g` for any Lie `R`-algebra action `α : g →ₗ⁅R⁆ Derivation R A A`, with universal property `Action.liftHomEquiv` and comparison `Action.zeroEquivTrivial`.
3. **Non-vacuity and separation witnesses**: `derivationLineLieHom`, `polynomialDerivativeAction`, non-abelianness `lie_polynomialDerivativeAction_ne_zero`, and positive/negative isotropy witnesses over `[Nontrivial R]`.

**Main declarations**

- `LieRinehartAlgebra.Trivial`, `LieRinehartAlgebra.Trivial.lieEquiv`, `LieRinehartAlgebra.Action`, `LieRinehartAlgebra.Action.tmul`, `LieRinehartAlgebra.Action.inlLie`, `LieRinehartAlgebra.Action.liftHomEquiv`, `LieRinehartAlgebra.Action.zeroEquivTrivial`
- `LieRinehartAlgebra.derivationLineLieHom`, `LieRinehartAlgebra.polynomialDerivativeAction`, `LieRinehartAlgebra.lie_polynomialDerivativeAction_ne_zero`, `LieRinehartAlgebra.notMem_isotropy_polynomialDerivativeAction`, `LieRinehartAlgebra.exists_ne_zero_mem_isotropy_trivial`

**Sources**: [Mackenzie 2005](https://doi.org/10.1017/cbo9781107325883), *General Theory of Lie Groupoids and Lie Algebroids*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Rinehart 1963](https://doi.org/10.1090/s0002-9947-1963-0154906-3), *Differential Forms on General Commutative Algebras*; [Huebschmann 1990](https://doi.org/10.1515/crll.1990.408.57), *Poisson cohomology and quantization*; [Liu, Weinstein & Xu 1997](https://doi.org/10.4310/jdg/1214459842), *Manin triples for Lie bialgebroids*


### Left-Slot Leibniz Rule, Morphisms, and Equivalences of Lie–Rinehart Algebras

`PaperLib.Algebra.LieRinehartAlgebra.Basic.Equiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieRinehartAlgebra/Basic/Equiv.lean) · 59 public theorems · 8 definitions · 357 lines

Building on `Mathlib.Algebra.LieRinehartAlgebra.Defs`, this module develops the basic Leibniz identities, morphism API, and bundled equivalence infrastructure for Lie–Rinehart rings and Lie–Rinehart algebras `(R, A, L)` over arbitrary commutative rings `R` and `A`:

1. **Left-slot Leibniz identity and unit annihilation**: `LieRinehartRing.smul_lie_left` and `LieRinehartRing.lie_one_right`.
2. **Morphism API**: extensionality and evaluation normal forms on `LieRinehartAlgebra.Hom`, base-preserving `A`-linearity (`LieRinehartAlgebra.Hom.toBaseLinearMap`), and anchor intertwining (`LieRinehartAlgebra.Hom.anchor_comp`).
3. **Lie–Rinehart equivalences**: bundled equivalences `LieRinehartAlgebra.Equiv` (`L₁ ≃ₗ⁅σ⁆ L₂`) over `σ : A₁ ≃ₐ[R] A₂`, reflexivity, symmetry, transitivity, `A`-linear equivalences `Equiv.toLinearEquiv`, and `Equiv.ofBijective`.

**Main declarations**

- `LieRinehartRing.smul_lie_left`, `LieRinehartRing.lie_one_right`
- `LieRinehartAlgebra.Hom.ext`, `LieRinehartAlgebra.Hom.toBaseLinearMap`, `LieRinehartAlgebra.Hom.anchor_comp`
- `LieRinehartAlgebra.Equiv`, `LieRinehartAlgebra.Equiv.refl`, `LieRinehartAlgebra.Equiv.symm`, `LieRinehartAlgebra.Equiv.trans`, `LieRinehartAlgebra.Equiv.ofBijective`, `LieRinehartAlgebra.Equiv.toLinearEquiv`

**Sources**: [Mackenzie 2005](https://doi.org/10.1017/cbo9781107325883), *General Theory of Lie Groupoids and Lie Algebroids*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Rinehart 1963](https://doi.org/10.1090/s0002-9947-1963-0154906-3), *Differential Forms on General Commutative Algebras*; [Huebschmann 1990](https://doi.org/10.1515/crll.1990.408.57), *Poisson cohomology and quantization*; [Huebschmann 1998](https://doi.org/10.5802/aif.1624), *Lie-Rinehart algebras, Gerstenhaber algebras and Batalin-Vilkovisky algebras*


### Lie–Rinehart Subalgebra and Ideal Lattices, Isotropy, Quotients, and First Isomorphism

`PaperLib.Algebra.LieRinehartAlgebra.Basic.Ideal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieRinehartAlgebra/Basic/Ideal.lean) · 49 public theorems · 13 definitions · 592 lines

Building on `PaperLib.Algebra.LieRinehartAlgebra.Basic.Equiv` and `Mathlib.Algebra.LieRinehartAlgebra.Subalgebra`, this module develops the lattice-theoretic and quotient theory of Lie–Rinehart rings and algebras `(R, A, L)` over arbitrary commutative rings:

1. **Complete subalgebra lattice, images, and preimages**: `LieRinehartSubalgebra.instCompleteLattice` together with `LieRinehartAlgebra.Hom.range` and `LieRinehartAlgebra.Hom.comap`.
2. **Vertical ideals and isotropy Lie `A`-algebra**: `LieRinehartIdeal A L` with its complete lattice `LieRinehartIdeal.instCompleteLattice` whose top element is the anchor kernel `LieRinehartAlgebra.isotropy A L`, equipped with its `LieAlgebra A` structure `LieRinehartAlgebra.instLieAlgebraIsotropy`.
3. **Quotients and First Isomorphism Theorem**: quotient Lie–Rinehart algebras `LieRinehartIdeal.Quotient` (`L ⧸ I`), canonical projection `LieRinehartIdeal.mkQ`, universal property `LieRinehartIdeal.liftQEquiv`, morphism kernels `LieRinehartAlgebra.Hom.ker`, and `LieRinehartAlgebra.Hom.quotKerEquivRange`.

**Main declarations**

- `LieRinehartSubalgebra.instCompleteLattice`, `LieRinehartAlgebra.Hom.range`, `LieRinehartAlgebra.Hom.comap`, `LieRinehartAlgebra.Hom.ker`, `LieRinehartAlgebra.Hom.quotKerEquivRange`
- `LieRinehartIdeal`, `LieRinehartIdeal.instCompleteLattice`, `LieRinehartAlgebra.isotropy`, `LieRinehartAlgebra.instLieAlgebraIsotropy`, `LieRinehartIdeal.Quotient`, `LieRinehartIdeal.instHasQuotient`, `LieRinehartIdeal.mkQ`, `LieRinehartIdeal.liftQEquiv`

**Sources**: [Mackenzie 2005](https://doi.org/10.1017/cbo9781107325883), *General Theory of Lie Groupoids and Lie Algebroids*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Rinehart 1963](https://doi.org/10.1090/s0002-9947-1963-0154906-3), *Differential Forms on General Commutative Algebras*; [Huebschmann 1990](https://doi.org/10.1515/crll.1990.408.57), *Poisson cohomology and quantization*; [Huebschmann 1998](https://doi.org/10.5802/aif.1624), *Lie-Rinehart algebras, Gerstenhaber algebras and Batalin-Vilkovisky algebras*


### Bott Representations, Atiyah Derivations, and Lie–Rinehart Bott Connections

`PaperLib.Algebra.LieRinehartAlgebra.Bott` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieRinehartAlgebra/Bott.lean) · 78 public theorems · 26 definitions · 1,006 lines

Building on `Mathlib.Algebra.Lie.Normalizer`, `Mathlib.Algebra.LieRinehartAlgebra`, and `PaperLib.Algebra.LieRinehartAlgebra.{Basic,Connection,DeRham}`, this module develops:

1. **Lie-algebra Bott representation & normalizer–flat equivalence**: `K.bottQuotient` (`L ⧸ K.toLieSubmodule`) with `K.bottAction`, invariant submodule `K.flatQuotient`, Lie equivalence `K.quotientNormalizerLieEquivFlat`, and functorial maps `mapBottQuotient`, `mapFlatQuotient`.
2. **Atiyah derivations & flat connections**: `AtiyahDerivation R A E` as a Lie–Rinehart algebra with anchor `symbol`, plus `Connection.toAtiyah` and `Connection.flatEquivAtiyahHom`.
3. **Lie–Rinehart Bott connection & naturality**: flat `K.bottConnection`, square-zero `bottConnection_extDeriv_extDeriv`, `K.bottAtiyahHom`, `K.flatSections`, naturality (`mapQuotient_bottConnection`, `bottAtiyahHom_naturality_equiv`, `mapFlatSections`), and `[Nontrivial R]` witnesses.

**Main declarations**

- `LieSubalgebra.{bottQuotient,bottAction,flatQuotient,mk_mem_flatQuotient_iff,idealInNormalizer, quotientNormalizerLieEquivFlat,lie_mk_eq_mk_lie,mapBottQuotient,mapFlatQuotient}`
- `AtiyahDerivation`, `AtiyahDerivation.{instLieRinehartAlgebra,ofEndA,mapEquiv}`, `LieRinehartAlgebra.Connection.{toAtiyah,isFlat_iff_toAtiyah_lie,flatEquivAtiyahHom}`
- `LieRinehartSubalgebra.{bottConnection,isFlat_bottConnection,bottConnection_extDeriv_extDeriv, bottAtiyahHom,flatSections,flatSectionsLieEquiv,mapQuotient,mapQuotient_bottConnection, bijective_mapQuotient_of_surjective_comap,bottAtiyahHom_naturality_equiv,mapFlatSections}`

**Sources**: [Mackenzie 2005](https://doi.org/10.1017/cbo9781107325883), *General Theory of Lie Groupoids and Lie Algebroids*; [Varadarajan 1984](https://doi.org/10.1007/978-1-4612-1126-6), *Lie Groups, Lie Algebras, and Their Representations*; [Bott 1972](https://doi.org/10.1007/bfb0058509), *Lectures on characteristic classes and foliations*; [Atiyah 1957](https://doi.org/10.1090/s0002-9947-1957-0086359-5), *Complex Analytic Connections in Fibre Bundles*; [Vitagliano 2013](https://doi.org/10.1142/s0219199714500072), *On the strong homotopy Lie-Rinehart algebra of a foliation*; [Huebschmann 1990](https://doi.org/10.1515/crll.1990.408.57), *Poisson cohomology and quantization*


### `(A, L)`-Connections, Affine Torsors, Tensorial Curvature, and Flat Modules

`PaperLib.Algebra.LieRinehartAlgebra.Connection.Curvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieRinehartAlgebra/Connection/Curvature.lean) · 43 public theorems · 14 definitions · 455 lines

Building on `PaperLib.Algebra.LieRinehartAlgebra.Connection.Module`, this module develops first-order `(A, L)`-connections, their affine space structure, tensorial curvature `2`-forms, and the dictionary between flat connections and Lie–Rinehart representations:

1. **`(A, L)`-connections and affine torsor structure**: `LieRinehartAlgebra.Connection R A L M`, canonical connections `Connection.ofLieRinehartModule`, `Connection.self`, and `Connection.finsupp`, and the `AddTorsor` structure over `L →ₗ[A] Module.End A M`.
2. **Curvature operator and flat module dictionary**: `Connection.curvatureEnd`, `Connection.IsFlat`, induced module instances `IsFlat.toLieRingModule`, `IsFlat.toLieModule`, `IsFlat.toLieRinehartModule`, and `Connection.flatEquivLieRep`.
3. **Alternating curvature `2`-form and canonical flatness**: `Connection.curvatureBilinear`, `Connection.curvature` in `L [⋀^Fin 2]→ₗ[A] Module.End A M`, `isFlat_iff_curvature_eq_zero`, `isFlat_self`, and `isFlat_finsupp`.

**Main declarations**

- `LieRinehartAlgebra.Connection`, `LieRinehartAlgebra.Connection.ofLieRinehartModule`, `LieRinehartAlgebra.Connection.self`, `LieRinehartAlgebra.Connection.finsupp`, `LieRinehartAlgebra.Connection.vsub`, `LieRinehartAlgebra.Connection.vadd`, `LieRinehartAlgebra.Connection.instAddTorsor`
- `LieRinehartAlgebra.Connection.curvatureEnd`, `LieRinehartAlgebra.Connection.curvatureBilinear`, `LieRinehartAlgebra.Connection.curvature`, `LieRinehartAlgebra.Connection.IsFlat`, `LieRinehartAlgebra.Connection.flatEquivLieRep`

**Sources**: [Mackenzie 2005](https://doi.org/10.1017/cbo9781107325883), *General Theory of Lie Groupoids and Lie Algebroids*; [Berline, Getzler & Vergne 1992](https://doi.org/10.1007/978-3-642-58088-8), *Heat Kernels and Dirac Operators*; [Rinehart 1963](https://doi.org/10.1090/s0002-9947-1963-0154906-3), *Differential Forms on General Commutative Algebras*; [Huebschmann 1990](https://doi.org/10.1515/crll.1990.408.57), *Poisson cohomology and quantization*; [Atiyah 1957](https://doi.org/10.1090/s0002-9947-1957-0086359-5), *Complex Analytic Connections in Fibre Bundles*


### Lie–Rinehart Modules, Invariant Submodules, Quotients, and Module Homomorphisms

`PaperLib.Algebra.LieRinehartAlgebra.Connection.Module` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieRinehartAlgebra/Connection/Module.lean) · 32 public theorems · 11 definitions · 397 lines

This module develops the representation-theoretic foundation of Lie–Rinehart rings `(A, L)` over arbitrary commutative rings `A`:

1. **Lie–Rinehart modules**: `LieRinehartModule A L M`, canonical self-action `LieRinehartModule.instSelf`, and restriction to subalgebras `LieRinehartModule.instSubalgebra`.
2. **Invariant submodules and quotients**: `LieRinehartSubmodule A L M` with its complete lattice `LieRinehartSubmodule.instCompleteLattice`, restricted module instances, and quotients `LieRinehartSubmodule.Quotient` (`M ⧸ N`).
3. **Equivariant module homomorphisms**: `LieRinehartModuleHom A L M₁ M₂` with identity, composition, submodule inclusions `subtype`, quotient projections `mkQ`, `ker`, and `range`.

**Main declarations**

- `LieRinehartModule`, `LieRinehartModule.instSelf`, `LieRinehartModule.instSubalgebra`
- `LieRinehartSubmodule`, `LieRinehartSubmodule.instCompleteLattice`, `LieRinehartSubmodule.Quotient`, `LieRinehartSubmodule.instHasQuotient`
- `LieRinehartModuleHom`, `LieRinehartModuleHom.id`, `LieRinehartModuleHom.comp`, `LieRinehartModuleHom.subtype`, `LieRinehartModuleHom.mkQ`, `LieRinehartModuleHom.ker`, `LieRinehartModuleHom.range`

**Sources**: [Mackenzie 2005](https://doi.org/10.1017/cbo9781107325883), *General Theory of Lie Groupoids and Lie Algebroids*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Rinehart 1963](https://doi.org/10.1090/s0002-9947-1963-0154906-3), *Differential Forms on General Commutative Algebras*; [Huebschmann 1990](https://doi.org/10.1515/crll.1990.408.57), *Poisson cohomology and quantization*


### Internal `Hom`, Dual, Endomorphism, and Tensor Product Connections and Bianchi Identity

`PaperLib.Algebra.LieRinehartAlgebra.Connection.Tensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieRinehartAlgebra/Connection/Tensor.lean) · 23 public theorems · 5 definitions · 394 lines

Building on `PaperLib.Algebra.LieRinehartAlgebra.Connection.Curvature`, this module constructs functorial connection operations on `Hom`, dual, endomorphism, and tensor product modules, proves the Maurer–Cartan gauge-shift formula and the Bianchi identity, and provides `[Nontrivial R]` flat vs. curved separation witnesses:

1. **Internal `Hom` and endomorphism connections**: `Connection.hom`, `Connection.curvatureEnd_hom`, `Connection.endConnection`, the Maurer–Cartan shift `Connection.curvatureEnd_vadd`, and the Bianchi identity `Connection.bianchi_identity`.
2. **Dual and tensor product connections**: `Connection.dual`, `Connection.curvatureEnd_dual`, `Connection.tensorProduct`, uniqueness `Connection.eq_tensorProduct_of_tmul`, and `Connection.curvatureEnd_tensorProduct`.
3. **`[Nontrivial R]` curved vs. flat separation witnesses**: `LieRinehartAlgebra.twistedMvPolyConnection` on `MvPolynomial (Fin 2) R`, `not_isFlat_twistedMvPolyConnection`, `exists_isFlat_and_exists_not_isFlat`, and `not_lieRinehartModule_zeroAction`.

**Main declarations**

- `LieRinehartAlgebra.Connection.hom`, `LieRinehartAlgebra.Connection.dual`, `LieRinehartAlgebra.Connection.endConnection`, `LieRinehartAlgebra.Connection.curvatureEnd_vadd`, `LieRinehartAlgebra.Connection.bianchi_identity`, `LieRinehartAlgebra.Connection.tensorProduct`, `LieRinehartAlgebra.Connection.curvatureEnd_tensorProduct`
- `LieRinehartAlgebra.twistedMvPolyConnection`, `LieRinehartAlgebra.not_isFlat_twistedMvPolyConnection`, `LieRinehartAlgebra.exists_isFlat_and_exists_not_isFlat`, `LieRinehartAlgebra.not_lieRinehartModule_zeroAction`

**Sources**: [Mackenzie 2005](https://doi.org/10.1017/cbo9781107325883), *General Theory of Lie Groupoids and Lie Algebroids*; [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Huebschmann 1990](https://doi.org/10.1515/crll.1990.408.57), *Poisson cohomology and quantization*; [Rinehart 1963](https://doi.org/10.1090/s0002-9947-1963-0154906-3), *Differential Forms on General Commutative Algebras*; [Atiyah 1957](https://doi.org/10.1090/s0002-9947-1957-0086359-5), *Complex Analytic Connections in Fibre Bundles*


### Chevalley–Eilenberg–de Rham Calculus, Cartan Identities, and Cohomology of Lie–Rinehart Algebras

`PaperLib.Algebra.LieRinehartAlgebra.DeRham` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieRinehartAlgebra/DeRham.lean) · 73 public theorems · 25 definitions · 1,035 lines

Building on `PaperLib.Algebra.LieRinehartAlgebra.Basic` and `PaperLib.Algebra.LieRinehartAlgebra.Connection`, this module develops the graded differential calculus and cohomology of Lie–Rinehart algebras `(R, A, L)` over arbitrary commutative rings `R` and `A` without field, characteristic, or projectivity assumptions:

1. **Scalar restriction of alternating maps and interior contraction**: scalar-tower compatibility and `R`-linear restriction from `M [⋀^ι]→ₗ[A] N` to `M [⋀^ι]→ₗ[R] N`, together with the `A`-bilinear contraction operator `ι_x` on `L [⋀^Fin (n + 1)]→ₗ[A] M`.
2. **Covariant Lie derivative and Cartan commutators**: covariant Lie derivatives `L^∇_x` along an `(A, L)`-connection `conn`, contraction commutators `[L^∇_x, ι_y] = ι_{⁅x, y⁆}`, `A`-scaling identities, and the curvature commutator formula `[L^∇_x, L^∇_y] - L^∇_{⁅x, y⁆} = R_∇(x, y)`.
3. **Palais's covariant exterior derivative, Cartan's magic formula, and Chevalley formula**: inductive construction of `d^∇_n` via `AlternatingMap.uncurryLeft`, Cartan's magic formula `ι_x d^∇ + d^∇ ι_x = L^∇_x`, the `A`-Leibniz rule, and the denominator-free Chevalley–Eilenberg–Rinehart alternating sum formula in all characteristics.
4. **Curvature obstruction, differential Bianchi identity, Rinehart cohomology, comparison, pullback, and Kähler duality**: flatness characterization `d^∇_1 ∘ d^∇_0 = 0`, the unconditional differential Bianchi identity `d^{∇^{\mathrm{End}}}_2 R_∇ = 0`, the flat square-zero complex, Rinehart cohomology and degree-`0` invariants/constants, comparison with `TauCeti.LieModule.Cohomology`, contravariant pullbacks along morphisms and equivalences, the universal Kähler `1`-form comparison `Ω[A⁄R] →ₗ[A] (L [⋀^Fin 1]→ₗ[A] A)`, and `[Nontrivial R]` separation witnesses.

**Main declarations**

- `AlternatingMap.restrictScalars`, `AlternatingMap.restrictScalarsLinearMap`, `AlternatingMap.restrictScalars_injective`
- `LieRinehartAlgebra.interiorProd`, `LieRinehartAlgebra.interiorProd_self_eq_zero`, `LieRinehartAlgebra.interiorProd_anticomm`
- `LieRinehartAlgebra.Connection.lieDeriv`, `LieRinehartAlgebra.Connection.curryLeft_lieDeriv`, `LieRinehartAlgebra.Connection.lieDeriv_smul_left`, `LieRinehartAlgebra.Connection.lieDeriv_commutator_apply`, `LieRinehartAlgebra.Connection.IsFlat.lieDeriv_lie`
- `LieRinehartAlgebra.Connection.extDeriv`, `LieRinehartAlgebra.Connection.curryLeft_extDeriv_zero`, `LieRinehartAlgebra.Connection.curryLeft_extDeriv_succ`, `LieRinehartAlgebra.Connection.interiorProd_add_extDeriv_interiorProd`, `LieRinehartAlgebra.Connection.extDeriv_smul`, `LieRinehartAlgebra.Connection.extDeriv_succ_apply`
- `LieRinehartAlgebra.Connection.extDeriv_one_extDeriv_zero_apply`, `LieRinehartAlgebra.Connection.isFlat_iff_extDeriv_comp_zero`, `LieRinehartAlgebra.Connection.extDeriv_curvature`, `LieRinehartAlgebra.Connection.IsFlat.lieDeriv_extDeriv`, `LieRinehartAlgebra.Connection.IsFlat.extDeriv_extDeriv`
- `LieRinehartAlgebra.deRhamDeriv`, `LieRinehartAlgebra.cochainComplex`, `LieRinehartAlgebra.cohomology`, `LieRinehartAlgebra.invariantsSubmodule`, `LieRinehartAlgebra.kerDeRhamDerivZeroEquiv`, `LieRinehartAlgebra.constantsSubalgebra`, `LieRinehartAlgebra.restrictScalars_deRhamDeriv`, `LieRinehartAlgebra.toChevalleyEilenberg`, `LieRinehartAlgebra.cohomologyToLieCohomology`, `LieRinehartAlgebra.pullback`, `LieRinehartAlgebra.Equiv.pullbackEquiv`, `LieRinehartAlgebra.kaehlerToOneForm`

**Sources**: [Mackenzie 2005](https://doi.org/10.1017/cbo9781107325883), *General Theory of Lie Groupoids and Lie Algebroids*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Rinehart 1963](https://doi.org/10.1090/s0002-9947-1963-0154906-3), *Differential Forms on General Commutative Algebras*; [Huebschmann 1990](https://doi.org/10.1515/crll.1990.408.57), *Poisson cohomology and quantization*; [Palais 1961](https://doi.org/10.1090/pspum/003/0125867), *The cohomology of Lie rings*; [Huebschmann 1998](https://doi.org/10.5802/aif.1624), *Lie-Rinehart algebras, Gerstenhaber algebras and Batalin-Vilkovisky algebras*


### Rinehart Universal Enveloping Algebras, Order Filtrations, and Ore Specializations

`PaperLib.Algebra.LieRinehartAlgebra.EnvelopingAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/LieRinehartAlgebra/EnvelopingAlgebra.lean) · 89 public theorems · 30 definitions · 1,069 lines

Building on `PaperLib.Algebra.LieRinehartAlgebra.Basic`, `PaperLib.Algebra.LieRinehartAlgebra.Connection`, and `PaperLib.Algebra.OreExtension.SigmaDerivation`, this module constructs the Rinehart universal enveloping algebra `V(A, L)` (`LieRinehartAlgebra.EnvelopingAlgebra R A L`) of any Lie–Rinehart `R`-algebra `(R, A, L)` over arbitrary commutative rings `R` and `A` without field, characteristic, or projectivity assumptions:

1. **Admissible Rinehart pairs and universal enveloping algebra `V(A, L)`**: `EnvelopingPair`, `EnvelopingAlgebra` as the quotient of `TensorAlgebra R (A × L)` by the five Rinehart relations, `ιA`, `ιL`, universal mapping equivalence `liftEquiv`, algebra generation, `induction`, functoriality (`map`, `mapEquiv`), `actionAlgHom`, and unconditional injectivity `ιA_injective`.
2. **Order filtration, principal-symbol commutativity, and enveloping module dictionary**: `orderFiltration`, monotonicity, right `ιA`-stability, multiplicativity, exhaustiveness `iSup_orderFiltration_eq_top`, principal-symbol commutativity `commutator_mem_orderFiltration`, and `flatConnectionEquivAlgHom` classifying flat `(A, L)`-connections on `M`.
3. **Classical Lie enveloping and differential-operator Ore extension isomorphisms**: `trivialAlgEquiv` onto `UniversalEnvelopingAlgebra R g`, `actionDerivationOreAlgEquiv` onto `TauCeti.OreExtension (AlgHom.id R A) D.toSigmaDerivation`, `ιL_actionDerivation_injective`, left `A`-monomial basis `actionDerivationBasis`, and `[Nontrivial R]` noncommutativity.

**Main declarations**

- `EnvelopingPair`, `EnvelopingPair.toLieHom`, `EnvelopingPair.ofLieHom`, `EnvelopingRel`, `EnvelopingAlgebra`, `EnvelopingAlgebra.ιA`, `EnvelopingAlgebra.ιL`, `EnvelopingAlgebra.ιLLieHom`, `EnvelopingAlgebra.canonicalPair`, `EnvelopingAlgebra.liftEquiv`
- `EnvelopingAlgebra.hom_ext`, `EnvelopingAlgebra.induction`, `EnvelopingAlgebra.map`, `EnvelopingAlgebra.adjoin_range_ιA_union_ιL`, `EnvelopingAlgebra.mapEquiv`, `EnvelopingAlgebra.actionAlgHom`, `EnvelopingAlgebra.ιA_injective`, `EnvelopingAlgebra.nontrivial_iff`
- `EnvelopingAlgebra.orderFiltration`, `EnvelopingAlgebra.mul_mem_orderFiltration`, `EnvelopingAlgebra.iSup_orderFiltration_eq_top`, `EnvelopingAlgebra.flatConnectionEquivAlgHom`, `EnvelopingAlgebra.commutator_mem_orderFiltration`
- `EnvelopingAlgebra.trivialAlgEquiv`, `EnvelopingAlgebra.actionDerivationOreAlgEquiv`, `EnvelopingAlgebra.actionDerivationBasis`, `EnvelopingAlgebra.ιL_actionDerivation_injective`, `EnvelopingAlgebra.exists_mul_ne_mul_polynomialDerivative`

**Sources**: [Mackenzie 2005](https://doi.org/10.1017/cbo9781107325883), *General Theory of Lie Groupoids and Lie Algebroids*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Rinehart 1963](https://doi.org/10.1090/s0002-9947-1963-0154906-3), *Differential Forms on General Commutative Algebras*; [Huebschmann 1990](https://doi.org/10.1515/crll.1990.408.57), *Poisson cohomology and quantization*; [Palais 1961](https://doi.org/10.1090/pspum/003/0125867), *The cohomology of Lie rings*


