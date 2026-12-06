# Valued Field

Area `PaperLib.ModelTheory.ValuedField` of DeepMind's PaperLib: 8 modules, 263 public theorems, 125 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `HFieldTheory` | 54 | Valued Differential Fields, Asymptotic Couples, and $H$-Fields |
| `HenselianImmediateKaplansky/AcvfQuantifierElimination` | 5 | Robinson Quantifier Elimination, Completeness of `ACVF_{p,q}`, and Definable Swiss Cheeses |
| `HenselianImmediateKaplansky/HenselNewtonLift` | 20 | Three-Sorted Denef–Pas Language and Multi-Step Hensel–Newton Root Lifting |
| `HenselianImmediateKaplansky/KaplanskyPseudoCauchy` | 24 | Ostrowski–Kaplansky Pseudo-Cauchy Sequences and Immediate Extensions |
| `HenselianImmediateKaplansky/SwissCheeseDecomposition` | 38 | One-Sorted ACVF Language, Valuative Balls, and Holly's Swiss-Cheese Decomposition |
| `MacintyrePadicPowerQE/MacintyrePadicPower` | 29 | Macintyre's p-Adic Power Predicates, Hensel–Krasner Clopenness, and Coset Index |
| `MacintyrePadicPowerQE/PasAngularElimination` | 35 | Holly's Swiss-Cheese Cell Decomposition and Pas's Angular-Component Language |
| `RobinsonHollySwissCheese/SwissCheeseBalls` | 58 | Robinson–Holly Ultrametric Swiss-Cheese Geometry and ACVF $C$-Minimality |

### Valued Differential Fields, Asymptotic Couples, and $H$-Fields

`PaperLib.ModelTheory.ValuedField.HFieldTheory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/ValuedField/HFieldTheory.lean) · 54 public theorems · 25 definitions · 950 lines

This module develops the general algebraic and model-theoretic foundations of valued differential fields, Rosenlicht asymptotic couples, and $H$-fields:

1. **Asymptotic dominance relations (`ValuationSubring.AsympDom`, `AsympStrictDom`, `AsympEquiv`, `AsympSim`, `HasSmallDerivation`)**: preorder, ultrametric, and multiplicative laws on any valuation subring $\mathcal{O}$ of a field $K$, equivalence-relation and group properties of asymptotic similarity $\sim$ on $K \setminus \{0\}$, and continuity of small derivations ($\partial \mathcal{o} \subseteq \mathcal{o} \implies \partial \mathcal{O} \subseteq \mathcal{O}$).
2. **Asymptotic couples (`AsymptoticCouple`)**: Rosenlicht's axioms on $(\Gamma, \psi)$, separation $\Psi < (\Gamma^{>0})'$, $H$-type monotonicity, gaps, groundedness, and gap/grounded obstructions to asymptotic integration.
3. **Ordered differential fields and $H$-fields (`Differential.constantSubring`, `constantSubfield`, `convexValuationSubring`, `IsHField`, `IsLiouvilleClosedHField`)**: convex valuation subring over the constant subfield, L'Hôpital-type asymptotic differentiation rules ($f \prec g \prec 1 \implies f' \prec g'$, $f \preceq g \prec 1 \implies f' \preceq g'$), and smallness + super-polynomial exponential growth ($f' = f \ne 0 \implies x^n \prec f$) whenever an element $x > C$ satisfies $x' = 1$.
4. **First-order languages (`FirstOrder.Language.orderedDiffRing`, `FirstOrder.Language.orderedValuedDiffRing`)**: canonical languages and structure/embedding constructors for ordered differential fields and ordered valued differential fields.

**Main declarations**

- `ValuationSubring.AsympDom`, `ValuationSubring.AsympStrictDom`, `ValuationSubring.AsympEquiv`, `ValuationSubring.AsympSim`, `ValuationSubring.HasSmallDerivation`, `ValuationSubring.deriv_mem_of_hasSmallDerivation`
- `AsymptoticCouple`, `AsymptoticCouple.IsHType`, `AsymptoticCouple.HasGap`, `AsymptoticCouple.IsGrounded`, `AsymptoticCouple.HasAsymptoticIntegration`, `AsymptoticCouple.not_hasGap_of_hasAsymptoticIntegration`
- `Differential.constantSubring`, `Differential.constantSubfield`, `Differential.convexValuationSubring`, `Differential.IsHField`, `Differential.IsLiouvilleClosedHField`, `Differential.IsHField.asympDom_deriv`, `Differential.IsHField.pow_asympStrictDom_of_deriv_eq_self`
- `FirstOrder.Language.orderedDiffRing`, `FirstOrder.Language.orderedValuedDiffRing`, `FirstOrder.structureOfOrderedDiffField`, `FirstOrder.structureOfOrderedValuedDiffField`, `FirstOrder.embeddingOfOrderedValuedDiffHom`

**Literature-linked results**

- *theorem, close match* — Equivalence and multiplicative laws of asymptotic similarity, continuity of small derivations (∂𝔬 ⊆ 𝔬 ⇒ ∂𝒪 ⊆ 𝒪), Rosenlicht's separation Ψ &lt; (Γ^{>0})′, and exclusion of gaps and groundedness under asymptotic integration. (8 declarations; Rosenlicht 1981; Aschenbrenner, van den Dries & van der Hoeven 2017)
- *theorem, close match* — L'Hôpital-type asymptotic differentiation rules in H-fields, automatic smallness when an infinite element satisfies x′ = 1, and super-polynomial growth x^n ≺ f of nonzero solutions to f′ = f. (6 declarations; Aschenbrenner & van den Dries 2002; Aschenbrenner, van den Dries & van der Hoeven 2017)

**Sources**: [Aschenbrenner, van den Dries & van der Hoeven 2017](https://doi.org/10.23943/princeton/9780691175423.001.0001), *Asymptotic Differential Algebra and Model Theory of Transseries*; [Aschenbrenner & van den Dries 2002](https://doi.org/10.1007/s002090000358), *H-fields and their Liouville extensions*; [Rosenlicht 1981](https://doi.org/10.2307/2374255), *On the Value Group of a Differential Valuation II*


### Robinson Quantifier Elimination, Completeness of `ACVF_{p,q}`, and Definable Swiss Cheeses

`PaperLib.ModelTheory.ValuedField.HenselianImmediateKaplansky.AcvfQuantifierElimination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/ValuedField/HenselianImmediateKaplansky/AcvfQuantifierElimination.lean) · 5 public theorems · 5 definitions · 1,371 lines

