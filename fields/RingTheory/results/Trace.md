# Trace

Area `PaperLib.RingTheory.Trace` of DeepMind's PaperLib: 7 modules, 252 public theorems, 45 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Complementary` | 16 | Complementary Modules, Cramer Adjugate Lifts, and Five-Way Self-Duality |
| `CyclicLefschetzTraceInterop/LefschetzTraceBridge` | 48 | Relative Continuous Cyclic Cocycles, Degree-Zero Idempotent Pairings, and Lefschetz Traces |
| `Dual` | 30 | Trace Post-Composition Duality and Field Embeddings Matrices |
| `ModuleTrace` | 30 | Trace Ideals of Modules, Fractional Ideal Colons, Conductors, and Rank-One Torsion |
| `Overorder` | 48 | Overorder Discriminant Transitions, Self-Dual Index Symmetry, and Length Additivity |
| `Projective` | 38 | Projective Algebra Traces, Finite Products, and Scalar Towers |
| `Quotient` | 42 | Orthogonal Idempotents, Modular Quasi-Idempotents, and Prime-Power Quotients |

### Complementary Modules, Cramer Adjugate Lifts, and Five-Way Self-Duality

`PaperLib.RingTheory.Trace.Complementary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Trace/Complementary.lean) · 16 public theorems · 1 definitions · 276 lines

Let $A$ be an integral domain with fraction field $K$, and let $L / K$ be a finite separable field extension. Building on `TauCeti.RingTheory.Trace.IntegralBasis` and `TauCeti.RingTheory.Trace.Projective`, this module develops the Cramer adjugate lift on the complementary module $B^\vee$ and the five-way self-duality equivalence characterizing étale finite free orders over arbitrary integral domains:

- **Cramer adjugate lift and cokernel annihilation**: for any commutative $A$-algebra $B$ with a finite $A$-basis $b$ whose localization at $A^0$ is $L$, `Module.Basis.traceDualCramerLift` maps the complementary module $B^\vee \subseteq L$ back to $B$ by multiplying $b^\vee$-coordinates by $\mathrm{adj}(M_{\mathrm{Tr}}(b))$. It satisfies the two-sided identities $\mathrm{Cram}_b \circ \eta_B = \mathrm{disc}_A(b) \cdot \mathrm{id}_B$ and $\eta_B \circ \mathrm{Cram}_b = \mathrm{disc}_A(b) \cdot \mathrm{id}_{B^\vee}$ with $\mathrm{disc}_A(b) \ne 0$ (`Module.Basis.discr_ne_zero_of_isSeparable`), annihilating the complementary-module cokernel $B^\vee / \mathrm{im}(\eta_B)$.
- **Five-way self-duality equivalence**: `Module.Basis.isUnit_discr_tfae` proves the equivalence of (1) $\mathrm{disc}_A(b) \in A^\times$, (2) $M_{\mathrm{Tr}}(b) \in M_\iota(A)^\times$, (3) surjectivity of $\eta_B : B \to B^\vee$, (4) bijectivity of `Algebra.traceForm A B`, and (5) `Algebra.Etale A B`.

**Main declarations**

- `Module.Basis.discr_ne_zero_of_isSeparable`: nonvanishing of $\mathrm{disc}_A(b)$ for an integral basis localizing to a finite separable field extension.
- `Module.Basis.traceDualCramerLift`: Cramer adjugate lift $B^\vee \to_A B$.
- `Module.Basis.traceDualCramerLift_comp_algebraToTraceDual`, `Module.Basis.algebraToTraceDual_comp_traceDualCramerLift`, `Module.Basis.discr_smul_coe_eq_algebraMap_traceDualCramerLift`, `Module.Basis.discr_smul_traceDual_quotient_eq_zero`: two-sided adjugate annihilation identities.
- `Module.Basis.isUnit_discr_tfae`, `Module.Basis.range_algebraToTraceDual_eq_top_iff_isUnit_discr`, `Module.Basis.subsingleton_traceDual_quotient_iff_etale`: five-way self-duality equivalence.

**Sources**: Serre 1968, *Corps locaux*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras Over Commutative Rings*


### Relative Continuous Cyclic Cocycles, Degree-Zero Idempotent Pairings, and Lefschetz Traces

`PaperLib.RingTheory.Trace.CyclicLefschetzTraceInterop.LefschetzTraceBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Trace/CyclicLefschetzTraceInterop/LefschetzTraceBridge.lean) · 48 public theorems · 26 definitions · 1,353 lines

