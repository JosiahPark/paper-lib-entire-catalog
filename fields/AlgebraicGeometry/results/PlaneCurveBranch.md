# Plane Curve Branch

Area `PaperLib.AlgebraicGeometry.PlaneCurveBranch` of DeepMind's PaperLib: 7 modules, 172 public theorems, 72 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 86 | Complex Analytic Curve Branches and the Projection Formula |
| `CuspContact` | 1 | Cuspidal Plane Curve Branch Family and Contact Benchmark |
| `IteratedPencil` | 46 | Iterated Pencil Invariants and Value Semigroup Generation on Curve Branches |
| `PencilSemigroup` | 2 | Rational Reconstruction and Value Semigroup Generation from Iterated Pencils |
| `PuiseuxContact` | 6 | Minimal-Step Puiseux Contact Formula and Pullback Comparison |
| `PuiseuxIntersection` | 12 | Weierstrass Polynomials and Symmetric Plane Curve Intersection Multiplicity |
| `PuiseuxParametrization` | 19 | Puiseux Series Roots and Normalized Parametrizations of Plane Curve Branches |

### Complex Analytic Curve Branches and the Projection Formula

`PaperLib.AlgebraicGeometry.PlaneCurveBranch.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/PlaneCurveBranch/Basic.lean) · 86 public theorems · 24 definitions · 1,473 lines

Local `ℂ`-algebras with residue field `ℂ` (`IsComplexResidueLocal`), analytic curve branches via primitive parametrizations into `TauCeti.analyticGerms ℂ (0 : ℂ)` (`AnalyticBranch`), reparametrization-invariant intersection multiplicities and value semigroups, finite-codimension conductor and integral normalization properties, and the discrete-valuation projection formula along local homomorphisms.

**Main declarations**

- `AlgebraicGeometry.IsComplexResidueLocal`, `AlgebraicGeometry.residueℂEquiv`, `AlgebraicGeometry.localEval`, `AlgebraicGeometry.ker_localEval_eq_maximalIdeal`, `AlgebraicGeometry.isUnit_iff_localEval_ne_zero`, `AlgebraicGeometry.isLocalHom_of_localEval`: local `ℂ`-algebras whose residue field is `ℂ`, canonical evaluation to `ℂ`, automatic unit reflection, and instances on `TauCeti.analyticGerms ℂ a`, `PowerSeries ℂ`, and `MvPowerSeries ι ℂ`.
- `AlgebraicGeometry.AnalyticBranch`, `AlgebraicGeometry.AnalyticBranch.isLocalHom_param`, `AlgebraicGeometry.AnalyticBranch.branchPrime`, `AlgebraicGeometry.AnalyticBranch.interMult`, `AlgebraicGeometry.AnalyticBranch.natInterMult`, `AlgebraicGeometry.AnalyticBranch.valueSemigroup`: analytic curve branches on `A`, their prime kernels, `ℕ∞`- and `ℕ`-valued intersection multiplicities, and value semigroups.
- `AlgebraicGeometry.AnalyticBranch.isNumericalSemigroup_valueSemigroup`, `AlgebraicGeometry.AnalyticBranch.exists_uniformizer_pow_le_range`, `AlgebraicGeometry.AnalyticBranch.moduleFinite_over_range`, `AlgebraicGeometry.AnalyticBranch.isIntegral_over_range`, `AlgebraicGeometry.AnalyticBranch.isFractionRing_range`, `AlgebraicGeometry.AnalyticBranch.reparam`: finiteness of the gap set, conductor bound, integrality and birationality of the normalization, and reparametrization invariance.
- `AlgebraicGeometry.inducedDVRHom`, `AlgebraicGeometry.branchDirectImageDegree`, `AlgebraicGeometry.branchDirectImageDegree_pos`, `AlgebraicGeometry.branchDirectImageDegree_eq_finrank`, `AlgebraicGeometry.interMult_pullback_eq_mul`, `AlgebraicGeometry.divisorInterMult`, `AlgebraicGeometry.branchDivisorPushforward`, `AlgebraicGeometry.divisorInterMult_pullback_eq_pushforward`: canonical DVR lift via integral closedness, direct image ramification degree, the projection formula, and `WeilDivisor` `Finsupp` linear extensions.
- `AlgebraicGeometry.coordBranchX`, `AlgebraicGeometry.coordBranchY`, `AlgebraicGeometry.coordBranchX_ne_coordBranchY`, `AlgebraicGeometry.interMult_coordBranchX_planeCoordGerm`, `AlgebraicGeometry.valueSemigroup_coordBranchX`: concrete coordinate axis branches on `TauCeti.analyticGerms ℂ (0 : Fin 2 → ℂ)`.

**Literature-linked results**

- *theorem, exact match* — Numerical semigroup finiteness of gaps and conductor bound for valueSemigroup, integral birationality of the branch normalization, reparametrization invariance, and pullback-pushforward projection formula. (89 declarations; Wall 2004; Casas-Alvero 2000; Zariski 1986)

**Sources**: [Wall 2004](https://doi.org/10.1017/cbo9780511617560), *Singular Points of Plane Curves*; [Casas-Alvero 2000](https://doi.org/10.1017/cbo9780511569326), *Singularities of Plane Curves*; [Brieskorn & Knörrer 1986](https://doi.org/10.1007/978-3-0348-5097-1), *Plane Algebraic Curves*; Zariski 1986, *Le problème des modules pour les branches planes : cours donné au Centre de mathématiques de l'École polytechnique*


### Cuspidal Plane Curve Branch Family and Contact Benchmark

`PaperLib.AlgebraicGeometry.PlaneCurveBranch.CuspContact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/PlaneCurveBranch/CuspContact.lean) · 1 public theorems · 4 definitions · 1,061 lines

