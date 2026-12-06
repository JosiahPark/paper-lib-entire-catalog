# Banach Property T

Area `PaperLib.RepresentationTheory.BanachPropertyT` of DeepMind's PaperLib: 12 modules, 267 public theorems, 86 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Defs` | 67 | Banach Property (T) and Relative Banach Property (T) |
| `FixedPoint` | 57 | Banach Fixed-Point Property `(F_E)`, Lattice Induction, and Quasi-Cocycles `(FF_E)` |
| `Lattice` | 18 | Bounded Generation and Lattice Permanence for Banach Property `(T)` |
| `RealHoweMoore` | 4 | Metric Mautner and Reflexive Howe--Moore Properties for `SL(n, ℝ)` (`2 ≤ n`) |
| `SLRealIntegrable` | 7 | 2-Integrability of `SL(n, ℤ)` in `SL(n, ℝ)` (`3 ≤ n`) and Failure for `SL(2, ℤ)` |
| `SLRealRigidity` | 11 | Rigidity of `SL(n, ℝ)`: Borel--Harish-Chandra, Cartan SVD, `SL_2(ℝ)` Mautner, and Generation |
| `SLWordLength` | 4 | Poly-Logarithmic Word-Length Bounds in `SL(n, ℤ)` (`3 ≤ n`) |
| `ShiftFF` | 38 | The de Laat–Mimura–de la Salle Shift Theorem from `(T)` to `(FF)` |
| `SiegelLogMoments` | 2 | Log-Moment Integrability on Siegel Sets in `SL(n, ℝ)` |
| `SuperExpander` | 32 | Super-Expanders, Lafforgue's Quotient Cayley Graph Criterion, and Warped Cones |
| `WarpedConeExpander` | 3 | Warped Cone Super-Expanders: Sawicki's Theorem and Refutation Counterexamples |
| `WarpedConeNet` | 24 | Ahlfors Regularity, Length-Chain Spaces, and Warped Cone Graph Discretizations |

### Banach Property (T) and Relative Banach Property (T)

`PaperLib.RepresentationTheory.BanachPropertyT.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BanachPropertyT/Defs.lean) · 67 public theorems · 18 definitions · 1,420 lines

This module establishes the foundational definitions and core structural theorems for Banach property `(T)` (Bader--Furman--Gelander--Monod) and relative Banach property `(T)` / `(T^proj)` (Oppenheim / de Laat--de la Salle) for strongly continuous linear isometric group representations `π : G →* (E ≃ₗᵢ[ℝ] E)` on real normed and Banach spaces.

**Main declarations**

- **Strongly continuous representations & almost invariant vectors**: `BanachPropertyT.IsStronglyContinuous`, `BanachPropertyT.subrepresentation`, `BanachPropertyT.quotientRep`, `BanachPropertyT.complementRep`, `BanachPropertyT.HasAlmostInvariantVectors`, `BanachPropertyT.HasAlmostInvariantVectors.of_continuousLinearEquiv`.
- **Banach property `(T_E)`**: `BanachPropertyT.HasBanachPropertyT`, `BanachPropertyT.complementQuotientEquiv`, `BanachPropertyT.hasBanachPropertyT_iff_complement`, `BanachPropertyT.hasBanachPropertyT_forall_uniformConvex_iff_no_invariants`, `BanachPropertyT.hasBanachPropertyT_of_forall_uniformConvex_of_isSuperReflexive`, `BanachPropertyT.hasBanachPropertyT_forall_superReflexive_iff_uniformConvex`, `BanachPropertyT.HasBanachPropertyT.of_surjective_continuousHom`, `BanachPropertyT.hasBanachPropertyT_of_finite`, `BanachPropertyT.hasBanachPropertyT_of_quotient_finite_normal`, `BanachPropertyT.hasBanachPropertyT_forall_uniformConvex_of_quotient_finite_normal`.
- **Relative Banach property `(T_E)` and `(T^proj)`**: `BanachPropertyT.HasRelBanachPropertyT`, `BanachPropertyT.HasRelBanachPropertyT.of_isSuperReflexive`, `BanachPropertyT.hasRelBanachPropertyT_forall_superReflexive_iff_uniformConvex`, `BanachPropertyT.HasBanachPropertyT.hasRelBanachPropertyT`, `BanachPropertyT.hasRelBanachPropertyT_top_iff_hasBanachPropertyT`, `BanachPropertyT.finsuppOp`, `BanachPropertyT.finsuppConv`, `BanachPropertyT.IsProbFinsupp`, `BanachPropertyT.HasRelBanachPropertyTProjDiscrete`, `BanachPropertyT.HasRelBanachPropertyTProjDiscrete.map_monoidHom`, `BanachPropertyT.hasRelBanachPropertyT_of_hasRelBanachPropertyTProjDiscrete`.
- **Non-degenerate `[Nontrivial]` witnesses**: `BanachPropertyT.hasBanachPropertyT_units_int_real`, `BanachPropertyT.hasRelBanachPropertyTProjDiscrete_of_finite`, `BanachPropertyT.intShiftRep`, `BanachPropertyT.not_hasBanachPropertyT_int_lp_two`.

**Literature-linked results**

- *theorem, exact match* — Equivalence of Banach property (T_E) with absence of almost invariant vectors in E / E^G, equivalence across super-reflexive and uniformly convex classes, quotient permanence, and failure for ℤ on ℓ². (5 declarations; Bader, Furman, Gelander & Monod 2007)

**Sources**: [Bader, Furman, Gelander & Monod 2007](https://doi.org/10.1007/s11511-007-0013-0), *Property (T) and rigidity for actions on Banach spaces*; [Oppenheim 2016](https://doi.org/10.1007/s00208-016-1413-2), *Averaged projections, angles between groups and strengthening of Banach property (T)*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*


### Banach Fixed-Point Property `(F_E)`, Lattice Induction, and Quasi-Cocycles `(FF_E)`

`PaperLib.RepresentationTheory.BanachPropertyT.FixedPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BanachPropertyT/FixedPoint.lean) · 57 public theorems · 12 definitions · 1,479 lines

