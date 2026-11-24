# Аудит звуков и изображений (2026-11-24)

## Звуки (SE)
- Уникальных SE-имён в порте: **40** (31 `sfx_NNNN`, 6 описательных, 3 `ch0_l_00*`)
- Файлы на месте: **40/40**, отсутствующих — 0
- Источник: 35 уникальных SE-id; портировано 31; не портируются ровно 4 (43, 45, 74, 87)
  — точное совпадение с решением проекта `assets` §2. Лишних id нет.
- Справочник SE в `references/` отсутствует по дизайну; §2 скилла `assets` устарел
  (9 файлов против ~90 реальных) — observation, не дефект порта.

## Изображения
- `id(K)`-заглушек: 163 уникальных / 2 685 вхождений. K вне `image_id_map.csv` — **0**;
  заглушек с заполненным `filename` — **0** (E10/W6 чисто).
- Именованных фонов/CG: 112 уникальных / 1 510 вхождений.
- Спрайтов: 198 уникальных / 8 162 вхождения.

### Найдено и исправлено (38 мест, 11 файлов)
Выдуманные «на глазок» имена заменены на реальные из `references/image_id_map.csv`
по точным `image=+K` из `ps2_source/events_full/`:

| Было | Стало | Места |
|---|---|---|
| `bg kirche_room`, `bg tabitha_room` | `room` (+91/94) | ch1_10 |
| `bg kirche_room_night`, `bg tabitha_room_night` | `room_night` (+93/96) | ch1_8, ch2_5b |
| `council_room` | `osman_cabinet` (+29) | ch10_1 ×5, ch10_2 |
| `corridor` | `dining_hall` (+20), `classroom` (+23) | ch10_1, ch10_2 |
| `classroom2` | `louise_room_night` (+12) | ch10_2:41 |
| `nightsky` | `sky_night` (+90) | ch10_2:264 |
| `courtyard` | `yard_night` (+28) | ch10_2:266 |
| `theater_backstage` | `id(54)` (filename пуст → законная заглушка) | ch11_3:266 |

18 мест спрайтов исправлено по фактическим `[SPRITE … image=+K]` и `sprite_id_map.csv`
(`si 2`→`si 1` +489; `s 2`→`s 1 sad`/`s 3 happy`/`s 3 sad`/`s 1 happy` +392/396/425/429;
`si 2`→`si 4 sad` +528).

### Импортированы недостающие спрайты (5)
Из `ZNT_DECODING/.../SCENEDAT.BIN/*.PNG` → `game/images/chara/*.webp` (WebP q95 method6,
размер 640×448 совпадает с существующими ассетами): `s 2` (+401), `s 2 happy` (+403),
`si 4 sad` (+528), `m 3 sad` (+880), `m 4 angry` (+889).

### PROVISIONAL / ??? (без правок)
`si 2` (500), `si 4 angry` (526), `g 2 angry` (570), `g 2 sad` (572) — в архиве нет PNG;
`h 2 scared` (768) и `s 2` в ch8_3 (lay5 +426) — нет записи в `sprite_id_map.csv`.
Имена «на глазок» не подбирались.

## Компиляция Ren'Py SDK
Попытка `docker run … renpy /workspace/game compile` дважды превысила таймаут (120 с и
600 с) в этой среде. Компиляция не подтверждена; синтаксис проверен
`check_renpy_syntax.py` → OK.

## Проверки
- `python tools/check_project.py` → `errors=0 warnings=287`, **RESULT: OK**
- `python tools/check_renpy_syntax.py` → **OK**
