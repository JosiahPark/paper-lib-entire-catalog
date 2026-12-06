# Rota Baxter

Area `PaperLib.RingTheory.RotaBaxter` of DeepMind's PaperLib: 16 modules, 1,348 public theorems, 255 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 156 | Rota–Baxter Operators and Relative Rota–Baxter Operators |
| `BimoduleHochschild` | 41 | Non-Unital Hochschild Cochain Complex with Bimodule Coefficients |
| `ComTriAlgebra` | 94 | Commutative Triassociative Algebras (`ComTriAs`) |
| `Dendriform` | 122 | Dendriform Rings, Dendriform Algebras, Total Associativity, and Pre-Lie Bridges |
| `DendriformIdeal` | 132 | Bilinear Operation Ideals and Dendriform Ideals |
| `DendriformOperators` | 40 | Rota-Type Operators and Equivalences on Dendriform Algebras |
| `DendriformQuotient` | 82 | Quotient Dendriform Algebras, First Isomorphism Theorem, and Witnesses |
| `Factorization` | 93 | Subalgebra Factorization, Modified Yang–Baxter Identity, and Differential Duality |
| `Free` | 73 | Free Unital Associative Rota–Baxter Algebras and Weighted Unit Iterates |
| `FreeComTri` | 47 | Free Commutative Triassociative Algebras and Normal-Form Monomials |
| `MixableShuffle` | 65 | Mixable Shuffle Products and Free Commutative Rota–Baxter Algebras |
| `PermAlgebra` | 62 | Perm Algebras and Right-Symmetric Associativity |
| `Spitzer` | 57 | Baxter–Spitzer Iterated Divided Powers and Formal Generating Series |
| `Splitting` | 121 | Aguiar–Uchino–Ebrahimi-Fard–Loday–Ronco Splitting Functors |
| `SubsetMonomial` | 31 | Multilinear Subset Monomials in Commutative Triassociative Algebras |
| `Tridendriform` | 132 | Symmetric Dendriform, Zinbiel, and Tridendriform Algebras |

### Rota–Baxter Operators and Relative Rota–Baxter Operators

`PaperLib.RingTheory.RotaBaxter.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RotaBaxter/Basic.lean) · 156 public theorems · 30 definitions · 1,172 lines

This module develops the algebraic theory of Rota–Baxter operators of arbitrary weight $w$, conjugate Rota–Baxter operators, Rota–Baxter algebra homomorphisms, associative bimodules over possibly non-unital associative algebras (bridged directly to Mathlib's two-sided module typeclasses over unital algebras), and relative Rota–Baxter ($\mathcal{O}$-) operators.

**Main declarations**

- `IsRotaBaxterOperator`, `RotaBaxterOperator`, `RotaBaxter.conj`, `RotaBaxterOperator.conj`, `RotaBaxterOperator.conjEquiv`, `IsRotaBaxterHom`, `RotaBaxterHom`: characteristic predicates and bundled `FunLike` structures for Rota–Baxter operators of weight $w$, conjugate involution $\widetilde{P} = -w\,\mathrm{id}_A - P$, and morphisms of Rota–Baxter algebras.
- `RotaBaxter.IsBimodulePair`, `RotaBaxter.Bimodule`, `RotaBaxter.Bimodule.ofModule`, `IsRelRotaBaxterOperator`, `RelRotaBaxterOperator`, `RelRotaBaxterOperator.adjointEquiv`: associative bimodules over possibly non-unital $R$-algebras bridged to Mathlib's two-sided `Module` (over $A$ and $A^{\mathrm{op}}$ on $M$) and `SMulCommClass` classes, bundled relative Rota–Baxter ($\mathcal{O}$-) operators, and canonical equivalence on the adjoint bimodule with weight-$0$ Rota–Baxter operators.
- `RotaBaxter.dualEpsOperator`, `RotaBaxter.dualEpsRelOperator`, `RotaBaxter.fstProjOperator`, `RotaBaxter.fstProjHom`: nontrivial weight-$0$ and weight-$-1$ realizations on $R[\varepsilon]$ and $R \times R$, together with negative witnesses on $\mathbb{Z}$.

**Sources**: [Guo 2012](https://openalex.org/W584090173), *An Introduction to Rota-Baxter Algebra*; [Baxter 1960](https://doi.org/10.2140/pjm.1960.10.731), *An analytic problem whose solution follows from a simple algebraic identity*; [Rota 1969](https://doi.org/10.1090/s0002-9904-1969-12156-7), *Baxter algebras and combinatorial identities. I*; [Bai, Bellier, Guo & Ni 2012](https://doi.org/10.1093/imrn/rnr266), *Splitting of Operations, Manin Products, and Rota–Baxter Operators*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*


### Non-Unital Hochschild Cochain Complex with Bimodule Coefficients

`PaperLib.RingTheory.RotaBaxter.BimoduleHochschild` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RotaBaxter/BimoduleHochschild.lean) · 41 public theorems · 12 definitions · 653 lines

Let $R$ be a commutative semiring, $A$ a (not necessarily unital) associative $R$-algebra, and $M$ an $R$-module equipped with a bundled associative $A$-bimodule structure `B : RotaBaxter.Bimodule R A M`. A degree-$n$ Hochschild cochain of $A$ with coefficients in $B$ is an $R$-multilinear map $\psi : A^n \to M$ (`MultilinearMap R (fun _ : Fin n ↦ A) M`).

**Main declarations**

- `RotaBaxter.Bimodule.hochschildCoface`: the $i$-th Hochschild coface map $C^n(A, M) \to_R C^{n+1}(A, M)$ of a non-unital associative bimodule `B`, together with `RotaBaxter.Bimodule.coe_hochschildCoface` and `RotaBaxter.Bimodule.hochschildCoface_hochschildCoface`.
- `RotaBaxter.Bimodule.hochschildCoboundary`: the Hochschild coboundary $\delta^n : C^n(A, M) \to_R C^{n+1}(A, M)$, explicit decomposition `RotaBaxter.Bimodule.hochschildCoboundary_apply_eq_add_sum_add`, low-degree formulas `RotaBaxter.Bimodule.hochschildCoboundary_zero_apply`, `RotaBaxter.Bimodule.hochschildCoboundary_one_apply`, and `RotaBaxter.Bimodule.hochschildCoboundary_two_apply`, and square-zero laws `RotaBaxter.Bimodule.hochschildCoboundary_hochschildCoboundary` and `RotaBaxter.Bimodule.hochschildCoboundary_comp_hochschildCoboundary`.
- `RotaBaxter.Bimodule.hochschildCocycles`, `RotaBaxter.Bimodule.hochschildCoboundaries`, `RotaBaxter.Bimodule.hochschildCochainComplex`, `RotaBaxter.Bimodule.hochschildCochainComplexXIso`, `RotaBaxter.Bimodule.hochschildCohomology`, `RotaBaxter.Bimodule.hochschildCohomologyMk`, `RotaBaxter.Bimodule.hochschildCohomologyDesc`: cocycle and coboundary submodules, categorical Hochschild cochain complex in `CochainComplex (ModuleCat R) ℕ`, cohomology modules, cohomology class map, and universal descent out of cohomology.
- `RotaBaxter.Bimodule.ofModule_hochschildCoface`, `RotaBaxter.Bimodule.ofModule_hochschildCoboundary`, `RotaBaxter.Bimodule.adjoint_hochschildCoboundary_one_id_ne_zero`, `RotaBaxter.Bimodule.adjoint_int_hochschildCoboundary_one_id_ne_zero`, `RotaBaxter.Bimodule.adjoint_hochschildCohomologyMk_zero_one_ne_zero`: exact agreement with `TauCeti`'s unital bimodule Hochschild complex via `RotaBaxter.Bimodule.ofModule` and nontriviality witnesses.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Pierce 1982](https://doi.org/10.1007/978-1-4757-0163-0), *Associative Algebras*


### Commutative Triassociative Algebras (`ComTriAs`)

`PaperLib.RingTheory.RotaBaxter.ComTriAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RotaBaxter/ComTriAlgebra.lean) · 94 public theorems · 13 definitions · 830 lines