One-parameter family of `(2, 3)`-cuspidal plane curve branches `t ↦ (t^2, t^3 + c t^6)` on `TauCeti.analyticGerms ℂ (0 : Fin 2 → ℂ)` and verification of the intersection multiplicity `9` and second-step fibre separation for the pair `t ↦ (t^2, t^3 ± (1/2) t^6)`.

**Main declarations**

- `AlgebraicGeometry.cuspShiftBranch`: analytic plane curve branch `t ↦ (t^2, t^3 + c t^6)` for `c ∈ ℂ`.
- `AlgebraicGeometry.cuspPairContactExample`: complete verification that `δ : t ↦ (t^2, t^3 + (1/2) t^6)` and `δ' : t ↦ (t^2, t^3 - (1/2) t^6)` have identical coordinates `(2, 3)` and value semigroups `⟨2, 3⟩`, intersection multiplicity `[δ, δ'] = 9`, and separating second-pencil fibre branches `ζ₁, ζ₂`.

**Literature-linked results**

- *theorem, close match* — Verification cuspPairContactExample that t -> (t^2, t^3 ± (1/2) t^6) share value semigroup &lt;2, 3>, have intersection multiplicity 9, and separate at the second pencil step. (1 declaration; Wall 2004; Casas-Alvero 2000)

**Sources**: [Wall 2004](https://doi.org/10.1017/cbo9780511617560), *Singular Points of Plane Curves*; [Casas-Alvero 2000](https://doi.org/10.1017/cbo9780511569326), *Singularities of Plane Curves*; [Brieskorn & Knörrer 1986](https://doi.org/10.1007/978-3-0348-5097-1), *Plane Algebraic Curves*


### Iterated Pencil Invariants and Value Semigroup Generation on Curve Branches

`PaperLib.AlgebraicGeometry.PlaneCurveBranch.IteratedPencil` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/PlaneCurveBranch/IteratedPencil.lean) · 46 public theorems · 20 definitions · 1,475 lines

Flags: 5 formalization caveats

This module develops the iterated pencil construction for pairs of elements on a complex analytic curve branch `γ : AnalyticBranch A` over a local `ℂ`-algebra `(A, 𝔪_A)` with residue field `ℂ`. Starting from two elements `f, g ∈ A` of positive finite intersection multiplicity with `γ`, each active step forms a quasi-homogeneous pencil and selects the unique nonzero complex scalar `a_i` that cancels the leading Taylor coefficient along `γ`, strictly elevating the intersection multiplicity. All results are proved unconditionally under standard Lean axioms.

