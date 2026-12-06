# Linear Set

Area `PaperLib.LinearAlgebra.LinearSet` of DeepMind's PaperLib: 21 modules, 609 public theorems, 129 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineDirectionLine` | 13 | Affine Direction Line Property and the Prime Four-Space Conjecture |
| `AffineRedeiPolynomial` | 15 | Bivariate Rédei Polynomials for Affine Blocking Sets over Finite Fields |
| `AffineSliceCount` | 26 | Affine Coset Counting, Complement Graph Slices, and Bose–Burton Hyperplane Bounds |
| `AffineSpaceGlue` | 15 | Affine Space Glue, Multivariate Redei Polynomials, and Secant Multiplicity Bridges |
| `BaerInvolution` | 48 | Semilinear Involutions, Baer Fixed Subgeometries, and Segre–Lunardon Spreads |
| `Basic` | 58 | Linear Sets, Point Weights, Subgeometries, and Maximum Field of Linearity |
| `BlockingSet` | 47 | Projective Counting, Blocking Sets, Bose–Burton Bound, and Spanning Tangent Lines |
| `CyclicSpread` | 75 | Lunardon's Cyclic Frobenius-Shift Representation, Galois Descent, and Desarguesian Spreads |
| `Evasive` | 57 | $(a, b)$-Evasive Subspaces, $h$-Scattered Subspaces, and Field Reduction |
| `MinimumSize` | 18 | Minimum Size of Linear Sets and Projective-Line Function-Graph Representations |
| `PlanarBlockingSet` | 20 | Essential Points, Minimal Blocking Sets, Brouwer–Schrijver Bound, and Szőnyi's Theorem |
| `ProjectiveLine` | 37 | Linear Sets on the Projective Line: Maximum Field of Linearity and Rank Uniqueness |
| `Scattered` | 28 | Scattered Linear Sets and the Blokhuis–Lavrauw Rank Bound |
| `ScatteredPlane` | 11 | Scattered Planes, $(2, 3)$-Evasive Four-Spaces, and Rank-$(m + 2)$ Subspaces |
| `SegreGrassmann` | 35 | Multilinear Segre–Grassmann Minor Systems and Bounded-Degree Vanishing |
| `SmallBlockingModulo` | 5 | Szőnyi's Modulo-`p` Theorem and Interval Bounds for Small Minimal Planar Blocking Sets |
| `StormeSziklai` | 21 | Storme–Sziklai Rédei-Type Direction Theorem in Higher-Dimensional Affine Spaces |
| `SubfieldSetSlice` | 13 | Subfield-Linearity of Affine Point Sets via One-Dimensional Slice Reduction |
| `TraceDuality` | 30 | Polverino's Trace-Sesquilinear Duality for Linear Sets |
| `WeightRedeiProj` | 12 | Prime-Characteristic Line Multiplicity Under the Storme–Sziklai Direction Bound |
| `WeightRedeiStep` | 25 | Planar Rédei Slices and Hyperplane Pencils for Affine Direction Sets |

### Affine Direction Line Property and the Prime Four-Space Conjecture

`PaperLib.LinearAlgebra.LinearSet.AffineDirectionLine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearSet/AffineDirectionLine.lean) · 13 public theorems · 2 definitions · 361 lines

This module develops invariance properties of `Projectivization.affineDirectionSet`, formulates the direction-line property `Projectivization.HasDirectionLineProperty` for point sets of size $|F|^2$ in an $F$-vector space $V$, states the open prime four-space direction-line conjecture `Projectivization.PrimeFourSpaceDirectionLineConjecture`, and proves unconditional base cases and cardinality sharpness under standard Lean axioms.

**Main declarations**

- `Projectivization.affineDirectionSet_image_add_left`, `Projectivization.affineDirectionSet_image_semilinearEquiv`, `Projectivization.affineDirectionSet_image_linearEquiv`
- `Projectivization.HasDirectionLineProperty`, `Projectivization.HasDirectionLineProperty.semilinearEquiv`, `Projectivization.hasDirectionLineProperty_semilinearEquiv_iff`
- `Projectivization.PrimeFourSpaceDirectionLineConjecture`, `Projectivization.PrimeFourSpaceDirectionLineConjecture.hasDirectionLineProperty`
- `Projectivization.hasDirectionLineProperty_of_finrank_eq_two`, `Projectivization.hasDirectionLineProperty_zmod_two_fin_four`, `Projectivization.exists_ncard_two_not_line_subset_affineDirectionSet_zmod_two`

**Sources**: [Storme & Sziklai 2001](https://doi.org/10.1023/a:1012724219499), *Linear Point Sets and Rédei Type k-blocking Sets in PG(n, q)*; [Ball 2007](https://doi.org/10.1007/s10623-007-9108-z), *On the graph of a function in many variables over a finite field*; [Gács, Szőnyi & Lovász 2008](https://doi.org/10.2140/iig.2008.6.189), *Directions in AG(2,p2)*; [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*


### Bivariate Rédei Polynomials for Affine Blocking Sets over Finite Fields

`PaperLib.LinearAlgebra.LinearSet.AffineRedeiPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearSet/AffineRedeiPolynomial.lean) · 15 public theorems · 9 definitions · 1,436 lines

Bivariate Rédei polynomial decomposition, coprimality under affine minimality, Hasse--Schmidt derivative vanishing, and line-intersection multiplicity congruences for non-vertical affine blocking sets `U : Finset (K × K)` over finite fields `K`, proved under standard Lean axioms.

**Main declarations**

- `Projectivization.BivariateTotDegLe`, `Projectivization.bivariateTotDegLe_def`, `Projectivization.bivariateTotDegLe_iff`: total-degree bound `≤ d` on `P : (Polynomial K)[X]`.
- `Projectivization.hasseDerivY`, `Projectivization.hasseDerivY_def`, `Projectivization.coeff_hasseDerivY`: coefficientwise Hasse--Schmidt derivative in `Y`.
- `Projectivization.affineRedeiPoly`, `Projectivization.affineRedeiPoly_def`, `Projectivization.monic_affineRedeiPoly`, `Projectivization.natDegree_affineRedeiPoly`, `Projectivization.bivariateTotDegLe_affineRedeiPoly`, `Projectivization.evalY_affineRedeiPoly`: bivariate Rédei polynomial `∏ u ∈ U, (X + C (C u.1 * Y - C u.2))` and its basic properties.
- `Projectivization.exists_affineRedeiPoly_decomp`, `Projectivization.not_irreducible_dvd_both_of_minimal_affine`: Szőnyi's bivariate polynomial division identity and coprimality under non-vertical affine minimality.
- `Projectivization.hasseDeriv_eq_zero_of_affine_inter_dvd`: bridge from `ringChar K ^ e` divisibility of affine line excesses to sub-`p ^ e` Hasse derivative vanishing of `G` and `F`.
- `Projectivization.hasseDeriv_pow_vanish_of_small_affine`: inductive Hasse--Schmidt derivative lifting from `ringChar K ^ e` to `ringChar K ^ (e + 1)` under `(s + 2) * k' - s < q + k'`.
- `Projectivization.exists_minimal_affine_blocking_redei_zmod_two`, `Projectivization.exists_minimal_affine_blocking_redei_zmod_three`: concrete witnesses over `ZMod 2` and `ZMod 3`.

