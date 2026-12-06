# Semilinear

Area `PaperLib.RepresentationTheory.Semilinear` of DeepMind's PaperLib: 6 modules, 309 public theorems, 73 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 71 | Semilinear Representations of Monoids and Groups |
| `Descent` | 45 | Hilbert–Speiser Galois Descent Equivalence |
| `GaloisAlgebra` | 39 | Non-Abelian Hilbert's Theorem 90 and the Galois Skew-Algebra Isomorphism |
| `Monoidal` | 58 | Closed Symmetric Monoidal Structure on Semilinear Representations |
| `Schur` | 37 | Semilinear Equivalences, Simple Semilinear Representations, and Schur's Lemma |
| `SkewAlgebra` | 59 | Skew Monoid Algebras, Twisted Reynolds Averaging, and Semilinear Maschke Theory |

### Semilinear Representations of Monoids and Groups

`PaperLib.RepresentationTheory.Semilinear.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Semilinear/Basic.lean) · 71 public theorems · 15 definitions · 964 lines

Let `G` be a monoid acting by semiring endomorphisms on a semiring `A` over a base semiring `k`. An `A`-semilinear representation of `G` on a `(k, A)`-bimodule `V` is a `k`-linear representation `ρ : Representation k G V` satisfying the twisted scalar law `ρ g (a • v) = (g • a) • ρ g v` for all `g : G`, `a : A`, and `v : V`. When `G` is a group, each `g : G` acts on `V` as a bundled semilinear equivalence over `(MulSemiringAction.toRingEquiv G A g).toRingHom`, transporting `A`-bases to `A`-bases and twisting `A`-linear endomorphism traces by `g`.

**Main declarations**

- `Representation.IsSemilinear`: `Prop`-valued typeclass asserting `ρ g (a • v) = (g • a) • ρ g v`.
- `Representation.semilinearMap`: bundled `MulSemiringAction.toRingHom G A g`-semilinear endomorphism.
- `Representation.semilinearEquiv`: bundled semilinear automorphism for `[Group G]`.
- `Representation.basisMapSemilinear`: image of an `A`-basis under `ρ.semilinearEquiv A g`.
- `Representation.trace_eq_smul_trace_of_isSemilinear`: `tr(T') = g • tr(T)` when `T' (ρ g v) = ρ g (T v)`.
- `Representation.ofMulSemiringAction`: `k`-linear, `A`-semilinear representation of `G` on `A`.
- `Representation.semilinearBaseChange`: diagonal `A`-semilinear representation on `A ⊗[k] W`.
- `Representation.scalarExtension`: semilinear scalar extension `A ⊗[k] W` of a trivial `G`-module.
- `Representation.monoidInvariants`: `k`-submodule of `G`-fixed vectors over `[Semiring k]` and `[Monoid G]`, bridging `Representation.invariants`, `FixedPoints.subsemiring`, and `FixedPoints.subalgebra`.
- `Representation.isSemilinearIntertwining_baseChange`: `A`-linear functoriality of `semilinearBaseChange` via `LinearMap.baseChange`.
- `Representation.pi`: pointwise representation on an indexed product `∀ i, V i`.
- `Representation.IsSemilinearSubmodule`: `G`-stability predicate on `Submodule A V`.
- `Representation.semilinearSubrep`, `Representation.semilinearQuotient`, `Representation.eq_semilinearQuotient_of_mk`: restricted and unique quotient semilinear representations.
- `Representation.IsSemilinearIntertwining`, `Representation.semilinearIntertwiningSubmodule`, `Representation.semilinearEndSubsemiring`, `Representation.semilinearEndSubring`: `A`-linear `G`-equivariant maps, their `k`-submodule, and the intertwining endomorphism subsemiring and subring.

**Sources**: [Fontaine 2007](https://doi.org/10.1007/978-0-8176-4575-5_6), *Représentations p-adiques des corps locaux (1ère partie)*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*


### Hilbert–Speiser Galois Descent Equivalence

`PaperLib.RepresentationTheory.Semilinear.Descent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Semilinear/Descent.lean) · 45 public theorems · 12 definitions · 812 lines

