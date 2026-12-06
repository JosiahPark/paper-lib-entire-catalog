# Hyperbolic

Area `PaperLib.KnotTheory.Hyperbolic` of DeepMind's PaperLib: 5 modules, 151 public theorems, 40 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BlochWignerBounds` | 33 | Ideal Octahedra in `OnePoint ℂ` and Projective Octahedral Twist Volume Bounds |
| `BlochWignerCocycle` | 4 | Bloch–Wigner Five-Term Cocycle Identity and 2–3 Pachner Move Invariance |
| `HyperbolicLinkVolumes` | 41 | Lobachevsky Kubert Identities, $S_3$ Symmetries, Link Gluings, and Twist-Bound Sharpness |
| `IdealTetrahedronVolume` | 47 | Ideal Hyperbolic Tetrahedra, Shape Volume, Gluing Equations, and Twist Bounds |
| `Riley` | 26 | Riley Normal-Form $\mathrm{SL}_2$ Matrices, Centralizers, and Irreducibility |

### Ideal Octahedra in `OnePoint ℂ` and Projective Octahedral Twist Volume Bounds

`PaperLib.KnotTheory.Hyperbolic.BlochWignerBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Hyperbolic/BlochWignerBounds.lean) · 33 public theorems · 15 definitions · 653 lines

This module builds on `BlochWignerCocycle` and the canonical `HyperbolicSurface.idealTetraVolume` and `TauCeti.Polylog.blochWigner` carriers to define ideal hyperbolic octahedra in `OnePoint ℂ` via six ideal vertices, establish the sharp upper volume bound $v_8 = 4 G$ and equality characterization, construct a one-parameter vertical-axis family realizing both $v_8$ and an intermediate-value witness of exact volume $2 v_3$, and prove sharp projective octahedral twist volume bounds $\mathrm{Vol}(D) \le v_8 (t - 1) = 4 G (t - 1) < 4 v_3 (t - 1)$.

**Main definitions**

- `PaperLib.KnotTheory.Hyperbolic.IdealOctahedronPoints`, `PaperLib.KnotTheory.Hyperbolic.octahedralPointsVolume`: ideal octahedra in `OnePoint ℂ` defined via six ideal vertices and their hyperbolic volume.
- `PaperLib.KnotTheory.Hyperbolic.verticalAxisOctahedronPoints`, `PaperLib.KnotTheory.Hyperbolic.regularIdealOctahedronPoints`, `PaperLib.KnotTheory.Hyperbolic.figureEightVolumeOctahedronPoints`: one-parameter vertical-axis family realizing the regular ideal octahedron at $r = 1$ and an IVT-selected octahedron of exact volume $2 v_3$.
- `PaperLib.KnotTheory.Hyperbolic.OctahedralTwistDecomposition`, `PaperLib.KnotTheory.Hyperbolic.octahedralTwistVolume`, `PaperLib.KnotTheory.Hyperbolic.regularOctahedralTwistDecomposition`, `PaperLib.KnotTheory.Hyperbolic.submaximalOctahedralTwistDecomposition`: projective octahedral twist decompositions in `OnePoint ℂ`, their hyperbolic volume, regular sharpness families, and a submaximal $t = 2$ witness.

**Main results**

- `PaperLib.KnotTheory.Hyperbolic.octahedralPointsVolume_le_regular`, `PaperLib.KnotTheory.Hyperbolic.octahedralPointsVolume_eq_regular_iff`: sharp upper volume bound $v_8 = 4 G$ for ideal octahedra in `OnePoint ℂ` and its equality characterization.
- `PaperLib.KnotTheory.Hyperbolic.octahedralPointsVolume_regular`, `PaperLib.KnotTheory.Hyperbolic.octahedralPointsVolume_figureEight`: exact volumes $v_8$ and $2 v_3$ along the vertical-axis family.
- `PaperLib.KnotTheory.Hyperbolic.octahedralTwist_blochWigner_upperBound`, `PaperLib.KnotTheory.Hyperbolic.octahedralTwistVolume_regular`, `PaperLib.KnotTheory.Hyperbolic.octahedralTwistVolume_submaximal`: sharp projective octahedral twist upper volume bound $\mathrm{Vol}(D) \le v_8 (t - 1) = 4 G (t - 1) < 4 v_3 (t - 1)$, with sharpness for all $t \ge 2$ and a strict submaximal witness at $t = 2$.

**Sources**: [Lackenby 2004](https://doi.org/10.1112/s0024611503014291), *The volume of hyperbolic alternating link complements*; [Rivin 1994](https://doi.org/10.2307/2118572), *Euclidean Structures on Simplicial Surfaces and Hyperbolic Volume*; [Thurston 1979](https://openalex.org/W1533061882), *The geometry and topology of three-manifolds*; [Milnor 1982](https://doi.org/10.1090/s0273-0979-1982-14958-8), *Hyperbolic geometry: The first 150 years*


### Bloch–Wigner Five-Term Cocycle Identity and 2–3 Pachner Move Invariance

`PaperLib.KnotTheory.Hyperbolic.BlochWignerCocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Hyperbolic/BlochWignerCocycle.lean) · 4 public theorems · 1 definitions · 445 lines