This module bridges continuous and relative continuous cyclic cochain complexes, degree-zero continuous traces and idempotent Chern pairings, and bounded Euler–Lefschetz traces on chain and cochain complexes over commutative rings and fields. All results are proved under standard Lean axioms; see `LefschetzTraceBridge.tex` for the companion mathematical exposition.

**Main declarations**

- **Algebraic-to-continuous comparison**: `continuousAlgebraicCyclicCocycles`, `algebraicToContinuous_cocycleMap`, `continuousCyclicToAlgebraicComplexMap`, `continuousRelativeToReducedComplexMap`, and discrete-topology isomorphisms.
- **Continuous traces and degree-zero cocycles**: `continuousTraces`, `continuousLinearMapEquivMultilinearOne`, `continuousTrace_eq_degreeZeroCocycle`, `continuousTraceEquivDegreeZeroCohomology`, and `continuousRelativeTraceEquiv`.
- **Degree-zero idempotent Chern pairing**: `continuousZeroPairing`, `continuousZeroPairing_eq_evenPairing`, `continuousZeroPairing_units_conj`, `continuousZeroPairing_matrixExtension_apply`, and `idempotentChern_zeroCocycle_pairing`.
- **Euler–Lefschetz identities and quasi-isomorphism invariance**: `natToIntCochainComplex`, `revTruncateCochainComplex`, `continuousUnitizationShortComplex`, `continuousCyclicCochainComplex_lefschetzTrace_eq_sum_trace_cohomology`, `continuousUnitization_lefschetzTraceIcc_eq_add`, `lefschetzTraceIcc_quasiIso_invariance`, and `lefschetzTraceRange_quasiIso_invariance`.
- **Non-vacuity witnesses**: `exists_nontrivial_idempotentChern_zeroCocycle_pairing_witness` and `exists_nontrivial_lefschetzTraceIcc_quasiIso_invariance_witness`.

**Sources**: [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Connes 1985](https://doi.org/10.1007/bf02698807), *Non-commutative differential geometry*


### Trace Post-Composition Duality and Field Embeddings Matrices

`PaperLib.RingTheory.Trace.Dual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Trace/Dual.lean) · 30 public theorems · 1 definitions · 660 lines

Let `L / K` be a finite separable field extension and let `V` be a (not necessarily finite-dimensional) `L`-module equipped with a compatible `K`-module structure via `IsScalarTower K L V`. In Layer 2 (`TauCeti.RingTheory.Trace.Dual`), post-composition with the field trace `Algebra.trace K L : L →ₗ[K] K` defines a `K`-linear equivalence `Module.Dual.traceCompEquiv K L V : Module.Dual L V ≃ₗ[K] Module.Dual K V`. Likewise, for a finite-dimensional commutative algebra `K` over a field `F` and an extension field `Ω / F` admitting `[K : F]` distinct `F`-algebra homomorphisms `K →ₐ[F] Ω`, Layer 2 (`TauCeti.RingTheory.Trace.EmbeddingsMatrix`) characterizes `Ω`-linear independence of the rows of `Algebra.embeddingsMatrix F Ω α` by `F`-linear independence of `α : ι → K`.

**Main declarations**

- `Module.Dual.traceCompEquiv_comp`, `Module.Dual.traceCompEquiv_dualMap`, `Module.Dual.traceCompEquiv_symm_comp`, `Module.Dual.traceCompEquiv_symm_dualMap`: contravariant naturality of `Module.Dual.traceCompEquiv` and its inverse.
- `Module.Dual.traceCompEquiv_symm_self_apply`, `Module.Dual.traceForm_traceCompEquiv_symm_self_one`, `Module.Dual.traceCompEquiv_symm_self_one_eq_toDual_symm`: self-specialization `V = L` relating `(traceCompEquiv K L L).symm` to `Algebra.traceForm K L`.
- `Module.Dual.traceCompEquiv_trans`, `Module.Dual.traceCompEquiv_traceCompEquiv_apply`, `Module.Dual.traceCompEquiv_symm_traceCompEquiv_symm_apply`: coherence along finite separable field towers `K → L → M`.
- `Module.Dual.mem_dualAnnihilator_traceCompEquiv_iff`, `Module.Dual.traceCompAnnihilatorEquiv`, `Module.Dual.le_ker_iff_le_ker_traceCompEquiv`, `Module.Dual.ker_lt_ker_traceCompEquiv_of_two_le_finrank`: annihilator isomorphism and maximal `L`-subspace / strict kernel inclusion properties.
- `Algebra.linearIndependent_embeddingsMatrix_col_iff`, `Algebra.algHom_ext_of_span_eq_top`, `Algebra.exists_nontrivial_algHom_comb_eq_zero_of_ne_top`: column-rank duality for `Algebra.embeddingsMatrix`.
- `Algebra.embeddingsMatrixReindex_det_ne_zero_tfae`, `Algebra.det_embeddingsMatrixReindex_ne_zero_iff_linearIndependent`, `Algebra.isUnit_embeddingsMatrixReindex_iff_span_eq_top`: five-way invertibility equivalence for `Algebra.embeddingsMatrixReindex`.
- `Algebra.embeddingsMatrix_mul_transpose_traceDual`, `Algebra.transpose_traceDual_mul_embeddingsMatrix`, `Algebra.sum_algHom_mul_traceDual`, `Algebra.sum_traceDual_mul_algHom`, `Algebra.discr_mul_discr_traceDual`, `Algebra.discr_traceDual`: trace-dual biorthogonality of embeddings matrices and discriminant inversion.

**Sources**: Serre 1968, *Corps locaux*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Trace Ideals of Modules, Fractional Ideal Colons, Conductors, and Rank-One Torsion

`PaperLib.RingTheory.Trace.ModuleTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Trace/ModuleTrace.lean) · 30 public theorems · 4 definitions · 805 lines