This module develops Banach fixed-point property `(F_E)` (Bader--Furman--Gelander--Monod), Banach property `(FF_E)` via quasi-$1$-cocycles (Mimura / de Laat--Mimura--de la Salle), reflexive Howe--Moore and metric Mautner inheritance principles, and $L^2$-induction for lattices in locally compact groups.

**Main declarations**

- **Property `(F_E)`**: `IsStronglyContinuousAffine`, `HasBanachPropertyF`, `hasBanachPropertyF_iff_bounded_cocycle`, `hasBanachPropertyF_of_forall_uniformConvex_of_isSuperReflexive`, `hasBanachPropertyF_forall_superReflexive_iff_uniformConvex`, `HasBanachPropertyF.of_surjective_continuousHom`, `hasBanachPropertyF_forall_uniformConvex_of_quotient_finite_normal`, `cocycle_mem_complementSubmodule_of_commutator_eq_top`, `hasBanachPropertyF_of_commutator_eq_top_of_complement`, `hasBanachPropertyF_of_commutator_eq_top_of_no_invariants`, `hasBanachPropertyF_forall_uniformConvex_iff_no_invariants_of_commutator_eq_top`.
- **Commuting subgroups**: `exists_fixedPoint_right_of_commute_of_not_hasAlmostInvariantVectors`.
- **Lattice inheritance**: `hasBanachPropertyF_of_lattice`, `fundDomainProj`, `fundDomainCocycle`, `IsTwoIntegrableLattice`, `hasBanachPropertyF_lattice_of_isTwoIntegrable`, `hasBanachPropertyF_lattice_forall_uniformConvex_of_isTwoIntegrable`.
- **Reflexive Howe--Moore & metric Mautner**: `HasReflexiveHoweMooreProperty`, `HasReflexiveHoweMooreProperty.invariantSubmodule_eq_of_not_isCompact_closure`, `HasReflexiveHoweMooreProperty.complementSubmodule_eq_of_not_isCompact_closure`, `HasReflexiveHoweMooreProperty.hasBanachPropertyT_of_subgroup`, `HasMetricMautnerProperty`, `HasMetricMautnerProperty.exists_fixedPoint_affine_of_subgroup_fixedPoint`.
- **Quasi-$1$-cocycles & `(FF_E)`**: `IsQuasiCocycle`, `HasBanachPropertyFF`, `HasBanachPropertyFF.hasBanachPropertyF`, `hasBanachPropertyFF_forall_superReflexive_iff_uniformConvex`.
- **Witnesses**: `hasBanachPropertyF_of_finite`, `hasBanachPropertyFF_of_finite`, `hasBanachPropertyF_and_FF_units_int_real`, `not_hasBanachPropertyF_int_real`, `not_hasBanachPropertyFF_int_real`, `hasReflexiveHoweMooreProperty_of_compactSpace`, `hasMetricMautnerProperty_of_compactSpace`.

**Literature-linked results**

- *theorem, exact match* — Bounded-cocycle characterization of (F_E), derivation of (F_E) from (T_E) for groups with dense commutator, L²-induction between a group and a 2-integrable lattice, and Mautner fixed-point propagation. (5 declarations; Bader, Furman, Gelander & Monod 2007)

