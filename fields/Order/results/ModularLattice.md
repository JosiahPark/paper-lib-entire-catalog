# Modular Lattice

Area `PaperLib.Order.ModularLattice` of DeepMind's PaperLib: 13 modules, 448 public theorems, 105 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BirkhoffKuroshOreSemimod/SemimodularGeometricLattice` | 41 | Semimodular Lattices, Jordan–Dedekind Chains, Geometric Lattices, and Kurosh–Ore Meet Theory |
| `ComplementedProjective/AffineHomotheties` | 8 | Affine Homotheties in Higher-Rank Projective Geometries |
| `ComplementedProjective/AffineSpace` | 45 | Affine Spaces, Dilatations, and Translations in Projective Geometries |
| `ComplementedProjective/AffineTranslations` | 16 | Existence and Commutativity of Affine Translations |
| `ComplementedProjective/ArguesianProjectiveGeometry` | 18 | Modular Valuations, Birkhoff–Frink Decomposition, and Arguesian Projective Lattices |
| `ComplementedProjective/ProjectiveCoordinatization` | 7 | Projective Coordinatization Over a Division Ring |
| `ComplementedProjective/TraceEndomorphism` | 32 | Trace-Preserving Endomorphisms and the Coordinate Division Ring |
| `ComplementedProjective/VeblenYoungCoordinatization` | 7 | Veblen–Young Coordinatization for Finite Modular Lattices |
| `DedekindJordanHolder/DedekindKuroshOre` | 46 | Dedekind's Forbidden-Sublattice Theorem, Arguesian Lattices, Zassenhaus--Schreier, |
| `DedekindKuroshOre/DiamondJordanHolder` | 43 | Modularity Closure, Interval Projectivity, Jordan–Hölder Covering Chains, |
| `LinearMorphism/Continuity` | 78 | Upper Continuity, Essentiality, Socle, Indecomposability, and Products |
| `LinearMorphism/Defs` | 73 | Linear Morphisms of Bounded Lattices |
| `LinearMorphism/Projection` | 34 | Modular Projections, Interval Extensions, and Splittings |

### Semimodular Lattices, Jordan–Dedekind Chains, Geometric Lattices, and Kurosh–Ore Meet Theory

`PaperLib.Order.ModularLattice.BirkhoffKuroshOreSemimod.SemimodularGeometricLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/ModularLattice/BirkhoffKuroshOreSemimod/SemimodularGeometricLattice.lean) · 41 public theorems · 8 definitions · 1,212 lines

This module develops the structural equivalences connecting upper-semimodular lattices, the Jordan–Dedekind chain condition, submodular order rank, finite geometric lattices via flat lattices of finite simple matroids, and the dual Kurosh–Ore theorem for irredundant meet-irreducible decompositions.

**Main definitions**

- `PaperLib.Order.ModularLattice.SatisfiesJordanDedekind`: the Jordan–Dedekind chain condition for partial orders (equal lengths of saturated covering chains sharing endpoints).
- `PaperLib.Order.ModularLattice.IsGeometricLattice`: universe-polymorphic characterization of finite geometric lattices as lattices order-isomorphic to the flat lattice `M.Flat` of a finite simple matroid `M`.
- `PaperLib.Order.ModularLattice.atomSpan`: the join of a set of atoms in a finite lattice with bottom.
- `PaperLib.Order.ModularLattice.atomMatroid`: the canonical simple matroid on the atoms of a finite upper-semimodular lattice with bottom.
- `PaperLib.Order.ModularLattice.geometricLatticeOrderIsoFlat`: the canonical order isomorphism `L ≃o (atomMatroid L).Flat` for a finite atomistic upper-semimodular bounded lattice `L`.
- `PaperLib.Order.ModularLattice.IsIrredundantInfIrredDecomp`: irredundant meet-irreducible decompositions in a meet-semilattice with top.

**Main results**

- `PaperLib.Order.ModularLattice.isUpperModularLattice_iff_isWeakUpperModularLattice`: Birkhoff's covering equivalence between upper semimodularity and weak upper semimodularity for finite-dimensional lattices.
- `PaperLib.Order.ModularLattice.covBy_iff_le_and_rank_eq_add_one_of_jordanDedekind`: covering characterization via unit rank jump under Jordan–Dedekind.
- `PaperLib.Order.ModularLattice.isUpperModularLattice_iff_jordanDedekind_and_rankSubmodular` and `PaperLib.Order.ModularLattice.upperSemimodular_jordanDedekind_rankSubmodular`: equivalence of upper semimodularity with Jordan–Dedekind plus submodular rank, packaged with Dedekind's modularity valuation criterion.
- `PaperLib.Order.ModularLattice.atomMatroid_simple`, `PaperLib.Order.ModularLattice.atomMatroid_closure_eq`, and `PaperLib.Order.ModularLattice.isGeometricLattice_iff_atomisticSemimodular`: the Birkhoff–Mac Lane cryptomorphism identifying finite geometric lattices with finite atomistic upper-semimodular bounded lattices.
- `PaperLib.Order.ModularLattice.exists_irredundantInfIrredDecomp`, `PaperLib.Order.ModularLattice.kuroshOre_meet_replacement`, `PaperLib.Order.ModularLattice.kuroshOre_meet_card_eq`, `PaperLib.Order.ModularLattice.kuroshOre_irredundant_meet_replacement`, `PaperLib.Order.ModularLattice.modularLattice_kuroshOre_irredundantMeetCard`, and `PaperLib.Order.ModularLattice.distribLattice_irredundantMeetDecomp_unique`: dual Kurosh–Ore replacement, equicardinality in modular lattices, and uniqueness in distributive lattices.

**Literature-linked results**

- *theorem, exact match* — Jordan–Dedekind chain condition, geometric lattices, atom-span closure, associated simple matroid and flat-lattice isomorphism, and irredundant meet-irreducible decompositions. (6 declarations; Birkhoff 1940; Stern 1999; Oxley 2011; Crapo & Rota 1970)
- *theorem, exact match* — Birkhoff's equivalence of upper semimodularity with the weak covering condition and with Jordan–Dedekind plus submodular rank on finite-dimensional lattices. (4 declarations; Birkhoff 1940; Dilworth 1944; Stern 1999; Grätzer 2011)
- *theorem, exact match* — Birkhoff's cryptomorphism identifying finite geometric (atomistic upper-semimodular) lattices with lattices of flats of finite simple matroids. (3 declarations; Birkhoff 1935; Crapo & Rota 1970; Oxley 2011; Stern 1999)
- *theorem, exact match* — Dual Kurosh–Ore replacement and equal-length theorem for irredundant meet-irreducible decompositions in modular lattices, and uniqueness in distributive lattices. (6 declarations; Ore 1936; Birkhoff 1940; Grätzer 2011; Stern 1999)

**Sources**: [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Stern 1999](https://doi.org/10.1017/cbo9780511665578), *Semimodular Lattices*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Crapo & Rota 1970](https://doi.org/10.1002/sapm1970492109), *On the Foundations of Combinatorial Theory II. Combinatorial Geometries*; [Dilworth 1944](https://doi.org/10.1215/s0012-7094-44-01150-6), *Dependence relations in a semi-modular lattice*; [Birkhoff 1935](https://doi.org/10.2307/1968656), *Combinatorial Relations in Projective Geometries*; [Ore 1936](https://doi.org/10.2307/1968442), *On the Foundation of Abstract Algebra. II*


### Affine Homotheties in Higher-Rank Projective Geometries

`PaperLib.Order.ModularLattice.ComplementedProjective.AffineHomotheties` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/ModularLattice/ComplementedProjective/AffineHomotheties.lean) · 8 public theorems · 6 definitions · 994 lines

This module proves the existence and uniqueness of affine homotheties (central dilatations fixing an origin `o`) in the synthetic affine space obtained by removing a hyperplane (coatom) `H` from a finite-dimensional irreducible projective geometry of rank greater than `3`.

**Main definitions**

- `PaperLib.Order.ProjectiveGeometry.homothetyOfPoints`: the unique affine dilatation fixing an origin `o` and sending a point `a ≠ o` to a collinear point `b ≠ o`.

**Main results**

- `PaperLib.Order.ProjectiveGeometry.homothety_apply_mem_line`: every dilatation fixing `o` maps every affine point `x` onto the projective line `G.line o x`.
- `PaperLib.Order.ProjectiveGeometry.exists_homothety_apply_eq`: existence of an affine homothety fixing `o` and sending `a` to `b` via a spatial pyramid argument in rank `> 3`.
- `PaperLib.Order.ProjectiveGeometry.existsUnique_homothety_apply_eq`: uniqueness and existence of such a homothety.
- `PaperLib.Order.ProjectiveGeometry.homothetyOfPoints_apply_origin`, `PaperLib.Order.ProjectiveGeometry.homothetyOfPoints_apply`, `PaperLib.Order.ProjectiveGeometry.eq_homothetyOfPoints`, `PaperLib.Order.ProjectiveGeometry.homothetyOfPoints_self`, and `PaperLib.Order.ProjectiveGeometry.homothetyOfPoints_inv`: equational API for `homothetyOfPoints`.

**Literature-linked results**

- *theorem, exact match* — Existence and uniqueness of an affine homothety with given center sending one point to a collinear point in rank > 3. (2 declarations; Artin 1957; Samuel 1988)

**Sources**: [Artin 1957](https://openalex.org/W3038974689), *Geometric Algebra*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Samuel 1988](https://doi.org/10.1007/978-1-4612-3896-6), *Projective Geometry*


### Affine Spaces, Dilatations, and Translations in Projective Geometries

`PaperLib.Order.ModularLattice.ComplementedProjective.AffineSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/ModularLattice/ComplementedProjective/AffineSpace.lean) · 45 public theorems · 7 definitions · 909 lines

