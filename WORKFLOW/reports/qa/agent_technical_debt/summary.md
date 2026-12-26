# Инвентаризация потенциального технического долга ZnT1

Только статический анализ; ни один найденный кандидат не объявлен доказанной ошибкой. Исходники не изменены.

## Корпус

- Исходных файлов: **272**; основной корпус: **190**; тестовый: **82**.
- Строк: **333,065**; расширения: .json: 1, .py: 1, .rpy: 270
- Включены существующие `.rpy`, `.py`, `.json`; `ps2_images.json` — проектный индекс ресурсов, используемый `artwork.rpy`.
- Исключены `cache`, `saves` (включая `navigation.json`), библиотеки, бинарные/компилированные файлы и каталоги кешей. `TESTS_SCRITPS` и тестовые имена помечаются `TEST_ONLY`. Изображения только перечислялись по именам для сверки; бинарные данные не читались.
- CSV: UTF-8 BOM, строки 1-based, отдельные совпадения маркеров; контекст максимум три строки по 210 символов. Одна строка исходника может иметь несколько независимых находок.

## Количественный результат

| Реестр | Всего | CANDIDATE | LIKELY_INTENTIONAL | REFERENCE_COMMENT | TEST_ONLY | USER_DECISION | AMBIGUOUS |
|---|---:|---:|---:|---:|---:|---:|---:|
| markers.csv | 749 | 53 | 422 | 37 | 212 | 0 | 25 |
| commented_code.csv | 20 | 5 | 0 | 15 | 0 | 0 | 0 |
| placeholders.csv | 116 | 1 | 13 | 0 | 1 | 0 | 101 |
| empty_dialogues.csv | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| empty_labels.csv | 9 | 2 | 7 | 0 | 0 | 0 | 0 |
| debug_features.csv | 249 | 2 | 91 | 0 | 152 | 1 | 3 |
| absolute_paths.csv | 66 | 0 | 0 | 59 | 6 | 0 | 1 |
| release_candidates.csv | 194 | 63 | 0 | 0 | 0 | 1 | 130 |

`release_candidates.csv` — объединение нерешённых находок основного корпуса (CANDIDATE, USER_DECISION, AMBIGUOUS): **194** строк; без TEST_ONLY и LIKELY_INTENTIONAL/REFERENCE_COMMENT. Это не число уникальных дефектов.

## Категории кандидатов перед релизом

| Категория | Строк |
|---|---:|
| image_file_unresolved | 79 |
| marker:PROVISIONAL | 29 |
| placeholder_token | 17 |
| marker:STUB | 14 |
| marker:!!! | 9 |
| marker:заглушка | 9 |
| marker:??? | 6 |
| commented_call | 5 |
| marker:проверить | 4 |
| marker:PLACEHOLDER | 3 |
| temporary_character_name | 3 |
| test_or_disabled_ui | 3 |
| ui_suspicious_text | 2 |
| return_only_label | 2 |
| marker:исправить | 2 |
| developer_directory_reference | 1 |
| debug_keyword | 1 |
| marker:потом | 1 |
| logging_or_notification | 1 |
| unfinished_or_constant_condition | 1 |
| marker:переделать | 1 |
| developer_utility_in_game | 1 |

## Все заданные маркеры (включая нулевые результаты)

| Маркер | Основной корпус | Тесты |
|---|---:|---:|
| TODO | 0 | 0 |
| FIXME | 0 | 0 |
| XXX | 0 | 0 |
| HACK | 39 | 0 |
| TEMP | 45 | 4 |
| STUB | 56 | 0 |
| PLACEHOLDER | 5 | 1 |
| PROVISIONAL | 54 | 0 |
| RECONCILE | 0 | 0 |
| MISMATCH | 0 | 0 |
| NOT IMPLEMENTED | 0 | 0 |
| UNIMPLEMENTED | 0 | 0 |
| DEPRECATED | 0 | 0 |
| ??? | 47 | 17 |
| !!! | 86 | 29 |
| заглушка | 20 | 0 |
| временно | 9 | 2 |
| доделать | 0 | 0 |
| исправить | 7 | 0 |
| проверить | 22 | 19 |
| не готово | 0 | 0 |
| потом | 144 | 138 |
| не работает | 2 | 0 |
| под вопросом | 0 | 0 |
| не реализовано | 0 | 0 |
| костыль | 0 | 0 |
| переделать | 1 | 2 |

