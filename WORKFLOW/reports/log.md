# Журнал решений ZnT1

## 27.12.2026 · Переходы от eb9dc2d

ERROR / FIXED — прямая ветка 309 пропускала 310–313. Возвращена к общему входу 310, проверена в SDK. ERROR / FIXED — у Кирхе после перезапуска выбиралась 1535 вместо 1544. Состояние генератора extra включено в сохранение и сравнение QA. Повторно проверены все шесть маршрутов. [Разбор](qa/release_routes/branch_paths.md).

## 27.12.2026 · Ветвления от 8351e69

ERROR / FIXED — порядок ответов в 18 меню главы 1 и двух меню sp_l1. Перечень и результаты приведены в [протоколе](qa/release_routes/branch_parity.md). MISMATCH_JA / RECONCILE — цели 30, 31, 156, 414, 452, 453, 465, 1132. Японские строки оставлены без изменений. WARNING / ??? — будущие случайные меню Кирхе различаются после перезапуска.

## 27.12.2026 · P0 от d6cb3a5

[Проверка маршрутов, сохранений и видео](qa/release_routes/README.md). ERROR / FIXED — восстановлен movie(1) во всех шести финалах, подключены оригиналы ZERO и ZEROED с t1 и t32. По просьбе пользователя убрана задержка t1. Воспроизведение ZERO 1,000–91,535 с и ZEROED 0–129,5 с с плавным появлением и исчезновением рамок. ERROR / OPEN — бой 15→16 отсутствует. WARNING / ??? — титр 1141 и фон 1150 в 426, 624, 867, 939 недоступны, остаётся размытие. Входы в пять бонусных эпизодов из системного меню не подтверждены. Источник JA сохранён.

## 27.12.2026 — P0 от 1294bfa

Диспетчеры карт, прямые выходы к эпилогам, титры и монтаж 426 разобраны в [P0.md](qa/visual_edges/P0.md). PROVISIONAL для хвостов карты 483 и размытия 1150. Открыты текст 1141, отдельные входы к предтитровым эпизодам и movie(1), совместимость сохранений внутри изменённых веток, бой 15→16 и ранний Leave. Исходные JA и переводы не изменялись.

## Проверка механики и графики PS2

* ERROR → FIXED. В режиме оригинала hit и blow сдвигали чёрную заливку за границу экрана. Тряска перенесена внутрь рамки. На 48 кадрах Ren’Py боковые поля и рамки неподвижны.
* ERROR → FIXED. Сверка начислений, проверок специальных сцен и моментов появления персонажей приведена в qa/likes.md, qa/special.md и qa/sprite_timing.md. Ручная правка Кирхе dd02235 сохранена (USER DECISION).

## 2026-12-20 — каталог графики и два режима

- ERROR / FIXED. Внутренние прозрачные поля border.png давали чёрный зазор. Рамки подогнаны по видимому краю. См. [проверку режимов](qa/2026-12-20_artwork.md).
- ERROR / FIXED. В image_id_map уточнены 13, 94, 96 и заменены заглушки 115, 116, 161, 205, 217, 218, 787. Для 787 сохранено соответствие основной позе 786. По сравнению с исходными изображениями уточнены записи sprite_id_map 775, 777, 779, 781, 786, 788, 792, 794, 808, 810. Старые названия 88 и 273 сохранены как допустимые варианты.
- PASS / PRESERVED — JA. Добавленные PNG 394, 398, 414, 418 и нейтральный si 2.webp проверены по блокам выражений. Для 500 используется предоставленный WebP из RealESRGAN_x4plus, в оригинале — SCENEDAT 500. Временная замена не требуется.

## 2026-12-20 — сверка трёх замен спрайтов с PS2

- ERROR / FIXED. SCENEDAT 768 показывает Генриетту с нахмуренными бровями и открытым ртом в позе 1. Исправлены два показа sad в сцене 260 (голоса 559 и 560) и scared в сцене 429 (271). После них в сцене 260 следует 770 (561), оставлено sad.
- PASS / PRESERVED — JA. Добавленные пользователем g 2 angry и g 2 sad соответствуют изображениям 570 и 572. Сравнение лиц с пятью вариантами блока 566 подтвердило оба соответствия. Предыдущий вопрос о трёх заменах закрыт.
- WARNING / ???. В ряде других сцен команды PS2 остались комментариями без постановки спрайтов, например +768 перед ch12_h_008 и +570 перед ch21_g_004. Проверка загрузки отдельных файлов не подтверждает полноту постановки этих сцен.

## 2026-12-20 — полные маршруты из New Game

