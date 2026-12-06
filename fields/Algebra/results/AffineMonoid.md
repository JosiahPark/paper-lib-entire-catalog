# Affine Monoid

Area `PaperLib.Algebra.AffineMonoid` of DeepMind's PaperLib: 17 modules, 856 public theorems, 155 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 59 | Affine Monoids, Lattice Embeddings, Dimension, and Unit Quotients |
| `CSemigroup/Basic` | 45 | Quotients of Affine Semigroups, Positive Integer Cones, and C-Semigroups |
| `CSemigroup/Frobenius` | 68 | Gaps, Frobenius Elements, Symmetry, Irreducibility, and Witnesses for C-Semigroups |
| `ConeSemigroup/Basic` | 120 | Affine Integer Cones, Extremal Rays, Cone Semigroups, and Irreducibility |
| `ConeSemigroup/MonomialInvariants` | 102 | Monomial Invariants, Ordinary Cone Semigroups, and Irreducibility |
| `ConeSemigroup/WilfConjectures` | 36 | Generalized and Extended Wilf Conjectures for Cone Semigroups |
| `Face` | 60 | Faces of Commutative and Affine Additive Monoids |
| `GoodSemigroup/Basic` | 82 | Good Value Sets, Good Semigroups, Ideals, and Fibers |
| `GoodSemigroup/Delgado` | 17 | Projections and Delgado's Recursive Determination of Good Value Sets |
| `GoodSemigroup/Maximal` | 47 | Maximal Points, `(p, q)` Invariants, and Combinatorial Duality for Good Value Sets |
| `Gordan` | 59 | Gordan's Lemma, Rational Cones, and Finiteness of Normalization |
| `HilbertBasis` | 35 | Pointed Affine Monoids, Positive Integral Gradings, and the Hilbert Basis |
| `Normal/GroupAlgebra` | 15 | Halfspace Integrality, Torsion-Free Group Algebras, and Grothendieck Integral Closure |
| `Normal/HochsterGilmer` | 27 | The Hochster--Gilmer Normality Criterion and Module-Finiteness of Normalization |
| `Seminormal/Basic` | 32 | Normal and Seminormal Monoids, Asymptotic Saturation, and Permanence of Normality |
| `Seminormal/Characterization` | 33 | Swan's Characterizations of Seminormality and Separating Witnesses |
| `Seminormal/UnitSplitting` | 19 | Unit-Group Splitting of Affine Monoids and Normal Affine Monoids |

### Affine Monoids, Lattice Embeddings, Dimension, and Unit Quotients

`PaperLib.Algebra.AffineMonoid.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AffineMonoid/Basic.lean) · 59 public theorems · 12 definitions · 1,022 lines

This module develops structural characterizations, permanence properties, separating non-examples, lattice embeddings, Grothendieck dimension formulas, and reduced unit quotients for affine commutative monoids, extending `Mathlib.Algebra.AffineMonoid.Basic` and `Mathlib.Algebra.AffineMonoid.Embedding`.

**Main declarations**

- `isAffineAddMonoid_iff`, `isAffineMonoid_iff`, `AddEquiv.isAffineAddMonoid_iff`, `MulEquiv.isAffineMonoid_iff`: characterization and isomorphism invariance of affine monoids.
- `Finsupp.instAddMonoidFG`, `DFinsupp.instAddMonoidFG`, `DirectSum.instAddMonoidFG`, `AddSubmonoid.FG.isAffineAddMonoid`, `AffineAddMonoid.MaxBool`, `not_isAffineAddMonoid_rat`, `not_isAffineAddMonoid_zmod_two`, `AffineAddMonoid.not_isAffineAddMonoid_maxBool`: permanence properties and nontrivial separating non-examples for the three defining axioms of affine monoids.
- `Algebra.GrothendieckAddGroup.hasUniqueDiv_iff`, `Algebra.GrothendieckAddGroup.exists_eq_of_sub_of`, `AffineAddMonoid.grothendieckAddEquivPiInt`, `AffineAddMonoid.piIntEmbedding`, `isAffineAddMonoid_iff_exists_injective_fg_piInt`, `AffineAddMonoid.exists_injective_piInt_iff_dim_le`: Grothendieck freeness, lattice embedding characterization, and minimality of `AffineAddMonoid.dim`.
- `AffineAddMonoid.dim_congr`, `AffineAddMonoid.dim_eq_zero_iff_subsingleton`, `AffineAddMonoid.dim_prod`, `AffineAddMonoid.dim_nat`, `AffineAddMonoid.dim_int`, `AffineAddMonoid.dim_pi_nat`, `AffineAddMonoid.dim_pi_int`: dimension formulas.
- `AddMonoid.unitAddSubmonoid`, `AddCommMonoid.unitAddCon`, `AddCommMonoid.ReducedAddMonoid`, `AddCommMonoid.toReduced`, `AddCommMonoid.hasUniqueDiv_reducedAddMonoid_iff`: the unit submonoid, unit congruence, reduced unit quotient, and its torsion-freeness criterion.
- `AffineAddMonoid.torsionQuotientSubmonoid`, `AffineAddMonoid.not_hasUniqueDiv_reduced_torsionQuotientSubmonoid`, `AffineAddMonoid.not_isAffineAddMonoid_reduced_torsionQuotientSubmonoid`: explicit two-dimensional affine submonoid of `ℤ × ℤ` whose reduced quotient has nontrivial `2`-torsion.

**Literature-linked results**

- *theorem, exact match* — Lattice embeddings of affine monoids into ℤ^d, unit submonoids and reduced unit quotients, and torsion-quotient witness. (7 declarations; Bruns & Gubeladze 2009; Rosales & García-Sánchez 1999)
- *theorem, exact match* — Characterization and permanence of affine monoids, dimension additivity, torsion-freeness criterion for reduced quotients, and non-affine quotient witness. (6 declarations; Bruns & Gubeladze 2009; Rosales & García-Sánchez 1999)

**Sources**: [Bruns & Gubeladze 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Rosales & García-Sánchez 1999](https://openalex.org/W651067426), *Finitely Generated Commutative Monoids*


### Quotients of Affine Semigroups, Positive Integer Cones, and C-Semigroups

`PaperLib.Algebra.AffineMonoid.CSemigroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AffineMonoid/CSemigroup/Basic.lean) · 45 public theorems · 8 definitions · 644 lines

This module develops quotients of additive submonoids by positive integers, positive integer cones, and `𝒞`-semigroups in `Fin p → ℕ`.

**Main declarations**

- `AddSubmonoid.nsmulQuotient`: the quotient submonoid `{x : M | d • x ∈ S}` for any additive commutative monoid `M` and `d : ℕ`, with `nsmulQuotient_def`, `mem_nsmulQuotient_iff`, `le_nsmulQuotient`, `nsmulQuotient_one`, `nsmulQuotient_nsmulQuotient`, `nsmulQuotient_inf`, and `nsmulQuotient_eq_self_of_nsmulSaturated`.
- `AddSubmonoid.nsmulQuotientRelSubmonoid`, `AddSubmonoid.nsmulQuotientProjHom`, `AddSubmonoid.closure_image_hilbertBasis_nsmulQuotientRelSubmonoid`, `AddSubmonoid.FG.nsmulQuotient`: finite generation of `S.nsmulQuotient d` for finitely generated `S ≤ Fin p → ℕ` via Gordan's lemma on `(M | -d I_p) (λ, x)^t = 0` and projection of its Hilbert basis.
- `AffineAddMonoid.natToRat`, `AffineAddMonoid.natToInt`, `AddSubmonoid.IsPosIntCone`, `AddSubmonoid.FG.nsmulSaturation_isPosIntCone`, `AddSubmonoid.FG.nsmulSaturation_eq_latticePoints_hull`, `AddSubmonoid.isPosIntCone_iff_exists_finite_eq_latticePoints`: positive integer cones in `Fin p → ℕ` and their equivalence with lattice points of finitely generated rational cones.
- `AddSubmonoid.IsCSemigroup`, `AddSubmonoid.IsCSemigroup.fg`, `AddSubmonoid.IsCSemigroup.nsmulSaturation_eq`, `AddSubmonoid.IsCSemigroup.nsmulQuotient`: `𝒞`-semigroups, automatic finite generation, recovery of the ambient cone as saturation, and closure under positive integer quotients.

**Literature-linked results**

