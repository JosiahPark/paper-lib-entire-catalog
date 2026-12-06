# Free Lattice

Area `PaperLib.Order.FreeLattice` of DeepMind's PaperLib: 10 modules, 501 public theorems, 164 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AtomCovers` | 13 | Atom Intervals and Covers in Free Lattices |
| `AtomHierarchy` | 19 | Boundedness Hierarchy, `[FJN Thm 2.50]` Join-Dependency, and Doubly-Irreducible Generators |
| `Basic` | 103 | Free Lattices, Whitman's Solution to the Word Problem, and Embeddings |
| `Bounded` | 89 | Bounded Lattices, Covers, and the `D`-Hierarchy |
| `Canonical` | 46 | Canonical Decompositions, Free Distributive Lattices, and Preimage Bounds |
| `Doubling` | 39 | Alan Day's Interval Doubling Construction and Boundedness Preservation |
| `FinitelyPresented` | 44 | Finitely Presented Lattices, Dean's Theorem, and `W`-Covers |
| `PDL` | 123 | Partially Defined Lattices, Partial Completions, and Skolem's Algorithm |
| `Projective` | 14 | Projective Lattices, Retracts, and Kostinsky's Theorem |
| `WCover` | 11 | Day's `W`-Cover Construction, Projectivity, and Finite-Bounded Approximation |

### Atom Intervals and Covers in Free Lattices

`PaperLib.Order.FreeLattice.AtomCovers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FreeLattice/AtomCovers.lean) · 13 public theorems · 1 definitions · 309 lines

Flags: 1 formalization caveat

This module develops atom products `FreeLattice.atomProd`, their lower and upper cover relations in `FreeLattice (Fin n)`, the cardinality-`4` interval characterization `Iic (atomProd i ⊔ atomProd j)`, the `n ≥ 4` third cover (`atomProd_sup_covBy_of_four_le`), the sharp `n ≥ 3` third cover (`atomProd_sup_covBy_inf_of_three_le`), and the refutation at `n = 3` (`not_covBy_atomProd_sup_atomProd_fin_three`).

**Main declarations**

- `FreeLattice.atomProd`, `FreeLattice.atomProd_def`, `FreeLattice.atomProd_eq_inf'`, `FreeLattice.atomProd_le_of`, `FreeLattice.atomProd_le_or_le_of`, `FreeLattice.not_atomProd_le_of`, `FreeLattice.bot_lt_atomProd`: atom products in `FreeLattice (Fin n)`.
- `FreeLattice.bot_covBy_atomProd`, `FreeLattice.atomProd_covBy_sup`, `FreeLattice.Iic_atomProd_sup_eq`, `FreeLattice.ncard_Iic_atomProd_sup`, `FreeLattice.atomProd_sup_covBy_inf_of_three_le`, `FreeLattice.atomProd_sup_covBy_of_four_le`, `FreeLattice.not_covBy_atomProd_sup_atomProd_fin_three`: atom intervals and covers in `FreeLattice (Fin n)`.

**Literature-linked results**

- *theorem, exact match* — Covering relations above atoms and atom joins in finitely generated free lattices FL(n). (7 declarations; Freese & Nation 1985)

