# K3 Surface

Area `PaperLib.AlgebraicGeometry.K3Surface` of DeepMind's PaperLib: 15 modules, 1,211 public theorems, 272 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BridgelandDivisor` | 45 | Polarized Mukai Basis, Positive Mukai Vectors, and Bridgeland Divisors |
| `FiniteProjective` | 1 | Projectivity of Finite Covers of Projective Schemes |
| `HeisenbergQuartic` | 108 | Level-`(2, 2)` Heisenberg Group, Invariant Quartics, Segre–Kummer Cubic, and Quadric Nets |
| `Lattice` | 160 | The K3 and Mukai Integral Lattices and Generalized Mukai Pairings |
| `MukaiIsometry` | 52 | Unimodular Orthogonal Extension and Mukai Twist Factorization |
| `PeriodDomain` | 33 | Indefinite Positive Cones and Real K3 Lattice Geometry |
| `PolarizedPeriod` | 53 | K3 Period Domains, Polarized Period Domains, and Root Hyperplanes |
| `Quartic` | 54 | Affine Fermat Quartic K3 Charts and Combinatorial K3 Hodge Diamond Invariants |
| `RootLattice` | 70 | The K3 Root System, Realification Hyperplane Polarization, and Virtual Dimension |
| `SectionFibre` | 94 | Section-Fibre Hyperbolic Planes, Unimodular Splittings, and K3 Frame Lattices |
| `Severi` | 122 | Polarized Néron–Severi Lattices, Hodge Index Inequalities, Nodal Reflections, and Severi Theory |
| `ShiodaInose` | 99 | Singular K3 Transcendental Lattices, Shioda--Inose Scaling, and Extremal Fibrations |
| `ShiodaProjection` | 71 | Shioda Orthogonal Projections, Mordell–Weil Lattices, and Discriminant Identities |
| `Tautological` | 160 | The Beauville–Voisin Tautological Chow Ring, Mukai Chern Characters, and the Yau–Zaslow Formula |
| `TorsionGlue` | 89 | K3 Torsion Glue Codes, Prime Torsion Bounds, and Niemeier Root Separation |

### Polarized Mukai Basis, Positive Mukai Vectors, and Bridgeland Divisors

`PaperLib.AlgebraicGeometry.K3Surface.BridgelandDivisor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/K3Surface/BridgelandDivisor.lean) · 45 public theorems · 10 definitions · 586 lines

This module develops the polarized Mukai basis vectors `h_v` and `D_{v, γ}`, the effective-cone positivity predicate for Mukai vectors, and the real Bridgeland divisor map `ξ_{v, γ}(s, t)` on algebraic Mukai spaces `K × L × K` and `ℝ × L × ℝ`, together with its duality and functoriality under canonical Mukai isometries.

**Main declarations**

- `AlgebraicGeometry.mukaiPolarizationVec`, `AlgebraicGeometry.mukaiSlopeDivisor`: the orthogonal polarization vector $h_v = (0, H, B(c_1, H)/r)$ and shifted slope divisor $D_{v, \gamma} = -r e^\gamma + s_\gamma(v) (0, 0, 1)$, with orthogonality, norm, and Gram identities.
- `AlgebraicGeometry.IsPositiveMukaiVector`: positivity of a Mukai vector $v = (r, c_1, s)$ relative to an effective cone `Eff : Set L` ($r > 0$, or $r = 0$ with $c_1 \in \mathrm{Eff} \setminus \{0\}$, or $r = 0, c_1 = 0, s > 0$), plus Picard-rank-$1$ equivalence and `[Nontrivial]` witnesses on `ℤ × k3Lattice × ℤ`.
- `AlgebraicGeometry.mukaiExpRe`, `AlgebraicGeometry.mukaiExpIm`, `AlgebraicGeometry.bridgelandDivisor`: real/imaginary exponential parts and Bridgeland divisor $\xi_{v, \gamma}(s, t)$, with explicit `(h_v, D_{v, γ})`-basis expansion (`bridgelandDivisor_eq_linComb`), Mukai orthogonality, `mukaiDual` equivariance, and canonical-isometry functoriality (`map_bridgelandDivisor_of_canonical`).

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.K3Surface.BridgelandDivisor` covering polarized Mukai basis vectors, positive Mukai vectors, and real Bridgeland stability divisor maps on algebraic Mukai spaces. (45 declarations; Bridgeland 2008; Bayer & Macrì 2014; Mukai 1984)

**Sources**: [Huybrechts 2016](https://doi.org/10.1017/cbo9781316594193), *Lectures on K3 Surfaces*; [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Bridgeland 2008](https://doi.org/10.1215/s0012-7094-08-14122-5), *Stability conditions on K3 surfaces*; [Bayer & Macrì 2014](https://doi.org/10.1007/s00222-014-0501-8), *MMP for moduli of sheaves on K3s via wall-crossing: nef and movable cones, Lagrangian fibrations*; [Mukai 1984](https://doi.org/10.1007/bf01389137), *Symplectic structure of the moduli space of sheaves on an abelian or K3 surface*


### Projectivity of Finite Covers of Projective Schemes

`PaperLib.AlgebraicGeometry.K3Surface.FiniteProjective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/K3Surface/FiniteProjective.lean) · 1 public theorems · 3 definitions · 1,410 lines

Let `R` be a commutative ring, let `Y` be a projective scheme over `Spec R` (a closed subscheme of `Proj (Sym_R M₀)` for a finite `R`-module `M₀`), and let `f : X ⟶ Y` be a finite morphism over `Spec R`. Then `X` is projective over `R`.

**Public declarations** (extracted from source; the module docstring lists none)

`isProjectiveOver_of_isFinite`

**Literature-linked results**

- *theorem, exact match* — Projectivity of a scheme finite over a projective scheme over an arbitrary commutative ring (Hartshorne, Exercise II.4.8, Lemma II.5.14(b), and §II.7). (1 declaration; Hartshorne 1977)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Level-`(2, 2)` Heisenberg Group, Invariant Quartics, Segre–Kummer Cubic, and Quadric Nets

`PaperLib.AlgebraicGeometry.K3Surface.HeisenbergQuartic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/K3Surface/HeisenbergQuartic.lean) · 108 public theorems · 42 definitions · 1,473 lines

Reusable (under standard Lean axioms) theory for `H_{2, 2}`-invariant quartics in `ℙ³`, the Hudson–Segre cubic threefold parametrizing nodal Kummer quartics, tangent-plane residual intersections, and nets of diagonal quadrics in `ℙ^{n-1}`:

1. **Level-`(2, 2)` Heisenberg group `HeisenbergGroup22`** (order `64`), center (order `4`), projective quotient `(ℤ/2ℤ)² × (ℤ/2ℤ)²` (order `16`), involutive generators `σ₁, σ₂, τ₁, τ₂`, and degree-`4` `MulAction`.
2. **`5`-dimensional space `heisenbergInvariantQuartics K`**: canonical basis `heisenbergQuarticBasis`, `finrank = 5` when `(2 : K) ≠ 0`, and `kummerParamQuartic`.
3. **Hudson–Segre cubic threefold & residual intersection**: `segreKummerCubic`, `segreKummerCubicDeriv`, exact cubic Taylor identity, `IsGenericKummerPoint`, `singularKummerCoords`, existence & projective uniqueness of the singular Kummer quartic at `p`, vanishing on the Segre cubic, tangent-hyperplane gradient identity, multiplicity-`2` factorization, unique nonzero residual intersection, and tangent-plane preservation.
4. **Joint characteristic polynomial of a diagonal quadric net**: `jointCharPoly`, degree-`n` homogeneity, diagonal splitting, diagonal sign-flip group preserving diagonal quadrics, order-`32` projective quotient, and order-`16` even-parity symplectic subgroup.
5. **Concrete `[Nontrivial]` witnesses over `ℚ`**.

**Main declarations**

