# Аудит порта по всем фронтам, кроме перевода и изображений (2026-12-01)

Скоуп: механика, код, APIs, разметка, аудио/голоса, консистентность данных.
Не проверялись: качество EN/RU/JA текста, пары old/new, спрайты/фоны/CG.

## Проверки (зелёные)

| Проверка | Результат |
|---|---|
| Компиляция Ren'Py SDK 8.5.2 | `rc=0` |
| `tools/check_project.py` | `RESULT: OK`, errors=0 (labels=1567, overlayK=34, strings=19137, voices=15807) |
| `tools/check_renpy_syntax.py` | OK |
| `tools/media/audio_converter.py check` | строк=15801, ogg=15801, нет_аудио=0, нет_в_манифесте=0 |
| `tools/check_voice_transcriptions.py` | OK с 1157 унаследованными `VOICE_NOT_IN_MAP` |
| `tools/check_assets.py` (аудио-часть) | OK; голоса по всем главам на месте |

## Целевой структурный аудит

1. **Labels:** 1543 в `chapters/`, дублей 0; по всему `game/` — 1565.
2. **Jump/call:** реальных переходов на несуществующие лейблы — 0
   (первичные 52 срабатывания были ложными: `call screen`, `call overlay_screen`,
   `jump intro` вне `chapters/`).
3. **Overlay:** 34 уникальных `from _call_overlay_screen_K`, дублей нет.
4. **Меню:** 0 блоков `menu:` без разобранных пунктов.
5. **Непортируемые вызовы** (`item`, `battle*`, `movie`, `coffee`, `wait*`,
   `sync`, `create`, `setZoom`, `setRotate`, `setAffineOrigin`, `swapLayers`,
   `screenShow`, `msgon/msgoff`, `beginSkip/endSkip`) в живом коде — 0.
   `forest_battle` в `ch1_1` — неподключённый стаб (`call` закомментирован,
   `init_battle` не определён); по проекту бой не портируется — `PRESERVED`.
6. **BGM:** 1471 вызов `play_bgm` в 93 файлах; 30 треков, у всех есть
   `define audio.tN` и `.ogg`; `if_changed=True` во всех путях проигрывания.
7. **Тундэре/дэре:** 14 дата-гейтов, в каждом число вызовов
   `tndl_call_extra` равно числу `if tndl_shown:`; `default tndl_shown` один.
8. **Симпатия:** 272 вызова `update_sympathy`, 19 пар «персонаж/значение»,
   все значения соответствуют `WORKFLOW/references/sympathy_canon.csv`
   (внеканонических — 0).
9. **Persistent:** ключи из `persistent_cleanup.rpy`
   (`saito_sympathy`, 6 `*_sympathy`, `dialogueBoxOpacity`, `nameboxOpacity`)
   в живом коде больше не используются — только в самом скрипте очистки.
10. **Python-инструменты:** синтаксис всех `.py` в `tools/` — OK.

## Найдено и исправлено

### `se_fx()` — неопределённая функция в `ch8_2.rpy`

**DETECT.** Три вызова `$ se_fx("se59")` / `"se95"` / `"se1_stop"` в строках
24, 145, 401; функция нигде не определена.
**CLASSIFICATION.** `ERROR` (гарантированный `NameError` в этой ветке).
**INVESTIGATION.** В непосредственно preceding строках уже стоят настоящие
Ren'Py-операторы: `play sound sfx_0059`, `play sound sfx_0095`, `stop sound`.
Вызовы `se_fx` — оставшийся дубль от нереализованного хелпера.
**DECIDE / EDIT.** Удалить три строки `$ se_fx(...)`, оставив реальные
звуковые операторы.
**RECHECK.** Компиляция `rc=0`; `check_project.py` `RESULT: OK`; повторный
аудил API: `se_fx` больше не вызывается.
**DISPOSITION.** `FIXED`.

## Итог

По всем проверенным фронтам (кроме перевода и изображений) порт консистентен.
Единственная реальная ошибка — `se_fx` — исправлена. Унаследованные
`VOICE_NOT_IN_MAP` и неактивный battle-стаб зафиксированы как давние долги
(`PRESERVED — LEGACY`), не регрессии этой сессии.

`qa_routes` затем прогнан на SDK 8.6.2: 83 passed / 0 failed (см. QA-отчёт).

## Дополнение (второй проход): lint, экраны, не-графические ассеты

**Lint (`renpy game --lint --error-code`, rc=1):** большинство строк —
незагружаемые картинки REMARK (вне scope). Не-графические находки:
* `ch1_1.rpy:4,11` — `screen battle_menu` / `battle_screen` не существуют;
  это неподключённый `label forest_battle` (бой не портируется).