**Sources**: [Freese & Nation 1985](https://doi.org/10.1090/s0002-9947-1985-0773044-4), *Covers in free lattices*; [Freese, Jezek & Nation 1995](https://doi.org/10.1090/surv/042), *Free Lattices*


### Boundedness Hierarchy, `[FJN Thm 2.50]` Join-Dependency, and Doubly-Irreducible Generators

`PaperLib.Order.FreeLattice.AtomHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FreeLattice/AtomHierarchy.lean) · 19 public theorems · 3 definitions · 450 lines

This module develops the `X^{\wedge(\vee\wedge)^k}` hierarchy in `FreeLattice α` (`FreeLattice.iterMeetJoin`), identifies it with `Lattice.lowerDSet (FreeLattice α)` (`D_k`), proves `[FJN Thm 2.50]` (`FreeLattice.exists_joinDep_of_supIrred_not_supPrime`), and characterizes the doubly-irreducible elements of `FreeLattice α` as the generators `FreeLattice.of a`.

**Main declarations**

- `Lattice.finInfClosure`, `Lattice.finSupClosure`: finitary nonempty meet and join closures.
- `FreeLattice.iterMeetJoin`, `FreeLattice.iterMeetJoin_finite`, `FreeLattice.mem_lowerDSet_zero_iff_mem_iterMeetJoin`, `FreeLattice.mem_lowerDSet_succ_iff_mem_iterMeetJoin`, `FreeLattice.supIrred_and_mem_lowerDSet_iff`: the `X^{\wedge(\vee\wedge)^k}` hierarchy and its identification with `Lattice.lowerDSet (FreeLattice α)`.
- `FreeLattice.exists_joinDep_of_supIrred_not_supPrime`, `FreeLattice.supIrred_and_infIrred_iff_exists_of`: join-dependency existence and unique doubly-irreducible generators.

**Literature-linked results**

- *theorem, exact match* — In a free lattice, every join-irreducible non-join-prime element stands in the join-dependency relation D to some join-irreducible element. (1 declaration; Freese, Jezek & Nation 1995)
- *theorem, exact match* — Identification of the boundedness hierarchy D_k(FL(X)) with X^{∧(∨∧)^k} and characterization of doubly-irreducible elements as the generators. (4 declarations; Freese, Jezek & Nation 1995)

**Sources**: [Freese, Jezek & Nation 1995](https://doi.org/10.1090/surv/042), *Free Lattices*; [McKenzie 1972](https://doi.org/10.1090/s0002-9947-1972-0313141-1), *Equational Bases and Nonmodular Lattice Varieties*


### Free Lattices, Whitman's Solution to the Word Problem, and Embeddings

`PaperLib.Order.FreeLattice.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FreeLattice/Basic.lean) · 103 public theorems · 23 definitions · 1,431 lines

This module constructs the free lattice `FreeLattice α` on a generator type `α` via lattice terms `LatticeTerm α` and Whitman's decidable preorder `LatticeTerm.wLe`, proves its universal property (`FreeLattice.lift`), boundedness on finite nonempty generator sets, Whitman's condition `(W)` (`Lattice.SatisfiesWhitman`), irreducibility and primality consequences, the independent-sublattice theorem (`Lattice.SatisfiesWhitman.orderEmbeddingOfIndependent`), Whitman's embedding of `FreeLattice ℕ` into `FreeLattice (Fin 3)` (`FreeLattice.freeLattice_nat_embeds_fin_three`), and the meet-irreducible three-generator embedding criterion (`Lattice.SatisfiesWhitman.exists_freeLatticeFinThree_embedding`).

**Main declarations**

- `LatticeTerm`, `LatticeTerm.size`, `LatticeTerm.vars`, `LatticeTerm.eval`, `LatticeTerm.wLe`, `LatticeTerm.wLe_refl`, `LatticeTerm.wLe_trans`, `LatticeTerm.wLe_sound`: formal lattice terms and Whitman's decidable syntactic preorder.
- `FreeLattice`, `FreeLattice.of`, `FreeLattice.instLattice`, `FreeLattice.instBoundedOrder`, `FreeLattice.lift`, `FreeLattice.map`, `FreeLattice.map_injective`, `FreeLattice.exists_finset_mem_range_lift`: the free lattice on `α`, universal property, functoriality, and finite-support generation.
- `Lattice.SatisfiesWhitman`, `freeLattice_satisfiesWhitman`, `Lattice.SatisfiesWhitman.inf'_le_sup'`, `Lattice.SatisfiesWhitman.supIrred_inf`, `Lattice.SatisfiesWhitman.infIrred_sup`, `Lattice.SatisfiesWhitman.supIrred_or_infIrred`, `FreeLattice.of_supPrime`, `FreeLattice.of_infPrime`: Whitman's condition `(W)` and structural consequences.
- `Lattice.IsIndependent`, `Lattice.SatisfiesWhitman.lift_le_iff_of_isIndependent`, `Lattice.SatisfiesWhitman.orderEmbeddingOfIndependent`: independent subsets in lattices and free sublattices generated by independent sets in `(W)`-lattices.
- `FreeLattice.natToFinThree`, `FreeLattice.freeLattice_nat_embeds_fin_three`, `FreeLattice.exists_finThree_embedding_of_embedding`, `FreeLattice.exists_finset_embedding_finThree`, `Lattice.SatisfiesWhitman.isIndependent_sup_three`, `Lattice.SatisfiesWhitman.exists_freeLatticeFinThree_embedding`: Whitman's embedding of `FreeLattice ℕ` into `FreeLattice (Fin 3)` and the three-generator embedding theorem.

