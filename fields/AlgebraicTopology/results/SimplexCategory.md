# Simplex Category

Area `PaperLib.AlgebraicTopology.SimplexCategory` of DeepMind's PaperLib: 10 modules, 685 public theorems, 207 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ActiveInert` | 59 | Active and inert morphisms in the simplex category |
| `CrossedSimplicial` | 25 | Symmetric and Hyperoctahedral Crossed Simplicial Categories |
| `Cyclic` | 126 | Connes' Cyclic Category, Connes Self-Duality, and Order Reversal |
| `CyclicDihedral` | 155 | The Reflexive and Dihedral Categories and Dunn's Self-Duality |
| `JoinInitialVertex` | 38 | The join with an initial vertex in the simplex category |
| `NonCommutativeSets` | 116 | Categories of Non-Commutative Sets and Skeletal Groupoids |
| `Paracyclic` | 76 | The Paracyclic Category, Unique Factorization, and Presentation |
| `ParacyclicDuality` | 29 | Self-Duality and Joins of the Paracyclic Category |
| `PirashviliRichter` | 26 | Embeddings of Cyclic and Simplicial Categories and Pirashvili--Richter Theorems |
| `PredSkippingRetraction` | 35 | Predecessor-Skipping Coface Retractions and Dimension Factorizations |

### Active and inert morphisms in the simplex category

`PaperLib.AlgebraicTopology.SimplexCategory.ActiveInert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplexCategory/ActiveInert.lean) · 59 public theorems · 9 definitions · 861 lines

This file develops the active-inert orthogonal factorization system on `SimplexCategory`. A morphism `f : a ⟶ b` in `SimplexCategory` is *active* (`SimplexCategory.IsActive`) if its underlying monotone map preserves both endpoints `0` and `Fin.last`, and *inert* (`SimplexCategory.IsInert`) if it embeds `Fin (a.len + 1)` as a contiguous subinterval `i ↦ f 0 + i` of `Fin (b.len + 1)`.

**Main declarations**

- `SimplexCategory.IsActive`, `SimplexCategory.active`: endpoint-preserving morphisms in `SimplexCategory` as a typeclass and as a `MorphismProperty`.
- `SimplexCategory.IsInert`, `SimplexCategory.inert`: contiguous-subinterval inclusions in `SimplexCategory` as a typeclass and as a `MorphismProperty`.
- `SimplexCategory.isInert_iff_val_succ`, `SimplexCategory.isInert_mk_iff_succ`: stepwise characterization of inert morphisms via unit successor steps.
- `SimplexCategory.isInert_δ_iff`, `SimplexCategory.isActive_δ_iff`: classification of active and inert coface maps `δ i`.
- `SimplexCategory.rev_map_subinterval`: action of the reversal involution `SimplexCategory.rev` on subinterval inclusions.
- `SimplexCategory.eq_subinterval_of_isInert`, `SimplexCategory.isInert_iff_exists_subinterval`, `SimplexCategory.isInert_iff_existsUnique_subinterval`: characterization of inert morphisms `⦋l⦌ ⟶ ⦋n⦌` as `SimplexCategory.subinterval` maps.
- `SimplexCategory.activeInertMid`, `SimplexCategory.activePart`, `SimplexCategory.inertPart`, `SimplexCategory.activePart_comp_inertPart`: canonical active-inert factorization of any morphism in `SimplexCategory`.
- `SimplexCategory.active_inert_fac_unique`, `SimplexCategory.eq_activePart_and_eq_inertPart_of_fac`: strict uniqueness of active-inert factorizations.
- `SimplexCategory.activeInertLift`, `SimplexCategory.existsUnique_lift_of_isActive_of_isInert`: explicit unique diagonal lift in any commutative square from an active morphism to an inert morphism.
- `SimplexCategory.activeInertMid_rev_map`, `SimplexCategory.activePart_rev_map`, `SimplexCategory.inertPart_rev_map`, `SimplexCategory.rev_map_inertPart_mk_eq_subinterval`, `SimplexCategory.eqToHom_comp_inertPart_rev_map_mk_eq_subinterval`: reversal symmetry of the canonical active-inert factorization.

**Literature-linked results**

- *theorem, exact match* — Uniqueness of active-inert factorization and unique orthogonal lifting property on SimplexCategory. (4 declarations; Berger 2006; Weber 2004)

**Sources**: [Berger 2006](https://doi.org/10.1016/j.aim.2006.12.006), *Iterated wreath product of the simplex category and iterated loop spaces*; [Weber 2004](https://doi.org/10.70930/tac/p68r8xve), *Generic morphisms, parametric representationsand weakly cartesian monads*; [Weber 2007](https://doi.org/10.70930/tac/9l84qqh9), *Familial 2-functors and parametric right adjoints*


### Symmetric and Hyperoctahedral Crossed Simplicial Categories

`PaperLib.AlgebraicTopology.SimplexCategory.CrossedSimplicial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplexCategory/CrossedSimplicial.lean) · 25 public theorems · 16 definitions · 464 lines

