# Finite Field Incidence

Area `PaperLib.Combinatorics.FiniteFieldIncidence` of DeepMind's PaperLib: 17 modules, 464 public theorems, 103 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 114 | Finite Field Affine Plane Incidence Geometry, Vinh's Theorem, and Directional Energy |
| `Configurations` | 52 | Point–Line Configurations, Rectangles, Trapezoids, and Regularity Decompositions |
| `DennistonArc` | 31 | Denniston Maximal Arcs and Affine Lifts in Characteristic Two |
| `EuclideanDistance` | 20 | Finite-Field Euclidean Spheres, Fourier Decay, and Distance Set Bounds |
| `FurstenbergConjecture` | 25 | The Two-Dimensional Prime-Field Furstenberg Conjecture and $\mathbb{F}_{p^2}$ Obstruction |
| `FurstenbergSet` | 36 | Prime-Field Affine Furstenberg Sets and Exceptional Projection Sets |
| `GeneralizedDistance` | 32 | Generalized Polynomial Distances, Multiplicities, and Quadratic `L²` Bounds |
| `HyperplaneCover` | 32 | Finite-Field Affine Hyperplane Covers: Jamison's and Bruen's Theorems |
| `IsoscelesTriples` | 33 | Planar Finite-Field Isosceles Triples, Perpendicular Bisectors, and Isotropic Blowup |
| `Kakeya/HasseFiltration` | 6 | Hasse-Derivative Line Restrictions, Degree Filtration, and Discrete Kakeya Bound |
| `Kakeya/JetCodimension` | 14 | Codimension of Bounded-Degree Hasse-Jet Vanishing Subspaces over Finite Fields |
| `KakeyaMaximal` | 21 | Finite Field Kakeya Maximal Operator, Planar $L^2$ Bound, and Ellenberg–Oberlin–Tao Theorem |
| `LundPhamVinh` | 2 | Lund–Pham–Vinh Direction-Sensitive Incidence Bound over Prime Fields |
| `PolynomialDistance` | 5 | Vinh's Generalized Polynomial Distance-Set Theorem over Finite Fields |
| `PrimeRectangles` | 4 | Prime-Field Planar Rectangle Bounds |
| `ProjectiveLineResidue` | 33 | Modular Line-Intersection Point Sets in Finite Projective Planes |
| `StevensDeZeeuw` | 4 | Stevens–de Zeeuw Incidence Bounds over Prime Fields |

### Finite Field Affine Plane Incidence Geometry, Vinh's Theorem, and Directional Energy

`PaperLib.Combinatorics.FiniteFieldIncidence.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FiniteFieldIncidence/Basic.lean) · 114 public theorems · 19 definitions · 1,380 lines

Flags: 3 formalization caveats

This module develops foundational planar incidence geometry over finite fields `F` (and arbitrary fields where finiteness is not needed): planar dot products and non-isotropy, projective directions and orthogonality, affine lines and perpendicular line families, Vinh's point–line incidence theorem and rich-line bound, Cauchy–Schwarz / Kővári–Sós–Turán codegree bounds, directional pair counts and directional energy, and prime-field witnesses on `ZMod 3` and `ZMod 5`.

**Main declarations**

- `FiniteFieldIncidence.dotProd2`, `FiniteFieldIncidence.dotProd2_self_eq_zero_iff`.
- `FiniteFieldIncidence.Direction`, `FiniteFieldIncidence.card_direction`, `FiniteFieldIncidence.Direction.perp`, `FiniteFieldIncidence.Direction.perp_perp`, `FiniteFieldIncidence.Direction.perp_ne_self`, `FiniteFieldIncidence.dirOfDiff`, `FiniteFieldIncidence.dirOfDiff_symm`, `FiniteFieldIncidence.dirOfDiff_eq_iff`.
- `FiniteFieldIncidence.AffineLine`, `FiniteFieldIncidence.card_affineLine`, `FiniteFieldIncidence.AffineLine.direction`, `FiniteFieldIncidence.AffineLine.mem`, `FiniteFieldIncidence.lineFinset`, `FiniteFieldIncidence.card_lineFinset`, `FiniteFieldIncidence.lineThrough`, `FiniteFieldIncidence.eq_lineThrough_of_mem`, `FiniteFieldIncidence.card_inter_lineFinset_le_one`, `FiniteFieldIncidence.exists_unique_inter_of_direction_ne`, `FiniteFieldIncidence.perpLineAt`, `FiniteFieldIncidence.mem_perpLineAt_iff`, `FiniteFieldIncidence.direction_perpLineAt`, `FiniteFieldIncidence.perpLineAt_injOn_of_not_isSquare_neg_one`, `FiniteFieldIncidence.perpLineFamily`, `FiniteFieldIncidence.card_lines_through`, `FiniteFieldIncidence.card_lines_with_direction`.
- `FiniteFieldIncidence.pointLineIncidences`, `FiniteFieldIncidence.sum_card_inter_lineFinset`, `FiniteFieldIncidence.sum_card_inter_lineFinset_sq`, `FiniteFieldIncidence.sum_lineDiscrepancy_sq_le`, `FiniteFieldIncidence.pointLineIncidences_le_vinh`, `FiniteFieldIncidence.pointLineIncidences_zmod_le_vinh`, `FiniteFieldIncidence.card_richLines_le_vinh`, `FiniteFieldIncidence.pointLineIncidences_le_cs_left`, `FiniteFieldIncidence.pointLineIncidences_le_cs_right`.
- `FiniteFieldIncidence.dirPairCount`, `FiniteFieldIncidence.restrictedDirPairCount`, `FiniteFieldIncidence.restrictedDirPairCount_univ`, `FiniteFieldIncidence.restrictedDirPairCount_add_compl`, `FiniteFieldIncidence.sum_dirPairCount_eq`, `FiniteFieldIncidence.restrictedDirPairCount_le_mul_card`, `FiniteFieldIncidence.dirEnergy`, `FiniteFieldIncidence.restrictedDirEnergy`, `FiniteFieldIncidence.dirEnergy_le_card_pow_four`, `FiniteFieldIncidence.restrictedDirEnergy_le_of_card_inter_le`.

**Literature-linked results**

- *theorem, close match* — Proves point-line incidence bounds, rich-line cardinality estimates, Cauchy-Schwarz directional energy inequalities, and affine invariance properties over finite fields. (114 declarations; Bourgain, Katz & Tao 2004; Stevens & de Zeeuw 2017; Chapman, Erdoğan, Hart et al. 2011)

**Sources**: [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Bourgain, Katz & Tao 2004](https://doi.org/10.1007/s00039-004-0451-1), *A sum-product estimate in finite fields, and applications*; [Stevens & de Zeeuw 2017](https://doi.org/10.1112/blms.12077), *An improved point-line incidence bound over arbitrary fields*; [Chapman, Erdoğan, Hart et al. 2011](https://doi.org/10.1007/s00209-011-0852-4), *Pinned distance sets, k-simplices, Wolff’s exponent in finite fields and sum-product estimates*


### Point–Line Configurations, Rectangles, Trapezoids, and Regularity Decompositions

`PaperLib.Combinatorics.FiniteFieldIncidence.Configurations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FiniteFieldIncidence/Configurations.lean) · 52 public theorems · 12 definitions · 1,459 lines

This module develops planar configuration counts over finite fields `F` (and general fields where finiteness is not needed) on top of `PaperLib.Combinatorics.FiniteFieldIncidence.Basic`: orthogonal corners, rectangles, nondegenerate trapezoids, the bilinear configuration quantity `B(A, B) = min(T(A, B), |F| (R(A) R(B))^(1/2))`, Cauchy–Schwarz and Vinh upper bounds on rectangles (together with an isotropic sharpness witness over `ZMod 5`), dyadic regular/irregular decompositions of planar point sets, refined rectangle and trapezoid bounds on regular and irregular sets, and the resulting general-field bilinear configuration estimate.

**Main declarations**

