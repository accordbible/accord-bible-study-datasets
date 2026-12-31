#!/usr/bin/env python3
"""
Compiles all 4 AccordBible Open Bible Study Datasets into a single indexed
SQLite database: accordbible_study_datasets.sqlite
"""

import csv
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "accordbible_study_datasets.sqlite"

TABLES = [
    ("mt_lxx_ot_comparison", ROOT / "01_mt_lxx_nt_alignment" / "mt_lxx_ot_comparison.tsv",
     ["(book, chapter, verse)", "(divergence_class)"]),
    ("nt_ot_quotations", ROOT / "01_mt_lxx_nt_alignment" / "nt_ot_quotations.tsv",
     ["(nt_book, nt_chapter, nt_verse)", "(ot_book, ot_chapter, ot_verse)", "(source_alignment)"]),
    ("direct_speech", ROOT / "02_direct_speech" / "direct_speech.tsv",
     ["(book, chapter, start_verse)", "(speaker_en)", "(speech_genre)"]),
    ("prayers", ROOT / "03_biblical_taxonomies" / "prayers.tsv",
     ["(book, chapter, verse)", "(genre)"]),
    ("miracles", ROOT / "03_biblical_taxonomies" / "miracles.tsv",
     ["(book, chapter, verse)", "(category)"]),
    ("parables", ROOT / "03_biblical_taxonomies" / "parables.tsv",
     ["(book, chapter, verse)", "(category)"]),
    ("messianic_prophecies", ROOT / "03_biblical_taxonomies" / "messianic_prophecies.tsv",
     ["(ot_book, ot_chapter, ot_verse)", "(nt_book, nt_chapter, nt_verse)"]),
    ("divine_names_titles", ROOT / "03_biblical_taxonomies" / "divine_names_titles.tsv",
     ["(testament)", "(book, chapter, verse)"]),
    ("covenants_feasts_chiasms", ROOT / "03_biblical_taxonomies" / "covenants_feasts_chiasms.tsv",
     ["(\"group\")", "(book, chapter, verse)"]),
    ("topical_index", ROOT / "04_topical_index" / "topical_index.tsv",
     ["(slug)", "(domain_en)", "(book, chapter, verse)"]),
    ("topic_cross_references", ROOT / "04_topical_index" / "topic_cross_references.tsv",
     ["(source_slug)", "(target_slug)"]),
]

INT_COLS = {"book", "chapter", "verse", "nt_book", "nt_chapter", "nt_verse", "ot_book", "ot_chapter", "ot_verse",
            "start_verse", "end_verse", "verse_count", "rank", "abt_note_count"}
REAL_COLS = {"lexical_similarity"}


def col_type(c):
    if c in INT_COLS:
        return "INTEGER"
    if c in REAL_COLS:
        return "REAL"
    return "TEXT"


def main():
    if DB_PATH.exists():
        DB_PATH.unlink()
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    cur.execute("PRAGMA journal_mode=OFF;")
    cur.execute("PRAGMA synchronous=OFF;")

    total_rows = 0
    for tname, tsv_path, indexes in TABLES:
        with open(tsv_path, encoding="utf-8") as f:
            reader = csv.DictReader(f, delimiter="\t")
            cols = reader.fieldnames
            col_defs = ", ".join(f'"{c}" {col_type(c)}' for c in cols)
            cur.execute(f'CREATE TABLE "{tname}" ({col_defs});')
            placeholders = ", ".join("?" for _ in cols)
            col_list = ", ".join(f'"{c}"' for c in cols)
            batch = []
            for r in reader:
                vals = []
                for c in cols:
                    v = r[c]
                    if c in INT_COLS:
                        vals.append(int(v) if v != "" else None)
                    elif c in REAL_COLS:
                        vals.append(float(v) if v != "" else None)
                    else:
                        vals.append(v)
                batch.append(vals)
            cur.executemany(f'INSERT INTO "{tname}" ({col_list}) VALUES ({placeholders});', batch)
            for idx_i, idx_cols in enumerate(indexes, 1):
                cur.execute(f'CREATE INDEX "idx_{tname}_{idx_i}" ON "{tname}" {idx_cols};')
            total_rows += len(batch)
            print(f"  {tname:28s}: {len(batch):>6,} rows")

    con.commit()
    cur.execute("VACUUM;")
    con.close()
    print(f"\nUnified SQLite created: {DB_PATH} ({DB_PATH.stat().st_size / (1024*1024):.2f} MB, {total_rows:,} total rows across {len(TABLES)} tables)")


if __name__ == "__main__":
    main()