This module formalizes the symmetric and hyperoctahedral crossed simplicial categories `SymmetricSimplicialCategory` (`ΔS`) and `HyperoctahedralCategory` (`ΔH`), constructs their canonical equivalences `symmetricEquivFas : ΔS ≌ F(as)` and `hyperoctahedralEquivIFas : ΔH ≌ IF(as)`, and establishes the unique category factorizations `ΔS = Δ ∘ S` and `ΔH = Δ ∘ H`.

**Main declarations**

- `CategoryTheory.SymmetricSimplicialCategory`: the symmetric crossed simplicial category `ΔS`, with equivalence `symmetricEquivFas : ΔS ≌ NonCommSetCat` and factorization `symmetricFactorization : ΔS = Δ ∘ S`.
- `CategoryTheory.HyperoctahedralCategory`: the hyperoctahedral crossed simplicial category `ΔH`, with equivalence `hyperoctahedralEquivIFas : ΔH ≌ InvolutiveNonCommSetCat` and factorization `hyperoctahedralFactorization : ΔH = Δ ∘ H`.

**Literature-linked results**

- *theorem, exact match* — Functorial composition laws for symmetric and hyperoctahedral crossed simplicial factorizations. (2 declarations; Fiedorowicz & Loday 1991)

**Sources**: [Fiedorowicz & Loday 1991](https://doi.org/10.1090/s0002-9947-1991-0998125-4), *Crossed Simplicial Groups and their Associated Homology*; [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*


### Connes' Cyclic Category, Connes Self-Duality, and Order Reversal

`PaperLib.AlgebraicTopology.SimplexCategory.Cyclic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplexCategory/Cyclic.lean) · 126 public theorems · 24 definitions · 969 lines

This file constructs Connes' cyclic category `CyclicCategory` (`ΔC`) as the period-shift quotient of `ParacyclicCategory` (`Λ_∞`), together with its canonical inclusion `toCyclic : SimplexCategory ⥤ CyclicCategory`, unique shift-simplex factorization (`ΔC = Δ ∘ C`), automorphism group identification `Aut (mk n) ≃* Multiplicative (ZMod (n + 1))`, Connes self-duality `CyclicCategory ≌ CyclicCategoryᵒᵖ`, and the covariant order-reversal involution `conjRev` on paracyclic and cyclic morphisms.

**Main declarations**

- `PaperLib.CategoryTheory.CyclicCategory`: Connes' cyclic category `ΔC`, quotient functor `paracyclicToCyclic`, faithful `toCyclic`, generators `δ`, `σ`, `τ`, unique factorization `existsUnique_factorization`, `autMulEquiv : Aut (mk n) ≃* Multiplicative (ZMod (n + 1))`, and Connes self-duality `dualEquiv : CyclicCategory ≌ CyclicCategoryᵒᵖ`.
- `PaperLib.CategoryTheory.ParacyclicCategory.conjRev`, `PaperLib.CategoryTheory.CyclicCategory.conjRev`: covariant order-reversal involution `l ↦ m - f (n - l)` with `dualHom (conjRev f) y = -dualHom f (-y)`.

**Literature-linked results**

- *theorem, exact match* — Connes's cyclic-simplicial relations and unique factorization Delta C = Delta o C. (4 declarations; Connes 1983; Loday 1998)

**Sources**: [Connes 1983](https://zbmath.org/0534.18009), *Cohomologie cyclique et foncteurs Ext^n*; [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Getzler & Jones 1993](https://doi.org/10.1515/crll.1993.445.161), *The cyclic homology of crossed product algebras.*


### The Reflexive and Dihedral Categories and Dunn's Self-Duality

`PaperLib.AlgebraicTopology.SimplexCategory.CyclicDihedral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplexCategory/CyclicDihedral.lean) · 155 public theorems · 36 definitions · 1,017 lines

