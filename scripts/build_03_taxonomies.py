#!/usr/bin/env python3
"""
Dataset 3: Curated Biblical Taxonomies (All-in-One Study Tables, Trilingual EN/TC/SC)
  1. prayers.tsv & .json               (45 major prayers across OT & NT)
  2. miracles.tsv & .json              (60 major miracles across OT & NT + 34_Bible_Atlas links)
  3. parables.tsv & .json              (42 parables across OT & NT + 33_Infographics links)
  4. messianic_prophecies.tsv & .json  (44 OT prophecies -> NT fulfillments with MT + LXX + NT)
  5. divine_names_titles.tsv & .json   (46 Names & Titles of God and Christ)
  6. covenants_feasts_chiasms.tsv/.json(36 Covenants, Feasts, Sacrifices & Major Literary Chiasms)
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (
    ROOT_DIR, load_bible, ref_str, t2s, write_json, write_tsv,
)

OUT_DIR = ROOT_DIR / "03_biblical_taxonomies"

# 1. PRAYERS: (b, c, v, span_en, speaker_en, speaker_tc, genre, setting_en, setting_tc, petition_en, petition_tc, outcome_en, outcome_tc)
PRAYERS = [
    (1, 18, 23, "Gen 18:22–33", "Abraham", "亞伯拉罕", "Intercession", "Mamre overlooking Sodom", "幔利眺望所多瑪", "Pleads for righteous in Sodom (50 down to 10)", "為所多瑪義人代求（五十減至十人）", "God rescues Lot and his family", "神拯救羅得一家"),
    (1, 24, 12, "Gen 24:12–14", "Abraham's Servant", "亞伯拉罕的老僕人", "Guidance", "Well outside Nahor", "拿鶴城外水井旁", "Asks for a clear sign to find Isaac's wife", "求神賜明證尋見以撒之妻", "Rebekah immediately fulfills the sign", "利百加立刻應驗兆頭"),
    (1, 32, 9, "Gen 32:9–12", "Jacob", "雅各", "Deliverance", "Ford of Jabbok before meeting Esau", "雅博渡口見以掃前夕", "Pleads protection on basis of God's covenant promises", "憑聖約應許求救脫離以掃之手", "Esau runs to embrace Jacob in peace", "以掃跑來相擁和好"),
    (2, 15, 1, "Exod 15:1–18", "Moses & Israel", "摩西與以色列人", "Praise", "East shore of Red Sea", "紅海東岸", "Celebrates Yahweh's triumph over Pharaoh's chariots", "頌讚上主勝過法老軍兵", "Becomes Israel's foundational redemption hymn", "成為以色列救贖頌歌典範"),
    (2, 32, 11, "Exod 32:11–14", "Moses", "摩西", "Intercession", "Mount Sinai after Golden Calf", "西奈山金牛犢事件後", "Appeals to God's reputation and patriarchal oath", "以上主聖名與列祖之約為百姓代求", "The LORD relents from destroying Israel", "上主回心轉意不滅絕百姓"),
    (2, 33, 18, "Exod 33:12–18", "Moses", "摩西", "Intimacy", "Tent of Meeting", "會幕中", "Prays 'Show me your glory' and for God's presence", "祈求「求你顯出你的榮耀」與神同在", "Yahweh proclaims His compassionate Name (34:6–7)", "上主宣告慈愛信實的聖名（34:6–7）"),
    (4, 6, 24, "Num 6:24–26", "Aaron & Priests", "亞倫與祭司", "Blessing", "Tabernacle worship", "會幕敬拜", "Threefold benediction of protection, grace, and peace", "三重祝福：保護、施恩與賜平安", "Places Yahweh's name upon Israel", "將上主的名賜給以色列人"),
    (4, 14, 13, "Num 14:13–19", "Moses", "摩西", "Intercession", "Kadesh-barnea rebellion", "加低斯巴尼亞悖逆後", "Pleads pardon citing Exod 34:6–7 steadfast love", "引出 34:6–7 慈愛赦罪之名代求", "God pardons the nation though first generation waits", "神赦免全族存留聖約"),
    (6, 10, 12, "Josh 10:12–14", "Joshua", "約書亞", "Deliverance", "Valley of Aijalon", "亞雅崙谷戰場", "Prays for sun and moon to stand still", "祈求日月停住以克敵制勝", "The LORD listens to a human voice; victory won", "上主聽人禱告，以色列大勝"),
    (7, 16, 28, "Judg 16:28–30", "Samson", "參孫", "Strength", "Temple of Dagon in Gaza", "迦薩大袞廟", "Asks strength 'just this once' to vindicate Israel", "求神「只這一次」賜下力量", "Pillar collapses; Samson defeats more in death", "廟柱倒塌，死時勝敵過於生前"),
    (9, 1, 10, "1 Sam 1:10–11", "Hannah", "哈拿", "Petition", "Tabernacle at Shiloh", "示羅會幕", "Weeps silently for a son, vowing him to the LORD", "痛哭祈求賜子，願終身歸與上主", "Samuel is born; Hannah sings Magnificat prototype", "撒母耳出生，哈拿唱感恩頌歌"),
    (10, 7, 18, "2 Sam 7:18–29", "David", "大衛", "Thanksgiving", "Jerusalem before the Ark", "耶路撒冷約櫃前", "Humble awe & thanksgiving for eternal Davidic Covenant", "謙卑感謝上主賜下永遠大衛之約", "Anchors Israel's messianic royal hope", "奠定彌賽亞永遠王權的盼望"),
    (11, 3, 9, "1 Kgs 3:6–9", "Solomon", "所羅門", "Wisdom", "Gibeon high place", "基遍邱壇", "Asks for a 'listening heart' to govern justly", "祈求「善於傾聽的心」公義治國", "God grants unmatched wisdom plus wealth & honor", "神賜超凡智慧並加賜富足尊榮"),
    (11, 8, 22, "1 Kgs 8:22–53", "Solomon", "所羅門", "Dedication", "First Temple dedication", "奉獻第一聖殿", "Seven petitions for forgiveness, foreigners, and exiles", "七重祈求涵蓋赦罪、外邦人與被擄歸回", "Glory cloud fills the Temple", "上主榮光充滿聖殿"),
    (11, 18, 36, "1 Kgs 18:36–37", "Elijah", "以利亞", "Vindication", "Mount Carmel altar", "迦密山祭壇", "Prays God answer by fire to turn Israel's hearts back", "求神降火顯明獨一真神使民回轉", "Fire consumes soaked sacrifice; people cry 'The LORD is God!'", "天降烈火焚盡祭物，眾民歸向耶和華"),
    (12, 19, 15, "2 Kgs 19:15–19", "Hezekiah", "希西家", "Deliverance", "Temple during Sennacherib's siege", "亞述圍攻耶路撒冷時", "Spreads Sennacherib's letter before God asking rescue", "在殿中展開亞述恐嚇信求神拯救", "Angel strikes 185,000 Assyrian troops overnight", "上主使者一夜擊殺亞述大軍十八萬五千"),
    (13, 4, 10, "1 Chr 4:10", "Jabez", "雅比斯", "Blessing", "Judah genealogy", "猶大家譜中", "Asks blessing, enlarged border, God's hand & protection", "祈求賜福、擴張境界、神手同在免遭患難", "God grants what he asked", "神就應允他所求的"),
    (13, 29, 10, "1 Chr 29:10–19", "David", "大衛", "Doxology", "Temple offering assembly", "建殿奉獻大會", "Praises God as source of all wealth & prays for Solomon", "頌讚萬物皆從神而來，為所羅門求全心順服", "Assembly rejoices with wholehearted generosity", "全會眾歡喜敬拜並立所羅門為王"),
    (14, 20, 6, "2 Chr 20:5–12", "Jehoshaphat", "約沙法", "Deliverance", "Temple court under Moab/Ammon threat", "摩押亞捫聯軍壓境", "'We do not know what to do, but our eyes are on You'", "「我們不知怎樣行，但我們的眼目單仰望你」", "God ambushes invaders; Judah praises in Beracah", "神使敵軍自相擊殺，猶大於比拉迦谷稱謝"),
    (15, 9, 6, "Ezra 9:5–15", "Ezra", "以斯拉", "Confession", "Post-exilic Jerusalem Temple", "歸回後的耶路撒冷聖殿", "Confesses communal sin of covenant intermarriage", "為群體背約通婚認罪痛哭", "People weep and renew covenant fidelity", "眾民痛哭悔改並更新聖約"),
    (16, 1, 5, "Neh 1:4–11", "Nehemiah", "尼希米", "Intercession", "Susa royal palace", "波斯書珊王宮", "Weeps, fasts, confesses & asks favor before the king", "禁食認罪，求神在王面前賜憐憫", "Artaxerxes commissions Nehemiah to rebuild walls", "亞達薛西王准奏並差遣重建城牆"),
    (16, 9, 5, "Neh 9:5–38", "Levites & Israel", "利未人與眾民", "Confession", "Jerusalem covenant assembly", "耶路撒冷簽約大會", "Sweeping review of Creation, Exodus, Exile & God's mercy", "長篇回顧創造、出埃及、被擄與神百般憐憫", "Sealed written covenant of renewal", "眾民簽名蓋印立約遵行律法"),
    (18, 42, 2, "Job 42:1–6", "Job", "約伯", "Repentance", "After God's whirlwind speeches", "神在旋風中顯現之後", "Confesses awe: 'Now my eye sees You' & prays for friends", "敬畏悔改「現今親眼看見你」，並為三友代禱", "God restores Job's fortunes twofold", "上主使約伯從苦境轉回並加倍賞賜"),
    (19, 23, 1, "Ps 23:1–6", "David", "大衛", "Trust", "Psalter Book I", "詩篇卷一", "Confident rest in the Shepherd through dark valleys", "深信好牧人在死蔭幽谷中的引領與供應", "Beloved prayer of comfort across millennia", "歷代信徒最深切的安慰之禱"),
    (19, 51, 1, "Ps 51:1–19", "David", "大衛", "Confession", "After Nathan's confrontation", "先知拿單指責之後", "Pleads for mercy, clean heart, and steadfast spirit", "懇求塗抹過犯、造清潔的心與正直的靈", "Model prayer of authentic repentance", "成為聖經真誠悔改禱告的典範"),
    (19, 90, 1, "Ps 90:1–17", "Moses", "摩西", "Wisdom", "Wilderness pilgrimage", "曠野飄流時期", "Asks God to teach numbering days & establish their work", "求神指教數算日子，堅立人手所做的工", "Anchors mortal life in the eternal God", "將短暫人生錨定於永恆之神"),
    (24, 32, 17, "Jer 32:16–25", "Jeremiah", "耶利米", "Trust", "Imprisoned during siege after buying field", "圍城囚禁買地之後", "'Nothing is too hard for You' — trusting future return", "宣告「在你沒有難成的事」，信靠將來歸回", "God promises the everlasting covenant (32:40)", "神應許賜下永恆之約（32:40）"),
    (27, 9, 4, "Dan 9:3–19", "Daniel", "但以理", "Intercession", "Babylon reading Jeremiah's 70 years", "巴比倫研讀耶利米七十年預言", "Fasts in sackcloth confessing Israel's sins for Zion", "披麻禁食代表全族認罪，求神光照荒涼聖所", "Gabriel delivers the Seventy Weeks prophecy", "加百列顯現啟示七十個七彌賽亞預言"),
    (32, 2, 2, "Jonah 2:1–9", "Jonah", "約拿", "Thanksgiving", "Inside the great fish", "大魚腹中", "Cries from the deep: 'Salvation belongs to the LORD!'", "從深淵呼求並宣告「救恩出於耶和華」", "Fish vomits Jonah onto dry land", "大魚將約拿吐在旱地上"),
    (35, 3, 2, "Hab 3:1–19", "Habakkuk", "哈巴谷", "Praise", "Eve of Babylonian invasion", "巴比倫入侵前夕", "'In wrath remember mercy' — rejoicing though fields fail", "「在發怒時以憐憫為念」，無花果樹不發旺仍喜樂", "Faith triumphs over fear and scarcity", "信心勝過恐懼與匱乏"),
    (40, 6, 9, "Matt 6:9–13", "Jesus (Model Prayer)", "耶穌（主禱文）", "Model Prayer", "Sermon on the Mount", "登山寶訓", "Six petitions: Father's name/kingdom/will + bread/pardon/deliverance", "六大祈求：尊名、國降、旨成，與日糧、赦罪、救脫兇惡", "Universal pattern of Christian prayer", "普世基督徒禱告的最高準則"),
    (40, 11, 25, "Matt 11:25–26", "Jesus", "耶穌", "Thanksgiving", "Galilean ministry", "加利利傳道期間", "Thanks Father for revealing truth to little children", "感謝天父將真理向嬰孩顯明", "Invites the weary: 'Come to Me and I will give you rest'", "發出「凡勞苦擔重擔的可以到我這裡來」邀請"),
    (40, 26, 39, "Matt 26:36–44", "Jesus", "耶穌", "Submission", "Garden of Gethsemane", "客西馬尼園", "'Not as I will, but as You will'", "「不要照我的意思，只要照你的意思」", "Strengthened by an angel to embrace the cross", "天使加添力量，堅定走上十架救贖路"),
    (42, 1, 46, "Luke 1:46–55", "Mary", "馬利亞", "Praise", "Visiting Elizabeth in Judah", "猶大山地探訪以利沙伯", "Magnificat praising God who exalts the humble", "《尊主頌》頌讚神顧念卑微、記念聖約", "Echoes Hannah's song announcing Messiah's arrival", "呼應哈拿之歌，宣告彌賽亞降臨"),
    (42, 2, 29, "Luke 2:29–32", "Simeon", "西面", "Praise", "Jerusalem Temple holding infant Jesus", "耶路撒冷聖殿懷抱聖嬰", "Nunc Dimittis praising God for 'light to the Gentiles'", "《西面頌》稱頌神使眼睛看見萬民救恩之光", "Blesses Mary and Joseph", "為馬利亞與約瑟祝福"),
    (42, 18, 13, "Luke 18:13", "Tax Collector", "稅吏", "Confession", "Temple parable", "聖殿比喻中", "'God, be merciful to me, a sinner!'", "「神啊，開恩可憐我這個罪人！」", "Went home justified before God", "比法利賽人倒算為義回家去"),
    (42, 23, 34, "Luke 23:34", "Jesus", "耶穌", "Intercession", "On the cross at Golgotha", "各各他十字架上", "'Father, forgive them, for they do not know what they do'", "「父啊，赦免他們！因為他們所做的，他們不曉得」", "Models radical forgiving love (echoed by Stephen)", "活出極致饒恕之愛（司提反效法之）"),
    (43, 17, 1, "John 17:1–26", "Jesus", "耶穌", "Intercession", "Upper Room before arrest", "馬可樓受難前夜", "High Priestly Prayer for glory, disciples' protection & unity", "大祭司禱告：求得榮耀、保守門徒與教會合一", "Anchor of global Christian unity and mission", "成為普世教會合一與宣教的根基"),
    (44, 4, 24, "Acts 4:24–30", "Early Church", "初期教會", "Boldness", "Jerusalem after Sanhedrin threats", "公會恐嚇之後", "Asks not for safety, but boldness to speak the Word", "不求免難，反求放膽講道並伸手醫治", "Place shaken; all filled with Spirit & spoke boldly", "聚會處震動，眾人被聖靈充滿放膽講道"),
    (44, 7, 59, "Acts 7:59–60", "Stephen", "司提反", "Intercession", "Stoning outside Jerusalem", "耶路撒冷城外殉道", "'Lord Jesus, receive my spirit... Do not hold this sin against them'", "「求主耶穌接收我的靈魂……不要將這罪歸於他們」", "Witnessed by Saul, planting seeds of his conversion", "掃羅親眼見證，埋下日後歸主種子"),
    (45, 11, 33, "Rom 11:33–36", "Paul", "保羅", "Doxology", "Climax of Romans 1–11", "羅馬書教義高峰", "Marvels at depth of God's wisdom and unsearchable ways", "讚嘆神豐富的智慧與無法測度的判斷", "Transitions seamlessly into living sacrifice (ch. 12)", "自然引出獻上身體作活祭（12 章）"),
    (49, 1, 17, "Eph 1:15–23", "Paul", "保羅", "Intercession", "Roman prison", "羅馬監獄", "Prays for Spirit of wisdom & enlightenment to know Christ's power", "求賜智慧啟示的靈，真認識神在基督裡的浩大能力", "Grounds church identity in the risen Head", "將教會身分扎根於復活元首"),
    (49, 3, 14, "Eph 3:14–21", "Paul", "保羅", "Intercession", "Roman prison", "羅馬監獄", "Prays to grasp width/length/height/depth of Christ's love", "求聖靈剛強內心，明白基督那測不透的長闊高深之愛", "Climax doxology: 'able to do far more abundantly'", "以「充充足足成就一切」頌讚作結"),
    (50, 1, 9, "Phil 1:9–11", "Paul", "保羅", "Intercession", "Roman prison", "羅馬監獄", "Prays their love may abound in knowledge & discernment", "祈求愛心在知識與見識上多而又多，結滿仁義果子", "Models joyful pastoral intercession", "成為喜樂牧養代禱的典範"),
    (66, 22, 20, "Rev 22:20", "John & the Church", "約翰與教會", "Eschatological", "Closing verse of Scripture", "全本聖經結尾", "'Amen. Come, Lord Jesus!'", "「阿們！主耶穌啊，我願你來！」", "Seals the canon in hopeful longing for Christ's return", "以熱切盼望主再來為正典畫上句點"),
]

# 2. MIRACLES: (b, c, v, name_en, name_tc, cat, agent_en, agent_tc, parallels, loc_en, loc_tc, atlas_id)
MIRACLES = [
    # OT Miracles (22)
    (2, 7, 20, "Ten Plagues Upon Egypt", "降十災於埃及", "Judgment / Nature", "Yahweh via Moses & Aaron", "上主藉摩西與亞倫", "Exod 7–12", "Egypt (Goshen / Nile)", "埃及（歌珊／尼羅河）", "002_012_037.png"),
    (2, 14, 21, "Parting of the Red Sea", "紅海分開乾地行走", "Nature / Deliverance", "Yahweh via Moses", "上主藉摩西", "Exod 14:21–31", "Red Sea", "紅海", "002_012_037.png"),
    (2, 15, 25, "Bitter Water Sweetened at Marah", "瑪拉苦水變甜", "Provision", "Yahweh via Moses", "上主藉摩西", "Exod 15:23–25", "Marah", "瑪拉", "002_012_037.png"),
    (2, 16, 14, "Daily Manna & Quail in Wilderness", "曠野降嗎哪與鵪鶉", "Provision", "Yahweh", "上主", "Exod 16; Num 11", "Wilderness of Sin", "汛的曠野", "002_012_037.png"),
    (2, 17, 6, "Water from the Rock at Horeb", "何烈磐石出水", "Provision", "Yahweh via Moses", "上主藉摩西", "Exod 17:1–7", "Rephidim", "利非訂", "002_012_037.png"),
    (4, 17, 8, "Aaron's Staff Buds & Bears Almonds", "亞倫的杖發芽結熟杏", "Sign", "Yahweh", "上主", "Num 17:1–11", "Tabernacle", "會幕", "004_033_001.png"),
    (4, 21, 9, "Healing Through the Bronze Serpent", "仰望銅蛇得醫治", "Healing", "Yahweh via Moses", "上主藉摩西", "Num 21:4–9; John 3:14", "Arabah / Edom border", "亞拉巴／以東邊界", "004_033_001.png"),
    (4, 22, 28, "Balaam's Donkey Speaks", "巴蘭的驢開口說話", "Sign", "Yahweh", "上主", "Num 22:21–35", "Road to Moab", "往摩押路上", "004_022_005.png"),
    (6, 3, 15, "Jordan River Parted at Flood Stage", "約旦河水漲時停流", "Nature", "Yahweh via Joshua", "上主藉約書亞", "Josh 3:14–17", "Adam / Jericho crossing", "亞當城／耶利哥渡口", "006_003_001.png"),
    (6, 6, 20, "Walls of Jericho Collapse", "耶利哥城牆倒塌", "Deliverance", "Yahweh via Joshua", "上主藉約書亞", "Josh 6:1–21", "Jericho", "耶利哥", "006_003_001.png"),
    (6, 10, 13, "Sun Stands Still Over Gibeon", "日月停於基遍與亞雅崙", "Nature", "Yahweh via Joshua", "上主藉約書亞", "Josh 10:12–14", "Gibeon / Aijalon", "基遍／亞雅崙谷", "006_010_001.png"),
    (7, 6, 37, "Gideon's Fleece Signs", "基甸羊毛乾濕神蹟", "Sign", "Yahweh", "上主", "Judg 6:36–40", "Ophrah / Jezreel", "俄弗拉／耶斯列", "007_007_001.png"),
    (11, 17, 14, "Widow of Zarephath's Unending Flour & Oil", "撒勒法寡婦壇麵瓶油不缺", "Provision", "Elijah", "以利亞", "1 Kgs 17:8–16", "Zarephath (Sidon)", "撒勒法（西頓）", "011_017_001.png"),
    (11, 17, 22, "Elijah Raises the Widow's Son", "以利亞使寡婦之子復活", "Resurrection", "Elijah", "以利亞", "1 Kgs 17:17–24", "Zarephath", "撒勒法", "011_017_001.png"),
    (11, 18, 38, "Fire from Heaven on Mount Carmel", "迦密山天降烈火", "Nature / Sign", "Elijah", "以利亞", "1 Kgs 18:30–39", "Mount Carmel", "迦密山", "011_017_001.png"),
    (12, 2, 11, "Elijah Taken Up in a Whirlwind", "以利亞乘旋風升天", "Deliverance", "Yahweh", "上主", "2 Kgs 2:8–14", "East of Jordan", "約旦河東", "012_002_006.png"),
    (12, 4, 34, "Elisha Raises the Shunammite's Son", "以利沙使書念婦人之子復活", "Resurrection", "Elisha", "以利沙", "2 Kgs 4:18–37", "Shunem", "書念", "012_002_001.png"),
    (12, 5, 14, "Naaman Cleansed of Leprosy", "乃縵沐浴約旦河大麻風得潔淨", "Healing", "Elisha", "以利沙", "2 Kgs 5:1–14", "Jordan River", "約旦河", "012_005_001.png"),
    (12, 6, 6, "Iron Axe Head Floats on Jordan", "鐵斧頭浮上水面", "Nature", "Elisha", "以利沙", "2 Kgs 6:1–7", "Jordan River", "約旦河", "012_002_001.png"),
    (27, 3, 25, "Three Hebrew Men Preserved in Fiery Furnace", "三友在烈火窯中毫髮無傷", "Deliverance", "Yahweh / Fourth Man", "上主／第四位同行者", "Dan 3:19–27", "Plain of Dura (Babylon)", "巴比倫杜拉平原", "026_001_001.png"),
    (27, 6, 22, "Daniel Delivered from the Lions' Den", "但以理在獅子坑蒙救", "Deliverance", "Yahweh's Angel", "上主的使者", "Dan 6:16–23", "Babylon", "巴比倫", "026_001_001.png"),
    (32, 1, 17, "Great Fish Preserves Jonah Three Days", "大魚吞約拿三日三夜保全性命", "Deliverance", "Yahweh", "上主", "Jonah 1:17–2:10", "Mediterranean Sea", "地中海", "032_001_001.png"),

    # Jesus's Miracles in the Gospels (30)
    (43, 2, 7, "Water Turned into Wine at Cana", "迦拿婚筵水變美酒", "Nature", "Jesus", "耶穌", "John 2:1–11", "Cana of Galilee", "加利利迦拿", "042_004_016.png"),
    (43, 4, 50, "Healing the Royal Official's Son", "遠距醫治大臣之子", "Healing", "Jesus", "耶穌", "John 4:46–54", "Cana / Capernaum", "迦拿／迦百農", "042_004_016.png"),
    (42, 5, 6, "First Miraculous Catch of Fish", "初次下網滿船魚獲", "Nature / Provision", "Jesus", "耶穌", "Luke 5:1–11", "Sea of Galilee", "加利利海", "041_005_001.png"),
    (41, 1, 25, "Exorcism in Capernaum Synagogue", "迦百農會堂趕出污靈", "Deliverance", "Jesus", "耶穌", "Mark 1:21–28; Luke 4:31–37", "Capernaum", "迦百農", "040_004_013.png"),
    (41, 1, 31, "Healing Peter's Mother-in-Law", "醫治彼得岳母熱病", "Healing", "Jesus", "耶穌", "Matt 8:14–15; Mark 1:29–31; Luke 4:38–39", "Capernaum", "迦百農", "040_004_013.png"),
    (41, 1, 41, "Cleansing a Man with Leprosy", "伸手潔淨大麻風病人", "Healing", "Jesus", "耶穌", "Matt 8:1–4; Mark 1:40–45; Luke 5:12–16", "Galilee", "加利利", "040_004_013.png"),
    (41, 2, 11, "Healing the Paralytic Lowered Through Roof", "拆屋頂醫治並赦免癱子", "Healing", "Jesus", "耶穌", "Matt 9:1–8; Mark 2:1–12; Luke 5:17–26", "Capernaum", "迦百農", "040_004_013.png"),
    (43, 5, 8, "Healing the Invalid at Pool of Bethesda", "畢士大池醫治病三十八年者", "Healing", "Jesus", "耶穌", "John 5:1–15", "Jerusalem", "耶路撒冷", "043_002_001.png"),
    (41, 3, 5, "Healing the Man with a Withered Hand", "安息日醫治枯乾一隻手的人", "Healing", "Jesus", "耶穌", "Matt 12:9–14; Mark 3:1–6; Luke 6:6–11", "Galilee", "加利利", "040_004_013.png"),
    (40, 8, 13, "Healing the Roman Centurion's Servant", "醫治羅馬百夫長僕人", "Healing", "Jesus", "耶穌", "Matt 8:5–13; Luke 7:1–10", "Capernaum", "迦百農", "040_004_013.png"),
    (42, 7, 14, "Raising the Widow of Nain's Son", "使拿因城寡婦獨子復活", "Resurrection", "Jesus", "耶穌", "Luke 7:11–17", "Nain", "拿因城", "042_004_016.png"),
    (41, 4, 39, "Calming the Storm on Galilee", "斥責風浪平靜加利利海", "Nature", "Jesus", "耶穌", "Matt 8:23–27; Mark 4:35–41; Luke 8:22–25", "Sea of Galilee", "加利利海", "041_005_001.png"),
    (41, 5, 8, "Delivering the Gerasene Demoniac (Legion)", "格拉森趕出群鬼入豬群", "Deliverance", "Jesus", "耶穌", "Matt 8:28–34; Mark 5:1–20; Luke 8:26–39", "Gerasenes / Decapolis", "格拉森／低加波利", "041_005_001.png"),
    (41, 5, 29, "Healing Woman with 12-Year Hemorrhage", "摸衣穗醫治十二年血漏婦人", "Healing", "Jesus", "耶穌", "Matt 9:20–22; Mark 5:25–34; Luke 8:43–48", "Capernaum", "迦百農", "041_005_001.png"),
    (41, 5, 41, "Raising Jairus's Twelve-Year-Old Daughter", "使管會堂睚魯十二歲女兒復活", "Resurrection", "Jesus", "耶穌", "Matt 9:18–26; Mark 5:21–43; Luke 8:40–56", "Capernaum", "迦百農", "041_005_001.png"),
    (40, 14, 19, "Feeding the Five Thousand", "五餅二魚餵飽五千人", "Provision / Nature", "Jesus", "耶穌", "Matt 14:13–21; Mark 6:30–44; Luke 9:10–17; John 6:1–15", "Bethsaida", "伯賽大", "041_005_001.png"),
    (40, 14, 25, "Jesus Walks on Water", "耶穌夜裡履海拯救門徒", "Nature", "Jesus", "耶穌", "Matt 14:22–33; Mark 6:45–52; John 6:16–21", "Sea of Galilee", "加利利海", "041_005_001.png"),
    (41, 7, 29, "Delivering Syrophoenician Woman's Daughter", "醫治腓尼基婦人被鬼附之女", "Deliverance", "Jesus", "耶穌", "Matt 15:21–28; Mark 7:24–30", "Tyre & Sidon", "推羅與西頓", "041_007_024.png"),
    (41, 7, 34, "Healing the Deaf & Mute Man ('Ephphatha')", "「以法大」醫治耳聾舌結者", "Healing", "Jesus", "耶穌", "Mark 7:31–37", "Decapolis", "低加波利", "041_007_024.png"),
    (41, 8, 6, "Feeding the Four Thousand", "七餅數魚餵飽四千人", "Provision / Nature", "Jesus", "耶穌", "Matt 15:32–39; Mark 8:1–10", "Decapolis shore", "低加波利海濱", "041_007_024.png"),
    (41, 8, 25, "Two-Stage Healing of Blind Man at Bethsaida", "伯賽大分兩階段醫治盲人", "Healing", "Jesus", "耶穌", "Mark 8:22–26", "Bethsaida", "伯賽大", "041_007_024.png"),
    (41, 9, 25, "Delivering the Boy with an Unclean Spirit", "變像山下趕出啞巴鬼", "Deliverance", "Jesus", "耶穌", "Matt 17:14–21; Mark 9:14–29; Luke 9:37–43", "Near Mount Hermon", "黑門山麓", "041_007_024.png"),
    (43, 9, 7, "Healing the Man Born Blind at Siloam", "西羅亞池醫治生來瞎眼者", "Healing", "Jesus", "耶穌", "John 9:1–41", "Jerusalem", "耶路撒冷", "040_021_001.png"),
    (42, 13, 12, "Healing the Woman Bent Double 18 Years", "安息日醫治駝背十八年婦人", "Healing", "Jesus", "耶穌", "Luke 13:10–17", "Judea / Perea", "猶大／比利亞", "042_009_051.png"),
    (42, 17, 14, "Cleansing Ten Lepers (One Samaritan Returns)", "潔淨十個大麻風（唯撒馬利亞人感恩）", "Healing", "Jesus", "耶穌", "Luke 17:11–19", "Samaria–Galilee border", "撒馬利亞與加利利交界", "042_009_051.png"),
    (43, 11, 43, "Raising Lazarus After Four Days", "呼喚葬四日的拉撒路出墳墓", "Resurrection", "Jesus", "耶穌", "John 11:1–44", "Bethany", "伯大尼", "043_011_001.png"),
    (41, 10, 52, "Restoring Sight to Blind Bartimaeus", "耶利哥城外醫治瞎子巴底買", "Healing", "Jesus", "耶穌", "Matt 20:29–34; Mark 10:46–52; Luke 18:35–43", "Jericho", "耶利哥", "042_009_051.png"),
    (42, 22, 51, "Healing Malchus's Severed Ear in Gethsemane", "客西馬尼園醫治大祭司僕人耳朵", "Healing", "Jesus", "耶穌", "Luke 22:50–51", "Gethsemane (Jerusalem)", "客西馬尼（耶路撒冷）", "040_021_001.png"),
    (43, 21, 6, "Post-Resurrection Catch of 153 Fish", "復活後加利利海一百五十三條大魚", "Nature / Sign", "Risen Jesus", "復活主耶穌", "John 21:1–14", "Sea of Galilee", "加利利海", "042_024_013.png"),

    # Apostolic Miracles in Acts (9)
    (44, 2, 4, "Pentecost Outpouring & Languages", "五旬節聖靈降臨說各國鄉談", "Sign / Spirit", "Holy Spirit", "聖靈", "Acts 2:1–13", "Jerusalem", "耶路撒冷", "044_002_005.png"),
    (44, 3, 6, "Lame Man Healed at Beautiful Gate", "美門醫治生來瘸腿者", "Healing", "Peter & John", "彼得與約翰", "Acts 3:1–10", "Jerusalem Temple", "耶路撒冷聖殿", "044_002_005.png"),
    (44, 9, 40, "Peter Raises Tabitha (Dorcas)", "彼得使約帕女門徒多加復活", "Resurrection", "Peter", "彼得", "Acts 9:36–42", "Joppa", "約帕", "044_009_032.png"),
    (44, 12, 7, "Angel Frees Peter from Herod's Prison", "天使夜裡救彼得脫離希律監牢", "Deliverance", "Angel of the Lord", "主的使者", "Acts 12:5–11", "Jerusalem", "耶路撒冷", "044_012_001.png"),
    (44, 14, 10, "Paul Heals Crippled Man at Lystra", "保羅在路司得醫治生來瘸腿者", "Healing", "Paul", "保羅", "Acts 14:8–10", "Lystra", "路司得", "044_013_001.png"),
    (44, 16, 26, "Midnight Earthquake Opens Philippian Jail", "腓立比監獄半夜地震鎖鏈鬆開", "Deliverance", "God via Paul & Silas", "神藉保羅與西拉", "Acts 16:25–34", "Philippi", "腓立比", "044_015_036.png"),
    (44, 20, 10, "Paul Revives Eutychus at Troas", "保羅在特羅亞使猶推古復甦", "Resurrection", "Paul", "保羅", "Acts 20:7–12", "Troas", "特羅亞", "044_018_023.png"),
    (44, 28, 5, "Paul Unharmed by Viper on Malta", "馬耳他島毒蛇咬手毫髮無傷", "Deliverance", "God / Paul", "神／保羅", "Acts 28:3–6", "Malta", "馬耳他", "044_027_001.png"),
    (44, 28, 8, "Healing Publius's Father & Islanders on Malta", "馬耳他醫治部百流之父與全島病人", "Healing", "Paul", "保羅", "Acts 28:7–10", "Malta", "馬耳他", "044_027_001.png"),
]

# 3. PARABLES: (b, c, v, name_en, name_tc, cat, parallels, teaching_en, teaching_tc, infographic_id)
PARABLES = [
    # OT Parables (6)
    (7, 9, 8, "Jotham's Parable of the Trees", "約坦眾樹立王的寓言", "OT Leadership", "Judg 9:7–15", "Warns against worthless bramble-rulers like Abimelech", "警戒以色列勿立荊棘般的惡王亞比米勒", ""),
    (10, 12, 1, "Nathan's Ewe Lamb Parable", "拿單富戶奪窮人小母羊比喻", "OT Repentance", "2 Sam 12:1–7", "Exposes David's sin with Bathsheba & Uriah ('You are the man!')", "揭露大衛犯罪（「你就是那人！」）引領悔改", "010_012_007.png"),
    (23, 5, 1, "Isaiah's Song of the Vineyard", "以賽亞葡萄園之歌", "OT Judgment", "Isa 5:1–7", "God lovingly tended Judah yet received wild grapes of injustice", "神細心栽培猶大卻只結出暴虐不公的野葡萄", ""),
    (26, 17, 3, "Ezekiel's Two Eagles & Vine", "以西結雙鷹與葡萄樹寓言", "OT Prophecy", "Ezek 17:1–24", "Condemns Zedekiah's broken oath; promises Messiah's noble cedar", "責備西底家背約，應許彌賽亞香柏樹嫩枝", ""),
    (26, 37, 1, "Valley of Dry Bones", "枯骨復生異象寓言", "OT Restoration", "Ezek 37:1–14", "God's Spirit breathes new life into hopeless exiled Israel", "神的靈吹氣使絕望的被擄以色列死而復生", "026_037_001.png"),
    (12, 14, 9, "Jehoash's Thistle & Cedar", "約阿施蒺藜與香柏樹寓言", "OT Humility", "2 Kgs 14:9", "Rebukes Amaziah's arrogant military provocation", "警戒亞瑪謝勿因驕傲自招滅亡", ""),

    # Jesus's Parables (36)
    (40, 7, 24, "Wise & Foolish Builders", "磐石與沙土兩位蓋房者", "Discipleship", "Matt 7:24–27; Luke 6:47–49", "Obedience to Jesus's words builds an unshakable life", "聽道且行道的人如同把房子蓋在磐石上", "040_007_024.png"),
    (41, 2, 21, "New Patch & New Wineskins", "新布補舊衣與新酒裝新皮袋", "Kingdom Newness", "Matt 9:16–17; Mark 2:21–22; Luke 5:36–39", "Jesus's new covenant grace cannot be contained in old legalism", "基督新約恩典無法硬塞入舊有律法框架", ""),
    (40, 13, 3, "The Sower & Four Soils", "撒種與四種土壤", "Kingdom Growth", "Matt 13:3–23; Mark 4:3–20; Luke 8:5–15", "Receptive hearts bear abundant fruit from God's Word", "好土般敞開順服的心使真道結實百倍", "040_013_001.png"),
    (40, 13, 24, "Wheat & the Weeds (Tares)", "麥子與稗子", "Kingdom Judgment", "Matt 13:24–30, 36–43", "God patiently awaits the final harvest to separate genuine from false", "神忍耐等候末日收割，最終分別麥子與稗子", "040_013_001.png"),
    (41, 4, 26, "The Growing Seed", "暗中生長的種子", "Kingdom Growth", "Mark 4:26–29", "God's kingdom grows quietly by divine power beyond human control", "神國藉神大能悄然成長，非人手所能操縱", ""),
    (40, 13, 31, "The Mustard Seed", "芥菜種", "Kingdom Growth", "Matt 13:31–32; Mark 4:30–32; Luke 13:18–19", "Humble, tiny beginnings expand into a global shelter for nations", "看似微小的開端終將成長為庇蔭萬族的大樹", "040_013_001.png"),
    (40, 13, 33, "The Yeast (Leaven)", "麵酵", "Kingdom Growth", "Matt 13:33; Luke 13:20–21", "The kingdom quietly transforms society from the inside out", "天國如麵酵由內而外靜悄悄轉化全體", "040_013_001.png"),
    (40, 13, 44, "Hidden Treasure in a Field", "藏寶於地", "Kingdom Value", "Matt 13:44", "Discovering the kingdom brings joy worth selling everything for", "遇見天國至寶令人歡歡喜喜變賣一切所有", "040_013_001.png"),
    (40, 13, 45, "Pearl of Great Price", "重價珍珠", "Kingdom Value", "Matt 13:45–46", "Christ's kingdom surpasses every other pursuit in value", "基督國度的價值超越世上一切所追尋之物", "040_013_001.png"),
    (40, 13, 47, "The Dragnet", "撒網聚魚", "Kingdom Judgment", "Matt 13:47–50", "Final separation of the righteous and the wicked at age's end", "世界末了天使將把惡人從義人中分別出來", "040_013_001.png"),
    (40, 18, 12, "The Lost Sheep", "迷失的一隻羊", "Grace & Lost", "Matt 18:12–14; Luke 15:3–7", "Heaven rejoices over one repentant sinner found by the Shepherd", "牧人尋回一隻迷羊，天上為一個罪人悔改歡喜", "042_015_001.png"),
    (40, 18, 23, "The Unforgiving Servant", "不饒恕人的惡僕", "Forgiveness", "Matt 18:23–35", "Those forgiven an unpayable debt must freely forgive others", "蒙免千萬銀子巨債者當從心裡饒恕弟兄", ""),
    (40, 20, 1, "Workers in the Vineyard", "葡萄園做工的雇工", "Grace & Generosity", "Matt 20:1–16", "God's generosity in grace transcends human envy and merit", "神的恩典慷慨超越人間計較與功績觀", ""),
    (40, 21, 28, "The Two Sons", "兩個兒子", "Obedience", "Matt 21:28–32", "Repentant obedience matters more than empty religious promises", "真正悔改遵行父旨勝過口頭空言答應", ""),
    (40, 21, 33, "The Wicked Tenants", "凶惡的園戶", "Judgment / Christology", "Matt 21:33–46; Mark 12:1–12; Luke 20:9–19", "Rejecting God's Son brings judgment; the rejected Stone becomes Cornerstone", "殺害愛子招致審判，被棄石頭成為房角石", ""),
    (40, 22, 2, "The Wedding Banquet", "王為兒子擺設娶親筵席", "Grace & Readiness", "Matt 22:1–14", "Invitation goes to all, yet guests must wear God's provided righteousness", "廣邀萬民赴席，唯須穿戴神所預備的禮服", ""),
    (40, 24, 32, "The Budding Fig Tree", "無花果樹發嫩長葉", "Watchfulness", "Matt 24:32–35; Mark 13:28–31; Luke 21:29–33", "Discern the signs of the times and stay alert", "從徵兆分辨時代近了，隨時警醒預備", ""),
    (40, 25, 1, "The Ten Virgins", "十個童女", "Watchfulness", "Matt 25:1–13", "Wise readiness cannot be borrowed at the Bridegroom's sudden arrival", "新郎隨時降臨，屬靈預備無法臨時借用", ""),
    (40, 25, 14, "The Talents", "按才幹受託銀子", "Stewardship", "Matt 25:14–30", "Faithful investment of God's gifts wins 'Well done, good and faithful servant'", "忠心善用神所託付者必得稱讚與更大託付", ""),
    (40, 25, 31, "The Sheep & the Goats", "綿羊與山羊的審判", "Mercy & Judgment", "Matt 25:31–46", "Serving the hungry, stranger, sick & imprisoned serves Christ Himself", "服事最小弟兄中一個就是服事基督自己", "040_025_031.png"),
    (42, 7, 41, "The Two Debtors", "兩個欠債者", "Forgiveness", "Luke 7:41–43", "Whoever is forgiven much loves much", "蒙赦免多的人，他的愛也多", ""),
    (42, 10, 30, "The Good Samaritan", "好撒馬利亞人", "Love of Neighbor", "Luke 10:25–37", "True neighbor-love crosses ethnic boundaries with costly mercy", "真正的愛鄰舍跨越族群隔閡並付代價施憐憫", "042_010_027.png"),
    (42, 11, 5, "Friend at Midnight", "半夜求餅的朋友", "Prayer", "Luke 11:5–8", "Bold, persistent prayer is answered by a generous Heavenly Father", "天父樂意垂聽坦然恆切的祈求", ""),
    (42, 12, 16, "The Rich Fool", "無知的財主", "Stewardship", "Luke 12:16–21", "Hoarding earthly wealth without being 'rich toward God' ends in ruin", "只為自己積財卻在神面前不富足乃屬無知", ""),
    (42, 13, 6, "The Barren Fig Tree", "不結果子的無花果樹", "Repentance", "Luke 13:6–9", "God grants patient mercy for fruitfulness, yet judgment will come", "神忍耐寬容等候結出悔改果子，然期限終至", ""),
    (42, 14, 7, "Places of Honor at a Banquet", "赴筵席揀選末位", "Humility", "Luke 14:7–14", "Everyone who exalts himself will be humbled; the humble exalted", "凡自高的必降為卑，自卑的必升為高", ""),
    (42, 14, 16, "The Great Banquet", "大筵席與各種推辭", "Grace & Mission", "Luke 14:15–24", "When privileged guests make excuses, the poor & outcast fill God's house", "受邀者百般推辭，神招聚貧窮殘疾坐滿筵席", ""),
    (42, 14, 28, "Tower Builder & Warring King", "蓋樓與打仗先算代價", "Discipleship", "Luke 14:28–33", "Following Jesus requires sober, wholehearted commitment", "跟從耶穌當審慎計算代價、全心委身", ""),
    (42, 15, 8, "The Lost Coin", "失落的一塊銀幣", "Grace & Lost", "Luke 15:8–10", "Diligent search & angelic joy over a single restored soul", "細心尋找直到尋見，天使為一個悔改者歡喜", "042_015_001.png"),
    (42, 15, 11, "The Prodigal Son (Two Lost Sons)", "浪子回頭（兩個迷失的兒子）", "Grace & Lost", "Luke 15:11–32", "The Father runs to embrace the repentant rebel and pleads with the self-righteous brother", "慈父奔跑擁抱回頭浪子，亦柔聲勸勉自義長子", "042_015_011.png"),
    (42, 16, 1, "The Shrewd Manager", "精明的不義管家", "Stewardship", "Luke 16:1–13", "Use temporary earthly wealth strategically for eternal kingdom relationships", "善用今世錢財結交永恆朋友，單單事奉神", ""),
    (42, 16, 19, "The Rich Man & Lazarus", "財主與乞丐拉撒路", "Judgment & Mercy", "Luke 16:19–31", "Callous indifference to the poor brings eternal reversal; heed Scripture now", "冷漠對待窮人招致永恆逆轉，今生當聽從聖經", ""),
    (42, 18, 1, "The Persistent Widow", "切求的寡婦與不義官", "Prayer", "Luke 18:1–8", "Pray always and never lose heart: God will swiftly vindicate His chosen ones", "常常禱告不可灰心，神必快快為選民伸冤", ""),
    (42, 18, 9, "The Pharisee & the Tax Collector", "法利賽人與稅吏的禱告", "Humility / Justification", "Luke 18:9–14", "Humble plea for mercy justifies, whereas proud self-righteousness fails", "謙卑求憐憫的罪人蒙稱義，自義誇口反被棄", ""),
    (42, 19, 12, "The Ten Minas", "十錠銀子的託付", "Stewardship", "Luke 19:11–27", "Faithfulness in small kingdom duties prepares servants to reign with Christ", "在小事上忠心必在基督國度裡同享掌權", ""),
    (43, 15, 1, "The True Vine & Branches", "真葡萄樹與枝子", "Abiding in Christ", "John 15:1–8", "Abiding in Christ produces abundant fruit; apart from Him we can do nothing", "常在基督裡必多結果子，離了祂就不能做什麼", "043_015_001.png"),
]

# 4. MESSIANIC PROPHECIES: (ot_b, ot_c, ot_v, nt_b, nt_c, nt_v, theme_en, theme_tc, summary_en, summary_tc)
PROPHECIES = [
    (1, 3, 15, 48, 4, 4, "Seed of the Woman", "女人的後裔", "Offspring of woman crushes the serpent's head", "女人的後裔傷蛇的頭，成全於基督降生十架"),
    (1, 12, 3, 44, 3, 25, "Blessing to All Nations", "萬族因亞伯拉罕後裔得福", "All families of earth blessed through Abraham's seed", "地上萬族藉亞伯拉罕後裔基督得福"),
    (1, 49, 10, 66, 5, 5, "Scepter of Judah", "猶大支派的權杖與獅子", "Ruler's staff never departs from Judah", "圭必不離猶大，應驗於猶大支派的獅子"),
    (4, 24, 17, 40, 2, 2, "Star Out of Jacob", "出於雅各的星", "Star and scepter rise out of Israel", "有星出於雅各，博士見星前來朝拜"),
    (5, 18, 15, 44, 3, 22, "Prophet Like Moses", "比摩西更大的先知", "God raises a prophet like Moses whom all must heed", "神興起像摩西的終極先知耶穌基督"),
    (10, 7, 12, 42, 1, 32, "Eternal Throne of David", "大衛永遠的寶座", "Son of David reigns over an everlasting kingdom", "大衛子孫承受永遠無窮的國度寶座"),
    (19, 2, 7, 44, 13, 33, "Divine Sonship", "神的受膏愛子", "'You are My Son; today I have begotten You'", "復活印證耶穌為神的獨生愛子"),
    (19, 16, 10, 44, 2, 27, "Resurrection Without Decay", "復活不見朽壞", "God's Holy One will not be abandoned to Sheol or decay", "聖者不被撇在陰間，也不見朽壞"),
    (19, 22, 1, 40, 27, 46, "Cry of Dereliction", "十架被離棄的呼喊", "'My God, my God, why have you forsaken me?'", "「我的神，我的神，為甚麼離棄我？」"),
    (19, 22, 16, 43, 19, 18, "Hands & Feet Pierced", "手腳被扎", "Band of evildoers pierces His hands and feet", "惡人圍困，扎了祂的手與腳"),
    (19, 22, 18, 43, 19, 24, "Garments Divided by Lots", "分外衣並為裡衣拈鬮", "Soldiers divide His clothes and cast lots for tunic", "兵丁分祂的外衣並為裡衣拈鬮"),
    (19, 34, 20, 43, 19, 36, "Not One Bone Broken", "骨頭一根也不折斷", "Guards break thieves' legs but spare Jesus's bones", "兵丁未打斷耶穌的腿，應驗逾越節羔羊"),
    (19, 41, 9, 43, 13, 18, "Betrayed by a Close Friend", "同桌密友舉腳踢我", "One sharing bread lifts his heel in betrayal (Judas)", "同席吃飯的密友猶大出賣耶穌"),
    (19, 69, 9, 43, 2, 17, "Zeal for God's House", "為神殿心裡焦急", "Zeal for Father's house consumes Him at Temple cleansing", "潔淨聖殿顯明為父殿焦急如同火燒"),
    (19, 69, 21, 40, 27, 34, "Given Gall & Sour Wine", "給苦膽與醋喝", "Offered bitter wine/vinegar on the cross", "十架上兵丁遞上苦膽調和的酒與醋"),
    (19, 110, 1, 40, 22, 44, "Seated at God's Right Hand", "坐在神右邊的君王", "'The LORD said to my Lord: Sit at my right hand'", "耶穌升天坐於全能父神寶座右邊"),
    (19, 110, 4, 58, 5, 6, "Priest Forever (Melchizedek)", "照麥基洗德等次永為祭司", "Eternal royal priesthood surpassing Levi", "超越亞倫等次的永恆君尊大祭司"),
    (19, 118, 22, 40, 21, 42, "Rejected Stone Made Cornerstone", "被棄之石成房角石", "Builders' rejected stone becomes chief cornerstone", "匠人所棄的石頭已成了房角頭塊石頭"),
    (23, 7, 14, 40, 1, 23, "Virgin Birth — Immanuel", "童女懷孕生以馬內利", "Virgin conceives and bears Immanuel ('God with us')", "童貞女馬利亞懷孕生子以馬內利"),
    (23, 9, 1, 40, 4, 15, "Great Light in Galilee", "大光照耀加利利", "Zebulun & Naphtali see a great light dawn", "西布倫與拿弗他利地看見福音大光"),
    (23, 9, 6, 42, 2, 11, "Royal Titles of the Child", "嬰孩的四大君王尊稱", "Wonderful Counselor, Mighty God, Everlasting Father, Prince of Peace", "奇妙策士、全能神、永在父、和平君"),
    (23, 11, 1, 45, 15, 12, "Shoot from Jesse's Stump", "耶西本根發出的嫩枝", "Spirit-anointed Branch rules with righteousness; Gentiles hope in Him", "聖靈膏抹大衛苗裔，外邦人皆仰望祂"),
    (23, 35, 5, 40, 11, 5, "Blind See & Lame Walk", "瞎眼看見、瘸子行走", "Healing miracles authenticate Messiah's arrival", "醫治盲人、聾子與瘸子印證彌賽亞身分"),
    (23, 40, 3, 40, 3, 3, "Wilderness Forerunner", "曠野先鋒預備主道", "Voice prepares the Lord's way (John the Baptist)", "施洗約翰在曠野為耶穌預備道路"),
    (23, 42, 1, 40, 12, 18, "Gentle Servant to Nations", "柔和僕人將公理傳萬邦", "Will not break a bruised reed; brings justice to Gentiles", "壓傷蘆葦不折斷，公理傳遍外邦"),
    (23, 50, 6, 40, 26, 67, "Struck & Spat Upon", "受鞭打與吐唾沫", "Offers back to strikers and face to spitting", "受審時忍受鞭打、掌摑與吐唾沫"),
    (23, 53, 3, 43, 1, 11, "Despised & Rejected", "被藐視遭厭棄", "Man of sorrows rejected by His own people", "憂患之子來到自己地方卻不被接待"),
    (23, 53, 5, 60, 2, 24, "Pierced for Our Transgressions", "為我們的過犯被扎", "Substitutionary atonement brings peace & healing", "十架代贖使我們得平安與醫治"),
    (23, 53, 7, 44, 8, 32, "Silent Like a Lamb", "像羊羔默默無聲", "Silent before accusers and Pilate", "在公會與彼拉多前如羊羔默然無聲"),
    (23, 53, 9, 40, 27, 57, "Buried in a Rich Man's Tomb", "與財主同葬", "Sinless Servant laid in Joseph of Arimathea's tomb", "無罪救主安葬於財主約瑟的新墳墓"),
    (23, 53, 12, 41, 15, 27, "Numbered with Transgressors", "被列在罪犯之中", "Crucified between two rebels & intercedes for sinners", "釘於兩強盜之間並為罪人代求"),
    (23, 61, 1, 42, 4, 18, "Anointed Jubilee Herald", "受膏宣告禧年恩年", "Spirit anoints Him to preach good news to the poor", "耶穌於拿撒勒會堂宣告此經今日應驗"),
    (24, 31, 31, 58, 8, 8, "New Covenant on Hearts", "刻在心版上的新約", "Internalized Torah and complete forgiveness of sins", "基督以寶血立定刻於心版上的新約"),
    (27, 7, 13, 40, 26, 64, "Son of Man on the Clouds", "駕雲降臨的人子", "Receives everlasting dominion over all peoples", "基督宣告人子必駕天雲降臨掌權"),
    (27, 9, 26, 42, 19, 42, "Anointed One Cut Off Before 70 AD", "聖城毀前受膏者被剪除", "Messiah cut off for others prior to Temple destruction", "第二聖殿被毀前受膏者為人被剪除"),
    (28, 11, 1, 40, 2, 15, "Called Out of Egypt", "從埃及召出我的兒子", "Infant Jesus returns from Egypt retracing Israel's exodus", "聖嬰從埃及歸回，重演並成全出埃及"),
    (32, 1, 17, 40, 12, 40, "Sign of Jonah (Three Days)", "約拿三日三夜的神蹟", "Three days in heart of earth before resurrection", "人子在地下三日三夜而後復活"),
    (33, 5, 2, 40, 2, 6, "Born in Bethlehem Ephrathah", "降生於伯利恆以法他", "Eternal Ruler born in small town of Bethlehem", "亘古而出的君王降生於猶大伯利恆"),
    (38, 9, 9, 40, 21, 5, "Humble King Riding a Donkey", "謙和騎驢進耶路撒冷", "Triumphal Entry on a colt bringing salvation", "棕枝主日謙和騎驢駒進聖城"),
    (38, 11, 12, 40, 26, 15, "Betrayed for 30 Silver Pieces", "三十塊銀子被出賣", "Judas sells Jesus for thirty pieces of silver; potter's field", "猶大以三十塊銀子賣主並買窯戶田"),
    (38, 12, 10, 43, 19, 37, "Look on Him Whom They Pierced", "仰望他們所扎的人", "Roman spear pierces Jesus's side on the cross", "兵丁槍扎耶穌肋旁應驗預言"),
    (38, 13, 7, 40, 26, 31, "Strike the Shepherd", "擊打牧人羊群分散", "Disciples scatter upon Jesus's arrest in Gethsemane", "客西馬尼園耶穌被捕，門徒四散"),
    (39, 3, 1, 41, 1, 2, "Messenger Prepares the Way", "差遣使者預備道路", "Forerunner precedes the Lord entering His Temple", "施洗約翰作先鋒迎接主親臨聖殿"),
    (39, 4, 5, 40, 11, 14, "Elijah to Come Before Day of LORD", "以利亞心志先行", "John the Baptist ministers in spirit & power of Elijah", "施洗約翰以以利亞的心志能力開路"),
]

# 5. DIVINE NAMES & TITLES: (b, c, v, testament, name_en, name_tc, orig, translit, meaning_en, meaning_tc)
NAMES_TITLES = [
    # OT Names of God (24)
    (1, 1, 1, "OT", "God (Elohim)", "神（以羅欣）", "אֱלֹהִים", "Elohim", "Supreme Creator, mighty and majestic", "全能威嚴的創造之神"),
    (2, 3, 14, "OT", "I AM WHO I AM (Yahweh)", "自有永有／上主（耶和華）", "יְהוָה / אֶהְיֶה", "YHWH / Ehyeh", "Self-existent, faithful covenant God", "自有永有、信實守約的神"),
    (1, 14, 18, "OT", "God Most High (El Elyon)", "至高神", "אֵל עֶלְיוֹן", "El Elyon", "Sovereign Possessor of heaven and earth", "天地至高主宰"),
    (1, 16, 13, "OT", "The God Who Sees Me (El Roi)", "看顧我的神", "אֵל רֳאִי", "El Roi", "Personal God who sees the afflicted (Hagar)", "垂看孤苦受壓者的神（夏甲）"),
    (1, 17, 1, "OT", "God Almighty (El Shaddai)", "全能神", "אֵל שַׁדַּי", "El Shaddai", "All-sufficient, overpowering covenant provider", "全能充足、成就應許之神"),
    (1, 21, 33, "OT", "The Everlasting God (El Olam)", "永生神", "אֵל עוֹלָם", "El Olam", "Eternal God beyond time and decay", "超越時間永恆不變之神"),
    (1, 22, 14, "OT", "The LORD Will Provide (Yahweh-Jireh)", "耶和華以勒（上主必預備）", "יְהוָה יִרְאֶה", "YHWH Yireh", "God sees the need and provides the substitute", "上主看見需要並親自預備代贖"),
    (2, 15, 26, "OT", "The LORD Who Heals (Yahweh-Rapha)", "醫治你的上主", "יְהוָה רֹפְאֶךָ", "YHWH Ropheka", "Healer of body, soul, and broken nations", "醫治身心與群體的神"),
    (2, 17, 15, "OT", "The LORD Is My Banner (Yahweh-Nissi)", "耶和華尼西（上主是我旌旗）", "יְהוָה נִסִּי", "YHWH Nissi", "Rallying standard and victory in battle", "屬靈爭戰中的得勝旌旗"),
    (3, 20, 8, "OT", "The LORD Who Sanctifies (Yahweh-Mekaddishkem)", "使你們成聖的上主", "יְהוָה מְקַדִּשְׁכֶם", "YHWH Mekaddishkem", "God who sets His people apart for holiness", "分別並潔淨子民歸祂為聖的神"),
    (7, 6, 24, "OT", "The LORD Is Peace (Yahweh-Shalom)", "耶和華沙龍（上主賜平安）", "יְהוָה שָׁלוֹם", "YHWH Shalom", "Wholeness, harmony, and fearless peace", "賜下整全和睦平安之神"),
    (9, 1, 3, "OT", "LORD of Hosts (Yahweh Sabaoth)", "萬軍之上主", "יְהוָה צְבָאוֹת", "YHWH Tsevaot", "Commander of heavenly armies and cosmic powers", "統帥天軍與宇宙萬象的大君王"),
    (19, 18, 2, "OT", "My Rock & Fortress", "我的磐石與山寨", "סַלְעִי וּמְצוּדָתִי", "Sali u-Metsudati", "Unshakable refuge in danger", "危難中永不動搖的避難所"),
    (19, 23, 1, "OT", "The LORD Is My Shepherd (Yahweh-Rohi)", "上主是我的牧者", "יְהוָה רֹעִי", "YHWH Roi", "Tender guide, protector, and provider", "慈愛引導保護供應的牧者"),
    (23, 6, 3, "OT", "Holy One of Israel", "以色列的聖者", "קְדוֹשׁ יִשְׂרָאֵל", "Qedosh Yisrael", "Morally pure, transcendent covenant King", "至聖純全的以色列聖約君王"),
    (23, 9, 6, "OT", "Wonderful Counselor / Prince of Peace", "奇妙策士／和平之君", "פֶּלֶא יוֹעֵץ / שַׂר־שָׁלוֹם", "Pele Yoetz / Sar Shalom", "Divine wisdom and eternal peace-bringer", "超凡智慧與永恆和平君王"),
    (23, 41, 14, "OT", "Your Redeemer (Go'el)", "你的救贖主", "גֹּאֲלֵךְ", "Go'elek", "Kinsman-Redeemer who buys back the captive", "付代價贖回受困親屬的至近救贖主"),
    (24, 23, 6, "OT", "The LORD Our Righteousness (Yahweh-Tsidkenu)", "耶和華我們的義", "יְהוָה צִדְקֵנוּ", "YHWH Tsidkenu", "Messiah who clothes His people in righteousness", "成為子民公義根基的彌賽亞"),
    (26, 48, 35, "OT", "The LORD Is There (Yahweh-Shammah)", "耶和華的所在", "יְהוָה שָׁמָּה", "YHWH Shammah", "God's abiding presence in the restored city", "神永遠同在的新城"),
    (27, 7, 9, "OT", "Ancient of Days", "亙古常在者", "עַתִּיק יוֹמִין", "Attiq Yomin", "Eternal sovereign Judge on the fiery throne", "坐於烈火寶座上的永恆審判主"),
    (1, 15, 2, "OT", "Sovereign Lord (Adonai)", "主宰（阿多乃）", "אֲדֹנָי", "Adonai", "Master and supreme Owner of all", "萬有之主與最高主宰"),
    (2, 34, 14, "OT", "Jealous God (El Qanna)", "忌邪的神", "אֵל קַנָּא", "El Qanna", "Zealously devoted to exclusive covenant love", "對聖約之愛專一熱切的神"),
    (39, 4, 2, "OT", "Sun of Righteousness", "公義的日頭", "שֶׁמֶשׁ צְדָקָה", "Shemesh Tsedakah", "Healing light of messianic dawn", "光線具醫治之能的彌賽亞曙光"),
    (18, 19, 25, "OT", "Living Redeemer", "永活的救贖主", "גֹּאֲלִי חָי", "Go'ali Chai", "Vindicator who stands upon the earth at the last", "末了必站立於地為義人伸冤的救贖主"),

    # NT Names & Titles of Christ (22)
    (40, 1, 21, "NT", "Jesus (Yeshua)", "耶穌", "Ἰησοῦς", "Iēsous", "'Yahweh saves' — He saves His people from sins", "「上主拯救」——將百姓從罪惡裡救出來"),
    (40, 1, 23, "NT", "Immanuel", "以馬內利", "Ἐμμανουήλ", "Emmanouēl", "'God with us' in the Incarnation", "道成肉身「神與我們同在」"),
    (40, 16, 16, "NT", "The Christ / Messiah", "基督／彌賽亞", "Χριστός", "Christos", "The Anointed Prophet, Priest, and King", "受膏的先知、祭司與君王"),
    (40, 16, 16, "NT", "Son of the Living God", "永生神的兒子", "Υἱὸς τοῦ Θεοῦ", "Huios tou Theou", "Eternal divine Son sharing the Father's nature", "與父同質永恆的神子"),
    (41, 10, 45, "NT", "Son of Man", "人子", "Υἱὸς τοῦ ἀνθρώπου", "Huios tou anthrōpou", "Jesus's favorite self-title uniting Dan 7 glory & service", "耶穌最常用自稱，結合但 7 榮耀與捨命服事"),
    (43, 1, 1, "NT", "The Word (Logos)", "道（Logos）", "Λόγος", "Logos", "Eternal divine self-expression & Creator", "太初永恆的創造主與神本體顯明"),
    (43, 1, 29, "NT", "Lamb of God", "神的羔羊", "Ἀμνὸς τοῦ Θεοῦ", "Amnos tou Theou", "Sacrificial Lamb taking away the world's sin", "除去世人罪孽的真逾越節羔羊"),
    (43, 6, 35, "NT", "Bread of Life", "生命的糧", "Ἄρτος τῆς ζωῆς", "Artos tēs zōēs", "Spiritual nourishment satisfying eternal hunger", "賜下永生、滿足靈魂飢渴之糧"),
    (43, 8, 12, "NT", "Light of the World", "世界的光", "Φῶς τοῦ κόσμου", "Phōs tou kosmou", "Revealer of truth banishing spiritual darkness", "驅散黑暗、賜下生命之光"),
    (43, 10, 11, "NT", "The Good Shepherd", "好牧人", "Ποιμὴν ὁ καλός", "Poimēn ho kalos", "Lays down His life willingly for His sheep", "甘願為羊捨命的忠誠牧者"),
    (43, 11, 25, "NT", "Resurrection & the Life", "復活與生命", "Ἀνάστασις καὶ ἡ ζωή", "Anastasis kai hē zōē", "Conqueror of death giving eternal life", "勝過死亡、賜下復活生命之主"),
    (43, 14, 6, "NT", "The Way, the Truth & the Life", "道路、真理、生命", "Ἡ ὁδὸς καὶ ἡ ἀλήθεια", "Hē hodos, alētheia, zōē", "Exclusive living bridge to the Father", "通往天父的唯一活路"),
    (43, 15, 1, "NT", "The True Vine", "真葡萄樹", "Ἄμπελος ἡ ἀληθινή", "Ampelos hē alēthinē", "Source of all spiritual fruitfulness", "一切屬靈生命與果實的源頭"),
    (46, 15, 45, "NT", "The Last Adam", "末後的亞當", "Ἔσχατος Ἀδάμ", "Eschatos Adam", "Life-giving head of a redeemed new humanity", "賜生命之靈、新人類的元首"),
    (49, 1, 22, "NT", "Head of the Church", "教會的元首", "Κεφαλὴ τῆς ἐκκλησίας", "Kephalē tēs ekklēsias", "Supreme Lord nourishing & directing His Body", "統管並滋養基督身體的至高元首"),
    (54, 2, 5, "NT", "One Mediator", "唯一的中保", "Εἷς μεσίτης", "Heis mesitēs", "Bridge reconciling holy God and sinful humanity", "使聖潔神與罪人和好的唯一中保"),
    (58, 4, 14, "NT", "Great High Priest", "尊榮的大祭司", "Ἀρχιερεὺς μέγας", "Archiereus megas", "Sympathetic intercessor who entered heaven once for all", "體恤軟弱、一次進入天上聖所的大祭司"),
    (58, 12, 2, "NT", "Founder & Perfecter of Faith", "信心創始成終的主", "Ἀρχηγὸς καὶ τελειωτής", "Archēgos kai teleiōtēs", "Pioneer who blazed the trail and finishes our faith", "開創信心之路並領我們達於完全的主"),
    (62, 2, 1, "NT", "Righteous Advocate (Paraklētos)", "公義的中保（辯護者）", "Παράκλητος", "Paraklētos", "Defends believers before the Father by His atonement", "在父面前以自己代贖為信徒辯護之主"),
    (66, 1, 8, "NT", "Alpha & Omega", "阿拉法與俄梅戛", "Τὸ Ἄλφα καὶ τὸ Ὦ", "To Alpha kai to Ō", "First and Last, Lord of all history", "始與終，掌管萬有與歷史的主"),
    (66, 5, 5, "NT", "Lion of Judah & Slain Lamb", "猶大獅子與被殺羔羊", "Λέων / Ἀρνίον", "Leōn / Arnion", "Conquers not by tyranny but by sacrificial love", "以被殺捨己的愛得勝展開歷史書卷"),
    (66, 19, 16, "NT", "King of Kings & Lord of Lords", "萬王之王、萬主之主", "Βασιλεὺς βασιλέων", "Basileus basileōn", "Supreme sovereign returning in final victory", "榮耀再臨、統管宇宙萬邦的至高君王"),
]

# 6. COVENANTS, FEASTS, OFFERINGS & CHIASMS: (group, b, c, v, name_en, name_tc, detail_en, detail_tc, fulfillment_en, fulfillment_tc, infographic_id)
STRUCTURES = [
    # 6 Major Covenants
    ("Covenant", 1, 9, 9, "Noahic Covenant", "挪亞之約", "Unconditional promise never again to destroy earth by flood; Sign: Rainbow", "無條件應許不再以洪水毀滅全地；記號：彩虹", "Preserves creation stage for redemption history", "保守創造秩序作為救贖歷史舞台", "001_009_009.png"),
    ("Covenant", 1, 15, 18, "Abrahamic Covenant", "亞伯拉罕之約", "Promises land, innumerable offspring & blessing to all nations; Sign: Circumcision", "應許土地、後裔與萬族蒙福；記號：割禮", "Fulfilled in Christ uniting Jew & Gentile by faith (Gal 3)", "在基督裡因信使猶太與外邦同蒙應許（加 3）", "001_015_001.png"),
    ("Covenant", 2, 19, 5, "Mosaic (Sinai) Covenant", "摩西（西奈）之約", "Conditional national covenant with Torah & Tabernacle; Sign: Sabbath", "以律法與會幕治理以色列；記號：安息日", "Fulfilled by Christ's obedience & surpassed by New Covenant", "基督成全律法並以更美新約超越之", "002_020_001.png"),
    ("Covenant", 10, 7, 16, "Davidic Covenant", "大衛之約", "Unconditional promise of an eternal royal house, kingdom & throne", "無條件應許永遠王室、國度與寶座", "Fulfilled in Jesus the Son of David reigning forever (Luke 1:32)", "應驗於大衛子孫耶穌作王直到永遠（路 1:32）", "010_007_001.png"),
    ("Covenant", 24, 31, 31, "New Covenant", "新約（心版之約）", "Law written on hearts, indwelling Spirit & complete forgiveness of sins", "律法刻在心版、聖靈內住、罪愆完全得赦", "Inaugurated by Christ's blood at the Last Supper (Luke 22:20)", "基督於最後晚餐以寶血立定（路 22:20）", "024_031_031.png"),
    ("Covenant", 4, 25, 12, "Priestly Covenant (Phinehas)", "祭司永約（非尼哈）", "Covenant of peace and perpetual priesthood for zealous fidelity", "賞賜平安與永遠祭司職分之約", "Points to Christ's eternal, unblemished priesthood (Heb 7)", "預表基督永恆無瑕的大祭司職分（來 7）", ""),

    # 9 Biblical Feasts
    ("Feast", 3, 23, 5, "Passover (Nisan 14)", "逾越節（尼散月 14 日）", "Commemorates deliverance from Egypt through the blood of the lamb", "記念羔羊血塗門楣、蒙救出離埃及", "Christ our Passover Lamb sacrificed (1 Cor 5:7)", "基督這逾越節羔羊被殺獻祭（林前 5:7）", "003_023_002.png"),
    ("Feast", 3, 23, 6, "Unleavened Bread (Nisan 15–21)", "無酵節（尼散月 15–21 日）", "Seven days eating matzah without leaven", "七日吃無酵餅，除去舊酵", "Christ's sinless burial & pure Christian walk (1 Cor 5:8)", "基督無罪安葬與信徒誠實聖潔生活（林前 5:8）", "003_023_002.png"),
    ("Feast", 3, 23, 10, "Firstfruits (Nisan 16)", "初熟節（尼散月 16 日）", "Waving first barley sheaf before the LORD", "搖初熟大麥禾捆獻與上主", "Christ's resurrection as Firstfruits (1 Cor 15:20)", "基督復活作睡了之人初熟果子（林前 15:20）", "003_023_002.png"),
    ("Feast", 3, 23, 15, "Feast of Weeks / Pentecost", "七七節／五旬節", "50 days after Firstfruits; two leavened wheat loaves", "初熟節後五十日獻兩有酵細麵餅", "Outpouring of the Holy Spirit & birth of Church (Acts 2)", "聖靈降臨澆灌，教會誕生（徒 2）", "003_023_002.png"),
    ("Feast", 3, 23, 24, "Feast of Trumpets (Tishri 1)", "吹角節（提斯利月 1 日）", "Shofar blasts summoning sacred assembly for autumn feasts", "吹角招聚聖會，醒悟迎接秋季大節", "Last trumpet announcing Christ's return (1 Thess 4:16)", "末次號筒吹響宣告主再來（帖前 4:16）", "003_023_002.png"),
    ("Feast", 3, 23, 27, "Day of Atonement (Tishri 10)", "贖罪日（提斯利月 10 日）", "Annual national fasting & high priest entering Most Holy Place", "全國禁食刻苦己心，大祭司入至聖所贖罪", "Christ's once-for-all heavenly atonement (Heb 9:12)", "基督一次獻寶血成全永遠贖罪（來 9:12）", "003_016_001.png"),
    ("Feast", 3, 23, 34, "Feast of Tabernacles (Tishri 15–21)", "住棚節（提斯利月 15–21 日）", "Joyful harvest festival dwelling in temporary booths", "秋收歡慶、住棚記念曠野神同在", "God tabernacling forever with humanity (Rev 21:3)", "神帳幕在人間與蒙贖者永遠同住（啟 21:3）", "003_023_002.png"),
    ("Feast", 17, 9, 26, "Feast of Purim (Adar 14–15)", "普珥節（亞達月 14–15 日）", "Celebrates deliverance from Haman's plot in Persia", "記念波斯時期蒙神護理脫離哈曼陰謀", "Witnesses to God's hidden providence preserving His people", "見證神隱微護理保守聖約子民", "017_001_001.png"),
    ("Feast", 43, 10, 22, "Feast of Dedication / Hanukkah", "修殿節／光明節", "Celebrates 164 BCE Maccabean rededication of the Temple", "記念主前 164 年馬加比潔淨重獻聖殿", "Jesus reveals Himself as the Father's consecrated One (John 10:36)", "耶穌於修殿節宣告自己為父所分別為聖者（約 10:36）", ""),

    # 5 Levitical Offerings
    ("Offering", 3, 1, 3, "Burnt Offering (Olah)", "燔祭", "Entire animal consumed on altar — total devotion & atonement", "全牲焚於壇上——完全奉獻與贖罪", "Christ's total self-surrender to the Father's will (Eph 5:2)", "基督完全順服父旨獻己作馨香祭（弗 5:2）", "003_001_001.png"),
    ("Offering", 3, 2, 1, "Grain Offering (Minchah)", "素祭", "Fine flour, oil & frankincense (no leaven) — gratitude for daily life", "細麵澆油加乳香（無酵）——獻上日常勞苦感恩", "Christ's sinless humanity & life of service", "基督無罪人性與完全服事的生命", "003_001_001.png"),
    ("Offering", 3, 3, 1, "Fellowship / Peace Offering (Shelamim)", "平安祭", "Shared sacred meal between God, priest & worshiper", "神、祭司與獻祭者共享團契聖餐", "Christ our Peace reconciling us to God's table (Eph 2:14)", "基督成為我們的和睦，領我們同坐父筵席（弗 2:14）", "003_001_001.png"),
    ("Offering", 3, 4, 2, "Sin / Purification Offering (Chattat)", "贖罪祭", "Cleanses unintentional sins & purifies sacred space with blood", "以血潔淨誤犯之罪與受玷污聖所", "Christ made sin for us to purify conscience (2 Cor 5:21)", "基督替我們成為罪，潔淨我們良心（林後 5:21）", "003_001_001.png"),
    ("Offering", 3, 5, 15, "Guilt / Reparation Offering (Asham)", "贖愆祭", "Restitution plus 20% penalty for breaches of trust or property", "賠償虧負另加五分之一，修復神人與人際信任", "Christ pays our full moral debt (Isa 53:10)", "基督為我們徹底償清罪債（賽 53:10）", "003_001_001.png"),

    # 16 Major Literary Chiasms
    ("Chiasm", 1, 6, 9, "Flood Narrative Chiasm (Gen 6–9)", "洪水敘事交錯結構（創 6–9）", "Mirror symmetry around exact pivot Gen 8:1: 'And God remembered Noah'", "全段以創 8:1「神記念挪亞」為核心樞紐前後對稱", "Highlights covenant remembrance at the darkest hour", "凸顯神在極深審判中仍記念聖約", "001_006_009.png"),
    ("Chiasm", 1, 11, 1, "Tower of Babel Chiasm (Gen 11:1–9)", "巴別塔鏡像結構（創 11:1–9）", "Pivots on v. 5: 'The LORD came down to see' — humbling human pride", "以第 5 節「上主降臨看看」為中心反轉人類驕傲", "Reversed by Spirit's multilingual unity at Pentecost (Acts 2)", "五旬節聖靈賜多語合一反轉巴別分散", "001_011_001.png"),
    ("Chiasm", 3, 17, 1, "Torah & Leviticus Literary Center", "利未記與五經文學中心", "Day of Atonement (Lev 16) sits at exact center of Leviticus & Pentateuch", "贖罪日（利 16）高居利未記與摩西五經正中心", "Atonement is the beating heart of covenant fellowship", "顯明贖罪乃神人相交之核心", "003_017_001.png"),
    ("Chiasm", 6, 1, 1, "Joshua Conquest & Allotment Frame", "約書亞記征服與分地對稱", "Crossing Jordan & covenant renewal bookend conquest and tribal division", "過約旦立約與示劍更新前後呼應", "Faithful obedience secures promised rest", "憑信順服承受應許安息", ""),
    ("Chiasm", 17, 4, 14, "Esther Providential Reversals", "以斯帖記六重逆轉結構", "Pivots on Esth 6:1 ('That night the king could not sleep')", "以斯 6:1「那夜王睡不著覺」為全書神聖轉折點", "Hidden sovereignty turns death decree into deliverance", "神隱微掌權將滅族之災化為大拯救", "017_004_014.png"),
    ("Chiasm", 19, 8, 4, "Psalm 8 Majesty Envelope", "詩篇第 8 篇首尾呼應結構", "Opens & closes with 'O LORD, our Lord, how majestic is your name'", "首尾以「我們的主啊，你的名在全地何其美」包夾中心人類尊嚴", "Applied to Christ's cosmic headship in Heb 2:6–9", "希伯來書 2:6–9 歸於基督統管萬有", "019_008_004.png"),
    ("Chiasm", 22, 1, 1, "Song of Songs Wedding Centerpiece", "雅歌婚禮中心交錯結構", "Concentric love lyrics pivot on the wedding union (3:6–5:1)", "以婚禮盛典（3:6–5:1）為全卷對稱高峰", "Celebrates covenant faithfulness in marriage", "頌揚聖潔盟約之愛", "022_001_001.png"),
    ("Chiasm", 25, 3, 22, "Lamentations Five-Book Acrostic Arch", "耶利米哀歌五章拱形結構", "Five elegies peak at triple-acrostic Ch. 3:22–24 ('Great is Your faithfulness')", "五篇字母哀歌於第三章中心「你的信實極其廣大」達於高峰", "Hope anchors grief in God's unfailing mercy", "在極深哀痛中以神信實慈愛作錨", "025_003_022.png"),
    ("Chiasm", 27, 2, 4, "Daniel 2–7 Aramaic Chiasm", "但以理書 2–7 章亞蘭文交錯結構", "Ch. 2↔7 (4 Empires), Ch. 3↔6 (Deliverance), Ch. 4↔5 (Proud Kings Humbled)", "2↔7 四帝國、3↔6 烈火與獅坑蒙救、4↔5 驕王降卑", "God's eternal kingdom outlasts every earthly empire", "宣告至高神國度永遠長存", "027_002_004.png"),
    ("Chiasm", 32, 2, 9, "Jonah Symmetric Four Chapters", "約拿書四章對稱結構", "Ch. 1–2 (Call, Flight, Pagans, Prayer) mirrors Ch. 3–4 (Second Call, Nineveh, Prayer)", "1–2 章與 3–4 章平行對照，突顯神廣大憐憫", "Contrasts human narrowness with God's global compassion", "反襯人心狹隘與神愛萬民之廣", "032_002_009.png"),
    ("Chiasm", 40, 13, 1, "Matthew's Five-Discourse Arch", "馬太福音五大講論對稱", "Discourses 1↔5 (Ch 5–7 / 24–25), 2↔4 (Ch 10 / 18), pivot at Ch. 13 Parables", "五大講論以第 13 章天國比喻為中心對稱展開", "Portrays Jesus as the new and greater Moses", "刻畫耶穌為超越摩西的新天國君王", "040_013_001.png"),
    ("Chiasm", 41, 8, 29, "Mark's Two-Half Turning Point", "馬可福音彼得認信樞紐", "Ch. 1–8 ('Who is Jesus?') pivots at 8:29 to Ch. 8–16 ('Way of the Cross')", "前半展現權能，以彼得認信轉向受苦僕人十架路", "True Messiahship is revealed through the cross", "真彌賽亞身分在十架捨命中顯明", "041_001_001.png"),
    ("Chiasm", 43, 1, 1, "Prologue of John Chiasm (John 1:1–18)", "約翰福音序言交錯結構", "Mirrors Word→Creation→Witness→Incarnation, pivoting on v. 12–13 (Children of God)", "以 1:12–13「賜權柄作神兒女」為中心對稱展開", "Purpose of Incarnation is adopting believers into God's family", "道成肉身旨在使信靠者成為神兒女", "043_001_001.png"),
    ("Chiasm", 50, 2, 6, "Christ Hymn V-Curve (Phil 2:6–11)", "腓立比書基督頌降卑升高曲線", "Descends from Form of God → Cross, pivots at 'Therefore God highly exalted Him'", "從神形像降卑至十架死，以「所以神將他升為至高」反轉", "Humility is the royal road of Christian discipleship", "以基督謙卑虛己之心為門徒準則", "050_002_006.png"),
    ("Chiasm", 66, 22, 1, "Canonical Bookends (Gen 1–3 ↔ Rev 21–22)", "全本聖經首尾交錯（創 1–3 ↔ 啟 21–22）", "Creation, Tree of Life, River, Curse & Night in Genesis fully reversed in New Jerusalem", "創世記的創造、生命樹、江河與咒詛在啟示錄完全更新", "Scripture forms one unified redemptive story", "全本六十六卷構成完整統一的救贖大敘事", "066_022_001.png"),
    ("Chiasm", 2, 25, 1, "Tabernacle Sacred Zones Symmetry", "會幕三重聖潔空間對稱", "Outer Court → Holy Place → Most Holy Place (Ark & Mercy Seat)", "外院 → 聖所 → 至聖所（約櫃施恩座）層層推進", "Fulfilled in Christ opening direct access to God (Heb 10:19)", "基督開闢又新又活的路使信徒坦然進至聖所", "002_025_001.png"),
]


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    print("Loading ABT EN/TC/SC + ABT-LXX EN/TC/SC for Dataset 3...")
    en = load_bible("abt_en")
    tc = load_bible("abt_tc")
    sc = load_bible("abt_sc")
    lxx_en = load_bible("lxx_en", ot_only=True)
    lxx_tc = load_bible("lxx_tc", ot_only=True)
    lxx_sc = load_bible("lxx_sc", ot_only=True)

    # 1. Prayers
    prayer_rows = []
    for i, p in enumerate(PRAYERS, 1):
        b, c, v, span, sp_en, sp_tc, genre, set_en, set_tc, pet_en, pet_tc, out_en, out_tc = p
        prayer_rows.append({
            "id": f"PRY_{i:03d}", "book": b, "chapter": c, "verse": v,
            "passage_ref": span,
            "ref_en": ref_str(b, c, v, "en"), "ref_tc": ref_str(b, c, v, "tc"), "ref_sc": ref_str(b, c, v, "sc"),
            "speaker_en": sp_en, "speaker_tc": sp_tc, "speaker_sc": t2s(sp_tc),
            "genre": genre,
            "setting_en": set_en, "setting_tc": set_tc, "setting_sc": t2s(set_tc),
            "petition_en": pet_en, "petition_tc": pet_tc, "petition_sc": t2s(pet_tc),
            "outcome_en": out_en, "outcome_tc": out_tc, "outcome_sc": t2s(out_tc),
            "abt_en": en.get((b, c, v), ""), "abt_tc": tc.get((b, c, v), ""), "abt_sc": sc.get((b, c, v), ""),
        })
    write_tsv(OUT_DIR / "prayers.tsv", prayer_rows)
    write_json(OUT_DIR / "prayers.json", prayer_rows)

    # 2. Miracles
    miracle_rows = []
    for i, m in enumerate(MIRACLES, 1):
        b, c, v, n_en, n_tc, cat, ag_en, ag_tc, pars, loc_en, loc_tc, atlas_id = m
        miracle_rows.append({
            "id": f"MIR_{i:03d}", "book": b, "chapter": c, "verse": v,
            "ref_en": ref_str(b, c, v, "en"), "ref_tc": ref_str(b, c, v, "tc"), "ref_sc": ref_str(b, c, v, "sc"),
            "name_en": n_en, "name_tc": n_tc, "name_sc": t2s(n_tc),
            "category": cat,
            "agent_en": ag_en, "agent_tc": ag_tc, "agent_sc": t2s(ag_tc),
            "parallels": pars,
            "location_en": loc_en, "location_tc": loc_tc, "location_sc": t2s(loc_tc),
            "atlas_map": atlas_id,
            "abt_en": en.get((b, c, v), ""), "abt_tc": tc.get((b, c, v), ""), "abt_sc": sc.get((b, c, v), ""),
        })
    write_tsv(OUT_DIR / "miracles.tsv", miracle_rows)
    write_json(OUT_DIR / "miracles.json", miracle_rows)

    # 3. Parables
    parable_rows = []
    for i, p in enumerate(PARABLES, 1):
        b, c, v, n_en, n_tc, cat, pars, t_en, t_tc, inf_id = p
        parable_rows.append({
            "id": f"PAR_{i:03d}", "book": b, "chapter": c, "verse": v,
            "ref_en": ref_str(b, c, v, "en"), "ref_tc": ref_str(b, c, v, "tc"), "ref_sc": ref_str(b, c, v, "sc"),
            "name_en": n_en, "name_tc": n_tc, "name_sc": t2s(n_tc),
            "category": cat, "parallels": pars,
            "teaching_en": t_en, "teaching_tc": t_tc, "teaching_sc": t2s(t_tc),
            "infographic": inf_id,
            "abt_en": en.get((b, c, v), ""), "abt_tc": tc.get((b, c, v), ""), "abt_sc": sc.get((b, c, v), ""),
        })
    write_tsv(OUT_DIR / "parables.tsv", parable_rows)
    write_json(OUT_DIR / "parables.json", parable_rows)

    # 4. Messianic Prophecies
    proph_rows = []
    for i, pr in enumerate(PROPHECIES, 1):
        ob, oc, ov, nb, nc, nv, th_en, th_tc, s_en, s_tc = pr
        proph_rows.append({
            "id": f"PRO_{i:03d}",
            "ot_book": ob, "ot_chapter": oc, "ot_verse": ov,
            "ot_ref_en": ref_str(ob, oc, ov, "en"), "ot_ref_tc": ref_str(ob, oc, ov, "tc"), "ot_ref_sc": ref_str(ob, oc, ov, "sc"),
            "nt_book": nb, "nt_chapter": nc, "nt_verse": nv,
            "nt_ref_en": ref_str(nb, nc, nv, "en"), "nt_ref_tc": ref_str(nb, nc, nv, "tc"), "nt_ref_sc": ref_str(nb, nc, nv, "sc"),
            "theme_en": th_en, "theme_tc": th_tc, "theme_sc": t2s(th_tc),
            "summary_en": s_en, "summary_tc": s_tc, "summary_sc": t2s(s_tc),
            "ot_abt_en": en.get((ob, oc, ov), ""), "ot_lxx_en": lxx_en.get((ob, oc, ov), ""), "nt_abt_en": en.get((nb, nc, nv), ""),
            "ot_abt_tc": tc.get((ob, oc, ov), ""), "ot_lxx_tc": lxx_tc.get((ob, oc, ov), ""), "nt_abt_tc": tc.get((nb, nc, nv), ""),
            "ot_abt_sc": sc.get((ob, oc, ov), ""), "ot_lxx_sc": lxx_sc.get((ob, oc, ov), ""), "nt_abt_sc": sc.get((nb, nc, nv), ""),
        })
    write_tsv(OUT_DIR / "messianic_prophecies.tsv", proph_rows)
    write_json(OUT_DIR / "messianic_prophecies.json", proph_rows)

    # 5. Names & Titles of God and Christ
    name_rows = []
    for i, nm in enumerate(NAMES_TITLES, 1):
        b, c, v, test, n_en, n_tc, orig, trl, m_en, m_tc = nm
        name_rows.append({
            "id": f"NAM_{i:03d}", "testament": test,
            "book": b, "chapter": c, "verse": v,
            "ref_en": ref_str(b, c, v, "en"), "ref_tc": ref_str(b, c, v, "tc"), "ref_sc": ref_str(b, c, v, "sc"),
            "name_en": n_en, "name_tc": n_tc, "name_sc": t2s(n_tc),
            "original_text": orig, "transliteration": trl,
            "meaning_en": m_en, "meaning_tc": m_tc, "meaning_sc": t2s(m_tc),
            "abt_en": en.get((b, c, v), ""), "abt_tc": tc.get((b, c, v), ""), "abt_sc": sc.get((b, c, v), ""),
        })
    write_tsv(OUT_DIR / "divine_names_titles.tsv", name_rows)
    write_json(OUT_DIR / "divine_names_titles.json", name_rows)

    # 6. Covenants, Feasts, Offerings & Chiasms
    struct_rows = []
    for i, st in enumerate(STRUCTURES, 1):
        grp, b, c, v, n_en, n_tc, d_en, d_tc, f_en, f_tc, inf_id = st
        struct_rows.append({
            "id": f"STR_{i:03d}", "group": grp,
            "book": b, "chapter": c, "verse": v,
            "ref_en": ref_str(b, c, v, "en"), "ref_tc": ref_str(b, c, v, "tc"), "ref_sc": ref_str(b, c, v, "sc"),
            "name_en": n_en, "name_tc": n_tc, "name_sc": t2s(n_tc),
            "detail_en": d_en, "detail_tc": d_tc, "detail_sc": t2s(d_tc),
            "fulfillment_en": f_en, "fulfillment_tc": f_tc, "fulfillment_sc": t2s(f_tc),
            "infographic": inf_id,
            "abt_en": en.get((b, c, v), ""), "abt_tc": tc.get((b, c, v), ""), "abt_sc": sc.get((b, c, v), ""),
        })
    write_tsv(OUT_DIR / "covenants_feasts_chiasms.tsv", struct_rows)
    write_json(OUT_DIR / "covenants_feasts_chiasms.json", struct_rows)

    total = len(prayer_rows) + len(miracle_rows) + len(parable_rows) + len(proph_rows) + len(name_rows) + len(struct_rows)
    readme = f"""# Dataset 3 — Curated Biblical Taxonomies (`ABT`, `ABT-TC` & `ABT-SC`)

