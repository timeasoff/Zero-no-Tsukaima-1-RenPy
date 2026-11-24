# Аудит смен сцен — глава 18 (источник `chapter_19_貴族の意地.txt`)

Дата: 2026-11-24. Задача S17 (независимый аудитор).

## Источник и границы

- `ps2_source/chapters/chapter_19_貴族の意地.txt`: core-сцены **696–738** (43),
  extra/date-сцены **1199–1203** (5). Всего 48 сцен.
- Точные аргументы: `ps2_source/events_full/chapter_19_貴族の意地.txt`
  (`next()` / `selectItem()` / `dateItem()` / `date()`).
- Порт: `game/chapters/18/script-ch18_1.rpy` (696–705),
  `script-ch18_2.rpy` (706–713), `script-ch18_3.rpy` (714–723),
  `script-ch18_4.rpy` (724–738).
- `game/chapters/18/script-ch18.rpy` — стандартный stub (`ch18_stub → game_end`),
  такой же, как `ch13/ch14/ch15/ch16/ch17_stub`; ошибкой не является.
- Точка входа `label ch18` (`script-ch18_1.rpy:4`) вызывается из
  `chapters/17/script-ch17_2.rpy:594`.

## Таблица переходов (core 696–738)

| сцена | событие источника | цель | порт | результат |
|---|---|---|---|---|
| 696 | 【選択肢】×3 | 697 / 698 / 699 | `menu` → `ch18_1_scene_697/698/699` | OK |
| 697 | → next scene 700 | 700 | `jump ch18_1_scene_700` | OK |
| 698 | → next scene 700 | 700 | `jump ch18_1_scene_700` | OK |
| 699 | → next scene 700 | 700 | `jump ch18_1_scene_700` | OK |
| 700 | → next scene 701 | 701 | `jump ch18_1_scene_701` | OK |
| 701 | 【選択肢】×3 | 702 / 703 / 704 | `menu` → `ch18_1_scene_702/703/704` | OK |
| 702 | → next scene 705 | 705 | `jump ch18_1_scene_705` | OK |
| 703 | → next scene 705 | 705 | `jump ch18_1_scene_705` | OK |
| 704 | → next scene 705 | 705 | `jump ch18_1_scene_705` | OK |
| 705 | → next scene 706 | 706 (часть 2) | `jump ch18_2` → fallthrough в `ch18_2_scene_706` | OK |
| 706 | → next scene 707 | 707 | `jump ch18_2_scene_707` | OK |
| 707 | → next scene 708 | 708 | `jump ch18_2_scene_708` | OK |
| 708 | 【選択肢】×3 | 709 / 710 / 711 | `menu` → `ch18_2_scene_709/710/711` | OK |
| 709 | → next scene 712 | 712 | `jump ch18_2_scene_712` | OK |
| 710 | → next scene 712 | 712 | `jump ch18_2_scene_712` | OK |
| 711 | → next scene 712 | 712 | `jump ch18_2_scene_712` | OK |
| 712 | → next scene 713 | 713 | `jump ch18_2_scene_713` | OK |
| 713 | 【選択肢】×3 | 714 / 715 / 716 | **menu отсутствует**, `jump ch18_3` → только 714 | **ERROR** (вопрос 1) |
| 714 | → next scene 717 | 717 | `jump ch18_3_scene_717` | OK |
| 715 | → next scene 717 | 717 | `jump ch18_3_scene_717` | OK (но сцена без входа) |
| 716 | → next scene 717 | 717 | `jump ch18_3_scene_717` | OK (но сцена без входа) |
| 717 | → next scene 718 | 718 | `jump ch18_3_scene_718` | OK |
| 718 | 【選択肢】×3 | 719 / 720 / 721 | `menu` → `ch18_3_scene_719/720/721` | OK |
| 719 | → next scene 722 | 722 | `jump ch18_3_scene_722` | OK |
| 720 | → next scene 722 | 722 | `jump ch18_3_scene_722` | OK |
| 721 | → next scene 722 | 722 | `jump ch18_3_scene_722` | OK |
| 722 | → next scene 723 | 723 | `jump ch18_3_scene_723` | OK |
| 723 | 【選択肢】×3 | 724 / 725 / 726 | `menu` → `ch18_4` ×3 (**все в 724**) | **ERROR → FIXED** |
| 724 | → next scene 727 | 727 | `jump ch18_4_scene_727` | OK |
| 725 | → next scene 727 | 727 | `jump ch18_4_scene_727` | OK (вход восстановлен) |
| 726 | → next scene 727 | 727 | `jump ch18_4_scene_727` | OK (вход восстановлен) |
| 727 | → next scene 728 | 728 | `jump ch18_4_scene_728` | OK |
| 728 | 【選択肢】×3 | 729 / 730 / 731 | `menu` → `ch18_4_scene_729/730/731` | OK |
| 729 | → next scene 732 | 732 | `jump ch18_4_scene_732` | OK |
| 730 | → next scene 732 | 732 | `jump ch18_4_scene_732` | OK |
| 731 | → next scene 732 | 732 | `jump ch18_4_scene_732` | OK |
| 732 | → next scene 733 | 733 | `jump ch18_4_scene_733` | OK |
| 733 | 【選択肢】×3 | 734 / 735 / 736 | `menu` → `ch18_4_scene_734/735/736` | OK |
| 734 | → next scene 737 | 737 | `jump ch18_4_scene_737` | OK |
| 735 | → next scene 737 | 737 | `jump ch18_4_scene_737` | OK |
| 736 | → next scene 737 | 737 | `jump ch18_4_scene_737` | OK |
| 737 | → next scene 738 | 738 | `jump ch18_4_scene_738` | OK |
| 738 | 【デート】→ 1199; 【デート進行】→ 739 | 1199 / 739 | `jump game_end` | **не портировано** (вопросы 2, 3) |

