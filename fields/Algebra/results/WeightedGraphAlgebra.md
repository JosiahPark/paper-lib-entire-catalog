# Weighted Graph Algebra

Area `PaperLib.Algebra.WeightedGraphAlgebra` of DeepMind's PaperLib: 12 modules, 580 public theorems, 195 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 108 | Weighted Leavitt Path Algebras and Row-Finite Graph Algebras |
| `IdealLattice` | 29 | Ideal Lattice Distributivity and Commutativity for Leavitt Path Algebras |
| `NoExitCycle` | 11 | No-Exit Cycle Ideals, Reduction Theorem, Matrix–Laurent Decomposition, and Idempotent-Free Ideals |
| `NoExitCycle/ArbitraryReduction` | 8 | Unconditional Reduction Theorem for Leavitt Path Algebras of Arbitrary Quivers |
| `NoExitCycle/Basic` | 83 | No-Exit Cycles, Cycle Classes, and Real/Ghost Path Calculus |
| `NoExitCycle/MatrixDecomp` | 36 | Matrix–Laurent Decomposition of the No-Exit Cycle Ideal |
| `NoExitCycle/Reduction` | 24 | Reduction Theorem and Hereditary-Saturated Quotients of Leavitt Path Algebras |
| `NormalForm` | 21 | Protected-Boundary Ideals, Occurrence Counts, and Complete Subgraph Embeddings |
| `NormalForm/Basis` | 9 | Hazrat–Preusser Normal-Form Basis Theorem for Weighted Leavitt Path Algebras |
| `NormalForm/Defs` | 124 | Normal-Form Combinatorics for Weighted Leavitt Path Algebras |
| `SinkIdealDecomp` | 55 | Matrix Decomposition of the Sink Ideal and Disjointness from No-Exit Cycles |
| `Unital` | 72 | Finite-Vertex Unital Structure, Vertex Corner Algebras, and No-Exit Cycle Laurent Isomorphism |

### Weighted Leavitt Path Algebras and Row-Finite Graph Algebras

`PaperLib.Algebra.WeightedGraphAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/WeightedGraphAlgebra/Basic.lean) · 108 public theorems · 59 definitions · 1,472 lines

Flags: 3 formalization caveats

Foundational theory of weighted quivers, universal weighted Leavitt path algebras `Quiver.WeightedLeavittPathAlgebra k V w`, and row-finite unweighted Leavitt path algebras `Quiver.RowFiniteLeavittPathAlgebra k V` over arbitrary quivers `V` and commutative rings `k`.

**Main declarations**

- Weighted quivers: `Quiver.unitWeight`, `Quiver.vertexWeight`, `Quiver.IsUnweightedArrow`, `Quiver.IsWeightedArrow`.
- Weighted algebras: `Quiver.WeightedGen`, `Quiver.WeightedFreeAlg`, `Quiver.weightedRawRelatorSet`, `Quiver.weightedRelatorSet`, `Quiver.weightedRelatorIdeal`, `Quiver.WeightedLeavittPathAlgebra` (`mk`, `vertex`, `arrow`, `ghost`, `arrowOrZero`, `ghostOrZero`, `lift`, `finsetVertexSum`, `invol`, `opNonUnitalAlgEquiv`, `weightedGenDeg`, `weightedGrading`).
- Unweighted algebras & models: `Quiver.UnweightedGen`, `Quiver.RowFiniteLeavittPathAlgebra` (`lift`, `finsetVertexSum`, `invol`, `unweightedGrading`), `Quiver.weightedUnitWeightEquiv`, `Quiver.WeightedLeavittPathAlgebra.edgelessPUnitEquiv`, `Quiver.WeightedRoseQuiver`, `Quiver.MixedTwoLoopVertex`, `Quiver.mixedTwoLoopWeight`.

**Literature-linked results**

- *theorem, close match* — Universal Cuntz–Krieger mapping property, `ℤ`-graded ring decomposition, involution and opposite-algebra isomorphisms, canonical isomorphism `weightedUnitWeightEquiv` recovering `RowFiniteLeavittPathAlgebra` at unit weight `w ≡ 1`, and weighted rose / two-loop witnesses. (108 declarations; Hazrat 2013; Hazrat 2016; Tomforde 2007; Abrams & Aranda Pino 2008)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Hazrat 2013](https://doi.org/10.1007/s11856-012-0138-5), *The graded structure of Leavitt path algebras*; [Hazrat 2016](https://doi.org/10.1017/cbo9781316717134), *Graded Rings and Graded Grothendieck Groups*; [Tomforde 2007](https://doi.org/10.1016/j.jalgebra.2007.01.031), *Uniqueness theorems and ideal structure for Leavitt path algebras*; [Abrams & Aranda Pino 2008](https://openalex.org/W2293448812), *The Leavitt path algebras of arbitrary graphs*


### Ideal Lattice Distributivity and Commutativity for Leavitt Path Algebras

`PaperLib.Algebra.WeightedGraphAlgebra.IdealLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/WeightedGraphAlgebra/IdealLattice.lean) · 29 public theorems · 4 definitions · 1,341 lines

This module proves Rangaswamy (2017) Theorems 3.4 and 4.3 for row-finite unweighted Leavitt path algebras `Quiver.RowFiniteLeavittPathAlgebra K V` over a field `K`:

1. **Ideal lattice distributivity for PIDs and Laurent polynomials**: Every principal ideal domain has a distributive ideal lattice (`isDistribLattice_ideal_of_isPrincipalIdealRing`), and `LaurentPolynomial K` is a PID (`isPrincipalIdealRing_laurentPolynomial`), yielding `isDistribLattice_ideal_laurentPolynomial`.
2. **Vertex traces (`vertexTrace`, `vertexTraceHS`)**: Every two-sided ideal `I` of `RowFiniteLeavittPathAlgebra k V` over a commutative ring `k` has a hereditary saturated vertex trace `vertexTrace I = {u : V | vertex u ∈ I}` satisfying `vertexIdeal k (vertexTrace I) ≤ I`, `vertexTrace (I ⊓ J) = vertexTrace I ∩ vertexTrace J`, `vertexIdeal k (vertexTrace I ∩ vertexTrace J) ≤ I * J`, and the vertex-trace distributive law `vertexTrace (I ⊓ (J ⊔ L)) = vertexTrace ((I ⊓ J) ⊔ (I ⊓ L))`.
3. **Vertex-free ideals lie in `noExitCycleIdeal`**: Over a field `K` and row-finite quiver `V`, any two-sided ideal containing no vertices lies in `noExitCycleIdeal K V` (`le_noExitCycleIdeal_of_forall_vertex_notMem`); consequently the image of any ideal `I` under `hereditaryQuotientHom K (vertexTraceHS I)` lies in `noExitCycleIdeal`.
4. **Cycle ideals and Laurent matrix-entry extraction**: For each no-exit cycle class `γ : NoExitCycleClass V`, `cycleIdeal I γ : Ideal (LaurentPolynomial K)` records all Laurent polynomials `f` with `evalLaurent γ f ∈ I`. When `γ.baseVertex ∉ vertexTrace I`, every matrix entry of `noExitCycleRep K γ x` for `x ∈ I` lies in `cycleIdeal I γ`.
5. **Main theorems (Rangaswamy 2017, Theorems 3.4 & 4.3)**:
- `Quiver.RowFiniteLeavittPathAlgebra.twoSidedIdeal_mul_comm`: `I * J = J * I` for all two-sided ideals `I, J` of `RowFiniteLeavittPathAlgebra K V`.
- `Quiver.RowFiniteLeavittPathAlgebra.isDistribLattice_twoSidedIdeal`: `IsDistribLattice (TwoSidedIdeal (RowFiniteLeavittPathAlgebra K V))`.
6. **Concrete `[Nontrivial]` witnesses**: Explicit instantiations on `WeightedRoseQuiver 1` and `DisjointTwoLoopsQuiver` over `ℚ`.

**Main declarations**

- `isDistribLattice_ideal_of_isPrincipalIdealRing`, `isPrincipalIdealRing_laurentPolynomial`, `isDistribLattice_ideal_laurentPolynomial`.
- `Quiver.RowFiniteLeavittPathAlgebra.vertexTrace`, `Quiver.RowFiniteLeavittPathAlgebra.vertexTraceHS`, `Quiver.RowFiniteLeavittPathAlgebra.vertexIdeal_vertexTrace_le`, `Quiver.RowFiniteLeavittPathAlgebra.vertexTrace_inf`, `Quiver.RowFiniteLeavittPathAlgebra.vertexIdeal_inter_le_mul`, `Quiver.RowFiniteLeavittPathAlgebra.vertexTrace_inf_sup`.
- `Quiver.RowFiniteLeavittPathAlgebra.le_noExitCycleIdeal_of_forall_vertex_notMem`, `Quiver.RowFiniteLeavittPathAlgebra.ker_hereditaryQuotientHom`, `Quiver.RowFiniteLeavittPathAlgebra.map_hereditaryQuotientHom_vertexTraceHS_le_noExitCycleIdeal`.
- `Quiver.RowFiniteLeavittPathAlgebra.cycleIdeal`, `Quiver.RowFiniteLeavittPathAlgebra.noExitCycleRep_smul_laurent`, `Quiver.RowFiniteLeavittPathAlgebra.noExitCycleRep_mul_entry`, `Quiver.RowFiniteLeavittPathAlgebra.evalLaurent_entry_mem_of_matrixHom_mem`, `Quiver.RowFiniteLeavittPathAlgebra.noExitCycleRep_entry_mem_cycleIdeal`.
- `Quiver.RowFiniteLeavittPathAlgebra.twoSidedIdeal_mul_comm`, `Quiver.RowFiniteLeavittPathAlgebra.isDistribLattice_twoSidedIdeal`.

**Literature-linked results**

- *theorem, close match* — Ideal-lattice distributivity of PIDs and `LaurentPolynomial K`, hereditary-saturated closure and distributivity of `vertexTrace`, containment of vertex-free ideals in `noExitCycleIdeal`, and distributivity and ideal-product commutativity (`I * J = J * I`) for `RowFiniteLeavittPathAlgebra K V`. (29 declarations; Abrams, Ara & Siles Molina 2017; Tomforde 2007; Hazrat 2016)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*; [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Tomforde 2007](https://doi.org/10.1016/j.jalgebra.2007.01.031), *Uniqueness theorems and ideal structure for Leavitt path algebras*; [Hazrat 2016](https://doi.org/10.1017/cbo9781316717134), *Graded Rings and Graded Grothendieck Groups*


### No-Exit Cycle Ideals, Reduction Theorem, Matrix–Laurent Decomposition, and Idempotent-Free Ideals

`PaperLib.Algebra.WeightedGraphAlgebra.NoExitCycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/WeightedGraphAlgebra/NoExitCycle.lean) · 11 public theorems · 1 definitions · 427 lines

Umbrella module assembling the structure theory of the no-exit cycle ideal `noExitCycleIdeal k V` ($I(P_c(V))$) in a row-finite unweighted Leavitt path algebra `Quiver.RowFiniteLeavittPathAlgebra`:

- `PaperLib.Algebra.WeightedGraphAlgebra.NoExitCycle.Basic`: no-exit cycles, cycle classes `NoExitCycleClass V`, target paths `NoExitTargetPath γ`, real/ghost path evaluation, real-ghost monomial spanning, vertex nonvanishing, and `noExitCycleIdeal`.
- `PaperLib.Algebra.WeightedGraphAlgebra.NoExitCycle.Reduction`: Abrams–Ara–Siles Molina Theorem 2.2.11 (`reduction_theorem`), hereditary-saturated closure, complement subquiver `HereditaryCompl`, and quotient homomorphism `hereditaryQuotientHom` with exact kernel.
- `PaperLib.Algebra.WeightedGraphAlgebra.NoExitCycle.MatrixDecomp`: Abrams–Ara–Siles Molina Theorem 2.7.3 (`noExitCycleMatrixHom`, `noExitCycleRep`, `noExitCycleMatrixHom_injective`, `range_noExitCycleMatrixHom`, `noExitCycleSubalgebra`, `noExitCycleMatrixEquiv`).
- **This module**: Abrams–Ara–Siles Molina Proposition 2.7.9 (`le_noExitCycleIdeal_of_no_nonzero_idempotent`) and concrete non-vacuity / separation witnesses on `WeightedRoseQuiver 1`, `DisjointTwoLoopsQuiver`, `CompleteTwoQuiver`, and `AcyclicTwoQuiver`.

**Main declarations**

- `Quiver.RowFiniteLeavittPathAlgebra.exists_ghostPath_mul_eq_zero_of_mem_noExitCycleIdeal`
- `Quiver.RowFiniteLeavittPathAlgebra.le_noExitCycleIdeal_of_no_nonzero_idempotent`
- `Quiver.AcyclicTwoQuiver`, `Quiver.isNoExitCycle_weightedRoseOne_loop`, `Quiver.noExitCycleVertices_weightedRoseOne`, `Quiver.RowFiniteLeavittPathAlgebra.noExitCycleIdeal_weightedRoseOne`, `Quiver.nontrivial_noExitCycleClass_disjointTwoLoops`, `Quiver.noExitCycleVertices_completeTwo`, `Quiver.noExitCycleVertices_acyclicTwo`, `Quiver.RowFiniteLeavittPathAlgebra.eq_bot_of_no_nonzero_idempotent_acyclicTwo`.

**Literature-linked results**

- *theorem, exact match* — Characterization of idempotent-free ideals in row-finite Leavitt path algebras (`le_noExitCycleIdeal_of_no_nonzero_idempotent`, Abrams–Ara–Siles Molina Proposition 2.7.9) together with separation witnesses on rose, disjoint-two-loop, complete-two, and acyclic quivers. (11 declarations; Abrams, Ara & Siles Molina 2017; Tomforde 2007; Abrams & Aranda Pino 2008)

**Sources**: [Hazrat 2016](https://doi.org/10.1017/cbo9781316717134), *Graded Rings and Graded Grothendieck Groups*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Tomforde 2007](https://doi.org/10.1016/j.jalgebra.2007.01.031), *Uniqueness theorems and ideal structure for Leavitt path algebras*; [Abrams & Aranda Pino 2008](https://openalex.org/W2293448812), *The Leavitt path algebras of arbitrary graphs*


### Unconditional Reduction Theorem for Leavitt Path Algebras of Arbitrary Quivers

`PaperLib.Algebra.WeightedGraphAlgebra.NoExitCycle.ArbitraryReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/WeightedGraphAlgebra/NoExitCycle/ArbitraryReduction.lean) · 8 public theorems · 1 definitions · 829 lines