- `FiniteFieldIncidence.IsCorner`, `FiniteFieldIncidence.IsCorner.symm`, `FiniteFieldIncidence.IsCorner.mem_perpLineAt`.
- `FiniteFieldIncidence.IsRectangle`, `FiniteFieldIncidence.rectSwap`, `FiniteFieldIncidence.isRectangle_rectSwap`, `FiniteFieldIncidence.eq_add_sub_of_isRectangle`, `FiniteFieldIncidence.rectangleFinset`, `FiniteFieldIncidence.rectangleCount`, `FiniteFieldIncidence.card_degenerate_rectangles_le`.
- `FiniteFieldIncidence.IsTrapezoid`, `FiniteFieldIncidence.isTrapezoid_iff_dirOfDiff_eq`, `FiniteFieldIncidence.trapezoidFinset`, `FiniteFieldIncidence.trapezoidCount`, `FiniteFieldIncidence.trapezoidCount_eq_sum_dirPairCount`, `FiniteFieldIncidence.trapezoidCount_le_rpow_dirEnergy_mul`.
- `FiniteFieldIncidence.bilinearConfigBound`, `FiniteFieldIncidence.bilinearConfigBound_nonneg`, `FiniteFieldIncidence.bilinearConfigBound_comm`, `FiniteFieldIncidence.bilinearConfigBound_le_trapezoidCount`, `FiniteFieldIncidence.bilinearConfigBound_le_mul_sqrt_rectangleCount`, `FiniteFieldIncidence.bilinearConfigBound_mono`.
- `FiniteFieldIncidence.rectangleCount_le_sum_incidences`, `FiniteFieldIncidence.rectangleCount_le_cs`, `FiniteFieldIncidence.rectangleCount_le_vinh`, `FiniteFieldIncidence.vinh_rectangle_bound_le_cs`.
- `FiniteFieldIncidence.IsIrregularWithConst`, `FiniteFieldIncidence.IsRegularOnFrame`, `FiniteFieldIncidence.IsRegularWithConst`, `FiniteFieldIncidence.exists_regular_irregular_decomposition`.
- `FiniteFieldIncidence.rectangleCount_le_of_regularOnFrame`, `FiniteFieldIncidence.rectangleCount_le_of_irregular`, `FiniteFieldIncidence.trapezoidCount_le_of_regularOnFrame`, `FiniteFieldIncidence.trapezoidCount_le_of_irregular`, `FiniteFieldIncidence.trapezoidCount_le_of_irregular_both`, `FiniteFieldIncidence.bilinearConfigBound_le_of_regularOnFrame`, `FiniteFieldIncidence.bilinearConfigBound_le_of_irregular`.

**Literature-linked results**

- *theorem, close match* — Proves Cauchy-Schwarz corner-to-rectangle and displacement-to-trapezoid bounds, bilinear configuration estimates, and dichotomy decompositions of planar point sets into regular frames and irregular residuals. (52 declarations; Stevens & de Zeeuw 2017; Murphy, Petridis, Pham et al. 2022; Chapman, Erdoğan, Hart et al. 2011)

**Sources**: [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Stevens & de Zeeuw 2017](https://doi.org/10.1112/blms.12077), *An improved point-line incidence bound over arbitrary fields*; [Murphy, Petridis, Pham et al. 2022](https://doi.org/10.1112/jlms.12524), *On the pinned distances problem in positive characteristic*; [Chapman, Erdoğan, Hart et al. 2011](https://doi.org/10.1007/s00209-011-0852-4), *Pinned distance sets, k-simplices, Wolff’s exponent in finite fields and sum-product estimates*


### Denniston Maximal Arcs and Affine Lifts in Characteristic Two

`PaperLib.Combinatorics.FiniteFieldIncidence.DennistonArc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FiniteFieldIncidence/DennistonArc.lean) · 31 public theorems · 5 definitions · 960 lines

This module develops Denniston's characteristic-two maximal-arc construction and its affine lift into `Fin 3 → F` over an arbitrary finite field `F` of characteristic `2` (together with algebraic identities over arbitrary commutative rings of characteristic `2` where finiteness is unused):

1. **Anisotropic binary quadratic form in characteristic `2`**: for `θ : F`, `dennistonQuadForm θ (x, y) := x ^ 2 + x * y + θ * y ^ 2` satisfies quadratic homogeneity and affine-line expansion over any commutative ring of characteristic `2`. Over a finite field `F` with `[Algebra (ZMod 2) F]`, the absolute trace `Algebra.trace (ZMod 2) F` is invariant under squaring (`trace_sq_zmod_two`) and surjective (`exists_trace_eq_one_zmod_two`). Whenever `Algebra.trace (ZMod 2) F θ = 1`, `dennistonQuadForm θ` is anisotropic (`dennistonQuadForm_eq_zero_iff`) and every nonzero level set `{p | dennistonQuadForm θ p = lam}` has cardinality `Nat.card F + 1` (`natCard_dennistonQuadForm_fiber`).
2. **Denniston affine sets and line intersections**: for any `ZMod 2`-submodule `A : Submodule (ZMod 2) F`, the preimage `dennistonAffineSet θ A := {p : F × F | dennistonQuadForm θ p ∈ A}` has cardinality `(Nat.card A - 1) * Nat.card F + Nat.card A` (`natCard_dennistonAffineSet`). Every affine line `ℓ = {u + t • v | t : F}` (`v ≠ 0`) — equivalently, every linear zero locus `{(x, y) | α * x + β * y + γ = 0}` with `(α, β) ≠ (0, 0)` — meets `dennistonAffineSet θ A` in either `0` or `Nat.card A` points (`natCard_affineLine_inter_dennistonAffineSet`, `natCard_linearZeroSet_inter_dennistonAffineSet`). Moreover, for every `s ≤ Module.finrank (ZMod 2) F`, there exists a `ZMod 2`-submodule of dimension `s` and cardinality `2 ^ s` (`exists_zmod_two_submodule_finrank`).
3. **Affine lift into `Fin 3 → F`, subspace sections, and extension-field orthogonality counts**: lifting `dennistonAffineSet θ A` to the hyperplane `v 2 = 1` produces `dennistonLift θ A := {v : Fin 3 → F | v 2 = 1 ∧ dennistonQuadForm θ (v 0, v 1) ∈ A}` of cardinality `(Nat.card A - 1) * Nat.card F + Nat.card A` (`natCard_dennistonLift`). Every `F`-subspace `W : Submodule F (Fin 3 → F)` meets `dennistonLift θ A` in `0` points when `finrank F W = 0`, at most `1` point when `finrank F W = 1`, and `0` or `Nat.card A` points when `finrank F W = 2`, hence in `{0, 1, Nat.card A}` for every proper subspace `W < ⊤` (`natCard_dennistonLift_inter_subspace_of_lt_top`). Consequently, for any field extension `K / F` (not assumed finite) and any nonzero `w : Fin 3 → K`, the orthogonal subset `{v ∈ dennistonLift θ A | ∑ i, algebraMap F K (v i) * w i = 0}` has cardinality in `{0, 1, Nat.card A}` (`natCard_dennistonLift_orth_of_ne_zero`).
4. **Non-vacuity and sharpness witnesses**: explicit evaluations on `ZMod 2` witness positive and negative membership, cardinality `4` for `dennistonLift (1 : ZMod 2) ⊤`, and failure of anisotropy when `Algebra.trace (ZMod 2) F θ = 0`.

**Main declarations**

- `FiniteFieldIncidence.dennistonQuadForm`, `FiniteFieldIncidence.dennistonQuadForm_smul`, `FiniteFieldIncidence.dennistonQuadForm_add_smul`: the binary quadratic form `x ^ 2 + x * y + θ * y ^ 2` and its scaling / affine-line expansion identities.
- `FiniteFieldIncidence.trace_sq_zmod_two`, `FiniteFieldIncidence.exists_trace_eq_one_zmod_two`: Frobenius invariance and existence of a trace-`1` element for `Algebra.trace (ZMod 2) F`.
- `FiniteFieldIncidence.dennistonQuadForm_eq_zero_iff`, `FiniteFieldIncidence.natCard_dennistonQuadForm_fiber`: anisotropy and uniform `(q + 1)`-sized nonzero level sets when `Algebra.trace (ZMod 2) F θ = 1`.
- `FiniteFieldIncidence.exists_zmod_two_submodule_finrank`: existence of `ZMod 2`-subspaces of `F` of any prescribed dimension `s ≤ Module.finrank (ZMod 2) F`.
- `FiniteFieldIncidence.dennistonAffineSet`, `FiniteFieldIncidence.natCard_dennistonAffineSet`, `FiniteFieldIncidence.natCard_affineLine_inter_dennistonAffineSet`, `FiniteFieldIncidence.natCard_linearZeroSet_inter_dennistonAffineSet`: Denniston's affine maximal-arc set, its cardinality, and its `{0, |A|}`-intersection property with affine lines.
- `FiniteFieldIncidence.dennistonLift`, `FiniteFieldIncidence.natCard_dennistonLift`, `FiniteFieldIncidence.natCard_dennistonLift_inter_subspace_of_finrank_eq_zero`, `FiniteFieldIncidence.natCard_dennistonLift_inter_subspace_of_finrank_eq_one`, `FiniteFieldIncidence.natCard_dennistonLift_inter_subspace_of_finrank_eq_two`, `FiniteFieldIncidence.natCard_dennistonLift_inter_subspace_of_lt_top`: the affine lift in `Fin 3 → F` and its exact intersection bounds with linear subspaces of dimensions `0`, `1`, `2`.
- `FiniteFieldIncidence.natCard_dennistonLift_orth_zero`, `FiniteFieldIncidence.natCard_dennistonLift_orth_of_ne_zero`: orthogonality counts of `dennistonLift` against vectors over arbitrary field extensions `K / F`.

**Literature-linked results**

- *theorem, exact match* — Proves anisotropy criteria in characteristic two, two-valued line intersection counts (0 or |H|) for Denniston's construction, exact arc cardinalities, and affine hyperplane-intersection bounds. (31 declarations; Denniston 1969; Calderbank & Kantor 1986)

**Sources**: [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Mullen & Panario 2013](https://doi.org/10.1201/b15006), *Handbook of Finite Fields*; [Denniston 1969](https://doi.org/10.1016/s0021-9800(69)80095-5), *Some maximal arcs in finite projective planes*; [Calderbank & Kantor 1986](https://doi.org/10.1112/blms/18.2.97), *The Geometry of Two-Weight Codes*


### Finite-Field Euclidean Spheres, Fourier Decay, and Distance Set Bounds

`PaperLib.Combinatorics.FiniteFieldIncidence.EuclideanDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FiniteFieldIncidence/EuclideanDistance.lean) · 20 public theorems · 2 definitions · 1,374 lines

