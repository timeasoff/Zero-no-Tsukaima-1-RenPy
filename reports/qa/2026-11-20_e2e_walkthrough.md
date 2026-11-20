# QA: настоящее сквозное прохождение (end-to-end walkthrough)

Дата: 2026-11-20. Ren'Py 8.5.2.26010301, Xvfb.
Файл теста: `game/qa_e2e.rpy` (suite `qa_e2e`, testcase `walkthrough_full`).
Лог: `.tmp/renpy_qa/logs/e2e_full11.log`.

## Что это именно

В отличие от `qa_routes` (isolated `run Jump`), здесь **нет ни одного `Jump`**:
- `click "New Game"` из главного меню;
- цикл на `parameter step = range(1, 251)` (в DSL нет `while`) — на каждом шаге
  `advance until screen "choice"|"sprite_choice_screen"|"portrait_choice_screen"|"Congratulations!!!"`,
  затем выбор **первого пункта** (`click pos (0.5, 0.97)` для `choice`,
  `keysym K_DOWN + K_RETURN` для sprite/portrait choice);
- завершение — достижение текста `Congratulations!!!` из `label attention`,
  проверяется `assert eval (store.qa_e2e_done)` на последнем шаге.

То есть пройден **реальный путь от главного меню до конца игры** через 250экранов выбора, без телепортации.

## Результат

- `walkthrough_full`: **250/250 шагов PASSED**, 1 assertion (финал достигнут), 0 FAIL.
- Время: 385 с (~6.5 мин) — в отличие от 1.5 мин isolated-тестов.
- `qa_routes`: 55/55, `qa_all_chapters`: 18/18, `qa_languages`: 2/2, `qa_visual`: 1/1 — все PASSED после правок.
- `compile` rc=0, `check_project.py` RESULT: OK.

## Реальные дефекты, найденные walkthrough'ом (и исправленные)

| # | Место | Дефект | Classification | Disposition |
|---|---|---|---|---|
| 1 | 46 вызовов `$ pause(1.0)` в gl. 2/13/14/21/22/25/26/extra | `NameError: name 'pause' is not defined` — в Ren'Py `pause` — statement, не Python-функция | ERROR | FIXED → `pause 1.0` |
| 2 | 20 вызовов `fade_fx(..., sprites="l 3 angry")` | строка вместо кортежа → сбой в `scene_fx` | ERROR | FIXED → `sprites=("...",)` |
| 3 | `fade_fx`/`scene_fx` не имел fallback для отсутствующих эмоций (только `show_sprites`) | `Image 'l 3' does not accept attributes 'angry'` | ERROR | FIXED — деградация на базовую позу в `scene_fx` (как в `show_sprites`) |
| 4 | `ch5_7_route_4` | флакер `skip fast` до текста «Siesta!» | WARNING | FIXED → `advance until` |

## Ограничения

- Pillow отсутствует — визуальный baseline проверен вручную (скриншот OpenGL корректен).
- Выбор всегда первого пункта — пройден один конкретный путь, не все 344 меню и не все 6 рутов (для них — isolated `qa_routes`).
- Звук не прослушивался (`SDL_AUDIODRIVER=dummy`).