**Literature-linked results**

- *theorem, exact match* — Solution of the free-lattice word problem, validity of Whitman's condition (W), and sublattice embedding of independent sets. (4 declarations; Whitman 1941)
- *theorem, exact match* — Whitman's theorem that FL(ℕ) embeds into FL(3). (2 declarations; Whitman 1942)

**Sources**: [Whitman 1941](https://doi.org/10.2307/1969001), *Free Lattices*; [Whitman 1942](https://doi.org/10.2307/1968883), *Free Lattices II*; [Freese, Jezek & Nation 1995](https://doi.org/10.1090/surv/042), *Free Lattices*


### Bounded Lattices, Covers, and the `D`-Hierarchy

`PaperLib.Order.FreeLattice.Bounded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FreeLattice/Bounded.lean) · 89 public theorems · 25 definitions · 1,408 lines

This module develops join and meet covers, minimal join covers, the lower and upper `D`-hierarchies `Lattice.lowerDSet` (`D_k(L)`) and `Lattice.upperDSet` (`D_k^d(L)`), `D`-rank (`Lattice.dRank`), the join dependency relation `Lattice.JoinDep` (`u D v`), the minimal join cover refinement property in finitely generated lattices, lower/upper bounded homomorphisms and lattices, and Kostinsky's characterization of finitely generated lower and upper bounded lattices.

**Main declarations**

- `Lattice.IsJoinCover`, `Lattice.IsNontrivialJoinCover`, `Lattice.JoinCoverRefines`, `Lattice.IsMinimalJoinCover` and dual `Lattice.IsMeetCover`, `Lattice.IsNontrivialMeetCover`, `Lattice.MeetCoverRefines`, `Lattice.IsMinimalMeetCover`.
- `Lattice.lowerDSet`, `Lattice.lowerD`, `Lattice.upperDSet`, `Lattice.upperD`, `Lattice.lowerDSet_subset_succ`, `Lattice.dRank`.
- `Lattice.JoinDep`, `Lattice.JoinDep.mem_lowerDSet_pred`, `Lattice.JoinDep.dRank_lt`, `Lattice.not_exists_infinite_joinDep_chain`.
- `Lattice.IsFinitelyGenerated`, `Lattice.IsLowerBoundedHom`, `Lattice.IsUpperBoundedHom`, `Lattice.IsBoundedHom`, `Lattice.IsLowerBoundedLattice`, `Lattice.IsUpperBoundedLattice`, `Lattice.IsBoundedLattice`.
- `Lattice.exists_minimalJoinCover_refines`, `Lattice.lowerD_freeLattice_eq_univ`, `Lattice.lowerBoundedLattice_tfae`, `Lattice.upperBoundedLattice_tfae`.

**Literature-linked results**

- *theorem, exact match* — Minimal join cover refinement property and Kostinsky–McKenzie characterization of finitely generated lower/upper bounded lattices. (4 declarations; Kostinsky 1972)

**Sources**: [McKenzie 1972](https://doi.org/10.1090/s0002-9947-1972-0313141-1), *Equational Bases and Nonmodular Lattice Varieties*; [Kostinsky 1972](https://doi.org/10.2140/pjm.1972.40.111), *Projective lattices and bounded homomorphisms*; [Freese, Jezek & Nation 1995](https://doi.org/10.1090/surv/042), *Free Lattices*


### Canonical Decompositions, Free Distributive Lattices, and Preimage Bounds

`PaperLib.Order.FreeLattice.Canonical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FreeLattice/Canonical.lean) · 46 public theorems · 12 definitions · 976 lines