**Sources**: [Bader, Furman, Gelander & Monod 2007](https://doi.org/10.1007/s11511-007-0013-0), *Property (T) and rigidity for actions on Banach spaces*; [Mimura 2011](https://doi.org/10.1515/crelle.2011.021), *Fixed point properties and second bounded cohomology of universal lattices on Banach spaces*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*


### Bounded Generation and Lattice Permanence for Banach Property `(T)`

`PaperLib.RepresentationTheory.BanachPropertyT.Lattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BanachPropertyT/Lattice.lean) · 18 public theorems · 4 definitions · 1,453 lines

This module establishes two core permanence principles for Banach property `(T_E)` on real normed and Banach spaces:

1. **Bounded generation (Section 1)**: If a topological group `G` is boundedly generated by a family of subgroups `H : ι → Subgroup G` and each pair `(G, H i)` has relative Banach property `(T_E)` on a reflexive real normed space `E`, then any strongly continuous linear isometric representation exhibits uniform orbit control (`exists_uniform_orbit_bound_of_hasRelBanachPropertyT`), almost invariant vectors produce nonzero fixed vectors, and `G` has Banach property `(T_E)`.
2. **Lattice permanence (Sections 2–3)**: For a lattice `Γ` in a second-countable locally compact Hausdorff Borel topological group `(G, μ)` with left Haar measure `μ`, Banach property `(T_E)` ascends from `Γ` to `G` for any single reflexive space `E` via Bochner averaging over a Borel fundamental domain, and descends from `G` on `L²(F, μ; E)` to `Γ` on `E` via the strongly continuous induced linear isometric representation `inducedRep`. Consequently, Banach property `(T)` for all complete super-reflexive spaces is invariant under passage to a lattice.

**Main declarations**

- **Bounded generation**: `BanachPropertyT.IsBoundedlyGeneratedBy`, `BanachPropertyT.isBoundedlyGeneratedBy_def`, `BanachPropertyT.isBoundedlyGeneratedBy_iff`, `BanachPropertyT.IsBoundedlyGeneratedBy.of_le`, `BanachPropertyT.IsBoundedlyGeneratedBy.top`, `BanachPropertyT.norm_map_prod_sub_le`, `BanachPropertyT.exists_uniform_orbit_bound_of_hasRelBanachPropertyT`, `BanachPropertyT.exists_nonzero_invariant_of_hasAlmostInvariantVectors_of_isBoundedlyGeneratedBy`, `BanachPropertyT.hasBanachPropertyT_of_isBoundedlyGeneratedBy_of_hasRelBanachPropertyT`, `BanachPropertyT.hasBanachPropertyT_forall_uniformConvex_of_isBoundedlyGeneratedBy`.
- **Lattice ascent**: `BanachPropertyT.hasBanachPropertyT_of_lattice`, `BanachPropertyT.hasBanachPropertyT_of_lattice_forall_uniformConvex`.
- **Induced representation & lattice descent**: `BanachPropertyT.inducedRep`, `BanachPropertyT.inducedRep_ae_eq`, `BanachPropertyT.isStronglyContinuous_inducedRep`, `BanachPropertyT.hasBanachPropertyT_lattice_of_Lp`, `BanachPropertyT.hasBanachPropertyT_lattice_forall_superReflexive`, `BanachPropertyT.hasBanachPropertyT_forall_superReflexive_iff_lattice`.
- **Non-degenerate `[Nontrivial]` witnesses**: `BanachPropertyT.isBoundedlyGeneratedBy_prod_int`, `BanachPropertyT.not_isBoundedlyGeneratedBy_bot_int`.

**Literature-linked results**

- *theorem, exact match* — Bounded-generation synthesis of Banach property (T_E) from relative property (T_E) and invariance of super-reflexive Banach property (T) under passage between a locally compact group and a lattice. (4 declarations; Bader, Furman, Gelander & Monod 2007)

**Sources**: [Bader, Furman, Gelander & Monod 2007](https://doi.org/10.1007/s11511-007-0013-0), *Property (T) and rigidity for actions on Banach spaces*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*


### Metric Mautner and Reflexive Howe--Moore Properties for `SL(n, ℝ)` (`2 ≤ n`)

`PaperLib.RepresentationTheory.BanachPropertyT.RealHoweMoore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BanachPropertyT/RealHoweMoore.lean) · 4 public theorems · 1 definitions · 704 lines

This module proves unconditional metric Mautner and reflexive Howe--Moore rigidity for real special linear groups `Matrix.SpecialLinearGroup (Fin n) ℝ` (`2 ≤ n`) under standard Lean axioms, using Cartan / SVD decomposition, `SL_2(ℝ)` metric Mautner, root propagation, and Haar-averaged `SO(n)` smoothing.

**Main declarations**