- `HeisenbergGroup22`, `HeisenbergGroup22.card`, `HeisenbergGroup22.quotientCenterEquiv`, `heisenbergAction`, `heisenbergQuarticBasis`, `heisenbergInvariantQuartics`, `mem_heisenbergInvariantQuartics_iff_forall_smul`, `finrank_heisenbergInvariantQuartics`.
- `segreKummerCubic`, `segreKummerCubicDeriv`, `IsGenericKummerPoint`, `singularKummerCoords`, `pderiv_kummerParamQuartic_singularKummerCoords`, `segreKummerCubic_singularKummerCoords`, `existsUnique_nonzero_segreKummerCubic_add_smul_eq_zero`.
- `jointCharPoly`, `isHomogeneous_jointCharPoly`, `jointCharPoly_diagonal`, `diagSignFlipAct`, `card_diagSignFlipProjective`, `card_diagSignFlipSymplecticQuotient`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.K3Surface.HeisenbergQuartic` covering the level-(2, 2) Heisenberg group action on P^3, five-parameter Heisenberg-invariant quartic K3 surfaces, the Segre-Kummer cubic threefold, and nets of diagonal quadrics. (108 declarations; Saint-Donat 1974; Mumford 2007; Huybrechts 2016)

**Sources**: [Huybrechts 2016](https://doi.org/10.1017/cbo9781316594193), *Lectures on K3 Surfaces*; [Mumford 2007](https://doi.org/10.1007/978-0-8176-4577-9), *Tata Lectures on Theta I*; [Saint-Donat 1974](https://doi.org/10.2307/2373709), *Projective Models of K-3 Surfaces*


### The K3 and Mukai Integral Lattices and Generalized Mukai Pairings

`PaperLib.AlgebraicGeometry.K3Surface.Lattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/K3Surface/Lattice.lean) · 160 public theorems · 25 definitions · 1,144 lines

This module develops the integral-lattice foundations of K3 surfaces and their derived and moduli theories on top of `TauCeti.IntegralLattice` and `LinearMap.BilinForm`:

1. **Standard lattice blocks, the K3 lattice, and the Mukai lattice**: `negativeTypeE₈RootLattice` ($E_8(-1)$), `negativeE₈PairLattice` ($E_8(-1)^{\oplus 2}$), `hyperbolicPlaneTwo` ($U^{\oplus 2}$), `hyperbolicPlaneThree` ($U^{\oplus 3}$), `hyperbolicPlaneFour` ($U^{\oplus 4}$), the rank-$22$ K3 lattice `k3Lattice` ($\Lambda_{\mathrm{K3}} = U^{\oplus 3} \oplus E_8(-1)^{\oplus 2}$, signature $(3, 0, 19)$, determinant $-1$, Hirzebruch signature $-16$), `mukaiLattice` ($\widetilde{\Lambda}_{\mathrm{K3}} = U \oplus \Lambda_{\mathrm{K3}}$, rank $24$, signature $(4, 0, 20)$, determinant $1$), `mukaiLatticeIsoHyperbolicFour`, and `k3ToMukaiInr`.
2. **Generalized Mukai vectors, Mukai pairing, twists, and spherical reflections**: `mukaiBilinForm B` ($\langle (r, l, s), (r', l', s') \rangle_{\mathrm{Muk}} = B(l, l') - r s'
- r' s$), `mukaiQuadNorm B`, `mukaiEulerPairing B`, `mukaiDual`, `mukaiExpTwist B d k`, `mukaiExpTwistEquiv`, `IsMukaiIsotropic`, `IsSphericalMukaiVector`, and `sphericalMukaiReflection B v hv`.
3. **Isometric $U \oplus L$ comparison, Weyl reflections, and concrete witnesses**: `mukaiCarrierEquivOrthogonalSum L` ($\mathbb{Z} \times L \times \mathbb{Z} \simeq U \oplus L$), `mukaiCarrierEquivMukaiLattice`, intertwining with `TauCeti.IntegralLattice.rootReflection`, and `[Nontrivial]` positive and negative witnesses.

**Main declarations**

- `AlgebraicGeometry.negativeTypeE₈RootLattice`, `negativeTypeE₈RootLattice_def`, `AlgebraicGeometry.negativeE₈PairLattice`, `negativeE₈PairLattice_def`, `AlgebraicGeometry.hyperbolicPlaneTwo`, `AlgebraicGeometry.hyperbolicPlaneThree`, `AlgebraicGeometry.hyperbolicPlaneFour`, `AlgebraicGeometry.k3Lattice`, `AlgebraicGeometry.mukaiLattice`, `AlgebraicGeometry.mukaiLatticeIsoHyperbolicFour`, `AlgebraicGeometry.k3ToMukaiInr`, `AlgebraicGeometry.hirzebruchSignature_k3Lattice`.
- `AlgebraicGeometry.mukaiBilinForm`, `AlgebraicGeometry.mukaiQuadNorm`, `AlgebraicGeometry.mukaiEulerPairing`, `AlgebraicGeometry.isSymm_mukaiBilinForm_iff`, `AlgebraicGeometry.nondegenerate_mukaiBilinForm_iff`, `AlgebraicGeometry.even_mukaiQuadNorm`, `AlgebraicGeometry.mukaiDual`, `AlgebraicGeometry.mukaiExpTwist`, `AlgebraicGeometry.mukaiExpTwistEquiv`, `AlgebraicGeometry.mukaiExpTwistIsometryEquiv`, `AlgebraicGeometry.IsMukaiIsotropic`, `AlgebraicGeometry.IsSphericalMukaiVector`, `AlgebraicGeometry.sphericalMukaiReflection`, `AlgebraicGeometry.sphericalMukaiReflectionIsometryEquiv`.
- `AlgebraicGeometry.hyperbolicMukaiCoordEquiv`, `AlgebraicGeometry.mukaiCarrierEquivOrthogonalSum`, `AlgebraicGeometry.mukaiBilinFormIsometryOrthogonalSum`, `AlgebraicGeometry.mukaiCarrierEquivMukaiLattice`, `AlgebraicGeometry.mukaiBilinFormIsometryMukaiLattice`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.K3Surface.Lattice` covering negative E_8(-1) and hyperbolic plane U lattice blocks, the unimodular rank-22 K3 lattice, the rank-24 Mukai lattice, and generalized Mukai pairings. (175 declarations; Mukai 1984; Nikulin 1980; Huybrechts 2016)

**Sources**: [Huybrechts 2016](https://doi.org/10.1017/cbo9781316594193), *Lectures on K3 Surfaces*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Mukai 1984](https://doi.org/10.1007/bf01389137), *Symplectic structure of the moduli space of sheaves on an abelian or K3 surface*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*


### Unimodular Orthogonal Extension and Mukai Twist Factorization

`PaperLib.AlgebraicGeometry.K3Surface.MukaiIsometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/K3Surface/MukaiIsometry.lean) · 52 public theorems · 9 definitions · 938 lines

This module develops general, domain-agnostic lattice-theoretic and Mukai-vector isometry infrastructure over `TauCeti.IntegralLattice`, `LinearMap.BilinForm`, and `R × L × R`:

1. **Unimodular integral lattice primitivity and orthogonal extension uniqueness**: primitive integral lattice vectors (`IsPrimitiveLatticeVec`), existence of a dual pairing vector (`exists_integralForm_eq_one_of_isPrimitive`), sign rigidity on `v` for isometries fixing $v^\perp$ (`isometry_apply_self_eq_or_neg_of_eq_on_ortho`), uniqueness of orthogonal extensions between two integral lattices $f_1, f_2 : L_1 \xrightarrow{\sim} L_2$ when $\exists u,\, \langle v, u \rangle = 1$ and $|v^2| \ge 3$ (`isometry_eq_of_eq_on_ortho_of_pairing_one`, `isometry_eq_of_eq_on_ortho_of_isPrimitive`, `isometry_eq_of_eq_on_ortho_of_four_le_norm`), and sharpness at norm `2` via `sphericalMukaiReflection_eq_self_of_ortho`, `sphericalMukaiReflection_ne_id`, and `exists_integralLattice_isometry_fixing_ortho_neg_self`.
2. **Exponential Mukai shifts, diagonal twist, canonical isometry factorization, and integral twist normalization**: the exponential Mukai vector $e^\gamma = (1, \gamma, B(\gamma, \gamma)/2)$ (`mukaiExp`), the exponential shift operator $T_\gamma = \exp(\gamma \cdot)$ (`mukaiExpShift`, `mukaiExpShiftEquiv`, `mukaiExpShiftIsometryEquiv`), the diagonal twist `(r, l, s) ↦ (s, -l, r)` (`mukaiDiagonalTwist`) and its identification with the spherical reflection in `(1, 0, -1)` composed with `mukaiDual`, the canonical factorization theorem `mukaiIsometry_canonical_decomposition` for any isometry mapping $r_0 e^\gamma \mapsto (0, 0, 1)$, the Mukai vector shift decomposition (`mukaiDelta`, `mukaiExpShift_decomp`, `mukaiQuadNorm_eq_delta_shiftedDegree`), and integral twist factorization (`mukaiIsometry_restrict_of_fixes_point_and_structSheaf`, `mukaiIsometry_twist_factorization_of_fixes_point`) over symmetric bilinear forms.
3. **Concrete `[Nontrivial]` witnesses**: primitivity and uniqueness vs. norm-`2` reflection sharpness on `mukaiLattice`.

**Main declarations**

