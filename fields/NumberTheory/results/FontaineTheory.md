# Fontaine Theory

Area `PaperLib.NumberTheory.FontaineTheory` of DeepMind's PaperLib: 1 modules, 81 public theorems, 43 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `KisinFiniteHeight` | 81 | Torsion-Free Breuil-Kisin Modules of Finite $E(u)$-Height |

### Torsion-Free Breuil-Kisin Modules of Finite $E(u)$-Height

`PaperLib.NumberTheory.FontaineTheory.KisinFiniteHeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/FontaineTheory/KisinFiniteHeight.lean) · 81 public theorems · 43 definitions · 1,431 lines

This module develops the algebraic and categorical theory of finite free Breuil-Kisin modules of finite $E(u)$-height over polynomial and formal power-series Frobenius bases, following Kisin (2006) and Liu (2008).

**Main declarations**

- `FontaineTheory.KisinFiniteHeight.polyFrobenius`, `FontaineTheory.KisinFiniteHeight.bkFrobenius`, `FontaineTheory.KisinFiniteHeight.BreuilKisinRing`, `FontaineTheory.KisinFiniteHeight.wittBkFrobenius`: Frobenius lifts on $R[u]$, $R\llbracket u \rrbracket$, and $W(k)\llbracket u \rrbracket$.
- `FontaineTheory.KisinFiniteHeight.EisensteinPoly`, `FontaineTheory.KisinFiniteHeight.pureEisensteinPoly`, `FontaineTheory.KisinFiniteHeight.quadEisensteinTwo`, `FontaineTheory.KisinFiniteHeight.cubicEisensteinThree`, `FontaineTheory.KisinFiniteHeight.cyclotomicEisensteinThree`: Eisenstein polynomials and examples.
- `FontaineTheory.KisinFiniteHeight.KisinModule`, `FontaineTheory.KisinFiniteHeight.KisinHom`, `FontaineTheory.KisinFiniteHeight.detWeight`, `FontaineTheory.KisinFiniteHeight.KisinModule.kisinFil`, `FontaineTheory.KisinFiniteHeight.KisinModule.hodgeTateFil`: finite-height modules, morphisms, determinant height weights, Kisin and Hodge-Tate filtrations, producers, and sharpness theorems.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Torsion-Free Breuil-Kisin Modules of Finite $E(u)$-Height. (81 declarations; Kisin 2007; Colmez & Fontaine 2000)

**Sources**: [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Kisin 2007](https://doi.org/10.1090/s0894-0347-07-00576-0), *Potentially semi-stable deformation rings*; [Colmez & Fontaine 2000](https://doi.org/10.1007/s002220000042), *Construction des représentations p-adiques semi-stables*