This module develops the synthetic affine geometry obtained by removing a hyperplane (coatom) `H` from a finite-dimensional projective geometry `Order.ProjectiveGeometry P`, following Artin and Faure–Frölicher.

**Main definitions**

- `PaperLib.Order.ProjectiveGeometry.AffinePoint`: affine points `{p : P // p ∉ H}` outside a hyperplane `H`.
- `PaperLib.Order.ProjectiveGeometry.affineDir`: the unique direction point in `H` on the projective line through two distinct affine points.
- `PaperLib.Order.ProjectiveGeometry.AffineDilatation`: bijections of `AffinePoint G H` preserving all directions, equipped with `EquivLike` and `Group` instances.
- `PaperLib.Order.ProjectiveGeometry.AffineDilatation.IsTranslation`: affine dilatations that are either the identity or fixed-point-free.
- `PaperLib.Order.ProjectiveGeometry.translationSubgroup`: the subgroup of all translations of the affine space associated with a hyperplane in a finite-dimensional irreducible projective geometry of rank at least `3`.

**Main results**

- **Rank and incidence**: modularity rank additivity `rank_sup_add_rank_inf`, rank-one characterization `rank_eq_one_iff`, unique line intersection in a plane `exists_unique_inter_of_rank_two_le_rank_three`, existence of avoiding coatoms `exists_coatom_notMem`, hyperplane rank drop `rank_inf_coatom_add_one`, and existence of affine points outside proper subspaces `exists_notMem_coatom_and_notMem`.
- **Affine directions**: characterization `eq_affineDir_of_mem`, symmetry `affineDir_comm`, collinearity `collinear_iff_affineDir_eq`, and existence of affine points in any direction `exists_affinePoint_on_line_hyperplane`.
- **Dilatations and translations**: 2-point rigidity `AffineDilatation.eq_one_of_two_fixed` and `AffineDilatation.eq_of_eq_of_eq`, direction constancy `AffineDilatation.IsTranslation.dir_eq`, closure under composition `AffineDilatation.IsTranslation.mul`, 1-point rigidity `AffineDilatation.IsTranslation.eq_of_apply_eq`, and commutativity of non-parallel translations `AffineDilatation.IsTranslation.comm_of_dir_ne`.

**Literature-linked results**

- *theorem, exact match* — Affine points outside a hyperplane and direction-preserving affine dilatations. (2 declarations; Artin 1957; Samuel 1988)