- *theorem, exact match* — Quotient submonoid S / d = {x | d • x ∈ S}, positive integer cones, and 𝒞-semigroups in ℕ^p. (4 declarations; Failla, Peterson & Utano 2015; Rosales & García-Sánchez 2009)
- *theorem, exact match* — Finite generation of positive-integer quotients via Hilbert bases, cone-hull saturation identity, and finite generation and quotient closure of 𝒞-semigroups. (6 declarations; Failla, Peterson & Utano 2015; Bruns & Gubeladze 2009)

**Sources**: [Bruns & Gubeladze 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Failla, Peterson & Utano 2015](https://doi.org/10.1007/s00233-015-9690-8), *Algorithms and basic asymptotics for generalized numerical semigroups in ℕ^d*


### Gaps, Frobenius Elements, Symmetry, Irreducibility, and Witnesses for C-Semigroups

`PaperLib.Algebra.AffineMonoid.CSemigroup.Frobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AffineMonoid/CSemigroup/Frobenius.lean) · 68 public theorems · 15 definitions · 1,152 lines

Flags: 2 formalization caveats

This module develops monomial-order transport on `Fin p → ℕ`, gaps, genus, pseudo-Frobenius elements, fundamental gaps, Apéry sets, Frobenius elements, and the characterization of irreducible `𝒞`-semigroups as symmetric or pseudo-symmetric, together with separating witnesses on `Fin 2 → ℕ`.

**Main declarations**

- `MonomialOrder.piAddEquivSyn`: additive equivalence `(Fin p → ℕ) ≃+ m.syn` with monotonicity and strict addition monotonicity.
- `AddSubmonoid.cGaps`, `AddSubmonoid.cGenus`, `AddSubmonoid.cPseudoFrobenius`, `AddSubmonoid.cFundamentalGaps`, `AddSubmonoid.cAperySet`, `AddSubmonoid.frobeniusElem`: gap invariants, quotient transport for fundamental gaps, Apéry sets, and Frobenius elements.
- `AddSubmonoid.IsCIrreducible`, `AddSubmonoid.IsCSymmetric`, `AddSubmonoid.IsCPseudoSymmetric`, `AddSubmonoid.IsCSemigroup.mem_cGaps_iff_exists_cPseudoFrobenius`, `AddSubmonoid.IsCSemigroup.isCSymmetric_iff`, `AddSubmonoid.IsCSemigroup.isCPseudoSymmetric_iff`, `AddSubmonoid.IsCSemigroup.isCIrreducible_iff_isCSymmetric_or_isCPseudoSymmetric`: characterizations of gaps, symmetry, pseudo-symmetry, and irreducibility for `𝒞`-semigroups.
- `AffineAddMonoid.upperDiagCone`, `AffineAddMonoid.omitOneZeroSubmonoid`, `AffineAddMonoid.omitTwoOneZeroSubmonoid`, `AffineAddMonoid.omitAxesSubmonoid`: concrete witnesses on `Fin 2 → ℕ`.

**Literature-linked results**

- *theorem, exact match* — Gaps, genus, pseudo-Frobenius elements, fundamental gaps, Apéry sets, monomial-order Frobenius element, and irreducibility/symmetry predicates for 𝒞-semigroups. (10 declarations; Failla, Peterson & Utano 2015; Rosales & García-Sánchez 2009)
- *theorem, exact match* — Frobenius-element properties under quotients by 2, fundamental-gap characterization, and symmetric/pseudo-symmetric characterization of irreducible 𝒞-semigroups. (6 declarations; Failla, Peterson & Utano 2015; Rosales & García-Sánchez 2009)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Bruns & Gubeladze 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Failla, Peterson & Utano 2015](https://doi.org/10.1007/s00233-015-9690-8), *Algorithms and basic asymptotics for generalized numerical semigroups in ℕ^d*


### Affine Integer Cones, Extremal Rays, Cone Semigroups, and Irreducibility

`PaperLib.Algebra.AffineMonoid.ConeSemigroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AffineMonoid/ConeSemigroup/Basic.lean) · 120 public theorems · 23 definitions · 1,440 lines

Flags: 2 formalization caveats

This module develops the foundational polyhedral and combinatorial theory of affine integer cones `C ⊆ ℕ^p` (modeled on `Fin p →₀ ℕ`), primitive integral ray generators, extremal rays, finite complement submonoids (`C`-semigroups), gap sets, genus, minimal systems of generators (`msg`), embedding dimension, cone-induced order-ideal boxes, special gaps, irreducible `C`-semigroups, and saturated and Arf submonoids relative to `C`.

**Main declarations**

- `ConeSemigroup.orthantToRat`, `ConeSemigroup.orthantToReal`, `ConeSemigroup.orthantToInt`, `ConeSemigroup.vec2`: canonical additive embeddings of `Fin p →₀ ℕ` into `Fin p → ℚ`, `Fin p → ℝ`, and `Fin p → ℤ`, together with the two-dimensional coordinate constructor `vec2`.
- `ConeSemigroup.latticePointsReal_eq_latticePointsRat`, `ConeSemigroup.IsAffineIntegerCone`, `ConeSemigroup.IsPrimitiveInCone`, `ConeSemigroup.IsExtremalRay`, `ConeSemigroup.rayGen`, `ConeSemigroup.extremalRays`, `ConeSemigroup.exists_nonneg_rat_sum_rayGen`, `ConeSemigroup.extremalRays_top`: coincidence of rational and real conic lattice points, affine integer cones, uniqueness of primitive ray generators, finiteness and `ℚ≥0`-spanning of extremal rays, and explicit coordinate extremal rays of `⊤`.
- `ConeSemigroup.IsConeSemigroup`, `ConeSemigroup.gaps`, `ConeSemigroup.genus`, `ConeSemigroup.msg`, `ConeSemigroup.embeddingDim`, `ConeSemigroup.closure_msg`, `ConeSemigroup.IsConeSemigroup.fg`, `ConeSemigroup.msg_eq_image_hilbertBasis`, `ConeSemigroup.eraseGenerator`: `C`-semigroups, gap sets, genus, minimal generating sets of atoms, automatic finite generation via degree prefix splitting, Hilbert-basis identification, and single-atom erasure.
- `ConeSemigroup.coneLe`, `ConeSemigroup.coneBox`, `ConeSemigroup.ceil_half_coneBox_le_genus`, `ConeSemigroup.specialGaps`, `ConeSemigroup.adjoinSpecialGap`, `ConeSemigroup.IsIrreducibleConeSemigroup`, `ConeSemigroup.isIrreducibleConeSemigroup_iff_ncard_specialGaps_eq_one`, `ConeSemigroup.IsArfConeSemigroup`, `ConeSemigroup.IsSaturatedConeSemigroup`, `ConeSemigroup.IsSaturatedConeSemigroup.isArfConeSemigroup`: cone partial order, order-ideal boxes, genus lower bound, special-gap over-semigroups, characterization of irreducibility by a unique special gap, and saturation implying the Arf property.

**Literature-linked results**

- *theorem, exact match* — Affine integer cones, primitive extremal ray generators, cone semigroups, gaps, genus, minimal systems of generators, special gaps, and Arf/saturated predicates. (14 declarations; Failla, Peterson & Utano 2015; Rosales & García-Sánchez 2009)
- *theorem, exact match* — Unique primitive ray generators, finiteness of extremal rays, adjunction of special gaps, unique-special-gap irreducibility criterion, and saturated ⇒ Arf. (5 declarations; Failla, Peterson & Utano 2015; Rosales & García-Sánchez 2009)

