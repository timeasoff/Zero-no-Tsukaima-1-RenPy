# Журнал решений ZnT1

Файл дополняется, не переписывается. Формат записи: дата / сигнал →
CLASSIFICATION → INVESTIGATION → DISPOSITION. Кириллица и японский — только в
файлах, не в аргументах команд.

---

## 2026-11-30 — приведение архитектурных ссылок к фактической структуре проекта

**DETECT.** `AGENTS.md` и скиллы указывали на старую архитектуру: `ps2_source/`,
`references/`, `reports/`, `game/`, `wav_source/`; каталогов с такими именами в
корне проекта нет. Дерево источников описывало внешний архив и числа, не
соответствующие этому проекту.
**CLASSIFICATION.** `ERROR` (инструкция ссылается на несуществующие пути;
исполнение по ней невозможно).
**INVESTIGATION.** Фактическая структура: JA-канон —
`SOURCE/converted_resourses/text/{chapters,events_full,scripts}/` (32/32/1920
файлов); справочники — `WORKFLOW/references/`; отчёты — `WORKFLOW/reports/`;
перевод — `TRANSLATION/`; игра — `RENPY_GAME/game/`; утилиты — `tools/` (регистр
в git — нижний). Ранее `WORKFLOW/reports/` и `RENPY_GAME/game/PROMTS.md`
отсутствовали, поэтому созданы.
**DECIDE.** Пути в документах приведены к фактической структуре этого проекта;
правила портирования зафиксированы в документах самого проекта.
**EDIT.** Массовая замена путей в `AGENTS.md` и 21 файле скиллов; переписано
дерево §2; добавлен `WORKFLOW/reports/.gitkeep` и `RENPY_GAME/game/PROMTS.md`;
скилл `ps2-extraction` переформулирован под этот проект.
**RECHECK.** Повторный скан: `ps2_source/`, `wav_source/`, двойных префиксов и
`text/text/` — 0; все новые пути существуют; мусорных артефактов нет.
**DISPOSITION.** `FIXED`.
**RECORD.** Старые имена (`ps2_source/`, `references/`, `reports/`, `game/`,
`wav_source/`) более не используются в документах; в старых отчётах они могут
встречаться как исторические и не переписываются.

**EDIT (утилиты).** Константы путей переведены на фактическую структуру в 29
скриптах `tools/` (включая `check_project.py`, `task_board.py`, `agent_workflow.py`,
`audio_converter.py` и медиа-утилиты). **RECHECK.** `check_project --no-report` —
`RESULT: OK` (1567 labels, 15807 voices); `py_compile` всех утилит — rc=0;
`task_board status` работает. **DISPOSITION.** `FIXED`.

## 2026-11-30 — переименование id-заглушек картинок в осмысленные имена

**DETECT.** В скриптах 82 файлов использовались заглушки `SCENEDAT.BIN_00000NNN.TM2_0000`
(десятичный id PS2 вместо имени), хотя на диске лежат именованные `.webp` с подтверждённой
пиксельной сверкой (Suffix `si_bag`, `s_dog`, `ha_crying` и др. — прецеденты коммитов
`1b5a6fb`/`9209469`).
**CLASSIFICATION.** `ERROR` (заглушка там, где доказано имя) + `WARNING` для 25 пар с
малым отрывом от второго кандидата (`gap < 0.5`).
**INVESTIGATION.** `tools/match_image_stems.py`: 207 десятичных стемов в `images/{bg,cg}` против
202 именованных webp; два прохода (миниатюры 128×96 → полный размер 640×448), метрика RGB MAE.
206 стемов имеют сильную пару (MAE ≤ 5), из них 156 реально используются в скриптах.
Контрольная проверка метода: 165→`s_dog`, 217→`si_bag`, 218→`si_bag_2`, 272→`ha_crying` —
совпало с ранее принятыми решениями. Взаимно-однозначность 156 имён — 156 уникальных имён.
**DECIDE.** Переименовать все 156 используемых пар. 25 пар с `gap < 0.5` помечены
`PROVISIONAL` в `notes` справочника (переименование не заблокировано: UNCERTAINTY ≠ STOP).
Оставить без переименования: `id(1151)`, `id(1142)` (нет ассетов), `id(786)` (нет строки в
справочнике), `id(66)` в QA-тесте (нет строки в справочнике).
**EDIT.** `tools/apply_stem_naming.py --apply`: заполнено 155 строк `image_id_map.csv` (id 66
в справочнике отсутствует), добавлено 153 объявления `image bg/cg` в `definitions.rpy`;
`tools/replace_bg_placeholders.py --apply` (расширен на форму `SCENEDAT.BIN_…`): 1468 замен
в 82 `.rpy`; исправлены 11 комментариев с устаревшим словом «заглушка».
**RECHECK.** `check_project.py` — `RESULT: OK` (errors=0); `check_renpy_syntax.py` (весь проект)
— OK; `check_placeholders.py` — OK (2 незаполненных id в справочнике);`syntax` после правки
комментариев — OK. Осталось 13 незаполненных заглушек (только бездоказательные).
Сборка Ren'Py SDK недоступна на Windows-хосте (только в devcontainer) — оговаривается в отчёте.
**DISPOSITION.** `FIXED` (25 пар — `PROVISIONAL`, требуют повторной сверки при появлении
архива PS2).
**RECORD.** Доказательная таблица — `WORKFLOW/reports/image_stem_match.md`; остатки —
`WORKFLOW/reports/bg_placeholders.md`; итог — `WORKFLOW/reports/stem_rename.md`.