This module develops squared Euclidean distances and bipartite distance sets on `Fin d → F` over finite fields of odd characteristic under standard Lean axioms, building directly on the canonical spheres `PaperLib.FiniteFieldDistance.sphere`, normalized discrete Fourier transform `PaperLib.FiniteFieldDistance.vecFourier`, and distance counts `PaperLib.FiniteFieldDistance.distCount`:

1. **Squared Euclidean distance and bipartite distance sets**: defines `euclidDistSq` and `euclidDistSet` with their membership, symmetry, translation-invariance, and monotonicity API, plus bridges to `PaperLib.FiniteFieldDistance.quadNormSq` and `PaperLib.FiniteFieldDistance.distCount`.
2. **Sphere Fourier decay and Iosevich–Rudnev distance surjectivity**: proves the Kloosterman–Salié sphere Fourier decay bound `norm_vecFourier_sphereIndicator_le`, the sphere cardinality asymptotic `abs_card_sphere_sub_pow_le`, the bipartite nonzero-distance criterion `mem_euclidDistSet_of_card_mul_card_gt`, and the Iosevich–Rudnev distance surjectivity theorem `iosevich_rudnev_euclidDistSet_eq_univ`.
3. **Planar $q^{4/3}$ distance bound (`d = 2`)**: proves the Chapman–Erdogan–Hart–Iosevich–Koh planar distance bounds `card_euclidDistSet_planar_ge` and `exists_const_card_euclidDistSet_planar_ge` via elementary circle-chord `L⁴` restriction and 1D Plancherel orthogonality.
4. **Concrete witnesses on `ZMod 5`**: exhibits explicit sphere cardinalities and proper-subset distance surjectivity over `ZMod 5` (`witness_zmod5_euclidDistSet`).

**Main declarations**

- `FiniteFieldIncidence.euclidDistSq`, `FiniteFieldIncidence.euclidDistSet`, `FiniteFieldIncidence.euclidDistSq_eq_quadNormSq_sub`, `FiniteFieldIncidence.distCount_pos_iff_mem_euclidDistSet`.
- `FiniteFieldIncidence.norm_vecFourier_sphereIndicator_le`, `FiniteFieldIncidence.abs_card_sphere_sub_pow_le`, `FiniteFieldIncidence.mem_euclidDistSet_of_card_mul_card_gt`, `FiniteFieldIncidence.iosevich_rudnev_euclidDistSet_eq_univ`.
- `FiniteFieldIncidence.card_euclidDistSet_planar_ge`, `FiniteFieldIncidence.exists_const_card_euclidDistSet_planar_ge`, `FiniteFieldIncidence.witness_zmod5_euclidDistSet`.

**Literature-linked results**

- *theorem, close match* — Proves Gauss-sum Fourier decay bounds for Euclidean spheres and unconditional L² lower bounds on bipartite Euclidean distance sets in odd characteristic. (20 declarations; Hart, Iosevich, Koh & Rudnev 2010; Chapman, Erdoğan, Hart et al. 2011; Iosevich & Koh 2010)

**Sources**: [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Hart, Iosevich, Koh & Rudnev 2010](https://doi.org/10.1090/s0002-9947-2010-05232-8), *Averages over hyperplanes, sum-product theory in vector spaces over finite fields and the Erdős-Falconer distance conjecture*; [Chapman, Erdoğan, Hart et al. 2011](https://doi.org/10.1007/s00209-011-0852-4), *Pinned distance sets, k-simplices, Wolff’s exponent in finite fields and sum-product estimates*; [Iosevich & Koh 2010](https://doi.org/10.1515/forum.2010.025), *Extension theorems for spheres in the finite field setting*


### The Two-Dimensional Prime-Field Furstenberg Conjecture and $\mathbb{F}_{p^2}$ Obstruction

`PaperLib.Combinatorics.FiniteFieldIncidence.FurstenbergConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FiniteFieldIncidence/FurstenbergConjecture.lean) · 25 public theorems · 5 definitions · 740 lines

Flags: 1 formalization caveat · states conjecture(s)

This module defines the two-dimensional prime-field Furstenberg exponent `primeFurstenbergIndex2D`, the full boundary-extended two-dimensional index `furstenbergIndex2D`, and the canonical open conjecture `PrimeFieldFurstenbergConjecture2D : Prop`, together with:

- Equivalence between the general density parameter $\lambda \in (0, 1]$ form, the $\lambda = 1$ normalization (`primeFieldFurstenbergConjecture2D_iff_lam_one`), and the asymptotic $p \ge p_0$ form (`primeFieldFurstenbergConjecture2D_iff_eventually`).
- Unconditional Lean proofs with standard axioms for the boundary cases $s = 0$ (`IsAffineFurstenbergSet.ncard_ge_s_zero`) and $t = 0$ (`IsAffineFurstenbergSet.ncard_ge_t_zero`), full admissibility extension on $[0, 1] \times [0, 2]$ (`PrimeFieldFurstenbergConjecture2D.bound_of_mem_Icc`), and grid-discretized uniform-constant bound (`PrimeFieldFurstenbergConjecture2D.exists_uniform_grid_bound`).
- Unconditional refutation of the two-dimensional conjecture over the quadratic extension $\mathbb{F}_{p^2} = \mathrm{GaloisField}\ p\ 2$ via the $\mathbb{F}_p$-rational line-and-point subconfiguration (`exists_not_furstenberg2D_bound_galoisField`), plus a concrete $\mathbb{F}_2$ witness (`exists_isAffineFurstenbergSet_zmod_two_fin_two`).

**Main declarations**

- `PrimeFieldFurstenberg.primeFurstenbergIndex2D`, `PrimeFieldFurstenberg.primeFurstenbergIndex2D_def`, `PrimeFieldFurstenberg.furstenbergIndex2D`, `PrimeFieldFurstenberg.furstenbergIndex2D_def`, `PrimeFieldFurstenberg.furstenbergIndex2D_mono_left`, `PrimeFieldFurstenberg.furstenbergIndex2D_mono_right`.
- `PrimeFieldFurstenberg.PrimeFieldFurstenbergConjecture2D`, `PrimeFieldFurstenberg.primeFieldFurstenbergConjecture2D_def`, `PrimeFieldFurstenberg.primeFieldFurstenbergConjecture2D_iff`, `PrimeFieldFurstenberg.primeFieldFurstenbergConjecture2D_iff_lam_one`, `PrimeFieldFurstenberg.primeFieldFurstenbergConjecture2D_iff_eventually`.
- `PrimeFieldFurstenberg.IsAffineFurstenbergSet.ncard_ge_s_zero`, `PrimeFieldFurstenberg.IsAffineFurstenbergSet.ncard_ge_t_zero`, `PrimeFieldFurstenberg.PrimeFieldFurstenbergConjecture2D.bound_of_mem_Icc`, `PrimeFieldFurstenberg.PrimeFieldFurstenbergConjecture2D.exists_uniform_grid_bound`.
- `PrimeFieldFurstenberg.exists_not_furstenberg2D_bound_galoisField`, `PrimeFieldFurstenberg.exists_isAffineFurstenbergSet_zmod_two_fin_two`.

**Literature-linked results**

- *conjecture, close match* — Formulates the open two-dimensional prime-field Furstenberg set exponent conjecture asserting cardinality lower bounds governed by min(s + t, (3/2)s + (1/2)t, s + 1). (1 declaration; Wolff 2003; Mockenhaupt & Tao 2004; Stevens & de Zeeuw 2017)
- *theorem, close match* — Proves continuity and regime piecewise formulas for the 2D Furstenberg index, parameter-equivalence reductions, and quadratic-extension subfield obstructions refuting the prime-field exponent over F_{p²}. (25 declarations; Wolff 2003; Mockenhaupt & Tao 2004; Stevens & de Zeeuw 2017)

**Sources**: [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Wolff 2003](https://doi.org/10.1090/ulect/029/11), *Recent work connected with the Kakeya problem*; [Mockenhaupt & Tao 2004](https://doi.org/10.1215/s0012-7094-04-12112-8), *Restriction and Kakeya phenomena for finite fields*; [Stevens & de Zeeuw 2017](https://doi.org/10.1112/blms.12077), *An improved point-line incidence bound over arbitrary fields*


### Prime-Field Affine Furstenberg Sets and Exceptional Projection Sets

`PaperLib.Combinatorics.FiniteFieldIncidence.FurstenbergSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FiniteFieldIncidence/FurstenbergSet.lean) · 36 public theorems · 3 definitions · 699 lines

