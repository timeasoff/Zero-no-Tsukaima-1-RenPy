# QA: сверка update_sympathy порта с sympathy_canon.csv

Канон (`project_chapter`, `char_key`, `value`) — из `references/sympathy_canon.csv`; порт — из всех `game/chapters/**/*.rpy`. Сравнение по aggregate count на главу/персонажа/значение (точные scene-номера в EN-скриптах не сохраняются).

| Глава | Персонаж | Значение | Канон | Порт | Статус |
|---|---|---|---|---|---|
| 1 | haruna | -10 | 3 | 3 | OK |
| 1 | haruna | +10 | 3 | 3 | OK |
| 1 | haruna | +20 | 2 | 2 | OK |
| 1 | kirche | -10 | 3 | 3 | OK |
| 1 | kirche | +10 | 4 | 4 | OK |
| 1 | kirche | +20 | 2 | 2 | OK |
| 1 | louise | -10 | 6 | 6 | OK |
| 1 | louise | +10 | 8 | 8 | OK |
| 1 | louise | +20 | 2 | 2 | OK |
| 1 | siesta | -10 | 5 | 5 | OK |
| 1 | siesta | +10 | 7 | 7 | OK |
| 1 | siesta | +20 | 2 | 2 | OK |
| 1 | tabitha | -15 | 2 | 2 | OK |
| 1 | tabitha | +15 | 3 | 3 | OK |
| 1 | tabitha | +30 | 2 | 2 | OK |
| 2 | haruna | -10 | 4 | 4 | OK |
| 2 | haruna | +10 | 5 | 5 | OK |
| 2 | haruna | +20 | 3 | 3 | OK |
| 2 | kirche | -10 | 3 | 3 | OK |
| 2 | kirche | +10 | 4 | 4 | OK |
| 2 | kirche | +20 | 3 | 3 | OK |
| 2 | louise | -10 | 9 | 9 | OK |
| 2 | louise | +10 | 9 | 9 | OK |
| 2 | louise | +20 | 2 | 2 | OK |
| 2 | siesta | -10 | 5 | 5 | OK |
| 2 | siesta | +10 | 3 | 3 | OK |
| 2 | siesta | +20 | 2 | 2 | OK |
| 2 | tabitha | -15 | 3 | 3 | OK |
| 2 | tabitha | +15 | 3 | 3 | OK |
| 2 | tabitha | +30 | 3 | 3 | OK |
| 3 | haruna | -10 | 7 | 7 | OK |
| 3 | haruna | +10 | 5 | 5 | OK |
| 3 | haruna | +20 | 3 | 3 | OK |
| 3 | kirche | -10 | 2 | 2 | OK |
| 3 | kirche | +10 | 5 | 5 | OK |
| 3 | kirche | +20 | 2 | 2 | OK |
| 3 | louise | -20 | 1 | 1 | OK |
| 3 | louise | -10 | 13 | 13 | OK |
| 3 | louise | +10 | 4 | 4 | OK |
| 3 | louise | +20 | 2 | 2 | OK |
| 3 | siesta | -10 | 8 | 8 | OK |
| 3 | siesta | +10 | 4 | 4 | OK |
| 3 | siesta | +20 | 2 | 2 | OK |
| 3 | tabitha | -15 | 3 | 3 | OK |
| 3 | tabitha | +15 | 2 | 2 | OK |
| 3 | tabitha | +30 | 2 | 2 | OK |
| 4 | haruna | -10 | 6 | 6 | OK |
| 4 | haruna | +10 | 4 | 4 | OK |
| 4 | haruna | +20 | 3 | 3 | OK |
| 4 | henrietta | -30 | 2 | 2 | OK |
| 4 | henrietta | +30 | 2 | 2 | OK |
| 4 | henrietta | +50 | 1 | 1 | OK |
| 4 | kirche | -10 | 2 | 2 | OK |
| 4 | kirche | +20 | 1 | 1 | OK |
| 4 | louise | -10 | 10 | 10 | OK |
| 4 | louise | +10 | 4 | 4 | OK |
| 4 | louise | +20 | 4 | 4 | OK |
| 4 | siesta | -10 | 3 | 3 | OK |
| 4 | siesta | +10 | 4 | 4 | OK |
| 4 | siesta | +20 | 3 | 3 | OK |
| 4 | tabitha | -15 | 2 | 2 | OK |
| 4 | tabitha | +15 | 1 | 1 | OK |
| 4 | tabitha | +30 | 1 | 1 | OK |
| 5 | haruna | -10 | 4 | 4 | OK |
| 5 | haruna | +10 | 2 | 2 | OK |
| 5 | henrietta | +30 | 3 | 3 | OK |
| 5 | henrietta | +50 | 1 | 1 | OK |
| 5 | kirche | -10 | 4 | 4 | OK |
| 5 | kirche | +10 | 5 | 5 | OK |
| 5 | kirche | +20 | 2 | 2 | OK |
| 5 | louise | -10 | 7 | 7 | OK |
| 5 | louise | +10 | 1 | 1 | OK |
| 5 | siesta | -10 | 2 | 2 | OK |
| 5 | siesta | +20 | 2 | 2 | OK |
| 5 | tabitha | -15 | 1 | 1 | OK |
| 5 | tabitha | +15 | 3 | 3 | OK |
| 5 | tabitha | +30 | 2 | 2 | OK |