- `BanachPropertyT.hasMetricMautnerProperty_slReal`
- `BanachPropertyT.hasReflexiveHoweMooreProperty_slReal`
- `BanachPropertyT.hasMetricMautner_and_reflexiveHoweMoore_sl2Real`
- `BanachPropertyT.not_hasMetricMautnerProperty_int_prod`

**Literature-linked results**

- *theorem, exact match* — Metric Mautner and reflexive Howe–Moore vanishing-of-matrix-coefficients rigidity for isometric representations of SL(n, ℝ) (n ≥ 2) on reflexive Banach spaces. (3 declarations; Bader, Furman, Gelander & Monod 2007)
- *theorem, close match* — Classical Howe–Moore asymptotic vanishing phenomenon for noncompact simple Lie groups vs. failure on direct products. (1 declaration; Howe & Moore 1979)

**Sources**: [Bader, Furman, Gelander & Monod 2007](https://doi.org/10.1007/s11511-007-0013-0), *Property (T) and rigidity for actions on Banach spaces*; [Howe & Moore 1979](https://doi.org/10.1016/0022-1236(79)90078-8), *Asymptotic properties of unitary representations*; [Zimmer 1984](https://doi.org/10.1007/978-1-4684-9488-4), *Ergodic Theory and Semisimple Groups*


### 2-Integrability of `SL(n, ℤ)` in `SL(n, ℝ)` (`3 ≤ n`) and Failure for `SL(2, ℤ)`

`PaperLib.RepresentationTheory.BanachPropertyT.SLRealIntegrable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BanachPropertyT/SLRealIntegrable.lean) · 7 public theorems · 10 definitions · 1,489 lines

This module establishes unconditional 2-integrability of the arithmetic lattice `Dynamics.specialLinearIntSubgroup n ≤ Matrix.SpecialLinearGroup (Fin n) ℝ` for all `n ≥ 3`, together with the sharp `n = 2` counterexample on `EuclideanSpace ℝ (Fin 3)`:

1. **Siegel Borel fundamental domain**: every `SL(n, ℝ)` (`n ≥ 1`) admits a measurable strict `Dynamics.specialLinearIntSubgroup n`-fundamental domain `Ω ⊆ Dynamics.siegelLeftSet n`.
2. **All log-moments on Siegel sets**: iterated Fubini / Gram--Schmidt box estimates show that `(1 + Real.log (2 + ∑ i j, |g i j|)) ^ p` is integrable over `Dynamics.siegelLeftSet n` for every `p : ℕ` and every left Haar measure on `SL(n, ℝ)`.
3. **Unconditional 2-integrability & `(F_E)` descent (`3 ≤ n`)**: combining log-moment integrability with `BanachPropertyT.norm_cocycle_slInt_le` yields `IsTwoIntegrableLattice.{u, 0}` for `Dynamics.specialLinearIntSubgroup n` (and the range of `Int.castRingHom ℝ`) with respect to any left Haar measure and any Siegel-contained Borel fundamental domain `Ω`, hence descent of Banach property `(F)` from `SL(n, ℝ)` to `SL(n, ℤ)`.
4. **Sharp `n = 2` witness**: via the free-product ping-pong `PSL(2, ℤ) ≅ ℤ/2ℤ * ℤ/3ℤ`, `SL(2, ℤ)` admits an unbounded affine isometric action on `EuclideanSpace ℝ (Fin 3)`, violating `HasBanachPropertyF (Matrix.SpecialLinearGroup (Fin 2) ℤ) (EuclideanSpace ℝ (Fin 3))`.

**Main declarations**

- `BanachPropertyT.exists_borel_fundamentalDomain_subset_siegelLeftSet`
- `BanachPropertyT.isTwoIntegrableLattice_specialLinearIntSubgroup`
- `BanachPropertyT.exists_isTwoIntegrableLattice_specialLinearIntSubgroup`
- `BanachPropertyT.exists_isTwoIntegrableLattice_range_intCast`
- `BanachPropertyT.hasBanachPropertyF_slInt_of_slReal`
- `BanachPropertyT.exists_isTwoIntegrableLattice_sl3Int`
- `BanachPropertyT.not_hasBanachPropertyF_sl2Int_euclidean3`

**Literature-linked results**

- *theorem, exact match* — Square-integrability of the higher-rank arithmetic lattice SL(n, ℤ) inside SL(n, ℝ) for n ≥ 3 via Siegel sets, descent of Banach property (F_E), and sharp failure for SL(2, ℤ). (4 declarations; Shalom 2000)

**Sources**: [Shalom 2000](https://doi.org/10.1007/s002220000064), *Rigidity of commensurators and irreducible lattices*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*


### Rigidity of `SL(n, ℝ)`: Borel--Harish-Chandra, Cartan SVD, `SL_2(ℝ)` Mautner, and Generation

`PaperLib.RepresentationTheory.BanachPropertyT.SLRealRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BanachPropertyT/SLRealRigidity.lean) · 11 public theorems · 1 definitions · 1,140 lines

