# Arithmetic Hyperbolic

Area `PaperLib.NumberTheory.ArithmeticHyperbolic` of DeepMind's PaperLib: 8 modules, 252 public theorems, 119 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArithmeticMargulis` | 61 | Arithmetic Closed Hyperbolic Manifolds, Pell Circle Witnesses, and the Short Geodesic Conjecture |
| `InvariantTraceField` | 34 | Invariant Trace Field and Complex Adjoint Trace Field in Dimension 3 |
| `MaximalRealCyclotomic` | 19 | Integral Power Bases of Maximal Real Prime Cyclotomic Fields |
| `OrthogonalArithmetic` | 28 | Concrete Borel--Margulis Arithmetic Subgroups of `O⁺(V)` |
| `QuaternionCongruence` | 54 | Quaternion Congruence Subgroups, Torsion-Freeness, Order Generation, and Local-Global Lattices |
| `QuaternionTrace` | 19 | $\mathrm{SL}(2)$ Trace Identities and Quaternion Matrix Representations |
| `SpinLorentzTrace` | 16 | Spin--Lorentz Homomorphism and Adjoint vs. Invariant Trace Field Bridge |
| `TraceFieldRamification` | 21 | Trace Fields, Quaternion Subalgebras, and Real Ramification |

### Arithmetic Closed Hyperbolic Manifolds, Pell Circle Witnesses, and the Short Geodesic Conjecture

