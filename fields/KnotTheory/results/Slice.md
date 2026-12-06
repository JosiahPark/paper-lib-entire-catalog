# Slice

Area `PaperLib.KnotTheory.Slice` of DeepMind's PaperLib: 15 modules, 483 public theorems, 115 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AmbientIsotopy` | 71 | Circle Reparametrization, Collar Damping, Ambient Isotopy, and Slice Connected Sums |
| `ConcordanceComplement` | 17 | Complements of Smooth Concordances and Boundary Inclusions |
| `ConcordanceFlow` | 8 | Ambient Tangential Concordance Flows |
| `CriticalGraphChart` | 1 | Local Punctured Graph Chart at a Non-Maximal Critical Point |
| `DepthFunction` | 8 | Boundary-Transverse Ambient Depth Functions for Smooth Seifert Surfaces |
| `FoxMilnor` | 76 | The Fox–Milnor Theorem, Robertello's Determinant Theorem, and Signature Obstructions |
| `GordonRibbon` | 7 | Gordon's Fundamental-Group Lemma for Ribbon Concordances |
| `Metabolic` | 77 | Metabolic Seifert Matrices, Algebraic Sliceness, and Algebraic Concordance |
| `PuncturedGraphModel` | 15 | Punctured Graph-Box Superlevel Model and Seifert--van Kampen Surjectivity |
| `RibbonConcordance` | 76 | Ribbon Concordance of Knots |
| `RibbonSurjectivity` | 4 | Fundamental-Group Surjectivity for Ribbon Concordances |
| `SeifertPushing` | 35 | Pushing Smooth Seifert Surfaces into the Ball and the Slice–Seifert Genus Bound |
| `ShakeGenus` | 28 | Meridian Twist Framing Shift, Zero-Framed Neighborhoods, and the Zero-Shake Genus |
| `SliceTorus` | 45 | Slice-Torus Invariants and Conway Mutation Invariance |
| `TwistedAlexanderMilnor` | 15 | Lin–Wada–Kirk–Livingston Twisted Alexander Polynomials, Fox–Milnor Norms, and Monodromy Monicity |

### Circle Reparametrization, Collar Damping, Ambient Isotopy, and Slice Connected Sums

`PaperLib.KnotTheory.Slice.AmbientIsotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Slice/AmbientIsotopy.lean) · 71 public theorems · 13 definitions · 973 lines

This module develops the geometric invariance and concordance-sum foundations of slice knot theory on top of `TauCeti.KnotTheory.Slice` and `PaperLib.KnotTheory.Concordance.ConnectedSum.Concordance`:

1. **Circle lifting, equal-image reparametrization, and unoriented knots**: `Circle.exp` is a $C^k$ local diffeomorphism (`1 ≤ k`), inducing `TauCeti.addCircleDiffeomorphCircle`, real lifts of smooth circle diffeomorphisms, unique equal-image reparametrization, and canonical descent of sliceness and slice genera to `TauCeti.UnorientedSmoothCircleEmbedding`.
2. **Collar damping and ambient isotopy**: `TauCeti.ballCollar` is a $C^k$ local diffeomorphism via `TauCeti.ballCollarDiffeomorph`, and radial collar damping extends any sphere diffeotopy to `TauCeti.Diffeotopy.closedBallDiffeomorph`, proving ambient-isotopy invariance and non-vacuity.
3. **Concordance forgetfulness and connected sums**: smooth concordance in $S^n$ implies topological concordance with model $\mathbb{R}^{n - 1}$ and preserves topological sliceness, and for $2 \le n$ every knot is ambient isotopic to a representative `K'` in connected-sum position with `K' # (-K'^m)` smoothly slice.

**Main declarations**

- **Circle lifting & unoriented slice invariants**: `TauCeti.isImmersion_circleExp`, `TauCeti.isLocalDiffeomorph_circleExp`, `TauCeti.addCircleDiffeomorphCircle`, `Diffeomorph.exists_circle_lift`, `TauCeti.SmoothCircleEmbedding.existsUnique_diffeomorph_of_range_eq`, `TauCeti.SmoothCircleEmbedding.range_eq_iff_exists_compDiffeomorph`, `TauCeti.isSmoothlySlice_compDiffeomorph_iff`, `TauCeti.isTopologicallySlice_compDiffeomorph_iff`, `TauCeti.sliceGenus_compDiffeomorph`, `TauCeti.topologicalSliceGenus_compDiffeomorph`, `TauCeti.isSmoothlySlice_congr_range`, `TauCeti.isTopologicallySlice_congr_range`, `TauCeti.UnorientedSmoothCircleEmbedding.iInf_forgetOrientation_eq`, `TauCeti.UnorientedSmoothCircleEmbedding.iInf_forgetOrientation_congr_range`, `TauCeti.UnorientedSmoothCircleEmbedding.IsSmoothlySlice`, `TauCeti.UnorientedSmoothCircleEmbedding.isSmoothlySlice_iff_exists`, `TauCeti.UnorientedSmoothCircleEmbedding.IsTopologicallySlice`, `TauCeti.UnorientedSmoothCircleEmbedding.isTopologicallySlice_iff_exists`, `TauCeti.UnorientedSmoothCircleEmbedding.sliceGenus`, `TauCeti.UnorientedSmoothCircleEmbedding.topologicalSliceGenus`.
- **Collar damping & ambient isotopy**: `TauCeti.ballCollarDiffeomorph`, `TauCeti.isLocalDiffeomorph_ballCollar`, `TauCeti.Diffeotopy.closedBallDiffeomorph`, `TauCeti.SliceSurfaceData.mapDiffeotopy`, `TauCeti.SmoothSliceSurface.mapDiffeotopy`, `TauCeti.TopologicalSliceSurface.mapDiffeotopy`, `TauCeti.SmoothEmbedding.SmoothAmbientIsotopic.isSmoothlySlice_iff`, `TauCeti.SmoothEmbedding.SmoothAmbientIsotopic.isTopologicallySlice_iff`, `TauCeti.SmoothEmbedding.SmoothAmbientIsotopic.sliceGenus_eq`, `TauCeti.SmoothEmbedding.SmoothAmbientIsotopic.topologicalSliceGenus_eq`, `TauCeti.not_isSmoothSliceDisc_const_zero`, `TauCeti.not_isTopologicalSliceDisc_const_zero`.
- **Concordance forgetfulness & connected sums**: `TauCeti.SmoothEmbedding.Concordant.topologicallyConcordant`, `TauCeti.SmoothEmbedding.Concordant.isTopologicallySlice_iff`, `SmoothCircleEmbedding.exists_smoothAmbientIsotopic_isSmoothlySlice_connectedSum_reverseMirror`.

**Literature-linked results**

- *theorem, exact match* — Every smooth knot K in S^n (n ≥ 2) is ambient isotopic to a representative K' in connected-sum position such that K' # (-K'^m) is smoothly slice. (1 declaration; Fox & Milnor 1966)
- *theorem, close match* — Smooth ambient-isotopy invariance of smooth sliceness and smooth/topological slice genera via radial ball diffeomorphism extension. (3 declarations; Hirsch 1976)

