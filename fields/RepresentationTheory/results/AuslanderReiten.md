# Auslander Reiten

Area `PaperLib.RepresentationTheory.AuslanderReiten` of DeepMind's PaperLib: 9 modules, 231 public theorems, 83 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BalancedTor` | 24 | Balanced Tensor Functor and Sklyarenko's `Tor₁` Map for Auslander–Bridger Transpose |
| `CoxeterMatrixADEGabriel/DynkinA3Knitting` | 20 | Complete Auslander–Reiten Quiver Knitting on `A₃` |
| `CoxeterMatrixADEGabriel/EulerCoxeterGabriel` | 34 | Auslander–Reiten Translation, Ringel–Euler Form, Coxeter Matrix, and ADE Classification |
| `EulerFormQuiverBridge/CartanCoxeterBridge` | 39 | Ringel–Euler Forms, Cartan Matrices, Coxeter Transformations, and BGP Reflection Dimensions |
| `GorensteinProjective/Conjectures` | 25 | The Auslander–Reiten and Gorenstein Projective Conjectures |
| `GorensteinProjective/Defs` | 30 | Foundations of Gorenstein Projective Modules, CM-Finiteness, and Nakayama Rings |
| `GorensteinProjective/Duality` | 13 | Duality, Retract Stability, and `Ext` Symmetry for Gorenstein Projective Modules |
| `GorensteinProjective/Syzygy` | 16 | Syzygies, Stable Categories, and Self-Orthogonality for Gorenstein Projective Modules |
| `TransposeDuality` | 30 | Auslander–Bridger Transpose Duality, `Ext¹` Sklyarenko Map, and Projective Dimension One |

### Balanced Tensor Functor and Sklyarenko's `Tor₁` Map for Auslander–Bridger Transpose

`PaperLib.RepresentationTheory.AuslanderReiten.BalancedTor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AuslanderReiten/BalancedTor.lean) · 24 public theorems · 13 definitions · 859 lines

This module defines the covariant balanced tensor functor `X ↦ N ⊗_A X` on `ModuleCat.{u} A` and its first left-derived functor `ModuleCat.torOneBalanced A N M`, and constructs Sklyarenko's natural surjective homomorphism `AuslanderReiten.homToTorOne : Hom_{Aᵐᵒᵖ}(Tr_{p₁}(M), N) →+ Tor₁^A(N, M)` for a finite projective presentation `P₁ → P₀ → M → 0`, proving naturality, bimodule linearity, and bijectivity when `p₁` is injective. All results hold unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `ModuleCat.balancedTensorLeftFunctor`: covariant additive functor `X ↦ N ⊗_A X` on `ModuleCat.{u} A`.
- `ModuleCat.balancedTensorLeftNatTrans`: natural transformation in `N` for the balanced tensor functor.
- `ModuleCat.torOneBalanced`, `ModuleCat.torOneBalancedMap`: first left-derived balanced Tor group `Tor₁^A(N, M)` and its functoriality in `N`.
- `AuslanderReiten.balancedTensorDualEquiv`, `AuslanderReiten.transposeHomEquivKernel`: identifications of `N ⊗_A P` with `Hom_{Aᵐᵒᵖ}(P*, N)` and of `Hom_{Aᵐᵒᵖ}(Tr_{p₁}(M), N)` with `ker(1_N ⊗ p₁)`.
- `AuslanderReiten.homToTorOne`, `AuslanderReiten.homEquivTorOneBalanced`: Sklyarenko's map and its equivalence when `p₁` is injective.

**Main results**

- `AuslanderReiten.homToTorOne_surjective`: Sklyarenko's map `ε_N` is always surjective.
- `AuslanderReiten.homToTorOne_naturality`, `AuslanderReiten.homToTorOne_bimodule_smul`: naturality in `N` and `(S, A)`-bimodule linearity.
- `AuslanderReiten.homToTorOne_bijective_of_injective`: when `p₁` is injective, `ε_N` is bijective.

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Complete Auslander–Reiten Quiver Knitting on `A₃`

`PaperLib.RepresentationTheory.AuslanderReiten.CoxeterMatrixADEGabriel.DynkinA3Knitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AuslanderReiten/CoxeterMatrixADEGabriel/DynkinA3Knitting.lean) · 20 public theorems · 11 definitions · 1,177 lines