This module proves Abel's five-term functional equation for the canonical Bloch–Wigner dilogarithm `TauCeti.Polylog.blochWigner`, lifts it to the unconditional five-point cocycle identity for the canonical projective ideal tetrahedron volume `HyperbolicSurface.idealTetraVolume` on `OnePoint ℂ`, deduces volume invariance under 2–3 Pachner moves, and bridges `ThurstonIdealGluing` volume to `HyperbolicSurface.idealTetraVolume`.

**Main results**

- `PaperLib.KnotTheory.Hyperbolic.gluingVolume_eq_sum_idealTetraVolume`: identifies the volume of a `ThurstonIdealGluing` with a sum of canonical `HyperbolicSurface.idealTetraVolume` values on `OnePoint ℂ`.
- `PaperLib.KnotTheory.Hyperbolic.blochWigner_fiveTerm`: Abel's five-term functional equation for `TauCeti.Polylog.blochWigner`.
- `PaperLib.KnotTheory.Hyperbolic.idealTetraVolume_fiveTerm`: unconditional five-point cocycle identity for `HyperbolicSurface.idealTetraVolume` on `OnePoint ℂ`.
- `PaperLib.KnotTheory.Hyperbolic.pachnerTwoThree_idealTetraVolume_eq`: 2–3 Pachner move volume invariance for `HyperbolicSurface.idealTetraVolume`.