## 2026-11-30 — лестница доказательств в `image-naming`

**DETECT.** После задания «переименуй все `id(K)`» остались заглушки: скилл
позволял остановиться на пустой строке `filename`, а комментарии с `id(K)` не были
охвачены. **CLASSIFICATION.** `ERROR`.
**INVESTIGATION.** Проверены все четыре доступных источника: `image_id_map.csv`
(строки 1142/1151 пустые), `events_full` (только числовой `image=+K`, SET-токенов
нет), именованные ассеты на диске (отсутствуют), перекрёстные ссылки (нет).
**DECIDE.** `id(K)` допустим только после всех четырёх шагов и с `???` + причиной;
комментарии не исключение.
**EDIT.** Скилл `image-naming` обновлён; в `chapters/4/script-ch4_5.rpy` три
комментария с `id(1151)/id(1142)` заменены на `???` с причиной.
**RECHECK.** `rg "id([0-9]+)" RENPY_GAME/game --glob '*.rpy'` — 0 совпадений.
**DISPOSITION.** `FIXED`.
**RECORD.** Формулировка «не трогал» без перечня исчерпанных источников
недостаточна.

## 2026-11-30 — закрытие оставшихся `id(K)` (сверка после правок второго агента)

**DETECT.** После коммитов `ea3e01c`/`59b9577`/`f4721e0` остались мои незакоммиченные
правки: 2 вызова `show_sprites` в `ch8_2` с тем же стемом `787`, строка `787` в
`sprite_id_map.csv` всё ещё «ORIGINAL placeholder», два `id(66)` в комментариях QA-теста,
а отчёт `stem_rename.md` описывал уже неактуальное состояние.
**CLASSIFICATION.** `ERROR` (неполное применение решения).
**INVESTIGATION.** Сверка с коммитом `f4721e0` (там `787 → h 2` применён только в
`ch8_1`), с правилом `sprite_id_map.csv` (`block 786 pos1` = имя базы `h 2`), с
лестницей доказательств для id 66 (нет строки, SET-токенов, ассета и перекрёстной ссылки).
**DECIDE.** Донести токен `h 2` до `ch8_2` и справочника; `id(66)` заменить на `???`
с причиной; отчёт привести к итоговому состоянию; зафиксировать пары в
`sprite_tag_map.csv` и починить пути в `rename_sprite_tags.py`.
**EDIT.** 2 вызова в `ch8_2`, строка `787` справочника, 2 комментария QA-теста,
`stem_rename.md`, `sprite_tag_map.csv`, `tools/rename_sprite_tags.py`.
**RECHECK.** `replace_bg_placeholders.py` — `placeholders in scripts: files=0 … unmapped=0`;
`rename_sprite_tags.py` (dry-run) — старый токен не встречается; `check_project.py` —
`RESULT: OK`; `check_renpy_syntax.py` — OK.
**DISPOSITION.** `FIXED`.
**RECORD.** Итог — `WORKFLOW/reports/stem_rename.md`, `WORKFLOW/reports/sprite_rename.md`.

## 2026-11-30 — проверка четырёх замечаний: dele/overlay/persistent/BGM + NameError tndl_shown

**DETECT.** Пользователь: (1) «в ch1_10 точно ли есть dele?», (2) overlay
«A tsundere event occurred!» в tun/dele, (3) `saito_sympathy` в persistent,
(4) музыка заново проигрывается после каждого выбора в `sp90.rpy`; отдельно —
`NameError: tndl_shown` при возврате из extra-сцены.