`PaperLib.NumberTheory.ArithmeticHyperbolic.ArithmeticMargulis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticHyperbolic/ArithmeticMargulis.lean) · 61 public theorems · 15 definitions · 824 lines

Flags: 2 formalization caveats · states conjecture(s)

This module connects the geometric theory of closed hyperbolic $(m + 1)$-manifolds (`TauCeti.ClosedHypManifold m`) with concrete Borel--Margulis arithmeticity (`TauCeti.IsArithmeticLorentzSubgroup`), the real and complex adjoint trace fields, Pell-unit arithmetic circle manifolds in dimension $1$, the arithmetic Margulis and bounded-degree injectivity-radius pillars, the open Short Geodesic Conjecture (`TauCeti.ArithmeticShortGeodesicConjecture`), and surface-by-cyclic holonomy bounds for arithmetic hyperbolic $3$-manifolds:

1. **Adjoint trace field, exact dimension-$1$ structure, and Borel--Margulis arithmeticity on `ClosedHypManifold m`**: `ClosedHypManifold.adjointTraceField`, `ClosedHypManifold.adjointTraceFieldDegree`, `IsometryClass.adjointTraceFieldDegree`, exact cyclicity, rank-$1$, and universal Margulis-number structure on `ClosedHypManifold 0` (`ClosedHypManifold.isCyclic_dim_one`, `ClosedHypManifold.rank_dim_one`, `ClosedHypManifold.isMargulisNumber_dim_one`), and concrete manifold arithmeticity `ClosedHypManifold.IsArithmetic` with (under standard Lean axioms) invariance under isometry, finite-sheeted covers, double covers, cyclic covers, commensurability, and cyclic commensurability (`IsometryClass.IsArithmetic`, `IsFiniteSheetedCover.isArithmetic_iff`, `IsCommensurable.isArithmetic_iff`, `IsCyclicCommensurable.isArithmetic_iff`).
2. **Dimension-$3$ Kleinian invariant trace field bridge (`ClosedHypManifold 2`)**: `ClosedHypManifold.IsKleinianLift` relating a subgroup $\widetilde{\Gamma} \le \mathrm{SL}(2, \mathbb{C})$ to `M.subgroup` via `TauCeti.sl2ComplexToLorentz`, yielding exact equality with the complex adjoint trace field, $\mathbb{Q}$-algebra isomorphism and degree equality in the real-trace case, and the quadratic extension bound `[invariantTraceField Γ_SL : ℚ] ≤ 2 * M.adjointTraceFieldDegree`.
3. **Concrete Pell-unit arithmetic $1$-manifolds, non-arithmetic $1$-manifold, and sharpness under standard Lean axioms refutation**: `pellCircleManifold` (injRadius $\mathrm{arcosh}(3)/2$, arithmetic), `pellDoubleCircleManifold` (injRadius $\mathrm{arcosh}(3)$, arithmetic double cover of `pellCircleManifold`), `logTwoCircleManifold` (non-arithmetic), and `exists_arithmetic_dim_one_same_adjoint_diff_injRadius`, refuting the naive dimension-$1$ claim that eigenvalues of the adjoint representation determine closed geodesic lengths.
4. **Canonical arithmetic Margulis pillars, `ArithmeticShortGeodesicConjecture`, and Bowditch--Maclachlan--Reid / Cheetham-West--Lee--Miller finiteness**: `HasArithmeticMargulisLemma` (with unconditional proof under standard Lean axioms `hasArithmeticMargulisLemma_zero` at $m = 0$), `HasArithmeticDegreeInjRadiusBound`, the open `ArithmeticShortGeodesicConjecture` (`PaperLib/CONJECTURES.md`) with (Lean with standard axioms) dimension-$1$ equivalences and non-arithmetic sharpness, and `ClosedHypManifold.HasSurfaceByCyclicHolonomy` + `HasBowditchMaclachlanReidFiniteness` yielding bounded adjoint trace field degree and finite cyclic commensurability classes for fibered arithmetic $3$-manifolds.

**Main declarations**

- `TauCeti.ClosedHypManifold.adjointTraceField`, `TauCeti.ClosedHypManifold.adjointTraceFieldDegree`, `TauCeti.IsometryClass.adjointTraceFieldDegree`
- `TauCeti.ClosedHypManifold.isCyclic_dim_one`, `TauCeti.ClosedHypManifold.rank_dim_one`, `TauCeti.ClosedHypManifold.isMargulisNumber_dim_one`
- `TauCeti.ClosedHypManifold.IsArithmetic`, `TauCeti.isIsometryInvariant_isArithmetic`, `TauCeti.IsometryClass.IsArithmetic`, `TauCeti.IsFiniteSheetedCover.isArithmetic_iff`, `TauCeti.IsDoubleCover.isArithmetic_iff`, `TauCeti.IsCyclicCover.isArithmetic_iff`, `TauCeti.IsCommensurable.isArithmetic_iff`, `TauCeti.IsCyclicCommensurable.isArithmetic_iff`
- `TauCeti.ClosedHypManifold.IsKleinianLift`, `TauCeti.ClosedHypManifold.IsKleinianLift.finrank_invariantTraceField_eq`, `TauCeti.ClosedHypManifold.IsKleinianLift.finrank_invariantTraceField_le_two_mul`
- `TauCeti.pellCircleManifold`, `TauCeti.pellDoubleCircleManifold`, `TauCeti.logTwoCircleManifold`, `TauCeti.pellCircleManifold_isArithmetic`, `TauCeti.pellDoubleCircleManifold_isArithmetic`, `TauCeti.not_logTwoCircleManifold_isArithmetic`, `TauCeti.isDoubleCover_pellDoubleCircleManifold`, `TauCeti.exists_arithmetic_dim_one_same_adjoint_diff_injRadius`
- `TauCeti.HasArithmeticMargulisLemma`, `TauCeti.hasArithmeticMargulisLemma_zero`, `TauCeti.HasArithmeticDegreeInjRadiusBound`, `TauCeti.ArithmeticShortGeodesicConjecture`, `TauCeti.hasArithmeticDegreeInjRadiusBound_zero_iff`, `TauCeti.boundedRank_injRadius_zero_iff_shortGeodesicConjecture`
- `TauCeti.ClosedHypManifold.HasSurfaceByCyclicHolonomy`, `TauCeti.ClosedHypManifold.rank_le_two_mul_add_one_of_hasSurfaceByCyclicHolonomy`, `TauCeti.HasBowditchMaclachlanReidFiniteness`, `TauCeti.finitely_many_cyclicCommensurable_of_hasSurfaceByCyclicHolonomy`

**Literature-linked results**

- *conjecture, exact match* — Short geodesic conjecture (Lehmer's conjecture for closed arithmetic hyperbolic manifolds): uniform dimension-dependent lower bound on the injectivity radius. (1 declaration; Lehmer 1933; Maclachlan & Reid 2003; Margulis 1991)
- *theorem, exact match* — Surface-by-cyclic holonomy and Bowditch-Maclachlan-Reid cyclic commensurability finiteness predicates and deductions. (7 declarations; Bowditch, Maclachlan & Reid 1995; Maclachlan & Reid 2003)
- *theorem, close match* — Arithmetic Margulis lemma interface, degree-to-injectivity-radius bounds, and equivalences with the short geodesic conjecture. (15 declarations; Gelander 2004; Lehmer 1933; Schmutz 1996; Chinburg & Friedman 1986)
- *theorem, close match* — Adjoint trace fields, adjoint trace field degree, Kleinian lifts, arithmeticity invariance under covers and commensurability, and Pell vs. log-2 circle manifold witnesses. (39 declarations; Maclachlan & Reid 2003; Margulis 1991; Ratcliffe 2019)

**Sources**: [Maclachlan & Reid 2003](https://doi.org/10.1007/978-1-4757-6720-9), *The Arithmetic of Hyperbolic 3-Manifolds*; [Margulis 1991](https://doi.org/10.1007/978-3-642-51445-6), *Discrete Subgroups of Semisimple Lie Groups*; [Ratcliffe 2019](https://doi.org/10.1007/978-3-030-31597-9), *Foundations of Hyperbolic Manifolds*; [Lehmer 1933](https://doi.org/10.2307/1968172), *Factorization of Certain Cyclotomic Functions*; [Bowditch, Maclachlan & Reid 1995](https://doi.org/10.1007/bf01444486), *Arithmetic hyperbolic surface bundles*; [Gelander 2004](https://doi.org/10.1215/s0012-7094-04-12432-7), *Homotopy type and volume of locally symmetric manifolds*; [Schmutz 1996](https://doi.org/10.1007/bf01444218), *Systoles of arithmetic surfaces and the Markoff spectrum*; [Chinburg & Friedman 1986](https://doi.org/10.1007/bf01389265), *The smallest arithmetic hyperbolic three-orbifold*


### Invariant Trace Field and Complex Adjoint Trace Field in Dimension 3

`PaperLib.NumberTheory.ArithmeticHyperbolic.InvariantTraceField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticHyperbolic/InvariantTraceField.lean) · 34 public theorems · 11 definitions · 549 lines

This module develops $\mathfrak{sl}(2, \mathbb{C})$, its complex adjoint representation $\mathrm{Ad} : \mathrm{SL}(2, \mathbb{C}) \to \mathrm{GL}(\mathfrak{sl}(2, \mathbb{C}))$, the complex adjoint trace field $k(\mathrm{Ad}\,\Gamma) \subseteq \mathbb{C}$, and the invariant trace field $k\Gamma^{(2)} = \mathbb{Q}(\mathrm{tr}(\gamma^2) : \gamma \in \Gamma) \subseteq \mathbb{C}$ for $\Gamma \le \mathrm{SL}(2, \mathbb{C})$ (Maclachlan--Reid, *The Arithmetic of Hyperbolic 3-Manifolds*, Exercise 3.3(4)):

