# QA: сверка условий потока порта с references/routes.md §2

Скан всех `if/elif` в `game/**/*.rpy` (кроме `*.rpyc`). Реестр `routes.md` §2: 49 условий (7 × `zero_tundele >= 211`, 16 × `zero_route`, 23 × guard `*_visited`, 5 × UI/HUD).

Найдено `if/elif`: **370**; по группам:

| Группа | Найдено | Канон (routes.md §2) |
|---|---|---|
| tundele>=211 | 7 | 7 |
| zero_route | 16 | 16 |
| visited-guard | 23 | 23 |
| ui/hud | 3 | 5 |
| sympathy | 3 | не в реестре |
| local-choice-result | 13 | не в реестре |
| other | 305 | не в реестре |

## Точки `zero_tundele >= 211`

| Файл:строка | Условие |
|---|---|
| chapters/1/script-ch1_10.rpy:18 | `zero_tundele >= 211` |
| chapters/2/script-ch2_6.rpy:228 | `zero_tundele >= 211` |
| chapters/3/script-ch3_8.rpy:415 | `zero_tundele >= 211` |
| chapters/4/script-ch4_6.rpy:665 | `zero_tundele >= 211` |
| chapters/5/script-ch5_10.rpy:56 | `zero_tundele >= 211` |
| chapters/6/script-ch6_3.rpy:18 | `zero_tundele >= 211` |
| chapters/7/script-ch7_3.rpy:437 | `zero_tundele >= 211` |

## Точки `zero_route`

| Файл:строка | Условие |
|---|---|
| chapters/5/script-ch5_10.rpy:66 | `zero_route == 1` |
| chapters/5/script-ch5_10.rpy:68 | `zero_route == 2` |
| chapters/5/script-ch5_10.rpy:70 | `zero_route == 3` |
| chapters/5/script-ch5_10.rpy:72 | `zero_route == 4` |
| chapters/5/script-ch5_10.rpy:74 | `zero_route == 5` |
| chapters/5/script-ch5_11.rpy:363 | `zero_route == 1` |
| chapters/5/script-ch5_11.rpy:365 | `zero_route == 2` |
| chapters/5/script-ch5_11.rpy:367 | `zero_route == 3` |
| chapters/5/script-ch5_11.rpy:369 | `zero_route == 4` |
| chapters/5/script-ch5_11.rpy:371 | `zero_route == 5` |
| chapters/5/script-ch5_7.rpy:64 | `zero_route == 1` |
| chapters/5/script-ch5_7.rpy:66 | `zero_route == 2` |
| chapters/5/script-ch5_7.rpy:68 | `zero_route == 3` |
| chapters/5/script-ch5_7.rpy:70 | `zero_route == 4` |
| chapters/5/script-ch5_7.rpy:72 | `zero_route == 5` |
| chapters/5/script-ch5_9.rpy:5 | `zero_route == 5` |

Вывод: 7 гейтов тундэре-метра и 16 диспетчерских условий совпадают с реестром (включая `ch6_3.rpy`, `ch7_3.rpy` — точки в главах 6 и 7, обе портированы).
