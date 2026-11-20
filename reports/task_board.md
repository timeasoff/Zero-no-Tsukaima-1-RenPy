# Доска задач оркестратора (генерируется: python tools/task_board.py sync)


> **АКТУАЛИЗАЦИЯ 2026-11-20.** Отчёт исторический (срез на дату в заголовке),
> описывает только указанный в нём scope. Текущее состояние: **все главы 0–28
> портированы**; `ch5_11_scene_343` подключает 6 рутов к `ch17/ch13/ch25/ch21/ch6/ch10`;
> единственная конечная точка — `game_end` → `attention` (один `jump attention` во
> всей игре). Актуальная карта: `references/routes.md` (обновлён 2026-11-20),
> runtime-покрытие: `reports/qa/`. Упоминания «не портировано», «финал → attention»
> и «пусто» ниже относятся к моменту создания отчёта, не к текущему коду.


Состояние ведётся в `reports/task_board.json`; эта сводка — зеркало для человека.

## T20261018-075024-8aff — [closed] (закрыто 4 из 4)

* Запрос: Продолжить перевод главы 4 (chapter_05, トリスタニアの危機): часть 6 script-ch4_6.rpy - финал основной линии сцены 261-268 + решение по extra-блоку 1084-1103 (резка 3)
* Цель: `4_6`
* Создана: 2026-10-18 07:50:24
* Закрыта: 2026-10-21 21:37:43

| # | статус | режим | цель | заголовок |
|---|---|---|---|---|
| S1 | [x] done | `port-part` | `4_6` | Часть 6: порт сцен 261-268 + границы extra-блока 1084-1103 |
| S2 | [x] done | `voice-work` | `4_6` | Голоса части 6: манифест + ogg |
| S3 | [x] done | `full-audit` | `4_6` | Полный аудит части 6 |
| S4 | [x] done | `manual` | `4_6` | Финальные проверки и отчёт части 6 |

## T20261021-222616-85f3 — [closed] (закрыто 11 из 11)

* Запрос: Продолжить перевод главы 5 (chapter_06, 本当の想い): хвост core 341-343 + extra 1104-1163 (ветки состава/дат) + 1870-1875 (меню дат). Часть 7 = сцена 341 + route-диспетчер + ветки 1134/1139.
* Цель: `5_7`
* Создана: 2026-10-21 22:26:16
* Закрыта: 2026-10-30 04:58:07

| # | статус | режим | цель | заголовок |
|---|---|---|---|---|
| S1 | [x] done | `manual` | `5_1` | Часть 1 главы 5: разбор источника (chapter_06), определение границ по §3, порт сцен, EN/RU, голоса, tl, отчёт |
| S2 | [x] done | `manual` | `5_2` | Часть 2 главы 5 (сцены 285–299) |
| S3 | [x] done | `manual` | `5_3` | Часть 3 главы 5 (сцены 300–314) |
| S4 | [x] done | `manual` | `5_4` | Часть 4 главы 5 (сцены 315–319 + extra 1383–1407) |
| S5 | [x] done | `port-part` | `5_5` | Часть 5 главы 5 (сцены 320–335) |
| S6 | [x] done | `manual` | `5_6` | Часть 6 главы 5 (сцены 335-343 + extra 1408-1428) |
| S7 | [x] done | `manual` | `5_7` | Часть 7: сцена 341 (объявление ролей) + route-диспетчер checkRoute + ветки 1134 (Луиза) и 1139 (Сиеста) |
| S8 | [x] done | `manual` | `5_8` | Часть 8: ветки 1144 (Кюрке) и 1149 (Табаса) |
| S9 | [x] done | `manual` | `5_9` | Часть 9: ветки 1154 (Харуна) и 1159 (Анриетта) |
| S10 | [x] done | `manual` | `5_10` | Часть 10: сцена 342 (эпилог) + меню дат 1870-1875 + даты 1104/1109/1114 |
| S11 | [x] done | `manual` | `5_11` | Часть 11: даты 1119/1124/1129 + выход сцены 343 (в главу 6) |

## T20261030-045831-4ee7 — [closed] (закрыто 2 из 2)

* Запрос: Продолжить перевод главы 6 (chapter_07, 家出のお姫さま): разбор источника, нарезка по сильным границам и порт первой части
* Цель: `6`
* Создана: 2026-10-30 04:58:31
* Закрыта: 2026-10-30 19:20:45

| # | статус | режим | цель | заголовок |
|---|---|---|---|---|
| S1 | [x] done | `first-launch` | `6_1` | Разбор главы 6 и порт первой части |
| S2 | [x] done | `port-part` | `6_2` | Порт второй части главы 6: сцены 360–374 |

## T20261031-015233-a0c8 — [closed] (закрыто 5 из 5)

* Запрос: Продолжить перевод главы 6: порт и перевод оставшихся extra-сцен chapter_07 после S1/S2
* Цель: `6`
* Создана: 2026-10-31 01:52:33
* Закрыта: 2026-11-01 17:27:23

| # | статус | режим | цель | заголовок |
|---|---|---|---|---|
| S1 | [x] done | `port-part` | `extra` | Порт extra-сцен 1164–1168 главы 6 |
| S2 | [x] done | `manual` | `6` | S0 WIP-finish ch6_1/ch6_2 (E4/E5/E11 + tndl) |
| S3 | [x] done | `voice-work` | `6_3` | Голоса ch6_3 (48 id) + огg + конвертация |
| S4 | [x] done | `full-audit` | `6_3` | Аудит ch6_3 (precheck + A/C + analyzer) |
| S5 | [x] done | `manual` | `6` | Финальные проверки + коммит |

## T20261031-033403-0df1 — [closed] (закрыто 5 из 5)

* Запрос: Схема рутов игры: references/routes.md — развилки, условия, симпатия по всей игре
* Цель: `extra`
* Создана: 2026-10-31 03:34:03
* Закрыта: 2026-10-31 04:59:42

| # | статус | режим | цель | заголовок |
|---|---|---|---|---|
| S1 | [x] done | `manual` | `extra` | Механика и шкала симпатии |
| S2 | [x] done | `manual` | `extra` | Развилки портированных глав |
| S3 | [x] done | `manual` | `extra` | Развилки источника (непортированные) |
| S4 | [x] done | `manual` | `extra` | Сборка routes.md |
| S5 | [x] done | `manual` | `extra` | Развилки источника (гл.18-29, 90, 91) |

## T20261031-054249-c81b — [closed] (закрыто 5 из 5)

* Запрос: Канон-таблица симпатий по PS2-коду (гл.02-06) + сверка порта главы 1 + пересчёт max/min Луизы по графу JA
* Цель: `1`
* Создана: 2026-10-31 05:42:49
* Закрыта: 2026-10-31 08:48:47

| # | статус | режим | цель | заголовок |
|---|---|---|---|---|
| S1 | [x] done | `manual` | `1` | Канон chapter_02 + сверка порта |
| S2 | [x] done | `manual` | `1` | max/min по графу JA |
| S3 | [x] done | `manual` | `1` | Канон глав 03-06 |
| S4 | [x] done | `manual` | `1` | Сборка канона и правка кода |
| S5 | [x] done | `manual` | `1` | Условие extra по коду |

## T20261031-154035-97bf — [closed] (закрыто 7 из 7)

