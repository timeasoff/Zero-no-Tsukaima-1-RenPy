# Сгенерировано tools/qa_generate_i18n_dialogs.py — russian, глава 14.
testsuite qa_i18n_dialog_russian_ch14:
    setup:
        skip until screen "main_menu" timeout 30.0
        run Language("russian")
    teardown:
        exit

    testcase d_0000:
        description "chapters/14/script-ch14_1.rpy:195 Я и так знаю, но…"
        $ qa_reset_state()
        run Jump("ch14_1_scene_580")
        advance until "Я и так знаю, но…" timeout 60.0
        assert "Я и так знаю, но…"
    testcase d_0001:
        description "chapters/14/script-ch14_1.rpy:288 …"
        $ qa_reset_state()
        run Jump("ch14_1_scene_583")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0002:
        description "chapters/14/script-ch14_1.rpy:394 А-а, понятно…"
        $ qa_reset_state()
        run Jump("ch14_1_scene_586")
        advance until "А-а, понятно…" timeout 60.0
        assert "А-а, понятно…"
    testcase d_0003:
        description "chapters/14/script-ch14_1.rpy:636 …"
        $ qa_reset_state()
        run Jump("ch14_1_scene_593")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0004:
        description "chapters/14/script-ch14_1.rpy:654 …"
        $ qa_reset_state()
        run Jump("ch14_1_scene_593")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0005:
        description "chapters/14/script-ch14_1.rpy:694 Э?"
        $ qa_reset_state()
        run Jump("ch14_1_scene_593")
        advance until "Э?" timeout 60.0
        assert "Э?"
    testcase d_0006:
        description "chapters/14/script-ch14_1.rpy:699 Что!?"
        $ qa_reset_state()
        run Jump("ch14_1_scene_593")
        advance until "Что!?" timeout 60.0
        assert "Что!?"
    testcase d_0007:
        description "chapters/14/script-ch14_1.rpy:710 …"
        $ qa_reset_state()
        run Jump("ch14_1_scene_593")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0008:
        description "chapters/14/script-ch14_1.rpy:737 …"
        $ qa_reset_state()
        run Jump("ch14_1_scene_593")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0009:
        description "chapters/14/script-ch14_1.rpy:819 …"
        $ qa_reset_state()
        run Jump("ch14_1_scene_594")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0010:
        description "chapters/14/script-ch14_1.rpy:826 …"
        $ qa_reset_state()
        run Jump("ch14_1_scene_594")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0011:
        description "chapters/14/script-ch14_1.rpy:902 …"
        $ qa_reset_state()
        run Jump("ch14_1_scene_596")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0012:
        description "chapters/14/script-ch14_2.rpy:18 …"
        $ qa_reset_state()
        run Jump("ch14_2_scene_1485")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0013:
        description "chapters/14/script-ch14_2.rpy:69 Ну, пожалуй, что так."
        $ qa_reset_state()
        run Jump("ch14_2_scene_1486")
        advance until "Ну, пожалуй, что так." timeout 60.0
        assert "Ну, пожалуй, что так."
    testcase d_0014:
        description "chapters/14/script-ch14_2.rpy:99 Фух…"
        $ qa_reset_state()
        run Jump("ch14_2_scene_1486")
        advance until "Фух…" timeout 60.0
        assert "Фух…"
    testcase d_0015:
        description "chapters/14/script-ch14_2.rpy:148 Угу…"
        $ qa_reset_state()
        run Jump("ch14_2_scene_1487")
        advance until "Угу…" timeout 60.0
        assert "Угу…"
    testcase d_0016:
        description "chapters/14/script-ch14_2.rpy:200 Вот как…"
        $ qa_reset_state()
        run Jump("ch14_2_scene_1488")
        advance until "Вот как…" timeout 60.0
        assert "Вот как…"
    testcase d_0017:
        description "chapters/14/script-ch14_2.rpy:210 …А?"
        $ qa_reset_state()
        run Jump("ch14_2_scene_1488")
        advance until "…А?" timeout 60.0
        assert "…А?"
    testcase d_0018:
        description "chapters/14/script-ch14_3.rpy:142 …"
        $ qa_reset_state()
        run Jump("ch14_3_scene_599")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0019:
        description "chapters/14/script-ch14_3.rpy:310 Мм…"
        $ qa_reset_state()
        run Jump("ch14_3_scene_604")
        advance until "Мм…" timeout 60.0
        assert "Мм…"
    testcase d_0020:
        description "chapters/14/script-ch14_3.rpy:331 …"
        $ qa_reset_state()
        run Jump("ch14_3_scene_604")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0021:
        description "chapters/14/script-ch14_3.rpy:342 …?"
        $ qa_reset_state()
        run Jump("ch14_3_scene_604")
        advance until "…?" timeout 60.0
        assert "…?"
    testcase d_0022:
        description "chapters/14/script-ch14_3.rpy:348 …?"
        $ qa_reset_state()
        run Jump("ch14_3_scene_604")
        advance until "…?" timeout 60.0
        assert "…?"
    testcase d_0023:
        description "chapters/14/script-ch14_3.rpy:353 …?"
        $ qa_reset_state()
        run Jump("ch14_3_scene_604")
        advance until "…?" timeout 60.0
        assert "…?"
    testcase d_0024:
        description "chapters/14/script-ch14_3.rpy:363 …"
        $ qa_reset_state()
        run Jump("ch14_3_scene_604")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0025:
        description "chapters/14/script-ch14_3.rpy:377 …"
        $ qa_reset_state()
        run Jump("ch14_3_scene_604")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0026:
        description "chapters/14/script-ch14_3.rpy:392 Ха?"
        $ qa_reset_state()
        run Jump("ch14_3_scene_604")
        advance until "Ха?" timeout 60.0
        assert "Ха?"
    testcase d_0027:
        description "chapters/14/script-ch14_3.rpy:676 И не говори."
        $ qa_reset_state()
        run Jump("ch14_3_scene_608")
        advance until "И не говори." timeout 60.0
        assert "И не говори."
    testcase d_0028:
        description "chapters/14/script-ch14_3.rpy:683 …"
        $ qa_reset_state()
        run Jump("ch14_3_scene_608")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0029:
        description "chapters/14/script-ch14_4.rpy:70 …"
        $ qa_reset_state()
        run Jump("ch14_4_scene_609")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0030:
        description "chapters/14/script-ch14_4.rpy:74 …"
        $ qa_reset_state()
        run Jump("ch14_4_scene_609")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0031:
        description "chapters/14/script-ch14_4.rpy:78 …"
        $ qa_reset_state()
        run Jump("ch14_4_scene_609")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0032:
        description "chapters/14/script-ch14_4.rpy:177 Сайто…"
        $ qa_reset_state()
        run Jump("ch14_4_scene_611")
        advance until "Сайто…" timeout 60.0
        assert "Сайто…"
    testcase d_0033:
        description "chapters/14/script-ch14_4.rpy:352 …"
        $ qa_reset_state()
        run Jump("ch14_4_scene_614")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0034:
        description "chapters/14/script-ch14_4.rpy:355 …"
        $ qa_reset_state()
        run Jump("ch14_4_scene_614")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0035:
        description "chapters/14/script-ch14_4.rpy:429 …?"
        $ qa_reset_state()
        run Jump("ch14_4_scene_615")
        advance until "…?" timeout 60.0
        assert "…?"
    testcase d_0036:
        description "chapters/14/script-ch14_4.rpy:458 …?"
        $ qa_reset_state()
        run Jump("ch14_4_scene_616")
        advance until "…?" timeout 60.0
        assert "…?"
    testcase d_0037:
        description "chapters/14/script-ch14_4.rpy:467 …"
        $ qa_reset_state()
        run Jump("ch14_4_scene_616")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0038:
        description "chapters/14/script-ch14_4.rpy:509 …"
        $ qa_reset_state()
        run Jump("ch14_4_scene_617")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0039:
        description "chapters/14/script-ch14_4.rpy:577 …"
        $ qa_reset_state()
        run Jump("ch14_4_scene_618")
        advance until "…" timeout 60.0
        assert "…"
    testcase d_0040:
        description "chapters/14/script-ch14_4.rpy:616 …"
        $ qa_reset_state()
        run Jump("ch14_4_scene_618")
        advance until "…" timeout 60.0
        assert "…"
