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

OPEN: прогнать `qa_routes` на SDK 8.6.2 в контейнере (локально только 8.5.2).
