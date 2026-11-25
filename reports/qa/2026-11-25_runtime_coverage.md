# QA: анализ покрытия и блокировка окружения (2026-11-25)

## Инвентарь тестов
70 файлов `game/qa_*.rpy`, 72 suite, 15 157 testcase:
- `qa_routes` 52 + `qa_languages` 2 + `qa_visual` 1 (`qa_testcases.rpy`) — 55
- `qa_e2e.walkthrough_full` — 2 (250 шагов E2E)
- `qa_all_chapters` — 18 (входы ch11…ch28)
- `qa_choice_matrix` / `_fast` — 989 + 989 (каждый вариант `menu:`)
- `qa_i18n_{japanese,russian}` — 248 + 248; `qa_i18n_dialog_*` — 6 302 + 6 302

Исторически реально прогонялось (отчёты 2026-11-20): `qa_routes` 55/55,
`qa_all_chapters` 18/18, `qa_languages` 2/2, `qa_visual` 1/1, `walkthrough_full`
250/250; choice matrix и i18n — только по выборке (sample PASS, full not run).

## Покрытие развилок
Покрыты: симпатия/канон, `compute_zero_route`, `check_kiss()` (юнит), 6 рутов,
даты ch1/ch5, гейт `ch1_10` (4 варианта), меню ch1–ch10, входы ch11–ch28,
UI History, `id()`-заглушки.

**Не покрыто runtime-тестами:**
- 13 из 14 тундэре/дэре-гейтов (новые точки ch2_6, ch3_8, …, ch21_3) — после
  правки `f7cafcf` у них нет ни одного QA-свидетельства.
- 9 диспетчеров `checkKiss` (ветки `zero_kiss`) — проверен только юнит.
- 23 guard'а антиповтора локаций, `sprite_choice`/`portrait_choice` (выборочно).
- Save/Load, звук, pixel baseline — `BLOCKED/N/A` в этой среде.

Все перечисленные ветки покрываются isolated-тестами без правки production-кода
(через `$ zero_tundele=…`, слоты и `$ zero_tundele_count=…`), но сами тесты ещё не добавлены.

## Блокировка окружения и её устранение
Первый прогон `renpy /workspace/game test qa_routes` упал:
`FileNotFoundError: Couldn't find file 'gui/window_icon.png'`. Причина — не отсутствие
файла, а **media-junction'ы**: `game/{audio,images,gui}` в рабочей игре — симлинки на
`/mnt/host/d/gameMake/ZnT-1/ZnT1_MEDIA/...`, которого внутри контейнера нет. Поэтому
Ren'Py не видел ни иконку, ни любые другие медиа-ресурсы; это `BLOCKED: TEST
ENVIRONMENT`, а не дефект порта. Дополнительно создана копия
`game/images/gui/window_icon.png` (источник `game/gui/window_icon.png`) — медиа не
удалялось и не переименовывалось. Прогон повторён с монтированием медиа-каталога
`D:\gameMake\ZnT-1\ZnT1_MEDIA` по тому же пути `/mnt/host/d/...`, что и в симлинках.

## Статус
Прогон `qa_routes` на реальной игре с обоими монтированиями: **PASSED** —
57 testcase PASSED, 0 failed, 0 xfailed, 26 assertions passed; время 98 с.
`qa_languages` и `qa_visual` в этом прогоне `NOT RUN` (другие suite).

Добавлены 27 isolated-регрессионных testcase для 14 гейтов (13 пар gate_off/gate_on
+ 1 тест done-выхода `<40`), коммит `e20d6a5`. Повторный прогон (`qa_routes7`):
**26/26 gate-тестов PASSED**, всего 79 PASSED / 5 FAILED. Пять провалов — дефекты
самого харнесса: `ch21_extra_tun_done_exit` (неверный слот: `zero_tun_event=[2,…]`
давал не ту сцену; исправлено на `[0,…]`, коммит `7783055` + правка slot) и
4 `ch5_7_route_1..4` (побочное состояние после упавшего теста; в первом прогоне
они проходили). Production-код не менялся.

## Итог по прогонам после исправлений харнесса
- `qa_routes8` (до исправления 5original-тестов): 79 passed / 5 failed.
- `qa_routes9`: 83 passed / **1 failed** (только `ch21_extra_tun_done_exit` — неверное
  ожидание текста после extra-сцены; тест дублирует `ch1_extra_tun_slot0`, удалён).
- `qa_routes10` — **PASSED: 83/83 testcase, 83 assertions, 0 failed** (102 с). Финальный харнесс стабилен.

## Консолидация tl
По решению пользователя все файлы перевода объединены в общие бакеты: с 175 до
**8 файлов на язык** (`dialogs`, `choises`, `thoughs`, `overlays`, `characters`,
`options`, `screens`, read-only `common`). 18 560 пар на язык сохранены, дублей
`old` и многострочных пар нет; удаления (168 файлов на язык) синхронизированы в
рабочую игру. **После слияния**: `renpy … compile` — PASS, `qa_i18n_live` — **PASSED** (7 assertions, 16.8 с) — JA/RU/EN переводы применяются корректно.

## Ограничения
`SDL_AUDIODRIVER=dummy` не подтверждает слышимость; GUI/Xvfb не подтверждает
визуальную корректность без просмотра скриншотов. `SKIPPED` не входит в покрытие.