This module develops Loday–Vallette commutative triassociative algebras (`ComTriAs`) over commutative semirings, including the unbundled `RotaBaxter.IsComTriPair` predicate, the bundled `RotaBaxter.ComTriAlgebra` carrier, all derived cross-identities between $\ast$ and $\bullet$, forgetful functors to `RotaBaxter.PermAlgebra`, diagonal realizations from non-unital commutative semirings, unbundled and bundled `ComTriAs` homomorphisms (`RotaBaxter.IsComTriHom`, `RotaBaxter.ComTriHom`), a genuine non-commutative realization on $R \times R$ with $\ast \neq \bullet$, and negative counterexamples on $\mathbb{Z} \times \mathbb{Z}$, all under standard Lean axioms.

**Main declarations**

- `RotaBaxter.IsComTriPair`, `RotaBaxter.ComTriAlgebra`, `RotaBaxter.ComTriAlgebra.toPermAlgebra`, `RotaBaxter.ComTriAlgebra.ofIsComTriPair`, `RotaBaxter.ComTriAlgebra.ofCommSemiring`: commutative triassociative pairs and algebras over a commutative semiring, underlying Perm algebra, and diagonal commutative semiring realization.
- `RotaBaxter.ComTriAlgebra.star_star_right_comm`, `RotaBaxter.ComTriAlgebra.bullet_star_left`, `RotaBaxter.ComTriAlgebra.bullet_star_comm`, `RotaBaxter.ComTriAlgebra.bullet_left_comm`, `RotaBaxter.ComTriAlgebra.bullet_right_comm`: derived cross-identities for $(\ast, \bullet)$.
- `RotaBaxter.IsComTriHom`, `RotaBaxter.ComTriHom`, `RotaBaxter.ComTriHom.toPermHom`, `RotaBaxter.ComTriHom.id`, `RotaBaxter.ComTriHom.comp`: unbundled and bundled $R$-linear homomorphisms of commutative triassociative algebras.
- `Prod.fstMul`, `Prod.comTriAlgebra`, `Prod.comTriAlgebra_star_ne_bullet`, `Prod.comTriAlgebra_star_not_comm`, `RotaBaxter.not_isComTriPair_prod_leftMul`, `RotaBaxter.not_isComTriPair_prod_rightPermMul_zero`, `RotaBaxter.not_isComTriHom_two_smul_id_prod`: nontrivial positive realization on $R \times R$ and negative counterexamples on $\mathbb{Z} \times \mathbb{Z}$.

**Sources**: [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Chapoton 2007](https://doi.org/10.1007/3-540-45328-8_4), *Un endofoncteur de la catégorie des opérades*; [Loday & Ronco 2004](https://doi.org/10.1090/conm/346/06296), *Trialgebras and families of polytopes*; [Guo 2012](https://openalex.org/W584090173), *An Introduction to Rota-Baxter Algebra*


### Dendriform Rings, Dendriform Algebras, Total Associativity, and Pre-Lie Bridges

`PaperLib.RingTheory.RotaBaxter.Dendriform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RotaBaxter/Dendriform.lean) · 122 public theorems · 26 definitions · 1,395 lines

This module develops Loday's dendriform rings and dendriform algebras over commutative semirings and commutative rings in both bundled (`DendriformAlgebra`) and typeclass (`DendriformRing`, `DendriformModule`) presentations, together with explicit conversions between the two APIs, opposite involutions, total associative multiplications (`DendriformAlgebra.Assoc` and `DendriformTotal`), bundled morphisms (`DendriformHom`), bridges to Mathlib's left pre-Lie and Lie-admissible algebras (`DendriformAlgebra.PreLie` and `DendriformPreLie`), nontrivial realizations on product rings, and negative counterexamples on $\mathbb{Z}$.

**Main definitions**

- `IsDendriformPair`, `DendriformAlgebra`, `DendriformAlgebra.op`, `DendriformAlgebra.opEquiv`, `DendriformAlgebra.totalMul`, `DendriformAlgebra.Assoc`: unbundled predicate and bundled carrier for pairs of $R$-bilinear operations $(\prec, \succ)$ satisfying Loday's three dendriform identities over a commutative semiring $R$, opposite involution, and associative total-product wrapper.
- `IsDendriformHom`, `DendriformHom`: unbundled predicate and bundled $R$-linear morphisms of dendriform algebras equipped with `FunLike`, `LinearMapClass`, identity, and composition.
- `DendriformAlgebra.preLie`, `DendriformAlgebra.PreLie`: left pre-Lie product $x \triangleright y = x \succ y - y \prec x$ over a commutative ring and carrier wrapper instantiating `LeftPreLieRing` and `LeftPreLieAlgebra`.
- `DendriformRing`, `DendriformModule`: typeclass presentations of dendriform rings (bi-additive $(\prec, \succ)$ on an additive commutative group) and dendriform $R$-algebras.
- `DendriformRing.toDendriformAlgebraInt`, `DendriformModule.toDendriformAlgebra`, `DendriformAlgebra.toDendriformRing`: conversions between typeclass and bundled dendriform structures.
- `DendriformTotal`, `DendriformPreLie`: type synonyms equipping any `DendriformRing` or `DendriformModule` with its total associative ring/algebra product and induced left pre-Lie ring/algebra product.
- `Prod.fstProjPrec`, `Prod.fstProjSucc`, `Prod.fstProjDendriformAlgebra`: explicit non-symmetric dendriform realization on $R \times R$.

**Main results**

- `DendriformAlgebra.totalMul_assoc`, `DendriformTotal.instNonUnitalRing`: Loday's total associativity theorem for $x \ast y = x \prec y + x \succ y$.
- `DendriformAlgebra.preLie_assoc_symm`, `DendriformAlgebra.PreLie.instLeftPreLieRing`, `DendriformAlgebra.PreLie.instLeftPreLieAlgebra`, `DendriformAlgebra.PreLie.lie_val`: left-symmetry of the associator of $x \triangleright y = x \succ y - y \prec x$ and commutator compatibility with `totalMul`.
- `DendriformPreLie.instLeftPreLieRing`, `DendriformPreLie.instLeftPreLieAlgebra`, `DendriformPreLie.commutator_eq`: typeclass pre-Lie structures (factored through `DendriformRing.toDendriformAlgebraInt`) and equality of total and pre-Lie commutators.
- `Prod.isDendriformPair_fstProj`, `Prod.fstProjSucc_ne_zero`, `not_isDendriformPair_int_mul`: nontriviality of `Prod.fstProjDendriformAlgebra` over nontrivial commutative rings and failure of ordinary integer multiplication to be dendriform.

**Sources**: [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Aguiar 2000](https://doi.org/10.1023/a:1010818119040), *Pre-Poisson Algebras*; [Ebrahimi-Fard 2002](https://doi.org/10.1023/a:1020712215075), *Loday-Type Algebras and the Rota–Baxter Relation*; [Guo 2012](https://openalex.org/W584090173), *An Introduction to Rota-Baxter Algebra*


### Bilinear Operation Ideals and Dendriform Ideals

`PaperLib.RingTheory.RotaBaxter.DendriformIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RotaBaxter/DendriformIdeal.lean) · 132 public theorems · 9 definitions · 861 lines

