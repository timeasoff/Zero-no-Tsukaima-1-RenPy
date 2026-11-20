# QA: остаточные проблемы проекта (аудит 2026-11-20)

Сводка по cris currently open/known. Источники: `references/routes.md` §8,
`reports/qa/*`, `tools/replace_bg_placeholders.py`, `check_project.py`, код.

## A. Перевод (самая большая проблема)

| Проблема | Масштаб | Статус |
|---|---|---|
| Диалоги без пары в `game/tl/{russian,japanese}/` → молчаливый EN-fallback | **25 494 из 31 796** строк (80%) | OPEN — `reports/qa/2026-11-20_i18n_dialog_coverage.md` |
| Варианты выбора без tl-пары | **741 из 989** (75%) | OPEN — `reports/qa/2026-11-20_i18n_coverage.md` |
| Проверено на Game: RU/JA показывают свои строки, пары old/new совпадают | 4/4 live PASS | OK — `2026-11-20_i18n_live_check.md` |

То есть translation coverage ~20%; остальное при выборе RU/JA упадёт на английский.

## B. Ассеты

(2026-11-20) 895 заглушек id(K) заменены — см. коммит a042ea5; warnings 1198→303.

| Проблема | Масштаб | Статус |
|---|---|---|
| Заглушки `id(K)` без имени в `references/image_id_map.csv` | 148 id без filename; 895 с именем заменены 2026-11-20; **156 id реально используются без имени** (21 bg / 135 cg / 1 chara) | **FIXED 895**; конкретный список оставшихся — `reports/qa/2026-11-20_unknown_image_ids.md`. Источник для сопоставления (PS2 SCENEDAT) вне контейнера |
| Отсутствующие эмоции спрайтов (`l 3 angry`, `l 6*`, `g 2*`, `h 1..3`, `k 4*`, `w 1*`, `ha 1*`) | 54 identifier | PARTIAL — деградация на базовую позу + лог `[QA][SPRITE-FALLBACK]`; нужны оригиналы SCENEDAT |
| Голоса без `.ogg` | 77 NO AUDIO в sp91 | OPEN — `reports/extra/no_audio_ch91.md` |
| `transcriptions_ja_ru.csv`: 8 811 использованных голосов не помечены | 1 warning | OPEN — `tools/check_assets.py` |

## C. Инфраструктура/тесты

| Проблема | Статус |
|---|---|
| Save/Load в testcase — BLOCKED: TEST HARNESS | нужен ручной UI-прогон в реальной игре |
| Пиксельный baseline скриншота нестабилен (разрешение Xvfb) | comparison отключён; снимок просмотрен вручную |
| Звук не прослушивался (`SDL_AUDIODRIVER=dummy`) | ручная проверка нужна |
| 989 choice-тестов (~2.5 ч) и 6 302 диалоговых ×2 — полный прогон не выполнялся в этой сессии | доступны как финальная проверка |

## D. Логика/канон (из `routes.md` §8)

| Проблема | Статус |
|---|---|
| Оговорка PS2 `zero_tundele_count >= 4 → route 1` не применялась в `compute_zero_route()` | **FIXED 2026-11-20** — добавлена проверка в начале функции; тест `route_compute_tundele_override` PASS |
| `zero_kiss` не портировался, ветки 519/864/900/991 зашиты | **FIXED 2026-11-20** — `check_kiss()` по канону + диспетчеры в гл.12/23/24/27; тест `check_kiss_rule` PASS |
| Визуал тундэре (ошейник) | OPEN (§8 №7) — нет ассета в проекте |
| Какой блок — тундэре, какой дэре: `README.txt` против контента глав 90/91 | PROVISIONAL/??? (§8 №10) |
| `tndlEnd()`Scenario 1664 утеряна (NUL-порча в источнике — реально `tndl^@^@`) | **FIXED 2026-11-20** — хелпер `tndlEnd()` + `zero_tndl_done` добавлены; в порте возврат из extra делается `return` (эквивалент) |
| Достижимость главы 21 | **FIXED** — route 4 → `ch21`, тест `route_endpoint_r4_ch21` PASS; старый ??? устарел |
| `sp_l1` без пар `voice_name,voice_id` (77 строк) | **BLOCKED: NO SOURCE** — wav_source/ и метаданные ogg отсутствуют, JA-текст сцены 1699 не совпадает с портом (правило «по id, не по тексту» запрещает сопоставление). 77 ogg на месте, игра работает; `audio_converter check` OK |
| Инвентарь `routes.md` §5: нет таблиц глав 7–9 | PRESERVED — REFERENCE; детальная карта в `reports/qa/2026-11-20_route_map.md` |

## E. Уже исправлено в этой сессии (не проблемы)

- 6 рутов подключены к главам 13/17/21/25/10; единый `game_end`.
- 7 call-site extra-слотов подключены (`tndl_call_extra`).
- 46× `$ pause()` → `pause`, 20× `sprites="…"` → кортеж, fallback в `scene_fx`.
- Реальные runtime-баги, найденные walkthrough'ом.

## Приоритет рекомендуемый

1. **Перевод 25 494 строк** — определяющий фактор качества RU/JA для игрока.
2. **895 замен `id(K)`** — `python tools/replace_bg_placeholders.py --apply` (по заполненным filename).
3. **77 NO AUDIO + 8 811 неотмеченных голосов** — голосовые пропуски.
4. **Прогон 989 choice + 12 604 i18n тестов** как финальная приёмка (по главам).
5. Канонные OPEN из `routes.md` §8 — по решению пользователя.