Building on `Module.traceIdeal` (`PaperLib.LinearAlgebra.Projective.TraceIdeal`), `PaperLib.FractionalIdeal.colon` (`PaperLib.RingTheory.Ideal.FractionalIdeal.Canonical`), and `TauCeti.Algebra.conductor` (`TauCeti.RingTheory.Conductor`), this module develops the commutative algebra of trace ideals of ideals, endomorphism colons, normalization conductors, and rank-one torsion submodules:

1. **Module trace ideal complements**: monotonicity along surjections (`Module.traceIdeal_le_of_surjective`), surjectivity onto `R` (`Module.traceIdeal_of_surjective_to_ring`), and the `M ⊗[R] (M →ₗ[R] R) →ₗ[R] R` evaluation-map characterization (`Module.traceIdeal_eq_range_eval`).
2. **Trace ideals of ideals and fractional-ideal colons**: for any ideal `I : Ideal R`, `I ≤ Module.traceIdeal R I` (`Ideal.le_traceIdeal`); when `I` is regular in `Q = FractionRing R`, `((Module.traceIdeal R I : Ideal R) : FractionalIdeal R⁰ Q)` equals `(I : FractionalIdeal R⁰ Q) * (1 :_Q I)` (`Ideal.traceIdeal_coe_eq_mul_colon`), yielding the Kobayashi–Takahashi / Lindo criterion `Module.traceIdeal R I = I ↔ (1 :_Q I) = (I :_Q I)` (`Ideal.traceIdeal_eq_self_iff_colon_eq`) and integral-closure containment `Ideal.traceIdeal_le_integralClosureIdeal_of_colon_le`.
3. **Determinant trick and normalization conductors**: for any regular finitely generated fractional ideal `I` in `Q`, `(I :_Q I) ⊆ integralClosure R Q` (`FractionalIdeal.colon_self_le_integralClosure`). When `Rbar` is module-finite over a domain `R`, `integralClosureFractionalIdeal R` views `Rbar` as a regular fractional ideal whose conductor `𝔠 = TauCeti.Algebra.conductor R Rbar` is nonzero (`TauCeti.Algebra.conductor_integralClosure_ne_bot`), coincides with `(1 :_Q Rbar)` (`TauCeti.Algebra.coeIdeal_conductor_integralClosure_eq_colon`), satisfies `(𝔠 : FractionalIdeal R⁰ Q) * Rbar = 𝔠` (`TauCeti.Algebra.conductor_integralClosure_mul_integralClosure`), and obeys `(1 :_Q 𝔠) = Rbar` (`TauCeti.Algebra.one_colon_conductor_eq_integralClosure`). Whenever a regular ideal `I` admits a principal reduction `x ∈ I` with `I * Rbar = x * Rbar`, the conductor lies in its trace ideal (`TauCeti.Algebra.conductor_le_traceIdeal_of_mul_integralClosure_eq_spanSingleton`).
4. **Rank-one torsion over an integral domain**: `Submodule.torsion R M` equals the kernel of `M → FractionRing R ⊗[R] M` (`Submodule.torsion_eq_ker_baseChange_fractionRing`), and for any rank-one module `M` over a domain `R` with `Module.finrank (FractionRing R) (FractionRing R ⊗[R] M) = 1`, every nonzero functional `f : M →ₗ[R] R` has kernel equal to `Submodule.torsion R M` (`LinearMap.ker_eq_torsion_of_finrank_eq_one`), inducing an `R`-linear equivalence `M ⧸ Submodule.torsion R M ≃ₗ[R] range f` (`LinearMap.quotTorsionEquivRangeOfFinrankEqOne`).
5. **Concrete `[Nontrivial]` witnesses**: over `ℤ` (`traceIdeal ℤ ℤ = ⊤`, `traceIdeal ℤ (ZMod 2) = ⊥`, `traceIdeal ℤ (Ideal.span {(2 : ℤ)}) = ⊤`) and over `PowerSeries ℚ` (conductor of the normalization is `⊤`).