This module develops the ideal theory for $R$-bilinear operations and dendriform algebras over commutative semirings and commutative rings:

- **Bilinear operation ideals via `Submodule.map₂`**: left, right, and two-sided operation ideals `RotaBaxter.IsLeftOpIdeal`, `RotaBaxter.IsRightOpIdeal`, and `RotaBaxter.IsOpIdeal` for any $R$-bilinear operation $\ast : A \to_R A \to_R A$, closed under complete lattice operations on `Submodule R A`, comap/map along intertwining linear maps, scalar multiples, operation addition, and additive cancellation over additive groups (if $M$ is both an $(\ast_1 + \ast_2)$-ideal and an $\ast_1$-ideal, then $M$ is an $\ast_2$-ideal).
- **Quotient bilinear operations**: `RotaBaxter.IsOpIdeal.quotOp` descending $\ast$ to $A / M$ via `Submodule.liftQ` whenever `RotaBaxter.IsOpIdeal op M`.
- **Dendriform ideals and associative-ideal bridges**: `RotaBaxter.IsDendriformIdeal` and bundled `RotaBaxter.DendriformIdeal D` with a `CompleteLattice` structure; whenever `D.totalMul = LinearMap.mul R A` on an associative $R$-algebra $A$, every dendriform ideal is closed under left and right $A$-multiplication and induces a two-sided `Ideal A`, and conversely any two-sided ideal of $A$ closed under either `D.prec` or `D.succ` is a dendriform ideal.

**Main declarations**

- `RotaBaxter.IsLeftOpIdeal`, `RotaBaxter.IsRightOpIdeal`, `RotaBaxter.IsOpIdeal`, `RotaBaxter.IsOpIdeal.add`, `RotaBaxter.IsOpIdeal.of_add_left`, `RotaBaxter.IsOpIdeal.of_add_right`, `RotaBaxter.IsOpIdeal.quotOp`.
- `RotaBaxter.IsDendriformIdeal`, `RotaBaxter.DendriformIdeal`, `RotaBaxter.IsDendriformIdeal.isOpIdeal_totalMul`, `RotaBaxter.IsDendriformIdeal.of_totalMul_of_prec`, `RotaBaxter.IsDendriformIdeal.of_totalMul_of_succ`.
- `RotaBaxter.IsDendriformIdeal.mul_mem_left`, `RotaBaxter.IsDendriformIdeal.mul_mem_right`, `RotaBaxter.IsDendriformIdeal.toIdeal`, `RotaBaxter.IsDendriformIdeal.of_ideal_of_prec`, `RotaBaxter.IsDendriformIdeal.of_ideal_of_succ`.

**Sources**: [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Guo 2012](https://openalex.org/W584090173), *An Introduction to Rota-Baxter Algebra*


### Rota-Type Operators and Equivalences on Dendriform Algebras

`PaperLib.RingTheory.RotaBaxter.DendriformOperators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RotaBaxter/DendriformOperators.lean) · 40 public theorems · 11 definitions · 884 lines

Universe-polymorphic theory of dendriform algebra isomorphisms and Rota-type linear operators on dendriform algebras over a commutative semiring or ring `R`, placed in namespace `DendriformAlgebra`:

- basis construction (`DendriformAlgebra.ofBasis`, `DendriformAlgebra.isDendriformPair_of_basis`),
- dendriform algebra equivalences (`DendriformAlgebra.Equiv`),
- Rota–Baxter operators of weight `lam ∈ R` (`DendriformAlgebra.IsRotaBaxter`),
- Reynolds operators (`DendriformAlgebra.IsReynolds`),
- Nijenhuis operators (`DendriformAlgebra.IsNijenhuis`), and
- averaging operators (`DendriformAlgebra.IsAveraging`).

**Main declarations**

- `DendriformAlgebra.isDendriformPair_of_basis`, `DendriformAlgebra.ofBasis`: constructs a `DendriformAlgebra` from two `R`-bilinear maps satisfying Loday's three identities on a basis, together with `ofBasis_def`, `ofBasis_prec`, `ofBasis_succ`, `ofBasis_prec_apply`, and `ofBasis_succ_apply`.
- `DendriformAlgebra.Equiv`: bundled `R`-linear isomorphism between dendriform algebras preserving `prec` and `succ`, with `refl`, `symm`, `trans`, `symm_symm`, `toLinearEquiv_symm`, `toDendriformHom`, and `toDendriformHom_refl`.
- `DendriformAlgebra.IsRotaBaxter`, `DendriformAlgebra.isRotaBaxter_iff`: Rota–Baxter operators of weight `lam` on a dendriform algebra.
- `DendriformAlgebra.IsReynolds`, `DendriformAlgebra.isReynolds_iff`: Reynolds operators on a dendriform algebra.
- `DendriformAlgebra.IsNijenhuis`, `DendriformAlgebra.isNijenhuis_iff`: Nijenhuis operators on a dendriform algebra.
- `DendriformAlgebra.IsAveraging`, `DendriformAlgebra.isAveraging_iff`: averaging operators on a dendriform algebra.
- `DendriformAlgebra.isRotaBaxter_zero`, `DendriformAlgebra.isRotaBaxter_neg_id`, `DendriformAlgebra.isReynolds_zero`, `DendriformAlgebra.isReynolds_id`, `DendriformAlgebra.isNijenhuis_zero`, `DendriformAlgebra.isNijenhuis_id`, `DendriformAlgebra.isNijenhuis_smul_id`, `DendriformAlgebra.isAveraging_zero`, `DendriformAlgebra.isAveraging_id`: canonical operator instances on any dendriform algebra.
- `DendriformAlgebra.isRotaBaxter_iff_basis`, `DendriformAlgebra.isReynolds_iff_basis`, `DendriformAlgebra.isNijenhuis_iff_basis`, `DendriformAlgebra.isAveraging_iff_basis`: basis reduction criteria.
- `DendriformAlgebra.Equiv.isRotaBaxter_conj_iff`, `DendriformAlgebra.Equiv.isReynolds_conj_iff`, `DendriformAlgebra.Equiv.isNijenhuis_conj_iff`, `DendriformAlgebra.Equiv.isAveraging_conj_iff`: invariance under dendriform equivalences.

**Sources**: [Guo 2012](https://openalex.org/W584090173), *An Introduction to Rota-Baxter Algebra*; [Ebrahimi-Fard 2002](https://doi.org/10.1023/a:1020712215075), *Loday-Type Algebras and the Rota–Baxter Relation*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*


### Quotient Dendriform Algebras, First Isomorphism Theorem, and Witnesses

`PaperLib.RingTheory.RotaBaxter.DendriformQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RotaBaxter/DendriformQuotient.lean) · 82 public theorems · 23 definitions · 799 lines

