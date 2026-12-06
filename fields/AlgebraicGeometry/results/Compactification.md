# Compactification

Area `PaperLib.AlgebraicGeometry.Compactification` of DeepMind's PaperLib: 5 modules, 218 public theorems, 51 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Boundary` | 68 | Boundary Subschemes, Properness Rigidity, Modifications, and Dimension Bounds |
| `BoundaryBlowup` | 25 | Boundary Blow-Up Refinements and Cartier Divisorialization of the Boundary |
| `Existence` | 5 | Quasi-Affine Finite-Type Open Embeddings and Projective Nagata Compactification |
| `Permanence` | 46 | Compactifiable Morphisms, Permanence Laws, and Proper Postcomposition Adjunctions |
| `Valuative` | 74 | Valuative Centers, Boundary Escape, and Properness Criteria on Scheme Compactifications |

### Boundary Subschemes, Properness Rigidity, Modifications, and Dimension Bounds

`PaperLib.AlgebraicGeometry.Compactification.Boundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Compactification/Boundary.lean) · 68 public theorems · 12 definitions · 743 lines

For a compactification $C = (\overline{X}, j, p)$ of a scheme morphism $f : X \to S$, this module develops its Zariski boundary $\partial C := \overline{X} \setminus j(X)$, its reduced induced boundary subscheme $\partial_{\mathrm{red}} C \hookrightarrow \overline{X}$, properness and rigidity characterizations, non-dense coproduct compactifications over arbitrary nonempty bases, refinement modifications, and Krull dimension bounds.

**Main declarations**

- `TauCeti.Compactification.boundaryCloseds`, `TauCeti.Compactification.boundaryIdealSheaf`, `TauCeti.Compactification.boundary`, `TauCeti.Compactification.boundaryι`, `TauCeti.Compactification.boundaryToBase`, `TauCeti.Compactification.IsBoundarySupported`: boundary closed subset, reduced boundary subscheme, and boundary-supported ideal sheaves.
- `TauCeti.Compactification.isEmpty_pullback_j_boundaryι`, `TauCeti.Compactification.isBoundarySupported_iff_disjoint`, `TauCeti.Compactification.isBoundarySupported_iff_comap_eq_top`: interior-boundary partition, empty scheme-theoretic intersection, and characterizations of boundary support.
- `TauCeti.Compactification.isProper_tfae`, `TauCeti.Compactification.isProper_tfae_of_isDominant`, `TauCeti.DenseCompactification.isInitialIdentity`, `TauCeti.DenseCompactification.isoIdentity`, `TauCeti.DenseCompactification.isTerminalIdentity`, `TauCeti.Compactification.coprodBase`, `TauCeti.Compactification.exists_not_isDominant_and_nonempty_boundary`, `TauCeti.Compactification.coprodIdSpec`: properness criteria, dense rigidity, and non-dense coproduct compactifications over arbitrary nonempty bases.
- `TauCeti.Compactification.preimage_opensRange_j_eq`, `TauCeti.Compactification.boundaryMap`, `TauCeti.Compactification.preimage_boundaryCloseds_eq`, `TauCeti.Compactification.isModification_hom_h`, `TauCeti.Compactification.birational_Xbar`, `TauCeti.DenseCompactification.instIsModificationHomH`, `TauCeti.Compactification.topologicalKrullDim_Xbar_eq`, `TauCeti.Compactification.topologicalKrullDim_boundary_lt`: interior exactness, boundary maps, modifications, birationality, and boundary dimension drop.

**Literature-linked results**

- *theorem, exact match* — Equivalent properness characterizations for compactifications, proper birational modifications between compactifications, and strict boundary dimension bound. (4 declarations; Grothendieck 1961; Lütkebohmert 1993; Hartshorne 1977)

**Sources**: [Nagata 1962](https://doi.org/10.1215/kjm/1250524969), *Imbedding of an abstract variety in a complete variety*; [Lütkebohmert 1993](https://doi.org/10.1007/bf03026540), *On compactification of schemes*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


### Boundary Blow-Up Refinements and Cartier Divisorialization of the Boundary

`PaperLib.AlgebraicGeometry.Compactification.BoundaryBlowup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Compactification/BoundaryBlowup.lean) · 25 public theorems · 9 definitions · 451 lines