**Sources**: [Zagier 2007](https://doi.org/10.1007/978-3-540-30308-4_1), *The Dilogarithm Function*; [Neumann & Zagier 1985](https://doi.org/10.1016/0040-9383(85)90004-7), *Volumes of hyperbolic three-manifolds*; [Neumann & Yang 1999](https://doi.org/10.1215/s0012-7094-99-09602-3), *Bloch invariants of hyperbolic 3-manifolds*


### Lobachevsky Kubert Identities, $S_3$ Symmetries, Link Gluings, and Twist-Bound Sharpness

`PaperLib.KnotTheory.Hyperbolic.HyperbolicLinkVolumes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Hyperbolic/HyperbolicLinkVolumes.lean) · 41 public theorems · 2 definitions · 654 lines

Flags: 3 formalization caveats

This module completes the hyperbolic ideal tetrahedron and octahedral twist-volume bound theory built on `BlochWignerBounds`, `BlochWignerCocycle`, and `IdealTetrahedronVolume`:

1. Complete analytic and integral identities for `lobachevskyMilnorVolume` (integral definition, continuity, $\pi$-periodicity, oddness, reflection, special values, Kubert duplication and quadruplication identities, and global upper bound $\Lambda(\theta) \le \Lambda(\pi/6)$).
2. Full $S_3$ permutation symmetry of `idealTetraAngleVolume` and the full six-element anharmonic group action on `TauCeti.Polylog.blochWigner`, together with the absolute-value maximality characterization $|D(z)| = v_3 \iff z = e^{\pm i\pi/3}$.
3. Explicit complete Thurston gluing realizations `whiteheadLinkGluing` and `borromeanRingsGluing` for the Whitehead link complement (4 regular right-angled ideal tetrahedra, volume $v_8 = 8\Lambda(\pi/4) = 4 G$) and the Borromean rings complement (8 regular right-angled ideal tetrahedra, volume $2 v_8 = 16\Lambda(\pi/4) = 8 G$), establishing the strict hyperbolic knot/link volume hierarchy and exact sharpness against the Agol–Lackenby combinatorial octahedral upper bound $v_8 (t - 1)$ at $t = 2$ and $t = 3$.
4. A concrete non-degenerate 5-point Pachner 2–3 volume identity witness in `OnePoint ℂ` with all five constituent ideal tetrahedra strictly positively oriented.

**Main definitions**

- `PaperLib.KnotTheory.Hyperbolic.whiteheadLinkGluing`, `PaperLib.KnotTheory.Hyperbolic.borromeanRingsGluing`: complete Thurston gluing realizations for the Whitehead link and Borromean rings complements built from regular right-angled ideal tetrahedra.

**Main results**

- `PaperLib.KnotTheory.Hyperbolic.lobachevskyMilnorVolume_kubert_duplication`, `PaperLib.KnotTheory.Hyperbolic.lobachevskyMilnorVolume_kubert_quadruplication`, `PaperLib.KnotTheory.Hyperbolic.lobachevskyMilnorVolume_le_pi_div_six`: complete Lobachevsky integral properties and higher Kubert identities.
- `PaperLib.KnotTheory.Hyperbolic.idealTetraAngleVolume_perm`, `PaperLib.KnotTheory.Hyperbolic.blochWigner_inv_one_sub`, `PaperLib.KnotTheory.Hyperbolic.blochWigner_one_sub_inv`, `PaperLib.KnotTheory.Hyperbolic.blochWigner_div_sub_one`, `PaperLib.KnotTheory.Hyperbolic.abs_blochWigner_eq_regularIdealTetrahedronVolume_iff`: full $S_3$ dihedral-angle and anharmonic symmetries, plus $|D(z)| = v_3$ characterization.
- `PaperLib.KnotTheory.Hyperbolic.gluingVolume_whiteheadLink`, `PaperLib.KnotTheory.Hyperbolic.gluingVolume_borromeanRings`, `PaperLib.KnotTheory.Hyperbolic.hyperbolicLinkVolume_hierarchy`, `PaperLib.KnotTheory.Hyperbolic.agolLackenby_sharpness_hierarchy`: exact volumes and strict sharpness hierarchy against the Agol–Lackenby upper volume bound.
- `PaperLib.KnotTheory.Hyperbolic.pachnerTwoThree_witness_eq`: concrete non-degenerate five-point Pachner 2–3 move witness in `OnePoint ℂ`.

**Sources**: [Milnor 1982](https://doi.org/10.1090/s0273-0979-1982-14958-8), *Hyperbolic geometry: The first 150 years*; [Zagier 2007](https://doi.org/10.1007/978-3-540-30308-4_1), *The Dilogarithm Function*; [Thurston 1979](https://openalex.org/W1533061882), *The geometry and topology of three-manifolds*; [Lackenby 2004](https://doi.org/10.1112/s0024611503014291), *The volume of hyperbolic alternating link complements*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*


### Ideal Hyperbolic Tetrahedra, Shape Volume, Gluing Equations, and Twist Bounds

`PaperLib.KnotTheory.Hyperbolic.IdealTetrahedronVolume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Hyperbolic/IdealTetrahedronVolume.lean) · 47 public theorems · 16 definitions · 1,105 lines

Flags: 1 formalization caveat