This module develops quotient dendriform algebras, homomorphism kernels and images, the First Isomorphism Theorem, compatibility with ring/algebra quotients, and concrete nontrivial realizations and sharpness counterexamples:

- **Quotient dendriform algebras and universal property**: `DendriformAlgebra.quotient` via `Submodule.liftQ` and `DendriformAlgebra.ofIsDendriformPair`, canonical surjection `RotaBaxter.DendriformIdeal.mkHom`, and universal factorization `RotaBaxter.DendriformIdeal.liftHom`.
- **Kernel ideals, image subalgebras, and the First Isomorphism Theorem**: `DendriformHom.ker`, `DendriformHom.isDendriformIdeal_ker`, `DendriformHom.rangeDendriformAlgebra`, and the isomorphism `DendriformHom.quotientKerEquivRange` (with bundled inverse homomorphisms `DendriformHom.quotientKerEquivRangeHom` and `DendriformHom.quotientKerEquivRangeSymmHom`) together with `DendriformHom.quotientKerEquivOfSurjective`.
- **Associative quotient-ring compatibility**: when `D.totalMul = LinearMap.mul R A` and `I : Ideal A` satisfies `RotaBaxter.IsDendriformIdeal D (I.restrictScalars R)`, `(D.quotient hI).totalMul = LinearMap.mul R (A ⧸ I)` and `Ideal.Quotient.mkₐ R I` is a dendriform homomorphism.
- **Concrete `[Nontrivial]` realizations and sharpness witnesses**: positive dendriform ideals `RotaBaxter.fstKerSubmodule` and `RotaBaxter.sndKerSubmodule` vs diagonal failure `RotaBaxter.diagSubmodule` on `Prod.fstProjDendriformAlgebra R`, orthogonal-idempotent `Ideal.Quotient` compatibility on `RotaBaxter.idempDendriformAlgebra R`, and `RotaBaxter.twoFourSubmodule` on `RotaBaxter.shiftNilDendriformAlgebra` over $\mathbb{Z}$ showing `RotaBaxter.IsOpIdeal D.totalMul M` does not imply `RotaBaxter.IsDendriformIdeal D M`.

**Main declarations**

- `DendriformAlgebra.quotient`, `RotaBaxter.DendriformIdeal.mkHom`, `RotaBaxter.DendriformIdeal.liftHom`.
- `DendriformHom.ker`, `DendriformHom.kerIdeal`, `DendriformHom.range`, `DendriformHom.rangeDendriformAlgebra`, `DendriformHom.rangeRestrict`, `DendriformHom.rangeSubtype`, `DendriformHom.quotientKerEquivRange`, `DendriformHom.quotientKerEquivRangeHom`, `DendriformHom.quotientKerEquivRangeSymmHom`, `DendriformHom.quotientKerEquivOfSurjective`.
- `DendriformAlgebra.quotient_totalMul_eq_mul`, `RotaBaxter.DendriformIdeal.isDendriformHom_mkₐ`, `RotaBaxter.DendriformIdeal.mkAlgHom`.
- `RotaBaxter.fstKerSubmodule`, `RotaBaxter.sndKerSubmodule`, `RotaBaxter.diagSubmodule`, `RotaBaxter.idempDendriformAlgebra`, `RotaBaxter.shiftNilDendriformAlgebra`, `RotaBaxter.twoFourSubmodule`.

