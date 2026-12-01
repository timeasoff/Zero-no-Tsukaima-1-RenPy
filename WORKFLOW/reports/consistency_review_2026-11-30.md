# Проверка четырёх замечаний пользователя (2026-11-30)

Источники: `RENPY_GAME/game/chapters/1/script-ch1_10.rpy`, `chapters/extra/sp90.rpy`,
`chapters/extra/sp91.rpy`, `scripts/features/sympathy.rpy`, `game/saves/persistent`,
JA-канон `SOURCE/converted_resourses/text/scripts/SCENE_0003.txt` и
`chapter_02_ゼロのルイズ.txt`.

---

## 1. `dele`-событие в `ch1_10` — подтверждено, правки нет

**DETECT.** Вопрос пользователя: «точно событие dele есть? Луиза ушла, а потом
оказалось, что никуда не ушла».

**INVESTIGATION.** В `script-ch1_10.rpy:23–28` стоит дэре-гейт:

```renpy
if zero_tundele >= 211:
    $ tndl_shown = tndl_call_extra(False, zero_dele_event)
    if tndl_shown: ... jump ch2
```

`False` = дэре; тундэре-гейт (`True`) — строки 17–22. Цепочка:
`tndl_call_extra()` → `tndl_pick()` → `tndl_scene_label(False, slot, event[slot])`
→ `sp_l1` / `sp_d1_scene_1700` / `sp91_scene_1701` (слот 0) и
`sp91_scene_1702/1705/1708/1711/1714` (слоты 1–5). Все лейблы существуют.
Канон: `SCENE_0003.txt:2551–2585`, `date()`: `zero_tundele >= 211 → getDeleScene()`.

Противоречие «ушла / не ушла» есть **в самом JA-источнике**:
`chapter_02_ゼロのルイズ.txt:2836` — «ルイズも朝の支度を終えてどっか出て行ったし»,
тогда как дэре-сцена `sp_l1` начинается с её реплики «おなか、空いてない？».

**CLASSIFICATION.** `PASS` (код соответствует канону) + `WARNING` (неактуальный
комментарий в `ch1_10.rpy:13–15`: «слоты 1..5 … не портированы», хотя мапинг
всех шести слотов добавлен в `sympathy.rpy:653–671`).

**DECIDE / DISPOSITION.** Противоречие зафиксировано как канон источника —
`PRESERVED — JA`. Комментарий оставлен без правки (требуется явное подтверждение
пользователя; предложено исправить отдельно). **FIX не применялся.**

## 2. Overlay «A tsundere event occurred!»

**INVESTIGATION.** Единственный вызов — `chapters/extra/sp_l1.rpy:3`:
`call overlay_screen("overlay", "A tsundere event occurred!", …)`.
`WORKFLOW/references/routes.md:393–394`: подпись **оставлена по решению
пользователя 2026-10-31** («в оригинале было так же»).

**CLASSIFICATION.** `PASS`. **DISPOSITION.** `PRESERVED — USER DECISION`.
Правки нет.

## 3. `saito_sympathy` в `persistent` — найдено и убрано

**DETECT.** Пользователь открыл persistent в игре и увидел `saito_sympathy`.
Поиск по `.rpy`, `.rpyc` и истории git — 0 совпадений: ни один актуальный код
переменную не создаёт и не читает.

**INVESTIGATION.** Прямое чтение `game/saves/persistent` (zlib + pickle) показало
40 ключей. Среди них 9 посторонних:

| Ключ | Значение | Что это |
|---|---|---|
| `saito_sympathy` | 50 | Саито — главный герой, шкалы симпатии к нему нет |
| `louise_sympathy` … `henrietta_sympathy` (6) | 50/80 | устаревшие копии store-переменных; текущая система хранит их в store (`default … = 0`, `NE persistent — для корректного rollback`) |
| `dialogueBoxOpacity`, `nameboxOpacity` | 0.82 / 0.43 | старые GUI-настройки, нигде не читаются |

Механизм появления: в `sympathy.rpy` есть fallback
`var_name = char_key + "_sympathy"` — при вызове с неизвестным `char_key` он
создаёт такую переменную динамически. Актуальных вызовов с `"saito"` нет, значит ключ —
наследие старой версии/отладки.

**CLASSIFICATION.** `ERROR` (мусорные ключи в persistent); служебные ключи Ren'Py
(`_seen_ever`, `_chosen`, `_seen_audio`, `_seen_images`, `_seen_translates`,
`_preferences`, `_console_*`, `_file_page` и т.п.) — `PRESERVED — FUNCTIONAL`,
удаление сбросит прогресс пропуска прочитанного и не уберётся надолго (движок
воссоздаст их).

