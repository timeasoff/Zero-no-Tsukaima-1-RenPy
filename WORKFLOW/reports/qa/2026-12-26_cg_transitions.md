# CG, белый слой и спрайты

Сравнение с a8bbbf5. Ориентир для самостоятельных иллюстраций — ручные паузы из 57e08bb. Для тряски и фаз белого слоя использованы события events_full. Исправления затронули 70 сценарных файлов.

## Глава 17, сцена 689

ERROR / FIXED. Перед голосом 11750 оригинал задаёт тряску 1100 мс, белый слой с нарастанием 1000 мс, выдержку 500 мс, смену event на +213 с crossfade 0, снятие белого за 1000 мс и затем BGM +30. Теперь один flash_fx показывает ready_to_blow. Персонажи скрываются внутри перехода. После перехода запускается t29. Отдельный вызов show_sprites(None) раньше выставлял признак полной замены для следующих спрайтов.

## Остальные проверки

* ERROR / FIXED. Из 67 вызовов flash_fx с белым фоном 66 переработаны. Параметр flash_timing задаёт в секундах закрытие, выдержку и открытие сцены. Без параметра действует прежняя формула. В 5_7 устранён повторный уход через чёрный на белый после показа театра. В 8_1 и 9_1 команды вибрации восстановлены как shake_fx. В конце сцены 430 оригинал скрывает сцену, поэтому вместо ложной иллюстрации переход идёт к чёрному.
* PASS / PRESERVED — FUNCTIONAL. В 1_6 белый экран удерживается во время звука и реплики, после чего отдельная вспышка открывает небо.
* WARNING / FIXED. Добавлена 41 пауза по 2 секунды, включая переходы через jump в 4_3 и 23. Для sp90 перед возвратом в коридор сохранена длительность источника 1 секунда. В 7_3 две выдержки по 0,5 секунды. Перед переходом в общий блок устранено 20 повторных показов той же CG в 26_4b, sp90, sp91 и sp_d1.
* PASS / PRESERVED — FUNCTIONAL. В 15_1, 8_3 и sp90 между сменами изображения выполняются звук и тряска. Дополнительная задержка разорвала бы последовательность анимации.
* WARNING / FIXED. Из 615 вызовов show_sprites(None) осталось 467. Проверялись соседние команды и состояние _sprite_full_replace_pending. При переходе на CG через dissolve_fx очистка перенесена внутрь перехода через hide=True там, где она раньше происходила после появления CG. Самостоятельная очистка и вход следующей группы с анимацией сохранены.

## Результаты

Сравнение с базой подтвердило неизменность реплик, voice, label, jump, меню, симпатий и последовательности названий музыкальных треков. Проверка последовательных CG через обычные jump не нашла оставшихся мгновенных замен. Динамические переходы и субъективная длительность всех анимаций вручную не проверялись.

Компиляция, автоматические этапы chapter_pipeline для 5, 8, 9, 17 и extra, check_project (0 ошибок, 311 предупреждений), qa_all_chapters, qa_special, qa_shake, qa_likes, qa_map_exit, qa_i18n_live, шесть маршрутов и обход карт прошли. После последних изменений повторно пройдены compile, qa_special, обход карт и qa_cg_transitions. Новый набор проверяет сцены глав 5, 11 и 17, всего 10 утверждений. Автоматическое продвижение проверяет состояние сцены, без измерения времени показа на мониторе.

## 2026-12-26 - In-game frame review

ERROR / FIXED. Empty dialogue box during the chapter 17 shake, outgoing flashes (5 theatre, 11 cafe), and chapter 23 CG holds. Use window auto hide None before the shake and its Ren'Py equivalent in FX. Start the regression test through New Game to avoid a menu overlay.
Final capture at about 20 Hz (427 samples). Reviewed contact sheets and compared consecutive PNG hashes. Chapter 17 white plateau 2456-2906 ms, then ready_to_blow and dialogue. Chapter 11 keeps the cafe. Chapter 5 returns to the theatre. Chapter 23 identical samples at 556-2506 and 3056-5006 ms confirm two approximately 2 s holds without a box. Test jumps isolate scenes, not their entry routes.
Chapter 17 pipeline, project check (0 errors, 311 warnings), SDK compile and qa_cg_transitions (12 assertions) passed.