**Sources**: [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Guo 2012](https://openalex.org/W584090173), *An Introduction to Rota-Baxter Algebra*


### Subalgebra Factorization, Modified Yang–Baxter Identity, and Differential Duality

`PaperLib.RingTheory.RotaBaxter.Factorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RotaBaxter/Factorization.lean) · 93 public theorems · 12 definitions · 945 lines

This module develops the internal subring structure, affine Yang–Baxter shifts, differential duality, unital obstructions, and non-commutative matrix realizations of Rota–Baxter algebras:

- **Image and kernel subalgebras and Atkinson's additive decomposition**: for any Rota–Baxter operator $P$ of weight $w$, $\mathrm{im}(P)$ is a non-unital subsemiring, $R$-subalgebra, and (over rings) subring of $A$; conjugation $\widetilde{P}_w = -w\,\mathrm{id}_A - P$ satisfies $-w x = P(x) + \widetilde{P}_w(x)$, and whenever $w \in R^\times$, $\ker(P)$ is also a non-unital subalgebra and subring and $A = \mathrm{im}(P) + \mathrm{im}(\widetilde{P}_w)$.
- **Idempotent weight-$-1$ splitting characterization**: an idempotent $R$-linear endomorphism $P$ has weight $-1$ if and only if both $\mathrm{im}(P)$ and $\ker(P)$ are closed under multiplication, with $\mathrm{im}(\widetilde{P}_{-1}) = \ker(P)$ and $A = \mathrm{im}(P) \oplus \ker(P)$.
- **Modified associative Yang–Baxter shift**: $K = 2 P + w\,\mathrm{id}_A$ satisfies the universal factor-$4$ defect identity, yielding an explicit bijection between weight-$w$ Rota–Baxter operators and modified associative Yang–Baxter operators whenever $2 \in R^\times$.
- **Weighted derivation duality and weight-$0$ unital obstruction**: an $R$-linear equivalence $e$ is a Rota–Baxter operator of weight $w$ if and only if $e^{-1}$ is a weighted derivation of weight $w$; on any nontrivial unital associative ring, no weight-$0$ Rota–Baxter operator hits $1$ (with sharpness over additively idempotent semirings).
- **Upper-triangular $2 \times 2$ matrix realization and $\mathbb{Z}$ counterexamples**: the upper-triangular projection on $M_2(R)$ is an idempotent weight-$-1$ Rota–Baxter operator that is not multiplicative when $R$ is nontrivial.

**Main declarations**

- `RotaBaxterOperator.rangeSubsemiring`, `RotaBaxterOperator.rangeSubalgebra`, `RotaBaxterOperator.rangeSubring`, `RotaBaxterOperator.kerSubalgebra`, `RotaBaxterOperator.kerSubring`, `RotaBaxterOperator.exists_add_mem_rangeSubring_conj`.
- `isRotaBaxterOperator_neg_one_iff_mulClosed_range_ker`, `RotaBaxter.range_conj_neg_one_eq_ker`, `RotaBaxter.isCompl_range_ker_of_idempotent`.
- `IsModifiedYangBaxter`, `RotaBaxter.yangBaxterShift`, `RotaBaxter.yangBaxterUnshift`, `RotaBaxter.yangBaxterShift_sub_eq_four_smul`, `RotaBaxter.yangBaxterEquiv`.
- `IsWeightedDerivation`, `Derivation.isWeightedDerivation_zero`, `isRotaBaxterOperator_toLinearMap_iff_isWeightedDerivation_symm`, `IsRotaBaxterOperator.one_notMem_range`, `IsRotaBaxterOperator.not_surjective`.
- `RotaBaxter.upperTriProj`, `RotaBaxter.upperTriOperator`, `RotaBaxter.not_map_mul_upperTriProj`.

**Sources**: [Atkinson 1963](https://doi.org/10.1016/0022-247x(63)90075-1), *Some aspects of Baxter's functional equation*; [Guo 2012](https://openalex.org/W584090173), *An Introduction to Rota-Baxter Algebra*; [Ebrahimi-Fard 2002](https://doi.org/10.1023/a:1020712215075), *Loday-Type Algebras and the Rota–Baxter Relation*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*


### Free Unital Associative Rota–Baxter Algebras and Weighted Unit Iterates

`PaperLib.RingTheory.RotaBaxter.Free` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RotaBaxter/Free.lean) · 73 public theorems · 13 definitions · 996 lines

This module constructs the universal free unital associative Rota–Baxter $R$-algebra of arbitrary weight $w \in R$ generated by an arbitrary unital associative $R$-algebra $A$ (with no module freeness assumption on $A$), and develops the Baxter–Guo recurrence, falling-factorial polynomial identity, and Stirling number basis expansions of the weighted unit iterates $a_n = P^n(1)$ in any (not necessarily commutative) unital associative Rota–Baxter $R$-algebra.

**Main declarations**

- `FreeRotaBaxterAlgebra`, `FreeRotaBaxterAlgebra.ι`, `FreeRotaBaxterAlgebra.op`, `FreeRotaBaxterAlgebra.lift`, `FreeRotaBaxterAlgebra.liftEquiv`, `FreeRotaBaxterAlgebra.induction_on`, `FreeRotaBaxterAlgebra.ι_injective`, `FreeRotaBaxterAlgebra.map`, `FreeRotaBaxterAlgebra.augLift`: universal free unital associative Rota–Baxter $R$-algebra of weight $w$ generated by $A$, with universal property, structural induction, unconditional injectivity of `ι`, functoriality, and augmentation lift.
- `RotaBaxter.unitIterate`, `RotaBaxterOperator.unitIterate`, `IsRotaBaxterOperator.apply_one_mul_unitIterate`, `IsRotaBaxterOperator.unitIterate_mul_apply_one`, `IsRotaBaxterOperator.commute_apply_one_unitIterate`, `IsRotaBaxterOperator.commute_unitIterate`: weighted unit iterates $a_n = P^n(1)$, left and right Baxter–Guo recurrences, and mutual commutativity in arbitrary non-commutative Rota–Baxter algebras.
- `IsRotaBaxterOperator.apply_one_pow_eq_sum_stirlingSecond`, `IsRotaBaxterOperator.factorial_nsmul_unitIterate_eq_aeval_prod`, `IsRotaBaxterOperator.factorial_nsmul_unitIterate_eq_prod`, `IsRotaBaxterOperator.factorial_nsmul_unitIterate_eq_sum_signedStirlingFirst`: Stirling number of the second kind, falling-factorial product, and signed Stirling number of the first kind identities for $P^n(1)$ and $(P(1))^n$.

**Sources**: [Guo 2012](https://openalex.org/W584090173), *An Introduction to Rota-Baxter Algebra*; [Rota 1969](https://doi.org/10.1090/s0002-9904-1969-12156-7), *Baxter algebras and combinatorial identities. I*; [Cartier 1972](https://doi.org/10.1016/0001-8708(72)90018-7), *On the structure of free Baxter algebras*; [Baxter 1960](https://doi.org/10.2140/pjm.1960.10.731), *An analytic problem whose solution follows from a simple algebraic identity*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*


### Free Commutative Triassociative Algebras and Normal-Form Monomials

`PaperLib.RingTheory.RotaBaxter.FreeComTri` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RotaBaxter/FreeComTri.lean) · 47 public theorems · 18 definitions · 741 lines

This module constructs the normal-form monomial basis `RotaBaxter.ComTriMonomial X` and the universal free commutative triassociative $R$-algebra `RotaBaxter.FreeComTriAlgebra R X` over any commutative semiring $R$ and generator type $X$ (following Loday–Vallette, *Algebraic Operads*, 2012, and Chapoton, 2001), proves its universal adjunction `RotaBaxter.FreeComTriAlgebra.lift`, establishes basis separation of `RotaBaxter.ComTriAlgebra.subsetMonomial` along injective generator tuples and dyadic $\bullet$-powers of any single generator, and gives concrete non-vacuity witnesses on `RotaBaxter.FreeComTriAlgebra ℤ (Fin 2)`, all under standard Lean axioms.

**Main declarations**

- `RotaBaxter.ComTriMonomial`, `RotaBaxter.ComTriMonomial.ofGen`, `RotaBaxter.ComTriMonomial.star`, `RotaBaxter.ComTriMonomial.bullet`: normal-form commutative triassociative monomials $(H, T)$ with nonempty head multiset $H \neq 0$, emptiness/infinitude instances, and all six `ComTriAs` laws.
- `RotaBaxter.FreeComTriAlgebra`, `RotaBaxter.FreeComTriAlgebra.single`, `RotaBaxter.FreeComTriAlgebra.coord`, `RotaBaxter.FreeComTriAlgebra.ι`, `RotaBaxter.FreeComTriAlgebra.comTriAlgebra`, `RotaBaxter.FreeComTriAlgebra.lift`: free commutative triassociative $R$-algebra on $X$, coordinate functionals, generator inclusion, and universal equivalence `(X → A) ≃ ComTriHom (FreeComTriAlgebra.comTriAlgebra R X) C`.
- `RotaBaxter.FreeComTriAlgebra.genSubsetMonomial`, `RotaBaxter.FreeComTriAlgebra.subsetMonomial_ι`, `RotaBaxter.FreeComTriAlgebra.genSubsetMonomial_injective`, `RotaBaxter.FreeComTriAlgebra.dyadicGen`, `RotaBaxter.FreeComTriAlgebra.dyadicSubsetMonomial`, `RotaBaxter.FreeComTriAlgebra.subsetMonomial_dyadicGen`, `RotaBaxter.FreeComTriAlgebra.dyadicSubsetMonomial_injective`: basis evaluation and injectivity of `subsetMonomial` along injective generator tuples and dyadic $\bullet$-powers.
- `RotaBaxter.FreeComTriAlgebra.star_ι_ne_swap`, `RotaBaxter.FreeComTriAlgebra.star_ι_ne_bullet_ι_of_nontrivial`, `RotaBaxter.FreeComTriAlgebra.star_ι_zero_one_ne_one_zero`, `RotaBaxter.FreeComTriAlgebra.star_ι_ne_bullet_ι`: non-vacuity separation over nontrivial commutative semirings and concrete witnesses on `FreeComTriAlgebra ℤ (Fin 2)`.

**Sources**: [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Chapoton 2007](https://doi.org/10.1007/3-540-45328-8_4), *Un endofoncteur de la catégorie des opérades*; [Guo 2012](https://openalex.org/W584090173), *An Introduction to Rota-Baxter Algebra*


### Mixable Shuffle Products and Free Commutative Rota–Baxter Algebras

`PaperLib.RingTheory.RotaBaxter.MixableShuffle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RotaBaxter/MixableShuffle.lean) · 65 public theorems · 19 definitions · 1,010 lines