- ERROR / FIXED. После главы 16 игра открывала главу 17 и падала на pause. В исходнике 13, 17 и 25 завершаются setClear и syssave. Устранены переходы 12→13, 16→17 и 24→25, добавлен переход на общий финальный экран.
- ERROR / FIXED. В 11_5, 17_2 и 18_4 вызовы неопределённой функции pause заменены оператором Ren’Py. В 8_2 три вызова неопределённой se_fx дублировали play sound sfx_0059, play sound sfx_0095 и stop sound. Сохранены штатные команды.
- ERROR / FIXED. В 1_1 исправлено согласование I thoughts → I think в выборе и ответе. Ключи обоих переводов и тесты обновлены.
- WARNING / ???. Для g 2 angry, g 2 sad, h 2 scared нет соответствующих файлов в images/chara. Движок выводит базовые позы. Нужна проверка исходных изображений перед добавлением вариантов.

## 2026-12-20 — выход с карты и финал

- ERROR / FIXED. В ch2_5 Leave увеличивал глубину стека с 0 до 1. После game_end игрок возвращался на карту. Для ch2_4, ch2_5, ch3_2, ch4_2, ch4_4 и ch10_446 выход явно использует jump. Визиты сохраняют call. Локальный Ren’Py 8.6.3 nightly, qa_map_exit прошёл на обеих картах главы 2 с переходом к финалу через Jump.
- WARNING / FIXED. Вместо сообщения о неполном переводе выводится благодарность. Оба теста chattention прошли. Существующие японские строки сохранены.
- ERROR / FIXED. В ch5_3 (540, 550) и ch5_8 (142) восстановлено совпадение с ключами Miss обоих языков. В RU dialogs (29595, 29697) по chapter_03 (1061–1062, 1159) завершена оговорка и восстановлен вопрос о том, кто собирается бежать.

Файл дополняется, не переписывается. Формат записи: дата / сигнал →
CLASSIFICATION → INVESTIGATION → DISPOSITION. Кириллица и японский — только в
файлах, не в аргументах команд.

---

## 2026-11-30 — приведение архитектурных ссылок к фактической структуре проекта

**DETECT.** `AGENTS.md` и скиллы указывали на старую архитектуру: `ps2_source/`,
`references/`, `reports/`, `game/`, `wav_source/`; каталогов с такими именами в
корне проекта нет. Дерево источников описывало внешний архив и числа, не
соответствующие этому проекту.
**CLASSIFICATION.** `ERROR` (инструкция ссылается на несуществующие пути;
исполнение по ней невозможно).
**INVESTIGATION.** Фактическая структура: JA-канон —
`SOURCE/converted_resourses/text/{chapters,events_full,scripts}/` (32/32/1920
файлов); справочники — `WORKFLOW/references/`; отчёты — `WORKFLOW/reports/`;
перевод — `TRANSLATION/`; игра — `RENPY_GAME/game/`; утилиты — `tools/` (регистр
в git — нижний). Ранее `WORKFLOW/reports/` и `RENPY_GAME/game/PROMTS.md`
отсутствовали, поэтому созданы.
**DECIDE.** Пути в документах приведены к фактической структуре этого проекта;
правила портирования зафиксированы в документах самого проекта.
**EDIT.** Массовая замена путей в `AGENTS.md` и 21 файле скиллов; переписано
дерево §2; добавлен `WORKFLOW/reports/.gitkeep` и `RENPY_GAME/game/PROMTS.md`;
скилл `ps2-extraction` переформулирован под этот проект.
**RECHECK.** Повторный скан: `ps2_source/`, `wav_source/`, двойных префиксов и
`text/text/` — 0; все новые пути существуют; мусорных артефактов нет.
**DISPOSITION.** `FIXED`.
**RECORD.** Старые имена (`ps2_source/`, `references/`, `reports/`, `game/`,
`wav_source/`) более не используются в документах; в старых отчётах они могут
встречаться как исторические и не переписываются.

**EDIT (утилиты).** Константы путей переведены на фактическую структуру в 29
скриптах `tools/` (включая `check_project.py`, `task_board.py`, `agent_workflow.py`,
`audio_converter.py` и медиа-утилиты). **RECHECK.** `check_project --no-report` —
`RESULT: OK` (1567 labels, 15807 voices); `py_compile` всех утилит — rc=0;
`task_board status` работает. **DISPOSITION.** `FIXED`.

## 2026-11-30 — переименование id-заглушек картинок в осмысленные имена