**Main declarations**

- `Module.traceIdeal_le_of_surjective`, `Module.traceIdeal_of_surjective_to_ring`, `Module.traceIdeal_eq_range_eval`
- `Ideal.le_traceIdeal`, `Ideal.traceIdeal_coe_eq_mul_colon`, `Ideal.traceIdeal_eq_self_iff_colon_eq`, `Ideal.isRegular_coeIdeal_of_ne_bot`, `Ideal.isRegular_traceIdeal`, `Ideal.traceIdeal_traceIdeal`, `Ideal.traceIdeal_le_integralClosureIdeal_of_colon_le`
- `FractionalIdeal.colon_self_le_integralClosure`, `FractionalIdeal.colon_self_le_integralClosure_of_isNoetherianRing`, `FractionalIdeal.integralClosureFractionalIdeal`, `FractionalIdeal.integralClosureFractionalIdeal_def`, `FractionalIdeal.mem_integralClosureFractionalIdeal_iff`, `FractionalIdeal.isRegular_integralClosureFractionalIdeal`, `FractionalIdeal.one_le_integralClosureFractionalIdeal`, `FractionalIdeal.integralClosureFractionalIdeal_mul_self`
- `TauCeti.Algebra.coeIdeal_conductor_integralClosure_eq_colon`, `TauCeti.Algebra.isRegular_coeIdeal_conductor_integralClosure`, `TauCeti.Algebra.conductor_integralClosure_ne_bot`, `TauCeti.Algebra.conductor_integralClosure_mul_integralClosure`, `TauCeti.Algebra.one_colon_conductor_eq_integralClosure`, `TauCeti.Algebra.conductor_le_traceIdeal_of_mul_integralClosure_eq_spanSingleton`
- `Submodule.torsion_eq_ker_baseChange_fractionRing`, `LinearMap.ker_eq_torsion_of_finrank_eq_one`, `LinearMap.quotTorsionEquivRangeOfFinrankEqOne`, `LinearMap.quotTorsionEquivRangeOfFinrankEqOne_apply_mk`
- `Module.traceIdeal_int_self`, `Module.traceIdeal_int_zmod_two`, `Module.traceIdeal_int_span_two`, `TauCeti.Algebra.conductor_integralClosure_powerSeries_rat`

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras Over Commutative Rings*


### Overorder Discriminant Transitions, Self-Dual Index Symmetry, and Length Additivity