Volume theory for ideal hyperbolic tetrahedra and octahedra built directly on the canonical `HyperbolicSurface.lobachevsky` and `TauCeti.Polylog.blochWigner` carriers: global strict maximization of Milnor's Lobachevsky function at $\pi / 6 + k\pi$, Milnor's strict maximum for ideal tetrahedra (in both dihedral angles and complex shape parameters) and ideal octahedra ($v_8 = 8\Lambda(\pi/4) = 4 G$), Thurston's algebraic and angle-sum gluing equations for the figure-eight knot complement in Neumann–Zagier orthogonal coordinates, and the Agol–Lackenby combinatorial octahedral upper volume bound.

**Main definitions**

- `PaperLib.KnotTheory.Hyperbolic.lobachevskyMilnorVolume`: transparent alias for `HyperbolicSurface.lobachevsky`.
- `PaperLib.KnotTheory.Hyperbolic.regularIdealTetrahedronVolume`, `PaperLib.KnotTheory.Hyperbolic.idealTetraAngleVolume`: hyperbolic volume $v_3 = 3\Lambda(\pi/3)$ of the regular ideal tetrahedron and dihedral-angle volume of an ideal tetrahedron.
- `PaperLib.KnotTheory.Hyperbolic.regularIdealOctahedronVolume`, `PaperLib.KnotTheory.Hyperbolic.IdealOctahedronAngles`, `PaperLib.KnotTheory.Hyperbolic.octahedronVolume`: regular ideal octahedron volume $v_8$, dihedral angle decomposition into four ideal tetrahedra around a central axis, and total octahedral volume.
- `PaperLib.KnotTheory.Hyperbolic.ThurstonIdealGluing`, `PaperLib.KnotTheory.Hyperbolic.gluingVolume`, `PaperLib.KnotTheory.Hyperbolic.figureEightGluing`: positively oriented Thurston gluing equations, gluing volume, and the canonical 2-tetrahedron gluing of the figure-eight knot complement.
- `PaperLib.KnotTheory.Hyperbolic.TwistOctahedralDecomposition`, `PaperLib.KnotTheory.Hyperbolic.decompositionVolume`: combinatorial decomposition into at most $t(D) - 1$ ideal octahedra and its total hyperbolic volume.

**Main results**

- `PaperLib.KnotTheory.Hyperbolic.lobachevskyMilnorVolume_eq_pi_div_six_iff`, `PaperLib.KnotTheory.Hyperbolic.lobachevskyMilnorVolume_add_two_mul_half_sub`: strict global maximum characterization of `HyperbolicSurface.lobachevsky` at $\pi / 6 + k\pi$ and Kubert-derived half-angle identity.
- `PaperLib.KnotTheory.Hyperbolic.regularIdealTetrahedron_maxVolume`, `PaperLib.KnotTheory.Hyperbolic.blochWigner_eq_regularIdealTetrahedronVolume_iff`: strict maximization of ideal tetrahedron volume on dihedral angles and on `TauCeti.Polylog.blochWigner`.
- `PaperLib.KnotTheory.Hyperbolic.octahedronVolume_le_regular`, `PaperLib.KnotTheory.Hyperbolic.regularIdealOctahedronVolume_eq_four_catalan`: strict maximization of ideal octahedral volume at the regular ideal octahedron with volume $v_8 = 8\Lambda(\pi/4) = 4\,\mathrm{blochWigner}(i) = 4 G < 4 v_3$.
- `PaperLib.KnotTheory.Hyperbolic.figureEightGluing_completeness`, `PaperLib.KnotTheory.Hyperbolic.gluingVolume_figureEight`, `PaperLib.KnotTheory.Hyperbolic.figureEightGluing_unique`: Thurston gluing equations, completeness, existence, volume $2 v_3$, and uniqueness for the figure-eight knot complement.
- `PaperLib.KnotTheory.Hyperbolic.lacknerTwistNumber_upperVolumeBound`, `PaperLib.KnotTheory.Hyperbolic.lacknerTwistNumber_upperVolumeBound_eq_iff`, `PaperLib.KnotTheory.Hyperbolic.lacknerTwistNumber_upperVolumeBound_lt_tetrahedral`: Agol–Lackenby combinatorial octahedral upper volume bound $v_8 (t(D) - 1)$, with equality characterization, sharpness, and strict improvement over $4 v_3 (t(D) - 1)$.