Let `G` be a finite Galois group for a field extension `L / k` (`[IsGaloisGroup G k L] [Finite G]`). Unlike ordinary modular representations over a field of characteristic dividing `|G|`, every `L`-semilinear representation `ρ : Representation k G V` on a `(k, L)`-scalar-tower vector space `V`—with no finite-dimensionality assumption on `V` and no characteristic restriction on `k`—is canonically isomorphic to the scalar extension `L ⊗[k] V^G` of its `k`-subspace of `G`-invariants.

**Main declarations**

- `Representation.galoisDescentMap`, `Representation.galoisDescentEquiv`: canonical counit `L`-semilinear isomorphism `L ⊗[k] ρ.invariants ≃ V`.
- `Representation.scalarExtensionInvariantsMap`, `Representation.scalarExtensionInvariantsEquiv`: unit `k`-linear isomorphism `W ≃ₗ[k] (scalarExtension k G L W).invariants`.
- `Representation.basisOfInvariants`, `Representation.rank_eq_rank_invariants`, `Representation.lift_rank_eq_lift_rank_invariants`, `Representation.finiteDimensional_iff_invariants`, `Representation.finrank_eq_finrank_invariants`: basis transport and dimension preservation under Galois descent.
- `Representation.galoisIntertwiningRestrict`, `Representation.galoisIntertwiningLift`, `Representation.galoisIntertwiningEquiv`, `Representation.semilinearEquivOfInvariantsEquiv`: full faithfulness `Hom_{L, G}(V₁, V₂) ≃ₗ[k] Hom_k(V₁^G, V₂^G)`.
- `Representation.galoisSubmoduleToInvariants`, `Representation.galoisSubmoduleOfInvariants`, `Representation.galoisSubmoduleOrderIso`, `Representation.exists_isSemilinearSubmodule_isCompl_of_isGaloisGroup`: lattice equivalence on `G`-stable `L`-subspaces and characteristic-free direct-sum complementation.

**Sources**: [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*


### Non-Abelian Hilbert's Theorem 90 and the Galois Skew-Algebra Isomorphism

`PaperLib.RepresentationTheory.Semilinear.GaloisAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Semilinear/GaloisAlgebra.lean) · 39 public theorems · 5 definitions · 671 lines

Building on `PaperLib.RepresentationTheory.Semilinear.Descent`, this module applies Hilbert–Speiser Galois descent to classify non-abelian `1`-cocycles and Galois skew group algebras for a finite Galois group `G` of a field extension `L / k`:

1. **Speiser's `1`-cocycle theorem and non-abelian Hilbert's Theorem 90**:
- Twisted `1`-cocycles `Representation.IsTwistedSemilinearCocycle` valued in `V ≃ₗ[L] V` relative to a baseline `L`-semilinear representation `ρ₀`, cocycle-twisted representations `Representation.twistBySemilinearCocycle`, exact equivalence between the cocycle law and the representation axioms for `g ↦ c g ∘ ρ₀ g`, and arbitrary-dimension coboundary triviality (`c g = B⁻¹ ∘ ρ₀ g ∘ B ∘ ρ₀ g⁻¹` and `c g = C ∘ ρ₀ g ∘ C⁻¹ ∘ ρ₀ g⁻¹`).
- Matrix form `H¹(G, GL ι L) = 1`: `Representation.IsGLSemilinearCocycle` and its exact coboundary characterizations `U g = P⁻¹ * g(P)` and `U g = Q * g(Q)⁻¹` for finite `ι`.
2. **Dedekind faithfulness and the Galois skew-algebra isomorphism**:
- The canonical `k`-algebra homomorphism `Representation.galoisSkewToEnd : SkewMonoidAlgebra L G →ₐ[k] Module.End k L` (`single g a ↦ (x ↦ a * (g • x))`), its injectivity under `[FaithfulSMul G L]` via Dedekind's linear independence of automorphisms, exact `k`-dimension identities `finrank k (SkewMonoidAlgebra L G) = finrank k L * Nat.card G = finrank k L ^ 2 = finrank k (Module.End k L)`, and the bundled `k`-algebra equivalence `Representation.galoisSkewAlgEquivEnd : SkewMonoidAlgebra L G ≃ₐ[k] Module.End k L`.
- Concrete `[Nontrivial]` non-vacuity and non-tautology witnesses over `ℂ / ℝ` with `G = (ℂ ≃ₐ[ℝ] ℂ)` and `GL (Fin 2) ℂ`.

**Main declarations**

- `Representation.IsTwistedSemilinearCocycle`, `Representation.twistBySemilinearCocycle`, `Representation.exists_aut_conj_inv_of_isTwistedSemilinearCocycle`, `Representation.exists_aut_conj_symm_of_isTwistedSemilinearCocycle`, `Representation.isTwistedSemilinearCocycle_iff_exists_conj_inv`, `Representation.isTwistedSemilinearCocycle_iff_exists_conj_symm`: Speiser's `1`-cocycle theorem on arbitrary `(k, L)`-vector spaces.
- `Representation.IsGLSemilinearCocycle`, `Representation.isGLSemilinearCocycle_iff_exists_inv_mul_map`, `Representation.isGLSemilinearCocycle_iff_exists_mul_map_inv`: matrix non-abelian Hilbert 90 for `GL ι L`.
- `Representation.galoisSkewToEnd`, `Representation.galoisSkewToEnd_injective`, `Representation.finrank_skewMonoidAlgebra_eq_mul_card`, `Representation.finrank_skewMonoidAlgebra_eq_sq`, `Representation.finrank_skewMonoidAlgebra_eq_finrank_end`, `Representation.galoisSkewAlgEquivEnd`: Dedekind faithfulness, dimension identities, and the Galois skew-algebra isomorphism `SkewMonoidAlgebra L G ≃ₐ[k] Module.End k L`.

**Sources**: [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Jacobson 1996](https://doi.org/10.1007/978-3-642-02429-0), *Finite-Dimensional Division Algebras over Fields*


### Closed Symmetric Monoidal Structure on Semilinear Representations

`PaperLib.RepresentationTheory.Semilinear.Monoidal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Semilinear/Monoidal.lean) · 58 public theorems · 16 definitions · 1,027 lines

