# Hilbert Symbol

Area `PaperLib.NumberTheory.HilbertSymbol` of DeepMind's PaperLib: 6 modules, 254 public theorems, 13 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DyadicDegree` | 42 | Dyadic Local Degree, Hilbert Symbol Parity of `(-1, -1)`, and the Level of `2`-Adic Extensions |
| `DyadicInert` | 27 | Dyadic Unramified Hilbert Symbols and Odd-Prime Power-Residue Bridges |
| `Henselian` | 29 | Good-Reduction Specialization, Springer--Hensel Residue Formulas, and Semireal Valuations |
| `KaplanskyRadical` | 73 | Characteristic-Two Obstructions, Finite Fields, Kaplansky's Radical, and Hilbert Fields |
| `RealClosed` | 32 | Extension Functoriality, Odd-Degree Descent, Semireal Obstructions, and Real Closed Fields |
| `TameSymbol` | 51 | Steinberg Symbols and Milnor's Tame Symbol |

### Dyadic Local Degree, Hilbert Symbol Parity of `(-1, -1)`, and the Level of `2`-Adic Extensions

`PaperLib.NumberTheory.HilbertSymbol.DyadicDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HilbertSymbol/DyadicDegree.lean) · 42 public theorems · 1 definitions · 969 lines

Over `ℚ_[2]`, the congruence `-7 ≡ 1 (mod 8)` makes `-7` a `2`-adic square while `(-1, -1)_2 = -1`, forcing both the level `Ring.stufe ℚ_[2]` and the sum-of-squares length `Ring.sumSqLength (7 : ℚ_[2])` to equal `4`. Passing to an arbitrary characteristic-zero nonarchimedean local field `L` of residue characteristic `2`, `-7` remains a square via the canonical `2`-adic embedding `TauCeti.padicToLocalField L 2 : ℚ_[2] →+* L`, so `7` and `-1` lie in the same nonzero square class and satisfy `Ring.sumSqLength (7 : L) = Ring.stufe L ≤ 4`.

**Main declarations**

- `Padic.isSquare_neg_seven_padicTwo`, `Padic.stufe_padicTwo`, `Padic.sumSqLength_seven_padicTwo`, `Padic.pythagorasNumber_padicTwo`: `-7` is a square in `ℚ_[2]`, and the level, sum-of-squares length of `7`, and Pythagoras number of `ℚ_[2]` all equal `4`.
- `IsNonarchimedeanLocalField.isSquare_neg_seven_of_residueChar_two`, `IsNonarchimedeanLocalField.sumSqLength_seven_eq_stufe_of_residueChar_two`, `IsNonarchimedeanLocalField.stufe_le_four_of_residueChar_two`, `IsNonarchimedeanLocalField.stufe_eq_one_or_two_or_four_of_residueChar_two`: squareness of `-7` and equality `Ring.sumSqLength (7 : L) = Ring.stufe L ∈ {1, 2, 4}` in mixed characteristic `(0, 2)`.
- `IsNonarchimedeanLocalField.hilbertSymbol_neg_one_self_of_residueChar_two`, `IsNonarchimedeanLocalField.hilbertSymbol_neg_one_self_of_finitePadicExtension`, `IsNonarchimedeanLocalField.hilbertSymbol_neg_one_self_eq_pow_natCastValuation`, `IsNonarchimedeanLocalField.hilbertSymbol_neg_one_self_eq_one_iff_even`, `IsNonarchimedeanLocalField.hilbertSymbol_neg_one_self_eq_neg_one_iff_odd`, `IsNonarchimedeanLocalField.stufe_eq_four_iff_odd`, `IsNonarchimedeanLocalField.stufe_le_two_iff_even`, `IsNonarchimedeanLocalField.sumSqLength_seven_eq_four_iff_odd`, `IsNonarchimedeanLocalField.sumSqLength_seven_le_two_iff_even`: universe-polymorphic dyadic degree parity formula for `(-1, -1)_L`, `Ring.stufe L`, and `Ring.sumSqLength (7 : L)`, together with explicit even-degree unramified quadratic witnesses on `TauCeti.UnramifiedQuadratic`.
- `NumberField.localDegreeAtTwo`, `NumberField.localDegreeAtTwo_eq_finrank_padicTwo`, `NumberField.hilbertSymbol_neg_one_self_adicCompletion_of_dyadic`, `NumberField.hilbertSymbol_neg_one_self_adicCompletion_eq_one_iff_even`, `NumberField.hilbertSymbol_neg_one_self_adicCompletion_eq_neg_one_iff_odd`, `NumberField.isSquare_neg_seven_adicCompletion_of_dyadic`, `NumberField.stufe_adicCompletion_eq_four_iff_odd`, `NumberField.sumSqLength_seven_adicCompletion_eq_four_iff_odd`, `NumberField.sumSqLength_seven_adicCompletion_eq_four_of_odd`, `NumberField.exists_even_dyadic_adicCompletion_witness`: global-to-local dyadic degree parity API and concrete witnesses over `ℚ` and `ℚ(√5)`.

**Literature-linked results**

- *theorem, close match* — Proves local and global Hilbert-symbol parity, congruence, Henselian specialization, odd-degree invariance, semireal obstruction, and tame-symbol theorems in `PaperLib.NumberTheory.HilbertSymbol.DyadicDegree`. (42 declarations; Milnor 1970; Tate 1976; Jacobowitz 1964)

**Sources**: [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Milnor 1970](https://doi.org/10.1007/bf01425486), *Algebraic K-theory and quadratic forms*; [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*; [Jacobowitz 1964](https://doi.org/10.2140/pjm.1964.14.187), *Multiplicativity of the local Hilbert symbol*


### Dyadic Unramified Hilbert Symbols and Odd-Prime Power-Residue Bridges

`PaperLib.NumberTheory.HilbertSymbol.DyadicInert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HilbertSymbol/DyadicInert.lean) · 27 public theorems · 1 definitions · 1,176 lines

