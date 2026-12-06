# Flag

Area `PaperLib.LinearAlgebra.Flag` of DeepMind's PaperLib: 4 modules, 162 public theorems, 35 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BruhatSchubert/CompleteFlagBruhat` | 56 | Strict Partial Flags, Complete Flag Bruhat Cells, and Schubert Poincaré Polynomials |
| `EquivariantFlagLineBdl/ParabolicLineBundle` | 49 | Equivariant Flag Line Bundles, Dominant/Ample Cones, and Demazure Operators |
| `PluckerQuadraticSchubert/PluckerKleinQuadric` | 33 | Plücker Quadratic Exchange Relations and the Klein Quadric on `Gr(2, 4)` |
| `PluckerQuadraticSchubert/SchubertBruhatCount` | 24 | Grassmannian Schubert Cell Partitions, Gaussian Binomial Counts, and Complete-Flag Bruhat Cells |

### Strict Partial Flags, Complete Flag Bruhat Cells, and Schubert Poincaré Polynomials

`PaperLib.LinearAlgebra.Flag.BruhatSchubert.CompleteFlagBruhat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Flag/BruhatSchubert/CompleteFlagBruhat.lean) · 56 public theorems · 12 definitions · 776 lines

This module extends the canonical `PaperLib` complete and partial flag theory (`Module.CompleteFlag`, `Module.PartialFlag`, `Module.CompleteFlag.bruhatCell`, `Module.CompleteFlag.bruhatCellEquivFun`, `Module.CompleteFlag.equivQuotientUpperTriangular`) and `TauCeti` Borel/Coxeter foundations (`TauCeti.upperTriangularGroup`, `TauCeti.unitriangularInversionGroupEquivFun`, `TauCeti.permCoxeterSystem`, `TauCeti.sum_pow_permCoxeterSystem_length`).

**Main declarations**

- `PaperLib.LinearAlgebra.Flag.IsStrictPartialFlag`, `PaperLib.LinearAlgebra.Flag.StrictPartialFlag`: strictly increasing partial subspace flags ($d_0 < \dots < d_{r-1}$), functorial `mapEquiv`, `StrictPartialFlag.ofCompleteFlag`, dimension monotonicity/strictness characterizations on `Module.PartialFlag`, `partialFlagMapEquiv`, `completeFlagEquivFullPartialFlag`, and non-vacuity/sharpness witnesses.
- `PaperLib.LinearAlgebra.Flag.glTransitive_stabilizer_borel`, `PaperLib.LinearAlgebra.Flag.gl_orbit_stdCompleteFlag_eq_univ`: transitive $\mathrm{GL}_n(K)$-action on `Module.CompleteFlag K n (Fin n → K)` with upper-triangular Borel stabilizer `TauCeti.upperTriangularGroup (Fin n) K` and coset identification `Module.CompleteFlag.equivQuotientUpperTriangular`.
- `PaperLib.LinearAlgebra.Flag.stdCompleteFlag_mem_bruhatCell_one`, `PaperLib.LinearAlgebra.Flag.reducedEchelon_pivot`, `PaperLib.LinearAlgebra.Flag.reducedEchelon_below_pivot`, `PaperLib.LinearAlgebra.Flag.reducedEchelon_above_pivot_zero`, `PaperLib.LinearAlgebra.Flag.reducedEchelon_inversion_entry`, `PaperLib.LinearAlgebra.Flag.bruhatCellEquivAffine`: standard-flag membership in $C_1$, reduced column-echelon matrix normal forms on `TauCeti.unitriangularInversionGroupEquivFun`, and affine coordinate parameterization $C_w \simeq K^{\ell(w)}$.
- `PaperLib.LinearAlgebra.Flag.completeFlag_bruhatPartition`, `PaperLib.LinearAlgebra.Flag.completeFlagEquivSigmaBruhatCell`, `PaperLib.LinearAlgebra.Flag.completeFlagEquivSigmaAffine`: cellular partition and $\Sigma$-cell equivalences $\mathrm{Fl}_n(K^n) \simeq \bigsqcup_{w \in S_n} C_w \simeq \bigsqcup_w K^{\ell(w)}$.
- `PaperLib.LinearAlgebra.Flag.schubertPoincarePolynomial`, `PaperLib.LinearAlgebra.Flag.finiteField_completeFlag_card_qFactorial`: Schubert Poincaré polynomial equality with `QAnalogue.polyQFactorial` and finite-field flag enumeration $|\mathrm{Fl}_n(\mathbb{F}_q^n)| = [n]_q!$, with concrete witnesses over $\mathbb{Q}$ and $\mathbb{Z}/2\mathbb{Z}$.

**Literature-linked results**

- *theorem, exact match* — Transitive GL_n(K)-action with Borel stabilizer, Bruhat decomposition of the complete flag variety into affine cells of dimension l(w), and evaluation of |Fl_n(F_q)| = [n]!_q = sum_{w in S_n} q^{l(w)}. (5 declarations; Fulton 1997; Borel 1991; Stanley 2012)

**Sources**: [Fulton 1997](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


### Equivariant Flag Line Bundles, Dominant/Ample Cones, and Demazure Operators

`PaperLib.LinearAlgebra.Flag.EquivariantFlagLineBdl.ParabolicLineBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Flag/EquivariantFlagLineBdl/ParabolicLineBundle.lean) · 49 public theorems · 11 definitions · 1,192 lines

