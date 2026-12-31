# AccordBible Open Bible Study Datasets (`accord-bible-study-datasets`)

> **A structured, trilingual (`EN` / `TC` / `SC`) open-data suite of 4 biblical research datasets — 31,381 records across 11 indexed SQLite tables, TSV, and JSON — built directly on the Accord Bible Translation (`ABT`) and Septuagint (`ABT-LXX`).**

Designed for **Bible students, scholars, pastors, app builders, and researchers**, this repository packages four high-value, cross-linked study datasets in clean, human-readable **TSV**, developer-friendly **JSON**, and a single ready-to-query **`accordbible_study_datasets.sqlite`** database (`29.5 MB`, zero setup required).

> 🌐 **Languages:** **English** · [繁體中文 (`README-TC.md`)](README-TC.md) · [简体中文 (`README-SC.md`)](README-SC.md)

---

## What's Inside (4 Datasets · 31,381 Records)

| # | Dataset | Directory | Records | Formats | Highlights |
|---|---|---|---:|---|---|
| **1** | **MT vs. LXX & NT Quotation Alignment** | [`01_mt_lxx_nt_alignment/`](01_mt_lxx_nt_alignment/README.md) | **24,502** OT rows + **104** NT quotes | TSV · JSON · SQLite | Full 39-book Hebrew MT (`ABT`) vs. Greek LXX (`ABT-LXX`) comparison in EN/TC/SC with lexical similarity & divergence tiers, plus 104 curated NT quotations tagged `LXX` / `MT` / `MT+LXX` / `Composite` |
| **2** | **Direct Speech ("Who Speaks to Whom")** | [`02_direct_speech/`](02_direct_speech/README.md) | **5,722** speech spans | TSV · JSON · SQLite | Every direct quotation across 62 books tagged with `speaker`, `addressee`, `speech_genre` (`dialogue`, `prayer`, `question`, `command`, `divine_oracle`, `parable`, etc.), `PersonID`s, and verbatim `ABT` / `ABT-TC` / `ABT-SC` text |
| **3** | **Curated Biblical Taxonomies** | [`03_biblical_taxonomies/`](03_biblical_taxonomies/README.md) | **273** curated entries | TSV · JSON · SQLite | 6 trilingual study tables: **Prayers** (45), **Miracles** (60), **Parables** (42), **Messianic Prophecies** (44, MT + LXX + NT), **Names & Titles of God & Christ** (46), and **Covenants, Feasts, Offerings & Chiasms** (36) |
| **4** | **Modern Trilingual Topical Index & Graph** | [`04_topical_index/`](04_topical_index/README.md) | **600** verse entries + **180** edges | TSV · JSON · SQLite | Modern replacement for *Nave's Topical Bible* covering **60 topics** across **6 domains**, with verbatim `ABT`/`ABT-TC`/`ABT-SC` verses, study-note counts, and a cross-topic knowledge graph |
| **All** | **Unified SQLite Database** | [`accordbible_study_datasets.sqlite`](accordbible_study_datasets.sqlite) | **31,381** total rows | SQLite (`29.5 MB`) | All 11 indexed tables in a single portable file |

---

## Why These Datasets Stand Out

- **Trilingual Parity (`EN` / `TC` / `SC`)** — Every single table and entry aligns verbatim English (`ABT` / `ABT-LXX`), Traditional Chinese (`ABT-TC` / `ABT-LXX-TC`), and Simplified Chinese (`ABT-SC` / `ABT-LXX-SC`).
- **Original-Text Transparent** — Directly grounded in Hebrew Masoretic, Greek Septuagint, and Greek New Testament traditions rather than opaque secondary summaries.
- **Ready for Any Workflow** — Open the `.tsv` files in Excel / Google Sheets / pandas, consume `.json` directly in web/mobile apps, or run instant SQL queries against `accordbible_study_datasets.sqlite`.
- **Reproducible Open Pipeline** — All builder scripts are included under [`scripts/`](scripts/) using portable `~/` paths, with SHA-256 verification in [`SHA256SUMS.txt`](SHA256SUMS.txt).

---

## Quick Start (SQLite)

```bash
sqlite3 accordbible_study_datasets.sqlite ".tables"
```

```sql
-- Top 10 speakers in direct speech
SELECT speaker, COUNT(*) AS spans
FROM direct_speech
GROUP BY speaker
ORDER BY spans DESC
LIMIT 10;

-- NT quotations of the OT that follow the LXX more closely than MT
SELECT nt_ref, ot_ref, source_alignment, theme_en
FROM nt_ot_quotations
WHERE source_alignment LIKE '%LXX%'
LIMIT 15;
```

---

## Rebuilding & Verification

```bash
python3 scripts/build_01_mt_lxx_nt.py
python3 scripts/build_02_direct_speech.py
python3 scripts/build_03_taxonomies.py
python3 scripts/build_04_topical_index.py
python3 scripts/build_unified_sqlite.py
sha256sum -c SHA256SUMS.txt
```

> **Note:** The builder scripts expect the companion AccordBible translation databases (`~/dev/ABT`, `~/dev/ABT-TC`, `~/dev/ABT-SC`, `~/dev/ABT-LXX`, `~/dev/ABT-LXX-TC`, `~/dev/ABT-LXX-SC`) and `~/accordbible/data/data/biblePeople.data`. If you only want to *use* the datasets, no rebuild is needed — everything is pre-built and ready in this repository.

---

## AccordBible Open-Data Ecosystem

- **Primary Translations:** [ABT](https://github.com/accordbible/ABT) · [ABT-TC](https://github.com/accordbible/ABT-TC) · [ABT-SC](https://github.com/accordbible/ABT-SC)
- **Septuagint Translations:** [ABT-LXX](https://github.com/accordbible/ABT-LXX) · [ABT-LXX-TC](https://github.com/accordbible/ABT-LXX-TC) · [ABT-LXX-SC](https://github.com/accordbible/ABT-LXX-SC)
- **Commentaries:** [accord-bible-study-commentary (`ABSC`)](https://github.com/accordbible/accord-bible-study-commentary) · [accord-bible-exegetical-commentary (`ABEC`)](https://github.com/accordbible/accord-bible-exegetical-commentary)
- **Chronology & Timelines:** [bible-chronology](https://github.com/accordbible/bible-chronology) · [accord-bible-timelines](https://github.com/accordbible/accord-bible-timelines)
- **Reference Bases:** [accord-hebrew-bible](https://github.com/accordbible/accord-hebrew-bible) · [accord-greek-new-testament](https://github.com/accordbible/accord-greek-new-testament) · [accord-hebrew-greek-lexicon](https://github.com/accordbible/accord-hebrew-greek-lexicon) · [bible-names](https://github.com/accordbible/bible-names) · [mapping-hebrew-bible-greek-septuagint](https://github.com/accordbible/mapping-hebrew-bible-greek-septuagint)

---

## Credits & License

Curated and directed by **[Eliran Wong](https://github.com/eliranwong)** (黃以樂牧師), assisted by multiple AI models across textual alignment, linguistic analysis, trilingual localization, verification, and packaging.

Digital distribution is freely permitted under **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)** with proper attribution to **[Eliran Wong](https://github.com/eliranwong)** and AccordBible (`https://accordbible.org`). © 2027 **[Eliran Wong](https://github.com/eliranwong)**. For **printed publishing** or commercial permissions, please contact <support@accordbible.org>. See [`LICENSE.md`](LICENSE.md) for full details.