Six structured, trilingual (`EN` / `TC` / `SC`) biblical reference tables (**{total}** curated entries in total), each anchored to verbatim `ABT` / `ABT-TC` / `ABT-SC` text and cross-linked to `33_Infographics` and `34_Bible_Atlas`.

| Table | Entries | Key Features |
|---|---:|---|
| [`prayers.tsv`](prayers.tsv) / `.json` | **{len(prayer_rows)}** | Major OT & NT prayers (speaker, setting, genre, petition, outcome) |
| [`miracles.tsv`](miracles.tsv) / `.json` | **{len(miracle_rows)}** | OT, Gospel & Acts miracles (category, agent, parallels, location, `34_Bible_Atlas` map link) |
| [`parables.tsv`](parables.tsv) / `.json` | **{len(parable_rows)}** | OT & Gospel parables (category, parallels, core teaching, `33_Infographics` link) |
| [`messianic_prophecies.tsv`](messianic_prophecies.tsv) / `.json` | **{len(proph_rows)}** | OT prophecy (`ABT` MT + `ABT-LXX`) → NT fulfillment (`ABT`) in EN/TC/SC |
| [`divine_names_titles.tsv`](divine_names_titles.tsv) / `.json` | **{len(name_rows)}** | Names & Titles of God (OT) and Christ (NT) with Hebrew/Greek & transliteration |
| [`covenants_feasts_chiasms.tsv`](covenants_feasts_chiasms.tsv) / `.json` | **{len(struct_rows)}** | 6 Covenants, 9 Feasts, 5 Levitical Offerings & 16 Major Literary Chiasms |
| **Total** | **{total}** | Available in TSV, JSON, and unified `accordbible_study_datasets.sqlite` |
"""
    (OUT_DIR / "README.md").write_text(readme, encoding="utf-8")
    print(f"Dataset 3 built: {total} curated taxonomy entries across 6 tables.")


if __name__ == "__main__":
    main()