This file constructs the reflexive category `ReflexiveCategory` (`ΔR`) and the dihedral category `DihedralCategory` (`ΔD`) on top of `CyclicCategory` (`ΔC`), together with their canonical inclusions, unique factorizations (`ΔR = Δ ∘ R`, `ΔD = Δ ∘ D`), automorphism group identifications, and Dunn's dihedral self-duality `DihedralCategory ≌ DihedralCategoryᵒᵖ`.

**Main declarations**

- `CategoryTheory.ReflexiveCategory`: the reflexive category `ΔR`, faithful `toReflexive`, involution `refl`, cosimplicial and reflexive relations (`δ_comp_δ`, `δ_comp_σ_of_le`, `δ_comp_σ_of_gt`, `σ_comp_σ`, `δ_comp_refl`, `σ_comp_refl`), unique factorization `existsUnique_factorization`, and `autMulEquiv : Aut (mk n) ≃* Multiplicative (ZMod 2)`.
- `CategoryTheory.DihedralCategory`: the dihedral category `ΔD`, faithful embeddings `toDihedral`, `cyclicToDihedral`, `reflexiveToDihedral`, dihedral relations, unique factorization `existsUnique_dihedral_comp_toDihedral`, `autMulEquiv : Aut (mk n) ≃* DihedralGroup (n + 1)`, and Dunn's dihedral self-duality `dualEquiv : DihedralCategory ≌ DihedralCategoryᵒᵖ` with explicit generator formulas and `dunn_r_eval`.

**Literature-linked results**

- *theorem, exact match* — Semidirect product composition laws and unique factorization in reflexive and dihedral categories. (3 declarations; Krasauskas, Lapin & Solov'ev 1988; Dunn 1989)

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Krasauskas, Lapin & Solov'ev 1988](https://doi.org/10.1070/sm1988v061n01abeh003190), *DIHEDRAL HOMOLOGY AND COHOMOLOGY. BASIC NOTIONS AND CONSTRUCTIONS*; [Dunn 1989](https://doi.org/10.1007/bf00533376), *Dihedral and quaternionic homology and mapping spaces*; [Fiedorowicz & Loday 1991](https://doi.org/10.1090/s0002-9947-1991-0998125-4), *Crossed Simplicial Groups and their Associated Homology*


### The join with an initial vertex in the simplex category

`PaperLib.AlgebraicTopology.SimplexCategory.JoinInitialVertex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplexCategory/JoinInitialVertex.lean) · 38 public theorems · 9 definitions · 444 lines

This file develops the endofunctor `SimplexCategory.joinInitialVertex : ⦋n⦌ ↦ ⦋0⦌ ⋆ ⦋n⦌ = ⦋n + 1⦌` of `SimplexCategory`, dual to `SimplexCategory.joinVertex` (`⦋n⦌ ↦ ⦋n⦌ ⋆ ⦋0⦌`). It extends a monotone map by fixing the initial vertex `0` and shifting all vertices of `m` by `Fin.succ`, so it sends the coface and codegeneracy maps `δ i` and `σ i` to `δ i.succ` and `σ i.succ`. The initial vertex `joinInitialVertexInl m : ⦋0⦌ ⟶ ⦋0⦌ ⋆ m` and the opposite-face inclusion `joinInitialVertexInr m : m ⟶ ⦋0⦌ ⋆ m` (`δ 0`) are natural in `m`.

**Main declarations**

- `SimplexCategory.hom_ext_zero_succ`: extensionality for morphisms out of `⦋m.len + 1⦌` via `0` and `Fin.succ`.
- `SimplexCategory.joinInitialVertex`: the endofunctor `⦋n⦌ ↦ ⦋0⦌ ⋆ ⦋n⦌ = ⦋n + 1⦌` of `SimplexCategory`.
- `SimplexCategory.joinInitialVertex_map_eq_tensorHomOf`: comparison of `joinInitialVertex.map f` with `AugmentedSimplexCategory.tensorHomOf (𝟙 ⦋0⦌) f`.
- `SimplexCategory.joinInitialVertexInl`, `SimplexCategory.joinInitialVertexInr`: the initial vertex and opposite-face inclusion into `⦋0⦌ ⋆ m`.
- `SimplexCategory.revCompJoinInitialVertexIso`, `SimplexCategory.joinInitialVertexCompRevIso`, `SimplexCategory.revCompJoinInitialVertexCompRevIso`, `SimplexCategory.revCompJoinVertexCompRevIso`: natural isomorphisms intertwining and conjugating `joinInitialVertex` and `joinVertex` by `SimplexCategory.rev`.
- `CategoryTheory.SimplicialObject.decalageAugmentation`, `CategoryTheory.SimplicialObject.finalDecalageAugmentation`: the natural augmentations `joinInitialVertex.op ⋙ X ⟶ X` and `joinVertex.op ⋙ X ⟶ X` given in degree `n` by `X.δ 0` and `X.δ (Fin.last (n + 1))`.

**Literature-linked results**

- *theorem, close match* — Action of initial-vertex join on coface/codegeneracy maps and simplicial decalage identities. (4 declarations; Goerss & Jardine 2009)

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [Gabriel & Zisman 1967](https://doi.org/10.1007/978-3-642-85844-4), *Calculus of Fractions and Homotopy Theory*; [Joyal 2002](https://doi.org/10.1016/s0022-4049(02)00135-4), *Quasi-categories and Kan complexes*


### Categories of Non-Commutative Sets and Skeletal Groupoids

`PaperLib.AlgebraicTopology.SimplexCategory.NonCommutativeSets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplexCategory/NonCommutativeSets.lean) · 116 public theorems · 48 definitions · 1,498 lines