This module provides (under standard Lean axioms) Lie-theoretic and metric rigidity infrastructure for real special linear groups `Matrix.SpecialLinearGroup (Fin n) ℝ` and their arithmetic lattices:

1. **Borel--Harish-Chandra lattice bridge**: `isLattice_of_isMeasureLattice`, `exists_isLattice_specialLinearIntSubgroup`, and `range_map_intCast_eq_specialLinearIntSubgroup`.
2. **Cartan / SVD decomposition**: `isCompact_specialOrthogonal_slReal` and `exists_cartan_svd_slReal` factoring every `g : SL (Fin n) ℝ` as `k * a * l` with `k, l` special orthogonal and `a` positive antitone diagonal of determinant `1`.
3. **Bader--Gelander `SL_2(ℝ)` Metric Mautner, bounded elementary generation, and root propagation**: `sl2_mautner_conjugation_eq`, `sl2_metricMautner_of_transvection_fixed`, `isBoundedlyGeneratedBy_elementarySubgroupSLReal`, and `slReal_fix_of_transvection_fixed`.

**Main declarations**

- `BanachPropertyT.isLattice_of_isMeasureLattice`
- `BanachPropertyT.exists_isLattice_specialLinearIntSubgroup`
- `BanachPropertyT.range_map_intCast_eq_specialLinearIntSubgroup`
- `BanachPropertyT.isCompact_specialOrthogonal_slReal`
- `BanachPropertyT.exists_cartan_svd_slReal`
- `BanachPropertyT.elementarySubgroupSLReal`
- `BanachPropertyT.elementarySubgroupSLReal_def`
- `BanachPropertyT.mem_elementarySubgroupSLReal_iff`
- `BanachPropertyT.isBoundedlyGeneratedBy_elementarySubgroupSLReal`
- `BanachPropertyT.sl2_mautner_conjugation_eq`
- `BanachPropertyT.sl2_metricMautner_of_transvection_fixed`
- `BanachPropertyT.slReal_fix_of_transvection_fixed`

**Literature-linked results**

- *theorem, exact match* — Borel–Harish-Chandra theorem specialized to SL(n, ℤ) as a finite-covolume lattice in SL(n, ℝ). (1 declaration; Borel & Harish-Chandra 1962)
- *theorem, exact match* — Cartan KAK decomposition, Bader–Gelander metric Mautner lemma for SL(2, ℝ) isometric actions, bounded elementary generation of SL(n, ℝ), and root propagation of fixed vectors. (5 declarations; Bader & Gelander 2017)
- *theorem, close match* — Foundational horocycle/transvection conjugation principle underlying the Mautner lemma on SL(2, ℝ). (1 declaration; Mautner 1957)