1. **Lie algebra and adjoint representation**: `sl2ComplexLieAlgebra` has complex dimension $3$ (`finrank_sl2ComplexLieAlgebra`) with conjugation action `sl2ComplexAdjointRep` and group homomorphism `sl2ComplexAdjointRepHom`.
2. **Adjoint trace identities**: $\mathrm{tr}(\mathrm{Ad}\,g) = \mathrm{tr}(g)^2 - 1 = \mathrm{tr}(g^2) + 1$, $\mathrm{tr}(g^2) = \mathrm{tr}(g)^2 - 2$, and invariance under conjugation and sign.
3. **Field equality**: `complexAdjointTraceField Γ = invariantTraceField Γ`, both equal $\mathbb{Q}(\mathrm{tr}(\gamma)^2 : \gamma \in \Gamma)$, embed into `Γ.traceField`, and are conjugacy-invariant.
4. **Witnesses**: `invariantTraceField ⊥ = ⊥`, while the cyclic subgroup generated by $g = \begin{pmatrix} 1 + i & 1 \\ i & 1 \end{pmatrix}$ has invariant trace field $\mathbb{Q}(i) \ne \mathbb{Q}$ of degree $2$ over $\mathbb{Q}$.

**Main declarations**

- `TauCeti.sl2ComplexLieAlgebra`, `TauCeti.mem_sl2ComplexLieAlgebra`, `TauCeti.finrank_sl2ComplexLieAlgebra`: 3-dimensional Lie algebra $\mathfrak{sl}(2, \mathbb{C})$.
- `TauCeti.sl2ComplexAdjointRep`, `TauCeti.sl2ComplexAdjointRepHom`, `TauCeti.sl2ComplexAdjointTrace`: complex adjoint representation and trace.
- `TauCeti.sl2ComplexAdjointTrace_eq_trace_sq_sub_one`, `TauCeti.trace_sq_eq_sq_trace_sub_two`, `TauCeti.sl2ComplexAdjointTrace_eq_trace_pow_two_add_one`, `TauCeti.sl2ComplexAdjointTrace_conj`, `TauCeti.sl2ComplexAdjointTrace_neg`: exact trace identities on $\mathrm{SL}(2, \mathbb{C})$.
- `TauCeti.complexAdjointTraceField`, `TauCeti.invariantTraceField`, `TauCeti.invariantTraceField_toSubfield_le_traceField`, `TauCeti.complexAdjointTraceField_eq_invariantTraceField`, `TauCeti.complexAdjointTraceField_eq_adjoin_sq_trace`, `TauCeti.finrank_complexAdjointTraceField_eq_finrank_invariantTraceField`: field definitions, inclusion into `Subgroup.traceField`, and equality theorem.
- `TauCeti.invariantTraceField_bot`, `TauCeti.gaussianWitnessSL2`, `TauCeti.I_mem_invariantTraceField_zpowers_gaussianWitnessSL2`, `TauCeti.invariantTraceField_zpowers_gaussianWitnessSL2_ne_bot`, `TauCeti.finrank_invariantTraceField_zpowers_gaussianWitnessSL2`: concrete witnesses.

**Literature-linked results**

- *theorem, exact match* — Lie algebra sl(2, C), adjoint trace formula, complex adjoint trace field, and invariant trace field kΓ⁽²⁾ for subgroups of SL(2, C). (34 declarations; Maclachlan & Reid 2003; Vinberg 1971; Takeuchi 1975)

