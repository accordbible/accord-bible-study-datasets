#!/usr/bin/env python3
"""
Shared utilities for AccordBible Open Bible Study Datasets (35_Bible_Study_Datasets).
Loads verbatim ABT / ABT-TC / ABT-SC and ABT-LXX / ABT-LXX-TC / ABT-LXX-SC texts,
ABT study-note counts, OpenCC t2s conversion, and cross-links to 33_Infographics & 34_Bible_Atlas.
"""

import csv
import json
import sqlite3
from pathlib import Path
import opencc

ROOT_DIR = Path(__file__).resolve().parent.parent
WORKSPACE_DIR = ROOT_DIR.parent
INFOGRAPHICS_MANIFEST = WORKSPACE_DIR / "33_Infographics" / "manifest.tsv"
ATLAS_MANIFEST = WORKSPACE_DIR / "34_Bible_Atlas" / "manifest.tsv"

HOME = Path.home()
DB_PATHS = {
    "abt_en": HOME / "dev/ABT/ABT.bible",
    "abt_tc": HOME / "dev/ABT-TC/ABT-TC.bible",
    "abt_sc": HOME / "dev/ABT-SC/ABT-SC.bible",
    "lxx_en": HOME / "dev/ABT-LXX/ABT-LXX.bible",
    "lxx_tc": HOME / "dev/ABT-LXX-TC/ABT-LXX-TC.bible",
    "lxx_sc": HOME / "dev/ABT-LXX-SC/ABT-LXX-SC.bible",
    "people": HOME / "accordbible/data/data/biblePeople.data",
}

_T2S = opencc.OpenCC("t2s")


def t2s(text):
    return _T2S.convert(text) if text else ""


BOOKS_EN = {
    1: "Genesis", 2: "Exodus", 3: "Leviticus", 4: "Numbers", 5: "Deuteronomy",
    6: "Joshua", 7: "Judges", 8: "Ruth", 9: "1 Samuel", 10: "2 Samuel",
    11: "1 Kings", 12: "2 Kings", 13: "1 Chronicles", 14: "2 Chronicles",
    15: "Ezra", 16: "Nehemiah", 17: "Esther", 18: "Job", 19: "Psalms",
    20: "Proverbs", 21: "Ecclesiastes", 22: "Song of Songs", 23: "Isaiah",
    24: "Jeremiah", 25: "Lamentations", 26: "Ezekiel", 27: "Daniel",
    28: "Hosea", 29: "Joel", 30: "Amos", 31: "Obadiah", 32: "Jonah",
    33: "Micah", 34: "Nahum", 35: "Habakkuk", 36: "Zephaniah", 37: "Haggai",
    38: "Zechariah", 39: "Malachi", 40: "Matthew", 41: "Mark", 42: "Luke",
    43: "John", 44: "Acts", 45: "Romans", 46: "1 Corinthians", 47: "2 Corinthians",
    48: "Galatians", 49: "Ephesians", 50: "Philippians", 51: "Colossians",
    52: "1 Thessalonians", 53: "2 Thessalonians", 54: "1 Timothy", 55: "2 Timothy",
    56: "TITUS", 57: "Philemon", 58: "Hebrews", 59: "James", 60: "1 Peter",
    61: "2 Peter", 62: "1 John", 63: "2 John", 64: "3 John", 65: "Jude",
    66: "Revelation",
}
BOOKS_EN[56] = "Titus"

BOOKS_TC = {
    1: "創世記", 2: "出埃及記", 3: "利未記", 4: "民數記", 5: "申命記",
    6: "約書亞記", 7: "士師記", 8: "路得記", 9: "撒母耳記上", 10: "撒母耳記下",
    11: "列王紀上", 12: "列王紀下", 13: "歷代志上", 14: "歷代志下",
    15: "以斯拉記", 16: "尼希米記", 17: "以斯帖記", 18: "約伯記", 19: "詩篇",
    20: "箴言", 21: "傳道書", 22: "雅歌", 23: "以賽亞書", 24: "耶利米書",
    25: "耶利米哀歌", 26: "以西結書", 27: "但以理書", 28: "何西阿書", 29: "約珥書",
    30: "阿摩司書", 31: "俄巴底亞書", 32: "約拿書", 33: "彌迦書", 34: "那鴻書",
    35: "哈巴谷書", 36: "西番雅書", 37: "哈該書", 38: "撒迦利亞書", 39: "瑪拉基書",
    40: "馬太福音", 41: "馬可福音", 42: "路加福音", 43: "約翰福音", 44: "使徒行傳",
    45: "羅馬書", 46: "哥林多前書", 47: "哥林多後書", 48: "加拉太書", 49: "以弗所書",
    50: "腓立比書", 51: "歌羅西書", 52: "帖撒羅尼迦前書", 53: "帖撒羅尼迦後書",
    54: "提摩太前書", 55: "提摩太後書", 56: "提多書", 57: "腓利門書", 58: "希伯來書",
    59: "雅各書", 60: "彼得前書", 61: "彼得後書", 62: "約翰一書", 63: "約翰二書",
    64: "約翰三書", 65: "猶大書", 66: "啟示錄",
}

BOOKS_SC = {k: t2s(v) for k, v in BOOKS_TC.items()}


def ref_str(b, c, v, lang="en"):
    bmap = BOOKS_EN if lang == "en" else (BOOKS_TC if lang == "tc" else BOOKS_SC)
    return f"{bmap[b]} {c}:{v}"


def load_bible(key, ot_only=False):
    con = sqlite3.connect(DB_PATHS[key])
    q = "SELECT Book, Chapter, Verse, Scripture FROM VersesPlain"
    if ot_only:
        q += " WHERE Book BETWEEN 1 AND 39"
    out = {}
    for b, c, v, txt in con.execute(q):
        out[(b, c, v)] = (txt or "").strip()
    con.close()
    return out


def load_note_counts():
    con = sqlite3.connect(DB_PATHS["abt_en"])
    out = {}
    for b, c, v, cnt in con.execute("SELECT Book, Chapter, Verse, COUNT(*) FROM Notes GROUP BY Book, Chapter, Verse"):
        out[(b, c, v)] = cnt
    con.close()
    return out


def load_visual_indexes():
    """Return (infographics_by_book, infographics_by_bcv, atlas_by_book, atlas_by_bcv)."""
    inf_b, inf_bcv = {}, {}
    if INFOGRAPHICS_MANIFEST.exists():
        with open(INFOGRAPHICS_MANIFEST, encoding="utf-8") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                b, c, v = int(r["book"]), int(r["chapter"]), int(r["verse"])
                inf_b.setdefault(b, []).append(r["filename"])
                inf_bcv[(b, c, v)] = r["filename"]
    atl_b, atl_bcv = {}, {}
    if ATLAS_MANIFEST.exists():
        with open(ATLAS_MANIFEST, encoding="utf-8") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                b, c, v = int(r["book"]), int(r["chapter"]), int(r["verse"])
                atl_b.setdefault(b, []).append(r["filename"])
                atl_bcv[(b, c, v)] = r["filename"]
    return inf_b, inf_bcv, atl_b, atl_bcv


def write_tsv(path, rows, fieldnames=None):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        return
    if fieldnames is None:
        fieldnames = list(rows[0].keys())
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, delimiter="\t")
        w.writeheader()
        w.writerows(rows)


def write_json(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False), encoding="utf-8")
