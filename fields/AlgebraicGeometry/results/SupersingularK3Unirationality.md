# Supersingular K3 Unirationality

Area `PaperLib.AlgebraicGeometry.SupersingularK3Unirationality` of DeepMind's PaperLib: 6 modules, 289 public theorems, 88 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineAtlas` | 57 | Four-Chart Affine Atlases (`AffineAtlas4`) |
| `ArtinLattice` | 97 | $p$-Elementary Neron-Severi Lattices, Artin Invariants, and Milgram-Nikulin Arithmetic |
| `HasseInvariant` | 10 | Hasse Invariant Criterion and Supersingular Legendre Curves |
| `HirzebruchSurface` | 45 | Hirzebruch Surfaces `𝔽_d` Over Any Commutative Ring |
| `ShiodaFermat` | 77 | General Fermat Surfaces and Shioda's Hermitian Fermat Unirational Parametrization |
| `SupersingularEndomorphism` | 3 | Noncommutativity and Rank Four of Supersingular Endomorphism Algebras |

### Four-Chart Affine Atlases (`AffineAtlas4`)

`PaperLib.AlgebraicGeometry.SupersingularK3Unirationality.AffineAtlas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SupersingularK3Unirationality/AffineAtlas.lean) · 57 public theorems · 31 definitions · 1,073 lines

This module introduces a reusable four-chart affine gluing construction `AffineAtlas4` indexed by `Bool × Bool` for `k`-schemes whose four affine charts embed into a common ambient `k`-algebra.

**Public declarations** (extracted from source; the module docstring lists none)

`AffineAtlas4`, `ovElem`, `Overlap`, `Triple`, `embOv`, `embTr`, `toOverlap`, `trans`, `inr`, `toTripleLeft`, `toTripleRight`, `cycleAux`, `cycle`, `pullbackTripleIso`, `glueData`, `scheme`, `chartι`, `chartOpen`, `toSpec`, `overSpec`, `desc`, `isIntegral`, `denseOpen`, `denseι`, `lift01ToDense`, `lift10ToDense`, `toDenseRing`, `evalSections`, `sectionsIsoOfOpenImmersion`, `chartSectionsIso`, `ovToDenseRing`, `overlapSectionsIso`, `subsingleton_cohomology_one_trivial`

**Literature-linked results**

- *theorem, exact match* — Four-chart affine gluing atlas with pairwise overlap and triple-overlap localization transitions. (5 declarations; Hartshorne 1977; Grothendieck & Dieudonné 1971)
- *theorem, exact match* — Chart section evaluation injectivity and Čech H^1(X, O_X) vanishing criterion on four-chart atlases. (5 declarations; Hartshorne 1977; Görtz & Wedhorn 2023)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Görtz & Wedhorn 2023](https://doi.org/10.1007/978-3-658-43031-3), *Algebraic geometry II: cohomology of schemes*


### $p$-Elementary Neron-Severi Lattices, Artin Invariants, and Milgram-Nikulin Arithmetic

`PaperLib.AlgebraicGeometry.SupersingularK3Unirationality.ArtinLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SupersingularK3Unirationality/ArtinLattice.lean) · 97 public theorems · 11 definitions · 1,061 lines

Develops $p$-elementary integral lattices (`IsPElementary`, `pElementaryLength`) and Artin's supersingular K3 Neron-Severi invariant $\sigma_0$ (`IsArtinSupersingularK3Lattice`), signature $(1, 0, 21)$ Milgram-Nikulin arithmetic, odd-prime Legendre determinant and $p \equiv 3 \pmod{4}$ parity laws vs.\ `oddLengthFiveWitness` at $p = 5$, dyadic Nikulin laws at $p = 2$, and explicit Artin supersingular K3 lattice models at $p = 2$ and $p = 4m + 3$.

**Main declarations**