This module carries out the complete six-vertex Auslander–Reiten quiver knitting computation for the canonical linearly oriented Dynkin quiver `TauCeti.LineQuiver 3` (`0 ⟶ 1 ⟶ 2`) over any field `k`. Using the canonical interval representations `TauCeti.LineQuiver.intervalRep`, it computes all `36` Hom-space dimensions and all `36` irreducible arrow multiplicities, proves that the three explicit mesh complexes are almost-split sequences, and verifies the Auslander–Reiten translation `τ` on all six vertices against the Coxeter matrix action. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.RepresentationTheory.AuslanderReiten.a3Endpoints`: `Fin 6` endpoint parametrization of the six interval representations `[0, 0]`, `[1, 1]`, `[2, 2]`, `[0, 1]`, `[1, 2]`, `[0, 2]`.
- `PaperLib.RepresentationTheory.AuslanderReiten.a3HasARArrow`: irreducible arrow relation on `Fin 6` for the Auslander–Reiten quiver of `A₃`.
- `PaperLib.RepresentationTheory.AuslanderReiten.a3IntervalRep`: the `i`-th indecomposable interval representation of `TauCeti.LineQuiver 3` over a field `k`.
- `PaperLib.RepresentationTheory.AuslanderReiten.a3IntervalHom`: canonical nonzero morphism `I[a, b] ⟶ I[c, d]` whenever `c ≤ a ≤ d ≤ b`.
- `PaperLib.RepresentationTheory.AuslanderReiten.a3VertexEquiv`: explicit bijection `Fin 6 ≃ IrreducibleMorphismQuiver k (IsFinDim k (LineQuiver 3))`.
- `PaperLib.RepresentationTheory.AuslanderReiten.a3ARSeqOne`, `PaperLib.RepresentationTheory.AuslanderReiten.a3ARSeqTwo`, `PaperLib.RepresentationTheory.AuslanderReiten.a3ARSeqThree`: the three Auslander–Reiten mesh short complexes of `A₃`.

**Main results**

- `PaperLib.RepresentationTheory.AuslanderReiten.finrank_hom_intervalRep`: exact `Hom`-space dimension `0` or `1` between interval representations of `TauCeti.LineQuiver 3`.
- `PaperLib.RepresentationTheory.AuslanderReiten.card_a3_arQuiver_vertices`: the Auslander–Reiten quiver of `A₃` has `6` vertices.
- `PaperLib.RepresentationTheory.AuslanderReiten.a3ARSeqs_isAlmostSplit`: all three explicit mesh complexes are almost-split sequences.
- `PaperLib.RepresentationTheory.AuslanderReiten.a3_arArrow_card`: exact multiplicity `0` or `1` for all `36` ordered pairs of vertices in the Auslander–Reiten quiver of `A₃`.
- `PaperLib.RepresentationTheory.AuslanderReiten.a3_arTranslation_translate`: exact evaluation of `(arTranslation k (LineQuiver 3)).translate` on all `6` vertices and Coxeter matrix matching.
- `PaperLib.RepresentationTheory.AuslanderReiten.typeA3Quiver_sixIndecomp_arKnitting`: bundled knitting characterization combining vertex count, `Hom` dimensions, irreducible arrow counts, `τ`-action, and almost-split sequences.

**Sources**: Assem, Simson & Skowroński 2006, *Elements of the Representation Theory of Associative Algebras, Vol. 1: Techniques of Representation Theory*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*


### Auslander–Reiten Translation, Ringel–Euler Form, Coxeter Matrix, and ADE Classification

`PaperLib.RepresentationTheory.AuslanderReiten.CoxeterMatrixADEGabriel.EulerCoxeterGabriel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AuslanderReiten/CoxeterMatrixADEGabriel/EulerCoxeterGabriel.lean) · 34 public theorems · 6 definitions · 778 lines

This module develops the homological Ringel–Euler bilinear form and Tits quadratic form of a finite quiver, the path-algebra Cartan and Auslander–Reiten Coxeter matrices with their Bernstein–Gelfand–Ponomarev sink/source reflection factorizations and `τ`-compatibility, and Gabriel's positive-root ADE Dynkin classification. Companion TeX outline: `EulerCoxeterGabriel.tex`. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `RepresentationTheory.AzumayaCartanCoxeter.eulerBilinearForm_hereditaryQuiver_dimVector`
- `RepresentationTheory.AzumayaCartanCoxeter.coxeterTransformation_bgpReflection_product`
- `RepresentationTheory.AzumayaCartanCoxeter.titsQuadraticForm_posDef_iff_adeDynkin`

**Literature-linked results**

- *theorem, exact match* — Invariance of the Ringel–Euler and Tits forms under the Coxeter transformation, factorization as a product of sink/source BGP reflections, and compatibility with the Auslander–Reiten translate on dimension vectors. (3 declarations; Bernstein, Gelfand & Ponomarev 1973)
- *theorem, exact match* — Gabriel's ADE criterion: the Tits quadratic form of a connected acyclic quiver is positive definite if and only if the underlying graph is of simply-laced Dynkin type A_n, D_n, E_6, E_7, or E_8. (1 declaration; Gabriel 1972)