**Sources**: [Artin 1957](https://openalex.org/W3038974689), *Geometric Algebra*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Samuel 1988](https://doi.org/10.1007/978-1-4612-3896-6), *Projective Geometry*


### Existence and Commutativity of Affine Translations

`PaperLib.Order.ModularLattice.ComplementedProjective.AffineTranslations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/ModularLattice/ComplementedProjective/AffineTranslations.lean) · 16 public theorems · 7 definitions · 1,119 lines

This module establishes the existence, uniqueness, direction theory, and commutativity of translations in the affine space obtained by removing a hyperplane (coatom) `H` from a finite-dimensional irreducible projective geometry `Order.ProjectiveGeometry P` of rank at least `4`, via the three-dimensional spatial prism argument (Artin; Faure–Frölicher).

**Main definitions**

- `PaperLib.Order.ProjectiveGeometry.translationOfPoints`: the unique translation mapping an affine point `a` to an affine point `b` in rank strictly greater than `3`.
- `PaperLib.Order.ProjectiveGeometry.translationDir`: the constant direction on `H` of a non-identity translation in rank strictly greater than `2`.

**Main results**

- **Existence and uniqueness**: `exists_translation_apply_eq`, `existsUnique_translation_apply_eq`, and the functional calculus of `translationOfPoints` (`translationOfPoints_isTranslation`, `translationOfPoints_apply`, `eq_translationOfPoints`, `translationOfPoints_self`, `translationOfPoints_inv`, `translationOfPoints_mul`).
- **Translation directions**: `translationDir_eq_affineDir`, `translationDir_mem_hyperplane`, `translation_apply_mem_line`, `translationDir_inv`, `exists_translation_with_dir`, and `translation_mem_line_of_apply_mem_line`.
- **Commutativity**: `translation_comm` and `translationSubgroup_comm`, proving that the translation group of any affine space of projective rank strictly greater than `3` is abelian.

**Literature-linked results**

- *theorem, exact match* — Sharp transitivity and commutativity of the affine translation group in projective rank > 3. (3 declarations; Artin 1957; Samuel 1988)

**Sources**: [Artin 1957](https://openalex.org/W3038974689), *Geometric Algebra*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Samuel 1988](https://doi.org/10.1007/978-1-4612-3896-6), *Projective Geometry*


### Modular Valuations, Birkhoff–Frink Decomposition, and Arguesian Projective Lattices

`PaperLib.Order.ModularLattice.ComplementedProjective.ArguesianProjectiveGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/ModularLattice/ComplementedProjective/ArguesianProjectiveGeometry.lean) · 18 public theorems · 7 definitions · 1,368 lines

Develops four pillars of modular lattice theory and synthetic projective geometry under standard Lean axioms:

1. **Metric modular valuations and finite-length modular rank** (`Order.GanterMeasureArguesian.modularLattice_rankSemimodular_valuation`): equivalence on finite-dimensional bounded lattices between modularity, bilateral semimodularity (`IsUpperModularLattice ∧ IsLowerModularLattice`), the Grassmann rank identity for `PaperLib.Order.rank`, and strict-monotone `PaperLib.Order.IsValuation` (inducing `PaperLib.Order.IsValuation.metricSpace`), together with the converse that any strictly monotone `ℕ`-valued modular valuation forces `FiniteDimensionalOrder` and `IsModularLattice`, and the exact characterization of `PaperLib.Order.rank` via `rk ⊥ = 0`, unit covering steps `a ⋖ b → rk b = rk a + 1`, and modularity.
2. **Birkhoff–Frink decomposition and irreducible rank dichotomy** (`Order.GanterMeasureArguesian.complementedModular_atomic_directProduct`): reusing `Order.ProjectiveGeometry`, `Order.ProjectiveGeometry.Subspace`, `ofLattice`, `subspaceOrderIso`, and `subspaceProdOrderIso` from `PaperLib.Order.Lattice.AtomisticModular`, every finite-length complemented modular lattice is both atomistic and coatomistic and decomposes as a finite direct product of simple, complemented, modular, atomistic, finite-dimensional irreducible projective subspace lattices, each either a 2-element Boolean factor of rank `1` or of rank `≥ 2` with at least three points on every nontrivial line, with rank additivity `PaperLib.Order.rank (⊤ : L) = ∑ c, PaperLib.Order.rank (⊤ : S_c)`.
3. **Jónsson's Arguesian identity and submodule lattices** (`Order.GanterMeasureArguesian.IsArguesianLattice`, `Order.GanterMeasureArguesian.desargues_collinear_of_isArguesianLattice`, `Order.GanterMeasureArguesian.submoduleLattice_isArguesian_desargues`): Arguesian lattices are modular, every distributive lattice is Arguesian, Arguesianity is invariant under order isomorphisms, central perspectivity implies axial collinearity, and every module lattice `Submodule R M` satisfies the Arguesian identity and projective Desargues collinearity.
4. **Non-Desarguesian Moulton rank-3 witness and positive sharpness witnesses**: lifts the projective completion of the Moulton affine plane to a simple, complemented, atomistic, rank-3 modular lattice `MoultonProjSubspace` violating `IsArguesianLattice`, contrasted with `Submodule ℚ (Fin 3 → ℚ)`, `Bool × Bool`, and the rank-2 simple non-distributive Arguesian lattice `ModularM (Fin 3)`.

**Public declarations** (extracted from source; the module docstring lists none)

`finiteDimensionalOrder_and_modular_of_natValuation`, `rankMetricSpace`, `eq_rank_and_isModularLattice_iff`, `modularLattice_rankSemimodular_valuation`, `irreducible_subspace_rank_dichotomy`, `three_le_natCard_atoms_of_irreducible_rank_ge_two`, `rank_pi_eq_sum`, `complementedModular_atomic_directProduct`, `IsArguesianLattice`, `isArguesianLattice_iff`, `isModularLattice_of_isArguesianLattice`, `isArguesianLattice_of_distribLattice`, `OrderIso.isArguesianLattice_iff`, `desargues_collinear_of_isArguesianLattice`, `submoduleLattice_isArguesian_desargues`, `MoultonProjPoint`, `moultonProjectiveGeometry`, `MoultonProjSubspace`, `moultonProjSubspace_nonArguesian_rank_three_witness`, `submodule_rat_fin_three_witness`, `bool_prod_bool_witness`, `exists_simple_nonDistrib_rankTwo_arguesian_witness`

**Literature-linked results**

