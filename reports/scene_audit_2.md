# Аудит смен сцен: глава 2 (источник `chapter_03_黒髪の来訪者.txt`)

Задача S1 (`T20261124-193951-8318_S1`). Независимый аудитор. Дата: 2026-11-24.

## 1. Что проверялось

* Источник: `ps2_source/chapters/chapter_03_黒髪の来訪者.txt` — 135 границ сцен
  (`0068…0136`, `1034…1058`, `1256…1296`) и 99 событий `→ next scene N`.
* Порт: `game/chapters/2/script-*.rpy` — 11 файлов (`ch2_1`…`ch2_8`, включая
  `ch2_4b/4c/5b`), 58 `label`, 72 `jump`, 7 `call`, все `$ fade_fx(...)`.
* Извлечение сделано скриптами `.tmp/S1_scene_audit_extract.py` и
  `.tmp/S1_scene_map.py` (сырые данные — `.tmp/S1_scene_audit_extract.txt`,
  `.tmp/S1_scene_map.txt`).

## 2. Соответствие сцен порту (карта)

| Файл порта | Лейблы / сцены источника |
|---|---|
| `script-ch2_1.rpy` | `ch2` = 0068–0075 |
| `script-ch2_2.rpy` | `ch2_2` = 0076–0089 (внутри: `hallway_ch2_2`=81, `l_room_ch2_2`=82, `derf_ch2_2`=85, `back_class_ch2_2`=86) |
| `script-ch2_3.rpy` | `ch2_3` = 0090–0098 (внутри: `ch2_3_battle`=94, `ch2_3_after`=95) |
| `script-ch2_4.rpy` | `ch2_4` = 0099–0114 (внутри: `ch2_4_map`, `ch2_4_leave`, `ch2_4_room`=106, `ch2_4_dinner`=110, `ch2_4_after`=114) |
| `script-ch2_4b.rpy` | `hallway_ch2_4`=1256–1265, `kitchen_ch2_4`=1261–1265 |
| `script-ch2_4c.rpy` | `yard_ch2_4`=1266–1275, `classroom_ch2_4`=1271–1275, `l_room_ch2_4`=1276–1280 |
| `script-ch2_5.rpy` | `ch2_5` = 0115–0120 (внутри: `ch2_5_chase`=116, `ch2_5_stay`=117, `ch2_5_dinner`=118, `ch2_5_council`=119, `ch2_5_after`=120, `ch2_5_map`, `ch2_5_leave`) |
| `script-ch2_5b.rpy` | `l_room_ch2_5`=1281–1290, `kirche_room_ch2_5`=1286–1295, `tabitha_room_ch2_5`=1291–1295, `corridor_ch2_5`=1296 |
| `script-ch2_6.rpy` | `ch2_6` = 0125–0131 (внутри: `ch2_6_night`=129, `ch2_6_cabinet`=130, `ch2_6_morning`=131), `date_louise_ch2_6`=1034–1037 |
| `script-ch2_7.rpy` | `date_louise_ch2_7`=1038, `date_siesta_ch2_7`=1039, `ch2_7_siesta_refuse`=1040, `ch2_7_siesta_join`=1041, `ch2_7_siesta_taste`=1042, `ch2_7_siesta_kitchen`=1043, `date_tabitha_ch2_7`=1044, `ch2_7_tabitha_1045`, `ch2_7_tabitha_1046` |
| `script-ch2_8.rpy` | `ch2_8_tabitha_1047`, `ch2_8_tabitha_1048`, `date_kirche_ch2_8`=1049, `ch2_8_kirche_1050/1051/1052/1053`, `date_haruna_ch2_8`=1054, `ch2_8_haruna_1055/1056/1057/1058` |

Порядок сцен в порте совпадает с порядком в источнике (включая то, что
сцены-заглушки 0101–0105 и 0121–0124 заменены картами `ch2_4_map`/`ch2_5_map`,
а 0132–0136 — `portrait_choice` в `ch2_6_morning`).

## 3. Проверка каждого `→ next scene N` (все 99)

Все 99 переходов закрыты. Группы:

