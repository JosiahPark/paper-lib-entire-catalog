# Descent

Area `PaperLib.AlgebraicGeometry.Descent` of DeepMind's PaperLib: 5 modules, 176 public theorems, 41 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Contraction` | 56 | Scheme Contractions, Categorical Quotients, Clopen Rigidity, and Fpqc Descent |
| `GradedProj/Basic` | 12 | Intrinsic Scheme Descent Datum on Projective Spectra |
| `GradedProj/Effective` | 31 | Stable-Open Frame Descent and Effective Descent of Projective Spectra |
| `GradedProj/ScalarExt` | 21 | Scalar-Extended Gradings and Irrelevant-Ideal Comparison for Graded Descent |
| `MorphismProperties` | 56 | Fpqc and Fppf Descent of Morphism and Scheme Properties |

### Scheme Contractions, Categorical Quotients, Clopen Rigidity, and Fpqc Descent

`PaperLib.AlgebraicGeometry.Descent.Contraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Descent/Contraction.lean) · 56 public theorems · 7 definitions · 958 lines

Contraction morphisms of schemes $c : X \to Y$: topological quotient maps with section ring isomorphisms $c^\sharp_U : \Gamma(Y, U) \xrightarrow{\sim} \Gamma(X, c^{-1}(U))$ for all opens $U \subseteq Y$ (equivalently, $\eta_c : \mathcal{O}_Y \xrightarrow{\sim} c_* \mathcal{O}_X$).

**Main declarations**

- `AlgebraicGeometry.Scheme.Hom.IsContraction`, `isContraction_def`, `isContraction_iff`, `forall_isIso_app_iff_isIso_unit`, `isContraction_iff_isQuotientMap_and_isIso_unit`, `forall_isIso_app_iff_isIso_c`, `isContraction_iff_isQuotientMap_and_isIso_c`, `IsContraction.isIso_c`, `IsContraction.of_isIso`, `IsContraction.comp`, `instIsContractionMorphismRestrict`, `instIsContractionResLE`, `IsContraction.of_isClosedMap`, `IsContraction.of_universallyClosed`, `IsContraction.of_universallyClosed_of_isIso_c`, `IsContraction.instIsStableUnderComposition`, `IsContraction.instIsMultiplicative`: contractions, module-unit and comorphism characterizations, and closure properties.
- `IsContraction.desc`, `IsContraction.homEquiv`, `instEpiOfIsContraction`, `factorsThrough_iff_forall_algClosed_points`, `IsContraction.existsUnique_comp_eq_of_geometricFibers`, `IsContraction.homEquivGeometricFibers`, `IsContraction.isoOfFibersEq`, `isIso_iff_isContraction_and_injective`: universal quotient bijection, epimorphism property, geometric-fiber descent, and fiber-uniqueness criteria.
- `AlgebraicGeometry.Scheme.idempotentClopensOrderIso`, `AlgebraicGeometry.Scheme.Hom.clopensOrderIso`, `nonempty_iff_of_isIso_appTop`, `preconnectedSpace_iff_of_isIso_appTop`, `connectedSpace_iff_of_isIso_appTop`: Boolean order isomorphisms between global idempotents and clopen subsets, and connectedness rigidity.
- `IsContraction.of_isPullback`, `instIsContractionPullbackSnd`, `IsContraction.of_fpqc`, `universallyClosed_and_isContraction_of_pullback_snd`, `instIsContractionProjectiveLineOver`, `not_injective_projectiveLine_over`, `not_isIso_projectiveLine_over`, `not_isContraction_affineLine_rat`, `not_isContraction_quadraticAdjoinRoot_rat`, `not_isContraction_coprodFold_rat`: flat base change, fpqc descent, and projective-line witnesses.

**Sources**: Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Vistoli 2004](https://arxiv.org/abs/math/0412512), *Notes on Grothendieck topologies, fibered categories and descent theory*; [Thomason & Trobaugh 2007](https://doi.org/10.1007/978-0-8176-4576-2_10), *Higher Algebraic K-Theory of Schemes and of Derived Categories*


### Intrinsic Scheme Descent Datum on Projective Spectra

`PaperLib.AlgebraicGeometry.Descent.GradedProj.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Descent/GradedProj/Basic.lean) · 12 public theorems · 9 definitions · 493 lines

We construct the intrinsic scheme descent datum `D.proj ℬ` on $\mathrm{Proj}(\mathcal{B}) \to \mathrm{Spec}(S)$ over $\mathrm{Spec}(S) \to \mathrm{Spec}(R)$ attached to an arbitrary graded algebra descent datum $D$ on an $\mathbb{N}$-graded $S$-algebra $(B, \mathcal{B})$ (without any flatness assumption on $S$ over $R$), together with the scalar-restriction isomorphism `projRestrictScalarsIso`, the action-space fiber-product identification `projActionIso`, and contravariant functoriality `Hom.proj`.