This module proves the unconditional Reduction Theorem for unweighted Leavitt path algebras `Quiver.RowFiniteLeavittPathAlgebra K V` over an arbitrary field `K` and an arbitrary quiver `V` (allowing both infinitely many vertices and infinite-emitter vertices), under standard Lean axioms, together with homomorphic injectivity criteria and concrete infinite-emitter witnesses:

1. **Unconditional Reduction Theorem (`namespace Quiver.RowFiniteLeavittPathAlgebra`)**: `reduction_theorem_arbitrary` — for every nonzero `x : RowFiniteLeavittPathAlgebra K V`, there exist `a, b : RowFiniteLeavittPathAlgebra K V` such that `a * x * b` is either a vertex idempotent `vertex v` or a polynomial with nonzero constant term in a cycle without exits based at `v`. At an infinite emitter `u`, right multiplication by an outgoing arrow outside the finite first-arrow ghost support reduces ghost degree, while vanishing against such an arrow forces the ghost-free component to vanish and exposes a ghost-cancelling arrow inside the finite support.
2. **Injectivity criteria for non-unital algebra homomorphisms**: `injective_of_vertex_and_noExitCycle_ne_zero` and `injective_of_everyCycleHasExit`, establishing injectivity of `φ : RowFiniteLeavittPathAlgebra K V →ₙₐ[K] A` from nonvanishing on vertices and no-exit cycle polynomials (and unconditionally from vertex nonvanishing when every cycle has an exit).
3. **Infinite-emitter witnesses (`Quiver.InfiniteEmitterTwoQuiver`)**: `not_isRowFinite_infiniteEmitterTwoQuiver`, `everyCycleHasExit_infiniteEmitterTwoQuiver`, `infiniteEmitterTwoQuiver_defect_reduction`, `infiniteEmitterTwoQuiver_defect_ne_zero`, and `exists_vertex_reduction_infiniteEmitterTwo`, exhibiting the nonzero projection defect `vertex false - arrow 0 * ghost 0` at an infinite emitter and its explicit reduction to the sink idempotent `vertex true`.

**Main declarations**

- `Quiver.RowFiniteLeavittPathAlgebra.reduction_theorem_arbitrary`.
- `Quiver.RowFiniteLeavittPathAlgebra.injective_of_vertex_and_noExitCycle_ne_zero`, `Quiver.RowFiniteLeavittPathAlgebra.injective_of_everyCycleHasExit`.
- `Quiver.RowFiniteLeavittPathAlgebra.not_isRowFinite_infiniteEmitterTwoQuiver`, `Quiver.RowFiniteLeavittPathAlgebra.everyCycleHasExit_infiniteEmitterTwoQuiver`, `Quiver.RowFiniteLeavittPathAlgebra.infiniteEmitterTwoQuiver_defect_reduction`, `Quiver.RowFiniteLeavittPathAlgebra.infiniteEmitterTwoQuiver_defect_ne_zero`, `Quiver.RowFiniteLeavittPathAlgebra.exists_vertex_reduction_infiniteEmitterTwo`.

**Literature-linked results**

- *theorem, exact match* — Unconditional Reduction Theorem (`reduction_theorem_arbitrary`) for unweighted Leavitt path algebras over arbitrary quivers (allowing infinite vertex sets and infinite emitters), Cuntz–Krieger/graded-style homomorphism injectivity criteria, and infinite-emitter defect witnesses. (8 declarations; Abrams & Aranda Pino 2008; Abrams, Ara & Siles Molina 2017; Tomforde 2007; Clark, Farthing, Sims & Tomforde 2014)