This module develops equivariant line bundles `𝓛_{P_I}(λ)` on parabolic flag varieties `G/P_I` via the parabolic character group `EquivariantFlagLineBundle = parabolicWeightLattice pkg I`, Picard-lattice exactness `0 → X(P_I) → X → (I → ℤ)`, the parabolic nef (`dominantChamber`) and ample (`wallIndices = I` / `stabilizer = W_I`) cones, the anticanonical unipotent-root sum `2ρ^I`, the relative canonical weight `canonicalWeight = -2ρ^I`, Steinberg splitting weights `(p^r - 1)ρ₀` with the splitting relation `2 · (p^r - 1)ρ₀ = -(p^r - 1) · ω_{G/B}`, Demazure operators `D_{s_i}` with rank-2 and Coxeter braid relations and parabolic descent, and the Demazure--Weyl character and `SL_2` costandard-module global-section formulas.

**Main definitions**

- `PaperLib.LinearAlgebra.Flag.parabolicWeightLattice`, `PaperLib.LinearAlgebra.Flag.simpleCorootRestriction`, `PaperLib.LinearAlgebra.Flag.EquivariantFlagLineBundle`, `PaperLib.LinearAlgebra.Flag.IsParabolicNef`, `PaperLib.LinearAlgebra.Flag.IsParabolicAmple`, `PaperLib.LinearAlgebra.Flag.twoRhoUnipotent`, `PaperLib.LinearAlgebra.Flag.canonicalWeight`: parabolic Picard lattice `X(P_I)`, simple-coroot restriction homomorphism, nef and ample cones, unipotent anticanonical weight `2ρ^I`, and relative canonical weight `-2ρ^I`.

**Main results**

- `PaperLib.LinearAlgebra.Flag.parabolicWeightLattice_eq_ker_simpleCorootRestriction`, `PaperLib.LinearAlgebra.Flag.surjective_simpleCorootRestriction_iff`, `PaperLib.LinearAlgebra.Flag.steinbergWeight_canonical_splitting_relation`: Picard-lattice exactness `0 → X(P_I) → X → (I → ℤ)` and the Steinberg--canonical splitting relation.
- `PaperLib.LinearAlgebra.Flag.equivariantFlagLineBundle_dominantAmp_iff`: equivalence between Picard exactness, parabolic nefness/ampleness, dominant/wall cones, Weyl stabilizers, `2ρ^I`, `canonicalWeight`, and Steinberg splitting weights.
- `PaperLib.LinearAlgebra.Flag.weylCharacter_eq_demazureWordOperator_longestWeylElement`, `PaperLib.LinearAlgebra.Flag.demazureOperator_braidRelation_weylChar`: Demazure idempotence, rank-2 (`3, 4, 6`) and Coxeter braid relations, parabolic descent, Weyl character/denominator identities, and `SL_2` costandard `H⁰` identification.

**Literature-linked results**

- *theorem, close match* — Root-theoretic criteria for nefness and ampleness of equivariant line bundles on G/P, canonical bundle weight and Steinberg Frobenius-splitting weight relation 2(p-1)rho = -(1-p)K_{G/B}, and the Demazure character formula. (7 declarations; Brion & Kumar 2005; Jantzen 2007)