**Sources**: [Szőnyi 1997](https://doi.org/10.1006/ffta.1996.0176), *Blocking Sets in Desarguesian Affine and Projective Planes*; [Blokhuis 1994](https://doi.org/10.1007/bf01305953), *On the size of a blocking set in PG(2, p)*; [Rédei 1973](https://doi.org/10.1016/c2013-0-11891-0), *Lacunary Polynomials Over Finite Fields*; [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*


### Affine Coset Counting, Complement Graph Slices, and Bose–Burton Hyperplane Bounds

`PaperLib.LinearAlgebra.LinearSet.AffineSliceCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearSet/AffineSliceCount.lean) · 26 public theorems · 6 definitions · 1,201 lines

Let `F` be a finite field of order `q = Nat.card F` and let `V` be a finite-dimensional `F`-vector space of dimension `n = Module.finrank F V ≥ 2`. Given a point set `S ⊆ V` of cardinality `S.ncard = q ^ (n - 1)` with projective direction set `D = Projectivization.affineDirectionSet F S`, this `PaperLib` module establishes the affine-slice counting, graph-parameterization, and hyperplane direction-bound foundations underlying Storme and Sziklai (2001) and Ball (2008):

1. **Non-determined directions and exact coset intersection `1`**: Whenever `D` satisfies the strict Rédei-type direction bound `2 * D.ncard < (q + 3) * q ^ (n - 2) + 2 * Projectivization.qSum q (n - 2)`, `D` is a proper subset of `ℙ F V` (`∃ P₀, P₀ ∉ D`), and for every `P ∉ D` and `v : V`, the affine line coset `{w : V | w - v ∈ P.submodule}` meets `S` in `1` point.
2. **Complement graph parameterization and univariate slice bridge (`sliceFn`)**: For any `P₀ = Projectivization.mk F u₀ hu₀ ∉ D` and any complement `W : Submodule F V` (`IsCompl (Submodule.span F {u₀}) W`), `S` is the graph `{x | ∃ w : W, (w : V) + g w • u₀ = x}` of a unique function `g : W → F` (`g 0 = 0 ↔ 0 ∈ S`). Restricting `g` to any affine line in `W` via `sliceFn g w₀ v t = g (w₀ + t • v)` (`v ≠ 0`) embeds `FiniteField.directionSet` injectively into `D ∩ {P | P.submodule ≤ Submodule.span F {(v : V), u₀}}`, identifies univariate `FiniteField.lineIntersectionCount` with ambient affine-line intersection cardinalities, and transfers secant-line multiplicity divisibility to `FiniteField.HasLineMultiplicityDvd`.
3. **Hyperplane coset constancy and Bose–Burton direction lower bound**: Any `(n - 1)`-dimensional subspace `H₀ ≤ V` containing at least one direction outside `D` has every affine coset `{x : V | x - v ∈ H₀}` meeting `S` in `q ^ (n - 2)` points. For `3 ≤ n`, Bose–Burton `2`-blocking on `ℙ F H₀` forces every subset `T ⊆ H₀` of size `q ^ (n - 2)` to determine at least `Projectivization.qSum q (n - 2)` projective directions.
4. **Ground producers and hypothesis-sharpness counterexamples**: Closed `0`-binder producers on `Fin 3 → ZMod 3` and `Fin 3 → ZMod 5` together with four sharpness counterexamples showing necessity of the strict direction inequality, the missing hyperplane direction, the slice size `q ^ (n - 2)`, and the ambient size `q ^ (n - 1)`.

**Public declarations** (extracted from source; the module docstring lists none)

`ncard_inter_coset_le_one_iff_notMem`, `ncard_affineDirectionSet_lt_univ`, `exists_notMem_affineDirectionSet`, `ncard_inter_coset_eq_one_of_notMem`, `existsUnique_graph_of_notMem_affineDirectionSet`, `graph_zero_eq_zero_iff_zero_mem`, `sliceFn`, `sliceFn_apply`, `coe_add_smul_ne_zero`, `mk_coe_add_smul_injective`, `mk_coe_add_smul_mem_affineDirectionSet`, `ncard_directionSet_sliceFn_le`, `lineIntersectionCount_sliceFn`, `hasLineMultiplicityDvd_sliceFn`, `ncard_inter_hyperplane_coset_eq`, `qSum_le_ncard_affineDirectionSet_of_ncard_eq_pow`, `qSum_le_ncard_affineDirectionSet_hyperplane_slice`, `qSum_le_ncard_affineDirectionSet_inter_hyperplane`, `coordPlaneZMod3`, `finrank_coordPlaneZMod3`, `parabolicSetZMod3`, `ncard_parabolicSetZMod3`, `parabolicSliceZMod3`, `directionSet_parabolicSliceZMod3_eq_univ`, `hyperplaneSetZMod5`, `ncard_hyperplaneSetZMod5`, `linearSliceZMod5`, `directionSet_linearSliceZMod5_eq_singleton`, `sharpness_direction_bound_zmod_three`, `sharpness_hyperplane_coset_missing_dir_zmod_three`, `sharpness_bose_burton_slice_card_zmod_three`, `sharpness_non_determined_line_card_zmod_five`

**Sources**: [Storme & Sziklai 2001](https://doi.org/10.1023/a:1012724219499), *Linear Point Sets and Rédei Type k-blocking Sets in PG(n, q)*; [Ball 2007](https://doi.org/10.1007/s10623-007-9108-z), *On the graph of a function in many variables over a finite field*; [Bose & Burton 1966](https://doi.org/10.1016/s0021-9800(66)80007-8), *A characterization of flat spaces in a finite geometry and the uniqueness of the hamming and the MacDonald codes*; [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*


### Affine Space Glue, Multivariate Redei Polynomials, and Secant Multiplicity Bridges

`PaperLib.LinearAlgebra.LinearSet.AffineSpaceGlue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearSet/AffineSpaceGlue.lean) · 15 public theorems · 8 definitions · 1,410 lines

`PaperLib` coset counting, exponent divisibility, Storme-Sziklai Section 3 multivariate Redei polynomials, Bose-Burton secant-pencil bounds, unconditional secant `p`-divisibility, and ground `sharpness_*` witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`ncard_inter_coset_eq_one_of_notMem`, `affineDirectionSet_nonempty_and_not_univ`, `existsUnique_maxPrimePow_of_ringChar_dvd`, `exists_natCard_eq_pow_and_dvd_of_maxPrimePow`, `AffineGraphSlice`, `slicePointSet`, `mem_slicePointSet_iff`, `sliceHyperplaneDirSet`, `multivarRedeiPoly`, `rootMultiplicity_multivarRedeiPoly`, `multivarRedeiPoly_eq_of_not_subset`, `two_mul_ncard_hyperplane_subset_lt_of_bound`, `qSum_le_ncard_full_lines_in_linePencil`, `ringChar_dvd_ncard_inter_coset_of_two_le`, `parabolicSliceZMod3`, `linearSliceZMod3`, `bilinearSliceZMod2`, `linearSliceZMod3_hyperplane_and_poly`, `sharpness_hyperplane_multivarRedeiPoly`, `sharpness_parabolicSliceZMod3`, `sharpness_bilinearSliceZMod2`, `sharpness_card_hypothesis_nonMem_coset`

**Sources**: [Storme & Sziklai 2001](https://doi.org/10.1023/a:1012724219499), *Linear Point Sets and Rédei Type k-blocking Sets in PG(n, q)*; [Ball 2007](https://doi.org/10.1007/s10623-007-9108-z), *On the graph of a function in many variables over a finite field*; [Bose & Burton 1966](https://doi.org/10.1016/s0021-9800(66)80007-8), *A characterization of flat spaces in a finite geometry and the uniqueness of the hamming and the MacDonald codes*; [Rédei 1973](https://doi.org/10.1016/c2013-0-11891-0), *Lacunary Polynomials Over Finite Fields*


### Semilinear Involutions, Baer Fixed Subgeometries, and Segre–Lunardon Spreads

`PaperLib.LinearAlgebra.LinearSet.BaerInvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearSet/BaerInvolution.lean) · 48 public theorems · 10 definitions · 1,463 lines

This module develops the coordinate-free theory of semilinear involutions on projective spaces `ℙ E V`, their fixed subgeometries, Lunardon's fixed-subspace lemma, and the Segre–Lunardon Desarguesian spread construction from a skew transversal line:

1. **Semilinear involutions and fixed subgeometries (`Projectivization.fixedSubmodule`, `Projectivization.fixedSubgeometry`)**: for a non-identity field involution `σ : E ≃+* E` with fixed subfield `K := (σ : E →+* E).eqLocusField (RingHom.id E)` and an involutive `σ`-semilinear equivalence `τ : V ≃ₛₗ[σ.toRingHom] V`, we prove Galois descent without finiteness assumptions: `linearIndependent_fixedSubmodule_over_field`, `span_fixedSubmodule_eq_top`, `finrank_fixedSubmodule`, `isSubgeometry_fixedSubmodule`, and `mem_fixedSubgeometry_iff`.
2. **Lunardon's subspace lemma and fixed-subspace correspondence**: `finrank_inf_fixedSubmodule_le`, `finrank_inf_fixedSubmodule_eq_iff` (Lunardon Lemma 1), `span_inter_fixedSubgeometry_eq_iff`, the `finrank`-preserving order isomorphism `fixedSubspaceOrderIso`, and the projective point equivalence `fixedProjectivizationEquiv`.
3. **Segre–Lunardon Desarguesian spread from a skew transversal line**: in `dim_E V = 4` with a line `ℓ` skew to `ℓ^τ`, the transversal lines `transversalLine τ P := joinLine P (semilinearMapEquiv τ P)` intersect `fixedSubmodule σ τ` in a `2`-spread `segreSpread σ τ ℓ` of cardinality `|K|^2 + 1` (`isSpread_segreSpread`, `ncard_segreSpread`), and `ℓ` and `ℓ^τ` are the unique lines of `ℙ E V` meeting every `transversalLine τ P` (`transversal_lines_of_segreSpread_eq`).
4. **Concrete witnesses on `GaloisField 2 2`**: positive witnesses `isSubgeometry_baerGF4`, `isSpread_segreSpread_baerGF4`, `ncard_segreSpread_baerGF4`, and negative non-fixed line witnesses `map_baerSkewLineGF4_ne_self`, `finrank_inf_baerSkewLineGF4_eq_zero`.

**Main declarations**

- `Projectivization.fixedSubmodule`, `Projectivization.fixedSubgeometry`, `Projectivization.linearIndependent_fixedSubmodule_over_field`, `Projectivization.span_fixedSubmodule_eq_top`, `Projectivization.finrank_fixedSubmodule`, `Projectivization.isSubgeometry_fixedSubmodule`, `Projectivization.mem_fixedSubgeometry_iff`
- `Projectivization.finrank_inf_fixedSubmodule_le`, `Projectivization.finrank_inf_fixedSubmodule_eq_iff`, `Projectivization.span_inter_fixedSubgeometry_eq_iff`, `Projectivization.fixedSubspaceOrderIso`, `Projectivization.fixedProjectivizationEquiv`
- `Projectivization.transversalLine`, `Projectivization.segreSpreadSubspace`, `Projectivization.segreSpread`, `Projectivization.isSpread_segreSpread`, `Projectivization.ncard_segreSpread`, `Projectivization.transversal_lines_of_segreSpread_eq`

**Sources**: [Segre 1964](https://doi.org/10.1007/bf02410047), *Teoria di Galois, fibrazioni proiettive e geometrie non desarguesiane*; [Lunardon 1999](https://doi.org/10.1023/a:1005052007006), *Normal Spreads*; [Bader & Lunardon 2010](https://doi.org/10.1007/s11587-010-0093-6), *Desarguesian spreads*; [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*


### Linear Sets, Point Weights, Subgeometries, and Maximum Field of Linearity

`PaperLib.LinearAlgebra.LinearSet.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearSet/Basic.lean) · 58 public theorems · 14 definitions · 979 lines

Flags: 1 formalization caveat

This module develops the foundational theory of $F$-linear sets in a projective space $\mathbb{P}_E(V)$ for a field extension $E / F$ and an $E$-vector space $V$ with `[IsScalarTower F E V]`:

1. **Linear sets (`Projectivization.linearSet`)**: monotonicity, `⊥`/`⊤`, emptiness, `mapEquiv` equivariance, subspace intersection `(S : Set (ℙ E V)) ∩ linearSet E U = linearSet E ((S.submodule.restrictScalars F) ⊓ U)`, and projective span `Subspace.span (linearSet E U) = (Submodule.span E (U : Set V)).projectivization`.
2. **Point weights & subfield linearity (`Projectivization.linearSetWeight`, `Projectivization.IsLinearOver`, `Projectivization.spanIntermediateField`)**: $w_U(P) = \dim_F((P.\mathrm{submodule}|_F) \cap U)$, positivity/vanishing, bounds by $[E : F]$ and $\dim_F U$, monotonicity, `mapEquiv` and subspace invariance, $K$-linearity over $K \in \mathrm{IntermediateField}\;F\;E$, promotion `toSubmoduleOfIsLinearOver`, divisibility of $\dim_F U$ and point weights by $[K : F]$, and $K$-span `spanIntermediateField K U`.
3. **Subgeometries & maximum field of linearity (`Projectivization.IsSubgeometry`, `Projectivization.IsIntermediateFieldLinearSet`, `Projectivization.IsMaxFieldOfLinearity`)**: $F$-subgeometries, intermediate-field linearity, and maximum field of linearity with `mapEquiv` invariance and characterization at $K = \bot$.
4. **Finite-field counting, properness, and non-tangent line bounds**: fiber partition $\sum_{P \in L_U} (|F|^{w_U(P)} - 1) = |F|^{\dim_F U} - 1$, cardinality upper bounds, properness $L_U \ne \mathbb{P}_E(V) \iff \dim_F U \le (\dim_E V - 1)[E : F]$, and the lower bound $|(L \cap L_U) \setminus \{P\}| \ge |F|$ when a subspace $L$ meets $L_U$ in $\ge 2$ points.
5. **Affine direction sets (`Projectivization.affineDirectionSet`)**: Fancsali–Sziklai–Takáts identification `affineDirectionSet E (U : Set V) = linearSet E U` and origin-line intersection cardinalities $|P.\mathrm{submodule} \cap U| = |F|^{w_U(P)}$.
6. **Nontrivial witnesses**: positive and negative witnesses on `GaloisField 2 2` over `ZMod 2`.

**Main declarations**

- `Projectivization.linearSet`, `Projectivization.linearSet_inter_subspace`, `Projectivization.span_linearSet`, `Projectivization.linearSet_map_linearEquiv`
- `Projectivization.linearSetWeight`, `Projectivization.linearSetWeight_pos_iff_mem_linearSet`, `Projectivization.linearSetWeight_le_finrank_field`, `Projectivization.linearSetWeight_le_finrank_submodule`
- `Projectivization.IsLinearOver`, `Projectivization.toSubmoduleOfIsLinearOver`, `Projectivization.finrank_dvd_finrank_of_isLinearOver`, `Projectivization.finrank_dvd_linearSetWeight_of_isLinearOver`, `Projectivization.spanIntermediateField`
- `Projectivization.IsSubgeometry`, `Projectivization.IsIntermediateFieldLinearSet`, `Projectivization.IsMaxFieldOfLinearity`
- `Projectivization.sum_pow_linearSetWeight_sub_one`, `Projectivization.ncard_linearSet_le_sum_pow`, `Projectivization.linearSet_ne_univ_iff_finrank_le`, `Projectivization.natCard_le_ncard_sdiff_singleton_of_two_mem_linearSet`
- `Projectivization.affineDirectionSet`, `Projectivization.affineDirectionSet_eq_linearSet`, `Projectivization.ncard_submodule_inter_eq_pow_linearSetWeight`

**Sources**: [Polverino 2009](https://doi.org/10.1016/j.disc.2009.04.007), *Linear sets in finite projective spaces*; [Lavrauw & Van de Voorde 2015](https://doi.org/10.1090/conm/632/12633), *Field reduction and linear sets in finite geometry*; [Lunardon 1999](https://doi.org/10.1023/a:1005052007006), *Normal Spreads*; [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*


### Projective Counting, Blocking Sets, Bose–Burton Bound, and Spanning Tangent Lines

`PaperLib.LinearAlgebra.LinearSet.BlockingSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearSet/BlockingSet.lean) · 47 public theorems · 6 definitions · 924 lines

Finite projective counting utilities, projective blocking sets, the Bose–Burton lower bound, and tangent line pencils and spanning theorems in projective spaces `ℙ K V` over division rings, fields, and finite fields.

**Main declarations**

- `Projectivization.qSum`: the geometric sum $\sum_{i=0}^{k-1} q^i$ counting points in $\mathrm{PG}(k - 1, q)$ without natural-number division, together with `qSum_zero`, `qSum_succ`, `mul_sub_one_qSum`, `qSum_strictMono`, and `ncard_subspace_eq_qSum`.
- `Projectivization.linePencil`: the pencil of projective lines (`finrank = 2`) through a point `p : ℙ K V`, together with `linePencil_pairwiseDisjoint`, `biUnion_linePencil_diff_singleton`, and `ncard_linePencil`.
- `Projectivization.IsBlockingSet`: predicate stating that a point set `B : Set (ℙ K V)` meets every projective subspace of vector dimension `k`, with monotonicity, `semilinearMapEquiv` / `mapEquiv` invariance, and subspace blocking `isBlockingSet_subspace_of_le`.
- `Projectivization.bose_burton_card_le`, `Projectivization.exists_disjoint_subspace_of_ncard_lt_qSum`: the **Bose–Burton theorem** (1966) establishing `qSum (Nat.card K) (Module.finrank K V - k + 1) ≤ B.ncard` for every `k`-blocking set `B` (`1 ≤ k ≤ Module.finrank K V`) over a finite field `K`.
- `Projectivization.IsTangentLineAt`, `Projectivization.IsTangentLineTo`: tangent lines to a point set `B ⊆ ℙ K V`, with `semilinearMapEquiv` / `mapEquiv` invariance.
- `Projectivization.exists_tangentLines_span_eq_top`, `Projectivization.exists_tangentLines_span_eq_top_of_secant_bound`: counting criteria producing `Module.finrank K V - 1` tangent lines at `p ∈ B` whose supremum is `⊤`.
- `Projectivization.exists_isBlockingSet_and_not_fin_three_zmod_two`, `Projectivization.exists_isTangentLineAt_and_not_fin_three_zmod_two`: concrete positive and negative witnesses in `ℙ (ZMod 2) (Fin 3 → ZMod 2)`.

**Sources**: [Bose & Burton 1966](https://doi.org/10.1016/s0021-9800(66)80007-8), *A characterization of flat spaces in a finite geometry and the uniqueness of the hamming and the MacDonald codes*; [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Szőnyi 1997](https://doi.org/10.1006/ffta.1996.0176), *Blocking Sets in Desarguesian Affine and Projective Planes*; [Sziklai 2008](https://doi.org/10.1016/j.jcta.2008.01.006), *On small blocking sets and their linearity*


### Lunardon's Cyclic Frobenius-Shift Representation, Galois Descent, and Desarguesian Spreads

`PaperLib.LinearAlgebra.LinearSet.CyclicSpread` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearSet/CyclicSpread.lean) · 75 public theorems · 14 definitions · 1,252 lines

Lunardon's cyclic semilinear representation of $\mathrm{PG}(rn - 1, \mathbb{F}_q) \subset \mathrm{PG}(rn - 1, \mathbb{F}_{q^n})$, Galois descent, Desarguesian spreads, and the cyclic $\sigma$-orbit linear dependence lemma.

**Main declarations**

- `Projectivization.qFrob`, `Projectivization.cyclicShift`, `Projectivization.finEquivCyclicSpace`, `Projectivization.coordEmbed`, `Projectivization.coordProj`, `Projectivization.coordSubspace`.
- `Projectivization.fixedSubspace`, `Projectivization.fixedSubspaceOne`, `Projectivization.cyclicEmbed`, `Projectivization.cyclicLift`, `Projectivization.span_inf_fixedSubspace_eq`, `Projectivization.finrank_inf_fixedSubspace_eq`, `Projectivization.finrank_span_cyclicEmbed_eq`.
- `Projectivization.spreadSpace`, `Projectivization.spreadElement`, `Projectivization.desarguesianSpread`, `Projectivization.isSpread_desarguesianSpread`, `Projectivization.finrank_spreadSpace_inf_span_cyclicEmbed`, `Projectivization.finrank_spreadSpace_inf_span_cyclicEmbed_inf_complZero`.
- `Projectivization.cyclicOrbitSpan`, `Projectivization.linearIndependent_cyclicShift_orbit`, `Projectivization.span_cyclicShift_orbit_eq`, `Projectivization.cyclicOrbit_component_mem_span`, `Projectivization.cyclicOrbit_component_mem_span_of_exists_zero`.

**Sources**: [Lunardon 1999](https://doi.org/10.1023/a:1005052007006), *Normal Spreads*; [Bader & Lunardon 2010](https://doi.org/10.1007/s11587-010-0093-6), *Desarguesian spreads*; [Segre 1964](https://doi.org/10.1007/bf02410047), *Teoria di Galois, fibrazioni proiettive e geometrie non desarguesiane*; [Lavrauw & Van de Voorde 2015](https://doi.org/10.1090/conm/632/12633), *Field reduction and linear sets in finite geometry*; [Polverino 2009](https://doi.org/10.1016/j.disc.2009.04.007), *Linear sets in finite projective spaces*


### $(a, b)$-Evasive Subspaces, $h$-Scattered Subspaces, and Field Reduction

`PaperLib.LinearAlgebra.LinearSet.Evasive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearSet/Evasive.lean) · 57 public theorems · 6 definitions · 841 lines

This module develops the coordinate-free theory of $(a, b)$-evasive subspaces, $h$-scattered subspaces, and finite-field reduction in projective spaces $\mathbb{P}_E(V)$ for a field extension $E / F$ and an $E$-vector space $V$ with `[IsScalarTower F E V]`:

1. **$(a, b)$-Evasive subspaces (`Projectivization.IsEvasive`)**: an $F$-subspace $U \le V$ is $(a, b)$-evasive if $\mathrm{span}_E(U) = \top$ and every finite-dimensional $a$-dimensional $E$-subspace $W \le V$ meets $U$ in a finite-dimensional $F$-subspace satisfying $\dim_F(W \cap U) \le b$. We establish `isEvasive_def`, `isEvasive_iff`, `isEvasive_iff_finrank_span`, `IsEvasive.span_eq_top`, `IsEvasive.finite_inf`, `IsEvasive.finrank_inf_le`, right monotonicity `IsEvasive.mono_right`, left anti-monotonicity `IsEvasive.anti_left` in finite dimensions, and $E$-linear isomorphism invariance `IsEvasive.map_linearEquiv` / `isEvasive_map_linearEquiv_iff`.
2. **$h$-Scattered subspaces (`Projectivization.IsHScattered`)**: an $F$-subspace $U \le V$ is $h$-scattered if it is $(h, h)$-evasive (`IsEvasive E h h U`). We prove the weight-$1$ characterization `isHScattered_one_iff_linearSetWeight_le_one` (and `isHScattered_one_iff_linearSetWeight_eq_one`) via `Projectivization.linearSetWeight`, the dimension lower bound `IsHScattered.finrank_le_finrank` ($\dim_E V \le \dim_F U$), and the key span rigidity theorem `IsHScattered.finrank_span_eq` showing that every $h$-dimensional $F$-subspace $X \le U$ spans an $h$-dimensional $E$-subspace satisfying $\mathrm{span}_E(X) \cap U = X$.
3. **Field-reduction infrastructure (`Projectivization.fieldReductionEquiv`, `Projectivization.fieldReductionSubmodule`)**: explicit coordinate flattening `(Fin r → E) ≃ₗ[F] (Fin (r * k) → F)` along an $F$-basis `b : Module.Basis (Fin k) F E`, together with submodule transport `fieldReductionSubmodule ψ A = (A.restrictScalars F).map ψ.toLinearMap` along any $F$-linear equivalence `ψ : V ≃ₗ[F] W`: injectivity, lattice compatibility, dimension multiplication `dim_F(ψ(A)) = [E : F] · dim_E(A)`, intersection dimension formulas, and equivalence with evasiveness / $h$-scatteredness.
4. **Standard $F$-subgeometry and concrete witnesses (`Projectivization.stdFieldSubspace`)**: the canonical $F$-subgeometry `stdFieldSubspace F E r ≤ (Fin r → E)` of $F$-rational vectors, its dimension `finrank_stdFieldSubspace`, its universal $h$-scatteredness `isHScattered_stdFieldSubspace`, and positive/negative witnesses on `GaloisField 2 2` over `ZMod 2` in dimension `r = 3`.

**Main declarations**

- `Projectivization.IsEvasive`, `Projectivization.isEvasive_iff_finrank_span`, `Projectivization.IsEvasive.mono_right`, `Projectivization.IsEvasive.anti_left`, `Projectivization.IsEvasive.map_linearEquiv`
- `Projectivization.IsHScattered`, `Projectivization.isHScattered_one_iff_linearSetWeight_le_one`, `Projectivization.IsHScattered.finrank_le_finrank`, `Projectivization.IsHScattered.finrank_span_eq`
- `Projectivization.fieldReductionEquiv`, `Projectivization.fieldReductionSubmodule`, `Projectivization.fieldReductionSubmodule_injective`, `Projectivization.finrank_fieldReductionSubmodule`, `Projectivization.fieldReductionSubmodule_inf`, `Projectivization.finrank_fieldReductionSubmodule_inf`, `Projectivization.finrank_fieldReductionSubmodule_inf_sub`
- `Projectivization.stdFieldSubspace`, `Projectivization.finrank_stdFieldSubspace`, `Projectivization.isHScattered_stdFieldSubspace`

**Sources**: [Bartoli, Csajbók, Marino & Trombetti 2021](https://doi.org/10.1002/jcd.21783), *Evasive subspaces*; [Csajbók, Marino, Polverino & Zullo 2021](https://doi.org/10.1007/s00493-020-4347-y), *Generalising the Scattered Property of Subspaces*; [Lavrauw & Van de Voorde 2015](https://doi.org/10.1090/conm/632/12633), *Field reduction and linear sets in finite geometry*; [Polverino 2009](https://doi.org/10.1016/j.disc.2009.04.007), *Linear sets in finite projective spaces*


### Minimum Size of Linear Sets and Projective-Line Function-Graph Representations

`PaperLib.LinearAlgebra.LinearSet.MinimumSize` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearSet/MinimumSize.lean) · 18 public theorems · 4 definitions · 1,319 lines

Projective-line function-graph API for $F$-linear sets in $\mathbb{P}_E(E \times E)$, unique $q$-polynomial representation of $F$-linear endomorphisms of a finite field extension $E / F$, and the **De Beule–Van de Voorde (2019) Minimum Size Theorem** with its higher-dimensional corollary and concrete sharpness witnesses.

**Main declarations**

- `Projectivization.finrank_linearMap_graph`
- `Projectivization.exists_linearEquiv_eq_graph_of_notMem`
- `LinearMap.existsUnique_coeff_sum_pow_natCard`
- `LinearMap.existsUnique_qLinearizedMap_eval_eq`
- `Projectivization.sum_pow_finrank_inter_linePencil_sub`
- `Projectivization.sum_pow_finrank_inter_linePencil_eq`
- `Projectivization.pow_add_one_le_ncard_linearSet_of_weight_one`
- `Projectivization.pow_add_qSum_le_ncard_linearSet_of_weight_one`
- `Projectivization.exists_sharp_minimumSize_galoisField_two_two`
- `Projectivization.exists_lt_minimumSize_without_weight_one_galoisField_two_two`

**Sources**: [Polverino 2009](https://doi.org/10.1016/j.disc.2009.04.007), *Linear sets in finite projective spaces*; [Lavrauw & Van de Voorde 2015](https://doi.org/10.1090/conm/632/12633), *Field reduction and linear sets in finite geometry*; [Lavrauw & Van de Voorde 2010](https://doi.org/10.1007/s10623-010-9393-9), *On linear sets on a projective line*; [Csajbók, Marino & Polverino 2018](https://doi.org/10.1016/j.jcta.2018.03.007), *Classes and equivalence of linear sets in PG(1,q)*; [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*


### Essential Points, Minimal Blocking Sets, Brouwer–Schrijver Bound, and Szőnyi's Theorem

`PaperLib.LinearAlgebra.LinearSet.PlanarBlockingSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearSet/PlanarBlockingSet.lean) · 20 public theorems · 7 definitions · 785 lines

Essential points and inclusion-minimal projective blocking sets, small planar blocking sets, the Brouwer–Schrijver affine blocking set lower bound (`|S| ≥ 2q - 1`), and Szőnyi's theorem on the existence and uniqueness of a minimal `2`-blocking set contained in any planar `2`-blocking set of cardinality at most `2q`.

**Main declarations**

- `Projectivization.IsEssentialPoint`: predicate stating that `p ∈ B` and `B \ {p}` is not a `k`-blocking set, with `isEssentialPoint_def`, `isEssentialPoint_iff`, `IsEssentialPoint.mem`, `IsEssentialPoint.not_isBlockingSet_sdiff`, `isEssentialPoint_of_isTangentLineAt`, and `isEssentialPoint_finrank_sub_one_of_isTangentLineAt`.
- `Projectivization.IsMinimalBlockingSet`: predicate stating that `B` is a `k`-blocking set all of whose points are essential, with `isMinimalBlockingSet_def`, `isMinimalBlockingSet_iff`, `IsMinimalBlockingSet.isBlockingSet`, `IsMinimalBlockingSet.isEssentialPoint`, `isMinimalBlockingSet_iff_minimal`, and `exists_minimal_blockingSet_subset`.
- `Projectivization.IsSmallPlanarBlockingSet`: predicate stating that `B ⊆ ℙ K V` is a `2`-blocking set over a finite field `K` of order `q = Nat.card K` with `2 * B.ncard < 3 * (q + 1)`, with `isSmallPlanarBlockingSet_def`, `isSmallPlanarBlockingSet_iff`, `IsSmallPlanarBlockingSet.isBlockingSet`, and `IsSmallPlanarBlockingSet.two_mul_ncard_lt`.
- `Projectivization.brouwer_schrijver_affine_blocking_card`: the **Brouwer–Schrijver theorem** (1978) proving `2 * Nat.card K - 1 ≤ S.ncard` for every subset `S : Set (K × K)` meeting all affine lines `{(x, y) | a * x + b * y = c}` with `(a, b) ≠ (0, 0)` over a finite field `K`, proved via Alon's Combinatorial Nullstellensatz.
- `Projectivization.exists_unique_minimal_blockingSet_of_ncard_le_two_mul`: **Szőnyi's theorem** (1997) proving that in `ℙ K V` (`Module.finrank K V = 3`) over a finite field `K`, if `IsBlockingSet 2 B` and `B.ncard ≤ 2 * Nat.card K`, then `{p ∈ B | IsEssentialPoint 2 B p}` is the unique minimal `2`-blocking set contained in `B`.
- `Projectivization.exists_isSmallPlanarBlockingSet_and_isMinimalBlockingSet_fin_three_zmod_two`, `Projectivization.exists_not_isMinimalBlockingSet_and_essentialPoints_eq_fin_three_zmod_two`: concrete non-vacuity and separation witnesses in `ℙ (ZMod 2) (Fin 3 → ZMod 2)`.

**Sources**: [Brouwer & Schrijver 1978](https://doi.org/10.1016/0097-3165(78)90013-4), *The blocking number of an affine space*; [Szőnyi 1997](https://doi.org/10.1006/ffta.1996.0176), *Blocking Sets in Desarguesian Affine and Projective Planes*; [Jamison 1977](https://doi.org/10.1016/0097-3165(77)90001-2), *Covering finite fields with cosets of subspaces*; [Alon 1999](https://doi.org/10.1017/s0963548398003411), *Combinatorial Nullstellensatz*; [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*


### Linear Sets on the Projective Line: Maximum Field of Linearity and Rank Uniqueness

`PaperLib.LinearAlgebra.LinearSet.ProjectiveLine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearSet/ProjectiveLine.lean) · 37 public theorems · 6 definitions · 1,286 lines