**Sources**: [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*; [Bernstein, Gelfand & Ponomarev 1973](https://doi.org/10.1070/rm1973v028n02abeh001526), *Coxeter functors and Gabriel's theorem*; [Gabriel 1972](https://doi.org/10.1007/bf01298413), *Unzerlegbare Darstellungen I*; [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*


### Ringel–Euler Forms, Cartan Matrices, Coxeter Transformations, and BGP Reflection Dimensions

`PaperLib.RepresentationTheory.AuslanderReiten.EulerFormQuiverBridge.CartanCoxeterBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AuslanderReiten/EulerFormQuiverBridge/CartanCoxeterBridge.lean) · 39 public theorems · 6 definitions · 1,006 lines

This module bridges the canonical combinatorial Euler and Tits forms (`TauCeti.eulerForm`, `TauCeti.titsPolarForm`, `TauCeti.titsForm`) of a finite acyclic quiver `Q`, the path-algebra Cartan matrix $C_Q$ counting paths between vertices, the Auslander–Reiten Coxeter matrix $\Phi_Q = -C_Q^{\mathsf{T}} C_Q^{-1}$, Bernstein–Gelfand–Ponomarev reflection functors at sinks and sources, and explicit witnesses on the Dynkin quivers `TauCeti.OrientedPathQuiver 2 (fun _ ↦ true)` ($A_3$) and `TauCeti.Quiver.D4` ($D_4$).

**Main definitions**

- `RepresentationTheory.QuiverPathInterop.adjacencyMatrix`, `RepresentationTheory.QuiverPathInterop.eulerMatrix`, `RepresentationTheory.QuiverPathInterop.cartanMatrix`: the adjacency matrix $A_Q$, Euler matrix $E_Q = I - A_Q$, and path-algebra Cartan matrix $C_Q$ of a finite acyclic quiver.
- `RepresentationTheory.QuiverPathInterop.coxeterMatrix`, `RepresentationTheory.QuiverPathInterop.coxeterInvMatrix`, `RepresentationTheory.QuiverPathInterop.coxeterEquiv`: the integral Coxeter transformation $\Phi_Q = -C_Q^{\mathsf{T}} C_Q^{-1}$ and its inverse $\Phi_Q^{-1} = -C_Q E_Q$ as a linear automorphism of $\mathbb{Z}^Q$.

**Main results**

- `RepresentationTheory.QuiverPathInterop.ringelEulerBilinearForm`: bridge theorem connecting `TauCeti.eulerForm`, `TauCeti.titsPolarForm`, `TauCeti.titsForm`, `1 - adjacencyMatrix Q`, and `HallAlgebra.eulerChar (HallAlgebra.quiverExtDim Q)`.
- `RepresentationTheory.QuiverPathInterop.acyclicCartanMatrix_invertible_coxeter`: invertibility of $C_Q$ with $C_Q^{-1} = (I - A_Q)^{\mathsf{T}}$, Serre–Auslander–Reiten duality $\langle e, \Phi_Q d \rangle_Q = -\langle d, e \rangle_Q$, and $\Phi_Q$-invariance of `TauCeti.eulerForm`, `TauCeti.titsPolarForm`, and `TauCeti.titsForm`.
- `RepresentationTheory.QuiverPathInterop.sinkReflection_dimVector_action` and `RepresentationTheory.QuiverPathInterop.sourceReflection_dimVector_action`: dimension-vector transformations of BGP reflection functors at sinks and sources.
- `RepresentationTheory.QuiverPathInterop.sinkAdmissibleList_eq_coxeter`: along any sink-admissible vertex ordering, the composite of BGP simple reflections equals multiplication by $\Phi_Q$ (and its reverse equals $\Phi_Q^{-1}$).
- `RepresentationTheory.QuiverPathInterop.dynkinA3_cartan_coxeter_witness` and `RepresentationTheory.QuiverPathInterop.dynkinD4_cartan_coxeter_witness`: explicit Cartan and Coxeter matrix witnesses on $A_3$ and $D_4$.

**Literature-linked results**

- *theorem, exact match* — Homological identification ⟨dim M, dim N⟩ = dim Hom(M, N) - dim Ext¹(M, N), duality C_Q⁻¹ = E_Qᵀ, and sink/source BGP reflection factorization of the Coxeter matrix. (5 declarations; Bernstein, Gelfand & Ponomarev 1973)

**Sources**: [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*; [Bernstein, Gelfand & Ponomarev 1973](https://doi.org/10.1070/rm1973v028n02abeh001526), *Coxeter functors and Gabriel's theorem*; [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*


### The Auslander–Reiten and Gorenstein Projective Conjectures

`PaperLib.RepresentationTheory.AuslanderReiten.GorensteinProjective.Conjectures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AuslanderReiten/GorensteinProjective/Conjectures.lean) · 25 public theorems · 7 definitions · 543 lines

This module introduces canonical `Prop` formulations of the Auslander–Reiten conjecture and the Gorenstein projective conjecture, together with symmetry, CM-finiteness criteria, and Zhang's theorem proving the Gorenstein projective conjecture for CM-finite Artinian rings, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Open homological conjectures**: `PaperLib.AuslanderReitenConjectureOn`, `PaperLib.AuslanderReitenConjecture`, `PaperLib.GorensteinProjectiveConjectureOn`, and `PaperLib.GorensteinProjectiveConjecture`, along with the unconditional implications `PaperLib.AuslanderReitenConjectureOn.gorensteinProjectiveConjectureOn` and `PaperLib.AuslanderReitenConjecture.gorensteinProjectiveConjecture`.
2. **Left–right symmetry of the Gorenstein projective conjecture**: `PaperLib.IsGorensteinProjective.projective_opDual_iff` and `PaperLib.gorensteinProjectiveConjectureOn_mulOpposite_iff` over any ring `A`.
3. **CM-finiteness from finite global dimension or trivial maximal `n`-orthogonal subcategories**: `PaperLib.IsGorensteinProjective.projective_of_hasProjectiveDimensionLE`, `PaperLib.IsGorensteinProjective.projective_of_globalDimension_le`, `PaperLib.isCMFinite_of_globalDimension_le`, `PaperLib.isCMFinite_of_globalDimension_lt_top`, and `PaperLib.isCMFinite_of_isMaximalNOrthogonal_trivial`.
4. **Gorenstein projective conjecture for CM-finite Artinian rings**: `PaperLib.IsCMFinite.gorensteinProjectiveConjectureOn` over `[IsArtinianRing A]` `[IsArtinianRing Aᵐᵒᵖ]`, together with `PaperLib.IsCMFinite.projective_iff_isGorensteinProjective` for modules satisfying $\mathrm{Ext}^{>0}_A(M, M \oplus A) = 0$.

**Main declarations**

- `PaperLib.AuslanderReitenConjectureOn`, `PaperLib.AuslanderReitenConjecture`, `PaperLib.GorensteinProjectiveConjectureOn`, `PaperLib.GorensteinProjectiveConjecture`, `PaperLib.AuslanderReitenConjectureOn.gorensteinProjectiveConjectureOn`, `PaperLib.AuslanderReitenConjecture.gorensteinProjectiveConjecture`.
- `PaperLib.IsGorensteinProjective.projective_opDual_iff`, `PaperLib.IsGorensteinProjective.projective_unopDual_iff`, `PaperLib.gorensteinProjectiveConjectureOn_mulOpposite_iff`.
- `PaperLib.IsGorensteinProjective.projective_of_hasProjectiveDimensionLE`, `PaperLib.IsGorensteinProjective.projective_of_globalDimension_le`, `PaperLib.isCMFinite_of_globalDimension_le`, `PaperLib.isCMFinite_of_globalDimension_lt_top`, `PaperLib.isCMFinite_of_isMaximalNOrthogonal_trivial`.
- `PaperLib.IsCMFinite.gorensteinProjectiveConjectureOn`, `PaperLib.IsCMFinite.projective_iff_isGorensteinProjective`.

**Literature-linked results**

- *theorem, exact match* — Formulates the open Auslander-Reiten Conjecture asserting that every finitely generated module M satisfying Ext^{>= 1}_A(M (+) A, M (+) A) = 0 is projective. (2 declarations; Auslander & Reiten 1975)
- *theorem, exact match* — Formulates the open Gorenstein Projective Conjecture asserting that every finitely generated self-orthogonal Gorenstein projective module is projective. (2 declarations; Luo & Huang 2008)
- *theorem, exact match* — Proves that the Auslander-Reiten Conjecture implies the Gorenstein Projective Conjecture and establishes left-right opposite-ring symmetry of the Gorenstein Projective Conjecture. (3 declarations; Luo & Huang 2008)
- *theorem, close match* — Proves that rings of finite global dimension are CM-finite and establishes the Gorenstein Projective Conjecture for CM-finite Artinian rings. (3 declarations; Zhang 2013)

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Enochs & Jenda 2000](https://doi.org/10.1515/9783110803662), *Relative Homological Algebra*; [Auslander & Reiten 1975](https://doi.org/10.1090/s0002-9939-1975-0389977-6), *On a Generalized Version of the Nakayama Conjecture*; [Luo & Huang 2008](https://doi.org/10.1016/j.jalgebra.2008.04.027), *When are torsionless modules projective?*; [Zhang 2013](https://doi.org/10.1016/j.jalgebra.2013.05.008), *Gorenstein-projective modules and symmetric recollements*


### Foundations of Gorenstein Projective Modules, CM-Finiteness, and Nakayama Rings

`PaperLib.RepresentationTheory.AuslanderReiten.GorensteinProjective.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AuslanderReiten/GorensteinProjective/Defs.lean) · 30 public theorems · 7 definitions · 811 lines

This module develops foundational definitions and basic APIs for finitely generated modules left orthogonal to the regular module, Cohen–Macaulay finiteness (`PaperLib.IsCMFinite`), Nakayama rings (`PaperLib.Ring.IsNakayama`), and maximal `n`-orthogonal subcategories of finitely generated modules (`PaperLib.ModuleCat.IsMaximalNOrthogonal`), proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Regular left `Ext`-orthogonal subcategory `𝒞` (`PaperLib.extLeftOrthogonalRegular`)**: finitely generated left `A`-modules `M` satisfying $\mathrm{Ext}^i_A(M, A) = 0$ for all $i \ge 1$, together with inclusion of Gorenstein projectives and finite projectives, vanishing against all finitely generated projectives, and closure under isomorphisms, zero, binary biproducts, retracts, and extensions.
2. **CM-finite rings (`PaperLib.IsCMFinite`)**: rings having finitely many isomorphism classes of indecomposable Gorenstein projective modules, together with finiteness from a finite spanning family, implication from `TauCeti.IsRepresentationFinite`, and semisimple base cases.
3. **Nakayama rings (`PaperLib.Ring.IsNakayama`)**: two-sided Artinian rings whose indecomposable finitely generated projective left and right modules are uniserial (`Module.IsUniserial`), together with opposite symmetry, ring isomorphism invariance, reduction to a complete family of primitive orthogonal idempotents over two-sided Artinian rings, and division-ring witnesses.
4. **Maximal `n`-orthogonal subcategories (`PaperLib.ModuleCat.IsMaximalNOrthogonal`)**: subcategories of finitely generated modules equal to both their left and right `n`-orthogonal complements, along with containment of finite projectives and injectives, triviality, and semisimple witnesses.

**Main declarations**

- `PaperLib.extLeftOrthogonalRegular`, `PaperLib.mem_extLeftOrthogonalRegular_iff`, `PaperLib.IsGorensteinProjective.extLeftOrthogonalRegular`, `PaperLib.extLeftOrthogonalRegular_of_projective`, `PaperLib.extLeftOrthogonalRegular_ext_projective_eq_zero`, `PaperLib.isExtensionClosed_extLeftOrthogonalRegular`.
- `PaperLib.IsCMFinite`, `PaperLib.isCMFinite_iff`, `PaperLib.finite_skeleton_of_le`, `PaperLib.isCMFinite_of_forall_exists_iso`, `PaperLib.IsRepresentationFinite.isCMFinite`, `PaperLib.IsCMFinite.finite_skeleton_selfOrthogonal`, `PaperLib.isCMFinite_of_isSemisimpleRing`.
- `PaperLib.Ring.IsNakayama`, `PaperLib.Ring.isNakayama_iff`, `PaperLib.Ring.isNakayama_mulOpposite_iff`, `PaperLib.RingEquiv.isNakayama_iff`, `PaperLib.Ring.isNakayama_iff_of_complete_primitive`, `PaperLib.Ring.instIsNakayamaOfIsDivisionRing`.
- `PaperLib.ModuleCat.finExtRightOrthogonal`, `PaperLib.ModuleCat.finExtLeftOrthogonal`, `PaperLib.ModuleCat.IsMaximalNOrthogonal`, `PaperLib.ModuleCat.IsTrivialOrthogonalSubcategory`, `PaperLib.ModuleCat.IsMaximalNOrthogonal.mem_of_projective`, `PaperLib.ModuleCat.IsMaximalNOrthogonal.mem_of_injective`, `PaperLib.ModuleCat.isMaximalNOrthogonal_isFG_of_isSemisimpleRing`.

**Literature-linked results**

- *theorem, close match* — Defines the regular Ext-left-orthogonal subcategory {M in mod-A | Ext^{>0}_A(M, A) = 0}, Cohen-Macaulay finiteness (finitely many indecomposable Gorenstein projectives), and two-sided Artinian Nakayama rings. (3 declarations; Beligiannis 2005)
- *theorem, close match* — Establishes containment of Gorenstein projective modules in the regular Ext-orthogonal class, CM-finiteness of representation-finite rings, and opposite-ring symmetry of Nakayama rings. (3 declarations; Beligiannis 2005)
- *theorem, exact match* — Formalizes Iyama’s bounded Ext-orthogonal complements and maximal n-orthogonal subcategories (the orthogonality condition for (n+1)-cluster-tilting) of finitely generated modules. (4 declarations; Iyama 2006)

**Sources**: [Enochs & Jenda 2000](https://doi.org/10.1515/9783110803662), *Relative Homological Algebra*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Beligiannis 2005](https://doi.org/10.1016/j.jalgebra.2005.02.022), *Cohen–Macaulay modules, (co)torsion pairs and virtually Gorenstein algebras*; [Iyama 2006](https://doi.org/10.1016/j.aim.2006.06.002), *Higher-dimensional Auslander–Reiten theory on maximal orthogonal subcategories*


### Duality, Retract Stability, and `Ext` Symmetry for Gorenstein Projective Modules

`PaperLib.RepresentationTheory.AuslanderReiten.GorensteinProjective.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AuslanderReiten/GorensteinProjective/Duality.lean) · 13 public theorems · 11 definitions · 1,231 lines