**Sources**: [Bruns & Gubeladze 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Failla, Peterson & Utano 2015](https://doi.org/10.1007/s00233-015-9690-8), *Algorithms and basic asymptotics for generalized numerical semigroups in ℕ^d*


### Monomial Invariants, Ordinary Cone Semigroups, and Irreducibility

`PaperLib.Algebra.AffineMonoid.ConeSemigroup.MonomialInvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AffineMonoid/ConeSemigroup/MonomialInvariants.lean) · 102 public theorems · 19 definitions · 1,456 lines

Flags: 5 formalization caveats

This module develops monomial-order invariants of `C`-semigroups `S ⊆ C ⊆ Fin p →₀ ℕ`, including finite initial segments, primary weights, Frobenius elements, Frobenius rank `N(f)`, small elements `N(S)` and `n(S)`, multiplicity `m(S)`, conductor `c(S)`, ray multiplicity `mult_τ(S)`, ordinary `C`-semigroups `S_c` and `Δ(f)`, the irreducible extremal construction `Δ(C, f)`, the irreducibility genus characterization, and explicit `degLex` specializations in arbitrary dimension and dimension `2`.

**Main declarations**

- `ConeSemigroup.HasFiniteInitialSegments`, `ConeSemigroup.primaryWeight`, `ConeSemigroup.IsPrimaryWeight`, `ConeSemigroup.coneLe_imp_toSyn_le`, `ConeSemigroup.zero_toSyn_lt`: initial segments, primary weights, and order compatibility.
- `ConeSemigroup.HasFrobenius`, `ConeSemigroup.frobenius`, `ConeSemigroup.frobeniusRank`, `ConeSemigroup.smallElements`, `ConeSemigroup.smallCount`, `ConeSemigroup.smallCount_add_genus`, `ConeSemigroup.multiplicity`, `ConeSemigroup.conductor`, `ConeSemigroup.rayMultiplicity`: monomial-order invariants of `C`-semigroups and the small-element counting identity.
- `ConeSemigroup.ordinarySemigroup`, `ConeSemigroup.IsOrdinaryConeSemigroup`, `ConeSemigroup.deltaOrdinary`, `ConeSemigroup.irreducibleDelta`, `ConeSemigroup.isIrreducibleConeSemigroup_iff_genus_eq_ceil_half_coneBox`: ordinary and irreducible `C`-semigroups and the irreducibility genus criterion.
- `ConeSemigroup.hasFiniteInitialSegments_degLex`, `ConeSemigroup.isPrimaryWeight_degLex`, `ConeSemigroup.degLex_vec2_lt_iff`, `ConeSemigroup.degLex_vec2_le_iff`, `ConeSemigroup.ncard_lt_top_degLex_vec2`, `ConeSemigroup.frobeniusRank_top_degLex_vec2`, `ConeSemigroup.rayMultiplicity_ordinary_top_degLex_zero`, `ConeSemigroup.rayMultiplicity_ordinary_top_degLex_one`: `degLex` specializations.

**Literature-linked results**

- *theorem, exact match* — Monomial-order invariants (Frobenius element/rank, small elements, multiplicity, conductor, ray multiplicity) and ordinary/extremal irreducible cone semigroups. (13 declarations; Failla, Peterson & Utano 2015; Rosales & García-Sánchez 2009)
- *theorem, exact match* — Genus vs. Frobenius-rank bound, minimality of ray multiplicities, ceiling-half cone-box genus characterization of irreducibility, and irreducibility of extremal Δ-semigroups. (5 declarations; Failla, Peterson & Utano 2015; Rosales & García-Sánchez 2009)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Bruns & Gubeladze 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Failla, Peterson & Utano 2015](https://doi.org/10.1007/s00233-015-9690-8), *Algorithms and basic asymptotics for generalized numerical semigroups in ℕ^d*


### Generalized and Extended Wilf Conjectures for Cone Semigroups

`PaperLib.Algebra.AffineMonoid.ConeSemigroup.WilfConjectures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AffineMonoid/ConeSemigroup/WilfConjectures.lean) · 36 public theorems · 8 definitions · 512 lines

Flags: states conjecture(s)

This module develops gap-dominated sets and counts for generalized numerical semigroups `S ⊆ ⊤ ⊆ Fin p →₀ ℕ`, formulates both the Generalized Wilf Conjecture for generalized numerical semigroups and the Extended Wilf Conjecture for `C`-semigroups in arbitrary affine integer cones `C ⊆ Fin p →₀ ℕ`, proves that the Generalized Wilf inequality implies the Extended Wilf inequality on `⊤ = ℕ^p`, and verifies base cases including ordinary semigroups under `degLex` and a non-trivial two-dimensional witness.

**Main declarations**

- `ConeSemigroup.gapDominatedSet`, `ConeSemigroup.gapDominatedCount`, `ConeSemigroup.gapDominatedSemigroupSet`, `ConeSemigroup.gapDominatedSemigroupCount`: the order-ideal closure `γ`-set `{x | ∃ h ∈ gaps ⊤ S, x ≤ h}`, its semigroup trace `ν`-set `gapDominatedSet S ∩ S`, their cardinalities `γ(S)` and `ν(S)`, finiteness, the partition `gapDominatedCount S = gapDominatedSemigroupCount S + genus ⊤ S`, and the comparison `gapDominatedSemigroupCount S ≤ smallCount ⊤ S m`.
- `ConeSemigroup.SatisfiesGeneralizedWilf`, `ConeSemigroup.GeneralizedWilfConjecture`: the Generalized Wilf inequality `p * gapDominatedCount S ≤ gapDominatedSemigroupCount S * e(S)` and the Generalized Wilf Conjecture for `0 < p`.
- `ConeSemigroup.SatisfiesExtendedWilf`, `ConeSemigroup.ExtendedWilfConjecture`: the Extended Wilf condition `S = C ∨ frobeniusRank C m (frobenius C S m) + 1 ≤ n(S) * e(S)` and the Extended Wilf Conjecture over affine integer cones `C`.
- `ConeSemigroup.SatisfiesGeneralizedWilf.satisfiesExtendedWilf`, `ConeSemigroup.GeneralizedWilfConjecture.satisfiesExtendedWilf_top`: implication from Generalized Wilf to Extended Wilf on `⊤`.
- `ConeSemigroup.gapDominatedSet_deltaOrdinary_top`, `ConeSemigroup.gapDominatedCount_deltaOrdinary_top`, `ConeSemigroup.gapDominatedSet_ordinarySemigroup_top`, `ConeSemigroup.gapDominatedCount_ordinarySemigroup_top_degLex_vec2`, `ConeSemigroup.satisfiesGeneralizedWilf_deltaOrdinary_top_degLex_vec2_zero_one`: ordinary semigroup specializations and a two-dimensional non-trivial witness.

**Literature-linked results**

- *theorem, exact match* — Gap-dominated sets and counts together with the Generalized and Extended Wilf inequality predicates for generalized numerical and cone semigroups. (6 declarations; Wilf 1978; Delgado 2020; Failla, Peterson & Utano 2015)
- *conjecture, exact match* — Open Generalized Wilf Conjecture for generalized numerical semigroups in ℕ^p and Extended Wilf Conjecture for C-semigroups in affine integer cones. (2 declarations; Wilf 1978; Delgado 2020)
- *theorem, exact match* — Implication from the Generalized Wilf inequality to the Extended Wilf inequality and explicit ordinary-semigroup verification witnesses. (5 declarations; Wilf 1978; Delgado 2020; Failla, Peterson & Utano 2015)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Wilf 1978](https://doi.org/10.1080/00029890.1978.11994639), *A Circle-Of-Lights Algorithm for the "Money-Changing Problem"*; [Delgado 2020](https://doi.org/10.1007/978-3-030-40822-0_4), *Conjecture of Wilf: A Survey*; [Failla, Peterson & Utano 2015](https://doi.org/10.1007/s00233-015-9690-8), *Algorithms and basic asymptotics for generalized numerical semigroups in ℕ^d*


### Faces of Commutative and Affine Additive Monoids

`PaperLib.Algebra.AffineMonoid.Face` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AffineMonoid/Face.lean) · 60 public theorems · 7 definitions · 955 lines

This module develops the intrinsic face theory of additive commutative monoids and affine additive monoids on Mathlib's canonical `AddSubmonoid.AddSaturated` predicate and bundled complete lattice `SaturatedAddSubmonoid M` (extending `Mathlib.Algebra.Group.Submonoid.Saturation`).

**Main declarations**