- *theorem, exact match* — Characterization of finite-dimensional modular lattices via bilateral semimodularity, Grassmann rank identity, and strictly monotone valuations. (2 declarations; Birkhoff 1940; Glivenko 1936; Grätzer 2011)
- *theorem, exact match* — Birkhoff–Frink decomposition of finite-dimensional complemented modular lattices into direct products of irreducible projective subspace lattices. (2 declarations; Birkhoff 1935; Birkhoff & Frink 1948; Birkhoff 1940; Grätzer 2011)
- *theorem, exact match* — Jónsson's equational Arguesian identity expressing Desargues' theorem in lattice theory. (1 declaration; Jónsson 1954; Jónsson 1953; Grätzer 2011)
- *theorem, exact match* — Every Arguesian lattice is modular, every distributive or submodule lattice is Arguesian, and the Arguesian law implies Desargues' collinearity theorem. (4 declarations; Jónsson 1954; Jónsson 1959; Day & Pickering 1983; Grätzer 2011)
- *theorem, exact match* — The Moulton non-Desarguesian projective plane and its subspace lattice. (3 declarations; Moulton 1902)
- *theorem, exact match* — The subspace lattice of the Moulton plane is a rank-3 complemented modular lattice failing Jónsson's Arguesian identity. (1 declaration; Moulton 1902; Jónsson 1954)

**Sources**: [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Glivenko 1936](https://doi.org/10.2307/2371251), *Géométrie des systèmes de choses normées*; [Birkhoff 1935](https://doi.org/10.2307/1968656), *Combinatorial Relations in Projective Geometries*; [Birkhoff & Frink 1948](https://doi.org/10.1090/s0002-9947-1948-0027263-2), *Representations of lattices by sets*; [Jónsson 1954](https://doi.org/10.7146/math.scand.a-10416), *Modular lattices and Desargues' theorem*; [Jónsson 1953](https://doi.org/10.7146/math.scand.a-10377), *On the representation of lattices*; [Jónsson 1959](https://doi.org/10.1090/s0002-9947-1959-0108459-5), *Representation of Modular Lattices and Of Relation Algebras*; [Day & Pickering 1983](https://doi.org/10.1090/s0002-9947-1983-0701508-6), *The Coordinatization of Arguesian Lattices*; …


### Projective Coordinatization Over a Division Ring

`PaperLib.Order.ModularLattice.ComplementedProjective.ProjectiveCoordinatization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/ModularLattice/ComplementedProjective/ProjectiveCoordinatization.lean) · 7 public theorems · 3 definitions · 844 lines

This module completes the synthetic Veblen–Young coordinatization theorem for every finite-dimensional irreducible projective geometry `Order.ProjectiveGeometry P` of lattice rank strictly greater than `3`. Using the translation vector space `AffineTranslation hG hht hH` over the coordinate division ring `TraceEndomorphism hG hht hH` constructed in `TraceEndomorphism`, it assigns homogeneous coordinate lines in `TraceEndomorphism hG hht hH × AffineTranslation hG hht hH` to projective points, establishes an order isomorphism between the subspace lattice and the product submodule lattice, and identifies the latter with `Submodule D (Fin m → D)` for `m = Order.rank (⊤ : Order.ProjectiveGeometry.Subspace G) > 3`.

**Main definitions**

- `PaperLib.Order.ProjectiveGeometry.coordPointSubmodule`: the one-dimensional left submodule of `TraceEndomorphism hG hht hH × AffineTranslation hG hht hH` associated to a projective point.
- `PaperLib.Order.ProjectiveGeometry.subspaceOrderIsoSubmoduleProd`: the order isomorphism between the projective subspace lattice and the submodule lattice of `TraceEndomorphism hG hht hH × AffineTranslation hG hht hH`.

**Main results**

- **Point–atom bijection**: `coordPointSubmodule_isAtom`, `coordPointSubmodule_injective`, and `exists_coordPointSubmodule_eq_of_isAtom`.
- **Collinearity correspondence**: `mem_line_iff_coordPointSubmodule_le_sup`.
- **Veblen–Young coordinatization**: `veblenYoung_divisionRing_coordinatization`.

**Literature-linked results**

- *theorem, exact match* — Veblen–Young division-ring coordinatization theorem: Subspace G ≃o Submodule D (Fin m → D) for a division ring D and m = rank ⊤ > 3. (1 declaration; Artin 1957; Birkhoff 1940; Coxeter 1974; Samuel 1988)

**Sources**: [Artin 1957](https://openalex.org/W3038974689), *Geometric Algebra*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Coxeter 1974](https://doi.org/10.1007/978-1-4612-6385-2), *Projective Geometry*; [Samuel 1988](https://doi.org/10.1007/978-1-4612-3896-6), *Projective Geometry*


### Trace-Preserving Endomorphisms and the Coordinate Division Ring

`PaperLib.Order.ModularLattice.ComplementedProjective.TraceEndomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/ModularLattice/ComplementedProjective/TraceEndomorphism.lean) · 32 public theorems · 6 definitions · 720 lines

This module constructs the coordinate division ring `TraceEndomorphism hG hht hH` of a finite-dimensional irreducible projective geometry `Order.ProjectiveGeometry P` of lattice rank strictly greater than `3` as the ring of trace-preserving endomorphisms of the additive translation group `AffineTranslation hG hht hH` of an affine chart outside a hyperplane (coatom) `H`, and equips `AffineTranslation hG hht hH` with its canonical left vector space structure over this division ring, following Artin and Faure–Frölicher.

**Main definitions**

- `PaperLib.Order.ProjectiveGeometry.AffineTranslation`: the additive abelian group of translations of the affine chart outside a hyperplane `H`, with point-to-point vector map `AffineTranslation.vecOfPoints` and direction map `AffineTranslation.dir`.
- `PaperLib.Order.ProjectiveGeometry.TraceEndomorphism`: trace-preserving additive endomorphisms of `AffineTranslation hG hht hH`, equipped with `Ring`, `Nontrivial`, and `DivisionRing` instances and acting on `AffineTranslation hG hht hH` via a `Module` instance.
- `PaperLib.Order.ProjectiveGeometry.TraceEndomorphism.conjEnd`: the trace-preserving endomorphism induced by conjugation by an affine dilatation.

**Main results**

- **Conjugation**: `TraceEndomorphism.conjEnd_one`, `TraceEndomorphism.conjEnd_mul`, and `TraceEndomorphism.conjEnd_apply_origin`.
- **One-vector rigidity**: `TraceEndomorphism.eq_zero_of_apply_eq_zero` and `TraceEndomorphism.eq_of_apply_eq`.
- **Division ring and direction transitivity**: `TraceEndomorphism.exists_homothety_conjEnd_eq`, `TraceEndomorphism.instDivisionRing`, `TraceEndomorphism.exists_smul_eq_of_dir_eq`, and `TraceEndomorphism.finite_of_finite_point`.