* `options.rpy:14–20` — повторные `define gui.*_font` (переопределение `gui.rpy`,
  намеренная конфигурация).
* «Unreachable Statements» — мёртвый код после `jump`/`return`, на работу не влияет.
**CLASSIFICATION.** `WARNING / PRESERVED — LEGACY`. Компиляция и `qa_routes`
(PASSED, 83/83) подтверждают, что на основной маршрут это не влияет.

**Screens:** определено 39, используется 18; отсутствуют только два battle-screen
из мёртвого стаба (см. выше). Остальные `call/show screen` и `use` разрешаются.

**Аудио/video/шрифты:**
* `define audio.*` — 101, все `play sound/music` (66 ссылок) разрешаются.
  4 файла (`remark/sfx/{wink,nu_naher,thats_me,nostalgy}.ogg`) отсутствовали,
  реально используются в REMARK. **CLASSIFICATION.** `ERROR` (недостающий аудиофайл);
  **DISPOSITION.** `FIXED` — пользователь 2026-12-01 вернул все четыре `.ogg` в
  `REMARK/sfx/` (сигнатуры `OggS`, размеры 33–258 КБ). Повторный аудит: 101 define /
  66 play / 0 файлов без dest; компиляция `rc=0`, `check_project.py` OK.
  По правилам проекта медиа-файлы не коммитятся.
* 12 отсутствующих `video/cast/*.webm` встречаются **только в закомментированном**
  battle-контенте в `characters.rpy` — `PRESERVED — LEGACY`, бой не портируется.
* Шрифты (`fonts/*.ttf`) — все на месте.
* `options.rpy`: `config.version = "0.1.2"`, имя и `save_directory` заданы.

**Runtime QA (полный suite, SDK 8.6.2):** `qa_routes` — 83 passed / 0 failed,
85 assertions passed, `Status: PASSED`. См. `WORKFLOW/reports/qa/2026-12-01_port_mechanics.md`.

**Выходы глав:** все 29 папок глав имеют переход `jump ch<N+1>` / `jump attention`
/ `jump game_end`. Первоначальные 6 «подозрительных» (2, 3, 5, 10, 21, 25) оказались
ложными: их «последний» файл — боковая ветка с `return`, а основной маршрут выходит
из другого файла главы. **CLASSIFICATION.** `PASS`.

**Регистр путей (кросс-платформенный баг):** в git папка называется `REMARK`,
а все 30 `define audio.*` в `REMARK/remark.rpy` ссылались на `remark/sfx/…`.
На Windows это работало (регистронезависимая ФС), на Linux/devcontainer звуки
не находились. Исправлено: 30 define → `REMARK/sfx/…`. Пути картинок
`../remark/pics/…` не трогались (вне scope — изображения); там та же проблема
видна в lint и требует отдельного решения.
**CLASSIFICATION.** `ERROR`; **DISPOSITION.** `FIXED` для аудио.
**RECHECK.** Компиляция `rc=0`, `check_project.py` OK; 26 mp3-звуков разрешаются;
4 `.ogg` были возвращены пользователем 2026-12-01 — отсутствующих аудиофайлов
в проекте больше нет.

**Логи движка:** в корне `game/` лежат `errors.txt` (03:20, ошибки отступов,
уже исправлены), `traceback.txt` (03:44, timeout старого селектора, уже исправлен)
и `log.txt` (03:50, последний прогон `Status: PASSED`). Первые два — устаревшие
артефакты предыдущих падений, текущей компиляцией и QA не воспроизводятся.
**CLASSIFICATION.** `PASS` (старые логи); удаление файлов требует подтверждения
пользователя — не выполнялось.

**Финальные детали:** 15801 строка `voice` — все ID уникальны; все `char_key`
в `update_sympathy` относятся к шести определённым персонажам (10 вызовов без ключа
используют default `louise`); все kwargs `overlay_screen` (`text_mode`, `delay`,
`isUseBlur`, `sound_path`) соответствуют сигнатуре лейбла. `PASS`.

**Очистка persistent в рантайме:** свежий профиль в изолированном savedir
(после `test qa_routes.qa_smoke_render`) содержит 31 ключ вместо 40; все 9
устаревших ключей (`saito_sympathy`, 6 `*_sympathy`, `dialogueBoxOpacity`,
`nameboxOpacity`) отсутствуют. `persistent_cleanup.rpy` работает. **CLASSIFICATION.**
`PASS`.