**Sources**: [Hazrat 2016](https://doi.org/10.1017/cbo9781316717134), *Graded Rings and Graded Grothendieck Groups*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Abrams & Aranda Pino 2008](https://openalex.org/W2293448812), *The Leavitt path algebras of arbitrary graphs*; [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Tomforde 2007](https://doi.org/10.1016/j.jalgebra.2007.01.031), *Uniqueness theorems and ideal structure for Leavitt path algebras*; [Clark, Farthing, Sims & Tomforde 2014](https://doi.org/10.1007/s00233-014-9594-z), *A groupoid generalisation of Leavitt path algebras*


### No-Exit Cycles, Cycle Classes, and Real/Ghost Path Calculus

`PaperLib.Algebra.WeightedGraphAlgebra.NoExitCycle.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/WeightedGraphAlgebra/NoExitCycle/Basic.lean) · 83 public theorems · 24 definitions · 1,161 lines

Foundational combinatorics of cycles without exits on an arbitrary quiver `V` together with real/ghost path evaluation, prefix-cancellation laws, monomial spanning, vertex nonvanishing, and the no-exit cycle ideal `Quiver.RowFiniteLeavittPathAlgebra.noExitCycleIdeal` in `Quiver.RowFiniteLeavittPathAlgebra k V`:

1. **No-exit cycles, cycle classes, and target paths (`namespace Quiver`)**: `Quiver.Path.cyclePowNat`, `Quiver.Path.IsNoExitCycle`, `Quiver.noExitCycleVertices`, `Quiver.noExitCycleSetoid`, `Quiver.NoExitCycleClass`, `Quiver.NoExitCycleClass.baseVertex`, `Quiver.NoExitCycleClass.baseCycle`, and `Quiver.NoExitTargetPath`.
2. **Real/ghost path evaluation, monomial spanning, nonvanishing, and `noExitCycleIdeal`**: `Quiver.RowFiniteLeavittPathAlgebra.realPath`, `ghostPath`, prefix trichotomy and cancellation, `span_realGhostMonomialSet_eq_top`, `smul_mem_twoSidedIdeal`, `vertex_ne_zero`, and `noExitCycleIdeal`.

**Main declarations**

- `Quiver.Path.cyclePowNat`, `Quiver.Path.IsNoExitCycle`, `Quiver.noExitCycleVertices`, `Quiver.noExitCycleSetoid`, `Quiver.NoExitCycleClass`, `Quiver.NoExitCycleClass.baseVertex`, `Quiver.NoExitCycleClass.baseCycle`, `Quiver.NoExitTargetPath`.
- `Quiver.RowFiniteLeavittPathAlgebra.realPath`, `Quiver.RowFiniteLeavittPathAlgebra.ghostPath`, `Quiver.RowFiniteLeavittPathAlgebra.ghostPath_mul_realPath_trichotomy`, `Quiver.RowFiniteLeavittPathAlgebra.span_realGhostMonomialSet_eq_top`, `Quiver.RowFiniteLeavittPathAlgebra.vertex_ne_zero`, `Quiver.RowFiniteLeavittPathAlgebra.noExitCycleIdeal`.

**Literature-linked results**

- *theorem, exact match* — Ghost-times-real path prefix trichotomy (`p* q = r`, `q*`, or `0`), linear spanning by real-ghost monomials `p q*`, vertex nonvanishing over nontrivial commutative rings, and basic ideal properties of `noExitCycleIdeal`. (83 declarations; Abrams, Ara & Siles Molina 2017; Tomforde 2007; Abrams & Aranda Pino 2008)

**Sources**: [Hazrat 2016](https://doi.org/10.1017/cbo9781316717134), *Graded Rings and Graded Grothendieck Groups*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Tomforde 2007](https://doi.org/10.1016/j.jalgebra.2007.01.031), *Uniqueness theorems and ideal structure for Leavitt path algebras*; [Abrams & Aranda Pino 2008](https://openalex.org/W2293448812), *The Leavitt path algebras of arbitrary graphs*


### Matrix–Laurent Decomposition of the No-Exit Cycle Ideal

`PaperLib.Algebra.WeightedGraphAlgebra.NoExitCycle.MatrixDecomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/WeightedGraphAlgebra/NoExitCycle/MatrixDecomp.lean) · 36 public theorems · 11 definitions · 1,339 lines

This module formalizes Abrams–Ara–Siles Molina, *Leavitt Path Algebras*, Theorem 2.7.3 for an arbitrary unweighted Leavitt path algebra `Quiver.RowFiniteLeavittPathAlgebra k V` over a commutative ring `k`:

1. **Integer cycle powers and Laurent evaluation**: `cyclePow γ : ℤ → RowFiniteLeavittPathAlgebra k V` and `evalLaurent γ : LaurentPolynomial k → RowFiniteLeavittPathAlgebra k V` evaluate Laurent polynomials along the canonical base cycle `γ.baseCycle` of each no-exit cycle class `γ`.
2. **Matrix–Laurent homomorphism**: `noExitCycleMatrixHom k V` maps `Matrix.DirectSumFinSupp (NoExitCycleClass V) NoExitTargetPath (fun _ ↦ LaurentPolynomial k)` into `RowFiniteLeavittPathAlgebra k V`.
3. **Explicit cycle-class representation and injectivity**: `noExitCycleRep k γ` constructs an explicit `k`-algebra representation on `NoExitTargetPath γ →₀ LaurentPolynomial k` whose action on `noExitCycleMatrixHom k V x` recovers the matrix entries `(x.component γ).entry p q`, proving `noExitCycleMatrixHom_injective` directly without Bergman normal forms.
4. **Exact range and non-unital algebra isomorphism**: `range_noExitCycleMatrixHom` identifies the image of `noExitCycleMatrixHom k V` with `noExitCycleIdeal k V`, bundled as `noExitCycleMatrixEquiv` onto `noExitCycleSubalgebra k V`.

**Main declarations**

- `Quiver.RowFiniteLeavittPathAlgebra.cyclePow`, `Quiver.RowFiniteLeavittPathAlgebra.evalLaurent`, `Quiver.RowFiniteLeavittPathAlgebra.evalMatrixComponent`, `Quiver.RowFiniteLeavittPathAlgebra.noExitCycleMatrixHom`, `Quiver.RowFiniteLeavittPathAlgebra.noExitCycleRep`, `Quiver.RowFiniteLeavittPathAlgebra.noExitCycleRep_matrixHom_apply`, `Quiver.RowFiniteLeavittPathAlgebra.noExitCycleMatrixHom_injective`, `Quiver.RowFiniteLeavittPathAlgebra.range_noExitCycleMatrixHom`, `Quiver.RowFiniteLeavittPathAlgebra.noExitCycleSubalgebra`, `Quiver.RowFiniteLeavittPathAlgebra.noExitCycleMatrixEquiv`.

**Literature-linked results**

- *theorem, exact match* — Abrams–Ara–Siles Molina Theorem 2.7.3 over arbitrary commutative rings: matrix-entry recovery via `noExitCycleRep`, injectivity and exact range `noExitCycleIdeal k V` of `noExitCycleMatrixHom`, decomposing `I(P_c(V)) ≃ bigoplus_γ M_{I(γ)}(k[x, x⁻¹])`. (36 declarations; Abrams, Ara & Siles Molina 2017; Tomforde 2007; Abrams & Aranda Pino 2008)