This module proves Robinson's quantifier elimination theorem for the theory `ACVF` of algebraically closed nontrivially valued fields, completeness of the characteristic completions `ACVF_{p,q}`, and Holly's characterization of one-variable definable sets as finite unions of Swiss cheeses under standard Lean axioms:

1. **Quantifier elimination (`robinson_acvf_quantifierElim`)**: substructure embeddings between models of `ACVF` extend to generated algebraically closed subfields via fraction-ring lifting and normal-extension valuation-ring alignment, and one-step ball-type extensions are realized in `κ`-saturated elementary extensions.
2. **Completeness of `ACVF_{p,q}` (`robinson_acvf_complete_char`)**: satisfiability in all three characteristic pairs `(0, 0)`, `(0, q)`, and `(p, p)`, together with isomorphism of the prime substructures, implies completeness by quantifier elimination.
3. **Swiss-cheese definability (`robinson_acvf_swissCheese_definable`, `robinson_acvf_swissCheese_quantifierElim`)**: every `1`-variable definable subset of a model `(K, O) ⊨ ACVF` is a finite union of Swiss cheeses, and conversely every finite union of Swiss cheeses is `acvfLang`-definable.

**Main declarations**

- `ModelTheory.MorleyKPTValued.robinson_acvf_quantifierElim`: Robinson quantifier elimination for `acvfTheory`.
- `ModelTheory.MorleyKPTValued.robinson_acvf_complete_char`: completeness of `acvfTheoryChar p q`.
- `ModelTheory.MorleyKPTValued.robinson_acvf_swissCheese_definable`: Swiss-cheese characterization of one-variable definable sets in `ACVF`.
- `ModelTheory.MorleyKPTValued.robinson_acvf_swissCheese_quantifierElim`: combined QE, completeness of `ACVF_{p,q}`, and Swiss-cheese definability.
- `ModelTheory.MorleyKPTValued.acvf_henselian_newtonLift_and_qe`: unifying Henselianity, Hensel–Newton root lifting, Robinson QE, completeness, and Swiss-cheese definability.

**Literature-linked results**

- *theorem, close match* — Robinson's quantifier elimination theorem (1956) for ACVF in the one-sorted divisibility language and completeness of the fixed-characteristic completions ACVF_{p,q}. (2 declarations; Robinson 1956; Marker 2002; Haskell, Hrushovski & Macpherson 2007)
- *theorem, close match* — Characterization of one-variable definable subsets of models of ACVF as finite unions of Swiss cheeses (C-minimality of ACVF) unified with Hensel–Newton root lifting and Robinson QE. (3 declarations; Holly 1995; Macpherson & Steinhorn 1996; Haskell, Hrushovski & Macpherson 2007)