**DETECT.** В скриптах 82 файлов использовались заглушки `SCENEDAT.BIN_00000NNN.TM2_0000`
(десятичный id PS2 вместо имени), хотя на диске лежат именованные `.webp` с подтверждённой
пиксельной сверкой (Suffix `si_bag`, `s_dog`, `ha_crying` и др. — прецеденты коммитов
`1b5a6fb`/`9209469`).
**CLASSIFICATION.** `ERROR` (заглушка там, где доказано имя) + `WARNING` для 25 пар с
малым отрывом от второго кандидата (`gap < 0.5`).
**INVESTIGATION.** `tools/match_image_stems.py`: 207 десятичных стемов в `images/{bg,cg}` против
202 именованных webp; два прохода (миниатюры 128×96 → полный размер 640×448), метрика RGB MAE.
206 стемов имеют сильную пару (MAE ≤ 5), из них 156 реально используются в скриптах.
Контрольная проверка метода: 165→`s_dog`, 217→`si_bag`, 218→`si_bag_2`, 272→`ha_crying` —
совпало с ранее принятыми решениями. Взаимно-однозначность 156 имён — 156 уникальных имён.
**DECIDE.** Переименовать все 156 используемых пар. 25 пар с `gap < 0.5` помечены
`PROVISIONAL` в `notes` справочника (переименование не заблокировано: UNCERTAINTY ≠ STOP).
Оставить без переименования: `id(1151)`, `id(1142)` (нет ассетов), `id(786)` (нет строки в
справочнике), `id(66)` в QA-тесте (нет строки в справочнике).
**EDIT.** `tools/apply_stem_naming.py --apply`: заполнено 155 строк `image_id_map.csv` (id 66
в справочнике отсутствует), добавлено 153 объявления `image bg/cg` в `definitions.rpy`;
`tools/replace_bg_placeholders.py --apply` (расширен на форму `SCENEDAT.BIN_…`): 1468 замен
в 82 `.rpy`; исправлены 11 комментариев с устаревшим словом «заглушка».
**RECHECK.** `check_project.py` — `RESULT: OK` (errors=0); `check_renpy_syntax.py` (весь проект)
— OK; `check_placeholders.py` — OK (2 незаполненных id в справочнике);`syntax` после правки
комментариев — OK. Осталось 13 незаполненных заглушек (только бездоказательные).
Сборка Ren'Py SDK недоступна на Windows-хосте (только в devcontainer) — оговаривается в отчёте.
**DISPOSITION.** `FIXED` (25 пар — `PROVISIONAL`, требуют повторной сверки при появлении
архива PS2).
**RECORD.** Доказательная таблица — `WORKFLOW/reports/image_stem_match.md`; остатки —
`WORKFLOW/reports/bg_placeholders.md`; итог — `WORKFLOW/reports/stem_rename.md`.

## 2026-11-30 — лестница доказательств в `image-naming`

**DETECT.** После задания «переименуй все `id(K)`» остались заглушки: скилл
позволял остановиться на пустой строке `filename`, а комментарии с `id(K)` не были
охвачены. **CLASSIFICATION.** `ERROR`.
**INVESTIGATION.** Проверены все четыре доступных источника: `image_id_map.csv`
(строки 1142/1151 пустые), `events_full` (только числовой `image=+K`, SET-токенов
нет), именованные ассеты на диске (отсутствуют), перекрёстные ссылки (нет).
**DECIDE.** `id(K)` допустим только после всех четырёх шагов и с `???` + причиной;
комментарии не исключение.
**EDIT.** Скилл `image-naming` обновлён; в `chapters/4/script-ch4_5.rpy` три
комментария с `id(1151)/id(1142)` заменены на `???` с причиной.
**RECHECK.** `rg "id([0-9]+)" RENPY_GAME/game --glob '*.rpy'` — 0 совпадений.
**DISPOSITION.** `FIXED`.
**RECORD.** Формулировка «не трогал» без перечня исчерпанных источников
недостаточна.

## 2026-11-30 — закрытие оставшихся `id(K)` (сверка после правок второго агента)

