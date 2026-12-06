# Anti Dendriform

Area `PaperLib.Algebra.AntiDendriform` of DeepMind's PaperLib: 9 modules, 847 public theorems, 202 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AssocMatchedPair` | 71 | Associative Bimodules, Matched Pairs, Bicrossed Products, Connes Cocycles, and O-Operators |
| `Basic` | 164 | Anti-Dendriform Rings and Algebras |
| `Coalgebra` | 77 | Anti-Dendriform Coalgebras and Coboundary D-Bialgebras |
| `ConnesCocycle` | 100 | Commutative Connes Cocycles, Compatible Anti-Dendriform Structures, and Double Constructions |
| `Duality` | 71 | Duality, Double Constructions, and Matched-Pair Equivalences for Anti-Dendriform Algebras |
| `MatchedPair` | 83 | Matched Pairs, Bicrossed Products, and Factorization of Anti-Dendriform Algebras |
| `OOperator` | 29 | Skew-Symmetric AD-YBE Solutions and Anti-Dendriform O-Operators |
| `Representation` | 156 | Representations, Semi-Direct Products, Duals, and O-Operators of Anti-Dendriform Algebras |
| `YangBaxter` | 96 | Coboundary Anti-Dendriform Coalgebras and the Anti-Dendriform Yang-Baxter Equation |

### Associative Bimodules, Matched Pairs, Bicrossed Products, Connes Cocycles, and O-Operators

`PaperLib.Algebra.AntiDendriform.AssocMatchedPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AntiDendriform/AssocMatchedPair.lean) · 71 public theorems · 14 definitions · 907 lines

Coordinate-free theory over an arbitrary commutative ring `R` of:

- non-unital associative algebra bimodules (`NonUnitalAlgebra.IsAssocBimodule`), regular bimodules, and dual bimodules (`NonUnitalAlgebra.IsAssocBimodule.dual`);
- matched pairs of non-unital associative algebras (`NonUnitalAlgebra.IsAssocMatchedPair`), the bicrossed product multiplication (`NonUnitalAlgebra.bicrossedMul`), the associativity characterization (`NonUnitalAlgebra.isAssocMatchedPair_iff_assoc`), and the bundled bicrossed algebra `NonUnitalAlgebra.AssocBicrossed`;
- commutative Connes cocycles (`NonUnitalAlgebra.IsCommConnesCocycle`) and the four-fold cyclic identity (`NonUnitalAlgebra.IsCommConnesCocycle.two_nsmul_cocycle_four`);
- associative O-operators (`NonUnitalAlgebra.IsAssocOOperator`) and the induced associative multiplication (`NonUnitalAlgebra.oOperatorMul`);
- characteristic-free `[Nontrivial R]` positive and negative witnesses for all four predicates.

**Main declarations**

- `NonUnitalAlgebra.IsAssocBimodule`, `NonUnitalAlgebra.isAssocBimodule_def`, `NonUnitalAlgebra.isAssocBimodule_iff`, `NonUnitalAlgebra.IsAssocBimodule.dual`, `NonUnitalAlgebra.regLeftMul`, `NonUnitalAlgebra.regRightMul`, `NonUnitalAlgebra.isAssocBimodule_regLeftMul_regRightMul`
- `NonUnitalAlgebra.IsAssocMatchedPair`, `NonUnitalAlgebra.isAssocMatchedPair_def`, `NonUnitalAlgebra.isAssocMatchedPair_iff`, `NonUnitalAlgebra.bicrossedMul`, `NonUnitalAlgebra.isAssocMatchedPair_iff_assoc`, `NonUnitalAlgebra.AssocBicrossed`, `NonUnitalAlgebra.AssocBicrossed.nonUnitalRing`, `NonUnitalAlgebra.AssocBicrossed.inl`, `NonUnitalAlgebra.AssocBicrossed.inr`
- `NonUnitalAlgebra.IsCommConnesCocycle`, `NonUnitalAlgebra.isCommConnesCocycle_def`, `NonUnitalAlgebra.isCommConnesCocycle_iff`, `NonUnitalAlgebra.IsCommConnesCocycle.two_nsmul_cocycle_four`
- `NonUnitalAlgebra.IsAssocOOperator`, `NonUnitalAlgebra.isAssocOOperator_def`, `NonUnitalAlgebra.isAssocOOperator_iff`, `NonUnitalAlgebra.oOperatorMul`, `NonUnitalAlgebra.IsAssocBimodule.oOperatorMul_assoc`

**Literature-linked results**

- *theorem, exact match* — Non-unital associative bimodules, matched pairs and bicrossed products, commutative Connes cocycles, and associative O-operators (relative Rota-Baxter operators). (7 declarations; Bai 2010; Takeuchi 1981; Bai, Bellier, Guo & Ni 2012)
- *theorem, exact match* — Bicrossed-product associativity characterization of matched pairs and induced associative multiplication from an O-operator. (5 declarations; Bai 2010; Takeuchi 1981; Bai, Bellier, Guo & Ni 2012)

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Bai 2010](https://doi.org/10.4171/jncg/64), *Double constructions of Frobenius algebras, Connes cocycles and their duality*; [Takeuchi 1981](https://doi.org/10.1080/00927878108822621), *Matched pairs of groups and bismash products of hopf algebras*; [Bai, Bellier, Guo & Ni 2012](https://doi.org/10.1093/imrn/rnr266), *Splitting of Operations, Manin Products, and Rota–Baxter Operators*


### Anti-Dendriform Rings and Algebras

`PaperLib.Algebra.AntiDendriform.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AntiDendriform/Basic.lean) · 164 public theorems · 33 definitions · 1,465 lines