**Main declarations**

- `TauCeti.Algebra.DescentDatum.projRestrictScalarsIso`: canonical scheme isomorphism between $\mathrm{Proj}$ of $\mathcal{B}$ restricted to $R$ and $\mathrm{Proj}(\mathcal{B})$.
- `TauCeti.Algebra.DescentDatum.isPullback_proj_leftScalar`, `TauCeti.Algebra.DescentDatum.projActionIso`: fiber-product identification $\mathrm{Proj}(S \otimes_R \mathcal{B}) \cong \mathrm{Spec}(S) \times_{\mathrm{Spec}(R)} \mathrm{Proj}(\mathcal{B})$.
- `TauCeti.Algebra.DescentDatum.proj`: intrinsic scheme descent datum on $\mathrm{Proj}(\mathcal{B})$ relative to $\mathrm{Spec}(S) \to \mathrm{Spec}(R)$.
- `TauCeti.Algebra.DescentDatum.Hom.proj`, `TauCeti.Algebra.DescentDatum.Hom.id_proj`, `TauCeti.Algebra.DescentDatum.Hom.comp_proj`: contravariant functoriality of `D.proj` on graded morphisms of algebra descent data.

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Vistoli 2004](https://arxiv.org/abs/math/0412512), *Notes on Grothendieck topologies, fibered categories and descent theory*


### Stable-Open Frame Descent and Effective Descent of Projective Spectra

`PaperLib.AlgebraicGeometry.Descent.GradedProj.Effective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Descent/GradedProj/Effective.lean) · 31 public theorems · 9 definitions · 679 lines

We endow the descent-stable open subsets of a scheme descent datum with a complete Heyting algebra (`Order.Frame`) structure, prove the fpqc order isomorphism between opens of a base scheme and stable opens of its base change, establish base-change compatibility and flat effectivity of the intrinsic descent datum `D.proj ℬ` on $\mathrm{Proj}(\mathcal{B})$, and deduce faithfully flat descent of quasi-projective open subschemes together with concrete witnesses on $\mathbb{P}^1_{\mathbb{Q}}$.

**Main declarations**

- `TauCeti.DescentDatum.StableOpens`, `TauCeti.DescentDatum.instSupSetStableOpens`, `TauCeti.DescentDatum.instCompleteLatticeStableOpens`, `TauCeti.DescentDatum.instFrameStableOpens`: complete Heyting lattice of $D$-stable opens.
- `TauCeti.DescentDatum.stableOpensOrderIsoOfIso`: order isomorphism of stable opens along an isomorphism of scheme descent data.
- `TauCeti.DescentDatum.baseChangeStableOpensOrderIso`: fpqc order isomorphism `X₀.left.Opens ≃o (baseChange p X₀).StableOpens`.
- `TauCeti.Algebra.DescentDatum.projBaseChangeHom`: canonical descent-datum isomorphism exhibiting base-change compatibility of `D.proj`.
- `TauCeti.Algebra.DescentDatum.toBaseChangeDescendedProjHom`, `TauCeti.Algebra.DescentDatum.projDescendedHom`, `TauCeti.Algebra.DescentDatum.exists_baseChange_hom_isIso_proj`: canonical descent-datum isomorphism exhibiting flat effectivity of `D.proj ℬ` under `[Module.Flat R S]`.
- `TauCeti.Algebra.DescentDatum.projStableOpensOrderIso`, `TauCeti.Algebra.DescentDatum.descendProjOpen`, `TauCeti.Algebra.DescentDatum.projRestrictDescendedHom`: faithfully flat quasi-projective open descent on $\mathrm{Proj}(\mathcal{B})$.
- `TauCeti.DescentDatum.exists_not_isStable_baseChange_spec_prod`, `TauCeti.Algebra.DescentDatum.exists_proper_isStable_projectiveLine_baseChange`: concrete non-stability and nontrivial proper stable-open witnesses.

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Vistoli 2004](https://arxiv.org/abs/math/0412512), *Notes on Grothendieck topologies, fibered categories and descent theory*


### Scalar-Extended Gradings and Irrelevant-Ideal Comparison for Graded Descent

`PaperLib.AlgebraicGeometry.Descent.GradedProj.ScalarExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Descent/GradedProj/ScalarExt.lean) · 21 public theorems · 9 definitions · 380 lines

We construct the two scalar-extended $\mathbb{N}$-gradings `leftScalarGrading` ($S \otimes_R \mathcal{B}$) and `rightScalarGrading` ($\mathcal{B} \otimes_R S$) on the base changes of a graded $S$-algebra $(B, \mathcal{B})$ along $R \to S$, prove the unconditional irrelevant-ideal equality $(S \otimes_R B)_+ = \rho_D(B_+)(S \otimes_R B)$ for any graded algebra descent datum $D$ without flatness hypotheses, and induce the canonical $\mathrm{Spec}(S \otimes_R S)$-isomorphism `scalarExtProjIso` between their projective spectra.