**Sources**: [Bader & Gelander 2017](https://doi.org/10.4171/ggd/420), *Equicontinuous actions of semisimple groups*; [Borel & Harish-Chandra 1962](https://doi.org/10.2307/1970210), *Arithmetic Subgroups of Algebraic Groups*; [Mautner 1957](https://doi.org/10.2307/1970054), *Geodesic Flows on Symmetric Riemann Spaces*; [Zimmer 1984](https://doi.org/10.1007/978-1-4684-9488-4), *Ergodic Theory and Semisimple Groups*


### Poly-Logarithmic Word-Length Bounds in `SL(n, ℤ)` (`3 ≤ n`)

`PaperLib.RepresentationTheory.BanachPropertyT.SLWordLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BanachPropertyT/SLWordLength.lean) · 4 public theorems · 7 definitions · 1,482 lines

This module proves under standard Lean axioms, without appealing to Carter--Keller bounded generation or Linnik's theorem, that for every `n ≥ 3`, every matrix `γ ∈ SL(n, ℤ)` factors as a product of at most `C * (Nat.log 2 (‖γ‖₁ + 2) + 1) ^ 5` unit elementary transvections `e_{ij}(±1)` (`i ≠ j`). Consequently, every affine isometric cocycle of `Dynamics.specialLinearIntSubgroup n` grows at most poly-logarithmically in the matrix `L¹`-norm.

**Main declarations**

- `BanachPropertyT.exists_polylog_unitTransvection_list_slInt`
- `BanachPropertyT.norm_cocycle_slInt_le`
- `BanachPropertyT.exists_polylog_unitTransvection_list_sl3Int`
- `BanachPropertyT.unbounded_unitTransvection_length_slInt`

**Literature-linked results**

- *theorem, close match* — Logarithmic/poly-logarithmic word-length bounds in SL(n, ℤ) (n ≥ 3) with respect to elementary transvections and resulting poly-logarithmic cocycle growth in the matrix norm. (4 declarations; Lubotzky, Mozes & Raghunathan 2000)

**Sources**: [Lubotzky, Mozes & Raghunathan 2000](https://doi.org/10.1007/bf02698740), *The word and Riemannian metrics on lattices of semisimple groups*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*


### The de Laat–Mimura–de la Salle Shift Theorem from `(T)` to `(FF)`

`PaperLib.RepresentationTheory.BanachPropertyT.ShiftFF` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BanachPropertyT/ShiftFF.lean) · 38 public theorems · 6 definitions · 1,457 lines

This module formalizes de Laat–Mimura–de la Salle's shift principle: for `n ≥ 3` and a topological commutative ring `R`, if `SL(n, R)` has Banach property `(T_E)` with respect to a real normed space `E`, then every continuous quasi-1-cocycle on `SL(n + 2, R)` into a strongly continuous linear isometric representation on `E` is uniformly bounded on every elementary transvection subgroup `e_{i, j}(R)`. Whenever `SL(n + 2, R)` is boundedly generated by elementary transvection subgroups, it follows that `SL(n + 2, R)` has Banach property `(FF_E)`.

**Main declarations**

- `BanachPropertyT.exists_compact_bound_of_hasBanachPropertyT`, `BanachPropertyT.isBounded_range_of_isBoundedlyGeneratedBy_of_uniform_bound`, `BanachPropertyT.isBoundedlyGeneratedBy_of_bounded_word_length`: quantitative `(T_E)` gap bound and bounded-generation cocycle control.
- `BanachPropertyT.elementarySubgroupRing`, `BanachPropertyT.slSkipEmbed`, `BanachPropertyT.slDoubleSkipEmbed`: elementary subgroups and skip-coordinate embeddings.
- `BanachPropertyT.exists_uniform_bound_transvection_of_hasBanachPropertyT`, `BanachPropertyT.hasBanachPropertyFF_sln_add_two_of_isBoundedlyGeneratedBy`: commutator-centralizer bound and general `(T_E) → (FF_E)` shift theorem.
- `BanachPropertyT.isBoundedlyGeneratedBy_elementarySubgroupRing_of_field` and `BanachPropertyT.hasBanachPropertyFF_sln_add_two_real_of_*`: bounded elementary generation over fields and `(T_E) → (FF_E)` shift over `ℝ`.
- `BanachPropertyT.isBoundedlyGeneratedBy_elementarySubgroup_three`, `BanachPropertyT.isBoundedlyGeneratedBy_elementarySubgroup_int`, `BanachPropertyT.isBoundedlyGeneratedBy_elementarySubgroup_int_of_three`, and `BanachPropertyT.hasBanachPropertyFF_sln_add_two_int_of_*`: unconditional Carter–Keller bounded elementary generation of `SL(m, ℤ)` (`m ≥ 3`) and the `(T_E) → (FF_E)` shift theorem over `ℤ`.
- Non-degenerate `[Nontrivial]` positive, sharpness, and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — The de Laat–Mimura–de la Salle shift theorem: Banach property (T_E) for SL(n, R) (n ≥ 3) implies uniform quasi-cocycle bounds on elementary subgroups of SL(n + 2, R), hence property (FF_E) under bounded elementary generation. (4 declarations; de Laat, Mimura & de la Salle 2016)
- *theorem, close match* — Bounded elementary generation of SL(m, ℤ) (m ≥ 3) reduced via row/column stability to SL(3, ℤ). (2 declarations; Carter & Keller 1983)

**Sources**: [de Laat, Mimura & de la Salle 2016](https://doi.org/10.5802/aif.3051), *On strong property (T) and fixed point properties for Lie groups*; [Carter & Keller 1983](https://doi.org/10.2307/2374319), *Bounded Elementary Generation of SL n (O)*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*


### Log-Moment Integrability on Siegel Sets in `SL(n, ℝ)`

`PaperLib.RepresentationTheory.BanachPropertyT.SiegelLogMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BanachPropertyT/SiegelLogMoments.lean) · 2 public theorems · 5 definitions · 1,458 lines

This module establishes that all polynomial moments of `1 + Real.log (2 + ∑ i j, |g i j|)` are integrable over `Dynamics.siegelLeftSet n` with respect to any left Haar measure on `Matrix.SpecialLinearGroup (Fin n) ℝ` (`1 ≤ n`).

**Main declarations**

- `BanachPropertyT.lintegral_log_norm_pow_siegelLeftSet_lt_top`
- `BanachPropertyT.lintegral_log_norm_pow_siegelLeftSet_sl2_lt_top`

**Literature-linked results**