**Sources**: [Brion & Kumar 2005](https://doi.org/10.1007/b137486), *Frobenius Splitting Methods in Geometry and Representation Theory*; [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*


### Plücker Quadratic Exchange Relations and the Klein Quadric on `Gr(2, 4)`

`PaperLib.LinearAlgebra.Flag.PluckerQuadraticSchubert.PluckerKleinQuadric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Flag/PluckerQuadraticSchubert/PluckerKleinQuadric.lean) · 33 public theorems · 3 definitions · 791 lines

This module develops Plücker coordinate extraction on exterior powers `⋀[R]^k M`, alternating signed Plücker coordinate evaluations, the homogeneous Grassmann–Plücker quadratic exchange relations for decomposable `k`-vectors and Grassmannian subspaces, and the single Klein quadric characterization of `Gr(2, 4)` together with principal generation of its Plücker ideal over any commutative ring. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.LinearAlgebra.Flag.Plucker.basisPluckerCoords`: Plücker coordinate vector `Set.powersetCard ι k → R` of an exterior `k`-vector `z : ⋀[R]^k M` with respect to an ordered basis `b : Module.Basis ι R M`.
- `PaperLib.LinearAlgebra.Flag.Plucker.signedPluckerCoord`: alternating signed Plücker coordinate evaluation `p_σ` of `p : Set.powersetCard ι k → R` at an arbitrary `k`-tuple `σ : Fin k → ι`.
- `PaperLib.LinearAlgebra.Flag.Plucker.orderedPair`: the `2`-element subset `{a, b}` of a linearly ordered index type `ι` packaged as `Set.powersetCard ι 2` for `a < b`.

**Main results**

- `PaperLib.LinearAlgebra.Flag.Plucker.basisPluckerCoords_iotaMulti`, `PaperLib.LinearAlgebra.Flag.Plucker.basisPluckerCoords_mapEquiv`: identification of basis Plücker coordinates on pure wedges with maximal minors `TauCeti.plucker`, and functorial invariance under linear equivalences.
- `PaperLib.LinearAlgebra.Flag.Plucker.pluckerCoords_satisfy_grassmannPluckerQuad`, `PaperLib.LinearAlgebra.Flag.Plucker.grassmannian_pluckerCoords_satisfy_pluckerQuadric`: homogeneous Grassmann–Plücker quadratic exchange relations for decomposable exterior vectors and Grassmannian points.
- `PaperLib.LinearAlgebra.Flag.Plucker.kleinQuadric_eq`, `PaperLib.LinearAlgebra.Flag.Plucker.isDecomposable_iff_kleinQuadric_fin_four`: explicit expansion of the Klein quadric `X_{01} X_{23} - X_{02} X_{13} + X_{03} X_{12}` and characterization of nonzero decomposable `2`-vectors in `⋀[K]^2 (Fin 4 → K)` over any field `K`.
- `PaperLib.LinearAlgebra.Flag.Plucker.pluckerIdeal_fin_four_eq_span_kleinQuadric`: principal generation of `Module.Grassmannian.pluckerIdeal R (Fin 4) 1` by the single Klein quadric over any commutative ring `R`.

**Literature-linked results**

- *theorem, exact match* — Homogeneous Grassmann-Plucker quadratic relations, explicit Klein quadric p_01 p_23 - p_02 p_13 + p_03 p_12 = 0 characterizing decomposable 2-vectors in Lambda^2(K^4), and generation of the Plucker ideal of Gr(2, 4). (5 declarations; Fulton 1997; Fulton 1998; Bourbaki 1998)

**Sources**: [Fulton 1997](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Grassmannian Schubert Cell Partitions, Gaussian Binomial Counts, and Complete-Flag Bruhat Cells

`PaperLib.LinearAlgebra.Flag.PluckerQuadraticSchubert.SchubertBruhatCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Flag/PluckerQuadraticSchubert/SchubertBruhatCount.lean) · 24 public theorems · 9 definitions · 684 lines

This module develops the cellular affine pavings and finite-field `q`-analogue counts for Grassmannians and complete flag varieties.

**Main definitions**

- `PaperLib.LinearAlgebra.Flag.grassmannianSchubertCellSub`: the Grassmannian Schubert cell `Ω_λ^∘(b)` lifted from `Submodule K V` to `Grassmannian K k V`.
- `PaperLib.LinearAlgebra.Flag.grassmannianSchubertCellSubEquiv`, `PaperLib.LinearAlgebra.Flag.grassmannianSchubertCellSubEquivFun`: canonical and affine coordinate equivalences `Ω_λ^∘(b) ≃ (Fin (k * m - |λ|) → K)`.
- `PaperLib.LinearAlgebra.Flag.grassmannianEquivSigmaSchubertCell`, `PaperLib.LinearAlgebra.Flag.grassmannianEquivSigmaAffine`: cellular disjoint-union decompositions of `Grassmannian K k V`.

**Main results**

- `PaperLib.LinearAlgebra.Flag.sum_pow_card_boxDiagram_eq_qBinom`, `PaperLib.LinearAlgebra.Flag.sum_pow_codim_boxDiagram_eq_qBinom`: box-diagram `q`-binomial generating identities over any semiring `R`.
- `PaperLib.LinearAlgebra.Flag.schubertCell_partition_qBinomialCard_eq`: Grassmannian Schubert cell partition and finite-field cardinality `|Gr(k, 𝔽_q^n)| = qBinom q n k`.
- `PaperLib.LinearAlgebra.Flag.mahonian_sum_pow_length_eq_qFactorial`: Mahonian `q`-factorial identity matching Coxeter length and inversion-count generating functions over `S_n`.
- `PaperLib.LinearAlgebra.Flag.completeFlag_bruhatCell_qFactorial_mahonian`: complete-flag Bruhat cellular decomposition `Fl_n(F^n) = ⊔_{w ∈ S_n} C_w` and finite-field count `[n]_q!`.

**Literature-linked results**

- *theorem, exact match* — Partition of Gr_k(F_q^n) into Schubert cells of sizes q^|lambda| summing to [n choose k]_q over Young diagrams in k x (n - k), and Mahonian inversion-length identity sum_{w in S_n} q^{l(w)} = [n]!_q. (5 declarations; Fulton 1997; Stanley 2012)

**Sources**: [Fulton 1997](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