**Sources**: [Fox & Milnor 1966](https://doi.org/10.18910/7307), *Singularities of 2-spheres in 4-space and cobordism of knots*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*


### Complements of Smooth Concordances and Boundary Inclusions

`PaperLib.KnotTheory.Slice.ConcordanceComplement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Slice/ConcordanceComplement.lean) · 17 public theorems · 11 definitions · 437 lines

This module develops the topological complement `F.compl` of a smooth collared concordance `F : TauCeti.SmoothEmbedding.Concordance f g` inside the closed ambient cylinder `N × I` (`I = unitInterval`), together with its bottom and top boundary inclusions and homotopy-equivalence criteria for product and ambient-diffeotopy concordances:

1. **Concordance complement and boundary inclusions**: for any `C^n` smooth concordance `F : Concordance f g`, we define `F.complSet : Set (N × I)` and `F.compl := ↥F.complSet`, prove that its `t = 0` and `t = 1` slices coincide with `(Set.range f)ᶜ` and `(Set.range g)ᶜ` respectively (via `IsCollaredTrack`), and bundle the continuous bottom and top inclusions `F.complInclBottom : C(↥(Set.range f)ᶜ, F.compl)` and `F.complInclTop : C(↥(Set.range g)ᶜ, F.compl)`.
2. **Product concordances**: for `Concordance.refl f`, both boundary inclusions are homotopy equivalences (`complReflHomotopyEquivBottom`, `complReflHomotopyEquivTop`) via straight-line deformation retractions in `unitInterval`, inducing bijections on `FundamentalGroup`.
3. **Ambient diffeotopy concordances**: for `Concordance.ofDiffeotopy hn Φ f`, the levelwise diffeotopy induces a homeomorphism `complOfDiffeotopyHomeomorph` from `(Concordance.refl f).compl` to `(Concordance.ofDiffeotopy hn Φ f).compl`, yielding homotopy equivalences from both boundary complements (`complOfDiffeotopyHomotopyEquivBottom`, `complOfDiffeotopyHomotopyEquivTop`) and bijectivity of the induced maps on `FundamentalGroup`.

**Main declarations**

- `TauCeti.SmoothEmbedding.Concordance.complSet`, `compl`, `mem_complSet_iff`, `mem_complSet_zero_iff`, `mem_complSet_one_iff`, `complInclBottom`, `complInclTop`.
- `KnotTheory.Slice.complReflHomotopyEquivBottom`, `complReflHomotopyEquivTop`, `bijective_fundamentalGroup_map_complInclBottom_refl`, `bijective_fundamentalGroup_map_complInclTop_refl`.
- `KnotTheory.Slice.complOfDiffeotopyHomeomorph`, `complOfDiffeotopyHomotopyEquivBottom`, `complOfDiffeotopyHomotopyEquivTop`, `bijective_fundamentalGroup_map_complInclBottom_ofDiffeotopy`, `bijective_fundamentalGroup_map_complInclTop_ofDiffeotopy`.

**Literature-linked results**

- *theorem, close match* — Induced π₁-bijections for the boundary inclusions of product and ambient-diffeotopy concordances. (3 declarations; Gordon 1981)

**Sources**: [Gordon 1981](https://doi.org/10.1007/bf01458281), *Ribbon concordance of knots in the 3-sphere*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*


### Ambient Tangential Concordance Flows

`PaperLib.KnotTheory.Slice.ConcordanceFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Slice/ConcordanceFlow.lean) · 8 public theorems · 17 definitions · 1,389 lines

This module constructs global ambient tangential flows on `S³ × ℝ` (where `S³ := Metric.sphere (0 : EuclideanSpace ℝ (Fin 4)) 1`) associated to a smooth collared concordance `F : TauCeti.SmoothEmbedding.Concordance K₀ K₁` between knots in `S³`, and deduces homotopy retraction theorems for superlevel complements of `F`.

**Main declarations**

- `KnotTheory.Slice.superlevelCompl`, `superlevelCompl_def`, `mem_superlevelCompl_iff`, `superlevelCompl_anti`, `isClosed_range_concordance`, `isOpen_superlevelCompl`: open superlevel complements `(S³ × (a, ∞)) \ range F` of a smooth concordance.
- `KnotTheory.Slice.exists_tangentialFlow_avoidingBalls`: existence of a continuous global ambient flow `Φ : ℝ → S³ × ℝ → S³ × ℝ` preserving `(Set.range F)ᶜ`, monotone in height, uniformly Lipschitz in time along the `S³` factor, and advancing height at unit speed outside `2`-dilated balls around critical points in `[a, b]`.
- `KnotTheory.Slice.exists_homotopy_retract_superlevelCompl_of_no_crit`: homotopy retraction of `superlevelCompl F a` into `superlevelCompl F b` across a regular slab `[a, b]`.
- `KnotTheory.Slice.exists_homotopy_retract_across_criticalLevel`: homotopy retraction of `superlevelCompl F t₂` into `superlevelCompl F t₀ ∪ ⋃ i, (V i \ range F)` across an isolated critical level `c` with finitely many critical points.

**Literature-linked results**

- *theorem, close match* — Ambient tangential Morse-height flows on S³ × ℝ preserving the complement of a smooth concordance, yielding superlevel homotopy retractions across regular slabs and isolated critical levels. (3 declarations; Milnor 1963; Gordon 1981)

**Sources**: [Milnor 1963](https://doi.org/10.1515/9781400881802), *Morse Theory*; [Gordon 1981](https://doi.org/10.1007/bf01458281), *Ribbon concordance of knots in the 3-sphere*


### Local Punctured Graph Chart at a Non-Maximal Critical Point

`PaperLib.KnotTheory.Slice.CriticalGraphChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Slice/CriticalGraphChart.lean) · 1 public theorems · 12 definitions · 893 lines

This module constructs the local punctured graph normal-form chart around a non-maximal critical point of the height function `F.height` of a smooth concordance `F : Concordance K₀ K₁` in `S³ × ℝ`, under standard Lean axioms. At a critical point `p₀` of `F.height`, the spatial differential of `F` into `S³ ⊂ ℝ⁴` is injective and orthogonal to `y₀ := ((F p₀).1 : ℝ⁴)`. Completing an orthonormal basis `{b₁, b₂}` of this tangent plane and `y₀` to an orthonormal frame `{y₀, b₁, b₂, b₃}` of `ℝ⁴`, the Inverse Function Theorem represents `F` locally as a graph `(φ, ψ)` over `B(0, ρ) ⊂ ℝ²` and straightens `V ∩ (Set.range F)ᶜ` onto the punctured box `B(0, ρ) × (((-δ₀, δ₀) × (-δ₀, δ₀)) \ {(0, 0)})` respecting `t = ψ(x) + w`, with `ψ(x*) > F.height p₀` for some `x* ∈ B(0, ρ)` since `p₀` is not a local maximum.

**Main declarations**

- `KnotTheory.Slice.exists_criticalGraphChart`: existence of the local punctured graph normal-form chart around any non-maximal critical point of `F.height`.

**Literature-linked results**

- *theorem, close match* — Local punctured graph normal-form chart around any non-maximal critical point of the height function of a smooth concordance in S³ × ℝ, constructed via the Inverse Function Theorem for handle-crossing π₁-surjectivity. (1 declaration; Gordon 1981; Lee 2012)

**Sources**: [Gordon 1981](https://doi.org/10.1007/bf01458281), *Ribbon concordance of knots in the 3-sphere*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*


### Boundary-Transverse Ambient Depth Functions for Smooth Seifert Surfaces

`PaperLib.KnotTheory.Slice.DepthFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Slice/DepthFunction.lean) · 8 public theorems · 4 definitions · 887 lines

Given a smooth knot `K : SmoothCircleEmbedding (𝓡 n) (sphere (0 : E) 1)` in the unit sphere of an `(n + 1)`-dimensional real inner product space `E` and a smooth Seifert surface `S : SeifertSurface K` embedded in `Sⁿ = ∂Dⁿ⁺¹`, radially pushing the interior of `S` into an inward collar of `Dⁿ⁺¹` requires an ambient smooth function `G : sphere (0 : E) 1 → ℝ` that is nonnegative on `S`, vanishes on `S` precisely along `∂S`, and has strictly positive inward normal derivative at every boundary point of `S`. This module defines `TauCeti.SeifertSurface.IsDepthFunction` and constructs such boundary-transverse ambient depth functions via local immersion slice charts and finite smooth partitions of unity on `Sⁿ`.