**CLASSIFICATION.** (1) `PASS` + `WARNING` (устаревший комментарий о слотах 1..5);
(2) `PASS`; (3) `ERROR` (9 мусорных ключей), служебные `_`-ключи — `PRESERVED —
FUNCTIONAL`; (4) `ERROR`; runtime — `ERROR`.

**INVESTIGATION.** Канон dele — `SCENE_0003.txt:2551–2585` + `ch1_10.rpy:23–28`,
все 6 слотов мапятся в `sympathy.rpy:653–671` и лейблы существуют. Противоречие
«Луиза ушла / не ушла» есть в JA (`chapter_02:2836`) — править нечего. Overlay
зафиксирован решением пользователя 2026-10-31 (`routes.md:393–394`).
`game/saves/persistent`: 40 ключей, 9 посторонних (`saito_sympathy`, 6 классических
`*_sympathy`, `dialogueBoxOpacity`, `nameboxOpacity`); ни один не читается кодом
и `.rpyc`. BGM: 1471 `play music` в 93 файлах; `if_changed=True` подтверждён в
`renpy/audio/music.py:44,86–90`. NameError: `renpy.call()` прерывает текущий
Python-блок, поэтому `$ tndl_shown = tndl_call_extra(...)` не выполняет присваивание.

**DECIDE.** (1) оставить как канон /(2) оставить по решению пользователя /(3) удалить
только 9 ключей /(4) заменить все `play music` на хелпер с `if_changed` /
runtime — выставить флаг внутри `tndl_call_extra()` до `renpy.call()`.

**EDIT.** `scripts/features/bgm_helper.rpy` (новый), 93 `.rpy` в `chapters/`
(1471 замена), `sf_effect.rpy`, `portrait_choises.rpy`, `sympathy.rpy`
(`default tndl_shown`, флаг до вызова), `persistent_cleanup.rpy` (новый),
`qa_testcases.rpy` (2 регрессионные проверки), отчёт `consistency_review_2026-11-30.md`.

**RECHECK.** `play music` в `chapters/` — 0; `check_project.py` — `RESULT: OK`;
`renpy.exe … compile` — rc=0. QA-сьюты не прогонялись (локально SDK 8.5.2).

**DISPOSITION.** (3)(4)(runtime) — `FIXED`; (1)(2) — `PRESERVED — JA / USER DECISION`.
**RECORD.** `WORKFLOW/reports/consistency_review_2026-11-30.md`. **OPEN.** Прогнать
`qa_routes` на SDK 8.6.2; `???` — поправить устаревший комментарий в `ch1_10.rpy:13–15`.

## 2026-11-30 — перепроверка всех частей после правок

**DETECT.** Запрос «перепроверь все части»: весь проект после замены BGM,
чистки persistent и правки `tndl_shown`.
**CLASSIFICATION.** Регрессий нет; найдены унаследованные долги.
**INVESTIGATION.** Прогнаны `check_project.py`, `check_renpy_syntax.py`,
`check_placeholders.py`, `check_assets.py`, `check_voice_transcriptions.py`,
`renpy_gui_smoke.py precheck`, типографика RU/JA/EN и компиляция SDK; отдельным
скриптом проверены 1471 вызов `play_bgm` (30 треков, все с `define audio` и
`.ogg`), 14 дата-гейтов (`calls == if`), один `default tndl_shown`, 4 вызова
`renpy.music.play` — все с `if_changed`. EN-типографика: 1246 `ELLIPSIS` в
34 файлах, но **0** на строках, изменённых в этой сессии (сверка по номерам
строк отчёта) — значит finding унаследован, в т.ч. эталонные главы 0/1.
**DECIDE.** Регрессии не исправлять (их нет); унаследованное не трогать без
отдельного решения, эталоны 0/1 не переписывать.
**RECHECK.** Все проверки зелёные, compile `rc=0`.
**DISPOSITION.** `PASS` для всех частей; EN-эллипсисы и `VOICE_NOT_IN_MAP` —
`PRESERVED — CANON / LEGACY`; 4 `play music` в REMARK — `PRESERVED — FUNCTIONAL`;
2 ID без filename — `PRESERVED — FUNCTIONAL`.
**RECORD.** `WORKFLOW/reports/all_parts_recheck_2026-11-30.md`. **OPEN.** `qa_routes`
на SDK 8.6.2; массовая замена `...` → `…` — отдельным согласованием.

## 2026-11-30 — массовая замена `...` → `…` в EN (согласовано пользователем)