**DETECT.** После коммитов `ea3e01c`/`59b9577`/`f4721e0` остались мои незакоммиченные
правки: 2 вызова `show_sprites` в `ch8_2` с тем же стемом `787`, строка `787` в
`sprite_id_map.csv` всё ещё «ORIGINAL placeholder», два `id(66)` в комментариях QA-теста,
а отчёт `stem_rename.md` описывал уже неактуальное состояние.
**CLASSIFICATION.** `ERROR` (неполное применение решения).
**INVESTIGATION.** Сверка с коммитом `f4721e0` (там `787 → h 2` применён только в
`ch8_1`), с правилом `sprite_id_map.csv` (`block 786 pos1` = имя базы `h 2`), с
лестницей доказательств для id 66 (нет строки, SET-токенов, ассета и перекрёстной ссылки).
**DECIDE.** Донести токен `h 2` до `ch8_2` и справочника; `id(66)` заменить на `???`
с причиной; отчёт привести к итоговому состоянию; зафиксировать пары в
`sprite_tag_map.csv` и починить пути в `rename_sprite_tags.py`.
**EDIT.** 2 вызова в `ch8_2`, строка `787` справочника, 2 комментария QA-теста,
`stem_rename.md`, `sprite_tag_map.csv`, `tools/rename_sprite_tags.py`.
**RECHECK.** `replace_bg_placeholders.py` — `placeholders in scripts: files=0 … unmapped=0`;
`rename_sprite_tags.py` (dry-run) — старый токен не встречается; `check_project.py` —
`RESULT: OK`; `check_renpy_syntax.py` — OK.
**DISPOSITION.** `FIXED`.
**RECORD.** Итог — `WORKFLOW/reports/stem_rename.md`, `WORKFLOW/reports/sprite_rename.md`.

## 2026-11-30 — проверка четырёх замечаний: dele/overlay/persistent/BGM + NameError tndl_shown

**DETECT.** Пользователь: (1) «в ch1_10 точно ли есть dele?», (2) overlay
«A tsundere event occurred!» в tun/dele, (3) `saito_sympathy` в persistent,
(4) музыка заново проигрывается после каждого выбора в `sp90.rpy`; отдельно —
`NameError: tndl_shown` при возврате из extra-сцены.

**CLASSIFICATION.** (1) `PASS` + `WARNING` (устаревший комментарий о слотах 1..5);
(2) `PASS`; (3) `ERROR` (9 мусорных ключей), служебные `_`-ключи — `PRESERVED —
FUNCTIONAL`; (4) `ERROR`; runtime — `ERROR`.

**INVESTIGATION.** Канон dele — `SCENE_0003.txt:2551–2585` + `ch1_10.rpy:23–28`,
все 6 слотов мапятся в `sympathy.rpy:653–671` и лейблы существуют. Противоречие
«Луиза ушла / не ушла» есть в JA (`chapter_02:2836`) — править нечего. Overlay
зафиксирован решением пользователя 2026-10-31 (`routes.md:393–394`).
`game/saves/persistent`: 40 ключей, 9 посторонних (`saito_sympathy`, 6 классических
`*_sympathy`, `dialogueBoxOpacity`, `nameboxOpacity`); ни один не читается кодом
и `.rpyc`. BGM: 1471 `play music` в 93 файлах; `if_changed=True` подтверждён в
`renpy/audio/music.py:44,86–90`. NameError: `renpy.call()` прерывает текущий
Python-блок, поэтому `$ tndl_shown = tndl_call_extra(...)` не выполняет присваивание.

**DECIDE.** (1) оставить как канон /(2) оставить по решению пользователя /(3) удалить
только 9 ключей /(4) заменить все `play music` на хелпер с `if_changed` /
runtime — выставить флаг внутри `tndl_call_extra()` до `renpy.call()`.

**EDIT.** `scripts/features/bgm_helper.rpy` (новый), 93 `.rpy` в `chapters/`
(1471 замена), `sf_effect.rpy`, `portrait_choises.rpy`, `sympathy.rpy`
(`default tndl_shown`, флаг до вызова), `persistent_cleanup.rpy` (новый),
`qa_testcases.rpy` (2 регрессионные проверки), отчёт `consistency_review_2026-11-30.md`.

**RECHECK.** `play music` в `chapters/` — 0; `check_project.py` — `RESULT: OK`;
`renpy.exe … compile` — rc=0. QA-сьюты не прогонялись (локально SDK 8.5.2).

**DISPOSITION.** (3)(4)(runtime) — `FIXED`; (1)(2) — `PRESERVED — JA / USER DECISION`.
**RECORD.** `WORKFLOW/reports/consistency_review_2026-11-30.md`. **OPEN.** Прогнать
`qa_routes` на SDK 8.6.2; `???` — поправить устаревший комментарий в `ch1_10.rpy:13–15`.

## 2026-11-30 — перепроверка всех частей после правок