- `AddSubmonoid.instAddCancelCommMonoid`, `AddSubmonoid.instHasUniqueDiv`, `SaturatedAddSubmonoid.instAddCancelCommMonoid`, `SaturatedAddSubmonoid.instHasUniqueDiv`, `SaturatedAddSubmonoid.instSubsingletonAddUnits`, `SaturatedAddSubmonoid.instAddMonoidFG`, `SaturatedAddSubmonoid.instAddMonoidFGToAddSubmonoid`: inherited cancellativity, torsion-freeness, pointedness, and finite generation on additive submonoids and faces.
- `AddSubmonoid.mem_saturation_bot_iff`, `SaturatedAddSubmonoid.toAddSubmonoid_bot`, `AddSubmonoid.toAddSubmonoid_saturation_bot`, `AddSubmonoid.addSaturated_bot_iff_subsingleton_addUnits`, `SaturatedAddSubmonoid.toAddSubmonoid_bot_eq_bot_iff`: identification of the bottom face with `AddMonoid.unitAddSubmonoid M` and pointedness criterion for `{0}` to be a face.
- `AddSubmonoid.AddSaturated.isAddUnit_coe_iff`, `SaturatedAddSubmonoid.isAddUnit_coe_iff`, `AddSubmonoid.AddSaturated.subsingleton_addUnits_iff`, `AddSubmonoid.AddSaturated.addIrreducible_coe_iff`, `SaturatedAddSubmonoid.addIrreducible_coe_iff`, `AddSubmonoid.AddSaturated.setOf_addIrreducible_eq`: restriction of additive units and additive irreducibles to faces.
- `AddSubmonoid.AddSaturated.closure_inter_eq`, `AddSubmonoid.AddSaturated.fg_of_fg`, `AddSubmonoid.AddSaturated.addMonoidFG`, `AddSubmonoid.AddSaturated.isAffineAddMonoid`, `SaturatedAddSubmonoid.isAffineAddMonoid`: generator restriction and permanence of finite generation and `IsAffineAddMonoid` on faces.
- `AddSubmonoid.AddSaturated.mem_hilbertBasis_iff`, `AddSubmonoid.AddSaturated.hilbertBasis_eq_preimage`, `AddSubmonoid.AddSaturated.map_subtype_hilbertBasis`, `SaturatedAddSubmonoid.mem_hilbertBasis_iff`, `SaturatedAddSubmonoid.hilbertBasis_eq_preimage`, `SaturatedAddSubmonoid.map_subtype_hilbertBasis`, `SaturatedAddSubmonoid.closure_hilbertBasis_eq`: Hilbert basis of a face as the intersection of the ambient Hilbert basis with the face.
- `AddMonoidHom.addSaturated_mker_of_nonneg`, `AddMonoidHom.kerFace`, `AddMonoidHom.kerFace_def`, `AddMonoidHom.mem_kerFace_iff`, `AddMonoidHom.toAddSubmonoid_kerFace`, `AddMonoidHom.coe_kerFace`: exposed kernel faces of nonnegative homomorphisms `φ : M →+ ℤ`.
- `SaturatedAddSubmonoid.instFinite`, `AddSubmonoid.AddSaturated.mem_iff_exists_add_eq_nsmul_sum`, `AddSubmonoid.AddSaturated.saturation_closure_singleton_sum`, `SaturatedAddSubmonoid.saturation_closure_singleton_sum`, `SaturatedAddSubmonoid.exists_saturation_closure_singleton`: finiteness of the face lattice and single-interior-element face saturation.
- `AddSubmonoid.AddSaturated.of_mem_closure_image_iff`, `SaturatedAddSubmonoid.of_mem_closure_image_iff`, `AddSubmonoid.dim_le_of_le`, `AddSubmonoid.AddSaturated.dim_lt_of_lt`, `AddSubmonoid.AddSaturated.dim_lt_dim_of_ne_top`, `SaturatedAddSubmonoid.dim_le_of_le`, `SaturatedAddSubmonoid.dim_lt_of_lt`, `SaturatedAddSubmonoid.dim_lt_dim_of_ne_top`: Grothendieck subgroup separation and strict dimension drop along proper face inclusions.
- `SaturatedAddSubmonoid.natProdBotFace`, `SaturatedAddSubmonoid.natProdFstFace`, `SaturatedAddSubmonoid.natProdSndFace`, `SaturatedAddSubmonoid.natProdTopFace`, `SaturatedAddSubmonoid.nodup_natProdFaces`, `AddSubmonoid.fg_closure_two_nat`, `AddSubmonoid.not_addSaturated_closure_two_nat`, `AddSubmonoid.dim_closure_two_nat`, `AddSubmonoid.not_addSaturated_bot_int`: concrete face and non-face witnesses on `ℕ × ℕ`, `ℕ`, and `ℤ`.

**Literature-linked results**

- *theorem, exact match* — Kernel faces of additive homomorphisms and explicit face lattice of ℕ × ℕ. (5 declarations; Bruns & Gubeladze 2009)
- *theorem, exact match* — Unit characterization of the minimal face, Hilbert-basis compatibility with faces, strict dimension drop for proper faces, and complete face list of ℕ². (5 declarations; Bruns & Gubeladze 2009)

**Sources**: [Bruns & Gubeladze 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Rosales & García-Sánchez 1999](https://openalex.org/W651067426), *Finitely Generated Commutative Monoids*


### Good Value Sets, Good Semigroups, Ideals, and Fibers

`PaperLib.Algebra.AffineMonoid.GoodSemigroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AffineMonoid/GoodSemigroup/Basic.lean) · 82 public theorems · 16 definitions · 952 lines

This module develops the foundational combinatorial theory of good value sets, good semigroups, good semigroup ideals, minimum elements, conductors, Frobenius vectors, and open and closed fibers in `ι → ℤ` over a finite index type `ι`.

**Main declarations**

- `GoodSemigroup.IsGoodValueSet`, `GoodSemigroup.IsGoodSemigroup`, `GoodSemigroup.IsGoodSemigroupIdeal`, `GoodSemigroup.isGoodValueSet_iff_exists_lower_upper`, `GoodSemigroup.IsGoodSemigroup.nonneg`: defining axioms of good value sets, good semigroups, and good semigroup ideals, equivalence with unconstrained upper-bound vectors, and nonnegativity of good semigroups.
- `GoodSemigroup.translate`, `GoodSemigroup.IsGoodValueSet.translate`, `GoodSemigroup.IsGoodSemigroupIdeal.translate`: translation action on subsets of `ι → ℤ` and invariance of good value sets and good semigroup ideals.
- `GoodSemigroup.IsGoodValueSet.minElem`, `GoodSemigroup.IsGoodValueSet.conductor`, `GoodSemigroup.IsGoodValueSet.frobenius`, `GoodSemigroup.indicatorVec`, `GoodSemigroup.basisVec`: existence, uniqueness, and full API for the minimum element, conductor, Frobenius vector, and subset/coordinate indicator vectors.
- `GoodSemigroup.openFiber`, `GoodSemigroup.closedFiber`, `GoodSemigroup.coordOpenFiber`, `GoodSemigroup.coordClosedFiber`, `GoodSemigroup.fiber`, `GoodSemigroup.openFiber_eq_iInter_coordClosedFiber`, `GoodSemigroup.coordOpenFiber_eq_coordClosedFiber`: open and closed fibers and their intersection identities.
- `GoodSemigroup.IsGoodValueSet.fiber_frobenius_eq_empty`, `GoodSemigroup.IsGoodValueSet.mem_of_forall_coordClosedFiber_nonempty`, `GoodSemigroup.IsGoodValueSet.openFiber_nonempty_of_forall_coordClosedFiber_nonempty`, `GoodSemigroup.IsGoodValueSet.exists_coord_eq_and_lt_and_fiber_eq_empty`: vanishing of the Frobenius fiber, infimum closure of fibers, and existence of empty-fiber witnesses below empty coordinate closed fibers.
- `GoodSemigroup.twoBranchSemigroup`, `GoodSemigroup.isGoodSemigroup_twoBranchSemigroup`, `GoodSemigroup.nonGoodSet`, `GoodSemigroup.not_isGoodValueSet_nonGoodSet`: concrete positive and negative witnesses on `Fin 2 → ℤ`.

**Literature-linked results**

- *theorem, exact match* — Good value sets, good semigroups, good semigroup ideals, minimum element, conductor, Frobenius vector, and open/closed fibers in ℤ^ι. (9 declarations; Barucci, Dobbs & Fontana 1997; Delgado 1987)
- *theorem, exact match* — Existence and uniqueness of minimum and conductor vectors, fiber intersection identities, empty Frobenius fiber, and coordinate-fiber membership criterion. (5 declarations; Barucci, Dobbs & Fontana 1997; Delgado 1987)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Barucci, Dobbs & Fontana 1997](https://doi.org/10.1090/memo/0598), *Maximality properties in numerical semigroups and applications to one-dimensional analytically irreducible local domains*; [Delgado 1987](https://doi.org/10.1007/bf01174799), *The semigroup of values of a curve singularity with several branches*


### Projections and Delgado's Recursive Determination of Good Value Sets

`PaperLib.Algebra.AffineMonoid.GoodSemigroup.Delgado` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AffineMonoid/GoodSemigroup/Delgado.lean) · 17 public theorems · 2 definitions · 739 lines

This module develops coordinate projections of good value sets, good semigroups, and good semigroup ideals, and proves Delgado's recursive combinatorial characterization of a good value set in `ι → ℤ` (for `2 ≤ Fintype.card ι`) in terms of its codimension-one projections and its relative maximal points.

**Main declarations**

- `GoodSemigroup.proj`, `GoodSemigroup.proj_def`, `GoodSemigroup.mem_proj_iff`, `GoodSemigroup.restrict_mem_proj`, `GoodSemigroup.proj_mono`, `GoodSemigroup.proj_translate`, `GoodSemigroup.IsGoodValueSet.proj`, `GoodSemigroup.IsGoodSemigroup.proj`, `GoodSemigroup.IsGoodSemigroupIdeal.proj`: coordinate projection onto a subset `J : Finset ι` and permanence of good value sets, good semigroups, and good semigroup ideals.
- `GoodSemigroup.IsGoodValueSet.exists_isRelativeMaximal_of_notMem`: if `α ∉ E` projects into every codimension-one projection of a good value set `E` (with `2 ≤ Fintype.card ι`), then there exists a relative maximal point `β` of `E` with `α ∈ fiber Set.univ β`.
- `GoodSemigroup.IsGoodValueSet.mem_iff_delgado`, `GoodSemigroup.IsGoodValueSet.mem_iff_delgado_forall_proper_proj`, `GoodSemigroup.IsGoodValueSet.eq_of_proj_eq_of_isRelativeMaximal_iff`: Delgado's recursive membership criterion for a good value set `E ⊆ ι → ℤ` with `2 ≤ Fintype.card ι`, its equivalent formulation over all proper nonempty projections, and uniqueness from codimension-one projections and relative maximal points.
- `GoodSemigroup.threeBranchRelativeMaxSemigroup`, `GoodSemigroup.isGoodSemigroup_threeBranchRelativeMaxSemigroup`, `GoodSemigroup.isRelativeMaximal_one_threeBranchRelativeMaxSemigroup`, `GoodSemigroup.not_mem_threeBranchRelativeMaxSemigroup_and_mem_proj`, `GoodSemigroup.not_mem_twoBranchSemigroup_and_mem_proj`: concrete witnesses in dimensions `2` and `3`, including a three-branch good semigroup with a genuine relative maximal point showing that the relative-maximal exclusion in Delgado's criterion is strictly needed.

**Literature-linked results**

- *theorem, exact match* — Coordinate projections of good value sets and three-branch relative-maximal witness semigroup. (2 declarations; Delgado 1987; Barucci, Dobbs & Fontana 1997)
- *theorem, exact match* — Delgado's recursive determination of a good value set in ℤ^ι from its codimension-one coordinate projections and relative maximal points. (6 declarations; Delgado 1987)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Delgado 1987](https://doi.org/10.1007/bf01174799), *The semigroup of values of a curve singularity with several branches*; [Barucci, Dobbs & Fontana 1997](https://doi.org/10.1090/memo/0598), *Maximality properties in numerical semigroups and applications to one-dimensional analytically irreducible local domains*


### Maximal Points, `(p, q)` Invariants, and Combinatorial Duality for Good Value Sets

`PaperLib.Algebra.AffineMonoid.GoodSemigroup.Maximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AffineMonoid/GoodSemigroup/Maximal.lean) · 47 public theorems · 10 definitions · 840 lines