## Ограничения и интерпретация

- Поиск маркеров буквальный, без учёта регистра, включая вхождения в словах и художественном тексте. Справочный синтаксис PS2 исключён из `commented_code.csv`; примеры API помечены отдельно.
- Структура label/menu/if проверяется по отступам и непустому телу, без компилятора Ren’Py. Соседние label без тела — вероятные алиасы; пустой return может быть правильным; константные условия могут быть функциональны.
- Изображения: сверка литеральных вызовов FX, `show_sprites`, `scene/show`, объявлений, литералов `renpy.show` и статических путей, включая JSON-индекс, с декларациями, индексом регистрации и именами файлов. Динамические выражения, runtime-ветви, сложные многострочные конструкции и фактическую загрузку ресурсов статический анализ не доказывает.
- Debug: декларации, комментарии, прямые изменения параметров и тестовые точки отслеживаются как кандидаты; реальная достижимость и содержимое дистрибутива не проверялись. Нормальные `update_sympathy` не объявлены отладкой.
- Абсолютные пути распознаются эвристически, возможны совпадения с синтаксисом/текстом. Доступность внешних путей не проверялась.
- Игру, сборку, автоматические исправления и Git не запускали; предыдущие отчёты не изменяли.

## Результаты контекстной проверки перед релизом

- В семи первичных реестрах **1209** записей; 194 записей включены в сводный список нерешённых кандидатов. Повторы между категориями сохранены.
- `options.rpy:180`: `config.developer = False` закомментировано (`USER_DECISION`), эффективное значение при запуске не проверялось. В основном корпусе не найдено прямых вхождений `config.console`, `config.debug`, `config.skip_unseen`, `test_mode`, `god_mode`, `cheat`.
- `scripts/features/show_sprites.rpy:551`: активный `print("[QA][SPRITE-FALLBACK] ...")` при замене отсутствующей эмоции; это условная диагностика, не безусловный сбой.
- `scripts/menus/quick_menu.rpy:43`: `if False:` скрывает блок UI; требуется решение, является ли это сознательным отключением.
- `scripts/menus/game_menu_screen.rpy:151,155`: `gallery` и `music` содержат только `return`; элементы Gallery, Music и Scene Select закомментированы (`navigation_screen.rpy:19–21`). Две метки окончания extra-веток и пять соседних пустых label сохранены как вероятно намеренные.
- 81 ссылок на отсутствующий по локальной проверке путь изображения (74 различных литеральных путей). Основные группы: `REMARK/remark.rpy` — 58, `scripts/features/sympathy.rpy` — 19, `characters.rpy` — 2, `scripts/battle/battle_data.rpy` — 1, `scripts/features/portrait_choises.rpy` — 1. Не доказано, что каждый путь нужен на достижимом экране или не будет добавлен внешним упаковщиком.
- В активном коде не найдено вызова `id(...)` или идентификатора `unknown_image`. Найденные `id(K)` относятся к историческим комментариям, а `placeholder.webp` — к fallback выбора портрета. Проверить актуальность комментариев отдельно.
- Пустых реплик/`new ""` по статическому поиску нет; пустых menu не найдено. В `empty_labels.csv` девять структурных совпадений, в том числе алиасы и return-only.
- `script.rpy:1–13`: intro определён и вызывается из splashscreen. Прямой временный обход вступления не обнаружен; runtime не проверялся.
- Прямая установка симпатии и принудительное открытие маршрута для игрока в основном корпусе не подтверждены: найденные присваивания — начальные значения, вычисление `zero_route` и штатная функция tndl. Кнопки Test в Preferences — предварительное прослушивание звука/голоса.
- `tl/russian/dot_checker.py`: отдельная Windows-утилита проверки/исправления пунктуации внутри game; её печать классифицирована как штатный вывод утилиты, не игровая отладка. Проверить правила включения в дистрибутив.
- 82 тестовых исходников внутри `TESTS_SCRITPS`. В тестах есть абсолютные пути `/workspace/...` (`qa_testcases.rpy:7–11`); не найдены прямые абсолютные пути в основном исполняемом коде. Упоминание `.tmp` в `chapters/5/script-ch5_6.rpy:26` — комментарий. Тестовые файлы не проверялись на упаковку в дистрибутив.

## Верификация отчётов

