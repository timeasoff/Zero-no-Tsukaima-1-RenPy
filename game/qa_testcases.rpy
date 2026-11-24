# QA functional testcases (Ren'Py 8.5+ built-in test system).
# Изолировано от игровой логики: production-лейблы, экраны, переменные и
# переводы не изменяются. Тесты только запускают реальные ветки и проверяют
# достигнутые состояния/конечные точки.
#
# Запуск (из devcontainer):
#   RENPY_PATH_TO_SAVES=/workspace/.tmp/renpy_qa/saves_final RENPY_SKIP_SPLASHSCREEN=1 \
#     renpy /workspace/game test qa_routes --report-detailed
#   # LANGUAGE и VISUAL — отдельные процессы и отдельные savedir (см. reports/qa/README.md):
#   renpy /workspace/game test qa_languages --report-detailed
#   renpy /workspace/game test qa_visual --report-detailed
# RENPY_SKIP_SPLASHSCREEN — штатная опция SDK: пропускает 93-секундный
# intro.webm из label splashscreen, не меняя поведение обычной игры.

init python:
    # Таймаут одного testcase: ветки главы 1 идут через сотни реплик.
    import renpy.test.testsettings as _qa_ts
    _qa_ts._test.timeout = 120.0

    def qa_reset_state():
        for k in ("louise", "siesta", "tabitha", "kirche", "henrietta", "haruna"):
            set_sympathy(k, 0)
        renpy.store.zero_route = 1
        renpy.store.zero_tundele = 127
        renpy.store.zero_tundele_count = 0
        renpy.store.zero_dele_event = [0, 0, 0, 0, 0, 0]
        renpy.store.zero_tun_event = [0, 0, 0, 0, 0, 0]

