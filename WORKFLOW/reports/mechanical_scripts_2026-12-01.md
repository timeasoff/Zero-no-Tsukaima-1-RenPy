# Механические скрипты проверки перевода (2026-12-01)

По запросу пользователя сделаны три отдельных инструмента и встроены в pipeline.

## 1. `tools/fix_en_ellipsis.py`

Заменяет `...` на `…` в EN-базе (`chapters/**/*.rpy`), синхронно обновляет
`old` в `tl/japanese` и `tl/russian`, а также точные селекторы в `TESTS_SCRITPS`.

* По умолчанию **dry-run**: `rc=1`, если есть что править; отчёт в stdout.
* `--apply` — записать изменения и отчёт `WORKFLOW/reports/check_en_ellipsis.md`.
* `--chapter ЦЕЛЬ` — скоуп через `tools/targets.py`.

Текущее состояние: `lines=0` — замен не требуется.

## 2. `tools/check_thought_format.py`

Проверяет оформление мыслей:

* EN-реплики в `chapters/` и `new` в `tl/russian`: не должно быть `_(…)_` и
  полностью обёрнутых в `(…)` строк (вместо этого — персонаж `th`);
* `new` в `tl/japanese`: подчёркивания запрещены, **скобки разрешены** (канон JA);
* теги `{#…}` снимаются перед проверкой.

Отчёт: `WORKFLOW/reports/check_thought_format.md`. Текущее состояние:
`errors=0`.

## 3. `tools/check_duplicate_translations.py`

Ищет повторные пары `old`/`new` внутри `tl/<язык>/` (одинаковый `old` и
одинаковый `new`) — это ошибка identity строки. Одинаковый `new` при разных
`old` — норма и выводится как INFO. `--chapter` ограничивает скоуп строками
цели. Отчёт: `WORKFLOW/reports/check_duplicate_translations.md`.
Текущее состояние: `pairs=36032 errors=0`.

## Интеграция в pipeline

`tools/chapter_pipeline.py`, фазы после `typography_en`:

```
("ellipsis",              "Многоточие EN",  "fix_en_ellipsis.py",            "target")
("thought_format",        "Формат мыслей",  "check_thought_format.py",       "target")
("duplicate_translations","Дубли переводов","check_duplicate_translations.py","target")
```

Проверено: `python tools/chapter_pipeline.py --chapter 2 --phase ellipsis |
thought_format | duplicate_translations` — все три фазы `done / OK`.

Список инструментов в `AGENTS.md` обновлён.

## Связь с предыдущими правками

Скрипты закрепляют результаты правок этой сессии: 1244 EN-строки переведены
на `…`, 580 JA-скобочных реплик оформлены через `th` без скобок и подчёркиваний,
повторные пары `old/new` разведены тегами либо объединены. Унаследованные
совпадения `new` у разных `old` (например, 430 раз `new "…"`) сохранены как
законные — каждая такая строка имеет свой `{#тег}` и свою роль.