This module develops the theory of maximal points of good value sets, finiteness of the set of maximal points, the combinatorial invariants `pIndex` and `qIndex`, absolute and relative maximal points, maximals of type `(p, q)`, and the combinatorial duality and symmetry theorems for triples of good value sets satisfying `E + E' ⊆ EJ`.

**Main declarations**

- `GoodSemigroup.IsMaximalPoint`, `GoodSemigroup.maximalPoints`, `GoodSemigroup.IsGoodValueSet.mem_box_of_isMaximalPoint`, `GoodSemigroup.IsGoodValueSet.finite_maximalPoints`: maximal points, bounding box between `minElem` and `conductor`, and finiteness of `maximalPoints E`.
- `GoodSemigroup.pIndex`, `GoodSemigroup.qIndex`, `GoodSemigroup.le_pIndex_iff`, `GoodSemigroup.qIndex_le_iff`, `GoodSemigroup.pIndex_lt_qIndex`, `GoodSemigroup.mem_iff_qIndex_le_card`, `GoodSemigroup.isMaximalPoint_iff_mem_and_one_le_pIndex`: the `(p, q)` invariants and their full API (monotonicity, translation invariance, membership and maximality characterizations).
- `GoodSemigroup.IsAbsoluteMaximal`, `GoodSemigroup.IsRelativeMaximal`, `GoodSemigroup.IsMaximalOfType`, `GoodSemigroup.isAbsoluteMaximal_iff_pIndex_of_isMaximalPoint`, `GoodSemigroup.isAbsoluteMaximal_iff_pIndex`, `GoodSemigroup.isRelativeMaximal_iff_pIndex_qIndex`: special classes of maximal points and their `(p, q)` characterizations.
- `GoodSemigroup.subset_fiber_empty_of_add_subset`, `GoodSemigroup.not_both_coordClosedFiber_nonempty`, `GoodSemigroup.eq_fiber_empty_of_coordClosedFiber_iff`, `GoodSemigroup.coordClosedFiber_nonempty_of_eq_fiber_empty`, `GoodSemigroup.card_le_pIndex_add_qIndex_sub_one`, `GoodSemigroup.pIndex_add_qIndex_sub_one_eq_card_of_coordClosedFiber_iff`, `GoodSemigroup.coordClosedFiber_nonempty_of_pIndex_add_qIndex_eq_card`, `GoodSemigroup.isMaximalPoint_of_add_subset`: combinatorial duality and symmetry theorems.
- `GoodSemigroup.isMaximalPoint_zero_twoBranchSemigroup`, `GoodSemigroup.not_isMaximalPoint_two_twoBranchSemigroup`, `GoodSemigroup.threeBranchSemigroup`, `GoodSemigroup.isAbsoluteMaximal_zero_threeBranchSemigroup`, `GoodSemigroup.not_isRelativeMaximal_zero_threeBranchSemigroup`: concrete witnesses on `Fin 2 → ℤ` and `Fin 3 → ℤ`.

**Literature-linked results**

- *theorem, exact match* — Maximal points, (p, q)-index invariants, and absolute/relative maximal points of good value sets. (7 declarations; Delgado 1987; Barucci, Dobbs & Fontana 1997)
- *theorem, exact match* — Finiteness of maximal points, p-index characterizations of maximal and absolute maximal points, and combinatorial duality under E + E' ⊆ E_J. (5 declarations; Delgado 1987; Barucci, Dobbs & Fontana 1997)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Delgado 1987](https://doi.org/10.1007/bf01174799), *The semigroup of values of a curve singularity with several branches*; [Barucci, Dobbs & Fontana 1997](https://doi.org/10.1090/memo/0598), *Maximality properties in numerical semigroups and applications to one-dimensional analytically irreducible local domains*


### Gordan's Lemma, Rational Cones, and Finiteness of Normalization