### Date-сцены 1199–1203 (не портированы)

| сцена | событие источника | цель | порт | результат |
|---|---|---|---|---|
| 1199 | 【選択肢】×3 | 1200 / 1201 / 1202 | нет | не портировано (вопрос 2) |
| 1200 | → next scene 1203 | 1203 | нет | не портировано (вопрос 2) |
| 1201 | → next scene 1203 | 1203 | нет | не портировано (вопрос 2) |
| 1202 | → next scene 1203 | 1203 | нет | не портировано (вопрос 2) |
| 1203 | → next scene 739 (= гл. 19) | 739 | нет | не портировано (вопрос 2) |

## Подтверждённая ошибка и правка

**Сцена 723** (`game/chapters/18/script-ch18_3.rpy:361–367`). В источнике
(`events_full:1457–1459`) три варианта ведут в сцены **724 / 725 / 726**;
в порте все три пункта меню вели в `ch18_4`, т. е. всегда в сцену 724.
Лейблы `ch18_4_scene_725` и `ch18_4_scene_726` не имели ни одного входа.

Classification: `ERROR` (WRONG_TARGET ×3 + 2 unreachable scene labels).
Investigation: `chapters:1528–1530`, `events_full:1457–1459`, проверка по
`verify_ch18.txt` (до правки: ORPHAN `ch18_4_scene_725`, `ch18_4_scene_726`).
Disposition: `FIXED` — изменены только три строки `jump` в `.rpy`, новые
переводимые строки не вводились, `tl/` не трогался:

```
ch18_3_c_723_1 → jump ch18_4_scene_724
ch18_3_c_723_2 → jump ch18_4_scene_725
ch18_3_c_723_3 → jump ch18_4_scene_726
```

После правки оба лейбла имеют вход, текст пунктов меню и их пары `old/new`
в `tl/{japanese,russian}/ch18_3_choises.rpy` остались прежними.

## Результаты проверок

