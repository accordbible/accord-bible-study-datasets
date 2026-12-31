# AccordBible 開放研經資料集（`accord-bible-study-datasets`）

> **一套結構化、英／繁／簡三語同步的開放聖經研究資料集 —— 涵蓋 4 大專題資料集、11 張已索引 SQLite 資料表、共 31,381 筆記錄，直接建立於《同心聖經譯本》（`ABT`）與《同心聖經七十士譯本》（`ABT-LXX`）之上。**

專為**研經讀者、神學生、牧者、開發者與研究者**設計，同時提供易讀的 **TSV**、適合程式串接的 **JSON**，以及單一即開即查的 **`accordbible_study_datasets.sqlite`**（`29.5 MB`）。

> 🌐 **語言版本：** [English (`README.md`)](README.md) · **繁體中文** · [简体中文 (`README-SC.md`)](README-SC.md)

---

## 四大資料集總覽（共 31,381 筆記錄）

| # | 資料集 | 目錄 | 記錄數 | 格式 | 亮點 |
|---|---|---|---:|---|---|
| **1** | **MT 與 LXX 對照及新約引舊約** | [`01_mt_lxx_nt_alignment/`](01_mt_lxx_nt_alignment/README.md) | **24,502** 舊約列 + **104** 新約引文 | TSV · JSON · SQLite | 全本 39 卷希伯來文 MT（`ABT`）與希臘文 LXX（`ABT-LXX`）三語並列對照與相似度分級，另附 104 處新約引舊約對照（標註 `LXX` / `MT` / `MT+LXX` / `Composite`） |
| **2** | **直接引語（「誰對誰說」）** | [`02_direct_speech/`](02_direct_speech/README.md) | **5,722** 段引語 | TSV · JSON · SQLite | 涵蓋 62 卷書之直接引語，標註 `speaker`、`addressee`、體裁（對話、禱告、提問、命令、神諭、比喻等）、`PersonID` 及 `ABT` 三語經文 |
| **3** | **精選聖經分類索引** | [`03_biblical_taxonomies/`](03_biblical_taxonomies/README.md) | **273** 筆精選條目 | TSV · JSON · SQLite | 6 張三語專題表：**禱告**（45）、**神蹟**（60）、**比喻**（42）、**彌賽亞預言**（44，含 MT + LXX + NT）、**神與基督的稱號**（46）及**聖約、節期、獻祭與交錯結構**（36） |
| **4** | **當代三語主題索引與知識圖譜** | [`04_topical_index/`](04_topical_index/README.md) | **600** 節經文 + **180** 條關聯邊 | TSV · JSON · SQLite | 涵蓋 **6 大領域、60 個當代主題**，附三語 `ABT` 經文、研經註釋數量與跨主題關聯圖譜 |
| **全部** | **整合 SQLite 資料庫** | [`accordbible_study_datasets.sqlite`](accordbible_study_datasets.sqlite) | **31,381** 筆總計 | SQLite（`29.5 MB`） | 單一可攜檔案收錄全部 11 張已索引資料表 |

---

## 致謝與授權

由 **[黃以樂牧師（Eliran Wong）](https://github.com/eliranwong)** 策劃主持，並由多個 AI 模型協助文本對齊、語言分析、三語本地化、驗證與封裝。

版權所有 © 2027 **[黃以樂牧師（Eliran Wong）](https://github.com/eliranwong)**。數位流通依據 **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International（CC BY-NC-SA 4.0）** 授權免費分享（請標示出處 **[Eliran Wong](https://github.com/eliranwong)** 與 `https://accordbible.org`）。**紙本出版**或商業用途請洽 <support@accordbible.org>。詳見 [`LICENSE.md`](LICENSE.md)。