**Main declarations**

- `AlgebraicGeometry.existsUnique_pencilElevatedCoeff`, `AlgebraicGeometry.pencilElevatedCoeff`, `AlgebraicGeometry.pencilElevatedCoeff_ne_zero`, `AlgebraicGeometry.lt_interMult_pencilElevated`, `AlgebraicGeometry.interMult_pencilSub_eq`: existence, uniqueness, nonvanishing, and valuation jump of the pencil elevation scalar.
- `AlgebraicGeometry.PencilRatio`, `AlgebraicGeometry.PencilRatio.slope`, `AlgebraicGeometry.IteratedPencilStep`, `AlgebraicGeometry.iteratedPencilSeq`, `AlgebraicGeometry.pencilElem`: the sequence of iterated pencil steps and elements `{g_i}_{i ≥ -1}`.
- `AlgebraicGeometry.iteratedPencilSeq_pullback`: functorial pullback invariance of the iterated pencil sequence, its ratios, and scaled intersection multiplicities along local `ℂ`-algebra homomorphisms.
- `AlgebraicGeometry.pencilValueSeq`, `AlgebraicGeometry.pencilCharSeq`, `AlgebraicGeometry.pencilCumGcd`, `AlgebraicGeometry.pencilJumpRatio`: the value sequence `{m_i}_{i ≥ -1}`, auxiliary valuation sequence `{\widetilde{m}_i}_{i ≥ -1}`, cumulative greatest common divisors `{e_i}_{i ≥ -1}`, and jump ratios `{d_i}_{i ≥ 0}`.
- `AlgebraicGeometry.ActivePencilInv`, `AlgebraicGeometry.activePencilInv_of_ne_infty`: inductive invariants along active iterated pencil steps.

**Literature-linked results**

- *theorem, close match* — Existence and uniqueness of leading-term cancelling pencil scalars, strict valuation elevation, pullback invariance along local C-algebra homomorphisms, and inductive gcd invariants. (46 declarations; Casas-Alvero 2000; Wall 2004)

**Sources**: [Casas-Alvero 2000](https://doi.org/10.1017/cbo9780511569326), *Singularities of Plane Curves*; [Wall 2004](https://doi.org/10.1017/cbo9780511617560), *Singular Points of Plane Curves*; Zariski 1986, *Le problème des modules pour les branches planes : cours donné au Centre de mathématiques de l'École polytechnique*


### Rational Reconstruction and Value Semigroup Generation from Iterated Pencils

`PaperLib.AlgebraicGeometry.PlaneCurveBranch.PencilSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/PlaneCurveBranch/PencilSemigroup.lean) · 2 public theorems · 5 definitions · 1,129 lines

Rational reconstruction of the value sequence `{m_i}_{i ≥ -1}` from the reduced slope sequence `{q_i / p_i}_{i ≥ 0}` of an iterated pencil, and equality of the numerical value semigroup of a plane curve branch in `TauCeti.analyticGerms ℂ (0 : Fin 2 → ℂ)` with the additive submonoid generated by `{m_i}_{i ≥ -1}`.

**Main declarations**

- `AlgebraicGeometry.valueSemigroup_determined_by_pencilRatios`: rational reconstruction of the value sequence `{m_i}_{i ≥ -1}` and generated submonoid from the sequence of rational ratios `{q_i / p_i}_{i ≥ 0}` in the primitive case.
- `AlgebraicGeometry.valueSemigroup_eq_closure_pencilValueSeq`: equality of the value semigroup `δ.valueSemigroup` of a plane curve branch on `TauCeti.analyticGerms ℂ (0 : Fin 2 → ℂ)` with the additive submonoid generated by `{m_i}_{i ≥ -1}`.

**Literature-linked results**

- *theorem, close match* — Determination of the primitive value sequence from reduced pencil ratios {q_i / p_i} and equality of δ.valueSemigroup with the submonoid generated by {m_i}_{i >= -1}. (2 declarations; Casas-Alvero 2000; Wall 2004; Zariski 1986)

**Sources**: [Casas-Alvero 2000](https://doi.org/10.1017/cbo9780511569326), *Singularities of Plane Curves*; [Wall 2004](https://doi.org/10.1017/cbo9780511617560), *Singular Points of Plane Curves*; Zariski 1986, *Le problème des modules pour les branches planes : cours donné au Centre de mathématiques de l'École polytechnique*


### Minimal-Step Puiseux Contact Formula and Pullback Comparison

`PaperLib.AlgebraicGeometry.PlaneCurveBranch.PuiseuxContact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/PlaneCurveBranch/PuiseuxContact.lean) · 6 public theorems · 4 definitions · 773 lines

