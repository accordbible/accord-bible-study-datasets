# Dataset 2 — Direct Speech / "Who Speaks to Whom" (`ABT`, `ABT-TC` & `ABT-SC`)

Every direct speech span extracted across **62 / 66 canonical books** (**5,722** direct speech spans) from `ABT.bible`, cross-referenced with `biblePeople.data` (`PersonID`s) and aligned with `ABT-TC` and `ABT-SC` verse contexts.

## Speech Genre Distribution

| Speech Genre | Count |
|---|---:|
| `dialogue` | 3,680 |
| `question` | 752 |
| `prayer` | 637 |
| `command` | 405 |
| `divine_oracle` | 91 |
| `lament_cry` | 58 |
| `blessing_curse` | 47 |
| `praise_hymn` | 17 |
| `lament_prayer` | 17 |
| `parable` | 12 |
| `promise_covenant` | 6 |

## Top 15 Speakers

| Speaker | Speech Spans |
|---|---:|
| God | 922 |
| Jesus Christ | 571 |
| The LORD | 225 |
| Jesus | 184 |
| David | 122 |
| Then he | 101 |
| and | 91 |
| Unspecified | 88 |
| Moses | 88 |
| Jacob / Israel | 87 |
| The king | 77 |
| Prophet | 72 |
| Saul | 61 |
| Then the LORD | 41 |
| Joseph | 37 |

## Files
- `direct_speech.tsv` — All extracted direct speech spans with `speaker`, `addressee`, `speech_genre`, `person_ids`, `speech_en`, `abt_tc_context`, and `abt_sc_context`
- `direct_speech_stats.json` — Aggregate breakdown by book, speaker, and genre