**Sources**: [Maclachlan & Reid 2003](https://doi.org/10.1007/978-1-4757-6720-9), *The Arithmetic of Hyperbolic 3-Manifolds*; [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*; [Vinberg 1971](https://doi.org/10.1070/im1971v005n01abeh001006), *Rings of definition of dense subgroups of semisimple linear groups*; [Takeuchi 1975](https://doi.org/10.2969/jmsj/02740600), *A characterization of arithmetic Fuchsian groups*


### Integral Power Bases of Maximal Real Prime Cyclotomic Fields

`PaperLib.NumberTheory.ArithmeticHyperbolic.MaximalRealCyclotomic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticHyperbolic/MaximalRealCyclotomic.lean) · 19 public theorems · 7 definitions · 896 lines

Let $p$ be an odd prime, let $\zeta \in \mathbb{C}$ be a primitive $p$-th root of unity, and let $\rho = \zeta + \zeta^{-1}$. When $\zeta = e^{2\pi i / p}$, we have $\rho = 2\cos(2\pi/p)$ and $\mathbb{Q}(\rho) = \mathbb{Q}(\zeta)^+ = \mathbb{Q}(\zeta) \cap \mathbb{R}$ is the maximal real subfield of the $p$-th cyclotomic field, of degree $d = (p - 1)/2$ over $\mathbb{Q}$.

**Main declarations**

- `IsPrimitiveRoot.star_eq_inv`, `IsPrimitiveRoot.star_eq_self_of_mem_adjoin_add_inv`, `IsPrimitiveRoot.notMem_adjoin_add_inv`: reality of $\mathbb{Q}(\zeta + \zeta^{-1})$ and strict containment $\mathbb{Q}(\zeta + \zeta^{-1}) \subsetneq \mathbb{Q}(\zeta)$.
- `IsPrimitiveRoot.maximalRealGen`, `IsPrimitiveRoot.maximalRealGen_coe`: the algebraic integer $\zeta + \zeta^{-1} \in \mathcal{O}_{\mathbb{Q}(\zeta + \zeta^{-1})}$.
- `IsPrimitiveRoot.maximalRealIntegralPowerBasis`, `IsPrimitiveRoot.maximalRealIntegralPowerBasis_dim`, `IsPrimitiveRoot.maximalRealIntegralPowerBasis_gen`, `IsPrimitiveRoot.maximalRealIntegralPowerBasis_basis_coe`: explicit integral `PowerBasis` of $\mathcal{O}_{\mathbb{Q}(\zeta + \zeta^{-1})}$.
- `IsCyclotomicExtension.two_cos_two_pi_div_eq_exp_add_inv`, `IsCyclotomicExtension.twoCosGen`, `IsCyclotomicExtension.twoCosGen_coe`, `IsCyclotomicExtension.twoCosIntegralPowerBasis`, `IsCyclotomicExtension.twoCosIntegralPowerBasis_dim`, `IsCyclotomicExtension.twoCosIntegralPowerBasis_gen`, `IsCyclotomicExtension.exists_integralBasis_two_cos_two_pi_div_prime`: unconditional integral power basis for $\mathbb{Q}(2\cos(2\pi/p))$.
- `IsCyclotomicExtension.twoCosIntegralPowerBasis_five_dim`, `IsCyclotomicExtension.two_cos_two_pi_div_five_sq_add_self`, `IsCyclotomicExtension.exp_two_pi_I_div_five_notMem_adjoin_two_cos`: concrete properties at $p = 5$.

**Literature-linked results**

- *theorem, exact match* — Construction of integral power bases generated by ζ + ζ⁻¹ and 2 cos(2π/p) for the ring of integers of the maximal real prime cyclotomic subfield. (19 declarations; Washington 1997; Neukirch 1999; Lang 1994)

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Lang 1994](https://doi.org/10.1007/978-1-4612-0853-2), *Algebraic Number Theory*


### Concrete Borel--Margulis Arithmetic Subgroups of `O⁺(V)`

`PaperLib.NumberTheory.ArithmeticHyperbolic.OrthogonalArithmetic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticHyperbolic/OrthogonalArithmetic.lean) · 28 public theorems · 16 definitions · 974 lines

This module develops concrete Borel--Margulis arithmeticity for subgroups of the orthochronous Lorentz group `TauCeti.OrthochronousLorentz V` across all dimensions $n = \dim_{\mathbb{R}} V \ge 1$ (encompassing quadratic-form lattices, quaternionic and unitary hyperbolic $3$-manifold lattices, and $D_4$ triality lattices in dimension $7$), together with the algebraic-integer operator-trace law and explicit (under standard Lean axioms) Pell-unit arithmetic and non-arithmetic hyperbolic $1$-manifold witnesses:

1. **$\mathbb{Q}$-algebraic matrix groups and their $\mathbb{Z}$-points**: `TauCeti.integralGLSubgroup` ($\mathrm{GL}(N, \mathbb{Z}) \le \mathrm{GL}(N, \mathbb{R})$), `TauCeti.IsRatAlgebraicGLSubgroup` ($\mathbb{Q}$-polynomial zero loci in $\mathrm{GL}(N, \mathbb{R})$), and basis-free polynomial homomorphisms `TauCeti.IsPolyLorentzHom` into `TauCeti.OrthochronousLorentz V` (whose matrix entries in any basis of $\mathbb{R} \times V$ are $\mathbb{R}$-polynomials in the matrix entries of $g$, automatically continuous and ruling out non-algebraic rescalings of $\mathrm{SO}^+(1, 1)$).
2. **Borel--Margulis arithmetic subgroups of `O⁺(V)`**: `TauCeti.IsArithmeticLorentzSubgroup`, requiring a $\mathbb{Q}$-algebraic subgroup $G \le \mathrm{GL}(N, \mathbb{R})$ and a polynomial homomorphism $\pi : G \to O^+(V)$ with compact kernel and $\mathrm{SO}^+(V) \le \mathrm{range}(\pi)$ such that $\Gamma$ is commensurable with $\pi(G \cap \mathrm{GL}(N, \mathbb{Z}))$, together with commensurability, finite-index, and $O^+(V)$-conjugation invariance (`of_commensurable`, `of_finiteIndex_le`, `conjSubgroup`).
3. **Algebraic-integer trace law and dimension-$1$ Pell-unit & non-arithmetic witnesses**: Every element in an arithmetic subgroup of $O^+(V)$ has a positive power whose operator trace on $\mathbb{R} \times V$ is an algebraic integer (`exists_pow_isIntegral_trace`), refuting arithmeticity for `TauCeti.logTwoSubgroup` (`not_isArithmeticLorentzSubgroup_logTwoSubgroup`). Meanwhile, the Pell boost `TauCeti.pellBoost` of translation length $\mathrm{arcosh}(3)$ generates concrete commensurable arithmetic subgroups `TauCeti.pellSubgroup` and `TauCeti.pellDoubleSubgroup` of relative index $2$.

**Main declarations**

