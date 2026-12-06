# Kottwitz Moduli

Area `PaperLib.RepresentationTheory.KottwitzModuli` of DeepMind's PaperLib: 1 modules, 90 public theorems, 44 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `KottwitzSet` | 90 | Kottwitz Sets, Sigma-Centralizers, Weyl--Levi Double Cosets, and Nonabelian Splitting Bijections |

### Kottwitz Sets, Sigma-Centralizers, Weyl--Levi Double Cosets, and Nonabelian Splitting Bijections

`PaperLib.RepresentationTheory.KottwitzModuli.KottwitzSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/KottwitzModuli/KottwitzSet.lean) · 90 public theorems · 44 definitions · 980 lines

This module develops the canonical foundations under standard Lean axioms of the Kottwitz set `B(G) = G /_σ G` for a group `G` equipped with a group endomorphism `σ : G →* G`, together with Weyl--Levi double-coset bijections and nonabelian first-cohomology Levi-parabolic splitting bijections:

1. **Sigma-conjugation, Kottwitz sets, and equivariant functoriality**: `SigmaConjRel G σ`, `KottwitzSet G σ`, `sigmaCentralizer G σ b`, functorial maps `KottwitzSet.map` and `sigmaCentralizerMap`, and abelian coinvariants `KottwitzSet.commEquivQuotient`.
2. **Pure inner twisting**: twisted Frobenius `sigmaInnerTwist σ b' (g) = b' * σ(g) * b'⁻¹`, the bijection `kottwitzInnerTwistEquiv : B(G) ≃ B(G_{b'})` (`[b] ↦ [b * b'⁻¹]`), and centralizer isomorphisms `sigmaCentralizerInnerTwistEquiv` and `sigmaCentralizerConjEquiv`.
3. **Kottwitz partial order, basic locus, and `L`-reducible subset**: Kottwitz invariant descent `KottwitzSet.kottwitzInvariant`, `KottwitzLE ν κ`, `IsKottwitzBasic`, `hodgeNewtonSet`, and `leviReducibleSet` (`Set.range (B(L)_basic → B(G))`).
4. **Weyl--Levi double-coset bijection**: `Subgroup.DoubleCosetSubsetQuotient M L S` (`M \ S / L`) and `weylLeviDoubleCosetEquiv : W_M \ W_G / W_L ≃ M \ S / L` (specialized to `TitsSystem`).
5. **Nonabelian `H¹` and Levi-parabolic splitting bijection**: `H1Cocycle Γ G`, `H1Quotient Γ G` (bridged to `TauCeti.NonabelianH1`), `H1Cocycle.TwistedGroup`, and `h1SemidirectEquiv : H¹(Γ, L) ≃ H¹(Γ, U ⋊ L)` when twisted `H¹(Γ, U_{cL})` vanishes.
6. **Domain-authentic `[Nontrivial]` witnesses**: `σ = id` on `Equiv.Perm (Fin 3)` and coordinate swap on `Multiplicative ℤ × Multiplicative ℤ` (`B(Res_{E/F} 𝔾_m) ≃ ℤ`).

**Main declarations**

- `TauCeti.sigmaConj`, `TauCeti.SigmaConjRel`, `TauCeti.sigmaConjSetoid`, `TauCeti.KottwitzSet`, `TauCeti.KottwitzSet.mk`, `TauCeti.KottwitzSet.map`, `TauCeti.KottwitzSet.mapEquiv`, `TauCeti.sigmaCentralizer`, `TauCeti.sigmaCentralizerConjEquiv`, `TauCeti.sigmaCentralizerMap`, `TauCeti.KottwitzSet.kottwitzInvariant`, `TauCeti.KottwitzSet.commEquivQuotient`.
- `TauCeti.sigmaInnerTwist`, `TauCeti.kottwitzInnerTwistEquiv`, `TauCeti.sigmaCentralizerInnerTwistEquiv`.
- `TauCeti.KottwitzLE`, `TauCeti.IsKottwitzBasic`, `TauCeti.basicLocus`, `TauCeti.hodgeNewtonSet`, `TauCeti.leviReducibleSet`.
- `Subgroup.IsDoubleCosetClosed`, `Subgroup.doubleCosetSubsetSetoid`, `Subgroup.DoubleCosetSubsetQuotient`, `Subgroup.doubleCosetSubsetToAmbient`, `Subgroup.weylLeviDoubleCosetEquiv`, `TauCeti.TitsSystem.weylLeviDoubleCosetEquiv`.
- `TauCeti.H1Cocycle`, `TauCeti.H1Quotient`, `TauCeti.H1Quotient.equivNonabelianH1`, `TauCeti.H1Cocycle.TwistedGroup`, `TauCeti.H1Cocycle.instMulDistribMulActionTwistedGroup`, `TauCeti.h1SemidirectEquiv`.
- `TauCeti.instNontrivialKottwitzSetPermFin3`, `TauCeti.kottwitzCoordSwapNormEquiv`, `TauCeti.instNontrivialKottwitzSetCoordSwap`.

**Sources**: [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1–3*; Bourbaki 1998, *Algebra. I. Chapters 1-3*; [Kottwitz 1985](https://openalex.org/W7038757396), *Isocrystals with additional structure*; [Kottwitz 1997](https://doi.org/10.1023/a:1000102604688), *Isocrystals with additional structure. II*