**Literature-linked results**

- *theorem, exact match* — Additive affine translation group and its division ring of trace-preserving endomorphisms (Artin Ch. II, §5). (2 declarations; Artin 1957; Samuel 1988)

**Sources**: [Artin 1957](https://openalex.org/W3038974689), *Geometric Algebra*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Samuel 1988](https://doi.org/10.1007/978-1-4612-3896-6), *Projective Geometry*


### Veblen–Young Coordinatization for Finite Modular Lattices

`PaperLib.Order.ModularLattice.ComplementedProjective.VeblenYoungCoordinatization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/ModularLattice/ComplementedProjective/VeblenYoungCoordinatization.lean) · 7 public theorems · 1 definitions · 429 lines

Proves the finite Veblen–Young–Wedderburn coordinatization theorem for irreducible finite synthetic projective geometries of lattice rank strictly greater than `3`, derives its consequences for finite simple complemented modular lattices and the factorization of arbitrary finite complemented modular lattices into Boolean atoms and projective subspace factors (with every factor of rank `> 3` isomorphic to a finite vector-space submodule lattice), and proves base converse and sharpness theorems under standard Lean axioms.

**Main definitions**

- None (all results are stated directly on `Order.ProjectiveGeometry`, `Order.ProjectiveGeometry.Subspace`, and `Submodule`).

**Main results**

- `PaperLib.Order.ProjectiveGeometry.finite_height_gt_three_iso_submodule`
- `PaperLib.Order.IsSimpleLattice.finite_height_gt_three_iso_submodule`
- `PaperLib.Order.ComplementedModular.finite_directProduct_bool_submodule_ge_four`
- `PaperLib.Order.ProjectiveGeometry.submodule_isAtomistic`
- `PaperLib.Order.ProjectiveGeometry.submodule_irreducible_finite`
- `PaperLib.Order.ProjectiveGeometry.fin_four_bool_reducible_height_four`
- `PaperLib.Order.ProjectiveGeometry.moulton_rank_three_not_iso_submodule`

**Literature-linked results**

- *theorem, exact match* — Finite Veblen–Young–Wedderburn coordinatization theorem (Veblen–Young 1910 Vol. I combined with Wedderburn's 1905 finite division ring theorem): every irreducible finite projective geometry of lattice rank > 3 is coordinatized by a finite field F. (1 declaration; Birkhoff 1940; Wedderburn 1905; Coxeter 1974; Samuel 1988)
- *theorem, close match* — Corollaries classifying finite simple complemented modular lattices of rank > 3 and factoring arbitrary finite complemented modular lattices into Boolean atoms and projective subspace factors. (2 declarations; Birkhoff 1935; Birkhoff & Frink 1948; Birkhoff 1940; Wedderburn 1905)
- *theorem, exact match* — Rank-3 sharpness witness: the Moulton projective plane is not isomorphic to any vector-space submodule lattice. (1 declaration; Moulton 1902; Birkhoff 1940)
- *theorem, close match* — Converse atomisticity and irreducibility of finite vector-space submodule lattices, plus positive and reducibility sharpness witnesses. (3 declarations; Birkhoff 1940; Grätzer 2011)

**Sources**: [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Coxeter 1974](https://doi.org/10.1007/978-1-4612-6385-2), *Projective Geometry*; [Samuel 1988](https://doi.org/10.1007/978-1-4612-3896-6), *Projective Geometry*; [Wedderburn 1905](https://doi.org/10.1090/s0002-9947-1905-1500717-7), *A Theorem on Finite Algebras*; [Birkhoff 1935](https://doi.org/10.2307/1968656), *Combinatorial Relations in Projective Geometries*; [Birkhoff & Frink 1948](https://doi.org/10.1090/s0002-9947-1948-0027263-2), *Representations of lattices by sets*; [Moulton 1902](https://doi.org/10.1090/s0002-9947-1902-1500595-3), *A Simple Non-Desarguesian Plane Geometry*


### Dedekind's Forbidden-Sublattice Theorem, Arguesian Lattices, Zassenhaus--Schreier,

`PaperLib.Order.ModularLattice.DedekindJordanHolder.DedekindKuroshOre` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/ModularLattice/DedekindJordanHolder/DedekindKuroshOre.lean) · 46 public theorems · 6 definitions · 1,265 lines

**Public declarations** (extracted from source; the module docstring lists none)

`IsPentagonTuple`, `isPentagonTuple_def`, `isPentagonTuple_iff`, `IsPentagonTuple.sup_eq`, `IsPentagonTuple.inf_eq`, `IsPentagonTuple.not_modular`, `isModularLattice_iff_not_exists_pentagonTuple`, `dedekind_modular_iff_noPentagonN5`, `dedekind_modular_tfae`, `dedekind_modular_four_way_iff`, `IsArguesianLattice`, `isArguesianLattice_def`, `isArguesianLattice_iff`, `isModularLattice_of_isArguesianLattice`, `isArguesianLattice_of_distribLattice`, `isArguesianLattice_submodule`, `diamondIsoIntervals`, `diamondIsoIntervals_def`, `diamondIsoIntervals_apply`, `diamondIsoIntervals_symm_apply`, `diamondIsoIntervals_bot`, `diamondIsoIntervals_top`, `diamond_isomorphism_intervals`, `isModularLattice_of_diamond_inverse`, `isModularLattice_iff_diamond_inverse`, `zassenhausButterflyIntervals`, `zassenhausButterflyIntervals_apply`, `zassenhausButterflyIntervals_symm_apply`, `zassenhausButterflyIntervals_bot`, `zassenhausButterflyIntervals_top`, `schreier_refinement_modularLattice`, `rank_sup_add_rank_inf`, `covBy_series_length_add_rank`, `covBy_series_length_eq`, `covBy_series_factor_iso`, `jordanHolder_rankFunction_modular`, `isModularLattice_of_rank_valuation`, `isModularLattice_iff_rank_valuation`, `IsIrredundantSupIrredDecomp`, `isIrredundantSupIrredDecomp_def` …

**Literature-linked results**

- *theorem, exact match* — Pentagon N₅ tuple predicate, Jónsson's Arguesian identity, diamond interval isomorphism, Zassenhaus butterfly interval isomorphism, and irredundant join-irreducible decompositions. (5 declarations; Dedekind 1900; Jónsson 1954; Birkhoff 1940; Grätzer 2011)
- *theorem, exact match* — Dedekind's forbidden-sublattice theorem: a lattice is modular iff it contains no sublattice isomorphic to the pentagon N₅. (4 declarations; Dedekind 1900; Birkhoff 1940; Grätzer 2011; Davey & Priestley 2002)
- *theorem, exact match* — Arguesian lattices are modular, and distributive and submodule lattices satisfy Jónsson's Arguesian identity. (3 declarations; Jónsson 1953; Jónsson 1954; Grätzer 2011)
- *theorem, exact match* — Modular diamond isomorphism theorem, Schreier refinement via Zassenhaus's butterfly lemma, Jordan–Hölder theorem for modular lattices, and Grassmann rank-valuation characterization. (8 declarations; Dedekind 1900; Zassenhaus 1934; Ore 1935; Birkhoff 1940)
- *theorem, exact match* — Kurosh–Ore replacement theorem for minimal/irredundant join-irreducible decompositions in modular lattices. (4 declarations; Ore 1936; Birkhoff 1940; Grätzer 2011)

**Sources**: [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Dedekind 1900](https://doi.org/10.1007/bf01448979), *Ueber die von drei Moduln erzeugte Dualgruppe*; [Jónsson 1954](https://doi.org/10.7146/math.scand.a-10416), *Modular lattices and Desargues' theorem*; [Jónsson 1953](https://doi.org/10.7146/math.scand.a-10377), *On the representation of lattices*; [Zassenhaus 1934](https://doi.org/10.1007/bf02940667), *Zum Satz von Jordan-Hölder-Schreier*; [Ore 1935](https://doi.org/10.2307/1968580), *On the Foundation of Abstract Algebra. I*; [Ore 1936](https://doi.org/10.2307/1968442), *On the Foundation of Abstract Algebra. II*


### Modularity Closure, Interval Projectivity, Jordan–Hölder Covering Chains,

`PaperLib.Order.ModularLattice.DedekindKuroshOre.DiamondJordanHolder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/ModularLattice/DedekindKuroshOre/DiamondJordanHolder.lean) · 43 public theorems · 5 definitions · 605 lines