- `TauCeti.integralGLSubgroup`, `TauCeti.IsRatAlgebraicGLSubgroup`, `TauCeti.IsPolyLorentzHom`
- `TauCeti.IsArithmeticLorentzSubgroup`, `TauCeti.IsArithmeticLorentzSubgroup.of_commensurable`, `TauCeti.IsArithmeticLorentzSubgroup.of_finiteIndex_le`, `TauCeti.IsArithmeticLorentzSubgroup.conjSubgroup`, `TauCeti.IsArithmeticLorentzSubgroup.exists_pow_isIntegral_trace`
- `TauCeti.pellBoost`, `TauCeti.pellSubgroup`, `TauCeti.pellDoubleSubgroup`, `TauCeti.isArithmeticLorentzSubgroup_pellSubgroup`, `TauCeti.isArithmeticLorentzSubgroup_pellDoubleSubgroup`, `TauCeti.relIndex_pellDoubleSubgroup`, `TauCeti.translationLength_pellBoost`, `TauCeti.translationLength_pellBoost_sq`, `TauCeti.translationLength_pellBoost_sq_ne`
- `TauCeti.logTwoBoost`, `TauCeti.logTwoSubgroup`, `TauCeti.not_isArithmeticLorentzSubgroup_logTwoSubgroup`

**Literature-linked results**

- *theorem, exact match* — Borel-Margulis arithmetic subgroups of O+(V), algebraic-integer operator-trace law, commensurability invariance, and dimension-one arithmetic and non-arithmetic witnesses. (28 declarations; Borel & Harish-Chandra 1962; Margulis 1991; Borel 1960; Agol, Belolipetsky, Storm & Whyte 2008)

**Sources**: [Margulis 1991](https://doi.org/10.1007/978-3-642-51445-6), *Discrete Subgroups of Semisimple Lie Groups*; [Ratcliffe 2019](https://doi.org/10.1007/978-3-030-31597-9), *Foundations of Hyperbolic Manifolds*; [Borel & Harish-Chandra 1962](https://doi.org/10.2307/1970210), *Arithmetic Subgroups of Algebraic Groups*; [Borel 1960](https://doi.org/10.2307/1970150), *Density Properties for Certain Subgroups of Semi-Simple Groups Without Compact Components*; [Agol, Belolipetsky, Storm & Whyte 2008](https://doi.org/10.4171/ggd/47), *Finiteness of arithmetic hyperbolic reflection groups*


### Quaternion Congruence Subgroups, Torsion-Freeness, Order Generation, and Local-Global Lattices

`PaperLib.NumberTheory.ArithmeticHyperbolic.QuaternionCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticHyperbolic/QuaternionCongruence.lean) · 54 public theorems · 13 definitions · 1,453 lines

Arithmetic theory of orders and principal congruence subgroups in quaternion algebras, local-global lattice and order patching over Dedekind domains, and odd-order / unit-sign criteria for narrow class groups relative to a set of real places.

**Main declarations**

- `QuaternionAlgebra.normForm_add`, `QuaternionAlgebra.normForm_one_add`, `QuaternionAlgebra.normForm_sum`: binary, `1 + x`, and finite-sum expansions of `normForm`.
- `QuaternionAlgebra.normOneSubgroup`, `QuaternionAlgebra.orderNormOneSubgroup`, `QuaternionAlgebra.principalCongruenceSubgroup`, `QuaternionAlgebra.orderIdealQuotient`, `QuaternionAlgebra.orderNormOneReduction`, `QuaternionAlgebra.ker_orderNormOneReduction`, `QuaternionAlgebra.reducedTrace_sub_two_mem_sq_of_mem_principalCongruenceSubgroup`: principal congruence subgroups and the trace-minus-two congruence in `𝔞 ^ 2`.
- `QuaternionAlgebra.torsionFreeRamificationBound`, `QuaternionAlgebra.eq_one_or_neg_one_of_pow_eq_one_or_neg_one`, `QuaternionAlgebra.mem_scalars_of_pow_mem_scalars`: torsion-freeness of congruence subgroups.
- `QuaternionAlgebra.isOrder_adjoin_of_reducedTrace_mem`, `QuaternionAlgebra.exists_isMaximalOrder_of_reducedTrace_mem`: order generation from `B¹` traces.
- `TauCeti.IntegralOrder.baseChange_ideal_smul`, `TauCeti.IntegralOrder.map_ideal_adicCompletionIntegers_eq_maximalIdeal_pow`, `TauCeti.IntegralOrder.mem_ideal_smul_iff_mem_and_forall_le`, `TauCeti.IntegralOrder.existsUnique_isLattice_modify_finset`, `TauCeti.IntegralOrder.conjOrderByIdele`, `TauCeti.IntegralOrder.isOrder_conjOrderByIdele`, `TauCeti.IntegralOrder.isMaximalOrder_conjOrderByIdele`: local-global lattices and order patching.
- `CommGroup.exists_sq_eq_of_odd_card`, `CommGroup.closure_squares_eq_top_of_odd_card`, `NumberField.positiveAtUnits`, `NumberField.narrowPrincipalSubgroupAt`, `NumberField.NarrowClassGroupAt`, `NumberField.NarrowClassGroup.toNarrowClassGroupAt`, `NumberField.odd_card_narrowClassGroupAt_of_odd_card_narrowClassGroup`, `NumberField.subsingleton_narrowClassGroupAt_of_unit_signs`: odd-order squares and `Cl_S(K)`.

**Literature-linked results**

- *theorem, close match* — Totally positive unit subgroups relative to a set of real places and narrow class group criteria. (10 declarations; Neukirch 1999; Shimura 1967; Voight 2021)
- *theorem, exact match* — Local-global lattice and order patching over Dedekind domains and idelic conjugation of quaternion orders. (12 declarations; Voight 2021; Reiner 2003; Borel 1963)
- *theorem, exact match* — Norm-one subgroups, principal congruence subgroups, reduction homomorphisms, torsion-freeness ramification bounds, and maximal order generation. (32 declarations; Voight 2021; Maclachlan & Reid 2003; Reiner 2003)

**Sources**: [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*; [Maclachlan & Reid 2003](https://doi.org/10.1007/978-1-4757-6720-9), *The Arithmetic of Hyperbolic 3-Manifolds*; [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Shimura 1967](https://doi.org/10.2307/1970526), *Construction of Class Fields and Zeta Functions of Algebraic Curves*; [Borel 1963](https://doi.org/10.1007/bf02684289), *Some finiteness properties of adele groups over number fields*


### $\mathrm{SL}(2)$ Trace Identities and Quaternion Matrix Representations

`PaperLib.NumberTheory.ArithmeticHyperbolic.QuaternionTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticHyperbolic/QuaternionTrace.lean) · 19 public theorems · 3 definitions · 484 lines