Итого расхождений: 0 из 77 комбинаций.

## Все вызовы в порте

| Глава | value | char_key | Файл:строка |
|---|---|---|---|
| 1 | +10 | louise | 1/script-ch1_1.rpy:143 |
| 1 | -10 | louise | 1/script-ch1_1.rpy:163 |
| 1 | +10 | louise | 1/script-ch1_1.rpy:393 |
| 1 | -10 | louise | 1/script-ch1_1.rpy:423 |
| 1 | -10 | louise | 1/script-ch1_1.rpy:595 |
| 1 | +10 | louise | 1/script-ch1_1.rpy:659 |
| 1 | +20 | louise | 1/script-ch1_10.rpy:51 |
| 1 | +10 | louise | 1/script-ch1_10.rpy:101 |
| 1 | -10 | louise | 1/script-ch1_10.rpy:125 |
| 1 | +20 | siesta | 1/script-ch1_10.rpy:192 |
| 1 | +10 | siesta | 1/script-ch1_10.rpy:247 |
| 1 | -10 | siesta | 1/script-ch1_10.rpy:308 |
| 1 | +30 | tabitha | 1/script-ch1_10.rpy:349 |
| 1 | +15 | tabitha | 1/script-ch1_10.rpy:491 |
| 1 | -15 | tabitha | 1/script-ch1_10.rpy:520 |
| 1 | +20 | kirche | 1/script-ch1_10.rpy:583 |
| 1 | +10 | kirche | 1/script-ch1_10.rpy:735 |
| 1 | -10 | kirche | 1/script-ch1_10.rpy:762 |
| 1 | +20 | haruna | 1/script-ch1_10.rpy:843 |
| 1 | -10 | haruna | 1/script-ch1_10.rpy:890 |
| 1 | +10 | haruna | 1/script-ch1_10.rpy:911 |
| 1 | +10 | louise | 1/script-ch1_2.rpy:95 |
| 1 | +10 | siesta | 1/script-ch1_2.rpy:137 |
| 1 | +20 | siesta | 1/script-ch1_3.rpy:51 |
| 1 | +10 | siesta | 1/script-ch1_3.rpy:98 |
| 1 | -10 | siesta | 1/script-ch1_3.rpy:126 |
| 1 | +20 | louise | 1/script-ch1_3.rpy:185 |
| 1 | -10 | louise | 1/script-ch1_3.rpy:264 |
| 1 | +10 | louise | 1/script-ch1_3.rpy:306 |
| 1 | +10 | siesta | 1/script-ch1_5.rpy:136 |
| 1 | -10 | siesta | 1/script-ch1_5.rpy:211 |
| 1 | +15 | tabitha | 1/script-ch1_6.rpy:76 |
| 1 | +10 | siesta | 1/script-ch1_6.rpy:96 |
| 1 | +10 | louise | 1/script-ch1_6.rpy:142 |
| 1 | +10 | kirche | 1/script-ch1_6.rpy:179 |
| 1 | -10 | haruna | 1/script-ch1_6.rpy:444 |
| 1 | -10 | siesta | 1/script-ch1_6.rpy:450 |
| 1 | -10 | kirche | 1/script-ch1_6.rpy:456 |
| 1 | +10 | haruna | 1/script-ch1_6.rpy:478 |
| 1 | +10 | siesta | 1/script-ch1_6.rpy:482 |
| 1 | +10 | kirche | 1/script-ch1_6.rpy:486 |
| 1 | -10 | siesta | 1/script-ch1_7.rpy:169 |
| 1 | +10 | siesta | 1/script-ch1_7.rpy:270 |
| 1 | +30 | tabitha | 1/script-ch1_8.rpy:139 |
| 1 | -15 | tabitha | 1/script-ch1_8.rpy:211 |
| 1 | +15 | tabitha | 1/script-ch1_8.rpy:253 |
| 1 | +20 | kirche | 1/script-ch1_8.rpy:324 |
| 1 | +10 | kirche | 1/script-ch1_8.rpy:406 |
| 1 | -10 | kirche | 1/script-ch1_8.rpy:453 |
| 1 | +20 | haruna | 1/script-ch1_8.rpy:500 |
| 1 | -10 | haruna | 1/script-ch1_8.rpy:659 |
| 1 | +10 | haruna | 1/script-ch1_8.rpy:695 |
| 1 | +10 | louise | 1/script-ch1_9.rpy:98 |
| 1 | -10 | louise | 1/script-ch1_9.rpy:109 |
| 2 | +10 | louise | 2/script-ch2_1.rpy:133 |
| 2 | -10 | louise | 2/script-ch2_1.rpy:182 |
| 2 | -10 | louise | 2/script-ch2_1.rpy:410 |
| 2 | -10 | louise | 2/script-ch2_2.rpy:47 |
| 2 | +10 | louise | 2/script-ch2_2.rpy:70 |
| 2 | -10 | siesta | 2/script-ch2_2.rpy:285 |
| 2 | +10 | haruna | 2/script-ch2_2.rpy:293 |
| 2 | -10 | louise | 2/script-ch2_2.rpy:446 |
| 2 | +10 | louise | 2/script-ch2_2.rpy:521 |
| 2 | +10 | louise | 2/script-ch2_3.rpy:105 |
| 2 | +10 | kirche | 2/script-ch2_3.rpy:150 |
| 2 | +10 | louise | 2/script-ch2_3.rpy:457 |
| 2 | +10 | kirche | 2/script-ch2_3.rpy:486 |
| 2 | -10 | louise | 2/script-ch2_3.rpy:520 |
| 2 | +10 | louise | 2/script-ch2_4.rpy:238 |
| 2 | -10 | siesta | 2/script-ch2_4.rpy:262 |
| 2 | +10 | haruna | 2/script-ch2_4.rpy:280 |
| 2 | -10 | louise | 2/script-ch2_4.rpy:288 |
| 2 | +10 | louise | 2/script-ch2_4.rpy:510 |
| 2 | -10 | louise | 2/script-ch2_4.rpy:539 |
| 2 | +20 | louise | 2/script-ch2_4b.rpy:20 |
| 2 | +10 | louise | 2/script-ch2_4b.rpy:79 |
| 2 | -10 | louise | 2/script-ch2_4b.rpy:106 |
| 2 | +20 | siesta | 2/script-ch2_4b.rpy:188 |
| 2 | +10 | siesta | 2/script-ch2_4b.rpy:317 |
| 2 | -10 | siesta | 2/script-ch2_4b.rpy:331 |
| 2 | +20 | kirche | 2/script-ch2_4c.rpy:31 |
| 2 | +10 | kirche | 2/script-ch2_4c.rpy:101 |
| 2 | -10 | kirche | 2/script-ch2_4c.rpy:121 |
| 2 | +30 | tabitha | 2/script-ch2_4c.rpy:178 |
| 2 | +15 | tabitha | 2/script-ch2_4c.rpy:219 |
| 2 | -15 | tabitha | 2/script-ch2_4c.rpy:284 |
| 2 | +20 | haruna | 2/script-ch2_4c.rpy:365 |
| 2 | +10 | haruna | 2/script-ch2_4c.rpy:410 |
| 2 | -10 | haruna | 2/script-ch2_4c.rpy:461 |
| 2 | -10 | haruna | 2/script-ch2_5.rpy:77 |
| 2 | +10 | haruna | 2/script-ch2_5.rpy:102 |
| 2 | +20 | haruna | 2/script-ch2_5b.rpy:15 |
| 2 | -10 | haruna | 2/script-ch2_5b.rpy:55 |
| 2 | +20 | kirche | 2/script-ch2_5b.rpy:165 |
| 2 | -10 | kirche | 2/script-ch2_5b.rpy:266 |
| 2 | +30 | tabitha | 2/script-ch2_5b.rpy:362 |
| 2 | +15 | tabitha | 2/script-ch2_5b.rpy:434 |
| 2 | -15 | tabitha | 2/script-ch2_5b.rpy:485 |
| 2 | +10 | siesta | 2/script-ch2_6.rpy:102 |
| 2 | -10 | siesta | 2/script-ch2_6.rpy:117 |
| 2 | +20 | louise | 2/script-ch2_6.rpy:256 |
| 2 | -10 | louise | 2/script-ch2_6.rpy:335 |
| 2 | +10 | louise | 2/script-ch2_6.rpy:363 |
| 2 | +20 | siesta | 2/script-ch2_7.rpy:30 |
| 2 | -10 | siesta | 2/script-ch2_7.rpy:74 |
| 2 | +10 | siesta | 2/script-ch2_7.rpy:97 |
| 2 | +30 | tabitha | 2/script-ch2_7.rpy:224 |
| 2 | +15 | tabitha | 2/script-ch2_7.rpy:377 |
| 2 | -15 | tabitha | 2/script-ch2_8.rpy:17 |
| 2 | +20 | kirche | 2/script-ch2_8.rpy:97 |
| 2 | -10 | kirche | 2/script-ch2_8.rpy:128 |
| 2 | +10 | kirche | 2/script-ch2_8.rpy:165 |
| 2 | +20 | haruna | 2/script-ch2_8.rpy:247 |
| 2 | +10 | haruna | 2/script-ch2_8.rpy:299 |
| 2 | -10 | haruna | 2/script-ch2_8.rpy:321 |
| 3 | -10 | louise | 3/script-ch3_1.rpy:158 |
| 3 | -10 | siesta | 3/script-ch3_1.rpy:164 |
| 3 | -10 | haruna | 3/script-ch3_1.rpy:178 |
| 3 | +10 | louise | 3/script-ch3_2.rpy:133 |
| 3 | -10 | louise | 3/script-ch3_2.rpy:160 |
| 3 | -20 | louise | 3/script-ch3_2.rpy:182 |
| 3 | +10 | louise | 3/script-ch3_2.rpy:399 |
| 3 | -10 | louise | 3/script-ch3_2.rpy:462 |
| 3 | +20 | louise | 3/script-ch3_3.rpy:34 |
| 3 | -10 | louise | 3/script-ch3_3.rpy:79 |
| 3 | +20 | siesta | 3/script-ch3_3.rpy:191 |
| 3 | -10 | siesta | 3/script-ch3_3.rpy:238 |
| 3 | +10 | siesta | 3/script-ch3_3.rpy:261 |
| 3 | +20 | kirche | 3/script-ch3_3.rpy:349 |
| 3 | +10 | kirche | 3/script-ch3_3.rpy:449 |
| 3 | -10 | kirche | 3/script-ch3_3.rpy:534 |
| 3 | +30 | tabitha | 3/script-ch3_3.rpy:607 |
| 3 | +15 | tabitha | 3/script-ch3_3.rpy:653 |
| 3 | -15 | tabitha | 3/script-ch3_3.rpy:673 |
| 3 | +20 | haruna | 3/script-ch3_3.rpy:750 |
| 3 | +10 | haruna | 3/script-ch3_3.rpy:856 |
| 3 | -10 | haruna | 3/script-ch3_3.rpy:896 |
| 3 | +10 | haruna | 3/script-ch3_4.rpy:197 |
| 3 | +10 | siesta | 3/script-ch3_4.rpy:243 |
| 3 | -10 | louise | 3/script-ch3_5.rpy:35 |
| 3 | -10 | siesta | 3/script-ch3_5.rpy:46 |
| 3 | -10 | siesta | 3/script-ch3_5.rpy:74 |
| 3 | -10 | louise | 3/script-ch3_5.rpy:256 |
| 3 | +10 | louise | 3/script-ch3_5.rpy:281 |
| 3 | +20 | haruna | 3/script-ch3_5.rpy:520 |
| 3 | -10 | haruna | 3/script-ch3_5.rpy:594 |
| 3 | +10 | kirche | 3/script-ch3_6.rpy:151 |
| 3 | -10 | louise | 3/script-ch3_6.rpy:284 |
| 3 | +10 | kirche | 3/script-ch3_6.rpy:307 |
| 3 | -10 | louise | 3/script-ch3_6.rpy:315 |
| 3 | -10 | siesta | 3/script-ch3_6.rpy:322 |
| 3 | -10 | haruna | 3/script-ch3_6.rpy:328 |
| 3 | +10 | kirche | 3/script-ch3_6.rpy:355 |
| 3 | -10 | louise | 3/script-ch3_7.rpy:70 |
| 3 | -10 | siesta | 3/script-ch3_7.rpy:86 |
| 3 | +10 | siesta | 3/script-ch3_7.rpy:112 |
| 3 | -10 | louise | 3/script-ch3_7.rpy:126 |
| 3 | -10 | siesta | 3/script-ch3_7.rpy:165 |
| 3 | -10 | haruna | 3/script-ch3_7.rpy:393 |
| 3 | +10 | haruna | 3/script-ch3_7.rpy:423 |
| 3 | +10 | haruna | 3/script-ch3_7.rpy:576 |
| 3 | -10 | haruna | 3/script-ch3_7.rpy:607 |
| 3 | -10 | louise | 3/script-ch3_8.rpy:155 |
| 3 | -10 | louise | 3/script-ch3_8.rpy:184 |
| 3 | -15 | tabitha | 3/script-ch3_8.rpy:199 |
| 3 | +20 | louise | 3/script-ch3_8.rpy:452 |
| 3 | +10 | louise | 3/script-ch3_8.rpy:573 |
| 3 | -10 | louise | 3/script-ch3_8.rpy:596 |
| 3 | +20 | siesta | 3/script-ch3_9.rpy:36 |
| 3 | +10 | siesta | 3/script-ch3_9.rpy:125 |
| 3 | -10 | siesta | 3/script-ch3_9.rpy:141 |
| 3 | +30 | tabitha | 3/script-ch3_9.rpy:231 |
| 3 | -15 | tabitha | 3/script-ch3_9.rpy:302 |
| 3 | +15 | tabitha | 3/script-ch3_9.rpy:327 |
| 3 | +20 | kirche | 3/script-ch3_9.rpy:394 |
| 3 | -10 | kirche | 3/script-ch3_9.rpy:444 |
| 3 | +10 | kirche | 3/script-ch3_9.rpy:482 |
| 3 | +20 | haruna | 3/script-ch3_9.rpy:603 |
| 3 | -10 | haruna | 3/script-ch3_9.rpy:661 |
| 3 | +10 | haruna | 3/script-ch3_9.rpy:690 |
| 4 | +10 | louise | 4/script-ch4_1.rpy:349 |
| 4 | -10 | haruna | 4/script-ch4_1.rpy:391 |
| 4 | -10 | louise | 4/script-ch4_1.rpy:400 |
| 4 | +20 | louise | 4/script-ch4_2.rpy:336 |
| 4 | +20 | louise | 4/script-ch4_2.rpy:387 |
| 4 | -10 | louise | 4/script-ch4_2.rpy:403 |
| 4 | -10 | louise | 4/script-ch4_2.rpy:452 |
| 4 | +10 | louise | 4/script-ch4_2.rpy:689 |
| 4 | -10 | haruna | 4/script-ch4_2.rpy:699 |
| 4 | +10 | haruna | 4/script-ch4_2.rpy:720 |
| 4 | -10 | louise | 4/script-ch4_2.rpy:729 |
| 4 | -10 | louise | 4/script-ch4_2.rpy:760 |
| 4 | +20 | siesta | 4/script-ch4_2b.rpy:42 |
| 4 | -10 | siesta | 4/script-ch4_2b.rpy:101 |
| 4 | +10 | siesta | 4/script-ch4_2b.rpy:137 |
| 4 | +20 | kirche | 4/script-ch4_2b.rpy:221 |
| 4 | -10 | kirche | 4/script-ch4_2b.rpy:313 |
| 4 | -10 | kirche | 4/script-ch4_2b.rpy:340 |
| 4 | +30 | tabitha | 4/script-ch4_2b.rpy:405 |
| 4 | +15 | tabitha | 4/script-ch4_2b.rpy:460 |
| 4 | -15 | tabitha | 4/script-ch4_2b.rpy:490 |
| 4 | -15 | tabitha | 4/script-ch4_2b.rpy:523 |
| 4 | +20 | haruna | 4/script-ch4_2b.rpy:626 |
| 4 | +10 | haruna | 4/script-ch4_2b.rpy:694 |
| 4 | -10 | haruna | 4/script-ch4_2b.rpy:762 |
| 4 | -10 | louise | 4/script-ch4_3.rpy:282 |
| 4 | +10 | siesta | 4/script-ch4_3.rpy:307 |
| 4 | -10 | louise | 4/script-ch4_3.rpy:383 |
| 4 | -10 | haruna | 4/script-ch4_3.rpy:527 |
| 4 | +10 | haruna | 4/script-ch4_4.rpy:185 |
| 4 | -10 | louise | 4/script-ch4_4.rpy:240 |
| 4 | -10 | haruna | 4/script-ch4_4.rpy:270 |
| 4 | +20 | haruna | 4/script-ch4_4.rpy:373 |
| 4 | +20 | louise | 4/script-ch4_4.rpy:680 |
| 4 | +20 | siesta | 4/script-ch4_4.rpy:903 |
| 4 | +10 | siesta | 4/script-ch4_4.rpy:1020 |
| 4 | -10 | siesta | 4/script-ch4_4.rpy:1051 |
| 4 | +10 | louise | 4/script-ch4_5.rpy:459 |
| 4 | +30 | henrietta | 4/script-ch4_5.rpy:468 |
| 4 | -30 | henrietta | 4/script-ch4_5.rpy:486 |
| 4 | -10 | louise | 4/script-ch4_5.rpy:507 |
| 4 | +20 | louise | 4/script-ch4_6.rpy:719 |
| 4 | +10 | louise | 4/script-ch4_6.rpy:786 |
| 4 | -10 | louise | 4/script-ch4_6.rpy:832 |
| 4 | +20 | siesta | 4/script-ch4_6.rpy:932 |
| 4 | +10 | siesta | 4/script-ch4_6.rpy:1089 |
| 4 | -10 | siesta | 4/script-ch4_6.rpy:1120 |
| 4 | +20 | haruna | 4/script-ch4_6.rpy:1215 |
| 4 | +10 | haruna | 4/script-ch4_6.rpy:1370 |
| 4 | -10 | haruna | 4/script-ch4_6.rpy:1405 |
| 4 | +50 | henrietta | 4/script-ch4_6.rpy:1527 |
| 4 | +30 | henrietta | 4/script-ch4_6.rpy:1699 |
| 4 | -30 | henrietta | 4/script-ch4_6.rpy:1773 |
| 5 | -10 | louise | 5/script-ch5_1.rpy:193 |
| 5 | -10 | louise | 5/script-ch5_1.rpy:244 |
| 5 | -10 | haruna | 5/script-ch5_1.rpy:941 |
| 5 | +10 | haruna | 5/script-ch5_2.rpy:206 |
| 5 | -10 | haruna | 5/script-ch5_2.rpy:245 |
| 5 | +10 | kirche | 5/script-ch5_2.rpy:423 |
| 5 | -10 | haruna | 5/script-ch5_2.rpy:478 |
| 5 | -10 | siesta | 5/script-ch5_3.rpy:182 |
| 5 | -10 | louise | 5/script-ch5_3.rpy:212 |
| 5 | -10 | kirche | 5/script-ch5_3.rpy:259 |
| 5 | +30 | henrietta | 5/script-ch5_3.rpy:659 |
| 5 | +30 | henrietta | 5/script-ch5_3.rpy:689 |
| 5 | +15 | tabitha | 5/script-ch5_3.rpy:857 |
| 5 | +20 | siesta | 5/script-ch5_4.rpy:145 |
| 5 | +30 | tabitha | 5/script-ch5_4.rpy:353 |
| 5 | +15 | tabitha | 5/script-ch5_4.rpy:397 |
| 5 | -15 | tabitha | 5/script-ch5_4.rpy:427 |
| 5 | +50 | henrietta | 5/script-ch5_4.rpy:567 |
| 5 | -10 | louise | 5/script-ch5_4.rpy:659 |
| 5 | +10 | haruna | 5/script-ch5_4.rpy:735 |
| 5 | +20 | kirche | 5/script-ch5_4.rpy:816 |
| 5 | +10 | kirche | 5/script-ch5_4.rpy:899 |
| 5 | -10 | kirche | 5/script-ch5_4.rpy:928 |
| 5 | -10 | louise | 5/script-ch5_5.rpy:296 |
| 5 | -10 | siesta | 5/script-ch5_5.rpy:305 |
| 5 | +10 | kirche | 5/script-ch5_5.rpy:538 |
| 5 | -10 | louise | 5/script-ch5_5.rpy:553 |
| 5 | +10 | kirche | 5/script-ch5_5.rpy:752 |
| 5 | -10 | kirche | 5/script-ch5_5.rpy:777 |
| 5 | +20 | kirche | 5/script-ch5_6.rpy:104 |
| 5 | +10 | kirche | 5/script-ch5_6.rpy:210 |
| 5 | -10 | kirche | 5/script-ch5_6.rpy:235 |
| 5 | -10 | haruna | 5/script-ch5_6.rpy:243 |
| 5 | +10 | louise | 5/script-ch5_6.rpy:364 |
| 5 | -10 | louise | 5/script-ch5_6.rpy:468 |
| 5 | +20 | siesta | 5/script-ch5_6.rpy:582 |
| 5 | +15 | tabitha | 5/script-ch5_6.rpy:1026 |
| 5 | +30 | henrietta | 5/script-ch5_6.rpy:1027 |
| 5 | +30 | tabitha | 5/script-ch5_6.rpy:1075 |
