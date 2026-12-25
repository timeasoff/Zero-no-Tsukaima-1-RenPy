# Скриптовые соответствия после коммитов 63aec8d / 57e08bb (25 декабря 2026)

Ren'Py 8.6.3.26121502+nightly, Windows, compile rc=0.

## DETECT / INVESTIGATION

После массового порта (`63aec8d`) и ручной правки (`57e08bb`) сверка скриптов с
`SOURCE/converted_resourses/text/chapters/` и `WORKFLOW/references/ps2_images.csv` выявила:

* 9 вызовов `fade_fx`/`flash_fx` с CG-масштабом 1920×1344 без `type="cg"`
  (5 `sky_night`, 4 `l_seat_4`) — все остальные 1169 таких вызовов используют `type="cg"`,
  а 1530 фонов 2560×1792 — без него;
* `script-ch6_1.rpy` (1133 строки, 237 голосов, сцены 344–359 и 1429–1448):
  ноль вызовов `fade_fx`/`play_bgm`, хотя источник задаёт 15 смен фона и смены BGM
  (t4, t18, t27, t19, t9, t29); `script-ch6_3.rpy:231` не включал t15 после `[BGM play=+16]`;
* `script-ch8_1.rpy` и `script-ch11_1.rpy`: стартовые сцены 405 и 467 не задавали
  монтажный фон и BGM; в `ch11_1` вместо `+30→t29` стоял `t4`;
* `script-ch10_3.rpy:1031`: ночной переход с многоточием без `pause(2.0)`
  (в остальных 61 таком переходе пауза есть);
* `script-ch20.rpy:421`: повреждённая строка многоточия `……… …. ..{#ch20_th_001}`
  при JA `………。` / `……。` / `….`, и несинхронный `old` в обоих `tl/`;
* `tl/russian/screens.rpy:7`: строка из пробелов в парсе `AI upscale`.

## CLASSIFICATION / DECIDE / EDIT

Все пункты — `ERROR` (несоблюдение канона/source или дефект парсинга), `FIXED`.
Правки внесены только в EN-скрипты, `old` в обоих `tl/` и RU-перевод повреждённой
строки; JA-`new` не изменялся.

## RECHECK

* `type="cg"` по размеру изображения: 0 расхождений (1530 bg без `type`, 1182 cg с `type`);
* `check_project.py`: `RESULT: OK` (errors=0);
* `check_typography.py --lang en|ru`, `check_renpy_syntax.py`: OK;
* `renpy.exe RENPY_GAME compile`: rc=0;
* `qa_natural` — все 6 маршрутов + обход карт (`ZNT_EXPLORE=1`): PASSED;
* `qa_special`, `qa_likes`, `qa_shake`, `qa_i18n_live`, `qa_map_exit`, `qa_all_chapters`: PASSED.

Стартовая BGM глав 0 и 1 не трогалась (эталон). Непортированные сцена 1063 (`ch4_6`)
и 41 вызов `tndl(None)` на входах частей — `PRESERVED — FUNCTIONAL` по прежним решениям.