For a compactification $C = (\overline{X}, j, p)$ of a scheme morphism $f : X \to S$ and a boundary-supported quasi-coherent ideal sheaf $\mathcal{I}$ on $\overline{X}$ that is finitely generated on every affine open, blowing up $\overline{X}$ along $\mathcal{I}$ produces a refined compactification $C_{\mathcal{I}}$ of $f$ preserving schematic density whose pulled-back exceptional ideal sheaf $\pi_{\mathcal{I}}^*\mathcal{I}$ is an effective Cartier divisor supported in $\partial C_{\mathcal{I}}$. When $\overline{X}$ is locally Noetherian (for instance whenever $S$ is locally Noetherian), blowing up $\mathcal{I}_{\partial C}$ divisorializes the boundary so that $\partial C_{\mathcal{I}_{\partial C}} = \mathrm{V}(\pi_{\mathcal{I}_{\partial C}}^*\mathcal{I}_{\partial C})$.

**Main declarations**

- `TauCeti.Compactification.blowupAtBoundaryJ`, `TauCeti.Compactification.eq_blowupAtBoundaryJ`: unique quasi-compact open immersion lift $j_{\mathcal{I}} : X \hookrightarrow \mathrm{Bl}_{\mathcal{I}}(\overline{X})$ over $j(X)$.
- `TauCeti.Compactification.blowupAtBoundary`, `TauCeti.Compactification.blowupAtBoundaryToSelf`, `TauCeti.Compactification.isEffectiveCartier_comap_blowupAtBoundaryToSelf`, `TauCeti.Compactification.isBoundarySupported_comap_blowupToBase`, `TauCeti.Compactification.isSchemeTheoreticallyDominant_blowupAtBoundary`: refined compactification $C_{\mathcal{I}} \to C$, effective Cartier exceptional divisor, and schematic density preservation.
- `TauCeti.Compactification.divisorializeBoundary`, `TauCeti.Compactification.divisorializeBoundaryToSelf`, `TauCeti.Compactification.coe_boundaryCloseds_divisorializeBoundary`, `TauCeti.Compactification.boundaryCloseds_divisorializeBoundary`: Noetherian Cartier divisorialization of $\partial C$.
- `TauCeti.DenseCompactification.blowupAtBoundary`, `TauCeti.DenseCompactification.blowupAtBoundaryToSelf`, `TauCeti.DenseCompactification.divisorializeBoundary`, `TauCeti.DenseCompactification.divisorializeBoundaryToSelf`, `TauCeti.DenseCompactification.nontrivial_divisorializeBoundary_projectiveLine`: schematically dense boundary blow-ups, divisorializations, and a nontrivial witness on $\mathbb{A}^1_K \hookrightarrow \mathbb{P}^1_K$.

**Literature-linked results**

- *theorem, exact match* — Effectiveness of the pulled-back boundary Cartier divisor after blowing up and preservation of the boundary locus. (3 declarations; Lütkebohmert 1993; Hartshorne 1977)

