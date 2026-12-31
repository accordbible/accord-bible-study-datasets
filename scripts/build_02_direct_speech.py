#!/usr/bin/env python3
"""
Dataset 2: Direct Speech / "Who Speaks to Whom" Dataset across all 66 books.
Extracts every direct quotation span from ABT.bible (tracking multi-verse curly quotes),
resolves Speaker & Addressee via narrative speech-frame parsing + biblePeople.data,
classifies Speech Genre, and aligns verbatim ABT / ABT-TC / ABT-SC text.
"""

import collections
import re
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (
    BOOKS_EN, BOOKS_TC, BOOKS_SC, DB_PATHS, ROOT_DIR,
    load_bible, ref_str, t2s, write_json, write_tsv,
)

OUT_DIR = ROOT_DIR / "02_direct_speech"

SPEECH_VERBS = (
    r"said|spoke|answered|replied|asked|cried|called|declared|commanded|ordered|"
    r"told|prayed|sang|shouted|whispered|swore|promised|warned|exclaimed|proclaimed|"
    r"responded|blessed|cursed|pleaded|begged|testified|preached|taught|announced|saying"
)

FRAME_TO_RE = re.compile(
    rf"([A-Z][A-Za-z'’\-]+(?:\s+(?:the\s+)?[A-Z][A-Za-z'’\-]+){{0,3}}|the\s+LORD(?:\s+God)?|God|Jesus|he|she|they)\s+"
    rf"(?:also\s+|then\s+|again\s+)?(?:{SPEECH_VERBS})\s+(?:to|unto)\s+"
    rf"([A-Z][A-Za-z'’\-]+(?:\s+(?:the\s+)?[A-Z][A-Za-z'’\-]+){{0,3}}|the\s+LORD(?:\s+God)?|God|Jesus|him|her|them|his\s+\w+|the\s+\w+)",
    re.I,
)

FRAME_SOLO_RE = re.compile(
    rf"([A-Z][A-Za-z'’\-]+(?:\s+(?:the\s+)?[A-Z][A-Za-z'’\-]+){{0,3}}|the\s+LORD(?:\s+God)?|God|Jesus|he|she|they)\s+"
    rf"(?:also\s+|then\s+|again\s+)?(?:{SPEECH_VERBS})\b",
    re.I,
)

SPEAKER_TC_MAP = {
    "The LORD": "上主",
    "The LORD God": "上主神",
    "God": "神",
    "Jesus": "耶穌",
    "Moses": "摩西",
    "Aaron": "亞倫",
    "Abraham": "亞伯拉罕",
    "Abram": "亞伯蘭",
    "Sarah": "撒拉",
    "Isaac": "以撒",
    "Jacob": "雅各",
    "Joseph": "約瑟",
    "Pharaoh": "法老",
    "Joshua": "約書亞",
    "Samuel": "撒母耳",
    "Saul": "掃羅",
    "David": "大衛",
    "Solomon": "所羅門",
    "Elijah": "以利亞",
    "Elisha": "以利沙",
    "Job": "約伯",
    "Isaiah": "以賽亞",
    "Jeremiah": "耶利米",
    "Ezekiel": "以西結",
    "Daniel": "但以理",
    "Peter": "彼得",
    "Paul": "保羅",
    "John": "約翰",
    "John the Baptist": "施洗約翰",
    "Mary": "馬利亞",
    "Pilate": "彼拉多",
    "Angel of the LORD": "上主的使者",
    "Satan": "撒但",
    "Disciples": "門徒",
    "Crowd": "眾人",
    "Israel": "以色列人",
    "Prophet": "先知",
    "Psalmist": "詩人",
    "Unspecified": "未明指",
}


def load_people_index():
    """Map (book, chapter, verse) -> list of (person_id, name_en, name_tc)."""
    con = sqlite3.connect(DB_PATHS["people"])
    tc_map = {}
    for pid, name_tc in con.execute("SELECT DISTINCT PersonID, Name FROM PEOPLE_TC"):
        tc_map[pid] = name_tc
    by_bcv = collections.defaultdict(list)
    for b, c, v, pid, name_en in con.execute("SELECT Book, Chapter, Verse, PersonID, Name FROM PEOPLE"):
        by_bcv[(b, c, v)].append((pid, name_en, tc_map.get(pid, "")))
    con.close()
    return by_bcv


