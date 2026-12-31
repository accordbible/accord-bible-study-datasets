# Dataset 1 — MT vs. LXX & NT Quotation Alignment (`ABT` & `ABT-LXX`)

Trilingual (`EN` / `TC` / `SC`) verse-by-verse alignment between the Hebrew Masoretic Text (**`ABT`**) and the Greek Septuagint (**`ABT-LXX`**) across all 39 Old Testament books, paired with a curated **NT Quotations of the OT** dataset showing whether New Testament authors followed the **LXX**, the **MT**, both, or a composite paraphrase.

## Summary Statistics

| Metric | Count |
|---|---:|
| Total OT verse slots aligned (`Books 1–39`) | **24,502** |
| Close lexical match (`similarity ≥ 0.75`) | 5,346 |
| Moderate variation (`0.45 ≤ similarity < 0.75`) | 9,929 |
| Major divergence (`similarity < 0.45`, saved in `mt_lxx_major_divergences.tsv`) | 6,333 |
| MT-only versification/plus slots | 1,536 |
| LXX-only versification/plus slots | 1,358 |
| Curated NT Quotations of the OT (`nt_ot_quotations.tsv` / `.json`) | **104** |

### NT Quotation Source Alignment Breakdown

| Source Alignment | Count |
|---|---:|
| `LXX` | 75 |
| `MT+LXX` | 13 |
| `MT` | 10 |
| `Paraphrase/Composite` | 6 |

## Files
- `mt_lxx_ot_comparison.tsv` — Full 39-book OT alignment (`ABT` MT vs `ABT-LXX` in EN, TC, SC + similarity score)
- `mt_lxx_major_divergences.tsv` — High-signal subset of verses with `lexical_similarity < 0.45`
- `nt_ot_quotations.tsv` & `nt_ot_quotations.json` — Curated NT quotations aligned across `ABT (NT)`, `ABT (MT)`, and `ABT-LXX (LXX)` in EN, TC, SC with textual notes