This module develops Auslander–Bridger duality and retract stability for finitely generated Gorenstein projective modules over associative unital rings, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Retract stability**: retract closure of `TauCeti.IsTotallyReflexive` over any ring `A`, yielding retract stability `(TauCeti.IsGorensteinProjective.{u} A).IsStableUnderRetracts` over two-sided Noetherian rings (`[IsNoetherianRing A] [IsNoetherianRing Aᵐᵒᵖ]`).
2. **Dual complete resolutions and categorical duality**: dualizing a totally acyclic complex `P` at shifted degrees `-1 - n` produces a complete resolution of `M* = Hom_A(M, A)` over `Aᵐᵒᵖ`, establishing `PaperLib.IsGorensteinProjective.opDual` and the categorical duality `PaperLib.GorensteinProjectiveModuleCat.dualEquivalence :` `TauCeti.GorensteinProjectiveModuleCat.{u} A ≌` `(TauCeti.GorensteinProjectiveModuleCat.{u} Aᵐᵒᵖ)ᵒᵖ` over any ring `A`.
3. **Positive-degree `Ext` duality and CM-finite symmetry**: dimension shifting along complete resolutions gives `Ext^{k+1}_A(M, N) ≃+ Ext^{k+1}_{Aᵐᵒᵖ}(N*, M*)` for all Gorenstein projective modules `M, N` and `k : ℕ`, implying self-orthogonality duality (`PaperLib.IsGorensteinProjective.isSelfOrthogonal_opDual_iff`) and left–right symmetry of CM-finiteness (`PaperLib.isCMFinite_mulOpposite_iff`).

