# Аудит смен сцен: extra (сцены 1533–1860)

Дата: 2026-11-24. Независимый аудитор: субагент S28.
Задача: `reports/tasks/prompts/T20261124-193951-8318_S28.md`.

## 1. Источник

| Файл | Сцены | `→ next scene N` | `【選択肢】… → scene N` |
|---|---|---|---|
| `ps2_source/chapters/chapter_90_特別イベントA（トゥンデレ／デレ）.txt` | 1533–1696 (164) | 108 | 108 |
| `ps2_source/chapters/chapter_91_特別イベントB（トゥンデレ／デレ）.txt` | 1697–1860 (164) | 108 | 108 |

Структура источника: сцены 1533/1534 и 1697/1698 пустые; далее идут 18 самостоятельных
входных сцен (1535–1552 / 1699–1716), каждая заканчивается меню на три ветки;
три ветки подряд завершаются `→ next scene <кратная 4>` (1556, 1560, …, 1696 /
1720, …, 1860), после чего общая сцена снова содержит меню. Всего 36 таких блоков
на главу (108 `/→ next scene` = 36 × 3 ветки).

## 2. Порт

| Файл | label | jump | call | `$ fade_fx(...)` |
|---|---|---|---|---|
| `game/chapters/extra/sp90.rpy` | 164 | 216 | 0 | 16 |
| `game/chapters/extra/sp91.rpy` | 155 | 204 | 0 | 31 |
| `game/chapters/extra/sp_d1.rpy` | 10 (из них 9 сценовых) | 12 | 0 | 1 |
| `game/chapters/extra/sp_l1.rpy` | 1 | 0 | 1 | 4 |

Сцены 1700 и 1725–1732 живут не в `sp91.rpy`, а в `sp_d1.rpy` под префиксом
`sp_d1_scene_*`. Всего сценовых лейблов: 164 (ch90) + 155 (ch91) + 9 (sp_d1) = 328 —
ровно по числу сцен источника. Полный список label/jump/call/fade_fx — в Приложении A.

## 3. Результаты проверки переходов

- **Все 216 событий `→ next scene N`** (по 108 на главу) после правок имеют `jump`
  на лейбл сцены с правильным номером N. До правок 16 из них имели только `return`
  (переход терялся).
- **Все 216 выборов `→ scene N`** резолвятся в правильные лейблы (включая
  `sp_d1_scene_*` для 1700/1725–1732).
- Порядок сцен в порту совпадает с источником: `sp90_scene_1533…1696`,
  `sp91_scene_1697…1860` (с учётом 9 сцен в `sp_d1.rpy`).
- Дубликатов лейблов нет.
- Битых `jump`/`call` нет. Единственный `call` за пределами сцен —
  `call overlay_screen(...)` в `sp_l1.rpy:3`; лейбл определён в
  `game/scripts/overlay/overlay_screen.rpy:71`, то есть не является висячим.
- Последние лейблы (`sp90_scene_1696`, `sp91_scene_1860`, `sp_d1_scene_1732`,
  `sp_l1`) заканчиваются `return` — корректно для call-сцен extra.
- «Висячие» лейблы без входящего `jump`/`call` — только входные точки событий:
  `sp90_scene_1533…1552`, `sp91_scene_1697…1716`, `sp_d1`, `sp_d1_scene_1700`
  (см. ВОПРОСЫ, п. 2). Внутри самих блоков висячих лейблов нет.

## 4. Исправлено (16 подтверждённых ошибок)

Во всех 16 случаях источник содержит `→ next scene N`, а порт заканчивал сцену
только `return` — сюжетный переход терялся. Добавлены комментарий-маркер и
`jump` перед `return`, в точном стиле соседних сцен (4 пробела, тот же EOL):

| Файл | Сцена | Добавленный переход | Строка вставки |
|---|---|---|---|
| `sp90.rpy` | 1557 | `jump sp90_scene_1560` | перед 1474 |
| `sp90.rpy` | 1617 | `jump sp90_scene_1620` | перед 4100 |
| `sp90.rpy` | 1621 | `jump sp90_scene_1624` | перед 4282 |
| `sp90.rpy` | 1643 | `jump sp90_scene_1644` | перед 5121 |
| `sp90.rpy` | 1650 | `jump sp90_scene_1652` | перед 5382 |
| `sp90.rpy` | 1662 | `jump sp90_scene_1664` | перед 5860 |
| `sp91.rpy` | 1737 | `jump sp91_scene_1740` | перед 1512 |
| `sp91.rpy` | 1765 | `jump sp91_scene_1768` | перед 2431 |
| `sp91.rpy` | 1766 | `jump sp91_scene_1768` | перед 2467 |
| `sp91.rpy` | 1767 | `jump sp91_scene_1768` | перед 2493 |
| `sp91.rpy` | 1777 | `jump sp91_scene_1780` | перед 2919 |
| `sp91.rpy` | 1778 | `jump sp91_scene_1780` | перед 2950 |
| `sp91.rpy` | 1779 | `jump sp91_scene_1780` | перед 2988 |
| `sp91.rpy` | 1782 | `jump sp91_scene_1784` | перед 3083 |
| `sp91.rpy` | 1833 | `jump sp91_scene_1836` | перед 5414 |
| `sp91.rpy` | 1838 | `jump sp91_scene_1840` | перед 5625 |