**DETECT.** Запрос «перепроверь все части»: весь проект после замены BGM,
чистки persistent и правки `tndl_shown`.
**CLASSIFICATION.** Регрессий нет; найдены унаследованные долги.
**INVESTIGATION.** Прогнаны `check_project.py`, `check_renpy_syntax.py`,
`check_placeholders.py`, `check_assets.py`, `check_voice_transcriptions.py`,
`renpy_gui_smoke.py precheck`, типографика RU/JA/EN и компиляция SDK; отдельным
скриптом проверены 1471 вызов `play_bgm` (30 треков, все с `define audio` и
`.ogg`), 14 дата-гейтов (`calls == if`), один `default tndl_shown`, 4 вызова
`renpy.music.play` — все с `if_changed`. EN-типографика: 1246 `ELLIPSIS` в
34 файлах, но **0** на строках, изменённых в этой сессии (сверка по номерам
строк отчёта) — значит finding унаследован, в т.ч. эталонные главы 0/1.
**DECIDE.** Регрессии не исправлять (их нет); унаследованное не трогать без
отдельного решения, эталоны 0/1 не переписывать.
**RECHECK.** Все проверки зелёные, compile `rc=0`.
**DISPOSITION.** `PASS` для всех частей; EN-эллипсисы и `VOICE_NOT_IN_MAP` —
`PRESERVED — CANON / LEGACY`; 4 `play music` в REMARK — `PRESERVED — FUNCTIONAL`;
2 ID без filename — `PRESERVED — FUNCTIONAL`.
**RECORD.** `WORKFLOW/reports/all_parts_recheck_2026-11-30.md`. **OPEN.** `qa_routes`
на SDK 8.6.2; массовая замена `...` → `…` — отдельным согласованием.

## 2026-11-30 — массовая замена `...` → `…` в EN (согласовано пользователем)

**DETECT.** 1244 ELLIPSIS в 33 файлах `chapters/` (по `--lang en`).
**CLASSIFICATION.** `ERROR` типографики; при замене выявлена коллизия с уже
существующими `…`-строками (26 EN-строк), грозящая E11 и потерей перевода.
**INVESTIGATION.** Сверка пар old/new в обоих `tl/`: 3 строки с идентичными
переводами, 23 с разными. У 7 из 23 количество нетегированных вхождений в
скрипте >2, сопоставление old → сцена ненадёжно.
**DECIDE.** 3 объединить; 23 развести невидимыми тегами `{#ellip_NNN_a/b}`;
7 объединить с фиксацией первого перевода и явным перечислением отвергнутых
вариантов. JA-`new` не редактировались.
**EDIT.** 1244 строки EN, 1155 `old` в каждом языке, 8 селекторов QA,
2 пункта меню в `sp_l1.rpy`; удалено 10 дублей `old/new` на язык.
**RECHECK.** EN ELLIPSIS = 0; `check_project.py` `RESULT: OK` (E11=0, E4/E5
закрыты); RU/JA типографика OK; компиляция `rc=0`.
**DISPOSITION.** `FIXED`. **RECORD.**
`WORKFLOW/reports/en_ellipsis_replacement_2026-11-30.md`. **???** — для `…No.`
в исходных переводах противоречие `Нет/Да` и `いい/うん` (не следствие правки).
**OPEN.** 2 `BRACKET_THOUGHT` в `ch8_2.rpy` (другое правило); 54 старых точки
в REMARK (вне скоупа проверки EN-глав).

## 2026-12-25 — скриптовые соответствия после 63aec8d / 57e08bb

**DETECT.** Сверка скриптов с JA-источником и `ps2_images.csv`: 9 CG-вызовов
1920×1344 без `type="cg"` (5 `sky_night`, 4 `l_seat_4`), полностью пропущенные
фоны/BGM в `ch6_1` (сцены 344–359, 1429–1448) и t15 в `ch6_3:231`, пропущенный
стартовый фон/BGM в `ch8_1`/`ch11_1` (в `ch11_1` t4 вместо t29), пропущенная
пауза на ночном переходе `ch10_3:1031`, повреждённая строка многоточия
`ch20:421` с расхождением `old`, пробельная строка в `tl/russian/screens.rpy`.
**CLASSIFICATION.** `ERROR` в каждом пункте (отклонение от source / дефект
парсинга), не `WARNING`.
**INVESTIGATION.** Сопоставление `[BG stage image=+K]`, `[BGM bgm play=+K]` и
`[voice N]` с вызовами `fade_fx`/`play_bgm`/`new_music`/`voice`; размеры
изображений из `ps2_images.json`; запуск `qa_natural` по всем шести маршрутам
до и после правок. Эталонные главы 0–1 и сцена 1063 (`PRESERVED — FUNCTIONAL`)
не изменялись.
**DECIDE.** Восстановить пропущенные вызовы по канону, привести CG-масштаб к
`type="cg"`, синхронизировать `old` в обоих `tl/`, JA-`new` не трогать.
**EDIT.** 13 файлов `chapters/`, `tl/japanese/dialogs.rpy`,
`tl/russian/dialogs.rpy`, `tl/russian/screens.rpy`; отчёт
`WORKFLOW/reports/qa/2026-12-25_script_cues.md`.
**RECHECK.** Расхождений CG-типа 0; `check_project.py` `RESULT: OK`;
типографика EN/RU и синтаксис OK; SDK compile rc=0; `qa_natural` 6/6 и обход
карт, `qa_special`, `qa_likes`, `qa_shake`, `qa_i18n_live`, `qa_map_exit`,
`qa_all_chapters` — PASSED.
**DISPOSITION.** Все пункты `FIXED`. **RECORD.**
`WORKFLOW/reports/qa/2026-12-25_script_cues.md`.