This module defines anti-dendriform rings and algebras over an arbitrary commutative ring `R`, develops their total associative multiplication (`AntiDendriformTotal`), left/right multiplication operators (`lSucc`, `rSucc`, `lPrec`, `rPrec`, `lDot`, `rDot`), anti-Zinbiel algebras (`IsAntiZinbiel`), homomorphisms, equivalences, automorphism groups, subalgebras, two-sided ideals, and quotient anti-dendriform algebras, and provides nontrivial positive and negative witnesses.

**Main declarations**

- `AntiDendriformRing`, `AntiDendriformModule`: anti-dendriform rings and `R`-algebras, together with `AntiDendriformRing.dot`, derived `(A1)` equalities, and `AntiDendriformRing.abelian` / `AntiDendriformModule.abelian`.
- `AntiDendriformModule.lSucc`, `AntiDendriformModule.rSucc`, `AntiDendriformModule.lPrec`, `AntiDendriformModule.rPrec`, `AntiDendriformModule.lDot`, `AntiDendriformModule.rDot`: bundled left and right multiplication operators into `Module.End R A`.
- `AntiDendriformTotal`, `AntiDendriformTotal.ofTotal`, `AntiDendriformTotal.instNonUnitalRing`: type synonym equipping an anti-dendriform ring or algebra with its associative total product `x · y = x ≻ y + x ≺ y`.
- `IsAntiZinbiel`: predicate for anti-Zinbiel rings (`x ≻ y = y ≺ x`), implying commutativity of the total product.
- `LinearMap.IsAntiDendriformHom`, `LinearEquiv.IsAntiDendriformEquiv`, `AntiDendriform.Aut`, `Submodule.IsAntiDendriformSubalgebra`, `Submodule.IsAntiDendriformIdeal`, `Submodule.IsAntiDendriformIdeal.quotientAntiDendriformRing`, `Submodule.mkQ_isAntiDendriformHom`, `Submodule.IsAntiDendriformIdeal.quotient_unique`: morphism, automorphism subgroup, subalgebra, two-sided ideal, and quotient algebra APIs on canonical Mathlib carriers.
- `AntiDendriform.TruncatedCubic`, `AntiDendriform.QuadraticNilpotent`: nontrivial positive and negative witnesses separating abelian, anti-Zinbiel, non-anti-Zinbiel, subalgebra, and ideal properties over `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Anti-dendriform rings and algebras (splitting associativity via ≺ and ≻), total associative product, anti-Zinbiel algebras, morphisms, subalgebras, and ideals. (10 declarations; Bai, Bellier, Guo & Ni 2012; Loday 2007; Ebrahimi-Fard 2002)
- *theorem, exact match* — Ideal/subalgebra characterizations and concrete finite-dimensional anti-dendriform witnesses separating ideals from subalgebras and anti-Zinbiel algebras. (5 declarations; Bai, Bellier, Guo & Ni 2012; Loday 2007)

**Sources**: [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Bai, Bellier, Guo & Ni 2012](https://doi.org/10.1093/imrn/rnr266), *Splitting of Operations, Manin Products, and Rota–Baxter Operators*; [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*; [Ebrahimi-Fard 2002](https://doi.org/10.1023/a:1020712215075), *Loday-Type Algebras and the Rota–Baxter Relation*


### Anti-Dendriform Coalgebras and Coboundary D-Bialgebras

`PaperLib.Algebra.AntiDendriform.Coalgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AntiDendriform/Coalgebra.lean) · 77 public theorems · 20 definitions · 1,266 lines