**Main declarations**

- `TauCeti.SeifertSurface.IsDepthFunction`, `TauCeti.SeifertSurface.isDepthFunction_iff`: predicate characterizing smooth ambient depth functions `G : sphere (0 : E) 1 → ℝ` that are nonnegative on `S`, vanish on `S` precisely along `∂S`, and have strictly positive inward normal derivative at every boundary point in every maximal-atlas half-plane chart.
- `TauCeti.SeifertSurface.IsDepthFunction.pos_of_not_mem_boundary`, `TauCeti.SeifertSurface.IsDepthFunction.inward_deriv_pos_extChartAt`: interior positivity and preferred-chart specialization of inward normal derivative positivity.
- `TauCeti.SeifertSurface.exists_isDepthFunction`, `TauCeti.SeifertSurface.depthFunction`, `TauCeti.SeifertSurface.isDepthFunction_depthFunction`: existence and canonical witness of a smooth boundary-transverse ambient depth function for any smooth Seifert surface `S`.
- `TauCeti.SeifertSurface.exists_isDepthFunction_and_not_isDepthFunction_hemisphere`: concrete non-vacuity and separation witnesses on the hemisphere Seifert disc of a great circle in `Sⁿ`.
- `TauCeti.exists_halfSpace_straightening_chart`, `TauCeti.exists_collar_shear_chart`: inverse- function-theorem half-plane boundary-straightening charts and ambient collar-shear charts underlying radial pushing of smooth Seifert surfaces.

**Literature-linked results**

- *theorem, close match* — Existence of smooth boundary-transverse ambient depth functions via partitions of unity and local half-space / collar straightening charts. (3 declarations; Lee 2012; Hirsch 1976)

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*


### The Fox–Milnor Theorem, Robertello's Determinant Theorem, and Signature Obstructions

`PaperLib.KnotTheory.Slice.FoxMilnor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Slice/FoxMilnor.lean) · 76 public theorems · 2 definitions · 944 lines

This module establishes the polynomial, determinant, and signature obstructions to metabolicity and algebraic sliceness of Seifert matrices together with explicit genus-one knot Seifert matrix witnesses separating these invariants, building on `PaperLib.KnotTheory.Slice.Metabolic`, `TauCeti.KnotTheory.SeifertMatrix.Alexander`, `TauCeti.KnotTheory.Signature`, and `TauCeti.KnotTheory.TristramLevine.Averaged`:

1. **Fox–Milnor factorization**: `Δ_V(T) = f(T) f(T⁻¹)` with `f(T) = det(T A - Bᵀ)` and `f(1)² = 1` when `det(V - Vᵀ) = ±1`.
2. **Robertello's determinant theorem**: `Δ_V(-1)` is a square, and `Δ_V(-1) = (2k + 1)² ≡ 1` modulo `8` when `det(V - Vᵀ) = ±1`.
3. **Signature obstructions**: vanishing of `tristramLevineSignature` away from Alexander roots, S-equivalence invariance and slice vanishing of `Matrix.signature` over linearly ordered fields, and global unit-circle vanishing and concordance invariance of `averagedTristramLevineSignature`.
4. **Concrete `2 × 2` witnesses**: the stevedore knot `6₁`, right-handed trefoil `3₁`, figure-eight knot `4₁` (`σ_ω = 0` everywhere on `Circle` without algebraic sliceness), and a singular metabolic matrix witnessing the necessity of nonsingularity.

**Main declarations**

- `alexander_eq_mul_invert_of_toBlocks₁₁_eq_zero`, `alexander_eq_mul_invert_of_det_sq_eq_one`, `IsMetabolicSeifertMatrix.exists_alexander_eq_mul_invert`, `IntegralSquareMatrix.IsAlgebraicallySlice.exists_alexander_eq_mul_invert`: the Fox–Milnor factorization theorem.
- `isSquare_eval₂_neg_one_of_eq_mul_invert`, `eval₂_neg_one_modEq_two_eval₂_one`, `IsMetabolicSeifertMatrix.eval₂_neg_one_alexander_modEq_eight`, `IntegralSquareMatrix.IsAlgebraicallySlice.eval₂_neg_one_alexander_modEq_eight`: Robertello's determinant square and modulo-`8` theorem.
- `IsMetabolicSeifertMatrix.tristramLevineSignature_eq_zero`, `IntegralSquareMatrix.IsAlgebraicallySlice.tristramLevineSignature_eq_zero`, `IsMetabolicSeifertMatrix.signature_eq_zero`, `IntegralSquareMatrix.SEquivalent.signature_eq`, `IntegralSquareMatrix.IsAlgebraicallySlice.signature_eq_zero`, `IntegralSquareMatrix.IsAlgebraicallySlice.averagedTristramLevineSignature_eq_zero`, `IntegralSquareMatrix.AlgebraicallyConcordant.averagedTristramLevineSignature_eq`: classical, Tristram–Levine, and averaged Tristram–Levine signature obstructions.
- `alexander_map_eq_zero_iff_of_injective`, `alexander_map_castRingHom_eq_zero_iff`, `alexander_map_intCast_eq_zero_iff`, `alexander_neg_eq_zero_iff`, `alexander_fromBlocks_zero_ne_zero`, `IntegralSquareMatrix.alexander_neg_eq_zero_iff`, `IntegralSquareMatrix.alexander_orthogonalSum_ne_zero`: algebraic nonvanishing of Alexander polynomials under injective base change, negation, and block-diagonal / orthogonal sums.
- `stevedoreSeifertMatrix`, `singularMetabolicMatrix`, `not_isAlgebraicallySlice_trefoilSeifertMatrix`, `tristramLevineSignature_figureEightSeifertMatrix_eq_zero`, `not_isAlgebraicallySlice_figureEightSeifertMatrix`: concrete `2 × 2` Seifert matrix witnesses.

**Literature-linked results**

- *theorem, exact match* — Fox–Milnor theorem: the Alexander polynomial of any metabolic or algebraically slice Seifert matrix factors as Δ_V(t) = f(t) f(t⁻¹) with f(1)² = 1 when det(V - Vᵀ) = ±1. (6 declarations; Fox & Milnor 1966)
- *theorem, exact match* — Robertello's determinant theorem: for metabolic or algebraically slice knot Seifert matrices, Δ_V(-1) is an odd square and satisfies Δ_V(-1) ≡ 1 (mod 8). (4 declarations; Robertello 1965)
- *theorem, exact match* — Murasugi signature obstruction: the signature vanishes for metabolic and algebraically slice Seifert matrices (when V + Vᵀ is nonsingular) and is S-equivalence invariant. (3 declarations; Murasugi 1965)
- *theorem, exact match* — Tristram–Levine signature obstructions to algebraic sliceness away from Alexander roots and global unit-circle vanishing / concordance invariance of averaged Tristram–Levine signatures. (4 declarations; Tristram 1969; Levine 1969)

**Sources**: [Fox & Milnor 1966](https://doi.org/10.18910/7307), *Singularities of 2-spheres in 4-space and cobordism of knots*; [Robertello 1965](https://doi.org/10.1002/cpa.3160180309), *An invariant of knot cobordism*; [Murasugi 1965](https://doi.org/10.1090/s0002-9947-1965-0171275-5), *On a Certain Numerical Invariant of Link Types*; [Tristram 1969](https://doi.org/10.1017/s0305004100044947), *Some cobordism invariants for links*; [Levine 1969](https://doi.org/10.1007/bf01404613), *Invariants of knot cobordism*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*


### Gordon's Fundamental-Group Lemma for Ribbon Concordances

`PaperLib.KnotTheory.Slice.GordonRibbon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Slice/GordonRibbon.lean) · 7 public theorems · 0 definitions · 193 lines