**Sources**: [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Haskell, Hrushovski & Macpherson 2007](https://doi.org/10.1017/cbo9780511546471), *Stable Domination and Independence in Algebraically Closed Valued Fields*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Engler & Prestel 2005](https://doi.org/10.1007/3-540-30035-x), *Valued Fields*; [Robinson 1956](https://doi.org/10.1016/s0049-237x(08)x7071-5), *Complete Theories*; [Holly 1995](https://doi.org/10.2307/2275760), *Canonical forms for definable subsets of algebraically closed and real closed valued fields*; [Macpherson & Steinhorn 1996](https://doi.org/10.1016/0168-0072(95)00037-2), *On variants of o-minimality*


### Three-Sorted Denef–Pas Language and Multi-Step Hensel–Newton Root Lifting

`PaperLib.ModelTheory.ValuedField.HenselianImmediateKaplansky.HenselNewtonLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/ValuedField/HenselianImmediateKaplansky/HenselNewtonLift.lean) · 20 public theorems · 11 definitions · 608 lines

Flags: 4 formalization caveats

This module develops two foundational pillars for valued fields under standard Lean axioms:

1. **Three-sorted Denef–Pas language (`ValuedFieldSort`, `denefPasLang`, `denefPasStructure`, `denefPasEquivOfRingEquiv`)**: the three-sorted language `(K, Γ₀, k)` of Krull valued fields with field, residue-field, and ordered-value-group-with-zero operations together with the valuation `val` and totalized residue map `res`, functoriality of `denefPasEquivOfRingEquiv` under identity and composition, and a concrete non-vacuity witness on `ℚ⸨X⸩` (`denefPas_laurentSeries_witness`).
2. **Multi-step Hensel–Newton root lifting (`newtonStep`, `newtonIter`, `henselianValuedField_newtonIter_converges`, `henselianValuedField_newtonPolygon_lift`)**: explicit quadratic Newton-iteration convergence bounds and unique Henselian root lifting over arbitrary Krull valuation rings, accompanied by a non-unit-derivative witness on `ℚ⸨X⸩` (`henselianValuedField_laurentSeries_witness`) and a non-Henselian sharpness witness on `ℤ_{(5)} ⊂ ℚ` (`henselianValuedField_ratFive_negative_witness`).

**Public declarations** (extracted from source; the module docstring lists none)

`ValuedFieldSort`, `DenefPasFunc`, `DenefPasRel`, `denefPasLang`, `denefPasCarrier`, `denefPasResMap`, `denefPasResMap_of_mem`, `denefPasResMap_of_not_mem`, `denefPasStructure_val`, `denefPasStructure_res`, `denefPasStructure_vgLe`, `val_le_iff_div_mem`, `val_le_of_comap`, `denefPasEquivOfRingEquiv`, `denefPasEquivOfRingEquiv_vf`, `denefPasEquivOfRingEquiv_vg_val`, `denefPasEquivOfRingEquiv_rf_residue`, `denefPasEquivOfRingEquiv_refl`, `denefPasEquivOfRingEquiv_comp`, `denefPas_laurentSeries_witness`, `newtonStep`, `newtonStep_def`, `newtonIter`, `newtonIter_zero`, `newtonIter_succ`, `henselianValuedField_newtonIter_converges`, `henselianValuedField_newtonPolygon_lift`, `henselianValuedField_laurentSeries_witness`, `henselianValuedField_ratFive_negative_witness`

**Literature-linked results**

- *theorem, close match* — Quadratic valuation convergence of Newton–Raphson iterates and unique Hensel–Newton–Rychlík root lifting under v(f(a₀)) > 2 v(f′(a₀)) over Henselian Krull valuation rings. (4 declarations; Engler & Prestel 2005; Kuhlmann 2016)

**Sources**: [Engler & Prestel 2005](https://doi.org/10.1007/3-540-30035-x), *Valued Fields*; [Pas 1989](https://doi.org/10.1515/crll.1989.399.137), *Uniform p-adic cell decomposition and local zeta functions*; [Kuhlmann 2016](https://doi.org/10.1515/crelle-2014-0029), *The algebra and model theory of tame valued fields*; [Haskell, Hrushovski & Macpherson 2007](https://doi.org/10.1017/cbo9780511546471), *Stable Domination and Independence in Algebraically Closed Valued Fields*


### Ostrowski–Kaplansky Pseudo-Cauchy Sequences and Immediate Extensions

`PaperLib.ModelTheory.ValuedField.HenselianImmediateKaplansky.KaplanskyPseudoCauchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/ValuedField/HenselianImmediateKaplansky/KaplanskyPseudoCauchy.lean) · 24 public theorems · 13 definitions · 1,242 lines

Flags: 1 formalization caveat

This module develops Ostrowski–Kaplansky pseudo-Cauchy sequences in Krull valued fields under standard Lean axioms:

1. **Pseudo-Cauchy sequences and breadth**: defines `IsPseudoCauchySeq`, `IsPseudoLimit`, and the canonical breadth gauge `kaplanskyBreadth`, establishing breadth stability, strict monotonicity, finiteness, and the pseudo-limit characterization `kaplansky_isPseudoLimit_iff`.
2. **All-characteristic polynomial dichotomy**: defines `EventuallyValuationFixed`, `EventuallyValuationIncreasing`, `IsTranscendentalPseudoCauchy`, and `IsAlgebraicPseudoCauchy`, proving Kaplansky's all-characteristic polynomial dichotomy `kaplansky_polynomial_dichotomy` and mutual exclusivity `kaplansky_not_fixed_and_increasing`.
3. **Algebraic vs. transcendental immediate extensions**: proves the Ostrowski–Kaplansky immediate extension theorem `kaplansky_pseudoCauchy_algebraicOscillate`, yielding a minimal-degree monic irreducible polynomial in the algebraic case and the immediate transcendental extension `kaplanskyTranscendentalRatFuncVal` on `RatFunc K` in the transcendental case.

**Main definitions**

- `PaperLib.ModelTheory.ValuedField.IsPseudoCauchySeq`, `PaperLib.ModelTheory.ValuedField.IsPseudoLimit`, `PaperLib.ModelTheory.ValuedField.kaplanskyBreadth`: pseudo-Cauchy sequences, pseudo-limits, and the canonical breadth gauge.
- `PaperLib.ModelTheory.ValuedField.EventuallyValuationFixed`, `PaperLib.ModelTheory.ValuedField.EventuallyValuationIncreasing`, `PaperLib.ModelTheory.ValuedField.IsTranscendentalPseudoCauchy`, `PaperLib.ModelTheory.ValuedField.IsAlgebraicPseudoCauchy`: polynomial valuation behavior and transcendental vs. algebraic type.
- `PaperLib.ModelTheory.ValuedField.kaplanskyTranscendentalPolyVal`, `PaperLib.ModelTheory.ValuedField.kaplanskyTranscendentalRatFuncVal`: eventual valuation on `K[X]` and its extension to `RatFunc K` in the transcendental case.

**Main results**

- `PaperLib.ModelTheory.ValuedField.kaplanskyBreadth_eq_of_lt`, `PaperLib.ModelTheory.ValuedField.kaplanskyBreadth_strictMono`, `PaperLib.ModelTheory.ValuedField.kaplanskyBreadth_ne_top`, `PaperLib.ModelTheory.ValuedField.kaplansky_isPseudoLimit_iff`: breadth laws and pseudo-limit characterization.
- `PaperLib.ModelTheory.ValuedField.kaplansky_not_fixed_and_increasing`, `PaperLib.ModelTheory.ValuedField.kaplansky_polynomial_dichotomy`: Kaplansky's all-characteristic polynomial dichotomy.
- `PaperLib.ModelTheory.ValuedField.kaplansky_pseudoCauchy_algebraicOscillate`: Ostrowski–Kaplansky immediate extension theorem.

**Literature-linked results**

- *theorem, close match* — Strict monotonicity and pseudo-limit characterization of breadth, Kaplansky's all-characteristic polynomial valuation dichotomy, and algebraic vs. immediate transcendental extension dichotomy. (6 declarations; Kaplansky 1942)