**Main declarations**

- `PaperLib.IsTotallyReflexive.of_retract`, `PaperLib.instIsStableUnderRetractsIsGorensteinProjective`.
- `PaperLib.IsGorensteinProjective.opDual`, `PaperLib.IsGorensteinProjective.unopDual`.
- `PaperLib.GorensteinProjectiveModuleCat.dualFunctor`, `PaperLib.GorensteinProjectiveModuleCat.unopDualFunctor`, `PaperLib.GorensteinProjectiveModuleCat.unopDualEvalMap`, `PaperLib.GorensteinProjectiveModuleCat.unopDualEvalMap_bijective`, `PaperLib.GorensteinProjectiveModuleCat.dualEquivalence`.
- `PaperLib.IsGorensteinProjective.extAddEquivOpDual`, `PaperLib.IsGorensteinProjective.ext_eq_zero_opDual_iff`, `PaperLib.IsGorensteinProjective.isSelfOrthogonal_opDual_iff`, `PaperLib.isCMFinite_mulOpposite_iff`.

**Literature-linked results**

- *theorem, exact match* — Constructs the contravariant Auslander-Bridger A-dual equivalence (-)* = Hom_A(-, A) between GProj(A) and GProj(A^op) and the induced Ext^n symmetry. (4 declarations; Auslander & Bridger 1969)
- *theorem, exact match* — Proves retract stability of totally reflexive and Gorenstein projective modules (over two-sided Noetherian rings), preservation of self-orthogonality under (-)*, and opposite-ring invariance of CM-finiteness. (4 declarations; Auslander & Bridger 1969)