def norm_entity(raw):
    if not raw:
        return ""
    s = re.sub(r"\s+", " ", raw.strip(" ,.;:!?\"“”"))
    low = s.lower()
    if low in ("the lord", "lord", "yahweh"):
        return "The LORD"
    if low in ("the lord god", "lord god"):
        return "The LORD God"
    if low == "god":
        return "God"
    if low == "jesus":
        return "Jesus"
    if low in ("he", "she", "they", "him", "her", "them"):
        return ""
    return s


def infer_speaker_addressee(b, c, v, pre_text, speech_text, people_idx, last_speaker):
    speaker, addressee, pids = "", "", []
    # Check speech frame before opening quote
    m_to = list(FRAME_TO_RE.finditer(pre_text))
    if m_to:
        m = m_to[-1]
        speaker = norm_entity(m.group(1))
        addressee = norm_entity(m.group(2))
    else:
        m_solo = list(FRAME_SOLO_RE.finditer(pre_text))
        if m_solo:
            speaker = norm_entity(m_solo[-1].group(1))

    # Check divine oracle formula inside speech
    if re.search(r"thus says the LORD|declares the LORD|says the LORD", speech_text, re.I):
        if not speaker:
            speaker = "The LORD"

    # Cross-check biblePeople.data for this verse (and previous verse)
    plist = people_idx.get((b, c, v), []) or people_idx.get((b, c, max(1, v - 1)), [])
    if plist:
        pids = [str(p[0]) for p in plist[:4]]
        if not speaker:
            speaker = plist[0][1]
        if not addressee and len(plist) >= 2:
            for p in plist[1:]:
                if p[1].lower() != speaker.lower():
                    addressee = p[1]
                    break

    # Book-level defaults when still empty
    if not speaker:
        if 40 <= b <= 43 and re.search(r"\btruly I tell you\b|\bI am the\b|\bmy Father\b|\bkingdom of", speech_text, re.I):
            speaker = "Jesus"
        elif b == 19:
            speaker = "Psalmist"
        elif 23 <= b <= 39:
            speaker = "The LORD" if re.search(r"\bI will\b|\bmy people\b|\bmy servant\b", speech_text) else "Prophet"
        elif last_speaker:
            speaker = last_speaker
        else:
            speaker = "Unspecified"

    if not addressee:
        if re.search(r"\bO LORD\b|\bO God\b|\bFather,\b|\bLord,\b", speech_text):
            addressee = "God"
        elif speaker in ("The LORD", "The LORD God", "God") and 1 <= b <= 39:
            addressee = "Israel"
        elif speaker == "Jesus" and 40 <= b <= 43:
            addressee = "Disciples / Crowd"
        else:
            addressee = "Unspecified"

    return speaker, addressee, ",".join(pids)


def classify_genre(speaker, addressee, text):
    low = text.lower()
    if re.search(r"thus says the lord|declares the lord|says the lord almighty", low):
        return "divine_oracle"
    if addressee in ("God", "The LORD", "The LORD God") or re.search(r"\bo lord\b|\bo god\b|\bour father\b|\bfather, forgive\b", low):
        if re.search(r"\bpraise\b|\bhallelujah\b|\bholy, holy\b|\bgive thanks\b|\bbless the lord\b", low):
            return "praise_hymn"
        if re.search(r"\bhow long\b|\bwhy have you\b|\balas\b|\bwoe\b|\bhave mercy\b", low):
            return "lament_prayer"
        return "prayer"
    if re.search(r"kingdom of (heaven|god) is like|a certain man|a sower went|listen to another parable", low):
        return "parable"
    if re.search(r"\bblessed (is|are)\b|\bmay the lord bless\b|\bcursed (is|be)\b|\bpeace be (with|to) you\b", low):
        return "blessing_curse"
    if re.search(r"\bwoe to\b|\balas\b|\bhow long\b", low):
        return "lament_cry"
    if re.search(r"\bi will establish my covenant\b|\bi swear by myself\b|\bsurely i will\b|\bi promise\b", low):
        return "promise_covenant"
    if text.strip().endswith("?") and len(text) < 260:
        return "question"
    if re.search(r"\byou shall not\b|\bdo not\b|\bgo,\b|\bcommand\b|\blisten,\b|\bhear, o\b|\bobey\b", low):
        return "command"
    if re.search(r"\bpraise the lord\b|\bhallelujah\b|\bholy, holy\b|\bglory to god\b", low):
        return "praise_hymn"
    return "dialogue"