Flags: 1 result depend on megatheorems

This module formalizes **Gordon's fundamental-group theorem for ribbon concordances** (C. McA. Gordon, *Ribbon concordance of knots in the 3-sphere*, Math. Ann. 257 (1981), 157–170, Lemma 3.1), together with its combined `@[megatheorem_corollary]` and unconditional base-case and hypothesis-sharpness witnesses proved under standard Lean axioms:

1. **Injectivity from the bottom knot** (`gordon_ribbonConcordance_pi1_injective`): for any smooth ribbon concordance `F : Concordance K₀ K₁` between knots in `S³`, the bottom boundary inclusion `F.complInclBottom : (S³ \ K₀) ↪ F.compl` induces an injective homomorphism on `π₁` (registered as a published external megatheorem pillar).
2. **Surjectivity from the top knot** (`gordon_ribbonConcordance_pi1_surjective`): for any smooth ribbon concordance `F : Concordance K₀ K₁` between knots in `S³`, the top boundary inclusion `F.complInclTop : (S³ \ K₁) ↪ F.compl` induces a surjective homomorphism on `π₁`, proved unconditionally under standard Lean axioms via `PaperLib.KnotTheory.Slice.RibbonSurjectivity`.
3. **Combined statement** (`gordon_ribbonConcordance_pi1`): packages both maps together as a `@[megatheorem_corollary]`.
4. **Base cases and sharpness under standard Lean axioms**:
- Unconditional `π₁`-bijectivity for `Concordance.refl rightHandedTrefoil` (both bottom and top) and for any ambient diffeotopy concordance `Concordance.ofDiffeotopy` in `S³`.
- Sharpness of the concordance-complement surjectivity direction: there is no surjective group homomorphism from `unknot.KnotGroup x₀` to `rightHandedTrefoil.KnotGroup x₁` (for any basepoints `x₀`, `x₁`), showing that a ribbon concordance cannot exist from `rightHandedTrefoil` to `unknot` unless the ambient complement is nontrivial, and separating abelian from non-abelian knot groups.
- Sharpness of the concordance-complement injectivity hypothesis: dropping the knot-tube removal (mapping `S³ \ rightHandedTrefoil` into `S³` itself) destroys `π₁`-injectivity.

**Main declarations**

- In `PaperLib.KnotTheory.Slice`:
- `gordon_ribbonConcordance_pi1_injective` (`public megatheorem`).
- `gordon_ribbonConcordance_pi1_surjective` (`theorem`, proved unconditionally under standard Lean axioms).
- `gordon_ribbonConcordance_pi1` (`@[megatheorem_corollary]`).
- Unmarked base-case and sharpness theorems (proved under standard Lean axioms): `bijective_fundamentalGroup_map_complInclBottom_refl_rightHandedTrefoil`, `bijective_fundamentalGroup_map_complInclTop_refl_rightHandedTrefoil`, `bijective_fundamentalGroup_map_complInclBottom_ofDiffeotopy_sphere3`, `not_surjective_hom_knotGroup_unknot_to_rightHandedTrefoil`, `not_injective_fundamentalGroup_map_rightHandedTrefoil_incl_sphere`.

**Literature-linked results**

- *theorem, exact match* — Published megatheorem pillar for Gordon's ribbon concordance π₁-injectivity theorem (proved in Gordon 1981 Lemma 3.1 using Gerstenhaber–Rothaus 1962 and residual finiteness of knot groups, Hempel 1987). (1 declaration; Gordon 1981; Hempel 1987; Gerstenhaber & Rothaus 1962)
- *theorem, exact match* — Gordon's ribbon concordance π₁-surjectivity (proved unconditionally under standard Lean axioms) and combined injectivity/surjectivity statement. (2 declarations; Gordon 1981)

**Sources**: [Gordon 1981](https://doi.org/10.1007/bf01458281), *Ribbon concordance of knots in the 3-sphere*; [Hempel 1987](https://doi.org/10.1515/9781400882083-018), *Residual finiteness for 3-manifolds*; [Gerstenhaber & Rothaus 1962](https://doi.org/10.1073/pnas.48.9.1531), *The solution of sets of equations in groups*


### Metabolic Seifert Matrices, Algebraic Sliceness, and Algebraic Concordance

`PaperLib.KnotTheory.Slice.Metabolic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Slice/Metabolic.lean) · 77 public theorems · 6 definitions · 996 lines

This module develops metabolic Seifert matrices over commutative rings and principal ideal domains together with Levine's algebraic sliceness and algebraic concordance relations on integral square matrices up to Trotter–Murasugi S-equivalence (`TauCeti.KnotTheory.SeifertMatrix.SEquivalence`):

1. **Block determinant**: `Matrix.det_fromBlocks_zero₁₁_same` over any commutative ring.
2. **Metabolic matrices and PID metabolizers**: `IsMetabolicSeifertMatrix`, size parity, and the isotropic direct-summand characterizations over principal ideal domains.
3. **Structural closure and witnesses**: closure under reindexing, congruence, ring maps, transpose, negation, orthogonal sums, `V ⊕ (-V)`, and enlargements, plus `Fin 2` witnesses.
4. **Algebraic sliceness and concordance**: `IsAlgebraicallySlice` and `AlgebraicallyConcordant` on `IntegralSquareMatrix`, S-equivalence invariance, and orthogonal-sum compatibility.

**Main declarations**

- `Matrix.det_fromBlocks_zero₁₁_same`: determinant `(-1) ^ Fintype.card κ * X.det * Y.det` of a `2 × 2` block matrix with zero top-left block on equal-sized finite index blocks.
- `TauCeti.KnotTheory.IsMetabolicSeifertMatrix`, `TauCeti.KnotTheory.isMetabolicSeifertMatrix_iff_exists_isCompl_free_metabolizer`, `TauCeti.KnotTheory.isMetabolicSeifertMatrix_iff_exists_isCompl_metabolizer`: metabolic Seifert matrices over commutative rings and their PID direct-summand characterizations.
- `TauCeti.KnotTheory.IntegralSquareMatrix.IsAlgebraicallySlice`, `TauCeti.KnotTheory.IntegralSquareMatrix.neg`, `TauCeti.KnotTheory.IntegralSquareMatrix.transpose`, `TauCeti.KnotTheory.IntegralSquareMatrix.orthogonalSum`, `TauCeti.KnotTheory.IntegralSquareMatrix.map_neg_intCast`, `TauCeti.KnotTheory.IntegralSquareMatrix.map_orthogonalSum_intCast`, `TauCeti.KnotTheory.IntegralSquareMatrix.AlgebraicallyConcordant`: algebraic sliceness, operations, entrywise cast maps, and algebraic concordance on `IntegralSquareMatrix`.

**Literature-linked results**

- *theorem, exact match* — Characterization of metabolic Seifert matrices via half-rank isotropic direct-summand metabolizers over PIDs and metabolicity of V ⊕ (-V). (2 declarations; Levine 1969; Levine 1969)
- *theorem, exact match* — S-equivalence invariance of algebraic sliceness and algebraic concordance. (2 declarations; Trotter 1962; Levine 1969)

**Sources**: [Levine 1969](https://doi.org/10.1007/bf02564525), *Knot cobordism groups in codimension two*; [Levine 1969](https://doi.org/10.1007/bf01404613), *Invariants of knot cobordism*; [Trotter 1962](https://doi.org/10.2307/1970369), *Homology of Group Systems with Applications to Knot Theory*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Livingston 2005](https://doi.org/10.1016/b978-044451452-3/50008-3), *A Survey of Classical Knot Concordance*


### Punctured Graph-Box Superlevel Model and Seifert--van Kampen Surjectivity

`PaperLib.KnotTheory.Slice.PuncturedGraphModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Slice/PuncturedGraphModel.lean) · 15 public theorems · 4 definitions · 775 lines