**Sources**: [Nagata 1962](https://doi.org/10.1215/kjm/1250524969), *Imbedding of an abstract variety in a complete variety*; [Lütkebohmert 1993](https://doi.org/10.1007/bf03026540), *On compactification of schemes*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Quasi-Affine Finite-Type Open Embeddings and Projective Nagata Compactification

`PaperLib.AlgebraicGeometry.Compactification.Existence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Compactification/Existence.lean) · 5 public theorems · 0 definitions · 373 lines

Over any affine base scheme `S`, every morphism `f : X ⟶ S` locally of finite type from a quasi-affine scheme `X` embeds via a quasi-compact open immersion `X ↪ Spec A` into the spectrum of a finitely generated `Γ(S, ⊤)`-subalgebra `A ≤ Γ(X, ⊤)` (bypassing Hilbert's fourteenth problem for `Γ(X, ⊤)`) and therefore admits a schematically dense compactification whose ambient scheme is projective over `Γ(S, ⊤)`. In particular, every finite-dimensional punctured affine space `𝔸^ι_{R₀} \ {0} ⟶ Spec R₀` is compactifiable.

**Main declarations**

- `TauCeti.DenseCompactification.isProjectiveOver_projectiveClosure`, `TauCeti.DenseCompactification.isProjectiveOver_ofImmersion`
- `AlgebraicGeometry.exists_isOpenImmersion_isAffine_of_isQuasiAffine`
- `AlgebraicGeometry.exists_isProjectiveOver_denseCompactification_of_isImmersion`
- `AlgebraicGeometry.exists_isProjectiveOver_denseCompactification_of_isQuasiAffine`
- `AlgebraicGeometry.IsCompactifiable.of_isQuasiAffine`
- `AlgebraicGeometry.instIsCompactifiablePuncturedAffineSpace`
- `AlgebraicGeometry.isCompactifiable_puncturedPlane_rat`

**Literature-linked results**

- *theorem, exact match* — Affine finite-type open embedding of quasi-affine schemes, projective dense compactification existence, and punctured affine plane witness. (4 declarations; Grothendieck 1961; Nagata 1962; Lütkebohmert 1993)

**Sources**: [Nagata 1962](https://doi.org/10.1215/kjm/1250524969), *Imbedding of an abstract variety in a complete variety*; [Nagata 1963](https://doi.org/10.1215/kjm/1250524859), *A generalization of the imbedding problem of an abstract variety in a complete variety*; [Lütkebohmert 1993](https://doi.org/10.1007/bf03026540), *On compactification of schemes*; [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*


### Compactifiable Morphisms, Permanence Laws, and Proper Postcomposition Adjunctions

`PaperLib.AlgebraicGeometry.Compactification.Permanence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Compactification/Permanence.lean) · 46 public theorems · 20 definitions · 872 lines

For a morphism of schemes `f : X ⟶ S`, we define `AlgebraicGeometry.IsCompactifiable` asserting that `TauCeti.Compactification f` is nonempty (equivalently, `TauCeti.DenseCompactification f` is nonempty) and establish its permanence laws, proper postcomposition coreflective adjunctions, and non-compactifiable counterexamples:

- **Necessary conditions and permanence**: every compactifiable morphism is separated, quasi-compact, and locally of finite type; compactifiability holds for proper morphisms, finite-type morphisms between affine schemes, and quasi-compact immersions into proper `S`-schemes, respects source and target isomorphisms, and is stable under arbitrary base change, open restriction on the base, precomposition with quasi-compact immersions, fiber products over `S`, binary disjoint unions, proper postcomposition, and right cancellation along separated morphisms.
- **Proper postcomposition and coreflective adjunction**: postcomposing with a proper morphism `g : Y ⟶ S` yields a faithful functor `Compactification.postcompFunctor g` full on schematically dense sources, embedding `DenseCompactification f` as a coreflective full subcategory of `DenseCompactification (f ≫ g)` left adjoint to separated graph-closure cancellation `Compactification.ofCompFunctor f g`.
- **Non-compactifiable counterexamples**: over any field `K`, neither `Spec K[X₀, X₁, …] ⟶ Spec K` (affine, hence separated and quasi-compact, but not locally of finite type) nor the affine line with doubled origin over `Spec K` (quasi-compact and locally of finite type, but not separated) is compactifiable.

**Main declarations**

- `AlgebraicGeometry.IsCompactifiable`, `isCompactifiable_iff_nonempty_compactification`, `isCompactifiable_iff_nonempty_denseCompactification`
- `AlgebraicGeometry.IsCompactifiable.isSeparated`, `IsCompactifiable.quasiCompact`, `IsCompactifiable.locallyOfFiniteType`, `IsCompactifiable.of_isImmersion_proper`, `IsCompactifiable.of_isImmersion_comp`, `IsCompactifiable.of_comp`
- `TauCeti.Compactification.postcomp`, `TauCeti.Compactification.postcompFunctor`, `TauCeti.DenseCompactification.postcompFunctor`, `TauCeti.DenseCompactification.fullyFaithfulPostcompFunctor`
- `TauCeti.Compactification.ofCompGraph`, `TauCeti.Compactification.ofComp`, `TauCeti.Compactification.ofCompFunctor`, `TauCeti.DenseCompactification.postcompAdjunction`, `TauCeti.DenseCompactification.postcompDenseAdjunction`
- `TauCeti.Compactification.coprod`, `TauCeti.DenseCompactification.coprod`
- `AlgebraicGeometry.not_isCompactifiable_mvPolynomial_nat`, `AlgebraicGeometry.not_isCompactifiable_doubledOriginLine`, `AlgebraicGeometry.isCompactifiable_and_not_isProper_affineLine_rat`, `AlgebraicGeometry.nontrivial_and_not_isCompactifiable_doubledOriginLine_rat`

