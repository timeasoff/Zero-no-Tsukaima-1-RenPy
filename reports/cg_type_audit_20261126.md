# Проверка `type="cg"` у вызовов CG (2026-11-26)

Запрос пользователя: проверить, что все CG-изображения при вызове имеют
параметр `type="cg"`.

## Регламент

`game/scripts/features/sf_effect.rpy:286-298`: `scene_fx(..., type="bg")` по
умолчанию; `type="cg"` переключает `bg_position = "cg_vignette"` (масштаб и
виньетка). Без флага CG показывается как обычный фон — визуальный дефект.
`references/ps2_to_renpy.csv`: `type="cg" обязателен`.

## DETECT / INVESTIGATE

- Детерминированный скан всех `game/chapters/**/*.rpy`: CG-признак определялся
  по комментарию `[EVENT_CG event image=+K]` и по `kind` строки
  `references/image_id_map.csv`; исключены цветовые заливки `black`/`white`.
- Независимые субагенты (2, группы гл. 0–14 и 15–28+extra) подтвердили и
  отфильтровали ложные срабатывания.
- Итого: **1041** CG-вызов, из них **253** уже имели `type="cg"`,
  **788** — нет. Субагенты выявили **11** ложных срабатываний, где
  `[EVENT_CG]` в комментарии относится к предыдущему вызову, а текущий — фон.

## CLASSIFICATION / DECISION

- 788 lacking `type="cg"` → **ERROR** (кроме 11).
- 11 stale-comment cases → **FALSE POSITIVE**, правка не применялась:
  `ch4_3:57/170/642`, `ch4_4:50`, `ch14_3:1015`, `ch22_2/3/4:51`,
  `ch23:663`, `ch25_3:667`, `sp_d1:179`.
- 4 `shake_fx(duration=0.8)` в `sp91.rpy:2324/2410/2451/2476` — без аргумента
  изображения, CG не показывают → **NOT APPLICABLE**, не трогались.
- 13 вызовов с `type="cg"` на `sky`/`sky_night` — задокументированное
  проектное соглашение (`reports/log.md`, `reports/assets_downscale_2026-11-23.md`)
  → **PRESERVED — FUNCTIONAL**.

## EDIT / RECHECK

- Добавлен `type="cg"` в **777 вызовов** в 51 файле.
- `check_project.py`: errors=0, warnings=306, **RESULT: OK**;
  `check_renpy_syntax.py`: OK.
- Повторный скан: настоящих пропусков 0; осталось только 4 `shake_fx` без
  изображения и 11 задокументированных ложных срабатываний.
- Runtime-прогон: `reports/qa/2026-11-26_cg_type_runtime.md`.
