# Отчёт проверки симпатий и развилок — Глава 2 (источник chapter_03 黒髪の来訪者, сцены 68–136)

## Проверенные файлы порта
`RENPY_GAME/game/chapters/2/script-ch2_1.rpy` … `script-ch2_8.rpy` (8 частей)

## 1. Симпатия (update_sympathy / tndl)

Сверили все вызовы `【好感度】` источника главы 03 с портом.

| сцена источника | персонаж | значение | файл:строка порта | статус |
|---|---|---|---|---|
| 70 | louise | +10 | script-ch2_1.rpy:133 | ✓ |
| 71 | louise | -10 | script-ch2_1.rpy:182 | ✓ |
| 78 | louise | -10 | script-ch2_2.rpy:47 | ✓ |
| 79 | louise | +10 | script-ch2_2.rpy:70 | ✓ |
| 83 | siesta | -10 | script-ch2_2.rpy:285 | ✓ |
| 83 | haruna | +10 | script-ch2_2.rpy:293 | ✓ |
| 87 | louise | -10 | script-ch2_2.rpy:446 | ✓ |
| 88 | louise | +10 | script-ch2_2.rpy:521 | ✓ |
| 91 | louise | +10 | script-ch2_3.rpy:105 | ✓ |
| 92 | kirche | +10 | script-ch2_3.rpy:150 | ✓ |
| 96 | louise | +10 | script-ch2_3.rpy:457 | ✓ |
| 97 | kirche | +10 | script-ch2_3.rpy:486 | ✓ |
| 98 | louise | -10 | script-ch2_3.rpy:520 | ✓ |
| 107 | louise | +10 | script-ch2_4.rpy:238 | ✓ |
| 108 | siesta | -10 | script-ch2_4.rpy:262 | ✓ |
| 109 | haruna | +10 | script-ch2_4.rpy:280 | ✓ |
| 109 | louise | -10 | script-ch2_4.rpy:288 | ✓ |
| 112 | louise | +10 | script-ch2_4.rpy:510 | ✓ |
| 113 | louise | -10 | script-ch2_4.rpy:539 | ✓ |
| 116 | haruna | -10 | script-ch2_5.rpy:77 | ✓ |
| 117 | haruna | +10 | script-ch2_5.rpy:102 | ✓ |
| 1256 | louise | +20 | script-ch2_4b.rpy:20 | ✓ (move-блок) |
| 1257 | louise | +10 | script-ch2_4b.rpy:79 | ✓ |
| 1258 | louise | -10 | script-ch2_4b.rpy:106 | ✓ |
| 1261 | siesta | +20 | script-ch2_4b.rpy:188 | ✓ |
| 1263 | siesta | 0 (только tndl-30) | script-ch2_4b.rpy:280 | — (симпатии нет в источнике) |
| 1264 | siesta | -10 | script-ch2_4b.rpy:331 | ✓ |
| 1266 | kirche | +20 | script-ch2_4c.rpy:31 | ✓ |
| 1267 | kirche | 0 (только tndl-30) | script-ch2_4c.rpy:91 | — |
| 1268 | kirche | +10 | script-ch2_4c.rpy:101 | ✓ |
| 1269 | kirche | -10 | script-ch2_4c.rpy:121 | ✓ |
| 1271 | tabitha | +30 | script-ch2_4c.rpy:178 | ✓ |
| 1272 | tabitha | +15 | script-ch2_4c.rpy:219 | ✓ |
| 1274 | tabitha | -15 | script-ch2_4c.rpy:284 | ✓ |
| 1276 | haruna | +20 | script-ch2_4c.rpy:365 | ✓ |
| 1277 | haruna | +10 | script-ch2_4c.rpy:410 | ✓ |
| 1279 | haruna | -10 | script-ch2_4c.rpy:461 | ✓ |
| 1281 | haruna | +20 | script-ch2_5b.rpy:15 | ✓ |
| 1282 | haruna | -10 | script-ch2_5b.rpy:55 | ✓ |
| 1286 | kirche | +20 | script-ch2_5b.rpy:165 | ✓ |
| 1288 | kirche | 0 (только tndl-30) | script-ch2_5b.rpy:241 | — |
| 1289 | kirche | -10 | script-ch2_5b.rpy:266 | ✓ |
| 1291 | tabitha | +30 | script-ch2_5b.rpy:362 | ✓ |
| 1292 | tabitha | +15 | script-ch2_5b.rpy:434 | ✓ |
| 1294 | tabitha | -15 | script-ch2_5b.rpy:485 | ✓ |

