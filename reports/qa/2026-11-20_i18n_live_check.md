# QA: проверка работающего перевода в игре (RU/JA)

Дата: 2026-11-20. Файл: `game/qa_i18n_live.rpy` (suite `qa_i18n_live`).
Лог: `.tmp/renpy_qa/logs/i18n_live2.log`.

## Вопрос

Перевод работает в игре: при настройках RU показывается русский, при JA — японский,
и соответствия `EN (old) → RU/JA (new)` в `game/tl/` корректны (нет молчаливого EN-fallback).

## Метод

Прямые runtime-тесты (без генератора), 4 testcase:

| Case | Проверка |
|---|---|
| `live_en` | при `Language(None)` отображается EN «Where did the explosion happen?» |
| `live_ru` | при `Language("russian")` отображается «Где произошёл взрыв?», И `qa_tl_pair("russian", old) == new` |
| `live_ja` | при `Language("japanese")` отображается «どこで爆発だ！», И `qa_tl_pair("japanese", old) == new` |
| `live_crosscheck` | RU- и JA-пары различны; вторая реплика JA тоже приходит из tl и отображается |

`qa_tl_pair(lang, old)` читает `game/tl/<lang>/dialogs.rpy` и проверяет, что для
конкретной EN-строки есть пара `old → new` с ожидаемым译文.

## Результат

- `qa_i18n_live`: **4/4 PASSED**, 7 assertions, 0 FAIL.
- Негативный probe (в RU-режиме `assert "Where did the explosion happen?"`) —
  **FAILED**, то есть English действительно НЕ отображается при выбранном русском.
  Probe убран из финального файла.

## Вывод

Перевод в игре работает корректно: RU i18n показывает свои строки, EN-фолбэк на этих
контрольных репликах не происходит, пары `old/new` в tl совпадают с тем, что реально
видно на экране.

Ограничение: проверено на 2 репликах пролога; массовое покрытие — в
`qa_i18n_{russian,japanese}.rpy` (248 вариантов выбора) и `qa_i18n_dialog_*`
(6302 диалога на язык).