This module develops the structure theory of rank-$n$ $F$-linear sets on the projective line $\mathbb{P}_E(V)$ ($\dim_E V = 2$, $n = [E : F]$) over finite fields $E / F$, bridging the Ball–Blokhuis–Brouwer–Storme–Szőnyi (1999) / Ball (2003) Direction Theorem (`PaperLib.FieldTheory.FiniteDirection`) with the De Beule–Van de Voorde (2019) Minimum Size Theorem (`PaperLib.LinearAlgebra.LinearSet.MinimumSize`):

1. **Subfield weight scaling and maximum-field uniqueness**: uniqueness `IsMaxFieldOfLinearity.unique`, promotion invariance `linearSet_toSubmoduleOfIsLinearOver`, `finrank_mul_finrank_toSubmoduleOfIsLinearOver`, `finrank_mul_linearSetWeight_toSubmoduleOfIsLinearOver`, the $K$-linear minimum-size lower bound `pow_sub_add_one_le_ncard_linearSet_of_isLinearOver`, and the projective-line maximality criterion `isMaxFieldOfLinearity_of_isLinearOver_of_exists_weight_eq`.
2. **Csajbók–Marino–Polverino Theorem** (CsMP 2018): both in graph coordinates (`isLinearOver_graph_of_minWeight`) and coordinate-free on any $2$-dimensional $E$-space (`isLinearOver_and_isMaxFieldOfLinearity_of_finrank_eq_two`), together with existence of the maximal minimum weight (`exists_max_minWeight_of_ne_bot`), the full equivalence `isMaxFieldOfLinearity_iff_minWeight_eq_finrank`, the base-field specialization `isMaxFieldOfLinearity_bot_iff_exists_weight_one`, and automatic $K$-linearity of rank-$n$ defining subspaces `isLinearOver_of_isMaxFieldOfLinearity_of_finrank_eq_two`.
3. **Rank uniqueness on the projective line** (CsMP 2018, Proposition 2.3): rank uniqueness under a weight-$1$ point (`finrank_eq_of_linearSet_eq_of_exists_weight_one`), under base maximum field of linearity (`finrank_eq_of_linearSet_eq_of_isMaxFieldOfLinearity_bot`), and relative to any maximum field of linearity $K$ for $K$-linear defining subspaces (`finrank_eq_of_linearSet_eq_of_isLinearOver_maxField`); conversely, the general hyperplane rank-drop construction (`exists_finrank_lt_linearSet_eq_of_two_le_weight`) yields the exact equivalence `isMaxFieldOfLinearity_bot_iff_forall_finrank_eq` characterizing rank uniqueness on $\mathbb{P}_E(V)$ as $K_{\max}(L_U) = \bot$.
4. **Concrete witnesses and sharpness counterexamples**: witnesses on `GaloisField 2 2` over `ZMod 2` ($d = 1$ with unique rank and $d = 2$ with non-unique rank $1 \ne 2$), and a non-singleton witness on `GaloisField 2 4` over `ZMod 2` ($d = 2 \mid 4$, $|L_U| \ge 5 > 1$, with non-unique rank $3 \ne 4$).
5. **Weight-$\ge 2$ subfield-span extension conjecture, proved special cases, and conditional corollaries**: the object-wise predicate `HasSubfieldSpanExtension E U w` and the open conjecture `SubfieldSpanExtensionConjectureFor F E V`, linear-equivalence invariance, unconditional proofs when $\dim_E \langle U \rangle_E \le 1$, on $\mathbb{P}^1$, for $\dim_E V \le 1$, and for $\dim_F U \le 3$, sharpness at $U = \bot$ vs. $U \ne \bot$ on `GaloisField 2 2`, and conditional weight-$1$ existence, minimum-size bounds under `IsMaxFieldOfLinearity F E L_U ⊥`, and prime-degree projective-subspace rigidity.

**Main declarations**

- `Projectivization.IsMaxFieldOfLinearity.unique`
- `Projectivization.pow_sub_add_one_le_ncard_linearSet_of_isLinearOver`
- `Projectivization.isMaxFieldOfLinearity_of_isLinearOver_of_exists_weight_eq`
- `Projectivization.isLinearOver_graph_of_minWeight`
- `Projectivization.isLinearOver_and_isMaxFieldOfLinearity_of_finrank_eq_two`
- `Projectivization.isMaxFieldOfLinearity_iff_minWeight_eq_finrank`
- `Projectivization.isMaxFieldOfLinearity_bot_iff_exists_weight_one`
- `Projectivization.isLinearOver_of_isMaxFieldOfLinearity_of_finrank_eq_two`
- `Projectivization.finrank_eq_of_linearSet_eq_of_exists_weight_one`
- `Projectivization.finrank_eq_of_linearSet_eq_of_isMaxFieldOfLinearity_bot`
- `Projectivization.finrank_eq_of_linearSet_eq_of_isLinearOver_maxField`
- `Projectivization.exists_finrank_lt_linearSet_eq_of_two_le_weight`
- `Projectivization.isMaxFieldOfLinearity_bot_iff_forall_finrank_eq`
- `Projectivization.HasSubfieldSpanExtension`
- `Projectivization.SubfieldSpanExtensionConjectureFor`
- `Projectivization.subfieldSpanExtensionConjectureFor_congr`
- `Projectivization.hasSubfieldSpanExtension_of_finrank_span_le_one`
- `Projectivization.hasSubfieldSpanExtension_of_finrank_eq_two`
- `Projectivization.subfieldSpanExtensionConjectureFor_of_finrank_le_one`
- `Projectivization.hasSubfieldSpanExtension_of_finrank_le_three`
- `Projectivization.exists_weight_one_of_isMaxFieldOfLinearity_bot`
- `Projectivization.pow_add_one_le_ncard_linearSet_of_isMaxFieldOfLinearity_bot`
- `Projectivization.pow_add_qSum_le_ncard_linearSet_of_isMaxFieldOfLinearity_bot`
- `Projectivization.exists_subspace_eq_linearSet_of_prime_finrank`

**Sources**: [Csajbók, Marino & Polverino 2018](https://doi.org/10.1016/j.jcta.2018.03.007), *Classes and equivalence of linear sets in PG(1,q)*; [Blokhuis, Ball, Brouwer et al. 1999](https://doi.org/10.1006/jcta.1998.2915), *On the Number of Slopes of the Graph of a Function Defined on a Finite Field*; [Ball 2003](https://doi.org/10.1016/j.jcta.2003.09.006), *The number of directions determined by a function over a finite field*; [Lavrauw & Van de Voorde 2010](https://doi.org/10.1007/s10623-010-9393-9), *On linear sets on a projective line*; [Polverino 2009](https://doi.org/10.1016/j.disc.2009.04.007), *Linear sets in finite projective spaces*; [Lavrauw & Van de Voorde 2015](https://doi.org/10.1090/conm/632/12633), *Field reduction and linear sets in finite geometry*


### Scattered Linear Sets and the Blokhuis–Lavrauw Rank Bound

`PaperLib.LinearAlgebra.LinearSet.Scattered` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearSet/Scattered.lean) · 28 public theorems · 4 definitions · 622 lines

Flags: 1 formalization caveat

This module develops the theory of scattered $F$-linear sets in a projective space $\mathbb{P}_E(V)$ for a field extension $E / F$ and an $E$-vector space $V$ with `[IsScalarTower F E V]`:

1. **Scattered linear sets (`Projectivization.IsScatteredLinearSet`)**: an $F$-subspace $U \le V$ defines a *scattered* $F$-linear set over $E$ if every projective point $P \in \mathbb{P}_E(V)$ has weight `linearSetWeight E U P ≤ 1`, without requiring $\mathrm{span}_E(U) = \top$. We connect this notion to `1`-scattered subspaces (`isHScattered_one_iff_isScatteredLinearSet`), prove monotonicity, rank-$\le 1$ and degree-$1$ criteria, $E$-linear isomorphism invariance, weight-$1$ equivalence on `linearSet E U`, and the exact cardinality characterization `ncard_linearSet_eq_qSum_iff_isScatteredLinearSet`.
2. **Blokhuis–Lavrauw scattered rank bound (2000)**: for any finite-degree field extension $E / F$ with $2 \le [E : F]$ and finite-dimensional $V$ over $E$, every scattered $F$-subspace $U \le V$ satisfies `2 * Module.finrank F U ≤ Module.finrank F E * Module.finrank E V` (`IsScatteredLinearSet.two_mul_finrank_le`), stated fraction-free to avoid integer-division truncation, together with the projective-line bound `IsScatteredLinearSet.finrank_le_of_finrank_eq_two` ($\dim_F U \le [E : F]$ when $\dim_E V = 2$) and `IsScatteredLinearSet.finrank_le_div_two`.
3. **Frobenius and pseudoregulus linear sets (`LinearMap.graph`)**: scatteredness of the graph of $x \mapsto a \, \sigma(x)$ (`sigmaMulLinearMap`) for any field automorphism $\sigma \in \mathrm{Gal}(E / F)$ with trivial fixed field and $a \ne 0$, and of the Frobenius graph $x \mapsto a \, x^{|F|}$ (`frobeniusMulLinearMap`) over any finite base field $F$ without assuming `Finite E`.
4. **Concrete positive, sharpness, and negative witnesses**:
- equality in Blokhuis–Lavrauw ($2 \cdot 2 = 2 \cdot 2$) via the Frobenius graph on `GaloisField 2 2 × GaloisField 2 2` over `ZMod 2`;
- necessity of $2 \le [E : F]$ via `⊤ : Submodule (ZMod 2) (Fin 2 → ZMod 2)`;
- negative witness `¬ IsScatteredLinearSet (GaloisField 2 2) ⊤` in `Fin 2 → GaloisField 2 2`;
- nontrivial witness separating `IsScatteredLinearSet` from `IsHScattered E 1`.