**DETECT.** 1244 ELLIPSIS в 33 файлах `chapters/` (по `--lang en`).
**CLASSIFICATION.** `ERROR` типографики; при замене выявлена коллизия с уже
существующими `…`-строками (26 EN-строк), грозящая E11 и потерей перевода.
**INVESTIGATION.** Сверка пар old/new в обоих `tl/`: 3 строки с идентичными
переводами, 23 с разными. У 7 из 23 количество нетегированных вхождений в
скрипте >2, сопоставление old → сцена ненадёжно.
**DECIDE.** 3 объединить; 23 развести невидимыми тегами `{#ellip_NNN_a/b}`;
7 объединить с фиксацией первого перевода и явным перечислением отвергнутых
вариантов. JA-`new` не редактировались.
**EDIT.** 1244 строки EN, 1155 `old` в каждом языке, 8 селекторов QA,
2 пункта меню в `sp_l1.rpy`; удалено 10 дублей `old/new` на язык.
**RECHECK.** EN ELLIPSIS = 0; `check_project.py` `RESULT: OK` (E11=0, E4/E5
закрыты); RU/JA типографика OK; компиляция `rc=0`.
**DISPOSITION.** `FIXED`. **RECORD.**
`WORKFLOW/reports/en_ellipsis_replacement_2026-11-30.md`. **???** — для `…No.`
в исходных переводах противоречие `Нет/Да` и `いい/うん` (не следствие правки).
**OPEN.** 2 `BRACKET_THOUGHT` в `ch8_2.rpy` (другое правило); 54 старых точки
в REMARK (вне скоупа проверки EN-глав).

## 2026-12-01 — оформление мыслей и механические скрипты проверки

**DETECT.** 580 EN-реплик с JA-скобками `(…)` и подчёркиваниями `_(…)_` в RU;
повторные пары `old/new` с одинаковым текстом.
**CLASSIFICATION.** `ERROR` оформления (двойное выделение мысли) и `ERROR`
identity строк для точных дублей; одинаковый `new` у разных `old` — `PASS`.
**INVESTIGATION.** 26 коллизий при снятии тегов: 21 база с разными переводами
разведена тегами `{#dupmerge_NNN}`, остальные объединены; исправлены сбои
отступов в 25 строках, возникшие из-за жадного `\s*` во временном скрипте.
**DECIDE.** Мысли — через `th`, без скобок и `_`; JA-`new` не трогать; дубли
объединять только при идентичных переводах.
**EDIT.** 580 реплик в EN + 580 `old` в каждом языке, 39 RU-`new`, три скрипта
в `tools/`, три фазы в `chapter_pipeline.py`, список инструментов в `AGENTS.md`.
**RECHECK.** Компиляция `rc=0`; `check_project.py` `RESULT: OK`; EN/RU/JA
типографика OK; `errors=0` у всех трёх новых проверок.
**DISPOSITION.** `FIXED`.
**RECORD.** `WORKFLOW/reports/mechanical_scripts_2026-12-01.md`.
**OPEN.** `qa_routes` на SDK 8.6.2 в контейнере.

## 2026-12-01 — аудит порта без перевода и изображений

**DETECT.** Запрос «перепроверь по всем фронтам кроме перевода и изображений».
**CLASSIFICATION.** Один `ERROR` (`se_fx`), остальное `PASS` / унаследованные
`WARNING`.
**INVESTIGATION.** Компиляция, check_project, syntax, аудио (ogg/voice),
структурный аудит: labels, jump/call, overlay K, меню, неперенесённые вызовы,
BGM, дата-гейты, симпатия по канону, persistent, синтаксис tools. Ложные
срабатывания по `call screen`/`call overlay_screen` отсеяны; `forest_battle`
и `init_battle` — неподключённый battle-стаб (бой не портируется по решению
проекта).
**DECIDE.** Удалить три вызова несуществующего `se_fx` в `ch8_2.rpy` — рядом
уже стоят `play sound sfx_0059/sfx_0095` и `stop sound`.
**RECHECK.** Компиляция `rc=0`; `check_project.py` `RESULT: OK`; `se_fx`
в живом коде отсутствует.
**DISPOSITION.** `FIXED`.
**RECORD.** `WORKFLOW/reports/port_audit_2026-12-01.md`. **OPEN.** `qa_routes`
на SDK 8.6.2 в контейнере.

## 2026-12-01 — runtime QA механики: `qa_routes` PASSED