def tc_label(name, people_name_tc):
    if name in SPEAKER_TC_MAP:
        return SPEAKER_TC_MAP[name]
    if name in people_name_tc:
        return people_name_tc[name]
    if name == "Disciples / Crowd":
        return "門徒／眾人"
    return name


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    print("Loading ABT EN/TC/SC & biblePeople.data...")
    en = load_bible("abt_en")
    tc = load_bible("abt_tc")
    sc = load_bible("abt_sc")
    people_idx = load_people_index()

    # Build EN -> TC name map from biblePeople.data
    people_name_tc = {}
    for plist in people_idx.values():
        for _, nen, ntc in plist:
            if nen and ntc and nen not in people_name_tc:
                people_name_tc[nen] = ntc

    # Group verses by (book, chapter)
    by_bc = collections.defaultdict(list)
    for (b, c, v), txt in sorted(en.items()):
        by_bc[(b, c)].append((v, txt))

    speeches = []
    sid = 0
    genre_counts = collections.Counter()
    speaker_counts = collections.Counter()
    book_counts = collections.Counter()

    for (b, c), vlist in sorted(by_bc.items()):
        in_quote = False
        cur_start_v = None
        cur_pre = ""
        cur_en_parts = []
        cur_verses = []
        last_speaker = ""

        for v, txt in vlist:
            # Scan character by character for curly quotes “ and ”
            pos = 0
            n = len(txt)
            while pos < n:
                if not in_quote:
                    oq = txt.find("“", pos)
                    if oq == -1:
                        break
                    in_quote = True
                    cur_start_v = v
                    cur_pre = txt[:oq][-180:]
                    cur_en_parts = []
                    cur_verses = [v]
                    pos = oq + 1
                else:
                    cq = txt.find("”", pos)
                    if cq == -1:
                        cur_en_parts.append(txt[pos:].strip())
                        if v not in cur_verses:
                            cur_verses.append(v)
                        pos = n
                    else:
                        cur_en_parts.append(txt[pos:cq].strip())
                        if v not in cur_verses:
                            cur_verses.append(v)
                        # Close speech
                        speech_en = " ".join(p for p in cur_en_parts if p).strip()
                        if len(speech_en) >= 3:
                            sid += 1
                            end_v = cur_verses[-1]
                            sp, ad, pids = infer_speaker_addressee(b, c, cur_start_v, cur_pre, speech_en, people_idx, last_speaker)
                            if sp not in ("Unspecified", ""):
                                last_speaker = sp
                            genre = classify_genre(sp, ad, speech_en)
                            genre_counts[genre] += 1
                            speaker_counts[sp] += 1
                            book_counts[b] += 1
                            # Align TC & SC verse span
                            tc_span = " ".join(tc.get((b, c, vv), "") for vv in range(cur_start_v, end_v + 1)).strip()
                            sc_span = " ".join(sc.get((b, c, vv), "") for vv in range(cur_start_v, end_v + 1)).strip()
                            sp_tc = tc_label(sp, people_name_tc)
                            ad_tc = tc_label(ad, people_name_tc)
                            ref_e = f"{BOOKS_EN[b]} {c}:{cur_start_v}" if cur_start_v == end_v else f"{BOOKS_EN[b]} {c}:{cur_start_v}-{end_v}"
                            ref_t = f"{BOOKS_TC[b]} {c}:{cur_start_v}" if cur_start_v == end_v else f"{BOOKS_TC[b]} {c}:{cur_start_v}-{end_v}"
                            ref_s = f"{BOOKS_SC[b]} {c}:{cur_start_v}" if cur_start_v == end_v else f"{BOOKS_SC[b]} {c}:{cur_start_v}-{end_v}"
                            speeches.append({
                                "speech_id": f"SP_{sid:05d}",
                                "book": b,
                                "chapter": c,
                                "start_verse": cur_start_v,
                                "end_verse": end_v,
                                "verse_count": end_v - cur_start_v + 1,
                                "ref_en": ref_e,
                                "ref_tc": ref_t,
                                "ref_sc": ref_s,
                                "speaker_en": sp,
                                "speaker_tc": sp_tc,
                                "speaker_sc": t2s(sp_tc),
                                "addressee_en": ad,
                                "addressee_tc": ad_tc,
                                "addressee_sc": t2s(ad_tc),
                                "speech_genre": genre,
                                "person_ids": pids,
                                "speech_en": speech_en,
                                "abt_tc_context": tc_span,
                                "abt_sc_context": sc_span,
                            })
                        in_quote = False
                        pos = cq + 1

        # Close any chapter-spanning quote at end of chapter
        if in_quote and cur_en_parts:
            speech_en = " ".join(p for p in cur_en_parts if p).strip()
            if len(speech_en) >= 3:
                sid += 1
                end_v = cur_verses[-1]
                sp, ad, pids = infer_speaker_addressee(b, c, cur_start_v, cur_pre, speech_en, people_idx, last_speaker)
                genre = classify_genre(sp, ad, speech_en)
                genre_counts[genre] += 1
                speaker_counts[sp] += 1
                book_counts[b] += 1
                tc_span = " ".join(tc.get((b, c, vv), "") for vv in range(cur_start_v, end_v + 1)).strip()
                sc_span = " ".join(sc.get((b, c, vv), "") for vv in range(cur_start_v, end_v + 1)).strip()
                sp_tc = tc_label(sp, people_name_tc)
                ad_tc = tc_label(ad, people_name_tc)
                ref_e = f"{BOOKS_EN[b]} {c}:{cur_start_v}" if cur_start_v == end_v else f"{BOOKS_EN[b]} {c}:{cur_start_v}-{end_v}"
                ref_t = f"{BOOKS_TC[b]} {c}:{cur_start_v}" if cur_start_v == end_v else f"{BOOKS_TC[b]} {c}:{cur_start_v}-{end_v}"
                ref_s = f"{BOOKS_SC[b]} {c}:{cur_start_v}" if cur_start_v == end_v else f"{BOOKS_SC[b]} {c}:{cur_start_v}-{end_v}"
                speeches.append({
                    "speech_id": f"SP_{sid:05d}",
                    "book": b,
                    "chapter": c,
                    "start_verse": cur_start_v,
                    "end_verse": end_v,
                    "verse_count": end_v - cur_start_v + 1,
                    "ref_en": ref_e,
                    "ref_tc": ref_t,
                    "ref_sc": ref_s,
                    "speaker_en": sp,
                    "speaker_tc": sp_tc,
                    "speaker_sc": t2s(sp_tc),
                    "addressee_en": ad,
                    "addressee_tc": ad_tc,
                    "addressee_sc": t2s(ad_tc),
                    "speech_genre": genre,
                    "person_ids": pids,
                    "speech_en": speech_en,
                    "abt_tc_context": tc_span,
                    "abt_sc_context": sc_span,
                })

    write_tsv(OUT_DIR / "direct_speech.tsv", speeches)
    stats = {
        "total_speeches": len(speeches),
        "books_with_direct_speech": len(book_counts),
        "by_genre": dict(genre_counts.most_common()),
        "top_25_speakers": dict(speaker_counts.most_common(25)),
    }
    write_json(OUT_DIR / "direct_speech_stats.json", stats)

    readme = [
        "# Dataset 2 — Direct Speech / \"Who Speaks to Whom\" (`ABT`, `ABT-TC` & `ABT-SC`)",
        "",
        f"Every direct speech span extracted across **{len(book_counts)} / 66 canonical books** (**{len(speeches):,}** direct speech spans) from `ABT.bible`, cross-referenced with `biblePeople.data` (`PersonID`s) and aligned with `ABT-TC` and `ABT-SC` verse contexts.",
        "",
        "## Speech Genre Distribution",
        "",
        "| Speech Genre | Count |",
        "|---|---:|",
    ]
    for g, cnt in genre_counts.most_common():
        readme.append(f"| `{g}` | {cnt:,} |")
    readme.extend([
        "",
        "## Top 15 Speakers",
        "",
        "| Speaker | Speech Spans |",
        "|---|---:|",
    ])
    for sp, cnt in speaker_counts.most_common(15):
        readme.append(f"| {sp} | {cnt:,} |")
    readme.extend([
        "",
        "## Files",
        "- `direct_speech.tsv` — All extracted direct speech spans with `speaker`, `addressee`, `speech_genre`, `person_ids`, `speech_en`, `abt_tc_context`, and `abt_sc_context`",
        "- `direct_speech_stats.json` — Aggregate breakdown by book, speaker, and genre",
    ])
    (OUT_DIR / "README.md").write_text("\n".join(readme) + "\n", encoding="utf-8")

    print(f"Dataset 2 built: {len(speeches):,} speech spans across {len(book_counts)} books | genres={dict(genre_counts.most_common(6))}")


if __name__ == "__main__":
    main()