**Sources**: [Hazrat 2016](https://doi.org/10.1017/cbo9781316717134), *Graded Rings and Graded Grothendieck Groups*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Tomforde 2007](https://doi.org/10.1016/j.jalgebra.2007.01.031), *Uniqueness theorems and ideal structure for Leavitt path algebras*; [Abrams & Aranda Pino 2008](https://openalex.org/W2293448812), *The Leavitt path algebras of arbitrary graphs*


### Reduction Theorem and Hereditary-Saturated Quotients of Leavitt Path Algebras

`PaperLib.Algebra.WeightedGraphAlgebra.NoExitCycle.Reduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/WeightedGraphAlgebra/NoExitCycle/Reduction.lean) · 24 public theorems · 8 definitions · 1,062 lines

This module proves the Reduction Theorem for row-finite unweighted Leavitt path algebras over a field and develops hereditary-saturated closures, complement subquivers, and quotient homomorphisms modulo vertex-generated ideals:

1. **Reduction Theorem (`namespace Quiver.RowFiniteLeavittPathAlgebra`)**: `reduction_theorem` — for any nonzero `x : RowFiniteLeavittPathAlgebra K V` over a field `K` and row-finite quiver `V`, there exist `a, b` such that `a * x * b` is either a vertex idempotent `vertex v` or a polynomial in a no-exit cycle based at `v` with nonzero constant term.
2. **Hereditary-saturated closures and complement subquivers (`namespace Quiver`)**: `hereditarySaturatedClosure`, `HereditaryCompl`, `HereditaryCompl.incl`, `IsRowFinite.hereditaryCompl`, `isRegularVertex_hereditaryCompl_iff`, and `isSink_hereditaryCompl_iff`.
3. **Vertex-generated ideals and quotient homomorphisms**: `vertexIdeal`, `vertexIdeal_hereditarySaturatedClosure_eq`, `hereditaryQuotientHom`, `hereditaryQuotientHom_surjective`, and `hereditaryQuotientHom_eq_zero_iff`.

**Main declarations**

- `Quiver.RowFiniteLeavittPathAlgebra.reduction_theorem`.
- `Quiver.hereditarySaturatedClosure`, `Quiver.HereditaryCompl`, `Quiver.HereditaryCompl.incl`, `Quiver.IsRowFinite.hereditaryCompl`, `Quiver.isRegularVertex_hereditaryCompl_iff`, `Quiver.isSink_hereditaryCompl_iff`.
- `Quiver.RowFiniteLeavittPathAlgebra.vertexIdeal`, `Quiver.RowFiniteLeavittPathAlgebra.vertexIdeal_hereditarySaturatedClosure_eq`, `Quiver.RowFiniteLeavittPathAlgebra.hereditaryQuotientHom`, `Quiver.RowFiniteLeavittPathAlgebra.hereditaryQuotientHom_surjective`, `Quiver.RowFiniteLeavittPathAlgebra.hereditaryQuotientHom_eq_zero_iff`.

**Literature-linked results**

- *theorem, exact match* — Row-finite Reduction Theorem (`a * x * b` reduces to `vertex v` or a polynomial with nonzero constant term in a no-exit cycle), preservation of row-finiteness/sinks/regular vertices on `HereditaryCompl`, and surjectivity + exact kernel `vertexIdeal K H` of `hereditaryQuotientHom`. (24 declarations; Abrams, Ara & Siles Molina 2017; Tomforde 2007; Abrams & Aranda Pino 2008)

**Sources**: [Hazrat 2016](https://doi.org/10.1017/cbo9781316717134), *Graded Rings and Graded Grothendieck Groups*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Tomforde 2007](https://doi.org/10.1016/j.jalgebra.2007.01.031), *Uniqueness theorems and ideal structure for Leavitt path algebras*; [Abrams & Aranda Pino 2008](https://openalex.org/W2293448812), *The Leavitt path algebras of arbitrary graphs*


### Protected-Boundary Ideals, Occurrence Counts, and Complete Subgraph Embeddings

`PaperLib.Algebra.WeightedGraphAlgebra.NormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/WeightedGraphAlgebra/NormalForm.lean) · 21 public theorems · 7 definitions · 905 lines

Downstream algebraic consequences of the Hazrat–Preusser normal-form basis theorem (`PaperLib.Algebra.WeightedGraphAlgebra.NormalForm.Basis`) for weighted Leavitt path algebras `Quiver.WeightedLeavittPathAlgebra k V w`:

1. **Protected-boundary nod-path theorems**:
- Sandwich concatenation `Quiver.NodPath.eval_mul_eval_mul_eval_of_protected`;
- Two-sided principal ideal characterization `Quiver.WeightedLeavittPathAlgebra.coe_twoSidedIdeal_span_singleton_nodPath`;
- Doubled-length lower bound `Quiver.NodPath.eval_mul_mul_eval_mem_span_length`;
- Non-overlapping occurrence count super-additivity `Quiver.NodPath.eval_mul_eval_mem_span_nonOverlappingCount`;
- Suffix-preserving left multiplication and left-ideal characterization `Quiver.NodPath.eval_mul_eval_of_leftProtected`, `Quiver.NodPath.suffixSpan`, `Quiver.NodPath.mul_mem_suffixSpan`, `Quiver.NodPath.suffixSpan_eq_leftIdeal`.
2. **Complete weighted subgraph monomorphism**: `Quiver.FullSubquiver.inclHom` and `Quiver.FullSubquiver.inclHom_injective`.
3. **Non-vacuity and separation witnesses**: concrete positive and negative witnesses on `WeightedRoseQuiver 2` with weight `2` over `ℤ`.

**Main declarations**

- Protected-boundary API: `Quiver.WeightedLeavittPathAlgebra.smul_mem_twoSidedIdeal`, `Quiver.NodPath.eval_mul_eval_mul_eval_of_protected`, `Quiver.WeightedLeavittPathAlgebra.coe_twoSidedIdeal_span_singleton_nodPath`, `Quiver.NodPath.eval_mul_mul_eval_mem_span_length`, `Quiver.NodPath.eval_mul_eval_mem_span_nonOverlappingCount`, `Quiver.NodPath.eval_mul_eval_of_leftProtected`, `Quiver.NodPath.suffixSpan`, `Quiver.NodPath.mul_mem_suffixSpan`, `Quiver.NodPath.suffixSpan_eq_leftIdeal`.
- Complete subquivers: `Quiver.FullSubquiver.inclHom`, `Quiver.FullSubquiver.inclHom_injective`.
- Witnesses: `Quiver.exists_isForbiddenPair_and_not_weightedRose2`, `Quiver.exists_protected_and_not_weightedRose2`, `Quiver.exists_nodPath_and_not_weightedRose2`, `Quiver.exists_isCompleteSubquiver_and_not`, `Quiver.nonOverlappingCount_witness`.

**Literature-linked results**