## 2026-12-26 - FX music and PS2 script cues

ERROR / FIXED: repeated BGM stops, missing stage/event/audio changes, CG timing and sprite cleanup. The 4-second stop in ch1_8 is now an FX argument. PRESERVED: intentional classroom in ch2_2. WARNING / ACCEPTABLE ADAPTATION: scene 426 maps three stage IDs to one ruined square. See [audit and checks](qa/2026-12-26_music_and_cues.md).

## 2026-12-26 - Standalone BGM review

ERROR / FIXED: PS2 stop timing (including reference ch1_8), openings 9/10, stage IDs 10 and 94, repeated scene intros at 21_2 and 22_2 through 22_4. Removed unreachable FX tails after final jumps in 14_2, 14_3 and 21_3. WARNING / FIXED: adjacent FX and redundant branch requests. See [all 204 decisions](qa/2026-12-26_bgm_calls.md).

## 2026-12-26 - CG and white-layer timing

ERROR / FIXED: PS2 white overlay timing, chapter 17 scene 689, false CG cues in scene 430, vibration and theatre transitions. WARNING / FIXED: holds, duplicate images across jumps and sprite clears. See [visual audit](qa/2026-12-26_cg_transitions.md).

## 2026-12-26 - In-game frame review

ERROR / FIXED. Empty dialogue box during the chapter 17 shake, outgoing flashes (5 theatre, 11 cafe), and chapter 23 CG holds. Use window auto hide None before the shake and its Ren'Py equivalent in FX. Start the regression test through New Game to avoid a menu overlay.
Final capture at about 20 Hz (427 samples). Reviewed contact sheets and compared consecutive PNG hashes. Chapter 17 white plateau 2456-2906 ms, then ready_to_blow and dialogue. Chapter 11 keeps the cafe. Chapter 5 returns to the theatre. Chapter 23 identical samples at 556-2506 and 3056-5006 ms confirm two approximately 2 s holds without a box. Test jumps isolate scenes, not their entry routes.
Chapter 17 pipeline, project check (0 errors, 311 warnings), SDK compile and qa_cg_transitions (12 assertions) passed.

## 2026-12-26 P0 stage order

ERROR / FIXED. Scene 344 title and music stop, missing event changes in 1582, 1639, 1694, 1770, 1841, 1842, 1843, 1849, 1851, 1858, 1859. See qa/2026-12-26_stage_windows.md for PS2 evidence, test results and open coverage. PROVISIONAL timing for localized title helper. CANDIDATE / ??? for unresolved rows in qa/stage_windows.csv.

## 2026-12-26 P0 — главы 2 и 11

ERROR / FIXED — 99, 130, 1043, 467–471, 1179, 1901, 1903, 1910 и четыре входа в карты. В 1179 возвращена неозвученная реплика Харуны по L1477 без правок существующих японских строк. PASS / FALSE POSITIVE — 82, 106, 125, 1049. WARNING / USER DECISION — 81, оставлен класс. Подробности и незакрытые сигналы в qa/2026-12-26_routes_2_11.md и qa/stage_edges.csv.

## 2026-12-26 — межсценовые переходы, часть 1

ERROR / FIXED — 36 исходных путей в главах 6, 10, 21, 28 и extra. Список сцен, обоснование и PROVISIONAL для vibrate(1) в 1850 записаны в qa/2026-12-26_edges215.md.

## 2026-12-26 — межсценовые переходы, часть 2

ERROR / FIXED — выход из театра через 1138, 1143, 1148, 1153, 1158, 1163 к 342. Из исходных 215 путей затронуты ещё 6. WARNING / PRESERVED — FUNCTIONAL для 1046 → 1048. Решения по всем строкам в qa/edge_review_215.csv. Подсчёт первой порции уточнён по ключам.

