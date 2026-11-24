- [x] **Runtime-фикс 22–28**: 24× `show_sprites()` → `show_sprites(None)`; smoke-тест 7/7 глав + RU/JA — 0 ошибок; прямой запуск BLOCKED (вне scope). `reports/full_audit/RUNTIME-round6.md`.
- [x] **Аудит 22–28, 4-й проход**: грамматика/стиль/humanizer/терминология — 32 строки, 0 правок; открыт общепроектный RECONCILE по обращениям (OPEN). `reports/full_audit/LAYERS-round4.md`.
- [x] **Аудит 22–28, 3-й проход**: A/B/C 24/24, 23 JA-подтверждённых правок (EN+RU), omission 7/7, compile в зоне 0; runtime SKIPPED (ошибки вне scope). `reports/full_audit/FINAL.md`.
- [x] **Полный аудит 22–28 (2-й проход)**: A/B/C по всем 24 частям + Analyzer; 15 JA-подтверждённых исправлений; compile в зоне 0 ошибок. Отчёт `reports/full_audit/FINAL.md`.
# ПЛАН ЗАВЕРШЁН — см. `reports/FINAL_ACCEPTANCE.md` (промпт 12)

# План перевода всех глав ZnT1 (чекбоксы + чанки)

> Активные задачи и работа субагентов ведутся на доске
> `reports/task_board.json` (`python tools/task_board.py status` /
> `check` — скилл `task-orchestrator`). Эта сводка — статус перевода;
> обновляется по мере закрытия подзадач, как и прежде.

## ✅ Актуальный статус (ветка `port/ch22-to-end`, 2026-11-18)

- [x] **Основная линия, главы 22–28** — полностью портирована: 2364 голоса, финал `jump attention`.
- [x] **30 inline-сцен** `extra scenes:` гл.25 (25) и гл.26 (5) — портированы внутри своих частей; реестр `reports/inline_extra_registry.md`.
- [x] **Отдельные extra-главы 90/91** — портированы в `game/chapters/extra/`:
  - [x] `sp_d1.rpy` — слот 1 дэре (9 сцен, 71 голос, `.ogg`).
  - [x] `sp90.rpy` — все 164 сцены ч.90, 966 голосов, JA/RU tl, отчёт `reports/extra/ch90.md`.
  - [x] `sp91.rpy` — 155 сцен ч.91 + `jump` на 9 сцен `sp_d1`; 808 Voice-строк + 71 = 879; 77 голосов NO AUDIO (`reports/extra/no_audio_ch91.md`).
  - [x] Проверки: `check_project.py` OK, syntax OK, typography OK (в extra), placeholders OK, `audio_converter.py check` OK.
  - [ ] Dispatch call-site в главах 0–21 (`zero_tundele >= 211 / < 40`) — **OPEN**, чужая зона.
- [x] **Промпт 11 — ассеты**: BGM 20/20 по `t{K-1}`, 109 image id в справочнике, FX-сигнатуры валидны, MOVIE×2 not ported, W6-заглушки `id(K)` — PROVISIONAL.
- [x] **Промпт 10 — литература RU**: 6 вычиток, 35 точечных правок + 248 канонических замен имён; 0 стильных дефектов.
- [x] **Промпт 09 — аудиты C/Analyzer**: 10 прогонов C, 2 blind-фазы, 21 точечная правка (2 ERROR + 13 WARNING), 1 OPEN по модальности.
- [x] **Промпт 08 — TL**: 5208 EN-строк, 0 пропусков old/new, 0 дублей/пустых, MISMATCH_JA (24 engine-хвоста в JA read-only) и 1 RECONCILE — в журнале.
- [x] **Промпт 07 — поток**: граф reachability/циклы, 6 title-overlay K=20–25, восстановлены сцены 998 и возврат move→extra.
- [x] **Промпт 06 — голоса**: ID строго по `[voice N]`, 9/9 порядок OK, 3866 `.ogg`, 77 NO AUDIO (`reports/extra/no_audio_ch91.md`), 3851 строка в манифесте.
- [x] **Промпт 05 — аудит полноты**: `reports/coverage/README.md`; все 9 единиц A–F PASS, кроме 77 NO AUDIO. Восстановлены пропущенные реплики.

> **2026-11-18, ветка `review/ch6-21`:** выполнен независимый проход смыслового
> аудита A (лексическая точность, JA→EN и JA→RU) по главам 6–21: 121 находка,
> 62 правки с JA-доказательствами, 59 сохранено. Это **только слой A**, не полный
> аудит (B/C/Analyzer не запускались) — галочки статуса перевода не менялись.
> Evidence: `reports/sma/ch6-21-audit-summary.md`; блокер с закомментированными
> `translate … strings:` в TL глав 10–21 — см. `reports/log.md`.

> **2026-11-18, ветка `review/ch6-21`:** выполнен независимый проход аудита B
> (контекст/актанты/логика) по главам 6–21: 76 находок, 43 правки по 60 строкам,
> подтверждённых JA/events_full. Структурные ошибки в `jump` (ch8_2/ch13_3/ch13_4)
> и пропущенные реплики (ch9_1) зафиксированы как USER DECISION и не трогались.
> Evidence: `reports/sma/ch6-21-b-audit-summary.md`. Галочки перевода не менялись.

> **2026-11-18, ветка `review/ch6-21`:** выполнен слепой прагматический аудит C
> (речевой акт/подтекст) по главам 6–21: 76 находок, 31 правка по 40 строкам,
> 36 сохранено с dispositions. A/B evidence субагентам недоступна. Пересечения с
> A/B сведены в итоговые формулировки. Evidence: `reports/sma/ch6-21-c-audit-summary.md`.
> Галочки перевода не менялись.

> **2026-11-18, ветка `review/ch6-21`:** завершён полный смысловой цикл A+B+C+Analyzer
> (omission pre-check → слепая Фаза 1 → Фаза 2 с A/B/C-evidence, без majority vote):
> 580 кандидатов, 71 CONFIRMED_ERROR, 55 текстовых правок + структурная правка ch8.
> Оставшиеся CONFIRMED (новые реплики/голоса, неоднозначные jump) — USER DECISION.
> Evidence: `reports/sma/ch6-21-full-cycle-summary.md`. Галочки перевода не менялись.

> **2026-11-18, ветка `review/ch6-21`:** аудит полноты — 47 per-part запусков
> `omission_precheck.py`; 3 FIXED (JA/RU-пары ch8_h_069/h_075 + удалён дубль),
> 19 FALSE POSITIVE, 3 USER DECISION (новые реплики/голоса). Дополнительно
> исправлен WRONG_TARGET в ch12_2 (пункт «Weatherly!» → сцена 536).
> Evidence: `reports/sma/ch6-21-omission-completeness.md`. Галочки не менялись.

> **2026-11-18/19, ветка `review/ch6-21`:** Russian Humanizer по RU `new` — 16 аудитов, 28 правок зелёной зоны (артефакты, опечатки, канонические имена, JA-обоснованные замены) с проверкой смысла по JA; рискованное — USER DECISION/PRESERVED. Evidence: `reports/sma/ch6-21-humanizer.md`. Галочки не менялись.

> **2026-11-19, ветка `review/ch6-21`:** грамматика и оформление RU — 16 аудитов по
> `russian-grammar-control`/`russian-prose-rules` с `check_typography` как предфильтром;
> 27 точечных правок + 11 форматных мыслей + 1 ELLIPSIS. Системный кластер «мысли без
> курсива» в гл. 11–21 — USER DECISION (конфликт с запретом скобок по JA).
> Evidence: `reports/sma/ch6-21-grammar-prose.md`. Галочки не менялись.

> **2026-11-19, ветка `review/ch6-21`:** лексико-стилистический аудит — 4 прохода по
> `russian-style-audit` (>5000 строк RU), 79 findings (0 ERROR), 20 FIXED (однозначные
> тавтологии/кальки с JA-доказательством + технический тег); авторские повторы
> подтверждены JA и сохранены. Evidence: `reports/sma/ch6-21-style-repetition.md`.
> Галочки не менялись.

> **2026-11-19, ветка `review/ch6-21`:** инженерная целостность — FIXED 136 TL-файлов
> (раскомментированы `translate … strings:` в гл. 10–21, устранён блокер неприменяемых
> переводов) и 10 незакрытых курсивов в ch10_2. `check_project.py` OK errors=0,
> `check_renpy_syntax.py` OK. W6 (id-заглушки) и ch13 jump-цели — USER DECISION.
> Evidence: `reports/sma/ch6-21-structural-integrity.md`. Галочки не менялись.
## ✅ Актуальный статус (ветка `port/ch22-to-end`, 2026-11-18)

- [x] **Основная линия, главы 22–28** — полностью портирована: 2364 голоса, финал `jump attention`. Отчёты в `reports/ch22/`…`reports/ch28/`.
- [x] **30 inline-сцен** `extra scenes:` гл.25 (25) и гл.26 (5) — портированы внутри своих частей; реестр `reports/inline_extra_registry.md`.
- [x] **Отдельные extra-главы 90/91** — портированы в `game/chapters/extra/`:
  - [x] `sp_d1.rpy` — слот 1 дэре (9 сцен, 71 голос, `.ogg`).
  - [x] `sp90.rpy` — все 164 сцены ч.90, 966 голосов, JA/RU tl, отчёт `reports/extra/ch90.md`.
  - [x] `sp91.rpy` — 155 сцен ч.91 + `jump` на 9 сцен `sp_d1`; 808 Voice-строк + 71 = 879; 77 голосов NO AUDIO (`reports/extra/no_audio_ch91.md`), отчёт `reports/extra/ch91.md`.
  - [x] Проверки: `check_project.py` OK, syntax OK, typography OK (в extra), placeholders OK, `audio_converter.py check` OK.
  - [ ] Dispatch call-site в главах 0–21 (`zero_tundele >= 211 / < 40`) — **OPEN**, чужая зона.
- [x] **Промпт 11 — ассеты**: BGM 20/20 по `t{K-1}`, 109 image id в справочнике, FX-сигнатуры валидны, MOVIE×2 not ported, W6 OPEN. Отчёт `reports/assets_media_fx.md`.
- [x] **Промпт 10 — литература RU**: 6 вычиток, 35 точечных правок + 248 канонических замен имён; 0 стиль-кандидатов после правок. Отчёт `reports/ru_literary_review.md`.
- [x] **Промпт 09 — аудиты C/Analyzer**: 10 прогонов C, 2 blind-фазы, 21 точечная правка (2 ERROR + 13 WARNING), 1 OPEN по модальности. Отчёт `reports/semantic_pragmatic_review.md`.
- [x] **Промпт 08 — TL**: 5208 EN-строк, 0 пропусков old/new, 0 дублей/пустых, MISMATCH_JA (24 engine-хвоста в JA read-only) и 12 tag-вопросов зафиксированы. Отчёт `reports/en_ru_tl_consistency.md`.
- [x] **Промпт 07 — поток**: граф reachability/циклы, 6 title-overlay K=20–25, восстановлены сцены 998 и возврат move→927, checkKiss-ветки; 0 расхождений по симпатиям. Отчёт `reports/flow_sympathy_ch22_to_end.md`.
- [x] **Промпт 06 — голоса**: ID строго по `[voice N]`, 9/9 порядок OK, 3866 `.ogg`, 77 NO AUDIO (`reports/extra/no_audio_ch91.md`), 3851 строка CSV помечена `USED ch<unit>`, converter check/convert/check OK. Отчёт `reports/voice_workflow_ch22_to_end.md`.
- [x] **Промпт 05 — аудит полноты**: `reports/coverage/README.md`; все 9 единиц A–F PASS, кроме 77 NO AUDIO. Восстановлены сцены 967–971 (54 голоса, `script-ch26_4b.rpy`, отчёт `reports/ch26/4b.md`); исправлены генераторы гл.25/26 (`scene` не сбрасывался); вырезаны хвосты выборов в extra. `omission_precheck` по 8 целям → 0 кандидатов.

