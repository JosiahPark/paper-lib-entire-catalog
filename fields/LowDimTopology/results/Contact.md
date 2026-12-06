# Contact

Area `PaperLib.LowDimTopology.Contact` of DeepMind's PaperLib: 8 modules, 305 public theorems, 139 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BennequinGirouxOpenBook/ChekanovAlgebra` | 46 | Combinatorial Chekanov–Eliashberg DGA, Augmentations, and Tame-Isomorphism Invariance |
| `BennequinGirouxOpenBook/ChekanovSeparation` | 6 | Stable Tame Equivalence and Chekanov's `m(5_2)` Legendrian Separation |
| `BennequinGirouxOpenBook/MurasugiSum` | 30 | Murasugi–Hopf Plumbing Matrices and Free-Group Dehn Twist Shears |
| `BennequinGirouxOpenBook/OpenBookStabilization` | 43 | Abstract Open Books and Positive/Negative Hopf-Band Stabilization |
| `BennequinGirouxOpenBook/SymplecticRadicalForm` | 23 | Symplectic-Radical Intersection Forms and Free-Group Abelianization |
| `CharacteristicFoliationLutz/LutzConvexDividing` | 51 | Vertically Invariant Contact Forms, Lutz Twists, Overtwisted Disks, and Homotopy Shifts |
| `ReebGrayMoser/ContactReebGray` | 47 | Contact `1`-Forms, Reeb Dynamics, Contact Fields, Legendrians, and Gray Stability |
| `RobbinSalamonCircleReeb/RobbinSalamonIndex` | 59 | Robbin–Salamon Index Calculus and Circle-Bundle Reeb Iterate Indices |

### Combinatorial Chekanov–Eliashberg DGA, Augmentations, and Tame-Isomorphism Invariance

`PaperLib.LowDimTopology.Contact.BennequinGirouxOpenBook.ChekanovAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Contact/BennequinGirouxOpenBook/ChekanovAlgebra.lean) · 46 public theorems · 30 definitions · 1,342 lines

This module constructs the combinatorial Chekanov–Eliashberg differential graded algebra over `ZMod 2` under standard Lean axioms, proves `∂² = 0` and degree `-1`, constructs tame isomorphisms, graded augmentations, and linearized homology, and establishes tame-isomorphism invariance of the linearized Poincaré polynomial set.

**Main definitions**

- `PaperLib.LowDimTopology.Contact.freeAlgebraDeriv`: universal `ZMod 2`-linear derivation on `FreeAlgebra (ZMod 2) ι`.
- `PaperLib.LowDimTopology.Contact.LegendrianDiskComplex`, `PaperLib.LowDimTopology.Contact.chekanovDiff`, `PaperLib.LowDimTopology.Contact.chekanovGradedPiece`: combinatorial Legendrian disk complex, Chekanov–Eliashberg differential, and Maslov-graded homogeneous pieces.
- `PaperLib.LowDimTopology.Contact.ElementaryTameAut`, `PaperLib.LowDimTopology.Contact.ChekanovIsTameAlgEquiv`, `PaperLib.LowDimTopology.Contact.TameIso`: elementary tame automorphisms and graded tame isomorphisms of semi-free differential graded algebras.
- `PaperLib.LowDimTopology.Contact.Augmentation`, `PaperLib.LowDimTopology.Contact.chekanovLinearizedDiff`, `PaperLib.LowDimTopology.Contact.chekanovLinearizedPoincare`, `PaperLib.LowDimTopology.Contact.chekanovPoincareSet`: graded augmentations, linearized differential `∂_ε`, linearized Betti dimensions, and the Chekanov invariant `I(A, ∂)`.

**Main results**

- `PaperLib.LowDimTopology.Contact.chekanovEliashbergDGA_dSquared_zero`: the Chekanov–Eliashberg differential satisfies `∂² = 0` and lowers Maslov degree by `1`.
- `PaperLib.LowDimTopology.Contact.chekanovLinearizedDiff_sq_zero`, `PaperLib.LowDimTopology.Contact.chekanovLinearizedPoincare_eq_sub`: the linearized differential squares to zero, lowers degree by `1`, and has Betti numbers `dim Z_k - dim B_k`.
- `PaperLib.LowDimTopology.Contact.chekanovPoincareSet_of_tameIso`: invariance of `PaperLib.LowDimTopology.Contact.chekanovPoincareSet` under graded tame isomorphisms.

**Literature-linked results**

- *theorem, close match* — The Chekanov–Eliashberg differential lowers degree by one and squares to zero; in Lean the gluing/compactness input is the hypothesis that one-dimensional moduli spaces have an even number of two-story broken-disk ends. (1 declaration; Chekanov 2002)
- *theorem, close match* — The set of linearized Poincaré polynomials is preserved by tame isomorphisms of the differential algebra (the stabilization step is treated in the companion module). (2 declarations; Chekanov 2002)

**Sources**: [Etnyre 2005](https://doi.org/10.1016/b978-044451452-3/50004-6), *Legendrian and Transversal Knots*; [Geiges 2008](https://doi.org/10.1017/cbo9780511611438), *An Introduction to Contact Topology*; [Chekanov 2002](https://doi.org/10.1007/s002220200212), *Differential algebra of Legendrian links*


### Stable Tame Equivalence and Chekanov's `m(5_2)` Legendrian Separation

`PaperLib.LowDimTopology.Contact.BennequinGirouxOpenBook.ChekanovSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Contact/BennequinGirouxOpenBook/ChekanovSeparation.lean) · 6 public theorems · 12 definitions · 1,385 lines