`PaperLib.Algebra.AffineMonoid.Gordan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AffineMonoid/Gordan.lean) · 59 public theorems · 10 definitions · 962 lines

This module develops Gordan's lemma in both homogeneous Diophantine and rational polyhedral cone form, identifies the positive-multiple saturation of any submonoid `S` of an abelian group `G` with the lattice points of the `ℚ`-cone generated by `S` in `ℚ ⊗[ℤ] G`, and establishes finite halfspace presentations, finite generation, Grothendieck group invariance, and dimension preservation for monoid normalizations.

**Main declarations**

- `AddMonoidHom.nonnegSubmonoid`, `AddMonoidHom.linearSystemSubmonoid`: the nonnegativity submonoid `{x : M | ∀ i, 0 ≤ ℓ i x}` and mixed homogeneous linear system submonoid `{x : M | (∀ j, ψ j x = 0) ∧ ∀ i, 0 ≤ ℓ i x}` cut out by indexed families of additive homomorphisms.
- `AddCommMonoid.normalization`, `AddCommMonoid.toNormalization`: the normalization (integral saturation) `(AddMonoidHom.mrange GrothendieckAddGroup.of).nsmulSaturation` of an additive commutative monoid inside its Grothendieck group, together with the canonical homomorphism `M →+ normalization M`.
- `AddMonoidHom.fg_nonnegSubmonoid`, `AddMonoidHom.isAffineAddMonoid_nonnegSubmonoid`, `AddMonoidHom.fg_linearSystemSubmonoid`, `AddMonoidHom.isAffineAddMonoid_linearSystemSubmonoid`: homogeneous Diophantine Gordan's lemma for finite systems of integral linear inequalities and equations on finitely generated and affine additive monoids.
- `Submodule.FG.exists_eq_nonnegSubmonoid_latticePoints`, `Submodule.FG.fg_latticePoints`, `Submodule.FG.isAffineAddMonoid_latticePoints`, `PointedCone.fg_latticePoints_hull_finset`: rational cone Gordan's lemma via subspace reduction and Minkowski--Weyl duality.
- `AddSubmonoid.mem_nsmulSaturation_iff_tmul_mem_hull`, `AddSubmonoid.nsmulSaturation_eq_latticePoints_hull`, `AddSubmonoid.FG.exists_eq_nonnegSubmonoid_nsmulSaturation`, `AddSubmonoid.FG.nsmulSaturation_of_addGroupFG`: rational cone characterization, unconditional finite halfspace presentation, and finite generation of positive-multiple saturations in finitely generated abelian groups.
- `AddCommMonoid.grothendieckNormalizationAddEquiv`, `AddCommMonoid.fg_normalization`, `AddCommMonoid.isAffineAddMonoid_normalization`, `AffineAddMonoid.dim_normalization`: canonical Grothendieck group isomorphism, finite generation, affine permanence, and dimension invariance of monoid normalization, together with nontrivial witnesses on `ℤ × ℤ` and `AffineAddMonoid.cuspSubmonoid`.

**Literature-linked results**

- *theorem, exact match* — Halfspace and homogeneous linear-system solution submonoids and integral-closure normalization of commutative monoids. (5 declarations; Bruns & Gubeladze 2009; Bruns & Ichim 2010)
- *theorem, exact match* — Gordan's lemma for lattice points of rational polyhedral cones, finite halfspace presentation of saturation/normalization, and affinity of the normalization of an affine monoid. (5 declarations; Bruns & Gubeladze 2009; Bruns & Ichim 2010)

**Sources**: [Bruns & Gubeladze 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Rosales & García-Sánchez 1999](https://openalex.org/W651067426), *Finitely Generated Commutative Monoids*; [Bruns & Ichim 2010](https://doi.org/10.1016/j.jalgebra.2010.01.031), *Normaliz: Algorithms for affine monoids and rational cones*


### Pointed Affine Monoids, Positive Integral Gradings, and the Hilbert Basis

`PaperLib.Algebra.AffineMonoid.HilbertBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AffineMonoid/HilbertBasis.lean) · 35 public theorems · 3 definitions · 869 lines

This module develops pointed (unit-free) additive commutative monoids, strictly positive integral gradings, the four-way characterization of pointedness on affine additive monoids via rational polyhedral cone separation, and the existence, inclusion-minimality, uniqueness, equivariance, product decomposition, and explicit computation of the Hilbert basis.

**Main declarations**

- `AddCommMonoid.subsingleton_addUnits_iff`, `AddCommMonoid.isAddUnit_iff_eq_zero_of_subsingleton`: pointedness (`Subsingleton (AddUnits M)`) characterized by `x + y = 0 → x = 0`.
- `AddCommMonoid.HasPositiveGrading`, `AddCommMonoid.hasPositiveGrading_iff`, `AddEquiv.hasPositiveGrading_iff`: existence of a strictly positive integral grading `δ : M →+ ℤ` (`x ≠ 0 → 0 < δ x`), invariance under additive equivalences, and closure under submonoids and binary products.
- `AddCommMonoid.HasPositiveGrading.subsingleton_addUnits`, `AddCommMonoid.HasPositiveGrading.finite_divisors`: unit-freeness and finiteness of principal divisor sets `{y : M | ∃ z : M, y + z = x}` on finitely generated positively graded monoids.
- `AffineAddMonoid.pointed_tfae`, `AffineAddMonoid.subsingleton_addUnits_iff_hasPositiveGrading`, `AffineAddMonoid.subsingleton_addUnits_iff_exists_nat_grading`, `AffineAddMonoid.subsingleton_addUnits_iff_dvd_antisymm`, `AffineAddMonoid.finite_divisors_of_subsingleton_addUnits`: equivalence of pointedness, positive `ℤ`-gradings, zero-reflecting `ℕ`-gradings, and antisymmetry of intrinsic divisibility on affine additive monoids, together with `AddCommMonoid.hasPositiveGrading_nat` and `AddCommMonoid.not_hasPositiveGrading_int`.
- `AffineAddMonoid.hilbertBasis`, `AffineAddMonoid.mem_hilbertBasis_iff`, `AffineAddMonoid.closure_hilbertBasis`, `AffineAddMonoid.closure_eq_top_and_minimal_iff_eq_hilbertBasis`, `AffineAddMonoid.finset_closure_eq_top_and_minimal_iff_eq_hilbertBasis`, `AffineAddMonoid.card_hilbertBasis_le_card_of_closure_eq_top`, `AffineAddMonoid.card_eq_card_hilbertBasis_iff`, `AffineAddMonoid.hilbertBasis_map_addEquiv`, `AffineAddMonoid.hilbertBasis_prod`: the Hilbert basis of a pointed finitely generated monoid and its generation, minimality, uniqueness, equivariance, and binary product decomposition.
- `AffineAddMonoid.hilbertBasis_nat`, `AffineAddMonoid.hilbertBasis_pi_nat`, `AffineAddMonoid.cuspSubmonoid`, `AffineAddMonoid.isAffineAddMonoid_cuspSubmonoid`, `AffineAddMonoid.dim_cuspSubmonoid`, `AffineAddMonoid.hilbertBasis_cuspSubmonoid`: explicit Hilbert bases of `ℕ`, `Fin d → ℕ`, and the numerical cusp monoid `⟨2, 3⟩_ℕ`.

**Literature-linked results**

- *theorem, exact match* — Strictly positive integral grading predicate, canonical Hilbert basis of a pointed affine monoid, and the cusp submonoid ⟨2, 3⟩. (3 declarations; Bruns & Gubeladze 2009; Bruns & Ichim 2010)
- *theorem, exact match* — Equivalence of pointedness, positive grading, and divisibility antisymmetry; existence, uniqueness, minimality, and product formula for the Hilbert basis. (6 declarations; Bruns & Gubeladze 2009; Bruns & Ichim 2010)