**Public declarations** (extracted from source; the module docstring lists none)

`modularLattice_iff_noPentagonN5`, `modularLattice_iff_no_injective_latticeHom_pentagonN5`, `modularLattice_iff_no_modularFailureWitness`, `isModularLattice_iff_dual`, `isModularLattice_prod`, `isModularLattice_prod_iff`, `isModularLattice_pi`, `isModularLattice_pi_iff`, `isModularLattice_sublattice`, `isModularLattice_icc`, `IsModularLattice.of_surjective_latticeHom`, `diamondIsoIntervals_covBy_iff`, `diamondIsoIntervals_symm_covBy_iff`, `IsUpPerspective`, `isUpPerspective_iff`, `IsDownPerspective`, `isDownPerspective_iff`, `IsPerspective`, `isPerspective_iff`, `IsPerspective.symm`, `isUpPerspective_diamond`, `isPerspective_diamond`, `IsProjective`, `isProjective_iff`, `IsProjective.refl`, `IsProjective.symm`, `IsProjective.trans`, `IsProjective.equivalence`, `IsPerspective.isProjective`, `IsUpPerspective.nonempty_orderIso`, `IsProjective.nonempty_orderIso`, `IsProjective.intervalLength_eq`, `zassenhaus_butterfly_isProjective`, `covBy_sup_of_inf_covBy`, `inf_covBy_of_covBy_sup`, `covBy_sup_iff_inf_covBy`, `modularJordanHolderLattice`, `modularJordanHolderLattice_isMaximal`, `modularJordanHolderLattice_iso_imp_isProjective`, `modularJordanHolderLattice_iso_imp_nonempty_orderIso` …

**Literature-linked results**

- *theorem, exact match* — Up/down perspectivity and projectivity of intervals in a lattice, and the JordanHolderLattice instance on modular lattices. (5 declarations; Birkhoff 1940; Grätzer 2011)
- *theorem, exact match* — Dedekind's forbidden-pentagon characterization and closure of the variety of modular lattices under duality, products, sublattices, intervals, and homomorphic images. (8 declarations; Dedekind 1900; Birkhoff 1940; Grätzer 2011; Davey & Priestley 2002)
- *theorem, exact match* — Order-isomorphism of projective intervals, two-step projectivity of Zassenhaus butterfly intervals, covering preservation, and Jordan–Hölder theorem for maximal covering chains. (7 declarations; Zassenhaus 1934; Ore 1935; Birkhoff 1940; Grätzer 2011)
- *theorem, exact match* — Kurosh–Ore cardinality bound and Birkhoff's uniqueness theorem for irredundant join-irreducible decompositions in distributive lattices. (2 declarations; Birkhoff 1940; Ore 1936; Grätzer 2011; Davey & Priestley 2002)