## Соответствие: проектная папка ↔ источник PS2

| Проектная папка | Источник PS2 | Название |
|---|---|---|
| `chapters/0/` | `chapter_01` | プロローグ (Prologue) |
| `chapters/1/` | `chapter_02` | ゼロのルイズ (Zero's Logic) |
| `chapters/2/` | `chapter_03` | 黒髪の来訪者 (The Raven-Haired Visitor) |
| `chapters/3/` | `chapter_04` | 女の戦い (A Woman's Battle) |
| `chapters/4/` | `chapter_05` | トリスタニアの危機 (Crisis in Tristania) |
| `chapters/5/` | `chapter_06` | 本当の想い (True Feelings) |
| `chapters/6/` | `chapter_07` | 家出のお姫様 (The Runaway Princess) |
| `chapters/7/` | `chapter_08` | 失望のお姫様 (The Disappointed Princess) |
| `chapters/8/` | `chapter_09` | 決意のお姫様 (The Determined Princess) |
| `chapters/9/` | `chapter_10` | 魅惑のお姫様 (The Enchanting Princess) |
| `chapters/10/` | `chapter_11` | 突然のスカウト (Sudden Scout) |
| `chapters/11/` | `chapter_12` | ハルナの決意 (Haruna's Resolve) |
| `chapters/12/` | `chapter_13` | もう一人のハルナ (Another Haruna) |
| `chapters/13/` | `chapter_14` | 炎の予感 (Flames of Premonition) |
| `chapters/14/` | `chapter_15` | 私のお兄ちゃん (My Older Brother) |
| `chapters/15/` | `chapter_16` | 魔法の薬 (Magic Potion) |
| `chapters/16/` | `chapter_17` | 微熱の使い手 (Slight Fever) |
| `chapters/17/` | `chapter_18` | 女王の決断 (The Queen's Decision) |
| `chapters/18/` | `chapter_19` | 貴族の意地 (Noble Pride) |
| `chapters/19/` | `chapter_20` | 小悪魔と春風の協奏曲 (Concerto) |
| `chapters/20/` | `chapter_21` | 小悪魔のおしおき (Punishment of the Little Devil) |
| `chapters/21/` | `chapter_22` | サイトのメイド (Saito's Maid) |
| `chapters/22/` | `chapter_23` | 料理の鉄人 (Iron Man of Cooking) |
| `chapters/23/` | `chapter_24` | 沈黙の応援 (Silent Support) |
| `chapters/24/` | `chapter_25` | 制服の魅力 (Uniform's Appeal) |
| `chapters/25/` | `chapter_26` | 手紙の秘密 (Secret of the Letter) |
| `chapters/26/` | `chapter_27` | タバサの秘密 (Tabitha's Secret) |
| `chapters/27/` | `chapter_28` | ハルナの秘密 (Haruna's Secret) |
| `chapters/28/` | `chapter_29` | 夜の秘密 (Night's Secret) |
| `chapters/extra/` | `chapter_90`, `chapter_91` | 特別イベントA/B (Special Events A/B) |

---

## 📊 Глава 0 — `chapter_01` (プロローグ) ✅

**Статус:** ✅ Полностью переведена.

- [x] `chapters/0/script-ch0.rpy` — портирована (1 часть)
- [x] Отчёт: `reports/ch0.md` (или эквивалент)
- [x] Голоса: `ch0_*` (15 реплик)
- [x] Перевод EN/RU: в `tl/{japanese,russian}/`
- [x] Пройдены все `project-checks`
- [x] **tndl** (2026-10-31, `T20261031-154035-97bf`): 1 вызов `$ tndl(None)` вставлен по канону `chapter_01`

---

## 📊 Глава 1 — `chapter_02` (ゼロのルイズ) ✅

**Статус:** ✅ Полностью переведена (10 частей).

- 📌 2026-10-31 — симпатии/tndl главы 1 приведены к канону
  (`reports/ch1_sympathy_fix.md`): 54/54, условие `sp_l1` — шкала `zero_tundele`.

- [x] `chapters/1/script-ch1_1.rpy` — портирована ✅
- [x] `chapters/1/script-ch1_2.rpy` — портирована ✅
- [x] `chapters/1/script-ch1_3.rpy` — портирована ✅
- [x] `chapters/1/script-ch1_4.rpy` — портирована ✅
- [x] `chapters/1/script-ch1_5.rpy` — портирована ✅
- [x] `chapters/1/script-ch1_6.rpy` — портирована ✅
- [x] `chapters/1/script-ch1_7.rpy` — портирована ✅
- [x] `chapters/1/script-ch1_8.rpy` — портирована ✅
- [x] `chapters/1/script-ch1_9.rpy` — портирована ✅
- [x] `chapters/1/script-ch1_10.rpy` — портирована ✅
- [x] Все отчёты: `reports/ch1/1.md` … `reports/ch1/10.md`
- [x] Голоса: `ch1_*` (~1154 голоса)
- [x] Перевод EN/RU: в `tl/{japanese,russian}/`
- [x] Последняя часть заканчивается `jump ch2`
- [x] Пройдены все `project-checks`
- [x] **tndl** (2026-10-31): контроль 32/32 по `events_full chapter_02` — PASS без правок (`T20261031-154035-97bf`, S1)

---

## 📊 Глава 2 — `chapter_03` (黒髪の来訪者) ✅

**Статус:** ✅ Полностью переведена (8 частей + 2 суб-части).

- [x] `chapters/2/script-ch2_1.rpy` — портирована ✅ (scenes 68–75, 103 голоса)
- [x] `chapters/2/script-ch2_2.rpy` — портирована ✅ (scenes 76–83)
- [x] `chapters/2/script-ch2_3.rpy` — портирована ✅ (scenes 84–98)
- [x] `chapters/2/script-ch2_4.rpy` — портирована ✅ (scenes 99–104, 1009–1037 + карта)
- [x] `chapters/2/script-ch2_4b.rpy` — портирована ✅ (локации второго раунда карты, scenes 1256–1280)
- [x] `chapters/2/script-ch2_4c.rpy` — портирована ✅ (локации второго раунда карты, scenes 1281–1296)
- [x] `chapters/2/script-ch2_5.rpy` — портирована ✅ (scenes 115–120, 1281–1296 — карта)
- [x] `chapters/2/script-ch2_5b.rpy` — портирована ✅ (локации второго раунда)
- [x] `chapters/2/script-ch2_6.rpy` — портирована ✅ (scenes 125–131, 1034–1037)
- [x] `chapters/2/script-ch2_7.rpy` — портирована ✅ (scenes 1038–1046)
- [x] `chapters/2/script-ch2_8.rpy` — портирована ✅ (scenes 1047–1058)
- [x] Все отчёты: `reports/ch2/1.md` … `reports/ch2/8.md`
- [x] Голоса: `ch2_*` (все записи в `voice_id_map.csv`)
- [x] Перевод EN/RU: в `tl/{japanese,russian}/`
- [x] Конец главы: `jump ch3` (из ch2_6)
- [x] Пройдены все `project-checks`
- [x] **tndl** (2026-10-31, `T20261031-154035-97bf`): 35 вставок (18×−30 / 16×+30 / 1 `None`) = канон `chapter_03`; гейт `date()` — `ch2_6:228`

---

## 📊 Глава 3 — `chapter_04` (女の戦い) ✅

**Статус:** ✅ Полностью переведена (9 частей).

- [x] `chapters/3/script-ch3_1.rpy` — портирована ✅ (scenes 137–146, 96 голосов)
- [x] `chapters/3/script-ch3_2.rpy` — портирована ✅ (scenes 147–157, 90 голосов)
- [x] `chapters/3/script-ch3_3.rpy` — портирована ✅ (scenes 1297–1321, карта — 5 веток: 1297–1301, 1302–1306, 1307–1311, 1312–1316, 1317–1321)
- [x] `chapters/3/script-ch3_4.rpy` — портирована ✅ (scenes 163–168, 96 голосов)
- [x] `chapters/3/script-ch3_5.rpy` — портирована ✅ (scenes 169–178 + 1322–1341, 181 голос)
- [x] `chapters/3/script-ch3_6.rpy` — портирована ✅ (scenes 183–192, 93 голоса)
- [x] `chapters/3/script-ch3_7.rpy` — портирована ✅ (scenes 193–206, 112 голосов)
- [x] `chapters/3/script-ch3_8.rpy` — портирована ✅ (scenes 207–213 + 1059–1062, 103 голоса)
- [x] `chapters/3/script-ch3_9.rpy` — портирована ✅ (scenes 1064–1083, 114 голосов)
- [x] Все отчёты: `reports/ch3/1.md` … `reports/ch3/9.md`
- [x] Голоса: `ch3_*` (все записи в `voice_id_map.csv`)
- [x] Перевод EN/RU: в `tl/{japanese,russian}/`
- [x] Конец главы: `jump ch4` (из ch3_8_213 → fade → jump ch4)
- [x] Пройдены все `project-checks`
- [x] CG заглушки: `id(114)` (ch3_1), `id(115)`/`id(116)` (ch3_4), `id(219)`/`id(220)` (ch3_9), `id(236)`/`id(237)` (ch3_9), `id(270)` (ch3_9), `id(272)` (ch3_8) — в `image_id_map.csv` с `filename` пустыми
- [x] **tndl** (2026-10-31, `T20261031-154035-97bf`): 36 вставок (24×−30 / 11×+30 / 1 `None`) = канон `chapter_04`, 17 stale-комментариев удалены; гейт `date()` — `ch3_8:415`

---

## 📊 Глава 4 — `chapter_05` (トリスタニアの危機) ✅

**Статус:** ✅ Все 7 частей портированы (сцены 219–268 + extra-блоки 1063/1084–1103); `jump ch5` на конце.

| Часть | Файл | Сцены | Статус | Ошибки |
|---|---|---|---|---|
| [x] часть 1 | `script-ch4_1.rpy` | 219–224 | ✅ Готова | E7 форвард в ch4_2 (закрыт) |
| [x] часть 2 | `script-ch4_2.rpy` | 225–235, 1342–1346 | ✅ Готова | E7 форвард в ch4_3 (закрыт) |
| [x] часть 2b | `script-ch4_2b.rpy` | 1347–1366 | ✅ Готова | (суб-часть, закрывает форварды карты) |
| [x] часть 3 (P4a) | `script-ch4_3.rpy` | 236–245 | ✅ Готова | E7 форвард в ch4_4 (закрыт) |
| [x] часть 4 (P4b) | `script-ch4_4.rpy` | 246–255 + 1367–1382 | ✅ Готова | E7 форвард в ch4_5 |
| [x] часть 5 | `script-ch4_5.rpy` | 256–260 | ✅ Готова | E7 форвард в ch4_6 (закрыт) |
| [x] часть 6 | `script-ch4_6.rpy` | 261–268 + даты 1084–1103 (резка 3) | ✅ Готова | E7 форвард закрыт (`jump ch5` — глава 5, часть 1, 2026-10-22) |

### 🟡 Актуальные пункты главы 4:

1. **E7 `jump ch4_6`** (конец `script-ch4_5.rpy`, Leave взрыва) —
   закроется частью 6. Долг `jump ch4_5` из P4b закрыт.
2. **CG/фон-заглушки** — `filename` пуст в `image_id_map.csv` (нужно
   решение человека): `id(123)` (P2/P4a/P4b — каретка, фон), `id(122)`,
   `id(124)`, `id(125)` (P4a — мешок с Сиестой), `id(137)`, `id(138)`
   (P4a — класс Японии / «магия» Харуной); P5: `id(63)` (дворец),
   `id(36)` (зал аудиенции ×5), `id(206)`, `id(207)` (CG приветствия);
   legacy: `id(120)`, `id(121)` (P2), `id(272)` (ch3). 26 WARNING
   `ID_UNNAMED` по главе.
3. **Часть 6 — завершена** (см. ниже): сцены 261–264 (87 голосов) + мосты
   265–268 (мысли перенесены в `th` в начале дат) + даты 1084–1103 (183 голоса)
   = 270 голосов, 19 мыслей, 12 вариантов меню. Сцена 1063 — мёртвая, не
   портируется; сцена 269 — глава 5.
4. **Extra-блок главы**: 1063 (0, мёртвая) + 1084–1103 (183 голоса, 20 сцен) —
   ✅ портированы в части 6 (резка 3: один файл `script-ch4_6.rpy`, четыре
   маршрута дат по прецеденту `script-ch1_10.rpy`).

### 📋 План действий для главы 4:

- [x] **Часть 3 (P4a, сцены 236–245)** — завершена 2026-10-17
  (`reports/ch4/3.md`): 107 голосов `ch4.3_*` (манифест + ASR + ogg),
  tl 126×2, `unk_si` (？？？), спрайт 403, все проверки OK.
- [x] **Часть 4 (P4b, сцены 246–255 + даты 1367–1382)** — завершена
  2026-10-17 (`reports/ch4/4.md`): 145 голосов `ch4.4_*` (манифест + ASR +
  ogg), tl 187×2, спрайт 409, хаб-карта `ch4_4_map` (конвенция 2b),
  титульная карточка (overlay K=10), все проверки OK.
- [x] **Часть 5 (сцены 256–260)** — завершена 2026-10-18
  (`reports/ch4/5.md`): 109 голосов `ch4.5_*` (манифест + ASR + ogg),
  tl 119×2 (8 дублей с тегами `{#ch4.5_dNNN}`), null-тайм-скип свёрнут,
  BG/BGM-хронология сверена с events (t20/t9/t27/t26), все проверки OK.
- [x] **Часть 6 (сцены 261–268 + даты 1084–1103, резка 3)** — завершена
  2026-10-21 (`reports/ch4/6.md`): 270 голосов `ch4.6_*` (манифест + ASR +
  ogg), tl 301×2 (+1 опция меню дат в каждом языке), 25 уникальных тегов
  `{#ch4.6_vNNN}`/`{#ch4.6_cNNN}`, портретный выбор дат + 4 маршрута,
  спрайты 420/471/552/764/766/770/786/788/792 (PROVISIONAL), `unk_ak`/`unk_h`,
  скрипт собирается генератором `tools/gen_ch4_6_script.py`, все проверки OK
  (pre-check — 0 кандидатов).

- [ ] **Заполнить CG заглушки** (см. пункт 2)

- [x] `check_project.py` → `RESULT: OK` (0 errors; E7/E3/E4/E5/W4 устранены)

- [x] **tndl** (2026-10-31, `T20261031-154035-97bf`): 23 вставки (13×−30 / 9×+30 / 1 `None`) = канон `chapter_05`, 2 stale-комментария удалены; гейт `date()` — `ch4_6:665`

---

## 📊 Глава 5 — `chapter_06` (本当の想い) ✅

**Статус:** ✅ Все 11 частей главы завершены. Проектная проверка: `RESULT: OK`; 312 общих предупреждений, ошибок нет.

| Часть | Файл | Сцены | Статус | Ошибки |
|---|---|---|---|---|
| [x] часть 1 | `script-ch5_1.rpy` | 269–284 | ✅ Готова | — |
| [x] часть 2 | `script-ch5_2.rpy` | 285–299 | ✅ Готова | — (E7 форвард в ch5_3 закрыт частью 3) |
| [x] часть 3 | `script-ch5_3.rpy` | 300–314 | ✅ Готова | E7 форвард в ch5_4 закрыт частью 4 |
| [x] часть 4 | `script-ch5_4.rpy` | 315–319 + 1383–1407 | ✅ Готова | E7 форвард в ch5_5 закрыт частью 5 |
| [x] часть 5 | `script-ch5_5.rpy` | 320–334 | ✅ Готова | E7 форвард в ch5_6 закрыт частью 6 |
| [x] часть 6 | `script-ch5_6.rpy` | 335 + 1408–1428 | ✅ Готова | — |
| [x] часть 7 | `script-ch5_7.rpy` | 341 + 1134–1143 | ✅ Готова | форварды в части 8–10 закрываются продолжением главы |
| [x] часть 8 | `script-ch5_8.rpy` | 1144–1153 | ✅ Готова | 98 голосов, JA/RU TL, аудио; внешний E7 в `ch5_9` |
| [x] часть 9 | `script-ch5_9.rpy` | 1154–1163 | ✅ Готова | 104 голоса, JA/RU TL, аудио; внешний E7 в `ch5_10` |
| [x] часть 10 | `script-ch5_10.rpy` | 342, 1870–1875, 1104/1109/1114 | ✅ Готова | 74 голоса, JA/RU TL, аудио; S11 destinations подключены |
| [x] часть 11 | `script-ch5_11.rpy` | 1105–1118, 1119–1133, 343 | ✅ Готова | 177 голосов, JA/RU TL, аудио; routes сцены 343 временно ведут в `attention` до портирования глав 6+ |

### 🟡 Отложенные пункты главы 5:

1. **E7 `jump ch5_7`** (конец `script-ch5_6.rpy`, сцена 335) — закроется частью 7 (сцена 341 core + extra 1104–1163, sp-файл). Единственные ошибки `check_project.py` по проекту.
   (Прежний E7 `jump ch5_5` закрыт частью 5; `jump ch5_6` закрыт частью 6.)
2. **CG/фон-заглушки** — `filename` пуст в `image_id_map.csv` (нужно решение
   человека): `id(41)` (фон, сцена 279), `id(129)`/`id(130)` (CG, сцена 279),
   `id(50)` (фон театра, сцены 280–284) — часть 1; `id(43)`, `id(52)`, `id(54)`
   (фоны, сцены 285/290/295), `id(131)`/`id(132)` (CG, сцена 299) — часть 2;
   `id(43)`, `id(54)` (фоны, сцены 300–314), `id(256)` (CG, сцены 305–309) —
   часть 3; `id(41)`, `id(50)`, `id(54)` (фоны, сцены 1398–1407) — часть 4;
   `id(53)` (фон, сцена 321), `id(54)` (фон, сцены 321–334, 15 использований),
   `id(271)` (CG, сцена 320) — часть 5.
   77 WARNING `ID_UNNAMED` по главе (по частям: 8/18/18/16/17).
3. **Спрайты PROVISIONAL** (пиксель-сверка невозможна — архив PS2 не
   подключён): 504 = `si 2 angry`, 506 = `si 2 sad`, 654 = `t 7`,
   742 = `k 7`, 1061 = `w 1`, 1065 = `w 1 angry`, 1067 = `w 1 sad` (часть 1);
   309 = `l 1 sad`, 500 = `si 2`, 593 = `t 1 angry`, 963 = `ha 2` (часть 2);
   572 = `g 2 sad`, 632 = `t 5`, 638 = `t 5 sad`, 863 = `m 2`, 867 = `m 2 angry`,
   869 = `m 2 sad` (часть 3); 430 = `s 3 sad`, 507 = `si 2 sad`, 634 = `t 5 happy`,
   808 = `h 3`, 810 = `h 3 happy`, 865 = `m 2 happy`, 871 = `m 2 shy`,
   1063 = `w 1 happy` (часть 4); 502 = `si 2 happy` (часть 5) — внесены в
   `sprite_id_map.csv` с пометкой PROVISIONAL (2026-10-22).
4. **Вход в главу** — `jump ch5` из `script-ch4_6.rpy` (вместо
   `jump attention`), правка от 2026-10-22, запись в `reports/log.md`.
5. **Оставшиеся части** (границы по алгоритму §3, уточнено 2026-10-22):
   - [x] `ch5_2.rpy` — **сцены 285–299** (128 голосов, 8 мыслей, 9 пунктов
     меню; конец 299 — сильная граница `→ next scene 300`; ядро 269–343,
     ≈524 голоса)
   - [x] `ch5_3.rpy` — **сцены 300–314** (127 голосов, 23 мысли, 9 пунктов
     меню; конец 314 — сильная граница `→ next scene 315`)
   - [x] `ch5_4.rpy` — **основная линия 315–319 + extra-блоки 1383–1407**
     (137 голосов, 24 мысли, 15 пунктов меню; пять extra-блоков — отдельные
     лейблы `ch5_4_a`…`ch5_4_e` с `call`/`return`; конец — `jump ch5_5`)
   - [x] `ch5_5.rpy` — **сцены 320–334** (126 голосов, 7 мыслей + голос-мысль
     `t_001`, 9 пунктов меню; конец 334 — сильная граница `→ next scene 335`)
   - [x] `ch5_7.rpy` — сцена 341 + route-ветки 1134–1143 (108 голосов, 11 мыслей, 6 выборов; текстовые проверки OK; аудио и будущие labels отложены)
   - [x] `ch5_8.rpy` — даты 1144–1153 ✅
   - [x] `ch5_9.rpy` — даты 1154–1163 ✅
   - [x] `ch5_10.rpy` — сцена 342, меню 1870–1875, даты 1104/1109/1114 ✅ (S11 форварды задокументированы)
     - [x] `ch5_11.rpy` — ✅ Готова для scope главы 5: даты 1119–1133 и ветки 1105–1118; 177 voice pairs/OGG, omission 0; scene 343 → `jump ch6` (route 5; глава 6 портирована); см. `reports/ch5/11.md`
- [x] Голоса: `ch5_*` + ..., 1324 voice pairs / .ogg (все части, QA)
  1470+ в `voice_id_map.csv` (часть 1 — 118 ✅, часть 2 — 128 ✅, часть 3 — 127 ✅,
  часть 4 — 137 ✅, часть 5 — 126 ✅)
- [x] Перевод EN/RU: в `tl/{japanese,russian}/` (все 11 частей)
  145 строк части 2 ✅ + 159 строк части 3 ✅ + 174 строки части 4 ✅ +
  142 строки части 5 ✅
- [x] Пройдены все `project-checks` (RESULT: OK; ручной запуск в Ren'Py — за пользователем)

### 📋 План действий для главы 5:

- [x] **Часть 1 (сцены 269–284)** — завершена 2026-10-22
  (`reports/ch5/1.md`): 118 голосов `ch5_*` (манифест + ASR + ogg), tl 143×2
  (118 реплик + 16 мыслей + 9 пунктов меню; теги `{#ch5_vNNN}` /
  `{#ch5_th_NNN}` / `{#ch5_cNNN}`), спрайты 504/506/654/742/1061/1065/1067
  (PROVISIONAL, внесены в `sprite_id_map.csv`), `unk_w` (Уэзерби, ？？？),
  титульная карточка (overlay K=11), 3 варианта меню с развёрнутыми ветками
  (281/282/283), скрипт собирается генератором `tools/gen_ch5_1_script.py`,
  все проверки OK (pre-check — 0 кандидатов; аудиты A и C — 19 кандидатов,
  все с диспозициями в `reports/ch5/1.md`).
- [x] **Смысловой анализатор, часть 1** — Фаза 1 (слепая) 2026-10-22,
  Фаза 2 (разбор evidence) 2026-10-22: 17 кандидатов → 8 CONFIRMED_ERROR/FIXED,
  3 FALSE_POSITIVE, 6 OPTIONAL; 8 правок RU применены
  (`tools/apply_ch5_1_phase2_fixes.py`), `tl` пересобран, проверки OK.
  Evidence: `reports/sma/ch5/1/analysis/`.
- [x] **Часть 2 (сцены 285–299)** — завершена 2026-10-22
  (`reports/ch5/2.md`): 128 голосов `ch5.2_*` (манифест + ASR + ogg), tl 145×2
  (128 реплик + 8 мыслей + 9 пунктов меню; теги `{#ch5_2_vNNN}` /
  `{#ch5_2_th_NNN}` / `{#ch5_2_cNNN}`; 5 строк с коллизиями `old` получили
  явные теги), спрайты 309/500/593/963 (PROVISIONAL, внесены в
  `sprite_id_map.csv`), скрипт собирается генератором `tools/gen_ch5_2_script.py`,
  `tl` — `tools/gen_ch5_2_tl.py`, все проверки OK (pre-check — 0 кандидатов;
  аудиты A и C — 18 кандидатов, все с диспозициями в `reports/ch5/2.md`).
- [x] **Смысловой анализатор, часть 2** — Фаза 1 (слепая) 2026-10-22,
  Фаза 2 (разбор evidence) 2026-10-22: 20 кандидатов → 6 CONFIRMED_ERROR/FIXED,
  2 FALSE_POSITIVE, 12 OPTIONAL; 6 правок RU внесены в `tools/ch5_2_ru.py`,
  `tl` пересобран, проверки OK. Evidence: `reports/sma/ch5/2/analysis/`.
- [x] **Пол Уэзерби** — решение **изменено на женский пол** (2026-10-22 (5)):
  `僕` в монологе части 2 — **текст пьесы**, собственная речь Уэзерби — `わたし`
  (×7 в главе); правки в частях 1 (`ch5_w_005/006/007`) и 4
  (`ch5.4_w_003/005/008`), запись в `reports/log.md` (2026-10-22 (5)).
- [x] **Название пьесы 『双月天女』** — выровнено с `dictionary.md` (双月 → Twin
  Moons / Луны-Близнецы): EN «The Maiden of the Twin Moons» / RU «Девушка
  Луны-Близнецы»; правки в части 2 (`tools/ch5_2_en.py`, `tools/ch5_2_ru.py`,
  `game/chapters/5/script-ch5_2.rpy`, `game/tl/{japanese,russian}/dialogs.rpy`,
  `reports/ch5/2.md`), запись в `reports/log.md` (2026-10-22).
- [x] **Часть 3 (сцены 300–314)** — завершена 2026-10-22 (`reports/ch5/3.md`):
  127 голосов `ch5.3_*` (манифест + ASR по id + ogg), tl 159×2 (127 реплик +
  23 мысли + 9 пунктов меню; теги `{#ch5_3_vNNNN}` (7 строк с коллизиями
  `old` с чужими частями) / `{#ch5_3_th_NNN}` (все мысли); пункты меню без
  тегов — коллизий нет), спрайты
  572/632/638/863/867/869 (PROVISIONAL, внесены в `sprite_id_map.csv`),
  `h` (Анриетта) — `define` и `char_data` уже были, скрипт собирается
  генератором `tools/gen_ch5_3_script.py`, `tl` — `tools/gen_ch5_3_tl.py`,
  все проверки OK (pre-check — 0 кандидатов; аудиты A и C — см. отчёт части).
  Сцена 309 — техпереход PS2, недостижима в графе: вынесена в отдельный лейбл
  `ch5_3_sc309` (текста нет).
- [x] **Смысловой анализатор, часть 3** — Фаза 1 (слепая) 2026-10-22,
  Фаза 2 (разбор evidence) 2026-10-22: 17 кандидатов → 4 CONFIRMED_ERROR/FIXED
  (по `tools/ch5_3_ru.py` / `tools/ch5_3_en.py`), 5 FALSE_POSITIVE/DISPUTED;
  `tl` пересобран, проверки OK. Evidence: `reports/sma/ch5/3/analysis/`.
- [x] **Часть 4 (основная линия 315–319 + extra-блоки 1383–1407)** — завершена
  2026-10-22 (`reports/ch5/4.md`): 137 голосов `ch5.4_*` (манифест + ASR + ogg),
  tl 174×2 (135 реплик + 24 мысли + 15 пунктов меню; теги `{#ch5_4_vNNNN}` /
  `{#ch5_4_th_NNN}` / `{#ch5_4_cNNN}`), спрайты 430/507/634/808/810/865/871/1063
  (PROVISIONAL, внесены в `sprite_id_map.csv`), пять extra-блоков — отдельные
  лейблы `ch5_4_a`…`ch5_4_e` (`call`/`return`), скрипт собирается генератором
  `tools/gen_ch5_4_script.py`, `tl` — `tools/gen_ch5_4_tl.py`, все проверки OK
  (pre-check — 0 кандидатов; аудиты A и C + анализатор Фазы 1–2 — 33 кандидата,
  диспозиции в `reports/ch5/4.md`).
- [x] **Часть 5 (сцены 320–334)** — завершена 2026-10-22 (`reports/ch5/5.md`):
  126 голосов `ch5.5_*` (манифест + ASR + ogg), tl 142×2 (125 реплик + 8 мыслей
  + 9 пунктов меню; 15 inline-тегов `{#ch5_5_*}` снимают коллизии `old`),
  спрайт 502 (PROVISIONAL, внесён в `sprite_id_map.csv`), один лейбл `ch5_5`,
  скрипт собирается генератором `tools/gen_ch5_5_script.py`, `tl` —
  `tools/gen_ch5_5_tl.py`, все проверки OK (pre-check — 0 кандидатов ×3;
  аудиты A и C + анализатор Фазы 1–2 — 29 находок → 34 диспозиции в
  `reports/ch5/5.md`; конвенция многоточий — `tools/check_ellipsis_ja.py`,
  legacy-строки частей 3–4 отложены — запись в `reports/log.md` (2026-10-22 (8))).

- [x] **tndl** (2026-10-31, `T20261031-154035-97bf`): 32 вставки (21×−30 / 10×+30 / 1 `None`) = канон `chapter_06`, 32 stale-комментария удалены; гейт `date()` — `ch5_10:56`

---

## 📊 Глава 6 — `chapter_07` (家出のお姫様) ✅

**Статус:** ✅ Готова. Все части портированы (ч6_1 = src 344–355 + extra 1429–1448; ч6_2 = src 361–374; ч6_3 = дата-блок 1164–1168); 48 .ogg (S3); полный аудит (precheck + A + C + analyzer F1/F2, 16 RU-правок, S4); WIP-дозакрытие S2; route-5 подключён; W6-заглушки id(40/43/262/263) — PROVISIONAL; выход `jump ch7`.

Примечание: в источнике номеров сцен 356–360 нет — источник идёт 355 → 361 (нумерация не последовательна); «сцены 344–374» в плане = диапазон по числу, не ID.

- [x] **tndl** (2026-10-31, `T20261031-015233-a0c8` S2): 13 вставок (8×−30 / 4×+40 / 1 `None`) = канон `chapter_07`; инвентарь — `reports/tndl_port_fix.md` §6 (решение «чужой WIP не трогать» заменено решением пользователя 2026-10-31 «продолжай работу с шестой главой»).
- RECONCILE (2026-10-31, S2): 4 JA-`new` ch6_2-мыслей без `（ ）` при `（ ）` в источнике (L657/881/1002/1035) — JA не редактируется, правка только по решению пользователя (`reports/log.md` 2026-10-31 (4)).

- [x] `chapters/6/script-ch6_1.rpy` — EN/RU и TL-пары переведены, placeholders устранены; аудит завершён, ID 10307 проверен как неиспользуемый в S1
- [x] Источник: `ps2_source/chapters/chapter_07_家出のお姫様.txt` (56 сцен, 431 голосовых, 25 extra)
- [x] Сцены: 344–374 (ядро; в источнике нет ID 356–360 — идёт 355 → 361)
- [x] Требуется создать минимум **4 части** (431 ÷ 115 ≈ 4) — созданы 3 (ч6_1 + ч6_2 + ч6_3)
- [x] Вход: `jump ch6` из главы 5 (route-5 в `ch5_11_scene_343`, 2026-10-31 (6))
- [x] Выход: `jump ch7` — подключён 2026-11-09 (S3 ч7_3: 2 хука в `script-ch6_3.rpy`); PROVISIONAL снят
- [ ] Планируемые части:
  - [x] `ch6_1.rpy` — scenes 344–355 + extra 1429–1448 (EN/RU переведены; аудит пройден; 237 OGG checked)
   - [x] `ch6_2.rpy` — scenes 360–374 (133 voices; EN/RU/TL translated; audits A/B-equivalent/C, analyzer, grammar/style complete; image warnings preserved)
  - [x] `ch6_3.rpy` — дата-блок 1164–1168 (Henrietta night date; 48 голосовых; триггер — сцена 374 в ch6_2; порт S1 завершён 2026-10-31, отчёт reports/ch6/3.md; 48 .ogg (S3); аудиты S4)
  - [x] extra-route 1429–1448 (в `ch6_1`)
  - [x] даты 1164–1168 — `ch6_3` (S1/S3 завершены 2026-10-31)
- [x] Голоса: `ch6_*` (ch6_3: 48 .ogg, voice_convert.md/voice_check.md OK)
- [x] Перевод EN/RU: в `tl/{japanese,russian}/`
- [x] Пройдены все `project-checks`

---

## 📊 Глава 7 — `chapter_08` (失望のお姫さま) ✅

**Статус:** ✅ Готова. Все три части портированы 2026-11-09 (S2/S1 + S3); вход `jump ch7` подцеплен из гл. 6; выход `jump ch8` (гл. 8 портирована). Полный SMA-аудит главы проведён 2026-11-09 (S5): precheck 0 кандидатов (239/239), A + C + Analyzer F1/F2, 12 правок (10 RU + 2 EN) по CONFIRMED_ERROR, 4 кандидата PRESERVED; заглушки id(41/43/52/53/54) и спрайты 471/572/779/781/786/790/792 — PROVISIONAL.

- [x] Вход: `jump ch7` из главы 6
- [x] Источник: `ps2_source/chapters/chapter_08_失望のお姫さま.txt` (35 сцен, talk 336 / голосовых 331, 5 extra)
- [x] Границы частей: ch7_1 = 375–388 (140 голосов); ch7_2 = 389–399 (96); ch7_3 = 400–404 (52) + extra 1169–1173 (43)
- [x] Часть 1 `script-ch7_1.rpy` (сцены 375–388) ✅ 2026-11-09: port EN (в сценарии),
  голоса `ch7_*` ×140 (.ogg OK), old/new в jal/ru (152 пары×2), overlay K=12,
  3 меню × 3 пункта; `check_project` → только designed E7 (jump ch7_2, часть 2),
  renpy_syntax OK; отчёт `reports/ch7/1.md`
  - ⚠️ PROVISIONAL: EN-титул 'The Disappointed Princess'; спрайты 572/621/1061/1063/1065;
    фон-заглушки id(41)/id(53)/id(54)/id(264) — в image_id_map filename пуст
  - ⏳→✅ Аудиты A/B/C + analyzer — выполнены 2026-11-09 (S5): C-105-01 (c378 «на всякий случай»), C-208-01 (h_002 «опасалась»), C-239-01 (h_005 «Казалось бы»), C-502-01 (w_004 декларация), C-588-01 (s_032+c387 «оправдание») — FIXED; l_007/l_014 — PRESERVED
  - ✅ Часть 2/3 тоже закрыты аудитом — сводка в `reports/ch7/3.md` §13; evidence в `reports/sma/ch7/{1,2,3}/` и `chapter/analysis/`
- [x] `ch7_2.rpy` — scenes 389–399 ✅ 2026-11-09: port EN (в сценарии),
  голоса `ch7.2_*` ×96 (.ogg OK, convert/check OK), old/new в jal/ru (104 пары×2),
  2 меню × 3 пункта (merge inline); overlay K — нет; `check_project` → только
  designed E7 (jump ch7_3, часть 3); renpy_syntax OK; отчёт `reports/ch7/2.md`
  - ⚠️ PROVISIONAL: спрайты 471/572; некартинки 1017/1019/1111 (не показываются);
    фон-заглушки id(54)/id(52); новый говорящий `es` (Солдат ES);
    «закулисный зачинщик» (RU 黒幕); строчка `reports/_x395a_here.txt` к удалению
  - ⏳→✅ Аудиты A/B/C + analyzer — выполнены 2026-11-09 (S5): C-1016-01 (h_008: あなたがた «вы», EN+RU) — FIXED; s_017 «чёрт возьми» — PRESERVED (CHARACTER VOICE)
- [x] `ch7_3.rpy` — scenes 400–404 + extra 1169–1173 ✅ 2026-11-09 (S3): port EN (в сценарии),
  голоса `ch7.3_*` ×95 (.ogg OK, convert/check OK), old/new в jal/ru (102 пары×2:
  dialogs 95 + thoughs 1 + choises 6), 1 меню (ветки 401–403 inline) + меню дат,
  дата-гейт Анриетты (`zero_tundele >= 211` → `sp_l1`, K=12), `tndl(50)`/`tndl(-40)`;
  hook ch6_3 → `jump ch7`; `check_project` OK, renpy_syntax ч7/ч6 OK; отчёт `reports/ch7/3.md`
- выход `jump ch8`; «мадемуазель Уэзерби»;
    спрайт 790 отсутствует (не показывается); PROV-спрайты 779/775/781/786/792/572;
    фон-заглушки id(43)/id(52); 22 STV сайто-оперы декодированы заново (48 kHz/mono);
    4 wav Сиесты продублированы под «чистыми» именами (чужой префикс `tabitha `)
  - ⏳→✅ Аудиты A/B/C + analyzer — выполнены 2026-11-09 (S5): C-1210-01 (l_007 гипотетическая рамка), C-1294-01 (h_005 籠絡 «переманить»), C-1328-01 (th_404a «вдвойне»/конъектура, EN+RU) — FIXED; g_002 — PRESERVED (CHARACTER VOICE)
- [x] Голоса: `ch7_*` (331 голосовых = ровно все [voice] источника: ч7_1 = 140, ч7_2 = 96, ч7_3 = 95; talk 336 вкл. 4 мысли + 1 no-voice; convert/check OK; сквозная верификация S4 2026-11-09 — позиционные id, манифест, ogg, CSV-пометки: без расхождений)
- [x] Перевод EN/RU: в `tl/{japanese,russian}/` (256+102 = 358 пар×2)
- [x] Пройдены все `project-checks` (2026-11-09: check_project errors=0, renpy_syntax,
  voice_transcriptions, placeholders, assets, typography ru/en — OK)
- [x] SMA-аудит (S5, 2026-11-09): omission precheck 0 (239/239) → Фаза 1 blind (13 находок) → A×3 + C×3 → Analyzer Фаза 2: 9 CONFIRMED_ERROR → FIXED (10 RU + 2 EN строк, пакер `tools/apply_ch7_phase2_fixes.py`), 4 кандидата PRESERVED → check_project/typography/renpy_syntax OK

---

## 📊 Глава 8 — `chapter_09` (決意のお姫様) ✅

**Статус:** ✅ Завершена (3 части: ch8_1, ch8_2, ch8_3).

- [x] `chapters/8/` — создана `script-ch8_1.rpy` (сцены 405–416, 125 голосов)
- [x] Источник: `ps2_source/chapters/chapter_09_決意のお姫様.txt` (24 сцены, 378 голосовых, 0 extra)
- [x] Сцены: 405–428 (ядро)
- [x] Созданы 3 части (378 ÷ 115 ≈ 3.3)
- [x] Вход: `jump ch8` из главы 7
- [x] Выход: `jump ch9`
- [ ] Планируемые части:
  - [x] `ch8_1.rpy` — scenes 405–416 ✅ завершена (EN + JA/RU tl, голоса .ogg)
  - [x] `ch8_2.rpy` — scenes ~417–~423 ✅ завершена (EN + JA/RU tl, голоса .ogg, E7 debt resolved)
  - [x] `ch8_3.rpy` — scenes ~424–428 ✅ завершена (EN + JA/RU tl, голоса .ogg, E7 debt resolved)
- [x] Голоса: `ch8_*` — манифест обновлён, 125 + 90 + 152 = 367 .ogg сконвертировано
- [x] Перевод EN/RU: в `tl/{japanese,russian}/` — ch8_1, ch8_2, ch8_3 завершены
- [x] Пройдены все `project-checks` (check_project: RESULT: OK, check_renpy_syntax: OK, audio_converter check: OK)

---

## 📊 Глава 9 — `chapter_10` (魅惑のお姫様) ✅
### 📊 Глава 10 (предварительно) — `chapter_11` (突然のスカウト) ✅
* `script-ch10_1.rpy` (часть 1 из 5): сцены 431-446

**Статус:** ✅ Завершена (1 часть, scenes 429–430)

- [x] `chapters/9/` — глава портирована полностью (scenes 429–430, 1 часть)
- [x] Источник: `ps2_source/chapters/chapter_10_魅惑のお姫様.txt` (2 сцены, 120 голосовых, 0 extra)
- [x] Сцены: 429–430 (ядро)
- [x] **1 часть** (120 голосовых ≈ 1 часть) ✅
- [x] Вход: `jump ch9` из главы 8 (формат главы — `jump attention`)
- [x] Выход: `jump attention` — финал главы (конец игры)
- [x] Планируемая часть:
  - [x] `ch9_1.rpy` — scenes 429–430
- [x] Голоса: `ch9_*` — 108 голосов, манифест voice_id_map.csv, .ogg конвертированы
- [x] Перевод EN/RU: в `tl/{japanese,russian}/` (выполнено)
- [x] Пройдены все `project-checks` — RESULT: OK (0 ошибок)

---

## 📊 Глава 10 — `chapter_11` (突然のスカウト) ✅

**Статус:** ✅ Завершена: ядро 431–466 в 3 частях + даты 1174–1178 / 1449–1468

  [цикл ch2-5: **Статус:** ❌ Не начата.]

- [x] `chapters/10/` — папка создана, часть 1 портирована
- [x] Источник: `ps2_source/chapters/chapter_11_突然のスカウト.txt` (61 сцена, 492 голосовых, 25 extra)
- [x] Сцены: 431–446 (ядро, часть 1)
- [x] Требуется создать **4-5 частей** (492 ÷ 115 ≈ 4.3)
- [x] Вход: `jump ch10` из главы 9
- [x] Выход: `jump attention` — финал части 1
- [x] Планируемые части:
  - [x] `ch10_1.rpy` — scenes 431–446 (174 dialogue, 144 voice) ✅
  - [x] `ch10_2.rpy` — scenes 451–466 (136 dialogue, 121 voice) ✅
  - [x] `ch10_3.rpy` — scenes 467+ — **не требуется**: сцена 467 уже входит в главу 12 (проектная папка `chapters/11/`, источник `chapter_12_ハルナの決義.txt`); ядро главы 10 (сцены 431–466) полностью портировано.
- [x] Даты (25 extra scenes 1174–1178, 1449–1468) — портированы в `chapters/10/script-ch10_3.rpy`
- [x] Голоса: `ch10_*` — 265 голосов (144 + 121), манифест voice_id_map.csv, .ogg конвертированы
- [x] Перевод EN/RU: в `tl/{japanese,russian}/` (выполнено)
- [x] Пройдены все `project-checks` — RESULT: OK (0 ошибок)

---

## 📊 Глава 11 — `chapter_12` (ハルナの決意) ✅

**Статус:** ✅ Глава 11 полностью: ядро 467–509 + меню сцены 467 + date-ветка 1179–1183 + extra-сцены 1876–1914.**

  [цикл ch2-5: **Статус:** ❌ Не начата.]

**✅ Закрыто (задача S3, 2026-11-24):** меню сцены 467 (468/469/470) в `ch11_1`; date-гейты 506–509 → `date_haruna_ch11` → 1183 → `ch12`; карта 471 → 1876/1881/1886/1890 и карта 483 → 1895/1900/1905/1910 (`sprite_choice`), extra-сцены в `game/chapters/extra/script-ch11_extra.rpy`. Пары old/new в обоих `tl/`, 249 голосов в манифесте (ogg — внешнее медиа, на хосте каталога нет). Проверки: `check_project.py` RESULT: OK, syntax/typography OK.

- [x] `chapters/11/` — папка создана, `script-ch11_1.rpy`, `script-ch11_2.rpy`, `script-ch11_3.rpy` (стаб)
- [x] Источник: `ps2_source/chapters/chapter_12_ハルナの決意.txt` (43 ядра + 44 extra, 550 голосовых)
- [x] Сцены: 467–477 портированы (ядро 467–509)
- [x] Части 3–4 созданы: 478–499 и 500–509
- [x] Вход: `jump ch11` из главы 10
- [x] Выход: `jump ch12` (последняя часть, `ch11_4`; был `jump attention`, изменено при подключении главы 12)
- [x] `ch11_1.rpy` — scenes 467–471 (32 голоса, EN/RU, проверки — OK, ревизия 2026-11-17: Saito/Сайто, без префиксов и скобок в EN/RU)
  - [x] EN-база, JA/RU `tl`, голоса в манифесте, `.ogg`, отчёт `reports/ch11/1.md`
- [x] `ch11_2.rpy` — scenes 472–477 ✅ (81 реплика / 77 голосов + 3 menu)
  - [x] EN-база в сценарии (81 строка)
  - [x] Голоса в `references/voice_id_map.csv` (77 rows, всего ch11 — 109)
  - [x] `.ogg` конвертированы (77, `audio_converter.py check` → 109/109 OK)
  - [x] `tl/japanese/ch11_2_{dialogs,choises}.rpy` (81 + 3 old/new)
  - [x] `tl/russian/ch11_2_{dialogs,choises}.rpy` (81 + 3 old/new, типографика OK)
  - [x] Пройдены все `project-checks` — RESULT: OK (0 ошибок)
  - [x] Отчёт: `reports/ch11/2.md`
- [x] `ch11_3.rpy` — scenes 478–499 ✅ (149 реплик / 126 голосов + 4 menu); EN-база, JA/RU `tl`, голоса в манифесте, `.ogg`, отчёт `reports/ch11/3.md`
- [x] `ch11_4.rpy` — scenes 500–509 ✅ (76 реплик / 65 голосов + 2 menu); EN-база, JA/RU `tl`, голоса в манифесте, `.ogg`, отчёт `reports/ch11/4.md`
- [x] `script-ch11_5.rpy` — date-ветка 1179→1183→`ch12` ✅ (57 голосов, 3 меню-варианта); `tl/{japanese,russian}/ch11d_{dialogs,choises}.rpy`
- [x] `game/chapters/extra/script-ch11_extra.rpy` — extra-сцены 1876–1914 ✅ (192 голоса, 8 карт/меню); `tl/{japanese,russian}/ch11_x_{dialogs,choises}.rpy`
- [x] Меню сцены 467 + карты 471/483 — `tl/{japanese,russian}/ch11_1_choises.rpy`
- [x] Отчёт: `reports/ch11/5.md`
- [x] Пройдены все `project-checks` — `check_project.py` RESULT: OK, syntax/typography/placeholders/assets OK, `audio_converter.py check` OK, pre-check 0 кандидатов
---

## 📊 Глава 12 — `chapter_13` (もう一人のハルナ) ✅

**Статус:** ✅ Ядро 510–548 портировано полностью (части 1–4); date-сцены 1179–1914 — вне порции.**

- [x] `chapters/12/` — `script-ch12_1..4.rpy`
- [x] Источник: `ps2_source/chapters/chapter_13_もう一人のハルナ.txt` (39 сцен, 450 голосовых, 0 extra)
- [x] Сцены 510–548 портированы полностью (400 голосов)
- [x] Вход: `jump ch12` из главы 11 (`ch11_4`)
- [x] Выход: `jump ch13` (стаб `chapters/13/script-ch13.rpy` создан)
- [x] Части:
  - [x] `ch12_1.rpy` — scenes 510–524 ✅ (124 реплики / 115 голосов + 2 menu, титул); аудиты завершены
  - [x] `ch12_2.rpy` — scenes 525–534 ✅ (124 реплики / 119 голосов + 2 menu); аудиты завершены
  - [x] `ch12_3.rpy` — scenes 535–543 ✅ (136 реплик / 119 голосов + 1 menu); `[voice 0]` без аудио — реплика есть, строки `voice` нет; аудиты — следующий шаг
  - [x] `ch12_4.rpy` — scenes 544–548 ✅ (61 реплика / 47 голосов + 1 menu); аудиты — следующий шаг
- [x] Голоса: `ch12_*` (400), все в манифесте, `.ogg` конвертированы
- [x] Перевод EN/RU: `tl/{japanese,russian}/ch12_1..4_*`
- [x] `project-checks` — RESULT: OK; аудиты A/C частей 1–2 завершены; части 3–4 — отдельный проход

---

## 📊 Глава 13 — `chapter_14` (炎の予感) ✅

**Статус:** ✅ Глава 13 портирована полностью (части 1–4: ядро 549–577 + extra 1469–1484, 1184–1188).**

  [цикл ch2-5: **Статус:** ❌ Не начата.]

- [x] `chapters/13/` — `script-ch13.rpy` (стаб), `script-ch13_1..4.rpy`
- [x] Источник: `ps2_source/chapters/chapter_14_炎の予感.txt` (50 сцен, 396 голосовых, 21 extra)
- [x] Сцены 549–563 + extra 1469–1484 портированы
- [x] Date-сцены 1184–1188 портированы в части 4 (ядро + extra завершены)
- [x] Вход: `jump ch13` из главы 12 (`ch12_4`)
- [x] Выход: `jump ch14` (стаб `chapters/14/script-ch14.rpy` создан)
- [x] Планируемые части:
  - [x] `ch13_1.rpy` — scenes 549–563 ✅ (140 реплик / 127 голосов + 4 menu + 3 menu); EN-база, JA/RU `tl`, `.ogg`, отчёт `reports/ch13/1.md`
  - [x] `ch13_2.rpy` — extra scenes 1469–1484 ✅ (111 реплик / 102 голосов + 3 menu); EN-база, JA/RU `tl`, `.ogg`, отчёт `reports/ch13/2.md`
  - [x] `ch13_3.rpy` — scenes 568–577 ✅ (70 реплик / 65 голосов + 2 menu); EN-база, JA/RU `tl`, `.ogg`, отчёт `reports/ch13/3.md`
  - [x] `ch13_4.rpy` — extra scenes 1184–1188 ✅ (72 реплики / 63 голоса + 1 menu); аудиты — отдельный проход
  - [ ] Остальные extra-сцены (1189+ и 1469+) — при необходимости
- [x] Голоса: `ch13_*` (127 + 102 + 65 + 63 = 357)
- [x] Перевод EN/RU: `tl/{japanese,russian}/ch13_1..4_*`
- [x] `project-checks` — RESULT: OK; аудиты частей 1–3 завершены (8+9+7 правок); часть 4 — отдельный проход

---

## 📊 Глава 14 — `chapter_15` (私のお兄ちゃん) ✅

**Статус:** ✅ Ядро 578–618 портировано полностью (части 1–4); extra 1489–1492 — опционально.**

  [цикл ch2-5: **Статус:** ❌ Не начата.]

- [x] `chapters/14/` — `script-ch14.rpy` (стаб), `script-ch14_1..4.rpy`
- [x] Источник: `ps2_source/chapters/chapter_15_私のお兄ちゃん.txt` (54 сцены, 444 голосовых, 13 extra)
- [x] Сцены 578–598 портированы (ядро 578–618)
- [x] Ядро 578–618 завершено в 4 частях
- [x] Вход: `jump ch14` из главы 13 (`ch13_4`)
- [x] Выход: `jump ch15` (стаб `chapters/15/script-ch15.rpy` создан)
- [x] Планируемые части:
  - [x] `ch14_1.rpy` — scenes 578–598 ✅ (131 реплика / 118 голосов + 3 menu + 4 move); JA/RU `tl`, `.ogg`, отчёт `reports/ch14/1.md`
  - [x] `ch14_2.rpy` — extra 1485–1488 ✅ (35 реплик / 35 голосов); отчёт `reports/ch14/2.md`
  - [x] `ch14_3.rpy` — scenes 599–608 ✅ (95 реплик / 90 голосов + 1 menu + 3 move); отчёт `reports/ch14/3.md`
  - [x] `ch14_4.rpy` — scenes 609–618 ✅ (90 реплик / 73 голоса + 2 menu); отчёт `reports/ch14/4.md`

  [цикл ch2-5: - [x] `ch13_1.rpy` — scenes 549–~560
  - [x] `ch13_2.rpy` — scenes ~560–~570
  - [x] `ch13_3.rpy` — scenes ~570–577
  - [x] Даты (21 extra scenes) — суб-части при необходимости
- [x] Голоса: `ch13_*`
- [x] Перевод EN/RU: в `tl/{japanese,russian}/`
- [x] Пройдены все `project-checks` — к завершении

---

## 📊 Глава 14 — `chapter_15` (私のお兄ちゃん) ✅

**Статус:** ✅ Портирована (дубль чернового плана; фактическое состояние — в разделе выше).

- [x] `chapters/14/` — `script-ch14.rpy` и `script-ch14_1..4.rpy` на месте
- [x] Источник: `ps2_source/chapters/chapter_15_私のお兄ちゃん.txt` (54 сцены, 444 голосовых, 13 extra)
- [x] Сцены: 578–618 (ядро)
- [x] Требуется создать **3-4 части** (444 ÷ 115 ≈ 3.9)
- [x] Вход: `jump ch14` из главы 13
- [x] Выход: `jump ch15`
- [x] Планируемые части:
  - [x] `ch14_1.rpy` — scenes 578–~590
  - [x] `ch14_2.rpy` — scenes ~590–~602
  - [x] `ch14_3.rpy` — scenes ~602–~615
  - [x] `ch14_4.rpy` — scenes ~615–618]
  - [x] Даты (13 extra scenes) — суб-части при необходимости
- [x] Голоса: `ch14_*` (118 + 35 + 90 + 73 = 316)
- [x] Перевод EN/RU: `tl/{japanese,russian}/ch14_1..4_*`
- [x] `project-checks` — RESULT: OK; аудиты части 1 завершены; частей 2–4 — следующий шаг

---

## 📊 Глава 15 — `chapter_16` (魔法の薬) ✅

**Статус:** ✅ Ядро 619–659 портировано полностью (части 1–4).**

  [цикл ch2-5: **Статус:** ❌ Не начата.]

- [x] `chapters/15/` — `script-ch15.rpy` (стаб), `script-ch15_1..4.rpy`
- [x] Источник: `ps2_source/chapters/chapter_16_魔法の薬.txt` (41 сцена, 407 голосовых, 0 extra)
- [x] Сцены 619–659 портированы полностью
- [x] Требуется создать **3-4 части** (407 ÷ 115 ≈ 3.5)
- [x] Вход: `jump ch15` из главы 14 (`ch14_4`)
- [x] Выход: `jump ch16` (стаб `chapters/16/script-ch16.rpy` создан)
- [x] Планируемые части:
  - [x] `ch15_1.rpy` — scenes 619–632 ✅ (119 реплик / 117 голосов + 3 menu); отчёт `reports/ch15/1.md`
  - [x] `ch15_2.rpy` — scenes ~632–~645
  - [x] `ch15_3.rpy` — scenes ~645–659
- [x] Голоса: `ch15_*`
- [x] Перевод EN/RU: в `tl/{japanese,russian}/`
- [x] Пройдены все `project-checks` — к завершении

---

## 📊 Глава 16 — `chapter_17` (微熱の使い手) ✅

**Статус:** ✅ Глава портирована целиком (660–669, одна часть).**

  [цикл ch2-5: **Статус:** ❌ Не начата.]

- [x] `chapters/16/` — `script-ch16.rpy` (стаб), `script-ch16_1.rpy`
- [x] Источник: `ps2_source/chapters/chapter_17_微熱の使い手.txt` (10 сцен, 138 голосовых, 0 extra)
- [x] Сцены: 660–669 (ядро)
- [x] **1-2 части** (138 ÷ 115 ≈ 1.2)
- [x] Вход: `jump ch16` из главы 15
- [x] Выход: `jump ch17`
- [x] Планируемые части:
  - [x] `ch16_1.rpy` — scenes 660–669
- [x] Голоса: `ch16_*`
- [x] Перевод EN/RU: в `tl/{japanese,russian}/`
- [x] Пройдены все `project-checks` — к завершении

---

## 📊 Глава 17 — `chapter_18` (女王の決断) ✅

**Статус:** ✅ Глава 17 портирована полностью (сцены 670–695).**

  [цикл ch2-5: **Статус:** ❌ Не начата.]

- [x] `chapters/17/` — `script-ch17.rpy` (стаб), `script-ch17_1.rpy`, `script-ch17_2.rpy`
- [x] Источник: `ps2_source/chapters/chapter_18_女王の決断.txt` (31 сцена, 282 голосовых, 5 extra)
- [x] Сцены: 670–695 (ядро)
- [x] **2 части** (282 ÷ 115 ≈ 2.5)
- [x] Вход: `jump ch17` из главы 16
- [x] Выход: `jump ch18` (стаб `chapters/18/script-ch18.rpy` создан)
- [x] Планируемые части:
  - [x] `ch17_1.rpy` — scenes 670–~682
  - [x] `ch17_2.rpy` — scenes ~682–695
- [x] Голоса: `ch17_*`
- [x] Перевод EN/RU: в `tl/{japanese,russian}/`
- [x] Пройдены все `project-checks` — к завершении

---

## 📊 Глава 18 — `chapter_19` (貴族の意地) ✅

**Статус:** ✅ Ядро 696–738 портировано полностью (части 1–4).**

  [цикл ch2-5: **Статус:** ❌ Не начата.]

- [x] `chapters/18/` — `script-ch18.rpy` (стаб), `script-ch18_1.rpy`, `script-ch18_2.rpy` (стаб)
- [x] Источник: `ps2_source/chapters/chapter_19_貴族の意地.txt` (48 сцен, 589 голосовых, 5 extra)
- [x] Сцены: 696–738 (ядро)
- [x] Портировано **4 части** (589 ÷ 115 ≈ 5.1; границы уточнены)
- [x] Вход: `jump ch18` из главы 17
- [x] Выход: `jump ch19`
- [x] Планируемые части:
  - [x] `ch18_1.rpy` — scenes 696–~708
  - [x] `ch18_2.rpy` — scenes ~708–~720
  - [x] `ch18_3.rpy` — scenes ~720–~731
  - [x] `ch18_4.rpy` — scenes ~731–~738
  - [x] даты (5 extra scenes) — суб-часть
- [x] Голоса: `ch18_*`
- [x] Перевод EN/RU: в `tl/{japanese,russian}/`
- [x] Пройдены все `project-checks` — к завершении

---

## 📊 Глава 19 — `chapter_20` (小悪魔と春風の協奏) ✅

**Статус:** ✅ Завершена (3 части, 739–768).

- [x] `chapters/19/` — `script-ch19_1..3.rpy` (все 3 части); ✅ глава 19 завершена
- [x] Источник: `ps2_source/chapters/chapter_20_小悪魔と春風の協奏曲.txt` (30 сцен, 378 голосовых, 0 extra)
- [x] Сцены: 739–768 (ядро); ✅ ч.1: 739–749 (122), ч.2: 750–763 (126), ч.3: 764–768 (115); всего 363
- [x] **3-4 части** (378 ÷ 115 ≈ 3.3); часть 1 готова
- [x] Вход: `jump ch19` из главы 18
- [x] Выход: `jump ch20` (стаб `ch20` создан)
- [x] Планируемые части:
  - [x] `ch19_1.rpy` — scenes 739–~750
  - [x] `ch19_2.rpy` — scenes ~750–~760
  - [x] `ch19_3.rpy` — scenes ~760–768
- [x] Голоса: `ch19_*`
- [x] Перевод EN/RU: в `tl/{japanese,russian}/`
- [x] Пройдены все `project-checks` — к завершении

---

## 📊 Глава 20 — `chapter_21` (小悪魔のおしおき) ✅

**Статус:** ✅ Завершена (сцены 769–770).

- [x] `chapters/20/` — `script-ch20.rpy` (сцены 769–770, 143 голоса); ✅ глава завершена
- [x] Источник: `ps2_source/chapters/chapter_21_小悪魔のおしおき.txt` (2 сцены, 162 голосовых, 0 extra)
- [x] Сцены: 769–770 (ядро)
- [x] **1-2 части** (162 ÷ 115 ≈ 1.4)
- [x] Вход: `jump ch20` из главы 19
- [x] Выход: `jump ch21`
- [x] Планируемые части:
  - [x] `ch20_1.rpy` — scenes 769–770
- [x] Голоса: `ch20_*`
- [x] Перевод EN/RU: в `tl/{japanese,russian}/`
- [x] Пройдены все `project-checks` — к завершении

---

## 📊 Глава 21 — `chapter_22` (サイトのメイド) ✅

**Статус:** ✅ Завершена (4 части, 771–805).

- [x] `chapters/21/` — `script-ch21_1..4.rpy` на месте
- [x] Источник: `ps2_source/chapters/chapter_22_サイトのメイド.txt` (60 сцен, 541 голосовых, 25 extra)
- [x] Сцены: 771–805 (ядро)
- [x] Требуется создать **5 частей** (541 ÷ 115 ≈ 4.7)
- [x] Вход: `jump ch21` из главы 20
- [x] Выход: `jump ch22`
- [x] Планируемые части:
  - [x] `ch21_1.rpy` — scenes 771–~782
  - [x] `ch21_2.rpy` — scenes ~782–~793
  - [x] `ch21_3.rpy` — scenes ~793–~803
  - [x] `ch21_4.rpy` — scenes ~803–805
  - [ ] Даты (25 extra scenes) — суб-части
- [x] Голоса: `ch21_*`
- [x] Перевод EN/RU: в `tl/{japanese,russian}/`
- [x] Пройдены все `project-checks` — к завершении

---

## 📊 Глава 22 — `chapter_23` (料理の鉄人) ✅

**Статус:** ✅ Завершена (5 частей, 806–848 + extra 1209–1213).

- [x] `chapters/22/` — `script-ch22.rpy` + `script-ch22_2..5.rpy` (части 1–5, 806–848 + extra 1209–1213)
- [x] Источник: `ps2_source/chapters/chapter_23_料理の鉄人.txt` (48 сцен, 512 реплик, 472 голоса + 5 extra)
- [x] Сцены: 806–848 (ядро) + extra 1209–1213
- [x] **5 частей**: 99 + 102 + 113 + 100 + 58 = 472 голоса
- [x] Вход: `jump ch22` из главы 21
- [x] Выход: `jump ch23`
- [x] Планируемые части:
  - [x] `ch22.rpy` — 806–816 (99 голосов)
  - [x] `ch22_2.rpy` — 817–823 (102)
  - [x] `ch22_3.rpy` — 824–837 (113)
  - [x] `ch22_4.rpy` — 838–848 (100); `ch22_5.rpy` — extra 1209–1213 (58)
- [x] Голоса: `ch22_*` (472, .ogg сконвертированы)
- [x] Перевод EN/RU: в `tl/{japanese,russian}/`
- [x] Пройдены все `project-checks` — к завершении

---

## 📊 Глава 23 — `chapter_24` (沈黙の応援) ✅

**Статус:** ✅ Глава 23 портирована полностью (849–893, 343 голоса).

- [x] `chapters/23/` — `script-ch23.rpy` (849–867), `script-ch23_2.rpy` (868–878), `script-ch23_3.rpy` (879–893)
- [x] Источник: `ps2_source/chapters/chapter_24_沈黙の応援.txt` (45 сцен, 354 голосовых, 0 extra)
- [x] Сцены: 849–893 (ядро)
- [x] **3 части** (354 ÷ 115 ≈ 3.1)
- [x] Вход: `jump ch23` из главы 22
- [x] Выход: `jump ch24`
- [x] Планируемые части:
  - [x] `ch23.rpy` — 849–867 (124), `ch23_2.rpy` — 868–878 (104), `ch23_3.rpy` — 879–893 (115)
  - [x] `ch23_2.rpy` — scenes ~863–~878
  - [x] `ch23_3.rpy` — scenes ~878–893
- [x] Голоса: `ch23_*` (124, .ogg)
- [x] Перевод EN/RU: в `tl/{japanese,russian}/`
- [x] Пройдены все `project-checks` — к завершении

---

## 📊 Глава 24 — `chapter_25` (制服の魅力) ✅

**Статус:** ✅ Завершена (894–902).

- [x] `chapters/24/` — `script-ch24.rpy` на месте
- [x] Источник: `ps2_source/chapters/chapter_25_制服の魅力.txt` (9 сцен, 133 голосовых, 0 extra)
- [x] Сцены: 894–902 (ядро)
- [x] **1-2 части** (133 ÷ 115 ≈ 1.2)
- [x] Вход: `jump ch24` из главы 23
- [x] Выход: `jump ch25`
- [x] Планируемые части:
  - [x] `ch24_1.rpy` — scenes 894–902
- [x] Голоса: `ch24_*`
- [x] Перевод EN/RU: в `tl/{japanese,russian}/`
- [x] Пройдены все `project-checks` — к завершении

---

## 📊 Глава 25 — `chapter_26` (手紙の秘密) ✅

**Статус:** ✅ Завершена (4 части, 903–933 + extra).

- [x] `chapters/25/` — `script-ch25.rpy` и `script-ch25_2..4.rpy` на месте
- [x] Источник: `ps2_source/chapters/chapter_26_手紙の秘密.txt` (56 сцен, 507 голосовых, 25 extra)
- [x] Сцены: 903–933 (ядро)
- [x] **4-5 частей** (507 ÷ 115 ≈ 4.4)
- [x] Вход: `jump ch25` из главы 24
- [x] Выход: `jump ch26`
- [x] Планируемые части:
  - [x] `ch25_1.rpy` — scenes 903–~917
  - [x] `ch25_2.rpy` — scenes ~917–~930
  - [x] `ch25_3.rpy` — scenes ~930–933
  - [x] Даты (25 extra scenes) — суб-части (1214–1318, 1513–1532)
- [x] Голоса: `ch25_*`
- [x] Перевод EN/RU: в `tl/{japanese,russian}/`
- [x] Пройдены все `project-checks` — к завершении

---

## 📊 Глава 26 — `chapter_27` (タバサの秘密) ✅

**Статус:** ✅ Завершена (6 файлов, 934–971 + extra).

- [x] `chapters/26/` — `script-ch26.rpy`, `script-ch26_2..5.rpy`, `script-ch26_4b.rpy` на месте
- [x] Источник: `ps2_source/chapters/chapter_27_タバサの秘密.txt` (43 сцены, 612 голосовых, 5 extra)
- [x] Сцены: 934–971 (ядро)
- [x] **5-6 частей** (612 ÷ 115 ≈ 5.3)
- [x] Вход: `jump ch26` из главы 25
- [x] Выход: `jump ch27`
- [x] Планируемые части:
  - [x] `ch26_1.rpy` — scenes 934–~946
  - [x] `ch26_2.rpy` — scenes ~946–~957
  - [x] `ch26_3.rpy` — scenes ~957–~967
  - [x] `ch26_4.rpy` — scenes ~967–971
  - [x] даты (5 extra scenes) — суб-часть
- [x] Голоса: `ch26_*`
- [x] Перевод EN/RU: в `tl/{japanese,russian}/`
- [x] Пройдены все `project-checks` — к завершении

---

## 📊 Глава 27 — `chapter_28` (ハルナの秘密) ✅

**Статус:** ✅ Завершена (3 части, 972–998).

- [x] `chapters/27/` — `script-ch27.rpy`, `script-ch27_2.rpy`, `script-ch27_3.rpy` на месте
- [x] Источник: `ps2_source/chapters/chapter_28_ハルナの秘密.txt` (27 сцен, 346 голосовых, 0 extra)
- [x] Сцены: 972–998 (ядро)
- [x] **3 части** (346 ÷ 115 ≈ 3.0)
- [x] Вход: `jump ch27` из главы 26
- [x] Выход: `jump ch28`
- [x] Планируемые части:
  - [x] `ch27_1.rpy` — scenes 972–~983
  - [x] `ch27_2.rpy` — scenes ~983–~993
  - [x] `ch27_3.rpy` — scenes ~993–998
- [x] Голоса: `ch27_*`
- [x] Перевод EN/RU: в `tl/{japanese,russian}/`
- [x] Пройдены все `project-checks` — к завершении

---

## 📊 Глава 28 — `chapter_29` (夜の秘密) ✅

**Статус:** ✅ Завершена (999–1008).

- [x] `chapters/28/` — `script-ch28.rpy`, `script-ch28_1.rpy` на месте
- [x] Источник: `ps2_source/chapters/chapter_29_夜の秘密.txt` (10 сцен, 206 голосовых, 0 extra)
- [x] Сцены: 999–1008 (ядро)
- [x] **1-2 части** (206 ÷ 115 ≈ 1.8)
- [x] Вход: `jump ch28` из главы 27
- [x] Выход: `jump ch29`
- [x] Планируемые части:
  - [x] `ch28_1.rpy` — scenes 999–1008
- [x] Голоса: `ch28_*`
- [x] Перевод EN/RU: в `tl/{japanese,russian}/`
- [x] Пройдены все `project-checks` — к завершении

---

## 📊 Extra — `chapter_90`/`chapter_91` (特別イベントA/B) ✅

**Статус:** ✅ Портировано: `sp90`, `sp91` + `sp_d1`, `sp_l1`.

- [x] `chapters/extra/sp_l1.rpy` — портирована ✅ (первая тундэре-сцена, "A tsundere event occurred!")
- [x] `chapters/extra/sp90.rpy` — портирована ✅ (164 сцены, 966 голосов; `reports/extra/ch90.md`)
- [x] `chapters/extra/sp91.rpy` + `sp_d1.rpy` — портированы ✅ (164 сцены, 879 голосов; 77 NO AUDIO — `reports/extra/no_audio_ch91.md`)
- [x] Гейты вызова extra (`zero_tundele >= 211 / < 40`) в главах 1–7 — подключены 2026-11-20 через `tndl_call_extra()` (слоты 0..5 дэре и тундэре-block)
- [x] Источник: `ps2_source/chapters/chapter_90_*.txt` и `chapter_91_*.txt` — сверен
- [x] chapter_90: 164 сцены, 1040 голосовых, 53 choice
- [x] chapter_91: 164 сцены, 1149 голосовых, 58 choice
- [ ] Планируемые части (примерно, требует уточнения):
  - [x] `sp_l1.rpy` — первая сцена ✅
  - [ ] `sp_l2.rpy` … `sp_lN.rpy` — остальные сцены chapters 90/91
- [x] Голоса: `sp_*`
- [x] Перевод EN/RU: в `tl/{japanese,russian}/`
- [x] Пройдены все `project-checks` — к завершении

---

## 📋 Сводка по проверкам `check_project.py` (обновлено QA 2026-11-17)

### ✅ Активные ошибки: 0 (`RESULT: OK`)

Все ранее перечисленные ошибки E7/E3/E4/E5/W4 устранены; актуальное состояние — `reports/check_project.md` (ERROR 0, RESULT: OK).

### 🟡 Предупреждения: 312 (в основном W1 stale UI/dead keys)
- [x] W1: 276 stale old в UI/dead-записях — живые строки глав переведены (E4/E5=0)
- [x] W2: неиспользуемые ogg — без влияния на игру
- [x] W5: 0 live UI-строк без перевода
- [x] W6: заглушки id(K) с пустым filename — ожидают заполнения имени в image_id_map.csv

### 🟢 Инфо: 25
- [x] I1: все главы 0–9 портированы

---

## ✅ Порт extra-глав 90/91 завершён (бывший раздел «Следующая реализация»)

**Решение пользователя 2026-10-31** (задача `T20261031-154035-97bf`, S6):
гейты тундэре-шкалы установлены перед **всеми** дат-меню портированных глав —
`ch1_10`, `ch2_6`, `ch3_8`, `ch4_6`, `ch5_10`, `ch6_3`, `ch7_3` (`if zero_tundele >= 211:` →
`$ zero_tndl_no = tndl_pick(zero_dele_event)` → слот 0 → `call sp_l1`), но
реализован **только слот 0** (кормёжка `sp_l1`). Все прочие ветки шкалы
(тундэре `<40`, дэре-слоты 1..5) сейчас уходят в **fallthrough** — дата идёт
обычной линией. Следующий шаг реализации — порт оставшихся экстра-сцен:

- [x] **`chapter_90` — тундэре-блок** (условие `zero_tundele < 40` →
      `getTunScene()`, `SCENE_0003.txt:2555`): ошейник, слот 0 —
      сцены 1535–1537; вход — ветка `< 40` в семи гейтах (сейчас
      fallthrough); файл — новый `sp_*.rpy` в `game/chapters/extra/`.
- [x] **`chapter_91` — дэре-слоты 1..5** (при `>= 211`, слот `tndl_pick()`
      1..5 → `getDeleScene()`, `SCENE_0003.txt:2564`): все 6 дэре-сцен,
      кроме уже портированного слота 0 (`sp_l1`, id 1699).
- [x] Таблица `dlEventId/tnEventId → label` в `references/` по мере
      появления (AGENTS §6, `extra scenes:`).
- [x] После порта: снять пометки «не портирован → fallthrough» в комментариях
      гейтов (`script-ch1_10.rpy`, `script-ch2_6.rpy`, `script-ch3_8.rpy`,
      `script-ch4_6.rpy`, `script-ch5_10.rpy`) и обновить `references/routes.md`
      §1.2/§4.1/§4.2, а также статус PROVISIONAL «фоллбэк → обычное дат-меню»
      (`reports/ch1_sympathy_fix.md` §7).

Канон/основание: `getTunDeleScene():2485-2529`, `date():2551-2585`
(`ps2_source`); механика шкалы — `game/scripts/features/sympathy.rpy`
(`tndl()`, `tndl_pick()`); условия и статус порта — `references/routes.md`
§1.2/§4.1/§4.2; решение по `sp_l1` и ошейнику — `reports/ch1_sympathy_fix.md` §5.
Объём источника: `chapter_90` + `chapter_91` = сцены 1533–1860, 2189 реплик
(строка `chapters/extra/` в таблице соответствия).

---

## 📋 Приоритеты работы

### 🔥 Критические (блокируют развитие):
1. **Доделать `script-ch4_3.rpy`** — перевести JA текст, добавить old/new, реализовать меню, добавить метки
2. **Создать `script-ch4_4.rpy`** — портировать scenes 246–268
3. **Создать `script-ch4_5.rpy`** — портировать даты 1063–1382

### ⚡ Высокие (следующиe после главы 4):
4. **Начать главу 5** (`chapter_06` / 本当の想い) — 1470 голосовых
5. **Начать главу 6** (`chapter_07` / 家出のお姫様) — 431 голосовых

### 📈 Средние (могут параллелиться):
6. Заполнить `filename` для CG заглушек в `image_id_map.csv` (52 мест)
7. Очистить W1 (устаревшие `old` строки) в tl
8. Заполнить `filename` для BGM/SE в `image_id_map.csv`

### 📎 Технические задачи:
9. [ ] Сверерить `voice_id_map.csv` — все голоса должны иметь запись
10. [ ] Сверерить `transcriptions_ja_ru.csv` — все использованные строки помечены
11. [ ] Закрыть 377 незаписанных ASR-строк (chapters 2, 4, 5)
12. [ ] Протестировать интерактивный запуск игры в обоих языках
13. [ ] **Портировать extra-слоты тундэре/дэре-шкалы** — обязательный план
    ниже, раздел «🔜 Следующая реализация» (решение пользователя 2026-10-31,
    `reports/ch1_sympathy_fix.md` §5, задача `T20261031-154035-97bf`)
## 📊 Глава 5 (продолжение) — Дополнительные части

### 📋 План для оставшихся частей главы 5:

- [x] `ch5_7.rpy` — сцены 336-343 (техпереходы) + extra 1104-1114 (~80 голосов)
  - Ядро: сцены 336-340 (tech transitions), 341-342 (преамбула оперы), 343 (выбор дат)
  - Extra: даты 1104-1114
  - Ожидаемый объем: ~80 голосов

- [x] `ch5_8.rpy` — extra 1115-1128 (~115 голосов)

- [x] `ch5_9.rpy` — extra 1129-1143 (~115 голосов)

- [x] `ch5_10.rpy` — extra 1144-1158 (~115 голосов)

     - [x] `ch5_11.rpy` — extra 1159-1173 (~115 голосов)

- [ ] `ch5_12.rpy` — остатки extra 1174-1875

- [x] Голоса: обновить voice_id_map.csv для всех новых частей
- [x] Перевод EN/RU: в `tl/{japanese,russian}/`
- [x] Пройдены все `project-checks`

---

> **2026-11-19, ветка `review/ch6-21`:** финальная приёмка 47 частей — PASS WITH OPEN
> QUESTIONS. Статические проверки OK (errors=0); медиа- junction вне контейнера,
> runtime/SDK lint не запускались. Открытые вопросы (W6, defer/TNDL, voice-id) — в
> `reports/sma/ch6-21-final-acceptance.md` и `reports/log.md`.

> **2026-11-19, ветка `review/ch6-21`:** повторный независимый A — 37 находок, 21 FIXED
> (EN+RU с JA-доказательствами), новые run_id, старые evidence сохранены.
> Evidence: `reports/sma/ch6-21-a2-repeat.md`. Галочки не менялись.

> **2026-11-19, ветка `review/ch6-21`:** повторный независимый B — 26 находок, 17 FIXED
> (EN+RU с JA/events_full-доказательствами), новые run_id, старые evidence сохранены.
> Evidence: `reports/sma/ch6-21-b2-repeat.md`. Галочки не менялись.

> **2026-11-19, ветка `review/ch6-21`:** повторный независимый C — 27 находок, 15 FIXED
> (EN+RU с JA-доказательствами), новые run_id, старые evidence сохранены.
> Evidence: `reports/sma/ch6-21-c2-repeat.md`. Галочки не менялись.