* Запрос: Проверка всех реализованных частей на устаревшие пометки tndl («система не реализована») и пропущенные tndl-вызовы vs канон JA (events_full глав 01-07); замена комментариев и вставка вызовов, ch6 — только отчёт (чужой WIP)
* Создана: 2026-10-31 15:40:35
* Закрыта: 2026-10-31 16:43:32

| # | статус | режим | цель | заголовок |
|---|---|---|---|---|
| S1 | [x] done | `manual` | `-` | Аудит покрытия tndl: каждое событие TNDL из ps2_source/events_full глав 01-07 сопоставить с портом (якорь: LIKE->update_sympathy или соседний talk -> voice_id_map -> voice-строка, позиция внутри той же ветки/menю); классификация каждого события PORTED / STALE-COMMENT / MISSING / NO-ANCHOR; сверка значений и знаков 51 устаревшего комментария с JA; контроль ch1 = 32/32; инвентарь ch6 (13 событий, вкл. 4x+40) БЕЗ правок - чужой WIP. Выход: reports/tasks/T20261031-154035-97bf/s1_tndl_audit.md + CSV-план вставок (source_line, char/anchor, значение, файл, статус) |
| S2 | [x] done | `manual` | `-` | Правки по канону, главы 0 и 2: script-ch0.rpy - tndl(None) в начале главы (source chapter_01 line 6); script-ch2_1..8.rpy - tndl(None) после label ch2 + вставка всех tndl(+/-30) events_full chapter_03 по плану S1 (после соответствующего update_sympathy либо после якорной voice-строки в той же ветке) |
| S3 | [x] done | `manual` | `-` | Правки главы 3: заменить 17 устаревших комментариев (ch3_3, ch3_6, ch3_7, ch3_8) на реальные tndl(...) со значением из JA events_full chapter_04, вставить пропущенные молча события, tndl(None) после label ch3 |
| S4 | [x] done | `manual` | `-` | Правки главы 4: заменить 2 устаревших комментария (ch4_3) на реальные tndl(...) по JA chapter_05, вставить пропущенные молча события, tndl(None) после label ch4 |
| S5 | [x] done | `manual` | `-` | Правки главы 5: заменить 32 устаревших комментария (ch5_1..ch5_6, включая tndl(null)) на реальные tndl(...) строго по значениям JA events_full chapter_06; сверка последовательности 21x-30 / 10x+30 / 1xnull |
| S6 | [x] done | `manual` | `-` | Гейты date() перед дат-меню в ch2_6, ch3_8, ch4_6, ch5_10 по образцу ch1_10.rpy: if zero_tundele >= 211 -> zero_tndl_no = tndl_pick(zero_dele_event); слот 0 -> call sp_l1 с уникальным from + свой выход (fade/stop music -> продолжение после дат-меню этой главы), иначе fallthrough в portrait_choice; ветки <40 - fallthrough. Определить выход каждого гейта по структуре файла (что идёт после portrait_choice). Обязательно записать в reports/translation_plan.md планом следующую реализацию: порт extra-глав (chapter_90 тундэре-блок, дэре-слоты 1..5 chapter_91) |
| S7 | [x] done | `manual` | `-` | Финал: строка TNDL в references/ps2_to_renpy.csv; обновить references/routes.md (статус tndl и гейтов в гл.2-5); reports/log.md (все решения цикла, ch6 tndl deferred - чужой WIP, date-гейты как решено); reports/translation_plan.md (маркировка затронутых частей + обязательный план extra-глав 90/91); отчёт reports/tndl_port_fix.md; check_renpy_syntax.py + check_project.py -> OK по моим файлам; git commit порции БЕЗ чужого WIP (game/chapters/6/*, game/tl/russian/thoughs.rpy) |

## T20261109-160518-31b1 — [closed] (закрыто 6 из 6)

* Запрос: Продолжить перевод: глава 7 (chapter_08_失望のお姫様) — порт с нуля, части ch7_1..ch7_3
* Цель: `7`
* Создана: 2026-11-09 16:05:18
* Закрыта: 2026-11-09 20:36:38

| # | статус | режим | цель | заголовок |
|---|---|---|---|---|
| S1 | [x] done | `port-part` | `7_2` | Часть 2 ch7_2 |
| S2 | [x] done | `port-part` | `7_1` | Часть 1 ch7_1: структура, резка, порт, EN/RU, tl, голоса |
| S3 | [x] done | `port-part` | `7_3` | Часть 3 ch7_3 (+ extra, вход jump ch7 / выход jump ch8) |
| S4 | [x] done | `voice-work` | `7` | Голоса главы 7: манифест, ogg, transcriptions |
| S5 | [x] done | `full-audit` | `7` | Аудит главы 7: precheck + A + C + analyzer |
| S6 | [x] done | `manual` | `7` | Финальные проверки и отчётность главы 7 |

## T20261109-203833-d2b6 — [closed] (закрыто 6 из 6)

* Запрос: Продолжить перевод: глава 8 (chapter_09_決意のお姫様) — порт с нуля, части ch8_1..ch8_4
* Цель: `8`
* Создана: 2026-11-09 20:38:33

| # | статус | режим | цель | заголовок |
|---|---|---|---|---|
| S1 | [x] done | `port-part` | `8_1` | Часть 1 ch8_1: структура, резка, порт, EN/RU, tl, голоса |
| S2 | [x] done | `voice-work` | `8` | Голоса главы 8: сквозная верификация, ogg, transcriptions |
| S3 | [x] done | `port-part` | `8_3` | Часть 3 (или 3+4) ch8_3: финал главы, выход jump ch9 или jump attention PROVISIONAL |
| S4 | [x] done | `full-audit` | `8` | Аудит главы 8: precheck + A + C + analyzer |
| S5 | [x] done | `port-part` | `8_2` | Часть 2 ch8_2 |
| S6 | [x] done | `manual` | `8` | Финальные проверки и отчётность главы 8 |

## T20261117-NEW-001 — [closed] (закрыто 4 из 4)

* Запрос: Продолжить перевод: глава 9 (chapter_10_魅惑のお姫様) — порт с нуля, части ch9_1
* Цель: `9`
* Создана: 2026-11-17 17:00:00

| # | статус | режим | цель | заголовок |
|---|---|---|---|---|
| S1 | [x] done | `port-part` | `9_1` | Часть 1 ch9_1: структура, резка, порт, EN/RU, tl, голоса |
| S2 | [x] done | `manual` | `9_1` | Голоса ch9_1: манифест + ogg конвертация |
| S3 | [x] done | `manual` | `9` | Аудит главы 9: precheck + A + C + analyzer |
| S4 | [x] done | `check_project.py до RESULT: OK; отчёты reports/ch9/*.md; обновить reports/translation_plan.md и reports/log.md` | `9` | Финальные проверки и отчётность главы 9 |

## T20261118-073145-091b — [closed] (закрыто 38 из 38)

* Запрос: Independent semantic audit A (lexical accuracy) JA->EN and JA->RU, project chapters 2-5, all existing parts; per-part evidence in reports/sma/chN/part/a/<run_id>.md
* Цель: `2`
* Создана: 2026-11-18 07:31:45
* Закрыта: 2026-11-18 16:50:12

| # | статус | режим | цель | заголовок |
|---|---|---|---|---|
| S1 | [x] done | `semantic-audit-a` | `2_1` | A audit 2_1 |
| S2 | [x] done | `semantic-audit-a` | `2_2` | A audit 2_2 |
| S3 | [x] done | `semantic-audit-a` | `2_3` | A audit 2_3 |
| S4 | [x] done | `semantic-audit-a` | `2_4` | A audit 2_4 |
| S5 | [x] done | `semantic-audit-a` | `2_4b` | A audit 2_4b |
| S6 | [x] done | `semantic-audit-a` | `2_4c` | A audit 2_4c |
| S7 | [x] done | `semantic-audit-a` | `2_5` | A audit 2_5 |
| S8 | [x] done | `semantic-audit-a` | `2_5b` | A audit 2_5b |
| S9 | [x] done | `semantic-audit-a` | `2_6` | A audit 2_6 |
| S10 | [x] done | `semantic-audit-a` | `2_7` | A audit 2_7 |
| S11 | [x] done | `semantic-audit-a` | `2_8` | A audit 2_8 |
| S12 | [x] done | `semantic-audit-a` | `3_1` | A audit 3_1 |
| S13 | [x] done | `semantic-audit-a` | `3_2` | A audit 3_2 |
| S14 | [x] done | `semantic-audit-a` | `3_3` | A audit 3_3 |
| S15 | [x] done | `semantic-audit-a` | `3_4` | A audit 3_4 |
| S16 | [x] done | `semantic-audit-a` | `3_5` | A audit 3_5 |
| S17 | [x] done | `semantic-audit-a` | `3_6` | A audit 3_6 |
| S18 | [x] done | `semantic-audit-a` | `3_7` | A audit 3_7 |
| S19 | [x] done | `semantic-audit-a` | `3_8` | A audit 3_8 |
| S20 | [x] done | `semantic-audit-a` | `3_9` | A audit 3_9 |
| S21 | [x] done | `semantic-audit-a` | `4_1` | A audit 4_1 |
| S22 | [x] done | `semantic-audit-a` | `4_2` | A audit 4_2 |
| S23 | [x] done | `semantic-audit-a` | `4_2b` | A audit 4_2b |
| S24 | [x] done | `semantic-audit-a` | `4_3` | A audit 4_3 |
| S25 | [x] done | `semantic-audit-a` | `4_4` | A audit 4_4 |
| S26 | [x] done | `semantic-audit-a` | `4_5` | A audit 4_5 |
| S27 | [x] done | `semantic-audit-a` | `4_6` | A audit 4_6 |
| S28 | [x] done | `semantic-audit-a` | `5_1` | A audit 5_1 |
| S29 | [x] done | `semantic-audit-a` | `5_2` | A audit 5_2 |
| S30 | [x] done | `semantic-audit-a` | `5_3` | A audit 5_3 |
| S31 | [x] done | `semantic-audit-a` | `5_4` | A audit 5_4 |
| S32 | [x] done | `semantic-audit-a` | `5_5` | A audit 5_5 |
| S33 | [x] done | `semantic-audit-a` | `5_6` | A audit 5_6 |
| S34 | [x] done | `semantic-audit-a` | `5_7` | A audit 5_7 |
| S35 | [x] done | `semantic-audit-a` | `5_8` | A audit 5_8 |
| S36 | [x] done | `semantic-audit-a` | `5_9` | A audit 5_9 |
| S37 | [x] done | `semantic-audit-a` | `5_10` | A audit 5_10 |
| S38 | [x] done | `semantic-audit-a` | `5_11` | A audit 5_11 |

## T20261118-074934-d6e9 — [closed] (закрыто 38 из 38)

* Запрос: Independent semantic audit B-equivalent (context/actors/logic) JA->EN and JA->RU, project chapters 2-5, all existing parts
* Цель: `2`
* Создана: 2026-11-18 07:49:34
* Закрыта: 2026-11-18 16:50:13

| # | статус | режим | цель | заголовок |
|---|---|---|---|---|
| S1 | [x] done | `manual` | `2_1` | B audit 2_1 |
| S2 | [x] done | `manual` | `2_2` | B audit 2_2 |
| S3 | [x] done | `manual` | `2_3` | B audit 2_3 |
| S4 | [x] done | `manual` | `2_4` | B audit 2_4 |
| S5 | [x] done | `manual` | `2_4b` | B audit 2_4b |
| S6 | [x] done | `manual` | `2_4c` | B audit 2_4c |
| S7 | [x] done | `manual` | `2_5` | B audit 2_5 |
| S8 | [x] done | `manual` | `2_5b` | B audit 2_5b |
| S9 | [x] done | `manual` | `2_6` | B audit 2_6 |
| S10 | [x] done | `manual` | `2_7` | B audit 2_7 |
| S11 | [x] done | `manual` | `2_8` | B audit 2_8 |
| S12 | [x] done | `manual` | `3_1` | B audit 3_1 |
| S13 | [x] done | `manual` | `3_2` | B audit 3_2 |
| S14 | [x] done | `manual` | `3_3` | B audit 3_3 |
| S15 | [x] done | `manual` | `3_4` | B audit 3_4 |
| S16 | [x] done | `manual` | `3_5` | B audit 3_5 |
| S17 | [x] done | `manual` | `3_6` | B audit 3_6 |
| S18 | [x] done | `manual` | `3_7` | B audit 3_7 |
| S19 | [x] done | `manual` | `3_8` | B audit 3_8 |
| S20 | [x] done | `manual` | `3_9` | B audit 3_9 |
| S21 | [x] done | `manual` | `4_1` | B audit 4_1 |
| S22 | [x] done | `manual` | `4_2` | B audit 4_2 |
| S23 | [x] done | `manual` | `4_2b` | B audit 4_2b |
| S24 | [x] done | `manual` | `4_3` | B audit 4_3 |
| S25 | [x] done | `manual` | `4_4` | B audit 4_4 |
| S26 | [x] done | `manual` | `4_5` | B audit 4_5 |
| S27 | [x] done | `manual` | `4_6` | B audit 4_6 |
| S28 | [x] done | `manual` | `5_1` | B audit 5_1 |
| S29 | [x] done | `manual` | `5_2` | B audit 5_2 |
| S30 | [x] done | `manual` | `5_3` | B audit 5_3 |
| S31 | [x] done | `manual` | `5_4` | B audit 5_4 |
| S32 | [x] done | `manual` | `5_5` | B audit 5_5 |
| S33 | [x] done | `manual` | `5_6` | B audit 5_6 |
| S34 | [x] done | `manual` | `5_7` | B audit 5_7 |
| S35 | [x] done | `manual` | `5_8` | B audit 5_8 |
| S36 | [x] done | `manual` | `5_9` | B audit 5_9 |
| S37 | [x] done | `manual` | `5_10` | B audit 5_10 |
| S38 | [x] done | `manual` | `5_11` | B audit 5_11 |

## T20261118-080327-6453 — [closed] (закрыто 38 из 38)

* Запрос: Independent pragmatic audit C (speech acts/undertext) JA->EN and JA->RU, project chapters 2-5, all existing parts
* Цель: `2`
* Создана: 2026-11-18 08:03:27
* Закрыта: 2026-11-18 16:50:13

| # | статус | режим | цель | заголовок |
|---|---|---|---|---|
| S1 | [x] done | `manual` | `2_1` | C audit 2_1 |
| S2 | [x] done | `manual` | `2_2` | C audit 2_2 |
| S3 | [x] done | `manual` | `2_3` | C audit 2_3 |
| S4 | [x] done | `manual` | `2_4` | C audit 2_4 |
| S5 | [x] done | `manual` | `2_4b` | C audit 2_4b |
| S6 | [x] done | `manual` | `2_4c` | C audit 2_4c |
| S7 | [x] done | `manual` | `2_5` | C audit 2_5 |
| S8 | [x] done | `manual` | `2_5b` | C audit 2_5b |
| S9 | [x] done | `manual` | `2_6` | C audit 2_6 |
| S10 | [x] done | `manual` | `2_7` | C audit 2_7 |
| S11 | [x] done | `manual` | `2_8` | C audit 2_8 |
| S12 | [x] done | `manual` | `3_1` | C audit 3_1 |
| S13 | [x] done | `manual` | `3_2` | C audit 3_2 |
| S14 | [x] done | `manual` | `3_3` | C audit 3_3 |
| S15 | [x] done | `manual` | `3_4` | C audit 3_4 |
| S16 | [x] done | `manual` | `3_5` | C audit 3_5 |
| S17 | [x] done | `manual` | `3_6` | C audit 3_6 |
| S18 | [x] done | `manual` | `3_7` | C audit 3_7 |
| S19 | [x] done | `manual` | `3_8` | C audit 3_8 |
| S20 | [x] done | `manual` | `3_9` | C audit 3_9 |
| S21 | [x] done | `manual` | `4_1` | C audit 4_1 |
| S22 | [x] done | `manual` | `4_2` | C audit 4_2 |
| S23 | [x] done | `manual` | `4_2b` | C audit 4_2b |
| S24 | [x] done | `manual` | `4_3` | C audit 4_3 |
| S25 | [x] done | `manual` | `4_4` | C audit 4_4 |
| S26 | [x] done | `manual` | `4_5` | C audit 4_5 |
| S27 | [x] done | `manual` | `4_6` | C audit 4_6 |
| S28 | [x] done | `manual` | `5_1` | C audit 5_1 |
| S29 | [x] done | `manual` | `5_2` | C audit 5_2 |
| S30 | [x] done | `manual` | `5_3` | C audit 5_3 |
| S31 | [x] done | `manual` | `5_4` | C audit 5_4 |
| S32 | [x] done | `manual` | `5_5` | C audit 5_5 |
| S33 | [x] done | `manual` | `5_6` | C audit 5_6 |
| S34 | [x] done | `manual` | `5_7` | C audit 5_7 |
| S35 | [x] done | `manual` | `5_8` | C audit 5_8 |
| S36 | [x] done | `manual` | `5_9` | C audit 5_9 |
| S37 | [x] done | `manual` | `5_10` | C audit 5_10 |
| S38 | [x] done | `manual` | `5_11` | C audit 5_11 |

## T20261118-110119-9c69 — [closed] (закрыто 38 из 38)

* Запрос: Blind Semantic Analyzer Phase 1 JA->EN and JA->RU for all ch2-5 parts
* Цель: `2`
* Создана: 2026-11-18 11:01:19
* Закрыта: 2026-11-18 16:50:13

| # | статус | режим | цель | заголовок |
|---|---|---|---|---|
| S1 | [x] done | `manual` | `2_1` | P1 blind 2_1 |
| S2 | [x] done | `manual` | `2_2` | P1 blind 2_2 |
| S3 | [x] done | `manual` | `2_3` | P1 blind 2_3 |
| S4 | [x] done | `manual` | `2_4` | P1 blind 2_4 |
| S5 | [x] done | `manual` | `2_4b` | P1 blind 2_4b |
| S6 | [x] done | `manual` | `2_4c` | P1 blind 2_4c |
| S7 | [x] done | `manual` | `2_5` | P1 blind 2_5 |
| S8 | [x] done | `manual` | `2_5b` | P1 blind 2_5b |
| S9 | [x] done | `manual` | `2_6` | P1 blind 2_6 |
| S10 | [x] done | `manual` | `2_7` | P1 blind 2_7 |
| S11 | [x] done | `manual` | `2_8` | P1 blind 2_8 |
| S12 | [x] done | `manual` | `3_1` | P1 blind 3_1 |
| S13 | [x] done | `manual` | `3_2` | P1 blind 3_2 |
| S14 | [x] done | `manual` | `3_3` | P1 blind 3_3 |
| S15 | [x] done | `manual` | `3_4` | P1 blind 3_4 |
| S16 | [x] done | `manual` | `3_5` | P1 blind 3_5 |
| S17 | [x] done | `manual` | `3_6` | P1 blind 3_6 |
| S18 | [x] done | `manual` | `3_7` | P1 blind 3_7 |
| S19 | [x] done | `manual` | `3_8` | P1 blind 3_8 |
| S20 | [x] done | `manual` | `3_9` | P1 blind 3_9 |
| S21 | [x] done | `manual` | `4_1` | P1 blind 4_1 |
| S22 | [x] done | `manual` | `4_2` | P1 blind 4_2 |
| S23 | [x] done | `manual` | `4_2b` | P1 blind 4_2b |
| S24 | [x] done | `manual` | `4_3` | P1 blind 4_3 |
| S25 | [x] done | `manual` | `4_4` | P1 blind 4_4 |
| S26 | [x] done | `manual` | `4_5` | P1 blind 4_5 |
| S27 | [x] done | `manual` | `4_6` | P1 blind 4_6 |
| S28 | [x] done | `manual` | `5_1` | P1 blind 5_1 |
| S29 | [x] done | `manual` | `5_2` | P1 blind 5_2 |
| S30 | [x] done | `manual` | `5_3` | P1 blind 5_3 |
| S31 | [x] done | `manual` | `5_4` | P1 blind 5_4 |
| S32 | [x] done | `manual` | `5_5` | P1 blind 5_5 |
| S33 | [x] done | `manual` | `5_6` | P1 blind 5_6 |
| S34 | [x] done | `manual` | `5_7` | P1 blind 5_7 |
| S35 | [x] done | `manual` | `5_8` | P1 blind 5_8 |
| S36 | [x] done | `manual` | `5_9` | P1 blind 5_9 |
| S37 | [x] done | `manual` | `5_10` | P1 blind 5_10 |
| S38 | [x] done | `manual` | `5_11` | P1 blind 5_11 |

## T20261118-122739-cb78 — [closed] (закрыто 38 из 38)

* Запрос: Analyzer Phase 2 evidence review A+B+C+blind P1 for all ch2-5 parts
* Цель: `2`
* Создана: 2026-11-18 12:27:39
* Закрыта: 2026-11-18 16:50:13

| # | статус | режим | цель | заголовок |
|---|---|---|---|---|
| S1 | [x] done | `manual` | `2_1` | P2 review 2_1 |
| S2 | [x] done | `manual` | `2_2` | P2 review 2_2 |
| S3 | [x] done | `manual` | `2_3` | P2 review 2_3 |
| S4 | [x] done | `manual` | `2_4` | P2 review 2_4 |
| S5 | [x] done | `manual` | `2_4b` | P2 review 2_4b |
| S6 | [x] done | `manual` | `2_4c` | P2 review 2_4c |
| S7 | [x] done | `manual` | `2_5` | P2 review 2_5 |
| S8 | [x] done | `manual` | `2_5b` | P2 review 2_5b |
| S9 | [x] done | `manual` | `2_6` | P2 review 2_6 |
| S10 | [x] done | `manual` | `2_7` | P2 review 2_7 |
| S11 | [x] done | `manual` | `2_8` | P2 review 2_8 |
| S12 | [x] done | `manual` | `3_1` | P2 review 3_1 |
| S13 | [x] done | `manual` | `3_2` | P2 review 3_2 |
| S14 | [x] done | `manual` | `3_3` | P2 review 3_3 |
| S15 | [x] done | `manual` | `3_4` | P2 review 3_4 |
| S16 | [x] done | `manual` | `3_5` | P2 review 3_5 |
| S17 | [x] done | `manual` | `3_6` | P2 review 3_6 |
| S18 | [x] done | `manual` | `3_7` | P2 review 3_7 |
| S19 | [x] done | `manual` | `3_8` | P2 review 3_8 |
| S20 | [x] done | `manual` | `3_9` | P2 review 3_9 |
| S21 | [x] done | `manual` | `4_1` | P2 review 4_1 |
| S22 | [x] done | `manual` | `4_2` | P2 review 4_2 |
| S23 | [x] done | `manual` | `4_2b` | P2 review 4_2b |
| S24 | [x] done | `manual` | `4_3` | P2 review 4_3 |
| S25 | [x] done | `manual` | `4_4` | P2 review 4_4 |
| S26 | [x] done | `manual` | `4_5` | P2 review 4_5 |
| S27 | [x] done | `manual` | `4_6` | P2 review 4_6 |
| S28 | [x] done | `manual` | `5_1` | P2 review 5_1 |
| S29 | [x] done | `manual` | `5_2` | P2 review 5_2 |
| S30 | [x] done | `manual` | `5_3` | P2 review 5_3 |
| S31 | [x] done | `manual` | `5_4` | P2 review 5_4 |
| S32 | [x] done | `manual` | `5_5` | P2 review 5_5 |
| S33 | [x] done | `manual` | `5_6` | P2 review 5_6 |
| S34 | [x] done | `manual` | `5_7` | P2 review 5_7 |
| S35 | [x] done | `manual` | `5_8` | P2 review 5_8 |
| S36 | [x] done | `manual` | `5_9` | P2 review 5_9 |
| S37 | [x] done | `manual` | `5_10` | P2 review 5_10 |
| S38 | [x] done | `manual` | `5_11` | P2 review 5_11 |

## T20261118-135532-877a — [closed] (закрыто 38 из 38)

* Запрос: Omission/completeness audit JA->EN and JA->RU for all ch2-5 parts
* Цель: `2`
* Создана: 2026-11-18 13:55:32
* Закрыта: 2026-11-18 16:50:13

| # | статус | режим | цель | заголовок |
|---|---|---|---|---|
| S1 | [x] done | `manual` | `2_1` | O completeness 2_1 |
| S2 | [x] done | `manual` | `2_2` | O completeness 2_2 |
| S3 | [x] done | `manual` | `2_3` | O completeness 2_3 |
| S4 | [x] done | `manual` | `2_4` | O completeness 2_4 |
| S5 | [x] done | `manual` | `2_4b` | O completeness 2_4b |
| S6 | [x] done | `manual` | `2_4c` | O completeness 2_4c |
| S7 | [x] done | `manual` | `2_5` | O completeness 2_5 |
| S8 | [x] done | `manual` | `2_5b` | O completeness 2_5b |
| S9 | [x] done | `manual` | `2_6` | O completeness 2_6 |
| S10 | [x] done | `manual` | `2_7` | O completeness 2_7 |
| S11 | [x] done | `manual` | `2_8` | O completeness 2_8 |
| S12 | [x] done | `manual` | `3_1` | O completeness 3_1 |
| S13 | [x] done | `manual` | `3_2` | O completeness 3_2 |
| S14 | [x] done | `manual` | `3_3` | O completeness 3_3 |
| S15 | [x] done | `manual` | `3_4` | O completeness 3_4 |
| S16 | [x] done | `manual` | `3_5` | O completeness 3_5 |
| S17 | [x] done | `manual` | `3_6` | O completeness 3_6 |
| S18 | [x] done | `manual` | `3_7` | O completeness 3_7 |
| S19 | [x] done | `manual` | `3_8` | O completeness 3_8 |
| S20 | [x] done | `manual` | `3_9` | O completeness 3_9 |
| S21 | [x] done | `manual` | `4_1` | O completeness 4_1 |
| S22 | [x] done | `manual` | `4_2` | O completeness 4_2 |
| S23 | [x] done | `manual` | `4_2b` | O completeness 4_2b |
| S24 | [x] done | `manual` | `4_3` | O completeness 4_3 |
| S25 | [x] done | `manual` | `4_4` | O completeness 4_4 |
| S26 | [x] done | `manual` | `4_5` | O completeness 4_5 |
| S27 | [x] done | `manual` | `4_6` | O completeness 4_6 |
| S28 | [x] done | `manual` | `5_1` | O completeness 5_1 |
| S29 | [x] done | `manual` | `5_2` | O completeness 5_2 |
| S30 | [x] done | `manual` | `5_3` | O completeness 5_3 |
| S31 | [x] done | `manual` | `5_4` | O completeness 5_4 |
| S32 | [x] done | `manual` | `5_5` | O completeness 5_5 |
| S33 | [x] done | `manual` | `5_6` | O completeness 5_6 |
| S34 | [x] done | `manual` | `5_7` | O completeness 5_7 |
| S35 | [x] done | `manual` | `5_8` | O completeness 5_8 |
| S36 | [x] done | `manual` | `5_9` | O completeness 5_9 |
| S37 | [x] done | `manual` | `5_10` | O completeness 5_10 |
| S38 | [x] done | `manual` | `5_11` | O completeness 5_11 |

## T20261118-165138-9af4 — [closed] (закрыто 38 из 38)

* Запрос: Russian Humanizer (naturalness/translationese) for RU text of all ch2-5 parts
* Цель: `2`
* Создана: 2026-11-18 16:51:38
* Закрыта: 2026-11-18 18:33:04

| # | статус | режим | цель | заголовок |
|---|---|---|---|---|
| S1 | [x] done | `manual` | `2_1` | H humanizer 2_1 |
| S2 | [x] done | `manual` | `2_2` | H humanizer 2_2 |
| S3 | [x] done | `manual` | `2_3` | H humanizer 2_3 |
| S4 | [x] done | `manual` | `2_4` | H humanizer 2_4 |
| S5 | [x] done | `manual` | `2_4b` | H humanizer 2_4b |
| S6 | [x] done | `manual` | `2_4c` | H humanizer 2_4c |
| S7 | [x] done | `manual` | `2_5` | H humanizer 2_5 |
| S8 | [x] done | `manual` | `2_5b` | H humanizer 2_5b |
| S9 | [x] done | `manual` | `2_6` | H humanizer 2_6 |
| S10 | [x] done | `manual` | `2_7` | H humanizer 2_7 |
| S11 | [x] done | `manual` | `2_8` | H humanizer 2_8 |
| S12 | [x] done | `manual` | `3_1` | H humanizer 3_1 |
| S13 | [x] done | `manual` | `3_2` | H humanizer 3_2 |
| S14 | [x] done | `manual` | `3_3` | H humanizer 3_3 |
| S15 | [x] done | `manual` | `3_4` | H humanizer 3_4 |
| S16 | [x] done | `manual` | `3_5` | H humanizer 3_5 |
| S17 | [x] done | `manual` | `3_6` | H humanizer 3_6 |
| S18 | [x] done | `manual` | `3_7` | H humanizer 3_7 |
| S19 | [x] done | `manual` | `3_8` | H humanizer 3_8 |
| S20 | [x] done | `manual` | `3_9` | H humanizer 3_9 |
| S21 | [x] done | `manual` | `4_1` | H humanizer 4_1 |
| S22 | [x] done | `manual` | `4_2` | H humanizer 4_2 |
| S23 | [x] done | `manual` | `4_2b` | H humanizer 4_2b |
| S24 | [x] done | `manual` | `4_3` | H humanizer 4_3 |
| S25 | [x] done | `manual` | `4_4` | H humanizer 4_4 |
| S26 | [x] done | `manual` | `4_5` | H humanizer 4_5 |
| S27 | [x] done | `manual` | `4_6` | H humanizer 4_6 |
| S28 | [x] done | `manual` | `5_1` | H humanizer 5_1 |
| S29 | [x] done | `manual` | `5_2` | H humanizer 5_2 |
| S30 | [x] done | `manual` | `5_3` | H humanizer 5_3 |
| S31 | [x] done | `manual` | `5_4` | H humanizer 5_4 |
| S32 | [x] done | `manual` | `5_5` | H humanizer 5_5 |
| S33 | [x] done | `manual` | `5_6` | H humanizer 5_6 |
| S34 | [x] done | `manual` | `5_7` | H humanizer 5_7 |
| S35 | [x] done | `manual` | `5_8` | H humanizer 5_8 |
| S36 | [x] done | `manual` | `5_9` | H humanizer 5_9 |
| S37 | [x] done | `manual` | `5_10` | H humanizer 5_10 |
| S38 | [x] done | `manual` | `5_11` | H humanizer 5_11 |

## T20261118-183623-6c75 — [closed] (закрыто 38 из 38)

* Запрос: Russian grammar/syntax/prose audit for all ch2-5 parts
* Цель: `2`
* Создана: 2026-11-18 18:36:23
* Закрыта: 2026-11-18 20:43:47

| # | статус | режим | цель | заголовок |
|---|---|---|---|---|
| S1 | [x] done | `manual` | `2_1` | G grammar 2_1 |
| S2 | [x] done | `manual` | `2_2` | G grammar 2_2 |
| S3 | [x] done | `manual` | `2_3` | G grammar 2_3 |
| S4 | [x] done | `manual` | `2_4` | G grammar 2_4 |
| S5 | [x] done | `manual` | `2_4b` | G grammar 2_4b |
| S6 | [x] done | `manual` | `2_4c` | G grammar 2_4c |
| S7 | [x] done | `manual` | `2_5` | G grammar 2_5 |
| S8 | [x] done | `manual` | `2_5b` | G grammar 2_5b |
| S9 | [x] done | `manual` | `2_6` | G grammar 2_6 |
| S10 | [x] done | `manual` | `2_7` | G grammar 2_7 |
| S11 | [x] done | `manual` | `2_8` | G grammar 2_8 |
| S12 | [x] done | `manual` | `3_1` | G grammar 3_1 |
| S13 | [x] done | `manual` | `3_2` | G grammar 3_2 |
| S14 | [x] done | `manual` | `3_3` | G grammar 3_3 |
| S15 | [x] done | `manual` | `3_4` | G grammar 3_4 |
| S16 | [x] done | `manual` | `3_5` | G grammar 3_5 |
| S17 | [x] done | `manual` | `3_6` | G grammar 3_6 |
| S18 | [x] done | `manual` | `3_7` | G grammar 3_7 |
| S19 | [x] done | `manual` | `3_8` | G grammar 3_8 |
| S20 | [x] done | `manual` | `3_9` | G grammar 3_9 |
| S21 | [x] done | `manual` | `4_1` | G grammar 4_1 |
| S22 | [x] done | `manual` | `4_2` | G grammar 4_2 |
| S23 | [x] done | `manual` | `4_2b` | G grammar 4_2b |
| S24 | [x] done | `manual` | `4_3` | G grammar 4_3 |
| S25 | [x] done | `manual` | `4_4` | G grammar 4_4 |
| S26 | [x] done | `manual` | `4_5` | G grammar 4_5 |
| S27 | [x] done | `manual` | `4_6` | G grammar 4_6 |
| S28 | [x] done | `manual` | `5_1` | G grammar 5_1 |
| S29 | [x] done | `manual` | `5_2` | G grammar 5_2 |
| S30 | [x] done | `manual` | `5_3` | G grammar 5_3 |
| S31 | [x] done | `manual` | `5_4` | G grammar 5_4 |
| S32 | [x] done | `manual` | `5_5` | G grammar 5_5 |
| S33 | [x] done | `manual` | `5_6` | G grammar 5_6 |
| S34 | [x] done | `manual` | `5_7` | G grammar 5_7 |
| S35 | [x] done | `manual` | `5_8` | G grammar 5_8 |
| S36 | [x] done | `manual` | `5_9` | G grammar 5_9 |
| S37 | [x] done | `manual` | `5_10` | G grammar 5_10 |
| S38 | [x] done | `manual` | `5_11` | G grammar 5_11 |

## T20261118-204714-629b — [closed] (закрыто 38 из 38)

* Запрос: Russian style audit (repetition/tautology/calques) for all ch2-5 parts
* Цель: `2`
* Создана: 2026-11-18 20:47:14
* Закрыта: 2026-11-18 23:02:14

| # | статус | режим | цель | заголовок |
|---|---|---|---|---|
| S1 | [x] done | `manual` | `2_1` | S style 2_1 |
| S2 | [x] done | `manual` | `2_2` | S style 2_2 |
| S3 | [x] done | `manual` | `2_3` | S style 2_3 |
| S4 | [x] done | `manual` | `2_4` | S style 2_4 |
| S5 | [x] done | `manual` | `2_4b` | S style 2_4b |
| S6 | [x] done | `manual` | `2_4c` | S style 2_4c |
| S7 | [x] done | `manual` | `2_5` | S style 2_5 |
| S8 | [x] done | `manual` | `2_5b` | S style 2_5b |
| S9 | [x] done | `manual` | `2_6` | S style 2_6 |
| S10 | [x] done | `manual` | `2_7` | S style 2_7 |
| S11 | [x] done | `manual` | `2_8` | S style 2_8 |
| S12 | [x] done | `manual` | `3_1` | S style 3_1 |
| S13 | [x] done | `manual` | `3_2` | S style 3_2 |
| S14 | [x] done | `manual` | `3_3` | S style 3_3 |
| S15 | [x] done | `manual` | `3_4` | S style 3_4 |
| S16 | [x] done | `manual` | `3_5` | S style 3_5 |
| S17 | [x] done | `manual` | `3_6` | S style 3_6 |
| S18 | [x] done | `manual` | `3_7` | S style 3_7 |
| S19 | [x] done | `manual` | `3_8` | S style 3_8 |
| S20 | [x] done | `manual` | `3_9` | S style 3_9 |
| S21 | [x] done | `manual` | `4_1` | S style 4_1 |
| S22 | [x] done | `manual` | `4_2` | S style 4_2 |
| S23 | [x] done | `manual` | `4_2b` | S style 4_2b |
| S24 | [x] done | `manual` | `4_3` | S style 4_3 |
| S25 | [x] done | `manual` | `4_4` | S style 4_4 |
| S26 | [x] done | `manual` | `4_5` | S style 4_5 |
| S27 | [x] done | `manual` | `4_6` | S style 4_6 |
| S28 | [x] done | `manual` | `5_1` | S style 5_1 |
| S29 | [x] done | `manual` | `5_2` | S style 5_2 |
| S30 | [x] done | `manual` | `5_3` | S style 5_3 |
| S31 | [x] done | `manual` | `5_4` | S style 5_4 |
| S32 | [x] done | `manual` | `5_5` | S style 5_5 |
| S33 | [x] done | `manual` | `5_6` | S style 5_6 |
| S34 | [x] done | `manual` | `5_7` | S style 5_7 |
| S35 | [x] done | `manual` | `5_8` | S style 5_8 |
| S36 | [x] done | `manual` | `5_9` | S style 5_9 |
| S37 | [x] done | `manual` | `5_10` | S style 5_10 |
| S38 | [x] done | `manual` | `5_11` | S style 5_11 |

## T20261118-230652-39be — [closed] (закрыто 38 из 38)

* Запрос: RenPy structure/flow/TL integrity audit for all ch2-5 parts
* Цель: `2`
* Создана: 2026-11-18 23:06:52
* Закрыта: 2026-11-19 01:49:26

| # | статус | режим | цель | заголовок |
|---|---|---|---|---|
| S1 | [x] done | `manual` | `2_1` | T structure 2_1 |
| S2 | [x] done | `manual` | `2_2` | T structure 2_2 |
| S3 | [x] done | `manual` | `2_3` | T structure 2_3 |
| S4 | [x] done | `manual` | `2_4` | T structure 2_4 |
| S5 | [x] done | `manual` | `2_4b` | T structure 2_4b |
| S6 | [x] done | `manual` | `2_4c` | T structure 2_4c |
| S7 | [x] done | `manual` | `2_5` | T structure 2_5 |
| S8 | [x] done | `manual` | `2_5b` | T structure 2_5b |
| S9 | [x] done | `manual` | `2_6` | T structure 2_6 |
| S10 | [x] done | `manual` | `2_7` | T structure 2_7 |
| S11 | [x] done | `manual` | `2_8` | T structure 2_8 |
| S12 | [x] done | `manual` | `3_1` | T structure 3_1 |
| S13 | [x] done | `manual` | `3_2` | T structure 3_2 |
| S14 | [x] done | `manual` | `3_3` | T structure 3_3 |
| S15 | [x] done | `manual` | `3_4` | T structure 3_4 |
| S16 | [x] done | `manual` | `3_5` | T structure 3_5 |
| S17 | [x] done | `manual` | `3_6` | T structure 3_6 |
| S18 | [x] done | `manual` | `3_7` | T structure 3_7 |
| S19 | [x] done | `manual` | `3_8` | T structure 3_8 |
| S20 | [x] done | `manual` | `3_9` | T structure 3_9 |
| S21 | [x] done | `manual` | `4_1` | T structure 4_1 |
| S22 | [x] done | `manual` | `4_2` | T structure 4_2 |
| S23 | [x] done | `manual` | `4_2b` | T structure 4_2b |
| S24 | [x] done | `manual` | `4_3` | T structure 4_3 |
| S25 | [x] done | `manual` | `4_4` | T structure 4_4 |
| S26 | [x] done | `manual` | `4_5` | T structure 4_5 |
| S27 | [x] done | `manual` | `4_6` | T structure 4_6 |
| S28 | [x] done | `manual` | `5_1` | T structure 5_1 |
| S29 | [x] done | `manual` | `5_2` | T structure 5_2 |
| S30 | [x] done | `manual` | `5_3` | T structure 5_3 |
| S31 | [x] done | `manual` | `5_4` | T structure 5_4 |
| S32 | [x] done | `manual` | `5_5` | T structure 5_5 |
| S33 | [x] done | `manual` | `5_6` | T structure 5_6 |
| S34 | [x] done | `manual` | `5_7` | T structure 5_7 |
| S35 | [x] done | `manual` | `5_8` | T structure 5_8 |
| S36 | [x] done | `manual` | `5_9` | T structure 5_9 |
| S37 | [x] done | `manual` | `5_10` | T structure 5_10 |
| S38 | [x] done | `manual` | `5_11` | T structure 5_11 |

## T20261119-015325-35cf — [closed] (закрыто 38 из 38)

* Запрос: Final integrated acceptance (text/RenPy/assets/reporting) for all ch2-5 parts
* Цель: `2`
* Создана: 2026-11-19 01:53:25
* Закрыта: 2026-11-19 04:09:24

| # | статус | режим | цель | заголовок |
|---|---|---|---|---|
| S1 | [x] done | `manual` | `2_1` | ACC 2_1 |
| S2 | [x] done | `manual` | `2_2` | ACC 2_2 |
| S3 | [x] done | `manual` | `2_3` | ACC 2_3 |
| S4 | [x] done | `manual` | `2_4` | ACC 2_4 |
| S5 | [x] done | `manual` | `2_4b` | ACC 2_4b |
| S6 | [x] done | `manual` | `2_4c` | ACC 2_4c |
| S7 | [x] done | `manual` | `2_5` | ACC 2_5 |
| S8 | [x] done | `manual` | `2_5b` | ACC 2_5b |
| S9 | [x] done | `manual` | `2_6` | ACC 2_6 |
| S10 | [x] done | `manual` | `2_7` | ACC 2_7 |
| S11 | [x] done | `manual` | `2_8` | ACC 2_8 |
| S12 | [x] done | `manual` | `3_1` | ACC 3_1 |
| S13 | [x] done | `manual` | `3_2` | ACC 3_2 |
| S14 | [x] done | `manual` | `3_3` | ACC 3_3 |
| S15 | [x] done | `manual` | `3_4` | ACC 3_4 |
| S16 | [x] done | `manual` | `3_5` | ACC 3_5 |
| S17 | [x] done | `manual` | `3_6` | ACC 3_6 |
| S18 | [x] done | `manual` | `3_7` | ACC 3_7 |
| S19 | [x] done | `manual` | `3_8` | ACC 3_8 |
| S20 | [x] done | `manual` | `3_9` | ACC 3_9 |
| S21 | [x] done | `manual` | `4_1` | ACC 4_1 |
| S22 | [x] done | `manual` | `4_2` | ACC 4_2 |
| S23 | [x] done | `manual` | `4_2b` | ACC 4_2b |
| S24 | [x] done | `manual` | `4_3` | ACC 4_3 |
| S25 | [x] done | `manual` | `4_4` | ACC 4_4 |
| S26 | [x] done | `manual` | `4_5` | ACC 4_5 |
| S27 | [x] done | `manual` | `4_6` | ACC 4_6 |
| S28 | [x] done | `manual` | `5_1` | ACC 5_1 |
| S29 | [x] done | `manual` | `5_2` | ACC 5_2 |
| S30 | [x] done | `manual` | `5_3` | ACC 5_3 |
| S31 | [x] done | `manual` | `5_4` | ACC 5_4 |
| S32 | [x] done | `manual` | `5_5` | ACC 5_5 |
| S33 | [x] done | `manual` | `5_6` | ACC 5_6 |
| S34 | [x] done | `manual` | `5_7` | ACC 5_7 |
| S35 | [x] done | `manual` | `5_8` | ACC 5_8 |
| S36 | [x] done | `manual` | `5_9` | ACC 5_9 |
| S37 | [x] done | `manual` | `5_10` | ACC 5_10 |
| S38 | [x] done | `manual` | `5_11` | ACC 5_11 |

## T20261119-041149-3d15 — [closed] (закрыто 38 из 38)

* Запрос: Fresh independent Semantic Audit A round 2 (lexical accuracy) JA->EN/JA->RU for all ch2-5 parts
* Цель: `2`
* Создана: 2026-11-19 04:11:49
* Закрыта: 2026-11-19 05:31:51

| # | статус | режим | цель | заголовок |
|---|---|---|---|---|
| S1 | [x] done | `manual` | `2_1` | A2 2_1 |
| S2 | [x] done | `manual` | `2_2` | A2 2_2 |
| S3 | [x] done | `manual` | `2_3` | A2 2_3 |
| S4 | [x] done | `manual` | `2_4` | A2 2_4 |
| S5 | [x] done | `manual` | `2_4b` | A2 2_4b |
| S6 | [x] done | `manual` | `2_4c` | A2 2_4c |
| S7 | [x] done | `manual` | `2_5` | A2 2_5 |
| S8 | [x] done | `manual` | `2_5b` | A2 2_5b |
| S9 | [x] done | `manual` | `2_6` | A2 2_6 |
| S10 | [x] done | `manual` | `2_7` | A2 2_7 |
| S11 | [x] done | `manual` | `2_8` | A2 2_8 |
| S12 | [x] done | `manual` | `3_1` | A2 3_1 |
| S13 | [x] done | `manual` | `3_2` | A2 3_2 |
| S14 | [x] done | `manual` | `3_3` | A2 3_3 |
| S15 | [x] done | `manual` | `3_4` | A2 3_4 |
| S16 | [x] done | `manual` | `3_5` | A2 3_5 |
| S17 | [x] done | `manual` | `3_6` | A2 3_6 |
| S18 | [x] done | `manual` | `3_7` | A2 3_7 |
| S19 | [x] done | `manual` | `3_8` | A2 3_8 |
| S20 | [x] done | `manual` | `3_9` | A2 3_9 |
| S21 | [x] done | `manual` | `4_1` | A2 4_1 |
| S22 | [x] done | `manual` | `4_2` | A2 4_2 |
| S23 | [x] done | `manual` | `4_2b` | A2 4_2b |
| S24 | [x] done | `manual` | `4_3` | A2 4_3 |
| S25 | [x] done | `manual` | `4_4` | A2 4_4 |
| S26 | [x] done | `manual` | `4_5` | A2 4_5 |
| S27 | [x] done | `manual` | `4_6` | A2 4_6 |
| S28 | [x] done | `manual` | `5_1` | A2 5_1 |
| S29 | [x] done | `manual` | `5_2` | A2 5_2 |
| S30 | [x] done | `manual` | `5_3` | A2 5_3 |
| S31 | [x] done | `manual` | `5_4` | A2 5_4 |
| S32 | [x] done | `manual` | `5_5` | A2 5_5 |
| S33 | [x] done | `manual` | `5_6` | A2 5_6 |
| S34 | [x] done | `manual` | `5_7` | A2 5_7 |
| S35 | [x] done | `manual` | `5_8` | A2 5_8 |
| S36 | [x] done | `manual` | `5_9` | A2 5_9 |
| S37 | [x] done | `manual` | `5_10` | A2 5_10 |
| S38 | [x] done | `manual` | `5_11` | A2 5_11 |

## T20261119-053404-e810 — [closed] (закрыто 38 из 38)

* Запрос: Fresh independent Semantic Audit B round 2 (context/actors/logic) JA->EN/JA->RU for all ch2-5 parts
* Цель: `2`
* Создана: 2026-11-19 05:34:04
* Закрыта: 2026-11-19 06:52:56

| # | статус | режим | цель | заголовок |
|---|---|---|---|---|
| S1 | [x] done | `manual` | `2_1` | B2 2_1 |
| S2 | [x] done | `manual` | `2_2` | B2 2_2 |
| S3 | [x] done | `manual` | `2_3` | B2 2_3 |
| S4 | [x] done | `manual` | `2_4` | B2 2_4 |
| S5 | [x] done | `manual` | `2_4b` | B2 2_4b |
| S6 | [x] done | `manual` | `2_4c` | B2 2_4c |
| S7 | [x] done | `manual` | `2_5` | B2 2_5 |
| S8 | [x] done | `manual` | `2_5b` | B2 2_5b |
| S9 | [x] done | `manual` | `2_6` | B2 2_6 |
| S10 | [x] done | `manual` | `2_7` | B2 2_7 |
| S11 | [x] done | `manual` | `2_8` | B2 2_8 |
| S12 | [x] done | `manual` | `3_1` | B2 3_1 |
| S13 | [x] done | `manual` | `3_2` | B2 3_2 |
| S14 | [x] done | `manual` | `3_3` | B2 3_3 |
| S15 | [x] done | `manual` | `3_4` | B2 3_4 |
| S16 | [x] done | `manual` | `3_5` | B2 3_5 |
| S17 | [x] done | `manual` | `3_6` | B2 3_6 |
| S18 | [x] done | `manual` | `3_7` | B2 3_7 |
| S19 | [x] done | `manual` | `3_8` | B2 3_8 |
| S20 | [x] done | `manual` | `3_9` | B2 3_9 |
| S21 | [x] done | `manual` | `4_1` | B2 4_1 |
| S22 | [x] done | `manual` | `4_2` | B2 4_2 |
| S23 | [x] done | `manual` | `4_2b` | B2 4_2b |
| S24 | [x] done | `manual` | `4_3` | B2 4_3 |
| S25 | [x] done | `manual` | `4_4` | B2 4_4 |
| S26 | [x] done | `manual` | `4_5` | B2 4_5 |
| S27 | [x] done | `manual` | `4_6` | B2 4_6 |
| S28 | [x] done | `manual` | `5_1` | B2 5_1 |
| S29 | [x] done | `manual` | `5_2` | B2 5_2 |
| S30 | [x] done | `manual` | `5_3` | B2 5_3 |
| S31 | [x] done | `manual` | `5_4` | B2 5_4 |
| S32 | [x] done | `manual` | `5_5` | B2 5_5 |
| S33 | [x] done | `manual` | `5_6` | B2 5_6 |
| S34 | [x] done | `manual` | `5_7` | B2 5_7 |
| S35 | [x] done | `manual` | `5_8` | B2 5_8 |
| S36 | [x] done | `manual` | `5_9` | B2 5_9 |
| S37 | [x] done | `manual` | `5_10` | B2 5_10 |
| S38 | [x] done | `manual` | `5_11` | B2 5_11 |