- `TauCeti.IntegralLattice.IsPElementary`, `TauCeti.IntegralLattice.pElementaryLength`, `IsPElementary.pElementaryLength_eq_finrank_zmod`, `IsPElementary.nonempty_discriminantGroup_addEquiv`, `IsPElementary.discriminant_eq_pow`, `IsPElementary.pElementaryLength_le_finrank`, `pElementaryLength_orthogonalSum`, `isUnimodular_iff_isPElementary_and_pElementaryLength_eq_zero`, `IsUnimodular.isPElementary_smul`, `IsUnimodular.pElementaryLength_smul`.
- `AlgebraicGeometry.IsArtinSupersingularK3Lattice`, `oddLengthFiveWitness`, `exists_oddCyclic_pi_isometry_of_signature_one_zero_twenty_one`, `even_pElementaryLength_of_signature_one_zero_twenty_one_of_mod_four_eq_three`, `prod_legendreSym_of_isArtinSupersingularK3Lattice`, `discriminantQuadratic_add_self_and_isometry_dyadicV_of_length_two`, `pElementaryLength_two_le_twenty_of_quadratic_add_self_eq_zero`, `negativeD₄Lattice`, `artinTwoSigmaOneLattice`, `artinTwoSigmaTwoLattice`, `binary3Mod4Matrix`, `binary3Mod4Lattice`, `artin3Mod4SigmaOneLattice`, `artin3Mod4SigmaTwoLattice`, `not_isArtinSupersingularK3Lattice_k3Lattice`.

**Literature-linked results**

- *theorem, exact match* — p-elementary integral lattices, Artin invariant length 2*sigma, and explicit supersingular K3 Néron-Severi models. (8 declarations; Artin 1974; Rudakov & Shafarevich 1976; Nikulin 1980; Huybrechts 2016)
- *theorem, exact match* — Milgram-Nikulin discriminant congruence, Artin lattice characterization, and explicit sigma=1,2 witnesses. (8 declarations; Artin 1974; Rudakov & Shafarevich 1983; Nikulin 1980)