**Sources**: [Enochs & Jenda 2000](https://doi.org/10.1515/9783110803662), *Relative Homological Algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Auslander & Bridger 1969](https://doi.org/10.1090/memo/0094), *Stable module theory*


### Syzygies, Stable Categories, and Self-Orthogonality for Gorenstein Projective Modules

`PaperLib.RepresentationTheory.AuslanderReiten.GorensteinProjective.Syzygy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AuslanderReiten/GorensteinProjective/Syzygy.lean) · 16 public theorems · 13 definitions · 1,156 lines

This module develops the exact structure on `𝒞 = PaperLib.extLeftOrthogonalRegular A`, stable homological shifting, full faithfulness and equivalence of the syzygy functor `Ω`, stability of self-orthogonality under syzygies and the Auslander–Bridger transpose, and finiteness-to-projective collapse for self-orthogonal indecomposable modules, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Exact structure and projective presentations on `𝒞`**: `PaperLib.ExtLeftOrthogonalRegularCat A` carries the inherited exact structure `ExtLeftOrthogonalRegularCat.exactStructure A`; over a left Noetherian ring it has enough projectives (`exactStructure_enoughProjectives`), relative projectives agree with ambient finite projectives (`exactStructure_isProjective_iff`), and its projective stable category embeds fully faithfully into the stable category of all `A`-modules.
2. **Stable Hom–`Ext` isomorphism (Auslander–Bridger)**: for `M ∈ 𝒞` and finitely generated `N`, $\mathrm{Ext}^{k+1}_A(M, N) \simeq+ \underline{\mathrm{Hom}}_A(\Omega^{k+1} M, N)$ for every $k \ge 0$ (`ExtLeftOrthogonalRegularCat.extAddEquivStableHom`).
3. **Full faithfulness and equivalence of `Ω`**: `Ω : 𝒞_underline ⥤ 𝒞_underline` is full (`ExtLeftOrthogonalRegularCat.full_stableLoop`) and faithful (`ExtLeftOrthogonalRegularCat.faithful_stableLoop`) over a left Noetherian ring, while on `𝒟 = TauCeti.GorensteinProjectiveModuleCat A` the stable loop functor is an equivalence over any ring (`GorensteinProjectiveModuleCat.isEquivalence_stableLoop`).
4. **Schanuel transfer and self-orthogonality of syzygies and transposes**: over a two-sided Noetherian ring, kernels of finite projective presentations of Gorenstein projective modules are Gorenstein projective (`IsGorensteinProjective.of_shortExact_of_projective`). Self-orthogonality passes along any finite projective presentation of a module in `𝒞` (`extLeftOrthogonalRegular.extSelfAddEquivOfPresentation`, `extLeftOrthogonalRegular.isSelfOrthogonal_X₁_iff`) and to the Auslander–Bridger transpose `TauCeti.AuslanderReitenTranspose P.p` of any finite projective presentation `P` of a self-orthogonal Gorenstein projective module (`IsGorensteinProjective.isSelfOrthogonal_auslanderReitenTranspose`).
5. **Projectivity from finitely many self-orthogonal indecomposables**: over a left Artinian ring (resp. two-sided Artinian ring for `𝒟`), if there are only finitely many isomorphism classes of self-orthogonal indecomposable modules in `𝒞` (resp. `𝒟`), then every self-orthogonal indecomposable module in `𝒞` (resp. `𝒟`) is projective (`PaperLib.projective_of_finite_selfOrthogonal_extLeftOrthogonalRegular`, `PaperLib.projective_of_finite_selfOrthogonal_isGorensteinProjective`).

**Main declarations**

- `PaperLib.ExtLeftOrthogonalRegularCat`, `PaperLib.ExtLeftOrthogonalRegularCat.exactStructure`, `PaperLib.ExtLeftOrthogonalRegularCat.exactStructure_conflation_iff`, `PaperLib.ExtLeftOrthogonalRegularCat.exactStructure_enoughProjectives`, `PaperLib.ExtLeftOrthogonalRegularCat.exactStructure_isProjective_iff`, `PaperLib.ExtLeftOrthogonalRegularCat.stableIncl`, `PaperLib.ExtLeftOrthogonalRegularCat.stableLoop`, `PaperLib.ExtLeftOrthogonalRegularCat.syzygy`.
- `PaperLib.extOneAddEquivStableHomOfPresentation`, `PaperLib.ExtLeftOrthogonalRegularCat.extAddEquivStableHom`.
- `PaperLib.ExtLeftOrthogonalRegularCat.full_stableLoop`, `PaperLib.ExtLeftOrthogonalRegularCat.faithful_stableLoop`, `PaperLib.GorensteinProjectiveModuleCat.isEquivalence_stableLoop`.
- `PaperLib.IsGorensteinProjective.of_shortExact_of_projective`, `PaperLib.extLeftOrthogonalRegular.extSelfAddEquivOfPresentation`, `PaperLib.extLeftOrthogonalRegular.isSelfOrthogonal_X₁_iff`, `PaperLib.IsGorensteinProjective.isSelfOrthogonal_auslanderReitenTranspose`.
- `PaperLib.projective_of_finite_selfOrthogonal_extLeftOrthogonalRegular`, `PaperLib.projective_of_finite_selfOrthogonal_isGorensteinProjective`.

**Literature-linked results**

- *theorem, close match* — Equips the regular Ext-left-orthogonal subcategory with its conflation exact structure, constructs the projectively stable syzygy endofunctor Omega (an autoequivalence on GProj(A)), and identifies Ext^{n+1} with stable Hom from Omega^n. (5 declarations; Enochs & Jenda 1995)
- *theorem, close match* — Proves invariance of self-orthogonality under syzygies and the Auslander-Bridger transpose, and shows that self-orthogonal Gorenstein projectives with finitely many non-isomorphic syzygies are projective. (3 declarations; Auslander & Bridger 1969)

**Sources**: [Enochs & Jenda 2000](https://doi.org/10.1515/9783110803662), *Relative Homological Algebra*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Enochs & Jenda 1995](https://doi.org/10.1007/bf02572634), *Gorenstein injective and projective modules*; [Auslander & Bridger 1969](https://doi.org/10.1090/memo/0094), *Stable module theory*


### Auslander–Bridger Transpose Duality, `Ext¹` Sklyarenko Map, and Projective Dimension One

`PaperLib.RepresentationTheory.AuslanderReiten.TransposeDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AuslanderReiten/TransposeDuality.lean) · 30 public theorems · 9 definitions · 842 lines