**Sources**: [Kaplansky 1942](https://doi.org/10.1215/s0012-7094-42-00922-0), *Maximal fields with valuations*; [Engler & Prestel 2005](https://doi.org/10.1007/3-540-30035-x), *Valued Fields*; [Kuhlmann 2016](https://doi.org/10.1515/crelle-2014-0029), *The algebra and model theory of tame valued fields*


### One-Sorted ACVF Language, Valuative Balls, and Holly's Swiss-Cheese Decomposition

`PaperLib.ModelTheory.ValuedField.HenselianImmediateKaplansky.SwissCheeseDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/ValuedField/HenselianImmediateKaplansky/SwissCheeseDecomposition.lean) · 38 public theorems · 27 definitions · 1,014 lines

Flags: 1 formalization caveat

This module develops Robinson's one-sorted valued-field language `acvfLang`, the first-order theory `ACVF` (`acvfTheory`) and its fixed-characteristic completions `ACVF_{p,q}` (`acvfTheoryChar`), bidirectional model/valuation-subring extraction, and Holly's Swiss-cheese Boolean algebra, all proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **One-sorted Robinson language (`AcvfDivRel`, `acvfLang`, `acvfStructure`, `acvfTheory`, `acvfTheoryChar`)**: ring language extended by the binary divisibility predicate `div(x, y) ↔ v(x) ≤ v(y)`, structure and algebraic-closure extraction from models of `ACVF`, and term-to-polynomial translation helpers (`acvfSubTerm`, `acvfTermToPoly`).
2. **Valuative balls and Swiss cheeses (`ValBall`, `SwissCheese`, `IsFiniteUnionOfSwissCheeses`)**: ultrametric trichotomy of balls (`valBall_trichotomy`), Boolean-algebra closure of finite unions of Swiss cheeses (`acvf_swissCheese_booleanAlgebra`), Swiss-cheese decomposition of polynomial valuation inequalities and equalities over algebraically closed valued fields (`acvf_atomic_div_isFiniteUnionOfSwissCheeses`, `acvf_atomic_eq_isFiniteUnionOfSwissCheeses`), and a concrete non-vacuity witness (`swissCheese_nonempty_witness`).

**Main definitions**

- `ModelTheory.MorleyKPTValued.AcvfDivRel`, `ModelTheory.MorleyKPTValued.acvfDivLang`, `ModelTheory.MorleyKPTValued.acvfLang`, `ModelTheory.MorleyKPTValued.acvfDivRelSym`, `ModelTheory.MorleyKPTValued.acvfLHomRing`: one-sorted Robinson language of valued fields.
- `ModelTheory.MorleyKPTValued.acvfStructure`, `ModelTheory.MorleyKPTValued.acvfTheory`, `ModelTheory.MorleyKPTValued.acvfTheoryChar`: canonical `acvfLang`-structure and first-order theories `ACVF` and `ACVF_{p,q}`.
- `ModelTheory.MorleyKPTValued.acvfRingStruct`, `ModelTheory.MorleyKPTValued.acvfField`, `ModelTheory.MorleyKPTValued.acvfCompatRing`: ring reduct and algebraically closed field structure extracted from a model of `ACVF`.
- `ModelTheory.MorleyKPTValued.ValBall`, `ModelTheory.MorleyKPTValued.SwissCheese`, `ModelTheory.MorleyKPTValued.IsFiniteUnionOfSwissCheeses`: valuative balls, Swiss cheeses, and finite unions of Swiss cheeses.

**Main results**

- `ModelTheory.MorleyKPTValued.acvf_models_of_valSubring`, `ModelTheory.MorleyKPTValued.acvf_isAlgClosed`, `ModelTheory.MorleyKPTValued.acvf_extract_valSubring`: bidirectional correspondence between nontrivial valuation subrings of algebraically closed fields and models of `ACVF`.
- `ModelTheory.MorleyKPTValued.valBall_trichotomy`: ultrametric trichotomy for valuative balls.
- `ModelTheory.MorleyKPTValued.acvf_swissCheese_booleanAlgebra`: Boolean-algebra closure of finite unions of Swiss cheeses.
- `ModelTheory.MorleyKPTValued.acvf_atomic_div_isFiniteUnionOfSwissCheeses`, `ModelTheory.MorleyKPTValued.acvf_atomic_eq_isFiniteUnionOfSwissCheeses`: Holly's atomic Swiss-cheese decomposition for polynomial valuation inequalities and equalities.
- `ModelTheory.MorleyKPTValued.swissCheese_nonempty_witness`: concrete witness over `(ℚ, ℤ_{(5)})` and `AlgebraicClosure ℚ`.

**Literature-linked results**

- *theorem, close match* — Bidirectional valuation-subring correspondence for models of ACVF, ultrametric ball trichotomy, Boolean-algebra closure of finite unions of Swiss cheeses, and atomic polynomial Swiss-cheese decomposition. (6 declarations; Holly 1995; Macpherson & Steinhorn 1996; Haskell, Hrushovski & Macpherson 2007)

**Sources**: [Holly 1995](https://doi.org/10.2307/2275760), *Canonical forms for definable subsets of algebraically closed and real closed valued fields*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Haskell, Hrushovski & Macpherson 2007](https://doi.org/10.1017/cbo9780511546471), *Stable Domination and Independence in Algebraically Closed Valued Fields*; [Robinson 1956](https://doi.org/10.1016/s0049-237x(08)x7071-5), *Complete Theories*; [Macpherson & Steinhorn 1996](https://doi.org/10.1016/0168-0072(95)00037-2), *On variants of o-minimality*


### Macintyre's p-Adic Power Predicates, Hensel–Krasner Clopenness, and Coset Index

`PaperLib.ModelTheory.ValuedField.MacintyrePadicPowerQE.MacintyrePadicPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/ValuedField/MacintyrePadicPowerQE/MacintyrePadicPower.lean) · 29 public theorems · 12 definitions · 615 lines