**Sources**: [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Dedekind 1900](https://doi.org/10.1007/bf01448979), *Ueber die von drei Moduln erzeugte Dualgruppe*; [Zassenhaus 1934](https://doi.org/10.1007/bf02940667), *Zum Satz von Jordan-Hölder-Schreier*; [Ore 1935](https://doi.org/10.2307/1968580), *On the Foundation of Abstract Algebra. I*; [Ore 1936](https://doi.org/10.2307/1968442), *On the Foundation of Abstract Algebra. II*


### Upper Continuity, Essentiality, Socle, Indecomposability, and Products

`PaperLib.Order.ModularLattice.LinearMorphism.Continuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/ModularLattice/LinearMorphism/Continuity.lean) · 78 public theorems · 29 definitions · 1,013 lines

Upper continuity, essential and superfluous elements, socle and radical APIs, full invariance, complement-indecomposability, independent and Artinian/Noetherian modular decompositions, Cartesian product projections and inclusions, and concrete sharpness witnesses.

**Main declarations**

- `PaperLib.Order.IsUpperContinuous`, `PaperLib.Order.isUpperContinuous_iff`, `PaperLib.Order.IsUpperContinuous.inf_sSup_eq`, `PaperLib.Order.IsUpperContinuous.inf_iSup_eq`, `PaperLib.Order.IsUpperContinuous.of_isCompactlyGenerated`, `PaperLib.Order.IsEssential`, `PaperLib.Order.isEssential_iff`, `PaperLib.Order.isEssential_top`, `PaperLib.Order.IsEssential.inf`, `PaperLib.Order.isEssential_inf_iff`, `PaperLib.Order.isEssential_bot_iff`, `PaperLib.Order.IsEssentialIn`, `PaperLib.Order.isEssentialIn_iff_isEssential_Iic`, `PaperLib.Order.IsEssentialIn.mono`, `PaperLib.Order.IsSuperfluous`, `PaperLib.Order.isSuperfluous_bot`, `PaperLib.Order.IsSuperfluous.sup`, `PaperLib.Order.isSuperfluous_sup_iff`, `PaperLib.Order.isSuperfluous_top_iff`, `PaperLib.Order.socle`, `PaperLib.Order.socle_def`, `PaperLib.Order.socle_ne_bot_iff_exists_isAtom`, `PaperLib.Order.OrderIso.map_socle`, `PaperLib.Order.isEssential_socle`, `PaperLib.Order.radical_def`, `PaperLib.Order.le_radical_iff`, `PaperLib.Order.radical_ne_top_iff_exists_isCoatom`, `PaperLib.Order.isSuperfluous_radical`, `PaperLib.Order.IsFullyInvariant`, `PaperLib.Order.IsFullyInvariant.inf`, `PaperLib.Order.isFullyInvariant_iSup`, `PaperLib.Order.isFullyInvariant_sSup`, `PaperLib.Order.isFullyInvariant_socle`, `PaperLib.Order.IsComplementIndecomposable`, `PaperLib.Order.isSimpleOrder_iff_orderIso_bool`, `PaperLib.Order.OrderIso.isComplementIndecomposable_iff`.
- `PaperLib.Order.iSupIndep.le_iSup_proj_finite`, `PaperLib.Order.iSupIndep.le_iSup_proj`, `PaperLib.Order.IsFullyInvariant.proj_eq_inf`, `PaperLib.Order.IsFullyInvariant.eq_iSup_inf_finite`, `PaperLib.Order.IsFullyInvariant.eq_iSup_inf`, `PaperLib.Order.IsModularLattice.exists_finset_iSupIndep_indecomposable_of_wellFoundedLT`, `PaperLib.Order.IsModularLattice.exists_finset_iSupIndep_indecomposable_of_wellFoundedGT`, `PaperLib.Order.LinearMorphism.instIsModularLatticePi`, `PaperLib.Order.LinearMorphism.piProj`, `PaperLib.Order.LinearMorphism.ker_piProj`, `PaperLib.Order.LinearMorphism.piIncl`, `PaperLib.Order.LinearMorphism.ker_piIncl`, `PaperLib.Order.LinearMorphism.piProj_comp_piIncl_self`, `PaperLib.Order.LinearMorphism.piProj_eq_proj`, `PaperLib.Order.LinearMorphism.iSupIndep_piIncl_top`, `PaperLib.Order.LinearMorphism.iSup_piIncl_top_eq_top`, `PaperLib.Order.LinearMorphism.eq_iSup_piIncl`, `PaperLib.Order.LinearMorphism.eq_iSup_inf_piIncl_top`.
- `PaperLib.Order.Pentagon`, `PaperLib.Order.exists_not_isLinearMorphism_comp_pentagon`, `PaperLib.Order.Diamond`, `PaperLib.Order.exists_not_indecomposable_decomp_of_nonmodular`, `PaperLib.Order.isBooleanLattice_fin_two_bool`.

**Literature-linked results**

- *theorem, exact match* — Compactly generated lattices are upper continuous; essentiality/superfluousness stability; full invariance of socle and decomposition across independent joins; finite indecomposable decompositions under DCC/ACC; pentagon witness that linear-morphism composition needs modularity. (10 declarations; Călugăreanu 2000; Crawley & Dilworth 1973; Maeda & Maeda 1970)

**Sources**: [Călugăreanu 2000](https://doi.org/10.1007/978-94-015-9588-9), *Lattice Concepts of Module Theory*; [Crawley & Dilworth 1973](https://openalex.org/W1509335165), *Algebraic theory of lattices*; [Maeda & Maeda 1970](https://doi.org/10.1007/978-3-642-46248-1), *Theory of Symmetric Lattices*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*


### Linear Morphisms of Bounded Lattices

`PaperLib.Order.ModularLattice.LinearMorphism.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/ModularLattice/LinearMorphism/Defs.lean) · 73 public theorems · 14 definitions · 870 lines

This file defines linear morphisms between bounded lattices, constructs their canonical kernels and interval order isomorphisms, proves unconditional join preservation, establishes composition and the `MonoidWithZero` structure over modular targets, analyzes idempotent endomorphisms, and characterizes Boolean lattices among bounded modular lattices via `IsLinearMorphism`.

**Main declarations**