| `→ next scene` (источник) | Как закрыто в порту | Статус |
|---|---|---|
| 72 (из 69/70/71), 73, 77, 82, 100 | fallthrough внутри того же лейбла (`ch2`, `ch2_2`, `ch2_4`) | OK |
| 76 (из 74/75) | `jump ch2_2` (`ch2_1:425,460`) = сцена 76 | OK |
| 81 (из 78/79/80) | `jump hallway_ch2_2` (`ch2_2:64,86,121`) = сцена 81 | OK |
| 85 (из 83/84) | `jump derf_ch2_2` (`ch2_2:321,341`) = сцена 85 | OK |
| 86 | `jump back_class_ch2_2` (`ch2_2:409`) = сцена 86 | OK |
| 90 (из 87/88/89) | `jump ch2_3` (`ch2_2:487,542,576`) = сцена 90 | OK |
| 94 (из 91/92/93) | `jump ch2_3_battle` (`ch2_3:122,165,203`) = сцена 94 | OK |
| 95 | `jump ch2_3_after` (`ch2_3:323`) = сцена 95 | OK |
| 99 (из 96/97/98) | `jump ch2_4` (`ch2_3:474,502,538`) = сцена 99 | OK |
| 1256/1261/1266/1271/1276 (заглушки 101–105) | `ch2_4_map` → `hallway/kitchen/yard/classroom/l_room_ch2_4` (порядок 廊下/厨房/中庭/教室/ルイズの部屋 сохранён) | OK |
| 110 (из 107/108/109) | `jump ch2_4_dinner` (`ch2_4:248,268,302`) = сцена 110 | OK |
| 114 (из 111/112/113) | `jump ch2_4_after` (`ch2_4:499,528,557`) = сцена 114 | OK |
| 115 | `jump ch2_5` (`ch2_4:615`) = сцена 115 | OK |
| 118 (из 116/117) | `jump ch2_5_dinner` (`ch2_5:87,111`) = сцена 118 | OK |
| 119 | `jump ch2_5_council` (`ch2_5:129`) = сцена 119 | OK |
| 120 | `jump ch2_5_after` (`ch2_5:365`) = сцена 120 | OK |
| 1281/1286/1291/1296 (заглушки 121–124) | `ch2_5_map` → `l_room/kirche_room/tabitha_room/corridor_ch2_5` (порядок ルイズ/キュルケ/タバサ/廊下 сохранён) | OK |
| 129 (из 126/127/128) | `jump ch2_6_night` (`ch2_6:107,129,147`) = сцена 129 | OK |
| 130 | `jump ch2_6_cabinet` (`ch2_6:155`) | OK |
| 131 | `jump ch2_6_morning` (`ch2_6:213`) | OK |
| 1034/1039/1044/1049/1054 (заглушки 132–136) | `portrait_choice` в `ch2_6:240–246` → `date_louise_ch2_6`, `date_siesta_ch2_7`, `date_tabitha_ch2_7`, `date_kirche_ch2_8`, `date_haruna_ch2_8` | OK |
| 1038 (из 1035/1036/1037) | `jump date_louise_ch2_7` (`ch2_6:344,385,416`) = сцена 1038 | OK |
| 1043 (из 1040/1041/1042) | `jump ch2_7_siesta_kitchen` (`ch2_7:87,105,136`) = сцена 1043 | OK |
| 1048 (из 1045/1046/1047) | `jump ch2_8_tabitha_1048` (`ch2_7:337,388`, `ch2_8:33`) = сцена 1048 | OK |
| 1053 (из 1050/1051/1052) | `jump ch2_8_kirche_1053` (`ch2_8:154,169,188`) = сцена 1053 | OK |
| 1058 (из 1055/1056/1057) | `jump ch2_8_haruna_1058` (`ch2_8:289,306,335`) = сцена 1058 | OK |
| 137 (концы дат 1038/1043/1048/1053/1058) | `return` из дат (вызываются через `renpy.call` в `portrait_choice`) → `ch2_6:250 jump ch3` | OK |
| 1260/1265/1270/1275/1280/1285/1290/1295 | инлайн-меню внутри `hallway/kitchen/yard/classroom_ch2_4` и `l_room/kirche_room/tabitha_room_ch2_5` (ветки 1257–1259 и т.п. → финальная сцена fallthrough) | OK |

Меню дат сверены с источником напрямую: `scene 1039` → 1040/1041/1042
(`ps2_source…:3244–3246`), `scene 1044` → 1045/1046/1047 (`…:3500–3502`),
`scene 1049` → 1050/1051/1052 (`…:3710–3712`), `scene 1054` → 1055/1056/1057
(`…:3873–3875`) — все совпадают с метками переходов в порту.

## 4. Висячие цели и «висячие» лейблы

* **Цели вне главы 2** (ожидаемо, не ошибка): `ch3` — определено в
  `game/chapters/3/script-ch3_1.rpy:4`; `open_door`, `overlay_screen` —
  глобальные лейблы. Других переходов в несуществующие лейблы нет.
* **Лейблы без внутреннего входа** — все являются легитимными точками входа:
  * `ch2` — вход в главу;
  * `ch2_4_leave`, `ch2_5_leave` — цели пунктов «Leave» в `sprite_choice`;
  * `hallway_ch2_4`, `kitchen_ch2_4`, `yard_ch2_4`, `classroom_ch2_4`,
    `l_room_ch2_4`, `l_room_ch2_5`, `kirche_room_ch2_5`,
    `tabitha_room_ch2_5`, `corridor_ch2_5` — цели `sprite_choice` в картах
    `ch2_4_map`/`ch2_5_map`;
  * `date_louise_ch2_6`, `date_siesta_ch2_7`, `date_tabitha_ch2_7`,
    `date_kirche_ch2_8`, `date_haruna_ch2_8` — цели `portrait_choice`.
* Дубликатов лейблов нет.

## 5. Конец главы

* Основная линия: последний сюжетный файл `script-ch2_6.rpy` заканчивается
  `jump ch3` (строки 238, 250) — переход в следующую главу, не обрыв.
* Дополнительные/датовые ветки (`script-ch2_7.rpy`, `script-ch2_8.rpy`,
  `4b/4c/5b`) заканчиваются корректным `return` — они вызываются через
  `renpy.call()` (`portrait_choice`/`sprite_choice`,
  `game/scripts/features/portrait_choises.rpy:201,222`), что подтверждено.

## 6. Результат

**Подтверждённых ошибок не найдено.** Правки в `.rpy` не вносились
(принцип «существующее не переписывается без нужды», ноль правок — допустимый
итог).

Проверки после аудита:
* `python tools/check_renpy_syntax.py --chapter 2` → `OK • синтаксис без ошибок`
  (`reports/check_renpy_syntax.md`).
* `python tools/check_project.py` → `errors=0 warnings=302 info=12`, `RESULT: OK`
  (`reports/check_project.md`).