This module develops the foundational finite-field theory of discrete $(s, t; n, k; \lambda)$ affine Furstenberg sets and exceptional coset-projection sets over finite division rings $K$ of cardinality $q = |K|$, working on canonical `AffineGrassmannian K k P` and `Grassmannian K m V` carriers:

- **Admissibility (`IsFurstenbergAdmissible`)**: parameter range $1 \le k < n$, $0 \le s \le k$, $0 \le t \le (k + 1)(n - k)$, with exact $(n, k) = (2, 1)$ characterization.
- **Discrete affine Furstenberg sets (`IsAffineFurstenbergSet`)**: point sets $E \subseteq P$ covered by a family $\mathcal{V} \subseteq \mathrm{Gr}^{\mathrm{aff}}_K(k, P)$ with $|\mathcal{V}| \ge \lambda q^t$ and slices $Y(A) \subseteq A$ of cardinality $|Y(A)| \ge \lambda q^s$, equipped with parameter monotonicity (`mono_lam`, `mono_s`, `mono_t`), functorial pushforward along injective affine maps (`image_of_injective`), equivalence invariance (`image_affineEquiv_iff`), full-space existence (`univ`), nonemptiness, single-plane lower bound (`ncard_ge_of_s_nonneg`), and incidence double-counting lower bound (`ncard_ge_incidence`).
- **Exceptional coset-projection sets (`exceptionalProjSet`)**: subspaces $U \in \mathrm{Gr}_K(m, V)$ satisfying $|\pi_U^*(A)| < q^s$, equipped with monotonicity in $s$ and antimonotonicity in $A$, unconditional full-set characterization when $|A| < q^s$ or $q^{\dim_K V - m} < q^s$, and unconditional emptiness when $q^{s + m} \le |A|$.
- **Concrete $\mathbb{F}_2$ witnesses**: positive and negative witnesses on $\mathbb{F}_2^2$.

**Main definitions**

- `PrimeFieldFurstenberg.IsFurstenbergAdmissible`: admissibility of discrete Furstenberg parameters $(s, t; n, k)$.
- `PrimeFieldFurstenberg.IsAffineFurstenbergSet`: discrete $(s, t; k; \lambda)$-affine Furstenberg sets in $P$.
- `PrimeFieldFurstenberg.exceptionalProjSet`: $s$-exceptional set of $m$-dimensional linear coset-projection subspaces for $A \subseteq V$.

**Main results**

- `PrimeFieldFurstenberg.isFurstenbergAdmissible_two_one_iff`: exact planar admissibility characterization $(n, k) = (2, 1)$.
- `PrimeFieldFurstenberg.IsAffineFurstenbergSet.nonempty`, `PrimeFieldFurstenberg.IsAffineFurstenbergSet.one_le_ncard`, `PrimeFieldFurstenberg.IsAffineFurstenbergSet.mono_lam`, `PrimeFieldFurstenberg.IsAffineFurstenbergSet.mono_s`, `PrimeFieldFurstenberg.IsAffineFurstenbergSet.mono_t`, `PrimeFieldFurstenberg.IsAffineFurstenbergSet.mono_st`, `PrimeFieldFurstenberg.IsAffineFurstenbergSet.image_of_injective`, `PrimeFieldFurstenberg.isAffineFurstenbergSet_image_affineEquiv_iff`, `PrimeFieldFurstenberg.isAffineFurstenbergSet_univ`, `PrimeFieldFurstenberg.IsAffineFurstenbergSet.ncard_ge_of_s_nonneg`, `PrimeFieldFurstenberg.IsAffineFurstenbergSet.ncard_ge_incidence`.
- `PrimeFieldFurstenberg.exceptionalProjSet_mono_s`, `PrimeFieldFurstenberg.exceptionalProjSet_antimono_set`, `PrimeFieldFurstenberg.exceptionalProjSet_eq_univ_of_ncard_lt`, `PrimeFieldFurstenberg.exceptionalProjSet_eq_univ_of_codim_lt`, `PrimeFieldFurstenberg.exceptionalProjSet_eq_empty_of_pow_le_ncard`.
- `PrimeFieldFurstenberg.isAffineFurstenbergSet_univ_zmod_two`, `PrimeFieldFurstenberg.not_isAffineFurstenbergSet_singleton_zmod_two`, `PrimeFieldFurstenberg.exceptionalProjSet_univ_zmod_two_eq_univ`, `PrimeFieldFurstenberg.exceptionalProjSet_univ_zmod_two_eq_empty`.

**Literature-linked results**

- *theorem, close match* — Proves Grassmannian cardinality identities, double-counting incidence lower bounds for discrete affine Furstenberg sets, monotonic parameter transfers, and duality with exceptional coset-projection bounds. (36 declarations; Wolff 2003; Mockenhaupt & Tao 2004; Ellenberg, Oberlin & Tao 2009)

**Sources**: [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Wolff 2003](https://doi.org/10.1090/ulect/029/11), *Recent work connected with the Kakeya problem*; [Mockenhaupt & Tao 2004](https://doi.org/10.1215/s0012-7094-04-12112-8), *Restriction and Kakeya phenomena for finite fields*; [Ellenberg, Oberlin & Tao 2009](https://doi.org/10.1112/s0025579309000400), *The Kakeya set and maximal conjectures for algebraic varieties over finite fields*


### Generalized Polynomial Distances, Multiplicities, and Quadratic `L²` Bounds

`PaperLib.Combinatorics.FiniteFieldIncidence.GeneralizedDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FiniteFieldIncidence/GeneralizedDistance.lean) · 32 public theorems · 3 definitions · 848 lines

This module develops weighted degree-`s` generalized distances, bipartite distance sets, and distance-pair multiplicities on `Fin d → F` over rings and finite fields `F`, together with the Cauchy–Schwarz `L²`-to-cardinality reduction, unconditional `s = 2` Gauss-sum `L²` and distance-set bounds, `d = 1` polynomial root bounds for arbitrary `s ≥ 1`, and prime-characteristic sharpness counterexamples at `s = p` over `GaloisField p (2 * n)` under standard Lean axioms.

**Main declarations**

- **Weighted degree-`s` distance, distance set, and multiplicity**:
- `FiniteFieldIncidence.genDist`, `FiniteFieldIncidence.genDist_def`, `FiniteFieldIncidence.genDist_apply`, `FiniteFieldIncidence.genDist_self`, `FiniteFieldIncidence.genDist_zero_weights`, `FiniteFieldIncidence.genDist_fin_zero`, `FiniteFieldIncidence.genDist_add_right`, `FiniteFieldIncidence.genDist_comm_of_even`, `FiniteFieldIncidence.genDist_ones_two_apply`, `FiniteFieldIncidence.genDist_ones_char_apply`.
- `FiniteFieldIncidence.genDistSet`, `FiniteFieldIncidence.genDistSet_def`, `FiniteFieldIncidence.mem_genDistSet_iff`, `FiniteFieldIncidence.genDistSet_mono`, `FiniteFieldIncidence.genDistSet_nonempty`, `FiniteFieldIncidence.genDistSet_comm_of_even`, `FiniteFieldIncidence.card_genDistSet_le_mul`, `FiniteFieldIncidence.card_genDistSet_le_card`.
- `FiniteFieldIncidence.genDistMul`, `FiniteFieldIncidence.genDistMul_def`, `FiniteFieldIncidence.genDistMul_mono`, `FiniteFieldIncidence.genDistMul_eq_zero_of_notMem`, `FiniteFieldIncidence.genDistMul_pos_iff`, `FiniteFieldIncidence.sum_genDistMul_genDistSet_eq_card_mul_card`, `FiniteFieldIncidence.sum_genDistMul_eq_card_mul_card`.
- **Cauchy–Schwarz `L²`-to-cardinality reduction**:
- `FiniteFieldIncidence.card_genDistSet_ge_of_sum_genDistMul_sq_le`.
- **Weighted quadratic (`s = 2`) `L²` energy and distance-set lower bounds**:
- `FiniteFieldIncidence.sum_genDistMul_two_sq_le`, `FiniteFieldIncidence.card_genDistSet_two_ge`.
- **One-dimensional (`d = 1`, `s ≥ 1`) polynomial distance-set lower bound**:
- `FiniteFieldIncidence.card_genDistSet_dim_one_ge`.
- **Characteristic-`p` sharpness counterexamples (`s = p`, `d ≥ 2`)**:
- `FiniteFieldIncidence.exists_char_pow_genDistSet_symmetric_counterexample`, `FiniteFieldIncidence.exists_char_pow_genDistSet_counterexample`.

**Literature-linked results**

- *theorem, close match* — Proves Cauchy-Schwarz L²-to-cardinality reductions, unconditional quadratic Gauss-sum L² bounds, one-dimensional polynomial root bounds, and degeneracy counterexamples when weights vanish. (32 declarations; Hart, Iosevich, Koh & Rudnev 2010; Iosevich & Koh 2008; Chapman, Erdoğan, Hart et al. 2011)

**Sources**: [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Hart, Iosevich, Koh & Rudnev 2010](https://doi.org/10.1090/s0002-9947-2010-05232-8), *Averages over hyperplanes, sum-product theory in vector spaces over finite fields and the Erdős-Falconer distance conjecture*; [Iosevich & Koh 2008](https://doi.org/10.1215/ijm/1248355353), *Extension theorems for the Fourier transform associated with nondegenerate quadratic surfaces in vector spaces over finite fields*; [Chapman, Erdoğan, Hart et al. 2011](https://doi.org/10.1007/s00209-011-0852-4), *Pinned distance sets, k-simplices, Wolff’s exponent in finite fields and sum-product estimates*


### Finite-Field Affine Hyperplane Covers: Jamison's and Bruen's Theorems

`PaperLib.Combinatorics.FiniteFieldIncidence.HyperplaneCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FiniteFieldIncidence/HyperplaneCover.lean) · 32 public theorems · 4 definitions · 957 lines