Flags: 1 formalization caveat

This module develops the first-order theory and $p$-adic arithmetic of Macintyre's language under standard Lean axioms:

1. **Macintyre's language and quantifier-free definability of `ℤ_[p]`** (`macintyreLanguage`, `macintyreStructure`, `macintyreLanguage_nthPowerOpen_henselRadius`): defines `macintyreLanguage` by adjoining unary $n$-th power predicates $P_n$ ($n \ge 2$) to `Language.ring`, proves Hensel–Krasner clopenness of `macintyreNthPower n` on `ℚ_[p]ˣ` via `hensels_lemma`, and gives explicit quantifier-free formulas `macintyreValuationRingFormulaOdd` ($P_2(1 + p x^2)$) and `macintyreValuationRingFormulaTwo` ($P_3(1 + 2 x^3)$) defining `ℤ_[p]`.
2. **Finite-index coset decomposition of `(ℚ_[p]ˣ)^n`** (`padicPowerSubgroup`, `index_padicPowerSubgroup`, `padicSquares_openIndexFour_oddPrime_witness`): computes the exact index `[ℚ_[p]ˣ : (ℚ_[p]ˣ)^n] = n * p^{v_p(n)} * gcd(n, φ(p^{d_p}))` via `TauCeti`'s $p$-adic unit logarithm decomposition, proving index `4` and explicit 4-coset decompositions at `p = 3, 5` for odd-prime squares and index `8` for `p = 2`.

**Public declarations** (extracted from source; the module docstring lists none)

`macintyrePowerRel`, `macintyreLanguage`, `ringToMacintyreLHom`, `macintyrePowerRelSym`, `macintyrePowerFormula`, `isQF_macintyrePowerFormula`, `macintyreNthPower`, `macintyreNthPower_def`, `macintyreNthPower_iff`, `macintyreNthPower_padicThree_witness`, `macintyreStructure`, `macintyreStructure_funMap_inl`, `macintyreStructure_relMap_powerPred`, `realize_ringToMacintyreLHom_onTerm`, `realize_ringToMacintyreLHom_onFormula`, `realize_macintyrePowerFormula`, `ringTermOfNat`, `realize_ringTermOfNat`, `macintyreLanguage_nthPowerOpen_henselRadius`, `isOpen_macintyreNthPower_ne_zero`, `isClosed_macintyreNthPower`, `mem_padicInt_iff_exists_sq_odd`, `mem_padicInt_iff_exists_cube_ne_three`, `macintyreValuationRingFormulaOdd`, `isQF_macintyreValuationRingFormulaOdd`, `realize_macintyreValuationRingFormulaOdd`, `macintyreValuationRingFormulaTwo`, `isQF_macintyreValuationRingFormulaTwo`, `realize_macintyreValuationRingFormulaTwo`, `padicPowerSubgroup`, `padicPowerSubgroup_def`, `mem_padicPowerSubgroup_iff`, `mem_padicPowerSubgroup_iff_macintyreNthPower`, `index_padicPowerSubgroup`, `index_padicPowerSubgroup_odd`, `index_padicPowerSubgroup_two`, `finiteIndex_padicPowerSubgroup`, `isOpen_padicPowerSubgroup`, `isClosed_padicPowerSubgroup`, `padicSquares_openIndexFour_oddPrime_witness` …

**Literature-linked results**

- *theorem, close match* — Hensel-lifting clopenness of nonzero n-th powers, quantifier-free definability of ℤ_p via P_2(1 + p x²) (odd p) and P_3(1 + 2 x³) (p = 2), and exact finite coset index of (ℚ_pˣ)^n. (12 declarations; Macintyre 1976; Prestel & Roquette 1984; Serre 1973)