This module constructs the weighted (quasi-)shuffle product $*_w$ on `TauCeti.TensorWords R A` and the Guo–Keigher free commutative unital Rota–Baxter algebra $RB_w(A)$ (`MixableShuffleAlgebra R w A`) of weight $w \in R$ on a commutative unital $R$-algebra $A$.

**Main declarations**

- `TauCeti.TensorWords.mixableShuffleMul`, `TauCeti.TensorWords.mixableShuffleMul_one_left`, `TauCeti.TensorWords.mixableShuffleMul_one_right`, `TauCeti.TensorWords.mixableShuffleMul_comm`, `TauCeti.TensorWords.mixableShuffleMul_cons_cons`, `TauCeti.TensorWords.mixableShuffleMul_assoc`, `TauCeti.TensorWords.mixableShuffleMul_zero_weight`: weighted quasi-shuffle product $*_w$ on `TauCeti.TensorWords R A`, unit laws, commutativity, associativity, counit, functoriality, and weight-$0$ specialization to `TauCeti.TensorWords.shuffleMul`.
- `MixableShuffleAlgebra`, `MixableShuffleAlgebra.toLinearEquiv`, `MixableShuffleAlgebra.tmulWord`, `MixableShuffleAlgebra.pureWord`, `MixableShuffleAlgebra.ofSummand`, `MixableShuffleAlgebra.op`, `MixableShuffleAlgebra.projSummand`, `MixableShuffleAlgebra.projSummand_ofSummand`, `MixableShuffleAlgebra.iSup_range_ofSummand`, `MixableShuffleAlgebra.instCommRing`, `MixableShuffleAlgebra.instAlgebra`: bundled carrier $RB_w(A) \simeq_R A \otimes_R T^c(A)$ with graded direct-sum projections, commutative $R$-algebra structure, and Rota–Baxter operator.
- `MixableShuffleAlgebra.ι`, `MixableShuffleAlgebra.ι_injective`, `MixableShuffleAlgebra.lift`, `MixableShuffleAlgebra.isRotaBaxterHom_lift`, `MixableShuffleAlgebra.hom_ext`, `MixableShuffleAlgebra.liftEquiv`, `MixableShuffleAlgebra.map`, `MixableShuffleAlgebra.augLift`, `MixableShuffleAlgebra.op_one_ne_zero`: canonical embedding, Guo–Keigher universal property, functoriality, augmentation, and concrete witnesses over $\mathbb{Z}$.

**Sources**: [Guo & Keigher 2000](https://doi.org/10.1006/aima.1999.1858), *Baxter Algebras and Shuffle Products*; [Guo 2012](https://openalex.org/W584090173), *An Introduction to Rota-Baxter Algebra*; [Cartier 1972](https://doi.org/10.1016/0001-8708(72)90018-7), *On the structure of free Baxter algebras*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*


### Perm Algebras and Right-Symmetric Associativity

`PaperLib.RingTheory.RotaBaxter.PermAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RotaBaxter/PermAlgebra.lean) · 62 public theorems · 12 definitions · 556 lines

This module develops Chapoton's Perm algebras over commutative semirings, including the unbundled `RotaBaxter.IsPermOp` predicate, the bundled `RotaBaxter.PermAlgebra` carrier, right-commutativity of left-iterated products $(x \ast y) \ast z = (x \ast z) \ast y$, scalar actions, canonical realizations from non-unital commutative associative algebras, unbundled and bundled Perm homomorphisms (`RotaBaxter.IsPermHom`, `RotaBaxter.PermHom`), a genuine non-commutative Perm realization on $R \times R$, and an associative non-Perm counterexample on $\mathbb{Z} \times \mathbb{Z}$, all under standard Lean axioms.

**Main declarations**

- `RotaBaxter.IsPermOp`, `RotaBaxter.PermAlgebra`, `RotaBaxter.PermAlgebra.star_star_right_comm`, `RotaBaxter.PermAlgebra.ofIsPermOp`, `RotaBaxter.PermAlgebra.ofCommSemiring`: Perm operations, bundled Perm algebras over a commutative semiring, left-iterated right-commutativity, and forgetful construction from non-unital commutative semirings.
- `RotaBaxter.IsPermHom`, `RotaBaxter.PermHom`, `RotaBaxter.PermHom.id`, `RotaBaxter.PermHom.comp`: unbundled and bundled $R$-linear homomorphisms of Perm algebras equipped with `FunLike`, `LinearMapClass`, identity, and composition.
- `Prod.rightPermMul`, `Prod.rightPermAlgebra`, `Prod.rightPermAlgebra_star_not_comm`, `Prod.leftMul`, `Prod.leftMul_assoc`, `RotaBaxter.not_isPermOp_prod_leftMul`, `RotaBaxter.not_isPermHom_two_smul_id_prod`: nontrivial non-commutative Perm algebra on $R \times R$ and associative non-Perm and non-morphism counterexamples on $\mathbb{Z} \times \mathbb{Z}$.

**Sources**: [Chapoton 2007](https://doi.org/10.1007/3-540-45328-8_4), *Un endofoncteur de la catégorie des opérades*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Guo 2012](https://openalex.org/W584090173), *An Introduction to Rota-Baxter Algebra*


### Baxter–Spitzer Iterated Divided Powers and Formal Generating Series

`PaperLib.RingTheory.RotaBaxter.Spitzer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RotaBaxter/Spitzer.lean) · 57 public theorems · 4 definitions · 590 lines