Over a commutative `k`-algebra `A`, both the `A`-linear homomorphism module `V₁ →ₗ[A] V₂` and the tensor product `V₁ ⊗[A] V₂` carry canonical `(k, A)`-scalar-tower module structures. Building on `PaperLib.RepresentationTheory.Semilinear.Schur`, this module endows `A`-semilinear representations with a closed symmetric monoidal structure:

1. **Internal homomorphism representation** (`Representation.semilinearLinHom`): for a group `G` acting on `A` by `k`-algebra automorphisms, conjugation `(g • f) v = ρ₂ g (f (ρ₁ g⁻¹ v))` preserves `A`-linearity and defines an `A`-semilinear `k`-representation on `V₁ →ₗ[A] V₂` whose `G`-invariants coincide with `Representation.semilinearIntertwiningSubmodule k A ρ₁ ρ₂`.
2. **Semilinear dual and bidual reflexivity** (`Representation.semilinearDual`, `Representation.semilinearEvalEquiv`): specializing the target to `Representation.ofMulSemiringAction k G A` gives an `A`-semilinear dual representation on `Module.Dual A V` with equivariant evaluation and canonical bidual isomorphism on reflexive (in particular, finite free) `A`-modules.
3. **Twisted tensor products and symmetric monoidal coherence** (`TensorProduct.eq_map_of_tmul`, `Representation.semilinearTensor`, `Representation.semilinearTensorLid`, `Representation.semilinearTensorRid`, `Representation.semilinearTensorComm`, `Representation.semilinearTensorAssoc`): for any monoid `G`, diagonal twisted tensor products via `TensorProduct.map` form an `A`-semilinear representation satisfying left/right unitor, braiding, and associator `SemilinearEquiv` coherences.
4. **Tensor–Hom adjunction, contraction, and non-vacuity witnesses** (`Representation.semilinearTensorHomEquiv`, `Representation.semilinearIntertwiningTensorHomEquiv`, `Representation.isSemilinearIntertwining_contractLeft`): currying lifts to a `SemilinearEquiv` inducing a `k`-linear isomorphism on `A`-linear `G`-intertwiners, and `contractLeft A V` intertwines `V* ⊗[A] V →ₗ[A] A`.

**Main declarations**