Изменены только `.rpy`. JA-строки, `ps2_source/`, `tl/`, медиа и `reports/task_board.json`
не трогались. Существующие комментарии с японским текстом не переписывались:
маркер `→ next scene N` в них оставлен как есть, добавлена отдельная строка-комментарий.

## 5. ВОПРОСЫ / не исправлялось

1. **Утечка маркера перехода в видимый текст** (3 реплики `sp91.rpy`):
   - `sp91_s1737_005`: `"(Cooking, my eye… This is practically a weapon…) → next scene 1740{#sp91_s1737_005}"`
   - `sp91_s1833_018`: `"Somehow, it's all rather complicated… → next scene 1836{#sp91_s1833_018}"`
   - `sp91_s1838_005`: `"N-No way——! → next scene 1840{#sp91_s1838_005}"`

   Текст `→ next scene N` попадёт игроку в реплику. Исправление требует синхронной
   правки `old` в `game/tl/{japanese,russian}/sp91_dialogs.rpy` (строки 771, 2691, 2799),
   а `tl/` в этой задаче защищён — не трогал. Прошу ведущего агента решить и поправить
   тройкой файлов.

2. **Входные лейблы без входящих `jump`/`call`**: `sp90_scene_1533…1552`,
   `sp91_scene_1697…1716`, `sp_d1`, `sp_d1_scene_1700`. Это самостоятельные входы
   тундэре/дэрэ-событий (один вход = одна вариация события, как `sp_l1`, который
   вызывается из `game/chapters/7/script-ch7_3.rpy:43`). Сейчас из основной линии
   вызывается только `sp_l1`; `sp90`/`sp91`/`sp_d1` ниоткуда не вызываются.
   Это состояние не менял — подключение к гейтам даты выходит за рамки аудита смен сцен.
   Если ожидается доступность этих событий в игре — нужен отдельный проход.

3. Ren'Py SDK в этой Windows-сессии недоступен (`Get-Command renpy` пусто),
   поэтому полный `renpy game compile` не запускался; выполнен предписанный
   `tools/check_renpy_syntax.py`.

## 6. Проверки

- `python tools/check_renpy_syntax.py` → **OK — проблем не найдено**.
- `python tools/check_renpy_syntax.py --chapter extra` → **OK — проблем не найдено**
  (сохранено в `reports/check_renpy_syntax.md`).
- Повторный прогон собственного сканнера: `→ next scene` — 0 проблем, выборы —
  0 проблем, дубликаты — 0, битые jump/call — 0, порядок сцен — совпадает.
- Изменения этого аудита: `game/chapters/extra/sp90.rpy` (+12),
  `game/chapters/extra/sp91.rpy` (+20), отчёт `reports/scene_audit_extra.md`
  (и сгенерированный `reports/check_renpy_syntax.md`). Прочие изменения в
  рабочем дереве — не этого аудита, не трогались.

## Приложение A — все label / jump / call / $ fade_fx

### sp90.rpy — 164 labels, 216 jumps, 0 calls, 16 fade_fx