This module develops three pure-topology ingredients for fundamental-group surjectivity in handle-crossing and ribbon-concordance arguments:

1. **Seifert--van Kampen surjectivity for open unions**:
- `KnotTheory.Slice.surjective_fundamentalGroup_map_of_open_union` and `KnotTheory.Slice.surjective_fundamentalGroup_map_of_open_union_at`: if the interiors of `A` and `B` cover `X` with `A`, `B`, and `A ∩ B` path-connected and `π₁(A ∩ B) → π₁(B)` surjective, then `π₁(A) → π₁(X)` is surjective at every basepoint in `A`.
- `KnotTheory.Slice.surjective_fundamentalGroup_map_union_fin`: finite inductive version for attaching pairwise disjoint open sets `U 0, …, U (r - 1)` to a path-connected open set `Y₀`.
- `KnotTheory.Slice.surjective_fundamentalGroup_map_of_retract_homotopic_id`: if a path-connected subspace `W ⊆ Z` admits a map `f : Z → W` with `incl ∘ f ≃ id_Z`, then `Z` is path-connected and `π₁(W) → π₁(Z)` is surjective at every basepoint in `W`.
2. **Punctured graph-box superlevel model**:
- `KnotTheory.Slice.modelBox`, `KnotTheory.Slice.puncturedModelBox`, and `KnotTheory.Slice.superlevelModelBox`: the local model `B(0, ρ) × ((-δ₀, δ₀)² \ {(0, 0)})` and its superlevel set `{t₀ < ψ(x) + w}`.
- `KnotTheory.Slice.isPathConnected_superlevelModelBox` and `KnotTheory.Slice.isPathConnected_puncturedModelBox`: explicit piecewise-linear path-connectedness.
- `KnotTheory.Slice.surjective_fundamentalGroup_map_superlevelModelBox`: surjectivity of the inclusion on `π₁` via a meridional circle homotopy equivalence.
- `KnotTheory.Slice.surjective_fundamentalGroup_map_of_puncturedModelHomeomorph`: transport across a homeomorphism onto the punctured model box.

**Public declarations** (extracted from source; the module docstring lists none)

`surjective_fundamentalGroup_map_of_open_union`, `surjective_fundamentalGroup_map_of_open_union_at`, `surjective_fundamentalGroup_map_union_fin`, `surjective_fundamentalGroup_map_of_retract_homotopic_id`, `modelBox`, `modelBox_def`, `mem_modelBox_iff`, `puncturedModelBox`, `puncturedModelBox_def`, `mem_puncturedModelBox_iff`, `superlevelModelBox`, `superlevelModelBox_def`, `mem_superlevelModelBox_iff`, `superlevelModelBox_subset_puncturedModelBox`, `isPathConnected_superlevelModelBox`, `isPathConnected_puncturedModelBox`, `surjective_fundamentalGroup_map_superlevelModelBox`, `surjective_fundamentalGroup_map_of_puncturedModelHomeomorph`

**Literature-linked results**

- *theorem, close match* — Seifert–van Kampen open-cover π₁-surjectivity criteria and homotopy-retraction surjectivity on fundamental groups. (3 declarations; Hatcher 2002)
- *theorem, close match* — Fundamental-group surjectivity across non-maximal handle crossings in the local punctured graph-box model. (2 declarations; Gordon 1981)

**Sources**: Hatcher 2002, *Algebraic topology*; [Gordon 1981](https://doi.org/10.1007/bf01458281), *Ribbon concordance of knots in the 3-sphere*


### Ribbon Concordance of Knots

`PaperLib.KnotTheory.Slice.RibbonConcordance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Slice/RibbonConcordance.lean) · 76 public theorems · 5 definitions · 1,321 lines

This module formalizes **ribbon concordance** (`K₀ ≤_r K₁`, written `K₁ ≥ K₀` in Gordon 1981) directly on `TauCeti`'s smooth collared concordance carrier `TauCeti.SmoothEmbedding.Concordance`:

1. **Morse index and local maxima on boundaryless manifolds**: on any finite-dimensional boundaryless smooth manifold `M`, a critical point of a Morse function is a local maximum (`IsLocalMax`) if and only if its Morse index equals `Module.finrank ℝ E` (proven under standard Lean axioms via `TauCeti.BoundarylessModel` and `TauCeti.MorseChart`). For `Circle × ℝ` (`dim = 2`), `manifoldMorseIndex ≠ 2` is equivalent to index `< 2`, i.e., `0` or `1`, and to the absence of local maxima.
2. **Height function on a smooth concordance**: for `F : SmoothEmbedding.Concordance f g`, the projection `F.height p := (F p).2` is smooth, equals `Prod.snd` on the uniform end collars `t ≤ ε` and `t ≥ 1 - ε`, is proper for compact Hausdorff sources, has all critical points in `M × Ioo 0 1` (compact and finite when Morse), and makes every `t ∉ Ioo 0 1` a regular value.
3. **Ribbon concordance, preorder structure, and ribbon knots**: `TauCeti.SmoothEmbedding.Concordance.IsRibbonConcordance` requires `F.height` to be Morse (`TauCeti.IsMorse`) with no critical points of index `2`, `KnotTheory.Slice.RibbonConcordant` (`K₀ ≤_r K₁`) asserts the existence of a ribbon concordance from `K₀` to `K₁`, and `KnotTheory.Slice.IsRibbonKnot K` means `RibbonConcordant unknot K`. We prove reflexivity, transitivity under concordance stacking, closure under diffeotopies, smooth ambient isotopy, smooth isotopy, ambient and circle diffeomorphisms (hence `rotate`, `reverse`), connected sum in connected-sum position, forgetfulness to smooth and topological concordance and topological sliceness, time-reversal index duality (`2 - ind`) for `F.symm`, and base-case witnesses under standard Lean axioms.

**Main declarations**

- `TauCeti.IsMorse.isLocalMax_iff_mem_criticalPoints_and_manifoldMorseIndex_eq_finrank`.
- `TauCeti.SmoothEmbedding.Concordance.height`, `contMDiff_height`, `isProperMap_height`, `criticalPoints_height_subset_Ioo`, `isRegularValue_height_of_nonpos`, `isRegularValue_height_of_one_le`, `finite_criticalPoints_height`.
- `TauCeti.SmoothEmbedding.Concordance.IsRibbonConcordance`, `isRibbonConcordance_iff`, `isRibbonConcordance_iff_lt_two`, `isRibbonConcordance_iff_eq_zero_or_one`, `isRibbonConcordance_iff_not_isLocalMax`, `IsRibbonConcordance.connectedSum`, `isRibbonConcordance_symm_iff_forall_ne_zero`.
- `KnotTheory.Slice.isMorse_snd`, `notMem_criticalPoints_snd`, `height_refl`, `height_ofDiffeotopy`, `isRibbonConcordance_refl`, `isRibbonConcordance_trans`.
- `KnotTheory.Slice.RibbonConcordant`, `ribbonConcordant_iff`, `RibbonConcordant.refl`, `RibbonConcordant.trans`, `RibbonConcordant.concordant`, `RibbonConcordant.topologicallyConcordant`, `RibbonConcordant.isTopologicallySlice_iff`, `RibbonConcordant.of_smoothAmbientIsotopic`, `RibbonConcordant.of_smoothIsotopic`, `RibbonConcordant.connectedSum`, `IsRibbonKnot`, `isRibbonKnot_unknot`, `IsRibbonKnot.isTopologicallySlice`, `IsRibbonKnot.of_ribbonConcordant`.

**Literature-linked results**

- *theorem, exact match* — Preorder properties, connected-sum compatibility, asymmetry under time reversal in the presence of index-0 minima, and sliceness of ribbon knots. (5 declarations; Gordon 1981)
- *theorem, exact match* — Characterization of local maxima of a Morse function on a finite-dimensional boundaryless manifold as critical points of Morse index equal to the manifold dimension. (1 declaration; Milnor 1963)

**Sources**: [Gordon 1981](https://doi.org/10.1007/bf01458281), *Ribbon concordance of knots in the 3-sphere*; [Milnor 1963](https://doi.org/10.1515/9781400881802), *Morse Theory*


### Fundamental-Group Surjectivity for Ribbon Concordances

`PaperLib.KnotTheory.Slice.RibbonSurjectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Slice/RibbonSurjectivity.lean) · 4 public theorems · 6 definitions · 673 lines