This module formalizes affine hyperplanes via linear functionals, Taylor-shift vanishing order for multivariate polynomials, and the polynomial-method proofs of Bruen's multiset covering theorem and Jamison's hyperplane covering theorem over finite fields:

1. **Dual linear equations for affine hyperplanes (`AffineSubspace`)**:
- `AffineSubspace.ofDualEq φ b`: the affine subspace `{v : V | φ v = b}` defined by a linear functional `φ : Module.Dual F V` and scalar `b : F` (`⊥` when `φ = 0` and `b ≠ 0`, `⊤` when `φ = 0` and `b = 0`, and nonempty with direction `LinearMap.ker φ` when `φ ≠ 0`).
- Characterization of `PaperLib.AffineSubspace.IsHyperplane` via nonzero linear functionals and unit-RHS normalization when `(0 : V) ∉ H`.
2. **Taylor-shift vanishing multiplicity and polynomial degree bound (`MvPolynomial`)**:
- `MvPolynomial.vanishesWithOrder f v t`: vanishing of all Taylor coefficients of `f` at `v` of total degree `< t`, with closure under `0`, `1`, `+`, `•`, `*`, and `Finset.prod`.
- `MvPolynomial.le_totalDegree_of_vanishesWithOrder`: for a finite field `F` of order `q`, `1 ≤ m`, `1 ≤ t`, and `f : MvPolynomial (Fin m) F` with `eval 0 f ≠ 0` vanishing with order `≥ t` at every nonzero point of `Fin m → F`, `(m + t - 1) * (q - 1) ≤ f.totalDegree`.
3. **Bruen's and Jamison's covering theorems and witnesses (`AffineSubspace`)**:
- `AffineSubspace.bruen_multiset_hyperplane_cover`: any multiset `ℋ` of affine hyperplanes avoiding `0` in a finite-dimensional space `V` (`1 ≤ finrank F V`) over a finite field `F` that covers every `v ≠ 0` at least `t ≥ 1` times satisfies `(finrank F V + t - 1) * (Nat.card F - 1) ≤ ℋ.card`.
- `AffineSubspace.jamison_finset_hyperplane_cover` and `AffineSubspace.jamison_finset_hyperplane_cover_eq`: Jamison's bound `finrank F V * (Nat.card F - 1) ≤ ℋ.card` for finite sets of hyperplanes covering `Set.univ \ {0}`.
- Tightness and hypothesis-sharpness witnesses on `Fin 2 → ZMod 3` and `Fin 0 → ZMod 3`.

**Main declarations**

- `AffineSubspace.ofDualEq`, `AffineSubspace.isHyperplane_ofDualEq`, `AffineSubspace.isHyperplane_iff_exists_ofDualEq`, `AffineSubspace.isHyperplane_and_zero_notMem_iff_exists_ofDualEq_one`.
- `MvPolynomial.vanishesWithOrder`, `MvPolynomial.vanishesWithOrder_finset_prod`, `MvPolynomial.le_totalDegree_of_vanishesWithOrder`.
- `AffineSubspace.bruen_multiset_hyperplane_cover`, `AffineSubspace.jamison_finset_hyperplane_cover`, `AffineSubspace.jamison_finset_hyperplane_cover_eq`.
- `AffineSubspace.bruen_tight_witness_zmod3`, `AffineSubspace.bruen_sharp_finrank_zero_zmod3`, `AffineSubspace.jamison_sharp_zero_mem_zmod3`.

**Literature-linked results**

- *theorem, exact match* — Proves polynomial vanishing-order bounds under hyperplane restrictions together with Bruen's multiset affine hyperplane covering theorem and Jamison's sharp (|F| - 1) d + 1 covering bound. (32 declarations; Jamison 1977; Bruen 1992; Dvir, Kopparty, Saraf & Sudan 2013)

**Sources**: [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Jamison 1977](https://doi.org/10.1016/0097-3165(77)90001-2), *Covering finite fields with cosets of subspaces*; [Bruen 1992](https://doi.org/10.1016/0097-3165(92)90035-s), *Polynomial multiplicities over finite fields and intersection sets*; [Dvir, Kopparty, Saraf & Sudan 2013](https://doi.org/10.1137/100783704), *Extensions to the Method of Multiplicities, with Applications to Kakeya Sets and Mergers*


### Planar Finite-Field Isosceles Triples, Perpendicular Bisectors, and Isotropic Blowup

`PaperLib.Combinatorics.FiniteFieldIncidence.IsoscelesTriples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FiniteFieldIncidence/IsoscelesTriples.lean) · 33 public theorems · 5 definitions · 866 lines

Flags: 1 formalization caveat

This module develops planar squared Euclidean distances, zero-distance circle bounds, perpendicular bisectors, Vinh's incidence bound for nonzero-distance isosceles triples, and an unconditional isotropic-line blowup counterexample for unrestricted isosceles triples over prime fields under standard Lean axioms:

1. **Planar squared distance and isosceles triple sets (`F × F`)**: `planarDistSq x y := (x.1 - y.1) ^ 2 + (x.2 - y.2) ^ 2` agrees with `dotProd2 (x - y) (x - y)` and `PlanarDistance.planarNormSq (x - y)`. For a finite point set `Z ⊆ F × F`, `isoscelesTriples Z` counts ordered triples `(a, b, c) ∈ Z ×ˢ Z ×ˢ Z` with `planarDistSq a b = planarDistSq a c`, while `nonzeroIsoscelesTriples Z` additionally requires `planarDistSq a b ≠ 0`. When `-1` is not a square in a field `F`, zero-distance pairs collapse to the diagonal `a = b = c`, so `(isoscelesTriples Z).card = (nonzeroIsoscelesTriples Z).card + Z.card`.
2. **Zero-distance circle cardinality bound (arbitrary finite fields, including characteristic 2)**: for every `x : F × F` over any finite field `F`, the canonical zero-radius planar circle `PlanarDistance.planarCircleAt x 0` has cardinality at most `2 * Fintype.card F` (`card_planarCircleAt_zero_le`, `card_filter_planarDistSq_eq_zero_le`).
3. **Vinh perpendicular-bisector bound for nonzero isosceles triples (`ringChar F ≠ 2`)**: for `b ≠ c` in a field `F` with `ringChar F ≠ 2`, `perpBisector b c : AffineLine F` satisfies `AffineLine.mem a (perpBisector b c) ↔ planarDistSq a b = planarDistSq a c` and is injective in `c` when `planarDistSq b c ≠ 0`. Combining reflection uniqueness with Cauchy–Schwarz and the line-discrepancy variance bound `sum_lineDiscrepancy_sq_le` yields `((nonzeroIsoscelesTriples Z).card : ℝ) ≤ |Z| ^ 2 + |Z| ^ 3 / |F| + |F| ^ (1 / 2) * |Z| ^ 2` (`card_nonzeroIsoscelesTriples_le_vinh`).
4. **Isotropic-line sharpness counterexample (`p ≡ 1 (mod 4)`)**: infinitely many primes `p` satisfy `IsSquare (-1 : ZMod p)` (`exists_prime_gt_and_isSquare_neg_one`). Over any finite commutative ring with `i * i = -1`, a union `isotropicLineUnion i B` of `|B|` parallel isotropic lines has size `|B| * |F|` and at least `|B| * |F| ^ 3` ordered isosceles triples (`card_isoscelesTriples_isotropicLineUnion_ge`), refuting any universal constant bound of the form `C * (|Z| ^ 3 / p + p ^ (2 / 3) * |Z| ^ (5 / 3) + p ^ (1 / 4) * |Z| ^ 2)` on unrestricted `isoscelesTriples Z` (`not_exists_const_isoscelesTriples_bound`).

**Main declarations**

- `FiniteFieldIncidence.planarDistSq`, `FiniteFieldIncidence.planarDistSq_eq_dotProd2_sub`, `FiniteFieldIncidence.planarDistSq_eq_planarNormSq_sub`, `FiniteFieldIncidence.planarDistSq_eq_zero_iff_of_not_isSquare_neg_one`.
- `FiniteFieldIncidence.isoscelesTriples`, `FiniteFieldIncidence.nonzeroIsoscelesTriples`, `FiniteFieldIncidence.isoscelesTriples_eq_insert_diag_of_not_isSquare_neg_one`, `FiniteFieldIncidence.card_isoscelesTriples_of_not_isSquare_neg_one`.
- `FiniteFieldIncidence.card_planarCircleAt_zero_le`, `FiniteFieldIncidence.card_filter_planarDistSq_eq_zero_le`.
- `FiniteFieldIncidence.perpBisector`, `FiniteFieldIncidence.mem_perpBisector_iff`, `FiniteFieldIncidence.perpBisector_inj_right`, `FiniteFieldIncidence.card_nonzeroIsoscelesTriples_le_vinh`.
- `FiniteFieldIncidence.exists_prime_gt_and_isSquare_neg_one`, `FiniteFieldIncidence.isotropicLineUnion`, `FiniteFieldIncidence.card_isoscelesTriples_isotropicLineUnion_ge`, `FiniteFieldIncidence.not_exists_const_isoscelesTriples_bound`.
- `FiniteFieldIncidence.witness_zmod3_nonzeroIsoscelesTriples`, `FiniteFieldIncidence.witness_zmod5_isotropicLineUnion`.

**Literature-linked results**

- *theorem, close match* — Proves zero-distance circle bounds, perpendicular-bisector incidence characterizations, planar point-line incidence bounds for nonzero-distance isosceles triples, and unconditional isotropic-line blowup counterexamples when p ≡ 1 (mod 4). (33 declarations; Murphy, Petridis, Pham et al. 2022; Chapman, Erdoğan, Hart et al. 2011; Hart, Iosevich, Koh & Rudnev 2010)

**Sources**: [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Murphy, Petridis, Pham et al. 2022](https://doi.org/10.1112/jlms.12524), *On the pinned distances problem in positive characteristic*; [Chapman, Erdoğan, Hart et al. 2011](https://doi.org/10.1007/s00209-011-0852-4), *Pinned distance sets, k-simplices, Wolff’s exponent in finite fields and sum-product estimates*; [Hart, Iosevich, Koh & Rudnev 2010](https://doi.org/10.1090/s0002-9947-2010-05232-8), *Averages over hyperplanes, sum-product theory in vector spaces over finite fields and the Erdős-Falconer distance conjecture*


### Hasse-Derivative Line Restrictions, Degree Filtration, and Discrete Kakeya Bound

`PaperLib.Combinatorics.FiniteFieldIncidence.Kakeya.HasseFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FiniteFieldIncidence/Kakeya/HasseFiltration.lean) · 6 public theorems · 3 definitions · 834 lines