- `AlgebraicGeometry.IsPrimitiveLatticeVec`, `AlgebraicGeometry.exists_integralForm_eq_one_of_isPrimitive`, `AlgebraicGeometry.isometry_apply_self_eq_or_neg_of_eq_on_ortho`, `AlgebraicGeometry.isometry_eq_of_eq_on_ortho_of_pairing_one`, `AlgebraicGeometry.isometry_eq_of_eq_on_ortho_of_isPrimitive`, `AlgebraicGeometry.isometry_eq_of_eq_on_ortho_of_four_le_norm`, `AlgebraicGeometry.sphericalMukaiReflection_eq_self_of_ortho`, `AlgebraicGeometry.sphericalMukaiReflection_ne_id`, `AlgebraicGeometry.exists_integralLattice_isometry_fixing_ortho_neg_self`.
- `AlgebraicGeometry.mukaiExp`, `AlgebraicGeometry.mukaiExpShift`, `AlgebraicGeometry.mukaiExpShiftEquiv`, `AlgebraicGeometry.mukaiExpShiftIsometryEquiv`, `AlgebraicGeometry.mukaiDiagonalTwist`, `AlgebraicGeometry.mukaiDiagonalTwist_mukaiDual_eq_sphericalReflection`, `AlgebraicGeometry.mukaiIsometry_canonical_decomposition`, `AlgebraicGeometry.mukaiDelta`, `AlgebraicGeometry.mukaiShiftedDegree`, `AlgebraicGeometry.mukaiExpShift_decomp`, `AlgebraicGeometry.mukaiQuadNorm_eq_delta_shiftedDegree`, `AlgebraicGeometry.mukaiBilinForm_mukaiExp_eq_neg_shiftedDegree`, `AlgebraicGeometry.mukaiIsometry_restrict_of_fixes_point_and_structSheaf`, `AlgebraicGeometry.mukaiIsometry_twist_factorization_of_fixes_point`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.K3Surface.MukaiIsometry` covering primitive vectors in unimodular integral lattices, orthogonal extension uniqueness, and B-field exponential twist factorizations of Mukai isometries. (52 declarations; Mukai 1984; Huybrechts & Stellari 2005; Nikulin 1980)

**Sources**: [Huybrechts 2016](https://doi.org/10.1017/cbo9781316594193), *Lectures on K3 Surfaces*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Mukai 1984](https://doi.org/10.1007/bf01389137), *Symplectic structure of the moduli space of sheaves on an abelian or K3 surface*; [Huybrechts & Stellari 2005](https://doi.org/10.1007/s00208-005-0662-2), *Equivalences of twisted K3 surfaces*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*


### Indefinite Positive Cones and Real K3 Lattice Geometry

`PaperLib.AlgebraicGeometry.K3Surface.PeriodDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/K3Surface/PeriodDomain.lean) · 33 public theorems · 17 definitions · 1,095 lines

Under standard Lean axioms, signature-$(p, q)$ real indefinite linear geometry, explicit isometric discrete embedding of `AlgebraicGeometry.k3Lattice`, and positive-cone homotopy theory built on `EuclideanSpace`, `ContinuousMap.HomotopyEquiv`, and `ContractibleSpace`:

1. **Signature-$(p, q)$ real indefinite space and signature obstruction**: `IndefSpace p q`, its canonical symmetric nondegenerate continuous bilinear form `indefForm`, and the signature obstruction lemma `eq_zero_of_nonneg_orth_to_pos_frame`.
2. **Householder–Lorentz isometries and isometric K3 lattice embedding**: `indefLorentzIso` (explicit isometric involution mapping any non-isotropic vector to any vector of the same norm), `K3RealSpace := IndefSpace 3 19`, and the explicit isometric discrete embedding `k3RealEmbed : k3Lattice →ₗ[ℤ] K3RealSpace` (`indefForm_k3RealEmbed`, `k3RealEmbed_injective`, `finite_k3RealEmbed_norm_le`).
3. **Positive cones, ball complements, and half-cone contractibility**: `positiveCone`, `positiveConeAbove`, the explicit homotopy equivalence `positiveConeAboveHomotopyEquivSphere` with $S^{p-1}$, half-cones `positiveConePos`, `positiveConeNeg`, and `positiveConeNegAbove`, and their contractibility (`contractibleSpace_positiveConePos`, `contractibleSpace_positiveConeNeg`, `contractibleSpace_positiveConeNegAbove`).

**Main declarations**

- `AlgebraicGeometry.IndefSpace`, `AlgebraicGeometry.indefForm`, `AlgebraicGeometry.eq_zero_of_nonneg_orth_to_pos_frame`, `AlgebraicGeometry.indefLorentzIso`, `AlgebraicGeometry.K3RealSpace`, `AlgebraicGeometry.k3RealEmbed`, `AlgebraicGeometry.indefForm_k3RealEmbed`, `AlgebraicGeometry.k3RealEmbed_injective`, `AlgebraicGeometry.finite_k3RealEmbed_norm_le`.
- `AlgebraicGeometry.positiveCone`, `AlgebraicGeometry.positiveConeAbove`, `AlgebraicGeometry.positiveConeAboveHomotopyEquivSphere`, `AlgebraicGeometry.positiveConePos`, `AlgebraicGeometry.positiveConeNeg`, `AlgebraicGeometry.positiveConeNegAbove`, `AlgebraicGeometry.contractibleSpace_positiveConePos`, `AlgebraicGeometry.contractibleSpace_positiveConeNeg`, `AlgebraicGeometry.contractibleSpace_positiveConeNegAbove`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.K3Surface.PeriodDomain` covering signature-(3, 19) real indefinite K3 lattice geometry, discrete isometric embeddings of the K3 lattice, and homotopy theory of positive cones. (33 declarations; Pjateckii-Šapiro & Šafarevič 1971; Nikulin 1980; Huybrechts 2016)

**Sources**: [Huybrechts 2016](https://doi.org/10.1017/cbo9781316594193), *Lectures on K3 Surfaces*; [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Pjateckii-Šapiro & Šafarevič 1971](https://doi.org/10.1070/im1971v005n03abeh001075), *A Torelli Theorem for Algebraic Surfaces of Type K3*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*


### K3 Period Domains, Polarized Period Domains, and Root Hyperplanes

`PaperLib.AlgebraicGeometry.K3Surface.PolarizedPeriod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/K3Surface/PolarizedPeriod.lean) · 53 public theorems · 23 definitions · 1,130 lines

standard Lean axioms K3 period-domain, polarized period-domain, and root-hyperplane infrastructure built on `PaperLib.AlgebraicGeometry.K3Surface.PeriodDomain`, `Projectivization`, and `AlgebraicGeometry.k3Lattice`:

1. **Complex K3 space, period domain, Hodge subspaces, roots, and polarized domains**: `K3ComplexSpace`, `k3ComplexForm`, `k3ComplexRe`, `k3ComplexIm`, `k3RealToComplex`, `k3ComplexConj`, `k3ComplexConjProj`, `k3PeriodDomain`, Hodge subspaces (`k3Hodge20`, `k3Hodge02`, `k3Hodge11`, `k3RealHodge11`, `k3HodgePosCone`), roots and quotients (`k3Roots`, `k3AlgRoots`, `k3OrthRoots`, `k3RootQuotient`, `infinite_k3RootQuotient_iff`), and polarized domains (`k3MarkedPolarizedClosure`, `k3MarkedPolarizedDomain`, `k3PolarizedPeriodClosure`, `k3RootHyperplane`, `k3PolarizedPeriodDomain`).
2. **Continuity of algebraic roots, local finiteness, openness, root primitivity, and witnesses**: `k3_period_continuity` (Burns–Rapoport continuity lemma), `finite_k3OrthRoots_inter_hodge11`, `k3_rootHyperplanes_locallyFinite`, `isOpen_k3PolarizedPeriodDomain`, `isPrimitive_of_mem_k3Roots`, `neg_ne_self_of_mem_k3Roots`, `k3RootHyperplane_neg`, and `[Nontrivial]` non-vacuity witnesses.

**Main declarations**