### 2026-12-27. Визуальные переходы P0

ERROR / FIXED. Сцена 8, неверный CG перед 10791. Сцены 49, 1245, 1249, 1255 и 1251, ночные варианты днём. Фоны карт 49, 157, 225, 251, 446 сверены с moveInit. Для 314 восстановлены три разных посещения вместо принудительных пяти. Использовано текстовое меню без портретов. Совместимость старых сохранений внутри 314 требует проверки.
ERROR / FIXED. Времена затемнения и переходы по списку qa/visual_edges/windows.csv, включая 1134, 1139, паузы и мысль в 426. WARNING / ???. Титульные кадры 1150 и 1141 сцены 426 не восстановлены. Открытые переходы, карты и ограничения перечислены в qa/visual_edges/README.md.

### 2026-12-27. P0, сохранения и настройки

ERROR / FIXED. У тестовых слотов совпадали имена в game/saves и --savedir. Изолированы оба каталога. Нормализовано представление пути .rpyc. Сохранённый экран qa_natural_buttons больше не вызывает qa_pick без драйвера.

PASS / PRESERVED — FUNCTIONAL. Загружены 12 слотов до появления zero_extra_rng, подтверждены шесть концовок. Проверены откат ответов и карты 314, загрузка quick и auto, профиль и новая игра. [Протокол](qa/release_routes/persistence.md).

WARNING / USER DECISION. Отсутствуют флаги SetClearFlag для 430, 548, 669, 770, 902, 1008. Gallery, Music и Scene Select не работают. Условия открытия контента требуют проверки на PS2. Вынесено в отдельные пункты.

### 2026-12-27. Постоянные отметки концовок

ERROR / FIXED. По решению пользователя для 430, 548, 669, 770, 902, 1008 добавлен общий учёт в game_end через persistent.completed_routes. Пройдены шесть маршрутов из старых слотов и повтор Луизы, проверены старый профиль и перенос без слотов. [Протокол](qa/release_routes/persistence.md). Карта и интерфейс отложены до согласования.

## 2026-12-27 — P0, звук

ERROR / FIXED. По events_full, SCENE и корреляции STV восстановлены 5542, 0 и отдельный 5591, разделены дубли 4382–4387 и 8299/8303. В карту добавлено 1159 строк. В прологе восстановлено ожидание 5016–5018 и 500 мс. Семь заменителей waitSEStop в сценах 29, 1013, 1224, 1228, 1249 и дважды 82 заменены ожиданием канала. SE 58 уже зарегистрирован. Повторное определение убрано. JA и переводы сохранены.

CANDIDATE / ???. Неполные совпадения JA, говорящие, немые реплики, динамика BGM/SE между сценами, прерывание ожиданий при пропуске и слышимость остаются открыты. Подробности и доказательства в qa/release_audio/README.md.

## 2026-12-27 — сверка SE0 и SE1

ERROR / FIXED. Восстановлены восемь из 13 вызовов щебетания, другие пропуски SE0, удалены три повтора дверей. Исправлен канал 304 остановок, добавлены 33 повторных установки фона с if_changed. Привязки, оговорки и тесты в qa/release_audio/SFX.md. CANDIDATE / ??? — 104 сброса без прямой привязки и время прерывания SE в 1035.

## 2026-12-27 — P0, повторная сверка маршрутов

ERROR / FIXED. Сцены 62, 1255, 335, 538, 1008, десять подписей солдат и момент проверки маршрута в qa_natural. RECONCILE / ??? — расхождения JA и тайминги в qa/release_audio/FOLLOWUP.md. Японские строки не изменены.


27.12.2026. [Проверка спрайтов](qa/release_visual/README.md) охватила шесть маршрутов в двух режимах. Исправлено 65 вызовов в главах 1, 2, 3 и 5. Полная сверка открыта. ERROR / FIXED — порядок персонажей и позы +530, +808, +810. Остаточный аудит звука перенесён в P1.


28.12.2026. [Визуальный аудит](qa/release_visual/closure/README.md). Исправлены 533 вызова постановки персонажей, 3 назначения BG/CG и 2 сцены с тряской. Устранено наследование старых спрайтов поверх новой CG при dissolve. В обоих режимах пройдены шесть маршрутов. Остались 92 кандидата и непроверенные сочетания веток. ERROR / FIXED. В сцене 81 сохранено решение пользователя. Неподтверждённые случаи перечислены в disposition.csv.

## 28.12.2026 — P0. Визуальные события