- `Representation.semilinearConjLinearMap`: conjugated `A`-linear map `v ↦ ρ₂ g (f (ρ₁ g⁻¹ v))`.
- `Representation.semilinearLinHom`: internal homomorphism `A`-semilinear representation on `V₁ →ₗ[A] V₂`, with composition equivariance (`Representation.semilinearLinHom_comp`) and fixed-point identifications (`Representation.monoidInvariants_semilinearLinHom_eq`, `Representation.invariants_semilinearLinHom_eq`).
- `Representation.semilinearDual`: semilinear dual representation on `Module.Dual A V`.
- `Representation.isSemilinearIntertwining_eval`, `Representation.semilinearEvalEquiv`, `Representation.semilinearEvalEquivOfFiniteFree`: bidual evaluation intertwiner and `SemilinearEquiv` on reflexive and finite free `A`-modules.
- `TensorProduct.eq_map_of_tmul`: uniqueness of the `σ`-semilinear tensor product `TensorProduct.map f₁ f₂` on elementary tensors.
- `Representation.semilinearTensor`, `Representation.semilinearTensorCongr`: diagonal `A`-semilinear representation on `V₁ ⊗[A] V₂` and its `SemilinearEquiv` congruence.
- `Representation.semilinearTensorLid`, `Representation.semilinearTensorRid`, `Representation.semilinearTensorComm`, `Representation.semilinearTensorAssoc`: symmetric monoidal coherence `SemilinearEquiv`s.
- `Representation.semilinearTensorHomEquiv`, `Representation.semilinearIntertwiningTensorHomEquiv`: semilinear tensor–hom adjunction at the level of internal homs and `k`-submodules of `A`-linear `G`-intertwiners.
- `Representation.semilinearTensorHomEquiv_symm_id_eq_contractLeft`, `Representation.isSemilinearIntertwining_contractLeft`: `G`-equivariant evaluation contraction `contractLeft A V : Module.Dual A V ⊗[A] V →ₗ[A] A`.

**Sources**: [Fontaine 2007](https://doi.org/10.1007/978-0-8176-4575-5_6), *Représentations p-adiques des corps locaux (1ère partie)*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Semilinear Equivalences, Simple Semilinear Representations, and Schur's Lemma

`PaperLib.RepresentationTheory.Semilinear.Schur` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Semilinear/Schur.lean) · 37 public theorems · 9 definitions · 595 lines

Building on `PaperLib.RepresentationTheory.Semilinear.Basic`, this module develops bundled `A`-linear `G`-equivariant isomorphisms (`Representation.SemilinearEquiv`), transport of `A`-semilinearity and `G`-invariant subspaces across `SemilinearEquiv`, simple `A`-semilinear representations (`Representation.IsSimpleSemilinear`), Schur's lemma over arbitrary rings `A`, and concrete non-vacuity and non-tautology witnesses via complex conjugation on `ℂ`.

**Main declarations**

- `Representation.SemilinearEquiv`: bundled `A`-linear `G`-equivariant isomorphism `V₁ ≃ₗ[A] V₂`, with reflexivity, symmetry, transitivity, `ofBijective`, `monoidInvariantsEquiv`, `invariantsEquiv`, and transfer of `IsSemilinear` and `IsSimpleSemilinear`.
- `Representation.IsSimpleSemilinear`: simplicity of a representation with respect to `G`-stable `A`-submodules (`⊥` or `⊤` on a nontrivial carrier), automatic over division rings `K`.
- `Representation.IsSimpleSemilinear.surjective_of_ne_zero`, `Representation.IsSimpleSemilinear.injective_of_ne_zero`, `Representation.IsSimpleSemilinear.bijective_of_ne_zero`, `Representation.IsSimpleSemilinear.semilinearEquivOfNeZero`, `Representation.IsSimpleSemilinear.isUnit_semilinearEndSubring_of_ne_zero`, `Representation.instDivisionRingSemilinearEndSubring`: Schur's lemma and the intertwining endomorphism division ring `End_{A, G}(V)` for simple `A`-semilinear representations.
- `Representation.exists_nontrivial_isSimpleSemilinear_not_linear`, `Representation.exists_nontrivial_not_isSemilinear`, `Representation.exists_nontrivial_isSemilinear_not_isSimpleSemilinear`, `Representation.exists_nontrivial_isSemilinearSubmodule_and_not`, `Representation.exists_nontrivial_isSemilinearIntertwining_and_not`: domain-authentic non-vacuity and non-tautology witnesses on `ℂ` and `ℂ × ℂ`.