This module develops the division-free Baxter–Spitzer divided-power calculus and formal generating series for Rota–Baxter operators of weight $0$ over commutative semirings and commutative rings. Given an $R$-linear endomorphism $P : A \to_R A$ on a unital associative $R$-algebra $A$, the iterated divided powers $P^{[n]}(x)$ are defined recursively by $P^{[0]}(x) = 1$ and $P^{[n + 1]}(x) = P(x \cdot P^{[n]}(x))$. When $A$ is commutative and $P$ is a Rota–Baxter operator of weight $0$, strong induction on $m + n$ via Pascal's identity proves the division-free Chu–Vandermonde divided-power law $P^{[m]}(x) P^{[n]}(x) = \binom{m + n}{m} P^{[m + n]}(x)$ and the factorial power identity $(P(x))^n = n!\, P^{[n]}(x)$. Assembling these iterates into the formal Spitzer–Baxter power series $E_P(x) = \sum_{n = 0}^\infty P^{[n]}(x) X^n \in A[\![X]\!]$ yields units in $A[\![X]\!]$ whenever $A$ is a ring, and bridges directly to `PowerSeries.coeff_mul_coeff_mul_eq_choose_nsmul` to show that Cauchy products $E_{P_1}(x) E_{P_2}(y)$ preserve constant term $1$ and the divided-power coefficient relations.

**Main declarations**

- `RotaBaxter.iteratedDivPow`, `RotaBaxterOperator.iteratedDivPow`, `IsRotaBaxterHom.map_iteratedDivPow`, `RotaBaxterHom.map_iteratedDivPow`: recursive iterated divided powers $P^{[n]}(x)$, scaling laws in the argument and operator, and naturality along unital Rota–Baxter homomorphisms.
- `IsRotaBaxterOperator.iteratedDivPow_mul_iteratedDivPow`, `IsRotaBaxterOperator.pow_apply_eq_factorial_nsmul_iteratedDivPow`, `RotaBaxterOperator.iteratedDivPow_mul_iteratedDivPow`, `RotaBaxterOperator.pow_apply_eq_factorial_nsmul_iteratedDivPow`: division-free Chu–Vandermonde divided-power multiplication law and factorial power identity for weight-$0$ Rota–Baxter operators.
- `RotaBaxter.spitzerSeries`, `RotaBaxterOperator.spitzerSeries`, `RotaBaxter.isUnit_spitzerSeries`, `IsRotaBaxterOperator.coeff_spitzerSeries_mul_coeff_spitzerSeries`, `IsRotaBaxterOperator.coeff_spitzerSeries_mul_spitzerSeries`, `RotaBaxterOperator.coeff_spitzerSeries_mul_spitzerSeries`: formal Spitzer–Baxter generating series $E_P(x) \in A[\![X]\!]$, invertibility over rings, and Cauchy product closure of the divided-power coefficient relations.
- `RotaBaxter.iteratedDivPow_dualEpsOp_ge_two`, `RotaBaxter.spitzerSeries_dualEpsOperator_one`, `RotaBaxter.spitzerSeries_dualEpsOperator_one_ne_one`, `RotaBaxter.iteratedDivPow_id_int_mul_ne`: nontrivial linear truncation $E_D(1) = 1 + \varepsilon X$ on $R[\varepsilon]$ and negative counterexamples on $\mathbb{Z}$.

**Sources**: [Spitzer 1956](https://doi.org/10.1090/s0002-9947-1956-0079851-x), *A combinatorial lemma and its application to probability theory*; [Baxter 1960](https://doi.org/10.2140/pjm.1960.10.731), *An analytic problem whose solution follows from a simple algebraic identity*; [Rota 1969](https://doi.org/10.1090/s0002-9904-1969-12156-7), *Baxter algebras and combinatorial identities. I*; [Guo 2012](https://openalex.org/W584090173), *An Introduction to Rota-Baxter Algebra*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*


### Aguiar–Uchino–Ebrahimi-Fard–Loday–Ronco Splitting Functors

`PaperLib.RingTheory.RotaBaxter.Splitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RotaBaxter/Splitting.lean) · 121 public theorems · 22 definitions · 970 lines

This module develops the product-splitting functors connecting relative and weighted Rota–Baxter operators to dendriform, Zinbiel, and tridendriform algebras over commutative semirings and rings: relative Aguiar–Uchino dendriform structures on associative bimodules, Loday–Ronco weighted tridendriform structures, Aguiar–Ebrahimi-Fard weighted dendriform foldings, the double Rota–Baxter identity on `P.dendriformAlgebra.Assoc`, tridendriform and dendriform functoriality, the induced left pre-Lie bracket, negation of `totalMul` under conjugate duality, commutative weight-$0$ Zinbiel specialization, and `[Nontrivial]` realizations on `DualNumber R` and $R \times R$.

**Main declarations**

- `RotaBaxter.Bimodule.dendriformPrec`, `RotaBaxter.Bimodule.dendriformSucc`, `IsRelRotaBaxterOperator.dendriformAlgebra`, `RelRotaBaxterOperator.dendriformAlgebra`, `RelRotaBaxterOperator.toAssocMulHom`: relative Aguiar–Uchino dendriform construction.
- `RotaBaxter.dendriformPrec`, `RotaBaxter.dendriformSucc`, `RotaBaxter.tridendriformDot`, `IsRotaBaxterOperator.tridendriformAlgebra`, `RotaBaxterOperator.tridendriformAlgebra`: Loday–Ronco weighted tridendriform construction.
- `RotaBaxter.weightedDendriformPrec`, `IsRotaBaxterOperator.dendriformAlgebra`, `IsRotaBaxterOperator.weightedDendriformAlgebra`, `RotaBaxterOperator.dendriformAlgebra`, `RotaBaxterOperator.assocLinearMap`, `RotaBaxterOperator.isRotaBaxterOperator_assocLinearMap`, `RotaBaxterOperator.onAssoc`: Aguiar–Ebrahimi-Fard dendriform functors and double Rota–Baxter law.
- `IsTridendriformHom`, `IsRotaBaxterHom.isTridendriformHom`, `RotaBaxterHom.toDendriformHom`, `RotaBaxterOperator.dendriformAlgebra_preLie_apply`, `RotaBaxterOperator.conj_dendriformAlgebra_totalMul_apply`: functoriality, pre-Lie bracket, and conjugate total-product negation.
- `IsRotaBaxterOperator.isSymmetric_dendriformAlgebra`, `IsRotaBaxterOperator.zinbielAlgebra`, `RotaBaxterOperator.zinbielAlgebra`: commutative weight-$0$ specialization to Zinbiel algebras.

**Sources**: [Aguiar 2000](https://doi.org/10.1023/a:1010818119040), *Pre-Poisson Algebras*; [Ebrahimi-Fard 2002](https://doi.org/10.1023/a:1020712215075), *Loday-Type Algebras and the Rota–Baxter Relation*; [Loday & Ronco 2004](https://doi.org/10.1090/conm/346/06296), *Trialgebras and families of polytopes*; [Bai, Bellier, Guo & Ni 2012](https://doi.org/10.1093/imrn/rnr266), *Splitting of Operations, Manin Products, and Rota–Baxter Operators*; [Guo 2012](https://openalex.org/W584090173), *An Introduction to Rota-Baxter Algebra*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*


### Multilinear Subset Monomials in Commutative Triassociative Algebras

`PaperLib.RingTheory.RotaBaxter.SubsetMonomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RotaBaxter/SubsetMonomial.lean) · 31 public theorems · 6 definitions · 790 lines

