# Collage

Area `PaperLib.CategoryTheory.Collage` of DeepMind's PaperLib: 1 modules, 22 public theorems, 46 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Collage` | 22 | Collage of a Profunctor and Span Mapping Cylinder |

### Collage of a Profunctor and Span Mapping Cylinder

`PaperLib.CategoryTheory.Collage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Collage.lean) · 22 public theorems · 46 definitions · 1,027 lines

Given small categories `A`, `B` and a profunctor `P : Aᵒᵖ × B ⥤ Type u`, this module builds the collage category `CategoryTheory.Collage P`, its two-sided category of elements `CategoryTheory.Collage.Elements P`, and the span mapping cylinder `CategoryTheory.SpanCyl s t` (with halves `SpanCylLeft s` and `SpanCylRight t`).

**Main declarations**

- `CategoryTheory.Collage`, `CategoryTheory.Collage.inclLeft`, `CategoryTheory.Collage.inclRight`.
- `CategoryTheory.Collage.Elements`, `Elements.projLeft`, `Elements.projRight`.
- `CategoryTheory.SpanCyl`, `CategoryTheory.SpanCylLeft`, `CategoryTheory.SpanCylRight`, `SpanCylLeft.retractAdjInclLeft`, `SpanCylRight.retractAdjInclRight`.
- `CategoryTheory.isPushout_nerve_spanCyl`.
- `CategoryTheory.Collage.fromSpanCyl`, `Collage.fromSpanCylStructuredArrowInrInitial`, `Collage.structuredArrowInlEquivSpanCyl`, `Collage.commaSpanRightSectionAdj`.

**Literature-linked results**

- *theorem, close match* — Profunctor collage Coll(P), two-sided category of elements El(P), categorical mapping cylinder SpanCyl with reflective left/right retractions, and comparison functor SpanCyl -> Coll(P). (12 declarations; Johnstone 2002; Quillen 1973; Riehl & Verity 2022)
- *theorem, close match* — Reflective retraction identities for two-sided mapping cylinders and the simplicial nerve pushout decomposition N(SpanCyl) = N(SpanCylLeft) ⊔_{N(El(P))} N(SpanCylRight). (6 declarations; Goerss & Jardine 1999; Quillen 1973; Johnstone 2002)

**Sources**: [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Goerss & Jardine 1999](https://doi.org/10.1007/978-3-0348-8707-6), *Simplicial Homotopy Theory*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of $\infty$-Category Theory*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Quillen 1973](https://doi.org/10.1007/bfb0067053), *Higher algebraic K-theory: I*