**Sources**: [Bruns & Gubeladze 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Rosales & García-Sánchez 1999](https://openalex.org/W651067426), *Finitely Generated Commutative Monoids*; [Bruns & Ichim 2010](https://doi.org/10.1016/j.jalgebra.2010.01.031), *Normaliz: Algorithms for affine monoids and rational cones*


### Halfspace Integrality, Torsion-Free Group Algebras, and Grothendieck Integral Closure

`PaperLib.Algebra.AffineMonoid.Normal.GroupAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AffineMonoid/Normal/GroupAlgebra.lean) · 15 public theorems · 2 definitions · 674 lines

This module establishes the foundational ring-theoretic bridges between monoid saturation and integral closure for commutative monoid algebras:

1. **Nonnegative halfspaces and torsion-free monoid algebra domains**: defines the nonnegative halfspace submonoid `AddMonoidHom.nonnegHalfspace ℓ = {x : M | 0 ≤ ℓ x}` with its inherited finite-generation, affine, and normality instances, and registers `TwoUniqueSums`, `TwoUniqueProds`, and `IsDomain` for cancellative torsion-free monoid algebras.
2. **Halfspace integrality and torsion-free group algebras**: proves that over an integral domain `R` and cancellative torsion-free `M`, any element of `AddMonoidAlgebra R M` integral over `R[ℓ.nonnegHalfspace]` has monomial support contained in `ℓ.nonnegHalfspace`, and deduces that every torsion-free group algebra `AddMonoidAlgebra R G` / `MonoidAlgebra R G` over an integrally closed domain `R` is integrally closed.
3. **Support characterization of integral closure in `R[Gp(M)]`**: proves that over an integral domain `R` and cancellative torsion-free `M`, an element `f : R[GrothendieckAddGroup M]` is integral over `R[M]` if and only if its monomial support lies in `AddCommMonoid.normalization M` (equivalently, `f` lies in `(mapDomainRingHom R (AddCommMonoid.normalization M).subtype).range`).

**Main declarations**

- `AddMonoidHom.nonnegHalfspace`, `AddMonoidHom.nonnegHalfspace_def`, `AddMonoidHom.mem_nonnegHalfspace_iff`, `AddMonoidHom.nonnegHalfspace_eq_nonnegSubmonoid_unit`: the nonnegative halfspace submonoid `{x : M | 0 ≤ ℓ x}` and its finiteness/normality instances.
- `HasUniqueDiv.instTwoUniqueSumsOfIsCancelAdd`, `HasUniqueRoots.instTwoUniqueProdsOfIsCancelMul`, `Algebra.GrothendieckAddGroup.instHasUniqueDivOfIsCancelAdd`, `AddMonoidAlgebra.isDomain_of_hasUniqueDiv`, `MonoidAlgebra.isDomain_of_hasUniqueRoots`: unique sums/products and integral domain structure for cancellative torsion-free monoid algebras.
- `AddMonoidAlgebra.mem_range_mapDomainRingHom_subtype_iff`, `AddMonoidAlgebra.nonneg_of_mem_support_of_isIntegralElem_nonnegHalfspace`, `AddMonoidAlgebra.mem_range_nonnegHalfspace_of_isIntegralElem`, `AddMonoidAlgebra.isIntegralElem_nonnegHalfspace_iff_support_subset`, `AddMonoidAlgebra.isIntegralElem_nonnegHalfspace_iff_mem_range`: halfspace integrality.
- `AddMonoidAlgebra.isIntegrallyClosed_of_hasUniqueDiv`, `MonoidAlgebra.isIntegrallyClosed_of_hasUniqueRoots`: integral closedness of torsion-free group algebras.
- `AddMonoidAlgebra.isIntegralElem_grothendieckOf_of_support_subset_normalization`, `AddMonoidAlgebra.isIntegralElem_grothendieckOf_iff_support_subset_normalization`, `AddMonoidAlgebra.isIntegralElem_grothendieckOf_iff_mem_range_normalization`: monomial support characterization of the integral closure of `R[M]` inside `R[GrothendieckAddGroup M]`.

**Literature-linked results**

- *theorem, exact match* — Nonnegative halfspace submonoid {x | 0 ≤ ℓ x} induced by an additive functional ℓ. (1 declaration; Gilmer 1984; Hochster 1972)
- *theorem, exact match* — Domain and normality properties of torsion-free abelian group algebras and monomial-support characterization of integral elements over monoid algebras. (5 declarations; Gilmer 1984; Hochster 1972)

**Sources**: [Gilmer 1984](https://openalex.org/W382720801), *Commutative Semigroup Rings*; [Bruns & Gubeladze 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Hochster 1972](https://doi.org/10.2307/1970791), *Rings of Invariants of Tori, Cohen-Macaulay Rings Generated by Monomials, and Polytopes*


### The Hochster--Gilmer Normality Criterion and Module-Finiteness of Normalization

`PaperLib.Algebra.AffineMonoid.Normal.HochsterGilmer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AffineMonoid/Normal/HochsterGilmer.lean) · 27 public theorems · 2 definitions · 709 lines

This module builds on `PaperLib.Algebra.AffineMonoid.Normal.GroupAlgebra` to establish:

1. **Localization to `R[Gp(M)]` and the Hochster--Gilmer normality criterion**: realizes `AddMonoidAlgebra R (GrothendieckAddGroup M)` as the monomial localization of `AddMonoidAlgebra R M`, identifies `R[AddCommMonoid.normalization M]` with the integral closure of `R[M]` in `FractionRing R[M] ≃ₐ[R[M]] FractionRing R[Gp(M)]`, and proves the Hochster--Gilmer equivalence `IsIntegrallyClosed R[M] ↔ IsIntegrallyClosed R ∧ IsNormalAddMonoid M` in both additive and multiplicative forms.
2. **Module-finiteness of monoid algebra normalization**: proves that for any commutative ring `R` and finitely generated additive commutative monoid `M`, `R[M] →+* R[normalization M]` is module-finite, and hence over an integrally closed domain `R` and affine additive monoid `M`, `integralClosure R[M] (FractionRing R[M])` is a finitely generated `R[M]`-module.
3. **Separating witnesses**: verifies positive normality witnesses on `ℕ`, `ℤ`, `ℕ × ℕ`, and `Multiplicative ℕ`, negative normality witnesses on `whitneySubmonoid` and `cuspSubmonoid`, and active integrality and module-finiteness witnesses on `cuspSubmonoid`.

**Main declarations**

- `AddMonoidAlgebra.isLocalization_grothendieckAddGroup`, `AddMonoidAlgebra.fractionRingGrothendieckAlgEquiv`, `AddMonoidAlgebra.isIntegralClosure_normalization_fractionRing_grothendieck`, `AddMonoidAlgebra.isIntegralClosure_normalization_fractionRing`, `AddMonoidAlgebra.normalizationMonoidAlgebraEquivIntegralClosure`: localization structure of `R[Gp(M)]`, fraction-field equivalence, and realization of `integralClosure R[M] (Frac R[M])`.
- `AddMonoidAlgebra.isIntegrallyClosed_normalization`, `AddMonoidAlgebra.isIntegrallyClosed_iff`, `MonoidAlgebra.isIntegrallyClosed_iff`: the Hochster--Gilmer normality criterion.
- `AddMonoidAlgebra.finite_mapDomainRingHom_toNormalization`, `AddMonoidAlgebra.moduleFinite_integralClosure_fractionRing`: module-finiteness of monoid algebra normalization and of the integral closure of an affine monoid algebra.
- `one_neg_two_mem_nonnegHalfspace_fst`, `neg_one_two_notMem_nonnegHalfspace_fst`, `isIntegrallyClosed_addMonoidAlgebra_int_nat`, `isIntegrallyClosed_addMonoidAlgebra_int_int`, `AffineAddMonoid.not_isIntegrallyClosed_addMonoidAlgebra_int_whitneySubmonoid`, `AffineAddMonoid.not_isIntegrallyClosed_addMonoidAlgebra_int_cuspSubmonoid`, `AffineAddMonoid.isIntegralElem_single_cuspMissingGen`, `AffineAddMonoid.moduleFinite_integralClosure_cuspSubmonoid`: separating witnesses.

**Literature-linked results**

- *theorem, exact match* — Fraction-field identification via the Grothendieck group algebra and isomorphism R[M̄] ≃ integralClosure(R[M]). (2 declarations; Hochster 1972; Gilmer 1984)
- *theorem, exact match* — Hochster-Gilmer normality criterion characterizing integral closedness of R[M] via normality of R and M, plus identification of the integral closure with R[M̄]. (4 declarations; Hochster 1972; Gilmer 1984; Bruns & Gubeladze 2009)