**Sources**: [Jacobson 1996](https://doi.org/10.1007/978-3-642-02429-0), *Finite-Dimensional Division Algebras over Fields*; [Pierce 1982](https://doi.org/10.1007/978-1-4757-0163-0), *Associative Algebras*


### Skew Monoid Algebras, Twisted Reynolds Averaging, and Semilinear Maschke Theory

`PaperLib.RepresentationTheory.Semilinear.SkewAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Semilinear/SkewAlgebra.lean) · 59 public theorems · 16 definitions · 1,031 lines

Given a `k`-algebra `A` (not necessarily commutative) equipped with a `k`-compatible multiplicative semiring action of a monoid `G`, `A`-semilinear `k`-representations of `G` on `(k, A)`-scalar-tower modules `V` correspond bijectively to `k`-algebra homomorphisms `SkewMonoidAlgebra A G →ₐ[k] Module.End k V` extending the scalar action of `A`. Pulling back the endomorphism action turns `V` into a left module over `SkewMonoidAlgebra A G`, identifying `SkewMonoidAlgebra A G`-submodules order-isomorphically with `G`-stable `A`-submodules and `SkewMonoidAlgebra A G`-linear maps with `A`-linear `G`-intertwiners.

**Main declarations**

- `Representation.toSkewAlgHom`, `Representation.ofSkewAlgHom`, `Representation.skewAlgHomEquiv`: bijection between `A`-semilinear `k`-representations of `G` on `V` and `k`-algebra homomorphisms `SkewMonoidAlgebra A G →ₐ[k] Module.End k V` extending `Algebra.lsmul k k V`.
- `Representation.toSkewModule`, `Representation.isScalarTower_toSkewModule`, `Representation.isScalarTower_coeff_toSkewModule`: induced left `SkewMonoidAlgebra A G`-module structure on `V` and its `k`- and `A`-scalar towers.
- `Representation.toSkewSubmodule`, `Representation.ofSkewSubmodule`, `Representation.skewSubmoduleOrderIso`: carrier-preserving order isomorphism between `SkewMonoidAlgebra A G`-submodules of `V` and `G`-stable `A`-submodules of `V`.
- `Representation.map_toSkewAlgHom_iff`, `Representation.toSkewLinearMap`, `Representation.ofSkewLinearMap`, `Representation.skewLinearMapEquiv`, `Representation.skewLinearMapLinearEquiv`: equivalence (and `k`-linear isomorphism) between `SkewMonoidAlgebra A G`-linear maps and `A`-linear `G`-intertwiners.
- `Representation.commute_inv_natCard_unit`, `Representation.smul_inv_natCard_unit`, `Representation.semilinearReynolds`: centrality and `G`-invariance of `(|G| · 1_A)⁻¹` and the twisted Reynolds averaging operator on `V₁ →ₗ[A] V₂`.
- `Representation.semilinearMaschkeEquiv`, `Representation.exists_isSemilinearSubmodule_isCompl_of_retraction`: relative semilinear Maschke splitting of `G`-stable `A`-submodules admitting an `A`-linear retraction.
- `Representation.exists_isSemilinearSubmodule_isCompl_of_divisionRing`, `Representation.isSemisimpleModule_toSkewModule`: unconditional `G`-stable complementation and skew group algebra semisimplicity over division rings `D` with `(Nat.card G : D) ≠ 0`.
- `Representation.trivialMulSemiringAction`, `Representation.modularShearRep`, `Representation.exists_modular_nonsplit_semilinear`: characteristic-`2` modular non-splitting witness on `ZMod 2 × ZMod 2` when `(Nat.card G : A) = 0`.

**Sources**: [Ore 1933](https://doi.org/10.2307/1968173), *Theory of Non-Commutative Polynomials*; [Pierce 1982](https://doi.org/10.1007/978-1-4757-0163-0), *Associative Algebras*; [Jacobson 1996](https://doi.org/10.1007/978-3-642-02429-0), *Finite-Dimensional Division Algebras over Fields*