| label (line) | jump | call | $ fade_fx |
|---|---|---|---|
| `sp90_scene_1533` (4) | — | — | 0 |
| `sp90_scene_1534` (6) | — | — | 0 |
| `sp90_scene_1535` (8) | sp90_scene_1553, sp90_scene_1554, sp90_scene_1555 | — | 0 |
| `sp90_scene_1536` (95) | sp90_scene_1561, sp90_scene_1562, sp90_scene_1563 | — | 0 |
| `sp90_scene_1537` (178) | sp90_scene_1569, sp90_scene_1570, sp90_scene_1571 | — | 0 |
| `sp90_scene_1538` (274) | sp90_scene_1577, sp90_scene_1578, sp90_scene_1579 | — | 0 |
| `sp90_scene_1539` (316) | sp90_scene_1585, sp90_scene_1586, sp90_scene_1587 | — | 0 |
| `sp90_scene_1540` (368) | sp90_scene_1593, sp90_scene_1594, sp90_scene_1595 | — | 0 |
| `sp90_scene_1541` (420) | sp90_scene_1601, sp90_scene_1602, sp90_scene_1603 | — | 0 |
| `sp90_scene_1542` (457) | sp90_scene_1609, sp90_scene_1610, sp90_scene_1611 | — | 0 |
| `sp90_scene_1543` (487) | sp90_scene_1617, sp90_scene_1618, sp90_scene_1619 | — | 0 |
| `sp90_scene_1544` (567) | sp90_scene_1625, sp90_scene_1626, sp90_scene_1627 | — | 0 |
| `sp90_scene_1545` (589) | sp90_scene_1633, sp90_scene_1634, sp90_scene_1635 | — | 1 |
| `sp90_scene_1546` (667) | sp90_scene_1641, sp90_scene_1642, sp90_scene_1643 | — | 0 |
| `sp90_scene_1547` (743) | sp90_scene_1649, sp90_scene_1650, sp90_scene_1651 | — | 0 |
| `sp90_scene_1548` (819) | sp90_scene_1657, sp90_scene_1658, sp90_scene_1659 | — | 0 |
| `sp90_scene_1549` (863) | sp90_scene_1665, sp90_scene_1666, sp90_scene_1667 | — | 1 |
| `sp90_scene_1550` (1059) | sp90_scene_1673, sp90_scene_1674, sp90_scene_1675 | — | 0 |
| `sp90_scene_1551` (1115) | sp90_scene_1681, sp90_scene_1682, sp90_scene_1683 | — | 0 |
| `sp90_scene_1552` (1165) | sp90_scene_1689, sp90_scene_1690, sp90_scene_1691 | — | 0 |
| `sp90_scene_1553` (1215) | sp90_scene_1556 | — | 0 |
| `sp90_scene_1554` (1249) | sp90_scene_1556 | — | 0 |
| `sp90_scene_1555` (1283) | sp90_scene_1556 | — | 0 |
| `sp90_scene_1556` (1332) | sp90_scene_1557, sp90_scene_1558, sp90_scene_1559 | — | 0 |
| `sp90_scene_1557` (1440) | sp90_scene_1560 | — | 0 |
| `sp90_scene_1558` (1479) | sp90_scene_1560 | — | 0 |
| `sp90_scene_1559` (1508) | sp90_scene_1560 | — | 0 |
| `sp90_scene_1560` (1570) | — | — | 0 |
| `sp90_scene_1561` (1586) | sp90_scene_1564 | — | 0 |
| `sp90_scene_1562` (1620) | sp90_scene_1564 | — | 0 |
| `sp90_scene_1563` (1654) | sp90_scene_1564 | — | 0 |
| `sp90_scene_1564` (1712) | sp90_scene_1565, sp90_scene_1566, sp90_scene_1567 | — | 0 |
| `sp90_scene_1565` (1792) | sp90_scene_1568 | — | 0 |
| `sp90_scene_1566` (1841) | sp90_scene_1568 | — | 0 |
| `sp90_scene_1567` (1880) | sp90_scene_1568 | — | 0 |
| `sp90_scene_1568` (1952) | — | — | 0 |
| `sp90_scene_1569` (1968) | sp90_scene_1572 | — | 0 |
| `sp90_scene_1570` (2005) | sp90_scene_1572 | — | 0 |
| `sp90_scene_1571` (2050) | sp90_scene_1572 | — | 0 |
| `sp90_scene_1572` (2096) | sp90_scene_1573, sp90_scene_1574, sp90_scene_1575 | — | 0 |
| `sp90_scene_1573` (2212) | sp90_scene_1576 | — | 0 |
| `sp90_scene_1574` (2241) | sp90_scene_1576 | — | 0 |
| `sp90_scene_1575` (2290) | sp90_scene_1576 | — | 0 |
| `sp90_scene_1576` (2352) | — | — | 0 |
| `sp90_scene_1577` (2368) | sp90_scene_1580 | — | 0 |
| `sp90_scene_1578` (2402) | sp90_scene_1580 | — | 0 |
| `sp90_scene_1579` (2433) | sp90_scene_1580 | — | 0 |
| `sp90_scene_1580` (2456) | sp90_scene_1581, sp90_scene_1582, sp90_scene_1583 | — | 0 |
| `sp90_scene_1581` (2561) | sp90_scene_1584 | — | 0 |
| `sp90_scene_1582` (2588) | sp90_scene_1584 | — | 0 |
| `sp90_scene_1583` (2620) | sp90_scene_1584 | — | 0 |
| `sp90_scene_1584` (2665) | — | — | 0 |
| `sp90_scene_1585` (2721) | sp90_scene_1588 | — | 0 |
| `sp90_scene_1586` (2764) | sp90_scene_1588 | — | 0 |
| `sp90_scene_1587` (2787) | sp90_scene_1588 | — | 0 |
| `sp90_scene_1588` (2822) | sp90_scene_1589, sp90_scene_1590, sp90_scene_1591 | — | 0 |
| `sp90_scene_1589` (2859) | sp90_scene_1592 | — | 0 |
| `sp90_scene_1590` (2928) | sp90_scene_1592 | — | 0 |
| `sp90_scene_1591` (2979) | sp90_scene_1592 | — | 0 |
| `sp90_scene_1592` (3042) | — | — | 0 |
| `sp90_scene_1593` (3058) | sp90_scene_1596 | — | 0 |
| `sp90_scene_1594` (3094) | sp90_scene_1596 | — | 0 |
| `sp90_scene_1595` (3113) | sp90_scene_1596 | — | 0 |
| `sp90_scene_1596` (3172) | sp90_scene_1597, sp90_scene_1598, sp90_scene_1599 | — | 0 |
| `sp90_scene_1597` (3217) | sp90_scene_1600 | — | 0 |
| `sp90_scene_1598` (3243) | sp90_scene_1600 | — | 0 |
| `sp90_scene_1599` (3289) | sp90_scene_1600 | — | 0 |
| `sp90_scene_1600` (3308) | — | — | 1 |
| `sp90_scene_1601` (3446) | sp90_scene_1604 | — | 0 |
| `sp90_scene_1602` (3469) | sp90_scene_1604 | — | 0 |
| `sp90_scene_1603` (3508) | sp90_scene_1604 | — | 0 |
| `sp90_scene_1604` (3549) | sp90_scene_1605, sp90_scene_1606, sp90_scene_1607 | — | 0 |
| `sp90_scene_1605` (3642) | sp90_scene_1608 | — | 0 |
| `sp90_scene_1606` (3679) | sp90_scene_1608 | — | 0 |
| `sp90_scene_1607` (3716) | sp90_scene_1608 | — | 0 |
| `sp90_scene_1608` (3753) | — | — | 0 |
| `sp90_scene_1609` (3805) | sp90_scene_1612 | — | 0 |
| `sp90_scene_1610` (3828) | sp90_scene_1612 | — | 0 |
| `sp90_scene_1611` (3855) | sp90_scene_1612 | — | 0 |
| `sp90_scene_1612` (3886) | sp90_scene_1613, sp90_scene_1614, sp90_scene_1615 | — | 0 |
| `sp90_scene_1613` (3931) | sp90_scene_1616 | — | 0 |
| `sp90_scene_1614` (3966) | sp90_scene_1616 | — | 0 |
| `sp90_scene_1615` (4009) | sp90_scene_1616 | — | 0 |
| `sp90_scene_1616` (4032) | — | — | 0 |
| `sp90_scene_1617` (4076) | sp90_scene_1620 | — | 0 |
| `sp90_scene_1618` (4105) | sp90_scene_1620 | — | 0 |
| `sp90_scene_1619` (4170) | sp90_scene_1620 | — | 0 |
| `sp90_scene_1620` (4203) | sp90_scene_1621, sp90_scene_1622, sp90_scene_1623 | — | 0 |
| `sp90_scene_1621` (4250) | sp90_scene_1624 | — | 0 |
| `sp90_scene_1622` (4287) | sp90_scene_1624 | — | 0 |
| `sp90_scene_1623` (4314) | sp90_scene_1624 | — | 0 |
| `sp90_scene_1624` (4345) | — | — | 1 |
| `sp90_scene_1625` (4442) | sp90_scene_1628 | — | 0 |
| `sp90_scene_1626` (4461) | sp90_scene_1628 | — | 0 |
| `sp90_scene_1627` (4483) | sp90_scene_1628 | — | 0 |
| `sp90_scene_1628` (4502) | sp90_scene_1629, sp90_scene_1630, sp90_scene_1631 | — | 0 |
| `sp90_scene_1629` (4538) | sp90_scene_1632 | — | 0 |
| `sp90_scene_1630` (4573) | sp90_scene_1632 | — | 0 |
| `sp90_scene_1631` (4596) | sp90_scene_1632 | — | 0 |
| `sp90_scene_1632` (4627) | — | — | 0 |
| `sp90_scene_1633` (4700) | sp90_scene_1636 | — | 1 |
| `sp90_scene_1634` (4727) | sp90_scene_1636 | — | 1 |
| `sp90_scene_1635` (4758) | sp90_scene_1636 | — | 1 |
| `sp90_scene_1636` (4797) | sp90_scene_1637, sp90_scene_1638, sp90_scene_1639 | — | 0 |
| `sp90_scene_1637` (4818) | sp90_scene_1640 | — | 0 |
| `sp90_scene_1638` (4874) | sp90_scene_1640 | — | 0 |
| `sp90_scene_1639` (4947) | sp90_scene_1640 | — | 0 |
| `sp90_scene_1640` (5019) | — | — | 0 |
| `sp90_scene_1641` (5036) | sp90_scene_1644 | — | 0 |
| `sp90_scene_1642` (5065) | sp90_scene_1644 | — | 0 |
| `sp90_scene_1643` (5094) | sp90_scene_1644 | — | 0 |
| `sp90_scene_1644` (5126) | sp90_scene_1645, sp90_scene_1646, sp90_scene_1647 | — | 0 |
| `sp90_scene_1645` (5168) | sp90_scene_1648 | — | 0 |
| `sp90_scene_1646` (5195) | sp90_scene_1648 | — | 0 |
| `sp90_scene_1647` (5230) | sp90_scene_1648 | — | 0 |
| `sp90_scene_1648` (5257) | — | — | 0 |
| `sp90_scene_1649` (5324) | sp90_scene_1652 | — | 0 |
| `sp90_scene_1650` (5359) | sp90_scene_1652 | — | 0 |
| `sp90_scene_1651` (5387) | sp90_scene_1652 | — | 0 |
| `sp90_scene_1652` (5418) | sp90_scene_1653, sp90_scene_1654, sp90_scene_1655 | — | 0 |
| `sp90_scene_1653` (5470) | sp90_scene_1656 | — | 0 |
| `sp90_scene_1654` (5524) | sp90_scene_1656 | — | 0 |
| `sp90_scene_1655` (5566) | sp90_scene_1656 | — | 0 |
| `sp90_scene_1656` (5608) | — | — | 1 |
| `sp90_scene_1657` (5624) | sp90_scene_1660 | — | 0 |
| `sp90_scene_1658` (5653) | sp90_scene_1660 | — | 0 |
| `sp90_scene_1659` (5682) | sp90_scene_1660 | — | 0 |
| `sp90_scene_1660` (5703) | sp90_scene_1661, sp90_scene_1662, sp90_scene_1663 | — | 0 |
| `sp90_scene_1661` (5785) | sp90_scene_1664 | — | 0 |
| `sp90_scene_1662` (5820) | sp90_scene_1664 | — | 0 |
| `sp90_scene_1663` (5865) | sp90_scene_1664 | — | 0 |
| `sp90_scene_1664` (5904) | — | — | 0 |
| `sp90_scene_1665` (5914) | sp90_scene_1668 | — | 1 |
| `sp90_scene_1666` (5958) | sp90_scene_1668 | — | 1 |
| `sp90_scene_1667` (5995) | sp90_scene_1668 | — | 1 |
| `sp90_scene_1668` (6028) | sp90_scene_1669, sp90_scene_1670, sp90_scene_1671 | — | 1 |
| `sp90_scene_1669` (6094) | sp90_scene_1672 | — | 1 |
| `sp90_scene_1670` (6157) | sp90_scene_1672 | — | 1 |
| `sp90_scene_1671` (6214) | sp90_scene_1672 | — | 1 |
| `sp90_scene_1672` (6273) | — | — | 1 |
| `sp90_scene_1673` (6294) | sp90_scene_1676 | — | 0 |
| `sp90_scene_1674` (6334) | sp90_scene_1676 | — | 0 |
| `sp90_scene_1675` (6367) | sp90_scene_1676 | — | 0 |
| `sp90_scene_1676` (6415) | sp90_scene_1677, sp90_scene_1678, sp90_scene_1679 | — | 0 |
| `sp90_scene_1677` (6487) | sp90_scene_1680 | — | 0 |
| `sp90_scene_1678` (6525) | sp90_scene_1680 | — | 0 |
| `sp90_scene_1679` (6571) | sp90_scene_1680 | — | 0 |
| `sp90_scene_1680` (6603) | — | — | 0 |
| `sp90_scene_1681` (6619) | sp90_scene_1684 | — | 0 |
| `sp90_scene_1682` (6645) | sp90_scene_1684 | — | 0 |
| `sp90_scene_1683` (6691) | sp90_scene_1684 | — | 0 |
| `sp90_scene_1684` (6741) | sp90_scene_1685, sp90_scene_1686, sp90_scene_1687 | — | 0 |
| `sp90_scene_1685` (6809) | sp90_scene_1688 | — | 0 |
| `sp90_scene_1686` (6842) | sp90_scene_1688 | — | 0 |
| `sp90_scene_1687` (6886) | sp90_scene_1688 | — | 0 |
| `sp90_scene_1688` (6917) | — | — | 0 |
| `sp90_scene_1689` (6933) | sp90_scene_1692 | — | 0 |
| `sp90_scene_1690` (6972) | sp90_scene_1692 | — | 0 |
| `sp90_scene_1691` (7020) | sp90_scene_1692 | — | 0 |
| `sp90_scene_1692` (7060) | sp90_scene_1693, sp90_scene_1694, sp90_scene_1695 | — | 0 |
| `sp90_scene_1693` (7103) | sp90_scene_1696 | — | 0 |
| `sp90_scene_1694` (7187) | sp90_scene_1696 | — | 0 |
| `sp90_scene_1695` (7257) | sp90_scene_1696 | — | 0 |
| `sp90_scene_1696` (7304) | — | — | 0 |