This module develops the functorial `Ext` duality and homological theory of the Auslander–Bridger transpose `TauCeti.AuslanderReitenTranspose` over an arbitrary associative unital ring `A`:

1. Transpose duals, the Hügel–Bazzoni criterion for `pd(M) ≤ 1`, presentation independence up to projective homotopy equivalence, and projective-homotopy invariance of projective dimension.
2. Sklyarenko's natural monomorphism `AuslanderReiten.extOneToTensor` (`μ_N`), bimodule linearity, and the `N = A` identification `AuslanderReiten.transposeEquivExtOne`.
3. Homological characterizations (`M* = 0 → pd(Tr M) ≤ 1`, non-projectivity → `Tr M ≠ 0`).

**Main definitions**

- `AuslanderReiten.transposeDualEquivKer`: identification `Hom_{Aᵐᵒᵖ}(Tr p₁, A) ≃ₗ[A] ker p₁`.
- `AuslanderReiten.transposeTensorAddEquivCokernel`: additive equivalence `Tr p₁ ⊗_A N ≃+ Hom_A(P₁, N) / im(p₁*)`.
- `AuslanderReiten.extOneToTensor`: Sklyarenko's map `Ext¹_A(M, N) →+ Tr p₁ ⊗_A N`.
- `AuslanderReiten.extOneEquivTensor`: isomorphism `Ext¹_A(M, N) ≃+ Tr p₁ ⊗_A N` for injective `p₁`.
- `AuslanderReiten.balancedTensorSelfEquiv`: `Aᵐᵒᵖ`-linear equivalence `T ⊗_A A ≃ₗ[Aᵐᵒᵖ] T`.
- `AuslanderReiten.transposeEquivExtOne`: `Aᵐᵒᵖ`-linear equivalence `Tr p₁ ≃ₗ[Aᵐᵒᵖ] Ext¹_A(M, A)` for injective `p₁`.