- `jump`/`call` на несуществующие лейблы — **нет** (проверено по всем 48
  лейблам главы и 1448 лейблам проекта: `missing targets: []`).
- Дублирующихся лейблов в главе — **нет**. `overlay_screen`-вызовов
  и `call` в главе 18 нет.
- Висячих лейблов без входа после правки — **2**: `ch18_3_scene_715`,
  `ch18_3_scene_716` (причина — вопрос 1). Остальные «без входа» — штатные
  точки входа (`ch18`, `ch18_1_scene_696`, `ch18_2_scene_706`,
  `ch18_3_scene_714`, `ch18_4_scene_724`) и stub `ch18_stub`.
- Порядок core-сцен в порте совпадает с источником: 696→…→705 | 706→…→713 |
  714→…→723 | 724→…→738. Все 34 core-события `→ next scene` покрыты
  корректными `jump` (ещё 4 date-перехода не портированы — вопрос 2).
- `python tools/check_renpy_syntax.py --chapter 18` → **OK**.
- `python tools/check_project.py` → **RESULT: OK** (errors=0, warnings=302 —
  общепроектный фон, не ошибки главы 18).

## ВОПРОСЫ (не исправлял — требуется решение ведущего)

1. **Сцена 713: потеряно меню на 714 / 715 / 716.** В `chapters:1316–1318` и
   `events_full:1237–1239` — три варианта; в порте `script-ch18_2.rpy:1084–1162`
   меню отсутствует, стоит сразу `jump ch18_3` (сцена 714). Лейблы
   `ch18_3_scene_715` и `ch18_3_scene_716` existют с репликами, но недостижимы.
   Classification: `ERROR` (omission + 2 unreachable labels), disposition: `???`.
   Не исправлял: добавление меню требует трёх новых EN-строк и пар `old/new`
   в обоих `tl/`, а `tl/` в задаче S17 запрещён; без пар `check_project.py`
   дал бы E4/E5. Предложение: отдельная порция `ch18_2` + `tl/` с EN-текстом
   вида "I'll be right back with help!" / "But, I…" / "Oh, I'll stay and fight too!".

2. **Date-сцены 1199–1203 не портированы.** `chapters:2207–2208` и
   `events_full:2044–2045`: `dateItem(ルイズ, 1199)` + `date(739, …)`; в порте
   после сцены 738 стоит `jump game_end`. В `reports/ch18/4.md:32` это
   зафиксировано как осознанный выбор («extra 1199–1203 и глава 19 — вне
   порции»). Нужно ли портировать date-цепочку или оставить как есть?
   Переход сам по себе не «обрыв» — `game_end` ведёт в `attention`.

3. **Конец главы не ведёт в следующую.** `script-ch18_4.rpy:1130`:
   `jump game_end` вместо `jump ch19`. Глава 19 портирована полностью и
   начинается со сцены 739 (`chapters/19/script-ch19_1.rpy:8`), т. е. это
   ровно цель `→ next scene 739` / `date(739, …)`. Сейчас основная линия
   обрывается на экране «end of available content», и главы 19–28 недостижимы
   в нормальном прохождении (только через QA-харнесс `qa_all_chapters.rpy:59`).
   Classification: `ERROR` (WRONG_END_TARGET) по критерию задачи S17,
   disposition: `USER DECISION` — не менял, так как в `reports/ch18/4.md`
   и `reports/translation_plan.md` зафиксировано намерение закончить на
   `jump attention`; однотрочечная правка `jump game_end` → `jump ch19`
   возможна по решению ведущего.

## Итог

Из 34 переходов `→ next scene` core-глав и 9 меню источника глава 18 имеет
одну подтверждённую и исправленную ошибку (меню сцены 723) и один
неисправленный omission (меню сцены 713) plus два открытых вопроса по
date-ветке и стыку с главой 19. Все цели `jump` существуют, синтаксис и
`check_project.py` — OK.
