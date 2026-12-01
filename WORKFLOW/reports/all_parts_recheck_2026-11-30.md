# Перепроверка всех частей после правок BGM / persistent / tndl_shown (2026-11-30)

Объём: весь проект `RENPY_GAME/game` (28 глав + `extra`, 93 файла с BGM,
14 файлов с дата-гейтами tun/dele). Ни одного нового текстового изменения в
репликах не вносилось — проверялась целостность после предыдущих правок.

## Результаты механических проверок

| Проверка | Результат |
|---|---|
| `python tools/check_project.py` | `RESULT: OK`, errors=0, warnings=305, info=6 |
| `python tools/check_renpy_syntax.py` | OK, замечаний нет |
| `python tools/renpy_gui_smoke.py precheck` | 0 дефектов парсинга `tl/` |
| `python tools/check_placeholders.py` | OK; INFO: 2 ID в `image_id_map.csv` без `filename` (давний долг, не регрессия) |
| `python tools/check_assets.py` | OK; INFO: очередь `transcriptions_ja_ru.csv` пуста |
| `python tools/check_voice_transcriptions.py` | OK с 1157 предупреждениями (давние `VOICE_NOT_IN_MAP`); манифест: 14642 строки использованы, в очереди 0 |
| `python tools/check_typography.py --lang ru` | OK, 18571 строка |
| `python tools/check_typography.py --lang ja` | OK, 18571 строка, 344 «......» — INFO по правилу |
| `python tools/check_typography.py --lang en` | **1246 ELLIPSIS** в 34 файлах — см. классификацию ниже |
| `renpy.exe … compile` (SDK 8.5.2) | `rc=0` |

## Целевой аудит правок

1. **`play music` в `chapters/` — 0.** Все 1471 вызов заменены на
   `$ play_bgm(...)` в 93 файлах.
2. **Треки BGM:** 1471 вызов, 30 уникальных треков. У всех 30 есть
   `define audio.tN` и реальный `.ogg` в `audio/bgm/`. Пропусков нет.
3. **Остаток `play music` вне `chapters/` — 4 вызова**, все в
   `REMARK/remark.rpy` (`ou_eee loop`, `danger loop`, `epic_sax loop`) — это
   звуковые вставки подсистемы REMARK, а не BGM глав. **CLASSIFICATION:**
   `PASS` (другая подсистема); **DISPOSITION:** `PRESERVED — FUNCTIONAL`,
  сознательно не трогались (изменение поведения мемных вставок).
4. **Дата-гейты tun/dele:** 14 файлов, в каждом число
   `$ tndl_shown = tndl_call_extra(...)` равно числу `if tndl_shown:`.
   Рассинхрона нет. `default tndl_shown` объявлен ровно один раз.
5. **`renpy.music.play(...)` — 4 вызова**, все с `if_changed=True`
   (`bgm_helper.rpy`, `portrait_choises.rpy`, `sf_effect.rpy` + комментарий).
6. **Регрессия `tndl_shown`:** в `qa_testcases.rpy` две проверки
   (`ch1_extra_gate_on`, `ch1_extra_tun_slot0`) ожидают `tndl_shown == True`.

## Классификация найденного (DETECT → … → RECORD)

### EN-typography: 1246 `ELLIPSIS`

* **DETECT.** Проверка `check_typography_en` требует `…` вместо `...`.
* **INVESTIGATION.** 34 файла, в том числе эталонные главы 0/1
  (`script-ch1_1.rpy:16, 34, 58, …`). Скрипт-сверка: **0** ошибок попадают на
  строки, изменённые в этой сессии (все мои правки — строки `play_bgm`,
  `tndl_shown`, новые файлы). Следовательно finding полностью унаследован.
* **CLASSIFICATION.** `WARNING` (стилистический долг, не функциональная ошибка).
* **DECIDE.** Массовая замена `...` → `…` выходит за рамки запроса и задевает
  неприкосновенные эталоны глав 0/1 (`AGENTS.md` §1: не переписывать без нужды).
* **DISPOSITION.** `PRESERVED — CANON / LEGACY`. Записать как известный долг,
  не править в этой порции.
* **RECORD.** Настоящий отчёт + `WORKFLOW/reports/log.md`.

### Остальные INFO/WARNING

* 2 ID без `filename` в `image_id_map.csv` — `PRESERVED — FUNCTIONAL`
  (заглушки `id(K)` по политике справочника; ожидают заполнения человеком).
* 1157 `VOICE_NOT_IN_MAP` — `PRESERVED — LEGACY` (старые голоса без пар в
  `voice_id_map.csv`, вопрос был открыт ещё в `routes.md §8`, №11).
* 4 `play music` в REMARK — `PRESERVED — FUNCTIONAL` (см. выше).

## Итог

**Все части проходят проверки после правок.** Регрессий, вызванных заменой BGM,
чисткой persistent или правкой `tndl_shown`, не обнаружено: компиляция,
синтаксис, E1…E10/W1…W6/I1, типографика RU/JA, ассеты, голоса и целевой аудит
BGM/гейтов — зелёные.

**OPEN (без блокировки):** прогнать `qa_routes` на SDK 8.6.2 в контейнере;
EN-эллипсисы и давние VOICE_NOT_IN_MAP — отдельным проходом по согласованию.