This module connects point-wise multivariate Hasse-derivative vanishing conditions on `Fin d → F` to projective direction-jet vanishing via affine-line restrictions and degree filtration, completing the algebraic core of the Ellenberg–Oberlin–Tao finite-field Kakeya maximal theorem:

1. **Affine-line Hasse-jet transfer** (`eval_hasseDeriv_homogeneousComponent_eq_zero_of_line`): if a polynomial `P` of total degree `≤ m` vanishes at each point `p + t • v` of an affine line to Hasse order `w (p + t • v)`, then its top homogeneous component `homogeneousComponent m P` satisfies `(hasseDeriv β (homogeneousComponent m P))(v) = 0` whenever `m + Nat.card F * β.degree < ∑ t, w (p + t • v)`.
2. **Projective chart dehomogenization** (`chartDehom`, `chartDehom_hasseDeriv`): evaluating coordinate `Xᵢ = 1` commutes with Hasse derivatives supported on the remaining `n` variables and embeds `homogeneousSubmodule (Fin (n + 1)) F m` injectively into `restrictTotalDegree (Fin n) F m` of equal `F`-dimension.
3. **Degree-filtration rank-nullity inequality** (`sumHasseJetCodim_chart_le_sum_choose`): filtering the kernel of the point-jet map on `restrictTotalDegree (Fin (n + 1)) F M` by total degree bounds `sumHasseJetCodim N Bᵢ` above by `∑ x, (w x + n).choose (n + 1)`.
4. **Integer-weight finite-field Kakeya maximal inequality** (`sum_pow_line_sum_nat_le`): combining `sumHasseJetCodim_chart_le_sum_choose` with `sum_pow_sub_le_sumHasseJetCodim` across all `d` standard projective charts yields `∑ ω, (∑ t : F, g (p ω + t • ω.rep)) ^ d ≤ d * 8 ^ d * |F| ^ (d - 1) * ∑ x, (g x) ^ d`.

**Main declarations**

- `FiniteFieldIncidence.eval_hasseDeriv_homogeneousComponent_eq_zero_of_line`: affine-line root-multiplicity transfer to homogeneous Hasse derivatives.
- `FiniteFieldIncidence.chartDehom`, `FiniteFieldIncidence.chartDehom_def`, `FiniteFieldIncidence.eval_chartDehom`, `FiniteFieldIncidence.chartDehom_hasseDeriv`: standard-chart dehomogenization and commutation with Hasse derivatives.
- `FiniteFieldIncidence.sumHasseJetCodim_chart_le_sum_choose`: degree-filtration rank-nullity upper bound on `sumHasseJetCodim`.
- `FiniteFieldIncidence.sum_pow_line_sum_nat_le`: exact `ℕ`-valued `ℓ^d` Kakeya maximal bound over arbitrary finite fields.

**Literature-linked results**

- *theorem, exact match* — Proves affine-line Hasse-derivative jet transfer, homogeneous degree-filtration vanishing criteria, and the multiplicity-method algebraic core of the discrete Kakeya bound. (6 declarations; Dvir, Kopparty, Saraf & Sudan 2013; Ellenberg, Oberlin & Tao 2009)

**Sources**: [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Dvir, Kopparty, Saraf & Sudan 2013](https://doi.org/10.1137/100783704), *Extensions to the Method of Multiplicities, with Applications to Kakeya Sets and Mergers*; [Ellenberg, Oberlin & Tao 2009](https://doi.org/10.1112/s0025579309000400), *The Kakeya set and maximal conjectures for algebraic varieties over finite fields*


### Codimension of Bounded-Degree Hasse-Jet Vanishing Subspaces over Finite Fields

`PaperLib.Combinatorics.FiniteFieldIncidence.Kakeya.JetCodimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FiniteFieldIncidence/Kakeya/JetCodimension.lean) · 14 public theorems · 7 definitions · 914 lines

Flags: 1 formalization caveat

Given a finite field `F` of cardinality `q = Nat.card F`, a number of variables `n : ℕ`, a degree bound `m : ℕ`, and a point-budget function `B : (Fin n → F) → ℕ`, this module studies the `F`-linear subspace `FiniteFieldIncidence.boundedHasseJetSubmodule m B` of `MvPolynomial.restrictTotalDegree (Fin n) F m` cut out by the vanishing of all Hasse derivatives `(MvPolynomial.hasseDeriv γ Q)(y) = 0` of order `γ` satisfying `m + q * γ.degree < B y`.

**Main declarations**

- `FiniteFieldIncidence.boundedHasseJetSubmodule`, `FiniteFieldIncidence.boundedHasseJetSubmodule_def`, `FiniteFieldIncidence.mem_boundedHasseJetSubmodule_iff`: bounded-degree Hasse-jet vanishing submodule.
- `FiniteFieldIncidence.hasseJetCodim`, `FiniteFieldIncidence.hasseJetCodim_def`, `FiniteFieldIncidence.hasseJetCodim_mono`, `FiniteFieldIncidence.hasseJetCodim_eq_zero_of_le`, `FiniteFieldIncidence.hasseJetCodim_zero_vars_eq_one`: codimension in `MvPolynomial.restrictTotalDegree (Fin n) F m` and basic properties.
- `FiniteFieldIncidence.peelJetBudget`, `FiniteFieldIncidence.peelJetBudget_def`, `FiniteFieldIncidence.hasseJetCodim_succ_zero_ge`, `FiniteFieldIncidence.hasseJetCodim_succ_ge`: hyperplane-slicing codimension recurrence.
- `FiniteFieldIncidence.sumHasseJetCodim`, `FiniteFieldIncidence.sumHasseJetCodim_def`, `FiniteFieldIncidence.sumHasseJetCodim_mono`, `FiniteFieldIncidence.sumHasseJetCodim_succ_ge_step`, `FiniteFieldIncidence.sumHasseJetCodim_succ_ge_sum_univ`: degree-summed codimension and full-field hyperplane cycle.
- `FiniteFieldIncidence.sum_pow_sub_le_sumHasseJetCodim`: inductive `(n + 1)`-st power lower bound for `sumHasseJetCodim`.

**Literature-linked results**

- *theorem, exact match* — Proves one-step hyperplane-slicing exactness and inductive codimension lower bounds for bounded-degree multivariate polynomials with prescribed Hasse-jet vanishing budgets. (14 declarations; Dvir, Kopparty, Saraf & Sudan 2013; Ellenberg, Oberlin & Tao 2009)

**Sources**: [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Dvir, Kopparty, Saraf & Sudan 2013](https://doi.org/10.1137/100783704), *Extensions to the Method of Multiplicities, with Applications to Kakeya Sets and Mergers*; [Ellenberg, Oberlin & Tao 2009](https://doi.org/10.1112/s0025579309000400), *The Kakeya set and maximal conjectures for algebraic varieties over finite fields*


### Finite Field Kakeya Maximal Operator, Planar $L^2$ Bound, and Ellenberg–Oberlin–Tao Theorem

`PaperLib.Combinatorics.FiniteFieldIncidence.KakeyaMaximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FiniteFieldIncidence/KakeyaMaximal.lean) · 21 public theorems · 3 definitions · 851 lines

