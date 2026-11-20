# Точки входа в сцены с недостающими id(K)

**Как открыть консоль:** в лаунчере Ren'Py включите `Developer Mode` для проекта
(или раскомментируйте `define config.developer = True` в `game/options.rpy`
в временной сборке — в git правку не коммитить). Затем во время игры нажмите
`Shift+O` (или `~`) и введите:
```
jump <лейбл>
```
Либо через Python-консоль: `renpy.jump("<лейбл>")`.

Пример: чтобы увидеть id 41, введите `jump ch12_1_scene_510`; id 54 —
`jump ch26_2_scene_951`; id 787 (спрайт) — `jump ch8`.

Для каждого id приведена первая точка: файл:строка и лейбл, с которого начинается сцена.
Если id используется в нескольких сценах — перечислены все уникальные лейблы (до 5).

## BG (19 id)

| id | jump | File:line | Все лейблы (до 5) |
|---|---|---|---|
| 41 | `jump ch12_1_scene_510` | game/chapters/12/script-ch12_1.rpy:30 | `ch12_1_scene_510`, `ch12_1_scene_511`, `ch12_1_scene_512`, `ch12_1_scene_513`, `ch12_1_scene_514` |
| 43 | `jump ch11_4_scene_505` | game/chapters/11/script-ch11_4.rpy:368 | `ch11_4_scene_505`, `ch11_4_scene_506`, `ch11_4_scene_507`, `ch11_4_scene_508`, `ch11_4_scene_509` |
| 54 | `jump ch26_2_scene_951` | game/chapters/26/script-ch26_2.rpy:686 | `ch26_2_scene_951`, `ch26_2_scene_952`, `ch26_2_scene_953`, `ch26_2_scene_954`, `ch26_3_scene_955` |
| 35 | `jump ch12_1_scene_517` | game/chapters/12/script-ch12_1.rpy:447 | `ch12_1_scene_517`, `ch12_4_scene_544`, `ch12_4_scene_545`, `ch12_4_scene_546`, `ch12_4_scene_547` |
| 50 | `jump ch12_1_scene_518` | game/chapters/12/script-ch12_1.rpy:685 | `ch12_1_scene_518`, `ch12_1_scene_519`, `ch12_1_scene_520`, `ch12_1_scene_521`, `ch12_1_scene_522` |
| 62 | `jump ch12_1_scene_516` | game/chapters/12/script-ch12_1.rpy:316 | `ch12_1_scene_516`, `ch12_2_scene_533`, `ch12_4_scene_548`, `ch15_2_scene_634`, `ch15_4_scene_654` |
| 71 | `jump ch12_2_scene_533` | game/chapters/12/script-ch12_2.rpy:772 | `ch12_2_scene_533`, `ch12_3_scene_537`, `ch12_3_scene_538`, `ch15_4_scene_654`, `ch15_4_scene_655` |
| 70 | `jump ch17_2_scene_690` | game/chapters/17/script-ch17_2.rpy:348 | `ch17_2_scene_690`, `ch17_2_scene_691`, `ch17_2_scene_692`, `ch17_2_scene_693`, `ch17_2_scene_694` |
| 64 | `jump ch13_2_scene_1469` | game/chapters/13/script-ch13_2.rpy:11 | `ch13_2_scene_1469`, `ch14_2_scene_1485`, `ch14_2_scene_1488`, `ch14_3_scene_608`, `ch4_6` |
| 52 | `jump ch13_3_scene_573` | game/chapters/13/script-ch13_3.rpy:291 | `ch13_3_scene_573`, `ch5_2`, `ch7_2`, `ch7_3` |
| 42 | `jump ch26_2_scene_951` | game/chapters/26/script-ch26_2.rpy:521 | `ch26_2_scene_951`, `ch8`, `ch8_2` |
| 53 | `jump ch5_11_date_haruna` | game/chapters/5/script-ch5_11.rpy:150 | `ch5_11_date_haruna`, `ch5_11_date_haruna_1128`, `ch5_5`, `ch5_7`, `ch5_7_r1_louise` |
| 36 | `jump ch4_5` | game/chapters/4/script-ch4_5.rpy:86 | `ch4_5` |
| 123 | `jump ch4_2_231` | game/chapters/4/script-ch4_2.rpy:638 | `ch4_2_231`, `ch4_3`, `ch4_3_245`, `ch4_4` |
| 57 | `jump ch5_10` | game/chapters/5/script-ch5_10.rpy:7 | `ch5_10`, `ch5_11_date_henrietta` |
| 37 | `jump ch4_6` | game/chapters/4/script-ch4_6.rpy:355 | `ch4_6` |
| 51 | `jump ch26_2_scene_951` | game/chapters/26/script-ch26_2.rpy:677 | `ch26_2_scene_951` |
| 55 | `jump ch5_6` | game/chapters/5/script-ch5_6.rpy:1113 | `ch5_6` |
| 63 | `jump ch4_5` | game/chapters/4/script-ch4_5.rpy:39 | `ch4_5` |

