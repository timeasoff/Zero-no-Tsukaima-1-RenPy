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