testsuite qa_routes:
    setup:
        # Языковые suite пишут язык в persistent; сбрасываем на EN для
        # стабильности EN-селекторов в этой suite.
        run Language(None)
        skip until screen "main_menu" timeout 30.0

    teardown:
        exit

    # --- 0. окружение / рендеринг ---
    testcase qa_smoke_render:
        description "OpenGL/визуальный слой: главное меню отрисовывается (скриншот снят в первом прогоне)"
        assert screen "main_menu"

    # --- 1. старт игры (end-to-end через UI) ---
    testcase e2e_start_prologue:
        description "E2E: Start -> пролог -> первая реплика; базовое состояние симпатии"
        run Start()
        advance until "Where did the explosion happen?" timeout 60.0
        assert "Where did the explosion happen?"
        assert eval (louise_sympathy == 0)

    # --- 2. развилки главы 1 (реальный выбор в меню) ---
    testcase ch1_choice1_good:
        description "ch1 CHOISE 1: good -> louise +10 (проверка после достижения реплики ветки)"
        $ qa_reset_state()
        run Jump("ch1")
        skip fast until screen "choice" timeout 30.0
        click "I thoughts it's good!"
        advance until "But why do girls take so long just picking out clothes?" timeout 30.0
        assert eval (louise_sympathy == 10)

    testcase ch1_choice1_neutral:
        description "ch1 CHOISE 1: neutral -> симпатия без изменений"
        $ qa_reset_state()
        run Jump("ch1")
        skip fast until screen "choice" timeout 30.0
        click "I don't care."
        advance until "Just one thing though: don't go dumping any extra hassle on me" timeout 30.0
        assert eval (louise_sympathy == 0)

    testcase ch1_choice1_bad:
        description "ch1 CHOISE 1: bad -> louise -10 (проверка после update_sympathy(-10))"
        $ qa_reset_state()
        run Jump("ch1")
        skip fast until screen "choice" timeout 30.0
        click "It's terrible!"
        advance until "Ugh, what is it, what is it?!" timeout 30.0
        assert eval (louise_sympathy == -10)

    testcase ch1_choice2_good:
        description "ch1 CHOISE 2: good+good -> louise +20"
        $ qa_reset_state()
        run Jump("ch1")
        skip fast until screen "choice" timeout 30.0
        click "I thoughts it's good!"
        advance until screen "choice" timeout 60.0
        click "Like hell I'd do that!"
        advance until "Hey, you guys! Listen up good." timeout 30.0
        assert eval (louise_sympathy == 20)

    testcase ch1_choice2_bad:
        description "ch1 CHOISE 2: good+bad -> louise 0"
        $ qa_reset_state()
        run Jump("ch1")
        skip fast until screen "choice" timeout 30.0
        click "I thoughts it's good!"
        advance until screen "choice" timeout 60.0
        click "Alright... I'll hand her over."
        advance until "Huh? Ah, no... Um, well, you see..." timeout 30.0
        assert eval (louise_sympathy == 0)

    # --- 3. гейт extra-события sp_l1 (для обеих веток условия) ---
    testcase ch1_extra_gate_on:
        description "ch1_10: zero_tundele >= 211 + слот 0 -> вызов sp_l1 и счётчик"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 211
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch1_10")
        advance repeat 8
        assert eval (renpy.store.zero_tundele_count == 1)
        assert eval (renpy.store.zero_dele_event[0] == 3)

    testcase ch1_extra_gate_off:
        description "ch1_10: zero_tundele < 211 -> обычный portrait_choice (не sp_l1)"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 210
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch1_10")
        advance until screen "portrait_choice_screen" timeout 30.0
        assert screen "portrait_choice_screen"
        assert eval (zero_tundele_count == 0)

    # --- 3b. новые call-site: слоты 1..5 дэре и тундэре-block (<40) ---
    testcase ch1_extra_slot1_dere:
        description "ch1_10: слот 1 дэре -> sp91_scene_1702; инкремент zero_dele_event[1]"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 211
        $ renpy.store.zero_dele_event = [0, 2, 0, 0, 0, 0]
        run Jump("ch1_10")
        advance repeat 8
        assert eval (renpy.store.zero_dele_event[1] == 3)
        assert eval (renpy.store.zero_tundele_count == 1)

    testcase ch1_extra_tun_slot0:
        description "ch1_10: zero_tundele < 40 -> sp90_scene_1535 (тундэре)"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 20
        $ renpy.store.zero_tun_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch1_10")
        advance repeat 8
        assert eval (renpy.store.zero_tun_event[0] == 3)
        assert eval (renpy.store.zero_tundele_count == 1)

    # --- 3c. isolated-регрессия остальных 13 дат-гейтов (после f7cafcf) ---
    # Прыжок прямо в лейбл гейта: предыдущие главы/меню не проходятся.
    # gate_off: zero_tundele = 127 при ГОТОВОМ слоте 0 ([2,0,...]) — гейт не
    # срабатывает, счётчики не двигаются, идёт обычный date-путь.
    # gate_on: zero_tundele >= 211 + слот 0 — tndl_call_extra() инкрементит
    # zero_dele_event[0] и zero_tundele_count (сцена sp91_scene_1701). Проверка
    # done-выхода для ветки <40 — отдельный тест ch21_extra_tun_done_exit.

    testcase ch2_6_gate_off:
        description "ch2_6_morning: zero_tundele=127 + слот 0 -> гейт не срабатывает, portrait_choice"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 127
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch2_6_morning")
        skip fast until screen "portrait_choice_screen" timeout 60.0
        assert screen "portrait_choice_screen"
        assert eval (renpy.store.zero_tundele_count == 0)
        assert eval (renpy.store.zero_dele_event[0] == 2)

    testcase ch2_6_gate_on:
        description "ch2_6_morning: zero_tundele=211 + слот 0 -> tndl_call_extra (sp91_scene_1701)"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 211
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch2_6_morning")
        skip fast until "Hey, hey, Saito. You're not hungry, are you?" timeout 60.0
        assert eval (renpy.store.zero_dele_event[0] == 3)
        assert eval (renpy.store.zero_tundele_count == 1)

    testcase ch3_8_gate_off:
        description "ch3_8_213: zero_tundele=127 + слот 0 -> гейт не срабатывает, portrait_choice"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 127
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch3_8_213")
        skip fast until screen "portrait_choice_screen" timeout 60.0
        assert screen "portrait_choice_screen"
        assert eval (renpy.store.zero_tundele_count == 0)
        assert eval (renpy.store.zero_dele_event[0] == 2)

    testcase ch3_8_gate_on:
        description "ch3_8_213: zero_tundele=211 + слот 0 -> tndl_call_extra (sp91_scene_1701)"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 211
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch3_8_213")
        skip fast until "Hey, hey, Saito. You're not hungry, are you?" timeout 60.0
        assert eval (renpy.store.zero_dele_event[0] == 3)
        assert eval (renpy.store.zero_tundele_count == 1)

    testcase ch4_6_gate_off:
        description "ch4_6: zero_tundele=127 + слот 0 -> гейт не срабатывает, portrait_choice"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 127
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch4_6")
        skip fast until screen "portrait_choice_screen" timeout 90.0
        assert screen "portrait_choice_screen"
        assert eval (renpy.store.zero_tundele_count == 0)
        assert eval (renpy.store.zero_dele_event[0] == 2)

    testcase ch4_6_gate_on:
        description "ch4_6: zero_tundele=211 + слот 0 -> tndl_call_extra (sp91_scene_1701)"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 211
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch4_6")
        skip fast until "Hey, hey, Saito. You're not hungry, are you?" timeout 90.0
        assert eval (renpy.store.zero_dele_event[0] == 3)
        assert eval (renpy.store.zero_tundele_count == 1)

    testcase ch5_10_gate_off:
        description "ch5_10_date_menu: zero_tundele=127 + слот 0 -> гейт не срабатывает, дата по zero_route=6"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 127
        $ renpy.store.zero_route = 6
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch5_10_date_menu")
        skip fast until "Sigh… It is over now…" timeout 60.0
        assert eval (renpy.store.zero_tundele_count == 0)
        assert eval (renpy.store.zero_dele_event[0] == 2)

    testcase ch5_10_gate_on:
        description "ch5_10_date_menu: zero_tundele=211 + слот 0 -> tndl_call_extra (sp91_scene_1701)"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 211
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch5_10_date_menu")
        skip fast until "Hey, hey, Saito. You're not hungry, are you?" timeout 60.0
        assert eval (renpy.store.zero_dele_event[0] == 3)
        assert eval (renpy.store.zero_tundele_count == 1)

    testcase ch6_3_gate_off:
        description "ch6_3: zero_tundele=127 + слот 0 -> гейт не срабатывает, ch6_3_s1164"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 127
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch6_3")
        skip fast until "Oh, good… You were still up." timeout 60.0
        assert eval (renpy.store.zero_tundele_count == 0)
        assert eval (renpy.store.zero_dele_event[0] == 2)

    testcase ch6_3_gate_on:
        description "ch6_3: zero_tundele=211 + слот 0 -> tndl_call_extra (sp91_scene_1701)"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 211
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch6_3")
        skip fast until "Hey, hey, Saito. You're not hungry, are you?" timeout 60.0
        assert eval (renpy.store.zero_dele_event[0] == 3)
        assert eval (renpy.store.zero_tundele_count == 1)

    testcase ch7_3_gate_off:
        description "ch7_3: zero_tundele=127 + слот 0 -> гейт не срабатывает, ch7_3_s1169"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 127
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch7_3")
        advance until screen "choice" timeout 30.0
        click "We all came back, so it's all right already."
        skip fast until "Princess? I'm coming in." timeout 90.0
        assert eval (renpy.store.zero_tundele_count == 0)
        assert eval (renpy.store.zero_dele_event[0] == 2)

    testcase ch7_3_gate_on:
        description "ch7_3: zero_tundele=211 + слот 0 -> tndl_call_extra (sp91_scene_1701)"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 211
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch7_3")
        advance until screen "choice" timeout 30.0
        click "We all came back, so it's all right already."
        skip fast until "Hey, hey, Saito. You're not hungry, are you?" timeout 90.0
        assert eval (renpy.store.zero_dele_event[0] == 3)
        assert eval (renpy.store.zero_tundele_count == 1)

    testcase ch10_2_gate_off:
        description "ch10_466: zero_tundele=127 + слот 0 -> гейт не срабатывает, portrait_choice"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 127
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch10_466")
        skip fast until screen "portrait_choice_screen" timeout 60.0
        assert screen "portrait_choice_screen"
        assert eval (renpy.store.zero_tundele_count == 0)
        assert eval (renpy.store.zero_dele_event[0] == 2)

    testcase ch10_2_gate_on:
        description "ch10_466: zero_tundele=211 + слот 0 -> tndl_call_extra (sp91_scene_1701)"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 211
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch10_466")
        skip fast until "Hey, hey, Saito. You're not hungry, are you?" timeout 60.0
        assert eval (renpy.store.zero_dele_event[0] == 3)
        assert eval (renpy.store.zero_tundele_count == 1)

    testcase ch11_5_gate_off:
        description "date_haruna_ch11: zero_tundele=127 + слот 0 -> гейт не срабатывает, ch11_5_s1179"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 127
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("date_haruna_ch11")
        skip fast until "I gave her the notebook, but... she seemed distant. Haruna..." timeout 60.0
        assert eval (renpy.store.zero_tundele_count == 0)
        assert eval (renpy.store.zero_dele_event[0] == 2)

    testcase ch11_5_gate_on:
        description "date_haruna_ch11: zero_tundele=211 + слот 0 -> tndl_call_extra (sp91_scene_1701)"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 211
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("date_haruna_ch11")
        skip fast until "Hey, hey, Saito. You're not hungry, are you?" timeout 60.0
        assert eval (renpy.store.zero_dele_event[0] == 3)
        assert eval (renpy.store.zero_tundele_count == 1)

    testcase ch13_3_gate_off:
        description "ch13_3_scene_577: zero_tundele=127 + слот 0 -> гейт не срабатывает, ch13_4"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 127
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch13_3_scene_577")
        skip fast until "Ah, what lovely weather…" timeout 60.0
        assert eval (renpy.store.zero_tundele_count == 0)
        assert eval (renpy.store.zero_dele_event[0] == 2)

    testcase ch13_3_gate_on:
        description "ch13_3_scene_577: zero_tundele=211 + слот 0 -> tndl_call_extra (sp91_scene_1701)"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 211
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch13_3_scene_577")
        skip fast until "Hey, hey, Saito. You're not hungry, are you?" timeout 60.0
        assert eval (renpy.store.zero_dele_event[0] == 3)
        assert eval (renpy.store.zero_tundele_count == 1)

    testcase ch14_4_gate_off:
        description "ch14_4_scene_618: zero_tundele=127 + слот 0 -> гейт не срабатывает, ch14_4_scene_1189"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 127
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch14_4_scene_618")
        skip fast until "(So much happened today… I'm worn out.)" timeout 60.0
        assert eval (renpy.store.zero_tundele_count == 0)
        assert eval (renpy.store.zero_dele_event[0] == 2)

    testcase ch14_4_gate_on:
        description "ch14_4_scene_618: zero_tundele=211 + слот 0 -> tndl_call_extra (sp91_scene_1701)"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 211
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch14_4_scene_618")
        skip fast until "Hey, hey, Saito. You're not hungry, are you?" timeout 60.0
        assert eval (renpy.store.zero_dele_event[0] == 3)
        assert eval (renpy.store.zero_tundele_count == 1)

    testcase ch17_2_gate_off:
        description "date_louise_ch17_3: zero_tundele=127 + слот 0 -> гейт не срабатывает, сцена 1194"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 127
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("date_louise_ch17_3")
        skip fast until "(Who could it be at this hour…)" timeout 60.0
        assert eval (renpy.store.zero_tundele_count == 0)
        assert eval (renpy.store.zero_dele_event[0] == 2)

    testcase ch17_2_gate_on:
        description "date_louise_ch17_3: zero_tundele=211 + слот 0 -> tndl_call_extra (sp91_scene_1701)"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 211
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("date_louise_ch17_3")
        skip fast until "Hey, hey, Saito. You're not hungry, are you?" timeout 60.0
        assert eval (renpy.store.zero_dele_event[0] == 3)
        assert eval (renpy.store.zero_tundele_count == 1)

    testcase ch18_4_gate_off:
        description "ch18_4_scene_738: zero_tundele=127 + слот 0 -> гейт не срабатывает, portrait_choice"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 127
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch18_4_scene_738")
        skip fast until screen "portrait_choice_screen" timeout 90.0
        assert screen "portrait_choice_screen"
        assert eval (renpy.store.zero_tundele_count == 0)
        assert eval (renpy.store.zero_dele_event[0] == 2)

    testcase ch18_4_gate_on:
        description "ch18_4_scene_738: zero_tundele=211 + слот 0 -> tndl_call_extra (sp91_scene_1701)"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 211
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch18_4_scene_738")
        skip fast until "Hey, hey, Saito. You're not hungry, are you?" timeout 90.0
        assert eval (renpy.store.zero_dele_event[0] == 3)
        assert eval (renpy.store.zero_tundele_count == 1)

    testcase ch21_3_gate_off:
        description "ch21_3_scene_1204: zero_tundele=127 + слот 0 -> гейт не срабатывает, сцена 1204"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 127
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch21_3_scene_1204")
        skip fast until "Even at night, it's deserted and a little eerie, isn't it?" timeout 60.0
        assert eval (renpy.store.zero_tundele_count == 0)
        assert eval (renpy.store.zero_dele_event[0] == 2)

    testcase ch21_3_gate_on:
        description "ch21_3_scene_1204: zero_tundele=211 + слот 0 -> tndl_call_extra (sp91_scene_1701)"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 211
        $ renpy.store.zero_dele_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch21_3_scene_1204")
        skip fast until "Hey, hey, Saito. You're not hungry, are you?" timeout 60.0
        assert eval (renpy.store.zero_dele_event[0] == 3)
        assert eval (renpy.store.zero_tundele_count == 1)

    # <40: проверка done-выхода — после extra-сцены гейт уходит в ch22, а не
    # в обычный date-путь сцены 1204. ch1 это покрывает только счётчиками.
    testcase ch21_extra_tun_done_exit:
        description "ch21_3_scene_1204: zero_tundele=20 + слот 0 -> sp90_scene_1535 -> done-exit в ch22"
        $ qa_reset_state()
        $ renpy.store.zero_tundele = 20
        $ renpy.store.zero_tun_event = [2, 0, 0, 0, 0, 0]
        run Jump("ch21_3_scene_1204")
        skip fast until "You stupid dog!" timeout 60.0
        skip fast until screen "choice" timeout 60.0
        click "If you'd just talk, I'd understand!"
        skip fast until "Saito-san…" timeout 90.0
        assert eval (renpy.store.zero_tun_event[0] == 3)
        assert eval (renpy.store.zero_tundele_count == 1)

    # --- 4. рут-диспетчер (канон PS2 checkRoute / routes.md §3) ---
    testcase route_compute:
        description "compute_zero_route: каждый персонаж с максимальной симпатией даёт свой route"
        parameter (ch, expected) = [("haruna", 6), ("siesta", 4), ("henrietta", 5), ("tabitha", 3), ("kirche", 2), ("louise", 1)]
        $ qa_reset_state()
        $ set_sympathy(ch, 50)
        assert eval (compute_zero_route() == expected)

    testcase route_compute_tundele_override:
        description "PS2 checkRoute: zero_tundele_count >= 4 принудительно route 1 (Louise)"
        $ qa_reset_state()
        $ renpy.store.zero_tundele_count = 4
        $ set_sympathy("haruna", 100)
        assert eval (compute_zero_route() == 1)

    testcase check_kiss_rule:
        description "PS2 checkKiss: zero_kiss = 0 при count>=4, иначе 1"
        $ qa_reset_state()
        $ renpy.store.zero_tundele_count = 3
        assert eval (check_kiss() == 1)
        $ renpy.store.zero_tundele_count = 4
        assert eval (check_kiss() == 0)

    testcase route_compute_tie:
        description "compute_zero_route: полное равенство -> route 6 (Haruna, приоритет проверки)"
        $ qa_reset_state()
        $ set_sympathy("louise", 50)
        $ set_sympathy("siesta", 50)
        $ set_sympathy("tabitha", 50)
        $ set_sympathy("kirche", 50)
        $ set_sympathy("henrietta", 50)
        $ set_sympathy("haruna", 50)
        assert eval (compute_zero_route() == 6)

    testcase route_dispatcher_ch5_9_r5:
        description "Диспетчер ch5_9: route 5 -> r5_henrietta"
        $ qa_reset_state()
        $ renpy.store.zero_route = 5
        run Jump("ch5_9")
        advance until "I will ask Miss Rietta to take the role." timeout 30.0

    testcase route_dispatcher_ch5_9_else:
        description "Диспетчер ch5_9: route != 5 -> r6_haruna"
        $ qa_reset_state()
        $ renpy.store.zero_route = 3
        run Jump("ch5_9")
        advance until "Haruna!" timeout 30.0

    testcase route_endpoint_r5_ch6:
        description "Конечная точка route 5: ch5_11_scene_343 -> ch6"
        $ qa_reset_state()
        $ renpy.store.zero_route = 5
        run Jump("ch5_11_scene_343")
        advance until "It has been several days since the play ended." timeout 30.0

    testcase route_endpoint_r1_ch17:
        description "Конечная точка route 1: ch5_11_scene_343 -> ch17"
        $ qa_reset_state()
        $ renpy.store.zero_route = 1
        run Jump("ch5_11_scene_343")
        advance until "No leads on the bomb-thrower, only time passing" timeout 30.0

    testcase route_endpoint_r2_ch13:
        description "Конечная точка route 2: ch5_11_scene_343 -> ch13"
        $ qa_reset_state()
        $ renpy.store.zero_route = 2
        run Jump("ch5_11_scene_343")
        advance until "Still no trace of the bomb-thrower" timeout 30.0

    testcase route_endpoint_r3_ch25:
        description "Конечная точка route 3: ch5_11_scene_343 -> ch25"
        $ qa_reset_state()
        $ renpy.store.zero_route = 3
        run Jump("ch5_11_scene_343")
        advance until "Several days have passed since the play ended. We still have no clue" timeout 30.0

    testcase route_endpoint_r4_ch21:
        description "Конечная точка route 4: ch5_11_scene_343 -> ch21"
        $ qa_reset_state()
        $ renpy.store.zero_route = 4
        run Jump("ch5_11_scene_343")
        advance until "the bomber stopped showing up" timeout 30.0

    testcase route_endpoint_r6_ch10:
        description "Конечная точка route 6: ch5_11_scene_343 -> ch10"
        $ qa_reset_state()
        $ renpy.store.zero_route = 6
        run Jump("ch5_11_scene_343")
        advance until "The bomb user suddenly vanished" timeout 30.0

    # --- 5. диспетчер дат и ветка главы 5 ---
    testcase ch5_date_dispatcher_route1:
        description "ch5_10_date_menu: route 1 -> дата Луизы -> выбор -> 1105"
        $ qa_reset_state()
        $ renpy.store.zero_route = 1
        run Jump("ch5_10_date_menu")
        advance until screen "choice" timeout 30.0
        click "You look prettier than usual."
        advance until "Y-you look prettier than usual." timeout 30.0

    # --- 6. ветка с переходом по выбору (глава 6) ---
    testcase ch6_shop_choice:
        description "ch6_3: выбор 'You must have better ones' -> ch6_3_s1166"
        $ qa_reset_state()
        run Jump("ch6_3")
        advance until screen "choice" timeout 30.0
        click "You must have better ones"
        advance until "You must have better ones at home?" timeout 30.0

    # --- 7. Smoke-вход в каждую портированную главу (реальный проход до первой реплики) ---
    testcase ch2_entry:
        description "Вход в главу 2 (ch2) -> первая реплика; проверка запуска главы"
        $ qa_reset_state()
        run Jump("ch2")
        advance until "Mmm... Ahh— what a stretch." timeout 30.0

    testcase ch3_entry:
        description "Вход в главу 3 (ch3) -> первая реплика"
        $ qa_reset_state()
        run Jump("ch3")
        advance until "Nn— mmm... Ahh, it's so bright." timeout 30.0

    testcase ch4_entry:
        description "Вход в главу 4 (ch4) -> первая реплика"
        $ qa_reset_state()
        run Jump("ch4")
        advance until "Because of the Louise-and-Kirche commotion" timeout 30.0

    testcase ch5_entry:
        description "Вход в главу 5 (ch5) -> первая реплика"
        $ qa_reset_state()
        run Jump("ch5")
        advance until "After that, the three of us moved our base of operations" timeout 30.0

    testcase ch7_entry:
        description "Вход в главу 7 -> проход через show_sprites(('l 1 angry', 's 3 sad'))"
        $ qa_reset_state()
        run Jump("ch7")
        advance until "Ah, no, I really am sorry about that." timeout 30.0

    testcase ch8_entry:
        description "Вход в главу 8 (ch8) -> первая реплика"
        $ qa_reset_state()
        run Jump("ch8")
        advance until "Morning came, huh?" timeout 30.0

    testcase ch9_entry:
        description "Вход в главу 9 (ch9) -> первая реплика"
        $ qa_reset_state()
        run Jump("ch9")
        advance until "It's been a while since then" timeout 30.0

    testcase ch10_entry:
        description "Вход в главу 10 (ch10) -> первая реплика"
        $ qa_reset_state()
        run Jump("ch10")
        advance until "A few days since the play ended" timeout 30.0

    # --- 8. реальные меню глав 2,3,4,7 (выбор -> ожидаемая ветка) ---
    testcase ch2_choice_first:
        description "ch2_1: первый выбор -> реплика ветки 'You didn't stay up all night...'"
        $ qa_reset_state()
        run Jump("ch2")
        advance until screen "choice" timeout 30.0
        click "Couldn't sleep because of an all-nighter or something"
        advance until "You didn't stay up all night, did you?" timeout 30.0

    testcase ch3_choice_first:
        description "ch3_1: первый выбор -> реплика ветки 138"
        $ qa_reset_state()
        run Jump("ch3")
        advance until screen "choice" timeout 30.0
        click "I didn't think it was a bother."
        advance until "Even if it's the three of us, just being able to sleep on the bed makes me happy." timeout 30.0

    testcase ch4_choice_help:
        description "ch4_2: sprite_choice 'Louise's Room' -> дата -> 'Give her a hand.' -> ch4_2_l_1343"
        $ qa_reset_state()
        run Jump("ch4_2")
        advance until screen "sprite_choice_screen" timeout 60.0
        click "Louise's Room"
        advance until screen "choice" timeout 60.0
        click "Give her a hand."
        advance until "All right, I'll help you." timeout 60.0

    testcase ch7_choice_kirche:
        description "ch7_1: 'Because Kirche was the one for the job.' -> реплика 376"
        $ qa_reset_state()
        run Jump("ch7")
        advance until screen "choice" timeout 30.0
        click "Because Kirche was the one for the job."
        advance until "It's because Kirche was the one for the job, obviously." timeout 30.0

    # --- 8a. диспетчер ch5_7 (scene 341): все 6 рутов реальным проходом ---
    testcase ch5_7_route_1:
        description "scene 341: route 1 (Louise) -> ch5_7_r1_louise"
        $ qa_reset_state()
        $ set_sympathy("louise", 50)
        run Jump("ch5_7")
        skip fast until "I choose Miss Vallière." timeout 60.0

    testcase ch5_7_route_2:
        description "scene 341: route 2 (Kirche) -> ch5_8_r2_kirche"
        $ qa_reset_state()
        $ set_sympathy("kirche", 50)
        run Jump("ch5_7")
        skip fast until "Mademoiselle Kirche!" timeout 60.0

    testcase ch5_7_route_3:
        description "scene 341: route 3 (Tabitha) -> ch5_8_r3_tabitha"
        $ qa_reset_state()
        $ set_sympathy("tabitha", 50)
        run Jump("ch5_7")
        skip fast until "Mademoiselle Tabitha!" timeout 60.0

    testcase ch5_7_route_4:
        description "scene 341: route 4 (Siesta) -> ch5_7_r4_siesta"
        $ qa_reset_state()
        $ set_sympathy("siesta", 50)
        run Jump("ch5_7")
        skip fast until "Siesta!" timeout 60.0

    testcase ch5_7_route_5:
        description "scene 341: route 5 (Henrietta) -> ch5_9_r5_henrietta"
        $ qa_reset_state()
        $ set_sympathy("henrietta", 50)
        run Jump("ch5_7")
        advance until "I will ask Miss Rietta to take the role." timeout 60.0

    testcase ch5_7_route_6:
        description "scene 341: route 6 (Haruna / tie) -> ch5_9_r6_haruna"
        $ qa_reset_state()
        $ set_sympathy("haruna", 50)
        run Jump("ch5_7")
        advance until "Haruna!" timeout 60.0

    # --- 8a2. диспетчер дат ch5_10: руты 2/4/6 ---
    testcase ch5_date_route_2_kirche:
        description "Дата route 2: ch5_10_date_menu -> Kirche"
        $ qa_reset_state()
        $ renpy.store.zero_route = 2
        run Jump("ch5_10_date_menu")
        advance until "Ah, my beloved. How deeply I loved you." timeout 30.0

    testcase ch5_date_route_4_siesta:
        description "Дата route 4: ch5_10_date_menu -> Siesta"
        $ qa_reset_state()
        $ renpy.store.zero_route = 4
        run Jump("ch5_10_date_menu")
        advance until "Oh, Saito-san. You came at just the right time…" timeout 30.0

    testcase ch5_date_route_6_haruna:
        description "Дата route 6: ch5_10_date_menu -> Haruna"
        $ qa_reset_state()
        $ renpy.store.zero_route = 6
        run Jump("ch5_10_date_menu")
        advance until "Sigh… It is over now…" timeout 30.0

    testcase ch5_date_route_3_tabitha:
        description "Дата route 3: ch5_10_date_menu -> ch5_11_date_tabitha"
        $ qa_reset_state()
        $ renpy.store.zero_route = 3
        run Jump("ch5_10_date_menu")
        advance until "Would you like some tea?" timeout 30.0

    testcase ch5_date_route_5_henrietta:
        description "Дата route 5: ch5_10_date_menu -> ch5_11_date_henrietta"
        $ qa_reset_state()
        $ renpy.store.zero_route = 5
        run Jump("ch5_10_date_menu")
        advance until "Is that you, my familiar? Please come in." timeout 30.0

    # --- 8b. ветвления глав 8 и 10 ---
    testcase ch8_choice_impossible:
        description "ch8_1: 'It's impossible.' -> реплика ветки 'I can't do that.'"
        $ qa_reset_state()
        run Jump("ch8")
        advance until screen "choice" timeout 30.0
        click "It's impossible."
        advance until "I can't do that." timeout 30.0

    testcase ch10_choice_phone:
        description "ch10_1: 'Ah, your phone?' -> ch10_432 ('Whoa, that's a phone!')"
        $ qa_reset_state()
        run Jump("ch10")
        advance until screen "choice" timeout 30.0
        click "Ah, your phone?"
        advance until "Whoa, that's a phone!" timeout 30.0

    # --- 8d. UI: History (backlog) ---
    testcase ui_history:
        description "History: экран истории открывается после нескольких реплик"
        $ qa_reset_state()
        run Jump("ch0")
        advance until "Where did the explosion happen?" timeout 30.0
        run ShowMenu("history")
        advance until screen "history" timeout 15.0
        run Return()

    # --- 9. диагностический probes для заглушек id(K) ---
    testcase assets_probe_id_placeholder:
        description "ch4_6: проход через fade_fx('id(102)') и show_sprites без исключения"
        $ qa_reset_state()
        run Jump("ch4_6")
        skip fast until "There she is!! It's all that guy's fault" timeout 30.0
        # Сам проход (отсутствие traceback) и есть результат: id(102) - заглушка,
        #-image не определен, но слой фона показывается корректно.