### sp91.rpy — 155 labels, 204 jumps, 0 calls, 31 fade_fx

| label (line) | jump | call | $ fade_fx |
|---|---|---|---|
| `sp91_scene_1697` (4) | — | — | 0 |
| `sp91_scene_1698` (6) | — | — | 0 |
| `sp91_scene_1699` (8) | sp91_scene_1717, sp91_scene_1718, sp91_scene_1719 | — | 0 |
| `sp91_scene_1701` (38) | sp91_scene_1733, sp91_scene_1734, sp91_scene_1735 | — | 0 |
| `sp91_scene_1702` (64) | sp91_scene_1741, sp91_scene_1742, sp91_scene_1743 | — | 0 |
| `sp91_scene_1703` (108) | sp91_scene_1749, sp91_scene_1750, sp91_scene_1751 | — | 0 |
| `sp91_scene_1704` (150) | sp91_scene_1757, sp91_scene_1758, sp91_scene_1759 | — | 0 |
| `sp91_scene_1705` (197) | sp91_scene_1765, sp91_scene_1766, sp91_scene_1767 | — | 1 |
| `sp91_scene_1706` (263) | sp91_scene_1773, sp91_scene_1774, sp91_scene_1775 | — | 0 |
| `sp91_scene_1707` (328) | sp91_scene_1781, sp91_scene_1782, sp91_scene_1783 | — | 0 |
| `sp91_scene_1708` (401) | sp91_scene_1789, sp91_scene_1790, sp91_scene_1791 | — | 0 |
| `sp91_scene_1709` (447) | sp91_scene_1797, sp91_scene_1798, sp91_scene_1799 | — | 0 |
| `sp91_scene_1710` (486) | sp91_scene_1805, sp91_scene_1806, sp91_scene_1807 | — | 1 |
| `sp91_scene_1711` (542) | sp91_scene_1813, sp91_scene_1814, sp91_scene_1815 | — | 0 |
| `sp91_scene_1712` (594) | sp91_scene_1821, sp91_scene_1822, sp91_scene_1823 | — | 0 |
| `sp91_scene_1713` (665) | sp91_scene_1829, sp91_scene_1830, sp91_scene_1831 | — | 0 |
| `sp91_scene_1714` (699) | sp91_scene_1837, sp91_scene_1838, sp91_scene_1839 | — | 0 |
| `sp91_scene_1715` (761) | sp91_scene_1845, sp91_scene_1846, sp91_scene_1847 | — | 0 |
| `sp91_scene_1716` (799) | sp91_scene_1853, sp91_scene_1854, sp91_scene_1855 | — | 0 |
| `sp91_scene_1717` (849) | sp91_scene_1720 | — | 0 |
| `sp91_scene_1718` (879) | sp91_scene_1720 | — | 0 |
| `sp91_scene_1719` (900) | sp91_scene_1720 | — | 0 |
| `sp91_scene_1720` (944) | sp91_scene_1721, sp91_scene_1722, sp91_scene_1723 | — | 1 |
| `sp91_scene_1721` (1053) | sp91_scene_1724 | — | 0 |
| `sp91_scene_1722` (1089) | sp91_scene_1724 | — | 0 |
| `sp91_scene_1723` (1125) | sp91_scene_1724 | — | 0 |
| `sp91_scene_1724` (1145) | — | — | 1 |
| `sp91_scene_1733` (1225) | sp91_scene_1736 | — | 0 |
| `sp91_scene_1734` (1252) | sp91_scene_1736 | — | 0 |
| `sp91_scene_1735` (1287) | sp91_scene_1736 | — | 0 |
| `sp91_scene_1736` (1326) | sp91_scene_1737, sp91_scene_1738, sp91_scene_1739 | — | 1 |
| `sp91_scene_1737` (1492) | sp91_scene_1740 | — | 0 |
| `sp91_scene_1738` (1517) | sp91_scene_1740 | — | 0 |
| `sp91_scene_1739` (1552) | sp91_scene_1740 | — | 0 |
| `sp91_scene_1740` (1596) | — | — | 0 |
| `sp91_scene_1741` (1660) | sp91_scene_1744 | — | 0 |
| `sp91_scene_1742` (1679) | sp91_scene_1744 | — | 0 |
| `sp91_scene_1743` (1698) | sp91_scene_1744 | — | 0 |
| `sp91_scene_1744` (1719) | sp91_scene_1745, sp91_scene_1746, sp91_scene_1747 | — | 0 |
| `sp91_scene_1745` (1779) | sp91_scene_1748 | — | 0 |
| `sp91_scene_1746` (1802) | sp91_scene_1748 | — | 0 |
| `sp91_scene_1747` (1841) | sp91_scene_1748 | — | 0 |
| `sp91_scene_1748` (1880) | — | — | 0 |
| `sp91_scene_1749` (1896) | sp91_scene_1752 | — | 0 |
| `sp91_scene_1750` (1935) | sp91_scene_1752 | — | 0 |
| `sp91_scene_1751` (1962) | sp91_scene_1752 | — | 0 |
| `sp91_scene_1752` (1987) | sp91_scene_1753, sp91_scene_1754, sp91_scene_1755 | — | 0 |
| `sp91_scene_1753` (2023) | sp91_scene_1756 | — | 0 |
| `sp91_scene_1754` (2066) | sp91_scene_1756 | — | 0 |
| `sp91_scene_1755` (2097) | sp91_scene_1756 | — | 0 |
| `sp91_scene_1756` (2144) | — | — | 0 |
| `sp91_scene_1757` (2160) | sp91_scene_1760 | — | 0 |
| `sp91_scene_1758` (2186) | sp91_scene_1760 | — | 0 |
| `sp91_scene_1759` (2208) | sp91_scene_1760 | — | 0 |
| `sp91_scene_1760` (2234) | sp91_scene_1761, sp91_scene_1762, sp91_scene_1763 | — | 0 |
| `sp91_scene_1761` (2277) | sp91_scene_1764 | — | 0 |
| `sp91_scene_1762` (2312) | sp91_scene_1764 | — | 0 |
| `sp91_scene_1763` (2353) | sp91_scene_1764 | — | 0 |
| `sp91_scene_1764` (2382) | — | — | 0 |
| `sp91_scene_1765` (2410) | sp91_scene_1768 | — | 1 |
| `sp91_scene_1766` (2436) | sp91_scene_1768 | — | 1 |
| `sp91_scene_1767` (2472) | sp91_scene_1768 | — | 1 |
| `sp91_scene_1768` (2498) | sp91_scene_1769, sp91_scene_1770, sp91_scene_1771 | — | 1 |
| `sp91_scene_1769` (2528) | sp91_scene_1772 | — | 1 |
| `sp91_scene_1770` (2580) | sp91_scene_1772 | — | 1 |
| `sp91_scene_1771` (2641) | sp91_scene_1772 | — | 1 |
| `sp91_scene_1772` (2691) | — | — | 0 |
| `sp91_scene_1773` (2707) | sp91_scene_1776 | — | 0 |
| `sp91_scene_1774` (2726) | sp91_scene_1776 | — | 0 |
| `sp91_scene_1775` (2753) | sp91_scene_1776 | — | 0 |
| `sp91_scene_1776` (2796) | sp91_scene_1777, sp91_scene_1778, sp91_scene_1779 | — | 2 |
| `sp91_scene_1777` (2879) | sp91_scene_1780 | — | 1 |
| `sp91_scene_1778` (2924) | sp91_scene_1780 | — | 1 |
| `sp91_scene_1779` (2955) | sp91_scene_1780 | — | 1 |
| `sp91_scene_1780` (2993) | — | — | 1 |
| `sp91_scene_1781` (3009) | sp91_scene_1784 | — | 0 |
| `sp91_scene_1782` (3044) | sp91_scene_1784 | — | 0 |
| `sp91_scene_1783` (3088) | sp91_scene_1784 | — | 0 |
| `sp91_scene_1784` (3130) | sp91_scene_1785, sp91_scene_1786, sp91_scene_1787 | — | 0 |
| `sp91_scene_1785` (3169) | sp91_scene_1788 | — | 0 |
| `sp91_scene_1786` (3214) | sp91_scene_1788 | — | 0 |
| `sp91_scene_1787` (3269) | sp91_scene_1788 | — | 0 |
| `sp91_scene_1788` (3308) | — | — | 0 |
| `sp91_scene_1789` (3324) | sp91_scene_1792 | — | 0 |
| `sp91_scene_1790` (3363) | sp91_scene_1792 | — | 0 |
| `sp91_scene_1791` (3402) | sp91_scene_1792 | — | 0 |
| `sp91_scene_1792` (3437) | sp91_scene_1793, sp91_scene_1794, sp91_scene_1795 | — | 0 |
| `sp91_scene_1793` (3540) | sp91_scene_1796 | — | 0 |
| `sp91_scene_1794` (3589) | sp91_scene_1796 | — | 0 |
| `sp91_scene_1795` (3637) | sp91_scene_1796 | — | 0 |
| `sp91_scene_1796` (3686) | — | — | 0 |
| `sp91_scene_1797` (3720) | sp91_scene_1800 | — | 0 |
| `sp91_scene_1798` (3757) | sp91_scene_1800 | — | 0 |
| `sp91_scene_1799` (3784) | sp91_scene_1800 | — | 0 |
| `sp91_scene_1800` (3811) | sp91_scene_1801, sp91_scene_1802, sp91_scene_1803 | — | 0 |
| `sp91_scene_1801` (3881) | sp91_scene_1804 | — | 0 |
| `sp91_scene_1802` (3932) | sp91_scene_1804 | — | 0 |
| `sp91_scene_1803` (3961) | sp91_scene_1804 | — | 0 |
| `sp91_scene_1804` (4006) | — | — | 0 |
| `sp91_scene_1805` (4066) | sp91_scene_1808 | — | 1 |
| `sp91_scene_1806` (4110) | sp91_scene_1808 | — | 1 |
| `sp91_scene_1807` (4147) | sp91_scene_1808 | — | 1 |
| `sp91_scene_1808` (4192) | sp91_scene_1809, sp91_scene_1810, sp91_scene_1811 | — | 1 |
| `sp91_scene_1809` (4309) | sp91_scene_1812 | — | 0 |
| `sp91_scene_1810` (4356) | sp91_scene_1812 | — | 0 |
| `sp91_scene_1811` (4397) | sp91_scene_1812 | — | 0 |
| `sp91_scene_1812` (4439) | — | — | 1 |
| `sp91_scene_1813` (4481) | sp91_scene_1816 | — | 0 |
| `sp91_scene_1814` (4527) | sp91_scene_1816 | — | 0 |
| `sp91_scene_1815` (4568) | sp91_scene_1816 | — | 0 |
| `sp91_scene_1816` (4601) | sp91_scene_1817, sp91_scene_1818, sp91_scene_1819 | — | 0 |
| `sp91_scene_1817` (4649) | sp91_scene_1820 | — | 0 |
| `sp91_scene_1818` (4688) | sp91_scene_1820 | — | 0 |
| `sp91_scene_1819` (4724) | sp91_scene_1820 | — | 0 |
| `sp91_scene_1820` (4768) | — | — | 0 |
| `sp91_scene_1821` (4802) | sp91_scene_1824 | — | 0 |
| `sp91_scene_1822` (4839) | sp91_scene_1824 | — | 0 |
| `sp91_scene_1823` (4868) | sp91_scene_1824 | — | 0 |
| `sp91_scene_1824` (4901) | sp91_scene_1825, sp91_scene_1826, sp91_scene_1827 | — | 0 |
| `sp91_scene_1825` (4978) | sp91_scene_1828 | — | 0 |
| `sp91_scene_1826` (5033) | sp91_scene_1828 | — | 0 |
| `sp91_scene_1827` (5092) | sp91_scene_1828 | — | 0 |
| `sp91_scene_1828` (5143) | — | — | 0 |
| `sp91_scene_1829` (5159) | sp91_scene_1832 | — | 0 |
| `sp91_scene_1830` (5190) | sp91_scene_1832 | — | 0 |
| `sp91_scene_1831` (5221) | sp91_scene_1832 | — | 0 |
| `sp91_scene_1832` (5260) | sp91_scene_1833, sp91_scene_1834, sp91_scene_1835 | — | 0 |
| `sp91_scene_1833` (5347) | sp91_scene_1836 | — | 0 |
| `sp91_scene_1834` (5419) | sp91_scene_1836 | — | 0 |
| `sp91_scene_1835` (5477) | sp91_scene_1836 | — | 0 |
| `sp91_scene_1836` (5557) | — | — | 0 |
| `sp91_scene_1837` (5574) | sp91_scene_1840 | — | 0 |
| `sp91_scene_1838` (5605) | sp91_scene_1840 | — | 0 |
| `sp91_scene_1839` (5630) | sp91_scene_1840 | — | 0 |
| `sp91_scene_1840` (5660) | sp91_scene_1841, sp91_scene_1842, sp91_scene_1843 | — | 0 |
| `sp91_scene_1841` (5720) | sp91_scene_1844 | — | 0 |
| `sp91_scene_1842` (5751) | sp91_scene_1844 | — | 0 |
| `sp91_scene_1843` (5789) | sp91_scene_1844 | — | 0 |
| `sp91_scene_1844` (5838) | — | — | 0 |
| `sp91_scene_1845` (5858) | sp91_scene_1848 | — | 0 |
| `sp91_scene_1846` (5889) | sp91_scene_1848 | — | 0 |
| `sp91_scene_1847` (5920) | sp91_scene_1848 | — | 0 |
| `sp91_scene_1848` (5955) | sp91_scene_1849, sp91_scene_1850, sp91_scene_1851 | — | 0 |
| `sp91_scene_1849` (5995) | sp91_scene_1852 | — | 1 |
| `sp91_scene_1850` (6033) | sp91_scene_1852 | — | 1 |
| `sp91_scene_1851` (6084) | sp91_scene_1852 | — | 1 |
| `sp91_scene_1852` (6139) | — | — | 1 |
| `sp91_scene_1853` (6154) | sp91_scene_1856 | — | 0 |
| `sp91_scene_1854` (6195) | sp91_scene_1856 | — | 0 |
| `sp91_scene_1855` (6238) | sp91_scene_1856 | — | 0 |
| `sp91_scene_1856` (6265) | sp91_scene_1857, sp91_scene_1858, sp91_scene_1859 | — | 0 |
| `sp91_scene_1857` (6348) | sp91_scene_1860 | — | 1 |
| `sp91_scene_1858` (6425) | sp91_scene_1860 | — | 1 |
| `sp91_scene_1859` (6475) | sp91_scene_1860 | — | 0 |
| `sp91_scene_1860` (6529) | — | — | 2 |