## CG (134 id)

| id | jump | File:line | Все лейблы (до 5) |
|---|---|---|---|
| 190 | `jump sp91_scene_1711` | game/chapters/extra/sp91.rpy:545 | `sp91_scene_1711`, `sp91_scene_1712`, `sp91_scene_1713`, `sp91_scene_1813`, `sp91_scene_1814` |
| 182 | `jump sp91_scene_1702` | game/chapters/extra/sp91.rpy:67 | `sp91_scene_1702`, `sp91_scene_1703`, `sp91_scene_1704`, `sp91_scene_1741`, `sp91_scene_1742` |
| 165 | `jump sp90_scene_1539` | game/chapters/extra/sp90.rpy:351 | `sp90_scene_1539`, `sp90_scene_1540`, `sp90_scene_1580`, `sp90_scene_1582`, `sp90_scene_1585` |
| 161 | `jump sp90_scene_1535` | game/chapters/extra/sp90.rpy:38 | `sp90_scene_1535`, `sp90_scene_1536`, `sp90_scene_1537`, `sp90_scene_1553`, `sp90_scene_1554` |
| 176 | `jump sp90_scene_1550` | game/chapters/extra/sp90.rpy:1082 | `sp90_scene_1550`, `sp90_scene_1551`, `sp90_scene_1552`, `sp90_scene_1673`, `sp90_scene_1674` |
| 178 | `jump sp90_scene_1673` | game/chapters/extra/sp90.rpy:6289 | `sp90_scene_1673`, `sp90_scene_1674`, `sp90_scene_1675`, `sp90_scene_1676`, `sp90_scene_1677` |
| 168 | `jump sp90_scene_1543` | game/chapters/extra/sp90.rpy:526 | `sp90_scene_1543`, `sp90_scene_1604`, `sp90_scene_1605`, `sp90_scene_1606`, `sp90_scene_1607` |
| 191 | `jump sp91_scene_1711` | game/chapters/extra/sp91.rpy:572 | `sp91_scene_1711`, `sp91_scene_1712`, `sp91_scene_1814`, `sp91_scene_1816`, `sp91_scene_1817` |
| 188 | `jump sp91_scene_1793` | game/chapters/extra/sp91.rpy:3537 | `sp91_scene_1793`, `sp91_scene_1795`, `sp91_scene_1796`, `sp91_scene_1797`, `sp91_scene_1800` |
| 169 | `jump sp90_scene_1604` | game/chapters/extra/sp90.rpy:3555 | `sp90_scene_1604`, `sp90_scene_1608`, `sp90_scene_1612`, `sp90_scene_1613`, `sp90_scene_1614` |
| 187 | `jump sp91_scene_1793` | game/chapters/extra/sp91.rpy:3527 | `sp91_scene_1793`, `sp91_scene_1794`, `sp91_scene_1795`, `sp91_scene_1796`, `sp91_scene_1797` |
| 192 | `jump sp91_scene_1813` | game/chapters/extra/sp91.rpy:4474 | `sp91_scene_1813`, `sp91_scene_1814`, `sp91_scene_1817`, `sp91_scene_1819`, `sp91_scene_1820` |
| 185 | `jump sp91_scene_1772` | game/chapters/extra/sp91.rpy:2686 | `sp91_scene_1772`, `sp91_scene_1773`, `sp91_scene_1774`, `sp91_scene_1775`, `sp91_scene_1776` |
| 174 | `jump sp90_scene_1548` | game/chapters/extra/sp90.rpy:846 | `sp90_scene_1548`, `sp90_scene_1549`, `sp90_scene_1657`, `sp90_scene_1658`, `sp90_scene_1659` |
| 177 | `jump sp90_scene_1552` | game/chapters/extra/sp90.rpy:1192 | `sp90_scene_1552`, `sp90_scene_1686`, `sp90_scene_1689`, `sp90_scene_1690`, `sp90_scene_1691` |
| 163 | `jump sp90_scene_1556` | game/chapters/extra/sp90.rpy:1420 | `sp90_scene_1556`, `sp90_scene_1557`, `sp90_scene_1558`, `sp90_scene_1559`, `sp90_scene_1564` |
| 193 | `jump sp91_scene_1840` | game/chapters/extra/sp91.rpy:5648 | `sp91_scene_1840`, `sp91_scene_1841`, `sp91_scene_1842`, `sp91_scene_1843`, `sp91_scene_1848` |
| 167 | `jump sp90_scene_1580` | game/chapters/extra/sp90.rpy:2536 | `sp90_scene_1580`, `sp90_scene_1581`, `sp90_scene_1582`, `sp90_scene_1583`, `sp90_scene_1584` |
| 170 | `jump sp90_scene_1546` | game/chapters/extra/sp90.rpy:714 | `sp90_scene_1546`, `sp90_scene_1641`, `sp90_scene_1642`, `sp90_scene_1643`, `sp90_scene_1644` |
| 173 | `jump sp90_scene_1547` | game/chapters/extra/sp90.rpy:802 | `sp90_scene_1547`, `sp90_scene_1649`, `sp90_scene_1650`, `sp90_scene_1651`, `sp90_scene_1652` |
| 202 | `jump date_louise_ch4_6` | game/chapters/4/script-ch4_6.rpy:723 | `date_louise_ch4_6` |
| 135 | `jump ch15_2_scene_635` | game/chapters/15/script-ch15_2.rpy:217 | `ch15_2_scene_635`, `ch17_1_scene_675`, `ch17_1_scene_680`, `ch17_1_scene_681`, `ch17_1_scene_682` |
| 252 | `jump ch14_3_scene_604` | game/chapters/14/script-ch14_3.rpy:400 | `ch14_3_scene_604`, `ch14_3_scene_607`, `ch14_3_scene_608` |
| 175 | `jump sp90_scene_1657` | game/chapters/extra/sp90.rpy:5630 | `sp90_scene_1657`, `sp90_scene_1658`, `sp90_scene_1659`, `sp90_scene_1660`, `sp90_scene_1662` |
| 183 | `jump sp91_scene_1744` | game/chapters/extra/sp91.rpy:1750 | `sp91_scene_1744`, `sp91_scene_1746`, `sp91_scene_1749`, `sp91_scene_1750`, `sp91_scene_1754` |
| 189 | `jump sp91_scene_1799` | game/chapters/extra/sp91.rpy:3783 | `sp91_scene_1799`, `sp91_scene_1800`, `sp91_scene_1801`, `sp91_scene_1804`, `sp91_scene_1808` |
| 207 | `jump ch15_2_scene_641` | game/chapters/15/script-ch15_2.rpy:697 | `ch15_2_scene_641`, `ch17_2_scene_685`, `ch17_2_scene_686`, `ch17_2_scene_687`, `ch17_2_scene_688` |
| 224 | `jump ch23_1_scene_859` | game/chapters/23/script-ch23.rpy:426 | `ch23_1_scene_859`, `ch23_1_scene_860`, `ch23_1_scene_861`, `ch23_1_scene_862`, `ch23_1_scene_863` |
| 259 | `jump ch12_1_scene_517` | game/chapters/12/script-ch12_1.rpy:625 | `ch12_1_scene_517`, `ch15_2_scene_635`, `ch17_1_scene_675`, `ch17_1_scene_676`, `ch17_1_scene_677` |
| 128 | `jump ch12_3_scene_539` | game/chapters/12/script-ch12_3.rpy:493 | `ch12_3_scene_539`, `ch12_3_scene_540`, `ch12_3_scene_541`, `ch12_3_scene_542` |
| 139 | `jump ch12_2_scene_533` | game/chapters/12/script-ch12_2.rpy:825 | `ch12_2_scene_533`, `ch12_2_scene_534`, `ch12_3_scene_535`, `ch12_3_scene_536`, `ch12_3_scene_537` |
| 140 | `jump ch12_3_scene_538` | game/chapters/12/script-ch12_3.rpy:261 | `ch12_3_scene_538`, `ch15_4_scene_655`, `ch19_2_scene_763`, `ch23_3_scene_889`, `ch27_3_scene_994` |
| 141 | `jump ch12_3_scene_538` | game/chapters/12/script-ch12_3.rpy:280 | `ch12_3_scene_538`, `ch15_4_scene_655`, `ch19_2_scene_763`, `ch23_3_scene_889`, `ch27_3_scene_994` |
| 162 | `jump sp90_scene_1557` | game/chapters/extra/sp90.rpy:1451 | `sp90_scene_1557`, `sp90_scene_1560`, `sp90_scene_1565`, `sp90_scene_1568`, `sp90_scene_1573` |
| 166 | `jump sp90_scene_1584` | game/chapters/extra/sp90.rpy:2698 | `sp90_scene_1584`, `sp90_scene_1585`, `sp90_scene_1589`, `sp90_scene_1592`, `sp90_scene_1593` |
| 172 | `jump sp90_scene_1632` | game/chapters/extra/sp90.rpy:4667 | `sp90_scene_1632`, `sp90_scene_1637`, `sp90_scene_1638`, `sp90_scene_1639`, `sp90_scene_1640` |
| 221 | `jump ch22_5_scene_1213` | game/chapters/22/script-ch22_5.rpy:282 | `ch22_5_scene_1213`, `ch5_10_date_siesta`, `ch5_11_date_siesta_1110`, `ch5_11_date_siesta_1111`, `ch5_11_date_siesta_1112` |
| 236 | `jump date_tabitha_ch3_9` | game/chapters/3/script-ch3_9.rpy:210 | `date_tabitha_ch3_9`, `ch3_9_t_1070`, `ch3_9_t_1071`, `ch3_9_t_1072`, `ch3_9_t_1073` |
| 237 | `jump date_tabitha_ch3_9` | game/chapters/3/script-ch3_9.rpy:225 | `date_tabitha_ch3_9`, `ch3_9_t_1070`, `ch3_9_t_1071`, `ch3_9_t_1072`, `ch3_9_t_1073` |
| 253 | `jump ch14_3_scene_604` | game/chapters/14/script-ch14_3.rpy:454 | `ch14_3_scene_604`, `ch14_3_scene_608` |
| 115 | `jump ch3_4` | game/chapters/3/script-ch3_4.rpy:19 | `ch3_4` |
| 123 | `jump ch4_2_231` | game/chapters/4/script-ch4_2.rpy:638 | `ch4_2_231`, `ch4_3`, `ch4_3_245`, `ch4_4` |
| 130 | `jump ch18_1_scene_696` | game/chapters/18/script-ch18_1.rpy:165 | `ch18_1_scene_696`, `ch18_1_scene_700`, `ch23_1_scene_867`, `ch5`, `ch5_6` |
| 159 | `jump ch18_3_scene_718` | game/chapters/18/script-ch18_3.rpy:166 | `ch18_3_scene_718`, `ch18_3_scene_719`, `ch18_3_scene_720`, `ch18_3_scene_721`, `ch18_3_scene_722` |
| 184 | `jump sp91_scene_1760` | game/chapters/extra/sp91.rpy:2238 | `sp91_scene_1760`, `sp91_scene_1762`, `sp91_scene_1763`, `sp91_scene_1764` |
| 203 | `jump date_louise_ch4_6` | game/chapters/4/script-ch4_6.rpy:747 | `date_louise_ch4_6` |
| 204 | `jump ch5_10_date_louise` | game/chapters/5/script-ch5_10.rpy:107 | `ch5_10_date_louise`, `ch5_11_date_louise_1105`, `ch5_11_date_louise_1106`, `ch5_11_date_louise_1107`, `ch5_11_date_louise_1108` |
| 227 | `jump ch23_1_scene_854` | game/chapters/23/script-ch23.rpy:242 | `ch23_1_scene_854`, `ch23_1_scene_855`, `ch23_1_scene_856`, `ch23_1_scene_857`, `ch23_1_scene_858` |
| 240 | `jump ch26_4_scene_966` | game/chapters/26/script-ch26_4.rpy:369 | `ch26_4_scene_966`, `ch26_4b_scene_968`, `ch26_4b_scene_969`, `ch26_4b_scene_970`, `ch26_4b_scene_971` |
| 244 | `jump ch25_3_scene_1214` | game/chapters/25/script-ch25_3.rpy:515 | `ch25_3_scene_1214`, `ch25_3_scene_1215`, `ch25_3_scene_1216`, `ch25_3_scene_1217`, `ch25_3_scene_1218` |
| 248 | `jump ch14_1_scene_594` | game/chapters/14/script-ch14_1.rpy:814 | `ch14_1_scene_594`, `ch14_1_scene_595`, `ch14_1_scene_596`, `ch14_1_scene_597`, `ch14_1_scene_598` |
| 256 | `jump ch5_3` | game/chapters/5/script-ch5_3.rpy:564 | `ch5_3`, `ch5_3_sc309` |
| 284 | `jump ch24_1_scene_894` | game/chapters/24/script-ch24.rpy:164 | `ch24_1_scene_894`, `ch24_1_scene_895`, `ch24_1_scene_896`, `ch24_1_scene_897` |
| 287 | `jump ch28_1_scene_1003` | game/chapters/28/script-ch28.rpy:517 | `ch28_1_scene_1003`, `ch28_1_scene_1004`, `ch28_1_scene_1005`, `ch28_1_scene_1006`, `ch28_1_scene_1007` |
| 288 | `jump ch28_1_scene_1004` | game/chapters/28/script-ch28.rpy:598 | `ch28_1_scene_1004`, `ch28_1_scene_1005`, `ch28_1_scene_1006`, `ch28_1_scene_1007` |
| 116 | `jump ch3_4` | game/chapters/3/script-ch3_4.rpy:49 | `ch3_4` |
| 137 | `jump ch4_3_241` | game/chapters/4/script-ch4_3.rpy:452 | `ch4_3_241`, `ch4_3_242`, `ch4_3_245` |
| 171 | `jump sp90_scene_1632` | game/chapters/extra/sp90.rpy:4657 | `sp90_scene_1632`, `sp90_scene_1637`, `sp90_scene_1638`, `sp90_scene_1648` |
| 196 | `jump sp91_scene_1856` | game/chapters/extra/sp91.rpy:6294 | `sp91_scene_1856`, `sp91_scene_1857`, `sp91_scene_1858`, `sp91_scene_1859` |
| 218 | `jump siesta_hallway_ch3_3` | game/chapters/3/script-ch3_3.rpy:197 | `siesta_hallway_ch3_3` |
| 220 | `jump date_siesta_ch3_9` | game/chapters/3/script-ch3_9.rpy:64 | `date_siesta_ch3_9`, `ch3_9_si_1065`, `ch3_9_si_1066`, `ch3_9_si_1067` |
| 249 | `jump ch13_1_scene_555` | game/chapters/13/script-ch13_1.rpy:503 | `ch13_1_scene_555`, `ch13_1_scene_556`, `ch13_1_scene_557`, `ch13_1_scene_558` |
| 250 | `jump ch13_4_scene_1184` | game/chapters/13/script-ch13_4.rpy:220 | `ch13_4_scene_1184`, `ch13_4_scene_1185`, `ch13_4_scene_1186`, `ch13_4_scene_1187` |
| 126 | `jump ch12_3_scene_539` | game/chapters/12/script-ch12_3.rpy:457 | `ch12_3_scene_539` |
| 127 | `jump ch12_3_scene_539` | game/chapters/12/script-ch12_3.rpy:503 | `ch12_3_scene_539`, `ch12_3_scene_540` |
| 138 | `jump ch4_3_241` | game/chapters/4/script-ch4_3.rpy:478 | `ch4_3_241`, `ch4_3_242`, `ch4_3_245` |
| 206 | `jump ch15_2_scene_641` | game/chapters/15/script-ch15_2.rpy:666 | `ch15_2_scene_641`, `ch27_1_scene_981`, `ch4_5` |
| 219 | `jump date_siesta_ch3_9` | game/chapters/3/script-ch3_9.rpy:55 | `date_siesta_ch3_9`, `ch3_9_si_1068` |
| 223 | `jump ch22_2_scene_817` | game/chapters/22/script-ch22_2.rpy:510 | `ch22_2_scene_817`, `ch22_3`, `ch22_4` |
| 294 | `jump ch9` | game/chapters/9/script-ch9_1.rpy:334 | `ch9` |
| 296 | `jump ch9` | game/chapters/9/script-ch9_1.rpy:272 | `ch9` |
| 122 | `jump ch4_3` | game/chapters/4/script-ch4_3.rpy:109 | `ch4_3` |
| 133 | `jump ch18_4_scene_733` | game/chapters/18/script-ch18_4.rpy:635 | `ch18_4_scene_733` |
| 217 | `jump siesta_hallway_ch3_3` | game/chapters/3/script-ch3_3.rpy:185 | `siesta_hallway_ch3_3` |
| 225 | `jump ch23_1_scene_861` | game/chapters/23/script-ch23.rpy:494 | `ch23_1_scene_861`, `ch23_1_scene_862` |
| 226 | `jump ch23_1_scene_864` | game/chapters/23/script-ch23.rpy:615 | `ch23_1_scene_864`, `ch23_1_scene_866` |
| 241 | `jump ch26_4_scene_966` | game/chapters/26/script-ch26_4.rpy:418 | `ch26_4_scene_966`, `ch26_4b_scene_967` |
| 254 | `jump ch14_3_scene_608` | game/chapters/14/script-ch14_3.rpy:962 | `ch14_3_scene_608`, `ch14_4_scene_618` |
| 263 | `jump ch6_3_s1168` | game/chapters/6/script-ch6_3.rpy:184 | `ch6_3_s1168` |
| 265 | `jump ch8` | game/chapters/8/script-ch8_1.rpy:667 | `ch8` |
| 268 | `jump ch9` | game/chapters/9/script-ch9_1.rpy:634 | `ch9` |
| 277 | `jump ch11_3_scene_489` | game/chapters/11/script-ch11_3.rpy:717 | `ch11_3_scene_489`, `ch5_11_date_haruna_1128` |
| 278 | `jump ch20_scene_770` | game/chapters/20/script-ch20.rpy:783 | `ch20_scene_770` |
| 280 | `jump ch20_scene_769` | game/chapters/20/script-ch20.rpy:272 | `ch20_scene_769` |
| 281 | `jump ch20_scene_769` | game/chapters/20/script-ch20.rpy:239 | `ch20_scene_769` |
| 283 | `jump ch24_1_scene_894` | game/chapters/24/script-ch24.rpy:139 | `ch24_1_scene_894` |
| 285 | `jump ch28_2_scene_1008` | game/chapters/28/script-ch28_1.rpy:289 | `ch28_2_scene_1008` |
| 286 | `jump ch28_2_scene_1008` | game/chapters/28/script-ch28_1.rpy:346 | `ch28_2_scene_1008` |
| 291 | `jump ch16_1_scene_660` | game/chapters/16/script-ch16_1.rpy:159 | `ch16_1_scene_660` |
| 299 | `jump ch11_2` | game/chapters/11/script-ch11_2.rpy:158 | `ch11_2` |
| 102 | `jump ch4_6` | game/chapters/4/script-ch4_6.rpy:95 | `ch4_6` |
| 120 | `jump ch4_2_231` | game/chapters/4/script-ch4_2.rpy:643 | `ch4_2_231` |
| 121 | `jump ch4_2_231` | game/chapters/4/script-ch4_2.rpy:648 | `ch4_2_231` |
| 124 | `jump ch4_3` | game/chapters/4/script-ch4_3.rpy:124 | `ch4_3` |
| 125 | `jump ch4_3` | game/chapters/4/script-ch4_3.rpy:141 | `ch4_3` |
| 129 | `jump ch5` | game/chapters/5/script-ch5_1.rpy:593 | `ch5` |
| 131 | `jump ch5_2` | game/chapters/5/script-ch5_2.rpy:633 | `ch5_2` |
| 132 | `jump ch5_2` | game/chapters/5/script-ch5_2.rpy:661 | `ch5_2` |
| 134 | `jump ch18_4_scene_733` | game/chapters/18/script-ch18_4.rpy:682 | `ch18_4_scene_733` |
| 136 | `jump ch18_2_scene_706` | game/chapters/18/script-ch18_2.rpy:203 | `ch18_2_scene_706` |
| 142 | `jump ch5_7_r1_louise` | game/chapters/5/script-ch5_7.rpy:121 | `ch5_7_r1_louise` |
| 143 | `jump ch5_7_r4_siesta` | game/chapters/5/script-ch5_7.rpy:296 | `ch5_7_r4_siesta` |
| 144 | `jump ch5_8_tabitha_play` | game/chapters/5/script-ch5_8.rpy:170 | `ch5_8_tabitha_play` |
| 145 | `jump ch5_8_kirche_play` | game/chapters/5/script-ch5_8.rpy:38 | `ch5_8_kirche_play` |
| 186 | `jump sp91_scene_1776` | game/chapters/extra/sp91.rpy:2794 | `sp91_scene_1776` |
| 195 | `jump sp91_scene_1856` | game/chapters/extra/sp91.rpy:6284 | `sp91_scene_1856` |
| 201 | `jump date_louise_ch4_6` | game/chapters/4/script-ch4_6.rpy:716 | `date_louise_ch4_6` |
| 211 | `jump ch18_4_scene_727` | game/chapters/18/script-ch18_4.rpy:202 | `ch18_4_scene_727` |
| 212 | `jump ch19_2_scene_756` | game/chapters/19/script-ch19_2.rpy:328 | `ch19_2_scene_756` |
| 222 | `jump ch22_5_scene_1213` | game/chapters/22/script-ch22_5.rpy:333 | `ch22_5_scene_1213` |
| 238 | `jump ch26_5_scene_1223` | game/chapters/26/script-ch26_5.rpy:287 | `ch26_5_scene_1223` |
| 239 | `jump ch26_5_scene_1223` | game/chapters/26/script-ch26_5.rpy:317 | `ch26_5_scene_1223` |
| 243 | `jump ch26_4b_scene_967` | game/chapters/26/script-ch26_4b.rpy:20 | `ch26_4b_scene_967` |
| 245 | `jump ch27_2_scene_991` | game/chapters/27/script-ch27_2.rpy:588 | `ch27_2_scene_991` |
| 246 | `jump ch25_3_scene_933` | game/chapters/25/script-ch25_3.rpy:103 | `ch25_3_scene_933` |
| 251 | `jump ch14_3_scene_604` | game/chapters/14/script-ch14_3.rpy:282 | `ch14_3_scene_604` |
| 255 | `jump ch15_3_scene_651` | game/chapters/15/script-ch15_3.rpy:390 | `ch15_3_scene_651` |
| 257 | `jump ch5_11_date_henrietta` | game/chapters/5/script-ch5_11.rpy:286 | `ch5_11_date_henrietta` |
| 262 | `jump ch6_3_s1168` | game/chapters/6/script-ch6_3.rpy:188 | `ch6_3_s1168` |
| 266 | `jump ch8` | game/chapters/8/script-ch8_1.rpy:717 | `ch8` |
| 267 | `jump ch8_2` | game/chapters/8/script-ch8_2.rpy:21 | `ch8_2` |
| 270 | `jump date_haruna_ch3_9` | game/chapters/3/script-ch3_9.rpy:609 | `date_haruna_ch3_9` |
| 271 | `jump ch5_5` | game/chapters/5/script-ch5_5.rpy:51 | `ch5_5` |
| 272 | `jump ch3_8` | game/chapters/3/script-ch3_8.rpy:61 | `ch3_8` |
| 276 | `jump ch12_1_scene_519` | game/chapters/12/script-ch12_1.rpy:731 | `ch12_1_scene_519` |
| 279 | `jump ch20_scene_770` | game/chapters/20/script-ch20.rpy:798 | `ch20_scene_770` |
| 282 | `jump ch24_1_scene_899` | game/chapters/24/script-ch24.rpy:648 | `ch24_1_scene_899` |
| 289 | `jump ch28_1_scene_1007` | game/chapters/28/script-ch28.rpy:767 | `ch28_1_scene_1007` |
| 290 | `jump ch16_1_scene_665` | game/chapters/16/script-ch16_1.rpy:632 | `ch16_1_scene_665` |
| 292 | `jump ch16_1_scene_660` | game/chapters/16/script-ch16_1.rpy:195 | `ch16_1_scene_660` |
| 293 | `jump ch9` | game/chapters/9/script-ch9_1.rpy:651 | `ch9` |
| 295 | `jump ch9` | game/chapters/9/script-ch9_1.rpy:370 | `ch9` |
| 297 | `jump ch11_2` | game/chapters/11/script-ch11_2.rpy:168 | `ch11_2` |
| 298 | `jump ch11_2` | game/chapters/11/script-ch11_2.rpy:116 | `ch11_2` |

## CHARA (1 id)

| id | jump | File:line | Все лейблы (до 5) |
|---|---|---|---|
| 787 | `jump ch8` | game/chapters/8/script-ch8_1.rpy:968 | `ch8`, `ch8_2` |