28.12.2026. [Итог визуальной проверки](qa/release_visual/final/README.md). Пройдены 12 сценарных прогонов и обход ветвлений в обоих режимах. Из 92 кандидатов исправлена 91 позиция, в сцене 771 сохранена раздельная постановка. Границы сравнения с PS2 указаны в отчёте. В 27 частях исправлены постановка, эмоции и наследование. Для 357, 359, 361 используется оригинал в обоих режимах. В 81 оставлен класс. Оригинальный текст не изменён.

- 28.12.2026 P1. [Реестр и решения](qa/release_translation/README.md) — 51 talk, 22 EN и 23 RU исправлены. Восстановлены прощание, погоня, сокращение имени и категоричность вывода Сайто. RECONCILE — пол говорящего в сцене 0005 по одной реплике не установлен. При компиляции обновлён локальный persistent, далее только копия проекта.

- 28.12.2026 P1. Пользователь утвердил естественную адаптацию sp_l1 без сравнения блюда с книгой. Сохранить границы реплик. В sp91 синхронизированы 5046 и 10347. Глава 1 — 相棒 «напарник», 高凪 Takanagi / Таканаги PROVISIONAL, RECONCILE 02:229 (JA good). [Покрытие](qa/release_translation/README.md).

- 28.12.2026 P1. Сверены оставшиеся 76 событий 1_1 и варианты 12–14, 17–18. 相棒 — напарник, あのメイド — та служанка. Общая реплика 5591/5597 сохранена. [Результаты](qa/release_translation/README.md). Далее 1_2, 02:718.

- 28.12.2026 P1. [Четвёртая порция](qa/release_translation/README.md) — 826 новых событий и 37 вариантов выбора. Восстановлены пауза Сайто 02:3204 и смысл 偶然じゃないかな (3683, 3729). В проверенном тексте 学院長 — ректор. RECONCILE JA 02:771, 1130–1131 (ルイス), 1174, 1260, 1482, 3097. Японские new не менялись. Далее 1_3, 02:3777.

- 28.12.2026. P1 [пятая порция](qa/release_translation/README.md), 1 000 новых событий, 48 пунктов выбора. Исправлены субъект мысли о Харуне, ключ #dots и привязка JA old в 02:3884, 4414. RECONCILE JA 02:3800, 3922, 4104, 4136 и 03:2668. JA new сохранены. Следующая строка 03:3161.

- 28.12.2026 P1. [Шестая порция](qa/release_translation/README.md) — 500 событий главы 2 и 27 вариантов выбора. Восемь пауз возвращены Табите, 2_4b:68 использует ключ без префикса говорящего. 03:3338 и 3341 — повтор ремарки Сиесты. Японские new сохранены. Далее 03:4669.

- 28.12.2026 P1. [Седьмая порция](qa/release_translation/README.md) — 500 событий и 30 вариантов выбора. Завершена текстовая сверка talk главы 2. RECONCILE JA 03:4698, 04:722 и выбор 04:661. Для 04:149 и 04:1160 найдены готовые ключи. Привязка паузы 04:1160 уточнена в реестре перевода. Далее 04:1559.

- 29.12.2026 P1. [Восьмая порция](qa/release_translation/README.md) — 500 событий главы 3 и 48 вариантов. RECONCILE JA 04:1723, 1736, 1888, 2066. В 04:1887 использован ключ без имени Луизы. Далее 04:3676.

- 29.12.2026 P1. [Девятая порция](qa/release_translation/README.md) — 1 000 событий и 69 пунктов меню. Закрыта текстовая сверка talk главы 3. RECONCILE JA 05:59, 837–838. Оставлены привязки пауз к Луизе и Харуне до сверки с PS2. В локальной копии нет SOURCE и голосов, assets и audio открыты. Далее 05:3265.

- 29.12.2026 P1. [Десятая порция](qa/release_translation/README.md) — 1 000 событий и 76 вариантов. Глава 4 пройдена по тексту talk. Восстановлены паузы 06:2468, 2529, 2628 и 2651. RECONCILE JA 5_3:321 и 5_11:570. Далее 06:2912.

- 29.12.2026 P1. [Повторная сверка I](qa/release_translation/README.md) закрывает текстовые расхождения 4_1:59 и 05:837–838 по events_full. Использованы готовые ключи без лишних имён. 1 000 событий, 69 пунктов, прирост покрытия 0.

- 29.12.2026 P1. [Одиннадцатая порция](qa/release_translation/README.md) — 1 000 событий и 73 пункта. Восстановлены паузы 06:3773 и 3963. RECONCILE JA — мысли Сайто в 5_11 и 6_2 и выбор 1132, подробности в отчёте. Далее 07:1029.
