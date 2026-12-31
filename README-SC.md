# AccordBible 开放研经数据集（`accord-bible-study-datasets`）

> **一套结构化、英／繁／简三语同步的开放圣经研究数据集 —— 涵盖 4 大专题数据集、11 张已索引 SQLite 数据表、共 31,381 条记录，直接建立于《同心圣经译本》（`ABT`）与《同心圣经七十士译本》（`ABT-LXX`）之上。**

专为**研经读者、神学生、牧者、开发者与研究者**设计，同时提供易读的 **TSV**、适合程序串接的 **JSON**，以及单一即开即查的 **`accordbible_study_datasets.sqlite`**（`29.5 MB`）。

> 🌐 **语言版本：** [English (`README.md`)](README.md) · [繁體中文 (`README-TC.md`)](README-TC.md) · **简体中文**

---

## 四大数据集总览（共 31,381 条记录）

| # | 数据集 | 目录 | 记录数 | 格式 | 亮点 |
|---|---|---|---:|---|---|
| **1** | **MT 与 LXX 对照及新约引旧约** | [`01_mt_lxx_nt_alignment/`](01_mt_lxx_nt_alignment/README.md) | **24,502** 旧约行 + **104** 新约引文 | TSV · JSON · SQLite | 全本 39 卷希伯来文 MT（`ABT`）与希腊文 LXX（`ABT-LXX`）三语并列对照与相似度分级，另附 104 处新约引旧约对照（标注 `LXX` / `MT` / `MT+LXX` / `Composite`） |
| **2** | **直接引语（「谁对谁说」）** | [`02_direct_speech/`](02_direct_speech/README.md) | **5,722** 段引语 | TSV · JSON · SQLite | 涵盖 62 卷书之直接引语，标注 `speaker`、`addressee`、体裁（对话、祷告、提问、命令、神谕、比喻等）、`PersonID` 及 `ABT` 三语经文 |
| **3** | **精选圣经分类索引** | [`03_biblical_taxonomies/`](03_biblical_taxonomies/README.md) | **273** 条精选条目 | TSV · JSON · SQLite | 6 张三语专题表：**祷告**（45）、**神迹**（60）、**比喻**（42）、**弥赛亚预言**（44，含 MT + LXX + NT）、**神与基督的称号**（46）及**圣约、节期、献祭与交错结构**（36） |
| **4** | **当代三语主题索引与知识图谱** | [`04_topical_index/`](04_topical_index/README.md) | **600** 节经文 + **180** 条关联边 | TSV · JSON · SQLite | 涵盖 **6 大领域、60 个当代主题**，附三语 `ABT` 经文、研经注释数量与跨主题关联图谱 |
| **全部** | **整合 SQLite 数据库** | [`accordbible_study_datasets.sqlite`](accordbible_study_datasets.sqlite) | **31,381** 条总计 | SQLite（`29.5 MB`） | 单一可携文件收录全部 11 张已索引数据表 |

---

## 致谢与授权

由 **[黄以乐牧师（Eliran Wong）](https://github.com/eliranwong)** 策划主持，并由多个 AI 模型协助文本对齐、语言分析、三语本地化、验证与封装。

版权所有 © 2027 **[黄以乐牧师（Eliran Wong）](https://github.com/eliranwong)**。数字流通依据 **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International（CC BY-NC-SA 4.0）** 授权免费分享（请标示出处 **[Eliran Wong](https://github.com/eliranwong)** 与 `https://accordbible.org`）。**纸本出版**或商业用途请洽 <support@accordbible.org>。详见 [`LICENSE.md`](LICENSE.md)。