**Sources**: [Macintyre 1976](https://doi.org/10.1017/s0022481200051173), *On definable subsets of p-adic fields*; [Prestel & Roquette 1984](https://doi.org/10.1007/bfb0071461), *Formally p-adic Fields*; Serre 1973, *A Course in Arithmetic*


### Holly's Swiss-Cheese Cell Decomposition and Pas's Angular-Component Language

`PaperLib.ModelTheory.ValuedField.MacintyrePadicPowerQE.PasAngularElimination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/ValuedField/MacintyrePadicPowerQE/PasAngularElimination.lean) · 35 public theorems · 21 definitions · 919 lines

This module develops valued-field cell decomposition and angular-component splitting under standard Lean axioms:

1. **Holly's Swiss-cheese decomposition and 1-variable quantifier elimination in `ACVF`**: reuses the canonical `Valuation.ValuedSwissCheese`, `Valuation.IsBallBoolComb`, and `Valuation.IsCanonicalSwissCheeseDecomp` carriers from `PaperLib.ModelTheory.ValuedField.RobinsonHollySwissCheese.SwissCheeseBalls` to prove one-variable quantifier-free cell decomposition and existential quantifier elimination in `Language.valuedRing` (`valStructure A`), together with the `p`-adic coset-ball cell decomposition of `ℚ_[p] \ {c}`.
2. **Pas's 3-sorted `(K, Γ, k, ac)` angular-component language and `RV` splitting**: formalizes Pas's 3-sorted language, proves the exact sequence `1 → kˣ → RV(K, A) → Γˣ → 1` and its `ac`-induced splitting `RVGroup A ≃* kˣ × Γˣ`, proves unique `n`-divisibility in `1 + 𝔪` under `[HenselianLocalRing A]` and `[CharZero (IsLocalRing.ResidueField A)]`, characterizes `macintyreNthPower` via a first-order `pasLanguage` formula `pasAcPowerFormula`, and constructs the canonical leading-coefficient angular component on `LaurentSeries F`.

**Main definitions**

- `PaperLib.ModelTheory.ValuedField.PasSort`, `PaperLib.ModelTheory.ValuedField.PasFunc`, `PaperLib.ModelTheory.ValuedField.PasRel`, `PaperLib.ModelTheory.ValuedField.pasLanguage`: Pas's 3-sorted first-order language `(K, Γ, k, ac)`.
- `PaperLib.ModelTheory.ValuedField.AngularComponent`: angular component map `ac : K → k_A` agreeing with the canonical residue map on `Aˣ`.
- `PaperLib.ModelTheory.ValuedField.pasStructure`, `PaperLib.ModelTheory.ValuedField.pasAcPowerFormula`: canonical 3-sorted Pas structure and first-order `n`-th power formula.
- `PaperLib.ModelTheory.ValuedField.RVGroup`, `PaperLib.ModelTheory.ValuedField.rvUnitIncl`, `PaperLib.ModelTheory.ValuedField.rvValHom`, `PaperLib.ModelTheory.ValuedField.rvAcHom`, `PaperLib.ModelTheory.ValuedField.rvEquivProd`: leading-term group `RV(K, A) = Kˣ / (1 + 𝔪)` and its `ac`-induced product splitting.
- `PaperLib.ModelTheory.ValuedField.laurentAngularComponent`: canonical leading-coefficient angular component on `LaurentSeries F`.

**Main results**

- `PaperLib.ModelTheory.ValuedField.acvfHolly_swissCheese_oneVarQuantifierElim`: Holly's unique canonical Swiss-cheese cell decomposition and 1-variable existential quantifier elimination in `ACVF`.
- `PaperLib.ModelTheory.ValuedField.padic_coset_cell_decomposition`: clopen coset-ball cell decomposition of `ℚ_[p] \ {c}` for every prime `p` and `n ≥ 1`.
- `PaperLib.ModelTheory.ValuedField.injective_rvUnitIncl`, `PaperLib.ModelTheory.ValuedField.surjective_rvValHom`, `PaperLib.ModelTheory.ValuedField.range_rvUnitIncl_eq_ker_rvValHom`: exactness of `1 → kˣ → RV(K, A) → Γˣ → 1`.
- `PaperLib.ModelTheory.ValuedField.existsUnique_pow_eq_of_mem_principalUnitGroup`: unique `n`-divisibility of `1 + 𝔪` in Henselian equicharacteristic-zero valued fields.
- `PaperLib.ModelTheory.ValuedField.pasAngularComponent_equicharZero_residueRV`, `PaperLib.ModelTheory.ValuedField.macintyreNthPower_iff_realize_pasAcPowerFormula`, `PaperLib.ModelTheory.ValuedField.macintyreNthPower_laurentSeries_iff`: Pas's `RV` splitting and first-order `(ac, v)` characterization of `n`-th powers in equicharacteristic zero and on `LaurentSeries F`.

**Sources**: [Holly 1995](https://doi.org/10.2307/2275760), *Canonical forms for definable subsets of algebraically closed and real closed valued fields*; [Macintyre 1976](https://doi.org/10.1017/s0022481200051173), *On definable subsets of p-adic fields*; [Pas 1989](https://doi.org/10.1515/crll.1989.399.137), *Uniform p-adic cell decomposition and local zeta functions*; [Engler & Prestel 2005](https://doi.org/10.1007/3-540-30035-x), *Valued Fields*


### Robinson–Holly Ultrametric Swiss-Cheese Geometry and ACVF $C$-Minimality

`PaperLib.ModelTheory.ValuedField.RobinsonHollySwissCheese.SwissCheeseBalls` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/ValuedField/RobinsonHollySwissCheese/SwissCheeseBalls.lean) · 58 public theorems · 11 definitions · 1,438 lines

Flags: 2 formalization caveats

This module develops ultrametric Swiss-cheese geometry over valued fields inside `namespace Valuation` and proves univariate $C$-minimality of algebraically closed valued fields (ACVF) under standard Lean axioms:

1. **Valuative balls and ultrametric dichotomy** (`Valuation.closedBall`, `Valuation.openBall`, `Valuation.IsValuativeBall`, `Valuation.ultrametricBalls_nested_or_disjoint`).
2. **Non-covering property** (`Valuation.NoFiniteProperSubballCover`, `Valuation.noFiniteProperSubballCover_of_isAlgClosed`): no valuative ball is a finite union of strictly smaller valuative subballs in any algebraically closed valued field.
3. **Holly's Canonical Swiss-Cheese Theorem** (`Valuation.ValuedSwissCheese`, `Valuation.IsBallBoolComb`, `Valuation.hollyTheorem_canonicalSwissCheese_decomp`): unique decomposition of sets in the ball Boolean algebra as finite disjoint non-merging unions of Swiss cheeses.
4. **Newton-polygon root-hole lemma and ACVF $C$-minimality** (`Valuation.acvfPoly_valuation_eq_outsideRootHoles`, `Valuation.acvfPoly_constantValuation_outsideRootHoles`, `Valuation.acvfPoly_valLe_mem_ballBoolComb`, `Valuation.acvfPoly_valLt_mem_ballBoolComb`, `Valuation.acvfPoly_valEq_mem_ballBoolComb`, and canonical Swiss-cheese decomposition corollaries).
5. **Witnesses**: nontrivial ACVF witness on `ℂ_[2]` and sharpness counterexamples on `ZMod 2` (trivial valuation) and `ℚ` (2-adic valuation with finite residue field).

**Public declarations** (extracted from source; the module docstring lists none)

`closedBall`, `closedBall_def`, `mem_closedBall_iff`, `center_mem_closedBall`, `closedBall_nonempty`, `closedBall_zero_eq_singleton`, `openBall`, `openBall_def`, `mem_openBall_iff`, `center_mem_openBall`, `openBall_nonempty`, `openBall_zero_eq_empty`, `openBall_subset_closedBall`, `closedBall_eq_of_mem`, `openBall_eq_of_mem`, `IsValuativeBall`, `isValuativeBall_def`, `isValuativeBall_univ`, `isValuativeBall_singleton`, `isValuativeBall_closedBall`, `isValuativeBall_openBall`, `IsValuativeBall.nonempty`, `ultrametricBalls_nested_or_disjoint`, `IsValuativeBall.inter_of_nonempty`, `NoFiniteProperSubballCover`, `noFiniteProperSubballCover_def`, `noFiniteProperSubballCover_iff_exists_notMem`, `noFiniteProperSubballCover_of_isAlgClosed`, `ValuedSwissCheese`, `valuedSwissCheese_ext_iff`, `ValuedSwissCheese.toSet`, `ValuedSwissCheese.toSet_def`, `ValuedSwissCheese.mem_toSet_iff`, `ValuedSwissCheese.toSet_subset_outer`, `ValuedSwissCheese.hole_disjoint_toSet`, `ValuedSwissCheese.toSet_nonempty`, `ValuedSwissCheese.ofBall`, `ValuedSwissCheese.outer_ofBall`, `ValuedSwissCheese.holes_ofBall`, `ValuedSwissCheese.toSet_ofBall` …

**Literature-linked results**

- *theorem, close match* — Strict ultrametric ball dichotomy, ACVF non-covering theorem, and Holly's Canonical Swiss-Cheese Theorem (1995) establishing existence and uniqueness of canonical Swiss-cheese decompositions. (7 declarations; Holly 1995)
- *theorem, close match* — Root-hole constancy of polynomial valuations and univariate C-minimality / canonical Swiss-cheese decomposition for polynomial valuation loci over algebraically closed valued fields. (8 declarations; Holly 1995; Macpherson & Steinhorn 1996; Haskell, Hrushovski & Macpherson 2007)

**Sources**: [Holly 1995](https://doi.org/10.2307/2275760), *Canonical forms for definable subsets of algebraically closed and real closed valued fields*; [Macpherson & Steinhorn 1996](https://doi.org/10.1016/0168-0072(95)00037-2), *On variants of o-minimality*; [Haskell, Hrushovski & Macpherson 2007](https://doi.org/10.1017/cbo9780511546471), *Stable Domination and Independence in Algebraically Closed Valued Fields*; [Engler & Prestel 2005](https://doi.org/10.1007/3-540-30035-x), *Valued Fields*