**Main results**

- `AuslanderReiten.dualTranspose_subsingleton_iff_injective` and `AuslanderReiten.dualTranspose_op_subsingleton_iff_injective`: vanishing of `(Tr p₁)*` characterizes injectivity of `p₁`.
- `AuslanderReiten.exists_dualTranspose_subsingleton_iff_hasProjectiveDimensionLE_one`: the Hügel–Bazzoni criterion for `pd(M) ≤ 1`.
- `AuslanderReiten.isProjectiveHomotopyEquiv_of_presentations` and `AuslanderReiten.hasProjectiveDimensionLE_iff_of_isProjectiveHomotopyEquiv`: presentation independence up to projective homotopy equivalence and projective-homotopy invariance of projective dimension.
- `AuslanderReiten.extOneToTensor_injective`, `AuslanderReiten.extOneToTensor_naturality`, `AuslanderReiten.extOneToTensor_bijective_of_injective`, and `AuslanderReiten.extOneToTensor_bimodule_smul`: injectivity, naturality, bimodule linearity, and bijectivity for `extOneToTensor`.
- `AuslanderReiten.hasProjectiveDimensionLE_one_transpose_of_subsingleton_dual` and `AuslanderReiten.nontrivial_transpose_of_not_projective`: dual-vanishing dimension bound for `Tr M` and nontriviality for non-projective `M`.

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