This module develops anti-dendriform coalgebras, anti-dendriform D-bialgebras, and coboundary anti-dendriform comultiplications over an arbitrary commutative ring `R`, proving coassociativity of the total coproduct `Δ = ΔSucc + ΔPrec`, the six compatibility characterizations `(CD1)`–`(CD6)` for coboundary comultiplications, automatic compatibility in the skew-symmetric equal-tensor case, and nontrivial positive and negative witnesses.

**Main declarations**

- `AntiDendriform.IsCoalgebra`: anti-dendriform coalgebra predicate `(Ca1)` and `(Ca2)` for a pair of linear maps `ΔSucc ΔPrec : A →ₗ[R] A ⊗[R] A`, together with total-coproduct coassociativity `AntiDendriform.IsCoalgebra.coassoc_add`.
- `AntiDendriform.IsCompatD1`, `AntiDendriform.IsCompatD2`, `AntiDendriform.IsCompatD3`, `AntiDendriform.IsCompatD4`, `AntiDendriform.IsCompatD5`, `AntiDendriform.IsCompatD6`, `AntiDendriform.IsBialgebraCompat`, `AntiDendriform.IsDBialgebra`: individual and bundled compatibility equations `(D1)`–`(D6)` and anti-dendriform D-bialgebra predicate.
- `AntiDendriform.coboundaryComulSucc`, `AntiDendriform.coboundaryComulPrec`: coboundary comultiplications associated to tensors `rSucc rPrec : A ⊗[R] A`, automatic `(D1)` and `(D2)` compatibility, exact `(D3)`–`(D6)` characterizations, and automatic `IsBialgebraCompat` for skew-symmetric `r` (`r + τ r = 0`).
- `AntiDendriform.exists_nontrivial_isCoalgebra`, `AntiDendriform.not_isCoalgebra_offDiag_zero`, `AntiDendriform.QuadraticNilpotent.isDBialgebra_comulSucc`, `AntiDendriform.QuadraticNilpotent.isCoalgebra_and_not_isDBialgebra_coord₁`: nontrivial positive and negative witnesses for `IsCoalgebra` and `IsDBialgebra`.

**Literature-linked results**