`PaperLib.RingTheory.Trace.Overorder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Trace/Overorder.lean) · 48 public theorems · 9 definitions · 1,033 lines

Building on `PaperLib.RingTheory.Trace.Complementary` and `TauCeti.RingTheory.Trace.Length`, this module establishes the overorder discriminant-index transition, self-dual index symmetry, and quadratic length-additivity formulas for finite free subalgebras $B \le C \subseteq L$ in a finite separable field extension $L / K$:

- **Overorder transition and transpose dual matrix**: for $A$-subalgebras $B \le C \subseteq L$ spanning $L$ over $K$ with finite $A$-bases $b$ and $c$, we establish the submodule chain $B \subseteq C \subseteq C^\vee \subseteq B^\vee$ (`PaperLib.Subalgebra.overorder_traceDual_chain`), the discriminant transition $\mathrm{disc}_A(b) = (\det T_{B,C})^2 \, \mathrm{disc}_A(c)$ with $\det T_{B,C} \ne 0$ (`PaperLib.Subalgebra.discr_eq_det_toMatrix_sq_mul_discr`, `PaperLib.Subalgebra.det_toMatrix_inclusion_ne_zero`), and the dual basis matrix identity $[C^\vee \hookrightarrow B^\vee]_{c^\vee, b^\vee} = T_{B,C}^T$ (`PaperLib.Subalgebra.toMatrix_traceDualSubmodule_inclusion`).
- **Index symmetry, quadratic length additivity, and rigidity**: when $A$ is a principal ideal domain, both index quotients $C / B$ and $B^\vee / C^\vee$ have finite $A$-module length equal to $\mathrm{ord}_A(\det T_{B,C})$ (`PaperLib.Subalgebra.length_overorder_quotient_eq_ord_det`, `PaperLib.Subalgebra.length_traceDual_overorder_quotient_eq_ord_det`, `PaperLib.Subalgebra.length_overorder_quotient_eq_length_traceDual_quotient`), the complementary-module cokernel lengths satisfy $\mathrm{length}_A(B^\vee / B) = \mathrm{length}_A(C^\vee / C) + 2\,\mathrm{length}_A(C / B)$ (`PaperLib.Subalgebra.length_traceDual_quotient_eq_add_two_mul_length`), and $B = C$ holds iff $\mathrm{length}_A(C / B) = 0$ and iff $\mathrm{ord}_A(\mathrm{disc}_A(b)) = \mathrm{ord}_A(\mathrm{disc}_A(c))$.
- **Concrete non-maximal Gaussian order witness**: inside $L = \mathbb{Q}(i)$ (`QuadraticAlgebra ℚ (-1) 0`), we construct $C = \mathbb{Z}[i]$ (`PaperLib.QuadraticAlgebra.gaussianOrder`) and the index-$3$ non-maximal suborder $B = \mathbb{Z}[3i]$ (`PaperLib.QuadraticAlgebra.gaussianConductorThreeOrder`) with explicit `Fin 2` $\mathbb{Z}$-bases $c = (1, i)$ and $b = (1, 3i)$, verifying $B < C$, $\det T_{B,C} = 3$, $\mathrm{disc}_{\mathbb{Z}}(c) = -4$, $\mathrm{disc}_{\mathbb{Z}}(b) = -36$, $\mathrm{ord}_{\mathbb{Z}}(-4) = 2$, $\mathrm{ord}_{\mathbb{Z}}(-36) = 4$, and index lengths equal to $1$.

**Main definitions**

- `PaperLib.Subalgebra.traceDualSubmoduleBasis`: induced $A$-basis on the embedded trace-dual submodule $(S^\vee) \subseteq L$ of a finite free $A$-subalgebra $S \subseteq L$ spanning $L$ over $K$.
- `PaperLib.QuadraticAlgebra.gaussianOrder`, `PaperLib.QuadraticAlgebra.gaussianOrderAlgEquiv`, `PaperLib.QuadraticAlgebra.gaussianOrderBasis`: the maximal Gaussian order $\mathbb{Z}[i] \subseteq \mathbb{Q}(i)$, its $\mathbb{Z}$-algebra isomorphism from `QuadraticAlgebra ℤ (-1) 0`, and its canonical `Fin 2` $\mathbb{Z}$-basis $(1, i)$.
- `PaperLib.QuadraticAlgebra.gaussianConductorThreeOrder`, `PaperLib.QuadraticAlgebra.gaussianConductorThreeOrderAlgEquiv`, `PaperLib.QuadraticAlgebra.gaussianConductorThreeOrderBasis`: the conductor-$3$ suborder $\mathbb{Z}[3i] \subseteq \mathbb{Q}(i)$, its $\mathbb{Z}$-algebra isomorphism from `QuadraticAlgebra ℤ (-9) 0`, and its canonical `Fin 2` $\mathbb{Z}$-basis $(1, 3i)$.

**Main results**

- `PaperLib.Subalgebra.isLocalization_algebraMapSubmonoid_of_span_eq_top`, `PaperLib.Subalgebra.toSubmodule_le_dualSubmodule_traceForm`, `PaperLib.Subalgebra.algebraMap_traceDualSubmoduleBasis_repr`, `PaperLib.Subalgebra.overorder_traceDual_chain`, `PaperLib.Subalgebra.discr_eq_det_toMatrix_sq_mul_discr`, `PaperLib.Subalgebra.det_toMatrix_inclusion_ne_zero`, `PaperLib.Subalgebra.toMatrix_traceDualSubmodule_inclusion`: localization, submodule chain, discriminant transition, and transpose dual transition matrix for $B \le C \subseteq L$.
- `PaperLib.Subalgebra.ord_discr_eq_ord_discr_add_two_mul_ord_det`, `PaperLib.Subalgebra.length_overorder_quotient_eq_ord_det`, `PaperLib.Subalgebra.length_traceDual_overorder_quotient_eq_ord_det`, `PaperLib.Subalgebra.length_overorder_quotient_eq_length_traceDual_quotient`, `PaperLib.Subalgebra.length_overorder_quotient_ne_top`, `PaperLib.Subalgebra.length_traceDual_overorder_quotient_ne_top`, `PaperLib.Subalgebra.length_traceDual_subalgebra_quotient_eq_ord_discr`, `PaperLib.Subalgebra.length_traceDual_quotient_eq_add_two_mul_length`, `PaperLib.Subalgebra.eq_iff_length_overorder_quotient_eq_zero`, `PaperLib.Subalgebra.eq_iff_ord_discr_eq`: index-length symmetry, quadratic length additivity, and overorder rigidity over principal ideal domains.
- `PaperLib.QuadraticAlgebra.gaussianConductorThreeOrder_lt_gaussianOrder`, `PaperLib.QuadraticAlgebra.toMatrix_gaussianConductorThreeOrder_inclusion`, `PaperLib.QuadraticAlgebra.det_toMatrix_gaussianConductorThreeOrder_inclusion`, `PaperLib.QuadraticAlgebra.discr_gaussianOrderBasis`, `PaperLib.QuadraticAlgebra.discr_gaussianConductorThreeOrderBasis`, `PaperLib.QuadraticAlgebra.ord_discr_gaussianOrderBasis`, `PaperLib.QuadraticAlgebra.ord_discr_gaussianConductorThreeOrderBasis`, `PaperLib.QuadraticAlgebra.length_gaussianOrder_quotient_gaussianConductorThreeOrder`, `PaperLib.QuadraticAlgebra.length_traceDual_gaussianConductorThreeOrder_quotient_gaussianOrder`, `PaperLib.QuadraticAlgebra.length_traceDual_gaussianOrder_quotient`, `PaperLib.QuadraticAlgebra.length_traceDual_gaussianConductorThreeOrder_quotient`: explicit $\mathbb{Z}[3i] < \mathbb{Z}[i]$ witness inside $\mathbb{Q}(i)$.

**Sources**: Serre 1968, *Corps locaux*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Projective Algebra Traces, Finite Products, and Scalar Towers

`PaperLib.RingTheory.Trace.Projective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Trace/Projective.lean) · 38 public theorems · 1 definitions · 777 lines