- Проверены заголовки всех 8 CSV, допустимость классификаций, существование исходных файлов и диапазоны номеров строк для всех записей.
- Независимый повторный буквальный поиск всех 27 маркеров по 272 файлам: совпадает с `markers.csv` (749 записей).
- Проверено точное мультисетное равенство `release_candidates.csv` объединению CANDIDATE, AMBIGUOUS и USER_DECISION из семи первичных CSV.
- Проверка выполнена без запуска Ren’Py, сборки, скриптов исправления и Git.

## Файлы корпуса

- `RENPY_GAME/game/REMARK/remark.rpy` — 1767 строк
- `RENPY_GAME/game/REMARK/remark_ja.rpy` — 1452 строк
- `RENPY_GAME/game/REMARK/remark_ru.rpy` — 1453 строк
- `RENPY_GAME/game/TESTS_SCRITPS/_tmp_dissolve_probe.rpy` — 62 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_all_chapters.rpy` — 114 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_artwork.rpy` — 76 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_cg_transitions.rpy` — 37 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_choice_matrix.rpy` — 8430 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_choice_matrix_fast.rpy` — 9419 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_e2e.rpy` — 51 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_edge_images.rpy` — 245 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_extra_cg_order.rpy` — 39 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch0.rpy` — 98 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch1.rpy` — 7358 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch10.rpy` — 176 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch11.rpy` — 212 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch12.rpy` — 188 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch13.rpy` — 164 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch14.rpy` — 254 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch15.rpy` — 134 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch16.rpy` — 74 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch17.rpy` — 110 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch18.rpy` — 206 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch19.rpy` — 212 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch2.rpy` — 7988 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch20.rpy` — 32 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch21.rpy` — 224 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch22.rpy` — 194 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch23.rpy` — 170 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch24.rpy` — 26 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch25.rpy` — 506 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch26.rpy` — 404 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch27.rpy` — 206 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch28.rpy` — 134 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch3.rpy` — 6308 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch4.rpy` — 6098 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch5.rpy` — 4112 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch6.rpy` — 1214 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch7.rpy` — 80 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch8.rpy` — 170 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_ch9.rpy` — 56 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_chattention.rpy` — 14 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_japanese_chextra.rpy` — 920 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch0.rpy` — 98 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch1.rpy` — 7358 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch10.rpy` — 176 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch11.rpy` — 212 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch12.rpy` — 188 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch13.rpy` — 164 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch14.rpy` — 254 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch15.rpy` — 134 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch16.rpy` — 74 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch17.rpy` — 110 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch18.rpy` — 206 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch19.rpy` — 212 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch2.rpy` — 7988 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch20.rpy` — 32 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch21.rpy` — 224 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch22.rpy` — 194 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch23.rpy` — 170 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch24.rpy` — 26 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch25.rpy` — 506 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch26.rpy` — 404 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch27.rpy` — 206 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch28.rpy` — 134 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch3.rpy` — 6308 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch4.rpy` — 6098 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch5.rpy` — 4112 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch6.rpy` — 1214 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch7.rpy` — 80 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch8.rpy` — 170 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_ch9.rpy` — 56 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_chattention.rpy` — 14 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_dialog_russian_chextra.rpy` — 920 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_japanese.rpy` — 2339 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_live.rpy` — 58 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_i18n_russian.rpy` — 2339 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_intro_six.rpy` — 28 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_likes.rpy` — 26 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_map_exit.rpy` — 26 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_natural.rpy` — 93 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_shake.rpy` — 39 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_special.rpy` — 58 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_stage_routes.rpy` — 146 строк (TEST_ONLY)
- `RENPY_GAME/game/TESTS_SCRITPS/qa_testcases.rpy` — 773 строк (TEST_ONLY)
- `RENPY_GAME/game/chapters/0/script-ch0.rpy` — 75 строк
- `RENPY_GAME/game/chapters/1/script-ch1_1.rpy` — 707 строк
- `RENPY_GAME/game/chapters/1/script-ch1_10.rpy` — 966 строк
- `RENPY_GAME/game/chapters/1/script-ch1_2.rpy` — 236 строк
- `RENPY_GAME/game/chapters/1/script-ch1_3.rpy` — 468 строк
- `RENPY_GAME/game/chapters/1/script-ch1_4.rpy` — 94 строк
- `RENPY_GAME/game/chapters/1/script-ch1_5.rpy` — 292 строк
- `RENPY_GAME/game/chapters/1/script-ch1_6.rpy` — 519 строк
- `RENPY_GAME/game/chapters/1/script-ch1_7.rpy` — 331 строк
- `RENPY_GAME/game/chapters/1/script-ch1_8.rpy` — 762 строк
- `RENPY_GAME/game/chapters/1/script-ch1_9.rpy` — 399 строк
- `RENPY_GAME/game/chapters/10/script-ch10_1.rpy` — 1243 строк
- `RENPY_GAME/game/chapters/10/script-ch10_2.rpy` — 892 строк
- `RENPY_GAME/game/chapters/10/script-ch10_3.rpy` — 1050 строк
- `RENPY_GAME/game/chapters/11/script-ch11_1.rpy` — 276 строк
- `RENPY_GAME/game/chapters/11/script-ch11_2.rpy` — 582 строк
- `RENPY_GAME/game/chapters/11/script-ch11_3.rpy` — 1187 строк
- `RENPY_GAME/game/chapters/11/script-ch11_4.rpy` — 602 строк
- `RENPY_GAME/game/chapters/11/script-ch11_5.rpy` — 242 строк
- `RENPY_GAME/game/chapters/12/script-ch12_1.rpy` — 1031 строк
- `RENPY_GAME/game/chapters/12/script-ch12_2.rpy` — 972 строк
- `RENPY_GAME/game/chapters/12/script-ch12_3.rpy` — 900 строк
- `RENPY_GAME/game/chapters/12/script-ch12_4.rpy` — 438 строк
- `RENPY_GAME/game/chapters/13/script-ch13.rpy` — 6 строк
- `RENPY_GAME/game/chapters/13/script-ch13_1.rpy` — 1078 строк
- `RENPY_GAME/game/chapters/13/script-ch13_2.rpy` — 845 строк
- `RENPY_GAME/game/chapters/13/script-ch13_3.rpy` — 625 строк
- `RENPY_GAME/game/chapters/13/script-ch13_4.rpy` — 571 строк
- `RENPY_GAME/game/chapters/14/script-ch14.rpy` — 6 строк
- `RENPY_GAME/game/chapters/14/script-ch14_1.rpy` — 1133 строк
- `RENPY_GAME/game/chapters/14/script-ch14_2.rpy` — 279 строк
- `RENPY_GAME/game/chapters/14/script-ch14_3.rpy` — 763 строк
- `RENPY_GAME/game/chapters/14/script-ch14_4.rpy` — 1360 строк
- `RENPY_GAME/game/chapters/15/script-ch15.rpy` — 6 строк
- `RENPY_GAME/game/chapters/15/script-ch15_1.rpy` — 1009 строк
- `RENPY_GAME/game/chapters/15/script-ch15_2.rpy` — 944 строк
- `RENPY_GAME/game/chapters/15/script-ch15_3.rpy` — 733 строк
- `RENPY_GAME/game/chapters/15/script-ch15_4.rpy` — 545 строк
- `RENPY_GAME/game/chapters/16/script-ch16.rpy` — 6 строк
- `RENPY_GAME/game/chapters/16/script-ch16_1.rpy` — 1003 строк
- `RENPY_GAME/game/chapters/17/script-ch17.rpy` — 6 строк
- `RENPY_GAME/game/chapters/17/script-ch17_1.rpy` — 1131 строк
- `RENPY_GAME/game/chapters/17/script-ch17_2.rpy` — 1014 строк
- `RENPY_GAME/game/chapters/18/script-ch18.rpy` — 6 строк
- `RENPY_GAME/game/chapters/18/script-ch18_1.rpy` — 995 строк
- `RENPY_GAME/game/chapters/18/script-ch18_2.rpy` — 1276 строк
- `RENPY_GAME/game/chapters/18/script-ch18_3.rpy` — 400 строк
- `RENPY_GAME/game/chapters/18/script-ch18_4.rpy` — 1591 строк
- `RENPY_GAME/game/chapters/19/script-ch19_1.rpy` — 916 строк
- `RENPY_GAME/game/chapters/19/script-ch19_2.rpy` — 986 строк
- `RENPY_GAME/game/chapters/19/script-ch19_3.rpy` — 873 строк
- `RENPY_GAME/game/chapters/2/script-ch2_1.rpy` — 462 строк
- `RENPY_GAME/game/chapters/2/script-ch2_2.rpy` — 578 строк
- `RENPY_GAME/game/chapters/2/script-ch2_3.rpy` — 544 строк
- `RENPY_GAME/game/chapters/2/script-ch2_4.rpy` — 630 строк
- `RENPY_GAME/game/chapters/2/script-ch2_4b.rpy` — 389 строк
- `RENPY_GAME/game/chapters/2/script-ch2_4c.rpy` — 495 строк
- `RENPY_GAME/game/chapters/2/script-ch2_5.rpy` — 453 строк
- `RENPY_GAME/game/chapters/2/script-ch2_5b.rpy` — 549 строк
- `RENPY_GAME/game/chapters/2/script-ch2_6.rpy` — 422 строк
- `RENPY_GAME/game/chapters/2/script-ch2_7.rpy` — 388 строк
- `RENPY_GAME/game/chapters/2/script-ch2_8.rpy` — 379 строк
- `RENPY_GAME/game/chapters/20/script-ch20.rpy` — 913 строк
- `RENPY_GAME/game/chapters/21/script-ch21_1.rpy` — 1146 строк
- `RENPY_GAME/game/chapters/21/script-ch21_2.rpy` — 957 строк
- `RENPY_GAME/game/chapters/21/script-ch21_3.rpy` — 1214 строк
- `RENPY_GAME/game/chapters/21/script-ch21_4.rpy` — 1094 строк
- `RENPY_GAME/game/chapters/22/script-ch22.rpy` — 920 строк
- `RENPY_GAME/game/chapters/22/script-ch22_2.rpy` — 995 строк
- `RENPY_GAME/game/chapters/22/script-ch22_3.rpy` — 930 строк
- `RENPY_GAME/game/chapters/22/script-ch22_4.rpy` — 833 строк
- `RENPY_GAME/game/chapters/22/script-ch22_5.rpy` — 437 строк
- `RENPY_GAME/game/chapters/23/script-ch23.rpy` — 985 строк
- `RENPY_GAME/game/chapters/23/script-ch23_2.rpy` — 767 строк
- `RENPY_GAME/game/chapters/23/script-ch23_3.rpy` — 956 строк
- `RENPY_GAME/game/chapters/24/script-ch24.rpy` — 1060 строк
- `RENPY_GAME/game/chapters/25/script-ch25.rpy` — 985 строк
- `RENPY_GAME/game/chapters/25/script-ch25_2.rpy` — 880 строк
- `RENPY_GAME/game/chapters/25/script-ch25_3.rpy` — 824 строк
- `RENPY_GAME/game/chapters/25/script-ch25_4.rpy` — 927 строк
- `RENPY_GAME/game/chapters/26/script-ch26.rpy` — 1075 строк
- `RENPY_GAME/game/chapters/26/script-ch26_2.rpy` — 927 строк
- `RENPY_GAME/game/chapters/26/script-ch26_3.rpy` — 798 строк
- `RENPY_GAME/game/chapters/26/script-ch26_4.rpy` — 689 строк
- `RENPY_GAME/game/chapters/26/script-ch26_4b.rpy` — 418 строк
- `RENPY_GAME/game/chapters/26/script-ch26_5.rpy` — 389 строк
- `RENPY_GAME/game/chapters/27/script-ch27.rpy` — 1133 строк
- `RENPY_GAME/game/chapters/27/script-ch27_2.rpy` — 897 строк
- `RENPY_GAME/game/chapters/27/script-ch27_3.rpy` — 387 строк
- `RENPY_GAME/game/chapters/28/script-ch28.rpy` — 852 строк
- `RENPY_GAME/game/chapters/28/script-ch28_1.rpy` — 447 строк
- `RENPY_GAME/game/chapters/3/script-ch3_1.rpy` — 477 строк
- `RENPY_GAME/game/chapters/3/script-ch3_2.rpy` — 552 строк
- `RENPY_GAME/game/chapters/3/script-ch3_3.rpy` — 926 строк
- `RENPY_GAME/game/chapters/3/script-ch3_4.rpy` — 471 строк
- `RENPY_GAME/game/chapters/3/script-ch3_5.rpy` — 1156 строк
- `RENPY_GAME/game/chapters/3/script-ch3_6.rpy` — 485 строк
- `RENPY_GAME/game/chapters/3/script-ch3_7.rpy` — 748 строк
- `RENPY_GAME/game/chapters/3/script-ch3_8.rpy` — 725 строк
- `RENPY_GAME/game/chapters/3/script-ch3_9.rpy` — 718 строк
- `RENPY_GAME/game/chapters/4/script-ch4_1.rpy` — 748 строк
- `RENPY_GAME/game/chapters/4/script-ch4_2.rpy` — 905 строк
- `RENPY_GAME/game/chapters/4/script-ch4_2b.rpy` — 857 строк
- `RENPY_GAME/game/chapters/4/script-ch4_3.rpy` — 695 строк
- `RENPY_GAME/game/chapters/4/script-ch4_4.rpy` — 1150 строк
- `RENPY_GAME/game/chapters/4/script-ch4_5.rpy` — 667 строк
- `RENPY_GAME/game/chapters/4/script-ch4_6.rpy` — 1848 строк
- `RENPY_GAME/game/chapters/5/script-ch5_1.rpy` — 999 строк
- `RENPY_GAME/game/chapters/5/script-ch5_10.rpy` — 269 строк
- `RENPY_GAME/game/chapters/5/script-ch5_11.rpy` — 580 строк
- `RENPY_GAME/game/chapters/5/script-ch5_2.rpy` — 1024 строк
- `RENPY_GAME/game/chapters/5/script-ch5_3.rpy` — 1013 строк
- `RENPY_GAME/game/chapters/5/script-ch5_4.rpy` — 1290 строк
- `RENPY_GAME/game/chapters/5/script-ch5_5.rpy` — 900 строк
- `RENPY_GAME/game/chapters/5/script-ch5_6.rpy` — 1189 строк
- `RENPY_GAME/game/chapters/5/script-ch5_7.rpy` — 386 строк
- `RENPY_GAME/game/chapters/5/script-ch5_8.rpy` — 277 строк
- `RENPY_GAME/game/chapters/5/script-ch5_9.rpy` — 311 строк
- `RENPY_GAME/game/chapters/6/script-ch6_1.rpy` — 1167 строк
- `RENPY_GAME/game/chapters/6/script-ch6_2.rpy` — 460 строк
- `RENPY_GAME/game/chapters/6/script-ch6_3.rpy` — 255 строк
- `RENPY_GAME/game/chapters/7/script-ch7_1.rpy` — 1115 строк
- `RENPY_GAME/game/chapters/7/script-ch7_2.rpy` — 807 строк
- `RENPY_GAME/game/chapters/7/script-ch7_3.rpy` — 739 строк
- `RENPY_GAME/game/chapters/8/script-ch8_1.rpy` — 988 строк
- `RENPY_GAME/game/chapters/8/script-ch8_2.rpy` — 715 строк
- `RENPY_GAME/game/chapters/8/script-ch8_3.rpy` — 916 строк
- `RENPY_GAME/game/chapters/9/script-ch9_1.rpy` — 876 строк
- `RENPY_GAME/game/chapters/attention.rpy` — 17 строк
- `RENPY_GAME/game/chapters/extra/script-ch11_extra.rpy` — 787 строк
- `RENPY_GAME/game/chapters/extra/sp90.rpy` — 7426 строк
- `RENPY_GAME/game/chapters/extra/sp91.rpy` — 6680 строк
- `RENPY_GAME/game/chapters/extra/sp_d1.rpy` — 468 строк
- `RENPY_GAME/game/chapters/extra/sp_l1.rpy` — 285 строк
- `RENPY_GAME/game/characters.rpy` — 279 строк
- `RENPY_GAME/game/definitions.rpy` — 447 строк
- `RENPY_GAME/game/gui.rpy` — 482 строк
- `RENPY_GAME/game/options.rpy` — 227 строк
- `RENPY_GAME/game/ps2_images.json` — 661 строк
- `RENPY_GAME/game/script.rpy` — 19 строк
- `RENPY_GAME/game/scripts/0_init/0_init_screens.rpy` — 126 строк
- `RENPY_GAME/game/scripts/battle/battle_data.rpy` — 205 строк
- `RENPY_GAME/game/scripts/battle/battle_engine.rpy` — 278 строк
- `RENPY_GAME/game/scripts/battle/battle_logic.rpy` — 281 строк
- `RENPY_GAME/game/scripts/battle/battle_screens.rpy` — 803 строк
- `RENPY_GAME/game/scripts/dialogue/choice_screen.rpy` — 48 строк
- `RENPY_GAME/game/scripts/dialogue/confirm_screen.rpy` — 72 строк
- `RENPY_GAME/game/scripts/dialogue/input_screen.rpy` — 35 строк
- `RENPY_GAME/game/scripts/dialogue/nvl_screen.rpy` — 118 строк
- `RENPY_GAME/game/scripts/dialogue/say_screen.rpy` — 104 строк
- `RENPY_GAME/game/scripts/features/artwork.rpy` — 66 строк
- `RENPY_GAME/game/scripts/features/bgm_helper.rpy` — 27 строк
- `RENPY_GAME/game/scripts/features/helpers.rpy` — 26 строк
- `RENPY_GAME/game/scripts/features/inventory.rpy` — 55 строк
- `RENPY_GAME/game/scripts/features/persistent_cleanup.rpy` — 37 строк
- `RENPY_GAME/game/scripts/features/portrait_choises.rpy` — 348 строк
- `RENPY_GAME/game/scripts/features/sf_effect.rpy` — 485 строк
- `RENPY_GAME/game/scripts/features/show_sprites.rpy` — 860 строк
- `RENPY_GAME/game/scripts/features/sympathy.rpy` — 746 строк
- `RENPY_GAME/game/scripts/menus/game_menu_screen.rpy` — 157 строк
- `RENPY_GAME/game/scripts/menus/main_menu_screen.rpy` — 53 строк
- `RENPY_GAME/game/scripts/menus/mobile_screen.rpy` — 405 строк
- `RENPY_GAME/game/scripts/menus/navigation_screen.rpy` — 67 строк
- `RENPY_GAME/game/scripts/menus/quick_menu.rpy` — 101 строк
- `RENPY_GAME/game/scripts/overlay/notify_screen.rpy` — 38 строк
- `RENPY_GAME/game/scripts/overlay/overlay_screen.rpy` — 112 строк
- `RENPY_GAME/game/scripts/system/about_screen.rpy` — 58 строк
- `RENPY_GAME/game/scripts/system/help_screen.rpy` — 161 строк
- `RENPY_GAME/game/scripts/system/history_screen.rpy` — 87 строк
- `RENPY_GAME/game/scripts/system/load_save_screen.rpy` — 168 строк
- `RENPY_GAME/game/scripts/system/preferences_screen.rpy` — 189 строк
- `RENPY_GAME/game/scripts/system/skip_screen.rpy` — 58 строк
- `RENPY_GAME/game/tl/japanese/characters.rpy` — 94 строк
- `RENPY_GAME/game/tl/japanese/choises.rpy` — 3259 строк
- `RENPY_GAME/game/tl/japanese/dialogs.rpy` — 49092 строк
- `RENPY_GAME/game/tl/japanese/options.rpy` — 26 строк
- `RENPY_GAME/game/tl/japanese/overlays.rpy` — 215 строк
- `RENPY_GAME/game/tl/japanese/screens.rpy` — 567 строк
- `RENPY_GAME/game/tl/japanese/thoughs.rpy` — 1421 строк
- `RENPY_GAME/game/tl/russian/characters.rpy` — 95 строк
- `RENPY_GAME/game/tl/russian/choises.rpy` — 3259 строк
- `RENPY_GAME/game/tl/russian/dialogs.rpy` — 49099 строк
- `RENPY_GAME/game/tl/russian/dot_checker.py` — 509 строк
- `RENPY_GAME/game/tl/russian/options.rpy` — 26 строк
- `RENPY_GAME/game/tl/russian/overlays.rpy` — 215 строк
- `RENPY_GAME/game/tl/russian/screens.rpy` — 571 строк
- `RENPY_GAME/game/tl/russian/thoughs.rpy` — 1413 строк

## Дополнительно исключённые исходники

- `tl/japanese/common.rpy` — штатные локализации системных строк Ren’Py (`00*.rpy`, `renpy/common`), не сценарии проекта.
- `tl/russian/common.rpy` — штатные локализации системных строк Ren’Py (`00*.rpy`, `renpy/common`), не сценарии проекта.