This module develops canonical join and meet decompositions, free distributive lattices `FD(α)`, and `[ν_d, μ_d]` preimage interval bounds in `FreeLattice α`:

1. Canonical join and meet decompositions (`Lattice.IsCanonicalJoin`, `Lattice.IsCanonicalMeet`), existence/uniqueness via `(W)`, and the `≤ 3` `SupIrred` decomposition (`FreeLattice.exists_supIrred_finset_card_le_three`).
2. `FreeDistribLattice α` (`FD(α)`), its `Fintype` instance for finite `α`, universal property (`FreeDistribLattice.lift`), and canonical surjection `FreeLattice.toFreeDistrib`.
3. Preimage bounds `[ν_d, μ_d]` (`FreeLattice.lowerBoundFD`, `FreeLattice.upperBoundFD`) and `FreeLattice.toFreeDistrib_eq_iff`.

**Main declarations**

- Canonical join/meet decompositions: `Lattice.IsCanonicalJoin`, `Lattice.IsCanonicalMeet`, `FreeLattice.exists_canonicalJoin_with_factors`, `FreeLattice.exists_canonicalMeet_with_factors`, `FreeLattice.exists_supIrred_finset_card_le_three`.
- Free distributive lattices `FD(α)`: `FreeDistribLattice`, `FreeDistribLattice.of`, `FreeDistribLattice.lift`, `FreeLattice.toFreeDistrib`.
- Preimage interval bounds `[ν_d, μ_d]`: `FreeLattice.lowerBoundFD`, `FreeLattice.upperBoundFD`, `FreeLattice.toFreeDistrib_eq_iff`.

**Literature-linked results**

- *theorem, exact match* — Existence and uniqueness of canonical join and meet decompositions in free lattices. (4 declarations; Whitman 1942)
- *theorem, exact match* — Canonical decomposition cardinality bound (≤ 3 join-irreducibles) and interval [ν_d, μ_d] preimage characterization in FL(α). (2 declarations; Freese, Jezek & Nation 1995)