This module formalizes the skeletal symmetric and hyperoctahedral groupoids (`SymmetricGroupoid`, `SymmetricPosGroupoid`, `HyperoctahedralGroupoid`, `HyperoctahedralPosGroupoid`), the categories of non-commutative sets `NonCommSetCat` (`F(as)`), based non-commutative sets `BasedNonCommSetCat` (`Γ(as)`), and involutive non-commutative sets `InvolutiveNonCommSetCat` (`IF(as)`), ordered fiber lists `fiberList`, and unique factorizations `F(as) = Δ ∘ S` and `IF(as) = Δ ∘ H`.

**Main declarations**

- `CategoryTheory.SymmetricPosSubgroup`, `CategoryTheory.HyperoctahedralPosSubgroup`: basepoint-fixing subgroups `Σ⁺_{n+1}` and `H⁺_{n+1}`.
- `CategoryTheory.NatGroupoidHom`, `CategoryTheory.SymmetricGroupoid`, `CategoryTheory.SymmetricPosGroupoid`, `CategoryTheory.HyperoctahedralGroupoid`, `CategoryTheory.HyperoctahedralPosGroupoid`: skeletal groupoids with `f ≫ g` corresponding to `g * f`.
- `CategoryTheory.NonCommSetCat`, `CategoryTheory.BasedNonCommSetCat`, `CategoryTheory.InvolutiveNonCommSetCat`: categories `F(as)`, `Γ(as)`, and `IF(as)` with ordered fiber lists `InvolutiveNonCommSetCat.fiberList` and unique factorizations `fasFactorization : F(as) = Δ ∘ S` and `ifasFactorization : IF(as) = Δ ∘ H`.

**Literature-linked results**

- *theorem, exact match* — Canonical groupoid-simplex factorization F(as) = Delta o S and IF(as) = Delta o H. (3 declarations; Fiedorowicz & Loday 1991; Pirashvili & Richter 2002)