This module develops the foundational trace-polynomial identities and matrix representations of quaternion algebras used in the arithmetic theory of Kleinian groups (Maclachlan--Reid, *The Arithmetic of Hyperbolic 3-Manifolds*, Chapters 2--3):

1. **Characteristic-free $\mathrm{SL}(2, R)$ trace and Fricke identities**: over any commutative ring $R$, we establish the quadratic Cayley--Hamilton identity for $\mathrm{SL}(2, R)$, trace invariance under inversion, the fundamental trace identity $\mathrm{tr}(XY) + \mathrm{tr}(XY^{-1}) = \mathrm{tr}(X)\mathrm{tr}(Y)$, the squared-product commutator identity $\mathrm{tr}(X^2 Y^2) = \mathrm{tr}(XY)^2 - \mathrm{tr}[X, Y]$, the Fricke commutator polynomial $\mathrm{tr}[X, Y] = \mathrm{tr}(X)^2 + \mathrm{tr}(Y)^2 + \mathrm{tr}(XY)^2 - \mathrm{tr}(X)\mathrm{tr}(Y)\mathrm{tr}(XY) - 2$, and $\det(X - I) = 2 - \mathrm{tr}(X)$.
2. **Faithful $2 \times 2$ adjugate representations of quaternion algebras**: given any extension $L/k$ containing a square root $\alpha$ of $a \in k$, we construct the canonical $k$-algebra homomorphism $\rho \colon (a, b)_k \to M_2(L)$ intertwining quaternion conjugation with the matrix adjugate ($\rho(\bar{x}) = \mathrm{adj}(\rho(x))$), matching reduced trace with matrix trace and reduced norm with matrix determinant, and proving injectivity whenever $a, b \ne 0$ and $2 \ne 0$ in a field $k$. Over every number field $k$, we construct a quadratic extension $L/k$ containing a square root of $a$, yielding a faithful adjugate-intertwining representation of $(a, b)_k$ into $M_2(L)$.
3. **Real quaternion ramification criterion**: for nonzero $a, b \in \mathbb{R}$, we prove that $(a, b)_{\mathbb{R}} \cong_{\mathbb{R}} \mathbb{H}$ if and only if $a < 0$ and $b < 0$.

**Main declarations**

- `Matrix.SpecialLinearGroup.cayley_hamilton`, `Matrix.SpecialLinearGroup.trace_inv`, `Matrix.SpecialLinearGroup.trace_mul_add_trace_mul_inv`, `Matrix.SpecialLinearGroup.trace_sq_mul_sq`, `Matrix.SpecialLinearGroup.trace_commutator_eq`, `Matrix.SpecialLinearGroup.det_sub_one_eq_two_sub_trace`: characteristic-free $\mathrm{SL}(2, R)$ trace and Fricke identities.
- `QuaternionAlgebra.matrixRepOfSq`, `QuaternionAlgebra.matrixRepOfSq_star`, `QuaternionAlgebra.trace_matrixRepOfSq`, `QuaternionAlgebra.det_matrixRepOfSq`, `QuaternionAlgebra.matrixRepOfSq_injective`: canonical $2 \times 2$ adjugate representation of `ℍ[k,a,b]` over any extension containing a square root of `a`.
- `NumberField.exists_nonsquare`, `NumberField.exists_quadratic_extension_sqrt`, `QuaternionAlgebra.exists_faithful_matrixRep_adjugate`: existence of a quadratic extension $L/k$ admitting a faithful adjugate-intertwining $2 \times 2$ representation of any quaternion algebra over a number field $k$.
- `QuaternionAlgebra.real_nonempty_algEquiv_hamilton_iff`: real Hilbert-symbol ramification criterion `Nonempty (ℍ[ℝ,a,b] ≃ₐ[ℝ] ℍ[ℝ]) ↔ a < 0 ∧ b < 0`.
- `QuaternionAlgebra.matrixRepOfSq_hamilton_rat_spec`: explicit faithful adjugate witness embedding `ℍ[ℚ,-1,-1]` into $M_2(\mathbb{C})$.

**Literature-linked results**

- *theorem, exact match* — Quadratic Cayley-Hamilton and Fricke trace-polynomial identities in SL(2, R) and explicit 2x2 matrix representations of quaternion algebras. (19 declarations; Maclachlan & Reid 2003; Voight 2021; Takeuchi 1975; Beardon 1983)