This module establishes stabilization and stable-tame-equivalence invariance of the Chekanov linearized Poincaré set and proves Chekanov's separation of the two 9-crossing Legendrian representatives of `m(5_2)` with identical classical invariants (`tb = 1`, `rot = 0`) under standard Lean axioms.

**Main definitions**

- `PaperLib.LowDimTopology.Contact.chekanovStabilizeComplex`, `PaperLib.LowDimTopology.Contact.chekanovStabilizeMany`: elementary and iterated algebraic stabilizations of a `PaperLib.LowDimTopology.Contact.LegendrianDiskComplex`.
- `PaperLib.LowDimTopology.Contact.ChekanovStableTameEquiv`: stable tame equivalence of Legendrian disk complexes.
- `PaperLib.LowDimTopology.Contact.chekanovThurstonBennequin`: combinatorial Thurston–Bennequin invariant of a Legendrian disk complex.
- `PaperLib.LowDimTopology.Contact.chekanovM52A`, `PaperLib.LowDimTopology.Contact.chekanovM52B`: Chekanov's two 9-crossing Legendrian representatives of the mirror `5_2` knot.

**Main results**

- `PaperLib.LowDimTopology.Contact.chekanovPoincareSet_stabilizeMany`, `PaperLib.LowDimTopology.Contact.chekanovPoincareSet_stabilize`, `PaperLib.LowDimTopology.Contact.chekanovPoincareSet_of_stableTameEquiv`: invariance of `PaperLib.LowDimTopology.Contact.chekanovPoincareSet` under stabilization and stable tame equivalence.
- `PaperLib.LowDimTopology.Contact.rulingAugmentation_chekanov_m52_sep`: `chekanovM52A` and `chekanovM52B` share `tb = 1` and `rot = 0` yet have distinct linearized Poincaré sets (`t + 2` vs. `t⁻² + t + t²`), proving they are not stably tame equivalent.

**Literature-linked results**

- *theorem, close match* — The set I(A, ∂) of linearized Poincaré polynomials is invariant under stabilization and hence under stable tame isomorphism, so it is an invariant of Legendrian isotopy. (3 declarations; Chekanov 2002)
- *theorem, close match* — Two Legendrian realizations of the knot 5_2 (mirror) with tb = 1 and rot = 0 have linearized Poincaré polynomials t + 2 and t^{-2} + t + t^2 respectively, so they are not Legendrian isotopic although their classical invariants coincide; Lean encodes both nine-crossing diagrams as explicit disk complexes and proves they are not stably tame equivalent. (3 declarations; Chekanov 2002)