**Sources**: [Fiedorowicz & Loday 1991](https://doi.org/10.1090/s0002-9947-1991-0998125-4), *Crossed Simplicial Groups and their Associated Homology*; [Pirashvili & Richter 2002](https://doi.org/10.1023/a:1015064621329), *Hochschild and Cyclic Homology via Functor Homology*; [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*


### The Paracyclic Category, Unique Factorization, and Presentation

`PaperLib.AlgebraicTopology.SimplexCategory.Paracyclic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplexCategory/Paracyclic.lean) · 76 public theorems · 22 definitions · 1,236 lines

This file develops the skeletal paracyclic category `CategoryTheory.ParacyclicCategory` (`Λ_∞`), its faithful cosimplicial embedding from `SimplexCategory` (`Δ`), its cosimplicial and paracyclic generators and relations, its unique shift-simplex morphism factorization, and its universal property (presentation by generators and relations).

**Main declarations**

- `CategoryTheory.ParacyclicCategory`, `CategoryTheory.ParacyclicCategory.Hom`: the skeletal paracyclic category whose objects are natural numbers `mk n` and whose morphisms `n ⟶ m` are monotone maps `f : ℤ →o ℤ` satisfying `f (l + (n.len + 1)) = f l + (m.len + 1)`.
- `CategoryTheory.ParacyclicCategory.toParacyclic`: faithful embedding `SimplexCategory ⥤ ParacyclicCategory` preserving cofaces `δ` and codegeneracies `σ`.
- `CategoryTheory.ParacyclicCategory.τ`, `CategoryTheory.ParacyclicCategory.τPow`: the fundamental cyclic shift automorphism `l ↦ l - 1` on `mk n` and its integer powers `l ↦ l - k`, together with the four paracyclic relations (`δ_comp_τ_of_pos`, `δ_zero_comp_τ`, `σ_comp_τ_of_pos`, `σ_zero_comp_τ`).
- `CategoryTheory.ParacyclicCategory.dualFun`, `CategoryTheory.ParacyclicCategory.zeroThreshold`, `CategoryTheory.ParacyclicCategory.simplexPart`, `CategoryTheory.ParacyclicCategory.existsUnique_factorization`: computable lower Galois threshold and unique shift-simplex factorization `f = (τPow n (-k)).hom ≫ toParacyclic.map g`.
- `CategoryTheory.ParacyclicCategory.lift`, `CategoryTheory.ParacyclicCategory.lift_unique`, `CategoryTheory.ParacyclicCategory.functor_ext_of_generators`: universal property / presentation of `ParacyclicCategory` by cosimplicial and paracyclic generators and relations.
- `CategoryTheory.ParacyclicCategory.autMkZeroMulEquiv`, `CategoryTheory.ParacyclicCategory.τ_zero_hom_ne_id`, `CategoryTheory.ParacyclicCategory.instNontrivialAutMkZero`: `[Nontrivial]` witnesses and group isomorphism `Aut (mk 0) ≃* Multiplicative ℤ`.

**Literature-linked results**

- *theorem, exact match* — Cosimplicial-paracyclic relations and unique factorization in the paracyclic category Lambda_infty. (4 declarations; Getzler & Jones 1993; Loday 1998)

**Sources**: [Getzler & Jones 1993](https://doi.org/10.1515/crll.1993.445.161), *The cyclic homology of crossed product algebras.*; [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Connes 1983](https://zbmath.org/0534.18009), *Cohomologie cyclique et foncteurs Ext^n*


### Self-Duality and Joins of the Paracyclic Category

`PaperLib.AlgebraicTopology.SimplexCategory.ParacyclicDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplexCategory/ParacyclicDuality.lean) · 29 public theorems · 11 definitions · 419 lines

This file establishes the canonical Galois self-duality `Λ_∞ ≌ Λ_∞ᵒᵖ` of `CategoryTheory.ParacyclicCategory`, computes its action on the cosimplicial and paracyclic generators `δ`, `σ`, and `τ`, and develops the adjoined initial and terminal join categories `(Λ_∞)^◁`, `(Λ_∞ᵒᵖ)^▷`, and `(Λ_∞)^{◁▷}` together with their fully faithful inclusions and overlap compatibility.

**Main declarations**

- `CategoryTheory.ParacyclicCategory.dualHom`, `CategoryTheory.ParacyclicCategory.dualInvHom`: lower and upper Galois adjoints between morphisms `n ⟶ m` and `m ⟶ n` in `ParacyclicCategory`.
- `CategoryTheory.ParacyclicCategory.dual`, `CategoryTheory.ParacyclicCategory.dualInv`, `CategoryTheory.ParacyclicCategory.paracyclicDualEquiv`: canonical self-duality equivalence `ParacyclicCategory ≌ ParacyclicCategoryᵒᵖ`, swapping `δ` and `σ` (`dualHom_δ_castSucc`, `dualHom_δ_last`, `dualHom_σ`) and inverting `τ` (`dualHom_τ_hom`, `dualHom_τ_inv`).
- `CategoryTheory.ParacyclicLhd`, `CategoryTheory.ParacyclicOpRhd`, `CategoryTheory.ParacyclicLhdRhd`: adjoined initial and terminal cone categories `WithInitial ParacyclicCategory`, `WithTerminal ParacyclicCategoryᵒᵖ`, and `WithTerminal (WithInitial ParacyclicCategory)`.
- `CategoryTheory.ParacyclicCategory.instUniqueInitialToTerminal`, `CategoryTheory.ParacyclicCategory.instIsEmptyHomToInitialStar`: unique morphism from initial to terminal in `(Λ_∞)^{◁▷}` and `[Nontrivial]` emptiness witness on `(Λ_∞)^◁`.
- `CategoryTheory.ParacyclicCategory.lhdToLhdRhd`, `CategoryTheory.ParacyclicCategory.opRhdToLhdRhd`, `CategoryTheory.ParacyclicCategory.opRhdToLhdRhdIsoLhdToLhdRhd`: canonical fully faithful cone inclusions into `(Λ_∞)^{◁▷}` and natural isomorphism witnessing their agreement on `ParacyclicCategory` via `dual`.