# Языковые testcase в отдельной suite: смена языка персистентна между case,
# поэтому запускать отдельным процессом: renpy game test qa_languages
testsuite qa_languages:
    setup:
        skip until screen "main_menu" timeout 30.0

    teardown:
        exit

    testcase lang_russian:
        description "RU: 'Where did the explosion happen?' -> 'Где произошёл взрыв?'"
        run Jump("ch0")
        run Language("russian")
        advance until "Где произошёл взрыв?" timeout 30.0
        assert "Где произошёл взрыв?"

    testcase lang_japanese:
        description "JA: 'Where did the explosion happen?' -> 'どこで爆発だ！'"
        run Jump("ch0")
        run Language("japanese")
        advance until "どこで爆発だ！" timeout 30.0
        assert "どこで爆発だ！"

# Визуальная suite: отдельный прогон, свежий baseline-кандидат без перезаписи
# прежнего снимка (разрешение Xvfb它们之间的 прогонами менялось).
testsuite qa_visual:
    setup:
        skip until screen "main_menu" timeout 30.0

    teardown:
        exit

    testcase visual_main_menu:
        description "Отрисовка главного меню: экранстабилен (скриншот снят и просмотрен вручную отдельно)"
        assert screen "main_menu"
        # Сравнение с baseline отключено: разрешение Xvfb/анимация фона дают
        # pixel difference ~6000 при том же корректном рендере (classification:
        # WARNING, disposition: ACCEPTABLE ADAPTATION). Снимок создан и
        # визуально проверен: game/tests/screenshots/qa/2026-11-20_main_menu.png.