**Sources**: [Gilmer 1984](https://openalex.org/W382720801), *Commutative Semigroup Rings*; [Bruns & Gubeladze 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Hochster 1972](https://doi.org/10.2307/1970791), *Rings of Invariants of Tori, Cohen-Macaulay Rings Generated by Monomials, and Polytopes*


### Normal and Seminormal Monoids, Asymptotic Saturation, and Permanence of Normality

`PaperLib.Algebra.AffineMonoid.Seminormal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AffineMonoid/Seminormal/Basic.lean) · 32 public theorems · 13 definitions · 689 lines

This module defines normal and seminormal commutative monoids, asymptotic saturation of submonoids, and seminormalization inside the Grothendieck group, establishes `MulEquiv`/`AddEquiv` and `Additive`/`Multiplicative` invariance, and proves intrinsic cancellative, submonoid, product, face, halfspace, and normalization permanence results for normal monoids.

**Main declarations**

- `IsNormalAddMonoid`, `IsNormalMonoid`, `isNormalMonoid_iff`, `isNormalMonoid_iff_powSaturated`: normal additive and multiplicative commutative monoids.
- `IsSeminormalAddMonoid`, `IsSeminormalMonoid`, `isSeminormalMonoid_iff`: seminormal additive and multiplicative commutative monoids.
- `Submonoid.asymptoticSaturation`, `AddSubmonoid.asymptoticSaturation`, `CommMonoid.seminormalization`, `AddCommMonoid.seminormalization`: asymptotic saturation and seminormalization inside the Grothendieck group.
- `MulEquiv.isNormalMonoid_iff`, `MulEquiv.isSeminormalMonoid_iff`, `isNormalAddMonoid_additive_iff`, `isNormalMonoid_multiplicative_iff`, `isSeminormalAddMonoid_additive_iff`, `isSeminormalMonoid_multiplicative_iff`: equivalence and additive/multiplicative transport of normality and seminormality.
- `isNormalMonoid_iff_of_isCancelMul`, `AddSubmonoid.isNormalAddMonoid_iff`, `CommGroup.isNormalMonoid`, `Nat.isNormalAddMonoid`, `Pi.isNormalMonoid`, `Prod.isNormalMonoid`, `Submonoid.MulSaturated.isNormalMonoid`, `AddMonoidHom.isNormalAddMonoid_nonnegSubmonoid`, `AddCommMonoid.isNormalAddMonoid_normalization`: intrinsic characterizations and permanence of normality.
- `AddSubmonoid.grothendieckAddGroupEquiv`, `AddSubmonoid.grothendieckAddGroupEquiv_mem_mrange_iff`, `Algebra.GrothendieckGroup.piEquiv`, `Algebra.GrothendieckGroup.piEquiv_mem_mrange_iff`, `Algebra.GrothendieckGroup.prodEquiv`, `Algebra.GrothendieckGroup.prodEquiv_mem_mrange_iff`, `AddSubgroup.closure_eq_top_of_mrange_grothendieckOf_le`: Grothendieck-group structure maps for submonoids, indexed products, and binary products.

**Literature-linked results**

- *theorem, exact match* — Normal and seminormal commutative monoid predicates, asymptotic saturation, and seminormalization inside the Grothendieck group. (6 declarations; Swan 1980; Bruns & Gubeladze 2009)
- *theorem, exact match* — Power-saturation characterization and permanence of normality under products, faces, halfspaces, and normalization. (6 declarations; Swan 1980; Bruns & Gubeladze 2009)

**Sources**: [Bruns & Gubeladze 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Gilmer 1984](https://openalex.org/W382720801), *Commutative Semigroup Rings*; [Swan 1980](https://doi.org/10.1016/0021-8693(80)90318-x), *On seminormality*


### Swan's Characterizations of Seminormality and Separating Witnesses

`PaperLib.Algebra.AffineMonoid.Seminormal.Characterization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AffineMonoid/Seminormal/Characterization.lean) · 33 public theorems · 1 definitions · 545 lines

This module establishes Swan's three-way `List.TFAE` characterization of seminormality (via `(2, 3)`-multiples, asymptotic saturation, and coprime multiples), idempotence of `asymptoticSaturation` and seminormality of `AddCommMonoid.seminormalization`, intrinsic cancellative characterizations and permanence of seminormality under products and faces, and the strict hierarchy `ℕ × ℕ`, the Whitney pinch-point monoid `AffineAddMonoid.whitneySubmonoid`, and the numerical cusp monoid `AffineAddMonoid.cuspSubmonoid` separating normal, seminormal, and general pointed affine monoids.

**Main declarations**

- `asymptotic_nsmul_mem_mrange_iff_coprime`, `two_three_nsmul_mem_mrange_iff_asymptotic`, `two_three_nsmul_mem_mrange_iff_coprime`, `isSeminormalAddMonoid_iff_asymptotic`, `isSeminormalAddMonoid_iff_seminormalization_eq_mrange`, `isSeminormalAddMonoid_iff_coprime`, `isSeminormalAddMonoid_tfae`: Swan's three-way characterization of seminormality.
- `IsNormalMonoid.isSeminormalMonoid`, `Submonoid.asymptoticSaturation_idem`, `AddCommMonoid.mrange_of_le_seminormalization`, `AddCommMonoid.seminormalization_le_normalization`, `AddSubmonoid.isSeminormalAddMonoid_iff`, `AddCommMonoid.isSeminormalAddMonoid_seminormalization`: closure properties and idempotence of asymptotic saturation and seminormalization.
- `isSeminormalMonoid_iff_of_isCancelMul`, `Pi.isSeminormalMonoid`, `Prod.isSeminormalMonoid`, `Submonoid.MulSaturated.isSeminormalMonoid`: intrinsic characterization and permanence of seminormality.
- `AffineAddMonoid.isNormalAddMonoid_nat_prod_nat`, `AffineAddMonoid.dim_nat_prod_nat`, `AffineAddMonoid.whitneySubmonoid`, `AffineAddMonoid.mem_whitneySubmonoid_iff`, `AffineAddMonoid.dim_whitneySubmonoid`, `AffineAddMonoid.isSeminormalAddMonoid_whitneySubmonoid`, `AffineAddMonoid.not_isNormalAddMonoid_whitneySubmonoid`, `AffineAddMonoid.not_isSeminormalAddMonoid_cuspSubmonoid`, `AffineAddMonoid.not_isNormalAddMonoid_cuspSubmonoid`: separating examples.

**Literature-linked results**

- *theorem, exact match* — Whitney-umbrella affine submonoid separating seminormal from normal affine monoids. (1 declaration; Swan 1980; Bruns & Gubeladze 2009)
- *theorem, exact match* — Swan's three-way TFAE characterization of seminormality ((2, 3)-multiples, asymptotic saturation, coprime multiples), idempotence of asymptotic saturation, and Whitney-umbrella separation. (6 declarations; Swan 1980; Bruns & Gubeladze 2009)

**Sources**: [Bruns & Gubeladze 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Gilmer 1984](https://openalex.org/W382720801), *Commutative Semigroup Rings*; [Swan 1980](https://doi.org/10.1016/0021-8693(80)90318-x), *On seminormality*


### Unit-Group Splitting of Affine Monoids and Normal Affine Monoids

`PaperLib.Algebra.AffineMonoid.Seminormal.UnitSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AffineMonoid/Seminormal/UnitSplitting.lean) · 19 public theorems · 4 definitions · 387 lines

This module develops finite generation and torsion-freeness of unit groups `AddUnits M` and `AddMonoid.unitAddSubmonoid M`, proves permanence of normality and unique division on `AddCommMonoid.ReducedAddMonoid M`, constructs a splitting homomorphism `AffineAddMonoid.reducedSection` and additive equivalences `AddUnits M × ReducedAddMonoid M ≃+ M` and `unitAddSubmonoid M × ReducedAddMonoid M ≃+ M` whenever `ReducedAddMonoid M` has unique division, characterizes pointed-affine unit splitting, and derives dimension additivity `dim M = dim (AddUnits M) + dim (ReducedAddMonoid M)` for normal affine monoids.

**Main declarations**

- `Units.instHasUniqueRoots`, `AddUnits.instHasUniqueDiv`, `Units.instMonoidFG`, `AddUnits.instAddMonoidFG`: unique division and finite generation of unit groups.
- `AddMonoid.addUnitsEquivUnitAddSubmonoid`: canonical equivalence between `AddUnits M` and `AddMonoid.unitAddSubmonoid M`, with inherited cancellativity, finite generation, and unique division.
- `AddCommMonoid.isNormalAddMonoid_reducedAddMonoid`, `AddCommMonoid.hasUniqueDiv_reducedAddMonoid_of_isNormalAddMonoid`: permanence of normality and torsion-freeness on `ReducedAddMonoid M`.
- `AffineAddMonoid.exists_reducedSection`, `AffineAddMonoid.reducedSection`, `AffineAddMonoid.unitProdReducedEquiv`, `AffineAddMonoid.unitSubmonoidProdReducedEquiv`: splitting section and product decomposition of affine monoids.
- `AffineAddMonoid.exists_pointed_affine_unit_splitting_iff`, `AffineAddMonoid.exists_pointed_affine_unitSubmonoid_splitting_iff`, `AffineAddMonoid.nonempty_addEquiv_addUnits_prod_reduced`, `AffineAddMonoid.dim_eq_dim_addUnits_add_dim_reduced`, `AffineAddMonoid.dim_eq_dim_unitAddSubmonoid_add_dim_reduced`: characterization of pointed-affine unit splitting and Grothendieck dimension additivity.

**Literature-linked results**

- *theorem, exact match* — Section and direct-product splitting equivalences decomposing an affine monoid into its unit group and reduced quotient. (4 declarations; Bruns & Gubeladze 2009)
- *theorem, exact match* — Normality and torsion-freeness of the reduced quotient, existence of the pointed affine splitting M ≃+ AddUnits M × ReducedAddMonoid M, and dimension additivity. (6 declarations; Bruns & Gubeladze 2009)

**Sources**: [Bruns & Gubeladze 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Rosales & García-Sánchez 1999](https://openalex.org/W651067426), *Finitely Generated Commutative Monoids*