**Sources**: [Huybrechts 2016](https://doi.org/10.1017/cbo9781316594193), *Lectures on K3 Surfaces*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Cossec & Dolgachev 1989](https://doi.org/10.1007/978-1-4612-3696-2), *Enriques Surfaces I*; [Artin 1974](https://doi.org/10.24033/asens.1279), *Supersingular K3 surfaces*; [Rudakov & Shafarevich 1976](https://doi.org/10.1070/im1976v010n06abeh001833), *Inseparable morphisms of algebraic surfaces*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*; [Rudakov & Shafarevich 1983](https://doi.org/10.1007/bf01094758), *Surfaces of type K3 over fields of finite characteristic*


### Hasse Invariant Criterion and Supersingular Legendre Curves

`PaperLib.AlgebraicGeometry.SupersingularK3Unirationality.HasseInvariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SupersingularK3Unirationality/HasseInvariant.lean) · 10 public theorems · 1 definitions · 1,255 lines

Over a field `K` of prime characteristic `p`, this module establishes:

1. **Hasse invariant criterion**: an elliptic curve `W` over `K` is supersingular if and only if `PowerSeries.coeff (p - 1) (formalGroup W).invariantDifferential = 0`.
2. **Legendre Hasse polynomial**: for the Legendre curve `E_λ = TauCeti.freyCurve 1 (-λ)` (`y² = x(x - 1)(x - λ)`) in odd prime characteristic `p`, the `(p - 1)`-th coefficient of its formal invariant differential equals `H_p(λ) = (-1)^m ∑_{i=0}^m C(m, i)^2 λ^i` (`m = (p - 1) / 2`), which has degree `m ≥ 1` and does not vanish at `0` or `1`.
3. **Existence & classification of supersingular Legendre models**: over an algebraically closed field `k` of odd prime characteristic `p`, a supersingular Legendre curve exists and every supersingular curve over `k` is isomorphic via a `VariableChange k` to `freyCurve 1 (-λ)` for a root `λ` of `H_p`.

**Public declarations** (extracted from source; the module docstring lists none)

`formalSeries_mulByIntIsogenyOfNeZero`, `formalSeries_relativeFrobeniusIsogeny`, `coeff_one_formalSeries_eq_of_pullbackDifferential_eq_smul`, `isSupersingular_iff_coeff_invariantDifferential_eq_zero`, `hassePoly`, `coeff_invariantDifferential_freyCurve_eq_hassePoly`, `hassePoly_eval_zero_ne_zero`, `hassePoly_eval_one_ne_zero`, `natDegree_hassePoly`, `exists_supersingular_freyCurve`, `exists_variableChange_eq_freyCurve_root_hassePoly`

**Literature-linked results**

- *theorem, exact match* — Hasse polynomial controlling supersingularity in the Legendre family of elliptic curves. (1 declaration; Silverman 1986; Deuring 1941; Hartshorne 1977)
- *theorem, exact match* — Formal-group criterion for supersingularity, degree (p-1)/2 of the Hasse polynomial, and existence of supersingular Legendre curves. (5 declarations; Silverman 1986; Deuring 1941; Hartshorne 1977)

**Sources**: [Silverman 1986](https://doi.org/10.1007/978-1-4757-1920-8), *The Arithmetic of Elliptic Curves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Katz & Mazur 1985](https://doi.org/10.1515/9781400881710), *Arithmetic Moduli of Elliptic Curves*; [Deuring 1941](https://doi.org/10.1007/bf02940746), *Die Typen der Multiplikatorenringe elliptischer Funktionenkörper*


### Hirzebruch Surfaces `𝔽_d` Over Any Commutative Ring

`PaperLib.AlgebraicGeometry.SupersingularK3Unirationality.HirzebruchSurface` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SupersingularK3Unirationality/HirzebruchSurface.lean) · 45 public theorems · 21 definitions · 1,496 lines

This module constructs the Hirzebruch surface `𝔽_d` (`hirzebruchSurface k d`) for every `d : ℕ` over any commutative ring `k` as an instance of `AffineAtlas4 k` inside the two-variable Laurent polynomial ring `Laurent2 k := AddMonoidAlgebra k (ℤ × ℤ)`, characterizes the chart and overlap rings via integer support cones (`hirzebruchCone`, `hirzebruchOvCone`), and constructs a uniform closed immersion `hirzebruchEmbedding k d : 𝔽_d ↪ ℙ¹_k ×_k ℙ²_k` valid for all `d : ℕ` (including `d = 0`).

**Public declarations** (extracted from source; the module docstring lists none)

`Laurent2`, `laurent2Monom`, `hirzebruchEmb`, `hirzebruchExp`, `hirzebruchCone`, `hirzebruchOvCone`, `hirzebruchCone_def`, `hirzebruchOvCone_def`, `hirzebruchOvShift`, `mem_range_hirzebruchEmb_iff`, `hirzebruchAtlas`, `mem_range_hirzebruchEmbOv_iff`, `hirzebruchSurface`, `projHomOfCoords`, `projMorphOfCoords`, `projAwaySectionsIso`, `projBasicOpenSectionsIso`, `projRatioSection`, `hirzebruchP1Coords`, `hirzebruchP2Coords`, `hirzebruchToP1`, `hirzebruchToP2`, `hirzebruchEmbedding`, `exists_isAmple_hirzebruchSurface`

**Literature-linked results**

- *theorem, exact match* — Four-chart toric affine atlas defining the Hirzebruch surface F_d over an arbitrary commutative ring. (6 declarations; Cox, Little & Schenck 2011; Fulton 1993; Hartshorne 1977)
- *theorem, exact match* — Ruling projection F_d -> P^1, blowdown morphism to P^2, and existence of an ample line bundle on F_d. (5 declarations; Cox, Little & Schenck 2011; Hartshorne 1977)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*


### General Fermat Surfaces and Shioda's Hermitian Fermat Unirational Parametrization

`PaperLib.AlgebraicGeometry.SupersingularK3Unirationality.ShiodaFermat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SupersingularK3Unirationality/ShiodaFermat.lean) · 77 public theorems · 24 definitions · 1,115 lines

Jacobian smoothness, Fermat power covers, Shioda's Hermitian binary identity, and Shioda's rational parametrization and exact degree-`q` Frobenius sandwich for Fermat surfaces.

**Main declarations**