**Sources**: [Milnor 1982](https://doi.org/10.1090/s0273-0979-1982-14958-8), *Hyperbolic geometry: The first 150 years*; [Haagerup & Munkholm 1981](https://doi.org/10.1007/bf02392865), *Simplices of maximal volume in hyperbolic n-space*; [Thurston 1979](https://openalex.org/W1533061882), *The geometry and topology of three-manifolds*; [Rivin 1994](https://doi.org/10.2307/2118572), *Euclidean Structures on Simplicial Surfaces and Hyperbolic Volume*; [Lackenby 2004](https://doi.org/10.1112/s0024611503014291), *The volume of hyperbolic alternating link complements*; [Purcell 2020](https://doi.org/10.1090/gsm/209), *Hyperbolic Knot Theory*


### Riley Normal-Form $\mathrm{SL}_2$ Matrices, Centralizers, and Irreducibility

`PaperLib.KnotTheory.Hyperbolic.Riley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Hyperbolic/Riley.lean) · 26 public theorems · 6 definitions · 429 lines

Riley normal-form matrices $G(m), H(m, u), A_{=}(m, t) \in \mathrm{SL}_2(F)$, commutator trace identity, trefoil braid locus, semisimple and parabolic centralizer classifications, invariant subspace characterization of reducibility, and four-way `List.TFAE` irreducibility criterion for two-bridge Riley pairs.

**Main definitions**

- `PaperLib.KnotTheory.Riley.rileyG`, `PaperLib.KnotTheory.Riley.rileyH`, `PaperLib.KnotTheory.Riley.rileyCentralizer`, `PaperLib.KnotTheory.Riley.IsReducibleSL2Family`, `PaperLib.KnotTheory.Riley.IsReducibleSL2Rep`.

**Main results**

- `PaperLib.KnotTheory.Riley.trace_commutator_rileyG_rileyH_sub_two`, `PaperLib.KnotTheory.Riley.riley_braid_iff`, `PaperLib.KnotTheory.Riley.commute_rileyG_iff_of_ne`, `PaperLib.KnotTheory.Riley.commute_rileyG_iff_of_eq`, `PaperLib.KnotTheory.Riley.isReducibleSL2Rep_iff_exists_invariant_submodule`, `PaperLib.KnotTheory.Riley.isReducibleSL2Rep_freeGroup_lift_iff`, `PaperLib.KnotTheory.Riley.isReducibleSL2Family_rileyPair_iff`, `PaperLib.KnotTheory.Riley.commutator_trace_rileyG_rileyH_eq_two_iff`, `PaperLib.KnotTheory.Riley.riley_reducible_tfae`, `PaperLib.KnotTheory.Riley.isReducibleSL2Rep_rileyPair_iff_trace_eq_two`, `PaperLib.KnotTheory.Riley.isReducibleSL2Family_rileyPair_one_zero`, `PaperLib.KnotTheory.Riley.not_isReducibleSL2Family_rileyPair_one_one`.

**Literature-linked results**

- *theorem, exact match* — Commutator trace identity tr[G(m), H(m, u)] - 2 = u((m - m⁻¹)^2 + u), trefoil braid locus, and irreducibility criterion tr[G, H] != 2 for two-bridge Riley pairs. (4 declarations; Riley 1984)
- *theorem, close match* — Parabolic and semisimple SL_2(F) centralizer classifications for Riley meridian matrices. (2 declarations; Riley 1972)

**Sources**: [Riley 1984](https://doi.org/10.1093/qmath/35.2.191), *Nonabelian representations of 2-bridge knot groups*; [Riley 1972](https://doi.org/10.1112/plms/s3-24.2.217), *Parabolic Representations of Knot Groups, I*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*