Каждый `update_symmathy` acompanируется `tndl(±30)` с соответствующим знаком; `tndl(None)` — первая строка `label ch2` (script-ch2_1.rpy:4).

**Вердикт симпатии:** все события главы 03 соответствуют канону `sympathy_canon.csv` (sign + значение совпадают). Отклонений нет.

## 2. Развилки (меню / перемещения / свидания)

| сцена | тип | варианты источника | реализовано в порту | статус |
|---|---|---|---|---|
| 68 | меню | 69 / 70 / 71 | script-ch2_1.rpy (3 ветки) | ✓ |
| 77 | меню | 78 / 79 / 80 | script-ch2_2.rpy (3 ветки) | ✓ |
| 82 | меню | 83 / 84 | script-ch2_2.rpy (2 ветки) | ✓ |
| 86 | меню | 87 / 88 / 89 | script-ch2_2.rpy (3 ветки) | ✓ |
| 90 | меню | 91 / 92 / 93 | script-ch2_3.rpy (3 ветки) | ✓ |
| 100 | перемещение | corridor/kitchen/yard/classroom/l_room | script-ch2_4.rpy (5 + Leave) | ✓ |
| 106 | меню | louise/siesta/haruna | script-ch2_4.rpy (3 ветки) | ✓ |
| 110 | меню | 111 / 112 / 113 | script-ch2_4.rpy (3 ветки) | ✓ |
| 115 | меню | chase / stay | script-ch2_5.rpy (2 ветки) | ✓ |
| 120 | перемещение round 2 | l_room/k_room/t_room/corridor | script-ch2_5.rpy (4 + Leave) | ✓ |
| 125 | меню | 126 / 127 / 128 | script-ch2_6.rpy (3 ветки) | ✓ |
| 131 | дата | 5 девушек | script-ch2_6.rpy portrait_choice | ✓ |
| 1039 | меню | refuse/join/taste | script-ch2_7.rpy (3 ветки) | ✓ |
| 1044 | меню | 1045 / 1046 / 1047 | script-ch2_7.rpy (3 ветки) | ✓ |
| 1049 | меню | 1050 / 1051 / 1052 | script-ch2_8.rpy (3 ветки) | ✓ |
| 1054 | меню | 1055 / 1056 / 1057 | script-ch2_8.rpy (3 ветки) | ✓ |

Все `jump` между частями склеены без дыр (ch2 → ch2_2 → … → ch2_8 → ch3).

## 3. Тундэре (tundere / tndl)

| место | проверка | статус |
|---|---|---|
| `label ch2` — `$ tndl(None)` | script-ch2_1.rpy:4 | ✓ |
| Каждая ветка с `update_sympathy` | `$ tndl(±30)` с правильным знаком | ✓ |
| Гейт даты перед `portrait_choice` | script-ch2_6.rpy:229–240 (`<40` → extra, `>=211` → extra, иначе fallthrough) | ✓ |

## 4. Проблемы / PROVISIONAL

- Бой сцены 94 (battle) не портирован (API battle есть, шаблоны бойцов закомментированы) — это известно и зафиксировано в шапке `script-ch2_3.rpy` (комментарий строки 312–319). Не относится к симпатиям/развилкам.
- В scen 1263 (kirchе-ветка кухни) и 1267/1288 есть `tndl(±30)` без `update_sympathy` — соответствует источнику (симпатии в этих сценах нет).

## Итог
Глава 2 (все 8 частей) — симпатии и развилки портированы верно, соответствуют канону JA. Нет неперенесённых развилок и нет расхождений значений симпатии.