This module defines affine lines in `Fin d → F` indexed by projective directions `Projectivization F (Fin d → F)` over a finite field `F`, defines the discrete Kakeya maximal operator `FiniteFieldIncidence.kakeyaMaximal`, develops its basic API, and proves unconditionally under standard Lean axioms:

- the `d = 1` bound (`kakeyaMaximal_one_bound`),
- the planar `d = 2` $\ell^2$ bound via $T T^* = (q - 1) I + J$ (`planar_kakeyaMaximal_l2_bound`),
- the exponent-sharpness counterexample refuting any exponent strictly smaller than `(d - 1) / d` (`not_exists_const_kakeyaMaximal_lt_exponent`), and
- the general-dimension Ellenberg–Oberlin–Tao (2010) Kakeya maximal inequality (`ellenberg_oberlin_tao_kakeya_maximal`) together with its Kakeya-set cardinality corollary (`exists_const_card_kakeyaSet_ge`).

**Main declarations**

- `FiniteFieldIncidence.vecAffineLine`, `FiniteFieldIncidence.vecAffineLine_def`, `FiniteFieldIncidence.mem_vecAffineLine_iff`, `FiniteFieldIncidence.card_vecAffineLine`, `FiniteFieldIncidence.vecAffineLine_smul_unit`: affine lines in `Fin d → F` and their basic API.
- `FiniteFieldIncidence.vecAffineLineOfDir`, `FiniteFieldIncidence.vecAffineLineOfDir_def`, `FiniteFieldIncidence.vecAffineLineOfDir_mk`, `FiniteFieldIncidence.card_vecAffineLineOfDir`, `FiniteFieldIncidence.card_inter_vecAffineLineOfDir_le_one`: direction-indexed affine lines and the intersection bound for distinct projective directions.
- `FiniteFieldIncidence.kakeyaMaximal`, `FiniteFieldIncidence.kakeyaMaximal_def`, `FiniteFieldIncidence.kakeyaMaximal_nonneg`, `FiniteFieldIncidence.kakeyaMaximal_abs`, `FiniteFieldIncidence.sum_vecAffineLineOfDir_le_kakeyaMaximal`, `FiniteFieldIncidence.exists_vecAffineLineOfDir_eq_kakeyaMaximal`, `FiniteFieldIncidence.kakeyaMaximal_le_sum`, `FiniteFieldIncidence.kakeyaMaximal_le_card_mul_sup`, `FiniteFieldIncidence.kakeyaMaximal_delta_zero`: finite-field Kakeya maximal operator and API.
- `FiniteFieldIncidence.kakeyaMaximal_one_bound`: unconditional `d = 1` bound under standard Lean axioms.
- `FiniteFieldIncidence.planar_kakeyaMaximal_l2_bound`: unconditional planar `d = 2` $\ell^2$ bound (`‖M f‖_2 ≤ √2 |F|^(1/2) ‖f‖_2`) under standard Lean axioms.
- `FiniteFieldIncidence.not_exists_const_kakeyaMaximal_lt_exponent`: unconditional sharpness counterexample for any exponent `α < (d - 1) / d` under standard Lean axioms.
- `FiniteFieldIncidence.ellenberg_oberlin_tao_kakeya_maximal`: Kakeya maximal inequality of Ellenberg, Oberlin, and Tao (*Mathematika* 56 (2010), no. 1, 1–25, Theorem 1.3), proved under standard Lean axioms.
- `FiniteFieldIncidence.exists_const_card_kakeyaSet_ge`: Kakeya-set cardinality lower bound deduced from `FiniteFieldIncidence.ellenberg_oberlin_tao_kakeya_maximal` under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Proves the one-dimensional bound, sharp planar L² Kakeya maximal estimate, and the Ellenberg-Oberlin-Tao d-dimensional discrete Kakeya maximal theorem over finite fields. (21 declarations; Ellenberg, Oberlin & Tao 2009; Dvir, Kopparty, Saraf & Sudan 2013; Mockenhaupt & Tao 2004)

**Sources**: [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Ellenberg, Oberlin & Tao 2009](https://doi.org/10.1112/s0025579309000400), *The Kakeya set and maximal conjectures for algebraic varieties over finite fields*; [Dvir, Kopparty, Saraf & Sudan 2013](https://doi.org/10.1137/100783704), *Extensions to the Method of Multiplicities, with Applications to Kakeya Sets and Mergers*; [Mockenhaupt & Tao 2004](https://doi.org/10.1215/s0012-7094-04-12112-8), *Restriction and Kakeya phenomena for finite fields*


### Lund–Pham–Vinh Direction-Sensitive Incidence Bound over Prime Fields

`PaperLib.Combinatorics.FiniteFieldIncidence.LundPhamVinh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FiniteFieldIncidence/LundPhamVinh.lean) · 2 public theorems · 2 definitions · 490 lines

Unconditional (under standard Lean axioms) direction-sensitive point–line incidence bound over `ZMod p` (Lund–Pham–Vinh, Theorem 1.5), proved from the symmetric Stevens–de Zeeuw Cartesian product incidence bound (`FiniteFieldIncidence.exists_const_pointLineIncidences_product_le_zmod_symm`), together with a concrete prime-field witness on `ZMod 3`.

**Main declarations**

- `FiniteFieldIncidence.exists_const_pointLineIncidences_le_lundPhamVinh`
- `FiniteFieldIncidence.witness_zmod3_lundPhamVinh`

**Literature-linked results**

- *theorem, close match* — Proves the direction-sensitive prime-field point-line incidence bound from the symmetric Stevens-de Zeeuw Cartesian product incidence theorem together with a concrete witness on ZMod 3. (2 declarations; Stevens & de Zeeuw 2017; Bourgain, Katz & Tao 2004; Murphy, Petridis, Pham et al. 2022)

**Sources**: [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Stevens & de Zeeuw 2017](https://doi.org/10.1112/blms.12077), *An improved point-line incidence bound over arbitrary fields*; [Bourgain, Katz & Tao 2004](https://doi.org/10.1007/s00039-004-0451-1), *A sum-product estimate in finite fields, and applications*; [Murphy, Petridis, Pham et al. 2022](https://doi.org/10.1112/jlms.12524), *On the pinned distances problem in positive characteristic*


### Vinh's Generalized Polynomial Distance-Set Theorem over Finite Fields

`PaperLib.Combinatorics.FiniteFieldIncidence.PolynomialDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FiniteFieldIncidence/PolynomialDistance.lean) · 5 public theorems · 1 definitions · 538 lines

This module establishes L. A. Vinh's generalized polynomial distance-set lower bound over finite fields for arbitrary degree `2 ≤ s` coprime to the field characteristic (`(s : F) ≠ 0`), together with the Bombieri–Weil binomial character-sum estimate on rational function fields that drives the Fourier–Plancherel `L²` multiplicity bound, the degree-one hyperplane counterexample showing sharpness of `2 ≤ s`, and a concrete finite-field witness at `s = 3` over `ZMod 5`, all under standard Lean axioms.

**Main declarations**

- **Univariate binomial character-sum bound**:
- `FiniteFieldIncidence.norm_sum_addChar_binomial_le`: for `2 ≤ s` with `(s : F) ≠ 0`, nonzero leading coefficient `c ≠ 0`, linear coefficient `b : F`, and nontrivial additive character `ψ ≠ 1`, `‖∑ u : F, ψ (c * u ^ s + b * u)‖ ≤ (s - 1) * √|F|`.
- **Weighted degree-`s` `L²` multiplicity and distance-set bounds**:
- `FiniteFieldIncidence.sum_genDistMul_sq_le`: Fourier–Plancherel `L²` multiplicity bound `∑ t, genDistMul(t)^2 ≤ |X|^2 |Y|^2 / |F| + (s - 1)^(2 d) |F|^d |X| |Y|`.
- `FiniteFieldIncidence.vinh_card_genDistSet_ge`: Vinh's generalized polynomial distance-set bound `(C / (C + (s - 1)^(2 d))) |F| ≤ |genDistSet a s X Y|` whenever `C |F|^(d + 1) ≤ |X| |Y|`.
- **Sharpness at `s = 1` and concrete cubic witness**:
- `FiniteFieldIncidence.exists_deg_one_genDistSet_singleton_counterexample`: zero-sum hyperplane `H ⊆ Fin 3 → F` of size `|F|^2` whose unweighted degree-`1` distance set is `{0}`.
- `FiniteFieldIncidence.witness_zmod5_cubic_genDistSet`: concrete proper subset of `Fin 2 → ZMod 5` witnessing Vinh's cubic bound (`s = 3`, `d = 2`).