- *theorem, close match* — Protected-boundary nod-path multiplication, principal two-sided and left-ideal basis characterizations, non-overlapping occurrence-count super-additivity, injectivity of `FullSubquiver.inclHom` for complete weighted subquivers, and `WeightedRoseQuiver 2` witnesses. (21 declarations; Hazrat 2013; Hazrat 2016; Bergman 1978; Tomforde 2007)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*; [Hazrat 2013](https://doi.org/10.1007/s11856-012-0138-5), *The graded structure of Leavitt path algebras*; [Hazrat 2016](https://doi.org/10.1017/cbo9781316717134), *Graded Rings and Graded Grothendieck Groups*; [Bergman 1978](https://doi.org/10.1016/0001-8708(78)90010-5), *The diamond lemma for ring theory*; [Tomforde 2007](https://doi.org/10.1016/j.jalgebra.2007.01.031), *Uniqueness theorems and ideal structure for Leavitt path algebras*


### Hazrat–Preusser Normal-Form Basis Theorem for Weighted Leavitt Path Algebras

`PaperLib.Algebra.WeightedGraphAlgebra.NormalForm.Basis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/WeightedGraphAlgebra/NormalForm/Basis.lean) · 9 public theorems · 10 definitions · 1,390 lines

Constructs the faithful left-regular representation of `Quiver.WeightedLeavittPathAlgebra k V w` on the free `k`-module `NodPath V w spec →₀ k` over an arbitrary commutative ring `k` and arbitrary quiver `V`, and deduces the Hazrat–Preusser normal-form basis theorem in Lean with standard axioms.

**Main declarations**

- `Quiver.WeightedLeavittPathAlgebra.leftRegularRep`: faithful left-regular representation `WeightedLeavittPathAlgebra k V w →ₙₐ[k] Module.End k (NodPath V w spec →₀ k)`.
- `Quiver.WeightedLeavittPathAlgebra.leftRegularRep_eval_single_vertex`: `leftRegularRep (p.val.eval k)` maps `Finsupp.single (NodPath.vertex p.val.tgt) 1` to `Finsupp.single p 1`.
- `Quiver.linearIndependent_eval_nodPath`, `Quiver.span_eval_nodPath_eq_top`.
- `Quiver.WeightedLeavittPathAlgebra.nodPathBasis`, `Quiver.WeightedLeavittPathAlgebra.nodPathBasis_apply`, `Quiver.WeightedLeavittPathAlgebra.nodPathBasis_repr_mul`.
- `Quiver.WeightedLeavittPathAlgebra.vertex_ne_zero`, `Quiver.WeightedLeavittPathAlgebra.instNontrivial`, `Quiver.NodPath.eval_ne_zero`.

**Literature-linked results**

- *theorem, close match* — Exact generator-relator verification of `leftRegularRep` over arbitrary commutative rings and quivers, linear independence and spanning of nod-path evaluations, and nonvanishing of all vertices and nod-paths. (9 declarations; Hazrat 2013; Hazrat 2016; Bergman 1978)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*; [Hazrat 2013](https://doi.org/10.1007/s11856-012-0138-5), *The graded structure of Leavitt path algebras*; [Hazrat 2016](https://doi.org/10.1017/cbo9781316717134), *Graded Rings and Graded Grothendieck Groups*; [Bergman 1978](https://doi.org/10.1016/0001-8708(78)90010-5), *The diamond lemma for ring theory*


### Normal-Form Combinatorics for Weighted Leavitt Path Algebras

`PaperLib.Algebra.WeightedGraphAlgebra.NormalForm.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/WeightedGraphAlgebra/NormalForm/Defs.lean) · 124 public theorems · 36 definitions · 1,196 lines

Combinatorial infrastructure supporting the Hazrat–Preusser normal-form basis theorem for weighted Leavitt path algebras `Quiver.WeightedLeavittPathAlgebra k V w`:

1. **Special edges**: `Quiver.defaultSpecialEdge` and `Quiver.defaultSpecialEdge_weight` selecting, at each regular vertex `u`, an outgoing arrow of maximal weight `vertexWeight w u`.
2. **Double-graph letters and d-paths**: `Quiver.DLetter` (real and ghost weighted arrows with `src`, `tgt`, `invol`, and `eval`) and `Quiver.DPath` (compatible chains of `DLetter`s, including length-`0` vertex paths, with `vertex`, `single`, `cons`, `comp`, `invol`, `length`, and `eval`).
3. **Forbidden pairs, protection, and nod-paths**: `Quiver.IsForbiddenPair`, `Quiver.IsLeftProtected`, `Quiver.IsRightProtected`, `Quiver.IsNodPath`, and `Quiver.NodPath`.
4. **Non-overlapping occurrence counts**: `Quiver.HasNonOverlappingCopies` and `Quiver.nonOverlappingCount` with exact greedy optimality, super-additivity, and boundary splitting lemmas.
5. **Complete induced subquivers**: `Quiver.FullSubquiver`, `Quiver.FullSubquiver.restrictWeight`, `Quiver.IsCompleteSubquiver`, and the outgoing-star bijection `FullSubquiver.starEquiv`.

**Main declarations**

- Special edges: `Quiver.defaultSpecialEdge`, `Quiver.defaultSpecialEdge_weight`.
- Letters and d-paths: `Quiver.DLetter` (`src`, `tgt`, `invol`, `eval`), `Quiver.IsLetterChain`, `Quiver.DPath` (`vertex`, `single`, `cons`, `comp`, `invol`, `length`, `eval`).
- Forbidden pairs & nod-paths: `Quiver.IsForbiddenPair`, `Quiver.IsLeftProtected`, `Quiver.IsRightProtected`, `Quiver.IsNodPath`, `Quiver.NodPath`.
- Occurrence counts: `Quiver.HasNonOverlappingCopies`, `Quiver.nonOverlappingCount`, `Quiver.le_nonOverlappingCount_iff`, `Quiver.nonOverlappingCount_add_le_append`.
- Complete subquivers: `Quiver.FullSubquiver`, `Quiver.FullSubquiver.restrictWeight`, `Quiver.IsCompleteSubquiver`, `Quiver.FullSubquiver.starEquiv`.

**Literature-linked results**

- *theorem, close match* — Concatenation and involution calculus of `DPath`, characterization of `IsNodPath` via absence of forbidden adjacent pairs, greedy optimality and boundary splitting of `nonOverlappingCount`, and outgoing-star preservation on complete induced subquivers. (124 declarations; Hazrat 2013; Hazrat 2016; Bergman 1978; Tomforde 2007)