**Sources**: [Whitman 1942](https://doi.org/10.2307/1968883), *Free Lattices II*; [Freese, Jezek & Nation 1995](https://doi.org/10.1090/surv/042), *Free Lattices*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Alan Day's Interval Doubling Construction and Boundedness Preservation

`PaperLib.Order.FreeLattice.Doubling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FreeLattice/Doubling.lean) · 39 public theorems · 8 definitions · 884 lines

This module formalizes Alan Day's interval doubling construction `Lattice.IntervalDoubling L a b` on any lattice `L` for a closed interval `Set.Icc a b`, proving:

1. `Lattice.IntervalDoubling L a b` is a `Lattice` with canonical surjective lattice epimorphism `Lattice.IntervalDoubling.proj : LatticeHom (IntervalDoubling L a b) L` (`\label{thm:fl-doubling}`).
2. Exact characterization of `SupIrred` elements and the `JoinDep` relation in `IntervalDoubling` (`IntervalDoubling.supIrred_liftFalse_iff`, `IntervalDoubling.joinDep_liftFalse_iff`, `IntervalDoubling.exists_infinite_joinDep_chain_iff`).
3. Finite-cardinality preservation (`IntervalDoubling.instFinite`) and Day's boundedness preservation and reflection under interval doubling (`IntervalDoubling.lowerD_eq_univ_iff`, `IntervalDoubling.upperD_eq_univ_iff`, `IntervalDoubling.isBoundedLattice_iff`).

**Main declarations**

- `Lattice.IntervalDoubling`, `Lattice.IntervalDoubling.val`, `Lattice.IntervalDoubling.instLattice`, `Lattice.IntervalDoubling.proj`, `Lattice.IntervalDoubling.proj_surjective`, `Lattice.IntervalDoubling.dualOrderIso`: Day's doubled lattice `L[I]` on an interval `I = [a, b]`, canonical epimorphism `L[I] ↠ L`, and order-dual isomorphism `(L[a, b])ᵒᵈ ≃o Lᵒᵈ[b, a]`.
- `Lattice.IntervalDoubling.instFinite`, `Lattice.IntervalDoubling.supIrred_liftFalse_iff`, `Lattice.IntervalDoubling.joinDep_liftFalse_iff`, `Lattice.IntervalDoubling.exists_infinite_joinDep_chain_iff`, `Lattice.IntervalDoubling.lowerD_eq_univ_iff`, `Lattice.IntervalDoubling.upperD_eq_univ_iff`, `Lattice.IntervalDoubling.isBoundedLattice_iff`: finiteness, `JoinDep` transfer, and preservation/reflection of `D(L) = Set.univ`, `D^d(L) = Set.univ`, and boundedness.

**Literature-linked results**

- *theorem, exact match* — Day's preservation and reflection of join-dependency chains and boundedness under interval doubling. (6 declarations; Day 1977)

**Sources**: [Day 1970](https://doi.org/10.4153/cmb-1970-051-0), *A Simple Solution to the Word Problem for Lattices*; [Day 1977](https://doi.org/10.1007/bf02485425), *Splitting lattices generate all lattices*; [Freese, Jezek & Nation 1995](https://doi.org/10.1090/surv/042), *Free Lattices*


### Finitely Presented Lattices, Dean's Theorem, and `W`-Covers

`PaperLib.Order.FreeLattice.FinitelyPresented` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FreeLattice/FinitelyPresented.lean) · 44 public theorems · 17 definitions · 1,491 lines

This module develops finitely presented lattices `PaperLib.PDL.FP S` for a partially defined lattice `S`, Dean's solution of the word problem (`PaperLib.PDL.FP.dean_le_iff`), the `(WS)` condition (`PaperLib.Lattice.SatisfiesWS`), `W`- and `WS`-cover specifications (`PaperLib.Lattice.IsWCover`, `PaperLib.Lattice.IsWSCover`), and Alan Day's interval doubling characterization of finite bounded lattices (`PaperLib.Lattice.FiniteBoundedChain`, `PaperLib.Lattice.finite_isBoundedLattice_iff_finiteBoundedChain`, `PaperLib.Lattice.finite_bounded_con_covBy_iso_doubling`), all proved under standard Lean axioms.

**Main declarations**

- `PaperLib.Lattice.SatisfiesWS`, `PaperLib.Lattice.IsWCover`, `PaperLib.Lattice.IsWSCover`: `(WS)` condition and `W`-cover / `WS`-cover specifications.
- `PaperLib.PDL.FP`, `PaperLib.PDL.FP.embed`, `PaperLib.PDL.FP.lift`, `PaperLib.PDL.FP.dean_le_iff`, `PaperLib.PDL.FP.satisfiesWS`: finitely presented lattice `FP(S)`, universal property, Dean's theorem, and `(WS)` property.
- `PaperLib.Lattice.FiniteBoundedChain`, `PaperLib.Lattice.isBoundedLattice_of_finite_distrib`, `PaperLib.Lattice.isBoundedLattice_of_surjective`, `PaperLib.Lattice.finite_bounded_atom_exists_doubling_iso`, `PaperLib.Lattice.finite_bounded_atom_iso_doubling`, `PaperLib.Lattice.finite_bounded_con_covBy_exists_doubling_iso`, `PaperLib.Lattice.finite_bounded_con_covBy_iso_doubling`, `PaperLib.Lattice.finite_isBoundedLattice_iff_finiteBoundedChain`: Day's finite bounded characterization and congruence-cover splitting.

**Literature-linked results**

- *theorem, exact match* — Dean's solution to the word problem for finitely presented lattices FP(S) and validity of (WS). (2 declarations; Dean 1964)
- *theorem, exact match* — Day's characterization: finite bounded lattices are precisely those obtained from the one-element lattice by iterated interval doubling. (3 declarations; Day 1979)
- *theorem, exact match* — Equivalence of WS-covers relative to the empty set with W-covers and characterization of the identity WS-cover. (2 declarations; Freese, Jezek & Nation 1995)

**Sources**: [Dean 1964](https://doi.org/10.4153/cjm-1964-013-5), *Free Lattices Generated by Partially Ordered Sets and Preserving Bounds*; [Day 1979](https://doi.org/10.4153/cjm-1979-008-x), *Characterizations of Finite Lattices that are Bounded-Homomorphic Images or Sublattices of Free Lattices*; [Dean 1956](https://doi.org/10.1090/s0002-9947-1956-0080076-2), *Completely Free Lattices Generated by Partially Ordered Sets*; [Freese, Jezek & Nation 1995](https://doi.org/10.1090/surv/042), *Free Lattices*


### Partially Defined Lattices, Partial Completions, and Skolem's Algorithm

`PaperLib.Order.FreeLattice.PDL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FreeLattice/PDL.lean) · 123 public theorems · 47 definitions · 1,480 lines