Building on `TauCeti.RingTheory.Trace.Projective`, this module develops the algebraic calculus of the projective endomorphism trace `LinearMap.projectiveTrace`, the projective algebra trace `Algebra.projectiveTrace`, and the symmetric projective trace pairing `Algebra.projectiveTraceForm` across finite products, scalar towers, nilpotent elements, and ideal quotients:

1. **Symmetry, Frobenius associativity, and isomorphism invariance**: over any commutative semiring `R`, the projective trace pairing $B_{S/R}(x, y) = \mathrm{Tr}_{S/R}(x y)$ is symmetric and Frobenius-associative, and `R`-algebra equivalences preserve $B_{S/R}$, left-separability, nondegeneracy, and perfection (`Function.Bijective`).
2. **Finite dependent product projectivity, traces, and trace pairings**: finite dependent products of projective modules over any semiring are projective, endomorphism and algebra traces decompose as sums of coordinate traces, and left-separability, nondegeneracy, and perfection of $B_{S/R}$ hold on a finite or binary product if and only if they hold on each factor.
3. **Scalar-tower transitivity and metric adjointness**: rank-one tensor induction and trace cyclicity establish $\mathrm{tr}_R(f|_R) = \mathrm{Tr}_{A/R}(\mathrm{tr}_A(f))$ and transitivity $\mathrm{Tr}_{S/R}(\mathrm{Tr}_{T/S}(x)) = \mathrm{Tr}_{T/R}(x)$ over arbitrary commutative semirings, realizing $\mathrm{Tr}_{T/S}$ as the metric adjoint of $\iota_{S,T}$.
4. **Nilpotence, reducedness descent, ideal-quotient reduction, and separation witnesses**: over commutative rings, nilpotent elements have nilpotent projective trace, left-separability over a reduced base forces reducedness, reduction modulo any ideal $I \subseteq R$ commutes with `Algebra.projectiveTrace`, and concrete nontrivial witnesses separate non-free clopen quotients $(\mathbb{Q} \times \mathbb{Q}) / ((0, 1))$ (perfect `projectiveTraceForm`, `¬ Module.Free`, vanishing basis `Algebra.trace`) from ramified dual numbers $\mathbb{Q}[\varepsilon]$ ($\mathrm{Tr}(1) = 2$, $\varepsilon \ne 0$ in the radical of `projectiveTraceForm`).

**Main results**