- *theorem, close match* — Integrability of all polynomial powers of log(2 + ‖g‖) over Siegel sets in SL(n, ℝ) with respect to Haar measure. (2 declarations; Lubotzky, Mozes & Raghunathan 2000)

**Sources**: [Lubotzky, Mozes & Raghunathan 2000](https://doi.org/10.1007/bf02698740), *The word and Riemannian metrics on lattices of semisimple groups*; [Zimmer 1984](https://doi.org/10.1007/978-1-4684-9488-4), *Ergodic Theory and Semisimple Groups*


### Super-Expanders, Lafforgue's Quotient Cayley Graph Criterion, and Warped Cones

`PaperLib.RepresentationTheory.BanachPropertyT.SuperExpander` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BanachPropertyT/SuperExpander.lean) · 32 public theorems · 12 definitions · 1,210 lines

Flags: 1 formalization caveat

This module develops the Mendel--Naor Poincaré inequality and super-expander families on finite graphs, Lafforgue's criterion deducing Poincaré inequalities and super-expansion for families of finite quotient Cayley graphs from Banach property `(T)` on `ℓ²`-direct sums, the warped cone pseudometric `(M, d_Γ^t)` with its universal maximality property and bi-Lipschitz independence of finite symmetric generating sets, uniform quasi-isometry to super-expanders, and nontrivial complete/edgeless graph witnesses.

**Main declarations**

- **Mendel--Naor Poincaré inequality & super-expanders**: `BanachPropertyT.HasPoincareInequality`, `BanachPropertyT.hasPoincareInequality_def`, `BanachPropertyT.hasPoincareInequality_iff`, `BanachPropertyT.HasPoincareInequality.of_continuousLinearEquiv`, `BanachPropertyT.IsSuperExpanderFamily`, `BanachPropertyT.isSuperExpanderFamily_def`, `BanachPropertyT.isSuperExpanderFamily_iff`, `BanachPropertyT.isSuperExpanderFamily_iff_uniformConvex`.
- **Finite quotient Cayley graphs & Lafforgue's criterion**: `BanachPropertyT.quotientCayleyGraph`, `BanachPropertyT.quotientCayleyGraph_def`, `BanachPropertyT.quotientCayleyGraph_adj`, `BanachPropertyT.degree_quotientCayleyGraph_le`, `BanachPropertyT.degree_quotientCayleyGraph_le_of_symm`, `BanachPropertyT.hasPoincareInequality_quotientCayleyGraph_of_hasBanachPropertyT`, `BanachPropertyT.hasPoincareInequality_quotientCayleyGraph_of_uniformConvex`, `BanachPropertyT.isSuperExpanderFamily_quotientCayleyGraph_of_hasBanachPropertyT`.
- **Warped cone pseudometric & bi-Lipschitz equivalence**: `BanachPropertyT.warpedConeStepCost`, `BanachPropertyT.warpedConeDist`, `BanachPropertyT.warpedConeDist_nonneg`, `BanachPropertyT.warpedConeDist_self`, `BanachPropertyT.warpedConeDist_symm`, `BanachPropertyT.warpedConeDist_triangle`, `BanachPropertyT.warpedConeDist_le_mul_dist`, `BanachPropertyT.warpedConeDist_smul_le_one`, `BanachPropertyT.le_warpedConeDist_of_pseudoMetric`, `BanachPropertyT.warpedConeDist_bilipschitz_of_generating_sets`, `BanachPropertyT.WarpedConeSpace`, `BanachPropertyT.toWarpedConeSpace`, `BanachPropertyT.ofWarpedConeSpace`, `BanachPropertyT.pseudoMetricSpaceWarpedCone`, `BanachPropertyT.IsQuasiIsometricToSuperExpander`.
- **Non-degenerate `[Nontrivial]` witnesses**: `BanachPropertyT.hasPoincareInequality_completeGraph`, `BanachPropertyT.not_hasPoincareInequality_edgelessGraph_real`.

**Literature-linked results**

- *theorem, exact match* — Lafforgue's criterion: Banach property (T) on ℓ²-direct sums implies uniform nonlinear Poincaré inequalities and super-expansion for finite quotient Cayley graphs. (2 declarations; Lafforgue 2008)
- *theorem, exact match* — Universal maximal pseudometric property and bi-Lipschitz invariance under change of finite symmetric generating set for warped cones. (3 declarations; Roe 2005)

**Sources**: [Mendel & Naor 2014](https://doi.org/10.1007/s10240-013-0053-2), *Nonlinear spectral calculus and super-expanders*; [Roe 2005](https://doi.org/10.2140/gt.2005.9.163), *Warped cones and property A*; [Lafforgue 2008](https://doi.org/10.1215/00127094-2008-029), *Un renforcement de la propriété (T)*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*


### Warped Cone Super-Expanders: Sawicki's Theorem and Refutation Counterexamples

`PaperLib.RepresentationTheory.BanachPropertyT.WarpedConeExpander` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BanachPropertyT/WarpedConeExpander.lean) · 3 public theorems · 1 definitions · 868 lines