**Sources**: [Maclachlan & Reid 2003](https://doi.org/10.1007/978-1-4757-6720-9), *The Arithmetic of Hyperbolic 3-Manifolds*; [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*; [Takeuchi 1975](https://doi.org/10.2969/jmsj/02740600), *A characterization of arithmetic Fuchsian groups*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*


### Spin--Lorentz Homomorphism and Adjoint vs. Invariant Trace Field Bridge

`PaperLib.NumberTheory.ArithmeticHyperbolic.SpinLorentzTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticHyperbolic/SpinLorentzTrace.lean) · 16 public theorems · 31 definitions · 1,421 lines

This module constructs the canonical double-cover spin homomorphism $\rho \colon \mathrm{SL}(2, \mathbb{C}) \to \mathrm{SO}^+(3, 1)$ via congruence on $2 \times 2$ Hermitian matrices and connects the real Lorentz adjoint trace field on $\mathfrak{so}(3, 1)$ to the complex adjoint and invariant trace fields on $\mathfrak{sl}(2, \mathbb{C})$ (Maclachlan--Reid, *The Arithmetic of Hyperbolic 3-Manifolds*, Section 3.3 and Theorem 8.3.2):

1. **Spin homomorphism $\mathrm{SL}(2, \mathbb{C}) \to \mathrm{SO}^+(3, 1)$**: `TauCeti.sl2ComplexToLorentz` into `OrthochronousLorentz (WithLp 2 (EuclideanSpace ℝ (Fin 2) × ℝ))` with image in `specialOrthochronousLorentzSubgroup` (`TauCeti.sl2ComplexToLorentz_mem_SO`) and sign invariance `TauCeti.sl2ComplexToLorentz_neg`.
2. **Lie algebra isomorphism $\mathfrak{sl}(2, \mathbb{C}) \simeq_{\mathbb{R}} \mathfrak{so}(3, 1)$ and adjoint trace identity**: $\dim_{\mathbb{R}} \mathfrak{so}(3, 1) = 6$ (`TauCeti.finrank_lorentzLieAlgebra_dim_three`) and $\mathrm{tr}_{\mathbb{R}}(\mathrm{Ad}(\rho(g))) = 2\,\mathrm{Re}\,\mathrm{tr}_{\mathbb{C}}(\mathrm{Ad}\,g)$ (`TauCeti.lorentzAdjointTrace_sl2ComplexToLorentz`).
3. **Real vs. complex trace field bridges and quadratic degree bounds**:
- When all complex adjoint traces in $\Gamma \le \mathrm{SL}(2, \mathbb{C})$ are real, `TauCeti.invariantTraceFieldAlgEquivAdjointTraceField` establishes a $\mathbb{Q}$-algebra isomorphism `invariantTraceField Γ ≃ₐ[ℚ] adjointTraceField (Γ.map sl2ComplexToLorentz)` and exact degree equality `TauCeti.finrank_invariantTraceField_eq_adjointTraceFieldDegree`.
- When `invariantTraceField Γ` is stable under complex conjugation on its adjoint-trace generators, `adjointTraceField (Γ.map sl2ComplexToLorentz)` embeds into `invariantTraceField Γ` via $\mathbb{R} \hookrightarrow \mathbb{C}$ (`TauCeti.map_ofReal_adjointTraceField_le_invariantTraceField`).
- Conversely, when `invariantTraceField Γ` lies in a quadratic extension $F(\alpha)$ of the embedded real adjoint trace field $F$ (such as an arithmetic Kleinian invariant trace field over its maximal real subfield $k\Gamma \cap \mathbb{R}$), its degree over $\mathbb{Q}$ is at most `2 * adjointTraceFieldDegree (Γ.map sl2ComplexToLorentz)` (`TauCeti.finrank_invariantTraceField_le_two_mul_of_adjoin_I`).
4. **Concrete witnesses**: `TauCeti.realHyperbolicWitnessSL2` (real trace $3$, exact degree equality) and `TauCeti.gaussianWitnessSL2` (non-real complex adjoint trace $2 + 4i$, real Lorentz adjoint trace $4$, demonstrating sharpness of the factor of $2$).

**Main declarations**

- `TauCeti.sl2ComplexToLorentz`, `TauCeti.sl2ComplexToLorentz_neg`, `TauCeti.sl2ComplexToLorentz_mem_SO`
- `TauCeti.finrank_lorentzLieAlgebra_dim_three`, `TauCeti.lorentzAdjointTrace_sl2ComplexToLorentz`
- `TauCeti.ofRealRatAlgHom`, `TauCeti.invariantTraceFieldAlgEquivAdjointTraceField`, `TauCeti.finrank_invariantTraceField_eq_adjointTraceFieldDegree`, `TauCeti.map_ofReal_adjointTraceField_le_invariantTraceField`, `TauCeti.finrank_le_two_mul_of_le_adjoin_quadratic`, `TauCeti.finrank_invariantTraceField_le_two_mul_of_adjoin_I`
- `TauCeti.realHyperbolicWitnessSL2`, `TauCeti.realHyperbolicWitnessSL2_spec`, `TauCeti.gaussianWitnessSL2_lorentzAdjointTrace_spec`

**Literature-linked results**

- *theorem, exact match* — Spin homomorphism from SL(2, C) to SO+(3, 1) via Hermitian matrices and degree comparison between real adjoint and invariant trace fields. (16 declarations; Maclachlan & Reid 2003; Ratcliffe 2019; Vinberg 1971; Beardon 1983)

**Sources**: [Maclachlan & Reid 2003](https://doi.org/10.1007/978-1-4757-6720-9), *The Arithmetic of Hyperbolic 3-Manifolds*; [Ratcliffe 2019](https://doi.org/10.1007/978-3-030-31597-9), *Foundations of Hyperbolic Manifolds*; [Vinberg 1971](https://doi.org/10.1070/im1971v005n01abeh001006), *Rings of definition of dense subgroups of semisimple linear groups*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*


### Trace Fields, Quaternion Subalgebras, and Real Ramification

`PaperLib.NumberTheory.ArithmeticHyperbolic.TraceFieldRamification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ArithmeticHyperbolic/TraceFieldRamification.lean) · 21 public theorems · 23 definitions · 978 lines