**Main declarations**

- `HomogeneousIdeal.map_irrelevant_le_irrelevant`: any graded ring homomorphism maps the irrelevant ideal into the irrelevant ideal of the codomain.
- `TauCeti.Algebra.DescentDatum.leftScalarGrading`, `TauCeti.Algebra.DescentDatum.rightScalarGrading`: the two scalar-extended $\mathbb{N}$-gradings on $S \otimes_R B$ and $B \otimes_R S$, with `GradedAlgebra` structure on `rightScalarGrading`.
- `TauCeti.Algebra.DescentDatum.rightScalarTensorToGradeZero`, `TauCeti.Algebra.DescentDatum.leftScalarTensorToGradeZero`, `TauCeti.Algebra.DescentDatum.rightScalarProjToSpecTensor`, `TauCeti.Algebra.DescentDatum.leftScalarProjToSpecTensor`: structure morphisms of the two scalar-extended projective spectra over $\mathrm{Spec}(S \otimes_R S)$.
- `TauCeti.Algebra.DescentDatum.gradedIsoHom`, `TauCeti.Algebra.DescentDatum.gradedIsoInv`: the graded $(S \otimes_R S)$-algebra gluing isomorphism $\psi_D$ and its inverse $\psi_D^{-1}$.
- `TauCeti.Algebra.DescentDatum.irrelevant_baseChange_eq_map_gradedCoaction`, `TauCeti.Algebra.DescentDatum.irrelevant_le_map_gradedCoaction`, `TauCeti.Algebra.DescentDatum.irrelevant_le_radical_map_gradedCoaction`: unconditional irrelevant-ideal equality $(S \otimes_R B)_+ = \rho_D(B_+)(S \otimes_R B)$ and consequences.
- `TauCeti.Algebra.DescentDatum.scalarExtProjIso`: $\mathrm{Spec}(S \otimes_R S)$-isomorphism between the two scalar-extended projective spectra of $(B, \mathcal{B})$.

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Vistoli 2004](https://arxiv.org/abs/math/0412512), *Notes on Grothendieck topologies, fibered categories and descent theory*


### Fpqc and Fppf Descent of Morphism and Scheme Properties

`PaperLib.AlgebraicGeometry.Descent.MorphismProperties` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Descent/MorphismProperties.lean) · 56 public theorems · 7 definitions · 931 lines

We prove fpqc and fppf descent for eight classes of scheme morphisms (quasi-compact, quasi-separated, separated, finite type, finite presentation, proper, integral, and universal homeomorphisms), descent of absolute scheme properties along covering morphisms, and concrete witnesses for the irredundancy of each fpqc hypothesis and the non-descent of affineness.

**Main declarations**

- `AlgebraicGeometry.QuasiCompact.of_pullback_snd_of_fpqc`, `AlgebraicGeometry.QuasiCompact.descendsAlong_surjective_inf_flat_inf_quasiCompact`, `AlgebraicGeometry.QuasiSeparated.descendsAlong_surjective_inf_flat_inf_quasiCompact`, `AlgebraicGeometry.IsSeparated.descendsAlong_surjective_inf_flat_inf_quasiCompact`, `AlgebraicGeometry.descendsAlong_locallyOfFiniteType_inf_quasiCompact_fpqc`, `AlgebraicGeometry.descendsAlong_finitePresentation_fpqc`, `AlgebraicGeometry.IsProper.descendsAlong_surjective_inf_flat_inf_quasiCompact`, `AlgebraicGeometry.IsIntegralHom.descendsAlong_surjective_inf_flat_inf_quasiCompact`, `AlgebraicGeometry.IsUniversalHomeomorphism.descendsAlong_surjective_inf_flat_inf_quasiCompact`: fpqc (and corresponding fppf) `MorphismProperty.DescendsAlong` instances and `pullback.snd` equivalences for the eight morphism classes.
- `AlgebraicGeometry.compactSpace_iff_of_surjective_of_quasiCompact`, `AlgebraicGeometry.quasiSeparatedSpace_of_surjective_of_quasiCompact`, `AlgebraicGeometry.isReduced_of_surjective_of_flat`, `AlgebraicGeometry.isLocallyNoetherian_of_fpqc`, `AlgebraicGeometry.isNoetherian_of_fpqc`: descent of absolute topological and ring-theoretic scheme properties.
- `AlgebraicGeometry.sharpness_without_quasiCompact`, `AlgebraicGeometry.sharpness_without_surjective`, `AlgebraicGeometry.sharpness_without_flat`, `AlgebraicGeometry.non_descent_isAffine_projectiveLine`: concrete irredundancy and non-descent witnesses.

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des Topos et Cohomologie Etale des Schémas*; [Vistoli 2004](https://arxiv.org/abs/math/0412512), *Notes on Grothendieck topologies, fibered categories and descent theory*