This module proves Sawicki's warped-cone super-expander theorem (`BanachPropertyT.isQuasiIsometricToSuperExpander_warpedCone_of_hasBanachPropertyT`) in Lean with standard axioms from Banach property `(T)` via Ahlfors Voronoi packings, `(4, 1)`-quasi-isometries onto bounded-degree warped cone graphs, and ergodic Koopman representations on `L²(M, μ; E)`, and gives pure-refutation under standard Lean axioms counterexamples on `PUnit` and for the trivial action on `[0, 1]`.

**Main declarations**

- **Sawicki's warped-cone super-expander theorem**: `BanachPropertyT.isQuasiIsometricToSuperExpander_warpedCone_of_hasBanachPropertyT`.
- **Sharpness & refutation counterexamples**: `BanachPropertyT.not_isQuasiIsometricToSuperExpander_warpedCone_punit`, `BanachPropertyT.not_isQuasiIsometricToSuperExpander_warpedCone_trivial_unitInterval`.

**Literature-linked results**

- *theorem, exact match* — Sawicki's theorem: warped cones of measure-preserving actions with Banach property (T) on L²-bochner spaces over Ahlfors-regular length spaces are uniformly quasi-isometric to super-expanders. (3 declarations; Sawicki 2021)

**Sources**: [Sawicki 2021](https://doi.org/10.5802/aif.3373), *Super-expanders and warped cones*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*


### Ahlfors Regularity, Length-Chain Spaces, and Warped Cone Graph Discretizations

`PaperLib.RepresentationTheory.BanachPropertyT.WarpedConeNet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BanachPropertyT/WarpedConeNet.lean) · 24 public theorems · 9 definitions · 923 lines

This module defines Ahlfors `α`-regularity (`BanachPropertyT.IsAhlforsRegular`) and length-chain metric spaces (`BanachPropertyT.IsLengthChainSpace`) together with positive and negative witnesses, and constructs maximal separated nets, Borel Voronoi partitions, and bounded-degree warped cone graphs (`BanachPropertyT.warpedConeGraph`) admitting uniform `(4, 1)`-quasi-isometries from warped cones over compact length-chain spaces.

**Main declarations**

- **Geometric & measure-theoretic predicates**: `BanachPropertyT.IsAhlforsRegular`, `BanachPropertyT.isAhlforsRegular_def`, `BanachPropertyT.isAhlforsRegular_iff`, `BanachPropertyT.isAhlforsRegular_volume_unitInterval`, `BanachPropertyT.not_isAhlforsRegular_dirac_unitInterval`, `BanachPropertyT.not_isAhlforsRegular_punit`, `BanachPropertyT.IsLengthChainSpace`, `BanachPropertyT.isLengthChainSpace_def`, `BanachPropertyT.isLengthChainSpace_iff`, `BanachPropertyT.isLengthChainSpace_of_convex`, `BanachPropertyT.isLengthChainSpace_unitInterval`, `BanachPropertyT.not_isLengthChainSpace_of_discreteTopology`, `BanachPropertyT.not_isLengthChainSpace_int`, `BanachPropertyT.discreteBoolMetric`, `BanachPropertyT.not_isLengthChainSpace_bool`.
- **Separated nets, Voronoi partitions, and warped cone graphs**: `BanachPropertyT.exists_maximal_separated_net`, `BanachPropertyT.voronoiCell`, `BanachPropertyT.voronoiAssign`, `BanachPropertyT.voronoiAssign_eq_iff`, `BanachPropertyT.measurableSet_voronoiCell`, `BanachPropertyT.voronoiCell_subset_ball`, `BanachPropertyT.voronoiCell_pairwiseDisjoint`, `BanachPropertyT.sum_voronoiCell_measure_eq_one`, `BanachPropertyT.voronoi_ahlfors_bounds`, `BanachPropertyT.warpedConeGraph`, `BanachPropertyT.warpedConeGraph_def`, `BanachPropertyT.warpedConeGraph_adj`, `BanachPropertyT.degree_warpedConeGraph_le`, `BanachPropertyT.warpedConeGraph_connected_and_qi`.

**Literature-linked results**

- *theorem, exact match* — Uniform measure and degree bounds on Ahlfors-regular Voronoi cells and uniform quasi-isometry between warped cone levels and their bounded-degree graph discretizations. (3 declarations; Vigolo 2018)

**Sources**: [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Vigolo 2018](https://doi.org/10.1090/tran/7368), *Measure expanding actions, expanders and warped cones*


