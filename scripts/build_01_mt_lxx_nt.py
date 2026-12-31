#!/usr/bin/env python3
"""
Dataset 1: MT vs. LXX + NT Quotation Alignment Dataset
  - 01_mt_lxx_nt_alignment/mt_lxx_ot_comparison.tsv (all 39 OT books, EN/TC/SC)
  - 01_mt_lxx_nt_alignment/mt_lxx_major_divergences.tsv (high-signal textual divergences)
  - 01_mt_lxx_nt_alignment/nt_ot_quotations.tsv & .json (curated major NT quotations aligned across MT, LXX, NT in EN/TC/SC)
  - 01_mt_lxx_nt_alignment/README.md
"""

import collections
import difflib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (
    BOOKS_EN, BOOKS_TC, BOOKS_SC, ROOT_DIR,
    load_bible, ref_str, t2s, write_json, write_tsv,
)

OUT_DIR = ROOT_DIR / "01_mt_lxx_nt_alignment"
TOKEN_RE = re.compile(r"[a-z0-9']+")


def lexical_sim(a, b):
    if not a or not b:
        return 0.0
    ta = TOKEN_RE.findall(a.lower())
    tb = TOKEN_RE.findall(b.lower())
    if not ta or not tb:
        return 0.0
    return round(difflib.SequenceMatcher(None, ta, tb).ratio(), 4)