This module develops partially defined lattices (`PartiallyDefinedLattice`), their homomorphisms (`PDLHom`) and congruences (`PDLCon`), Day's partial completion `PDL.PC` inside `PDL.Ideal S × PDL.Fil S`, and Skolem's relational quasilattice closure (`QuasilatticeRel`, `skolemLe`, `skolemPDL`) for deciding universal Horn implications in lattice theory.

**Main declarations**

- `PartiallyDefinedLattice`, `PartiallyDefinedLattice.ofLattice`: partially defined lattices with partial join `sup?` and partial meet `inf?` agreeing with `IsLUB` and `IsGLB`, and the canonical instance on any `Lattice`.
- `PDLHom`, `PDLHom.id`, `PDLHom.comp`, `PDLHom.prod`: order-preserving maps respecting defined joins and meets, and products into `L₁ × L₂`.
- `PDLCon`, `PDLCon.ker`, `PDLCon.ker_prod`, `PDLCon.leRel`, `PDLCon.Quotient`: PDL congruences forming a complete lattice, homomorphism kernels, and order-quotienting.
- `PDL.Ideal`, `PDL.Fil`, `PDL.toIdeal`, `PDL.toFil`, `PDL.PC`, `PDL.toPC`: complete lattices of ideals (including `∅`) and filters (ordered by reverse inclusion, including `∅`), canonical order-embedding homomorphisms, and Day's partial completion `PC(S)`.
- `QuasilatticeRel`, `QuasilatticeRel.Quotient`, `PDLTerm`, `skolemLe`, `skolemSup`, `skolemInf`, `skolemQuasilatticeRel`, `skolemPDL`, `skolem_iff_holds_all_lattices`, `instDecidableRelSkolemLe`: Skolem's relational quasilattice closure, decidability on finite carriers, quotient PDL, and soundness and completeness for lattice Horn formulas.
- `ThreeVee`, `ThreeVee.sup?_left_right_eq_none`, `skolem_inconsistent_example`, `skolem_consistent_example`: `[Nontrivial]` positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Skolem's polynomial-time relational closure algorithm deciding universal Horn implications in lattice theory. (3 declarations; Burris 1995)