- *theorem, exact match* — Anti-dendriform coalgebras, D-bialgebra compatibility conditions (CD1)-(CD6), and coboundary split comultiplications. (10 declarations; Bai 2010; Bai, Bellier, Guo & Ni 2012; Loday 2007)
- *theorem, exact match* — Coassociativity identities, coboundary compatibility reductions, automatic D-bialgebra compatibility for skew-symmetric tensors, and explicit D-bialgebra witness. (5 declarations; Bai 2010; Bai, Bellier, Guo & Ni 2012)

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Bai 2010](https://doi.org/10.4171/jncg/64), *Double constructions of Frobenius algebras, Connes cocycles and their duality*; [Bai, Bellier, Guo & Ni 2012](https://doi.org/10.1093/imrn/rnr266), *Splitting of Operations, Manin Products, and Rota–Baxter Operators*; [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*


### Commutative Connes Cocycles, Compatible Anti-Dendriform Structures, and Double Constructions

`PaperLib.Algebra.AntiDendriform.ConnesCocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AntiDendriform/ConnesCocycle.lean) · 100 public theorems · 36 definitions · 1,479 lines

This module develops the relationship between commutative Connes cocycles on non-unital associative algebras and compatible anti-dendriform algebra structures, together with the double construction on `A₁ × Module.Dual R A₁`.

**Main declarations**

- `NonUnitalAlgebra.IsConnesCompatible`, `NonUnitalAlgebra.isConnesCompatible_def`, `NonUnitalAlgebra.isConnesCompatible_iff`: relational compatibility between `ω` and `(succ, prec)`.
- `NonUnitalAlgebra.IsConnesCompatible.unique_of_separatingLeft`, `NonUnitalAlgebra.IsConnesCompatible.succ_add_prec_eq_mul`, `NonUnitalAlgebra.IsConnesCompatible.antiDendriformRing`, `NonUnitalAlgebra.IsConnesCompatible.antiDendriformModule`: uniqueness, total-product splitting, and anti-dendriform axioms from a left-separating commutative Connes cocycle.
- `NonUnitalAlgebra.connesSucc`, `NonUnitalAlgebra.connesPrec`, `NonUnitalAlgebra.antiDendriformRingOfConnesEquiv`, `NonUnitalAlgebra.antiDendriformModuleOfConnesEquiv`, `NonUnitalAlgebra.antiDendriformRingOfConnesFiniteDimensional`, `NonUnitalAlgebra.antiDendriformModuleOfConnesFiniteDimensional`: explicit compatible anti-dendriform structures from strongly nondegenerate or finite-dimensional cocycles.
- `NonUnitalAlgebra.doublePairing`, `NonUnitalAlgebra.doublePairingEquiv`, `NonUnitalAlgebra.BilinAlg`, `NonUnitalAlgebra.IsDoubleConnesConstruction`, `NonUnitalAlgebra.IsDoubleConnesConstruction.antiDendriformRing`, `NonUnitalAlgebra.IsDoubleConnesConstruction.antiDendriformModule`, `NonUnitalAlgebra.IsDoubleConnesConstruction.fst_isAntiDendriformSubalgebra`, `NonUnitalAlgebra.IsDoubleConnesConstruction.snd_isAntiDendriformSubalgebra`, `NonUnitalAlgebra.IsDoubleConnesConstruction.unique_connesCompatible`: canonical pairing, strong nondegeneracy equivalence, and double construction proposition.
- `NonUnitalAlgebra.TwoStepRat`, `NonUnitalAlgebra.twoStepDoubleMul`, `NonUnitalAlgebra.isDoubleConnesConstruction_twoStepDoubleMul`, `NonUnitalAlgebra.CharTwoCounterexample`, `NonUnitalAlgebra.CharTwoCounterexample.not_antiDendriform_of_charTwo`: nontrivial non-abelian double construction over `ℚ` and sharp characteristic-`2` counterexample over `ZMod 2`.

**Literature-linked results**

- *theorem, exact match* — Connes-compatible anti-dendriform structures induced by nondegenerate commutative Connes cocycles and double Connes constructions on A₁ × A₁*. (6 declarations; Bai 2010; Bai, Bellier, Guo & Ni 2012)
- *theorem, exact match* — Uniqueness and construction of compatible anti-dendriform products from nondegenerate commutative Connes cocycles (with characteristic-2 sharpness counterexample). (5 declarations; Bai 2010; Bai, Bellier, Guo & Ni 2012)

**Sources**: [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Loday 1998](https://doi.org/10.1007/978-3-662-11389-9), *Cyclic Homology*; [Bai 2010](https://doi.org/10.4171/jncg/64), *Double constructions of Frobenius algebras, Connes cocycles and their duality*; [Bai, Bellier, Guo & Ni 2012](https://doi.org/10.1093/imrn/rnr266), *Splitting of Operations, Manin Products, and Rota–Baxter Operators*


### Duality, Double Constructions, and Matched-Pair Equivalences for Anti-Dendriform Algebras

`PaperLib.Algebra.AntiDendriform.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AntiDendriform/Duality.lean) · 71 public theorems · 20 definitions · 1,385 lines

This module establishes the duality and matched-pair characterization theorems for finitely generated free anti-dendriform algebras over a commutative ring `R`:

1. **Double construction equivalence**: under `[Invertible (2 : R)]` and `[Module.Free R A] [Module.Finite R A]`, for `e : B ≃ₗ[R] Module.Dual R A`, existence of a compatible double construction of a commutative Connes cocycle (`HasCompatibleDoubleConnes e`), the coadjoint anti-dendriform matched-pair condition, and the dual associative matched-pair condition on `AntiDendriformTotal A` and `AntiDendriformTotal B` are equivalent (`List.TFAE` and pairwise `_iff`, with field specialization under `[Field k] [NeZero (2 : k)]`).
2. **Coalgebra duality and D-bialgebra characterization**: characteristic-free over any commutative ring `R` with `[Module.Free R A] [Module.Finite R A]`, dualizing bilinear operations on `B` along `e` yields comultiplications satisfying `IsCoalgebra` iff the operations satisfy the anti-dendriform axioms on `B`. For anti-dendriform algebras `A` and `B`, `IsDBialgebra` on `A`, `(D1)`–`(D3)` on both `A` and `B`, and the dual associative matched-pair condition are equivalent; under `[Invertible (2 : R)]`, all five duality conditions are equivalent.
3. **Nontrivial witnesses**: on `QuadraticNilpotent` over `ℚ`, the anti-diagonal pairing satisfies all five conditions while the diagonal pairing satisfies `IsCoalgebra` and fails all five.

**Main declarations**