This module develops the trace-field and quaternion-subalgebra formalism for subgroups of $\mathrm{SL}(2, \mathbb{C})$ (Maclachlan--Reid, *The Arithmetic of Hyperbolic 3-Manifolds*, Chapter 3):

1. **Trace fields and quaternion subalgebras**: for any subgroup $\Gamma \le \mathrm{SL}(2, \mathbb{C})$, we define its trace field $k_\Gamma = \mathbb{Q}(\mathrm{tr}\,\Gamma) \le \mathbb{C}$, its quaternion subalgebra $A_\Gamma = k_\Gamma[\Gamma] \le M_2(\mathbb{C})$, the algebraic irreducibility predicate `Subgroup.IsIrreducibleSL2` (holding for every non-elementary Kleinian group as well as irreducible finite subgroups of $\mathrm{SU}(2)$), and the real-place ramification predicate `Subgroup.IsRamifiedAt` stating $\mathbb{R} \otimes_{k_\Gamma, \sigma} A_\Gamma \cong_{\mathbb{R}} \mathbb{H}$.
2. **Hilbert-symbol presentation and real-place ramification criterion**: given $g, h \in \Gamma$ with $\mathrm{tr}(g)^2 \ne 4$ and $\mathrm{tr}[g, h] \ne 2$, we construct the explicit Hilbert-symbol isomorphism $A_\Gamma \cong_{k_\Gamma} (\mathrm{tr}(g)^2 - 4,\, \mathrm{tr}[g, h] - 2)_{k_\Gamma}$ directly via the trace-orthogonal quaternion basis and its trace-coordinate inverse, and deduce the real-place ramification criterion: $A_\Gamma$ is ramified at a real embedding $\sigma \colon k_\Gamma \to \mathbb{R}$ if and only if $\sigma(\mathrm{tr}(g)^2) < 4$ and $\sigma(\mathrm{tr}[g, h]) < 2$.
3. **Concrete witnesses**: we exhibit a finite irreducible subgroup ramified at its real place ($Q_8 \le \mathrm{SU}(2)$), a split irreducible subgroup ($\mathrm{SL}(2, \mathbb{R})$), a nontrivial reducible subgroup (the upper-triangular Borel subgroup `Subgroup.upperTriangularSL2`), and the trivial subgroup $\{I\}$.

**Main declarations**

- `Subgroup.commutatorElement_mem`: closure of subgroups under commutators.
- `Subgroup.traceField`, `Subgroup.traceOfMem`, `Subgroup.quaternionSubalgebra`, `Subgroup.trace_mem_traceField`: trace field $k_\Gamma$ and quaternion subalgebra $A_\Gamma$ of $\Gamma \le \mathrm{SL}(2, \mathbb{C})$.
- `Subgroup.IsIrreducibleSL2`, `Subgroup.isIrreducibleSL2_def`, `Subgroup.isIrreducibleSL2_of_trace_ne`, `Subgroup.IsRamifiedAt`, `Subgroup.isRamifiedAt_def`: algebraic irreducibility and real-place ramification predicates.
- `Subgroup.quaternionSubalgebraAlgEquiv`, `Subgroup.quaternionSubalgebraAlgEquiv_symm_coe`, `Subgroup.quaternionSubalgebraAlgEquiv_apply_re_coe`, `Subgroup.quaternionSubalgebraAlgEquiv_apply_imI_coe`, `Subgroup.quaternionSubalgebraAlgEquiv_apply_imJ_coe`, `Subgroup.quaternionSubalgebraAlgEquiv_apply_imK_coe`: explicit Hilbert-symbol isomorphism $A_\Gamma \cong_{k_\Gamma} (\mathrm{tr}(g)^2 - 4,\, \mathrm{tr}[g, h] - 2)_{k_\Gamma}$ and its forward and inverse coordinate formulas.
- `Subgroup.isRamifiedAt_iff`: real-place ramification criterion `Γ.IsRamifiedAt σ ↔ σ (traceOfMem hg ^ 2) < 4 ∧ σ (traceOfMem (commutatorElement_mem hg hh)) < 2`.
- `Subgroup.quaternionGroupSL2`, `Subgroup.quaternionGroupSL2_isIrreducibleSL2`, `Subgroup.quaternionGroupSL2_isRamifiedAt`, `Subgroup.realSL2`, `Subgroup.realSL2_isIrreducibleSL2`, `Subgroup.realSL2_not_isRamifiedAt`, `Subgroup.upperTriangularSL2`, `Subgroup.upperTriangularSL2_ne_bot`, `Subgroup.upperTriangularSL2_not_isIrreducibleSL2`, `Subgroup.bot_not_isIrreducibleSL2`: positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Trace fields, quaternion subalgebras generated by irreducible SL(2, C) subgroups, real-place ramification, and explicit quaternion/real/Borel witnesses. (21 declarations; Maclachlan & Reid 2003; Voight 2021; Takeuchi 1975; Vinberg 1971)

**Sources**: [Maclachlan & Reid 2003](https://doi.org/10.1007/978-1-4757-6720-9), *The Arithmetic of Hyperbolic 3-Manifolds*; [Voight 2021](https://doi.org/10.1007/978-3-030-56694-4), *Quaternion Algebras*; [Takeuchi 1975](https://doi.org/10.2969/jmsj/02740600), *A characterization of arithmetic Fuchsian groups*; [Vinberg 1971](https://doi.org/10.1070/im1971v005n01abeh001006), *Rings of definition of dense subgroups of semisimple linear groups*


