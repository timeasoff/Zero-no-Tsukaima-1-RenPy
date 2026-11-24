# Аудит системных экранов, медиа и lint SDK (2026-11-25)

## 0. Компиляция Ren'Py SDK — PASS
`docker run … renpy /workspace/game compile </dev/null` выполнился успешно: вывод пустой,
все `.rpyc` в `game/chapters/**` перегенерированы (время 25.11.2026 ~01:13), ошибок нет.
Ранее попытки уходили в таймаут из-за отсутствия явного `</dev/null` и entrypoint.

## 1. Ren'Py SDK lint (впервые успешно)
`docker run … renpy /workspace/game --lint --error-code` выполнился. Итог:
- **синтаксических ошибок нет**; game: 17 823 диалоговых блока, 367 меню,
  195 изображений, 40 экранов.
- 15 807 `voice file … not playable` + 2 149 `file … not loadable` — артефакт среды:
  в ворктриве не смонтирован media-junction `game/audio`; в рабочей игре все файлы
  проверены отдельно (см. §3).
- 2 реальных предупреждения: `chapters/1/script-ch1_1.rpy:4,11` — `call screen
  battle_menu` / `battle_screen`; экраны относятся к нереализованной по решению
  проекта системе боя (AGENTS.md §6), легаси-тестовый лейбл `forest_battle`.
  `PRESERVED — PROJECT DECISION`, эталон не трогался.
- `options.rpy` дубли `define gui.*` и `'disclaimer' is not an image` — унаследованные
  предупреждения, не относящиеся к порту контента.

## 2. Системные экраны и оверлеи
- 26 `overlay_screen`-вызовов; `from _call_overlay_screen_K` уникальны (K 1–15, 18–25
  + 3 legacy); следующий свободный K был 26.
- `attention.rpy` — 7 строк, все пары в JA/RU есть.
- `remark.rpy` — 481 пара; 21 непокрытое вхождение — перевод в `dialogs.rpy` или
  языконейтральные каомодзи/разметка → FALSE POSITIVE.
- tl/*/{options,screens,characters,overlays}: пустых `new` 0, дублей `old` 0.
- **Исправлено:** `game/tl/{japanese,russian}/screens.rpy:342,345` — `old "Magic",`
  и `old "Attack",` с завершающими запятыми; пары не распознавались. Запятые убраны.
- +4 W1 после правки — строки в тернарных выражениях, FALSE POSITIVE сканера.

## 3. Целостность медиа
Проверено 15 929 `.ogg` (15 829 voices + 100 sfx) полным декодированием `ffmpeg -f null`
и 655 `.webp` через `Pillow.verify()` + `load()`. **Битых файлов 0**, нулевых размеров нет.
Восстановление не потребовалось, файлы не переименовывались и не удалялись.

## 3.1. Дополнительные находки lint (разобраны)
- **`sfx_0042` в `script-ch18_4.rpy:1172,1248,1270,1288,1308`** — CLASSIFY ERROR:
  файл `audio/sfx/sfx_0042.ogg` есть, но не был объявлен в `game/definitions.rpy`,
  поэтому `play sound sfx_0042` не разрешался. DISPOSITION FIXED — добавлен
  `define audio.sfx_0042 = "audio/sfx/sfx_0042.ogg"`. Повторный lint запущен.
- **`script.rpy:8 'disclaimer' is not an image`** — FALSE POSITIVE: `disclaimer.webp`
  существует в `D:\gameMake\ZnT-1\ZnT1\game\images\`; ворктрив не видит media-junction.
- `options.rpy` дубли `define gui.*` — унаследованные предупреждения, не-port контент.

## 4. Титульные карточки (реальный пропуск)
В источнике 29 `[TITLE title("…")]`; в зоне проектов 6 и 13–22 (chapter_07,
chapter_14…chapter_23) — **11 карточек, в порте было 0**. Добавлены 11
`call overlay_screen(...) from _call_overlay_screen_K` с K **26–36** в стартовые лейблы
соответствующих глав:

| K | Файл | Источник / заголовок |
|---|---|---|
| 26 | `ch6/script-ch6_1.rpy` | 家出のお姫さま |
| 27 | `ch13/script-ch13_1.rpy` | 炎の予感 |
| 28 | `ch14/script-ch14_1.rpy` | 私のお兄ちゃん |
| 29 | `ch15/script-ch15_1.rpy` | 魔法の薬 |
| 30 | `ch16/script-ch16_1.rpy` | 微熱の使い手 |
| 31 | `ch17/script-ch17_1.rpy` | 女王の決断 |
| 32 | `ch18/script-ch18_1.rpy` | 貴族の意地 |
| 33 | `ch19/script-ch19_1.rpy` | 小悪魔と春風の協奏曲 |
| 34 | `ch20/script-ch20.rpy` | 小悪魔のおしおき |
| 35 | `ch21/script-ch21_1.rpy` | サイトのメイド |
| 36 | `ch22/script-ch22.rpy` | 料理の鉄人 |

Добавлено по 11 пар old/new в `tl/{japanese,russian}/overlays.rpy`; JA дословно из
`[TITLE]`, формат `第N章「…」` как в принятых карточках; RU по смыслу. Существующие K
и эталонные главы 0/1 не тронуты. `overlay K: max=36 used=34 next_free=37`.

## Проверки
- `python tools/check_project.py` → `errors=0 warnings=292`, **RESULT: OK**
- `python tools/check_renpy_syntax.py` → **OK**