**Main declarations**

- `Projectivization.IsScatteredLinearSet`
- `Projectivization.isHScattered_one_iff_isScatteredLinearSet`
- `Projectivization.ncard_linearSet_eq_qSum_iff_isScatteredLinearSet`
- `Projectivization.IsScatteredLinearSet.two_mul_finrank_le`
- `Projectivization.IsScatteredLinearSet.finrank_le_of_finrank_eq_two`
- `Projectivization.sigmaMulLinearMap`, `Projectivization.isScatteredLinearSet_graph_sigmaMul`
- `Projectivization.frobeniusMulLinearMap`, `Projectivization.isScatteredLinearSet_graph_frobeniusMul`

**Sources**: [Blokhuis & Lavrauw 2000](https://doi.org/10.1023/a:1005283806897), *Scattered Spaces with Respect to a Spread in PG(n,q)*; [Polverino 2009](https://doi.org/10.1016/j.disc.2009.04.007), *Linear sets in finite projective spaces*; [Lavrauw & Van de Voorde 2015](https://doi.org/10.1090/conm/632/12633), *Field reduction and linear sets in finite geometry*


### Scattered Planes, $(2, 3)$-Evasive Four-Spaces, and Rank-$(m + 2)$ Subspaces

`PaperLib.LinearAlgebra.LinearSet.ScatteredPlane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearSet/ScatteredPlane.lean) · 11 public theorems · 0 definitions · 434 lines

This module develops field-reduction bounds, base cases, hypothesis-sharpness refutations, and existence theorems under standard Lean axioms for $1$-scattered $(m + 2)$-dimensional $F$-subspaces of $E^3$ and $(2, 3)$-evasive $8$-dimensional $F$-subspaces of $E^4$ over a field extension $E / F$ of degree $m = [E : F]$:

1. **Base cases, field-reduction sharpness, and joint non-vacuity**: For $m = 1$, `stdFieldSubspace F E 3` gives a $1$-scattered $3$-dimensional $F$-subspace of $E^3$ (`Projectivization.exists_isHScattered_one_finrank_add_two_of_finrank_eq_one`). Conversely, a general field-reduction rank bound $2 \dim_F U \le 3 [E : F]$ valid whenever $2 \le [E : F]$ refutes the existence of $1$-scattered $(m + 2)$-dimensional subspaces in $E^3$ for $m = 2$ and $m = 3$, and elementary dimension counting refutes $(2, 3)$-evasive $8$-dimensional subspaces of $E^4$ for $m = 1$ and $m = 2$. We also verify joint non-vacuity on $(\mathbb{F}_2, \mathbb{F}_{2^4})$ (`Projectivization.exists_scatteredPlaneWitness_galoisField_two_four`).
2. **Existence theorems (proved unconditionally under standard Lean axioms)**:
- `Projectivization.bartoliMarinoNeri_exists_isEvasive_two_three` (Bartoli–Marino–Neri, *Ann. Mat. Pura Appl.* 202 (2023), no. 1, 115–142, Proposition 4.9): existence of a $(2, 3)$-evasive $8$-dimensional $F$-subspace of $E^4$ when $[E : F] = 4$ and $|F| = 2^{2e+1}$, proved via `PaperLib.Projectivization.exists_isEvasive_two_three_finrank_eight_of_char_two`.
- `Projectivization.alfaranoBorelloNeriRavagnani_exists_isHScattered_one` (Alfarano–Borello–Neri–Ravagnani, *J. Combin. Theory Ser. A* 192 (2022), 105658, Theorem 6.7): existence of a $1$-scattered $(m + 2)$-dimensional $F$-subspace of $E^3$ for finite extensions $E / F$ with $m = [E : F] \ge 4$ and $m \not\equiv 3, 5 \pmod{6}$, proved by combining `PaperLib.Projectivization.exists_isHScattered_one_finrank_add_two_of_even` (even degree $m = 2 t \ge 4$) and `PaperLib.Projectivization.exists_isHScattered_one_finrank_add_two_of_mod_three_eq_one` ($m \equiv 1 \pmod{3}$, $m \ge 4$).
- `Projectivization.liaLongobardiMarinoTrombetti_exists_isHScattered_one` (Lia–Longobardi–Marino–Trombetti, *SIAM J. Discrete Math.* 38 (2024), no. 4, 2578–2598, Theorem 3.5): existence of a $1$-scattered $(m + 2)$-dimensional $F$-subspace of $E^3$ for finite extensions $E / F$ of odd degree $m = [E : F] \ge 5$ satisfying $|F| \ge 4$ or $3 \nmid m$, proved by combining `PaperLib.Projectivization.exists_isHScattered_one_finrank_add_two_of_four_le_card` ($|F| \ge 4$, $m \ge 5$) and `PaperLib.Projectivization.frobShiftSubmodule` ($|F| \in \{2, 3\}$, odd $m \ge 5$, $3 \nmid m$), complemented by congruence consequences for $m \equiv 1 \pmod{6}$ and even $m \ge 4$.

**Main definitions**

- None.

**Main results**

- `Projectivization.exists_isHScattered_one_finrank_add_two_of_finrank_eq_one`
- `Projectivization.not_exists_isHScattered_one_finrank_add_two_of_finrank_eq_two`
- `Projectivization.not_exists_isHScattered_one_finrank_add_two_of_finrank_eq_three`
- `Projectivization.not_exists_isEvasive_two_three_finrank_eight_of_finrank_eq_one`
- `Projectivization.not_exists_isEvasive_two_three_finrank_eight_of_finrank_eq_two`
- `Projectivization.exists_scatteredPlaneWitness_galoisField_two_four`
- `Projectivization.bartoliMarinoNeri_exists_isEvasive_two_three`
- `Projectivization.alfaranoBorelloNeriRavagnani_exists_isHScattered_one`
- `Projectivization.liaLongobardiMarinoTrombetti_exists_isHScattered_one`
- `Projectivization.exists_isHScattered_one_finrank_add_two_of_mod_six_eq_one`
- `Projectivization.exists_isHScattered_one_finrank_add_two_of_even`

**Literature-linked results**

- *theorem, exact match* — Proved theorem under standard Lean axioms establishing the Bartoli–Marino–Neri (2022/2023) existence of a (2, 3)-evasive 8-dimensional F-subspace of E⁴ for degree-4 extensions with |F| = 2^{2e+1}. (1 declaration; Bartoli, Marino & Neri 2022)
- *theorem, exact match* — Proved theorem under standard Lean axioms establishing the Alfarano–Borello–Neri–Ravagnani (2022) existence of a 1-scattered (m + 2)-dimensional F-subspace of E³ for finite extensions of degree m ≥ 4 with m ≢ 3, 5 (mod 6). (1 declaration; Alfarano, Borello, Neri & Ravagnani 2022)
- *theorem, exact match* — Proved theorem under standard Lean axioms establishing the Lia–Longobardi–Marino–Trombetti (2024, Theorem 3.5) existence of a 1-scattered (m + 2)-dimensional F-subspace of E³ for finite extensions of odd degree m ≥ 5 with |F| ≥ 4 or 3 ∤ m. (1 declaration; Lia, Longobardi, Marino & Trombetti 2024)
- *theorem, close match* — Base case m = 1, field-reduction nonexistence for m = 2, 3, and congruence corollaries (m ≡ 1 mod 6 and even m ≥ 4) proved under standard Lean axioms. (5 declarations; Alfarano, Borello, Neri & Ravagnani 2022; Blokhuis & Lavrauw 2000; Bartoli, Csajbók, Marino & Trombetti 2021)

**Sources**: [Alfarano, Borello, Neri & Ravagnani 2022](https://doi.org/10.1016/j.jcta.2022.105658), *Linear cutting blocking sets and minimal codes in the rank metric*; [Bartoli, Marino & Neri 2022](https://doi.org/10.1007/s10231-022-01235-5), *New MRD codes from linear cutting blocking sets*; [Lia, Longobardi, Marino & Trombetti 2024](https://doi.org/10.1137/23m1574749), *Short Rank-Metric Codes and Scattered Subspaces*; [Blokhuis & Lavrauw 2000](https://doi.org/10.1023/a:1005283806897), *Scattered Spaces with Respect to a Spread in PG(n,q)*; [Bartoli, Csajbók, Marino & Trombetti 2021](https://doi.org/10.1002/jcd.21783), *Evasive subspaces*


### Multilinear Segre–Grassmann Minor Systems and Bounded-Degree Vanishing

`PaperLib.LinearAlgebra.LinearSet.SegreGrassmann` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearSet/SegreGrassmann.lean) · 35 public theorems · 9 definitions · 979 lines

This module develops the multilinear Segre–Grassmann minor system associated with an $m \times (rn)$ matrix $B$ over a field $E$, its partial derivative evaluation formulas, Giuzzi–Pepe's linear-section characterization on the $n$-fold coordinate Segre variety $\Sigma_{r, n} \subset \mathbb{P}_E(E^{\mathrm{Fin}\,n \to \mathrm{Fin}\,r})$, and the folklore bounded-degree homogeneous polynomial vanishing lemma over finite subfields.

**Main declarations**

- `Projectivization.segreCoordMap`, `Projectivization.segreVariety`, and their `_def` / `_apply` / `_iff` / multilinearity API (`segreCoordMap_ne_zero`, `segreCoordMap_update_add`, `segreCoordMap_update_smul`, `mem_segreVariety_iff`, `mk_segreCoordMap_mem_segreVariety`).
- `Projectivization.coordBlockVec`, `Projectivization.coordSpan`, `Projectivization.augmentedBlockMatrix`, `Projectivization.formalAugmentedMatrix`, `Projectivization.minorPoly`: block-augmented matrices and $(m + n)$-minor polynomials.
- `Projectivization.eval_minorPoly`, `Projectivization.isHomogeneous_minorPoly`, `Projectivization.eval_minorPoly_update_add`, `Projectivization.eval_minorPoly_update_smul`, `Projectivization.minorLinearForm`, `Projectivization.eval_minorPoly_eq_minorLinearForm_segreCoordMap`, `Projectivization.mem_zeroLocus_minorPoly_iff_minorLinearForm`, `Projectivization.minorHyperplaneForm`, `Projectivization.forall_eval_minorPoly_eq_zero_iff_minorHyperplaneForm`, `Projectivization.forall_eval_minorPoly_eq_zero_iff`: Giuzzi–Pepe linear-section factorization, maximal-rank hyperplane section, and exact intersection criterion.
- `Projectivization.eval_pderiv_minorPoly`, `Projectivization.forall_eval_pderiv_minorPoly_eq_zero_iff`, `Projectivization.forall_eval_pderiv_minorPoly_pair_eq_zero_iff`: partial derivative evaluation formulas and block-vanishing equivalences.
- `Projectivization.eval_eq_zero_of_isHomogeneous_of_deg_le_card`, `Projectivization.eval_eq_zero_of_isHomogeneous_of_deg_le_card_of_ne_zero`: bounded-degree homogeneous vanishing lemma for $\mathbb{F}_q$-subspaces $U$ with $\dim_E \langle U \rangle_E = \dim_F U$.
- `Projectivization.exists_nontrivial_segre_minor_witness_gf4`, `Projectivization.exists_nontrivial_vanishing_witness_gf4`: concrete witnesses over `ZMod 2` and `GaloisField 2 2`.

**Sources**: [Lunardon, Marino, Polverino & Trombetti 2013](https://doi.org/10.1007/s10801-013-0468-3), *Maximum scattered linear sets of pseudoregulus type and the Segre variety $\mathcal{S}_{n,n}$*; [Csajbók, Marino & Polverino 2018](https://doi.org/10.1016/j.jcta.2018.03.007), *Classes and equivalence of linear sets in PG(1,q)*; [Polverino 2009](https://doi.org/10.1016/j.disc.2009.04.007), *Linear sets in finite projective spaces*; [Lavrauw & Van de Voorde 2015](https://doi.org/10.1090/conm/632/12633), *Field reduction and linear sets in finite geometry*; [Alon 1999](https://doi.org/10.1017/s0963548398003411), *Combinatorial Nullstellensatz*; [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*; [Schwartz 1980](https://doi.org/10.1145/322217.322225), *Fast Probabilistic Algorithms for Verification of Polynomial Identities*


### Szőnyi's Modulo-`p` Theorem and Interval Bounds for Small Minimal Planar Blocking Sets

`PaperLib.LinearAlgebra.LinearSet.SmallBlockingModulo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearSet/SmallBlockingModulo.lean) · 5 public theorems · 9 definitions · 1,267 lines

