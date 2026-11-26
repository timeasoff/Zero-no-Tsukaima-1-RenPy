# Проверка спрайтов по всем главам и заглушки из PS2-оригиналов (2026-11-26)

Запрос пользователя: проверить спрайты, все места, где используются `id`, заменить
заглушками в виде оригинальных PS2-файлов из `ps2_source/IMAGES/ALL`; позже
пользователь подменит их апскейл-версиями. Аудит по всем главам выполнен
четырьмя независимыми субагентами (доска `T20261126-042500-5160`, маркеры
`reports/tasks/T20261126-042500-5160/S1.result.md` … `S4.result.md`).

## Источник и правило имён

- Оригиналы спрайтов: `D:\gameMake\ZnT-1\ZnT1\ps2_source\IMAGES\ALL\characters\` —
  370 PNG. (В работе value `ps2_source/IMAGES/ALL` есть только в рабочей копии,
  в git-ворктри его нет.)
- Имя файла = `SCENEDAT.BIN_<8 цифр HEX>.TM2_0000.PNG`, где HEX — id из
  `[SPRITE … image=+K]`. Доказательство: `references/image_id_map.csv:41` —
  id 35 → `SCENEDAT.BIN_00000023.TM2_0000` (0x23 = 35). Все замены 2026-11-25
  делались по этому же правилу.
- Важно: S4 сначала применил **десятичный** формат и получил ложные 60 «найденных
  оригиналов»; после corrections по hex — 0/60, все `id(N)` в тех главах
  обоснованно остались заглушками. Маркер S4 обновлён.

## Результаты аудита по группам

| Группа | `id(` внутри `show_sprites` | Комментарии `→ id(K)` | `*_fx("id(N)")` | sprites-like FX |
|---|---|---|---|---|
| S1: гл. 0–5 | 0 | 0 | 125 строк / 27 id | 0 |
| S2: гл. 6–12 | **3 → id(787)** | 3 (гл. 8) | 59 | 0 |
| S3: гл. 13–19 | 0 (22 вызова, все `None`) | 0 | 111 / 18 id | 0 |
| S4: гл. 20–28 + extra | 0 | 0 | 480 / 60 id | 0 |

В гл. 13–19 спрайты в порте не выведены (`show_sprites(None)`); в комментариях
источника 3604 строки `[SPRITE …]`, 2172 с `image=+`, но ни одного `id(`.
В гл. 20–28 15 id с hex-оригиналами уже заменены предыдущим проходом
(98 строк), оставшиеся 60 id оригиналов не имеют.

## Применённая правка

- id **787** (`[SPRITE lay8 image=+787 level=140 dir=1C]`) → оригинал
  `SCENEDAT.BIN_00000313.TM2_0000` (0x313 = 787, PNG 512×448 подтверждён).
- Заменены 3 вызова `show_sprites(("id(787)"))`:
  `game/chapters/8/script-ch8_1.rpy:968`,
  `game/chapters/8/script-ch8_2.rpy:16` и `:73`, плюс 4 комментария-маркера.
- Создана lossless webp-заглушка
  `ZnT1_MEDIA/images/chara/SCENEDAT.BIN_00000313.TM2_0000.webp` (43 158 байт).
- `references/image_id_map.csv`: строка 787 получила `filename` и пометку
  `ORIGINAL placeholder (2026-11-26)`.
- `references/sprite_id_map.csv`: добавлена строка
  `787,SCENEDAT.BIN_00000313.TM2_0000,3,417,16,lay8,…`.

## CLASSIFICATION / DISPOSITION

- DETECT: `id(787)` в `show_sprites` — **ERROR** (нессылочный заглушечный ид
  при наличии оригинала). DECISION/EDIT: заменён на stem. DISPOSITION: **FIXED**.
- DETECT: 125+59+111+480 `id(N)` в `*_fx` — **WARNING** (заглушки). INVESTIGATE:
  по hex-правилу оригиналов нет; 15 id в гл. 20–28 уже заменены ранее.
  CLASSIFICATION: PASS. DISPOSITION: **PRESERVED — JA/FORMAT** (без оригинала
  имя выдумывать нельзя).
- DETECT: `extra/sp90.rpy:3080` `id(165)` при 22 соседних именованных CG `s_dog`
  (S4, `???`). CLASSIFICATION: CANDIDATE. DISPOSITION: **??? / OPEN** —
  hex-оригинала `000000A5` нет; замена на `s_dog` была бы догадкой, не сделана.
- DETECT: PROVISIONAL/soldier 1 (394, 418, 500, 526, 570, 572, 768) — по hex
  оригиналов нет (проверено напрямую). CLASSIFICATION: WARNING.
  DISPOSITION: **PRESERVED — FUNCTIONAL**, без правки.
- DETECT: S4 десятичная интерпретация имён — **FALSE POSITIVE**, исправлено
  продолжением той же сессии субагента. DISPOSITION: **FALSE POSITIVE**.

## Проверки

- `check_project.py`: errors=0, warnings=307, **RESULT: OK**;
  `check_renpy_syntax.py`: OK.
- Docker compile и `qa_routes` — см. `reports/qa/2026-11-26_sprites_runtime.md`.
- Медиа (webp) в git не коммитится по `game/INSTRUCTION.md`.