- `AlgebraicGeometry.K3ComplexSpace`, `AlgebraicGeometry.k3ComplexForm`, `AlgebraicGeometry.k3ComplexRe`, `AlgebraicGeometry.k3ComplexIm`, `AlgebraicGeometry.k3RealToComplex`, `AlgebraicGeometry.k3ComplexConj`, `AlgebraicGeometry.k3ComplexConjProj`, `AlgebraicGeometry.k3PeriodDomain`, `AlgebraicGeometry.k3Hodge20`, `AlgebraicGeometry.k3Hodge02`, `AlgebraicGeometry.k3Hodge11`, `AlgebraicGeometry.k3RealHodge11`, `AlgebraicGeometry.k3HodgePosCone`, `AlgebraicGeometry.k3Roots`, `AlgebraicGeometry.k3AlgRoots`, `AlgebraicGeometry.k3OrthRoots`, `AlgebraicGeometry.k3RootQuotient`, `AlgebraicGeometry.infinite_k3RootQuotient_iff`, `AlgebraicGeometry.k3MarkedPolarizedClosure`, `AlgebraicGeometry.k3MarkedPolarizedDomain`, `AlgebraicGeometry.k3PolarizedPeriodClosure`, `AlgebraicGeometry.k3RootHyperplane`, `AlgebraicGeometry.k3PolarizedPeriodDomain`.
- `AlgebraicGeometry.k3_period_continuity`, `AlgebraicGeometry.finite_k3OrthRoots_inter_hodge11`, `AlgebraicGeometry.k3_rootHyperplanes_locallyFinite`, `AlgebraicGeometry.isOpen_k3PolarizedPeriodDomain`, `AlgebraicGeometry.isPrimitive_of_mem_k3Roots`, `AlgebraicGeometry.neg_ne_self_of_mem_k3Roots`, `AlgebraicGeometry.k3RootHyperplane_neg`, `AlgebraicGeometry.k3PolarizedPeriod_nontrivial_witnesses`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.K3Surface.PolarizedPeriod` covering complex K3 period quadrics, degree-2d polarized K3 period domains, and (-2)-root hyperplane arrangements. (53 declarations; Pjateckii-Šapiro & Šafarevič 1971; Saint-Donat 1974; Huybrechts 2016)

**Sources**: [Huybrechts 2016](https://doi.org/10.1017/cbo9781316594193), *Lectures on K3 Surfaces*; [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Pjateckii-Šapiro & Šafarevič 1971](https://doi.org/10.1070/im1971v005n03abeh001075), *A Torelli Theorem for Algebraic Surfaces of Type K3*; [Saint-Donat 1974](https://doi.org/10.2307/2373709), *Projective Models of K-3 Surfaces*


### Affine Fermat Quartic K3 Charts and Combinatorial K3 Hodge Diamond Invariants

`PaperLib.AlgebraicGeometry.K3Surface.Quartic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/K3Surface/Quartic.lean) · 54 public theorems · 12 definitions · 498 lines

This module develops, under standard Lean axioms, two foundational ingredients for K3 surfaces:

1. **The homogeneous Fermat quartic polynomial and affine chart Jacobian smoothness** (`fermatQuarticHomogPoly`, `fermatQuarticChartPoly`, `fermatQuarticChartRing`, `fermatQuarticChartScheme`, `fermatQuarticChartToSpec`): over any commutative ring `R`, we define the homogeneous Fermat quartic polynomial `F₄ = X₀⁴ + X₁⁴ + X₂⁴ + X₃⁴ ∈ R[X₀, X₁, X₂, X₃]` and the dehomogenized affine chart polynomial `f₄ = 1 + Y₀⁴ + Y₁⁴ + Y₂⁴ ∈ R[Y₀, Y₁, Y₂]`, prove degree-`4` homogeneity and exact partial derivative formulas `∂F₄/∂Xᵢ = 4 Xᵢ³` and `∂f₄/∂Yⱼ = 4 Yⱼ³`, establish the Euler Jacobian identity `f₄ - ∑ⱼ (u Yⱼ) ∂f₄/∂Yⱼ = 1` whenever `4` has an inverse `u` in `R`, and deduce via `MvPolynomial.locally_isStandardSmoothOfRelativeDimension_quotient` that the affine Fermat quartic chart `fermatQuarticChartScheme R ⟶ Spec R` is smooth of relative dimension `2` whenever `IsUnit (4 : R)` (with vanishing partial derivatives when `(2 : R) = 0`). Only the affine chart `fermatQuarticChartScheme` is constructed as a scheme here, rather than the global projective hypersurface in `ℙ³`.
2. **Combinatorial weight-`2` K3 Hodge type, K3 Hodge diamond, and Noether's formula** (`k3HodgeNumbers`, `k3HodgeType`, `k3HodgeDiamond`, `k3BettiNumber`, `k3HolomorphicEulerChar`, `k3TopologicalEulerChar`, `k3HirzebruchSignature`): we construct the canonical combinatorial weight-`2` `TauCeti.Hodge.HodgeType` with `h^{2,0} = h^{0,2} = 1` and `h^{1,1} = 20`, prove support effectivity (`isEffective_k3HodgeType_apply`) and total rank `22`, define the combinatorial K3 Hodge diamond `h^{p,q}` (rather than sheaf or singular cohomology of a K3 scheme), prove Hodge conjugation symmetry `h^{p,q} = h^{q,p}` and Serre duality `h^{p,q} = h^{2-p, 2-q}`, and verify the Betti numbers `b₀ = b₄ = 1`, `b₁ = b₃ = 0`, `b₂ = 22`, holomorphic Euler characteristic `χ = 2`, topological Euler characteristic `e = 24`, Hirzebruch signature `τ = -16`, and the numerical Noether and Thom–Hirzebruch relations `12 χ = e` and `3 τ = -2 e`.

**Main declarations**

- `PaperLib.AlgebraicGeometry.fermatQuarticHomogPoly`, `PaperLib.AlgebraicGeometry.isHomogeneous_fermatQuarticHomogPoly`, `PaperLib.AlgebraicGeometry.pderiv_fermatQuarticHomogPoly`, `PaperLib.AlgebraicGeometry.fermatQuarticChartPoly`, `PaperLib.AlgebraicGeometry.pderiv_fermatQuarticChartPoly`, `PaperLib.AlgebraicGeometry.span_insert_pderiv_fermatQuarticChartPoly_eq_top`, `PaperLib.AlgebraicGeometry.fermatQuarticChartScheme`, `PaperLib.AlgebraicGeometry.fermatQuarticChartToSpec`, `PaperLib.AlgebraicGeometry.smoothOfRelativeDimension_fermatQuarticChartToSpec`.
- `PaperLib.AlgebraicGeometry.k3HodgeNumbers`, `PaperLib.AlgebraicGeometry.k3HodgeType`, `PaperLib.AlgebraicGeometry.isEffective_k3HodgeType_apply`, `PaperLib.AlgebraicGeometry.finsum_k3HodgeNumbers`, `PaperLib.AlgebraicGeometry.k3HodgeDiamond`, `PaperLib.AlgebraicGeometry.k3HodgeDiamond_symm`, `PaperLib.AlgebraicGeometry.k3HodgeDiamond_serre_duality`, `PaperLib.AlgebraicGeometry.k3BettiNumber`, `PaperLib.AlgebraicGeometry.k3HolomorphicEulerChar`, `PaperLib.AlgebraicGeometry.k3TopologicalEulerChar`, `PaperLib.AlgebraicGeometry.k3HirzebruchSignature`, `PaperLib.AlgebraicGeometry.k3_noether_formula`.

**Literature-linked results**

- *theorem, close match* — Proves the homogeneity, partial-derivative, Euler-identity, and affine-chart Jacobian smoothness theorems and the combinatorial K3 Hodge diamond, Betti, Euler-characteristic, signature, and Noether identities in `PaperLib.AlgebraicGeometry.K3Surface.Quartic`. (54 declarations; Saint-Donat 1974; Pjateckii-Šapiro & Šafarevič 1971; Huybrechts 2016)