- Transfers: `AntiDendriformTotal.instModuleFree`, `AntiDendriformTotal.instModuleFinite`, `totalDualEquiv`, `dualTotalEquiv`, `dualTotalMul`, `doubleInl`, `doubleInr`; `NonUnitalAlgebra.IsAssocBimodule.conj`, `AntiDendriformModule.IsRepresentation.conj`, `dualActionOn`, `evalEquivOfDual`, `evalDualActionOn`, `isRepresentation_coadjointOn`, `isAssocBimodule_coadjointOn_total`.
- Double construction: `HasCompatibleDoubleConnes`, `doubleConstruction_tfae`, `doubleConstruction_tfae_of_field`, `hasCompatibleDoubleConnes_iff_isMatchedPair_coadjoint`, `isMatchedPair_coadjoint_iff_isAssocMatchedPair_coadjoint`, `hasCompatibleDoubleConnes_iff_isAssocMatchedPair_coadjoint`.
- Dual coalgebras & D-bialgebras: `dualizeMul`, `dualComul`, `dualComulDual`, `dualComulSucc`, `dualComulPrec`, `dualComulDualSucc`, `dualComulDualPrec`, `isCoalgebra_dualComul_iff`, `isCoalgebra_dualComul`, `isCoalgebra_dualComulDual`, `isDBialgebra_matchedPair_tfae`, `isDBialgebra_matchedPair_tfae_of_field`, `isDBialgebra_dualComul_iff_compat_and_dual`, `isDBialgebra_dualComul_iff_isAssocMatchedPair`, `compat_and_dual_iff_isAssocMatchedPair`, `antiDendriformDuality_tfae`, `antiDendriformDuality_tfae_of_field`.
- Witnesses: `QuadraticNilpotent.exists_nontrivial_duality_positive`, `QuadraticNilpotent.exists_nontrivial_duality_negative`.

**Literature-linked results**