- `fermatSurfaceHomogPoly`, `fermatSurfaceChartPoly`, `fermatSurfaceChartScheme`, `fermatPowerCoverAlgHom`, `fermatPowerCoverHom`, `shiodaHermitianPoly`, `shiodaHermitianScheme`, `shiodaSubfield`, `bivarFrobeniusSubfield`, `shiodaFermatParam`, `shiodaFermatChartToRatFunc`.
- `smoothOfRelativeDimension_fermatSurfaceChartToSpec`, `smoothOfRelativeDimension_shiodaHermitianToSpec`, `shiodaPair_pow_add_eq`, `finrank_bivarFrobeniusSubfield`, `finrank_shiodaSubfield_top`, `finrank_bivarFrobeniusSubfield_shiodaSubfield`, `isPurelyInseparable_shiodaSubfield_top`, `trdeg_shiodaSubfield`, `irreducible_fermatSurfaceChartPoly`, `shiodaFermatFractionAlgEquiv`, `fermatQuarticFractionToRatFunc`.

**Literature-linked results**

- *theorem, exact match* — Fermat surfaces x_0^m + x_1^m + x_2^m + x_3^m = 0, power covers, and Shioda's Hermitian surface models. (8 declarations; Shioda 1974; Shioda & Katsura 1979; Katsura 1987)
- *theorem, exact match* — Smoothness of Fermat surfaces and Shioda's dominant rational map embedding the Fermat quartic function field into k(u, v) for p = 3 (mod 4). (6 declarations; Shioda 1974; Shioda & Katsura 1979)

**Sources**: [Huybrechts 2016](https://doi.org/10.1017/cbo9781316594193), *Lectures on K3 Surfaces*; [Kollár 1996](https://doi.org/10.1007/978-3-662-03276-3), *Rational Curves on Algebraic Varieties*; [Kollár, Smith & Corti 2004](https://doi.org/10.1017/cbo9780511734991), *Rational and Nearly Rational Varieties*; [Shioda 1974](https://doi.org/10.1007/bf01350715), *An example of unirational surfaces in characteristic p*; [Shioda & Katsura 1979](https://doi.org/10.2748/tmj/1178229881), *On Fermat varieties*; [Katsura 1987](https://doi.org/10.15083/00039486), *Generalized Kummer surfaces and their unirationality in characteristic p*


### Noncommutativity and Rank Four of Supersingular Endomorphism Algebras

`PaperLib.AlgebraicGeometry.SupersingularK3Unirationality.SupersingularEndomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/SupersingularK3Unirationality/SupersingularEndomorphism.lean) · 3 public theorems · 0 definitions · 1,013 lines

Over an algebraically closed field `k` of odd prime characteristic `p`, this module proves:

1. **Deuring's noncommutativity theorem**: via Vélu isogenies of large prime degree `ℓ`, the pigeonhole principle over the roots of `hassePoly p`, `natCard_autGroup_dvd_twenty_four`, and an elementary 2-dimensional kernel argument on `E[ℓ]`, the endomorphism ring `End_k(E)` of any supersingular elliptic curve `E` is noncommutative.
2. **Rank four**: orthogonalization for the positive definite degree quadratic form on any noncommutative endomorphism ring `Hom W W` produces a `ℚ`-basis `{1, i, j, ij}` of `ℚ ⊗[ℤ] Hom W W`, hence `Module.finrank ℚ (ℚ ⊗[ℤ] Hom W W) = 4`.

**Main results**

- `AlgebraicGeometry.SupersingularK3.exists_supersingular_legendre_finrank_end_eq_four`: over any algebraically closed field `k` of odd prime characteristic `p`, there exists a supersingular Legendre curve `E_λ = freyCurve 1 (-λ)` (`λ ≠ 0, 1`) with `Module.finrank ℚ (ℚ ⊗[ℤ] Hom E_λ E_λ) = 4`.

**Literature-linked results**

- *theorem, exact match* — Noncommutativity and Q-dimension 4 of End^0(E) for supersingular elliptic curves, realized by an explicit Legendre curve. (3 declarations; Deuring 1941; Silverman 1986)

**Sources**: [Silverman 1986](https://doi.org/10.1007/978-1-4757-1920-8), *The Arithmetic of Elliptic Curves*; [Katz & Mazur 1985](https://doi.org/10.1515/9781400881710), *Arithmetic Moduli of Elliptic Curves*; [Huybrechts 2016](https://doi.org/10.1017/cbo9781316594193), *Lectures on K3 Surfaces*; [Deuring 1941](https://doi.org/10.1007/bf02940746), *Die Typen der Multiplikatorenringe elliptischer Funktionenkörper*