### sp_d1.rpy — 10 labels, 12 jumps, 0 calls, 1 fade_fx

| label (line) | jump | call | $ fade_fx |
|---|---|---|---|
| `sp_d1` (4) | — | — | 0 |
| `sp_d1_scene_1700` (10) | sp_d1_scene_1725, sp_d1_scene_1726, sp_d1_scene_1727 | — | 0 |
| `sp_d1_scene_1725` (43) | sp_d1_scene_1728 | — | 0 |
| `sp_d1_scene_1726` (82) | sp_d1_scene_1728 | — | 0 |
| `sp_d1_scene_1727` (121) | sp_d1_scene_1728 | — | 0 |
| `sp_d1_scene_1728` (169) | sp_d1_scene_1729, sp_d1_scene_1730, sp_d1_scene_1731 | — | 1 |
| `sp_d1_scene_1729` (266) | sp_d1_scene_1732 | — | 0 |
| `sp_d1_scene_1730` (314) | sp_d1_scene_1732 | — | 0 |
| `sp_d1_scene_1731` (366) | sp_d1_scene_1732 | — | 0 |
| `sp_d1_scene_1732` (388) | — | — | 0 |

### sp_l1.rpy — 1 labels, 0 jumps, 1 calls, 4 fade_fx

| label (line) | jump | call | $ fade_fx |
|---|---|---|---|
| `sp_l1` (2) | — | overlay_screen("overlay",  "A tsundere event occurred!", isUseBlur=False, text_mode="orange") | 4 |