- *theorem, exact match* — Compatible double Connes-cocycle predicate and finite-rank dualization between anti-dendriform multiplications and comultiplications. (7 declarations; Bai 2010; Bai, Bellier, Guo & Ni 2012)
- *theorem, exact match* — Equivalence among anti-dendriform D-bialgebras, coadjoint matched pairs of anti-dendriform/associative algebras, and compatible double Connes constructions. (5 declarations; Bai 2010; Bai, Bellier, Guo & Ni 2012)

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Bai 2010](https://doi.org/10.4171/jncg/64), *Double constructions of Frobenius algebras, Connes cocycles and their duality*; [Bai, Bellier, Guo & Ni 2012](https://doi.org/10.1093/imrn/rnr266), *Splitting of Operations, Manin Products, and Rota–Baxter Operators*


### Matched Pairs, Bicrossed Products, and Factorization of Anti-Dendriform Algebras

`PaperLib.Algebra.AntiDendriform.MatchedPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AntiDendriform/MatchedPair.lean) · 83 public theorems · 21 definitions · 1,405 lines

Matched pairs and bicrossed products of anti-dendriform algebras over a commutative ring `R`, the induced matched pair of associated associative algebras, unique factorization into complementary anti-dendriform subalgebras, and nontrivial positive and negative witnesses.

**Main declarations**

- `AntiDendriformModule.IsHalfMatchedPair`, `AntiDendriformModule.IsMatchedPair`, `AntiDendriformModule.isMatchedPair_def`, `AntiDendriformModule.isMatchedPair_iff`, `AntiDendriformModule.isMatchedPair_zero`, `AntiDendriformModule.IsMatchedPair.symm`: matched pairs via representations and compatibility families `(M1)`–`(M12)`.
- `AntiDendriformModule.bicrossedSucc`, `AntiDendriformModule.bicrossedPrec`, `AntiDendriformModule.bicrossedDot`, `AntiDendriformModule.isMatchedPair_iff_bicrossed`: `R`-bilinear bicrossed operations on `A₁ × A₂` and characterization of matched pairs.
- `AntiDendriform.Bicrossed`, `AntiDendriform.Bicrossed.toProdEquiv`, `AntiDendriform.Bicrossed.inl`, `AntiDendriform.Bicrossed.inr`, `AntiDendriform.Bicrossed.isCompl_range_inl_range_inr`: pure-data bicrossed carrier, instances under `[Fact (IsMatchedPair ...)]`, subalgebra embeddings, and complementarity.
- `AntiDendriformTotal.liftTotalEnd`, `AntiDendriformModule.IsMatchedPair.isAssocMatchedPair_dot`, `AntiDendriform.Bicrossed.totalAssocBicrossedEquiv`, `AntiDendriform.Bicrossed.totalAssocBicrossedHom`, `AntiDendriform.Bicrossed.totalAssocBicrossedInv`: induced associative matched pair and `R`-linear ring isomorphism with `NonUnitalAlgebra.AssocBicrossed`.
- `AntiDendriform.bicrossedAddEquiv`, `AntiDendriform.existsUnique_isMatchedPair_of_isCompl_range`, `AntiDendriform.existsUnique_isMatchedPair_of_isCompl_subalgebra`: unique factorization into complementary anti-dendriform subalgebras.
- `AntiDendriform.exists_nonzero_isMatchedPair`, `AntiDendriform.exists_not_isMatchedPair`: nontrivial positive and negative witnesses over `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Matched pairs and bicrossed products of anti-dendriform algebras and comparison with the associated associative bicrossed product. (6 declarations; Bai 2010; Takeuchi 1981; Majid 1990)
- *theorem, exact match* — Bicrossed-product characterization of anti-dendriform matched pairs, induced associative matched pair, and unique factorization into complementary subalgebras. (4 declarations; Bai 2010; Takeuchi 1981; Majid 1990)

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Bai 2010](https://doi.org/10.4171/jncg/64), *Double constructions of Frobenius algebras, Connes cocycles and their duality*; [Takeuchi 1981](https://doi.org/10.1080/00927878108822621), *Matched pairs of groups and bismash products of hopf algebras*; [Majid 1990](https://doi.org/10.2140/pjm.1990.141.311), *Matched pairs of Lie groups associated to solutions of the Yang-Baxter equations*


### Skew-Symmetric AD-YBE Solutions and Anti-Dendriform O-Operators

`PaperLib.Algebra.AntiDendriform.OOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AntiDendriform/OOperator.lean) · 29 public theorems · 7 definitions · 1,006 lines

This module develops the correspondence between skew-symmetric solutions of the anti-dendriform Yang-Baxter equation (`AntiDendriform.IsADYBESolution`) and O-operators over an arbitrary commutative ring `R` (assuming `[Module.Free R _] [Module.Finite R _]` where dual-basis or `dualTensorHomEquiv` identifications are mathematically required).

**Main declarations**

- `AntiDendriform.tensorToDualMap`: canonical `R`-linear map `T_r : Module.Dual R A →ₗ[R] A` sending `ξ` to `(TensorProduct.lid R A) ((LinearMap.rTensor A ξ) r)`.
- `AntiDendriform.tripleDualPairing`: triple pairing `ζ ⊗ ξ ⊗ η` on `A ⊗[R] (A ⊗[R] A)`.
- `AntiDendriform.dual_dot_tensorToDualMap_eq`, `AntiDendriform.dual_tensorToDualMap_dualAction_rPrec_eq`, `AntiDendriform.dual_tensorToDualMap_dualAction_lSucc_eq`, `AntiDendriform.dual_oOperatorCoadjoint_eq_tripleDualPairing_adYBETensor`: triple-pairing identities relating `tensorToDualMap r` and `adYBETensor r`.
- `AntiDendriform.isAssocOOperator_coadjoint_iff`, `AntiDendriform.isADYBESolution_iff_assocOOperator_coadjoint`, `AntiDendriform.isADYBESolution_iff_isAssocOOperator`: equivalence between skew-symmetric AD-YBE solutions `r : A ⊗[R] A` and associative O-operators `T_r : Module.Dual R A →ₗ[R] A` of `AntiDendriformTotal A` for the coadjoint bimodule `(-rPrec*, -lSucc*)`.
- `AntiDendriform.instFactDualIsRepresentation`, `AntiDendriform.semidirectOOpTensor`, `AntiDendriform.semidirectOOpTensor_sub_comm_skewSymm`, `AntiDendriform.adYBETensor_semidirectOOpTensor_sub_comm_eq`, `AntiDendriform.isADYBESolution_semidirectOOpTensor_sub_comm_iff`: semi-direct product equivalence sending `T : V →ₗ[R] A` to `r_T = T - τ(T)` in `(A ⋉ V*) ⊗[R] (A ⋉ V*)`.
- `AntiDendriform.exists_nonzero_tensorToDualMap_isAssocOOperator`, `AntiDendriform.exists_skewSymm_tensorToDualMap_not_isAssocOOperator`, `AntiDendriform.exists_nonzero_semidirect_isADYBESolution_of_isOOperator`, `AntiDendriform.exists_semidirect_not_isADYBESolution_of_not_isOOperator`: positive and negative examples over `ℚ` on nontrivial anti-dendriform algebras.

**Literature-linked results**

- *theorem, exact match* — 2-tensor-to-linear-map contraction, triple dual pairing, and semi-direct product O-operator r-matrix tensor. (3 declarations; Bai 2010; Bai, Bellier, Guo & Ni 2012; Bai 2008)
- *theorem, exact match* — Equivalence between skew-symmetric AD-YBE solutions and associative O-operators on the coadjoint bimodule, and semi-direct product construction of AD-YBE solutions. (4 declarations; Bai 2010; Bai, Bellier, Guo & Ni 2012; Bai 2008)

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Bai 2010](https://doi.org/10.4171/jncg/64), *Double constructions of Frobenius algebras, Connes cocycles and their duality*; [Bai, Bellier, Guo & Ni 2012](https://doi.org/10.1093/imrn/rnr266), *Splitting of Operations, Manin Products, and Rota–Baxter Operators*; [Bai 2008](https://doi.org/10.1142/s0219199708002752), *Left-symmetric bialgebras and an analogue of the classical Yang-Baxter equation*


### Representations, Semi-Direct Products, Duals, and O-Operators of Anti-Dendriform Algebras

`PaperLib.Algebra.AntiDendriform.Representation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AntiDendriform/Representation.lean) · 156 public theorems · 22 definitions · 1,461 lines