Modulo-`p` line-intersection congruence and sharp size interval bounds for small minimal `2`-blocking sets in finite projective planes `ℙ K V` (`Module.finrank K V = 3`), proved under standard Lean axioms via bivariate Rédei polynomials and projective line double counting.

**Main declarations**

- `Projectivization.ringChar_dvd_line_inter_ncard_sub_one_of_small_minimal`: divisibility form `ringChar K ∣ ((L : Set (ℙ K V)) ∩ B).ncard - 1` of Szőnyi's modulo-`p` theorem for small minimal `2`-blocking sets `B ⊆ ℙ K V` (`Module.finrank K V = 3`, `2 * B.ncard < 3 * (Nat.card K + 1)`).
- `Projectivization.line_inter_ncard_modEq_one_of_small_minimal`: congruence form `((L : Set (ℙ K V)) ∩ B).ncard ≡ 1 [MOD ringChar K]` of Szőnyi's modulo-`p` theorem.
- `Projectivization.exists_pow_small_minimal_blockingSet_bounds`: Szőnyi's interval bound for nontrivial small minimal `2`-blocking sets (`Nat.card K + 1 < B.ncard`), producing an exponent `e ≥ 1` (`s = ringChar K ^ e`) with uniform `s`-divisibility of line excesses, lower bound `Nat.card K ≤ (s + 2) * (B.ncard - (Nat.card K + 1))`, quadratic inequality `(Nat.card K * s + 1) * B.ncard < B.ncard ^ 2 + Nat.card K ^ 2 * s`, and radical upper bound when `4 * Nat.card K ^ 2 * s ≤ (Nat.card K * s + 1) ^ 2`.
- `Projectivization.exists_baer_subplane_four_counterexample_radical`: Baer subplane witness in `ℙ (GaloisField 2 2) (Fin 3 → GaloisField 2 2)` (`PG(2, 4)`) of size `7` satisfying the quadratic inequality at `e = 1` while violating the radical bound for every `e ≥ 1`.
- `Projectivization.exists_small_minimal_line_mod_three_witness`: odd-characteristic witness in `ℙ (ZMod 3) (Fin 3 → ZMod 3)` (`PG(2, 3)`) realizing both congruence classes `1` and `4` modulo `3` and witnessing sharpness of `Nat.card K + 1 < B.ncard`.

**Sources**: [Szőnyi 1997](https://doi.org/10.1006/ffta.1996.0176), *Blocking Sets in Desarguesian Affine and Projective Planes*; [Blokhuis 1994](https://doi.org/10.1007/bf01305953), *On the size of a blocking set in PG(2, p)*; [Sziklai 2008](https://doi.org/10.1016/j.jcta.2008.01.006), *On small blocking sets and their linearity*; [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*


### Storme–Sziklai Rédei-Type Direction Theorem in Higher-Dimensional Affine Spaces

`PaperLib.LinearAlgebra.LinearSet.StormeSziklai` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearSet/StormeSziklai.lean) · 21 public theorems · 3 definitions · 759 lines

Let `F` be a finite field of characteristic `p = ringChar F`, prime-field degree `h` (`Nat.card F = p ^ h`), and cardinality `q = Nat.card F = p ^ h`, and let `V` be a finite-dimensional `F`-vector space of dimension `n = Module.finrank F V ≥ 2` (modeling the affine space `AG(n, q)` with hyperplane at infinity `ℙ F V`).

**Main declarations**

- `Projectivization.affineLine`: the affine line `{w : V | w - v ∈ P.submodule}` through `v : V` in direction `P : ℙ F V`.
- `Projectivization.HasAffineLineMultiplicityDvd`, `Projectivization.IsMaxAffineDirectionPrimePow`: divisibility of all affine-line intersection sizes along determined directions and maximality of the prime-power exponent `e`.
- `Projectivization.storme_sziklai_line_multiplicity`: Storme–Sziklai (2001, Theorem 9) theorem on non-determined directions (`ncard = 1`) and `1 ≤ e`, `e ∣ h` for the maximal prime-power multiplicity exponent `e`.
- `Projectivization.storme_sziklai_subfield_affineSubspace`: Storme–Sziklai (2001, Corollary 10) theorem establishing `K`-affine-subspace structure when `2 < p ^ e`.
- `Projectivization.storme_sziklai_submodule_of_zero_mem`, `Projectivization.storme_sziklai_isLinearOver_frobeniusPow`: submodule (`0 ∈ S`) and intermediate-field linearity consequences over `E / F` (`2 < Nat.card F`).
- `Projectivization.storme_sziklai_planar_graph`, `Projectivization.exists_not_affineSubspace_at_threshold_fin_three_zmod_three`, `Projectivization.exists_not_affineSubspace_char_two_fin_three`: planar (`n = 2`) base case and hypothesis-sharpness counterexamples.

**Sources**: [Storme & Sziklai 2001](https://doi.org/10.1023/a:1012724219499), *Linear Point Sets and Rédei Type k-blocking Sets in PG(n, q)*; [Blokhuis, Ball, Brouwer et al. 1999](https://doi.org/10.1006/jcta.1998.2915), *On the Number of Slopes of the Graph of a Function Defined on a Finite Field*; [Ball 2003](https://doi.org/10.1016/j.jcta.2003.09.006), *The number of directions determined by a function over a finite field*; [Ball 2007](https://doi.org/10.1007/s10623-007-9108-z), *On the graph of a function in many variables over a finite field*


### Subfield-Linearity of Affine Point Sets via One-Dimensional Slice Reduction

`PaperLib.LinearAlgebra.LinearSet.SubfieldSetSlice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearSet/SubfieldSetSlice.lean) · 13 public theorems · 2 definitions · 1,416 lines

Given a finite field `F` (`p = ringChar F`, `q = Nat.card F`), a finite-dimensional `F`-vector space `V` with `2 ≤ finrank F V`, and `S ⊆ V` of size `q ^ (finrank F V - 1)` omitting a direction, let `e` be maximal such that `p ^ e` divides all affine-line counts along `affineDirectionSet F S`. When `2 < p ^ e`, `S` is a `K`-affine subspace for a subfield `K : Subfield F` of size `p ^ e` (Storme–Sziklai 2001, Corollary 10; Ball 2008).

**Public declarations** (extracted from source; the module docstring lists none)

`scalarStabilizerSubfield`, `mem_scalarStabilizerSubfield`, `submoduleOfScalarStabilizer`, `mem_submoduleOfScalarStabilizer`, `exists_slice_controlling_scalar_homogeneity`, `exists_notMem_affineDirectionSet_of_dvd`, `exists_addSubgroup_stabilizer_of_zero_mem`, `exists_subfield_affineSubspace_of_two_lt_primePow`, `exists_subfield_affineSubspace_of_primePow_dvd`, `exists_prime_pow_card_and_dvd_of_two_lt_primePow`, `ground_scalarStabilizerSubfield_gf4`, `ground_proper_subfield_frobenius_gf9`, `sharpness_two_lt_primePow`, `sharpness_maximality_exponent`, `sharpness_primePow_divisibility`

**Sources**: [Storme & Sziklai 2001](https://doi.org/10.1023/a:1012724219499), *Linear Point Sets and Rédei Type k-blocking Sets in PG(n, q)*; [Ball 2007](https://doi.org/10.1007/s10623-007-9108-z), *On the graph of a function in many variables over a finite field*


### Polverino's Trace-Sesquilinear Duality for Linear Sets

`PaperLib.LinearAlgebra.LinearSet.TraceDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearSet/TraceDuality.lean) · 30 public theorems · 2 definitions · 753 lines