**Literature-linked results**

- *theorem, exact match* — Action of paracyclic Galois duality on coface, codegeneracy, and cyclic shift generators. (5 declarations; Getzler & Jones 1993; Loday 1998)

**Sources**: [Getzler & Jones 1993](https://doi.org/10.1515/crll.1993.445.161), *The cyclic homology of crossed product algebras.*; [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Connes 1983](https://zbmath.org/0534.18009), *Cohomologie cyclique et foncteurs Ext^n*


### Embeddings of Cyclic and Simplicial Categories and Pirashvili--Richter Theorems

`PaperLib.AlgebraicTopology.SimplexCategory.PirashviliRichter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplexCategory/PirashviliRichter.lean) · 26 public theorems · 24 definitions · 1,479 lines

This module embeds `CyclicCategory` (`ΔC`) into `NonCommSetCat` (`F(as)`), constructs Connes duality in its contravariant orientation `cyclicOpEquiv : ΔCᵒᵖ ≌ ΔC`, defines the Pirashvili-- Richter embeddings `cyclicOpToNonComm : ΔCᵒᵖ ⥤ F(as)` (`i₁`) and `simplexOpToBasedNonComm : Δᵒᵖ ⥤ Γ(as)` (`i₂`), establishes the exact category factorizations `F(as) = ΔCᵒᵖ ∘ S⁺` (`fasCyclicOpFactorization`) and `Γ(as) = Δᵒᵖ ∘ S⁺` (`gammaOpFactorization`), constructs the canonical right `F(as)`-module `b` and its restriction `b̄` to `Γ(as)`, and proves the Pirashvili--Richter functor homology theorems (`pirashviliRichterFasIso` and `pirashviliRichterGammaIso`).

**Main declarations**

- `CategoryTheory.cycleSubPerm`: cyclic right-subtraction permutation `j ↦ j - k` on `Fin (n + 1)`.
- `CategoryTheory.cyclicToNonComm`: faithful embedding `CyclicCategory ⥤ NonCommSetCat`.
- `CategoryTheory.cyclicOpEquiv`: Connes self-duality equivalence `CyclicCategoryᵒᵖ ≌ CyclicCategory` acting via `CyclicCategory.dualHom`.
- `CategoryTheory.cyclicOpToNonComm`, `CategoryTheory.simplexOpToBasedNonComm`: faithful inclusions `ΔCᵒᵖ ⥤ F(as)` and `Δᵒᵖ ⥤ Γ(as)` compatible with `toCyclic` and `basedToNonComm`.
- `CategoryTheory.NonCommSetCat.fasCyclicOpFactorization`: exact factorization `F(as) = ΔCᵒᵖ ∘ S⁺`.
- `CategoryTheory.BasedNonCommSetCat.gammaOpFactorization`: exact factorization `Γ(as) = Δᵒᵖ ∘ S⁺`.
- `CategoryTheory.pirashviliRichterRightModule`, `CategoryTheory.pirashviliRichterBasedRightModule`, `CategoryTheory.pirashviliRichterBasedRightModuleIso`: Pirashvili--Richter modules `b` and `b̄`.
- `CategoryTheory.pirashviliRichterFasIso`, `CategoryTheory.pirashviliRichterGammaIso`: Pirashvili-- Richter functor homology isomorphisms `[PR02, 1.3]`.

**Literature-linked results**

- *theorem, exact match* — Compatibility of Pirashvili-Richter cyclic and simplicial embeddings with F(as) and Gamma(as) inclusions. (3 declarations; Pirashvili & Richter 2002)

**Sources**: [Pirashvili & Richter 2002](https://doi.org/10.1023/a:1015064621329), *Hochschild and Cyclic Homology via Functor Homology*; [Fiedorowicz & Loday 1991](https://doi.org/10.1090/s0002-9947-1991-0998125-4), *Crossed Simplicial Groups and their Associated Homology*; [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*


### Predecessor-Skipping Coface Retractions and Dimension Factorizations

`PaperLib.AlgebraicTopology.SimplexCategory.PredSkippingRetraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplexCategory/PredSkippingRetraction.lean) · 35 public theorems · 8 definitions · 461 lines