**Sources**: [Etnyre 2005](https://doi.org/10.1016/b978-044451452-3/50004-6), *Legendrian and Transversal Knots*; [Chekanov 2002](https://doi.org/10.1007/s002220200212), *Differential algebra of Legendrian links*; [Geiges 2008](https://doi.org/10.1017/cbo9780511611438), *An Introduction to Contact Topology*


### Murasugi–Hopf Plumbing Matrices and Free-Group Dehn Twist Shears

`PaperLib.LowDimTopology.Contact.BennequinGirouxOpenBook.MurasugiSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Contact/BennequinGirouxOpenBook/MurasugiSum.lean) · 30 public theorems · 13 definitions · 974 lines

This module develops the algebraic ingredients of signed Hopf-band plumbing (Murasugi sum with a positive or negative Hopf annulus):

- `HopfStabilizationSign`: positive (right-handed, self-linking `-1`) vs. negative (left-handed, self-linking `+1`) Hopf-band plumbing signs.
- `AnchoredWord` and `dehnTwistShear`: exact free-group automorphisms `T` on `FreeGroup (Fin (r + 1))` fixing the new Hopf core generator `t`, mapping an anchored curve `w₀.toWord ↦ w₀.toWord * t ^ (-ε c)`, and realizing the homology transvection `[[1, 0], [-ε aᵀ, 1]]` when `a ⬝ᵥ [w₀] = c`.
- `murasugiExtMonodromy`: Murasugi-sum monodromy extension `M` on `FreeGroup (Fin (r + 1))` restricting to `φ` on `Fin r` and acting by `t ↦ ι(w) * t`.
- `hopfPlumbingMatrix`: upper-triangular Seifert matrix bordering `[[V, a], [0, ε]]`, its skew-symmetrization `borderSkew (V - Vᵀ) a`, determinant and unimodularity preservation, and homological monodromy compatibility `(V')ᵀ⁻¹ * V' = [T ∘ M]`.

**Public declarations** (extracted from source; the module docstring lists none)

`HopfStabilizationSign`, `HopfStabilizationSign.selfLinking`, `HopfStabilizationSign.selfLinking_pos`, `HopfStabilizationSign.selfLinking_neg`, `AnchoredWord`, `AnchoredWord.toWord`, `AnchoredWord.toWord_one`, `AnchoredWord.toWord_tail`, `dehnTwistShear`, `dehnTwistShear_last`, `dehnTwistShear_one_castSucc`, `dehnTwistShear_tail_castSucc_of_ne`, `dehnTwistShear_zero_one`, `dehnTwistShear_castSucc_toWord`, `freeGroupAbMatrix_dehnTwistShear`, `dropLastHom`, `dropLastHom_castSucc`, `dropLastHom_last`, `dropLastHom_dehnTwistShear`, `murasugiExtMonodromy`, `murasugiExtMonodromy_castSucc`, `murasugiExtMonodromy_last`, `freeGroupAbMatrix_murasugiExtMonodromy`, `hopfPlumbingMatrix`, `hopfPlumbingMatrix_fromBlocks`, `hopfPlumbingMatrix_castSucc_castSucc`, `hopfPlumbingMatrix_castSucc_last`, `hopfPlumbingMatrix_last_castSucc`, `hopfPlumbingMatrix_last_last`, `hopfPlumbingMatrix_zero`, `hopfPlumbingMatrix_sub_transpose`, `det_hopfPlumbingMatrix`, `isUnimodularSeifertMatrix_hopfPlumbingMatrix_iff`, `hopfPlumbingMatrix_monodromy_matrix`, `freeGroupAb_freeGroupCongr`, `hom_eq_comp_dropLast_of_last_eq_one`, `hom_dehnTwistShear_eq_of_last_eq_one`, `freeGroupAb_dehnTwistShear_castSucc_last`

**Sources**: [Stallings 1978](https://doi.org/10.1090/pspum/032.2/520522), *Constructions of fibred knots and links*; [Rudolph 1998](https://doi.org/10.1090/s0002-9939-98-04407-4), *Quasipositive plumbing (constructions of quasipositive knots and links, V)*


### Abstract Open Books and Positive/Negative Hopf-Band Stabilization

`PaperLib.LowDimTopology.Contact.BennequinGirouxOpenBook.OpenBookStabilization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Contact/BennequinGirouxOpenBook/OpenBookStabilization.lean) · 43 public theorems · 22 definitions · 1,493 lines

This module formalizes algebraic abstract open books `(Σ, φ)` and positive/negative Hopf-band stabilization under standard Lean axioms, coupling the page topology `(g, b)`, the free page fundamental group `π₁(Σ) = FreeGroup (Fin (2g + b - 1))`, the algebraic monodromy automorphism `φ_*`, the boundary-component loops and arc-twist relators, and the integral Seifert linking matrix `V` on `H₁(Σ; ℤ) ≅ ℤ^{2g + b - 1}`.

**Main definitions**

- `AbstractOpenBook`, `abstractOpenBookPi1`, `abstractOpenBookSeifertDet`, `abstractOpenBookKnotDet`, `abstractOpenBookAlexander`, `abstractOpenBookTristramLevine`.
- `hopfStabilizationSameBoundary`, `hopfStabilizationSameBoundaryZero`, `hopfStabilizationDistinctBoundary`.
- `abstractOpenBookDisk`, `abstractOpenBookPosHopfAnnulus`, `abstractOpenBookNegHopfAnnulus`, `abstractOpenBookTrefoil`, `abstractOpenBookFigureEight`.

**Main results**

- `AbstractOpenBook.seifertIntersection_rank_eq`, `AbstractOpenBook.isKnotSeifertMatrix_of_boundaryCount_one`, `AbstractOpenBook.seifertIntersection_eq_zero_of_genus_zero`.
- `hopfStabilizationSameBoundaryPi1Equiv`, `hopfStabilizationDistinctBoundaryPi1Equiv`, `hopfStabilizationDistinctBoundary_monodromy_pos_ne_neg`, `abstractOpenBookTrefoil_monodromy_last_ne`, `abstractOpenBook_hopfStabilization`.

**Literature-linked results**

- *theorem, close match* — Both same-boundary and distinct-boundary Hopf-band stabilization lower the page Euler characteristic by one and preserve the fundamental group of the supported 3-manifold. (3 declarations; Etnyre 2004)

**Sources**: [Etnyre 2004](https://doi.org/10.48550/arxiv.math/0409402), *Lectures on open book decompositions and contact structures*; [Ozbagci & Stipsicz 2004](https://doi.org/10.1007/978-3-662-10167-4), *Surgery on Contact 3-Manifolds and Stein Surfaces*; [Giroux 2003](https://doi.org/10.48550/arxiv.math/0305129), *Géométrie de contact: de la dimension trois vers les dimensions supérieures*; [Stallings 1978](https://doi.org/10.1090/pspum/032.2/520522), *Constructions of fibred knots and links*; [Rudolph 1998](https://doi.org/10.1090/s0002-9939-98-04407-4), *Quasipositive plumbing (constructions of quasipositive knots and links, V)*


### Symplectic-Radical Intersection Forms and Free-Group Abelianization

`PaperLib.LowDimTopology.Contact.BennequinGirouxOpenBook.SymplecticRadicalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Contact/BennequinGirouxOpenBook/SymplecticRadicalForm.lean) · 23 public theorems · 4 definitions · 1,024 lines

This module develops the canonical rank-`2g` skew-symmetric intersection matrix `sympRadIntersection g k = Matrix.symplecticBlockDiag g ℤ ⊕ 0_k` on `Fin (2 * g + k)`, its alternating and rational-rank properties, free-group abelianization matrices `freeGroupAbMatrix`, and unimodular integral congruence theorems for skew-symmetric one-row/one-column borderings `borderSkew Ω a`:

- When `a` lies in the column space of `Ω` (`a = Ω *ᵥ w`), `borderSkew Ω a` is unimodularly congruent over `ℤ` to `sympRadIntersection g (k + 1)` (corresponding to boundary-parallel plumbing `(g, b) ↦ (g, b + 1)`).
- When `a` pairs to `1` with a primitive radical vector `u` (`Ω *ᵥ u = 0`, `u ⬝ᵥ a = 1`), `borderSkew Ω a` is unimodularly congruent over `ℤ` to `sympRadIntersection (g + 1) k` (corresponding to distinct-boundary plumbing `(g, b) ↦ (g + 1, b - 1)`).

**Main definitions**

- `PaperLib.LowDimTopology.Contact.freeGroupAb`: abelianization homomorphism `FreeGroup (Fin r) →* Multiplicative (Fin r → ℤ)`.
- `PaperLib.LowDimTopology.Contact.freeGroupAbMatrix`: induced `ℤ`-linear homology matrix of a free-group endomorphism.
- `PaperLib.LowDimTopology.Contact.sympRadIntersection`: canonical rank-`2g` alternating intersection matrix `Matrix.symplecticBlockDiag g ℤ ⊕ 0_k` on `Fin (2 * g + k)`.
- `PaperLib.LowDimTopology.Contact.borderSkew`: skew-symmetric bordering of an `r × r` matrix `Ω` by a column vector `a` and row vector `-a`.

**Main results**

- `PaperLib.LowDimTopology.Contact.freeGroupAb_hom_apply`, `PaperLib.LowDimTopology.Contact.freeGroupAbMatrix_comp`, `PaperLib.LowDimTopology.Contact.freeGroupAbMatrix_reindex`: functoriality and reindexing for `freeGroupAbMatrix`.
- `PaperLib.LowDimTopology.Contact.rank_sympRadIntersection_rat`: the rational rank of `sympRadIntersection g k` is `2 * g`.
- `PaperLib.LowDimTopology.Contact.exists_congr_sympRadIntersection_sameBoundary`: unimodular congruence from `borderSkew Ω (Ω *ᵥ w)` to `sympRadIntersection g (k + 1)`.
- `PaperLib.LowDimTopology.Contact.exists_congr_sympRadIntersection_distinctBoundary`: unimodular congruence from `borderSkew Ω a` to `sympRadIntersection (g + 1) k` when `a` pairs to `1` with a radical vector `u`.

**Sources**: [Etnyre 2004](https://doi.org/10.48550/arxiv.math/0409402), *Lectures on open book decompositions and contact structures*; [Giroux 2003](https://doi.org/10.48550/arxiv.math/0305129), *Géométrie de contact: de la dimension trois vers les dimensions supérieures*


### Vertically Invariant Contact Forms, Lutz Twists, Overtwisted Disks, and Homotopy Shifts

`PaperLib.LowDimTopology.Contact.CharacteristicFoliationLutz.LutzConvexDividing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Contact/CharacteristicFoliationLutz/LutzConvexDividing.lean) · 51 public theorems · 28 definitions · 1,005 lines

This module develops two linked pillars of three-dimensional contact topology on canonical `TauCeti` smooth differential forms and standard `Mathlib` types, under standard Lean axioms only:

1. **Vertically invariant contact 1-forms and radially symmetric Lutz twists on `ℝ³` / `S¹ × D²`.** We construct `verticallyInvariantForm u β₁ β₂` (`u dz + β₁ dx + β₂ dy`) on `ℝ × ℝ × ℝ`, compute its exterior derivative, prove positivity of `u (∂_x β₂ - ∂_y β₁) + β₁ ∂_y u - β₂ ∂_x u` implies `TauCeti.SmoothForm.IsContactForm`, partition `ℝ²` into `posRegion u`, `dividingSet u`, and `negRegion u`, and prove regularity of `0` along `Γ = {u = 0}`. We specialize to `lutzContactForm f g` (`f(r²) dz + g(r²)(x dy - y dx)`), prove `polarWronskian_of_radialProfile` and `lutzTwist_contactForm_positivity`, and instantiate the half (`density ≥ 1/2`), full (`density ≥ 4/3`), and trigonometric (`h₁(r) = cos(k r)`, `h₂(r) = r sin(k r)`) Lutz models.
2. **Embedded horizontal overtwisted disks and radial plane-field homotopy shifts.** We define `IsHorizontalOvertwistedDisk α r₀`, prove the half and full Lutz twists admit embedded horizontal overtwisted disks at `r₀ = 1` while `dz + x dy - y dx` admits none, and construct explicit continuous lifted radial phases `halfLutzPhase` (net shift `π`) and `fullLutzPhase` (net shift `2π`, winding number `+1`, boundary co-orientation preserved for `s > 3`).

**Main definitions**

- `PaperLib.LowDimTopology.Contact.verticallyInvariantForm`, `PaperLib.LowDimTopology.Contact.verticallyInvariantContactDensity`, `PaperLib.LowDimTopology.Contact.dividingSet`, `PaperLib.LowDimTopology.Contact.posRegion`, `PaperLib.LowDimTopology.Contact.negRegion`: vertically invariant `1`-forms `u dz + β`, contact density, and dividing partition.
- `PaperLib.LowDimTopology.Contact.radialContactDensity`, `PaperLib.LowDimTopology.Contact.polarWronskian`, `PaperLib.LowDimTopology.Contact.lutzContactForm`, `PaperLib.LowDimTopology.Contact.halfLutzContactForm`, `PaperLib.LowDimTopology.Contact.fullLutzContactForm`: radial contact density, polar Wronskian, and explicit Lutz-twist `1`-forms.
- `PaperLib.LowDimTopology.Contact.IsHorizontalOvertwistedDisk`, `PaperLib.LowDimTopology.Contact.standardRadialContactForm`, `PaperLib.LowDimTopology.Contact.IsLiftedRadialPhase`, `PaperLib.LowDimTopology.Contact.halfLutzPhase`, `PaperLib.LowDimTopology.Contact.fullLutzPhase`: horizontal overtwisted disks and continuous lifted radial phases.

**Main results**

- `PaperLib.LowDimTopology.Contact.mextDeriv_verticallyInvariantForm_apply`, `PaperLib.LowDimTopology.Contact.isContactForm_verticallyInvariantForm`, `PaperLib.LowDimTopology.Contact.dividingSet_partition_univ`, `PaperLib.LowDimTopology.Contact.dividingSet_regular_value`: exterior derivative, vertically invariant contact criterion, and dividing-set regularity.
- `PaperLib.LowDimTopology.Contact.polarWronskian_of_radialProfile`, `PaperLib.LowDimTopology.Contact.lutzTwist_contactForm_positivity`: polar Wronskian bridge and positivity for general, half, full, and trigonometric Lutz twists.
- `PaperLib.LowDimTopology.Contact.isHorizontalOvertwistedDisk_lutzContactForm`, `PaperLib.LowDimTopology.Contact.halfLutzContactForm_isHorizontalOvertwistedDisk`, `PaperLib.LowDimTopology.Contact.fullLutzContactForm_isHorizontalOvertwistedDisk`, `PaperLib.LowDimTopology.Contact.standardRadialContactForm_not_isHorizontalOvertwistedDisk`: overtwisted disks in Lutz twists versus the standard tight contact form.
- `PaperLib.LowDimTopology.Contact.halfLutzPhase_homotopy_shift`, `PaperLib.LowDimTopology.Contact.fullLutzPhase_homotopy_shift`: plane-field homotopy phase shifts of `π` and `2π`.

**Literature-linked results**

- *theorem, close match* — A t-invariant 1-form u dt + beta on S x R is contact exactly when u d(beta) + beta ∧ du is a positive area form on S, and in that case the dividing set Gamma = {u = 0} is cut out transversally and separates S into the regions {u > 0} and {u &lt; 0}. (8 declarations; Giroux 1991)
- *theorem, close match* — Contact structures obtained by a half or full Lutz twist contain overtwisted discs while the standard structure dz + x dy - y dx does not contain a horizontal one; the half twist changes the plane field by a rotation through pi and the full twist by 2 pi, so a full Lutz twist preserves the homotopy class of the plane field. (5 declarations; Geiges 2008)

**Sources**: [Geiges 2008](https://doi.org/10.1017/cbo9780511611438), *An Introduction to Contact Topology*; [Giroux 1991](https://doi.org/10.1007/bf02566670), *Convexité en topologie de contact*; [Lutz 1977](https://doi.org/10.5802/aif.658), *Structures de contact sur les fibrés principaux en cercles de dimension trois*


### Contact `1`-Forms, Reeb Dynamics, Contact Fields, Legendrians, and Gray Stability

`PaperLib.LowDimTopology.Contact.ReebGrayMoser.ContactReebGray` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Contact/ReebGrayMoser/ContactReebGray.lean) · 47 public theorems · 13 definitions · 1,166 lines

This module develops the foundational differential-form, vector-field, symplectization, and Legendrian theory of contact `1`-forms on finite-dimensional smooth manifolds under standard Lean axioms: the top-form volume criterion `α ∧ (dα)^n ≠ 0` and conformal invariance, existence and uniqueness of the Reeb vector field, the linear isomorphism between infinitesimal contact vector fields and contact Hamiltonians, the Moser–Gray deformation equation and global Gray stability with Legendrian transport, symplecticity and Liouville geometry of the exact symplectization, and canonical witnesses on Darboux space and odd-dimensional unit spheres.

**Main definitions**

- `PaperLib.LowDimTopology.Contact.IsContactOneForm`: top-form contact condition `α ∧ (dα)^n ≠ 0` on a `(2n + 1)`-dimensional smooth manifold.
- `PaperLib.LowDimTopology.Contact.IsInfinitesimalContactField`, `PaperLib.LowDimTopology.Contact.contactVectorFieldSubmodule`, `PaperLib.LowDimTopology.Contact.contactVectorFieldEquivHamiltonian`: infinitesimal contact vector fields `L_X α = g α`, their real vector subspace, and the linear isomorphism to `C^∞⟮I, M; ℝ⟯`.
- `PaperLib.LowDimTopology.Contact.timeSliceOneForm`: time-`t` slice `ι_t^* α` of a `1`-parameter family of `1`-forms on `ℝ × M`.
- `PaperLib.LowDimTopology.Contact.darbouxContactForm`, `PaperLib.LowDimTopology.Contact.darbouxLegendrianPlane`: standard Darboux contact form `dz - ∑ y_i dx_i` on `ℝ^{2n+1}` and the canonical Legendrian `n`-plane `q ↦ (q, 0, 0)`.
- `PaperLib.LowDimTopology.Contact.complexSphereLiouvilleContactForm`, `PaperLib.LowDimTopology.Contact.complexSphereGrayFamily`: standard Liouville contact `1`-form on `S^{2n+1} ⊂ ℂ^{n+1}` and its conformal Gray stability family `e^t α_{S^{2n+1}}`.

**Main results**

- `PaperLib.LowDimTopology.Contact.isContactOneForm_iff_isContactForm`, `PaperLib.LowDimTopology.Contact.wedge_funSMul_mextDeriv_wedgePow`, `PaperLib.LowDimTopology.Contact.isContactOneForm_conformalRescale_iff`: equivalence with nondegenerate kernel hyperplanes, algebraic conformal top-form identity `(f α) ∧ (d(f α))^n = f^(n + 1) • (α ∧ (dα)^n)`, and conformal invariance.
- `PaperLib.LowDimTopology.Contact.reebVectorField_unique`, `PaperLib.LowDimTopology.Contact.mlieDerivForm_reebVectorField`, `PaperLib.LowDimTopology.Contact.reebVectorField_conformalRescale`, `PaperLib.LowDimTopology.Contact.mfderiv_reebVectorField_of_strictContactomorphism`: existence, uniqueness, Reeb Lie-derivative invariance, conformal rescaling law, and strict contactomorphism intertwining for the Reeb vector field.
- `PaperLib.LowDimTopology.Contact.isInfinitesimalContactField_iff_hamiltonian`, `PaperLib.LowDimTopology.Contact.IsInfinitesimalContactField.mlieDerivForm_eq`: characterization of infinitesimal contact fields as contact Hamiltonian vector fields with multiplier `R_α(α(X))`.
- `PaperLib.LowDimTopology.Contact.grayMoser_contactVectorField_eq`, `PaperLib.LowDimTopology.Contact.mpullback_grayDiffeomorph_of_isContactOneForm_apply`, `PaperLib.LowDimTopology.Contact.preservesCoorientation_grayDiffeomorph_of_isContactOneForm`, `PaperLib.LowDimTopology.Contact.isContactomorphism_grayDiffeomorph_of_isContactOneForm`, `PaperLib.LowDimTopology.Contact.isLegendrianImmersion_grayDiffeomorph_comp_iff`, `PaperLib.LowDimTopology.Contact.isLegendrianEmbedding_grayDiffeomorph_comp_iff`: Moser–Gray uniqueness, global Gray stability on compact boundaryless manifolds, and Legendrian transport.
- `PaperLib.LowDimTopology.Contact.symplectization_exactTwoForm_nondeg`, `PaperLib.LowDimTopology.Contact.symplectization_liouvilleField_interior`, `PaperLib.LowDimTopology.Contact.symplectizationLift_preserves_symplectization`: symplecticity of `(ℝ × M, d(e^t α))`, Liouville field `∂_t`, and exact symplectomorphism lifts.
- `PaperLib.LowDimTopology.Contact.isContactOneForm_darbouxContactForm`, `PaperLib.LowDimTopology.Contact.reebVectorField_darbouxContactForm`, `PaperLib.LowDimTopology.Contact.isLegendrianEmbedding_darbouxLegendrianPlane`, `PaperLib.LowDimTopology.Contact.isContactOneForm_complexSphereLiouvilleContactForm`, `PaperLib.LowDimTopology.Contact.grayStability_complexSphere_family`, `PaperLib.LowDimTopology.Contact.not_isContactOneForm_zero`, `PaperLib.LowDimTopology.Contact.not_isContactOneForm_const_R3`: Darboux, sphere, and negative sharpness witnesses.

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Robbin–Salamon Index Calculus and Circle-Bundle Reeb Iterate Indices

`PaperLib.LowDimTopology.Contact.RobbinSalamonCircleReeb.RobbinSalamonIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Contact/RobbinSalamonCircleReeb/RobbinSalamonIndex.lean) · 59 public theorems · 17 definitions · 1,418 lines

This module develops the Robbin–Salamon Maslov index calculus on `TauCeti.GLSymplectic n ℝ`, its applications to Boothby–Wang / prequantization circle bundles and Kwon–van Koert / McLean adjunction discrepancy asymptotics, and symplectic trivialization comparison at common orbit multiples. All theorems are proved under standard Lean axioms. Positive non-vacuity witnesses for sphere, hypersurface-complement, and Boothby–Wang fiber Reeb orbits are verified as `private` theorems, while negative sharpness witnesses are exposed as public theorems.

**Main definitions**

- `PaperLib.LowDimTopology.Contact.robbinSalamonIndex`: Robbin–Salamon path index `-conleyZehnderIndex Ψ` on `TauCeti.GLSymplectic n ℝ`.
- `PaperLib.LowDimTopology.Contact.upperShear`, `PaperLib.LowDimTopology.Contact.lowerShear`, `PaperLib.LowDimTopology.Contact.upperShearPath`, `PaperLib.LowDimTopology.Contact.lowerShearPath`: upper and lower symplectic shear matrices and continuous paths from `1`.
- `PaperLib.LowDimTopology.Contact.unitaryDiagonalAnglePath`, `PaperLib.LowDimTopology.Contact.unitaryIterateLoop`, `PaperLib.LowDimTopology.Contact.symplecticIterateLoop`, `PaperLib.LowDimTopology.Contact.iterateUnitaryLoop`, `PaperLib.LowDimTopology.Contact.iterateSymplecticLoop`: diagonal unitary angle paths, `k`-fold return loops, and iterated path concatenations.
- `PaperLib.LowDimTopology.Contact.stdComplexSymplecticForm`, `PaperLib.LowDimTopology.Contact.hopfReebCurve`, `PaperLib.LowDimTopology.Contact.detShiftLoop`, `PaperLib.LowDimTopology.Contact.meridianRotationWeights`: standard complex symplectic form on `ℂ^{n+1}`, Hopf Reeb orbits on `S^{2n+1}`, determinant-shift loops, and meridian weights.

**Main results**

- `PaperLib.LowDimTopology.Contact.robbinSalamonIndex_catenation_loopShift`: fixed-endpoint homotopy invariance, path catenation additivity, symplectic direct-sum additivity, and left/right symplectic and unitary loop-winding shift laws.
- `PaperLib.LowDimTopology.Contact.robbinSalamonIndex_map_ofUnitary_diagonal`, `PaperLib.LowDimTopology.Contact.robbinSalamonIndex_map_ofUnitary_rotation`, `PaperLib.LowDimTopology.Contact.robbinSalamonIndex_map_ofUnitary_halfTurn`, `PaperLib.LowDimTopology.Contact.robbinSalamonIndex_map_ofUnitary_fullTurn`, `PaperLib.LowDimTopology.Contact.robbinSalamonIndex_map_ofUnitary_arctan`: diagonal unitary path, rotation, half/full-turn, and arctangent index formulas.
- `PaperLib.LowDimTopology.Contact.robbinSalamonIndex_map_ofUnitary_iterate_angle`, `PaperLib.LowDimTopology.Contact.robbinSalamonIndex_map_ofUnitary_iterate_turns`, `PaperLib.LowDimTopology.Contact.robbinSalamonIndex_map_ofUnitary_iterate_turns_of_int`: iterated unitary rotation index formulas.
- `PaperLib.LowDimTopology.Contact.robbinSalamonIndex_upperShearPath`, `PaperLib.LowDimTopology.Contact.robbinSalamonIndex_lowerShearPath`: crossing-form shear normalizations via the Souriau–Cayley Maslov signature formula.
- `PaperLib.LowDimTopology.Contact.unitaryCircleBundle_iterateReebIndex_linear`, `PaperLib.LowDimTopology.Contact.boothbyWang_iterateFiberCurve_action`, `PaperLib.LowDimTopology.Contact.sphereReeb_iterateIndex_eq`: linear iterate index laws on unitary circle bundles, Boothby–Wang contactizations, and odd-dimensional spheres.
- `PaperLib.LowDimTopology.Contact.adjunctionDiscrepancy_iterateReebIndex`, `PaperLib.LowDimTopology.Contact.adjunctionDiscrepancy_iterateReebIndex_of_dvd`, `PaperLib.LowDimTopology.Contact.projHypersurface_iterateReebIndex`: Kwon–van Koert / McLean adjunction and discrepancy index formulas and projective hypersurface specializations.
- `PaperLib.LowDimTopology.Contact.trivializationChange_commonMultiple_indexEq`, `PaperLib.LowDimTopology.Contact.trivializationChange_lcm_indexEq`: symplectic trivialization comparison at common orbit multiples and least common multiples.
- `PaperLib.LowDimTopology.Contact.not_robbinSalamonIndex_mul_eq_of_nonzero_degree`, `PaperLib.LowDimTopology.Contact.not_robbinSalamonIndex_iterate_linear_of_non_int`: negative sharpness witnesses for nonzero-degree trivialization shifts and non-integer turns.

**Literature-linked results**

- *theorem, close match* — Axioms of the index: invariance under homotopy with fixed endpoints, additivity under catenation, additivity under symplectic direct sums, the loop property (a loop has index twice its Maslov index, and multiplying a path by a loop shifts the index accordingly), and the normalization on symplectic shears by half the signature of the symmetric matrix. (8 declarations; Robbin & Salamon 1993)

**Sources**: [Robbin & Salamon 1993](https://doi.org/10.1016/0040-9383(93)90052-w), *The Maslov index for paths*; [Salamon & Zehnder 1992](https://doi.org/10.1002/cpa.3160451004), *Morse theory for periodic solutions of Hamiltonian systems and the Maslov index*; [McDuff & Salamon 1995](https://doi.org/10.1093/oso/9780198511779.001.0001), *Introduction to Symplectic Topology*; [Long 2002](https://doi.org/10.1007/978-3-0348-8175-3), *Index Theory for Symplectic Paths with Applications*; [Bourgeois 2003](https://doi.org/10.1090/fic/035/03), *A Morse-Bott approach to contact homology*; [Kwon & van Koert 2016](https://doi.org/10.1112/blms/bdv088), *Brieskorn manifolds in contact topology*; [McLean 2016](https://doi.org/10.1007/s00222-015-0620-x), *Reeb orbits and the minimal discrepancy of an isolated singularity*