- `PaperLib.Order.IsLinearMorphism`, `PaperLib.Order.isLinearMorphism_def`, `PaperLib.Order.isLinearMorphism_iff`: predicate characterizing functions `f : L → L'` admitting a kernel `k : L` and an order isomorphism `Set.Ici k ≃o Set.Iic a'` such that `f (x ⊔ k) = f x` and `e x = f x` on `Set.Ici k`.
- `PaperLib.Order.LinearMorphism`, `PaperLib.Order.LinearMorphism.mk'`, `PaperLib.Order.LinearMorphism.ofOrderIso`, `PaperLib.Order.LinearMorphism.ofOrderIsoTop`: bundled linear morphisms with `FunLike`, `@[ext]`, and canonical constructors.
- `PaperLib.Order.LinearMorphism.ker`, `PaperLib.Order.LinearMorphism.ker_spec`, `PaperLib.Order.LinearMorphism.apply_eq_bot_iff`, `PaperLib.Order.LinearMorphism.map_sup_ker`, `PaperLib.Order.LinearMorphism.eq_ker_of_iff`, `PaperLib.Order.LinearMorphism.ker_mk'`, `PaperLib.Order.LinearMorphism.map_bot`, `PaperLib.Order.LinearMorphism.monotone`, `PaperLib.Order.LinearMorphism.map_le_apply_top`, `PaperLib.Order.LinearMorphism.eq_zero_iff_ker_eq_top`, `PaperLib.Order.LinearMorphism.apply_top_eq_bot_iff_ker_eq_top`: canonical kernel API.
- `PaperLib.Order.LinearMorphism.overline`, `PaperLib.Order.LinearMorphism.coe_overline_apply`, `PaperLib.Order.LinearMorphism.apply_overline_symm`, `PaperLib.Order.LinearMorphism.overline_symm_mem`, `PaperLib.Order.LinearMorphism.overline_symm_bot`, `PaperLib.Order.LinearMorphism.overline_symm_top`: canonical interval order isomorphism `Set.Ici φ.ker ≃o Set.Iic (φ ⊤)`.
- `PaperLib.Order.LinearMorphism.map_sup`, `PaperLib.Order.LinearMorphism.map_sSup`, `PaperLib.Order.LinearMorphism.map_iSup`: unconditional binary and arbitrary join preservation.
- `PaperLib.Order.LinearMorphism.id`, `PaperLib.Order.LinearMorphism.comp`, `PaperLib.Order.LinearMorphism.ker_comp`, `PaperLib.Order.LinearMorphism.instZero`, `PaperLib.Order.LinearMorphism.instOne`, `PaperLib.Order.LinearMorphism.instMul`, `PaperLib.Order.LinearMorphism.instMonoidWithZero`: identity, zero, modular composition, and `MonoidWithZero` structure on endomorphisms.
- `PaperLib.Order.IsIdempotentElem.isCompl_ker_apply_top`: kernel-range splitting for idempotent endomorphisms on bounded modular lattices.
- `PaperLib.Order.LinearMorphism.inclusion`, `PaperLib.Order.LinearMorphism.joinProj`, `PaperLib.Order.LinearMorphism.ofIntervalIso`: canonical inclusion, join projection, and interval-iso linear morphisms.
- `PaperLib.Order.IsBooleanLattice`, `PaperLib.Order.isBooleanLattice_def`, `PaperLib.Order.isBooleanLattice_iff`, `PaperLib.Order.IsBooleanLattice.booleanAlgebra`, `PaperLib.Order.BooleanAlgebra.isBooleanLattice`, `PaperLib.Order.IsModularLattice.isBooleanLattice_iff_unique_isCompl`, `PaperLib.Order.IsModularLattice.isBooleanLattice_iff_forall_isLinearMorphism_inf`: Boolean lattice predicate and characterizations in bounded modular lattices.

**Literature-linked results**

- *theorem, exact match* — Arbitrary join preservation, closure under composition over modular targets, complementary decomposition (ker φ, φ(⊤)) for idempotents, and unique-complement/linear-meet characterizations of Boolean lattices. (6 declarations; Călugăreanu 2000; Crawley & Dilworth 1973; Grätzer 2011)

**Sources**: [Călugăreanu 2000](https://doi.org/10.1007/978-94-015-9588-9), *Lattice Concepts of Module Theory*; [Crawley & Dilworth 1973](https://openalex.org/W1509335165), *Algebraic theory of lattices*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Modular Projections, Interval Extensions, and Splittings

`PaperLib.Order.ModularLattice.LinearMorphism.Projection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/ModularLattice/LinearMorphism/Projection.lean) · 34 public theorems · 6 definitions · 587 lines

This module develops modular projections onto complemented elements of bounded modular lattices, interval restriction and corestriction constructors for `PaperLib.Order.LinearMorphism`, interval extensions of linear morphisms along complements, splitting characterizations of complemented elements via inclusions and join projections, and complement transitivity and stability lemmas.

**Main declarations**

- `PaperLib.Order.LinearMorphism.projOrderIso`, `PaperLib.Order.LinearMorphism.proj`, `PaperLib.Order.LinearMorphism.proj_apply`, `PaperLib.Order.LinearMorphism.ker_proj`, `PaperLib.Order.LinearMorphism.proj_apply_top`, `PaperLib.Order.LinearMorphism.proj_apply_of_le`, `PaperLib.Order.LinearMorphism.proj_le_iff`, `PaperLib.Order.LinearMorphism.proj_eq_ofIntervalIso`, `PaperLib.Order.LinearMorphism.proj_eq_comp`, `PaperLib.Order.LinearMorphism.isIdempotentElem_proj`, `PaperLib.Order.LinearMorphism.eq_proj_of_isIdempotentElem`, `PaperLib.Order.LinearMorphism.ker_proj_comp_proj`, `PaperLib.Order.LinearMorphism.ker_proj_mul_proj`: modular projection onto `x` along a complement `x'`, idempotent characterization, and composition kernel formula.
- `PaperLib.Order.LinearMorphism.corestrictIic`, `PaperLib.Order.LinearMorphism.restrictIci`, `PaperLib.Order.LinearMorphism.restrictIic`: interval corestriction and restriction constructors with kernel and evaluation APIs.
- `PaperLib.Order.LinearMorphism.extend`, `PaperLib.Order.LinearMorphism.extend_apply`, `PaperLib.Order.LinearMorphism.extend_apply_of_le`, `PaperLib.Order.LinearMorphism.ker_extend`, `PaperLib.Order.LinearMorphism.extend_apply_top`: extension of `Set.Iic x → Set.Iic y` linear morphisms to `L → L` along a complementary pair `(x, x')`.
- `PaperLib.Order.LinearMorphism.isCompl_iff_exists_splitting_inclusion`, `PaperLib.Order.LinearMorphism.isCompl_iff_exists_splitting_joinProj`: splitting characterizations of `IsComplemented a` via `PaperLib.Order.LinearMorphism.inclusion` and `PaperLib.Order.LinearMorphism.joinProj`.
- `PaperLib.Order.IsCompl.isCompl_of_Iic`, `PaperLib.Order.IsCompl.isCompl_inf_sup_compl`, `PaperLib.Order.IsCompl.isCompl_sup_inf_compl`, `PaperLib.Order.IsCompl.sup_compl_of_Iic`, `PaperLib.Order.IsCompl.proj_of_sup_compl`, `PaperLib.Order.IsCompl.isComplemented_Iic_iff_isComplemented_sup_compl`: complement transitivity from initial intervals and modular complement join/meet stability.

**Literature-linked results**

- *theorem, exact match* — Bijection between idempotent linear endomorphisms and complementary pairs, splitting criteria for inclusions and join projections, and interval complementation transport. (5 declarations; Călugăreanu 2000; Crawley & Dilworth 1973)

**Sources**: [Călugăreanu 2000](https://doi.org/10.1007/978-94-015-9588-9), *Lattice Concepts of Module Theory*; [Crawley & Dilworth 1973](https://openalex.org/W1509335165), *Algebraic theory of lattices*; [Maeda & Maeda 1970](https://doi.org/10.1007/978-3-642-46248-1), *Theory of Symmetric Lattices*