This module constructs predecessor-skipping coface retractions on standard finite ordinals and in `SimplexCategory`, establishes the order-theoretic Galois insertions and coinsertions between coface embeddings (`Fin.succAbove`) and codegeneracy surjections (`Fin.predAbove`), proves boundary-face pushforward retraction on `Convexity.StdSimplex` and topological simplices, and derives dimension-comparison coface and codegeneracy factorizations in `SimplexCategory`.

**Main declarations**

- `Fin.predSkippingFun`, `Fin.predSkippingOrderHom`, `Fin.predSkippingOrderHom_zero_zero`, `Fin.val_predSkippingOrderHom_zero_of_ne_zero`, `Fin.val_predSkippingOrderHom_of_ne_zero`, `Fin.predSkippingOrderHom_eq_predAboveOrderHom`, `Fin.predSkippingOrderHom_succAbove`, `Fin.succAbove_predSkippingOrderHom`: the predecessor-skipping order homomorphism `Fin (n + 2) →o Fin (n + 1)`, its guarded piecewise evaluation formulas, its identification with `Fin.predAboveOrderHom`, and its retraction and complementary section identities with respect to `Fin.succAbove`.
- `Fin.galoisCoinsertionSuccSuccAbovePredAbove`, `Fin.galoisConnection_succ_succAbove_predAbove`, `Fin.galoisInsertionPredAboveCastSuccSuccAbove`, `Fin.galoisConnection_predAbove_castSucc_succAbove`, `Fin.galoisInsertionPredSkippingOrderHomZero`, `Fin.galoisConnection_predSkippingOrderHom_zero`, `Fin.galoisCoinsertionSuccAbovePredSkippingOrderHom`, `Fin.galoisConnection_succAbove_predSkippingOrderHom`: constructive Galois insertions and coinsertions between `Fin.succAbove`, `Fin.predAbove`, and `Fin.predSkippingOrderHom`.
- `Convexity.StdSimplex.map_succAbove_map_predSkippingOrderHom`, `SimplexCategory.toTop_map_δ_predSkippingHom`: boundary-face pushforward retraction on algebraic and topological standard simplices when the `j`-th barycentric weight vanishes.
- `SimplexCategory.predSkippingHom`, `SimplexCategory.predSkippingHom_eq_σ`, `SimplexCategory.δ_comp_predSkippingHom`, `SimplexCategory.splitMonoδ`, `SimplexCategory.isSplitMono_δ`, `SimplexCategory.comp_predSkippingHom_eq_factor_δ`, `SimplexCategory.comp_predSkippingHom_comp_δ`: predecessor-skipping retractions, canonical `CategoryTheory.SplitMono` witnesses for `SimplexCategory.δ`, and explicit coface factorization.
- `SimplexCategory.exists_predSkippingHom_factor_δ_of_le`, `SimplexCategory.factor_δ_of_le`, `SimplexCategory.factor_σ_of_not_strictMono`, `SimplexCategory.factor_σ_of_le`, `SimplexCategory.eq_id_or_factor_σ_self`, `SimplexCategory.eq_id_or_factor_δ_self`: dimension-comparison and endomorphism factorizations through `SimplexCategory.δ` and `SimplexCategory.σ`.

**Literature-linked results**

- *theorem, close match* — Codegeneracy identification of predecessor-skipping retractions, coface splitting, topological simplex retraction, and dimension factorization. (5 declarations; Gabriel & Zisman 1967; Goerss & Jardine 2009)

**Sources**: [Gabriel & Zisman 1967](https://doi.org/10.1007/978-3-642-85844-4), *Calculus of Fractions and Homotopy Theory*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