Puiseux cluster approximation of plane curve branches in `TauCeti.analyticGerms ℂ (0 : Fin 2 → ℂ)`, minimal separating step index `ℓ`, the planar contact formula `[δ, δ'] = min (e_ℓ * [δ', ζ_ℓ]) (e'_ℓ * [δ, ζ_ℓ])`, and its pullback along local `ℂ`-algebra homomorphisms.

**Main declarations**

- `AlgebraicGeometry.IsPuiseuxApprox`, `AlgebraicGeometry.isPuiseuxApprox_def`: Puiseux cluster approximation predicate for a non-vertical plane curve branch.
- `AlgebraicGeometry.IsPuiseuxSepStep`, `AlgebraicGeometry.puiseuxStepIndex`, `AlgebraicGeometry.puiseuxStepIndex_spec`, `AlgebraicGeometry.puiseuxStepIndex_min`: minimal separating step along a sequence of approximating curvette branches.
- `AlgebraicGeometry.planeCurveInterMult_eq_min_minimalStep`, `AlgebraicGeometry.pullbackBranchInterMult_eq_min_minimalStep`: minimal-step Puiseux contact formulas on `(ℂ², 0)` and on local complex surface domains.

**Literature-linked results**

- *theorem, exact match* — Attainment and minimality of puiseuxStepIndex and the minimal-step planar contact formula [δ, δ'] = min(e_l [δ', ζ_l], e'_l [δ, ζ_l]) with local pullback invariance. (6 declarations; Wall 2004; Casas-Alvero 2000)