This module proves Gordon's fundamental-group surjectivity theorem for smooth ribbon concordances in `S³` unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), combining three geometric-topological ingredients:

1. **Collar homotopy equivalences**: for any smooth concordance `F : Concordance K₀ K₁` in `S³`, `superlevelCompl F 1 = (Set.range K₁)ᶜ ×ˢ Set.Ioi 1` is path-connected and homotopy equivalent to `(Set.range K₁)ᶜ`, while `F.compl` is homotopy equivalent to `superlevelCompl F (-1)`. This reduces `π₁`-surjectivity of `F.complInclTop` to `π₁`-surjectivity of the superlevel inclusion `superlevelCompl F 1 ⊆ superlevelCompl F (-1)`.
2. **Single critical-level crossing**: across an isolated critical level `c` of a ribbon concordance `F`, every critical point at height `c` is non-maximal, so `exists_criticalGraphChart` provides pairwise disjoint punctured graph-box neighborhoods `V i`. Each `V i \ range F` satisfies the local punctured-box `π₁`-surjectivity criterion of `PuncturedGraphModel`, Seifert--van Kampen (`surjective_fundamentalGroup_map_union_fin`) extends surjectivity to `superlevelCompl F t₀ ∪ ⋃ i, (V i \ range F)`, and the tangential ambient flow (`exists_homotopy_retract_across_criticalLevel`) retracts `superlevelCompl F (c - δ)` into this union.
3. **Finite induction over critical values**: since `F.height` is Morse on `S¹ × ℝ` with compact critical set, it has finitely many critical values inside `(0, 1)`. Inducting on the number of critical values in `[a, b]` yields path-connectedness of `superlevelCompl F a` and `π₁`-surjectivity of `superlevelCompl F b ⊆ superlevelCompl F a` for all regular values `a < b`.
4. **Assembly**: specializing to `a = -1`, `b = 1` establishes `KnotTheory.Slice.surjective_fundamentalGroup_map_complInclTop_of_isRibbonConcordance`.

**Main declarations**

- `KnotTheory.Slice.superlevelCompl_one_eq`
- `KnotTheory.Slice.isPathConnected_superlevelCompl_one`
- `KnotTheory.Slice.surjective_fundamentalGroup_map_superlevelCompl_of_isRibbonConcordance`
- `KnotTheory.Slice.surjective_fundamentalGroup_map_complInclTop_of_isRibbonConcordance`

**Literature-linked results**

- *theorem, exact match* — Unconditional proof under standard Lean axioms of Gordon's ribbon concordance π₁-surjectivity theorem: the top knot complement inclusion induces a surjection π₁(S³ \ K₁) ↠ π₁(X_F). (2 declarations; Gordon 1981)

**Sources**: [Gordon 1981](https://doi.org/10.1007/bf01458281), *Ribbon concordance of knots in the 3-sphere*; [Milnor 1963](https://doi.org/10.1515/9781400881802), *Morse Theory*


### Pushing Smooth Seifert Surfaces into the Ball and the Slice–Seifert Genus Bound

`PaperLib.KnotTheory.Slice.SeifertPushing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Slice/SeifertPushing.lean) · 35 public theorems · 7 definitions · 771 lines

Given a smooth knot `K : SmoothCircleEmbedding (𝓡 n) (sphere (0 : E) 1)` in the unit sphere of an `(n + 1)`-dimensional real inner product space `E`, any smooth Seifert surface `S : SeifertSurface K` lies in the boundary sphere `Sⁿ = ∂Dⁿ⁺¹`, whereas a smooth slice surface `SmoothSliceSurface K` is neatly and smoothly embedded in the closed unit ball `Dⁿ⁺¹`. Building on the boundary-transverse ambient depth functions and boundary-straightening charts in `PaperLib.KnotTheory.Slice.DepthFunction` and the radial collar local diffeomorphism in `PaperLib.KnotTheory.Slice.AmbientIsotopy`, this module radially pushes smooth Seifert surfaces into the punctured unit ball along `ballCollar` to obtain smooth and topological slice surfaces with the same underlying carrier and genus, and derives the slice–Seifert genus inequalities together with finiteness, attainment, and unoriented descent of the Seifert genus.

**Main declarations**

- `TauCeti.SeifertSurface.pushMap`, `TauCeti.SeifertSurface.isSmoothEmbedding_pushMap`, `TauCeti.SeifertSurface.pushOfDepthFunction`: radial collar pushing `x ↦ exp (-G (S.toFun x)) • S.toFun x` of `S` into `closedBall (0 : E) 1` along any boundary-transverse depth function `G`, yielding a `SmoothSliceSurface K` of the same genus.
- `TauCeti.SeifertSurface.toSmoothSliceSurface`, `TauCeti.SeifertSurface.toTopologicalSliceSurface`: canonical smooth and topological slice surfaces induced by a smooth Seifert surface `S`, preserving `carrier` and `genus`.
- `TauCeti.sliceGenus_le_seifertGenus`, `TauCeti.topologicalSliceGenus_le_seifertGenus`: the four-ball genus bounds `g_s^top(K) ≤ g_s(K) ≤ g(K)`.
- `TauCeti.sliceGenus_lt_top_of_seifertGenus_lt_top`, `TauCeti.topologicalSliceGenus_lt_top_of_seifertGenus_lt_top`, `TauCeti.exists_genus_eq_sliceGenus_of_seifertGenus_lt_top`, `TauCeti.exists_genus_eq_topologicalSliceGenus_of_seifertGenus_lt_top`, `TauCeti.sliceGenus_eq_zero_of_seifertGenus_eq_zero`, `TauCeti.topologicalSliceGenus_eq_zero_of_seifertGenus_eq_zero`: finiteness, attainment, and genus-zero transfer from the Seifert genus to the smooth and topological slice genera.
- `TauCeti.UnorientedSmoothCircleEmbedding.seifertGenus`, `TauCeti.UnorientedSmoothCircleEmbedding.sliceGenus_le_seifertGenus`, `TauCeti.UnorientedSmoothCircleEmbedding.topologicalSliceGenus_le_seifertGenus`: canonical descent of the Seifert genus and the slice–Seifert genus inequalities to unoriented smooth knots.
- `TauCeti.SeifertSurface.genus_toSmoothSliceSurface_hemisphere`, `TauCeti.SeifertSurface.exists_hemisphere_smoothSliceSurface_genus_zero`: concrete non-vacuity witnesses on the hemisphere Seifert disc of a great circle in `Sⁿ` (`2 ≤ n`).

**Literature-linked results**

- *theorem, exact match* — Slice–Seifert genus inequality g_4(K) ≤ g_3(K) (smooth and topological, oriented and unoriented) obtained by pushing a Seifert surface radially into D⁴. (3 declarations; Rolfsen 1976; Lickorish 1997)

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*


### Meridian Twist Framing Shift, Zero-Framed Neighborhoods, and the Zero-Shake Genus

`PaperLib.KnotTheory.Slice.ShakeGenus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Slice/ShakeGenus.lean) · 28 public theorems · 3 definitions · 460 lines