**DETECT.** Первый полный прогон `test qa_routes` на SDK 8.6.2: 4 failed
(`ch1_choice2_bad`, `ch11_5_gate_off`, `ch14_4_gate_off`, `ch17_2_gate_off`).
**CLASSIFICATION.** `ERROR` тест-харNESS (устаревшие текстовые селекторы после
замены `... → …` и снятия скобок у мыслей), не дефект игры; isolated-запуск
отдельных testcase — `BLOCKED` (suite зависит от порядка).
**INVESTIGATION.** Сверка селекторов с актуальными EN-строками в `.rpy`;
tracebackи указывают на `advance until` со старым текстом.
**DECIDE / EDIT.** Обновлены 4 селектора в `qa_testcases.rpy`; текст игры не трогался.
**RECHECK.** Полный `test qa_routes --nopersist --report-detailed`:
83 passed / 0 failed, 85 assertions passed, `Status: PASSED`, rc=0.
**DISPOSITION.** `FIXED`.
**RECORD.** `WORKFLOW/reports/qa/2026-12-01_port_mechanics.md`. **OPEN.** языковые
suite и визуальная проверка — вне scope запроса.

## 2026-12-01 — углублённый аудит: lint, screens, аудио/видео/шрифты

**DETECT.** Lint, проверка `call/show screen` и `use`, существования звуков/видео/шрифтов.
**CLASSIFICATION.** `WARNING` (battle-стаб, дубли font define, unreachable code) и
`ERROR` (4 отсутствующих `.ogg` в REMARK).
**INVESTIGATION.** `battle_menu`/`battle_screen` нужны только неподключённому
`forest_battle`; cast-видео — только в комментариях `characters.rpy`; `remark/sfx`
не junction и не содержит `.ogg` для `wink/nu_naher/thats_me/nostalgy`, при этом
эти звуки вызываются в живых REMARK-сценах.
**DECIDE.** Признано давним долгом/открытым вопросом; без источника звука ничего
не подставлять и вызовы не удалять.
**RECHECK.** Компиляция `rc=0`; полный `qa_routes` PASSED (83/83).
**DISPOSITION.** `PRESERVED — LEGACY` для battle/шрифтов/видео; `OPEN / USER DECISION`
для четырёх REMARK-звуков.
**RECORD.** дополнение к `WORKFLOW/reports/port_audit_2026-12-01.md`.

## 2026-12-01 — выходы глав и очистка persistent в рантайме

**DETECT.** Дополнительно проверены выходы всех глав и работа `persistent_cleanup.rpy`.
**CLASSIFICATION.** `PASS` / `PASS`.
**INVESTIGATION.** Наивная проверка «последний файл главы → jump attention» дала
6 ложных срабатываний (2, 3, 5, 10, 21, 25): их последний файл — боковая ветка
с `return`, а основной маршрут выходит из другого файла. Корректная проверка —
наличие `jump ch<N+1>`/`attention`/`game_end` в любом файле главы: 29/29.
Свежий профиль в изолированном savedir после `qa_smoke_render`: 31 ключ вместо 40,
9 устаревших ключей отсутствуют.
**DISPOSITION.** `PASS`, правок кода не потребовалось.
**RECORD.** дополнение к `WORKFLOW/reports/port_audit_2026-12-01.md`.

## 2026-12-01 — stale-логи движка

**DETECT.** `game/errors.txt` (ошибки отступов), `game/traceback.txt` (timeout
старого QA-селектора), `game/log.txt` (последний прогон PASSED).
**CLASSIFICATION.** `PASS` — первые два относятся к уже исправленным состояниям.
**INVESTIGATION.** Текущая компиляция `rc=0`, полный `qa_routes` PASSED; старые
tracebackи не воспроизводятся.
**DECIDE.** Удалять файлы без подтверждения не стал (правило `AGENTS.md`).
**DISPOSITION.** `PRESERVED — STALE ARTIFACT`.
**RECORD.** дополнение к `WORKFLOW/reports/port_audit_2026-12-01.md`.

## 2026-12-01 — регистр путей REMARK (кросс-платформенный)

**DETECT.** Папка в git — `REMARK`, а 30 `define audio.*` использовали `remark/sfx/…`.
**CLASSIFICATION.** `ERROR` (на Linux/devcontainer звуки не находятся).
**INVESTIGATION.** Проверка `git ls-files` и реальных имён каталогов; lint также
показывал ненайденные `../remark/pics/…` (изображения — вне scope).
**DECIDE / EDIT.** Заменён регистр только в аудио-путях: `REMARK/sfx/…`.
**RECHECK.** Компиляция `rc=0`, `check_project.py` OK; аудит ссылок — 101 define,
66 `play`, 0 неразрешённых, 4 действительно отсутствующих `.ogg` (OPEN).
**DISPOSITION.** `FIXED`.
**RECORD.** дополнение к `WORKFLOW/reports/port_audit_2026-12-01.md`. **OPEN.** пути
картинок REMARK — отдельным запросом (изображения).