This module develops the coordinate-free representation theory of anti-dendriform algebras over an arbitrary commutative ring `R`, including semi-direct products, dual and regular representations, induced associative bimodules over the total associative algebra `AntiDendriformTotal A`, and anti-dendriform O-operators.

**Main declarations**

- `AntiDendriformModule.IsRepresentation`: representations `(lSucc, rSucc, lPrec, rPrec)` of an anti-dendriform `R`-algebra `A` on an `R`-module `V` via identities `(R1)`–`(R6)`, together with component and pointwise projections and the derived `(R7)` commutativity identity `IsRepresentation.rDot_comp_lDot`.
- `AntiDendriformModule.semidirectSucc`, `AntiDendriformModule.semidirectPrec`, `AntiDendriformModule.semidirectDot`, `AntiDendriformModule.isRepresentation_iff_semidirect`, `AntiDendriform.Semidirect`: bilinear semi-direct product operations on `A × V`, the `iff` characterization of representations by the anti-dendriform axioms on `A × V`, and the bundled semi-direct product carrier `Semidirect lSucc rSucc lPrec rPrec` equipped with `AntiDendriformRing` and `AntiDendriformModule R` instances under `[Fact (IsRepresentation lSucc rSucc lPrec rPrec)]`.
- `AntiDendriformModule.dualAction`, `AntiDendriformTotal.ofTotalLinearEquiv`, `AntiDendriformTotal.liftAction`: dual operator action `f ↦ f*` on `Module.Dual R V` and linear transfer of actions along `A ≃ₗ[R] AntiDendriformTotal A`.
- `AntiDendriformModule.IsRepresentation.isAssocBimodule_neg`, `AntiDendriformModule.IsRepresentation.isAssocBimodule_dot`, `AntiDendriformModule.IsRepresentation.dual`, `AntiDendriformModule.IsRepresentation.isAssocBimodule_dual_neg`, `AntiDendriformModule.IsRepresentation.isAssocBimodule_dual_dot`: all five parts of the induced associative bimodule and dual representation correspondence.
- `AntiDendriformModule.isRepresentation_regular`, `AntiDendriformModule.isRepresentation_coadjoint`, `AntiDendriformModule.isAssocBimodule_regular_neg`, `AntiDendriformModule.isAssocBimodule_regular_dot`, `AntiDendriformModule.isAssocBimodule_coadjoint_neg`, `AntiDendriformModule.isAssocBimodule_coadjoint_dot`: the regular and coadjoint representations of an anti-dendriform algebra and their induced associative bimodules.
- `AntiDendriformModule.IsOOperator`, `AntiDendriformModule.oOperatorSucc`, `AntiDendriformModule.oOperatorPrec`, `AntiDendriform.OOperatorAlgebra`: anti-dendriform O-operators, reduction to associative O-operators on `AntiDendriformTotal A`, induced anti-dendriform algebra structure on `V`, and homomorphism property of `T`.
- `AntiDendriform.exists_nonzero_isRepresentation`, `AntiDendriform.exists_not_isRepresentation`, `AntiDendriform.exists_nonzero_isOOperator`, `AntiDendriform.exists_not_isOOperator`: `[Nontrivial]` positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Representations, semi-direct products, dual representations, and O-operators of anti-dendriform algebras with their induced anti-dendriform structure. (7 declarations; Bai, Bellier, Guo & Ni 2012; Bai 2010; Loday 2007)
- *theorem, exact match* — Induced associative O-operator on the total algebra and homomorphism property of the O-operator algebra target map. (5 declarations; Bai, Bellier, Guo & Ni 2012; Bai 2010)