**Sources**: [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*; [Hazrat 2013](https://doi.org/10.1007/s11856-012-0138-5), *The graded structure of Leavitt path algebras*; [Hazrat 2016](https://doi.org/10.1017/cbo9781316717134), *Graded Rings and Graded Grothendieck Groups*; [Bergman 1978](https://doi.org/10.1016/0001-8708(78)90010-5), *The diamond lemma for ring theory*; [Tomforde 2007](https://doi.org/10.1016/j.jalgebra.2007.01.031), *Uniqueness theorems and ideal structure for Leavitt path algebras*


### Matrix Decomposition of the Sink Ideal and Disjointness from No-Exit Cycles

`PaperLib.Algebra.WeightedGraphAlgebra.SinkIdealDecomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/WeightedGraphAlgebra/SinkIdealDecomp.lean) · 55 public theorems · 20 definitions · 1,446 lines

This module formalizes the matrix decomposition of the sink ideal `sinkIdeal k V` (Abrams–Ara–Siles Molina, *Leavitt Path Algebras*, Corollary 2.7.5(i) for sinks) and its orthogonal combination with the no-exit cycle ideal `noExitCycleIdeal k V` in an arbitrary unweighted Leavitt path algebra `Quiver.RowFiniteLeavittPathAlgebra k V` over any commutative ring `k`:

1. **Sink vertices and target paths (`namespace Quiver`)**: `sinkVertices`, `SinkVertex`, and `SinkTargetPath s` (directed paths ending at a sink `s.val`), with `sigmaEquivPath` identifying `SinkTargetPath s ≃ Σ u : V, Path u s.val` and automatic avoidance of `s.val` at all strictly earlier positions.
2. **Sink matrix decomposition (`sinkIdeal`, `sinkMatrixHom`, `sinkRep`, `sinkMatrixEquiv`)**: `sinkMatrixHom k V` embeds `Matrix.DirectSumFinSupp (SinkVertex V) SinkTargetPath (fun _ ↦ k)` injectively (via the explicit `k`-algebra representation `sinkRep k s` on `SinkTargetPath s →₀ k`) onto `sinkIdeal k V`, giving `sinkMatrixEquiv`.
3. **Orthogonality and combined decomposition with `noExitCycleIdeal`**: prefix trichotomy between sink-target paths and no-exit-cycle target paths yields `mul_eq_zero_of_mem_sinkIdeal_of_mem_noExitCycleIdeal`, `mul_eq_zero_of_mem_noExitCycleIdeal_of_mem_sinkIdeal`, `disjoint_sinkIdeal_noExitCycleIdeal`, `sinkIdeal_mul_noExitCycleIdeal_eq_bot`, `noExitCycleIdeal_mul_sinkIdeal_eq_bot`, and the combined isomorphism `sinkOrNoExitCycleMatrixEquiv` onto `sinkOrNoExitCycleSubalgebra k V`.
4. **Concrete witnesses**: explicit evaluations on `EdgelessPUnit`, `WeightedRoseQuiver 1`, and `InfiniteEmitterTwoQuiver`.

**Main declarations**

- `Quiver.sinkVertices`, `Quiver.SinkVertex`, `Quiver.SinkTargetPath`, `Quiver.SinkTargetPath.sigmaEquivPath`.
- `Quiver.RowFiniteLeavittPathAlgebra.sinkIdeal`, `Quiver.RowFiniteLeavittPathAlgebra.evalSinkComponent`, `Quiver.RowFiniteLeavittPathAlgebra.sinkMatrixHom`, `Quiver.RowFiniteLeavittPathAlgebra.sinkRep`, `Quiver.RowFiniteLeavittPathAlgebra.sinkRep_matrixHom_apply`, `Quiver.RowFiniteLeavittPathAlgebra.sinkMatrixHom_injective`, `Quiver.RowFiniteLeavittPathAlgebra.range_sinkMatrixHom`, `Quiver.RowFiniteLeavittPathAlgebra.sinkSubalgebra`, `Quiver.RowFiniteLeavittPathAlgebra.sinkMatrixEquiv`.
- `Quiver.RowFiniteLeavittPathAlgebra.mul_eq_zero_of_mem_sinkIdeal_of_mem_noExitCycleIdeal`, `Quiver.RowFiniteLeavittPathAlgebra.mul_eq_zero_of_mem_noExitCycleIdeal_of_mem_sinkIdeal`, `Quiver.RowFiniteLeavittPathAlgebra.disjoint_sinkIdeal_noExitCycleIdeal`, `Quiver.RowFiniteLeavittPathAlgebra.sinkIdeal_mul_noExitCycleIdeal_eq_bot`, `Quiver.RowFiniteLeavittPathAlgebra.noExitCycleIdeal_mul_sinkIdeal_eq_bot`, `Quiver.RowFiniteLeavittPathAlgebra.sinkOrNoExitCycleIdeal`, `Quiver.RowFiniteLeavittPathAlgebra.sinkOrNoExitCycleSubalgebra`, `Quiver.RowFiniteLeavittPathAlgebra.sinkOrNoExitCycleMatrixHom`, `Quiver.RowFiniteLeavittPathAlgebra.sinkOrNoExitCycleMatrixHom_injective`, `Quiver.RowFiniteLeavittPathAlgebra.range_sinkOrNoExitCycleMatrixHom`, `Quiver.RowFiniteLeavittPathAlgebra.sinkOrNoExitCycleMatrixEquiv`.
- `Quiver.RowFiniteLeavittPathAlgebra.sinkIdeal_edgelessPUnit`, `Quiver.RowFiniteLeavittPathAlgebra.sinkIdeal_weightedRoseOne`, `Quiver.RowFiniteLeavittPathAlgebra.witness_infiniteEmitterTwoQuiver`.

**Literature-linked results**

- *theorem, exact match* — Finitary matrix isomorphism `sinkIdeal k V ≃ bigoplus_s M_{I(s)}(k)` over arbitrary commutative rings, mutual annihilation `sinkIdeal * noExitCycleIdeal = ⊥`, and combined orthogonal decomposition of the sink-plus-no-exit-cycle ideal. (55 declarations; Abrams, Ara & Siles Molina 2017; Tomforde 2007; Abrams & Aranda Pino 2008)

**Sources**: [Hazrat 2016](https://doi.org/10.1017/cbo9781316717134), *Graded Rings and Graded Grothendieck Groups*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Tomforde 2007](https://doi.org/10.1016/j.jalgebra.2007.01.031), *Uniqueness theorems and ideal structure for Leavitt path algebras*; [Abrams & Aranda Pino 2008](https://openalex.org/W2293448812), *The Leavitt path algebras of arbitrary graphs*


### Finite-Vertex Unital Structure, Vertex Corner Algebras, and No-Exit Cycle Laurent Isomorphism

`PaperLib.Algebra.WeightedGraphAlgebra.Unital` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/WeightedGraphAlgebra/Unital.lean) · 72 public theorems · 14 definitions · 1,188 lines

This module develops the unital algebra structure on row-finite unweighted Leavitt path algebras over finite vertex sets, the unital vertex corner `k`-algebra `Corner k v` at an arbitrary vertex of a possibly infinite quiver, polynomial evaluation along positive-length closed paths, and the Laurent polynomial isomorphism for corners based on cycles without exits, working under standard Lean axioms over an arbitrary universe-polymorphic commutative ring `k` and quiver `V`:

1. **Path-power bridge and scalar nonvanishing**: equivalence between `Quiver.Path.cyclePowNat` and `Quiver.Path.loopPow`, homogeneous negative grading of ghost paths, and scalar torsion-freeness `r • vertex u = 0 ↔ r = 0` over every commutative ring `k`.
2. **Finite-vertex unital ring and `k`-algebra structure**: `One`, `Ring`, and `Algebra k` instances on `Quiver.RowFiniteLeavittPathAlgebra k V` when `[Finite V]`, extending the canonical `NonUnitalRing` and `Module k` instances without typeclass diamonds, together with unital homomorphism/equivalence upgrades (`upgradeToAlgHom`, `upgradeToAlgHomOfSum`, `upgradeToAlgEquiv`) and generator extensionality (`algHom_ext`).
3. **Vertex corner algebra and closed-path polynomial evaluation**: `Corner k v` ($v L_k(V) v$), corner compression `toCorner v`, closed-path corner elements `closedPathCorner k c`, and `evalClosedPath k c : Polynomial k →ₐ[k] Corner k v`, proved injective whenever `0 < c.length`.
4. **No-exit cycle corner Laurent isomorphism and unit classification**: integer real/ghost path powers `closedPathZPow k c : ℤ → Corner k v`, additivity `closedPathZPow_add` for cycles without exits, the `k`-algebra isomorphism `noExitCornerAlgEquiv k hc : LaurentPolynomial k ≃ₐ[k] Corner k v`, the monomial unit characterization `isUnit_corner_of_isNoExitCycle_iff` over commutative rings without zero divisors, and concrete witnesses on `WeightedRoseQuiver 1` and `WeightedRoseQuiver 2`.

**Main declarations**

- `Quiver.Path.cyclePowNat_eq_loopPow`
- `Quiver.RowFiniteLeavittPathAlgebra.smul_vertex_eq_zero_iff`, `Quiver.RowFiniteLeavittPathAlgebra.smul_realPath_eq_zero_iff`, `Quiver.RowFiniteLeavittPathAlgebra.smul_ghostPath_eq_zero_iff`, `Quiver.RowFiniteLeavittPathAlgebra.ghostPath_mem_unweightedGrading`
- `Quiver.RowFiniteLeavittPathAlgebra.instOne`, `Quiver.RowFiniteLeavittPathAlgebra.one_def`, `Quiver.RowFiniteLeavittPathAlgebra.one_eq_sum_vertex`, `Quiver.RowFiniteLeavittPathAlgebra.instRing`, `Quiver.RowFiniteLeavittPathAlgebra.instAlgebra`, `Quiver.RowFiniteLeavittPathAlgebra.algebraMap_def`, `Quiver.RowFiniteLeavittPathAlgebra.invol_one`, `Quiver.RowFiniteLeavittPathAlgebra.upgradeToAlgHom`, `Quiver.RowFiniteLeavittPathAlgebra.upgradeToAlgHomOfSum`, `Quiver.RowFiniteLeavittPathAlgebra.upgradeToAlgEquiv`, `Quiver.RowFiniteLeavittPathAlgebra.algHom_ext`
- `Quiver.RowFiniteLeavittPathAlgebra.Corner`, `Quiver.RowFiniteLeavittPathAlgebra.toCorner`, `Quiver.RowFiniteLeavittPathAlgebra.closedPathCorner`, `Quiver.RowFiniteLeavittPathAlgebra.evalClosedPath`, `Quiver.RowFiniteLeavittPathAlgebra.coe_evalClosedPath_eq_sum`, `Quiver.RowFiniteLeavittPathAlgebra.evalClosedPath_injective`
- `Quiver.RowFiniteLeavittPathAlgebra.closedPathZPow`, `Quiver.RowFiniteLeavittPathAlgebra.closedPathZPow_add`, `Quiver.RowFiniteLeavittPathAlgebra.noExitCornerAlgEquiv`, `Quiver.RowFiniteLeavittPathAlgebra.isUnit_corner_of_isNoExitCycle_iff`, `Quiver.RowFiniteLeavittPathAlgebra.cornerAlgEquivOfUnique`, `Quiver.RowFiniteLeavittPathAlgebra.weightedRoseOneAlgEquiv`, `Quiver.RowFiniteLeavittPathAlgebra.not_isUnit_closedPathCorner_weightedRoseTwo`

**Literature-linked results**

- *theorem, exact match* — Scalar torsion-freeness `r • vertex u = 0 ↔ r = 0` over arbitrary commutative rings, diamond-free unital ring upgrade for `[Finite V]`, injectivity of `k[X] →ₐ[k] Corner k v` along any positive-length closed path, and corner isomorphism `Corner k v ≃ₐ[k] LaurentPolynomial k` at any no-exit cycle base. (72 declarations; Abrams, Ara & Siles Molina 2017; Tomforde 2007; Abrams & Aranda Pino 2008; Clark, Farthing, Sims & Tomforde 2014)

**Sources**: [Hazrat 2016](https://doi.org/10.1017/cbo9781316717134), *Graded Rings and Graded Grothendieck Groups*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Abrams, Ara & Siles Molina 2017](https://doi.org/10.1007/978-1-4471-7344-1), *Leavitt Path Algebras*; [Tomforde 2007](https://doi.org/10.1016/j.jalgebra.2007.01.031), *Uniqueness theorems and ideal structure for Leavitt path algebras*; [Abrams & Aranda Pino 2008](https://openalex.org/W2293448812), *The Leavitt path algebras of arbitrary graphs*; [Clark, Farthing, Sims & Tomforde 2014](https://doi.org/10.1007/s00233-014-9594-z), *A groupoid generalisation of Leavitt path algebras*