**Sources**: [Huybrechts 2016](https://doi.org/10.1017/cbo9781316594193), *Lectures on K3 Surfaces*; [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Saint-Donat 1974](https://doi.org/10.2307/2373709), *Projective Models of K-3 Surfaces*; [Pjateckii-Šapiro & Šafarevič 1971](https://doi.org/10.1070/im1971v005n03abeh001075), *A Torelli Theorem for Algebraic Surfaces of Type K3*


### The K3 Root System, Realification Hyperplane Polarization, and Virtual Dimension

`PaperLib.AlgebraicGeometry.K3Surface.RootLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/K3Surface/RootLattice.lean) · 70 public theorems · 18 definitions · 844 lines

This module develops (under standard Lean axioms) root-system, realification, Baire hyperplane-avoidance, discrete lattice-ball finiteness, and virtual-dimension parity infrastructure on `AlgebraicGeometry.k3Lattice` on top of `PaperLib.AlgebraicGeometry.K3Surface.Lattice`, `PaperLib.AlgebraicGeometry.K3Surface.Severi`, `Mathlib`, and `TauCeti`:

1. **General real Baire hyperplane avoidance, discrete lattice ball finiteness, and real signature preservation**: for any finite-dimensional real normed space `V`, proper hyperplanes `LinearMap.ker f` (`f ≠ 0`) are closed and nowhere dense (`isNowhereDense_ker_of_ne_zero`), so any countable family of nonzero linear functionals admits a simultaneous nonvanishing vector (`exists_forall_ne_zero_of_countable`); discrete additive subgroups and integral `Basis`-spans intersect every norm ball in a finite set (`finite_addSubgroup_norm_le`, `finite_zspan_norm_le`); and real scalar extension preserves `sigPos` and `sigNeg` of any rational symmetric bilinear form (`sigPos_baseChange_real`, `sigNeg_baseChange_real`).
2. **The K3 root system `k3Roots`**: `k3Roots := {δ : k3Lattice | k3Lattice.integralForm δ δ = -2}` (equivalent to `k3Lattice.integralForm.IsNodalRoot`), symmetry (`-δ ∈ k3Roots ↔ δ ∈ k3Roots`), `0 ∉ k3Roots`, invariance under `IsometryEquiv` and `IntegralLattice.Isometry`, countability (`Countable k3Lattice`, `Countable k3Roots`), and infinitude (`Infinite k3Roots`) via `n ↦ r + n • e` for a `(-2)`-root `r` in $E_8(-1)$ and an orthogonal isotropic vector `e` in $U$.
3. **Realification `k3RealSpace` and generic root polarization**: `k3RealSpace := ℝ ⊗[ℤ] k3Lattice`, symmetric nondegenerate real pairing `k3RealForm` of signature `(3, 19)`, canonical embedding `k3ToReal : k3Lattice →+ k3RealSpace`, root-sign cones `k3PosRoots v` and `k3NegRoots v`, Baire existence of a generic hyperplane vector `v` avoiding all root hyperplanes, and the partition `k3Roots = k3PosRoots v ∪ k3NegRoots v` into disjoint countably infinite antipodal halves.
4. **K3 virtual dimension, characteristic vectors, parity, and ball finiteness**: characteristicity of `(2 : ℤ) • u` in `k3Lattice`, virtual dimension `k3VirtualDim u = B(u, u)` (`-2` on `k3Roots`), Seiberg–Witten parity sign `(-1)^1 = -1`, discrete lattice-ball finiteness `{u : k3Lattice | ‖e (k3ToReal u)‖ ≤ R}.Finite`, and `[Nontrivial]` witnesses.

**Main definitions**

- `AlgebraicGeometry.k3Roots`, `AlgebraicGeometry.k3BaseRoot`, `AlgebraicGeometry.k3BaseIsotropic`, `AlgebraicGeometry.k3RootSeq`: the K3 `(-2)`-root system and an infinite family of roots.
- `AlgebraicGeometry.k3RealSpace`, `AlgebraicGeometry.k3RealForm`, `AlgebraicGeometry.k3ToReal`, `AlgebraicGeometry.k3LatticeBasis`, `AlgebraicGeometry.k3RealBasis`, `AlgebraicGeometry.k3RealToEuclidean`, `AlgebraicGeometry.k3ToEuclidean`: realification, basis identification, and Euclidean norm embedding.
- `AlgebraicGeometry.k3PosRoots`, `AlgebraicGeometry.k3NegRoots`: positive and negative root half-systems cut out by a vector in `k3RealSpace`.
- `AlgebraicGeometry.k3VirtualDim`, `AlgebraicGeometry.k3SWParityExponent`: K3 Seiberg–Witten virtual dimension and orientation parity exponent.

**Main results**

- `AlgebraicGeometry.isNowhereDense_ker_of_ne_zero`, `AlgebraicGeometry.dense_iInter_compl_ker_of_countable`, `AlgebraicGeometry.exists_forall_ne_zero_of_countable`, `AlgebraicGeometry.finite_addSubgroup_norm_le`, `AlgebraicGeometry.finite_zspan_norm_le`, `AlgebraicGeometry.sigPos_baseChange_real`, `AlgebraicGeometry.sigNeg_baseChange_real`.
- `AlgebraicGeometry.mem_k3Roots_iff`, `AlgebraicGeometry.mem_k3Roots_iff_isNodalRoot`, `AlgebraicGeometry.neg_mem_k3Roots_iff`, `AlgebraicGeometry.zero_notMem_k3Roots`, `AlgebraicGeometry.isometryEquiv_mem_k3Roots_iff`, `AlgebraicGeometry.countable_k3Roots`, `AlgebraicGeometry.infinite_k3Roots`.
- `AlgebraicGeometry.isSymm_k3RealForm`, `AlgebraicGeometry.nondegenerate_k3RealForm`, `AlgebraicGeometry.sigPos_k3RealForm`, `AlgebraicGeometry.sigNeg_k3RealForm`, `AlgebraicGeometry.signature_k3RealForm`, `AlgebraicGeometry.k3ToReal_injective`, `AlgebraicGeometry.exists_generic_k3RealSpace`, `AlgebraicGeometry.k3Roots_eq_k3PosRoots_union_k3NegRoots`, `AlgebraicGeometry.infinite_k3PosRoots`, `AlgebraicGeometry.infinite_k3NegRoots`.
- `AlgebraicGeometry.isCharacteristicVector_two_smul_k3Lattice`, `AlgebraicGeometry.k3VirtualDim_eq`, `AlgebraicGeometry.k3VirtualDim_of_mem_k3Roots`, `AlgebraicGeometry.neg_one_pow_k3SWParityExponent`, `AlgebraicGeometry.finite_k3Lattice_norm_le_of_equiv`, `AlgebraicGeometry.finite_k3Lattice_norm_le`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.K3Surface.RootLattice` covering the (-2)-root system of the K3 lattice, Baire hyperplane avoidance for real polarizations, discrete lattice-ball finiteness, and virtual dimension parity. (73 declarations; Nikulin 1980; Sterk 1985; Huybrechts 2016)

**Sources**: [Huybrechts 2016](https://doi.org/10.1017/cbo9781316594193), *Lectures on K3 Surfaces*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*; [Sterk 1985](https://doi.org/10.1007/bf01168156), *Finiteness results for algebraic K3 surfaces*


### Section-Fibre Hyperbolic Planes, Unimodular Splittings, and K3 Frame Lattices

`PaperLib.AlgebraicGeometry.K3Surface.SectionFibre` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/K3Surface/SectionFibre.lean) · 94 public theorems · 24 definitions · 1,152 lines

This file develops level-$m$ section-fibre pairs in symmetric bilinear modules, unimodular orthogonal frame projections, integral-lattice section-fibre splittings, K3 frame and Néron–Severi lattice models, and the non-isometry of $E_8(-1)^{\oplus 2}$ and $D_{16}^+(-1)$.

**Main definitions**

- `PaperLib.LinearMap.BilinForm.IsSectionFibrePair`, `PaperLib.LinearMap.BilinForm.IsK3SectionFibrePair`: level-$m$ and level-$2$ (K3) section-fibre pairs in a symmetric bilinear module.
- `PaperLib.LinearMap.BilinForm.sectionFibreSubmodule`, `PaperLib.LinearMap.BilinForm.frameSubmodule`, `PaperLib.LinearMap.BilinForm.sectionFibreProj`, `PaperLib.LinearMap.BilinForm.frameProj`, `PaperLib.LinearMap.BilinForm.sectionFibreCoordEquiv`, `PaperLib.LinearMap.BilinForm.sectionFibreFrameEquiv`: complementary section-fibre and frame submodules, idempotent projections, and coordinate/splitting linear equivalences.
- `PaperLib.IntegralLattice.sectionFibreLattice`, `PaperLib.IntegralLattice.k3SectionFibreLattice`: model rank-$2$ section-fibre lattices $U_{[m]}$ and $U_{[2]}$.
- `PaperLib.IntegralLattice.sectionFibreEvenIsometry`, `PaperLib.IntegralLattice.k3SectionFibreIsometry`, `PaperLib.IntegralLattice.sectionFibreSplittingIsometry`, `PaperLib.IntegralLattice.sectionFibreDiscriminantQuadraticIsometry`: integral-lattice isometries $U_{[2k]} \cong U$, $L \cong U_{[m]} \oplus L|_{W_{f, o}}$, and $A_L \cong A_W$.
- `PaperLib.AlgebraicGeometry.k3TranscendentalFrameLattice`, `PaperLib.AlgebraicGeometry.k3LatticeIsoSectionFibre`, `PaperLib.AlgebraicGeometry.k3Picard19Lattice`, `PaperLib.AlgebraicGeometry.k3Picard20Lattice`, `PaperLib.AlgebraicGeometry.negativeTypeD₁₆PlusLattice`: K3 frame, $E_8(-1)^{\oplus 2}$-framed Picard-rank-$19$/$20$ Néron–Severi models (Morrison's $M_k$ family and its diagonal rank-$20$ extension), and the negative-definite spinor-glued lattice $D_{16}^+(-1)$.

**Main results**

- `PaperLib.LinearMap.BilinForm.isCompl_sectionFibreSubmodule_frameSubmodule` and `PaperLib.LinearMap.BilinForm.norm_frameProj_section`: orthogonal direct-sum splitting and translated section norm formula.
- `PaperLib.IntegralLattice.isEven_sectionFibreLattice_iff`, `PaperLib.IntegralLattice.signature_eq_hyperbolic_iff_of_sectionFibrePair`: evenness dichotomy for $U_{[m]}$ and hyperbolic frame signature criterion.
- `PaperLib.AlgebraicGeometry.isEmpty_isometry_negativeE₈Pair_negativeTypeD₁₆Plus`: non-isometry of the rank-$16$ even unimodular frames $E_8(-1)^{\oplus 2}$ and $D_{16}^+(-1)$.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.K3Surface.SectionFibre` (K3Surface.SectionFibre). (15 declarations; Shioda 1990; Nikulin 1980)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.K3Surface.SectionFibre` (K3Surface.SectionFibre). (15 declarations; Shioda 1990; Nikulin 1980)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.K3Surface.SectionFibre` (K3Surface.SectionFibre). (15 declarations; Shioda 1990; Nikulin 1980)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.K3Surface.SectionFibre` (K3Surface.SectionFibre). (15 declarations; Shioda 1990; Nikulin 1980)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.K3Surface.SectionFibre` (K3Surface.SectionFibre). (15 declarations; Shioda 1990; Nikulin 1980)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.K3Surface.SectionFibre` (K3Surface.SectionFibre). (15 declarations; Shioda 1990; Nikulin 1980)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.K3Surface.SectionFibre` (K3Surface.SectionFibre). (6 declarations; Shioda 1990; Nikulin 1980)

**Sources**: [Huybrechts 2016](https://doi.org/10.1017/cbo9781316594193), *Lectures on K3 Surfaces*; [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Shioda 1990](https://openalex.org/W100965798), *On the Mordell-Weil Lattices*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*


### Polarized Néron–Severi Lattices, Hodge Index Inequalities, Nodal Reflections, and Severi Theory

`PaperLib.AlgebraicGeometry.K3Surface.Severi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/K3Surface/Severi.lean) · 122 public theorems · 11 definitions · 959 lines

On a projective K3 surface $X$, the Néron–Severi lattice $\mathrm{NS}(X) \cong \mathrm{Pic}(X)$ carries a symmetric bilinear intersection pairing $B$ of hyperbolic signature $(1, \rho(X) - 1)$, a degree-$2d$ polarization class $h$ with $B(h, h) = 2 d > 0$, nodal $(-2)$-roots $\delta$ representing smooth rational curves, and trivial canonical class $K_X = 0$.

**Main declarations**

- `LinearMap.BilinForm.IsPolarizationClass`, `LinearMap.BilinForm.primitiveSubmodule`, `LinearMap.BilinForm.primitiveProjection`, `LinearMap.BilinForm.norm_primitiveProjection_eq`, `LinearMap.BilinForm.isCompl_span_primitiveSubmodule`.
- `LinearMap.BilinForm.HasHodgeIndexAt`, `LinearMap.BilinForm.HasHodgeIndexAt.mul_le_sq`, `LinearMap.BilinForm.HasHodgeIndexAt.mul_eq_sq_iff`, `LinearMap.BilinForm.HasHodgeIndexAt.mul_eq_sq_iff_smul_eq`, `LinearMap.BilinForm.HasHodgeIndexAt.ne_zero_of_pos_norm`, `LinearMap.BilinForm.HasHodgeIndexAt.eq_zero_of_nonneg_of_ortho`, `LinearMap.BilinForm.HasHodgeIndexAt.pairing_pos_of_pos_cone`.
- `LinearMap.BilinForm.IsNodalRoot`, `LinearMap.BilinForm.nodalReflection`, `LinearMap.BilinForm.map_nodalReflection`, `LinearMap.BilinForm.det_nodalReflection`, `LinearMap.BilinForm.posCone`, `LinearMap.BilinForm.weylChamber`, `LinearMap.BilinForm.smul_mem_weylChamber`, `LinearMap.BilinForm.add_mem_weylChamber`.
- `LinearMap.BilinForm.k3ArithmeticGenus`, `LinearMap.BilinForm.two_mul_k3ArithmeticGenus_sub_two`, `LinearMap.BilinForm.k3ArithmeticGenus_add`, `LinearMap.BilinForm.k3ArithmeticGenus_nodalReflection`, `LinearMap.BilinForm.severiGeometricGenus`, `LinearMap.BilinForm.severiGeometricGenus_nonneg_iff`, `LinearMap.BilinForm.severiGeometricGenus_eq_zero_iff`, `LinearMap.BilinForm.strictTransform_selfIntersection`.
- `LinearMap.BilinForm.polarizedRankTwoForm`, `LinearMap.BilinForm.isPolarizationClass_polarizedRankTwoForm`, `LinearMap.BilinForm.hasHodgeIndexAt_polarizedRankTwoForm`, `LinearMap.BilinForm.isNodalRoot_polarizedRankTwoForm_snd`, `LinearMap.BilinForm.not_isNodalRoot_polarizedRankTwoForm_fst`, `LinearMap.BilinForm.not_hasHodgeIndexAt_polarizedRankTwoForm_snd`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.K3Surface.Severi` covering polarized Néron-Severi lattices of K3 surfaces, hyperbolic Cauchy-Schwarz Hodge index inequalities, (-2)-nodal Picard-Lefschetz reflections, and Severi curve arithmetic. (122 declarations; Saint-Donat 1974; Sterk 1985; Huybrechts 2016)

**Sources**: [Huybrechts 2016](https://doi.org/10.1017/cbo9781316594193), *Lectures on K3 Surfaces*; [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Saint-Donat 1974](https://doi.org/10.2307/2373709), *Projective Models of K-3 Surfaces*; [Sterk 1985](https://doi.org/10.1007/bf01168156), *Finiteness results for algebraic K3 surfaces*


### Singular K3 Transcendental Lattices, Shioda--Inose Scaling, and Extremal Fibrations

`PaperLib.AlgebraicGeometry.K3Surface.ShiodaInose` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/K3Surface/ShiodaInose.lean) · 99 public theorems · 15 definitions · 991 lines

Flags: 1 formalization caveat

This module formalizes the Shioda--Inose transcendental lattice calculus on singular K3 surfaces, Nikulin K3 graph gluing to signature $(3, 0, 19)$, extremal elliptic K3 fibrations and their sharp singular-fibre cardinality bounds $3 \le |\mathcal{F}| \le 6$, and the sharp Cox--Parry / Shioda Mordell--Weil rank bounds $r_{\mathrm{MW}} \le 18$ (complex/Hodge-admissible, with non-unimodular Mordell--Weil lattice of discriminant $\ge 3$ at $r_{\mathrm{MW}} = 18$) versus $r_{\mathrm{MW}} \le 20$ (supersingular-admissible).

**Main definitions**

- `PaperLib.IntegralLattice.evenBinaryMatrix`, `PaperLib.IntegralLattice.evenBinaryLattice`, `PaperLib.IntegralLattice.IsSingularK3TranscendentalTriple`, `PaperLib.IntegralLattice.kummerDouble`: even binary Gram lattices $T(a, b, c)$, singular K3 transcendental triples ($a > 0$, $4 a c - b^2 > 0$), and the Shioda--Inose Kummer double $T(2) := 2 \cdot T$.
- `PaperLib.ReductionSymbol.IsHodgeAdmissibleK3`, `PaperLib.ReductionSymbol.IsSupersingularAdmissibleK3`, `PaperLib.ReductionSymbol.IsExtremalK3Config`, `PaperLib.ReductionSymbol.extremalTranscendentalDet`: Hodge-admissible, supersingular-admissible, and extremal elliptic K3 configurations, together with the guarded extremal transcendental determinant $D_{\mathrm{ext}}(\mathcal{F}, \tau) = D_{\mathrm{fib}}(\mathcal{F}) / \tau^2$.
- `PaperLib.ReductionSymbol.extremalWitnessDisc3IIStarIV`, `extremalWitnessDisc3IVStar3`, `extremalWitnessDisc4IIStarI2`, `extremalWitnessMult6I4`, `maxRankWitness24I1`, `maxRankWitness12II`: explicit extremal and maximal-rank K3 fibre configurations.

**Main results**

- `PaperLib.IntegralLattice.IsSingularK3TranscendentalTriple.three_le_det`, `PaperLib.IntegralLattice.three_le_discriminant_evenBinaryLattice`, `PaperLib.IntegralLattice.nonempty_isometry_eisenstein_typeARootLattice_two`, `PaperLib.IntegralLattice.gaussianIsometryA1OrthogonalSum`: sharp minimum discriminant $3$, Eisenstein ($A_2$, $\mathrm{disc} = 3$) and Gaussian ($A_1^{\oplus 2}$, $\mathrm{disc} = 4$) minimal realizations, and $T(2)$ scaling of $\det$, $\mathrm{disc}$, and $|A_T|$ by $4$.
- `PaperLib.IntegralLattice.nikulin_k3_glueAlongDiscriminant`: Nikulin graph gluing of any even nondegenerate rank-$20$ lattice $S$ of signature $(1, 0, 19)$ with $T(a, b, c)$ into an even unimodular rank-$22$ lattice of K3 signature $(3, 0, 19)$, forcing $\mathrm{disc}(S) = 4 a c - b^2$ and $\det(S) = -(4 a c - b^2)$.
- `PaperLib.ReductionSymbol.three_le_card_and_card_le_six_of_isExtremalK3Config`, `PaperLib.ReductionSymbol.card_eq_three_iff_forall_isAdditive_of_isExtremalK3Config`, `PaperLib.ReductionSymbol.card_eq_six_iff_forall_isMultiplicative_of_isExtremalK3Config`: sharp singular-fibre count $3 \le |\mathcal{F}| \le 6$ and characterization of the two boundary cases.
- `PaperLib.ReductionSymbol.mwRank_le_eighteen_of_isHodgeAdmissibleK3`, `PaperLib.ReductionSymbol.mwRank_eq_eighteen_iff_of_isHodgeAdmissibleK3`, `PaperLib.ReductionSymbol.mwRank_le_twenty_of_isSupersingularAdmissibleK3`, `PaperLib.ReductionSymbol.mwRank_eq_twenty_iff_of_isSupersingularAdmissibleK3`, `PaperLib.IntegralLattice.not_isUnimodular_of_isEven_isPosDef_finrank_eighteen`: sharp complex ($\le 18$) and supersingular ($\le 20$) Mordell--Weil rank bounds and Cox--Parry non-unimodularity of rank-$18$ even positive-definite Mordell--Weil lattices.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.K3Surface.ShiodaInose` (K3Surface.ShiodaInose). (15 declarations; Shioda & Inose 1977; Shioda 1990; Nikulin 1980)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.K3Surface.ShiodaInose` (K3Surface.ShiodaInose). (15 declarations; Shioda & Inose 1977; Shioda 1990; Nikulin 1980)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.K3Surface.ShiodaInose` (K3Surface.ShiodaInose). (15 declarations; Shioda & Inose 1977; Shioda 1990; Nikulin 1980)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.K3Surface.ShiodaInose` (K3Surface.ShiodaInose). (15 declarations; Shioda & Inose 1977; Shioda 1990; Nikulin 1980)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.K3Surface.ShiodaInose` (K3Surface.ShiodaInose). (15 declarations; Shioda & Inose 1977; Shioda 1990; Nikulin 1980)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.K3Surface.ShiodaInose` (K3Surface.ShiodaInose). (15 declarations; Shioda & Inose 1977; Shioda 1990; Nikulin 1980)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.K3Surface.ShiodaInose` (K3Surface.ShiodaInose). (9 declarations; Shioda & Inose 1977; Shioda 1990; Nikulin 1980)

**Sources**: [Huybrechts 2016](https://doi.org/10.1017/cbo9781316594193), *Lectures on K3 Surfaces*; [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Shioda & Inose 1977](https://doi.org/10.1017/cbo9780511569197.010), *On Singular K 3 Surfaces*; [Shioda 1990](https://openalex.org/W100965798), *On the Mordell-Weil Lattices*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*


### Shioda Orthogonal Projections, Mordell–Weil Lattices, and Discriminant Identities

`PaperLib.AlgebraicGeometry.K3Surface.ShiodaProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/K3Surface/ShiodaProjection.lean) · 71 public theorems · 22 definitions · 1,116 lines

Flags: 1 formalization caveat

For a negative-definite integral lattice `W : IntegralLattice V` and a submodule `R₀ : Submodule ℤ W`, Shioda's orthogonal projection splits the ambient rational vector space `V` into `W.ambientSpan R₀` and `PaperLib.IntegralLattice.ambientOrthogonal W R₀`, inducing the narrow and full Mordell–Weil lattices, Shioda's rational height pairing, the local inverse-Gram correction formula, and Shioda's determinant–torsion–regulator identity.

**Main definitions**

- `PaperLib.IntegralLattice.ambientOrthogonal`
- `PaperLib.IntegralLattice.primitiveSaturation`
- `PaperLib.IntegralLattice.saturationQuotient`
- `PaperLib.IntegralLattice.saturationIndex`
- `PaperLib.IntegralLattice.essentialSubmodule`
- `PaperLib.IntegralLattice.narrowMordellWeilLattice`
- `PaperLib.IntegralLattice.essentialAmbientSubmodule`
- `PaperLib.IntegralLattice.essentialEquivAmbient`
- `PaperLib.IntegralLattice.fibreRatProj`
- `PaperLib.IntegralLattice.shiodaRatProj`
- `PaperLib.IntegralLattice.shiodaAmbientProj`
- `PaperLib.IntegralLattice.projectedMordellWeilSubmodule`
- `PaperLib.IntegralLattice.shiodaHeightPairing`
- `PaperLib.IntegralLattice.shiodaHeight`
- `PaperLib.IntegralLattice.quotientPrimitiveSaturationEquiv`
- `PaperLib.IntegralLattice.essentialAmbientLattice`
- `PaperLib.IntegralLattice.narrowMordellWeilIsometryEssentialAmbient`
- `PaperLib.IntegralLattice.gluingIndex`
- `PaperLib.IntegralLattice.quotientGluedEquiv`
- `PaperLib.IntegralLattice.mordellWeilRegulator`

**Main results**

- `PaperLib.IntegralLattice.isCompl_ambientSpan_ambientOrthogonal`
- `PaperLib.IntegralLattice.finrank_eq_add_finrank_narrowMordellWeilLattice`
- `PaperLib.IntegralLattice.neg_form_eq_add_shiodaHeightPairing`
- `PaperLib.IntegralLattice.projectedMordellWeilSubmodule_eq_dualSubmodule_of_isUnimodular`
- `PaperLib.IntegralLattice.fibreRatProj_eq_sum_inv_gram`
- `PaperLib.IntegralLattice.shiodaHeight_eq_sub_dotProduct_inv_gram`
- `PaperLib.IntegralLattice.mordellWeilRegulator_eq_abs_det_shiodaHeightPairing`
- `PaperLib.IntegralLattice.discriminant_mul_gluingIndex_sq`
- `PaperLib.IntegralLattice.discriminant_restrict_eq_mul_saturationIndex_sq`
- `PaperLib.IntegralLattice.discriminant_mul_saturationIndex_sq_eq_regulator_mul`

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.K3Surface.ShiodaProjection` (K3Surface.ShiodaProjection). (15 declarations; Shioda 1990; Oguiso & Shioda 1991; Nikulin 1980)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.K3Surface.ShiodaProjection` (K3Surface.ShiodaProjection). (15 declarations; Shioda 1990; Oguiso & Shioda 1991; Nikulin 1980)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.K3Surface.ShiodaProjection` (K3Surface.ShiodaProjection). (15 declarations; Shioda 1990; Oguiso & Shioda 1991; Nikulin 1980)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.K3Surface.ShiodaProjection` (K3Surface.ShiodaProjection). (15 declarations; Shioda 1990; Oguiso & Shioda 1991; Nikulin 1980)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.K3Surface.ShiodaProjection` (K3Surface.ShiodaProjection). (11 declarations; Shioda 1990; Oguiso & Shioda 1991; Nikulin 1980)

**Sources**: [Huybrechts 2016](https://doi.org/10.1017/cbo9781316594193), *Lectures on K3 Surfaces*; [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Shioda 1990](https://openalex.org/W100965798), *On the Mordell-Weil Lattices*; [Oguiso & Shioda 1991](https://openalex.org/W1541037870), *The Mordell-Weil Lattice of a Rational Elliptic Surface*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*


### The Beauville–Voisin Tautological Chow Ring, Mukai Chern Characters, and the Yau–Zaslow Formula

`PaperLib.AlgebraicGeometry.K3Surface.Tautological` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/K3Surface/Tautological.lean) · 160 public theorems · 24 definitions · 1,157 lines

Algebraic and enumerative theory of the Beauville–Voisin tautological Chow ring of a K3 surface, Mukai's Chern-character and Riemann–Roch calculus, and the Yau–Zaslow divisor-sum recursion:

1. **Beauville–Voisin ring (`BeauvilleVoisinRing`)**: graded `R`-algebra on `R ⊕ P ⊕ R` over `B : LinearMap.BilinForm R P`, canonical classes `pointClass` and `tangentChernTwo`, `ofDivisor`, `degreeTrace`, `tracePairing`, commutativity/symmetry/nondegeneracy criteria, and functoriality.
2. **Chern characters and Hirzebruch–Riemann–Roch**: `lineBundleChern`, `toddClass`, `sqrtToddClass`, `toMukaiVector`, `dualInvolution` (`dualInvolutionAlgEquiv`), `eulerChar`, and `riemannRochPairing`, proving `(√td_X)^2 = td_X`, exponential multiplication, K3 HRR, and Mukai's isometric identity `riemannRochPairing_eq_neg_mukai`.
3. **Yau–Zaslow generating series**: `divisorSumOne`, `yauZaslowRat`, and `yauZaslowCount`, proving the logarithmic-derivative recursion, Cauchy convolution, partition comparison at `c = 1`, positivity, strict monotonicity, K3 counts `1, 24, 324, 3200, 25650`, and witnesses.

**Main declarations**

- `AlgebraicGeometry.BeauvilleVoisinRing`, `pointClass`, `tangentChernTwo`, `ofDivisor`, `degreeTrace`, `tracePairing`, `map`, `mul_comm_iff_isSymm`, `commRingOfIsSymm`, `isSymm_tracePairing_iff`, `nondegenerate_tracePairing_iff`.
- `lineBundleChern`, `toddClass`, `sqrtToddClass`, `toMukaiVector`, `dualInvolution`, `dualInvolutionAlgEquiv`, `eulerChar`, `riemannRochPairing`, `riemannRochPairing_eq_neg_mukai`.
- `AlgebraicGeometry.divisorSumOne`, `AlgebraicGeometry.yauZaslowRat`, `AlgebraicGeometry.yauZaslowCount`, `AlgebraicGeometry.mul_yauZaslowRat_succ`, `AlgebraicGeometry.yauZaslowRat_pos`, `AlgebraicGeometry.yauZaslowCount_lt_succ`, `AlgebraicGeometry.yauZaslowCount_zero`, `AlgebraicGeometry.yauZaslowCount_one`, `AlgebraicGeometry.yauZaslowCount_two`, `AlgebraicGeometry.yauZaslowCount_three`, `AlgebraicGeometry.yauZaslowCount_four`.

**Literature-linked results**

- *theorem, close match* — Proves the recursive identities, initial values, and formal power-series relations for the Yau-Zaslow curve-counting invariants on K3 surfaces. (30 declarations; Yau & Zaslow 1996; Beauville 1999)
- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.AlgebraicGeometry.K3Surface.Tautological` covering the Beauville-Voisin tautological Chow subring of a K3 surface, Mukai Chern characters and Riemann-Roch pairings, and the Yau-Zaslow rational-curve generating recursion. (131 declarations; Beauville & Voisin 2004; Mukai 1984; Yau & Zaslow 1996; Beauville 1999)

**Sources**: [Huybrechts 2016](https://doi.org/10.1017/cbo9781316594193), *Lectures on K3 Surfaces*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Yau & Zaslow 1996](https://doi.org/10.1016/0550-3213(96)00176-9), *BPS states, string duality, and nodal curves on K3*; [Beauville 1999](https://doi.org/10.1215/s0012-7094-99-09704-1), *Counting rational curves on K3 surfaces*; [Beauville & Voisin 2004](https://doi.org/10.1090/s1056-3911-04-00341-8), *On the Chow ring of a K3 surface*; [Mukai 1984](https://doi.org/10.1007/bf01389137), *Symplectic structure of the moduli space of sheaves on an abelian or K3 surface*


### K3 Torsion Glue Codes, Prime Torsion Bounds, and Niemeier Root Separation

`PaperLib.AlgebraicGeometry.K3Surface.TorsionGlue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/K3Surface/TorsionGlue.lean) · 89 public theorems · 17 definitions · 1,062 lines

Flags: 1 formalization caveat

This module formalizes the Shimada--Nishiyama ADE torsion glue-minimum theory on elliptic K3 surfaces: fibre-root rigidity for K3 torsion glue codes, the disjoint-section Shioda height bound via coset minima, Shimada's sharp prime torsion bound $p \in \{2, 3, 5, 7\}$ under $e(\mathcal{F}) \le 24$, explicit semistable K3 realizations for $p \in \{2, 3, 5, 7\}$, and Niemeier root-count separation together with the minimum-norm bound $\ge 4$ on sublattices of the rootless Leech lattice.

**Main definitions**

- `PaperLib.DynkinType.IsK3TorsionGlueCode`, `PaperLib.DynkinType.k3TorsionSaturationLattice`: K3 torsion glue codes and their glued primitive saturation lattices $\overline{R}_H$.
- `PaperLib.ReductionSymbol.totalRootDeterminant`, `PaperLib.ReductionSymbol.cyclicGlueMin`, `PaperLib.ReductionSymbol.primeTorsionLocalWeight`: total fibre root determinant, cyclic coset minimum, and local prime-$p$ torsion weight.
- `PaperLib.ReductionSymbol.k3PrimeTorsion2Fibres`, `k3PrimeTorsion3Fibres`, `k3PrimeTorsion5Fibres`, `k3PrimeTorsion7Fibres`, and `PaperLib.DynkinType.k3Prime2GlueCode`, `k3Prime3GlueCode`, `k3Prime5GlueCode`, `k3Prime7GlueCode`: explicit semistable K3 configurations and genuine K3 torsion glue codes realizing $p = 2, 3, 5, 7$.

**Main results**

- `PaperLib.DynkinType.image_vectorsOfNorm_two_k3TorsionSaturationLattice`, `PaperLib.DynkinType.span_vectorsOfNorm_two_k3TorsionSaturationLattice`: norm-$2$ fibre-root rigidity for glued saturation lattices $\overline{R}_H$.
- `PaperLib.DynkinType.four_sub_sum_norm_le_four_sub_sum_glueMinimum`, `PaperLib.DynkinType.four_sub_sum_norm_eq_zero_iff_of_norm_eq_glueMinimum`: disjoint-section Shioda height bound $4 - \sum_i B(v_i, v_i) \le 4 - \sum_i \mu_{t_i}(a_i)$ and $\mu(a) = 4$ torsion criterion.
- `PaperLib.ReductionSymbol.prime_mem_two_three_five_seven_of_k3_torsion`, `PaperLib.ReductionSymbol.not_k3_prime_torsion_of_eleven_le`: Shimada's sharp prime torsion bound $p \in \{2, 3, 5, 7\}$ on elliptic K3 surfaces.
- `PaperLib.NiemeierType.niemeier_classification_and_leech_separation`, `PaperLib.IntegralLattice.minimum_le_integralNorm_restrict`, `PaperLib.four_le_integralNorm_restrict_leechLattice`: Niemeier root-count separation of the Leech row and the minimum nonzero integral norm bound $\ge 4$ on sublattices of `TauCeti.leechLattice`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.K3Surface.TorsionGlue` (K3Surface.TorsionGlue). (15 declarations; Shimada 2000; Nishiyama 1996; Shioda 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.K3Surface.TorsionGlue` (K3Surface.TorsionGlue). (15 declarations; Shimada 2000; Nishiyama 1996; Shioda 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.K3Surface.TorsionGlue` (K3Surface.TorsionGlue). (15 declarations; Shimada 2000; Nishiyama 1996; Shioda 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.K3Surface.TorsionGlue` (K3Surface.TorsionGlue). (15 declarations; Shimada 2000; Nishiyama 1996; Shioda 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.K3Surface.TorsionGlue` (K3Surface.TorsionGlue). (15 declarations; Shimada 2000; Nishiyama 1996; Shioda 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.K3Surface.TorsionGlue` (K3Surface.TorsionGlue). (14 declarations; Shimada 2000; Nishiyama 1996; Shioda 1990)

**Sources**: [Huybrechts 2016](https://doi.org/10.1017/cbo9781316594193), *Lectures on K3 Surfaces*; [Barth, Hulek, Peters & Van de Ven 2004](https://doi.org/10.1007/978-3-642-57739-0), *Compact Complex Surfaces*; [Shimada 2000](https://doi.org/10.1307/mmj/1030132587), *On elliptic K3 surfaces.*; [Nishiyama 1996](https://doi.org/10.4099/math1924.22.293), *The Jacobian fibrations on some K3 surfaces and their Mordell-Weil groups*; [Shioda 1990](https://openalex.org/W100965798), *On the Mordell-Weil Lattices*