- `Module.Projective.pi`: finite dependent products of projective modules over a semiring are projective.
- `LinearMap.projectiveTrace_pi`, `LinearMap.projectiveTrace_piMap`: diagonal-block and coordinatewise trace formulas on finite dependent products of finitely generated projective modules.
- `Algebra.projectiveTraceForm_comm`, `Algebra.flip_projectiveTraceForm`, `Algebra.projectiveTraceForm_mul_left`, `Algebra.projectiveTraceForm_mul_right`, `Algebra.projectiveTraceForm_nondegenerate_iff_separatingLeft`: symmetry and Frobenius associativity of `Algebra.projectiveTraceForm`.
- `Algebra.projectiveTraceForm_algEquiv`, `Algebra.projectiveTraceForm_separatingLeft_congr`, `Algebra.projectiveTraceForm_nondegenerate_congr`, `Algebra.projectiveTraceForm_bijective_congr`: invariance of `Algebra.projectiveTraceForm` and its nondegeneracy properties under `AlgEquiv`.
- `Algebra.projectiveTrace_pi`, `Algebra.projectiveTraceForm_pi_apply`, `Algebra.projectiveTraceForm_pi_separatingLeft_iff`, `Algebra.projectiveTraceForm_pi_nondegenerate_iff`, `Algebra.projectiveTraceForm_pi_bijective_iff`, `Algebra.projectiveTraceForm_prod_apply`, `Algebra.projectiveTraceForm_prod_separatingLeft_iff`, `Algebra.projectiveTraceForm_prod_nondegenerate_iff`, `Algebra.projectiveTraceForm_prod_bijective_iff`: finite and binary product decompositions for projective algebra traces and trace pairings.
- `LinearMap.projectiveTrace_restrictScalars`, `Algebra.projectiveTrace_algebraMap_mul`, `Algebra.projectiveTrace_projectiveTrace`, `Algebra.projectiveTrace_comp_projectiveTrace`, `Algebra.projectiveTrace_projectiveTraceForm`, `Algebra.projectiveTraceForm_algebraMap_left`, `Algebra.projectiveTraceForm_algebraMap_right`: scalar-tower transitivity and metric adjointness of projective module and algebra traces.
- `Algebra.isNilpotent_projectiveTrace_of_isNilpotent`, `Algebra.isReduced_of_projectiveTraceForm_separatingLeft`, `Algebra.isReduced_of_projectiveTraceForm_nondegenerate`, `Algebra.isReduced_of_projectiveTraceForm_bijective`: nilpotence preservation and reducedness descent for finitely generated projective algebras over commutative rings.
- `Algebra.instModuleFiniteQuotientMap`, `Algebra.instModuleProjectiveQuotientMap`, `Algebra.projectiveTrace_quotient_map_mk`, `Algebra.projectiveTrace_mem_of_mem_map`, `Algebra.projectiveTrace_mem_radical_of_pow_mem_map`: ideal-quotient compatibility and radical containment for `Algebra.projectiveTrace`.
- `DualNumber.instModuleFree`, `Algebra.instModuleProjectiveRatProdQuotient`, `Algebra.bijective_projectiveTraceForm_ratProd_quotient`, `Algebra.projectiveTrace_dualNumber`, `Algebra.projectiveTraceForm_dualNumber_apply`, `Algebra.projectiveTrace_dualNumber_rat`: non-free clopen quotient and ramified dual-number separation witnesses.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras Over Commutative Rings*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Orthogonal Idempotents, Modular Quasi-Idempotents, and Prime-Power Quotients