This module develops the tubular-framing and symmetry theory of Akbulut's and Piccirillo's `0`-shake genus in dimension three on top of `TauCeti.KnotTheory.Slice.ShakeGenus`, `PaperLib.LowDimTopology.DehnSurgery.SeifertRealization`, and `PaperLib.KnotTheory.Slice.AmbientIsotopy`, unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Universal `0`-framed neighborhoods via meridian-disc twists**: reusing `TauCeti.IsSolidTorusNeighborhood.preferredSolidTorusMap` from `PaperLib.LowDimTopology.DehnSurgery.SeifertRealization` (twisting any solid-torus neighborhood by `-h.framingNumber h₁ h₂`), every `C²` or smooth knot in `S³` admits a `0`-framed solid-torus neighborhood unconditionally.
2. **Unconditional slice vanishing and symmetries of the `0`-shake genus**: every smoothly slice knot in `S³` bounds a `0`-shake surface of genus `0` and therefore has vanishing `0`-shake genus unconditionally. Transporting `0`-shake surfaces along damped sphere diffeotopies (`PaperLib.KnotTheory.Slice.ZeroShakeSurface.mapDiffeotopy`), ambient linear isometries (`PaperLib.KnotTheory.Slice.SmoothCircleEmbedding.mapLinearIsometryEquiv`), and smooth circle diffeomorphisms proves smooth ambient-isotopy invariance, reflection/mirror invariance, circle-diffeomorphism invariance, canonical descent to `PaperLib.KnotTheory.Slice.UnorientedSmoothCircleEmbedding.zeroShakeGenus`, and the unoriented non-slice witness under `TauCeti.PiccirilloShakeGenusTheorem`.

**Main definitions**

- `PaperLib.KnotTheory.Slice.SmoothCircleEmbedding.mapLinearIsometryEquiv`: ambient transport of a smooth knot in a unit sphere along a linear isometry equivalence.
- `PaperLib.KnotTheory.Slice.ZeroShakeSurface.mapDiffeotopy`: transport of a `0`-shake surface along a smooth sphere diffeotopy via its damped closed-ball extension.
- `PaperLib.KnotTheory.Slice.UnorientedSmoothCircleEmbedding.zeroShakeGenus`: the `0`-shake genus of an unoriented smooth knot in `S³`.

**Main results**

- `PaperLib.KnotTheory.Slice.exists_zeroFramed_isSolidTorusNeighborhood_of_contMDiff`, `PaperLib.KnotTheory.Slice.exists_zeroFramed_isSolidTorusNeighborhood`, `PaperLib.KnotTheory.Slice.exists_framingNumber_eq_zero_isSolidTorusNeighborhood`: universal existence of `0`-framed solid-torus neighborhoods for `C²` and smooth knots in `S³`.
- `PaperLib.KnotTheory.Slice.nonempty_zeroShakeSurface_of_isSmoothlySlice`, `PaperLib.KnotTheory.Slice.nonempty_zeroShakeSurface_greatCircle`, `PaperLib.KnotTheory.Slice.zeroShakeGenus_eq_zero_of_isSmoothlySlice`, `PaperLib.KnotTheory.Slice.not_isSmoothlySlice_of_zeroShakeGenus_ne_zero`, `PaperLib.KnotTheory.Slice.zeroShakeGenus_greatCircle`, `PaperLib.KnotTheory.Slice.zeroShakeGenus_connectedSum_reverseMirror`: unconditional slice vanishing and examples.
- `PaperLib.KnotTheory.Slice.SmoothEmbedding.SmoothAmbientIsotopic.zeroShakeGenus_eq`, `PaperLib.KnotTheory.Slice.zeroShakeGenus_mapLinearIsometryEquiv`, `PaperLib.KnotTheory.Slice.zeroShakeGenus_reflection`, `PaperLib.KnotTheory.Slice.zeroShakeGenus_mirror`, `PaperLib.KnotTheory.Slice.zeroShakeGenus_compDiffeomorph`, `PaperLib.KnotTheory.Slice.PiccirilloShakeGenusTheorem.exists_unoriented_not_isSmoothlySlice`, `PaperLib.KnotTheory.Slice.UnorientedSmoothCircleEmbedding.zeroShakeGenus_forgetOrientation`, `PaperLib.KnotTheory.Slice.UnorientedSmoothCircleEmbedding.zeroShakeGenus_congr_range`, `PaperLib.KnotTheory.Slice.UnorientedSmoothCircleEmbedding.zeroShakeGenus_greatCircle`: ambient-isotopy, orthogonal-reflection, mirror, and reparametrization invariance and unoriented `0`-shake genus API, together with `PaperLib.KnotTheory.Slice.UnorientedSmoothCircleEmbedding.IsSmoothlySlice.zeroShakeGenus_eq_zero` for smoothly slice unoriented knots.

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*; [Piccirillo 2019](https://doi.org/10.2140/gt.2019.23.2665), *Shake genus and slice genus*


### Slice-Torus Invariants and Conway Mutation Invariance

`PaperLib.KnotTheory.Slice.SliceTorus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Slice/SliceTorus.lean) · 45 public theorems · 5 definitions · 759 lines

This module formalizes **slice-torus invariants** (Livingston 2004, Lewark 2014) and **Conway mutation invariance** directly on `TauCeti`'s canonical smooth knot carrier `SmoothCircleEmbedding (𝓡 3) (sphere (0 : EuclideanSpace ℝ (Fin 4)) 1)`.

**Main declarations**

- `TauCeti.IsOrientationPreservingCircleDiffeomorph`, `TauCeti.isOrientationPreservingCircleDiffeomorph_def`, `TauCeti.isOrientationPreservingCircleDiffeomorph_iff`, `TauCeti.isOrientationPreservingCircleDiffeomorph_refl`, `TauCeti.IsOrientationPreservingCircleDiffeomorph.trans`, `TauCeti.IsOrientationPreservingCircleDiffeomorph.symm`, `TauCeti.isOrientationPreservingCircleDiffeomorph_circleRotationHom`, `TauCeti.not_isOrientationPreservingCircleDiffeomorph_circleReflection`, `TauCeti.exists_isOrientationPreservingCircleDiffeomorph_and_not`, `TauCeti.SmoothCircleEmbedding.rotate_eq_compDiffeomorph`, `TauCeti.SmoothCircleEmbedding.reverse_eq_compDiffeomorph`.
- `TauCeti.SmoothEmbedding.SmoothAmbientIsotopic.transDiffeomorph`, `TauCeti.SmoothEmbedding.SmoothAmbientIsotopic.reverse`, `TauCeti.SmoothEmbedding.SmoothAmbientIsotopic.mirror`.
- `TauCeti.IsOrientedKnotInvariant`, `TauCeti.isOrientedKnotInvariant_iff`, `TauCeti.isOrientedKnotInvariant_const`, `TauCeti.IsOrientedKnotInvariant.map_rotate`, `TauCeti.not_isOrientedKnotInvariant_eval_one_zero`, `TauCeti.exists_isOrientedKnotInvariant_and_not`.
- `TauCeti.IsSliceTorusInvariant`, `TauCeti.isSliceTorusInvariant_iff`, `TauCeti.IsSliceTorusInvariant.abs_le_of_sliceGenus_le`, `TauCeti.abs_le_sliceGenus_iff`, `TauCeti.IsSliceTorusInvariant.sliceGenus_torusKnot_lt_top`, `TauCeti.IsSliceTorusInvariant.exists_sliceGenus_torusKnot_eq`, `TauCeti.IsSliceTorusInvariant.map_torusKnot_eq_of_sliceGenus_eq`, `TauCeti.IsSliceTorusInvariant.map_torusKnot_nonneg`, `TauCeti.IsSliceTorusInvariant.map_rotate`, `TauCeti.IsSliceTorusInvariant.map_of_isSmoothlySlice`, `TauCeti.IsSliceTorusInvariant.map_unknot`, `TauCeti.IsSliceTorusInvariant.map_greatCircle`, `TauCeti.IsSliceTorusInvariant.map_of_concordant_greatCircle`, `TauCeti.IsSliceTorusInvariant.map_of_concordant_unknot`, `TauCeti.IsSliceTorusInvariant.map_reverseMirror`, `TauCeti.IsSliceTorusInvariant.map_reverse_mirror`, `TauCeti.IsSliceTorusInvariant.map_mirror_reverse`, `TauCeti.IsSliceTorusInvariant.map_eq_of_isSmoothlySlice_connectedSum_reverseMirror`, `TauCeti.IsSliceTorusInvariant.map_eq_of_concordance_isConnectedSumPosition`, `TauCeti.IsSliceTorusInvariant.of_eq`, `TauCeti.IsSliceTorusInvariant.convex_comb`, `TauCeti.not_isSliceTorusInvariant_const_of_ne_zero`, `TauCeti.zero_satisfies_nonTorus_sliceTorus_axioms`.
- `TauCeti.IsConwayMutationInvariant`, `TauCeti.isConwayMutationInvariant_iff`, `TauCeti.isConwayMutationInvariant_const`, `TauCeti.not_isConwayMutationInvariant_eval_one_zero`, `TauCeti.exists_isConwayMutationInvariant_and_not`, `TauCeti.IsConwayMutationInvariant.convex_comb`.
- `PaperLib.KnotTheory.Slice.sliceTorusSpan`.

**Literature-linked results**

- *theorem, exact match* — Vanishing on smoothly slice knots, reverse-mirror negation, concordance invariance, and convexity of slice-torus invariants. (4 declarations; Livingston 2004; Lewark 2014)
- *theorem, close match* — Closure of Conway-mutation-invariant knot invariants under convex combinations. (1 declaration; Conway 1970)

**Sources**: [Livingston 2004](https://doi.org/10.2140/gt.2004.8.735), *Computations of the Ozsváth–Szabó knot concordance invariant*; [Lewark 2014](https://doi.org/10.1016/j.aim.2014.04.003), *Rasmussen's spectral sequences and the slN -concordance invariants*; [Conway 1970](https://doi.org/10.1016/b978-0-08-012975-4.50034-5), *An enumeration of knots and links, and some of their algebraic properties*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*


### Lin–Wada–Kirk–Livingston Twisted Alexander Polynomials, Fox–Milnor Norms, and Monodromy Monicity

`PaperLib.KnotTheory.Slice.TwistedAlexanderMilnor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Slice/TwistedAlexanderMilnor.lean) · 15 public theorems · 20 definitions · 830 lines