**Sources**: [Day 1970](https://doi.org/10.4153/cmb-1970-051-0), *A Simple Solution to the Word Problem for Lattices*; [Burris 1995](https://doi.org/10.1002/malq.19950410204), *Polynomial Time Uniform Word Problems*; [Freese, Jezek & Nation 1995](https://doi.org/10.1090/surv/042), *Free Lattices*


### Projective Lattices, Retracts, and Kostinsky's Theorem

`PaperLib.Order.FreeLattice.Projective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FreeLattice/Projective.lean) · 14 public theorems · 4 definitions · 581 lines

This module develops projective lattices (`Lattice.IsProjectiveLattice`), lattice retracts (`Lattice.IsRetractOf`), the equivalence between projectivity and retracts of free lattices (`[FJN Thm 5.1]`), Kostinsky's characterization of finitely generated projective lattices (`Lattice.fg_isProjectiveLattice_tfae`), and positive/negative witnesses (`DiamondM3`, `Fin 3`, `Finset (Fin 4)`).

**Main declarations**

- `Lattice.IsProjectiveLattice`, `Lattice.IsRetractOf`, `Lattice.isProjectiveLattice_freeLattice`, `Lattice.IsProjectiveLattice.of_retract`.
- `Lattice.isProjectiveLattice_tfae`, `Lattice.fg_isProjectiveLattice_tfae`.
- `Lattice.DiamondM3`, `Lattice.exists_bounded_projective_chain`, `Lattice.finsetFinFour_bounded_not_projective`.

**Literature-linked results**

- *theorem, exact match* — Characterization of projective lattices as retracts of free lattices. (2 declarations; Freese, Jezek & Nation 1995)
- *theorem, exact match* — Kostinsky's theorem: a finitely generated lattice is projective iff it is bounded and satisfies Whitman's condition (W). (1 declaration; Kostinsky 1972)

**Sources**: [Freese, Jezek & Nation 1995](https://doi.org/10.1090/surv/042), *Free Lattices*; [Kostinsky 1972](https://doi.org/10.2140/pjm.1972.40.111), *Projective lattices and bounded homomorphisms*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Day's `W`-Cover Construction, Projectivity, and Finite-Bounded Approximation

`PaperLib.Order.FreeLattice.WCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FreeLattice/WCover.lean) · 11 public theorems · 24 definitions · 1,439 lines

Formalizes product interval doubling (`Lattice.IntervalDoubling.prodOrderIso`), a refutation under standard Lean axioms of the unrestricted `W`-cover specification `PaperLib.Lattice.IsWCover` on `FD(3)` (`Lattice.not_exists_isWCover_freeDistribThree`), Day's iterated `(W)`-failure doubling cover and repaired projectivity characterization (`Lattice.IsBoundedWCover`, `Lattice.exists_dayCover_of_finite`, `Lattice.finite_isBoundedLattice_iff_exists_boundedWCover_projective`, `Lattice.isProjectiveLattice_of_isBoundedWCover_of_isBoundedLattice`), residual finite-boundedness of free lattices (`FreeLattice.exists_finite_bounded_quotient_separating`), and finite-bounded quotient separation for projective images of `PaperLib.PDL.FP S` (`PDL.FP.exists_finite_bounded_quotient_of_hom_projective`, `PDL.FP.exists_projective_quotient_finite_bounded`).

**Main declarations**

- `Lattice.IntervalDoubling.prodOrderIso`, `Lattice.IntervalDoubling.prodOrderIso_proj`
- `Lattice.not_exists_isWCover_freeDistribThree`
- `Lattice.IsBoundedWCover`, `Lattice.isBoundedWCover_def`, `Lattice.exists_dayCover_of_finite`, `Lattice.isProjectiveLattice_of_isBoundedWCover_of_isBoundedLattice`, `Lattice.finite_isBoundedLattice_iff_exists_boundedWCover_projective`
- `FreeLattice.exists_finite_bounded_quotient_separating`, `PDL.FP.exists_finite_bounded_quotient_of_hom_projective`, `PDL.FP.exists_projective_quotient_finite_bounded`
- `Lattice.bool_exists_boundedWCover_projective`, `Lattice.diamondM3_not_exists_boundedWCover_projective`

**Literature-linked results**

- *theorem, exact match* — Day's iterated doubling W-cover construction and equivalence between finite boundedness and admitting a bounded projective W-cover. (4 declarations; Day 1979)
- *theorem, close match* — Residual finite-boundedness of free lattices and finite-bounded quotient separation for projective images of finitely presented lattices. (3 declarations; Freese, Jezek & Nation 1995)

**Sources**: [Day 1979](https://doi.org/10.4153/cjm-1979-008-x), *Characterizations of Finite Lattices that are Bounded-Homomorphic Images or Sublattices of Free Lattices*; [Freese, Jezek & Nation 1995](https://doi.org/10.1090/surv/042), *Free Lattices*; [Day 1977](https://doi.org/10.1007/bf02485425), *Splitting lattices generate all lattices*