**DECIDE / EDIT.** Добавлен `scripts/features/persistent_cleanup.rpy`: при старте
удаляет только 9 перечисленных ключей через `delattr(persistent, key)` с проверкой
`key in persistent.__dict__` (у `Persistent.__getattr__` возвращает None для любого
неизвестного атрибута, поэтому `hasattr()` здесь не работает). Ключи с `_` не
трогаются.

**RECHECK.** Компиляция SDK — rc=0; `check_project.py` — `RESULT: OK`.

**DISPOSITION.** `FIXED` для девяти ключей; `PRESERVED — FUNCTIONAL` для
движковых. Файл `game/saves/persistent` — локальный артефакт, не в git; очистка
произойдёт при следующем запуске игры.

## 4. Музыка перезапускалась после каждого выбора — исправлено

**DETECT.** `sp90.rpy`: 163 оператора `play music t29 fadein 1.0`, `sp91.rpy`: 153
`play music t3`. Всего 1471 оператор в 93 файлах chapters.

**INVESTIGATION.** В JA-источнике `[BGM bgm play=+30]` стоит в начале почти каждой
сцены, но движок PS2 не обрывает уже идущий трек. Ren'Py `play music` перезапускает
трек даже при том же имени. APIs SDK подтверждён:
`renpy.audio.music.play(..., if_changed=True)` — «если файл уже играет, он не
останавливается и не затирается».

**EDIT.**
* Новый `scripts/features/bgm_helper.rpy` с `play_bgm(track, fadein=0.0)` →
  `renpy.music.play(..., if_changed=True)`.
* Все 1471 `play music <track> [fadein X]` в 93 `.rpy` заменены на
  `$ play_bgm("<track>"[, fadein=X])`; fadein сохранён (1465×1.0, 4×0.5, 2 без).
* `if_changed=True` добавлен также в два прямых вызова: `sf_effect.rpy`
  (`fade_fx(new_music=…)`) и `portrait_choises.rpy` (`_choice_play_music`).

**RECHECK.** Остаток `play music` в `chapters/` — 0; `check_project.py` — `RESULT: OK`;
компиляция SDK — rc=0.

**DISPOSITION.** `FIXED`.

## 5. Runtime: `NameError: tndl_shown` при возврате из extra-сцены — исправлено

**DETECT.** Traceback пользователя: `ch1_10.rpy:19` → `if tndl_shown:` → NameError.

**INVESTIGATION.** `tndl_call_extra()` (~`sympathy.rpy:696`) вызывает
`renpy.call(label)`. `renpy.call()` переключает контекст через исключение, поэтому
выражение `$ tndl_shown = tndl_call_extra(...)` в вызывающем сценарии **не успевает
присвоить** — после `return` из `sp90`/`sp_l1` интерпретатор продолжает со следующей
строки (`if tndl_shown:`), где переменной ещё нет. Шаблон встречается в 13 главах.

**EDIT.** В `sympathy.rpy`: `default tndl_shown = False`; в `tndl_call_extra()` флаг
сбрасывается в False в начале и выставляется в True **до** `renpy.call(label)`.
В `qa_testcases.rpy` добавлены две регрессионные проверки `tndl_shown == True`
для дэре- и тундэре-гейтов `ch1_10`.

**RECHECK.** Компиляция SDK — rc=0; `check_project.py` — `RESULT: OK`.
Полный прогон QA-сьютов в этой среде не выполнялся (SDK 8.5.2 локально, игра
запускается под 8.6.2) — помечено как `OPEN` для запуска в контейнере.

**DISPOSITION.** `FIXED`.

---

## Итог проверок

* `python tools/check_project.py` — `RESULT: OK` (errors=0, warnings=305).
* `renpy.exe … compile` — rc=0.
* Правки JA и `tl/*` не производились (кроме уже бывших до этой проверки
  незакоммиченных правок пользователя в `sp90.rpy` и `tl/{japanese,russian}/dialogs.rpy`).

## PROVISIONAL / ??? / OPEN

* `???` — устаревший комментарий в `ch1_10.rpy:13–15` о «непортированных» слотах
  1..5 (код их мапит). Исправление предлагается отдельно.
* `OPEN` — прогнать `qa_routes` в контейнере с SDK 8.6.2 после правки `tndl_shown`.