**Literature-linked results**

- *theorem, close match* — Proves Bombieri-Weil binomial character-sum bounds, Fourier-Plancherel L² multiplicity estimates, and generalized degree-s polynomial distance-set lower bounds over finite fields when char(F) ∤ s. (5 declarations; Hart, Iosevich, Koh & Rudnev 2010; Iosevich & Koh 2008; Bourgain, Katz & Tao 2004)

**Sources**: [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Hart, Iosevich, Koh & Rudnev 2010](https://doi.org/10.1090/s0002-9947-2010-05232-8), *Averages over hyperplanes, sum-product theory in vector spaces over finite fields and the Erdős-Falconer distance conjecture*; [Iosevich & Koh 2008](https://doi.org/10.1215/ijm/1248355353), *Extension theorems for the Fourier transform associated with nondegenerate quadratic surfaces in vector spaces over finite fields*; [Bourgain, Katz & Tao 2004](https://doi.org/10.1007/s00039-004-0451-1), *A sum-product estimate in finite fields, and applications*


### Prime-Field Planar Rectangle Bounds

`PaperLib.Combinatorics.FiniteFieldIncidence.PrimeRectangles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FiniteFieldIncidence/PrimeRectangles.lean) · 4 public theorems · 14 definitions · 1,451 lines

Unconditional upper bounds on the number of ordered rectangles in planar point sets over prime fields `ZMod p` where `-1` is not a square (`p ≡ 3 (mod 4)`): the sharp `41 / 17` exponent bound `R(A) ≤ C_ε * |A| ^ (41 / 17 + ε)` for `|A| ≤ p ^ (41 / 34)` and the log-free `99 / 41` bound (and its `+ ε` corollary) on `|A| ≤ p ^ (26 / 21)`.

**Main declarations**

- `FiniteFieldIncidence.exists_const_rectangleCount_le_rpow_41_17`
- `FiniteFieldIncidence.exists_const_rectangleCount_le_rpow_99_41`
- `FiniteFieldIncidence.exists_const_rectangleCount_le_rpow_99_41_add`

**Literature-linked results**

- *theorem, close match* — Proves the 41/17 and log-free 99/41 upper bounds on ordered rectangles in planar point sets over ZMod p when -1 is a nonsquare, together with a concrete ZMod 3 witness. (4 declarations; Stevens & de Zeeuw 2017; Murphy, Petridis, Pham et al. 2022; Bourgain, Katz & Tao 2004)

**Sources**: [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Stevens & de Zeeuw 2017](https://doi.org/10.1112/blms.12077), *An improved point-line incidence bound over arbitrary fields*; [Murphy, Petridis, Pham et al. 2022](https://doi.org/10.1112/jlms.12524), *On the pinned distances problem in positive characteristic*; [Bourgain, Katz & Tao 2004](https://doi.org/10.1007/s00039-004-0451-1), *A sum-product estimate in finite fields, and applications*


### Modular Line-Intersection Point Sets in Finite Projective Planes

`PaperLib.Combinatorics.FiniteFieldIncidence.ProjectiveLineResidue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FiniteFieldIncidence/ProjectiveLineResidue.lean) · 33 public theorems · 6 definitions · 1,201 lines

This module develops the theory of point sets in the finite projective plane `ℙ F (Fin 3 → F)` whose intersections with all projective lines lie in a prescribed set of residue classes modulo `p`, together with projective orthogonality counts over field extensions, the associated `0`–`1` incidence Gram matrix, a general field-extension blowup construction, finite field extension existence, and an affine permutation orbit lemma in `ZMod p`.

**Main declarations**

- `FiniteFieldIncidence.HasLineInterMod`: predicate asserting that every projective line in `ℙ F (Fin 3 → F)` meets `S` in a cardinality whose reduction modulo `p` lies in `I`.
- `FiniteFieldIncidence.hasLineInterMod_iff`, `FiniteFieldIncidence.hasLineInterMod_empty`, `FiniteFieldIncidence.HasLineInterMod.mono`, `FiniteFieldIncidence.hasLineInterMod_image_projectivizationMap_iff`, `FiniteFieldIncidence.ncard_projectivization_of_finrank_two`, `FiniteFieldIncidence.natCard_projectivization_fin_three`, `FiniteFieldIncidence.ncard_inter_projectivization_le_one_of_finrank_le_one`, `FiniteFieldIncidence.HasLineInterMod.inter_subspace_ncard_mem`: core API and subspace intersection counts.
- `FiniteFieldIncidence.extOrthoSubmodule`, `FiniteFieldIncidence.ncard_extOrtho_eq_of_eq_zero`, `FiniteFieldIncidence.ncard_extOrtho_mem_of_ne_zero`, `FiniteFieldIncidence.projIncidenceMatrix`, `FiniteFieldIncidence.projIncidenceMatrix_mul_transpose_apply`, `FiniteFieldIncidence.projIncidenceMatrix_mul_transpose_diag`, `FiniteFieldIncidence.projIncidenceMatrix_mul_transpose_offDiag_mem`: orthogonality counts over field extensions and the `0`–`1` projective incidence Gram matrix.
- `FiniteFieldIncidence.exists_blowup_hasLineInterMod`: field-extension blowup replacing each point of `S ⊆ ℙ F (Fin 3 → F)` by `|F|^k` points on a line through a generic point `V` over an extension `K / F` of degree at least `k + 3`, optionally adjoining `V`.
- `FiniteFieldIncidence.exists_finite_extension_card`: existence of a degree-`m` finite field extension of any finite field `F` in the same universe.
- `FiniteFieldIncidence.affineOrbitStep`, `FiniteFieldIncidence.affineOrbitEval`, `FiniteFieldIncidence.eq_univ_of_closed_mul_and_affine`, `FiniteFieldIncidence.exists_affineOrbitSteps_length_le`: affine permutation orbit transitivity and minimal-length path bound in `ZMod p`.
- `FiniteFieldIncidence.hasLineInterMod_univ_zmod_two`, `FiniteFieldIncidence.not_hasLineInterMod_univ_zmod_two`, `FiniteFieldIncidence.exists_blowup_zmod_two_galoisField`: nontrivial positive, negative, and blowup witnesses on `ZMod 2` and `GaloisField 2 4`.

**Literature-linked results**

- *theorem, close match* — Proves incidence Gram-matrix rank bounds, modular residue-class cardinality constraints, and field-extension blowup constructions for projective plane point sets. (33 declarations; Calderbank & Kantor 1986; Bruen 1992; Jamison 1977)

**Sources**: [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Mullen & Panario 2013](https://doi.org/10.1201/b15006), *Handbook of Finite Fields*; [Calderbank & Kantor 1986](https://doi.org/10.1112/blms/18.2.97), *The Geometry of Two-Weight Codes*; [Bruen 1992](https://doi.org/10.1016/0097-3165(92)90035-s), *Polynomial multiplicities over finite fields and intersection sets*; [Jamison 1977](https://doi.org/10.1016/0097-3165(77)90001-2), *Covering finite fields with cosets of subspaces*


### Stevens–de Zeeuw Incidence Bounds over Prime Fields

`PaperLib.Combinatorics.FiniteFieldIncidence.StevensDeZeeuw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FiniteFieldIncidence/StevensDeZeeuw.lean) · 4 public theorems · 9 definitions · 1,253 lines

Unconditional (under standard Lean axioms) point–line incidence theorems over `ZMod p`, proved from Rudnev's three-dimensional point–plane incidence theorem (`Projectivization.rudnevPointPlaneMegatheorem`): the Cartesian product point–line incidence bound (ordered and symmetric forms), the rich-line cardinality bound, and a concrete prime-field witness on `ZMod 3`.

**Main declarations**

- `FiniteFieldIncidence.exists_const_pointLineIncidences_product_le_zmod`
- `FiniteFieldIncidence.exists_const_pointLineIncidences_product_le_zmod_symm`
- `FiniteFieldIncidence.exists_const_card_richLines_le_stevensDeZeeuw`
- `FiniteFieldIncidence.witness_zmod3_stevensDeZeeuw`

**Literature-linked results**

- *theorem, exact match* — Proves the ordered and symmetric Stevens-de Zeeuw Cartesian product point-line incidence bounds and rich-line cardinality bound over ZMod p from Rudnev's point-plane theorem, with a ZMod 3 witness. (4 declarations; Stevens & de Zeeuw 2017; Bourgain, Katz & Tao 2004)

**Sources**: [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Stevens & de Zeeuw 2017](https://doi.org/10.1112/blms.12077), *An improved point-line incidence bound over arbitrary fields*; [Bourgain, Katz & Tao 2004](https://doi.org/10.1007/s00039-004-0451-1), *A sum-product estimate in finite fields, and applications*


