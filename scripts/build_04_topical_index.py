#!/usr/bin/env python3
"""
Dataset 4: Modern Trilingual Topical Index & Cross-Reference Graph (EN/TC/SC)
A modern replacement for 19th-century Nave's Topical Bible across 6 domains and
60 curated Bible-study topics, enriched with verbatim ABT / ABT-TC / ABT-SC text,
ABT typed study-note counts, and links to 33_Infographics & 34_Bible_Atlas.
"""

import collections
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (
    ROOT_DIR, load_bible, load_note_counts, load_visual_indexes,
    ref_str, t2s, write_json, write_tsv,
)

OUT_DIR = ROOT_DIR / "04_topical_index"

DOMAINS = {
    "theology": ("Theology & Doctrine", "神學與教義"),
    "salvation": ("Gospel & Salvation", "福音與救恩"),
    "formation": ("Spiritual Formation & Worship", "靈命塑造與敬拜"),
    "ethics": ("Character, Justice & Ethics", "品格、公義與倫理"),
    "pastoral": ("Life Situations & Pastoral Care", "人生處境與牧養關懷"),
    "church": ("Community, Family & Mission", "教會群體、家庭與宣教"),
}

# (slug, domain_key, title_en, title_tc, summary_en, summary_tc, related_slugs, verses[(b,c,v), ...])
TOPICS = [
    # 1. THEOLOGY & DOCTRINE (10)
    ("god_character", "theology", "Character & Attributes of God", "神的屬性與慈愛信實",
     "Yahweh's self-revelation as compassionate, gracious, holy, faithful, and just.",
     "神自我啟示為有憐憫、有恩典、聖潔、信實且公義的創造主。",
     ["holiness", "love_of_god", "sovereignty"],
     [(2,34,6),(5,6,4),(19,103,8),(19,139,1),(19,145,8),(23,6,3),(25,3,22),(33,7,18),(62,4,8),(62,1,5)]),
    ("creation", "theology", "Creation & Stewardship of Earth", "創造與大地管家職分",
     "God speaks the cosmos into ordered beauty and entrusts humanity to cultivate and care for it.",
     "神以話語創造井然有序的美好世界，並託付人類修理看守大地。",
     ["image_of_god", "sabbath", "sovereignty"],
     [(1,1,1),(1,1,27),(1,1,31),(1,2,15),(19,19,1),(19,24,1),(19,104,24),(43,1,3),(51,1,16),(66,4,11)]),
    ("image_of_god", "theology", "Image of God & Human Dignity", "神的形像與人的尊嚴",
     "Every human being bears God's image—grounding equality, sacredness of life, and vocation.",
     "人人都按神的形像受造，奠定生命神聖、平等與使命的根基。",
     ["creation", "justice", "love_neighbor"],
     [(1,1,26),(1,1,27),(1,9,6),(19,8,4),(19,139,14),(44,17,26),(48,3,28),(51,3,10),(59,3,9),(47,3,18)]),
    ("scripture", "theology", "Scripture & the Word of God", "聖經與神的話語",
     "God-breathed Scripture illuminates, convicts, equips, and endures forever.",
     "神所默示的聖經光照引領、裝備聖徒並永遠長存。",
     ["wisdom", "truth", "discipleship"],
     [(5,8,3),(6,1,8),(19,19,7),(19,119,105),(23,40,8),(23,55,11),(40,24,35),(55,3,16),(58,4,12),(61,1,21)]),
    ("trinity", "theology", "Father, Son & Holy Spirit", "聖父、聖子與聖靈",
     "The one living God revealed in harmonious fellowship as Father, Son, and Spirit.",
     "獨一真神在救贖大工中顯明為聖父、聖子、聖靈的榮耀合一。",
     ["christ_deity", "holy_spirit", "god_character"],
     [(1,1,2),(23,48,16),(40,3,16),(40,28,19),(43,14,16),(43,15,26),(45,8,9),(47,13,13),(49,1,3),(60,1,2)]),
    ("christ_deity", "theology", "Person & Supremacy of Christ", "基督的神性與至高主權",
     "Jesus Christ is the eternal Word made flesh, Creator, Savior, and Lord of all.",
     "耶穌基督是道成肉身的太初之道、萬有創造主、救贖主與教會元首。",
     ["trinity", "atonement", "resurrection"],
     [(23,9,6),(43,1,1),(43,1,14),(43,8,58),(43,14,6),(43,20,28),(50,2,6),(51,1,15),(58,1,3),(66,1,8)]),
    ("holy_spirit", "theology", "The Holy Spirit & Spiritual Gifts", "聖靈的同在、更新與恩賜",
     "The Spirit empowers creation, rebirth, sanctification, unity, and bold witness.",
     "聖靈賜下重生、內住更新、果子恩賜與放膽見證的大能。",
     ["trinity", "sanctification", "mission"],
     [(26,36,27),(29,2,28),(38,4,6),(43,14,26),(43,16,13),(44,1,8),(44,2,4),(45,8,11),(46,12,4),(48,5,22)]),
    ("sovereignty", "theology", "God's Sovereignty & Providence", "神的主權與護理",
     "God governs history and turns even human evil toward redemptive good.",
     "神掌管歷史萬有，甚至能將人的惡意轉化為救贖美意。",
     ["god_character", "hope", "suffering"],
     [(1,50,20),(18,42,2),(19,103,19),(19,115,3),(20,16,9),(23,46,9),(27,2,21),(45,8,28),(49,1,11),(66,19,6)]),
    ("holiness", "theology", "Holiness & Purity", "聖潔與分別為聖",
     "God's transcendent moral purity calls His redeemed people to set-apart devotion.",
     "神至聖純全的本性呼召蒙贖子民在日常中活出分別為聖的生命。",
     ["god_character", "sanctification", "worship"],
     [(2,15,11),(3,19,2),(19,24,3),(23,6,3),(40,5,8),(45,12,1),(47,7,1),(52,4,3),(58,12,14),(60,1,15)]),
    ("covenant", "theology", "Covenant & God's Faithfulness", "聖約與神的信實",
     "God binds Himself to His people through unbreakable covenant promises culminating in Christ.",
     "神藉永不廢棄的聖約應許與子民連合，並在基督寶血新約中達於完備。",
     ["god_character", "grace", "kingdom_of_god"],
     [(1,9,9),(1,15,18),(2,19,5),(5,7,9),(10,7,16),(19,89,3),(24,31,31),(42,22,20),(48,3,29),(58,8,6)]),

    # 2. GOSPEL & SALVATION (10)
    ("sin_fall", "salvation", "Sin, Brokenness & Human Need", "罪惡、墮落與人的需要",
     "Humanity's rebellion against God fractures our relationship with God, others, and creation.",
     "人類背離神使神人、人際與受造界關係破裂，普世皆需救恩。",
     ["repentance", "grace", "atonement"],
     [(1,3,6),(1,6,5),(19,51,5),(23,53,6),(23,59,2),(24,17,9),(45,3,23),(45,5,12),(45,6,23),(62,1,8)]),
    ("grace", "salvation", "Grace & Unmerited Favor", "恩典與白白賜下的救恩",
     "Salvation is God's free gift in Christ—received by faith, never earned by human merit.",
     "救恩是神在基督裡白白賜下的禮物，本乎恩、因著信，非出於功德。",
     ["faith", "justification", "mercy"],
     [(2,34,6),(43,1,16),(44,15,11),(45,3,24),(45,5,20),(45,11,6),(47,12,9),(49,2,8),(56,2,11),(58,4,16)]),
    ("faith", "salvation", "Faith & Trust in God", "信心與全心信靠",
     "Wholehearted reliance on God's character and Christ's finished work.",
     "全心倚靠神的信實本性與基督已經成就的救贖大工。",
     ["grace", "justification", "obedience"],
     [(1,15,6),(35,2,4),(41,9,23),(43,3,16),(45,1,17),(45,10,17),(48,2,20),(58,11,1),(58,11,6),(59,2,17)]),
    ("repentance", "salvation", "Repentance & Returning to God", "悔改與回轉歸向神",
     "Turning away from sin with a renewed mind and heart toward God's mercy.",
     "離棄罪惡、心思意念更新，謙卑轉向神豐富的憐憫。",
     ["forgiveness", "sin_fall", "humility"],
     [(14,7,14),(19,51,10),(23,55,7),(26,18,30),(29,2,13),(40,4,17),(42,15,7),(44,2,38),(44,3,19),(61,3,9)]),
    ("atonement", "salvation", "The Cross & Atonement", "十字架與代贖大工",
     "Christ's sacrificial death bears our sin, defeats evil, and reconciles us to God.",
     "基督在十架上捨命代贖、勝過罪與死，使我們與神和好。",
     ["grace", "forgiveness", "resurrection"],
     [(2,12,13),(3,17,11),(23,53,5),(41,10,45),(43,1,29),(45,3,25),(45,5,8),(47,5,21),(51,1,20),(60,2,24)]),
    ("justification", "salvation", "Justification & Righteousness", "因信稱義與神的義",
     "God declares believers righteous through union with Christ, ending condemnation.",
     "神因信宣告信徒在基督裡稱義，從此不再定罪並與神相和。",
     ["grace", "faith", "atonement"],
     [(1,15,6),(23,61,10),(24,23,6),(45,3,21),(45,4,5),(45,5,1),(45,8,1),(46,1,30),(48,2,16),(50,3,9)]),
    ("forgiveness", "salvation", "Forgiveness & Reconciliation", "赦免與和好",
     "God removes our guilt as far as east is from west and calls us to forgive one another.",
     "神使我們的過犯離我們如同東離西，並呼召我們彼此饒恕和好。",
     ["repentance", "mercy", "peacemaking"],
     [(19,32,1),(19,103,12),(23,1,18),(23,43,25),(33,7,19),(40,6,14),(40,18,21),(47,5,18),(49,4,32),(62,1,9)]),
    ("resurrection", "salvation", "Resurrection & Eternal Life", "復活大能與永生盼望",
     "Christ's bodily resurrection conquers death and guarantees believers' imperishable future.",
     "基督肉身復活徹底擊敗死亡，保證信徒將來榮耀不朽的復活。",
     ["hope", "christ_deity", "new_creation"],
     [(18,19,25),(23,25,8),(27,12,2),(40,28,6),(43,11,25),(44,2,24),(45,6,4),(46,15,20),(50,3,10),(60,1,3)]),
    ("kingdom_of_god", "salvation", "The Kingdom of God", "神的國度（天國）",
     "God's redemptive reign inaugurated in Jesus and consummated in the New Creation.",
     "神救贖的掌權在耶穌裡臨到人間，並將於新天新地達於圓滿。",
     ["new_creation", "mission", "discipleship"],
     [(19,145,13),(27,2,44),(40,5,3),(40,6,33),(41,1,15),(42,17,21),(43,3,3),(45,14,17),(51,1,13),(66,11,15)]),
    ("new_creation", "salvation", "New Creation & Second Coming", "新天新地與主再來",
     "God will wipe away every tear and dwell forever with redeemed humanity in a renewed cosmos.",
     "神必擦去一切眼淚，在新天新地裡與蒙贖人類永遠同住。",
     ["hope", "resurrection", "kingdom_of_god"],
     [(23,65,17),(43,14,2),(44,1,11),(45,8,21),(47,5,17),(52,4,16),(61,3,13),(66,21,1),(66,21,4),(66,22,20)]),

    # 3. SPIRITUAL FORMATION & WORSHIP (10)
    ("prayer", "formation", "Prayer & Intercession", "禱告、祈求與代禱",
     "Honest communion with our Heavenly Father in praise, confession, petition, and intercession.",
     "以頌讚、認罪、祈求與代禱與天父建立真實親密的交通。",
     ["worship", "fasting", "anxiety_peace"],
     [(14,7,14),(19,145,18),(24,33,3),(40,6,9),(40,7,7),(42,18,1),(43,15,7),(50,4,6),(52,5,17),(59,5,16)]),
    ("worship", "formation", "Worship, Praise & Thanksgiving", "敬拜、讚美與感恩",
     "Whole-life devotion to God in spirit and truth, overflowing in joyful gratitude.",
     "以心靈和誠實敬拜神，並以喜樂感恩獻上全人活祭。",
     ["prayer", "gratitude", "joy"],
     [(19,95,1),(19,100,4),(19,150,6),(23,12,4),(43,4,24),(45,12,1),(49,5,19),(51,3,16),(58,12,28),(66,5,12)]),
    ("sabbath", "formation", "Sabbath & Spiritual Rest", "安息日與靈裡安息",
     "Ceasing anxious toil to delight in God's finished work and receive rest in Christ.",
     "放下焦慮勞碌，享受神創造與救贖的完工，並在基督裡得真安息。",
     ["creation", "worship", "anxiety_peace"],
     [(1,2,2),(2,20,8),(2,31,13),(5,5,15),(19,23,2),(19,62,1),(23,58,13),(40,11,28),(41,2,27),(58,4,9)]),
    ("discipleship", "formation", "Discipleship & Following Christ", "作主門徒與背起十架",
     "Lifelong apprenticeship to Jesus in self-denial, obedience, and love.",
     "一生跟隨耶穌，在捨己、順服真道與彼此相愛中效法主。",
     ["obedience", "sanctification", "mission"],
     [(40,16,24),(40,28,19),(42,9,23),(42,14,27),(43,8,31),(43,13,35),(43,15,8),(48,2,20),(50,3,14),(55,2,2)]),
    ("sanctification", "formation", "Sanctification & Spiritual Growth", "成聖與屬靈生命成長",
     "Progressive transformation into Christ's likeness through the Word and the Spirit.",
     "藉著真道與聖靈的大能，生命日漸更新肖像基督。",
     ["holy_spirit", "holiness", "discipleship"],
     [(43,17,17),(45,8,29),(45,12,2),(47,3,18),(48,5,22),(49,4,22),(50,1,6),(51,3,1),(52,5,23),(61,1,5)]),
    ("obedience", "formation", "Obedience & Surrender", "順服與委身",
     "Loving response to God's grace expressed in faithful action rather than hollow ritual.",
     "以忠誠行動回應神的大愛，勝過外在空洞的宗教形式。",
     ["faith", "discipleship", "love_of_god"],
     [(5,10,12),(6,24,15),(9,15,22),(19,119,1),(40,7,21),(42,6,46),(43,14,15),(44,5,29),(59,1,22),(62,5,3)]),
    ("wisdom", "formation", "Biblical Wisdom & Discernment", "聖經智慧與屬靈分辨",
     "Skillful, God-fearing living that aligns daily choices with God's moral order.",
     "根植於敬畏上主的智慧生活，使日常抉擇合乎神的心意。",
     ["scripture", "humility", "speech"],
     [(11,3,9),(18,28,28),(19,90,12),(20,1,7),(20,3,5),(20,4,7),(21,12,13),(46,1,24),(59,1,5),(59,3,17)]),
    ("spiritual_warfare", "formation", "Spiritual Warfare & Temptation", "屬靈爭戰與勝過試探",
     "Standing firm against temptation and spiritual darkness in the armor of God.",
     "穿戴神所賜的全副軍裝，靠主剛強抵擋試探與黑暗權勢。",
     ["prayer", "scripture", "perseverance"],
     [(1,4,7),(40,4,4),(40,26,41),(46,10,13),(47,10,4),(49,6,10),(49,6,13),(59,1,14),(59,4,7),(60,5,8)]),
    ("gratitude", "formation", "Gratitude & Contentment", "感恩與知足的秘訣",
     "Cultivating a thankful heart that trusts God's sufficiency in plenty or want.",
     "操練凡事謝恩的心，在豐足或缺乏中皆靠主學會知足。",
     ["worship", "joy", "stewardship"],
     [(13,16,34),(19,103,2),(19,107,1),(19,136,1),(50,4,11),(51,3,15),(52,5,18),(54,6,6),(58,13,5),(58,13,15)]),
    ("fasting", "formation", "Fasting & Humble Seeking", "禁食與謙卑尋求神",
     "Humble self-denial joined with prayer and justice to seek God's face.",
     "以謙卑克己配合禱告與行公義，專心尋求神的面。",
     ["prayer", "repentance", "humility"],
     [(15,8,23),(16,1,4),(17,4,16),(23,58,6),(27,9,3),(29,2,12),(40,4,2),(40,6,16),(44,13,2),(44,14,23)]),

    # 4. CHARACTER, JUSTICE & ETHICS (10)
    ("love_of_god", "ethics", "Love of God & Loving One Another", "神的愛與彼此相愛",
     "Self-giving agape love—rooted in God's nature—is the supreme mark of Christ's disciples.",
     "根源於神本性的捨己之愛，是基督門徒最鮮明的記號。",
     ["love_neighbor", "god_character", "mercy"],
     [(5,6,5),(22,8,6),(40,22,37),(43,3,16),(43,13,34),(45,8,38),(46,13,4),(46,13,13),(62,4,8),(62,4,19)]),
    ("love_neighbor", "ethics", "Love of Neighbor, Hospitality & Enemies", "愛鄰舍、接待客旅與愛仇敵",
     "Active compassion toward strangers, outcasts, and even enemies reflects our Father's heart.",
     "以實際憐憫善待鄰舍、客旅甚至仇敵，活出天父的慈愛。",
     ["love_of_god", "justice", "peacemaking"],
     [(3,19,18),(3,19,34),(40,5,44),(40,7,12),(42,10,27),(45,12,13),(45,12,20),(48,5,14),(58,13,2),(60,4,9)]),
    ("justice", "ethics", "Biblical Justice & Care for the Poor", "聖經公義與關顧貧弱",
     "Defending the orphan, widow, immigrant, and poor is inseparable from true worship.",
     "維護孤兒寡婦、寄居者與貧困者的公義，是真實敬拜不可分割的一環。",
     ["mercy", "image_of_god", "stewardship"],
     [(5,10,18),(19,82,3),(20,14,31),(20,31,8),(23,1,17),(23,58,6),(30,5,24),(33,6,8),(40,25,40),(59,1,27)]),
    ("mercy", "ethics", "Mercy & Compassion", "憐憫與慈心",
     "Tender action that enters others' suffering and lifts their burden.",
     "動慈心進入受苦者處境並實際伸手扶持。",
     ["grace", "justice", "forgiveness"],
     [(19,145,9),(25,3,22),(28,6,6),(33,6,8),(40,5,7),(40,9,13),(42,6,36),(42,10,37),(51,3,12),(59,2,13)]),
    ("humility", "ethics", "Humility & Servant Leadership", "謙卑與僕人式領導",
     "Counting others more significant than ourselves, following Christ who washed feet.",
     "看別人比自己強，效法彎腰洗腳的僕人君王基督。",
     ["leadership", "wisdom", "love_neighbor"],
     [(4,12,3),(20,11,2),(20,16,18),(23,57,15),(33,6,8),(40,20,26),(42,14,11),(43,13,14),(50,2,3),(60,5,5)]),
    ("truth", "ethics", "Truth, Integrity & Honesty", "真理、誠實與正直",
     "Living transparently without deceit before God and neighbors.",
     "在神與人面前表裡如一、摒棄虛謊詭詐。",
     ["speech", "scripture", "justice"],
     [(2,20,16),(19,15,1),(20,10,9),(20,12,22),(38,8,16),(40,5,37),(43,8,32),(43,14,6),(49,4,25),(64,1,4)]),
    ("speech", "ethics", "Power of the Tongue & Wise Speech", "言語的力量與智慧口舌",
     "Words hold the power of life and death—use speech to heal, bless, and build up.",
     "生死在舌頭權下，當以恩言醫治、造就與祝福人。",
     ["wisdom", "truth", "peacemaking"],
     [(19,19,14),(19,141,3),(20,12,18),(20,15,1),(20,18,21),(40,12,36),(49,4,29),(51,4,6),(59,1,19),(59,3,5)]),
    ("peacemaking", "ethics", "Peacemaking & Conflict Resolution", "使人和睦與化解衝突",
     "Actively pursuing reconciliation and gentle restoration in broken relationships.",
     "主動追求和好與溫柔挽回，成為神國使人和睦的兒女。",
     ["forgiveness", "love_neighbor", "unity"],
     [(19,34,14),(20,15,1),(20,17,9),(40,5,9),(40,5,23),(40,18,15),(45,12,18),(45,14,19),(49,4,3),(59,3,18)]),
    ("stewardship", "ethics", "Stewardship, Work & Generosity", "管家職分、工作與慷慨奉獻",
     "Honoring God through diligent labor and cheerful, generous sharing of resources.",
     "以殷勤誠實作工與甘心樂意捐輸榮耀賜萬物的主。",
     ["justice", "gratitude", "creation"],
     [(1,2,15),(13,29,14),(20,3,9),(20,11,25),(39,3,10),(40,6,21),(44,20,35),(47,9,7),(51,3,23),(54,6,17)]),
    ("self_control", "ethics", "Self-Control, Patience & Gentleness", "節制、忍耐與溫柔",
     "Spirit-produced mastery over anger, cravings, and impulsiveness.",
     "靠聖靈治服怒氣、私慾與急躁，結出忍耐節制美果。",
     ["holy_spirit", "speech", "wisdom"],
     [(20,14,29),(20,16,32),(20,25,28),(21,7,8),(46,9,25),(48,5,23),(49,4,2),(55,1,7),(56,2,12),(59,1,19)]),

    # 5. LIFE SITUATIONS & PASTORAL CARE (10)
    ("suffering", "pastoral", "Suffering, Trials & God's Presence", "苦難、試煉與神同在",
     "God meets His people inside pain, refining faith and promising eternal glory.",
     "神在苦難中與子民同行，煉淨信心並賜下極重無比的永恆榮耀。",
     ["lament", "comfort", "perseverance"],
     [(18,1,21),(18,23,10),(19,34,18),(23,43,2),(43,16,33),(45,5,3),(45,8,18),(47,4,17),(59,1,2),(60,4,12)]),
    ("anxiety_peace", "pastoral", "Anxiety, Fear & God's Peace", "勝過焦慮恐懼得享真平安",
     "Casting every care on a loving Father replaces worry with supernatural peace.",
     "將一切憂慮卸給顧念我們的天父，得享超越理解的真平安。",
     ["prayer", "comfort", "hope"],
     [(6,1,9),(19,23,4),(19,27,1),(19,56,3),(23,26,3),(23,41,10),(40,6,25),(43,14,27),(50,4,6),(60,5,7)]),
    ("comfort", "pastoral", "Comfort in Grief & Loss", "哀傷失落中的安慰",
     "The God of all comfort draws near to the brokenhearted and treasures every tear.",
     "賜各樣安慰的神親近傷心的人，並將我們的眼淚裝在皮袋裡。",
     ["suffering", "lament", "hope"],
     [(19,23,4),(19,30,5),(19,34,18),(19,56,8),(19,147,3),(23,40,1),(23,61,2),(40,5,4),(47,1,3),(66,21,4)]),
    ("lament", "pastoral", "Honest Lament & Wrestling with God", "誠實哀訴與向神傾心吐意",
     "Scripture welcomes raw, faithful cries of 'How long?' on the journey back to trust.",
     "聖經接納信徒誠實呼喊「要到幾時」，在哀告中重新錨定信靠。",
     ["suffering", "prayer", "comfort"],
     [(18,3,1),(19,13,1),(19,22,1),(19,42,5),(19,62,8),(19,77,7),(25,3,21),(35,1,2),(35,3,17),(40,27,46)]),
    ("hope", "pastoral", "Living Hope & Future Assurance", "活潑盼望與永恆確據",
     "Biblical hope is not wishful thinking, but confident expectation anchored in the risen Christ.",
     "聖經的盼望絕非空想，而是扎根於復活基督的堅定確據。",
     ["resurrection", "new_creation", "perseverance"],
     [(19,33,22),(19,42,11),(23,40,31),(24,29,11),(25,3,24),(45,5,5),(45,15,13),(58,6,19),(60,1,3),(62,3,2)]),
    ("joy", "pastoral", "Joy in the Lord", "靠主常常喜樂",
     "Deep-rooted gladness flowing from God's presence regardless of shifting circumstances.",
     "源自神同在與救恩的深層喜樂，不隨外在順逆環境搖動。",
     ["gratitude", "worship", "hope"],
     [(16,8,10),(19,16,11),(19,30,5),(19,126,5),(35,3,18),(42,2,10),(43,15,11),(45,14,17),(50,4,4),(60,1,8)]),
    ("perseverance", "pastoral", "Perseverance & Running the Race", "堅忍到底與奔跑天路",
     "Fixing our eyes on Jesus to endure faithfully without growing weary in doing good.",
     "仰望為信心創始成終的耶穌，行善不喪志、堅忍奔跑到底。",
     ["suffering", "hope", "spiritual_warfare"],
     [(23,40,31),(40,24,13),(45,5,3),(46,15,58),(48,6,9),(55,4,7),(58,10,36),(58,12,1),(59,1,12),(66,2,10)]),
    ("guidance", "pastoral", "Guidance, Calling & God's Will", "神的引領、呼召與旨意",
     "Discerning God's path through Scripture, Spirit wisdom, wise counsel, and surrendered obedience.",
     "藉聖經、聖靈智慧、敬虔忠告與順服之心分辨神的引領與旨意。",
     ["wisdom", "prayer", "obedience"],
     [(19,25,4),(19,32,8),(19,37,23),(19,119,105),(20,3,5),(20,16,9),(23,30,21),(45,12,2),(49,2,10),(59,1,5)]),
    ("healing", "pastoral", "Healing, Wholeness & Restoration", "醫治、整全與恢復",
     "God cares for broken bodies, minds, and communities—pointing to final resurrection wholeness.",
     "神關懷破碎的身心與群體，施行醫治並指向終極復活整全。",
     ["comfort", "prayer", "new_creation"],
     [(2,15,26),(19,103,3),(19,147,3),(23,53,5),(24,17,14),(39,4,2),(40,4,23),(41,5,34),(59,5,14),(66,22,2)]),
    ("courage", "pastoral", "Courage & Boldness in Witness", "剛強壯膽與無畏見證",
     "Courage flows from God's unfailing promise: 'I will never leave you nor forsake you.'",
     "真正的勇氣源自神永不撇棄的同在應許：「我總不撇下你」。",
     ["anxiety_peace", "mission", "perseverance"],
     [(5,31,6),(6,1,9),(19,27,1),(19,46,1),(20,28,1),(23,41,10),(44,4,13),(44,4,29),(55,1,7),(58,13,6)]),

    # 6. COMMUNITY, FAMILY & MISSION (10)
    ("church_body", "church", "The Church as the Body of Christ", "教會——基督的身體與聖殿",
     "Jew and Gentile united in one Spirit-indwelt family where every member matters.",
     "猶太與外邦在基督裡合而為一，同作聖靈居住的身體與大家庭。",
     ["unity", "holy_spirit", "fellowship"],
     [(40,16,18),(44,2,42),(45,12,4),(46,3,16),(46,12,12),(49,2,19),(49,4,11),(51,1,18),(58,10,25),(60,2,9)]),
    ("unity", "church", "Unity in Diversity", "在基督裡的多元合一",
     "One Lord, one faith, one Spirit uniting people of every tribe, tongue, and nation.",
     "一主、一信、一靈將各族各方各民在基督裡聯結為一。",
     ["church_body", "peacemaking", "love_of_god"],
     [(19,133,1),(43,17,21),(45,15,5),(46,1,10),(46,12,13),(48,3,28),(49,4,3),(50,2,2),(51,3,14),(66,7,9)]),
    ("fellowship", "church", "Fellowship, Encouragement & Bearing Burdens", "團契相交、彼此勸勉與擔當重擔",
     "Walking together in transparent confession, mutual encouragement, and shared generosity.",
     "在真誠認罪、彼此激勵與互相擔當重擔中同走天路。",
     ["church_body", "love_neighbor", "hospitality"],
     [(20,27,17),(21,4,9),(44,2,44),(45,12,15),(48,6,2),(52,5,11),(58,3,13),(58,10,24),(59,5,16),(62,1,7)]),
    ("marriage", "church", "Marriage & Covenant Fidelity", "婚姻與盟約忠貞",
     "Lifelong covenant union of mutual love, respect, and faithfulness mirroring Christ and His Church.",
     "一生忠貞、彼此相愛敬重的聖潔盟約，映照基督與教會的愛。",
     ["family", "love_of_god", "covenant"],
     [(1,2,24),(20,5,18),(20,18,22),(22,8,6),(39,2,15),(40,19,5),(46,7,3),(49,5,25),(49,5,33),(58,13,4)]),
    ("family", "church", "Family, Parenting & Generations", "家庭、教養兒女與世代傳承",
     "Passing down God's deeds and love faithfully from one generation to the next.",
     "將上主大能作為與愛心代代相傳，建立敬畏神的家庭。",
     ["marriage", "wisdom", "love_neighbor"],
     [(5,6,6),(6,24,15),(19,78,4),(19,127,3),(20,22,6),(20,31,10),(49,6,1),(49,6,4),(51,3,20),(55,1,5)]),
    ("leadership", "church", "Godly Leadership & Shepherding", "敬虔領導與牧養群羊",
     "Leading not by domination or greed, but by integrity, humility, and sacrificial example.",
     "不轄制、不貪財，乃以正直品格、謙卑榜樣甘心牧養神的群羊。",
     ["humility", "church_body", "wisdom"],
     [(2,18,21),(15,7,10),(19,78,72),(26,34,11),(40,20,26),(43,21,15),(44,20,28),(54,3,1),(56,1,7),(60,5,2)]),
    ("mission", "church", "Global Mission & Evangelism", "普世宣教與大使命",
     "God's redemptive heart from Genesis 12 to Revelation 7 reaches every nation and language.",
     "從創世記十二章到啟示錄七章，神的心意始終要使萬族萬民蒙福歸主。",
     ["kingdom_of_god", "holy_spirit", "courage"],
     [(1,12,3),(19,67,2),(19,96,3),(23,49,6),(40,28,19),(42,24,47),(43,20,21),(44,1,8),(45,10,14),(66,7,9)]),
    ("citizenship", "church", "Faith, Civic Responsibility & Dual Citizenship", "信仰、公民責任與天國國民",
     "Seeking the welfare of our earthly city while holding supreme allegiance to Christ.",
     "求所居之城平安並尊重秩序，同時單單效忠天上永恆國度。",
     ["justice", "peacemaking", "kingdom_of_god"],
     [(24,29,7),(27,3,17),(40,22,21),(44,5,29),(45,13,1),(45,13,7),(50,3,20),(54,2,1),(56,3,1),(60,2,13)]),
    ("baptism_supper", "church", "Baptism & the Lord's Supper", "洗禮與主餐（聖餐）",
     "Visible signs of union with Christ in His death, burial, resurrection, and covenant meal.",
     "與基督同死、同埋葬、同復活及同領新約聖餐的恩典記號。",
     ["atonement", "resurrection", "church_body"],
     [(40,26,26),(40,28,19),(42,22,19),(44,2,38),(44,2,42),(45,6,4),(46,10,16),(46,11,23),(48,3,27),(51,2,12)]),
    ("hospitality", "church", "Hospitality & Welcoming the Stranger", "慷慨接待與關懷客旅",
     "Opening home and table as a tangible expression of God's welcoming grace.",
     "敞開家門與餐桌接待客旅同工，具體活出神接納人的恩典。",
     ["love_neighbor", "fellowship", "stewardship"],
     [(1,18,2),(3,19,34),(5,10,19),(18,31,32),(40,25,35),(42,14,13),(45,12,13),(58,13,2),(60,4,9),(64,1,8)]),
]


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    print("Loading ABT EN/TC/SC, Notes counts, and Visual indexes for Dataset 4...")
    en = load_bible("abt_en")
    tc = load_bible("abt_tc")
    sc = load_bible("abt_sc")
    note_counts = load_note_counts()
    _, inf_bcv, _, atl_bcv = load_visual_indexes()

    rows = []
    xrefs = []
    topic_meta = []
    domain_counts = collections.Counter()

    for idx, t in enumerate(TOPICS, 1):
        slug, dkey, t_en, t_tc, s_en, s_tc, rels, verses = t
        tid = f"TOP_{idx:03d}"
        d_en, d_tc = DOMAINS[dkey]
        d_sc = t2s(d_tc)
        t_sc = t2s(t_tc)
        s_sc = t2s(s_tc)
        domain_counts[d_en] += 1

        topic_meta.append({
            "topic_id": tid, "slug": slug,
            "domain_en": d_en, "domain_tc": d_tc, "domain_sc": d_sc,
            "topic_en": t_en, "topic_tc": t_tc, "topic_sc": t_sc,
            "summary_en": s_en, "summary_tc": s_tc, "summary_sc": s_sc,
            "related_topics": rels,
            "verse_count": len(verses),
        })

        for rslug in rels:
            xrefs.append({
                "source_slug": slug, "target_slug": rslug,
                "source_topic_en": t_en, "source_topic_tc": t_tc, "source_topic_sc": t_sc,
            })

        for rank, (b, c, v) in enumerate(verses, 1):
            ae = en.get((b, c, v), "")
            if not ae:
                raise ValueError(f"Missing verse ({b},{c},{v}) in topic {slug}")
            rows.append({
                "topic_id": tid, "slug": slug,
                "domain_en": d_en, "domain_tc": d_tc, "domain_sc": d_sc,
                "topic_en": t_en, "topic_tc": t_tc, "topic_sc": t_sc,
                "summary_en": s_en, "summary_tc": s_tc, "summary_sc": s_sc,
                "rank": rank,
                "book": b, "chapter": c, "verse": v,
                "ref_en": ref_str(b, c, v, "en"),
                "ref_tc": ref_str(b, c, v, "tc"),
                "ref_sc": ref_str(b, c, v, "sc"),
                "abt_en": ae,
                "abt_tc": tc.get((b, c, v), ""),
                "abt_sc": sc.get((b, c, v), ""),
                "abt_note_count": note_counts.get((b, c, v), 0),
                "infographic": inf_bcv.get((b, c, v), ""),
                "atlas_map": atl_bcv.get((b, c, v), ""),
                "related_topics": ",".join(rels),
            })

    write_tsv(OUT_DIR / "topical_index.tsv", rows)
    write_json(OUT_DIR / "topical_index.json", {"topics": topic_meta, "entries": rows})
    write_tsv(OUT_DIR / "topic_cross_references.tsv", xrefs)

    readme = [
        "# Dataset 4 — Modern Trilingual Topical Index & Cross-Reference Graph (`ABT`, `ABT-TC` & `ABT-SC`)",
        "",
        f"A clean, modern replacement for 19th-century *Nave's Topical Bible* covering **{len(TOPICS)} curated Bible-study topics** across **6 domains** (**{len(rows)}** curated verse entries and **{len(xrefs)}** directed topic cross-references), enriched with verbatim `ABT` / `ABT-TC` / `ABT-SC` text, `ABT.bible` typed study-note counts, and direct links to `33_Infographics` & `34_Bible_Atlas`.",
        "",
        "## Domains",
        "",
        "| Domain | Topics | Curated Verses |",
        "|---|---:|---:|",
    ]
    for dkey, (den, dtc) in DOMAINS.items():
        tcnt = sum(1 for t in TOPICS if t[1] == dkey)
        vcnt = sum(len(t[7]) for t in TOPICS if t[1] == dkey)
        readme.append(f"| {den} ({dtc}) | {tcnt} | {vcnt} |")
    readme.extend([
        f"| **Total** | **{len(TOPICS)}** | **{len(rows)}** |",
        "",
        "## Files",
        "- `topical_index.tsv` & `topical_index.json` — All curated topic-verse mappings with `ABT`/`ABT-TC`/`ABT-SC` text, study-note counts, and infographic/atlas links",
        "- `topic_cross_references.tsv` — Directed cross-topic relationship graph",
    ])
    (OUT_DIR / "README.md").write_text("\n".join(readme) + "\n", encoding="utf-8")
    print(f"Dataset 4 built: {len(TOPICS)} topics | {len(rows)} verse entries | {len(xrefs)} topic cross-references.")


if __name__ == "__main__":
    main()