This module develops Polverino's trace-sesquilinear duality for a field extension `E / F` and an `E`-vector space `V` equipped with a `ρ`-sesquilinear form `B : V →ₛₗ[ρ] V →ₗ[E] E` (`ρ : E →+* E` compatible with `ρF : F →+* F` via `algebraMap F E ∘ ρF = ρ ∘ algebraMap F E`).

**Main declarations**

- `LinearMap.traceComposeSesqForm`: trace-composed `ρF`-sesquilinear form `(u, v) ↦ Algebra.trace F E (B u v)`.
- `LinearMap.separatingLeft_traceComposeSesqForm`, `LinearMap.separatingRight_traceComposeSesqForm`, `LinearMap.nondegenerate_traceComposeSesqForm`: nondegeneracy transfer under nonzero trace.
- `LinearMap.isRefl_traceComposeSesqForm_of_isEpsilonHermitian`, `LinearMap.isSymm_traceComposeSesqForm`, `LinearMap.isRefl_traceComposeSesqForm_of_isSymm`, `LinearMap.isAlt_traceComposeSesqForm`, `LinearMap.isRefl_traceComposeSesqForm_of_isAlt`: symmetry, alternation, and reflexivity transfer.
- `LinearMap.orthogonalBilin_traceComposeSesqForm_restrictScalars`, `LinearMap.orthogonalBilin_flip_traceComposeSesqForm_restrictScalars`: `R^{τ'} = R^τ` (and its flipped companion) for every `E`-subspace `R`.
- `LinearMap.finrank_orthogonalBilin_add_finrank_eq`, `LinearMap.finrank_orthogonalBilin_traceComposeSesqForm_add_finrank_eq`, `LinearMap.orthogonalBilin_flip_orthogonalBilin_traceComposeSesqForm`, `LinearMap.orthogonalBilin_orthogonalBilin_traceComposeSesqForm`: codimension and double orthogonal formulas.
- `LinearMap.finrank_inf_orthogonalBilin_traceComposeSesqForm_add`, `LinearMap.finrank_inf_orthogonalBilin_traceComposeSesqForm_sub_int`: Polverino's intersection dimension identity (`ℕ` and `ℤ` forms).
- `LinearMap.smul_mem_orthogonalBilin_traceComposeSesqForm_of_forall_smul_mem`, `LinearMap.forall_smul_mem_orthogonalBilin_traceComposeSesqForm_iff`, `LinearMap.forall_smul_mem_orthogonalBilin_traceComposeSesqForm_iff_of_finite`: intermediate-field linearity preservation under trace duality.
- `LinearMap.dotProductBilinForm`: canonical coordinate dot-product bilinear form on `Fin r → E`, plus positive and negative witnesses on `Fin 2 → GaloisField 2 2` over `ZMod 2`.

**Sources**: [Polverino 2009](https://doi.org/10.1016/j.disc.2009.04.007), *Linear sets in finite projective spaces*; [Lavrauw & Van de Voorde 2015](https://doi.org/10.1090/conm/632/12633), *Field reduction and linear sets in finite geometry*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Hirschfeld 1998](https://doi.org/10.1093/oso/9780198502951.001.0001), *Projective Geometries over Finite Fields*


### Prime-Characteristic Line Multiplicity Under the Storme–Sziklai Direction Bound

`PaperLib.LinearAlgebra.LinearSet.WeightRedeiProj` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearSet/WeightRedeiProj.lean) · 12 public theorems · 5 definitions · 1,399 lines

Let `F` be a finite field of characteristic `p = ringChar F` and cardinality `q = Nat.card F`, and let `V` be a finite-dimensional `F`-vector space of dimension `n = Module.finrank F V ≥ 2`. For a point set `S ⊆ V` of size `S.ncard = q ^ (n - 1)` with projective direction set `D = Projectivization.affineDirectionSet F S ⊆ ℙ F V`, Storme and Sziklai (2001, Theorem 9) showed that whenever `D` satisfies the strict Rédei-type bound `2 * D.ncard < (q + 3) * q ^ (n - 2) + 2 * Projectivization.qSum q (n - 2)`, every affine line in a determined direction `R ∈ D` meets `S` in a multiple of `p` points (`HasDirLineMultiplicityDvd F (ringChar F) S`).

**Main declarations**

- `LinearAlgebra.LinearSet.WeightRedeiProj.lineOnePointCarrier`
- `LinearAlgebra.LinearSet.WeightRedeiProj.lineOnePointPeriodSubmodule`
- `LinearAlgebra.LinearSet.WeightRedeiProj.hasAffineLineMultiplicityDvd_ringChar_of_direction_bound`
- `LinearAlgebra.LinearSet.WeightRedeiProj.parabolicCylinderThree`
- `LinearAlgebra.LinearSet.WeightRedeiProj.hyperbolicParaboloidTwo`
- `LinearAlgebra.LinearSet.WeightRedeiProj.sharpness_direction_bound_fin_three_zmod_three`
- `LinearAlgebra.LinearSet.WeightRedeiProj.sharpness_direction_bound_fin_three_zmod_two`
- `LinearAlgebra.LinearSet.WeightRedeiProj.sharpness_direction_bound_planar_zmod_three`
- `LinearAlgebra.LinearSet.WeightRedeiProj.sharpness_cardinality_hyp_fin_two_zmod_three`

**Sources**: [Storme & Sziklai 2001](https://doi.org/10.1023/a:1012724219499), *Linear Point Sets and Rédei Type k-blocking Sets in PG(n, q)*; [Ball 2007](https://doi.org/10.1007/s10623-007-9108-z), *On the graph of a function in many variables over a finite field*; [Szőnyi 1996](https://doi.org/10.1006/jcta.1996.0042), *On the Number of Directions Determined by a Set of Points in an Affine Galois Plane*; [Blokhuis, Brouwer & Szőnyi 1995](https://doi.org/10.1016/0097-3165(95)90100-0), *The number of directions determined by a function f on a finite field*


### Planar Rédei Slices and Hyperplane Pencils for Affine Direction Sets

`PaperLib.LinearAlgebra.LinearSet.WeightRedeiStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearSet/WeightRedeiStep.lean) · 25 public theorems · 3 definitions · 1,222 lines

For a finite field `F` of cardinality `q = Nat.card F` and a finite-dimensional `F`-vector space `V`, this module develops the coordinate-free affine-coset, planar Rédei slice, and hyperplane pencil reductions underlying the Storme–Sziklai prime-characteristic line-multiplicity theorem in `PaperLib`:

1. **Affine subspace cosets (`affineSubspaceCoset`)**: cosets `{w : V | w - v ∈ H.submodule}` of projective subspaces `H : Projectivization.Subspace F V`, together with exact intersection counts `(S ∩ affineSubspaceCoset F v H).ncard = q ^ (Module.finrank F H.submodule - 1)` whenever `S.ncard = q ^ (Module.finrank F V - 1)` and `(H : Set (ℙ F V))` is not contained in `Projectivization.affineDirectionSet F S`.
2. **Planar Rédei slice lower bounds (`planar_two_mul_direction_ge_of_not_dvd`, `two_mul_ncard_sdiff_ge_of_slice_secant`, `one_le_ncard_sdiff_of_slice_one`)**: reducing any `2`-dimensional affine slice with a `1`-point direction and a non-`ringChar F`-divisible secant line to `FiniteField.case_s_eq_one_bound`.
3. **Hyperplane pencils through a determined direction (`directionContainedHyperplanes`, `directionContainedHyperplanes_nonempty`, `ncard_dirLine_eq_of_unique_contained_hyperplane`)**: double counting point-hyperplane incidences across all `qSum q (n - 1)` projective hyperplanes through `R ∈ D` to prove that at least one hyperplane through `R` lies wholly in `D`, and deducing shift invariance of `R`-line multiplicities along `H₀.submodule` when `H₀` is unique.

**Main declarations**

- `LinearAlgebra.LinearSet.WeightRedeiStep.affineSubspaceCoset`
- `LinearAlgebra.LinearSet.WeightRedeiStep.ncard_inter_dirLine_eq_one_of_notMem`
- `LinearAlgebra.LinearSet.WeightRedeiStep.ncard_inter_affineSubspaceCoset_eq_pow_of_not_subset`
- `LinearAlgebra.LinearSet.WeightRedeiStep.planar_two_mul_direction_ge_of_not_dvd`
- `LinearAlgebra.LinearSet.WeightRedeiStep.two_mul_ncard_sdiff_ge_of_slice_secant`
- `LinearAlgebra.LinearSet.WeightRedeiStep.directionContainedHyperplanes`
- `LinearAlgebra.LinearSet.WeightRedeiStep.directionContainedHyperplanes_nonempty`
- `LinearAlgebra.LinearSet.WeightRedeiStep.ncard_dirLine_eq_of_unique_contained_hyperplane`

**Sources**: [Storme & Sziklai 2001](https://doi.org/10.1023/a:1012724219499), *Linear Point Sets and Rédei Type k-blocking Sets in PG(n, q)*; [Szőnyi 1996](https://doi.org/10.1006/jcta.1996.0042), *On the Number of Directions Determined by a Set of Points in an Affine Galois Plane*; [Blokhuis, Brouwer & Szőnyi 1995](https://doi.org/10.1016/0097-3165(95)90100-0), *The number of directions determined by a function f on a finite field*