Flags: 3 formalization caveats

This module develops the constructive algebra and geometric topology of Wada–Kirk–Livingston twisted Alexander invariants, Milnor–Franz conjugation-reciprocal duality, fibered Wang-sequence monicity, and locally flat slice-disk complement inclusions under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Twisted Fox calculus and Wada–Kirk–Livingston invariants**: `twistedFoxGenUnit`, `twistedFoxGroupHom`, `twistedFoxRingHom`, `wadaBlockMatrix`, `wadaNumeratorMatrix`, `wadaNumerator`, `wadaDenominatorMatrix`, `wadaDenominator`, nonvanishing `wadaDenominator_ne_zero` whenever `ε (FreeGroup.of j₀) ≠ 1`, `twistedAlexanderPolynomial`, `zeroSurgeryTwistedAlexander`, and finite-permutation representations `permToGL`.
2. **Duality symmetry, abelian reduction, and fibered monicity**: conjugate-reciprocal involutions `laurentStarInvert` on `R[T;T⁻¹]` and `fractionLaurentStarInvert` on `FractionRing F[T;T⁻¹]`, monomial-unit equivalence `TwistedLaurentUnitEquiv`, norm predicate `IsTwistedFoxMilnorNorm` (with non-degenerate counterexample `T 1 - C 2` and positive witness `1 / (T 1 - 1) ^ 2`), Laurent span `laurentSpan`, bi-monicity `IsBiMonicIntLaurent`, fibered Wang monodromy monicity and span `2 * g * k` (`twisted_alexander_symmetry_and_fibered_monic`), and geometric slice-disk complement inclusion `sliceDiscComplementInclusion`.

**Main definitions**

- `PaperLib.KnotTheory.Slice.twistedFoxRingHom`, `PaperLib.KnotTheory.Slice.wadaNumerator`, `PaperLib.KnotTheory.Slice.wadaDenominator`, `PaperLib.KnotTheory.Slice.twistedAlexanderPolynomial`, `PaperLib.KnotTheory.Slice.zeroSurgeryTwistedAlexander`, `PaperLib.KnotTheory.Slice.permToGL`, `PaperLib.KnotTheory.Slice.trivialGLOneRep`.
- `PaperLib.KnotTheory.Slice.laurentStarInvert`, `PaperLib.KnotTheory.Slice.fractionLaurentStarInvert`, `PaperLib.KnotTheory.Slice.TwistedLaurentUnitEquiv`, `PaperLib.KnotTheory.Slice.IsTwistedFoxMilnorNorm`, `PaperLib.KnotTheory.Slice.laurentSpan`, `PaperLib.KnotTheory.Slice.IsBiMonicIntLaurent`, `PaperLib.KnotTheory.Slice.fiberedMonodromyLaurent`, `PaperLib.KnotTheory.Slice.sliceDiscComplementInclusion`.

**Main results**

- `PaperLib.KnotTheory.Slice.wadaDenominator_ne_zero`, `PaperLib.KnotTheory.Slice.zeroSurgeryTwistedAlexander_eq_div`, `PaperLib.KnotTheory.Slice.not_isTwistedFoxMilnorNorm_T_sub_two`, `PaperLib.KnotTheory.Slice.twisted_alexander_symmetry_and_fibered_monic`.

**Literature-linked results**

- *theorem, exact match* — Milnor–Franz conjugate-reciprocal duality symmetry and Wang-sequence bi-monicity / span 2gk for fibered monodromies. (1 declaration; Milnor 1962; Kirk & Livingston 1999)

**Sources**: [Wada 1994](https://doi.org/10.1016/0040-9383(94)90013-2), *Twisted Alexander polynomial for finitely presentable groups*; [Lin 2001](https://doi.org/10.1007/s101140100122), *Representations of Knot Groups and Twisted Alexander Polynomials*; [Kirk & Livingston 1999](https://doi.org/10.1016/s0040-9383(98)00039-1), *Twisted Alexander invariants, Reidemeister torsion, and Casson–Gordon invariants*; [Milnor 1962](https://doi.org/10.2307/1970268), *A Duality Theorem for Reidemeister Torsion*; [Friedl & Vidussi 2011](https://doi.org/10.4007/annals.2011.173.3.8), *Twisted Alexander polynomials detect fibered 3-manifolds*; [Livingston 2005](https://doi.org/10.1016/b978-044451452-3/50008-3), *A Survey of Classical Knot Concordance*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


