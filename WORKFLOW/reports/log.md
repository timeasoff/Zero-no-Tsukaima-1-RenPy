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