**Sources**: [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Bai, Bellier, Guo & Ni 2012](https://doi.org/10.1093/imrn/rnr266), *Splitting of Operations, Manin Products, and Rota–Baxter Operators*; [Bai 2010](https://doi.org/10.4171/jncg/64), *Double constructions of Frobenius algebras, Connes cocycles and their duality*; [Loday 2007](https://doi.org/10.1007/3-540-45328-8_2), *Dialgebras*


### Coboundary Anti-Dendriform Coalgebras and the Anti-Dendriform Yang-Baxter Equation

`PaperLib.Algebra.AntiDendriform.YangBaxter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/AntiDendriform/YangBaxter.lean) · 96 public theorems · 29 definitions · 1,124 lines

This module develops tensor-leg bilinear operations in `A ⊗[R] (A ⊗[R] A)`, proves the exact coboundary coalgebra characterizations `(CD7)`–`(CD10)` and anti-dendriform D-bialgebra characterization `(CD3)`–`(CD10)` over an arbitrary commutative ring `R`, introduces the anti-dendriform Yang-Baxter equation (`adYBETensor`, `IsADYBESolution`), proves its cyclic symmetries and skew-symmetric coboundary specializations, and provides nontrivial `ℚ`-witnesses.

**Main declarations**

- `AntiDendriform.cyclicPerm123`, `AntiDendriform.cyclicPerm132`, `AntiDendriform.mapLeg1`, `AntiDendriform.mapLeg2`, `AntiDendriform.mapLeg3`: cyclic permutations and slot maps.
- `AntiDendriform.leg12Op13`, `AntiDendriform.leg23Op12`, `AntiDendriform.leg13Op23`, together with `leg12Succ13`, `leg12Prec13`, `leg12Dot13`, `leg23Succ12`, `leg23Prec12`, `leg23Dot12`, `leg13Succ23`, `leg13Prec23`, `leg13Dot23`: general and anti-dendriform tensor-leg bilinear maps.
- `AntiDendriform.IsCoboundaryCD7`–`AntiDendriform.IsCoboundaryCD10`, `AntiDendriform.isCoalgebra_coboundary_iff`, `AntiDendriform.isDBialgebra_coboundary_iff`: explicit difference/sum formulas and exact `(CD7)`–`(CD10)` and `(CD3)`–`(CD10)` criteria.
- `AntiDendriform.adYBETensor`, `AntiDendriform.IsADYBESolution`, `AntiDendriform.cyclicPerm123_adYBETensor_of_skewSymm`, `AntiDendriform.cyclicPerm132_adYBETensor_of_skewSymm`, `AntiDendriform.isDBialgebra_coboundary_skewSymm_iff`, `AntiDendriform.IsADYBESolution.isDBialgebra_coboundary_of_skewSymm`: the anti-dendriform Yang-Baxter equation, cyclic symmetries, and skew-symmetric coboundary D-bialgebra theory.
- `AntiDendriform.exists_nonzero_skewSymm_isADYBESolution`, `AntiDendriform.exists_skewSymm_not_isADYBESolution`, `AntiDendriform.TruncatedCubic.isDBialgebra_and_not_isADYBESolution`: nontrivial `ℚ`-witnesses.

**Literature-linked results**

- *theorem, exact match* — Coboundary coalgebra conditions (CD7)-(CD10) and the anti-dendriform Yang-Baxter equation (AD-YBE) tensor and solution predicate. (6 declarations; Bai 2010; Bai 2008; Aguiar 2000)
- *theorem, exact match* — Exact coboundary D-bialgebra characterization, sufficiency of skew-symmetric AD-YBE solutions, and separation witness showing AD-YBE is strictly stronger than coboundary D-bialgebra. (5 declarations; Bai 2010; Bai 2008; Aguiar 2000)

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Bai 2010](https://doi.org/10.4171/jncg/64), *Double constructions of Frobenius algebras, Connes cocycles and their duality*; [Bai 2008](https://doi.org/10.1142/s0219199708002752), *Left-symmetric bialgebras and an analogue of the classical Yang-Baxter equation*; [Aguiar 2000](https://doi.org/10.1023/a:1010818119040), *Pre-Poisson Algebras*