This module develops order-independent head-and-tail multiset evaluation `RotaBaxter.ComTriAlgebra.evalHeadTail` and the $R$-multilinear subset-monomial operations `RotaBaxter.ComTriAlgebra.subsetMonomial` on arbitrary commutative triassociative algebras (`ComTriAs`, following Loday–Vallette, *Algebraic Operads*, 2012, and Chapoton, 2001), together with morphism naturality, explicit low-degree formulas ($n = 1, 2, 3$), left/right boundary laws, inner contraction identities along `Fin.contractNth`, and concrete non-vacuity witnesses on `Prod.comTriAlgebra ℤ`, all under standard Lean axioms.

**Main declarations**

- `RotaBaxter.ComTriAlgebra.evalHeadTail`, `RotaBaxter.ComTriAlgebra.evalHeadTail_singleton_zero`, `RotaBaxter.ComTriAlgebra.star_evalHeadTail`, `RotaBaxter.ComTriAlgebra.bullet_evalHeadTail`, `RotaBaxter.ComTriHom.map_evalHeadTail`: order-independent evaluation of a nonempty $\bullet$-head multiset and right $\ast$-tail multiset, multiplicative laws, and `ComTriHom` naturality.
- `RotaBaxter.ComTriAlgebra.subsetMonomial`, `RotaBaxter.ComTriAlgebra.subsetMonomial_apply_evalHeadTail`, `RotaBaxter.ComTriHom.map_subsetMonomial`: $R$-multilinear subset-monomial evaluation for nonempty $I \subseteq \mathrm{Fin}(n)$ and `ComTriHom` intertwining.
- `RotaBaxter.ComTriAlgebra.subsetMonomial_one`, `RotaBaxter.ComTriAlgebra.subsetMonomial_two_zero`, `RotaBaxter.ComTriAlgebra.subsetMonomial_two_univ`, `RotaBaxter.ComTriAlgebra.subsetMonomial_three_zero`, `RotaBaxter.ComTriAlgebra.subsetMonomial_three_univ`: low-degree formulas ($n = 1, 2, 3$).
- `RotaBaxter.ComTriAlgebra.star_zero_subsetMonomial_tail`, `RotaBaxter.ComTriAlgebra.bullet_zero_subsetMonomial_tail`, `RotaBaxter.ComTriAlgebra.subsetMonomial_init_star_last`, `RotaBaxter.ComTriAlgebra.subsetMonomial_contractNth_star_of_notMem`, `RotaBaxter.ComTriAlgebra.subsetMonomial_contractNth_star_of_mem`, `RotaBaxter.ComTriAlgebra.subsetMonomial_contractNth_bullet_of_mem`: left/right boundary and inner contraction identities.
- `RotaBaxter.prod_subsetMonomial_two_injective`, `RotaBaxter.prod_subsetMonomial_two_ne_zero`: concrete non-vacuity separation on `Prod.comTriAlgebra ℤ`.

**Sources**: [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Chapoton 2007](https://doi.org/10.1007/3-540-45328-8_4), *Un endofoncteur de la catégorie des opérades*; [Guo 2012](https://openalex.org/W584090173), *An Introduction to Rota-Baxter Algebra*


### Symmetric Dendriform, Zinbiel, and Tridendriform Algebras

`PaperLib.RingTheory.RotaBaxter.Tridendriform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/RotaBaxter/Tridendriform.lean) · 132 public theorems · 25 definitions · 985 lines

This module develops symmetric (commutative) dendriform algebras, Loday's Zinbiel (dual Leibniz) algebras and their morphisms, and Loday–Ronco tridendriform algebras over commutative semirings, establishing the canonical equivalence between Zinbiel and symmetric dendriform algebras and their homomorphisms, the left and right dendriform foldings of tridendriform algebras, total associativity, and nontrivial positive and negative witnesses on dual numbers, product rings, and $\mathbb{Z}$.

**Main declarations**

- `DendriformAlgebra.IsSymmetric`, `IsZinbielOp`, `ZinbielAlgebra`, `ZinbielAlgebra.toDendriformAlgebra`, `ZinbielAlgebra.equivSymmetricDendriform`: symmetric dendriform algebras, Zinbiel algebras, and their canonical bijection.
- `IsZinbielHom`, `ZinbielHom`, `ZinbielAlgebra.isDendriformHom_toDendriformAlgebra_iff`, `DendriformAlgebra.IsSymmetric.isDendriformHom_iff_isZinbielHom`, `ZinbielHom.equivDendriformHom`: unbundled and bundled Zinbiel homomorphisms and their canonical equivalence with symmetric dendriform homomorphisms.
- `IsTridendriformTriple`, `TridendriformAlgebra`, `TridendriformAlgebra.toLeftDendriform`, `TridendriformAlgebra.toRightDendriform`, `TridendriformAlgebra.totalMul_assoc`, `DendriformAlgebra.toTridendriformAlgebra`: Loday–Ronco tridendriform algebras, left and right dendriform foldings, total associativity, and zero-dot embedding of dendriform algebras.
- `DualNumber.zinbielAlgebra`, `DualNumber.dendriformAlgebra`, `DualNumber.tridendriformAlgebra`, `Prod.not_isSymmetric_fstProjDendriformAlgebra`, `not_isZinbielOp_int_mul`, `not_isTridendriformTriple_int_mul`, `not_isZinbielHom_two_smul_id_dualNumber`, `not_isDendriformHom_two_smul_id_dualNumber`: `[Nontrivial]` positive and negative witnesses.

**Sources**: [Loday & Ronco 2004](https://doi.org/10.1090/conm/346/06296), *Trialgebras and families of polytopes*; [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Guo 2012](https://openalex.org/W584090173), *An Introduction to Rota-Baxter Algebra*