# Curated high-impact NT Quotations & Major Allusions of the OT:
# (nt_b, nt_c, nt_v, ot_b, ot_c, ot_v, lxx_c, lxx_v, alignment, speaker_en, speaker_tc, category, note_en, note_tc)
NT_OT_QUOTES = [
    # Gospels
    (40, 1, 23, 23, 7, 14, 7, 14, "LXX", "Matthew (Narrator)", "馬太（敘述者）", "Christology",
     "MT has 'almah' ('young woman'); LXX renders 'parthenos' ('virgin'), which Matthew quotes verbatim.",
     "希伯來文作「年輕女子」（almah），七十士譯本譯作「童貞女」（parthenos），馬太直接引用希臘文讀法。"),
    (40, 2, 6, 33, 5, 2, 5, 1, "Paraphrase/Composite", "Chief Priests & Scribes", "祭司長與文士", "Christology",
     "Adapts Micah 5:2 (LXX 5:1) with 2 Sam 5:2 ('shepherd my people Israel'), turning 'little among clans' into 'by no means least.'",
     "綜合彌迦書 5:2（LXX 5:1）與撒下 5:2（「牧養我民以色列」），並強調伯利恆「絕非最小」。"),
    (40, 2, 15, 28, 11, 1, 11, 1, "MT", "Matthew (Narrator)", "馬太（敘述者）", "Christology",
     "Follows MT singular 'my son' (beni); LXX reads plural 'his children' (ta tekna autou).",
     "跟隨馬所拉文本單數「我的兒子」，而七十士譯本作複數「他的兒女」。"),
    (40, 2, 18, 24, 31, 15, 38, 15, "MT+LXX", "Matthew (Narrator)", "馬太（敘述者）", "Fulfillment",
     "Quotes Jeremiah's lament of Rachel weeping in Ramah (LXX Jer 38:15 due to Jeremiah's distinct LXX chapter order).",
     "引用耶利米書拉結在拉瑪哭泣的哀歌（七十士譯本編於耶 38:15）。"),
    (40, 3, 3, 23, 40, 3, 40, 3, "LXX", "Matthew / Mark / Luke", "馬太／馬可／路加", "Forerunner",
     "LXX links 'in the wilderness' to 'a voice crying' rather than 'prepare the way in the wilderness' (MT).",
     "七十士譯本將「在曠野」連於「有人聲呼喊」，而非如馬所拉文本連於「預備道路」。"),
    (40, 4, 4, 5, 8, 3, 8, 3, "LXX", "Jesus", "耶穌", "Temptation",
     "Quotes Deut 8:3 verbatim from LXX including 'every word' (rhemati), whereas MT omits 'word' (supplied by context).",
     "直引七十士譯本申 8:3，包含明確的「話語」（rhemati）。"),
    (40, 4, 6, 19, 91, 11, 90, 11, "LXX", "Satan", "撒但", "Temptation",
     "Quotes Ps 91:11–12 (LXX Ps 90:11–12) while omitting 'to guard you in all your ways.'",
     "引用詩 91:11–12（LXX 詩 90:11–12），卻刻意刪去「在你行的一切道路上保護你」。"),
    (40, 4, 7, 5, 6, 16, 6, 16, "LXX", "Jesus", "耶穌", "Temptation",
     "Quotes Deut 6:16 ('Do not put the Lord your God to the test') in singular matching LXX's application.",
     "引用申 6:16「不可試探主你的神」，與七十士譯本呼應。"),
    (40, 4, 10, 5, 6, 13, 6, 13, "LXX", "Jesus", "耶穌", "Temptation",
     "MT reads 'fear the LORD'; LXX adds 'only' (monō) and renders 'worship' (proskynēseis), matched by Jesus.",
     "馬所拉文本作「敬畏上主」，七十士譯本譯為「敬拜」並加「單單」（monō），耶穌正引此讀法。"),
    (40, 4, 15, 23, 9, 1, 9, 1, "MT", "Matthew (Narrator)", "馬太（敘述者）", "Mission",
     "Closer to MT geographical phrasing ('Galilee of the nations') than LXX's paraphrastic rendering.",
     "地理表述（「外邦人的加利利」）較接近馬所拉文本。"),
    (40, 8, 17, 23, 53, 4, 53, 4, "MT", "Matthew (Narrator)", "馬太（敘述者）", "Healing",
     "Follows MT literal 'our sicknesses / pains'; LXX spiritualizes to 'our sins' (hamartias).",
     "緊貼希伯來文「我們的病患與痛苦」；七十士譯本則靈意化譯為「我們的罪」。"),
    (40, 9, 13, 28, 6, 6, 6, 6, "MT+LXX", "Jesus", "耶穌", "Ethics",
     "Quotes Hosea 6:6 ('I desire mercy, not sacrifice'), aligning both MT hesed and LXX eleos.",
     "引用何西阿書 6:6「我喜愛憐憫，不喜愛祭祀」，希伯來文與希臘文一致。"),
    (40, 12, 18, 23, 42, 1, 42, 1, "LXX", "Matthew (Narrator)", "馬太（敘述者）", "Servant",
     "Blends MT with LXX Isa 42:4 ('in his name the Gentiles will hope', where MT reads 'coastlands wait for his Torah').",
     "結合馬所拉與七十士譯本，末句「萬邦要仰望他的名」採用七十士譯本讀法。"),
    (40, 13, 14, 23, 6, 9, 6, 9, "LXX", "Jesus", "耶穌", "Parables",
     "LXX softens MT's harsh imperatives ('make their hearts dull') into indicative descriptions ('this people's heart has grown dull').",
     "七十士譯本將希伯來文的命令語氣柔化為陳述句（「這百姓心蒙脂油」），耶穌採此讀法。"),
    (40, 15, 8, 23, 29, 13, 29, 13, "LXX", "Jesus", "耶穌", "Worship",
     "Quotes LXX 'in vain do they worship me, teaching human commands as doctrines' (MT: 'their fear of me is a taught human command').",
     "引用七十士譯本「他們將人的吩咐當作教義教導人，所以拜我也是枉然」。"),
    (40, 19, 5, 1, 2, 24, 2, 24, "LXX", "Jesus", "耶穌", "Marriage",
     "LXX explicitly adds 'the two' ('the two shall become one flesh'), quoted by Jesus and Paul (Eph 5:31).",
     "七十士譯本明確加上「二人」（「二人成為一體」），耶穌與保羅（弗 5:31）皆引用之。"),
    (40, 21, 5, 38, 9, 9, 9, 9, "MT+LXX", "Matthew (Narrator)", "馬太（敘述者）", "Messiah",
     "Opens with Isa 62:11 ('Say to Daughter Zion') then quotes Zech 9:9 closely following MT's two animals.",
     "開頭融合賽 62:11，主體緊貼撒迦利亞書 9:9 的謙和君王騎驢預言。"),
    (40, 21, 16, 19, 8, 2, 8, 3, "LXX", "Jesus", "耶穌", "Worship",
     "MT reads 'ordained strength' (oz); LXX renders 'prepared praise' (ainon), which Jesus cites in the Temple.",
     "希伯來文作「建立了能力」，七十士譯本譯作「完全了讚美」，耶穌於聖殿正引七十士譯本。"),
    (40, 21, 42, 19, 118, 22, 117, 22, "LXX", "Jesus", "耶穌", "Christology",
     "Quotes Ps 118:22–23 (LXX 117:22–23) verbatim from LXX ('stone the builders rejected has become the cornerstone').",
     "直引七十士譯本詩 118:22–23（LXX 117:22–23）「匠人所棄的石頭已成了房角石」。"),
    (40, 22, 32, 2, 3, 6, 3, 6, "MT+LXX", "Jesus", "耶穌", "Resurrection",
     "Quotes Yahweh's self-identification at the Burning Bush ('I am the God of Abraham, Isaac, and Jacob').",
     "引用荊棘火焰中神的自稱，論證復活的真實性。"),
    (40, 22, 37, 5, 6, 5, 6, 5, "LXX", "Jesus", "耶穌", "Greatest Command",
     "Includes 'mind' (dianoia, from LXX) alongside heart and soul to express whole-person love.",
     "引用申命記 6:5 愛神大誡命，融入七十士譯本的「盡意」（dianoia）。"),
    (40, 22, 39, 3, 19, 18, 19, 18, "MT+LXX", "Jesus", "耶穌", "Greatest Command",
     "Quotes Lev 19:18 ('Love your neighbor as yourself') identically across MT and LXX.",
     "引用利未記 19:18「愛鄰舍如同自己」，希伯來文與希臘文完全一致。"),
    (40, 22, 44, 19, 110, 1, 109, 1, "LXX", "Jesus", "耶穌", "Christology",
     "Most quoted OT verse in the NT; LXX renders both Yahweh and Adoni as 'Kyrios' ('The Lord said to my Lord').",
     "新約引用最頻繁的舊約經文；七十士譯本皆譯作 Kyrios（「主對我主說」）。"),
    (40, 26, 31, 38, 13, 7, 13, 7, "MT+LXX", "Jesus", "耶穌", "Passion",
     "Adapts Zech 13:7 imperative ('Strike the shepherd') to first-person future ('I will strike the shepherd').",
     "改寫亞 13:7 為第一人稱未來式「我要擊打牧人，羊群就分散」。"),
    (40, 27, 46, 19, 22, 1, 21, 2, "MT", "Jesus", "耶穌", "Passion",
     "Jesus cries out Ps 22:1 in Aramaic/Hebrew ('Eli, Eli, lema sabachthani?'), translated into Greek.",
     "耶穌在十架上以亞蘭／希伯來語呼喊詩篇 22:1，馬太與馬可保留原音並附翻譯。"),
    (41, 1, 2, 39, 3, 1, 3, 1, "Paraphrase/Composite", "Mark (Narrator)", "馬可（敘述者）", "Forerunner",
     "Combines Exod 23:20 + Mal 3:1 + Isa 40:3 under Isaiah's name as the chief prophetic voice.",
     "融合出 23:20、瑪 3:1 與賽 40:3，以大先知以賽亞統稱。"),
    (42, 4, 18, 23, 61, 1, 61, 1, "LXX", "Jesus", "耶穌", "Jubilee Mission",
     "LXX Isa 61:1 reads 'recovery of sight to the blind' (MT: 'opening of prison to bound'), plus Luke weaves in Isa 58:6.",
     "七十士譯本賽 61:1 作「叫瞎眼的得看見」（馬所拉本作「被囚的出監牢」），並融合賽 58:6。"),
    (43, 1, 23, 23, 40, 3, 40, 3, "LXX", "John the Baptist", "施洗約翰", "Forerunner",
     "John condenses Isa 40:3 to 'Make straight the way of the Lord.'",
     "施洗約翰精簡引用賽 40:3「修直主的道路」。"),
    (43, 2, 17, 19, 69, 9, 68, 10, "LXX", "Disciples / John", "門徒／約翰", "Temple",
     "Quotes Ps 69:9 (LXX 68:10) shifting tense to future ('Zeal for your house will consume me').",
     "引用詩 69:9（LXX 68:10）並改為未來式「我為你殿心裡焦急，必如同火燒」。"),
    (43, 6, 31, 19, 78, 24, 77, 24, "MT+LXX", "Galilean Crowd", "加利利眾人", "Bread of Life",
     "Quotes Ps 78:24 ('He gave them bread from heaven to eat'), setting up Jesus's 'I AM the Bread of Life.'",
     "引用詩 78:24「他從天上賜下糧來給他們吃」，引出耶穌「我是生命的糧」宣告。"),
    (43, 6, 45, 23, 54, 13, 54, 13, "MT+LXX", "Jesus", "耶穌", "New Covenant",
     "Quotes Isa 54:13 ('And they will all be taught by God').",
     "引用賽 54:13「他們都要蒙神的教訓」。"),
    (43, 10, 34, 19, 82, 6, 81, 6, "MT+LXX", "Jesus", "耶穌", "Christology",
     "Quotes Ps 82:6 ('I said, You are gods') verbatim from both MT and LXX.",
     "直引詩 82:6「我曾說：你們是神」，希伯來文與希臘文完全一致。"),
    (43, 12, 38, 23, 53, 1, 53, 1, "LXX", "John (Narrator)", "約翰（敘述者）", "Unbelief",
     "Quotes Isa 53:1 verbatim from LXX, which adds vocative 'Lord' ('Lord, who has believed our report?').",
     "直引七十士譯本賽 53:1，開頭加上呼格「主啊，我們所傳的有誰信呢？」。"),
    (43, 12, 40, 23, 6, 10, 6, 10, "MT", "John (Narrator)", "約翰（敘述者）", "Unbelief",
     "Closer to MT's active divine hardening ('He has blinded their eyes and hardened their heart') than LXX.",
     "較貼近馬所拉文本的主動語態（「他叫他們瞎了眼、硬了心」）。"),
    (43, 13, 18, 19, 41, 9, 40, 10, "MT", "Jesus", "耶穌", "Betrayal",
     "Closer to MT ('lifted up his heel against me') than LXX's 'magnified treachery against me.'",
     "較貼近馬所拉文本「用腳踢我」，七十士譯本則意譯為「大大施詭計」。"),
    (43, 19, 24, 19, 22, 18, 21, 19, "LXX", "John (Narrator)", "約翰（敘述者）", "Passion",
     "Quotes Ps 22:18 (LXX 21:19) verbatim from LXX ('They divided my garments among them, and for my clothing they cast lots').",
     "直引七十士譯本詩 22:18（LXX 21:19）「他們分了我的外衣，為我的裡衣拈鬮」。"),
    (43, 19, 36, 2, 12, 46, 12, 46, "MT+LXX", "John (Narrator)", "約翰（敘述者）", "Passover Lamb",
     "Combines Passover lamb regulation (Exod 12:46 / Num 9:12) with Ps 34:20 ('Not one of his bones will be broken').",
     "融合逾越節羔羊條例（出 12:46）與詩 34:20「他的骨頭一根也不可折斷」。"),
    (43, 19, 37, 38, 12, 10, 12, 10, "MT", "John (Narrator)", "約翰（敘述者）", "Passion",
     "Follows MT 'whom they have pierced' (daqaru); LXX reads 'whom they insulted/mocked' (katōrchēsanto).",
     "採用馬所拉文本「他們所扎的人」，七十士譯本則作「他們所戲弄的人」。"),

    # Acts
    (44, 1, 20, 19, 69, 25, 68, 26, "LXX", "Peter", "彼得", "Apostleship",
     "Combines Ps 69:25 (LXX 68:26) & Ps 109:8 (LXX 108:8, 'Let another take his office' / episkopēn).",
     "結合詩 69:25 與詩 109:8（「願別人得他的職分」），引自七十士譯本。"),
    (44, 2, 17, 29, 2, 28, 3, 1, "LXX", "Peter (Pentecost)", "彼得（五旬節）", "Holy Spirit",
     "Quotes Joel 2:28–32 (LXX 3:1–5), changing 'afterward' to 'in the last days' to declare the messianic era begun.",
     "引用七十士譯本約珥書 2:28–32（LXX 3:1–5），將「以後」改為「在末後的日子」。"),
    (44, 2, 25, 19, 16, 8, 15, 8, "LXX", "Peter (Pentecost)", "彼得（五旬節）", "Resurrection",
     "LXX Ps 15:10 reads 'see corruption/decay' (diaphthoran, from Heb shahat 'pit/decay'), crucial to Peter's resurrection proof.",
     "七十士譯本將希伯來文 shahat（坑／朽壞）譯作「見朽壞」（diaphthoran），成為彼得論證復活的關鍵。"),
    (44, 3, 22, 5, 18, 15, 18, 15, "LXX", "Peter", "彼得", "Christology",
     "Quotes Deut 18:15–19 ('a prophet like me') combined with Lev 23:29 on listening to the Messiah.",
     "引用七十士譯本申 18:15–19「興起一位先知像我」，結合利 23:29。"),
    (44, 4, 25, 19, 2, 1, 2, 1, "LXX", "Jerusalem Church", "耶路撒冷教會", "Kingdom",
     "Quotes Ps 2:1–2 verbatim from LXX in corporate prayer after Peter and John's release.",
     "初期教會同心禱告時直引七十士譯本詩篇 2:1–2。"),
    (44, 7, 14, 1, 46, 27, 46, 27, "LXX", "Stephen", "司提反", "History",
     "Stephen cites '75 people' in Jacob's family — matching LXX Gen 46:27 & Exod 1:5 (and 4QExod-a), whereas MT reads '70.'",
     "司提反稱雅各全家共「七十五人」，正合七十士譯本創 46:27（馬所拉本作「七十人」）。"),
    (44, 7, 42, 30, 5, 25, 5, 25, "LXX", "Stephen", "司提反", "Idolatry",
     "LXX Amos 5:26 reads 'star of your god Rephan' (MT: 'Kiyyun') and Stephen updates 'beyond Damascus' to 'beyond Babylon.'",
     "採用七十士譯本摩 5:26「理番神的星」（馬所拉本作「基雲」），並將「大馬士革以外」改為「巴比倫以外」。"),
    (44, 8, 32, 23, 53, 7, 53, 7, "LXX", "Ethiopian Eunuch / Luke", "衣索匹亞太監", "Atonement",
     "The Ethiopian official is literally reading the Greek Septuagint of Isaiah 53:7–8 on the Gaza road!",
     "衣索匹亞太監在迦薩路上所誦讀的正是七十士譯本以賽亞書 53:7–8。"),
    (44, 13, 33, 19, 2, 7, 2, 7, "MT+LXX", "Paul (Pisidian Antioch)", "保羅（彼西底安提阿）", "Resurrection",
     "Quotes Ps 2:7 ('You are my Son; today I have begotten you') verbatim across MT and LXX.",
     "直引詩 2:7「你是我的兒子，我今日生你」，希伯來文與希臘文完全一致。"),
    (44, 13, 34, 23, 55, 3, 55, 3, "LXX", "Paul (Pisidian Antioch)", "保羅（彼西底安提阿）", "Davidic Covenant",
     "Quotes LXX Isa 55:3 ('the holy and sure blessings of David'), linking directly to Ps 16:10's 'Holy One.'",
     "引用七十士譯本賽 55:3「大衛那聖潔、可靠的恩典」，藉「聖潔」一詞連結詩 16:10。"),
    (44, 13, 41, 35, 1, 5, 1, 5, "LXX", "Paul (Pisidian Antioch)", "保羅（彼西底安提阿）", "Warning",
     "LXX reads 'Look, you scoffers' (kataphronētai, reading Heb bogedim) vs. MT 'Look among the nations' (bagoyim).",
     "七十士譯本作「輕慢的人哪，你們要觀看」，馬所拉本作「你們要向列國中觀看」。"),
    (44, 15, 16, 30, 9, 11, 9, 11, "LXX", "James (Jerusalem Council)", "雅各（耶路撒冷大會）", "Gentile Inclusion",
     "Pivotal LXX divergence: MT Amos 9:12 reads 'possess the remnant of Edom'; LXX reads 'the remnant of mankind (adam) may seek the Lord'!",
     "關鍵七十士譯本差異：馬所拉本作「得以東所餘剩的」，七十士譯本作「其餘的人類尋求主」，奠定接納外邦人依據！"),
    (44, 28, 26, 23, 6, 9, 6, 9, "LXX", "Paul (in Rome)", "保羅（羅馬）", "Mission",
     "Acts closes quoting LXX Isa 6:9–10 verbatim as the gospel turns decisively to the Gentiles.",
     "使徒行傳結尾直引七十士譯本賽 6:9–10，宣告救恩已傳給外邦人。"),

    # Romans
    (45, 1, 17, 35, 2, 4, 2, 4, "MT+LXX", "Paul", "保羅", "Justification",
     "MT: 'by his faithfulness'; LXX: 'by my faithfulness'; Paul omits the pronoun ('The righteous shall live by faith').",
     "馬所拉本作「因他的信實」，七十士譯本作「因我的信實」，保羅精鍊為「義人必因信得生」。"),
    (45, 2, 24, 23, 52, 5, 52, 5, "LXX", "Paul", "保羅", "Witness",
     "LXX Isa 52:5 adds 'because of you' and 'among the nations' ('God's name is blasphemed among the Gentiles because of you').",
     "七十士譯本賽 52:5 加上「因你們的緣故」與「在外邦人中」，保羅精準引用。"),
    (45, 3, 4, 19, 51, 4, 50, 6, "LXX", "Paul", "保羅", "God's Righteousness",
     "MT: 'clear when you judge'; LXX: 'prevail when you are judged' (en tō krinesthai se), quoted verbatim by Paul.",
     "馬所拉本作「你審判的時候顯為清正」，七十士譯本作「被人議論的時候可以得勝」，保羅直引之。"),
    (45, 3, 10, 19, 14, 1, 13, 1, "LXX", "Paul", "保羅", "Universal Sin",
     "Paul's famous catena (Rom 3:10–18) matches the exact combined block found in LXX Ps 13:3 (linking Ps 5, 10, 14, 36, 140 & Isa 59).",
     "保羅羅 3:10–18 串珠經文與七十士譯本詩 13:3 所收錄的增補段落完全吻合。"),
    (45, 4, 3, 1, 15, 6, 15, 6, "LXX", "Paul", "保羅", "Justification",
     "MT uses active ('He credited it to him'); LXX uses passive ('it was credited to him as righteousness'), followed by Paul & James.",
     "馬所拉本作主動語態，七十士譯本作被動語態「這就算為他的義」，保羅與雅各皆沿用。"),
    (45, 4, 7, 19, 32, 1, 31, 1, "LXX", "Paul", "保羅", "Forgiveness",
     "Quotes Ps 32:1–2 (LXX 31:1–2) verbatim from LXX on the blessedness of forgiven sin.",
     "直引七十士譯本詩 32:1–2（LXX 31:1–2）論罪得赦免之福。"),
    (45, 8, 36, 19, 44, 22, 43, 23, "LXX", "Paul", "保羅", "Suffering",
     "Quotes Ps 44:22 (LXX 43:23) verbatim from LXX ('For your sake we are being killed all day long').",
     "直引七十士譯本詩 44:22（LXX 43:23）「我們為你的緣故終日被殺」。"),
    (45, 9, 15, 2, 33, 19, 33, 19, "LXX", "Paul", "保羅", "Sovereign Mercy",
     "Quotes Exod 33:19 verbatim from LXX ('I will have mercy on whom I have mercy').",
     "直引七十士譯本出 33:19「我要憐憫誰就憐憫誰」。"),
    (45, 9, 25, 28, 2, 23, 2, 25, "LXX", "Paul", "保羅", "Gentile Inclusion",
     "Applies Hosea 2:23 & 1:10 to the calling of Gentiles ('Those who were not my people I will call my people').",
     "引用何 2:23 與 1:10，闡明神呼召外邦人成為祂的子民。"),
    (45, 9, 27, 23, 10, 22, 10, 22, "LXX", "Paul", "保羅", "Remnant",
     "Follows LXX Isa 10:22 ('only a remnant will be saved', sōthēsetai; MT: 'will return', yashuv).",
     "跟隨七十士譯本賽 10:22「剩下的餘民必得救」（馬所拉本作「歸回」）。"),
    (45, 9, 33, 23, 28, 16, 28, 16, "Paraphrase/Composite", "Paul", "保羅", "Christology",
     "Weaves Isa 8:14 ('stone of stumbling') into Isa 28:16 ('precious cornerstone; whoever believes will not be put to shame', LXX).",
     "將賽 8:14「絆腳石」織入七十士譯本賽 28:16「信靠他的人必不至於羞愧」。"),
    (45, 10, 13, 29, 2, 32, 3, 5, "LXX", "Paul", "保羅", "Salvation",
     "Applies Joel's 'whoever calls on the name of the LORD (Yahweh)' directly to the risen Lord Jesus.",
     "將約珥書「凡求告上主（耶和華）名的必得救」直接應用於復活主耶穌。"),
    (45, 10, 15, 23, 52, 7, 52, 7, "MT", "Paul", "保羅", "Mission",
     "Closer to MT's concise 'How beautiful are the feet of those who bring good news!' than LXX's longer rendering.",
     "較貼近馬所拉文本精簡有力的「報福音傳喜信的人，他們的腳蹤何等佳美」。"),
    (45, 10, 18, 19, 19, 4, 18, 5, "LXX", "Paul", "保羅", "Mission",
     "MT reads 'their measuring line' (qavvam); LXX reads 'their voice' (phthongos), quoted verbatim by Paul.",
     "馬所拉本作「他們的準繩」，七十士譯本作「他們的聲音」，保羅直引之。"),
    (45, 11, 8, 5, 29, 4, 29, 3, "Paraphrase/Composite", "Paul", "保羅", "Israel",
     "Combines Deut 29:4 with Isa 29:10 ('spirit of stupor, eyes that would not see').",
     "結合申 29:4 與賽 29:10 論神任憑剛硬之靈。"),
    (45, 11, 26, 23, 59, 20, 59, 20, "LXX", "Paul", "保羅", "Israel's Restoration",
     "MT: 'to Zion'; LXX: 'for Zion's sake'; Paul blends with Ps 14:7 ('from Zion') and Isa 27:9.",
     "結合七十士譯本賽 59:20–21 與賽 27:9，宣告「救主必從錫安出來」。"),
    (45, 12, 19, 5, 32, 35, 32, 35, "MT", "Paul", "保羅", "Ethics",
     "Closer to MT/Targum 'Vengeance is mine, I will repay' (LXX reads 'in the day of vengeance I will repay').",
     "較接近馬所拉文本與他爾根「伸冤在我，我必報應」（七十士譯本作「在報仇的日子」）。"),
    (45, 12, 20, 20, 25, 21, 25, 21, "LXX", "Paul", "保羅", "Ethics",
     "Quotes Prov 25:21–22 verbatim from LXX ('If your enemy is hungry, feed him... heap burning coals').",
     "直引七十士譯本箴 25:21–22「你的仇敵若餓了，就給他吃」。"),
    (45, 14, 11, 23, 45, 23, 45, 23, "LXX", "Paul", "保羅", "Lordship",
     "Quotes LXX Isa 45:23 ('every knee shall bow, every tongue confess to God'), echoed also in Phil 2:10–11.",
     "引用七十士譯本賽 45:23「萬膝必向我跪拜，萬口必承認神」，並呼應腓 2:10–11。"),
    (45, 15, 12, 23, 11, 10, 11, 10, "LXX", "Paul", "保羅", "Gentile Hope",
     "MT: 'stand as a signal for the peoples'; LXX: 'arise to rule the Gentiles; in him shall the Gentiles hope' — quoted verbatim by Paul!",
     "馬所拉本作「立作萬民的大旗」，七十士譯本作「興起治理外邦，外邦人要仰望他」，保羅直引之。"),

    # 1–2 Corinthians, Galatians, Ephesians
    (46, 1, 19, 23, 29, 14, 29, 14, "LXX", "Paul", "保羅", "Wisdom of Cross",
     "Quotes LXX Isa 29:14, substituting 'thwart' (athetēsō) for LXX 'hide' (krypsō).",
     "引用七十士譯本賽 29:14「我要滅絕智慧人的智慧，廢棄聰明人的聰明」。"),
    (46, 2, 16, 23, 40, 13, 40, 13, "LXX", "Paul", "保羅", "Spirit & Mind",
     "MT: 'measured the Spirit (ruach) of the LORD'; LXX: 'known the mind (noun) of the Lord' — enabling Paul's 'we have the mind of Christ.'",
     "馬所拉本作「測度上主的靈」，七十士譯本作「知道主的心意（nous）」，引出「我們有基督的心」。"),
    (46, 15, 45, 1, 2, 7, 2, 7, "LXX", "Paul", "保羅", "Resurrection",
     "Quotes LXX Gen 2:7 adding 'first' and 'Adam' to contrast the first Adam with the life-giving Last Adam.",
     "引用七十士譯本創 2:7，對比「首先的人亞當」與「末後的亞當」。"),
    (46, 15, 54, 23, 25, 8, 25, 8, "MT", "Paul", "保羅", "Resurrection",
     "Combines MT Isa 25:8 ('Death is swallowed up in victory', matching Theodotion/MT lanetsach) with LXX Hos 13:14.",
     "結合馬所拉文本賽 25:8「死亡被得勝吞滅」與七十士譯本何 13:14。"),
    (47, 4, 13, 19, 116, 10, 115, 1, "LXX", "Paul", "保羅", "Faith",
     "Quotes LXX Ps 115:1 ('I believed, therefore I spoke') verbatim.",
     "直引七十士譯本詩 116:10（LXX 115:1）「我因信，所以如此說話」。"),
    (47, 6, 2, 23, 49, 8, 49, 8, "LXX", "Paul", "保羅", "Salvation Now",
     "Quotes LXX Isa 49:8 verbatim ('In a favorable time I listened to you, and in a day of salvation I helped you').",
     "直引七十士譯本賽 49:8「在悅納的時候，我應允了你；在拯救的日子，我搭救了你」。"),
    (48, 3, 8, 1, 12, 3, 12, 3, "LXX", "Paul", "保羅", "Abrahamic Covenant",
     "Combines Gen 12:3 & 18:18 ('In you shall all the nations be blessed') following LXX passive.",
     "結合創 12:3 與 18:18，依七十士譯本被動語態宣告「萬國都必因你得福」。"),
    (48, 3, 10, 5, 27, 26, 27, 26, "LXX", "Paul", "保羅", "Law & Faith",
     "LXX Deut 27:26 explicitly includes 'every' and 'all things' ('Cursed is everyone who does not abide by all things written').",
     "七十士譯本申 27:26 明確包含「凡」與「一切」，強化保羅論守全律法之難。"),
    (48, 3, 13, 5, 21, 23, 21, 23, "LXX", "Paul", "保羅", "Atonement",
     "Quotes Deut 21:23 ('Cursed is everyone who is hanged on a tree') omitting 'by God' out of reverence.",
     "引用申 21:23「凡掛在木頭上都是被咒詛的」，闡明基督代受律法咒詛。"),
    (49, 4, 8, 19, 68, 18, 67, 19, "Paraphrase/Composite", "Paul", "保羅", "Spiritual Gifts",
     "MT/LXX read 'received gifts among humanity'; Paul (like Targum Psalms) reads 'gave gifts to humanity' to depict the ascended Christ.",
     "希伯來文與七十士譯本作「領受供物」，保羅如他爾根詩篇作「將恩賜賞給人」，描繪升天基督。"),
    (49, 4, 26, 19, 4, 4, 4, 5, "LXX", "Paul", "保羅", "Ethics",
     "MT: 'tremble (rigzu) and do not sin'; LXX: 'be angry (orgizesthe) and do not sin' — quoted verbatim by Paul!",
     "馬所拉本作「應當畏懼，不可犯罪」，七十士譯本作「生氣卻不要犯罪」，保羅直引之。"),

    # Hebrews (heavily LXX-anchored!)
    (58, 1, 6, 5, 32, 43, 32, 43, "LXX", "Author of Hebrews", "希伯來書作者", "Christology",
     "Quotes the famous LXX/4QDeutq expansion of Deut 32:43 ('Let all God's angels worship him'), absent from MT!",
     "引用七十士譯本與死海古卷申 32:43 獨有之句「神的使者都要拜他」（馬所拉文本無此句）！"),
    (58, 1, 7, 19, 104, 4, 103, 4, "LXX", "Author of Hebrews", "希伯來書作者", "Angels vs. Son",
     "LXX Ps 103:4 renders 'makes his angels winds and his ministers a flame of fire', contrasting transient angels with the eternal Son.",
     "直引七十士譯本詩 104:4（LXX 103:4）「以風為使者，以火焰為僕役」。"),
    (58, 1, 8, 19, 45, 6, 44, 7, "LXX", "Author of Hebrews", "希伯來書作者", "Deity of Christ",
     "Quotes Ps 45:6–7 (LXX 44:7–8) verbatim addressing the Son directly: 'Your throne, O God, is forever and ever.'",
     "直引詩 45:6–7（LXX 44:7–8）直接稱呼聖子：「神啊，你的寶座是永永遠遠的。」"),
    (58, 1, 10, 19, 102, 25, 101, 26, "LXX", "Author of Hebrews", "希伯來書作者", "Creator Son",
     "LXX Ps 101:26 adds 'Lord' ('You, Lord, laid the foundation of the earth'), which Hebrews applies directly to Christ.",
     "七十士譯本加上「主啊」，希伯來書直接將創世之主的頌歌歸於基督。"),
    (58, 2, 6, 19, 8, 4, 8, 5, "LXX", "Author of Hebrews", "希伯來書作者", "Incarnation",
     "MT: 'a little lower than God (elohim)'; LXX: 'for a little while lower than the angels (angelous)', key to Hebrews 2!",
     "馬所拉本作「比神微小一點」，七十士譯本作「暫時比天使微小一點」，成為希伯來書二章神學關鍵！"),
    (58, 2, 12, 19, 22, 22, 21, 23, "LXX", "Author of Hebrews", "希伯來書作者", "Brotherhood",
     "Quotes LXX Ps 21:23 ('I will tell of your name to my brothers; in the midst of the congregation I will sing your praise').",
     "直引七十士譯本詩 22:22（LXX 21:23），宣告基督不以稱信徒為弟兄為恥。"),
    (58, 3, 7, 19, 95, 7, 94, 7, "LXX", "Author of Hebrews", "希伯來書作者", "Sabbath Rest",
     "LXX Ps 94:8 translates place names Meribah & Massah as 'the rebellion' and 'the day of testing,' shaping Heb 3–4.",
     "七十士譯本將米利巴、瑪撒譯為「惹他發怒」與「試探的日子」，構成希伯來書 3–4 章講道骨幹。"),
    (58, 5, 6, 19, 110, 4, 109, 4, "LXX", "Author of Hebrews", "希伯來書作者", "Priesthood",
     "Quotes Ps 110:4 ('You are a priest forever, after the order of Melchizedek') verbatim from LXX.",
     "直引七十士譯本詩 110:4「你是照著麥基洗德的等次永遠為祭司」。"),
    (58, 8, 8, 24, 31, 31, 38, 31, "LXX", "Author of Hebrews", "希伯來書作者", "New Covenant",
     "Longest OT quotation in the NT (Jer 31:31–34 / LXX 38:31–34); LXX reads 'I showed no concern for them' vs. MT 'though I was their husband.'",
     "新約最長的舊約引文；七十士譯本作「我就不理他們」（馬所拉本作「我雖作他們的丈夫」）。"),
    (58, 10, 5, 19, 40, 6, 39, 7, "LXX", "Author of Hebrews", "希伯來書作者", "Incarnation & Atonement",
     "Famous LXX reading: MT Ps 40:6 has 'ears you have dug for me'; LXX renders 'a body you have prepared for me' (sōma katērtisō moi)!",
     "著名七十士譯本讀法：馬所拉本作「你開通了我的耳朵」，七十士譯本作「你曾給我預備了身體」！"),
    (58, 10, 37, 35, 2, 3, 2, 3, "LXX", "Author of Hebrews", "希伯來書作者", "Endurance",
     "LXX personalizes Hab 2:3–4 ('the coming one will come') and reads 'if he shrinks back, my soul has no pleasure in him.'",
     "七十士譯本將哈 2:3–4 位格化為「那要來的就來」，並加上「他若退後，我心裡就不喜歡他」。"),
    (58, 11, 21, 1, 47, 31, 47, 31, "LXX", "Author of Hebrews", "希伯來書作者", "Faith",
     "Unpointed Hebrew 'mth' can be vocalized 'mittah' (bed, MT) or 'matteh' (staff, LXX) — Hebrews follows LXX 'leaning on the top of his staff.'",
     "無母音希伯來字 mth 可讀作「床頭」（馬所拉本）或「杖頭」（七十士譯本），希伯來書採「扶著杖頭敬拜」。"),
    (58, 12, 5, 20, 3, 11, 3, 11, "LXX", "Author of Hebrews", "希伯來書作者", "Discipline",
     "LXX Prov 3:12 reads 'scourges (mastigoi) every son he receives' vs. MT 'as a father the son in whom he delights.'",
     "七十士譯本箴 3:12 作「又鞭打凡所收納的兒子」，希伯來書直引之。"),
    (58, 12, 26, 37, 2, 6, 2, 6, "LXX", "Author of Hebrews", "希伯來書作者", "Unshakable Kingdom",
     "Quotes LXX Hag 2:6 ('Yet once more I will shake not only the earth but also the heavens').",
     "引用七十士譯本哈該書 2:6「再一次我不單要震動地，還要震動天」。"),

    # James, 1 Peter, Revelation
    (59, 4, 6, 20, 3, 34, 3, 34, "LXX", "James (& 1 Pet 5:5)", "雅各（與彼前 5:5）", "Humility",
     "Quotes LXX Prov 3:34 ('God opposes the proud, but gives grace to the humble') verbatim; MT uses 'scoffers.'",
     "直引七十士譯本箴 3:34「神抵擋驕傲的人，賜恩給謙卑的人」（馬所拉本作「譏誚的人」）。"),
    (60, 1, 16, 3, 19, 2, 19, 2, "MT+LXX", "Peter", "彼得", "Holiness",
     "Quotes Lev 19:2 ('Be holy, for I am holy') matching both MT and LXX.",
     "引用利未記 19:2「你們要聖潔，因為我是聖潔的」，希伯來文與希臘文一致。"),
    (60, 1, 24, 23, 40, 6, 40, 6, "LXX", "Peter", "彼得", "Eternal Word",
     "Quotes LXX Isa 40:6–8 ('All flesh is like grass... the word of the Lord remains forever').",
     "引用七十士譯本賽 40:6–8「凡有血氣的盡都如草……惟有主的道是永存的」。"),
    (60, 2, 9, 2, 19, 6, 19, 6, "LXX", "Peter", "彼得", "Church Identity",
     "Quotes LXX Exod 19:6 ('royal priesthood, holy nation') woven with Isa 43:20–21.",
     "採用七十士譯本出 19:6「君尊的祭司、聖潔的國度」，並融合賽 43:20–21。"),
    (60, 2, 22, 23, 53, 9, 53, 9, "LXX", "Peter", "彼得", "Suffering Christ",
     "Quotes LXX Isa 53:9 ('He committed no sin, neither was deceit found in his mouth'; MT: 'done no violence').",
     "引用七十士譯本賽 53:9「他並沒有犯罪，口裡也沒有詭詐」（馬所拉本作「未行強暴」）。"),
    (60, 3, 10, 19, 34, 12, 33, 13, "LXX", "Peter", "彼得", "Righteous Living",
     "Quotes LXX Ps 33:13–17 ('Whoever desires to love life and see good days, let him keep his tongue from evil').",
     "直引七十士譯本詩 34:12–16（LXX 33:13–17）論管束舌頭與尋求和睦。"),
    (60, 4, 18, 20, 11, 31, 11, 31, "LXX", "Peter", "彼得", "Judgment",
     "MT: 'If the righteous is repaid on earth'; LXX: 'If the righteous is scarcely saved' — quoted verbatim by Peter!",
     "馬所拉本作「義人在世尚且受報」，七十士譯本作「若是義人僅僅得救」，彼得直引之！"),
    (66, 1, 7, 27, 7, 13, 7, 13, "Paraphrase/Composite", "John (Revelation)", "約翰（啟示錄）", "Second Coming",
     "Combines Dan 7:13 ('coming with the clouds') with MT Zech 12:10 ('those who pierced him' — matching MT, not LXX).",
     "結合但 7:13「駕雲降臨」與馬所拉文本亞 12:10「連刺他的人也要看見他」。"),
]


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    print("Loading 6 Bible databases (ABT EN/TC/SC + ABT-LXX EN/TC/SC)...")
    mt_en = load_bible("abt_en")
    mt_tc = load_bible("abt_tc")
    mt_sc = load_bible("abt_sc")
    lxx_en = load_bible("lxx_en", ot_only=True)
    lxx_tc = load_bible("lxx_tc", ot_only=True)
    lxx_sc = load_bible("lxx_sc", ot_only=True)

    # Part A: Full 39-book OT verse-by-verse comparison
    ot_keys = sorted(
        {k for k in mt_en if 1 <= k[0] <= 39} | {k for k in lxx_en if 1 <= k[0] <= 39}
    )
    ot_rows = []
    major_rows = []
    stats = collections.Counter()
    book_stats = collections.defaultdict(lambda: collections.Counter())

    for b, c, v in ot_keys:
        me = mt_en.get((b, c, v), "")
        le = lxx_en.get((b, c, v), "")
        if me and not le:
            cls = "mt_only"
            sim = 0.0
        elif le and not me:
            cls = "lxx_only"
            sim = 0.0
        else:
            sim = lexical_sim(me, le)
            if sim >= 0.75:
                cls = "close_match"
            elif sim >= 0.45:
                cls = "moderate_variation"
            else:
                cls = "major_divergence"
        stats[cls] += 1
        book_stats[b][cls] += 1
        row = {
            "book": b, "chapter": c, "verse": v,
            "ref_en": ref_str(b, c, v, "en"),
            "ref_tc": ref_str(b, c, v, "tc"),
            "ref_sc": ref_str(b, c, v, "sc"),
            "divergence_class": cls,
            "lexical_similarity": sim,
            "abt_mt_en": me,
            "abt_lxx_en": le,
            "abt_mt_tc": mt_tc.get((b, c, v), ""),
            "abt_lxx_tc": lxx_tc.get((b, c, v), ""),
            "abt_mt_sc": mt_sc.get((b, c, v), ""),
            "abt_lxx_sc": lxx_sc.get((b, c, v), ""),
        }
        ot_rows.append(row)
        if cls == "major_divergence":
            major_rows.append(row)

    write_tsv(OUT_DIR / "mt_lxx_ot_comparison.tsv", ot_rows)
    write_tsv(OUT_DIR / "mt_lxx_major_divergences.tsv", major_rows)

    # Part B: Curated NT Quotations of the OT aligned across MT, LXX, NT (EN/TC/SC)
    q_rows = []
    align_counts = collections.Counter()
    for idx, q in enumerate(NT_OT_QUOTES, 1):
        nb, nc, nv, ob, oc, ov, lc, lv, align, sp_en, sp_tc, cat, n_en, n_tc = q
        align_counts[align] += 1
        q_rows.append({
            "id": f"NTQ_{idx:03d}",
            "nt_book": nb, "nt_chapter": nc, "nt_verse": nv,
            "nt_ref_en": ref_str(nb, nc, nv, "en"),
            "nt_ref_tc": ref_str(nb, nc, nv, "tc"),
            "nt_ref_sc": ref_str(nb, nc, nv, "sc"),
            "ot_book": ob, "ot_chapter": oc, "ot_verse": ov,
            "ot_ref_en": ref_str(ob, oc, ov, "en"),
            "ot_ref_tc": ref_str(ob, oc, ov, "tc"),
            "ot_ref_sc": ref_str(ob, oc, ov, "sc"),
            "lxx_ref_en": ref_str(ob, lc, lv, "en"),
            "source_alignment": align,
            "speaker_en": sp_en,
            "speaker_tc": sp_tc,
            "speaker_sc": t2s(sp_tc),
            "category": cat,
            "nt_abt_en": mt_en.get((nb, nc, nv), ""),
            "ot_mt_abt_en": mt_en.get((ob, oc, ov), ""),
            "ot_lxx_abt_en": lxx_en.get((ob, lc, lv), ""),
            "nt_abt_tc": mt_tc.get((nb, nc, nv), ""),
            "ot_mt_abt_tc": mt_tc.get((ob, oc, ov), ""),
            "ot_lxx_abt_tc": lxx_tc.get((ob, lc, lv), ""),
            "nt_abt_sc": mt_sc.get((nb, nc, nv), ""),
            "ot_mt_abt_sc": mt_sc.get((ob, oc, ov), ""),
            "ot_lxx_abt_sc": lxx_sc.get((ob, lc, lv), ""),
            "note_en": n_en,
            "note_tc": n_tc,
            "note_sc": t2s(n_tc),
        })

    write_tsv(OUT_DIR / "nt_ot_quotations.tsv", q_rows)
    write_json(OUT_DIR / "nt_ot_quotations.json", q_rows)

    # README
    readme = [
        "# Dataset 1 — MT vs. LXX & NT Quotation Alignment (`ABT` & `ABT-LXX`)",
        "",
        "Trilingual (`EN` / `TC` / `SC`) verse-by-verse alignment between the Hebrew Masoretic Text (**`ABT`**) and the Greek Septuagint (**`ABT-LXX`**) across all 39 Old Testament books, paired with a curated **NT Quotations of the OT** dataset showing whether New Testament authors followed the **LXX**, the **MT**, both, or a composite paraphrase.",
        "",
        "## Summary Statistics",
        "",
        "| Metric | Count |",
        "|---|---:|",
        f"| Total OT verse slots aligned (`Books 1–39`) | **{len(ot_rows):,}** |",
        f"| Close lexical match (`similarity ≥ 0.75`) | {stats['close_match']:,} |",
        f"| Moderate variation (`0.45 ≤ similarity < 0.75`) | {stats['moderate_variation']:,} |",
        f"| Major divergence (`similarity < 0.45`, saved in `mt_lxx_major_divergences.tsv`) | {stats['major_divergence']:,} |",
        f"| MT-only versification/plus slots | {stats['mt_only']:,} |",
        f"| LXX-only versification/plus slots | {stats['lxx_only']:,} |",
        f"| Curated NT Quotations of the OT (`nt_ot_quotations.tsv` / `.json`) | **{len(q_rows)}** |",
        "",
        "### NT Quotation Source Alignment Breakdown",
        "",
        "| Source Alignment | Count |",
        "|---|---:|",
    ]
    for k, v in align_counts.most_common():
        readme.append(f"| `{k}` | {v} |")
    readme.extend([
        "",
        "## Files",
        "- `mt_lxx_ot_comparison.tsv` — Full 39-book OT alignment (`ABT` MT vs `ABT-LXX` in EN, TC, SC + similarity score)",
        "- `mt_lxx_major_divergences.tsv` — High-signal subset of verses with `lexical_similarity < 0.45`",
        "- `nt_ot_quotations.tsv` & `nt_ot_quotations.json` — Curated NT quotations aligned across `ABT (NT)`, `ABT (MT)`, and `ABT-LXX (LXX)` in EN, TC, SC with textual notes",
    ])
    (OUT_DIR / "README.md").write_text("\n".join(readme) + "\n", encoding="utf-8")

    print(f"Dataset 1 built: {len(ot_rows)} OT rows ({dict(stats)}) | {len(q_rows)} NT quotations ({dict(align_counts)})")


if __name__ == "__main__":
    main()