**Sources**: [Wall 2004](https://doi.org/10.1017/cbo9780511617560), *Singular Points of Plane Curves*; [Casas-Alvero 2000](https://doi.org/10.1017/cbo9780511569326), *Singularities of Plane Curves*; [Brieskorn & Knörrer 1986](https://doi.org/10.1007/978-3-0348-5097-1), *Plane Algebraic Curves*


### Weierstrass Polynomials and Symmetric Plane Curve Intersection Multiplicity

`PaperLib.AlgebraicGeometry.PlaneCurveBranch.PuiseuxIntersection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/PlaneCurveBranch/PuiseuxIntersection.lean) · 12 public theorems · 6 definitions · 1,208 lines

Convergent Weierstrass polynomial generators for branch prime ideals in `TauCeti.analyticGerms ℂ (0 : Fin 2 → ℂ)`, symmetric plane curve intersection multiplicity `[δ, δ'] ∈ ℕ∞`, the sum-of-Puiseux-valuations formula over conjugate roots, and the coincidence criterion `[δ, δ'] = ⊤ ↔ δ.branchPrime = δ'.branchPrime`.

**Main declarations**

- `AlgebraicGeometry.weierstrassPolyOfBranch`, `AlgebraicGeometry.exists_weierstrassPolyOfBranch_eq`, `AlgebraicGeometry.planeBranchGenerator`, `AlgebraicGeometry.branchPrime_eq_span_planeBranchGenerator`: convergent Weierstrass polynomial and principal generator of `δ.branchPrime` for every analytic plane curve branch.
- `AlgebraicGeometry.natInterMult_coordX_pos_iff_notMem_branchPrime`, `AlgebraicGeometry.natInterMult_coordX_pos_iff_interMult_ne_top`: equivalences showing that `0 < δ.natInterMult (planeCoordGerm 0)` encodes non-verticality `planeCoordGerm 0 ∉ δ.branchPrime` (i.e., `δ.interMult (planeCoordGerm 0) ≠ ⊤`).
- `AlgebraicGeometry.planeCurveInterMult`, `AlgebraicGeometry.planeCurveInterMult_symm`, `AlgebraicGeometry.planeCurveInterMult_eq_top_iff`, `AlgebraicGeometry.planeCurveInterMult_eq_interMult_of_span`, `AlgebraicGeometry.planeCurveInterMult_eq_sum_puiseuxVal`: symmetric plane curve intersection multiplicity `[δ, δ'] ∈ ℕ∞`, agreement with `δ.interMult h` when `δ'.branchPrime = Ideal.span {h}`, and the sum-of-valuations formula over Puiseux roots.

**Literature-linked results**

- *theorem, exact match* — Generation of δ.branchPrime by planeBranchGenerator, symmetry of [δ, δ'], Halphen's conjugate Puiseux valuation sum formula, and coincidence iff [δ, δ'] = ⊤. (11 declarations; Wall 2004; Casas-Alvero 2000; Brieskorn & Knörrer 1986)

**Sources**: [Wall 2004](https://doi.org/10.1017/cbo9780511617560), *Singular Points of Plane Curves*; [Casas-Alvero 2000](https://doi.org/10.1017/cbo9780511569326), *Singularities of Plane Curves*; [Brieskorn & Knörrer 1986](https://doi.org/10.1007/978-3-0348-5097-1), *Plane Algebraic Curves*


### Puiseux Series Roots and Normalized Parametrizations of Plane Curve Branches

`PaperLib.AlgebraicGeometry.PlaneCurveBranch.PuiseuxParametrization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/PlaneCurveBranch/PuiseuxParametrization.lean) · 19 public theorems · 9 definitions · 1,478 lines

Normalized Puiseux series parametrizations of complex analytic plane curve branches in `TauCeti.analyticGerms ℂ (0 : Fin 2 → ℂ)`, pairwise distinctness of the `n = I₀(x, δ)` conjugate Puiseux roots in `TauCeti.puiseuxField ℂ`, and the associated `ℂ`-algebra embeddings.

**Main declarations**

- `AlgebraicGeometry.rootOfUnityℂ` (`rootOfUnityℂ_def`), `AlgebraicGeometry.puiseuxRootsOfBranch` (`puiseuxRootsOfBranch_def`): cyclic `n`-th roots of unity and normalized Puiseux series roots `Fin n → TauCeti.puiseuxField ℂ` of a non-vertical plane curve branch `δ` with `n = δ.natInterMult (planeCoordGerm 0) > 0`.
- `AlgebraicGeometry.puiseuxRootsOfBranch_injective`: pairwise distinctness of the `n` conjugate Puiseux roots.
- `AlgebraicGeometry.puiseuxBranchAlgHom`, `AlgebraicGeometry.puiseuxBranchAlgHom_planeCoordGerm_zero`, `AlgebraicGeometry.puiseuxBranchAlgHom_planeCoordGerm_one`, `AlgebraicGeometry.addVal_puiseuxBranchAlgHom_eq`: `ℂ`-algebra embeddings into `TauCeti.puiseuxField ℂ` and the normalized valuation identity `v_x(Φ_r(f)) = I₀(f, δ) / n`.

**Literature-linked results**

- *theorem, exact match* — Injectivity (pairwise distinctness) of the n = I_0(x, δ) conjugate Puiseux roots, normalized Puiseux valuation formula v_x(Φ_r(f)) = I_0(f, δ) / n, and analyticity of elementary symmetric coefficients. (19 declarations; Wall 2004; Casas-Alvero 2000; Brieskorn & Knörrer 1986)

**Sources**: [Wall 2004](https://doi.org/10.1017/cbo9780511617560), *Singular Points of Plane Curves*; [Casas-Alvero 2000](https://doi.org/10.1017/cbo9780511569326), *Singularities of Plane Curves*; [Brieskorn & Knörrer 1986](https://doi.org/10.1007/978-3-0348-5097-1), *Plane Algebraic Curves*