**Literature-linked results**

- *theorem, exact match* — Composition closure of compactifications and failure of compactifiability without finite type or separatedness. (4 declarations; Nagata 1963; Lütkebohmert 1993)

**Sources**: [Nagata 1962](https://doi.org/10.1215/kjm/1250524969), *Imbedding of an abstract variety in a complete variety*; [Nagata 1963](https://doi.org/10.1215/kjm/1250524859), *A generalization of the imbedding problem of an abstract variety in a complete variety*; [Lütkebohmert 1993](https://doi.org/10.1007/bf03026540), *On compactification of schemes*


### Valuative Centers, Boundary Escape, and Properness Criteria on Scheme Compactifications

`PaperLib.AlgebraicGeometry.Compactification.Valuative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Compactification/Valuative.lean) · 74 public theorems · 10 definitions · 946 lines

Given a morphism of schemes `f : X ⟶ S` and a compactification `C : Compactification f` (`X ⟶ C.Xbar ⟶ S`), every valuative commutative square `sq : ValuativeCommSq f` pushes forward along `C.j` to an ambient valuative square `toValuativeCommSq C sq : ValuativeCommSq C.p`. Because `C.p` is proper, `toValuativeCommSq C sq` admits a unique ambient lift `valuativeLift C sq : Spec (.of sq.R) ⟶ C.Xbar`, whose image of the closed point `IsLocalRing.closedPoint sq.R` defines the *valuative center* `valuativeCenter C sq : C.Xbar`.

**Main declarations**

- `Compactification.toValuativeCommSq`: ambient valuative square over `C.p`.
- `Compactification.valuativeLiftStruct`, `Compactification.valuativeLift`: unique ambient valuative lift `Spec (.of sq.R) ⟶ C.Xbar`.
- `Compactification.valuativeCenter`: image of `IsLocalRing.closedPoint sq.R` in `C.Xbar`.
- `Compactification.valuativeLift_comp_hom`, `Compactification.hom_valuativeCenter`: functoriality along refinement morphisms `C ⟶ D`.
- `Compactification.denseReplacement_valuativeLift_comp_imageι`, `Compactification.valuativeCenter_mem_closure_range_j`: factorization through dense replacement and membership of valuative centers in `closure (Set.range C.j)`.
- `Compactification.baseChangeValuativeCommSq`, `Compactification.baseChange_valuativeLift_comp_fst`, `Compactification.restrictValuativeCommSq`, `Compactification.restrict_valuativeLift_comp_ι`: compatibility with arbitrary base change and restriction over opens of the base.
- `Compactification.hasLift_iff_valuativeCenter_mem_range_j`, `Compactification.liftOfValuativeCenterMem`: valuative boundary dichotomy and explicit source lift.
- `Compactification.isProper_iff_forall_valuativeCenter_mem_range_j`, `Compactification.not_isProper_iff_exists_valuativeCenter_notMem_range_j`, `DenseCompactification.isProper_iff_forall_valuativeCenter_mem_range_j`: properness and boundary-escape criteria.
- `Compactification.affineLineInfinityValuativeSq`, `Compactification.affineLineOriginValuativeSq`, `Compactification.valuativeCenter_affineLineInfinityValuativeSq`, `Compactification.valuativeCenter_affineLineOrigin_ne_infinity`, `Compactification.nontrivial_projectiveLine_denseCompactification_Xbar`: concrete `K⟦X⟧`/`K⸨X⸩` test curves on `𝔸¹_K ↪ ℙ¹_K` and non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Closure membership of valuative centers and valuative criterion of properness phrased in terms of a dense compactification. (3 declarations; Grothendieck 1961; Hartshorne 1977)

**Sources**: [Grothendieck 1961](https://doi.org/10.1007/bf02699291), *Éléments de géométrie algébrique : II. Étude globale élémentaire de quelques classes de morphismes*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Lütkebohmert 1993](https://doi.org/10.1007/bf03026540), *On compactification of schemes*