This module develops local dyadic congruence laws and global odd-prime quadratic-residue bridges for the norm-equation Hilbert symbol `TauCeti.hilbertSymbol`:

1. **Ternary conic equivalence and `(5, 5)_F = 1`**: over any field $F$ with $2 \neq 0$, $(a, b)_F = 1$ holds if and only if the ternary diagonal conic $a x^2 + b y^2 = z^2$ has a nontrivial solution in $F^3$; over any field with $5 \neq 0$, $(5, 5)_F = 1$.
2. **Dyadic local congruence laws**: over any nonarchimedean local field $L$ with $2 \neq 0$, every local unit $a \equiv 1 \pmod{4}$ pairs trivially with every local unit $b$ (`TauCeti.hilbertSymbol_one_add_four_mul_unit_eq_one`), giving mod-$4$ invariance on local units (`TauCeti.hilbertSymbol_eq_of_valuation_sub_le_four`) and $(5, b)_L = 1$ on local units. When $v_L(2) = 1$ (unramified dyadic place), congruence modulo $8$ implies square-class equivalence (`TauCeti.isSquare_mul_inv_of_valuation_sub_le_eight`) and full invariance $(a, b)_L = (a', b)_L$ for all $b \in L^\times$; moreover, when the residue field has cardinality $2^f$ with $f$ odd, $(-1, -1)_L = -1$ (`TauCeti.hilbertSymbol_neg_one_neg_one_eq_neg_one_of_unramified_odd_degree`).
3. **Number-field Hilbert symbol and quadratic power-residue symbol bridge**: every characteristic-zero ring of integers `𝓞 K` carries `HasEnoughRootsOfUnity (𝓞 K) 2` via `-1`. At every odd finite place $v$ of a number field $K$, the localized Hilbert symbol $(a, b)_v$ is $1$ when $v(b)$ is even and agrees with the quadratic power-residue symbol $(a / \mathfrak{p}_v)_2$ when $v(b)$ is odd, yielding the general parity formula $(a, b)_v = (a / \mathfrak{p}_v)_2^{v(b)}$ and the global odd-place product bridge to `Ideal.powerResidueSymbolIdeal`.
4. **Inert dyadic place in a number field**: when $(2) \subset \mathcal{O}_K$ is prime, the unique dyadic place $v_2$ satisfies mod-$4$ invariance on odd integers, mod-$8$ invariance against all $b \in K^\times$, Galois invariance under $\mathrm{Aut}(K / \mathbb{Q})$ (`TauCeti.hilbertSymbol_unitAtFinitePlace_two_inert_galois`), and $(-1, -1)_{v_2} = -1$ whenever $[K : \mathbb{Q}]$ is odd.
5. **Concrete witnesses**: explicit evaluations over $\mathbb{Q}_2$ and $\mathbb{Q}$ witnessing $(5, 5)_2 = 1$, $(5, -1)_2 = 1$, $(-1, -1)_{v_2} = -1$, and sharpness of the unit/mod-$8$ hypotheses via $(1, 2)_2 = 1 \neq -1 = (5, 2)_2$.

**Main declarations**

- `TauCeti.hilbertSymbol_eq_one_iff_exists_sq_add_sq_eq_sq`, `TauCeti.hilbertSymbol_five_five_eq_one`
- `TauCeti.hilbertSymbol_one_add_four_mul_unit_eq_one`, `TauCeti.hilbertSymbol_five_unit_eq_one`, `TauCeti.hilbertSymbol_eq_of_valuation_sub_le_four`, `TauCeti.isSquare_mul_inv_of_valuation_sub_le_eight`, `TauCeti.hilbertSymbol_eq_of_valuation_sub_le_eight`, `TauCeti.hilbertSymbol_neg_one_neg_one_eq_neg_one_of_unramified_odd_degree`
- `NumberField.RingOfIntegers.hasEnoughRootsOfUnity_two`, `Ideal.powerResidueSymbol_two_eq_ite`, `Ideal.powerResidueSymbol_two_eq_one_iff`
- `TauCeti.toAdd_normalizedValuation_unitAtFinitePlace_coe`, `TauCeti.hilbertSymbol_unitAtFinitePlace_eq_one_of_even_valuation`, `TauCeti.hilbertSymbol_unitAtFinitePlace_eq_powerResidueSymbol`, `TauCeti.hilbertSymbol_unitAtFinitePlace_eq_powerResidueSymbol_of_odd_multiplicity`, `TauCeti.hilbertSymbol_unitAtFinitePlace_eq_powerResidueSymbol_pow_multiplicity`, `TauCeti.finprod_odd_hilbertSymbol_eq_powerResidueSymbolIdeal`, `TauCeti.finprod_odd_hilbertSymbol_eq_powerResidueSymbolIdeal_mul`
- `TauCeti.valuation_two_eq_one_iff_ne_of_asIdeal_eq_span_two`, `TauCeti.hilbertSymbol_unitAtFinitePlace_two_inert_eq_of_congr_four`, `TauCeti.hilbertSymbol_unitAtFinitePlace_two_inert_eq_of_congr_eight`, `TauCeti.hilbertSymbol_unitAtFinitePlace_two_inert_galois`, `TauCeti.hilbertSymbol_unitAtFinitePlace_two_inert_neg_one_neg_one`
- `TauCeti.hilbertSymbol_five_five_padicTwo`, `TauCeti.hilbertSymbol_five_neg_one_padicTwo`, `TauCeti.hilbertSymbol_one_two_padicTwo_eq_one`, `TauCeti.hilbertSymbol_five_two_padicTwo_eq_neg_one`, `TauCeti.hilbertSymbol_one_two_ne_five_two_padicTwo`, `TauCeti.hilbertSymbol_rat_two_inert_neg_one_neg_one`

**Literature-linked results**

- *theorem, close match* — Proves local and global Hilbert-symbol parity, congruence, Henselian specialization, odd-degree invariance, semireal obstruction, and tame-symbol theorems in `PaperLib.NumberTheory.HilbertSymbol.DyadicInert`. (28 declarations; Milnor 1970; Tate 1976; Jacobowitz 1964)

**Sources**: [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Milnor 1970](https://doi.org/10.1007/bf01425486), *Algebraic K-theory and quadratic forms*; [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*; [Jacobowitz 1964](https://doi.org/10.2140/pjm.1964.14.187), *Multiplicativity of the local Hilbert symbol*


### Good-Reduction Specialization, Springer--Hensel Residue Formulas, and Semireal Valuations

`PaperLib.NumberTheory.HilbertSymbol.Henselian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HilbertSymbol/Henselian.lean) · 29 public theorems · 1 definitions · 678 lines

Over a Henselian local ring $R$ in which $2 \in R^\times$ with residue field $\kappa$, Hensel's lemma lifts residue solutions of binary norm equations to $R$ and hence along any ring homomorphism $\varphi : R \to K$ into a field (`TauCeti.hilbertSymbol_units_map_ringHom_eq_one_of_residue`). Conversely, over any discrete valuation ring $R$ in which $2 \in R^\times$ with fraction field $K$ and residue field $\kappa$, good reduction descends unit Hilbert symbols from $K$ to $\kappa$ (`TauCeti.hilbertSymbol_residue_eq_one_of_units_map`). Combining both directions with Milnor's tame symbol `TauCeti.tameSymbol` over a Henselian discrete valuation ring yields Springer's explicit unit--unit, unit--uniformizer, uniformizer--uniformizer, and algebraically-closed-residue formulas for `TauCeti.hilbertSymbol`. Finally, we establish Baer--Krull semireality lifting from the residue field of any discrete valuation ring to its fraction field (`TauCeti.isSemireal_of_dvr_residueField`), proving that the resulting Hilbert symbol necessarily fails right multiplicativity at $-1$, so neither `TauCeti.IsHilbertBimultiplicative` nor `TauCeti.IsHilbertField` can hold — instantiated concretely on formal Laurent series $\mathbb{R}((X))$ over $\mathbb{R}[[X]]$.

**Main declarations**

- `TauCeti.hilbertSymbol_units_map_ringHom_eq_one_of_residue`, `TauCeti.hilbertSymbol_units_map_eq_one_of_residue`: Henselian local lifting of unit Hilbert symbols from the residue field.
- `TauCeti.hilbertSymbol_residue_eq_one_of_units_map`: good-reduction DVR specialization of unit Hilbert symbols to the residue field when $2 \in R^\times$.
- `TauCeti.hilbertSymbol_units_map_eq_residue`, `TauCeti.hilbertSymbol_unit_irreducible_eq_one_iff`, `TauCeti.hilbertSymbol_unit_irreducible_eq_ite`, `TauCeti.hilbertSymbol_irreducible_self`, `TauCeti.hilbertSymbol_irreducible_self_eq_one_iff`, `TauCeti.hilbertSymbol_irreducible_self_eq_ite`, `TauCeti.hilbertSymbol_eq_one_of_isAlgClosed_residueField`: Springer--Hensel residue formulas over a Henselian discrete valuation ring with $2 \in R^\times$.
- `TauCeti.isSemireal_of_dvr_residueField`, `TauCeti.hilbertSymbol_neg_one_self_of_dvr_residueField`, `TauCeti.hilbertSymbol_neg_one_irreducible`, `TauCeti.hilbertSymbol_neg_one_neg_irreducible`, `TauCeti.hilbertSymbol_neg_one_mul_irreducible_ne`, `TauCeti.not_quadraticNormSubgroup_neg_one_index_dvd_two`, `TauCeti.not_isHilbertBimultiplicative_of_dvr_residueField`, `TauCeti.not_isHilbertField_of_dvr_residueField`: Baer--Krull semireality lifting and failure of Hilbert-symbol bimultiplicativity and the Hilbert-field property over semireal-residue DVRs.
- `TauCeti.instIsSemirealResidueFieldPowerSeries`, `TauCeti.instIsSemirealLaurentSeries`, `TauCeti.isSemireal_laurentSeries_real`, `TauCeti.laurentSeriesUnitX`, `TauCeti.hilbertSymbol_laurentSeries_real_neg_one_self`, `TauCeti.hilbertSymbol_laurentSeries_real_neg_one_X`, `TauCeti.hilbertSymbol_laurentSeries_real_neg_one_neg_X`, `TauCeti.hilbertSymbol_laurentSeries_real_neg_one_mul_X_ne`, `TauCeti.not_quadraticNormSubgroup_neg_one_index_dvd_two_laurentSeries_real`, `TauCeti.not_isHilbertBimultiplicative_laurentSeries_real`, `TauCeti.not_isHilbertField_laurentSeries_real`: semireality instances for $F[[X]]$ and $F((X))$ and concrete Hilbert-symbol obstructions on $\mathbb{R}((X))$.

**Literature-linked results**

- *theorem, close match* — Proves local and global Hilbert-symbol parity, congruence, Henselian specialization, odd-degree invariance, semireal obstruction, and tame-symbol theorems in `PaperLib.NumberTheory.HilbertSymbol.Henselian`. (31 declarations; Milnor 1970; Tate 1976; Jacobowitz 1964)

**Sources**: [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Milnor 1970](https://doi.org/10.1007/bf01425486), *Algebraic K-theory and quadratic forms*; [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*; [Jacobowitz 1964](https://doi.org/10.2140/pjm.1964.14.187), *Multiplicativity of the local Hilbert symbol*


### Characteristic-Two Obstructions, Finite Fields, Kaplansky's Radical, and Hilbert Fields

`PaperLib.NumberTheory.HilbertSymbol.KaplanskyRadical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HilbertSymbol/KaplanskyRadical.lean) · 73 public theorems · 4 definitions · 836 lines

Global field-theoretic structure of the norm-equation Hilbert symbol `TauCeti.hilbertSymbol`: characteristic-two perfection criteria and asymmetry over `RatFunc (ZMod 2)`, unconditional triviality over finite fields, Kaplansky's radical `TauCeti.kaplanskyRadical`, global bimultiplicativity `TauCeti.IsHilbertBimultiplicative`, Kaplansky–Fröhlich Hilbert fields `TauCeti.IsHilbertField`, the square-class bilinear form `TauCeti.generalHilbertSymbolForm`, and concrete classifications and witnesses over local fields, `ℝ`, `ZMod 3`, and `ℚ`.

**Main declarations**

- `TauCeti.hilbertSymbol_eq_one_iff_isSquare_of_charTwo`, `TauCeti.quadraticNormSubgroup_one_of_charTwo`, `TauCeti.hilbertSymbol_charTwo_perfect_tfae`, `TauCeti.exists_hilbertSymbol_ne_comm_ratFunc_zmod_two`.
- `TauCeti.hilbertSymbol_eq_one_of_finite`, `TauCeti.quadraticNormSubgroup_eq_top_of_finite`, `TauCeti.quadraticNormSubgroup_zero`, `TauCeti.quadraticNormSubgroup_zero_zmod_three_index`.
- `TauCeti.kaplanskyRadical`, `TauCeti.mem_kaplanskyRadical_iff_forall_left`, `TauCeti.mem_kaplanskyRadical_iff`, `TauCeti.kaplanskyRadical_tfae`, `TauCeti.neg_one_mem_kaplanskyRadical_iff_forall_self`, `TauCeti.neg_one_mem_kaplanskyRadical_iff_forall_sum_two_sq`, `TauCeti.kaplanskyRadical_map_ringEquiv`.
- `TauCeti.IsHilbertBimultiplicative`, `TauCeti.isHilbertBimultiplicative_tfae`, `TauCeti.IsHilbertField`, `TauCeti.isHilbertField_iff_bimultiplicative_and_kaplanskyRadical_eq_square`, `TauCeti.generalHilbertSymbolForm`, `TauCeti.nondegenerate_generalHilbertSymbolForm_iff`.
- `TauCeti.kaplanskyRadical_real`, `TauCeti.not_isHilbertField_zmod_three`, `TauCeti.not_isHilbertBimultiplicative_rat`, `TauCeti.not_isHilbertField_rat`.

**Literature-linked results**

- *theorem, close match* — Establishes characteristic-two perfection criteria, triviality over finite fields, characterizations of Kaplansky's radical and Hilbert fields, and classifications over local fields, R, Z/3Z, and Q. (79 declarations; Kaplansky 1969; Milnor 1970; Jacobowitz 1964; Tate 1976)

**Sources**: [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Kaplansky 1969](https://doi.org/10.1515/crll.1969.239-240.74), *Fröhlich's local quadratic forms*; [Milnor 1970](https://doi.org/10.1007/bf01425486), *Algebraic K-theory and quadratic forms*; [Jacobowitz 1964](https://doi.org/10.2140/pjm.1964.14.187), *Multiplicativity of the local Hilbert symbol*; [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*


### Extension Functoriality, Odd-Degree Descent, Semireal Obstructions, and Real Closed Fields

`PaperLib.NumberTheory.HilbertSymbol.RealClosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HilbertSymbol/RealClosed.lean) · 32 public theorems · 0 definitions · 478 lines

This module develops the functoriality and real-algebraic theory of the norm-equation Hilbert symbol `TauCeti.hilbertSymbol` and its quadratic norm subgroup `TauCeti.quadraticNormSubgroup`:

1. **Extension functoriality and obstruction descent**: pushing `quadraticNormSubgroup` forward along any ring homomorphism `f : R →+* S` lands inside the target norm subgroup, so `(a, b)_K = 1` pushes forward along any field map `f : K →+* L` and `(f(a), f(b))_L = -1` descends to `(a, b)_K = -1`.
2. **Springer's odd-degree extension theorem**: for a finite field extension `L / K` of odd degree with `2` invertible in `K`, the Hilbert symbol is invariant under scalar extension to `L`, the preimage of `quadraticNormSubgroup` is `quadraticNormSubgroup`, and the degree-two extension `ℂ / ℝ` witnesses sharpness of the odd-degree hypothesis.
3. **Semireal and ordered field obstructions**: characterization of `(-1, -1)_K = 1` by sums of two squares, evaluation `(-1, -1)_K = -1` and the Hamilton quaternion division property over any semireal field, and negativity obstruction `(a, b)_K = -1` for `a < 0`, `b < 0` in any linearly ordered field.
4. **Classification over real closed fields**: square-class dichotomy of index `2`, order-free square-class criteria for `(a, b)_K = ±1`, bimultiplicativity, norm-subgroup and norm-index classification, ordered closed formula, Sylvester--Hasse pairwise product sign `(-1) ^ q.choose 2`, and compatibility with Artin--Schreier ordered algebraic real closures.

**Main declarations**

- `TauCeti.quadraticNormSubgroup_map_le`: functoriality of `quadraticNormSubgroup` along ring maps.
- `TauCeti.hilbertSymbol_units_map_eq_one_of_eq_one`, `TauCeti.hilbertSymbol_eq_neg_one_of_units_map`: covariance of `+1` and descent of `-1` along field homomorphisms.
- `TauCeti.hilbertSymbol_units_map_algebraMap_of_odd_finrank`: Springer's odd-degree invariance of the Hilbert symbol.
- `TauCeti.quadraticNormSubgroup_comap_algebraMap_of_odd_finrank`: preimage of the quadratic norm subgroup under an odd-degree finite field extension.
- `TauCeti.finrank_real_complex_even_hilbertSymbol_ne`: sharpness of odd degree on `ℂ / ℝ`.
- `TauCeti.hilbertSymbol_neg_one_neg_one_eq_one_iff`, `TauCeti.hilbertSymbol_neg_one_neg_one_eq_neg_one_iff`: sum-of-two-squares criterion for `(-1, -1)_K`.
- `TauCeti.hilbertSymbol_neg_one_neg_one_of_isSemireal`, `TauCeti.neg_one_notMem_quadraticNormSubgroup_neg_one_of_isSemireal`, `TauCeti.isUnit_quaternion_neg_one_neg_one_of_isSemireal`: semireal obstructions and division property of Hamilton quaternions `ℍ[K,-1,-1]`.
- `TauCeti.hilbertSymbol_eq_neg_one_of_neg`: negative pairs have Hilbert symbol `-1` in any linearly ordered field.
- `TauCeti.not_isSquare_neg_one_of_isSemireal`, `TauCeti.not_isSquare_iff_isSquare_neg_of_isRealClosed`, `TauCeti.square_index_eq_two_of_isRealClosed`: square-class dichotomy over real closed fields.
- `TauCeti.hilbertSymbol_eq_neg_one_iff_of_isRealClosed`, `TauCeti.hilbertSymbol_eq_neg_one_iff_isSquare_neg_of_isRealClosed`, `TauCeti.hilbertSymbol_eq_one_iff_of_isRealClosed`: order-free square-class classification of the Hilbert symbol over real closed fields.
- `TauCeti.hilbertSymbol_mul_left_of_isRealClosed`, `TauCeti.hilbertSymbol_mul_right_of_isRealClosed`, `TauCeti.quadraticNormSubgroup_eq_top_of_isSquare_real_closed`, `TauCeti.quadraticNormSubgroup_eq_square_of_not_isSquare`, `TauCeti.quadraticNormSubgroup_index_eq_two_of_isRealClosed`, `TauCeti.hilbertSymbol_neg_one_left_eq_neg_one_of_not_isSquare`, `TauCeti.exists_hilbertSymbol_eq_neg_one_of_isRealClosed`: bimultiplicativity, norm subgroup, norm index `2`, and nondegeneracy over real closed fields.
- `TauCeti.isSquare_units_iff_pos_of_isRealClosed`, `TauCeti.not_isSquare_units_iff_neg_of_isRealClosed`, `TauCeti.hilbertSymbol_of_isRealClosed`, `TauCeti.hilbertSymbol_eq_neg_one_iff_neg_of_isRealClosed`, `TauCeti.hilbertSymbol_eq_one_iff_pos_of_isRealClosed`, `TauCeti.prod_hilbertSymbol_of_isRealClosed`: ordered closed formula and Sylvester--Hasse pairwise product sign over ordered real closed fields.
- `TauCeti.exists_realClosure_hilbertSymbol_eq_neg_one`: Artin--Schreier ordered algebraic real closure preserving negative Hilbert symbols.

**Literature-linked results**

- *theorem, close match* — Proves local and global Hilbert-symbol parity, congruence, Henselian specialization, odd-degree invariance, semireal obstruction, and tame-symbol theorems in `PaperLib.NumberTheory.HilbertSymbol.RealClosed`. (32 declarations; Milnor 1970; Tate 1976; Jacobowitz 1964)

**Sources**: [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Milnor 1970](https://doi.org/10.1007/bf01425486), *Algebraic K-theory and quadratic forms*; [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*; [Jacobowitz 1964](https://doi.org/10.2140/pjm.1964.14.187), *Multiplicativity of the local Hilbert symbol*


### Steinberg Symbols and Milnor's Tame Symbol

`PaperLib.NumberTheory.HilbertSymbol.TameSymbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HilbertSymbol/TameSymbol.lean) · 51 public theorems · 6 definitions · 649 lines

Over an arbitrary field $K$, a **Steinberg symbol** $s : K^\times \times K^\times \to A$ into a multiplicative commutative group $A$ is a bimultiplicative map satisfying $s(a, 1 - a) = 1$ whenever $1 - a \neq 0$. Solvability of $b = x^2 - a y^2$ (`TauCeti.hilbertSymbol a b = 1`) forces $s(a, b)$ to be a square in $A$ in arbitrary characteristic. Over a discrete valuation ring $R$ with fraction field $K$ and residue field $\kappa = R / \mathfrak{m}$, we construct the normalized discrete additive valuation $v_R : K^\times \to \mathbb{Z}$ (`TauCeti.dvrAddVal`) and **Milnor's tame symbol** $\partial_R : K^\times \times K^\times \to \kappa^\times$ (`TauCeti.tameSymbol`), and prove its closed uniformizer formula, Steinberg symbol property, and squareness obstruction to Hilbert-symbol triviality.

**Main declarations**

- `TauCeti.IsSteinbergSymbol`, `TauCeti.isSteinbergSymbol_iff`, `TauCeti.IsSteinbergSymbol.map_neg_self`, `TauCeti.IsSteinbergSymbol.map_symm`, `TauCeti.IsSteinbergSymbol.map_self`, `TauCeti.IsSteinbergSymbol.map_self_sq`, `TauCeti.IsSteinbergSymbol.isSquare_of_hilbertSymbol_eq_one`, `TauCeti.IsSteinbergSymbol.eq_one_of_hilbertSymbol_eq_one_of_sq_eq_one`, `TauCeti.IsSteinbergSymbol.eq_one_of_hilbertSymbol_eq_one`, `TauCeti.isSteinbergSymbol_hilbertSymbol_real`, `TauCeti.not_isSteinbergSymbol_const_neg_one_real`.
- `TauCeti.dvrAddVal`, `TauCeti.dvrAddVal_surjective`, `TauCeti.dvrAddVal_eq_of_irreducible`, `TauCeti.dvrAddVal_eq_zero_iff_mem_range_units_map`, `TauCeti.tameUnit`, `TauCeti.tameSymbol`, `TauCeti.tameSymbol_of_irreducible`, `TauCeti.isSteinbergSymbol_tameSymbol`, `TauCeti.isSquare_tameSymbol_of_hilbertSymbol_eq_one`, `TauCeti.hilbertSymbol_eq_neg_one_of_not_isSquare_tameSymbol`.

**Literature-linked results**

- *theorem, close match* — Proves local and global Hilbert-symbol parity, congruence, Henselian specialization, odd-degree invariance, semireal obstruction, and tame-symbol theorems in `PaperLib.NumberTheory.HilbertSymbol.TameSymbol`. (51 declarations; Milnor 1970; Tate 1976; Jacobowitz 1964)

**Sources**: [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Scharlau 1985](https://doi.org/10.1007/978-3-642-69971-9), *Quadratic and Hermitian Forms*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Milnor 1970](https://doi.org/10.1007/bf01425486), *Algebraic K-theory and quadratic forms*; [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*; [Jacobowitz 1964](https://doi.org/10.2140/pjm.1964.14.187), *Multiplicativity of the local Hilbert symbol*