`PaperLib.RingTheory.Trace.Quotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Trace/Quotient.lean) · 42 public theorems · 3 definitions · 896 lines

Building on the projective algebra trace (`TauCeti.RingTheory.Trace.Projective`), the adapted idempotent basis (`TauCeti.RingTheory.Trace.LeftMulMatrix`), the ideal-quotient trace (`TauCeti.RingTheory.Trace.Quotient`), the prime-power quotient trace (`TauCeti.RingTheory.Trace.QuotientPow`), and the trace radical (`TauCeti.RingTheory.TraceFunctional.Radical`), this module establishes three local-global trace mechanisms:

1. **Idempotent splittings (`\label{prop:trace_idempotent_decomposition}`)**: for an idempotent `e` of a finite projective `R`-algebra `B`, both quotients `B ⧸ Ideal.span {1 - e}` and `B ⧸ Ideal.span {e}` are finite projective over `R`, `Algebra.projectiveTrace` splits additively across `B ≃ₐ[R] B ⧸ (1 - e) × B ⧸ (e)` and restricts on `e B` and `(1 - e) B` to the respective quotient traces, and for finite bases `b₁`, `b₂` of the two quotients, `Algebra.idempotentBasis` has block-diagonal `Algebra.traceMatrix` and multiplicative `Algebra.discr`.
2. **Modular quasi-idempotents (`\label{prop:trace_modular_quasi_idempotent}`)**: for a finite free `R`-algebra `S` and ideal `I ⊆ R`, `Algebra.traceForm`, `Algebra.traceMatrix`, and `Algebra.discr` commute with reduction modulo `I`, congruent elements have congruent traces, and any modular quasi-idempotent `w ∈ S` projecting modulo `I S` onto an `(R ⧸ I)`-free summand with basis `(b j)` satisfies `Tr_{S/R}(w * x) ≡ ∑ j, a j j (mod I)` and `Tr_{S/R}(w) ≡ |ι| (mod I)`.
3. **Prime-power quotient dichotomy (`\label{thm:trace_quotient_pow_dichotomy}`)**: for a nonzero maximal ideal `P` of a Dedekind domain `B` module-finite over `A` and a maximal ideal `p ⊆ A` with compatible `(A ⧸ p)`-algebra structures on `B ⧸ P` and `B ⧸ P ^ n`, the trace form scales by `n`, `Tr(1) = (n * finrank (A ⧸ p) (B ⧸ P)) • 1`, the trace is nonzero (equivalently surjective) iff `(B ⧸ P) / (A ⧸ p)` is separable and `(n : A ⧸ p) ≠ 0`, the trace radical equals `P ⧸ P ^ n` in the tame separable case and `⊤` otherwise, and for `n ≠ 0` the trace form is nondegenerate iff `(B ⧸ P) / (A ⧸ p)` is separable and `n = 1`, illustrated by `[Nontrivial]` tame (`ZMod 3`) and wild (`ZMod 2`) degree-`2` ramified polynomial Dedekind domain witnesses.

**Main declarations**

- `IsIdempotentElem.finite_quotient_span`, `IsIdempotentElem.finite_quotient_span_one_sub`, `IsIdempotentElem.projective_quotient_span`, `IsIdempotentElem.projective_quotient_span_one_sub`: finiteness and projectivity over `R` of `B ⧸ Ideal.span {e}` and `B ⧸ Ideal.span {1 - e}`.
- `Algebra.projectiveTrace_eq_add_of_isIdempotentElem`, `Algebra.projectiveTrace_mul_of_isIdempotentElem`, `Algebra.projectiveTrace_one_sub_mul_of_isIdempotentElem`, `Algebra.projectiveTrace_of_isIdempotentElem`, `Algebra.projectiveTrace_one_sub_of_isIdempotentElem`: additive splitting and factor projection formulas for `Algebra.projectiveTrace`.
- `Algebra.trace_eq_add_of_isIdempotentElem`, `Algebra.trace_mul_of_isIdempotentElem`, `Algebra.trace_one_sub_mul_of_isIdempotentElem`, `Algebra.traceMatrix_idempotentBasis`, `Algebra.discr_idempotentBasis`: basis-trace splitting, block-diagonal trace Gram matrix, and multiplicative discriminant on `Algebra.idempotentBasis`.
- `Algebra.traceForm_quotient_map_mk`, `Algebra.trace_sub_mem_of_sub_mem_map`, `Algebra.traceMatrix_quotient_map_mk`, `Algebra.discr_quotient_map_mk`, `Algebra.trace_mul_sub_sum_mem_of_forall_mul_sub_sum_mem`, `Algebra.trace_sub_natCast_card_mem_of_forall_mul_sub_sum_mem`, `Algebra.trace_algebraMap_mul_sub_card_mul_mem_of_forall_mul_sub_sum_mem`: reduction of trace pairings, Gram matrices, and discriminants modulo `I`, and trace congruences for rank-`d` modular quasi-idempotents.
- `Algebra.traceForm_quotient_pow_mk`, `Algebra.trace_quotient_pow_one`, `Algebra.trace_quotient_pow_ne_zero_iff`, `Algebra.trace_quotient_pow_eq_zero_iff`, `Algebra.trace_quotient_pow_surjective_iff`, `Algebra.mem_traceRadical_quotient_pow_mk_iff`, `Algebra.traceRadical_quotient_pow_eq_map`, `Algebra.traceRadical_quotient_pow_eq_top`, `Algebra.traceForm_quotient_pow_nondegenerate_iff`: prime-power quotient trace form, nonvanishing dichotomy, and trace radical characterization.
- `Polynomial.expandTwoSubring`, `Polynomial.expandTwoGen`, `Polynomial.expandTwoMaxIdeal`, `Algebra.tame_witness_quotient_pow_zmod_three`, `Algebra.wild_witness_quotient_pow_zmod_two`: ramified polynomial Dedekind domain witnesses separating tame and wild prime-power quotients.

**Sources**: Serre 1968, *Corps locaux*; [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras Over Commutative Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


